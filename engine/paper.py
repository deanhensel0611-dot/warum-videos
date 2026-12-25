"""Look v3 "paper collage": materials, cut-paper presenter with two-bone arms, cards, captions, paper foley.

Draw in 1080x1920. Used by engine/samples/paper_ears.py.
"""
import math, random, subprocess, multiprocessing, os
import numpy as np, skia
import lib
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, SR
from look import tube, HAND, wrist_for, hand_point

W, H = 1080, 1920
INK, TERRA, CREAM = '#2b2422', '#c65a3a', '#fbf8f1'
bold = skia.Typeface('Poppins', skia.FontStyle.Bold())

def noise_img(w, h, seed, amp):
    r = np.random.default_rng(seed)
    small = r.normal(0, 1, (h // 6 + 2, w // 6 + 2))
    big = np.kron(small, np.ones((6, 6)))[:h, :w]
    n = r.normal(0, 1, (h, w)) * 0.8 + big * 0.6
    a = np.zeros((h, w, 4), np.uint8)
    a[..., :3] = np.where(n[..., None] > 0, 255, 0)
    a[..., 3] = np.clip(np.abs(n) * amp, 0, 40)
    s = skia.Surface(w, h); c = s.getCanvas()
    c.drawImage(skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType), 0, 0)
    for _ in range(w * h // 2600):  # paper fibres
        x, y, an, l = r.uniform(0, w), r.uniform(0, h), r.uniform(0, 6.3), r.uniform(4, 14)
        c.drawLine(x, y, x + math.cos(an) * l, y + math.sin(an) * l,
                   P(color=col('#ffffff' if r.random() < 0.5 else '#5a4a3a', 34), stroke=1))
    return s.makeImageSnapshot()

GRAIN = noise_img(1600, 2400, 3, 11)

def jag(pts, amp=2.5, step=26, seed=1):
    """Polygon with a slightly irregular, hand-cut edge."""
    r = random.Random(seed); out = []
    for i, a in enumerate(pts):
        b = pts[(i + 1) % len(pts)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(d / step))
        nx, ny = (b[1] - a[1]) / (d or 1), -(b[0] - a[0]) / (d or 1)
        for k in range(n):
            u = k / n; j = r.uniform(-amp, amp)
            out.append((a[0] + (b[0] - a[0]) * u + nx * j, a[1] + (b[1] - a[1]) * u + ny * j))
    p = skia.Path(); p.moveTo(*out[0])
    for q in out[1:]: p.lineTo(*q)
    p.close(); return p

def rect(x0, y0, x1, y1, amp=2.0, seed=1):
    return jag([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], amp, 22, seed)

def oval(cx, cy, rx, ry, amp=1.6, seed=2, n=48):
    return jag([(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)], amp, 18, seed)

def sheet(c, path, hexcol, lift=7, shadow=70, grain=True):
    """One layer of cut paper: soft contact shadow, flat colour, grain, a light top edge."""
    if lift:
        c.save(); c.translate(lift * 0.6, lift)
        c.drawPath(path, P(color=col('#2a1a10', shadow), blur=lift * 0.8)); c.restore()
    c.drawPath(path, P(color=col(hexcol)))
    if grain:
        c.save(); c.clipPath(path, doAntiAlias=True)
        b = path.getBounds()
        c.drawImage(GRAIN, b.left() - (b.left() % 97), b.top() - (b.top() % 89))
        c.restore()
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.save(); c.translate(1.5, 2.5); c.drawPath(path, P(color=col('#ffffff', 70), stroke=3)); c.restore()
    c.restore()

def torn(c, x0, y0, x1, y1, hexcol, seed, lift=12):
    """Torn paper: pale fibre edge around a ragged sheet."""
    sheet(c, jag([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 9, 16, seed), '#f8f5ee', lift, 80)
    sheet(c, jag([(x0 + 14, y0 + 14), (x1 - 14, y0 + 14), (x1 - 14, y1 - 14), (x0 + 14, y1 - 14)], 6, 18, seed + 1), hexcol, 0)

def text(c, s, x, y, size, hexcol, face=bold, center=True):
    f = skia.Font(face, size); f.setSubpixel(True)
    w = f.measureText(s)
    c.drawString(s, x - (w / 2 if center else 0), y, f, P(color=col(hexcol)))
    return w

def strip(c, s, x, y, size=44, k=1.0, rot=0.0, bg='#fbf8f1', fg=INK, seed=9):
    if k <= 0: return
    f = skia.Font(bold, size); w = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    sheet(c, rect(-w / 2 - 20, -size * 0.95, w / 2 + 20, size * 0.42, 2.2, seed), bg, 7)
    text(c, s, 0, 0, size, fg)
    c.restore()

def make_bg():
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(col('#e9e3d7'))
    c.drawImage(GRAIN, 0, 0); c.drawImage(GRAIN, -700, -300)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(540, 800), 1250, [col('#fffaf0', 90), col('#fffaf0', 0), col('#6a5540', 75)], [0.0, 0.5, 1.0])))
    torn(c, -60, -60, 46, 1980, '#c9b79a', 31)
    torn(c, 1036, -60, 1140, 1980, '#c9b79a', 41)
    return s.makeImageSnapshot()

