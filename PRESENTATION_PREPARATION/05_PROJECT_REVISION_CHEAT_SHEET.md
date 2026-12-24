# 05 — Project Revision Cheat Sheet

## 30-Second Pitch
> "SmartMobility AI is a Python 3, SQLite, and scikit-learn platform that unifies Public, Community, and Home EV charging with on-demand Travel Essentials. It uses the Haversine formula to find nearby chargers, a trained Logistic Regression model to predict booking cancellations before they happen, and a weighted Compatibility Score (`35%` distance, `30%` time, `20%` connector, `15%` duration) to enable two-sided peer slot exchanges."

---

## Quick Facts
- **Project Title:** AI-Driven Mobile App for Essential Assistance and EV Slot Booking (**SmartMobility AI / CHARGE-SWAP**)
- **Problem:** Crowded EV hubs, unused cancelled slots, no access to Home/Community chargers, and urgent roadside essential needs.
- **Architecture:** 3-Layer Python 3 (`ui.py` Presentation → `app.py` + `ml_service.py` Application/ML → `db.py` + `smartmobility.db` SQLite Data).
- **Database:** 11 SQLite tables (`smartmobility.db`), seeded with 7 stations, 84 slots, 8 travel items, 2 exchange requests, 1 dispute.
- **ML Pipeline (`ml/train_cancellation_model.py`):** 5,000 simulated records (`4,000` train / `1,000` test), median imputation, `OneHotEncoder`, `StandardScaler`, Logistic Regression (`class_weight='balanced'`).
- **Actual Measured ML Results (`ml/model_metrics.json`):** Accuracy `0.717`, Precision `0.491`, **Recall `0.656`**, **F1 `0.561`**, **ROC-AUC `0.759`**, 5-Fold CV F1 `0.544`.
- **Important Algorithms:** Haversine distance (`6371 km`), Logistic Regression sigmoid `P(cancel)`, Compatibility Score (`35/30/20/15%`), Weighted Moving Average (`0.2, 0.6, 0.2`).
- **Limitations:** Simulated datasets/stations/payments, local SQLite storage, no live OCPP hardware or real payment gateway.
- **Future Scope:** FastAPI + PostgreSQL/PostGIS, live OCPP charger telemetry, Razorpay/Stripe, FCM push notifications.

## 3 Strongest Points
1. **End-to-End Working Python 3 + SQLite + scikit-learn System** (not just static slides—live web app + `5/5` passing unit tests).
2. **Explainable Cost-Sensitive ML** (Logistic Regression chosen for highest Recall & AUC, with per-feature risk drivers).
3. **Unique Two-Sided Slot Exchange** with a transparent `35/30/20/15%` Compatibility Score.

## 3 Potential Weaknesses Evaluators May Spot
1. **Simulated Data:** 5,000-row ML dataset and Hyderabad station/item records are simulated.
2. **PPT vs. Code Metric Difference:** PPT Slides 21–22 show `F1 0.671 / AUC 0.789` from an earlier notebook run, while the workspace `ml/model_metrics.json` measures `F1 0.561 / AUC 0.759`.
3. **Single-Server Local Persistence:** Uses local SQLite rather than a multi-user cloud PostgreSQL deployment.
