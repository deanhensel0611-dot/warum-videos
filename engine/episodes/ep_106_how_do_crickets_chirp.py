"""Look v3 (paper collage): How do noisy crickets chirp with their wings?

python3 engine/episodes/ep_106_how_do_crickets_chirp.py <out_dir> stills|video

Facts checked 2026-12-15:
- Sound = plectrum (scraper) of one forewing drawn over the file of the other; sound only while the wings close;
  one tooth = one cycle of sound; T. oceanicus file 252 +- 15 teeth; song ~ 4.8 kHz; wing regions resonate and amplify.
  https://cob.silverchair.com/jeb/article/206/9/1479/14672/Wing-resonances-in-the-Australian-field-cricket
  https://www.frontiersin.org/articles/10.3389/fevo.2021.647786  (field crickets ~5 kHz; males call females)
- Ears (tympana) on the front legs: https://pmc.ncbi.nlm.nih.gov/articles/PMC5435688
- Temperature: NOAA, chirps in 15 s + 40 = rough deg F; species and place change the formula.
  https://www.noaa.gov/education/explainers/can-crickets-tell-temperature-answer-is-in-their-chirp
"""
import os, sys, math, random, subprocess, multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np, skia
import lib
from paper import *
from paper import _solve
from look import tube, wrist_for

FPS = 30
TITLE = 'How_Do_Crickets_Chirp'  # output file name
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
LINES = [
    "That chirp at night? A cricket doesn't sing with its mouth.",
    "It plays its wings, a bit like running a finger along a comb.",
    "Under one front wing sits a row of tiny teeth, called the file.",
    "Some field crickets have about two hundred and fifty of them.",
    "The other wing has a hard edge, called the scraper.",
    "As the wings close, the scraper clicks past tooth after tooth, about five thousand a second.",
    "Parts of the wings vibrate along and make it louder, like the body of a guitar.",
    "Each closing makes one short pulse. A few quick pulses make one chirp.",
    "Usually only males do this, mostly to call females.",
    "And a cricket's ears are on its front legs.",
    "So they aren't rubbing their legs together. That is more of a grasshopper thing.",
    "Here's the wild part: warmer nights make crickets chirp faster.",
    "Count the chirps in fifteen seconds, then add forty.",
    "That's roughly the temperature in Fahrenheit, though it depends on the species.",
    "So remember: a file, a scraper, and wings that boost the sound.",
    "Next time you hear one, start counting. Follow for more.",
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
    (0.0, 'rest', 'neutral', F), (S[0] + 0.1, 'ears', 'wow', UP), (at(0, 0.5), 'think', 'think', F),
    (S[1], 'pointup', 'smile', UP), (at(1, 0.55), 'shrug', 'neutral', F),
    (S[2], 'point', 'neutral', UP), (at(2, 0.6), 'open', 'think', F),
    (S[3], 'open', 'neutral', F), (at(3, 0.45), 'wow', 'wow', UP),
    (S[4], 'pointup', 'neutral', F), (at(4, 0.55), 'point', 'think', UP),
    (S[5], 'open', 'neutral', UP), (at(5, 0.6), 'wow', 'wow', UP),
    (S[6], 'open', 'smile', F), (at(6, 0.55), 'point', 'neutral', UP),
    (S[7], 'point', 'think', UP), (at(7, 0.55), 'open', 'smile', F),
    (S[8], 'point', 'neutral', UP), (at(8, 0.55), 'pointup', 'smile', F),
    (S[9], 'ears', 'wow', F), (at(9, 0.7), 'open', 'smile', F),
    (S[10], 'stop', 'neutral', F), (at(10, 0.5), 'shrug', 'think', F),
    (S[11], 'pointup', 'wow', UP), (at(11, 0.55), 'rest', 'wince', F),
    (S[12], 'pointup', 'neutral', F), (at(12, 0.55), 'shrug', 'think', F),
    (S[13], 'open', 'smile', F), (at(13, 0.55), 'shrug', 'neutral', F),
    (S[14], 'pointup', 'neutral', F), (at(14, 0.5), 'open', 'smile', F),
    (S[15], 'ears', 'smile', UP), (at(15, 0.55), 'point', 'wow', UP), (at(15, 0.85), 'open', 'smile', F),
])