BG = make_bg()

# ---------------- presenter: fixed limb lengths, elbow hangs low and outward ----------------
L1, L2 = 205.0, 190.0
SK, SKD = '#c98d63', '#b0744e'
SW, SWD = '#e0a32e', '#c48a1c'
HS = 0.62  # hand scale
SHOULDER = {-1: (392, 1688), 1: (688, 1688)}  # screen left / right

def ik(sx, sy, tx, ty, side):
    dx, dy = tx - sx, ty - sy; d = math.hypot(dx, dy)
    d = min(max(d, abs(L1 - L2) + 5), L1 + L2 - 2)
    base = math.atan2(dy, dx)
    a = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1))
    # anatomy: of the two possible elbow positions take the one that hangs low and away from the body
    ea = max((base + a, base - a), key=lambda e: math.sin(e) + 0.55 * math.cos(e) * -side)
    ex, ey = sx + L1 * math.cos(ea), sy + L1 * math.sin(ea)
    wa = math.atan2(sy + d * math.sin(base) - ey, sx + d * math.cos(base) - ex)
    return (ex, ey), (ex + L2 * math.cos(wa), ey + L2 * math.sin(wa))

def limb(a, b, r0, r1):
    return tube(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b, r0, r1, bulge=0.0)

def paper_hand(c, wrist, rot, pose, mirror, s=0.62):
    h = HAND[pose]
    c.save(); c.translate(*wrist); c.rotate(rot); c.scale(-s if mirror else s, s)
    palm = skia.Path(); palm.moveTo(-52, 30); palm.cubicTo(-66, -40, -92, -80, -80, -148)
    palm.cubicTo(-40, -200, 50, -196, 90, -142); palm.cubicTo(100, -82, 68, -40, 52, 30); palm.close()
    whole = palm
    for f in h['body']: whole = skia.Op(whole, tube(*f), skia.PathOp.kUnion_PathOp)
    sheet(c, whole, SK, 8)
    for f in h['over']: sheet(c, tube(*f), SK, 6, 60, False)
    c.restore()

# gesture = (screen-left arm, screen-right arm); arm = (target, pose, hand rot, target is the fingertip)
_DOWN_L, _DOWN_R = ((372, 2060), 'open', 0, False), ((708, 2060), 'open', 0, False)
GESTURES = {
    'rest':    (_DOWN_L, _DOWN_R),
    'open':    (((215, 1640), 'open', -20, False), ((865, 1640), 'open', 20, False)),
    'shrug':   (((235, 1745), 'open', -55, False), ((845, 1745), 'open', 55, False)),
    'wow':     (((205, 1570), 'open', -15, False), ((875, 1570), 'open', 15, False)),
    'point':   (_DOWN_L, ((858, 1540), 'point', 6, False)),
    'pointup': (_DOWN_L, ((820, 1500), 'point', -14, False)),
    'small':   (((430, 1735), 'pinch', 40, False), ((650, 1735), 'pinch', -40, False)),
    'think':   (_DOWN_L, ((662, 1742), 'fist', -30, False)),
    'ears':    (((322, 1560), 'open', -78, False), ((758, 1560), 'open', 78, False)),
    'yawn':    (_DOWN_L, ((668, 1668), 'open', -62, False)),
    'pinch':   (_DOWN_L, ((552, 1497), 'pinch', -34, True)),
    'stop':    (_DOWN_L, ((840, 1600), 'open', 6, False)),
    'hold':    (_DOWN_L, ((812, 1712), 'fist', 8, False)),  # show a thing: pass held=... to presenter()
}


