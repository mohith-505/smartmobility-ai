# 11 — API Documentation (`app.py`)

All endpoints are served by `SmartMobilityHandler` in `app.py` (`http://localhost:8501`).

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Serves the mobile-frame dark UI (`ui.py`) |
| `GET` | `/api/health` | Returns `{"status": "ok", "runtime": "Python 3 + SQLite"}` |
| `GET` | `/api/state` | Returns full SQLite state (user, items, stations, slots, reservations, compatibility-scored exchanges, disputes, notifications, demand forecast) |
| `POST` | `/api/login` | Authenticates or creates a local demo user in `users` |
| `POST` | `/api/request-item` | Creates an `item_requests` row, `payments` row, `notifications` row, and decrements `available_qty` |
| `POST` | `/api/advance-request` | Advances delivery status (`Requested -> Accepted -> Preparing -> On the way -> Delivered`) |
| `POST` | `/api/cancel-request` | Marks an item request `Cancelled` |
| `POST` | `/api/predict-risk` | Calls `predict_cancellation_risk()` for a station/slot/duration |
| `POST` | `/api/book-slot` | Prevents double-booking, computes ML `P(cancel)`, inserts `reservations`, marks slot unavailable |
| `POST` | `/api/cancel-reservation` | Marks reservation `Cancelled` and releases `charging_slots.is_available = 1` |
| `POST` | `/api/propose-exchange` | Creates a `Pending` two-sided swap proposal in `exchange_requests` |
| `POST` | `/api/respond-exchange` | Accepts or rejects a swap; on `Accepted`, updates the target reservation |
| `POST` | `/api/add-station` | Charger Owner Portal: validates and inserts a `Home` or `Community` charger + slots |
| `POST` | `/api/resolve-dispute` | Admin Dashboard: marks a dispute `Resolved` |
| `POST` | `/api/toggle-save` | Bookmarks or unbookmarks a station in `saved_stations` |
| `POST` | `/api/mark-read` | Marks all notifications as read |
| `POST` | `/api/reset` | Resets SQLite database to clean Hyderabad demo seed data |
