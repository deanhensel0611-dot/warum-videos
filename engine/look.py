"""Look v2: full-bleed 2.5D toolkit (depth, light, constant motion, small captions).

Rules behind it: skills/shorts-style/SKILL.md. Draw in a 1080x1920 space; the caller scales if needed.
"""
import math, multiprocessing, os, random, subprocess
import skia
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, font

W, H = 1080, 1920


def grad(x0, y0, x1, y1, cols, pos=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos))


def glow(c, x, y, r, hexcol, a=200):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
        skia.Point(x, y), r, [col(hexcol, a), col(hexcol, 0)])))


def bokeh_plate(top, bottom, blobs, seed=1, n=26, blur=38):
    """Pre-rendered out-of-focus background (made once, then only moved). Bigger than the frame for camera room."""
    pw, ph = int(W * 1.5), int(H * 1.5)
    s = skia.Surface(pw, ph); c = s.getCanvas()
    c.drawRect(skia.Rect(0, 0, pw, ph), grad(0, 0, 0, ph, [col(top), col(bottom)]))
    rnd = random.Random(seed)
    for _ in range(n):
        c.drawCircle(rnd.uniform(0, pw), rnd.uniform(0, ph), rnd.uniform(40, 190),
                     P(color=col(rnd.choice(blobs), rnd.randint(60, 150)), blur=blur))
    return s.makeImageSnapshot()


def plate(c, img, x=0.0, y=0.0, zoom=1.0):
    c.save(); c.translate(W / 2 + x, H / 2 + y); c.scale(zoom, zoom)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()


def camera(c, cx, cy, zoom, rot=0.0, shake=0.0, t=0.0):
    """Look at world point (cx, cy). Always call inside save()/restore()."""
    sx = math.sin(t * 61) * shake; sy = math.cos(t * 47) * shake
    c.translate(W / 2 + sx, H / 2 + sy); c.rotate(rot); c.scale(zoom, zoom); c.translate(-cx, -cy)


def shaded(c, path, light, base, dark, rim='#ffffff', depth=34, lx=-1.0, ly=-1.0, shadow=True, outline=None):
    """Volume shading: drop shadow, key-to-dark gradient, inner core shadow and a rim light."""
    b = path.getBounds()
    if shadow:
        c.save(); c.translate(-lx * depth * 0.8, -ly * depth * 0.8)
        c.drawPath(path, P(color=col('#000000', 80), blur=depth * 0.9)); c.restore()
    c.drawPath(path, grad(b.left() if lx < 0 else b.right(), b.top(), b.right() if lx < 0 else b.left(), b.bottom(),
                          [col(light), col(base), col(dark)], [0.0, 0.45, 1.0]))
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.save(); c.translate(lx * depth, ly * depth)
    c.drawPath(path, P(color=col(dark, 150), stroke=depth * 2.0, blur=depth * 0.7)); c.restore()
    c.save(); c.translate(-lx * depth * 0.42, -ly * depth * 0.42)
    c.drawPath(path, P(color=col(rim, 130), stroke=depth * 0.55, blur=depth * 0.28)); c.restore()
    c.restore()
    if outline:
        c.drawPath(path, P(color=col(outline, 170), stroke=3))


def speckle(c, path, seed, hexcol, n=220, r=(2, 7), a=70):
    b = path.getBounds(); rnd = random.Random(seed)
    c.save(); c.clipPath(path, doAntiAlias=True)
    for _ in range(n):
        c.drawCircle(rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), b.bottom()), rnd.uniform(*r),
                     P(color=col(hexcol, rnd.randint(a // 2, a))))
    c.restore()


def motes(c, t, seed, n, rect, hexcol, r=(3, 10), speed=30, a=170, blur=0.0):
    """Drifting particles: something always moves."""
    x0, y0, x1, y1 = rect; rnd = random.Random(seed)
    for i in range(n):
        px, py, ph = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0, 6.3)
        rr = rnd.uniform(*r); v = rnd.uniform(0.4, 1.0) * speed
        x = x0 + (px - x0 + t * v * 0.7 + math.sin(t * 1.7 + ph) * 26) % (x1 - x0)
        y = y0 + (py - y0 - t * v + math.cos(t * 1.3 + ph) * 18) % (y1 - y0)
        k = 0.6 + 0.4 * math.sin(t * 3 + ph)
        c.drawCircle(x, y, rr, P(color=col(hexcol, int(a * k)), blur=blur))


def overlay_plate():
    """Vignette + fine grain, rendered once."""
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(0)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(W / 2, H * 0.46), H * 0.66, [col('#000000', 0), col('#000000', 0), col('#05030f', 150)], [0.0, 0.55, 1.0])))
    rnd = random.Random(5)
    for _ in range(26000):
        c.drawRect(skia.Rect.MakeXYWH(rnd.uniform(0, W), rnd.uniform(0, H), 2, 2),
                   skia.Paint(Color=col(rnd.choice(['#ffffff', '#000000']), 14)))
    return s.makeImageSnapshot()


