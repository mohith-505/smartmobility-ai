# 17 — Complete Project Viva & Interview Preparation

## A. 30-Second Introduction
> "SmartMobility AI is a cross-platform Expo React Native mobile and web app built with TypeScript, Zustand, and Python scikit-learn. It unifies two everyday mobility needs—nearby Travel Essentials delivery and EV Charging slot booking—while solving wasted charging slots through a trained Logistic Regression cancellation-risk model, Haversine distance matching, and a compatibility-scored peer-to-peer slot exchange system."

## B. 2–3 Minute Evaluation Pitch
> "EV drivers face two major problems: peak-hour charging congestion and wasted slots caused by last-minute cancellations, while residential chargers sit idle. Our project, SmartMobility AI (CHARGE-SWAP), addresses this in one dark-themed mobile platform. Users can discover Public, Community, and Home chargers sorted by Haversine distance, check live ML cancellation-risk predictions before booking, and receive lower-risk alternative recommendations if their booking is flagged high-risk. If plans change, users can swap slots with peers using a weighted Compatibility Score (35% Haversine distance, 30% time overlap, 20% connector match, 15% duration fit) with two-sided approval. Alongside EV charging, travellers can order water, food, first-aid, and cables from nearby providers, while Charger Owners and Platform Admins have dedicated portals."

## C. 5-Minute Technical Explanation
> "The app uses a local-first React Native + Expo Router architecture written in strict TypeScript, with global state managed by Zustand and persisted in AsyncStorage. The UI uses a locked 4-colour Stealth Black (`#05080B`), Deep Slate (`#0E1A24`), Electric Cyan (`#0084F0`), and White (`#FFFFFF`) token system, with custom SVG charts (`DemandChart`) and an interactive Hyderabad grid (`HyderabadMap`). On the AI/ML side, `ml/train_cancellation_model.py` generates 5,000 reservation records, imputes missing values with medians, one-hot encodes categoricals, applies `StandardScaler`, and evaluates Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting using 5-fold stratified CV. Logistic Regression achieved the best Recall (0.656), F1 (0.561), and ROC-AUC (0.759), and its exact `StandardScaler` and `LogisticRegression` weights are exported to `src/data/cancellationModelWeights.json` for zero-latency offline inference in `cancellationRiskService.ts` as well as a Python REST API in `backend/app.py`."

---

## D. Critical Evaluator Questions (With Honest, Accurate Answers)

1. **Why did you choose this project?** To solve peak-hour EV charger congestion and unused cancelled slots while assisting travellers with urgent roadside essentials.
2. **What problem does it solve?** Idle residential chargers, manual connector/distance checking, unpredicted booking cancellations, and fragmented travel assistance.
3. **Why combine travel assistance and EV charging?** EV charging takes 30–60 minutes; drivers waiting at stations are the exact audience that needs hydration, meals, and emergency accessories.
4. **Where exactly is AI used?** Two places: (a) a trained **Logistic Regression** binary classifier (`cancellationRiskService.ts`) predicting `P(cancel)` with feature attributions, and (b) a **weighted moving-average** hourly demand forecaster (`demandForecastService.ts`).
5. **Is your AI model actually trained?** Yes—`ml/train_cancellation_model.py` trains 4 scikit-learn models on 5,000 simulated records (`4,000` train / `1,000` test) and exports the trained weights to `src/data/cancellationModelWeights.json`.
6. **How do you predict EV charging demand?** `computeDemandForecast()` applies a 3-point weighted moving average (`0.2 * prev + 0.6 * curr + 0.2 * next`) scaled by area multipliers on sample Hyderabad hourly series.
7. **What happens if two users book the same slot?** Locally, `bookChargingSlot()` in `useAppStore.ts` checks `slot.isAvailable` and duplicate `Confirmed` reservations. In production, a PostgreSQL partial unique index or row lock (`SELECT ... FOR UPDATE`) is required for multi-user concurrency.
8. **How does reservation exchange work?** Users view incoming swaps scored by `computeExchangeCompatibilityScore()` (35% Haversine, 30% time, 20% connector, 15% duration) or propose a swap via `proposeExchangeRequest()`, requiring two-sided approval.
9. **How is location determined?** `expo-location` requests foreground GPS permission (`locationService.ts`), falling back to `DEMO_LOCATION` (HITEC City: `17.4435, 78.3772`) if denied or unavailable.
10. **Is the application using real-time data?** No—stations, items, payments, and the 5,000-row ML dataset are simulated for the prototype, and this is transparently labeled in the UI and docs.
11. **What are the major limitations?** Simulated data, local `AsyncStorage` persistence instead of a hosted multi-user DB, and custom SVG map instead of live Google Maps SDK.
12. **How would you scale it for thousands of users?** Deploy FastAPI + PostgreSQL/PostGIS, Redis caching for slot locks, OCPP charger webhooks, and EAS cloud builds.
13. **What makes this project different?** Combining Home/Community charger sharing, weighted Compatibility Score slot exchange, and explainable ML cancellation-risk prediction in one app.
14. **What would you improve in 6 months?** Real OCPP station feeds, Razorpay/Stripe payments, FCM push notifications, and retraining the ML model on live user bookings.

