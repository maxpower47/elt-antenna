# Dual-Band VHF Fold-Back Keeper Sleeves & Boom Caddy (`BandClip` + `ClipCaddy`)

A **100% 3D-printed, support-free, zero-metal** dual-band conversion kit that lets you rapidly convert your **`121.5 MHz`** tape-measure Yagi to higher VHF comms frequencies (**`~144–151 MHz`**, e.g. 2 m amateur or VHF FM simplex/repeaters) in the field by folding all 6 steel tape-measure tips back `180°` to pre-marked lines and locking them inside **6 closed-loop sliding `BandClip` sleeves** — then either parking the sleeves captive near each hub or stacking all 6 neatly on the **3/4" Schedule 40 PVC** boom in **`ClipCaddy`** when switching back to `121.5 MHz` direction finding.

![Dual-Band Fold-Back Keeper Sleeves and Boom Caddy 4-View Preview](preview.png)

## Included Parts (2 Designs — Complete Plate Has 6× `BandClip` + 1× `ClipCaddy`)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `BandClip` | `band_clip.3mf` | `32.2 × 8.4 × 24.0 mm` | 6 | **Closed-loop `360°` contoured sliding sleeve (`~5.4 g` each)** engineered specifically for the opposing transverse curves (`()` lens spring) and `180°` fold torque of a folded 1" (`25.4 mm`) steel tape measure blade. Its continuous-perimeter closed ring (`2.6 mm` walls, `24.0 mm` axial length) turns the blades' outward spring force into self-locking clamping friction — impossible to pry open or pop off sideways. Features a smooth hourglass bore (`27.0 mm` wide, `3.2 mm` rounded edge pockets, `2.0 mm` center pinch pads), symmetric **steep `60°` (`1.2 mm × 2.1 mm`) internal funnel chamfers** on both mouths (widening entry to `4.4 mm` center / `5.6 mm` edges with low `27%` per-layer overhang), and full-height zero-overhang vertical tactile grip flutes on both flat faces. |
| `ClipCaddy` | `clip_caddy.3mf` | `49.1 × 30.1 × 82.0 mm` | 1 | **Compact snap-on 3/4" Schedule 40 PVC twin-fin stowage rack** (`54.4 × 35.0 × 82.0 mm` fully loaded with all 6 sleeves). Combines a `238°` flexing PVC C-clip (`45°` flared entry lips, dual recessed `45°`-flanked `5.5 mm` zip-tie grooves) with twin free-standing vertical contoured stowage fins anchored exclusively to the rigid upper spine at `Z = 0..6 mm` (leaving the lower C-clip jaws 100% free to flex). Each fin mirrors `BandClip`'s hourglass bore (`2.7 mm` edge lobes, `2.12 mm` center pinch preload = `0.06 mm/side` gentle elastic grip, `0.75 mm` top lead-in chamfer) to hold **3 sleeves per side (`6` total)** rattle-free even upside down. |

Also included:
- [`band_clips_all.3mf`](band_clips_all.3mf) — Complete **100% support-free** Bambu Studio X2D PETG plate with **1× `ClipCaddy` (`30%` gyroid, `4` walls) + 6× `BandClip` (`6` walls, `25%` gyroid, `outer_only` brim)** pre-arranged at `Z = 0` (`~68 g` total filament)
- [`band_clips.step`](band_clips.step) — STEP CAD exchange file
- [`band_clips.sc`](band_clips.sc) — Parametric SolidCraft source design (`0 DOF` on all 10 sketches, `0` warnings/errors)

## How to Use `BandClip` (Zero-Kink Sliding Method)

Because `BandClip` is a closed `360°` sleeve, you never have to force it over the fat `180°` outer bend or risk kinking the steel tape:
1. **Slide onto the straight blade first:** Slip one `BandClip` over the straight unfolded tip of each blade and push it `~4"` down past your fold mark. *(Optional captive carry: you can leave all 6 sleeves parked permanently near the hubs on `121.5 MHz` so there are zero loose parts to drop in tall grass!)*
2. **Fold the tip back `180°`:** Bend the steel tip smoothly back `180°` to your Sharpie/paint-pen mark (keeping a gentle elastic loop — no sharp crease).
3. **Slide & self-lock:** Pinch the folded-back free tip flat against the main blade with one thumb and push `BandClip` `~1.5"` outward over both stacked blades. Its `45°` internal funnel scoops the second blade cleanly into the `2.0 mm` center pinch zone; when you let go, the opposing blade curves expand inside the closed loop and lock it rock-solid.
4. **Stow for `121.5 MHz`:** Slide the sleeves back toward the hubs (captive mode), or pull them off the tips and slide 3 onto each contoured fin of **`ClipCaddy`** on the boom.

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
3. Fold all 6 tape-measure tips back `180°` to the starting fold-back lengths above and slide one **`BandClip`** sleeve over each folded tip (`~1"–1.5"` back from the outer loop).
4. Check SWR at your target VHF comms frequency (`146.0 MHz` or `148–151 MHz`):
   - **Resonant dip too low in frequency:** Increase fold-back on the **driven element halves** in `0.25"` increments until SWR drops below **`1.8:1`** (typically `< 1.5:1`).
   - **Resonant dip too high in frequency:** Decrease fold-back on the driven halves in `0.25"` increments.
   - Keep reflector and director fold-back lengths proportional (`~+5%` longer reflector, `~-7%` shorter director) to preserve front-to-back ratio and forward gain.
