"""Episode 98 (EN, general audience, look v2): Why do cats' eyes shine in the dark?
Facts checked (Wikipedia "Tapetum lucidum"; WGBH/The Conversation "Why do cats' eyes glow in the dark?"; Popular
Science "Why cat eyes glow"):
- The tapetum lucidum sits right behind the retina and reflects light back through it: a second chance to absorb it.
  Cats' tapetum uses riboflavin and zinc.
- Domestic cats can see in conditions only about 16 % as bright as people need (~one sixth).
- Eyeshine is reflected light (flashlight, headlights); no light, no glow. Typically yellow-green to orange.
- Humans have no tapetum; red-eye in photos is a weak reflection from the choroid (blood-rich layer).
- Trade-off: the extra scatter slightly blurs the image.
- Road studs called "cat's eyes" (1930s) send headlight light back.

Treatment:
1. Candidates: (a) "lamps vs mirrors" myth flip; (b) ride along with one particle of light; (c) human eye vs cat eye.
   Chosen (a) as the frame with (b) as the middle.
2. Arc: claim (no light of their own) -> mirror layer -> second chance -> your own light coming back (aha) -> us ->
   trade-off -> road studs -> the two eyes from the hook.
3. Benchmark: eye cut-away medical animations and night photography - learn depth and light; copy no designs.
4. Signature shot: a torch beam enters the eyes and comes straight back, filling the frame with green light.
5. Camera: push-ins on the face, side view cut-away with pans, extreme close-up in the retina, wide street shots.
6. Not yesterday's film: opens on two eyes in the dark (ep_097 opened on hands).
"""
import math, random
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog

SKIN = ('#ffd9b8', '#f0b08a', '#a9604f')


def face(c, t, shine=1.0, pupil=0.75, look=(0, 0), fur=CAT_GREY, body=True):
    if body: cat_body(c, 540, 930, 1.0, t, fur)
    cat_head(c, 540, 930, 1.12, t, shine=shine, pupil=pupil, fur=fur, look=look)


def d_dark_eyes(c, t, s, u):
    cat_head(c, 540, 930, 1.3, t, shine=1.0, pupil=0.6, fur=('#3a4170', '#1c2044', '#0a0c20'))


def d_face_lit(c, t, s, u):
    night_city(c, t, 1500)
    face(c, t, shine=0.55 + 0.45 * ease_in_out(prog(s, 0.1, 0.5)), pupil=0.85, look=(math.sin(t * 1.5) * 0.5, 0))


def d_face_question(c, t, s, u):
    face(c, t, shine=0.0, pupil=0.3 + 0.6 * ease_in_out(prog(s, 0.2, 1.0)), fur=CAT_GINGER, look=(0.4 * math.sin(t * 2), -0.2))


def d_eye_whole(c, t, s, u, mirror=1.0, mark=False, rays=True):
    eye_cut(c, 530, 940, 400, t, mirror=mirror)
    if rays:
        for i in range(5):
            ph = (t * 0.75 + i * 0.2) % 1
            yy = 940 + (i - 2) * 60
            x = lerp(-120, 530 + 320, ph)
            y = lerp(940 + (i - 2) * 150, yy, clamp((x + 120) / 440))
            line(c, x - 90, y, x, y, '#fff3a0', 9, 130); photon(c, x, y, 11)
    if mark:
        hp = skia.Path(); hp.addArc(skia.Rect(530 - 362, 940 - 362, 530 + 362, 940 + 362), -50, 100)
        highlight(c, hp, t, s, width=14, fill=0)


def d_mirror_zoom(c, t, s, u):
    d_eye_whole(c, t, s, u, mark=True, rays=False)
    tag(c, 'TAPETUM', 560, 640, 862, 800, s - 0.3)
    tag(c, 'retina', 400, 1180, 790, 1100, s - 0.6, size=40)


