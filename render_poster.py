"""Render the front page of THE WORLD TODAY for Thursday 26 November 2026.

Draws one 1024x1024 newspaper front page with exactly six stories, all
pictograms drawn in code with PIL. No network, no timestamps, no randomness:
running this script twice produces byte-identical output.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "poster.png")

W, H = 1024, 1024
MARGIN = 34

PAPER = (248, 243, 230)
INK = (27, 24, 21)
RED = (161, 31, 36)
GRAY = (110, 103, 89)
TINT = (234, 225, 203)
SLATE = (38, 51, 63)
SLATE_LT = (58, 74, 88)
AMBER = (217, 122, 31)
FLAME = (226, 96, 31)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms

def pic_drone(draw, box):
    """Drone over a military site at night, inside a dark panel."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SLATE)
    # ground facility: low blocks and a fence
    draw.rectangle([x0, y1 - 52, x1, y1], fill=(30, 40, 50))
    for bx, bw, bh in [(x0 + 18, 52, 34), (x0 + 84, 40, 46),
                       (x0 + 140, 62, 30), (x0 + 218, 46, 40)]:
        draw.rectangle([bx, y1 - 52 - bh, bx + bw, y1 - 52], fill=SLATE_LT)
    for fx in range(x0 + 8, x1 - 8, 16):
        draw.line([(fx, y1 - 52), (fx, y1 - 66)], fill=(120, 132, 144), width=2)
    draw.line([(x0, y1 - 66), (x1, y1 - 66)], fill=(120, 132, 144), width=2)
    # explosion burst over the facility
    cx, cy = x0 + 205, y0 + 150
    burst = []
    for i in range(12):
        ang = i * 30
        r = 34 if i % 2 == 0 else 15
        burst.append((cx + r * math.cos(math.radians(ang)),
                      cy + r * math.sin(math.radians(ang))))
    draw.polygon(burst, fill=FLAME)
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=AMBER)
    # drone: body, arms, spinning rotors (no beam: it read as a lamp)
    dx, dy = x0 + 105, y0 + 72
    for sx in (-1, 1):
        draw.line([(dx + sx * 30, dy), (dx + sx * 58, dy - 18)],
                  fill=(232, 228, 216), width=5)
        draw.ellipse([dx + sx * 58 - 26, dy - 30, dx + sx * 58 + 26, dy - 10],
                     fill=(232, 228, 216))
        draw.ellipse([dx + sx * 58 - 6, dy - 24, dx + sx * 58 + 6, dy - 16],
                     fill=SLATE)
    draw.ellipse([dx - 40, dy - 12, dx + 40, dy + 12], fill=(232, 228, 216))
    draw.ellipse([dx - 14, dy - 7, dx + 14, dy + 7], fill=RED)


