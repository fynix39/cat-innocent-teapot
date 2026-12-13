#!/usr/bin/env python3
"""Draw entry.png: a perfectly innocent cat, and the goldfish in the teapot.

Bold flat shapes, one story, no text: the cat sits upright with eyes closed
and paws folded while a goldfish peeks out from under the teapot lid beside
it, its empty bowl behind. Drawn at 2x and downscaled for smooth edges.
"""
from PIL import Image, ImageDraw
import math

S = 2  # supersample factor
W = 1024 * S
img = Image.new("RGB", (W, W), (246, 238, 220))  # warm cream wall
d = ImageDraw.Draw(img)

INK = (38, 44, 64)        # outline navy
CAT = (96, 116, 145)      # slate-blue cat
CAT_LIGHT = (196, 210, 226)
PINK = (242, 150, 160)
TEAPOT = (214, 74, 64)    # coral red
TEAPOT_DARK = (172, 52, 46)
FISH = (247, 160, 40)     # goldfish orange
FISH_DARK = (222, 122, 24)
WATER = (86, 172, 214)
FLOOR = (222, 198, 164)
RUG = (150, 178, 168)


def sc(*vals):
    return tuple(v * S for v in vals)


def ellipse(box, fill, outline=INK, width=7):
    d.ellipse(sc(*box), fill=fill, outline=outline, width=width * S)


def circle(cx, cy, r, fill, outline=INK, width=7):
    ellipse((cx - r, cy - r, cx + r, cy + r), fill, outline, width)


def poly(points, fill, outline=INK, width=7):
    pts = [(x * S, y * S) for x, y in points]
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width * S, joint="curve")


def line(points, fill=INK, width=7):
    d.line([(x * S, y * S) for x, y in points], fill=fill,
           width=width * S, joint="curve")


def arc(box, start, end, fill=INK, width=8):
    d.arc(sc(*box), start, end, fill=fill, width=width * S)


# --- room: floor band and rug -------------------------------------------
d.rectangle(sc(0, 760, 1024, 1024), fill=FLOOR)
line([(0, 760), (1024, 760)], width=6)
ellipse((70, 800, 980, 990), RUG, outline=None, width=1)
ellipse((120, 825, 930, 965), (168, 196, 186), outline=None, width=1)

# --- empty fishbowl, back right -----------------------------------------
# glass bowl: wide circle clipped by a rim ellipse, low water, no fish
ellipse((735, 300, 955, 520), (214, 236, 242), width=7)
d.rectangle(sc(730, 285, 960, 345), fill=(246, 238, 220))
ellipse((748, 300, 942, 352), (236, 248, 250), width=7)
# low remaining water: flat surface, curved bowl bottom
d.chord(sc(752, 330, 938, 505), 20, 160, fill=WATER)
line([(772, 448), (918, 448)], fill=WATER, width=6)
# little gravel dots at the bottom of the bowl
for gx, gy in [(800, 478), (845, 492), (892, 480), (822, 462), (870, 464)]:
    circle(gx, gy, 9, (176, 150, 120), outline=None, width=1)
# bowl stand
poly([(790, 512), (900, 512), (920, 560), (770, 560)], (120, 92, 66))

# water-drop trail from bowl toward the teapot: the relocation route
for dx, dy, r in [(720, 470, 13), (685, 520, 11), (712, 565, 10)]:
    poly([(dx, dy - r * 1.7), (dx - r, dy + r * 0.6), (dx + r, dy + r * 0.6)],
         WATER, outline=None, width=1)
    circle(dx, dy + r * 0.35, r * 0.92, WATER, outline=None, width=1)

# --- the cat, sitting too calmly ----------------------------------------
# tail curling around the base, tip pointing at the teapot
arc((150, 700, 560, 940), 300, 130, fill=CAT, width=46)
arc((150, 700, 560, 940), 300, 130, fill=INK, width=4)
for tx, ty in [(520, 845), (545, 815)]:
    line([(tx - 16, ty - 20), (tx + 14, ty + 18)], width=10)

# body: sitting pear
ellipse((185, 470, 505, 905), CAT)
# pale chest
ellipse((272, 560, 420, 855), CAT_LIGHT, outline=None, width=1)
# haunches / back feet
ellipse((175, 795, 320, 900), CAT)
ellipse((375, 795, 520, 900), CAT)
for fx in (215, 248, 425, 458):
    line([(fx, 852), (fx, 884)], width=6)
