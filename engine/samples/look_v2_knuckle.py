"""Look-v2 sample: first 21 s of ep_097 with the same audio.
python3 engine/samples/look_v2_knuckle.py <audio_source.mp4> <out.mp4> [still t1,t2,...]"""
import sys, os, math, random, subprocess
import skia
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog
from look import *

FPS, DUR = 30, 21.13
SKIN = ('#ffd9b8', '#f0b08a', '#a9604f')

ROOM = bokeh_plate('#20406e', '#7a3b63', ['#ffb45c', '#ff6f91', '#5fd0ff', '#ffe08a'], seed=4)
TISSUE = bokeh_plate('#3a1248', '#140a2c', ['#8a2a66', '#5b2a90', '#c2476a', '#2a3a90'], seed=9, n=34)
VOID = bokeh_plate('#0b1038', '#05051a', ['#2b4bd0', '#6a2bd0', '#127a9a'], seed=12, n=18)
OVER = overlay_plate()


def capsule(x0, y0, r0, x1, y1, r1):
    a = math.atan2(y1 - y0, x1 - x0); n = a + math.pi / 2
    p = skia.Path()
    p.addCircle(x0, y0, r0); q = skia.Path(); q.addCircle(x1, y1, r1)
    body = skia.Path()
    body.moveTo(x0 + math.cos(n) * r0, y0 + math.sin(n) * r0); body.lineTo(x1 + math.cos(n) * r1, y1 + math.sin(n) * r1)
    body.lineTo(x1 - math.cos(n) * r1, y1 - math.sin(n) * r1); body.lineTo(x0 - math.cos(n) * r0, y0 - math.sin(n) * r0); body.close()
    return union(body, p, q)


def union(*paths):
    out = paths[0]
    for p in paths[1:]:
        out = skia.Op(out, p, skia.PathOp.kUnion_PathOp)
    return out


FINGERS = [  # base, middle joint, tip, radii
    ((352, 1180), (300, 880), (268, 640), 84, 70, 56),
    ((500, 1140), (488, 790), (478, 500), 92, 76, 60),
    ((652, 1150), (684, 810), (706, 540), 90, 74, 58),
    ((790, 1200), (864, 950), (914, 760), 76, 62, 50),
]


def finger_pts(i, lift):
    b, m, t, r0, r1, r2 = FINGERS[i]
    m = (m[0], m[1] - lift * 0.35); t = (t[0], t[1] - lift)
    return b, m, t, r0, r1, r2


def hand(c, lift=0.0, pulled=1):
    parts = []
    for i in range(4):
        b, m, t, r0, r1, r2 = finger_pts(i, lift if i == pulled else 0)
        parts += [capsule(*b, r0, *m, r1), capsule(*m, r1, *t, r2)]
    palm = skia.Path()
    palm.moveTo(270, 1150); palm.cubicTo(360, 1060, 780, 1050, 862, 1180)
    palm.cubicTo(900, 1330, 800, 1560, 760, 2300); palm.lineTo(320, 2300)
    palm.cubicTo(340, 1640, 230, 1330, 270, 1150); palm.close()
    thumb = union(capsule(360, 1560, 130, 190, 1290, 90), capsule(190, 1290, 90, 130, 1080, 62))
    whole = union(palm, thumb, *parts)
    shaded(c, whole, *SKIN, rim='#ffe9c9', depth=46)
    speckle(c, whole, 3, '#b86a55', n=900, r=(1.5, 4), a=46)
    c.save(); c.clipPath(whole, doAntiAlias=True)
    for i in range(4):
        b, m, t, r0, r1, r2 = finger_pts(i, lift if i == pulled else 0)
        # tendon highlight, knuckle bumps, skin folds
        c.drawLine(b[0], b[1] + 260, b[0], b[1] + 30, P(color=col('#ffe2c4', 90), stroke=30, blur=18))
        glow(c, b[0] - 10, b[1] - 6, r0 * 1.0, '#e2775f', 110)
        glow(c, b[0] - 26, b[1] - 30, r0 * 0.55, '#ffe2c4', 150)
        for k, (jx, jy, jr) in enumerate([(m[0], m[1], r1), (b[0], b[1] + 8, r0)]):
            for j in range(3 if k == 0 else 1):
                a = skia.Path(); yy = jy - 16 + j * 17
                a.moveTo(jx - jr * 0.55, yy + 6); a.quadTo(jx, yy - 12, jx + jr * 0.55, yy + 6)
                c.drawPath(a, P(color=col('#a9604f', 130), stroke=5))
    c.restore()
    for i in range(4):  # nails
        b, m, t, r0, r1, r2 = finger_pts(i, lift if i == pulled else 0)
        ang = math.degrees(math.atan2(t[1] - m[1], t[0] - m[0])) + 90
        c.save(); c.translate(lerp(m[0], t[0], 0.93), lerp(m[1], t[1], 0.93)); c.rotate(ang)
        nail = skia.Path(); nail.addRoundRect(skia.Rect(-r2 * 0.62, -r2 * 0.92, r2 * 0.62, r2 * 0.75), r2 * 0.6, r2 * 0.6)
        shaded(c, nail, '#ffe6e2', '#f4a9a4', '#c46a70', depth=14, shadow=False, outline='#a9604f')
        c.drawOval(skia.Rect(-r2 * 0.34, -r2 * 0.66, -r2 * 0.06, -r2 * 0.1), P(color=col('#ffffff', 190), blur=4))
        c.restore()


