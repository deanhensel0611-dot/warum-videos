"""Episode 65 (EN, general audience): How do solar panels make electricity?
Facts checked (Union of Concerned Scientists "How solar panels work"; EnergySage "How do solar cells work?";
US DOE Solar Energy Technologies Office "How does solar work?"):
- Solar cells are mostly silicon with two layers: an n-type layer with extra electrons and a p-type layer with
  "holes" (electron deficit); where they meet, an electric field forms.
- Light knocks electrons loose; the field drives them one way; metal contacts collect them and they flow as direct
  current; an inverter turns it into alternating current for the home.
- A standard rooftop panel has 60 cells (EnergySage). Module efficiency close to 20 % (UCS: up to ~23 % for the best).
- DOE: the sunlight that strikes Earth's surface in an hour and a half could cover the world's energy consumption for
  a full year.
- No moving parts, no fuel.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#2f9a5a'

def yard_scene(c, t, on=0.0):
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    sun(c, 140, 720, 70, t)
    hills(c, y=1500, t=t, trees=False, flowers=False)
    # sunlight sparks travelling to the panel
    for i in range(7):
        u = (t * 0.6 + i / 7) % 1
        x = lerp(190, 420 + i * 60, u); y = lerp(770, 1080 + (i % 3) * 40, u)
        c.drawCircle(x, y, 9, P(color=col('#ffd23f', int(230 * (1 - abs(u - 0.5) * 1.6)))))
    # stand
    c.drawLine(420, 1290, 400, 1520, P(color=col('#8a97ad'), stroke=14))
    c.drawLine(660, 1290, 680, 1520, P(color=col('#8a97ad'), stroke=14))
    solar_panel(c, 540, 1180, 0.62, rows=6, cols=10, glow=1.0)
    # cable to the bulb
    c.drawLine(758, 1250, 820, 1250, P(color=col('#1b2a4a'), stroke=8))
    c.drawLine(820, 1250, 820, 1360, P(color=col('#1b2a4a'), stroke=8))
    light_bulb(c, 820, 1460, 0.6, on=on)

def lab_bg(c):
    sky(c, '#0b1430', '#1b2a4a')

# ---------- 1: Hook (cold open: sunlit panel) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    yard_scene(c, t, on=prog(t, t1 + 0.6, 0.5))
    label_pill(c, 'NO moving parts', 640, 700, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'NO fuel', 700, 820, size=46, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.2, 'pop'), (t1 + 0.6, 'click'), (t1 + 0.9, 'pop')]

# ---------- 2: A grid of cells, each a thin silicon wafer ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    z = lerp(0.8, 1.0, ease_out(prog(t, 0.0, 1.0)))
    hc = None
    if t0 + 0.6 < t < t1: hc = (int((t - t0) * 3) % 10, int((t - t0) * 7) % 6)
    solar_panel(c, 380, 1130, 0.95 * z, rows=10, cols=6, hi_cell=hc)
    label_pill(c, 'often 60 CELLS', 380, 1580, size=44, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        k = ease_in_out(prog(t, t1 + 0.1, 1.2))
        x = lerp(380, 820, k); y = lerp(1130, 1050, k)
        hh = lerp(66, 8, ease_in_out(prog(t, t1 + 1.3, 0.8)))
        sz = lerp(66, 110, k)
        c.drawRect(skia.Rect(x - sz, y - hh, x + sz, y + hh), lin(c, (0, y - hh, 0, y + hh), [col('#4a6fc0'), col('#13285e')]))
        c.drawRect(skia.Rect(x - sz, y - hh, x + sz, y + hh), P(color=col('#ffd23f'), stroke=4))
        label_pill(c, 'thin SILICON', 820, 1200, size=42, k=ease_back(prog(t, t1 + 1.6, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'whoosh'), (t0 + 0.8, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 1.6, 'pop')]

# ---------- 3: Two layers: extra electrons on top, holes below ----------
RND = random.Random(4)
E_TOP = [(200 + (i % 6) * 135 + RND.uniform(-25, 25), 900 + (i // 6) * 80 + RND.uniform(-15, 15)) for i in range(12)]
H_BOT = [(200 + (i % 6) * 135 + RND.uniform(-25, 25), 1130 + (i // 6) * 110 + RND.uniform(-20, 20)) for i in range(18)]

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    ym = cell_section(c, 140, 850, 940, 1480, t=t)
    for i, (x, y) in enumerate(E_TOP):
        k = prog(t, t0 + 0.6 + i * 0.08, 0.3)
        if k > 0: electron_dot(c, x + 6 * math.sin(t * 2 + i), y + 4 * math.cos(t * 2.3 + i), r=18 * ease_back(k))
    if t > t1:
        for i, (x, y) in enumerate(H_BOT):
            k = prog(t, t1 + 0.3 + i * 0.08, 0.3)
            if k > 0: hole_dot(c, x, y, r=18 * ease_back(k))
    label_pill(c, 'TOP: extra electrons', 540, 700, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'BOTTOM: holes', 540, 1580, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.7, 'sparkle'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'sparkle')]

# ---------- 4: An electric field forms at the junction ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    jk = prog(t, t0 + 0.3, 0.8)
    ym = cell_section(c, 140, 850, 940, 1480, junction=jk, t=t)
    for (x, y) in E_TOP: electron_dot(c, x + 6 * math.sin(t * 2 + x), y, r=18, alpha=150)
    for (x, y) in H_BOT: hole_dot(c, x, y, r=18, alpha=150)
    if jk > 0:
        for k in range(6):
            x = 200 + k * 130; off = (t * 40 + k * 13) % 40
            arrow(c, x, ym + 70 - off * 0.3, x, ym - 50 - off * 0.3, colr='#ffd23f', w=9, alpha=int(220 * jk))
    if t > t1:
        u = ease_in_out(prog(t, t1 + 0.2, 1.4))
        ex, ey = 540, lerp(1300, 950, u)
        trail(c, [(540, lerp(1300, 950, max(0, u - 0.15 * i / 5))) for i in range(6)], '#7fd0ff', 10)
        electron_dot(c, ex, ey, r=22, glow=1.0)
        label_pill(c, 'ONE way', 820, 1580, size=46, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'electric FIELD', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'sparkle'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.4, 'pop')]

# ---------- 5: Light knocks electrons loose -> current (AHA) ----------
WIRE = [(200, 978), (200, 760), (920, 760), (920, 1490), (860, 1490)]

def along(pts, u):
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    L = sum(seg); d = u * L
    for i, s_ in enumerate(seg):
        if d <= s_:
            f = d / s_; return lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
        d -= s_
    return pts[-1]

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    wp = skia.Path(); wp.moveTo(*WIRE[0])
    for p_ in WIRE[1:]: wp.lineTo(*p_)
    c.drawPath(wp, P(color=col('#c9d3e2'), stroke=10))
    on = prog(t, t1 + 0.3, 0.5)
    ym = cell_section(c, 140, 1000, 860, 1500, junction=0.6, t=t)
    light_bulb(c, 560, 760, 0.5, on=on)
    # photons arriving, electrons kicked loose and pushed up
    for i in range(5):
        st = t0 + 0.3 + i * 0.7
        if t < st: continue
        u = ((t - st) * 0.7) % 1.0
        x = 260 + i * 120
        if u < 0.3:
            k = u / 0.3
            px, py = lerp(x - 140, x, k), lerp(820, 1300, k)
            c.drawCircle(px, py, 16, rad(px, py, 30, [col('#fff6b0'), col('#ffd23f', 0)]))
            c.drawCircle(px, py, 9, P(color=col('#ffd23f')))
        else:
            k = (u - 0.3) / 0.7
            if k < 0.1: c.drawCircle(x, 1300, 40 * (1 - k * 10) + 10, P(color=col('#ffd23f', int(200 * (1 - k * 10))), blur=6))
            electron_dot(c, x, lerp(1300, 1030, ease_in_out(min(1, k * 1.4))), r=18, glow=0.6)
    if t > t1:
        for i in range(10):
            u = (t * 0.25 + i / 10) % 1
            x, y = along(WIRE, u)
            electron_dot(c, x, y, r=14, alpha=int(255 * prog(t, t1, 0.4)))
        label_pill(c, 'CURRENT', 400, 1580, size=50, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'electrons knocked LOOSE', 540, 900, size=40, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'sparkle'), (t0 + 0.8, 'pop'), (t1 + 0.3, 'ding')]

# ---------- 6: Inverter, about a fifth becomes power ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    k = ease_out(prog(t, t0 + 0.2, 0.8))
    c.drawLine(80, 1040, lerp(80, 320, k), 1040, P(color=col('#7fd0ff'), stroke=12))
    text_block(c, 'DC', 200, 960, size=56, fill='#7fd0ff', hi='#7fd0ff', stroke='#0b1430', alpha=int(255 * k))
    inverter_box(c, 520, 1040, 1.0, on=prog(t, t0 + 1.0, 0.4))
    ka = ease_out(prog(t, t0 + 1.2, 0.9))
    wave_line(c, 700, 1040, 920, 1040, 46, 110, phase=t * 6, colr='#ffd23f', w=8, k=ka)
    if ka > 0: text_block(c, 'AC', 810, 940, size=56, fill='#ffd23f', hi='#ffd23f', stroke='#0b1430', alpha=int(255 * ka))
    if t > t1:
        kb = ease_out(prog(t, t1 + 0.2, 0.9))
        for i in range(5):
            x0 = 140 + i * 165
            c.drawRoundRect(skia.Rect(x0, 1330, x0 + 145, 1440), 20, 20, P(color=col('#ffd23f' if i == 0 else '#3a4660', int(255 * kb))))
        label_pill(c, 'about 1 in 5', 540, 1560, size=46, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=GOLD)
        text_block(c, '20 %', 212, 1385, size=44, fill='#1b2a4a', hi='#1b2a4a', stroke='#ffd23f', alpha=int(255 * kb))

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 1.0, 'click'), (t1 + 0.2, 'pop'), (t1 + 0.9, 'pop')]

# ---------- 7: Wild part: 90 minutes of sunlight ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    sun(c, -60, 1150, 240, t)
    for k in range(6):
        u = (t * 0.5 + k / 6) % 1
        y = 950 + k * 70
        c.drawLine(lerp(220, 560, u), y, lerp(300, 640, u), y, P(color=col('#ffd23f', int(200 * math.sin(u * math.pi))), stroke=6))
    earth(c, 760, 1150, 190, t, rot=t * 0.05, face_on=False, sun_dir=180)
    fr = prog(t, t0 + 0.8, 3.0)
    stopwatch(c, 760, 760, 90, fr * 0.25, label='1h 30')
    if t > t0 + 2.2:
        label_pill(c, '= 1 YEAR of world energy', 540, 1530, size=40, k=ease_back(prog(t, t0 + 2.4, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t0 + 0.8, 'click'), (t0 + 2.4, 'pop'), (t1 + 0.2, 'sparkle')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    yard_scene(c, t, on=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'LIGHT becomes current', 600, 700, size=42, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why fingers WRINKLE', 600, 820, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do solar panels make electricity?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do solar panels make electricity?', 'How do SOLAR panels work?'),
            ('No moving parts, no fuel. Just light on silicon.', 'Just LIGHT on silicon')], tail=0.8),
        dict(name='cells', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A panel is a grid of cells, often sixty of them.', 'A grid of CELLS'),
            ('Each one is a thin wafer of silicon.', 'Thin wafers of SILICON')], tail=0.9),
        dict(name='layers', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Each cell has two layers. The top one has extra electrons.', 'TOP: extra ELECTRONS'),
            ("The bottom one has holes, spots where electrons are missing.", 'BOTTOM: HOLES')], tail=0.9),
        dict(name='field', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Where the layers meet, an electric field forms.', 'An electric FIELD'),
            ('It works like a one-way slope for electrons.', 'A one-way SLOPE')], tail=0.9),
        dict(name='current', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Sunlight knocks electrons loose, and the field pushes them up to the top.', 'Light knocks electrons LOOSE'),
            ('Metal contacts collect them, and that flow is electricity.', 'That flow = ELECTRICITY')], tail=1.3),
        dict(name='inverter', draw=s6, sfx_fn=s6_sfx, lines=[
            ('It comes out as direct current, so an inverter converts it for your home.', 'An INVERTER converts it'),
            ('Most panels turn about a fifth of the sunlight into power.', 'About a FIFTH becomes power')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: in about an hour and a half, enough sunlight hits Earth to cover the whole world's energy use for a year.", '90 MINUTES = a YEAR of energy'),
            ('We just have to catch it.', 'We just have to CATCH it')], tail=1.1),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So solar panels turn light into a flow of electrons.', 'LIGHT becomes current'),
            ('Next: why our fingers wrinkle in water.', 'Next: WRINKLY fingers'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
