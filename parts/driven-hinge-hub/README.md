# Driven Element Hub & Folding Boom Hinge (100% 3D-Printed)

PVC-cross-style center feedpoint hub and effortless 185°-folding boom hinge for a 3-element 121.5 MHz tape measure Yagi on a **3/4" Schedule 40 PVC** boom (`26.67 mm` / `1.050"` OD). Modeled after an off-the-shelf 3/4" PVC cross connector with **recessed 3-sided curved blade guide channels**, **`0.5"` (`12.7 mm`) center insulating divider**, **4-finger flexible collet PVC clamps with internal grip teeth on both ends**, **built-in blade-tip stowage loops**, a **zero-tilt helical-cam bayonet twist-lock collar (`LockCollar`)**, **molded underside hairpin match routing clips**, a **snap-on protective feedpoint & hairpin cover (`FeedCover`)**, and a **bullet-nose conical snap-barb hinge pin** — zero metal hinge/latch hardware.

![Driven Element Hub & Folding Hinge 5-View Preview](preview.png)

## Key Features

- **Effortless 185° Folding:** Low-profile upper hinge knuckle ramps (`RearKnuckleRamp` & `FrontKnuckleRamp` inside `Z ≤ 21.8 mm`, `pivot_z = 20.51 mm`) let the front boom fold completely flat to `180°` and beyond (`185°+`) with zero binding, pairing cleanly with [FoldClip](../fold-clip/) for transport.
- **1-Piece Heavy-Wall `360°` Bayonet Lock Collar (`LockCollar`):** Captive single-piece twist-lock sleeve that resists radial spreading and accidental untwisting under heavy boom bending. Its front section (`Y = +16.2..+24.3 mm`) forms a **closed `360°` solid ring** (flattened crest at `Z = +22.0 mm` clearing `RearHub` by `+1.51 mm` when folded `180°`), while the lower `225°` bayonet body uses a heavy **`7.8 mm` wall** (`4.72 mm` solid PETG over every lug pocket) with wide **`23°` / `0.60 mm` entry channels** for smooth installation over `FrontHinge`'s bosses. An integral **`2.8 × 25.3 mm` curved cantilever snap-arm** on the `-X` side (7 continuous XY print perimeters, `~2.5 lbf` pull, `0%` strain when locked or stowed) clicks positively behind `RearHub`'s `-X` bayonet boss on `+20°` CW twist — preventing untwisting until you lift the hooked `-X` thumb tab outward `~2 mm` and twist `20°` CCW to release.
- **Molded Hairpin Match Clips + Snap-On `FeedCover`:** Three support-free clips molded onto `RearHub`'s underside (two side snap-in C-clips + a forward-facing J-hook) neatly route a `5"` (`127 mm`) `~3 mm` insulated hairpin match loop flat against the barrel. A 1-piece support-free `FeedCover` snaps straight up onto `RearMainBarrel` (`0.10 mm` radial hug, **`3.2 mm`-thick C-clip snap-wings** wrapping `9.5 mm` past the equator for `2.68 mm`/side positive snap retention, `45°` self-centering inner lead-in bevels, and top thumb-release ledges) to shield **both** the coax solder joints and the entire hairpin match from field snags and weather — keying cleanly around the rear coax strain-relief block and fitting between the inner cross-arm zip ties.

