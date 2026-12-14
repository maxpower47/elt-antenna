#!/usr/bin/env python3
"""Generate crisp, supersampled feedpoint & hairpin wiring diagram (feedpoint_wiring.png)."""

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

# Matching palette with boom_diagram.png (clean white card for Light & Dark GitHub themes)
BG = (255, 255, 255)
PANEL_BG = (248, 250, 252)
CARD_BORDER = (226, 232, 240)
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
TAPE_TEXT = (146, 64, 14)
PAD_METAL = (203, 213, 225)
PAD_STROKE = (71, 85, 105)
SOLDER_SILVER = (148, 163, 184)
SOLDER_LIGHT = (241, 245, 249)
HAIRPIN_RED = (220, 38, 38)
COAX_DARK = (30, 41, 59)
COPPER = (194, 65, 12)
COPPER_LIGHT = (251, 146, 60)
SHIELD_GRAY = (100, 116, 139)
DIVIDER_ORANGE = (234, 88, 12)
COVER_TEAL = (13, 148, 136)
TIP_BG = (255, 251, 235)
TIP_BORDER = (252, 211, 77)
TIP_TEXT = (146, 64, 14)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size * S)


def draw_dashed_line(draw: ImageDraw.ImageDraw, p0, p1, fill, width, dash=8, gap=6):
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


def draw_dashed_rect(draw: ImageDraw.ImageDraw, box, fill, width=2, dash=10, gap=7):
    x0, y0, x1, y1 = box
    draw_dashed_line(draw, (x0, y0), (x1, y0), fill, width, dash, gap)
    draw_dashed_line(draw, (x1, y0), (x1, y1), fill, width, dash, gap)
    draw_dashed_line(draw, (x1, y1), (x0, y1), fill, width, dash, gap)
    draw_dashed_line(draw, (x0, y1), (x0, y0), fill, width, dash, gap)


def draw_arrow_head(draw: ImageDraw.ImageDraw, tip, direction, color, size=10):
    tx, ty = tip
    dx, dy = direction
    mag = math.hypot(dx, dy)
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


