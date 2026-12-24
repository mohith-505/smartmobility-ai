# 12 — UI/UX & Brand Identity System

## 1. Official Colour Palette (`src/theme/tokens.ts`)
SmartMobility AI enforces a strict 4-colour dark-first design system (**Stealth Black × Deep Slate × Electric Cyan**):

| Token | Name | HEX | Where Used |
|---|---|---|---|
| `COLORS.blackBase` | Black – Base | `#05080B` | Main screen backgrounds, splash screen, input fields, nav base |
| `COLORS.slateDepth` | Slate – Depth | `#0E1A24` | Cards, modals, panels, filter chips, elevated surfaces |
| `COLORS.cyanAccent` | Cyan – Accent | `#0084F0` | Primary buttons, active tab tint, badges, chart bars, map pins |
| `COLORS.white` | White – Text + Light | `#FFFFFF` | Primary headings, body text, trendlines, contrast badges |

### Why These Colours Work Together
- `#05080B` reduces OLED power draw and glare during night driving.
- `#0E1A24` creates subtle depth separation for cards without harsh borders.
- `#0084F0` gives high-visibility contrast against dark surfaces for primary CTAs and EV status indicators.

---

## 2. Gradients, Borders & Typography
- **Bottom Navigation Gradient (`GRADIENTS.navBar`):** `#05080B → #0E1A24 → #0084F0` rendered via `GradientSurface` (`src/components/GradientSurface.tsx` using `react-native-svg` `LinearGradient`) inside `src/app/(tabs)/_layout.tsx`.
- **Borders (`UI_BORDERS`):** Subtle translucent white (`rgba(255, 255, 255, 0.12)`) and cyan glow (`rgba(0, 132, 240, 0.35)`).
- **Typography (`TYPOGRAPHY`):** `h1` (26px Bold), `h2` (20px Bold), `h3` (16px SemiBold), `body` (14px), `caption` (12px), `button` (15px Bold).
- **Spacing & Radius:** Consistent `SPACING` (`xs: 4` to `xxxl: 32`) and `RADIUS` (`sm: 8`, `md: 12`, `lg: 16`, `xl: 20`, `pill: 999`).

---

## 3. Consistency Audit & Safe Modification
- **Consistency:** Every screen (`src/app/**`) and component (`src/components/**`) imports tokens from `src/theme/tokens.ts`. No off-palette colours are used.
- **How to Modify Safely:** Update `SPACING`, `RADIUS`, or `TYPOGRAPHY` in `src/theme/tokens.ts` to adjust spacing or font sizes globally without breaking layout logic. (Keep `COLORS` locked to preserve brand identity.)