def d_bounce(c, t, s, u):
    eye_cut(c, 530, 940, 400, t)
    for i in range(3):
        ph = (s * 0.55 + i / 3) % 1
        yy = 940 + (i - 1) * 150
        hit = 530 + math.sqrt(max(0, 362 ** 2 - (yy - 940) ** 2))
        if ph < 0.55:
            x = lerp(120, hit, ph / 0.55); y = yy
        else:
            k = (ph - 0.55) / 0.45
            x = lerp(hit, 40, k); y = lerp(yy, 940 + (i - 1) * 40, k)
        line(c, x + (-110 if ph < 0.55 else 110), y, x, y, '#fff3a0', 12, 150); photon(c, x, y, 16)
        if 0.52 < ph < 0.66: glow(c, hit, yy, 150, '#f6ffc0', 230)


def retina(c, t, s, hits=True, first=True):
    xs = [150, 330, 510, 690, 870]
    mirror_floor(c, 1330, t)
    lit = {}
    for i in range(10):
        ph = (s * 0.6 + i * 0.137) % 1
        gap = 240 + 180 * (i % 4)          # photons travel between the sensors on the way down
        if ph < 0.5:
            x, y = gap, lerp(300, 1320, ph / 0.5)
        else:
            k = (ph - 0.5) / 0.5
            tx = xs[(i % 4) + 1] if i % 2 else xs[i % 4]
            x = lerp(gap, tx, ease_out(k)); y = lerp(1320, 960, k)
            if k > 0.85: lit[tx] = max(lit.get(tx, 0), 1 - abs(k - 0.95) / 0.1)
        line(c, x, y - (70 if ph < 0.5 else -70), x, y, '#fff3a0', 8, 140); photon(c, x, y, 12)
    for xx in xs:
        rod(c, xx, 700, 1200, 104, clamp(lit.get(xx, 0)) if hits else 0, t)


def d_retina(c, t, s, u): retina(c, t, s)


def d_sensors(c, t, s, u):
    retina(c, t, s + 0.7)
    tag(c, 'light sensors', 540, 560, 510, 720, s - 0.2)