## Included Parts (5 Bodies)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `RearHub` | `rear_hub.3mf` | `104.0 × 55.8 × 123.5 mm` | 1 | 3/4" PVC rear socket with **30 mm 4-finger flexible collet** (`2.8 mm` wall, 4 slits with breakaway print tie-bridges, **2 zip-tie grooves**, **8 internal axial grip teeth**), **Ø35.0 mm cross-arms** with arc-calibrated `24.0 mm` blade guide channels, 3 grip ribs & 2 zip-tie grooves per arm, top `27.5 × 4.5 mm` blade stowage loops paired with a smooth **`1.5 mm` central retention crown** (`3.0 mm` standardized retention gap matching `ReflectorHub` and `DirectorHub`), `0.5"` center insulating divider + RG-8X coax strain-relief clip, **3 molded hairpin match clips** (2 side C-clips + front J-hook), low-profile 185°-clear outer hinge knuckles, and dual `±135°` 45°-ramped bayonet locking lugs |
| `FrontHinge` | `front_hinge.3mf` | `35.0 × 46.0 × 80.0 mm` | 1 | Front 3/4" PVC socket (`72 mm` total length, `+8.0 mm` internal pipe stop) with 28 mm 4-finger flexible collet, low-profile 185°-clear center hinge knuckle, `13.5 mm` forward `LockCollar` stowage zone, and dual `±135°` 45°-ramped bayonet anchor lugs |
| `LockCollar` | `lock_collar.3mf` | `53.0 × 47.4 × 36.8 mm` | 1 | 1-piece captive **`360°` closed-front-ring** heavy-wall (`7.8 mm` lower armor) bayonet twist-lock sleeve with flattened `Z = +22.0 mm` front crest, `9` outer grip flutes, wide `23°` (`0.60 mm` radial) entry channels, dual `-0.50 → +0.45 mm` helical cam rear pockets, tapered stow cam pockets, and a **`2.8 × 25.3 mm` `-X` curved cantilever snap-arm + thumb-lift tab** that clicks positively behind `RearHub`'s `-X` bayonet boss |
| `FeedCover` | `feed_cover.3mf` | `42.4 × 71.7 × 41.0 mm` | 1 | 1-piece snap-on protective housing covering the driven element solder joints and entire hairpin match loop (`38.4 mm` lower width clears inner cross-arm zip ties, `0.10 mm` radial barrel fit, **`3.2 mm`-thick curved C-clip snap-wings** wrapping `9.5 mm` past equator for `2.68 mm`/side positive snap with `45°` lead-in bevels & thumb-release ledges, raised side blade skirts, and rear keyway notch around the RG-8X coax block) |
| `HingePin` | `hinge_pin.3mf` | `39.0 × 13.0 × 9.7 mm` | 1 | Horizontal flat-backed `Ø8 mm` shear pin with flanged head and split (`1.7 mm` slot) revolved conical bullet-nose snap-barb (`Ø5.6 mm` lead-in tip tapering to `Ø9.3 mm` barb shoulder — slides cleanly into the `Ø8.4 mm` bore with zero trimming) |

Also included:
- `driven_hinge_hub.sc` — Complete parametric SolidCraft source design (all 5 bodies, 0 DOF on all sketches, 0 warnings/errors)
- `driven_hinge_hub_all.3mf` — All 5 bodies arranged on one Bambu Studio X2D PETG plate at `Z = 0` with per-object slicer overrides (`HingePin` at `100%` `zig-zag` + `10` walls, support enabled on `RearHub`/`LockCollar` and disabled on `FrontHinge`/`FeedCover`/`HingePin`)
- `driven_hinge_hub.step` — STEP CAD exchange file

## Assembly & Field Operation

1. **Install `LockCollar` onto `FrontHinge` (One-Time Assembly):** Before inserting the front PVC pipe, slide `LockCollar` onto `FrontHinge` from the **front collet (`+Y`) end** with its open top aligned to the hinge knuckle so its internal axial channels pass over `FrontHinge`'s lugs.
2. **Join the Hinge:** Align `FrontHinge`'s center knuckle between `RearHub`'s outer knuckles, pinch the split bullet-nose prongs of `HingePin`, and push straight through until the conical barbs snap open on the far side.
3. **Lock & Fold:**
   - **Lock straight:** Straighten the boom, slide `LockCollar` back across the hinge split until it bottoms out cleanly against `FrontHinge`'s lugs, and twist **`+20°` clockwise** (looking forward along the boom) — the dual helical cams draw the split dead-solid and the integral `-X` snap-pawl clicks positively behind `RearHub`'s `-X` bayonet boss so it cannot untwist.
   - **Fold 180°+ UP & Park `LockCollar`:** Lift the hooked `-X` thumb tab outward (`~2.5 lbf`) to clear the snap tooth from the lug, twist `LockCollar` `20°` counter-clockwise, slide it `+13.5 mm` forward onto `FrontHinge` (`1.0 mm` clear of the split), and **twist `+20°` clockwise into the stow pockets**. Fold the front boom effortlessly 180° back onto the rear boom (retains with [FoldClip](../fold-clip/)).
4. **Clamp the 3/4" PVC Booms:**
   - **Snip the breakaway print tie-bridges** across the 4 collet slits on both `RearHub` and `FrontHinge` (`1.0 × 1.2 mm` sacrificial tabs that keep the collet petals steady while printing).
   - Push the rear and front 3/4" Sch 40 PVC pipes fully to the internal stops and cinch standard `4.8 mm` (50 lb) zip ties into the recessed collet grooves.
5. **Mount Driven Element, Hairpin Match & `FeedCover`:**
   - Drop each 1" steel tape measure half into its curved blade guide channel against the `0.5"` (`12.7 mm`) center divider and cinch two zip ties per arm in the cross-arm grooves.
   - Snap RG-8X coax into the rear strain-relief clip, solder coax and hairpin match leads across the `0.5"` feed gap, hook the hairpin loop apex into `RearHub`'s front J-hook, and press both hairpin legs into the twin side C-clips.
   - Snap `FeedCover` straight up (`+Z`) onto `RearMainBarrel` until both C-clip wings click over the barrel equator. To inspect connections, press the side thumb-release ledges to pop `FeedCover` off without disturbing any wiring or zip ties.

