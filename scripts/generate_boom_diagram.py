#!/usr/bin/env python3
"""Generate crisp, supersampled technical boom & element cut diagram (boom_diagram.png)."""

from __future__ import annotations
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# 2x supersampling for razor-sharp anti-aliased lines and typography
S = 2
W, H = 1800 * S, 960 * S

FONT_DIR = Path("/usr/share/fonts/truetype/ubuntu")
FONT_BOLD = str(FONT_DIR / "Ubuntu-B.ttf")
FONT_MED = str(FONT_DIR / "Ubuntu-M.ttf")
FONT_REG = str(FONT_DIR / "Ubuntu-R.ttf")
FONT_MONO = str(FONT_DIR / "UbuntuMono-B.ttf")

# Palette (light card background that reads cleanly in both GitHub Light & Dark modes)
BG = (255, 255, 255)
CARD_BORDER = (226, 232, 240)
GRID_FAINT = (241, 245, 249)
TEXT_DARK = (15, 23, 42)
TEXT_MUTED = (71, 85, 105)
CAP_BLUE = (29, 78, 216)
CAP_BLUE_LIGHT = (219, 234, 254)
CAP_BLUE_DARK = (30, 58, 138)
PVC_FILL = (226, 232, 240)
PVC_STROKE = (100, 116, 139)
PVC_DIM = (51, 65, 85)
TAPE_FILL = (253, 224, 71)
TAPE_STROKE = (180, 83, 9)
TAPE_TEXT = (146, 64, 14)
HINGE_RED = (220, 38, 38)
COAX_DARK = (30, 41, 59)
OPT_TEAL = (13, 148, 136)
OPT_TEAL_LIGHT = (204, 251, 241)
DIVIDER_ORANGE = (234, 88, 12)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size * S)


def draw_dashed_line(draw: ImageDraw.ImageDraw, p0, p1, fill, width, dash=10, gap=8):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    dist = (dx * dx + dy * dy) ** 0.5
    if dist < 1e-6:
        return
    ux, uy = dx / dist, dy / dist
    d = 0.0
    while d < dist:
        d_end = min(d + dash * S, dist)
        draw.line(
            [(x0 + ux * d, y0 + uy * d), (x0 + ux * d_end, y0 + uy * d_end)],
            fill=fill,
            width=max(1, int(round(width * S))),
        )
        d += (dash + gap) * S


def draw_arrow_head(draw: ImageDraw.ImageDraw, tip, direction, color, size=10):
    tx, ty = tip
    dx, dy = direction
    mag = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / mag, dy / mag
    px, py = -uy, ux
    L = size * S
    W_half = size * 0.48 * S
    pts = [
        (tx, ty),
        (tx - ux * L + px * W_half, ty - uy * L + py * W_half),
        (tx - ux * L - px * W_half, ty - uy * L - py * W_half),
    ]
    draw.polygon(pts, fill=color)


def draw_dim_h(draw: ImageDraw.ImageDraw, x0, x1, y, label, sublabel=None, color=CAP_BLUE_DARK, ext_from_y=None):
    # Extension lines
    if ext_from_y is not None:
        ext_dir = 1 if y > ext_from_y else -1
        for x in (x0, x1):
            draw.line([(x, ext_from_y), (x, y + ext_dir * 8 * S)], fill=(148, 163, 184), width=int(1.2 * S))
    # Main dimension line
    draw.line([(x0 + 6 * S, y), (x1 - 6 * S, y)], fill=color, width=2 * S)
    draw_arrow_head(draw, (x0, y), (-1, 0), color, size=10)
    draw_arrow_head(draw, (x1, y), (1, 0), color, size=10)

    # Centered label pill
    f_main = font(FONT_BOLD, 19)
    f_sub = font(FONT_REG, 14)
    mx = (x0 + x1) / 2
    tb = draw.textbbox((0, 0), label, font=f_main)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pad_x, pad_y = 10 * S, 4 * S
    draw.rounded_rectangle(
        [mx - tw / 2 - pad_x, y - th / 2 - pad_y, mx + tw / 2 + pad_x, y + th / 2 + pad_y],
        radius=6 * S,
        fill=BG,
        outline=CARD_BORDER,
        width=int(1.5 * S),
    )
    draw.text((mx - tw / 2, y - th / 2 - tb[1]), label, font=f_main, fill=color)
    if sublabel:
        sb = draw.textbbox((0, 0), sublabel, font=f_sub)
        sw = sb[2] - sb[0]
        draw.text((mx - sw / 2, y + th / 2 + 8 * S), sublabel, font=f_sub, fill=TEXT_MUTED)