def _text(c, text, x, y, size, fill, stroke='#140c24', sw=0.2):
    f = font(size); w = f.measureText(text)
    c.drawString(text, x - w / 2, y + 6, f, P(color=col('#000000', 110), blur=8))
    sp = P(color=col(stroke), stroke=size * sw); sp.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(text, x - w / 2, y, f, sp)
    c.drawString(text, x - w / 2, y, f, P(color=col(fill)))
    return w


def caption_small(c, words, age, y=1420, size=68, hi=None):
    """2-4 words in the lower third; CAPS words are yellow."""
    k = 0.85 + 0.15 * ease_back(clamp(age / 0.18), 2.0)
    f = font(size); space = f.measureText(' ')
    widths = [f.measureText(w) for w in words]; total = sum(widths) + space * (len(words) - 1)
    c.save(); c.translate(W / 2 - 30, y); c.scale(k, k)
    x = -total / 2
    for w, ww in zip(words, widths):
        caps = len([ch for ch in w if ch.isalpha()]) >= 3 and w.upper() == w
        _text(c, w, x + ww / 2, 0, size, '#ffd93d' if caps else '#ffffff')
        x += ww + space
    c.restore()


def sticker(c, lines, age, y=340, size=96, fill='#ff3d7f', rot=-3.0):
    """Big hook title on a chunky sticker, only for the first seconds."""
    k = ease_back(clamp(age / 0.35), 2.2)
    if k <= 0: return
    f = font(size); wmax = max(f.measureText(l) for l in lines); lh = size * 1.12
    c.save(); c.translate(W / 2 - 20, y); c.rotate(rot); c.scale(k, k)
    r = skia.Rect(-wmax / 2 - 46, -size * 0.95 - 26, wmax / 2 + 46, -size * 0.95 + lh * len(lines) + 30)
    c.drawRoundRect(r.makeOffset(0, 16), 46, 46, P(color=col('#000000', 90), blur=14))
    c.drawRoundRect(r, 46, 46, P(color=col(fill)))
    c.drawRoundRect(r, 46, 46, P(color=col('#ffffff'), stroke=10))
    for i, l in enumerate(lines):
        _text(c, l, 0, i * lh, size, '#ffffff', stroke='#7a0f3c', sw=0.14)
    c.restore()


# ---------------- character: adult bust with expressions (hooks, reactions) ----------------
# brow = lift, tilt = inner brow up(+)/down(-), arch_r = extra lift of the right brow, eye = lid opening,
# mw = mouth half width, mo = mouth opening, mc = corner lift, rnd = 0 flat D-shape .. 1 round O
EXPR = {
    'neutral':   dict(brow=0, tilt=0, arch_r=0, eye=1.0, mw=54, mo=0, mc=4, rnd=0),
    'surprised': dict(brow=30, tilt=4, arch_r=0, eye=1.28, mw=44, mo=82, mc=0, rnd=1),
    'thinking':  dict(brow=4, tilt=-3, arch_r=30, eye=0.84, mw=42, mo=0, mc=-4, rnd=0),
    'worried':   dict(brow=8, tilt=22, arch_r=0, eye=1.08, mw=52, mo=0, mc=-22, rnd=0),
    'wince':     dict(brow=-14, tilt=-16, arch_r=0, eye=0.08, mw=62, mo=34, mc=-12, rnd=0),
    'yawn':      dict(brow=14, tilt=10, arch_r=0, eye=0.05, mw=68, mo=150, mc=0, rnd=0.8),
    'aha':       dict(brow=24, tilt=2, arch_r=0, eye=1.1, mw=66, mo=46, mc=16, rnd=0),
}


