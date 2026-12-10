# 3/4" PVC Backpack MOLLE / PALS Carrier Clip

A 1-piece, **100% support-free**, tool-free parametric backpack carrier clip designed to carry a folded 121.5 MHz ELT direction-finding tape-measure Yagi vertically on standard **MOLLE / PALS** backpack webbing.

![MOLLE Carrier Clip 4-view preview](preview.png)

## Features

- **Tool-Free Snap-On 3/4" PVC C-Clip:** Sized for standard **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) with `0.25 mm` radial clearance, a `215°` wrap (`0.50 mm`/side snap engagement), and `45°` flared entry lips so you can snap it onto the rear boom pipe (or leave it permanently installed and slide the whole folded antenna onto your pack).
- **Dual Recessed `45°` Zip-Tie Grooves:** Two `5.5 mm` wide, `1.1 mm` deep circumferential grooves wrap `360°` cleanly below the top shoulder bar and inside the webbing clearance gap so optional standard `4.8 mm` zip ties lock the clip rock-solid to the PVC boom without interfering with MOLLE webbing.
- **Dual Top-Entry PALS / MOLLE Slats (2 Full Rows):**
  - Spaced on standard MIL-STD PALS **`1.50"` (`38.1 mm`)** horizontal column pitch (`22.0 × 4.5 mm` slats fit easily even through tight stitched Cordura loops).
  - **`84.0 mm`** usable drop below the `12 mm` top shoulder bar engages **2 full `1"` (`25.4 mm`) PALS webbing rows** (Row 1 + `1"` gap + Row 2) with zero twist or flop.
  - Chamfered vertical slat edges and `11 mm` tapered **bullet-nose tips** (`22 mm → 12 mm`) glide straight down through PALS loops from the top without snagging.
  - **`6.5 mm` webbing clearance channel** behind the C-clip leaves room for thick tactical pack webbing plus recessed zip ties.
- **Dual `45°` Anti-Bounce Retention Bumps:** Subtle `1.8 mm` inward ramped bumps right below Row 1 and Row 2 click gently past each PALS strap so the antenna won't bounce out while hiking or scrambling, yet still pulls smoothly upward when you deploy it.
- **Paracord / Shock-Cord Retention Eyelet:** Centered `Ø5.5 mm` vertical through-hole in the top shoulder bar for an optional shock-cord retainer loop, carabiner lanyard, or dummy cord.
- **Reinforced Root Geometry:** Outer `1.5 mm` `45°`-tapered root spines on both slats plus an underside `45°` center bridge gusset stiffen the load-bearing top shoulder without needing a single support.

## Field Use Tips

- **Mount on the Rear Boom** (above the `ReflectorHub`, or on the exposed PVC between `ReflectorHub` and `RearHub`) with the slats pointing **downward** toward the handle end so the folded antenna hangs balanced and vertical on the side or back of your pack.
- **Quick-detach or permanent:** Leave it clipped to the boom with two zip ties so you can slide the entire folded Yagi straight into your pack's MOLLE webbing whenever you're hiking hands-free, and lift it straight out in one second when you get a hit.
- **Optional shock cord:** Thread a loop of `1/8"` (`3 mm`) bungee cord through the top `Ø5.5 mm` eyelet and over the pack's top strap for extra security during bushwhacking.

## Overall Dimensions

- **Overall Envelope:** `60.1 × 35.6 × 96.0 mm` (`2.37" × 1.40" × 3.78"`)
- **Mass (PETG @ 30% infill):** `~46 g` (`35.3 cm³` solid volume)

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
| `slat_w` | `22.0 mm` | `18 – 26 mm` | Individual MOLLE slat width |
| `slat_t` | `4.5 mm` | `3.5 – 6.0 mm` | MOLLE slat thickness |
| `slat_len` | `96.0 mm` | `60 – 110 mm` | Overall height including `12 mm` top shoulder bar (2 full PALS rows) |
| `bar_h` | `12.0 mm` | `9 – 16 mm` | Top shoulder crossbar height (flat on build plate at `Z = 0`) |
| `web_gap` | `6.5 mm` | `5.0 – 9.0 mm` | Clearance channel between C-clip back and MOLLE slats |
| `bump_h` | `1.8 mm` | `1.0 – 2.5 mm` | Inward `45°`-ramped anti-bounce retention bump height |

## Print Settings (Pre-Baked in [`molle_mount.3mf`](molle_mount.3mf))

[`molle_mount.3mf`](molle_mount.3mf) is pre-oriented upside-down on the flat `Z = 0` top shoulder bar and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every groove, gusset, bump, and taper is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (avoid brittle PLA or stiff PETG-CF so the `215°` C-clip keeps its springiness).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `30%` gyroid
- **Brim:** `outer_only` (`8 mm`) — keeps the tall `96 mm` slats rock-steady on the bed without filling the C-clip bore or lanyard eyelet.

## Files

- [`molle_mount.3mf`](molle_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`molle_mount.step`](molle_mount.step) — STEP CAD exchange model
- [`molle_mount.sc`](molle_mount.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
