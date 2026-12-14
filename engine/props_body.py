"""Look-v2 assets for body topics (voice, gut, balance, nerves) + small episode helpers."""
import math, random
import skia
from look import *
from props_v2 import path, oval, rrect, union, line, stroke, radial
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font

BONE = ('#fff6dc', '#e8d6a8', '#9a8458')
SHIRT_A = ('#ffb45c', '#e0742c', '#8a3a10')
SHIRT_B = ('#c99af0', '#8a58c8', '#46246e')
SHIRT_C = ('#7ee0a0', '#32a868', '#11603a')
HAIR_B = ('#3a2a30', '#1f151a', '#0c080a')
HAIR_C = ('#e0a050', '#b0702a', '#5a3410')
SKIN_B = ('#c98e68', '#a06848', '#5e3826')


def S(*items):
    def fn(D, cues):
        return [((0.05 if li is None else cues[li]['start'] + off), k) for li, off, k in items]
    return fn


def sc(name, lines, sfx, tail=0.45, **kw):
    return dict(name=name, draw=None, lines=lines, sfx_fn=sfx, tail=tail, **kw)


def fill(c, hexcol, a=255):
    c.drawRect(skia.Rect(-800, -800, 1900, 2800), P(color=col(hexcol, a)))


def backdrop(c, top, bot):
    c.drawRect(skia.Rect(-800, -800, 1900, 2800), grad(0, 0, 0, 1900, [col(top), col(bot)]))


def pop_text(c, text, x, y, age, size=150, fillc='#ffd93d', rot=-6):
    k = ease_back(clamp(age / 0.3), 2.4)
    if age <= 0 or k <= 0: return
    f = font(size); w = f.measureText(text)
    c.save(); c.translate(x, y + math.sin(age * 4) * 6); c.scale(k, k); c.rotate(rot)
    q = P(color=col('#1b0a20'), stroke=size * 0.18); q.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(text, -w / 2, 0, f, q); c.drawString(text, -w / 2, 0, f, P(color=col(fillc)))
    c.restore()


def waves(c, x, y, t, ang=0.0, n=5, reach=360, spread=70, hexcol='#bfe4ff', w=16, speed=0.9, inward=False):
    """Sound arcs leaving (x, y) in direction ang (degrees), or arriving when inward."""
    for i in range(n):
        v = (t * speed + i / n) % 1
        u = 1 - v if inward else v
        r = 40 + reach * u
        a = int(235 * math.sin(math.pi * clamp(v * 0.94 + 0.03)))
        stroke_arc = P(color=col(hexcol, a), stroke=w, ); stroke_arc.setStrokeCap(skia.Paint.kRound_Cap)
        c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), ang - spread / 2, spread, False, stroke_arc)


def wave_line(c, x0, x1, y, t, amp, freq, hexcol, w=16, speed=6.0, seed=0.0):
    p = skia.Path()
    n = 90
    for i in range(n + 1):
        u = i / n; x = lerp(x0, x1, u)
        env = math.sin(math.pi * u)
        yy = y + amp * env * math.sin(u * freq - t * speed + seed) * (0.75 + 0.25 * math.sin(u * 23 + t * 3))
        p.moveTo(x, yy) if i == 0 else p.lineTo(x, yy)
    stroke(c, p, hexcol, w * 2.6, 70, w)
    stroke(c, p, hexcol, w)


def phone(c, x, y, s, t, playing=True, hexcol='#2f9bff', rot=0.0):
    c.save(); c.translate(x, y + math.sin(t * 2.3) * 6); c.rotate(rot); c.scale(s, s)
    shaded(c, rrect(-190, -370, 190, 370, 60), '#5a6288', '#262b48', '#0c0e1c', depth=30)
    c.drawRoundRect(skia.Rect(-164, -330, 164, 330), 34, 34, grad(0, -330, 0, 330, [col(hexcol), col('#14275c')]))
    for i in range(11):
        h = 40 + (180 * abs(math.sin(t * 7 + i * 0.9) * math.sin(t * 2.3 + i * 0.37)) if playing else 6)
        line(c, -130 + i * 26, -20 - h / 2, -130 + i * 26, -20 + h / 2, '#ffffff', 14)
    c.drawCircle(0, 220, 56, P(color=col('#ffffff', 235)))
    c.drawPath(path(('M', -16, 192), ('L', 34, 220), ('L', -16, 248), ('Z',)), P(color=col('#1b2a4a')))
    c.restore()


