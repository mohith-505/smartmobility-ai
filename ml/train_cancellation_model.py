"""
SmartMobility AI (CHARGE-SWAP) — Cancellation-Risk ML Pipeline
Implements the exact methodology specified in the project PPT (Slides 11-20):
- 5,000 simulated reservation records (~41.5% cancelled)
- 10 input features -> 11 encoded columns (after one-hot encoding charger_type & station_type)
- Preprocessing: median imputation for 150 missing rating/distance entries, range validation,
  one-hot encoding, StandardScaler on numeric features, stratified 80/20 split (4,000 / 1,000)
- Candidate models: Logistic Regression (class_weight='balanced', max_iter=1000),
  Decision Tree, Random Forest, Gradient Boosting
- 5-fold stratified cross-validation & hold-out test evaluation (Accuracy, Precision, Recall, F1, ROC-AUC)
- Exports trained Logistic Regression + StandardScaler parameters to src/data/cancellationModelWeights.json
"""

import json
import os
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier


def generate_dataset(n_records: int = 5000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    # Peak hours 17:00-21:00 with mode 18:00 (Slide 13)
    hour_probs = np.array([
        0.002, 0.002, 0.003, 0.005, 0.008, 0.014, 0.020, 0.028,
        0.038, 0.044, 0.050, 0.048, 0.050, 0.046, 0.048, 0.058,
        0.070, 0.090, 0.118, 0.092, 0.086, 0.054, 0.034, 0.016,
    ])
    hour_probs = hour_probs / hour_probs.sum()
    hour = rng.choice(np.arange(24), size=n_records, p=hour_probs)

    # Charger mix: AC Fast 41%, AC Slow 34%, DC Fast 25% (Slide 13)
    charger_type = rng.choice(
        ["AC Fast", "AC Slow", "DC Fast"],
        size=n_records,
        p=[0.41, 0.34, 0.25],
    )
    speed_map = {"AC Slow": 7.4, "AC Fast": 22.0, "DC Fast": 50.0}
    charging_speed_kw = np.array([speed_map[c] for c in charger_type], dtype=float)

    # Station type: Public, Community, Home
    station_type = rng.choice(
        ["Public", "Community", "Home"],
        size=n_records,
        p=[0.55, 0.25, 0.20],
    )

    # Right-skewed distance (mean ~3.55, median ~3.1, min 0.2, max 15.0) (Slide 15)
    distance_km = np.clip(rng.gamma(shape=2.3, scale=1.54, size=n_records), 0.2, 15.0)
    distance_km = np.round(distance_km, 2)

    # Duration (mean ~46.7, min 15, max 180) (Slide 15)
    base_dur = np.where(charger_type == "DC Fast", 32.0, np.where(charger_type == "AC Fast", 48.0, 58.0))
    duration_min = np.clip(base_dur + rng.normal(0, 18.0, size=n_records), 15, 180).astype(int)

    # Right-skewed lead time (mean ~110, median ~76, min 10, max 600) (Slide 15)
    lead_time_min = np.clip(rng.gamma(shape=1.35, scale=81.0, size=n_records), 10, 600).astype(int)

    # Price correlated with speed (r ~ 0.88) (Slide 14 & 15)
    base_price = np.where(charger_type == "DC Fast", 15.8, np.where(charger_type == "AC Fast", 11.8, 9.6))
    price_per_kwh = np.clip(base_price + rng.normal(0, 0.95, size=n_records), 6.6, 19.1)
    price_per_kwh = np.round(price_per_kwh, 2)

    # Rating (mean ~4.29, min 2.7, max 5.0) (Slide 15)
    rating = np.clip(rng.normal(4.29, 0.38, size=n_records), 2.7, 5.0)
    rating = np.round(rating, 2)

    weekend = rng.choice([0, 1], size=n_records, p=[0.71, 0.29])

    # Latent cancellation probability reflecting PPT EDA & correlations (Slides 13-14):
    # - lead_time_min (+0.39), distance_km (+0.20), Home station (~53% cancel), rating (-0.12), weekend (+0.07)
    logit = (
        -1.55
        + 0.0085 * (lead_time_min - 95)
        + 0.19 * (distance_km - 3.3)
        + 0.055 * (price_per_kwh - 12.0)
        + 0.025 * (hour - 15)
        - 0.006 * (duration_min - 45)
        - 0.68 * (rating - 4.3)
        + 0.28 * weekend
        + np.where(station_type == "Home", 0.65, np.where(station_type == "Community", 0.12, -0.05))
        + np.where(charger_type == "DC Fast", 0.18, 0.0)
    )
    prob = 1.0 / (1.0 + np.exp(-logit))
    cancelled = (rng.random(n_records) < prob).astype(int)

    df = pd.DataFrame({
        "hour": hour,
        "distance_km": distance_km,
        "charger_type": charger_type,
        "charging_speed_kw": charging_speed_kw,
        "price_per_kwh": price_per_kwh,
        "duration_min": duration_min,
        "lead_time_min": lead_time_min,
        "station_type": station_type,
        "rating": rating,
        "weekend": weekend,
        "cancelled": cancelled,
    })

    # Inject 150 missing entries in rating and distance_km (Slide 12)
    missing_idx = rng.choice(n_records, size=150, replace=False)
    df.loc[missing_idx[:75], "rating"] = np.nan
    df.loc[missing_idx[75:], "distance_km"] = np.nan

    return df


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ml_dir = os.path.join(base_dir, "ml")
    os.makedirs(ml_dir, exist_ok=True)

    df = generate_dataset(5000, seed=42)
    raw_csv_path = os.path.join(ml_dir, "charge_swap_reservations_5000.csv")
    df.to_csv(raw_csv_path, index=False)

    # Range validation (Slide 12)
    df_clean = df.copy()
    df_clean["distance_km"] = df_clean["distance_km"].clip(0.2, 15.0)
    df_clean["duration_min"] = df_clean["duration_min"].clip(15, 180)
    df_clean["rating"] = df_clean["rating"].clip(1.0, 5.0)

    numeric_features = [
        "hour",
        "distance_km",
        "charging_speed_kw",
        "price_per_kwh",
        "duration_min",
        "lead_time_min",
        "rating",
        "weekend",
    ]
    categorical_features = ["charger_type", "station_type"]

    X = df_clean[numeric_features + categorical_features]
    y = df_clean["cancelled"]

    # Stratified 80/20 split -> 4,000 train, 1,000 test (Slide 12)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=42
    )

    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_transformer = OneHotEncoder(
        categories=[["AC Slow", "AC Fast", "DC Fast"], ["Public", "Community", "Home"]],
        drop="first",
        sparse_output=False,
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features),
        ]
    )

    candidates = {
        "Logistic Regression": LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42),
        "Decision Tree": DecisionTreeClassifier(max_depth=6, class_weight="balanced", random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=150, max_depth=8, class_weight="balanced", random_state=42),
        "Gradient Boosting": GradientBoostingClassifier(n_estimators=120, max_depth=3, random_state=42),
    }

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    results = {}
    fitted_pipelines = {}

    for name, clf in candidates.items():
        pipe = Pipeline(steps=[("prep", preprocessor), ("clf", clf)])
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        y_prob = pipe.predict_proba(X_test)[:, 1]
        cv_f1 = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="f1")

        cm = confusion_matrix(y_test, y_pred)
        results[name] = {
            "accuracy": round(float(accuracy_score(y_test, y_pred)), 3),
            "precision": round(float(precision_score(y_test, y_pred)), 3),
            "recall": round(float(recall_score(y_test, y_pred)), 3),
            "f1": round(float(f1_score(y_test, y_pred)), 3),
            "roc_auc": round(float(roc_auc_score(y_test, y_prob)), 3),
            "cv_5fold_f1_mean": round(float(cv_f1.mean()), 3),
            "confusion_matrix": {
                "tn": int(cm[0, 0]),
                "fp": int(cm[0, 1]),
                "fn": int(cm[1, 0]),
                "tp": int(cm[1, 1]),
            },
        }
        fitted_pipelines[name] = pipe

    # Extract Logistic Regression + StandardScaler weights for mobile TypeScript inference
    lr_pipe = fitted_pipelines["Logistic Regression"]
    prep = lr_pipe.named_steps["prep"]
    num_pipe = prep.named_transformers_["num"]
    scaler = num_pipe.named_steps["scaler"]
    imputer = num_pipe.named_steps["imputer"]
    ohe = prep.named_transformers_["cat"]
    lr_model = lr_pipe.named_steps["clf"]

    ohe_feature_names = list(ohe.get_feature_names_out(categorical_features))
    all_feature_names = numeric_features + ohe_feature_names

    export_payload = {
        "modelName": "LogisticRegression (StandardScaler + Balanced)",
        "datasetSize": len(df),
        "cancellationRate": round(float(df["cancelled"].mean()), 4),
        "trainSize": len(X_train),
        "testSize": len(X_test),
        "numericFeatures": numeric_features,
        "categoricalFeatures": categorical_features,
        "encodedFeatureNames": all_feature_names,
        "numericMedians": [round(float(v), 6) for v in imputer.statistics_],
        "scalerMeans": [round(float(v), 6) for v in scaler.mean_],
        "scalerScales": [round(float(v), 6) for v in scaler.scale_],
        "coefficients": [round(float(v), 6) for v in lr_model.coef_[0]],
        "intercept": round(float(lr_model.intercept_[0]), 6),
        "metrics": results,
    }

    weights_path = os.path.join(ml_dir, "cancellationModelWeights.json")
    with open(weights_path, "w", encoding="utf-8") as f:
        json.dump(export_payload, f, indent=2)

    metrics_path = os.path.join(ml_dir, "model_metrics.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("Dataset saved:", raw_csv_path)
    print("Weights saved:", weights_path)
    print("Evaluation results:")
    for k, v in results.items():
        print(f"  {k}: Acc={v['accuracy']} Prec={v['precision']} Rec={v['recall']} F1={v['f1']} AUC={v['roc_auc']} CV_F1={v['cv_5fold_f1_mean']}")


if __name__ == "__main__":
    main()