def mix_expr(a, b, k):
    return {n: lerp(EXPR[a][n], EXPR[b][n], k) for n in EXPR[a]}


def person(c, x, y, t, s=1.0, expr='neutral', prev='neutral', k=1.0, look=(0.0, 0.0), tilt=0.0,
           skin=('#ffd2ad', '#eba67c', '#a65f49'), hair=('#6a4636', '#3d261f', '#1f120f'),
           shirt=('#3fc6c0', '#1c8f9c', '#0d4d63'), rim='#ffe4cc'):
    """Head centre at (x, y); head is about 420 px wide at s=1. `prev` -> `expr` blended by k (0..1)."""
    E = mix_expr(prev, expr, ease_back(clamp(k), 1.6) if k < 1 else 1.0)
    ink = '#2a1512'
    c.save(); c.translate(x, y + math.sin(t * 2.1) * 5); c.scale(s, s)
    # shoulders + neck
    b = skia.Path(); b.moveTo(-90, 215); b.cubicTo(-190, 270, -400, 290, -440, 470); b.cubicTo(-475, 640, -480, 900, -480, 1500)
    b.lineTo(480, 1500); b.cubicTo(480, 900, 475, 640, 440, 470); b.cubicTo(400, 290, 190, 270, 90, 215); b.close()
    shaded(c, b, *shirt, rim='#bfe8ff', depth=44)
    neck = skia.Path(); neck.moveTo(-88, 90); neck.lineTo(88, 90); neck.cubicTo(84, 190, 90, 240, 118, 285)
    neck.cubicTo(60, 350, -60, 350, -118, 285); neck.cubicTo(-90, 240, -84, 190, -88, 90); neck.close()
    shaded(c, neck, *skin, rim=rim, depth=26, shadow=False)
    c.save(); c.clipPath(neck, doAntiAlias=True)
    c.drawOval(skia.Rect(-170, 90, 170, 268), P(color=col(skin[2], 170), blur=16)); c.restore()
    collar = skia.Path(); collar.moveTo(-122, 280); collar.cubicTo(-60, 362, 60, 362, 122, 280)
    c.drawPath(collar, P(color=col(shirt[2]), stroke=26))

    c.save(); c.translate(0, 120); c.rotate(tilt + math.sin(t * 1.4) * 1.2); c.translate(0, -120)
    for sg in (-1, 1):  # ears
        ear = skia.Path(); ear.addOval(skia.Rect(sg * 196 - 42, -30, sg * 196 + 42, 92))
        shaded(c, ear, *skin, rim=rim, depth=16, shadow=False)
        c.drawArc(skia.Rect(sg * 204 - 18, 0, sg * 204 + 18, 60), 90 if sg < 0 else 270, 180, False, P(color=col(skin[2], 200), stroke=8))
    head = skia.Path()
    head.moveTo(0, -250); head.cubicTo(128, -250, 205, -160, 202, -20); head.cubicTo(200, 90, 165, 172, 92, 218)
    head.cubicTo(40, 252, -40, 252, -92, 218); head.cubicTo(-165, 172, -200, 90, -202, -20)
    head.cubicTo(-205, -160, -128, -250, 0, -250); head.close()
    shaded(c, head, *skin, rim=rim, depth=42, shadow=False)
    lx, ly = look; fx, fy = lx * 16, ly * 12  # features slide a little with the gaze: fake head turn
    c.save(); c.clipPath(head, doAntiAlias=True)
    for sg in (-1, 1):  # soft warmth on the cheekbones, no cartoon blush
        glow(c, sg * 118 + fx, 72 + fy, 70, '#e0725a', 42)
    c.restore()

    bl = (t + 1.3) % 3.4; blink = 1.0 if bl > 0.16 else abs(bl - 0.08) / 0.08
    op = max(0.0, E['eye'] * blink)
    for sg in (-1, 1):
        ex, ey = sg * 82 + fx, 0 + fy
        if op > 0.18:
            h = 30 * op
            eye = skia.Path(); eye.moveTo(ex - 40, ey + 2); eye.cubicTo(ex - 22, ey - h * 1.25, ex + 22, ey - h * 1.25, ex + 40, ey + 2)
            eye.cubicTo(ex + 22, ey + h * 0.85, ex - 22, ey + h * 0.85, ex - 40, ey + 2); eye.close()
            c.drawPath(eye, P(color=col('#fdf6ee')))
            c.save(); c.clipPath(eye, doAntiAlias=True)
            px, py = ex + lx * 15, ey + ly * 11
            c.drawCircle(px, py, 21, P(color=col('#5a3a2a'))); c.drawCircle(px, py, 11, P(color=col('#140a08')))
            c.drawCircle(px - 7, py - 8, 6.5, P(color=col('#ffffff')))
            c.restore()
            lid = skia.Path(); lid.moveTo(ex - 44, ey + 2); lid.cubicTo(ex - 22, ey - h * 1.32, ex + 22, ey - h * 1.32, ex + 44, ey + 0)
            q = P(color=col(ink), stroke=11); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(lid, q)
        else:
            lid = skia.Path(); lid.moveTo(ex - 40, ey); lid.quadTo(ex, ey + 22, ex + 40, ey)
            q = P(color=col(ink), stroke=11); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(lid, q)
        lift = E['brow'] + (E['arch_r'] if sg > 0 else 0)
        inner = (ex - sg * 46, ey - 62 - lift - E['tilt']); outer = (ex + sg * 50, ey - 60 - lift + E['tilt'] * 0.35)
        br = skia.Path(); br.moveTo(*inner); br.quadTo(ex + sg * 4, ey - 90 - lift, *outer)
        q = P(color=col(hair[1]), stroke=23); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(br, q)

    nose = skia.Path(); nose.moveTo(fx * 1.3 + 4, 4 + fy); nose.cubicTo(fx * 1.3 + 2, 48, fx * 1.3 + 40, 76, fx * 1.3 + 22, 90 + fy)
    nose.quadTo(fx * 1.3 + 2, 101 + fy, fx * 1.3 - 16, 92 + fy)
    q = P(color=col(skin[2], 215), stroke=11); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(nose, q)
    c.drawCircle(fx * 1.3 + 2, 72 + fy, 11, P(color=col('#fff0dd', 140), blur=8))

    mx, my = fx, 150 + fy; w, o, mc, r = E['mw'], max(0.0, E['mo']), E['mc'], E['rnd']
    if o < 7:
        m = skia.Path(); m.moveTo(mx - w, my - mc); m.quadTo(mx, my + mc * 0.9, mx + w, my - mc)
        q = P(color=col('#7a2f2c'), stroke=13); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(m, q)
    else:
        top = my - o * (0.12 + 0.30 * r); bot = top + o
        ymid = top + o * (0.12 + 0.38 * r)  # corner height: high for a D-shape, middle for an O
        yc = ymid - mc
        m = skia.Path(); m.moveTo(mx - w, yc)
        m.cubicTo(mx - w * (0.6 + 0.4 * (1 - r)), top - 2, mx + w * (0.6 + 0.4 * (1 - r)), top - 2, mx + w, yc)
        m.cubicTo(mx + w * 0.96, bot - o * 0.12, mx + w * 0.5, bot, mx, bot)
        m.cubicTo(mx - w * 0.5, bot, mx - w * 0.96, bot - o * 0.12, mx - w, yc); m.close()
        c.drawPath(m, P(color=col('#4a0f1e')))
        c.save(); c.clipPath(m, doAntiAlias=True)
        c.drawRoundRect(skia.Rect(mx - w * 0.82, top - 10, mx + w * 0.82, top + min(19.0, o * 0.3)), 9, 9, P(color=col('#fff8f0')))
        c.drawOval(skia.Rect(mx - w * 0.66, bot - min(46.0, o * 0.38), mx + w * 0.66, bot + 26), P(color=col('#e8697a')))
        c.restore()
        c.drawPath(m, P(color=col('#8a3a36'), stroke=9))

    hp = skia.Path()  # hair: cap with a swept fringe
    hp.moveTo(-204, 10); hp.cubicTo(-262, -190, -130, -322, 30, -306); hp.cubicTo(170, -316, 262, -190, 206, 10)
    hp.cubicTo(196, -40, 188, -80, 160, -122); hp.cubicTo(96, -142, 40, -172, 6, -200)
    hp.cubicTo(-30, -140, -100, -116, -162, -112); hp.cubicTo(-186, -76, -196, -36, -204, 10); hp.close()
    shaded(c, hp, *hair, rim=rim, depth=30)
    for dx0, dy0, dx1, dy1 in ((-150, -200, -20, -282), (-84, -156, 40, -252), (60, -250, 172, -168)):
        st = skia.Path(); st.moveTo(dx0, dy0); st.quadTo((dx0 + dx1) / 2 - 20, (dy0 + dy1) / 2 - 36, dx1, dy1)
        q = P(color=col('#b07b5c', 120), stroke=12, blur=3); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(st, q)
    c.restore(); c.restore()