def mic(c, x, y, s, t):
    c.save(); c.translate(x, y + math.sin(t * 2) * 5); c.scale(s, s)
    line(c, 0, 180, 0, 520, '#8a94b0', 54); line(c, -130, 520, 130, 520, '#8a94b0', 50)
    stroke(c, path(('M', -170, 0), ('C', -170, 230, 170, 230, 170, 0)), '#8a94b0', 34)
    head = rrect(-120, -250, 120, 130, 120)
    shaded(c, head, '#eef2ff', '#aab4d0', '#4a5474', depth=36)
    c.save(); c.clipPath(head, doAntiAlias=True)
    for i in range(-6, 7):
        line(c, -130, i * 34 - 40, 130, i * 34 - 40, '#5c6684', 6, 170)
        line(c, i * 34, -260, i * 34, 140, '#5c6684', 5, 110)
    c.restore()
    c.drawCircle(0, 70, 22, P(color=col('#ff3d5e', int(150 + 100 * math.sin(t * 6)))))
    c.restore()


HEAD_SIDE = [('M', 470, 450), ('C', 640, 450, 750, 540, 770, 660), ('C', 780, 730, 760, 760, 770, 790),
             ('C', 800, 840, 850, 880, 858, 912), ('C', 840, 945, 800, 935, 778, 945), ('C', 775, 965, 800, 975, 796, 995),
             ('L', 766, 1012), ('L', 792, 1036), ('C', 790, 1060, 765, 1065, 768, 1085), ('C', 775, 1140, 730, 1175, 660, 1180),
             ('C', 610, 1185, 590, 1190, 585, 1230), ('L', 592, 1700), ('L', 280, 1700), ('L', 300, 1250),
             ('C', 220, 1160, 170, 1040, 170, 880), ('C', 170, 620, 280, 450, 470, 450), ('Z',)]


def side_head(c, t, bone=0.0, cords=0.0, inner=1.0, mouth=0.0):
    """Head in profile (facing right) as a cut-away: skull, mouth, throat with vocal folds, ear."""
    head = path(*HEAD_SIDE)
    shaded(c, head, '#ffd2ad', '#eba67c', '#a65f49', rim='#ffe4cc', depth=56)
    skull = path(('M', 470, 510), ('C', 640, 510, 720, 600, 715, 720), ('C', 712, 800, 660, 820, 610, 810),
                 ('C', 560, 830, 520, 930, 420, 950), ('C', 300, 970, 225, 890, 228, 790), ('C', 232, 630, 330, 510, 470, 510), ('Z',))
    brain = path(('M', 470, 550), ('C', 610, 550, 675, 620, 672, 715), ('C', 668, 775, 610, 772, 570, 785),
                 ('C', 510, 830, 470, 895, 390, 905), ('C', 300, 915, 268, 850, 270, 780), ('C', 274, 650, 350, 550, 470, 550), ('Z',))
    shaded(c, skull, *BONE, depth=18, shadow=False)
    shaded(c, brain, '#ffb0c0', '#d86a86', '#7a2c48', depth=20, shadow=False)
    for i in range(7):
        y = 590 + i * 44
        stroke(c, path(('M', 300 + i * 8, y), ('Q', 420, y - 46 + math.sin(t * 2 + i) * 8, 500, y + 4), ('Q', 570, y + 40, 630, y - 6)), '#a84462', 9, 150)
    jaw = path(('M', 455, 930), ('C', 470, 1080, 560, 1140, 690, 1135), ('C', 735, 1132, 750, 1110, 748, 1085),
               ('C', 690, 1095, 560, 1090, 520, 930), ('Z',))
    shaded(c, jaw, *BONE, depth=14, shadow=False)
    spine_x = 360
    for i in range(7):
        shaded(c, rrect(spine_x - 40, 1010 + i * 92, spine_x + 62, 1080 + i * 92, 24), *BONE, depth=10, shadow=False)
    gap = 8 + 26 * mouth
    m = path(('M', 778, 1000), ('C', 700, 1000 - gap, 600, 990, 540, 1040), ('C', 505, 1080, 500, 1200, 505, 1520),
             ('L', 562, 1520), ('C', 560, 1220, 560, 1100, 610, 1075), ('C', 660, 1050, 720, 1010 + gap, 778, 1020), ('Z',))
    c.drawPath(m, grad(500, 1000, 780, 1300, [col('#5a1c38'), col('#9a3a58')]))
    wob = math.sin(t * 40) * 7 * cords
    stroke(c, path(('M', 505, 1300), ('Q', 532 + wob, 1312, 534 + wob, 1300)), '#ffd9e0', 16)
    stroke(c, path(('M', 562, 1300), ('Q', 536 - wob, 1288, 534 - wob, 1300)), '#ffd9e0', 16)
    if cords > 0:
        glow(c, 534, 1300, 130, '#ffd23f', int(190 * cords))
    if bone > 0:
        for p_ in (skull, jaw):
            q = P(color=col('#ffd23f', int(235 * bone * (0.75 + 0.25 * math.sin(t * 9)))), stroke=14, blur=6)
            c.drawPath(p_, q)
    if inner:
        sp = skia.Path()
        for i in range(70):
            a = i / 70 * math.tau * 2.4; r = 58 * (1 - i / 84)
            x, y = 450 + math.cos(a + 2.6) * r, 862 + math.sin(a + 2.6) * r
            sp.moveTo(x, y) if i == 0 else sp.lineTo(x, y)
        stroke(c, sp, '#5a2a80', 30); stroke(c, sp, '#c99af0', 18)
    ear = path(('M', 392, 800), ('C', 310, 770, 265, 860, 300, 940), ('C', 325, 1000, 330, 1040, 380, 1030),
               ('C', 420, 1020, 385, 960, 405, 930), ('C', 440, 890, 445, 820, 392, 800), ('Z',))
    c.save(); c.translate(-62, 14)
    shaded(c, ear, '#ffcfae', '#e59a74', '#96503e', depth=16)
    stroke(c, path(('M', 385, 830), ('C', 330, 830, 310, 900, 345, 950)), '#a65f49', 12, 200)
    c.restore()
    c.drawOval(skia.Rect(705, 770, 745, 796), P(color=col('#fdf6ee')))
    c.drawCircle(733, 783, 11, P(color=col('#3a241a')))
    stroke(c, path(('M', 690, 748), ('Q', 720, 732, 756, 748)), '#3d261f', 18)
    hair = path(('M', 166, 900), ('C', 130, 560, 300, 392, 490, 400), ('C', 650, 400, 790, 520, 780, 660),
                ('C', 700, 600, 660, 570, 590, 570), ('C', 540, 640, 430, 650, 340, 690), ('C', 280, 720, 300, 800, 240, 840), ('Z',))
    c.save(); c.clipPath(rrect(0, 0, 1080, 1100, 1), doAntiAlias=True)
    shaded(c, hair, '#6a4636', '#3d261f', '#1f120f', depth=26)
    c.restore()


