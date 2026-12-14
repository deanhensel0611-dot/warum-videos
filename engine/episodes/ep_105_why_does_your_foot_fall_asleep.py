"""Episode 105 (EN, general audience, look v2): Why does your foot fall asleep?
Facts checked (MSD Manuals "When the foot is asleep"; KidsHealth "Why does my foot fall asleep?"):
- Pressure on the nerve that supplies the foot (often peroneal or sciatic) - a temporary nerve problem.
- Pressure also interferes with the blood supply to the nerve; the nerve cannot send signals normally (numbness).
- It is the nerve, more than the circulation of the whole foot.
- Pressure off: blood supply to the nerve returns, pins and needles, passes quickly, does no harm.
- Recurring or lasting numbness without pressure: see a doctor.

Treatment:
1. Candidates: (a) a phone cable under a chair leg; (b) follow one sitting session; (c) message runner story.
   Chosen (b) with (a) as the image for the nerve.
2. Arc: numb foot -> nerve = cable -> you sit on it -> blood vessels squeezed -> messages stall -> myth ->
   release, random signals (aha: pins and needles) -> wait before standing -> doctor -> nerve rebooted.
3. Benchmark: nerve-signal animations - learn one pulse travelling on one line; copy no drawings.
4. Signature shot: the squeezed cable, pulses piling up at the pinch, then bursting through.
5. Camera: floor-level foot, sofa medium, cut into the leg, nerve extreme close-up, back to the foot.
6. Not yesterday's film: warm living room and electric-yellow nerve.
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import path, oval, rrect, union, line, stroke, radial
from props_body import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font

SKINS = ('#ffd2ad', '#eba67c', '#a65f49')
NERVE = path(('M', 420, -100), ('C', 420, 200, 560, 420, 540, 640), ('C', 520, 820, 500, 900, 520, 1060), ('C', 540, 1180, 640, 1250, 800, 1270))


def living(c, t, top='#ffb870', bot='#8a3a58'):
    backdrop(c, top, bot)
    shaded(c, rrect(90, 440, 400, 760, 24), '#9fd0ff', '#5f8ac8', '#2a4070', depth=14)
    glow(c, 860, 560, 260, '#fff0b0', 190)
    line(c, 860, 600, 860, 1300, '#5c361c', 26)
    shaded(c, path(('M', 780, 480), ('L', 940, 480), ('L', 990, 620), ('L', 730, 620), ('Z',)), '#ffe9a8', '#ffc85c', '#a87820', depth=14)
    c.drawRect(skia.Rect(-800, 1340, 1900, 2800), grad(0, 1340, 0, 1900, [col('#a86c40'), col('#4a2a18')]))


def foot(c, x, y, s, t, numb=0.0, wiggle=0.0, buzz=0.0, rot=0.0, leg=True):
    """Bare foot in profile (toes to the right) with the lower leg going up. (x, y) = ankle."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    body = path(('M', -120, -900 if leg else -200), ('L', 120, -900 if leg else -200), ('C', 110, -300, 70, -160, 110, -60),
                ('C', 190, 60, 330, 60, 420, 110), ('C', 470, 145, 455, 215, 390, 220), ('C', 250, 232, 60, 230, -60, 215),
                ('C', -160, 200, -165, 90, -110, 0), ('C', -80, -80, -110, -300, -120, -900 if leg else -200), ('Z',))
    for i in range(4):  # toes
        a = math.sin(t * 13 + i * 1.4) * 16 * wiggle
        toe = oval(400 + i * 34, 180 - i * 7 + a, 50 - i * 3, 40 - i * 2)
        shaded(c, toe, *SKINS, depth=12, shadow=False)
        c.drawOval(skia.Rect(408 + i * 34, 148 - i * 7 + a, 448 + i * 34, 174 - i * 7 + a), P(color=col('#ffe6dc', 170)))
    shaded(c, body, *SKINS, rim='#ffe4cc', depth=44)
    c.drawOval(skia.Rect(-50, -40, 26, 40), P(color=col('#a65f49', 90), blur=14))
    if numb:
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawRect(skia.Rect(-200, -160, 600, 300), P(color=col('#5f7fe0', int(140 * numb))))
        c.restore()
    if buzz:
        rnd = random.Random(11)
        for i in range(18):
            sparks(c, rnd.uniform(-80, 430), rnd.uniform(-20, 200), t * 1.3 + i * 0.37, 8, 70 * buzz, n=6, w=9)
    c.restore()


