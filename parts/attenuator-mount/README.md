# 3/4" PVC Boom External Attenuator Mount

A 1-piece, **100% 3D-printed, tool-free, support-free** parametric boom cradle for mounting an external **active offset attenuator** or **passive BNC step attenuator** inline along a **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) Yagi boom — right beside `RadioMount` for quick one-handed attenuation adjustments when closing in on a strong transmitter.

![3/4" PVC Boom External Attenuator Mount 4-view preview](preview.png)

## Features

- **Compliant PETG J-Wishbone Spring Clamp (`~0.8%` Peak Strain):**
  - **Left Rigid Datum L-Rail:** Holds the attenuator square along the PVC boom axis with a low-profile `2.5 mm` upper retaining lip that leaves the top switch/knob surface wide open.
  - **Right J-Wishbone Spring Jaw:** Printed in continuous `XY` perimeter loops (`2.0 mm` leaf thickness) around a generous `4.4 mm` flexing channel, with a `45°` beveled snap-in lead-in ramp and a **`+5.5 mm` outward thumb-release tab** for instant one-handed insertion and removal.
  - **Positive Retention in Vertical Polarization:** Overhanging lips on both sides lock the attenuator securely even when rolling the antenna `90°` onto its side or hiking through brush.
- **Front Slotted BNC End-Stop + Open Rear Pass-Through:**
  - The **`3.2 mm` front end-wall** features a **`20.0 mm` wide U-shaped BNC connector cutout** (`bnc_cutout_w`, parametric `14–28 mm`) so inline BNC jacks, hex nuts, SMA-to-BNC adapters, and RG-8X coax boots pass cleanly through while the left/right shoulders prevent forward sliding.
  - A **`2.0 mm` isolation gap** separates the front end-wall from the right wishbone jaw so the spring flexes freely along its entire length.
  - The **rear end is completely open**, letting both compact offset attenuators (e.g., **Arrow 4 MHz Offset Attenuator**, `~38 × 20 × 68 mm`) and long multi-stage BNC step attenuators (`110–145 mm`) sit cleanly in the cradle without rear interference.
- **Dual Boom Zip-Tie Channels + Central `1/2"` Velcro Security Strap Tunnel:**
  - `215°` snap-on **3/4" Schedule 40 PVC** C-clip (`3.80 mm` wall, `45°` flared entry lips) with dual `45°`-flanked outer grooves and `45°`-roofed pass-through tunnels (`Z = 12` & `48 mm`) for two `4.8 mm` zip ties.
  - A centered **`14.0 × 3.2 mm` `45°`-roofed pass-through strap tunnel** directly underneath the cradle deck lets you optionally cinch a reusable `1/2"` hook-and-loop strap (or zip tie) around extra-heavy CNC aluminum step attenuators or oversized homebrew boxes without interfering with the wishbone spring.
- **Lightweight Open-Deck Drain Windows:**
  - Twin `45°` diamond deck cutouts trim printed mass (`~35–40 g` at `25%` PETG), drain rainwater, and let you read underside markings.

## Field Placement & Attenuator Fit Guide

- **Default fit (prints ready out of the box):** Sized at `box_w = 38.5 mm`, `box_h = 22.0 mm`, `bnc_cutout_w = 20.0 mm` — snaps directly onto `38 mm` (`1.5"`) wide enclosures such as the **Arrow 4 MHz Offset Attenuator (OFHA)** and compact `38–41 mm` inline step/offset attenuators.
- **Adapting to other enclosures in [`attenuator_mount.sc`](attenuator_mount.sc):**
  - **8-switch CNC aluminum `0–90 dB` BNC step attenuator:** Set `box_w = 40.5 mm`, `box_h = 27.5 mm` (open rear accommodates the full `130–145 mm` length!).
  - **Hammond `1590A` / `1590G` / `1590B` homebrew offset attenuator:** Measure your enclosure width (`box_w`) and depth (`box_h`), update those two parameters in SolidCraft, and re-export.
- **Recommended boom placement:** Snap `AttenuatorMount` onto the **rear handle PVC pipe** right ahead of `RadioMount` (or rotated `45°–90°` toward your thumb) and connect it between the RG-8X feedline and the UV-K1's BNC adapter using a short BNC-Male-to-Male patch jumper (or a direct BNC barrel coupler).

## Overall Dimensions

- **Overall Envelope:** `50.0 × 69.0 × 60.0 mm` (`1.97" × 2.72" × 2.36"`)
- **Default Cradle Cavity:** `38.5 mm` wide × `22.0 mm` high × `60.0 mm` long (open rear; `20.0 mm` front BNC U-cutout)
- **Solid Volume:** `55.5 cm³` (`~35–40 g` printed in PETG at `25%` gyroid infill)

## Driving Parameters ([`attenuator_mount.sc`](attenuator_mount.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC boom outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial snap-fit clearance inside the boom C-clip |
| `clip_wall` | `3.80 mm` | `3.0 – 5.0 mm` | PVC boom C-clip radial wall thickness |
| `cradle_len` | `60.0 mm` | `48 – 95 mm` | Axial attenuator cradle length along boom |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Boom zip-tie groove & tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Outer boom zip-tie groove depth |
| `box_w` | `38.5 mm` | `28 – 70 mm` | Attenuator enclosure width inside jaws |
| `box_h` | `22.0 mm` | `14 – 38 mm` | Attenuator enclosure thickness under retaining lips |
| `bnc_cutout_w` | `20.0 mm` | `14 – 28 mm` | Front end-stop U-cutout width for BNC jack & coax boot |
| `spring_t` | `2.0 mm` | `1.6 – 2.6 mm` | Right J-wishbone compliant PETG spring leaf thickness |
| `deck_t` | `4.0 mm` | `3.2 – 5.5 mm` | Horizontal cradle deck thickness |

## Print Settings (Pre-Baked in [`attenuator_mount.3mf`](attenuator_mount.3mf))

[`attenuator_mount.3mf`](attenuator_mount.3mf) is pre-oriented standing flat on its front BNC end-wall face at `Z = 0` (boom axis vertical, giving continuous `XY` perimeter loops around both the 3/4" PVC C-clip and the flexing J-wishbone spring clamp!) and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — the front BNC end-wall sits flat on the build plate, and every zip-tie groove, peaked tunnel roof, security-strap slot, and diamond deck window is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (do **not** use brittle PLA or stiff PETG-CF so the wishbone spring clamp and PVC C-clip stay elastic and durable).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `25%` gyroid
- **Brim:** `no_brim` (wide flat `Z = 0` front-face footprint sits rock-solid on Textured PEI)

## Files

- [`attenuator_mount.3mf`](attenuator_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`attenuator_mount.step`](attenuator_mount.step) — STEP CAD exchange model
- [`attenuator_mount.sc`](attenuator_mount.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
