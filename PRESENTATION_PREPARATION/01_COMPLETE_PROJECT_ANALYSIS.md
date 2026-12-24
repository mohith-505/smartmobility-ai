# 01 — Complete Project Analysis: SmartMobility AI (CHARGE-SWAP)

**PPT Selected:** `CHARGE-SWAP_PE1_ADS_Mid-II_Review_27_slides.pptx` (27 slides, KG Reddy College of Engineering & Technology, PE-1 Applied Data Science Mid-II Review, Section B, Batch 4).  
**Application Inspected:** 100% Python 3 web + SQLite + scikit-learn application in `e:\ADS me\` (`app.py`, `db.py`, `ml_service.py`, `ui.py`, `ml/train_cancellation_model.py`, `tests/test_app.py`, `backend/app.py`).

---

## 1. What is SmartMobility AI & What Problem Does It Solve?
SmartMobility AI (aligned with the **CHARGE-SWAP** presentation) is a unified platform that combines:
1. **EV Charging Discovery, Booking & Slot Exchange:** Helps EV owners find **Public**, **Community**, and **Home** chargers sorted by **Haversine distance**, check **ML cancellation-risk predictions (`P(cancel)`)**, book slots without double-booking, and swap slots with peers using a weighted **Compatibility Score** (`35%` Distance + `30%` Time + `20%` Connector + `15%` Duration).
2. **Travel Essentials Assistance:** Lets travellers order nearby drinking water, food, first-aid kits, emergency safety gear, and charging cables with simulated checkout and status tracking.
3. **Role Portals:** Includes a **Charger Owner Portal** (list Home/Community chargers) and a **Platform Admin Dashboard** (monitor high-risk bookings & resolve disputes).

---

## 2. How the Application Works (End-to-End Flow)
1. **Startup:** Running `python app.py` calls `init_db()` in `db.py`, creating `smartmobility.db` (11 SQLite tables) and seeding 7 Hyderabad charging stations, 84 slots, 8 travel items, and demo reservations/exchanges/disputes.
2. **Frontend-Backend Communication:** `ui.py` renders a dark-themed mobile-frame UI (`#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`) in Chrome at `http://localhost:8501`. User actions trigger `fetch()` JSON calls (`GET /api/state`, `POST /api/book-slot`, `POST /api/predict-risk`, etc.) handled by `SmartMobilityHandler` in `app.py`.
3. **AI/ML Execution:**
   - **Offline Training (`ml/train_cancellation_model.py`):** Generates 5,000 reservation records (`ml/charge_swap_reservations_5000.csv`), preprocesses them (`SimpleImputer`, range clipping, `OneHotEncoder`, `StandardScaler`), compares 4 `scikit-learn` models, and exports the winning **Logistic Regression** weights to `ml/cancellationModelWeights.json`.
   - **Live Inference (`ml_service.py`):** Computes `P(cancel)` (`Low < 40%`, `Moderate 40–57%`, `High >= 58%`) + top feature drivers, Haversine distance, Compatibility Score, and a **Weighted Moving Average** hourly demand forecast.

---

## 3. Honest Implementation Status

| Feature | Status | Details |
|---|---|---|
| **Haversine Distance & Compatibility Score** | **Fully Implemented** | `compute_haversine_km()` & `compute_exchange_compatibility()` in `ml_service.py` |
| **ML Cancellation-Risk Model** | **Fully Implemented (Simulated Dataset)** | Trained via `scikit-learn` on 5,000 simulated records; live inference in `ml_service.py` |
| **SQLite Database & CRUD** | **Fully Implemented** | 11 tables in `smartmobility.db` (`db.py`, `app.py`) |
| **Charger Owner Portal & Admin Dashboard** | **Fully Implemented (Local)** | `renderOwner()` & `renderAdmin()` in `ui.py` backed by SQLite |
| **Travel Essentials, EV Stations & Payments** | **Simulated** | Simulated Hyderabad providers, stations, slots, and UPI/Card/COD payments |
| **Demand Forecasting** | **Simulated Baseline** | 3-point Weighted Moving Average on 8 sample hourly points |
| **Live OCPP / Google Maps / Razorpay** | **Planned Future Work** | Not connected to external paid APIs |
