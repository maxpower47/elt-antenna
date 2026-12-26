# 3/4" PVC Backpack MOLLE / PALS Carrier Clip

A 1-piece, **100% support-free**, tool-free parametric backpack carrier clip designed to carry a folded 121.5 MHz ELT direction-finding tape-measure Yagi vertically on standard **MOLLE / PALS** backpack webbing.

![MOLLE Carrier Clip 4-view preview](preview.png)

## Features

- **Tool-Free Snap-On 3/4" PVC C-Clip:** Sized for standard **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) with `0.25 mm` radial clearance, a `215°` wrap (`0.50 mm`/side snap engagement), `45°` flared entry lips, and a **flared `45°` lower webbing entry funnel** on the rear face so thick PALS straps guide straight into the clearance channel without snagging.
- **Dual Recessed `45°` Zip-Tie Grooves:** Two `5.5 mm` wide, `1.1 mm` deep circumferential grooves wrap `360°` cleanly below the top shoulder bar and inside the webbing clearance gap so optional standard `4.8 mm` zip ties lock the clip rock-solid to the PVC boom without interfering with MOLLE webbing.
- **Easy-Entry Staggered Dual PALS / MOLLE Slats (2 Full Rows):**
  - Spaced on standard MIL-STD PALS **`1.50"` (`38.1 mm`)** horizontal column pitch with slim **`17.0 mm` high-clearance slats** (`4.5 mm` base thickness, chamfered vertical edges) for generous lateral wiggle room through tight stitched Cordura loops.
  - **`14.0 mm` staggered lead-in (`112.0 mm` lead slat / `98.0 mm` follow slat):** The longer left lead slat enters each PALS row first to self-align the clip one-handed, letting the second slat drop straight into the adjacent column with zero fumbling — while **both** slats still fully engage **2 complete `1"` (`25.4 mm`) PALS webbing rows**.
  - **Inward-ramped shoehorn wedge tips:** Each slat tapers over `16.0 mm` from `17.0 mm → 6.0 mm` wide and `4.5 mm → 1.8 mm` thick with the **main wedge ramp facing inward toward the PALS webbing** (while the rear face stays flat against the backpack fabric with a subtle `0.6 mm` anti-snag nose bevel), so the thin leading tip slips straight behind tight flat-stitched PALS loops and smoothly scoops them outward into the webbing channel.
  - **Generous `11.0 mm` webbing clearance channel** behind the C-clip stands the PVC boom comfortably off the backpack, accommodating thick layered tactical pack webbing, recessed zip-tie heads, and effortless insertion with low drag.
- **Low-Drag Asymmetric Anti-Bounce Bumps:** Three subtle `1.2 mm` inward retention bumps (below Row 1 on both slats, plus below Row 2 on the lead slat) pair a shallow **`16°` insertion ramp** (glides down into webbing with minimal force) with a crisp **`45°` retention shoulder** (hooks cleanly under the PALS strap edge so the antenna won't bounce out while hiking).
- **Paracord / Shock-Cord Retention Eyelet:** Centered `Ø5.5 mm` vertical through-hole in the top shoulder bar for an optional shock-cord retainer loop, carabiner lanyard, or dummy cord.
- **Reinforced Root Geometry:** Outer `1.5 mm` tapered central stiffening spines along the upper root of both slats plus an underside `45°` center bridge gusset stiffen the load-bearing top shoulder without needing a single support.

## Field Use Tips

- **Mount on the Rear Boom** (above the `ReflectorHub`, or on the exposed PVC between `ReflectorHub` and `RearHub`) with the slats pointing **downward** toward the handle end so the folded antenna hangs balanced and vertical on the side or back of your pack.
- **One-handed insertion:** Guide the longer lead slat into the first PALS column first — once it catches, the second slat automatically aligns with the adjacent column and slides straight through both rows.
- **Optional shock cord:** Thread a loop of `1/8"` (`3 mm`) bungee cord through the top `Ø5.5 mm` eyelet and over the pack's top strap for extra security during bushwhacking.

## Overall Dimensions

- **Overall Envelope:** `55.1 × 41.3 × 112.0 mm` (`2.17" × 1.62" × 4.41"`)
- **Mass (PETG @ 30% infill):** `~44 g` (`33.8 cm³` solid volume)

## Driving Parameters ([`molle_mount.sc`](molle_mount.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial clearance inside the C-clip bore |
| `clip_wall` | `3.80 mm` | `3.0 – 5.0 mm` | PVC C-clip radial wall thickness |
| `clip_h` | `54.0 mm` | `42 – 70 mm` | PVC C-clip axial grip length along the boom |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed zip-tie groove width (fits standard `4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Recessed zip-tie groove depth |
| `molle_pitch` | `38.1 mm` | `34 – 44 mm` | Standard MIL-STD PALS horizontal column pitch (`1.50"`) |
| `slat_w` | `17.0 mm` | `14 – 22 mm` | Slim high-clearance MOLLE slat width |
| `slat_t` | `4.5 mm` | `3.5 – 6.0 mm` | MOLLE slat base thickness |
| `slat_len` | `98.0 mm` | `80 – 110 mm` | Follow-slat total height including `bar_h` (2 full PALS rows) |
| `slat_stagger` | `14.0 mm` | `0 – 18 mm` | Lead-slat extra length ahead of follow slat (`112.0 mm` lead slat) |
| `tip_len` | `16.0 mm` | `12 – 22 mm` | Bullet-nose width & wedge taper length at each slat tip |
| `tip_w` | `6.0 mm` | `4.5 – 9.0 mm` | Narrowed bullet-nose tip width for smooth loop entry |
| `tip_edge_t` | `1.8 mm` | `1.4 – 2.8 mm` | Wedge-tapered spatula thickness at slat nose |
| `bar_h` | `12.0 mm` | `9 – 16 mm` | Top shoulder crossbar height (flat on build plate at `Z = 0`) |
| `web_gap` | `11.0 mm` | `6.5 – 14.0 mm` | Clearance channel between C-clip back and MOLLE slats |
| `bump_h` | `1.2 mm` | `0.8 – 2.0 mm` | Low-drag asymmetric retention bump height (`45°` hold, `16°` entry) |
| `rib_t` | `1.5 mm` | `1.0 – 2.5 mm` | Outer longitudinal root stiffening spine thickness |

## Print Settings (Pre-Baked in [`molle_mount.3mf`](molle_mount.3mf))

[`molle_mount.3mf`](molle_mount.3mf) is pre-oriented upside-down on the flat `Z = 0` top shoulder bar and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every groove, gusset, bump hold shoulder, and taper is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (avoid brittle PLA or stiff PETG-CF so the `215°` C-clip keeps its springiness).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `30%` gyroid
- **Brim:** `outer_only` (`8 mm`) — keeps the tall `112 mm` slats rock-steady on the bed without filling the C-clip bore or lanyard eyelet.

## Files

- [`molle_mount.3mf`](molle_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`molle_mount.step`](molle_mount.step) — STEP CAD exchange model
- [`molle_mount.sc`](molle_mount.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
