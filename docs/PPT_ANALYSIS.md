# PPT Analysis — SmartMobility AI (CHARGE-SWAP)

**Presentation:** KG Reddy College of Engineering & Technology — Professional Elective - 1 (Applied Data Science) Mid-II Review, Section B, Batch No: 4  
**Project Title (Slide 1):** AI-Driven Mobile App for Essential Assistance and EV Slot Booking (`CHARGE-SWAP`)  
**Total Slides Inspected:** 24

## 1. Team & Evaluation Context (Slide 1)
- **Internal Expert:** Mr. Vishnu Vardhan (CSE - AI & ML)
- **Project Evaluator:** Dr. Devender Nayak N (HOD CSE - AI & ML)
- **Team Members:** V. Manisha (24QM1A66C4), Neerav Reddy (24QM1A66B2), Saikam Mohith (24QM1A66A8)

## 2. Problem Statement & Objectives (Slides 2–3)
- **Problem Statement:** EV adoption is rising, but users face limited charging slot availability, long wait times at busy stations, difficulty finding compatible chargers nearby, unused booked slots when plans change, limited residential charging access, and no unified platform for private/community chargers.
- **Objectives:**
  1. Predict reservation cancellations before they happen (`f(X) -> P(cancel)`).
  2. Recommend compatible alternative slots and nearby chargers using Haversine distance.
  3. Enable peer-to-peer slot exchange with two-sided approval.
  4. Open home and community chargers to EV users in residential areas.
  5. Reduce waiting time and improve charger utilisation.
  6. Keep the ML model fast, explainable, and easy to integrate via an API.

## 3. Stakeholders & Research Gap (Slides 4–7)
- **Stakeholders (Slide 4):** EV Users, Charger Owners, Station Operators, Platform Admin, Society / Grid.
- **Literature Survey (Slides 5–6):** Sinnott (1984) Haversine; Hosmer & Lemeshow (2000) Logistic Regression; Breiman (2001) Random Forests; Friedman (2001) Gradient Boosting; Chawla et al. (2002) SMOTE; Pedregosa et al. (2011) Scikit-learn; Chen & Guestrin (2016) XGBoost; Lundberg & Lee (2017) SHAP.
- **Compatibility Score Formula (Slide 7):**
  - Distance (Haversine): **35%**
  - Time overlap: **30%**
  - Connector match: **20%**
  - Duration fit: **15%**
  - Only eligible matches are shown.

## 4. System Requirements & Architecture (Slides 8–10)
- **Hardware (Slide 8):** Android 8+ / iOS 14+ with GPS; Server (4 vCPU, 8 GB RAM, 50 GB); Dev PC (8 GB RAM+).
- **Software (Slide 8):** Python 3, scikit-learn, pandas, NumPy; Mobile app framework + REST API backend; Relational / NoSQL DB, Maps API.
- **Functional Requirements (Slide 8):** Register/login, search & filter chargers, book/cancel/exchange slots, owner listing, admin dashboard, notifications.
- **Non-Functional Requirements (Slide 8):** Response time < 2s, secure authentication & data privacy, scalable, available, easy to use.
- **Three-Layer Architecture (Slide 10):**
  - **Presentation Layer:** EV User Mobile App, Charger Owner Portal, Admin Dashboard.
  - **Application Layer (REST API):** Auth & Profiles, Station Search, Reservation Manager, Exchange Matcher, ML Cancel-Risk Model.
  - **Data & External Services:** Users DB, Stations & Chargers DB, Reservations & Exchange DB, Maps / GPS API, Notification Service.

## 5. Dataset, Preprocessing & ML Pipeline (Slides 11–20)
- **Dataset (Slide 11):** 5,000 simulated reservation records, 10 input features (`hour`, `distance_km`, `charger_type` [AC Slow / AC Fast / DC Fast], `charging_speed_kw` [7.4 / 22 / 50 kW], `price_per_kwh`, `duration_min`, `lead_time_min`, `station_type` [Public / Community / Home], `rating`, `weekend`), binary target `cancelled`.
- **Preprocessing (Slide 12):** Median imputation for 150 missing `rating` and `distance_km` entries; range validation (`distance_km <= 15`, `duration_min` 15–180, `rating` 1–5); one-hot encoding for `charger_type` and `station_type`; `StandardScaler` on numeric features; stratified 80/20 split (4,000 train / 1,000 test).
- **EDA & Correlations (Slides 13–15):** Peak demand 17:00–21:00 (mode 18:00); Home chargers show highest cancellation rate; `lead_time_min` and `distance_km` positively correlate with cancellation, `rating` negatively correlates.
- **Model Selection & Evaluation (Slides 16–20):** Logistic Regression (`class_weight='balanced'`, `max_iter=1000`) compared against Decision Tree, Random Forest, and Gradient Boosting using Accuracy, Precision, Recall, F1, ROC-AUC, Confusion Matrix, and 5-fold stratified CV.

## 6. Prototype & KPIs (Slides 21–24)
- **Important Measurements Dashboard (Slide 22):** Total Reservations, Average Charging Duration, Average Charging Cost, Number of Successful Exchanges, Reservation Cancellation Rate, Charger Utilisation Rate, Average Waiting Time.
- **Limitations & Future Scope (Slide 23):** Prototype trained on simulated data; live station/traffic IoT feeds and real-world community pilots are future scope.
- **Ambiguities Recorded:**
  1. Slide 21–22 prototype screenshots show a green-themed "ROUTE-MATE" mockup with item/medicine rentals, whereas the existing codebase is dark-themed **SmartMobility AI** (`#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`). Per user directive, SmartMobility AI's existing visual identity is strictly preserved.
  2. Live backend hosting vs offline mobile demo: resolved by providing both `backend/app.py` REST API and exact exported weights in `src/data/cancellationModelWeights.json` for offline TypeScript inference.
