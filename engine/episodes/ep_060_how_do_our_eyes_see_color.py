"""Episode 60 (EN, general audience): How do our eyes see color?
Facts checked (Berkeley Understanding Science "Different ways of seeing color"; Scientific American "Parallels between
shrimp and human color vision"; National Geographic "The mantis shrimp sees like a satellite" (Thoen et al., Science
2014); Nature/Eye review "Colour vision" (2017)):
- The lens focuses light onto the retina at the back of the eye. The retina has ~120 million rods (dim light, no
  colour) and ~6 million cones (colour, need brighter light) - which is why colours fade at night.
- Three cone types respond best to short (blue), medium (green) and long (red-ish) wavelengths. Each responds to a
  range of colours; the brain compares the three signals to work out the colour.
- Yellow light excites the red- and green-sensitive cones about equally; a screen showing only red + green sub-pixels
  produces the same signal, so we see yellow without any yellow light - screens use only red, green and blue.
- Mantis shrimp have 12 kinds of colour photoreceptors, yet in tests they were worse than humans at telling similar
  colours apart (Thoen et al. 2014) - they seem to recognise colours quickly instead of comparing them.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
RED, GRN, BLU = CONE_COLS['L'], CONE_COLS['M'], CONE_COLS['S']
YEL = '#ffd23f'

def spectrum_bar(c, x0, y0, x1, h, k=1.0, alpha=255):
    if k <= 0: return
    xe = lerp(x0, x1, k)
    c.save(); c.clipRect(skia.Rect(x0, y0, xe, y0 + h))
    c.drawRoundRect(skia.Rect(x0, y0, x1, y0 + h), h / 2, h / 2, lin(c, (x0, 0, x1, 0), [col(c_, alpha) for c_ in ('#8a5cff', '#3f8cff', '#3fc9c9', '#3fc95a', '#ffe14d', '#ff8a3c', '#ff3c3c')], vertical=False))
    c.restore()

def soft_bg(c, dark=0.0):
    sky(c, mix_hx('#2f9bff', '#0b1430', dark), mix_hx('#d8f2ff', '#1b2a4a', dark), mid=mix_hx('#86ccff', '#16244a', dark))

# ---------- 1: Hook (cold open: three sensors light up, spectrum fills) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    soft_bg(c, 0.85)
    spectrum_bar(c, 120, 760, 960, 60, k=0.45 + 0.55 * ease_out(prog(t, 0.0, 1.0)))
    for i, (cc, x) in enumerate(((BLU, 300), (GRN, 540), (RED, 780))):
        g = 0.5 + 0.5 * math.sin(t * 3 + i * 2.1)
        cone_cell(c, x, 1210, 1.6, colr=cc, glow=g * ease_out(prog(t, i * 0.15, 0.3)), alpha=int(255 * ease_out(prog(t, i * 0.15, 0.3))))
    label_pill(c, 'only 3 SENSORS', 540, 1560, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.02, 'pop'), (0.17, 'pop'), (0.32, 'pop'), (0.5, 'sparkle'), (t1 + 0.2, 'pop')]

# ---------- 2: Light focused onto the retina ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    soft_bg(c, 0.2)
    gk = prog(t, t1 + 0.2, 0.6)
    eye_section(c, 500, 1120, 1.05, t, ray=prog(t, t0 + 0.4, 1.6), ray_col=YEL, retina_glow=gk)
    label_pill(c, 'LENS', 270, 900, size=42, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'RETINA', 760, 820, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)
        label_pill(c, 'light SENSORS', 540, 1560, size=46, k=ease_back(prog(t, t1 + 1.0, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.2, 'sparkle'), (t1 + 0.3, 'pop'), (t1 + 1.0, 'pop')]

# ---------- 3: Rods vs cones; colors fade at night ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    nk = ease_in_out(prog(t, t1 + 0.2, 1.2))
    soft_bg(c, 0.3 + 0.6 * nk)
    xs = [150 + i * 130 for i in range(7)]
    rnd = random.Random(4)
    cone_slots = {1: BLU, 3: GRN, 5: RED}
    for i, x in enumerate(xs):
        ak = ease_out(prog(t, t0 + 0.1 + i * 0.05, 0.4))
        if i in cone_slots:
            cone_cell(c, x, 1230 + rnd.uniform(-10, 10), 1.4, colr=cone_slots[i], alpha=int(255 * ak * (1 - 0.75 * nk)))
        else:
            rod_cell(c, x, 1300 + rnd.uniform(-10, 10), 1.4, alpha=int(255 * ak), glow=nk)
    k0 = ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3))
    label_pill(c, '120 million RODS', 540, 720, size=44, k=k0, fill=NAVY, hi='#8a7ad6')
    label_pill(c, '6 million CONES', 540, 1560, size=44, k=ease_back(prog(t, t0 + 1.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'dim light: only RODS', 540, 720, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi='#8a7ad6')
        label_pill(c, 'colors FADE', 540, 1560, size=46, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.1, 'whoosh'), (t0 + 0.8, 'pop'), (t0 + 1.8, 'pop'), (t1 + 0.4, 'pop'), (t1 + 1.2, 'pop')]

# ---------- 4: Three cone types ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    soft_bg(c, 0.85)
    spectrum_bar(c, 120, 1500, 960, 40, k=1.0)
    for i, (cc, x, nm) in enumerate(((BLU, 260, 'BLUE'), (GRN, 540, 'GREEN'), (RED, 820, 'RED'))):
        ak = ease_back(prog(t, t0 + 0.3 + i * 0.5, 0.4))
        if ak <= 0: continue
        cone_cell(c, x, 1120, 1.5 * ak, colr=cc, glow=0.4 + 0.3 * math.sin(t * 3 + i))
        label_pill(c, nm, x, 780, size=40, k=ak, fill=NAVY, hi=cc)
        # sensitivity hump over the spectrum
        cx = {0: 300, 1: 560, 2: 640}[i]
        hp = skia.Path(); hp.moveTo(cx - 220, 1490)
        hp.cubicTo(cx - 90, 1490, cx - 70, 1380, cx, 1380); hp.cubicTo(cx + 70, 1380, cx + 90, 1490, cx + 220, 1490)
        c.drawPath(hp, P(color=col(cc, int(200 * ak)), stroke=7))
    if t > t1:
        label_pill(c, 'each sees a RANGE', 540, 1620, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'pop'), (t0 + 0.8, 'pop'), (t0 + 1.3, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 5: Brain compares: yellow = red + green (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    soft_bg(c, 0.85)
    hk = prog(t, t0 + 0.3, 0.9)
    if 0 < hk < 1:
        for x in (260, 540, 820):
            photon(c, x, lerp(640, 1020, hk), 30, YEL, t, face_on=False)
    fl = ease_out(prog(t, t0 + 1.2, 0.8))
    for i, (cc, x, f) in enumerate(((BLU, 260, 0.05), (GRN, 540, 0.75), (RED, 820, 0.8))):
        cone_cell(c, x, 1120, 1.3, colr=cc, fill=f * fl, glow=f * fl)
    yk = ease_back(prog(t, t1 + 0.1, 0.5))
    if yk > 0:
        c.drawCircle(540, 1450, 70 * yk, rad(540, 1450, 80 * yk, [col('#fff6c9'), col(YEL), col('#e0a000')], [0, 0.6, 1]))
        label_pill(c, 'brain: YELLOW!', 540, 1580, size=48, k=yk, fill=NAVY, hi=GOLD)
    label_pill(c, 'YELLOW light', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'pop'), (t0 + 0.3, 'whoosh'), (t0 + 1.2, 'sparkle'), (t1 + 0.1, 'ding')]

# ---------- 6: Screens fake it ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    soft_bg(c, 0.9)
    zk = ease_in_out(prog(t, t0 + 0.6, 1.2))
    # phone outline (zooms)
    if zk < 1:
        a = int(255 * (1 - zk))
        c.save(); c.translate(540, 1130); c.scale(1 + 2 * zk, 1 + 2 * zk)
        c.drawRoundRect(skia.Rect(-190, -360, 190, 360), 46, 46, P(color=col('#0b1020', a)))
        c.drawRoundRect(skia.Rect(-170, -330, 170, 330), 30, 30, P(color=col(YEL, a)))
        c.drawRoundRect(skia.Rect(-190, -360, 190, 360), 46, 46, P(color=col('#5b6a86', a), stroke=6))
        c.restore()
    if zk > 0:
        cell = 140
        pixel_grid(c, 540 - 2.5 * cell, 1160 - 2.5 * cell, 5, 5, cell, on=lambda i, j: (1, 0.9, 0), alpha=int(255 * zk))
    label_pill(c, 'no YELLOW light here', 540, 1600, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'only RED + GREEN', 540, 700, size=46, k=ease_back(prog(t, t0 + 1.6, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'whoosh'), (t0 + 1.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part: mantis shrimp ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#3fa9ff', '#1a5fc9')
    rising_bubbles(c, t, seed=8, n=10, alpha=110)
    c.drawRect(skia.Rect(0, 1440, W, H), lin(c, (0, 1440, 0, H), [col('#e8c99a'), col('#c9a070')]))
    mantis_shrimp(c, 430, 1200, 1.2 + 0.1 * ease_out(prog(t, t0, 1.0)), t)
    label_pill(c, 'MANTIS SHRIMP', 540, 700, size=48, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=HOT)
    if t > t0 + 1.5:
        k2 = ease_back(prog(t, t0 + 1.6, 0.4))
        label_pill(c, '12 color SENSORS', 540, 820, size=44, k=k2, fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'WORSE at similar colors', 540, 1580, size=40, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 1.6, 'pop'), (t1 + 0.5, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    soft_bg(c, 0.85)
    spectrum_bar(c, 120, 1020, 960, 50, k=1.0)
    for i, (cc, x) in enumerate(((BLU, 300), (GRN, 540), (RED, 780))):
        cone_cell(c, x, 1300, 1.1, colr=cc, glow=0.5 + 0.5 * math.sin(t * 3 + i * 2.1))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, '3 cones + your BRAIN', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: HUMMINGBIRDS hover', 540, 820, size=40, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do our eyes see color?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do your eyes see color?', 'How do EYES see color?'),
            ('Just three kinds of sensors, plus your brain.', 'Just THREE sensors')], tail=0.8),
        dict(name='retina', draw=s2, sfx_fn=s2_sfx, lines=[
            ('The lens focuses light onto the back of your eye,', 'The LENS focuses light'),
            ('a thin layer called the retina, packed with light sensors.', 'Onto the RETINA')], tail=0.9),
        dict(name='rods', draw=s3, sfx_fn=s3_sfx, lines=[
            ('120 million rods work in dim light. Only 6 million cones see color.', 'RODS and CONES'),
            ('Cones need bright light, so colors fade at night.', 'Colors FADE at night')], tail=0.9),
        dict(name='cones', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Three kinds of cones are tuned to blue, green, and red.', 'BLUE, GREEN, RED cones'),
            ('Each one reacts to a whole range of colors.', 'Each sees a RANGE')], tail=0.9),
        dict(name='yellow', draw=s5, sfx_fn=s5_sfx, trans='punch', lines=[
            ('Yellow light triggers your red and green cones about equally.', 'RED + GREEN fire'),
            ('Your brain compares the signals and says: yellow.', 'Your BRAIN says yellow')], tail=1.2),
        dict(name='screen', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Screens use this trick. Zoom in on yellow: only red and green.', 'Only RED and GREEN'),
            ('No yellow light at all, but your brain sees yellow.', 'NO yellow light at all')], tail=1.0),
        dict(name='shrimp', draw=s7, sfx_fn=s7_sfx, ambience='water', lines=[
            ("Here's the wild part: mantis shrimp have twelve kinds of color sensors.", 'TWELVE color sensors'),
            ("Yet they're worse than us at telling similar colors apart.", 'WORSE at similar colors')], tail=1.3),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So every color is your brain comparing three signals.', 'Three signals, one BRAIN'),
            ('Next: how hummingbirds hover.', 'Next: HUMMINGBIRDS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