5. Once verified on the VNA, draw a crisp **permanent paint-pen or Sharpie witness line** across the concave face of all 6 blades at each fold crease so you can repeatably convert bands in `< 30 seconds` in the field.

### Field Comms Tips (Vertical Polarization & Power Handling)

- **Rotate `90°` for VHF FM voice:** Most VHF FM simplex and repeater stations use **vertical polarization**, whereas `121.5 MHz` ELT DF sweeps typically start horizontally polarized. Simply rotate the boom `90°` in your hand (or use `MastMount` on a mast/tripod in vertical polarization) and swap the quarter-turn **BNC-Male** feedline from your DF receiver to your VHF HT.
- **Transmit power:** With the standard `14–16 AWG` `5.0"` hairpin match and RG-8X feedline, the antenna easily handles standard **`5–10 W` handheld transceiver** FM transmit duty cycles (and up to `~25–50 W` FM short duty; avoid high-power continuous-duty base amplifiers without upgrading the feedpoint wire gauge and strain relief).

## Driving Parameters ([`band_clips.sc`](band_clips.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial clearance inside `ClipCaddy`'s C-clip bore |
| `clip_wall` | `3.6 mm` | `3.0 – 5.0 mm` | `ClipCaddy` C-clip radial wall thickness |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed outer boom zip-tie groove width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Recessed outer boom zip-tie groove depth |
| `blade_w` | `25.4 mm` | `12.7 – 32.0 mm` | Steel tape measure blade width (`1"` = `25.4 mm`) |
| `bore_clear_w` | `1.6 mm` | `1.0 – 3.0 mm` | Total side-to-side clearance inside `BandClip` bore (`27.0 mm` bore) |
| `bore_edge_h` | `3.2 mm` | `2.4 – 4.5 mm` | `BandClip` bore height at rounded left/right blade edges |
| `bore_pinch` | `2.0 mm` | `1.4 – 2.8 mm` | `BandClip` center pinch gap flattening folded opposing blade curves |
| `sleeve_wall` | `2.6 mm` | `2.0 – 3.5 mm` | `BandClip` closed-loop wall thickness |
| `sleeve_len` | `24.0 mm` | `18 – 34 mm` | `BandClip` axial length along tape blade |
| `mouth_chamfer` | `1.2 mm` | `0.6 – 1.5 mm` | Steep `60°` (`1.2 × 2.1 mm`) internal entry funnel radial width on both mouths |
| `caddy_base_h` | `6.0 mm` | `4.5 – 9.0 mm` | `ClipCaddy` bottom base flange height |
| `caddy_fit_interf` | `0.12 mm` | `0.0 – 0.25 mm` | `ClipCaddy` stowage fin elastic retention preload at center pinch pads |
| `sleeves_per_side` | `3` | `1 – 4` *(integer)* | Number of sleeves stacked per side (`2 × sleeves_per_side` total) |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Orientation:** Both parts print upright flat on `Z = 0` so continuous `360°` `XY` extruded perimeters wrap around `BandClip`'s closed tension loop (putting the tape's outward spring force purely along continuous fibers, never across layer lines) and around `ClipCaddy`'s flexing PVC C-clip arms.
- **Supports:** **None** (`enable_support: 0`) — 100% support-free (steep `60°` internal mouth funnels, zero-overhang full-height vertical grip flutes, `45°` zip-tie grooves, and flat-on-bed base arms).
- **Material:** Plain **PETG** or **ASA** (non-conductive/RF-neutral on the tape tips; avoid carbon-fiber filament on the sleeves!). High-visibility **orange, yellow, or lime PETG** makes the sleeves easy to spot in grass.
- **Settings:** `0.20 mm` layer height, `5` top/bottom shells; **`BandClip`:** **`6` wall loops + `25%` gyroid** (keeps walls 100% solid continuous XY perimeters without `100%` zig-zag nozzle buildup) + **`outer_only` brim** (anchors the chamfered bottom rim while keeping the inside bore clear); **`ClipCaddy`:** `4` wall loops, `30%` gyroid, `no_brim`. *(When batch-printing multiple `BandClip` sleeves alone, `Print sequence: By object` eliminates inter-part travels completely.)*
