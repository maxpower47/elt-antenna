# Quick-Release Additional Director Extension Kit (4-Element Upgrade)

A 4-part, **100% 3D-printed, tool-free** quick-release front boom coupling kit for adding an optional detachable **2nd director element** (4-element Yagi — or daisy-chained 5-element!) to the **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) `121.5 MHz` tape-measure Yagi whenever extra forward gain and tighter beamwidth are worth the extra length.

![Quick-Release Director Extension Kit 4-view preview](preview.png)

## Included Parts (4 Bodies)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `QuickReleaseDirectorHub` | `quick_release_director_hub.3mf` | `76.0 × 54.5 × 99.5 mm` | 1 | **Drop-in replacement for `DirectorHub`** (identical `55.5 mm` PVC socket depth & `10.0 mm` director CL seating — zero re-cutting of your existing Front Boom!). Replaces the closed solid nose with a thick-wall (`5.5 mm` wall) **`Ø24.0 × 38.0 mm` keyed quick-release socket**, bottom **`6.4 × 3.0 mm` anti-rotation alignment keyway**, transverse `Ø8.4 mm` (`45°` teardrop) cross-pin bore, continuous 1" tape-blade cross-arm channel, and standardized `8.0 mm` top blade-tip stowage arch (`3.0 mm` retention gap). |
| `ExtensionCoupler` | `extension_coupler.3mf` | `35.0 × 35.0 × 91.0 mm` | 1 | **Keyed male boom coupler** (100% support-free) that clamps onto the rear of your cut extension 3/4" PVC pipe (`48.0 mm` socket, `45°` self-supporting internal pipe stop, 4-finger collet with dual zip-tie grooves & breakaway print tie-bridges). Its `Ø23.4 × 37.0 mm` keyed spigot with bottom alignment spline slides cleanly into `QuickReleaseDirectorHub` to index the 2nd director dead-coplanar (`0.0°` roll) every time. |
| `NoseEndCap` | `nose_end_cap.3mf` | `35.0 × 35.0 × 38.0 mm` | 1 | **Protective snap-in nose bumper for compact 3-element carry** (100% support-free). Shields `QuickReleaseDirectorHub`'s keyed socket from mud and brush, provides a beveled ground-rest bumper, and uses the **exact same `19.0 mm` pin offset** so **`QuickReleasePin` stays stowed right inside the nose cap** when the extension is left in your pack. |
| `QuickReleasePin` | `quick_release_pin.3mf` | `48.9 × 15.0 × 10.7 mm` | 1 | **Horizontal-grain split-barb snap-lock pin** (100% support-free, prints flat on `Z = 0` at `100%` `zig-zag` infill & `10` wall loops). Features a `Ø8.0 mm` shear shaft, flanged pull head with a **`Ø4.0 mm` paracord tether hole**, and split conical bullet-nose barbs (`Ø9.4 mm` lock shoulder) that snap open behind the far side of the `Ø35 mm` barrel. |

Also included:
- [`director_extension_all.3mf`](director_extension_all.3mf) — All 4 bodies arranged cleanly on a single Bambu Studio X2D PETG plate at `Z = 0` with per-object slicer overrides
- [`director_extension.step`](director_extension.step) — STEP CAD exchange file (all 4 bodies)
- [`director_extension.sc`](director_extension.sc) — Parametric SolidCraft source design (0 DOF on all sketches, 0 warnings/errors)

---

## 4-Element `121.5 MHz` Extension Cut List & RF Tuning Notes

Because `QuickReleaseDirectorHub` preserves `DirectorHub`'s exact `55.5 mm` PVC socket depth and `10.0 mm` director centerline offset, **you do not need to re-cut your existing 3-element Rear or Front PVC booms**. Simply swap `DirectorHub` onto the nose of the extension pipe and install `QuickReleaseDirectorHub` on your main Front Boom!

