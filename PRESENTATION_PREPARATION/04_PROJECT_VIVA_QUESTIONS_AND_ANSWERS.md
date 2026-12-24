# 04 — Project Viva Questions & Answers (32 Questions)

## A. Basic Project Questions
1. **What is SmartMobility AI?**
   - *Short:* A Python 3 web, SQLite, and ML platform unifying EV slot booking, peer slot exchange, and travel essentials delivery.
   - *Detailed:* It solves peak-hour EV congestion and unused cancelled slots by predicting cancellation risk, opening Home/Community chargers, and enabling compatibility-scored slot swaps.
   - *Code:* `app.py`, `db.py`, `ml_service.py`, `ui.py`.
2. **Why did you choose this topic?**
   - *Short:* EV adoption is rising, but charging anxiety and wasted slots remain major unsolved pain points.
   - *Detailed:* Combining ML cancellation prediction with peer slot exchange and travel essentials addresses both commuter convenience and charger utilisation.
   - *Code:* PPT Slides 4–5.
3. **Why combine Travel Essentials and EV Charging?**
   - *Short:* EV charging takes 30–60 minutes—drivers waiting at stations are the exact users who need water, meals, or cables.
   - *Detailed:* Unifying both avoids app-switching and increases platform engagement during charging sessions.
   - *Code:* `renderHome()` and `renderEssentials()` in `ui.py`.
4. **Who are the target users?**
   - *Short:* EV drivers/travellers, Home/Community charger owners, and platform admins.
   - *Detailed:* Each role has dedicated workflows inside the app (`ev`/`essentials`, `owner`, `admin`).
   - *Code:* `ui.py`, `app.py`.
5. **What makes it different from PlugShare or Tata Power EZ Charge?**
   - *Short:* Residential Home/Community sharing, ML cancellation-risk prediction, and 35/30/20/15% compatibility-scored slot exchange.
   - *Detailed:* Existing apps only list public stations first-come, first-served without predicting no-shows or allowing peer swaps.
   - *Code:* `ml_service.py`, PPT Slide 9–10.
6. **What are the main objectives?**
   - *Short:* Predict cancellations, recommend Haversine-nearest compatible chargers, enable two-sided slot swaps, and open residential chargers.
   - *Detailed:* All objectives are implemented in `ml_service.py` and `app.py`.
   - *Code:* PPT Slide 5.

## B. Technical Questions
7. **Which programming language and stack did you use?**
   - *Short:* 100% Python 3 (`http.server`, `sqlite3`, `scikit-learn`, `pandas`, `numpy`, `unittest`).
   - *Detailed:* Python powers the web server (`app.py`), relational database (`db.py`), ML training (`ml/train_cancellation_model.py`), inference (`ml_service.py`), and UI (`ui.py`).
   - *Code:* `requirements.txt`, `app.py`.
8. **Why select this tech stack?**
   - *Short:* Python 3 natively supports `scikit-learn` ML training, `sqlite3` persistence, and zero-dependency HTTP serving.
   - *Detailed:* It keeps the entire system in one language, avoiding separate Node/Python runtime mismatches.
   - *Code:* `app.py`, `ml_service.py`.
9. **Explain the system architecture.**
   - *Short:* Three-layer architecture: Presentation (`ui.py`), Application/ML (`app.py` + `ml_service.py`), and Data (`db.py` + `smartmobility.db`).
   - *Detailed:* Chrome sends JSON `fetch()` requests to `app.py`, which runs validation/ML logic and persists to SQLite.
   - *Code:* `app.py`, `db.py`, `ui.py`.
10. **Explain the database schema.**
    - *Short:* 11 relational SQLite tables in `smartmobility.db`.
    - *Detailed:* Includes `users`, `travel_items`, `item_requests`, `charging_stations`, `charging_slots`, `reservations`, `exchange_requests`, `disputes`, `payments`, `notifications`, and `saved_stations`.
    - *Code:* `init_db()` in `db.py`.
