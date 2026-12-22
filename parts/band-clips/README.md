# Dual-Band VHF Fold-Back Keeper Clips & Boom Caddy (`BandClip` + `ClipCaddy`)

A **100% 3D-printed, support-free, zero-metal** dual-band conversion kit that lets you rapidly convert your **`121.5 MHz`** tape-measure Yagi to higher VHF comms frequencies (**`~144–151 MHz`**, e.g. 2 m amateur or VHF FM simplex/repeaters) in the field by folding all 6 steel tape-measure tips back `180°` to pre-marked lines and clamping them flat with **6 ultralight `BandClip`s** — then stowing all 6 clips neatly on the **3/4" Schedule 40 PVC** boom in **`ClipCaddy`** when switching back to `121.5 MHz` direction finding.

![Dual-Band Fold-Back Keeper Clips and Boom Caddy 4-View Preview](preview.png)

## Included Parts (2 Designs — Complete Plate Has 6× `BandClip` + 1× `ClipCaddy`)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `BandClip` | `band_clip.3mf` | `33.7 × 9.4 × 16.0 mm` | 6 | **Ultralight (`~2.9 g` each) 3-point interleaved compliant spring clamp** for folded 1" (`25.4 mm`) steel tape measure blades. Uses two smooth lower ridges (`±7.0 mm`) interleaved with a central upper pressure pad dipping `0.55 mm` below the ridge crests while keeping a **safe `0.45 mm` non-fusing print gap** — clamping a `0.30 mm` folded double steel tape blade flat with **`~2.0 lbf` (`0.93%` PETG strain)**, zero scratching, and zero metal screws. Features a `2.4 mm` rounded inner crease pocket and a `40°` flared entry funnel / thumb-lift ear. |
| `ClipCaddy` | `clip_caddy.3mf` | `59.6 × 33.3 × 56.0 mm` | 1 | **Low-profile snap-on 3/4" Schedule 40 PVC boom stowage rack** matching `RadioMount` and `CompassMount` (`215°` C-clip with `45°` flared entry lips, dual `45°`-flanked outer zip-tie grooves & `45°`-roofed pass-through tunnels). Twin `0.85 mm` chamfered side stowage wings with V-notched bay dividers hold **3 `BandClip`s per side (`6` total)** at `~3.3 lbf` retention while running on `121.5 MHz`. |

Also included:
- [`band_clips_all.3mf`](band_clips_all.3mf) — Complete **100% support-free** Bambu Studio X2D PETG plate with **1× `ClipCaddy` (`30%` gyroid) + 6× `BandClip` (`100%` `zig-zag`)** pre-arranged at `Z = 0` (`~35 g` total filament!)
- [`band_clips.step`](band_clips.step) — STEP CAD exchange file
- [`band_clips.sc`](band_clips.sc) — Parametric SolidCraft source design (`0 DOF` on all sketches, `0` warnings/errors)

## Dual-Band Conversion & NanoVNA Bench Tuning Guide (`121.5 → 144–151 MHz`)

### Why No Boom Changes Are Required
The antenna's fixed **`19.5"` (`495.3 mm`)** element spacing equals **`0.20 λ` at `121.5 MHz`** and **`0.24–0.25 λ` at `144–151 MHz`** — right inside the optimal spacing window for a 3-element Yagi on **both** bands.

### Starting Fold-Back Lengths (Before VNA Fine-Tuning)

Because a `180°` folded-back steel tip creates a slight capacitive/parallel-stub loading effect, the optimal physical fold-back mark typically sits **`~0.25"–0.5"` shorter** than a straight cut blade. Use the scaled targets below as your starting points for a **5-minute NanoVNA bench check** while keeping your existing **`5.0"` hairpin match**:

| Element | `121.5 MHz` Full Cut Length | `146.0 MHz` (2 m) Starting Effective Length | Approx. Fold-Back **Per Tip** (`146 MHz`) | `148.5–150.5 MHz` Starting Effective Length | Approx. Fold-Back **Per Tip** (`149 MHz`) |
|---|---|---|---|---|---|
| **Reflector** | `45.75"` | `~38.1"` | `~3.8"` per tip | `~37.3"` | `~4.2"` per tip |
| **Driven** *(each half, `0.5"` gap)* | `21.50"` / side (`43.5"` total) | `~17.8"` / side (`36.1"` total) | `~3.7"` per tip | `~17.4"` / side (`35.3"` total) | `~4.1"` per tip |
| **Director** | `40.25"` | `~33.5"` | `~3.4"` per tip | `~32.8"` | `~3.7"` per tip |

