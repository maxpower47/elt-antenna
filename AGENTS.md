# AGENTS.md — ELT Antenna CAD & Publishing Guide

This repository contains parametric 3D-printable CAD parts (designed in **SolidCraft**) for a 121.5 MHz Civil Air Patrol ELT direction-finding tape-measure Yagi antenna.

---

## 1. Hardware & Design Standards

- **Boom:** 3/4" Schedule 40 PVC pipe (`26.67 mm` / `1.050"` OD).
- **Antenna elements:** 1" steel tape measure blades, mounted **horizontally** along the boom. Driven element blades are separated by a `0.5"` (`12.7 mm`) insulating center divider.
- **Radio:** Quansheng UV-K1 (`1 1/16"` wide belt clip, `3/8"` hooked tip), mounted flat on top along the horizontal boom.
- **Hardware philosophy:** Keep parts **100% 3D-printed and tool-free** whenever practical (snap-on C-clips, captive zip-tie channels/pinch clamps, printed snap-fit hinge pins and sliding locks). Avoid metal bolts/screws unless the user asks for them.
- **Printability:** Design every part to print **without supports**, oriented flat at `Z = 0` in its exported `.3mf`.

---

## 2. Repository Structure

```text
elt-antenna/
├── AGENTS.md                         # This guide
├── README.md                         # Top-level project overview
├── all_parts_plate.3mf               # Single-plate Bambu Studio 3MF with all parts
├── parts/
│   └── <part-name>/
│       ├── <part_name>.sc            # Parametric SolidCraft source
│       ├── <part_name>.3mf           # Print-ready Bambu Studio 3MF (baked settings)
│       ├── <part_name>.step          # STEP CAD export
│       ├── preview.png               # 4-view shaded technical preview
│       ├── cover_1.png               # 1200x900 borderless studio cover (front iso)
│       ├── cover_2.png               # 1200x900 borderless studio cover (rear/alt iso)
│       ├── README.md                 # Part features, driving parameters, print settings
│       └── thingport.json            # Thingport upload/update manifest
└── scripts/
    ├── bake_bambu_3mf.py             # Bakes Bambu Studio X2D PETG settings into 3MFs
    ├── print_profiles.json           # Declarative global & per-object 3MF settings
    ├── profiles/
    │   └── bambu_x2d_04_petg.json    # Base Bambu Studio X2D 0.4 mm PETG template
    └── upload_to_thingport.py        # Thingport MCP uploader & updater
```

---

## 3. SolidCraft CAD Workflow

- Load the `solidcraft-modeling` and `solidcraft-checking` skills before creating or modifying `.sc` files.
- Ensure every sketch is **0 DOF**, every feature has **0 warnings/errors**, and parameter sweeps pass across reasonable ranges before exporting.
- SolidCraft's headless MCP restricts file I/O to its per-session `/tmp/solidcraft-mcp-...` directory. Copy files between that staging folder and this workspace.
- **Never save over a `.sc` file** after creating temporary `Hero*` drawing sheets for studio cover renders (`1200×900`, `2:1` scale, cropped borderless).
- **Multi-body `.3mf` exports:** SolidCraft places all bodies overlapping at `(0, 0, 0)` in multi-body 3MF exports. Always translate bodies into non-overlapping XY positions at `Z = 0` (≥ 10 mm gap) before baking slicer settings.

---

## 4. Baking Slicer Settings into `.3mf` Files (Bambu Studio)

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

---

## 5. Publishing & Updating on Thingport

- **Instance:** `https://thingport.maxpower47.duckdns.org` (MCP Streamable HTTP endpoint: `/api/mcp`).
- **Default category:** `Electronics` (`category_id: "cmwkumokl002111vl4voxf8eh"`).
- **Existing tags to reuse:** `Radio`, `Hamradio`, `Amatureradio`, `Ht`, `Mount`, `Holder`, `Clip`, `Pvc`, `Yagi`, `Elt`, `Cap`, `Nosupports`, `Petg`.

### Why we use `scripts/upload_to_thingport.py`
Thingport's file/image MCP tools (`upload_model`, `add_model_files`, `edit_model_images`) only accept inline **base64** payloads (up to 24 MB per call), not local file paths. **Do not** stream multi-megabyte base64 strings through LLM tool calls, and **never** read the user's MCP configuration files to extract tokens. Instead:

1. Create/update `parts/<part-name>/thingport.json`, studio cover images (`cover_1.png`, `cover_2.png`), and `README.md` (relative image links in `README.md` are stripped automatically by the script).
2. Always verify locally first with `--dry-run`:
   ```bash
   python3 scripts/upload_to_thingport.py parts/<part-name> --dry-run
   ```
3. Give the user the exact command to run with their `THINGPORT_TOKEN`:

```bash
# First upload (creates model and writes model_id back into thingport.json):
THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/<part-name>

# Full update (auto-detected once model_id is in thingport.json — updates metadata + all files):
THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/<part-name>

# Replace a single file (e.g. after re-baking slicer settings into a .3mf):
THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/<part-name> --files <file.3mf>

# Update metadata only (title, description, tags, category):
THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/<part-name> --metadata-only

# Also replace gallery images during update:
THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/<part-name> --images
```

4. After the user runs the script, verify the live listing using the read-only Thingport MCP tools (`get_model`, `list_model_files`, `list_model_images`).

### Plate Replacement Note
Thingport does not allow removing a model's only remaining plate, and auto-numbers colliding plate names. In update mode, `upload_to_thingport.py` renames each replaced plate to `_replacing_<name>` first, uploads the new file via `add_model_files`, and deletes the renamed copy afterward (falling back to delete-then-add if >1 plate exists and `rename_model_file` isn't enabled on the token).