def helper_hand(c, x, y):
    """Thumb and forefinger of the other hand, pinching a fingertip at (x, y)."""
    index = union(capsule(x + 60, y - 30, 56, x + 260, y - 120, 80), capsule(x + 260, y - 120, 80, x + 760, y + 20, 150))
    shaded(c, index, *SKIN, rim='#ffe9c9', depth=34)
    thumb = union(capsule(x + 44, y + 74, 62, x + 250, y + 190, 92), capsule(x + 250, y + 190, 92, x + 780, y + 200, 190))
    shaded(c, thumb, *SKIN, rim='#ffe9c9', depth=34)


def burst(c, x, y, age, s=1.0):
    if age < 0 or age > 0.9: return
    k = ease_out(clamp(age / 0.5)); a = int(255 * (1 - clamp(age / 0.9)))
    glow(c, x, y, 260 * s * (0.5 + k), '#fff3b0', int(a * 0.8))
    for j in range(3):
        rr = (60 + 250 * k - j * 46) * s
        if rr > 8: c.drawCircle(x, y, rr, P(color=col('#ffffff', a), stroke=(16 - j * 4) * s))
    for j in range(14):
        an = j / 14 * math.tau + 0.2
        c.drawLine(x + math.cos(an) * (90 + 200 * k) * s, y + math.sin(an) * (90 + 200 * k) * s,
                   x + math.cos(an) * (130 + 290 * k) * s, y + math.sin(an) * (130 + 290 * k) * s,
                   P(color=col('#ffd93d', a), stroke=14 * s))


def bone(top, gap=0.0, t=0.0):
    """Bone end pointing down (top=True) or up. Joint line at y=960."""
    p = skia.Path()
    if top:
        e = 930 - gap
        p.moveTo(440, -500); p.lineTo(640, -500); p.cubicTo(625, e - 420, 640, e - 300, 760, e - 180)
        p.cubicTo(850, e - 80, 800, e + 20, 690, e); p.cubicTo(620, e - 22, 590, e + 6, 540, e - 14)
        p.cubicTo(490, e + 6, 460, e - 22, 390, e); p.cubicTo(280, e + 20, 230, e - 80, 320, e - 180)
        p.cubicTo(440, e - 300, 455, e - 420, 440, -500)
    else:
        e = 1000 + gap
        p.moveTo(440, 2500); p.lineTo(640, 2500); p.cubicTo(625, e + 420, 640, e + 300, 750, e + 190)
        p.cubicTo(850, e + 80, 820, e - 40, 720, e - 6); p.cubicTo(640, e + 34, 440, e + 34, 360, e - 6)
        p.cubicTo(260, e - 40, 230, e + 80, 330, e + 190); p.cubicTo(440, e + 300, 455, e + 420, 440, 2500)
    p.close(); return p


