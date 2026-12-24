# 03 — Live Application Demonstration Guide (Python 3 App)

**URL:** `http://localhost:8501` (started via `python app.py` in `e:\ADS me`)

---

## 1. Pre-Demo Checklist (Before Entering the Room)
1. Run `python app.py` in PowerShell and open `http://localhost:8501` in Google Chrome.
2. Keep the **PowerShell terminal** open in the background (if needed, you can also show `python -m unittest discover -s tests -v`).
3. Click **Profile → Reset SQLite Demo Data** beforehand so all 7 stations, 2 pending swaps, and slots are fresh.

---

## 2. Click-by-Click Demo Sequence (~60–75 seconds during Q&A or after Slide 25)

1. **Login Screen (`auth`)**
   - *Action:* Click **Login to SmartMobility AI** (credentials `mohith@smartmobility.demo` / `password123` are pre-filled).
   - *Say:* "We log in with our SQLite-backed demo account."
2. **Home Dashboard (`home`)**
   - *Action:* Point to **Travel Essentials**, **EV Charging**, and the **AI Demand Insight** banner.
   - *Say:* "Both Travel Essentials and EV Charging live on one unified dark-themed dashboard, with live AI demand insights."
3. **EV Charging Discovery (`ev`)**
   - *Action:* Click **EV Charge** in the bottom bar → click the **Home** or **Community** filter chip → click **All Types** → tap a station pin on the SVG map → click **Check Slots & Book**.
   - *Say:* "Here we filter Public, Community, and Home chargers sorted by Haversine distance."
4. **Booking + Live ML Cancellation-Risk Check (`book`) — *Most Impressive!***
   - *Action:* Click a **Free** time slot (e.g. `4:00 PM - 5:00 PM`). Wait 0.2s for the **ML Cancellation-Risk Check** card to appear, then click **Confirm Charging Booking**.
   - *Say:* "The moment I select a slot, our Python Logistic Regression model predicts the cancellation probability in real time and flags high-risk bookings before confirming."
5. **Reservations & Slot Exchange (`exchange`) — *Second Most Impressive!***
   - *Action:* On the Exchange screen, point to the **Compatibility Score** badge (`XX% Match • Eligible`) and breakdown (`Dist 35% • Time 30% • Conn 20% • Dur 15%`), and optionally click **Accept Exchange**.
   - *Say:* "Incoming swap requests are scored using our 35/30/20/15% Compatibility Score and require two-sided approval."
6. **AI Insights (`analytics`) & Role Portals (`profile` → `owner` / `admin`)**
   - *Action:* Click **AI Insights** to show the SVG demand chart and 4-model ML benchmark; if asked about owners/admins, click **Profile → Charger Owner Portal** or **Platform Admin Dashboard**.

---

## 3. What to Avoid & Fallback Plan
- **Avoid:** Typing long addresses in Travel Essentials or creating new accounts manually (wastes 20+ seconds).
- **Offline / Wi-Fi Failure:** Because `app.py` runs locally on `http://localhost:8501` with SQLite (`smartmobility.db`) and offline ML weights (`ml/cancellationModelWeights.json`), **it works 100% offline with zero internet required!**
