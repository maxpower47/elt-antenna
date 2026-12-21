# 3/4" PVC Boom Ergonomic Foregrip

A 1-piece, **100% 3D-printed, tool-free, support-free** stubby foregrip / hand-stop that snaps onto the **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) boom for comfortable two-handed sweeping and steadier null tracking during extended direction-finding searches.

![3/4" PVC Boom Foregrip 4-view preview](preview.png)

## Features

- **Ergonomic Contoured Stubby Grip (`74 mm` drop, `28 × 32 mm` ovalized shaft):**
  - Compact vertical/angled profile reduces wrist fatigue on long hikes and lets you steady the antenna smoothly against wind gusts without adding unnecessary bulk.
  - **Reversible 2-Way Ergonomics:**
    - **Standard (fluted face forward):** `3.0 mm` chamfered rear palm spine rests comfortably in the heel of the hand, three horizontal `1.8 mm` finger-traction V-flutes anchor your fingers, and the flared bottom pommel acts as a positive pinky stop.
    - **Reversed (angled sweep rearward):** Flip the foregrip `180°` along the boom to use the sloped thumb-web cradle and flared lip as a low-profile **angled hand-stop** for a C-clamp forward grip.
  - **`45°` Diamond Open-Truss Window:** Trims printed weight (`~52 g` at `30%` PETG) while doubling as a pass-through eyelet for a wrist lanyard or carabiner clip.
- **Tool-Free 3/4" PVC C-Clip + `360°` Captive Zip-Tie Channels:**
  - `215°` wrap C-clip (`3.80 mm` thick wall, `45°` flared entry lips) snaps cleanly onto **3/4" Schedule 40 PVC** (`26.67 mm` OD) anywhere along the exposed rear or front boom.
  - Two recessed `45°`-flanked outer zip-tie grooves (`5.5 mm` wide, `1.1 mm` deep) align directly with two internal `45°`-roofed pass-through tunnels (`Z = 13 mm` and `43 mm`), so two standard **`4.8 mm` (50 lb) nylon zip ties** lock the foregrip solidly against twisting or sliding.
- **Clears the Folded Boom Automatically:**
  - Because the `145°` C-clip mouth opens straight **upward** over the boom (`+6.99 mm` above PVC centerline — well below the `13.34 mm` top of the pipe), mounting `Foregrip` underneath the exposed rear boom leaves full clearance (`> 10 mm`) for the front boom to fold `180°` flat on top and snap into `FoldClip`.

## Field Placement Tips

- **Recommended spot (two-handed balance):** Snap `Foregrip` onto the **exposed rear PVC boom** (`~4"–8"` ahead of `ReflectorHub`, depending on your arm reach) with the grip hanging downward (`-Y`). Hold `FoldingHandle` with your rear hand while keeping your front hand relaxed on `Foregrip` to hold crisp vertical/horizontal polarization during slow `360°` sweeps.
- **Quick horizontal/vertical polarization flip:** The generous `3.0 mm` rear palm chamfers and `2.0 mm` front edge chamfers feel comfortable both upright (horizontal polarization) and rolled `90°` onto the side (vertical polarization).
- **Optional non-slip install:** Snap the C-clip onto the PVC, slide it to your preferred balance point, and cinch two `4.8 mm` zip ties through the side tunnels and outer grooves (trim tails flush).

## Overall Dimensions

- **Overall Envelope:** `34.5 × 98.3 × 56.0 mm` (`1.36" × 3.87" × 2.20"`)
- **Grip Drop Below PVC Underside:** `74.0 mm` (`2.91"`)
- **Grip Cross-Section:** `28.0 mm` wide × `32.0 mm` front-to-back (`R8.0 mm` rounded pommel, `+4.5 mm` bottom hand-stop flare)
- **Solid Volume:** `84.5 cm³` (`~50–55 g` printed in PETG at `30%` gyroid infill)

## Driving Parameters ([`foregrip.sc`](foregrip.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial snap-fit clearance inside the C-clip bore |
| `clip_wall` | `3.80 mm` | `3.0 – 5.0 mm` | PVC C-clip radial wall thickness |
| `clip_len` | `56.0 mm` | `46 – 70 mm` | Axial C-clip length along boom (houses dual zip-tie grooves) |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Recessed zip-tie groove & pass-through tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Recessed outer zip-tie groove depth |
| `grip_drop` | `74.0 mm` | `58 – 95 mm` | Ergonomic stubby foregrip drop below PVC C-clip underside |
| `grip_w` | `28.0 mm` | `24 – 34 mm` | Side-to-side palm grip width |
| `grip_depth` | `32.0 mm` | `26 – 38 mm` | Main contoured grip front-to-back depth |
| `pommel_flare` | `4.5 mm` | `2.0 – 7.0 mm` | Bottom hand-stop pommel flare |

## Print Settings (Pre-Baked in [`foregrip.3mf`](foregrip.3mf))

[`foregrip.3mf`](foregrip.3mf) is pre-oriented standing on its flat rear face at `Z = 0` (PVC boom axis vertical, giving continuous `XY` perimeter loops around both the 3/4" PVC C-clip and the grip body for maximum clamping and bending strength) and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every zip-tie groove, peaked tunnel roof, palm chamfer, and diamond truss window is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (recommended for outdoor durability and springy C-clip snap retention; avoid brittle PLA or stiff PETG-CF on the snap-fit C-clip).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `30%` gyroid
- **Brim:** `no_brim` (wide flat `Z = 0` footprint sits rock-solid on Textured PEI)

## Files

- [`foregrip.3mf`](foregrip.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`foregrip.step`](foregrip.step) — STEP CAD exchange model
- [`foregrip.sc`](foregrip.sc) — Parametric SolidCraft source design
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
