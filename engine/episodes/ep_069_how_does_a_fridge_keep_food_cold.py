"""Episode 69 (EN, general audience): How does a fridge keep food cold?
Facts checked (Penn State EGEE 102 "6.4 Refrigerators"; Danfoss "How a refrigerator works – basic training";
iFixit "How a refrigerator works"; HowStuffWorks "How refrigerators work"; WSU Ask Dr. Universe "How does our
refrigerator work?"):
- A fridge does not make cold; it is a heat pump that moves heat from inside to the room.
- Refrigerant evaporates (boils at low pressure, below the inside temperature) in the evaporator coils inside,
  absorbing heat (latent heat of evaporation – the same reason evaporating sweat/shower water cools skin).
- The compressor squeezes the gas, raising pressure and temperature; in the condenser coils on the back/sides the hot
  gas releases heat to the kitchen and condenses back to liquid; an expansion valve / capillary tube drops the pressure
  and the cycle repeats.
- The coils at the back/sides feel warm.
- Leaving the door open warms the kitchen: the fridge dumps the heat it moves plus the heat from the compressor's
  work into the same room (energy conservation; Penn State EGEE 102).
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def kitchen_bg(c):
    sky(c, '#fff4e6', '#ffffff', mid='#fff9f0')
    c.drawRect(skia.Rect(0, 1560, W, H), lin(c, (0, 1560, 0, H), [col('#d9c6a8'), col('#bfa886')]))
    for i in range(7):
        c.drawLine(i * 180, 600, i * 180, 1560, P(color=col('#f1e4cf'), stroke=3))

# ---------- 1: Hook (cold open: heat flowing out of the back) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    kitchen_bg(c)
    k = ease_out(prog(t, 0.0, 0.7))
    fridge_section(c, 470, 1110, lerp(0.85, 0.95, k), t, flow=1.0, heat_in=prog(t, t1 + 0.4, 0.6), heat_out=prog(t, t1 + 0.8, 0.6))
    thermometer(c, 900, 900, 0.9, level=0.2)
    label_pill(c, 'it MOVES heat', 540, 1640 - 60, size=46, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.4, 'sparkle'), (t1 + 0.5, 'pop')]

# ---------- 2: The back is warm ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    kitchen_bg(c)
    zx = lerp(0, 1, ease_in_out(prog(t, 0.0, 1.0)))
    fridge_section(c, lerp(470, 300, zx), 1110, lerp(0.95, 1.05, zx), t, flow=0.0, heat_out=prog(t, t0 + 0.6, 0.6), hi='cond' if t > t0 + 0.6 else None)
    thermometer(c, 930, 1100, 1.0, level=lerp(0.3, 0.75, ease_in_out(prog(t, t0 + 0.8, 1.6))))
    label_pill(c, 'WARM coils', 640, 700, size=42, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'heat from your FOOD', 540, 1590, size=42, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'sparkle'), (t0 + 1.0, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 3: Evaporation cools (shower analogy) ----------
DROPS = [(130, 0.0), (260, 0.5), (390, 0.2), (520, 0.8), (650, 0.35), (780, 0.65)]

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#9fd3ff', '#d8efff')
    skin_section(c, 1180, t, x0=0, x1=W, y1=1600, hairs=(), muscle=False, show_muscle=0.0)
    ev = prog(t, t0 + 1.2, 5.5)
    for i, (x, ph) in enumerate(DROPS):
        r = 48 * (1 - ev * 0.8)
        if r > 2:
            c.drawPath(_drop(x, 1180 - r, r), P(color=col('#7fd0ff', 230)))
            c.drawCircle(x - r * 0.3, 1180 - r * 1.1, r * 0.25, P(color=col('#ffffff', 220)))
        if t > t0 + 0.8:
            u = ((t - t0) * 0.5 + ph) % 1
            vapor(c, x + 20 * math.sin(u * 6), lerp(1110, 760, u), 0.55, t, seed=i, alpha=int(210 * math.sin(u * math.pi)))
            heat_dot(c, x + 30, lerp(1150, 800, u), 17, alpha=int(230 * math.sin(u * math.pi)))
    thermometer(c, 900, 1400, 0.9, level=lerp(0.7, 0.35, ease_in_out(prog(t, t0 + 1.0, 3.0))))
    label_pill(c, 'evaporating = COOLING', 540, 700, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'after a SHOWER', 400, 1520, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def _drop(x, y, r):
    p = skia.Path(); p.moveTo(x, y - r * 1.4)
    p.cubicTo(x + r * 0.6, y - r * 0.6, x + r, y - r * 0.1, x + r, y + r * 0.3)
    p.cubicTo(x + r, y + r * 0.9, x - r, y + r * 0.9, x - r, y + r * 0.3)
    p.cubicTo(x - r, y - r * 0.1, x - r * 0.6, y - r * 0.6, x, y - r * 1.4); p.close()
    return p

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.8, 'sparkle'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 4: Refrigerant boils inside and pulls heat out ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    kitchen_bg(c)
    zk = ease_in_out(prog(t, 0.0, 1.0))
    s_ = lerp(0.95, 1.55, zk)
    cx, cy = lerp(470, 380, zk), lerp(1110, 1450, zk)
    fridge_section(c, cx, cy, s_, t, flow=prog(t, t0 + 0.6, 0.5), heat_in=prog(t, t1 + 0.2, 0.6), hi='evap')
    # bubbles in the inner coil (boiling)
    if t > t0 + 0.6:
        for i in range(8):
            u = (t * 0.9 + i / 8) % 1
            bx = cx + s_ * lerp(125, 195, (i * 0.37) % 1); by = cy + s_ * lerp(-130, -330, u)
            c.drawCircle(bx, by, 7 * s_ * math.sin(u * math.pi), P(color=col('#ffffff', 200), stroke=3))
    label_pill(c, 'REFRIGERANT boils', 540, 700, size=44, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'PULLS heat in', 540, 820, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'sparkle'), (t0 + 1.0, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 5: Compressor: squeezed gas gets hot ----------
def s5(c, t, D, cues):
    t0 = cues[0]['start']
    sky(c, '#0b1430', '#1b2a4a')
    sq = 0.5 - 0.5 * math.cos(max(0.0, t - t0 - 0.6) * 2.4)
    top = lerp(820, 1120, sq * prog(t, t0 + 0.6, 0.3))
    x0, x1, yb = 300, 780, 1480
    c.drawRoundRect(skia.Rect(x0 - 20, 760, x1 + 20, yb + 20), 30, 30, P(color=col('#c9d3e2'), stroke=10))
    hot = clamp((top - 820) / 300)
    c.drawRect(skia.Rect(x0, top, x1, yb), P(color=col(mix_hx('#2f9bff', '#ff3c3c', hot), 70)))
    rnd = random.Random(2)
    for i in range(22):
        bx = rnd.uniform(x0 + 30, x1 - 30)
        fy = rnd.uniform(0, 1)
        sp = 1 + 2.5 * hot
        jx = 12 * math.sin(t * 7 * sp + i); jy = 12 * math.cos(t * 6 * sp + i * 1.3)
        y = lerp(top + 30, yb - 30, fy)
        c.drawCircle(bx + jx, y + jy, 17, P(color=col(mix_hx('#7fc0ff', '#ff3c3c', hot))))
    c.drawRoundRect(skia.Rect(x0 + 6, top - 50, x1 - 6, top), 12, 12, lin(c, (0, top - 50, 0, top), [col('#e8edf4'), col('#9aa6b8')]))
    c.drawRect(skia.Rect(520, 620, 560, top - 50), P(color=col('#9aa6b8')))
    thermometer(c, 920, 1150, 0.9, level=lerp(0.2, 0.9, hot))
    label_pill(c, 'SQUEEZE = HOT', 540, 1580, size=46, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.6, 'whoosh'), (t0 + 1.2, 'pop'), (t0 + 0.6 + 2.6, 'whoosh')]

# ---------- 6: Condenser dumps heat into the kitchen; loop repeats (AHA) ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    kitchen_bg(c)
    fridge_section(c, 440, 1110, 0.95, t, flow=1.0, heat_in=1.0 if t > t1 else 0.0, heat_out=prog(t, t0 + 0.5, 0.5), hi='cond' if t < t1 else None)
    label_pill(c, 'heat into the KITCHEN', 560, 700, size=42, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        k = prog(t, t1 + 0.2, 1.4)
        curved_arrow(c, 860, 1500, 70, -90, lerp(-90, 250, k), colr='#ffd23f', w=12)
        label_pill(c, 'the LOOP repeats', 540, 1600 - 20, size=44, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'sparkle'), (t0 + 0.8, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 1.2, 'ding')]

# ---------- 7: Wild part: door open -> warmer kitchen ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    kitchen_bg(c)
    dr = ease_in_out(prog(t, 0.2, 1.0))
    fridge_section(c, 470, 1110, 0.9, t, flow=1.0, heat_in=dr, heat_out=1.0, door=dr)
    # cold air spilling out of the front
    for i in range(5):
        u = (t * 0.6 + i / 5) % 1
        c.drawCircle(lerp(200, 40, u), 1450 - i * 20, 14, P(color=col('#7fd0ff', int(160 * dr * (1 - u)))))
    lv = lerp(0.45, 0.8, ease_in_out(prog(t, t0 + 1.6, 2.5)))
    thermometer(c, 930, 900, 0.9, level=lv)
    label_pill(c, 'kitchen gets WARMER', 540, 700, size=44, k=ease_back(prog(t, t0 + 2.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, '+ MOTOR heat', 760, 1580, size=42, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.2, 'whoosh'), (t0 + 2.0, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    kitchen_bg(c)
    fridge_section(c, 470, 1110, 0.92, t, flow=1.0, heat_in=1.0, heat_out=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'a HEAT PUMP', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: the TIDES', 540, 820, size=42, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How does a fridge keep food cold?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a fridge make cold?', 'How does a FRIDGE work?'),
            ("Trick question: it doesn't. It moves heat out.", 'It MOVES heat out')], tail=0.7),
        dict(name='back', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Feel the back or sides of a fridge: they are warm.', 'The back is WARM'),
            ("That's heat taken out of your food.", 'Heat from your FOOD')], tail=0.6),
        dict(name='evap', draw=s3, sfx_fn=s3_sfx, lines=[
            ('The trick is evaporation. A liquid turning into gas soaks up heat.', 'Evaporation SOAKS UP heat'),
            ("It's why you feel cold stepping out of the shower.", 'Cold after a SHOWER')], tail=0.6),
        dict(name='inside', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Inside the fridge, a liquid called refrigerant boils in thin pipes, far below freezing.', 'REFRIGERANT boils inside'),
            ('As it turns to gas, it pulls heat out of your food.', 'It PULLS heat out')], tail=0.7),
        dict(name='compress', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Then a compressor squeezes the gas, and squeezed gas gets hot.', 'SQUEEZED gas gets HOT')], tail=1.0),
        dict(name='condense', draw=s6, sfx_fn=s6_sfx, lines=[
            ('In the coils on the back, it gives that heat to your kitchen and turns liquid again.', 'Heat goes into the KITCHEN'),
            ('Then the loop starts over.', 'The LOOP repeats')], tail=1.3),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: leave the door open, and your kitchen gets warmer, not cooler.", 'Door open = WARMER kitchen'),
            ("The motor's heat gets dumped in the room too.", 'Plus the MOTOR heat')], tail=0.9),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So a fridge is a heat pump: it carries heat from inside to outside.', 'A heat PUMP'),
            ('Next: what causes the tides.', 'Next: the TIDES'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
