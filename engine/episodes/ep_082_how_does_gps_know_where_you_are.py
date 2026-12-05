"""Episode 82 (EN, general audience): How does GPS know where you are?
Facts checked (GPS.gov / U.S. Space Force fact sheets; HowStuffWorks "How GPS Receivers Work"; Santa Clara Univ.
"GPS: how does it know where I am?"; plus.maths.org "Recognising the place GPS has in our lives"; Britannica video
"GPS satellites and relativity"):
- About 31 operational GPS satellites orbit roughly 20,200 km up. Each continuously broadcasts its precise time
  (from onboard atomic clocks) and its position.
- A receiver (your phone) only listens - it does not transmit to the satellites. It measures how long each signal
  took to arrive (~0.07 s) and multiplies by the speed of light to get the distance.
- One distance puts you on a sphere around a satellite; three spheres intersect at one point. A fourth satellite is
  needed because the phone's own clock is not precise - the 4th measurement solves for the clock error.
  A timing error of one microsecond equals ~300 m.
- Relativity: the satellites' clocks run about 38 microseconds per day fast relative to ground clocks (+45 us from
  weaker gravity, -7 us from their speed). Uncorrected, positions would drift by roughly 10 km per day.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#ffd23f'

def lightbg(c):
    sky(c, '#eaf4ff', '#ffffff')

def panel(c, x0, y0, x1, y1, alpha=255):
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#0b1a3a', int(alpha * 0.18)), blur=10))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col('#ffffff', alpha)))
    c.drawRoundRect(skia.Rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), 36, 36, P(color=col(NAVY, alpha), stroke=6))

def orbit_sats(c, t, cx, cy, R, n=6, alpha=255, beam=0.0, s=0.16, speed=0.03):
    pos = []
    for i in range(n):
        ang = 2 * math.pi * (i / n + t * speed)
        x, y = cx + math.cos(ang) * R, cy + math.sin(ang) * R * 0.42
        pos.append((x, y, math.sin(ang)))
    return pos

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    lightbg(c)
    zoom = lerp(1.0, 0.9, ease_in_out(prog(t, t1, 1.0)))
    phone_map(c, 540, 1180, 0.95 * zoom, t=t, dot=ease_back(prog(t, 0.2, 0.5)))
    # 'sending?' arrow crossed out, then listening rings coming IN
    if t > t1:
        k = ease_back(prog(t, t1 + 0.2, 0.4))
        label_pill(c, 'it only LISTENS', 540, 690, size=46, k=k, fill=NAVY, hi=SKYB)
        for i in range(3):
            u = ((t - t1) * 0.9 + i / 3) % 1.0
            r = lerp(520, 120, u)
            pth = skia.Path(); pth.addArc(skia.Rect(610 - r, 1220 - r, 610 + r, 1220 + r), 230, 80)
            c.drawPath(pth, P(color=col(GOLD, int(220 * math.sin(u * math.pi) * prog(t, t1 + 0.3, 0.4))), stroke=12))
    else:
        label_pill(c, 'WHERE am I?', 540, 690, size=46, k=ease_back(prog(t, 0.4, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.2, 'pop'), (0.4, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 2: Satellites ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t)
    cx, cy = 540, 1150
    ek = ease_out(prog(t, 0.0, 0.8))
    pos = orbit_sats(c, t, cx, cy, 420)
    for (x, y, d) in pos:
        if d < 0: gps_satellite(c, x, y, 0.13 * ease_back(prog(t, t0 + 0.4, 0.5)), rot=10, alpha=200)
    c.drawOval(skia.Rect(cx - 420, cy - 176, cx + 420, cy + 176), P(color=col('#ffffff', 50), stroke=3))
    earth(c, cx, cy, 230 * (0.8 + 0.2 * ek), t, rot=t * 0.05, face_on=False)
    for i, (x, y, d) in enumerate(pos):
        if d >= 0:
            gps_satellite(c, x, y, 0.17 * ease_back(prog(t, t0 + 0.4 + i * 0.1, 0.5)), rot=-8, beam=prog(t, t1, 0.4))
            if t > t1: ping_rings(c, x, y + 20, t, t1 + i * 0.15, every=0.7, life=1.6, r1=260, w=6)
    label_pill(c, '~30 SATELLITES', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'TIME + position', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'click')]

# ---------- 3: Delay = distance ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t, seed=5)
    sx, sy = 300, 830
    gps_satellite(c, sx, sy, 0.3, rot=-20, beam=0.6 + 0.4 * math.sin(t * 6))
    phone_map(c, 790, 1380, 0.38, t=t, dot=1.0)
    # signal packet travelling
    period = 1.6; u = ((t - t0) % period) / period if t > t0 else 0
    if t > t0:
        px, py = lerp(sx + 40, 760, ease_in_out(u)), lerp(sy + 60, 1260, ease_in_out(u))
        c.drawLine(sx + 40, sy + 60, 760, 1260, P(color=col(GOLD, 70), stroke=6))
        c.drawCircle(px, py, 26, rad(px, py, 26, [col('#ffffff'), col(GOLD, 200), col(GOLD, 0)]))
    # stopwatch counting the delay
    sk = ease_back(prog(t, t0 + 0.8, 0.4))
    if sk > 0: stopwatch(c, 800, 910, 100 * sk, u, label='0.07 s')
    label_pill(c, 'like THUNDER', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.5, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'delay = DISTANCE', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)
        label_pill(c, '20,000 KM', 470, 1110, size=38, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t0 + 0.8, 'click'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'whoosh')]

# ---------- 4: Three circles cross (AHA) ----------
CIRC = [((300, 980), 430, SKYB), ((840, 1000), 440, HOT), ((540, 1440), 380, '#3fd07a')]
TARGET = (560, 1180)
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    # faint map grid
    for xx in range(0, 1081, 120): c.drawLine(xx, 600, xx, 1650, P(color=col('#cfe0f5', 160), stroke=3))
    for yy in range(600, 1651, 120): c.drawLine(0, yy, 1080, yy, P(color=col('#cfe0f5', 160), stroke=3))
    starts = [t0 + 0.3, t1 + 0.1, t1 + 1.2]
    for i, ((x, y), r, cc) in enumerate(CIRC):
        k = ease_out(prog(t, starts[i], 0.8))
        if k <= 0: continue
        # recompute radius so that every circle passes through TARGET
        r = math.hypot(TARGET[0] - x, TARGET[1] - y)
        pth = skia.Path(); pth.addArc(skia.Rect(x - r, y - r, x + r, y + r), -90, 360 * k)
        c.drawPath(pth, P(color=col(cc, 230), stroke=12))
        gps_satellite(c, x, y, 0.2, rot=0)
    if t > t1 + 2.0:
        k = ease_back(prog(t, t1 + 2.0, 0.5))
        c.drawCircle(TARGET[0], TARGET[1], 70 * k, rad(TARGET[0], TARGET[1], 70 * k, [col(SKYB, 120), col(SKYB, 0)]))
        c.drawCircle(TARGET[0], TARGET[1], 30 * k, P(color=col('#ffffff')))
        c.drawCircle(TARGET[0], TARGET[1], 21 * k, P(color=col(SKYB)))
        label_pill(c, 'YOU', TARGET[0] + 130, TARGET[1] - 10, size=40, k=k, fill=NAVY, hi=SKYB)
    label_pill(c, 'one RING', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'three CROSS', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t1 + 0.1, 'whoosh'), (t1 + 1.2, 'whoosh'), (t1 + 2.0, 'ding')]

# ---------- 5: Fourth satellite fixes the clock ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lightbg(c)
    wob = math.sin(t * 9) * 8 * (1 - prog(t, t1 + 0.6, 0.6))
    phone_map(c, 330, 1310, 0.6, t=t, dot=1.0)
    # wobbly phone clock
    c.save(); c.translate(330, 880); c.rotate(wob)
    stopwatch(c, 0, 0, 105, (t * 0.9) % 1.0, label='CLOCK', accent=HOT if t < t1 + 0.6 else '#3fd07a')
    c.restore()
    # fourth satellite slides in
    sk = ease_out(prog(t, t1, 0.8))
    if sk > 0:
        gps_satellite(c, lerp(1200, 800, sk), 1040, 0.26, rot=-15, beam=prog(t, t1 + 0.6, 0.3))
        label_pill(c, '#4', lerp(1200, 800, sk), 900, size=44, k=sk, fill=NAVY, hi=GOLD)
        if t > t1 + 0.6: ping_rings(c, 800, 1080, t, t1 + 0.6, every=0.6, life=1.4, r1=320, w=6)
    label_pill(c, 'phone CLOCKS drift', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'a FOURTH satellite', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)
    k3 = ease_back(prog(t, cues[2]['start'] + 0.2, 0.4)) if len(cues) > 2 else 0
    if k3 > 0: label_pill(c, '1 µs = 300 M', 760, 1600, size=40, k=k3, fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t1, 'whoosh'), (t1 + 0.6, 'click'), (t2 + 0.2, 'pop')]

# ---------- 6: Wild part – relativity ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    space(c, t, seed=9)
    earth(c, 540, 2150, 900, t, rot=t * 0.02, face_on=False)
    gps_satellite(c, 540, 930, 0.32, rot=-6 + 3 * math.sin(t))
    # two clocks: satellite (top) runs ahead of ground (bottom)
    fast = (t * 0.55) % 1.0; slow = (t * 0.5) % 1.0
    k1 = ease_back(prog(t, t0 + 1.4, 0.4)); k2 = ease_back(prog(t, t0 + 1.8, 0.4))
    if k1 > 0: stopwatch(c, 860, 1080, 95 * k1, fast, label='SPACE', accent=GOLD)
    if k2 > 0: stopwatch(c, 540, 1420, 95 * k2, slow, label='GROUND', accent=SKYB)
    label_pill(c, 'clocks run FAST', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, '+38 µs a DAY', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t0 + 1.8, 'pop'), (t1 + 0.2, 'boing')]

# ---------- 7: Drift 10 km a day ----------
def s7(c, t, D, cues):
    t0 = cues[0]['start']
    lightbg(c)
    panel(c, 120, 820, 960, 1500)
    c.save(); c.clipRect(skia.Rect(120, 820, 960, 1500), doAntiAlias=True)
    for xx in range(120, 961, 100): c.drawLine(xx, 820, xx, 1500, P(color=col('#cfe0f5'), stroke=3))
    for yy in range(820, 1501, 100): c.drawLine(120, yy, 960, yy, P(color=col('#cfe0f5'), stroke=3))
    c.restore()
    house(c, 300, 1250, 1.3)
    d = ease_in_out(prog(t, t0 + 0.8, 3.0))
    dx = lerp(300, 820, d); dy = lerp(1180, 980, d)
    if d > 0: c.drawLine(300, 1180, dx, dy, P(color=col(HOT, 160), stroke=8))
    c.drawCircle(dx, dy, 26, P(color=col('#ffffff'))); c.drawCircle(dx, dy, 18, P(color=col(HOT)))
    label_pill(c, '10 KM', lerp(300, 820, d), dy - 80, size=38, k=ease_back(prog(t, t0 + 2.5, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'uncorrected: DRIFT', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=HOT)
    if t > t0 + 3.4:
        label_pill(c, "so it's CORRECTED", 540, 1620, size=40, k=ease_back(prog(t, t0 + 3.4, 0.4)), fill=NAVY, hi='#3fd07a')

def s7_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.8, 'whoosh'), (t0 + 2.5, 'pop'), (t0 + 3.4, 'click')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    lightbg(c)
    phone_map(c, 540, 1180, 0.62, t=t, dot=1.0)
    for i, (x, y) in enumerate([(200, 900), (880, 880), (180, 1450), (900, 1440)]):
        gps_satellite(c, x, y, 0.1, rot=10 * math.sin(t + i))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'TIMING from space', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: LIGHTNING rods', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How does GPS know where you are?',
    music=False, faces=False, ambience='space',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, ambience=None, lines=[
            ('How does your phone know where you are?', 'How does GPS FIND you?'),
            ("Here's the twist: it never sends a thing. It only listens.", 'It only LISTENS')], tail=0.5),
        dict(name='satellites', draw=s2, sfx_fn=s2_sfx, lines=[
            ('About thirty GPS satellites circle high above Earth.', 'About 30 SATELLITES'),
            ('Each one keeps broadcasting the exact time, and where it is.', 'Broadcasting TIME and place')], tail=0.4),
        dict(name='delay', draw=s3, sfx_fn=s3_sfx, lines=[
            ("It's like counting the seconds between lightning and thunder.", 'Like lightning and THUNDER'),
            ('Your phone times how late each signal arrives, and turns that into distance.', 'Delay becomes DISTANCE')], tail=0.5),
        dict(name='circles', draw=s4, sfx_fn=s4_sfx, ambience=None, lines=[
            ('One distance only puts you somewhere on a giant circle.', 'One distance: a RING'),
            ('Add a second and a third, and they cross at exactly one point. You.', 'Three rings CROSS at you')], tail=0.8),
        dict(name='clock', draw=s5, sfx_fn=s5_sfx, ambience=None, lines=[
            ("The catch: your phone's clock isn't precise enough.", "Your phone's CLOCK drifts"),
            ('So a fourth satellite is used to correct it.', 'A FOURTH satellite fixes it'),
            ("Off by a millionth of a second? You're three hundred meters wrong.", '1 µs = 300 METERS')], tail=0.5),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: up there, time runs faster.", 'Up there, time runs FASTER'),
            ("It's relativity: their clocks gain thirty-eight millionths of a second a day.", '38 MILLIONTHS a day')], tail=0.5),
        dict(name='drift', draw=s7, sfx_fn=s7_sfx, ambience=None, lines=[
            ("Uncorrected, your dot would drift about ten kilometers a day.", 'Off by 10 KM a day')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, ambience=None, lines=[
            ('So GPS finds you by timing signals from space.', 'TIMING signals from space'),
            ('Next: how lightning rods work.', 'Next: LIGHTNING rods'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
