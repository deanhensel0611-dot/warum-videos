"""Reusable look-v2 assets for episodes (volume-shaded, drawn in 1080x1920 world space)."""
import math, random
import skia
from look import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog


def path(*cmds):
    p = skia.Path()
    for cmd in cmds:
        k, a = cmd[0], cmd[1:]
        {'M': p.moveTo, 'L': p.lineTo, 'C': p.cubicTo, 'Q': p.quadTo}.get(k, lambda *_: p.close())(*a)
    return p


def oval(cx, cy, rx, ry=None):
    p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - (ry or rx), cx + rx, cy + (ry or rx))); return p


def rrect(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRoundRect(skia.Rect(x0, y0, x1, y1), r, r); return p


def union(*paths):
    out = paths[0]
    for p in paths[1:]:
        out = skia.Op(out, p, skia.PathOp.kUnion_PathOp)
    return out


def line(c, x0, y0, x1, y1, hexcol, w=8, a=255, blur=0):
    q = P(color=col(hexcol, a), stroke=w, blur=blur); q.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawLine(x0, y0, x1, y1, q)


def stroke(c, p, hexcol, w=8, a=255, blur=0):
    q = P(color=col(hexcol, a), stroke=w, blur=blur); q.setStrokeCap(skia.Paint.kRound_Cap)
    q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, q)


def radial(cx, cy, r, cols, pos=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
        skia.Point(cx, cy), max(r, 1), [col(h) for h in cols], pos))


def photon(c, x, y, r=13, hexcol='#fff3a0', a=255):
    glow(c, x, y, r * 4, hexcol, int(a * 0.7)); c.drawCircle(x, y, r, P(color=col('#ffffff', a)))


# ---------------- cat face, front view ----------------
CAT_GREY = ('#8d93b0', '#4a4f6e', '#1d2036')
CAT_GINGER = ('#ffc27a', '#d97b32', '#7c3a14')


