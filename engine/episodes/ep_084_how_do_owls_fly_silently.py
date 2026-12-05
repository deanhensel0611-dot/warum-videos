"""Episode 84 (EN, general audience): How do owls fly silently?
Facts checked (Audubon "The silent flight of owls, explained"; Jaworski & Peake, J. R. Soc. Interface / PMC review of
owl-wing aeroacoustics; Bachmann et al. 2007 Frontiers in Zoology "Morphometric characterisation of wing feathers of
the barn owl"; Univ. of Cambridge "The owl and the wind turbine: how stealth feathers could help reduce noise
pollution"; PBS NewsHour "Owls' silent flight inspires quieter technology"):
- Most wing noise comes from turbulence - air becoming chaotic around the wing and especially at the trailing edge.
- Owl flight feathers have three special features: a comb of stiff serrations on the leading edge (breaks the oncoming
  air into smaller, weaker eddies), a soft fringe on the trailing edge (lets the air leave without a loud flutter),
  and a velvety, downy upper surface (dampens noise and feather-on-feather rustling).
- Large wings relative to body weight (low wing loading) let owls glide slowly with few wingbeats, which also keeps
  noise down. Owls are quietest exactly in the frequency range their prey hears best.
- Engineers study owl feathers to design quieter fans and wind turbine blades (serrated/porous trailing edges).
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#ffd23f'

def dusk(c, t):
    sky(c, '#1d2a5c', '#5a6fb0', mid='#2f3f80'); stars(c, t, seed=4, n=60, y1=1100, a=0.7)
    c.drawCircle(860, 820, 80, rad(860, 820, 200, [col('#fff6d8', 120), col('#fff6d8', 0)]))
    c.drawCircle(860, 820, 70, P(color=col('#fff3c4')))

def lightbg(c):
    sky(c, '#eef3fb', '#ffffff')

def panel(c, x0, y0, x1, y1, alpha=255):
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#0b1a3a', int(alpha * 0.18)), blur=10))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#ffffff', alpha)))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col(NAVY, alpha), stroke=6))

def meter(c, x, y, level, label, colr, alpha=255):
    """Simple loudness bar meter."""
    a = int(alpha)
    c.drawRoundRect(skia.Rect(x - 40, y - 300, x + 40, y), 20, 20, P(color=col('#ffffff', int(a * 0.85))))
    lv = clamp(level)
    if lv > 0.01: c.drawRoundRect(skia.Rect(x - 30, y - 10 - 280 * lv, x + 30, y - 10), 14, 14, P(color=col(colr, a)))
    c.drawRoundRect(skia.Rect(x - 40, y - 300, x + 40, y), 20, 20, P(color=col(NAVY, a), stroke=5))
    label_pill(c, label, x, y + 60, size=34, fill=NAVY, hi=colr, alpha=int(a * 0.95))

PIGEON = dict(body='#8d97a8', belly='#d9dee6', wing='#6f7a8e')

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    dusk(c, t)
    # pigeon flaps across loudly, then owl glides in silently
    if t < t1 + 0.6:
        px = lerp(-150, 1250, prog(t, 0.0, t1 + 0.6))
        bird(c, px, 1000, 0.9, t * 1.6, **PIGEON)
        sound_rings(c, px, 1000, t, 0.1, n=4, colr='#ffffff', speed=380, life=1.0, w=10, a0=-150, sweep=120)
        sound_rings(c, px, 1000, t, 0.6, n=4, colr='#ffffff', speed=380, life=1.0, w=10, a0=-150, sweep=120)
    ok = ease_out(prog(t, t1, 1.2))
    if ok > 0:
        owl_flying(c, 540, lerp(1700, 1220, ok), 0.85 * lerp(0.6, 1.0, ok), t)
    label_pill(c, 'WHOOSH', 300, 820, size=44, k=ease_back(prog(t, 0.3, 0.3)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, '... SILENCE', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (0.3, 'pop'), (0.6, 'whoosh'), (t1 + 0.5, 'pop')]

# ---------- 2: Where wing noise comes from ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    owl_feather(c, 520, 1120, 1.0, t=t, plain=True)
    # air streams arriving from the left
    for i in range(6):
        y = 930 + i * 60; u = (t * 0.6 + i * 0.17) % 1.0
        x0 = lerp(-50, 600, u)
        c.drawLine(x0, y, x0 + 160, y, P(color=col(SKYB, int(200 * math.sin(u * math.pi))), stroke=8))
    # messy swirls behind the trailing edge
    k = prog(t, t0 + 1.0, 0.8)
    if k > 0:
        for i, (x, y, r) in enumerate([(640, 1290, 60), (800, 1250, 75), (480, 1320, 50), (920, 1180, 55), (720, 1380, 45)]):
            swirl(c, x + 8 * math.sin(t * 3 + i), y, r * k, t, alpha=int(230 * k), colr=HOT, w=8, spin=1 if i % 2 else -1)
    if t > t1:
        sound_rings(c, 800, 1300, t, t1 + 0.3, n=4, colr=HOT, speed=300, life=1.2, w=10, a0=-30, sweep=60)
        sound_rings(c, 800, 1300, t, t1 + 1.3, n=4, colr=HOT, speed=300, life=1.2, w=10, a0=-30, sweep=60)
    label_pill(c, 'MESSY air', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'swirls = NOISE', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.3, 'whoosh')]

# ---------- 3: Comb on the leading edge (AHA) ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    ck = ease_in_out(prog(t, t0 + 0.8, 0.6))
    owl_feather(c, 520, 1150, 1.0, t=t, comb=ck)
    # magnifier circle on the comb
    mk = ease_back(prog(t, t0 + 1.2, 0.5))
    if mk > 0:
        mx, my, mr = 300, 900, 150 * mk
        c.drawCircle(mx, my, mr, P(color=col('#ffffff')))
        c.save(); pth = skia.Path(); pth.addCircle(mx, my, mr); c.clipPath(pth, doAntiAlias=True)
        for i in range(6):
            bx = mx - 130 + i * 52
            hk = skia.Path(); hk.moveTo(bx, my + 60); hk.cubicTo(bx - 12, my, bx + 30, my - 50, bx + 60, my - 50)
            c.drawPath(hk, P(color=col(HOT), stroke=12))
        c.restore()
        c.drawCircle(mx, my, mr, P(color=col(NAVY), stroke=8))
        c.drawLine(mx + mr * 0.7, my + mr * 0.7, mx + mr * 1.05, my + mr * 1.05, P(color=col(NAVY), stroke=16))
    # big swirls get chopped into small gentle ones
    if t > t1:
        k = ease_in_out(prog(t, t1 + 0.3, 1.2))
        for i in range(10):
            x = 640 + (i % 5) * 70; y = 1290 + (i // 5) * 70
            swirl(c, x, y, lerp(0, 24, k), t, alpha=int(200 * k), colr=SKYB, w=5, spin=1 if i % 2 else -1)
        for i in range(6):
            y = 900 + i * 50; u = (t * 0.6 + i * 0.2) % 1.0; x0 = lerp(-50, 500, u)
            c.drawLine(x0, y, x0 + 140, y, P(color=col(SKYB, int(180 * math.sin(u * math.pi) * k)), stroke=6))
    label_pill(c, 'a COMB edge', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'small, GENTLE swirls', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'pop'), (t0 + 1.2, 'click'), (t1 + 0.4, 'ding')]

# ---------- 4: Fringe on the trailing edge ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    fk = ease_in_out(prog(t, t0 + 0.6, 0.8))
    owl_feather(c, 520, 1060, 1.0, t=t, comb=1.0, fringe=fk)
    # paintbrush analogy
    bk = ease_back(prog(t, t0 + 2.0, 0.5))
    if bk > 0:
        c.save(); c.translate(560, 1460); c.rotate(-8); c.scale(bk, bk)
        c.drawRoundRect(skia.Rect(-320, -22, -40, 22), 18, 18, P(color=col('#c46a2b')))
        c.drawRect(skia.Rect(-60, -30, 0, 30), P(color=col('#b9c6d8')))
        for i in range(14):
            yy = -26 + i * 4; c.drawLine(0, yy, 110 + 10 * math.sin(i * 1.3 + t * 2), yy * 1.6, P(color=col('#6b4a2a'), stroke=5))
        c.restore()
    if t > t1:
        for i in range(5):
            y = 1200 + i * 30; u = (t * 0.5 + i * 0.2) % 1.0; x0 = lerp(700, 1000, u)
            c.drawLine(x0, y, x0 + 90, y + 6, P(color=col(SKYB, int(150 * math.sin(u * math.pi))), stroke=5))
    label_pill(c, 'a soft FRINGE', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'air leaves QUIETLY', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 2.0, 'pop'), (t1 + 0.2, 'whoosh')]

# ---------- 5: Velvet top ----------
def s5(c, t, D, cues):
    t0 = cues[0]['start']
    lightbg(c)
    vk = ease_in_out(prog(t, t0 + 0.6, 1.0))
    for i, dy in enumerate((-40, 40)):
        owl_feather(c, 520 + i * 40 + 12 * math.sin(t * 2.2 + i), 1060 + dy * 2.5, 0.85, t=t, comb=1.0, velvet=vk)
    # rustle marks fade out as velvet appears
    rk = 1 - vk
    if rk > 0.05:
        for i in range(3):
            x = 700 + i * 60
            c.drawLine(x, 1010, x + 20, 980, P(color=col(HOT, int(220 * rk)), stroke=8))
            c.drawLine(x + 20, 1110, x + 40, 1080, P(color=col(HOT, int(220 * rk)), stroke=8))
    label_pill(c, 'VELVET on top', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if len(cues) > 1 and t > cues[1]['start']:
        label_pill(c, 'no RUSTLE', 540, 1500, size=42, k=ease_back(prog(t, cues[1]['start'] + 0.2, 0.4)), fill=NAVY, hi='#3fd07a')

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'sparkle'), (t1 + 0.2, 'pop')]

# ---------- 6: Big wings, slow glide ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dusk(c, t)
    gx = lerp(540, 540, 0); gy = 1150 + 20 * math.sin(t * 1.2)
    owl_flying(c, gx, gy, 0.9, t, flap=None if (t % 4.0) < 3.2 else ((t % 4.0) - 3.2) / 0.8)
    m1 = ease_out(prog(t, t1 + 0.2, 0.6))
    if m1 > 0:
        meter(c, 170, 1620, 0.85 * m1, 'pigeon', HOT, alpha=int(255 * m1))
        meter(c, 910, 1620, 0.12 * m1, 'owl', '#3fd07a', alpha=int(255 * m1))
    label_pill(c, 'BIG wings, few flaps', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'slow + QUIET', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi='#3fd07a')

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part – engineers copy it ----------
def turbine(c, x, y, s, t, serr=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    tw = skia.Path(); tw.moveTo(-18, 0); tw.lineTo(18, 0); tw.lineTo(30, 700); tw.lineTo(-30, 700); tw.close()
    c.drawPath(tw, lin(c, (-30, 0, 30, 0), [col('#ffffff'), col('#d5dde9')], vertical=False))
    c.drawPath(tw, P(color=col(NAVY), stroke=4))
    for i in range(3):
        c.save(); c.rotate(t * 40 + i * 120)
        bl = skia.Path(); bl.moveTo(0, -14); bl.cubicTo(120, -40, 380, -24, 470, -6); bl.lineTo(470, 6)
        bl.cubicTo(380, 30, 120, 34, 0, 14); bl.close()
        c.drawPath(bl, P(color=col('#ffffff'))); c.drawPath(bl, P(color=col(NAVY), stroke=4))
        if serr > 0:
            for k in range(10):
                xx = 200 + k * 26
                zz = skia.Path(); zz.moveTo(xx, 24); zz.lineTo(xx + 13, 24 + 22 * serr); zz.lineTo(xx + 26, 22)
                c.drawPath(zz, P(color=col(HOT), stroke=4))
        c.restore()
    c.drawCircle(0, 0, 34, P(color=col('#ffffff'))); c.drawCircle(0, 0, 34, P(color=col(NAVY), stroke=5))
    c.restore()

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#cfe6ff', '#ffffff')
    hills(c, y=1600, t=t, trees=False, flowers=False)
    sk = ease_out(prog(t, t0 + 0.4, 0.8))
    turbine(c, 600, lerp(2000, 1160, sk), 0.9, t, serr=ease_in_out(prog(t, t0 + 2.4, 0.8)))
    fk = ease_back(prog(t, t1 + 0.2, 0.5))
    if fk > 0:
        c.save(); c.translate(240, 1300); c.scale(fk, fk)
        c.drawCircle(0, 0, 130, P(color=col('#ffffff'))); c.drawCircle(0, 0, 130, P(color=col(NAVY), stroke=6))
        for i in range(5):
            c.save(); c.rotate(t * 300 + i * 72)
            bl = skia.Path(); bl.moveTo(0, 0); bl.cubicTo(40, -30, 100, -40, 110, -10); bl.cubicTo(100, 10, 50, 20, 0, 0); bl.close()
            c.drawPath(bl, P(color=col(SKYB))); c.restore()
        c.drawCircle(0, 0, 20, P(color=col(NAVY)))
        c.restore()
    label_pill(c, 'COPIED by engineers', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'QUIETER fans + turbines', 540, 690, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi='#3fd07a')

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 2.4, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    dusk(c, t)
    owl(c, 540, 1440, 0.95, t)
    c.drawRoundRect(skia.Rect(200, 1430, 880, 1470), 20, 20, P(color=col('#6b4a2a')))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'COMB, fringe, velvet', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: the DEAD SEA', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do owls fly silently?',
    music=False, faces=False, ambience='forest',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does an owl fly without a sound?', 'How do owls fly SILENTLY?'),
            ("A pigeon's wings whoosh. An owl's are almost silent.", 'Pigeon: WHOOSH. Owl: nothing')], tail=0.6),
        dict(name='noise', draw=s2, sfx_fn=s2_sfx, ambience=None, lines=[
            ('Wing noise comes from messy air, swirling off the feather edges.', 'Noise = MESSY air'),
            ('Big swirls make a loud whoosh.', 'Big SWIRLS, big whoosh')], tail=0.4),
        dict(name='comb', draw=s3, sfx_fn=s3_sfx, ambience=None, lines=[
            ('Owls have a comb of tiny hooks along the front edge of their wing feathers.', 'A COMB on the front edge'),
            ('It splits the air into small, gentle swirls that barely make a sound.', 'Small, GENTLE swirls')], tail=0.6),
        dict(name='fringe', draw=s4, sfx_fn=s4_sfx, ambience=None, lines=[
            ('The back edge is soft and frayed, like the tip of a paintbrush.', 'A soft FRINGE at the back'),
            ('So the air slips off quietly instead of flapping.', 'Air leaves QUIETLY')], tail=0.4),
        dict(name='velvet', draw=s5, sfx_fn=s5_sfx, ambience=None, lines=[
            ('And the top is covered in velvety fuzz,', 'VELVET on top'),
            ("so the feathers don't rustle when they rub.", 'No RUSTLE')], tail=0.4),
        dict(name='glide', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Add huge wings on a light body, and an owl can glide slowly with few flaps.', 'Huge wings, few FLAPS'),
            ("And it's quietest at exactly the pitches its prey hears best.", 'Quiet where PREY listen')], tail=0.5),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='wind', lines=[
            ("Here's the wild part: engineers now copy owl feathers.", 'Engineers COPY owls'),
            ('Serrated edges make fans and wind turbines quieter.', 'Quieter fans and TURBINES')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('Comb, fringe and velvet: a wing built for silence.', 'Built for SILENCE'),
            ('Next: why you float so easily in the Dead Sea.', 'Next: the DEAD SEA'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
