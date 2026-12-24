"""
SmartMobility AI (CHARGE-SWAP) — Application Layer REST API (PPT Slide 10)
Provides HTTP JSON endpoints for:
- GET  /health
- GET  /model-metrics
- POST /predict-cancel-risk
- POST /haversine

Runs with Python standard library (http.server) + exported Logistic Regression
weights so it has zero extra server dependencies.
"""

import json
import math
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEIGHTS_PATH = os.path.join(BASE_DIR, "ml", "cancellationModelWeights.json")

with open(WEIGHTS_PATH, "r", encoding="utf-8") as f:
    MODEL = json.load(f)


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = (
        math.sin(d_lat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(d_lon / 2) ** 2
    )
    return round(r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)), 2)


def predict_cancel_risk(payload: dict) -> dict:
    raw_num = [
        float(payload.get("hour", 18)),
        float(payload.get("distance_km", 2.5)),
        float(payload.get("charging_speed_kw", 22.0)),
        float(payload.get("price_per_kwh", 12.0)),
        float(payload.get("duration_min", 45)),
        float(payload.get("lead_time_min", 60)),
        float(payload.get("rating", 4.4)),
        float(payload.get("weekend", 0)),
    ]
    scaled = [
        (v - MODEL["scalerMeans"][i]) / (MODEL["scalerScales"][i] or 1.0)
        for i, v in enumerate(raw_num)
    ]
    charger_type = payload.get("charger_type", "AC Fast")
    station_type = payload.get("station_type", "Public")
    one_hot = [
        1.0 if charger_type == "AC Fast" else 0.0,
        1.0 if charger_type == "DC Fast" else 0.0,
        1.0 if station_type == "Community" else 0.0,
        1.0 if station_type == "Home" else 0.0,
    ]
    feats = scaled + one_hot
    z = MODEL["intercept"] + sum(
        feats[i] * MODEL["coefficients"][i] for i in range(len(feats))
    )
    prob = 1.0 / (1.0 + math.exp(-z))
    level = "High" if prob >= 0.58 else ("Moderate" if prob >= 0.40 else "Low")
    return {
        "probability": round(prob, 4),
        "percentage": round(prob * 100),
        "riskLevel": level,
        "model": MODEL["modelName"],
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, data: dict):
        body = json.dumps(data).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, {"status": "ok", "service": "SmartMobility AI REST API"})
        elif self.path == "/model-metrics":
            self._send(200, {"model": MODEL["modelName"], "metrics": MODEL["metrics"]})
        else:
            self._send(404, {"error": "Not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            self._send(400, {"error": "Invalid JSON body"})
            return

        if self.path == "/predict-cancel-risk":
            self._send(200, predict_cancel_risk(payload))
        elif self.path == "/haversine":
            dist = haversine_km(
                float(payload.get("lat1", 17.4435)),
                float(payload.get("lon1", 78.3772)),
                float(payload.get("lat2", 17.4501)),
                float(payload.get("lon2", 78.3810)),
            )
            self._send(200, {"distance_km": dist})
        else:
            self._send(404, {"error": "Not found"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"SmartMobility AI REST API listening on http://localhost:{port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
