"""Episode 103 (EN, general audience, look v2): Why does your stomach growl?
Facts checked (Harvard Health "Stomach growling and other digestive noise"; Colorado State VIVO "Migrating motor
complex"; food muffling: Scientific American "Why does your stomach growl"):
- Noise = gas and liquid pushed along by muscular contractions (peristalsis) of stomach and intestines.
- Between meals the migrating motor complex recurs about every 1.5-2 hours and does "housekeeping", sweeping
  leftovers along; eating stops it. It is a cause of hunger-time growling.
- A noisy belly does not necessarily mean hunger; loud noises with pain or swelling need a doctor.

Treatment:
1. Candidates: (a) x-ray your belly in a quiet meeting; (b) night cleaning crew; (c) squeeze-bottle analogy.
   Chosen (a) with (b) as the analogy.
2. Arc: embarrassing growl -> one long tube -> squeeze waves -> gas + liquid gurgle -> cleaning wave (aha) ->
   every 90-120 min -> a bite stops it -> meals gurgle too -> back to the quiet room.
3. Benchmark: digestion animations - learn one tube, one wave; copy no drawings.
4. Signature shot: inside the tube, a squeeze ring travels and drives bubbles and leftovers ahead of it.
5. Camera: medium on person, push into the belly, inside the tube, clock, back out.
6. Not yesterday's film: warm pink interior and a meeting table.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import path, oval, rrect, union, line, stroke, radial
from props_body import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font

# small intestine: a serpentine coil
def _coil():
    p = skia.Path(); p.moveTo(690, 960)
    p.cubicTo(760, 1080, 380, 1010, 390, 1110)
    p.cubicTo(400, 1210, 720, 1080, 720, 1190)
    p.cubicTo(720, 1290, 380, 1180, 390, 1290)
    p.cubicTo(400, 1380, 640, 1300, 650, 1390)
    return p


COIL = _coil()
STOMACH = path(('M', 500, 560), ('C', 500, 660, 540, 690, 610, 670), ('C', 760, 640, 830, 800, 760, 900),
               ('C', 720, 960, 640, 1000, 560, 960), ('C', 530, 945, 560, 900, 590, 890), ('C', 660, 870, 660, 800, 590, 790),
               ('C', 500, 780, 440, 700, 440, 560), ('Z',))


def along(pathobj, u):
    m = skia.PathMeasure(pathobj, False)
    pos, tan = m.getPosTan(clamp(u) * m.getLength())
    return pos.x(), pos.y()


def torso(c, t, wave=0.0, glowk=0.0, speed=0.35):
    """Person's middle as a cut-away: oesophagus, stomach, small intestine."""
    body = path(('M', 260, 250), ('C', 240, 700, 300, 900, 260, 1150), ('C', 220, 1400, 240, 1700, 250, 2100),
                ('L', 830, 2100), ('C', 840, 1700, 860, 1400, 820, 1150), ('C', 780, 900, 840, 700, 820, 250), ('Z',))
    shaded(c, body, '#ffd2ad', '#eba67c', '#a65f49', rim='#ffe4cc', depth=60)
    c.drawPath(oval(540, 1000, 250, 520), P(color=col('#7a2c48', 110), blur=40))
    line(c, 470, 200, 470, 590, '#b8506a', 70); line(c, 470, 200, 470, 590, '#ffb0c0', 46)
    shaded(c, STOMACH, '#ffb0b8', '#e0687c', '#8a2a48', depth=36)
    stroke(c, COIL, '#8a2a48', 118); stroke(c, COIL, '#f08c9c', 98); stroke(c, COIL, '#ffc0c4', 30, 150)
    if wave:
        for i in range(2):
            u = (t * speed + i / 2) % 1
            x, y = along(COIL, u)
            glow(c, x, y, 120, '#ffd23f', int(220 * wave))
            c.drawCircle(x, y, 40, P(color=col('#8a2a48', int(255 * wave)), stroke=26))
    for i in range(9):
        x, y = along(COIL, (t * 0.12 + i / 9) % 1)
        c.drawCircle(x, y, 15, P(color=col('#eaffff', 220), stroke=5))
    if glowk:
        highlight(c, STOMACH, t, glowk, hexcol='#8dff9e', width=11, fill=30)