11. **How does the frontend communicate with the backend?**
    - *Short:* Via HTTP `GET` and `POST` JSON REST endpoints on `http://localhost:8501/api/*`.
    - *Detailed:* `ui.py` calls `api('/api/book-slot', ...)` etc., and `SmartMobilityHandler` in `app.py` returns updated SQLite state.
    - *Code:* `SmartMobilityHandler` in `app.py`.
12. **How is Haversine distance calculated?**
    - *Short:* Great-circle distance between two `(lat, lon)` coordinates using Earth radius `6371 km`.
    - *Detailed:* Implemented in `compute_haversine_km()` (`ml_service.py`) based on Sinnott (1984).
    - *Code:* `compute_haversine_km()` in `ml_service.py`.

## C. AI/ML Questions
13. **Where is AI/ML used in the project?**
    - *Short:* Cancellation-risk prediction (`Logistic Regression`) and hourly demand forecasting (`Weighted Moving Average`).
    - *Detailed:* Logistic Regression runs during slot booking (`POST /api/predict-risk`), while Weighted Moving Average powers `AI Insights`.
    - *Code:* `ml_service.py`, `ml/train_cancellation_model.py`.
14. **Which ML algorithm is deployed and why?**
    - *Short:* Logistic Regression (`class_weight='balanced'`, `max_iter=1000`).
    - *Detailed:* It achieved the highest Recall (`0.656`), F1 (`0.561`), and ROC-AUC (`0.759`) on our 1,000-record test split while staying fast and interpretable.
    - *Code:* `ml/model_metrics.json`, `ml/train_cancellation_model.py`.
15. **What dataset was used for training?**
    - *Short:* 5,000 simulated reservation records (`4,000` train, `1,000` test) with 10 input features.
    - *Detailed:* Stored in `ml/charge_swap_reservations_5000.csv` with 150 missing values imputed by median.
    - *Code:* `generate_dataset()` in `ml/train_cancellation_model.py`.
16. **How does prediction work at runtime?**
    - *Short:* `predict_cancellation_risk()` standardizes numeric inputs with saved means/scales, applies one-hot encoding, and computes $\sigma(w_0 + \sum w_i \tilde{x}_i)$.
    - *Detailed:* Also ranks `w_i * x_i` to explain top risk drivers (e.g., `lead_time_min`, `distance_km`).
    - *Code:* `predict_cancellation_risk()` in `ml_service.py`.
17. **How did you evaluate the models?**
    - *Short:* Stratified 80/20 hold-out test (Accuracy, Precision, Recall, F1, ROC-AUC, Confusion Matrix) + 5-fold stratified CV.
    - *Detailed:* Logistic Regression scored `0.544` 5-fold CV F1 and `0.759` ROC-AUC.
    - *Code:* `ml/train_cancellation_model.py`, `ml/model_metrics.json`.
18. **What happens if the model makes a false positive prediction?**
    - *Short:* It only shows a harmless warning and suggests a lower-risk alternative slot—it never blocks the user from booking.
    - *Detailed:* False negatives (missed cancellations) are costlier because they leave chargers idle, which is why we prioritized Recall.
    - *Code:* `renderBook()` in `ui.py`.
19. **How does demand forecasting work?**
    - *Short:* 3-point Weighted Moving Average (`0.2 * prev + 0.6 * curr + 0.2 * next`) with Hyderabad area multipliers.
    - *Detailed:* Explicitly labeled as a simulated baseline estimate in the UI.
    - *Code:* `compute_demand_forecast()` in `ml_service.py`.
20. **How does the Exchange Compatibility Score work?**
    - *Short:* `35%` Haversine distance + `30%` time overlap + `20%` connector match + `15%` duration fit.
    - *Detailed:* Marked `Eligible` when connectors match and total score `>= 55`.
    - *Code:* `compute_exchange_compatibility()` in `ml_service.py`.

