# 02 — Exact 5-Minute Presentation Script (All 27 PPT Slides)

**Total Duration:** `05:00` (**300 seconds**) across all 27 slides of `CHARGE-SWAP_PE1_ADS_Mid-II_Review_27_slides.pptx`.

---

### Slide 1 — Professional Elective – 1 Applied Data Science Mid-II Review
- **Time allocation:** `00:00 – 00:05` (5s)
- **What to show:** Title header.
- **What to explain:** "Good morning respected faculty and evaluators. We are Batch 4 from Section B presenting our Applied Data Science Mid-II Review."
- **Key takeaway:** Confident, brisk opening.
- **Presentation tip:** Smile, make eye contact, move immediately to Slide 2.

### Slide 2 — Project Title & Evaluators
- **Time allocation:** `00:05 – 00:12` (7s)
- **What to show:** Project title and evaluator names.
- **What to explain:** "Our project is SmartMobility AI — an AI-driven app for essential travel assistance and EV slot booking, under Internal Expert Mr. Vishnu Vardhan and Evaluator Dr. Devender Nayak."
- **Key takeaway:** Clear project identity.
- **Presentation tip:** Acknowledge evaluators briefly without reading designations word-for-word.

### Slide 3 — Batch – 4 Team Members
- **Time allocation:** `00:12 – 00:17` (5s)
- **What to show:** Team roll numbers.
- **What to explain:** "Our team includes V. Manisha, Neerav Reddy, and myself, Saikam Mohith."
- **Key takeaway:** Team introduction.
- **Presentation tip:** Keep it under 5 seconds.

### Slide 4 — Problem Statement
- **Time allocation:** `00:17 – 00:32` (15s)
- **What to show:** Bullet points on EV charging pain points.
- **What to explain:** "As EVs grow, drivers still struggle with crowded stations, long wait times, and finding compatible connectors nearby. Worse, booked slots often go unused when users cancel last minute, while private home and community chargers sit idle without a shared platform."
- **Key takeaway:** Unused cancelled slots + unshared residential chargers = wasted capacity.
- **Presentation tip:** Emphasize *unused cancelled slots*—that sets up your ML model.

### Slide 5 — Problem Objective & Formulation
- **Time allocation:** `00:32 – 00:47` (15s)
- **What to show:** Binary classification formulation (`f(X) -> P(cancel)`).
- **What to explain:** "Our goal is to predict reservation cancellations before they happen using binary classification—taking 10 booking features like lead time, distance, and station type to output a cancellation probability. We also recommend nearby compatible chargers using Haversine distance and enable two-sided slot swaps."
- **Key takeaway:** `f(X) -> P(cancel)` evaluated by Recall, F1, and ROC-AUC.
- **Presentation tip:** Mention *Recall* matters most because missing a cancellation wastes a slot.

### Slide 6 — Stakeholder Analysis
- **Time allocation:** `00:47 – 00:57` (10s)
- **What to show:** Stakeholder table.
- **What to explain:** "Our platform serves EV users who save wait time, charger owners who monetize idle home chargers, station operators who get demand alerts, and platform admins who monitor disputes."
- **Key takeaway:** Multi-stakeholder ecosystem.
- **Presentation tip:** Focus on EV Users and Charger Owners as primary actors.

### Slide 7 — Literature Survey (1/2)
- **Time allocation:** `00:57 – 01:05` (8s)
- **What to show:** References [1]–[4].
- **What to explain:** "Our design builds on Sinnott's 1984 Haversine formula for GPS distance, and compares Logistic Regression, Random Forests, and Gradient Boosting for classification."
- **Key takeaway:** Grounded in established distance and classification literature.
- **Presentation tip:** Do not read citation years slowly; summarize the 2 core ideas.

### Slide 8 — Literature Survey (2/2)
- **Time allocation:** `01:05 – 01:13` (8s)
- **What to show:** References [5]–[8].
- **What to explain:** "We use Scikit-learn for model training and evaluation, with SMOTE as an option for class imbalance and SHAP-style feature attributions to explain why a booking is high-risk."
- **Key takeaway:** Explainable ML using Scikit-learn.
- **Presentation tip:** Mention explainability connects directly to user trust.

