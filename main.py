#!/usr/bin/env python3
"""Wordless comedy: a proud cat, an overturned flowerpot, zero remorse.

The joke is told purely through the scene: a crooked halo, a muddy paw,
and a trail of pawprints leading straight to the very innocent suspect.
"""
import math
import os
import random
from PIL import Image, ImageDraw

W = 2048
OUT = "/output/entry.png"
INK = (74, 44, 26)
rng = random.Random(42)

img = Image.new("RGB", (W, W), (246, 227, 197))
d = ImageDraw.Draw(img, "RGBA")


def ell(cx, cy, rx, ry, fill, outline=None, width=8):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill,
              outline=outline, width=width if outline else 1)


def poly(pts, fill, outline=INK, width=9):
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def line(pts, fill=INK, width=10):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width // 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def curve(p0, p1, p2, fill=INK, width=10, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((x, y))
    line(pts, fill, width)
    return pts


# Leaf/fish silhouette helper: a pointed oval built from two sine arcs.
def leaf(cx, cy, length, width, angle_deg, fill):
    a = math.radians(angle_deg)
    pts = []
    for side in (1, -1):
        steps = range(21) if side == 1 else range(20, -1, -1)
        for i in steps:
            t = i / 20
            along = (t - 0.5) * length
            off = side * math.sin(t * math.pi) * width / 2
            pts.append((cx + along * math.cos(a) - off * math.sin(a),
                        cy + along * math.sin(a) + off * math.cos(a)))
    poly(pts, fill, INK, 7)
    tip = (cx + length / 2 * math.cos(a), cy + length / 2 * math.sin(a))
    base = (cx - length / 2 * math.cos(a), cy - length / 2 * math.sin(a))
    line([base, tip], (34, 92, 52), 6)


