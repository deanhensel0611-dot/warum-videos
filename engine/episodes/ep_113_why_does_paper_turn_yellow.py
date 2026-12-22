"""Look v3 (paper collage): Why does paper turn yellow?

python3 engine/episodes/ep_113_why_does_paper_turn_yellow.py <out_dir> stills|video

Facts checked 2026-12-22:
- Wood paper contains cellulose fibres plus lignin; lignin oxidises easily in air to a yellow/brown colour, sunlight speeds it up.
  https://www.sciencefocus.com/science/why-does-paper-go-yellow-over-time/  https://gizmodo.com/why-old-paper-turns-yellow-1692099465
- Newsprint has a lot of lignin and yellows fastest; book paper is bleached to remove much lignin; important documents use acid-free paper (Gizmodo).
- Acidic papermaking (aluminium sulfate, pH 4.5-5.5) speeds hydrolysis that breaks cellulose chains and weakens paper.
  Malachowska et al., Sci. Rep. 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7673017
- Same study: at neutral pH, lignin content had no effect on the ageing rate (lab accelerated ageing; measured strength/chemistry, not colour).
- Not claimed: that lignin is a protein (Science Focus wording is wrong), exact timescales.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Does_Paper_Turn_Yellow'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'An old newspaper turns yellow. A fresh sheet of printer paper stays white. Why?',
    'Paper is mostly made of tiny plant fibers, called cellulose.',
    'But wood also contains lignin, a natural glue that holds those fibers together.',
    'Cheap paper, like newsprint, still has a lot of lignin in it.',
    'Lignin reacts easily with oxygen in the air.',
    'Sunlight speeds that reaction up.',
    'And what comes out of the reaction is yellow or brown.',
    'Better book paper is bleached, which removes much of the lignin.',
    'That is why a newspaper left in a sunny window yellows fast.',
    'But there is a second problem: acid.',
    'A lot of older paper was made with acidic chemicals.',
    'Acid slowly cuts the long cellulose chains, and the paper turns brittle.',
    "Here's the wild part: a twenty twenty lab study found that lignin is not as simple as we thought.",
    'In paper with neutral acidity, the amount of lignin did not change how fast it aged.',
    'That is why important documents are often printed on acid-free paper.',
    'So yellow paper is air, light, and acid slowly working on wood. Follow for more science, explained simply.',
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(6, 0.4)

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
    (S[1], 'pointup', 'neutral', UP), (at(1, 0.6), 'open', 'smile', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'neutral', F),
    (S[3], 'pointup', 'neutral', F), (at(3, 0.6), 'point', 'think', UP),
    (S[4], 'open', 'neutral', F), (at(4, 0.6), 'pointup', 'neutral', UP),
    (S[5], 'point', 'smile', UP), (at(5, 0.6), 'open', 'smile', F),
    (S[6], 'shrug', 'think', F), (at(6, 0.6), 'pointup', 'think', UP),
    (S[7], 'wow', 'wow', F), (at(7, 0.6), 'point', 'neutral', UP),
    (S[8], 'pointup', 'think', UP), (at(8, 0.6), 'open', 'smile', F),
    (S[9], 'point', 'neutral', UP), (at(9, 0.6), 'open', 'neutral', F),
    (S[10], 'wow', 'wow', F), (at(10, 0.6), 'pointup', 'neutral', UP),
    (S[11], 'point', 'neutral', UP), (at(11, 0.6), 'open', 'think', F),
    (S[12], 'shrug', 'think', F), (at(12, 0.6), 'open', 'neutral', F),
    (S[13], 'pointup', 'smile', UP), (at(13, 0.6), 'open', 'smile', F),
    (S[14], 'pointup', 'neutral', UP), (at(14, 0.55), 'think', 'smile', F),
    (S[15], 'hold', 'smile', F), (at(15, 0.7), 'open', 'smile', F),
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

PAP, YEL, BRN = '#f6f1e4', '#e6c35c', '#b88a3e'


def sheet_pg(c, x, y, w, h, colr, seed, lines_=True, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    sheet(c, rect(-w / 2, -h / 2, w / 2, h / 2, 3, seed), colr, 9)
    if lines_:
        rnd = random.Random(seed)
        for i in range(int(h / 44) - 1):
            ww = rnd.uniform(0.55, 0.85) * w
            line_(c, [(-w / 2 + 28, -h / 2 + 40 + i * 44), (-w / 2 + 28 + ww - 56, -h / 2 + 40 + i * 44)], 8, INK)
    c.restore()


def prop(c):  # a sheet of paper in the presenter's hand; (0, 0) = grip, up is negative
    sheet_pg(c, 0, -90, 120, 160, YEL, 3310, True, 0.1)


def fibers(c, seed, n=26, colr='#c9a97a', box=(190, 320, 890, 920)):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(box[0], box[2]); y = rnd.uniform(box[1], box[3]); a = rnd.uniform(0, 3.14); l = rnd.uniform(110, 190)
        line_(c, [(x - math.cos(a) * l / 2, y - math.sin(a) * l / 2), (x + math.cos(a) * l / 2, y + math.sin(a) * l / 2)], 13, colr)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 400, 700, 1.8)
        card_bg(c, '#cfeaf5')
        sheet_pg(c, 340, 650, 300, 420, BRN, 3320, True, -0.05)
        sheet_pg(c, 700, 650, 300, 420, '#fbf8f1', 3321, True, 0.05)
        st_(c, 'old news', 340, 940, t - at(0, 0.4), 3322, 50, -3, CREAM, TERRA)
        st_(c, 'fresh paper', 720, 380, t - at(0, 0.7), 3323, 50, 3)
    frame_card(c, '#cfeaf5', 61, inner)


def c_fibers(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        fibers(c, 3330, int(8 + 24 * ease_out(clamp(age / 1.2))))
        st_(c, 'plant fibers = cellulose', 540, 340, age - 0.3, 3331, 52, -2, CREAM, '#31456b')
    frame_card(c, '#f2ddc4', 62, inner)


def c_lignin(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        fibers(c, 3330)
        rnd = random.Random(3340)
        for i in range(14):
            k = ease_back(clamp((age - 0.4 - i * 0.05) / 0.3), 2)
            if k > 0: sheet(c, oval(rnd.uniform(220, 860), rnd.uniform(380, 900), 26 * k, 20 * k, 1, 3341 + i, 20), '#b9503c', 5)
        st_(c, 'lignin = natural glue', 540, 340, age - 0.3, 3360, 56, -2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 63, inner)


def c_news(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        for i in range(4): sheet_pg(c, 540 + (i - 1.5) * 18, 650 - i * 12, 400, 520, ('#d8cfb8', '#cfc4a8', '#c5b998', '#bcae8a')[i], 3370 + i, i == 3, -0.04 + 0.03 * i)
        st_(c, 'newsprint: lots of lignin', 540, 340, age - 0.3, 3380, 48, -2)
        for i in range(10):
            if age - 0.8 - i * 0.1 > 0: dot_(c, 400 + (i * 97) % 300, 560 + (i * 61) % 220, 13, '#b9503c')
    frame_card(c, '#d9c8e0', 64, inner)


def c_oxy(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet(c, rect(520, 560, 840, 620, 2, 3390), '#c9a97a', 8)
        for i in range(5):
            k = (age * 0.5 + i * 0.2) % 1.0
            x = 230 + i * 20 + k * 300; y = 460 + i * 70 + k * 40
            dot_(c, x, y, 36, '#7ea0c4'); text(c, 'O2', x, y + 14, 36, CREAM)
        st_(c, 'oxygen in the air', 540, 340, age - 0.3, 3391, 56, -2)
        st_(c, 'lignin reacts', 600, 860, age - 1.0, 3392, 54, 2, CREAM, TERRA)
    frame_card(c, '#cfeaf5', 65, inner)


def c_sun(c, t, age):
    def inner():
        card_bg(c, '#9dc7e0')
        sun_(c, 330, 480, 90 + 4 * math.sin(t * 3))
        sheet_pg(c, 700, 700, 280, 360, mixhex(PAP, YEL, (age - 0.4) / 1.5), 3400, True, 0.06)
        st_(c, 'sunlight speeds it up', 540, 340, age - 0.3, 3401, 50, -2, CREAM, '#31456b')
    frame_card(c, '#9dc7e0', 66, inner)


def c_color(c, t, age):
    def inner():
        card_bg(c, '#f4ecd9')
        k = clamp((age - 0.3) / 1.8)
        for i in range(4):
            u = i / 3
            sheet_pg(c, 250 + i * 190, 650, 160, 300, mixhex(mixhex(PAP, YEL, u * 2), BRN, max(0, u * 2 - 1)) if k > u * 0.9 else PAP, 3410 + i, False, 0.03 * (i - 1.5))
        st_(c, 'yellow, then brown', 540, 340, age - 0.3, 3420, 56, -2, CREAM, TERRA)
        st_(c, 'time', 540, 920, age - 0.8, 3421, 46, 2)
    frame_card(c, '#f4ecd9', 67, inner)


def c_bleach(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        fibers(c, 3330, 20, '#e8dcc4', (190, 440, 890, 920))
        for i in range(6):
            k = clamp((age - 0.5 - i * 0.2) / 0.5)
            dot_(c, 260 + i * 110, 700 + 90 * (i % 2), 22 * (1 - k), '#b9503c')
        st_(c, 'book paper: bleached', 540, 340, age - 0.3, 3430, 54, -2, CREAM, '#31456b')
        st_(c, 'much less lignin', 540, 960, age - 1.2, 3431, 50, 2)
    frame_card(c, '#e8d8bd', 68, inner)


def c_window(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet(c, rect(230, 380, 850, 900, 3, 3440), '#fbf8f1', 10)
        line_(c, [(540, 380), (540, 900)], 12, '#fbf8f1'); line_(c, [(230, 640), (850, 640)], 12, '#fbf8f1')
        sun_(c, 700, 300, 60)
        sheet_pg(c, 540, 700, 240, 320, mixhex(PAP, BRN, (age - 0.4) / 2.0), 3441, True, -0.06)
        st_(c, 'sunny window', 540, 340, age - 0.3, 3442, 50, -2)
    frame_card(c, '#cfeaf5', 69, inner)


def c_acid(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        burst(c, 540, 560, 'ACID', 130, ease_back(clamp((age - 0.2) / 0.3), 2.4), '#2f6f6a', 3450)
        st_(c, 'problem number two', 540, 360, age - 0.5, 3451, 52, -2, CREAM, '#31456b')
    frame_card(c, '#2b2a3a', 70, inner)


def c_vat(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        sheet(c, rect(260, 560, 820, 880, 3, 3460), '#8fa3a8', 10)
        sheet(c, rect(280, 600, 800, 860, 2, 3461), '#8fb86a', 4)
        for i in range(6):
            k = (age * 0.4 + i * 0.17) % 1.0
            dot_(c, 330 + i * 80, 600 - 90 * k, 12, '#cfe6a0')
        st_(c, 'older paper: made with acid', 540, 380, age - 0.3, 3462, 48, -2)
        st_(c, 'pH low', 540, 960, age - 1.0, 3463, 44, 2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 71, inner)


def c_chain(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        cut = ease_out(clamp((age - 0.8) / 0.4))
        for i in range(8):
            gap = 30 * cut if i >= 4 else 0
            c.drawOval(skia.Rect(200 + i * 85 + gap - 38, 560 - 28, 200 + i * 85 + gap + 38, 560 + 28), P(color=col('#b08c68'), stroke=14))
        for i in range(8):
            if cut > 0.5 and i >= 4:
                line_(c, [(200 + i * 85 + 30, 700), (200 + i * 85 + 36, 740)], 5, INK)
        burst(c, 540, 800, 'SNIP', 62, ease_back(clamp((age - 0.8) / 0.25), 2.4), seed=3470)
        st_(c, 'cellulose chain cut', 540, 340, age - 0.3, 3471, 52, -2)
        st_(c, 'brittle paper', 540, 940, age - 1.6, 3472, 52, 2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 72, inner)


def c_study(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        sheet(c, jag([(450, 480), (450, 620), (360, 820), (720, 820), (630, 620), (630, 480)], 1.2, 18, 3480), '#cfeaf5', 8)
        sheet(c, rect(450, 460, 630, 500, 2, 3481), '#8fa3a8', 6)
        dot_(c, 540, 760, 36, '#e9c46a')
        st_(c, '2020 lab study', 540, 340, age - 0.3, 3482, 60, -2, CREAM, '#31456b')
        k = ease_back(clamp((age - 1.0) / 0.4), 2.2)
        text(c, '?', 760, 700, 200 * k, TERRA)
    frame_card(c, '#d9c8e0', 73, inner)


def c_neutral(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        for x, n, lab in ((340, 3, 'little lignin'), (740, 9, 'lots of lignin')):
            sheet_pg(c, x, 640, 280, 380, mixhex('#f6f1e4', '#efe2b6', clamp((age - 0.4) / 1.5)), 3490 + n, False, 0.03)
            for i in range(n): dot_(c, x - 90 + (i * 53) % 180, 520 + (i * 37) % 240, 12, '#b9503c')
            text(c, lab, x, 900, 42, INK)
        text(c, '=', 540, 690, 110, TERRA)
        st_(c, 'same ageing at neutral pH', 540, 340, age - 0.3, 3500, 46, -2)
    frame_card(c, '#cfeaf5', 74, inner)


def c_acidfree(c, t, age):
    def inner():
        card_bg(c, '#f4ecd9')
        sheet_pg(c, 540, 640, 380, 500, '#fbf8f1', 3510, True, -0.03)
        burst(c, 560, 640, 'ACID-FREE', 56, ease_back(clamp((age - 0.5) / 0.3), 2.4), '#2f6f6a', 3511)
        st_(c, 'important documents', 540, 340, age - 0.3, 3512, 52, -2)
    frame_card(c, '#f4ecd9', 75, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('air + light', 470, 0.4, '#b88a3e'), ('acid', 720, at(15, 0.35) - S[15], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5)[i]); c.scale(k, k)
            sheet(c, rect(-360, -96, 360, 96, 3, 3520 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 52, 52, 1.5, 3524 + i), colr, 6)
            text(c, str(i + 1), -280, 22, 64, CREAM); text(c, s_, 52, 21, 54, INK); c.restore()
    frame_card(c, '#33566f', 76, inner)


def c_outro(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet_pg(c, 400, 640, 300, 420, YEL, 3530, True, -0.05); sheet_pg(c, 700, 600, 260, 380, '#fbf8f1', 3531, True, 0.06)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=3532)
    frame_card(c, '#cfeaf5', 77, inner)


_F = [c_hook, c_fibers, c_lignin, c_news, c_oxy, c_sun, c_color, c_bleach, c_window, c_acid, c_vat, c_chain, c_study, c_neutral, c_acidfree, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[4], S[9] - 0.1, 1), (S[9], S[13] - 0.1, 2)]
METER_SPAN, METER_LABEL = (S[4], S[9] - 0.1), 'yellowness'
METER_KEYS = [(0.0, 0.05), (S[4], 0.1), (S[6], 0.55), (S[8], 0.9)]
WASHES = [(S[4], S[5] - 0.15, '#b88a3e'), (S[9], S[10] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#3d5a80')]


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
    hook_title(c, t, ('WHY PAPER TURNS', 'YELLOW WITH AGE'), at(0, 0.55) - 0.2)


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
    put(POP, pop(), 0.35); put(at(12, 0.3), lib.sfx('ding'), 0.14); put(at(15, 0.7), pop(), 0.22)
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

