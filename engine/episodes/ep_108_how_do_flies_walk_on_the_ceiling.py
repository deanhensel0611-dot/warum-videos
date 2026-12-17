"""Look v3 (paper collage): How do flies walk on the ceiling?

python3 engine/episodes/ep_108_how_do_flies_walk_on_the_ceiling.py <out_dir> stills|video

Facts checked 2026-12-17:
- Each foot has two claws and adhesive pads (pulvilli, two per foot in flies) covered in tiny hairs (setae) with flat, spatula tips.
  https://www.livescience.com/10536-flies-walk-ceilings.html  https://en.wikipedia.org/wiki/Pulvilli
- Pads secrete an oily fluid; capillary adhesion plus molecular (van der Waals) forces; no suction cups.
  https://www.naturalhistorymag.com/biomechanics/172099/shoe-fly
  https://www.scientificamerican.com/article/how-do-flies-and-other-in/
- Footprints of that fluid stay on glass. https://pmc.ncbi.nlm.nih.gov/articles/PMC1691860
- Feet come off by pushing, twisting or peeling; on a ceiling four feet stay attached at any time.
  https://www.naturalhistorymag.com/biomechanics/172099/shoe-fly
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve
from look import tube

from look import tube

FPS = 30
TITLE = 'How_Do_Flies_Walk_On_The_Ceiling'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "A fly can stroll upside down across your ceiling. So why doesn't it fall?",
    'Its secret is not suction cups, and it is not dried glue.',
    'Look at the tip of one leg. There are two tiny claws.',
    'On rough paint or wood, those claws hook into little bumps.',
    'But smooth glass gives a claw nothing to grab.',
    'So under the claws sit two soft pads.',
    'Each pad is covered in a carpet of very fine hairs.',
    'The hair tips are flat, so they get extremely close to the surface.',
    'The pads also ooze an oily liquid that helps them cling.',
    'It works a bit like wet paper sticking to a window.',
    "Here's the wild part: a fly can leave oily footprints on glass.",
    'But sticking is only half the job. It also has to let go.',
    'So it twists or peels each foot off, much like a sticky note.',
    'On a ceiling, four of its six feet stay attached while the others step.',
    'And a fly weighs almost nothing, so that grip is plenty.',
    'So remember: claws for rough spots, and hairy, oily pads for smooth ones.',
    'Next time a fly sits above you, think about its feet. Follow for more.',
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(12, 0.35)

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
    (0.0, 'rest', 'neutral', UP), (S[0] + 0.1, 'pointup', 'wow', UP), (at(0, 0.62), 'think', 'think', UP),
    (S[1], 'open', 'neutral', F), (at(1, 0.55), 'stop', 'neutral', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'smile', F),
    (S[3], 'pointup', 'neutral', F), (at(3, 0.55), 'point', 'smile', UP),
    (S[4], 'shrug', 'think', F), (at(4, 0.55), 'open', 'wince', F),
    (S[5], 'pointup', 'smile', UP),
    (S[6], 'point', 'neutral', UP), (at(6, 0.6), 'open', 'wow', F),
    (S[7], 'pointup', 'neutral', F), (at(7, 0.55), 'think', 'think', UP),
    (S[8], 'point', 'neutral', UP), (at(8, 0.6), 'open', 'smile', F),
    (S[9], 'open', 'smile', F), (at(9, 0.55), 'pointup', 'neutral', UP),
    (S[10], 'wow', 'wow', F), (at(10, 0.6), 'point', 'wow', UP),
    (S[11], 'pointup', 'think', F),
    (S[12], 'open', 'neutral', F), (at(12, 0.55), 'point', 'smile', UP),
    (S[13], 'pointup', 'neutral', UP), (at(13, 0.6), 'open', 'smile', F),
    (S[14], 'shrug', 'smile', F), (at(14, 0.6), 'open', 'neutral', F),
    (S[15], 'pointup', 'neutral', F), (at(15, 0.5), 'open', 'smile', F),
    (S[16], 'pointup', 'smile', UP), (at(16, 0.75), 'open', 'smile', F),
])

# layouts: presenter (x, y, scale) around (540, 1920), card (centre y, scale), caption y
LAYOUT = {'split': ((540, 1865, 1.0), (615, 1.0), 1085), 'host': ((540, 1965, 1.3), (452, 0.8), 852),
          'card': ((540, 2760, 1.0), (850, 1.2), 1440),
          'hook': ((540, 1995, 0.9), (800, 1.12), 1300)}
CUTS = [(0.0, 'hook'), (at(0, 0.62), 'split'), (S[11] - 0.1, 'host'), (S[12] - 0.1, 'split')]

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


MINT, MINT_D, ICE = '#5fae74', '#2f7a4c', '#cfeaf5'
TONGUE, TONGUE_D, NERVE = '#e58c86', '#c86a66', '#f2d36b'


def line_(c, pts, w, colr):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    q_ = P(color=col(colr), stroke=w); q_.setStrokeCap(skia.Paint.kRound_Cap); q_.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(p, q_)

# ---------------- picture parts ----------------
FLY, FLY_D, EYE, PAD, HAIR, OIL, PLASTER = '#4a4550', '#2b2730', '#a8392f', '#e9a9a0', '#b5622f', '#f2c94c', '#efe6d2'


def fly(c, x, y, s, rot, t, walk=1.0, seed=800):
    """Side view, feet at y=+115 (rot=180 hangs it from a ceiling)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def legs(colr, off, w):
        for i, (hx, fx) in enumerate(((-45, -140), (0, -15), (45, 130))):
            ph = math.sin(t * 9 * walk + i * 2.1 + off)
            fx2 = fx + 22 * ph * walk + off * 8
            line_(c, [(hx, 20), ((hx + fx2) / 2 + (fx2 - hx) * 0.2, 45 - 14 * max(0, ph) * walk), (fx2, 112 - 16 * max(0, ph) * walk)], w, colr)
            line_(c, [(fx2, 112 - 16 * max(0, ph) * walk), (fx2 + 20, 116 - 16 * max(0, ph) * walk)], w - 2, colr)
    legs('#6d6675', 2.6, 11)
    sheet(c, oval(-85, -15, 92, 58, 2, seed, 40), FLY, 10)
    for k in range(3):
        line_(c, [(-140 + k * 36, -55), (-150 + k * 36, 25)], 7, FLY_D)
    sheet(c, oval(18, -20, 62, 54, 2, seed + 1, 36), FLY_D, 8)
    sheet(c, oval(92, -22, 46, 46, 1.5, seed + 2, 32), FLY, 8)
    sheet(c, oval(106, -32, 27, 30, 1, seed + 3, 28), EYE, 5)
    line_(c, [(128, -48), (158, -70)], 7, FLY_D)
    a = -6 + math.sin(t * 3) * 3
    c.save(); c.translate(5, -55); c.rotate(a)
    wing = jag([(0, 0), (-90, -68), (-205, -74), (-245, -40), (-180, -6), (-80, 8)], 2, 22, seed + 4)
    c.drawPath(wing, P(color=col('#e8f4f8', 205))); c.drawPath(wing, P(color=col(INK, 170), stroke=4))
    line_(c, [(0, 0), (-190, -44)], 4, '#7d8a93'); c.restore()
    legs(FLY_D, 0.0, 13)
    c.restore()


