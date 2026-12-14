"""Episode 104 (EN, general audience, look v2): Why do we get dizzy after spinning?
Facts checked (Live Science "Why does spinning make you dizzy?"; Scientific American "Why don't figure skaters get
dizzy when they spin?"):
- Three fluid-filled semicircular canals in each inner ear, roughly at right angles; hair cells sit in the cupula.
- At the start the fluid lags behind and bends the cupula; in a steady spin it catches up and the signal fades.
- When you stop, the fluid keeps moving and bends the cupula again (other way than at the start): false turning.
- The eyes follow with automatic drift-and-snap movements (nystagmus).
- Skaters mostly train; dancers "spot": fix on one point and whip the head round.

Treatment:
1. Candidates: (a) stop an office chair; (b) a cup of tea that keeps swirling; (c) skater story.
   Chosen (b) inside (a): the swirling cup is the image for the fluid.
2. Arc: the stop -> still turning -> three loops -> fluid lags, hairs bend -> fluid catches up -> STOP, fluid flows on
   (aha) -> eyes drift -> dancers and skaters -> settle.
3. Benchmark: inner-ear animations - learn one loop, one flap; copy no drawings.
4. Signature shot: chair stops dead while the fluid in the loop races on and bends the flap.
5. Camera: wide chair, into the loop, extreme close on the flap, eye close-up, back to the chair.
6. Not yesterday's film: spinning motion, sky-blue room and violet inner ear.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import path, oval, rrect, union, line, stroke, radial
from props_body import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font


def playroom(c, t, spin=0.0, top='#4a7ad8', bot='#1c2c66'):
    backdrop(c, top, bot)
    off = (t * spin) % 420
    for i in range(-2, 5):
        x = i * 420 + off - 200
        shaded(c, rrect(x, 460, x + 230, 820, 26), '#ffe6b0', '#e0a85c', '#7a4a1c', depth=14)
    c.drawRect(skia.Rect(-800, 1330, 1900, 2800), grad(0, 1330, 0, 1900, [col('#6a4a9a'), col('#2a1a4a')]))
    if spin:
        for i in range(12):
            y = 420 + i * 90
            x = (i * 373 + t * spin * 1.6) % 1900 - 500
            line(c, x, y, x + 260, y, '#ffffff', 10, 110)


def chair(c, t, s, expr='neutral', prev='neutral', turn=0.0, lean=0.0, x=540, y=800, k=None):
    """Person on a swivel chair; turn > 0 makes them sway as if rotating."""
    sq = 1.0 - 0.22 * abs(math.sin(turn)) if turn else 1.0
    line(c, x, 1250, x, 1420, '#8a94b0', 50)
    for dx in (-200, 0, 200):
        line(c, x, 1420, x + dx * (math.cos(turn) if turn else 1), 1490, '#8a94b0', 36)
        c.drawCircle(x + dx * (math.cos(turn) if turn else 1), 1505, 30, P(color=col('#14182a')))
    shaded(c, rrect(x - 260 * sq, 850, x + 260 * sq, 1240, 90), '#ff7a8c', '#e0405c', '#8a1a30', depth=30)
    c.save(); c.translate(x, 1200); c.rotate(lean); c.scale(sq, 1); c.translate(-x, -1200)
    c.save(); c.clipRect(skia.Rect(-800, -800, 1900, 1215))
    person(c, x + (math.sin(turn) * 40 if turn else 0), y, t, 0.82, expr=expr, prev=prev, k=prog(s, 0.1, 0.25) if k is None else k, shirt=SHIRT_A,
           look=(math.sin(turn), 0) if turn else (0, 0))
    c.restore(); c.restore()
    shaded(c, rrect(x - 300 * sq, 1200, x + 300 * sq, 1280, 40), '#ff7a8c', '#c03050', '#701428', depth=14)


def swirl(c, t, x, y, r, a=255, speed=330, n=3, hexcol='#ffffff'):
    for i in range(n):
        c.drawArc(skia.Rect(x - r - i * 40, y - (r + i * 40) * 0.5, x + r + i * 40, y + (r + i * 40) * 0.5),
                  (t * speed + i * 120) % 360, 120, False, P(color=col(hexcol, int(a * (1 - i * 0.22))), stroke=18))


def inner_bg(c, t):
    backdrop(c, '#3a1248', '#140a2c')


def loops(c, t, phase=0.0, lit=-1, glowk=0.0):
    """The three semicircular canals + cochlea. phase = angle of the fluid particles."""
    base = (540, 1010)
    shaded(c, oval(base[0], base[1] + 60, 190, 130), '#ffc8d8', '#d8789a', '#7a2c58', depth=30)
    sp = skia.Path()
    for i in range(90):
        a = i / 90 * math.tau * 2.5; r = 150 * (1 - i / 108)
        x, y = 720 + math.cos(a + 2.8) * r, 1180 + math.sin(a + 2.8) * r
        sp.moveTo(x, y) if i == 0 else sp.lineTo(x, y)
    stroke(c, sp, '#8a2a58', 96); stroke(c, sp, '#e890b0', 70)
    for k, (cx, cy, rx, ry, rot) in enumerate(((540, 720, 220, 250, 0), (340, 890, 230, 160, -20), (750, 870, 160, 230, 28))):
        c.save(); c.translate(cx, cy); c.rotate(rot)
        ring = oval(0, 0, rx, ry)
        stroke(c, ring, '#8a2a58', 108); stroke(c, ring, '#f0a0bc', 90); stroke(c, ring, '#2f6ab8', 50); stroke(c, ring, '#8fe8ff', 12, 110)
        for i in range(9):
            a = phase + i / 9 * math.tau
            c.drawCircle(math.cos(a) * rx, math.sin(a) * ry, 14, P(color=col('#eaffff')))
        if k == lit and glowk:
            stroke(c, ring, '#8dff9e', 22, int(230 * glowk), 8)
        c.restore()


def flap(c, t, bend=0.0, flow=0.0, signal=0.0):
    """Close-up of one canal: fluid streaming through, the soft flap (cupula) with hairs bending."""
    top, bot = 640, 1250
    tube_p = rrect(-400, top, 1500, bot, 60)
    c.drawPath(tube_p, grad(0, top, 0, bot, [col('#1c4a8a'), col('#3f8ad8'), col('#1c4a8a')], [0, 0.5, 1]))
    rnd = random.Random(9)
    for i in range(46):
        y = rnd.uniform(top + 50, bot - 60); v = rnd.uniform(0.6, 1.2)
        x = (rnd.uniform(0, 1800) + flow * v) % 1800 - 360
        ln = 30 + min(120, abs(flow) * 0.02) if flow else 6
        line(c, x, y, x + 26, y, '#dff6ff', 16, 190)
    for y0, y1 in ((top - 330, top), (bot, bot + 700)):
        shaded(c, rrect(-400, y0, 1500, y1, 40), '#ffb0c8', '#d8688a', '#7a2448', depth=30, shadow=False)
    bx = 540
    tipx = bx + 260 * bend
    cup = path(('M', bx - 130, bot), ('C', bx - 120, bot - 240, tipx - 110, top + 190, tipx, top + 70),
               ('C', tipx + 110, top + 190, bx + 120, bot - 240, bx + 130, bot), ('Z',))
    c.drawPath(cup, P(color=col('#ffe9a8', 170)))
    stroke(c, cup, '#ffd23f', 12)
    for i in range(7):
        hx = bx - 84 + i * 28
        stroke(c, path(('M', hx, bot + 10), ('Q', hx + 60 * bend, bot - 190, hx + 190 * bend, bot - 330 - (i % 2) * 40)), '#ffffff', 9)
    for i in range(7):
        shaded(c, oval(bx - 84 + i * 28, bot + 40, 16, 34), '#c99af0', '#8a58c8', '#46246e', depth=6, shadow=False)
    nerve = path(('M', bx, bot + 70), ('C', bx, bot + 200, bx + 60, bot + 260, bx + 220, bot + 330))
    stroke(c, nerve, '#ffe27a', 34)
    if signal:
        for i in range(4):
            x, y = skia.PathMeasure(nerve, False).getPosTan(((t * 420 + i * 100) % 380))[0], None
            glow(c, x.x(), x.y(), 70, '#ffffff', int(230 * signal))


def eye(c, t, x, y, r, gaze, lid=1.0):
    eyep = path(('M', x - r, y), ('C', x - r * 0.5, y - r * 0.75 * lid, x + r * 0.5, y - r * 0.75 * lid, x + r, y),
                ('C', x + r * 0.5, y + r * 0.55, x - r * 0.5, y + r * 0.55, x - r, y), ('Z',))
    c.drawPath(eyep, P(color=col('#fdf6ee')))
    c.save(); c.clipPath(eyep, doAntiAlias=True)
    px = x + gaze * r * 0.38
    c.drawCircle(px, y, r * 0.4, radial(px, y, r * 0.4, ['#8fd8c8', '#2a7a78', '#0f3438']))
    c.drawCircle(px, y, r * 0.18, P(color=col('#0a0c14')))
    c.drawCircle(px - r * 0.12, y - r * 0.14, r * 0.08, P(color=col('#ffffff')))
    c.restore()
    stroke(c, eyep, '#3d261f', r * 0.09)
    stroke(c, path(('M', x - r, y - r * 0.72), ('Q', x, y - r * 1.16, x + r, y - r * 0.68)), '#3d261f', r * 0.16)


def drift(t):
    v = (t * 1.7) % 1
    return lerp(-1, 1, v / 0.82) if v < 0.82 else lerp(1, -1, (v - 0.82) / 0.18)


# ---------------- shots ----------------
def d_spin(c, t, s, u):
    playroom(c, t, spin=900)
    chair(c, t, s, 'surprised', turn=t * 6.5)
    swirl(c, t, 540, 1180, 420, speed=420)


def d_stop(c, t, s, u):
    playroom(c, t, spin=600 * max(0, 1 - prog(s, 0.9, 0.3)), top='#ffd870', bot='#c0602a')
    chair(c, t, s, 'wince', 'neutral', lean=math.sin(t * 5) * 2.5)
    swirl(c, t, 540, 560, 210, speed=380, hexcol='#ffd23f')


def d_head(c, t, s, u):
    inner_bg(c, t)
    person(c, 540, 930, t, 1.35, expr='worried', prev='wince', k=prog(s, 0.1, 0.25), shirt=SHIRT_A)
    swirl(c, t, 540, 620, 330, speed=-380, hexcol='#ffd23f')
    tag(c, 'still turning in here', 540, 330, age=s - 0.3, size=52)


def d_room(c, t, s, u):
    playroom(c, t, spin=-520, top='#8a5ad0', bot='#2a1450')
    chair(c, t, s, 'thinking', 'worried')
    pop_text(c, '?', 870, 620, s - 0.2, 240)


def d_ear_zoom(c, t, s, u):
    playroom(c, t)
    person(c, 540, 930, t, 1.25, expr='neutral', shirt=SHIRT_A)
    k = ease_back(prog(s, 0.3, 0.35), 2.0)
    if k > 0:
        c.drawCircle(795, 955, 120 * k, P(color=col('#8dff9e'), stroke=18))
    tag(c, 'inner ear', 790, 620, 795, 840, s - 0.6)


def d_loops(c, t, s, u):
    inner_bg(c, t)
    loops(c, t, phase=t * 1.2)
    tag(c, '3 loops full of fluid', 540, 360, age=s - 0.3, size=54)


def d_each(c, t, s, u):
    inner_bg(c, t)
    idx = min(2, int(s / 0.75))
    loops(c, t, phase=t * 2.5, lit=idx, glowk=1.0)
    tag(c, ('nodding', 'tilting', 'turning')[idx], 540, 360, age=s - 0.1, size=58, bg='#8dff9e')


def d_motion(c, t, s, u):
    playroom(c, t)
    c.save(); c.translate(540, 1100); c.rotate(math.sin(s * 3.4) * 9); c.translate(-540, -1100)
    person(c, 540, 930, t, 1.1, expr='neutral', shirt=SHIRT_A, look=(math.sin(s * 3.4), 0))
    c.restore()
    flow_arrows(c, path(('M', 190, 640), ('C', 330, 420, 750, 420, 890, 640)), t, s, '#ffd23f', size=40, gap=110, speed=340)
    tag(c, 'your motion sensor', 540, 340, age=s - 0.3, size=54)


def d_lag(c, t, s, u):
    b = -ease_back(prog(s, 0.4, 0.4), 2.0)
    flap(c, t, bend=b + math.sin(t * 12) * 0.03, flow=-260 * s)
    tag(c, 'head turns: fluid lags', 540, 380, age=s - 0.2, size=52)
    flow_arrows(c, path(('M', 900, 760), ('L', 180, 760)), t, s - 0.3, '#eaffff', size=32, gap=100, speed=260)


def d_hairs(c, t, s, u):
    flap(c, t, bend=-0.9 + math.sin(t * 10) * 0.05, flow=-240 * s, signal=prog(s, 0.2, 0.3))
    tag(c, 'tiny hairs bend', 430, 730, 380, 990, s - 0.3)


def d_brain(c, t, s, u):
    playroom(c, t, spin=400)
    chair(c, t, s, 'aha', 'neutral', turn=t * 3.5)
    pop_text(c, "we're turning!", 540, 440, s - 0.2, 110, fillc='#ffffff')


def d_keep(c, t, s, u):
    playroom(c, t, spin=900, top='#ffb060', bot='#a02a40')
    chair(c, t, s, 'neutral', 'aha', turn=t * 6.5)
    tag(c, 'keep spinning...', 540, 420, age=s - 0.2, size=56)


def d_catch(c, t, s, u):
    b = -0.9 * max(0, 1 - ease_in_out(prog(s, 0.2, 1.5)))
    flap(c, t, bend=b, flow=-240 * s * max(0.15, 1 - s), signal=max(0, 1 - prog(s, 0.4, 1.2)))
    tag(c, 'fluid catches up', 540, 380, age=s - 0.2, size=54)
    tag(c, 'signal fades', 540, 500, age=s - 1.0, size=50, bg='#ffd23f')


def d_brake(c, t, s, u):
    playroom(c, t, spin=900 * max(0, 1 - prog(s, 0.2, 0.15)))
    chair(c, t, s, 'surprised' if s > 0.35 else 'neutral', 'neutral', turn=t * 6.5 if s < 0.3 else 0.0, k=prog(s, 0.35, 0.2))
    pop_text(c, 'STOP!', 540, 460, s - 0.3, 200, fillc='#ff5c85')


def d_flows(c, t, s, u):
    """Signature shot: you stopped, the fluid did not."""
    b = ease_back(prog(s, 0.25, 0.4), 2.2)
    flap(c, t, bend=b + math.sin(t * 12) * 0.04, flow=900 * s, signal=prog(s, 0.5, 0.3))
    flow_arrows(c, path(('M', 100, 750), ('L', 980, 750)), t, s, '#eaffff', size=40, gap=110, speed=600)
    tag(c, 'the fluid keeps going', 540, 380, age=s - 0.2, size=56, bg='#ffd23f')


def d_back(c, t, s, u):
    flap(c, t, bend=0.95 + math.sin(t * 9) * 0.05, flow=700 * s, signal=1.0)
    tag(c, 'bent the other way', 720, 480, 700, 820, s - 0.2)


def d_false(c, t, s, u):
    playroom(c, t, spin=-700)
    chair(c, t, s, 'wince', 'surprised', lean=math.sin(t * 6) * 2.5)
    swirl(c, t, 540, 560, 230, speed=-420, hexcol='#ffd23f')
    tag(c, 'false signal: spinning back', 540, 340, age=s - 0.2, size=48)


def d_eyes(c, t, s, u):
    backdrop(c, '#e8a87c', '#8a4a48')
    g = drift(t)
    eye(c, t, 310, 900, 210, g)
    eye(c, t, 770, 900, 210, g)
    flow_arrows(c, path(('M', 230, 1140), ('L', 850, 1140)), t, s, '#ffd23f', size=36, gap=100, speed=260)
    tag(c, 'drift... and snap back', 540, 520, age=s - 0.3, size=54)


def d_eye_close(c, t, s, u):
    backdrop(c, '#e8a87c', '#8a4a48')
    g = drift(t)
    eye(c, t, 310, 900, 210, g)
    eye(c, t, 770, 900, 210, g)


def d_slide(c, t, s, u):
    playroom(c, t, spin=-420, top='#2a3ab0', bot='#0a0a30')
    person(c, 540, 920, t, 1.0, expr='worried', prev='wince', k=prog(s, 0.1, 0.25), shirt=SHIRT_A, look=(drift(t), 0))
    tag(c, 'the room seems to slide', 540, 360, age=s - 0.2, size=52)


def dancer(c, x, y, s, t, body_turn, head_turn):
    sq = max(0.28, abs(math.cos(body_turn)))
    skirt = path(('M', x - 70 * sq * s, y + 120 * s), ('Q', x - 330 * sq * s, y + 330 * s, x - 300 * sq * s, y + 420 * s),
                 ('L', x + 300 * sq * s, y + 420 * s), ('Q', x + 330 * sq * s, y + 330 * s, x + 70 * sq * s, y + 120 * s), ('Z',))
    for sg in (-1, 1):
        line(c, x + sg * 40 * sq * s, y + 380 * s, x + sg * 46 * sq * s, y + 660 * s, '#a06848', 56 * s)
        c.drawOval(skia.Rect(x + sg * 46 * sq * s - 34 * s, y + 650 * s, x + sg * 46 * sq * s + 34 * s, y + 700 * s), P(color=col('#ff9ab8')))
    for sg in (-1, 1):
        stroke(c, path(('M', x + sg * 70 * sq * s, y - 110 * s), ('Q', x + sg * 270 * sq * s, y - 100 * s, x + sg * 340 * sq * s, y + 20 * s)), '#a06848', 46 * s)
    shaded(c, rrect(x - 90 * sq * s, y - 160 * s, x + 90 * sq * s, y + 150 * s, 60 * s), '#c99af0', '#8a58c8', '#46246e', depth=20)
    shaded(c, skirt, '#ffd0e0', '#ff8ab0', '#b0386a', depth=24)
    hy = y - 290 * s
    shaded(c, oval(x, hy, 115 * s), '#e0a882', '#b87c58', '#70442a', depth=18)
    shaded(c, oval(x - math.sin(head_turn) * 70 * s, hy - 110 * s, 62 * s), '#4a3038', '#2a1a20', '#10080c', depth=8, shadow=False)
    hair = path(('M', x - 118 * s, hy), ('C', x - 130 * s, hy - 150 * s, x + 130 * s, hy - 150 * s, x + 118 * s, hy),
                ('C', x + 60 * s, hy - 70 * s, x - 60 * s, hy - 70 * s, x - 118 * s, hy), ('Z',))
    c.drawPath(hair, P(color=col('#2a1a20')))
    if math.cos(head_turn) > 0:
        fx = x + math.sin(head_turn) * 90 * s
        for sg in (-1, 1):
            ex = fx + sg * 40 * s * math.cos(head_turn)
            c.drawCircle(ex, hy + 6 * s, 13 * s, P(color=col('#1b0a10')))
        stroke(c, path(('M', fx - 26 * s, hy + 56 * s), ('Q', fx, hy + 70 * s, fx + 26 * s, hy + 56 * s)), '#7a2f2c', 8 * s)


def stage(c, t):
    backdrop(c, '#20406e', '#0b1030')
    beam(c, 540, 100, math.pi / 2, 1400, 420, 70)
    c.drawOval(skia.Rect(140, 1320, 940, 1460), P(color=col('#ffe9a8', 110), blur=20))


def whip(t):
    v = (t * 0.9) % 1
    return 0.0 if v < 0.65 else (v - 0.65) / 0.35 * math.tau


from props_v2 import beam


def d_spot(c, t, s, u):
    stage(c, t)
    dancer(c, 540, 900, 1.0, t, t * 5.6, whip(t))
    c.drawCircle(940, 520, 40, P(color=col('#ff3d5e'))); c.drawCircle(940, 520, 66, P(color=col('#ff3d5e'), stroke=12))
    if whip(t) == 0.0:
        line(c, 580, 610, 890, 525, '#ffd23f', 12, 200)
    tag(c, 'spotting: lock on one point', 470, 330, age=s - 0.3, size=50)


def d_whip(c, t, s, u):
    stage(c, t)
    dancer(c, 540, 1140, 1.5, t, t * 5.6, whip(t))
    flow_arrows(c, path(('M', 270, 600), ('C', 380, 470, 700, 470, 810, 600)), t, s, '#ffd23f', size=36, gap=90, speed=600)
    tag(c, 'then whip the head round', 540, 360, age=s - 0.2, size=52)


def d_skater(c, t, s, u):
    backdrop(c, '#bfe4ff', '#5f8ac8')
    c.drawRect(skia.Rect(-800, 1340, 1900, 2800), grad(0, 1340, 0, 1900, [col('#e8f8ff'), col('#8fc0e8')]))
    for i in range(3):
        c.drawOval(skia.Rect(240 - i * 90, 1330 - i * 24, 840 + i * 90, 1440 + i * 24), P(color=col('#ffffff', 190 - i * 50), stroke=8))
    dancer(c, 540, 860, 1.0, t, t * 11, t * 11)
    swirl(c, t, 540, 1000, 340, speed=560)


def d_train(c, t, s, u):
    stage(c, t)
    person(c, 540, 930, t, 1.0, expr='aha', prev='neutral', k=prog(s, 0.2, 0.25), shirt=SHIRT_B, hair=HAIR_B, skin=SKIN_B)
    tag(c, 'practice turns it down', 540, 340, age=s - 0.2, size=52)
    for i in range(3):
        h = 260 - i * 80
        k = ease_back(prog(s, 0.5 + 0.35 * i, 0.3), 2.0)
        if k > 0:
            c.drawRoundRect(skia.Rect(780 + i * 85, 690 - h * k, 850 + i * 85, 690), 18, 18, P(color=col('#ffd23f')))


def cup(c, t, x, y, spin):
    shaded(c, path(('M', x - 320, y), ('L', x - 260, y + 440), ('Q', x, y + 520, x + 260, y + 440), ('L', x + 320, y), ('Z',)),
           '#ffffff', '#dfe6f6', '#8a94b8', depth=36)
    stroke(c, path(('M', x + 300, y + 90), ('C', x + 480, y + 90, x + 470, y + 330, x + 270, y + 320)), '#dfe6f6', 56)
    top = oval(x, y, 320, 96)
    c.drawPath(top, P(color=col('#ffffff')))
    tea = oval(x, y + 4, 288, 80)
    c.drawPath(tea, radial(x, y, 300, ['#e8a050', '#a8602c', '#6a3414']))
    c.save(); c.clipPath(tea, doAntiAlias=True)
    for i in range(3):
        r = 250 - i * 75
        c.drawArc(skia.Rect(x - r, y - r * 0.28, x + r, y + r * 0.28), (t * spin + i * 130) % 360, 130, False, P(color=col('#ffe0b0', 210), stroke=14))
    for i in range(6):
        a = t * spin / 57 + i
        c.drawCircle(x + math.cos(a) * (90 + i * 26), y + math.sin(a) * (24 + i * 7), 9, P(color=col('#fff0d0')))
    c.restore()


def d_cup(c, t, s, u):
    backdrop(c, '#ffb25e', '#8a2f55')
    c.drawRect(skia.Rect(-800, 1280, 1900, 2800), grad(0, 1280, 0, 1900, [col('#a86c40'), col('#5c361c')]))
    cup(c, t, 500, 820, 300)
    gesture(c, 'pinch', 840, 1000, (1250, 1800), s=1.1, rot=-70, mirror=True, shirt=SHIRT_A)
    tag(c, 'like stirred tea', 540, 480, age=s - 0.3, size=56)


def d_settle(c, t, s, u):
    b = 0.8 * max(0, 1 - ease_in_out(prog(s, 0.1, 1.4)))
    flap(c, t, bend=b, flow=500 * s * max(0.1, 1 - s * 0.7), signal=max(0, 1 - prog(s, 0.4, 1.0)))
    tag(c, 'fluid settles', 540, 380, age=s - 0.2, size=56, bg='#8dff9e')


def d_calm(c, t, s, u):
    playroom(c, t)
    chair(c, t, s, 'aha', 'worried')
    sparks(c, 540, 800, t, 320, 460)


def d_next(c, t, s, u):
    """Teaser: a foot with pins and needles."""
    backdrop(c, '#3a1248', '#140a2c')
    foot = path(('M', 420, 420), ('L', 640, 420), ('C', 640, 800, 620, 900, 700, 990), ('C', 830, 1070, 900, 1130, 870, 1210),
                ('C', 840, 1290, 600, 1270, 430, 1250), ('C', 330, 1230, 340, 1100, 420, 980), ('Z',))
    shaded(c, foot, '#ffd2ad', '#eba67c', '#a65f49', depth=40)
    rnd = random.Random(11)
    for i in range(16):
        x, y = rnd.uniform(400, 860), rnd.uniform(880, 1240)
        sparks(c, x, y, t * 1.3 + i, 10, 60, n=6, w=7)
    pop_text(c, 'bzzz', 830, 720, s - 0.2, 120)


SHOTS = [
    dict(at=(0, 0, 0), bg='sky', draw=d_spin, cam=((540, 1000, 1.12), (540, 960, 1.22)), rot=(-7, 5)),
    dict(at=(0, 0, 0.32), bg='sky', draw=d_stop, cam=((540, 940, 1.0), (540, 920, 1.12)), shake=0.95),
    dict(at=(0, 0, 0.68), bg='tissue', draw=d_head, cam=((540, 880, 0.98), (540, 870, 1.12))),
    dict(at=(0, 1, 0), bg='sky', draw=d_room, cam=((580, 880, 1.15), (560, 900, 1.0)), rot=(6, -2)),
    dict(at=(1, 0, 0), bg='room', draw=d_ear_zoom, cam=((560, 920, 1.0), (720, 950, 1.45))),
    dict(at=(1, 0, 0.55), bg='tissue', draw=d_loops, cam=((540, 920, 0.92), (540, 900, 1.08))),
    dict(at=(1, 1, 0), bg='teal', draw=d_motion, cam=((540, 860, 1.0), (540, 880, 1.12))),
    dict(at=(1, 1, 0.35), bg='tissue', draw=d_each, cam=((540, 920, 1.05), (540, 900, 1.2)), rot=(-3, 3)),
    dict(at=(2, 0, 0), bg='void', draw=d_lag, cam=((540, 940, 0.95), (540, 960, 1.1))),
    dict(at=(2, 0, 0.3), bg='teal', draw=d_motion, cam=((540, 900, 1.35), (540, 900, 1.5)), rot=(-5, 3)),
    dict(at=(2, 0, 0.55), bg='void', draw=d_hairs, cam=((440, 1100, 1.5), (420, 1120, 1.75)), rot=(-4, 2)),
    dict(at=(2, 1, 0), bg='sky', draw=d_brain, cam=((540, 900, 1.0), (540, 900, 1.14))),
    dict(at=(3, 0, 0), bg='sky', draw=d_keep, cam=((540, 940, 1.05), (540, 940, 1.2)), rot=(5, -6)),
    dict(at=(3, 0, 0.5), bg='void', draw=d_catch, cam=((540, 920, 0.95), (540, 940, 1.1))),
    dict(at=(4, 0, 0), bg='sky', draw=d_brake, cam=((540, 920, 1.0), (540, 920, 1.18)), shake=0.35),
    dict(at=(4, 0, 0.55), bg='void', draw=d_flows, cam=((540, 940, 1.0), (580, 940, 1.14)), shake=0.45),
    dict(at=(4, 1, 0), bg='void', draw=d_back, cam=((640, 940, 1.4), (680, 920, 1.65)), rot=(5, -2)),
    dict(at=(4, 1, 0.5), bg='sky', draw=d_false, cam=((540, 880, 1.0), (540, 900, 1.14))),
    dict(at=(5, 0, 0), bg='warm', draw=d_eyes, cam=((540, 900, 0.95), (540, 900, 1.08))),
    dict(at=(5, 0, 0.35), bg='rust', draw=d_eye_close, cam=((310, 900, 1.9), (330, 900, 2.15)), rot=(-4, 2)),
    dict(at=(5, 0, 0.6), bg='sky', draw=d_slide, cam=((540, 880, 1.05), (540, 880, 1.2))),
    dict(at=(6, 0, 0), bg='void', draw=d_spot, cam=((540, 900, 0.95), (560, 880, 1.08))),
    dict(at=(6, 0, 0.55), bg='void', draw=d_whip, cam=((540, 820, 1.05), (540, 840, 1.2))),
    dict(at=(6, 1, 0), bg='sky', draw=d_skater, cam=((540, 940, 0.98), (540, 900, 1.14))),
    dict(at=(6, 1, 0.5), bg='room', draw=d_train, cam=((560, 840, 1.0), (560, 850, 1.14))),
    dict(at=(6, 1, 0.8), bg='tissue', draw=d_loops, cam=((540, 900, 1.3), (540, 900, 1.5)), rot=(4, -3)),
    dict(at=(7, 0, 0), bg='warm', draw=d_cup, cam=((540, 920, 0.98), (500, 880, 1.16))),
    dict(at=(7, 0, 0.4), bg='void', draw=d_settle, cam=((540, 940, 1.15), (540, 940, 1.0))),
    dict(at=(7, 0, 0.75), bg='sky', draw=d_calm, cam=((540, 880, 1.05), (540, 860, 1.22))),
    dict(at=(7, 1, 0), bg='tissue', draw=d_next, cam=((560, 940, 1.0), (620, 1020, 1.2))),
    dict(at=(7, 2, 0), bg='sky', draw=d_spin, cam=((540, 960, 1.0), (540, 960, 1.14)), rot=(4, -4)),
]

frame = make_frame(SHOTS, ['Why does spinning', 'make you DIZZY?'], hook_fill='#1f8a5a')

EPISODE = dict(
    title='Why do we get dizzy after spinning?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('You stopped spinning. But part of your head is still going round.',
                     'You STOPPED,|but part of you|is still TURNING.'),
                    ('That is why the room keeps moving.', 'So the room|keeps MOVING.')],
           S((None, 0, 'pop'), (0, 1.4, 'boing'), (1, 0.0, 'click')), lead=0.1),
        sc('loops', [('Deep in each ear sit three tiny loops filled with fluid.', 'Deep in each EAR:|three tiny LOOPS|full of fluid.'),
                     ('They are your motion sensor, each one catching a different kind of turn.',
                      'Your MOTION sensor,|one for each|kind of turn.')],
           S((0, 1.8, 'pop'), (1, 1.3, 'click'), (1, 2.1, 'click'))),
        sc('bend', [('When your head turns, the fluid lags behind and bends a soft flap with tiny hairs.',
                     'Head turns, fluid|LAGS and bends|tiny HAIRS.'),
                    ('The hairs tell your brain: we are turning.', 'They tell your brain:|we are TURNING.')],
           S((0, 1.0, 'pop'), (1, 0.6, 'sparkle'))),
        sc('catch', [('Keep spinning, and the fluid catches up, so that signal fades.', 'Keep spinning:|fluid CATCHES up,|signal FADES.')],
           S((0, 2.4, 'click'))),
        sc('stop', [('Then you stop suddenly, but the fluid keeps flowing.', 'Then you STOP,|but the fluid|keeps FLOWING.'),
                    ('The hairs bend the other way, so your brain thinks you are spinning backwards.',
                     'Hairs bend BACK:|brain thinks you spin|the OTHER way.')],
           S((0, 0.4, 'pop'), (0, 2.0, 'ding'), (1, 1.6, 'boing')), tail=0.7, signature=True),
        sc('eyes', [('Your eyes follow that false signal, drifting and snapping back, so the world seems to slide.',
                     'Your EYES follow:|drift, SNAP back.|The world|seems to SLIDE.')],
           S((0, 0.4, 'click'), (0, 3.0, 'pop'))),
        sc('dancers', [('Dancers use a trick called spotting: eyes on one point, then whip the head around.',
                        'Dancers use SPOTTING:|eyes on one point,|then WHIP the head.'),
                       ('Figure skaters mostly train, until their brain learns to turn the signal down.',
                        'SKATERS train their|brain to turn|it DOWN.')],
           S((0, 1.6, 'pop'), (0, 3.4, 'click'), (1, 2.4, 'sparkle'))),
        sc('outro', [('So give it a moment. Like tea after stirring, the fluid settles, and the room stands still.',
                      'Give it a MOMENT:|like stirred TEA,|the fluid settles.'),
                     ('Next: why your foot falls asleep.', 'Next: why your|FOOT falls asleep.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 1.6, 'sparkle'), (1, 0.2, 'boing'), (2, 0.1, 'chime')), tail=1.0),
    ])
