"""Look v3 (paper collage): Why Does Bread Dough Rise

python3 engine/episodes/ep_120_why_does_bread_dough_rise.py <out_dir> stills|video

Facts checked 2026-12-25:
- Yeast eats sugars (made from flour starch), releases CO2 and ethanol; gluten web traps the gas so bubbles inflate; in the oven the gas expands and water turns to steam (oven spring); crust sets; late in the bake bubbles break open (foam -> sponge).
  https://askdruniverse.wsu.edu/2026/04/30/bread-expand-oven/  https://www.campdenbri.co.uk/blogs/bread-dough-rise-causes.php
- Not claimed: temperatures, bubble counts.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Does_Bread_Dough_Rise'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'Mix flour, water and a pinch of yeast, and a flat lump of dough slowly doubles in size. How?',
    'Yeast is a living fungus, made of single cells.',
    'Mixed into dough, it finds plenty of food.',
    'It eats sugars that come from the starch in the flour.',
    'And as it eats, it gives off carbon dioxide gas, and a little alcohol.',
    'That gas forms tiny bubbles all through the dough.',
    'But gas on its own would just escape.',
    'Kneading builds gluten, a stretchy web of proteins.',
    'The web traps the gas, so every bubble inflates like a tiny balloon.',
    'Together, countless bubbles swell the whole dough.',
    "Here's the wild part: the oven makes it rise even more.",
    'Heat makes the gas in the bubbles expand, and water in the dough turns to steam.',
    'Then the crust dries and sets, and the loaf holds its shape.',
    'Late in the bake, bubbles break open, and the foam turns into a sponge.',
    'Those open holes are what you see inside a slice.',
    'So bread is a stretchy web full of trapped yeast breath. Follow for more science, explained simply.',
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(3, 0.3)

speech = np.zeros(int(SR * T))
for (a, _), v in zip(L, voice):
    speech[int(a * SR):int(a * SR) + len(v)] += v


def talk(t):
    t = math.floor(t * 12) / 12  # replaced paper mouths: 12 a second
    a = int((t + 0.04) * SR); seg = speech[max(0, a - 900):a + 900]
    return clamp(float(np.sqrt(np.mean(seg ** 2))) * 7.5) if len(seg) else 0.0

# ---------------- performance ----------------
F, UP, SIDE = (0, 0), (0.6, -0.9), (0.9, -0.4)
ACT = Acting([
(0.0, 'hold', 'neutral', F), (S[0] + 0.1, 'hold', 'wow', F), (at(0, 0.55), 'think', 'think', UP),
(S[1], 'point', 'think', UP), (at(1, 0.6), 'pointup', 'neutral', F),
(S[2], 'open', 'neutral', F), (at(2, 0.6), 'point', 'neutral', F),
(S[3], 'pointup', 'smile', UP), (at(3, 0.6), 'open', 'neutral', F),
(S[4], 'point', 'neutral', F), (at(4, 0.6), 'pointup', 'neutral', F),
(S[5], 'think', 'think', UP), (at(5, 0.6), 'point', 'neutral', F),
(S[6], 'pointup', 'neutral', F), (at(6, 0.6), 'open', 'neutral', F),
(S[7], 'point', 'neutral', UP), (at(7, 0.6), 'pointup', 'neutral', F),
(S[8], 'open', 'think', F), (at(8, 0.6), 'point', 'neutral', F),
(S[9], 'pointup', 'smile', UP), (at(9, 0.6), 'open', 'neutral', F),
(S[10], 'wow', 'wow', F), (at(10, 0.6), 'pointup', 'neutral', F),
(S[11], 'point', 'neutral', UP), (at(11, 0.6), 'point', 'neutral', F),
(S[12], 'wow', 'wow', F), (at(12, 0.6), 'open', 'neutral', F),
(S[13], 'think', 'think', UP), (at(13, 0.6), 'pointup', 'neutral', F),
(S[14], 'pointup', 'neutral', F), (at(14, 0.6), 'rest', 'neutral', F),
(S[15], 'rest', 'smile', UP), (at(15, 0.6), 'rest', 'neutral', F),
])

# layouts: presenter (x, y, scale) around (540, 1920), card (centre y, scale), caption y
LAYOUT = {'split': ((540, 1865, 1.0), (615, 1.0), 1085), 'host': ((540, 1965, 1.3), (452, 0.8), 852),
          'card': ((540, 2760, 1.0), (850, 1.2), 1440),
          'hook': ((540, 1995, 0.9), (800, 1.12), 1300)}
CUTS = [(0.0, 'hook'), (at(0, 0.55), 'split'), (S[14] - 0.1, 'host'), (S[15] - 0.1, 'split')]

def layout(t):
    i = max(k for k, v in enumerate(CUTS) if v[0] <= t)
    cur, prev = LAYOUT[CUTS[i][1]], LAYOUT[CUTS[max(0, i - 1)][1]]
    u = ease_in_out(clamp((t - CUTS[i][0]) / 0.42)) if i else 1.0
    mix_ = lambda a, b: tuple(lerp(x, y, u) for x, y in zip(a, b))
    return mix_(prev[0], cur[0]), mix_(prev[1], cur[1]), lerp(prev[2], cur[2], u)

# ---------------- cards (card space: x 130..950, y 250..980) ----------------
def frame_card(c, col_, seed, inner):
    torn(c, 130, 250, 950, 980, col_, seed)
    c.save(); c.clipRect(skia.Rect(146, 266, 934, 964)); inner(); c.restore()


def label(c, s, x, y, tx, ty, age, seed, size=46, rot=-2):
    k = ease_back(clamp(age / 0.3), 2)
    if k <= 0: return
    c.drawLine(x, y - 16, lerp(x, tx, clamp(age / 0.25)), lerp(y - 16, ty, clamp(age / 0.25)), P(color=col(INK, 220), stroke=6))
    c.drawCircle(lerp(x, tx, clamp(age / 0.25)), lerp(y - 16, ty, clamp(age / 0.25)), 9, P(color=col(INK)))
    strip(c, s, x, y, size, k, rot, seed=seed)


def arrow(c, x, y, ang, s, colr, seed):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    sheet(c, jag([(-70, -20), (10, -20), (10, -50), (76, 0), (10, 50), (10, 20), (-70, 20)], 1.5, 24, seed), colr, 8)
    c.restore()


def burst(c, x, y, s_, size, k, colr=TERRA, seed=160, rot=-9):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot)
    f = skia.Font(bold, size); w = f.measureText(s_) / 2
    pts = [(math.cos(i * math.pi / 10) * (w + 70 if i % 2 == 0 else w + 22), math.sin(i * math.pi / 10) * (size * 1.35 if i % 2 == 0 else size * 0.9)) for i in range(20)]
    sheet(c, jag(pts, 2, 30, seed), colr, 14)
    text(c, s_, 0, size * 0.34, size, CREAM); c.restore()


def line_(c, pts, w, colr):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    q_ = P(color=col(colr), stroke=w); q_.setStrokeCap(skia.Paint.kRound_Cap); q_.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(p, q_)

def arrow(c, x, y, ang, s, colr, seed):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    sheet(c, jag([(-70, -20), (10, -20), (10, -50), (76, 0), (10, 50), (10, 20), (-70, 20)], 1.5, 24, seed), colr, 8)
    c.restore()


def cross(c, x, y, r, age):
    k = ease_back(clamp(age / 0.3), 2.2)
    if k <= 0: return
    for sg in (-1, 1):
        line_(c, [(x - r * k, y - sg * r * k), (x + r * k, y + sg * r * k)], 30, TERRA)


def st_(c, s, x, y, age, seed, size=56, rot=-2, fg=INK, bg=None):
    k = ease_back(clamp(age / 0.3), 2.0)
    if bg: strip(c, s, x, y, size, k, rot, bg=bg, fg=fg, seed=seed)
    else: strip(c, s, x, y, size, k, rot, fg=fg, seed=seed)


STAR = '#f4d86b'


def mixhex(a, b, u):
    u = clamp(u); pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(int(lerp(x, y, u)) for x, y in zip(pa, pb))


def star(c, x, y, r, colr=STAR, seed=1, rot=0.0, lift=6):
    pts = []
    for i in range(10):
        a = math.radians(rot - 90 + i * 36); rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    sheet(c, jag(pts, 1.0, 22, seed), colr, lift)



def card_bg(c, colr):
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(colr)))


def dot_(c, x, y, r, colr):
    c.drawCircle(x, y, r, P(color=col(colr)))


def fish(c, x, y, s=1.0, colr='#e08a4a', seed=3000, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    sheet(c, oval(0, 0, 90, 46, 1.2, seed, 30), colr, 6)
    sheet(c, jag([(80, 0), (145, -48), (145, 48)], 1, 16, seed + 1), colr, 5)
    dot_(c, -52, -8, 8, INK)
    c.restore()


def shark(c, x, y, s=1.0, flip=1, seed=3100, dots_=False):
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    sheet(c, jag([(-210, 0), (-120, -45), (40, -62), (150, -30), (215, 8), (150, 52), (20, 62), (-120, 40)], 1.2, 20, seed), '#7d8fa0', 8)
    sheet(c, jag([(-20, -60), (30, -150), (70, -52)], 1, 14, seed + 1), '#6b7d8e', 6)
    sheet(c, jag([(150, 0), (230, -70), (225, 70)], 1, 14, seed + 2), '#6b7d8e', 6)
    dot_(c, -150, -12, 9, INK)
    if dots_:
        for i in range(7): dot_(c, -205 + i * 9, 8 + (i % 3) * 10, 3.5, INK)
    c.restore()


def sun_(c, x, y, r, seed=3200):
    for i in range(12):
        a = i / 12 * 6.283
        line_(c, [(x + math.cos(a) * (r + 14), y + math.sin(a) * (r + 14)), (x + math.cos(a) * (r + 56), y + math.sin(a) * (r + 56))], 12, '#e9a23a')
    sheet(c, oval(x, y, r, r, 1.2, seed, 36), '#f4d86b', 8)


def person_(c, x, y, s=1.0, colr='#2f6f6a', seed=3300):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, -150, 46, 48, 1.2, seed, 30), '#c98d63', 6)
    sheet(c, jag([(-62, 120), (-48, -90), (48, -90), (62, 120)], 1.5, 22, seed + 1), colr, 7)
    sheet(c, rect(-52, 120, -8, 250, 2, seed + 2), '#3d4a63', 5); sheet(c, rect(8, 120, 52, 250, 2, seed + 3), '#3d4a63', 5)
    c.restore()


def bolt(c, x, y, s=1.0, colr='#f4d86b', seed=3400):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, jag([(10, -110), (-50, 10), (-6, 10), (-30, 110), (56, -20), (6, -20), (40, -110)], 1, 12, seed), colr, 7)
    c.restore()


def rings(c, x, y, t, n=4, r0=40, dr=46, colr='#f4d86b', w=7):
    for i in range(n):
        r = r0 + dr * ((i + (t * 0.8) % 1.0))
        c.drawCircle(x, y, r, P(color=col(colr, int(220 * (1 - i / (n + 0.5)))), stroke=w))


def heart(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, jag([(0, 60), (-70, -10), (-60, -60), (-20, -66), (0, -34), (20, -66), (60, -60), (70, -10)], 1.5, 18, 2020), '#d9573a', 8)
    c.restore()


def build_cards(F, first_at=0.0):
    return [(first_at if i == 0 else S[i] - 0.1, f) for i, f in enumerate(F)]

MINUS = '#3d5a80'


def minus(c, x, y, r=16):
    dot_(c, x, y, r, MINUS); line_(c, [(x - r * 0.5, y), (x + r * 0.5, y)], 5, CREAM)


def knob(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, rect(-18, 0, 18, 200, 2, 3610), '#9aa4ab', 6)
    sheet(c, oval(0, -20, 70, 70, 1.2, 3611, 36), '#c9ced6', 9)
    dot_(c, -22, -40, 14, '#eef0f3')
    c.restore()


def hand(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, rect(-260, -40, -40, 40, 3, 3620), '#c98d63', 8)
    sheet(c, oval(-20, 0, 40, 28, 1, 3621, 24), '#e2a77f', 6)
    sheet(c, oval(-6, -6, 46, 20, 1, 3622, 24), '#e2a77f', 6)
    c.restore()


def prop(c):  # a little spark in the presenter's hand; (0, 0) = grip, up is negative
    bolt(c, 0, -90, 0.6, '#f4d86b', 3630)


def carpet(c, y, colr='#b9503c'):
    sheet(c, rect(150, y, 930, 960, 3, 3640), colr, 8)
    for i in range(0, 780, 40): line_(c, [(170 + i, y + 24), (170 + i, y + 70)], 8, '#8c3b2b')


SP = '#1f2340'

def wavy(c, x0, x1, y, amp, n, colr, w, ph=0.0):
    pts = [(x0 + (x1 - x0) * i / n, y + amp * math.sin(i * 1.3 + ph)) for i in range(n + 1)]
    line_(c, pts, w, colr)

def space(c, seed=1):
    card_bg(c, SP)
    r = random.Random(seed)
    for i in range(18): dot_(c, r.randint(170, 910), r.randint(290, 940), r.choice((3, 4, 5)), '#f4ecd9')

def sky(c, colr='#cfe6f5'):
    card_bg(c, colr)

def checkmark(c, x, y, s, age):
    k = ease_back(clamp(age / 0.3), 2.2)
    if k <= 0: return
    line_(c, [(x - 40 * s * k, y), (x - 10 * s * k, y + 36 * s * k), (x + 50 * s * k, y - 44 * s * k)], 22, '#2f6f6a')



def kernel_(c, x, y, s=1.0, colr='#e9b94a', shake=0.0, t=0.0):
    c.save(); c.translate(x + shake * math.sin(t * 60), y); c.scale(s, s)
    sheet(c, jag([(-60, -40), (-42, -82), (42, -82), (60, -40), (52, 40), (0, 92), (-52, 40)], 1.5, 22, 5000), colr, 7)
    dot_(c, -20, -40, 12, '#f6dc8a')
    c.restore()

def puff_(c, x, y, s=1.0, colr='#fbf3dc'):
    for i, (dx, dy, r) in enumerate([(-50, 10, 50), (0, -30, 60), (50, 10, 50), (0, 30, 48)]):
        sheet(c, oval(x + dx * s, y + dy * s, r * s, r * s * 0.9, 1.4, 5010 + i, 28), colr, 6)
    for dx, dy in ((-20, 10), (24, 30), (10, -24)): dot_(c, x + dx * s, y + dy * s, 7 * s, '#e9d29a')

def cloud_(c, x, y, s=1.0, colr='#e8f1f5'):
    for i, (dx, dy, r) in enumerate([(-40, 10, 36), (0, -14, 46), (42, 8, 34)]):
        sheet(c, oval(x + dx * s, y + dy * s, r * s, r * s * 0.85, 1.2, 5030 + i, 24), colr, 4)

def flame_(c, x, y, t, s=1.0):
    k = 1 + 0.12 * math.sin(t * 14)
    c.save(); c.translate(x, y); c.scale(s, s * k)
    sheet(c, jag([(-60, 0), (-30, -70), (0, -30), (20, -110), (60, 0)], 1.2, 16, 5040), '#e9902a', 5)
    sheet(c, jag([(-28, 0), (0, -50), (30, 0)], 1, 12, 5041), '#f4d86b', 0)
    c.restore()

def pan_(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, rect(-260, 0, 260, 60, 3, 5050), '#3b3f4a', 8)
    sheet(c, rect(250, 10, 420, 40, 2, 5051), '#2b2e36', 5)
    c.restore()

def drops_(c, x, y, n, colr='#4a86b8', spread=40, t=0.0):
    for i in range(n):
        dot_(c, x + ((i * 37) % (2 * spread)) - spread, y + ((i * 23) % 60) - 30 + 4 * math.sin(t * 3 + i), 11, colr)

def crack_(c, x, y, k=1.0):
    line_(c, [(x, y - 70 * k), (x + 14, y - 30 * k), (x - 10, y + 6 * k), (x + 10, y + 50 * k)], 8, INK)

def onion_(c, x, y, s=1.0, cut=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, jag([(0, -150), (30, -110), (-30, -110)], 1, 10, 5100), '#c9a876', 4)
    sheet(c, oval(0, 0, 118, 110, 1.5, 5101, 32), '#d9a45a', 8)
    sheet(c, oval(0, 4, 84, 90, 1.3, 5102, 28), '#e7bd7c', 0)
    if cut > 0:
        sheet(c, oval(0, 4, 86, 92, 1.3, 5103, 28), '#f4ead2', 0)
        for r in (30, 56, 80): line_(c, [(r * math.cos(a / 8 * 3.14 - 3.14), r * 0.92 * math.sin(a / 8 * 3.14 - 3.14) + 4) for a in range(9)], 5, '#cdbb92')
    c.restore()

def knife_(c, x, y, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    sheet(c, jag([(-20, 0), (200, 0), (200, 40), (-20, 80)], 1, 16, 5110), '#c9ced6', 6)
    sheet(c, rect(200, 6, 330, 50, 3, 5111), '#5a3f2d', 5)
    c.restore()

def eye_(c, x, y, s=1.0, wet=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 150, 84, 1.3, 5120, 32), '#fbf8f1', 8)
    sheet(c, oval(0, 0, 54, 54, 1.2, 5121, 24), '#3d5a80', 0); dot_(c, 0, 0, 24, INK)
    for i in range(int(4 * wet)):
        k = (t * 0.9 + i * 0.25) % 1.0
        dot_(c, -60 + i * 40, 60 + 150 * k, 14, '#4a86b8')
    c.restore()

def gas_(c, x0, y0, x1, y1, t, n=5, colr='#bfd98a'):
    for i in range(n):
        u = (t * 0.5 + i / n) % 1.0
        r = 22 + 20 * u
        c.drawCircle(lerp(x0, x1, u) + 18 * math.sin(i * 2 + t * 2), lerp(y0, y1, u), r, P(color=col(colr, int(230 * math.sin(math.pi * u)))))

def yeast_(c, x, y, s=1.0, seed=5200):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 46, 40, 1.2, seed, 24), '#d8c19a', 5)
    sheet(c, oval(-26, -34, 18, 16, 1.2, seed + 1, 20), '#d8c19a', 0)
    dot_(c, 6, 4, 8, '#b59a6a')
    c.restore()

def bubble_(c, x, y, r, colr='#fbf3dc'):
    c.drawCircle(x, y, r, P(color=col(colr, 235))); c.drawCircle(x, y, r, P(color=col('#8aa6b8'), stroke=5))
    dot_(c, x - r * 0.35, y - r * 0.35, r * 0.18, '#ffffff')

def web_(c, x0, y0, x1, y1, n=6, colr='#fbf8f1', w=7, wob=0.0):
    for i in range(n + 1):
        u = i / n
        line_(c, [(lerp(x0, x1, u), y0 + wob * math.sin(i)), (lerp(x0, x1, u), y1)], w, colr)
        line_(c, [(x0, lerp(y0, y1, u)), (x1, lerp(y0, y1, u) + wob * math.cos(i))], w, colr)

def loaf_(c, x, y, s=1.0, rise=1.0):
    c.save(); c.translate(x, y); c.scale(s, s * rise)
    sheet(c, jag([(-200, 60), (-210, -20), (-150, -90), (0, -120), (150, -90), (210, -20), (200, 60)], 1.4, 30, 5300), '#c98a45', 9)
    for i in range(3): line_(c, [(-90 + i * 90, -90), (-70 + i * 90, -30)], 9, '#e9c07a')
    c.restore()

def bowl_(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, jag([(-230, 0), (230, 0), (190, 120), (-190, 120)], 1.5, 24, 5310), '#6f8fa6', 8)
    c.restore()

def brain_(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 90, 70, 2, 4900, 30), '#e9a5b4', 7)
    line_(c, [(-40, -10), (-10, -30), (20, -10), (45, -25)], 6, '#c9788d'); line_(c, [(-50, 20), (-10, 5), (30, 25)], 6, '#c9788d')
    c.restore()

def prop(c):
    loaf_(c, 0, -90, 0.35)

def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 620, 1.8)
        card_bg(c, '#d9ecf5')
        bowl_(c, 540, 700, 1.5)
        k = 1 + 0.25 * ease_in_out(clamp((age - 0.2) / 2.0))
        sheet(c, oval(540, 660, 230 * k, 110 * k, 2, 5801, 32), '#f1dfb8', 8)
        st_(c, 'a lump that grows?', 540, 930, age - 0.9, 5802, 56, -2, CREAM, TERRA)
    frame_card(c, '#d9ecf5', 61, inner)

def c_yeast(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        for i, (x, y) in enumerate([(300, 560), (540, 700), (760, 520), (420, 820), (700, 800)]): yeast_(c, x, y + 10 * math.sin(t * 2 + i), 1.6, 5810 + i * 3)
        tag(c, age, 'yeast cell', 780, 340, 750, 480, '#3d5a80', delay=0.3, seed=5812)
    frame_card(c, '#f2ddc4', 62, inner)

def c_food(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        sheet(c, rect(160, 640, 920, 960, 3, 5821), '#f1dfb8', 8)
        for i in range(10): dot_(c, 230 + i * 70, 730 + (i * 37) % 120, 10, '#fbf8f1')
        yeast_(c, 540, 600, 1.8, 5822)
        st_(c, 'plenty of food', 540, 350, age - 0.3, 5823, 56, -2)
    frame_card(c, '#e8d8bd', 63, inner)

def c_sugar(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        for i in range(4):
            u = (age * 0.5 + i * 0.25) % 1.0
            sheet(c, rect(180 + u * 240, 500 + i * 70, 220 + u * 240, 540 + i * 70, 1, 5830 + i), '#fbf8f1', 4)
        yeast_(c, 640, 640, 2.4, 5834)
        st_(c, 'starch -> sugar -> eaten', 540, 340, age - 0.3, 5835, 48, -2, CREAM, TERRA)
        burst(c, 780, 880, 'SUGAR', 48, ease_back(clamp((t - POP) / 0.25), 2.4), seed=5836)
    frame_card(c, '#f2ddc4', 64, inner)

def c_co2(c, t, age):
    def inner():
        card_bg(c, '#d9ecf5')
        yeast_(c, 540, 800, 2.2, 5840)
        for i in range(5):
            u = (age * 0.5 + i * 0.2) % 1.0
            bubble_(c, 380 + i * 80, 700 - 380 * u, 18 + 22 * u)
        burst(c, 760, 380, 'CO2', 64, ease_back(clamp((age - 0.5) / 0.25), 2.4), TERRA, 5841)
        st_(c, '+ a little alcohol', 540, 940, age - 1.2, 5842, 44, 2)
    frame_card(c, '#d9ecf5', 65, inner)

def c_bubbles(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(160, 380, 920, 960, 3, 5851), '#f1dfb8', 8)
        for i in range(14):
            bubble_(c, 230 + (i * 97) % 660, 440 + (i * 61) % 480, (14 + (i * 7) % 20) * (0.6 + 0.4 * ease_out(clamp(age / 1.2))))
        st_(c, 'tiny bubbles everywhere', 540, 330, age - 0.3, 5852, 48, -2)
    frame_card(c, '#f2ddc4', 66, inner)

def c_escape(c, t, age):
    def inner():
        card_bg(c, '#e9c9bd')
        sheet(c, rect(200, 640, 880, 940, 3, 5861), '#f1dfb8', 8)
        for i in range(4):
            u = (age * 0.6 + i * 0.25) % 1.0
            bubble_(c, 320 + i * 120, 700 - 400 * u, 26)
        cross(c, 540, 520, 80, age - 0.8)
        st_(c, 'gas just escapes', 540, 330, age - 0.3, 5862, 56, -2, CREAM, TERRA)
    frame_card(c, '#e9c9bd', 67, inner)

def c_glut(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        web_(c, 240, 480, 840, 900, 6, '#fbf8f1', 9, wob=6 * math.sin(t * 3))
        tag(c, age, 'gluten web', 780, 380, 700, 560, '#3d5a80', delay=0.3, seed=5871)
        st_(c, 'kneading builds it', 540, 960 - 30, age - 0.8, 5872, 46, 2, CREAM, TERRA)
    frame_card(c, '#d9c8e0', 68, inner)

def c_trap(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        web_(c, 200, 440, 880, 900, 4, '#fbf8f1', 8)
        r = 40 + 50 * ease_in_out(clamp((age - 0.3) / 1.8))
        for i, (x, y) in enumerate([(340, 560), (540, 700), (740, 560)]): bubble_(c, x, y, r)
        st_(c, 'web traps the gas', 540, 330, age - 0.3, 5881, 56, -2)
    frame_card(c, '#d9c8e0', 69, inner)

def c_swell(c, t, age):
    def inner():
        card_bg(c, '#d9ecf5')
        bowl_(c, 540, 760, 1.5)
        k = lerp(0.6, 1.6, ease_in_out(clamp(age / 2.2)))
        sheet(c, oval(540, 740 - 40 * k, 220 * k, 110 * k, 2, 5891, 32), '#f1dfb8', 8)
        st_(c, 'the dough swells', 540, 330, age - 0.3, 5892, 56, -2)
    frame_card(c, '#d9ecf5', 70, inner)

def c_oven(c, t, age):
    def a():
        sheet(c, rect(200, 420, 880, 940, 4, 5901), '#7a7f8a', 8); sheet(c, rect(250, 480, 830, 880, 3, 5902), '#2b2e36', 0)
        flame_(c, 540, 870, t, 1.0)
        loaf_(c, 540, 740, 1.0, 0.7 + 0.4 * ease_out(clamp(age / 2)))
    def b():
        hero(c, age - 1.2, lambda: loaf_(c, 0, 0, 1.6, 1.15), 540, 640)
    def inner():
        swap(c, age, [(-1, a, '#f4d9c0'), (1.4, b, '#bfe0ee')])
        st_(c, 'oven: more rise', 540, 330, age - 0.3, 5903, 56, -2, CREAM, TERRA)
    frame_card(c, '#f4d9c0', 71, inner)

def c_heat(c, t, age):
    def inner():
        card_bg(c, '#f4d9c0')
        flame_(c, 540, 940, t, 1.3)
        for i, (x, y) in enumerate([(340, 640), (540, 560), (740, 640)]):
            bubble_(c, x, y, 70 + 25 * ease_in_out(clamp((age - 0.3) / 1.6)))
        for i in range(4): cloud_(c, 340 + i * 110, 380 - ((t * 90 + i * 60) % 80), 0.6)
        st_(c, 'gas expands, water -> steam', 540, 330, age - 0.3, 5911, 44, -2, CREAM, TERRA)
    frame_card(c, '#f4d9c0', 72, inner)

def c_crust(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        loaf_(c, 540, 680, 1.7)
        k = ease_out(clamp((age - 0.4) / 1.0))
        c.drawPath(skia.Path().addOval(skia.Rect(240, 400, 840, 760)), P(color=col('#8a5a2b', int(70 * k)), stroke=18))
        st_(c, 'crust sets', 540, 330, age - 0.3, 5921, 60, -2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 73, inner)

def c_foam(c, t, age):
    def a():
        for i in range(12): bubble_(c, 230 + (i * 107) % 640, 440 + (i * 71) % 460, 38)
    def b():
        for i in range(6): dot_(c, 260 + (i * 131) % 560, 460 + (i * 83) % 420, 52, '#c9a45a')
        for i in range(5): dot_(c, 330 + (i * 143) % 440, 520 + (i * 97) % 340, 34, '#fbf3dc')
    def inner():
        swap(c, age, [(-1, a, '#f1dfb8'), (1.4, b, '#e8d8bd')])
        st_(c, 'foam -> sponge', 540, 330, age - 0.3, 5931, 56, -2, CREAM, TERRA)
    frame_card(c, '#f1dfb8', 74, inner)

def c_slice(c, t, age):
    def inner():
        card_bg(c, '#d9ecf5')
        sheet(c, jag([(240, 880), (230, 560), (320, 420), (540, 380), (760, 420), (850, 560), (840, 880)], 1.5, 28, 5941), '#e7c47c', 9)
        sheet(c, jag([(280, 860), (276, 570), (350, 450), (540, 420), (730, 450), (806, 570), (800, 860)], 1.5, 28, 5942), '#f6e6b8', 0)
        for i in range(11): dot_(c, 340 + (i * 89) % 420, 520 + (i * 67) % 300, 14 + (i % 3) * 8, '#d9b66e')
        st_(c, 'the holes in a slice', 540, 330, age - 0.3, 5943, 52, -2)
    frame_card(c, '#d9ecf5', 75, inner)

def c_outro(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        web_(c, 220, 380, 860, 780, 5, '#fbf8f1', 8, wob=4 * math.sin(t * 3))
        for i, (x, y) in enumerate([(360, 520), (560, 600), (740, 500)]): bubble_(c, x, y, 54 + 4 * math.sin(t * 3 + i))
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=5952)
    frame_card(c, '#d9c8e0', 76, inner)

_F = [c_hook, c_yeast, c_food, c_sugar, c_co2, c_bubbles, c_escape, c_glut, c_trap, c_swell, c_oven, c_heat, c_crust, c_foam, c_slice, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[3], S[7] - 0.1, 1)]
METER_SPAN, METER_LABEL = (S[4], S[12] - 0.1), 'gas'
METER_KEYS = [(S[4], 0.15), (S[8], 0.5), (S[10], 0.75), (S[11], 1.0)]
WASHES = [(S[6], S[7] - 0.15, '#b9503c'), (S[10], S[11] - 0.15, '#2f6f6a'), (S[14], S[15] - 0.15, '#3d5a80')]


def cards(c, t, cy, sc):
    for n, (t0, fn) in enumerate(CARDS):
        t1 = CARDS[n + 1][0] if n + 1 < len(CARDS) else T + 1
        if not (t0 - 0.05 <= t <= t1 + 0.34): continue
        k = ease_back(clamp((t - t0) / 0.42), 1.5) if n else 1.0; out = ease_in_out(clamp((t - t1) / 0.34))
        rot = random.Random(n + 3).uniform(-2.0, 2.0)
        bx, by, br = boil(t, n)
        c.save()
        c.translate(540 - 1300 * out + bx, cy - 1100 * (1 - k) + by); c.rotate(rot + br + (1 - k) * 9 - out * 8)
        z = sc * (1.0 + 0.06 * clamp((t - t0) / max(t1 - t0, 0.1)))  # slow push-in on every card
        c.scale(z, z); c.translate(-540, -615)
        fn(c, t, t - t0)
        c.restore()


# ---------------- captions ----------------
CHUNKS = []
for (a, b), line in zip(L, LINES):
    words = line.split(); tot = sum(len(w) + 2 for w in words); acc = 0; grp = []
    for w in words:
        grp.append((a + (b - a) * acc / tot, w)); acc += len(w) + 2
        if len(grp) == 3 or w[-1] in '.,!?' or sum(len(x) for _, x in grp) > 13:
            CHUNKS.append(grp); grp = []
    if grp: CHUNKS.append(grp)


def captions(c, t, y):
    for i, grp in enumerate(CHUNKS):
        s0 = grp[0][0]; s1 = CHUNKS[i + 1][0][0] if i + 1 < len(CHUNKS) else T
        if not (s0 <= t < s1): continue
        f = skia.Font(bold, 68); ws = [f.measureText(w) + 36 for _, w in grp]
        x = 540 - (sum(ws) + 10 * (len(ws) - 1)) / 2
        for j, ((w0, w), wd) in enumerate(zip(grp, ws)):
            if t >= w0:
                active = t < (grp[j + 1][0] if j + 1 < len(grp) else s1)
                k = ease_back(clamp((t - w0) / 0.16), 2.0)
                strip(c, w, x + wd / 2, y, 68, 0.7 + 0.3 * k, (-1.5, 1.2, -0.8)[j % 3], fg=TERRA if active else INK, seed=200 + i * 3 + j)
            x += wd + 10


def frame(c, t):
    c.drawImage(BG, 0, 0)
    (px, py, ps), (cy, sc), capy = layout(t)
    for i, (a, b, colr) in enumerate(WASHES): wash(c, colr, t, a, b, 700 + i * 5)
    cards(c, t, cy, sc)
    if METER_SPAN[0] <= t < METER_SPAN[1]:
        meter(c, t, meter_value(t, METER_KEYS), METER_LABEL, age=t - METER_SPAN[0])
    for a, b, n in BADGES:
        if a <= t < b:
            k = ease_back(clamp((t - a) / 0.35), 2.4)
            c.save(); c.translate(140, 190); c.scale(k, k); c.rotate(-6)
            sheet(c, oval(0, 0, 68, 68, 2, 140 + n), CREAM, 10); sheet(c, oval(0, 0, 58, 58, 2, 150 + n), TERRA, 0); text(c, str(n), 0, 22, 64, CREAM); c.restore()
    if py < 2600:
        c.save(); c.translate(px, py); c.scale(ps, ps); c.translate(-540, -1920)
        idle(c, t); st = ACT.at(t)
        presenter(c, t, st, talk(t), held=prop if st['gesture'] == 'hold' else None)
        accents(c, t, st)
        c.restore()
    captions(c, t, capy)
    hook_title(c, t, ('WHY DOES', 'BREAD RISE?'), at(0, 0.55) - 0.2)


# ---------------- sound: voice + paper slide/rustle, pop, ding, chime; no music ----------------
def soundtrack():
    mix = speech.copy()

    def put(when, x, gain):
        i = int(max(0, when) * SR); e = min(len(mix), i + len(x))
        if e > i: mix[i:e] += x[:e - i] * gain
    for n, (t0, _) in enumerate(CARDS):
        if n: put(t0 - 0.02, slide(0.34), 0.08)
    for k in ACT.keys[1:]: put(k[0] + 0.04, rustle(), 0.022)
    for a_, _, _ in WASHES: put(a_ - 0.02, slide(0.3), 0.08)
    for a_, _, _ in BADGES: put(a_, rustle(0.3), 0.065)
    put(POP, pop(), 0.35); put(at(10, 0.3), lib.sfx('ding'), 0.14); put(at(15, 0.7), pop(), 0.22)
    put(at(15, 0.85), lib.sfx('chime'), 0.14)
    mix += norm(band(rng.standard_normal(len(mix)), 60, 900)) * 0.005
    lib.write_wav(f'{OUT}/mix.wav', mix / max(1.0, np.abs(mix).max()))


def _part(k):
    n = int(T * FPS); a, b = (0, n // 2) if k == 0 else (n // 2, n)
    path = f'{OUT}/part{k}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '24', '-preset', 'medium', '-tune', 'grain', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    s = skia.Surface(W, H); c = s.getCanvas()
    for i in range(a, b):
        c.resetMatrix(); frame(c, i / FPS)
        p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError('ffmpeg failed')
    return path


if __name__ == '__main__':
    print('duration', round(T, 1))
    if not 60 <= T <= 90: print('WARNING: length must be 60-90 s (Dean)')
    if sys.argv[2] == 'stills':
        from PIL import Image
        times = [t0 + min(2.9, ((CARDS[n + 1][0] if n + 1 < len(CARDS) else T) - t0) * 0.8) for n, (t0, _) in enumerate(CARDS)]
        times = times[:]
        times.sort()
        times = [0.0] + times[1:]
        times.sort()
        im = Image.new('RGB', (8 * 360, 3 * 640))
        for i, tt in enumerate(times):
            s = skia.Surface(360, 640); c = s.getCanvas(); c.scale(1 / 3, 1 / 3); frame(c, tt)
            s.makeImageSnapshot().save(f'{OUT}/s.png', skia.kPNG)
            im.paste(Image.open(f'{OUT}/s.png').convert('RGB'), ((i % 8) * 360, (i // 8) * 640))
        im.save(f'{OUT}/stills.png')
    else:
        soundtrack()
        with multiprocessing.get_context('fork').Pool(2) as pool: parts = pool.map(_part, [0, 1])
        with open(f'{OUT}/list.txt', 'w') as f: f.writelines(f"file '{p}'\n" for p in parts)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-i', f'{OUT}/mix.wav',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{OUT}/{TITLE}.mp4'], check=True)
        print('done')
