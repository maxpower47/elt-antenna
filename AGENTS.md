# AGENTS.md — ELT Antenna CAD & Slicer Guide

This repository contains parametric 3D-printable CAD parts (designed in **SolidCraft**) for a 121.5 MHz ELT direction-finding tape-measure Yagi antenna.

---

## 1. Hardware & Design Standards

- **Boom:** 3/4" Schedule 40 PVC pipe (`26.67 mm` / `1.050"` OD).
- **Antenna elements:** 1" steel tape measure blades, mounted **horizontally** along the boom. Driven element blades are separated by a `0.5"` (`12.7 mm`) insulating center divider.
- **Radio:** Quansheng UV-K1 (`1 1/16"` wide belt clip, `3/8"` hooked tip), mounted flat on top along the horizontal boom.
- **Hardware philosophy:** Keep parts **100% 3D-printed and tool-free** whenever practical (snap-on C-clips, captive zip-tie channels/pinch clamps, printed snap-fit hinge pins and sliding locks). Avoid metal bolts/screws unless the user asks for them.
- **Printability:** Design every part to print **without supports**, oriented flat at `Z = 0` in its exported `.3mf`.
- **Documentation hygiene:** Keep all repo files, READMEs, and commits free of organization-specific references, personal platform links, and changelog/prior-version prose.

---

## 2. Common Mechanical & Printability Characteristics

Follow these shared geometric standards across all new and updated parts so parts look cohesive, assemble reliably, and print cleanly without supports:

### Zip-Tie Channels & Captive Pass-Through Tunnels
- **Standard zip tie:** `4.8 mm` (50 lb) black UV-resistant nylon cable ties → **`5.5–5.8 mm`** flat channel seat width, **`1.1–1.2 mm`** groove depth.
- **`45°` sloped groove flanks (required):** Always slope both the upper and lower flanks of circumferential outer zip-tie grooves at **`45°`** (`r_out - ziptie_d` → `r_out`). Never leave square `90°` horizontal overhang ledges on zip-tie channels.
- **Captive pass-through tunnels** (e.g., `FoldClip`, `ExtensionFoldClip`, `ExtensionStowClip`, `RadioMount`): Use a **6-point symmetric `45°` hexagonal cross-section** (flat inner seat at `r_out - ziptie_d`, `45°` A-frame top peak and `45°` V-bottom centered near `r_out`, flat outer tunnel wall at `r_out + 1.4 mm`). This ensures *both* the exposed outer grooves and the enclosed bridge tunnel stay `≤ 45°` and 100% support-free.
- **Unobstructed `360°` clearance:** Keep gussets and ribs clear of recessed zip-tie grooves (cap gusset heights where needed, e.g., `min(web_gap, 6.2 mm)` on `MolleMount`).

### 3/4" Schedule 40 PVC Pipe Interfaces (`26.67 mm` / `1.050"` OD)
- **Snap-on C-clips** (`RadioMount`, `MolleMount`, `CompassMount`, `ExtensionStowClip`):
  - Radial bore clearance: **`0.25–0.30 mm`** for snug snap-on mounts (`0.50 mm` for free-rotating pivots like `FoldClip`/`ExtensionFoldClip`).
  - Wall & wrap: **`3.6–4.2 mm`** radial wall, **`215°–238°`** wrap, **`45°` flared entry lips**, and **`1.2–1.4 mm` rounded jaw tips**.
  - Print orientation: Always orient with the pipe bore along `Z` (`Z = 0` flat face) so continuous `XY` extruded perimeters carry the snap-open bending stress.
- **4-finger zip-tie PVC collets** (`RearHub`, `ReflectorHub`, `DirectorHub`, `QuickReleaseDirectorHub`, `ExtensionCoupler`, `HandleBase`):
  - **`Ø35.0 mm`** main barrel (`4.0 mm` wall), **`2.8 mm`** flexible 4-finger collet wall, **`0.35 mm`** diametral slip clearance, **8 internal axial PVC grip ridges (`0.18 mm`)**, dual `45°`-flanked outer zip-tie grooves, **`45°` self-supporting internal pipe stops**, and thin `1.0 × 1.2 mm` sacrificial breakaway tie-bridges across mouth and mid-collet slits.

