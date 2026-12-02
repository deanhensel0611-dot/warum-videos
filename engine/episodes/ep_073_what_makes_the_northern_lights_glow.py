"""Episode 73 (EN, general audience): What makes the northern lights glow?
Facts checked (NASA Science "Auroras"; NOAA SWPC "Aurora tutorial"; US National Park Service "The Colors of the
Aurora" and "Aurora"; Britannica "What causes the northern and southern lights?"):
- The Sun constantly sends out the solar wind, a stream of charged particles (mostly electrons and protons).
- Earth's magnetic field (magnetosphere) deflects most of it and guides charged particles down toward the polar regions.
- There they collide with oxygen and nitrogen in the upper atmosphere, giving the atoms/molecules extra energy;
  the atoms release it as light – the same principle as a neon sign (gas excited by electricity glows).
- Aurora light comes mostly from about 100 km up to a few hundred km.
- Colours: green = oxygen (~100–250 km, the most common colour); red = oxygen at higher altitudes (above ~250 km);
  blue/purple = nitrogen, usually at the lower edge.
- Auroras normally occur in both polar regions at the same time (northern and southern lights).
- The International Space Station orbits at roughly 400 km, above most of the aurora; astronauts photograph it from above.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#4dff9b'

def night_land(c, t, ak=1.0, purple=0.3):
    sky(c, '#02061a', '#10204a', mid='#061033')
    stars(c, t, seed=31, n=120, y1=1400)
    aurora(c, t, ybase=1080, height=560, k=ak, purple=purple)
    aurora(c, t + 3, x0=-100, x1=W + 100, ybase=860, height=380, k=ak * 0.6, seed=2.5, purple=0)
    p = skia.Path(); p.moveTo(0, 1500); p.cubicTo(250, 1420, 500, 1470, 700, 1440); p.cubicTo(860, 1415, 980, 1450, W, 1430)
    p.lineTo(W, H); p.lineTo(0, H); p.close()
    c.drawPath(p, lin(c, (0, 1420, 0, H), [col('#2a3a5e'), col('#1a2644')]))
    # green glow reflected on the snow
    c.drawRect(skia.Rect(0, 1420, W, 1560), lin(c, (0, 1420, 0, 1560), [col(GREEN, int(40 * ak)), col(GREEN, 0)]))
    for x, s_ in [(90, 0.9), (190, 0.7), (870, 1.0), (980, 0.75), (760, 0.6)]:
        pine(c, x, 1470 + (40 if x > 700 else 20), s_, snow=0.6)

def particles(c, t, x0, x1, y, spread, n=14, speed=420, seed=1, alpha=255):
    rnd = random.Random(seed)
    for i in range(n):
        off = rnd.uniform(0, 1); yy = y + rnd.uniform(-spread, spread)
        u = ((t * speed / (x1 - x0)) + off) % 1
        x = lerp(x0, x1, u)
        a = int(alpha * min(1, u * 6, (1 - u) * 6))
        c.drawLine(x - 60, yy, x, yy, P(color=col('#ffd23f', int(a * 0.5)), stroke=5))
        c.drawCircle(x, yy, 8, P(color=col('#ffe680', a)))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    night_land(c, t, ak=ease_out(prog(t, 0.0, 0.6)))
    label_pill(c, '100+ km UP', 540, 700, size=44, k=ease_back(prog(t, 1.2, 0.4)), fill=NAVY, hi=GREEN)
    if t > t1:
        label_pill(c, 'powered by the SUN', 540, 1640 - 40, size=42, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'sparkle'), (1.2, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 2: The solar wind ----------
def s2(c, t, D, cues):
    t0 = cues[0]['start']
    space(c, t)
    sun(c, -60, 1100, 330, t, glow=True)
    earth(c, 900, 1100, 70, t, rot=t * 0.03, face_on=False, sun_dir=180)
    k = prog(t, t0 + 0.8, 0.8)
    particles(c, t, 260, 1000, 1100, 260, n=int(26 * k), seed=3)
    label_pill(c, 'the SOLAR WIND', 560, 760, size=46, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'charged PARTICLES', 560, 1460, size=40, k=ease_back(prog(t, t0 + 2.4, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'whoosh'), (t0 + 1.4, 'pop'), (t0 + 2.4, 'pop')]

# ---------- 3: Magnetic shield steers them to the poles ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    ex, ey, r = 600, 1100, 150
    magnetosphere(c, ex, ey, r, t, k=ease_in_out(prog(t, t0 + 0.4, 1.2)))
    earth(c, ex, ey, r, t, rot=t * 0.03, face_on=False, sun_dir=180)
    # particles coming from the left, deflected around the shield
    rnd = random.Random(5)
    for i in range(18):
        off = rnd.uniform(0, 1); y0 = ey + rnd.uniform(-420, 420)
        u = ((t * 0.35) + off) % 1
        x = lerp(-40, 1100, u)
        dy = y0 - ey; sgn = 1 if dy >= 0 else -1
        # bend away near the shield
        push = math.exp(-((x - (ex - 330)) / 160) ** 2) * 0
        yy = y0 + sgn * 260 * clamp((x - 160) / 300) * clamp(1 - abs(dy) / 450)
        a = int(255 * min(1, u * 6, (1 - u) * 6))
        c.drawCircle(x, yy, 8, P(color=col('#ffe680', a)))
    if t > t1:
        # a few funnel into the poles
        for i in range(6):
            u = ((t - t1) * 0.6 + i / 6) % 1
            for sgn in (-1, 1):
                ang = math.radians(lerp(140, 100, u))
                rr = lerp(2.6, 1.02, u) * r
                px = ex + math.cos(ang) * rr * 0.75; py = ey + sgn * -math.sin(ang) * rr * -1
                py = ey - sgn * math.sin(ang) * rr
                c.drawCircle(px, py, 8, P(color=col('#ffe680', int(255 * math.sin(u * math.pi)))))
        for sgn in (-1, 1):
            c.drawOval(skia.Rect(ex - 70, ey - sgn * r * 0.97 - 14, ex + 20, ey - sgn * r * 0.97 + 14), P(color=col(GREEN, int(200 * prog(t, t1 + 0.6, 0.5))), blur=6))
        label_pill(c, 'to the POLES', 600, 1500, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GREEN)
    label_pill(c, 'MAGNETIC shield', 600, 700, size=44, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.4, 'pop'), (t1 + 0.6, 'sparkle')]

# ---------- 4: They hit oxygen and nitrogen ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#02061a', '#0b1a3a')
    stars(c, t, seed=8, n=60)
    hit = t0 + 1.2
    ex = prog(t, hit, 0.4)
    neon_atom(c, 540, 1120, 200, t, excite=ex)
    # incoming particle
    if t < hit + 0.1:
        u = prog(t, t0, 1.2)
        x, y = lerp(-40, 420, u), lerp(700, 1050, u)
        c.drawLine(x - 70 * 0.8, y - 70 * 0.6, x, y, P(color=col('#ffd23f', 140), stroke=6))
        c.drawCircle(x, y, 12, P(color=col('#ffe680')))
    if ex > 0:
        c.drawCircle(540, 1120, 230 * ex, P(color=col('#ffffff', int(120 * (1 - ex))), stroke=8))
    label_pill(c, 'OXYGEN atom', 540, 1440, size=42, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=GREEN)
    if t > t1:
        label_pill(c, '+ ENERGY', 540, 760, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.2, 'boing'), (t1 + 0.3, 'pop')]

# ---------- 5: Energy out as light – like a neon sign (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#02061a', '#0b1a3a')
    stars(c, t, seed=8, n=60)
    em = prog(t, t0 + 1.0, 1.6)
    neon_atom(c, 300, 1000, 150, t, excite=1.0, emit=em)
    if em > 0:
        c.drawCircle(960, 1000, 120 * em, P(color=col(GREEN, int(90 * em)), blur=40))
    if t > t1:
        k = prog(t, t1 + 0.2, 0.5)
        flick = 1.0 if (t - t1) > 0.9 else (0.3 + 0.7 * (math.sin((t - t1) * 40) > 0))
        a = int(255 * k * flick)
        c.save(); c.translate(540, 1450)
        c.drawRoundRect(skia.Rect(-300, -110, 300, 110), 30, 30, P(color=col('#1b2a4a', int(200 * k))))
        c.drawRoundRect(skia.Rect(-300, -110, 300, 110), 30, 30, P(color=col('#3a4a70', int(255 * k)), stroke=6))
        text_block(c, 'GLOW', 0, 0, size=130, fill='#000000', hi='#000000', stroke=GREEN, alpha=int(a * 0.6), scale=1.04)
        text_block(c, 'GLOW', 0, 0, size=130, fill='#eafff2', hi='#eafff2', stroke=GREEN, alpha=a)
        c.restore()
        c.drawCircle(540, 1450, 300, P(color=col(GREEN, int(50 * k * flick)), blur=60))
    label_pill(c, 'energy out as LIGHT', 540, 720, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GREEN)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 1.0, 'sparkle'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'click'), (t1 + 0.9, 'ding')]

# ---------- 6: Colours and heights ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#02061a', '#10204a', mid='#061033')
    stars(c, t, seed=12, n=90, y1=1500)
    red = prog(t, t0 + 1.8, 0.8); pur = prog(t, t1 + 0.3, 0.8)
    aurora(c, t, x0=180, x1=W, ybase=1380, height=640, top=mix_hx('#4dff9b', '#ff4d6d', 1.0) if red > 0 else GREEN,
           k=1.0, purple=pur, alpha=255)
    depth_ruler(c, 50, 720, 1380, [(1380, '100 km'), (1050, '200 km'), (720, '300 km')], colr='#ffffff')
    c.drawRect(skia.Rect(0, 1440, W, H), lin(c, (0, 1440, 0, H), [col('#2a3a5e'), col('#1a2644')]))
    label_pill(c, 'OXYGEN: green', 620, 1200, size=40, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=GREEN)
    if red > 0: label_pill(c, 'HIGH oxygen: red', 620, 800, size=38, k=ease_back(prog(t, t0 + 1.9, 0.4)), fill=NAVY, hi=HOT)
    if pur > 0: label_pill(c, 'NITROGEN: purple', 600, 1560, size=38, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi='#9b4dff')

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 1.9, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 7: Wild part – astronauts look down on it ----------
def s7(c, t, D, cues):
    t0 = cues[0]['start']
    space(c, t)
    cx, cy, R = 540, 3300, 1900
    c.drawCircle(cx, cy, R + 60, rad(cx, cy, R + 60, [col('#2f9bff', 0), col('#2f9bff', 0), col('#7fd0ff', 160), col('#7fd0ff', 0)], [0, 0.94, 0.975, 1]))
    c.drawCircle(cx, cy, R, rad(cx, cy - 400, R, [col('#1a4fb8'), col('#0b2a6a')]))
    # aurora band hugging the limb
    for i in range(140):
        a_ = math.radians(lerp(-125, -55, i / 140))
        fl = 0.55 + 0.45 * math.sin(i * 0.5 + t * 2)
        x0, y0 = cx + math.cos(a_) * (R + 10), cy + math.sin(a_) * (R + 10)
        x1, y1 = cx + math.cos(a_) * (R + 10 + 160 * fl), cy + math.sin(a_) * (R + 10 + 160 * fl)
        p = skia.Paint(AntiAlias=True); p.setStrokeWidth(9); p.setStyle(skia.Paint.kStroke_Style)
        p.setShader(skia.GradientShader.MakeLinear(points=[(x0, y0), (x1, y1)], colors=[col(GREEN, int(220 * fl)), col('#ff4d6d', 0)]))
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3)); p.setBlendMode(skia.BlendMode.kScreen)
        c.drawLine(x0, y0, x1, y1, p)
    sx = lerp(180, 900, prog(t, 0.0, D))
    space_station(c, sx, 860, 0.55, rot=-6)
    if t > t0 + 1.6:
        k = prog(t, t0 + 1.6, 0.6)
        arrow(c, sx, 960, sx, 960 + 260 * k, colr='#ffd23f', w=10)
    label_pill(c, 'about 400 km UP', 540, 700, size=42, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'looking DOWN', 540, 1600 - 30, size=44, k=ease_back(prog(t, t0 + 2.4, 0.4)) * (1 - prog(t, cues[1]['start'], 0.3)), fill=NAVY, hi=GREEN)
    if t > cues[1]['start']:
        label_pill(c, 'SOUTH pole too', 540, 1600 - 30, size=44, k=ease_back(prog(t, cues[1]['start'] + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'pop'), (t0 + 1.6, 'whoosh'), (t0 + 2.4, 'pop'), (cues[1]['start'] + 0.3, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    night_land(c, t, ak=1.0, purple=0.5)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'air GLOWING', 540, 700, size=46, k=k0, fill=NAVY, hi=GREEN)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why CATS purr', 540, 820, size=42, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1590)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='What makes the northern lights glow?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('The northern lights are the sky itself glowing, over a hundred kilometers up.', 'The SKY is glowing'),
            ("And the power comes from the Sun.", 'Powered by the SUN')], tail=0.6),
        dict(name='wind', draw=s2, sfx_fn=s2_sfx, ambience='space', lines=[
            ('The Sun constantly blows out a stream of charged particles, called the solar wind.', 'The SOLAR WIND')], tail=1.0),
        dict(name='shield', draw=s3, sfx_fn=s3_sfx, ambience='space', lines=[
            ("Earth's magnetic field works like a shield.", 'A MAGNETIC shield'),
            ('It steers some of those particles down toward the poles.', 'Steered to the POLES')], tail=0.8),
        dict(name='hit', draw=s4, sfx_fn=s4_sfx, ambience='space', lines=[
            ('There they crash into oxygen and nitrogen in the air,', 'They hit the AIR'),
            ('and pump those atoms full of extra energy.', 'Atoms get ENERGY')], tail=0.6),
        dict(name='glow', draw=s5, sfx_fn=s5_sfx, ambience='space', lines=[
            ('The atoms let that energy go as light.', 'Energy out as LIGHT'),
            ("It's the same trick as a neon sign.", 'Like a NEON sign')], tail=1.0),
        dict(name='colors', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Oxygen glows green, and red very high up.', 'Oxygen: GREEN and RED'),
            ('Nitrogen adds blue and purple at the bottom.', 'Nitrogen: PURPLE')], tail=0.7),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='space', lines=[
            ("Here's the wild part: the Space Station orbits above most of the northern lights, so astronauts look down on them.", 'Astronauts look DOWN on them'),
            ('And at the same moment, the southern lights glow over Antarctica.', 'SOUTHERN lights too')], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So the northern lights are air, glowing where the solar wind hits it.', 'Air GLOWING'),
            ('Next: why cats purr.', 'Next: why CATS purr'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
