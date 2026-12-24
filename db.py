"""
SmartMobility AI (Python Edition) — SQLite Database & Seed Data
Stores users, travel items, item requests, EV charging stations (Public/Community/Home),
charging slots, reservations, exchange requests, disputes, payments, and notifications.
"""

import hashlib
import json
import os
import sqlite3
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smartmobility.db")


def hash_password(password: str, salt: bytes | None = None) -> str:
    """Hash a password using PBKDF2-HMAC-SHA256 with a random 16-byte salt."""
    salt_bytes = salt if salt is not None else os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, 100_000)
    return f"{salt_bytes.hex()}:{dk.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a password against a stored PBKDF2-HMAC-SHA256 hash."""
    if ":" not in stored_hash:
        return password == stored_hash
    salt_hex, dk_hex = stored_hash.split(":", 1)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), 100_000)
    return dk.hex() == dk_hex


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(force_reset: bool = False):
    conn = get_conn()
    cur = conn.cursor()

    if force_reset:
        for tbl in [
            "users", "travel_items", "item_requests", "charging_stations",
            "charging_slots", "reservations", "exchange_requests",
            "disputes", "payments", "notifications", "saved_stations"
        ]:
            cur.execute(f"DROP TABLE IF EXISTS {tbl}")

    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        phone TEXT,
        vehicle_model TEXT,
        preferred_connector TEXT,
        city TEXT,
        avatar_initials TEXT
    );

    CREATE TABLE IF NOT EXISTS travel_items (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        provider_name TEXT,
        provider_rating REAL,
        provider_area TEXT,
        distance_km REAL,
        eta_minutes INTEGER,
        price_inr INTEGER,
        delivery_fee_inr INTEGER,
        available_qty INTEGER,
        in_stock INTEGER
    );

    CREATE TABLE IF NOT EXISTS item_requests (
        id TEXT PRIMARY KEY,
        user_id TEXT,
        item_id TEXT,
        item_name TEXT,
        category TEXT,
        provider_name TEXT,
        quantity INTEGER,
        total_inr INTEGER,
        delivery_address TEXT,
        payment_method TEXT,
        status TEXT,
        timestamp TEXT,
        eta_minutes INTEGER
    );

    CREATE TABLE IF NOT EXISTS charging_stations (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        area TEXT,
        address TEXT,
        station_type TEXT,
        rating REAL,
        owner_id TEXT,
        owner_name TEXT,
        distance_km REAL,
        connectors_json TEXT,
        charging_speed_kw REAL,
        price_per_kwh_inr REAL,
        total_ports INTEGER,
        available_ports INTEGER,
        operating_status TEXT,
        latitude REAL,
        longitude REAL,
        map_x INTEGER,
        map_y INTEGER
    );

    CREATE TABLE IF NOT EXISTS charging_slots (
        id TEXT PRIMARY KEY,
        station_id TEXT NOT NULL,
        date TEXT NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        display_label TEXT NOT NULL,
        is_available INTEGER NOT NULL,
        booked_by_user_id TEXT
    );

    CREATE TABLE IF NOT EXISTS reservations (
        id TEXT PRIMARY KEY,
        user_id TEXT,
        station_id TEXT,
        station_name TEXT,
        station_area TEXT,
        station_type TEXT,
        slot_id TEXT,
        date TEXT,
        time_label TEXT,
        connector_type TEXT,
        charging_speed_kw REAL,
        estimated_duration_min INTEGER,
        estimated_cost_inr INTEGER,
        cancellation_risk REAL,
        risk_level TEXT,
        status TEXT,
        created_at TEXT
    );

    CREATE TABLE IF NOT EXISTS exchange_requests (
        id TEXT PRIMARY KEY,
        from_user_name TEXT,
        from_user_vehicle TEXT,
        target_reservation_id TEXT,
        offered_station_id TEXT,
        offered_station_name TEXT,
        offered_date TEXT,
        offered_time_label TEXT,
        offered_connector TEXT,
        offered_duration_min INTEGER,
        requested_time_label TEXT,
        reason TEXT,
        status TEXT,
        created_at TEXT
    );

    CREATE TABLE IF NOT EXISTS disputes (
        id TEXT PRIMARY KEY,
        reservation_id TEXT,
        station_name TEXT,
        reported_by TEXT,
        issue TEXT,
        status TEXT,
        created_at TEXT
    );

    CREATE TABLE IF NOT EXISTS payments (
        id TEXT PRIMARY KEY,
        title TEXT,
        amount_inr INTEGER,
        method TEXT,
        status TEXT,
        timestamp TEXT
    );

    CREATE TABLE IF NOT EXISTS notifications (
        id TEXT PRIMARY KEY,
        title TEXT,
        message TEXT,
        category TEXT,
        timestamp TEXT,
        read INTEGER
    );

    CREATE TABLE IF NOT EXISTS saved_stations (
        user_id TEXT,
        station_id TEXT,
        PRIMARY KEY (user_id, station_id)
    );
    """)

    # Seed only if empty
    if cur.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
        _seed_data(cur)

    conn.commit()
    conn.close()


def _seed_data(cur: sqlite3.Cursor):
    now = datetime.now()
    today = now.strftime("%Y-%m-%d")
    tomorrow = (now + timedelta(days=1)).strftime("%Y-%m-%d")

    cur.execute(
        "INSERT INTO users VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            "usr-mohith-01",
            "Mohith",
            "mohith@smartmobility.demo",
            hash_password("password123"),
            "+91 98480 12345",
            "Tata Nexon EV Max",
            "CCS2",
            "Hyderabad, Telangana",
            "M",
        ),
    )

    items = [
        ("item-1", "2L Mineral Drinking Water Pack", "Drinking Water", "Chilled sealed 2x1L bottles for highway & city transit.", "Anita Mobility Mart", 4.8, "Madhapur Main Rd", 0.9, 10, 45, 15, 18, 1),
        ("item-2", "Highway Millet & Protein Meal Box", "Food", "Freshly packed sandwich, energy bar, and fruit cup.", "Rahul Express Kitchen", 4.7, "HITEC City Cyber Towers", 0.6, 12, 140, 20, 12, 1),
        ("item-3", "Compact Road First-Aid Kit (24-Piece)", "First-Aid Kits", "Antiseptic wipes, gauze, bandages, burn gel, pain relief.", "MedCare Transit Hub", 4.9, "Gachibowli ORR Junction", 1.8, 16, 299, 25, 7, 1),
        ("item-4", "EV & Roadside Emergency Safety Kit", "Emergency Kits", "Reflective triangle, LED SOS torch, tire sealant, vest.", "SafeDrive Pitstop", 4.6, "Kondapur X Roads", 2.3, 20, 649, 30, 5, 1),
        ("item-5", "100W USB-C PD Fast Charging Cable", "Charging Cables", "Braided 1.5m USB-C cable for phones and power banks.", "VoltAccessories Point", 4.8, "Jubilee Hills Checkpost", 3.1, 22, 349, 20, 9, 1),
        ("item-6", "Portable 12V Tire Inflator & Jump Cable", "Other Essentials", "Digital air compressor with 12V socket adapter.", "SafeDrive Pitstop", 4.6, "Kondapur X Roads", 2.3, 24, 1199, 0, 0, 0),
        ("item-7", "Electrolyte Hydration & Snack Combo", "Drinking Water", "1L alkaline water + 2 ORS sachets + almond pack.", "Anita Mobility Mart", 4.8, "Madhapur Main Rd", 0.9, 11, 95, 15, 14, 1),
        ("item-8", "Type-2 EV Portable Adapter Bag", "Other Essentials", "Weatherproof storage pouch with microfiber cloth.", "VoltAccessories Point", 4.8, "Jubilee Hills Checkpost", 3.1, 25, 499, 20, 6, 1),
    ]
    cur.executemany("INSERT INTO travel_items VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", items)

    stations = [
        ("stn-1", "Green Charge Hub – HITEC City", "HITEC City", "Plot 14, Cyber Towers Rd, Madhapur, Hyderabad", "Public", 4.7, None, None, 1.2, json.dumps(["CCS2", "Type 2"]), 60, 16, 6, 3, "Operational (Simulated)", 17.4501, 78.3810, 44, 32),
        ("stn-2", "Volt Point – Gachibowli ORR", "Gachibowli", "ORR Exit 12 Service Rd, Gachibowli, Hyderabad", "Public", 4.5, None, None, 2.8, json.dumps(["CCS2", "CHAdeMO"]), 120, 19, 8, 2, "Busy (Simulated)", 17.4380, 78.3490, 22, 56),
        ("stn-3", "Deccan EV Superhub – Jubilee Hills", "Jubilee Hills", "Road No. 36, Jubilee Hills, Hyderabad", "Public", 4.6, None, None, 3.6, json.dumps(["CCS2", "Type 2", "Bharat DC-001"]), 50, 15, 5, 4, "Operational (Simulated)", 17.4325, 78.4071, 70, 44),
        ("stn-4", "TSREDCO Fast Charge – Banjara Hills", "Banjara Hills", "Road No. 12, Banjara Hills, Hyderabad", "Public", 4.2, None, None, 5.1, json.dumps(["Type 2", "Bharat DC-001"]), 30, 13, 4, 3, "Operational (Simulated)", 17.4156, 78.4347, 82, 66),
        ("stn-5", "Miyapur Metro EV Plaza", "Miyapur", "NH-65 Metro Station Bay, Miyapur, Hyderabad", "Public", 4.4, None, None, 6.4, json.dumps(["CCS2", "Type 2"]), 60, 14, 6, 5, "Operational (Simulated)", 17.4968, 78.3614, 28, 16),
        ("stn-6", "Ramesh Home EV Charger – Madhapur", "Madhapur", "Lane 4, Kavuri Hills, Madhapur, Hyderabad", "Home", 4.8, "owner-ramesh", "Ramesh K.", 0.9, json.dumps(["Type 2"]), 7.4, 10, 1, 1, "Operational (Simulated)", 17.4412, 78.3924, 54, 40),
        ("stn-7", "Aparna Community EV Point – Kondapur", "Kondapur", "Tower B Visitor Bay, Kondapur, Hyderabad", "Community", 4.6, "owner-aparna", "Aparna RWA", 2.1, json.dumps(["CCS2", "Type 2"]), 22, 12, 2, 2, "Operational (Simulated)", 17.4605, 78.3592, 33, 25),
    ]
    cur.executemany("INSERT INTO charging_stations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", stations)

    times = [
        ("16:00", "17:00", "4:00 PM - 5:00 PM"),
        ("17:00", "18:00", "5:00 PM - 6:00 PM"),
        ("18:00", "19:00", "6:00 PM - 7:00 PM"),
        ("19:00", "20:00", "7:00 PM - 8:00 PM"),
        ("20:00", "21:00", "8:00 PM - 9:00 PM"),
        ("21:00", "22:00", "9:00 PM - 10:00 PM"),
    ]
    slots = []
    for stn in stations:
        stn_id = stn[0]
        for d_val in [today, tomorrow]:
            for idx, (st, en, lbl) in enumerate(times):
                pre_booked = (
                    (stn_id == "stn-1" and idx in (1, 2) and d_val == today)
                    or (stn_id == "stn-2" and idx in (2, 3) and d_val == today)
                )
                slots.append((
                    f"slot-{stn_id}-{d_val}-{st}",
                    stn_id,
                    d_val,
                    st,
                    en,
                    lbl,
                    0 if pre_booked else 1,
                    "usr-mohith-01" if (stn_id == "stn-1" and idx == 2 and d_val == today) else ("usr-other-demo" if pre_booked else None),
                ))
    cur.executemany("INSERT INTO charging_slots VALUES (?,?,?,?,?,?,?,?)", slots)

    cur.execute(
        "INSERT INTO reservations VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (
            "res-101", "usr-mohith-01", "stn-1", "Green Charge Hub – HITEC City",
            "HITEC City", "Public", f"slot-stn-1-{today}-18:00", today,
            "6:00 PM - 7:00 PM", "CCS2", 60, 45, 480, 0.34, "Low",
            "Confirmed", (now - timedelta(hours=1)).isoformat(),
        ),
    )

    exchanges = [
        ("ex-201", "V. Manisha", "MG ZS EV", "res-101", "stn-1", "Green Charge Hub – HITEC City", today, "5:00 PM - 6:00 PM", "CCS2", 45, "6:00 PM - 7:00 PM", "Stuck in Outer Ring Road traffic near Kondapur; would like to swap for 6 PM slot.", "Pending", (now - timedelta(minutes=30)).isoformat()),
        ("ex-202", "Neerav Reddy", "Hyundai Kona Electric", "res-101", "stn-2", "Volt Point – Gachibowli ORR", today, "7:00 PM - 8:00 PM", "CCS2", 45, "6:00 PM - 7:00 PM", "Early airport drop at Shamshabad; offering 120 kW Gachibowli slot in exchange.", "Pending", (now - timedelta(minutes=15)).isoformat()),
    ]
    cur.executemany("INSERT INTO exchange_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", exchanges)

    cur.execute(
        "INSERT INTO item_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
        (
            "req-501", "usr-mohith-01", "item-1", "2L Mineral Drinking Water Pack",
            "Drinking Water", "Anita Mobility Mart", 1, 60,
            "Cyber Towers Gate 2, HITEC City, Hyderabad", "UPI (Simulated)",
            "On the way", (now - timedelta(minutes=20)).isoformat(), 6,
        ),
    )

    cur.execute(
        "INSERT INTO payments VALUES (?,?,?,?,?,?)",
        ("pay-901", "2L Mineral Drinking Water Pack (x1)", 60, "UPI (Simulated)", "Simulated Paid", (now - timedelta(minutes=20)).isoformat()),
    )

    cur.execute(
        "INSERT INTO disputes VALUES (?,?,?,?,?,?,?)",
        ("disp-1", "res-101", "Volt Point – Gachibowli ORR", "Neerav Reddy", "Connector bay occupied 10 mins past previous slot end time.", "Open", (now - timedelta(hours=2)).isoformat()),
    )

    notifs = [
        ("notif-1", "Peak EV Demand Alert (Simulated)", "High charging demand expected between 6 PM and 8 PM around HITEC City & ORR Exit 12.", "demand", (now - timedelta(minutes=10)).isoformat(), 0),
        ("notif-2", "Slot Exchange Request Received", "V. Manisha offered a 5:00 PM - 6:00 PM CCS2 slot at Green Charge Hub for your 6:00 PM slot.", "exchange", (now - timedelta(minutes=30)).isoformat(), 0),
        ("notif-3", "Travel Essential On The Way", "Anita Mobility Mart dispatched your 2L Mineral Drinking Water Pack. ETA ~6 mins.", "delivery", (now - timedelta(minutes=16)).isoformat(), 1),
    ]
    cur.executemany("INSERT INTO notifications VALUES (?,?,?,?,?,?)", notifs)

    cur.execute("INSERT INTO saved_stations VALUES (?,?)", ("usr-mohith-01", "stn-1"))
    cur.execute("INSERT INTO saved_stations VALUES (?,?)", ("usr-mohith-01", "stn-3"))