def surface(c, t, glass=False, rough=False, y=390):
    colr = '#cfeaf5' if glass else PLASTER
    if rough:
        pts = [(146, 266), (934, 266), (934, y)] + [(934 - i * 52, y + (30 if i % 2 else -12)) for i in range(1, 15)] + [(146, y)]
    else:
        pts = [(146, 266), (934, 266), (934, y), (146, y)]
    sheet(c, jag(pts, 3, 26, 810), colr, 12)
    if glass:
        for x in (240, 640): line_(c, [(x, y - 25), (x + 80, 300)], 16, '#ffffff')


def foot(c, t, x=540, y=395, pads=True, hairs=True, claws=True, pad_glow=0.0, slide_=0.0, bend=0.0):
    """Tip of one leg (jointed), touching a surface at height y from below."""
    c.save(); c.translate(x + slide_, y); c.rotate(bend)
    sheet(c, tube((-230, 640), (-190, 460), (-110, 360), 108, 86, bulge=0.15), FLY, 12)
    for i, (bx, by, w, h, r) in enumerate(((-84, 300, 40, 62, 36), (-42, 228, 36, 52, 30), (-14, 168, 32, 44, 20), (-2, 118, 34, 38, 4))):
        c.save(); c.translate(bx, by); c.rotate(r)
        sheet(c, oval(0, 0, w, h, 1.5, 815 + i, 32), FLY_D if i % 2 else FLY, 8)
        line_(c, [(-w + 4, 6), (-w - 24, -14)], 6, FLY_D); line_(c, [(w - 4, 6), (w + 22, -12)], 6, FLY_D)
        c.restore()
    if claws:
        for sg in (-1, 1):  # two separate hooks: up and out, then curling back into the surface
            line_(c, [(sg * 14, 100), (sg * 96, 82), (sg * 158, 48)], 28, INK)
            line_(c, [(sg * 158, 48), (sg * 180, 18), (sg * 168, -2)], 19, INK)
            line_(c, [(sg * 168, -2), (sg * 144, -6), (sg * 132, 10)], 10, INK)
    if pads:
        for i, sg in enumerate((-1, 1)):
            p = 1 + pad_glow * 0.08 * math.sin(t * 8 + i)
            c.save(); c.translate(sg * 66, 36); c.rotate(-sg * 8); c.scale(0.9, 0.9)
            line_(c, [(-sg * 62, 62), (0, 10)], 28, FLY_D)
            sheet(c, jag([(-70 * p, -12), (-36, -28), (40, -28), (72 * p, -10), (54, 30 * p), (0, 46 * p), (-52, 30 * p)], 1.5, 18, 820 + i), PAD, 10)
            if hairs:
                for k in range(8):
                    hx = -56 + k * 16
                    line_(c, [(hx, -24), (hx, -42)], 5, HAIR)
            c.restore()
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