# ---------------- hands and arms ----------------
# Hand space: wrist at (0, 0), fingers point up (-y), thumb on the left; about 320 units long at s=1 (matches person at s=1).
# A finger is (base, bend, tip, r_base, r_tip). 'body' fingers are fused with the palm into one silhouette, 'over' lie on top.
HAND = {
    'open': dict(
        body=[((-62, -150), (-72, -240), (-86, -300), 31, 24), ((-18, -165), (-20, -270), (-22, -340), 32, 25),
              ((28, -160), (34, -260), (42, -322), 31, 24), ((68, -140), (82, -212), (98, -262), 28, 21),
              ((-50, -60), (-128, -96), (-152, -186), 44, 26)],
        over=[], creases=[((-64, -88), (-30, -104))], anchor=(-22, -340)),
    'point': dict(
        body=[((-46, -150), (-50, -270), (-52, -356), 33, 25)],
        over=[((-2, -196), (8, -162), (10, -124), 33, 28), ((40, -184), (52, -150), (52, -112), 31, 27),
              ((76, -160), (90, -130), (86, -96), 28, 23), ((-72, -52), (-112, -132), (-6, -134), 40, 24)],
        creases=[], anchor=(-52, -356)),
    'fist': dict(
        body=[],
        over=[((-46, -200), (-52, -166), (-46, -122), 34, 29), ((2, -210), (2, -172), (4, -124), 34, 29),
              ((47, -200), (52, -166), (50, -120), 32, 27), ((84, -174), (92, -144), (86, -108), 27, 23),
              ((-70, -52), (-116, -136), (-6, -116), 41, 24)],
        creases=[], anchor=(0, -200)),
    'pinch': dict(  # thumb and index tips close around whatever sits at the anchor (a nose, a pin, a seed)
        body=[],
        over=[((70, -142), (98, -138), (90, -94), 27, 22), ((44, -160), (82, -156), (68, -102), 30, 25),
              ((14, -172), (62, -176), (40, -112), 32, 26), ((-6, -158), (36, -258), (2, -312), 37, 23),
              ((-58, -70), (-146, -180), (-76, -290), 44, 24)],
        creases=[], anchor=(-37, -301)),
}
SKIN = ('#ffd2ad', '#eba67c', '#a65f49')