def d_meter(c, t, s, u):
    """One sixth: six light orbs for us, one for the cat."""
    plain = ['#ffe27a', '#ffb33c']
    person(c, 300, 760, t, 0.62, expr='worried', prev='neutral', k=prog(s, 0.2, 0.25), look=(0.6, 0.0))
    cat_head(c, 790, 760, 0.55, t, shine=0.35, pupil=0.95)
    for i in range(6):
        k = ease_back(prog(s, 0.15 + i * 0.09, 0.25), 2.0)
        x, y = 170 + (i % 3) * 130, 1140 + (i // 3) * 130
        if k > 0:
            glow(c, x, y, 110 * k, '#ffd23f', 180); c.drawCircle(x, y, 44 * k, radial(x - 12, y - 14, 60, ['#ffffff', '#ffe27a', '#ffb33c']))
    k = ease_back(prog(s, 0.8, 0.25), 2.0)
    if k > 0:
        glow(c, 790, 1200, 110 * k, '#ffd23f', 180); c.drawCircle(790, 1200, 44 * k, radial(778, 1186, 60, ['#ffffff', '#ffe27a', '#ffb33c']))
    tag(c, 'you: 6', 300, 1420 - 120, age=s - 0.7)
    tag(c, 'cat: 1', 790, 1310, age=s - 0.95)


def d_prowl(c, t, s, u):
    night_city(c, t, 1300)
    c.drawCircle(840, 420, 90, radial(820, 400, 140, ['#ffffff', '#cfd8ff', '#8d98d8'])); glow(c, 840, 420, 300, '#aab8ff', 90)
    x = 200 + 520 * u
    cat_body(c, x, 1000, 0.55, t); cat_head(c, x, 1000, 0.55, t, shine=0.5, pupil=0.95)


def d_torch(c, t, s, u):
    night_city(c, t, 1500)
    a = math.atan2(800 - 1420, 660 - 200)
    k = ease_out(prog(s, 0.0, 0.5))
    beam(c, 290, 1360, a, 900 * k, 260, 150)
    cat_body(c, 690, 790, 0.62, t); cat_head(c, 690, 790, 0.66, t, shine=ease_in_out(prog(s, 0.35, 0.3)), pupil=0.9, look=(-0.6, 0.4))
    torch(c, 220, 1410, a, 1.0)
    if s > 0.5:
        rp = path(('M', 640, 850), ('L', 320, 1330))
        flow_arrows(c, rp, t, s - 0.5, '#e8ff7a', size=46, gap=130, speed=420)


def d_flood(c, t, s, u):
    cat_head(c, 540, 930, 1.25, t, shine=1.0, pupil=0.8)
    k = prog(s, 0.0, 0.3)
    for sg in (-1, 1):
        ex, ey = 540 + sg * 178, 917
        for j in range(12):
            a = j / 12 * math.tau + t * 0.4 * sg
            v = (s * 1.8 + j * 0.31) % 1
            line(c, ex + math.cos(a) * (130 + 420 * v), ey + math.sin(a) * (130 + 420 * v),
                 ex + math.cos(a) * (220 + 520 * v), ey + math.sin(a) * (220 + 520 * v), '#f4ffb8', 14, int(190 * (1 - v) * k), 3)


def d_car(c, t, s, u):
    night_city(c, t, 1180)
    car_front(c, 540, 1250 + 120 * u, 0.75 + 0.45 * u, t)
    for sg in (-1, 1):
        beam(c, 540 + sg * 180, 1300, math.pi / 2 + sg * 0.25, 800, 220, 90)
    for i in range(4):
        v = (t * 1.6 + i / 4) % 1
        line(c, 540, 1500 + 700 * v * v, 540, 1530 + 800 * v * v, '#ffe27a', 16, 200)


def d_dark_none(c, t, s, u):
    k = ease_in_out(prog(s, 0.25, 0.7))
    night_city(c, t, 1500)
    face(c, t, shine=max(0, 1 - k * 1.6), pupil=1.0)
    c.drawRect(skia.Rect(-600, -600, 1700, 2600), P(color=col('#02030a', int(225 * k))))


def d_switch(c, t, s, u):
    night_city(c, t, 1500)
    on = 1.0 if (s % 1.0) < 0.55 else 0.0
    a = math.atan2(800 - 1420, 660 - 200)
    if on: beam(c, 290, 1360, a, 900, 260, 150)
    cat_body(c, 690, 790, 0.62, t); cat_head(c, 690, 790, 0.66, t, shine=on, pupil=0.9)
    torch(c, 220, 1410, a, 1.0, on)
    c.drawRect(skia.Rect(-600, -600, 1700, 2600), P(color=col('#02030a', 0 if on else 190)))
    if not on: cat_head(c, 690, 790, 0.66, t, shine=0.0, pupil=1.0, fur=('#20243c', '#12142a', '#080914'))


def d_human(c, t, s, u):
    person(c, 540, 820, t, 1.15, expr='thinking', prev='neutral', k=prog(s, 0.15, 0.25), look=(0.5 * math.sin(t * 2), -0.3))


def d_human_eye(c, t, s, u):
    eye_cut(c, 530, 940, 400, t, mirror=0.0)
    hp = skia.Path(); hp.addArc(skia.Rect(530 - 362, 940 - 362, 530 + 362, 940 + 362), -50, 100)
    k = 0.5 + 0.5 * math.sin(t * 7)
    stroke(c, hp, '#ffffff', 10, int(120 + 120 * k))
    tag(c, 'no mirror here', 520, 640, 862, 830, s - 0.2)


def d_photo(c, t, s, u):
    """A phone photo with red-eye."""
    c.save(); c.translate(540, 960); c.rotate(-4 + 3 * u); c.translate(-540, -960)
    frame_p = rrect(150, 440, 930, 1420, 40)
    shaded(c, frame_p, '#ffffff', '#eef0f8', '#aab0c8', depth=24)
    c.save(); c.clipPath(rrect(185, 475, 895, 1340, 22), doAntiAlias=True)
    c.drawColor(col('#1c2244'))
    person(c, 540, 800, t, 1.0, expr='surprised', prev='neutral', k=prog(s, 0.1, 0.2))
    fl = 1 - prog(s, 0.0, 0.35)
    for sg in (-1, 1):
        ex, ey = 540 + sg * 82, 800
        k = ease_in_out(prog(s, 0.25, 0.25))
        glow(c, ex, ey, 66, '#ff2a2a', int(220 * k)); c.drawCircle(ex, ey, 17, P(color=col('#ff3030', int(255 * k))))
        c.drawCircle(ex - 6, ey - 6, 5, P(color=col('#ffffff', int(230 * k))))
    c.drawColor(col('#ffffff', int(255 * fl)))
    c.restore(); c.restore()


def d_choroid(c, t, s, u):
    eye_cut(c, 530, 940, 400, t, mirror=0.0)
    box = skia.Rect(530 - 368, 940 - 368, 530 + 368, 940 + 368)
    arc = skia.Path(); arc.addArc(box, -55, 110)
    stroke(c, arc, '#ff3b30', 34, 230); stroke(c, arc, '#ff9a80', 8, 220)
    flow_arrows(c, arc, t, s, '#ffd0c0', size=18, gap=70, speed=120)
    for i in range(3):
        v = (s * 0.8 + i / 3) % 1
        x = lerp(850, 120, v); photon(c, x, 940 + (i - 1) * 90 * (1 - v), 12, '#ff5040')
    tag(c, 'blood vessels', 520, 640, 852, 820, s - 0.15)


def scene_view(c, t):
    night_city(c, t, 1300)
    c.drawCircle(260, 430, 100, P(color=col('#fff4c8'))); glow(c, 260, 430, 320, '#ffe9a0', 110)
    cat_body(c, 640, 1010, 0.6, t, CAT_GINGER); cat_head(c, 640, 1010, 0.6, t, shine=0.0, pupil=0.7, fur=CAT_GINGER)


def d_blur(c, t, s, u):
    w = 540 + 560 * (0.5 - ease_in_out(prog(s, 0.2, 1.4)) * 0.62)
    scene_view(c, t)
    c.save(); c.clipRect(skia.Rect(w, -600, 2000, 2600))
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(16, 16)))
    scene_view(c, t)
    c.restore(); c.restore()
    line(c, w, -100, w, 2100, '#ffffff', 10)
    tag(c, 'sharp', w - 180, 640, age=s - 0.3)
    tag(c, 'blurrier', w + 190, 640, age=s - 0.5)