# ---------------- cards ----------------
def c_hook(c, t, age):
    def inner():
        closeup(c, age, 490, 530)
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#8fc3dd')))
        surface(c, t, y=420)
        fly(c, 500 + 14 * t, 535, 1.0, 180, t)
        sheet(c, rect(200, 700, 440, 964, 3, 830), '#c98d63', 10)
        sheet(c, rect(232, 732, 408, 940, 2, 831), '#f2ddc4', 4)
        sheet(c, jag([(690, 964), (720, 800), (860, 800), (890, 964)], 3, 26, 832), '#2f6f6a', 10)
        st_(c, 'upside down!', 560, 700, t - at(0, 0.3), 833, 60, -3, TERRA)
    frame_card(c, '#8fc3dd', 61, inner)


def c_nosuction(c, t, age):
    def inner():
        sheet(c, jag([(220, 640), (250, 520), (330, 470), (410, 520), (440, 640)], 2, 24, 840), '#c93a2b', 12)
        sheet(c, rect(312, 390, 348, 480, 2, 841), '#c93a2b', 6)
        sheet(c, rect(640, 480, 800, 660, 3, 842), CREAM, 12)
        sheet(c, jag([(675, 480), (720, 390), (765, 480)], 2, 20, 843), '#e0a32e', 8)
        text(c, 'GLUE', 720, 590, 54, INK)
        cross(c, 330, 540, 120, age - 0.9)
        cross(c, 720, 540, 120, t - at(1, 0.62))
        st_(c, 'suction cups', 330, 780, age - 0.4, 844, 46, -3)
        st_(c, 'dried glue', 730, 870, t - at(1, 0.55), 845, 46, 2)
    frame_card(c, '#f2ddc4', 62, inner)


def c_claws(c, t, age):
    def inner():
        surface(c, t)
        foot(c, t, 540, 400, pads=False, bend=math.sin(t * 2.2) * 2)
        label(c, '2 claws', 760, 640, 700, 420, age - 1.0, 850, 58)
        st_(c, 'tip of one leg', 640, 880, age - 0.3, 851, 50, 2)
    frame_card(c, '#2f6f6a', 63, inner)


def c_rough(c, t, age):
    def inner():
        surface(c, t, rough=True)
        k = ease_out(clamp((age - 0.3) / 1.0))
        foot(c, t, 540, lerp(520, 412, k), pads=False)
        a = ease_back(clamp((t - at(3, 0.6)) / 0.3), 2)
        if a > 0:
            for x, ang in ((300, 25), (780, 155)): arrow(c, x, 560, -ang if x < 540 else -ang, 0.8 * a, TERRA, int(x))
        st_(c, 'little bumps', 320, 700, age - 1.0, 860, 48, -3)
        st_(c, 'HOOK!', 760, 850, t - at(3, 0.62), 861, 70, 3, TERRA)
    frame_card(c, '#e9c46a', 64, inner)


def c_glass(c, t, age):
    def inner():
        surface(c, t, glass=True)
        u = clamp((age - 0.5) / 2.4)
        sl = math.sin(u * math.pi * 3) * 110
        foot(c, t, 540, 402, pads=False, slide_=sl)
        for i in range(3):
            line_(c, [(380 + sl - i * 8, 430 + i * 30), (300 + sl, 430 + i * 30)], 9, CREAM)
        st_(c, 'smooth glass', 370, 330, age - 0.2, 870, 46, -2)
        st_(c, 'nothing to GRAB', 600, 880, t - at(4, 0.55), 871, 56, -3, TERRA)
    frame_card(c, '#31456b', 65, inner)