def pic_skyline(draw, box, kind):
    """Wide, short skyline scene for the three-column row."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=TINT)
    base = y1 - 6
    if kind == "refinery":
        for bx, bw, bh in [(x0 + 22, 26, 30), (x0 + 58, 34, 38),
                           (x0 + 104, 22, 26), (x0 + 140, 30, 34),
                           (x0 + 182, 26, 30), (x0 + 224, 30, 36)]:
            draw.rectangle([bx, base - bh, bx + bw, base], fill=INK)
        # chimney with flame (kept inside the panel)
        draw.rectangle([x0 + 252, base - 30, x0 + 262, base], fill=INK)
        draw.polygon([(x0 + 247, base - 30), (x0 + 257, base - 46),
                      (x0 + 267, base - 30)], fill=FLAME)
        draw.ellipse([x0 + 250, base - 42, x0 + 264, base - 30], fill=AMBER)
    elif kind == "kyiv":
        for bx, bw, bh in [(x0 + 20, 40, 30), (x0 + 68, 34, 40),
                           (x0 + 112, 46, 26), (x0 + 168, 36, 34),
                           (x0 + 214, 44, 28), (x0 + 264, 30, 36)]:
            draw.rectangle([bx, base - bh, bx + bw, base], fill=INK)
        # missile streak and burst
        draw.line([(x0 + 250, y0 + 6), (x0 + 150, y0 + 34)],
                  fill=RED, width=4)
        draw.ellipse([x0 + 138, y0 + 24, x0 + 162, y0 + 48], fill=FLAME)
    elif kind == "gaza":
        # one building broken, smoke rising
        draw.rectangle([x0 + 24, base - 34, x0 + 70, base], fill=INK)
        draw.polygon([(x0 + 84, base), (x0 + 84, base - 40),
                      (x0 + 100, base - 28), (x0 + 116, base - 38),
                      (x0 + 132, base - 22), (x0 + 132, base)],
                     fill=INK)
        draw.rectangle([x0 + 150, base - 26, x0 + 196, base], fill=INK)
        draw.rectangle([x0 + 210, base - 32, x0 + 258, base], fill=INK)
        for sx, sy, r in [(x0 + 108, y0 + 10, 9), (x0 + 122, y0 + 18, 7),
                          (x0 + 96, y0 + 20, 6)]:
            draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=GRAY)


def pic_tariffs(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=TINT)
    base = y1 - 14
    bars = [(x0 + 12, 22), (x0 + 34, 34), (x0 + 56, 48)]
    for bx, bh in bars:
        draw.rectangle([bx, base - bh, bx + 16, base], fill=INK)
    draw.line([(x0 + 8, base - 56), (x0 + 76, base - 56)],
              fill=RED, width=3)
    draw.polygon([(x0 + 76, base - 62), (x0 + 76, base - 50),
                  (x0 + 84, base - 56)], fill=RED)


def pic_storm(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=TINT)
    cx, cy = x0 + 42, y0 + 30
    for ex, ey, r in [(cx - 20, cy, 14), (cx, cy - 8, 17),
                      (cx + 20, cy, 14), (cx, cy + 6, 15)]:
        draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=INK)
    draw.polygon([(cx + 6, cy + 14), (cx - 4, cy + 34), (cx + 4, cy + 34),
                  (cx - 2, cy + 52), (cx + 12, cy + 28), (cx + 4, cy + 28),
                  (cx + 14, cy + 14)], fill=AMBER)
    for rx in (x0 + 12, x0 + 30, x0 + 66):
        draw.line([(rx, y1 - 22), (rx - 4, y1 - 10)], fill=INK, width=3)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    xL, xR = MARGIN, W - MARGIN

    # ---- masthead
    rule(d, xL, xR, 26, width=3)
    rule(d, xL, xR, 32, width=1)
    mast = "THE WORLD TODAY"
    mf = SERIF_B(80)
    d.text(((W - d.textlength(mast, font=mf)) / 2, 40), mast,
           font=mf, fill=INK)
    # date band
    rule(d, xL, xR, 136, fill=RED, width=3)
    date = "Thursday, 26 November 2026"
    df = SANS_B(38)
    d.text(((W - d.textlength(date, font=df)) / 2, 146), date,
           font=df, fill=INK)
    sub = "Six stories from one day \u2014 Kuwait, Saudi Arabia, Ukraine, Gaza and the United States"
    sf = SANS(18)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 196), sub,
           font=sf, fill=GRAY)
    rule(d, xL, xR, 226, width=2)

    # ---- lead story: Kuwait
    pic_drone(d, (xL, 240, 330, 484))
    tx = 352
    d.text((tx, 242), "LEAD  \u2022  KUWAIT", font=SANS_B(20), fill=RED)
    head = "Drone attack in Kuwait kills two Italian technicians"
    hl = wrap(d, head, SANS_B(40), xR - tx)
    y = draw_lines(d, tx, 270, hl, SANS_B(40), INK, 48)
    body = ("A drone struck a military site, killing two Italian technicians "
            "working for Rheinmetall\u2019s Italian unit. Kuwait blames Iran; "
            "Iran denies any role and offers a joint inquiry. "
            "Four others were hurt.")
    bl = wrap(d, body, SANS(21), xR - tx)
    draw_lines(d, tx, y + 10, bl, SANS(21), INK, 28)

    rule(d, xL, xR, 498, width=2)

    # ---- row of three
    row_y, row_h = 512, 260
    col_w = 305
    col_x = [xL, 359, 684]
    stories3 = [
        ("SAUDI ARABIA",
         "Houthis hit Jazan refinery",
         "The attack on the Jazan refinery killed a Nepali worker and set "
         "it ablaze. Saudi Arabia says it hit 50 Houthi targets in Yemen.",
         "refinery"),
        ("UKRAINE",
         "Russia and Ukraine trade strikes",
         "Russian missiles hit a Kyiv shopping centre, wounding seven. "
         "Ukraine says it downed 87 missiles and drones overnight; "
         "Trump urged Putin to pull back.",
         "kyiv"),
        ("GAZA",
         "Israeli strikes in Gaza kill nine",
         "About nine were killed, including a Hamas-appointed deputy "
         "education minister. A ceasefire is in force, but the strain is growing.",
         "gaza"),
    ]
    for cx, (kick, head, body, kind) in zip(col_x, stories3):
        pic_skyline(d, (cx, row_y, cx + col_w, row_y + 50), kind)
        d.text((cx, row_y + 58), kick, font=SANS_B(17), fill=RED)
        hl = wrap(d, head, SANS_B(24), col_w)
        y = draw_lines(d, cx, row_y + 82, hl, SANS_B(24), INK, 30)
        bl = wrap(d, body, SANS(17), col_w)
        draw_lines(d, cx, y + 6, bl, SANS(17), INK, 22)
    for vx in (349, 674):
        d.line([(vx, row_y), (vx, row_y + row_h)], fill=GRAY, width=1)

    rule(d, xL, xR, 786, width=2)

    # ---- row of two
    row2_y = 794
    col2_w = 468
    col2_x = [xL, 522]
    stories2 = [
        ("UNITED STATES",
         "US proposes tariffs on 14 trading partners",
         "Washington proposed new tariffs on 14 partners, including China "
         "and the EU, citing excess industrial capacity. Partners rejected "
         "it.",
         pic_tariffs),
        ("UNITED STATES",
         "Storms hit US Thanksgiving travel",
         "Storms on both coasts left over 800,000 customers without "
         "power and delayed 1,000+ flights. The 100th Macy\u2019s parade "
         "was put off to Saturday.",
         pic_storm),
    ]
    for cx, (kick, head, body, pic) in zip(col2_x, stories2):
        pic(d, (cx, row2_y, cx + 84, row2_y + 84))
        tx2 = cx + 96
        tw = col2_w - 96
        d.text((tx2, row2_y + 2), kick, font=SANS_B(17), fill=RED)
        hl = wrap(d, head, SANS_B(26), tw)
        y = draw_lines(d, tx2, row2_y + 26, hl, SANS_B(26), INK, 32)
        bl = wrap(d, body, SANS(18), tw)
        draw_lines(d, tx2, y + 6, bl, SANS(18), INK, 22)
    d.line([(512, row2_y), (512, row2_y + 184)], fill=GRAY, width=1)

    # ---- footer
    rule(d, xL, xR, 990, width=1)
    foot = "Compiled from Reuters, BBC, Al Jazeera and other reports of 26 November 2026."
    ff = SANS(15)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 999), foot,
           font=ff, fill=GRAY)

    img.save(OUT, format="PNG")
    return OUT


if __name__ == "__main__":
    path = build()
    print("wrote", path, os.path.getsize(path), "bytes")
