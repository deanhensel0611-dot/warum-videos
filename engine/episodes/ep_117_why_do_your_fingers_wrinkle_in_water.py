"""Look v3 (paper collage): Why do your fingers wrinkle in water?

python3 engine/episodes/ep_117_why_do_your_fingers_wrinkle_in_water.py <out_dir> stills|video

Facts checked 2026-12-22:
- Old swelling idea is out; wrinkling comes with vasoconstriction driven by the sympathetic nerves; fingers with damaged nerves stay smooth (1936 polio cases; PBS: severed nerves, no pruning).
  https://www.popsci.com/science/why-do-fingers-wrinkle-in-water/  https://www.pbs.org/newshour/science/wrinkled-when-wet-accidental-or-adaptive
- Long soak lets water into skin and dilutes salt; nerves signal the brain; vessels narrow and pull skin in; same wrinkle pattern each time (small 2025 study, 3 people), folds follow vessel paths.
  https://www.sciencenews.org/article/wet-fingers-pruney-wrinkle-shrivel-same
- Grip hypothesis: a 2021 study found wrinkled fingers handled wet objects more easily (PopSci); older sources call it unproven -> said "still debated".
- Not claimed: how long it takes, toes.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_Your_Fingers_Wrinkle_In_Water'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'Soak in the bath for a while, and your fingertips turn into raisins. Why?',
    'For a long time, people blamed the skin soaking up water and swelling.',
    'But that idea does not hold up.',
    'The real story starts with your nerves.',
    'A long soak lets water into your skin, and waters down the salt in it.',
    'Your nerves pick that up and tell your brain.',
    'Your body responds by narrowing the tiny blood vessels in your fingertips.',
    'The tissue underneath shrinks, and the skin on top has nowhere to go but to buckle.',
    'Think of a balloon losing air: the skin crinkles as what is underneath shrinks.',
    'Proof comes from nerve damage. When the nerve to a finger is cut, that finger stays smooth in water.',
    "Here's the wild part: in a small study in 2025, the wrinkles formed in the same pattern every time.",
    'The folds follow the paths of your blood vessels.',
    'So why does your body do this? One idea is grip.',
    'In one study, wrinkled fingers handled wet objects more easily than smooth ones.',
    'Scientists still debate how much it really helps.',
    'Either way, your nervous system makes the wrinkles, not soggy skin. Follow for more science, explained simply.',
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


SKIN = '#d9a77f'
BATH = '#bfe0ee'

def finger_(c, x, y, wr=0.0, s=1.0, seed=4800, lines=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, rect(-60, 0, 60, 330, 4, seed), SKIN, 7)
    sheet(c, oval(0, 0, 60, 62, 1.5, seed + 1, 30), SKIN, 0)
    if lines and wr > 0:
        for i in range(5):
            yy = -20 + i * 26
            pts = [(-40 + j * 20, yy + wr * 9 * math.sin(j * 1.6 + i)) for j in range(5)]
            line_(c, pts, 5, '#a8704c')
    c.restore()


def brain_(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 90, 70, 2, 4900, 30), '#e9a5b4', 7)
    line_(c, [(-40, -10), (-10, -30), (20, -10), (45, -25)], 6, '#c9788d'); line_(c, [(-50, 20), (-10, 5), (30, 25)], 6, '#c9788d')
    c.restore()


def prop(c):
    sheet(c, oval(0, -60, 55, 45, 1.2, 4910, 28), '#f4d86b', 6); sheet(c, oval(-20, -105, 30, 28, 1.2, 4911, 24), '#f4d86b', 0)
    sheet(c, jag([(-48, -112), (-80, -102), (-48, -96)], 1, 10, 4912), '#e9902a', 0); dot_(c, -26, -112, 5, INK)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 560, 1.8)
        card_bg(c, BATH)
        finger_(c, 540, 460, 0.6 + 0.5 * ease_out(clamp(age / 1.0)), 1.5)
        st_(c, 'fingers or raisins?', 540, 920, age - 0.9, 4801, 56, -2, CREAM, TERRA)
    frame_card(c, BATH, 61, inner)


def c_swell(c, t, age):
    def inner():
        card_bg(c, BATH)
        sheet(c, rect(160, 760, 920, 960, 2, 4810), '#7fb4d6', 0)
        finger_(c, 540, 480, 0, 1.0 + 0.12 * math.sin(age * 3))
        for i in range(8): dot_(c, 250 + i * 80, 780 + 20 * math.sin(age * 3 + i), 10, '#dbeef7')
        st_(c, 'old idea: it swells', 540, 340, age - 0.3, 4811, 54, -2)
    frame_card(c, BATH, 62, inner)


def c_nope(c, t, age):
    def inner():
        card_bg(c, BATH)
        sheet(c, rect(160, 760, 920, 960, 2, 4820), '#7fb4d6', 0)
        finger_(c, 540, 480, 0, 1.0)
        cross(c, 540, 560, 150, age - 0.3)
        st_(c, 'does not hold up', 540, 340, age - 0.3, 4821, 58, -2, CREAM, TERRA)
    frame_card(c, BATH, 63, inner)


def c_nerves(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        brain_(c, 540, 400, 1.2); finger_(c, 540, 560, 0, 0.8)
        line_(c, [(540, 470), (540, 560)], 8, '#e9c46a')
        st_(c, 'it starts in your nerves', 540, 940, age - 0.3, 4831, 52, -2, CREAM, TERRA)
        burst(c, 760, 360, 'NERVES', 50, ease_back(clamp((t - POP) / 0.25), 2.4), seed=4832)
    frame_card(c, '#d9c8e0', 64, inner)


def c_salt(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(200, 560, 880, 820, 3, 4840), SKIN, 7)
        for i in range(9): dot_(c, 260 + (i * 71) % 560, 620 + (i * 43) % 160, 9, '#f4f0e8')
        for i in range(6):
            k = clamp((age - 0.3 - i * 0.12) / 0.9)
            dot_(c, 260 + i * 100, 420 + 260 * k, 14, '#4a86b8')
        st_(c, 'water dilutes the salt', 540, 340, age - 0.3, 4841, 52, -2)
    frame_card(c, '#f2ddc4', 65, inner)


def c_tell(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        brain_(c, 540, 350, 1.1); finger_(c, 540, 560, 0, 0.8)
        for i in range(4):
            k = (age * 0.8 + i * 0.25) % 1.0
            dot_(c, 540, 560 - 170 * k, 13, '#e9a23a')
        st_(c, 'nerves tell the brain', 540, 940, age - 0.3, 4851, 52, -2, CREAM, TERRA)
    frame_card(c, '#d9c8e0', 66, inner)


def c_vessel(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        k = ease_in_out(clamp((age - 0.4) / 1.5))
        sheet(c, rect(160, 520, 920, 840, 3, 4860), SKIN, 7)
        h = lerp(70, 18, k)
        sheet(c, rect(180, 680 - h / 2, 900, 680 + h / 2, 2, 4861), '#b9373a', 4)
        st_(c, 'blood vessels narrow', 540, 360, age - 0.3, 4862, 54, -2, CREAM, TERRA)
        st_(c, 'in your fingertips', 540, 930, age - 1.0, 4863, 46, 2)
    frame_card(c, '#f2ddc4', 67, inner)


def c_buckle(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        k = ease_in_out(clamp((age - 0.4) / 1.6))
        w = lerp(600, 440, k)
        sheet(c, rect(540 - w / 2, 640, 540 + w / 2, 820, 3, 4870), '#e9a5b4', 6)
        pts = [(180 + i * 40, 620 + k * 28 * math.sin(i * 1.4)) for i in range(19)]
        line_(c, pts, 22, '#c98d63')
        st_(c, 'inside shrinks', 540, 360, age - 0.3, 4871, 54, -2)
        st_(c, 'skin buckles', 540, 930, age - 1.2, 4872, 56, 2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 68, inner)


def c_balloon(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        k = ease_in_out(clamp((age - 0.3) / 2.0))
        r = lerp(190, 110, k)
        pts = [(540 + (r + k * 7 * math.sin(i * 0.9)) * math.cos(i / 36 * 6.283), 620 + (r * 1.15 + k * 7 * math.sin(i * 0.9)) * math.sin(i / 36 * 6.283)) for i in range(36)]
        sheet(c, jag(pts, 1.2, 40, 4880), '#d9573a', 8)
        line_(c, [(540, 620 + r * 1.15), (520, 880)], 5, INK)
        st_(c, 'like a balloon losing air', 540, 340, age - 0.3, 4881, 50, -2)
    frame_card(c, '#cfeaf5', 69, inner)


def c_cut(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        brain_(c, 540, 330, 1.0); finger_(c, 540, 560, 0, 0.8)
        line_(c, [(540, 410), (540, 470)], 8, '#e9c46a'); line_(c, [(540, 500), (540, 560)], 8, '#e9c46a')
        cross(c, 540, 485, 28, age - 0.5)
        st_(c, 'nerve cut = smooth finger', 540, 940, age - 0.3, 4891, 50, -2, CREAM, TERRA)
    frame_card(c, '#d9c8e0', 70, inner)


def c_same(c, t, age):
    def inner():
        card_bg(c, BATH)
        finger_(c, 360, 460, 1.0, 1.0, 4900); finger_(c, 720, 460, 1.0, 1.0, 4900)
        text(c, 'day 1', 360, 860, 46, INK); text(c, 'day 2', 720, 860, 46, INK)
        st_(c, 'same pattern each time', 540, 340, age - 0.3, 4901, 50, -2, CREAM, TERRA)
        burst(c, 540, 620, '=', 90, ease_back(clamp((t - at(10, 0.3)) / 0.25), 2.4), TERRA, 4902)
    frame_card(c, BATH, 71, inner)


def c_follow(c, t, age):
    def inner():
        card_bg(c, BATH)
        finger_(c, 540, 460, 1.0, 1.3, 4910)
        for i in range(5): line_(c, [(430 + i * 5, 470 + i * 26), (650 - i * 5, 470 + i * 26)], 8, '#b9373a')
        st_(c, 'folds follow vessels', 540, 340, age - 0.3, 4911, 52, -2)
    frame_card(c, BATH, 72, inner)


def c_grip(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        sheet(c, rect(470, 460, 610, 880, 4, 4920), '#4a86b8', 8); sheet(c, rect(500, 400, 580, 470, 3, 4921), '#c9ced6', 5)
        for i in range(8): dot_(c, 480 + (i * 37) % 120, 520 + (i * 53) % 340, 8, '#dbeef7')
        finger_(c, 400, 560, 1.0, 0.6, 4922)
        st_(c, 'grip when wet?', 540, 340, age - 0.3, 4923, 58, -2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 73, inner)


def c_study(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        sheet(c, oval(540, 650, 130, 80, 2, 4930, 28), '#7fb4d6', 8)
        for i in range(6): dot_(c, 450 + i * 36, 620 + (i % 2) * 40, 8, '#dbeef7')
        finger_(c, 380, 760, 1.0, 0.6, 4931); finger_(c, 700, 760, 0, 0.6, 4932)
        text(c, 'wrinkled', 380, 560, 40, INK); text(c, 'smooth', 700, 560, 40, INK)
        st_(c, 'wet object: easier', 540, 340, age - 0.3, 4933, 54, -2)
        st_(c, 'with wrinkles (one study)', 540, 940, age - 1.0, 4934, 44, 2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 74, inner)


def c_debate(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        k = ease_back(clamp((age - 0.3) / 0.4), 2.2)
        c.save(); c.translate(540, 620); c.scale(k, k); text(c, '?', 0, 120, 360, INK); c.restore()
        st_(c, 'still debated', 540, 340, age - 0.3, 4941, 62, -2, CREAM, TERRA)
    frame_card(c, '#d9c8e0', 75, inner)


def c_outro(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        brain_(c, 540, 360, 1.1); finger_(c, 540, 540, 1.0, 0.8, 4950)
        line_(c, [(540, 430), (540, 540)], 8, '#e9c46a')
        st_(c, 'your nervous system does it', 540, 340, age - 0.3, 4951, 48, -2)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=4952)
    frame_card(c, '#d9c8e0', 76, inner)


_F = [c_hook, c_swell, c_nope, c_nerves, c_salt, c_tell, c_vessel, c_buckle, c_balloon, c_cut, c_same, c_follow, c_grip, c_study, c_debate, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[4], S[8] - 0.1, 1)]
METER_SPAN, METER_LABEL = (S[5], S[9] - 0.1), 'blood flow'
METER_KEYS = [(S[5], 0.9), (S[6], 0.85), (at(6, 0.7), 0.25)]
WASHES = [(S[2], S[3] - 0.15, '#b9503c'), (S[9], S[10] - 0.15, '#2f6f6a'), (S[14], S[15] - 0.15, '#3d5a80')]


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
    hook_title(c, t, ('WHY FINGERS', 'TURN WRINKLY'), at(0, 0.55) - 0.2)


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
