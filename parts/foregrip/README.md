# Folding 45° Clip-On Boom Foregrip (100% 3D-Printed)

Ergonomic, **100% support-free, tool-free** folding 45° boom foregrip built directly from the [Folding 45° DF Handle](../folding-handle/) design — sharing the exact same sculpted grip, captive click-detent `GripLatch`, and `PivotPin`, but replacing the end-of-pipe collet with a **snap-on 3/4" Schedule 40 PVC (`26.67 mm` / `1.050"` OD) C-clip base** so it clips anywhere along the boom, locks rock-solid at **`45°`** for two-handed direction-finding sweeps, and **folds `135°` flat underneath the boom (`0°`)** for slim pack carry.

![Folding 45° Clip-On Boom Foregrip 4-view preview](preview.png)

## Included Parts (4 Bodies — All 100% Support-Free)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `ForegripBase` | `foregrip_base.3mf` | `35.0 × 57.7 × 60.0 mm` | 1 | **Snap-on 3/4" PVC C-clip base** evolved directly from `HandleBase` (`60.0 mm` axial length, `215°` wrap, `4.05 mm` heavy wall, upward-facing `145°` mouth with `45°` flared entry lips clearing the folded front boom above). Features **two recessed `45°`-flanked outer zip-tie grooves** straddling the `18 mm` `PivotLug` (front groove at `+33 mm` + rear groove & `45°`-roofed pass-through tunnel clearing the rotating clevis cheeks throughout the full `135°` folding sweep) and the identical dual `2°`-tapered radial deadbolt notches (`45°` deployed & `0°` folded). |
| `HandleGrip` | `handle_grip.3mf` | `38.5 × 40.2 × 156.5 mm` | 1 | **100% interchangeable with [FoldingHandle](../folding-handle/):** Sculpted 6-section elliptical palm-swell grip (`140 mm` / `5.5"` pivot-to-base) with ergonomic front finger grooves, flared flat chamfered pommel base, seamlessly lofted `7.2 mm` outer clevis shoulders, captive deadbolt T-slot with open-top rear thumb-slider window, and dual `45°` LOCKED/UNLOCKED click-detent V-notches. |
| `GripLatch` | `grip_latch.3mf` | `17.8 × 28.8 × 32.2 mm` | 1 | **100% interchangeable with [FoldingHandle](../folding-handle/):** Permanently captive `100%`-infill sliding deadbolt (`17.8 × 7.0 mm` double-shear tapered locking nose) with ridged rear thumb slider and support-free horizontal `XY`-grain cantilever click-detent spring arm. |
| `PivotPin` | `pivot_pin.3mf` | `43.0 × 13.0 × 9.7 mm` | 1 | **100% interchangeable with [FoldingHandle](../folding-handle/):** Horizontal flat-backed `Ø8.0 mm` shear pin (`100%` `zig-zag` + `10` walls) with flanged head and split bullet-nose conical snap-barb. |

Also included:
- [`foregrip_all.3mf`](foregrip_all.3mf) — All 4 bodies arranged cleanly on one **100% support-free** Bambu Studio X2D PETG plate at `Z = 0` (`GripLatch` & `PivotPin` automatically overridden to `100%` `zig-zag`)
- [`foregrip.step`](foregrip.step) — STEP CAD exchange file (all 4 bodies)
- [`foregrip.sc`](foregrip.sc) — Parametric SolidCraft source design (0 DOF on all sketches, 0 warnings/errors)

## Assembly & Field Operation

