"""Episode 70 (EN, general audience): What causes the tides?
Facts checked (NOAA Ocean Service "Tides and Water Levels – Gravity, Inertia and the Two Bulges"; NOAA SciJinks
"What causes tides?"; NASA Science "Tides" (moon); NOAA "Bay of Fundy" tidal range):
- The Moon's gravity pulls on Earth's oceans; water piles up into a bulge on the side facing the Moon.
- There is a second bulge on the far side: the Moon pulls the near side more strongly than Earth's centre, and the
  centre more strongly than the far side, so Earth is effectively stretched (tidal force = difference in pull).
- Earth rotates through both bulges, so most coasts get two high and two low tides about every 24 h 50 min
  (high tides roughly every 12 h 25 min).
- The Sun also raises tides, a bit under half as strong as the Moon's. When Sun, Moon and Earth line up (new and full
  moon) the effects add up: spring tides (the name has nothing to do with the season).
- Coastline shape matters: Canada's Bay of Fundy has the largest tidal range in the world, up to about 16 m.
- Tidal friction slows Earth's spin and pushes the Moon outward: it moves away about 3.8 cm per year (NASA).
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def beach_bg(c, t, level):
    sky(c, '#8fcbff', '#e8f6ff')
    clouds(c, t, seed=3, n=3, y0=640, y1=900, speed=18)
    beach(c, t, level)

# ---------- 1: Hook – time-lapse of the sea walking away ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    k = 0.5 - 0.5 * math.cos(t * 1.15)
    level = lerp(1300, 1520, k)
    beach_bg(c, t, level)
    tide_post(c, 300, 1020, 1760)
    rowboat(c, 150, level, 0.75, t)
    # clock face showing hours flying by
    cx, cy, r = 830, 820, 90
    c.drawCircle(cx, cy, r, P(color=col('#ffffff', 235))); c.drawCircle(cx, cy, r, P(color=col(NAVY), stroke=8))
    for i in range(12):
        a_ = math.radians(i * 30)
        c.drawLine(cx + math.cos(a_) * r * 0.78, cy + math.sin(a_) * r * 0.78, cx + math.cos(a_) * r * 0.9, cy + math.sin(a_) * r * 0.9, P(color=col(NAVY), stroke=5))
    ha = t * 2.6 - math.pi / 2; ma = t * 14 - math.pi / 2
    c.drawLine(cx, cy, cx + math.cos(ha) * r * 0.5, cy + math.sin(ha) * r * 0.5, P(color=col(NAVY), stroke=10))
    c.drawLine(cx, cy, cx + math.cos(ma) * r * 0.75, cy + math.sin(ma) * r * 0.75, P(color=col(HOT), stroke=6))
    if t > t1:
        day_moon(c, 560, 760, 85, phase=0.5, alpha=lerp(0, 240, prog(t, t1, 0.6)))
        label_pill(c, 'the MOON', 560, 900, size=42, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1, 'sparkle'), (t1 + 0.3, 'pop')]

# ---------- 2: Moon's gravity piles water up ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    gray_moon(c, 900, 1050, 70, t)
    b = ease_in_out(prog(t, t1 + 0.2, 1.6)) * 0.55
    tide_earth(c, 430, 1050, 210, t, bulge=b, ang=0, rot=t * 0.02, near_only=1.0)
    if t > t0 + 0.6:
        for i in range(4):
            u = ((t - t0) * 0.7 + i / 4) % 1
            x = lerp(700, 800, u)
            arrow(c, x - 10, 1050, x + 40, 1050, colr='#ffd23f', w=10, alpha=int(230 * math.sin(u * math.pi)))
    label_pill(c, 'GRAVITY pulls', 540, 760, size=44, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'water PILES UP', 690, 1380, size=42, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 0.8, 'pop'), (t1 + 0.6, 'pop')]

# ---------- 3: Two bulges (stretch) ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    gray_moon(c, 940, 1050, 64, t)
    b = lerp(0.55, 1.0, ease_in_out(prog(t, t0 + 0.6, 1.6)))
    tide_earth(c, 450, 1050, 200, t, bulge=b, ang=0, rot=t * 0.02)
    # pull strength arrows: near (long), centre (mid), far (short)
    if t > t1:
        kk = prog(t, t1 + 0.2, 0.6)
        for x, L, lab in [(705, 150, 'MOST'), (450, 95, None), (195, 45, 'LEAST')]:
            arrow(c, x, 1300, x + L * kk, 1300, colr='#ffd23f', w=12)
        label_pill(c, 'pull: MOST', 760, 1400, size=36, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
        label_pill(c, 'pull: LEAST', 230, 1400, size=36, k=ease_back(prog(t, t1 + 1.0, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'TWO bulges', 540, 760, size=46, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1 + 2.0:
        label_pill(c, 'Earth gets STRETCHED', 540, 880, size=40, k=ease_back(prog(t, t1 + 2.0, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.6, 'pop'), (t1 + 1.0, 'pop'), (t1 + 2.0, 'pop')]

# ---------- 4: Earth spins through both bulges (AHA) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    gray_moon(c, 960, 1080, 56, t)
    spin = max(0.0, t - t0 - 0.3) * 75
    mk = -90 + spin
    tide_earth(c, 470, 1080, 220, t, bulge=1.0, ang=0, rot=spin / 360, marker=mk)
    m = math.radians(mk) % (2 * math.pi)
    high = abs(math.cos(m)) > 0.8
    if t > t0 + 0.3:
        label_pill(c, 'HIGH tide' if high else 'LOW tide', 470, 1440, size=46, k=1.0, fill=NAVY, hi=SKYB if high else HOT)
    curved_arrow(c, 470, 1080, 265, -120, lerp(-120, -40, prog(t, t0 + 0.2, 0.6)), colr='#ffd23f', w=10)
    if t > t1:
        label_pill(c, '2 high tides a DAY', 540, 700, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.3, 'ding')]

# ---------- 5: The Sun helps: spring tides ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    al = ease_in_out(prog(t, t1, 1.4))
    mang = lerp(-70, 0, al)
    sun(c, 40, 1100, 130, t, glow=True)
    ex, ey = 470, 1100
    mx, my = ex + math.cos(math.radians(mang)) * 380, ey + math.sin(math.radians(mang)) * 380
    gray_moon(c, mx, my, 56, t)
    b = lerp(0.75, 1.0, al)
    ang = lerp(mang * 0.75, 0, al)
    tide_earth(c, ex, ey, 190, t, bulge=b, ang=ang)
    label_pill(c, 'the SUN pulls too', 540, 760, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'lined up = SPRING tides', 540, 1460, size=40, k=ease_back(prog(t, t1 + 1.3, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'pop'), (t1, 'whoosh'), (t1 + 1.3, 'pop')]

# ---------- 6: Coastline shape – Bay of Fundy ----------
def s6(c, t, D, cues):
    t0 = cues[0]['start']
    sky(c, '#8fcbff', '#e8f6ff')
    clouds(c, t, seed=5, n=3, y0=640, y1=820, speed=16)
    k = ease_in_out(prog(t, t0 + 0.6, 3.2))
    level = lerp(1640, 760 + 140, k)
    # harbour wall on the right
    c.drawRect(skia.Rect(620, 720, W, H), lin(c, (620, 0, W, 0), [col('#b9a58c'), col('#8f7b62')], vertical=False))
    for row in range(14):
        for j in range(4):
            x = 620 + j * 120 + (60 if row % 2 else 0); y = 720 + row * 90
            c.drawRect(skia.Rect(x, y, x + 120, y + 90), P(color=col('#7a6853', 120), stroke=3))
    c.drawRect(skia.Rect(0, 1660, 640, H), lin(c, (0, 1660, 0, H), [col('#9c8a6a'), col('#7a6a50')]))
    water_body(c, level, t, x0=0, x1=620, y1=H, amp=7)
    rowboat(c, 380, min(level, 1650), 0.7, t, rock=1.0 if level < 1640 else 0.0)
    depth_ruler(c, 660, 900, 1660, [(1660, '0 m'), (1280, '8 m'), (900, '16 m')], colr='#ffffff')
    label_pill(c, 'up to 16 METERS', 540, 640 + 60, size=44, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'Bay of Fundy, CANADA', 330, 830, size=36, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.2, 'pop')]

# ---------- 7: Wild part – tides brake Earth, Moon drifts away ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    spin = t * lerp(40, 22, prog(t, t0 + 0.8, 3.0))
    tide_earth(c, 330, 1100, 170, t, bulge=0.9, ang=12, rot=spin / 360)
    drift = ease_in_out(prog(t, t1, 3.0))
    mx = lerp(780, 900, drift)
    gray_moon(c, mx, 1100, 56, t)
    if t > t1:
        arrow(c, 860, 980, 860 + 120 * prog(t, t1 + 0.2, 0.8), 980, colr='#ffd23f', w=10)
        label_pill(c, '3.8 cm a YEAR', 760, 1360, size=42, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'tides BRAKE Earth', 540, 760, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    space(c, t)
    gray_moon(c, 930, 1080, 56, t)
    tide_earth(c, 440, 1080, 200, t, bulge=1.0, ang=0, rot=t * 0.05, marker=-90 + t * 40)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'the MOON stretches the sea', 540, 700, size=40, k=k0, fill=NAVY, hi=SKYB)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: OCTOPUS colors', 540, 820, size=42, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='What causes the tides?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Twice a day, the sea walks away from the beach, and comes back.', 'The sea WALKS AWAY'),
            ("The Moon is doing that.", 'The MOON does that')], tail=0.6),
        dict(name='pull', draw=s2, sfx_fn=s2_sfx, ambience='space', lines=[
            ("The Moon's gravity tugs on all of Earth.", 'The Moon PULLS'),
            ('Water can move, so it piles up on the side facing the Moon.', 'Water PILES UP')], tail=0.5),
        dict(name='bulges', draw=s3, sfx_fn=s3_sfx, ambience='space', lines=[
            ("But there's a second bulge, on the far side.", 'A SECOND bulge'),
            ('The Moon pulls the near side most and the far side least, so Earth gets stretched.', 'Earth gets STRETCHED')], tail=0.6),
        dict(name='spin', draw=s4, sfx_fn=s4_sfx, ambience='space', lines=[
            ('Now spin Earth. Your beach turns through both bulges.', 'Your beach SPINS through'),
            ("That's two high tides a day, about twelve and a half hours apart.", 'TWO high tides a day')], tail=0.8),
        dict(name='sun', draw=s5, sfx_fn=s5_sfx, ambience='space', lines=[
            ('The Sun pulls too, about half as strongly.', 'The SUN pulls too'),
            ('When they line up, at new and full moon, you get extra big spring tides.', 'Lined up: SPRING tides')], tail=0.6),
        dict(name='fundy', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Coastlines funnel it: in Canada's Bay of Fundy, the water rises up to sixteen meters.", 'Up to 16 METERS')], tail=1.0),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='space', lines=[
            ("Here's the wild part: tides act like brakes on Earth's spin.", 'Tides BRAKE Earth'),
            ('And the Moon drifts about 3.8 centimeters farther away every year.', 'The Moon DRIFTS away')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, ambience='space', lines=[
            ('So tides are the sea, stretched by the Moon, with Earth spinning underneath.', 'The Moon STRETCHES the sea'),
            ('Next: how octopuses change color.', 'Next: OCTOPUS colors'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
