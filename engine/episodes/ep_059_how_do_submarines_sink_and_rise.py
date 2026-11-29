"""Episode 59 (EN, general audience): How do submarines sink and rise?
Facts checked (HowStuffWorks "How Submarines Work"; Wikipedia "Ballast tank" and "Vent (submarine)"; MIT 12.000
"Ballast systems"; Univ. Alaska Fairbanks physics pages "Surfacing and submerging"; SlashGear "How do submarines submerge"):
- Archimedes: an object floats when it weighs less than the water it displaces; a submarine changes its weight, not
  its size, to change its buoyancy.
- Main ballast tanks sit between the outer hull and the pressure hull. At the surface they are filled with air.
- To dive, vents on top open: air escapes, seawater floods in through openings at the bottom -> heavier than the
  displaced water -> it sinks.
- To surface, compressed air from high-pressure bottles is blown into the tanks and pushes the water out -> lighter ->
  it rises.
- Smaller trim tanks fine-tune the weight for neutral buoyancy (hovering); dive planes + propeller steer the depth.
- Many bony fish use a gas-filled swim bladder in the same way to stay neutrally buoyant at different depths.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#3f9a4a'

def ocean(c, t, surface=None, depth=0.0):
    """Underwater background; surface line at y=surface (None = deep). depth darkens."""
    top = mix_hx('#3fa9ff', '#0b2a5a', depth); bot = mix_hx('#1a5fc9', '#061633', depth)
    if surface is not None:
        sky(c, '#2f9bff', '#cfe8ff', mid='#7cc4ff')
        water_body(c, surface, t, c1=top, c2=bot, amp=10)
    else:
        c.drawRect(skia.Rect(0, 0, W, H), lin(c, (0, 0, 0, H), [col(top), col(bot)]))
        for i in range(6):
            x = 80 + i * 190 + 30 * math.sin(t * 0.4 + i)
            p = skia.Path(); p.moveTo(x - 30, 0); p.lineTo(x + 30, 0); p.lineTo(x + 120, H); p.lineTo(x + 40, H); p.close()
            c.drawPath(p, P(color=col('#ffffff', int(18 * (1 - depth))), blur=20))
    rising_bubbles(c, t, seed=4, n=10, y0=700, y1=1700, alpha=90)

def scale_bar(c, x, y, tilt, k=1.0, left='WEIGHT', right='WATER PUSHED ASIDE', lcol=HOT, rcol=SKYB):
    """Balance beam; tilt > 0 = left side heavier (goes down)."""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    tri = skia.Path(); tri.moveTo(0, 0); tri.lineTo(-40, 90); tri.lineTo(40, 90); tri.close()
    c.drawPath(tri, P(color=col('#ffffff')))
    c.rotate(-tilt * 14)
    c.drawRoundRect(skia.Rect(-360, -10, 360, 10), 10, 10, P(color=col('#ffffff')))
    for sx, cc in ((-1, lcol), (1, rcol)):
        c.drawLine(sx * 330, 0, sx * 330, 70, P(color=col('#ffffff'), stroke=5))
        c.drawRoundRect(skia.Rect(sx * 330 - 80, 70, sx * 330 + 80, 96), 13, 13, P(color=col(cc)))
    c.restore()

def pan_labels(c, x, y, tilt, k):
    ang = math.radians(-tilt * 14)
    for sx, txt, cc in ((-1, 'WEIGHT', HOT), (1, 'WATER pushed aside', SKYB)):
        py = y + sx * 330 * math.sin(ang) + 150
        label_pill(c, txt, x + sx * 330 * math.cos(ang) + (40 if sx < 0 else -60), py, size=34, k=k, fill=NAVY, hi=cc)

# ---------- 1: Hook (cold open: sub gliding down) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    ocean(c, t, depth=0.25 + 0.2 * prog(t, 0, D))
    u = prog(t, 0, D)
    submarine(c, lerp(440, 520, u), lerp(1010, 1240, ease_in_out(u)), 0.9, t, rot=6, vent=0.6 * (1 - u))
    label_pill(c, 'same SIZE', 540, 700, size=50, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'new WEIGHT', 540, 1580, size=50, k=ease_back(prog(t, t1 + 1.6, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.4, 'pop'), (t1 + 1.6, 'pop')]

# ---------- 2: Float rule (Archimedes) ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ocean(c, t, surface=1000)
    bob = 8 * math.sin(t * 1.6)
    submarine(c, 540, 1020 + bob, 0.85, t, rot=0)
    kk = ease_back(prog(t, t0 + 0.6, 0.5))
    tilt = -0.6 * ease_in_out(prog(t, t1 + 0.2, 0.8))
    scale_bar(c, 540, 1300, tilt, k=kk)
    pan_labels(c, 540, 1300, tilt, kk)
    if t > t1:
        label_pill(c, 'lighter → FLOATS', 540, 720, size=48, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 3: Ballast tanks full of air ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ocean(c, t, surface=880)
    ck = ease_in_out(prog(t, t0 + 0.3, 0.9))
    submarine(c, 560, 960 + 6 * math.sin(t * 1.6), 1.0, t, cut=ck, ballast=0.0)
    for (x, y) in ((190, 1080), (870, 1080)):
        label_pill(c, 'AIR', x, y, size=34, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'BALLAST tanks', 540, 1420, size=46, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'full of AIR', 540, 1540, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 4: Dive: vents open, water floods in ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    fk = ease_in_out(prog(t, t0 + 0.6, 2.6))
    sk = ease_in_out(prog(t, t1, D - t1 - 0.4))
    ocean(c, t, surface=880 - 520 * sk)
    t2 = cues[2]['start'] if len(cues) > 2 else D
    dk = ease_in_out(prog(t, t2, 0.8))
    if dk > 0:
        sy = 960 + 330 * sk; lk = ease_back(prog(t, t2 + 0.3, 0.4))
        if lk > 0.5: arrow(c, 820, sy + 150, 846, sy + 70, colr='#ffffff', w=8, alpha=230)
        label_pill(c, 'DIVE PLANES', 800, sy + 190, size=38, k=lk, fill=NAVY, hi=GOLD)
    submarine(c, 560, 960 + 6 * math.sin(t * 1.6) + 330 * sk, 1.0, t, rot=7 * dk, cut=1.0, ballast=fk, vent=clamp(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t0 + 3.2, 0.6)))
    label_pill(c, 'VENTS open', 540, 690 if sk < 0.3 else 690, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    label_pill(c, 'WATER floods in', 540, 1580, size=46, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'HEAVIER → sinks', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    return [(t0 + 0.4, 'click'), (t0 + 0.6, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.3, 'pop'), (t2 + 0.3, 'pop')]

# ---------- 5: Rise: compressed air blows water out (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bk = ease_in_out(prog(t, t0 + 0.5, 2.4))
    rk = ease_in_out(prog(t, t1, D - t1))
    ocean(c, t, depth=0.45 * (1 - rk))
    submarine(c, 560, 1200 - 300 * rk + 6 * math.sin(t * 1.6), 1.0, t, cut=1.0, ballast=1.0 - bk, blow=clamp(prog(t, t0 + 0.4, 0.3)) * (1 - prog(t, t0 + 2.9, 0.4)))
    label_pill(c, 'COMPRESSED air', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GREEN)
    if t > t1:
        label_pill(c, 'LIGHTER → rises', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'water PUSHED out', 540, 1580, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'ding')]

# ---------- 6: Hover: trim to neutral ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ocean(c, t, depth=0.35)
    settle = 1 - ease_out(prog(t, t0 + 0.2, 2.2))
    yy = 1080 + 60 * settle * math.sin(t * 3)
    submarine(c, 540, yy, 1.0, t, cut=0.0)
    kk = ease_back(prog(t, t0 + 0.8, 0.5))
    scale_bar(c, 540, 1330, 0.5 * settle * math.sin(t * 3), k=kk)
    pan_labels(c, 540, 1330, 0.5 * settle * math.sin(t * 3), kk)
    label_pill(c, 'small TRIM tanks', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'perfectly BALANCED', 540, 700, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.8, 'pop'), (t1 + 0.3, 'sparkle')]

# ---------- 7: Wild part: fish swim bladder ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ocean(c, t, depth=0.2)
    zk = ease_out(prog(t, t0 + 0.1, 0.8))
    bl = 0.3 + 0.6 * ease_in_out(prog(t, t1 + 0.2, 1.6))
    fish_section(c, 520, 1100 - 80 * (bl - 0.3) + 8 * math.sin(t * 2), 1.2 + 0.6 * zk, t, bladder=bl)
    label_pill(c, 'FISH do it too', 540, 700, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1 - 0.2:
        label_pill(c, 'SWIM bladder = gas', 540, 1580, size=46, k=ease_back(prog(t, t1, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.1, 'whoosh'), (t0 + 0.6, 'pop'), (t1, 'pop'), (t1 + 0.3, 'sparkle')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    ocean(c, t, surface=1000)
    submarine(c, 540, 1020 + 8 * math.sin(t * 1.6), 0.85, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'water IN · air IN', 540, 700, size=46, k=k0, fill=NAVY, hi=SKYB)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how EYES see color', 540, 820, size=40, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1560)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do submarines sink and rise?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do submarines sink and rise?', 'How do SUBMARINES dive?'),
            ("They don't grow or shrink. They change their weight.", 'They change their WEIGHT')], tail=1.0),
        dict(name='rule', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A submarine floats just like a ship: it weighs less', 'Floating = WEIGHT vs water'),
            ('than the water it pushes aside.', 'LIGHTER than that water')], tail=1.0),
        dict(name='tanks', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Submarines have ballast tanks between two hulls.', 'BALLAST tanks'),
            ('At the surface, those tanks are full of air, like a life jacket.', 'Full of AIR')], tail=1.0),
        dict(name='dive', draw=s4, sfx_fn=s4_sfx, lines=[
            ('To dive, vents open, air escapes, and seawater floods in.', 'Seawater FLOODS in'),
            ('Now the sub is heavier, so it sinks.', 'HEAVIER → it sinks'),
            ('Small wings called dive planes help steer it down.', 'DIVE PLANES steer')], tail=1.0),
        dict(name='rise', draw=s5, sfx_fn=s5_sfx, trans='punch', lines=[
            ('To come back up, compressed air blasts the water out.', 'COMPRESSED air pushes out'),
            ('Lighter again, it rises.', 'LIGHTER → it rises')], tail=1.2),
        dict(name='hover', draw=s6, sfx_fn=s6_sfx, lines=[
            ('To hover, the crew fine-tunes smaller tanks', 'Fine-tuning TRIM tanks'),
            ('until the sub weighs just as much as the water around it.', 'Perfectly BALANCED')], tail=0.9),
        dict(name='fish', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: many fish do the same trick.", 'FISH do it too'),
            ('By adding or removing gas in a swim bladder, they hover at any depth.', 'A gas-filled SWIM BLADDER')], tail=1.3),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So: let water in to sink, blow air in to rise.', 'Water IN, air IN'),
            ('Next: how our eyes see color.', 'Next: how EYES see color'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