def tube_in(c, t, s, squeeze=1.0, food=1.0, speed=330, clear=False):
    """Inside the gut: two muscle walls, a squeeze ring moving right, content pushed ahead of it."""
    xs = (t * speed) % 850 + 60
    rings = (xs - 850, xs, xs + 850)

    def pinch_at(x):
        return sum(math.exp(-((x - r) / 150) ** 2) for r in rings) * 215 * squeeze

    def wall(sign):
        p = skia.Path()
        p.moveTo(-400, 960 + sign * 900)
        for i in range(0, 91):
            x = -400 + i * 21
            pinch = pinch_at(x)
            y = 960 + sign * (320 - pinch + math.sin(x * 0.028 - t * 3) * 14)
            p.lineTo(x, y)
        p.lineTo(1490, 960 + sign * 900); p.close()
        return p

    c.drawRect(skia.Rect(-600, 500, 1700, 1420), grad(0, 600, 0, 1320, [col('#5a1c38'), col('#8a3050'), col('#5a1c38')], [0, 0.5, 1]))
    rnd = random.Random(7)
    for i in range(34):
        x = xs + 110 + rnd.uniform(0, 520) - (850 if i % 3 == 0 else 0); by = rnd.uniform(790, 1140)
        r = rnd.uniform(16, 46)
        if i % 2:
            c.drawCircle(x, by + math.sin(t * 6 + i) * 18, r, P(color=col('#eaffff', 70)))
            c.drawCircle(x, by + math.sin(t * 6 + i) * 18, r, P(color=col('#eaffff', 230), stroke=6))
        elif food:
            chunk = oval(x, by + math.cos(t * 5 + i) * 14, r, r * 0.7)
            shaded(c, chunk, '#e8c070', '#b88438', '#6a4414', depth=8, shadow=False)
    for sign in (-1, 1):
        w = wall(sign)
        shaded(c, w, '#ffb0b8', '#e0687c', '#8a2a48', depth=44, ly=-sign, shadow=False)
        stroke(c, w, '#ffd8d8', 8, 130)
        for i in range(18):
            x = -300 + i * 105
            pinch = pinch_at(x)
            line(c, x, 960 + sign * (370 - pinch), x + 30, 960 + sign * (520 - pinch), '#a83c58', 14, 150)


def table(c, t):
    backdrop(c, '#31456e', '#141a30')
    for i in range(3):
        shaded(c, rrect(60 + i * 360, 420, 320 + i * 360, 780, 24), '#9fd0ff', '#5f8ac8', '#2a4070', depth=14)


def desk(c):
    shaded(c, rrect(-200, 1330, 1280, 2300, 40), '#d8a070', '#a86c40', '#5c361c', depth=34)


def meet(c, t, s, e1='neutral', p1='neutral', others=True):
    table(c, t)
    if others:
        person(c, 180, 1000, t + 2, 0.55, expr='surprised' if s > 0.6 else 'neutral', prev='neutral', k=prog(s, 0.6, 0.2), shirt=SHIRT_B, hair=HAIR_B, look=(0.9, 0.2))
        person(c, 910, 1010, t + 1, 0.55, expr='neutral', shirt=SHIRT_A, hair=HAIR_C, skin=SKIN_B, look=(-0.9, 0.2))
    person(c, 540, 900, t, 0.92, expr=e1, prev=p1, k=prog(s, 0.15, 0.25), shirt=SHIRT_C)
    desk(c)


def growl(c, x, y, t, age, text='GRRROWL', size=130):
    for i in range(3):
        v = (t * 1.5 + i / 3) % 1
        c.drawCircle(x, y, 80 + 220 * v, P(color=col('#ffd23f', int(230 * (1 - v))), stroke=14))
    pop_text(c, text, x + math.sin(t * 45) * 6, y + 30, age, size)


# ---------------- shots ----------------
def d_open(c, t, s, u):
    torso(c, t, wave=1.0, speed=0.5)
    gesture(c, 'open', 420 + math.sin(t * 3) * 10, 850, (20, 1900), s=1.35, rot=58, shirt=SHIRT_C)
    growl(c, 620, 1120, t, s + 0.2)


def d_meet(c, t, s, u):
    meet(c, t, s, 'wince')
    growl(c, 540, 1280, t, s - 0.05, size=110)