def d_scatter(c, t, s, u):
    mirror_floor(c, 1180, t)
    for xx in (180, 420, 660, 900):
        rod(c, xx, 620, 980, 96, max(0.0, math.sin(t * 3 + xx)) * 0.5, t)
    for i in range(9):
        ph = (s * 0.7 + i / 9) % 1
        x0 = 540 + (i - 4) * 40
        if ph < 0.5:
            x, y = x0, lerp(350, 1170, ph / 0.5)
        else:
            k = (ph - 0.5) / 0.5
            x = x0 + math.sin(i * 2.7) * 420 * k; y = lerp(1170, 450, k)
        photon(c, x, y, 15)


def d_road(c, t, s, u):
    night_city(c, t, 800)
    c.drawRect(skia.Rect(-500, 800, 1600, 2600), grad(0, 800, 0, 1800, [col('#1b1e36'), col('#3a3d5a')]))
    for i in range(7):
        v = (i / 7 + t * 0.35) % 1
        y = 800 + 1400 * v * v; sc = 0.12 + 1.1 * v * v
        for sg in (-1, 1):
            line(c, 540 + sg * (60 + 640 * v * v), y, 540 + sg * (70 + 700 * v * v), y + 120 * v * v + 8, '#e8ecf8', 4 + 22 * v, 220)
        reflector(c, 540, y, sc * 0.5, 0.5 + 0.5 * math.sin(t * 5 + i), t)


