"""Episode 83 (EN, general audience): How do lightning rods work?
Facts checked (FOX Weather "How do lightning rods work to protect homes and buildings?"; HowStuffWorks "How Lightning
Works - lightning rods"; National Lightning Safety Institute / lightning.org myths page; Texas A&M Today; Wikipedia
"Lightning rod"; NTS "Lightning strikes Empire State Building"):
- Lightning is a huge electric discharge between a cloud and the ground (or within clouds); it follows the path of
  least resistance.
- A lightning protection system = metal air terminal (rod) at the highest point, conductor cables, and ground rods
  driven into the earth. It does not attract lightning from far away or prevent strikes; if lightning strikes nearby,
  the rod offers a low-resistance path so the current goes harmlessly into the ground instead of through the
  structure (which can cause fires, damage to masonry, wiring).
- As the downward stepped leader approaches, tall/pointed objects send up upward streamers; the strike attaches
  where a streamer meets the leader - the rod is meant to be that point.
- The Empire State Building is struck roughly 20-25 times a year and is protected by its lightning rod system.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#ffd23f'

def storm(c, t, dark=0.0):
    sky(c, '#4d5f8f', '#a9b8d6')
    c.drawRect(skia.Rect(0, 0, W, H), lin(c, (0, 0, 0, H), [col('#2a3558', int(160 + 60 * dark)), col('#2a3558', 0)]))

def storm_cloud(c, x, y, s, t, alpha=255):
    a = int(alpha)
    lobes = [(-230, 40, 95), (-120, -30, 130), (20, -70, 150), (160, -20, 125), (260, 45, 90),
             (-150, 70, 100), (0, 70, 115), (150, 75, 100)]
    for dx, dy, r in lobes:
        c.drawCircle(x + dx * s, y + (dy + 14) * s, r * s, P(color=col('#3a4566', a)))
    for dx, dy, r in lobes:
        c.drawCircle(x + dx * s, y + dy * s, r * s, rad(x + dx * s, y + (dy - 70) * s, r * s * 1.5, [col('#a3afcb', a), col('#5d6a8c', a)]))
    for dx, dy, r in lobes[:5]:
        c.drawCircle(x + (dx - r * 0.25) * s, y + (dy - r * 0.35) * s, r * 0.35 * s, P(color=col('#c3cce0', int(a * 0.35)), blur=12 * s))

def ground(c, y=1560, dark=False):
    c.drawRect(skia.Rect(0, y, W, H), lin(c, (0, y, 0, H), [col('#7a5a3a'), col('#4f3a26')]))
    c.drawRect(skia.Rect(0, y - 14, W, y + 10), P(color=col('#56b83a')))

def charge(c, x, y, sign, alpha=255, r=24):
    a = int(alpha); cc = '#ffd23f' if sign > 0 else '#2f9bff'
    c.drawCircle(x, y, r, P(color=col(cc, a)))
    c.drawCircle(x, y, r, P(color=col(NAVY, a), stroke=4))
    c.drawLine(x - r * 0.5, y, x + r * 0.5, y, P(color=col(NAVY, a), stroke=5))
    if sign > 0: c.drawLine(x, y - r * 0.5, x, y + r * 0.5, P(color=col(NAVY, a), stroke=5))

def flash(c, t, at, dur=0.25):
    k = prog(t, at, 0.03) * (1 - prog(t, at + 0.05, dur))
    if k > 0: c.drawRect(skia.Rect(0, 0, W, H), P(color=col('#ffffff', int(150 * k))))

def roof_house(c, x, y, s, rod=0.0, cable=0.0, current=0.0, alpha=255):
    """Plain house with optional rod on the roof ridge and a down conductor on the right wall to a ground rod."""
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRect(skia.Rect(-210, -260, 210, 0), lin(c, (0, -260, 0, 0), [col('#fff1d6', a), col('#f2dcb6', a)]))
    rf = skia.Path(); rf.moveTo(-250, -250); rf.lineTo(0, -430); rf.lineTo(250, -250); rf.close()
    c.drawPath(rf, lin(c, (0, -430, 0, -250), [col('#ff7a7a', a), col('#e0525a', a)]))
    c.drawRect(skia.Rect(-40, -130, 40, 0), P(color=col('#8a5a3a', a)))
    for wx in (-150, 90):
        c.drawRoundRect(skia.Rect(wx, -200, wx + 60, -140), 6, 6, P(color=col('#8fd3ff', a)))
        c.drawRoundRect(skia.Rect(wx, -200, wx + 60, -140), 6, 6, P(color=col(NAVY, a), stroke=4))
    c.drawRect(skia.Rect(-210, -260, 210, 0), P(color=col(NAVY, a), stroke=5)); c.drawPath(rf, P(color=col(NAVY, a), stroke=5))
    tip = -430 - 160 * clamp(rod)
    if rod > 0:
        c.drawLine(0, -430, 0, tip, P(color=col('#5a6478', a), stroke=12)); c.drawCircle(0, tip, 9, P(color=col('#5a6478', a)))
    path = [(0, -430), (230, -268), (232, 0), (232, 130)]
    if cable > 0:
        pp = skia.Path(); pp.moveTo(*path[0])
        for q in path[1:]: pp.lineTo(*q)
        c.drawPath(pp, P(color=col('#c46a2b', int(a * clamp(cable))), stroke=10))
    if current > 0:
        full = [(0, tip)] + path
        segs = [math.hypot(full[i + 1][0] - full[i][0], full[i + 1][1] - full[i][1]) for i in range(len(full) - 1)]
        d = clamp(current) * sum(segs); acc = 0; gp = skia.Path(); gp.moveTo(*full[0]); px, py = full[-1]
        for i, sg in enumerate(segs):
            if acc + sg >= d:
                u = (d - acc) / sg; px, py = lerp(full[i][0], full[i + 1][0], u), lerp(full[i][1], full[i + 1][1], u); gp.lineTo(px, py); break
            gp.lineTo(*full[i + 1]); acc += sg
        c.drawPath(gp, P(color=col('#b9d9ff', int(a * 0.7)), stroke=30, blur=10))
        c.drawPath(gp, P(color=col('#fff6a8', a), stroke=10))
        c.drawCircle(px, py, 30, rad(px, py, 30, [col('#ffffff', a), col('#fff6a8', 0)]))
        if current >= 1:
            for i in range(7):
                ang = math.radians(25 + i * 22)
                c.drawLine(232, 130, 232 + math.cos(ang) * 110, 130 + math.sin(ang) * 70, P(color=col('#fff6a8', int(a * 0.55)), stroke=6))
    c.restore()
    return (x, y + tip * s)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    storm(c, t)
    storm_cloud(c, 540, 770, 0.9, t)
    ground(c)
    tipx, tipy = skyscraper(c, 480, 1570, 0.42, t=t, current=prog(t, 0.55, 0.7) if t < 2.4 else 0.0)
    if 0.35 < t < 1.3: lightning_bolt(c, 520, 860, tipx, tipy, t, seed=3, w=20, branches=False)
    flash(c, t, 0.35)
    if t > t1:
        label_pill(c, 'a SAFE ROAD down', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.35, 'boing'), (0.6, 'whoosh'), (t1 + 0.4, 'pop')]

# ---------- 2: Cloud and ground charges ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    storm(c, t)
    storm_cloud(c, 540, 900, 1.1, t)
    ground(c)
    for i in range(7):
        k = ease_back(prog(t, t0 + 0.6 + i * 0.08, 0.3))
        if k > 0: charge(c, 260 + i * 95, 1020 + 14 * math.sin(t * 3 + i), -1, r=24 * k)
    for i in range(8):
        k = ease_back(prog(t, t0 + 1.2 + i * 0.08, 0.3))
        if k > 0: charge(c, 170 + i * 105, 1500, 1, r=22 * k)
    if t > t1 + 0.4:
        sp = ease_out(prog(t, t1 + 0.4, 0.3))
        if (t - t1) < 1.6: lightning_bolt(c, 540, 1060, 560, lerp(1060, 1490, sp), t, seed=8, w=18)
    flash(c, t, t1 + 0.55)
    label_pill(c, 'a GIANT spark', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'EASIEST path wins', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.6, 'click'), (t0 + 1.2, 'click'), (t1 + 0.2, 'pop'), (t1 + 0.5, 'boing')]

# ---------- 3: Without a rod ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    storm(c, t)
    ground(c)
    roof_house(c, 540, 1560, 1.25)
    hit = t0 + 1.0
    if hit < t < hit + 0.9:
        lightning_bolt(c, 480, 600, 540, 1560 - 430 * 1.25, t, seed=12, w=18, branches=False)
    flash(c, t, hit)
    if t > hit:
        # jagged hot paths through the walls
        k = prog(t, hit, 0.6) * (1 - 0.5 * prog(t, t1 + 1.5, 1.0))
        for i, pts in enumerate([[(540, 1022), (500, 1150), (560, 1280), (520, 1420), (560, 1560)],
                                 [(540, 1022), (640, 1160), (610, 1330), (700, 1560)]]):
            p = skia.Path(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.drawPath(p, P(color=col(HOT, int(200 * k)), stroke=22, blur=10))
            c.drawPath(p, P(color=col('#ffe08a', int(255 * k)), stroke=7))
    label_pill(c, 'NO rod', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'roof + WIRING at risk', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 1.0, 'boing'), (t1 + 0.2, 'pop')]

# ---------- 4: The rod system ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#dfe9f7', '#ffffff')
    ground(c)
    rod = ease_out(prog(t, t0 + 0.4, 0.6)); cab = ease_in_out(prog(t, t0 + 1.4, 1.2))
    roof_house(c, 470, 1560, 1.15, rod=rod, cable=cab)
    # ground rod
    gk = ease_out(prog(t, t0 + 2.4, 0.5))
    if gk > 0: c.drawLine(470 + 232 * 1.15, 1560, 470 + 232 * 1.15, 1560 + 130 * 1.15 * gk + 10, P(color=col('#5a6478'), stroke=16))
    if t > t1:
        k = ease_back(prog(t, t1 + 0.3, 0.4))
        label_pill(c, 'metal = HIGHWAY', 790, 1130, size=36, k=k, fill=NAVY, hi=GOLD)
        label_pill(c, 'brick = dirt road', 300, 1680, size=34, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'ROD + cable + ground', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.4, 'whoosh'), (t0 + 2.4, 'click'), (t1 + 0.3, 'pop'), (t1 + 1.2, 'pop')]

# ---------- 5: AHA – current goes down the cable ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    storm(c, t)
    ground(c)
    hit = t0 + 0.6
    cur = prog(t, hit + 0.05, 1.1)
    tipx, tipy = roof_house(c, 470, 1560, 1.15, rod=1.0, cable=1.0, current=cur if t < t1 + 2.5 else 0)
    c.drawLine(470 + 232 * 1.15, 1560, 470 + 232 * 1.15, 1560 + 150, P(color=col('#5a6478'), stroke=16))
    if hit < t < hit + 0.8: lightning_bolt(c, 380, 600, tipx, tipy, t, seed=21, w=18, branches=False)
    flash(c, t, hit)
    label_pill(c, 'down the CABLE', 540, 690, size=46, k=ease_back(prog(t, hit + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'house SPARED', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi='#3fd07a')

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'boing'), (t0 + 0.8, 'whoosh'), (t1 + 0.2, 'ding')]

# ---------- 6: It doesn't reach out – streamer meets leader ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    storm(c, t)
    storm_cloud(c, 540, 800, 0.85, t)
    ground(c)
    tipx, tipy = roof_house(c, 540, 1560, 0.8, rod=1.0, cable=1.0)
    # leader steps down
    lead = ease_in_out(prog(t, t1 + 0.2, 2.2))
    ly = lerp(900, tipy - 85, lead)
    if lead > 0:
        rnd = random.Random(4); pts = [(560, 900)]; n = 8
        for i in range(1, n + 1):
            yy = lerp(900, ly, i / n); pts.append((540 + rnd.uniform(-50, 50), yy))
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.drawPath(p, P(color=col('#b9d9ff', 160), stroke=16, blur=6)); c.drawPath(p, P(color=col('#ffffff', 220), stroke=5))
    # upward streamer from the rod tip
    st = ease_out(prog(t, t1 + 2.0, 0.5))
    if st > 0:
        c.drawLine(tipx, tipy, tipx + 10 * math.sin(t * 20), tipy - 80 * st, P(color=col('#fff6a8', 230), stroke=8))
        c.drawCircle(tipx, tipy - 80 * st, 16, rad(tipx, tipy - 80 * st, 16, [col('#ffffff'), col('#fff6a8', 0)]))
    # 'miles away' – rod has no reach
    if t < t1:
        k = ease_back(prog(t, t0 + 1.0, 0.4))
        for sx in (-1, 1):
            arrow(c, tipx + sx * 60, tipy - 40, tipx + sx * 300, tipy - 200, colr='#ffffff', w=10, alpha=int(200 * k), head=k)
        if k > 0: cross_mark(c, tipx, tipy - 160, 70, ease_back(prog(t, t0 + 1.8, 0.35)))
    label_pill(c, 'NO long reach', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'a spark RISES to meet it', 540, 690, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def cross_mark(c, x, y, r, k):
    if k <= 0: return
    for sgn in (-1, 1):
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col(HOT), stroke=24))
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col('#ffffff', 120), stroke=6))

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.8, 'boing'), (t1 + 0.2, 'whoosh'), (t1 + 2.0, 'sparkle')]

# ---------- 7: Wild part – skyscraper hit ~20x a year ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    storm(c, t, dark=0.4)
    storm_cloud(c, 540, 740, 0.8, t, alpha=230)
    ground(c)
    hits = [t0 + 0.8, t0 + 2.2, t1 + 0.6, t1 + 1.6]
    cur = 0.0
    for h in hits:
        if h < t < h + 1.2: cur = prog(t, h + 0.05, 0.9)
    tipx, tipy = skyscraper(c, 470, 1570, 0.58, t=t, current=cur)
    for i, h in enumerate(hits):
        if h < t < h + 0.6: lightning_bolt(c, 420 + 60 * i, 800, tipx, tipy, t, seed=30 + i, w=18, branches=False)
        flash(c, t, h, dur=0.2)
    n = sum(1 for h in hits if t > h)
    label_pill(c, 'about 20x a YEAR', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'and it’s FINE', 820, 1180, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi='#3fd07a')

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.8, 'boing'), (t0 + 2.2, 'boing'), (t1 + 0.3, 'pop'), (t1 + 0.6, 'boing')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    sky(c, '#dfe9f7', '#ffffff')
    ground(c, y=1420)
    roof_house(c, 540, 1420, 0.75, rod=1.0, cable=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'not a MAGNET, a road', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: silent OWLS', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do lightning rods work?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Do lightning rods attract lightning?', 'Do rods ATTRACT lightning?'),
            ('Not really. They give it a safe road down.', 'No. They give it a ROAD')], tail=0.5),
        dict(name='charges', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Lightning is a giant spark between a storm cloud and the ground.', 'A GIANT spark'),
            ('And it always takes the easiest path it can find.', 'The EASIEST path wins')], tail=0.6),
        dict(name='norod', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Hit a house without a rod, and it forces its way through.', 'Without a ROD'),
            ('Through the roof, the walls, even the wiring.', 'Roof, walls, WIRING')], tail=0.5),
        dict(name='system', draw=s4, sfx_fn=s4_sfx, ambience=None, lines=[
            ('A rod is a metal tip at the highest point, wired straight into the ground.', 'Metal tip, wired to GROUND'),
            ('For electricity, that metal is a highway next to a dirt road.', 'Metal is a HIGHWAY')], tail=0.5),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, lines=[
            ('So when lightning strikes, it races down the cable into the earth.', 'Down the CABLE'),
            ('The house is spared.', 'The house is SPARED')], tail=1.0),
        dict(name='reach', draw=s6, sfx_fn=s6_sfx, lines=[
            ("And no, a rod can't pull lightning from far away.", 'It has no long REACH'),
            ('Only when a strike is already close does the tip send a small spark up to meet it.', 'A spark RISES to meet it')], tail=0.5),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: the Empire State Building gets hit about twenty times a year.", 'Hit about 20 TIMES a year'),
            ("Thanks to its rod, it's just a normal day at the office.", 'And it’s totally FINE')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, ambience=None, lines=[
            ("So a lightning rod isn't a magnet. It's a safe road down.", 'Not a magnet: a ROAD'),
            ('Next: how owls fly in total silence.', 'Next: silent OWLS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