def draw_dim_v(
    draw: ImageDraw.ImageDraw,
    x,
    y0,
    y1,
    label,
    sublabel=None,
    color=TAPE_TEXT,
    side="right",
    label_y=None,
):
    draw.line([(x, y0 + 6 * S), (x, y1 - 6 * S)], fill=color, width=2 * S)
    draw_arrow_head(draw, (x, y0), (0, -1), color, size=9)
    draw_arrow_head(draw, (x, y1), (0, 1), color, size=9)
    # Ticks
    draw.line([(x - 8 * S, y0), (x + 8 * S, y0)], fill=color, width=int(1.5 * S))
    draw.line([(x - 8 * S, y1), (x + 8 * S, y1)], fill=color, width=int(1.5 * S))

    f_main = font(FONT_BOLD, 18)
    f_sub = font(FONT_REG, 14)
    my = label_y if label_y is not None else (y0 + y1) / 2
    tb = draw.textbbox((0, 0), label, font=f_main)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    sw, sh = 0, 0
    sb = None
    if sublabel:
        sb = draw.textbbox((0, 0), sublabel, font=f_sub)
        sw, sh = sb[2] - sb[0], sb[3] - sb[1]
    box_w = max(tw, sw)
    ty = my - th / 2 - (10 * S if sublabel else 0)
    if side == "right":
        bx0 = x + 14 * S
        tx_main = bx0
        tx_sub = bx0
    else:
        bx0 = x - 14 * S - box_w
        tx_main = x - 14 * S - tw
        tx_sub = x - 14 * S - sw
    # White backing so label never clashes with grid or lines
    draw.rounded_rectangle(
        [bx0 - 6 * S, ty - 4 * S, bx0 + box_w + 6 * S, ty + th + (sh + 10 * S if sublabel else 4 * S)],
        radius=5 * S,
        fill=BG,
    )
    draw.text((tx_main, ty - tb[1]), label, font=f_main, fill=color)
    if sublabel and sb is not None:
        draw.text((tx_sub, ty + th + 6 * S - sb[1]), sublabel, font=f_sub, fill=TEXT_MUTED)