def d_stud(c, t, s, u):
    c.drawRect(skia.Rect(-500, 1020, 1600, 2600), grad(0, 1020, 0, 1800, [col('#3a3d5a'), col('#12131f')]))
    k = ease_in_out(prog(s, 0.3, 0.35))
    beam(c, -100, 1500, math.atan2(-520, 620), 900, 180, 170)
    reflector(c, 540, 1000, 1.4, k, t)
    if s > 0.5:
        flow_arrows(c, path(('M', 470, 1070), ('L', -60, 1520)), t, s - 0.5, '#e8ff7a', size=52, gap=150, speed=480)
    tag(c, "road stud: 'cat's eye'", 540, 620, 540, 820, s - 0.2)


def d_lamp(c, t, s, u):
    """A lamp that gets crossed out: eyes are not lamps."""
    glow(c, 540, 820, 420, '#ffe27a', 120)
    bulb = union(oval(540, 820, 190), rrect(450, 960, 630, 1110, 36))
    shaded(c, bulb, '#fff8d0', '#ffd23f', '#b07c10', depth=40)
    for i in range(3): line(c, 455, 1010 + i * 34, 625, 1000 + i * 34, '#5a5f78', 16)
    k = ease_back(prog(s, 0.35, 0.3), 2.0)
    if k > 0:
        c.save(); c.translate(540, 900); c.scale(k, k)
        for sg in (-1, 1):
            line(c, -230, -230 * sg, 230, 230 * sg, '#2a0a18', 78); line(c, -230, -230 * sg, 230, 230 * sg, '#ff3d6e', 52)
        c.restore()


def d_end(c, t, s, u):
    cat_head(c, 540, 930, 1.3, t, shine=1.0, pupil=0.6, fur=('#3a4170', '#1c2044', '#0a0c20'))


def d_next(c, t, s, u):
    """Teaser: an old bolt, rusting."""
    head = union(rrect(330, 620, 750, 820, 40), rrect(460, 800, 620, 1400, 24))
    shaded(c, head, '#dfe6f4', '#8793ae', '#323a54', depth=46)
    for i in range(9): line(c, 462, 900 + i * 52, 618, 930 + i * 52, '#323a54', 14, 200)
    k = ease_in_out(prog(s, 0.2, 2.0))
    c.save(); c.clipPath(head, doAntiAlias=True)
    rnd = random.Random(8)
    for i in range(150):
        x, y = rnd.uniform(320, 760), rnd.uniform(610, 1400)
        r = rnd.uniform(10, 54) * clamp(k * 1.7 - rnd.random() * 0.7)
        if r > 1: c.drawCircle(x, y, r, P(color=col(rnd.choice(['#b5451b', '#e8772e', '#7a2c10']), 235), blur=4))
    c.restore()