def _solve(side, spec):
    """Turn a gesture spec into (wrist target, extra hand rot). Fingertip targets are solved through the arm."""
    target, pose, hrot, tip = spec
    mirror = side > 0
    wr = target
    for _ in range(6 if tip else 0):
        el, w2 = ik(*SHOULDER[side], *wr, -side)
        rot = math.degrees(math.atan2(w2[0] - el[0], el[1] - w2[1])) * 0.75 + hrot * 0.5
        new = wrist_for(pose, *target, HS, rot, mirror)
        wr = ((wr[0] + new[0]) / 2, (wr[1] + new[1]) / 2)
    return wr, hrot


def arm(c, side, wrist, pose, hrot):
    sh = SHOULDER[side]
    el, wr = ik(sh[0], sh[1], wrist[0], wrist[1], -side)
    sheet(c, limb(sh, el, 56, 44), SWD, 8)
    ang = math.degrees(math.atan2(wr[0] - el[0], el[1] - wr[1]))
    paper_hand(c, wr, ang * 0.75 + hrot * 0.5, pose, side > 0, HS)
    cuff = (lerp(el[0], wr[0], 0.86), lerp(el[1], wr[1], 0.86))
    sheet(c, limb(el, cuff, 45, 34), SW, 8)
    sheet(c, limb((lerp(el[0], wr[0], 0.8), lerp(el[1], wr[1], 0.8)), cuff, 38, 37), SWD, 3)


class Acting:
    """Keyframed performance: [(time, gesture, face, gaze)]; face = neutral | wow | wince | yawn | smile | think."""
    FACE = {'neutral': (0, 0, 1.0), 'wow': (26, 0, 1.15), 'wince': (-6, 14, 0.35), 'yawn': (16, 8, 0.08),
            'smile': (10, 0, 1.0), 'think': (6, -12, 0.85)}  # brow lift, inner brow up, lid opening

    def __init__(self, keys):
        self.keys = sorted(keys)
        self.solved = [[_solve(-1, GESTURES[k[1]][0]), _solve(1, GESTURES[k[1]][1])] for k in self.keys]

    def at(self, t):
        i = max([k for k, v in enumerate(self.keys) if v[0] <= t] or [0])
        j = max(0, i - 1)
        cur, prev = self.keys[i], self.keys[j]
        u = ease_back(clamp((t - cur[0]) / 0.46), 1.25) if i else 1.0
        us = ease_in_out(clamp((t - cur[0]) / 0.3))
        arms = []
        for n, side in enumerate((-1, 1)):
            (w0, r0), (w1, r1) = self.solved[j][n], self.solved[i][n]
            g = (cur if t - cur[0] > 0.17 else prev)[1]
            pose = GESTURES[g][n][1]
            arms.append(((lerp(w0[0], w1[0], u), lerp(w0[1], w1[1], u)), pose, lerp(r0, r1, u)))
        f0, f1 = self.FACE[prev[2]], self.FACE[cur[2]]
        return dict(arms=arms, gesture=g, brow=lerp(f0[0], f1[0], us), worry=lerp(f0[1], f1[1], us), lid=lerp(f0[2], f1[2], us),
                    face=cur[2], age=t - cur[0], gaze=(lerp(prev[3][0], cur[3][0], us), lerp(prev[3][1], cur[3][1], us)))


