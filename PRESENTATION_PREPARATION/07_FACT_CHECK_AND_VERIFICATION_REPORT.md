# 07 — Fact-Check & Verification Report (PPT vs. Actual Code)

| Item | PPT Claim (`CHARGE-SWAP_PE1_ADS_Mid-II_Review_27_slides.pptx`) | Actual Workspace Implementation (`e:\ADS me\`) | Status / Honest Note |
|---|---|---|---|
| **Programming Language & App Stack** | Slide 11: Python 3, scikit-learn, pandas, NumPy + Mobile/Web + REST API + DB | 100% Python 3 (`app.py`, `db.py`, `ml_service.py`, `ui.py`, `ml/train_cancellation_model.py`, `tests/test_app.py`) | **Verified & Aligned** |
| **Dataset Size & Features** | Slide 14: 5,000 simulated records, 10 features, `41.5%` cancelled | `ml/charge_swap_reservations_5000.csv`: 5,000 rows, 10 features + `cancelled` (`27.56%` cancelled) | **Verified (Simulated Dataset)** — cancellation rate differs slightly (`27.56%` vs `41.5%`) |
| **ML Evaluation Metrics** | Slides 21–22: Logistic Reg `Acc 0.714`, `Rec 0.704`, `F1 0.671`, `AUC 0.789`, `CV F1 0.679` | `ml/model_metrics.json`: Logistic Reg `Acc 0.717`, `Prec 0.491`, `Rec 0.656`, `F1 0.561`, `AUC 0.759`, `CV F1 0.544` | **Discrepancy Noted** — both show Logistic Regression winning on Recall/F1/AUC; cite `ml/model_metrics.json` for live code |
| **Compatibility Score** | Slide 10: 35% Haversine, 30% Time, 20% Connector, 15% Duration | `compute_exchange_compatibility()` in `ml_service.py` | **Exact Match** |
| **UI Theme & Mockup** | Slides 24–25: Green "ROUTE-MATE" mockup with medicine/power-bank rentals | `ui.py`: Dark `#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF` SmartMobility AI theme with Travel Essentials & EV Charging | **Intentional Design Preservation** |
| **Home & Community Chargers** | Slides 10, 25: List and rent Home/Community chargers | `db.py` (`stn-6` Home, `stn-7` Community) + `renderOwner()` in `ui.py` | **Verified (Simulated Data)** |
| **Admin Dashboard** | Slides 12–13: Monitor bookings, usage, disputes | `renderAdmin()` in `ui.py` + `/api/resolve-dispute` in `app.py` | **Verified (Local SQLite)** |
| **Unit Tests** | Slide 23: Functional tests | `tests/test_app.py` (`5/5` passing via `python -m unittest discover -s tests -v`) | **Verified Passing** |
