# 15 — Future Development Roadmap

## Phase 1: Immediate Improvements (Priority: High)
- **Automated Unit & Component Tests:** Add Jest + React Native Testing Library tests for `cancellationRiskService.ts`, `exchangeMatchingService.ts`, and `useAppStore.ts`.
- **UI/UX Polish:** Add pull-to-refresh on `ev.tsx` and `essentials.tsx`, plus toast feedback on exchange proposals.

## Phase 2: Real-World Integrations (Priority: High)
- **Live Maps:** Replace `HyderabadMap` SVG with `react-native-maps` (Google Maps SDK) using an `EXPO_PUBLIC_GOOGLE_MAPS_API_KEY`.
- **Real Payment Gateway:** Integrate Razorpay or Stripe for UPI/Card checkout instead of simulated payments.
- **Push Notifications:** Integrate `expo-notifications` + Firebase Cloud Messaging (FCM) for real-time swap approvals and delivery updates.
- **Live Charger Availability:** Connect to OCPP 1.6/2.0.1 station APIs or Open Charge Map.

## Phase 3: Advanced AI/ML (Priority: Medium)
- **Real Booking Dataset Retraining:** Retrain `train_cancellation_model.py` on real production booking logs; evaluate XGBoost/LightGBM if non-linear patterns emerge.
- **Dynamic Pricing & Route Planning:** Recommend charging stops along multi-city routes factoring in live traffic and battery SoC.
- **Full SHAP Explanations:** Replace linear log-odds attributions with TreeSHAP if moving to ensemble models.

## Phase 4: Platform Expansion (Priority: Medium)
- **Dedicated Provider & Owner Apps:** Separate verification workflows (KYC, charger safety checks) for Home/Community hosts and Travel Essentials vendors.
- **Ratings, Reviews & Fraud Detection:** Flag fake swap requests or repeated no-shows.

## Phase 5: Production Deployment (Priority: High for Commercial Launch)
- **Backend & Database:** Migrate `backend/app.py` to **FastAPI** + **PostgreSQL** (with PostGIS for geospatial queries and partial unique indexes for slot concurrency).
- **CI/CD & Store Release:** Use **EAS Build** (`npx eas-cli@latest build`) for signed Android `.aab` / Play Store deployment.