def presenter(c, t, st, talk, held=None):
    """talk = mouth opening 0..1 (from the voice track, stepped like replaced paper mouths).
    held = fn(c) drawing a prop around (0, 0) = the grip point, up is negative y, about 200 units wide at most;
    it is drawn in the screen-right hand (use it with the 'hold' gesture)."""
    breathe = math.sin(t * 2.3) * 4; gx, gy = st['gaze']; face_ = st['face']
    body = jag([(462, 1622), (618, 1622), (722, 1668), (752, 2150), (328, 2150), (358, 1668)], 2.5, 30, 5)
    sheet(c, rect(505, 1545, 575, 1650, 1.2, 6), SKD, 6)
    c.save(); c.translate(0, breathe * 0.5)
    sheet(c, body, SW, 10)
    for i, x in enumerate((420, 470, 610, 660)):  # knit ribs
        c.drawLine(x, 1700 + (i % 2) * 14, x - (540 - x) * 0.08, 2100, P(color=col(SWD, 150), stroke=7))
    sheet(c, jag([(482, 1618), (540, 1676), (598, 1618), (576, 1606), (540, 1644), (504, 1606)], 1, 20, 7), '#2f6f6a', 5)
    c.restore()
    c.save(); c.translate(540, 1580); c.rotate(gx * 3.5 + math.sin(t * 1.7) * 1.2 + talk * 1.0 - (5 if face_ == 'think' else 0))
    c.translate(-540, -1580 + breathe - talk * 4 - (10 if face_ == 'yawn' else 0))
    sheet(c, oval(540, 1390, 178, 170, 5, 11), '#2d201c', 10)
    for x in (398, 682):
        sheet(c, oval(x - gx * 7, 1445, 30, 40, 1, 12), SK, 7)
        sheet(c, oval(x - gx * 7, 1447, 13, 20, 0.8, 13), SKD, 0, grain=False)
    face = jag([(420, 1330), (660, 1330), (672, 1470), (628, 1548), (572, 1584), (508, 1584), (452, 1548), (408, 1470)], 1.8, 24, 14)
    sheet(c, face, SK, 9)
    fx, fy = gx * 9, gy * 6
    for i, (x, y, r) in enumerate([(420, 1335, 58), (468, 1288, 70), (540, 1270, 76), (612, 1290, 68), (662, 1338, 56), (505, 1320, 50), (582, 1322, 48)]):
        sheet(c, oval(x + gx * 4, y, r, r * 0.88, 4, 20 + i, 30), '#3a2822' if i % 2 else '#43302a', 6)
    blink = 1.0 if (t + 0.9) % 3.1 > 0.13 else 0.08
    lid = min(st['lid'], 1.2) * blink
    for sg in (-1, 1):
        ex, ey = 540 + sg * 62 + fx, 1432 + fy
        if lid > 0.3:
            sheet(c, oval(ex, ey, 32, 34 * lid + 1, 0.7, 30 + sg), CREAM, 3, 50, False)
            c.drawCircle(ex + gx * 11, ey + gy * 9 * lid, 12 if face_ != 'wow' else 10, P(color=col(INK)))
            c.drawCircle(ex + gx * 11 - 4, ey + gy * 9 * lid - 4, 3.5, P(color=col('#ffffff')))
        else:
            arc = skia.Path(); arc.moveTo(ex - 27, ey - 2); arc.quadTo(ex, ey + 20, ex + 27, ey - 2)
            q = P(color=col(INK), stroke=9); q.setStrokeCap(skia.Paint.kRound_Cap); c.drawPath(arc, q)
        ring = skia.Path(); ring.addCircle(ex, ey, 46)
        c.drawPath(ring, P(color=col('#2f6f6a'), stroke=9))
        by = ey - 58 - st['brow']; w_ = st['worry']
        inner, outer = (ex - sg * 36, by - w_), (ex + sg * 38, by + w_ * 0.4)
        sheet(c, jag([inner, outer, (outer[0], outer[1] + 14), (inner[0], inner[1] + 14)], 1, 18, 40 + sg), '#2d201c', 3)
    c.drawLine(524 + fx, 1425 + fy, 556 + fx, 1425 + fy, P(color=col('#2f6f6a'), stroke=8))
    sheet(c, jag([(536 + fx, 1446 + fy), (556 + fx * 1.4, 1508 + fy), (522 + fx * 1.4, 1510 + fy)], 0.8, 14, 50), SKD, 4)
    mx, my = 540 + fx, 1544 + fy
    if face_ == 'yawn':
        shape = oval(mx, my + 4, 30, 34, 0.6, 51, 30)
    elif face_ == 'wince' and talk < 0.2:
        shape = jag([(mx - 38, my + 6), (mx - 14, my - 6), (mx + 12, my + 6), (mx + 38, my - 4), (mx + 36, my + 10), (mx + 12, my + 18), (mx - 14, my + 6), (mx - 36, my + 18)], 0.5, 12, 52)
    elif talk < 0.12:
        lift = 14 if face_ in ('smile', 'wow') else 3
        shape = jag([(mx - 34, my - lift), (mx - 12, my + 3), (mx + 12, my + 3), (mx + 34, my - lift), (mx + 16, my + 13), (mx - 16, my + 13)], 0.4, 12, 53)
    else:
        mh = 12 + 28 * talk
        shape = oval(mx, my, 33 - 7 * talk, mh / 2 + 3, 0.6, 51, 30)
    sheet(c, shape, '#6e2a26', 3, 50, False)
    if talk > 0.45 or face_ == 'yawn':
        c.save(); c.clipPath(shape, doAntiAlias=True)
        c.drawOval(skia.Rect(mx - 24, my + 8, mx + 24, my + 48), P(color=col('#d9746a'))); c.restore()
    c.restore()
    for n, side in enumerate((-1, 1)):
        wr, pose, hr = st['arms'][n]
        wr = (wr[0], wr[1] + breathe * 0.4)
        if held and side > 0:  # the prop goes in first, so the fingers close over it
            el, w2 = ik(*SHOULDER[side], *wr, -side)
            rot = math.degrees(math.atan2(w2[0] - el[0], el[1] - w2[1])) * 0.75 + hr * 0.5
            c.save(); c.translate(*hand_point(pose, *w2, HS, rot, True, local=(0, -130)))
            c.rotate(math.sin(t * 2.1) * 3); held(c); c.restore()
        arm(c, side, wr, pose, hr)


