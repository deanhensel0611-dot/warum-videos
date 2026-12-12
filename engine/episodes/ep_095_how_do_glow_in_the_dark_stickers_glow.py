"""Episode 95 (EN, general audience): How do glow-in-the-dark stickers glow?
Facts checked (Wikipedia "Strontium aluminate"; HowStuffWorks "How does glow-in-the-dark stuff work?"; Kansas State
"Visual Quantum Mechanics" phosphorescence pages incl. temperature dependence):
- Phosphors are charged by ordinary light and give the energy back slowly (phosphorescence). Modern ones: strontium
  aluminate doped with europium (the emitter) plus dysprosium (longer afterglow); much longer and brighter than the
  older zinc sulfide; the good ones stay visible for hours.
- Model: light lifts electrons; some are caught in traps; thermal energy releases them gradually; each one that drops
  back emits light.
- Green (about 520 nm) gives the greatest perceived brightness.
- Temperature: cold slows the release (dimmer), warmth speeds it (brighter for a while).

Treatment:
1. Candidates: (a) a night in a bedroom; (b) "battery made of light": charge, store, leak; (c) zoom from sticker to
   electron. Chosen: (c) as the path with the leaky bucket of (b) as the analogy.
2. Arc: claim (no new light) -> crystals -> light kicks electrons -> trapped (turn / aha) -> slow leak -> green ->
   freeze and warm -> the star from the hook still glowing.
3. Benchmark: clean physics explainers with energy-level diagrams - learn the one-electron-at-a-time clarity; copy no
   graphics.
4. Signature shot: electrons rain down from the lamp, a few catch in little pockets and sit glowing in the dark until
   warmth shakes them loose (scene 4, signature=True).
5. Camera plan: s1 pull, s2 punch into the crystals, s3 tilt up with the electrons, s4 push, s5 pan to the bucket,
   s6 still (breath), s7 push, s8 pull.
6. Not yesterday's film: ep_094 opened on a fingertip in daylight blue; this opens in a dark room.
Experiment E4: scene 1 opens with the surprising claim, the question comes second.
"""
import math, random
import skia
from lib import *

NAVY = '#1b2a4a'; GOLD = '#ffd23f'; HOT = '#ff5c85'; SKYB = '#2f9bff'; GLOW = '#9dff6a'

def dark(c, t, k=1.0):
    sky(c, mix_hx('#dff0ff', '#0b1036', k), mix_hx('#ffffff', '#24306a', k))
    if k > 0.5: stars(c, t, seed=8, n=30, y1=800, a=(k - 0.5) * 1.2)

def lamp(c, x, y, on=1.0):
    if on > 0.01:
        cone = skia.Path(); cone.moveTo(x - 80, y + 40); cone.lineTo(x - 420, y + 700); cone.lineTo(x + 420, y + 700); cone.lineTo(x + 80, y + 40); cone.close()
        c.drawPath(cone, lin(c, (0, y, 0, y + 700), [col('#fff3a8', int(170 * on)), col('#fff3a8', 0)]))
    shade = skia.Path(); shade.moveTo(x - 60, y - 60); shade.lineTo(x + 60, y - 60); shade.lineTo(x + 130, y + 50); shade.lineTo(x - 130, y + 50); shade.close()
    c.drawPath(shade, P(color=col(HOT))); c.drawPath(shade, P(color=col('#b63a5c'), stroke=6))
    c.drawOval(skia.Rect(x - 70, y + 28, x + 70, y + 76), P(color=col(mix_hx('#8a8fa0', '#fff6c2', on))))

def electron(c, x, y, r=22, a=255):
    c.drawCircle(x, y, r * 2, rad(x, y, r * 2, [col(SKYB, int(a * 0.6)), col(SKYB, 0)]))
    c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.5, [col('#ffffff', a), col(SKYB, a)]))
    c.drawLine(x - r * 0.45, y, x + r * 0.45, y, P(color=col(NAVY, a), stroke=5))

def photon_wave(c, x0, y0, x1, y1, t, colr, a=255, w=10):
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    p = skia.Path()
    for i in range(41):
        d = L * i / 40; off = math.sin(d * 0.09 - t * 14) * 16
        q = (x0 + ux * d - uy * off, y0 + uy * d + ux * off)
        (p.moveTo if i == 0 else p.lineTo)(*q)
    c.drawPath(p, P(color=col(colr, a), stroke=w))
    arrow(c, x1 - ux * 8, y1 - uy * 8, x1 + ux * 34, y1 + uy * 34, colr=colr, w=w, alpha=a)

