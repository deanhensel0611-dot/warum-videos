"""Episode 58 (EN, general audience): How does a microwave heat food?
Facts checked (USC Illumin "The engineering behind the microwave oven"; LSBU Water Structure and Science
"Microwave heating of water"; Univ. Kiel AMAT "Cooking with microwaves"; IEEE TechNav "Microwave ovens"):
- A magnetron makes microwaves (electromagnetic waves, like radio/light) at about 2.45 GHz; the metal walls of the
  cavity reflect them so they bounce around inside.
- Water molecules are polar (one end slightly positive, the other slightly negative). The wave's electric field flips
  about 2.45 billion times per second; the molecules keep twisting to follow and jostle their neighbours -> heat
  (dielectric heating).
- Microwaves only penetrate a few centimetres into food; the centre warms by conduction from the outer layer, so food
  is NOT cooked "from the inside out" - stirring / standing time evens it out.
- Ice absorbs microwaves far less than liquid water (molecules locked in the crystal can't rotate freely), so thawed
  spots heat much faster than frozen ones -> hot and icy patches side by side.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
ORANGE = '#ff8a3c'
WAVE = '#ffd23f'

def kitchen_bg(c, warm=0.0):
    sky(c, mix_hx('#2f9bff', '#ff8a5c', warm * 0.4), mix_hx('#cfe8ff', '#ffe2c4', warm * 0.5), mid=mix_hx('#7cc4ff', '#ffb48a', warm * 0.4))
    # counter
    c.drawRect(skia.Rect(0, 1370, W, H), lin(c, (0, 1370, 0, H), [col('#f3f6fa'), col('#c9d3e2')]))
    c.drawRect(skia.Rect(0, 1362, W, 1380), P(color=col('#8a97ad')))
    # wall tiles
    for yy in range(640, 1360, 120):
        c.drawLine(0, yy, W, yy, P(color=col('#ffffff', 40), stroke=3))

def bowl_food(heat=0.0, t=0.0, steam=0.0):
    def f(c, cx, cy, sc):
        soup_bowl(c, cx, cy - 60, 0.9, soup='#ff9a3c', heat=heat, t=t, steam=steam)
    return f

def cavity(c, t, x0=110, y0=700, x1=970, y1=1500):
    """Cut-away of the cooking chamber: metal walls (thick, steel gradient) and the magnetron box on top right."""
    c.drawRoundRect(skia.Rect(x0 - 28, y0 - 28, x1 + 28, y1 + 28), 30, 30, lin(c, (x0, 0, x1, 0), [col('#8a97ad'), col('#e6ecf4'), col('#9aa7bd'), col('#dfe6f0'), col('#7d8aa3')], vertical=False, pos=[0, 0.25, 0.5, 0.75, 1]))
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), 14, 14, lin(c, (0, y0, 0, y1), [col('#24324f'), col('#1b2a4a')]))
    c.drawRoundRect(skia.Rect(x0 - 28, y0 - 28, x1 + 28, y1 + 28), 30, 30, P(color=col('#5b6a86'), stroke=4))
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), 14, 14, P(color=col('#5b6a86'), stroke=4))

def magnetron(c, x, y, glow=0.0):
    c.drawRoundRect(skia.Rect(x - 90, y - 60, x + 90, y + 60), 16, 16, lin(c, (x - 90, 0, x + 90, 0), [col('#c46a2a'), col('#ffb46a'), col('#b85a20')], vertical=False, pos=[0, 0.4, 1]))
    for i in range(5):
        c.drawLine(x - 70 + i * 35, y - 60, x - 70 + i * 35, y + 60, P(color=col('#8a4012', 150), stroke=5))
    c.drawRoundRect(skia.Rect(x - 90, y - 60, x + 90, y + 60), 16, 16, P(color=col('#7a3a12'), stroke=4))
    if glow > 0:
        c.drawCircle(x, y + 70, 70, rad(x, y + 70, 70, [col(WAVE, int(200 * glow)), col(WAVE, 0)]))

def polar_mol(c, x, y, r, rot, t, alpha=255, signs=1.0):
    """Water molecule with partial charges: oxygen side (-), hydrogen side (+). rot in degrees (0 = H's pointing down)."""
    water_molecule(c, x, y, r, t, rot=rot + 180, face_on=False, alpha=alpha)
    if signs > 0:
        a = int(alpha * signs); ang = math.radians(rot + 90)
        # minus on oxygen (opposite the H's), plus between the H's
        mx, my = x - math.cos(ang) * r * 0.25, y - math.sin(ang) * r * 0.25
        px, py = x + math.cos(ang) * r * 1.25, y + math.sin(ang) * r * 1.25
        if r >= 80: text_block(c, '–', mx, my, size=int(r * 0.9), fill='#ffffff', hi='#ffffff', stroke='#1f6fc4', alpha=a)
        c.drawCircle(px, py, r * 0.32, P(color=col(HOT, a)))
        text_block(c, '+', px, py, size=int(r * 0.5), fill='#ffffff', hi='#ffffff', stroke=HOT, alpha=a)

# ---------- 1: Hook (cold open: microwave already running) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    kitchen_bg(c)
    on = 0.85 + 0.15 * math.sin(t * 6)
    microwave_oven(c, 540, 1130, 1.18, on=on, t=t, timer='0:%02d' % max(0, 30 - int(t)), food=bowl_food(heat=prog(t, 0, D), t=t, steam=prog(t, 1.0, 2.0)))
    k1 = ease_back(prog(t, t1 + 0.2, 0.4))
    label_pill(c, 'NOT the air', 540, 700, size=50, k=k1, fill=NAVY, hi=SKYB)
    label_pill(c, 'it shakes WATER', 540, 1560, size=50, k=ease_back(prog(t, t1 + 1.5, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'click'), (t1 + 0.2, 'pop'), (t1 + 1.5, 'pop')]

# ---------- 2: Magnetron makes microwaves, walls bounce them ----------
BOUNCE = [(800, 790), (970, 1010), (560, 1500), (110, 1180), (420, 700), (970, 1290), (700, 1500), (110, 940)]

def poly_at(pts, u):
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(segs); L = tot * clamp(u); out = [pts[0]]
    for i, s_ in enumerate(segs):
        if L <= s_:
            k = L / s_; out.append((lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k))); return out
        out.append(pts[i + 1]); L -= s_
    return out

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    cavity(c, t)
    gk = prog(t, t0 + 0.4, 0.5)
    magnetron(c, 800, 640, glow=gk)
    soup_bowl(c, 540, 1330, 1.1, t=t)
    # bouncing wave
    wk = prog(t, t0 + 0.9, D - t0 - 1.2)
    if wk > 0:
        pts = poly_at(BOUNCE, wk)
        for i in range(len(pts) - 1):
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            if math.hypot(bx - ax, by - ay) < 2: continue
            wave_line(c, ax, ay, bx, by, 16, 60, phase=t * 14, colr=WAVE, w=8, alpha=200 if i < len(pts) - 2 else 255)
        for (bx, by) in pts[1:-1]:
            c.drawCircle(bx, by, 16, P(color=col('#ffffff', 200), blur=6))
    label_pill(c, 'MAGNETRON', 360, 600, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=ORANGE)
    if t > t1:
        label_pill(c, 'METAL walls bounce', 540, 1580, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.9, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 0.8, 'whoosh')]

