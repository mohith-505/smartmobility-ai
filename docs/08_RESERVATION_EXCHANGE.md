# 08 — Reservation Exchange (Unique Feature)

## 1. Why Reservation Exchange Matters
When an EV driver is delayed in traffic or changes plans, a standard booking system either wastes the idle slot or forces a last-minute cancellation. **CHARGE-SWAP** introduces **peer-to-peer slot exchange with two-sided approval**, allowing two compatible drivers to swap slots so chargers stay utilised.

---

## 2. Weighted Compatibility Score (PPT Slide 7)
Implemented in `computeExchangeCompatibilityScore()` (`src/services/exchangeMatchingService.ts`):

$$\text{Compatibility Score} = 0.35 \cdot S_{\text{distance}} + 0.30 \cdot S_{\text{time}} + 0.20 \cdot S_{\text{connector}} + 0.15 \cdot S_{\text{duration}}$$

| Factor | Weight | How It Is Computed in `exchangeMatchingService.ts` |
|---|---|---|
| **Distance (Haversine)** | **35%** | Uses `computeHaversineKm()` between `userStation` and `offeredStation`. `0 km → 100`, `≥ 10 km → 0`. |
| **Time Overlap / Proximity** | **30%** | Compares start hours: `0 hr diff → 100`, `1 hr → 82`, `2 hr → 58`, `≥ 4 hr → 15`. |
| **Connector Match** | **20%** | Exact match (`userConnector === offeredConnector`) → `100`, mismatch → `0`. |
| **Duration Fit** | **15%** | `round(100 - (|dur1 - dur2| / 60) * 80)`, clamped to `[20, 100]`. |

- **Eligibility Rule:** `eligible = (connectorMatch && totalScore >= 55)`. Both the total % badge and the 4-component breakdown are shown on every exchange card in `src/app/ev/exchange.tsx`.

---

## 3. Two-Sided Exchange Workflow Diagram

```mermaid
flowchart TD
    A["User A has Confirmed Reservation (res-101)"] --> B["User A taps Offer for Exchange -> enters reason"]
    B --> C["proposeExchangeRequest() creates Pending ExchangeRequest"]
    D["Incoming ExchangeRequest from Peer (e.g. V. Manisha / Neerav Reddy)"] --> E["computeExchangeCompatibilityScore()"]
    E --> F["User views Match % & Breakdown (35/30/20/15%)"]
    F -->|Tap Accept Exchange| G["respondToExchangeRequest(id, 'Accepted')"]
    F -->|Tap Reject| H["respondToExchangeRequest(id, 'Rejected')"]
    G --> I["Target Reservation updated with offered station/time/connector & status='Exchanged'"]
    I --> J["Notification added for Exchange Confirmation"]
```

---

## 4. Implementation Status & Production Recommendations
- **Current Status:** **Locally Simulated Two-Sided Workflow** persisted in Zustand + `AsyncStorage` (`INITIAL_EXCHANGE_REQUESTS` + user-created proposals via `proposeExchangeRequest`).
- **Production Improvements:**
  1. Store swap proposals in a central database with **optimistic locking / version numbers** so two peers cannot accept the same swap simultaneously.
  2. Trigger real-time **push notifications** (FCM / APNs) to both users upon proposal and acceptance.
  3. Re-compute price difference refunds/top-ups automatically when swapping between chargers with different `pricePerKwhInr`.
