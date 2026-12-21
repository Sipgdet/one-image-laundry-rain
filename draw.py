"""Draw the laundry-rain scene with PIL at 2x, downscale to 1024."""
import math
import random
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (135, 206, 250))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)


def p(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def ell(b, **kw):
    d.ellipse(box(*b), **kw)


def rrect(b, r, **kw):
    d.rounded_rectangle(box(*b), radius=r * S, **kw)


def line(pts, fill, w):
    d.line([p(x, y) for x, y in pts], fill=fill, width=int(w * S),
           joint="curve")


def poly(pts, **kw):
    d.polygon([p(x, y) for x, y in pts], **kw)


def arc(b, a0, a1, fill, w):
    d.arc(box(*b), a0, a1, fill=fill, width=int(w * S))


INK = (38, 42, 66)

# --- sky gradient ---
for y in range(820 * S):
    t = y / (820 * S)
    c = (int(110 + 90 * t), int(195 + 45 * t), int(250 - 10 * t))
    d.line([(0, y), (W, y)], fill=c)

# --- sun, top left, cheerfully unbothered ---
for a in range(0, 360, 30):
    x0 = 128 + 92 * math.cos(math.radians(a))
    y0 = 128 + 92 * math.sin(math.radians(a))
    x1 = 128 + 128 * math.cos(math.radians(a))
    y1 = 128 + 128 * math.sin(math.radians(a))
    line([(x0, y0), (x1, y1)], (255, 196, 0), 13)
ell((58, 58, 198, 198), fill=(255, 214, 64), outline=(240, 160, 0), width=6 * S)
ell((96, 104, 112, 126), fill=INK)
ell((144, 104, 160, 126), fill=INK)
arc((100, 118, 156, 162), 15, 165, INK, 7)

# --- innocent white clouds, far from the crime scene ---
def white_cloud(cx, cy, s):
    for dx, dy, r in [(-70, 10, 42), (-25, -22, 55), (35, -14, 48), (78, 12, 36)]:
        ell((cx + (dx - r) * s, cy + (dy - r) * s,
             cx + (dx + r) * s, cy + (dy + r) * s), fill=(255, 255, 255))
    rrect((cx - 105 * s, cy - 5 * s, cx + 112 * s, cy + 42 * s), 22 * s,
          fill=(255, 255, 255))

white_cloud(880, 96, 0.8)

# --- ground ---
d.rectangle(box(0, 800, 1024, 1024), fill=(96, 190, 92))
d.rectangle(box(0, 800, 1024, 828), fill=(122, 208, 110))
for _ in range(260):
    x = random.uniform(0, 1024)
    y = random.uniform(826, 1018)
    line([(x, y), (x + random.uniform(-4, 4), y - random.uniform(8, 18))],
         (70, 165, 70), 3)
for _ in range(26):
    x = random.uniform(20, 1004)
    y = random.uniform(850, 1000)
    if 300 < x < 740 and y < 950:
        continue
    col = random.choice([(255, 110, 160), (255, 230, 90), (255, 255, 255)])
    for a in range(0, 360, 72):
        ell((x + 8 * math.cos(math.radians(a)) - 6,
             y + 8 * math.sin(math.radians(a)) - 6,
             x + 8 * math.cos(math.radians(a)) + 6,
             y + 8 * math.sin(math.radians(a)) + 6), fill=col)
    ell((x - 5, y - 5, x + 5, y + 5), fill=(255, 170, 0))

# --- fence behind ---
for x in range(-10, 1040, 64):
    rrect((x, 716, x + 44, 812), 8, fill=(238, 226, 205),
          outline=(196, 178, 150), width=3 * S)
d.rectangle(box(0, 742, 1024, 762), fill=(226, 210, 182))
d.rectangle(box(0, 782, 1024, 800), fill=(226, 210, 182))

# --- THE cloud: dark, parked exactly over the laundry, smug ---
CLOUD = (74, 82, 116)
CLOUD_D = (52, 58, 90)
for dx, dy, r in [(-190, 30, 88), (-105, -38, 112), (10, -62, 128),
                  (125, -34, 106), (205, 34, 80)]:
    ell((505 + dx - r, 168 + dy - r, 505 + dx + r, 168 + dy + r), fill=CLOUD)
rrect((292, 150, 722, 252), 48, fill=CLOUD)
rrect((292, 218, 722, 252), 17, fill=CLOUD_D)
# eyes looking straight down at the laundry
for ex in (448, 556):
    ell((ex - 34, 108, ex + 34, 176), fill=(255, 255, 255))
    ell((ex - 15, 140, ex + 15, 172), fill=INK)
    ell((ex - 6, 146, ex + 4, 156), fill=(255, 255, 255))
# raised smug brows + grin
line([(406, 84), (480, 96)], INK, 11)
line([(596, 74), (526, 92)], INK, 11)
arc((438, 156, 574, 246), 15, 165, (255, 255, 255), 13)

# --- rain: ONLY under the cloud ---
RAIN = (70, 150, 235)
for _ in range(120):
    x = random.uniform(315, 700)
    y = random.uniform(262, 780)
    ln = random.uniform(26, 48)
    line([(x, y), (x - 7, y + ln)], RAIN + (190,), 5)
def fat_drop(x, y, s=1.0):
    poly([(x, y - 26 * s), (x - 14 * s, y + 8 * s), (x + 14 * s, y + 8 * s)],
         fill=(90, 170, 245))
    ell((x - 15 * s, y - 2 * s, x + 15 * s, y + 26 * s), fill=(90, 170, 245))
    ell((x - 8 * s, y + 4 * s, x - 1 * s, y + 14 * s), fill=(200, 232, 255))
for x, y, s in [(352, 300, 1.1), (470, 282, 1.3), (596, 306, 1.1),
                (668, 286, 0.95), (410, 470, 1.0), (640, 500, 1.05),
                (512, 430, 0.9)]:
    fat_drop(x, y, s)

# --- laundry poles and sagging line ---
for px in (222, 788):
    rrect((px - 9, 338, px + 9, 826), 8, fill=(120, 84, 52),
          outline=INK, width=4 * S)
    line([(px - 52, 366), (px + 52, 366)], (120, 84, 52), 13)
line([(222, 352), (505, 392), (788, 352)], INK, 6)

def line_y(x):
    t = (x - 222) / 566
    return 352 + 40 * 4 * t * (1 - t) * 0.5 + 20 * math.sin(math.pi * t)

def pin(x):
    y = line_y(x)
    rrect((x - 7, y - 16, x + 7, y + 20), 5, fill=(255, 190, 60),
          outline=INK, width=3 * S)

def wet_spots(x0, y0, x1, y1, n=5):
    for _ in range(n):
        x = random.uniform(x0 + 14, x1 - 14)
        y = random.uniform(y0 + 16, y1 - 16)
        r = random.uniform(9, 20)
        ell((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=(70, 140, 220, 80))

def shirt(x, col, w=118, h=150):
    y = line_y(x + w / 2)
    poly([(x + 28, y), (x + w - 28, y), (x + w + 16, y + 52),
          (x + w - 8, y + 78), (x + w - 8, y + h), (x + 8, y + h),
          (x + 8, y + 78), (x - 16, y + 52)],
         fill=col, outline=INK, width=6 * S)
    arc((x + w / 2 - 24, y - 14, x + w / 2 + 24, y + 30), 0, 180, INK, 6)
    wet_spots(x + 10, y + 30, x + w - 10, y + h)
    pin(x + 30)
    pin(x + w - 30)

def pants(x, col):
    y = line_y(x + 55)
    poly([(x, y), (x + 110, y), (x + 104, y + 168), (x + 64, y + 168),
          (x + 55, y + 74), (x + 46, y + 168), (x + 6, y + 168)],
         fill=col, outline=INK, width=6 * S)
    line([(x + 4, y + 26), (x + 106, y + 26)], INK, 5)
    wet_spots(x + 8, y + 34, x + 102, y + 160)
    pin(x + 18)
    pin(x + 92)

def towel(x):
    y = line_y(x + 55)
    rrect((x, y, x + 110, y + 158), 10, fill=(255, 255, 255),
          outline=INK, width=6 * S)
    for i, c in enumerate([(255, 90, 90), (255, 180, 60), (90, 200, 140),
                           (80, 150, 240)]):
        d.rectangle(box(x + 6, y + 22 + i * 32, x + 104, y + 40 + i * 32),
                    fill=c)
    wet_spots(x + 8, y + 12, x + 102, y + 150)
    pin(x + 18)
    pin(x + 92)

def socks(x):
    y = 366
    for i, c in enumerate([(255, 110, 160), (90, 200, 230)]):
        sx = x + i * 46
        poly([(sx, y), (sx + 34, y), (sx + 34, y + 62), (sx + 52, y + 84),
              (sx + 52, y + 108), (sx, y + 108)],
             fill=c, outline=INK, width=5 * S)
        pin(sx + 17)

shirt(252, (240, 70, 70))
pants(392, (60, 110, 210))
towel(518)
shirt(644, (255, 205, 60), w=104, h=138)
socks(158)

# drips falling off the hems
for x in (300, 450, 570, 700, 360, 640):
    fat_drop(x, line_y(x) + 196, 0.55)

# --- puddle, only where the rain is ---
ell((300, 846, 730, 936), fill=(110, 185, 245))
ell((340, 862, 690, 922), fill=(150, 210, 250))
for cx, cy, r in [(420, 892, 34), (560, 902, 44), (650, 884, 26)]:
    arc((cx - r, cy - r // 3, cx + r, cy + r // 3), 0, 360, (255, 255, 255), 5)
for _ in range(14):
    x = random.uniform(330, 700)
    y = random.uniform(852, 918)
    line([(x, y), (x - 5, y - 16)], (255, 255, 255), 4)

# --- cat: dry, smug, under its own umbrella ---
line([(150, 612), (212, 856)], INK, 8)
arc((52, 612, 248, 760), 180, 360, INK, 6)
poly([(52, 686), (86, 632), (120, 612), (150, 604), (180, 612),
      (214, 632), (248, 686), (216, 668), (183, 686), (150, 668),
      (117, 686), (84, 668)], fill=(255, 120, 90), outline=INK, width=5 * S)
line([(150, 604), (150, 580)], INK, 7)
# cat body
ell((104, 806, 196, 892), fill=(70, 70, 84), outline=INK, width=5 * S)
ell((112, 736, 188, 818), fill=(70, 70, 84), outline=INK, width=5 * S)
poly([(118, 752), (126, 712), (150, 740)], fill=(70, 70, 84), outline=INK, width=4 * S)
poly([(182, 752), (174, 712), (150, 740)], fill=(70, 70, 84), outline=INK, width=4 * S)
arc((126, 764, 146, 782), 0, 180, (255, 255, 255), 5)
arc((154, 764, 174, 782), 0, 180, (255, 255, 255), 5)
poly([(144, 786), (156, 786), (150, 794)], fill=(255, 140, 170))
arc((136, 790, 164, 806), 15, 165, (255, 255, 255), 4)
arc((188, 838, 248, 900), 300, 120, (70, 70, 84), 16)

# --- owner: right foreground, realizing ---
SKIN = (255, 205, 160)
# legs and shoes
poly([(838, 792), (884, 792), (880, 936), (836, 936)], fill=(70, 80, 120),
     outline=INK, width=6 * S)
poly([(892, 792), (938, 792), (946, 936), (898, 936)], fill=(70, 80, 120),
     outline=INK, width=6 * S)
ell((818, 928, 892, 962), fill=(240, 240, 240), outline=INK, width=5 * S)
ell((892, 928, 966, 962), fill=(240, 240, 240), outline=INK, width=5 * S)
# body, teal shirt already getting wet spots
poly([(820, 618), (956, 618), (966, 806), (810, 806)], fill=(30, 175, 175),
     outline=INK, width=7 * S)
wet_spots(826, 640, 950, 790, n=6)
ell((806, 624, 856, 674), fill=(30, 175, 175), outline=INK, width=5 * S)
ell((926, 624, 976, 674), fill=(30, 175, 175), outline=INK, width=5 * S)
# left arm down holding the empty basket
line([(828, 646), (756, 756)], SKIN, 34)
ell((736, 736, 782, 782), fill=SKIN, outline=INK, width=5 * S)
arc((688, 742, 836, 852), 180, 360, (150, 100, 55), 9)
poly([(688, 800), (836, 800), (812, 908), (712, 908)],
     fill=(205, 160, 95), outline=INK, width=6 * S)
for i in range(4):
    line([(700 + i * 8, 828 + i * 22), (824 - i * 8, 828 + i * 22)],
         (160, 115, 60), 6)
for i in range(5):
    line([(716 + i * 24, 802), (726 + i * 20, 906)], (160, 115, 60), 6)
# right arm up, palm out, feeling the first drop
line([(948, 646), (986, 544)], SKIN, 34)
ell((960, 500, 1012, 558), fill=SKIN, outline=INK, width=5 * S)
fat_drop(986, 464, 0.9)
# head, tilted up at the cloud
ell((806, 452, 970, 622), fill=SKIN, outline=INK, width=7 * S)
# hair
arc((806, 452, 970, 560), 180, 360, (60, 40, 30), 30)
poly([(812, 500), (850, 452), (888, 492), (924, 452), (964, 500),
      (940, 486), (906, 508), (870, 484), (836, 508)],
     fill=(60, 40, 30))
# one wet splat on the forehead
ell((852, 492, 892, 518), fill=(90, 170, 245, 200))
# eyes rolled up toward the cloud
for ex in (856, 922):
    ell((ex - 24, 520, ex + 24, 566), fill=(255, 255, 255),
        outline=INK, width=4 * S)
    ell((ex - 16, 520, ex + 8, 546), fill=INK)
# brows: the realization
line([(828, 508), (880, 494)], INK, 9)
line([(948, 508), (896, 494)], INK, 9)
# open O mouth
ell((866, 572, 910, 616), fill=(120, 40, 40), outline=INK, width=5 * S)
ell((878, 592, 898, 610), fill=(240, 120, 130))
# sweat / rain bead flying off
fat_drop(792, 486, 0.6)
fat_drop(982, 452, 0.55)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("/home/hatch/workspace/makefun/laundry-rain/entry.png", optimize=True)
print("saved")
