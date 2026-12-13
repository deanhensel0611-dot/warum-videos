"""Episode 100 (EN, general audience, look v2): How do wet dogs shake themselves dry?
Facts checked (Dickerson, Mills & Hu 2012, J R Soc Interface "Wet mammals shake at tuned frequencies to dry";
Nature news 2012; EarthSky summary of the study):
- Furry mammals can shake themselves about 70 % dry within seconds.
- Shake frequency falls with size: mice ~30 per second, dogs ~4.5-8, bears ~4.
- Forces of roughly 10-70 times gravity (Labradors ~15, mice ~70).
- Loose skin: in Labradors the skin swings up to ~60 degrees while the backbone moves only ~30, whipping water off.
- Why: wet fur conducts heat well; a wet 60 lb dog with 1 lb of water would use about 20 % of its daily calories to
  air-dry. Animals close their eyes while shaking.

Treatment:
1. Candidates: (a) slow-motion anatomy of one shake; (b) size ladder mouse -> dog -> bear; (c) washing machine
   comparison. Chosen (a) with (b) as the wild part and (c) as the everyday analogy.
2. Arc: shake in progress -> why it matters (cold) -> loose skin (aha) -> droplets fly -> forces -> size ladder -> dry
   dog, calm.
3. Benchmark: slow-motion animal footage - learn timing of skin lag; copy nothing.
4. Signature shot: cross-section of the body, the backbone turning a little while the skin swings twice as far and
   flings water away.
5. Camera: tight on the face, wide splash, cut-away, side-by-side.
6. Not yesterday's film: bright garden, big motion, no chemistry.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font


def ground(c, y=1360, a='#8fd06a', b='#2f6a2c'):
    c.drawRect(skia.Rect(-600, y, 1700, 2700), grad(0, y, 0, y + 700, [col(a), col(b)]))
    rnd = random.Random(8)
    for i in range(110):
        x, yy = rnd.uniform(-500, 1600), rnd.uniform(y + 6, y + 420)
        line(c, x, yy, x + rnd.uniform(-14, 14), yy - rnd.uniform(16, 46), '#c6f27a', 6, 150)


def tub(c, x, y, t, front=True):
    body = path(('M', x - 420, y), ('L', x + 420, y), ('Q', x + 390, y + 300, x + 250, y + 320), ('L', x - 250, y + 320), ('Q', x - 390, y + 300, x - 420, y), ('Z',))
    shaded(c, body, '#e8f4ff', '#9cc0e8', '#46689c', depth=40)
    line(c, x - 440, y, x + 440, y, '#ffffff', 40)
    rnd = random.Random(4)
    for i in range(26):
        bx = x + rnd.uniform(-400, 400); by = y - 14 + math.sin(t * 3 + i) * 8; r = rnd.uniform(16, 46)
        c.drawCircle(bx, by, r, radial(bx - r * 0.3, by - r * 0.4, r * 1.6, ['#ffffff', '#eaf6ff', '#b8d8f4']))


def d_shake(c, t, s, u):
    ground(c)
    dog_front(c, 540, 850, 1.12, t, shake=1.0, wet=1.0)


def d_shake_close(c, t, s, u):
    dog_front(c, 540, 1000, 1.9, t, shake=1.0, wet=1.0)


def d_person_splash(c, t, s, u):
    ground(c)
    dog_front(c, 800, 1010, 0.62, t, shake=1.0, wet=1.0)
    person(c, 270, 800, t, 0.82, expr='wince', prev='surprised', k=prog(s, 0.5, 0.2), look=(0.9, 0.3))
    rnd = random.Random(5)
    for i in range(26):
        v = (s * 1.6 + rnd.random()) % 1
        x = lerp(720, 120 + rnd.uniform(0, 300), v); y = lerp(1000, 640 + rnd.uniform(0, 500), v) - math.sin(v * math.pi) * 180
        c.drawCircle(x, y, rnd.uniform(8, 17), P(color=col('#e8f8ff', 230)))


def d_tub(c, t, s, u):
    ground(c, 1420, '#c6a478', '#6a4a30')
    dog_front(c, 540, 850, 0.95, t, shake=0.0, wet=1.0, eyes=True)
    tub(c, 540, 1280, t)
    water_drip(c, t, 330, 750, 800, 1260, n=18)


def d_cold(c, t, s, u):
    c.drawRect(skia.Rect(-600, -600, 1700, 2700), P(color=col('#10224a', 150)))
    ground(c, 1420, '#e8f0ff', '#8fa8d8')
    j = math.sin(t * 46) * 6
    dog_front(c, 540 + j, 900, 1.0, t, shake=0.0, wet=1.0, eyes=True)
    water_drip(c, t, 320, 760, 780, 1500, n=16)
    motes(c, t, 77, 60, (-100, 0, 1180, 1900), '#ffffff', r=(3, 10), speed=-90, a=220)


def thermo(c, x, y, level):
    shaded(c, union(rrect(x - 46, y - 330, x + 46, y + 140, 46), oval(x, y + 170, 90)), '#ffffff', '#dfe8fa', '#8a9ac0', depth=18)
    c.drawCircle(x, y + 170, 60, P(color=col('#ff4a5a')))
    h = 380 * level
    c.drawRoundRect(skia.Rect(x - 20, y + 140 - h, x + 20, y + 170), 20, 20, P(color=col('#ff4a5a')))


def d_heat(c, t, s, u):
    ground(c, 1420, '#e8f0ff', '#8fa8d8')
    dog_front(c, 420, 930, 0.85, t, shake=0.0, wet=1.0, eyes=True)
    lv = lerp(0.95, 0.25, ease_in_out(prog(s, 0.1, 1.6)))
    thermo(c, 880, 1000, lv)
    for i in range(14):
        v = (s * 0.7 + i / 14) % 1
        a = i / 14 * math.tau
        x = 420 + math.cos(a) * (200 + 300 * v); y = 900 + math.sin(a) * (220 + 260 * v)
        glow(c, x, y, 40, '#ff8a4a', int(220 * (1 - v)))
    tag(c, 'heat escapes', 450, 520, age=s - 0.4)


def plate_food(c, x, y, t, k):
    c.drawOval(skia.Rect(x - 300, y - 80, x + 300, y + 130), P(color=col('#000000', 70), blur=20))
    shaded(c, oval(x, y, 300, 100), '#ffffff', '#dfe4f2', '#8a92b0', depth=20)
    rnd = random.Random(2)
    pts = [(x + rnd.uniform(-190, 190), y - 40 - rnd.uniform(0, 90) * (1 - abs(rnd.uniform(-0.6, 0.6)))) for _ in range(60)]
    for i, (px, py) in enumerate(pts):
        gone = k * 60 > i
        if gone and i < 12: continue
        c.drawCircle(px, py, 30, radial(px - 10, py - 10, 46, ['#ffcf8a', '#a8642c', '#5a3010']))


def d_fuel(c, t, s, u):
    plate_food(c, 540, 1180, t, ease_in_out(prog(s, 0.2, 1.8)))
    dog_front(c, 540, 780, 0.72, t, shake=0.0, wet=0.6, eyes=True)
    k = ease_in_out(prog(s, 0.4, 1.2))
    box = skia.Rect(740, 420, 1000, 680)
    c.drawCircle(870, 550, 140, P(color=col('#ffffff')))
    c.drawArc(box, -90, 72 * k, True, P(color=col('#ff5c85')))
    f = font(58); w = f.measureText('20%')
    if k > 0.6: c.drawString('20%', 870 - w / 2, 750, f, P(color=col('#ffffff')))
    tag(c, 'just to air-dry', 370, 500, age=s - 0.7)


def d_clock(c, t, s, u):
    ground(c)
    dog_front(c, 540, 1000, 0.85, t, shake=1.0, wet=max(0.15, 1 - s / 2.2))
    x, y = 540, 500
    shaded(c, oval(x, y, 190), '#ffffff', '#e8ecf8', '#8a92b8', depth=30)
    for i in range(12):
        a = i / 12 * math.tau
        line(c, x + math.cos(a) * 140, y + math.sin(a) * 140, x + math.cos(a) * 165, y + math.sin(a) * 165, '#1b2a4a', 9)
    a = -math.pi / 2 + s * 1.9
    line(c, x, y, x + math.cos(a) * 140, y + math.sin(a) * 140, '#ff3d6e', 16); c.drawCircle(x, y, 20, P(color=col('#1b2a4a')))


def d_meter70(c, t, s, u):
    ground(c)
    dog_front(c, 370, 960, 0.85, t, shake=1.0, wet=0.8)
    k = ease_out(prog(s, 0.1, 1.3))
    x0, x1, y0, y1 = 800, 940, 520, 1260
    shaded(c, rrect(x0, y0, x1, y1, 70), '#ffffff', '#dfe8fa', '#8a9ac0', depth=20)
    h = (y1 - y0 - 30) * 0.7 * k
    c.drawRoundRect(skia.Rect(x0 + 18, y1 - 15 - h, x1 - 18, y1 - 15), 52, 52, grad(0, y1 - h, 0, y1, [col('#8fe0ff'), col('#1a6ad0')]))
    f = font(104); tx = f'{int(round(70 * k))}%'; w = f.measureText(tx)
    c.drawString(tx, 870 - w / 2, 470, f, P(color=col('#10203a'), stroke=18)); c.drawString(tx, 870 - w / 2, 470, f, P(color=col('#ffffff')))
    tag(c, 'water gone', 800, 340, age=s - 0.4)


def cross(c, t, s, wob=1.0, labels=True, drops=True):
    """Body cross-section: backbone turns ~30 deg, skin swings ~60 deg, water flies."""
    w = math.tau * 1.1
    spine = math.radians(30) * math.sin(t * w) * wob
    skin = math.radians(60) * math.sin(t * w - 0.5) * wob
    cx, cy = 540, 960
    pts = []
    for i in range(72):
        a = i / 72 * math.tau
        rr = 380 + 22 * math.sin(a * 3 + skin * 3) + 14 * math.sin(a * 7 - skin * 5)
        aa = a + skin * (0.7 + 0.3 * math.sin(a * 2))
        pts.append((cx + math.cos(aa) * rr, cy + math.sin(aa) * rr))
    fur = fur_edge(pts, 13, 34)
    shaded(c, fur, '#d99a58', '#9a5c28', '#4a2710', rim='#ffd9a0', depth=50)
    inner = oval(cx, cy, 300)
    c.drawPath(inner, radial(cx - 100, cy - 120, 460, ['#ffd0c0', '#e87878', '#9a3048']))
    rnd = random.Random(31)
    for i in range(16):   # loose connective strands between skin and body
        a = i / 16 * math.tau
        line(c, cx + math.cos(a + spine) * 230, cy + math.sin(a + spine) * 230, cx + math.cos(a + skin) * 298, cy + math.sin(a + skin) * 298, '#fff0e0', 7, 180)
    shaded(c, oval(cx, cy, 230), '#ff9a9a', '#c84a5a', '#6a1a30', depth=30, shadow=False)
    c.save(); c.translate(cx, cy); c.rotate(math.degrees(spine))
    vert = union(oval(0, -110, 78), rrect(-26, -230, 26, -150, 20), rrect(-140, -130, 140, -90, 20))
    shaded(c, vert, '#fffaf0', '#e9dcc3', '#9c8a7c', depth=20)
    c.drawCircle(0, -112, 26, P(color=col('#c84a5a')))
    c.restore()
    if drops:
        for i in range(70):
            a = rnd.uniform(0, math.tau); v = (t * rnd.uniform(0.9, 1.5) + rnd.random()) % 1
            r0 = 410; aa = a + skin
            px = cx + math.cos(aa) * (r0 + 330 * v) - math.sin(aa) * 190 * v * math.cos(t * w)
            py = cy + math.sin(aa) * (r0 + 330 * v) + math.cos(aa) * 190 * v * math.cos(t * w)
            c.drawCircle(px, py, rnd.uniform(7, 15), P(color=col('#e8f8ff', int(255 * (1 - v)))))
    if labels:
        tag(c, 'loose SKIN: big swing', 540, 470, 650, 610, s - 0.2)
        tag(c, 'backbone: small turn', 540, 1210, 540, 880, s - 0.7)


def d_cross(c, t, s, u): cross(c, t, s)
def d_cross_nolabel(c, t, s, u): cross(c, t, s, labels=False)


def d_angles(c, t, s, u):
    """Two dials: 30 degrees vs 60 degrees."""
    for x, y, amp, colr, name, val in ((540, 640, 30, '#ffd23f', 'backbone', '30°'), (540, 1100, 60, '#ff5c85', 'skin', '60°')):
        shaded(c, oval(x, y, 210), '#ffffff', '#e2e8f8', '#8a92b8', depth=30)
        sw = math.sin(t * 8) * amp
        arc = skia.Path(); arc.moveTo(x, y); arc.arcTo(skia.Rect(x - 180, y - 180, x + 180, y + 180), -90 - amp, amp * 2, False); arc.close()
        c.drawPath(arc, P(color=col(colr, 110)))
        a = math.radians(-90 + sw)
        line(c, x, y, x + math.cos(a) * 180, y + math.sin(a) * 180, '#1b2a4a', 26); c.drawCircle(x, y, 28, P(color=col('#1b2a4a')))
        tag(c, f'{name} ~{val}', x, y + 110, age=s - 0.2)


def mouse(c, x, y, s, t, shake=1.0):
    ph = math.sin(t * 60) * shake
    c.save(); c.translate(x + ph * 7, y); c.scale(s, s); c.rotate(ph * 8)
    stroke(c, path(('M', 90, 90), ('C', 260, 140, 250, -20, 330, -10)), '#e8a0a8', 20)
    shaded(c, oval(0, 60, 130, 105), '#e0dce8', '#9a94ac', '#4a4660', depth=28)
    for sg in (-1, 1):
        shaded(c, oval(sg * 90, -115, 66), '#e0dce8', '#9a94ac', '#4a4660', depth=14, shadow=False)
        c.drawCircle(sg * 90, -112, 38, P(color=col('#f0a8b8')))
    shaded(c, oval(0, -40, 110, 95), '#e8e4f0', '#a49eb6', '#524e68', depth=26, shadow=False)
    for sg in (-1, 1): stroke(c, path(('M', sg * 58, -56), ('Q', sg * 40, -40, sg * 22, -56)), '#241830', 10)
    c.drawCircle(0, -4, 18, P(color=col('#e8707c')))
    c.restore()


def bear(c, x, y, s, t, shake=1.0):
    dog_front(c, x, y, s, t, shake=shake, wet=1.0, hz=4.0, fur=('#8a6a50', '#4f3626', '#24150c'), drops=True)
    c.save(); c.translate(x, y); c.scale(s, s)
    ph = math.sin(t * math.tau * 4.0) * shake
    c.translate(ph * 60, -40); c.rotate(ph * 17, 0, -60)
    for sg in (-1, 1):
        shaded(c, oval(sg * 165, -270, 72), '#8a6a50', '#4f3626', '#24150c', depth=16, shadow=False)
        c.drawCircle(sg * 165, -268, 34, P(color=col('#a87868')))
    c.restore()


def freq_tag(c, x, y, n, age):
    k = ease_back(clamp(age / 0.3), 2.0)
    if age <= 0 or k <= 0: return
    f = font(120); w = f.measureText(n)
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawString(n, -w / 2, 0, f, P(color=col('#1b0a20'), stroke=22)); c.drawString(n, -w / 2, 0, f, P(color=col('#ffd93d')))
    c.restore()


def d_mouse(c, t, s, u):
    ground(c, 1160)
    mouse(c, 540, 1000, 1.7, t)
    water_drip(c, t * 3, 200, 880, 850, 1150, n=16)
    freq_tag(c, 540, 600, '~30×', s - 0.2)
    tag(c, 'shakes per second', 540, 690, age=s - 0.4)


def d_dogfreq(c, t, s, u):
    ground(c)
    dog_front(c, 540, 1050, 0.9, t, shake=1.0, wet=1.0)
    freq_tag(c, 540, 580, '~4.5×', s - 0.2)
    tag(c, 'Labrador, per second', 540, 680, age=s - 0.4)


def d_bear(c, t, s, u):
    ground(c)
    bear(c, 540, 1000, 1.05, t)
    freq_tag(c, 540, 540, '~4×', s - 0.2)


def d_ladder(c, t, s, u):
    ground(c, 1330)
    mouse(c, 200, 1270, 0.7, t)
    dog_front(c, 520, 1110, 0.5, t, shake=1.0, wet=0.8, drops=False)
    bear(c, 870, 990, 0.66, t)
    for x, name, d in ((200, '30×', 0.1), (520, '4.5×', 0.4), (870, '4×', 0.7)):
        tag(c, name, x, 640, age=s - d, size=56)


def d_spin(c, t, s, u):
    """Washing machine spin cycle analogy."""
    shaded(c, rrect(160, 520, 920, 1440, 60), '#ffffff', '#dfe6f6', '#8a96bc', depth=40)
    for i in range(3): c.drawCircle(260 + i * 80, 610, 24, P(color=col(['#ff5c85', '#ffd23f', '#2f9bff'][i])))
    c.drawCircle(540, 1040, 310, P(color=col('#8a96bc'))); c.drawCircle(540, 1040, 270, P(color=col('#142448')))
    c.save(); p = oval(540, 1040, 270); c.clipPath(p, doAntiAlias=True)
    rnd = random.Random(2)
    for i in range(16):
        a = t * 9 + i * 0.4; r = 150 + 90 * rnd.random()
        c.drawCircle(540 + math.cos(a) * r, 1040 + math.sin(a) * r, 62, P(color=col(rnd.choice(['#ff5c85', '#ffd23f', '#2f9bff', '#7ed957']))))
    for i in range(50):
        a = i * 1.7 + t * 9; v = (t * 2.3 + i / 50) % 1
        line(c, 540 + math.cos(a) * 200 * v, 1040 + math.sin(a) * 200 * v, 540 + math.cos(a) * (200 * v + 90), 1040 + math.sin(a) * (200 * v + 90), '#cfeeff', 8, 200)
    c.restore()
    c.drawCircle(540, 1040, 270, P(color=col('#bfe4ff', 180), stroke=20))


def d_dry(c, t, s, u):
    c.drawCircle(830, 430, 130, radial(800, 400, 200, ['#ffffff', '#ffe27a', '#ffa22c'])); glow(c, 830, 430, 420, '#ffd23f', 120)
    ground(c)
    dog_front(c, 540, 900, 1.05, t, shake=0.0, wet=0.0, eyes=True)


def d_eyes(c, t, s, u):
    dog_front(c, 540, 1150, 2.3, t, shake=0.55, wet=1.0, ghost=False)
    tag(c, 'eyes shut tight', 540, 560, age=s - 0.3)


def d_next(c, t, s, u):
    """Teaser: an airplane climbing through the clouds, an ear."""
    from lib import airplane, cloud
    for i in range(4):
        cloud(c, (200 + i * 330 - t * 140) % 1500 - 150, 560 + i * 230, 1.5)
    airplane(c, 540 + 80 * u, 1000 - 120 * u, 1.5, -12, t)


SHOTS = [
    dict(at=(0, 0, 0), bg='garden', draw=d_shake_close, cam=((540, 940, 1.15), (540, 930, 0.98)), dust='#e8f8ff'),
    dict(at=(0, 0, 0.5), bg='sky', draw=d_shake, cam=((540, 960, 0.9), (540, 950, 1.04)), shake=0.1),
    dict(at=(0, 1, 0), bg='garden', draw=d_person_splash, cam=((540, 960, 1.0), (500, 940, 1.12))),
    dict(at=(1, 0, 0), bg='room', draw=d_tub, cam=((540, 960, 1.0), (540, 940, 1.16))),
    dict(at=(1, 0, 0.55), bg='void', draw=d_cold, cam=((540, 900, 1.3), (540, 920, 1.05))),
    dict(at=(1, 1, 0), bg='steel', draw=d_heat, cam=((540, 940, 0.96), (580, 940, 1.1))),
    dict(at=(1, 1, 0.55), bg='warm', draw=d_fuel, cam=((540, 940, 1.0), (540, 960, 1.12))),
    dict(at=(2, 0, 0), bg='sky', draw=d_clock, cam=((540, 900, 1.0), (540, 920, 1.12))),
    dict(at=(2, 0, 0.55), bg='teal', draw=d_meter70, cam=((540, 920, 1.05), (560, 920, 0.96))),
    dict(at=(2, 1, 0), bg='room', draw=d_ladder, cam=((500, 960, 1.08), (580, 960, 1.04))),
    dict(at=(2, 1, 0.55), bg='garden', draw=d_person_splash, cam=((640, 1040, 1.45), (600, 1030, 1.6)), rot=(-4, 2)),
    dict(at=(3, 0, 0), bg='tissue', draw=d_cross, cam=((540, 960, 0.8), (540, 950, 1.0))),
    dict(at=(3, 0, 0.5), bg='void', draw=d_cross_nolabel, cam=((700, 700, 1.7), (400, 720, 1.9)), rot=(-5, 3)),
    dict(at=(3, 1, 0), bg='tissue', draw=d_angles, cam=((540, 950, 1.0), (540, 950, 1.1))),
    dict(at=(3, 1, 0.5), bg='rain', draw=d_cross, cam=((540, 940, 1.05), (540, 940, 0.92)), rot=(3, -3)),
    dict(at=(4, 0, 0), bg='sky', draw=d_shake, cam=((540, 1000, 1.25), (540, 980, 1.4)), rot=(-6, 4), shake=0.1),
    dict(at=(4, 0, 0.5), bg='room', draw=d_spin, cam=((540, 1000, 0.95), (540, 1030, 1.2))),
    dict(at=(4, 1, 0), bg='garden', draw=d_eyes, cam=((540, 940, 1.0), (540, 920, 1.1))),
    dict(at=(5, 0, 0), bg='room', draw=d_mouse, cam=((540, 940, 0.98), (540, 950, 1.12)), shake=0.2),
    dict(at=(5, 0, 0.55), bg='sky', draw=d_dogfreq, cam=((540, 940, 1.1), (540, 950, 0.98))),
    dict(at=(5, 1, 0), bg='dusk', draw=d_bear, cam=((540, 940, 0.95), (540, 930, 1.1)), shake=0.15),
    dict(at=(5, 1, 0.5), bg='garden', draw=d_ladder, cam=((540, 960, 0.98), (540, 970, 1.06))),
    dict(at=(6, 0, 0), bg='teal', draw=d_shake_close, cam=((540, 1000, 1.1), (540, 940, 0.9)), rot=(5, -3)),
    dict(at=(6, 0, 0.55), bg='sky', draw=d_dry, cam=((540, 940, 1.2), (540, 960, 1.0))),
    dict(at=(6, 1, 0), bg='sky', draw=d_next, cam=((540, 960, 1.0), (540, 940, 1.18)), rot=(2, -3)),
    dict(at=(6, 2, 0), bg='garden', draw=d_shake, cam=((540, 950, 0.95), (540, 940, 1.1))),
]

frame = make_frame(SHOTS, ['How do wet dogs', 'SHAKE DRY?'], hook_fill='#1f7ac0')


def S(*items):
    def fn(D, cues):
        return [((0.05 if li is None else cues[li]['start'] + off), k) for li, off, k in items]
    return fn


def sc(name, lines, sfx, tail=0.45, **kw):
    return dict(name=name, draw=None, lines=lines, sfx_fn=sfx, tail=tail, **kw)


EPISODE = dict(
    title='How do wet dogs shake themselves dry?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('A wet dog can dry itself faster than you can with a towel.', 'A wet DOG dries|faster than you|with a TOWEL.'),
                    ('How does that shake work?', 'How does that|SHAKE work?')],
           S((None, 0, 'whoosh'), (0, 1.6, 'whoosh'), (1, 0.0, 'boing')), lead=0.1),
        sc('cold', [('Wet fur is a problem, because water pulls heat out of the body fast.', 'Wet fur is a PROBLEM:|water drains|HEAT fast.'),
                    ('Just air-drying could cost a dog a fifth of its daily energy.', 'Air-drying could|cost a FIFTH|of its daily energy.')],
           S((None, 0, 'whoosh'), (0, 2.6, 'whoosh'), (1, 0.0, 'whoosh'), (1, 1.8, 'pop')), ambience='water'),
        sc('seconds', [('Instead, a good shake throws off about seventy percent of the water, in seconds.', 'One good SHAKE:|about 70 PERCENT|gone in SECONDS.'),
                       ('Scientists filmed sixteen kinds of furry animals doing it, from mice to bears.', 'Scientists FILMED|16 kinds of animals,|MICE to BEARS.')],
           S((None, 0, 'whoosh'), (0, 1.0, 'whoosh'), (0, 2.6, 'pop'), (1, 0.0, 'whoosh'))),
        sc('aha', [('The secret is loose skin. It swings much farther than the backbone does.', 'The secret:|LOOSE skin.|It swings FARTHER.'),
                   ('About sixty degrees for the skin, against thirty for the spine.', 'Skin: 60 degrees.|Spine: about 30.')],
           S((None, 0, 'whoosh'), (0, 0.9, 'ding'), (0, 2.6, 'whoosh'), (1, 0.0, 'whoosh'), (1, 1.6, 'click'), (1, 2.6, 'whoosh')), tail=0.6, signature=True),
        sc('forces', [('That whips the drops away with many times the force of gravity, a bit like a spin cycle.', 'Drops get FLUNG|with huge force,|like a SPIN cycle.'),
                      ('No wonder they squeeze their eyes shut.', 'So they squeeze|their EYES shut.')],
           S((None, 0, 'whoosh'), (0, 2.6, 'whoosh'), (1, 0.0, 'click'))),
        sc('wild', [("Here's the wild part: a mouse has to shake about thirty times a second.", 'The wild part:|a MOUSE shakes|30 times a SECOND.'),
                    ('A dog needs about four and a half, and a bear only four.', 'A dog: about FOUR|and a half.|A bear: FOUR.')],
           S((None, 0, 'whoosh'), (0, 2.4, 'pop'), (1, 0.0, 'whoosh'), (1, 2.2, 'boing'), (1, 3.0, 'pop'))),
        sc('outro', [('So that soggy chaos is really a finely tuned drying machine.', 'That soggy CHAOS|is a tuned|drying MACHINE.'),
                     ('Next: why your ears pop on a plane.', 'Next: why EARS|pop on a plane.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((None, 0, 'whoosh'), (0, 2.0, 'sparkle'), (1, 0.0, 'whoosh'), (2, 0.1, 'chime')), tail=1.2),
    ])