def c_pads(c, t, age):
    def inner():
        surface(c, t, glass=True)
        foot(c, t, 540, 402, hairs=False, pad_glow=clamp((age - 0.4) / 0.4))
        label(c, 'soft pads', 750, 640, 610, 465, age - 0.6, 880, 58)
        st_(c, 'PLAN B', 330, 890, age - 1.1, 881, 62, -4, CREAM, TERRA)
    frame_card(c, '#a9c7b5', 66, inner)


def c_hairs(c, t, age):
    def inner():
        sheet(c, oval(540, 920, 380, 330, 4, 890, 60), PAD, 16)
        rnd = random.Random(5)
        for i in range(23):
            u = i / 22; a = math.pi * (1.13 + 0.74 * u)
            bx, by = 540 + math.cos(a) * 340, 920 + math.sin(a) * 300
            g = ease_back(clamp((age - 0.15 - u * 0.8) / 0.3), 1.8)
            if g <= 0: continue
            ex, ey = bx + math.cos(a) * 150 * g + math.sin(t * 3 + i) * 6, by + math.sin(a) * 150 * g
            line_(c, [(bx, by), (ex, ey)], 13, HAIR)
            sheet(c, oval(ex, ey, 20 * g, 14 * g, 0.5, 900 + i, 16), '#d8843f', 4)
        st_(c, 'fine HAIRS', 540, 340, age - 0.9, 891, 66, -2, TERRA)
        st_(c, 'one pad, up close', 540, 870, age - 1.5, 892, 50, 2)
    frame_card(c, '#cfe0e8', 67, inner)


def tips(c, t, age, oil):
    surface(c, t, glass=True, y=420)
    for i in range(5):
        x = 260 + i * 140
        k = ease_out(clamp((age - 0.2 - i * 0.1) / 0.6))
        ty = lerp(560, 434, k)
        line_(c, [(x - 60, 980), (x - 34, 700), (x, ty + 10)], 34, HAIR)
        if oil > 0:
            r = ease_back(clamp((oil - 0.1 - i * 0.12) / 0.4), 2)
            if r > 0: sheet(c, oval(x + 4, 432, 66 * r, 26 * r, 1.5, 920 + i, 28), OIL, 5)
        sheet(c, jag([(x - 58, ty - 4), (x + 62, ty - 10), (x + 22, ty + 40), (x - 24, ty + 40)], 1.5, 18, 910 + i), '#d8843f', 9)


def c_flat(c, t, age):
    def inner():
        tips(c, t, age, 0)
        label(c, 'flat tips', 360, 640, 398, 470, age - 0.8, 930, 56)
        st_(c, 'super CLOSE', 660, 870, t - at(7, 0.55), 931, 66, -3, TERRA)
    frame_card(c, '#f2ddc4', 68, inner)


def c_oil(c, t, age):
    def inner():
        tips(c, t, 5.0, age - 0.3)
        burst(c, 700, 660, 'OILY!', 76, ease_back(clamp((t - at(8, 0.45)) / 0.25), 2.4), colr='#2f6f6a', seed=940)
        st_(c, 'helps them cling', 440, 880, t - at(8, 0.7), 941, 54, -2)
    frame_card(c, '#e9c46a', 69, inner)


def c_paper(c, t, age):
    def inner():
        sheet(c, rect(230, 330, 850, 860, 3, 950), '#c98d63', 14)
        sheet(c, rect(266, 366, 814, 824, 2, 951), '#9cc9df', 6)
        for x in (340, 640): line_(c, [(x, 640), (x + 120, 420)], 16, '#e8f6fb')
        k = ease_out(clamp((age - 0.3) / 0.7))
        c.save(); c.translate(540, lerp(980, 590, k)); c.rotate(-7 + math.sin(t * 2) * 1.2)
        sheet(c, rect(-150, -170, 150, 170, 3, 952), CREAM, 16)
        for i in range(5): line_(c, [(-105, -105 + i * 52), (105, -105 + i * 52)], 9, '#b9ad99')
        c.restore()
        for i, (x, y) in enumerate(((370, 470), (720, 520), (390, 720), (690, 760), (750, 660))):
            r = ease_back(clamp((age - 1.1 - i * 0.12) / 0.3), 2)
            if r > 0: sheet(c, oval(x, y, 20 * r, 27 * r, 1, 953 + i, 20), '#3d8fc4', 4)
        st_(c, 'wet paper sticks', 540, 905, age - 1.3, 960, 54, -2)
    frame_card(c, '#d9c8e0', 70, inner)


