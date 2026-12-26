# Dual-Band VHF Fold-Back Keeper Sleeves (`BandClip`)

A **100% 3D-printed, support-free, zero-metal** dual-band conversion kit that lets you rapidly convert your **`121.5 MHz`** tape-measure Yagi to higher VHF comms frequencies (**`~144–151 MHz`**, e.g. 2 m amateur or VHF FM simplex/repeaters) in `< 30 seconds` in the field.

All 6 closed-loop **`BandClip`** sleeves live **captive right on the 6 steel tape-measure blades** — simply slid inboard against the hubs when running on `121.5 MHz` (no separate boom caddy needed, zero loose parts to drop in grass), then slid outward over the `180°` folded-back tape tips to self-lock the shortened elements for VHF comms.

![Dual-Band Fold-Back Keeper Sleeve 4-View Preview](preview.png)

## Included Files

| File | Contents | Print Size (X × Y × Z) | Notes |
|---|---|---|---|
| [`band_clip.3mf`](band_clip.3mf) | `1×` **`BandClip`** | `32.2 × 8.4 × 24.0 mm` | Single-sleeve quick test print (`~5.4 g` PETG, support-free) |
| [`band_clips_all.3mf`](band_clips_all.3mf) | `6×` **`BandClip`** *(complete 3-element set)* | `2 × 3` wide-spaced plate | Pre-baked for **`Print sequence: By object`** (`~33 g` total PETG, zero inter-part stringing, support-free) |
| [`band_clips.step`](band_clips.step) | STEP CAD export | — | Single-body neutral CAD exchange file |
| [`band_clips.sc`](band_clips.sc) | SolidCraft parametric source | — | `0 DOF` on all 4 sketches, `0` warnings/errors |

### Key Design Features
- **Closed-loop `360°` continuous-perimeter ring:** Folding a curved 1" steel tape measure blade `180°` back on itself puts the concave-up bottom blade against an upside-down concave-down top blade, creating a strong outward `()` spring force plus longitudinal bend torque. Printing `BandClip` upright at `Z = 0` wraps continuous `XY` extruded PETG fibers all the way around both blade edges — turning that outward spring force into **self-locking clamping friction** that can never pry open or pop off sideways.
- **Smooth contoured hourglass bore (`27.0 mm` wide):** `3.2 mm` rounded edge pockets prevent sharp steel blade edges from digging into the plastic, while smoothly filleted `2.0 mm` center pinch pads across a `24.0 mm` axial length flatten the opposing blade curves without tilting.
- **Symmetric steep `60°` entry funnels (`1.2 mm × 2.1 mm`):** Opens both top and bottom mouths to `4.4 mm` at center (`5.6 mm` at edges) for effortless reversible loading while keeping the per-layer overhang down to `27%` at standard `0.20 mm` layers.
- **Zero-overhang vertical tactile grip flutes:** Three full-height vertical flutes on both flat outer faces provide finger traction with wet or gloved hands while eliminating mid-height overhangs and seam artifacts.

## How to Use `BandClip` (Captive Zero-Kink Method)

1. **Install captive on all 6 blades:** Slip one `BandClip` sleeve over the straight end of each tape-measure blade and slide it all the way inboard against the hub. On `121.5 MHz`, the sleeves stay put cleanly against the hubs with zero blade droop and zero RF detuning.
2. **Convert to VHF comms (`< 30 seconds`):** Fold each steel tip smoothly back `180°` to your Sharpie/paint-pen witness mark (gentle elastic loop — never crease/kink the steel), pinch the folded-back free tip flat against the main blade with one thumb, and slide `BandClip` outward `~1.5"` over both stacked layers. Release — the opposing blade curves expand inside the closed loop and lock it rock-solid.
3. **Convert back to `121.5 MHz`:** Slide all 6 sleeves back inboard against the hubs and let the blades spring straight again.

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
2. Verify your baseline `121.5 MHz` SWR dip first (`< 1.5:1`) with all 6 `BandClip` sleeves parked inboard against the hubs.
3. Fold all 6 tape-measure tips back `180°` to the starting fold-back lengths above and slide each **`BandClip`** sleeve outward over the folded tip (`~1"–1.5"` back from the outer loop).
4. Check SWR at your target VHF comms frequency (`146.0 MHz` or `148–151 MHz`):
   - **Resonant dip too low in frequency:** Increase fold-back on the **driven element halves** in `0.25"` increments until SWR drops below **`1.8:1`** (typically `< 1.5:1`).
   - **Resonant dip too high in frequency:** Decrease fold-back on the driven halves in `0.25"` increments.
   - Keep reflector and director fold-back lengths proportional (`~+5%` longer reflector, `~-7%` shorter director) to preserve front-to-back ratio and forward gain.