def cable(c, t, pinch=0.0, signal=1.0, chaos=0.0, stuck=False):
    """The nerve as a cable with light pulses; pinch 0..1 squashes it at y=850."""
    stroke(c, NERVE, '#8a5a10', 130); stroke(c, NERVE, '#ffd23f', 104); stroke(c, NERVE, '#fff0a0', 34)
    if pinch:
        for sg in (-1, 1):
            d = 190 - 135 * pinch
            block = rrect(530 + sg * d - (0 if sg > 0 else 300), 760, 530 + sg * d + (300 if sg > 0 else 0), 950, 70)
            shaded(c, block, '#8fa0d8', '#5a6aa8', '#232c58', depth=22)
    meas = skia.PathMeasure(NERVE, False); n = meas.getLength()
    for i in range(9):
        d = (t * 520 + i * n / 9) % n
        pos, _ = meas.getPosTan(d)
        if signal <= 0: continue
        if stuck and pos.y() > 800:
            continue
        glow(c, pos.x(), pos.y(), 80, '#ffffff', int(230 * signal)); c.drawCircle(pos.x(), pos.y(), 20, P(color=col('#ffffff')))
    if stuck:
        for i in range(5):
            y = 760 - i * 54 + math.sin(t * 9 + i) * 6
            glow(c, 537, y, 70, '#ffffff', 220); c.drawCircle(537, y, 18, P(color=col('#ffffff')))
    if chaos:
        rnd = random.Random(int(t * 11))
        for i in range(12):
            d = rnd.uniform(0.35, 1.0) * n
            pos, _ = meas.getPosTan(d)
            x, y = pos.x(), pos.y()
            p = skia.Path(); p.moveTo(x, y)
            for k in range(3):
                x += rnd.uniform(-80, 80); y += rnd.uniform(-80, 80); p.lineTo(x, y)
            stroke(c, p, '#ffffff', 9, int(235 * chaos))


def vessels(c, t, squeeze=0.0):
    """Tiny blood vessels feeding the nerve; cells stop when squeezed."""
    for sg, ph in ((-1, 0.0), (1, 0.5)):
        pts = path(('M', 420 + sg * 190, -60), ('C', 420 + sg * 190, 260, 540 + sg * 130, 560, 535 + sg * (110 - 80 * squeeze), 850),
                   ('C', 530 + sg * 130, 1060, 640, 1280 + sg * 60, 800, 1270 + sg * 130))
        w = 42
        stroke(c, pts, '#8a1a30', w + 14); stroke(c, pts, '#ff6f7c', w)
        meas = skia.PathMeasure(pts, False); n = meas.getLength()
        for i in range(12):
            d = ((t * 260 * max(0.06, 1 - squeeze) + i * n / 12 + ph * 90) % n)
            pos, _ = meas.getPosTan(d)
            c.drawCircle(pos.x(), pos.y(), 15, P(color=col('#b01030')))
        for a, b in ((0.3, -sg), (0.68, -sg)):
            pos, _ = meas.getPosTan(a * n)
            line(c, pos.x(), pos.y(), pos.x() - sg * 80, pos.y() + 40, '#ff6f7c', 16)


def inside(c, t, top='#3a1248', bot='#140a2c'):
    backdrop(c, top, bot)
    for i in range(16):
        y = i * 150 - 100
        stroke(c, path(('M', -100, y), ('Q', 540, y + 90 + math.sin(t * 1.3 + i) * 14, 1180, y)), '#8a2a58', 60, 90)


