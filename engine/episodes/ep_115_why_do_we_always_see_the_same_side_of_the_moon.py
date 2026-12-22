"""Look v3 (paper collage): Why do we always see the same side of the Moon?

python3 engine/episodes/ep_115_why_do_we_always_see_the_same_side_of_the_moon.py <out_dir> stills|video

Facts checked 2026-12-22:
- Moon spins once per orbit, so it never turns its back to us ("like a dancer circling but always facing its partner"); synchronous tidal locking; all large moons of the solar system are locked.
  https://science.nasa.gov/moon/tidal-locking/
- Mechanism: Earth's gravity pulling on the Moon's tidal bulges made a torque that slowed its spin over millions of years; energy lost as heat.
  https://www.astronomy.com/science/why-does-the-same-side-of-the-moon-always-face-earth/
- Moon drifts away about 4 cm (1.5 in) per year; Pluto and Charon are locked to each other; in ~50 billion years Earth could lock too (if the Sun lasted).
- Not claimed: libration, the 27-day number, "dark side" claims.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_We_Always_See_The_Same_Side_Of_The_Moon'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'Every night, the Moon shows us the same face. Why does it never turn?',
    'Here is the twist: it does turn. It spins once on its axis.',
    'But it takes exactly as long to spin once as it does to circle Earth once.',
    'So it never turns its back to us, like a dancer circling a partner.',
    'This is called tidal locking.',
    "It began because Earth's gravity stretches the Moon, just a little, into bulges.",
    'Back then, the Moon spun faster, and its bulges got carried slightly ahead.',
    'Earth kept pulling those bulges back, like a brake on the spin.',
    'Energy was lost as heat, and the spin slowed down.',
    'Until a bulge pointed at Earth for good, and the spin matched the orbit.',
    "And it's not just our Moon. All the large moons in the solar system are locked to their planets.",
    'Pluto and its moon Charon are even locked to each other.',
    "Here's the wild part: the Moon is drifting away from us, about four centimeters every year.",
    'In roughly fifty billion years, Earth could become locked to the Moon too, if the Sun lasted that long.',
    'Then only one half of Earth would ever see the Moon.',
    'For now, the far side stays hidden from us. Follow for more science, explained simply.',
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(4, 0.2)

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
(S[12], 'pointup', 'wow', F), (at(12, 0.6), 'open', 'neutral', F),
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


def earth_(c, x, y, r, seed=4000):
    sheet(c, oval(x, y, r, r, 1.2, seed, 36), '#4a86b8', 8)
    sheet(c, jag([(x - r * .5, y - r * .3), (x - r * .1, y - r * .65), (x + r * .3, y - r * .25), (x - r * .1, y + r * .15)], 1, 14, seed + 1), '#6aa05a', 4)
    sheet(c, jag([(x + r * .2, y + r * .3), (x + r * .6, y + r * .1), (x + r * .5, y + r * .6)], 1, 14, seed + 2), '#6aa05a', 4)


def moon_(c, x, y, r, mark=None, seed=4100):
    sheet(c, oval(x, y, r, r, 1.2, seed, 36), '#d8d4c8', 8)
    for dx, dy, rr in ((-.3, -.25, .2), (.25, .1, .25), (-.1, .4, .15)):
        sheet(c, oval(x + dx * r, y + dy * r, rr * r, rr * r, 1, seed + 3, 24), '#b9b4a6', 3)
    if mark is not None: dot_(c, x + math.cos(mark) * r * 0.72, y + math.sin(mark) * r * 0.72, r * 0.2, TERRA)


def prop(c):
    moon_(c, 0, -90, 70, math.pi)


def orbit(c, age, label, lab2=None, rate=0.9):
    earth_(c, 540, 640, 85)
    c.drawCircle(540, 640, 250, P(color=col('#8aa0c8', 170), stroke=5))
    a = age * rate - 1.2
    mx, my = 540 + 250 * math.cos(a), 640 + 250 * math.sin(a)
    if lab2: line_(c, [(mx, my), (540, 640)], 4, '#f4ecd9')
    moon_(c, mx, my, 62, a + math.pi)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 600, 1.9)
        space(c, 1); moon_(c, 540, 620, 235, math.pi * 1.05)
        st_(c, 'same face. always.', 540, 920, age - 0.9, 4001, 56, -2, CREAM, TERRA)
    frame_card(c, SP, 61, inner)


def c_spin(c, t, age):
    def inner():
        space(c, 2); moon_(c, 540, 640, 200, age * 2.6)
        st_(c, 'it does spin', 540, 350, age - 0.3, 4002, 62, -2, CREAM, TERRA)
        st_(c, 'one turn on its axis', 540, 940, age - 0.9, 4003, 46, 2)
    frame_card(c, SP, 62, inner)


def c_orbit(c, t, age):
    def inner():
        space(c, 3); orbit(c, age, '')
        st_(c, 'one spin = one lap', 540, 340, age - 0.3, 4004, 56, -2)
    frame_card(c, SP, 63, inner)


def c_dancer(c, t, age):
    def inner():
        space(c, 4); orbit(c, age + 1.0, '', True)
        st_(c, 'never turns its back', 540, 340, age - 0.3, 4005, 52, -2, CREAM, TERRA)
    frame_card(c, SP, 64, inner)


def c_lock(c, t, age):
    def inner():
        space(c, 5); earth_(c, 330, 760, 70); moon_(c, 700, 600, 70, math.pi)
        burst(c, 540, 400, 'TIDAL LOCKING', 62, ease_back(clamp((t - POP) / 0.25), 2.4), seed=4006)
    frame_card(c, SP, 65, inner)


def stretched(c, x, y, rx, ry, rot, seed=4200):
    c.save(); c.translate(x, y); c.rotate(rot)
    sheet(c, oval(0, 0, rx, ry, 1.2, seed, 40), '#d8d4c8', 8)
    for dx, dy, rr in ((-.3, -.25, .14), (.2, .1, .18), (-.1, .45, .1)):
        sheet(c, oval(dx * rx, dy * ry, rr * ry, rr * ry, 1, seed + 3, 24), '#b9b4a6', 3)
    c.restore()


def c_bulge(c, t, age):
    def inner():
        space(c, 6); earth_(c, 270, 650, 100); stretched(c, 700, 650, 220, 150, 0)
        for i in range(3): line_(c, [(430 + i * 20, 650 - 25 + i * 25), (500 + i * 20, 650 - 25 + i * 25)], 8, '#f4ecd9')
        st_(c, 'gravity stretches it', 540, 360, age - 0.3, 4007, 54, -2)
        st_(c, 'two bulges', 700, 900, age - 1.0, 4008, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 66, inner)


def c_ahead(c, t, age):
    def inner():
        space(c, 7); earth_(c, 270, 650, 100)
        stretched(c, 700, 650, 220, 150, -0.5 + 0.2 * math.sin(age * 4))
        line_(c, [(380, 650), (520, 650)], 5, '#8aa0c8')
        st_(c, 'spinning fast', 540, 360, age - 0.3, 4009, 54, -2)
        st_(c, 'bulge carried ahead', 600, 930, age - 1.0, 4010, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 67, inner)


def c_pull(c, t, age):
    def inner():
        space(c, 8); earth_(c, 270, 650, 100)
        stretched(c, 700, 650, 220, 150, -0.5)
        k = ease_out(clamp((age - 0.4) / 0.5))
        arrow(c, 560, 580, math.pi * 0.95 + 0.0, 1.1 * k, TERRA, 4011)
        st_(c, 'Earth pulls it back', 540, 360, age - 0.3, 4012, 54, -2)
        st_(c, 'a brake on the spin', 600, 930, age - 1.0, 4013, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 68, inner)


def c_heat(c, t, age):
    def inner():
        space(c, 9); moon_(c, 540, 700, 170, age * 1.6 * max(0.2, 1 - age * 0.3))
        for i in range(5):
            k = (t * 0.6 + i * 0.2) % 1.0
            wavy(c, 380 + i * 80, 380 + i * 80, 500 - 120 * k, 0, 1, '#e9a23a', 10)
            c.drawCircle(380 + i * 80, 500 - 140 * k, 12 * (1 - k), P(color=col('#e9a23a')))
        st_(c, 'lost as heat', 540, 350, age - 0.3, 4014, 58, -2, CREAM, TERRA)
        st_(c, 'spin slows down', 540, 940, age - 1.0, 4015, 48, 2)
    frame_card(c, SP, 69, inner)


def c_matched(c, t, age):
    def inner():
        space(c, 10); earth_(c, 270, 650, 100); stretched(c, 700, 650, 220, 150, 0)
        checkmark(c, 540, 430, 1.4, age - 0.5)
        st_(c, 'bulge faces Earth', 540, 900, age - 0.3, 4016, 56, -2, CREAM, '#2f6f6a')
    frame_card(c, SP, 70, inner)


def c_all(c, t, age):
    def inner():
        space(c, 11)
        sheet(c, oval(340, 560, 130, 130, 1.2, 4300, 36), '#d99a5b', 8); sheet(c, oval(340, 560, 130, 28, 1.2, 4301, 30), '#b9763a', 0)
        sheet(c, oval(700, 640, 90, 90, 1.2, 4302, 36), '#e6cf9a', 8)
        c.drawOval(skia.Rect(570, 612, 830, 668), P(color=col('#c9b27a'), stroke=7))
        for (x, y, r) in ((560, 400, 34), (520, 640, 26), (640, 880, 30), (860, 760, 24)): moon_(c, x, y, r, math.pi)
        st_(c, 'all large moons', 540, 330, age - 0.3, 4017, 56, -2)
        st_(c, 'locked to their planets', 540, 940, age - 1.0, 4018, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 71, inner)


def c_pluto(c, t, age):
    def inner():
        space(c, 12)
        a = age * 0.9
        cx, cy = 540, 640
        px, py = cx - 90 * math.cos(a), cy - 90 * math.sin(a); qx, qy = cx + 190 * math.cos(a), cy + 190 * math.sin(a)
        line_(c, [(px, py), (qx, qy)], 5, '#f4ecd9')
        sheet(c, oval(px, py, 110, 110, 1.2, 4400, 36), '#c9a98a', 8); dot_(c, px + 70 * math.cos(a), py + 70 * math.sin(a), 20, TERRA)
        sheet(c, oval(qx, qy, 60, 60, 1.2, 4401, 36), '#a9a9b5', 8); dot_(c, qx - 38 * math.cos(a), qy - 38 * math.sin(a), 12, TERRA)
        st_(c, 'Pluto + Charon', 540, 340, age - 0.3, 4019, 58, -2)
        st_(c, 'locked to each other', 540, 940, age - 1.0, 4020, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 72, inner)


def c_drift(c, t, age):
    def inner():
        space(c, 13); earth_(c, 280, 640, 110)
        mx = 520 + 140 * ease_in_out(clamp(age / 3.5)); moon_(c, mx, 640, 56, math.pi)
        arrow(c, mx + 130, 640, 0, 0.8, TERRA, 4021)
        st_(c, 'drifting away', 540, 360, age - 0.3, 4022, 58, -2)
        st_(c, '4 cm every year', 600, 900, age - 0.9, 4023, 60, 2, CREAM, TERRA)
    frame_card(c, SP, 73, inner)


def c_billion(c, t, age):
    def inner():
        space(c, 14)
        sheet(c, rect(230, 600, 850, 650, 2, 4500), '#f4ecd9', 6)
        text(c, 'today', 260, 720, 42, CREAM); text(c, '+50 billion years', 720, 720, 42, CREAM)
        k = ease_in_out(clamp((age - 0.3) / 1.4))
        sun_(c, 250 + 560 * k, 590, 34)
        st_(c, 'Earth could lock too', 540, 380, age - 0.3, 4024, 56, -2)
        st_(c, 'if the Sun lasted', 540, 900, age - 1.5, 4025, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 74, inner)


def c_half(c, t, age):
    def inner():
        space(c, 15)
        earth_(c, 540, 640, 200)
        p = skia.Path(); p.addCircle(540, 640, 205); c.save(); c.clipPath(p)
        c.drawRect(skia.Rect(540, 420, 760, 860), P(color=col('#1b2340', 215))); c.restore()
        moon_(c, 215, 640, 50, 0)
        st_(c, 'one half sees the Moon', 540, 340, age - 0.3, 4026, 50, -2)
        st_(c, 'the other half never does', 540, 940, age - 1.1, 4027, 46, 2, CREAM, TERRA)
    frame_card(c, SP, 75, inner)


def c_outro(c, t, age):
    def inner():
        space(c, 16); earth_(c, 340, 660, 110); moon_(c, 720, 560, 70, math.pi)
        st_(c, 'far side: hidden', 540, 340, age - 0.3, 4028, 56, -2)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=4029)
    frame_card(c, SP, 76, inner)


_F = [c_hook, c_spin, c_orbit, c_dancer, c_lock, c_bulge, c_ahead, c_pull, c_heat, c_matched, c_all, c_pluto, c_drift, c_billion, c_half, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[5], S[10] - 0.1, 1)]
METER_SPAN, METER_LABEL = (S[6], S[10] - 0.1), 'spin'
METER_KEYS = [(S[6], 0.9), (S[8], 0.5), (S[9], 0.08)]
WASHES = [(S[5], S[6] - 0.15, '#3d5a80'), (S[9], S[10] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#b9503c')]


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
    hook_title(c, t, ('WHY THE MOON', 'NEVER TURNS'), at(0, 0.55) - 0.2)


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