![Driven Element Feedpoint and 5.0" Hairpin Match Wiring Diagram](../../feedpoint_wiring.png)

## Driving Parameters

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | 20–36 mm | 3/4" Sch 40 PVC pipe OD (`1.050"`) |
| `socket_clearance` | `0.35 mm` | 0.1–0.6 mm | Smooth slip-fit diametral clearance inside PVC sockets |
| `collet_wall` | `2.8 mm` | 2.2–4.0 mm | Flexible 4-finger collet wall thickness |
| `grip_tooth_h` | `0.18 mm` | 0.05–0.5 mm | Internal axial PVC grip ridge height (8 ribs per socket) |
| `outer_knuckle_w` | `7.2 mm` | 6.0–8.5 mm | Outer hinge knuckle width per side (clears `LockCollar` through `+25°` twist) |
| `pin_dia` | `8.0 mm` | 6.0–10.0 mm | 3D-printed hinge pin diameter |
| `front_len` | `72.0 mm` | 66–82 mm | `FrontHinge` total length (includes 28 mm collet + `LockCollar` stow zone) |
| `front_barrel_len` | `43.0 mm` | 40–50 mm | `FrontHinge` full-OD main barrel length ahead of split |
| `collar_gap` | `0.12 mm` | 0.08–0.30 mm | Radial precision slip-fit clearance between `LockCollar` bore and hub barrels |
| `collar_wall` | `5.0 mm` | 4.0–6.5 mm | `LockCollar` base radial wall thickness (front `360°` ring) |
| `collar_armor_add` | `2.80 mm` | 1.5–4.0 mm | Extra outer armor wall on `LockCollar` lower `225°` body (`7.8 mm` total wall, `4.97 mm` over lug pockets) |
| `collar_len` | `36.8 mm` | 34–42 mm | `LockCollar` total axial length along boom |
| `lug_h` | `2.6 mm` | 2.0–3.2 mm | Bayonet locking lug radial height on `RearHub` and `FrontHinge` |
| `lug_clear` | `0.60 mm` | 0.25–0.70 mm | Radial clearance around bayonet lugs inside `LockCollar` pockets (`23°` wide entry channels) |
| `hairpin_wire_d` | `3.0 mm` | 2.2–4.0 mm | Insulated hairpin match wire OD for molded underside clips |
| `cover_wall` | `2.2 mm` | 1.8–3.0 mm | Snap-on `FeedCover` lower housing wall thickness |
| `cover_wing_wall` | `3.2 mm` | 2.4–4.0 mm | Snap-on `FeedCover` C-clip wing wall thickness |
| `cover_half_w` | `19.2 mm` | 17–20 mm | `FeedCover` outer half-width (clears inner cross-arm zip ties) |
| `cover_clear` | `0.10 mm` | 0.08–0.30 mm | Radial clearance inside `FeedCover` snap-wings |
| `feed_gap` | `12.7 mm` | 8–20 mm | Insulating gap between the two driven blade inner tips (`0.5"`) |
| `blade_arc_w` | `25.4 mm` | 12.7–32 mm | Tape measure blade width along the curved arc (`1"` = `25.4 mm`) |
| `stow_loop_h` | `4.5 mm` | 3.5–8.0 mm | Blade-tip stowage loop inner height above cross-arm apex (`3.0 mm` retention gap above central crown) |
| `stow_crown_h` | `1.5 mm` | 0.5–3.0 mm | Smooth central blade-stowage retention crown height above `RearHub` barrel top |
| `coax_od` | `6.3 mm` | 3.0–8.0 mm | Coax OD for snap-in strain relief (RG-8X / Mini-8) |

## Print Settings (Baked into `.3mf` for Bambu Lab X2D 0.4 mm PETG)

- **Orientation:** All `.3mf` files are pre-oriented on their flat print faces at `Z = 0` centered on the `256 × 256 mm` bed.
- **Settings:** **PETG** (or ASA), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `30%` gyroid infill (`25%` gyroid on `FeedCover`; `100%` `zig-zag` + `10` wall loops on `HingePin`). `outer_only` brim on `RearHub`, `FrontHinge`, and `LockCollar`; no brim on `FeedCover` or `HingePin`.
- **Supports:** `FrontHinge`, `FeedCover`, and `HingePin` print **100% support-free**. `RearHub` and `LockCollar` use **Auto Tree Supports (On Build Plate Only)** for `RearHub`'s horizontal cross-arms and `LockCollar`'s closed `360°` front ring arch (with build-plate-only supports keeping the internal bayonet channels and cantilever snap-arm slot clean).
