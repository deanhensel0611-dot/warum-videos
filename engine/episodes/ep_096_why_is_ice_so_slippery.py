"""Episode 96 (EN, general audience): Why is ice so slippery?
Facts checked (Quanta Magazine 2025-12-08 "Why Is Ice Slippery? A New Hypothesis Slides Into the Chat"; Atila,
Sukhomlinov & Mueser, Phys. Rev. Lett. 2025; University of Amsterdam 2018 "The slipperiness of ice explained"):
- The old explanation (pressure melts a water film) is not enough: pressure only lowers the melting point by a few
  degrees, yet ice stays slippery far below that.
- Surface molecules have fewer neighbours and are loosely bound; they form a quasi-liquid layer below 0 degC
  (Faraday's premelting); the Amsterdam study likens them to rolling marbles.
- Frictional heating can add meltwater; a 2025 study proposes that sliding itself scrambles the crystal into an
  amorphous layer. Which effect dominates is still debated.
- Ice friction is lowest at about -7 degC (Weber et al. 2018).

Treatment:
1. Candidates: (a) myth -> truth about pressure melting; (b) zoom from a skate to the molecules; (c) a detective list
   of suspects. Chosen: (a) with the zoom of (b) as its turn.
2. Arc: claim (not your weight) -> the old idea fails -> zoom onto the top molecules (turn / aha: they roll) ->
   friction adds to it -> still debated -> -7 degrees -> the skate glides off.
3. Benchmark: winter-sports slow motion and molecular-simulation visualisations - learn the zoom from blade to
   molecules; copy no footage or figures.
4. Signature shot: the lens dives under a skate blade and the top row of molecules starts to roll like marbles while
   the blade glides on them (scene 4, signature=True).
5. Camera plan: s1 pan (glide), s2 push, s3 tilt down into the ice, s4 punch on the rolling layer, s5 push,
   s6 still (breath), s7 pull, s8 pull.
6. Not yesterday's film: ep_095 opened on glowing stars in the dark; this opens on a bright rink.
Experiment E4: scene 1 opens with the surprising claim, the question comes second.
"""
import math, random
import skia
from lib import *

NAVY = '#1b2a4a'; GOLD = '#ffd23f'; HOT = '#ff5c85'; SKYB = '#2f9bff'

def rink(c, t, y=1470):
    sky(c, '#9fd6ff', '#eef9ff')
    clouds(c, t, n=2, y0=780, y1=980, a=180)
    for i, x in enumerate((90, 200, 880, 990)):
        pine(c, x, y + 6, 0.8 + 0.12 * (i % 2), colr='#2e6b5c', snow=0.8)
    c.drawRect(skia.Rect(0, y, W, H), lin(c, (0, y, 0, H), [col('#dff4ff'), col('#8cc8f0')]))
    c.drawLine(0, y, W, y, P(color=col('#ffffff'), stroke=10))
    for i in range(5):
        x = 120 + i * 210
        c.drawLine(x, y + 60 + i % 3 * 50, x + 130, y + 40 + i % 3 * 50, P(color=col('#ffffff', 190), stroke=7))

def scratches(c, x, y, k, L=520):
    c.drawLine(x - L * k, y, x, y, P(color=col('#ffffff', 230), stroke=9))

def s1(c, t, D, cues):
    t1 = cues[1]['start']
    rink(c, t)
    u = ease_in_out(prog(t, 0.0, D + 0.4))
    x = lerp(380, 700, u)
    scratches(c, x - 30, 1474, 1.0, 420)
    figure_skate(c, x, 1470, 1.5, rot=-4 * math.sin(t * 2))
    for i in range(9):
        v = (t * 2.0 + i / 9) % 1
        c.drawCircle(x - 270 - 220 * v, 1465 - 130 * v + 160 * v * v + (i % 3) * 8, 11 * (1 - v), P(color=col('#ffffff', int(255 * (1 - v)))))
    if t < t1:
        stage_pill(c, 'your WEIGHT?', t, 0.6, t1)
        k = prog(t, 1.5, 0.3)
        if k > 0: c.drawLine(360, 690, 360 + 360 * k, 690, P(color=col(HOT), stroke=14))
    stage_pill(c, 'so WHY?', t, t1 + 0.1, size=62)