### Element Hubs & 1" Tape-Measure Blade Interfaces
- **Hub commonality:** Match `ReflectorHub` / `DirectorHub` — curved `Ø35.0 mm` cross-arm (`76 mm` span, arc-calibrated `24.02 mm` 1" blade channel), **5 curved transverse grip ribs**, open-notched `6.2 mm` blade zip-tie grooves, and standardized **top blade-tip stowage loops** (`3.0 mm` clear gap / `8.0 mm` inner loop height).
- **Folded steel tape clamps (`BandClip`):** Use **closed `360°` continuous-perimeter sleeves** printed upright at `Z = 0` so the opposing `()` transverse curves of a `180°`-folded blade self-lock against the closed loop instead of prying open a C-jaw.

### FDM Printability & DFM Rules
- **Overhangs (`≤ 45°`):** Keep all groove flanks, internal pipe stops, gussets, and retention-bump hold shoulders `≤ 45°`. Use **`45°` teardrop roofs** on horizontal cross-pin bores.
- **Concave internal entry funnels:** On tight concave internal bores (like `BandClip`), use steeper **`60°` (`30°` from vertical, e.g., `1.2 × 2.1 mm`)** entry chamfers instead of `45°` so Layers 2–5 don't chord-cut in PETG at `0.20 mm` layers.
- **No square-ended horizontal surface grooves on vertical walls:** Use **full-height vertical flutes/ribs** instead of mid-height horizontal grip grooves so the slicer's Z-seam never jumps onto a sharp overhanging groove corner mid-print.
- **Bed contact at `Z = 0`:** Never double-chamfer thin walls at `Z = 0` down to a single perimeter line; keep outer `Z = 0` rims crisp/flat on tall brackets and enable `brim_type: outer_only` on tall, narrow, or slotted parts.
- **Horizontal-grain printed shear pins** (`HingePin`, `PivotPin`, `QuickReleasePin`): Shave one flat side to print horizontally at `Z = 0` (`100%` `zig-zag` infill + `10` wall loops), with split conical bullet-nose barbs and a `Ø4.0 mm` paracord tether eyelet where practical.
- **RF neutrality:** Avoid metal fasteners and warn against carbon-fiber filaments (`PETG-CF`) on feedpoint housings (`RearHub`, `FeedCover`), tape-tip sleeves (`BandClip`), and flexing snap-fit parts.

---

## 3. Repository Structure

```text
elt-antenna/
├── AGENTS.md                         # This guide
├── README.md                         # Top-level project overview
├── boom_diagram.png                  # Boom, spacing, and element cut diagram
├── feedpoint_wiring.png              # Driven feedpoint & 5.0" hairpin wiring diagram
├── vna_121_5_mhz.png                 # Measured 3-el vs. 4-el NanoVNA sweep (121.5 / 121.775 MHz)
├── all_parts_plate.3mf               # Single-plate Bambu Studio 3MF with all core parts
├── accessories_plate.3mf             # Single-plate Bambu Studio 3MF with optional accessories
├── parts/
│   └── <part-name>/
│       ├── <part_name>.sc            # Parametric SolidCraft source
│       ├── <part_name>.3mf           # Print-ready Bambu Studio 3MF (baked settings)
│       ├── <part_name>.step          # STEP CAD export
│       ├── preview.png               # 4-view shaded technical preview
│       ├── cover_1.png               # 1200x900 borderless studio cover (front iso)
│       ├── cover_2.png               # 1200x900 borderless studio cover (rear/alt iso)
│       └── README.md                 # Part features, driving parameters, print settings
└── scripts/
    ├── bake_bambu_3mf.py             # Bakes Bambu Studio X2D PETG settings into 3MFs
    ├── generate_airband_chart.py     # Generates vna_121_5_mhz.png
    ├── generate_boom_diagram.py      # Generates boom_diagram.png
    ├── generate_dual_band_chart.py   # Generates parts/band-clips/dual_band_tuning.png
    ├── generate_feedpoint_diagram.py # Generates feedpoint_wiring.png
    ├── print_profiles.json           # Declarative global & per-object 3MF settings
    └── profiles/
        └── bambu_x2d_04_petg.json    # Base Bambu Studio X2D 0.4 mm PETG template
```

---

## 4. SolidCraft CAD Workflow

- Load the `solidcraft-modeling` and `solidcraft-checking` skills before creating or modifying `.sc` files.
- Ensure every sketch is **0 DOF**, every feature has **0 warnings/errors**, and parameter sweeps pass across reasonable ranges before exporting.
- SolidCraft's headless MCP restricts file I/O to its per-session `/tmp/solidcraft-mcp-...` directory. Copy files between that staging folder and this workspace.
- **Never save over a `.sc` file** after creating temporary `Hero*` drawing sheets for studio cover renders (`1200×900`, `2:1` scale, cropped borderless).
- **Multi-body `.3mf` exports:** SolidCraft places all bodies overlapping at `(0, 0, 0)` in multi-body 3MF exports. Always translate bodies into non-overlapping XY positions at `Z = 0` (≥ 10 mm gap) before baking slicer settings.

---

## 5. Baking Slicer Settings into `.3mf` Files (Bambu Studio)

- **Target printer:** **Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, **Textured PEI Plate** (`256 × 256 mm` bed), Bambu Studio `02.08.02.61`.
- **Standard settings:** `0.20 mm` layer height, `4` wall loops, `5` top & bottom shell layers, `gyroid` infill (`25%` light mounts, `30%` structural hubs/hinges), `brim_type: outer_only` on tall/slotted collet parts (keeps brim out of internal slits & dovetails), `auto_brim` on short mounts, `enable_support: 1` (`tree(auto)`, `support_on_build_plate_only: 1`) on plates containing `RearHub`.
- **100% infill parts (e.g. `HingePin`):** Always pair `100%` infill with `sparse_infill_pattern: "zig-zag"` (Bambu Studio's internal key for Rectilinear — `"rectilinear"` triggers a replacement popup and `"gyroid"` isn't supported at `100%`) plus high `wall_loops` (e.g. `10`) for continuous longitudinal grain.

**Always bake `.3mf` files after exporting from SolidCraft:**

1. Add or update the file's entry (global settings + any per-object overrides) in `scripts/print_profiles.json`.
2. Run:
   ```bash
   python3 scripts/bake_bambu_3mf.py --all
   ```
   *(Or bake a single ad-hoc file with `python3 scripts/bake_bambu_3mf.py <file.3mf> --infill 25% --walls 4`.)*
3. `bake_bambu_3mf.py` is **idempotent** — it reads both raw SolidCraft `.3mf` files and previously baked Bambu `.3mf` files, centers the plate on the `256 × 256 mm` bed at `Z = 0`, populates `different_settings_to_system` (required so Bambu Studio applies global overrides instead of resetting them to the base system preset), and writes `Metadata/project_settings.config`, `Metadata/model_settings.config` (including per-object overrides), `Metadata/slice_info.config`, and `Metadata/plate_1.json`.
