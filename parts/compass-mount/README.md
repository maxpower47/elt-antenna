# 3/4" PVC Boom Baseplate Compass Mount (DF Bearing Dock)

A 1-piece, **100% plastic (zero metal), support-free** elevated baseplate compass dock for shooting ELT direction-finding bearings directly along the axis of a **3/4" Schedule 40 PVC** Yagi boom.

![Baseplate Compass Mount 4-view preview](preview.png)

## Features

- **Universal `54–62 mm` Baseplate Fit with `0.0°` Boom Alignment:**
  - Fits all popular orienteering / field baseplate compasses — **Silva Starter / Polaris (`54 mm`)**, **Suunto A-10 (`56 mm`)**, **Suunto A-30 (`57 mm`)**, **Silva Ranger (`60 mm`)**, and **Suunto M-3 (`61 mm`)** — without reprinting.
  - **Left Rigid Datum Straightedge L-Rail:** Full-length precision straightedge dead-parallel to the PVC boom axis with a `4.5 mm` upper retaining overhang (`4.2 mm` acrylic baseplate slot).
  - **Right Wishbone Compliant Spring Clamp:** A `~38 mm` tapered constant-stress cantilever PETG leaf spring printed in continuous `XY` perimeter loops (`~1.3%` peak strain) presses any `54–62 mm` compass firmly against the datum straightedge with a `45°` beveled snap-in lip and a **`+5.5 mm` outward thumb-release tab** for instant one-handed insertion or removal.
  - **100% Captured in Vertical Polarization:** Overhanging retaining lips on both sides hold the compass securely even when rotating the Yagi `90°` onto its side (vertical polarization) or hiking through brush.