def bubbles(c, t, x0, x1, y0, y1, n=14, seed=2, hexcol='#eaffff', speed=90):
    rnd = random.Random(seed)
    for i in range(n):
        r = rnd.uniform(9, 30)
        x = x0 + (rnd.uniform(0, x1 - x0) + t * speed * rnd.uniform(0.6, 1.2)) % (x1 - x0)
        y = rnd.uniform(y0, y1) + math.sin(t * 5 + i) * 14
        c.drawCircle(x, y, r, P(color=col(hexcol, 70)))
        c.drawCircle(x, y, r, P(color=col(hexcol, 230), stroke=5))
        c.drawCircle(x - r * 0.3, y - r * 0.35, r * 0.22, P(color=col('#ffffff')))


def clock(c, x, y, r, hours):
    shaded(c, oval(x, y, r), '#ffffff', '#dfe6f6', '#8a94b8', depth=24)
    for i in range(12):
        a = i / 12 * math.tau
        line(c, x + math.sin(a) * r * 0.76, y - math.cos(a) * r * 0.76, x + math.sin(a) * r * 0.88, y - math.cos(a) * r * 0.88, '#1b2a4a', 10)
    ha = hours / 12 * math.tau; ma = (hours % 1) * math.tau
    line(c, x, y, x + math.sin(ha) * r * 0.48, y - math.cos(ha) * r * 0.48, '#1b2a4a', 26)
    line(c, x, y, x + math.sin(ma) * r * 0.7, y - math.cos(ma) * r * 0.7, '#ff5c85', 14)
    c.drawCircle(x, y, 22, P(color=col('#1b2a4a')))


def doctor_cross(c, x, y, age):
    k = ease_back(clamp(age / 0.3), 2.0)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    shaded(c, rrect(-150, -120, 150, 120, 40), '#ffffff', '#eef2ff', '#aab4d8', depth=20)
    c.drawRoundRect(skia.Rect(-28, -80, 28, 80), 10, 10, P(color=col('#ff3d5e')))
    c.drawRoundRect(skia.Rect(-80, -28, 80, 28), 10, 10, P(color=col('#ff3d5e')))
    c.restore()


def sparks(c, x, y, t, r0, r1, n=10, hexcol='#fff6b0', w=9):
    for i in range(n):
        a = i / n * math.tau + t * 0.8
        v = (t * 1.6 + i / n) % 1
        a0 = lerp(r0, r1, v); a1 = a0 + (r1 - r0) * 0.28
        line(c, x + math.cos(a) * a0, y + math.sin(a) * a0, x + math.cos(a) * a1, y + math.sin(a) * a1, hexcol, w, int(255 * (1 - v)))
