"""Episode 77 (EN, general audience): Why do we yawn?
Facts checked (Provine, Tate & Geldmacher 1987, Behavioral and Neural Biology, "Yawning: no effect of 3-5% CO2,
100% O2, and exercise"; Provine 2005, American Scientist "Yawning"; Gallup & Gallup 2007, Evolutionary Psychology,
"Yawning as a brain cooling mechanism" (cold pack on the forehead / nasal breathing reduced contagious yawning);
Gallup 2014 review, Frontiers in Neuroscience; Frontiers for Young Minds 2017 "Why do we yawn?"; Washington Univ.
"Neuroscience for Kids – Yawning"):
- A yawn: wide gape of the jaw with a long, deep inhalation, a peak with stretching of the jaw/face muscles, then a
  shorter exhalation; an average yawn lasts about 6 seconds.
- The popular 'not enough oxygen' explanation was tested: breathing extra O2 did not reduce yawning, and extra CO2 did
  not increase it -> not supported.
- Why we yawn is still debated. A leading hypothesis is brain cooling / thermoregulation: the deep inhalation of
  cooler air and the jaw stretch increase blood flow to the skull and exchange warmer blood for cooler blood.
- Supporting evidence: people holding a cold pack to the forehead (or breathing through the nose) showed less
  contagious yawning.
- Yawning is contagious: seeing, hearing, reading or even thinking about yawning can trigger it; chimpanzees and dogs
  also catch yawns.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#eef5ff', '#ffffff')

def yawn_curve(t, start, dur=3.2):
    """0 -> 1 -> 0 over one yawn: slow open, hold, quicker close."""
    u = (t - start) / dur
    if u <= 0 or u >= 1: return 0.0
    if u < 0.45: return ease_in_out(u / 0.45)
    if u < 0.7: return 1.0
    return 1 - ease_in_out((u - 0.7) / 0.3)

def cross(c, x, y, r, k):
    if k <= 0: return
    for sgn in (-1, 1):
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col(HOT), stroke=30))
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col('#ffffff', 120), stroke=8))

def cold_pack(c, x, y, s=1.0, alpha=255):
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect(-150, -50, 150, 50), 40, 40, lin(c, (0, -50, 0, 50), [col('#bfe6ff', a), col('#5fb4ff', a)]))
    c.drawRoundRect(skia.Rect(-150, -50, 150, 50), 40, 40, P(color=col('#2f7bd0', a), stroke=5))
    for i in range(3):
        snowflake(c, -80 + i * 80, 0, 20, 0.0, alpha=int(a * 0.9))
    c.restore()

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    y = yawn_curve(t, 0.1, 3.4)
    plain_face(c, 540, 1130, 1.15, t, yawn=y)
    if t > t1:
        label_pill(c, 'still DEBATED', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)
        cross(c, 880, 1500, 60, ease_back(prog(t, t1 + 1.4, 0.4)))
        label_pill(c, 'the famous ANSWER', 500, 1640, size=40, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.15, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 1.2, 'pop'), (t1 + 1.4, 'boing')]

# ---------- 2: The yawn program ----------
STEPS = [('JAW open', HOT), ('deep breath IN', SKYB), ('STRETCH', GOLD), ('breath OUT', SKYB)]
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    st = t0 + 0.6
    y = yawn_curve(t, st, 4.6)
    plain_face(c, 380, 1170, 0.9, t, yawn=y)
    for i, (lab, hc) in enumerate(STEPS):
        k = ease_back(prog(t, st + i * 1.0, 0.35))
        if k > 0:
            label_pill(c, lab, 820, 900 + i * 130, size=36, k=k, fill=NAVY, hi=hc)
    if t > t1:
        fr = clamp((t - t1) / 3.0) * 1.0
        stopwatch(c, 820, 1530, 90, fr, label='~6 s')
    if t < t1 and y > 0.1:
        for i in range(3):
            u = (t * 1.4 + i / 3) % 1
            arrow(c, lerp(150, 330, u), 1340, lerp(150, 330, u) + 50, 1340, colr=SKYB, w=10, alpha=int(220 * math.sin(u * math.pi) * y))

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh')] + [(t0 + 0.6 + i, 'pop') for i in range(4)] + [(t1, 'click')]

# ---------- 3: The oxygen myth ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    y = yawn_curve(t, t0 + 0.2, 3.4)
    plain_face(c, 540, 1160, 1.0, t, yawn=y)
    for i in range(10):
        u = (t * 0.5 + i / 10) % 1
        ox = lerp(120 + (i % 2) * 820, 540, u)
        oy = lerp(760 + (i * 97) % 700, 1300, u)
        oxygen_dot(c, ox, oy, 16, t, alpha=int(240 * math.sin(u * math.pi)))
    label_pill(c, 'more OXYGEN?', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        cross(c, 540, 1160, 260, ease_back(prog(t, t1 + 1.8, 0.4)))
        label_pill(c, 'experiments: NO', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.4, 'pop'), (t1 + 1.8, 'boing')]

# ---------- 4: AHA – brain cooling ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    cool = ease_in_out(prog(t, t0 + 1.2, 2.5))
    bx, by = 520, 1100
    c.drawCircle(bx, by, 330, rad(bx, by, 330, [col(mix_hx('#ff7a5c', '#5fc8ff', cool), 170), col(mix_hx('#ff7a5c', '#5fc8ff', cool), 0)]))
    brain(c, bx, by, 1.25, t)
    if cool > 0:
        for i in range(6):
            u = (t * 0.9 + i / 6) % 1
            yy = by - 160 + i * 64
            arrow(c, lerp(-40, bx - 230, u), yy, lerp(-40, bx - 230, u) + 70, yy, colr=SKYB, w=12, alpha=int(230 * math.sin(u * math.pi) * cool))
    thermometer(c, 900, 1380, 0.85, level=lerp(0.8, 0.45, cool), hot=mix_hx(HOT, SKYB, cool))
    label_pill(c, 'cooling the BRAIN', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'like opening a WINDOW', 540, 1640, size=42, k=ease_back(prog(t, t1 + 1.8, 0.4)), fill=NAVY, hi=GOLD)
        wind_lines(c, t, y0=850, y1=1350, n=5, alpha=int(160 * prog(t, t1 + 0.4, 0.6)), colr='#bfe6ff')

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.2, 'whoosh'), (t0 + 1.6, 'ding'), (t1 + 0.4, 'whoosh'), (t1 + 1.8, 'pop')]

# ---------- 5: Cold pack test ----------
def s5(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    # left: no pack, catches yawns; right: cold pack, stays calm
    yl = max(yawn_curve(t, t0 + 1.4, 3.0), yawn_curve(t, t0 + 4.6, 3.0))
    plain_face(c, 290, 1180, 0.62, t, yawn=yl)
    plain_face(c, 790, 1180, 0.62, t + 0.7, yawn=0.0)
    cold_pack(c, 790, 1180 - 130, 0.75 * ease_back(prog(t, t0 + 0.8, 0.4)) if t > t0 + 0.8 else 0.001, alpha=255 if t > t0 + 0.8 else 0)
    label_pill(c, 'no pack', 290, 1560, size=38, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=NAVY)
    label_pill(c, 'COLD pack', 790, 1560, size=38, k=ease_back(prog(t, t0 + 0.9, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'FEWER yawns', 540, 690, size=46, k=ease_back(prog(t, t0 + 2.8, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.8, 'sparkle'), (t0 + 0.9, 'pop'), (t0 + 2.8, 'pop')]

# ---------- 6: Contagious ----------
def s6(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    pos = [(300, 960), (780, 960), (300, 1400), (780, 1400)]
    for i, (x, y) in enumerate(pos):
        yy = yawn_curve(t, t0 + 0.3 + i * 0.8, 2.8)
        plain_face(c, x, y, 0.5, t + i * 0.9, yawn=yy, hair=['#4a3326', '#2a1d14', '#8a5a2a', '#3b2a20'][i], skin=['#f2c9a6', '#d9a27a', '#f6d2b8', '#a8724f'][i])
    for i, (lab, hc) in enumerate((('SEEING', HOT), ('HEARING', SKYB), ('READING', GOLD))):
        k = ease_back(prog(t, t0 + 2.6 + i * 0.6, 0.35))
        if k > 0: label_pill(c, lab, 220 + i * 320, 1680 - 40, size=34, k=k, fill=NAVY, hi=hc)
    label_pill(c, 'CONTAGIOUS', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.6, 'pop')] + [(t0 + 0.3 + i * 0.8, 'whoosh') for i in range(4)] + [(t0 + 2.6 + i * 0.6, 'pop') for i in range(3)]

# ---------- 7: Wild part – reading the word ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    word = 'YAWN'
    n = int(clamp(prog(t, t0 + 1.6, 1.0)) * len(word) + 0.001)
    if n > 0:
        text_block(c, word[:n], 540, 960, size=220, fill='#ffffff', hi='#ffffff', stroke=NAVY)
    if t > t1:
        y = yawn_curve(t, t1 + 0.2, 3.6)
        plain_face(c, 540, 1380, 0.55, t, yawn=y, alpha=int(255 * prog(t, t1, 0.4)))
        label_pill(c, 'are you YAWNING now?', 540, 690, size=44, k=ease_back(prog(t, t1 + 1.0, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh')] + [(t0 + 1.6 + i * 0.25, 'click') for i in range(4)] + [(t1, 'whoosh'), (t1 + 1.0, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c)
    c.drawCircle(540, 1150, 280, rad(540, 1150, 280, [col('#5fc8ff', 150), col('#5fc8ff', 0)]))
    brain(c, 540, 1150, 1.0, t)
    for i in range(4):
        u = (t * 0.9 + i / 4) % 1
        yy = 1060 + i * 60
        arrow(c, lerp(40, 280, u), yy, lerp(40, 280, u) + 60, yy, colr=SKYB, w=10, alpha=int(200 * math.sin(u * math.pi)))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'a brain COOLING fan?', 540, 690, size=44, k=k0, fill=NAVY, hi=SKYB)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how BATTERIES work', 540, 810, size=40, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do we yawn?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do we yawn?', 'Why do we YAWN?'),
            ('Scientists still argue. But the answer most people know was tested, and it failed.', 'The famous answer FAILED')], tail=0.6),
        dict(name='program', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A yawn runs like a program: jaw open, deep breath in, stretch, short breath out.', 'Jaw, BREATH, stretch'),
            ('It takes about six seconds.', 'About 6 SECONDS')], tail=0.6),
        dict(name='oxygen', draw=s3, sfx_fn=s3_sfx, lines=[
            ('The famous idea: we yawn to grab more oxygen.', 'More OXYGEN?'),
            ("But in experiments, breathing extra oxygen didn't make people yawn any less.", 'Experiments say NO')], tail=0.6),
        dict(name='cooling', draw=s4, sfx_fn=s4_sfx, lines=[
            ('A leading idea today: yawning helps cool the brain.', 'Cooling the BRAIN'),
            ('The deep breath and jaw stretch boost blood flow, like opening a window in a stuffy room.', 'Like opening a WINDOW')], tail=0.6),
        dict(name='coldpack', draw=s5, sfx_fn=s5_sfx, lines=[
            ('In one study, people holding a cold pack to their forehead caught fewer yawns.', 'COLD pack, fewer yawns')], tail=0.8),
        dict(name='contagious', draw=s6, sfx_fn=s6_sfx, lines=[
            ('And yawns are contagious: seeing, hearing, or reading about one can set you off. Even chimps and dogs catch them.', 'Yawns are CONTAGIOUS')], tail=0.6),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: just reading the word yawn can trigger one.", 'Just READING it'),
            ('So be honest. Are you yawning right now?', 'Are you YAWNING now?')], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So a yawn might be your brain opening a window.', 'Your brain opens a WINDOW'),
            ('Next: how batteries store energy.', 'Next: BATTERIES'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
