# Radio Mount (3/4" PVC Boom Belt-Clip Dock)

Universal flat-on-top handheld radio mount for a horizontal **3/4" Schedule 40 PVC** antenna boom (`26.67 mm` / `1.050"` OD), sized for a **Quansheng UV-K1** belt clip (ideal for one-handed viewing of **[F4HWN Fusion](https://github.com/armel/uv-k1-k5v3-firmware-custom)**'s **[Sig Finder](https://github.com/armel/uv-k1-k5v3-firmware-custom/wiki/App-Sig-Finder)** app while sweeping) and compatible with most standard HT belt clips.

![Radio Mount 4-View Preview](preview.png)

## Files

- `radio_mount.sc` — Parametric SolidCraft design
- `radio_mount.3mf` — Print-ready mesh (pre-oriented standing on its flat end face at `Z = 0`)
- `radio_mount.step` — STEP CAD export

## Key Features

- **Tool-free snap-on C-clip:** `26.90 mm` bore (`26.67 mm` OD + `0.23 mm` clearance), `4.0 mm` wall, `225°` wrap (`135°` bottom opening) with `1.8 mm` rounded inner lead-in lips.
- **Captive zip-tie channels:** Two `5.5 mm` wide grooves (`1.6 mm` deep, 45° chamfered walls) with internal curved pass-through tunnels under the dock shoulders, recessed below the belt-clip tunnel floor to lock the mount against rotation on the boom without metal hardware.
- **Universal belt-clip dock:** `30.0 mm` wide × `12.0 mm` tall clip tunnel under a central `24.0 mm × 4.0 mm` bridge bar (fits `1 1/16"` wide clips and `3/8"` hooked tips), flanked by full-length (`56.0 mm × 39.0 mm`) support rails and open front/rear bays so the clip latches securely facing either direction.

## Driving Parameters

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | 20–40 mm | 3/4" Sch 40 PVC pipe OD (`1.050"`) |
| `pipe_clearance` | `0.23 mm` | 0.0–1.0 mm | Diametral clearance for snap-on fit |
| `clip_wall` | `4.0 mm` | 3.2–6.5 mm | C-clip collar wall thickness |
| `clip_open_angle` | `135 deg` | 100–165 deg | Bottom opening angle (smaller = tighter snap) |
| `body_len` | `56 mm` | 48–80 mm | Overall length along boom |
| `clip_slot_w` | `30 mm` | 20–38 mm | Belt-clip tunnel inner width |
| `clip_slot_h` | `12.0 mm` | 5.5–16.0 mm | Vertical clearance under bridge bar |
| `bar_len` | `24 mm` | 16–30 mm | Central bridge bar length along boom |
| `bar_thick` | `4.0 mm` | 3.0–6.0 mm | Bridge bar thickness |
| `rail_wall` | `4.5 mm` | 3.5–7.0 mm | Side support rail width |
| `ziptie_w` | `5.5 mm` | 3.5–8.0 mm | Zip-tie channel seat width (4.8 mm / 50 lb ties) |
| `ziptie_d` | `1.6 mm` | 1.0–2.2 mm | Outer zip-tie groove depth |
| `ziptie_slot_h` | `2.4 mm` | 1.8–3.2 mm | Radial height of zip-tie pass-through tunnel |

## Print Settings (Baked into `.3mf` for Bambu Lab X2D 0.4 mm PETG)

- **Orientation:** Standing on its flat end face (`Z = 0` to `56.0 mm`, already oriented in `radio_mount.3mf`) so continuous perimeters wrap around the C-clip arms.
- **Supports:** None required (45° chamfered zip-tie grooves, straight bridge across clip tunnel).
- **Settings:** **PETG** (or ASA), `0.20 mm` layer height, `4` wall loops, `5` top/bottom shells, `25%` gyroid infill, auto brim.
