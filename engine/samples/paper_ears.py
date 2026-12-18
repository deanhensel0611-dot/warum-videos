"""Look v3 (paper collage) full test video: Why do your ears pop on a plane? Facts as in ep_101 (sources listed there).

python3 engine/samples/paper_ears.py <out_dir> stills|video
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_Your_Ears_Pop'  # output file name
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "Your ears pop on a plane. But what is actually popping?",
    "Behind each eardrum sits a small pocket of air.",
    "When the plane comes down, the cabin pressure rises.",
    "Now the air outside pushes harder than the air inside.",
    "So your eardrum bends inward. Sounds go muffled, and it can even hurt.",
    "Divers and people in fast lifts can feel it too.",
    "The fix is a narrow tube that runs to your throat.",
    "At its tightest, it is about as thin as a pencil lead, and it is usually closed.",
    "Swallow or yawn, and muscles pull it open. Pop! The pressure evens out.",
    "Going up is easier. The extra air usually leaks out by itself.",
    "So during landing, swallow often, or chew gum.",
    "Or pinch your nose, close your mouth, and blow very gently.",
    "With a cold, the tube can swell shut. If it keeps hurting for days, see a doctor.",
    "So remember: a pocket of air, a thin tube, and pressure that has to match.",
    "Often, one good swallow is all it takes to let the air through.",
    "So that pop is just your ear catching up with the sky. Follow for more.",
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(8, 0.60)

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
    (S[1], 'pointup', 'neutral', UP), (at(1, 0.55), 'small', 'think', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'wow', F),
    (S[3], 'open', 'neutral', F), (at(3, 0.5), 'small', 'think', F),
    (S[4], 'shrug', 'neutral', F), (at(4, 0.42), 'ears', 'wince', F),
    (S[5], 'open', 'neutral', F), (at(5, 0.55), 'shrug', 'wince', F),
    (S[6], 'pointup', 'smile', UP), (at(6, 0.55), 'point', 'neutral', SIDE),
    (S[7], 'small', 'think', F), (at(7, 0.62), 'shrug', 'neutral', F),
    (S[8], 'open', 'neutral', F), (at(8, 0.08), 'yawn', 'yawn', F), (at(8, 0.30), 'point', 'neutral', UP),
    (POP, 'wow', 'wow', F), (at(8, 0.80), 'open', 'smile', F),
    (S[9], 'point', 'neutral', UP), (at(9, 0.55), 'shrug', 'smile', F),
    (S[10], 'pointup', 'smile', F), (at(10, 0.55), 'open', 'neutral', F),
    (S[11] - 0.1, 'pinch', 'neutral', F), (at(11, 0.62), 'pinch', 'think', F), (at(11, 0.85), 'stop', 'smile', F),
    (S[12], 'shrug', 'think', F), (at(12, 0.3), 'small', 'wince', F), (at(12, 0.66), 'pointup', 'neutral', F),
    (S[13], 'pointup', 'neutral', F), (at(13, 0.5), 'small', 'think', F),
    (S[14], 'open', 'smile', F), (at(14, 0.5), 'point', 'wow', UP),
    (S[15], 'open', 'smile', F), (at(15, 0.45), 'point', 'wow', UP), (at(15, 0.78), 'wow', 'smile', F),
])

# layouts: presenter (x, y, scale) around (540, 1920), card (centre y, scale), caption y
LAYOUT = {'split': ((540, 1865, 1.0), (615, 1.0), 1085), 'host': ((540, 1950, 1.34), (460, 0.8), 815),
          'card': ((540, 2760, 1.0), (850, 1.2), 1440),
          'hook': ((540, 1995, 0.9), (800, 1.12), 1300)}  # opening only: big card under the title
CUTS = [(0.0, 'hook'), (at(0, 0.55), 'host'), (S[1], 'split'), (at(3, 0.0), 'card'), (at(4, 0.42), 'split'),
        (S[7], 'card'), (S[8], 'split'), (at(8, 0.58), 'card'), (at(8, 0.8), 'split'), (S[11] - 0.15, 'host'),
        (S[12], 'split'), (S[13], 'split'), (S[15], 'split')]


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


def cloud_(c, x, y, s, seed):
    for j, (dx, dy, r) in enumerate([(-60, 10, 46), (0, -14, 64), (66, 8, 48)]):
        sheet(c, oval(x + dx * s, y + dy * s, r * s, r * 0.66 * s, 2, seed + j), '#f4f1ea', 6, 45)


def plane(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    sheet(c, jag([(-20, -10), (-150, -200), (-80, -200), (100, -10)], 1.5, 30, 70), '#a93f2c', 8)
    sheet(c, jag([(-300, -10), (-345, -150), (-285, -150), (-200, -30)], 1.5, 30, 71), TERRA, 8)
    sheet(c, jag([(-310, -30), (170, -55), (270, -35), (320, 12), (260, 48), (-250, 42), (-310, 10)], 1.5, 34, 72), CREAM, 14)
    for i in range(9):
        sheet(c, oval(-190 + i * 44, -8, 11, 14, 0.5, 80 + i), '#3d5a80', 2, 50, False)
    sheet(c, jag([(200, -44), (262, -30), (292, 0), (214, -2)], 1, 20, 90), '#3d5a80', 3)
    sheet(c, jag([(-30, 6), (-190, 230), (-110, 232), (130, 12)], 1.5, 30, 91), TERRA, 16)
    c.restore()


def sky(c, t, col_='#8fc3dd'):
    for i, (x, y, s) in enumerate([(220, 380, 1.0), (760, 520, 0.8), (460, 830, 1.3), (900, 870, 0.9)]):
        cloud_(c, (x - t * 90 * s + 100) % 1100 - 40, y, s, 62 + i * 3)


def c_plane(c, t, age):
    def inner():
        closeup(c, age, 570, 615)  # start inside the action, then pull back
        sky(c, t)
        k = ease_out(clamp(age / 1.1))
        plane(c, lerp(600, 540, k), 610 + math.sin(t * 2) * 12, 1.0, -7)
    frame_card(c, '#8fc3dd', 61, inner)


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


def ear(c, t, bulge=0.0, open_=0.0, swollen=0.0, air_out=12, seed=101, down=False):
    """Cut-away: outer ear, canal, eardrum, air pocket, tube to the throat. bulge = eardrum pushed inward."""
    def inner():
        sheet(c, jag([(146, 330), (600, 300), (934, 380), (934, 964), (146, 964)], 6, 30, 102), '#e7b391', 10)
        sheet(c, jag([(146, 470), (250, 420), (330, 505), (270, 580), (270, 720), (330, 800), (240, 880), (146, 830)], 3, 26, 103), '#d59470', 14)
        sheet(c, jag([(175, 540), (240, 520), (250, 600), (225, 640), (235, 720), (262, 770), (210, 790), (170, 720)], 2, 22, 104), '#b97356', 6)
        sheet(c, jag([(240, 590), (530, 560), (530, 720), (240, 700)], 3, 26, 104), '#6e3440', 8)
        sheet(c, jag([(525, 515), (640, 462), (738, 520), (758, 645), (692, 748), (590, 768), (525, 705)], 3, 26, 105), '#9cc9df', 10)
        rnd = random.Random(4)
        for i in range(16):  # air inside
            x, y = rnd.uniform(590, 712), rnd.uniform(525, 700)
            sheet(c, oval(x + math.sin(t * 2.4 + i) * 9, y + math.cos(t * 1.9 + i * 2) * 9, 9, 9, 0.4, 110 + i, 16), CREAM, 3, 40, False)
        rnd = random.Random(9)
        for i in range(air_out):  # air in the ear canal
            x = 270 + (rnd.uniform(0, 220) + t * (60 + 160 * bulge)) % 220; y = rnd.uniform(595, 690)
            sheet(c, oval(x, y, 10, 10, 0.4, 170 + i, 16), '#f3d9c9', 3, 40, False)
        for i, (bx, by, lx_, ly_) in enumerate(((672, 560, 700, 590), (655, 615, 718, 640), (662, 665, 690, 690))):  # tiny bones
            px = 548 + bulge * 58
            sheet(c, tube((px if i == 0 else bx - 40, by - 6), ((bx + lx_) / 2, by - 20), (lx_, ly_), 11, 8, bulge=0.3), '#f1e4c6', 5)
        sheet(c, tube((526, 510), (532 + bulge * 118, 615), (526, 730), 13, 13, bulge=0.0), '#fbf1dc', 9)
        w = max(9, 16 + 30 * open_)
        pts = ((650, 738), (690, 850), (800, 995))
        sheet(c, tube(*pts, w + 20 + 40 * swollen, w + 26 + 46 * swollen, bulge=0.0), '#b4485a' if swollen < 0.3 else '#d8402f', 9)
        sheet(c, tube(*pts, max(4, w - 6 - 12 * swollen), max(4, w - 12 * swollen), bulge=0.0), '#4a2430' if open_ < 0.3 else '#9cc9df', 0)
        if open_ > 0.3:
            for i in range(5):
                u = (i / 5 + t * (-0.9 if down else 0.9)) % 1
                x = (1 - u) ** 2 * 800 + 2 * u * (1 - u) * 690 + u * u * 650
                y = (1 - u) ** 2 * 995 + 2 * u * (1 - u) * 850 + u * u * 738
                flip = -1 if down else 1
                sheet(c, jag([(x - 20, y + 13 * flip), (x, y - 15 * flip), (x + 20, y + 13 * flip), (x, y + 2 * flip)], 0.5, 20, 130), CREAM, 3, 60, False)
    frame_card(c, '#f2ddc4', seed, inner)


def burst(c, x, y, s_, size, k, colr=TERRA, seed=160, rot=-9):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot)
    f = skia.Font(bold, size); w = f.measureText(s_) / 2
    pts = [(math.cos(i * math.pi / 10) * (w + 70 if i % 2 == 0 else w + 22), math.sin(i * math.pi / 10) * (size * 1.35 if i % 2 == 0 else size * 0.9)) for i in range(20)]
    sheet(c, jag(pts, 2, 30, seed), colr, 14)
    text(c, s_, 0, size * 0.34, size, CREAM); c.restore()


def c_ear1(c, t, age):
    ear(c, t)
    label(c, 'eardrum', 360, 410, 530, 545, age - 0.5, 140)
    label(c, 'air pocket', 760, 420, 670, 535, age - 1.4, 141, rot=2)


def c_cabin(c, t, age):
    def inner():
        sky(c, t * 1.5, '#7fb0d6')
        k = clamp(age / 3.4)
        plane(c, lerp(350, 530, k), lerp(390, 560, k), 0.55, 16)
        sheet(c, oval(720, 780, 150, 150, 2, 180, 60), CREAM, 14)
        for i in range(9):
            a = math.radians(150 + i * 30)
            c.drawLine(720 + math.cos(a) * 108, 780 + math.sin(a) * 108, 720 + math.cos(a) * 132, 780 + math.sin(a) * 132, P(color=col(INK), stroke=8))
        a = math.radians(160 + 190 * ease_in_out(clamp((age - 1.2) / 1.8)) + math.sin(t * 9) * 2)
        sheet(c, jag([(720 + math.cos(a + 1.57) * 13, 780 + math.sin(a + 1.57) * 13), (720 + math.cos(a) * 112, 780 + math.sin(a) * 112),
                      (720 + math.cos(a - 1.57) * 13, 780 + math.sin(a - 1.57) * 13)], 0.5, 30, 181), TERRA, 5)
        sheet(c, oval(720, 780, 20, 20, 0.5, 182), INK, 3)
        strip(c, 'cabin pressure', 390, 860, 46, ease_back(clamp((age - 1.2) / 0.3)), -3, seed=183)
    frame_card(c, '#7fb0d6', 63, inner)


def c_push(c, t, age):
    ear(c, t, bulge=0.25 * ease_in_out(clamp(age / 2.0)), air_out=26, seed=107)
    for i, y in enumerate((590, 650, 715)):
        arrow(c, 415 + 22 * math.sin(t * 7 - i), y - 8, 0, 0.8, TERRA, 190 + i)
    label(c, 'more push', 330, 430, 360, 560, age - 0.3, 193)
    label(c, 'less push', 770, 420, 680, 560, age - 1.3, 194, rot=2)


def c_bend(c, t, age):
    b = 0.25 + 0.75 * ease_back(clamp(age / 0.5), 1.8)
    hurt = age - (at(4, 0.8) - at(4, 0.0))
    shake = math.sin(t * 60) * 5 * max(0, 1 - hurt * 1.6) if hurt > 0 else 0
    c.save(); c.translate(shake, 0)
    ear(c, t, bulge=b, air_out=22, seed=108)
    for i, y in enumerate((595, 700)):
        arrow(c, 430 + 18 * math.sin(t * 7 - i), y, 0, 0.75, TERRA, 196 + i)
    c.restore()
    muf = age - (at(4, 0.42) - at(4, 0.0))
    strip(c, 'muffled', 760, 420, 50, ease_back(clamp(muf / 0.3)), 4, seed=198)
    for i in range(3):  # sound waves that shrink before they reach the pocket
        r = 40 + i * 34
        a = int(255 * clamp(muf / 0.3) * (1 - i * 0.3))
        if a > 0:
            c.drawArc(skia.Rect(330 - r, 642 - r, 330 + r, 642 + r), 145, 70, False, P(color=col(CREAM, a), stroke=14 - i * 3))
    burst(c, 370, 400, 'OUCH', 62, ease_back(clamp(hurt / 0.22), 2.4), seed=199)


def c_tube(c, t, age):
    ear(c, t, bulge=0.8, seed=109)
    label(c, 'tube to the throat', 390, 905, 668, 850, age - 0.6, 142, 44)


def c_pencil(c, t, age):
    def inner():
        c.save(); c.translate(540 + math.sin(t * 1.3) * 8, 620); c.rotate(-32)
        k = ease_out(clamp(age / 0.6))
        c.translate(lerp(-700, 0, k), 0)
        sheet(c, rect(-470, -75, 60, 75, 2, 201), '#e0a32e', 16)
        sheet(c, rect(-470, -25, 60, 25, 2, 202), '#eebb45', 0)
        sheet(c, jag([(60, -75), (260, 0), (60, 75)], 2, 26, 203), '#e8c9a0', 14)
        sheet(c, jag([(210, -20), (262, 0), (210, 20)], 0.5, 20, 204), INK, 2)
        c.restore()
        ring = age - 1.2
        kk = ease_back(clamp(ring / 0.35), 2)
        if kk > 0:
            c.save(); c.translate(752, 488); c.scale(kk, kk)
            p = skia.Path(); p.addCircle(0, 0, 78)
            c.drawPath(p, P(color=col(TERRA), stroke=16)); c.restore()
        strip(c, 'pencil lead thin', 600, 860, 54, ease_back(clamp((age - 1.6) / 0.3)), -3, seed=205)
        closed = age - (at(7, 0.72) - at(7, 0.0))
        strip(c, 'usually CLOSED', 450, 370, 54, ease_back(clamp(closed / 0.3)), 3, fg=TERRA, seed=206)
    frame_card(c, '#cfd8c3', 64, inner)


def c_open(c, t, age):
    op = ease_back(clamp((t - POP) / 0.3), 2.0)
    pull = clamp((t - at(8, 0.3)) / 0.4)
    ear(c, t, bulge=0.8 * (1 - clamp(op)), open_=max(0.0, op), seed=110)
    for i, (x, y, ang) in enumerate(((610, 900, 160), (850, 850, -18))):
        if pull > 0 and t < POP + 0.6:
            arrow(c, x + math.cos(math.radians(ang)) * 24 * pull, y + math.sin(math.radians(ang)) * 24 * pull, ang, 0.7 * ease_back(pull), '#2f6f6a', 210 + i)
    label(c, 'muscles pull', 370, 900, 585, 892, t - at(8, 0.3), 212, 44)
    burst(c, 390, 420, 'POP!', 88, ease_back(clamp((t - POP) / 0.22), 2.8))


def c_divers(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 540, 964), P(color=col('#2f7d9a')))
        sheet(c, jag([(146, 390), (260, 360), (380, 400), (540, 370), (540, 964), (146, 964)], 5, 24, 280), '#23637f', 8)
        dy = math.sin(t * 2) * 14
        sheet(c, oval(330, 640 + dy, 78, 70, 2, 281), '#c98d63', 10)
        sheet(c, rect(268, 605 + dy, 392, 660 + dy, 2, 282), '#e0a32e', 6)
        sheet(c, rect(282, 615 + dy, 378, 650 + dy, 1, 283), '#9cc9df', 0)
        sheet(c, jag([(250, 720 + dy), (410, 720 + dy), (440, 900), (220, 900)], 2, 26, 284), '#2b2422', 10)
        for i in range(7):
            u = (t * 0.5 + i / 7) % 1
            sheet(c, oval(420 + math.sin(u * 9 + i) * 16, 620 - 330 * u, 9 + i % 3 * 4, 9 + i % 3 * 4, 0.4, 285 + i, 20), '#cfeaf2', 3, 40, False)
        c.drawRect(skia.Rect(540, 266, 934, 964), P(color=col('#d8cbb0')))
        y = lerp(760, 470, (age * 0.55) % 1)
        sheet(c, rect(625, y - 130, 850, y + 130, 2, 292), '#8a9bb0', 14)
        sheet(c, rect(645, y - 108, 735, y + 112, 1.5, 293), '#c9d4e2', 0)
        sheet(c, rect(741, y - 108, 830, y + 112, 1.5, 294), '#c9d4e2', 0)
        for i in range(3):
            yy = 330 + i * 56
            sheet(c, jag([(870, yy + 24), (893, yy), (916, yy + 24), (893, yy + 14)], 0.5, 20, 295 + i), TERRA, 3)
        strip(c, 'divers', 340, 340, 46, ease_back(clamp((age - 0.2) / 0.3)), -3, seed=298)
        strip(c, 'fast lifts', 740, 900, 46, ease_back(clamp((age - 0.8) / 0.3)), 2, seed=299)
    frame_card(c, '#2f7d9a', 69, inner)


def c_up(c, t, age):
    ear(c, t, bulge=-0.18 * (1 - clamp((age - 1.2) / 0.8)), open_=0.85 * clamp((age - 1.0) / 0.4), seed=112, down=True)
    label(c, 'extra air leaks OUT', 400, 910, 690, 860, age - 1.4, 300, 44)
    strip(c, 'going UP', 370, 390, 60, ease_back(clamp((age - 0.1) / 0.3)), -4, bg=TERRA, fg=CREAM, seed=301)
    arrow(c, 600, 390 - 14 * math.sin(t * 6), -90, 0.8 * ease_back(clamp((age - 0.3) / 0.3)) + 0.001, TERRA, 302)


def c_tips(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('swallow', 420, 0.35, '#2f6f6a'), ('chew gum', 610, at(10, 0.62) - S[10], TERRA), ('yawn', 800, at(10, 0.62) - S[10] + 0.4, '#3d5a80'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5, -1)[i]); c.scale(k, k)
            sheet(c, rect(-330, -72, 330, 72, 3, 220 + i), CREAM, 12)
            sheet(c, oval(-250, 0, 46, 46, 1.5, 224 + i), colr, 6)
            tick = skia.Path(); tick.moveTo(-272, 2); tick.lineTo(-256, 20); tick.lineTo(-226, -18)
            q = P(color=col(CREAM), stroke=13); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(tick, q)
            text(c, s_, 40, 24, 70, INK); c.restore()
    frame_card(c, '#e9c46a', 65, inner)


def c_pinch(c, t, age):
    def inner():
        for i, (s_, y, when) in enumerate((('1  pinch nose', 420, 0.3), ('2  mouth closed', 580, at(11, 0.34) - S[11]), ('3  blow GENTLY', 760, at(11, 0.68) - S[11]))):
            strip(c, s_, 540, y + 40, 74 if i < 2 else 84, ease_back(clamp((age - when) / 0.3), 2), (-2, 1.5, -2)[i],
                  fg=TERRA if i == 2 else INK, seed=230 + i)
    frame_card(c, '#a9c7b5', 66, inner)


def c_cold(c, t, age):
    k = ease_in_out(clamp((age - 0.9) / 1.0))
    ear(c, t, bulge=0.7, swollen=k, seed=111)
    label(c, 'swollen shut', 390, 900, 668, 850, age - 1.6, 240)


def c_doctor(c, t, age):
    def inner():
        for i in range(3):  # calendar days flipping
            k = ease_back(clamp((age - 0.15 - i * 0.35) / 0.3), 1.8)
            if k <= 0: continue
            c.save(); c.translate(300 + i * 190, 470); c.rotate((-6, 2, 7)[i]); c.scale(k, k)
            sheet(c, rect(-85, -100, 85, 100, 2, 250 + i), CREAM, 12)
            sheet(c, rect(-85, -100, 85, -45, 2, 253 + i), TERRA, 0)
            text(c, str(i + 1), 0, 62, 100, INK); c.restore()
        k = ease_back(clamp((age - 1.2) / 0.35), 2)
        if k > 0:
            c.save(); c.translate(540, 770); c.scale(k, k)
            sheet(c, oval(0, 0, 130, 130, 2, 260, 60), CREAM, 14)
            sheet(c, jag([(-30, -85), (30, -85), (30, -30), (85, -30), (85, 30), (30, 30), (30, 85), (-30, 85), (-30, 30), (-85, 30), (-85, -30), (-30, -30)], 1.5, 24, 261), TERRA, 6)
            c.restore()
    frame_card(c, '#d9c8e0', 67, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('pocket of air', 420, 0.15, '#3d5a80'), ('thin tube', 610, at(13, 0.45) - S[13], '#b4485a'),
                                                 ('matching pressure', 800, at(13, 0.68) - S[13], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5, -1)[i]); c.scale(k, k)
            sheet(c, rect(-340, -76, 340, 76, 3, 320 + i), CREAM, 12)
            sheet(c, oval(-262, 0, 50, 50, 1.5, 324 + i), colr, 6)
            text(c, str(i + 1), -262, 22, 62, CREAM); text(c, s_, 55, 20, 52, INK); c.restore()
    frame_card(c, '#e8b7a0', 70, inner)


def c_swallow(c, t, age):
    op = ease_back(clamp((age - 1.0) / 0.3), 2.0)
    ear(c, t, bulge=0.7 * (1 - clamp(op)), open_=max(0.0, op), seed=113)
    strip(c, 'one swallow', 390, 390, 58, ease_back(clamp((age - 0.3) / 0.3)), -3, seed=330)
    label(c, 'air gets through', 400, 910, 690, 860, age - 1.4, 331, 44)


def c_outro(c, t, age):
    def inner():
        sky(c, t)
        plane(c, 540 + 40 * math.sin(t * 0.8), 620 - 30 * clamp(age / 4), 0.9, -10)
        burst(c, 320, 420, 'pop', 64, ease_back(clamp((age - 0.5) / 0.25), 2.6), seed=270)
        k = ease_back(clamp((t - at(15, 0.76)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 880, 90, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=271)
    frame_card(c, '#8fc3dd', 68, inner)


CARDS = [(0.0, c_plane), (S[1] - 0.1, c_ear1), (S[2] - 0.1, c_cabin), (S[3] - 0.1, c_push), (S[4] - 0.05, c_bend),
         (S[5] - 0.1, c_divers), (S[6] - 0.1, c_tube), (S[7] - 0.1, c_pencil), (S[8] - 0.1, c_open), (S[9] - 0.1, c_up), (S[10] - 0.1, c_tips), (S[11] - 0.15, c_pinch),
         (S[12] - 0.1, c_cold), (at(12, 0.55), c_doctor), (S[13] - 0.1, c_recap), (S[14] - 0.1, c_swallow), (S[15] - 0.1, c_outro)]
BADGES = [(S[2], S[6], 1), (S[6], S[10], 2), (S[10], S[13], 3)]  # problem, tube, fix
# one dial for the one quantity of the story, on screen while the cards change (V7): (from, to), needle keys, label
METER_SPAN, METER_LABEL = (S[2], S[9] - 0.1), 'pressure gap'
METER_KEYS = [(0.0, 0.05), (S[3], 0.5), (at(4, 0.42), 0.95), (POP, 0.05)]


def prop(c):  # the thing of the topic in the presenter's hand (V8); (0, 0) = grip, up is negative
    sheet(c, jag([(-86, -78), (96, -176), (34, -30), (4, -70)], 1.5, 24, 910), CREAM, 8)
    sheet(c, jag([(4, -70), (96, -176), (-4, -22)], 1.0, 18, 911), '#cfdbe4', 4)


# colour mood at the turning points only (start, end, colour): the hurt, the pop, the warning
WASHES = [(at(4, 0.42), S[5] - 0.15, '#b9503c'), (POP, S[9] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#3d5a80')]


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
        fit = min(1.0, 940 / (sum(ws) + 10 * (len(ws) - 1)))  # long words: shrink the whole line to stay clear of the edges
        ws = [w * fit for w in ws]; fs = 68 * fit
        x = 540 - (sum(ws) + 10 * (len(ws) - 1)) / 2
        for j, ((w0, w), wd) in enumerate(zip(grp, ws)):
            if t >= w0:
                active = t < (grp[j + 1][0] if j + 1 < len(grp) else s1)
                k = ease_back(clamp((t - w0) / 0.16), 2.0)
                strip(c, w, x + wd / 2, y, fs, 0.7 + 0.3 * k, (-1.5, 1.2, -0.8)[j % 3], fg=TERRA if active else INK, seed=200 + i * 3 + j)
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
        presenter(c, t, st, 0.0 if at(11, 0.3) <= t < at(11, 0.66) else talk(t),
                  held=prop if st['gesture'] == 'hold' else None)  # mouth closed while showing it
        accents(c, t, st)
        c.restore()
    captions(c, t, capy)
    hook_title(c, t, ('WHY DO EARS', 'POP?'), at(0, 0.55) - 0.2)


# ---------------- sound: voice + paper slide/rustle, pop, ding, chime; no music, no knocking ----------------
def soundtrack():
    mix = speech.copy()
    a, b = int(at(4, 0.43) * SR), int(at(4, 0.66) * SR)  # "sounds go muffled": the voice goes muffled too
    mix[a:b] = band(mix[a:b], 60, 950) * 1.15

    def put(when, x, gain):
        i = int(max(0, when) * SR); e = min(len(mix), i + len(x))
        if e > i: mix[i:e] += x[:e - i] * gain
    for n, (t0, _) in enumerate(CARDS):  # paper only: no knocking (Dean)
        if n: put(t0 - 0.02, slide(0.34), 0.08)
    for k in ACT.keys[1:]: put(k[0] + 0.04, rustle(), 0.022)
    for a_, _, _ in WASHES: put(a_ - 0.02, slide(0.3), 0.08)
    for a_, _, _ in BADGES: put(a_, rustle(0.3), 0.065)
    put(POP, pop(), 0.55); put(POP + 0.06, lib.sfx('ding'), 0.14); put(at(15, 0.04) + 0.5, pop(), 0.22)
    for t0, dur in ((0.0, S[1]), (S[2], S[3] - S[2]), (S[15], T - S[15])):  # aircraft cabin hum under the plane pictures
        n = int(SR * dur); env = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (SR * 0.5))
        put(t0, norm(band(rng.standard_normal(n), 45, 320)) * env, 0.028)
    put(at(15, 0.9), lib.sfx('chime'), 0.14)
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
        times += [at(0, 0.85), POP + 0.3, at(11, 0.5)]
        times.sort()
        im = Image.new('RGB', (8 * 360, 2 * 640))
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