def cat_head(c, x, y, s, t, shine=0.0, pupil=0.5, fur=CAT_GREY, look=(0.0, 0.0), tilt=0.0, lids=1.0):
    c.save(); c.translate(x, y + math.sin(t * 2.0) * 4); c.scale(s, s); c.rotate(tilt + math.sin(t * 1.1) * 0.8)
    light, base, dark = fur
    ears = []
    tw = math.sin(t * 7) * 6 if (t % 3.1) < 0.35 else 0
    for sg in (-1, 1):
        ex = path(('M', sg * 110, -185), ('Q', sg * 230 + tw * sg, -430, sg * 300 + tw, -420), ('Q', sg * 340, -270, sg * 300, -60), ('Z',))
        ears.append(ex)
    head = path(('M', 0, -270), ('C', 200, -270, 320, -150, 330, 20), ('C', 390, 90, 330, 130, 320, 140),
                ('C', 300, 270, 150, 330, 0, 330), ('C', -150, 330, -300, 270, -320, 140),
                ('C', -330, 130, -390, 90, -330, 20), ('C', -320, -150, -200, -270, 0, -270), ('Z',))
    whole = union(head, *ears)
    shaded(c, whole, light, base, dark, rim='#cfe4ff', depth=46)
    for sg in (-1, 1):
        inner = path(('M', sg * 165, -215), ('Q', sg * 235 + tw * sg, -370, sg * 285 + tw, -372), ('Q', sg * 305, -250, sg * 275, -140), ('Z',))
        c.drawPath(inner, P(color=col('#c9708a', 200), blur=3))
    speckle(c, whole, 9, dark, n=700, r=(1.5, 4), a=90)
    c.save(); c.clipPath(whole, doAntiAlias=True)
    for dx in (-90, 0, 90):
        stroke(c, path(('M', dx, -270), ('Q', dx * 0.85, -220, dx * 0.75, -165)), dark, 26, 190, 4)
    for sg in (-1, 1):
        for i in range(3):
            stroke(c, path(('M', sg * 345, 20 + i * 62), ('Q', sg * 280, 30 + i * 55, sg * 232, 56 + i * 48)), dark, 20, 170, 4)
    c.drawPath(oval(0, 190, 175, 130), P(color=col(light, 130), blur=40))
    c.restore()
    blink = (t + 0.4) % 3.7
    op = lids * (1.0 if blink > 0.18 else abs(blink - 0.09) / 0.09)
    for sg in (-1, 1):
        ex, ey = sg * 142, -10
        h = 92 * max(op, 0.04)
        eye = path(('M', ex - sg * 100, ey + 26), ('C', ex - sg * 55, ey - h * 0.95, ex + sg * 60, ey - h * 1.2, ex + sg * 108, ey - 30),
                   ('C', ex + sg * 70, ey + h * 0.9, ex - sg * 40, ey + h, ex - sg * 100, ey + 26), ('Z',))
        if shine > 0:
            glow(c, ex, ey, 330, '#d8ff5a', int(130 * shine))
        c.drawPath(eye, radial(ex, ey, 120, ['#f3ff7a', '#b4d83a', '#4d6b1c'], [0, 0.55, 1]))
        c.save(); c.clipPath(eye, doAntiAlias=True)
        px, py = ex + look[0] * 22, ey + look[1] * 16
        for i in range(28):
            a = i / 28 * math.tau
            line(c, px + math.cos(a) * 34, py + math.sin(a) * 34, px + math.cos(a) * 88, py + math.sin(a) * 88, '#fbffb0', 3, 60)
        pw = 12 + 54 * pupil
        c.drawPath(oval(px, py, pw, 80), P(color=col('#0b0f10')))
        if shine > 0:
            c.drawColor(col('#eaff8a', int(200 * shine)))
            c.drawPath(oval(px, py, pw * 1.1, 70), radial(px, py, 80, ['#ffffff', '#e9ff7a', '#b8e63a']))
        c.drawCircle(px - 26, py - 30, 15, P(color=col('#ffffff', 235)))
        c.drawCircle(px + 22, py + 20, 7, P(color=col('#ffffff', 170)))
        c.restore()
        stroke(c, eye, '#111322', 13)
        if shine > 0.3:
            glow(c, ex, ey, 120, '#f6ffc0', int(150 * shine))
            for ang in (0, math.pi / 2):
                L = 150 * shine * (0.85 + 0.15 * math.sin(t * 9 + sg))
                line(c, ex - math.cos(ang) * L, ey - math.sin(ang) * L, ex + math.cos(ang) * L, ey + math.sin(ang) * L, '#f8ffd8', 5, int(170 * shine), 2)
    nose = path(('M', -40, 108), ('Q', 0, 92, 40, 108), ('Q', 28, 140, 0, 156), ('Q', -28, 140, -40, 108), ('Z',))
    shaded(c, nose, '#ffb0bd', '#e0758c', '#96405a', depth=14, shadow=False)
    stroke(c, path(('M', 0, 156), ('Q', 0, 196, -50, 204)), '#14162a', 9)
    stroke(c, path(('M', 0, 156), ('Q', 0, 196, 50, 204)), '#14162a', 9)
    for sg in (-1, 1):
        for i in range(3):
            w = math.sin(t * 2.4 + i + sg) * 8
            stroke(c, path(('M', sg * 92, 160 + i * 22), ('Q', sg * 240, 130 + i * 30, sg * 405, 130 + i * 62 + w)), '#ffffff', 4, 200)
        for i in range(3):
            c.drawCircle(sg * (78 + i * 18), 168 + i * 14, 4, P(color=col('#14162a', 200)))
    c.restore()


def cat_body(c, x, y, s, t, fur=CAT_GREY):
    """Sitting cat seen from the front, without head (head centre belongs at (x, y))."""
    light, base, dark = fur
    c.save(); c.translate(x, y); c.scale(s, s)
    tail = path(('M', 250, 760), ('C', 520, 780, 520, 520 + math.sin(t * 2.2) * 40, 420 + math.sin(t * 2.2) * 50, 420))
    stroke(c, tail, dark, 110); stroke(c, tail, base, 84)
    body = path(('M', -190, 220), ('C', -280, 380, -340, 620, -300, 800), ('C', -200, 860, 200, 860, 300, 800),
                ('C', 340, 620, 280, 380, 190, 220), ('Z',))
    shaded(c, body, light, base, dark, rim='#cfe4ff', depth=60)
    for sg in (-1, 1):
        leg = rrect(sg * 95 - 55, 500, sg * 95 + 55, 850, 55)
        shaded(c, leg, light, base, dark, depth=30, shadow=False)
    c.restore()