def draw_badge(draw: ImageDraw.ImageDraw, cx, cy, num: str, bg=HUB_BLUE, fg=BG, r=14):
    r_px = r * S
    draw.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=bg, outline=BG, width=2 * S)
    f = font(FONT_BOLD, 15)
    bb = draw.textbbox((0, 0), num, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    draw.text((cx - tw / 2, cy - th / 2 - bb[1]), num, font=f, fill=fg)


def draw_text_pill(draw: ImageDraw.ImageDraw, x, y, text, fnt, color, align="left", border=None):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if align == "center":
        tx = x - tw / 2
    elif align == "right":
        tx = x - tw
    else:
        tx = x
    pad_x, pad_y = 6 * S, 3 * S
    draw.rounded_rectangle(
        [tx - pad_x, y - pad_y, tx + tw + pad_x, y + th + pad_y],
        radius=5 * S,
        fill=BG,
        outline=border,
        width=int(1.2 * S) if border else 0,
    )
    draw.text((tx, y - bb[1]), text, font=fnt, fill=color)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        test = f"{cur} {w}".strip()
        bb = draw.textbbox((0, 0), test, font=fnt)
        if bb[2] - bb[0] <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_solder_joint(draw: ImageDraw.ImageDraw, cx, cy, r=11):
    r_px = r * S
    draw.ellipse([cx - r_px, cy - r_px, cx + r_px, cy + r_px], fill=SOLDER_SILVER, outline=COAX_DARK, width=2 * S)
    # Specular highlight
    hr = r_px * 0.42
    draw.ellipse([cx - r_px * 0.42, cy - r_px * 0.42, cx - r_px * 0.42 + hr, cy - r_px * 0.42 + hr], fill=SOLDER_LIGHT)


def draw_c_clip(draw: ImageDraw.ImageDraw, cx, cy, orientation="top"):
    """Draw a molded underside wire C-clip on RearHub."""
    w, h = 24 * S, 24 * S
    draw.rounded_rectangle(
        [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
        radius=6 * S,
        fill=HUB_BLUE,
        outline=HUB_BLUE_DARK,
        width=2 * S,
    )
    # Inner U-channel gripping the red hairpin wire
    iw = 14 * S
    if orientation == "top":
        draw.rectangle([cx - iw / 2, cy - 5 * S, cx + iw / 2, cy + h / 2 + 1 * S], fill=HUB_BLUE_PALE)
    else:
        draw.rectangle([cx - iw / 2, cy - h / 2 - 1 * S, cx + iw / 2, cy + 5 * S], fill=HUB_BLUE_PALE)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Outer card
    draw.rounded_rectangle(
        [16 * S, 16 * S, W - 16 * S, H - 16 * S],
        radius=16 * S,
        fill=BG,
        outline=CARD_BORDER,
        width=2 * S,
    )

    # Header bar
    draw.rounded_rectangle(
        [18 * S, 18 * S, W - 18 * S, 110 * S],
        radius=14 * S,
        fill=PANEL_BG,
    )
    draw.line([(18 * S, 110 * S), (W - 18 * S, 110 * S)], fill=CARD_BORDER, width=2 * S)
    draw.text(
        (44 * S, 32 * S),
        'Driven Element Feedpoint & 5.0" Hairpin Match Wiring (RearHub Underside View)',
        font=font(FONT_BOLD, 26),
        fill=TEXT_DARK,
    )
    draw.text(
        (44 * S, 72 * S),
        'RG-8X Coax + 5.0" (127 mm) 14–16 AWG Hairpin Across 0.5" (12.7 mm) Divider   •   121.5 MHz NanoVNA-Verified',
        font=font(FONT_REG, 16),
        fill=TEXT_MUTED,
    )

    # Subtle engineering grid in left diagram area
    for gx in range(56, 1080, 60):
        draw.line([(gx * S, 128 * S), (gx * S, 765 * S)], fill=GRID_FAINT, width=1 * S)
    for gy in range(150, 765, 60):
        draw.line([(40 * S, gy * S), (1085 * S, gy * S)], fill=GRID_FAINT, width=1 * S)

    # Center coordinates of the RearHub feedpoint
    cx, cy = 580 * S, 455 * S

    # Direction orientation pills at top of drawing zone
    draw_text_pill(draw, 85 * S, 134 * S, "REAR (to Reflector & Radio)", font(FONT_BOLD, 13), TEXT_MUTED, align="left", border=CARD_BORDER)
    draw_text_pill(draw, 1045 * S, 134 * S, "FRONT (Hinge & Director)", font(FONT_BOLD, 13), TEXT_MUTED, align="right", border=CARD_BORDER)

    # 1. Rear 3/4" PVC Boom Pipe entering from the left
    pvc_h = 84 * S
    draw.rectangle([60 * S, cy - pvc_h / 2, 330 * S, cy + pvc_h / 2], fill=PVC_FILL, outline=PVC_STROKE, width=2 * S)
    draw.line([(64 * S, cy - 22 * S), (326 * S, cy - 22 * S)], fill=BG, width=4 * S)
    draw_text_pill(draw, 145 * S, cy - 68 * S, '3/4" PVC Rear Boom', font(FONT_MED, 13), TEXT_MUTED, align="center")

    # 2. RearHub Body (4-finger collet + main barrel + cross-arms + hinge knuckles on right)
    barrel_h = 128 * S
    # Rear 4-finger collet section
    draw.rounded_rectangle(
        [240 * S, cy - barrel_h / 2 + 6 * S, 385 * S, cy + barrel_h / 2 - 6 * S],
        radius=8 * S,
        fill=HUB_BLUE_LIGHT,
        outline=HUB_BLUE,
        width=int(2.5 * S),
    )
    # Collet slit lines
    draw.line([(242 * S, cy), (355 * S, cy)], fill=HUB_BLUE, width=2 * S)
    # Collet zip ties (2 black bands)
    for ztx in (272 * S, 326 * S):
        draw.rounded_rectangle(
            [ztx - 9 * S, cy - barrel_h / 2 + 2 * S, ztx + 9 * S, cy + barrel_h / 2 - 2 * S],
            radius=3 * S,
            fill=COAX_DARK,
            outline=TEXT_DARK,
            width=1 * S,
        )

    # Main RearHub Barrel (from collet to hinge split)
    draw.rounded_rectangle(
        [375 * S, cy - barrel_h / 2, 955 * S, cy + barrel_h / 2],
        radius=12 * S,
        fill=HUB_BLUE_PALE,
        outline=HUB_BLUE,
        width=int(2.5 * S),
    )
    # Subtle hinge knuckle preview on far right
    draw.rounded_rectangle(
        [955 * S, cy - 52 * S, 1020 * S, cy - 22 * S],
        radius=6 * S,
        fill=HUB_BLUE_LIGHT,
        outline=HUB_BLUE,
        width=2 * S,
    )
    draw.rounded_rectangle(
        [955 * S, cy + 22 * S, 1020 * S, cy + 52 * S],
        radius=6 * S,
        fill=HUB_BLUE_LIGHT,
        outline=HUB_BLUE,
        width=2 * S,
    )
    draw.rounded_rectangle(
        [975 * S, cy - 20 * S, 1048 * S, cy + 20 * S],
        radius=6 * S,
        fill=PVC_FILL,
        outline=PVC_STROKE,
        width=2 * S,
    )
    draw_text_pill(draw, 1002 * S, cy + 68 * S, "180° Hinge", font(FONT_MED, 13), TEXT_MUTED, align="center")

    # Cross-arms (extending up and down to hold Driven Element halves)
    arm_hw = 54 * S
    draw.rounded_rectangle(
        [cx - arm_hw, 175 * S, cx + arm_hw, 735 * S],
        radius=12 * S,
        fill=HUB_BLUE_LIGHT,
        outline=HUB_BLUE,
        width=int(2.5 * S),
    )

    # 3. Two 1" Steel Tape-Measure Driven Element Halves (upper & lower)
    blade_hw = 38 * S
    gap_half = 34 * S  # Represents 0.5" (12.7 mm) insulating divider gap
    pad_len = 56 * S   # Represents ~1/2" sanded & pre-tinned steel solder pad

    def draw_driven_half(y_inner, y_outer, is_upper: bool):
        y_top = min(y_inner, y_outer)
        y_bot = max(y_inner, y_outer)
        # Yellow painted steel blade
        draw.rectangle([cx - blade_hw, y_top, cx + blade_hw, y_bot], fill=TAPE_FILL, outline=TAPE_STROKE, width=2 * S)
        # Subtle graduation marks along left edge (away from sanded pad)
        if is_upper:
            gy = y_top + 14 * S
            while gy < y_inner - pad_len - 10 * S:
                draw.line([(cx - blade_hw + 2 * S, gy), (cx - blade_hw + 14 * S, gy)], fill=(217, 119, 6), width=int(1.5 * S))
                gy += 18 * S
            # Sanded/pre-tinned bright steel solder pad at inner tip
            draw.rectangle([cx - blade_hw + 2 * S, y_inner - pad_len, cx + blade_hw - 2 * S, y_inner], fill=PAD_METAL, outline=PAD_STROKE, width=2 * S)
            # Subtle brushed/sanded hatching
            for hx in range(int(cx - blade_hw + 10 * S), int(cx + blade_hw - 6 * S), 10 * S):
                draw.line([(hx, y_inner - pad_len + 4 * S), (hx, y_inner - 4 * S)], fill=(226, 232, 240), width=1 * S)
        else:
            gy = y_inner + pad_len + 14 * S
            while gy < y_bot - 10 * S:
                draw.line([(cx - blade_hw + 2 * S, gy), (cx - blade_hw + 14 * S, gy)], fill=(217, 119, 6), width=int(1.5 * S))
                gy += 18 * S
            draw.rectangle([cx - blade_hw + 2 * S, y_inner, cx + blade_hw - 2 * S, y_inner + pad_len], fill=PAD_METAL, outline=PAD_STROKE, width=2 * S)
            for hx in range(int(cx - blade_hw + 10 * S), int(cx + blade_hw - 6 * S), 10 * S):
                draw.line([(hx, y_inner + 4 * S), (hx, y_inner + pad_len - 4 * S)], fill=(226, 232, 240), width=1 * S)

    draw_driven_half(cy - gap_half, 158 * S, is_upper=True)
    draw_driven_half(cy + gap_half, 752 * S, is_upper=False)

    # Zip ties clamping the driven blades onto the cross-arms (2 per arm)
    for zty in (215 * S, 275 * S, 635 * S, 695 * S):
        draw.rounded_rectangle(
            [cx - arm_hw - 4 * S, zty - 8 * S, cx + arm_hw + 4 * S, zty + 8 * S],
            radius=3 * S,
            fill=COAX_DARK,
            outline=TEXT_DARK,
            width=1 * S,
        )

    # 4. 0.5" (12.7 mm) Orange Insulating Center Divider (2 centered lines fitting cleanly inside!)
    draw.rounded_rectangle(
        [cx - blade_hw - 8 * S, cy - gap_half + 4 * S, cx + blade_hw + 8 * S, cy + gap_half - 4 * S],
        radius=6 * S,
        fill=DIVIDER_ORANGE,
        outline=TEXT_DARK,
        width=2 * S,
    )
    f_div1 = font(FONT_BOLD, 12)
    f_div2 = font(FONT_BOLD, 11)
    d1, d2 = '0.5" (12.7 mm)', "DIVIDER"
    bb1 = draw.textbbox((0, 0), d1, font=f_div1)
    bb2 = draw.textbbox((0, 0), d2, font=f_div2)
    draw.text((cx - (bb1[2] - bb1[0]) / 2, cy - 17 * S - bb1[1]), d1, font=f_div1, fill=BG)
    draw.text((cx - (bb2[2] - bb2[0]) / 2, cy + 3 * S - bb2[1]), d2, font=f_div2, fill=BG)

    # 5. Rear Molded Coax Strain-Relief Clip + RG-8X Coax & Stripped Leads
    clip_x0, clip_x1 = 415 * S, 468 * S
    # Coax jacket coming from left along underside of boom into strain relief clip
    draw.line([(60 * S, cy), (495 * S, cy)], fill=COAX_DARK, width=16 * S)
    draw.line([(60 * S, cy - 3 * S), (492 * S, cy - 3 * S)], fill=(71, 85, 105), width=3 * S)
    # Molded blue strain-relief clip gripping the coax jacket
    draw.rounded_rectangle(
        [clip_x0, cy - 24 * S, clip_x1, cy + 24 * S],
        radius=6 * S,
        fill=HUB_BLUE,
        outline=HUB_BLUE_DARK,
        width=2 * S,
    )
    draw.rectangle([clip_x0 + 6 * S, cy - 10 * S, clip_x1 - 6 * S, cy + 10 * S], fill=COAX_DARK)

    # Solder pad target points
    pad_top_coax = (cx - 12 * S, cy - gap_half - 28 * S)
    pad_bot_coax = (cx - 12 * S, cy + gap_half + 28 * S)
    pad_top_hp = (cx + 14 * S, cy - gap_half - 28 * S)
    pad_bot_hp = (cx + 14 * S, cy + gap_half + 28 * S)

    # White dielectric core + Copper center conductor -> Upper solder pad
    center_pts = [
        (495 * S, cy - 4 * S),
        (522 * S, cy - 20 * S),
        (536 * S, cy - gap_half - 28 * S),
        pad_top_coax,
    ]
    # White dielectric insulation on first segment
    draw.line(center_pts[:3], fill=BG, width=8 * S, joint="curve")
    draw.line(center_pts[:3], fill=PVC_STROKE, width=1 * S, joint="curve")
    # Bare copper inner wire
    draw.line(center_pts, fill=COPPER, width=5 * S, joint="curve")
    draw.line(center_pts, fill=COPPER_LIGHT, width=2 * S, joint="curve")

    # Braided shield twisted pigtail -> Lower solder pad
    shield_pts = [
        (495 * S, cy + 4 * S),
        (522 * S, cy + 20 * S),
        (536 * S, cy + gap_half + 28 * S),
        pad_bot_coax,
    ]
    draw.line(shield_pts, fill=COAX_DARK, width=8 * S, joint="curve")
    draw.line(shield_pts, fill=PAD_METAL, width=5 * S, joint="curve")

    # 6. Molded Underside Hairpin Clips (2 side C-clips + 1 front J-hook)
    cclip_x = 770 * S
    hp_y_off = 44 * S
    draw_c_clip(draw, cclip_x, cy - hp_y_off, orientation="top")
    draw_c_clip(draw, cclip_x, cy + hp_y_off, orientation="bottom")

    # Front J-Hook gripping the hairpin apex
    jhook_x = 895 * S
    draw.rounded_rectangle(
        [jhook_x - 10 * S, cy - 24 * S, jhook_x + 22 * S, cy + 24 * S],
        radius=8 * S,
        fill=HUB_BLUE,
        outline=HUB_BLUE_DARK,
        width=2 * S,
    )
    draw.rounded_rectangle(
        [jhook_x - 12 * S, cy - 12 * S, jhook_x + 8 * S, cy + 12 * S],
        radius=5 * S,
        fill=HUB_BLUE_PALE,
    )

    # 7. 5.0" (127 mm) 14-16 AWG Red Insulated Hairpin Match Smooth U-Loop
    hp_pts = [
        pad_top_hp,
        (cx + 58 * S, cy - gap_half - 28 * S),
        (695 * S, cy - hp_y_off),
        (cclip_x, cy - hp_y_off),
        (850 * S, cy - hp_y_off),
        (882 * S, cy - 28 * S),
        (892 * S, cy),
        (882 * S, cy + 28 * S),
        (850 * S, cy + hp_y_off),
        (cclip_x, cy + hp_y_off),
        (695 * S, cy + hp_y_off),
        (cx + 58 * S, cy + gap_half + 28 * S),
        pad_bot_hp,
    ]
    draw.line(hp_pts, fill=(153, 27, 27), width=10 * S, joint="curve")
    draw.line(hp_pts, fill=HAIRPIN_RED, width=7 * S, joint="curve")

    # Draw shiny solder joints right over both pad connection points (coax + hairpin on same pad)
    draw_solder_joint(draw, pad_top_coax[0], pad_top_coax[1], r=9)
    draw_solder_joint(draw, pad_top_hp[0], pad_top_hp[1], r=9)
    draw_solder_joint(draw, pad_bot_coax[0], pad_bot_coax[1], r=9)
    draw_solder_joint(draw, pad_bot_hp[0], pad_bot_hp[1], r=9)
    # Connect paired joints with a subtle solder bridge bar across the tinned pad
    draw.line([pad_top_coax, pad_top_hp], fill=SOLDER_SILVER, width=6 * S)
    draw.line([pad_bot_coax, pad_bot_hp], fill=SOLDER_SILVER, width=6 * S)
    draw_solder_joint(draw, pad_top_coax[0], pad_top_coax[1], r=8)
    draw_solder_joint(draw, pad_top_hp[0], pad_top_hp[1], r=8)
    draw_solder_joint(draw, pad_bot_coax[0], pad_bot_coax[1], r=8)
    draw_solder_joint(draw, pad_bot_hp[0], pad_bot_hp[1], r=8)

    # 8. Dashed FeedCover Snap-On Envelope (shows exact coverage area between inner zip ties!)
    cov_box = (474 * S, cy - 152 * S, 935 * S, cy + 152 * S)
    draw_dashed_rect(draw, cov_box, fill=COVER_TEAL, width=2.2, dash=10, gap=7)
    draw_text_pill(
        draw,
        795 * S,
        cy - 178 * S,
        "FeedCover snap-on zone (clears inner zip ties)",
        font(FONT_BOLD, 13),
        COVER_TEAL,
        align="center",
        border=COVER_TEAL,
    )

    # 9. Clean Diagram Callout Labels + Leader Lines + Step Badges (1..5)
    f_lbl = font(FONT_BOLD, 14)
    f_sub = font(FONT_REG, 13)

    # Driven element labels
    draw_text_pill(draw, cx, 134 * S, 'Driven Half #1 (21.5")', font(FONT_BOLD, 14), TAPE_TEXT, align="center")
    draw_text_pill(draw, cx, 756 * S, 'Driven Half #2 (21.5")', font(FONT_BOLD, 14), TAPE_TEXT, align="center")

    # Badge 1: Sanded & pre-tinned pad callout (upper-left of cross-arm)
    draw.line([(452 * S, 326 * S), (cx - blade_hw - 2 * S, cy - gap_half - 28 * S)], fill=PAD_STROKE, width=2 * S)
    draw_text_pill(draw, 434 * S, 308 * S, 'Sanded & pre-tinned (~1/2")', f_lbl, TEXT_DARK, align="right")
    draw_text_pill(draw, 434 * S, 328 * S, "bare steel solder pads", f_sub, TEXT_MUTED, align="right")
    draw_badge(draw, 456 * S, 326 * S, "1", r=13)

    # Badge 2: RG-8X Coax + Strain-relief clip (left-below coax)
    draw.line([(441 * S, cy + 28 * S), (441 * S, cy + 92 * S)], fill=HUB_BLUE, width=2 * S)
    draw_text_pill(draw, 398 * S, cy + 98 * S, "RG-8X Coax + Strain-Relief Clip", f_lbl, COAX_DARK, align="center")
    draw_badge(draw, 441 * S, cy + 72 * S, "2", r=13)

    # Badge 3: Center conductor & Shield callouts
    draw.line([(494 * S, 378 * S), (528 * S, cy - 52 * S)], fill=COPPER, width=2 * S)
    draw_text_pill(draw, 472 * S, 368 * S, "Center Conductor", f_lbl, COPPER, align="right")
    draw_badge(draw, 494 * S, 378 * S, "3", r=13)

    draw.line([(500 * S, cy + 168 * S), (528 * S, cy + 62 * S)], fill=SHIELD_GRAY, width=2 * S)
    draw_text_pill(draw, 490 * S, cy + 162 * S, "Braided Shield", f_lbl, SHIELD_GRAY, align="right")

    # Badge 4: 5.0" Hairpin Match + Side C-clips + Front J-hook
    draw_text_pill(draw, 775 * S, cy - 114 * S, '5.0" (127 mm) Hairpin Match', f_lbl, HAIRPIN_RED, align="center")
    draw_text_pill(draw, 775 * S, cy - 94 * S, "14–16 AWG insulated wire (smooth U)", f_sub, TEXT_MUTED, align="center")
    draw.line([(770 * S, cy - 68 * S), (770 * S, cy - hp_y_off - 14 * S)], fill=HAIRPIN_RED, width=2 * S)
    draw_badge(draw, 775 * S, cy, "4", bg=HAIRPIN_RED, r=14)

    # Side C-clip & Front J-hook callouts below hairpin (cleanly clear of dashed FeedCover edge!)
    draw.line([(770 * S, cy + hp_y_off + 14 * S), (745 * S, cy + 96 * S)], fill=HUB_BLUE, width=2 * S)
    draw_text_pill(draw, 735 * S, cy + 100 * S, "Molded Side C-Clips", f_lbl, HUB_BLUE_DARK, align="center")

    draw.line([(895 * S, cy + 26 * S), (885 * S, cy + 100 * S)], fill=HUB_BLUE, width=2 * S)
    draw_text_pill(draw, 878 * S, cy + 100 * S, "Front J-Hook", f_lbl, HUB_BLUE_DARK, align="center")

    # Badge 5: FeedCover badge on dashed outline corner
    draw_badge(draw, 935 * S, cy - 152 * S, "5", bg=COVER_TEAL, r=13)

    # Zip-tie callout on upper cross-arm
    draw.line([(cx + arm_hw + 6 * S, 215 * S), (cx + arm_hw + 44 * S, 215 * S)], fill=COAX_DARK, width=2 * S)
    draw_text_pill(draw, cx + arm_hw + 50 * S, 205 * S, "4.8 mm Zip Ties (2/arm)", f_sub, TEXT_MUTED, align="left")

    # 10. Right-Hand Step-by-Step Instructions Panel
    px0, py0, px1, py1 = 1110 * S, 132 * S, 1558 * S, 766 * S
    draw.rounded_rectangle([px0, py0, px1, py1], radius=12 * S, fill=PANEL_BG, outline=CARD_BORDER, width=2 * S)
    draw.text((px0 + 22 * S, py0 + 18 * S), "WIRING STEPS", font=font(FONT_BOLD, 18), fill=TEXT_DARK)
    draw.line([(px0 + 20 * S, py0 + 48 * S), (px1 - 20 * S, py0 + 48 * S)], fill=CARD_BORDER, width=int(1.5 * S))

    steps = [
        ("1", HUB_BLUE, "Prep Driven Blades", "Sand ~1/2\" of paint off both inner driven blade tips down to bright bare steel and pre-tin both pads with rosin-core solder."),
        ("2", HUB_BLUE, "Seat RG-8X Coax", "Snap RG-8X coax into RearHub's rear strain-relief clip. Strip the outer jacket cleanly and twist the braided shield into a short pigtail."),
        ("3", HUB_BLUE, "Solder Coax Leads", "Solder the coax center conductor to one tinned blade pad and the braided shield to the opposite blade across the 0.5\" divider."),
        ("4", HAIRPIN_RED, 'Solder & Clip 5.0" Hairpin', 'Solder the 5.0" (127 mm) 14–16 AWG insulated hairpin across those same two pads. Press legs into both side C-clips and hook the loop apex into the front J-hook.'),
        ("5", COVER_TEAL, "Snap On FeedCover", "Verify zero stray wire strands bridge the 0.5\" gap, then snap FeedCover straight onto the barrel until both wings click locked."),
    ]

    sy = py0 + 66 * S
    f_st_title = font(FONT_BOLD, 15)
    f_st_body = font(FONT_REG, 13)
    body_max_w = (px1 - px0) - 72 * S

    for num, col, title, body in steps:
        draw_badge(draw, px0 + 34 * S, sy + 12 * S, num, bg=col, r=13)
        draw.text((px0 + 56 * S, sy), title, font=f_st_title, fill=TEXT_DARK)
        sy += 24 * S
        for line in wrap_text(draw, body, f_st_body, body_max_w):
            draw.text((px0 + 56 * S, sy), line, font=f_st_body, fill=TEXT_MUTED)
            sy += 19 * S
        sy += 12 * S

    # Bottom Wiring Tip box inside the right panel
    tip_y0 = py1 - 102 * S
    draw.rounded_rectangle(
        [px0 + 18 * S, tip_y0, px1 - 18 * S, py1 - 16 * S],
        radius=8 * S,
        fill=TIP_BG,
        outline=TIP_BORDER,
        width=int(1.8 * S),
    )
    draw.text((px0 + 30 * S, tip_y0 + 10 * S), "WIRING NOTES:", font=font(FONT_BOLD, 13), fill=TIP_TEXT)
    tip_lines = wrap_text(
        draw,
        "Keep the hairpin in a smooth, gentle U-loop — do not double it tightly back on itself. Which blade gets center vs. shield does not matter.",
        font(FONT_REG, 13),
        (px1 - px0) - 60 * S,
    )
    ty = tip_y0 + 31 * S
    for line in tip_lines:
        draw.text((px0 + 30 * S, ty), line, font=font(FONT_REG, 13), fill=TIP_TEXT)
        ty += 18 * S

    # 11. Bottom Legend Strip
    foot_y = 804 * S
    draw.line([(18 * S, 782 * S), (W - 18 * S, 782 * S)], fill=CARD_BORDER, width=2 * S)
    legend_items = [
        (COPPER_LIGHT, COPPER, "Coax Center Conductor"),
        (PAD_METAL, COAX_DARK, "Coax Braided Shield"),
        (HAIRPIN_RED, (153, 27, 27), '5.0" Hairpin Match Wire'),
        (DIVIDER_ORANGE, TEXT_DARK, '0.5" Insulating Divider'),
        (BG, COVER_TEAL, "FeedCover Snap-On Zone"),
    ]
    lx = 44 * S
    f_leg = font(FONT_MED, 14)
    for fill_c, stroke_c, lbl in legend_items:
        if lbl == "FeedCover Snap-On Zone":
            draw_dashed_rect(draw, (lx, foot_y, lx + 24 * S, foot_y + 18 * S), fill=stroke_c, width=2, dash=4, gap=3)
        else:
            draw.rounded_rectangle([lx, foot_y, lx + 24 * S, foot_y + 18 * S], radius=4 * S, fill=fill_c, outline=stroke_c, width=2 * S)
        draw.text((lx + 32 * S, foot_y - 1 * S), lbl, font=f_leg, fill=TEXT_DARK)
        bb = draw.textbbox((0, 0), lbl, font=f_leg)
        lx += (bb[2] - bb[0]) + 62 * S

    # Downsample 2x -> 1x with LANCZOS
    final = img.resize((W // S, H // S), Image.Resampling.LANCZOS)
    out_path = Path("feedpoint_wiring.png")
    final.save(out_path, optimize=True)
    print(f"Saved {out_path}: {final.size[0]}x{final.size[1]} ({out_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