# front legs straight down, paws neatly together
d.rounded_rectangle(sc(300, 640, 352, 880), radius=24 * S, fill=CAT,
                    outline=INK, width=6 * S)
d.rounded_rectangle(sc(348, 640, 400, 880), radius=24 * S, fill=CAT,
                    outline=INK, width=6 * S)
line([(326, 838), (326, 868)], width=6)
line([(374, 838), (374, 868)], width=6)

# head
circle(345, 385, 158, CAT)
# ears
poly([(225, 300), (205, 155), (330, 235)], CAT)
poly([(465, 300), (488, 155), (362, 235)], CAT)
poly([(238, 272), (230, 195), (298, 240)], PINK, outline=None, width=1)
poly([(452, 272), (462, 195), (394, 240)], PINK, outline=None, width=1)
# forehead stripes
for sx in (305, 345, 385):
    line([(sx, 238), (sx, 278)], width=9)
# closed, saintly eyes
arc((248, 350, 318, 410), 15, 165, width=10)
arc((375, 350, 445, 410), 15, 165, width=10)
# nose and small satisfied mouth
poly([(330, 428), (362, 428), (346, 448)], PINK)
arc((312, 438, 348, 472), 300, 95, width=7)
arc((346, 438, 382, 472), 85, 240, width=7)
# whiskers, perfectly still
for wy, tilt in [(420, -14), (448, 0), (476, 14)]:
    line([(268, wy), (150, wy + tilt)], width=5)
    line([(424, wy), (542, wy + tilt)], width=5)
# blush of innocence
ellipse((238, 452, 292, 484), (240, 178, 178), outline=None, width=1)
ellipse((402, 452, 456, 484), (240, 178, 178), outline=None, width=1)

# --- the teapot, with the goldfish inside -------------------------------
# handle (behind body)
arc((800, 600, 985, 845), 290, 110, fill=TEAPOT_DARK, width=34)
# spout pointing back at the cat
poly([(640, 640), (520, 560), (500, 610), (620, 730)], TEAPOT)
ellipse((492, 548, 548, 622), TEAPOT_DARK)
# body
ellipse((585, 585, 925, 905), TEAPOT)
# (body left plain: a low stripe read as a stray sliver)
# base shadow line
arc((610, 800, 900, 915), 20, 160, width=6)

# goldfish surfacing from the teapot mouth: whole fish, tail up
# two-lobed tail fin above the body
poly([(740, 515), (665, 400), (700, 470), (748, 440), (800, 395),
      (805, 520)], FISH)
line([(748, 505), (705, 445)], fill=FISH_DARK, width=6)
line([(772, 505), (788, 445)], fill=FISH_DARK, width=6)
# body rising out of the pot, head toward the cat, base inside the mouth
ellipse((645, 480, 850, 670), FISH)
# small rounded side fin
ellipse((755, 545, 825, 605), FISH_DARK)
# gill curve, eye, round surprised mouth
arc((665, 505, 740, 630), 300, 80, fill=FISH_DARK, width=7)
circle(705, 548, 19, (255, 255, 255), width=5)
circle(700, 552, 9, INK, outline=None, width=1)
circle(668, 595, 12, FISH_DARK, outline=None, width=1)
# teapot mouth: dark opening behind fish, front rim lip over its base
d.pieslice(sc(635, 595, 885, 675), 0, 180, fill=TEAPOT_DARK, outline=INK, width=7 * S)
arc((635, 595, 885, 675), 0, 180, width=7)
# the lid, knocked off and leaning on the floor beside the pot
d.rounded_rectangle(sc(855, 838, 985, 888), radius=24 * S, fill=TEAPOT_DARK,
                    outline=INK, width=7 * S)
circle(920, 832, 22, TEAPOT_DARK)

# splash drops where the fish surfaced
for dx, dy, r in [(620, 520, 11), (845, 500, 12), (880, 555, 9)]:
    poly([(dx, dy - r * 1.7), (dx - r, dy + r * 0.6), (dx + r, dy + r * 0.6)],
         WATER, outline=None, width=1)
    circle(dx, dy + r * 0.35, r * 0.92, WATER, outline=None, width=1)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png 1024x1024")
