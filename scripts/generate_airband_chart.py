#!/usr/bin/env python3
"""Generate crisp, supersampled 120-123 MHz measured NanoVNA-H4 VSWR comparison
chart (vna_121_5_mhz.png): 3-Element Base vs. 4-Element Extension.
"""

from __future__ import annotations

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# 2x supersampling for crisp anti-aliased lines and typography
S = 2
W, H = 1600 * S, 780 * S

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
HUB_BLUE_PALE = (239, 246, 255)
HUB_BLUE_DARK = (30, 58, 138)
TEAL = (13, 148, 136)
TEAL_DARK = (15, 118, 110)
TEAL_PALE = (240, 253, 250)
GREEN_FILL = (220, 252, 231)
GREEN_STROKE = (22, 163, 74)
GREEN_TEXT = (21, 128, 61)
AMBER_FILL = (254, 243, 199)
AMBER_STROKE = (217, 119, 6)
AMBER_TEXT = (146, 64, 14)
RED_STROKE = (220, 38, 38)
RED_PALE = (254, 242, 242)
RED_TEXT = (185, 28, 28)
TIP_BG = (255, 251, 235)
TIP_BORDER = (252, 211, 77)

# Measured NanoVNA-H4 S11 data (MHz, Re(S11), Im(S11), 50 Ohm ref)
# 3-Element Base: R=45.75", DE=43.5" (21.5"x2 + 0.5" gap), D1=40.25", 19.5" spacing, 5.0" hairpin
# All 6 PETG BandClip sleeves parked inboard against the hubs.
AIR_3EL_S11 = [
    (120.00, -0.266336288, 0.116175568),
    (120.03, -0.261838672, 0.116047848),
    (120.06, -0.257715440, 0.114551648),
    (120.09, -0.253811712, 0.112912816),
    (120.12, -0.250057248, 0.110743528),
    (120.15, -0.245530096, 0.108065952),
    (120.18, -0.241418160, 0.108249048),
    (120.21, -0.237318208, 0.106626536),
    (120.24, -0.233095456, 0.104727776),
    (120.27, -0.229811856, 0.101927696),
    (120.30, -0.225566496, 0.099998392),
    (120.33, -0.221068944, 0.098474488),
    (120.36, -0.216984800, 0.097146984),
    (120.39, -0.213253840, 0.095079024),
    (120.42, -0.209504960, 0.092936784),
    (120.45, -0.206083792, 0.090071232),
    (120.48, -0.201979040, 0.086798344),
    (120.51, -0.197838480, 0.086271432),
    (120.54, -0.194196496, 0.084052160),
    (120.57, -0.190293408, 0.081505832),
    (120.60, -0.187341296, 0.078197880),
    (120.63, -0.183234032, 0.075684848),
    (120.66, -0.179149616, 0.073186760),
    (120.69, -0.175220432, 0.071457032),
    (120.72, -0.171782704, 0.068916720),
    (120.75, -0.168267440, 0.066138676),
    (120.78, -0.165283344, 0.062788316),
    (120.81, -0.161707584, 0.058811340),
    (120.84, -0.157688800, 0.057552984),
    (120.87, -0.154305936, 0.054997784),
    (120.90, -0.150914304, 0.051927776),
    (120.93, -0.148177088, 0.048259796),
    (120.96, -0.144793376, 0.044964256),
    (120.99, -0.141506576, 0.041376548),
    (121.02, -0.137502624, 0.039412980),
    (121.05, -0.134304368, 0.036419376),
    (121.08, -0.131129368, 0.033274624),
    (121.11, -0.128824592, 0.029519208),
    (121.14, -0.126100360, 0.025250578),
    (121.17, -0.122086472, 0.022983718),
    (121.20, -0.118859392, 0.020121006),
    (121.23, -0.115941944, 0.016599561),
    (121.26, -0.113199600, 0.012579293),
    (121.29, -0.110716832, 0.008774258),
    (121.32, -0.108147304, 0.004010147),
    (121.35, -0.104216560, 0.001909945),
    (121.38, -0.101334496, -0.001616648),
    (121.41, -0.098575144, -0.005337904),
    (121.44, -0.096939144, -0.009400884),
    (121.47, -0.094643168, -0.013713747),
    (121.50, -0.091138776, -0.017025258),
    (121.53, -0.088171264, -0.020495196),
    (121.56, -0.085689416, -0.024545822),
    (121.59, -0.083667792, -0.029047306),
    (121.62, -0.081877848, -0.033207540),
    (121.65, -0.079989984, -0.038530968),
    (121.68, -0.076705272, -0.041208524),
    (121.71, -0.074141576, -0.045282508),
    (121.74, -0.071954064, -0.049395292),
    (121.77, -0.070984920, -0.053748532),
    (121.80, -0.069017480, -0.058449076),
    (121.83, -0.066625236, -0.062465896),
    (121.86, -0.063979016, -0.066362664),
    (121.89, -0.062160036, -0.070790848),
    (121.92, -0.060817480, -0.075515896),
    (121.95, -0.059746008, -0.079888616),
    (121.98, -0.058726392, -0.085553152),
    (122.01, -0.056008612, -0.088841712),
    (122.04, -0.054013452, -0.093517616),
    (122.07, -0.052499352, -0.098029016),
    (122.10, -0.052276508, -0.102401584),
    (122.13, -0.050970792, -0.107507392),
    (122.16, -0.049619732, -0.112089488),
    (122.19, -0.047281500, -0.116472152),
    (122.22, -0.046332148, -0.121296016),
    (122.25, -0.045644036, -0.126274840),
    (122.28, -0.045508184, -0.130702136),
    (122.31, -0.045506152, -0.136513792),
    (122.34, -0.043254432, -0.140386560),
    (122.37, -0.042359520, -0.145448528),
    (122.40, -0.041677516, -0.150208896),
    (122.43, -0.042000840, -0.154772512),
    (122.46, -0.041787196, -0.159756832),
    (122.49, -0.041827676, -0.164595632),
    (122.52, -0.039920144, -0.169290384),
    (122.55, -0.039829680, -0.174178288),
    (122.58, -0.040003764, -0.179198256),
    (122.61, -0.040804616, -0.183490640),
    (122.64, -0.041752260, -0.188886064),
    (122.67, -0.040343072, -0.193324768),
    (122.70, -0.040340456, -0.198456784),
    (122.73, -0.040513768, -0.203308576),
    (122.76, -0.041382412, -0.207902960),
    (122.79, -0.042291568, -0.212566576),
    (122.82, -0.043568852, -0.217486880),
    (122.85, -0.042322004, -0.222339360),
    (122.88, -0.042991856, -0.227174352),
    (122.91, -0.043969328, -0.231891632),
    (122.94, -0.045401692, -0.235862592),
    (122.97, -0.046787168, -0.240897024),
    (123.00, -0.046806756, -0.245585280),
]

