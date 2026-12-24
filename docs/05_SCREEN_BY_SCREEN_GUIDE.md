# 05 — Screen-by-Screen Guide & Navigation Flow

## 1. Complete User Navigation Flow Diagram

```mermaid
flowchart TD
    Splash["/ (index.tsx) Animated Splash"] -->|First launch| Onboarding["/onboarding (3-slide intro)"]
    Splash -->|Onboarded, logged out| Auth["/auth (Login / Sign Up / Reset)"]
    Splash -->|Authenticated| Tabs["/(tabs) Bottom Tab Navigator"]
    Onboarding --> Auth
    Auth -->|Login / Sign Up success| Tabs

    subgraph TabsGroup ["Bottom Navigation Tabs"]
        Home["Home Dashboard (index.tsx)"]
        Essentials["Travel Essentials (essentials.tsx)"]
        EV["EV Charge (ev.tsx)"]
        Analytics["AI Insights (analytics.tsx)"]
        Profile["Profile (profile.tsx)"]
    end

    Home --> Notifications["/notifications"]
    Home --> Essentials
    Home --> EV
    Home --> Analytics
    Home --> Profile

    Essentials -->|Request Item| ReqPay["/essentials/request"]
    EV -->|Check Slots & Book| BookSlot["/ev/book"]
    EV -->|Swap Pill| Exchange["/ev/exchange"]
    BookSlot -->|Manage / Exchange| Exchange

    Profile -->|Owner Portal| Owner["/owner"]
    Profile -->|Admin Dashboard| Admin["/admin"]
    Profile -->|Logout| Auth
```

---

## 2. Screen-by-Screen Reference

### 1. Splash Screen (`src/app/index.tsx`)
- **Purpose:** Displays animated pulsing brand ring (`SmartMobility AI`) for 1.2s, then routes to `/(tabs)`, `/auth`, or `/onboarding` based on `isAuthenticated` and `hasCompletedOnboarding`.
- **Components:** `GradientSurface`, `Animated.View`, `ActivityIndicator`.

### 2. Onboarding (`src/app/onboarding.tsx`)
- **Purpose:** 3-slide carousel introducing Travel Essentials, EV Charging & Slot Exchange, and AI Recommendations.
- **Actions:** `Skip`, `Next` / `Get Started`, `Login to Existing Account` → marks `completeOnboarding()` and navigates to `/auth`.

### 3. Authentication (`src/app/auth.tsx`)
- **Purpose:** Local demo Login, Sign Up, and simulated Forgot Password.
- **Inputs:** Full Name (signup), Email, Password (with eye toggle), EV Model (signup).
- **Validation:** Email must contain `@`, password ≥ 4 chars, name ≥ 2 chars. Pre-filled with `mohith@smartmobility.demo` / `password123`.

### 4. Home Dashboard (`src/app/(tabs)/index.tsx`)
- **Purpose:** Central hub with greeting, live/fallback GPS location refresh, unified search bar, **Travel Essentials** & **EV Charging** module cards, **AI Demand Insight** banner, **Nearby Smart Recommendations**, active counters, and **Recent Activity**.
- **Services:** `resolveUserLocation()`, `computeDemandForecast()`, `getSmartRecommendations()`.

### 5. Travel Essentials (`src/app/(tabs)/essentials.tsx`)
- **Purpose:** Browse & filter nearby travel items (`All`, `Food`, `Drinking Water`, `First-Aid Kits`, `Emergency Kits`, `Charging Cables`, `Other Essentials`), toggle in-stock, sort by distance/price, and track active requests (`Advance Status` / `Cancel`).

### 6. Request & Simulated Payment (`src/app/essentials/request.tsx`)
- **Purpose:** Quantity stepper, Hyderabad delivery address input, price + delivery fee breakdown, simulated payment selector (`UPI (Simulated)`, `Card (Simulated)`, `Cash on Delivery`), and confirmation screen.

### 7. EV Charging Discovery (`src/app/(tabs)/ev.tsx`)
- **Purpose:** Discover Public, Community, and Home EV chargers on `HyderabadMap` or list view.
- **Filters:** Search text, Station Type (`All Types | Public | Community | Home`), Connector (`All | CCS2 | Type 2 | CHAdeMO | Bharat DC-001`), Distance (`Within 4 km` / `All Distances`).
- **Actions:** Bookmark station, select marker/card, **Check Slots & Book** → `/ev/book`, **Swap** pill → `/ev/exchange`.

### 8. Charging Slot Booking (`src/app/ev/book.tsx`)
- **Purpose:** Select date (`Today`/`Tomorrow`), available time slot, connector type, and duration (`30`/`45`/`60` min).
- **ML Integration:** Automatically runs `predictCancellationRisk()` on the selected slot, displays `Low`/`Moderate`/`High` risk %, top risk drivers, and `recommendAlternativeSlots()` if risk is `High`. Prevents double-booking.

### 9. Reservation & Slot Exchange (`src/app/ev/exchange.tsx`)
- **Purpose:** View/cancel reservations, see ML cancellation risk badge, **Offer for Exchange** (post two-sided swap proposal), and **Accept / Reject** incoming swap requests scored by `computeExchangeCompatibilityScore()`.

### 10. AI Demand Prediction & Platform Metrics (`src/app/(tabs)/analytics.tsx`)
- **Purpose:** Toggle `EV Charging Demand` vs `Essentials Demand`, filter by Hyderabad area, inspect `DemandChart`, read AI recommendations & corridor wait estimates, and view live **Platform Measurements** KPIs + **4-Model ML Benchmark**.

### 11. User Profile (`src/app/(tabs)/profile.tsx`)
- **Purpose:** Inline profile editing, saved stations, reservation/request/payment history, links to **Charger Owner Portal** (`/owner`) and **Platform Admin Dashboard** (`/admin`), demo data reset, and logout.

### 12. Notifications (`src/app/notifications.tsx`)
- **Purpose:** Lists demand, exchange, booking, and delivery alerts with tap-to-mark-read and **Read all**.

### 13. Charger Owner Portal (`src/app/owner/index.tsx`)
- **Purpose:** Validated form for owners to publish `Home` or `Community` chargers (name, area, address, connector, kW, ₹/kWh, ports) and view listed residential chargers & booking counts.

### 14. Platform Admin Dashboard (`src/app/admin/index.tsx`)
- **Purpose:** Platform-wide KPIs (Stations, Bookings, Utilisation %, Swaps), High-Risk Cancellation Alerts (`>= 58%`), and Dispute Resolution (`Mark Dispute Resolved`).
