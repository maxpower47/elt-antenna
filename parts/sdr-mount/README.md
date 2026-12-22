# 3/4" PVC Boom SDR Dongle & Smartphone Mount (`SdrMount`)

A **1-piece, 100% 3D-printed, support-free, zero-metal** boom dock for running an **SDR-based direction-finding receiver** (USB SDR dongle + smartphone or compact display) directly on the **3/4" Schedule 40 PVC** (`26.67 mm` / `1.050"` OD) rear handle boom — as an alternative to the Quansheng UV-K1 handheld transceiver for live spectrum/waterfall visualization, fine RSSI/dB logging, and wideband (`121.5 MHz` / `243 MHz` / `406 MHz`) monitoring.

![SDR Dongle and Smartphone Boom Mount 4-View Preview](preview.png)

## Features

- **Symmetric Dual-Wishbone Smartphone / Display Cradle (`69–84 mm` Wide):**
  - Holds virtually any modern smartphone (bare or in a rugged case — iPhone, Pixel, Galaxy, or compact `5"` SBC display) **dead-centered over the PVC boom axis** for balanced one-handed sweeping.
  - **Low-Strain Compliant PETG Jaws:** Twin symmetric `1.75 mm`-thick horizontal-grain (`XY`-loop) wishbone leaf springs (`0.9%` strain at `78 mm`, `1.5%` peak strain at `84 mm`) deliver a firm `4–7 lbf` clamping grip with `5.0 mm` overhanging retaining lips (`14.5 mm` case-friendly slot height) — keeping the device captured even when rotating the Yagi `90°` to vertical polarization.
  - **Ergonomic Details:** Outward `+6.0 mm` thumb-release tabs on both jaws for quick one-handed loading, `45°`-ramped center button-relief recesses (`28 mm` wide) preventing accidental volume/power presses, open front & rear ends for unobstructed USB-C OTG / charging plugs, and an integrated **`14 × 3.2 mm` (`1/2"`) Velcro security strap tunnel** directly beneath the deck for rough-terrain drop insurance.
