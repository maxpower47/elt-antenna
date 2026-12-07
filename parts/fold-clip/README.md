# Folded Boom Retention Clip (90° Rotating Capture)

1-piece, support-free 3D-printable retention clip that holds the folded **3/4" Schedule 40 PVC** boom pipes closed for transport on the 121.5 MHz ELT direction-finding tape-measure Yagi.

Snaps onto the rear boom pipe with a **captive zip-tie tunnel & recessed groove** (dial in light thumb-rotation drag with a standard `4.8 mm` zip tie so the clip never falls off and stays parked sideways when deployed), then **rotates up around the pipe** so its **90°-rotated capture C-clip** sweeps straight onto the folded front boom pipe and snaps locked. Because the capture mouth opens sideways (perpendicular to the unfolding direction), unfolding forces bear against the solid back wall rather than prying open the clip mouth.

![Folded Boom Retention Clip 4-View Preview](preview.png)

## Included Files

- `fold_clip.3mf` — Print-ready Bambu Studio X2D PETG `.3mf` (`35.6 × 72.5 × 24.0 mm`, pre-oriented flat at `Z = 0`, 100% support-free)
- `fold_clip.sc` — Parametric SolidCraft source design (3 sketches at 0 DOF, 9 features with 0 warnings/errors)
- `fold_clip.step` — STEP CAD exchange file

## Key Features

- **90°-rotated sweeping capture:** Lower C-clip (`Ø27.17 mm` smooth-pivoting bore) mounts on one PVC pipe; upper C-clip (`Ø26.97 mm` snug snap-fit bore) opens sideways (`90°`) so rotating the clip around the first pipe sweeps cleanly onto the folded second pipe and locks it against unfolding.
- **Built-in folded-gap compliance (`pipe_gap = 13.5 mm`, `gap_play = 1.8 mm`):** Stadium-elongated capture bore cleanly accommodates folded pipe gaps from **`12.6 mm` (`0.50"`) to `14.4 mm` (`0.57"`, exact CAD folded hinge gap `14.35 mm`)** without prying or stressing the printed hinge.
- **Captive curved zip-tie channel:** Recessed `5.8 × 1.2 mm` outer groove around the pivot clip flows straight through a self-supporting `45°`-roofed captive tunnel inside the bridge neck — thread a standard `4.8 mm` (50 lb) zip tie and cinch just snug for smooth, rattle-free rotation drag.
- **Ergonomic & field-ready:** `3.0 mm` blended neck fillets, `1.6 mm` rounded lead-in jaw tips on all four jaws, and `0.8 mm` top/bottom chamfers.

## Driving Parameters

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | 25–36 mm | 3/4" Sch 40 PVC pipe OD (`1.050"`) |
| `pivot_clearance` | `0.50 mm` | 0.2–1.0 mm | Smooth rotating diametral clearance on Pipe 1 pivot clip |
| `capture_clearance` | `0.30 mm` | 0.1–0.7 mm | Snug snap-fit diametral clearance on Pipe 2 capture clip |
| `pipe_gap` | `13.5 mm` | 11.5–22 mm | Nominal gap between folded PVC pipes (centers `0.50"`–`0.57"`) |
| `gap_play` | `1.8 mm` | 0–4.0 mm | Radial bore elongation in capture clip for zero-bind latching |
| `clip_wall` | `4.2 mm` | 3.2–6.0 mm | C-clip wall thickness for PETG spring retention |
| `clip_w` | `24.0 mm` | 16–36 mm | Axial width along the PVC pipes (print height) |
| `ziptie_w` | `5.8 mm` | 4.5–8.0 mm | Width of captive zip-tie channel on Pipe 1 |
| `ziptie_d` | `1.2 mm` | 0.8–1.8 mm | Depth of recessed outer zip-tie groove on Pipe 1 |
| `neck_w` | `14.0 mm` | 10–18 mm | Structural bridge width between the two clips |
| `edge_chamfer` | `0.8 mm` | 0.4–1.2 mm | Top & bottom perimeter edge chamfer |

## Print Settings (Baked into `.3mf` for Bambu Lab X2D 0.4 mm PETG)

- **Orientation:** Flat on `Z = 0` (pipe bores vertical) so continuous XY perimeter loops wrap around both C-clips for maximum spring strength.
- **Settings:** **PETG** (or ASA), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill, **no supports**, **no brim**.