# layouts: presenter (x, y, scale) around (540, 1920), card (centre y, scale), caption y
LAYOUT = {'split': ((540, 1865, 1.0), (615, 1.0), 1085), 'host': ((540, 1965, 1.3), (452, 0.8), 852),
          'card': ((540, 2760, 1.0), (850, 1.2), 1440)}
CUTS = [(0.0, 'split'), (at(0, 0.55), 'host'), (S[1], 'split'), (S[3], 'split'), (S[5], 'split'), (S[8], 'split'), (at(8, 0.6), 'host'), (S[9], 'split'),
        (S[11], 'host'), (S[12], 'split'), (S[14], 'split'), (S[15], 'split')]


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


BROWN, BROWN_D, WING, WING_L = '#6b4530', '#432a1e', '#a9774c', '#d2a873'
GRASS, NIGHT = '#8fae6a', '#31456b'


def line_(c, pts, w, colr):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    q_ = P(color=col(colr), stroke=w); q_.setStrokeCap(skia.Paint.kRound_Cap); q_.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(p, q_)


def waves(c, x, y, t, ang, k=1.0, colr=CREAM, n=3, gap=40):
    for i in range(n):
        u = (t * 1.6 + i / n) % 1
        r = 30 + u * gap * n
        a = int(255 * k * (1 - u))
        if a > 0:
            c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), ang - 34, 68, False, P(color=col(colr, a), stroke=12))


