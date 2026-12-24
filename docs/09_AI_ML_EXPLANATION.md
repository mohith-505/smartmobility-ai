# 09 — Artificial Intelligence & Machine Learning

SmartMobility AI implements **two distinct, transparent AI/ML components**:
1. **Binary Classification (`Logistic Regression`)** for **EV Reservation Cancellation-Risk Prediction** (`ml/train_cancellation_model.py` + `src/services/cancellationRiskService.ts`).
2. **Weighted Moving-Average Time-Series Baseline** for **Hourly Demand Forecasting** (`src/services/demandForecastService.ts`).

---

## A. ML Cancellation-Risk Prediction (`f(X) → P(cancel)`)

### 1. Problem Formulation (PPT Slide 3)
- **Type:** Supervised Binary Classification (`y ∈ {0, 1}`, where `1 = cancelled`, `0 = kept`).
- **Input Features $X$ (10 raw inputs → 12 encoded columns after One-Hot Encoding):**
  1. `hour` (0–23)
  2. `distance_km` (Haversine distance in km, `0.2–15.0`)
  3. `charger_type` (`AC Slow`, `AC Fast`, `DC Fast` → OHE `drop='first'`)
  4. `charging_speed_kw` (`7.4`, `22`, `50` kW)
  5. `price_per_kwh` (₹/kWh)
  6. `duration_min` (15–180 min)
  7. `lead_time_min` (minutes between booking & slot start, 10–600)
  8. `station_type` (`Public`, `Community`, `Home` → OHE `drop='first'`)
  9. `rating` (1.0–5.0)
  10. `weekend` (`0` or `1`)

### 2. Data Preprocessing (`ml/train_cancellation_model.py`)
1. **Dataset:** 5,000 simulated reservation records (`ml/charge_swap_reservations_5000.csv`, 27.56% cancellation rate).
2. **Missing Values:** 150 missing entries injected in `rating` and `distance_km` are imputed using `SimpleImputer(strategy='median')`.
3. **Range Validation:** Clips `distance_km` `[0.2, 15.0]`, `duration_min` `[15, 180]`, `rating` `[1.0, 5.0]`.
4. **Encoding & Scaling:** `OneHotEncoder(drop='first')` for categoricals; `StandardScaler` ($z = \frac{x - \mu}{\sigma}$) for numeric features.
5. **Split:** Stratified 80/20 split → `4,000` training records, `1,000` test records.

### 3. Mathematical Model & Explainability
For a standardized feature vector $\tilde{x}$, Logistic Regression computes the log-odds $z$ and probability $P(\text{cancel})$:
$$z = w_0 + \sum_{i=1}^{12} w_i \tilde{x}_i, \qquad P(\text{cancel} \mid X) = \sigma(z) = \frac{1}{1 + e^{-z}}$$
- **Risk Tiers (`cancellationRiskService.ts`):** `High` ($\ge 0.58$), `Moderate` ($0.40\text{–}0.57$), `Low` ($< 0.40$).
- **Linear Feature Attributions (SHAP-inspired):** Each feature's contribution to the log-odds is $c_i = w_i \tilde{x}_i$. Positive $c_i$ increases risk (e.g., `lead_time_min` weight `+0.787`, `station_type_Home` `+0.727`, `distance_km` `+0.466`), while negative $c_i$ decreases risk (e.g., `rating` `-0.304`).
- **Alternative Recommendations:** When `isHighRisk` is true, `recommendAlternativeSlots()` ranks nearby compatible stations by lowest predicted cancellation probability.

### 4. Actual Measured Evaluation Results (`ml/model_metrics.json`)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | 5-Fold CV F1 |
|---|---|---|---|---|---|---|
| **Logistic Regression (Selected)** | **0.717** | **0.491** | **0.656** | **0.561** | **0.759** | **0.544** |
| Decision Tree | 0.673 | 0.437 | 0.638 | 0.518 | 0.704 | 0.486 |
| Random Forest | 0.749 | 0.545 | 0.543 | 0.544 | 0.747 | 0.509 |
| Gradient Boosting | 0.755 | 0.615 | 0.301 | 0.404 | 0.740 | 0.422 |

> **Why Logistic Regression Was Selected:** Cancellations are the cost-sensitive class. Logistic Regression achieved the highest **Recall (0.656)**, **F1 (0.561)**, and **ROC-AUC (0.759)** while remaining lightweight and directly interpretable.

---

## B. Hourly Demand Forecasting (`demandForecastService.ts`)

Uses a **3-point Weighted Moving Average** with an area multiplier $m_{\text{area}}$ (`1.06` HITEC City, `1.02` Gachibowli, `0.88` other, `1.0` All Hyderabad) on `HISTORICAL_HOURLY_SERIES`:
$$\hat{D}_t = \min\Big(98,\ \text{round}\big((0.2 D_{t-1} + 0.6 D_t + 0.2 D_{t+1}) \times m_{\text{area}}\big)\Big)$$
$$\text{Estimated Wait (min)} = \max\left(2,\ \text{round}\left(\frac{\hat{D}_t}{100} \times 24\right)\right)$$
- **Numerical Example (6 PM):** If $D_{4\text{PM}}=64$, $D_{6\text{PM}}=88$, $D_{8\text{PM}}=82$ and $m_{\text{area}}=1.0$:
  $\hat{D}_{6\text{PM}} = \text{round}(0.2(64) + 0.6(88) + 0.2(82)) = \text{round}(12.8 + 52.8 + 16.4) = 82$. (Note: `hyderabadDemoData.ts` seeds `88` at 6 PM and `computeDemandForecast` smooths neighbors dynamically.)

---

## C. AI Prediction Workflow Diagram

```mermaid
flowchart LR
    Train["Offline: train_cancellation_model.py (5,000 rows)"] --> Export["Export StandardScaler + LogisticRegression weights -> cancellationModelWeights.json"]
    Export --> Mobile["Mobile Inference: cancellationRiskService.ts"]
    Slot["User selects Date, Slot & Duration in book.tsx"] --> Mobile
    Mobile --> Prob["Compute P(cancel) + Top Feature Drivers"]
    Prob -->|P >= 0.58| Rec["recommendAlternativeSlots()"]
    Prob -->|P < 0.58| Confirm["Proceed to Booking"]
```

---

## D. Honest AI Limitations
- The cancellation-risk model is trained on a **5,000-record simulated dataset**, not live production bookings.
- The hourly demand forecast is a **rule-based weighted moving average** on sample Hyderabad series, explicitly labeled as a simulated baseline in `analytics.tsx`.