### Slide 9 — Existing System
- **Time allocation:** `01:13 – 01:25` (12s)
- **What to show:** Limitations list.
- **What to explain:** "Today's EV apps only show public stations on a first-come, first-served basis. Cancellations are manual, slots aren't re-offered, there's no peer slot swapping, and home chargers aren't supported."
- **Key takeaway:** Current apps lack prediction, swapping, and residential chargers.
- **Presentation tip:** Contrast sharply with Slide 10.

### Slide 10 — Proposed System
- **Time allocation:** `01:25 – 01:40` (15s)
- **What to show:** Compatibility Score diagram (35% / 30% / 20% / 15%).
- **What to explain:** "SmartMobility AI unifies public, home, and community chargers with travel essentials. For slot exchanges, we compute a Compatibility Score combining 35% Haversine distance, 30% time overlap, 20% connector match, and 15% duration fit, requiring two-sided approval."
- **Key takeaway:** 35/30/20/15% Compatibility Score + ML risk + unified chargers.
- **Presentation tip:** Point directly at the 4 coloured boxes in the diagram.

### Slide 11 — System Requirements
- **Time allocation:** `01:40 – 01:48` (8s)
- **What to show:** Hardware & Software columns.
- **What to explain:** "Our stack runs on Python 3, scikit-learn, pandas, and NumPy, backed by a REST API and SQLite database, accessible from any standard browser or smartphone."
- **Key takeaway:** Lightweight Python 3 + ML stack.
- **Presentation tip:** Keep it concise; don't read RAM numbers.

### Slide 12 — System Design
- **Time allocation:** `01:48 – 02:00` (12s)
- **What to show:** End-to-end flowchart.
- **What to explain:** "A user logs in, searches chargers, selects a slot, and before confirming, the booking passes through our ML risk model. High-risk bookings trigger alternative suggestions or peer exchange offers, while owners list chargers and admins monitor disputes."
- **Key takeaway:** Risk model sits directly inside the booking flow.
- **Presentation tip:** Trace left-to-right across the flowchart.

### Slide 13 — System Architecture
- **Time allocation:** `02:00 – 02:12` (12s)
- **What to show:** Three-Layer Design diagram.
- **What to explain:** "We follow a three-layer architecture: the Presentation Layer for EV users, owners, and admins; the Application REST API layer for search, booking, matching, and ML prediction; and the Data Layer storing users, stations, reservations, and notifications."
- **Key takeaway:** Loosely coupled 3-layer design.
- **Presentation tip:** Mention the ML model can be updated without changing the UI.

### Slide 14 — Dataset Collection & Description
- **Time allocation:** `02:12 – 02:24` (12s)
- **What to show:** 10-feature dataset table.
- **What to explain:** "For the prototype, we generated 5,000 simulated reservation records with 10 features—including hour, Haversine distance, charger type and speed, price, duration, lead time, station type, rating, and weekend—to predict the binary `cancelled` target."
- **Key takeaway:** 5,000 simulated records, 10 input features.
- **Presentation tip:** Be honest that the dataset is simulated for the prototype.

### Slide 15 — Data Preprocessing & Transformation
- **Time allocation:** `02:24 – 02:34` (10s)
- **What to show:** 6-step preprocessing pipeline.
- **What to explain:** "We imputed 150 missing rating and distance values with the column median, applied range checks, one-hot encoded charger and station types, standardized numeric features with `StandardScaler`, and used a stratified 80/20 split—4,000 train and 1,000 test."
- **Key takeaway:** Clean, leak-free stratified preprocessing pipeline.
- **Presentation tip:** Highlight why `StandardScaler` is essential for Logistic Regression.

### Slide 16 — Exploratory Data Analysis
- **Time allocation:** `02:34 – 02:46` (12s)
- **What to show:** Peak demand bar chart & cancellation by station chart.
- **What to explain:** "EDA shows peak demand occurs between 5 PM and 9 PM, peaking at 6 PM. AC Fast is the most common charger, and Home chargers show the highest cancellation rate compared to public stations."
- **Key takeaway:** Evening peak (6 PM) & higher Home charger cancellations.
- **Presentation tip:** Point to the highlighted orange bars (17:00–21:00).