def draw_blade(draw: ImageDraw.ImageDraw, cx, y0, y1, w_px):
    """Draw a 1" steel tape-measure blade with trimmed chamfered outer corners."""
    hw = w_px / 2
    ch = 5 * S
    pts = [
        (cx - hw + ch, y0),
        (cx + hw - ch, y0),
        (cx + hw, y0 + ch),
        (cx + hw, y1 - ch),
        (cx + hw - ch, y1),
        (cx - hw + ch, y1),
        (cx - hw, y1 - ch),
        (cx - hw, y0 + ch),
    ]
    draw.polygon(pts, fill=TAPE_FILL, outline=TAPE_STROKE)
    draw.line(pts + [pts[0]], fill=TAPE_STROKE, width=2 * S)
    # Subtle graduation ticks along one edge
    step = 18 * S
    y = y0 + 14 * S
    idx = 0
    while y < y1 - 14 * S:
        tlen = (hw * 0.65) if (idx % 2 == 0) else (hw * 0.38)
        draw.line([(cx - hw + 1 * S, y), (cx - hw + tlen, y)], fill=(217, 119, 6), width=int(1.2 * S))
        y += step
        idx += 1


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Subtle outer card border
    draw.rounded_rectangle(
        [16 * S, 16 * S, W - 16 * S, H - 16 * S],
        radius=16 * S,
        fill=BG,
        outline=CARD_BORDER,
        width=2 * S,
    )

    # Header bar
    draw.rounded_rectangle(
        [18 * S, 18 * S, W - 18 * S, 112 * S],
        radius=14 * S,
        fill=(248, 250, 252),
    )
    draw.line([(18 * S, 112 * S), (W - 18 * S, 112 * S)], fill=CARD_BORDER, width=2 * S)
    draw.text(
        (48 * S, 34 * S),
        "121.5 MHz ELT Direction-Finding Tape-Measure Yagi — Boom & Element Cut Diagram",
        font=font(FONT_BOLD, 28),
        fill=TEXT_DARK,
    )
    draw.text(
        (48 * S, 74 * S),
        '3/4" Schedule 40 PVC Boom (1.050" / 26.67 mm OD)   •   1" Steel Tape-Measure Elements   •   19.5" Spacing   •   NanoVNA-Verified',
        font=font(FONT_REG, 17),
        fill=TEXT_MUTED,
    )

    # Coordinate mapping: X_mm in [-45 .. 1310] -> screen X in [115*S .. 1665*S]
    x_min_mm, x_max_mm = -45.0, 1315.0
    px_left, px_right = 115 * S, 1675 * S
    scale_x = (px_right - px_left) / (x_max_mm - x_min_mm)

    def mx(mm: float) -> float:
        return px_left + (mm - x_min_mm) * scale_x

    boom_y = 455 * S
    pvc_h = 26 * S
    hub_h = 38 * S
    blade_w = 18 * S

    # Element scale (compressed cleanly vertically so 45.75" fits gracefully while keeping true relative lengths!)
    # 45.75" -> half-height 215*S
    el_scale = (215 * S) / (45.75 / 2.0)

    # Exact boom coordinates in mm (from Rear Handle end = 0 mm)
    x_handle_end = 0.0
    x_handle_pipe_end = 254.0           # 10" rear handle pipe
    x_ref_cl = 256.0                    # Reflector element CL (pipe stop at 254, center 256)
    x_ref_rear_collet = 254.0 - 38.2    # 215.8
    x_ref_front_collet = 258.0 + 43.5   # 301.5
    x_rear_boom_start = 258.0           # seats 43.5 mm into ReflectorHub front flat stop
    x_rear_boom_end = 258.0 + 553.8     # 811.8 (seats 106.5 mm into RearHub -> 9 mm behind hinge)
    x_drv_cl = x_ref_cl + 495.3         # 751.3 (EXACT 19.5" from Reflector CL!)
    x_rearhub_rear = 811.8 - 106.5      # 705.3
    x_hinge_split = 820.8               # Hinge pivot split
    x_front_boom_start = 828.8          # +8.0 mm ahead of hinge split inside FrontHinge
    x_fronthinge_front = 828.8 + 64.0   # 892.8
    x_front_boom_end = 828.8 + 427.8    # 1256.6
    x_dir_cl = x_drv_cl + 495.3         # 1246.6 (EXACT 19.5" from Driven CL!)
    x_dir_rear_collet = 1256.6 - 55.5   # 1201.1
    x_dir_nose_tip = 1256.6 + 31.0      # 1287.6

    # Subtle engineering background grid in drawing zone
    for gx in range(120, 1700, 80):
        draw.line([(gx * S, 132 * S), (gx * S, 850 * S)], fill=GRID_FAINT, width=1 * S)
    for gy in range(150, 850, 70):
        draw.line([(48 * S, gy * S), (1752 * S, gy * S)], fill=GRID_FAINT, width=1 * S)

    # Vertical dashed element centerlines
    for cl_mm in (x_ref_cl, x_drv_cl, x_dir_cl):
        draw_dashed_line(
            draw,
            (mx(cl_mm), 152 * S),
            (mx(cl_mm), 692 * S),
            fill=(148, 163, 184),
            width=1.5,
            dash=8,
            gap=6,
        )

    # 1. Draw the 3 tape-measure elements FIRST (behind the hubs, with trimmed corners!)
    # Reflector: 45.75"
    ref_hh = (45.75 / 2.0) * el_scale
    draw_blade(draw, mx(x_ref_cl), boom_y - ref_hh, boom_y + ref_hh, blade_w)

    # Driven: two 21.5" halves separated by 0.5" center divider
    drv_gap_half = 9 * S
    drv_half_len = 21.5 * el_scale
    draw_blade(draw, mx(x_drv_cl), boom_y - drv_gap_half - drv_half_len, boom_y - drv_gap_half, blade_w)
    draw_blade(draw, mx(x_drv_cl), boom_y + drv_gap_half, boom_y + drv_gap_half + drv_half_len, blade_w)

    # Director: 40.25"
    dir_hh = (40.25 / 2.0) * el_scale
    draw_blade(draw, mx(x_dir_cl), boom_y - dir_hh, boom_y + dir_hh, blade_w)

    # 2. Draw the 3 PVC pipe sections (light gray tubes with subtle inner highlight)
    def draw_pvc(x0_mm, x1_mm):
        x0, x1 = mx(x0_mm), mx(x1_mm)
        draw.rectangle([x0, boom_y - pvc_h / 2, x1, boom_y + pvc_h / 2], fill=PVC_FILL, outline=PVC_STROKE, width=2 * S)
        # Subtle specular stripe
        draw.line([(x0 + 3 * S, boom_y - pvc_h * 0.22), (x1 - 3 * S, boom_y - pvc_h * 0.22)], fill=(248, 250, 252), width=3 * S)

    draw_pvc(x_handle_end, x_handle_pipe_end)
    draw_pvc(x_rear_boom_start, x_rear_boom_end)
    draw_pvc(x_front_boom_start, x_front_boom_end)

    # 3. Draw optional accessories (subtle teal outlines so core vs optional is visually clear!)
    # FoldingHandle (HandleBase on left end + subtle angled pistol-grip silhouette)
    draw.rounded_rectangle(
        [mx(-12), boom_y - hub_h / 2, mx(50), boom_y + hub_h / 2],
        radius=6 * S,
        fill=OPT_TEAL_LIGHT,
        outline=OPT_TEAL,
        width=2 * S,
    )
    # RadioMount on exposed rear handle pipe (Core part in all_parts_plate.3mf)
    draw.rounded_rectangle(
        [mx(92), boom_y - hub_h * 0.58, mx(148), boom_y + hub_h * 0.58],
        radius=6 * S,
        fill=CAP_BLUE_LIGHT,
        outline=CAP_BLUE,
        width=2 * S,
    )
    # CompassMount (46 mm foot right ahead of ReflectorHub, inside 52.5 mm folded-clear zone!)
    draw.rounded_rectangle(
        [mx(305), boom_y - hub_h * 0.55, mx(351), boom_y + hub_h * 0.55],
        radius=5 * S,
        fill=OPT_TEAL_LIGHT,
        outline=OPT_TEAL,
        width=2 * S,
    )
    # FoldClip on rear boom
    draw.rounded_rectangle(
        [mx(520), boom_y - hub_h * 0.52, mx(544), boom_y + hub_h * 0.52],
        radius=4 * S,
        fill=CAP_BLUE_LIGHT,
        outline=CAP_BLUE,
        width=2 * S,
    )

    # 4. Draw Core 3D-Printed Hubs (CAP Blue)
    def draw_hub(x0_mm, x1_mm, h=hub_h, r=7):
        draw.rounded_rectangle(
            [mx(x0_mm), boom_y - h / 2, mx(x1_mm), boom_y + h / 2],
            radius=r * S,
            fill=CAP_BLUE_LIGHT,
            outline=CAP_BLUE,
            width=int(2.5 * S),
        )

    # ReflectorHub
    draw_hub(x_ref_rear_collet, x_ref_front_collet)
    # Cross-arm block on ReflectorHub
    draw.rounded_rectangle(
        [mx(x_ref_cl - 14), boom_y - hub_h * 0.85, mx(x_ref_cl + 14), boom_y + hub_h * 0.85],
        radius=5 * S,
        fill=CAP_BLUE,
        outline=CAP_BLUE_DARK,
        width=2 * S,
    )

    # RearHub (driven element hub + hinge rear)
    draw_hub(x_rearhub_rear, x_hinge_split - 1.5)
    # Driven cross-arm block + 0.5" center divider
    draw.rounded_rectangle(
        [mx(x_drv_cl - 16), boom_y - hub_h * 0.95, mx(x_drv_cl + 16), boom_y + hub_h * 0.95],
        radius=5 * S,
        fill=CAP_BLUE,
        outline=CAP_BLUE_DARK,
        width=2 * S,
    )
    # Highlight 0.5" insulating divider in center of Driven hub
    draw.rectangle(
        [mx(x_drv_cl - 12), boom_y - drv_gap_half, mx(x_drv_cl + 12), boom_y + drv_gap_half],
        fill=DIVIDER_ORANGE,
        outline=TEXT_DARK,
        width=int(1.5 * S),
    )

    # Hairpin match loop (5" wire U-loop looping forward along RearHub underside)
    hp_pts = [
        (mx(x_drv_cl), boom_y - drv_gap_half - 4 * S),
        (mx(x_drv_cl + 36), boom_y - drv_gap_half - 4 * S),
        (mx(x_drv_cl + 44), boom_y),
        (mx(x_drv_cl + 36), boom_y + drv_gap_half + 4 * S),
        (mx(x_drv_cl), boom_y + drv_gap_half + 4 * S),
    ]
    draw.line(hp_pts, fill=HINGE_RED, width=3 * S, joint="curve")

    # RG-8X coax routing from Driven feedpoint back through ReflectorHub's top arch to RadioMount
    coax_y = boom_y - hub_h * 0.68
    draw.line(
        [
            (mx(x_drv_cl - 8), boom_y - drv_gap_half - 2 * S),
            (mx(x_drv_cl - 26), coax_y),
            (mx(x_ref_cl + 22), coax_y),
            (mx(x_ref_cl + 10), coax_y - 10 * S),
            (mx(x_ref_cl - 10), coax_y - 10 * S),
            (mx(x_ref_cl - 22), coax_y),
            (mx(148), coax_y),
        ],
        fill=COAX_DARK,
        width=3 * S,
        joint="curve",
    )

    # FrontHinge + LockCollar
    draw_hub(x_hinge_split + 1.5, x_fronthinge_front)
    # LockCollar sleeve straddling hinge split
    draw.rounded_rectangle(
        [mx(x_hinge_split - 18), boom_y - hub_h * 0.65, mx(x_hinge_split + 18), boom_y + hub_h * 0.65],
        radius=5 * S,
        fill=(191, 219, 254),
        outline=CAP_BLUE_DARK,
        width=int(2.5 * S),
    )
    # Hinge split red dashed line
    draw_dashed_line(
        draw,
        (mx(x_hinge_split), boom_y - 46 * S),
        (mx(x_hinge_split), boom_y + 46 * S),
        fill=HINGE_RED,
        width=2,
        dash=5,
        gap=4,
    )

    # DirectorHub + protective nose bumper
    draw_hub(x_dir_rear_collet, x_dir_nose_tip, r=10)
    draw.rounded_rectangle(
        [mx(x_dir_cl - 14), boom_y - hub_h * 0.85, mx(x_dir_cl + 14), boom_y + hub_h * 0.85],
        radius=5 * S,
        fill=CAP_BLUE,
        outline=CAP_BLUE_DARK,
        width=2 * S,
    )

    # 5. Top Spacing Dimensions (19.5" / 495.3 mm center-to-center)
    draw_dim_h(
        draw,
        mx(x_ref_cl),
        mx(x_drv_cl),
        166 * S,
        '19.5"  (495.3 mm)',
        "Reflector CL to Driven CL",
        color=CAP_BLUE_DARK,
        ext_from_y=boom_y - ref_hh - 12 * S,
    )
    draw_dim_h(
        draw,
        mx(x_drv_cl),
        mx(x_dir_cl),
        166 * S,
        '19.5"  (495.3 mm)',
        "Driven CL to Director CL",
        color=CAP_BLUE_DARK,
        ext_from_y=boom_y - dir_hh - 12 * S,
    )

    # 6. Vertical Element Length Callouts (placed cleanly in open space away from boom!)
    # Reflector length (left of Reflector blade, label high in open white space)
    draw_dim_v(
        draw,
        mx(x_ref_cl) - 34 * S,
        boom_y - ref_hh,
        boom_y + ref_hh,
        '45.75"',
        "(1162 mm)",
        color=TAPE_TEXT,
        side="left",
        label_y=boom_y - 112 * S,
    )
    # Driven half length (right of upper Driven half)
    draw_dim_v(
        draw,
        mx(x_drv_cl) + 32 * S,
        boom_y - drv_gap_half - drv_half_len,
        boom_y - drv_gap_half,
        '21.5" each side',
        '43.5" tip-to-tip w/ 0.5" gap',
        color=TAPE_TEXT,
        side="right",
        label_y=boom_y - 112 * S,
    )
    # Director length (right of Director blade, clear of rounded nose bumper)
    draw_dim_v(
        draw,
        mx(x_dir_cl) + 46 * S,
        boom_y - dir_hh,
        boom_y + dir_hh,
        '40.25"',
        "(1022 mm)",
        color=TAPE_TEXT,
        side="right",
        label_y=boom_y - 112 * S,
    )

    # 7. Crisp Component Callout Labels (with clean white backing boxes)
    f_lbl = font(FONT_BOLD, 14)
    f_small = font(FONT_REG, 13)

    def center_text(cx, y, txt, fnt, color):
        bb = draw.textbbox((0, 0), txt, font=fnt)
        w = bb[2] - bb[0]
        h = bb[3] - bb[1]
        draw.rounded_rectangle([cx - w / 2 - 4 * S, y - 2 * S, cx + w / 2 + 4 * S, y + h + 4 * S], radius=4 * S, fill=BG)
        draw.text((cx - w / 2, y - bb[1]), txt, font=fnt, fill=color)

    def aligned_text(x, y, txt, fnt, color, align="left"):
        bb = draw.textbbox((0, 0), txt, font=fnt)
        w = bb[2] - bb[0]
        h = bb[3] - bb[1]
        tx = x if align == "left" else (x - w)
        draw.rounded_rectangle([tx - 4 * S, y - 2 * S, tx + w + 4 * S, y + h + 4 * S], radius=4 * S, fill=BG)
        draw.text((tx, y - bb[1]), txt, font=fnt, fill=color)

    # Element titles at top of each blade
    center_text(mx(x_ref_cl), boom_y - ref_hh - 26 * S, "REFLECTOR", font(FONT_BOLD, 15), TAPE_TEXT)
    center_text(mx(x_drv_cl), boom_y - drv_gap_half - drv_half_len - 26 * S, "DRIVEN ELEMENT", font(FONT_BOLD, 15), TAPE_TEXT)
    center_text(mx(x_dir_cl), boom_y - dir_hh - 26 * S, "DIRECTOR", font(FONT_BOLD, 15), TAPE_TEXT)

    # Hub / accessory callouts above/below boom
    center_text(mx(18), boom_y - 46 * S, "FoldingHandle", f_lbl, OPT_TEAL)
    center_text(mx(120), boom_y + 34 * S, "RadioMount", f_lbl, CAP_BLUE_DARK)
    center_text(mx(120), boom_y + 52 * S, "(slides on PVC)", f_small, TEXT_MUTED)

    # ReflectorHub label (above-right of ReflectorHub, cleanly clear of coax arch)
    aligned_text(mx(x_ref_cl) + 22 * S, boom_y - 58 * S, "ReflectorHub", f_lbl, CAP_BLUE_DARK, align="left")

    center_text(mx(344), boom_y + 34 * S, "CompassMount", f_lbl, OPT_TEAL)
    center_text(mx(344), boom_y + 52 * S, "(52.5 mm folded-clear)", f_small, TEXT_MUTED)

    center_text(mx(532), boom_y + 34 * S, "FoldClip", f_lbl, CAP_BLUE_DARK)
    center_text(mx(532), boom_y - 54 * S, "RG-8X Coax", f_lbl, COAX_DARK)

    # RearHub + Hairpin callout (cleanly left of Driven blade, open white space!)
    aligned_text(mx(x_drv_cl) - 24 * S, boom_y + 34 * S, "RearHub + FeedCover", f_lbl, CAP_BLUE_DARK, align="right")
    aligned_text(mx(x_drv_cl) - 24 * S, boom_y + 52 * S, '5.0" Hairpin Match', f_small, HINGE_RED, align="right")

    # 180-deg Hinge + LockCollar callout (cleanly right of Front Boom extension line!)
    aligned_text(mx(x_front_boom_start) + 12 * S, boom_y + 34 * S, "180° Hinge + LockCollar", f_lbl, HINGE_RED, align="left")
    aligned_text(mx(x_front_boom_start) + 12 * S, boom_y + 52 * S, "FrontHinge + HingePin", f_small, TEXT_MUTED, align="left")

    # DirectorHub + Nose Bumper (cleanly left of Director blade, zero blade overlap!)
    aligned_text(mx(x_dir_cl) - 24 * S, boom_y + 34 * S, "DirectorHub", f_lbl, CAP_BLUE_DARK, align="right")
    aligned_text(mx(x_dir_cl) - 24 * S, boom_y + 52 * S, "w/ Nose Bumper", f_small, TEXT_MUTED, align="right")

    # 8. Bottom PVC Cut Length Bars (3 crystal-clear cut callouts aligned directly under each PVC pipe!)
    bar_y = 758 * S
    center_text(W / 2, bar_y - 48 * S, '3/4" SCHEDULE 40 PVC PIPE CUT LENGTHS', font(FONT_BOLD, 16), TEXT_DARK)

    # Rear Handle PVC Cut
    draw_dim_h(
        draw,
        mx(x_handle_end),
        mx(x_handle_pipe_end),
        bar_y,
        '10"–12"',
        "Rear Handle (254–305 mm)",
        color=PVC_DIM,
        ext_from_y=boom_y + pvc_h / 2 + 6 * S,
    )
    # Rear Boom PVC Cut
    draw_dim_h(
        draw,
        mx(x_rear_boom_start),
        mx(x_rear_boom_end),
        bar_y,
        '21 13/16"  (553.8 mm)',
        'Rear Boom  •  (21 5/8" / 550.0 mm if ReflectorHub flipped)',
        color=PVC_DIM,
        ext_from_y=boom_y + pvc_h / 2 + 6 * S,
    )
    # Front Boom PVC Cut
    draw_dim_h(
        draw,
        mx(x_front_boom_start),
        mx(x_front_boom_end),
        bar_y,
        '16 13/16"  (427.8 mm)',
        "Front Boom (FrontHinge to DirectorHub)",
        color=PVC_DIM,
        ext_from_y=boom_y + pvc_h / 2 + 6 * S,
    )

    # 9. Bottom Legend & Beam Direction Footer
    foot_y = 875 * S
    draw.line([(18 * S, 845 * S), (W - 18 * S, 845 * S)], fill=CARD_BORDER, width=2 * S)

    legend_items = [
        (CAP_BLUE_LIGHT, CAP_BLUE, "Core Printed Hubs (Required)"),
        (OPT_TEAL_LIGHT, OPT_TEAL, "Optional Accessories"),
        (PVC_FILL, PVC_STROKE, '3/4" Sch 40 PVC Pipe'),
        (TAPE_FILL, TAPE_STROKE, '1" Steel Tape Blade (trimmed tips)'),
        (DIVIDER_ORANGE, TEXT_DARK, '0.5" Insulating Divider'),
    ]
    lx = 48 * S
    f_leg = font(FONT_MED, 15)
    for fill_c, stroke_c, text_lbl in legend_items:
        draw.rounded_rectangle([lx, foot_y, lx + 24 * S, foot_y + 18 * S], radius=4 * S, fill=fill_c, outline=stroke_c, width=2 * S)
        draw.text((lx + 32 * S, foot_y - 1 * S), text_lbl, font=f_leg, fill=TEXT_DARK)
        bb = draw.textbbox((0, 0), text_lbl, font=f_leg)
        lx += (bb[2] - bb[0]) + 62 * S

    # Beam direction arrow on bottom right
    bx0, bx1, by = 1480 * S, 1735 * S, foot_y + 9 * S
    draw.line([(bx0, by), (bx1 - 10 * S, by)], fill=CAP_BLUE, width=4 * S)
    draw_arrow_head(draw, (bx1, by), (1, 0), CAP_BLUE, size=14)
    draw.text((bx0 + 6 * S, foot_y - 24 * S), "SIGNAL / BEAM DIRECTION", font=font(FONT_BOLD, 14), fill=CAP_BLUE)

    # Downsample cleanly 2x -> 1x with LANCZOS for crisp anti-aliasing
    final = img.resize((W // S, H // S), Image.Resampling.LANCZOS)
    out_path = Path("boom_diagram.png")
    final.save(out_path, optimize=True)
    print(f"Saved {out_path}: {final.size[0]}x{final.size[1]} ({out_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