def joint(c, t, gap=0.0, dark=0.0, gas=0.0, gather=0.0, cavity=0.0):
    sac = skia.Path()
    sac.moveTo(360, 560); sac.cubicTo(60, 700 - gap * 0.3, 40, 1230, 370, 1400 + gap * 0.3)
    sac.lineTo(710, 1400 + gap * 0.3); sac.cubicTo(1040, 1230, 1020, 700 - gap * 0.3, 720, 560); sac.close()
    glow(c, 540, 970, 760, '#ff6f91', 80)
    shaded(c, sac, '#ff9db4', '#d9567f', '#6e1f52', rim='#ffd0dc', depth=60)
    inner = skia.Path(); inner.addOval(skia.Rect(150, 690 - gap * 0.3, 930, 1270 + gap * 0.3))
    c.drawPath(inner, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
        skia.Point(470, 880), 520, [col('#ffe9a0'), col('#f2a93b'), col('#8a3d2a')], [0, 0.55, 1])))
    c.save(); c.clipPath(inner, doAntiAlias=True)
    for k in range(4):  # flowing streaks in the fluid
        p = skia.Path(); y = 790 + k * 120 + math.sin(t * 1.6 + k) * 22
        p.moveTo(120, y); p.cubicTo(380, y - 70 + math.sin(t * 2 + k) * 40, 700, y + 80, 960, y - 10)
        c.drawPath(p, P(color=col('#fff6c8', 80), stroke=26, blur=16))
    motes(c, t, 11, 70, (150, 690, 930, 1280), '#fff6c8', r=(3, 9), speed=55, a=200)
    if dark: c.drawColor(col('#2a0d3a', int(190 * dark)))
    c.restore()
    for top in (True, False):
        b = bone(top, gap, t)
        shaded(c, b, '#fffaf0', '#e9dcc3', '#9c8a7c', depth=52)
        speckle(c, b, 21 if top else 22, '#b7a48c', n=520, r=(2, 8), a=110)
        e = 930 - gap if top else 1000 + gap; sg = -1 if top else 1
        cap = skia.Path()
        if top:
            cap.moveTo(370, e - 34); cap.quadTo(460, e - 58, 540, e - 40); cap.quadTo(620, e - 58, 710, e - 34)
            cap.cubicTo(760, e + 6, 690, e + 16, 660, e + 2); cap.cubicTo(620, e - 14, 590, e + 6, 540, e - 14)
            cap.cubicTo(490, e + 6, 460, e - 14, 420, e + 2); cap.cubicTo(390, e + 16, 320, e + 6, 370, e - 34)
        else:
            cap.moveTo(345, e - 6); cap.cubicTo(440, e + 34, 640, e + 34, 735, e - 6)
            cap.cubicTo(780, e + 30, 700, e + 56, 540, e + 62); cap.cubicTo(380, e + 56, 300, e + 30, 345, e - 6)
        cap.close()
        shaded(c, cap, '#f0fbff', '#9fdcf5', '#4d86bd', depth=16, shadow=False)
    rnd = random.Random(33)
    for i in range(46):  # dissolved gas
        x, y, ph = rnd.uniform(200, 880), rnd.uniform(935 - gap * 0.7, 1000 + gap * 0.7), rnd.uniform(0, 6.3)
        x += math.sin(t * 2.3 + ph) * 16; y += math.cos(t * 2.9 + ph) * 12
        x = lerp(x, 540, gather * 0.82); y = lerp(y, 965, gather * 0.82)
        if gas <= i / 46: continue
        glow(c, x, y, 30, '#6ff3ff', 150); c.drawCircle(x, y, 9, P(color=col('#e8feff')))
    if cavity > 0:
        r = 118 * ease_back(clamp(cavity), 2.0)
        glow(c, 540, 965, r * 2.2, '#8ff6ff', 170)
        c.drawCircle(540, 965, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
            skia.Point(505, 925), r * 1.5, [col('#ffffff'), col('#9be9ff', 220), col('#2a7fb8', 235)], [0, 0.35, 1])))
        c.drawCircle(540, 965, r, P(color=col('#ffffff', 230), stroke=7))
        c.drawOval(skia.Rect(540 - r * 0.55, 965 - r * 0.68, 540 - r * 0.1, 965 - r * 0.38), P(color=col('#ffffff'), blur=3))


