#!/usr/bin/env python3
"""Generate crisp, supersampled dual-band fold & NanoVNA VSWR diagram
(parts/band-clips/dual_band_tuning.png).
"""

from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# 2x supersampling for crisp anti-aliased lines and typography
S = 2
W, H = 1600 * S, 860 * S

FONT_DIR = Path("/usr/share/fonts/truetype/ubuntu")
FONT_BOLD = str(FONT_DIR / "Ubuntu-B.ttf")
FONT_MED = str(FONT_DIR / "Ubuntu-M.ttf")
FONT_REG = str(FONT_DIR / "Ubuntu-R.ttf")

# Shared repository palette (clean white card for Light & Dark GitHub themes)
BG = (255, 255, 255)
PANEL_BG = (248, 250, 252)
CARD_BORDER = (226, 232, 240)
GRID_LINE = (226, 232, 240)
GRID_FAINT = (241, 245, 249)
TEXT_DARK = (15, 23, 42)
TEXT_MUTED = (71, 85, 105)
HUB_BLUE = (29, 78, 216)
HUB_BLUE_LIGHT = (219, 234, 254)
HUB_BLUE_PALE = (239, 246, 255)
HUB_BLUE_DARK = (30, 58, 138)
PVC_FILL = (226, 232, 240)
PVC_STROKE = (100, 116, 139)
TAPE_FILL = (253, 224, 71)
TAPE_STROKE = (180, 83, 9)
TAPE_DARK = (146, 64, 14)
TAPE_FOLD_FILL = (254, 240, 138)
CLIP_TEAL = (13, 148, 136)
CLIP_TEAL_DARK = (15, 118, 110)
CLIP_TEAL_PALE = (240, 253, 250)
GREEN_FILL = (220, 252, 231)
GREEN_STROKE = (22, 163, 74)
GREEN_TEXT = (21, 128, 61)
AMBER_FILL = (254, 243, 199)
AMBER_STROKE = (217, 119, 6)
AMBER_TEXT = (146, 64, 14)
RED_STROKE = (220, 38, 38)
PURPLE_BAND = (243, 232, 255)
PURPLE_TEXT = (107, 33, 168)
TIP_BG = (255, 251, 235)
TIP_BORDER = (252, 211, 77)

