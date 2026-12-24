# SmartMobility AI (Python 3 Edition)

> **"One Platform. Smarter Travel. Easier Charging."**

A **100% Python 3** web application, REST API, SQLite database, and Machine Learning system connecting travellers, nearby essential item providers, and Public/Community/Home EV charging stations in **Hyderabad, Telangana, India**.

---

## Problem Statement & Objectives

Electric vehicle adoption is growing rapidly, yet drivers still face:
- Limited slot availability during peak evening hours (5 PM – 9 PM) and long wait times.
- Difficulty finding compatible connectors (`CCS2`, `Type 2`, `CHAdeMO`, `Bharat DC-001`) nearby.
- Wasted charging slots due to last-minute cancellations and no-shows.
- Lack of access to residential **Home** and **Community** chargers.
- Urgent need for travel essentials (drinking water, food, first-aid kits, charging cables) during transit.

**Objectives:**
1. Unify **Travel Essentials** and **Public / Community / Home EV Charging** in one platform.
2. Compute great-circle distances using the **Haversine formula** (Sinnott 1984).
3. Predict reservation cancellations (`f(X) -> P(cancel)`) using **Logistic Regression** and suggest lower-risk alternatives.
4. Enable **two-sided peer-to-peer slot exchange** ranked by a weighted **Compatibility Score** (`35%` Distance, `30%` Time, `20%` Connector, `15%` Duration).
5. Provide **AI Demand Insights**, a **Charger Owner Portal**, and a **Platform Admin Dashboard**.

---

## Key Features

- **EV User / Traveller Hub:** Home dashboard, Travel Essentials marketplace & simulated checkout, EV Discovery (Map + List + `Public`/`Community`/`Home` filters), Slot Booking with live ML cancellation-risk check, Reservations & Slot Exchange, AI Demand Insights, and Notifications.
- **Charger Owner Portal:** List Home and Community chargers with input validation and auto-generated slots.
- **Platform Admin Dashboard:** Monitor stations, bookings, high-risk cancellation alerts (`>= 58%`), and resolve booking disputes.

---

## Technology Stack & Architecture

- **Language:** Python 3 (`3.14.0`)
- **Web Server & REST API:** Python standard library `http.server` ([app.py](app.py), [backend/app.py](backend/app.py))
- **UI Layer:** Mobile-frame dark UI ([ui.py](ui.py)) preserving `#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`
- **Database:** SQLite 3 ([db.py](db.py) → `smartmobility.db`, 11 relational tables)
- **Machine Learning:** `scikit-learn`, `pandas`, `numpy` ([ml/train_cancellation_model.py](ml/train_cancellation_model.py), [ml_service.py](ml_service.py))
- **Testing:** Python `unittest` ([tests/test_app.py](tests/test_app.py))

---

## Folder Structure

```text
e:\ADS me\
├── app.py                             # Main Python 3 HTTP server & REST API (:8501)
├── db.py                              # SQLite schema & Hyderabad seed data (smartmobility.db)
├── ml_service.py                      # Haversine, Logistic Regression, Compatibility & Demand
├── ui.py                              # Mobile-frame dark UI renderer
├── requirements.txt                   # scikit-learn, pandas, numpy
├── backend/app.py                     # Standalone ML/Haversine microservice (:8000)
├── ml/train_cancellation_model.py     # 5,000-record dataset generator & 4-model trainer
├── tests/test_app.py                  # Python unittest suite (5 tests)
└── docs/                              # 18 learning docs + PPT compliance reports
```

---

## Installation, Execution & Testing (Windows)

```powershell
# 1. Start the Python 3 Web Application
python app.py
# Open http://localhost:8501 in Google Chrome

# 2. Run Automated Unit & Integration Tests
python -m unittest discover -s tests -v

# 3. Retrain the ML Cancellation-Risk Model (optional)
pip install -r requirements.txt
python ml/train_cancellation_model.py
```

---

## Complete Documentation Index (`docs/`)