def s1(c, t, D, cues):
    t1 = cues[1]['start']
    dark(c, t)
    for (x, y, r, rot) in ((220, 1000, 70, 10), (830, 940, 55, -20), (300, 1430, 45, 5), (810, 1390, 80, 18)):
        glow_star(c, x, y, r, glow=0.85 + 0.1 * math.sin(t * 2 + x), t=t, rot=rot)
    glow_star(c, 540, 1190 + 14 * math.sin(t * 1.6), 250, glow=0.9 + 0.1 * math.sin(t * 2), t=t, rot=6 * math.sin(t * 0.9))
    stage_pill(c, 'lights OFF', t, 0.6, t1)
    stage_pill(c, 'SAVED light', t, t1 + 0.2, size=56)

def s1_sfx(D, cues):
    return [(0.05, 'whoosh'), (0.6, 'click'), (cues[1]['start'] + 0.2, 'pop')]

CRYST = [(380, 1100, 66, 10), (650, 1000, 54, -18), (700, 1270, 72, 24), (450, 1360, 50, -8), (560, 1170, 44, 35), (300, 1240, 40, 50), (790, 1130, 38, -40)]

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eef6ff', '#ffffff')
    glow_star(c, 540, 1190, 400, glow=0.0, t=t, body='#e9f7d0')
    for i, (x, y, r, rot) in enumerate(CRYST):
        k = ease_back(prog(t, t0 + 0.7 + i * 0.18, 0.4))
        if k > 0: phosphor_crystal(c, x, y, r * k, glow=0.25 * prog(t, t1, 0.5), rot=rot + 4 * math.sin(t + i))
    stage_pill(c, 'inside the STICKER', t, t0 + 0.8, t1, hi=SKYB)
    stage_pill(c, 'STRONTIUM aluminate', t, t1 + 0.3, size=46)
    if t > t1:
        rnd = random.Random(2)
        for i in range(16):
            k = ease_back(prog(t, t1 + 0.4 + i * 0.07, 0.3))
            x, y, r, _ = CRYST[i % len(CRYST)]
            if k > 0: c.drawCircle(x + rnd.uniform(-r, r) * 0.5, y + rnd.uniform(-r, r) * 0.5, 12 * k, P(color=col(HOT)))

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh')] + [(t0 + 0.7 + i * 0.36, 'pop') for i in range(3)] + [(t1 + 0.4, 'sparkle')]

def level(c, y, label_, x0=150, x1=930):
    c.drawRoundRect(skia.Rect(x0, y - 9, x1, y + 9), 9, 9, P(color=col('#dfe7ff')))
    text_block(c, label_, x0 + 150, y + 56, size=34, fill='#ffffff', hi='#ffffff')

LOW, HIGH = 1490, 880

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark(c, t, 0.85)
    level(c, LOW, 'low energy'); level(c, HIGH, 'high energy')
    up = ease_out(prog(t, t0 + 1.3, 0.5))
    for i, x in enumerate((330, 540, 750)):
        u = prog(t, t0 + 0.4 + i * 0.15, 0.9)
        if 0 < u < 1:
            photon_wave(c, 100 + x * 0.3, 700, lerp(100 + x * 0.3, x - 40, u), lerp(700, LOW - 80, u), t, GOLD)
        y = lerp(LOW - 32, HIGH - 32, up)
        if t > t1:
            d = ease_in_out(prog(t, t1 + 0.2 + i * 0.35, 0.5))
            y = lerp(HIGH - 32, LOW - 32, d)
            if d >= 1:
                for j in range(2):
                    v = (t * 0.9 + j * 0.5 + i * 0.2) % 1
                    photon_wave(c, x + 30, LOW - 100 - 230 * v, x + 60, LOW - 200 - 230 * v, t, GLOW, a=int(255 * (1 - v)))
        electron(c, x, y, 30)
    stage_pill(c, 'light KICKS them up', t, t0 + 1.2, t1, y=690, hi=HOT)
    stage_pill(c, 'instant GLOW', t, t1 + 0.6)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 1.35, 'boing'), (t1 + 0.7, 'pop'), (t1 + 1.05, 'pop'), (t1 + 1.4, 'pop')]

TRAPS = [(290, 1180), (540, 1180), (790, 1180)]