# ---------------- life and mood (added 2026-12-15) ----------------
def boil(t, seed=0, amp=2.4, rot=0.35, fps=8):
    """Stop-motion "boil": (dx, dy, degrees) that change `fps` times a second, like a piece re-placed by hand."""
    r = random.Random(int(t * fps) * 131 + seed)
    return r.uniform(-amp, amp), r.uniform(-amp, amp), r.uniform(-rot, rot)

def idle(c, t):
    """Weight shift of the presenter (design space, before presenter()): slow sway around the hips plus boil."""
    dx, dy, r = boil(t, 5, 1.6, 0.25)
    c.translate(540 + dx + math.sin(t * 0.9) * 12, 2100 + dy)
    c.rotate(math.sin(t * 0.9 + 0.6) * 1.3 + r); c.translate(-540, -2100)

def accents(c, t, st):
    """Cut-paper emotion marks round the head, call right after presenter() in the same transform.
    wow = burst of dashes, wince = sweat drops, think = question mark; other faces draw nothing."""
    face_, age = st['face'], st['age']
    k = ease_back(clamp((age - 0.08) / 0.24), 2.6)
    if face_ not in ('wow', 'wince', 'think') or k <= 0: return
    dx, dy, r = boil(t, 17, 2.5, 3.0, 6)
    if face_ == 'wow':
        for i, a in enumerate((-166, -142, -38, -14)):
            c.save(); c.translate(540 + dx, 1400 + dy); c.rotate(a + r * (-1) ** i)
            r0 = 222 + (i % 2) * 16; ln = (66 - (i % 3) * 8) * k
            sheet(c, jag([(r0, -8), (r0 + ln, -15), (r0 + ln, 15), (r0, 8)], 1.2, 14, 600 + i), TERRA, 5)
            c.restore()
    elif face_ == 'wince':
        for i, (x, y, s_) in enumerate(((738, 1222, 0.9), (796, 1284, 0.62), (342, 1232, 0.72))):
            fall = ((age * 0.9 + i * 0.31) % 1.0) * 26
            c.save(); c.translate(x + dx, y + fall); c.rotate(-24 if x > 540 else 24); c.scale(s_ * k, s_ * k)
            drop = skia.Path(); drop.moveTo(0, -52); drop.cubicTo(14, -22, 34, -4, 34, 16); drop.cubicTo(34, 62, -34, 62, -34, 16)
            drop.cubicTo(-34, -4, -14, -22, 0, -52); drop.close()
            sheet(c, drop, '#6fb3d6', 6); c.drawOval(skia.Rect(-20, 8, -6, 32), P(color=col('#ffffff', 170)))
            c.restore()
    else:
        c.save(); c.translate(790 + dx, 1250 + dy); c.rotate(10 + r * 2); c.scale(k, k)
        sheet(c, oval(0, 0, 64, 64, 2, 620), CREAM, 8); text(c, '?', 0, 32, 92, TERRA); c.restore()

