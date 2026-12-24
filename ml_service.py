"""
SmartMobility AI (Python Edition) — AI/ML & Geospatial Services
Implements:
1. Haversine distance (Sinnott 1984)
2. Logistic Regression Cancellation-Risk Prediction using trained scikit-learn weights
3. Lower-risk alternative station/slot recommendations
4. Slide 7 Exchange Compatibility Score (35% Distance, 30% Time, 20% Connector, 15% Duration)
5. Weighted Moving-Average Hourly Demand Forecast
"""

import json
import math
import os
import re
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEIGHTS_PATH = os.path.join(BASE_DIR, "ml", "cancellationModelWeights.json")

with open(WEIGHTS_PATH, "r", encoding="utf-8") as f:
    MODEL = json.load(f)

FEATURE_LABELS = {
    "hour": "Booking hour",
    "distance_km": "Distance to charger",
    "charging_speed_kw": "Charging speed",
    "price_per_kwh": "Price per kWh",
    "duration_min": "Session duration",
    "lead_time_min": "Booking lead time",
    "rating": "Station rating",
    "weekend": "Weekend slot",
    "charger_type_AC Fast": "AC Fast charger",
    "charger_type_DC Fast": "DC Fast charger",
    "station_type_Community": "Community charger",
    "station_type_Home": "Home charger",
}

HISTORICAL_SERIES = [
    {"hourLabel": "8 AM", "hour24": 8, "evHist": 32, "essHist": 28},
    {"hourLabel": "10 AM", "hour24": 10, "evHist": 48, "essHist": 44},
    {"hourLabel": "12 PM", "hour24": 12, "evHist": 55, "essHist": 68},
    {"hourLabel": "2 PM", "hour24": 14, "evHist": 42, "essHist": 52},
    {"hourLabel": "4 PM", "hour24": 16, "evHist": 64, "essHist": 58},
    {"hourLabel": "6 PM", "hour24": 18, "evHist": 88, "essHist": 79},
    {"hourLabel": "8 PM", "hour24": 20, "evHist": 82, "essHist": 74},
    {"hourLabel": "10 PM", "hour24": 22, "evHist": 38, "essHist": 32},
]


def compute_haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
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


def infer_charger_tier(speed_kw: float) -> str:
    if speed_kw >= 40:
        return "DC Fast"
    if speed_kw >= 15:
        return "AC Fast"
    return "AC Slow"