def shot(c, i, u, t):
    """u = 0..1 progress inside shot i."""
    e = ease_in_out(u)
    if i == 0:
        plate(c, ROOM, -40 * u, 0, 1.0 + 0.06 * u)
        motes(c, t, 2, 40, (0, 0, W, H), '#ffe6b0', r=(3, 12), speed=60, a=130, blur=3)
        lift = 70 * ease_back(prog(t, 0.35, 0.25), 3.0)
        c.save(); camera(c, 540, 1010 - 110 * e, 0.98 + 0.2 * e, rot=-7 + 5 * e, shake=14 * max(0, 1 - abs(t - 0.6) / 0.25), t=t)
        hand(c, lift); b, m, tip, *_ = finger_pts(1, lift); helper_hand(c, tip[0] + 10, tip[1] + 40)
        burst(c, b[0], b[1] - 20, t - 0.55)
        c.restore()
    elif i == 1:
        plate(c, ROOM, 60, -40, 1.25 + 0.05 * u)
        c.save(); camera(c, 560 - 40 * e, 1150 - 40 * e, 1.9 + 0.5 * e, rot=4 - 6 * e)
        hand(c)
        sweep = ease_in_out(prog(u, 0.1, 0.7))
        cx, cy = 500, 1150; R = 250 * sweep
        if R > 4:
            lens = skia.Path(); lens.addCircle(cx, cy, R)
            c.save(); c.clipPath(lens, doAntiAlias=True); c.drawColor(col('#071a3f', 235))
            c.translate(cx, cy); c.scale(0.5, 0.5); c.translate(-540, -965)
            joint(c, t, gas=1.0)
            c.restore()
            c.drawCircle(cx, cy, R, P(color=col('#7ff3ff', 120), stroke=26, blur=14))
            c.drawCircle(cx, cy, R, P(color=col('#ffffff'), stroke=7))
        c.restore()
    elif i == 2:
        plate(c, VOID, 0, 80 * u, 1.05 + 0.2 * u)
        motes(c, t, 5, 80, (0, 0, W, H), '#9bd8ff', r=(2, 8), speed=130, a=160)
        c.save(); camera(c, 540, 965, 0.55 + 0.75 * e * e, rot=10 * (1 - e), shake=12 * max(0, 1 - abs(t - 4.95) / 0.3), t=t)
        joint(c, t, gas=1.0); burst(c, 540, 965, t - 4.85, 1.5)
        c.restore()
    elif i == 3:
        plate(c, TISSUE, 0, -60 * u, 1.05)
        c.save(); camera(c, 540, 965, 0.84 + 0.16 * e, rot=-3 + 3 * e)
        joint(c, t, gas=0.25); c.restore()
        motes(c, t, 6, 16, (0, 0, W, H), '#ff9db4', r=(14, 38), speed=60, a=90, blur=14)
    elif i == 4:
        plate(c, TISSUE, -80, 0, 1.4)
        c.save(); camera(c, 340 + 190 * e, 975, 2.1 + 0.25 * u, rot=5)
        joint(c, t * 1.6, gas=0.3); c.restore()
        motes(c, t, 7, 20, (0, 0, W, H), '#ffe9a0', r=(12, 40), speed=110, a=110, blur=10)
    elif i == 5:
        plate(c, TISSUE, 40, 40, 1.2)
        wob = math.sin((t - 10.4) * 3.4)
        c.save(); camera(c, 540, 960, 1.25 - 0.12 * u, rot=-4)
        c.translate(540, 965); c.rotate(9 * wob); c.translate(-540, -965)
        joint(c, t, gas=0.4); c.restore()
    elif i == 6:
        plate(c, TISSUE, 0, 90, 1.5)
        c.save(); camera(c, 640 - 140 * e, 968, 2.0 + 0.7 * e, rot=-6 + 4 * u)
        joint(c, t, gas=ease_out(prog(u, 0.0, 0.6))); c.restore()
    elif i == 7:
        plate(c, ROOM, -90 + 60 * u, 30, 1.15)
        motes(c, t, 2, 34, (0, 0, W, H), '#ffe6b0', r=(3, 12), speed=60, a=130, blur=3)
        lift = 130 * ease_in_out(prog(t, 14.9, 1.3))
        c.save(); camera(c, 560, 830 - 90 * e, 1.3 + 0.15 * u, rot=8 - 5 * e)
        hand(c, lift); b, m, tip, *_ = finger_pts(1, lift); helper_hand(c, tip[0] + 10, tip[1] + 40)
        c.restore()
    elif i == 8:
        gap = 120 * ease_in_out(prog(u, 0.1, 0.8))
        plate(c, TISSUE, 0, 0, 1.1 + 0.06 * u)
        c.save(); camera(c, 540, 965, 0.9 + 0.22 * e, shake=4, t=t)
        joint(c, t, gap=gap, gas=1.0)
        for sg in (-1, 1):
            y = 965 + sg * (330 + gap); x = 930
            p = skia.Path(); p.moveTo(x, y - sg * 90); p.lineTo(x, y + sg * 50)
            p.moveTo(x - 45, y + sg * 5); p.lineTo(x, y + sg * 55); p.lineTo(x + 45, y + sg * 5)
            c.drawPath(p, P(color=col('#1a0b2e', 150), stroke=44)); c.drawPath(p, P(color=col('#7ff3ff'), stroke=24))
        c.restore()
    else:
        k = prog(t, 18.4, 1.2)
        plate(c, VOID, 0, 0, 1.3 - 0.15 * u)
        shake = 3 + 16 * max(0, 1 - abs(t - 19.55) / 0.3)
        c.save(); camera(c, 540, 965, 1.05 + 0.75 * e * e, rot=-5 * e, shake=shake, t=t)
        joint(c, t, gap=130 + 40 * e, dark=ease_in_out(k), gas=1.0, gather=ease_in_out(prog(t, 18.7, 0.9)),
              cavity=prog(t, 19.55, 0.45))
        burst(c, 540, 965, t - 19.6, 1.6)
        c.restore()
        for j in range(26):  # suction streaks toward the middle
            an = j * 2.4; ph = (t * 1.8 + j * 0.37) % 1
            r0 = 900 - 620 * ph
            c.drawLine(W / 2 + math.cos(an) * r0, 960 + math.sin(an) * r0, W / 2 + math.cos(an) * (r0 - 90),
                       960 + math.sin(an) * (r0 - 90), P(color=col('#8ff6ff', int(150 * ph * k)), stroke=7))