def sitter(c, t, s, expr, prev='neutral', x=460, y=610, size=0.8, leg_numb=0.0, k=None):
    """Person on a sofa sitting on their folded leg; the foot sticks out at the side."""
    shaded(c, rrect(60, 830, 1020, 1240, 90), '#5fc8b0', '#2a8a80', '#124a48', depth=34)
    c.save(); c.clipRect(skia.Rect(-800, -800, 1900, 1140))
    person(c, x, y, t, size, expr=expr, prev=prev, k=prog(s, 0.1, 0.25) if k is None else k, shirt=SHIRT_B, hair=HAIR_B)
    c.restore()
    shaded(c, rrect(20, 1240, 1060, 1400, 80), '#7fe0c8', '#3aa898', '#155a52', depth=30)
    jeans = ('#6f8fd8', '#3a5aa8', '#1a2a5a')
    lap = union(rrect(240, 1100, 840, 1270, 85), rrect(180, 1160, 620, 1300, 70))
    shaded(c, lap, *jeans, depth=30)
    stroke(c, path(('M', 300, 1255), ('Q', 560, 1180, 800, 1215)), '#1a2a5a', 14, 200)
    foot(c, 860, 1215, 0.55, t, numb=leg_numb, rot=6, leg=False)
    shin = rrect(660, 1090, 930, 1190, 50)
    shaded(c, shin, *jeans, depth=18, shadow=False)


# ---------------- shots ----------------
def d_floor(c, t, s, u):
    living(c, t)
    foot(c, 420, 1150, 1.25, t, numb=1.0, buzz=0.8)
    gesture(c, 'point', 760 + math.sin(t * 5) * 30, 1140, (1250, 700), s=1.0, rot=-118, mirror=True, shirt=SHIRT_B)
    pop_text(c, 'numb!', 730, 730, s - 0.2, 150, fillc='#ffffff')


def d_sofa(c, t, s, u):
    living(c, t, '#6a7ae0', '#202860')
    sitter(c, t, s, 'worried', 'neutral', leg_numb=1.0)


def d_complain(c, t, s, u):
    inside(c, t)
    cable(c, t, pinch=0.7, stuck=True)
    pop_text(c, 'help!', 790, 640, s - 0.2, 140, fillc='#ffffff', rot=8)


def d_what(c, t, s, u):
    living(c, t, '#3a8ab0', '#14304a')
    sitter(c, t, s, 'thinking', 'worried', leg_numb=1.0)
    pop_text(c, '?', 870, 620, s - 0.1, 240)


def d_sit(c, t, s, u):
    living(c, t)
    drop = 70 * (1 - ease_out(prog(s, 0.2, 0.5)))
    sitter(c, t, s, 'aha', 'neutral', y=610 - drop)
    flow_arrows(c, path(('M', 320, 940), ('L', 320, 1180)), t, s - 0.4, '#ffd23f', size=44, gap=80, speed=260)
    flow_arrows(c, path(('M', 700, 940), ('L', 700, 1180)), t, s - 0.4, '#ffd23f', size=44, gap=80, speed=260)


def d_press(c, t, s, u):
    inside(c, t)
    cable(c, t, pinch=ease_in_out(prog(s, 0.1, 0.9)))
    tag(c, 'nerve', 800, 560, 560, 640, s - 0.3)
    tag(c, 'your weight', 290, 650, 300, 830, s - 0.8)


def d_cable(c, t, s, u):
    inside(c, t, '#58b8ff', '#1a4a90')
    cable(c, t)
    tag(c, 'like a cable', 800, 560, 570, 640, s - 0.3)


def d_ends(c, t, s, u):
    backdrop(c, '#2f9bff', '#1b2a6e')
    person(c, 320, 620, t, 0.62, expr='neutral', shirt=SHIRT_B, hair=HAIR_B, look=(0.6, 0.6))
    foot(c, 690, 1180, 0.6, t, wiggle=0.6, leg=False)
    wire = path(('M', 360, 700), ('C', 620, 800, 500, 1000, 690, 1160))
    stroke(c, wire, '#8a5a10', 38); stroke(c, wire, '#ffd23f', 24)
    flow_arrows(c, wire, t, s, '#ffffff', size=30, gap=90, speed=380)
    tag(c, 'foot  <->  brain', 540, 400, age=s - 0.3, size=58)


def d_vessel(c, t, s, u):
    inside(c, t)
    cable(c, t, pinch=0.75, signal=0.6)
    vessels(c, t, squeeze=ease_in_out(prog(s, 0.2, 0.9)))
    tag(c, 'blood supply squeezed', 540, 380, age=s - 0.4, size=52, bg='#ff9aa8')