C = (540, 960)
SHOTS = [
    # hook
    dict(at=(0, 0, 0), bg='void', draw=d_dark_eyes, cam=((540, 930, 1.35), (540, 930, 1.05))),
    dict(at=(0, 0, 0.55), bg='night', draw=d_face_lit, cam=((540, 960, 0.92), (540, 940, 1.04))),
    dict(at=(0, 1, 0), bg='room', draw=d_face_question, cam=((540, 920, 1.25), (540, 900, 1.45)), rot=(4, -2)),
    # mirror layer
    dict(at=(1, 0, 0), bg='tissue', draw=d_eye_whole, cam=((540, 940, 0.9), (600, 940, 1.02))),
    dict(at=(1, 0, 0.45), bg='void', draw=d_eye_whole, cam=((720, 900, 1.7), (780, 940, 2.0)), rot=(-5, 0)),
    dict(at=(1, 0, 0.72), bg='tissue', draw=d_mirror_zoom, cam=((600, 950, 1.0), (640, 940, 1.14))),
    dict(at=(1, 1, 0), bg='void', draw=d_bounce, cam=((540, 940, 1.02), (600, 940, 1.14))),
    dict(at=(1, 1, 0.55), bg='tissue', draw=d_bounce, cam=((780, 900, 1.9), (660, 920, 1.55)), rot=(5, 0)),
    # second chance
    dict(at=(2, 0, 0), bg='tissue', draw=d_retina, cam=((540, 1000, 0.95), (540, 1050, 1.1))),
    dict(at=(2, 0, 0.55), bg='void', draw=d_sensors, cam=((510, 880, 1.2), (500, 880, 1.34)), rot=(-4, 2)),
    dict(at=(2, 1, 0), bg='night', draw=d_prowl, cam=((420, 1000, 1.1), (620, 1010, 1.2))),
    dict(at=(2, 1, 0.45), bg='room', draw=d_meter, cam=((540, 980, 0.98), (540, 990, 1.06))),
    # aha: your own light
    dict(at=(3, 0, 0), bg='night', draw=d_torch, cam=((540, 1050, 0.95), (600, 940, 1.12)), shake=0.45),
    dict(at=(3, 0, 0.36), bg='void', draw=d_flood, cam=((540, 920, 0.85), (540, 920, 1.3))),
    dict(at=(3, 0, 0.66), bg='dusk', draw=d_car, cam=((540, 1100, 1.05), (540, 1150, 1.15))),
    dict(at=(3, 1, 0), bg='night', draw=d_dark_none, cam=((540, 930, 1.2), (540, 930, 1.02))),
    dict(at=(3, 1, 0.55), bg='void', draw=d_switch, cam=((600, 980, 1.0), (640, 900, 1.14))),
    # humans
    dict(at=(4, 0, 0), bg='warm', draw=d_human, cam=((540, 940, 1.0), (540, 880, 1.15))),
    dict(at=(4, 0, 0.55), bg='room', draw=d_human_eye, cam=((560, 940, 1.0), (640, 930, 1.18))),
    dict(at=(4, 1, 0), bg='night', draw=d_photo, cam=((540, 930, 0.96), (540, 880, 1.14))),
    dict(at=(4, 1, 0.45), bg='tissue', draw=d_choroid, cam=((540, 940, 1.0), (660, 930, 1.22))),
    # trade-off
    dict(at=(5, 0, 0), bg='void', draw=d_scatter, cam=((540, 950, 1.15), (540, 880, 1.0))),
    dict(at=(5, 0, 0.5), bg='night', draw=d_blur, cam=((560, 970, 1.0), (560, 980, 1.08))),
    dict(at=(5, 1, 0), bg='night', draw=d_prowl, cam=((520, 960, 1.6), (640, 960, 1.35)), rot=(3, -2)),
    # road studs
    dict(at=(6, 0, 0), bg='night', draw=d_road, cam=((540, 1150, 1.0), (540, 1200, 1.14))),
    dict(at=(6, 0, 0.42), bg='dusk', draw=d_stud, cam=((540, 1000, 0.95), (540, 990, 1.08))),
    dict(at=(6, 0, 0.75), bg='void', draw=d_road, cam=((540, 1400, 1.5), (540, 1350, 1.8)), rot=(-4, 3)),
    dict(at=(6, 1, 0), bg='rust', draw=d_stud, cam=((540, 990, 1.7), (540, 980, 1.35)), rot=(5, 0)),
    # outro
    dict(at=(7, 0, 0), bg='warm', draw=d_lamp, cam=((540, 920, 1.0), (540, 920, 1.12))),
    dict(at=(7, 0, 0.6), bg='void', draw=d_end, cam=((540, 930, 1.0), (540, 930, 1.18))),
    dict(at=(7, 1, 0), bg='rust', draw=d_next, cam=((540, 960, 1.0), (540, 1000, 1.22)), rot=(-6, 2)),
    dict(at=(7, 2, 0), bg='night', draw=d_face_lit, cam=((540, 960, 1.05), (540, 930, 0.92))),
]