def d_notjust(c, t, s, u):
    torso(c, t, wave=1.0)
    tag(c, 'stomach', 820, 620, 700, 760, s - 0.3)
    tag(c, 'intestines too', 790, 1450 - 180, 660, 1180, s - 0.7)


def d_so(c, t, s, u):
    meet(c, t, s, 'thinking', 'wince', others=False)
    pop_text(c, '?', 860, 640, s - 0.1, 260)


def d_longtube(c, t, s, u):
    torso(c, t)
    p = path(('M', 470, 250), ('L', 470, 600), ('C', 640, 700, 760, 760, 690, 960))
    flow_arrows(c, p, t, s, '#ffd23f', size=34, gap=80, speed=300)
    flow_arrows(c, COIL, t, s - 0.8, '#ffd23f', size=34, gap=90, speed=300)
    tag(c, 'one long muscle tube', 540, 420, age=s - 0.3, size=52)


def d_squeeze(c, t, s, u):
    tube_in(c, t, s)
    for y in (560, 1360):
        flow_arrows(c, path(('M', 150, y), ('L', 930, y)), t, s, '#ffd23f', size=40, gap=130, speed=330)
    tag(c, 'squeeze waves', 540, 440, age=s - 0.3, size=54)


def d_move(c, t, s, u):
    tube_in(c, t + 2.0, s, speed=420)


def d_bottle_warm(c, t, s, u):
    d_bottle(c, t, s, u, pal=('#ffc25e', '#b03a50'))


def d_bottle(c, t, s, u, pal=('#2fb8e0', '#0a3a5c')):
    backdrop(c, *pal)
    sq = 0.5 + 0.5 * math.sin(t * 7)
    body = path(('M', 450, 420), ('L', 630, 420), ('L', 630, 560), ('C', 760, 640, 750, 760, 720 - 70 * sq, 960),
                ('C', 690 - 70 * sq, 1150, 780, 1250, 740, 1420), ('L', 340, 1420), ('C', 300, 1250, 390 + 70 * sq, 1150, 360 + 70 * sq, 960),
                ('C', 330 + 70 * sq, 760, 320, 640, 450, 560), ('Z',))
    c.drawPath(body, P(color=col('#dffaff', 70)))
    c.save(); c.clipPath(body, doAntiAlias=True)
    lvl = 1000 + math.sin(t * 6) * 30
    c.drawPath(path(('M', 200, lvl), ('Q', 420, lvl - 70 * math.sin(t * 9), 560, lvl), ('Q', 700, lvl + 70 * math.sin(t * 9), 900, lvl),
                    ('L', 900, 1500), ('L', 200, 1500), ('Z',)), grad(0, lvl, 0, 1420, [col('#8fe8ff'), col('#2f6ab8')]))
    bubbles(c, t, 360, 720, 700, 1380, n=16, speed=120)
    c.restore()
    stroke(c, body, '#eaffff', 16)
    shaded(c, rrect(440, 360, 640, 430, 18), '#ff7a8c', '#e0405c', '#8a1a30', depth=12)
    gesture(c, 'fist', 330 + 90 * sq, 980, (-120, 1750), s=1.35, rot=70, shirt=SHIRT_C)
    gesture(c, 'fist', 750 - 90 * sq, 980, (1200, 1750), s=1.35, rot=-70, mirror=True, shirt=SHIRT_C)
    pop_text(c, 'glug!', 660, 660, s - 0.4, 110, fillc='#ffffff', rot=8)


def d_gurgle(c, t, s, u):
    torso(c, t, wave=1.0, speed=0.8)
    for i, (x, y) in enumerate(((300, 1000), (780, 1180), (330, 1330))):
        pop_text(c, ('blub', 'glug', 'gurr')[i], x, y, s - 0.25 - 0.4 * i, 90, rot=(-8, 6, -4)[i])


def d_hours(c, t, s, u):
    backdrop(c, '#20406e', '#7a3b63')
    clock(c, 540, 880, 320, 12 + 3 * ease_in_out(prog(s, 0.0, 1.8)) + t * 0.02)
    shaded(c, oval(300, 1215, 190, 70), '#ffffff', '#dfe6f6', '#8a94b8', depth=16)
    for i in range(12):
        c.drawCircle(220 + i * 15 + math.sin(i * 7) * 30, 1210 + math.cos(i * 5) * 24, 7, P(color=col('#b88438')))
    tag(c, 'hours after a meal', 540, 440, age=s - 0.2, size=52)


