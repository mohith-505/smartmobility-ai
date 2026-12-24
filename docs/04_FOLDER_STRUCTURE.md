# 04 — Complete Folder & File Structure (Python 3)

```text
e:\ADS me\
├── app.py                             # Main Python 3 HTTP server & REST API (:8501)
├── db.py                              # SQLite schema, connection helper & Hyderabad seed data
├── ml_service.py                      # Haversine, Logistic Regression, Compatibility Score & Demand Forecast
├── ui.py                              # Mobile-frame dark UI renderer (#05080B / #0E1A24 / #0084F0 / #FFFFFF)
├── smartmobility.db                   # SQLite database file (auto-created on startup)
├── requirements.txt                   # Python ML dependencies (scikit-learn, pandas, numpy)
├── README.md                          # Project overview, run/test commands & doc index
├── backend/
│   └── app.py                         # Standalone ML/Haversine microservice (:8000)
├── ml/
│   ├── train_cancellation_model.py    # 5,000-record dataset generator + 4-model scikit-learn trainer
│   ├── charge_swap_reservations_5000.csv
│   ├── cancellationModelWeights.json  # Exported StandardScaler + LogisticRegression weights
│   └── model_metrics.json             # Accuracy, Precision, Recall, F1, ROC-AUC, 5-fold CV
├── tests/
│   └── test_app.py                    # Python unittest suite (5 tests)
└── docs/                              # Complete learning, architecture & PPT compliance docs
```
