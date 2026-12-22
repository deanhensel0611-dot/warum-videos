"""Look v3 (paper collage): Why do airplanes leave white trails?

python3 engine/episodes/ep_116_why_do_airplanes_leave_white_trails.py <out_dir> stills|video

Facts checked 2026-12-22:
- Contrails are clouds: hot humid exhaust meets very cold air, water freezes into ice crystals around tiny particles; always ice; usually above 8 km, colder than -40 C.
  https://www.globe.gov/web/s-cool/home/observation-and-reporting/contrails/the-science-of-contrails
- Dry air: gone in seconds to minutes; very humid air: hours to days; wind can spread them, then hard to tell from natural cirrus; exhaust ~71% CO2, ~28% water vapor.
  https://www.faa.gov/contrails/fact-sheet
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_Airplanes_Leave_White_Trails'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'A plane crosses the sky and leaves a long white line behind it. What is that line?',
    'It is a cloud, and the plane makes it itself.',
    'Engine exhaust is hot, and it carries water vapor.',
    'High up, the air is brutally cold, usually below minus forty degrees.',
    'The hot, wet exhaust meets that cold air, and the water quickly freezes.',
    'It freezes around tiny particles from the exhaust, and becomes ice crystals.',
    'Lots of tiny crystals add up to the white trail you see.',
    'So a contrail is made of ice, not smoke.',
    'But sometimes the trail vanishes within seconds.',
    'That happens in dry air, where the ice quickly turns back into vapor.',
    'Other times it hangs around for hours, even days, in very humid air.',
    'There, the ice does not disappear. It just keeps sitting up there.',
    "Here's the wild part: wind can stretch a lasting trail across the sky, until it looks like a natural cloud.",
    'And exhaust is mostly carbon dioxide. Only about twenty-eight percent is water vapor.',
    'Still, that small share is enough to draw a line across the sky.',
    "So a trail's life says how humid the air is up there. Follow for more science, explained simply.",
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(7, 0.4)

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


SKY = '#cfe6f5'

def plane_(c, x, y, s=1.0, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    sheet(c, jag([(-200, -20), (130, -34), (230, 0), (130, 30), (-200, 22)], 1.2, 20, 4600), '#f4f4f4', 8)
    sheet(c, jag([(-200, -20), (-250, -90), (-190, -90), (-130, -22)], 1, 14, 4601), '#b9503c', 6)
    sheet(c, jag([(-20, 10), (-90, 110), (-30, 110), (60, 14)], 1, 14, 4602), '#c9d2dc', 6)
    sheet(c, rect(0, 52, 70, 82, 3, 4603), '#7d8fa0', 5)
    for i in range(6): dot_(c, 60 + i * 24, -8, 7, '#31456b')
    c.restore()


def trail_(c, x_end, y, x_start, fade=0.0, thick=34, seed=4650):
    n = 14
    for i in range(n):
        u = i / (n - 1); xx = lerp(x_end, x_start, u)
        a = int(235 * (1 - u * fade))
        if a <= 6: continue
        c.drawCircle(xx, y + 4 * math.sin(i * 1.7), thick * (0.7 + 0.5 * u), P(color=col('#ffffff', a)))


def prop(c):
    plane_(c, 0, -80, 0.26)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 560, 540, 1.7)
        sky(c, '#8fb8dc'); x = 580 + 30 * math.sin(age)
        trail_(c, x - 150, 560, x - 700, 0.3, 48); plane_(c, x, 540, 0.9)
        st_(c, 'what is that line?', 540, 900, age - 0.9, 4601, 56, -2, CREAM, TERRA)
    frame_card(c, '#8fb8dc', 61, inner)


def c_cloud(c, t, age):
    def inner():
        sky(c)
        for i in range(5): sheet(c, oval(230 + i * 120, 600 + 20 * (i % 2), 90, 60, 2, 4610 + i, 24), '#ffffff', 7)
        plane_(c, 700, 470, 0.6)
        st_(c, 'a cloud the plane makes', 540, 340, age - 0.3, 4611, 54, -2)
    frame_card(c, SKY, 62, inner)


def c_exhaust(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(230, 560, 480, 700, 3, 4620), '#7d8fa0', 8); sheet(c, rect(190, 580, 240, 680, 3, 4621), '#5d6d7e', 5)
        for i in range(7):
            k = (t * 0.7 + i * 0.15) % 1.0
            sheet(c, oval(500 + 330 * k, 630 + 18 * math.sin(i * 2), 36 * (0.6 + k * .5), 28 * (0.6 + k * .5), 2, 4622 + i, 20), '#e9a23a', 4)
            dot_(c, 520 + 330 * ((k + 0.08) % 1.0), 600 + 14 * math.sin(i * 3), 8, '#4a86b8')
        st_(c, 'hot exhaust + water vapor', 540, 360, age - 0.3, 4623, 50, -2)
    frame_card(c, '#f2ddc4', 63, inner)


def c_cold(c, t, age):
    def inner():
        card_bg(c, '#b8d4ea')
        sheet(c, rect(480, 360, 560, 840, 3, 4630), '#fbf8f1', 8)
        h = 360 * ease_out(clamp((age - 0.3) / 1.0))
        sheet(c, rect(492, 840 - 60 - h * 0.6, 548, 830, 3, 4631), '#3d5a80', 0)
        dot_(c, 520, 850, 52, '#3d5a80')
        text(c, 'below -40 \u00b0C', 725, 620, 42, '#31456b'); text(c, 'above 8 km', 305, 620, 40, INK)
        st_(c, 'brutally cold', 540, 330, age - 0.3, 4632, 58, -2, CREAM, '#31456b')
    frame_card(c, '#b8d4ea', 64, inner)


def c_freeze(c, t, age):
    def inner():
        card_bg(c, '#b8d4ea')
        for i in range(9):
            k = clamp((age - 0.3 - i * 0.1) / 1.2)
            x = 240 + i * 75; y = 620 + 30 * math.sin(i * 2)
            if k < 0.5: dot_(c, x, y, 16, '#4a86b8')
            else: star(c, x, y, 26, '#ffffff', 4640 + i, i * 20, 4)
        st_(c, 'water freezes', 540, 340, age - 0.3, 4641, 60, -2, CREAM, '#31456b')
        st_(c, 'hot + wet meets cold', 540, 930, age - 1.0, 4642, 46, 2)
    frame_card(c, '#b8d4ea', 65, inner)


def c_particles(c, t, age):
    def inner():
        card_bg(c, '#31456b')
        for i in range(7):
            x = 260 + (i * 97) % 560; y = 520 + (i * 61) % 300
            dot_(c, x, y, 9, '#8a8f98')
            k = ease_back(clamp((age - 0.4 - i * 0.12) / 0.4), 2)
            if k > 0: star(c, x, y, 40 * k, '#ffffff', 4650 + i, i * 17, 4)
        st_(c, 'ice around tiny particles', 540, 340, age - 0.3, 4651, 50, -2)
    frame_card(c, '#31456b', 66, inner)


def c_trail(c, t, age):
    def inner():
        sky(c, '#8fb8dc'); x = 330 + 160 * ease_out(clamp(age / 2.5))
        trail_(c, x - 220, 600, 160, 0.0, 40); plane_(c, x, 580, 0.8)
        st_(c, 'lots of crystals', 540, 340, age - 0.3, 4661, 56, -2)
        st_(c, '= a white trail', 540, 900, age - 1.0, 4662, 54, 2, CREAM, TERRA)
    frame_card(c, '#8fb8dc', 67, inner)


def c_ice(c, t, age):
    def inner():
        sky(c, '#eef2f6')
        for i in range(4): sheet(c, oval(300 + i * 90, 560 + 20 * (i % 2), 70, 50, 2, 4670 + i, 22), '#6b6b73', 6)
        cross(c, 450, 580, 110, age - 0.3)
        star(c, 730, 580, 120, '#ffffff', 4675, 10, 8)
        st_(c, 'smoke', 450, 780, age - 0.3, 4676, 50, -2)
        st_(c, 'ICE', 730, 780, age - 0.8, 4677, 70, 2, CREAM, '#31456b')
        burst(c, 540, 380, 'ICE!', 64, ease_back(clamp((t - POP) / 0.25), 2.2), seed=4678)
    frame_card(c, '#eef2f6', 68, inner)


def c_vanish(c, t, age):
    def inner():
        sky(c); x = 300 + 180 * ease_out(clamp(age / 2.5))
        trail_(c, x - 220, 600, 150, 2.5, 36); plane_(c, x, 580, 0.8)
        st_(c, 'gone in seconds', 540, 340, age - 0.3, 4681, 58, -2, CREAM, TERRA)
    frame_card(c, SKY, 69, inner)


def c_dry(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        for i in range(6):
            k = clamp((age - 0.4 - i * 0.1) / 1.0)
            x = 260 + i * 100
            if k < 0.5: star(c, x, 700 - 100 * k, 34, '#ffffff', 4690 + i, i * 20, 4)
            else: wavy(c, x - 24, x + 24, 640 - 140 * (k - 0.5), 12, 6, '#8a8f98', 6, i)
        st_(c, 'dry air', 540, 340, age - 0.3, 4691, 62, -2)
        st_(c, 'ice turns back to vapor', 540, 930, age - 1.0, 4692, 46, 2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 70, inner)


def c_humid(c, t, age):
    def inner():
        card_bg(c, '#7fa6c9')
        trail_(c, 880, 560, 170, 0.0, 44)
        for i in range(14): dot_(c, 190 + (i * 53) % 700, 700 + (i * 37) % 230, 9, '#dbe9f5')
        st_(c, 'very humid air', 540, 340, age - 0.3, 4701, 56, -2)
        st_(c, 'hours, even days', 540, 930, age - 1.0, 4702, 54, 2, CREAM, '#31456b')
    frame_card(c, '#7fa6c9', 71, inner)


def c_stays(c, t, age):
    def inner():
        sky(c, '#7fa6c9')
        trail_(c, 880, 600, 170, 0.0, 44)
        sheet(c, oval(540, 820, 150, 60, 2, 4710, 26), '#fbf8f1', 7)
        text(c, str(int(1 + age * 3)) + ' h later', 540, 840, 46, INK)
        st_(c, 'the ice just stays', 540, 340, age - 0.3, 4711, 56, -2)
    frame_card(c, '#7fa6c9', 72, inner)


def c_spread(c, t, age):
    def inner():
        sky(c, '#a9c9e6')
        for i in range(4):
            w = 40 + 80 * clamp((age - 0.3) / 2.5)
            sheet(c, oval(250 + i * 150, 560 + 70 * math.sin(i * 1.3), 110 + w * 0.5, 22 + w * 0.5, 2, 4720 + i, 26), '#ffffff', 6)
        st_(c, 'wind stretches it', 540, 340, age - 0.3, 4721, 56, -2)
        st_(c, 'looks like natural cirrus', 540, 930, age - 1.2, 4722, 46, 2, CREAM, TERRA)
    frame_card(c, '#a9c9e6', 73, inner)


def c_share(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        bars(c, age, [('carbon dioxide', 0.71, '#7d8fa0', '71%'), ('water vapor', 0.28, '#4a86b8', '28%')], '')
        st_(c, 'what comes out', 540, 330, age - 0.3, 4730, 54, -2)
    frame_card(c, '#f2ddc4', 74, inner)


def c_enough(c, t, age):
    def inner():
        sky(c)
        k = ease_out(clamp((age - 0.3) / 1.0))
        dot_(c, 330, 640, 22, '#4a86b8')
        arrow(c, 460, 640, 0, 0.9, TERRA, 4740)
        trail_(c, 870, 640, 870 - 340 * k, 0.0, 34)
        st_(c, 'a little water', 330, 780, age - 0.3, 4741, 46, -2)
        st_(c, 'a line across the sky', 540, 940, age - 1.0, 4742, 50, 2, CREAM, TERRA)
    frame_card(c, SKY, 75, inner)


def c_outro(c, t, age):
    def inner():
        sky(c, '#8fb8dc'); trail_(c, 600, 520, 150, 0.8, 34); plane_(c, 700, 500, 0.6)
        st_(c, 'the trail tells you', 540, 340, age - 0.3, 4750, 54, -2)
        st_(c, 'how humid it is', 540, 760, age - 0.9, 4751, 50, 2)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=4752)
    frame_card(c, '#8fb8dc', 76, inner)


_F = [c_hook, c_cloud, c_exhaust, c_cold, c_freeze, c_particles, c_trail, c_ice, c_vanish, c_dry, c_humid, c_stays, c_spread, c_share, c_enough, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[2], S[7] - 0.1, 1), (S[8], S[11] - 0.1, 2)]
METER_SPAN, METER_LABEL = (S[8], S[12] - 0.1), 'humidity'
METER_KEYS = [(S[8], 0.3), (S[9], 0.08), (S[10], 0.9)]
WASHES = [(S[3], S[4] - 0.15, '#3d5a80'), (S[8], S[9] - 0.15, '#b9503c'), (S[10], S[11] - 0.15, '#2f6f6a')]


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
    hook_title(c, t, ('WHY PLANES', 'LEAVE TRAILS'), at(0, 0.55) - 0.2)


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
