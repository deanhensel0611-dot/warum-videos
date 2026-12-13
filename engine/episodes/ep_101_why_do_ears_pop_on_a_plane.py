"""Episode 101 (EN, general audience, look v2): Why do your ears pop on a plane?
Facts checked (Mayo Clinic "Airplane ear"; Popular Science "Why do your ears pop on a plane?"; UTHealth "Ears and
altitude"; Wikipedia "Barotrauma"):
- The air-filled middle ear sits behind the eardrum; the Eustachian tube (about the width of a pencil lead) connects
  it to the back of the throat.
- Changing cabin pressure creates a mismatch that bends the eardrum (muffled, painful). Swallowing or yawning opens
  the tube and equalises: the pop.
- Ascent: extra air in the middle ear usually leaks out by itself. Descent: air has to get back in.
- Help: swallow, yawn, chew gum; or pinch nose, close mouth and blow GENTLY. Colds make it harder; see a doctor if
  muffled hearing lasts more than a few days or it really hurts.

Treatment:
1. Candidates: (a) a balloon-like pocket in your head; (b) follow one plane descent; (c) drum skin experiment.
   Chosen (a) inside (b): the flight is the timeline.
2. Arc: descent, pain -> the pocket -> the drum bends -> the tiny tube (aha: it opens, POP) -> why landing is worse
   -> what helps -> colds -> relief at touchdown.
3. Benchmark: ear anatomy animations - learn clear layering; copy no drawings.
4. Signature shot: the eardrum bulging inward, then snapping flat as air rushes up the tube.
5. Camera: cabin medium, cut into the ear, close on the drum, tube follow, back to the face.
6. Not yesterday's film: cabin blue and evening sky instead of garden daylight.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font, airplane, cloud


def sky_scene(c, t, x, y, ang, s=1.5, speed=160):
    for i in range(7):
        cloud(c, (i * 260 - t * speed) % 1800 - 300, 380 + (i * 331) % 1100, 0.9 + (i % 3) * 0.5, 225)
    airplane(c, x, y, s, ang, t)


def cabin(c, t, win_y=1.0):
    c.drawRect(skia.Rect(-600, -600, 1700, 2700), grad(0, 0, 0, 1900, [col('#46608f'), col('#1b2442')]))
    for x in (-250, 260, 770, 1280):
        w = rrect(x - 150, 430, x + 150, 900, 140)
        shaded(c, rrect(x - 185, 395, x + 185, 935, 170), '#dfe6f6', '#aab4cc', '#5c6684', depth=30, shadow=False)
        c.save(); c.clipPath(w, doAntiAlias=True)
        c.drawPath(w, grad(0, 430, 0, 900, [col('#ff9a6b'), col('#6a5fb8')]))
        for i in range(3):
            cloud(c, (x + i * 170 - t * 120) % 460 + x - 230, 760 + i * 40 - 120 * (i == 1), 0.6, 200)
        c.restore()
    for x in (80, 1000):
        shaded(c, rrect(x - 210, 1000, x + 210, 2300, 110), '#5c78c8', '#2c4488', '#141f48', depth=40)
    shaded(c, rrect(330, 880, 750, 2300, 120), '#5c78c8', '#2c4488', '#141f48', depth=40)


def traveller(c, t, s, expr, prev='neutral', x=540, y=860, size=1.05, look=(0, 0)):
    person(c, x, y, t, size, expr=expr, prev=prev, k=prog(s, 0.1, 0.22), look=look, shirt=('#ffb45c', '#e0742c', '#8a3a10'))


def ear_cut(c, t, bulge=0.0, tube=0.0, mid_air=True, drum_glow=0.0):
    """Ear cross-section: outer ear and canal on the left, eardrum, middle ear, tube down to the throat.
    bulge > 0 pushes the eardrum inward (to the right); tube 0..1 opens the Eustachian tube."""
    head = rrect(150, 420, 1300, 1700, 260)
    shaded(c, head, '#ffd2ad', '#eba67c', '#a65f49', rim='#ffe4cc', depth=60)
    pinna = path(('M', 210, 610), ('C', -40, 560, -110, 900, 20, 1010), ('C', 90, 1070, 40, 1210, 170, 1240),
                 ('C', 280, 1250, 270, 1090, 250, 1020), ('L', 250, 700), ('Z',))
    shaded(c, pinna, '#ffcfae', '#e59a74', '#96503e', depth=34)
    stroke(c, path(('M', 170, 700), ('C', 40, 700, 20, 900, 130, 950)), '#a65f49', 22, 190)
    canal = path(('M', 130, 870), ('C', 240, 850, 380, 880, 560, 850), ('L', 560, 1040), ('C', 390, 1030, 260, 1050, 140, 1000), ('Z',))
    c.drawPath(canal, grad(130, 900, 560, 900, [col('#7a3248'), col('#3a1230')]))
    pocket = path(('M', 560, 800), ('C', 640, 740, 790, 760, 810, 860), ('C', 830, 990, 770, 1100, 660, 1100),
                  ('C', 600, 1100, 560, 1080, 560, 1040), ('L', 560, 850), ('Z',))
    c.drawPath(pocket, radial(680, 900, 240, ['#8fd8ff', '#2f6ab8', '#16306a']))
    # tube
    w = 14 + 46 * tube
    tp = path(('M', 700, 1070), ('C', 760, 1200, 840, 1300, 930, 1500))
    stroke(c, tp, '#8c3a4c', w + 44); stroke(c, tp, '#e87888', w + 26); stroke(c, tp, '#2a1840', max(6, w))
    if tube > 0.05: stroke(c, tp, '#6fd8ff', max(2, w - 12), int(230 * tube))
    throat = oval(960, 1590, 150, 120)
    c.drawPath(throat, radial(940, 1560, 200, ['#c84a6a', '#7a1f3c', '#3a0c20']))
    # ossicles + inner ear
    for a, b in (((590, 940), (660, 890)), ((660, 890), (720, 930)), ((720, 930), (792, 912))):
        ax = a[0] + (bulge * 45 if a[0] < 600 else 0)
        line(c, ax, a[1], b[0], b[1], '#8a7a60', 34); line(c, ax, a[1], b[0], b[1], '#fff2d8', 22)
    sp = skia.Path()
    for i in range(70):
        a = i / 70 * math.tau * 2.4; r = 92 * (1 - i / 84)
        x, y = 880 + math.cos(a + 2.6) * r, 900 + math.sin(a + 2.6) * r
        sp.moveTo(x, y) if i == 0 else sp.lineTo(x, y)
    stroke(c, sp, '#7a4aa0', 46); stroke(c, sp, '#c99af0', 30)
    # eardrum
    mid = 560 + 130 * bulge + math.sin(t * 9) * 4
    drum = path(('M', 558, 830), ('Q', mid, 945, 558, 1060))
    if drum_glow: stroke(c, drum, '#ff5c5c', 54, int(200 * drum_glow), 16)
    stroke(c, drum, '#a0506a', 28); stroke(c, drum, '#ffd9e0', 16)
    if mid_air:
        rnd = random.Random(3)
        for i in range(20):
            x, y = rnd.uniform(590, 760), rnd.uniform(820, 1060)
            x += math.sin(t * 3 + i) * 12; y += math.cos(t * 2.6 + i) * 12
            c.drawCircle(x, y, 10, P(color=col('#eaffff', 220)))


def press_dots(c, t, x0, x1, y0, y1, n, push=0.0, seed=6, hexcol='#ffd23f'):
    rnd = random.Random(seed)
    for i in range(n):
        x = x0 + (rnd.uniform(0, x1 - x0) + t * push) % (x1 - x0); y = rnd.uniform(y0, y1) + math.sin(t * 5 + i) * 10
        glow(c, x, y, 30, hexcol, 150); c.drawCircle(x, y, 11, P(color=col('#fffbe0')))


# ---------------- shots ----------------
def d_descent(c, t, s, u):
    sky_scene(c, t, 430 + 220 * u, 780 + 250 * u, 14)


def d_hurt(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'wince', 'neutral')
    for sg in (-1, 1):
        for i in range(3):
            v = (t * 1.3 + i / 3) % 1
            c.drawArc(skia.Rect(540 + sg * 215 - 40 - 120 * v, 880 - 40 - 120 * v, 540 + sg * 215 + 40 + 120 * v, 880 + 40 + 120 * v),
                      -50 if sg > 0 else 130, 100, False, P(color=col('#ff5c5c', int(230 * (1 - v))), stroke=16))


def d_why(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'thinking', 'wince', look=(0.6, -0.5))


def d_ear(c, t, s, u):
    ear_cut(c, t)


def d_pocket(c, t, s, u):
    ear_cut(c, t)
    p = path(('M', 560, 800), ('C', 640, 740, 790, 760, 810, 860), ('C', 830, 990, 770, 1100, 660, 1100), ('C', 600, 1100, 560, 1080, 560, 1040), ('Z',))
    highlight(c, p, t, s - 0.15, width=13)
    tag(c, 'air pocket', 640, 620, 690, 830, s - 0.3)
    tag(c, 'eardrum', 370, 720, 565, 880, s - 0.9)


def d_press(c, t, s, u):
    ear_cut(c, t, bulge=ease_in_out(prog(s, 0.4, 1.4)), drum_glow=prog(s, 1.0, 0.6))
    press_dots(c, t, 140, 530, 885, 1000, 7 + int(18 * prog(s, 0.0, 1.6)), push=150)


def d_bulge(c, t, s, u):
    """Signature close-up: the drum bends inward."""
    ear_cut(c, t, bulge=0.55 + 0.45 * ease_in_out(prog(s, 0.0, 1.0)), drum_glow=0.6 + 0.4 * math.sin(t * 8))
    press_dots(c, t, 320, 540, 870, 1020, 22, push=110)
    for y in (870, 945, 1020):
        flow_arrows(c, path(('M', 380, y), ('L', 600, y)), t, s, '#ffd23f', size=26, gap=80, speed=200)


def d_muffled(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'worried', 'neutral')
    for i in range(5):
        v = (s * 0.8 + i / 5) % 1
        x = lerp(1080, 790, v)
        stroke(c, path(('M', x, 800), ('Q', x - 46, 870, x, 940)), '#bfe4ff', 14, int(220 * (1 - v)))
    tag(c, 'muffled', 800, 640, age=s - 0.3)


def d_dive(c, t, s, u):
    c.drawRect(skia.Rect(-600, -600, 1700, 2700), grad(0, 0, 0, 1900, [col('#2fb8e0'), col('#06243f')]))
    for i in range(5):
        beam(c, 100 + i * 240 + math.sin(t + i) * 40, -100, math.pi / 2 + 0.15, 1500, 90, 60, '#dffaff')
    y = 900 + 140 * u
    person(c, 540, y, t, 0.9, expr='wince', prev='neutral', k=prog(s, 0.4, 0.3), shirt=('#3a4a70', '#1c2744', '#0a1020'))
    mask = rrect(380, y - 75, 700, y + 45, 60)
    c.drawPath(mask, P(color=col('#8fe8ff', 80))); stroke(c, mask, '#ffd23f', 22)
    for i in range(22):
        v = (t * 0.6 + i / 22) % 1
        c.drawCircle(760 + math.sin(t * 3 + i) * 30, y + 100 - 900 * v, 8 + (i % 4) * 5, P(color=col('#eaffff', 220), stroke=5))


def d_lift(c, t, s, u):
    c.drawRect(skia.Rect(-600, -600, 1700, 2700), P(color=col('#2a3050')))
    for i in range(12):
        y = (i * 260 + t * 900) % 3100 - 500
        line(c, -200, y, 1300, y, '#56628c', 30)
    shaded(c, rrect(150, 420, 930, 1700, 40), '#dfe6f6', '#9aa6c4', '#4a5474', depth=30)
    c.drawRect(skia.Rect(200, 500, 880, 1650), grad(0, 500, 0, 1650, [col('#ffe9b8'), col('#c89858')]))
    person(c, 540, 930, t, 0.85, expr='surprised', prev='neutral', k=prog(s, 0.15, 0.25))
    flow_arrows(c, path(('M', 1000, 1500), ('L', 1000, 500)), t, s, '#ffd23f', size=40, gap=130, speed=600)


def d_tube(c, t, s, u):
    ear_cut(c, t, bulge=0.8)
    hp = path(('M', 678, 1085), ('C', 738, 1210, 815, 1310, 900, 1510), ('L', 966, 1486), ('C', 880, 1290, 790, 1190, 726, 1055), ('Z',))
    highlight(c, hp, t, s - 0.2, width=12)
    tag(c, 'Eustachian tube', 490, 1270, 800, 1280, s - 0.4)


def d_pencil(c, t, s, u):
    """The tube is about as thin as a pencil lead."""
    c.save(); c.translate(540, 960); c.rotate(-32 + math.sin(t * 1.5) * 2); c.translate(-540, -960)
    shaded(c, rrect(-80, 870, 620, 1050, 20), '#ffe27a', '#ffc23c', '#a86a10', depth=34)
    wood = path(('M', 620, 870), ('L', 860, 938), ('L', 860, 982), ('L', 620, 1050), ('Z',))
    shaded(c, wood, '#ffdcb0', '#e8b078', '#8a5a30', depth=18, shadow=False)
    lead = path(('M', 860, 938), ('L', 960, 960), ('L', 860, 982), ('Z',))
    shaded(c, lead, '#8a92a8', '#3c4254', '#14182a', depth=8, shadow=False)
    c.restore()
    k = ease_back(prog(s, 0.3, 0.3), 2.0)
    if k > 0:
        hx, hy = 890, 735
        c.drawCircle(hx, hy, 130 * k, P(color=col('#ffffff'), stroke=14))
    tag(c, 'about a pencil lead wide', 450, 560, 800, 720, s - 0.4)


def d_swallow(c, t, s, u):
    cabin(c, t)
    expr, prev = ('yawn', 'neutral') if s < 1.6 else ('aha', 'yawn')
    person(c, 540, 860, t, 1.1, expr=expr, prev=prev, k=prog(s if s < 1.6 else s - 1.6, 0.1, 0.35), shirt=('#ffb45c', '#e0742c', '#8a3a10'))


def d_open(c, t, s, u):
    k = ease_back(prog(s, 0.35, 0.3), 2.0)
    ear_cut(c, t, bulge=max(0, 0.9 * (1 - k)), tube=clamp(k))
    if s > 0.45:
        flow_arrows(c, path(('M', 930, 1500), ('C', 840, 1300, 760, 1200, 690, 1040)), t, s - 0.45, '#eaffff', size=34, gap=90, speed=420)
    if 0.55 < s < 2.2:
        v = prog(s, 0.55, 0.8)
        for j in range(3):
            rr = 90 + 380 * v - j * 60
            if rr > 0: c.drawCircle(600, 945, rr, P(color=col('#ffffff', int(255 * (1 - v))), stroke=16 - j * 4))
        f = font(150); w = f.measureText('POP!')
        c.save(); c.translate(500, 640); c.scale(ease_back(prog(s, 0.55, 0.3), 2.4), ease_back(prog(s, 0.55, 0.3), 2.4)); c.rotate(-6)
        c.drawString('POP!', -w / 2, 0, f, P(color=col('#1b0a20'), stroke=28)); c.drawString('POP!', -w / 2, 0, f, P(color=col('#ffd93d')))
        c.restore()


def d_relief(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'aha', 'wince')
    for i in range(10):
        a = i / 10 * math.tau + t
        r = 330 + 60 * ((s * 1.5 + i / 10) % 1)
        x, y = 540 + math.cos(a) * r, 850 + math.sin(a) * r * 0.8
        line(c, x - 18, y, x + 18, y, '#fff6b0', 8); line(c, x, y - 18, x, y + 18, '#fff6b0', 8)


def d_up(c, t, s, u):
    sky_scene(c, t, 420 + 220 * u, 1100 - 330 * u, -16)
    tag(c, 'going UP', 540, 520, age=s - 0.2, size=56)


def d_leak(c, t, s, u):
    ear_cut(c, t, bulge=-0.45 * (1 - (s * 0.7) % 1), tube=0.55)
    flow_arrows(c, path(('M', 690, 1040), ('C', 760, 1200, 840, 1300, 930, 1500)), t, s, '#eaffff', size=34, gap=90, speed=300)
    tag(c, 'extra air leaks OUT', 520, 600, 690, 880, s - 0.3)


def d_down(c, t, s, u):
    sky_scene(c, t, 420 + 220 * u, 700 + 330 * u, 16)
    tag(c, 'going DOWN', 540, 520, age=s - 0.2, size=56)


def d_stuck(c, t, s, u):
    ear_cut(c, t, bulge=0.9, drum_glow=0.6)
    k = ease_back(prog(s, 0.5, 0.3), 2.0)
    if k > 0:
        c.save(); c.translate(800, 1250); c.scale(k, k)
        for sg in (-1, 1):
            line(c, -80, -80 * sg, 80, 80 * sg, '#2a0a18', 58); line(c, -80, -80 * sg, 80, 80 * sg, '#ff3d6e', 38)
        c.restore()
    tag(c, 'air must get back IN', 520, 600, 660, 900, s - 0.2)


def d_gum(c, t, s, u):
    cabin(c, t)
    chew = 'aha' if (s * 2.6) % 1 < 0.5 else 'neutral'
    person(c, 540, 860, t, 1.05, expr=chew, prev='neutral', k=1.0, shirt=('#ffb45c', '#e0742c', '#8a3a10'))
    for i, (x, y) in enumerate(((210, 640), (870, 700))):
        c.save(); c.translate(x, y + math.sin(t * 3 + i) * 16); c.rotate(20 * (-1) ** i)
        shaded(c, rrect(-90, -52, 90, 52, 40), '#d8fff0', '#7ee0b0', '#2a8a68', depth=20)
        c.restore()
    tag(c, 'chew  ·  swallow  ·  yawn', 540, 500, age=s - 0.3)


def d_blow(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'thinking', 'neutral')
    # pinching fingers on the nose
    for sg in (-1, 1):
        f = rrect(540 + sg * 30 - 22 + (0 if sg < 0 else 0), 915, 540 + sg * 30 + 22 + sg * 0, 955, 20)
        f = union(f, path(('M', 540 + sg * 40, 920), ('L', 540 + sg * 330, 1180), ('L', 540 + sg * 250, 1260), ('L', 540 + sg * 20, 955), ('Z',)))
        shaded(c, f, '#ffd2ad', '#eba67c', '#a65f49', depth=16, shadow=False)
    tag(c, 'pinch nose, mouth closed', 540, 480, age=s - 0.2)
    tag(c, 'blow GENTLY', 540, 580, age=s - 1.2, bg='#ffd23f')


def d_cold(c, t, s, u):
    ear_cut(c, t, bulge=0.85, drum_glow=0.5)
    k = ease_in_out(prog(s, 0.2, 1.2))
    tp = path(('M', 700, 1070), ('C', 760, 1200, 840, 1300, 930, 1500))
    stroke(c, tp, '#e8483c', 60 + 36 * k, int(235 * k))
    glow(c, 820, 1280, 220, '#ff5040', int(150 * k))
    tag(c, 'swollen tube', 500, 1280, 790, 1260, s - 0.6)


def d_doctor(c, t, s, u):
    cabin(c, t)
    traveller(c, t, s, 'worried', 'neutral')
    c.save(); c.translate(540, 500); k = ease_back(prog(s, 0.2, 0.3), 2.0); c.scale(k, k)
    shaded(c, rrect(-150, -120, 150, 120, 40), '#ffffff', '#eef2ff', '#aab4d8', depth=20)
    c.drawRoundRect(skia.Rect(-28, -80, 28, 80), 10, 10, P(color=col('#ff3d5e')))
    c.drawRoundRect(skia.Rect(-80, -28, 80, 28), 10, 10, P(color=col('#ff3d5e')))
    c.restore()
    tag(c, 'hurts for days? see a doctor', 540, 690, age=s - 0.5)


def d_land(c, t, s, u):
    c.drawRect(skia.Rect(-500, 1220, 1600, 2600), grad(0, 1220, 0, 1900, [col('#4a5070'), col('#141828')]))
    for i in range(8):
        x = (i * 300 - t * 700) % 2000 - 400
        line(c, x, 1340, x + 150, 1340, '#ffe27a', 18)
    airplane(c, 540, min(1120, 850 + 380 * prog(s, 0.0, 1.2)), 1.7, 6 * (1 - prog(s, 0.9, 0.5)), t)


def d_next(c, t, s, u):
    """Teaser: a voice bouncing back from a phone."""
    traveller(c, t, s, 'surprised', 'neutral', x=400, y=880, size=0.9, look=(0.9, 0.2))
    shaded(c, rrect(760, 660, 1000, 1140, 44), '#5a6288', '#262b48', '#0c0e1c', depth=22)
    c.drawRoundRect(skia.Rect(780, 700, 980, 1100), 22, 22, P(color=col('#2f9bff')))
    for i in range(9):
        h = 30 + 120 * abs(math.sin(t * 7 + i * 0.9))
        line(c, 796 + i * 21, 900 - h / 2, 796 + i * 21, 900 + h / 2, '#ffffff', 11)


SHOTS = [
    dict(at=(0, 0, 0), bg='dusk', draw=d_descent, cam=((540, 900, 1.15), (560, 960, 1.0))),
    dict(at=(0, 0, 0.55), bg='cabin', draw=d_hurt, cam=((540, 900, 1.0), (540, 870, 1.2)), shake=0.1),
    dict(at=(0, 1, 0), bg='cabin', draw=d_why, cam=((540, 860, 1.3), (540, 860, 1.14)), rot=(-4, 2)),
    dict(at=(1, 0, 0), bg='tissue', draw=d_ear, cam=((500, 940, 0.82), (600, 950, 1.0))),
    dict(at=(1, 0, 0.5), bg='void', draw=d_pocket, cam=((620, 880, 1.25), (640, 890, 1.45))),
    dict(at=(1, 1, 0), bg='tissue', draw=d_press, cam=((500, 920, 1.1), (540, 940, 1.3))),
    dict(at=(1, 1, 0.55), bg='void', draw=d_bulge, cam=((560, 945, 1.9), (590, 945, 2.3)), rot=(-4, 2), shake=1.0),
    dict(at=(2, 0, 0), bg='cabin', draw=d_muffled, cam=((560, 900, 1.05), (600, 880, 1.2))),
    dict(at=(2, 0, 0.5), bg='void', draw=d_bulge, cam=((620, 945, 1.35), (600, 945, 1.6)), rot=(5, -1)),
    dict(at=(2, 1, 0), bg='teal', draw=d_dive, cam=((540, 940, 1.0), (540, 920, 1.14))),
    dict(at=(2, 1, 0.5), bg='steel', draw=d_lift, cam=((540, 960, 1.08), (540, 940, 0.96))),
    dict(at=(3, 0, 0), bg='tissue', draw=d_tube, cam=((620, 1150, 1.0), (720, 1260, 1.25))),
    dict(at=(3, 0, 0.55), bg='steel', draw=d_pencil, cam=((580, 880, 1.0), (640, 850, 1.14))),
    dict(at=(3, 1, 0), bg='cabin', draw=d_swallow, cam=((540, 900, 1.05), (540, 880, 1.22))),
    dict(at=(3, 1, 0.55), bg='void', draw=d_open, cam=((600, 1000, 1.05), (620, 940, 1.2)), shake=0.55),
    dict(at=(3, 1, 0.9), bg='dusk', draw=d_relief, cam=((540, 880, 1.2), (540, 880, 1.02))),
    dict(at=(4, 0, 0), bg='sky', draw=d_up, cam=((540, 940, 1.0), (560, 900, 1.12))),
    dict(at=(4, 0, 0.45), bg='tissue', draw=d_leak, cam=((640, 1020, 1.05), (680, 1040, 1.2))),
    dict(at=(4, 1, 0), bg='dusk', draw=d_down, cam=((540, 920, 1.0), (560, 960, 1.14))),
    dict(at=(4, 1, 0.45), bg='void', draw=d_stuck, cam=((600, 980, 1.05), (650, 1000, 1.22))),
    dict(at=(5, 0, 0), bg='cabin', draw=d_gum, cam=((540, 900, 0.98), (540, 880, 1.14))),
    dict(at=(5, 0, 0.55), bg='warm', draw=d_swallow, cam=((540, 930, 1.55), (540, 920, 1.75)), rot=(4, -2)),
    dict(at=(5, 1, 0), bg='cabin', draw=d_blow, cam=((540, 900, 1.0), (540, 900, 1.12))),
    dict(at=(6, 0, 0), bg='tissue', draw=d_cold, cam=((620, 1100, 1.0), (700, 1200, 1.25))),
    dict(at=(6, 0, 0.5), bg='cabin', draw=d_doctor, cam=((540, 880, 1.1), (540, 860, 0.98))),
    dict(at=(7, 0, 0), bg='dusk', draw=d_land, cam=((540, 1050, 0.95), (540, 1100, 1.15)), shake=1.1),
    dict(at=(7, 0, 0.5), bg='cabin', draw=d_relief, cam=((540, 860, 1.05), (540, 850, 1.3))),
    dict(at=(7, 1, 0), bg='room', draw=d_next, cam=((540, 900, 1.0), (600, 900, 1.14))),
    dict(at=(7, 2, 0), bg='dusk', draw=d_descent, cam=((540, 940, 0.95), (540, 960, 1.15))),
]

frame = make_frame(SHOTS, ['Why do your ears', 'POP?'], hook_fill='#d8385f')


def S(*items):
    def fn(D, cues):
        return [((0.05 if li is None else cues[li]['start'] + off), k) for li, off, k in items]
    return fn


def sc(name, lines, sfx, tail=0.45, **kw):
    return dict(name=name, draw=None, lines=lines, sfx_fn=sfx, tail=tail, **kw)


EPISODE = dict(
    title='Why do your ears pop on a plane?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('There is a pocket of air inside your head, and flying squeezes it.', 'A pocket of AIR|inside your head,|and flying SQUEEZES it.'),
                    ('So why do your ears pop?', 'So why do ears|POP?')],
           S((None, 0, 'whoosh'), (0, 2.2, 'boing'), (1, 0.0, 'whoosh')), lead=0.1, ambience='wind'),
        sc('pocket', [('Behind each eardrum sits a small space filled with air.', 'Behind each EARDRUM:|a space full|of AIR.'),
                      ('As the plane descends, cabin pressure rises and pushes on the drum.', 'Landing: cabin|pressure RISES|and pushes IN.')],
           S((None, 0, 'whoosh'), (0, 1.9, 'pop'), (1, 0.0, 'whoosh'), (1, 2.4, 'click'))),
        sc('drum', [('The eardrum gets stretched, so sounds go dull and it can hurt.', 'The drum STRETCHES:|sounds go dull,|it can HURT.'),
                    ('Divers and even fast elevators can cause the same thing.', 'DIVERS and fast|ELEVATORS can|do it too.')],
           S((None, 0, 'whoosh'), (0, 2.0, 'whoosh'), (1, 0.0, 'whoosh'), (1, 1.4, 'whoosh'))),
        sc('aha', [('The fix is a tube to your throat, about as thin as a pencil lead.', 'The fix: a TUBE|to your throat,|thin as PENCIL lead.'),
                   ('Swallow or yawn, it opens, air slips through, and pop!', 'Swallow or YAWN:|it opens, and|POP!')],
           S((None, 0, 'whoosh'), (0, 2.2, 'pop'), (1, 0.0, 'whoosh'), (1, 2.0, 'ding'), (1, 2.9, 'sparkle')), tail=0.8, signature=True),
        sc('descent', [('On the way up, extra air usually leaks out by itself.', 'Going UP, air|leaks out|by ITSELF.'),
                       ('On the way down, the tube has to open to let air back in.', 'Going DOWN, it must|OPEN to let|air back IN.')],
           S((None, 0, 'whoosh'), (0, 1.5, 'whoosh'), (1, 0.0, 'whoosh'), (1, 2.2, 'boing'))),
        sc('help', [('So chew gum, swallow, or yawn while you land.', 'CHEW gum,|swallow or yawn|while you LAND.'),
                    ('Or pinch your nose, close your mouth, and blow very gently.', 'Or pinch your NOSE|and blow very|GENTLY.')],
           S((None, 0, 'whoosh'), (0, 1.8, 'whoosh'), (1, 0.0, 'pop'))),
        sc('cold', [('A cold can swell the tube shut. If pain or muffled hearing lasts for days, see a doctor.', 'A COLD can swell|the tube SHUT.|Lasting for days?|See a DOCTOR.')],
           S((None, 0, 'whoosh'), (0, 2.6, 'whoosh'), (0, 3.2, 'pop'))),
        sc('outro', [('So that pop is your ear evening out the pressure.', 'That POP is your|ear EVENING OUT|the pressure.'),
                     ('Next: why your voice sounds strange in recordings.', 'Next: why your VOICE|sounds strange.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((None, 0, 'whoosh'), (0, 1.8, 'sparkle'), (1, 0.0, 'whoosh'), (2, 0.1, 'chime')), tail=1.2),
    ])