def tube(p0, p1, p2, r0, r1, bulge=0.07, n=20):
    """Rounded, tapering limb along a quadratic curve as one path."""
    pts = []
    for i in range(n + 1):
        u = i / n; a, b, d = (1 - u) ** 2, 2 * u * (1 - u), u * u
        x, y = a * p0[0] + b * p1[0] + d * p2[0], a * p0[1] + b * p1[1] + d * p2[1]
        tx = 2 * (1 - u) * (p1[0] - p0[0]) + 2 * u * (p2[0] - p1[0]); ty = 2 * (1 - u) * (p1[1] - p0[1]) + 2 * u * (p2[1] - p1[1])
        ln = math.hypot(tx, ty) or 1.0
        pts.append((x, y, tx / ln, ty / ln, lerp(r0, r1, u) * (1 + bulge * math.exp(-((u - 0.5) / 0.13) ** 2))))
    outline = [(x - ty * r, y + tx * r) for x, y, tx, ty, r in pts]
    for k, (x, y, tx, ty, r) in ((1, pts[-1]), (-1, pts[0])):  # round caps at the tip, then at the base
        h = math.atan2(ty, tx)
        for i in range(1, 12):
            a = h + math.pi / 2 - math.pi * i / 12 + (0 if k > 0 else math.pi)
            outline.append((x + math.cos(a) * r, y + math.sin(a) * r))
        if k > 0: outline += [(x + ty * r, y - tx * r) for x, y, tx, ty, r in reversed(pts)]
    p = skia.Path(); p.moveTo(*outline[0])
    for q in outline[1:]: p.lineTo(*q)
    p.close()
    return p