---

## E. 50+ Viva & Technical Interview Questions

### Architecture & Stack (1–12)
1. **What is Expo Router?** File-based routing for React Native where files in `src/app/` automatically become screens.
2. **Why TypeScript over JavaScript?** Static type checking (`npx tsc --noEmit`) catches property mismatches (like `StationType` or `Reservation` fields) at compile time.
3. **Why Zustand instead of Redux?** Minimal boilerplate, direct hook selectors (`useAppStore(s => s.reservations)`), and built-in `persist` middleware for `AsyncStorage`.
4. **What is `AsyncStorage`?** Asynchronous key-value storage for React Native (persisted as `localStorage` on Web).
5. **What is `merge` in Zustand `persist`?** A custom hydration function we added in `useAppStore.ts` to backfill new fields (`stationType`, `rating`) onto older cached station objects.
6. **Why `react-native-svg` for charts and maps?** Works identically on Android, iOS, and Web without native map API keys.
7. **What is `SafeAreaView`?** Ensures UI content doesn't overlap device notches, status bars, or home indicators.
8. **How does the bottom navigation gradient work?** `GradientSurface` renders an SVG `LinearGradient` (`#05080B → #0E1A24 → #0084F0`) inside `tabBarBackground` in `src/app/(tabs)/_layout.tsx`.
9. **What is the Three-Layer Architecture in your project?** Presentation (`src/app/`), Application (`src/services/` + `backend/app.py`), and Data/ML (`hyderabadDemoData.ts`, `AsyncStorage`, `ml/`).
10. **How does `backend/app.py` run without Flask or FastAPI?** Uses Python's built-in `http.server` (`HTTPServer`, `BaseHTTPRequestHandler`) and `json`/`math` modules.
11. **What happens on app launch?** `src/app/index.tsx` animates for 1.2s and routes to `/(tabs)`, `/auth`, or `/onboarding`.
12. **How are `owner` and `admin` portals integrated without cluttering the tab bar?** Registered as Stack routes in `src/app/_layout.tsx` and linked from `src/app/(tabs)/profile.tsx`.

### AI, ML & Algorithms (13–30)
13. **What is the Haversine formula?** Great-circle distance between two `(lat, lon)` points on a sphere of radius $R = 6371\text{ km}$.
14. **Why binary classification for cancellation risk?** Target `cancelled` is `0` (kept) or `1` (cancelled), and we want a calibrated probability `P(cancel)`.
15. **Why `class_weight='balanced'` in Logistic Regression?** Adjusts class weights inversely proportional to class frequencies so the minority cancelled class (27.56%) isn't ignored.
16. **Why `StandardScaler` before Logistic Regression?** Logistic Regression uses gradient-based optimization and regularization; scaling numeric features to zero mean and unit variance ensures fair weight comparison and faster convergence.
17. **Why One-Hot Encoding with `drop='first'`?** Converts `charger_type` and `station_type` into binary columns while avoiding the dummy variable trap (multicollinearity).
18. **Why median imputation for missing values?** Distance and lead time are right-skewed, so the median is more robust to outliers than the mean.
19. **Why stratified 80/20 split?** Preserves the exact cancellation ratio in both the 4,000 training and 1,000 test records.
20. **Why choose Logistic Regression over Gradient Boosting here?** Gradient Boosting had higher accuracy (`0.755`) but poor recall (`0.301`), missing ~70% of cancellations. Logistic Regression achieved the highest **Recall (0.656)**, **F1 (0.561)**, and **ROC-AUC (0.759)**.
21. **Why is Recall more important than Accuracy here?** Missing a real cancellation wastes a charging slot; a false alarm only triggers a harmless alternative-slot suggestion.
22. **What is ROC-AUC?** Area Under the Receiver Operating Characteristic curve—measures how well the model separates cancelled vs. kept bookings across all thresholds (`0.759`).
23. **What is 5-Fold Stratified Cross-Validation?** Splits training data into 5 balanced folds, training on 4 and validating on 1 each time; mean F1 was `0.544`.
24. **How does offline ML inference work in TypeScript?** `cancellationRiskService.ts` imports `cancellationModelWeights.json`, applies `(x - mean) / scale`, computes $z = w_0 + \sum w_i \tilde{x}_i$, and applies sigmoid $\frac{1}{1 + e^{-z}}$.
25. **How do you explain a prediction to the user?** By ranking per-feature log-odds contributions $w_i \tilde{x}_i$ (`topDrivers`), showing which factors increased or decreased risk.
26. **Which feature has the strongest positive weight?** `lead_time_min` (`+0.787`) followed by `station_type_Home` (`+0.727`) and `distance_km` (`+0.466`).
27. **How is the Exchange Compatibility Score calculated?** `0.35 * distanceScore + 0.30 * timeOverlapScore + 0.20 * connectorScore + 0.15 * durationFitScore`.
28. **When is an exchange marked Eligible?** When connectors match (`connectorScore === 100`) and `totalScore >= 55`.
29. **How does `computeDemandForecast()` work?** Applies a 3-point weighted moving average (`0.2, 0.6, 0.2`) with area multipliers.
30. **What is the limitation of a weighted moving average?** It cannot capture unexpected external shocks (weather, holidays, grid outages) without real historical telemetry.

