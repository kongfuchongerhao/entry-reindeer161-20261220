"""Santa's Reindeer Caught Napping on the Job.

Peak moment, one image plus caption: the sleigh is parked crooked on a
snowy rooftop, the whole reindeer team is asleep in harness -- one using
a present as a pillow, one drooling over the roof edge, one flat on its
back with its legs in the air -- and Santa tiptoes past with a finger to
his lips, alarm clock in hand, begging the viewer not to wake them.
Drawn with PIL shapes/gradients at 2x, downscaled to 1024x1024.
Writes entry.png and a one-line caption entry.txt.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
random.seed(161)

img = Image.new("RGB", (W, H), (16, 22, 58))
d = ImageDraw.Draw(img, "RGBA")

INK = (34, 26, 40)
SNOW = (240, 246, 255)
SNOW_SH = (196, 214, 240)
ROOF = (74, 52, 84)
ROOF_D = (54, 38, 66)
BRICK = (150, 74, 66)
RED = (206, 44, 52)
RED_D = (158, 30, 42)
GOLD = (246, 192, 66)
CREAM = (252, 244, 226)
SKIN = (250, 202, 164)
DEER = (168, 108, 66)
DEER_D = (128, 78, 46)
DEER_L = (226, 182, 132)
ANTLER = (204, 164, 108)
GREEN = (46, 128, 84)
TEAL = (52, 148, 156)
PINK = (244, 140, 150)


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, width=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def poly(pts, fill, outline=None, width=5):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def line(pts, fill, width=6):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width=6):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name,
                              sc(size))


# ---------------- night sky gradient, stars, sleepy moon ----------------
for y in range(0, 1024, 4):
    t = y / 1024
    col = (int(14 + 40 * t), int(20 + 34 * t), int(56 + 44 * t))
    d.rectangle(box(0, y, 1024, y + 4), fill=col)
for _ in range(170):
    x, y = random.uniform(0, 1024), random.uniform(0, 560)
    r = random.uniform(1.2, 3.4)
    ell(x - r, y - r, x + r, y + r, (255, 250, 220, random.randint(90, 230)))
for x, y in [(120, 90), (420, 60), (640, 150), (250, 220), (90, 330)]:
    line([(x - 14, y), (x + 14, y)], (255, 244, 190), 4)
    line([(x, y - 14), (x, y + 14)], (255, 244, 190), 4)
# moon, top right, half asleep itself
ell(806, 44, 978, 216, (250, 238, 190), INK, 6)
ell(838, 74, 880, 116, (238, 220, 160))
ell(900, 140, 946, 186, (238, 220, 160))
arc(848, 108, 900, 148, 15, 165, INK, 7)          # closed eye
arc(908, 158, 952, 196, 200, 330, INK, 6)        # small yawn-smile
ell(818, 140, 862, 172, (244, 170, 150, 170))    # blush
# distant rooftops + pine silhouettes
poly([(0, 640), (150, 540), (310, 640)], (30, 34, 72))
poly([(660, 640), (830, 520), (1024, 640)], (30, 34, 72))
for x, h in [(52, 190), (966, 220), (700, 130)]:
    for i in range(3):
        wdt = 66 - i * 16
        poly([(x - wdt, 660 - i * 52), (x + wdt, 660 - i * 52),
              (x, 660 - h + i * 10)], (24, 62, 58))
    rrect(x - 9, 646, x + 9, 682, 4, (70, 46, 34))

# ---------------- main house: wall, warm windows, roof ----------------
d.rectangle(box(0, 700, 1024, 1024), fill=(96, 62, 74))
for y in range(716, 1024, 34):
    line([(0, y), (1024, y)], (84, 52, 64), 3)
for wx, wy in [(70, 800), (300, 830), (760, 810)]:
    rrect(wx, wy, wx + 128, wy + 148, 10, (255, 196, 92), INK, 7)
    line([(wx + 64, wy), (wx + 64, wy + 148)], INK, 6)
    line([(wx, wy + 74), (wx + 128, wy + 74)], INK, 6)
    poly([(wx + 18, wy + 132), (wx + 64, wy + 52), (wx + 110, wy + 132)],
         (38, 110, 70))                            # tree silhouette inside
    ell(wx + 56, wy + 40, wx + 74, wy + 58, GOLD)
# roof slab the sleigh is parked on
poly([(-20, 712), (150, 512), (880, 512), (1044, 712)], ROOF, INK, 7)
for x in range(60, 1000, 92):
    line([(x, 540), (x - 34, 700)], ROOF_D, 5)
poly([(-20, 712), (150, 512), (880, 512), (1044, 712),
      (1044, 736), (-20, 736)], SNOW)              # snow lip on the eave
for x in range(30, 1024, 86):                      # icicles
    poly([(x, 730), (x + 16, 730), (x + 8, 730 + 26 + (x % 3) * 12)],
         (205, 232, 250))
# string lights sagging along the eave
bulb_cols = [RED, GOLD, TEAL, PINK, GREEN]
for i in range(15):
    x = 36 + i * 68
    y = 752 + int(16 * math.sin(i * 1.7))
    if i:
        px, py = 36 + (i - 1) * 68, 752 + int(16 * math.sin((i - 1) * 1.7))
        line([(px, py - 14), ((px + x) / 2, max(px, x) * 0 + 766), (x, y - 14)],
             INK, 3)
    ell(x - 11, y - 11, x + 11, y + 13, bulb_cols[i % 5], INK, 3)
    ell(x - 4, y - 6, x + 3, y + 1, (255, 255, 255, 200))

# chimney with smoke curls, milk & cookies left out on the roof
rrect(56, 392, 146, 580, 6, BRICK, INK, 7)
for y in range(424, 572, 34):
    line([(60, y), (142, y)], (120, 56, 50), 4)
rrect(42, 370, 160, 406, 8, SNOW, INK, 6)
for i, (cx, cy, r) in enumerate([(104, 334, 24), (136, 290, 32),
                                  (182, 240, 42), (240, 188, 52)]):
    ell(cx - r, cy - r * 0.8, cx + r, cy + r * 0.8, (226, 234, 250, 215))
ell(96, 640, 170, 664, CREAM, INK, 5)              # cookie plate
for cx, cy in [(116, 646), (142, 642), (129, 634)]:
    ell(cx - 15, cy - 11, cx + 15, cy + 11, (196, 138, 82), INK, 4)
    for dx, dy in [(-6, -3), (5, 2), (0, -6)]:
        ell(cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3, (90, 52, 30))
rrect(178, 610, 212, 656, 6, (240, 248, 255), INK, 5)   # glass of milk
line([(178, 624), (212, 624)], (190, 216, 240), 5)

# snow blanket on the roof deck + Santa's tiptoe footprints
poly([(120, 580), (910, 580), (970, 712), (60, 712)], SNOW)
for i in range(6):
    fx, fy = 180 + i * 30, 692 - (i % 2) * 14
    ell(fx - 13, fy - 6, fx + 13, fy + 6, SNOW_SH)

# ---------------- sleigh, parked crooked, sack of gifts ----------------
line([(660, 606), (950, 606)], GOLD, 10)           # runners
arc(900, 552, 990, 620, 270, 90, GOLD, 10)
line([(700, 606), (718, 566)], GOLD, 8)
line([(900, 606), (882, 566)], GOLD, 8)
poly([(664, 566), (692, 472), (920, 472), (958, 566), (896, 592),
      (716, 592)], RED, INK, 8)
poly([(664, 566), (692, 472), (744, 472), (734, 592), (716, 592)], RED_D)
arc(748, 484, 884, 576, 0, 360, GOLD, 6)           # gold scrollwork
ell(796, 510, 836, 550, GOLD, INK, 5)
# gift sack bulging out of the sleigh
ell(706, 356, 912, 492, (122, 84, 52), INK, 8)
ell(746, 402, 874, 492, (104, 68, 42))
line([(754, 380), (864, 380)], (84, 54, 32), 9)    # tied neck
poly([(786, 380), (746, 332), (802, 336)], (122, 84, 52), INK, 6)
poly([(836, 380), (876, 330), (820, 334)], (122, 84, 52), INK, 6)


def gift(cx, cy, wdt, hgt, body, ribbon, tilt=0):
    rrect(cx - wdt / 2, cy - hgt / 2, cx + wdt / 2, cy + hgt / 2, 8,
          body, INK, 6)
    line([(cx, cy - hgt / 2), (cx, cy + hgt / 2)], ribbon, 11)
    line([(cx - wdt / 2, cy), (cx + wdt / 2, cy)], ribbon, 9)
    ell(cx - 22, cy - hgt / 2 - 20, cx - 2, cy - hgt / 2 + 2, ribbon, INK, 4)
    ell(cx + 2, cy - hgt / 2 - 20, cx + 22, cy - hgt / 2 + 2, ribbon, INK, 4)


gift(756, 350, 84, 70, TEAL, GOLD)
gift(850, 340, 76, 64, RED, CREAM)
gift(802, 296, 64, 56, GREEN, PINK)
gift(958, 668, 66, 56, TEAL, PINK)                 # one already delivered

# ---------------- the reindeer team: asleep in harness ----------------
def antlers(cx, cy, spread=64, tall=96, flip=1):
    for sgn in (-1, 1):
        bx = cx + sgn * spread * 0.42 * flip
        tip = (bx + sgn * spread * 0.75 * flip, cy - tall)
        mid = (bx + sgn * spread * 0.4 * flip, cy - tall * 0.55)
        for col, wd in [((96, 66, 40), 19), (ANTLER, 12)]:
            line([(bx, cy), mid, tip], col, wd)
            line([mid, (mid[0] + sgn * 34 * flip, mid[1] - 30)], col, wd - 3)
            line([(bx, cy - tall * 0.28),
                  (bx + sgn * 38 * flip, cy - tall * 0.28 - 26)], col, wd - 3)
            line([tip, (tip[0] - sgn * 6 * flip, tip[1] - 30)], col, wd - 4)


def deer_head(cx, cy, nose_col=(70, 44, 40), drool=False, tongue=False):
    antlers(cx, cy - 44)
    ell(cx - 58, cy - 66, cx - 8, cy - 18, DEER_D, INK, 6)    # ears
    ell(cx + 8, cy - 66, cx + 58, cy - 18, DEER_D, INK, 6)
    ell(cx - 52, cy - 58, cx - 18, cy - 28, PINK)
    ell(cx + 18, cy - 58, cx + 52, cy - 28, PINK)
    ell(cx - 56, cy - 62, cx + 56, cy + 58, DEER, INK, 8)     # head
    ell(cx - 38, cy + 8, cx + 38, cy + 62, DEER_L, INK, 5)    # muzzle
    ell(cx - 17, cy + 18, cx + 17, cy + 46, nose_col, INK, 5)  # nose
    ell(cx - 8, cy + 22, cx + 4, cy + 33, (255, 255, 255, 210))
    arc(cx - 46, cy - 30, cx - 10, cy + 2, 15, 165, INK, 8)   # shut eyes
    arc(cx + 10, cy - 30, cx + 46, cy + 2, 15, 165, INK, 8)
    ell(cx - 52, cy + 2, cx - 24, cy + 26, (244, 150, 130, 150))
    ell(cx + 24, cy + 2, cx + 52, cy + 26, (244, 150, 130, 150))
    if tongue:
        poly([(cx - 12, cy + 56), (cx + 16, cy + 56), (cx + 12, cy + 92),
              (cx - 4, cy + 96)], PINK, INK, 5)
    if drool:
        line([(cx + 26, cy + 58), (cx + 30, cy + 96)], (170, 220, 250), 7)
        ell(cx + 22, cy + 94, cx + 38, cy + 114, (170, 220, 250), INK, 3)


def zzz(x, y, size, alpha=255):
    d.text((sc(x), sc(y)), "Z", font=font(size),
           fill=(210, 228, 255, alpha), stroke_width=sc(2),
           stroke_fill=(40, 50, 110, alpha))


# deer A: head pillowed on a present, blanket over its back
ell(398, 596, 596, 706, DEER, INK, 8)
poly([(440, 602), (584, 596), (596, 664), (452, 676)], TEAL, INK, 6)
for x in range(472, 584, 36):
    line([(x, 600), (x + 8, 670)], (38, 112, 120), 6)
line([(452, 694), (548, 694)], DEER_D, 24)         # folded legs
ell(534, 682, 566, 706, INK)
gift(402, 686, 108, 72, RED, GOLD)                 # the pillow-present
deer_head(402, 618)
zzz(462, 500, 40)
zzz(492, 452, 56)
zzz(528, 392, 74)

# deer B: flat on its back, legs in the air, harness still on
ell(592, 590, 792, 692, DEER, INK, 8)
ell(632, 612, 756, 678, DEER_L)                    # belly up
for lx, ly in [(646, 596), (694, 580), (740, 584), (776, 604)]:
    line([(lx, ly + 34), (lx - 8, ly - 40)], DEER_D, 25)
    ell(lx - 24, ly - 64, lx + 8, ly - 34, INK)    # hooves up
line([(616, 630), (772, 630)], RED, 14)            # harness strap
ell(684, 618, 712, 646, GOLD, INK, 4)              # bell
deer_head(598, 646, tongue=True)
zzz(516, 548, 38)

# deer C (red nose): chin down, drooling, fairy lights tangled in antlers
ell(768, 606, 972, 712, DEER, INK, 8)
line([(800, 700), (900, 700)], DEER_D, 24)
ell(886, 688, 918, 712, INK)
poly([(958, 622), (1000, 596), (996, 648)], DEER_L, INK, 6)   # tail
line([(792, 632), (948, 632)], RED, 15)            # harness
for bx in (830, 890, 940):
    ell(bx - 13, 636, bx + 13, 662, GOLD, INK, 4)  # bells
deer_head(838, 630, nose_col=(232, 40, 48), drool=True)
ell(806, 632, 870, 696, (255, 90, 90, 70))         # nose glow
for i, (lx, ly) in enumerate([(770, 518), (798, 488), (838, 472),
                                (880, 478), (912, 504), (928, 538)]):
    ell(lx - 10, ly - 10, lx + 10, ly + 10, bulb_cols[i % 5], INK, 3)
zzz(930, 430, 42)
zzz(962, 382, 56)
# slack reins from sleigh down to the sleeping team
line([(690, 560), (640, 606)], (110, 70, 40), 7)
line([(712, 576), (790, 620)], (110, 70, 40), 7)

# ---------------- Santa, tiptoeing, finger to his lips ----------------
sx, sy = 228, 408                                  # head centre
# legs mid-tiptoe, one boot raised
line([(sx - 26, sy + 196), (sx - 44, sy + 262)], RED_D, 34)
line([(sx + 30, sy + 196), (sx + 66, sy + 238)], RED_D, 34)
poly([(sx - 78, sy + 258), (sx - 16, sy + 258), (sx - 16, sy + 284),
      (sx - 88, sy + 284)], INK)                   # planted boot
poly([(sx + 44, sy + 230), (sx + 104, sy + 216), (sx + 112, sy + 242),
      (sx + 54, sy + 258)], INK)                   # tiptoe boot
# coat and belly
poly([(sx - 74, sy + 66), (sx + 74, sy + 66), (sx + 92, sy + 216),
      (sx - 92, sy + 216)], RED, INK, 8)
ell(sx - 80, sy + 96, sx + 80, sy + 224, RED, INK, 7)
line([(sx, sy + 78), (sx, sy + 216)], CREAM, 22)
rrect(sx - 84, sy + 160, sx + 84, sy + 196, 10, INK)
rrect(sx - 26, sy + 164, sx + 26, sy + 192, 6, GOLD, INK, 5)
rrect(sx - 94, sy + 204, sx + 94, sy + 232, 12, CREAM, INK, 6)
# right arm bent up toward his mouth (hand drawn after the beard)
line([(sx + 66, sy + 96), (sx + 126, sy + 158), (sx + 52, sy + 84)],
     RED, 36)
# left arm down at his side, holding a ringing alarm clock
line([(sx - 66, sy + 96), (sx - 118, sy + 176)], RED, 36)
ell(sx - 136, sy + 160, sx - 100, sy + 196, SKIN, INK, 6)
ell(sx - 164, sy + 186, sx - 88, sy + 262, CREAM, INK, 8)    # clock face
arc(sx - 164, sy + 186, sx - 88, sy + 262, 0, 360, RED, 10)
ell(sx - 164, sy + 166, sx - 136, sy + 192, GOLD, INK, 5)    # bells
ell(sx - 116, sy + 166, sx - 88, sy + 192, GOLD, INK, 5)
line([(sx - 126, sy + 224), (sx - 126, sy + 198)], INK, 7)   # hands: midnight
line([(sx - 126, sy + 224), (sx - 106, sy + 232)], INK, 7)
for a in (-34, 0, 34):                                       # ring marks
    line([(sx - 180, sy + 200 + a), (sx - 196, sy + 192 + a)], GOLD, 6)
# head, beard, hat
ell(sx - 56, sy - 58, sx + 56, sy + 54, SKIN, INK, 7)
ell(sx - 66, sy - 6, sx + 66, sy + 108, CREAM, INK, 6)        # beard
poly([(sx - 52, sy + 66), (sx + 52, sy + 66), (sx, sy + 138)],
     CREAM, INK, 6)
ell(sx - 36, sy + 22, sx + 36, sy + 58, CREAM)                # moustache
arc(sx - 20, sy + 40, sx + 20, sy + 72, 20, 160, (190, 160, 130), 5)
ell(sx - 15, sy - 2, sx + 15, sy + 26, (240, 150, 130), INK, 5)  # nose
ell(sx - 40, sy - 34, sx - 14, sy - 8, (255, 255, 255), INK, 5)
ell(sx + 14, sy - 34, sx + 40, sy - 8, (255, 255, 255), INK, 5)
ell(sx - 34, sy - 28, sx - 20, sy - 14, INK)                  # pupils: at us
ell(sx + 20, sy - 28, sx + 34, sy - 14, INK)
arc(sx - 46, sy - 52, sx - 8, sy - 28, 200, 330, CREAM, 10)   # raised brows
arc(sx + 8, sy - 52, sx + 46, sy - 28, 210, 340, CREAM, 10)
ell(sx - 54, sy + 8, sx - 26, sy + 32, (244, 150, 130, 170))
ell(sx + 26, sy + 8, sx + 54, sy + 32, (244, 150, 130, 170))
poly([(sx - 62, sy - 40), (sx + 62, sy - 40), (sx + 30, sy - 128),
      (sx + 96, sy - 96)], RED, INK, 7)                       # floppy hat
rrect(sx - 68, sy - 58, sx + 68, sy - 30, 13, CREAM, INK, 6)
ell(sx + 78, sy - 112, sx + 116, sy - 74, CREAM, INK, 6)      # pompom
# the shush: one finger pressed to his lips, in front of the beard
ell(sx + 6, sy + 56, sx + 44, sy + 96, SKIN, INK, 6)          # hand
line([(sx + 14, sy + 64), (sx + 10, sy + 30)], SKIN, 18)      # finger up
ell(sx + 1, sy + 20, sx + 19, sy + 38, SKIN, INK, 4)          # fingertip

# falling snow over everything
for _ in range(240):
    x, y = random.uniform(0, 1024), random.uniform(0, 940)
    r = random.uniform(1.6, 4.6)
    ell(x - r, y - r, x + r, y + r, (255, 255, 255, random.randint(70, 190)))

# ---------------- caption strip ----------------
d.rectangle(box(0, 940, 1024, 1024), fill=(18, 20, 48))
line([(0, 940), (1024, 940)], GOLD, 5)
CAPTION = "Shh... five more minutes, Santa."
f = font(46)
tw = d.textlength(CAPTION, font=f) / S
d.text((sc((1024 - tw) / 2), sc(956)), CAPTION, font=f, fill=CREAM)

out = img.resize((1024, 1024), Image.LANCZOS)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out.save(os.path.join(out_dir, "entry.png"), optimize=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(CAPTION + " The whole team is asleep in harness, "
             "and the sleigh is not going anywhere without them.")
print("wrote entry.png 1024x1024 + entry.txt caption")
