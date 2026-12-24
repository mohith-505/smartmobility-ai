# 13 — Security & Privacy Review

## 1. Current Security Posture (Honest Assessment)

| Area | Current Implementation | Security Status / Risk | Recommended Production Fix |
|---|---|---|---|
| **Authentication** | `loginDemo` / `registerDemo` in `useAppStore.ts` | **Demo Only** — allows quick local login and stores demo passwords in plain text in `AsyncStorage` | Use backend auth (JWT + bcrypt/Argon2 password hashing + `expo-secure-store` for tokens) |
| **Data Storage** | `AsyncStorage` (`smartmobility-ai-store-v2`) | Unencrypted local storage | Store sensitive tokens in `expo-secure-store`; keep PII on a secured backend DB |
| **Input Validation** | Email `@` check, password length ≥ 4, address length ≥ 5, numeric range checks in `owner/index.tsx` | Basic client-side validation | Enforce strict schema validation (e.g., Pydantic / Zod) on the backend API |
| **Location Privacy** | `expo-location` foreground permission (`resolveUserLocation` in `locationService.ts`) | **Good** — requests foreground-only permission and gracefully falls back to `DEMO_LOCATION` if denied | Continue foreground-only access; never log raw GPS history without consent |
| **Payments** | `UPI (Simulated)`, `Card (Simulated)`, `Cash on Delivery` | **Safe Demo** — explicitly labeled simulated; collects zero real card/UPI credentials | Integrate PCI-DSS compliant gateway (Razorpay / Stripe SDK) in production |
| **REST API (`backend/app.py`)** | Local `http.server` with `Access-Control-Allow-Origin: *` | **Prototype Only** — no rate limiting, HTTPS, or auth middleware | Add TLS/HTTPS, JWT verification, CORS allowlist, and rate limiting |
| **Environment Variables** | `.env.example` contains only `EXPO_PUBLIC_DEMO_CITY` and `EXPO_PUBLIC_ENABLE_SIMULATED_MODE` | **Clean** — no secrets committed | Keep secrets out of `EXPO_PUBLIC_*` (which are bundled into client JS) |
