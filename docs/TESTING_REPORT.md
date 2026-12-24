# Testing & Validation Report

## 1. TypeScript Typechecking
- **Command:** `npx tsc --noEmit`
- **Result:** Passed with exit code `0` (zero TypeScript errors across all existing and new files).

## 2. Python ML Pipeline Execution (`ml/train_cancellation_model.py`)
- **Dataset:** 5,000 simulated reservation records generated (`ml/charge_swap_reservations_5000.csv`), 27.56% cancellation rate, 150 missing values imputed with column median, 80/20 stratified split (4,000 train / 1,000 test).
- **Hold-Out Test & 5-Fold Stratified CV Results (`ml/model_metrics.json`):**

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | 5-Fold CV F1 |
|---|---|---|---|---|---|---|
| **Logistic Regression (Selected)** | **0.717** | **0.491** | **0.656** | **0.561** | **0.759** | **0.544** |
| Decision Tree | 0.673 | 0.437 | 0.638 | 0.518 | 0.704 | 0.486 |
| Random Forest | 0.749 | 0.545 | 0.543 | 0.544 | 0.747 | 0.509 |
| Gradient Boosting | 0.755 | 0.615 | 0.301 | 0.404 | 0.740 | 0.422 |

## 3. Backend & Algorithm Verification
- **Haversine Distance (`haversine_km(17.4435, 78.3772, 17.4501, 78.3810)`):** Returned `0.84 km`.
- **Logistic Regression Inference (`predict_cancel_risk`):**
  - Low-risk booking (Public DC Fast, 30 min lead time, 0.84 km, rating 4.7): `probability = 0.1759` (`18%`, `Low`).
  - High-risk booking (Home AC Slow, 420 min lead time, 11.5 km, rating 3.5, weekend): `probability = 0.9953` (`100%`, `High`).

## 4. Unverified / Runtime Scope Notes
- Interactive UI rendering on an Android emulator or physical Expo Go device was not executed in this headless CLI session; Expo Router screens, Zustand store actions, and TypeScript types were verified via `npx tsc --noEmit`.
- `npx expo lint` was not completed because the workspace had no pre-installed ESLint config and attempted to install `eslint` / `eslint-config-expo` interactively; cancelled to avoid adding unrequested dependencies to `package.json`.
