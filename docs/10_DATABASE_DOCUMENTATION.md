# 10 — Database Documentation (SQLite — `db.py`)

## 1. Database Technology
- **Engine:** SQLite 3 (`sqlite3` in Python standard library), stored at `smartmobility.db`.
- **Initialization:** `init_db()` in `db.py` creates 11 relational tables and seeds initial Hyderabad demo data if empty (`init_db(force_reset=True)` resets all tables).

## 2. Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    users ||--o{ item_requests : places
    users ||--o{ reservations : books
    users ||--o{ charging_stations : owns
    users ||--o{ saved_stations : saves
    travel_items ||--o{ item_requests : ordered_in
    charging_stations ||--o{ charging_slots : has
    charging_stations ||--o{ reservations : hosts
    charging_stations ||--o{ saved_stations : saved_by
    charging_slots ||--o{ reservations : reserved_for
    reservations ||--o{ exchange_requests : target_of
    reservations ||--o{ disputes : reported_in
```

## 3. Tables (`db.py`)
1. `users` (`id` PK, `name`, `email` UNIQUE, `password`, `phone`, `vehicle_model`, `preferred_connector`, `city`, `avatar_initials`)
2. `travel_items` (`id` PK, `name`, `category`, `price_inr`, `delivery_fee_inr`, `available_qty`, `in_stock`, ...)
3. `item_requests` (`id` PK, `user_id` FK, `item_id` FK, `quantity`, `total_inr`, `delivery_address`, `payment_method`, `status`, `timestamp`, `eta_minutes`)
4. `charging_stations` (`id` PK, `name`, `area`, `address`, `station_type`, `rating`, `owner_id`, `distance_km`, `connectors_json`, `charging_speed_kw`, `price_per_kwh_inr`, `total_ports`, `available_ports`, `latitude`, `longitude`, `map_x`, `map_y`)
5. `charging_slots` (`id` PK, `station_id` FK, `date`, `start_time`, `end_time`, `display_label`, `is_available`, `booked_by_user_id`)
6. `reservations` (`id` PK, `user_id` FK, `station_id` FK, `slot_id` FK, `date`, `time_label`, `connector_type`, `charging_speed_kw`, `estimated_duration_min`, `estimated_cost_inr`, `cancellation_risk`, `risk_level`, `status`, `created_at`)
7. `exchange_requests` (`id` PK, `from_user_name`, `target_reservation_id` FK, `offered_station_id` FK, `offered_time_label`, `offered_connector`, `offered_duration_min`, `requested_time_label`, `reason`, `status`)
8. `disputes` (`id` PK, `reservation_id` FK, `station_name`, `reported_by`, `issue`, `status`, `created_at`)
9. `payments` (`id` PK, `title`, `amount_inr`, `method`, `status`, `timestamp`)
10. `notifications` (`id` PK, `title`, `message`, `category`, `timestamp`, `read`)
11. `saved_stations` (`user_id`, `station_id` composite PK)