def trap(c, x, y):
    p = skia.Path(); p.moveTo(x - 80, y - 20); p.cubicTo(x - 70, y + 70, x + 70, y + 70, x + 80, y - 20)
    c.drawPath(p, P(color=col(GOLD), stroke=16))

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark(c, t, 1.0)
    level(c, LOW, 'low energy'); level(c, HIGH, 'high energy')
    for x, y in TRAPS: trap(c, x, y)
    heat = prog(t, t1 + 0.2, 0.5)
    if heat > 0:
        for i in range(9):
            x = 160 + i * 96
            for j in range(2):
                v = (t * 0.7 + j * 0.5 + i * 0.13) % 1
                p = skia.Path(); p.moveTo(x, 1420 - 120 * v)
                p.cubicTo(x - 22, 1390 - 120 * v, x + 22, 1360 - 120 * v, x, 1330 - 120 * v)
                c.drawPath(p, P(color=col(HOT, int(220 * heat * (1 - v))), stroke=8))
    for i, (x, y) in enumerate(TRAPS):
        fall_in = ease_in_out(prog(t, t0 + 0.5 + i * 0.3, 0.8))
        ex, ey = x, lerp(HIGH - 32, y + 18, fall_in)
        out = ease_in_out(prog(t, t1 + 0.9 + i * 0.75, 0.6))
        if fall_in >= 1:
            jig = math.sin(t * (8 + 22 * heat) + i * 2) * (2 + 8 * heat)
            ex += jig * (1 - out)
        if out > 0:
            ex = x + 60 * math.sin(out * math.pi); ey = lerp(y + 18, LOW - 32, out) - 110 * math.sin(out * math.pi) * (1 - out)
            if out >= 1:
                v = (t * 0.9 + i * 0.3) % 1
                photon_wave(c, x + 20, LOW - 90 - 200 * v, x + 40, LOW - 180 - 200 * v, t, GLOW, a=int(255 * (1 - v)))
        electron(c, ex, ey, 32)
    stage_pill(c, 'caught in TRAPS', t, t0 + 1.0, t1, size=54)
    stage_pill(c, 'WARMTH frees them', t, t1 + 0.3, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.3, 'click'), (t0 + 1.6, 'click'), (t0 + 1.9, 'ding'), (t1 + 1.1, 'pop'), (t1 + 1.85, 'pop'), (t1 + 2.6, 'pop')]

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark(c, t, 0.92)
    if t < t1:
        glow_star(c, 540, 1190, 250, glow=1.0, t=t, rot=4 * math.sin(t))
        for i in range(8):
            a = i * math.pi / 4 + 0.3; u = (t * 0.7 + i * 0.13) % 1
            x0, y0 = 540 + math.cos(a) * (180 + 200 * u), 1190 + math.sin(a) * (180 + 200 * u)
            photon_wave(c, x0, y0, x0 + math.cos(a) * 70, y0 + math.sin(a) * 70, t, GLOW, a=int(255 * (1 - u)), w=8)
    else:
        u = prog(t, t1, max(1.0, D - t1))
        leaky_bucket(c, 500, 1140, 1.25, t, level=0.92 - 0.55 * u)
    stage_pill(c, 'each drop = LIGHT', t, t0 + 0.3, t1, hi=SKYB)
    stage_pill(c, 'a SLOW leak', t, t1 + 0.3, size=56)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'sparkle'), (t1, 'whoosh'), (t1 + 0.5, 'pop'), (t1 + 1.1, 'click')]

def clock(c, x, y, r, t, hours):
    c.drawCircle(x, y, r, P(color=col('#ffffff'))); c.drawCircle(x, y, r, P(color=col(NAVY), stroke=10))
    for i in range(12):
        a = i * math.pi / 6
        c.drawLine(x + math.cos(a) * (r - 22), y + math.sin(a) * (r - 22), x + math.cos(a) * (r - 8), y + math.sin(a) * (r - 8), P(color=col(NAVY), stroke=6))
    for ang, ln, w in ((hours * 30 - 90, r * 0.5, 14), (hours * 360 - 90, r * 0.75, 8)):
        a = math.radians(ang)
        c.drawLine(x, y, x + math.cos(a) * ln, y + math.sin(a) * ln, P(color=col(HOT), stroke=w))

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark(c, t, 1.0)
    if t < t1:
        human_eye(c, 540, 1010, 1.5, t)
        for i, (nm, cl, gl) in enumerate((('red', '#ff6a5a', 0.3), ('green', GLOW, 1.0), ('violet', '#9a6aff', 0.25))):
            x = 250 + i * 290
            k = ease_back(prog(t, t0 + 0.6 + i * 0.2, 0.4))
            if k > 0:
                c.drawCircle(x, 1390, 190 * gl * k, rad(x, 1390, max(1, 190 * gl * k), [col(cl, int(200 * gl)), col(cl, 0)]))
                c.drawCircle(x, 1390, 55 * k, P(color=col(cl, int(120 + 135 * gl))))
    else:
        h = lerp(0.0, 3.0, ease_in_out(prog(t, t1 + 0.2, max(1.0, D - t1 - 0.6))))
        clock(c, 330, 1120, 180, t, h)
        glow_star(c, 750, 1120, 170, glow=1.0 - 0.6 * h / 3, t=t)
    stage_pill(c, 'your EYE at night', t, t0 + 0.7, t1, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.8, 'pop'), (t0 + 1.0, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.6, 'click')]

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    cold = ease_in_out(prog(t, t0 + 0.8, 0.8)) * (1 - ease_in_out(prog(t, t1 + 2.0, 0.8)))
    sky(c, mix_hx('#1a1f5c', '#123a66', cold), mix_hx('#3b3f8f', '#4d8cc4', cold))
    g = 1.0 - 0.72 * cold
    glow_star(c, 540, 1150, 260, glow=g, t=t)
    # snow while cold
    rnd = random.Random(6)
    for i in range(46):
        x = rnd.uniform(60, 1020) + 20 * math.sin(t + i); y = 760 + (rnd.uniform(0, 860) + t * 110) % 860
        r = rnd.uniform(5, 11)
        c.drawCircle(x, y, r, P(color=col('#ffffff', int(230 * cold))))
    warm = ease_in_out(prog(t, t1 + 2.0, 0.8))
    if warm > 0:
        for i in range(7):
            x = 200 + i * 115; v = (t * 0.8 + i * 0.2) % 1
            p = skia.Path(); p.moveTo(x, 1580 - 90 * v)
            p.cubicTo(x - 24, 1545 - 90 * v, x + 24, 1510 - 90 * v, x, 1475 - 90 * v)
            c.drawPath(p, P(color=col(HOT, int(230 * warm * (1 - v))), stroke=10))
    stage_pill(c, 'in the FREEZER', t, t0 + 1.0, t1 + 2.0, hi=SKYB)
    stage_pill(c, 'WARM again', t, t1 + 2.3, size=54)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'whoosh'), (t1 + 0.4, 'pop'), (t1 + 2.0, 'sparkle'), (t1 + 2.3, 'pop')]

