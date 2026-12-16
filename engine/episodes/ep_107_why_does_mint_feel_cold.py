"""Look v3 (paper collage): Why does a mint make your mouth feel cold?

python3 engine/episodes/ep_107_why_does_mint_feel_cold.py <out_dir> stills|video

Facts checked 2026-12-16:
- Menthol does not change the temperature in the mouth; it is found in peppermint and other mint oils.
  https://www.mentalfloss.com/science/biology/why-does-mint-make-your-mouth-feel-cold
- TRPM8 on sensory nerve endings (incl. tongue) opens below ~26 C; menthol shifts the threshold warmer.
  https://www.ncbi.nlm.nih.gov/books/NBK5238/
- Cold drinks or air after mint feel extra cold (menthol keeps the neurons sensitised): mentalfloss link above.
- Capsaicin acts on the heat sensor TRPV1. https://www.ucsf.edu/news/2007/05/98014/detecting-cold-feeling-pain-study-reveals-why-menthol-feels-fresh
- 2021 Nobel Prize (Julius, Patapoutian) for receptors for temperature and touch; menthol was used to find TRPM8.
  https://www.nobelprize.org/prizes/medicine/2021/press-release/
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve
from look import tube

FPS = 30
TITLE = 'Why_Does_Mint_Feel_Cold'  # output file name
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "Why does a mint feel ice cold? Your mouth isn't actually getting colder.",
    "The trick is menthol, a chemical that comes from peppermint.",
    "Your tongue is full of nerve endings that report to your brain.",
    "Some of them carry tiny gates that work as cold sensors.",
    "Normally, a gate opens when things drop below about twenty-six degrees Celsius.",
    "Your mouth is much warmer than that, so the gate stays mostly shut.",
    "Menthol latches onto the sensor and pushes its trigger point up.",
    "Now it can open even at normal mouth temperature.",
    "The nerve fires, and your brain gets one simple message: cold.",
    "It can't tell whether that came from ice or from a mint.",
    "That's also why a sip of water afterwards feels extra icy.",
    "The sensor is already primed, and the cool water adds to it.",
    "Chili plays the opposite trick. It sets off a heat sensor, so your mouth burns.",
    "Here's the wild part: research on these sensors helped win a Nobel Prize in twenty twenty-one.",
    "So remember: same temperature, a fooled sensor, and a brain that believes it.",
    "Next time you chew mint gum, try a sip of water. Follow for more.",
]
voice = [lib.tts(x, f'{OUT}/v{i}.wav', speed=0.94) for i, x in enumerate(LINES)]
L, t = [], 0.2
for v in voice:
    L.append((t, t + len(v) / SR)); t += len(v) / SR + 0.24
T = t + 1.0
S = [a for a, _ in L]
at = lambda i, f: L[i][0] + (L[i][1] - L[i][0]) * f  # moment inside line i
POP = at(7, 0.35)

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
    (0.0, 'rest', 'neutral', F), (S[0] + 0.1, 'wow', 'wow', UP), (at(0, 0.55), 'pointup', 'think', F),
    (S[1], 'pointup', 'smile', UP), (at(1, 0.55), 'open', 'neutral', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'smile', F),
    (S[3], 'point', 'think', UP), (at(3, 0.55), 'open', 'neutral', F),
    (S[4], 'pointup', 'neutral', F), (at(4, 0.55), 'shrug', 'think', F),
    (S[5], 'open', 'neutral', F), (at(5, 0.6), 'stop', 'neutral', F),
    (S[6], 'point', 'think', UP), (at(6, 0.6), 'pointup', 'wow', UP),
    (S[7], 'open', 'neutral', UP), (at(7, 0.45), 'wow', 'wow', UP),
    (S[8], 'point', 'neutral', UP), (at(8, 0.7), 'open', 'wince', F),
    (S[9], 'shrug', 'think', F), (at(9, 0.6), 'open', 'neutral', F),
    (S[10], 'point', 'smile', UP), (at(10, 0.6), 'wow', 'wow', F),
    (S[11], 'pointup', 'neutral', F), (at(11, 0.6), 'open', 'smile', F),
    (S[12], 'pointup', 'think', F), (at(12, 0.55), 'wow', 'wince', F),
    (S[13], 'open', 'smile', F), (at(13, 0.55), 'pointup', 'wow', UP),
    (S[14], 'pointup', 'neutral', F), (at(14, 0.5), 'open', 'smile', F),
    (S[15], 'point', 'smile', UP), (at(15, 0.7), 'open', 'smile', F),
])

# layouts: presenter (x, y, scale) around (540, 1920), card (centre y, scale), caption y
LAYOUT = {'split': ((540, 1865, 1.0), (615, 1.0), 1085), 'host': ((540, 1965, 1.3), (452, 0.8), 852),
          'card': ((540, 2760, 1.0), (850, 1.2), 1440),
          'hook': ((540, 1995, 0.9), (800, 1.12), 1300)}
CUTS = [(0.0, 'hook'), (at(0, 0.55), 'split'), (S[5], 'split'), (S[12], 'split'),
        (S[14], 'split')]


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


def leaf(c, x, y, s, rot, seed):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pts = [(-200, 0), (-140, -70), (-60, -108), (40, -100), (130, -62), (210, 0), (130, 66), (40, 102), (-60, 108), (-140, 70)]
    sheet(c, jag(pts, 8, 20, seed), MINT, 14)
    line_(c, [(-215, 6), (180, 0)], 10, MINT_D)
    for i in range(4):
        bx = -120 + i * 72
        line_(c, [(bx, 2), (bx + 52, -60 + i * 6)], 6, MINT_D); line_(c, [(bx, 2), (bx + 52, 62 - i * 6)], 6, MINT_D)
    c.restore()


def flake(c, x, y, r, t, colr=CREAM, w=7):
    for i in range(3):
        a = math.radians(i * 60 + t * 25)
        line_(c, [(x - math.cos(a) * r, y - math.sin(a) * r), (x + math.cos(a) * r, y + math.sin(a) * r)], w, colr)


def thermo(c, x, y0, y1, level, seed):
    """Tube from y0 to the bulb at y1, level 0..1."""
    sheet(c, rect(x - 36, y0, x + 36, y1 - 20, 2, seed), CREAM, 10)
    sheet(c, oval(x, y1, 62, 62, 1.5, seed + 1), CREAM, 10)
    sheet(c, oval(x, y1, 42, 42, 1, seed + 2), TERRA, 0)
    sheet(c, rect(x - 15, lerp(y1 - 50, y0 + 30, level), x + 15, y1 - 20, 1, seed + 3), TERRA, 0)


def c_hook(c, t, age):
    def inner():
        closeup(c, age, 470, 560)
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#33566f')))
        leaf(c, 470, 570, 1.25, -18 + math.sin(t * 2) * 2, 401)
        for i, (x, y, r) in enumerate(((230, 380, 34), (650, 420, 28), (380, 800, 30), (560, 540, 24), (760, 880, 26), (300, 640, 20))):
            flake(c, x, y + math.sin(t * 1.7 + i) * 10, r, t + i)
        thermo(c, 810, 340, 730, 0.72, 410)
        k = ease_back(clamp((t - at(0, 0.55)) / 0.3), 2.4)
        strip(c, 'same temperature!', 500, 900, 56, k, -3, fg=TERRA, seed=420)
    frame_card(c, '#33566f', 61, inner)


def c_menthol(c, t, age):
    def inner():
        leaf(c, 420, 640, 1.25, 12 + math.sin(t * 1.8) * 2, 430)
        for i in range(5):
            u = (t * 0.35 + i / 5) % 1
            x = 540 + 300 * u; y = 590 - 210 * u + math.sin(u * 9 + i) * 24
            sheet(c, hexa(x, y, 30 * (1 - u * 0.4), t * 40 + i * 20, 440 + i), ICE, 6)
        strip(c, 'peppermint', 400, 890, 58, ease_back(clamp((age - 0.9) / 0.3)), -3, seed=448)
        strip(c, 'MENTHOL', 650, 370, 80, ease_back(clamp((age - 0.3) / 0.3), 2.2), 3, fg=TERRA, seed=449)
    frame_card(c, '#2f6f6a', 62, inner)


def hexa(x, y, r, rot, seed):
    return jag([(x + r * math.cos(math.radians(rot + 60 * i)), y + r * math.sin(math.radians(rot + 60 * i))) for i in range(6)], 1, 16, seed)


def tongue(c, t, glow):
    sheet(c, jag([(250, 964), (270, 640), (330, 500), (430, 430), (540, 408), (650, 430), (750, 500), (810, 640), (830, 964)], 4, 26, 450), TONGUE, 16)
    line_(c, [(540, 520), (540, 964)], 9, TONGUE_D)
    ends = ((380, 570), (460, 495), (630, 500), (710, 590), (420, 690), (670, 710))
    for i, (x, y) in enumerate(ends):
        root = (540 + (x - 540) * 0.25, 964)
        line_(c, [root, ((x + root[0]) / 2 + 24, (y + 964) / 2), (x, y)], 10, NERVE)
        p = 1 + glow * 0.22 * math.sin(t * 8 + i)
        sheet(c, oval(x, y, 26 * p, 26 * p, 1, 452 + i, 24), NERVE, 6)


def c_tongue(c, t, age):
    def inner():
        tongue(c, t, clamp((age - 0.6) / 0.5))
        label(c, 'nerve endings', 372, 370, 455, 492, age - 0.7, 460, 52)
        strip(c, 'to your brain', 700, 890, 50, ease_back(clamp((age - 1.6) / 0.3)), 3, seed=461)
    frame_card(c, '#f2ddc4', 63, inner)


def gate(c, t, open_, menthol=0.0, ions=0.0, seed=470):
    """Cut-away of one sensor: cell wall, two gate halves; open_ 0..1; menthol = piece docking on the side."""
    for x in range(176, 934, 52):
        for yy, sg in ((590, 1), (710, -1)):
            if 420 < x < 660: continue
            line_(c, [(x, yy), (x, yy + 44 * sg)], 8, '#b98a5a')
            sheet(c, oval(x, yy, 22, 22, 0.8, x + yy, 20), '#d9a86c', 5)
    for sg in (-1, 1):
        cx = 540 + sg * (62 + 46 * open_)
        sheet(c, jag([(cx - 56, 540), (cx + 56, 556), (cx + 48, 760), (cx - 48, 744)] if sg < 0 else
                     [(cx - 56, 556), (cx + 56, 540), (cx + 48, 744), (cx - 48, 760)], 2.5, 22, seed + sg), '#3d5a80', 12)
    for i in range(5):
        u = (t * 1.3 + i / 5) % 1
        if ions > 0 and open_ > 0.4:
            sheet(c, oval(540 + math.sin(i * 7) * 16, 430 + 420 * u, 17, 17, 0.5, seed + 10 + i, 20), NERVE, 5)
        elif ions >= 0:
            sheet(c, oval(420 + i * 62, 450 + math.sin(t * 3 + i) * 12, 17, 17, 0.5, seed + 10 + i, 20), NERVE, 5)
    if menthol > 0:
        k = ease_out(clamp(menthol))
        x = lerp(880, 694 + 46 * open_, k); y = lerp(400, 640, k)
        sheet(c, hexa(x, y, 50, 20 + (1 - k) * 200, seed + 30), ICE, 10)


def c_gate(c, t, age):
    def inner():
        gate(c, t, 0.0)
        label(c, 'cold sensor', 340, 380, 470, 560, age - 0.5, 480, 56)
        strip(c, 'its name: TRPM8', 560, 880, 52, ease_back(clamp((age - 1.6) / 0.3)), -2, seed=481)
    frame_card(c, '#e9c46a', 64, inner)


def c_thresh(c, t, age):
    def inner():
        u = ease_in_out(clamp((age - 0.8) / 2.0))
        thermo(c, 290, 330, 830, lerp(0.85, 0.3, u), 490)
        y26 = lerp(780, 360, 0.45)
        line_(c, [(340, y26), (420, y26)], 12, TERRA)
        strip(c, '26°C / 79°F', 610, y26 + 18, 62, ease_back(clamp((age - 1.4) / 0.3)), -2, fg=TERRA, seed=495)
        strip(c, 'gate opens below', 610, y26 - 96, 48, ease_back(clamp((age - 0.4) / 0.3)), 2, seed=496)
        flake(c, 620, 760, 74 * ease_back(clamp((age - 2.2) / 0.4)), t, '#3d5a80', 14)
    frame_card(c, '#cfe0e8', 65, inner)


def c_warmshut(c, t, age):
    def inner():
        gate(c, t, 0.0, seed=500)
        strip(c, 'your mouth: about 37°C', 540, 370, 52, ease_back(clamp((age - 0.3) / 0.3)), -2, seed=510)
        strip(c, 'mostly SHUT', 540, 885, 66, ease_back(clamp((age - 1.6) / 0.3), 2.2), 3, fg=TERRA, seed=511)
    frame_card(c, '#31456b', 66, inner)


def c_dock(c, t, age):
    def inner():
        gate(c, t, 0.0, menthol=(age - 0.2) / 0.9, seed=520)
        strip(c, 'menthol', 760, 340, 52, ease_back(clamp((age - 0.3) / 0.3)), 3, seed=530)
        a = ease_back(clamp((age - 1.4) / 0.3), 2)
        if a > 0:
            arrow(c, 300, 840 - 40 * clamp((age - 1.4) / 1.0), -90, a, TERRA, 531)
            strip(c, 'trigger point UP', 610, 885, 54, a, -2, fg=TERRA, seed=532)
    frame_card(c, '#a9c7b5', 67, inner)


def c_open(c, t, age):
    def inner():
        o = ease_back(clamp((t - at(7, 0.35)) / 0.35), 2)
        gate(c, t, max(0.0, o), menthol=1.0, ions=1.0, seed=540)
        burst(c, 390, 380, 'OPEN!', 74, ease_back(clamp((t - at(7, 0.35)) / 0.25), 2.4), colr='#2f6f6a', seed=550)
        strip(c, 'even at 37°C', 540, 885, 62, ease_back(clamp((age - 1.3) / 0.3)), -2, seed=551)
    frame_card(c, '#e9c46a', 68, inner)


def brain(c, x, y, s, seed):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (dx, dy, r) in enumerate(((-110, 0, 100), (-40, -70, 100), (70, -68, 104), (135, 10, 92), (40, 40, 112), (-60, 55, 92))):
        sheet(c, oval(dx, dy, r, r * 0.86, 3, seed + i, 36), '#d98a9b' if i % 2 else '#e6a0ae', 7)
    for pts in (((-150, -20), (-90, -40), (-60, 0), (0, -20)), ((10, -110), (30, -60), (90, -60), (110, -20)), ((-40, 60), (10, 30), (60, 70), (130, 40))):
        line_(c, list(pts), 10, '#a95a6e')
    c.restore()


def c_brain(c, t, age):
    def inner():
        brain(c, 610, 500, 1.1, 560)
        line_(c, [(230, 950), (300, 790), (440, 700), (540, 600)], 18, NERVE)
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            x, y = lerp(230, 540, u), lerp(950, 600, u)
            sheet(c, oval(x, y, 24, 24, 0.6, 570 + i, 20), CREAM, 5)
        burst(c, 660, 820, 'COLD!', 96, ease_back(clamp((t - at(8, 0.7)) / 0.25), 2.6), colr='#3d5a80', seed=575)
    frame_card(c, '#e8b7a0', 69, inner)


def ice_cube(c, x, y, s, t, seed):
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 2) * 5); c.scale(s, s)
    sheet(c, rect(-90, -90, 90, 90, 4, seed), ICE, 12)
    line_(c, [(-55, -30), (-55, -60), (-20, -60)], 12, '#ffffff')
    c.restore()


def c_same(c, t, age):
    def inner():
        ice_cube(c, 340, 470, 1.1, t, 580)
        leaf(c, 740, 470, 0.72, -20, 581)
        for x, k0 in ((340, 0.6), (740, 1.0)):
            a = ease_back(clamp((age - k0) / 0.3), 2)
            if a > 0: arrow(c, x + (540 - x) * 0.25, 640, 45 if x < 540 else 135, a * 0.9, '#2f6f6a', int(x))
        strip(c, '"cold!"', 540, 790, 80, ease_back(clamp((age - 1.4) / 0.3), 2.4), -3, fg=TERRA, seed=585)
        strip(c, 'same signal', 540, 900, 52, ease_back(clamp((age - 1.9) / 0.3)), 2, seed=586)
    frame_card(c, '#cfd8c3', 70, inner)


def glass(c, x, y, t, seed):
    body = jag([(x - 140, y - 220), (x + 140, y - 220), (x + 105, y + 200), (x - 105, y + 200)], 2, 26, seed)
    sheet(c, body, '#e8f4f8', 14)
    sheet(c, jag([(x - 122, y - 110 + math.sin(t * 2) * 8), (x + 122, y - 110 - math.sin(t * 2) * 8), (x + 97, y + 180), (x - 97, y + 180)], 2, 26, seed + 1), '#8fc3dd', 0)


def c_water(c, t, age):
    def inner():
        glass(c, 540, 620, t, 590)
        for i, (x, y) in enumerate(((270, 420), (820, 380), (260, 760), (830, 700), (760, 560))):
            flake(c, x, y, 34 * ease_back(clamp((age - 0.6 - i * 0.15) / 0.3)), t + i, CREAM, 9)
        strip(c, 'extra ICY', 540, 900, 72, ease_back(clamp((t - at(10, 0.55)) / 0.3), 2.4), -3, fg=TERRA, seed=595)
    frame_card(c, '#31456b', 71, inner)


def c_primed(c, t, age):
    def inner():
        gate(c, t, 1.0, menthol=1.0, ions=1.0, seed=600)
        strip(c, 'menthol', 360, 380, 60, ease_back(clamp((age - 0.2) / 0.3)), -3, seed=610)
        strip(c, '+ cool water', 700, 470, 60, ease_back(clamp((t - at(11, 0.55)) / 0.3)), 3, fg='#3d5a80', seed=611)
        strip(c, 'double cold signal', 540, 885, 56, ease_back(clamp((t - at(11, 0.75)) / 0.3)), -2, fg=TERRA, seed=612)
    frame_card(c, '#cfd8c3', 72, inner)


def chili(c, x, y, s, rot, seed):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    sheet(c, tube((-160, -60), (20, -40), (200, 110), 84, 8, bulge=0.3), '#c93a2b', 14)
    sheet(c, oval(-162, -62, 62, 52, 2, seed, 30), MINT_D, 8)
    line_(c, [(-180, -80), (-230, -150), (-200, -180)], 22, MINT_D)
    c.restore()


def flame(c, x, y, s, t, seed):
    if s <= 0: return
    w = math.sin(t * 11 + seed) * 8
    sheet(c, jag([(x - 50 * s, y), (x - 34 * s, y - 70 * s), (x + w, y - 140 * s), (x + 40 * s, y - 64 * s), (x + 50 * s, y), (x, y + 36 * s)], 2, 18, seed), '#e0892e', 6)
    sheet(c, jag([(x - 24 * s, y), (x + w * 0.6, y - 72 * s), (x + 24 * s, y), (x, y + 20 * s)], 1, 14, seed + 1), NERVE, 3)


def c_chili(c, t, age):
    def inner():
        chili(c, 500, 560, 1.35, -8 + math.sin(t * 2.4) * 3, 620)
        for i, (x, y) in enumerate(((270, 820), (420, 880), (760, 420))):
            flame(c, x, y, ease_back(clamp((age - 0.8 - i * 0.25) / 0.35), 2), t, 630 + i * 3)
        strip(c, 'heat sensor', 640, 800, 58, ease_back(clamp((t - at(12, 0.45)) / 0.3)), 3, seed=640)
        strip(c, 'the opposite trick', 450, 350, 54, ease_back(clamp((age - 0.2) / 0.3)), -3, seed=641)
    frame_card(c, '#f2ddc4', 73, inner)


def c_nobel(c, t, age):
    def inner():
        for sg in (-1, 1):
            sheet(c, jag([(540 + sg * 20, 520), (540 + sg * 150, 290), (540 + sg * 240, 290), (540 + sg * 90, 560)], 2, 26, 650 + sg), '#b4485a', 8)
        k = ease_back(clamp((age - 0.4) / 0.4), 2)
        if k > 0:
            c.save(); c.translate(540, 650); c.rotate(math.sin(t * 2) * 5); c.scale(k, k)
            sheet(c, oval(0, 0, 175, 175, 3, 655, 60), '#e0b23c', 14)
            sheet(c, oval(0, 0, 132, 132, 2, 656, 60), '#f2d36b', 0)
            text(c, '2021', 0, 30, 92, INK); c.restore()
        strip(c, 'Nobel Prize', 540, 910, 70, ease_back(clamp((t - at(13, 0.6)) / 0.3), 2.2), -2, fg=TERRA, seed=660)
    frame_card(c, '#d9c8e0', 74, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('same temperature', 420, 0.2, '#3d5a80'), ('a fooled sensor', 610, at(14, 0.45) - S[14], '#2f6f6a'),
                                                 ('your brain believes', 800, at(14, 0.7) - S[14], '#b4485a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5, -1)[i]); c.scale(k, k)
            sheet(c, rect(-350, -76, 350, 76, 3, 670 + i), CREAM, 12)
            sheet(c, oval(-278, 0, 48, 48, 1.5, 674 + i), colr, 6)
            text(c, str(i + 1), -278, 22, 60, CREAM); text(c, s_, 50, 19, 52, INK); c.restore()
    frame_card(c, '#33566f', 75, inner)


def c_outro(c, t, age):
    def inner():
        leaf(c, 360, 520, 0.8, -20 + math.sin(t * 2) * 3, 680)
        glass(c, 730, 580, t, 681)
        strip(c, 'try it!', 380, 370, 66, ease_back(clamp((age - 0.6) / 0.3), 2.2), -3, seed=685)
        k = ease_back(clamp((t - at(15, 0.75)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 890, 90, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=686)
    frame_card(c, '#a9c7b5', 76, inner)


CARDS = [(0.0, c_hook), (S[1] - 0.1, c_menthol), (S[2] - 0.1, c_tongue), (S[3] - 0.1, c_gate), (S[4] - 0.1, c_thresh),
         (S[5] - 0.1, c_warmshut), (S[6] - 0.1, c_dock), (S[7] - 0.1, c_open), (S[8] - 0.1, c_brain), (S[9] - 0.1, c_same),
         (S[10] - 0.1, c_water), (S[11] - 0.1, c_primed), (S[12] - 0.1, c_chili), (S[13] - 0.1, c_nobel),
         (S[14] - 0.1, c_recap), (S[15] - 0.1, c_outro)]
BADGES = [(S[3], S[6], 1), (S[6], S[8], 2), (S[8], S[10], 3)]  # sensor, menthol, brain
# colour mood at the turning points only: the trick, the brain cannot tell, the chili
WASHES = [(S[6], S[8] - 0.15, '#2f6f6a'), (S[9], S[10] - 0.15, '#3d5a80'), (S[12], S[13] - 0.15, '#b9503c')]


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
    hook_title(c, t, ('WHY IS MINT', 'ICE COLD?'), at(0, 0.55) - 0.2)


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
    put(POP, pop(), 0.35); put(POP + 0.06, lib.sfx('ding'), 0.14); put(at(15, 0.75), pop(), 0.22)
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
        times = times[:]
        times.sort()
        times = [0.0] + times[1:]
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
