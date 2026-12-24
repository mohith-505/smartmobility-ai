# 03 — Complete System Architecture (Python 3)

## 1. Architectural Style
SmartMobility AI uses a **Three-Layer Modular Client-Server Architecture** written in **Python 3**:
1. **Presentation Layer (`ui.py`):** Mobile-frame web UI served to Chrome (`http://localhost:8501`) using the locked 4-colour palette (`#05080B`, `#0E1A24`, `#0084F0`, `#FFFFFF`), SVG Hyderabad Map, and SVG Demand Chart.
2. **Application Layer (`app.py` + `ml_service.py`):** Python HTTP REST API handling authentication, booking validation, double-booking prevention, ML cancellation-risk prediction, Haversine distance, Compatibility Score, and demand forecasting.
3. **Data & ML Layer (`db.py` + `smartmobility.db` + `ml/`):** SQLite relational database for persistent CRUD operations, plus offline `scikit-learn` training (`ml/train_cancellation_model.py` → `ml/cancellationModelWeights.json`).

## 2. System Architecture Diagram

```mermaid
flowchart TD
    User["EV User / Traveller / Charger Owner / Admin (Chrome Browser)"] --> UI["Presentation Layer: Mobile-Frame Dark UI (ui.py)"]
    UI -->|HTTP GET / POST JSON| Server["Application Layer: Python HTTPServer (app.py :8501)"]
    Server --> DB["Data Layer: SQLite3 (db.py -> smartmobility.db)"]
    Server --> ML["AI/ML & Geo Service (ml_service.py)"]
    ML --> Haversine["Haversine Distance (Sinnott 1984)"]
    ML --> Risk["Logistic Regression P(cancel)"]
    ML --> Match["Compatibility Score (35/30/20/15%)"]
    ML --> Demand["Weighted Moving Average Forecast"]
    Weights["ml/cancellationModelWeights.json"] --> Risk
    Trainer["ml/train_cancellation_model.py (scikit-learn)"] --> Weights
    Trainer --> CSV[("ml/charge_swap_reservations_5000.csv")]
```