CUTS = [0.0, 1.9, 3.9, 6.13, 8.4, 10.4, 12.2, 14.5, 16.5, 18.2, DUR]
CAPS = [(0.1, 'Cracking your knuckles?'), (1.3, 'NO arthritis,'), (2.6, 'studies suggest.'), (4.04, 'So what is'), (4.8, 'that POP?'),
        (6.48, 'Each knuckle sits'), (7.7, 'in a sealed CAPSULE'), (9.0, 'of slippery FLUID.'), (10.39, 'It oils the joint,'),
        (12.1, 'and holds GAS.'), (14.85, 'Pull the finger:'), (16.3, 'bones move APART.'), (18.23, 'Inside, pressure'),
        (19.3, 'suddenly DROPS.')]


def frame(c, t):
    i = max(k for k in range(len(CUTS) - 1) if t >= CUTS[k] - 1e-6)
    u = clamp((t - CUTS[i]) / (CUTS[i + 1] - CUTS[i]))
    c.save()
    since = t - CUTS[i]
    if i > 0 and since < 0.16:  # short zoom punch on every cut
        z = 1 + 0.07 * (1 - since / 0.16); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    shot(c, i, u, t)
    c.restore()
    c.drawImage(OVER, 0, 0)
    if t < 2.7: sticker(c, ['Arthritis?', 'Probably NOT!'], t if t < 2.45 else 0.35 * (2.7 - t) / 0.25)
    for k, (start, text) in enumerate(CAPS):
        end = CAPS[k + 1][0] if k + 1 < len(CAPS) else DUR
        if start <= t < end:
            caption_small(c, text.split(), t - start)


def main():
    audio, out = sys.argv[1], sys.argv[2]
    surf = skia.Surface(W, H)
    if len(sys.argv) > 3:
        for t in map(float, sys.argv[3].split(',')):
            frame(surf.getCanvas(), t); surf.makeImageSnapshot().save(f'{out}_{t:.2f}.png', skia.kPNG)
        return
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-t', str(DUR), '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18',
                           '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                           '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        frame(surf.getCanvas(), n / FPS)
        ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == '__main__':
    main()