| Component | Recommended Spec | Notes |
|---|---|---|
| **Director 1 → Director 2 Spacing** | **`19.5"` (`495.3 mm`, `0.201 λ`)** | Matches the base `19.5"` spacing; adds **`~1.5–2.0 dB`** forward gain and narrows the main lobe while keeping the detached extension compact (`~20.4"` overall — shorter than the folded 24" base antenna!). *(Custom spacing formula: $\text{Extension PVC} = S - 50.0\text{ mm}$.)* |
| **Extension 3/4" Sch 40 PVC Pipe** | **`445.3 mm` (`17 1/2"` / `17.53"`)** | Seats `48.0 mm` into `ExtensionCoupler` + `55.5 mm` into the 2nd `DirectorHub` (`341.8 mm` / `13 7/16"` exposed PVC). |
| **2nd Director (D2) Tape Blade** | **`~38.5"` (`978 mm`)** *(start at `39.0"`)* | Standard 4-element Yagi taper shortens D2 by `~3.5%–4.5%` relative to D1 (`40.25"`). Cut `39.0"` (`991 mm`) initially, trim outer corners for safety, and tune down in `1/4"` increments on a NanoVNA. |
| **2nd Director Hub** | `1×` standard [`DirectorHub`](../element-hubs/) | Reuse your existing `DirectorHub` at the front nose of the extension boom! *(Or print a second `QuickReleaseDirectorHub` if you want to daisy-chain a 5th element.)* |

### VNA Tuning & Retuning Effects
- **Feedpoint impedance shift:** Adding a closely coupled parasitic 2nd director lowers the driven element's feedpoint radiation resistance slightly (typically from `~22–28 Ω` down to `~15–22 Ω`) and nudges the lowest-SWR frequency upward by `~0.5–1.5 MHz`.
- **Keeping 3-element and 4-element modes swappable:** Leave your base 3-element `5.0"` hairpin match unchanged so the antenna stays well-matched in compact 3-element mode. On receive-only `121.5 MHz` DF, a `1.8:1–2.2:1` SWR with the 2nd director attached incurs `< 0.5 dB` mismatch loss while the extra director delivers `+1.5–2.0 dB` extra forward gain — a clear net gain improvement on weak beacons.
- **Bench verification:** Always verify tuning on the bench with a milliwatt **VNA (e.g., NanoVNA)** — **never transmit with a radio on `121.5 MHz`**.

---

## Assembly & 5-Second Field Conversion

1. **Prep & assemble the base hub:** Snip the thin `1.0 × 1.2 mm` sacrificial breakaway tie-bridges across all 4 collet slits on `QuickReleaseDirectorHub` and `ExtensionCoupler`. Seat `QuickReleaseDirectorHub` onto the existing Front Boom (`55.5 mm` to the internal `45°` pipe stop), align its cross-arm coplanar with `RearHub`, and cinch two `4.8 mm` zip ties into the collet grooves. Mount the `40.25"` Director 1 blade with two arm zip ties.
2. **Assemble the detachable extension:** Seat the `17 1/2"` (`445.3 mm`) 3/4" PVC extension pipe into `ExtensionCoupler` (`48.0 mm` stop) and your standard `DirectorHub` (`55.5 mm` stop). **Important:** Align `ExtensionCoupler`'s bottom key spline with the **underside blade channel** of the 2nd `DirectorHub` before cinching the collet zip ties so the 2nd director is dead-coplanar (`0.0°` roll) when plugged in!
3. **Tether `QuickReleasePin` *(recommended)*:** Tie a short `4"` loop of paracord or shock cord through `QuickReleasePin`'s `Ø4.0 mm` head hole and around `QuickReleaseDirectorHub`'s barrel so the pin can never be dropped in tall grass.
4. **Swap in 5 seconds:**
   - **3-element carry:** Insert `NoseEndCap` into `QuickReleaseDirectorHub` and snap `QuickReleasePin` through the cross-bore (pin stays safely stowed!).
   - **4-element high-gain mode:** Pinch `QuickReleasePin`'s split barbs and pull it out, pop off `NoseEndCap`, slide in the keyed `ExtensionCoupler` boom until the `Ø35 mm` shoulders butt flush, and push `QuickReleasePin` straight through until the barbs click open.

---

## Driving Parameters ([`director_extension.sc`](director_extension.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC boom outer diameter (`1.050"`) |
| `socket_clearance` | `0.35 mm` | `0.15 – 0.60 mm` | Smooth slip-fit diametral clearance inside PVC collets |
| `collet_wall` | `2.80 mm` | `2.2 – 4.0 mm` | Flexible 4-finger PVC collet wall thickness |
| `collet_len` | `28.0 mm` | `22 – 36 mm` | Length of 4-finger PVC collets |
| `barrel_od` | `35.0 mm` | `32 – 42 mm` | Outer main hub & coupler barrel diameter |
| `qr_socket_dia` | `24.0 mm` | `20 – 28 mm` | Quick-release front coupling socket bore diameter |
| `qr_socket_depth` | `38.0 mm` | `28 – 46 mm` | Quick-release coupling engagement depth |
| `qr_clear` | `0.30 mm` | `0.15 – 0.50 mm` | Radial slip-fit clearance on male spigot & alignment key spline |
| `key_w` | `6.4 mm` | `5.0 – 8.5 mm` | Anti-rotation alignment keyway width |
| `key_d` | `3.0 mm` | `2.0 – 4.0 mm` | Anti-rotation alignment keyway radial depth |
| `pin_dia` | `8.0 mm` | `6.0 – 10.0 mm` | Horizontal-grain printed snap-pin shaft diameter |
| `arm_span` | `38.0 mm` | `34 – 52 mm` | Director cross-arm half-span (`76 mm` total width) |
| `blade_w` | `24.0 mm` | `20 – 28 mm` | Arc-calibrated 1" steel tape blade guide channel width |
| `stow_loop_h` | `8.0 mm` | `6.0 – 10.0 mm` | Standardized top blade-tip stowage loop height (`3.0 mm` gap) |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Orientation:** All parts are pre-oriented on their flat print faces at `Z = 0` (`director_extension_all.3mf` places all 4 non-overlapping on one plate).
- **Supports:** **`ExtensionCoupler`, `NoseEndCap`, and `QuickReleasePin` print 100% support-free.** Only **`QuickReleaseDirectorHub`** uses **Auto Tree Supports (On Build Plate Only)** for its horizontal tape-blade cross-arms (all internal bores, `45°` pipe stops, and `45°` teardrop pin bores require zero internal supports).
- **Settings:** Plain **PETG** or **ASA**, `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill (`25%` on `NoseEndCap`; **`100%` `zig-zag` rectilinear + `10` wall loops** on **`QuickReleasePin`** for continuous longitudinal grain), `outer_only` brim on `QuickReleaseDirectorHub` & `ExtensionCoupler`, `no_brim` on `NoseEndCap` & `QuickReleasePin`.