# Measured NanoVNA-H4 S11 data (Hz, Re(S11), Im(S11), 50 Ohm ref)
# Folded 3-element Yagi (unchanged 5.0" 121.5 MHz hairpin):
# Hub-exit to fold crest: Reflector 15.5", Driven 14.5", Director 13.5"
SWEEP_S11 = [
    (140.00, -0.290134624, 0.341753408),
    (140.12, -0.284156384, 0.339131744),
    (140.24, -0.279232576, 0.335757600),
    (140.36, -0.273821248, 0.331748160),
    (140.48, -0.268407648, 0.328065376),
    (140.60, -0.263367232, 0.323101568),
    (140.72, -0.258874032, 0.318493248),
    (140.84, -0.254220880, 0.313749376),
    (140.96, -0.250747328, 0.308620320),
    (141.08, -0.247195744, 0.303568160),
    (141.20, -0.244007328, 0.298409120),
    (141.32, -0.241188400, 0.292403744),
    (141.44, -0.238570880, 0.287498528),
    (141.56, -0.236252160, 0.282509760),
    (141.68, -0.233715136, 0.277568928),
    (141.80, -0.231510960, 0.272571104),
    (141.92, -0.228997264, 0.268118256),
    (142.04, -0.225720448, 0.263407264),
    (142.16, -0.223719488, 0.258834368),
    (142.28, -0.222956656, 0.253420688),
    (142.40, -0.221554944, 0.248085312),
    (142.52, -0.220330656, 0.243728512),
    (142.64, -0.218540256, 0.238574528),
    (142.76, -0.217650720, 0.234526000),
    (142.88, -0.217804080, 0.230339472),
    (143.00, -0.218670224, 0.220267216),
    (143.12, -0.216287616, 0.222031072),
    (143.24, -0.214999088, 0.217895104),
    (143.36, -0.213651072, 0.213902864),
    (143.48, -0.212280112, 0.210309408),
    (143.60, -0.212390720, 0.206718320),
    (143.72, -0.210838816, 0.201752928),
    (143.84, -0.210110688, 0.197098736),
    (143.96, -0.208885392, 0.192267216),
    (144.08, -0.207844640, 0.187411152),
    (144.20, -0.208349312, 0.183670416),
    (144.32, -0.208600912, 0.178653136),
    (144.44, -0.206892960, 0.173509472),
    (144.56, -0.203935440, 0.169484544),
    (144.68, -0.201344512, 0.163211920),
    (144.80, -0.199669808, 0.156581360),
    (144.92, -0.198921664, 0.152104320),
    (145.04, -0.198738752, 0.145782576),
    (145.16, -0.198793360, 0.139129296),
    (145.28, -0.199588016, 0.131932584),
    (145.40, -0.200788976, 0.123693552),
    (145.52, -0.201652864, 0.117164888),
    (145.64, -0.203176688, 0.110760528),
    (145.76, -0.205329664, 0.103465816),
    (145.88, -0.208197216, 0.096351704),
    (146.00, -0.211688320, 0.089023480),
    (146.12, -0.214633120, 0.082191304),
    (146.24, -0.216434368, 0.077218184),
    (146.36, -0.220757872, 0.069480800),
    (146.48, -0.225457536, 0.062898876),
    (146.60, -0.231059776, 0.056576900),
    (146.72, -0.236113504, 0.049375108),
    (146.84, -0.240945568, 0.044236896),
    (146.96, -0.247094816, 0.039082096),
    (147.08, -0.254160944, 0.034448436),
    (147.20, -0.261140256, 0.030317590),
    (147.32, -0.268158288, 0.026553524),
    (147.44, -0.275503904, 0.022407168),
    (147.56, -0.281905568, 0.019818342),
    (147.68, -0.289334240, 0.017266554),
    (147.80, -0.295912480, 0.013142276),
    (147.92, -0.303312032, 0.011004184),
    (148.04, -0.311814720, 0.010612800),
    (148.16, -0.318388672, 0.009797860),
    (148.28, -0.325612928, 0.008429960),
    (148.40, -0.332698816, 0.007316602),
    (148.52, -0.339773952, 0.005922796),
    (148.64, -0.346762336, 0.007573670),
    (148.76, -0.354300992, 0.007487699),
    (148.88, -0.360112512, 0.007676397),
    (149.00, -0.366849248, 0.008037824),
    (149.12, -0.373829920, 0.008168333),
    (149.24, -0.380562560, 0.008593303),
    (149.36, -0.387793248, 0.009220186),
    (149.48, -0.394138976, 0.009178886),
    (149.60, -0.400332736, 0.009775628),
    (149.72, -0.406729312, 0.010543520),
    (149.84, -0.413146720, 0.011858061),
    (149.96, -0.419649344, 0.013101670),
    (150.08, -0.426801984, 0.014461502),
    (150.20, -0.433301792, 0.015347712),
    (150.32, -0.439251104, 0.017320300),
    (150.44, -0.446124256, 0.018917562),
    (150.56, -0.452679968, 0.021224910),
    (150.68, -0.459816064, 0.023863740),
    (150.80, -0.466285600, 0.025420474),
    (150.92, -0.472957248, 0.027765048),
    (151.04, -0.480027744, 0.030560676),
    (151.16, -0.487609088, 0.033777260),
    (151.28, -0.494577984, 0.036983828),
    (151.40, -0.501349856, 0.040851544),
    (151.52, -0.508696672, 0.044226708),
    (151.64, -0.516758368, 0.047735332),
    (151.76, -0.523670496, 0.051863952),
    (151.88, -0.530106368, 0.056845792),
    (152.00, -0.535065888, 0.062189088),
]


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size * S)


def draw_dashed_line(draw: ImageDraw.ImageDraw, p0, p1, fill, width=1.5, dash=7, gap=5):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1e-6:
        return
    ux, uy = dx / dist, dy / dist
    d = 0.0
    w_px = max(1, int(round(width * S)))
    while d < dist:
        d_end = min(d + dash * S, dist)
        draw.line([(x0 + ux * d, y0 + uy * d), (x0 + ux * d_end, y0 + uy * d_end)], fill=fill, width=w_px)
        d += (dash + gap) * S