def d_clean(c, t, s, u):
    """Signature shot: the cleaning wave sweeps the tube."""
    tube_in(c, t, s, squeeze=1.0, speed=520)
    xs = (t * 520) % 850 + 60
    for y in (850, 960, 1070):
        flow_arrows(c, path(('M', xs - 60, y), ('L', xs + 420, y)), t, s, '#8dff9e', size=30, gap=90, speed=520)
    for i in range(14):
        sx = xs + 80 + (i * 53) % 420; sy = 800 + (i * 97) % 330
        line(c, sx - 16, sy, sx + 16, sy, '#fff6b0', 7); line(c, sx, sy - 16, sx, sy + 16, '#fff6b0', 7)
    tag(c, 'cleaning wave', 540, 440, age=s - 0.2, size=56, bg='#8dff9e')


def d_clean_close(c, t, s, u):
    tube_in(c, t, s, speed=420)
    xs = (t * 420) % 850 + 60
    for y in (880, 1040):
        flow_arrows(c, path(('M', xs - 60, y), ('L', xs + 420, y)), t, s, '#8dff9e', size=30, gap=90, speed=420)


def d_long_close(c, t, s, u):
    torso(c, t, wave=1.0, speed=0.45)
    highlight(c, STOMACH, t, s - 0.1, hexcol='#ffd23f', width=9, fill=20)


def d_pain(c, t, s, u):
    torso(c, t, wave=0.6)
    for i in range(3):
        v = (t * 1.3 + i / 3) % 1
        c.drawCircle(540, 1180, 100 + 260 * v, P(color=col('#ff3d5e', int(230 * (1 - v))), stroke=18))
    glow(c, 540, 1180, 300, '#ff3d5e', 110)


