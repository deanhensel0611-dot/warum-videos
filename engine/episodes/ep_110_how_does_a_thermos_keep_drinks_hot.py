"""Look v3 (paper collage): How does a thermos keep drinks hot?

python3 engine/episodes/ep_110_how_does_a_thermos_keep_drinks_hot.py <out_dir> stills|video

Facts checked 2026-12-18:
- Heat escapes by conduction, convection and radiation; a vacuum flask is a double-walled bottle with a (partial) vacuum between the walls,
  which sharply reduces conduction and convection; silvered surfaces facing the gap reduce radiation (infrared).
  https://en.wikipedia.org/wiki/Vacuum_flask  https://home.howstuffworks.com/thermos.htm/printable
- Most heat transfer is through the neck/opening and stopper, where there is no vacuum; the vacuum is not perfect, so it only slows heat loss.
- Keeps cold drinks cold too (it only limits heat flow either way). Invented by James Dewar in 1892 (text only, no portrait).
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'How_Does_A_Thermos_Keep_Drinks_Hot'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "A thermos keeps soup hot for hours. How does a plain bottle do that?",
    "Heat always tries to escape. It has three ways out.",
    "It can creep through solid material. That is conduction.",
    "It can ride along with moving air or liquid. That is convection.",
    "Or it can shine away as invisible infrared light. That is radiation.",
    "A thermos blocks all three, using a bottle inside a bottle.",
    "Between the two walls, almost all the air is pumped out.",
    "With almost nothing in the gap, heat has little to creep through or ride on.",
    "The walls facing the gap are shiny like a mirror, so the radiation bounces back.",
    "And a tight lid stops warm air and steam from escaping through the top.",
    "Here's the wild part: the same bottle keeps cold drinks cold.",
    "A thermos does not know hot from cold. It just slows heat moving either way.",
    "It was invented by the scientist James Dewar in 1892.",
    "The vacuum is not perfect, and the lid leaks a little, so it only slows heat down.",
    "So remember: a gap with no air, a shiny wall, and a tight lid.",
    "Next time your tea is still hot at lunch, thank the empty gap. Follow for more.",
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(5, 0.5)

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
    (S[1], 'pointup', 'neutral', UP), (at(1, 0.6), 'open', 'wince', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'neutral', F),
    (S[3], 'pointup', 'neutral', F), (at(3, 0.6), 'point', 'think', UP),
    (S[4], 'open', 'neutral', F), (at(4, 0.6), 'pointup', 'neutral', UP),
    (S[5], 'wow', 'wow', F), (at(5, 0.6), 'point', 'smile', UP),
    (S[6], 'pointup', 'neutral', UP), (at(6, 0.6), 'open', 'neutral', F),
    (S[7], 'point', 'think', UP), (at(7, 0.6), 'open', 'smile', F),
    (S[8], 'pointup', 'neutral', F), (at(8, 0.6), 'open', 'smile', F),
    (S[9], 'stop', 'neutral', F), (at(9, 0.6), 'point', 'neutral', UP),
    (S[10], 'wow', 'wow', F), (at(10, 0.6), 'pointup', 'smile', UP),
    (S[11], 'open', 'neutral', F), (at(11, 0.6), 'point', 'think', UP),
    (S[12], 'pointup', 'neutral', UP), (at(12, 0.6), 'open', 'smile', F),
    (S[13], 'shrug', 'think', F), (at(13, 0.6), 'open', 'neutral', F),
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


# ---------------- picture parts ----------------
NAVY, STAR, STAR_D = '#1f2b4d', '#f4d86b', '#e0b83e'


def mixhex(a, b, u):
    u = clamp(u); pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(int(lerp(x, y, u)) for x, y in zip(pa, pb))


def star(c, x, y, r, colr=STAR, seed=1, rot=0.0, lift=6):
    pts = []
    for i in range(10):
        a = math.radians(rot - 90 + i * 36); rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    sheet(c, jag(pts, 1.0, 22, seed), colr, lift)


def dots(c, t, n, seed, box=(170, 290, 910, 940), rmin=4, rmax=11, lit=STAR, k=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(box[0], box[2]); y = rnd.uniform(box[1], box[3]); r = rnd.uniform(rmin, rmax)
        tw = 1 + 0.25 * math.sin(t * 3 + i)
        if i / max(n, 1) <= k: c.drawCircle(x, y, r * tw, P(color=col(lit)))


def prop(c):  # a paper star in the presenter's hand; (0, 0) = grip, up is negative
    star(c, 0, -120, 100, STAR, 910, 8, 8)


def sky(c, colr=NAVY):
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(colr)))


def you(c, x, y, s=1.0, age=1.0):
    k = ease_back(clamp(age / 0.3), 2)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    sheet(c, jag([(-44, 40), (-30, -10), (30, -10), (44, 40)], 1.5, 18, 1100), '#e0a32e', 8)
    sheet(c, oval(0, -42, 30, 32, 1.2, 1101, 28), '#c98d63', 7)
    c.restore()


# ---------------- cards ----------------
STEEL, STEEL_D, HOT = '#8aa4b8', '#5f7a90', '#d9573a'


def bottle(c, x, y, w, h, t=0.0, steam=True, seed=1500):
    """Thermos, centre-bottom at (x, y), height h upward."""
    sheet(c, rect(x - w / 2, y - h, x + w / 2, y, 2, seed), STEEL, 10)
    sheet(c, rect(x - w / 2 + 10, y - h * 0.78, x - w / 2 + 28, y - h * 0.1, 1, seed + 1), '#c9dae6', 2)
    sheet(c, rect(x - w * 0.42, y - h - h * 0.17, x + w * 0.42, y - h + 6, 2, seed + 2), TERRA, 8)
    if steam:
        for i in range(3):
            sx = x - w * 0.2 + i * w * 0.2
            pts = [(sx + math.sin(t * 2 + i + j * 0.9) * 10, y - h - h * 0.3 - j * 30) for j in range(5)]
            line_(c, pts, 9, '#eef3f6')


def prop(c):  # a thermos in the presenter's hand; (0, 0) = grip, up is negative
    bottle(c, 0, 20, 80, 190, 0.0, False, 1510)


def mug(c, x, y, s=1.0, hot=True, t=0.0, seed=1520):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, jag([(-110, -150), (110, -150), (95, 0), (-95, 0)], 2, 22, seed), '#f2ddc4', 10)
    line_(c, [(110, -110), (170, -100), (160, -40), (100, -40)], 20, '#f2ddc4')
    sheet(c, jag([(-100, -140), (100, -140), (96, -122), (-96, -122)], 1, 20, seed + 1), '#8a5a3c', 3)
    if hot:
        for i in range(3):
            pts = [(-50 + i * 50 + math.sin(t * 2 + i + j) * 10, -170 - j * 28) for j in range(4)]
            line_(c, pts, 8, '#eef3f6')
    c.restore()


def heat_arrow(c, x, y, ang, s, k, seed, colr=HOT):
    if k > 0: arrow(c, x, y, ang, s * k, colr, seed)


def card_bg(c, colr):
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(colr)))


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 420, 1.5)
        card_bg(c, '#cfeaf5')
        bottle(c, 540, 930, 230, 520, t, True, 1530)
        st_(c, 'hot for HOURS', 540, 330, t - at(0, 0.4), 1531, 60, -3, TERRA)
    frame_card(c, '#cfeaf5', 61, inner)


def c_escape(c, t, age):
    def inner():
        card_bg(c, '#e8b7a0')
        mug(c, 470, 800, 1.5, True, t)
        for i, (ax, ay, ang) in enumerate(((260, 470, 225), (540, 330, 270), (800, 470, 315), (860, 700, 0), (190, 700, 180))):
            heat_arrow(c, ax, ay, math.radians(ang), 0.7, ease_back(clamp((age - 0.3 - i * 0.18) / 0.3), 2), 1540 + i)
        st_(c, 'heat wants OUT', 540, 900, age - 0.4, 1550, 62, -2)
    frame_card(c, '#e8b7a0', 62, inner)


def c_conduct(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, jag([(190, 800), (230, 640), (410, 600), (450, 800)], 2, 22, 1560), STEEL_D, 10)
        g = ease_in_out(clamp((age - 0.3) / 2.0))
        sheet(c, rect(420, 690, 880, 740, 2, 1561), '#9aa4ab', 8)
        for i in range(6):
            x0 = 420 + i * 77
            frac = clamp(g * 6 - i)
            sheet(c, rect(x0, 690, x0 + 78, 740, 1, 1562 + i), mixhex('#9aa4ab', HOT, frac), 2)
        st_(c, 'CONDUCTION', 540, 330, age - 0.2, 1570, 62, -2, CREAM, TERRA)
        st_(c, 'heat creeps through solids', 540, 900, t - at(2, 0.5), 1571, 46, 2)
    frame_card(c, '#f2ddc4', 63, inner)


def c_convect(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet(c, jag([(260, 460), (820, 460), (770, 880), (310, 880)], 2, 24, 1580), '#9cc9df', 10)
        for i in range(8):
            ph = (age * 0.5 + i / 8) % 1.0
            x = 350 + (i % 4) * 120 + (30 if i < 4 else 0)
            y = lerp(840, 520, ph)
            c.drawCircle(x + math.sin(ph * 6 + i) * 14, y, 20, P(color=col(HOT)))
        arrow(c, 300, 690, -math.pi / 2, 0.6, TERRA, 1581); arrow(c, 780, 690, math.pi / 2, 0.6, '#3d5a80', 1582)
        st_(c, 'CONVECTION', 540, 330, age - 0.2, 1583, 62, -2, CREAM, TERRA)
        st_(c, 'heat rides on moving stuff', 540, 940, t - at(3, 0.5), 1584, 46, 2)
    frame_card(c, '#cfeaf5', 64, inner)


def c_radiate(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        sheet(c, oval(540, 640, 100, 100, 2, 1590, 40), HOT, 10)
        for i in range(8):
            a = i * math.pi / 4 + 0.2
            for j in range(3):
                r0 = 130 + ((age * 140 + j * 70) % 210)
                x0, y0 = 540 + math.cos(a) * r0, 640 + math.sin(a) * r0
                c.drawCircle(x0, y0, 9, P(color=col('#e9a07a', int(255 - (r0 - 130) * 0.9))))
        st_(c, 'RADIATION', 540, 330, age - 0.2, 1591, 62, -2, CREAM, TERRA)
        st_(c, 'invisible infrared light', 540, 940, t - at(4, 0.4), 1592, 46, 2)
    frame_card(c, '#2b2a3a', 65, inner)


def c_bottle2(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        sheet(c, rect(330, 380, 750, 930, 3, 1600), STEEL, 12)
        sheet(c, rect(380, 430, 700, 900, 3, 1601), '#d9c8e0', 6)
        sheet(c, rect(410, 470, 670, 890, 3, 1602), STEEL_D, 10)
        sheet(c, rect(440, 520, 640, 880, 2, 1603), '#c96a4a', 6)
        burst(c, 760, 450, 'DOUBLE WALL', 44, ease_back(clamp((t - POP) / 0.25), 2.4), colr='#2f6f6a', seed=1604)
        st_(c, 'a bottle inside a bottle', 540, 330, age - 0.3, 1605, 52, -2)
    frame_card(c, '#d9c8e0', 66, inner)


def c_pump(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        sheet(c, rect(250, 360, 830, 900, 3, 1610), STEEL, 12)
        sheet(c, rect(330, 440, 750, 820, 3, 1611), '#e9ecf0', 6)
        sheet(c, rect(380, 490, 700, 780, 3, 1612), STEEL_D, 6)
        rnd = random.Random(8)
        k = clamp((age - 0.4) / 2.2)
        for i in range(34):
            if i / 34 < 1 - k:
                x = rnd.uniform(340, 370) if i % 2 else rnd.uniform(710, 740)
                c.drawCircle(x, rnd.uniform(460, 800) + math.sin(t * 3 + i) * 4, 8, P(color=col('#8aa4b8')))
        st_(c, 'air pumped OUT', 540, 940, age - 0.5, 1613, 60, -2)
        st_(c, 'the gap', 540, 330, age - 0.2, 1614, 52, 2)
    frame_card(c, '#d9c8e0', 67, inner)


def c_gap(c, t, age):
    def inner():
        card_bg(c, '#e8b7a0')
        sheet(c, rect(180, 380, 400, 900, 3, 1620), '#c96a4a', 10)
        sheet(c, rect(680, 380, 900, 900, 3, 1621), '#cfeaf5', 10)
        sheet(c, rect(400, 380, 680, 900, 1, 1622), '#fbf8f1', 0)
        u = clamp((age - 0.3) / 1.2)
        arrow(c, lerp(280, 520, ease_out(u)), 640, 0, 0.9, HOT, 1623)
        cross(c, 540, 640, 90, age - 1.2)
        st_(c, 'nothing to carry heat', 540, 330, age - 0.3, 1624, 50, -2)
        st_(c, 'empty gap', 540, 940, t - at(7, 0.5), 1625, 56, 2, CREAM, TERRA)
    frame_card(c, '#e8b7a0', 68, inner)


def c_mirror(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        sheet(c, rect(620, 360, 700, 930, 2, 1630), '#e9eef2', 12)
        line_(c, [(640, 380), (640, 900)], 10, '#ffffff')
        for i in range(3):
            y = 480 + i * 140
            u = (age * 0.6 + i * 0.3) % 1.0
            xin = lerp(220, 600, min(1, u * 2)); xout = lerp(600, 230, max(0, u * 2 - 1))
            x = xin if u < 0.5 else xout
            c.drawCircle(x, y + (0 if u < 0.5 else (u - 0.5) * 120), 13, P(color=col('#e9a07a')))
        st_(c, 'shiny like a MIRROR', 540, 330, age - 0.3, 1631, 54, -2, CREAM, TERRA)
        st_(c, 'heat bounces back', 400, 940, t - at(8, 0.5), 1632, 46, 2)
    frame_card(c, '#2b2a3a', 69, inner)


def c_lid(c, t, age):
    def inner():
        card_bg(c, '#cfe0e8')
        sheet(c, rect(330, 600, 750, 930, 3, 1640), STEEL, 10)
        k = ease_out(clamp((age - 0.2) / 0.5))
        sheet(c, rect(310, lerp(380, 540, k), 770, lerp(440, 600, k), 3, 1641), TERRA, 10)
        for i in range(3):
            x = 420 + i * 120
            line_(c, [(x, 570), (x + math.sin(t * 3 + i) * 12, 500)], 9, '#eef3f6')
        cross(c, 540, 430, 60, age - 0.9)
        st_(c, 'a TIGHT lid', 540, 330, age - 0.3, 1642, 62, -2)
        st_(c, 'no leaks at the top', 540, 940, t - at(9, 0.5), 1643, 46, 2)
    frame_card(c, '#cfe0e8', 70, inner)


def c_cold(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        bottle(c, 540, 900, 220, 440, t, False, 1650)
        for i, (x, y, r) in enumerate(((300, 470, 50), (800, 520, 44), (330, 700, 38), (780, 740, 52))):
            k = ease_back(clamp((age - 0.3 - i * 0.15) / 0.3), 2)
            if k > 0: star(c, x, y, r * k, '#ffffff', 1651 + i, 0, 5)
        st_(c, 'cold stays COLD', 540, 330, age - 0.3, 1660, 62, -2, TERRA)
    frame_card(c, '#cfeaf5', 71, inner)


def c_slow(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(450, 380, 630, 900, 3, 1670), STEEL, 12)
        arrow(c, 330, 560, math.pi, 0.55, HOT, 1671); arrow(c, 750, 760, math.pi, 0.55, '#3d5a80', 1672)
        text(c, 'hot', 270, 650, 46, HOT); text(c, 'cold', 810, 850, 46, '#3d5a80')
        st_(c, 'slows heat either way', 540, 330, age - 0.3, 1673, 54, -2)
        st_(c, 'it does not "know"', 540, 960, t - at(11, 0.5), 1674, 46, 2)
    frame_card(c, '#f2ddc4', 72, inner)


def c_dewar(c, t, age):
    def inner():
        card_bg(c, '#e9c46a')
        st_(c, 'invented in', 540, 430, age - 0.2, 1680, 56, -2)
        st_(c, '1892', 540, 640, age - 0.5, 1681, 170, 2, CREAM, TERRA)
        st_(c, 'by James Dewar', 540, 840, age - 1.0, 1682, 56, -2)
    frame_card(c, '#e9c46a', 73, inner)


def c_leak(c, t, age):
    def inner():
        card_bg(c, '#cfe0e8')
        line_(c, [(240, 840), (240, 420)], 8, INK); line_(c, [(240, 840), (860, 840)], 8, INK)
        u = clamp((age - 0.3) / 2.2)
        pts = [(240 + 620 * s, 450 + 130 * s * s * 0.6 + 60 * s) for s in [i / 20 * u for i in range(21)]]
        line_(c, pts, 16, HOT)
        st_(c, 'temperature', 330, 400, age - 0.2, 1690, 40, -2)
        st_(c, 'hours', 800, 900, age - 0.4, 1691, 40, 2)
        st_(c, 'a very SLOW slide', 560, 340, age - 0.5, 1692, 50, -2, TERRA)
    frame_card(c, '#cfe0e8', 74, inner)


def c_recap(c, t, age):
    def inner():
        items = (('gap with no air', 380, 0.4, '#3d5a80'), ('shiny wall', 590, at(14, 0.35) - S[14], '#2f6f6a'), ('tight lid', 800, at(14, 0.7) - S[14], '#b9503c'))
        for i, (s_, y, when, colr) in enumerate(items):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5, -1)[i]); c.scale(k, k)
            sheet(c, rect(-360, -80, 360, 80, 3, 1700 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 46, 46, 1.5, 1704 + i), colr, 6)
            text(c, str(i + 1), -280, 20, 56, CREAM); text(c, s_, 40, 20, 54, INK); c.restore()
    frame_card(c, '#33566f', 75, inner)


def c_outro(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        bottle(c, 540, 700, 190, 400, t, True, 1710)
        st_(c, 'still hot!', 540, 800, age - 0.4, 1711, 70, -3)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=1712)
    frame_card(c, '#cfeaf5', 76, inner)


_F = [c_hook, c_escape, c_conduct, c_convect, c_radiate, c_bottle2, c_pump, c_gap, c_mirror, c_lid, c_cold, c_slow, c_dewar, c_leak, c_recap, c_outro]
CARDS = [(0.0 if i == 0 else S[i] - 0.1, f) for i, f in enumerate(_F)]
BADGES = [(S[2], S[5] - 0.1, 1), (S[5], S[10] - 0.1, 2)]  # three escape routes, the fix
METER_SPAN, METER_LABEL = (S[1], S[14] - 0.1), 'heat loss'
METER_KEYS = [(0.0, 0.05), (S[1], 0.6), (at(4, 0.5), 0.95), (S[6], 0.5), (S[9], 0.15), (S[13], 0.28)]
WASHES = [(at(1, 0.3), S[2] - 0.15, '#b9503c'), (S[5], S[6] - 0.15, '#2f6f6a'), (S[13], S[14] - 0.15, '#3d5a80')]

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
    hook_title(c, t, ('HOW DOES A THERMOS', 'KEEP HEAT IN?'), at(0, 0.55) - 0.2)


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

