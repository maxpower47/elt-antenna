# Reflector & Director Element Hubs (3/4" PVC Tape-Measure Yagi)

Compact, tool-free 3D-printable element hubs for the **reflector** (double-socket through-boom tee) and **director** (single-socket closed-nose end cap) of a 3-element 121.5 MHz ELT direction-finding tape-measure Yagi on a **3/4" Schedule 40 PVC** boom (`26.67 mm` / `1.050"` OD).

Designed to match the visual language and hardware-free clamping system of [driven-hinge-hub](../driven-hinge-hub/), each hub holds a **single continuous 1" (`25.4 mm`) steel tape measure blade** cleanly across an offset curved underside saddle (`Ø35.0 mm`, `5 mm` below the PVC axis so the curved blade completely clears the hub barrel and collets) with **5 transverse curved grip ribs**, **1 open-notched `6.2 mm` zip-tie groove per side**, **matching top blade-tip stowage loops**, and **4-finger flexible PVC collets** with 8 internal axial grip ridges and sacrificial breakaway print tie-bridges.

![Reflector and Director Hubs 4-View Preview](preview.png)

## Included Parts (2 Bodies)

| Body | 3MF File | Print Size (X × Y × Z) | Qty | Purpose |
|---|---|---|---|---|
| `ReflectorHub` | `reflector_hub.3mf` | `76.0 × 64.0 × 89.5 mm` | 1 | **Through-boom double-socket hub** joining two cut 3/4" Sch 40 PVC boom sections (e.g. rear handle + mid boom) against a **self-supporting `45°` internal annular pipe-stop ring** (`4.0 mm` thick, `Ø19 mm` center drain/pass-through). Features dual `28 mm` 4-finger flexible collets (`2.8 mm` wall, 2 zip-tie grooves, 8 internal axial PVC grip ridges, and breakaway print tie-bridges on both ends), unbroken continuous arc-calibrated `24.0 mm` 1" tape channel with 5 curved grip ribs, 1 zip-tie groove per side, blended top blade-tip stowage loops (`8.0 mm` loop height providing a smooth **`3.0 mm` retention gap** over the central barrel crown matching `DirectorHub` and `RearHub`), and a **top arched-overpass RG-8X (`6.3 mm`) snap-in coax cable guide** (`27.5 × 8.5 mm` pass-through arch aligned with the stowage loops so folded blades slide cleanly underneath while routing stiff coax directly to the top-mounted radio). |
| `DirectorHub` | `director_hub.3mf` | `76.0 × 49.5 × 86.5 mm` | 1 | **Single-socket end hub with protective front nose bumper** for the front boom tip (`25.0 mm` chamfered `Ø35 mm` nose extension ahead of the cross-arm — `41.0 mm` / `1.6"` past director CL so the antenna can be leaned or rested nose-down on the ground without the tape element dragging — plus `55.5 mm` deep PVC socket and single `28 mm` 4-finger flexible collet with 2 zip-tie grooves & 8 internal grip ridges). Matches `ReflectorHub`'s compact `76 mm` cross-arm, continuous curved 1" tape channel, 5 grip ribs, zip-tie grooves, and standardized `8.0 mm` top stowage loops (`3.0 mm` barrel-crown retention gap). |

Also included:
- `element_hubs.sc` — Complete parametric SolidCraft source design (both bodies, 29 sketches at 0 DOF, 90 features with 0 warnings/errors)
- `element_hubs_all.3mf` — Both `ReflectorHub` and `DirectorHub` arranged on one Bambu Studio X2D PETG plate at `Z = 0`
- `element_hubs.step` — STEP CAD exchange file

## Assembly & Field Use

1. **Snip breakaway print tie-bridges:** Use flush cutters to snip the thin `1.0 × 1.2 mm` sacrificial tabs bridging the 4 collet slits (at the mouth and mid-collet) to free all 4 flexible clamping fingers.
2. **Clamp the 3/4" PVC boom:**
   - Push the rear handle and boom PVC pipes into both ends of `ReflectorHub` until they seat firmly against the internal center pipe stop, then cinch one or two standard `4.8 mm` (50 lb) zip ties into the recessed collet grooves.
   - Push the front boom PVC pipe into `DirectorHub` until it bottoms out against the solid `6.0 mm` closed front nose, and cinch one or two zip ties into the collet grooves.