def wash(c, hexcol, t, t0, t1, seed=700):
    """Mood change: a coloured torn sheet shoots up behind everything at t0 and drops away at t1. Draw right after BG."""
    k = ease_out(clamp((t - t0) / 0.26)) - ease_in_out(clamp((t - t1) / 0.3))
    if k <= 0.001: return
    y = lerp(H + 40, -70, k) + boil(t, seed, 2, 0)[1]
    sheet(c, jag([(20, y), (W - 20, y + 12), (W - 20, H + 120), (20, H + 120)], 9, 18, seed), '#f8f5ee', 14, 90)
    inner = jag([(30, y + 18), (W - 30, y + 30), (W - 30, H + 120), (30, H + 120)], 6, 20, seed + 1)
    sheet(c, inner, hexcol, 0)

# ---------------- opening hook (added 2026-12-16) ----------------
def hook_title(c, t, lines, end, y=250, size=128, maxw=800):
    """Big cut-paper title, already there on frame 0, leaves upwards at `end`. Draw last (on top of the card).
    lines = 1-2 short strings; the last one is terracotta. Keep it to about 5 words."""
    out = ease_in_out(clamp((t - end) / 0.28))
    if out >= 1: return
    f = skia.Font(bold, size)
    size = min(size, size * maxw / max(f.measureText(s) for s in lines))
    for i, s in enumerate(lines):
        last = i == len(lines) - 1
        k = 0.86 + 0.14 * ease_back(clamp((t - i * 0.08) / 0.3), 3)
        dx, dy, r = boil(t, 40 + i, 2.0, 0.4)
        strip(c, s, 540 + dx, y + i * size * 1.38 + dy - out * 700, size, k, (-2.5, 1.8)[i % 2] + r,
              bg=TERRA if last else CREAM, fg=CREAM if last else INK, seed=800 + i)

def closeup(c, age, fx, fy, z=2.1, hold=1.1, out=0.5):
    """Opening close-up inside a card (call first in the card's clipped inner()): starts `z` times zoomed on the
    card-space point (fx, fy), pulls back to the full picture after `hold` seconds. Card area: x 146..934, y 266..964."""
    u = ease_in_out(clamp((age - hold) / out))
    s = lerp(z * (1 + 0.08 * clamp(age / hold)), 1.0, u)  # slow push while held
    hw, hh = 394 / s, 349 / s  # half the visible area; the focus is clamped so no card edge shows
    x = clamp(fx, 146 + hw, 934 - hw); y = clamp(fy, 266 + hh, 964 - hh)
    # interpolate between "focus at card centre, scaled s" and identity
    c.translate(540, 615); c.scale(s, s); c.translate(-lerp(x, 540, u), -lerp(y, 615, u))

# ---------------- meter (added 2026-12-17) ----------------
def meter_value(t, keys):
    """keys = [(time, value 0..1)]; the needle swings to each new value with a small overshoot."""
    v = keys[0][1]
    for t0, x in keys[1:]:
        if t >= t0: v = lerp(v, x, ease_back(clamp((t - t0) / 0.55), 2.2))
    return v

