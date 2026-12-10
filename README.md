# 121.5 MHz ELT Direction-Finding Tape Measure Yagi

3D-printed parametric parts (modeled in [SolidCraft](https://github.com/bherbruck/solidcraft)) for a homemade 121.5 MHz tape measure Yagi directional antenna built on a **3/4" Schedule 40 PVC** boom (`26.67 mm` / `1.050"` OD) for Civil Air Patrol ELT beacon direction finding.

## Repository Structure

Each printed component lives in its own self-contained folder under `parts/`:

```text
parts/
└── <part-name>/
    ├── README.md        # Dimensions, driving parameters, and print notes
    ├── <part>.sc        # SolidCraft parametric source design
    ├── <part>.3mf       # Print-ready mesh (pre-oriented on print face at Z = 0)
    ├── <part>.step      # STEP CAD exchange file
    └── preview.png      # Multi-view shaded engineering preview
```

## Parts

| [Driven Element Hub & Hinge v3](parts/driven-hinge-hub/) | [Reflector & Director Hubs](parts/element-hubs/) | [Folding 45° DF Handle](parts/folding-handle/) |
| :---: | :---: | :---: |
| [![Driven Element Hub & Hinge v3](parts/driven-hinge-hub/cover_1.png)](parts/driven-hinge-hub/) | [![Reflector & Director Hubs](parts/element-hubs/cover_1.png)](parts/element-hubs/) | [![Folding 45° DF Handle](parts/folding-handle/cover_1.png)](parts/folding-handle/) |
| **[Folded Boom Retention Clip](parts/fold-clip/)** | **[3/4" PVC Boom Radio Mount](parts/radio-mount/)** | **[MOLLE Backpack Carrier Clip](parts/molle-mount/)** |
| [![Folded Boom Retention Clip](parts/fold-clip/cover_1.png)](parts/fold-clip/) | [![3/4" PVC Boom Radio Mount](parts/radio-mount/cover_1.png)](parts/radio-mount/) | [![MOLLE Backpack Carrier Clip](parts/molle-mount/cover_1.png)](parts/molle-mount/) |
| **[Baseplate Compass Mount](parts/compass-mount/)** | | |
| [![Baseplate Compass Mount](parts/compass-mount/cover_1.png)](parts/compass-mount/) | | |

| Part | Description | Status |
|---|---|---|
| [radio-mount](parts/radio-mount/) | Standalone tool-free snap-on 3/4" PVC C-clip with captive zip-tie channels and universal flat-on-top HT belt-clip dock (slides freely along the rear handle PVC pipe for ideal balance) | Ready to print |
| [driven-hinge-hub](parts/driven-hinge-hub/) | 3/4" PVC-cross-style driven element hub (`0.5"` center divider, blade stowage loops, RG-8X strain relief, molded hairpin match clips & snap-on `FeedCover` shielding solder joints + hairpin) and 100% 3D-printed effortless 185°-folding boom hinge with 1-piece heavy-wall closed-`360°` helical-cam bayonet `LockCollar` (integral curved cantilever snap-arm) & horizontal snap-barb pin | Ready to print |
| [element-hubs](parts/element-hubs/) | Compact `76 mm` 3/4" PVC reflector (double-socket tee with self-supporting internal pipe stop & top arched-overpass RG-8X coax guide above the blade stowage zone) and director (single-socket end hub with `25 mm` chamfered ground-rest nose bumper) hubs for single-piece 1" tape measure blades with offset unobstructed curved saddle, 5 grip ribs, zip-tie grooves & matching top stowage loops | Ready to print |
| [fold-clip](parts/fold-clip/) | 1-piece support-free 90°-rotating retention clip that zip-ties loosely to one boom pipe and swings up to snap-capture the folded second pipe (`0.50"–0.57"` gap compliant, captive curved zip-tie tunnel) | Ready to print |
| [folding-handle](parts/folding-handle/) | 100% support-free compact folding 45° ergonomic DF handle with `50 mm` 4-finger PVC collet, flared flat chamfered pommel, and captive sliding deadbolt locking both deployed (`45°`) and folded flat (`0°`) under the rear pipe | Ready to print |
| [molle-mount](parts/molle-mount/) | 1-piece support-free 3/4" PVC snap-on backpack MOLLE/PALS carrier with dual `1.5"`-pitch top-entry slats (engages 2 full `1"` PALS rows), `45°` anti-bounce retention bumps, dual recessed zip-tie grooves, and a `Ø5.5 mm` paracord/shock-cord eyelet | Ready to print |
| [compass-mount](parts/compass-mount/) | 1-piece zero-metal, support-free elevated baseplate compass dock with compact `46 mm` PVC foot (clears folded `DirectorHub` ahead of `ReflectorHub`) + `45°` swept `84 mm` cantilevered deck supporting the heavy rotating bezel above `ReflectorHub`'s coax arch (`54–62 mm` Silva/Suunto baseplates via datum L-rail + wishbone spring clamp & thumb-release tab) | Ready to print |

## Print Plates

- **[all_parts_plate.3mf](all_parts_plate.3mf)** — Core 9 antenna parts (`RearHub`, `FrontHinge`, `LockCollar`, `FeedCover`, `HingePin`, `RadioMount`, `ReflectorHub`, `DirectorHub`, and `FoldClip`) arranged non-overlapping on one `256 × 256 mm` Bambu Studio X2D PETG plate at `Z = 0` with per-object slicer overrides.
- **[parts/folding-handle/folding_handle_all.3mf](parts/folding-handle/folding_handle_all.3mf)** — All 4 `folding-handle` parts (`HandleBase`, `HandleGrip`, `GripLatch`, `PivotPin`) arranged on one **100% support-free** Bambu Studio X2D PETG plate at `Z = 0`.

## Boom Assembly & 3/4" PVC Pipe Cut List

Calculated directly from each hub's internal pipe-stop coordinates for **`19.5"` (`495.3 mm`) center-to-center element spacing** (Reflector ↔ Driven = `19.5"`, Driven ↔ Director = `19.5"`), assuming `ReflectorHub` is mounted with its flat `90°` internal pipe-stop side (`+Y`, tapered front blade guide cheek) facing **forward** toward the driven hub:

```text
  [Handle] === (ReflectorHub) ====== Rear Boom ====== (RearHub | Hinge | FrontHinge) ==== Front Boom ==== (DirectorHub)
                     | <----------- 19.5" (495.3 mm) ----------> | <------------- 19.5" (495.3 mm) -------------> |
```

| PVC Pipe Section | Cut Length (mm) | Cut Length (in) | Exact Socket Seating (Each End) | Exposed PVC |
|---|---|---|---|---|
| **Rear Boom** (`ReflectorHub` → `RearHub`) | **`553.8 mm`** | **`21 13/16"`** (`21.80"`) | `43.5 mm` (`1.71"`) into `ReflectorHub` front flat stop + `106.5 mm` (`4.19"`) through `RearHub` (`60.5 mm` past driven CL) | `403.8 mm` (`15 7/8"`) |
| **Front Boom** (`FrontHinge` → `DirectorHub`) | **`427.8 mm`** | **`16 13/16"`** (`16.84"`) | `64.0 mm` (`2.52"`) into `FrontHinge` stop (`77.5 mm` ahead of driven CL) + `55.5 mm` (`2.19"`) into `DirectorHub` (`10.0 mm` past director CL) | `308.3 mm` (`12 1/8"`) |
| **Rear Handle** (behind `ReflectorHub`) | **`254–305 mm`** | **`10"–12"`** *(preference)* | `38.2 mm` (`1.50"`) into `ReflectorHub` rear `45°` internal cone stop | `~8.5"–10.5"` |

### Notes & Custom Spacing Formulas
- **Total 3/4" Sch 40 PVC needed:** `~49"–51"` (`~1.25–1.30 m`) — cuts easily from one standard 5 ft or 10 ft stick.
- **If `ReflectorHub` is flipped 180°** (coax guide facing rearward toward the handle): the rear boom seats against the `45°` cone stop instead of the flat stop (`3.8 mm` earlier), so cut the **Rear Boom** to **`550.0 mm` (`21 5/8"`)**.
- **For any other center-to-center element spacing $S$ (in mm):**
  - $\text{Rear Boom} = S + 58.5\text{ mm}$ (`S + 2.304"`) *(standard orientation; or $S + 54.7\text{ mm}$ if `ReflectorHub` is flipped)*
  - $\text{Front Boom} = S - 67.5\text{ mm}$ (`S - 2.657"`)
- **Assembled & folded lengths (at `19.5"` spacing):** `42 3/8"` (`1076 mm`) from director protective nose tip (`41 mm` / `1.6"` past director CL) to reflector rear collet (plus handle); when folded 180° up at the hinge, the `18.4"` (`467 mm`) front boom tucks cleanly inside the `24.0"` (`609 mm`) rear boom.

## General Printing Notes

- **Material:** Plain **PETG** or **ASA** is recommended for outdoor field durability, RF transparency at `121.5 MHz`, and springy C-clip/snap-fit retention.
- **Using PETG-CF:** Carbon-fiber PETG works great for rigid parts (`FrontHinge`, `ReflectorHub`, `DirectorHub`, `HandleBase`, `HandleGrip`), but avoid it on **`RearHub` & `FeedCover`** (chopped carbon fibers are a lossy dielectric at VHF and can detune the `0.5"` feedpoint/hairpin match) and on flexing snap parts (**`LockCollar`, `HingePin`, `FoldClip`, `RadioMount`, `MolleMount`, `CompassMount`, `GripLatch`, `PivotPin`**).
- **Pre-oriented & baked `.3mf` files:** Every `.3mf` is pre-oriented on its flat print face at `Z = 0` and pre-baked with Bambu Lab X2D `0.4 mm` PETG slicer settings (layer height, walls, infill, supports, and per-object overrides).