def d_vessel_close(c, t, s, u):
    inside(c, t, '#ff9a9a', '#9a2a48')
    cable(c, t, pinch=0.85, signal=0.4, stuck=True)
    vessels(c, t, squeeze=0.95)


def d_stall(c, t, s, u):
    inside(c, t, '#0a1a30', '#02060f')
    cable(c, t, pinch=1.0, stuck=True)
    tag(c, 'signals stuck', 750, 520, 560, 640, s - 0.2)


def d_numb(c, t, s, u):
    living(c, t)
    foot(c, 420, 1150, 1.25, t, numb=ease_in_out(prog(s, 0.0, 1.0)))
    for i in range(3):
        v = (t * 0.6 + i / 3) % 1
        pop_text(c, 'z', 720 + i * 90 + 40 * v, 900 - 300 * v - i * 60, s - 0.2 - 0.3 * i, 100 + i * 24, fillc='#bfe4ff')
    tag(c, 'numb', 540, 420, age=s - 0.4, size=60)


def d_myth(c, t, s, u):
    backdrop(c, '#2a3050', '#10142a')
    foot(c, 430, 1140, 1.25, t, numb=1.0)
    tag(c, '"my foot lost its blood"', 540, 440, age=s - 0.2, size=52)
    k = ease_back(prog(s, 1.3, 0.3), 2.0)
    if k > 0:
        c.save(); c.translate(540, 560); c.scale(k, k); c.rotate(-7)
        r = skia.Rect(-190, -70, 190, 70)
        c.drawRoundRect(r, 30, 30, P(color=col('#ff3d5e'))); c.drawRoundRect(r, 30, 30, P(color=col('#ffffff'), stroke=10))
        f = font(80); w = f.measureText('not quite'); c.drawString('not quite', -w / 2, 28, f, P(color=col('#ffffff')))
        c.restore()


def d_story(c, t, s, u):
    inside(c, t)
    cable(c, t, pinch=0.9, stuck=True)
    highlight(c, rrect(470, 740, 610, 970, 60), t, s - 0.2, hexcol='#8dff9e', width=11, fill=30)
    tag(c, "it's mostly the NERVE", 540, 380, age=s - 0.2, size=56, bg='#8dff9e')


def d_move(c, t, s, u):
    living(c, t)
    shift = ease_in_out(prog(s, 0.1, 0.6))
    foot(c, 420, 1150 - 120 * math.sin(shift * math.pi), 1.25, t, numb=1 - shift * 0.6, rot=-8 * math.sin(shift * math.pi))
    flow_arrows(c, path(('M', 800, 1100), ('C', 880, 900, 840, 700, 700, 600)), t, s, '#ffd23f', size=40, gap=110, speed=330)
    tag(c, 'you move', 540, 420, age=s - 0.2, size=60)


def d_release(c, t, s, u):
    """Signature shot: the pressure lifts and the blood rushes back."""
    inside(c, t)
    k = 1 - ease_back(clamp(prog(s, 0.2, 0.5)), 1.6)
    cable(c, t, pinch=max(0.0, k), signal=1.0, stuck=s < 0.45)
    vessels(c, t * (1 + 1.5 * prog(s, 0.4, 0.3)), squeeze=max(0.0, k))
    pop_text(c, 'WHOA!', 720, 560, s - 0.7, 130, rot=8)


def d_chaos(c, t, s, u):
    inside(c, t, '#3aa0e8', '#10306a')
    cable(c, t, chaos=1.0)
    vessels(c, t * 1.6)
    tag(c, 'random signals!', 540, 400, age=s - 0.3, size=58, bg='#ffd23f')


def d_needles(c, t, s, u):
    living(c, t)
    foot(c, 420, 1150, 1.25, t, buzz=1.0)
    pop_text(c, 'pins &', 690, 560, s - 0.2, 140)
    pop_text(c, 'needles!', 690, 720, s - 0.45, 140, rot=5)


def d_face(c, t, s, u):
    living(c, t)
    sitter(c, t, s, 'wince', 'neutral')
    sparks(c, 960, 1240, t, 80, 200, n=12)


