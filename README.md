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

| Part | Description | Status |
|---|---|---|
| [radio-mount](parts/radio-mount/) | Tool-free snap-on 3/4" PVC C-clip with captive zip-tie channels and universal flat-on-top HT belt-clip dock (sized for Quansheng UV-K1 and similar HTs) | Ready to print |

## General Printing Notes

- **Material:** PETG or ASA recommended for outdoor field durability and clip spring retention (PLA also works for indoor/test prints).
- **Pre-oriented 3MFs:** Every `.3mf` is exported with SolidCraft's print face laid flat at `Z = 0` for optimal layer-line strength and support-free printing.
