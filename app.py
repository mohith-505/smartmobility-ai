"""
SmartMobility AI (Python Edition) — HTTP Server & REST API
Runs on http://localhost:8501 with zero external server dependencies.
"""

import json
import os
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

from db import get_conn, hash_password, init_db, verify_password
from ml_service import (
    compute_demand_forecast,
    compute_exchange_compatibility,
    compute_haversine_km,
    compute_lead_time_min,
    is_weekend,
    predict_cancellation_risk,
)
from ui import render_html


def _rows_to_list(rows) -> list[dict]:
    return [dict(r) for r in rows]


def build_state_payload(user_id: str = "usr-mohith-01", area: str = "All Hyderabad") -> dict:
    conn = get_conn()
    cur = conn.cursor()

    user_row = cur.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not user_row:
        user_row = cur.execute("SELECT * FROM users LIMIT 1").fetchone()
    user = dict(user_row)
    user.pop("password", None)

    items = _rows_to_list(cur.execute("SELECT * FROM travel_items").fetchall())
    requests = _rows_to_list(cur.execute("SELECT * FROM item_requests ORDER BY timestamp DESC").fetchall())

    stations_raw = _rows_to_list(cur.execute("SELECT * FROM charging_stations").fetchall())
    stations = []
    for s in stations_raw:
        s["connectors"] = json.loads(s.pop("connectors_json", "[]"))
        stations.append(s)
    stations.sort(key=lambda x: x["distance_km"])

    slots = _rows_to_list(cur.execute("SELECT * FROM charging_slots").fetchall())
    reservations = _rows_to_list(cur.execute("SELECT * FROM reservations ORDER BY created_at DESC").fetchall())

    exchanges_raw = _rows_to_list(cur.execute("SELECT * FROM exchange_requests ORDER BY created_at DESC").fetchall())
    stn_map = {s["id"]: s for s in stations}
    res_map = {r["id"]: r for r in reservations}
    exchanges = []
    for ex in exchanges_raw:
        target_res = res_map.get(ex["target_reservation_id"])
        u_stn = stn_map.get(target_res["station_id"]) if target_res else None
        o_stn = stn_map.get(ex["offered_station_id"])
        ex["compatibility"] = compute_exchange_compatibility(
            u_stn,
            o_stn,
            target_res["connector_type"] if target_res else ex["offered_connector"],
            ex["offered_connector"],
            target_res["time_label"] if target_res else ex["requested_time_label"],
            ex["offered_time_label"],
            target_res["estimated_duration_min"] if target_res else 45,
            ex.get("offered_duration_min") or 45,
        )
        exchanges.append(ex)

    disputes = _rows_to_list(cur.execute("SELECT * FROM disputes ORDER BY created_at DESC").fetchall())
    payments = _rows_to_list(cur.execute("SELECT * FROM payments ORDER BY timestamp DESC").fetchall())
    notifications = _rows_to_list(cur.execute("SELECT * FROM notifications ORDER BY timestamp DESC").fetchall())
    saved_ids = [r[0] for r in cur.execute("SELECT station_id FROM saved_stations WHERE user_id = ?", (user["id"],)).fetchall()]

    conn.close()

    return {
        "user": user,
        "travelItems": items,
        "itemRequests": requests,
        "chargingStations": stations,
        "chargingSlots": slots,
        "reservations": reservations,
        "exchangeRequests": exchanges,
        "disputes": disputes,
        "payments": payments,
        "notifications": notifications,
        "savedStationIds": saved_ids,
        "forecast": compute_demand_forecast(area),
    }


class SmartMobilityHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, data: dict):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html: str):
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        if self.path == "/" or self.path.startswith("/?"):
            self._send_html(render_html())
        elif self.path.startswith("/api/state"):
            self._send_json(200, build_state_payload())
        elif self.path == "/api/health":
            self._send_json(200, {"status": "ok", "runtime": "Python 3 + SQLite"})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        try:
            data = self._read_json()
        except Exception:
            self._send_json(400, {"error": "Invalid JSON"})
            return

        conn = get_conn()
        cur = conn.cursor()
        now_iso = datetime.now().isoformat()
        ts = int(time.time() * 1000)

        if self.path == "/api/login":
            email = str(data.get("email", "")).strip().lower()
            pwd = str(data.get("password", ""))
            if "@" not in email or len(pwd) < 4:
                conn.close()
                self._send_json(400, {"ok": False, "error": "Enter a valid email and password (min 4 chars)."})
                return
            row = cur.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email,)).fetchone()
            if row and not verify_password(pwd, row["password"]):
                conn.close()
                self._send_json(401, {"ok": False, "error": "Incorrect password for this demo account."})
                return
            if not row:
                uid = f"usr-{ts}"
                name = email.split("@")[0].replace(".", " ").title()
                cur.execute(
                    "INSERT INTO users VALUES (?,?,?,?,?,?,?,?,?)",
                    (uid, name, email, hash_password(pwd), "+91 98480 00000", "Tata Nexon EV Max", "CCS2", "Hyderabad, Telangana", name[:2].upper()),
                )
                conn.commit()
            else:
                uid = row["id"]
            conn.close()
            self._send_json(200, {"ok": True, "userId": uid, "state": build_state_payload(uid)})
            return

        if self.path == "/api/request-item":
            item_id = data.get("itemId")
            qty = max(1, int(data.get("quantity", 1)))
            addr = str(data.get("address", "")).strip()
            method = str(data.get("paymentMethod", "UPI (Simulated)"))
            if len(addr) < 5:
                conn.close()
                self._send_json(400, {"ok": False, "error": "Please enter a valid Hyderabad delivery address."})
                return
            item = cur.execute("SELECT * FROM travel_items WHERE id = ?", (item_id,)).fetchone()
            if not item:
                conn.close()
                self._send_json(404, {"ok": False, "error": "Item not found."})
                return
            total = item["price_inr"] * qty + item["delivery_fee_inr"]
            req_id = f"req-{ts}"
            cur.execute(
                "INSERT INTO item_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (req_id, "usr-mohith-01", item_id, item["name"], item["category"], item["provider_name"], qty, total, addr, method, "Requested", now_iso, item["eta_minutes"]),
            )
            cur.execute(
                "INSERT INTO payments VALUES (?,?,?,?,?,?)",
                (f"pay-{ts}", f"{item['name']} (x{qty})", total, method, "Simulated Paid", now_iso),
            )
            cur.execute(
                "INSERT INTO notifications VALUES (?,?,?,?,?,?)",
                (f"notif-{ts}", "Essential Request Confirmed", f"{item['name']} (x{qty}) requested. Total ₹{total}.", "request", now_iso, 0),
            )
            new_qty = max(0, item["available_qty"] - qty)
            cur.execute("UPDATE travel_items SET available_qty = ?, in_stock = ? WHERE id = ?", (new_qty, 1 if new_qty > 0 else 0, item_id))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "requestId": req_id, "state": build_state_payload()})
            return

        if self.path == "/api/advance-request":
            rid = data.get("requestId")
            steps = ["Requested", "Accepted", "Preparing", "On the way", "Delivered"]
            row = cur.execute("SELECT * FROM item_requests WHERE id = ?", (rid,)).fetchone()
            if row and row["status"] in steps and row["status"] != "Delivered":
                nxt = steps[min(len(steps) - 1, steps.index(row["status"]) + 1)]
                cur.execute("UPDATE item_requests SET status = ? WHERE id = ?", (nxt, rid))
                cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", f"Delivery Update: {nxt}", f"{row['item_name']} is now {nxt}.", "delivery", now_iso, 0))
                conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/cancel-request":
            rid = data.get("requestId")
            cur.execute("UPDATE item_requests SET status = 'Cancelled' WHERE id = ? AND status NOT IN ('Delivered', 'Cancelled')", (rid,))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/predict-risk":
            stn_id = data.get("stationId")
            slot_id = data.get("slotId")
            dur = int(data.get("durationMin", 45))
            stn = cur.execute("SELECT * FROM charging_stations WHERE id = ?", (stn_id,)).fetchone()
            slot = cur.execute("SELECT * FROM charging_slots WHERE id = ?", (slot_id,)).fetchone()
            conn.close()
            if not stn or not slot:
                self._send_json(404, {"ok": False, "error": "Station or slot not found"})
                return
            hour = int(slot["start_time"].split(":")[0])
            pred = predict_cancellation_risk(
                hour, stn["distance_km"], stn["charging_speed_kw"], stn["price_per_kwh_inr"],
                dur, compute_lead_time_min(slot["date"], slot["start_time"]),
                stn["station_type"], stn["rating"], is_weekend(slot["date"])
            )
            self._send_json(200, {"ok": True, "prediction": pred})
            return

        if self.path == "/api/book-slot":
            stn_id = data.get("stationId")
            slot_id = data.get("slotId")
            conn_type = data.get("connectorType", "CCS2")
            dur = int(data.get("durationMin", 45))
            stn = cur.execute("SELECT * FROM charging_stations WHERE id = ?", (stn_id,)).fetchone()
            slot = cur.execute("SELECT * FROM charging_slots WHERE id = ?", (slot_id,)).fetchone()
            if not stn or not slot or not slot["is_available"]:
                conn.close()
                self._send_json(400, {"ok": False, "error": "This charging slot is already booked."})
                return
            dup = cur.execute("SELECT id FROM reservations WHERE slot_id = ? AND status = 'Confirmed'", (slot_id,)).fetchone()
            if dup:
                conn.close()
                self._send_json(400, {"ok": False, "error": "Duplicate booking prevented for this slot."})
                return

            kwh = round(stn["charging_speed_kw"] * (dur / 60.0) * 0.55)
            cost = max(120, round(kwh * stn["price_per_kwh_inr"]))
            hour = int(slot["start_time"].split(":")[0])
            pred = predict_cancellation_risk(
                hour, stn["distance_km"], stn["charging_speed_kw"], stn["price_per_kwh_inr"],
                dur, compute_lead_time_min(slot["date"], slot["start_time"]),
                stn["station_type"], stn["rating"], is_weekend(slot["date"])
            )
            res_id = f"res-{ts}"
            cur.execute(
                "INSERT INTO reservations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (res_id, "usr-mohith-01", stn_id, stn["name"], stn["area"], stn["station_type"], slot_id, slot["date"], slot["display_label"], conn_type, stn["charging_speed_kw"], dur, cost, pred["probability"], pred["riskLevel"], "Confirmed", now_iso),
            )
            cur.execute("UPDATE charging_slots SET is_available = 0, booked_by_user_id = 'usr-mohith-01' WHERE id = ?", (slot_id,))
            cur.execute("INSERT INTO payments VALUES (?,?,?,?,?,?)", (f"pay-{ts}", f"EV Slot: {stn['name']}", cost, "UPI (Simulated)", "Simulated Paid", now_iso))
            cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", "EV Charging Slot Confirmed", f"Booked {slot['display_label']} at {stn['name']}.", "booking", now_iso, 0))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "reservationId": res_id, "state": build_state_payload()})
            return

        if self.path == "/api/cancel-reservation":
            rid = data.get("reservationId")
            row = cur.execute("SELECT * FROM reservations WHERE id = ? AND status = 'Confirmed'", (rid,)).fetchone()
            if row:
                cur.execute("UPDATE reservations SET status = 'Cancelled' WHERE id = ?", (rid,))
                cur.execute("UPDATE charging_slots SET is_available = 1, booked_by_user_id = NULL WHERE id = ?", (row["slot_id"],))
                cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", "Reservation Cancelled", f"Cancelled {row['time_label']} at {row['station_name']}.", "booking", now_iso, 0))
                conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/propose-exchange":
            rid = data.get("reservationId")
            reason = str(data.get("reason", "")).strip() or "Looking for a compatible slot swap."
            row = cur.execute("SELECT * FROM reservations WHERE id = ?", (rid,)).fetchone()
            if row:
                cur.execute(
                    "INSERT INTO exchange_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (f"ex-{ts}", "Mohith", "Tata Nexon EV Max", rid, row["station_id"], row["station_name"], row["date"], row["time_label"], row["connector_type"], row["estimated_duration_min"], row["time_label"], reason, "Pending", now_iso),
                )
                cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", "Slot Exchange Listed", f"Your {row['time_label']} slot is open for two-sided approval.", "exchange", now_iso, 0))
                conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/respond-exchange":
            ex_id = data.get("exchangeId")
            decision = data.get("decision")
            ex = cur.execute("SELECT * FROM exchange_requests WHERE id = ? AND status = 'Pending'", (ex_id,)).fetchone()
            if ex and decision in ("Accepted", "Rejected"):
                cur.execute("UPDATE exchange_requests SET status = ? WHERE id = ?", (decision, ex_id))
                if decision == "Accepted":
                    cur.execute(
                        "UPDATE reservations SET station_id = ?, station_name = ?, date = ?, time_label = ?, connector_type = ?, status = 'Exchanged' WHERE id = ?",
                        (ex["offered_station_id"], ex["offered_station_name"], ex["offered_date"], ex["offered_time_label"], ex["offered_connector"], ex["target_reservation_id"]),
                    )
                cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", f"Slot Exchange {decision}", f"Exchange with {ex['from_user_name']} {decision.lower()}.", "exchange", now_iso, 0))
                conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/add-station":
            name = str(data.get("name", "")).strip()
            area = str(data.get("area", "")).strip()
            addr = str(data.get("address", "")).strip()
            stype = data.get("stationType", "Home")
            conn_type = data.get("connector", "Type 2")
            speed = float(data.get("speedKw", 7.4))
            price = float(data.get("priceInr", 11))
            ports = int(data.get("ports", 1))
            if len(name) < 3 or len(area) < 2 or len(addr) < 5:
                conn.close()
                self._send_json(400, {"ok": False, "error": "Please enter valid charger name, area, and address."})
                return
            stn_id = f"stn-{ts}"
            lat, lon = 17.445, 78.382
            dist = compute_haversine_km(17.4435, 78.3772, lat, lon)
            cur.execute(
                "INSERT INTO charging_stations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (stn_id, name, area, addr, stype, 4.5, "usr-mohith-01", "Mohith", dist, json.dumps([conn_type]), speed, price, ports, ports, "Operational (Simulated)", lat, lon, 58, 38),
            )
            today = datetime.now().strftime("%Y-%m-%d")
            for st, en, lbl in [("16:00", "17:00", "4:00 PM - 5:00 PM"), ("17:00", "18:00", "5:00 PM - 6:00 PM"), ("18:00", "19:00", "6:00 PM - 7:00 PM")]:
                cur.execute("INSERT INTO charging_slots VALUES (?,?,?,?,?,?,?,?)", (f"slot-{stn_id}-{today}-{st}", stn_id, today, st, en, lbl, 1, None))
            cur.execute("INSERT INTO notifications VALUES (?,?,?,?,?,?)", (f"notif-{ts}", f"{stype} Charger Listed", f"{name} ({speed} kW) is now discoverable.", "booking", now_iso, 0))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/resolve-dispute":
            did = data.get("disputeId")
            cur.execute("UPDATE disputes SET status = 'Resolved' WHERE id = ?", (did,))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/toggle-save":
            sid = data.get("stationId")
            exists = cur.execute("SELECT 1 FROM saved_stations WHERE user_id = 'usr-mohith-01' AND station_id = ?", (sid,)).fetchone()
            if exists:
                cur.execute("DELETE FROM saved_stations WHERE user_id = 'usr-mohith-01' AND station_id = ?", (sid,))
            else:
                cur.execute("INSERT INTO saved_stations VALUES ('usr-mohith-01', ?)", (sid,))
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/mark-read":
            cur.execute("UPDATE notifications SET read = 1")
            conn.commit()
            conn.close()
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        if self.path == "/api/reset":
            conn.close()
            init_db(force_reset=True)
            self._send_json(200, {"ok": True, "state": build_state_payload()})
            return

        conn.close()
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PYTHON_APP_PORT", "8501"))
    print(f"SmartMobility AI (Python Edition) running at http://localhost:{port}")
    HTTPServer(("0.0.0.0", port), SmartMobilityHandler).serve_forever()
