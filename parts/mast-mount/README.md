# 3/4" PVC Boom Mast & Tripod Mount

A 1-piece, **100% 3D-printed, support-free** 3-in-1 mast and camera tripod mount for the **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) Yagi boom — letting you deploy the folding antenna on a portable mast, fiberglass push-up pole, painter's pole, or camera tripod for fixed direction-finding sweeps or portable VHF voice comms (with elements tuned for your target band).

![3/4" PVC Boom Mast & Tripod Mount 4-view preview](preview.png)

## Features

- **3-in-1 Universal Mounting:**
  1. **Side-of-Mast `90°` V-Block Saddle (`Ø19–45 mm` / `3/4"–1-3/4"` OD):**
     - Offset cleanly to the side of the boom (`v_apex_dist = r_out + 1.5 mm`, giving `≥ 5.4 mm` clearance past the boom C-clip even on `19 mm` poles) so continuous masts pass straight alongside the boom at any height.
     - Pure 2-line tangent contact fits **3/4" PVC (`26.7 mm`)**, **1" PVC (`33.4 mm`)**, **1-1/4" PVC (`42.2 mm`)**, telescoping fiberglass masts, painter's poles, and tripod center columns.
     - Two vertical-printed **`4.2 × 14.5 mm` strap pass-through tunnels** (`34.5 mm` vertical span between outer edges) accept **`4.8 mm` heavy zip ties**, **reusable `1/2"` hook-and-loop (Velcro) cinch straps**, or **standard `1/2"` stainless worm-gear hose clamps**.
  2. **Native `38 mm` Arca-Swiss Quick-Release Tripod Foot (Zero Metal Hardware):**
     - Standard **`38.0 mm`** width with **`45°`** dovetail flanks and `6.0 mm` vertical jaw clearance — drops straight into any Arca-Swiss ball head or pan/tilt tripod head directly under the boom centerline.
  3. **Captive `1/4"-20` Tripod Thread Socket (Standard Camera Tripods):**
     - For standard `1/4"-20` tripod screws without an Arca-Swiss clamp: slide a standard hardware-store **`1/4"-20` hex nut** (`7/16"` / `11.1 mm` across flats) into the side-entry anti-rotation slot (`3.2 mm` solid PETG bearing floor, `15.0 mm` total screw depth) and thread the tripod screw straight into the `45°` teardrop bottom bore.
- **Instant Horizontal ↔ Vertical Polarization:**
  - **On a mast:** Secure the boom inside the `215°` C-clip with reusable Velcro straps or releasable zip ties — loosen and rotate the round 3/4" PVC boom **`90°`** to switch between **horizontal polarization** (direction finding / SSB) and **vertical polarization** (FM repeater & simplex voice comms).
  - **On a tripod:** Either rotate the boom `90°` in the C-clip or tilt the tripod ball/pan head `90°` into its vertical-portrait notch.
- **Heavy-Duty 3/4" PVC Boom C-Clip + Diagonal Open-Truss Pedestal:**
  - Extra-stout **`4.20 mm`** C-clip wall (`215°` wrap, `66.0 mm` axial length) with dual `45°`-flanked outer zip-tie grooves and `45°`-roofed pass-through tunnels (`Z = 10.5` and `55.5 mm`).
  - Upward-facing `145°` C-clip mouth keeps the mount completely below the boom top, preserving folded-boom clearance when mounted on the rear boom.
  - Diagonal-braced `XY` open-truss pedestal trims printed mass (`~95–110 g` in PETG @ `30%` gyroid) while keeping high torsional stiffness against wind gusts and providing a handy coax strain-relief / guy-line tie-off window.

## Field Mounting Tips

- **Balance point:** Snap `MastMount` onto the **exposed rear PVC boom** just behind `RearHub` (near the antenna's center of gravity) for minimal wind torque on a lightweight tripod, or behind `ReflectorHub` to keep a conductive metal mast clear of the reflector element.
- **Non-conductive masts recommended:** When using the antenna for VHF transmit/receive or precision DF, prefer a **PVC or fiberglass mast** (especially in vertical polarization) so the mast doesn't distort the radiation pattern or detune the elements. If using a metal tripod or mast, mount the boom behind `ReflectorHub` rather than right between the elements.
- **Switching polarization fast in the field:** Use two **`1/2"` reusable hook-and-loop cinch straps** (or releasable zip ties) through the boom zip-tie tunnels and mast strap tunnels so you can swap between horizontal and vertical polarization — or detach the antenna from the mast — in seconds with zero tools.

## Overall Dimensions

- **Overall Envelope:** `53.2 × 107.0 × 66.0 mm` (`2.09" × 4.21" × 2.60"`)
- **Mast Compatibility:** `Ø19–45 mm` (`3/4"–1-3/4"` OD) round poles/masts (`15.0 mm` deep `90°` V-block, `57.5 mm` tall vertical cradle)
- **Tripod Compatibility:** Standard `38.0 mm` Arca-Swiss dovetail + captive `1/4"-20` hex-nut socket (`3.2 mm` floor, `15.0 mm` bore depth)
- **Solid Volume:** `188.7 cm³` (`~95–110 g` printed in PETG at `30%` gyroid infill)

## Driving Parameters ([`mast_mount.sc`](mast_mount.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC boom outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial snap-fit clearance inside the boom C-clip |
| `clip_wall` | `4.20 mm` | `3.4 – 5.2 mm` | Heavy structural boom C-clip radial wall thickness |
| `mount_len` | `66.0 mm` | `56 – 80 mm` | Axial mount length along the PVC boom |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Boom zip-tie groove & tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Outer boom zip-tie groove depth |
| `vblock_depth` | `15.0 mm` | `10 – 20 mm` | Side `90°` mast V-block depth (`Ø19–45 mm` masts) |
| `strap_w` | `14.5 mm` | `8 – 18 mm` | Mast strap tunnel width (zip ties, `1/2"` hose clamps, or Velcro) |
| `arca_w` | `38.0 mm` | `36 – 42 mm` | Standard Arca-Swiss quick-release dovetail width |
| `nut_af` | `11.5 mm` | `10 – 13.5 mm` | Captive `1/4"-20` (`7/16"`) hex-nut across-flats pocket width |
| `nut_h` | `6.0 mm` | `5 – 7.5 mm` | Captive `1/4"-20` hex-nut thickness clearance |

## Print Settings (Pre-Baked in [`mast_mount.3mf`](mast_mount.3mf))

[`mast_mount.3mf`](mast_mount.3mf) is pre-oriented standing flat on its `Z = 0` end face (boom axis vertical, giving continuous `XY` perimeter loops around the PVC C-clip, both mast strap tunnels, the diagonal open truss, and the Arca-Swiss dovetail!) and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every boom zip-tie groove (`45°`), tunnel roof (`45°`), side mast V-block (`45°`), `1/4"-20` teardrop bore (`45°`), and captive hex-nut roof (`45°`) prints 100% support-free.
- **Material:** Plain **PETG** or **ASA** (recommended for outdoor UV/heat resistance, springy C-clip snap-fit, and impact toughness on a wind-loaded mast; avoid brittle PLA or stiff PETG-CF on the snap-fit C-clip).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `30%` gyroid
- **Brim:** `no_brim` (large flat `Z = 0` footprint sits rock-solid on Textured PEI)

## Files

- [`mast_mount.3mf`](mast_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`mast_mount.step`](mast_mount.step) — STEP CAD exchange model
- [`mast_mount.sc`](mast_mount.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
