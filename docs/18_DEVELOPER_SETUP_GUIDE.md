# 18 — Developer Setup & Maintenance Guide (Python 3 on Windows)

## 1. Prerequisites
- **Python 3** (`3.10+`, verified on `3.14.0`)
- **Google Chrome** (or any modern browser)
- Optional for retraining the ML model: `pip install -r requirements.txt` (`scikit-learn`, `pandas`, `numpy`)

## 2. Run, Test & Retrain Commands

### Start the Application
```powershell
python app.py
```
Open **http://localhost:8501** in Chrome. Press `Ctrl + C` in the terminal to stop.

### Run Unit & Integration Tests
```powershell
python -m unittest discover -s tests -v
```

### Retrain the ML Cancellation-Risk Model
```powershell
pip install -r requirements.txt
python ml/train_cancellation_model.py
```
Regenerates `ml/charge_swap_reservations_5000.csv`, `ml/model_metrics.json`, and `ml/cancellationModelWeights.json`.

## 3. Where to Edit Specific Features
- **Database Schema & Seed Data:** Edit `db.py` (delete `smartmobility.db` or click **Reset SQLite Demo Data** in Profile to re-seed).
- **ML Risk, Haversine, Compatibility & Demand Logic:** Edit `ml_service.py`.
- **API Endpoints & Business Logic:** Edit `app.py`.
- **UI Screens, Charts & Map:** Edit `ui.py` (keep `#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF` CSS variables intact).
- **Automated Tests:** Add test methods to `tests/test_app.py`.