def d_wiggle(c, t, s, u):
    living(c, t)
    foot(c, 420, 1150, 1.25, t, wiggle=1.0, buzz=0.35)
    tag(c, 'wiggle your toes', 660, 880, age=s - 0.2, size=50)


def d_quick(c, t, s, u):
    backdrop(c, '#20406e', '#7a3b63')
    clock(c, 540, 780, 250, 2 + t * 0.35)
    foot(c, 430, 1150, 0.5, t, wiggle=0.8, buzz=max(0.0, 0.8 - s * 0.45), leg=False)
    tag(c, 'usually passes quickly', 540, 420, age=s - 0.3, size=54, bg='#8dff9e')


def d_wait(c, t, s, u):
    living(c, t)
    person(c, 540, 860, t, 0.95, expr='thinking', prev='aha', k=prog(s, 0.1, 0.25), shirt=SHIRT_B, hair=HAIR_B)
    gesture(c, 'open', 830, 1010 + math.sin(t * 4) * 12, (1150, 1900), s=1.1, shirt=SHIRT_B)
    tag(c, 'feel it first, then stand', 540, 420, age=s - 0.3, size=52)


def d_doctor(c, t, s, u):
    living(c, t)
    person(c, 540, 900, t, 0.95, expr='worried', prev='thinking', k=prog(s, 0.1, 0.25), shirt=SHIRT_B, hair=HAIR_B)
    doctor_cross(c, 540, 480, s - 0.3)
    tag(c, 'no pressure, still numb?', 540, 680, age=s - 0.8, size=46)


def d_keeps(c, t, s, u):
    backdrop(c, '#2a3050', '#10142a')
    foot(c, 420, 1100, 1.15, t, numb=0.5 + 0.5 * math.sin(t * 3), buzz=0.4)
    for i in range(3):
        k = ease_back(prog(s, 0.3 + i * 0.4, 0.3), 2.0)
        if k > 0:
            c.save(); c.translate(280 + i * 260, 520); c.scale(k, k)
            shaded(c, rrect(-90, -90, 90, 90, 24), '#ffffff', '#dfe6f6', '#8a94b8', depth=12)
            c.drawRect(skia.Rect(-90, -90, 90, -40), P(color=col('#ff3d5e')))
            line(c, -34, -4, 34, 58, '#1b2a4a', 16); line(c, -34, 58, 34, -4, '#1b2a4a', 16)
            c.restore()
    tag(c, 'again and again?', 540, 700, age=s - 0.6, size=50)


def d_reboot(c, t, s, u):
    inside(c, t)
    cable(c, t)
    for i in range(3):
        v = (t * 1.2 + i / 3) % 1
        c.drawCircle(537, 850, 80 + 300 * v, P(color=col('#8dff9e', int(230 * (1 - v))), stroke=16))
    tag(c, 'rebooting...' if s < 1.3 else 'back online', 800, 520, age=s - 0.2, size=52, bg='#8dff9e')


def d_happy(c, t, s, u):
    living(c, t)
    sitter(c, t, s, 'aha', 'wince')
    sparks(c, 540, 760, t, 320, 440)