def meter(c, t, value, label, x=700, y=206, r=112, age=1.0, seed=900, zones=('#3d5a80', '#e9c46a', '#b9503c')):
    """Cut-paper dial that stays on screen while the cards change and shows the one quantity of the story
    (pressure, nerve signal, speed). (x, y) = needle pivot; the default sits above the card of the 'split' layout, right of the number badge (not
    during the hook title). label = 1-2 words, left of the dial; age drives the pop-in."""
    k = ease_back(clamp(age / 0.35), 2.2)
    if k <= 0: return
    dx, dy, rr = boil(t, seed, 1.4, 0.2)
    c.save(); c.translate(x + dx, y + dy); c.rotate(rr); c.scale(k, k)
    def wedge(a0, a1, ro, ri, sd):
        arc = lambda rad, a, b: [(rad * math.cos(math.radians(lerp(a, b, i / 16))), rad * math.sin(math.radians(lerp(a, b, i / 16)))) for i in range(17)]
        return jag(arc(ro, a0, a1) + arc(ri, a1, a0), 1.2, 30, sd)
    sheet(c, jag([(-r - 24, 26)] + [((r + 24) * math.cos(math.radians(a)), (r + 24) * math.sin(math.radians(a))) for a in range(180, 361, 10)]
                 + [(r + 24, 26)], 2.2, 24, seed), CREAM, 12)
    for i, z in enumerate(zones):
        sheet(c, wedge(180 + i * 60 + 1.5, 240 + i * 60 - 1.5, r, r * 0.6, seed + 1 + i), z, 4)
    a = 180 + 180 * clamp(value, -0.04, 1.04) + math.sin(t * 9) * 0.8
    c.save(); c.rotate(a)
    sheet(c, jag([(-24, -13), (r * 0.9, -4), (r * 0.9, 4), (-24, 13)], 0.6, 20, seed + 5), INK, 6)
    c.restore()
    sheet(c, oval(0, 0, 24, 24, 0.8, seed + 6, 24), TERRA, 5)
    c.restore()
    w = skia.Font(bold, 46).measureText(label)
    strip(c, label, x - r - 64 - w / 2 + dx, y - 14 + dy, 46, k, -2, seed=seed + 7)


# ---------------- swap + bars (added 2026-12-22) ----------------
def swap(c, age, beats, draw_bg=None):
    """Hard cuts INSIDE one card (the pace of the niche: a new picture every ~1.5 s, not one picture per sentence).
    beats = [(start_age, fn, hexcol), ...]; call inside the card's clipped inner(). fn() draws one picture on top of its
    colour; a torn paper strip sweeps across the card on each cut (0.2 s). Use clearly different colours per beat,
    otherwise motion.py does not count a big change. Card area: x 146..934, y 266..964."""
    i = max(k for k, b in enumerate(beats) if b[0] <= age)
    t0, fn, hexcol = beats[i]
    c.drawRect(skia.Rect(146, 266, 934, 964), P(color=col(hexcol)))
    fn()
    if i:
        u = (age - t0) / 0.22
        if 0 <= u < 1:
            x = lerp(-60, 1000, ease_in_out(u))
            sheet(c, jag([(x - 90, 250), (x + 20, 250), (x + 20, 980), (x - 90, 980)], 7, 20, 400 + i), '#f8f5ee', 10, 70)

# ---------------- tag + hero (added 2026-12-24) ----------------
def tag(c, age, s, x, y, tx, ty, hexcol='#3d5a80', delay=0.0, size=40, seed=31):
    """Name label that points at a thing (K12 15 s "Isobutane" tag on the molecule). Paper strip with a torn pointer from
    (x, y) to the target (tx, ty); pops in with a little overshoot `delay` seconds after the card starts."""
    k = ease_back(clamp((age - delay) / 0.32))
    if k <= 0: return
    dx, dy = tx - x, ty - y; d = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / d * 11, dx / d * 11
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    sheet(c, jag([(x + nx, y + ny), (tx, ty), (x - nx, y - ny)], 1.2, 40, seed), hexcol, 5, 60)
    c.restore()
    strip(c, s, x, y, size, k, -2.0, hexcol, '#fbf8f1', seed)

def hero(c, age, fn, cx=540, cy=615, scale=1.0, delay=0.0):
    """One object alone on a colour field (K12 20 s: a single aubergine on purple). Calls fn() drawn around (0, 0); it
    pops in with overshoot and then breathes slightly so the beat never freezes. Combine with `swap` beats."""
    k = ease_back(clamp((age - delay) / 0.38)) * scale
    if k <= 0: return
    br = 1 + 0.018 * math.sin(age * 3.1)
    c.save(); c.translate(cx, cy); c.rotate(1.6 * math.sin(age * 2.2)); c.scale(k * br, k * br); fn(); c.restore()

