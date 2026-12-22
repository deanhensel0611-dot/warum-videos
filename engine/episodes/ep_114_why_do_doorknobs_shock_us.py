"""Look v3 (paper collage): Why do doorknobs shock us?

python3 engine/episodes/ep_114_why_do_doorknobs_shock_us.py <out_dir> stills|video

Facts checked 2026-12-22:
- Electrons jump between two different materials in contact; walking on wool carpet in leather shoes charges the shoes, the charge spreads over the body.
  https://livescience.com/4077-shocking-truth-static-electricity.html
- Body charge about 20,000-25,000 V (Todd Hubing in Live Science), vs a wall outlet around 100 V; spark jumps at about an inch; air heats to plasma.
- Air is an insulator; dry air lets less charge leak away; heating cold air indoors does not add water, so it gets drier. https://www.discovery.com/science/Heres-Why-Static-Shock-Is-Worse-Winter
- Humid days: thin water layer makes surfaces conductive, charge leaks away (Live Science).
- Not claimed: current, duration, "harmless", feeling thresholds (no source read).
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_Doorknobs_Shock_Us'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'You shuffle across a carpet, reach for a doorknob, and zap. What just happened?',
    'It starts when two different materials touch and rub.',
    'Electrons jump from one material to the other.',
    'Walk on a wool carpet in leather shoes, and your shoes pick up extra electrons.',
    'That charge spreads out over your whole body.',
    'Now you carry a lot of extra electrons, but nothing happens, until you reach for metal.',
    'Metal lets electrons flow easily, so they rush out of you.',
    'Just before your finger touches, there is still a small gap of air.',
    'Air is normally an insulator, but a strong enough charge forces a path through it.',
    'That path is the spark you see, and the snap you feel.',
    'The charge built up on your body can reach about twenty thousand volts.',
    'A wall outlet, by comparison, is around a hundred volts.',
    "Here's the wild part: the spark can jump about an inch, and the air in its path flashes into glowing plasma.",
    "Winter makes it worse. Dry air is a better insulator, so the charge can't leak away.",
    'And heating cold air indoors does not add water, so it gets even drier.',
    'On a humid day, the charge leaks away quietly. No zap. Follow for more science, explained simply.',
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(9, 0.4)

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


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 700, 600, 1.8)
        card_bg(c, '#2b2a3a')
        knob(c, 760, 560, 1.4); hand(c, 480, 600, 1.5)
        bolt(c, 590, 600, 0.8 * ease_back(clamp((t - at(0, 0.7)) / 0.2), 2), '#f4d86b', 3650)
        st_(c, 'ZAP!', 400, 880, t - at(0, 0.8), 3651, 90, -4, CREAM, TERRA)
    frame_card(c, '#2b2a3a', 61, inner)


def c_rub(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        carpet(c, 780)
        sx = 540 + 30 * math.sin(age * 4)
        sheet(c, rect(sx - 120, 640, sx + 120, 760, 4, 3660), '#6b4a2f', 8)
        st_(c, 'two materials rub', 540, 360, age - 0.3, 3661, 56, -2)
    frame_card(c, '#f2ddc4', 62, inner)


def c_jump(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        carpet(c, 800)
        sheet(c, rect(420, 560, 660, 680, 4, 3670), '#6b4a2f', 8)
        for i in range(5):
            k = ease_in_out(clamp((age - 0.4 - i * 0.2) / 0.6))
            minus(c, 300 + i * 50 + 120 * k, 770 - 130 * k + 20 * math.sin(k * 6), 18)
        st_(c, 'electrons jump', 540, 360, age - 0.3, 3671, 60, -2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 63, inner)


def c_shoes(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        carpet(c, 830, '#8c8c9a')
        sheet(c, rect(380, 640, 700, 800, 4, 3680), '#6b4a2f', 8)
        for i in range(int(2 + 9 * clamp((age - 0.5) / 1.5))): minus(c, 400 + (i * 61) % 280, 660 + (i * 47) % 120, 14)
        st_(c, 'wool carpet + leather shoes', 540, 360, age - 0.3, 3681, 46, -2)
        st_(c, 'extra electrons', 540, 940, age - 1.4, 3682, 52, 2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 64, inner)


def c_spread(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        person_(c, 540, 650, 1.3)
        k = clamp((age - 0.4) / 1.6)
        for i in range(int(2 + 16 * k)):
            minus(c, 540 + ((i * 47) % 120 - 60) * (0.4 + k), 650 + (i * 53) % 340 - 200 * (1 - k) * (i % 2), 13)
        st_(c, 'charge spreads over you', 540, 340, age - 0.3, 3690, 48, -2)
    frame_card(c, '#cfeaf5', 65, inner)


def c_loaded(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        person_(c, 540, 650, 1.3)
        for i in range(18): minus(c, 540 + ((i * 47) % 120 - 60) * 1.4, 540 + (i * 53) % 300 - 150, 13)
        st_(c, 'loaded up...', 340, 340, age - 0.3, 3700, 56, -3)
        st_(c, 'nothing happens. yet.', 540, 940, age - 1.2, 3701, 52, 2, CREAM, TERRA)
    frame_card(c, '#d9c8e0', 66, inner)


def c_metal(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        knob(c, 760, 520, 1.4); hand(c, 360, 560, 1.5)
        for i in range(5):
            k = ease_in_out(clamp((age - 0.5 - i * 0.18) / 0.7))
            minus(c, 400 + 280 * k, 570 - 20 * math.sin(k * 3.1) * (i % 2), 14)
        st_(c, 'metal lets them flow', 540, 340, age - 0.3, 3710, 52, -2)
    frame_card(c, '#cfeaf5', 67, inner)


def c_gap(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        knob(c, 800, 560, 1.4); hand(c, 440, 600, 1.5)
        line_(c, [(560, 700), (680, 700)], 8, INK); line_(c, [(560, 680), (560, 720)], 8, INK); line_(c, [(680, 680), (680, 720)], 8, INK)
        st_(c, 'a small gap of air', 600, 820, age - 0.5, 3720, 52, -2, CREAM, TERRA)
    frame_card(c, '#cfeaf5', 68, inner)


def c_insul(c, t, age):
    def inner():
        card_bg(c, '#e8e8ef')
        sheet(c, rect(330, 440, 750, 800, 3, 3730), '#c9d2dc', 8)
        st_(c, 'AIR = insulator', 540, 340, age - 0.3, 3731, 60, -2, CREAM, '#31456b')
        k = ease_out(clamp((age - 1.3) / 0.35))
        if k > 0: line_(c, [(300, 620), (400 + 140 * k, 560), (540, 640), (640, 560 + 60 * k), (780, 620)], 12, '#e9a23a')
        st_(c, 'strong charge forces a path', 540, 900, age - 1.4, 3732, 46, 2)
    frame_card(c, '#e8e8ef', 69, inner)


def c_spark(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        knob(c, 790, 560, 1.4); hand(c, 380, 600, 1.5)
        bolt(c, 590, 610, 1.1 + 0.1 * math.sin(t * 30), '#f4d86b', 3740)
        burst(c, 540, 380, 'SNAP!', 80, ease_back(clamp((t - POP) / 0.25), 2.4), seed=3741)
    frame_card(c, '#2b2a3a', 70, inner)


def c_volts(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        h = 520 * ease_out(clamp((age - 0.3) / 1.0))
        sheet(c, rect(440, 900 - h, 640, 900, 3, 3750), '#d9573a', 9)
        text(c, 'your body', 540, 945, 42, INK)
        st_(c, 'about 20,000 volts', 540, 340, age - 0.3, 3751, 56, -2, CREAM, TERRA)
    frame_card(c, '#cfeaf5', 71, inner)


def c_outlet(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet(c, rect(300, 380, 400, 900, 3, 3760), '#d9573a', 9)
        sheet(c, rect(660, 896 - 3, 760, 900, 1, 3761), '#3d5a80', 5)
        text(c, 'you', 350, 945, 42, INK); text(c, 'outlet', 710, 945, 42, INK)
        st_(c, 'outlet: around 100 V', 650, 800, age - 0.5, 3762, 46, -2, CREAM, '#31456b')
        text(c, '(not to scale)', 540, 340, 36, INK)
    frame_card(c, '#cfeaf5', 72, inner)


def c_inch(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        sheet(c, rect(300, 560, 780, 620, 3, 3770), '#f4ecd9', 8)
        for i in range(13): line_(c, [(320 + i * 36, 560), (320 + i * 36, 585 if i % 2 else 600)], 4, INK)
        bolt(c, 540, 430, 0.9, '#f4d86b', 3771)
        st_(c, 'about an inch', 540, 720, age - 0.4, 3772, 60, -2, CREAM, TERRA)
        st_(c, 'air flashes into plasma', 540, 900, age - 1.2, 3773, 48, 2)
    frame_card(c, '#2b2a3a', 73, inner)


def c_dry(c, t, age):
    def inner():
        card_bg(c, '#c8d9e8')
        person_(c, 540, 600, 1.2)
        for i in range(12): minus(c, 540 + ((i * 47) % 120 - 60) * 1.2, 600 + (i * 53) % 260 - 130, 12)
        for i in range(8):
            a = 0.8 * i; dot_(c, 540 + math.cos(a) * 330, 600 + math.sin(a) * 330 * 0.9, 10, '#ffffff')
        st_(c, 'winter: DRY air', 540, 340, age - 0.3, 3780, 56, -2)
        st_(c, 'charge cannot leak away', 540, 940, age - 1.0, 3781, 46, 2, CREAM, TERRA)
    frame_card(c, '#c8d9e8', 74, inner)


def c_heater(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(330, 560, 750, 800, 3, 3790), '#b9503c', 9)
        for i in range(5): line_(c, [(380 + i * 80, 600), (380 + i * 80, 760)], 14, '#e9a23a')
        for i in range(4):
            k = (t * 0.5 + i * 0.25) % 1.0
            line_(c, [(400 + i * 90, 530 - 150 * k), (420 + i * 90, 500 - 150 * k)], 8, '#e9a23a')
        st_(c, 'heat adds no water', 540, 340, age - 0.3, 3791, 56, -2)
        st_(c, 'even drier', 540, 920, age - 1.2, 3792, 56, 2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 75, inner)


def c_outro(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        person_(c, 540, 580, 1.0)
        for i in range(10):
            k = clamp((age - 0.4 - i * 0.12) / 1.2)
            dot_(c, 560 + (i * 41) % 200 - 100 + 150 * k, 760 - 380 * k, 10 * (1 - k * 0.5), '#7ea0c4')
        st_(c, 'humid day: no zap', 540, 340, age - 0.3, 3800, 56, -2)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=3801)
    frame_card(c, '#cfeaf5', 76, inner)


_F = [c_hook, c_rub, c_jump, c_shoes, c_spread, c_loaded, c_metal, c_gap, c_insul, c_spark, c_volts, c_outlet, c_inch, c_dry, c_heater, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[1], S[5] - 0.1, 1), (S[5], S[9] - 0.1, 2)]
METER_SPAN, METER_LABEL = (S[3], S[9] - 0.1), 'charge'
METER_KEYS = [(0.0, 0.05), (S[3], 0.1), (S[5], 0.8), (S[8], 0.95)]
WASHES = [(S[5], S[6] - 0.15, '#3d5a80'), (S[9], S[10] - 0.15, '#b9503c'), (S[13], S[14] - 0.15, '#2f6f6a')]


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
    hook_title(c, t, ('WHY DOORKNOBS', 'ZAP YOU'), at(0, 0.55) - 0.2)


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