# ---------------- eye cross-section (front of the eye on the left) ----------------
def eye_cut(c, x, y, r, t, mirror=1.0):
    glow(c, x, y, r * 1.6, '#ff8aa8', 70)
    ball = oval(x, y, r)
    shaded(c, ball, '#ffe8e4', '#e7a9a4', '#8c4a5c', rim='#fff0ee', depth=r * 0.12)
    inner = oval(x, y, r * 0.88)
    c.drawPath(inner, radial(x - r * 0.3, y - r * 0.3, r * 1.3, ['#3d4f8a', '#1c2352', '#0c0f26'], [0, 0.55, 1]))
    c.save(); c.clipPath(inner, doAntiAlias=True)
    motes(c, t, 61, 30, (x - r, y - r, x + r, y + r), '#9fc4ff', r=(3, 7), speed=40, a=80)
    c.restore()
    box = skia.Rect(x - r * 0.83, y - r * 0.83, x + r * 0.83, y + r * 0.83)
    ret = skia.Path(); ret.addArc(box, -62, 124)
    stroke(c, ret, '#ff7d9a', r * 0.10)
    if mirror > 0:
        box2 = skia.Rect(x - r * 0.905, y - r * 0.905, x + r * 0.905, y + r * 0.905)
        tp = skia.Path(); tp.addArc(box2, -50, 100)
        stroke(c, tp, '#d8ff5a', r * 0.12, int(120 * mirror), r * 0.05)
        stroke(c, tp, '#b9e84a', r * 0.065, int(255 * mirror))
        stroke(c, tp, '#f6ffd0', r * 0.015, int(230 * mirror))
    # cornea + iris + lens
    cor = skia.Path(); cor.addArc(skia.Rect(x - r * 1.17, y - r * 0.55, x - r * 0.55, y + r * 0.55), 95, 170)
    c.drawPath(cor, P(color=col('#bfe6ff', 120))); stroke(c, cor, '#e8f7ff', r * 0.04)
    for sg in (-1, 1):
        iris = rrect(x - r * 0.80, y + sg * r * 0.22 - (r * 0.34 if sg < 0 else 0), x - r * 0.70, y + sg * r * 0.22 + (r * 0.34 if sg > 0 else 0), r * 0.05)
        shaded(c, iris, '#d9ee5a', '#8fae2c', '#3f5210', depth=10, shadow=False)
    lens = oval(x - r * 0.56, y, r * 0.15, r * 0.34)
    c.drawPath(lens, P(color=col('#bfe6ff', 150))); stroke(c, lens, '#ffffff', 5, 200)
    nerve = path(('M', x + r * 0.95, y + r * 0.12), ('Q', x + r * 1.2, y + r * 0.2, x + r * 1.45, y + r * 0.55))
    stroke(c, nerve, '#c9807a', r * 0.17); stroke(c, nerve, '#ffd9a8', r * 0.08)


def rod(c, x, y0, y1, w, lit=0.0, t=0.0):
    p = rrect(x - w / 2, y0, x + w / 2, y1, w / 2)
    if lit > 0: glow(c, x, (y0 + y1) / 2, w * 2.6, '#fff3a0', int(210 * lit))
    shaded(c, p, '#ffc3d4', '#e0668c', '#7a234d', depth=w * 0.22, shadow=False)
    for i in range(9):
        yy = lerp(y0 + w * 0.6, y0 + (y1 - y0) * 0.55, i / 8)
        line(c, x - w * 0.34, yy, x + w * 0.34, yy, '#7a234d', 5, 150)
    if lit > 0: c.drawPath(p, P(color=col('#fff6b0', int(190 * lit))))
    c.drawOval(skia.Rect(x - w * 0.25, y1 - w * 0.95, x + w * 0.25, y1 - w * 0.4), P(color=col('#4a1232', 190)))