# ---------- 3: Water molecules are lopsided ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#3aa9ff', '#d8f2ff', mid='#86ccff')
    zk = ease_out(prog(t, t0 + 0.1, 0.8))
    polar_mol(c, 540, 1080 + 10 * math.sin(t * 2), 120 + 60 * zk, -90 - 10 * math.sin(t * 1.3), t, signs=ease_out(prog(t, t1 + 0.1, 0.6)))
    label_pill(c, 'WATER molecule', 540, 720, size=48, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'slightly –', 280, 1500, size=44, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'slightly +', 800, 1500, size=44, k=ease_back(prog(t, t1 + 1.1, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.1, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.1, 'sparkle'), (t1 + 0.5, 'pop'), (t1 + 1.1, 'pop')]

# ---------- 4: Field flips, molecules twist ----------
GRID4 = [(x, y) for y in (960, 1130, 1300) for x in (230, 437, 643, 850)]

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    # field: big arrow flipping up/down
    ph = t * 2.2
    fdir = math.copysign(1, math.sin(ph * math.pi)) if t > t0 + 0.6 else 1
    fk = ease_out(prog(t, t0 + 0.2, 0.5))
    for y in (810, 1450):
        x0, x1 = (140, 900) if fdir > 0 else (900, 140)
        arrow(c, x0, y, lerp(x0, x1, fk), y, colr=WAVE, w=18, alpha=230)
    sw = math.sin(ph * math.pi)
    for i, (x, y) in enumerate(GRID4):
        rot = (0 if sw > 0 else 180) * 1.0
        rot = -90 * math.tanh(sw * 4) + 8 * math.sin(t * 9 + i)
        if t < t0 + 0.6: rot = (i * 47) % 360
        polar_mol(c, x, y, 52, rot, t, signs=1.0)
    label_pill(c, 'FLIPS direction', 540, 680, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, '2.45 BILLION ×/s', 540, 1580, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.3, 'pop'), (t1 + 1.2, 'whoosh')]