# 4-Element Extension: Same base + Quick-Release D2 = 38.0" at +19.5" spacing, unchanged 5.0" hairpin
AIR_4EL_S11 = [
    (120.00, -0.080255280, 0.014415339),
    (120.03, -0.074527144, 0.011475241),
    (120.06, -0.071322848, 0.007024301),
    (120.09, -0.068357000, 0.001706316),
    (120.12, -0.068604392, -0.004307876),
    (120.15, -0.065591024, -0.009944118),
    (120.18, -0.061340304, -0.013792219),
    (120.21, -0.057472432, -0.017574036),
    (120.24, -0.054573292, -0.022958562),
    (120.27, -0.052548508, -0.028890730),
    (120.30, -0.052699932, -0.034648348),
    (120.33, -0.051309248, -0.042897496),
    (120.36, -0.045481888, -0.044079464),
    (120.39, -0.042975428, -0.048924048),
    (120.42, -0.040946056, -0.054560352),
    (120.45, -0.042589664, -0.060183628),
    (120.48, -0.040406344, -0.066431880),
    (120.51, -0.037653212, -0.071496568),
    (120.54, -0.033970292, -0.075810904),
    (120.57, -0.032263432, -0.081416888),
    (120.60, -0.031518660, -0.087227768),
    (120.63, -0.033160884, -0.092576120),
    (120.66, -0.033669324, -0.101240888),
    (120.69, -0.028031942, -0.103698360),
    (120.72, -0.026517956, -0.108835728),
    (120.75, -0.025855188, -0.114600208),
    (120.78, -0.028198588, -0.119917416),
    (120.81, -0.027884382, -0.125852672),
    (120.84, -0.027486668, -0.131683160),
    (120.87, -0.023419774, -0.136561152),
    (120.90, -0.022918376, -0.142137520),
    (120.93, -0.023260282, -0.147997088),
    (120.96, -0.026099600, -0.152411424),
    (120.99, -0.028308498, -0.160637248),
    (121.02, -0.023357524, -0.164478752),
    (121.05, -0.022324076, -0.169839792),
    (121.08, -0.022533880, -0.175429024),
    (121.11, -0.024461254, -0.180717280),
    (121.14, -0.026458184, -0.185592352),
    (121.17, -0.029366300, -0.192209840),
    (121.20, -0.024027022, -0.196925696),
    (121.23, -0.024346340, -0.202378688),
    (121.26, -0.025656378, -0.208036960),
    (121.29, -0.029322314, -0.211611296),
    (121.32, -0.030590594, -0.217586960),
    (121.35, -0.029288584, -0.223870896),
    (121.38, -0.028883858, -0.229516976),
    (121.41, -0.029828360, -0.234754096),
    (121.44, -0.032238998, -0.239457104),
    (121.47, -0.035578392, -0.243394896),
    (121.50, -0.039852068, -0.249498576),
    (121.53, -0.035346148, -0.255220448),
    (121.56, -0.036371304, -0.260262464),
    (121.59, -0.038521352, -0.265115920),
    (121.62, -0.042622980, -0.267412720),
    (121.65, -0.044826088, -0.273144352),
    (121.68, -0.044931552, -0.279119360),
    (121.71, -0.045431056, -0.284639968),
    (121.74, -0.047456496, -0.289548384),
    (121.77, -0.050187044, -0.293661408),
    (121.80, -0.053588384, -0.296508672),
    (121.83, -0.058625916, -0.301225056),
    (121.86, -0.055924240, -0.307793760),
    (121.89, -0.057614808, -0.312704640),
    (121.92, -0.060390880, -0.316991456),
    (121.95, -0.064358032, -0.318185056),
    (121.98, -0.067329992, -0.323470560),
    (122.01, -0.069164192, -0.328776640),
    (122.04, -0.070227912, -0.334256352),
    (122.07, -0.072974296, -0.338536512),
    (122.10, -0.076216568, -0.342141376),
    (122.13, -0.079973064, -0.343824928),
    (122.16, -0.085906592, -0.347494112),
    (122.19, -0.084601152, -0.354211680),
    (122.22, -0.086818232, -0.358812448),
    (122.25, -0.090046720, -0.362458016),
    (122.28, -0.094085856, -0.363610144),
    (122.31, -0.097804256, -0.367272512),
    (122.34, -0.101674880, -0.370907168),
    (122.37, -0.102896624, -0.377094656),
    (122.40, -0.105964328, -0.380861536),
    (122.43, -0.109563352, -0.383920480),
    (122.46, -0.113432152, -0.384527328),
    (122.49, -0.119552672, -0.386878624),
    (122.52, -0.119944200, -0.393464640),
    (122.55, -0.122979632, -0.397573568),
    (122.58, -0.126471672, -0.400709536),
    (122.61, -0.130359624, -0.402238176),
    (122.64, -0.134323920, -0.403745344),
    (122.67, -0.140204416, -0.405008864),
    (122.70, -0.140880240, -0.412093984),
    (122.73, -0.144639424, -0.415037920),
    (122.76, -0.148445760, -0.417329280),
    (122.79, -0.151618112, -0.417078560),
    (122.82, -0.156511648, -0.418444192),
    (122.85, -0.159548592, -0.424044416),
    (122.88, -0.163035904, -0.427476448),
    (122.91, -0.166698416, -0.429619168),
    (122.94, -0.170307136, -0.430730208),
    (122.97, -0.173890464, -0.431358240),
    (123.00, -0.179920720, -0.431438304),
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


def to_swr(data):
    out = []
    for f, re, im in data:
        mag = math.hypot(re, im)
        swr = (1.0 + mag) / (1.0 - mag)
        out.append((f, swr, mag))
    return out


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Outer card border
    draw.rounded_rectangle([12 * S, 12 * S, W - 12 * S, H - 12 * S], radius=16 * S, fill=BG, outline=CARD_BORDER, width=2 * S)

    # Header
    draw.text((38 * S, 26 * S), "Measured NanoVNA-H4 Sweeps: 121.5 MHz ELT & 121.775 MHz Training", font=font(FONT_BOLD, 25), fill=TEXT_DARK)
    draw.text(
        (38 * S, 60 * S),
        '3-Element Base (45.75" / 43.5" / 40.25") vs. 4-Element Extension (+38.0" D2 at +19.5") · Unchanged 5.0" Hairpin Match',
        font=font(FONT_REG, 14),
        fill=TEXT_MUTED,
    )

    # =========================================================================
    # LEFT PANEL: Measured VSWR Plot (120.0 - 123.0 MHz)
    # =========================================================================
    lx0, ly0, lx1, ly1 = 32 * S, 94 * S, 1068 * S, 748 * S
    draw.rounded_rectangle([lx0, ly0, lx1, ly1], radius=12 * S, fill=PANEL_BG, outline=CARD_BORDER, width=int(1.6 * S))

    draw.text((lx0 + 22 * S, ly0 + 16 * S), "Measured VSWR Across 120.0 – 123.0 MHz (NanoVNA-H4)", font=font(FONT_BOLD, 17), fill=HUB_BLUE_DARK)
    draw.text(
        (lx0 + 22 * S, ly0 + 40 * S),
        "Both 121.500 MHz (ELT distress) and 121.775 MHz (practice/training beacon) sit right inside the 3-element trough",
        font=font(FONT_REG, 13),
        fill=TEXT_MUTED,
    )

    # Plot box
    px0, py0, px1, py1 = lx0 + 74 * S, ly0 + 82 * S, lx1 - 28 * S, ly1 - 62 * S
    f_min, f_max = 120.0, 123.0
    s_min, s_max = 1.0, 3.0

    def fx(f: float) -> float:
        return px0 + (f - f_min) / (f_max - f_min) * (px1 - px0)

    def sy(swr: float) -> float:
        return py1 - (swr - s_min) / (s_max - s_min) * (py1 - py0)

    draw.rectangle([px0, py0, px1, py1], fill=BG, outline=CARD_BORDER, width=int(1.6 * S))

    # Soft highlight band between 121.500 and 121.775 MHz
    draw.rectangle([fx(121.500), py0 + 2 * S, fx(121.775), py1 - 2 * S], fill=(236, 253, 245))

    # Grid lines & ticks
    f_tick = font(FONT_REG, 12)
    for swr_val in [1.0, 1.5, 2.0, 2.5, 3.0]:
        y = sy(swr_val)
        if swr_val not in (1.0, 3.0):
            draw.line([(px0, y), (px1, y)], fill=GRID_FAINT if swr_val not in (1.5, 2.0) else GRID_LINE, width=int(1.2 * S))
        lbl = f"{swr_val:.1f}:1"
        bb = draw.textbbox((0, 0), lbl, font=f_tick)
        draw.text((px0 - (bb[2] - bb[0]) - 10 * S, y - (bb[3] - bb[1]) / 2 - bb[1]), lbl, font=f_tick, fill=TEXT_MUTED)

    for step_idx in range(7):
        freq_val = 120.0 + step_idx * 0.5
        x = fx(freq_val)
        if step_idx not in (0, 6):
            draw.line([(x, py0), (x, py1)], fill=GRID_FAINT, width=int(1.2 * S))
        draw_centered_text(draw, x, py1 + 10 * S, f"{freq_val:.1f}", f_tick, TEXT_MUTED)

    draw_centered_text(draw, (px0 + px1) / 2, py1 + 34 * S, "Frequency (MHz)", font(FONT_BOLD, 13), TEXT_DARK)

    # Vertical reference lines at 121.500 and 121.775 MHz
    draw_dashed_line(draw, (fx(121.500), py0), (fx(121.500), py1), RED_STROKE, width=1.6, dash=6, gap=4)
    draw_dashed_line(draw, (fx(121.775), py0), (fx(121.775), py1), GREEN_STROKE, width=1.6, dash=6, gap=4)
    draw_pill(draw, fx(121.500) - 8 * S, py0 + 20 * S, "121.500 MHz ELT", font(FONT_BOLD, 11), RED_TEXT, RED_PALE, RED_STROKE, align="right")
    draw_pill(draw, fx(121.775) + 8 * S, py0 + 20 * S, "121.775 MHz Training", font(FONT_BOLD, 11), GREEN_TEXT, GREEN_FILL, GREEN_STROKE, align="left")

    # Horizontal threshold lines
    y_15 = sy(1.5)
    draw_dashed_line(draw, (px0, y_15), (px1, y_15), GREEN_STROKE, width=1.4, dash=8, gap=5)
    draw_pill(draw, px0 + 10 * S, y_15 + 15 * S, "1.5:1 (96% transfer · 0.18 dB)", font(FONT_MED, 10), GREEN_TEXT, GREEN_FILL, GREEN_STROKE, align="left")

    y_20 = sy(2.0)
    draw_dashed_line(draw, (px0, y_20), (px1, y_20), AMBER_STROKE, width=1.4, dash=7, gap=5)
    draw_pill(draw, px0 + 10 * S, y_20 - 15 * S, "2.0:1 (89% transfer · 0.51 dB)", font(FONT_MED, 10), AMBER_TEXT, AMBER_FILL, AMBER_STROKE, align="left")

    # Plot both curves
    pts_3 = to_swr(AIR_3EL_S11)
    pts_4 = to_swr(AIR_4EL_S11)

    poly_4 = [(fx(f), sy(s)) for f, s, _ in pts_4]
    for k in range(len(poly_4) - 1):
        draw.line([poly_4[k], poly_4[k + 1]], fill=TEAL, width=int(3.6 * S))

    poly_3 = [(fx(f), sy(s)) for f, s, _ in pts_3]
    for k in range(len(poly_3) - 1):
        draw.line([poly_3[k], poly_3[k + 1]], fill=HUB_BLUE, width=int(3.8 * S))

    # Legend box in top-left open space
    leg_x0, leg_y0, leg_x1, leg_y1 = px0 + 16 * S, py0 + 14 * S, px0 + 318 * S, py0 + 82 * S
    draw.rounded_rectangle([leg_x0, leg_y0, leg_x1, leg_y1], radius=8 * S, fill=BG, outline=CARD_BORDER, width=int(1.4 * S))
    draw.line([(leg_x0 + 14 * S, leg_y0 + 23 * S), (leg_x0 + 44 * S, leg_y0 + 23 * S)], fill=HUB_BLUE, width=int(4.0 * S))
    draw.text((leg_x0 + 54 * S, leg_y0 + 15 * S), "3-Element Base (with BandClips parked)", font=font(FONT_BOLD, 12), fill=TEXT_DARK)
    draw.line([(leg_x0 + 14 * S, leg_y0 + 49 * S), (leg_x0 + 44 * S, leg_y0 + 49 * S)], fill=TEAL, width=int(3.8 * S))
    draw.text((leg_x0 + 54 * S, leg_y0 + 41 * S), '4-Element Extension (+38.0" D2)', font=font(FONT_BOLD, 12), fill=TEXT_DARK)

    # Callout markers on both curves
    def near(arr, tf):
        return min(arr, key=lambda p: abs(p[0] - tf))

    f_m = font(FONT_BOLD, 11)

    # 3-El markers
    m3 = [
        (121.500, "3-El @ 121.500: 1.20:1 (99.1%)", -18, 38, "right", HUB_BLUE_DARK, HUB_BLUE_PALE, HUB_BLUE),
        (121.770, "3-El @ 121.775: 1.20:1 (99.2%)", 18, 38, "left", HUB_BLUE_DARK, HUB_BLUE_PALE, HUB_BLUE),
    ]
    for tf, lbl, dx, dy, align, fg, bg, bd in m3:
        fm, sm, _ = near(pts_3, tf)
        mx, my = fx(fm), sy(sm)
        lx, ly = mx + dx * S, my + dy * S
        draw.line([(mx, my), (lx, ly)], fill=bd, width=int(1.6 * S))
        r = 5.5 * S
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=bd, outline=BG, width=2 * S)
        draw_pill(draw, lx, ly, lbl, f_m, fg, bg, bd, align=align)

    # 4-El markers (all cleanly in open space with zero curve overlap)
    m4 = [
        (120.210, "4-El dip: 120.21 · 1.13:1", 4, -44, "left", TEAL_DARK, TEAL_PALE, TEAL),
        (121.500, "4-El @ 121.500: 1.68:1 (93.6%)", -20, -34, "right", TEAL_DARK, TEAL_PALE, TEAL),
        (121.770, "4-El @ 121.775: 1.85:1 (91.1%)", 26, 26, "left", TEAL_DARK, TEAL_PALE, TEAL),
    ]
    for tf, lbl, dx, dy, align, fg, bg, bd in m4:
        fm, sm, _ = near(pts_4, tf)
        mx, my = fx(fm), sy(sm)
        lx, ly = mx + dx * S, my + dy * S
        draw.line([(mx, my), (lx, ly)], fill=bd, width=int(1.6 * S))
        r = 5.5 * S
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=bd, outline=BG, width=2 * S)
        draw_pill(draw, lx, ly, lbl, f_m, fg, bg, bd, align=align)

    # =========================================================================
    # RIGHT PANEL: Friendly At-a-Glance Comparison Cards
    # =========================================================================
    rx0, ry0, rx1, ry1 = 1088 * S, 94 * S, 1568 * S, 748 * S
    draw.rounded_rectangle([rx0, ry0, rx1, ry1], radius=12 * S, fill=PANEL_BG, outline=CARD_BORDER, width=int(1.6 * S))

    draw.text((rx0 + 22 * S, ry0 + 16 * S), "At-a-Glance Summary", font=font(FONT_BOLD, 17), fill=HUB_BLUE_DARK)

    # Card 1: 3-Element Base
    c1_y0, c1_y1 = ry0 + 52 * S, ry0 + 276 * S
    draw.rounded_rectangle([rx0 + 18 * S, c1_y0, rx1 - 18 * S, c1_y1], radius=10 * S, fill=HUB_BLUE_PALE, outline=HUB_BLUE, width=int(1.6 * S))
    draw.text((rx0 + 34 * S, c1_y0 + 14 * S), "3-Element Base (Compact DF)", font=font(FONT_BOLD, 15), fill=HUB_BLUE_DARK)
    draw.text((rx0 + 34 * S, c1_y0 + 38 * S), '45.75" Ref · 43.5" DE · 40.25" D1 · 5.0" hairpin', font=font(FONT_REG, 12), fill=TEXT_MUTED)

    rows_3 = [
        ("121.500 MHz (ELT)", "1.20:1", "99.1% · 0.04 dB"),
        ("121.775 MHz (Training)", "1.20:1", "99.2% · 0.04 dB"),
        ("Minimum Dip", "1.19:1", "at 121.71 MHz"),
        ("< 1.5:1 Bandwidth", "2.1 MHz", "120.6 – 122.7 MHz"),
    ]
    ry = c1_y0 + 68 * S
    for k, v, note in rows_3:
        draw.text((rx0 + 34 * S, ry), k, font=font(FONT_MED, 13), fill=TEXT_DARK)
        draw.text((rx0 + 215 * S, ry), v, font=font(FONT_BOLD, 14), fill=HUB_BLUE_DARK)
        draw.text((rx0 + 292 * S, ry + 1 * S), note, font=font(FONT_REG, 12), fill=TEXT_MUTED)
        ry += 30 * S

    draw.text(
        (rx0 + 34 * S, c1_y1 - 28 * S),
        "Measured with all 6 PETG BandClips parked inboard — zero detuning.",
        font=font(FONT_MED, 11),
        fill=GREEN_TEXT,
    )

    # Card 2: 4-Element Extension
    c2_y0, c2_y1 = c1_y1 + 16 * S, c1_y1 + 244 * S
    draw.rounded_rectangle([rx0 + 18 * S, c2_y0, rx1 - 18 * S, c2_y1], radius=10 * S, fill=TEAL_PALE, outline=TEAL, width=int(1.6 * S))
    draw.text((rx0 + 34 * S, c2_y0 + 14 * S), "4-Element Extension (+D2)", font=font(FONT_BOLD, 15), fill=TEAL_DARK)
    draw.text((rx0 + 34 * S, c2_y0 + 38 * S), 'Adds 38.0" D2 at +19.5" · Same 5.0" hairpin untouched', font=font(FONT_REG, 12), fill=TEXT_MUTED)

    rows_4 = [
        ("121.500 MHz (ELT)", "1.68:1", "93.6% · 0.29 dB"),
        ("121.775 MHz (Training)", "1.85:1", "91.1% · 0.40 dB"),
        ("Minimum Dip", "1.13:1", "at 120.21 MHz"),
        ("Modeled Gain / Beam", "+0.7 dB net", "-13° tighter H-beam"),
    ]
    ry = c2_y0 + 68 * S
    for k, v, note in rows_4:
        draw.text((rx0 + 34 * S, ry), k, font=font(FONT_MED, 13), fill=TEXT_DARK)
        draw.text((rx0 + 215 * S, ry), v, font=font(FONT_BOLD, 14), fill=TEAL_DARK)
        draw.text((rx0 + 308 * S if len(v) > 7 else rx0 + 292 * S, ry + 1 * S), note, font=font(FONT_REG, 12), fill=TEXT_MUTED)
        ry += 30 * S

    draw.text(
        (rx0 + 34 * S, c2_y1 - 28 * S),
        "Measured 1.68:1 matches free-space MoM model (~1.67:1) within 0.01.",
        font=font(FONT_MED, 11),
        fill=TEAL_DARK,
    )

    # Card 3: Receive-only safety & bench test reminder
    c3_y0, c3_y1 = c2_y1 + 16 * S, ry1 - 16 * S
    draw.rounded_rectangle([rx0 + 18 * S, c3_y0, rx1 - 18 * S, c3_y1], radius=10 * S, fill=TIP_BG, outline=TIP_BORDER, width=int(1.6 * S))
    draw.text((rx0 + 34 * S, c3_y0 + 14 * S), "Receive-Only Frequencies (Bench VNA Only)", font=font(FONT_BOLD, 13), fill=AMBER_TEXT)
    draw.text(
        (rx0 + 34 * S, c3_y0 + 38 * S),
        "121.500 MHz is the international aviation distress frequency.",
        font=font(FONT_REG, 12),
        fill=AMBER_TEXT,
    )
    draw.text(
        (rx0 + 34 * S, c3_y0 + 56 * S),
        "Never transmit with a radio on 121.5 or 121.775 MHz — always",
        font=font(FONT_REG, 12),
        fill=AMBER_TEXT,
    )
    draw.text(
        (rx0 + 34 * S, c3_y0 + 74 * S),
        "verify SWR on the bench using a milliwatt VNA (e.g., NanoVNA).",
        font=font(FONT_REG, 12),
        fill=AMBER_TEXT,
    )

    # Downsample 2x -> final 1600x780 PNG
    out = img.resize((W // S, H // S), Image.Resampling.LANCZOS)
    out_path = Path(__file__).resolve().parent.parent / "vna_121_5_mhz.png"
    out.save(out_path, "PNG", optimize=True)
    print(f"Wrote {out_path} ({out.size[0]}x{out.size[1]})")


if __name__ == "__main__":
    main()