def hand_point(pose, x, y, s=1.0, rot=0.0, mirror=False, local=None):
    """World position of a hand-space point (default: the pose anchor) for a hand whose wrist is at (x, y)."""
    lx, ly = HAND[pose]['anchor'] if local is None else local
    lx *= -s if mirror else s; ly *= s
    a = math.radians(rot)
    return (x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a))


def wrist_for(pose, ax, ay, s=1.0, rot=0.0, mirror=False):
    """Where the wrist has to be so that the pose anchor lands on (ax, ay)."""
    dx, dy = hand_point(pose, 0, 0, s, rot, mirror)
    return (ax - dx, ay - dy)


def hand(c, x, y, s=1.0, pose='open', rot=0.0, mirror=False, skin=SKIN, rim='#ffe4cc', nails=True):
    """Draw a hand with its wrist at (x, y). rot in degrees (0 = fingers up)."""
    P_ = HAND[pose]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if mirror else s, s)
    lx = 1.0 if mirror else -1.0  # keep the key light on the screen's left
    palm = skia.Path()
    palm.moveTo(-52, 30); palm.cubicTo(-66, -40, -92, -80, -80, -148); palm.cubicTo(-40, -200, 50, -196, 90, -142)
    palm.cubicTo(100, -82, 68, -40, 52, 30); palm.close()
    whole = palm
    for f in P_['body']:
        whole = skia.Op(whole, tube(*f), skia.PathOp.kUnion_PathOp)
    shaded(c, whole, *skin, rim=rim, depth=26, lx=lx)

    def nail(f):
        p0, p1, p2, r0, r1 = f
        a = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
        c.save(); c.translate(*p2); c.rotate(a)
        r = skia.Rect(-r1 * 1.15, -r1 * 0.56, r1 * 0.55, r1 * 0.56)
        c.drawRoundRect(r, r1 * 0.55, r1 * 0.55, P(color=col('#ffe6dc', 150)))
        c.drawRoundRect(r, r1 * 0.55, r1 * 0.55, P(color=col(skin[2], 110), stroke=3))
        c.restore()

    line_p = P(color=col(skin[2], 190), stroke=7); line_p.setStrokeCap(skia.Paint.kRound_Cap)
    for a, b in P_['creases']:
        c.drawLine(a[0], a[1], b[0], b[1], line_p)
    if nails and pose in ('open', 'point'):
        for f in P_['body']: nail(f)
    for i, f in enumerate(P_['over']):
        path = tube(*f)
        shaded(c, path, *skin, rim=rim, depth=17, lx=lx)
        c.drawPath(path, P(color=col(skin[2], 90), stroke=3))
        if nails and pose == 'pinch' and i == len(P_['over']) - 1: nail(f)  # thumb nail
    c.restore()


def gesture(c, pose, ax, ay, elbow, s=1.0, rot=None, mirror=False, shirt=('#3fc6c0', '#1c8f9c', '#0d4d63'),
            skin=SKIN):
    """Forearm + hand + cuff, with the pose anchor (fingertip, pinch point) on (ax, ay). Draw after person().
    elbow = where the sleeve starts; put it low, near the bottom of the torso. rot None = follow the forearm."""
    if rot is None:
        rot = math.degrees(math.atan2(ax - elbow[0], elbow[1] - ay))
    wx, wy = wrist_for(pose, ax, ay, s, rot, mirror)
    dx, dy = wx - elbow[0], wy - elbow[1]; ln = math.hypot(dx, dy) or 1.0; dx, dy = dx / ln, dy / ln
    sleeve = tube(elbow, ((elbow[0] + wx) / 2, (elbow[1] + wy) / 2), (wx, wy), 96 * s, 62 * s, bulge=0.0)
    shaded(c, sleeve, *shirt, rim='#ffe4cc', depth=26)
    hand(c, wx, wy, s, pose, rot, mirror, skin=skin)
    c.save(); c.translate(wx, wy); c.rotate(math.degrees(math.atan2(dx, -dy)))
    cuff = skia.Path(); cuff.addRoundRect(skia.Rect(-70 * s, -36 * s, 70 * s, 34 * s), 30 * s, 30 * s)
    shaded(c, cuff, shirt[1], shirt[2], shirt[2], rim='#ffe4cc', depth=12)
    c.restore()