def mirror_floor(c, y, t, x0=-300, x1=1380):
    p = skia.Path(); p.addRect(skia.Rect(x0, y, x1, y + 700))
    c.drawPath(p, grad(0, y, 0, y + 500, [col('#e8ff9a'), col('#7fae38'), col('#1f3312')], [0, 0.25, 1]))
    rnd = random.Random(4)
    for i in range(70):
        px, py = rnd.uniform(x0, x1), rnd.uniform(y + 14, y + 300); ph = rnd.uniform(0, 6.3)
        a = int(200 * max(0, math.sin(t * 3 + ph)))
        line(c, px - 16, py, px + 16, py, '#fbffe0', 5, a); line(c, px, py - 16, px, py + 16, '#fbffe0', 5, a)
    line(c, x0, y, x1, y, '#fbffd8', 12)


# ---------------- street things ----------------
def night_city(c, t, ground=1400):
    rnd = random.Random(12)
    x = -300
    while x < 1400:
        w = rnd.uniform(130, 230); h = rnd.uniform(260, 700)
        c.drawRect(skia.Rect(x, ground - h, x + w - 10, ground + 20), grad(0, ground - h, 0, ground, [col('#202a5c'), col('#0d1130')]))
        for yy in range(int(ground - h + 40), int(ground - 60), 76):
            for xx in range(int(x + 24), int(x + w - 60), 56):
                if rnd.random() < 0.3:
                    c.drawRect(skia.Rect(xx, yy, xx + 24, yy + 34), P(color=col('#ffd978', 210)))
        x += w
    c.drawRect(skia.Rect(-400, ground, 1480, 2600), grad(0, ground, 0, 2100, [col('#2b2f52'), col('#0a0b18')]))


def beam(c, x, y, ang, length, spread, a=110, hexcol='#fff0b0'):
    ca, sa = math.cos(ang), math.sin(ang)
    p = path(('M', x, y), ('L', x + ca * length - sa * spread, y + sa * length + ca * spread),
             ('L', x + ca * length + sa * spread, y + sa * length - ca * spread), ('Z',))
    c.drawPath(p, grad(x, y, x + ca * length, y + sa * length, [col(hexcol, a), col(hexcol, 0)]))


def torch(c, x, y, ang, s=1.0, on=1.0):
    """Hand-held flashlight pointing along ang (radians)."""
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); c.scale(s, s)
    body = rrect(-260, -46, 30, 46, 30); head = path(('M', 20, -52), ('L', 110, -86), ('L', 110, 86), ('L', 20, 52), ('Z',))
    shaded(c, body, '#8fa0c8', '#45507a', '#181c34', depth=22)
    shaded(c, head, '#c8d4f0', '#6c7aa8', '#252b4e', depth=20, shadow=False)
    c.drawRoundRect(skia.Rect(-150, -58, -96, -40), 9, 9, P(color=col('#ff5c85')))
    if on > 0:
        c.drawPath(oval(110, 0, 24, 82), P(color=col('#fff6c8', int(255 * on))))
        glow(c, 120, 0, 190, '#fff0b0', int(220 * on))
    c.restore()


def car_front(c, x, y, s, t, on=1.0):
    c.save(); c.translate(x, y + math.sin(t * 17) * 2); c.scale(s, s)
    body = path(('M', -330, 120), ('C', -340, 0, -300, -40, -240, -50), ('C', -190, -190, -150, -210, 0, -212),
                ('C', 150, -210, 190, -190, 240, -50), ('C', 300, -40, 340, 0, 330, 120), ('Q', 0, 160, -330, 120), ('Z',))
    for sg in (-1, 1):
        c.drawRoundRect(skia.Rect(sg * 250 - 60, 90, sg * 250 + 60, 220), 34, 34, P(color=col('#0a0b16')))
    shaded(c, body, '#ff8aa4', '#d8385f', '#6a1034', depth=44)
    wind = path(('M', -205, -55), ('C', -168, -165, -130, -180, 0, -182), ('C', 130, -180, 168, -165, 205, -55), ('Z',))
    shaded(c, wind, '#bfe4ff', '#5d8fc0', '#1d3358', depth=20, shadow=False)
    c.drawRoundRect(skia.Rect(-120, 30, 120, 96), 30, 30, P(color=col('#2a0c1c')))
    for sg in (-1, 1):
        c.drawCircle(sg * 235, 45, 52, P(color=col('#fff8d8')))
        if on: glow(c, sg * 235, 45, 240, '#fff0b0', int(230 * on))
    c.restore()


