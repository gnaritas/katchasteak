#!/usr/bin/env python3
"""Make public/og.png — deterministic 1200x630 share card for KatchaSteak.
Lane make_og.py lineage: PIL draws the real headline; geometry asserts
guarantee the headline fits and no line crosses the bottom margin; the
ink-ratio guard blocks an under-filled card.
Run: python3 make_og.py  -> public/og.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
GRIDDLE = (23, 19, 16)
CHAR = (36, 29, 21)
MUSTARD = (229, 159, 60)
CREAM = (246, 239, 225)
TOMATO = (185, 56, 31)
MIST = (150, 135, 110)

SANS = ["/System/Library/Fonts/SFNSDisplay.ttf", "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"]
BLACK = ["/System/Library/Fonts/SFNSDisplay.ttf", "/System/Library/Fonts/Helvetica.ttc",
         "/Library/Fonts/Arial.ttf"]

def load(paths, size):
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), GRIDDLE)
d = ImageDraw.Draw(img)

# griddle-to-char gradient
for y in range(H):
    t = y / H
    r = int(GRIDDLE[0] + (CHAR[0] - GRIDDLE[0]) * t)
    g = int(GRIDDLE[1] + (CHAR[1] - GRIDDLE[1]) * t)
    b = int(GRIDDLE[2] + (CHAR[2] - GRIDDLE[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# top mustard rule + bottom bands
d.rectangle([0, 0, W, 6], fill=MUSTARD)
d.rectangle([0, H - 64, W, H - 6], fill=TOMATO)
d.rectangle([0, H - 6, W, H], fill=MUSTARD)

f_kicker = load(SANS, 26)
f_h = load(BLACK, 110)   # will auto-shrink via asserts
f_sub = load(SANS, 52)   # tagline, will auto-shrink
f_meta = load(SANS, 26)
f_band = load(SANS, 22)

MARGIN = 72

def fit(font_size, text, weight_paths, max_w):
    f = load(weight_paths, font_size)
    bbox = d.textbbox((0, 0), text, font=f)
    return bbox[2] - bbox[0] <= max_w

# headline: KATCHASTEAK (wordmark style)
head = "KATCHASTEAK"
size = 110
while size > 40 and not fit(size, head, BLACK, W - 2 * MARGIN):
    size -= 4
f_head = load(BLACK, size)
hb = d.textbbox((0, 0), head, font=f_head)
hw, hh = hb[2] - hb[0], hb[3] - hb[1]
assert hw <= W - 2 * MARGIN, f"headline too wide {hw}"

# kicker above headline
kicker = "PHILLY-STYLE CHEESESTEAKS · HOAGIES · KALAMAZOO, MI"
f_kick = load(SANS, 24)
kb = d.textbbox((0, 0), kicker, font=f_kick)
assert (kb[2] - kb[0]) <= W - 2 * MARGIN, "kicker too wide"

y = 78
d.text((MARGIN, y), kicker, font=f_kick, fill=MUSTARD)
y += (kb[3] - kb[1]) + 34

# headline in cream, mustard on "STEAK" tail
kpart, stpart = "Katcha", "Steak"
head_disp = (kpart + stpart).upper()
f_mix = load(BLACK, size)
kb2 = d.textbbox((0, 0), kpart.upper(), font=f_mix)
kw = kb2[2] - kb2[0]
d.text((MARGIN, y), head, font=f_head, fill=CREAM)
# repaint the STEAK half mustard for the wordmark effect
sb = d.textbbox((MARGIN + kw, y), stpart.upper(), font=f_head)
d.rectangle([MARGIN + kw, y, MARGIN + kw + (sb[2] - sb[0]) + 2, y + (sb[3] - sb[1]) + 6],
            fill=(28, 22, 16))
d.text((MARGIN + kw, y), stpart.upper(), font=f_head, fill=MUSTARD)
y += (sb[3] - sb[1]) + 22

# tagline
tagline = "Made Bold. Served Fresh."
size2 = 52
while size2 > 28 and not fit(size2, tagline, SANS, W - 2 * MARGIN):
    size2 -= 2
f_tag = load(SANS, size2)
tb = d.textbbox((0, 0), tagline, font=f_tag)
d.text((MARGIN, y), tagline, font=f_tag, fill=(233, 222, 203))
y += (tb[3] - tb[1]) + 46

# sandwich silhouette (stylized hoagie) center-right band
roll_x1, roll_x2 = MARGIN, MARGIN + 430
by = y + 8
d.rounded_rectangle([roll_x1, by, roll_x2, by + 64], radius=32, fill=(214, 158, 92))
# fill zigzag
import math
pts = []
n = 9
for i in range(n + 1):
    x = roll_x1 + 14 + (roll_x2 - roll_x1 - 28) * i / n
    yy = by + 30 + (14 if i % 2 else 0)
    pts.append((x, yy))
d.line(pts, fill=TOMATO, width=10, joint="curve")
d.line([(p[0], p[1] + 12) for p in pts], fill=MUSTARD, width=8, joint="curve")
# bottom bun implied by roll base; plate line
d.rounded_rectangle([roll_x1 - 16, by + 70, roll_x2 + 16, by + 80], radius=5, fill=(64, 52, 38))

meta = "Grand opening Friday, December 11, 2026 · 1324 Portage Street, Kalamazoo, MI"
f_met = load(SANS, 26)
mb = d.textbbox((0, 0), meta, font=f_met)
assert (mb[2] - mb[0]) <= W - 2 * MARGIN, "meta line too wide"
d.text((MARGIN, by + 110), meta, font=f_met, fill=CREAM)

band_txt = "info@katchasteak.com · facebook.com/katchasteak · instagram.com/katchasteak"
f_bnd = load(SANS, 21)
bb = d.textbbox((0, 0), band_txt, font=f_bnd)
assert (bb[2] - bb[0]) <= W - 2 * MARGIN, "band line too wide"
d.text(((W - (bb[2] - bb[0])) // 2, H - 47), band_txt, font=f_bnd, fill=(255, 240, 225))

# bottom-margin assert: nothing drawn below H-64+8 except the band lines
max_ink_y = H - 47 + (bb[3] - bb[1])
assert max_ink_y <= H - 8, f"ink crosses bottom margin: {max_ink_y}"

# ink-ratio guard: colored (non-background) pixel ratio
dark = 0
px = img.load()
for yy in range(0, H, 3):
    for xx in range(0, W, 3):
        r, g, b = px[xx, yy][:3]
        if not (20 <= r <= 40 and 15 <= g <= 32 and 8 <= b <= 26):
            dark += 1
ratio = dark / ((H // 3 + 1) * (W // 3 + 1))
assert ratio > 0.12, f"card under-filled, ink ratio {ratio:.3f}"

img.save(OUT, "PNG", optimize=True)
print("OG OK", OUT, os.path.getsize(OUT), "bytes, ink ratio", round(ratio, 3))
