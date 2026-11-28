#!/usr/bin/env python3
"""Draw 'The World — 28 November 2026' front-page image, 1024x1024 PNG.
Flat vector-style newspaper front page summarising verified world news of
Saturday 28 November 2026. All facts checked against 2+ news sources.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 34)
NAVY = (18, 38, 66)
GREY = (90, 88, 82)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(d, x0, y, x1, w=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.text((W // 2, 18), "THE WORLD", font=font(SERIF, 88), fill=INK, anchor="ma")
rule(d, 36, 118, 988, 3)
d.text((36, 128), "SATURDAY, 28 NOVEMBER 2026", font=font(SANS_B, 20), fill=RED)
d.text((988, 128), "WORLD NEWS IN ONE IMAGE", font=font(SANS_B, 20), fill=INK, anchor="ra")
rule(d, 36, 158, 988, 2)

# ---------------------------------------------------------------- lead story: Afghanistan school blast
LX, LW = 36, 520
d.text((LX, 176), "AFGHANISTAN  •  DISASTER", font=font(SANS_B, 20), fill=RED)
y = 206
for line in ["BLAST BESIDE", "SCHOOL KILLS", "SEVEN PUPILS"]:
    d.text((LX, y), line, font=font(SERIF, 47), fill=INK)
    y += 56
y = para(d, LX, 380, "An explosion at a depot storing mining explosives beside a "
        "middle school in Asadabad, Kunar, killed seven students and injured "
        "up to 99 on Saturday morning. Officials blame negligence at the depot.",
        font(SANS, 20), LW, 25)
assert y <= 488, y

# Lead illustration: blast over a school building, mountains behind (x 580-988, y 176-450)
IX0, IY0, IX1, IY1 = 580, 176, 988, 450
d.rectangle([IX0, IY0, IX1, IY1], fill=(252, 226, 178))
d.ellipse([IX0 + 300, IY0 + 8, IX0 + 392, IY0 + 100], fill=(250, 196, 90))
d.polygon([(IX0, IY1 - 90), (IX0 + 90, IY1 - 190), (IX0 + 190, IY1 - 90)], fill=(122, 96, 78))
d.polygon([(IX0 + 150, IY1 - 90), (IX0 + 260, IY1 - 210), (IX0 + 380, IY1 - 90)], fill=(96, 76, 62))
d.polygon([(IX0 + 300, IY1 - 90), (IX0 + 350, IY1 - 150), (IX0 + 408, IY1 - 90)], fill=(122, 96, 78))
d.rectangle([IX0 + 30, IY1 - 95, IX0 + 200, IY1 - 10], fill=(232, 222, 200))
d.rectangle([IX0 + 30, IY1 - 95, IX0 + 200, IY1 - 82], fill=RED)
for wx in range(IX0 + 48, IX0 + 190, 36):
    d.rectangle([wx, IY1 - 68, wx + 20, IY1 - 40], fill=(70, 90, 110))
d.rectangle([IX0 + 250, IY1 - 70, IX0 + 380, IY1 - 10], fill=(210, 198, 172))
cx, cy = IX0 + 300, IY0 + 150
pts = []
for i in range(24):
    ang = math.pi * 2 * i / 24
    r = 95 if i % 2 == 0 else 52
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
d.polygon(pts, fill=(238, 120, 30))
pts2 = []
for i in range(16):
    ang = math.pi * 2 * i / 16
    r = 62 if i % 2 == 0 else 34
    pts2.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
d.polygon(pts2, fill=(250, 196, 60))
d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(255, 244, 200))
for sx, sy, sr in [(IX0 + 90, IY0 + 60, 26), (IX0 + 130, IY0 + 40, 20),
                   (IX0 + 380, IY0 + 210, 22), (IX0 + 60, IY0 + 180, 18)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 108))
d.rectangle([IX0 + 6, IY1 - 30, IX0 + 186, IY1 - 6], fill=(40, 40, 40))
d.text((IX0 + 12, IY1 - 28), "ASADABAD, KUNAR", font=font(SANS_B, 15), fill=(255, 255, 255))
rule(d, 36, 492, 988, 2)

# ---------------------------------------------------------------- middle row: 3 columns
COLS = [(36, 300), (362, 300), (688, 300)]
MY = 506
for (cx0, cw), (kicker, head, body, art) in zip(COLS, [
    ("UKRAINE  •  WAR",
     "RECORD DRONE NIGHT",
     "Russia claims 1,246 Ukrainian drones downed overnight. Kyiv offers a "
     "Black Sea ceasefire for grain ships.",
     "drones"),
    ("TAIWAN  •  ELECTION",
     "TAIWAN VOTES AS CHINA WATCHES",
     "Elections in 22 cities and counties and a nuclear-power vote, as "
     "China sent 33 warplanes around the island.",
     "taiwan"),
    ("VICTORIA  •  LABOR'S 12 YEARS END",
     "LABOR LOSES VICTORIA",
     "Ben Carroll conceded defeat. Liberal leader Jess Wilson becomes "
     "Victoria's first elected female premier.",
     "victoria"),
]):
    d.text((cx0, MY), kicker, font=font(SANS_B, 16), fill=RED)
    ix, iy = cx0, MY + 26
    if art == "drones":
        d.rectangle([ix, iy, ix + cw, iy + 104], fill=NAVY)
        for sx, sy in [(ix + 40, iy + 20), (ix + 120, iy + 14), (ix + 250, iy + 26),
                       (ix + 200, iy + 44), (ix + 70, iy + 52)]:
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        d.ellipse([ix + 240, iy + 8, ix + 272, iy + 40], fill=(240, 230, 200))
        for dx, dy, s in [(ix + 60, iy + 55, 1.0), (ix + 150, iy + 38, 0.8), (ix + 220, iy + 70, 0.9)]:
            d.rectangle([dx - 12 * s, dy - 4, dx + 12 * s, dy + 4], fill=(220, 220, 220))
            d.line([(dx - 20 * s, dy - 10), (dx + 20 * s, dy - 10)], fill=(220, 220, 220), width=2)
            d.line([(dx - 20 * s, dy + 10), (dx + 20 * s, dy + 10)], fill=(220, 220, 220), width=2)
            d.line([(dx, dy - 12), (dx, dy + 12)], fill=(220, 220, 220), width=2)
        bx, by = ix + 150, iy + 78
        bpts = []
        for i in range(12):
            ang = math.pi * 2 * i / 12
            r = 16 if i % 2 == 0 else 8
            bpts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
        d.polygon(bpts, fill=(250, 196, 60))
    elif art == "taiwan":
        d.rectangle([ix, iy, ix + cw, iy + 104], fill=(214, 232, 244))
        d.rectangle([ix + 16, iy + 12, ix + 116, iy + 62], fill=(196, 30, 30))
        d.rectangle([ix + 16, iy + 12, ix + 66, iy + 37], fill=(20, 50, 110))
        d.ellipse([ix + 31, iy + 17, ix + 51, iy + 37], fill=(255, 255, 255))
        d.rectangle([ix + 160, iy + 42, ix + 284, iy + 96], fill=(30, 60, 110))
        d.rectangle([ix + 150, iy + 32, ix + 294, iy + 46], fill=(24, 48, 90))
        d.rectangle([ix + 200, iy + 37, ix + 244, iy + 41], fill=(10, 20, 40))
        d.polygon([(ix + 205, iy + 34), (ix + 225, iy + 4), (ix + 245, iy + 34)], fill=(255, 255, 255))
        d.line([(ix + 218, iy + 14), (ix + 226, iy + 24)], fill=RED, width=3)
        d.line([(ix + 232, iy + 8), (ix + 218, iy + 26)], fill=RED, width=3)
    else:  # victoria parliament
        d.rectangle([ix, iy, ix + cw, iy + 104], fill=(200, 222, 238))
        d.ellipse([ix + 240, iy + 8, ix + 272, iy + 40], fill=(250, 220, 120))
        d.rectangle([ix + 40, iy + 52, ix + 260, iy + 96], fill=(232, 226, 210))
        d.polygon([(ix + 30, iy + 54), (ix + 150, iy + 20), (ix + 270, iy + 54)], fill=(200, 190, 168))
        for colx in range(ix + 60, ix + 250, 38):
            d.rectangle([colx, iy + 56, colx + 12, iy + 96], fill=(250, 246, 236))
        d.ellipse([ix + 138, iy + 30, ix + 162, iy + 54], fill=(180, 170, 150))
        for sx, sy in [(ix + 20, iy + 18), (ix + 280, iy + 66), (ix + 290, iy + 20)]:
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))
    y = MY + 142
    for line in wrap(d, head, font(SERIF, 24), cw):
        d.text((cx0, y), line, font=font(SERIF, 24), fill=INK)
        y += 30
    y = para(d, cx0, y + 4, body, font(SANS, 15), cw, 21)
    assert y <= 786, (head, y)

rule(d, 36, 788, 988, 2)

# ---------------------------------------------------------------- bottom row: 2 columns, flag bars
BOTTOM = [
    (36, 460, "SPAIN  •  ELECTION",
     "SPAIN HEADS TO SNAP POLL",
     "Spaniards vote Sunday in a snap election; final polls put the "
     "conservatives ahead of PM Sánchez.",
     [(196, 30, 30), (250, 200, 40), (196, 30, 30)]),
    (528, 460, "GERMANY  •  BUDGET",
     "GERMANY'S €556BN BUDGET",
     "The Bundestag passed a record 2027 budget, 317–260: €210bn in new "
     "borrowing, €12bn in aid for Ukraine.",
     [(20, 20, 20), (200, 20, 20), (250, 200, 40)]),
]
BY = 802
for bx0, bw, kicker, head, body, stripes in BOTTOM:
    d.text((bx0, BY), kicker, font=font(SANS_B, 16), fill=RED)
    sx = bx0
    for color in stripes:
        d.rectangle([sx, BY + 26, sx + 60, BY + 40], fill=color)
        sx += 60
    y = BY + 50
    for line in wrap(d, head, font(SERIF, 22), bw):
        d.text((bx0, y), line, font=font(SERIF, 22), fill=INK)
        y += 28
    y = para(d, bx0, y + 4, body, font(SANS, 16), bw, 22)
    assert y <= 950, (head, y)

# ---------------------------------------------------------------- footer ticker
d.rectangle([0, 956, W, H], fill=NAVY)
d.text((36, 964), "ALSO TODAY:", font=font(SANS_B, 17), fill=(250, 200, 60))
para(d, 36, 986, "GAZA: Israeli strike kills two MSF staff  •  KENYA: Doomsday cult "
     "leader guilty of 123 deaths  •  RIYADH: Saudi defences down Houthi missile  •  "
     "PERU: Army helicopter crash kills eight",
     font(SANS, 15), 952, 19, color=(235, 235, 235))

img.save("entry.png", optimize=True)
print("saved entry.png")
