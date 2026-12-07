"""Episode 92 (EN, general audience): Why does hot air rise?
Facts checked (NASA image article "Candle Flame - 1g vs Microgravity"; MIT School of Engineering "How does a match
burn in a spacecraft?"; University of Illinois Physics Van "Candles in Microgravity"; Scientific American "How does
a flame behave in zero gravity?"):
- Heating air makes its molecules move faster; at the same pressure warm air spreads out, so a given volume holds
  fewer molecules and is less dense (lighter) than the same volume of cooler air.
- Buoyancy: gravity pulls the denser cool air down; it flows underneath and pushes the less dense warm air upward -
  the same reason a beach ball held under water shoots up. Without gravity there is no buoyancy.
- Hot air balloons heat the air in the envelope to roughly 100 C (typically well under 120 C) so the envelope plus
  basket weighs less than the cool air it displaces.
- In microgravity (e.g. on the International Space Station) hot combustion gases don't rise, so a candle flame becomes
  a dim, roughly spherical, bluish flame.

Treatment:
1. Candidates: (a) myth -> truth: "heat rises" flipped to "warm air is pushed up"; (b) a weigh-in: two equal jars of
   air on a scale; (c) Earth vs space comparison of one candle. Chosen: (a) as the spine, (b) as the middle proof
   and (c) as the bonus - the push is the real surprise, the scale makes "lighter" visible.
2. Arc: a balloon rises (setup) -> molecules spread when heated -> warm jar is lighter -> beach-ball analogy ->
   cool air slides under and lifts the warm blob (turn / aha) -> balloon burner -> space candle -> outro: balloon
   drifting on (bookend).
3. Benchmark: physics demo videos (Veritasium / Steve Mould convection demos) - learn the one clear side-by-side and
   the slow reveal of an invisible flow; don't take their presenters or footage.
4. Signature shot: blue cool-air particles pour down from both sides, slide under an orange warm-air bubble and
   squeeze it up the frame like a cork (scene 5, signature=True).
5. Camera plan: s1 tilt (follow the balloon up), s2 push (into the molecules), s3 pan (across the scale),
   s4 push (beach ball), s5 punch on the lift, s6 still (balloon - breath), s7 pull (two candles reveal), s8 pull.
6. Not yesterday's film: ep_091 opened on a phone and a finger; this opens on a sky and hills.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
WARM = '#ff9f43'
COOL = '#5fb8ff'

def outdoors(c, t):
    sky(c, '#7cc6ff', '#e8f6ff')
    clouds(c, t, n=3, y0=820, y1=1200, a=200)
    hills(c, y=1700, t=t)

def particles(c, cx, cy, R, t, n, speed, colr, seed=1, alpha=255, r=12):
    """Molecules bouncing inside a circle of radius R."""
    rnd = random.Random(seed)
    for i in range(n):
        a0 = rnd.uniform(0, 6.283); f = rnd.uniform(0.7, 1.3)
        rr = R * math.sqrt(rnd.uniform(0.05, 0.85))
        ang = a0 + t * speed * f * 0.35
        px = cx + math.cos(ang) * rr + math.sin(t * speed * f + i) * 10 * speed
        py = cy + math.sin(ang) * rr + math.cos(t * speed * 1.1 * f + i) * 10 * speed
        c.drawCircle(px, py, r, rad(px - r * 0.3, py - r * 0.3, r * 1.5, [col('#ffffff', alpha), col(colr, alpha)]))
        if speed > 1.5:
            c.drawLine(px, py, px - math.cos(ang + 1.57) * 18, py - math.sin(ang + 1.57) * 18, P(color=col(colr, int(alpha * 0.4)), stroke=r))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    outdoors(c, t)
    y = lerp(1430, 1080, ease_in_out(prog(t, 0.0, D)))
    hot_air_balloon(c, 560, y, 0.95, t, burner=0.8 + 0.2 * math.sin(t * 5), heat=0.8)
    if t > t1:
        label_pill(c, 'it gets PUSHED', 540, 690, size=52, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (t1 + 0.5, 'pop')]

# ---------- 2: Heat spreads the molecules ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eaf4ff', '#ffffff')
    h = ease_in_out(prog(t, t1 + 0.1, 1.4))
    R = lerp(280, 350, h)
    cx, cy = 540, 1110
    c.drawCircle(cx, cy, R + 20, rad(cx, cy, R + 20, [col(mix_hx('#dceeff', '#ffe2c2', h), 255), col(mix_hx('#dceeff', '#ffe2c2', h), 120)]))
    c.drawCircle(cx, cy, R + 20, P(color=col(NAVY, 160), stroke=5))
    particles(c, cx, cy, R, t, 26, lerp(0.8, 2.6, h), mix_hx(COOL, WARM, h), r=19)
    # heat source below
    fk = ease_out(prog(t, t1, 0.4))
    if fk > 0:
        for i in range(3):
            fx = 400 + i * 140; fl = 1 + 0.1 * math.sin(t * 15 + i)
            fp = skia.Path(); hh = (50 + 90 * fl) * fk
            fp.moveTo(fx, 1610 - hh); fp.cubicTo(fx + 40, 1610 - hh * 0.4, fx + 34, 1610, fx, 1615); fp.cubicTo(fx - 34, 1610, fx - 40, 1610 - hh * 0.4, fx, 1610 - hh); fp.close()
            c.drawPath(fp, lin(c, (0, 1610 - hh, 0, 1615), [col('#fff3b0'), col('#ffb000'), col('#ff5c00')]))
    label_pill(c, 'always MOVING', 540, 690, size=52, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'HEAT = faster + wider', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=WARM)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1, 'whoosh'), (t1 + 0.3, 'pop')]

# ---------- 3: Weigh two jars ----------
def jar(c, px, py, t, n, speed, colr, seed):
    w, h = 220, 260
    x0, y0 = px - w / 2, py - h
    c.drawRoundRect(skia.Rect(x0, y0, x0 + w, py), 30, 30, P(color=col('#ffffff', 180)))
    c.save(); c.clipRect(skia.Rect(x0 + 10, y0 + 10, x0 + w - 10, py - 10))
    rnd = random.Random(seed)
    for i in range(n):
        bx, by = rnd.uniform(x0 + 30, x0 + w - 30), rnd.uniform(y0 + 30, py - 30)
        ph = rnd.uniform(0, 6.3)
        xx = bx + math.sin(t * 3 * speed + ph) * 12 * speed; yy = by + math.cos(t * 2.6 * speed + ph) * 12 * speed
        c.drawCircle(xx, yy, 13, rad(xx - 4, yy - 4, 20, [col('#ffffff'), col(colr)]))
    c.restore()
    c.drawRoundRect(skia.Rect(x0, y0, x0 + w, py), 30, 30, P(color=col(NAVY), stroke=6))
    c.drawRoundRect(skia.Rect(x0 - 10, y0 - 26, x0 + w + 10, y0 + 4), 10, 10, P(color=col('#5a6478')))

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eaf4ff', '#ffffff')
    tilt = -14 * ease_back(prog(t, t1 + 0.2, 0.8))
    balance_scale(c, 540, 980, 1.0, tilt=tilt,
                  left=lambda cc, px, py: jar(cc, px, py, t, 26, 0.6, COOL, 3),
                  right=lambda cc, px, py: jar(cc, px, py, t, 12, 2.0, WARM, 5))
    label_pill(c, 'FEWER molecules', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=WARM)
    if t > t1:
        label_pill(c, 'warm air is LIGHTER', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=WARM)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'click'), (t1 + 0.4, 'pop')]

# ---------- 4: Beach ball analogy ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#bfe6ff', '#ffffff')
    water_body(c, 1000, t, y1=H)
    u = ease_in_out(prog(t, t1 + 0.1, 0.9))
    bob = math.sin(t * 2.5) * 8 * prog(t, t1 + 1.0, 0.4)
    by = lerp(1430, 960, u) + bob
    if u < 1:
        # held down hand -> released
        hk = 1 - ease_out(prog(t, t1 + 0.0, 0.3))
        if hk > 0:
            arrow(c, 540, 1090, 540, 1280, colr=NAVY, w=18, alpha=255 * hk)
    rising_bubbles(c, t, n=10, x0=420, x1=660, y0=1020, y1=1650, alpha=150)
    beach_ball(c, 540, by, 120, rot=t * 40 * u)
    if t > t1 + 0.2:
        for dx in (-220, 220):
            arrow(c, 540 + dx, 1600, 540 + dx * 0.55, lerp(1600, 1450, ease_out(prog(t, t1 + 0.2, 0.5))), colr='#ffffff', w=16, alpha=220)
    if t > t1 + 0.9:
        k = ease_out(prog(t, t1 + 0.9, 0.5))
        for i in range(6):
            a = -math.pi * (0.15 + 0.7 * i / 5)
            c.drawCircle(540 + math.cos(a) * 170 * k, 1000 + math.sin(a) * 120 * k, 16 * (1 - k * 0.5), P(color=col('#ffffff', int(230 * (1 - k)))))
    label_pill(c, 'like a BEACH BALL', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'heavier water PUSHES', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.9, 'boing'), (t1 + 0.2, 'pop')]

# ---------- 5: AHA - cool air slides under and lifts (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#dfeeff', '#f6fbff')
    c.drawRect(skia.Rect(0, 1560, W, H), lin(c, (0, 1560, 0, H), [col('#c9d6ea'), col('#aebcd6')]))
    lift = ease_in_out(prog(t, t1 + 0.4, 1.6))
    bx, by = 540, lerp(1350, 900, lift)
    # warm bubble
    c.drawCircle(bx, by, 190, rad(bx, by, 200, [col(WARM, 150), col(WARM, 40)]))
    c.drawCircle(bx, by, 190, P(color=col(WARM, 220), stroke=5))
    particles(c, bx, by, 150, t, 9, 2.4, WARM, seed=4, r=17)
    # cool particles pour down from the sides and slide underneath
    pour = prog(t, t0 + 0.3, 3.0)
    rnd = random.Random(8)
    for i in range(26):
        side = -1 if i % 2 else 1
        d = rnd.uniform(0, 1); ph = (pour * 1.4 + d) % 1.0 if pour > 0 else -1
        if ph < 0: continue
        k = clamp(pour * 3 - d)
        if k <= 0: continue
        if ph < 0.55:
            x = 540 + side * lerp(470, 420, ph / 0.55); y = lerp(820, 1480, ph / 0.55)
        else:
            u = (ph - 0.55) / 0.45
            x = 540 + side * lerp(420, 60, u); y = 1480 + rnd.uniform(-30, 40)
        c.drawCircle(x, y, 17, rad(x - 5, y - 5, 26, [col('#ffffff', int(255 * k)), col(COOL, int(255 * k))]))
    ak = ease_out(prog(t, t0 + 0.8, 0.5))
    if ak > 0:
        for side in (-1, 1):
            arrow(c, 540 + side * 470, 900, 540 + side * 470, 1300, colr=SKYB, w=16, alpha=255 * ak)
    if lift > 0.05:
        arrow(c, bx, by - 210, bx, by - 210 - 120 * lift, colr=HOT, w=20, alpha=255 * min(1, lift * 3))
    label_pill(c, 'GRAVITY pulls cool air', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'warm air LIFTED', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.8, 'whoosh'), (t1 + 0.45, 'ding')]

# ---------- 6: The balloon ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    outdoors(c, t)
    b = ease_in_out(prog(t, t1 + 0.2, 0.5))
    hot_air_balloon(c, 520, 1180 - 30 * ease_in_out(prog(t, t1 + 0.4, D)), 1.25, t, burner=b, heat=0.4 + 0.6 * b)
    thermometer(c, 900, 1500, 0.8, level=lerp(0.3, 0.85, b))
    label_pill(c, 'a bag of WARM air', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=WARM)
    if t > t1:
        label_pill(c, 'about 100 °C inside', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.4, 'pop')]

# ---------- 7: Wild part - candles in space ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#a9d8ff', '#d8eeff')
    c.drawRect(skia.Rect(540, 600, W, H), lin(c, (0, 600, 0, H), [col('#141a3a'), col('#232c5a')]))
    c.save(); c.clipRect(skia.Rect(540, 600, W, H)); stars(c, t, n=40, y0=780, y1=1700); c.restore()
    c.drawLine(540, 600, 540, H, P(color=col(NAVY), stroke=6))
    candle(c, 300, 1180, 1.0, t, micro=0.0)
    mk = ease_in_out(prog(t, t1 + 0.1, 1.0))
    candle(c, 790, 1180, 1.0, t, micro=mk)
    label_pill(c, 'Earth', 300, 1680, size=42, fill=NAVY)
    label_pill(c, 'space', 790, 1680, size=42, fill=NAVY)
    label_pill(c, 'NO rising in space', 540, 690, size=50, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'a round BLUE flame', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.1, 'sparkle'), (t1 + 0.4, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    outdoors(c, t)
    hot_air_balloon(c, lerp(480, 600, prog(t, 0, D)), lerp(1200, 1080, prog(t, 0, D)), 0.9, t, burner=0.6, heat=0.7)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'SPREAD out, PUSHED up', 540, 690, size=44, k=k0, fill=NAVY, hi=WARM)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: BEE vision', 540, 810, size=40, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why does hot air rise?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='tilt', amount=0.08), lines=[
            ('Why does hot air always rise?', 'Why does HOT AIR rise?'),
            ("Surprise: it doesn't climb on its own. It gets pushed.", 'It gets PUSHED up')], tail=0.8),
        dict(name='molecules', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='push', amount=0.06), lines=[
            ('Air is made of molecules, always zipping around.', 'Air = MOLECULES in motion'),
            ('Heat them, and they speed up and spread out.', 'HEAT spreads them out')], tail=0.8),
        dict(name='scale', draw=s3, sfx_fn=s3_sfx, ambience=None, cam=dict(kind='pan', amount=0.07), lines=[
            ('So a jar of warm air holds fewer molecules.', 'Warm air: FEWER molecules'),
            ("That makes it lighter than the same jar of cool air.", 'LIGHTER than cool air')], tail=0.8),
        dict(name='ball', draw=s4, sfx_fn=s4_sfx, ambience='water', cam=dict(kind='push', amount=0.05, focus=(540, 700)), lines=[
            ('Think of a beach ball held under water.', 'Like a BEACH BALL in water'),
            ('Let go, and the heavier water pushes it up.', 'Heavier water PUSHES it up')], tail=0.9),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, ambience=None, cam=dict(kind='punch', amount=0.1, start=4.4, dur=0.5, focus=(540, 700)), lines=[
            ('Air works the same way: gravity pulls the heavier, cooler air down.', 'GRAVITY pulls cool air down'),
            ('It slides underneath and lifts the warm air up.', 'And LIFTS the warm air')], tail=1.2),
        dict(name='balloon', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='still'), lines=[
            ('A hot air balloon is just a giant bag of warm air.', 'A giant bag of WARM air'),
            ('Burners heat the air inside to around 100 degrees Celsius.', 'About 100 °C INSIDE')], tail=0.8),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='space', cam=dict(kind='pull', amount=0.14, focus=(540, 700)), lines=[
            ("Here's the wild part: in space, hot air doesn't rise at all.", "In SPACE, hot air doesn't rise"),
            ('A candle on the space station burns as a round, blue ball.', 'Candles burn as BLUE balls')], tail=0.9),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1, focus=(540, 700)), lines=[
            ('Heat spreads the air out, and heavier air pushes it up.', 'SPREAD out, PUSHED up'),
            ('Next: how bees see flowers.', 'Next: how BEES see flowers'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