# ---------- 5: Twisting + bumping = heat (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    hk = prog(t, t0 + 0.4, 2.4)
    sky(c, mix_hx('#1b2a4a', '#7a2a3a', hk * 0.8), mix_hx('#2b3f6a', '#ff8a5c', hk * 0.8))
    rnd = random.Random(5)
    for i in range(16):
        bx, by = rnd.uniform(140, 940), rnd.uniform(820, 1440)
        sp = 4 + 22 * hk
        x = bx + sp * math.sin(t * (9 + i) + i)
        y = by + sp * math.cos(t * (11 + i * 0.7) + i * 2)
        polar_mol(c, x, y, 40, 90 * math.sin(t * 14 + i), t, signs=0.0)
    if hk > 0.2:
        c.drawCircle(540, 1130, 520, rad(540, 1130, 520, [col('#ff8a3c', int(110 * hk)), col('#ff5c3c', 0)]))
    thermometer(c, 880, 1150, 0.9, level=0.15 + 0.8 * hk)
    label_pill(c, 'JOSTLING', 420, 720, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=ORANGE)
    if t > t1:
        label_pill(c, '= HEAT', 540, 1580, size=58, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'ding')]

# ---------- 6: Myth: not inside-out ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#3aa9ff', '#d8f2ff', mid='#86ccff')
    cx, cy, R = 540, 1130, 330
    # cross-section of a potato-like food block
    c.drawCircle(cx, cy, R + 12, P(color=col('#b07a3a')))
    c.drawCircle(cx, cy, R, P(color=col('#fff1c4')))
    # outer heated ring (few cm)
    rk = ease_out(prog(t, t0 + 0.5, 0.8))
    if rk > 0:
        ring = skia.Path(); ring.addCircle(cx, cy, R); ring.addCircle(cx, cy, R - 95 * rk); ring.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(ring, P(color=col('#ff8a3c', 220)))
    # heat spreading inward
    ik = ease_in_out(prog(t, t1 + 0.2, D - t1 - 0.6))
    if ik > 0:
        c.drawCircle(cx, cy, R - 95, rad(cx, cy, R - 95, [col('#ff8a3c', int(40 + 150 * ik)), col('#ff8a3c', int(60 + 120 * ik)), col('#ff8a3c', 180)], [0, 0.6, 1]))
        for i in range(8):
            ang = i * math.pi / 4 + 0.3
            ph = (t * 0.8 + i * 0.13) % 1
            r0 = R - 110 - ph * 140
            arrow(c, cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * (r0 - 60), cy + math.sin(ang) * (r0 - 60), colr='#e8264f', w=10, alpha=int(230 * (1 - ph)))
    # incoming microwaves from the sides
    if t > t0 + 0.1:
        for (x0, x1) in ((-20, cx - R), (W + 20, cx + R)):
            wave_line(c, x0, cy, lerp(x0, x1, ease_out(prog(t, t0 + 0.1, 0.5))), cy, 14, 50, phase=t * 14, colr=WAVE, w=8)
    label_pill(c, 'only a FEW cm', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.9, 0.4)), fill=NAVY, hi=ORANGE)
    if t > t1:
        label_pill(c, 'then heat SPREADS in', 540, 1580, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.1, 'whoosh'), (t0 + 0.9, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 7: Wild part: ice barely heats ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    # left: ice lattice, molecules locked; right: liquid, twisting
    c.drawRoundRect(skia.Rect(60, 820, 520, 1420), 30, 30, P(color=col('#cfeaff', 60)))
    c.drawRoundRect(skia.Rect(560, 820, 1020, 1420), 30, 30, P(color=col('#ff8a3c', int(30 + 60 * prog(t, t1, 1.5)))))
    for i in range(3):
        for j in range(4):
            x, y = 150 + i * 140, 900 + j * 150
            c.drawLine(x, y, x + 140, y, P(color=col('#cfeaff', 90), stroke=5)) if i < 2 else None
            c.drawLine(x, y, x, y + 150, P(color=col('#cfeaff', 90), stroke=5)) if j < 3 else None
            polar_mol(c, x, y, 34, 180 + 6 * math.sin(t * 3 + i + j), t, signs=0.0)
    rnd = random.Random(2)
    for i in range(10):
        x, y = rnd.uniform(620, 960), rnd.uniform(880, 1360)
        polar_mol(c, x + 10 * math.sin(t * 7 + i), y + 10 * math.cos(t * 8 + i), 34, 90 * math.sin(t * 16 + i * 2), t, signs=0.0)
    label_pill(c, 'ICE: locked', 290, 1500, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'LIQUID: twists', 790, 1500, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'HOT next to ICY', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'pop'), (t0 + 1.4, 'pop'), (t1 + 0.4, 'sparkle')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    kitchen_bg(c, warm=0.3)
    microwave_oven(c, 540, 1130, 1.18, on=0.0, t=t, timer='0:00', food=bowl_food(heat=1.0, t=t, steam=1.0))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'twisting WATER = heat', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how SUBMARINES dive', 540, 820, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1560)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How does a microwave heat food?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a microwave heat food?', 'How does a MICROWAVE heat?'),
            ("It doesn't heat the air. It shakes the water inside your food.", 'It shakes the WATER')], tail=0.8),
        dict(name='waves', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A magnetron makes microwaves, invisible waves like radio.', 'Invisible MICROWAVES'),
            ('The metal walls bounce them around inside.', 'METAL walls bounce them')], tail=0.8),
        dict(name='polar', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Now, a water molecule is lopsided.', 'Water is LOPSIDED'),
            ('One end is slightly negative, the other slightly positive.', 'One end –, one end +')], tail=0.8),
        dict(name='flip', draw=s4, sfx_fn=s4_sfx, trans='punch', lines=[
            ("The waves' electric field flips back and forth,", 'The field FLIPS'),
            ('two and a half billion times a second. Each molecule twists along.', '2.45 BILLION times a second')], tail=0.8),
        dict(name='heat', draw=s5, sfx_fn=s5_sfx, lines=[
            ('All that twisting makes them jostle their neighbors,', 'They JOSTLE'),
            ('and that jostling is heat.', 'Jostling = HEAT')], tail=1.0),
        dict(name='myth', draw=s6, sfx_fn=s6_sfx, lines=[
            ("And no, it doesn't cook from the inside out. The waves reach only a few centimeters in.", 'Only a FEW centimeters'),
            ("The middle warms as heat spreads in. That's why you stir.", "That's why you STIR")], tail=0.8),
        dict(name='ice', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: ice barely heats. Its molecules are locked in place.", "ICE can't twist"),
            ('So thawed spots get hot while the rest stays frozen.', 'HOT spots next to icy ones')], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So microwaves heat food by twisting its water molecules.', 'Twisting WATER = heat'),
            ('Next: how submarines sink and rise.', 'Next: SUBMARINES'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