def footprint(c, x, y, s, seed):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sg in (-1, 1):
        sheet(c, oval(sg * 26, 0, 24, 32, 1, seed + sg, 24), OIL, 3)
    c.restore()


def c_prints(c, t, age):
    def inner():
        for x in (240, 620): line_(c, [(x, 560), (x + 150, 340)], 20, '#e8f6fb')
        for i in range(7):
            k = ease_back(clamp((age - 0.4 - i * 0.22) / 0.25), 2.4)
            if k > 0: footprint(c, 240 + i * 100, 760 - i * 60 + (i % 2) * 90, k * 1.15, 970 + i * 3)
        fly(c, 250 + 80 * age, 690 - 45 * age, 0.62, -30, t, seed=990)
        st_(c, 'FOOTPRINTS', 520, 345, age - 0.8, 995, 70, -3, TERRA)
        st_(c, 'on glass', 700, 890, t - at(10, 0.7), 996, 56, 2)
    frame_card(c, '#9cc9df', 71, inner)


def c_letgo(c, t, age):
    def inner():
        surface(c, t, y=420)
        tug = math.sin(t * 14) * 7 * clamp((age - 0.8) / 0.3)
        fly(c, 540, 600 + tug, 1.45, 180, t, walk=0.0)
        st_(c, 'stuck?', 340, 860, age - 0.5, 1000, 66, -4)
        st_(c, 'LET GO!', 720, 900, t - at(11, 0.65), 1001, 70, 3, TERRA)
    frame_card(c, '#e8b7a0', 72, inner)


def c_peel(c, t, age):
    def inner():
        surface(c, t, glass=True)
        k = ease_in_out(clamp((t - at(12, 0.2)) / 0.9))
        foot(c, t, 330 + 30 * k, 402 + 90 * k, bend=-24 * k)
        c.save(); c.translate(600, 560); 
        p = ease_in_out(clamp((t - at(12, 0.6)) / 0.9))
        sheet(c, rect(0, 0, 270, 270, 3, 1010), '#f2d36b', 16)
        sheet(c, jag([(270, 270), (270 - 170 * p - 1, 270), (270 - 150 * p, 270 - 150 * p), (270, 270 - 170 * p - 1)], 1.5, 20, 1011), '#fbeaa5', 10)
        line_(c, [(36, 70), (220, 70)], 9, '#a3893a'); line_(c, [(36, 130), (190, 130)], 9, '#a3893a')
        c.restore()
        burst(c, 720, 470, 'PEEL!', 72, ease_back(clamp((t - POP) / 0.25), 2.4), seed=1012)
        st_(c, 'sticky note', 700, 900, t - at(12, 0.7), 1013, 50, 2)
    frame_card(c, '#a9c7b5', 73, inner)


def c_four(c, t, age):
    def inner():
        step = int(age / 0.8) % 3
        for sg in (-1, 1):
            for i, (hy, fx, fy) in enumerate(((500, 250, 360), (580, 300, 640), (660, 270, 870))):
                up = (i == step and sg < 0) or (i == (step + 1) % 3 and sg > 0)
                ex, ey = 540 + sg * fx, fy + (-26 if up else 0)
                line_(c, [(540 + sg * 50, hy), (540 + sg * (fx * 0.72), (hy + ey) / 2 - 30), (ex, ey)], 17, FLY_D)
                sheet(c, oval(ex, ey, 40, 40, 1.5, 1030 + i * 2 + (sg > 0), 28), CREAM if up else '#2f9c72', 8)
        for sg in (-1, 1):
            w = jag([(540 + sg * 25, 560), (540 + sg * 190, 700), (540 + sg * 150, 850), (540 + sg * 40, 760)], 2, 22, 1040 + sg)
            c.drawPath(w, P(color=col('#e8f4f8', 190))); c.drawPath(w, P(color=col(INK, 150), stroke=4))
        sheet(c, oval(540, 690, 82, 150, 2, 1043, 44), FLY, 10)
        sheet(c, oval(540, 540, 68, 72, 2, 1044, 36), FLY_D, 8)
        sheet(c, oval(540, 448, 52, 46, 1.5, 1045, 32), FLY, 8)
        for sg in (-1, 1): sheet(c, oval(540 + sg * 40, 440, 26, 32, 1, 1046 + sg, 24), EYE, 5)
        st_(c, '4 of 6 hold on', 540, 320, age - 0.6, 1050, 62, -2)
        st_(c, 'seen from below', 540, 915, age - 1.2, 1051, 42, 2)
    frame_card(c, '#f2ddc4', 74, inner)


