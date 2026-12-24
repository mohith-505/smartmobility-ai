# 02 — Technology Stack (100% Python 3 — Verified Against Source Code)

| Layer | Technology | Version / Spec | Purpose & Where Used | Essential or Replaceable |
|---|---|---|---|---|
| **Language** | **Python 3** | `3.14.0` | Powers backend, database, ML training/inference, testing, and web UI | Essential |
| **Web Server & REST API** | **Python `http.server`** | Stdlib (`HTTPServer`, `BaseHTTPRequestHandler`) | Serves UI and JSON API endpoints on `http://localhost:8501` (`app.py`, `backend/app.py`) | Replaceable with FastAPI / Flask in production |
| **Database** | **SQLite (`sqlite3`)** | Stdlib | Relational database (`smartmobility.db`, `db.py`) storing users, items, stations, slots, bookings, swaps, disputes, payments, notifications | Essential for local persistence (replaceable with PostgreSQL) |
| **UI Layer** | **Python HTML/CSS/SVG Renderer** | `ui.py` (`render_html()`) | Mobile-frame dark UI (`#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`) with custom SVG Hyderabad Map & Demand Chart | Replaceable with Flet / React / native mobile |
| **ML Training** | **scikit-learn, pandas, NumPy** | `requirements.txt` | Trains & evaluates 4 classifiers on 5,000 records (`ml/train_cancellation_model.py`) | Essential for ML training |
| **ML Inference & Geo** | **Python `math` + `json`** | `ml_service.py` | Runs Logistic Regression `P(cancel)`, Haversine distance, Compatibility Score, and Demand Forecast | Essential |
| **Testing** | **Python `unittest`** | Stdlib | Automated unit & integration tests (`tests/test_app.py`) | Essential |

## Simulated vs. Real Components
- **Real:** SQLite database persistence (`smartmobility.db`), scikit-learn ML training & evaluation, Haversine distance, Compatibility Score math, Python `unittest` suite.
- **Simulated:** Hyderabad station availability, item providers, demo authentication, and simulated UPI/Card/COD payments.
