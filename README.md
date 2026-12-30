# 121.5 MHz ELT Direction-Finding Tape-Measure Yagi

100% 3D-printed, tool-free parametric CAD parts (modeled in [SolidCraft](https://github.com/bherbruck/solidcraft)) for a folding 3-element **121.5 MHz** tape-measure Yagi directional antenna built on **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) for ELT beacon direction finding, search-and-rescue training, and amateur radio foxhunting.

**Highlights:**
- **Zero metal fasteners:** Every hub, hinge, locking collar, feedpoint cover, handle, and mount uses printed snap-fits, 4-finger zip-tie collets, and standard `4.8 mm` (50 lb) nylon zip ties.
- **Designed around the Quansheng UV-K1 + F4HWN Fusion:** `RadioMount` docks a **Quansheng UV-K1** flat along the boom right in your line of sight for one-handed sweeping with **[F4HWN Fusion](https://github.com/armel/uv-k1-k5v3-firmware-custom)** firmware's **[Sig Finder](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** direction-finding app.
- **Packs flat for field carry:** Folds `180°` at the driven hub down to `~24"` (`61 cm`) long, stows all 6 steel tape-measure blades into integrated top loops, and slides straight onto backpack MOLLE webbing.
- **Print-ready & fully parametric:** Every `.3mf` is pre-oriented at `Z = 0` and pre-baked for **Bambu Studio (X2D, `0.4 mm` PETG)**, with `.step` CAD and parametric `.sc` source files included for easy customization.

---

## Parts Overview

### Core Antenna Parts (Required)

| [Driven Element Hub & Hinge](parts/driven-hinge-hub/) | [Reflector & Director Hubs](parts/element-hubs/) |
| :---: | :---: |
| [![Driven Element Hub & Hinge](parts/driven-hinge-hub/cover_1.png)](parts/driven-hinge-hub/) | [![Reflector & Director Hubs](parts/element-hubs/cover_1.png)](parts/element-hubs/) |
| **[Folded Boom Retention Clip](parts/fold-clip/)** | **[3/4" PVC Boom Radio Mount](parts/radio-mount/)** |
| [![Folded Boom Retention Clip](parts/fold-clip/cover_1.png)](parts/fold-clip/) | [![3/4" PVC Boom Radio Mount](parts/radio-mount/cover_1.png)](parts/radio-mount/) |

### Optional Field Accessories

| [Folding 45° DF Handle](parts/folding-handle/) | [MOLLE Backpack Carrier Clip](parts/molle-mount/) | [Baseplate Compass Mount](parts/compass-mount/) |
| :---: | :---: | :---: |
| [![Folding 45° DF Handle](parts/folding-handle/cover_1.png)](parts/folding-handle/) | [![MOLLE Backpack Carrier Clip](parts/molle-mount/cover_1.png)](parts/molle-mount/) | [![Baseplate Compass Mount](parts/compass-mount/cover_1.png)](parts/compass-mount/) |
| **[Dual-Band Keeper Clips](parts/band-clips/)** | **[Quick-Release Director Extension](parts/director-extension/)** | |
| [![Dual-Band Keeper Clips](parts/band-clips/cover_1.png)](parts/band-clips/) | [![Quick-Release Director Extension](parts/director-extension/cover_1.png)](parts/director-extension/) | |

### Part Details

| Part | Group | Description |
|---|---|---|
| [driven-hinge-hub](parts/driven-hinge-hub/) | **Core** | 3/4" PVC driven element hub (`0.5"` insulating divider, top blade stowage loops, RG-8X strain relief, molded hairpin match clips, snap-on `FeedCover`) and 100% printed 185°-folding boom hinge with heavy-wall closed-`360°` helical-cam bayonet `LockCollar` (cantilever snap-arm) & horizontal snap-barb `HingePin` |
| [element-hubs](parts/element-hubs/) | **Core** | Compact `76 mm` `ReflectorHub` (through-boom double-socket tee with self-supporting internal pipe stop & top arched-overpass RG-8X coax guide) and `DirectorHub` (single-socket end cap with `25 mm` ground-rest nose bumper) for single-piece 1" tape blades |
| [fold-clip](parts/fold-clip/) | **Core** | 1-piece support-free 90°-rotating retention clip that zip-ties loosely to the rear boom and swings up to snap-capture the folded front boom (`0.50"–0.57"` gap compliant) |
| [radio-mount](parts/radio-mount/) | **Core** | Standalone snap-on 3/4" PVC C-clip with captive zip-tie channels and universal flat-on-top HT belt-clip dock (sized for Quansheng UV-K1 and standard HT clips; slides freely along the rear handle pipe for ideal balance) |
| [folding-handle](parts/folding-handle/) | **Optional** | 100% support-free ergonomic folding 45° pistol grip (`50 mm` 4-finger PVC collet, seamless single-loft clevis, flared pommel, and horizontal-grain click-detent `GripLatch` locking both deployed at `45°` and folded flat at `0°` under the rear pipe) |
| [molle-mount](parts/molle-mount/) | **Optional** | 1-piece support-free 3/4" PVC snap-on backpack MOLLE/PALS carrier with slim `17 mm` staggered-lead-in slats (`14 mm` offset, `1.5"` PALS pitch, 2 full rows), inward-ramped shoehorn wedge tips, `11 mm` flared webbing channel, low-drag asymmetric anti-bounce bumps, dual zip-tie grooves, and a `Ø5.5 mm` shock-cord eyelet |
| [compass-mount](parts/compass-mount/) | **Optional** | 1-piece zero-metal, support-free elevated baseplate compass dock (`46 mm` PVC foot clearing folded `DirectorHub` + `45°` swept `84 mm` deck supporting the rotating bezel above `ReflectorHub`'s coax arch; fits `54–62 mm` Silva/Suunto baseplates) |
| [band-clips](parts/band-clips/) | **Optional** | 100% support-free dual-band VHF comms kit: `6×` captive closed-loop `360°` contoured sliding `BandClip` sleeves that park inboard against the hubs on `121.5 MHz` and slide outward to self-lock `180°` folded tape tips for `140–151 MHz` VHF comms (no separate boom caddy needed) |
| [director-extension](parts/director-extension/) | **Optional** | 6-part tool-free quick-release front coupling & carry kit (`QuickReleaseDirectorHub`, keyed `ExtensionCoupler`, protective `NoseEndCap`, horizontal-grain tethered `QuickReleasePin`, dual-position `ExtensionFoldClip` clearing the UV-K1 radio when folded with the extension installed, and parallel `ExtensionStowClip` to snap the detached extension along the rear boom) to convert the 3-element Yagi into a higher-gain 4-element Yagi in 5 seconds |

---

## Target Radio & Firmware: Quansheng UV-K1 + F4HWN Fusion

This antenna and its boom-mounted `RadioMount` were designed around the **Quansheng UV-K1** handheld transceiver running **[F4HWN Fusion](https://github.com/armel/uv-k1-k5v3-firmware-custom)** custom firmware and its **[Sig Finder (Signal Finder)](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** app — turning an inexpensive HT into a dedicated, one-handed `121.5 MHz` direction-finding setup.

### Why the Quansheng UV-K1
- **On-boom ergonomics:** `RadioMount` is sized around the UV-K1's belt clip (`1 1/16"` wide, `3/8"` hooked tip) and mounts the radio **flat on top of the rear handle PVC pipe** so the screen faces straight up while sweeping. Because `RadioMount` is separate from `FoldingHandle`, you can slide and rotate it along the rear pipe for comfortable balance and glare-free reading. *(It also fits most other standard HT belt clips.)*
- **Antenna connector (BNC recommended):** Terminate your RG-8X feedline with a **BNC-Male** connector and put a compact, flush-base **SMA-Female to BNC-Female adapter** on the UV-K1's **SMA-Male** jack. A quarter-turn BNC connection makes field setup/teardown fast, protects the radio's SMA threads from repeated wear, and lets you swap radios, connect a NanoVNA, or drop in an inline BNC step/offset attenuator in seconds.

### F4HWN Fusion Firmware & Sig Finder App
The **[F4HWN Fusion](https://github.com/armel/uv-k1-k5v3-firmware-custom)** firmware (for the Quansheng UV-K1 / UV-K5 V3) turns the radio into a purpose-built DF receiver via its **[Sig Finder](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** overlay app (launched with `F + 7` after tuning `121.5 MHz` AM on the receive VFO):
- **Relative dB-below-peak tracking (`FOLLOW` & `SWEEP` modes):** Displays decibels below the strongest recent level — use **SWEEP** mode to hold the peak while taking a fixed-position bearing, or **FOLLOW** mode with a selectable decay rate (`0.5–4 dB/s`) while walking in on a signal.
- **Automatic attenuation:** Dynamically steps down receiver gain before a strong beacon saturates the receiver and releases it as the signal weakens.
- **ELT swept-tone detection:** Automatically recognizes the characteristic downward-swept audio tone of `121.5 MHz` / `243 MHz` emergency homing beacons, with selectable proximity-beep or listen audio modes.
- **Flashing & app management:** Flash **F4HWN Fusion** and install **Sig Finder** onto the UV-K1's external flash directly from a browser using **[UV Studio](https://armel.github.io/uvstudio)** and a standard 2-pin Kenwood/Baofeng-style USB programming cable. See the **[Sig Finder Wiki Documentation](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** for full setup instructions and keymaps.

---

## Bill of Materials (Hardware to Buy)

| Item | Qty / Spec | Notes |
|---|---|---|
| **3/4" Schedule 40 PVC Pipe** | `1×` 5 ft stick (`1.050"` / `26.67 mm` OD) | Cuts all 3 boom sections (`~49"–51"` total) |
| **1" Steel Tape Measure** | `1×` 16–25 ft tape (`25.4 mm` blade) | Standard curved blade (`129"` / `10.75 ft` used total) |
| **Black UV-Resistant Zip Ties** | `~20–24×` **`4.8 mm` (50 lb)**, `8"` or `11"` | `10` for PVC collets, `8` for tape blades, `1` for `FoldClip`, `2–6` for optional mounts |
| **RG-8X (Mini-8) Coax + BNC-Male** | `~3.5–4 ft` (`~6.15 mm` OD) + `1×` **BNC-Male** connector | Fits the `6.3 mm` strain-relief clips on `RearHub` & `ReflectorHub`; quarter-turn BNC makes quick field connect/disconnect easy |
| **SMA-Female to BNC-Female Adapter** | `1×` compact / flush-base adapter | Threads onto the UV-K1's SMA-Male jack so the BNC feedline (or an inline BNC attenuator / VNA) connects cleanly without wearing out the radio's SMA threads |
| **Hairpin Match Wire** | `5"` (`127 mm`) of **`14–16 AWG`** insulated copper wire (`~3 mm` OD) | Solid or stranded; snaps into `RearHub`'s molded underside clips |
| **Electrical Tape or Heat-Shrink** *(optional)* | Short strips | Extra protection over the trimmed steel blade ends |

### Tools Needed
- **Cutting & prep:** PVC cutter or hacksaw, tin snips, flush cutters (for zip-tie tails and collet breakaway bridges), sandpaper or small file
- **Soldering:** Soldering iron and rosin-core solder
- **Testing *(optional)*:** VNA (e.g., NanoVNA) for bench SWR verification

---

## Ready-to-Print Plates & Slicer Settings

You can print the entire deluxe kit in **two `256 × 256 mm` plates** (or print any individual part from `parts/<part-name>/`):

| Plate File | Included Bodies | Supports? | Est. PETG |
|---|---|---|---|
| **[all_parts_plate.3mf](all_parts_plate.3mf)** | All **9 core parts**: `RearHub`, `FrontHinge`, `LockCollar`, `FeedCover`, `HingePin`, `ReflectorHub`, `DirectorHub`, `FoldClip`, `RadioMount` | Tree (build plate only) on `RearHub`, `LockCollar`, `ReflectorHub`, `DirectorHub`; **none** on the other 5 | `~360–440 g` |
| **[accessories_plate.3mf](accessories_plate.3mf)** | All **6 optional accessory parts**: `HandleBase`, `HandleGrip`, `GripLatch`, `PivotPin`, `MolleMount`, `CompassMount` | **100% Support-Free** (`enable_support: 0`) | `~240–295 g` |
| [parts/folding-handle/folding_handle_all.3mf](parts/folding-handle/folding_handle_all.3mf) | Just the 4 `folding-handle` parts (`HandleBase`, `HandleGrip`, `GripLatch`, `PivotPin`) | **100% Support-Free** | `~135–165 g` |
| [parts/director-extension/director_extension_all.3mf](parts/director-extension/director_extension_all.3mf) | Optional 6-part **4-element extension kit**: `QuickReleaseDirectorHub`, `ExtensionCoupler`, `NoseEndCap`, `QuickReleasePin`, `ExtensionFoldClip`, `ExtensionStowClip` | Tree (build plate only) on `QuickReleaseDirectorHub`; **none** on the other 5 | `~175–215 g` |

### Printing Notes (Bambu Studio & Other Slicers)
- **Material:** Plain **PETG** or **ASA** is recommended for outdoor durability, RF transparency at `121.5 MHz`, and springy snap-fit retention. Avoid PLA (brittle snap clips, softens in hot vehicles).
- **Using PETG-CF:** Works well on rigid parts (`FrontHinge`, `ReflectorHub`, `DirectorHub`, `HandleBase`, `HandleGrip`), but **avoid carbon-fiber filament on `RearHub` & `FeedCover`** (chopped carbon fibers are RF-lossy at VHF and can detune the feedpoint/hairpin match) and on flexing snap parts (**`LockCollar`, `HingePin`, `FoldClip`, `RadioMount`, `MolleMount`, `CompassMount`, `BandClip`, `GripLatch`, `PivotPin`**).
- **Using PrusaSlicer / OrcaSlicer / Cura or another Bambu printer:** Every `.3mf` is pre-oriented at `Z = 0` with **Bambu Lab X2D (`0.4 mm` PETG)** settings baked in. In other slicers (or for P1S/X1C/A1), import geometry from the `.3mf` (or `.step`) and apply:
  - **Layer height:** `0.20 mm` | **Walls:** `4` loops | **Top/Bottom shells:** `5` layers
  - **Infill:** `30%` gyroid on structural hubs/handle/MOLLE (`25%` gyroid on `FeedCover`, `RadioMount`, `CompassMount`); **`100%` rectilinear (`zig-zag`)** on **`HingePin` (`10` walls)**, **`PivotPin` (`10` walls)**, and **`GripLatch` (`6` walls)**
  - **Supports:** **Tree (build plate only)** on **`RearHub`, `LockCollar`, `ReflectorHub`, `DirectorHub`** — **NO supports** on all other parts
  - **Brim:** `8 mm` **outer-only brim** on tall/slotted collet parts (keeps brim out of internal slits, latch channels, and detent slots)

---

## 3/4" PVC Boom Cut List (`19.5"` Element Spacing)

Calculated directly from each hub's internal pipe-stop coordinates for **`19.5"` (`495.3 mm`, `~0.20 λ`) center-to-center element spacing**, assuming `ReflectorHub` is mounted with its flat `90°` internal pipe-stop side (`+Y`, tapered front blade guide cheek) facing **forward** toward `RearHub`:

![121.5 MHz ELT Yagi Boom and Element Cut Diagram](boom_diagram.png)

| PVC Pipe Section | Cut Length (mm) | Cut Length (in) | Exact Socket Seating (Each End) | Exposed PVC |
|---|---|---|---|---|
| **Rear Boom** (`ReflectorHub` → `RearHub`) | **`553.8 mm`** | **`21 13/16"`** (`21.80"`) | `43.5 mm` (`1.71"`) into `ReflectorHub` front flat stop + `106.5 mm` (`4.19"`) through `RearHub` (`60.5 mm` past driven CL) | `403.8 mm` (`15 7/8"`) |
| **Front Boom** (`FrontHinge` → `DirectorHub`) | **`427.8 mm`** | **`16 13/16"`** (`16.84"`) | `64.0 mm` (`2.52"`) into `FrontHinge` stop (`77.5 mm` ahead of driven CL) + `55.5 mm` (`2.19"`) into `DirectorHub` (`10.0 mm` past director CL) | `308.3 mm` (`12 1/8"`) |
| **Rear Handle** (`HandleBase` → `ReflectorHub`) | **`254–305 mm`** | **`10"–12"`** *(preference)* | `38.2 mm` (`1.50"`) into `ReflectorHub` rear stop + `50.0 mm` (`1.97"`) into `HandleBase` | `~6.5"–8.5"` *(for sliding `RadioMount`)* |
| **Director Extension** *(optional 4-el, `ExtensionCoupler` → 2nd `DirectorHub`)* | **`445.3 mm`** | **`17 1/2"`** (`17.53"`) | `48.0 mm` (`1.89"`) into `ExtensionCoupler` stop + `55.5 mm` (`2.19"`) into 2nd `DirectorHub` (`10.0 mm` past D2 CL) | `341.8 mm` (`13 7/16"`) |

- **If `ReflectorHub` is flipped 180°** (coax arch facing rearward toward the handle): cut the **Rear Boom** to **`550.0 mm` (`21 5/8"`)**.
- **Custom spacing formulas (spacing $S$ in mm):** $\text{Rear Boom} = S + 58.5\text{ mm}$ (or $S + 54.7\text{ mm}$ if `ReflectorHub` is flipped); $\text{Front Boom} = S - 67.5\text{ mm}$; $\text{Extension PVC} = S - 50.0\text{ mm}$.
- **Assembled & folded lengths:** `42 3/8"` (`1076 mm`) tip-to-reflector-collet in 3-element mode (`61 7/8"` / `1571 mm` with the 4-element extension attached, plus rear handle). Folded `180°` at the hinge in 3-element mode, the `18.4"` (`467 mm`) front boom tucks cleanly inside the `24.0"` (`609 mm`) rear boom, leaving a **`52.5 mm` (`2.07"`)** clear exposed PVC zone right ahead of `ReflectorHub` for `CompassMount`; the detached `~20.4"` extension stows beside the rear boom in `ExtensionStowClip`, or stays attached and folds clear over the UV-K1 radio via `ExtensionFoldClip` (see [parts/director-extension/](parts/director-extension/)).

---

## 121.5 MHz Tape-Measure Element Cut List & Wiring

These exact element and hairpin dimensions were **built and verified with a VNA (NanoVNA)** on `121.5 MHz` using `19.5"` (`495.3 mm`) center-to-center element spacing and `RearHub`'s `0.5"` (`12.7 mm`) center divider:

| Element | Pieces | Cut Length | Notes |
|---|---|---|---|
| **Reflector** | `1` continuous blade | **`45.75"`** (`45 3/4"` / `1162 mm`) | Centered in `ReflectorHub` underside saddle, curved side up, secured with 2 zip ties |
| **Driven Element** | `2` halves | **`21.5"` each** (`21 1/2"` / `546 mm` × 2) | `43.5"` (`1105 mm`) tip-to-tip across `RearHub`'s `0.5"` (`12.7 mm`) center divider; 2 zip ties per side |
| **Director (D1)** | `1` continuous blade | **`40.25"`** (`40 1/4"` / `1022 mm`) | Centered in `DirectorHub` (or `QuickReleaseDirectorHub`) underside saddle, curved side up, secured with 2 zip ties |
| **2nd Director (D2)** *(optional 4-el)* | `1` continuous blade | **`38.0"`** (`965 mm`) | Centered in 2nd `DirectorHub` at `+19.5"` ahead of D1 (see [parts/director-extension/](parts/director-extension/)); VNA-verified alongside the unchanged `5.0"` hairpin |
| **Hairpin Match** | `1` wire loop (`14–16 AWG`) | **`5.0"`** (`127 mm`) | Snaps cleanly into `RearHub`'s molded underside clips; verified resonant on `121.5 MHz` with a NanoVNA |

### Dual-Band VHF Comms Fold-Back (`140–151 MHz`, Optional `BandClip`)

With 6 captive [`BandClip`](parts/band-clips/) sleeves on the blades (keeping the `19.5"` boom and `5.0"` hairpin unchanged), folding the tips `180°` to **`15.5"` Reflector / `14.5"` Driven / `13.5"` Director** (measured from each hub exit to the outer fold crest) was verified on a **NanoVNA-H4** at **`1.60:1` min SWR (`145.9 MHz`, `95%` TX power delivered)** with **`< 2.0:1`** across `142.3–148.4 MHz` (`6.1 MHz` bandwidth) and **`≤ 2.63:1`** across `140.0–150.5 MHz`. See [parts/band-clips/README.md](parts/band-clips/README.md) for the full fold diagram and measured VSWR plot.

### RF Performance & Measured NanoVNA-H4 Results (`121.500` & `121.775 MHz`)

![Measured NanoVNA-H4 Sweeps: 121.5 MHz ELT and 121.775 MHz Training](vna_121_5_mhz.png)

Gain, beamwidth, and F/B are modeled in free space via Method of Moments on the exact element lengths and `19.5"` (`0.201 λ`) spacing above (`a_eq ≈ 6.5–7.0 mm`); VSWR and transfer efficiency are **measured directly on a NanoVNA-H4** with the unchanged **`5.0"` hairpin match** (and all 6 PETG `BandClip` sleeves parked inboard):

| Metric | 3-Element Base (`0.40 λ` boom) | 4-Element Extension (`0.60 λ` boom, `D2 = 38.0"`) | Change |
|---|---:|---:|---:|
| **Measured VSWR @ `121.500 MHz`** *(ELT distress)* | **`1.20:1`** (`99.1%` / `0.04 dB`) | **`1.68:1`** (`93.6%` / `0.29 dB`) | `+0.25 dB` mismatch |
| **Measured VSWR @ `121.775 MHz`** *(ELT training)* | **`1.20:1`** (`99.2%` / `0.04 dB`) | **`1.85:1`** (`91.1%` / `0.40 dB`) | `+0.36 dB` mismatch |
| **Measured Minimum Dip** | **`1.19:1`** @ `121.71 MHz` (`2.1 MHz` `< 1.5:1`) | **`1.13:1`** @ `120.21 MHz` | Shifted `-1.5 MHz` |
| **Modeled Forward Gain** *(free space)* | **`8.2 dBi`** (`6.0 dBd`) | **`9.2 dBi`** (`7.0 dBd`) | **`+1.0 dB`** (`~+0.7 dB` net) |
| **E-Plane `-3 dB` Beamwidth** *(plane of elements)* | **`62.4°`** | **`58.7°`** | **`-3.7°`** (`~6%` narrower) |
| **H-Plane `-3 dB` Beamwidth** *(perp. to elements)* | **`95.5°`** | **`82.3°`** | **`-13.2°`** (`~14%` narrower) |
| **Front-to-Back (F/B) Ratio** | **`~12.5 dB`** | **`~8.8–9.0 dB`** | `-3.5 dB` |

*Tip:* When holding the elements **vertical** for a vertically polarized beacon, your horizontal sweeping plane is the **H-plane** (`95.5° → 82.3°`), making the 4-element beam noticeably sharper during walk-ins while deep side nulls remain at `±90°`. Leaving all 6 PETG `BandClip` sleeves parked inboard against the hubs causes zero detuning at `121.500` or `121.775 MHz`.

> [!CAUTION]
> **Receive-Only Frequency:** `121.5 MHz` is the international aviation distress frequency — **never transmit with a radio on `121.5 MHz`**. If you want to verify tuning on your own build, sweep it on the bench with a milliwatt **VNA (e.g., NanoVNA)** or test receive null/front-to-back performance on a local aviation ATIS/AWOS or authorized practice beacon.

### Feedpoint & Hairpin Wiring Summary

![Driven Element Feedpoint and 5.0" Hairpin Match Wiring Diagram](feedpoint_wiring.png)

1. **Prep the blades:** Use tin snips to **trim the sharp corners off all 6 outer tape-measure ends** so they're far less likely to snag gear or nick fingers (optionally wrap the tips with electrical tape or heat-shrink as well). On the two **inner driven ends**, sand off `~1/2"` of paint down to bright bare steel and pre-tin both pads with rosin-core solder.
2. **Solder coax & hairpin:** Snap RG-8X coax into `RearHub`'s rear strain-relief clip. Solder the **coax center conductor** to one driven blade and the **braided shield** to the other blade across the `0.5"` divider. Solder the **`5"` hairpin match wire** across those same two pads (bridging the `0.5"` gap).
3. **Route & cover:** Press both hairpin legs into `RearHub`'s molded underside side C-clips and hook the loop apex into the front J-hook (keep it in a smooth, gentle U — don't tightly double it back on itself). Snap `FeedCover` straight up onto `RearHub` until both wings click over the barrel.

---

## Quick-Start Assembly Checklist

1. **Print & clean:** Print [all_parts_plate.3mf](all_parts_plate.3mf) (and [accessories_plate.3mf](accessories_plate.3mf) if desired). Remove tree supports from `RearHub`, `LockCollar`, `ReflectorHub`, and `DirectorHub`, and **use flush cutters to snip the thin `1.0 × 1.2 mm` sacrificial breakaway tie-bridges** across every 4-finger collet slit.
2. **Assemble the boom hinge (before inserting front PVC):** Slide `LockCollar` onto `FrontHinge` from its **front collet end**, mate `FrontHinge` between `RearHub`'s outer knuckles, pinch `HingePin`'s split bullet-nose prongs, and push straight through until the barbs snap open. Verify `+20°` CW twist locks with a crisp snap-arm click.
3. **Assemble the PVC boom:** Seat the cut Rear Boom, Front Boom, and Rear Handle pipes fully to each hub's internal stop, align all blade saddles parallel in the same plane, and cinch two `4.8 mm` zip ties into every collet groove.
4. **Install elements & coax:** Strap the Reflector, Driven halves, and Director blades curved-side-up with `4.8 mm` zip ties; solder the coax + hairpin match; route RG-8X through `ReflectorHub`'s top arched overpass back to your radio; snap on `FeedCover`.
5. **Attach retention & accessories:**
   - Zip-tie `FoldClip` lightly onto the rear boom (just snug enough for smooth thumb-rotation drag) to capture the folded front boom.
   - Install `FoldingHandle`: drop `GripLatch` straight down into `HandleGrip`'s open-top rear T-slot, slide it down to UNLOCKED, pin `HandleBase` with `PivotPin`, and zip-tie `HandleBase` to the end of the rear handle pipe.
   - Clip `RadioMount` onto the exposed rear handle pipe ahead of `HandleBase` (slide/rotate for comfortable S-meter viewing), snap `MolleMount` onto the rear boom if carrying on a pack, and mount `CompassMount` in the `52.5 mm` clear zone just ahead of `ReflectorHub`.
6. **Field Pre-Check:**
   - Test fold/unfold (`180°` boom hinge + `FoldClip` + `FoldingHandle` `0°`/`45°` deadbolt + tape-blade stowage loops).
   - **Compass deviation check:** Before relying on on-boom bearings for triangulation, compare on-boom vs. arm's-length bearings at N, E, S, and W to verify the steel reflector blade and HT speaker magnet aren't pulling your compass needle (see [parts/compass-mount/README.md](parts/compass-mount/README.md)).
   - Launch F4HWN Fusion's **[Sig Finder](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** app (`F + 7`) on the UV-K1 and verify front-to-back ratio, automatic attenuation, and sharp null on a local VHF aviation ATIS/AWOS or authorized practice beacon.

---

## Repository Structure

```text
elt-antenna/
├── README.md                 # Complete build, cut-list, and field guide
├── boom_diagram.png          # Boom, spacing, and element cut diagram
├── feedpoint_wiring.png      # Driven feedpoint & 5.0" hairpin wiring diagram
├── vna_121_5_mhz.png         # Measured 3-el vs. 4-el NanoVNA sweep (121.5 / 121.775 MHz)
├── LICENSE                   # CC BY-SA 4.0 license
├── all_parts_plate.3mf       # Single-plate 3MF with all 9 core antenna parts
├── accessories_plate.3mf     # Single-plate support-free 3MF with all 6 accessories
├── parts/
│   └── <part-name>/
│       ├── README.md         # Features, driving parameters, assembly & print settings
│       ├── <part>.sc         # Parametric SolidCraft source design
│       ├── <part>.3mf        # Pre-oriented, pre-baked Bambu Studio 3MF
│       ├── <part>.step       # STEP CAD exchange file
│       └── preview.png       # Multi-view shaded engineering preview
└── scripts/
    ├── bake_bambu_3mf.py     # Bakes Bambu Studio X2D PETG settings into 3MFs
    ├── generate_airband_chart.py # Generates vna_121_5_mhz.png
    ├── generate_boom_diagram.py # Generates boom_diagram.png
    ├── generate_dual_band_chart.py # Generates parts/band-clips/dual_band_tuning.png
    ├── generate_feedpoint_diagram.py # Generates feedpoint_wiring.png
    └── print_profiles.json   # Declarative global & per-object 3MF settings
```

## License

Licensed under **[CC BY-SA 4.0](LICENSE)** — free for search-and-rescue teams, aviation safety volunteers, and amateur radio builders to print, adapt, and share with attribution.