def sparkle(cx, cy, r, fill=(255, 205, 70)):
    poly([(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
          (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
          (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
          (cx - r * 0.22, cy - r * 0.22)], fill, None)


# ---------- room ----------
for y in range(0, 1420, 4):  # warm wall gradient
    t = y / 1420
    d.rectangle([0, y, W, y + 4],
                fill=(int(250 - 18 * t), int(233 - 34 * t), int(204 - 52 * t)))
d.rectangle([0, 1420, W, W], fill=(178, 116, 72))          # floor
for i, y in enumerate(range(1420, W, 118)):                 # planks
    line([(0, y), (W, y)], (146, 90, 54), 7)
    for x in range((i % 3) * 360, W, 720):
        line([(x, y), (x, y + 118)], (146, 90, 54), 6)
line([(0, 1420), (W, 1420)], INK, 10)
d.rectangle([0, 1362, W, 1420], fill=(255, 248, 232))       # skirting
line([(0, 1362), (W, 1362)], INK, 7)

# crooked picture of a fish on the wall (collateral damage)
fx, fy, fw, fh, tilt = 1580, 430, 470, 360, 0.16
corners = []
for dx, dy in [(-fw/2, -fh/2), (fw/2, -fh/2), (fw/2, fh/2), (-fw/2, fh/2)]:
    corners.append((fx + dx * math.cos(tilt) - dy * math.sin(tilt),
                    fy + dx * math.sin(tilt) + dy * math.cos(tilt)))
poly(corners, (122, 78, 44), INK, 12)
inner = [(fx + (x - fx) * 0.86, fy + (y - fy) * 0.84) for x, y in corners]
poly(inner, (168, 216, 222), INK, 7)
leaf(fx - 20, fy + 10, 300, 150, 8, (240, 138, 80))         # the fish
poly([(fx + 118, fy + 10), (fx + 205, fy - 70), (fx + 205, fy + 90)],
     (240, 138, 80), INK, 7)
ell(fx - 105, fy - 18, 15, 15, INK)
for bx, by, br in [(fx - 160, fy - 95, 20), (fx - 115, fy - 125, 14)]:
    ell(bx, by, br, br, None, (255, 255, 255), 6)
line([(fx, fy - 185), (fx + 6, fy - 300)], INK, 6)          # hanging wire

# rug
ell(1024, 1760, 930, 265, (47, 127, 122), INK, 10)
ell(1024, 1760, 845, 215, None, (233, 180, 76), 16)
ell(1024, 1760, 700, 160, None, (255, 240, 205, 160), 8)
for i in range(28):                                          # rug dashes
    a = i / 28 * 2 * math.pi
    x, y = 1024 + 775 * math.cos(a), 1760 + 190 * math.sin(a)
    ell(x, y, 16, 10, (233, 180, 76))

# ---------- the mess: soil spill ----------
ell(760, 1815, 430, 80, (0, 0, 0, 45))                       # cat shadow
ell(1500, 1755, 470, 85, (0, 0, 0, 45))                      # pot shadow
soil = [(1330, 1560), (1240, 1660), (1080, 1710), (930, 1760), (1010, 1840),
        (1220, 1870), (1450, 1840), (1560, 1740), (1480, 1620), (1400, 1560)]
poly(soil, (91, 58, 36), INK, 9)
for cx, cy, rx, ry, c in [(1180, 1740, 260, 85, (110, 72, 44)),
                           (1030, 1790, 170, 60, (76, 48, 29)),
                           (1360, 1720, 210, 80, (122, 82, 50))]:
    ell(cx, cy, rx, ry, c)
for _ in range(260):                                         # soil grains
    x, y = rng.uniform(900, 1580), rng.uniform(1620, 1870)
    if ((x - 1240) / 360) ** 2 + ((y - 1750) / 130) ** 2 < 1:
        r = rng.uniform(4, 13)
        ell(x, y, r, r * 0.7, rng.choice(
            [(64, 40, 24), (140, 96, 58), (110, 72, 44), (52, 34, 20)]))
for _ in range(46):                                          # splatter
    x, y = rng.uniform(820, 1900), rng.uniform(1500, 1960)
    r = rng.uniform(3, 10)
    ell(x, y, r, r * 0.75, (91, 58, 36))


def pawprint(cx, cy, s, angle, fill=(58, 37, 22)):
    a = math.radians(angle)
    ell(cx, cy, 34 * s, 27 * s, fill)
    for dx, dy in [(-42, -34), (-15, -48), (15, -48), (42, -34)]:
        x = cx + (dx * math.cos(a) - dy * math.sin(a)) * s
        y = cy + (dx * math.sin(a) + dy * math.cos(a)) * s
        ell(x, y, 13 * s, 17 * s, fill)


# the incriminating trail, pot -> cat, across the rug front
pawprint(1480, 1895, 1.05, -24)
pawprint(1290, 1965, 1.05, 14)
pawprint(1095, 1915, 1.0, -12, (110, 72, 44))
pawprint(1725, 1010, 0.8, 24, (150, 104, 64))                # one on the wall?!

# ---------- overturned flowerpot ----------
poly([(1335, 1160), (1690, 1255), (1690, 1595), (1335, 1675)],
     (198, 91, 53), INK, 11)                                # body on its side
poly([(1335, 1470), (1690, 1500), (1690, 1595), (1335, 1675)],
     (172, 72, 40), None)                                    # shading
curve((1420, 1190), (1450, 1420), (1420, 1650), (150, 60, 34), 12)
curve((1580, 1225), (1605, 1420), (1580, 1620), (150, 60, 34), 12)
ell(1692, 1425, 62, 172, (214, 108, 66), INK, 10)            # base
ell(1692, 1425, 30, 95, (172, 72, 40), INK, 7)
ell(1335, 1418, 118, 268, (224, 122, 76), INK, 12)           # rim
ell(1335, 1418, 82, 218, (70, 44, 27), INK, 9)               # dark opening
ell(1315, 1445, 62, 165, (91, 58, 36))                       # soil inside
for _ in range(60):
    x, y = rng.uniform(1265, 1375), rng.uniform(1280, 1580)
    if ((x - 1320) / 70) ** 2 + ((y - 1430) / 185) ** 2 < 1:
        r = rng.uniform(4, 11)
        ell(x, y, r, r * 0.7, rng.choice([(64, 40, 24), (140, 96, 58)]))
# crack + broken shards
line([(1500, 1280), (1545, 1360), (1515, 1435), (1570, 1510)], INK, 7)
line([(1545, 1360), (1615, 1330)], INK, 6)
poly([(1760, 1780), (1885, 1745), (1850, 1845)], (198, 91, 53), INK, 9)
poly([(1150, 1925), (1245, 1900), (1225, 1975)], (214, 108, 66), INK, 8)
poly([(1830, 1900), (1910, 1885), (1895, 1955)], (172, 72, 40), INK, 8)

# the poor plant, flopped out of the pot into the gap beside the cat
curve((1300, 1400), (1180, 1240), (1115, 1120), (46, 110, 62), 20)
curve((1300, 1500), (1190, 1560), (1120, 1500), (46, 110, 62), 18)
curve((1300, 1330), (1210, 1150), (1145, 1010), (46, 110, 62), 16)
for cx, cy, ln, wd, ang, c in [
        (1110, 1105, 310, 145, 118, (74, 160, 84)),
        (1125, 1485, 285, 132, 205, (58, 140, 72)),
        (1150, 985, 270, 125, 96, (92, 178, 96)),
        (1185, 1265, 235, 110, 82, (58, 140, 72)),
        (1175, 1620, 220, 102, 232, (74, 160, 84)),
        (1085, 1300, 205, 98, 150, (92, 178, 96))]:
    leaf(cx, cy, ln, wd, ang, c)
for i in range(6):                                           # one brave flower
    a = i / 6 * 2 * math.pi
    ell(1105 + 54 * math.cos(a), 905 + 54 * math.sin(a), 46, 46,
        (244, 143, 177), INK, 6)
ell(1105, 905, 42, 42, (255, 205, 70), INK, 7)
# roots in the air
for sx, sy, ex, ey in [(1285, 1330, 1190, 1245), (1295, 1520, 1210, 1600),
                       (1270, 1420, 1175, 1420)]:
    curve((sx, sy), ((sx + ex) / 2, (sy + ey) / 2 - 30), (ex, ey),
          (196, 164, 120), 9)

# ---------- the suspect: sitting very proudly ----------
ORANGE, DARK, CREAM = (245, 155, 60), (201, 106, 30), (255, 240, 218)

# tail curled neatly around the front, tip tapping
tail = curve((1010, 1620), (1150, 1830), (880, 1905), ORANGE, 105)
curve((880, 1905), (640, 1945), (470, 1860), ORANGE, 105)
curve((1010, 1575), (1120, 1770), (900, 1855), INK, 9)
curve((880, 1855), (650, 1895), (490, 1820), INK, 9)
for tx, ty, ang in [(1085, 1745, 35), (1010, 1845, 65), (700, 1905, 95),
                    (545, 1875, 120)]:
    a = math.radians(ang)
    line([(tx - 42 * math.cos(a), ty - 42 * math.sin(a)),
          (tx + 42 * math.cos(a), ty + 42 * math.sin(a))], DARK, 26)

# haunches + body, chest puffed
ell(520, 1520, 255, 320, ORANGE, INK, 11)
ell(1000, 1520, 255, 320, ORANGE, INK, 11)
ell(760, 1300, 345, 500, ORANGE, INK, 12)
ell(760, 1370, 205, 375, CREAM)                              # chest
curve((600, 1080), (545, 1330), (590, 1600), DARK, 30)       # side stripes
curve((920, 1080), (975, 1330), (930, 1600), DARK, 30)
curve((640, 1010), (600, 1240), (630, 1480), DARK, 24)
curve((880, 1010), (920, 1240), (890, 1480), DARK, 24)

# front legs planted like a statue; the right paw is filthy
for lx in (655, 865):
    d.rounded_rectangle([lx - 62, 1280, lx + 62, 1790], 58,
                        fill=ORANGE, outline=INK, width=10)
    ell(lx, 1805, 92, 52, ORANGE, INK, 10)                   # paw
    line([(lx - 32, 1775), (lx - 32, 1825)], INK, 7)         # toes
    line([(lx + 32, 1775), (lx + 32, 1825)], INK, 7)
ell(865, 1810, 88, 50, (110, 72, 44, 215))                   # dirt on that paw
for _ in range(26):
    ell(rng.uniform(800, 935), rng.uniform(1775, 1845),
        rng.uniform(5, 13), rng.uniform(4, 9), (64, 40, 24))
ell(655, 1805, 92, 52, None, INK, 10)

# ears
poly([(500, 560), (455, 235), (760, 415)], ORANGE, INK, 12)
poly([(1020, 560), (1065, 235), (760, 415)], ORANGE, INK, 12)
poly([(525, 500), (500, 320), (680, 430)], (250, 183, 190), None)
poly([(995, 500), (1020, 320), (840, 430)], (250, 183, 190), None)

# head, chin lifted high
ell(760, 700, 345, 320, ORANGE, INK, 13)
ell(520, 800, 120, 105, ORANGE)                              # cheeks
ell(1000, 800, 120, 105, ORANGE)
for sx in (655, 760, 865):                                   # forehead stripes
    curve((sx, 405), (sx + (sx - 760) * 0.12, 470), (sx, 535), DARK, 26)
for sx, sy, ex, ey in [(455, 730, 545, 755), (455, 815, 545, 810),
                       (1065, 730, 975, 755), (1065, 815, 975, 810)]:
    line([(sx, sy), (ex, ey)], DARK, 22)                     # cheek stripes
ell(760, 845, 205, 140, CREAM)                               # muzzle
ell(760, 790, 46, 32, (238, 120, 140), INK, 7)              # nose
curve((760, 822), (760, 855), (700, 880), INK, 9)            # smug little mouth
curve((760, 822), (760, 855), (822, 872), INK, 9)
curve((822, 872), (862, 860), (878, 828), INK, 9)            # smirk upturn

# innocent eyes, gazing up and AWAY from the evidence
for ex in (610, 910):
    ell(ex, 665, 92, 78, (255, 255, 255), INK, 10)
    ell(ex - 36, 648, 40, 46, (62, 122, 74), INK, 6)         # iris, up-left
    ell(ex - 40, 642, 19, 30, INK)                           # pupil
    ell(ex - 52, 625, 11, 11, (255, 255, 255))               # glint
    d.pieslice([ex - 96, 540, ex + 96, 700], 180, 360,
               fill=ORANGE)                                  # proud half-lids
    curve((ex - 96, 638), (ex, 585), (ex + 96, 638), INK, 11)
curve((505, 520), (610, 478), (715, 512), INK, 13)           # raised brows
curve((805, 512), (910, 478), (1015, 520), INK, 13)
for sx, sy, ex, ey in [(545, 800, 300, 745), (540, 850, 295, 855),
                       (555, 895, 330, 960), (975, 800, 1220, 745),
                       (980, 850, 1225, 855), (965, 895, 1190, 960)]:
    curve((sx, sy), ((sx + ex) / 2, (sy + ey) / 2 - 14), (ex, ey),
          (120, 84, 58), 7)                                  # whiskers
ell(1015, 880, 44, 30, (110, 72, 44, 170))                   # dirt smudge, cheek
for _ in range(12):
    ell(rng.uniform(985, 1050), rng.uniform(858, 905),
        rng.uniform(4, 10), rng.uniform(3, 8), (64, 40, 24))

# a leaf landed on his head. He has not noticed. Or has he.
leaf(905, 360, 265, 125, -32, (74, 160, 84))
curve((790, 425), (760, 465), (745, 500), (46, 110, 62), 10)

# the crooked halo of the totally innocent
d.ellipse([520, 150, 1000, 290], outline=(255, 196, 55), width=34)
d.ellipse([520, 150, 1000, 290], outline=(214, 150, 30), width=7)
sparkle(455, 205, 42)
sparkle(1080, 165, 34)
sparkle(990, 300, 26)
# dust still settling by the pot
for cx, cy, r in [(1210, 1120, 34), (1310, 1045, 26), (1420, 1090, 30),
                  (1150, 1210, 22)]:
    ell(cx, cy, r, r * 0.72, (255, 250, 238, 150))

# Drawn at 2x, then downscaled so outlines and whiskers stay smooth.
os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.resize((1024, 1024), Image.LANCZOS).save(OUT, optimize=True)
print("wrote", OUT)