def s1_sfx(D, cues):
    return [(0.05, 'whoosh'), (0.6, 'pop'), (1.5, 'click'), (cues[1]['start'] + 0.1, 'pop')]

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eef6ff', '#ffffff')
    press = ease_in_out(prog(t, t0 + 0.6, 0.8))
    # ice block and blade
    c.drawRoundRect(skia.Rect(100, 1330, 820, 1570), 30, 30, lin(c, (0, 1330, 0, 1570), [col('#dff4ff'), col('#8cc8f0')]))
    c.drawRoundRect(skia.Rect(100, 1330, 820, 1570), 30, 30, P(color=col('#3a7fb8'), stroke=6))
    y = lerp(1200, 1332, press)
    figure_skate(c, 460, y, 1.15)
    if press > 0.9 and t < t1:
        k = prog(t, t0 + 1.4, 0.6)
        c.drawRoundRect(skia.Rect(460 - 230 * k, 1330, 460 + 230 * k, 1348), 9, 9, P(color=col(SKYB)))
    if t < t1:
        ak = 1 - prog(t, t1 - 0.3, 0.3)
        for x in (300, 620):
            arrow(c, x, 700 + 60, x, 850 + 20 * math.sin(t * 6), colr=HOT, w=24, alpha=int(255 * ak * press))
    # thermometer: melting point barely moves
    if t > t1:
        k = ease_back(prog(t, t1 + 0.2, 0.5))
        c.save(); c.translate(900, 1150); c.scale(k, k)
        thermometer(c, 0, 0, 1.0, level=0.22, hot=SKYB)
        c.restore()
        stage_pill(c, '-20 °C', t, t1 + 2.0, x=900, y=1255, size=40, hi=SKYB)
        stage_pill(c, 'still SLIPPERY', t, t1 + 2.6, x=440, y=850, size=56)
    stage_pill(c, 'a WATER film?', t, t0 + 0.3, t1)
    stage_pill(c, 'colder ICE', t, t1 + 0.4, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 1.4, 'boing'), (t1 + 0.4, 'pop'), (t1 + 2.6, 'pop')]

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#14244f', '#2a3f77')
    loose = ease_in_out(prog(t, t1 + 0.1, 0.8))
    ice_surface(c, 1060, t, loose=0.15 + 0.85 * loose, rows=6, r=34)
    if t > t1:
        k = ease_back(prog(t, t1 + 0.6, 0.45))
        c.drawRoundRect(skia.Rect(40, 960, 1040, 1100), 40, 40, P(color=col(GOLD, int(255 * min(1, k))), stroke=8))
    stage_pill(c, 'the very TOP', t, t0 + 0.5, t1, size=56, hi=SKYB)
    stage_pill(c, 'fewer NEIGHBORS', t, t1 + 0.3)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.3, 'pop'), (t1 + 0.6, 'click')]

