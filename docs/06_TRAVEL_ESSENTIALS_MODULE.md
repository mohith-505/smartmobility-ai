# 06 — Travel Essentials Module (Internal Working)

## 1. Purpose
The Travel Essentials module (`src/app/(tabs)/essentials.tsx` + `src/app/essentials/request.tsx`) lets commuters discover and order urgent travel supplies from nearby Hyderabad providers without leaving the mobility app.

---

## 2. Categories & Simulated Inventory
Defined in `TravelCategory` (`src/models/types.ts`) and seeded in `DEMO_TRAVEL_ITEMS` (`src/data/hyderabadDemoData.ts`):
- `Food` (e.g., *Highway Millet & Protein Meal Box* — ₹140)
- `Drinking Water` (e.g., *2L Mineral Drinking Water Pack* — ₹45, *Electrolyte Hydration & Snack Combo* — ₹95)
- `First-Aid Kits` (e.g., *Compact Road First-Aid Kit (24-Piece)* — ₹299)
- `Emergency Kits` (e.g., *EV & Roadside Emergency Safety Kit* — ₹649)
- `Charging Cables` (e.g., *100W USB-C PD Fast Charging Cable* — ₹349)
- `Other Essentials` (e.g., *Portable 12V Tire Inflator & Jump Cable* — ₹1199, *Type-2 EV Portable Adapter Bag* — ₹499)

> **Honesty Note:** Providers (*Anita Mobility Mart*, *Rahul Express Kitchen*, *MedCare Transit Hub*, *SafeDrive Pitstop*, *VoltAccessories Point*) and their inventory counts are **simulated local demo data**.

---

## 3. Workflow Diagram

```mermaid
flowchart LR
    Open["Open Essentials Tab"] --> Filter["Filter by Category / Search / In-Stock / Sort"]
    Filter --> Select["Tap Request on Item"]
    Select --> Checkout["request.tsx: Choose Quantity & Delivery Address"]
    Checkout --> Price["Compute Total = (priceInr * qty) + deliveryFeeInr"]
    Price --> Pay["Select Simulated Payment (UPI / Card / COD)"]
    Pay --> Store["useAppStore.createItemRequest()"]
    Store --> Persist["Save ItemRequest + PaymentRecord + Notification + Decrement availableQty"]
    Persist --> Track["Track in My Requests: Requested -> Accepted -> Preparing -> On the way -> Delivered / Cancelled"]
```

---

## 4. Internal Logic & Functions
- **Discovery & Sorting (`src/app/(tabs)/essentials.tsx`):**
  - `filteredItems` uses `useMemo` to filter by `selectedCategory`, `onlyAvailable` (`item.inStock`), and case-insensitive search across `name`, `providerName`, and `category`, then sorts by `distanceKm` or `priceInr`.
- **Request Creation (`useAppStore.createItemRequest` in `src/store/useAppStore.ts`):**
  1. Computes `totalInr = item.priceInr * quantity + item.deliveryFeeInr`.
  2. Creates an `ItemRequest` with initial status `'Requested'`.
  3. Creates a `PaymentRecord` with status `'Simulated Paid'`.
  4. Prepends an `AppNotification` (`category: 'request'`).
  5. Decrements `availableQty` on the matching `TravelItem` and sets `inStock: newQty > 0`.
- **Status Progression & Cancellation:**
  - `advanceRequestStatus(requestId)` steps through `['Requested', 'Accepted', 'Preparing', 'On the way', 'Delivered']` and emits a `'delivery'` notification.
  - `cancelItemRequest(requestId)` marks non-delivered requests as `'Cancelled'` and emits a simulated refund notification.