### Slide 17 — Statistical Analysis & Correlation
- **Time allocation:** `02:46 – 02:56` (10s)
- **What to show:** Correlation heatmap.
- **What to explain:** "Lead time has the strongest positive correlation with cancellation—slots booked far ahead are cancelled more—followed by distance, while higher-rated stations are cancelled less."
- **Key takeaway:** Lead time and distance drive cancellations.
- **Presentation tip:** Note that correlation shows association, not causation.

### Slide 18 — Central Tendency & Statistical Measures
- **Time allocation:** `02:56 – 03:04` (8s)
- **What to show:** Mean/Median/Std table & histograms.
- **What to explain:** "Distance and lead time are both right-skewed—mean lead time is 110 minutes versus a 76-minute median—which is why median imputation was the right choice."
- **Key takeaway:** Right-skewed distributions justify median imputation.
- **Presentation tip:** Connect this directly back to Slide 15.

### Slide 19 — Algorithm Selection & Justification
- **Time allocation:** `03:04 – 03:18` (14s)
- **What to show:** 4-algorithm comparison table.
- **What to explain:** "We compared Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting. We selected Logistic Regression because it gives well-calibrated probabilities, interpretable feature weights, fast real-time inference, and the best Recall and ROC-AUC."
- **Key takeaway:** Logistic Regression wins on interpretability + Recall + AUC.
- **Presentation tip:** Emphasize real-time speed inside the booking flow.

### Slide 20 — Machine Learning Model Development
- **Time allocation:** `03:18 – 03:30` (12s)
- **What to show:** Pipeline diagram & feature importance chart.
- **What to explain:** "Our pipeline chains `StandardScaler` into `LogisticRegression` with `class_weight='balanced'` on 4,000 training rows, validated with 5-fold stratified cross-validation. Lead time and distance are the top predictors."
- **Key takeaway:** Balanced class weights + 5-fold stratified CV.
- **Presentation tip:** Point to the top two bars on the feature importance chart.

### Slide 21 — Model Evaluation & Performance Metrics
- **Time allocation:** `03:30 – 03:45` (15s)
- **What to show:** Metrics comparison chart & table.
- **What to explain:** "On 1,000 unseen test records, Logistic Regression achieved the strongest balance of Recall, F1, and ROC-AUC. While Gradient Boosting had higher raw accuracy, it missed far more actual cancellations—so Logistic Regression is safer for slot recovery."
- **Key takeaway:** Recall & AUC beat raw accuracy for cost-sensitive cancellations.
- **Presentation tip:** Briefly explain why missing cancellations is worse than false alarms.

### Slide 22 — Confusion Matrix & Result Interpretation
- **Time allocation:** `03:45 – 03:58` (13s)
- **What to show:** Confusion matrix & ROC curve.
- **What to explain:** "The confusion matrix and ROC curve show our model catches roughly 7 out of 10 cancellations with strong separation between kept and cancelled slots, while false alarms only trigger a harmless alternative-slot suggestion."
- **Key takeaway:** High cancellation capture with low-cost false positives.
- **Presentation tip:** Point to the True Positive cell and the top ROC curve.

### Slide 23 — Testing & Validation
- **Time allocation:** `03:58 – 04:10` (12s)
- **What to show:** 5-fold CV bar chart & Functional Test table.
- **What to explain:** "Five-fold cross-validation confirms stable F1 across all folds, and our functional tests verify login, Haversine search, double-book-protected booking, cancellation, two-sided exchange, and ML risk scoring."
- **Key takeaway:** Both ML validation and functional unit tests pass.
- **Presentation tip:** Mention our automated Python `unittest` suite passes 5/5 tests.

### Slide 24 — Prototype – 1
- **Time allocation:** `04:10 – 04:22` (12s)
- **What to show:** User screens (Login, Home Dashboard, Essentials).
- **What to explain:** "Here is our user flow: demo login, the unified Home dashboard combining EV charging and Travel Essentials, and nearby essentials discovery with live cost and availability."
- **Key takeaway:** Clean unified entry point for both modules.
- **Presentation tip:** Note that our running Python web app preserves a sleek dark `#05080B` / `#0084F0` theme.