def marbles(c, t, x_off, y, roll):
    for i in range(13):
        x = -40 + i * 96 + (x_off % 96)
        r = 44
        c.save(); c.translate(x, y); c.rotate(roll)
        c.drawCircle(0, 0, r, rad(-14, -14, r * 1.6, [col('#ffffff'), col('#7fc4ff'), col('#2f6fc0')], [0, 0.45, 1]))
        c.drawCircle(18, 0, 9, P(color=col('#ffffff', 220)))
        c.restore()

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#14244f', '#2a3f77')
    ice_surface(c, 1330, t, loose=1.0, rows=4, r=34)
    if t > t1:
        k = ease_in_out(prog(t, t1 + 0.2, 0.7))
        c.saveLayerAlpha(None, int(255 * k))
        c.drawRect(skia.Rect(0, 1180, W, 1370), P(color=col('#2a3f77')))
        move = (t - t1) * 150
        marbles(c, t, move, 1300, move * 1.3)
        y_blade = 1256
        x = 240 + min(420, move * 1.1)
        c.drawRoundRect(skia.Rect(x - 330, y_blade - 90, x + 330, y_blade), 26, 26, lin(c, (0, y_blade - 90, 0, y_blade), [col('#f4f7fc'), col('#8d9ab8')]))
        c.drawRoundRect(skia.Rect(x - 330, y_blade - 90, x + 330, y_blade), 26, 26, P(color=col('#5b6682'), stroke=6))
        arrow(c, x - 120, y_blade - 160, x + 140, y_blade - 160, colr=GOLD, w=20)
        c.restore()
    else:
        k = prog(t, t0 + 0.6, 0.6)
        c.drawRoundRect(skia.Rect(40, 1240, 1040, 1345), 40, 40, P(color=col('#5fd0ff', int(120 * k))))
    stage_pill(c, 'below 0 °C', t, t0 + 0.8, t1, size=56, hi=SKYB)
    stage_pill(c, 'under the BLADE', t, t1 + 0.5, size=52)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'sparkle'), (t1 + 0.2, 'whoosh'), (t1 + 1.5, 'ding')]

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eef6ff', '#ffffff')
    c.drawRect(skia.Rect(0, 1380, W, H), lin(c, (0, 1380, 0, 1700), [col('#dff4ff'), col('#8cc8f0')]))
    x = 540 + math.sin(t * 2.6) * 170
    heat = prog(t, t0 + 0.4, 0.8)
    c.drawOval(skia.Rect(x - 230, 1355, x + 230, 1410), rad(x, 1382, 230, [col(HOT, int(230 * heat * (1 - prog(t, t1, 0.4)))), col(HOT, 0)]))
    figure_skate(c, x, 1384, 1.3)
    if t < t1:
        for i in range(6):
            v = (t * 1.3 + i / 6) % 1
            c.drawCircle(x - 220 + i * 90, 1380 - 30 * v, 14 * (1 - v), P(color=col(SKYB, int(255 * (1 - v) * heat))))
    else:
        k = ease_back(prog(t, t1 + 0.4, 0.5))
        def inner(cc):
            cc.drawRect(skia.Rect(0, 0, W, H), P(color=col('#14244f')))
            rnd = random.Random(9)
            mix = ease_in_out(prog(t, t1 + 0.7, 1.4))
            for row in range(5):
                for i in range(8):
                    gx, gy = 330 + i * 62 + (row % 2) * 31, 850 + row * 56
                    jx, jy = rnd.uniform(-34, 34), rnd.uniform(-28, 28); ro = rnd.uniform(0, 360)
                    top = 1.0 if row < 2 else 0.0
                    mini_h2o(cc, gx + jx * mix * top, gy + jy * mix * top, 20, rot=ro * mix * top)
        magnifier(c, 540, 945, 210 * k, inner, t)
    stage_pill(c, 'a little MELTWATER', t, t0 + 0.4, t1)
    stage_pill(c, '2025 STUDY', t, t1 + 0.6, y=680, size=50)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'sparkle'), (t1 + 0.4, 'pop'), (t1 + 0.9, 'click')]

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#f2f6ff', '#ffffff')
    items = [('loose TOP layer', 960, SKYB), ('friction HEAT', 1160, HOT), ('SCRAMBLED crystal', 1360, '#8a4dff')]
    for i, (nm, y, cl) in enumerate(items):
        k = ease_back(prog(t, t0 + 0.2 + i * 0.35, 0.4))
        if k <= 0: continue
        together = ease_in_out(prog(t, t1 + 0.2, 0.7))
        c.save(); c.translate(540, y); c.scale(k, k)
        c.drawRoundRect(skia.Rect(-390, -75, 390, 75), 40, 40, P(color=col(cl)))
        text_block(c, nm, 0, 0, size=56, maxw=760)
        pulse = math.sin(t * 5 - i * 2)
        if together < 0.5:
            c.drawCircle(320, 0, 40 + 5 * pulse, P(color=col('#ffffff')))
            text_block(c, '?', 320, 0, size=56, fill=NAVY, stroke='#ffffff')
        else:
            c.drawCircle(320, 0, 42, P(color=col('#ffffff')))
            p = skia.Path(); p.moveTo(300, 0); p.lineTo(314, 16); p.lineTo(342, -16)
            c.drawPath(p, P(color=col('#35b558'), stroke=14))
        c.restore()
    stage_pill(c, 'THREE suspects', t, t0 + 0.6, t1)
    stage_pill(c, 'TEAMWORK', t, t1 + 0.3, size=60)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'pop'), (t0 + 0.55, 'pop'), (t0 + 0.9, 'pop'), (t1 + 0.6, 'sparkle')]

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    rink(c, t, y=1520)
    # thermometer dial: -30 .. 0, pointer settles at -7
    k = ease_back(prog(t, t0 + 0.3, 0.5))
    if k > 0:
        c.save(); c.translate(540, 1180); c.scale(k, k)
        c.drawCircle(0, 0, 330, P(color=col('#ffffff'))); c.drawCircle(0, 0, 330, P(color=col(NAVY), stroke=14))
        def ang(v): return math.radians(150 + (v + 30) / 30 * 240)
        c.drawArc(skia.Rect(-260, -260, 260, 260), math.degrees(ang(-11)), math.degrees(ang(-3) - ang(-11)), False, P(color=col('#35b558'), stroke=46))
        for v in (-30, -20, -10, 0):
            a = ang(v)
            c.drawLine(math.cos(a) * 280, math.sin(a) * 280, math.cos(a) * 315, math.sin(a) * 315, P(color=col(NAVY), stroke=10))
            text_block(c, str(v), math.cos(a) * 190, math.sin(a) * 190, size=44, fill=NAVY, stroke='#ffffff')
        sweep = prog(t, t0 + 0.8, max(0.5, t1 - t0 - 0.8))
        v = -30 + 28 * sweep
        if t > t1: v = lerp(-2, -7, ease_back(prog(t, t1 + 0.4, 0.7)))
        a = ang(v)
        c.drawLine(0, 0, math.cos(a) * 250, math.sin(a) * 250, P(color=col(HOT), stroke=18))
        c.drawCircle(0, 0, 30, P(color=col(NAVY)))
        text_block(c, '°C', 0, 130, size=60, fill=NAVY, stroke='#ffffff')
        c.restore()
    stage_pill(c, 'ice TEMPERATURE', t, t0 + 0.8, t1)
    stage_pill(c, 'sweet spot: -7 °C', t, t1 + 0.7, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t1 + 0.4, 'whoosh'), (t1 + 0.9, 'click')]