def compute_lead_time_min(date_str: str, start_time: str) -> int:
    try:
        dt = datetime.strptime(f"{date_str} {start_time}", "%Y-%m-%d %H:%M")
        diff = int((dt - datetime.now()).total_seconds() // 60)
        return max(10, min(600, diff if diff > 0 else 90))
    except ValueError:
        return 90


def is_weekend(date_str: str) -> int:
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return 1 if dt.weekday() in (5, 6) else 0
    except ValueError:
        return 0


def predict_cancellation_risk(
    hour: int,
    distance_km: float,
    charging_speed_kw: float,
    price_per_kwh: float,
    duration_min: int,
    lead_time_min: int,
    station_type: str,
    rating: float,
    weekend: int,
) -> dict:
    charger_type = infer_charger_tier(charging_speed_kw)
    raw_num = [
        max(0, min(23, hour)),
        max(0.2, min(15.0, distance_km)),
        charging_speed_kw,
        price_per_kwh,
        max(15, min(180, duration_min)),
        max(10, min(600, lead_time_min)),
        max(1.0, min(5.0, rating)),
        weekend,
    ]
    scaled = [
        (raw_num[i] - MODEL["scalerMeans"][i]) / (MODEL["scalerScales"][i] or 1.0)
        for i in range(len(raw_num))
    ]
    one_hot = [
        1.0 if charger_type == "AC Fast" else 0.0,
        1.0 if charger_type == "DC Fast" else 0.0,
        1.0 if station_type == "Community" else 0.0,
        1.0 if station_type == "Home" else 0.0,
    ]
    feats = scaled + one_hot
    z = MODEL["intercept"]
    drivers = []

    for i, val in enumerate(feats):
        contrib = val * MODEL["coefficients"][i]
        z += contrib
        fname = MODEL["encodedFeatureNames"][i]
        if abs(contrib) > 0.04:
            drivers.append({
                "feature": fname,
                "label": FEATURE_LABELS.get(fname, fname),
                "contribution": round(contrib, 3),
                "direction": "increases" if contrib >= 0 else "decreases",
            })

    prob = 1.0 / (1.0 + math.exp(-z))
    pct = round(prob * 100)
    level = "High" if prob >= 0.58 else ("Moderate" if prob >= 0.40 else "Low")
    drivers.sort(key=lambda d: abs(d["contribution"]), reverse=True)
    top_drivers = drivers[:3]
    primary = top_drivers[0]["label"].lower() if top_drivers else "lead time & distance"

    summary = (
        f"High cancellation risk ({pct}%) driven mainly by {primary}. Consider a closer station or peer swap."
        if level == "High"
        else f"Moderate cancellation risk ({pct}%). Main factor: {primary}."
        if level == "Moderate"
        else f"Low cancellation risk ({pct}%). Strong likelihood of slot completion."
    )

    return {
        "probability": round(prob, 3),
        "percentage": pct,
        "riskLevel": level,
        "isHighRisk": level == "High",
        "topDrivers": top_drivers,
        "summaryText": summary,
    }


def _parse_start_hour(time_label: str) -> int:
    m = re.match(r"^(\d{1,2}):(\d{2})\s*(AM|PM)", time_label.strip(), re.IGNORECASE)
    if not m:
        return 18
    h = int(m.group(1))
    ampm = m.group(3).upper()
    if ampm == "PM" and h != 12:
        h += 12
    if ampm == "AM" and h == 12:
        h = 0
    return h


def compute_exchange_compatibility(
    user_stn: dict | None,
    offered_stn: dict | None,
    user_conn: str,
    offered_conn: str,
    user_time: str,
    offered_time: str,
    user_dur: int,
    offered_dur: int = 45,
) -> dict:
    dist_km = 1.5
    if user_stn and offered_stn:
        dist_km = compute_haversine_km(
            user_stn["latitude"], user_stn["longitude"],
            offered_stn["latitude"], offered_stn["longitude"]
        )
    dist_score = max(0, min(100, round((1 - dist_km / 10.0) * 100)))

    h1 = _parse_start_hour(user_time)
    h2 = _parse_start_hour(offered_time)
    diff = abs(h1 - h2)
    time_score = 100 if diff == 0 else (82 if diff == 1 else (58 if diff == 2 else max(15, 100 - diff * 22)))

    conn_match = user_conn == offered_conn
    conn_score = 100 if conn_match else 0

    dur_diff = abs(user_dur - offered_dur)
    dur_score = max(20, min(100, round(100 - (dur_diff / 60.0) * 80)))

    total = round(dist_score * 0.35 + time_score * 0.30 + conn_score * 0.20 + dur_score * 0.15)
    return {
        "totalScore": total,
        "eligible": conn_match and total >= 55,
        "breakdown": {
            "distanceScore": dist_score,
            "timeOverlapScore": time_score,
            "connectorScore": conn_score,
            "durationFitScore": dur_score,
        },
    }


def compute_demand_forecast(area_filter: str = "All Hyderabad") -> dict:
    mult = (
        1.06 if "HITEC" in area_filter
        else (1.02 if "Gachibowli" in area_filter else (0.88 if area_filter != "All Hyderabad" else 1.0))
    )
    series = []
    n = len(HISTORICAL_SERIES)
    for i, pt in enumerate(HISTORICAL_SERIES):
        prev = HISTORICAL_SERIES[max(0, i - 1)]
        nxt = HISTORICAL_SERIES[min(n - 1, i + 1)]
        ev_pred = min(98, round((prev["evHist"] * 0.2 + pt["evHist"] * 0.6 + nxt["evHist"] * 0.2) * mult))
        ess_pred = min(96, round((prev["essHist"] * 0.2 + pt["essHist"] * 0.6 + nxt["essHist"] * 0.2) * mult))
        series.append({
            **pt,
            "evPred": ev_pred,
            "essPred": ess_pred,
            "waitMin": max(2, round((ev_pred / 100.0) * 24)),
        })

    peak = max(series, key=lambda x: x["evPred"])
    afternoon = [x for x in series if 14 <= x["hour24"] <= 22]
    best_low = min(afternoon, key=lambda x: x["evPred"])
    return {
        "series": series,
        "peakHourLabel": f"{peak['hourLabel']} – 8:00 PM",
        "peakEvIndex": peak["evPred"],
        "recommendedSlotLabel": f"{best_low['hourLabel']} ({best_low['waitMin']} min est. wait)",
        "insightText": f"Simulated baseline forecast: High EV charging demand ({peak['evPred']}% index) expected between 6 PM and 8 PM. Consider booking {best_low['hourLabel']} to cut wait times.",
        "modelMetrics": MODEL["metrics"],
        "datasetSize": MODEL["datasetSize"],
    }
