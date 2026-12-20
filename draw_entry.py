#!/usr/bin/env python3
"""Draw entry.png: Santa's reindeer caught napping on Christmas Eve.

One wordless picture-book scene, drawn with PIL at 2x and downscaled.
The gag, left to right: a reindeer sprawled asleep in the snow with its
head on a gift-box pillow, one harness strap buckled round its belly and
the other strap unbuckled and trailing loose, big Zzz rising from its dim
red nose, an alarm clock and a tipped cocoa mug in the snow -- while Santa
stands holding the loose strap end, hand on hip, boot tapping, beside a
packed sleigh that is clearly ready and waiting.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (22, 38, 79))
d = ImageDraw.Draw(img, "RGBA")


def sc(points):
    return [(x * S, y * S) for x, y in points]


def ellipse(box, **kw):
    d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S], **kw)


def circle(cx, cy, r, **kw):
    ellipse([cx - r, cy - r, cx + r, cy + r], **kw)


def poly(points, **kw):
    d.polygon(sc(points), **kw)


def line(points, fill, width=4, joint="curve"):
    d.line(sc(points), fill=fill, width=int(width * S), joint=joint)
    for x, y in (points[0], points[-1]):          # round caps
        circle(x, y, width / 2, fill=fill)


def rrect(box, radius, **kw):
    d.rounded_rectangle([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
                        radius=radius * S, **kw)


def rot_ellipse(cx, cy, rx, ry, deg, **kw):
    a = math.radians(deg)
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(a) - y * math.sin(a),
                    cy + x * math.sin(a) + y * math.cos(a)))
    poly(pts, **kw)
    return pts


def bez(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        pts.append((mt**3 * p0[0] + 3 * mt**2 * t * p1[0] +
                    3 * mt * t**2 * p2[0] + t**3 * p3[0],
                    mt**3 * p0[1] + 3 * mt**2 * t * p1[1] +
                    3 * mt * t**2 * p2[1] + t**3 * p3[1]))
    return pts


def arc_pts(cx, cy, rx, ry, a0, a1, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


# ---------------------------------------------------------------- palette
SKY_TOP, SKY_BOT = (18, 32, 72), (52, 84, 134)
SNOW, SNOW_SH = (238, 244, 251), (193, 212, 236)
PINE, PINE_D = (27, 74, 58), (18, 54, 43)
BROWN, BROWN_D, BROWN_L = (154, 98, 56), (122, 74, 40), (217, 180, 138)
MUZZLE = (232, 207, 168)
RED, RED_D = (193, 39, 45), (150, 27, 34)
GOLD = (242, 179, 61)
CREAM = (255, 246, 220)
SKIN = (242, 196, 155)

# ---------------------------------------------------------------- sky
for y in range(H):
    t = y / H
    c = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * t) for i in range(3))
    d.line([(0, y * S), (W * S, y * S)], fill=c, width=S)

random.seed(1224)
for _ in range(150):                              # stars
    x, y = random.uniform(0, W), random.uniform(0, 560)
    r = random.uniform(1.2, 3.2)
    circle(x, y, r, fill=(255, 250, 225, random.randint(120, 255)))
for x, y in [(120, 110), (330, 70), (560, 140), (720, 60), (450, 230)]:
    line([(x - 13, y), (x + 13, y)], (255, 248, 210, 200), 3)
    line([(x, y - 13), (x, y + 13)], (255, 248, 210, 200), 3)
    circle(x, y, 4, fill=CREAM)

circle(878, 128, 86, fill=(255, 240, 190, 60))    # moon glow
circle(878, 128, 64, fill=(255, 243, 200))
circle(852, 104, 13, fill=(240, 222, 168))
circle(902, 150, 10, fill=(240, 222, 168))
circle(884, 168, 7, fill=(240, 222, 168))

# ---------------------------------------------------------------- pines + snow
def pine(cx, base, h, colour):
    w = h * 0.34
    poly([(cx - 7, base), (cx + 7, base), (cx + 5, base - h * 0.16),
          (cx - 5, base - h * 0.16)], fill=(92, 58, 34))
    for i, (fy, fw) in enumerate([(0.10, 1.0), (0.38, 0.76), (0.64, 0.5)]):
        y0 = base - h * fy
        poly([(cx - w * fw, y0), (cx + w * fw, y0), (cx, y0 - h * 0.42)],
             fill=colour)

for cx, h in [(40, 300), (130, 210), (250, 150), (430, 130), (610, 160),
              (760, 120), (990, 260), (905, 170)]:
    pine(cx, 648, h, PINE_D)

ground = [(0, 640)] + [(x, 640 - 26 * math.sin(x / W * math.pi) -
                        10 * math.sin(x / 130)) for x in range(0, W + 1, 32)]
poly(ground + [(W, H), (0, H)], fill=SNOW)
ellipse([-160, 880, 560, 1080], fill=(226, 236, 248))     # drift shading
ellipse([560, 900, 1180, 1090], fill=(226, 236, 248))

# decorated pine, far left
pine(66, 700, 430, PINE)
random.seed(7)
for _ in range(26):
    t = random.random()
    y = 700 - 430 * (0.15 + 0.72 * t)
    spread = 62 * (1 - t) + 8
    x = 66 + random.uniform(-spread, spread)
    circle(x, y, 6, fill=random.choice(
        [(230, 70, 70), GOLD, (90, 190, 230), (120, 220, 140), (255, 150, 200)]))
line([(66, 238), (66, 268)], GOLD, 5)             # star on top
poly([(66, 206), (74, 228), (97, 228), (78, 242), (85, 264), (66, 250),
      (47, 264), (54, 242), (35, 228), (58, 228)], fill=GOLD)

# ---------------------------------------------------------------- sleigh (right, packed & waiting)
# gift sack behind the seat
rot_ellipse(905, 500, 92, 104, 8, fill=(96, 128, 74))
rot_ellipse(905, 500, 92, 104, 8, outline=(74, 102, 56), width=int(5 * S))
rrect([824, 376, 896, 452], 8, fill=(64, 140, 170))       # presents poking out
line([(860, 376), (860, 452)], GOLD, 10)
line([(824, 414), (896, 414)], GOLD, 10)
rrect([898, 392, 968, 460], 8, fill=(150, 90, 180))
line([(933, 392), (933, 460)], CREAM, 10)
poly([(838, 452), (930, 452), (908, 506), (860, 506)], fill=(84, 112, 64))
line([(842, 462), (926, 462)], (60, 84, 44), 8)            # sack rope

# sleigh body: big red curve with a curled front (front faces left, to Santa)
body = (bez((716, 560), (700, 660), (780, 706), (880, 700)) +
        bez((880, 700), (960, 696), (992, 640), (988, 556)) +
        bez((988, 556), (900, 528), (800, 532), (716, 560)))
poly(body, fill=RED)
line(bez((716, 560), (700, 660), (780, 706), (880, 700)), RED_D, 6)
line(bez((724, 566), (820, 540), (920, 540), (984, 562)), GOLD, 10)  # rim
# curled prow scroll
line(arc_pts(724, 540, 34, 34, 90, 430), GOLD, 11)
circle(724, 540, 9, fill=GOLD)
# seat cushion + side swirl
rrect([792, 520, 918, 566], 20, fill=(122, 24, 30))
line(bez((760, 648), (840, 672), (930, 668), (978, 628)), GOLD, 8)
# runners
line(bez((690, 726), (700, 762), (780, 772), (900, 768)) +
     bez((900, 768), (970, 766), (1002, 744), (1006, 712)), GOLD, 10)
line([(760, 700), (748, 764)], GOLD, 9)
line([(930, 694), (936, 764)], GOLD, 9)
line(arc_pts(700, 724, 26, 26, 180, 420), GOLD, 10)        # runner curl
# string lights along the rim
for i in range(9):
    x = 748 + i * 28
    y = 562 + 12 * math.sin(i / 8 * math.pi)
    circle(x, y + 16, 7, fill=[(230, 70, 70), GOLD, (90, 190, 230),
                               (120, 220, 140)][i % 4])

# ---------------------------------------------------------------- reindeer (sprawled asleep)
# soft shadow in the snow
ellipse([70, 768, 610, 856], fill=SNOW_SH)
ellipse([600, 796, 1010, 856], fill=SNOW_SH)

# hind leg kicked out behind, hoof up
line(bez((520, 700), (586, 716), (616, 682), (622, 636)), BROWN, 44)
rot_ellipse(626, 622, 30, 20, -50, fill=BROWN_D)           # hoof
# tail
rot_ellipse(578, 624, 34, 20, 40, fill=BROWN_L)

# body: big sleepy loaf, belly low in the snow
rot_ellipse(372, 688, 228, 118, -4, fill=BROWN)
rot_ellipse(360, 736, 196, 76, -3, fill=BROWN_L)           # pale belly
rot_ellipse(372, 688, 228, 118, -4, outline=BROWN_D, width=int(5 * S))
# dapple spots on the flank
for x, y, r in [(300, 648, 15), (352, 622, 11), (470, 640, 13), (508, 676, 10)]:
    circle(x, y, r, fill=(196, 150, 104, 160))

# front legs folded forward, crossed at the hooves
line(bez((262, 736), (220, 776), (176, 788), (128, 786)), BROWN, 40)
line(bez((300, 756), (262, 798), (214, 812), (162, 808)), BROWN_D, 38)
rot_ellipse(116, 786, 30, 19, 4, fill=BROWN_D)
rot_ellipse(150, 810, 30, 19, 4, fill=(96, 58, 32))

# gift-box pillow under the head
rrect([52, 688, 252, 796], 14, fill=(46, 138, 138))
rrect([52, 688, 252, 796], 14, outline=(32, 104, 104), width=int(5 * S))
line([(152, 688), (152, 796)], GOLD, 16)
line([(52, 742), (252, 742)], GOLD, 16)
ellipse([96, 652, 152, 692], outline=GOLD, width=int(11 * S))   # bow loops
ellipse([152, 652, 208, 692], outline=GOLD, width=int(11 * S))
circle(152, 690, 13, fill=GOLD)

# neck + head resting sideways on the pillow
poly([(196, 588), (300, 610), (330, 716), (222, 730), (168, 662)], fill=BROWN)
rot_ellipse(178, 616, 108, 72, -14, fill=BROWN)            # head
rot_ellipse(96, 652, 62, 44, -14, fill=MUZZLE)             # muzzle
# dim red nose (the famous light, running low) with a faint glow
circle(46, 664, 40, fill=(255, 90, 80, 70))
circle(46, 664, 27, fill=(214, 48, 48))
circle(37, 654, 9, fill=(255, 170, 160))
# sleepy smile + a drip of drool onto the pillow
line(arc_pts(96, 668, 34, 24, 15, 105), BROWN_D, 5)
line([(84, 692), (82, 716)], (150, 200, 235), 7)
circle(82, 722, 7, fill=(150, 200, 235))
# closed eye: one happy curve, plus rosy cheek
line(arc_pts(178, 606, 26, 20, 10, 170), (60, 36, 20), 8)
circle(196, 648, 17, fill=(232, 140, 120, 150))
# flopped ear
rot_ellipse(262, 578, 46, 20, 38, fill=BROWN_D)
rot_ellipse(262, 578, 30, 11, 38, fill=(222, 168, 140))
# antlers, one tall, one drooping with a bauble caught on it
def antler(base, lean, scale, colour=(122, 84, 50)):
    bx, by = base
    main = [(bx, by), (bx + 26 * lean * scale, by - 74 * scale),
            (bx + 66 * lean * scale, by - 138 * scale),
            (bx + 118 * lean * scale, by - 178 * scale)]
    line(bez(*main), colour, 15 * scale)
    for t, (dx, dy) in [(0.3, (-6, -58)), (0.55, (16, -64)), (0.8, (38, -56))]:
        # point along the main beam, roughly
        px = bx + (26 + 92 * t) * lean * scale
        py = by - (74 + 104 * t) * scale
        line(bez((px, py), (px + dx * scale, py + dy * 0.5 * scale),
                 (px + dx * 1.4 * scale, py + dy * scale),
                 (px + dx * 1.5 * scale, py + dy * 1.25 * scale)),
             colour, 10 * scale)

antler((228, 556), 1.0, 1.0)
antler((262, 566), 1.25, 0.82, colour=(104, 70, 42))
circle(352, 448, 15, fill=(90, 190, 230))                  # bauble on antler
circle(347, 443, 5, fill=(220, 245, 255))
line([(352, 420), (352, 434)], GOLD, 4)

# ---- harness, HALF on: collar + one buckled belly strap with bells...
# In side view a strap round the barrel is a band across the visible flank,
# following the body's curve from its top edge to its belly.
collar = (bez((262, 578), (252, 650), (262, 712), (286, 748)) +
          bez((330, 736), (316, 660), (312, 606), (306, 574)))
poly(collar, fill=RED)
line(bez((262, 578), (252, 650), (262, 712), (286, 748)), RED_D, 5)
for x, y in [(282, 742), (306, 724)]:
    circle(x, y, 14, fill=GOLD)
    line([(x - 9, y + 5), (x + 9, y + 5)], (170, 120, 30), 4)
strap = (bez((428, 586), (412, 686), (424, 772), (446, 802)) +
         bez((500, 796), (478, 700), (478, 630), (484, 592)))
poly(strap, fill=RED)
line(bez((428, 586), (412, 686), (424, 772), (446, 802)), RED_D, 5)
line(bez((484, 592), (478, 630), (478, 700), (500, 796)), RED_D, 5)
rrect([428, 644, 492, 702], 10, outline=GOLD, width=int(11 * S))  # buckle, done up
line([(460, 644), (460, 702)], GOLD, 9)
for x, y in [(446, 796), (482, 788)]:
    circle(x, y, 15, fill=GOLD)
    line([(x - 9, y + 5), (x + 9, y + 5)], (170, 120, 30), 4)

# ...and the other strap unbuckled, trailing loose across the snow to Santa,
# who holds its empty buckle up like evidence (drawn here, his hand over it)
loose = (bez((492, 716), (536, 792), (556, 834), (612, 826)) +
         bez((612, 826), (650, 820), (640, 764), (596, 722)))
line(loose, RED_D, 26)
line(loose, RED, 18)
rrect([548, 676, 608, 730], 10, outline=GOLD, width=int(11 * S))  # loose buckle
line([(578, 676), (578, 730)], GOLD, 9)
# slack reins sagging from the collar toward the sleigh prow
line(bez((322, 592), (470, 676), (612, 652), (716, 552)), (110, 72, 40), 9)

# ---------------------------------------------------------------- Santa, caught him
# legs + boots (one boot raised, tapping)
line([(668, 716), (660, 798)], RED_D, 46)
line([(724, 716), (742, 782)], RED_D, 46)
poly([(626, 792), (694, 792), (700, 824), (622, 824)], fill=(40, 32, 30))
poly([(706, 772), (772, 758), (782, 790), (714, 802)], fill=(40, 32, 30))
for r in (26, 44):                                          # tapping motion arcs
    line(arc_pts(786, 812, r, r * 0.7, -40, 60), (120, 150, 190), 6)
# coat
poly([(622, 540), (770, 540), (788, 736), (604, 736)], fill=RED)
line([(696, 540), (696, 736)], CREAM, 20)                   # fur trim
rrect([604, 664, 788, 706], 8, fill=(40, 32, 30))           # belt
rrect([668, 664, 724, 706], 8, outline=GOLD, width=int(10 * S))
poly([(604, 736), (788, 736), (788, 762), (604, 762)], fill=CREAM)  # hem
# arm on hip (right side)
line(bez((762, 566), (824, 610), (826, 676), (772, 700)), RED, 44)
circle(766, 702, 24, fill=SKIN)
# arm reaching down-left, holding the loose buckle up like evidence
line(bez((634, 570), (592, 618), (584, 668), (594, 706)), RED, 44)
circle(596, 712, 24, fill=SKIN)
# head, beard, hat
circle(696, 452, 62, fill=SKIN)
rot_ellipse(696, 540, 76, 92, 0, fill=(250, 250, 248))      # beard
rot_ellipse(696, 500, 62, 40, 0, fill=(250, 250, 248))
circle(672, 446, 8, fill=(40, 32, 30))                      # eyes, unimpressed
circle(720, 446, 8, fill=(40, 32, 30))
line([(650, 424), (688, 436)], (250, 250, 248), 11)         # brows angled down
line([(742, 424), (704, 436)], (250, 250, 248), 11)
circle(696, 470, 15, fill=(238, 150, 130))                  # nose
circle(648, 478, 15, fill=(238, 150, 130, 160))
circle(744, 478, 15, fill=(238, 150, 130, 160))
line(arc_pts(696, 512, 24, 16, 200, 340), (160, 90, 80), 6)  # flat mouth in beard
poly([(626, 420), (766, 420), (736, 316), (668, 300), (630, 372)], fill=RED)
rrect([620, 402, 772, 444], 20, fill=CREAM)                 # hat brim
line(bez((736, 316), (792, 330), (800, 386), (772, 420)), RED, 40)
circle(768, 428, 26, fill=CREAM)                            # pom-pom

# ---------------------------------------------------------------- props in the snow
# alarm clock, hands nearly at midnight, bells silent
circle(392, 856, 46, fill=CREAM, outline=RED, width=int(12 * S))
circle(356, 812, 17, fill=GOLD)
circle(428, 812, 17, fill=GOLD)
line([(392, 856), (392, 824)], (40, 32, 30), 8)             # minute hand up
line([(392, 856), (376, 834)], (40, 32, 30), 10)            # hour hand near 12
circle(392, 856, 7, fill=RED)
line([(362, 894), (350, 916)], RED_D, 9)
line([(422, 894), (434, 916)], RED_D, 9)
# tipped-over cocoa mug with a spill
ellipse([486, 872, 586, 902], fill=(150, 96, 58))           # spill
rrect([520, 826, 584, 884], 12, fill=(64, 140, 170))
ellipse([520, 820, 584, 848], fill=(110, 66, 38))           # cocoa surface
line(arc_pts(596, 854, 18, 20, -80, 80), (64, 140, 170), 10)
circle(540, 832, 8, fill=CREAM)                             # marshmallows
circle(562, 838, 7, fill=CREAM)
# hoofprints wandering in and stopping
for x, y in [(120, 900), (196, 928), (278, 902), (356, 934)]:
    ellipse([x - 16, y - 9, x + 16, y + 9], fill=SNOW_SH)

# ---------------------------------------------------------------- Zzz (snore notation, no words)
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for (x, y, size, ang) in [(118, 512, 54, -12), (176, 432, 78, -8),
                          (252, 328, 112, -5)]:
    layer = Image.new("RGBA", (size * 2 * S, size * 2 * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    font = ImageFont.truetype(font_path, int(size * S))
    ld.text((size * S // 2, size * S // 2), "Z", font=font, anchor="mm",
            fill=(205, 228, 255), stroke_width=int(3 * S),
            stroke_fill=(70, 110, 170))
    layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int((x - size) * S), int((y - size) * S)), layer)

# falling snow, a few soft flakes over everything
random.seed(25)
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, H)
    circle(x, y, random.uniform(2, 5), fill=(255, 255, 255, 170))

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