### Slide 25 — Prototype – 2 & Dashboard
- **Time allocation:** `04:22 – 04:37` (15s)
- **What to show:** Charger rental, booking, and Important Measurements dashboard.
- **What to explain:** "Users can browse Home and Community chargers, preview ML cancellation risk during booking, manage swaps in My Bookings, and view platform KPIs—reservations, duration, cost, exchanges, cancellation rate, and utilisation."
- **Key takeaway:** Complete user, owner, and admin analytics loop.
- **Presentation tip:** If doing a live demo, flash the browser tab here for 5 seconds.

### Slide 26 — Conclusion, Limitations & Future Scope
- **Time allocation:** `04:37 – 04:55` (18s)
- **What to show:** Conclusion, Limitations & Future Scope bullets.
- **What to explain:** "In conclusion, SmartMobility AI unifies public, home, and community chargers with travel essentials, compatibility-scored swaps, and Logistic Regression cancellation prediction. Honestly, our prototype uses simulated data and local SQLite storage; next, we plan to integrate live OCPP charger feeds, real payment gateways, and retrain on real community pilot data."
- **Key takeaway:** Honest scope + clear production roadmap.
- **Presentation tip:** Evaluators love honest acknowledgment of simulated data.

### Slide 27 — THANK YOU!
- **Time allocation:** `04:55 – 05:00` (5s)
- **What to show:** Thank You slide.
- **What to explain:** "Thank you for your time. We are happy to answer your questions and show a quick live demo."
- **Key takeaway:** Polished, confident finish at exactly `05:00`.

---

## Complete Timing Table (Exact 300 Seconds)

| Slide | Slide Title | Start | End | Duration |
|---|---|---|---|---|
| 1 | PE-1 Applied Data Science Mid-II Review | 00:00 | 00:05 | 5s |
| 2 | Project Title & Evaluators | 00:05 | 00:12 | 7s |
| 3 | Batch – 4 Team Members | 00:12 | 00:17 | 5s |
| 4 | Problem Statement | 00:17 | 00:32 | 15s |
| 5 | Problem Objective & Formulation | 00:32 | 00:47 | 15s |
| 6 | Stakeholder Analysis | 00:47 | 00:57 | 10s |
| 7 | Literature Survey (1/2) | 00:57 | 01:05 | 8s |
| 8 | Literature Survey (2/2) | 01:05 | 01:13 | 8s |
| 9 | Existing System | 01:13 | 01:25 | 12s |
| 10 | Proposed System | 01:25 | 01:40 | 15s |
| 11 | System Requirements | 01:40 | 01:48 | 8s |
| 12 | System Design | 01:48 | 02:00 | 12s |
| 13 | System Architecture | 02:00 | 02:12 | 12s |
| 14 | Dataset Collection & Description | 02:12 | 02:24 | 12s |
| 15 | Data Preprocessing & Transformation | 02:24 | 02:34 | 10s |
| 16 | Exploratory Data Analysis | 02:34 | 02:46 | 12s |
| 17 | Statistical Analysis & Correlation | 02:46 | 02:56 | 10s |
| 18 | Central Tendency & Statistical Measures | 02:56 | 03:04 | 8s |
| 19 | Algorithm Selection & Justification | 03:04 | 03:18 | 14s |
| 20 | Machine Learning Model Development | 03:18 | 03:30 | 12s |
| 21 | Model Evaluation & Performance Metrics | 03:30 | 03:45 | 15s |
| 22 | Confusion Matrix & Result Interpretation | 03:45 | 03:58 | 13s |
| 23 | Testing & Validation | 03:58 | 04:10 | 12s |
| 24 | Prototype – 1 | 04:10 | 04:22 | 12s |
| 25 | Prototype – 2 & Dashboard | 04:22 | 04:37 | 15s |
| 26 | Conclusion, Limitations & Future Scope | 04:37 | 04:55 | 18s |
| 27 | THANK YOU! | 04:55 | 05:00 | 5s |
| **TOTAL** | **All 27 Slides** | **00:00** | **05:00** | **300s** |