def c_light(c, t, age):
    def inner():
        tip = math.radians(10 * ease_out(clamp((age - 0.4) / 0.8)))
        sheet(c, jag([(490, 900), (540, 640), (590, 900)], 2, 24, 1060), '#c98d63', 10)
        ax, ay = math.cos(tip) * 270, math.sin(tip) * 270
        line_(c, [(540 - ax, 640 - ay), (540 + ax, 640 + ay)], 22, INK)
        for sg in (-1, 1):
            px, py = 540 + sg * ax, 640 + sg * ay
            sheet(c, jag([(px - 120, py - 8), (px + 120, py - 8), (px + 80, py + 34), (px - 80, py + 34)], 2, 22, 1061 + sg), '#3d5a80', 9)
            if sg < 0: fly(c, px, py - 76, 0.6, 0, t, walk=0.0, seed=1065)
            else:
                sheet(c, oval(px, py - 72, 66, 62, 2, 1070, 36), TERRA, 8)
                line_(c, [(px, py - 130), (px + 20, py - 165)], 10, '#6e4a2f')
        st_(c, 'almost NOTHING', 540, 360, age - 0.9, 1072, 62, -3, TERRA)
    frame_card(c, '#cfd8c3', 75, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('rough: claws', 470, 0.4, '#3d5a80'), ('smooth: oily pads', 720, at(15, 0.55) - S[15], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5)[i]); c.scale(k, k)
            sheet(c, rect(-360, -96, 360, 96, 3, 1080 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 52, 52, 1.5, 1084 + i), colr, 6)
            text(c, str(i + 1), -280, 22, 64, CREAM); text(c, s_, 52, 21, 58, INK); c.restore()
    frame_card(c, '#33566f', 76, inner)


def c_outro(c, t, age):
    def inner():
        surface(c, t, y=400)
        fly(c, 330 + 55 * age, 558, 1.4, 180, t)
        st_(c, 'look up!', 540, 750, age - 0.5, 1090, 76, -3)
        k = ease_back(clamp((t - at(16, 0.75)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 880, 90, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=1091)
    frame_card(c, '#8fc3dd', 77, inner)


_F = [c_hook, c_nosuction, c_claws, c_rough, c_glass, c_pads, c_hairs, c_flat, c_oil, c_paper, c_prints, c_letgo, c_peel, c_four, c_light, c_recap, c_outro]
CARDS = [(0.0 if i == 0 else S[i] - 0.1, f) for i, f in enumerate(_F)]
BADGES = [(S[2], S[5] - 0.1, 1), (S[5], S[11] - 0.1, 2), (S[11], S[14] - 0.1, 3)]  # claws, pads, letting go
# colour mood at the turning points only: the glass problem, the oil, letting go
WASHES = [(S[4], S[5] - 0.15, '#b9503c'), (S[8], S[9] - 0.15, '#2f6f6a'), (S[11], S[12] - 0.15, '#3d5a80')]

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
    for a, b, n in BADGES:
        if a <= t < b:
            k = ease_back(clamp((t - a) / 0.35), 2.4)
            c.save(); c.translate(140, 190); c.scale(k, k); c.rotate(-6)
            sheet(c, oval(0, 0, 68, 68, 2, 140 + n), CREAM, 10); sheet(c, oval(0, 0, 58, 58, 2, 150 + n), TERRA, 0); text(c, str(n), 0, 22, 64, CREAM); c.restore()
    if py < 2600:
        c.save(); c.translate(px, py); c.scale(ps, ps); c.translate(-540, -1920)
        idle(c, t); st = ACT.at(t)
        presenter(c, t, st, talk(t))
        accents(c, t, st)
        c.restore()
    captions(c, t, capy)
    hook_title(c, t, ('HOW CAN FLIES', 'WALK UP THERE?'), at(0, 0.62) - 0.2)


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
    put(POP, pop(), 0.35); put(at(8, 0.45), lib.sfx('ding'), 0.14); put(at(16, 0.75), pop(), 0.22)
    put(at(16, 0.9), lib.sfx('chime'), 0.14)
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

