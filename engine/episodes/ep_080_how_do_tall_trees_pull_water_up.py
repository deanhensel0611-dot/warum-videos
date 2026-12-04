"""Episode 80 (EN, general audience): How do tall trees pull water up?
Facts checked (LibreTexts Botany "Cohesion-Tension Theory"; Koch, Sillett, Jennings & Davis 2004, Nature 428:851,
"The limits to tree height" (predicted max. 122-130 m for coast redwoods); USGS Water Science School
"Evapotranspiration and the Water Cycle" (a large oak can transpire ~40,000 US gallons per year); tallest known
living tree 'Hyperion', coast redwood, ~116 m; physics: atmospheric pressure can lift a water column only ~10.3 m,
so a suction pump at the top cannot pull water higher than ~10 m):
- Trees have no pump. Water is pulled up by transpiration: water evaporates from cells inside leaves and exits
  through stomata; this creates tension (negative pressure) in the water.
- Cohesion: water molecules stick together (hydrogen bonds) and adhere to the walls of the xylem, so the continuous
  column is pulled up from the roots like a chain/rope ("cohesion-tension theory").
- Xylem conduits are narrow (conifer tracheids roughly 10-80 micrometres, many thinner than a human hair ~70 um).
- The energy comes from the sun (evaporation), not from the tree's metabolism.
- The water column is under tension (stretched); this, and the risk of air bubbles (embolism), is thought to set
  the height limit of ~122-130 m.
- A large oak moves on the order of hundreds of litres a day in summer (40,000 gal/yr ~ 150,000 L/yr ~ 400 L/day avg).
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
LEAF = '#3fa34d'

def bg(c):
    sky(c, '#e6f3ff', '#ffffff')

def ground(c, y=1580):
    c.drawRect(skia.Rect(0, y, W, H), lin(c, (0, y, 0, H), [col('#8fd48a'), col('#56b83a')]))

def leaf_top(c, x, y, s, alpha=255):
    """Flat leaf outline (top), plain."""
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-260, 0); p.cubicTo(-150, -150, 150, -150, 260, 0); p.cubicTo(150, 150, -150, 150, -260, 0); p.close()
    c.drawPath(p, lin(c, (0, -120, 0, 120), [col('#7ed36a', a), col('#3f9a3e', a)]))
    c.drawLine(-240, 0, 240, 0, P(color=col('#cdeeb8', a), stroke=8))
    for k in range(4):
        xx = -160 + k * 100
        c.drawLine(xx, 0, xx + 60, -70, P(color=col('#cdeeb8', int(a * 0.8)), stroke=5))
        c.drawLine(xx, 0, xx + 60, 70, P(color=col('#cdeeb8', int(a * 0.8)), stroke=5))
    c.restore()

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c); ground(c)
    grow = ease_out(prog(t, 0.0, 1.2))
    redwood(c, 520, 1585, 900 * (0.3 + 0.7 * grow), t)
    ppm = 900 / 116
    height_ruler(c, 150, 1585, ppm, [10, 50, 100], alpha=int(255 * prog(t, 0.6, 0.4)), side=1)
    label_pill(c, 'over 110 m', 760, 720, size=40, k=ease_back(prog(t, 0.9, 0.4)), fill=NAVY, hi=LEAF)
    if t > t1:
        lv = lerp(1560, 1585 - 10 * ppm, ease_out(prog(t, t1 + 0.4, 1.6)))
        suction_pump(c, 860, 1500, 1585 - 10 * ppm - 40 - 160, lv, alpha=int(255 * prog(t, t1, 0.4)))
        label_pill(c, 'PUMP: ~10 m', 860, 1150, size=38, k=ease_back(prog(t, t1 + 2.0, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (0.9, 'pop'), (t1, 'pop'), (t1 + 0.4, 'whoosh'), (t1 + 2.0, 'boing')]

# ---------- 2: No pump – the leaves ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); ground(c)
    sun(c, 880, 760, 80, t, glow=True)
    hi = prog(t, t1 + 0.3, 0.6)
    leafy_tree(c, 520, 1585, 1.6, t)
    if hi > 0:
        c.drawCircle(520, 1030, 380, rad(520, 1030, 380, [col('#fff6a0', int(120 * hi * (0.7 + 0.3 * math.sin(t * 4)))), col('#fff6a0', 0)]))
    k = ease_back(prog(t, t0 + 0.5, 0.4)) * (1 - prog(t, t1, 0.3))
    if k > 0: label_pill(c, 'no HEART, no pump', 540, 690, size=44, k=k, fill=NAVY, hi=HOT)
    if t > t1: label_pill(c, 'the LEAVES pull', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=LEAF)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.3, 'sparkle')]

# ---------- 3: Leaf pores ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    leaf_top(c, 540, 1180, 1.9)
    op = ease_in_out(prog(t, t0 + 0.4, 1.0))
    stoma(c, 540, 1180, 1.25, op, t)
    if op > 0.3:
        for i in range(7):
            u = (t * 0.45 + i / 7) % 1.0
            mini_h2o(c, 540 + math.sin(i * 2.1 + t) * 60 * u + (i - 3) * 14 * u, lerp(1170, 700, u), 22, rot=t * 40 + i * 50, alpha=int(255 * math.sin(u * math.pi) * prog(t, t0 + 0.8, 0.6)))
    label_pill(c, 'tiny PORES', 540, 1560, size=40, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=LEAF)
    if t > t1:
        label_pill(c, 'water EVAPORATES', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 4: AHA – the chain ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    links = prog(t, t0 + 1.0, 0.8)
    flow = prog(t, t1, 0.8)
    xylem_column(c, 540, 820, 1600, 130, t, flow=flow, links=links)
    leaf_top(c, 540, 790, 0.7)
    if flow > 0:
        for i in range(4):
            u = (t * 0.6 + i / 4) % 1.0
            mini_h2o(c, 540 + (i - 1.5) * 50 * u, lerp(760, 640, u), 18, alpha=int(230 * math.sin(u * math.pi) * flow))
        for sx in (-1, 1):
            for i in range(3):
                u = (t * 0.7 + i / 3) % 1.0
                arrow(c, 540 + sx * 170, lerp(1500, 1000, u), 540 + sx * 170, lerp(1500, 1000, u) - 60, colr=SKYB, w=12, alpha=int(220 * math.sin(u * math.pi) * flow))
    label_pill(c, 'molecules HOLD hands', 820, 1180, size=34, k=ease_back(prog(t, t0 + 1.2, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'pulled like a CHAIN', 540, 1660 - 60, size=40, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.2, 'pop'), (t1, 'whoosh'), (t1 + 0.5, 'ding')]

# ---------- 5: Xylem pipes, sun-powered ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    # trunk cut-away with many thin pipes
    k = ease_out(prog(t, t0 + 0.2, 0.8))
    tx0, tx1 = 240, 760
    c.drawRoundRect(skia.Rect(tx0 - 30, 760, tx1 + 30, 1600), 40, 40, lin(c, (tx0, 0, tx1, 0), [col('#9a5a34'), col('#6b3a22')], vertical=False))
    c.drawRect(skia.Rect(tx0, 760, tx1, 1600), P(color=col('#f3dfbf')))
    n = 6
    for i in range(n):
        xx = lerp(tx0 + 45, tx1 - 45, i / (n - 1))
        xylem_column(c, xx, lerp(1600, 780, k), 1600, 58, t + i * 0.3, flow=1.0, links=0.8, speed=70)
    # hair comparison
    hk = prog(t, t0 + 2.0, 0.5)
    if hk > 0:
        c.drawLine(880, 860, 880, 1300, P(color=col('#4a3326', int(255 * hk)), stroke=10))
        label_pill(c, 'a HAIR', 880, 1360, size=34, k=ease_back(hk), fill=NAVY, hi=NAVY)
    label_pill(c, 'XYLEM pipes', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=LEAF)
    if t > t1:
        sun(c, 880, 1500, 70 * ease_back(prog(t, t1 + 0.3, 0.5)) + 0.01, t, glow=True)
        label_pill(c, 'powered by the SUN', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 2.0, 'click'), (t1 + 0.3, 'sparkle')]

# ---------- 6: How much ----------
def bathtub(c, x, y, s, fill, t, alpha=255):
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.moveTo(-260, -150); body.lineTo(260, -150); body.cubicTo(260, 60, 180, 120, 0, 120); body.cubicTo(-180, 120, -260, 60, -260, -150); body.close()
    c.save(); c.clipPath(body, doAntiAlias=True)
    lvl = lerp(120, -130, clamp(fill))
    c.drawRect(skia.Rect(-280, lvl + math.sin(t * 3) * 4, 280, 130), lin(c, (0, lvl, 0, 130), [col('#8fd3ff', a), col('#2f9bff', a)]))
    c.restore()
    c.drawPath(body, P(color=col(NAVY, a), stroke=10))
    c.drawRoundRect(skia.Rect(-280, -170, 280, -140), 14, 14, P(color=col('#ffffff', a)))
    c.drawRoundRect(skia.Rect(-280, -170, 280, -140), 14, 14, P(color=col(NAVY, a), stroke=6))
    for sx in (-1, 1):
        c.drawLine(sx * 170, 90, sx * 200, 160, P(color=col(NAVY, a), stroke=14))
    c.restore()

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); ground(c)
    leafy_tree(c, 330, 1585, 1.15, t)
    for i in range(6):
        u = (t * 0.5 + i / 6) % 1.0
        mini_h2o(c, 250 + i * 35 + math.sin(t + i) * 20, lerp(1000, 700, u), 16, alpha=int(200 * math.sin(u * math.pi)))
    fill = ease_in_out(prog(t, t0 + 1.0, 4.5))
    bathtub(c, 780, 1420, 0.62, fill, t, alpha=int(255 * prog(t, t0 + 0.6, 0.4)))
    label_pill(c, 'HUNDREDS of liters', 540, 690, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'in ONE day', 780, 1180, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.4, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 7: Wild part – stretched water, height limit ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    st = ease_in_out(prog(t, t0 + 1.0, 1.5))
    xylem_column(c, 300, 780, 1600, 120, t, flow=0.4, links=1.0, stretch=st)
    arrow(c, 300, 760, 300, 690, colr=HOT, w=14, alpha=int(255 * st))
    arrow(c, 300, 1620, 300, 1690 - 40, colr=HOT, w=14, alpha=int(255 * st))
    label_pill(c, 'STRETCHED water', 540, 690, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=HOT) if t < t1 else None
    if t > t1:
        hk = prog(t, t1 + 0.2, 0.5)
        ppm = 700 / 130
        redwood(c, 720, 1585, 116 * ppm * ease_out(hk), t, alpha=int(255 * hk))
        yl = 1585 - 125 * ppm
        c.drawLine(560, yl, 900, yl, P(color=col(HOT, int(255 * prog(t, t1 + 1.2, 0.4))), stroke=8))
        label_pill(c, 'LIMIT ~125 m', 720, 690, size=42, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'boing'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 1.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c); ground(c)
    redwood(c, 540, 1585, 820, t)
    for i in range(5):
        u = (t * 0.5 + i / 5) % 1.0
        mini_h2o(c, 540 + (i - 2) * 30, lerp(1500, 860, u), 16, alpha=int(230 * math.sin(u * math.pi)))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'leaves PULL, not push', 540, 690, size=42, k=k0, fill=NAVY, hi=LEAF)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: stale BREAD', 540, 810, size=40, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do tall trees pull water up?',
    music=False, faces=False, ambience='forest',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a tree lift water over a hundred meters?', 'Water up 100 METERS?'),
            ("A suction pump can't even lift it past ten.", 'A PUMP stops at 10')], tail=0.6),
        dict(name='leaves', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Trees have no heart and no pump.', 'No HEART, no pump'),
            ('The real work happens way up in the leaves.', 'It happens in the LEAVES')], tail=0.5),
        dict(name='pores', draw=s3, sfx_fn=s3_sfx, lines=[
            ('The underside of every leaf is covered in tiny pores.', 'Tiny PORES'),
            ('On a warm day, water evaporates out of them, nonstop.', 'Water EVAPORATES')], tail=0.5),
        dict(name='chain', draw=s4, sfx_fn=s4_sfx, lines=[
            ('And water molecules cling to each other.', 'Molecules CLING together'),
            ('So each one that escapes tugs the next one up, like a chain, all the way from the roots.', 'Pulled up like a CHAIN')], tail=0.8),
        dict(name='pipes', draw=s5, sfx_fn=s5_sfx, lines=[
            ('The water climbs through pipes called xylem, many thinner than a hair.', 'Thin pipes: XYLEM'),
            ('And the power comes from the sun, for free.', 'Powered by the SUN')], tail=0.5),
        dict(name='amount', draw=s6, sfx_fn=s6_sfx, lines=[
            ('A big oak can move hundreds of liters this way.', 'HUNDREDS of liters'),
            ("In a single summer day. That's more than a full bathtub.", 'In ONE day')], tail=0.6),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: the water inside is being stretched, like a rubber band.", 'The water is STRETCHED'),
            ('Pull too hard and the chain snaps. That may cap trees at around 125 meters.', 'A height LIMIT near 125 m')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ("So trees don't push water up. Their leaves pull it.", 'Leaves PULL it up'),
            ('Next: why bread goes stale.', 'Next: stale BREAD'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