1. **Install Captive `GripLatch` (One-Time Assembly):** Drop `GripLatch` straight down into `HandleGrip`'s internal T-slot from the open top clevis throat until its ridged thumb pad seats cleanly in the rear window and clicks into the LOCKED detent.
2. **Join the Hinge:** Slide `GripLatch` down `8 mm` to the UNLOCKED click detent, straddle `HandleGrip`'s twin clevis cheeks over `ForegripBase`'s `PivotLug`, pinch `PivotPin`'s split bullet-nose prongs, and push straight through until the conical barbs snap open on the far side. Once pinned, `PivotLug` permanently traps `GripLatch` inside `HandleGrip`.
3. **Clip onto Your 3/4" PVC Boom:**
   - Snap `ForegripBase` upward from underneath onto any exposed section of the **3/4" Schedule 40 PVC** rear boom (typically `4"–8"` ahead of `ReflectorHub`, depending on arm reach).
   - **Reversible orientation:** Mount it in the standard rear-swept `45°` angle (matching `FoldingHandle`, folding forward toward `RearHub`), or flip `ForegripBase` `180°` along the boom if you prefer a forward-swept foregrip folding back toward `ReflectorHub`.
   - Thread two standard **`4.8 mm` (50 lb) nylon zip ties** through the rear pass-through tunnel and front recessed groove, cinch tight, and position the zip-tie heads on the sides or top so the folded grip tucks cleanly underneath.
4. **Deploy & Fold Flat:**
   - **Deploy (`45°`):** Thumb-slide `GripLatch` down `8 mm`, swing `HandleGrip` to the `45°` stop, and slide `GripLatch` up into the tapered `45°` deadbolt notch until it clicks solid.
   - **Fold Flat (`0°`):** Slide `GripLatch` down `8 mm`, swing `HandleGrip` `135°` until it tucks parallel underneath the PVC boom (`+1.7 mm` clear of `ForegripBase`'s C-clip barrel, `+5.8 mm` clear of the PVC pipe), and slide `GripLatch` up into the `0°` notch to lock it stowed.
   - **Clears folded front boom:** The upward-opening `145°` C-clip mouth ends at `+7.18 mm` above the PVC centerline, leaving `> 10 mm` clearance below the folded front boom.

## Driving Parameters ([`foregrip.sc`](foregrip.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe OD (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial snap-fit clearance inside the C-clip bore |
| `socket_wall` | `4.0 mm` | `3.5 – 6.0 mm` | `ForegripBase` heavy C-clip radial wall thickness (`Ø35.02 mm` OD) |
| `base_barrel_len` | `60.0 mm` | `50 – 72 mm` | Axial C-clip length along boom (houses dual zip-tie channels) |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed zip-tie groove & rear tunnel width (`4.8 mm` ties) |
| `lug_r` | `16.5 mm` | `14 – 20 mm` | `PivotLug` cam disk outer radius |
| `lug_w` | `18.0 mm` | `14 – 22 mm` | Center `PivotLug` width |
| `cheek_w` | `7.2 mm` | `5.5 – 9.0 mm` | `HandleGrip` outer clevis cheek thickness per side |
| `pin_dia` | `8.0 mm` | `6.0 – 10.0 mm` | 3D-printed pivot pin diameter |
| `bolt_t` | `7.0 mm` | `5.5 – 9.0 mm` | Sliding deadbolt shear thickness |
| `notch_depth` | `6.0 mm` | `4.5 – 7.5 mm` | Radial deadbolt engagement depth in `PivotLug` |
| `latch_clear` | `0.25 mm` | `0.15 – 0.45 mm` | Running clearance around `GripLatch` |
| `grip_len` | `140.0 mm` | `115 – 165 mm` | Ergonomic grip length from pivot center to flat pommel base |

## Print Settings (Pre-Baked for Bambu Lab X2D `0.4 mm` PETG)

- **Supports:** **NONE** (`enable_support: 0`) — all 4 bodies (`ForegripBase`, `HandleGrip`, `GripLatch`, `PivotPin`) print **100% support-free** on their pre-oriented flat print faces at `Z = 0`.
- **Settings:** Plain **PETG** or **ASA** (recommended over PETG-CF so the C-clip, `PivotPin`'s split barbs, and `GripLatch`'s detent spring flex cleanly), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill on `ForegripBase` & `HandleGrip` (`outer_only` brim); **`100%` `zig-zag`** infill on `GripLatch` (`6` walls) and `PivotPin` (`10` walls, `no_brim`).