def cricket(c, t, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    dark = ('#8a6a3a', '#5a3f20', '#261808')
    for dx, dy in ((-200, 0), (-60, 40), (90, 30)):
        stroke(c, path(('M', dx, 40), ('L', dx - 70, 130 + dy), ('L', dx - 40, 200)), '#3a2810', 26)
    stroke(c, path(('M', -120, 0), ('L', -330, -190), ('L', -420, 190)), '#5a3f20', 38)
    shaded(c, oval(-40, 30, 260, 100), *dark, depth=26)
    shaded(c, oval(230, -20, 100, 90), *dark, depth=20)
    c.drawCircle(265, -40, 24, P(color=col('#0a0604'))); c.drawCircle(257, -48, 8, P(color=col('#ffffff')))
    for i, sg in enumerate((-1, 1)):
        stroke(c, path(('M', 290, -90), ('Q', 420 + i * 60, -340, 340 + i * 190, -430 + math.sin(t * 4 + i) * 30)), '#5a3f20', 12)
    lift = 30 + math.sin(t * 34) * 18
    c.save(); c.translate(110, -50); c.rotate(lift * 0.5)
    wing = path(('M', 0, 0), ('C', -120, -130, -360, -120, -420, -20), ('C', -300, 40, -120, 40, 0, 0), ('Z',))
    c.drawPath(wing, P(color=col('#e8c888', 190))); stroke(c, wing, '#8a6a3a', 10)
    for k in range(5):
        line(c, -40 - k * 70, -8, -100 - k * 66, -66, '#8a6a3a', 6, 180)
    c.restore(); c.restore()


def d_next(c, t, s, u):
    """Teaser: a chirping cricket at night."""
    backdrop(c, '#0e1740', '#05060f')
    c.drawCircle(830, 480, 90, P(color=col('#fff6d0')))
    stroke(c, path(('M', -100, 1180), ('Q', 540, 1080, 1180, 1220)), '#2a7a3a', 90)
    cricket(c, t, 520, 920, 1.05)
    waves(c, 520, 720, t, -90, reach=280, spread=110, hexcol='#ffe27a')
    pop_text(c, 'chirp!', 300, 520, s - 0.3, 130)


SHOTS = [
    dict(at=(0, 0, 0), bg='warm', draw=d_floor, cam=((560, 1080, 1.22), (560, 1040, 1.08)), shake=0.1),
    dict(at=(0, 0, 0.3), bg='warm', draw=d_sofa, cam=((540, 960, 0.98), (600, 1000, 1.12))),
    dict(at=(0, 0, 0.62), bg='tissue', draw=d_complain, cam=((540, 860, 1.05), (540, 860, 1.2)), rot=(3, -2)),
    dict(at=(0, 1, 0), bg='warm', draw=d_what, cam=((580, 860, 1.2), (560, 880, 1.04)), rot=(-4, 2)),
    dict(at=(1, 0, 0), bg='warm', draw=d_sit, cam=((540, 980, 1.0), (520, 1030, 1.18))),
    dict(at=(1, 0, 0.55), bg='tissue', draw=d_press, cam=((540, 820, 1.05), (540, 850, 1.22)), shake=0.8),
    dict(at=(1, 1, 0), bg='tissue', draw=d_cable, cam=((540, 760, 0.95), (540, 900, 1.15))),
    dict(at=(1, 1, 0.5), bg='sky', draw=d_ends, cam=((540, 880, 0.98), (560, 900, 1.12))),
    dict(at=(2, 0, 0), bg='tissue', draw=d_vessel, cam=((540, 820, 1.0), (540, 850, 1.16))),
    dict(at=(2, 0, 0.55), bg='void', draw=d_vessel_close, cam=((540, 850, 1.55), (540, 860, 1.8)), rot=(-4, 3)),
    dict(at=(2, 1, 0), bg='tissue', draw=d_stall, cam=((540, 760, 1.1), (540, 740, 1.3))),
    dict(at=(2, 1, 0.55), bg='warm', draw=d_numb, cam=((600, 1020, 1.1), (580, 1060, 0.98))),
    dict(at=(3, 0, 0), bg='steel', draw=d_myth, cam=((540, 960, 0.98), (540, 940, 1.1))),
    dict(at=(3, 0, 0.6), bg='void', draw=d_story, cam=((540, 820, 1.05), (540, 840, 1.25)), shake=0.2),
    dict(at=(4, 0, 0), bg='warm', draw=d_move, cam=((560, 960, 1.0), (560, 960, 1.14))),
    dict(at=(4, 0, 0.4), bg='tissue', draw=d_release, cam=((540, 850, 1.3), (540, 840, 1.05)), shake=0.4),
    dict(at=(4, 1, 0), bg='void', draw=d_chaos, cam=((540, 900, 1.0), (560, 940, 1.18)), rot=(-4, 3)),
    dict(at=(4, 1, 0.45), bg='warm', draw=d_needles, cam=((580, 1000, 1.0), (560, 1040, 1.16)), shake=0.25),
    dict(at=(4, 1, 0.75), bg='room', draw=d_face, cam=((560, 940, 1.05), (600, 980, 1.22))),
    dict(at=(5, 0, 0), bg='warm', draw=d_wiggle, cam=((720, 1180, 1.45), (640, 1120, 1.25))),
    dict(at=(5, 0, 0.55), bg='room', draw=d_quick, cam=((540, 880, 1.0), (540, 900, 1.12))),
    dict(at=(5, 1, 0), bg='cabin', draw=d_wait, cam=((560, 900, 1.0), (580, 920, 1.14))),
    dict(at=(6, 0, 0), bg='steel', draw=d_keeps, cam=((540, 900, 0.98), (540, 880, 1.1))),
    dict(at=(6, 0, 0.55), bg='room', draw=d_doctor, cam=((540, 860, 1.08), (540, 850, 0.98))),
    dict(at=(7, 0, 0), bg='void', draw=d_reboot, cam=((540, 820, 1.0), (540, 850, 1.2))),
    dict(at=(7, 0, 0.6), bg='warm', draw=d_happy, cam=((540, 900, 1.15), (540, 920, 1.0))),
    dict(at=(7, 1, 0), bg='night', draw=d_next, cam=((540, 860, 1.0), (520, 880, 1.18))),
    dict(at=(7, 2, 0), bg='warm', draw=d_floor, cam=((560, 1000, 1.0), (560, 1060, 1.18))),
]

frame = make_frame(SHOTS, ['Why does your foot', 'fall ASLEEP?'], hook_fill='#c8641a')

EPISODE = dict(
    title='Why does your foot fall asleep?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('Your foot is not really asleep. One of its nerves is being squashed.',
                     'Your FOOT is not|really asleep.|A NERVE is|being squashed.'),
                    ('So what is going on down there?', 'So what is|going ON?')],
           S((None, 0, 'pop'), (0, 2.0, 'boing'), (1, 0.0, 'click')), lead=0.1),
        sc('sit', [('When you sit on your leg for a while, your weight presses on a nerve.',
                    'Sit on your LEG:|your weight PRESSES|on a nerve.'),
                   ('A nerve is like a cable, carrying messages between your foot and your brain.',
                    'A nerve is a CABLE:|messages between|FOOT and BRAIN.')],
           S((0, 0.4, 'boing'), (0, 2.6, 'click'), (1, 2.0, 'pop'))),
        sc('blood', [('The pressure also squeezes the tiny blood vessels that feed that nerve.',
                      'It also SQUEEZES|the tiny vessels|that FEED it.'),
                     ('Now it struggles to send signals, so your foot feels numb.',
                      'Signals get STUCK,|so your foot|feels NUMB.')],
           S((0, 0.8, 'click'), (1, 2.0, 'pop'))),
        sc('myth', [('Many people think the whole foot lost its blood, but it is mostly the nerve.',
                     'Not the whole|foot losing BLOOD:|it is mostly|the NERVE.')],
           S((0, 1.6, 'boing'), (0, 3.0, 'pop'))),
        sc('release', [('Then you move, the pressure lifts, and blood flows back to the nerve.',
                        'You MOVE:|pressure lifts,|blood flows BACK.'),
                       ('It wakes up in a jumble of signals, and you feel pins and needles.',
                        'A JUMBLE|of signals:|pins and NEEDLES!')],
           S((0, 0.3, 'click'), (0, 1.6, 'sparkle'), (1, 2.0, 'ding')), tail=0.8, signature=True),
        sc('wiggle', [('Wiggle your toes and give it a moment. It usually passes quickly.',
                       'Wiggle your TOES.|It usually passes|QUICKLY.'),
                      ('And wait until you can feel your foot before you stand up.',
                       'FEEL your foot|before you|STAND up.')],
           S((0, 0.3, 'pop'), (1, 0.3, 'click'))),
        sc('doctor', [('If numbness keeps coming back without any pressure, or does not go away, see a doctor.',
                       'Numb again and again,|with NO pressure,|or it STAYS?|See a DOCTOR.')],
           S((0, 0.5, 'click'), (0, 3.4, 'pop'))),
        sc('outro', [('So pins and needles is your nerve getting back online.', 'Pins and needles:|your nerve getting|back ONLINE.'),
                     ('Next: how crickets chirp with their wings.', 'Next: how CRICKETS|chirp with wings.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 1.4, 'sparkle'), (1, 0.2, 'boing'), (2, 0.1, 'chime')), tail=1.0),
    ])