def broom(c, x, y, s, t, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    line(c, 0, -520, 0, 60, '#c88a4a', 46)
    shaded(c, rrect(-110, 40, 110, 120, 26), '#ff7a8c', '#e0405c', '#8a1a30', depth=14)
    bristle = path(('M', -110, 115), ('L', 110, 115), ('L', 175, 320), ('L', -175, 320), ('Z',))
    shaded(c, bristle, '#ffe27a', '#ffc23c', '#a86a10', depth=20)
    for i in range(-6, 7):
        line(c, i * 16, 140, i * 27, 310, '#a86a10', 6, 170)
    c.restore()


def d_broom(c, t, s, u):
    backdrop(c, '#1c2450', '#3a2060')
    for i in range(4):
        shaded(c, rrect(70 + i * 250, 440, 270 + i * 250, 700, 16), '#ffd9a0', '#c89858', '#6a4a20', depth=10)
    shaded(c, rrect(-200, 1240, 1280, 2200, 30), '#5a6288', '#2f3660', '#14182e', depth=24)
    sw = math.sin(t * 6) * 24
    broom(c, 520 + sw * 5, 940, 1.1, t, sw)
    for i in range(18):
        x = (700 + i * 37 + t * 260) % 500 + 620; y = 1260 + (i * 29) % 80 - 40 * abs(math.sin(t * 6 + i))
        c.drawCircle(x, y, 8 + i % 4 * 4, P(color=col('#e8c070', 220)))
    tag(c, 'like a night cleaning crew', 540, 390 + 370, age=s - 0.4, size=46)


def d_every(c, t, s, u):
    backdrop(c, '#0b1038', '#05051a')
    clock(c, 540, 820, 300, t * 0.9)
    tag(c, 'every 1.5 to 2 hours', 540, 420, age=s - 0.3, size=58, bg='#ffd23f')
    for i in range(3):
        x = 250 + i * 290
        k = ease_back(prog(s, 0.6 + i * 0.45, 0.3), 2.2)
        if k > 0:
            c.save(); c.translate(x, 1190); c.scale(k * 0.75, k * 0.75)
            c.drawCircle(0, 0, 76, P(color=col('#8dff9e')))
            stroke(c, path(('M', -40, 14), ('Q', -10, -44, 0, 0), ('Q', 10, 44, 40, -14)), '#11603a', 18)
            c.restore()


def d_muffle(c, t, s, u):
    tube_in(c, t, s, food=0.0, speed=420)
    for i in range(3):
        v = (t * 1.6 + i / 3) % 1
        c.drawCircle(540, 960, 160 + 480 * v, P(color=col('#ffd23f', int(220 * (1 - v))), stroke=18))
    tag(c, 'little food to muffle it', 540, 440, age=s - 0.3, size=50)


def d_loud(c, t, s, u):
    meet(c, t, s, 'surprised', 'neutral')
    growl(c, 540, 1280, t, s - 0.1, 'GRRRR', 140)


def d_bite(c, t, s, u):
    table(c, t)
    expr = 'yawn' if s < 0.7 else 'aha'
    person(c, 540, 870, t, 1.15, expr=expr, prev='neutral' if s < 0.7 else 'yawn', k=prog(s if s < 0.7 else s - 0.7, 0.05, 0.2), shirt=SHIRT_C)
    e = ease_in_out(prog(s, 0.0, 0.55))
    ax, ay = lerp(900, 640, e), lerp(1350, 1030, e)
    for dy, colr in ((-52, '#e8a84c'), (-6, '#7ed957'), (26, '#ff6f5c'), (58, '#e8a84c')):
        shaded(c, rrect(ax - 170, ay + dy - 24, ax + 60, ay + dy + 24, 24), colr, colr, '#6a4414', depth=8)
    gesture(c, 'fist', ax + 80, ay + 40, (1150, 1900), s=1.0, rot=-55, mirror=True, shirt=SHIRT_C)


def d_stop(c, t, s, u):
    torso(c, t, wave=max(0, 1 - prog(s, 0.4, 0.6)), speed=0.5)
    k = ease_back(prog(s, 0.8, 0.3), 2.0)
    if k > 0:
        c.save(); c.translate(840, 700); c.scale(k, k)
        c.drawCircle(0, 0, 120, P(color=col('#ff3d5e'))); c.drawCircle(0, 0, 120, P(color=col('#ffffff'), stroke=14))
        c.drawRoundRect(skia.Rect(-50, -50, 50, 50), 12, 12, P(color=col('#ffffff')))
        c.restore()
    tag(c, 'cleaning stops', 540, 420, age=s - 0.3, size=54)


def d_mix(c, t, s, u):
    tube_in(c, t, s, squeeze=0.55 + 0.45 * math.sin(t * 5), speed=150)
    tag(c, 'mixing + digesting', 540, 440, age=s - 0.2, size=54)


def d_mealtoo(c, t, s, u):
    meet(c, t, s, 'aha', 'neutral', others=False)
    for i, (x, y) in enumerate(((240, 1180), (870, 1150))):
        pop_text(c, 'blub', x, y, s - 0.3 - 0.4 * i, 100, rot=(-8, 8)[i])
    shaded(c, oval(540, 1380, 300, 90), '#ffffff', '#dfe6f6', '#8a94b8', depth=18)
    for i in range(3):
        v = (t * 0.7 + i / 3) % 1
        stroke(c, path(('M', 450 + i * 90, 1330 - 120 * v), ('Q', 420 + i * 90, 1290 - 120 * v, 450 + i * 90, 1250 - 120 * v)), '#ffffff', 12, int(180 * (1 - v)))


def d_notalways(c, t, s, u):
    torso(c, t, wave=0.8)
    bubbles(c, t, 320, 760, 900, 1380, n=12)
    tag(c, 'noise is not always hunger', 540, 400, age=s - 0.2, size=50, bg='#ffd23f')


def d_doctor(c, t, s, u):
    meet(c, t, s, 'worried', 'neutral', others=False)
    doctor_cross(c, 540, 480, s - 0.3)
    tag(c, 'see a doctor', 540, 680, age=s - 0.6, size=56)


def d_house(c, t, s, u):
    tube_in(c, t, s, speed=480)
    broom(c, (t * 480) % 850 + 60, 900, 0.62, t, 40 + math.sin(t * 8) * 14)
    tag(c, 'gut housework', 540, 440, age=s - 0.3, size=58, bg='#8dff9e')


def d_relax(c, t, s, u):
    meet(c, t, s, 'aha', 'worried')
    sparks(c, 540, 880, t, 300, 440)


def d_next(c, t, s, u):
    """Teaser: dizziness."""
    backdrop(c, '#2f9bff', '#1b2a6e')
    for i in range(3):
        c.drawArc(skia.Rect(200 - i * 50, 540 - i * 50, 880 + i * 50, 1220 + i * 50), (t * 260 + i * 120) % 360, 150, False, P(color=col('#ffffff', 190), stroke=24))
    c.save(); c.translate(540, 900); c.rotate(math.sin(t * 6) * 14); c.translate(-540, -900)
    person(c, 540, 880, t, 0.85, expr='wince', prev='neutral', k=prog(s, 0.1, 0.25), shirt=SHIRT_A)
    c.restore()


SHOTS = [
    dict(at=(0, 0, 0), bg='tissue', draw=d_open, cam=((560, 1050, 1.25), (560, 1040, 1.08)), shake=0.1),
    dict(at=(0, 0, 0.32), bg='cabin', draw=d_meet, cam=((540, 960, 0.98), (540, 940, 1.12))),
    dict(at=(0, 0, 0.66), bg='tissue', draw=d_notjust, cam=((560, 900, 0.95), (560, 940, 1.08))),
    dict(at=(0, 1, 0), bg='cabin', draw=d_so, cam=((580, 880, 1.2), (560, 880, 1.05)), rot=(-4, 2)),
    dict(at=(1, 0, 0), bg='tissue', draw=d_longtube, cam=((540, 760, 0.9), (540, 960, 1.05))),
    dict(at=(1, 0, 0.5), bg='void', draw=d_long_close, cam=((600, 820, 1.45), (580, 900, 1.65)), rot=(3, -2)),
    dict(at=(1, 1, 0), bg='void', draw=d_squeeze, cam=((540, 960, 0.95), (540, 960, 1.1))),
    dict(at=(1, 1, 0.55), bg='rust', draw=d_move, cam=((640, 960, 1.6), (700, 960, 1.75)), rot=(84, 92)),
    dict(at=(2, 0, 0), bg='teal', draw=d_bottle, cam=((540, 920, 0.95), (540, 920, 1.12))),
    dict(at=(2, 0, 0.55), bg='void', draw=d_bottle_warm, cam=((540, 1050, 1.5), (540, 1000, 1.7)), rot=(5, -3)),
    dict(at=(2, 1, 0), bg='tissue', draw=d_gurgle, cam=((540, 1130, 1.15), (540, 1150, 1.3))),
    dict(at=(3, 0, 0), bg='room', draw=d_hours, cam=((540, 920, 0.95), (540, 900, 1.08))),
    dict(at=(3, 0, 0.55), bg='void', draw=d_clean, cam=((540, 960, 1.0), (560, 960, 1.14)), shake=0.2),
    dict(at=(3, 1, 0), bg='cabin', draw=d_broom, cam=((540, 940, 1.0), (580, 980, 1.16))),
    dict(at=(3, 1, 0.55), bg='void', draw=d_clean_close, cam=((520, 960, 1.45), (600, 960, 1.65)), rot=(5, -2)),
    dict(at=(4, 0, 0), bg='void', draw=d_every, cam=((540, 860, 1.0), (540, 880, 1.1))),
    dict(at=(4, 0, 0.55), bg='tissue', draw=d_long_close, cam=((540, 1100, 1.25), (560, 1150, 1.45))),
    dict(at=(4, 1, 0), bg='rust', draw=d_muffle, cam=((540, 960, 1.05), (540, 940, 1.2))),
    dict(at=(4, 1, 0.55), bg='cabin', draw=d_loud, cam=((540, 1000, 1.1), (540, 980, 0.98)), shake=0.15),
    dict(at=(5, 0, 0), bg='warm', draw=d_bite, cam=((560, 940, 1.05), (560, 940, 1.25))),
    dict(at=(5, 0, 0.6), bg='tissue', draw=d_stop, cam=((560, 900, 0.95), (580, 920, 1.08)), shake=0.8),
    dict(at=(5, 1, 0), bg='rust', draw=d_mix, cam=((540, 960, 1.0), (540, 960, 1.18))),
    dict(at=(6, 0, 0), bg='warm', draw=d_mealtoo, cam=((540, 1000, 1.0), (540, 1020, 1.14))),
    dict(at=(6, 0, 0.55), bg='void', draw=d_bottle, cam=((620, 1000, 1.45), (580, 1020, 1.65)), rot=(-5, 2)),
    dict(at=(6, 1, 0), bg='tissue', draw=d_notalways, cam=((540, 900, 0.95), (540, 960, 1.08))),
    dict(at=(6, 2, 0), bg='cabin', draw=d_doctor, cam=((540, 860, 1.08), (540, 850, 0.98))),
    dict(at=(6, 2, 0.55), bg='void', draw=d_pain, cam=((540, 1080, 1.0), (540, 1150, 1.25))),
    dict(at=(7, 0, 0), bg='void', draw=d_house, cam=((540, 940, 0.98), (560, 940, 1.14))),
    dict(at=(7, 0, 0.6), bg='cabin', draw=d_relax, cam=((540, 920, 1.05), (540, 900, 1.22))),
    dict(at=(7, 1, 0), bg='sky', draw=d_next, cam=((540, 900, 1.0), (540, 900, 1.16)), rot=(-8, 8)),
    dict(at=(7, 2, 0), bg='tissue', draw=d_open, cam=((560, 1000, 1.0), (560, 1040, 1.18))),
]

frame = make_frame(SHOTS, ['Why does your', 'stomach GROWL?'], hook_fill='#d8385f')

EPISODE = dict(
    title='Why does your stomach growl?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('That growl in your belly is not just your stomach, and not just hunger.',
                     'That GROWL is|not just stomach,|not just HUNGER.'),
                    ('So what is going on in there?', 'So what is|going ON?')],
           S((None, 0, 'boing'), (0, 2.2, 'pop'), (1, 0.0, 'click')), lead=0.1),
        sc('tube', [('Your stomach and intestines form one long, muscular tube.', 'Stomach + intestines:|one long|MUSCLE tube.'),
                    ('It squeezes in waves, pushing food, liquid and gas along.', 'It SQUEEZES in waves,|pushing food,|liquid and GAS.')],
           S((0, 0.4, 'pop'), (1, 0.3, 'click'))),
        sc('noise', [('Like squeezing a half empty bottle, gas and liquid gurgle as they move.',
                      'Like squeezing a|half empty BOTTLE:'),
                     ('That gurgle is the sound you hear.', 'That GURGLE is|what you hear.')],
           S((0, 1.4, 'boing'), (1, 0.2, 'pop'))),
        sc('clean', [('And a few hours after a meal, your gut starts a cleaning wave.', 'Hours after a meal,|a CLEANING wave|starts.'),
                     ('It sweeps leftovers along, like a night cleaning crew.', 'It SWEEPS leftovers|along, like a|night CREW.')],
           S((0, 2.0, 'ding'), (1, 0.4, 'sparkle')), tail=0.6, signature=True),
        sc('every', [('It comes back about every one and a half to two hours while you do not eat.',
                      'It returns every|1.5 to 2 HOURS|while you wait.'),
                     ('With little food inside to muffle it, you hear it.', 'Little food to|MUFFLE it, so|you HEAR it.')],
           S((0, 0.4, 'click'), (0, 1.8, 'pop'), (1, 1.6, 'boing'))),
        sc('eat', [('Take a bite, and the cleaning wave stops.', 'Take a BITE:|cleaning STOPS.'),
                   ('Digestion takes over, with its own kind of mixing.', 'Now it is|MIXING and|digesting.')],
           S((0, 0.6, 'pop'), (0, 2.0, 'click'))),
        sc('after', [('Your belly can gurgle after a meal too, since digesting also moves gas and liquid.',
                      'It can gurgle|AFTER a meal too:|gas and liquid|still move.'),
                     ('So a noisy belly does not always mean you are hungry.', 'Noisy is not|always HUNGRY.'),
                     ('But if loud noises come with pain or swelling, see a doctor.', 'Pain or SWELLING|with it?|See a DOCTOR.')],
           S((0, 0.4, 'pop'), (1, 0.3, 'click'), (2, 0.4, 'pop'))),
        sc('outro', [('So that growl is often just your gut doing housework.', 'That growl is often|your gut doing|HOUSEWORK.'),
                     ('Next: why spinning makes you dizzy.', 'Next: why spinning|makes you DIZZY.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 0.3, 'sparkle'), (1, 0.2, 'boing'), (2, 0.1, 'chime')), tail=1.0),
    ])
