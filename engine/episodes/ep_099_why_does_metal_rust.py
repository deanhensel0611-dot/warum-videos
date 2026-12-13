"""Episode 99 (EN, general audience, look v2): Why does metal rust?
Facts checked (Wikipedia "Rust"; Live Science "Why doesn't stainless steel rust?"; Popular Science "What is rust?"):
- Rust is a hydrated iron oxide, formed from iron and oxygen with water as the catalyst; pure dry oxygen leaves iron
  relatively unaffected. It is an electrochemical process: electrons move from iron to oxygen.
- Salt makes iron rust faster (salty water conducts charge better).
- Rust is flaky and gives no protection; it takes more volume than the iron, which can crack concrete ("rust jacking").
- Paint isolates the metal; zinc coating keeps protecting even where scratched (the zinc corrodes first).
- Stainless steel: at least 10.5 % chromium forms a chromium-oxide layer a few nanometres thick that self-heals.

Treatment:
1. Candidates: (a) the life of one bike chain; (b) inside one drop of water; (c) rust vs stainless duel.
   Chosen (b) as the core with a bike as the everyday frame and (c) as the twist.
2. Arc: claim (rust is the metal itself) -> three ingredients -> inside the drop (aha) -> salt -> flaking -> protection
   -> the shield that heals -> back to the bike.
3. Benchmark: macro photography of droplets and chemistry animations - learn scale jumps; copy no designs.
4. Signature shot: one water drop, atoms swapping electrons, orange crystals bursting out of the steel.
5. Camera: wide bike, macro drop, atom close-ups with pushes, side pans for coatings.
6. Not yesterday's film: daylight rain and orange instead of night streets and green eyes.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog

STEEL = ('#e6ecf8', '#8e9ab4', '#38415c')
RUSTS = ['#b5451b', '#e8772e', '#7a2c10', '#d35a20']


def rust_patch(c, clip, k, seed, n=220, box=None, r=(8, 44)):
    if k <= 0: return
    b = clip.getBounds() if box is None else skia.Rect(*box)
    c.save(); c.clipPath(clip, doAntiAlias=True)
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), b.bottom())
        rr = rnd.uniform(*r) * clamp(k * 1.8 - rnd.random() * 0.8)
        h = rnd.choice(RUSTS)
        if rr > 1.5:
            c.drawCircle(x, y, rr, P(color=col(h, 235), blur=3))
            c.drawCircle(x - rr * 0.3, y - rr * 0.3, rr * 0.35, P(color=col('#ffb45c', 150), blur=2))
    c.restore()


def bicycle(c, x, y, s, t, rust=0.0, spin=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    def tube(x0, y0, x1, y1, w=34):
        line(c, x0, y0, x1, y1, '#14243a', w + 12); line(c, x0, y0, x1, y1, '#2f9bff', w); line(c, x0, y0 - w * 0.2, x1, y1 - w * 0.2, '#bfe4ff', w * 0.18)
    for wx in (-270, 270):
        c.drawCircle(wx, 120, 190, P(color=col('#10121c'), stroke=46))
        c.drawCircle(wx, 120, 160, P(color=col('#cfd6e6'), stroke=12))
        for i in range(12):
            a = i / 12 * math.tau + spin
            line(c, wx, 120, wx + math.cos(a) * 156, 120 + math.sin(a) * 156, '#cfd6e6', 4, 190)
        c.drawCircle(wx, 120, 26, P(color=col('#8e9ab4')))
    tube(-270, 120, -40, 130); tube(-40, 130, -110, -130); tube(-110, -130, -270, 120)
    tube(-110, -130, 170, -110); tube(-40, 130, 170, -110); tube(170, -110, 270, 120); tube(170, -110, 150, -200, 26)
    line(c, 150, -200, 230, -220, '#14243a', 36)
    line(c, -110, -130, -125, -190, '#8e9ab4', 22)
    c.drawRoundRect(skia.Rect(-200, -218, -60, -182), 18, 18, P(color=col('#3a1c18')))
    for i in range(34):  # chain
        ph = (i / 34 + t * 0.15) % 1
        if ph < 0.5: px, py = lerp(-270, -40, ph * 2), lerp(80, 75, ph * 2)
        else: px, py = lerp(-40, -270, ph * 2 - 1), lerp(185, 160, ph * 2 - 1)
        c.drawCircle(px, py, 11, P(color=col('#b5451b' if rust > 0.3 and i % 2 else '#e6ecf8')))
    c.drawCircle(-40, 130, 58, P(color=col('#8e9ab4'), stroke=16))
    if rust > 0:
        rnd = random.Random(3)
        for i in range(110):
            px, py = rnd.choice([(rnd.uniform(-270, -40), rnd.uniform(70, 190)), (rnd.uniform(-90, -10), rnd.uniform(90, 170)),
                                 (rnd.uniform(-260, 260), rnd.uniform(-130, 120))])
            rr = rnd.uniform(5, 17) * clamp(rust * 1.7 - rnd.random() * 0.7)
            if rr > 1.5: c.drawCircle(px, py, rr, P(color=col(rnd.choice(RUSTS), 230), blur=2))
    c.restore()


def rain(c, t, a=150, n=90):
    rnd = random.Random(2)
    for i in range(n):
        x, y0, v = rnd.uniform(-100, 1180), rnd.uniform(0, 2100), rnd.uniform(1400, 2100)
        y = (y0 + t * v) % 2100 - 100
        line(c, x, y, x - 16, y + 62, '#cfe4ff', 4, a)


def drop(c, x, y, rx, ry, a=110):
    p = path(('M', x - rx, y), ('C', x - rx, y - ry * 1.3, x + rx, y - ry * 1.3, x + rx, y), ('Q', x, y + ry * 0.16, x - rx, y), ('Z',))
    c.drawPath(p, grad(x, y - ry, x, y, [col('#d6f2ff', a + 30), col('#4fa8ff', a)]))
    stroke(c, p, '#eaffff', 8, 210)
    c.drawOval(skia.Rect(x - rx * 0.62, y - ry * 0.82, x - rx * 0.2, y - ry * 0.55), P(color=col('#ffffff', 210), blur=4))
    return p


def steel_floor(c, t, y=1150, rust=0.0, seed=7):
    p = skia.Path(); p.addRect(skia.Rect(-400, y, 1480, 2600))
    c.drawPath(p, grad(0, y, 0, y + 600, [col('#e6ecf8'), col('#76829e'), col('#1c2236')], [0, 0.25, 1]))
    rnd = random.Random(11)
    for i in range(80):
        px, py = rnd.uniform(-300, 1380), rnd.uniform(y + 20, y + 500)
        line(c, px, py, px + rnd.uniform(40, 140), py, '#ffffff', 3, rnd.randint(30, 90))
    line(c, -400, y, 1480, y, '#ffffff', 10)
    if rust: rust_patch(c, p, rust, seed, n=200, box=(150, y, 930, y + 240), r=(10, 40))


def atom(c, x, y, r, kind, t=0.0, label=True):
    cols = {'Fe': ('#e6ecf8', '#8e9ab4', '#4a5470'), 'O': ('#ffb0a8', '#e8453a', '#8c1d1a'), 'H': ('#ffffff', '#cfe0f5', '#7f94b8')}[kind]
    glow(c, x, y, r * 1.8, cols[1], 90)
    c.drawCircle(x, y, r, radial(x - r * 0.35, y - r * 0.4, r * 1.6, list(cols)))
    if label and r > 36:
        f = skia.Font(None, r * 0.8)
        from lib import font
        f = font(int(r * 0.8)); w = f.measureText(kind)
        c.drawString(kind, x - w / 2, y + r * 0.28, f, P(color=col('#10182c' if kind != 'O' else '#ffffff')))


def electron(c, x, y, r=17):
    glow(c, x, y, r * 4, '#4ff0ff', 210); c.drawCircle(x, y, r, P(color=col('#eaffff')))
    line(c, x - r * 0.55, y, x + r * 0.55, y, '#0a5a70', 5)


def water(c, x, y, s, t, ph=0.0):
    a = math.sin(t * 2 + ph) * 0.4
    for sg in (-1, 1):
        atom(c, x + math.cos(a + sg * 0.9 - math.pi / 2) * 62 * s, y + math.sin(a + sg * 0.9 - math.pi / 2) * 62 * s, 28 * s, 'H', label=False)
    atom(c, x, y, 46 * s, 'O', label=False)


def fe_lattice(c, t, y0=1120, gone=()):
    for row in range(5):
        for i in range(8):
            x = 100 + i * 128 + (row % 2) * 64; y = y0 + row * 112
            if (row, i) in gone: continue
            atom(c, x + math.sin(t * 9 + i * 3 + row) * 3, y, 60, 'Fe', label=(row == 0))


# ---------------- shots ----------------
def d_bike_wet(c, t, s, u):
    c.drawRect(skia.Rect(-500, 1220, 1600, 2600), grad(0, 1220, 0, 1900, [col('#4a5a78'), col('#161d2c')]))
    bicycle(c, 540, 1040, 1.25, t, rust=ease_in_out(prog(s, 0.1, 1.2)))
    rain(c, t)


def d_chain(c, t, s, u):
    c.save(); c.translate(540, 960); c.scale(3.0, 3.0); c.translate(-390, -1180)
    bicycle(c, 540, 1040, 1.25, t * 0.4, rust=1.0)
    c.restore()


def d_bolt(c, t, s, u):
    head = union(rrect(300, 560, 780, 790, 50), rrect(440, 760, 640, 1450, 30))
    shaded(c, head, *STEEL, depth=60)
    for i in range(10): line(c, 444, 870 + i * 56, 636, 905 + i * 56, '#38415c', 16, 210)
    rust_patch(c, head, 0.25 + 0.75 * ease_in_out(prog(s, 0.1, 1.6)), 8, n=230)


def d_question(c, t, s, u):
    person(c, 540, 850, t, 1.1, expr='thinking', prev='neutral', k=prog(s, 0.1, 0.25), look=(0.6 * math.sin(t * 2), 0.6))
    bolt_y = 1300
    c.save(); c.translate(820, bolt_y); c.rotate(20 + math.sin(t * 2) * 6)
    b = union(rrect(-110, -130, 110, -50, 20), rrect(-45, -60, 45, 160, 14))
    shaded(c, b, *STEEL, depth=20); rust_patch(c, b, 0.9, 5, n=60, r=(6, 22))
    c.restore()


def ingredient(c, x, y, t, kind, k):
    if k <= 0: return
    c.save(); c.translate(x, y + math.sin(t * 2.4 + x) * 10); c.scale(k, k)
    c.drawCircle(0, 0, 150, radial(-40, -50, 260, ['#ffffff', '#dbe7ff', '#8fa6d8']))
    if kind == 0:
        b = union(rrect(-90, -90, 90, -30, 16), rrect(-36, -40, 36, 96, 12)); shaded(c, b, *STEEL, depth=16)
    elif kind == 1:
        atom(c, -40, 0, 56, 'O'); atom(c, 44, 0, 56, 'O')
    else:
        p = path(('M', 0, -100), ('C', 110, 30, 76, 95, 0, 95), ('C', -76, 95, -110, 30, 0, -100), ('Z',))
        shaded(c, p, '#bfeaff', '#2f9bff', '#0e4a9a', depth=20, shadow=False)
    c.restore()


def d_three(c, t, s, u):
    steel_floor(c, t, 1500)
    for i, (x, y, name) in enumerate(((270, 720, 'IRON'), (810, 720, 'OXYGEN'), (540, 1020, 'WATER'))):
        k = ease_back(prog(s, 0.15 + i * 0.45, 0.3), 2.0)
        ingredient(c, x, y, t, i, k)
        tag(c, name, x, y + 210, age=s - 0.3 - i * 0.45)


def d_dry(c, t, s, u):
    c.drawCircle(540, 470, 190, radial(500, 430, 260, ['#ffffff', '#ffe27a', '#ffa22c'])); glow(c, 540, 470, 640, '#ffd23f', 130)
    p = skia.Path(); p.addRect(skia.Rect(-400, 1250, 1480, 2600))
    c.drawPath(p, grad(0, 1250, 0, 2000, [col('#e8b56a'), col('#7a4a26')]))
    head = union(rrect(330, 760, 750, 930, 40), rrect(465, 900, 615, 1330, 24))
    shaded(c, head, *STEEL, depth=44)
    gl = (s * 0.8) % 1
    c.save(); c.clipPath(head, doAntiAlias=True); line(c, 200 + 700 * gl, 700, 100 + 700 * gl, 1350, '#ffffff', 60, 130, 14); c.restore()
    tag(c, 'dry air: barely any rust', 540, 680, age=s - 0.3)


def d_drop_bolt(c, t, s, u):
    steel_floor(c, t, 1200)
    fall = prog(s, 0.0, 0.35)
    if fall < 1:
        y = lerp(200, 1180, fall * fall)
        p = path(('M', 540, y - 130), ('C', 640, y, 610, y + 50, 540, y + 50), ('C', 470, y + 50, 440, y, 540, y - 130), ('Z',))
        shaded(c, p, '#bfeaff', '#2f9bff', '#0e4a9a', depth=18)
    else:
        k = ease_back(prog(s, 0.35, 0.35), 2.0)
        drop(c, 540, 1200, 320 * (0.5 + 0.5 * k), 420 * (0.5 + 0.5 * k))
        for i in range(8):
            v = prog(s, 0.35, 0.5)
            if v < 1: c.drawCircle(540 + (i - 3.5) * 130 * v, 1200 - 200 * math.sin(v * math.pi) , 14, P(color=col('#bfeaff', int(255 * (1 - v)))))


def d_give(c, t, s, u):
    """Iron atoms hand electrons to oxygen through the water."""
    c.drawRect(skia.Rect(-500, -500, 1600, 1120), P(color=col('#2f9bff', 55)))
    fe_lattice(c, t)
    for i, (x, y) in enumerate(((230, 620), (560, 520), (860, 680))):
        water(c, x + math.sin(t + i) * 24, y + 200 * (i == 1), 1.0, t, i)
    for i, x in enumerate((228, 484, 740)):
        ox, oy = x + 90, 760 + (i % 2) * 90
        atom(c, ox, oy, 70, 'O')
        ph = (s * 0.7 + i * 0.3) % 1
        ex, ey = lerp(x, ox, ph), lerp(1120, oy, ph) - math.sin(ph * math.pi) * 90
        electron(c, ex, ey)
    tag(c, 'electron', 800, 960, 760, 940, s - 0.5, size=40)


def d_grab(c, t, s, u):
    fe_lattice(c, t, 1200)
    k = ease_in_out(prog(s, 0.1, 1.0))
    for i, x in enumerate((250, 540, 830)):
        fy = lerp(1200, 900 + (i % 2) * 60, k)
        for sg in (-1, 1):
            ox, oy = lerp(x + sg * 330, x + sg * 90, k), lerp(560 + (i % 2) * 120, fy - 20, k)
            line(c, x, fy, ox, oy, '#ffd23f', 16, int(220 * prog(k, 0.7, 0.3)))
            atom(c, ox, oy, 56, 'O')
        atom(c, x, fy, 78, 'Fe')
    if s > 0.9: tag(c, 'iron oxide', 540, 620, 540, 860, s - 0.9)


def d_burst(c, t, s, u):
    """Signature: orange crystals burst out of the steel inside the drop."""
    steel_floor(c, t, 1200)
    drop(c, 540, 1200, 400, 520, 80)
    rnd = random.Random(17)
    k = prog(s, 0.0, 1.6)
    for i in range(52):
        x = rnd.uniform(230, 850); base = 1200; hgt = rnd.uniform(70, 360) * (1 - abs(x - 540) / 520)
        g = ease_back(clamp(k * 1.7 - rnd.random() * 0.7), 2.0)
        if g <= 0: continue
        w = rnd.uniform(26, 62); lean = rnd.uniform(-50, 50)
        cr = path(('M', x - w / 2, base + 20), ('L', x - w * 0.6 + lean * 0.5, base - hgt * g * 0.6), ('L', x + lean, base - hgt * g),
                  ('L', x + w * 0.6 + lean * 0.5, base - hgt * g * 0.55), ('L', x + w / 2, base + 20), ('Z',))
        shaded(c, cr, '#ffb45c', rnd.choice(RUSTS), '#4a1606', depth=12, shadow=False)
    glow(c, 540, 1100, 420, '#ff9a3c', int(150 * max(0, 1 - s / 1.2)))
    motes(c, t, 33, 40, (200, 700, 880, 1200), '#ffb45c', r=(4, 11), speed=150, a=200)


def d_crumb(c, t, s, u):
    steel_floor(c, t, 1100, rust=1.0)
    rnd = random.Random(23)
    for i in range(34):
        ph = (s * 0.5 + rnd.random()) % 1
        x = rnd.uniform(150, 930) + rnd.uniform(-90, 90) * ph; y = 1100 - 300 * math.sin(ph * math.pi) + 700 * ph * ph
        r = rnd.uniform(12, 36)
        c.save(); c.translate(x, y); c.rotate(ph * 500 + i * 40)
        fl = path(('M', -r, 0), ('L', -r * 0.2, -r * 0.7), ('L', r, -r * 0.1), ('L', r * 0.3, r * 0.6), ('Z',))
        shaded(c, fl, '#ffb45c', rnd.choice(RUSTS), '#4a1606', depth=8, shadow=False)
        c.restore()


def sea(c, t, y, a=255):
    for j, (cc, off) in enumerate((('#2f7ad0', 0), ('#1d5aa8', 60), ('#10346a', 150))):
        p = skia.Path(); p.moveTo(-400, 2600); p.lineTo(-400, y + off)
        for i in range(0, 48):
            x = -400 + i * 40
            p.lineTo(x, y + off + math.sin(x * 0.018 + t * (2.4 - j * 0.5) + j) * (24 + 6 * j))
        p.lineTo(1500, 2600); p.close()
        c.drawPath(p, P(color=col(cc, a)))


def d_ship(c, t, s, u):
    sway = math.sin(t * 1.6) * 2
    c.save(); c.rotate(sway, 540, 1100)
    hull = path(('M', 60, 800), ('L', 1020, 800), ('Q', 960, 1180, 820, 1270), ('L', 250, 1270), ('Q', 110, 1170, 60, 800), ('Z',))
    shaded(c, hull, '#7f9ab8', '#3d5478', '#16223a', depth=50)
    c.drawRect(skia.Rect(620, 560, 860, 800), P(color=col('#e6ecf8')))
    for i in range(4): c.drawRect(skia.Rect(645 + i * 52, 610, 680 + i * 52, 660), P(color=col('#2f9bff')))
    line(c, 340, 800, 340, 500, '#e6ecf8', 16)
    band = skia.Path(); band.addRect(skia.Rect(60, 1010, 1020, 1160))
    band = skia.Op(band, hull, skia.PathOp.kIntersect_PathOp)
    rust_patch(c, band, 0.3 + 0.7 * ease_in_out(prog(s, 0.1, 1.4)), 14, n=200, r=(8, 32))
    c.restore()
    sea(c, t, 1120)


def d_salt(c, t, s, u):
    c.drawRect(skia.Rect(-500, -500, 1600, 1500), P(color=col('#2f9bff', 70)))
    steel_floor(c, t, 1400, rust=ease_in_out(prog(s, 0.2, 1.6)))
    rnd = random.Random(9)
    for i in range(16):
        x = 120 + (i % 4) * 280 + (i // 4 % 2) * 120; y = 480 + (i // 4) * 220
        x += math.sin(t * 2.2 + i) * 40; y += math.cos(t * 1.8 + i) * 30
        na = i % 2 == 0
        r = 46 if na else 62
        c.drawCircle(x, y, r, radial(x - 16, y - 20, r * 1.6, ['#ffffff', '#c79bff', '#5b2a90'] if na else ['#ffffff', '#8ff0b0', '#1f7a48']))
        from lib import font
        f = font(34); tx = 'Na+' if na else 'Cl−'; w = f.measureText(tx)
        c.drawString(tx, x - w / 2, y + 12, f, P(color=col('#10182c')))
    for i in range(3):
        ph = (s * 1.3 + i / 3) % 1
        electron(c, lerp(80, 1000, ph), 1330, 20)


def d_concrete(c, t, s, u):
    block = rrect(180, 560, 900, 1350, 30)
    shaded(c, block, '#d8d8d4', '#9a9a96', '#50504e', depth=50)
    speckle(c, block, 41, '#4a4a48', n=800, r=(3, 10), a=130)
    k = ease_in_out(prog(s, 0.1, 1.6))
    bar = 90 + 90 * k
    c.drawCircle(540, 955, bar + 40, P(color=col('#3a2015', int(230 * k))))
    for i in range(26):
        a = i / 26 * math.tau
        c.drawCircle(540 + math.cos(a) * bar, 955 + math.sin(a) * bar, 34 * k + 2, P(color=col(RUSTS[i % 4]), blur=3))
    c.drawCircle(540, 955, 95, radial(505, 920, 160, ['#e6ecf8', '#8e9ab4', '#38415c']))
    for j, ang in enumerate((-1.9, -0.4, 0.9, 2.5)):
        g = clamp((k - 0.35) * 1.8)
        if g <= 0: continue
        rnd = random.Random(50 + j); x, y = 540 + math.cos(ang) * bar, 955 + math.sin(ang) * bar
        p = skia.Path(); p.moveTo(x, y)
        for i in range(int(1 + 7 * g)):
            a2 = ang + rnd.uniform(-0.6, 0.6); x += math.cos(a2) * 58; y += math.sin(a2) * 58; p.lineTo(x, y)
        stroke(c, p, '#1c1c1c', 15)
    tag(c, 'steel bar inside concrete', 540, 470, 540, 860, s - 0.2)


def d_paint(c, t, s, u):
    steel_floor(c, t, 1100)
    k = ease_in_out(prog(s, 0.0, 1.5))
    x = lerp(100, 950, k)
    c.drawRect(skia.Rect(-400, 1040, x, 1104), grad(0, 1040, 0, 1104, [col('#ff8aa4'), col('#d8385f')]))
    for i in range(16):
        ph = (t * 0.9 + i / 16) % 1
        px = 40 + i * 66; py = lerp(380, 1010, ph)
        if px < x:
            if ph > 0.8: py = lerp(1010, 880, (ph - 0.8) / 0.2); px += 60 * (ph - 0.8) / 0.2
            if i % 2: drop(c, px, py, 20, 34, 160)
            else: atom(c, px, py, 24, 'O', label=False)
    c.save(); c.translate(x, 990)
    shaded(c, rrect(-60, -80, 60, 60, 46), '#ff9db4', '#d8385f', '#6a1034', depth=18)
    line(c, 0, -20, 90, -130, '#cfd6e6', 20); line(c, 90, -130, 180, -330, '#38415c', 40)
    c.restore()
    tag(c, 'paint', 300, 1250, 300, 1075, s - 0.6)


def d_zinc(c, t, s, u, close=False):
    steel_floor(c, t, 1180)
    coat = rrect(-400, 1090, 1480, 1182, 6)
    c.drawPath(coat, grad(0, 1090, 0, 1182, [col('#dfe8ff'), col('#9aa8d8')]))
    k = ease_out(prog(s, 0.3, 0.3))
    gap = 130 * k
    if gap > 2:
        notch = path(('M', 540 - gap, 1085), ('L', 540, 1215), ('L', 540 + gap, 1085), ('Z',))
        c.drawPath(notch, P(color=col('#20283e')))
        for i in range(14):
            ph = (s * 0.8 + i / 14) % 1
            sg = 1 if i % 2 else -1
            x = 540 + sg * (gap - 10) * (1 - ph); y = 1100 + 100 * ph
            c.drawCircle(x, y, 13, radial(x - 4, y - 5, 20, ['#ffffff', '#c8d4ff', '#6c7ab8']))
    nail_y = lerp(500, 1150, prog(s, 0.0, 0.3)) if s < 0.45 else lerp(1150, 650, prog(s, 0.45, 0.4))
    nail = path(('M', 510, nail_y - 330), ('L', 570, nail_y - 330), ('L', 560, nail_y - 70), ('L', 540, nail_y), ('L', 520, nail_y - 70), ('Z',))
    shaded(c, nail, '#f0f0f8', '#8e9ab4', '#38415c', depth=12)
    if not close:
        tag(c, 'zinc coat', 250, 920, 250, 1135, s - 0.5)
        tag(c, 'zinc goes first', 700, 1310, 570, 1205, s - 1.1)


def d_zinc_close(c, t, s, u): d_zinc(c, t, s + 0.9, u, close=True)


def spoon(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-18 + math.sin(t * 1.4) * 3)
    sp = union(oval(0, -250, 190, 250), rrect(-48, -40, 48, 620, 46))
    shaded(c, sp, '#ffffff', '#a8b8d0', '#3c4a68', depth=50)
    c.drawOval(skia.Rect(-130, -440, 130, -90), grad(-130, -440, 130, -90, [col('#56688a'), col('#e8f0ff'), col('#8a9ab8')]))
    g = (t * 0.7) % 1.6
    c.save(); c.clipPath(sp, doAntiAlias=True); line(c, -400 + 800 * g, -520, -560 + 800 * g, 660, '#ffffff', 56, 150, 14); c.restore()
    c.restore()


def d_spoon(c, t, s, u):
    spoon(c, 540, 960, 1.0, t)
    for i in range(12):
        ph = (s * 0.9 + i / 12) % 1
        a = i / 12 * math.tau
        r = lerp(640, 250, ph)
        atom(c, 540 + math.cos(a) * r, 860 + math.sin(a) * r * 1.2, 26, 'O', label=False)
    tag(c, 'stainless steel', 540, 520, age=s - 0.3)


def shield(c, t, s, scratch=0.0, heal=1.0, label=True):
    steel_floor(c, t, 1150)
    rnd = random.Random(6)
    for i in range(60):   # chromium atoms in the steel
        x, y = rnd.uniform(0, 1080), rnd.uniform(1200, 1620)
        c.drawCircle(x, y, 26, radial(x - 8, y - 10, 40, ['#eaffff', '#45d0c8', '#14606a']))
    for i in range(22):
        x = -20 + i * 52
        hole = scratch > 0 and abs(x - 540) < 140
        k = 1.0 if not hole else ease_back(clamp(heal * 2.4 - abs(x - 540) / 140 * 0.2 - (1 - abs(x - 540) / 140)), 2.0)
        if k <= 0.02: continue
        y = 1115 + math.sin(t * 3 + i) * 5
        glow(c, x, y, 64, '#7ffff0', 90)
        c.drawCircle(x, y, 34 * k, radial(x - 10, y - 12, 52, ['#ffffff', '#8ffff0', '#1c9c94']))
    if label:
        tag(c, 'chromium oxide shield', 540, 850, 540, 1090, s - 0.3)


def d_shield(c, t, s, u):
    shield(c, t, s)
    for i in range(10):
        ph = (s * 0.9 + i / 10) % 1
        x = 60 + i * 110; y = lerp(420, 1060, ph) if ph < 0.75 else lerp(1060, 800, (ph - 0.75) * 4)
        atom(c, x, y, 30, 'O', label=False)


def d_shield_close(c, t, s, u):
    shield(c, t, s, label=False)
    for i in range(7):
        ph = (s * 0.9 + i / 7) % 1
        atom(c, 260 + i * 95, lerp(760, 1060, ph) if ph < 0.75 else lerp(1060, 900, (ph - 0.75) * 4), 24, 'O', label=False)


def d_nano(c, t, s, u):
    shield(c, t, s, label=False)
    line(c, 940, 1080, 940, 1150, '#ffd23f', 10)
    for y in (1080, 1150): line(c, 915, y, 965, y, '#ffd23f', 10)
    tag(c, 'a few NANOMETERS', 740, 900, 940, 1100, s - 0.2)
    person(c, 290, 620, t, 0.55, expr='surprised', prev='neutral', k=prog(s, 0.3, 0.25), look=(0.8, 0.8))


def d_heal(c, t, s, u):
    heal = prog(s, 0.7, 1.0)
    shield(c, t, s, scratch=1.0, heal=heal, label=False)
    nail_x = lerp(200, 880, prog(s, 0.0, 0.55))
    ny = 1130 if s < 0.55 else lerp(1130, 640, prog(s, 0.55, 0.35))
    nail = path(('M', nail_x + 70, ny - 320), ('L', nail_x + 130, ny - 300), ('L', nail_x + 40, ny - 50), ('L', nail_x, ny), ('L', nail_x + 2, ny - 66), ('Z',))
    shaded(c, nail, '#f0f0f8', '#8e9ab4', '#38415c', depth=12)
    for i in range(8):
        ph = (s * 2 + i / 8) % 1
        if 0.6 < s < 1.9:
            atom(c, 540 + math.cos(i) * 300 * (1 - ph), 700 + 380 * ph, 26, 'O', label=False)
    tag(c, 'it HEALS itself', 540, 700, age=s - 1.3)


def d_bike_good(c, t, s, u):
    c.drawCircle(860, 420, 130, radial(830, 390, 200, ['#ffffff', '#ffe27a', '#ffa22c'])); glow(c, 860, 420, 420, '#ffd23f', 120)
    c.drawRect(skia.Rect(-500, 1220, 1600, 2600), grad(0, 1220, 0, 1900, [col('#6fbf5a'), col('#1f4a24')]))
    bicycle(c, 240 + 500 * ease_in_out(u), 1040, 1.0, t, rust=0.0, spin=t * 6)


def d_dog(c, t, s, u):
    from props_v2 import dog_front
    dog_front(c, 540, 900, 1.0, t, shake=1.0, wet=1.0)


SHOTS = [
    dict(at=(0, 0, 0), bg='rust', draw=d_bolt, cam=((540, 940, 1.3), (540, 960, 1.05)), dust='#ffb35c'),
    dict(at=(0, 0, 0.55), bg='rain', draw=d_bike_wet, cam=((540, 1060, 0.9), (500, 1080, 1.05))),
    dict(at=(0, 1, 0), bg='room', draw=d_question, cam=((540, 960, 1.0), (560, 940, 1.14))),
    dict(at=(1, 0, 0), bg='steel', draw=d_three, cam=((540, 920, 1.08), (540, 960, 0.98))),
    dict(at=(1, 0, 0.55), bg='void', draw=d_three, cam=((540, 1000, 1.45), (540, 960, 1.3)), rot=(4, -2)),
    dict(at=(1, 1, 0), bg='warm', draw=d_dry, cam=((540, 940, 0.95), (540, 1000, 1.14))),
    dict(at=(1, 1, 0.55), bg='sky', draw=d_dry, cam=((520, 960, 1.75), (580, 1060, 1.95)), rot=(-5, 2)),
    dict(at=(2, 0, 0), bg='rain', draw=d_drop_bolt, cam=((540, 940, 0.95), (540, 1040, 1.2)), shake=0.36),
    dict(at=(2, 0, 0.4), bg='void', draw=d_give, cam=((540, 980, 0.95), (520, 990, 1.1))),
    dict(at=(2, 0, 0.72), bg='teal', draw=d_give, cam=((330, 950, 1.6), (560, 960, 1.75)), rot=(-4, 2)),
    dict(at=(2, 1, 0), bg='void', draw=d_grab, cam=((540, 940, 1.15), (540, 880, 1.0))),
    dict(at=(2, 1, 0.55), bg='teal', draw=d_grab, cam=((540, 900, 1.75), (600, 880, 1.95)), rot=(5, -1)),
    dict(at=(3, 0, 0), bg='rain', draw=d_burst, cam=((540, 1060, 1.5), (540, 1000, 1.0)), shake=0.15, dust='#ffb35c'),
    dict(at=(3, 0, 0.36), bg='void', draw=d_burst, cam=((420, 1060, 2.0), (640, 1030, 2.25)), rot=(-4, 3), dust='#ffb35c'),
    dict(at=(3, 0, 0.66), bg='rust', draw=d_chain, cam=((540, 960, 1.0), (600, 960, 1.18)), rot=(-6, 3)),
    dict(at=(4, 0, 0), bg='sky', draw=d_ship, cam=((540, 940, 0.95), (540, 980, 1.12))),
    dict(at=(4, 0, 0.45), bg='teal', draw=d_salt, cam=((540, 940, 1.0), (540, 980, 1.14))),
    dict(at=(4, 0, 0.76), bg='void', draw=d_salt, cam=((420, 1300, 1.6), (660, 1300, 1.75))),
    dict(at=(5, 0, 0), bg='rust', draw=d_crumb, cam=((540, 1000, 1.0), (540, 1040, 1.2))),
    dict(at=(5, 0, 0.55), bg='void', draw=d_bolt, cam=((600, 800, 1.9), (480, 1050, 2.2)), rot=(6, -2), dust='#ffb35c'),
    dict(at=(5, 1, 0), bg='sky', draw=d_concrete, cam=((540, 950, 0.95), (540, 955, 1.14)), shake=1.3),
    dict(at=(5, 1, 0.6), bg='void', draw=d_concrete, cam=((540, 955, 1.55), (540, 955, 1.85)), rot=(-4, 2)),
    dict(at=(6, 0, 0), bg='room', draw=d_paint, cam=((540, 940, 1.0), (560, 980, 1.12))),
    dict(at=(6, 1, 0), bg='steel', draw=d_zinc, cam=((540, 1000, 0.95), (540, 1080, 1.15)), shake=0.32),
    dict(at=(6, 1, 0.6), bg='void', draw=d_zinc_close, cam=((540, 1160, 1.8), (540, 1150, 2.1))),
    dict(at=(7, 0, 0), bg='warm', draw=d_spoon, cam=((540, 900, 1.2), (540, 960, 0.98))),
    dict(at=(7, 0, 0.55), bg='teal', draw=d_shield, cam=((540, 1000, 1.0), (540, 1040, 1.15))),
    dict(at=(7, 1, 0), bg='tissue', draw=d_shield_close, cam=((360, 1090, 1.9), (640, 1090, 2.05)), rot=(3, -3)),
    dict(at=(7, 1, 0.3), bg='void', draw=d_nano, cam=((560, 940, 1.0), (580, 960, 1.1))),
    dict(at=(7, 1, 0.6), bg='teal', draw=d_heal, cam=((540, 980, 1.05), (540, 1020, 1.22)), shake=0.3),
    dict(at=(8, 0, 0), bg='rain', draw=d_bike_wet, cam=((420, 1120, 1.55), (520, 1080, 1.15))),
    dict(at=(8, 0, 0.55), bg='sky', draw=d_bike_good, cam=((540, 1000, 1.05), (540, 1000, 0.95))),
    dict(at=(8, 1, 0), bg='garden', draw=d_dog, cam=((540, 940, 0.95), (540, 920, 1.15)), shake=0.2),
    dict(at=(8, 2, 0), bg='rust', draw=d_bolt, cam=((540, 940, 1.05), (540, 960, 1.3)), rot=(-5, 2), dust='#ffb35c'),
]

frame = make_frame(SHOTS, ['Why does metal', 'RUST?'], hook_fill='#c2501c')


def S(*items):
    def fn(D, cues):
        return [((0.05 if li is None else cues[li]['start'] + off), k) for li, off, k in items]
    return fn


def sc(name, lines, sfx, tail=0.45, **kw):
    return dict(name=name, draw=None, lines=lines, sfx_fn=sfx, tail=tail, **kw)


EPISODE = dict(
    title='Why does metal rust?',
    music=False, faces=False,
    scenes=[
        sc('hook', [("Rust isn't dirt sitting on the metal. It is the metal, changing.", 'Rust is not DIRT.|It is the METAL,|changing.'),
                    ('So why does iron rust?', 'So why does iron|RUST?')],
           S((None, 0, 'whoosh'), (0, 1.8, 'sparkle'), (1, 0.0, 'whoosh')), lead=0.1),
        sc('three', [('It takes three things: iron, oxygen, and water.', 'Three things:|IRON, OXYGEN|and WATER.'),
                     ('In completely dry air, iron barely rusts at all.', 'In DRY air|it barely|RUSTS.')],
           S((None, 0, 'whoosh'), (0, 0.6, 'pop'), (0, 1.3, 'pop'), (1, 0.0, 'whoosh')), ambience='water'),
        sc('drop', [('Inside a single drop of water, iron atoms give away electrons.', 'Inside one DROP,|iron gives away|ELECTRONS.'),
                    ('Oxygen grabs them, and the two join up.', 'OXYGEN grabs them,|and they JOIN.')],
           S((None, 0, 'whoosh'), (0, 0.35, 'boing'), (0, 2.0, 'whoosh'), (1, 0.0, 'whoosh'), (1, 1.0, 'click')), ambience='water'),
        sc('aha', [('The result is that orange, crumbly stuff: iron oxide. Rust.', 'That ORANGE stuff|is iron OXIDE:|RUST.')],
           S((None, 0, 'whoosh'), (0, 0.2, 'ding'), (0, 2.6, 'whoosh')), tail=0.7, signature=True),
        sc('salt', [('Salt speeds it up, because salty water carries electric charge far better.', 'SALT speeds it up:|charge moves|far BETTER.')],
           S((None, 0, 'whoosh'), (0, 1.8, 'sparkle'), (0, 3.2, 'whoosh')), ambience='water'),
        sc('flake', [("And rust doesn't protect what's underneath. It flakes off and exposes fresh iron.", 'Rust does NOT|protect. It FLAKES,|baring fresh iron.'),
                     ('It also takes up more room than iron, so it can crack concrete.', 'It takes more ROOM,|enough to CRACK|concrete.')],
           S((None, 0, 'whoosh'), (0, 2.4, 'whoosh'), (1, 0.0, 'whoosh'), (1, 1.3, 'boing'))),
        sc('protect', [('Paint keeps water and air away.', 'PAINT keeps out|water and air.'),
                       ('A zinc coat goes further: even when scratched, the zinc gives up first.', 'ZINC goes further:|scratch it, and the|zinc goes FIRST.')],
           S((None, 0, 'whoosh'), (1, 0.0, 'whoosh'), (1, 0.32, 'click'), (1, 2.6, 'sparkle'))),
        sc('wild', [("Here's the wild part: stainless steel reacts with oxygen instantly.", 'The wild part:|STAINLESS steel|reacts INSTANTLY.'),
                    ('Its chromium forms an invisible shield, a few nanometers thick, that heals itself when scratched.', 'Its CHROMIUM makes|an invisible SHIELD,|nanometers thin,|that HEALS itself.')],
           S((None, 0, 'whoosh'), (0, 2.2, 'whoosh'), (1, 0.0, 'whoosh'), (1, 3.9, 'click'), (1, 5.0, 'sparkle'))),
        sc('outro', [('So rust is iron meeting oxygen, with a little help from water.', 'Iron meets OXYGEN,|with help from|WATER.'),
                     ('Next: how a wet dog shakes itself dry.', 'Next: how a WET DOG|shakes dry.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 1.6, 'whoosh'), (1, 0.0, 'whoosh'), (1, 0.3, 'boing'), (2, 0.1, 'chime')), tail=1.2),
    ])