## D. Application Functionality
21. **Explain the main modules.**
    - *Short:* Travel Essentials, EV Charging & Booking, Reservation Exchange, AI Insights, Charger Owner Portal, Admin Dashboard.
    - *Detailed:* All modules share the SQLite backend in `app.py` and `db.py`.
    - *Code:* `ui.py`, `app.py`.
22. **How are bookings processed and double-bookings prevented?**
    - *Short:* `/api/book-slot` checks `charging_slots.is_available` and checks for any existing `Confirmed` reservation on that `slot_id`.
    - *Detailed:* Atomically marks `is_available = 0`, inserts into `reservations` and `payments`, and commits to SQLite.
    - *Code:* `/api/book-slot` in `app.py`.
23. **How does slot cancellation work?**
    - *Short:* `/api/cancel-reservation` sets reservation status to `Cancelled` and resets `charging_slots.is_available = 1`.
    - *Detailed:* Immediately makes the slot bookable again.
    - *Code:* `/api/cancel-reservation` in `app.py`.
24. **How does two-sided slot exchange work?**
    - *Short:* User A posts a `Pending` swap via `/api/propose-exchange`; User B accepts/rejects via `/api/respond-exchange`.
    - *Detailed:* On `Accepted`, the target reservation updates to the offered station/time/connector with status `Exchanged`.
    - *Code:* `app.py`.
25. **How is data persisted across restarts?**
    - *Short:* Stored in SQLite (`smartmobility.db`).
    - *Detailed:* Survives server restarts; can be restored to initial state via `POST /api/reset`.
    - *Code:* `db.py`.
26. **What happens on invalid user input?**
    - *Short:* Backend endpoints return HTTP `400` with a clear JSON `error` message displayed in the UI.
    - *Detailed:* Validated in `/api/login`, `/api/request-item`, `/api/book-slot`, and `/api/add-station`.
    - *Code:* `app.py`.

## E. Limitations & Future Scope
27. **What are the current limitations?**
    - *Short:* Simulated datasets/stations/payments, local SQLite storage, and no live OCPP charger hardware feed.
    - *Detailed:* Also lacks a separate delivery-rider app or Blinkit-style vendor portal.
    - *Code:* `README.md`, `db.py`.
28. **What challenges did you face?**
    - *Short:* Balancing Recall vs. Accuracy on imbalanced cancellation data and keeping ML inference fast and explainable.
    - *Detailed:* Solved using `class_weight='balanced'` Logistic Regression and exporting standardized weights to JSON.
    - *Code:* `ml/train_cancellation_model.py`.
29. **What would you improve next?**
    - *Short:* Live OCPP station APIs, Razorpay/Stripe payments, PostgreSQL/PostGIS, and retraining on real user bookings.
    - *Detailed:* Also add JWT + bcrypt authentication and FCM push notifications.
    - *Code:* `docs/15_FUTURE_ROADMAP.md`.
30. **How would you deploy and scale this in the real world?**
    - *Short:* Move from `http.server` + SQLite to FastAPI + PostgreSQL/PostGIS + Redis slot locks + cloud hosting.
    - *Detailed:* Use PostgreSQL partial unique indexes (`UNIQUE (slot_id) WHERE status = 'Confirmed'`) for multi-user concurrency.
    - *Code:* `docs/07_EV_CHARGING_MODULE.md`.
31. **How do you test the project?**
    - *Short:* Run `python -m unittest discover -s tests -v`.
    - *Detailed:* Tests SQLite seed counts, Haversine distance, ML low/high risk ordering, Compatibility Score, and Demand Forecast (`5/5` passing).
    - *Code:* `tests/test_app.py`.
32. **Are you using any external paid APIs right now?**
    - *Short:* No—everything runs locally on Python 3 + SQLite + scikit-learn with zero external API keys required.
    - *Detailed:* Custom SVG map replaces Google Maps SDK for reliable offline demos.
    - *Code:* `ui.py`, `app.py`.