def s8(c, t, D, cues):
    dark(c, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    glow_star(c, 540, 1150, 250, glow=0.95, t=t, rot=6 * math.sin(t))
    for (x, y, r) in ((220, 940, 55), (850, 1000, 45), (280, 1390, 40), (820, 1400, 60)):
        glow_star(c, x, y, r, glow=0.8, t=t, rot=x % 30)
    stage_pill(c, 'CHARGE, TRAP, LEAK', t, cues[0]['start'] + 0.3, cues[1]['start'], size=48)
    if t > cues[1]['start']:
        a = int(255 * fo * prog(t, cues[1]['start'], 0.4))
        c.saveLayerAlpha(None, a)
        figure_skate(c, 540, 1600, 0.75 * ease_back(prog(t, cues[1]['start'] + 0.2, 0.4)) + 0.001)
        c.restore()
    follow_button(c, t, cues[2]['start'], y=1560)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do glow-in-the-dark stickers glow?',
    music=False, faces=False, ambience='space',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.18), lines=[
            ("A glow sticker doesn't make new light in the dark.", 'It makes NO new light'),
            ('It gives back light it saved. How?', 'It SAVED light. HOW?')], tail=0.7),
        dict(name='crystals', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='punch', amount=0.08, start=0.6, dur=0.6), lines=[
            ('Inside the plastic are tiny crystals called phosphors.', 'Tiny PHOSPHOR crystals'),
            ('Modern ones are often strontium aluminate, spiked with a little europium.', 'With a pinch of EUROPIUM')], tail=0.7),
        dict(name='kick', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='tilt', amount=0.06), lines=[
            ('When lamp light hits them, electrons jump to a higher energy.', 'Light KICKS electrons UP'),
            ('Most drop straight back and glow right away.', 'Most drop RIGHT back')], tail=0.7),
        dict(name='aha', draw=s4, sfx_fn=s4_sfx, signature=True, cam=dict(kind='push', amount=0.06), lines=[
            ('But some get caught in little traps on the way down.', 'Some get TRAPPED'),
            ('The warmth of the room shakes them free, one by one.', 'Warmth frees them SLOWLY')], tail=0.9),
        dict(name='leak', draw=s5, sfx_fn=s5_sfx, cam=dict(kind='pan', amount=0.06), lines=[
            ('Each one that drops back releases a bit of light.', 'Each drop gives LIGHT'),
            ('Think of water slowly leaking out of a bucket.', 'Like a LEAKY bucket')], tail=0.9),
        dict(name='green', draw=s6, sfx_fn=s6_sfx, ambience=None, cam=dict(kind='still'), lines=[
            ('Why green? In the dark, it looks brightest to your eyes.', 'Green looks BRIGHTEST'),
            ('The good ones can still be seen hours later.', 'Visible for HOURS')], tail=1.0),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='wind', cam=dict(kind='push', amount=0.05), lines=[
            ("Here's the wild part: cold slows the leak.", 'COLD slows the leak'),
            ('Freeze a charged sticker and it dims. Warm it up, and light returns.', 'Warm it: light RETURNS')], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1), lines=[
            ('Light goes in, gets trapped, and slowly leaks out.', 'Trapped light, SLOW leak'),
            ('Next: why ice is so slippery.', 'Next: slippery ICE'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.4),
    ])