frame = make_frame(SHOTS, ['Why do cats’ eyes', 'GLOW?'], hook_fill='#3f7d1f')


def S(*items):
    def fn(D, cues):
        return [((0.05 if li is None else cues[li]['start'] + off), k) for li, off, k in items]
    return fn


def sc(name, lines, sfx, tail=0.45, **kw):
    return dict(name=name, draw=None, lines=lines, sfx_fn=sfx, tail=tail, **kw)


EPISODE = dict(
    title="Why do cats' eyes shine in the dark?",
    music=False, faces=False,
    scenes=[
        sc('hook', [("A cat's glowing eyes make no light at all.", 'Those glowing eyes|make NO light.'),
                    ('So why do they shine in the dark?', 'So why do they|SHINE?')],
           S((None, 0, 'whoosh'), (0, 1.4, 'sparkle'), (1, 0.0, 'whoosh')), lead=0.1),
        sc('mirror', [('Behind the retina, cats have a mirror-like layer, the tapetum.', 'Behind the RETINA|sits a MIRROR:|the TAPETUM.'),
                      ('Light that slips past the retina hits it and bounces back.', 'Light slips past,|hits it,|and BOUNCES back.')],
           S((None, 0, 'whoosh'), (0, 2.6, 'sparkle'), (1, 0.0, 'whoosh'), (1, 1.8, 'click'))),
        sc('chance', [('So the light sensors get a second chance to catch it.', 'Sensors get|a SECOND chance.'),
                      ('That helps cats see with about one sixth of the light we need.', 'Cats need about|one SIXTH|of our light.')],
           S((None, 0, 'whoosh'), (0, 1.5, 'sparkle'), (1, 0.0, 'whoosh'), (1, 2.0, 'pop')), ambience='space'),
        sc('aha', [("The glow you see is your flashlight, or a car's headlights, coming straight back.", 'The glow is|YOUR flashlight|or HEADLIGHTS|coming BACK.'),
                   ("In total darkness, their eyes don't shine at all.", 'Total darkness?|NO shine at all.')],
           S((None, 0, 'whoosh'), (0, 0.45, 'click'), (0, 1.4, 'ding'), (0, 3.2, 'whoosh'), (1, 0.4, 'click')), tail=0.6, signature=True),
        sc('us', [("We don't have this mirror.", 'WE have no|such MIRROR.'),
                  ('The red eyes in photos come from blood-rich tissue at the back of our eyes.', 'Red eyes in photos?|That is BLOOD-rich|tissue inside.')],
           S((None, 0, 'whoosh'), (1, 0.05, 'click'), (1, 2.0, 'whoosh'))),
        sc('tradeoff', [('The catch: that bounced light scatters, so their view is a bit blurrier.', 'The catch:|light SCATTERS,|a bit BLURRIER.'),
                        ('For a night hunter, that is a good deal.', 'For a night HUNTER,|a good DEAL.')],
           S((None, 0, 'whoosh'), (0, 1.9, 'whoosh'), (1, 0.0, 'whoosh'))),
        sc('wild', [("Here's the wild part: the road reflectors called cat's eyes use the same trick to send your headlights back.", "The wild part:|road studs called|CAT'S EYES|use the same TRICK."),
                    ('They were invented in the nineteen thirties.', 'Invented in|the nineteen|THIRTIES.')],
           S((None, 0, 'whoosh'), (0, 2.0, 'click'), (0, 2.6, 'sparkle'), (1, 0.0, 'whoosh'))),
        sc('outro', [("Those eyes aren't lamps. They're mirrors.", 'Not LAMPS.|MIRRORS.'),
                     ('Next: why metal turns rusty.', 'Next: why metal|turns RUSTY.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 0.4, 'click'), (1, 0.0, 'whoosh'), (2, 0.1, 'chime')), tail=1.2),
    ])