3. **Mount & stow the 1" tape measure elements:**
   - Seat each continuous 1-piece 1" steel tape measure element curved-side-up into the **`24.02 mm` arc-calibrated underside channel** (offset `5.0 mm` below the PVC axis so the blade sits flush across all **5 transverse grip ribs** with zero collet interference).
   - Cinch **one zip tie per side** in the open-notched `6.2 mm` arm grooves to lock the blade tightly against twist and slip.
   - For transport, fold the blade halves upward and tuck the tips into the matching `27.5 × 8.0 mm` top stowage loops (`3.0 mm` spring-retention clearance over the central barrel crown).

## Driving Parameters

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | 20–36 mm | 3/4" Sch 40 PVC pipe OD (`1.050"`) |
| `socket_clearance` | `0.35 mm` | 0.1–0.6 mm | Smooth slip-fit diametral clearance inside PVC collets |
| `collet_wall` | `2.8 mm` | 2.2–4.0 mm | Flexible 4-finger collet wall thickness |
| `grip_tooth_h` | `0.18 mm` | 0.05–0.5 mm | Internal axial PVC grip ridge height (8 ridges per collet) |
| `collet_len` | `28.0 mm` | 22–36 mm | Length of each 4-finger PVC collet |
| `pipe_stop_t` | `4.0 mm` | 2.5–8.0 mm | Center internal pipe-stop thickness on `ReflectorHub` |
| `end_cap_t` | `6.0 mm` | 3.5–10.0 mm | Solid bulkhead thickness between PVC bore stop and cross-arm front face on `DirectorHub` |
| `nose_ext` | `25.0 mm` | 0–50 mm | Protective chamfered nose bumper extension ahead of `DirectorHub` cross-arm (`41 mm` ahead of director CL) |
| `saddle_z` | `-5.0 mm` | -8.0 to -4.8 mm | Downward Z offset of tape saddle below PVC axis for unobstructed 1-piece blade clearance |
| `arm_span` | `38.0 mm` | 34–55 mm | Compact cross-arm half-span (`76 mm` total width) |
| `blade_arc_w` | `25.4 mm` | 22–28 mm | Tape measure blade width along the curved arc (`1"` = `25.4 mm`) |
| `blade_clearance` | `0.7 mm` | 0.3–1.5 mm | Total chord clearance inside guide walls (`0.35 mm`/edge; derives `blade_channel_w ≈ 24.02 mm`) |
| `blade_guide_d` | `3.0 mm` | 2.0–5.0 mm | Blade guide wall depth below cross-arm apex |
| `arm_groove_w` | `6.2 mm` | 5.0–10.5 mm | Width of the 1 zip-tie groove per cross-arm |
| `stow_loop_h` | `8.0 mm` | 6.5–10 mm | Inner height of blade-tip stowage loops above cross-arm apex (`3.0 mm` retention gap above barrel crown) |
| `stow_loop_w` | `8.0 mm` | 6.5–11 mm | Axial width of blade-tip stowage loops |
| `guide_fillet` | `2.5 mm` | 1.5–3.5 mm | Root blend fillet where stowage loops meet cross-arms |
| `edge_chamfer` | `0.8 mm` | 0.4–1.2 mm | Light chamfer on outer blade-guide & stow-loop edges |
| `corner_chamfer` | `2.5 mm` | 1.5–4.0 mm | Outer top corner chamfer on stowage loops |
| `coax_od` | `6.3 mm` | 3.0–8.0 mm | Coax OD for top arched-overpass snap-in cable guide on `ReflectorHub` (RG-8X / Mini-8 ~6.15 mm) |

## Print Settings (Baked into `.3mf` for Bambu Lab X2D 0.4 mm PETG)

- **Settings:** **PETG** (or ASA), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shell layers, `30%` gyroid infill, `8 mm` outer-only brim.
- **Supports:** Both `ReflectorHub` and `DirectorHub` print upright (on the rear collet mouth / chamfered front nose tip) with **Auto Tree Supports (On Build Plate Only)** supporting the flat cross-arm underside (`28 mm` / `25 mm` above the build plate). The internal bores and `45°` pipe stop require **zero internal supports**.
