"""Episode 85 (EN, general audience): Why do you float so easily in the Dead Sea?
Facts checked (Wikipedia "Dead Sea"; Live Science "Why is the Dead Sea so salty?"; NOAA JetStream; NASA Earth
Observatory "Getting saltier"; WorldAtlas; Discover Wildlife "Dead Sea facts"):
- The Dead Sea's water is about 34 % salt - roughly 9-10 times saltier than the ocean (~3.5 %).
- Its density is about 1.24 kg per litre, vs. 1.00 for fresh water and ~1.03 for sea water.
- Buoyancy (Archimedes' principle): a floating body sinks until the water it pushes aside weighs as much as the body.
  The human body averages roughly 1 kg/L (slightly less with air in the lungs), so in water of 1.24 kg/L only about
  four-fifths of the body's volume needs to be under water - you float high, and you cannot really sink.
- The shore lies about 430 m below sea level - the lowest land on Earth - and the water level has been falling by
  about a metre per year.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#ffd23f'
TEAL = '#2a9fa8'

def desert(c, t):
    sky(c, '#ffe9c2', '#fff8ec', mid='#ffd9a0')
    c.drawCircle(820, 760, 90, rad(820, 760, 260, [col('#fff3c4', 160), col('#fff3c4', 0)]))
    c.drawCircle(820, 760, 70, P(color=col('#ffd23f')))
    p = skia.Path(); p.moveTo(0, 1180); p.cubicTo(200, 1060, 360, 1140, 520, 1080); p.cubicTo(700, 1010, 900, 1120, 1080, 1060)
    p.lineTo(1080, 1300); p.lineTo(0, 1300); p.close()
    c.drawPath(p, lin(c, (0, 1010, 0, 1300), [col('#e8b37a'), col('#c98d55')]))

def lightbg(c):
    sky(c, '#eaf6f6', '#ffffff')

def panel(c, x0, y0, x1, y1, alpha=255):
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#0b1a3a', int(alpha * 0.18)), blur=10))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#ffffff', alpha)))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col(NAVY, alpha), stroke=6))

def jug(c, x, y, salty, label, alpha=255):
    """1-litre beaker sitting with its base at y."""
    a = int(alpha)
    body = skia.Rect(x - 80, y - 200, x + 80, y)
    c.drawRoundRect(body, 18, 18, P(color=col('#ffffff', int(a * 0.6))))
    c.save(); c.clipRect(skia.Rect(x - 80, y - 170, x + 80, y), doAntiAlias=True)
    c.drawRoundRect(body, 18, 18, lin(c, (0, y - 170, 0, y), [col(mix_hx('#7fc6ff', '#8fe3d8', salty), a), col(mix_hx('#2f80d9', TEAL, salty), a)]))
    if salty > 0:
        rnd = random.Random(2)
        for i in range(int(18 * salty)):
            px, py = rnd.uniform(x - 65, x + 65), rnd.uniform(y - 160, y - 12)
            c.drawRect(skia.Rect(px - 5, py - 5, px + 5, py + 5), P(color=col('#ffffff', int(a * 0.85))))
    c.restore()
    c.drawRoundRect(body, 18, 18, P(color=col(NAVY, a), stroke=5))
    text_block(c, label, x, y - 240, size=34, fill=NAVY, hi=NAVY, stroke='#ffffff', maxw=260, alpha=a)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    desert(c, t)
    floating_person(c, 540, 1280, 1.05, t=t, sink=0.0, book=ease_out(prog(t, t1 + 0.2, 0.8)))
    floating_water(c, 1280, t, y1=H, salty=1.0)
    if t > t1:
        label_pill(c, 'like a COUCH', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.2, 'whoosh'), (t1 + 0.3, 'click'), (t1 + 0.5, 'pop')]

# ---------- 2: One third salt ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    c.save(); c.translate(300, 1450); c.scale(1.5, 1.5)
    jug(c, 0, 0, 0.0, 'OCEAN', alpha=255 * ease_out(prog(t, t1, 0.4)) if t > t1 else 0)
    c.restore()
    # salt pile growing next to a glass: 1/3 of the water's mass
    gk = ease_out(prog(t, t0 + 0.4, 0.5))
    c.save(); c.translate(540 if t < t1 else lerp(540, 760, ease_in_out(prog(t, t1, 0.6))), 0)
    c.save(); c.translate(0, 1450); c.scale(1.5, 1.5)
    jug(c, 0, 0, ease_in_out(prog(t, t0 + 0.8, 1.5)), 'DEAD SEA', alpha=255 * gk)
    c.restore()
    for i in range(6):
        k = ease_back(prog(t, t0 + 0.6 + i * 0.12, 0.3))
        drop = ease_in_out(prog(t, t0 + 1.2 + i * 0.15, 0.7))
        if k > 0 and drop < 1: salt_crystal(c, -150 + (i % 3) * 150, lerp(860 + (i // 3) * 130, 1250, drop), 0.9 * k, t, seed=i, face_on=False, alpha=255 * (1 - drop))
    c.restore()
    label_pill(c, 'about 1/3 SALT', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, '10x the OCEAN', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.6, 'click'), (t0 + 1.0, 'click'), (t1, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 3: Heavier water ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    tilt = 9 * ease_back(prog(t, t0 + 1.0, 0.9))
    def L(c_, px, py): jug(c_, px, py, 0.0, '')
    def R(c_, px, py): jug(c_, px, py, 1.0, '')
    balance_scale(c, 540, 960, 1.15, tilt=tilt, left=L, right=R)
    ang = math.radians(tilt); Lx = 330 * 1.15
    lyy = 960 - Lx * math.sin(ang) + 230 * 1.15; ryy = 960 + Lx * math.sin(ang) + 230 * 1.15
    if t > t1:
        label_pill(c, '1.00 kg', 540 - Lx, lyy + 110, size=38, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, '1.24 KG', 540 + Lx, ryy + 110, size=38, k=ease_back(prog(t, t1 + 0.7, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'HEAVY water', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=TEAL)
    if t > t1:
        label_pill(c, 'a QUARTER heavier', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.0, 'boing'), (t1 + 0.3, 'pop'), (t1 + 0.7, 'pop')]

# ---------- 4: Push water aside, it pushes back ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    panel(c, 140, 820, 940, 1520)
    c.save(); c.clipRect(skia.Rect(140, 820, 940, 1520), doAntiAlias=True)
    sk = ease_out(prog(t, t0 + 0.3, 1.2))
    floating_person(c, 540, 1180, 0.8, t=t, sink=lerp(-0.5, 0.6, sk))
    floating_water(c, 1180 - 30 * sk, t, x0=140, x1=940, y1=1520)
    c.restore()
    # displaced water arrows + buoyancy arrow
    ak = ease_out(prog(t, t0 + 1.2, 0.6))
    if ak > 0:
        arrow(c, 420, 1240, 230, 1240, colr='#ffffff', w=12, head=ak, alpha=int(230 * ak))
        arrow(c, 660, 1240, 850, 1240, colr='#ffffff', w=12, head=ak, alpha=int(230 * ak))
    bk = ease_out(prog(t, t0 + 2.0, 0.6))
    if bk > 0: arrow(c, 540, 1470, 540, lerp(1470, 1270, bk), colr=GOLD, w=22, head=bk)
    if t > t1:
        label_pill(c, 'EQUAL weights = float', 540, 1620, size=40, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'water PUSHES back', 540, 690, size=46, k=ease_back(prog(t, t0 + 2.0, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t0 + 1.2, 'pop'), (t0 + 2.0, 'boing'), (t1 + 0.4, 'pop')]

# ---------- 5: AHA – side by side ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    rk = ease_in_out(prog(t, t1 + 0.2, 1.4))
    for i, (y0, salty, lab, hi) in enumerate([(820, 0.0, 'fresh water', SKYB), (1210, 1.0, 'DEAD SEA', TEAL)]):
        panel(c, 120, y0, 960, y0 + 330)
        c.save(); c.clipRect(skia.Rect(120, y0, 960, y0 + 330), doAntiAlias=True)
        c.drawRect(skia.Rect(120, y0, 960, y0 + 330), lin(c, (0, y0, 0, y0 + 330), [col('#fff6e6'), col('#ffffff')]))
        wl = y0 + 190
        sink = 0.95 if salty == 0 else lerp(0.95, -0.2, rk)
        floating_person(c, 560, wl, 0.62, t=t + i, sink=sink)
        floating_water(c, wl, t + i, x0=120, x1=960, y1=y0 + 330, salty=salty)
        c.restore()
        label_pill(c, lab, 260, y0 + 50, size=34, k=ease_back(prog(t, t0 + 0.3 + i * 0.4, 0.4)), fill=NAVY, hi=hi)
    label_pill(c, 'fresh: sink DEEP', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'ride HIGH', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 0.7, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 1.0, 'ding')]

# ---------- 6: You can't sink, legs pop up ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    desert(c, t)
    bob = ease_back(prog(t, t0 + 0.6, 0.9))
    floating_person(c, 540, 1320, 1.0, t=t, sink=lerp(0.9, 0.0, bob))
    floating_water(c, 1320, t, y1=H, salty=1.0)
    if t > t0 + 0.3 and t < t0 + 1.4:
        arrow(c, 540, 1150, 540, 1290, colr=NAVY, w=14, alpha=200)
    label_pill(c, 'you CAN’T sink', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'swimming is AWKWARD', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t0 + 0.6, 'boing'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part – lowest land on Earth ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#cfe6ff', '#fff8ec')
    sea_y = 900
    # cross-section: ocean level line, valley down to the Dead Sea
    prof = skia.Path(); prof.moveTo(0, sea_y + 40); prof.lineTo(180, sea_y + 20); prof.cubicTo(340, sea_y + 30, 380, 1520, 520, 1530)
    prof.lineTo(760, 1530); prof.cubicTo(860, 1520, 900, sea_y, 1080, sea_y - 40); prof.lineTo(1080, H); prof.lineTo(0, H); prof.close()
    c.drawPath(prof, lin(c, (0, sea_y, 0, H), [col('#e8b37a'), col('#a8723f')]))
    drop = ease_in_out(prog(t, t1 + 0.4, 2.0))
    lvl = 1380 + 40 * drop
    c.save(); c.clipRect(skia.Rect(0, lvl, W, 1535)); inv = skia.Path(); inv.addRect(skia.Rect(0, 0, W, H)); inv.addPath(prof)
    inv.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(inv, lin(c, (0, lvl, 0, 1530), [col('#8fe3d8'), col(TEAL)])); c.restore()
    c.drawPath(prof, P(color=col('#7a5228'), stroke=5))
    c.drawRect(skia.Rect(0, sea_y + 20, 180, H), P(color=col(SKYB, 0)))
    # sea-level dashed line
    for xx in range(0, 1081, 50): c.drawLine(xx, sea_y, xx + 28, sea_y, P(color=col(SKYB), stroke=6))
    label_pill(c, 'SEA LEVEL', 900, sea_y - 50, size=34, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    rk = ease_out(prog(t, t0 + 1.2, 1.0))
    if rk > 0:
        arrow(c, 640, sea_y + 20, 640, lerp(sea_y + 20, lvl - 20, rk), colr=HOT, w=14, head=rk)
        label_pill(c, '−430 M', 400, 1180, size=40, k=ease_back(prog(t, t0 + 2.0, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'LOWEST land on Earth', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, '~1 M lower every year', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.2, 'whoosh'), (t0 + 2.0, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    desert(c, t)
    floating_person(c, 540, 1300, 0.9, t=t, sink=0.0, book=1.0)
    floating_water(c, 1300, t, y1=H, salty=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'HEAVY water lifts you', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: FIREWORK colors', 540, 810, size=40, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do you float so easily in the Dead Sea?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do you float so easily in the Dead Sea?', 'Why float in the DEAD SEA?'),
            ('You can lie back and read, like the water is a couch.', 'The water is a COUCH')], tail=0.7),
        dict(name='salt', draw=s2, sfx_fn=s2_sfx, ambience=None, lines=[
            ('Its water is about one third salt.', 'About one third SALT'),
            ("That's almost ten times saltier than the ocean.", '10x saltier than the OCEAN')], tail=0.9),
        dict(name='heavy', draw=s3, sfx_fn=s3_sfx, ambience=None, lines=[
            ('All that salt makes the water heavy.', 'Salt makes it HEAVY'),
            ('A liter weighs about a quarter more than fresh water.', 'A QUARTER heavier')], tail=0.9),
        dict(name='push', draw=s4, sfx_fn=s4_sfx, lines=[
            ('When you get in, you push water aside, and it pushes back up.', 'Water PUSHES back'),
            ('You float once the water you moved weighs as much as you.', 'Equal WEIGHT, you float')], tail=0.5),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, lines=[
            ('In fresh water you sink almost all the way to get there.', 'Fresh water: sink DEEP'),
            ('In heavy water a little is enough, so you ride high.', 'Heavy water: ride HIGH')], tail=0.9),
        dict(name='cantsink', draw=s6, sfx_fn=s6_sfx, lines=[
            ("You're lighter than this water, so you simply can't sink.", "You CAN'T sink"),
            ('Swimming is the hard part. Your legs keep popping up.', 'Your legs POP up')], tail=0.8),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience=None, lines=[
            ("Here's the wild part: its shore is about 430 meters below sea level.", '430 METERS below sea level'),
            ("It's the lowest land on Earth, and it drops about a meter every year.", 'Dropping a METER a year')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('Salty water is heavier, so it lifts you higher.', 'Heavier water, HIGHER float'),
            ('Next: how fireworks get their colors.', 'Next: FIREWORK colors'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