- **Integrated Ventilated USB SDR Dongle Bay (Under Deck):**
  - Sized for standard extruded-aluminum **RTL-SDR Blog V4 / V3** dongles (`27.0 × 13.0 × 69.0 mm` inside a `27.4 × 13.6 × 70.0 mm` bay; parameterizable in `sdr_mount.sc` for Airspy Mini or Nooelec NESDR SMArt).
  - **Integral Compliant PETG Spring Finger:** A `1.5 mm`-thick continuous-`XY` cantilevered spring rib molded inside the right bay wall grips the aluminum SDR case snugly (`0.9%` peak strain) with zero screws and zero rattle.
  - **Open Ends & Passive Cooling:** Open front (`+Y`, facing `RearHub`) for the SMA-Female coax jack, open rear (`-Y`, facing the phone's USB port) for the short USB-C OTG lead, plus a `45°`-diamond side airflow vent on the `-X` wall so warm SDR housings stay cool in continuous field use.
  - **Built-in Cable Strain-Relief Tunnels:** Dedicated front (`Y = 10 mm`) and rear (`Y = 60 mm`) `45°`-roofed zip-tie tunnels directly beneath the phone deck anchor both the BNC-to-SMA coax jumper and the USB-C OTG cable — eliminating connector wobble and intermittent USB disconnects while sweeping.
- **Tool-Free 3/4" PVC C-Clip + `360°` Zip-Tie Tunnels:**
  - Matches `RadioMount` and `CompassMount`: `215°` snap-on C-clip (`Ø26.92 mm` bore, `3.8 mm` wall, `45°` flared entry lips) with two recessed `45°`-flanked outer zip-tie grooves and `45°`-roofed pass-through tunnels (`46 mm` stance) locking the dock against boom rotation with standard `4.8 mm` (50 lb) nylon zip ties.

## SDR Direction-Finding Field Setup Guide

### 1. Recommended SDR Hardware & DF Apps

| Platform | Recommended Software | Best Use Case |
|---|---|---|
| **Android (USB-C OTG)** | **[SDR++](https://github.com/AlexandreRouma/SDRPlusPlus)** (Android APK), **RF Analyzer**, or **SDR Touch** | Live spectrum + waterfall right on the boom; easy discrimination of intermittent `121.5 MHz` sweeps, weak beacons, or adjacent-channel interference |
| **Linux / Raspberry Pi / SBC** | **[SDR++](https://github.com/AlexandreRouma/SDRPlusPlus)**, **GQRX**, or **`rtl_fm` / `rtl_power`** | Embedded headless or compact-display DF rig with CSV RSSI logging or synthesized audio pitch-to-signal-strength output |
| **iOS** | **SDR++** (client) via network/Wi-Fi to a pocket Pi running `rtl_tcp` / `sdrpp_server` | iOS restricts direct USB RTL-SDR drivers; pairing a pocket Pi Zero 2 W / Pi 4 in a pack bridges live I/Q over local Wi-Fi |

- **Recommended SDR dongles:** **RTL-SDR Blog V4** (metal shielded enclosure, built-in TCXO, strong VHF filtering, `~27 × 13 × 69 mm`), **Airspy Mini** (12-bit ADC for noticeably higher dynamic range near strong beacons — adjust `sdr_w = 21.5 mm`, `sdr_h = 10.5 mm`, `body_len = 58 mm` in `sdr_mount.sc`), or **Nooelec NESDR SMArt v5**.

### 2. Feedline Routing & Strong-Signal Attenuation

- **BNC-to-SMA jumper:** Keep your boom feedline terminated in **BNC-Male** and connect it to the SDR's front **SMA-Female** port using a short, flexible **`12"–18"` RG-316 (or RG-58) BNC-Female to SMA-Male pigtail** (never hang a rigid heavy adapter directly off the SDR's SMA jack). Anchor the jumper to `SdrMount`'s front cable zip-tie tunnel (`Y = 10 mm`) for strain relief.
- **Preventing front-end overload (Critical on 8-bit SDRs):** Turn **OFF** RTL AGC and Tuner AGC in your SDR app — AGC destroys directional bearing nulls! Start with manual RF gain around `25–35 dB` and step it down as you close in. When within `~100–300 m` of a strong beacon, an 8-bit RTL-SDR will saturate even at `0 dB` gain; snap an **inline BNC step or active offset attenuator** directly into the BNC joint to preserve razor-sharp nulls all the way to the transmitter.

### 3. Power & Battery Management

- **Current draw:** An RTL-SDR Blog V4 draws **`~250–300 mA @ 5 V`** (`1.3–1.5 W`) over USB OTG, which reduces a typical smartphone's continuous field runtime to roughly **`2.5–4 hours`** with high screen brightness.
- **Disable Bias-Tee:** Ensure the software **Bias-Tee (`+4.5 V`)** toggle stays **OFF** whenever connected directly to this Yagi — the `5.0"` hairpin match is a **DC short circuit** across the driven feedpoint, and enabling Bias-Tee will trip the SDR's overcurrent protection or overheat the bias inductor.
- **Extended searches:** For multi-hour missions, use a **USB-C OTG power-delivery Y-splitter** fed by a compact `5,000–10,000 mAh` USB power bank (velcro-strapped to the rear boom or carried in a jacket pocket via a shielded lead) and dim screen brightness / use a high-contrast dark waterfall theme.

### 4. RFI Shielding & Noise-Floor Hygiene (`121.5 MHz`)

Smartphones, OLED displays, DC-DC converters, and unshielded USB cables radiate broadband hash right across VHF (`118–150 MHz`). Follow this quick field checklist to keep your `121.5 MHz` noise floor clean:

1. **Airplane Mode ON:** Disable cellular, Wi-Fi, Bluetooth, and NFC during active searches (unless bridging to an SBC over Wi-Fi) — cellular transmitters and switching regulators create spurs and desense near VHF.
2. **Double-shielded, ferrite-choked USB OTG lead:** Use the shortest practical **braided-shield USB-C OTG cable** (`4"–6"` / `10–15 cm`, routed rearward away from `RearHub`) with a **Mix `#31` or `#43` clip-on ferrite core** snapped over the cable (loop the cable 2–3 turns through the core if it fits) right where it exits the SDR.
3. **Aluminum-shielded SDR only:** Prefer metal-cased SDRs (RTL-SDR Blog V4 / Airspy) over unshielded plastic DVB-T sticks; optionally apply a strip of **conductive `3M` copper or aluminum foil tape** across the flat underside of `SdrMount`'s phone deck (`Z = 37–42 mm`) as a passive shield plane between the phone PCB and the SDR bay.
4. **30-second Noise-Floor Sanity Check:** Tune `121.500 MHz` AM on a quiet channel with the Yagi pointed at open sky, note the noise floor (`dBFS`), then briefly lift the phone `12"` away from the SDR on a longer USB lead. If the noise floor drops by `> 3 dB`, add a second `#31/#43` ferrite bead on the USB lead and/or check for noisy power-bank switching regulators (some cheap USB battery banks emit strong VHF hash — test yours on the bench before relying on it in the field!).

## Overall Dimensions

- **Overall Envelope:** `84.5 × 73.2 × 70.0 mm` (`3.33" × 2.88" × 2.76"`)
- **Solid Volume:** `90.0 cm³` (`~55–60 g` printed in PETG at `25%` gyroid infill)

## Driving Parameters ([`sdr_mount.sc`](sdr_mount.sc))

| Parameter | Default | Range | Description |
|---|---|---|---|
| `pipe_od` | `26.67 mm` | `20 – 36 mm` | 3/4" Schedule 40 PVC pipe outer diameter (`1.050"`) |
| `clip_clear` | `0.25 mm` | `0.10 – 0.50 mm` | Snug radial clearance inside the C-clip bore |
| `clip_wall` | `3.8 mm` | `3.0 – 5.0 mm` | PVC C-clip radial wall thickness |
| `body_len` | `70.0 mm` | `56 – 90 mm` | Overall mount length along boom (`69 mm` RTL-SDR Blog V4) |
| `ziptie_w` | `5.5 mm` | `4.5 – 7.0 mm` | Boom zip-tie groove & tunnel width (`4.8 mm` ties) |
| `ziptie_d` | `1.1 mm` | `0.8 – 1.5 mm` | Outer boom zip-tie groove depth |
| `sdr_w` | `27.4 mm` | `20.0 – 34.0 mm` | USB SDR bay inner width (`27.0 mm` RTL-SDR V4; `21.5 mm` Airspy Mini) |
| `sdr_h` | `13.6 mm` | `10.0 – 18.0 mm` | USB SDR bay inner height (`13.0 mm` RTL-SDR V4; `10.5 mm` Airspy Mini) |
| `sdr_wall` | `3.8 mm` | `3.2 – 5.0 mm` | SDR bay outer side wall thickness |
| `phone_w_min` | `69.0 mm` | `58 – 78 mm` | Unloaded phone jaw spacing (grips `69–84 mm` smartphones & cases) |
| `phone_slot_h` | `14.5 mm` | `10.0 – 18.0 mm` | Inner vertical slot height for smartphone + rugged case |
| `spring_t` | `1.75 mm` | `1.5 – 2.2 mm` | Symmetric dual wishbone spring leaf thickness |
| `strap_w` | `14.0 mm` | `10.0 – 20.0 mm` | `1/2"` Velcro security strap tunnel width |
| `strap_h` | `3.2 mm` | `2.5 – 4.5 mm` | `1/2"` Velcro security strap tunnel height |

## Print Settings (Pre-Baked in [`sdr_mount.3mf`](sdr_mount.3mf))

[`sdr_mount.3mf`](sdr_mount.3mf) is pre-oriented standing on its flat front face at `Z = 0` (PVC boom axis vertical, giving continuous `XY` filament loops around the PVC C-clip, both symmetric phone wishbones, and the SDR bay spring finger!) and pre-baked for **Bambu Studio** (**Bambu Lab X2D**, `0.4 mm` nozzle, **Bambu PETG Basic**, Textured PEI Plate):

- **Supports:** **None** (`enable_support: 0`) — every zip-tie groove, tunnel roof, cooling vent, and button-relief recess is `≤ 45°`.
- **Material:** Plain **PETG** or **ASA** (do **not** use brittle PLA or stiff/RF-lossy PETG-CF so the wishbone springs, SDR spring finger, and C-clip flex cleanly).
- **Layer Height:** `0.20 mm`
- **Walls / Shells:** `4` wall loops, `5` top & `5` bottom layers
- **Infill:** `25%` gyroid
- **Brim:** `no_brim`

## Files

- [`sdr_mount.3mf`](sdr_mount.3mf) — Print-ready Bambu Studio 3MF (pre-oriented at `Z = 0` with baked PETG settings)
- [`sdr_mount.step`](sdr_mount.step) — STEP CAD exchange model
- [`sdr_mount.sc`](sdr_mount.sc) — Parametric SolidCraft source design (`0 DOF` on all sketches, `0` warnings/errors)
- [`preview.png`](preview.png) / [`cover_1.png`](cover_1.png) / [`cover_2.png`](cover_2.png) — Shaded engineering and studio views