# ---------------- "look here": mark the part that is being talked about ----------------
def highlight(c, path, t, age=1.0, hexcol='#8dff9e', width=12.0, fill=60, behind=()):
    """Glowing pulsing outline + light tint on `path`. age = seconds since the word was spoken (pop in).
    behind = paths of objects in front of the marked part; the glow is not drawn over them."""
    k = clamp(age / 0.25)
    if k <= 0: return
    pulse = 0.75 + 0.25 * math.sin(t * 6.0)
    c.save()
    for front in behind:
        c.clipPath(front, skia.ClipOp.kDifference, True)
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.drawPath(path, P(color=col(hexcol, int(fill * k * pulse))))
    c.drawPath(path, P(color=col(hexcol, int(190 * k * pulse)), stroke=width * 5, blur=width * 1.6)); c.restore()
    c.drawPath(path, P(color=col(hexcol, int(230 * k * pulse)), stroke=width * (2.6 + 2.0 * (1 - k)), blur=width * 1.1))
    c.drawPath(path, P(color=col('#f4fff2', int(255 * k)), stroke=width * 0.55))
    c.restore()


def flow_arrows(c, path, t, age=1.0, hexcol='#ffffff', size=48.0, gap=120.0, speed=190.0):
    """Chevrons running along `path`: shows direction of a force or a flow."""
    k = clamp(age / 0.3)
    if k <= 0: return
    meas = skia.PathMeasure(path, False); n = meas.getLength()
    d = (t * speed) % gap
    while d < n:
        pos, tan = meas.getPosTan(d)
        a = int(255 * k * clamp(min(d, n - d) / (gap * 0.7)))
        c.save(); c.translate(pos.x(), pos.y()); c.rotate(math.degrees(math.atan2(tan.y(), tan.x())))
        ch = skia.Path(); ch.moveTo(-size * 0.45, -size * 0.7); ch.lineTo(size * 0.35, 0); ch.lineTo(-size * 0.45, size * 0.7)
        for colr, al, sw in ((('#10202c'), int(a * 0.55), size * 0.72), (hexcol, a, size * 0.38)):
            q = P(color=col(colr, al), stroke=sw); q.setStrokeCap(skia.Paint.kRound_Cap); q.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(ch, q)
        c.restore()
        d += gap


# ---------------- production runner: 1440x2560, 60 fps, two processes ----------------
OUT_W, OUT_H, OUT_FPS = 1440, 2560, 60
_JOB = {}


def still(frame_fn, t, path, scale=0.5):
    s = skia.Surface(int(W * scale), int(H * scale)); c = s.getCanvas(); c.scale(scale, scale)
    frame_fn(c, t); s.makeImageSnapshot().save(path, skia.kPNG)


def _chunk(k):
    frame_fn, first, last, path = _JOB['fn'], *_JOB['parts'][k], f"{_JOB['out']}.part{k}.mp4"
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{OUT_W}x{OUT_H}',
                          '-r', str(OUT_FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', path],
                         stdin=subprocess.PIPE)
    s = skia.Surface(OUT_W, OUT_H); c = s.getCanvas()
    for n in range(first, last):
        c.resetMatrix(); c.scale(OUT_W / W, OUT_H / H); frame_fn(c, n / OUT_FPS)
        p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError('ffmpeg failed for ' + path)
    return path


def render_video(frame_fn, dur, audio, out):
    """Render frame_fn(canvas, t) (1080x1920 space) and mux with audio at -14 LUFS."""
    n = int(round(dur * OUT_FPS)); mid = n // 2
    _JOB.update(fn=frame_fn, out=out, parts=[(0, mid), (mid, n)])
    with multiprocessing.get_context('fork').Pool(2) as pool: parts = pool.map(_chunk, [0, 1])
    lst = out + '.txt'
    with open(lst, 'w') as f: f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', audio, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', out], check=True)
    for p in parts + [lst]: os.remove(p)
