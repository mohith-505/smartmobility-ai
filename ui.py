"""
SmartMobility AI (Python Edition) — Mobile-Frame Dark UI Renderer
Preserves the exact locked 4-colour palette (#05080B, #0E1A24, #0084F0, #FFFFFF)
and bottom navigation gradient (#05080B -> #0E1A24 -> #0084F0).
"""


def render_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>SmartMobility AI — Python Edition</title>
<style>
  :root {
    --black: #05080B;
    --slate: #0E1A24;
    --cyan: #0084F0;
    --white: #FFFFFF;
    --muted: rgba(255,255,255,0.72);
    --dim: rgba(255,255,255,0.45);
    --border: rgba(255,255,255,0.12);
    --cyan-subtle: rgba(0,132,240,0.35);
    --cyan-glow: rgba(0,132,240,0.16);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif; }
  body { background: #020406; color: var(--white); display: flex; justify-content: center; min-height: 100vh; }
  ::-webkit-scrollbar { width: 6px; height: 6px; }
  ::-webkit-scrollbar-track { background: var(--black); }
  ::-webkit-scrollbar-thumb { background: var(--slate); border-radius: 999px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--cyan); }

  .app-shell {
    width: 100%; max-width: 480px; min-height: 100vh; background: var(--black);
    border-left: 1px solid var(--border); border-right: 1px solid var(--border);
    display: flex; flex-direction: column; position: relative; padding-bottom: 76px;
  }
  .sidebar { display: none; }
  .main-area { flex: 1; display: flex; flex-direction: column; min-width: 0; }

  .header {
    padding: 16px 20px; border-bottom: 1px solid var(--border); background: rgba(5,8,11,0.94);
    backdrop-filter: blur(10px); display: flex; justify-content: space-between; align-items: center; gap: 12px;
    position: sticky; top: 0; z-index: 20;
  }
  .header h1 { font-size: 20px; font-weight: 700; letter-spacing: -0.2px; }
  .header p { font-size: 12px; color: var(--muted); margin-top: 2px; }
  .content { padding: 18px 20px; display: flex; flex-direction: column; gap: 16px; flex: 1; }
  .card {
    background: var(--slate); border: 1px solid var(--border); border-radius: 16px;
    padding: 18px; display: flex; flex-direction: column; gap: 10px;
    transition: transform 0.16s ease, border-color 0.16s ease;
  }
  .card:hover { border-color: var(--cyan-subtle); }
  .card.clickable { cursor: pointer; }
  .card.clickable:hover { transform: translateY(-2px); border-color: var(--cyan); }
  .card.cyan-border { border-color: var(--cyan); }
  .ai-banner {
    background: linear-gradient(105deg, var(--black) 0%, var(--slate) 60%, rgba(0,132,240,0.28) 100%);
    border: 1px solid var(--cyan-subtle); border-radius: 16px; padding: 18px;
    display: flex; flex-direction: column; gap: 8px; cursor: pointer;
    transition: transform 0.16s ease, border-color 0.16s ease;
  }
  .ai-banner:hover { transform: translateY(-2px); border-color: var(--cyan); }
  .row { display: flex; align-items: center; gap: 8px; }
  .between { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
  .cards-grid { display: grid; grid-template-columns: 1fr; gap: 12px; }
  .ev-layout { display: flex; flex-direction: column; gap: 14px; }
  .badge {
    display: inline-block; padding: 4px 10px; border-radius: 999px; font-size: 11px; font-weight: 700;
    background: var(--cyan); color: var(--white);
  }
  .badge.slate { background: var(--slate); border: 1px solid var(--cyan-subtle); }
  .badge.white { background: var(--white); color: var(--black); }
  .btn {
    padding: 12px 16px; border-radius: 12px; font-size: 14px; font-weight: 700; cursor: pointer;
    border: none; text-align: center; transition: opacity 0.15s, transform 0.12s;
  }
  .btn:hover { opacity: 0.92; }
  .btn:active { transform: scale(0.98); }
  .btn-primary { background: var(--cyan); color: var(--white); }
  .btn-secondary { background: var(--slate); color: var(--white); border: 1px solid var(--cyan-subtle); }
  .btn-outlined { background: transparent; color: var(--cyan); border: 1px solid var(--cyan); }
  .input {
    width: 100%; background: var(--black); border: 1px solid var(--border); border-radius: 12px;
    padding: 11px 13px; color: var(--white); font-size: 14px; outline: none; transition: border-color 0.15s;
  }
  .input:focus { border-color: var(--cyan); }
  .chips { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 4px; flex-wrap: nowrap; }
  .chip {
    padding: 7px 13px; border-radius: 999px; font-size: 12px; font-weight: 600; white-space: nowrap;
    background: var(--slate); border: 1px solid var(--border); color: var(--muted); cursor: pointer;
    transition: all 0.15s;
  }
  .chip:hover { border-color: var(--cyan-subtle); color: var(--white); }
  .chip.active { background: var(--cyan); border-color: var(--cyan); color: var(--white); font-weight: 800; }
  .kpi {
    background: var(--black); border: 1px solid var(--border); border-radius: 12px; padding: 12px;
    display: flex; flex-direction: column; gap: 4px;
  }
  .kpi-lbl { font-size: 11px; color: var(--muted); }
  .kpi-val { font-size: 16px; font-weight: 800; color: var(--cyan); }
  .slot-row {
    display: flex; justify-content: space-between; align-items: center; padding: 12px 14px;
    border-radius: 12px; background: var(--black); border: 1px solid var(--cyan-subtle); cursor: pointer;
    transition: background 0.15s, border-color 0.15s;
  }
  .slot-row:hover:not(.booked) { border-color: var(--cyan); }
  .slot-row.booked { opacity: 0.42; border-color: var(--border); cursor: not-allowed; }
  .slot-row.selected { background: var(--cyan); border-color: var(--white); }
  .nav {
    position: fixed; bottom: 0; left: 50%; transform: translateX(-50%); width: 100%; max-width: 480px; height: 66px;
    background: linear-gradient(90deg, var(--black) 0%, var(--slate) 62%, rgba(0,132,240,0.38) 100%);
    border-top: 1px solid var(--cyan-subtle); border-top-left-radius: 20px; border-top-right-radius: 20px;
    display: grid; grid-template-columns: repeat(5, 1fr); z-index: 30;
  }
  .nav-btn {
    background: transparent; border: none; color: var(--muted); font-size: 11px; font-weight: 700;
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; cursor: pointer;
  }
  .nav-btn.active { color: var(--cyan); }
  .muted { font-size: 12px; color: var(--muted); line-height: 1.45; }
  .error { font-size: 12px; color: var(--cyan); font-weight: 700; }
  .map-box { position: relative; background: var(--black); border-radius: 14px; border: 1px solid var(--border); overflow: hidden; height: 220px; }
  .pin {
    position: absolute; transform: translate(-50%, -50%); padding: 5px 10px; border-radius: 999px;
    background: var(--slate); border: 1px solid var(--cyan); color: var(--white); font-size: 11px; font-weight: 700; cursor: pointer;
    transition: transform 0.12s, background 0.12s;
  }
  .pin:hover { transform: translate(-50%, -50%) scale(1.06); }
  .pin.active { background: var(--cyan); border-color: var(--white); }

  /* Desktop Responsive Shell (>= 820px) */
  @media (min-width: 820px) {
    .app-shell {
      max-width: 100%; width: 100%; flex-direction: row; padding-bottom: 0;
      border-left: none; border-right: none;
    }
    .sidebar {
      display: flex; flex-direction: column; width: 250px; flex-shrink: 0;
      background: linear-gradient(180deg, var(--black) 0%, var(--slate) 68%, rgba(0,132,240,0.22) 100%);
      border-right: 1px solid var(--border); padding: 24px 16px; gap: 8px;
      position: sticky; top: 0; height: 100vh;
    }
    .sidebar-brand { padding: 4px 10px 16px; border-bottom: 1px solid var(--border); margin-bottom: 8px; }
    .sidebar-brand h2 { font-size: 18px; font-weight: 800; color: var(--white); }
    .sidebar-brand p { font-size: 11px; color: var(--cyan); margin-top: 2px; }
    .side-btn {
      background: transparent; border: 1px solid transparent; border-radius: 12px;
      color: var(--muted); font-size: 13px; font-weight: 600; padding: 11px 12px;
      display: flex; align-items: center; gap: 10px; cursor: pointer; text-align: left;
      transition: all 0.15s;
    }
    .side-btn:hover { background: rgba(255,255,255,0.04); color: var(--white); }
    .side-btn.active { background: var(--cyan-glow); border-color: var(--cyan-subtle); color: var(--white); font-weight: 700; }
    .nav { display: none !important; }
    .content { padding: 24px 32px; gap: 20px; }
    .cards-grid { grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 16px; }
    .ev-layout { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 18px; align-items: start; }
    .map-box { height: 320px; }
    .chips { flex-wrap: wrap; }
  }
</style>
</head>
<body>
<div class="app-shell">
  <aside id="sidebar" class="sidebar" style="display:none;">
    <div class="sidebar-brand">
      <h2>⚡ SmartMobility AI</h2>
      <p>Python 3 • SQLite • ML</p>
    </div>
    <button class="side-btn" data-tab="home" onclick="go('home')"><span>🏠</span><span>Home Dashboard</span></button>
    <button class="side-btn" data-tab="essentials" onclick="go('essentials')"><span>📦</span><span>Travel Essentials</span></button>
    <button class="side-btn" data-tab="ev" onclick="go('ev')"><span>⚡</span><span>EV Charging</span></button>
    <button class="side-btn" data-tab="exchange" onclick="go('exchange')"><span>⇄</span><span>Slot Exchange</span></button>
    <button class="side-btn" data-tab="analytics" onclick="go('analytics')"><span>📊</span><span>AI Insights</span></button>
    <button class="side-btn" data-tab="owner" onclick="go('owner')"><span>🔌</span><span>Owner Portal</span></button>
    <button class="side-btn" data-tab="admin" onclick="go('admin')"><span>🛡️</span><span>Admin Dashboard</span></button>
    <button class="side-btn" data-tab="profile" onclick="go('profile')"><span>👤</span><span>Profile</span></button>
  </aside>
  <main class="main-area">
    <div id="app"></div>
  </main>
  <div id="nav" class="nav" style="display:none;">
    <button class="nav-btn" data-tab="home" onclick="go('home')"><span>🏠</span><span>Home</span></button>
    <button class="nav-btn" data-tab="essentials" onclick="go('essentials')"><span>📦</span><span>Essentials</span></button>
    <button class="nav-btn" data-tab="ev" onclick="go('ev')"><span>⚡</span><span>EV Charge</span></button>
    <button class="nav-btn" data-tab="analytics" onclick="go('analytics')"><span>📊</span><span>AI Insights</span></button>
    <button class="nav-btn" data-tab="profile" onclick="go('profile')"><span>👤</span><span>Profile</span></button>
  </div>
</div>

<script>
let STATE = null;
let SCREEN = 'auth';
let PARAMS = {};
let EV_TYPE = 'All';
let EV_CONN = 'All';
let ESS_CAT = 'All';
let SELECTED_STN_ID = 'stn-1';
let BOOK_SLOT_ID = '';
let BOOK_DUR = 45;
let BOOK_CONN = 'CCS2';
let BOOK_RISK = null;
let ANALYTICS_MODE = 'ev';

async function api(url, body) {
  const res = await fetch(url, body ? {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(body)
  } : undefined);
  return res.json();
}

async function init() {
  STATE = await api('/api/state');
  render();
}

function go(screen, params = {}) {
  SCREEN = screen;
  PARAMS = params;
  BOOK_SLOT_ID = '';
  BOOK_RISK = null;
  render();
}

function render() {
  const app = document.getElementById('app');
  const nav = document.getElementById('nav');
  const sidebar = document.getElementById('sidebar');
  if (!STATE) { app.innerHTML = '<div class="content"><p>Loading Python SQLite State...</p></div>'; return; }

  const showNav = ['home','essentials','ev','analytics','profile'].includes(SCREEN);
  const showSidebar = SCREEN !== 'auth';
  nav.style.display = showNav ? 'grid' : 'none';
  if (sidebar) sidebar.style.display = showSidebar ? '' : 'none';
  document.querySelectorAll('.nav-btn, .side-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === SCREEN));

  if (SCREEN === 'auth') return renderAuth(app);
  if (SCREEN === 'home') return renderHome(app);
  if (SCREEN === 'essentials') return renderEssentials(app);
  if (SCREEN === 'request') return renderRequest(app);
  if (SCREEN === 'ev') return renderEV(app);
  if (SCREEN === 'book') return renderBook(app);
  if (SCREEN === 'exchange') return renderExchange(app);
  if (SCREEN === 'analytics') return renderAnalytics(app);
  if (SCREEN === 'profile') return renderProfile(app);
  if (SCREEN === 'notifications') return renderNotifications(app);
  if (SCREEN === 'owner') return renderOwner(app);
  if (SCREEN === 'admin') return renderAdmin(app);
}

function renderAuth(el) {
  el.innerHTML = `
  <div class="content" style="justify-content:center;min-height:92vh;">
    <div style="text-align:center;margin-bottom:10px;">
      <div style="font-size:34px;">⚡</div>
      <h1 style="font-size:26px;font-weight:800;">SmartMobility AI</h1>
      <p class="muted">Python + SQLite Edition • One Platform. Smarter Travel.</p>
    </div>
    <div class="card">
      <p class="muted">Demo Credentials Pre-Filled</p>
      <input id="email" class="input" value="mohith@smartmobility.demo" placeholder="Email" />
      <input id="pwd" class="input" type="password" value="password123" placeholder="Password" />
      <p id="authErr" class="error"></p>
      <button class="btn btn-primary" onclick="doLogin()">Login to SmartMobility AI</button>
    </div>
  </div>`;
}

async function doLogin() {
  const res = await api('/api/login', {
    email: document.getElementById('email').value,
    password: document.getElementById('pwd').value
  });
  if (!res.ok) { document.getElementById('authErr').textContent = res.error; return; }
  STATE = res.state;
  go('home');
}

function renderHome(el) {
  const unread = STATE.notifications.filter(n => !n.read).length;
  const activeReq = STATE.itemRequests.filter(r => !['Delivered','Cancelled'].includes(r.status)).length;
  const activeRes = STATE.reservations.filter(r => r.status === 'Confirmed').length;
  const bestStn = [...STATE.chargingStations].sort((a,b) => (b.available_ports*2 - b.distance_km) - (a.available_ports*2 - a.distance_km))[0];

  el.innerHTML = `
  <div class="content">
    <div class="between">
      <div>
        <h1 style="font-size:24px;">Welcome back, ${STATE.user.name}</h1>
        <p style="font-size:12px;color:var(--cyan);">📍 HITEC City, Hyderabad (Python + SQLite)</p>
      </div>
      <div class="row">
        <button class="btn btn-secondary" style="padding:8px 12px;" onclick="go('notifications')">🔔 ${unread}</button>
        <button class="btn btn-secondary" style="padding:8px 12px;border-radius:999px;" onclick="go('profile')">${STATE.user.avatar_initials}</button>
      </div>
    </div>

    <div class="grid-2">
      <div class="card" style="cursor:pointer;" onclick="go('essentials')">
        <span style="font-size:22px;">📦</span>
        <h3>Travel Essentials</h3>
        <p class="muted">Water, food, first-aid & cables</p>
        <span style="color:var(--cyan);font-size:12px;font-weight:700;">Browse Items →</span>
      </div>
      <div class="card" style="cursor:pointer;" onclick="go('ev')">
        <span style="font-size:22px;">⚡</span>
        <h3>EV Charging</h3>
        <p class="muted">Public, Community & Home slots</p>
        <span style="color:var(--cyan);font-size:12px;font-weight:700;">Find Chargers →</span>
      </div>
    </div>

    <div class="ai-banner" onclick="go('analytics')">
      <div class="between">
        <strong style="font-size:14px;">🧠 AI Demand Insight (Python ML)</strong>
        <span class="badge">Peak ${STATE.forecast.peakEvIndex}%</span>
      </div>
      <p style="font-size:13px;">${STATE.forecast.insightText}</p>
      <span style="color:var(--cyan);font-size:12px;font-weight:700;">Open AI Demand Analytics →</span>
    </div>

    <div class="card">
      <div class="between">
        <div>
          <p class="muted">Least Crowded EV Hub</p>
          <strong>${bestStn.name}</strong>
          <p class="muted">${bestStn.available_ports}/${bestStn.total_ports} ports • ${bestStn.distance_km} km</p>
        </div>
        <button class="btn btn-primary" onclick="go('book',{stationId:'${bestStn.id}'})">Book</button>
      </div>
    </div>

    <div class="grid-2">
      <div class="card" style="cursor:pointer;" onclick="go('essentials')">
        <span style="font-size:22px;font-weight:800;color:var(--cyan);">${activeReq}</span>
        <span class="muted">Active Item Requests</span>
      </div>
      <div class="card" style="cursor:pointer;" onclick="go('exchange')">
        <span style="font-size:22px;font-weight:800;color:var(--cyan);">${activeRes}</span>
        <span class="muted">Upcoming EV Slots</span>
      </div>
    </div>
  </div>`;
}

function renderEssentials(el) {
  const cats = ['All','Drinking Water','Food','First-Aid Kits','Emergency Kits','Charging Cables','Other Essentials'];
  const items = STATE.travelItems.filter(i => ESS_CAT === 'All' || i.category === ESS_CAT);
  el.innerHTML = `
  <div class="header">
    <div><h1>Travel Essentials</h1><p>Hyderabad Demo Providers • SQLite</p></div>
  </div>
  <div class="content">
    <div class="chips">
      ${cats.map(c => `<button class="chip ${ESS_CAT===c?'active':''}" onclick="ESS_CAT='${c}';render()">${c}</button>`).join('')}
    </div>
    <div class="cards-grid">
      ${items.map(i => `
        <div class="card">
          <div class="between"><span class="badge slate">${i.category}</span><span class="muted">${i.distance_km} km • ~${i.eta_minutes} min</span></div>
          <strong>${i.name}</strong>
          <p class="muted">${i.provider_name} (${i.provider_area})</p>
          <div class="between">
            <strong style="color:var(--cyan);">₹${i.price_inr}</strong>
            <button class="btn btn-primary" ${!i.in_stock?'disabled':''} onclick="go('request',{itemId:'${i.id}'})">${i.in_stock?'Request':'Out of Stock'}</button>
          </div>
        </div>`).join('')}
    </div>
    <h3>My Item Requests (${STATE.itemRequests.length})</h3>
    <div class="cards-grid">
      ${STATE.itemRequests.map(r => `
        <div class="card">
          <div class="between"><strong>${r.item_name} (x${r.quantity})</strong><span class="badge">${r.status}</span></div>
          <p class="muted">₹${r.total_inr} • ${r.payment_method}</p>
          ${!['Delivered','Cancelled'].includes(r.status) ? `
            <div class="row">
              <button class="btn btn-primary" style="flex:1;" onclick="advanceReq('${r.id}')">Advance Status</button>
              <button class="btn btn-secondary" onclick="cancelReq('${r.id}')">Cancel</button>
            </div>`:''}
        </div>`).join('')}
    </div>
  </div>`;
}

async function advanceReq(id) { STATE = (await api('/api/advance-request',{requestId:id})).state; render(); }
async function cancelReq(id) { STATE = (await api('/api/cancel-request',{requestId:id})).state; render(); }

function renderRequest(el) {
  const item = STATE.travelItems.find(i => i.id === PARAMS.itemId) || STATE.travelItems[0];
  el.innerHTML = `
  <div class="header">
    <button class="btn btn-secondary" onclick="go('essentials')">←</button>
    <div><h1>Request & Payment</h1><p>Simulated Checkout • SQLite</p></div>
  </div>
  <div class="content">
    <div class="card">
      <strong>${item.name}</strong>
      <p class="muted">${item.provider_name} • ₹${item.price_inr} + ₹${item.delivery_fee_inr} delivery</p>
      <label class="muted">Quantity</label>
      <input id="reqQty" type="number" min="1" max="${Math.max(1,item.available_qty)}" value="1" class="input" />
      <label class="muted">Delivery Address</label>
      <input id="reqAddr" value="Cyber Towers Gate 2, HITEC City, Hyderabad" class="input" />
      <label class="muted">Payment Method (Simulated)</label>
      <select id="reqPay" class="input">
        <option>UPI (Simulated)</option><option>Card (Simulated)</option><option>Cash on Delivery</option>
      </select>
      <p id="reqErr" class="error"></p>
      <button class="btn btn-primary" onclick="submitReq('${item.id}')">Confirm Request</button>
    </div>
  </div>`;
}

async function submitReq(itemId) {
  const res = await api('/api/request-item', {
    itemId,
    quantity: document.getElementById('reqQty').value,
    address: document.getElementById('reqAddr').value,
    paymentMethod: document.getElementById('reqPay').value,
  });
  if (!res.ok) { document.getElementById('reqErr').textContent = res.error; return; }
  STATE = res.state;
  go('essentials');
}

function renderEV(el) {
  const types = ['All','Public','Community','Home'];
  const conns = ['All','CCS2','Type 2','CHAdeMO','Bharat DC-001'];
  const filtered = STATE.chargingStations.filter(s =>
    (EV_TYPE==='All' || s.station_type===EV_TYPE) &&
    (EV_CONN==='All' || s.connectors.includes(EV_CONN))
  );
  const sel = filtered.find(s => s.id === SELECTED_STN_ID) || filtered[0];

  el.innerHTML = `
  <div class="header">
    <div><h1>EV Charging</h1><p>Public, Community & Home • Haversine</p></div>
    <button class="btn btn-secondary" onclick="go('exchange')">⇄ Swap</button>
  </div>
  <div class="content">
    <div class="chips">
      ${types.map(t => `<button class="chip ${EV_TYPE===t?'active':''}" onclick="EV_TYPE='${t}';render()">${t==='All'?'All Types':t}</button>`).join('')}
      ${conns.map(c => `<button class="chip ${EV_CONN===c?'active':''}" onclick="EV_CONN='${c}';render()">${c}</button>`).join('')}
    </div>
    <div class="ev-layout">
      <div class="map-box">
        <svg width="100%" height="100%" viewBox="0 0 360 210">
          <rect width="360" height="210" fill="#05080B"/>
          <path d="M 20 185 Q 90 115 155 65 T 330 40" stroke="#0084F0" stroke-opacity="0.35" stroke-width="2.5" fill="none" stroke-dasharray="6 4"/>
          <circle cx="162" cy="78" r="6" fill="#0084F0" stroke="#FFFFFF" stroke-width="2"/>
        </svg>
        ${filtered.map(s => `<button class="pin ${sel && sel.id===s.id?'active':''}" style="left:${s.map_x}%;top:${s.map_y}%;" onclick="SELECTED_STN_ID='${s.id}';render()">⚡ ${s.available_ports} free</button>`).join('')}
      </div>
      ${sel ? `
        <div class="card cyan-border">
          <div class="between"><span class="badge">${sel.station_type} • ★ ${sel.rating.toFixed(1)}</span><button class="btn btn-secondary" style="padding:4px 10px;" onclick="toggleSave('${sel.id}')">${STATE.savedStationIds.includes(sel.id)?'★ Saved':'☆ Save'}</button></div>
          <strong>${sel.name}</strong>
          <p class="muted">${sel.address}</p>
          <p class="muted">${sel.distance_km} km • ${sel.charging_speed_kw} kW • ₹${sel.price_per_kwh_inr}/kWh • ${sel.connectors.join(', ')}</p>
          <button class="btn btn-primary" onclick="go('book',{stationId:'${sel.id}'})">Check Slots & Book</button>
        </div>`:''}
    </div>
  </div>`;
}

async function toggleSave(id) { STATE = (await api('/api/toggle-save',{stationId:id})).state; render(); }

function renderBook(el) {
  const stn = STATE.chargingStations.find(s => s.id === PARAMS.stationId) || STATE.chargingStations[0];
  if (!stn.connectors.includes(BOOK_CONN)) BOOK_CONN = stn.connectors[0];
  const slots = STATE.chargingSlots.filter(sl => sl.station_id === stn.id);

  el.innerHTML = `
  <div class="header">
    <button class="btn btn-secondary" onclick="go('ev')">←</button>
    <div><h1>Book Charging Slot</h1><p>${stn.station_type} • ML Risk Check</p></div>
  </div>
  <div class="content">
    <div class="card">
      <strong>${stn.name}</strong>
      <p class="muted">${stn.charging_speed_kw} kW • ₹${stn.price_per_kwh_inr}/kWh</p>
    </div>
    <div class="card">
      <strong>Select Time Slot</strong>
      ${slots.slice(0,6).map(sl => `
        <div class="slot-row ${!sl.is_available?'booked':''} ${BOOK_SLOT_ID===sl.id?'selected':''}"
             onclick="${sl.is_available ? `selectSlot('${stn.id}','${sl.id}')` : ''}">
          <span>${sl.date} • ${sl.display_label}</span>
          <span class="badge ${!sl.is_available?'slate':''}">${!sl.is_available?'Booked':(BOOK_SLOT_ID===sl.id?'Selected':'Free')}</span>
        </div>`).join('')}
    </div>
    ${BOOK_RISK ? `
      <div class="card cyan-border">
        <div class="between"><strong>🧠 ML Cancellation-Risk Check</strong><span class="badge ${BOOK_RISK.isHighRisk?'white':''}">${BOOK_RISK.riskLevel} (${BOOK_RISK.percentage}%)</span></div>
        <p class="muted">${BOOK_RISK.summaryText}</p>
      </div>`:''}
    <p id="bookErr" class="error"></p>
    <button class="btn btn-primary" onclick="confirmBook('${stn.id}')">Confirm Charging Booking</button>
  </div>`;
}

async function selectSlot(stnId, slotId) {
  BOOK_SLOT_ID = slotId;
  const res = await api('/api/predict-risk', { stationId: stnId, slotId, durationMin: BOOK_DUR });
  if (res.ok) BOOK_RISK = res.prediction;
  render();
}

async function confirmBook(stnId) {
  if (!BOOK_SLOT_ID) { document.getElementById('bookErr').textContent = 'Please select an available slot.'; return; }
  const res = await api('/api/book-slot', { stationId: stnId, slotId: BOOK_SLOT_ID, connectorType: BOOK_CONN, durationMin: BOOK_DUR });
  if (!res.ok) { document.getElementById('bookErr').textContent = res.error; return; }
  STATE = res.state;
  go('exchange');
}

function renderExchange(el) {
  el.innerHTML = `
  <div class="header">
    <button class="btn btn-secondary" onclick="go('ev')">←</button>
    <div><h1>Reservations & Exchange</h1><p>Compatibility Score (35/30/20/15%)</p></div>
  </div>
  <div class="content">
    <h3>Your Reservations</h3>
    ${STATE.reservations.map(r => `
      <div class="card cyan-border">
        <div class="between"><strong>${r.station_name}</strong><span class="badge">${r.status}</span></div>
        <p class="muted">${r.date} • ${r.time_label} • ${r.connector_type} • ₹${r.estimated_cost_inr}</p>
        <p class="muted">ML Cancel Risk: ${Math.round((r.cancellation_risk||0)*100)}% (${r.risk_level||'Low'})</p>
        ${r.status==='Confirmed'?`
          <div class="row">
            <button class="btn btn-outlined" style="flex:1;" onclick="proposeSwap('${r.id}')">Offer for Exchange</button>
            <button class="btn btn-secondary" onclick="cancelRes('${r.id}')">Cancel</button>
          </div>`:''}
      </div>`).join('')}

    <h3>Available Slot Exchange Requests</h3>
    ${STATE.exchangeRequests.map(ex => `
      <div class="card">
        <div class="between"><strong>⇄ ${ex.from_user_name}</strong><span class="badge ${ex.compatibility.eligible?'':'slate'}">${ex.compatibility.totalScore}% Match • ${ex.compatibility.eligible?'Eligible':'Low Fit'}</span></div>
        <p class="muted">Dist ${ex.compatibility.breakdown.distanceScore}% (35%) • Time ${ex.compatibility.breakdown.timeOverlapScore}% (30%) • Conn ${ex.compatibility.breakdown.connectorScore}% (20%) • Dur ${ex.compatibility.breakdown.durationFitScore}% (15%)</p>
        <p style="font-size:13px;">${ex.reason}</p>
        <p class="muted">Offers: ${ex.offered_station_name} (${ex.offered_time_label}) • Status: ${ex.status}</p>
        ${ex.status==='Pending'?`
          <div class="row">
            <button class="btn btn-primary" style="flex:1;" onclick="respEx('${ex.id}','Accepted')">Accept Exchange</button>
            <button class="btn btn-secondary" onclick="respEx('${ex.id}','Rejected')">Reject</button>
          </div>`:''}
      </div>`).join('')}
  </div>`;
}

async function proposeSwap(rid) {
  const reason = prompt('Reason for slot exchange (e.g. stuck in traffic):', 'Delayed in HITEC City traffic');
  if (reason === null) return;
  STATE = (await api('/api/propose-exchange', { reservationId: rid, reason })).state;
  render();
}
async function cancelRes(rid) { STATE = (await api('/api/cancel-reservation', { reservationId: rid })).state; render(); }
async function respEx(id, decision) { STATE = (await api('/api/respond-exchange', { exchangeId: id, decision })).state; render(); }

function renderAnalytics(el) {
  const f = STATE.forecast;
  const bars = f.series.map((pt, i) => {
    const val = ANALYTICS_MODE === 'ev' ? pt.evPred : pt.essPred;
    const h = Math.round((val / 100) * 110);
    return `<rect x="${22 + i*38}" y="${125 - h}" width="20" height="${h}" rx="4" fill="#0084F0" fill-opacity="${val>=78?1:0.45}"/><text x="${32 + i*38}" y="142" fill="#FFFFFF" font-size="8" text-anchor="middle">${pt.hourLabel.replace(' ','')}</text>`;
  }).join('');

  el.innerHTML = `
  <div class="header"><div><h1>AI Demand & ML Insights</h1><p>Python Weighted Avg + Logistic Regression</p></div></div>
  <div class="content">
    <div class="grid-2">
      <button class="btn ${ANALYTICS_MODE==='ev'?'btn-primary':'btn-secondary'}" onclick="ANALYTICS_MODE='ev';render()">EV Demand</button>
      <button class="btn ${ANALYTICS_MODE==='essentials'?'btn-primary':'btn-secondary'}" onclick="ANALYTICS_MODE='essentials';render()">Essentials</button>
    </div>
    <div class="card">
      <svg width="100%" height="150" viewBox="0 0 330 150">${bars}</svg>
    </div>
    <div class="card cyan-border">
      <strong>🧠 AI Recommendation</strong>
      <p style="font-size:13px;">${f.insightText}</p>
      <div class="grid-2">
        <div class="kpi"><span class="kpi-lbl">Peak Window</span><span class="kpi-val">${f.peakHourLabel}</span></div>
        <div class="kpi"><span class="kpi-lbl">Suggested Slot</span><span class="kpi-val">${f.recommendedSlotLabel}</span></div>
      </div>
    </div>
    <h3>ML Cancellation-Risk Benchmark (${f.datasetSize} Records)</h3>
    ${Object.entries(f.modelMetrics).map(([name, m]) => `
      <div class="card">
        <div class="between"><strong>${name}</strong><span class="badge ${name==='Logistic Regression'?'':'slate'}">${name==='Logistic Regression'?'Selected':'Evaluated'}</span></div>
        <p class="muted">Acc ${(m.accuracy*100).toFixed(1)}% • Prec ${(m.precision*100).toFixed(1)}% • Recall ${(m.recall*100).toFixed(1)}% • <strong style="color:var(--cyan);">F1 ${m.f1} • AUC ${m.roc_auc}</strong></p>
      </div>`).join('')}
  </div>`;
}

function renderProfile(el) {
  el.innerHTML = `
  <div class="header"><div><h1>Profile & Portals</h1><p>Account, History & Role Views</p></div></div>
  <div class="content">
    <div class="card">
      <strong>${STATE.user.name}</strong>
      <p class="muted">${STATE.user.email} • ${STATE.user.vehicle_model} (${STATE.user.preferred_connector})</p>
    </div>
    <button class="btn btn-secondary" onclick="go('owner')">🏠 Charger Owner Portal (List Charger)</button>
    <button class="btn btn-secondary" onclick="go('admin')">🛡️ Platform Admin Dashboard</button>
    <button class="btn btn-secondary" onclick="resetDemo()">↺ Reset SQLite Demo Data</button>
    <button class="btn btn-outlined" onclick="go('auth')">Logout</button>
  </div>`;
}

async function resetDemo() { STATE = (await api('/api/reset', {})).state; alert('Demo SQLite data restored.'); render(); }

function renderNotifications(el) {
  el.innerHTML = `
  <div class="header">
    <button class="btn btn-secondary" onclick="go('home')">←</button>
    <div><h1>Notifications</h1><p>Alerts & Updates</p></div>
    <button class="btn btn-secondary" onclick="markAllRead()">Read all</button>
  </div>
  <div class="content">
    ${STATE.notifications.map(n => `
      <div class="card ${!n.read?'cyan-border':''}">
        <div class="between"><strong>${n.title}</strong><span class="badge ${n.read?'slate':''}">${n.read?'Read':'New'}</span></div>
        <p class="muted">${n.message}</p>
      </div>`).join('')}
  </div>`;
}
async function markAllRead() { STATE = (await api('/api/mark-read', {})).state; render(); }

function renderOwner(el) {
  const list = STATE.chargingStations.filter(s => ['Home','Community'].includes(s.station_type));
  el.innerHTML = `
  <div class="header"><button class="btn btn-secondary" onclick="go('profile')">←</button><div><h1>Charger Owner Portal</h1><p>List Home & Community Chargers</p></div></div>
  <div class="content">
    <div class="card">
      <select id="oType" class="input"><option value="Home">Home Charger</option><option value="Community">Community Charger</option></select>
      <input id="oName" class="input" placeholder="Charger Name" />
      <input id="oArea" class="input" placeholder="Area (e.g. Kondapur)" />
      <input id="oAddr" class="input" placeholder="Street Address" />
      <div class="grid-3">
        <input id="oSpeed" class="input" value="7.4" placeholder="kW" />
        <input id="oPrice" class="input" value="11" placeholder="₹/kWh" />
        <input id="oPorts" class="input" value="1" placeholder="Ports" />
      </div>
      <p id="oErr" class="error"></p>
      <button class="btn btn-primary" onclick="addOwnerStn()">Publish Charger Listing</button>
    </div>
    ${list.map(s => `<div class="card"><div class="between"><strong>${s.name}</strong><span class="badge">${s.station_type}</span></div><p class="muted">${s.address} • ${s.charging_speed_kw} kW • ₹${s.price_per_kwh_inr}/kWh</p></div>`).join('')}
  </div>`;
}

async function addOwnerStn() {
  const res = await api('/api/add-station', {
    stationType: document.getElementById('oType').value,
    name: document.getElementById('oName').value,
    area: document.getElementById('oArea').value,
    address: document.getElementById('oAddr').value,
    speedKw: document.getElementById('oSpeed').value,
    priceInr: document.getElementById('oPrice').value,
    ports: document.getElementById('oPorts').value,
  });
  if (!res.ok) { document.getElementById('oErr').textContent = res.error; return; }
  STATE = res.state;
  render();
}

function renderAdmin(el) {
  const highRisk = STATE.reservations.filter(r => (r.cancellation_risk||0) >= 0.58 && r.status === 'Confirmed');
  el.innerHTML = `
  <div class="header"><button class="btn btn-secondary" onclick="go('profile')">←</button><div><h1>Platform Admin Dashboard</h1><p>SQLite Monitoring & Disputes</p></div></div>
  <div class="content">
    <div class="grid-3">
      <div class="kpi"><span class="kpi-lbl">Stations</span><span class="kpi-val">${STATE.chargingStations.length}</span></div>
      <div class="kpi"><span class="kpi-lbl">Bookings</span><span class="kpi-val">${STATE.reservations.length}</span></div>
      <div class="kpi"><span class="kpi-lbl">High Risk</span><span class="kpi-val">${highRisk.length}</span></div>
    </div>
    <h3>Disputes (${STATE.disputes.length})</h3>
    ${STATE.disputes.map(d => `
      <div class="card">
        <div class="between"><strong>${d.station_name}</strong><span class="badge ${d.status==='Open'?'white':''}">${d.status}</span></div>
        <p class="muted">Reported by ${d.reported_by}: ${d.issue}</p>
        ${d.status==='Open'?`<button class="btn btn-primary" onclick="resolveDisp('${d.id}')">Mark Dispute Resolved</button>`:''}
      </div>`).join('')}
  </div>`;
}
async function resolveDisp(id) { STATE = (await api('/api/resolve-dispute', { disputeId: id })).state; render(); }

init();
</script>
</body>
</html>
"""