def draw_arrow_head(draw: ImageDraw.ImageDraw, tip, direction, color, size=8):
    tx, ty = tip
    dx, dy = direction
    mag = math.hypot(dx, dy)
    ux, uy = dx / mag, dy / mag
    px, py = -uy, ux
    L = size * S
    W_half = size * 0.45 * S
    pts = [
        (tx, ty),
        (tx - ux * L + px * W_half, ty - uy * L + py * W_half),
        (tx - ux * L - px * W_half, ty - uy * L - py * W_half),
    ]
    draw.polygon(pts, fill=color)


def draw_dim_h(draw: ImageDraw.ImageDraw, x0, x1, y, label, fnt, color=HUB_BLUE_DARK, ext_from_y=None):
    if ext_from_y is not None:
        ext_dir = 1 if y > ext_from_y else -1
        for x in (x0, x1):
            draw.line([(x, ext_from_y + ext_dir * 4 * S), (x, y + ext_dir * 6 * S)], fill=GRID_LINE, width=int(1.4 * S))
            draw.line([(x, y - 5 * S), (x, y + 5 * S)], fill=color, width=int(1.8 * S))
    draw.line([(x0 + 4 * S, y), (x1 - 4 * S, y)], fill=color, width=int(2.0 * S))
    draw_arrow_head(draw, (x0, y), (-1, 0), color, size=7)
    draw_arrow_head(draw, (x1, y), (1, 0), color, size=7)

    bb = draw.textbbox((0, 0), label, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    cx = (x0 + x1) / 2
    pad_x, pad_y = 6 * S, 3 * S
    draw.rounded_rectangle(
        [cx - tw / 2 - pad_x, y - th / 2 - pad_y, cx + tw / 2 + pad_x, y + th / 2 + pad_y],
        radius=5 * S,
        fill=BG,
        outline=color,
        width=int(1.3 * S),
    )
    draw.text((cx - tw / 2, y - th / 2 - bb[1]), label, font=fnt, fill=color)


def draw_centered_text(draw: ImageDraw.ImageDraw, cx, y, text, fnt, fill):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw = bb[2] - bb[0]
    draw.text((cx - tw / 2, y - bb[1]), text, font=fnt, fill=fill)


def draw_pill(draw: ImageDraw.ImageDraw, x, y, text, fnt, fg, bg, border, align="center"):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 8 * S, 4 * S
    if align == "center":
        x0 = x - tw / 2 - pad_x
    elif align == "right":
        x0 = x - tw - 2 * pad_x
    else:
        x0 = x
    y0 = y - th / 2 - pad_y
    draw.rounded_rectangle([x0, y0, x0 + tw + 2 * pad_x, y0 + th + 2 * pad_y], radius=6 * S, fill=bg, outline=border, width=int(1.4 * S))
    draw.text((x0 + pad_x, y0 + pad_y - bb[1]), text, font=fnt, fill=fg)


def draw_folded_element(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    hub_w_in: float,
    exit_to_fold_in: float,
    px_per_in: float,
    name: str,
    overall_in: float,
    cut_label: str,
    show_detail_callouts: bool = False,
):
    """Draw a top-down hub + 180-deg folded tape blades + teal BandClip sleeves."""
    half_hub = (hub_w_in / 2.0) * px_per_in
    arm_len = exit_to_fold_in * px_per_in
    blade_h = 13 * S
    loop_r = 7.5 * S

    # Draw both symmetric halves
    for side in (-1, 1):
        x_exit = cx + side * half_hub
        x_fold = x_exit + side * arm_len
        x_clip = x_fold - side * (2.3 * px_per_in)
        x_tail = x_fold - side * (4.6 * px_per_in)

        # Main straight tape blade from hub exit to fold crest
        bx0, bx1 = sorted([x_exit, x_fold - side * loop_r * 0.4])
        draw.rectangle(
            [bx0, cy - blade_h / 2, bx1, cy + blade_h / 2],
            fill=TAPE_FILL,
            outline=TAPE_STROKE,
            width=int(1.8 * S),
        )

        # Folded-back steel tail (slightly offset vertically so the 180° fold reads cleanly)
        fold_off = 5.5 * S
        tx0, tx1 = sorted([x_tail, x_fold - side * loop_r * 0.4])
        draw.rounded_rectangle(
            [tx0, cy - blade_h / 2 - fold_off, tx1, cy + blade_h / 2 - fold_off * 0.35],
            radius=3 * S,
            fill=TAPE_FOLD_FILL,
            outline=TAPE_STROKE,
            width=int(1.6 * S),
        )

        # Rounded 180-deg fold crest cap (gentle elastic loop, no kink)
        arc_x0 = x_fold - loop_r * 1.15 if side == 1 else x_fold - loop_r * 0.35
        arc_x1 = x_fold + loop_r * 0.35 if side == 1 else x_fold + loop_r * 1.15
        draw.rounded_rectangle(
            [arc_x0, cy - blade_h / 2 - fold_off, arc_x1, cy + blade_h / 2],
            radius=int(loop_r * 0.85),
            fill=TAPE_FILL,
            outline=TAPE_STROKE,
            width=int(1.9 * S),
        )

        # Teal BandClip closed-loop sleeve locking both stacked layers
        clip_w = 15 * S
        clip_h = blade_h + fold_off + 8 * S
        draw.rounded_rectangle(
            [x_clip - clip_w / 2, cy - blade_h / 2 - fold_off - 4 * S, x_clip + clip_w / 2, cy + blade_h / 2 + 4 * S],
            radius=4 * S,
            fill=CLIP_TEAL,
            outline=CLIP_TEAL_DARK,
            width=int(1.8 * S),
        )
        # Subtle vertical tactile grip lines on BandClip
        for gx in (-3.5 * S, 0, 3.5 * S):
            draw.line(
                [(x_clip + gx, cy - blade_h / 2 - fold_off), (x_clip + gx, cy + blade_h / 2)],
                fill=(153, 246, 228),
                width=max(1, int(1.0 * S)),
            )

    # Hub body centered on boom
    hub_h = 26 * S
    draw.rounded_rectangle(
        [cx - half_hub, cy - hub_h / 2, cx + half_hub, cy + hub_h / 2],
        radius=6 * S,
        fill=HUB_BLUE,
        outline=HUB_BLUE_DARK,
        width=int(2.0 * S),
    )
    # Hub center collar detail
    draw.rounded_rectangle(
        [cx - 11 * S, cy - hub_h / 2 - 5 * S, cx + 11 * S, cy + hub_h / 2 + 5 * S],
        radius=4 * S,
        fill=HUB_BLUE_DARK,
        outline=HUB_BLUE_DARK,
        width=int(1.5 * S),
    )

    # Dimension line on RIGHT half: hub exit -> fold crest
    x_exit_r = cx + half_hub
    x_fold_r = x_exit_r + arm_len
    f_dim = font(FONT_BOLD, 14)
    draw_dim_h(
        draw,
        x_exit_r,
        x_fold_r,
        cy + 36 * S,
        f'{exit_to_fold_in:.1f}" ({round(exit_to_fold_in * 25.4)} mm)',
        f_dim,
        color=HUB_BLUE_DARK,
        ext_from_y=cy + blade_h / 2,
    )

    # Element title & spec on LEFT side cleanly above blade & BandClip
    f_name = font(FONT_BOLD, 15)
    f_sub = font(FONT_REG, 12)
    x_left_fold = cx - half_hub - arm_len
    draw.text((x_left_fold, cy - 54 * S), name, font=f_name, fill=TEXT_DARK)
    draw.text(
        (x_left_fold, cy - 34 * S),
        f'Overall {overall_in:.1f}" tip-to-tip · {cut_label}',
        font=f_sub,
        fill=TEXT_MUTED,
    )

    # Optional detail callouts on top element (Director)
    if show_detail_callouts:
        f_call = font(FONT_MED, 12)
        x_clip_l = (cx - half_hub - arm_len) + (2.3 * px_per_in)
        # BandClip callout cleanly BELOW the left Director blade (zero overlap with title)
        draw.line([(x_clip_l, cy + 14 * S), (x_clip_l + 18 * S, cy + 40 * S)], fill=CLIP_TEAL_DARK, width=int(1.6 * S))
        draw_pill(draw, x_clip_l + 20 * S, cy + 40 * S, 'BandClip (~1.5" from fold)', f_call, CLIP_TEAL_DARK, CLIP_TEAL_PALE, CLIP_TEAL, align="left")
        # Gentle fold callout cleanly ABOVE right Director blade
        draw.line([(x_fold_r, cy - 16 * S), (x_fold_r - 12 * S, cy - 46 * S)], fill=TAPE_DARK, width=int(1.6 * S))
        draw_pill(draw, x_fold_r - 14 * S, cy - 48 * S, '180° elastic loop (no kink)', f_call, TAPE_DARK, TIP_BG, TAPE_STROKE, align="right")


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Outer frame
    draw.rounded_rectangle([12 * S, 12 * S, W - 12 * S, H - 12 * S], radius=16 * S, fill=BG, outline=CARD_BORDER, width=2 * S)

    # Header bar
    f_title = font(FONT_BOLD, 26)
    f_subtitle = font(FONT_REG, 14)
    draw.text((38 * S, 28 * S), "Dual-Band VHF Comms Fold Guide & Measured NanoVNA Sweep", font=f_title, fill=TEXT_DARK)
    draw.text(
        (38 * S, 62 * S),
        '3-element 121.5 MHz Yagi folded with BandClip sleeves (unchanged 19.5" boom & 5.0" hairpin) · Measured on NanoVNA-H4',
        font=f_subtitle,
        fill=TEXT_MUTED,
    )

    # =========================================================================
    # LEFT PANEL: Fold Dimensions Diagram
    # =========================================================================
    lx0, ly0, lx1, ly1 = 32 * S, 96 * S, 765 * S, 772 * S
    draw.rounded_rectangle([lx0, ly0, lx1, ly1], radius=12 * S, fill=PANEL_BG, outline=CARD_BORDER, width=int(1.6 * S))

    f_panel = font(FONT_BOLD, 17)
    f_psub = font(FONT_REG, 13)
    draw.text((lx0 + 22 * S, ly0 + 16 * S), "1. VNA-Verified Fold Dimensions (Hub Exit to Fold Crest)", font=f_panel, fill=HUB_BLUE_DARK)
    draw.text(
        (lx0 + 22 * S, ly0 + 40 * S),
        "Measure straight from where each steel blade exits its hub to the outer loop end",
        font=f_psub,
        fill=TEXT_MUTED,
    )

    # Boom centerline & PVC pipe
    boom_cx = (lx0 + lx1) / 2
    y_dir = ly0 + 168 * S
    y_de = ly0 + 340 * S
    y_ref = ly0 + 512 * S
    pvc_w = 18 * S

    # PVC pipe segments along center
    draw.rounded_rectangle(
        [boom_cx - pvc_w / 2, y_dir - 34 * S, boom_cx + pvc_w / 2, y_ref + 54 * S],
        radius=6 * S,
        fill=PVC_FILL,
        outline=PVC_STROKE,
        width=int(1.8 * S),
    )

    # Forward beam direction arrow at top
    draw.line([(boom_cx, y_dir - 42 * S), (boom_cx, y_dir - 68 * S)], fill=HUB_BLUE, width=int(2.4 * S))
    draw_arrow_head(draw, (boom_cx, y_dir - 72 * S), (0, -1), HUB_BLUE, size=9)
    draw_centered_text(draw, boom_cx, y_dir - 90 * S, "BEAM DIRECTION", font(FONT_BOLD, 11), HUB_BLUE)

    # Boom spacing label cleanly centered next to PVC pipe
    f_sp = font(FONT_MED, 11)
    draw_pill(draw, boom_cx - 26 * S, (y_dir + y_de) / 2 + 12 * S, '19.5" spacing', f_sp, TEXT_MUTED, BG, CARD_BORDER, align="right")
    draw_pill(draw, boom_cx - 26 * S, (y_de + y_ref) / 2 - 4 * S, '19.5" spacing', f_sp, TEXT_MUTED, BG, CARD_BORDER, align="right")

    # Scale: 15.5" * 2 + 3.0" = 34.0" total -> fits nicely in ~640px (~18.8 px/in)
    px_per_in = 18.6 * S

    # Director: 3.0" hub, 13.5" exit-to-fold (30.0" overall)
    draw_folded_element(
        draw,
        boom_cx,
        y_dir,
        hub_w_in=3.0,
        exit_to_fold_in=13.5,
        px_per_in=px_per_in,
        name="Director",
        overall_in=30.0,
        cut_label='from 40.25" cut',
        show_detail_callouts=True,
    )

    # Driven Element: 4.1" RearHub, 14.5" exit-to-fold (33.1" overall)
    draw_folded_element(
        draw,
        boom_cx,
        y_de,
        hub_w_in=4.1,
        exit_to_fold_in=14.5,
        px_per_in=px_per_in,
        name="Driven Element",
        overall_in=33.1,
        cut_label='from 43.5" cut (0.5" gap)',
        show_detail_callouts=False,
    )

    # Reflector: 3.0" hub, 15.5" exit-to-fold (34.0" overall)
    draw_folded_element(
        draw,
        boom_cx,
        y_ref,
        hub_w_in=3.0,
        exit_to_fold_in=15.5,
        px_per_in=px_per_in,
        name="Reflector",
        overall_in=34.0,
        cut_label='from 45.75" cut',
        show_detail_callouts=False,
    )

    # Quick-reference pill box at bottom of Left Panel
    note_y0 = ly1 - 78 * S
    draw.rounded_rectangle(
        [lx0 + 20 * S, note_y0, lx1 - 20 * S, ly1 - 16 * S],
        radius=8 * S,
        fill=BG,
        outline=CARD_BORDER,
        width=int(1.4 * S),
    )
    f_nb = font(FONT_BOLD, 12)
    f_nr = font(FONT_REG, 12)
    draw.text((lx0 + 34 * S, note_y0 + 10 * S), "Why deeper folds than a straight-cut Yagi?", font=f_nb, fill=TEXT_DARK)
    draw.text(
        (lx0 + 34 * S, note_y0 + 29 * S),
        "A 180° folded steel tip adds capacitive end-loading (~70% electrical shortening), so folding ~5.1\"–5.9\" per side",
        font=f_nr,
        fill=TEXT_MUTED,
    )
    draw.text(
        (lx0 + 34 * S, note_y0 + 45 * S),
        "tunes right into 144–150 MHz. Mark each blade once with a paint pen for < 30 s repeatable field swaps.",
        font=f_nr,
        fill=TEXT_MUTED,
    )

    # =========================================================================
    # RIGHT PANEL: Measured NanoVNA VSWR Graph
    # =========================================================================
    rx0, ry0, rx1, ry1 = 785 * S, 96 * S, 1568 * S, 772 * S
    draw.rounded_rectangle([rx0, ry0, rx1, ry1], radius=12 * S, fill=PANEL_BG, outline=CARD_BORDER, width=int(1.6 * S))

    draw.text((rx0 + 22 * S, ry0 + 16 * S), "2. Measured NanoVNA VSWR Sweep (140–152 MHz)", font=f_panel, fill=HUB_BLUE_DARK)
    draw.text(
        (rx0 + 22 * S, ry0 + 40 * S),
        'Measured with 15.5" Ref / 14.5" DE / 13.5" Dir (unchanged 5.0" hairpin match)',
        font=f_psub,
        fill=TEXT_MUTED,
    )

    # Plot bounding box
    px0, py0, px1, py1 = rx0 + 74 * S, ry0 + 82 * S, rx1 - 28 * S, ry0 + 506 * S
    f_min, f_max = 140.0, 152.0
    s_min, s_max = 1.0, 3.5

    def fx(f: float) -> float:
        return px0 + (f - f_min) / (f_max - f_min) * (px1 - px0)

    def sy(swr: float) -> float:
        return py1 - (swr - s_min) / (s_max - s_min) * (py1 - py0)

    # Plot background
    draw.rectangle([px0, py0, px1, py1], fill=BG, outline=CARD_BORDER, width=int(1.6 * S))

    # Shaded frequency bands
    # 2m Amateur (144 - 148 MHz) in soft green
    draw.rectangle([fx(144.0), py0 + 2 * S, fx(148.0), py1 - 2 * S], fill=(236, 253, 245))
    # VHF FM / Repeater & Simplex (148 - 150.5 MHz) in soft blue
    draw.rectangle([fx(148.0), py0 + 2 * S, fx(150.5), py1 - 2 * S], fill=HUB_BLUE_PALE)

    # Top band labels inside plot
    f_band = font(FONT_BOLD, 11)
    draw_centered_text(draw, (fx(144.0) + fx(148.0)) / 2, py0 + 10 * S, "2m Amateur (144–148)", f_band, GREEN_TEXT)
    draw_centered_text(draw, (fx(148.0) + fx(150.5)) / 2, py0 + 10 * S, "148–150.5", f_band, HUB_BLUE_DARK)

    # Grid lines & axis ticks
    f_tick = font(FONT_REG, 12)
    for swr_val in [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]:
        y = sy(swr_val)
        if swr_val not in (1.0, 3.5):
            draw.line([(px0, y), (px1, y)], fill=GRID_FAINT if swr_val not in (2.0, 2.5) else GRID_LINE, width=int(1.2 * S))
        lbl = f"{swr_val:.1f}:1"
        bb = draw.textbbox((0, 0), lbl, font=f_tick)
        draw.text((px0 - (bb[2] - bb[0]) - 10 * S, y - (bb[3] - bb[1]) / 2 - bb[1]), lbl, font=f_tick, fill=TEXT_MUTED)

    for freq_val in range(140, 153, 2):
        x = fx(float(freq_val))
        if freq_val not in (140, 152):
            draw.line([(x, py0), (x, py1)], fill=GRID_FAINT, width=int(1.2 * S))
        lbl = f"{freq_val}"
        draw_centered_text(draw, x, py1 + 10 * S, lbl, f_tick, TEXT_MUTED)

    draw_centered_text(draw, (px0 + px1) / 2, py1 + 32 * S, "Frequency (MHz)", font(FONT_BOLD, 13), TEXT_DARK)

    # Reference threshold lines (2.0:1 and 2.5:1) with labels in open right-side space
    y_20 = sy(2.0)
    draw_dashed_line(draw, (px0, y_20), (px1, y_20), GREEN_STROKE, width=1.6, dash=8, gap=5)
    draw_pill(draw, px1 - 8 * S, y_20 + 15 * S, "2.0:1 (89% pwr · 0.5 dB)", font(FONT_MED, 10), GREEN_TEXT, GREEN_FILL, GREEN_STROKE, align="right")

    y_25 = sy(2.5)
    draw_dashed_line(draw, (px0, y_25), (px1, y_25), AMBER_STROKE, width=1.4, dash=6, gap=6)
    draw_pill(draw, fx(145.8), y_25 - 15 * S, "2.5:1 (82% pwr · 0.9 dB)", font(FONT_MED, 10), AMBER_TEXT, AMBER_FILL, AMBER_STROKE, align="center")

    # Compute SWR points from S11
    swr_pts = []
    for f_mhz, re, im in SWEEP_S11:
        mag = math.hypot(re, im)
        swr = (1.0 + mag) / (1.0 - mag)
        swr_pts.append((f_mhz, swr, mag))

    # Draw smooth anti-aliased polyline
    poly_pts = [(fx(f), sy(s)) for f, s, _ in swr_pts]
    for k in range(len(poly_pts) - 1):
        draw.line([poly_pts[k], poly_pts[k + 1]], fill=HUB_BLUE, width=int(3.6 * S))

    # Highlight key measured markers on the curve (all placed in open white space)
    def point_near(target_f: float):
        return min(swr_pts, key=lambda p: abs(p[0] - target_f))

    f_m = font(FONT_BOLD, 11)
    markers = [
        # (target_f, label, dx_px, dy_px, align, color_fg, color_bg, color_bd)
        (145.88, "145.9 MHz · 1.60:1 (min)", 0, 38, "center", GREEN_TEXT, GREEN_FILL, GREEN_STROKE),
        (143.96, "144.0 · 1.80:1", -16, 36, "right", HUB_BLUE_DARK, BG, HUB_BLUE),
        (148.04, "148.0 · 1.91:1", -12, -36, "right", HUB_BLUE_DARK, BG, HUB_BLUE),
        (149.96, "150.0 · 2.45:1", -14, -34, "right", AMBER_TEXT, AMBER_FILL, AMBER_STROKE),
        (140.00, "140.0 · 2.63:1", 20, -30, "left", AMBER_TEXT, AMBER_FILL, AMBER_STROKE),
    ]

    for tf, lbl, dx, dy, align, fg, bg, bd in markers:
        fm, sm, _ = point_near(tf)
        mx, my = fx(fm), sy(sm)
        lx, ly = mx + dx * S, my + dy * S
        draw.line([(mx, my), (lx, ly)], fill=bd, width=int(1.6 * S))
        r = 5.5 * S
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=bd, outline=BG, width=2 * S)
        draw_pill(draw, lx, ly, lbl, f_m, fg, bg, bd, align=align)

    # Bottom summary metric cards inside Right Panel
    card_y0 = py1 + 60 * S
    card_y1 = ry1 - 16 * S
    cards = [
        ("Best Match", "1.60:1", "at 145.9 MHz · 95% power", GREEN_TEXT, GREEN_FILL, GREEN_STROKE),
        ("< 2.0:1 Bandwidth", "6.1 MHz", "142.3 – 148.4 MHz (< 0.5 dB loss)", HUB_BLUE_DARK, HUB_BLUE_PALE, HUB_BLUE),
        ("Full Usable Span", "10.5 MHz", "140.0 – 150.5 MHz (≤ 2.63:1)", AMBER_TEXT, AMBER_FILL, AMBER_STROKE),
    ]
    gap = 12 * S
    cw = ((rx1 - 20 * S) - (rx0 + 20 * S) - 2 * gap) / 3
    for i, (k_lbl, big_val, sub_lbl, fg, bg, bd) in enumerate(cards):
        cx0 = rx0 + 20 * S + i * (cw + gap)
        cx1 = cx0 + cw
        draw.rounded_rectangle([cx0, card_y0, cx1, card_y1], radius=8 * S, fill=bg, outline=bd, width=int(1.4 * S))
        draw_centered_text(draw, (cx0 + cx1) / 2, card_y0 + 10 * S, k_lbl, font(FONT_BOLD, 12), fg)
        draw_centered_text(draw, (cx0 + cx1) / 2, card_y0 + 30 * S, big_val, font(FONT_BOLD, 22), TEXT_DARK)
        draw_centered_text(draw, (cx0 + cx1) / 2, card_y0 + 62 * S, sub_lbl, font(FONT_REG, 11), TEXT_MUTED)

    # =========================================================================
    # BOTTOM FULL-WIDTH TIP BANNER
    # =========================================================================
    by0, by1 = 788 * S, H - 24 * S
    draw.rounded_rectangle([32 * S, by0, W - 32 * S, by1], radius=10 * S, fill=TIP_BG, outline=TIP_BORDER, width=int(1.6 * S))
    f_tb = font(FONT_BOLD, 13)
    f_tr = font(FONT_REG, 13)
    draw.text((50 * S, by0 + 13 * S), "Field Tip:", font=f_tb, fill=AMBER_TEXT)
    draw.text(
        (114 * S, by0 + 13 * S),
        'Need wider band-edge balance across 139–150.5 MHz? Slide the Driven Element out ~0.25"–0.5" (to ~14.75"–15.0" from hub exit) for a flatter ~2.0–2.4:1 sweep across the entire 11.5 MHz span.',
        font=f_tr,
        fill=AMBER_TEXT,
    )

    # Downsample 2x -> final 1600x860 PNG
    out = img.resize((W // S, H // S), Image.Resampling.LANCZOS)
    out_path = Path(__file__).resolve().parent.parent / "parts" / "band-clips" / "dual_band_tuning.png"
    out.save(out_path, "PNG", optimize=True)
    print(f"Wrote {out_path} ({out.size[0]}x{out.size[1]})")


if __name__ == "__main__":
    main()