- **Folded-Boom Clear `46 mm` Pipe Foot + Full `84 mm` Cantilevered Deck:**
  - The compact **`46.0 mm` (`1.81"`) PVC C-clip foot** drops cleanly into the **`52.5 mm` (`2.07"`)** clear exposed PVC zone right ahead of `ReflectorHub` with **`6.5 mm` (`1/4"`) clearance** from the folded `DirectorHub` nose tip — even with a compass still clipped in (the front end-stop keeps the compass nose flush at the mount's front face).
  - Above the foot, a **`45°` swept rear cantilever** extends the cradle deck, left datum L-rail, and right clamping bar rearward to a full **`84.0 mm` (`3.31"`)** — supporting **both** the front magnifying tongue and the heavy rotating bezel directly underneath while hovering **`+24 mm` clear above `ReflectorHub`'s top coax arch** and stowed blade tips.
  - **Unobstructed Bezel & Sighting Arrow:** Low-profile `7.6 mm` side rails leave the entire rotating compass bezel exposed above the rails, while the **front end-stop with `24 mm` center sighting notch** keeps the Direction-of-Travel arrow visible.
  - **Flush Open Rear End:** Accommodates any compass length (`85 mm` Silva Starter through `125 mm` Suunto M-3) cleanly.
- **Elevated `46 mm` Open-Truss Standoff Pylon:**
  - Raises the compass baseplate `46 mm` above the PVC pipe (`~73 mm` / `2.9"` from boom centerline to the magnetic needle) to clear `ReflectorHub`'s coax arch and stowed blade tips while keeping the silhouette sleek and snag-free.
  - Open axial triangular truss cutout trims weight (`~55 g` printed @ `25%` PETG) and doubles as a pass-through for girth-hitching the compass lanyard.
- **Tool-Free 3/4" PVC C-Clip + `360°` Zip-Tie Tunnels:**
  - Snaps onto **3/4" Schedule 40 PVC** (`26.67 mm` OD) with `215°` wrap and `45°` flared entry lips.
  - Two recessed `45°`-flanked zip-tie grooves flow seamlessly into `45°`-roofed pass-through tunnels under the pylon so two `4.8 mm` zip ties lock the mount rock-solid with zero rotation around the boom.

## Magnetic Deviation & Field Placement Guide

> [!IMPORTANT]
> **Always run a quick 4-cardinal-point magnetic deviation check before trusting on-boom bearings for triangulation!**
>
> Even though `CompassMount` itself is 100% non-magnetic PETG, **steel tape-measure antenna elements** are ferromagnetic and the **Quansheng UV-K1's speaker** contains a permanent magnet. Because dipole fields fall off rapidly with distance ($1/r^3$):
>
> 1. **Best mounting location:** Mount `CompassMount` on the **exposed rear PVC boom** (either midway between `ReflectorHub` and `RearHub`, or behind `ReflectorHub` spaced **at least `6"–8"` away** from both the steel reflector blade and the UV-K1 speaker).
> 2. **10-second verification:** Sight a distant landmark at roughly **N, E, S, and W** with the compass *in* the dock, then pop the compass out (press the right thumb tab) and take the same bearings at arm's length away from the antenna.
> 3. If the error is `≤ 2°`, you can shoot bearings directly off the boom axis. If the radio or reflector blade pulls the needle at your chosen spot, either slide `RadioMount` further back/forward, increase `standoff_h` in `compass_mount.sc`, or simply use the thumb-release tab to pop the compass out in 1 second to shoot your bearing.

## Overall Dimensions

- **Overall Envelope:** `66.4 × 76.7 × 84.0 mm` (`2.61" × 3.02" × 3.31"` — `46.0 mm` PVC foot + `38.0 mm` swept rear overhang)
- **Standoff Height:** `46.0 mm` above PVC pipe OD (`63.3 mm` boom centerline to deck, `+24 mm` clear under deck above `ReflectorHub` coax arch)
- **Solid Volume:** `91.9 cm³` (`~55–60 g` printed in PETG at `25%` gyroid infill)

## Driving Parameters ([`compass_mount.sc`](compass_mount.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial clearance inside the C-clip bore |
| `clip_wall` | `3.80 mm` | `3.0 – 5.0 mm` | PVC C-clip radial wall thickness |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed zip-tie groove & tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Recessed zip-tie groove depth |
| `clip_len` | `46.0 mm` | `38 – 60 mm` | Compact PVC C-clip foot length (fits `52.5 mm` folded-clear zone) |
| `tray_len` | `84.0 mm` | `60 – 105 mm` | Full cantilevered compass cradle length (supports front tongue & bezel) |
| `standoff_h` | `46.0 mm` | `36 – 85 mm` | Vertical standoff from PVC top to compass deck |
| `compass_w_min` | `54.5 mm` | `48 – 60 mm` | Unloaded spring-jaw gap (grips `55–62 mm` baseplates) |
| `plate_slot_h` | `4.2 mm` | `3.2 – 6.0 mm` | Vertical slot clearance for acrylic baseplate thickness |
| `spring_t` | `1.9 mm` | `1.6 – 2.5 mm` | Right wishbone spring leaf thickness |
| `deck_t` | `4.2 mm` | `3.5 – 6.0 mm` | Horizontal compass cradle deck thickness |

## Print Settings (Pre-Baked in [`compass_mount.3mf`](compass_mount.3mf))

[`compass_mount.3mf`](compass_mount.3mf) is pre-oriented standing on its flat front face at `Z = 0` (PVC boom axis vertical, giving continuous `XY` filament loops around both the PVC C-clip and the wishbone spring clamp!) and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every zip-tie groove, tunnel roof, and side truss window is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (do **not** use brittle PLA or stiff PETG-CF so the wishbone spring clamp and PVC C-clip stay elastic and non-magnetic).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `25%` gyroid
- **Brim:** `no_brim` (wide flat front-face footprint sits rock-solid on Textured PEI)

## Files

- [`compass_mount.3mf`](compass_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`compass_mount.step`](compass_mount.step) — STEP CAD exchange model
- [`compass_mount.sc`](compass_mount.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