def s8(c, t, D, cues):
    rink(c, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    u = ease_in_out(prog(t, 0.0, D))
    x = lerp(300, 720, u)
    scratches(c, x - 30, 1474, 1.0, 420)
    figure_skate(c, x, 1470, 1.4, rot=-4 * math.sin(t * 2))
    if t > cues[1]['start']:
        c.saveLayerAlpha(None, int(255 * fo * prog(t, cues[1]['start'], 0.4)))
        plain_hand(c, 540, 1010, 0.95 * ease_back(prog(t, cues[1]['start'] + 0.2, 0.4)) + 0.001, crack=max(0, math.sin((t - cues[1]['start']) * 6)))
        c.restore()
    follow_button(c, t, cues[2]['start'], y=1590)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why is ice so slippery?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pan', amount=0.07), lines=[
            ("Ice isn't slippery just because your weight melts it.", 'NOT just your WEIGHT'),
            ('So why is it so slippery?', 'So WHY so slippery?')], tail=0.6),
        dict(name='pressure', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.05), lines=[
            ('The old idea: pressure from your skate melts a thin film of water.', 'Old idea: PRESSURE melts it'),
            ('But that only shifts the melting point a few degrees, and very cold ice is still slippery.', 'Only a FEW degrees')], tail=0.6),
        dict(name='top', draw=s3, sfx_fn=s3_sfx, ambience=None, cam=dict(kind='tilt', amount=0.07), lines=[
            ('Look at the very top of the ice.', 'Look at the TOP'),
            ('Molecules there have fewer neighbors, so they are held loosely.', 'Top molecules are LOOSE')], tail=0.7),
        dict(name='aha', draw=s4, sfx_fn=s4_sfx, ambience=None, signature=True, cam=dict(kind='punch', amount=0.08, start=4.2, dur=0.5), lines=[
            ('Even below freezing, they act almost like a liquid.', 'Almost like a LIQUID'),
            ('They can roll under your blade, like tiny marbles.', 'Rolling like tiny MARBLES')], tail=1.1),
        dict(name='friction', draw=s5, sfx_fn=s5_sfx, cam=dict(kind='push', amount=0.05), lines=[
            ('Sliding also adds heat, which can melt a little more.', 'Friction adds HEAT'),
            ('And a 2025 study says the sliding itself scrambles the surface.', 'Sliding SCRAMBLES the surface')], tail=0.7),
        dict(name='debate', draw=s6, sfx_fn=s6_sfx, ambience=None, cam=dict(kind='still'), lines=[
            ('Scientists still argue about which effect matters most.', 'Still a DEBATE'),
            ('Probably several work together.', 'Likely a TEAM effort')], tail=0.7),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='pull', amount=0.12), lines=[
            ("Here's the wild part: colder is not always better for skating.", 'Colder is NOT better'),
            ('Ice is at its slipperiest around minus seven degrees Celsius.', 'Best at MINUS 7 °C')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1), lines=[
            ('Loose molecules, a little heat, and an open mystery.', 'An OPEN mystery'),
            ('Next: why knuckles crack.', 'Next: cracking KNUCKLES'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.4),
    ])
