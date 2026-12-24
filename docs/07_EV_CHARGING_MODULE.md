# 07 — EV Charging Module (Internal Working)

## 1. Station Representation & Types
Charging stations are modeled by `ChargingStation` (`src/models/types.ts`) and seeded in `DEMO_CHARGING_STATIONS` (`src/data/hyderabadDemoData.ts`):
- **Station Types (`stationType`):**
  - `Public` (5 Hyderabad hubs: HITEC City, Gachibowli ORR, Jubilee Hills, Banjara Hills, Miyapur Metro)
  - `Community` (e.g., *Aparna Community EV Point – Kondapur*, 22 kW)
  - `Home` (e.g., *Ramesh Home EV Charger – Madhapur*, 7.4 kW)
  - Plus any new `Home` or `Community` chargers published via the **Charger Owner Portal** (`src/app/owner/index.tsx`).
- **Key Fields:** `connectors` (`CCS2`, `Type 2`, `CHAdeMO`, `Bharat DC-001`), `chargingSpeedKw`, `pricePerKwhInr`, `rating` (1–5), `totalPorts`, `availablePorts`, `coordinates` (`latitude`, `longitude`, `mapX`, `mapY`).

---

## 2. Distance Calculation (Haversine Formula)
Implemented in `computeHaversineKm(lat1, lon1, lat2, lon2)` (`src/services/locationService.ts`, citing Sinnott 1984):
- When `resolveUserLocation()` resolves GPS coordinates in `src/app/(tabs)/index.tsx`, `useAppStore.setLocationState()` recalculates every station's `distanceKm` using the Earth's radius $R = 6371\text{ km}$:
  $$d = 2R \arcsin\left(\sqrt{\sin^2\left(\frac{\Delta\phi}{2}\right) + \cos(\phi_1)\cos(\phi_2)\sin^2\left(\frac{\Delta\lambda}{2}\right)}\right)$$

---

## 3. EV Charging Booking Workflow Diagram

```mermaid
flowchart TD
    Discover["EV Charge Tab (ev.tsx): Map or List View"] --> Filter["Filter by Station Type, Connector, Distance & Search"]
    Filter --> Select["Tap Check Slots & Book -> /ev/book"]
    Select --> Pick["Pick Date, Available Time Slot, Connector & Duration (30/45/60 min)"]
    Pick --> Risk["predictCancellationRisk() computes P(cancel) & Top Drivers"]
    Risk -->|High Risk >= 58%| Alt["Show Lower-Risk Compatible Alternatives"]
    Risk -->|Proceed| Confirm["Tap Confirm Charging Booking"]
    Confirm --> Validate["useAppStore.bookChargingSlot() checks slot.isAvailable & duplicate reservation"]
    Validate -->|Already Booked| Err["Return Double-Booking Error"]
    Validate -->|Free| Save["Mark slot.isAvailable=false, Save Reservation + PaymentRecord + Notification"]
```

---

## 4. Cost Estimation & Double-Booking Prevention
- **Estimated Session Cost (`src/app/ev/book.tsx` & `useAppStore.ts`):**
  $$\text{kWh} = \text{round}\left(\text{chargingSpeedKw} \times \frac{\text{durationMin}}{60} \times 0.55\right)$$
  $$\text{estimatedCostInr} = \max(120, \text{round}(\text{kWh} \times \text{pricePerKwhInr}))$$
- **Double-Booking Prevention (`bookChargingSlot` in `src/store/useAppStore.ts`):**
  1. Checks `latestSlot = state.chargingSlots.find(s => s.id === slot.id)` and rejects if `!latestSlot || !latestSlot.isAvailable`.
  2. Checks `state.reservations.some(r => r.slotId === slot.id && r.status === 'Confirmed')` to prevent duplicate confirmed bookings for the same slot.
  3. On success, atomically sets `slot.isAvailable = false` and `bookedByUserId = user.id`.
- **Limitation & Production Fix:** Currently protects against double-booking within the single device's Zustand store. In a multi-user production backend, this must be enforced with a **PostgreSQL `UNIQUE (slot_id) WHERE status = 'Confirmed'`** partial unique index or pessimistic row-level locking (`SELECT ... FOR UPDATE`).