def cricket(c, x, y, s, t, sing=0.0, female=False, flip=False):
    """Side view facing right, (x, y) = body centre; feet at about y + 120*s."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    sway = math.sin(t * 2.1) * 8
    for k_, (ax, ay, lx_, ly_) in enumerate(((150, -60, 330, -170), (150, -50, 345, -60))):
        a = skia.Path(); a.moveTo(ax, ay); a.quadTo(ax + 80, ay - 150 + k_ * 60, lx_, ly_ + sway * (1 - 2 * k_))
        c.drawPath(a, P(color=col(BROWN_D), stroke=7))
    line_(c, [(40, 20), (96, 62), (84, 122), (112, 124)], 18, BROWN_D)   # middle leg
    line_(c, [(120, 6), (188, 52), (196, 122), (228, 122)], 18, BROWN_D)  # front leg
    if female:
        line_(c, [(-180, 30), (-340, 74)], 13, BROWN_D)
    sheet(c, oval(-70, 10, 150, 68, 2, 401), BROWN, 9)
    for i in range(4):
        line_(c, [(-150 + i * 42, -18), (-162 + i * 42, 58)], 6, BROWN_D)
    lift = sing * (20 + 12 * math.sin(t * 34))
    c.save(); c.translate(80, -44); c.rotate(lift if not female else 0)
    if female:
        sheet(c, jag([(0, 0), (-60, -30), (-150, -4), (-110, 26), (-10, 30)], 1.5, 24, 402), WING, 7)
    else:
        sheet(c, jag([(0, 0), (-70, -52), (-190, -42), (-270, 4), (-180, 34), (-30, 34)], 1.5, 24, 402), WING, 9)
        line_(c, [(-20, 4), (-120, -22), (-230, 0)], 6, BROWN_D); line_(c, [(-60, 16), (-150, 6), (-200, 16)], 5, BROWN_D)
    c.restore()
    sheet(c, oval(100, -16, 62, 56, 1.5, 403), BROWN_D, 7)
    sheet(c, oval(160, -30, 54, 52, 1.5, 404), BROWN, 8)
    sheet(c, oval(176, -44, 15, 17, 0.5, 405, 24), INK, 3, 50, False); c.drawCircle(171, -50, 5, P(color=col('#ffffff')))
    line_(c, [(196, -6), (214, 16)], 9, BROWN_D)
    # big hind leg
    sheet(c, tube((-20, 30), (-100, -50), (-170, -92), 36, 17, bulge=0.25), BROWN, 9)
    line_(c, [(-170, -92), (-212, 116), (-168, 122)], 17, BROWN_D)
    c.restore()


def night(c, t, ground=True):
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(NIGHT)))
    sheet(c, oval(810, 390, 70, 70, 1.5, 410), '#f2e3b3', 10)
    rnd = random.Random(12)
    for i in range(16):
        x, y = rnd.uniform(170, 910), rnd.uniform(290, 620)
        r = 4 + 3 * abs(math.sin(t * 2.2 + i))
        c.drawCircle(x, y, r, P(color=col(CREAM, 190)))
    if ground:
        sheet(c, jag([(146, 760), (330, 725), (560, 765), (760, 730), (934, 755), (934, 964), (146, 964)], 5, 24, 411), GRASS, 10)
        for i in range(12):
            x = 165 + i * 68; h = 70 + (i * 37) % 60; sw = math.sin(t * 1.8 + i) * 9
            sheet(c, jag([(x - 14, 964), (x + sw, 964 - h - 40), (x + 16, 964)], 1.5, 24, 412 + i), '#5f8550', 5)


def c_night(c, t, age):
    def inner():
        night(c, t)
        cricket(c, 500, 690, 1.15, t, sing=1.0)
        waves(c, 470, 560, t, 250, 1.0)
        for i, (x, y, rot) in enumerate(((290, 420, -8), (520, 340, 5), (575, 448, -3))):
            when = 0.15 + i * 0.45
            strip(c, 'chirp', x, y, 52, ease_back(clamp((age - when) / 0.25), 2.6), rot, seed=420 + i)
        k = ease_back(clamp((t - at(0, 0.55)) / 0.3), 2.4)
        if k > 0:
            strip(c, 'not the mouth', 680, 900, 48, k, -3, fg=TERRA, seed=424)
            c.drawLine(760, 850, 745, 725, P(color=col(CREAM), stroke=7))
            c.save(); c.translate(732, 668); c.scale(k, k)
            line_(c, [(-34, -34), (34, 34)], 18, TERRA); line_(c, [(34, -34), (-34, 34)], 18, TERRA); c.restore()
    frame_card(c, NIGHT, 61, inner)


def c_comb(c, t, age):
    def inner():
        sheet(c, rect(190, 620, 890, 720, 3, 430), '#2f6f6a', 14)
        for i in range(21):
            x = 208 + i * 33
            sheet(c, jag([(x, 712), (x + 18, 712), (x + 16, 850), (x + 4, 850)], 1, 24, 431 + i), '#2f6f6a', 5)
        u = (age * 0.55) % 1
        fx = 250 + 560 * ease_in_out(u)
        wr = wrist_for('point', fx, 862, 0.95, -16, False)
        paper_hand(c, wr, -16, 'point', False, 0.95)
        waves(c, fx, 800, t, 270, 1.0, INK, 3, 46)
        strip(c, 'run a finger', 520, 420, 62, ease_back(clamp((age - 0.4) / 0.3)), -3, seed=455)
        strip(c, 'prrrrrt', 700, 540, 54, ease_back(clamp((age - 1.3) / 0.3)), 4, fg=TERRA, seed=456)
    frame_card(c, '#e9c46a', 62, inner)


def wing_shape(c, dx, dy, s, fill, seed):
    pts = [(-330, 30), (-270, -110), (-60, -180), (180, -150), (330, -40), (300, 70), (110, 140), (-170, 130)]
    sheet(c, jag([(dx + x * s, dy + y * s) for x, y in pts], 3, 26, seed), fill, 14)


def veins(c, dx, dy, s=1.0):
    for pts in ([(-300, 20), (-120, -90), (110, -120), (290, -30)], [(-300, 40), (-60, -20), (130, -30), (300, 30)],
                [(-200, 100), (-10, 70), (190, 80)]):
        line_(c, [(dx + x * s, dy + y * s) for x, y in pts], 9 * s, BROWN)


def teeth(c, x0, y, n, pitch, h, hot=-1.0, colr=BROWN_D):
    sheet(c, rect(x0 - 14, y - 16, x0 + n * pitch + 6, y + 10, 1.5, 470), colr, 8)
    for i in range(n):
        x = x0 + i * pitch
        lit = 0 <= hot - i < 2.2
        sheet(c, jag([(x, y + 6), (x + pitch * 0.86, y + 6), (x + pitch * 0.62, y + h), (x + pitch * 0.18, y + h * 0.82)], 0.7, 16, 471 + i),
              TERRA if lit else colr, 4)


def c_file(c, t, age):
    def inner():
        wing_shape(c, 540, 600, 1.08, WING_L, 460); veins(c, 540, 560, 1.0)
        k = ease_out(clamp((age - 0.5) / 0.7))
        teeth(c, 330, 690, max(1, int(17 * k)), 25, 52)
        label(c, 'front wing, underside', 540, 360, 480, 470, age - 0.4, 480, 46)
        label(c, 'the FILE', 640, 900, 590, 735, t - at(2, 0.68), 481, 58, rot=2)
    frame_card(c, '#a9c7b5', 63, inner)


def c_count(c, t, age):
    def inner():
        wing_shape(c, 540, 640, 1.7, WING_L, 462)
        sl = (age * 130) % 46
        teeth(c, 80 - sl, 600, 21, 46, 110)
        n = int(lerp(60, 250, ease_out(clamp((age - 0.2) / 1.8))))
        sheet(c, oval(540, 410, 210, 118, 3, 482), CREAM, 12)
        text(c, f'~{n}', 540, 446, 120, TERRA)
        strip(c, 'tiny teeth', 540, 870, 66, ease_back(clamp((age - 1.4) / 0.3)), -3, seed=483)
    frame_card(c, '#a9c7b5', 64, inner)


def blade(c, x, y, seed=490):
    """Scraper: hard edge on the other wing, tip pointing up at (x, y)."""
    sheet(c, jag([(x, y), (x + 46, y + 56), (x + 190, y + 130), (x + 180, y + 230), (x - 170, y + 230), (x - 190, y + 140), (x - 46, y + 60)], 2, 24, seed), WING, 14)
    sheet(c, jag([(x, y), (x + 34, y + 48), (x - 34, y + 48)], 0.6, 14, seed + 1), TERRA, 5)


def c_scraper(c, t, age):
    def inner():
        wing_shape(c, 540, 420, 1.0, WING_L, 463)
        teeth(c, 290, 500, 20, 25, 58)
        dy = 120 * (1 - ease_back(clamp((age - 0.3) / 0.5), 1.4))
        blade(c, 540 + math.sin(t * 3) * 22, 590 + dy)
        label(c, 'file', 280, 340, 330, 488, age - 0.2, 492, 48)
        label(c, 'the SCRAPER', 660, 900, 560, 625, age - 1.3, 493, 58, rot=2)
    frame_card(c, '#e8b7a0', 65, inner)


def c_strike(c, t, age):
    def inner():
        x = 250 + ((age * 0.75) % 1) * 560
        teeth(c, 190, 500, 16, 44, 100, hot=(x - 190) / 44)
        blade(c, x, 590)
        waves(c, x, 560, t, 270, 1.0, INK, 4, 52)
        arrow(c, 540, 885, 0, 1.3, '#2f6f6a', 494)
        strip(c, 'wings closing', 330, 900, 42, ease_back(clamp((age - 0.3) / 0.3)), -3, seed=495)
        burst(c, 540, 385, '5,000 a second', 58, ease_back(clamp((t - at(5, 0.68)) / 0.25), 2.4), seed=496, rot=-4)
    frame_card(c, '#f2ddc4', 66, inner)


def c_loud(c, t, age):
    def inner():
        k = ease_in_out(clamp((age - 0.8) / 1.6))
        waves(c, 540, 610, t, 180, k, CREAM, 4, 95); waves(c, 540, 610, t, 0, k, CREAM, 4, 95)
        waves(c, 540, 610, t, 270, k, CREAM, 4, 85)
        shake = math.sin(t * 45) * 3 * k
        wing_shape(c, 540 + shake, 640, 0.86, WING_L, 464); veins(c, 540 + shake, 620, 0.8)
        for i, (x, y, rx, ry) in enumerate(((470, 640, 74, 54), (640, 610, 62, 46))):
            p = 1 + 0.12 * math.sin(t * 14 + i)
            sheet(c, oval(x + shake, y, rx * p, ry * p, 2, 500 + i), '#f1d9a6', 6)
        strip(c, 'wing vibrates', 540, 860, 52, ease_back(clamp((age - 0.4) / 0.3)), -2, seed=503)
        burst(c, 390, 390, 'LOUDER', 62, ease_back(clamp((t - at(6, 0.45)) / 0.25), 2.4), seed=504, rot=-6)
    frame_card(c, '#2f6f6a', 67, inner)


def c_pulse(c, t, age):
    def inner():
        ph = (age * 2.2) % 1
        a = 4 + 30 * (1 - clamp(ph * 1.8))
        sheet(c, oval(540, 440, 56, 130, 2, 512), BROWN_D, 9)
        for sg in (-1, 1):
            c.save(); c.translate(540 + sg * 16, 362); c.rotate(-sg * a)
            sheet(c, jag([(0, 0), (sg * 78, 34), (sg * 92, 150), (sg * 48, 218), (sg * 2, 190), (-sg * 14, 60)], 2, 24, 510 + sg), WING_L if sg < 0 else WING, 10)
            line_(c, [(sg * 10, 30), (sg * 50, 110), (sg * 44, 185)], 7, BROWN)
            c.restore()
        sheet(c, oval(540, 322, 48, 42, 1, 513), BROWN, 8)
        for sg in (-1, 1):
            line_(c, [(540 + sg * 24, 296), (540 + sg * 110, 280), (540 + sg * 200, 310)], 6, BROWN_D)
        strip(c, 'wings close', 790, 450, 40, 1.0, 4, seed=525)
        line_(c, [(190, 780), (890, 780)], 8, INK)
        for i in range(4):
            k = ease_back(clamp((age - 0.5 - i * 0.45) / 0.22), 2.4)
            if k <= 0: continue
            x = 270 + i * 180
            c.save(); c.translate(x, 780); c.scale(k, k)
            sheet(c, oval(0, 0, 44, 92, 2, 514 + i), TERRA, 8)
            text(c, 'pulse', 0, 140, 34, INK); c.restore()
        k = ease_back(clamp((t - at(7, 0.68)) / 0.3), 2)
        if k > 0:
            line_(c, [(220, 670), (220, 645), (850, 645), (850, 670)], 10, '#2f6f6a')
            strip(c, '= one CHIRP', 540, 640, 60, k, -2, fg=TERRA, seed=520)
    frame_card(c, '#cfd8c3', 68, inner)


def heart(c, x, y, s, seed):
    p = skia.Path(); p.moveTo(x, y + 30 * s)
    p.cubicTo(x - 70 * s, y - 16 * s, x - 34 * s, y - 66 * s, x, y - 24 * s)
    p.cubicTo(x + 34 * s, y - 66 * s, x + 70 * s, y - 16 * s, x, y + 30 * s); p.close()
    sheet(c, p, TERRA, 6)


def c_male(c, t, age):
    def inner():
        night(c, t)
        cricket(c, 330, 730, 0.75, t, sing=1.0)
        cricket(c, lerp(1000, 735, ease_out(clamp((age - 0.5) / 1.6))), 730, 0.75, t, female=True, flip=True)
        waves(c, 360, 640, t, 330, 1.0, CREAM, 4, 80)
        for i in range(3):
            u = ((age * 0.5 + i / 3) % 1)
            if age > 1.6: heart(c, 560 + math.sin(u * 6 + i) * 24, 640 - 220 * u, 0.7 * (1 - u * 0.5), 530 + i)
        strip(c, 'male: sings', 370, 380, 54, ease_back(clamp((age - 0.2) / 0.3)), -3, seed=533)
        strip(c, 'female: listens', 660, 500, 54, ease_back(clamp((age - 1.4) / 0.3)), 3, seed=534)
    frame_card(c, NIGHT, 69, inner)


def c_ears(c, t, age):
    def inner():
        sheet(c, tube((190, 330), (330, 430), (480, 560), 74, 50, bulge=0.15), BROWN, 14)
        sheet(c, tube((480, 560), (560, 680), (640, 860), 56, 34, bulge=0.05), BROWN, 14)
        sheet(c, oval(480, 560, 54, 54, 1.5, 540), BROWN_D, 8)
        line_(c, [(640, 860), (720, 920), (790, 915)], 28, BROWN_D)
        p = 1 + 0.06 * math.sin(t * 8)
        c.save(); c.translate(545, 668); c.rotate(-30)
        sheet(c, oval(0, 0, 27 * p, 58 * p, 0.8, 541), '#f1d9a6', 5); c.restore()
        k = ease_back(clamp((age - 0.8) / 0.3), 2)
        if k > 0:
            ring = skia.Path(); ring.addCircle(545, 668, 100 * k); c.drawPath(ring, P(color=col(TERRA), stroke=16))
        for i in range(3):
            u = (t * 0.9 + i / 3) % 1
            r = 250 - 130 * u
            c.drawArc(skia.Rect(545 - r, 668 - r, 545 + r, 668 + r), -34, 62, False, P(color=col(INK, int(230 * u)), stroke=12))
        label(c, 'front leg', 700, 390, 400, 500, age - 0.3, 542, 48, rot=2)
        label(c, 'an EAR!', 380, 870, 500, 700, age - 1.2, 543, 66)
    frame_card(c, '#d9c8e0', 70, inner)


def c_hopper(c, t, age):
    def inner():
        c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col('#8fc3dd')))
        sheet(c, jag([(146, 800), (420, 770), (700, 810), (934, 780), (934, 964), (146, 964)], 5, 24, 550), GRASS, 10)
        x, y = 520, 650
        sheet(c, oval(x - 40, y, 250, 70, 2, 551), '#5f9a4a', 10)
        sheet(c, jag([(x + 90, y - 50), (x - 80, y - 110), (x - 320, y - 40), (x - 140, y + 6)], 2, 26, 552), '#86b866', 8)
        sheet(c, oval(x + 225, y - 30, 78, 76, 2, 553), '#6fae55', 9)
        sheet(c, oval(x + 252, y - 50, 18, 24, 0.5, 554, 24), INK, 3, 50, False)
        for dx_ in (60, 170):
            line_(c, [(x + dx_, y + 40), (x + dx_ + 50, y + 90), (x + dx_ + 46, y + 140)], 18, '#3f6f34')
        line_(c, [(x + 260, y - 90), (x + 330, y - 220)], 8, '#3f6f34')
        r = math.sin(t * 16) * 26
        sheet(c, tube((x - 30, y + 30), (x - 130, y - 60 + r * 0.6), (x - 210, y - 120 + r), 40, 18, bulge=0.2), '#3f7d34', 9)
        line_(c, [(x - 210, y - 120 + r), (x - 250, y + 140), (x - 195, y + 148)], 18, '#3f6f34')
        waves(c, x - 140, y - 90, t, 260, 1.0, CREAM, 3, 46)
        strip(c, 'grasshopper', 620, 370, 60, ease_back(clamp((t - at(10, 0.55)) / 0.3), 2.2), 3, seed=556)
        k = ease_back(clamp((age - 0.2) / 0.3), 2)
        strip(c, 'cricket legs', 360, 900, 50, k, -3, seed=557)
        strip(c, 'NOPE', 690, 900, 58, ease_back(clamp((age - 0.9) / 0.25), 2.6), 4, bg=TERRA, fg=CREAM, seed=558)
    frame_card(c, '#8fc3dd', 71, inner)


def thermo(c, x, level, seed):
    sheet(c, rect(x - 40, 340, x + 40, 800, 2, seed), CREAM, 10)
    sheet(c, oval(x, 820, 68, 68, 1.5, seed + 1), CREAM, 10)
    sheet(c, oval(x, 820, 46, 46, 1, seed + 2), TERRA, 0)
    sheet(c, rect(x - 17, lerp(770, 380, level), x + 17, 800, 1, seed + 3), TERRA, 0)


def c_warm(c, t, age):
    def inner():
        k = ease_in_out(clamp((age - 0.8) / 1.8))
        thermo(c, 290, 0.2 + 0.65 * k, 560)
        cricket(c, 620, 660, 0.85, t, sing=1.0)
        waves(c, 600, 560, t * (1 + 1.4 * k), 270, 1.0, INK, 3, 55)
        strip(c, 'warmer', 600, 390, 66, ease_back(clamp((age - 0.3) / 0.3)), -3, seed=565)
        strip(c, 'faster chirps', 640, 870, 62, ease_back(clamp((t - at(11, 0.6)) / 0.3)), 3, fg=TERRA, seed=566)
    frame_card(c, '#f2ddc4', 72, inner)


def c_clock(c, t, age):
    def inner():
        u = clamp((age - 0.4) / 2.4)
        sheet(c, rect(330, 300, 390, 360, 1, 570), INK, 5)
        sheet(c, oval(360, 540, 185, 185, 2, 571, 60), CREAM, 14)
        arc = skia.Path(); arc.addArc(skia.Rect(210, 390, 510, 690), -90, 90 * u + 0.1)
        arc.lineTo(360, 540); arc.close(); c.drawPath(arc, P(color=col(TERRA, 210)))
        text(c, f'{int(round(15 * u))} s', 360, 660, 56, INK)
        sheet(c, oval(360, 540, 16, 16, 0.5, 572), INK, 3)
        n = int(30 * u)
        strip(c, 'count the chirps', 540, 745, 54, ease_back(clamp((age - 0.5) / 0.3)), -2, seed=575)
        sheet(c, rect(590, 410, 870, 670, 3, 573), CREAM, 12)
        text(c, str(n), 730, 575, 130, TERRA); text(c, 'chirps', 730, 645, 44, INK)
        burst(c, 540, 850, '+ 40', 92, ease_back(clamp((t - at(12, 0.7)) / 0.25), 2.6), colr='#2f6f6a', seed=574, rot=-5)
    frame_card(c, '#a9c7b5', 73, inner)


def c_formula(c, t, age):
    def inner():
        strip(c, 'for example', 540, 370, 48, ease_back(clamp((age - 0.1) / 0.3)), -2, seed=580)
        k = ease_back(clamp((age - 0.4) / 0.3), 2)
        if k > 0:
            c.save(); c.translate(540, 560); c.scale(k, k)
            sheet(c, rect(-350, -110, 350, 110, 3, 581), CREAM, 14)
            text(c, '30 + 40 = 70°F', 0, 32, 90, INK); c.restore()
        strip(c, 'about 21°C', 540, 760, 66, ease_back(clamp((age - 1.3) / 0.3)), 2, fg=TERRA, seed=582)
        strip(c, 'rough: species differ', 540, 890, 50, ease_back(clamp((t - at(13, 0.62)) / 0.3)), -2, seed=583)
    frame_card(c, '#e9c46a', 74, inner)


def c_recap(c, t, age):
    def inner():
        for i, (s_, y, when, colr) in enumerate((('a file of teeth', 420, 0.2, '#3d5a80'), ('a scraper', 610, at(14, 0.45) - S[14], '#b4485a'),
                                                 ('wings boost it', 800, at(14, 0.66) - S[14], '#2f6f6a'))):
            k = ease_back(clamp((age - when) / 0.3), 2)
            if k <= 0: continue
            c.save(); c.translate(540, y); c.rotate((-2, 1.5, -1)[i]); c.scale(k, k)
            sheet(c, rect(-340, -76, 340, 76, 3, 590 + i), CREAM, 12)
            sheet(c, oval(-262, 0, 50, 50, 1.5, 594 + i), colr, 6)
            text(c, str(i + 1), -262, 22, 62, CREAM); text(c, s_, 55, 20, 54, INK); c.restore()
    frame_card(c, '#e8b7a0', 75, inner)


def c_outro(c, t, age):
    def inner():
        night(c, t)
        cricket(c, 540, 690, 1.0, t, sing=1.0)
        waves(c, 510, 580, t, 250, 1.0)
        strip(c, 'start counting', 440, 410, 58, ease_back(clamp((age - 0.4) / 0.3), 2.2), -3, seed=596)
        k = ease_back(clamp((t - at(15, 0.7)) / 0.3), 2.4)
        strip(c, '+ Follow', 540, 890, 90, k * (1 + 0.03 * math.sin(t * 8)), -2, bg=TERRA, fg=CREAM, seed=597)
    frame_card(c, NIGHT, 76, inner)


CARDS = [(0.0, c_night), (S[1] - 0.1, c_comb), (S[2] - 0.1, c_file), (S[3] - 0.1, c_count), (S[4] - 0.1, c_scraper),
         (S[5] - 0.1, c_strike), (S[6] - 0.1, c_loud), (S[7] - 0.1, c_pulse), (S[8] - 0.1, c_male), (S[9] - 0.1, c_ears),
         (S[10] - 0.1, c_hopper), (S[11] - 0.1, c_warm), (S[12] - 0.1, c_clock), (S[13] - 0.1, c_formula),
         (S[14] - 0.1, c_recap), (S[15] - 0.1, c_outro)]
BADGES = [(S[2], S[4], 1), (S[4], S[6], 2), (S[6], S[8], 3)]  # file, scraper, louder
# colour mood at the turning points only (start, end, colour): the sound, the mix-up, the warm night
WASHES = [(S[5], S[6] - 0.15, '#2f6f6a'), (S[10], S[11] - 0.2, '#3d5a80'), (S[11], S[12] - 0.15, '#b9503c')]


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


# ---------------- sound: voice + paper slide/rustle, pop, ding, chime, a few quiet cricket chirps; no music ----------------
def chirp(n_pulses=4):
    """One field-cricket chirp: short pulses of a near-pure 4.8 kHz tone."""
    pn, gap = int(SR * 0.018), int(SR * 0.016)
    x = np.zeros(n_pulses * (pn + gap))
    for i in range(n_pulses):
        s = i * (pn + gap); x[s:s + pn] = np.sin(2 * np.pi * 4800 * np.arange(pn) / SR) * np.hanning(pn)
    return x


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
    put(at(5, 0.68), pop(), 0.35); put(at(5, 0.68) + 0.06, lib.sfx('ding'), 0.14); put(at(15, 0.7), pop(), 0.22)
    # cricket chirps only where a singing cricket is on screen, quiet under the voice
    for a_, b_, every in ((0.0, S[1], 0.62), (S[7], S[9], 0.8), (S[11], at(11, 0.55), 0.9), (at(11, 0.55), S[12], 0.42), (S[15], T, 0.62)):
        t_ = a_ + 0.05
        while t_ < b_ - 0.2:
            put(t_, chirp(), 0.035); t_ += every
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
        times += [at(0, 0.85), at(1, 0.3), at(5, 0.85), at(10, 0.85)]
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