### 5-Minute NanoVNA Bench Verification Procedure

1. Connect a **NanoVNA** (calibrated `115–160 MHz` at the feedline BNC-Male connector) with the Yagi pointed outdoors or into open space away from metal objects.
2. Verify your baseline `121.5 MHz` SWR dip first (`< 1.5:1`).
3. Fold all 6 tape-measure tips flat back `180°` along the starting fold-back measurements above and slide one **`BandClip`** onto each folded tip (about `1"–1.5"` back from the crease, sliding smoothly from the open side with the flared `40°` entry ear facing outward).
4. Check SWR at your target VHF comms frequency (`146.0 MHz` or `148–151 MHz`):
   - **Resonant dip too low in frequency:** Increase fold-back on the **driven element halves** in `0.25"` increments until SWR drops below **`1.8:1`** (typically `< 1.5:1`).
   - **Resonant dip too high in frequency:** Decrease fold-back on the driven halves in `0.25"` increments.
   - Keep reflector and director fold-back lengths proportional (`~+5%` longer reflector, `~-7%` shorter director) to preserve front-to-back ratio and forward gain.
5. Once verified on the VNA, draw a crisp **permanent paint-pen or Sharpie witness line** across the concave face of all 6 blades at each fold crease so you can repeatably convert bands in `< 30 seconds` in the field.

### Field Comms Tips (Vertical Polarization & Power Handling)

- **Rotate `90°` for VHF FM voice:** Most VHF FM simplex and repeater stations use **vertical polarization**, whereas `121.5 MHz` ELT DF sweeps typically start horizontally polarized. Simply rotate the boom `90°` in your hand (or use `MastMount` on a mast/tripod in vertical polarization) and swap the quarter-turn **BNC-Male** feedline from your DF receiver to your VHF HT.
- **Transmit power:** With the standard `18–20 AWG` `5.0"` hairpin match and RG-8X feedline, the antenna easily handles standard **`5–10 W` handheld transceiver** FM transmit duty cycles (avoid high-power mobile/base amplifiers unless you upgrade feedpoint wire gauge and strain relief).

## Driving Parameters ([`band_clips.sc`](band_clips.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial clearance inside `ClipCaddy`'s C-clip bore |
| `clip_wall` | `3.8 mm` | `3.0 – 5.0 mm` | `ClipCaddy` C-clip radial wall thickness |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed boom zip-tie groove & tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Outer boom zip-tie groove depth |
| `blade_w` | `25.4 mm` | `12.7 – 32.0 mm` | Steel tape measure blade width (`1"` = `25.4 mm`) |
| `clip_len` | `16.0 mm` | `12.0 – 24.0 mm` | Individual `BandClip` axial width along tape blade |
| `clip_leaf_t` | `1.65 mm` | `1.4 – 2.2 mm` | `BandClip` compliant upper spring leaf thickness |
| `clip_gap` | `0.45 mm` | `0.35 – 0.65 mm` | Minimum non-fusing print gap under central pressure pad |
| `wing_t` | `0.85 mm` | `0.70 – 1.20 mm` | `ClipCaddy` stowage wing thickness |
| `caddy_len` | `56.0 mm` | `46 – 76 mm` | `ClipCaddy` length along boom (`3` clips/side = `6` total) |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Orientation:** All `.3mf` files are pre-oriented flat at `Z = 0` so continuous `XY` print perimeters wrap around both `BandClip`'s living-hinge spring leaf and `ClipCaddy`'s PVC C-clip arms.
- **Supports:** **None** (`enable_support: 0`) — 100% support-free.
- **Material:** Plain **PETG** or **ASA** (avoid brittle PLA or stiff PETG-CF so the 3-point spring clamps stay elastic and non-conductive/RF-neutral on the tape tips!). High-visibility **orange, yellow, or lime PETG** makes the clips easy to spot if dropped in grass.
- **Settings:** `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, **`100%` `zig-zag`** infill on `BandClip` (`30%` gyroid on `ClipCaddy`), `no_brim`.
