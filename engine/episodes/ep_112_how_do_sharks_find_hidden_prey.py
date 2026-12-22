"""Look v3 (paper collage): How do sharks find hidden prey?

python3 engine/episodes/ep_112_how_do_sharks_find_hidden_prey.py <out_dir> stills|video

Facts checked 2026-12-22:
- Sharks, rays, skates have ampullae of Lorenzini: pores (mostly around the snout) leading into jelly-filled canals that end in chambers lined
  with nerve cells. https://utmsi.utexas.edu/science-and-the-sea/radio-program/ampullae-of-lorenzini/
- They detect weak bioelectric fields of nearby prey (muscle contractions, a beating heart); a breathing fish makes a faint ~2 Hz current.
  https://www.kqed.org/science/106591/sharks-and-rays-sense-electricity-fish-cant-hide
- UTMSI: they work at close range, within a few inches; useful for fish buried in sand. Other senses (smell, sight) matter from farther away.
- Kalmijn (J. Exp. Biol. 1971): live prey in protective cases that block sight, sound and smell; sharks still reacted.
  https://www.americanscientist.org/node/4935
- Named after Stefano Lorenzini, 17th-century Italian physician (found pores in an electric ray). (KQED)
- Not claimed: voltages, flatfish detail, lateral line.
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve

FPS = 30
TITLE = 'How_Do_Sharks_Find_Hidden_Prey'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    'A fish lies buried in the sand, perfectly still. A shark still finds it. How?',
    'Sharks have a sense we do not: they can feel electricity.',
    'Every living animal gives off tiny electric fields, from its muscles and even its beating heart.',
    'Even a buried fish keeps breathing, and that gives off a faint electric signal.',
    "Now look closely at a shark's snout. You can see small dark dots.",
    'Those are pores, the openings of organs called the ampullae of Lorenzini.',
    'Each pore leads into a canal filled with jelly, ending in a chamber lined with nerve cells.',
    'When a weak electric field reaches the pore, those nerve cells notice the change.',
    'A scientist named Kalmijn put this to the test in the early nineteen seventies.',
    'He hid live prey in protective cases, so sharks could not see, hear, or smell them.',
    'The sharks still reacted to the hidden prey.',
    "Here's the wild part: the pores were described in the sixteen hundreds, by an Italian doctor named Lorenzini, who found them in an electric ray.",
    'This electric sense works at close range, within a few inches.',
    'From farther away, sharks rely on other senses, like smell and sight.',
    'So a hidden fish is never fully hidden. Its own body gives it away.',
    "Pores that feel electricity, that is the shark's secret. Follow for more science, explained simply.",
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

def prop(c):  # a small fish in the presenter's hand; (0, 0) = grip, up is negative
    fish(c, 0, -80, 0.7, '#e08a4a', 3010)


OCEAN, SAND = '#2d6a8a', '#e3c58f'


def sea(c, deep=False):
    card_bg(c, '#173f5a' if deep else OCEAN)


def sand(c, y=780):
    sheet(c, rect(150, y, 930, 960, 3, 3020), SAND, 8)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 540, 800, 1.8)
        sea(c); sand(c, 740)
        sheet(c, oval(540, 748, 70, 22, 1, 3030, 24), '#e08a4a', 4)
        dot_(c, 505, 742, 8, INK)
        shark(c, 380, 450, 0.9, 1, 3040)
        st_(c, 'where is it?', 540, 900, t - at(0, 0.6), 3050, 60, -3, TERRA)
    frame_card(c, OCEAN, 61, inner)


def c_sense(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        shark(c, 540, 650, 1.0, 1, 3060)
        for i, (x, y) in enumerate(((180, 430), (840, 470), (260, 880), (800, 860))):
            if age - 0.4 - i * 0.2 > 0: bolt(c, x, y, 0.7, '#e9a23a', 3070 + i)
        st_(c, 'a sense we do not have', 540, 340, age - 0.2, 3080, 50, -2)
        st_(c, 'ELECTRICITY', 540, 940, age - 0.8, 3081, 70, 2, CREAM, TERRA)
    frame_card(c, '#cfeaf5', 62, inner)


def c_fields(c, t, age):
    def inner():
        sea(c, True)
        fish(c, 540, 650, 1.5, '#e08a4a', 3090)
        heart(c, 520, 650, 0.45)
        rings(c, 540, 650, t, 4, 150, 50, '#f4d86b')
        st_(c, 'every body makes tiny fields', 540, 340, age - 0.3, 3091, 46, -2)
        st_(c, 'muscles + heartbeat', 540, 930, t - at(2, 0.5), 3092, 50, 2, CREAM, '#31456b')
    frame_card(c, '#173f5a', 63, inner)


def c_breath(c, t, age):
    def inner():
        sea(c, True); sand(c, 700)
        sheet(c, oval(540, 712, 80, 24, 1, 3100, 24), '#e08a4a', 4); dot_(c, 500, 706, 8, INK)
        rings(c, 540, 712, t, 3, 60, 40, '#f4d86b', 6)
        for i in range(4):
            k = (t * 0.6 + i * 0.25) % 1.0
            c.drawCircle(640 + i * 20, 640 - 300 * k, 10, P(color=col('#cfeaf5', int(200 * (1 - k)))))
        st_(c, 'buried, but breathing', 540, 340, age - 0.3, 3101, 50, -2)
        st_(c, 'a faint signal', 540, 900, age - 1.0, 3102, 56, 2, CREAM, TERRA)
    frame_card(c, '#173f5a', 64, inner)


def c_snout(c, t, age):
    def inner():
        sea(c)
        shark(c, 560, 640, 1.9, -1, 3110, True)
        st_(c, 'small dark dots', 450, 360, age - 0.4, 3111, 56, -3, CREAM, TERRA)
    frame_card(c, OCEAN, 65, inner)


def c_pore(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        sheet(c, oval(540, 620, 280, 280, 1.5, 3120, 40), '#7d8fa0', 10)
        for i in range(9):
            a = i * 0.7; dot_(c, 540 + math.cos(a) * 150 * (1 + 0.1 * (i % 3)), 620 + math.sin(a) * 120, 11, INK)
        st_(c, 'ampullae', 540, 330, age - 0.3, 3121, 70, -2, CREAM, '#31456b')
        st_(c, 'of Lorenzini', 540, 940, age - 0.9, 3122, 70, 2, CREAM, TERRA)
    frame_card(c, '#e8d8bd', 66, inner)


def c_canal(c, t, age):
    def inner():
        card_bg(c, '#f2ddc4')
        sheet(c, rect(150, 300, 930, 400, 3, 3130), '#7d8fa0', 8)
        k = ease_out(clamp((age - 0.3) / 0.9))
        line_(c, [(540, 330), (540, 330 + 330 * k)], 70, '#e9c46a')
        if k > 0.95:
            sheet(c, oval(540, 720, 130, 100, 1.5, 3131, 36), '#e9c46a', 8)
            for i in range(7): line_(c, [(430 + i * 36, 790), (430 + i * 36, 840)], 7, TERRA)
        st_(c, 'pore', 760, 350, age - 0.2, 3132, 46, 3)
        st_(c, 'jelly canal', 780, 560, age - 1.0, 3133, 46, -2)
        st_(c, 'nerve cells', 540, 920, age - 1.8, 3134, 50, 2, CREAM, TERRA)
    frame_card(c, '#f2ddc4', 67, inner)


def c_notice(c, t, age):
    def inner():
        card_bg(c, '#cfeaf5')
        sheet(c, rect(150, 300, 930, 400, 3, 3140), '#7d8fa0', 8)
        line_(c, [(540, 330), (540, 640)], 70, '#e9c46a')
        sheet(c, oval(540, 720, 130, 100, 1.5, 3141, 36), '#e9c46a', 8)
        for i in range(3):
            y = (age * 220 + i * 120) % 360
            line_(c, [(450 + i * 90, 260 + y * 0.5), (460 + i * 90, 300 + y * 0.5)], 8, '#e9a23a')
        burst(c, 760, 760, 'SIGNAL!', 54, ease_back(clamp((age - 1.0) / 0.25), 2.4), seed=3142)
        st_(c, 'field arrives, nerves notice', 540, 940, age - 0.4, 3143, 44, -2)
    frame_card(c, '#cfeaf5', 68, inner)


def c_kalmijn(c, t, age):
    def inner():
        card_bg(c, '#f4ecd9')
        st_(c, 'Kalmijn', 540, 480, age - 0.2, 3150, 120, -2, CREAM, '#31456b')
        st_(c, 'early 1970s', 540, 680, age - 0.8, 3151, 70, 2)
        sheet(c, rect(330, 780, 750, 900, 3, 3152), '#fbf8f1', 8)
        text(c, 'the test', 540, 862, 54, INK)
    frame_card(c, '#f4ecd9', 69, inner)


def c_cases(c, t, age):
    def inner():
        sea(c, True)
        sheet(c, rect(580, 520, 860, 780, 3, 3160), '#cfeaf5', 8)
        fish(c, 720, 650, 0.8, '#e08a4a', 3161)
        shark(c, 330, 420, 0.8, 1, 3162)
        for i, (s_, x, y) in enumerate((('no sight', 300, 760), ('no sound', 300, 850), ('no smell', 300, 940))):
            st_(c, s_, x, y, age - 0.5 - i * 0.5, 3163 + i, 46, (-2, 2, -1)[i], CREAM, TERRA)
        st_(c, 'prey sealed in a case', 540, 340, age - 0.2, 3170, 46, -2)
    frame_card(c, '#173f5a', 70, inner)


def c_react(c, t, age):
    def inner():
        sea(c, True)
        sheet(c, rect(590, 600, 870, 860, 3, 3180), '#cfeaf5', 8)
        fish(c, 730, 730, 0.8, '#e08a4a', 3181)
        sw = 8 * math.sin(age * 5)
        shark(c, 360 + lerp(0, 40, ease_out(clamp(age / 1.0))), 520 + sw, 0.85, 1, 3182)
        burst(c, 700, 420, 'IT REACTED!', 50, ease_back(clamp((age - 0.5) / 0.25), 2.4), seed=3183)
    frame_card(c, '#173f5a', 71, inner)


def c_lorenzini(c, t, age):
    def inner():
        card_bg(c, '#e8d8bd')
        st_(c, 'the 1600s', 540, 360, age - 0.2, 3190, 80, -2, CREAM, '#31456b')
        st_(c, 'Italian doctor Lorenzini', 540, 520, age - 0.9, 3191, 52, 2)
        sheet(c, oval(540, 760, 200, 110, 1.5, 3192, 36), '#8fa3a8', 8)
        sheet(c, jag([(340, 760), (210, 700), (210, 820)], 1, 12, 3193), '#8fa3a8', 6)
        dot_(c, 620, 730, 9, INK)
        st_(c, 'in an electric ray', 540, 940, age - 1.6, 3194, 50, -2)
    frame_card(c, '#e8d8bd', 72, inner)


def c_range(c, t, age):
    def inner():
        sea(c)
        shark(c, 330, 600, 0.8, 1, 3200)
        fish(c, 770, 600, 0.6, '#e08a4a', 3201, -1)
        k = ease_out(clamp((age - 0.4) / 0.7))
        line_(c, [(540, 740), (540 + 150 * k, 740)], 10, CREAM); line_(c, [(540, 720), (540, 760)], 10, CREAM)
        line_(c, [(690, 720), (690, 760)], 10, CREAM)
        st_(c, 'a few inches', 620, 860, age - 0.5, 3202, 60, -2, CREAM, TERRA)
        st_(c, 'close range', 540, 340, age - 0.2, 3203, 56, -2)
    frame_card(c, OCEAN, 73, inner)


def c_senses(c, t, age):
    def inner():
        sea(c)
        shark(c, 250, 650, 0.6, 1, 3210)
        for i, (r, lab, colr) in enumerate(((560, 'smell + sight', '#cfeaf5'), (260, 'electric', '#f4d86b'))):
            k = ease_back(clamp((age - 0.3 - i * 0.8) / 0.4), 1.5)
            c.drawCircle(250, 650, r * k, P(color=col(colr, 170), stroke=9))
            st_(c, lab, 250 + r * 0.62, 650 - r * 0.62 - 40 + i * 30, age - 0.4 - i * 0.8, 3211 + i, 46, -3 + 6 * i)
        st_(c, 'far away', 640, 900, age - 0.4, 3215, 50, 2, CREAM, '#31456b')
    frame_card(c, OCEAN, 74, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('body gives off a field', 470, 0.4, '#3d5a80'), ('pores feel it', 720, at(14, 0.5) - S[14], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5)[i]); c.scale(k, k)
            sheet(c, rect(-360, -96, 360, 96, 3, 3220 + i), CREAM, 14)
            sheet(c, oval(-280, 0, 52, 52, 1.5, 3224 + i), colr, 6)
            text(c, str(i + 1), -280, 22, 64, CREAM); text(c, s_, 52, 18, 46, INK); c.restore()
    frame_card(c, '#33566f', 75, inner)


def c_outro(c, t, age):
    def inner():
        sea(c)
        shark(c, 500, 560, 1.0, 1, 3230)
        st_(c, 'feel the field!', 540, 800, age - 0.4, 3231, 66, -3)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 910, 84, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=3232)
    frame_card(c, OCEAN, 76, inner)


_F = [c_hook, c_sense, c_fields, c_breath, c_snout, c_pore, c_canal, c_notice, c_kalmijn, c_cases, c_react, c_lorenzini, c_range, c_senses, c_recap, c_outro]
CARDS = build_cards(_F)
BADGES = [(S[4], S[8] - 0.1, 1), (S[8], S[12] - 0.1, 2)]
METER_SPAN, METER_LABEL = (S[7], S[14] - 0.1), 'signal'
METER_KEYS = [(0.0, 0.05), (S[7], 0.1), (S[10], 0.55), (S[12], 0.95)]
WASHES = [(S[2], S[3] - 0.15, '#3d5a80'), (S[8], S[9] - 0.15, '#2f6f6a'), (S[12], S[13] - 0.15, '#b9503c')]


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
    hook_title(c, t, ('HOW SHARKS FIND', 'HIDDEN FISH'), at(0, 0.55) - 0.2)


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
    put(POP, pop(), 0.35); put(at(11, 0.3), lib.sfx('ding'), 0.14); put(at(15, 0.7), pop(), 0.22)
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