### EV Charging, Essentials, Security & Testing (31–50)
31. **What connector types are supported?** `CCS2`, `Type 2`, `CHAdeMO`, and `Bharat DC-001`.
32. **How is estimated charging cost calculated?** `max(120, round(round(speedKw * (durationMin / 60) * 0.55) * pricePerKwhInr))`.
33. **How does `addOwnerStation()` work?** Validates inputs, prepends the new `Home`/`Community` station to `chargingStations`, generates slots for `DEMO_DATES`, and emits a notification.
34. **What can an Admin do in `admin/index.tsx`?** View station/booking/utilisation/swap KPIs, inspect active high-risk bookings (`>= 58%`), and mark disputes as `Resolved`.
35. **How does `proposeExchangeRequest()` enforce two-sided approval?** It creates a `Pending` `ExchangeRequest`; the reservation is only updated to `'Exchanged'` when `respondToExchangeRequest(id, 'Accepted')` is called.
36. **How does Travel Essentials track order status?** `advanceRequestStatus()` steps through `Requested → Accepted → Preparing → On the way → Delivered`.
37. **How are inventory counts updated?** `createItemRequest()` decrements `availableQty` and updates `inStock`.
38. **What happens if GPS permission is denied?** `resolveUserLocation()` catches the denial and returns `DEMO_LOCATION` (HITEC City, Hyderabad).
39. **Are real payments processed?** No—`UPI (Simulated)`, `Card (Simulated)`, and `Cash on Delivery` are demo simulations with clear disclaimers.
40. **How would you secure passwords in production?** Hash passwords on the backend with Argon2/bcrypt and store short-lived JWTs in `expo-secure-store`.
41. **What TypeScript check did you run?** `npx tsc --noEmit` (passed with 0 errors).
42. **How do you reset demo data if state gets messy?** Tap **Reset Hyderabad Demo Data** in `Profile` (`resetDemoData()`).
43. **What is `useMemo` used for in `ev.tsx` and `book.tsx`?** Memoizes filtered station lists and ML risk predictions so they only recompute when dependencies change.
44. **What is `useLocalSearchParams`?** Expo Router hook that reads URL query parameters like `stationId` in `book.tsx` or `itemId` in `request.tsx`.
45. **How does `ScreenHeader` show unread notification counts?** Subscribes to `useAppStore(s => s.notifications.filter(n => !n.read).length)`.
46. **What is the difference between `router.push` and `router.replace`?** `push` adds a screen to the back stack; `replace` swaps the current screen (used after login or booking confirmation).
47. **How do you start the project on Android?** `npx expo start --android` (or scan the QR code in Expo Go).
48. **How do you start the Python REST API?** `python backend/app.py` (listens on port `8000`).
49. **How do you retrain the ML model?** `python ml/train_cancellation_model.py` (regenerates CSV, metrics, and `src/data/cancellationModelWeights.json`).
50. **What is the single biggest upgrade needed for commercial launch?** Replacing local `AsyncStorage` with a multi-user PostgreSQL + FastAPI backend and live OCPP charger telemetry.
