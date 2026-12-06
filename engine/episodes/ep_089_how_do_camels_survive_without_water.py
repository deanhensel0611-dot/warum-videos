"""Episode 89 (EN, general audience): How do camels survive without water?
Facts checked (Library of Congress "Everyday Mysteries: How much water does a camel's hump hold?"; Britannica "Do
camels store water in their humps?"; EarthSky "Do camels store water in their humps?"; University of Waikato Science
Learning Hub blog; McGraw-Hill "The one-humped dromedary" reading):
- A dromedary's hump stores fat (up to roughly 35 kg / 80 lb), not water - an energy reserve.
- A thirsty camel can drink about 100 litres (roughly 30 gallons) in around 10-15 minutes.
- Camel red blood cells are oval; they keep flowing when the blood thickens in dehydration and can swell a lot
  when the camel rehydrates without bursting.
- Camels let their body temperature rise by about 6 C during the day (roughly 34 -> 41 C) instead of sweating, and
  lose that heat in the cool night - this saves a lot of water.
- Their noses cool the air they breathe out and win back much of its moisture; kidneys and gut save water too
  (very concentrated urine, dry dung).
- A camel can lose around a quarter of its body weight in water and recover; for humans a much smaller loss is
  already a medical emergency.

Treatment:
1. Candidates: (a) myth -> truth: "the hump is a water tank" flipped; (b) a 24-hour clock in the desert, day vs night;
   (c) a "water budget" with inflows and leaks being plugged. Chosen: (a) as the hook and (c) as the spine - the
   body as a budget makes the aha (saving, not storing) land; (b) appears inside the aha scene as a day/night swing.
2. Arc: camel crossing dunes, hump labelled with a question (setup) -> hump = fat -> refill fast -> oval blood
   cells -> it lets itself heat up instead of sweating (turn / aha) -> nose recaptures water -> a quarter of its
   water -> outro: same camel, now walking on (bookend).
3. Benchmark: National Geographic desert-animal infographics - learn the cut-away "what's inside" reveal and warm
   palette logic; don't take their photo look or layouts.
4. Signature shot: the thermometer inside the camel climbs with the sun and falls with the moon while a "sweat"
   drop that never appears is crossed out - one image for "it just gets hot instead" (scene 5, signature=True).
5. Camera plan: s1 pan (travel with the camel), s2 push (into the hump), s3 tilt (down to the water), s4 punch-in
   feel via push on the cells, s5 punch on the aha, s6 still (the calm breath), s7 pull (the scale reveal), s8 pull.
6. Not yesterday's film: ep_088 opened on a heap of sand indoors; this opens on a moving animal outdoors.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
SAND = '#c98d4f'

def desert(c, t, y=1250):
    dunes(c, t, y)
    c.drawCircle(850, 860, 70, P(color=col(GOLD)))
    c.drawCircle(850, 860, 130, rad(850, 860, 130, [col('#fff3b0', 150), col('#fff3b0', 0)]))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    desert(c, t)
    cx = lerp(300, 440, prog(t, 0, D))
    camel(c, cx, 1560, 0.95, t, walk=1.0)
    if t > t1:
        hx, hy = cx - 0.95 * 20, 1560 - 0.95 * 600
        k = ease_back(prog(t, t1 + 0.4, 0.4))
        if k > 0:
            c.save(); c.translate(hx, hy - 30); c.scale(k, k)
            c.drawCircle(0, 0, 70, P(color=col('#ffffff', 235))); c.drawCircle(0, 0, 70, P(color=col(NAVY), stroke=5))
            d = skia.Path(); d.moveTo(0, -42); d.cubicTo(30, -6, 34, 30, 0, 38); d.cubicTo(-34, 30, -30, -6, 0, -42); d.close()
            c.drawPath(d, P(color=col(SKYB)))
            xk = ease_out(prog(t, t1 + 0.9, 0.3))
            if xk > 0:
                c.drawLine(-50, -50, lerp(-50, 50, xk), lerp(-50, 50, xk), P(color=col(HOT), stroke=12))
                c.drawLine(50, -50, lerp(50, -50, xk), lerp(-50, 50, xk), P(color=col(HOT), stroke=12))
            c.restore()
        label_pill(c, 'NOT a water tank', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (t1 + 0.4, 'pop'), (t1 + 0.9, 'click'), (t1 + 1.0, 'pop')]

# ---------- 2: The hump is fat ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    desert(c, t)
    s = 1.1; cx, gy = 390, 1700
    camel(c, cx, gy, s, t)
    # cut-away of the hump: fat lobules
    cut = ease_in_out(prog(t, t0 + 0.4, 0.9))
    if cut > 0:
        hx, hy = cx - 20 * s, gy - 560 * s
        rr = 120 * s
        c.save(); clip = skia.Path(); clip.addOval(skia.Rect(hx - rr * 1.15, hy - rr * 0.75, hx + rr * 1.15, hy + rr * 0.75)); c.clipPath(clip, doAntiAlias=True)
        c.drawRect(skia.Rect(hx - rr * 1.2, hy - rr, hx + rr * 1.2, hy + rr), P(color=col('#fff4d6', int(255 * cut))))
        rnd = random.Random(5)
        for i in range(26):
            px, py = hx + rnd.uniform(-1.1, 1.1) * rr, hy + rnd.uniform(-0.7, 0.7) * rr
            c.drawCircle(px, py, rnd.uniform(16, 26), P(color=col('#ffe08a', int(255 * cut))))
            c.drawCircle(px, py, rnd.uniform(16, 26), P(color=col('#e8b84a', int(200 * cut)), stroke=3))
        c.restore()
        c.drawOval(skia.Rect(hx - rr * 1.15, hy - rr * 0.75, hx + rr * 1.15, hy + rr * 0.75), P(color=col(NAVY, int(255 * cut)), stroke=5))
    label_pill(c, 'FAT inside', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.9, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'a LUNCH box', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 0.9, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 3: Refill fast ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dunes(c, t, 1300)
    # pond
    c.drawOval(skia.Rect(560, 1425, 1000, 1555), lin(c, (0, 1480, 0, 1640), [col('#6cc8ff'), col('#2f80d9')]))
    c.drawOval(skia.Rect(560, 1425, 1000, 1555), P(color=col('#1f5fa8'), stroke=4))
    hd = ease_in_out(prog(t, t0 + 0.3, 0.8))
    camel(c, 330, 1620, 0.9, t, head_dn=0.88 * hd, hump=lerp(0.9, 1.0, prog(t, t0, D)))
    # big counter
    lit = int(100 * ease_out(prog(t, t0 + 0.8, max(0.5, t1 + 1.2 - t0 - 0.8))))
    if t > t0 + 0.6:
        c.drawRoundRect(skia.Rect(600, 900, 960, 1080), 30, 30, P(color=col('#ffffff', 235)))
        c.drawRoundRect(skia.Rect(600, 900, 960, 1080), 30, 30, P(color=col(NAVY), stroke=5))
        text_block(c, f'{lit} L', 780, 990, size=84, fill=SKYB, hi=SKYB, stroke='#ffffff')
    if t > t1:
        stopwatch(c, 780, 1250, 110 * ease_back(prog(t, t1, 0.4)), 0.85 * ease_in_out(prog(t, t1 + 0.2, 1.2)))
    label_pill(c, '100 LITERS', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'in ~10 MINUTES', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t0 + 0.8, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'click')]

# ---------- 4: Oval blood cells ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#fff1ee', '#ffffff')
    # a vessel with flowing cells
    vy0, vy1 = 1020, 1400
    c.drawRoundRect(skia.Rect(-40, vy0, W + 40, vy1), 190, 190, lin(c, (0, vy0, 0, vy1), [col('#ffd6dc'), col('#ffb3bf')]))
    c.drawRoundRect(skia.Rect(-40, vy0, W + 40, vy1), 190, 190, P(color=col('#d9566e'), stroke=6))
    swell = ease_in_out(prog(t, t1 + 0.4, 1.0))
    rnd = random.Random(4)
    for i in range(9):
        x = (i * 150 + t * 120) % 1300 - 110
        y = rnd.uniform(vy0 + 90, vy1 - 90)
        blood_cell(c, x, y, 56, oval=1.0, swell=swell, rot=rnd.uniform(-0.2, 0.2) * 57)
    label_pill(c, 'OVAL cells', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'they SWELL, not burst', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
    # comparison: our round cell
    k = ease_back(prog(t, t0 + 1.4, 0.4)) * (1 - prog(t, t1, 0.3))
    if k > 0:
        c.save(); c.translate(270, 1520); c.scale(k, k); blood_cell(c, 0, 0, 52); c.restore()
        label_pill(c, 'ours', 400, 1520, size=36, k=k, fill=NAVY)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'boing')]

# ---------- 5: AHA - it lets itself heat up (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    day = 0.5 - 0.5 * math.cos(2 * math.pi * clamp((t - t0) / (D - t0 - 0.3)))   # 0 night -> 1 day -> 0 night
    top = mix_hx('#1a2350', '#ffe0ad', day); bot = mix_hx('#3b3f8f', '#fff7ea', day)
    c.drawRect(skia.Rect(0, 0, W, H), lin(c, (0, 0, 0, H), [col(top), col(bot)]))
    if day < 0.5: stars(c, t, n=50, y1=1100, a=1 - day * 2)
    # sun / moon on an arc
    ang = math.pi * clamp((t - t0) / (D - t0 - 0.3))
    sx, sy = 540 - 380 * math.cos(ang), 1180 - 330 * math.sin(ang)
    c.drawCircle(sx, sy, 60, P(color=col(mix_hx('#e8ecff', GOLD, day))))
    gp = skia.Path(); gp.moveTo(0, 1320); gp.cubicTo(300, 1260, 700, 1340, W, 1290); gp.lineTo(W, H); gp.lineTo(0, H); gp.close()
    c.drawPath(gp, lin(c, (0, 1260, 0, H), [col(mix_hx('#6a5a7a', '#e9b677', day)), col(mix_hx('#3d3550', '#c98d4f', day))]))
    camel(c, 330, 1640, 0.85, t, colr=mix_hx('#8a6a58', '#c4874a', day), dark=mix_hx('#5a4038', '#86522a', day))
    lvl = lerp(0.35, 0.9, day)
    thermometer(c, 860, 1520, 1.0, level=lvl, hot=HOT)
    text_block(c, f'{34 + 7 * day:.0f}°C', 860, 1110, size=56, fill=NAVY, hi=NAVY, stroke='#ffffff')
    # crossed-out sweat drop
    if t > t1:
        k = ease_back(prog(t, t1 + 0.3, 0.4))
        c.save(); c.translate(380, 1000); c.scale(k, k)
        d = skia.Path(); d.moveTo(0, -46); d.cubicTo(32, -8, 36, 32, 0, 42); d.cubicTo(-36, 32, -32, -8, 0, -46); d.close()
        c.drawCircle(0, 0, 72, P(color=col('#ffffff', 230))); c.drawPath(d, P(color=col(SKYB)))
        c.drawLine(-52, -52, 52, 52, P(color=col(HOT), stroke=12)); c.restore()
    label_pill(c, 'it just gets HOT', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'NO sweat wasted', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 1.0, 'ding')]

# ---------- 6: The nose recycles water ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    desert(c, t)
    s = 2.0; X, Y = -160, 2400
    camel(c, X, Y, s, t)
    bx, by = X + 482 * s, Y - 612 * s
    if t > t0 + 0.5:
        for i in range(4):
            ph = ((t - t0) * 0.7 + i / 4) % 1
            a = int(200 * (1 - ph))
            c.drawCircle(bx + 30 + ph * 120, by + 20 + ph * 90, 30 + 34 * ph, P(color=col('#ffffff', a), blur=5))
    if t > t1:
        for i in range(5):
            ph = ((t - t1) * 0.9 + i / 5) % 1
            dx = lerp(bx + 140, bx - 10, ph); dy = lerp(by + 110, by + 10, ph)
            d = skia.Path(); d.moveTo(dx, dy - 30); d.cubicTo(dx + 20, dy - 7, dx + 22, dy + 16, dx, dy + 23); d.cubicTo(dx - 22, dy + 16, dx - 20, dy - 7, dx, dy - 30); d.close()
            c.drawPath(d, P(color=col(SKYB, int(255 * min(1, ph * 3)))))
    label_pill(c, 'every BREATH out', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.5, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'the NOSE keeps water', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'sparkle')]

# ---------- 7: Wild part - lose a quarter ----------
def gauge_bar(c, x, y, h, frac, colr, label, alpha=255):
    c.drawRoundRect(skia.Rect(x - 70, y - h, x + 70, y), 26, 26, P(color=col('#ffffff', alpha)))
    fh = h * frac
    c.save(); c.clipRect(skia.Rect(x - 70, y - fh, x + 70, y)); c.drawRoundRect(skia.Rect(x - 70, y - h, x + 70, y), 26, 26, P(color=col(colr, alpha))); c.restore()
    c.drawRoundRect(skia.Rect(x - 70, y - h, x + 70, y), 26, 26, P(color=col(NAVY, alpha), stroke=6))
    label_pill(c, label, x, y + 70, size=38, fill=NAVY, alpha=min(240, alpha))

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dunes(c, t, 1350)
    camel(c, 330, 1620, 0.62, t)
    loss = ease_in_out(prog(t, t0 + 0.9, 1.4))
    gauge_bar(c, 640, 1420, 560, 1 - 0.25 * loss, SKYB, 'camel')
    if loss > 0.5:
        label_pill(c, '−25%', 640, 800, size=44, k=ease_back(prog(t, t0 + 1.8, 0.4)), fill=NAVY, hi=HOT)
    hk = ease_out(prog(t, t1 + 0.2, 0.6))
    if hk > 0:
        gauge_bar(c, 860, 1420, 560, 1 - 0.1 * ease_in_out(prog(t, t1 + 0.6, 1.0)), '#ff9fb2', 'us', alpha=int(255 * hk))
    label_pill(c, 'lose a QUARTER', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'for us: an EMERGENCY', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.9, 'whoosh'), (t0 + 1.8, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    desert(c, t)
    camel(c, lerp(320, 440, prog(t, 0, D)), 1560, 0.9, t, walk=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'FAT stored, water SAVED', 540, 690, size=42, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: BRAIN freeze', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do camels survive without water?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pan', amount=0.08), lines=[
            ('How do camels go so long without water?', 'How do CAMELS go without water?'),
            ('Spoiler: the hump is not a water tank.', 'The hump is NOT water')], tail=0.8),
        dict(name='fat', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='push', amount=0.06, focus=(520, 700)), lines=[
            ("It's mostly fat, up to about 35 kilos of it.", 'Mostly FAT, about 35 kilos'),
            ("Think of it as a lunch box, not a water bottle.", 'A LUNCH box, not a bottle')], tail=0.6),
        dict(name='drink', draw=s3, sfx_fn=s3_sfx, ambience='water', cam=dict(kind='tilt', amount=0.07), lines=[
            ('When a camel finds water, it can drink about 100 liters,', 'About 100 LITERS'),
            ('in roughly ten minutes.', 'In about ten MINUTES')], tail=0.9),
        dict(name='cells', draw=s4, sfx_fn=s4_sfx, ambience=None, cam=dict(kind='push', amount=0.05), lines=[
            ('Its red blood cells are oval, so they keep flowing even when the blood gets thick.', 'OVAL blood cells keep flowing'),
            ('And when it drinks, they can swell up without bursting.', 'They SWELL, not burst')], tail=0.6),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='punch', amount=0.1, start=4.6, dur=0.5), lines=[
            ('But the real trick is saving water. A camel lets itself heat up by about six degrees.', 'It lets itself get HOT'),
            ('So it barely sweats in the heat, and cools off at night.', 'Barely SWEATS at all')], tail=0.9),
        dict(name='nose', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='still'), lines=[
            ('Even its breath is recycled.', 'Even its BREATH'),
            ('Its nose catches moisture from the air it breathes out.', 'Its NOSE keeps the water')], tail=0.7),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='pull', amount=0.15, focus=(640, 700)), lines=[
            ("Here's the wild part: a camel can lose about a quarter of its body weight in water.", 'It can lose a QUARTER'),
            ('For us, losing a fraction of that is an emergency.', 'For us: an EMERGENCY')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.12, focus=(540, 700)), lines=[
            ('Fat in the hump, and water saved everywhere else.', 'FAT stored, water SAVED'),
            ('Next: why we get brain freeze.', 'Next: BRAIN freeze'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