| # | Document | Focus |
|---|---|---|
| 01 | [01_PROJECT_OVERVIEW.md](docs/01_PROJECT_OVERVIEW.md) | Concept, problem statement, objectives & real-world walkthroughs |
| 02 | [02_TECHNOLOGY_STACK.md](docs/02_TECHNOLOGY_STACK.md) | Verified Python 3 stack (real vs. simulated) |
| 03 | [03_SYSTEM_ARCHITECTURE.md](docs/03_SYSTEM_ARCHITECTURE.md) | Three-layer architecture & Mermaid diagram |
| 04 | [04_FOLDER_STRUCTURE.md](docs/04_FOLDER_STRUCTURE.md) | Complete directory tree & file guide |
| 05 | [05_SCREEN_BY_SCREEN_GUIDE.md](docs/05_SCREEN_BY_SCREEN_GUIDE.md) | All screens & Mermaid navigation flow diagram |
| 06 | [06_TRAVEL_ESSENTIALS_MODULE.md](docs/06_TRAVEL_ESSENTIALS_MODULE.md) | Travel Essentials workflow & Mermaid diagram |
| 07 | [07_EV_CHARGING_MODULE.md](docs/07_EV_CHARGING_MODULE.md) | Station types, Haversine, double-book guard & Mermaid diagram |
| 08 | [08_RESERVATION_EXCHANGE.md](docs/08_RESERVATION_EXCHANGE.md) | Compatibility Score (`35/30/20/15%`) & Mermaid swap diagram |
| 09 | [09_AI_ML_EXPLANATION.md](docs/09_AI_ML_EXPLANATION.md) | Logistic Regression, `StandardScaler`, Demand Forecast & Mermaid AI diagram |
| 10 | [10_DATABASE_DOCUMENTATION.md](docs/10_DATABASE_DOCUMENTATION.md) | SQLite 11-table schema & Mermaid ER diagram |
| 11 | [11_API_DOCUMENTATION.md](docs/11_API_DOCUMENTATION.md) | REST API endpoints (`app.py`) & production gaps |
| 12 | [12_UI_UX_DESIGN_SYSTEM.md](docs/12_UI_UX_DESIGN_SYSTEM.md) | Locked 4-colour palette (`#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`) & gradients |
| 13 | [13_SECURITY_AND_PRIVACY.md](docs/13_SECURITY_AND_PRIVACY.md) | Security review & production hardening steps |
| 14 | [14_TESTING_AND_AUDIT.md](docs/14_TESTING_AND_AUDIT.md) | Verified test results & feature-status matrix |
| 15 | [15_FUTURE_ROADMAP.md](docs/15_FUTURE_ROADMAP.md) | 5-phase commercial & technical roadmap |
| 16 | [16_BUSINESS_POTENTIAL.md](docs/16_BUSINESS_POTENTIAL.md) | Target customers, revenue models & operational challenges |
| 17 | [17_PROJECT_VIVA_QUESTIONS.md](docs/17_PROJECT_VIVA_QUESTIONS.md) | 30s / 3m / 5m pitches, 14 critical questions & 50 Viva Q&A |
| 18 | [18_DEVELOPER_SETUP_GUIDE.md](docs/18_DEVELOPER_SETUP_GUIDE.md) | Windows commands, retraining & maintenance guide |

### PPT Compliance Audit Reports (`docs/`)
- [PPT_ANALYSIS.md](docs/PPT_ANALYSIS.md) | [EXISTING_APPLICATION_AUDIT.md](docs/EXISTING_APPLICATION_AUDIT.md) | [REQUIREMENT_COMPLIANCE_MATRIX.md](docs/REQUIREMENT_COMPLIANCE_MATRIX.md) | [GAP_ANALYSIS.md](docs/GAP_ANALYSIS.md)
- [IMPLEMENTATION_CHANGELOG.md](docs/IMPLEMENTATION_CHANGELOG.md) | [DESIGN_PRESERVATION_REPORT.md](docs/DESIGN_PRESERVATION_REPORT.md) | [TESTING_REPORT.md](docs/TESTING_REPORT.md) | [FINAL_COMPLIANCE_REPORT.md](docs/FINAL_COMPLIANCE_REPORT.md)

---

## Honest Scope, Limitations & Credits
- **Simulated Prototype Data:** Stations, travel item providers, payments, and the 5,000-record ML dataset are simulated for academic demonstration.
- **Future Roadmap:** Live OCPP station telemetry, PostgreSQL + FastAPI backend, Razorpay/Stripe payments, and push notifications.
- **Project Team (KG Reddy College of Engineering & Technology — Batch 4):** V. Manisha (`24QM1A66C4`), Neerav Reddy (`24QM1A66B2`), Saikam Mohith (`24QM1A66A8`).