def bars(c, age, rows, unit='', seed=500):
    """Compare amounts: each row = (label, value 0..1, hexcol, text shown at the end). The bars grow one after the
    other (0.7 s each) on a paper tray. Draw inside a card; rows 2-3 (4 is tight)."""
    n = len(rows); h = 520 / n
    for r, (lab, v, hexcol, shown) in enumerate(rows):
        y = 330 + r * h + h / 2
        k = ease_out(clamp((age - 0.25 - r * 0.7) / 0.7))
        sheet(c, rect(190, y - 44, 890, y + 44, 2, seed + r), '#efe8da', 6)
        w = max(8, 640 * v * k)
        sheet(c, jag([(200, y - 32), (200 + w, y - 32), (200 + w, y + 32), (200, y + 32)], 2.5, 20, seed + 10 + r), hexcol, 5)
        text(c, lab, 200, y - 54, 38, INK, center=False)
        if k > 0.98:
            pk = ease_back(clamp((age - 0.25 - r * 0.7 - 0.7) / 0.3), 2)
            strip(c, shown + unit, min(200 + w + 90, 800), y - 4, 52, pk, (-2, 2)[r % 2], seed=seed + 20 + r)


# ---------------- stat + flow (added 2026-12-25) ----------------
def stat(c, age, value, label, hexcol='#c65a3a', x=540, y=520, size=150, delay=0.0, unit='', fmt='{:,}'):
    """Big number that counts up (K13 22 s "180,000" on a pill, label above). Paper pill with the number in cream,
    `label` (<= 28 characters) on a strip above it. Draw inside a card; value is an int or float."""
    a = age - delay
    if a <= 0: return
    k = ease_back(clamp(a / 0.35))
    v = value * ease_out(clamp((a - 0.1) / 1.1))
    s = (fmt.format(int(round(v))) if isinstance(value, int) else fmt.format(v)) + unit
    w = max(380, 0.62 * size * len(s) + 90)
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
    sheet(c, rect(x - w / 2, y - size * 0.62, x + w / 2, y + size * 0.62, 3, 77), hexcol, 12, 80)
    text(c, s, x, y + size * 0.36, size, '#fbf8f1')
    c.restore()
    strip(c, label, x, y - size * 0.62 - 54, 44, k, -2.0, seed=78)

def flow(c, age, x0, y0, x1, y1, hexcol='#fbf8f1', n=5, size=78, speed=0.9, seed=60):
    """Chevrons that stream along a line (Z17 19-29 s: arrows on the ball and funnel, Z11 6 s). They move from
    (x0, y0) to (x1, y1) and loop, fading in/out at the ends; paper cut-outs with a slight shadow. One flow per card."""
    ang = math.atan2(y1 - y0, x1 - x0)
    for i in range(n):
        u = (age * speed + i / n) % 1.0
        a = min(1.0, 3.2 * math.sin(math.pi * u))
        if a < 0.05: continue
        px, py = lerp(x0, x1, u), lerp(y0, y1, u)
        c.save(); c.translate(px, py); c.rotate(math.degrees(ang)); c.scale(a, a)
        d = size
        pts = [(-d * .5, -d * .6), (d * .3, 0), (-d * .5, d * .6), (-d * .15, 0)]
        sheet(c, jag(pts, 0.8, 30, seed + i), hexcol, 4, 55, grain=False)
        c.restore()

# ---------------- paper foley (all noise based, no music) ----------------
rng = np.random.default_rng(7)

def band(x, lo, hi):
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    f *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4)
    return np.fft.irfft(f, len(x))

def norm(x): return x / (np.abs(x).max() + 1e-9)

def slide(d=0.38):
    n = int(SR * d); t = np.linspace(0, 1, n)
    x = band(rng.standard_normal(n), 900, 6500)
    grain = np.repeat(rng.uniform(0.35, 1.0, n // 180 + 1), 180)[:n]
    return norm(x * grain * np.sin(np.pi * t ** 0.7) ** 1.6)

def rustle(d=0.22):
    n = int(SR * d); x = np.zeros(n)
    for _ in range(26):
        s = rng.integers(0, n - 500); ln = rng.integers(80, 420)
        x[s:s + ln] += rng.standard_normal(ln) * np.hanning(ln) * rng.uniform(0.2, 1)
    return norm(band(x, 1500, 9000))

def pop():
    n = int(SR * 0.22); t = np.arange(n) / SR
    f = 520 * np.exp(-t * 22) + 110
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 24) + band(rng.standard_normal(n), 1200, 5000) * np.exp(-t * 160) * 0.25)

