# Quick-Release Additional Director Extension Kit (4-Element Upgrade)

A 6-part, **100% 3D-printed, tool-free** quick-release front boom coupling kit built directly from the [DirectorHub](../element-hubs/) and [FoldClip](../fold-clip/) geometry so you can convert the compact 3-element `121.5 MHz` tape-measure Yagi into a higher-gain **4-element Yagi** (or daisy-chain a 5th element!) in ~5 seconds — preserving 100% design commonality with `ReflectorHub`, `DirectorHub`, and `FoldClip`, requiring zero re-cutting of the existing PVC booms, and supporting **both** folding with the extension attached (`ExtensionFoldClip`) and compact `24"` side-stow carry (`ExtensionStowClip`).

![Quick-Release Director Extension Kit 4-view preview](preview.png)

## Included Parts (6 Bodies)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `QuickReleaseDirectorHub` | `quick_release_director_hub.3mf` | `76.0 × 49.5 × 99.5 mm` | 1 | **Drop-in replacement evolved directly from `DirectorHub`** (identical `55.5 mm` rear PVC socket stop & `10.0 mm` director CL seating — zero re-cutting of your existing Front Boom!). Retains every feature of `DirectorHub`: curved `Ø35.0 mm` cross-arm with arc-calibrated `24.02 mm` 1" tape channel, **5 curved transverse grip ribs**, **1 open-notched `6.2 mm` zip-tie groove per side**, **twin side-mounted blended & filleted top blade-tip stowage loops** (standardized `8.0 mm` height = `3.0 mm` gap), **4-finger flexible rear PVC collet with 8 internal axial grip ridges**, dual collet zip-tie grooves, and mouth/mid-collet breakaway print tie-bridges — while evolving the closed front nose into a thick-wall **`Ø24.0 × 38.0 mm` keyed quick-release socket** with bottom **`6.4 × 3.0 mm` alignment keyway**, `45°` conical rear drain taper, and transverse `Ø8.4 mm` (`45°` teardrop) cross-pin bore. |
| `ExtensionCoupler` | `extension_coupler.3mf` | `35.0 × 35.0 × 91.0 mm` | 1 | **Keyed male boom coupler** (100% support-free) matching the exact `DirectorHub`/`ReflectorHub` rear collet architecture (`Ø35.0 mm` barrel, `48.0 mm` PVC socket, `45°` self-supporting internal pipe stop, 4-finger flexible collet with **8 internal axial PVC grip ridges**, dual zip-tie grooves, and dual mouth/mid-collet breakaway print tie-bridges). Its `Ø23.4 × 37.0 mm` keyed male spigot with bottom alignment spline slides cleanly into `QuickReleaseDirectorHub` to index the 2nd director dead-coplanar (`0.0°` roll) every time. |
| `NoseEndCap` | `nose_end_cap.3mf` | `35.0 × 35.0 × 38.0 mm` | 1 | **Protective snap-in nose bumper for compact 3-element carry** (100% support-free). Matches `DirectorHub`'s beveled `Ø35.0 mm` front nose bumper, shields `QuickReleaseDirectorHub`'s keyed socket from mud and brush, and shares the **exact same `19.0 mm` pin offset** so **`QuickReleasePin` stays stowed right inside the nose cap** when running 3-element mode. |
| `QuickReleasePin` | `quick_release_pin.3mf` | `48.9 × 15.0 × 10.7 mm` | 1 | **Horizontal-grain split-barb snap-lock pin** (100% support-free, prints flat on `Z = 0` at `100%` `zig-zag` infill & `10` wall loops, matching `HingePin` & `PivotPin`). Features a `Ø8.0 mm` shear shaft, flanged pull head with a **`Ø4.0 mm` paracord tether hole**, and split conical bullet-nose barbs (`Ø9.4 mm` lock shoulder) that snap open behind the far side of the `Ø35.0 mm` barrel. |
| `ExtensionFoldClip` | `extension_fold_clip.3mf` | `35.6 × 102.9 × 24.0 mm` | 1 | **Dual-position `90°` rotating capture clip** (100% support-free, evolved from [FoldClip](../fold-clip/)). Shares the exact `Ø27.17 mm` rotating pivot ring & `45°`-roofed captive zip-tie channel, upgraded with **two side-sweeping capture pockets**: **Lower Position (`13.5 mm` gap, `1.8 mm` play)** folds the boom dead-flat in 3-element mode; **Upper Position (`45.5 mm` gap, `2.6 mm` play)** cleanly captures the `~3.5°`-tilted upper boom in 4-element mode **with the extension and UV-K1 radio still attached** (lifting the extension `~3–4 mm` clear off the radio). |
| `ExtensionStowClip` | `extension_stow_clip.3mf` | `35.4 × 58.8 × 28.0 mm` | 1 | **Compact parallel side-stow clip** (100% support-free, matching `FoldClip`'s styling & captive zip-tie channel). Locks onto the rear boom with a `4.8 mm` zip tie and holds the detached `20.4"` extension pipe snugly alongside the main boom (`9.0 mm` parallel gap, outward snap-in C-clip) so the entire 4-element kit stays inside the compact **`~24"`** folded length for backpack/MOLLE carry (print `1×` or `2×` spaced `~8"` apart). |

![Dual-Position ExtensionFoldClip and Parallel ExtensionStowClip 4-view preview](extension_clips_preview.png)

Also included:
- [`director_extension_all.3mf`](director_extension_all.3mf) — All 6 bodies arranged cleanly on a single Bambu Studio X2D PETG plate at `Z = 0` with per-object slicer overrides
- [`director_extension.step`](director_extension.step) / [`extension_clips.step`](extension_clips.step) — STEP CAD exchange files
- [`director_extension.sc`](director_extension.sc) / [`extension_clips.sc`](extension_clips.sc) — Parametric SolidCraft source designs (0 DOF on all sketches, 0 warnings/errors)

---

## 4-Element `121.5 MHz` Extension Cut List & RF Tuning Notes

Because `QuickReleaseDirectorHub` preserves `DirectorHub`'s exact `55.5 mm` PVC socket depth and `10.0 mm` director centerline offset, **you do not need to re-cut your existing 3-element Rear or Front PVC booms**. Simply move your existing `DirectorHub` onto the nose of the extension pipe and install `QuickReleaseDirectorHub` on your main Front Boom!

| Component | Recommended Spec | Notes |
|---|---|---|
| **Director 1 → Director 2 Spacing** | **`19.5"` (`495.3 mm`, `0.201 λ`)** | Matches the base `19.5"` spacing; adds **`+1.0 dB`** free-space forward gain (`8.2 → 9.2 dBi`) and narrows the H-plane `-3 dB` beamwidth by **`~13°`** while keeping the detached extension compact (`~20.4"` overall — shorter than the folded 24" base antenna!). *(Custom spacing formula: $\text{Extension PVC} = S - 50.0\text{ mm}$.)* |
| **Extension 3/4" Sch 40 PVC Pipe** | **`445.3 mm` (`17 1/2"` / `17.53"`)** | Seats `48.0 mm` into `ExtensionCoupler` + `55.5 mm` into the 2nd `DirectorHub` (`341.8 mm` / `13 7/16"` exposed PVC). |
| **2nd Director (D2) Tape Blade** | **`38.0"` (`965 mm`)** *(VNA-verified)* | Shortens D2 by `~5.6%` relative to D1 (`40.25"`), keeping full forward gain and strong F/B. Trim outer corners for safety and verify on a NanoVNA. |
| **2nd Director Hub** | `1×` standard [`DirectorHub`](../element-hubs/) | Reuse your existing `DirectorHub` at the front nose of the extension boom! *(Or print a second `QuickReleaseDirectorHub` if you want to daisy-chain a 5th element.)* |

### Measured NanoVNA-H4 & Modeled RF Performance: 3-Element vs. 4-Element

![Measured NanoVNA-H4 Sweeps: 121.5 MHz ELT and 121.775 MHz Training](../../vna_121_5_mhz.png)

VSWR and transfer efficiency are **measured directly on a NanoVNA-H4** (`R = 45.75"`, `DE = 43.5"`, `D1 = 40.25"`, `D2 = 38.0"`, `S = 19.5"`, unchanged `5.0"` hairpin); gain, beamwidth, and F/B are free-space Method of Moments calculations (`a_eq ≈ 6.5–7.0 mm`):

| Metric | 3-Element Base (`0.40 λ` boom) | 4-Element Extension (`0.60 λ` boom, `D2 = 38.0"`) | Change |
|---|---:|---:|---:|
| **Measured VSWR @ `121.500 MHz`** *(ELT distress)* | **`1.20:1`** (`99.1%` / `0.04 dB`) | **`1.68:1`** (`93.6%` / `0.29 dB`) | `+0.25 dB` mismatch |
| **Measured VSWR @ `121.775 MHz`** *(ELT training)* | **`1.20:1`** (`99.2%` / `0.04 dB`) | **`1.85:1`** (`91.1%` / `0.40 dB`) | `+0.36 dB` mismatch |
| **Measured Minimum Dip** | **`1.19:1`** @ `121.71 MHz` | **`1.13:1`** @ `120.21 MHz` | Shifted `-1.5 MHz` |
| **Modeled Forward Gain** *(free space)* | **`8.2 dBi`** (`6.0 dBd`) | **`9.2 dBi`** (`7.0 dBd`) | **`+1.0 dB`** (`~+0.7 dB` net) |
| **E-Plane `-3 dB` Beamwidth** *(plane of elements)* | **`62.4°`** | **`58.7°`** | **`-3.7°`** (`~6%` narrower) |
| **H-Plane `-3 dB` Beamwidth** *(perp. to elements)* | **`95.5°`** | **`82.3°`** | **`-13.2°`** (`~14%` narrower) |
| **Front-to-Back (F/B) Ratio** | **`~12.5 dB`** | **`~8.8–9.0 dB`** | `-3.5 dB` |

### VNA Tuning & Field Notes
- **Vertical vs. horizontal sweeping:** When holding the elements **vertical** for a vertically polarized aviation beacon, your horizontal sweeping plane is the **H-plane** — where the 4th element noticeably narrows the main lobe from **`~96°` down to `~82°`** (`~14%` tighter) while preserving deep `±90°` side nulls.
- **Keeping 3-element and 4-element modes swappable:** Leave your base 3-element `5.0"` hairpin match unchanged. Adding the `38.0"` D2 pulls the resonant trough down `~1.5 MHz` (from `121.71` → `120.21 MHz`), yielding a NanoVNA-measured **`1.68:1`** (`0.29 dB` loss, `93.6%` transfer) at `121.500 MHz` and **`1.85:1`** (`0.40 dB` loss, `91.1%` transfer) at `121.775 MHz` — matching the free-space model (`~1.67:1`) and preserving a clean **`~+0.7 dB`** net realized gain improvement without touching the feedpoint.
- **D2 length sensitivity (`37.5"`–`39.5"`):** Sweeping `D2` across `37.5"`–`39.5"` trades smoothly from `9.1 dBi` / `9.1 dB` F/B (`37.5"`) to `9.3 dBi` / `8.0 dB` F/B (`39.5"`), placing **`38.0"`** right in the high-gain / strong-F/B sweet spot (avoid trimming below `37.5"`).
- **Bench verification:** Always verify tuning on the bench with a milliwatt **VNA (e.g., NanoVNA)** — **never transmit with a radio on `121.5` or `121.775 MHz`**.

---

## Assembly & 5-Second Field Conversion

1. **Prep & assemble the base hub:** Snip the thin `1.0 × 1.2 mm` sacrificial breakaway tie-bridges across all 4 collet slits (at mouth and mid-collet) on `QuickReleaseDirectorHub` and `ExtensionCoupler`. Seat `QuickReleaseDirectorHub` onto the existing Front Boom (`55.5 mm` to the internal stop), align its curved cross-arm coplanar with `RearHub`, and cinch two `4.8 mm` zip ties into the collet grooves. Mount the `40.25"` Director 1 blade curved-side-up across the 5 grip ribs with one zip tie per arm.
2. **Assemble the detachable extension:** Seat the `17 1/2"` (`445.3 mm`) 3/4" PVC extension pipe into `ExtensionCoupler` (`48.0 mm` stop) and your standard `DirectorHub` (`55.5 mm` stop). **Important:** Align `ExtensionCoupler`'s bottom key spline with the **underside blade channel** of the 2nd `DirectorHub` before cinching the collet zip ties so the 2nd director is dead-coplanar (`0.0°` roll) when plugged in!
3. **Tether `QuickReleasePin` *(recommended)*:** Tie a short `4"` loop of paracord or shock cord through `QuickReleasePin`'s `Ø4.0 mm` head hole and around `QuickReleaseDirectorHub`'s barrel so the pin can never be dropped in tall grass.
4. **Swap & Fold in 5 Seconds:**
   - **Fold with the extension still attached (`ExtensionFoldClip`):** Replace your standard `FoldClip` with `ExtensionFoldClip` (same captive zip-tie pivot on the rear boom). Swing it up so the tilted upper boom sweeps into the **Upper Position (`45.5 mm` gap)** — holding the extension cleanly `~3–4 mm` off the UV-K1 radio without unclipping the radio or unplugging the extension. When you remove the extension for 3-element mode, sweep it into the **Lower Position (`13.5 mm` gap)** for a dead-flat fold.
   - **Compact `24"` carry with detached extension (`ExtensionStowClip`):** Pull `QuickReleasePin`, unplug the `20.4"` extension, snap `NoseEndCap` + `QuickReleasePin` into `QuickReleaseDirectorHub`, fold the main boom completely flat into the lower `FoldClip` position, and snap the detached extension pipe into `ExtensionStowClip` parallel alongside the rear boom.
   - **4-element high-gain deployment:** Pinch `QuickReleasePin`'s split barbs and pull it out, pop off `NoseEndCap`, slide in the keyed `ExtensionCoupler` boom until the `Ø35.0 mm` shoulders butt flush, and push `QuickReleasePin` straight through until the barbs click open.

---

## Driving Parameters ([`director_extension.sc`](director_extension.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC boom outer diameter (`1.050"`) |
| `socket_clearance` | `0.35 mm` | `0.15 – 0.60 mm` | Smooth slip-fit diametral clearance inside PVC collets |
| `socket_wall` | `4.0 mm` | `3.0 – 6.0 mm` | Main hub & coupler barrel radial wall (`Ø35.02 mm` barrel) |
| `collet_wall` | `2.8 mm` | `2.2 – 4.0 mm` | Flexible 4-finger PVC collet wall thickness |
| `grip_tooth_h` | `0.18 mm` | `0.05 – 0.50 mm` | Internal axial PVC grip ridge height (8 ridges per collet) |
| `collet_len` | `28.0 mm` | `22 – 36 mm` | Length of 4-finger PVC collets |
| `end_cap_t` | `6.0 mm` | `3.5 – 10.0 mm` | Bulkhead thickness between PVC bore stop and front QR socket |
| `nose_ext` | `38.0 mm` | `30 – 46 mm` | Quick-release front socket engagement depth ahead of cross-arm |
| `qr_socket_dia` | `24.0 mm` | `20 – 28 mm` | Quick-release front coupling socket bore diameter |
| `qr_clear` | `0.30 mm` | `0.15 – 0.50 mm` | Radial slip-fit clearance on male spigot & alignment key spline |
| `key_w` | `6.4 mm` | `5.0 – 8.5 mm` | Anti-rotation alignment keyway width |
| `key_d` | `3.0 mm` | `2.0 – 4.0 mm` | Anti-rotation alignment keyway radial depth |
| `pin_dia` | `8.0 mm` | `6.0 – 10.0 mm` | Horizontal-grain printed snap-pin shaft diameter |
| `arm_span` | `38.0 mm` | `34 – 55 mm` | Director cross-arm half-span (`76 mm` total width) |
| `blade_arc_w` | `25.4 mm` | `22 – 28 mm` | Tape measure blade width along the curved arc (`1"` = `25.4 mm`) |
| `stow_loop_h` | `8.0 mm` | `4.5 – 10.0 mm` | Standardized top blade-tip stowage loop inner height (`3.0 mm` gap) |
| `pipe_gap_low` *(clips)* | `13.5 mm` | `11.5 – 18.0 mm` | `ExtensionFoldClip` Position 1 (3-element flat fold) pipe-to-pipe gap (`1.8 mm` radial play) |
| `pipe_gap_high` *(clips)* | `45.5 mm` | `42.0 – 56.0 mm` | `ExtensionFoldClip` Position 2 (4-element over-radio fold) pipe-to-pipe gap (`2.6 mm` radial play) |
| `stow_gap` *(clips)* | `9.0 mm` | `6.5 – 16.0 mm` | `ExtensionStowClip` parallel pipe-to-pipe side-stow spacing |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Orientation:** All parts are pre-oriented on their flat print faces at `Z = 0` (`QuickReleaseDirectorHub` on its flat front QR mouth, `ExtensionCoupler` on its rear collet mouth, `NoseEndCap` on its chamfered nose face, `QuickReleasePin` flat on its shaved underside, and `ExtensionFoldClip` / `ExtensionStowClip` flat on `Z = 0` for continuous `XY` C-clip spring loops; `director_extension_all.3mf` lays out all 6 non-overlapping on one plate).
- **Supports:** **`ExtensionCoupler`, `NoseEndCap`, `QuickReleasePin`, `ExtensionFoldClip`, and `ExtensionStowClip` print 100% support-free.** Only **`QuickReleaseDirectorHub`** uses **Auto Tree Supports (On Build Plate Only)** for its horizontal cross-arms (all internal bores, `45°` conical bulkhead, and `45°` teardrop pin bores require zero internal supports).
- **Settings:** Plain **PETG** or **ASA**, `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill (`25%` on `NoseEndCap`; **`100%` `zig-zag` rectilinear + `10` wall loops** on **`QuickReleasePin`** for continuous longitudinal grain), `outer_only` brim on `QuickReleaseDirectorHub` & `ExtensionCoupler`, `no_brim` on `NoseEndCap`, `QuickReleasePin`, `ExtensionFoldClip`, and `ExtensionStowClip`.
