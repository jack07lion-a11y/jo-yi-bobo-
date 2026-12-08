"""Joyi bobo — app icon / cover, pixel art on a 128x128 grid, shown at 4x (512)."""
import math, random, sys
from PIL import Image, ImageDraw
random.seed(7)
N = 128
OUT = (26, 20, 40)

def hexc(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

img = Image.new('RGBA', (N, N), (0, 0, 0, 255))
px = img.load()
d = ImageDraw.Draw(img)

# ---------- sky: banded + dithered dawn ----------
bands = [hexc(c) for c in ('#1b2460', '#2a2f7a', '#4a3a8c', '#7a4a95', '#b0589a', '#d9709a', '#f08e8c', '#f9ae82', '#fdcd8c', '#ffe5a8')]
bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
for y in range(N):
    t = y / 74.0
    t = min(t, 0.999) * (len(bands) - 1)
    i = int(t); f = t - i
    for x in range(N):
        thr = (bayer[y % 4][x % 4] + .5) / 16
        px[x, y] = bands[i + 1] if f > thr else bands[i]
# stars
for _ in range(38):
    x, y = random.randrange(N), random.randrange(0, 30)
    if (x - 64) ** 2 + (y - 52) ** 2 > 400:
        px[x, y] = (255, 244, 214, 255)
for x, y in ((14, 9), (104, 14), (30, 22), (92, 6), (116, 28)):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        px[x + dx, y + dy] = (255, 250, 230, 255)

# ---------- sun glow behind the notch ----------
cx, cy = 64, 56
for y in range(N):
    for x in range(N):
        r = math.hypot(x - cx, (y - cy) * 1.15)
        if r < 11: px[x, y] = hexc('#fff3c4')
        elif r < 13: px[x, y] = hexc('#ffe08a')
        elif r < 19 and (x + y) % 2 == 0: px[x, y] = hexc('#ffd493')
        elif r < 26 and (x % 2 == 0 and y % 2 == 0): px[x, y] = hexc('#fdc98c')

# ---------- mountains ----------
def ridge(pts, col, hi=None, snow=None):
    d.polygon(pts, fill=col)
def mount_layer(profile, col, edge=None, base=N):
    xs = range(N)
    for x in xs:
        top = profile(x)
        for y in range(int(top), base):
            px[x, y] = col
        if edge:
            px[x, int(top)] = edge

def far(x):  # tall peaks with a notch at x=64
    pts = [(0, 70), (10, 58), (22, 44), (30, 52), (40, 38), (52, 50), (58, 56), (64, 60),
           (70, 56), (76, 50), (88, 36), (98, 50), (108, 42), (118, 54), (128, 62)]
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if a <= x <= b:
            return ya + (yb - ya) * (x - a) / (b - a)
    return 62
mount_layer(far, hexc('#6b5aa8'), edge=hexc('#ffd9a0'))
# snow/lit caps + shadowed side
for x in range(N):
    top = int(far(x))
    for k in range(0, 14):
        y = top + k
        slope = far(x + 1) - far(x - 1)
        if slope > 0.3 and k < 9 - (x % 3):          # right-facing slope in shadow
            px[x, y] = hexc('#51447f')
        elif slope < -0.3 and k < 7 + (x % 2):        # lit by the rising sun
            px[x, y] = hexc('#a48bc9') if k > 2 else hexc('#ffe6c2')
        if far(x) < 46 and k < 5 and abs(slope) <= 0.3 + 0.0:
            px[x, y] = hexc('#ffe9c8')
def mid(x):
    pts = [(0, 80), (14, 70), (28, 78), (44, 66), (56, 74), (64, 78), (72, 74), (86, 64), (102, 76), (116, 68), (128, 78)]
    for (a, ya), (b, yb) in zip(pts, pts[1:]):
        if a <= x <= b:
            return ya + (yb - ya) * (x - a) / (b - a)
    return 78
mount_layer(mid, hexc('#3d4a8a'), edge=hexc('#8a8fc9'))
for x in range(N):
    top = int(mid(x))
    for k in range(1, 10):
        if (mid(x + 1) - mid(x - 1)) > 0.4 and k < 6:
            px[x, top + k] = hexc('#2f3b78')
# misty band
for y in range(78, 88):
    for x in range(N):
        if (x + y) % 2 == 0 and y < 84:
            c = px[x, y]
            px[x, y] = tuple(int(c[i] * .6 + hexc('#f7b9a0')[i] * .4) for i in range(3)) + (255,)

# pine silhouettes on the mid ridge
def pine(x, y, h, col, hi=None):
    for i in range(h):
        w = 1 + i * 3 // max(h, 1) if i < h - 1 else 0
        w = (i + 1) // 2
        for dx in range(-w, w + 1):
            px[x + dx, y - h + i] = col
    px[x, y] = col; px[x, y + 1] = col
for x, y, h in ((8, 74, 10), (14, 76, 8), (20, 75, 9), (104, 76, 9), (111, 74, 10), (118, 76, 8), (92, 70, 8), (36, 72, 8), (48, 74, 7)):
    pine(x, y, h, hexc('#22345f'))

# ---------- valley floor + stream ----------
def band(y0, col):
    for y in range(y0, N):
        for x in range(N):
            px[x, y] = col
band(86, hexc('#2c6a5c'))
for y in range(86, N):
    for x in range(N):
        if (x * 3 + y * 5) % 11 == 0: px[x, y] = hexc('#3a8068')
        if y < 90 and (x + y) % 2 == 0: px[x, y] = hexc('#5aa070')

# stream centreline (meanders from the notch down to the viewer)
def sx(y):
    t = (y - 60) / 68.0
    return 64 + math.sin(t * 5.6) * (3 + 14 * t) + 14 * t * t
def sw(y):
    t = (y - 60) / 68.0
    return 1.2 + 15 * t ** 1.5
WATER = [hexc('#2a8fc4'), hexc('#43b7de'), hexc('#7fdcec'), hexc('#d5f7fb')]
for y in range(60, N):
    c, w = sx(y), sw(y)
    for x in range(int(c - w - 2), int(c + w + 3)):
        if not (0 <= x < N): continue
        dist = abs(x - c)
        if dist <= w:
            col = WATER[1]
            if dist > w - 1.6: col = WATER[0]
            elif (y // 2 + x) % 5 == 0 and dist < w - 2: col = WATER[2]
            px[x, y] = col
        elif dist <= w + 1.2 and y > 86:
            px[x, y] = hexc('#1f4a48') if x < c else hexc('#58a878')
# glow at the source
for y in range(52, 66):
    for x in range(54, 75):
        r = math.hypot(x - 64, (y - 60) * 1.4)
        if r < 5: px[x, y] = hexc('#e8fdff')
        elif r < 8 and (x + y) % 2 == 0: px[x, y] = hexc('#9ae8f4')
# sparkles on the stream
for (x, y) in ((70, 80), (76, 92), (80, 104), (84, 112), (62, 98), (92, 120), (58, 118)):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= x+dx < N and 0 <= y+dy < N and px[x+dx, y+dy][2] > 150:
            px[x + dx, y + dy] = (255, 255, 255, 255)

# ---------- foreground banks ----------
def bank(profile, g0, g1, g2):
    for x in range(N):
        top = int(profile(x))
        for y in range(top, N):
            k = y - top
            px[x, y] = g2 if k < 2 else (g1 if k < 6 else g0)
            if k >= 6 and (x * 7 + y * 3) % 13 == 0: px[x, y] = g1
left = lambda x: 98 - max(0, 40 - x) * 0.0 + (x / 52.0) ** 2 * 18 if x < 52 else 999
def lprof(x): return 100 + (max(0, x - 18) / 34.0) ** 2 * 24 if x < 60 else 999
def rprof(x): return 104 + (max(0, 112 - x) / 30.0) ** 2 * 26 if x > 82 else 999
# carve out water in front of banks: draw banks only where outside the stream
def bank_masked(profile, g0, g1, g2):
    for x in range(N):
        top = profile(x)
        if top >= N: continue
        top = int(top)
        for y in range(top, N):
            if abs(x - sx(y)) <= sw(y) + 0.5: continue
            k = y - top
            px[x, y] = g2 if k < 2 else (g1 if k < 7 else g0)
            if k >= 7 and (x * 7 + y * 3) % 13 == 0: px[x, y] = g1
bank_masked(lprof, hexc('#1f5a4a'), hexc('#2f7d55'), hexc('#7cc060'))
bank_masked(rprof, hexc('#1f5a4a'), hexc('#2f7d55'), hexc('#7cc060'))
# grass blades along banks
for x in range(0, 60, 2):
    y = int(lprof(x))
    if abs(x - sx(y)) > sw(y) + 2:
        px[x, y - 1] = hexc('#96d86a')
        if x % 4 == 0: px[x, y - 2] = hexc('#7cc060')
for x in range(86, 128, 2):
    y = int(rprof(x))
    if abs(x - sx(y)) > sw(y) + 2:
        px[x, y - 1] = hexc('#96d86a')
        if x % 4 == 0: px[x, y - 2] = hexc('#7cc060')
# flowers
for x, y, c in ((6, 118, '#ffffff'), (12, 122, '#ffd24a'), (30, 120, '#ff8aa8'), (44, 126, '#ffffff'), (4, 108, '#b69cff'),
                (112, 118, '#ffffff'), (120, 124, '#ffd24a'), (100, 124, '#ff8aa8'), (124, 112, '#b69cff'), (90, 126, '#ffffff')):
    px[x, y] = hexc(c); px[x, y - 1] = hexc('#2f7d55')

# ---------- sprites (own layer + dark outline) ----------
def sprite():
    s = Image.new('RGBA', (N, N), (0, 0, 0, 0)); return s, ImageDraw.Draw(s)
def rect(dd, x0, y0, x1, y1, c): dd.rectangle([x0, y0, x1, y1], fill=c)
def finish(s, rim=hexc('#ffd9a0')):
    sp = s.load(); out = Image.new('RGBA', (N, N), (0, 0, 0, 0)); op = out.load()
    for y in range(N):
        for x in range(N):
            if sp[x, y][3]:
                op[x, y] = sp[x, y]
            else:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < N and 0 <= yy < N and sp[xx, yy][3]:
                        op[x, y] = OUT + (255,); break
    return out

# ---- Yovar (back view, pointing to the spring) ----
JK, JKd, JKl = hexc('#2f9a5c'), hexc('#1f6e45'), hexc('#59c27a')
JE, JEd = hexc('#3a5aa0'), hexc('#27407a')
BR, BRd, BRl = hexc('#a8672f'), hexc('#7a4620'), hexc('#d08c4a')
SK, SKd = hexc('#e0a070'), hexc('#b87a52')
HR, HRl = hexc('#2a1d2e'), hexc('#4a3550')
RED = hexc('#e0453f')
BOOT, BOOTd = hexc('#6a3d22'), hexc('#46281a')

def hero(fx, fy):
    s, dd = sprite()
    # boots
    rect(dd, fx - 6, fy - 3, fx - 1, fy, BOOT); rect(dd, fx + 1, fy - 3, fx + 6, fy, BOOT)
    rect(dd, fx - 6, fy, fx - 1, fy, BOOTd); rect(dd, fx + 1, fy, fx + 6, fy, BOOTd)
    # legs
    rect(dd, fx - 5, fy - 17, fx - 1, fy - 4, JE); rect(dd, fx + 1, fy - 17, fx + 5, fy - 4, JE)
    rect(dd, fx - 1, fy - 17, fx - 1, fy - 4, JEd); rect(dd, fx + 5, fy - 17, fx + 5, fy - 4, JEd)
    rect(dd, fx - 5, fy - 10, fx - 4, fy - 9, JEd)  # patch
    # jacket
    rect(dd, fx - 7, fy - 32, fx + 7, fy - 15, JK)
    rect(dd, fx - 7, fy - 17, fx + 7, fy - 15, JKd)
    # left arm (viewer's left) hanging, hand holding strap
    rect(dd, fx - 10, fy - 31, fx - 8, fy - 20, JK); rect(dd, fx - 10, fy - 19, fx - 8, fy - 17, SK)
    rect(dd, fx - 10, fy - 25, fx - 10, fy - 20, JKd)
    # backpack
    rect(dd, fx - 6, fy - 30, fx + 6, fy - 14, BR)
    rect(dd, fx - 6, fy - 30, fx + 6, fy - 27, BRl)      # flap
    rect(dd, fx - 6, fy - 26, fx + 6, fy - 26, BRd)
    rect(dd, fx - 1, fy - 29, fx + 1, fy - 25, hexc('#e8c25a'))  # buckle
    rect(dd, fx, fy - 28, fx, fy - 26, BRd)
    rect(dd, fx - 6, fy - 22, fx - 5, fy - 16, BRd); rect(dd, fx + 5, fy - 22, fx + 6, fy - 16, BRd)  # pockets
    rect(dd, fx - 3, fy - 21, fx + 3, fy - 15, BRl)
    rect(dd, fx - 3, fy - 15, fx + 3, fy - 15, BRd)
    rect(dd, fx - 1, fy - 22, fx + 1, fy - 22, BRd)
    # bedroll on top
    rect(dd, fx - 8, fy - 34, fx + 8, fy - 31, hexc('#d8574a'))
    rect(dd, fx - 8, fy - 32, fx + 8, fy - 32, hexc('#f08a70'))
    rect(dd, fx - 8, fy - 34, fx - 8, fy - 31, hexc('#a63a3a')); rect(dd, fx + 8, fy - 34, fx + 8, fy - 31, hexc('#a63a3a'))
    # tin cup
    rect(dd, fx + 7, fy - 22, fx + 9, fy - 19, hexc('#b9c2cc')); rect(dd, fx + 7, fy - 22, fx + 9, fy - 22, hexc('#e9eef3'))
    # right arm raised, pointing at the spring (up-right)
    for i in range(0, 12):
        x, y = fx + 7 + i, fy - 30 - i * 7 // 10
        rect(dd, x, y, x + 2, y + 2, JK)
        dd.point((x, y + 2), fill=JKd)
    hx, hy = fx + 19, fy - 38
    rect(dd, hx, hy - 1, hx + 3, hy + 2, SK); rect(dd, hx + 3, hy - 2, hx + 4, hy - 1, SK)  # hand + finger
    # neck + head
    rect(dd, fx - 2, fy - 37, fx + 2, fy - 33, SKd)
    rect(dd, fx - 5, fy - 47, fx + 5, fy - 37, HR)
    rect(dd, fx - 4, fy - 48, fx + 4, fy - 48, HR)
    rect(dd, fx - 6, fy - 44, fx - 6, fy - 40, SK); rect(dd, fx + 6, fy - 44, fx + 6, fy - 40, SK)  # ears
    rect(dd, fx - 5, fy - 43, fx + 5, fy - 42, RED)   # headband
    rect(dd, fx + 3, fy - 42, fx + 6, fy - 40, RED)   # tail of headband
    dd.point((fx + 7, fy - 39), fill=RED)
    for ox, oy in ((-3, -47), (-1, -46), (2, -47), (0, -39), (-3, -38), (3, -38)):
        dd.point((fx + ox, fy + oy), fill=HRl)
    return finish(s)

# ---- cat (ginger, sitting, back-three-quarter, looking up at the spring) ----
CO, COd, COl = hexc('#e8873a'), hexc('#b8601f'), hexc('#ffb060')
WH = hexc('#fff2e0'); TEAL = hexc('#2aa7a0'); EYE = hexc('#7fe05a')
def cat(fx, fy):
    s, dd = sprite()
    # tail curling up behind, white tip
    for (x, y) in ((8, -1), (9, -2), (10, -4), (10, -6), (10, -8), (9, -10), (8, -11)):
        rect(dd, fx + x, fy + y, fx + x + 1, fy + y + 1, CO)
    rect(dd, fx + 7, fy - 13, fx + 9, fy - 11, WH)
    rect(dd, fx + 10, fy - 4, fx + 11, fy - 4, COd); rect(dd, fx + 10, fy - 8, fx + 11, fy - 7, COd)
    # body (teardrop)
    for y in range(-13, 1):
        t = (y + 13) / 13.0
        w = int(3 + 5 * t ** 0.7)
        rect(dd, fx - w, fy + y, fx + w, fy + y, CO)
        if y > -9:
            for dx in (-w + 2, 0, w - 2):
                if (y % 3) == 0: dd.point((fx + dx, fy + y), fill=COd)
    rect(dd, fx - 8, fy - 1, fx + 8, fy, COd)     # bottom shade
    rect(dd, fx - 7, fy - 1, fx - 4, fy, WH); rect(dd, fx + 4, fy - 1, fx + 7, fy, WH)  # paws
    # head
    rect(dd, fx - 5, fy - 21, fx + 5, fy - 13, CO)
    rect(dd, fx - 6, fy - 19, fx + 6, fy - 15, CO)
    rect(dd, fx - 5, fy - 24, fx - 3, fy - 21, CO); rect(dd, fx + 3, fy - 24, fx + 5, fy - 21, CO)   # ears
    dd.point((fx - 5, fy - 25), fill=COd); dd.point((fx + 5, fy - 25), fill=COd)                         # tufts
    dd.point((fx - 5, fy - 26), fill=COd); dd.point((fx + 5, fy - 26), fill=COd)
    rect(dd, fx - 4, fy - 23, fx - 4, fy - 22, hexc('#f7a8a0')); rect(dd, fx + 4, fy - 23, fx + 4, fy - 22, hexc('#f7a8a0'))
    for x in (-2, 0, 2): dd.point((fx + x, fy - 21), fill=COd)  # forehead stripes
    rect(dd, fx - 5, fy - 13, fx + 5, fy - 12, TEAL)           # collar
    dd.point((fx, fy - 11), fill=hexc('#ffd24a'))
    return finish(s)

# ---------- composite ----------
# drop shadows (dark patch under feet)
sh = Image.new('RGBA', (N, N), (0, 0, 0, 0)); sd = sh.load()
for (cx0, cy0, rw) in ((30, 112, 10), (54, 115, 9)):
    for x in range(cx0 - rw, cx0 + rw + 1):
        for y in (cy0, cy0 + 1):
            if (x + y) % 2 == 0 and 0 <= x < N: sd[x, y] = (10, 40, 30, 150)
# shadows go under sprites: re-composite order
img.alpha_composite(sh)
def paste(layer): img.alpha_composite(layer)
paste(cat(54, 114))
paste(hero(30, 111))
px = img.load()

for x, y in ((18, 92), (44, 88), (100, 96), (116, 100), (84, 90)):
    px[x, y] = (255, 240, 150, 255); px[x+1, y] = (255, 200, 90, 255)
# vignette (soft, dithered corners)
for y in range(N):
    for x in range(N):
        r = math.hypot(x - 63.5, y - 63.5) / 90.0
        if r > .78 and (bayer[y % 4][x % 4] / 16.0) < (r - .78) * 3.2:
            c = px[x, y]
            px[x, y] = tuple(int(c[i] * .55) for i in range(3)) + (255,)

big = img.resize((512, 512), Image.NEAREST).convert('RGB')
out = sys.argv[1] if len(sys.argv) > 1 else 'icon-512.png'
big.save(out)
img.convert('RGB').save(out.replace('.png', '-128.png'))
print('ok', out)
