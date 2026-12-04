"""Episode 81 (EN, general audience): Why does bread go stale?
Facts checked (Scientific American "Experts: why does food get stale?"; BBC Science Focus "Why does bread go stale?";
IUFoST "The complexities of bread staling"; Tasting Table / Chowhound summaries citing food-science sources):
- During baking, starch granules absorb water and swell; their ordered structure breaks down (gelatinisation),
  giving a soft crumb.
- After baking, starch molecules (mainly amylopectin) slowly re-associate into ordered, crystal-like regions
  (retrogradation). This firms the crumb and binds water - the main cause of staling, not simple drying:
  bread sealed in a bag (no water loss) still goes stale. Moisture also migrates from crumb to crust.
- Refrigerator temperatures speed retrogradation up: bread stales several times faster in the fridge than at room
  temperature. Freezing (well below 0 C) practically stops it.
- Reheating (e.g. in the oven, above ~60 C) melts the starch crystals again and temporarily softens stale bread;
  it re-stales once it cools.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#fff6e6', '#ffffff')

def cross(c, x, y, r, k):
    if k <= 0: return
    for sgn in (-1, 1):
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col(HOT), stroke=30))
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col('#ffffff', 120), stroke=8))

def panel(c, x0, y0, x1, y1, alpha=255):
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#0b1a3a', int(alpha * 0.18)), blur=10))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#ffffff', alpha)))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col(NAVY, alpha), stroke=6))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    cut = ease_in_out(prog(t, 0.2, 1.0))
    bread_loaf(c, 540, 1420, 1.15, cut=cut, t=t)
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1.0
        c.drawCircle(400 + i * 140, lerp(1000, 820, u), 26 * (1 - u) + 4, P(color=col('#ffffff', int(160 * math.sin(u * math.pi) * (1 - prog(t, t1, 0.6))))))
    if t > t1:
        label_pill(c, 'it DRIES out?', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)
        cross(c, 540, 690, 120, ease_back(prog(t, t1 + 1.3, 0.35)))

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.2, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 1.3, 'boing')]

# ---------- 2: Baking – granules swell ----------
POS = [(300, 950), (560, 900), (800, 1000), (400, 1200), (680, 1240), (300, 1450), (560, 1480), (800, 1420)]
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    heat = prog(t, t0 + 0.3, 0.6)
    c.drawCircle(540, 1200, 900, rad(540, 1200, 900, [col('#ffb36b', int(90 * heat)), col('#ffb36b', 0)]))
    for i, (x, y) in enumerate(POS):
        sw = ease_in_out(prog(t, t0 + 1.2 + i * 0.15, 2.0))
        starch_granule(c, x, y, 70, swell=sw, t=t, seed=i)
    if t < t1 + 0.3:
        for i in range(10):
            u = (t * 0.7 + i / 10) % 1.0
            c.drawCircle(lerp(100 + i * 90, 540, u * 0.2), lerp(1600, 700, u), 10, P(color=col('#2f9bff', int(180 * math.sin(u * math.pi) * heat))))
    label_pill(c, 'STARCH grains', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.5, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'a soft GEL', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t0 + 1.2, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 3: Cooling – strands line up ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    order = ease_in_out(prog(t, t0 + 1.6, 3.5))
    panel(c, 200, 820, 880, 1480)
    starch_strands(c, 200, 820, 880, 1480, t, order=order)
    thermometer(c, 960, 1300, 0.6, level=lerp(0.8, 0.3, prog(t, t0 + 0.3, 2.5)), hot=mix_hx(HOT, SKYB, prog(t, t0 + 0.3, 2.5)))
    label_pill(c, 'COOLING down', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'stiff CRYSTALS', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.6, 'whoosh'), (t1 + 0.2, 'click')]

# ---------- 4: AHA – water locked, not lost ----------
def bag(c, x, y, s, alpha=255):
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-330, 40); p.lineTo(-310, -330); p.lineTo(310, -330); p.lineTo(330, 40); p.close()
    c.drawPath(p, P(color=col('#dff1ff', int(a * 0.35))))
    c.drawPath(p, P(color=col('#7d8aa3', a), stroke=6))
    c.drawRoundRect(skia.Rect(-60, -380, 60, -320), 20, 20, P(color=col(GOLD, a)))
    c.restore()

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    if t < t1:
        bread_loaf(c, 540, 1400, 0.9, cut=0.0)
        bag(c, 540, 1420, 1.0, alpha=int(255 * prog(t, t0 + 0.3, 0.4)))
        label_pill(c, 'SEALED bag', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'still STALE', 540, 1600, size=40, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=HOT)
    else:
        lk = ease_in_out(prog(t, t1 + 0.5, 1.6))
        panel(c, 200, 820, 880, 1480)
        starch_strands(c, 200, 820, 880, 1480, t, order=1.0, locked=lk)
        label_pill(c, 'water LOCKED in', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 2.2, 'pop'), (t1, 'whoosh'), (t1 + 0.6, 'ding')]

# ---------- 5: Oven trick ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    glow = prog(t, t0 + 0.4, 0.8)
    oven(c, 540, 1080, 0.8, glow=glow, t=t)
    bread_loaf(c, 540, 1140, 0.42, t=t, steam=prog(t, t0 + 1.5, 1.0))
    order = 1 - ease_in_out(prog(t, t0 + 1.2, 2.6))
    panel(c, 300, 1430, 780, 1610, alpha=255)
    starch_strands(c, 300, 1430, 780, 1610, t, order=order, n=7)
    label_pill(c, 'heat MELTS crystals', 540, 690, size=42, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'soft for a WHILE', 540, 690, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'click'), (t0 + 0.8, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 6: Wild part – fridge ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    fridge_front(c, 360, 1180, 0.95, t=t, hi='fridge' if t > t0 + 1.6 else None)
    sk = ease_back(prog(t, t0 + 2.4, 0.4))
    if sk > 0:
        stopwatch(c, 800, 1060, 110 * sk, (t * 1.6) % 1.0, label='FAST')
    label_pill(c, 'the FRIDGE', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.6, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'stales FASTER', 800, 1330, size=38, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.6, 'pop'), (t0 + 2.4, 'boing'), (t1 + 0.2, 'pop')]

# ---------- 7: Freezer ----------
def s7(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    fridge_front(c, 320, 1180, 0.95, t=t, hi='freezer' if t > t0 + 0.5 else None)
    panel(c, 600, 980, 880, 1300)
    starch_strands(c, 600, 980, 880, 1300, 0.0, order=0.15, n=6)
    snow(c, t, n=14, y0=640, y1=1600, alpha=int(200 * prog(t, t0 + 0.6, 0.6)))
    label_pill(c, 'FREEZER: paused', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'FREEZE, don’t chill', 720, 1450, size=36, k=ease_back(prog(t, t0 + 3.0, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'sparkle'), (t0 + 3.0, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c)
    bread_loaf(c, 540, 1330, 0.85, cut=1.0, t=t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'not dry, just STIFF', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how GPS works', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why does bread go stale?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why does bread go stale?', 'Why does bread go STALE?'),
            ("Most people think it dries out. That's mostly wrong.", 'Not DRYING out')], tail=0.6),
        dict(name='baking', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Flour is packed with tiny grains of starch.', 'Full of STARCH'),
            ('In the oven, they soak up water and swell into a soft gel.', 'They swell into a GEL')], tail=0.5),
        dict(name='cooling', draw=s3, sfx_fn=s3_sfx, lines=[
            ('But once the bread cools, the starch slowly tidies itself up.', 'The starch TIDIES up'),
            ('The strands line up into stiff, crystal-like bundles.', 'Into stiff CRYSTALS')], tail=0.5),
        dict(name='locked', draw=s4, sfx_fn=s4_sfx, lines=[
            ("That's why bread goes stale even when it's sealed tight in a plastic bag.", 'Even in a SEALED bag'),
            ("The water hasn't left. It's locked up inside the crystals.", 'The water is LOCKED in')], tail=0.8),
        dict(name='oven', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Warm stale bread in the oven, and the heat melts those crystals.', 'Heat MELTS the crystals'),
            ("It's soft again, at least until it cools down.", 'Soft for a WHILE')], tail=0.5),
        dict(name='fridge', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: the fridge is the worst place for bread.", 'The FRIDGE is worst'),
            ('Cool temperatures make it go stale several times faster.', 'Stale several times FASTER')], tail=0.6),
        dict(name='freezer', draw=s7, sfx_fn=s7_sfx, lines=[
            ('The freezer is the opposite: it almost stops the process. So freeze bread, never chill it.', 'FREEZE it, don’t chill it')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ("So stale bread isn't dry. Its starch just stiffened up.", 'Not dry, just STIFF'),
            ('Next: how GPS knows where you are.', 'Next: how GPS works'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
