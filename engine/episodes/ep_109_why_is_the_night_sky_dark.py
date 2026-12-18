"""Look v3 (paper collage): Why is the night sky dark? (Olbers' paradox)

python3 engine/episodes/ep_109_why_is_the_night_sky_dark.py <out_dir> stills|video

Facts checked 2026-12-18:
- Olbers' paradox: in an infinite, eternal, static universe every line of sight would end on a star, so the sky would be as bright as a star.
  https://en.wikipedia.org/wiki/Olbers%27_paradox  https://www.scientificamerican.com/article/why-is-the-night-sky-dark-olbers/
- Resolution has two parts: the universe has a finite age (~13.8 billion years) and light travels at a finite speed, so light from the farthest
  stars has not reached us yet; and expansion stretches (redshifts) light to longer, weaker wavelengths.
- Stretched early light is the cosmic microwave background, detected by radio telescopes from every direction.
- Named after Heinrich Olbers (1823); not the first to describe it.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Is_The_Night_Sky_Dark'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "There are billions of stars out there. So why is the night sky dark?",
    "If space is full of stars, every direction you look should end on one.",
    "It works like a forest. Wherever you look, there is a tree trunk.",
    "Swap the trunks for stars, and the whole sky should be packed with them.",
    "The sky would glow as bright as the surface of a star.",
    "That puzzle is called Olbers' paradox.",
    "The first answer: the universe has a birthday, about 13.8 billion years ago.",
    "Light is fast, but it does not travel instantly.",
    "So light from the most distant stars is still on its way to us.",
    "We only see the stars whose light has had time to arrive.",
    "The second answer: space itself is stretching.",
    "Stretching pulls light into longer, weaker waves, until our eyes cannot see them.",
    "Here's the wild part: that stretched glow still exists. It is the cosmic microwave background.",
    "Radio telescopes pick it up from every direction of the sky.",
    "So the sky is dark because the universe is young, and its light is stretching.",
    "Next time you look into the dark, you are looking at history. Follow for more.",
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(4, 0.4)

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
    (S[1], 'pointup', 'neutral', UP), (at(1, 0.6), 'open', 'neutral', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.55), 'open', 'smile', F),
    (S[3], 'pointup', 'neutral', F), (at(3, 0.6), 'think', 'think', UP),
    (S[4], 'wow', 'wow', F), (at(4, 0.6), 'open', 'wow', F),
    (S[5], 'point', 'neutral', UP), (at(5, 0.5), 'think', 'think', F),
    (S[6], 'pointup', 'smile', UP), (at(6, 0.6), 'open', 'neutral', F),
    (S[7], 'stop', 'neutral', F), (at(7, 0.55), 'point', 'think', UP),
    (S[8], 'pointup', 'neutral', UP), (at(8, 0.5), 'wow', 'wow', F),
    (S[9], 'open', 'smile', F), (at(9, 0.6), 'point', 'neutral', UP),
    (S[10], 'pointup', 'neutral', UP), (at(10, 0.6), 'open', 'think', F),
    (S[11], 'point', 'neutral', UP), (at(11, 0.6), 'shrug', 'wince', F),
    (S[12], 'wow', 'wow', F), (at(12, 0.5), 'pointup', 'neutral', UP),
    (S[13], 'point', 'neutral', UP), (at(13, 0.6), 'open', 'smile', F),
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
def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 560)
        sky(c); dots(c, t, 90, 5)
        star(c, 540, 560, 120, STAR, 1110, 6 * math.sin(t * 1.5), 10)
        st_(c, 'so dark?', 540, 900, t - at(0, 0.35), 1111, 66, -3, TERRA)
    frame_card(c, NAVY, 61, inner)


def c_rays(c, t, age):
    def inner():
        sky(c); dots(c, t, 40, 8)
        ox, oy = 540, 880
        for i in range(9):
            a = math.radians(205 + i * 16.2); L_ = 560
            g = clamp((age - 0.25 - i * 0.12) / 0.4)
            ex, ey = ox + math.cos(a) * L_, oy + math.sin(a) * L_
            line_(c, [(ox, oy), (lerp(ox, ex, g), lerp(oy, ey, g))], 7, col(STAR, 170) if False else '#c9b45a')
            if g > 0.95: star(c, ex, ey, 34, STAR, 1120 + i, 0, 5)
        you(c, ox, oy + 20, 1.0, age)
        st_(c, 'every line ends on a STAR', 540, 330, age - 0.5, 1130, 54, -2, CREAM, '#31456b')
    frame_card(c, NAVY, 62, inner)


def c_forest(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#cfe3c0')))
        rnd = random.Random(12)
        for i in range(15):
            x = 170 + i * 53 + rnd.uniform(-12, 12); w = rnd.uniform(34, 62)
            g = ease_out(clamp((age - 0.1 - i * 0.07) / 0.35))
            if g <= 0: continue
            sheet(c, rect(x - w / 2, 964 - 700 * g, x + w / 2, 980, 2, 1140 + i), ['#7a5436', '#8d6340', '#6a4a30'][i % 3], 6)
        you(c, 540, 900, 0.9, age - 0.2)
        st_(c, 'a forest: trunks everywhere', 540, 335, age - 0.9, 1160, 50, -2)
    frame_card(c, '#cfe3c0', 63, inner)


def c_dense(c, t, age):
    def inner():
        sky(c)
        dots(c, t, 520, 21, rmin=7, rmax=15, k=ease_out(clamp(age / 2.2)))
        st_(c, 'stars instead of trunks', 540, 330, age - 0.3, 1170, 52, -2, CREAM, '#31456b')
        st_(c, 'a sky PACKED with stars', 540, 900, age - 1.2, 1171, 52, 2)
    frame_card(c, NAVY, 64, inner)


def c_bright(c, t, age):
    def inner():
        u = clamp((t - at(3, 0.5)) / 1.4)
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(mixhex(NAVY, '#fbe9a0', u))))
        rnd = random.Random(33)
        for i in range(40):
            x = rnd.uniform(170, 910); y = rnd.uniform(290, 940)
            c.drawCircle(x, y, rnd.uniform(14, 40) * u, P(color=col('#fffbe6')))
        burst(c, 540, 600, 'BRIGHT!', 110, ease_back(clamp((t - POP) / 0.25), 2.4), seed=1180)
        st_(c, 'as bright as a star', 540, 900, t - at(4, 0.45), 1181, 56, -2)
    frame_card(c, '#f2d36b', 65, inner)


def c_name(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#e9c46a')))
        st_(c, "Olbers'", 540, 520, age - 0.2, 1190, 110, -3)
        st_(c, 'paradox', 540, 690, age - 0.6, 1191, 110, 2, CREAM, TERRA)
        st_(c, 'named in 1823', 540, 860, age - 1.0, 1192, 50, -2)
        k = ease_back(clamp((age - 0.9) / 0.3), 2.4)
        if k > 0: text(c, '?', 820, 400, 190 * k, TERRA)
    frame_card(c, '#e9c46a', 66, inner)


def c_birth(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#d9c8e0')))
        line_(c, [(230, 660), (850, 660)], 20, INK)
        g = ease_in_out(clamp((age - 0.4) / 1.6))
        line_(c, [(230, 660), (lerp(230, 850, g), 660)], 20, TERRA)
        burst(c, 260, 530, 'BANG', 54, ease_back(clamp(age / 0.3), 2.4), seed=1200)
        sheet(c, oval(850, 660, 36, 36, 1.4, 1201, 28), '#2f6f6a', 8)
        st_(c, 'now', 850, 750, age - 1.8, 1202, 46, 2)
        st_(c, '13.8 billion years', 540, 340, age - 0.9, 1203, 62, -2, CREAM, '#31456b')
        st_(c, 'a birthday!', 540, 880, t - at(6, 0.4), 1204, 56, 2, TERRA)
    frame_card(c, '#d9c8e0', 67, inner)


def c_speed(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#cfeaf5')))
        star(c, 260, 640, 70, STAR, 1210, 8 * math.sin(t), 8)
        you(c, 830, 700, 1.0, age)
        line_(c, [(340, 640), (780, 640)], 6, '#7d8a93')
        u = (age * 0.32) % 1.0
        x = lerp(340, 780, u)
        for j in range(4): c.drawCircle(x - j * 26, 640, 22 - j * 4, P(color=col(STAR, 255 - j * 60)))
        st_(c, 'light takes TIME', 540, 340, age - 0.3, 1211, 62, -2)
        st_(c, 'fast, but not instant', 540, 890, t - at(7, 0.5), 1212, 52, 2, CREAM, '#31456b')
    frame_card(c, '#cfeaf5', 68, inner)


def c_onway(c, t, age):
    def inner():
        sky(c); dots(c, t, 30, 40)
        ox, oy = 250, 700
        you(c, ox, oy + 20, 0.9, age)
        for i, (sx, fin, nm) in enumerate(((430, 1.0, 'near'), (620, 0.6, ''), (810, 0.3, 'far'))):
            sy = 520 + i * 90
            star(c, sx, sy, 44, STAR if i < 2 else '#8d8a6a', 1220 + i, 0, 6)
            g = ease_out(clamp((age - 0.3 - i * 0.2) / 1.3)) * fin
            bx, by = lerp(sx, ox, g), lerp(sy, oy - 30, g)
            line_(c, [(sx, sy), (ox, oy - 30)], 4, '#566690')
            c.drawCircle(bx, by, 17, P(color=col(STAR)))
        st_(c, 'still ON ITS WAY', 700, 880, t - at(8, 0.45), 1230, 52, -2, TERRA)
        st_(c, 'light from far stars', 540, 330, age - 0.4, 1231, 48, -2, CREAM, '#31456b')
    frame_card(c, NAVY, 69, inner)


def c_edge(c, t, age):
    def inner():
        sky(c)
        r = 90 + 170 * ease_out(clamp((age - 0.2) / 1.4))
        rnd = random.Random(55)
        for i in range(70):
            a = rnd.uniform(0, 6.283); d = rnd.uniform(40, 520)
            x, y = 540 + math.cos(a) * d, 640 + math.sin(a) * d * 0.8
            if not (170 < x < 910 and 290 < y < 940): continue
            c.drawCircle(x, y, 8, P(color=col(STAR if d < r else '#4a5578')))
        c.drawCircle(540, 640, r, P(color=col(CREAM, 190), stroke=7))
        you(c, 540, 650, 0.7, age)
        st_(c, 'what we can see', 540, 330, age - 0.5, 1240, 56, -2, CREAM, '#31456b')
        st_(c, 'the rest: light not here yet', 540, 910, t - at(9, 0.55), 1241, 46, 2)
    frame_card(c, NAVY, 70, inner)


def wave(c, x0, x1, y, lam, amp, w, colr):
    pts = [(x, y + math.sin((x - x0) / lam * 6.283) * amp) for x in range(int(x0), int(x1), 8)]
    line_(c, pts, w, colr)


def c_stretch(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#e8b7a0')))
        g = ease_in_out(clamp((age - 0.5) / 2.2))
        wave(c, 190, 890, 640, lerp(60, 190, g), lerp(70, 50, g), 18, mixhex('#3d5a80', '#b9503c', g))
        arrow(c, 215, 820, math.pi, 0.7, INK, 1250); arrow(c, 865, 820, 0, 0.7, INK, 1251)
        st_(c, 'space itself STRETCHES', 540, 340, age - 0.2, 1252, 56, -2)
        st_(c, 'waves get longer', 540, 920, t - at(10, 0.55), 1253, 50, 2, CREAM, TERRA)
    frame_card(c, '#e8b7a0', 71, inner)


def c_invis(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#2b2a3a')))
        wave(c, 190, 890, 780, 230, 34, 18, mixhex('#b9503c', '#5c3a44', clamp((age - 0.5) / 2)))
        sheet(c, oval(540, 520, 130, 80, 1.5, 1260, 36), CREAM, 10)
        c.drawCircle(540, 520, 44, P(color=col('#3d5a80'))); c.drawCircle(540, 520, 20, P(color=col(INK)))
        cross(c, 540, 520, 120, t - at(11, 0.62))
        st_(c, 'too long to SEE', 540, 340, age - 0.4, 1261, 58, -2, CREAM, '#31456b')
        st_(c, 'longer + weaker', 540, 910, age - 1.0, 1262, 50, 2)
    frame_card(c, '#2b2a3a', 72, inner)


def c_cmb(c, t, age):
    def inner():
        sky(c)
        sheet(c, oval(540, 640, 340, 200, 3, 1270, 56), '#e6a86a', 12)
        rnd = random.Random(77)
        for i in range(70):
            x = rnd.uniform(240, 840); y = rnd.uniform(470, 810)
            if ((x - 540) / 320) ** 2 + ((y - 640) / 180) ** 2 > 1: continue
            r = rnd.uniform(14, 38) * ease_out(clamp((age - 0.2 - i * 0.01) / 0.4))
            c.drawCircle(x, y, r, P(color=col(rnd.choice(['#3d5a80', '#f4d86b', '#b9503c', '#7ea0c4']), 190)))
        burst(c, 700, 420, 'STILL HERE', 56, ease_back(clamp((t - at(12, 0.45)) / 0.25), 2.4), colr='#2f6f6a', seed=1271)
        st_(c, 'cosmic microwave background', 540, 910, age - 0.8, 1272, 42, -2)
    frame_card(c, NAVY, 73, inner)


def c_dish(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#cfe0e8')))
        c.save(); c.translate(540, 700); c.rotate(math.sin(t * 0.8) * 6)
        bowl = jag([(math.cos(math.radians(a)) * 230, math.sin(math.radians(a)) * 130 - 70) for a in range(180, 361, 12)]
                   + [(math.cos(math.radians(a)) * 190, math.sin(math.radians(a)) * 100 - 60) for a in range(360, 179, -12)], 1.5, 22, 1280)
        sheet(c, rect(-18, -50, 18, 230, 2, 1281), '#7d8a93', 8)
        sheet(c, bowl, '#f2f0e8', 12)
        line_(c, [(0, -60), (0, -190)], 9, INK); c.drawCircle(0, -196, 14, P(color=col(TERRA)))
        c.restore()
        for i, (x, y, ang) in enumerate(((250, 380, 30), (820, 400, 150), (540, 330, 90), (330, 560, 15), (760, 580, 165))):
            g = ease_back(clamp((age - 0.3 - i * 0.15) / 0.3), 2)
            if g > 0: arrow(c, x, y, math.radians(ang), 0.55 * g, TERRA, 1290 + i)
        st_(c, 'every direction', 540, 340, age - 0.2, 1295, 56, -2)
        st_(c, 'radio telescope', 540, 910, t - at(13, 0.4), 1296, 50, 2)
    frame_card(c, '#cfe0e8', 74, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('young universe', 470, 0.4, '#3d5a80'), ('stretched light', 720, at(14, 0.5) - S[14], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5)[i]); c.scale(k, k)
            sheet(c, rect(-360, -96, 360, 96, 3, 1300 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 52, 52, 1.5, 1304 + i), colr, 6)
            text(c, str(i + 1), -280, 22, 64, CREAM); text(c, s_, 52, 21, 54, INK); c.restore()
    frame_card(c, '#33566f', 75, inner)


def c_outro(c, t, age):
    def inner():
        sky(c); dots(c, t, 120, 91)
        star(c, 540, 470, 90, STAR, 1310, 8 * math.sin(t * 1.5), 10)
        st_(c, 'look up!', 540, 700, age - 0.4, 1311, 76, -3)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 860, 90, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=1312)
    frame_card(c, NAVY, 76, inner)


_F = [c_hook, c_rays, c_forest, c_dense, c_bright, c_name, c_birth, c_speed, c_onway, c_edge, c_stretch, c_invis, c_cmb, c_dish, c_recap, c_outro]
CARDS = [(0.0 if i == 0 else S[i] - 0.1, f) for i, f in enumerate(_F)]
BADGES = [(S[6], S[10] - 0.1, 1), (S[10], S[14] - 0.1, 2)]  # young universe, stretching
METER_SPAN, METER_LABEL = (S[2], S[14] - 0.1), 'sky glow'
METER_KEYS = [(0.0, 0.05), (S[3], 0.5), (at(4, 0.4), 0.95), (S[8], 0.5), (S[11], 0.08)]
WASHES = [(S[4], S[5] - 0.15, '#b9503c'), (S[8], S[9] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#3d5a80')]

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
    hook_title(c, t, ('WHY IS THE NIGHT', 'SKY DARK?'), at(0, 0.55) - 0.2)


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
    put(POP, pop(), 0.35); put(at(8, 0.4), lib.sfx('ding'), 0.14); put(at(15, 0.7), pop(), 0.22)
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

