"""
SmartMobility AI — Python 3 Unit & Integration Test Suite
Run with: python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from db import get_conn, init_db
from ml_service import (
    compute_demand_forecast,
    compute_exchange_compatibility,
    compute_haversine_km,
    predict_cancellation_risk,
)


class TestSmartMobilityPython(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        init_db(force_reset=True)

    def test_sqlite_seed_data(self):
        conn = get_conn()
        stations = conn.execute("SELECT COUNT(*) FROM charging_stations").fetchone()[0]
        items = conn.execute("SELECT COUNT(*) FROM travel_items").fetchone()[0]
        exchanges = conn.execute("SELECT COUNT(*) FROM exchange_requests").fetchone()[0]
        conn.close()
        self.assertEqual(stations, 7)
        self.assertEqual(items, 8)
        self.assertEqual(exchanges, 2)

    def test_haversine_distance(self):
        dist = compute_haversine_km(17.4435, 78.3772, 17.4501, 78.3810)
        self.assertAlmostEqual(dist, 0.84, places=2)

    def test_cancellation_risk_low_vs_high(self):
        low = predict_cancellation_risk(
            hour=18, distance_km=0.84, charging_speed_kw=60,
            price_per_kwh=16, duration_min=45, lead_time_min=30,
            station_type="Public", rating=4.7, weekend=0,
        )
        high = predict_cancellation_risk(
            hour=20, distance_km=11.5, charging_speed_kw=7.4,
            price_per_kwh=11, duration_min=60, lead_time_min=420,
            station_type="Home", rating=3.5, weekend=1,
        )
        self.assertEqual(low["riskLevel"], "Low")
        self.assertEqual(high["riskLevel"], "High")
        self.assertGreater(high["probability"], low["probability"])

    def test_exchange_compatibility_score(self):
        stn_a = {"latitude": 17.4501, "longitude": 78.3810}
        stn_b = {"latitude": 17.4380, "longitude": 78.3490}
        res = compute_exchange_compatibility(
            stn_a, stn_b, "CCS2", "CCS2",
            "6:00 PM - 7:00 PM", "5:00 PM - 6:00 PM", 45, 45
        )
        self.assertTrue(res["eligible"])
        self.assertGreaterEqual(res["totalScore"], 55)
        self.assertEqual(res["breakdown"]["connectorScore"], 100)
        self.assertEqual(res["breakdown"]["durationFitScore"], 100)

    def test_demand_forecast(self):
        forecast = compute_demand_forecast("HITEC City")
        self.assertEqual(len(forecast["series"]), 8)
        self.assertGreater(forecast["peakEvIndex"], 0)
        self.assertIn("Logistic Regression", forecast["modelMetrics"])


if __name__ == "__main__":
    unittest.main()
