# 01 — Project Overview: SmartMobility AI

> **"One Platform. Smarter Travel. Easier Charging."**

---

## 1. What is SmartMobility AI?
**SmartMobility AI** (aligned with the **CHARGE-SWAP** academic specification) is a cross-platform mobile and web application built with **Expo + React Native + TypeScript**, paired with a **Python scikit-learn ML pipeline** and **REST API layer**. It unifies two everyday mobility needs into one cohesive platform:

1. **Travel Essentials Assistance:** Helping travellers discover and request nearby food, drinking water, first-aid kits, emergency safety gear, and charging cables from local providers.
2. **EV Charging & Slot Exchange:** Helping electric vehicle (EV) owners discover Public, Community, and Home charging stations, calculate great-circle distances (Haversine), book time slots without double-booking, check **ML cancellation-risk predictions**, and perform **compatibility-scored peer-to-peer slot exchanges**.

---

## 2. Why Was This Application Developed? (Problem Statement)
Modern commuters and EV drivers face fragmented tools:
- **EV Charging Challenges:**
  - Limited availability of charging slots during peak evening hours (5 PM – 9 PM).
  - Long waiting times at popular public charging hubs.
  - Difficulty finding compatible connector types (`CCS2`, `Type 2`, `CHAdeMO`, `Bharat DC-001`) nearby.
  - Booked slots going unused ("no-shows" / last-minute cancellations) when plans change.
  - Lack of access to residential **Home** and **Community** chargers.
- **Traveller Challenges:**
  - During highway or city transit (e.g., commuting across Hyderabad's HITEC City, Gachibowli ORR, or Jubilee Hills), travellers often need urgent drinking water, first-aid kits, or charging cables without knowing which nearby vendor has stock.
- **Why Combine Both?**
  - A driver waiting 30–45 minutes to charge an EV is also a traveller who frequently needs refreshments, hydration, or emergency accessories. Combining both modules in one dark-themed mobility hub reduces app-switching and improves the end-to-end journey.

---

## 3. Real-World Walkthrough Examples

### Example A — Traveller Needing Emergency Water / First-Aid
Suppose a traveller is stuck near **HITEC City, Hyderabad** and needs drinking water:
1. They open **SmartMobility AI** → tap **Travel Essentials** (or search `"water"` on the Home Dashboard).
2. They filter by `Drinking Water`, see *Anita Mobility Mart* (`0.9 km` away, `~10 min` ETA, `₹45`), and tap **Request**.
3. On `src/app/essentials/request.tsx`, they select quantity, confirm their drop-off landmark, choose a simulated payment method (`UPI (Simulated)`), and submit.
4. They track the request status (`Requested → Accepted → Preparing → On the way → Delivered`) inside the **Essentials → My Requests** tab.

### Example B — EV Owner Booking & Exchanging a Slot with AI Assistance
Suppose an EV owner driving a **Tata Nexon EV Max** (`CCS2`) wants to charge at 6:00 PM:
1. They open the **EV Charge** tab (`src/app/(tabs)/ev.tsx`), filter by `CCS2` and station type (`All Types | Public | Community | Home`), and view stations sorted by **Haversine distance**.
2. They tap **Check Slots & Book** (`src/app/ev/book.tsx`), pick a date, slot, and duration.
3. Before confirming, the **Logistic Regression ML model** (`predictCancellationRisk` in `src/services/cancellationRiskService.ts`) calculates `P(cancel)` (e.g., `18% Low` vs `74% High`). If risk is `High`, the app explains why (e.g., long lead time or distance) and suggests **Lower-Risk Compatible Alternatives**.
4. If their plans change later, they open **Swap / Exchange** (`src/app/ev/exchange.tsx`), where incoming peer swap requests are ranked using the **Compatibility Score** (`35% Distance + 30% Time Overlap + 20% Connector Match + 15% Duration Fit`), or they can list their own slot for two-sided approval.

### Example C — AI Demand Forecasting
Before leaving, the user checks **AI Insights** (`src/app/(tabs)/analytics.tsx`) to see hourly demand curves (`computeDemandForecast`), peak congestion windows (6 PM – 8 PM), corridor wait estimates, and the 4-model ML benchmark.

---

## 4. Target Users & Beneficiaries
| Stakeholder | Role in App | Key Benefit |
|---|---|---|
| **EV Users / Travellers** | Primary end-users | Discover essentials & compatible chargers, avoid peak waits, swap slots |
| **Charger Owners** | Home / Community hosts | List idle residential chargers via **Charger Owner Portal** (`src/app/owner/index.tsx`) |
| **Platform Admin** | System supervisor | Monitor utilisation, high-risk cancellation alerts & disputes via **Admin Dashboard** (`src/app/admin/index.tsx`) |
| **Society / Grid** | Indirect beneficiary | Smoother charging demand and fewer wasted idle slots |

---

## 5. Main Objectives
1. Unify **Travel Essentials** and **Public / Community / Home EV Charging** in a single mobile-first app.
2. Compute accurate great-circle distances using the **Haversine formula**.
3. Predict reservation cancellations (`f(X) → P(cancel)`) using a trained **Logistic Regression** classifier and recommend lower-risk alternatives.
4. Enable **two-sided peer-to-peer slot exchange** scored by a transparent **Compatibility Score**.
5. Provide **AI Demand Insights** with hourly forecasting and corridor wait-time estimates.
