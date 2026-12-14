# Folding 45° DF Handle (100% 3D-Printed)

Ergonomic, 100% support-free, tool-free **folding 45° direction-finding handle** for a **3/4" Schedule 40 PVC** rear boom pipe (`26.67 mm` / `1.050"` OD).

Replaces a hardware-store 45° PVC elbow and 6" PVC stub with a compact, streamlined folding pistol grip that clamps onto the rear end of your `10"–12"` rear PVC handle pipe (`~6.5"–8.5"` exposed between `HandleBase` and `ReflectorHub`) via a matching **4-finger flexible zip-tie collet**, locks rock-solid at **`45°`** for tracking, and folds **`135°` flat forward underneath the PVC pipe** for slim transport in a pack or bag — leaving the rear PVC pipe unobstructed ahead of the handle so the separate [RadioMount](../radio-mount/) can slide and rotate freely to your preferred balance point.

![Folding 45° DF Handle 4-View Preview](preview.png)

## Included Parts (4 Bodies — All 100% Support-Free)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `HandleBase` | `handle_base.3mf` | `35.0 × 68.0 × 70.5 mm` | 1 | Compact 3/4" PVC rear socket (`50 mm` / `~2.0"` insertion depth, matching `28 mm` 4-finger flexible collet with breakaway print tie-bridges, 2 zip-tie grooves & 8 internal grip teeth) and an `18 mm`-wide solid `PivotLug` with dual `2°`-tapered radial deadbolt locking notches (`45°` deployed & `0°` folded) + `45°` self-supporting rear stop wall |
| `HandleGrip` | `handle_grip.3mf` | `38.5 × 40.2 × 156.5 mm` | 1 | Sculpted 6-section elliptical palm-swell grip (`140 mm` / `5.5"` pivot-to-base) with gentle ergonomic front finger grooves, **flared flat chamfered pommel base** (glove-friendly and rests cleanly), **seamlessly lofted `7.2 mm` outer clevis shoulders** (smoothly morphing from the elliptical neck into the rounded clevis ears with zero ledges or overhangs), internal captive deadbolt T-slot with **open-top rear thumb-slider channel**, and dual `45°` LOCKED/UNLOCKED click-detent V-notches |
| `GripLatch` | `grip_latch.3mf` | `17.8 × 28.8 × 32.2 mm` | 1 | Permanently captive `100%`-infill sliding deadbolt (`17.8 × 7.0 mm` double-shear tapered locking nose) with a ridged rear thumb slider and a **100% support-free horizontal `XY`-grain cantilever click-detent spring arm** (`16.5 mm` tall × `1.25 mm` thick — 82 stacked layers of continuous unbroken XY PETG loops with a `45°` self-supporting roof above, `~3 lbf` crisp detent click, zero layer-line bending stress) |
| `PivotPin` | `pivot_pin.3mf` | `43.0 × 13.0 × 9.7 mm` | 1 | Horizontal flat-backed `Ø8.0 mm` shear pin (`100%` `zig-zag` + `10` walls) with flanged head and split (`1.7 mm` slot) bullet-nose conical snap-barb |

Also included:
- `folding_handle.sc` — Complete parametric SolidCraft source design (all 4 bodies, 0 DOF on all sketches, 77 features with 0 warnings/errors)
- `folding_handle_all.3mf` — All 4 bodies arranged on one **100% support-free** Bambu Studio X2D PETG plate at `Z = 0` (`GripLatch` & `PivotPin` automatically overridden to `100%` `zig-zag`)
- `folding_handle.step` — STEP CAD exchange file

## Assembly & Field Operation

1. **Install Captive `GripLatch` (One-Time Assembly):** Drop `GripLatch` straight down into `HandleGrip`'s internal T-slot from the open top clevis throat until its ridged thumb pad seats cleanly in the rear window and clicks into the LOCKED detent.
2. **Join the Hinge:** Slide `GripLatch` down `8 mm` to the UNLOCKED click detent, straddle `HandleGrip`'s twin clevis cheeks over `HandleBase`'s `PivotLug`, pinch `PivotPin`'s split bullet-nose prongs, and push straight through until the conical barbs snap open on the far side. Once pinned, `PivotLug` permanently traps `GripLatch` inside `HandleGrip`.
3. **Mount onto Your Rear 3/4" PVC Pipe:**
   - **Snip the breakaway print tie-bridges** across `HandleBase`'s 4 collet slits with flush cutters.
   - Push the rear end of your `10"–12"` 3/4" Sch 40 PVC handle pipe all the way into `HandleBase` (`50 mm` / `~2.0"` deep to the internal stop) and cinch two standard `4.8 mm` (50 lb) zip ties into the collet grooves (position zip-tie heads on the sides or top so the folded grip clears cleanly underneath).
   - Clip [RadioMount](../radio-mount/) onto the exposed `~6.5"–8.5"` PVC pipe section ahead of `HandleBase` so you can slide and rotate the radio to your preferred balance and viewing angle.
4. **Deploy & Fold Flat:**
   - **Deploy (`45°`):** Thumb-slide `GripLatch` down `8 mm`, swing `HandleGrip` back to the `45°` stop, and slide `GripLatch` firmly up into the tapered `45°` deadbolt notch until it clicks solid.
   - **Fold Flat (`0°`):** Slide `GripLatch` down `8 mm`, swing `HandleGrip` `135°` forward until it tucks parallel underneath the rear PVC pipe (`+1.7 mm` clear of `HandleBase` barrel, `+5.8 mm` clear of the PVC pipe), and slide `GripLatch` up into the `0°` notch to lock it stowed.

## Driving Parameters

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | 20–36 mm | 3/4" Sch 40 PVC pipe OD (`1.050"`) |
| `socket_clearance` | `0.35 mm` | 0.1–0.6 mm | Smooth slip-fit diametral clearance inside 4-finger collet |
| `base_barrel_len` | `42.5 mm` | 36–56 mm | `HandleBase` solid main barrel length behind the `28 mm` 4-finger collet |
| `lug_r` | `16.5 mm` | 14–20 mm | `PivotLug` cam disk outer radius |
| `lug_w` | `18.0 mm` | 14–22 mm | Center `PivotLug` width |
| `cheek_w` | `7.2 mm` | 5.5–9.0 mm | `HandleGrip` outer clevis cheek thickness per side |
| `pin_dia` | `8.0 mm` | 6.0–10.0 mm | 3D-printed pivot pin diameter |
| `bolt_t` | `7.0 mm` | 5.5–9.0 mm | Sliding deadbolt shear thickness |
| `notch_depth` | `6.0 mm` | 4.5–7.5 mm | Radial deadbolt engagement depth in `PivotLug` |
| `latch_clear` | `0.25 mm` | 0.15–0.45 mm | Running clearance around `GripLatch` |
| `grip_len` | `140.0 mm` | 115–165 mm | Ergonomic grip length from pivot center to flat pommel base |

## Print Settings (Baked into `.3mf` for Bambu Lab X2D 0.4 mm PETG)

- **Supports:** **NONE** — all 4 bodies (`HandleBase`, `HandleGrip`, `GripLatch`, `PivotPin`) print **100% support-free** on their pre-oriented flat print faces at `Z = 0`.
- **Settings:** **Plain PETG** (or ASA — recommended over PETG-CF so `PivotPin`'s split barbs and `GripLatch`'s detent spring flex cleanly), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill on `HandleBase` & `HandleGrip` (`outer_only` brim); **`100%` `zig-zag`** infill on `GripLatch` (`6` walls) and `PivotPin` (`10` walls, no brim).