def reflector(c, x, y, s, lit=0.0, t=0.0):
    """Road stud ('cat's eye') with two glass beads."""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = path(('M', -250, 90), ('Q', -220, -110, 0, -120), ('Q', 220, -110, 250, 90), ('Q', 0, 130, -250, 90), ('Z',))
    shaded(c, body, '#d6dbe6', '#8c93a6', '#3b4054', depth=36)
    for sg in (-1, 1):
        c.drawCircle(sg * 90, -5, 58, P(color=col('#20243a')))
        c.drawCircle(sg * 90, -5, 46, radial(sg * 90 - 14, -20, 60, ['#ffffff', '#c9e6a0', '#40603a']))
        if lit > 0:
            glow(c, sg * 90, -5, 190, '#e8ff7a', int(240 * lit))
            c.drawCircle(sg * 90, -5, 40, P(color=col('#fbffd0', int(255 * lit))))
    c.restore()


# ---------------- dog, front view (shakes like a wet dog at about 4.5 Hz) ----------------
DOG = ('#f6c37c', '#c9813c', '#6e3d17')


def fur_edge(p_points, seed, amp=18):
    """Closed shaggy outline through points."""
    rnd = random.Random(seed); out = skia.Path(); n = len(p_points)
    out.moveTo(*p_points[0])
    for i in range(n):
        (x0, y0), (x1, y1) = p_points[i], p_points[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; k = max(1, int(L / 46))
        for j in range(k):
            mx, my = x0 + dx * (j + 0.5) / k, y0 + dy * (j + 0.5) / k
            a = amp * rnd.uniform(0.5, 1.3)
            out.quadTo(mx + dy / L * a, my - dx / L * a, x0 + dx * (j + 1) / k, y0 + dy * (j + 1) / k)
    out.close()
    return out


def dog_front(c, x, y, s, t, shake=0.0, wet=0.0, hz=4.5, eyes=None, drops=True, ghost=True, fur=DOG):
    """Head centre near (x, y - 120). shake 0..1; wet darkens the coat and adds spikes."""
    w = math.tau * hz
    ph = math.sin(t * w) * shake
    lag = math.sin(t * w - 1.1) * shake
    light, base, dark = fur
    if wet > 0:
        mix = lambda a, b: '#%02x%02x%02x' % tuple(int(int(a[i:i+2], 16) * (1 - 0.3 * wet) + int(b[i:i+2], 16) * 0.3 * wet) for i in (1, 3, 5))
        light, base, dark = mix(light, '#3a2a30'), mix(base, '#2a1a20'), mix(dark, '#140a10')
    c.save(); c.translate(x, y); c.scale(s, s)

    def one(phase, lg):
        # body
        c.save(); c.translate(phase * 34, 0); c.rotate(phase * 4, 0, 500)
        body = fur_edge([(-170, 90), (-290, 300), (-310, 560), (-260, 700), (260, 700), (310, 560), (290, 300), (170, 90)], 3, 22 + 16 * wet)
        shaded(c, body, light, base, dark, rim='#fff0d0', depth=56)
        chest = fur_edge([(-90, 180), (-130, 380), (0, 520), (130, 380), (90, 180)], 5, 14)
        c.drawPath(chest, P(color=col('#fff0d8', 130), blur=14))
        for sg in (-1, 1):
            leg = rrect(sg * 130 - 66, 470, sg * 130 + 66, 740, 62)
            shaded(c, leg, light, base, dark, depth=30, shadow=False)
            paw = oval(sg * 136, 730, 92, 52); shaded(c, paw, '#fff2dc', '#e8c090', '#8a5a30', depth=18, shadow=False)
            for k in (-1, 0, 1): line(c, sg * 136 + k * 30, 735, sg * 136 + k * 32, 770, '#6e3d17', 6, 170)
        c.restore()
        # head
        c.save(); c.translate(phase * 60, -40 + abs(phase) * 10); c.rotate(phase * 17, 0, -60)
        for sg in (-1, 1):
            c.save(); c.translate(sg * 190, -175); c.rotate(sg * 8 - lg * 52 - sg * abs(lg) * 30)
            ear = fur_edge([(-60, -40), (60, -40), (sg * 120, 180), (sg * 60, 300), (sg * -30, 260), (-sg * 70, 100)], 7 + sg, 14)
            shaded(c, ear, base, dark, '#3a1d0a', rim='#ffd9a0', depth=26)
            c.restore()
        head = fur_edge([(-150, -250), (0, -290), (150, -250), (225, -130), (240, 30), (160, 150), (0, 190), (-160, 150), (-240, 30), (-225, -130)], 9, 16 + 14 * wet)
        shaded(c, head, light, base, dark, rim='#fff0d0', depth=44)
        muzzle = oval(lg * 18, 60, 135, 105)
        shaded(c, muzzle, '#fff6e6', '#f0d0a0', '#a87848', depth=24, shadow=False)
        closed = shake > 0.3 if eyes is None else not eyes
        for sg in (-1, 1):
            ex, ey = sg * 96, -92
            if closed:
                stroke(c, path(('M', ex - 36, ey), ('Q', ex, ey + 28, ex + 36, ey)), '#2a140a', 12)
            else:
                c.drawPath(oval(ex, ey, 30, 34), P(color=col('#2a140a'))); c.drawCircle(ex - 9, ey - 12, 10, P(color=col('#ffffff')))
            stroke(c, path(('M', ex - 36, ey - 56), ('Q', ex, ey - 76, ex + 36, ey - 52 - 6 * sg)), '#6e3d17', 16, 200)
        nose = path(('M', -52 + lg * 18, 0), ('Q', lg * 18, -22, 52 + lg * 18, 0), ('Q', 44 + lg * 18, 48, lg * 18, 62), ('Q', -44 + lg * 18, 48, -52 + lg * 18, 0), ('Z',))
        shaded(c, nose, '#6a5058', '#2c1a20', '#0c0508', depth=14, shadow=False)
        c.drawOval(skia.Rect(-28 + lg * 18, 0, 4 + lg * 18, 16), P(color=col('#ffffff', 150), blur=4))
        stroke(c, path(('M', lg * 18, 62), ('L', lg * 18, 100), ('Q', -10, 128, -66, 112 + lg * 34)), '#4a2412', 10)
        stroke(c, path(('M', lg * 18, 100), ('Q', 10, 128, 66, 112 - lg * 34)), '#4a2412', 10)
        if shake < 0.3:
            tongue = path(('M', -30, 122), ('Q', -36, 196 + math.sin(t * 9) * 8, 0, 198 + math.sin(t * 9) * 8), ('Q', 36, 196, 30, 122), ('Z',))
            shaded(c, tongue, '#ff9cb0', '#ee6a84', '#a03050', depth=10, shadow=False)
        c.restore()

    if ghost and shake > 0.3:
        c.saveLayer(None, skia.Paint(Alphaf=0.28))
        one(math.sin(t * w - 1.9) * shake, math.sin(t * w - 3.0) * shake)
        c.restore()
    one(ph, lag)
    c.restore()
    if drops and shake > 0 and wet > 0:
        rnd = random.Random(19)
        for i in range(int(110 * wet)):
            a = rnd.uniform(0, math.tau); v = (t * rnd.uniform(1.4, 2.4) + rnd.random()) % 1
            r0 = rnd.uniform(220, 340) * s; rr = r0 + 620 * v * s
            px = x + math.cos(a) * rr; py = y + 150 * s + math.sin(a) * rr * 1.05 + 380 * v * v * s
            al = int(255 * (1 - v) * shake)
            line(c, px, py, px - math.cos(a) * 36 * s, py - math.sin(a) * 36 * s, '#bfe8ff', 9 * s, al // 2)
            c.drawCircle(px, py, rnd.uniform(6, 13) * s, P(color=col('#e8f8ff', al)))


def water_drip(c, t, x0, x1, y0, y1, n=14, seed=3, a=220):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); v = (t * rnd.uniform(0.8, 1.3) + rnd.random()) % 1
        y = lerp(y0, y1, v * v)
        p = path(('M', x, y - 20), ('C', x + 16, y, x + 12, y + 12, x, y + 12), ('C', x - 12, y + 12, x - 16, y, x, y - 20), ('Z',))
        c.drawPath(p, P(color=col('#bfe8ff', a)))
