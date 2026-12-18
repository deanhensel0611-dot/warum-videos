"""Look v3 (paper collage): Why do we get goosebumps from music?

python3 engine/episodes/ep_111_why_do_we_get_goosebumps_from_music.py <out_dir> stills|video

Facts checked 2026-12-18:
- Musical chills (frisson): roughly half to two thirds of people get them.
  https://www.smithsonianmag.com/smart-news/researchers-look-what-happens-brain-when-music-causes-chills-180959481/
- Chills are more likely when music deviates from expectations in a positive way (Colver, per Smithsonian); pleasure ratings track
  bodily arousal (Salimpoor et al. 2009). https://pmc.ncbi.nlm.nih.gov/articles/PMC2759002
- Sachs et al. 2016 (10 chill-prone vs 10 controls): more nerve fibres between auditory cortex and anterior insula; unknown if learned.
- Goosebumps = tiny muscles at the hair roots (arrector pili) pulling hairs upright; in furry animals it fluffs the coat (general knowledge).
- No dopamine claims are made in the video (not verified from a source read today).
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'Why_Do_We_Get_Goosebumps_From_Music'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "A song hits the right moment, and your skin gets goosebumps. Why?",
    "Scientists call it music chills, or frisson.",
    "Somewhere between half and two thirds of people feel them.",
    "Goosebumps themselves are simple. Tiny muscles at the base of each hair tighten.",
    "They pull the hair upright, and the skin forms a little bump.",
    "In furry animals, that makes the coat look bigger and fluffier.",
    "But you are not cold or scared. So what set it off?",
    "Often it is a surprise in the music, like a sudden loud part or an unexpected chord.",
    "Your brain keeps predicting what comes next. When the music bends the rules in a good way, it feels great.",
    "Studies find that in these moments the body is more aroused, and listeners rate them as the most pleasurable.",
    "Here's the wild part: brain scans show a difference in wiring.",
    "In one small study, people who get chills had more nerve fibers linking hearing areas to emotion areas.",
    "Nobody knows yet if people are born with that, or learn it.",
    "And some people get the same chills from films or art.",
    "So remember: a musical surprise, plus a strong emotional reward, wakes up your skin.",
    "Next time your hair stands up, listen to what the song just did. Follow for more.",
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
SKIN, SKIN_D = '#e2a77f', '#c98d63'


def note(c, x, y, s=1.0, colr=INK, seed=1800):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 40, 30, 1, seed, 28), colr, 5)
    line_(c, [(36, -6), (36, -150)], 11, colr); line_(c, [(36, -150), (86, -110), (80, -66)], 11, colr)
    c.restore()


def prop(c):  # a music note in the presenter's hand; (0, 0) = grip, up is negative
    note(c, -20, -40, 0.9, '#2f6f6a', 1810)


def card_bg(c, colr):
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(colr)))


def arm(c, x, y, w, h, bumps, t, seed=1820):
    sheet(c, rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 4, seed), SKIN, 12)
    rnd = random.Random(seed)
    for i in range(int(60 * bumps)):
        bx = rnd.uniform(x - w / 2 + 20, x + w / 2 - 20); by = rnd.uniform(y - h / 2 + 20, y + h / 2 - 20)
        c.drawCircle(bx, by, 9 + 2 * math.sin(t * 4 + i), P(color=col(SKIN_D)))
        c.drawCircle(bx - 2, by - 3, 4, P(color=col('#f0c4a2')))
    for i in range(int(24 * bumps)):
        hx = rnd.uniform(x - w / 2 + 30, x + w / 2 - 30); hy = rnd.uniform(y - h / 2 + 40, y + h / 2 - 20)
        line_(c, [(hx, hy), (hx + rnd.uniform(-4, 4), hy - 46)], 4, '#5b3a29')


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 640, 1.8)
        card_bg(c, '#2b2a3a')
        arm(c, 540, 700, 620, 420, 1.0, t)
        note(c, 250, 460, 1.0, STAR_C, 1830); note(c, 830, 520, 0.8, '#7ea0c4', 1831)
        st_(c, 'goosebumps!', 540, 920, t - at(0, 0.4), 1832, 62, -3, TERRA)
    frame_card(c, '#2b2a3a', 61, inner)


STAR_C = '#f4d86b'


def c_name(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        st_(c, 'music chills', 540, 480, age - 0.2, 1840, 96, -2)
        st_(c, 'frisson', 540, 690, age - 0.7, 1841, 120, 2, CREAM, TERRA)
        for i, (x, y) in enumerate(((260, 880), (540, 900), (820, 870))):
            k = ease_back(clamp((age - 1.0 - i * 0.2) / 0.3), 2)
            if k > 0: note(c, x, y, 0.6 * k, ('#3d5a80', '#2f6f6a', '#b9503c')[i], 1842 + i)
    frame_card(c, '#d9c8e0', 62, inner)


def person(c, x, y, s, colr, seed):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, -70, 30, 30, 1, seed, 24), colr, 5)
    sheet(c, jag([(-34, 40), (-26, -30), (26, -30), (34, 40)], 1.5, 18, seed + 1), colr, 5)
    c.restore()


def c_share(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        for i in range(10):
            x = 250 + (i % 5) * 145; y = 520 + (i // 5) * 230
            k = ease_back(clamp((age - 0.2 - i * 0.07) / 0.3), 2)
            hot = i < 6 and age > 1.4 + i * 0.08
            if k > 0: person(c, x, y, 1.5 * k, '#2f6f6a' if hot else '#9aa4ab', 1850 + i * 3)
        st_(c, 'about 5-6 out of 10', 540, 335, age - 0.6, 1880, 56, -2)
        st_(c, 'feel music chills', 540, 930, t - at(2, 0.5), 1881, 52, 2, CREAM, '#31456b')
    frame_card(c, '#cfeaf5', 63, inner)


def skin_section(c, t, up, bumps=True):
    sheet(c, rect(150, 660, 930, 960, 3, 1890), '#e8b7a0', 8)
    sheet(c, rect(150, 560, 930, 680, 3, 1891), SKIN, 8)
    for i, x in enumerate((330, 540, 750)):
        a = lerp(-1.2, 0.0, up)
        c.save(); c.translate(x, 600); c.rotate(a)
        line_(c, [(0, 40), (0, -150)], 10, '#5b3a29'); c.restore()
        top = 600 - 6 * up
        line_(c, [(x, 700), (x, 600)], 8, '#5b3a29')
        mx = x + 70 - 30 * up
        line_(c, [(x, 770), (mx, 640 + 40 * (1 - up))], 18, TERRA)
    if bumps and up > 0.5:
        for x in (330, 540, 750):
            sheet(c, oval(x, 570, 46, 16, 1, 1895 + x, 24), SKIN, 5)


def c_muscle(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        skin_section(c, t, 0.0, False)
        st_(c, 'a tiny muscle at each hair', 540, 340, age - 0.3, 1900, 50, -2)
        st_(c, 'it TIGHTENS', 700, 880, t - at(3, 0.5), 1901, 60, 2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 64, inner)


def c_hairup(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        skin_section(c, t, ease_in_out(clamp((age - 0.3) / 1.2)))
        burst(c, 790, 420, 'UP!', 96, ease_back(clamp((age - 1.3) / 0.25), 2.4), seed=1910)
        st_(c, 'hair stands up, skin bumps', 540, 340, age - 0.3, 1911, 46, -2)
    frame_card(c, '#f2ddc4', 65, inner)


def c_fur(c, t, age):
    def inner():
        card_bg(c, '#cfe0e8')
        k = ease_in_out(clamp((age - 0.6) / 1.0))
        for sx, kk, lab in ((340, 0.0, 'sleek'), (760, k, 'fluffy')):
            sheet(c, oval(sx, 720, 130 + 30 * kk, 110 + 24 * kk, 3, 1920 + sx, 44), '#9a7a5a', 10)
            for j in range(14):
                a = j / 14 * 6.283
                if sin_ok(a): line_(c, [(sx + math.cos(a) * 120, 720 + math.sin(a) * 100), (sx + math.cos(a) * (130 + 60 * kk), 720 + math.sin(a) * (110 + 55 * kk))], 8, '#9a7a5a')
            sheet(c, oval(sx - 10, 600 - 10 * kk, 52 + 4 * kk, 46 + 4 * kk, 2, 1930 + sx, 30), '#b08c68', 8)
            c.drawCircle(sx + 10, 595, 7, P(color=col(INK)))
            text(c, lab, sx, 900, 44, INK)
        st_(c, 'bigger coat!', 540, 340, age - 0.3, 1940, 60, -2, TERRA)
    frame_card(c, '#cfe0e8', 66, inner)


def sin_ok(a): return math.sin(a) < 0.55


def c_notcold(c, t, age):
    def inner():
        card_bg(c, '#e8b7a0')
        sheet(c, rect(500, 380, 580, 820, 3, 1950), CREAM, 10)
        sheet(c, oval(540, 840, 62, 62, 1.5, 1951, 32), '#d9573a', 8)
        sheet(c, rect(525, 600, 555, 820, 2, 1952), '#d9573a', 4)
        cross(c, 760, 560, 70, age - 0.7)
        text(c, 'cold?', 760, 440, 50, INK)
        cross(c, 320, 560, 70, age - 1.2)
        text(c, 'scared?', 320, 440, 50, INK)
        st_(c, 'so what set it off?', 540, 960, age - 1.8, 1953, 56, -2, TERRA)
    frame_card(c, '#e8b7a0', 67, inner)


def c_surprise(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        hs = (60, 70, 60, 80, 70, 60, 420, 300, 110, 90)
        for i, h_ in enumerate(hs):
            k = ease_out(clamp((age - 0.15 - i * 0.12) / 0.2))
            x = 220 + i * 70
            sheet(c, rect(x - 22, 900 - h_ * k, x + 22, 900, 2, 1960 + i), '#f4d86b' if i < 6 else '#d9573a', 6)
        burst(c, 700, 450, 'SURPRISE!', 56, ease_back(clamp((t - POP) / 0.25), 2.4), colr='#2f6f6a', seed=1970)
        st_(c, 'a sudden loud part', 540, 340, age - 0.3, 1971, 50, -2, CREAM, '#31456b')
    frame_card(c, '#2b2a3a', 68, inner)


def c_predict(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        g = ease_in_out(clamp((age - 0.3) / 1.2))
        for i in range(6):
            x = 220 + i * 120
            c.drawCircle(x, 700, 14, P(color=col(INK, 120)))
        pts = [(220 + i * 120, 700 - (0 if i < 3 else (i - 2) * 70 * g)) for i in range(6)]
        for i, (x, y) in enumerate(pts):
            if i >= 3 and g > 0:
                sheet(c, oval(x, y, 24, 24, 1, 1980 + i, 20), '#b9503c', 5)
        st_(c, 'brain: I expect THIS', 420, 860, age - 0.4, 1990, 46, -2)
        st_(c, 'music: nope!', 740, 500, t - at(8, 0.5), 1991, 50, 3, CREAM, TERRA)
        st_(c, 'a good surprise feels GREAT', 540, 340, age - 1.0, 1992, 46, -2)
    frame_card(c, '#d9c8e0', 69, inner)


def c_arousal(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        line_(c, [(240, 840), (240, 420)], 8, INK); line_(c, [(240, 840), (880, 840)], 8, INK)
        u = clamp((age - 0.3) / 2.0)
        pts = []
        for i in range(31):
            s_ = i / 30 * u
            pts.append((240 + 640 * s_, 800 - 300 * math.exp(-((s_ - 0.6) / 0.16) ** 2) - 40 * s_))
        line_(c, pts, 16, '#2f6f6a')
        if u > 0.75: star(c, 240 + 640 * 0.6, 470, 40, STAR_C, 2000, 0, 6)
        st_(c, 'body arousal + pleasure', 540, 350, age - 0.3, 2001, 46, -2)
        st_(c, 'peak = chills', 600, 920, t - at(9, 0.6), 2002, 50, 2, CREAM, TERRA)
    frame_card(c, '#cfeaf5', 70, inner)


def ear(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    sheet(c, oval(0, 0, 60, 80, 2, 2010, 36), SKIN, 8); sheet(c, oval(6, 4, 28, 44, 1.5, 2011, 28), SKIN_D, 4)
    c.restore()


def heart(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    pts = [(0, 60), (-70, -10), (-60, -60), (-20, -66), (0, -34), (20, -66), (60, -60), (70, -10)]
    sheet(c, jag(pts, 1.5, 18, 2020), '#d9573a', 8)
    c.restore()


def c_wiring(c, t, age):
    def inner():
        card_bg(c, '#e9c46a')
        ear(c, 270, 640, 1.2); heart(c, 810, 640, 1.2)
        n = int(1 + 9 * ease_out(clamp((age - 0.4) / 1.6)))
        for i in range(n):
            line_(c, [(330, 590 + i * 12), (540, 560 + i * 20 - (i % 3) * 10), (750, 590 + i * 12)], 6, '#3d5a80')
        st_(c, 'hearing  <->  emotion', 540, 340, age - 0.3, 2030, 50, -2)
        st_(c, 'brain scans: more wiring', 540, 920, t - at(10, 0.6), 2031, 50, 2)
    frame_card(c, '#e9c46a', 71, inner)


def c_more(c, t, age):
    def inner():
        card_bg(c, '#e9c46a')
        for px, n, lab in ((340, 2, 'most people'), (780, 7, 'chill-prone')):
            ear(c, px - 80, 600, 0.6); heart(c, px + 80, 600, 0.6)
            for i in range(n):
                if (age - 0.3 - i * 0.12) > 0: line_(c, [(px - 40, 570 + i * 12), (px + 40, 570 + i * 12)], 6, '#3d5a80')
            text(c, lab, px, 860, 42, INK)
        st_(c, 'one SMALL study', 540, 340, age - 0.3, 2040, 56, -2, TERRA)
    frame_card(c, '#e9c46a', 72, inner)


def c_unknown(c, t, age):
    def inner():
        card_bg(c, '#d9c8e0')
        k = ease_back(clamp((age - 0.2) / 0.4), 2.2)
        text(c, '?', 540, 700, 360 * k, TERRA)
        st_(c, 'born with it?', 360, 880, age - 0.8, 2050, 50, -3)
        st_(c, 'or learned?', 760, 400, age - 1.5, 2051, 50, 3)
    frame_card(c, '#d9c8e0', 73, inner)


def c_film(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        sheet(c, rect(250, 420, 830, 760, 3, 2060), '#fbf8f1', 12)
        sheet(c, rect(280, 450, 800, 730, 3, 2061), '#3d5a80', 6)
        star(c, 540, 600, 80, STAR_C, 2062, 8 * math.sin(t * 1.5), 8)
        for i in range(6):
            sheet(c, rect(262 + i * 96, 432, 292 + i * 96, 450, 1, 2063 + i), '#2b2a3a', 2)
        st_(c, 'films', 340, 340, age - 0.3, 2070, 56, -2, CREAM, '#31456b')
        st_(c, 'and art too', 700, 880, t - at(13, 0.5), 2071, 56, 2)
    frame_card(c, '#2b2a3a', 74, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('musical surprise', 470, 0.4, '#3d5a80'), ('emotional reward', 720, at(14, 0.5) - S[14], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5)[i]); c.scale(k, k)
            sheet(c, rect(-360, -96, 360, 96, 3, 2080 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 52, 52, 1.5, 2084 + i), colr, 6)
            text(c, str(i + 1), -280, 22, 64, CREAM); text(c, s_, 52, 21, 54, INK); c.restore()
    frame_card(c, '#33566f', 75, inner)


def c_outro(c, t, age):
    def inner():
        card_bg(c, '#2b2a3a')
        note(c, 380, 640, 1.4, STAR_C, 2090); note(c, 700, 600, 1.0, '#7ea0c4', 2091)
        st_(c, 'listen closely!', 540, 800, age - 0.4, 2092, 66, -3)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=2093)
    frame_card(c, '#2b2a3a', 76, inner)


_F = [c_hook, c_name, c_share, c_muscle, c_hairup, c_fur, c_notcold, c_surprise, c_predict, c_arousal, c_wiring, c_more, c_unknown, c_film, c_recap, c_outro]
CARDS = [(0.0 if i == 0 else S[i] - 0.1, f) for i, f in enumerate(_F)]
BADGES = [(S[3], S[6] - 0.1, 1), (S[7], S[10] - 0.1, 2)]  # the body, the trigger
METER_SPAN, METER_LABEL = (S[6], S[14] - 0.1), 'chill level'
METER_KEYS = [(0.0, 0.05), (S[7], 0.5), (at(8, 0.6), 0.95), (S[10], 0.3)]
WASHES = [(S[6], S[7] - 0.15, '#3d5a80'), (at(8, 0.6), S[9] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#b9503c')]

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
    hook_title(c, t, ('WHY DO SONGS GIVE', 'US GOOSEBUMPS?'), at(0, 0.55) - 0.2)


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