5. Once verified on the VNA, draw a crisp **permanent paint-pen or Sharpie witness line** across the concave face of all 6 blades at each fold crease so you can repeatably convert bands in `< 30 seconds` in the field.

### Field Comms Tips (Vertical Polarization & Power Handling)

- **Rotate `90°` for VHF FM voice:** Most VHF FM simplex and repeater stations use **vertical polarization**, whereas `121.5 MHz` ELT DF sweeps typically start horizontally polarized. Simply rotate the boom `90°` in your hand (or use a mast/tripod mount in vertical polarization) and swap the quarter-turn **BNC-Male** feedline from your DF receiver to your VHF HT.
- **Transmit power:** With the standard `14–16 AWG` `5.0"` hairpin match and RG-8X feedline, the antenna easily handles standard **`5–10 W` handheld transceiver** FM transmit duty cycles (and up to `~25–50 W` FM short duty; avoid high-power continuous-duty base amplifiers without upgrading the feedpoint wire gauge and strain relief).

## Driving Parameters ([`band_clips.sc`](band_clips.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `blade_w` | `25.4 mm` | `12.7 – 32.0 mm` | Steel tape measure blade width (`1"` = `25.4 mm`) |
| `bore_clear_w` | `1.6 mm` | `1.0 – 3.0 mm` | Total side-to-side clearance inside `BandClip` bore (`27.0 mm` bore) |
| `bore_edge_h` | `3.2 mm` | `2.4 – 4.5 mm` | `BandClip` bore height at rounded left/right blade edges |
| `bore_pinch` | `2.0 mm` | `1.4 – 2.8 mm` | `BandClip` center pinch gap flattening folded opposing blade curves |
| `sleeve_wall` | `2.6 mm` | `2.0 – 3.5 mm` | `BandClip` closed-loop wall thickness |
| `sleeve_len` | `24.0 mm` | `18 – 34 mm` | `BandClip` axial length along tape blade |
| `mouth_chamfer` | `1.2 mm` | `0.6 – 1.5 mm` | Steep `60°` (`1.2 × 2.1 mm`) internal entry funnel radial width on both mouths |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Orientation:** Prints upright flat on `Z = 0` so continuous `360°` `XY` extruded perimeters wrap around the closed tension loop (putting the tape's outward spring force purely along continuous fibers, never across layer lines).
- **Supports:** **None** (`enable_support: 0`) — 100% support-free.
- **Material:** Plain **PETG** or **ASA** (non-conductive/RF-neutral on the tape tips; avoid carbon-fiber filament on the sleeves!).
- **Settings:** `0.20 mm` layer height, **`6` wall loops**, `5` top/bottom shells, **`25%` gyroid** infill (keeps the `2.6 mm` walls 100% solid continuous XY perimeters without high-pressure `100%` zig-zag nozzle buildup), **`outer_only` brim** (anchors the bottom rim cleanly while keeping the inside bore clear), and **`Print sequence: By object`** on [`band_clips_all.3mf`](band_clips_all.3mf) (6× wide-spaced sleeves with zero inter-part travels).
