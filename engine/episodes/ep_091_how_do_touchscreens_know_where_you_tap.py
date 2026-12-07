"""Episode 91 (EN, general audience): How do touchscreens know where you tap?
Facts checked (MIT School of Engineering "Ask an Engineer: How do touch-sensitive screens work?"; Wikipedia
"Capacitive sensing"; Mouser "Resistive and Capacitive Touch Technology"; TechTarget "capacitive touch screen"):
- Phones use projected-capacitive touchscreens: under the cover glass is a grid of transparent conductive electrodes
  (usually indium tin oxide) in rows and columns.
- The controller keeps a small electric field / charge on the grid and measures the capacitance at each crossing.
- A finger is conductive (salty water in the body); near the glass it couples with the field and draws some of the
  charge away, changing the capacitance at the nearby crossings. No pressure is needed.
- A controller chip scans the rows and columns many times per second and calculates the touch position from where
  the change is biggest.
- Ordinary gloves are insulators, so nothing changes; touchscreen gloves have conductive thread in the fingertips.
- Other conductive, water-rich objects such as a banana can also register a touch.

Treatment:
1. Candidates: (a) myth -> truth: "it feels the push" flipped to "it feels a stolen bit of charge"; (b) a zoom
   through the layers of the phone, glass -> grid -> chip; (c) a game of battleship (row + column = a hit). Chosen:
   (a) as the hook, (b) as the travel through scenes 2-4, and (c) as the aha - the scan that "calls out" a row and
   a column is the most visual way to show the position being found.
2. Arc: finger taps a phone (setup) -> hidden grid -> calm charge -> finger steals charge -> chip scans, crosshair
   lands (turn / aha) -> glove fails -> banana works -> outro: same phone, a calm tap (bookend).
3. Benchmark: "How it's made"-style exploded views and Apple/Android developer diagrams of touch layers - learn the
   clean layer peel and one highlighted signal; don't take any brand UI or device design.
4. Signature shot: a white scan line sweeps the rows, then the columns, and a red crosshair snaps onto the one
   crossing where the glow went dark (scene 5, signature=True).
5. Camera plan: s1 pull (reveal the whole phone), s2 push (into the screen), s3 pan (travel across the grid),
   s4 tilt (finger comes down), s5 punch on the hit, s6 still (glove - breath), s7 pull (banana reveal), s8 push.
6. Not yesterday's film: ep_090 opened on a face profile; this opens on a hand and a device.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
CY = '#8fe3ff'

PX, PY, PS = 520, 1190, 1.0          # phone centre / scale
SX0, SY0, SX1, SY1 = PX - 178 * PS, PY - 378 * PS, PX + 178 * PS, PY + 378 * PS
TAP = (PX + 70, PY + 150)

def bg(c):
    sky(c, '#e4f2ff', '#ffffff')

def app_screen(c, alpha=255):
    a = int(alpha)
    c.save(); c.clipRect(skia.Rect(SX0, SY0, SX1, SY1), doAntiAlias=True)
    c.drawRect(skia.Rect(SX0, SY0, SX1, SY1), lin(c, (0, SY0, 0, SY1), [col('#6cc4ff', a), col('#2f7bd0', a)]))
    cols_ = ['#ffd23f', '#ff5c85', '#7ed957', '#ffffff', '#ff9f43', '#b48cff', '#5ff0ff', '#ffd23f', '#ff5c85', '#7ed957', '#ffffff', '#ff9f43']
    for i in range(12):
        r_, c_ = divmod(i, 3)
        x = SX0 + 70 + c_ * 108; y = SY0 + 120 + r_ * 130
        c.drawRoundRect(skia.Rect(x - 38, y - 38, x + 38, y + 38), 20, 20, P(color=col(cols_[i], a)))
        c.drawRoundRect(skia.Rect(x - 38, y - 38, x + 38, y + 38), 20, 20, P(color=col('#1b2a4a', int(a * 0.25)), stroke=3))
    c.restore()

def phone_body(c, screen_a=255, grid=0.0, t=0.0, **kw):
    phone_plain(c, PX, PY, PS, screen='#2f9bff')
    app_screen(c, screen_a)
    if grid > 0:
        c.save(); c.clipRect(skia.Rect(SX0, SY0, SX1, SY1), doAntiAlias=True)
        c.drawRect(skia.Rect(SX0, SY0, SX1, SY1), P(color=col('#14203f', int(235 * grid))))
        touch_grid(c, SX0, SY0, SX1, SY1, t, rows=9, cols=5, alpha=255 * grid, **kw)
        c.restore()

def ripple(c, x, y, t, t0, colr='#ffffff'):
    if t < t0: return
    for i in range(3):
        u = (t - t0 - i * 0.18)
        if 0 < u < 0.9:
            c.drawCircle(x, y, 20 + 160 * u, P(color=col(colr, int(255 * (1 - u / 0.9))), stroke=8))

def finger_at(c, x, y, t, t_in, dist=0.0, **kw):
    """Finger coming down to (x, y); dist = remaining gap in px when parked."""
    k = ease_in_out(prog(t, t_in, 0.6))
    fingertip(c, x, lerp(y - 420, y - dist, k), 1.15, fade_top=620, **kw)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    phone_body(c)
    press = ease_in_out(prog(t, 0.2, 0.35)) * (1 - ease_in_out(prog(t, 0.75, 0.35)))
    fingertip(c, TAP[0], TAP[1] - 160 * (1 - press), 1.15, fade_top=780)
    ripple(c, TAP[0], TAP[1], t, 0.55)
    if t > t1:
        label_pill(c, 'it does NOT feel the push', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.5, 'click'), (0.6, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 2: Hidden grid ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    g = ease_in_out(prog(t, t0 + 0.5, 0.9))
    phone_body(c, screen_a=255, grid=g, t=t)
    # glass sliding away
    gk = ease_in_out(prog(t, t0 + 0.3, 1.0))
    if 0 < gk < 1:
        dx = 460 * gk
        c.save(); c.translate(dx, -60 * gk)
        c.drawRoundRect(skia.Rect(SX0, SY0, SX1, SY1), 30, 30, P(color=col('#dff4ff', int(150 * (1 - gk)))))
        c.drawRoundRect(skia.Rect(SX0, SY0, SX1, SY1), 30, 30, P(color=col('#ffffff', int(230 * (1 - gk))), stroke=6))
        c.restore()
    label_pill(c, 'see-through GRID', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.9, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'ROWS + COLUMNS', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t0 + 0.9, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 3: Calm charge ----------
GX0, GY0, GX1, GY1 = 90, 820, 990, 1560

def big_grid_bg(c):
    c.drawRoundRect(skia.Rect(GX0 - 30, GY0 - 30, GX1 + 30, GY1 + 30), 40, 40, lin(c, (0, GY0, 0, GY1), [col('#1d2c54'), col('#14203f')]))

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0f1a36', '#22315e')
    big_grid_bg(c)
    f = ease_in_out(prog(t, t0 + 0.4, 0.9))
    touch_grid(c, GX0, GY0, GX1, GY1, t, rows=7, cols=6, field=f)
    # pond ripples (calm)
    if t > t1:
        for i in range(3):
            u = ((t - t1) * 0.35 + i / 3) % 1
            c.drawOval(skia.Rect(540 - 380 * u, 1190 - 120 * u, 540 + 380 * u, 1190 + 120 * u), P(color=col(CY, int(160 * (1 - u))), stroke=5))
    label_pill(c, 'a tiny CHARGE', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'calm, like a POND', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'sparkle'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 4: Finger steals charge ----------
FT = (690, 1250)

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0f1a36', '#22315e')
    big_grid_bg(c)
    dr = ease_in_out(prog(t, t1 + 0.2, 1.0))
    touch_grid(c, GX0, GY0, GX1, GY1, t, rows=7, cols=6, touch=FT, drain=dr)
    # conduction sparkle inside the finger
    finger_at(c, FT[0], FT[1], t, t0 + 0.2, dist=30)
    if t > t0 + 1.0:
        k = ease_out(prog(t, t0 + 1.0, 0.5))
        for i in range(7):
            yy = FT[1] - 120 - ((t * 160 + i * 70) % 420)
            c.drawCircle(FT[0] + 18 * math.sin(i * 1.7 + t * 2), yy, 9, P(color=col('#ffffff', int(150 * k))))
    if t > t1 + 0.2:
        for i in range(6):
            u = ((t - t1 - 0.2) * 0.9 + i / 6) % 1
            ang = i * 1.05
            sx, sy = FT[0] + math.cos(ang) * 210, FT[1] + 40 + math.sin(ang) * 110
            charge_dot(c, lerp(sx, FT[0], ease_in_out(u)), lerp(sy, FT[1] - 20, ease_in_out(u)), alpha=255 * (1 - u * 0.6))
    label_pill(c, 'it CONDUCTS', 540, 690, size=52, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'it STEALS a little charge', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'sparkle')]

# ---------- 5: AHA - the scan finds the dip (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0f1a36', '#22315e')
    big_grid_bg(c)
    sc = prog(t, t0 + 0.4, max(1.0, t1 + 0.4 - t0 - 0.4))
    hit = prog(t, t1 + 0.5, 0.35)
    touch_grid(c, GX0, GY0, GX1, GY1, t, rows=7, cols=6, touch=FT, drain=1.0, scan=sc if sc < 1 else None, hit=hit)
    fingertip(c, FT[0], FT[1] - 30, 1.15, fade_top=620, alpha=255 * (1 - 0.65 * ease_in_out(prog(t, t1 + 0.2, 0.4))))
    # chip
    ck = ease_back(prog(t, t0 + 0.2, 0.4))
    if ck > 0:
        c.save(); c.translate(250, 1680); c.scale(ck, ck)
        c.drawRoundRect(skia.Rect(-80, -50, 80, 50), 12, 12, P(color=col('#2b3a5c')))
        for i in range(6):
            c.drawLine(-60 + i * 24, -50, -60 + i * 24, -66, P(color=col('#c3ccd9'), stroke=6))
            c.drawLine(-60 + i * 24, 50, -60 + i * 24, 66, P(color=col('#c3ccd9'), stroke=6))
        c.drawRoundRect(skia.Rect(-80, -50, 80, 50), 12, 12, P(color=col(GOLD), stroke=4))
        c.restore()
    label_pill(c, 'SCANNING', 540, 690, size=52, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'the DIP = your tap', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'pop'), (t0 + 0.4, 'whoosh'), (t1 + 0.5, 'ding')]

# ---------- 6: Gloves ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    phone_body(c, grid=1.0, t=t)
    k = ease_in_out(prog(t, t0 + 0.2, 0.6))
    gy = lerp(TAP[1] - 420, TAP[1] - 10, k)
    special = ease_in_out(prog(t, t1 + 0.2, 0.5))
    fingertip(c, TAP[0], gy, 1.15, fade_top=780, skin=mix_hx('#5b6fd6', '#5b6fd6', 0))
    # knit rows
    c.save(); c.translate(TAP[0], gy); c.scale(1.15, 1.15)
    for yy in range(-300, -20, 34):
        c.drawArc(skia.Rect(-58, yy - 10, 58, yy + 10), 20, 140, False, P(color=col('#3a4aa8', 200), stroke=5))
    if special > 0:
        tipp = skia.Path(); tipp.moveTo(-62, -120); tipp.lineTo(-62, -70); tipp.cubicTo(-62, -10, -30, 8, 0, 8); tipp.cubicTo(30, 8, 62, -10, 62, -70); tipp.lineTo(62, -120); tipp.close()
        c.drawPath(tipp, P(color=col('#c3ccd9', int(255 * special))))
        for i in range(5):
            c.drawLine(-50 + i * 25, -118, -50 + i * 25, -10, P(color=col('#8a96aa', int(255 * special)), stroke=4))
    c.restore()
    if k >= 1 and special < 0.5:
        xk = ease_back(prog(t, t0 + 1.2, 0.3))
        c.save(); c.translate(800, 960); c.scale(xk, xk)
        c.drawCircle(0, 0, 62, P(color=col('#ffffff', 235)))
        c.drawLine(-30, -30, 30, 30, P(color=col(HOT), stroke=14)); c.drawLine(30, -30, -30, 30, P(color=col(HOT), stroke=14))
        c.restore()
    if special >= 0.5:
        ripple(c, TAP[0], TAP[1], t, t1 + 0.8, colr=CY)
    label_pill(c, 'wool does NOT conduct', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'METAL thread works', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.2, 'click'), (t1 + 0.2, 'pop'), (t1 + 0.8, 'sparkle')]

# ---------- 7: Wild part - banana ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    phone_body(c)
    k = ease_in_out(prog(t, t0 + 0.6, 0.5)) * (1 - ease_in_out(prog(t, t0 + 1.3, 0.4)))
    bx, by = TAP[0] + 100, TAP[1] - 120 - 140 * (1 - k)
    banana(c, bx, by, 0.85, rot=-40)
    ripple(c, TAP[0], TAP[1], t, t0 + 1.1)
    if t > t0 + 1.1:
        # the app opens
        ok = ease_back(prog(t, t0 + 1.1, 0.4))
        c.save(); c.translate(TAP[0], TAP[1]); c.scale(ok, ok)
        c.drawRoundRect(skia.Rect(-120, -80, 120, 80), 26, 26, P(color=col('#ffffff', 235)))
        c.drawRoundRect(skia.Rect(-120, -80, 120, 80), 26, 26, P(color=col(NAVY), stroke=5))
        text_block(c, 'TAP!', 0, 0, size=56, fill=NAVY, hi=HOT, stroke='#ffffff')
        c.restore()
    label_pill(c, 'a BANANA works', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'water + MINERALS', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 1.1, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c)
    phone_body(c)
    press = ease_in_out(prog(t, 0.6, 0.3)) * (1 - ease_in_out(prog(t, 1.1, 0.3)))
    fingertip(c, TAP[0], TAP[1] - 160 * (1 - press), 1.15, fade_top=780)
    ripple(c, TAP[0], TAP[1], t, 0.9)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'GRID, CHARGE, DIP', 540, 690, size=44, k=k0, fill=NAVY, hi=SKYB)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: HOT air', 540, 810, size=40, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(0.85, 'click'), (cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do touchscreens know where you tap?',
    music=False, faces=False, ambience=None,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.16, focus=(600, 700)), lines=[
            ('How does your phone know exactly where you tap?', 'How does it know WHERE you tap?'),
            ("It doesn't feel your push at all.", "It doesn't feel the PUSH")], tail=0.8),
        dict(name='grid', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.06, focus=(540, 700)), lines=[
            ('Under the glass sits a grid of see-through wires.', 'A GRID of see-through wires'),
            ('Rows one way, columns the other.', 'ROWS and COLUMNS')], tail=0.8),
        dict(name='charge', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='pan', amount=0.08), lines=[
            ('The phone keeps a tiny electric charge on that grid, all the time.', 'A tiny electric CHARGE'),
            ('Steady and calm, like the surface of a pond.', 'Calm, like a POND')], tail=0.7),
        dict(name='finger', draw=s4, sfx_fn=s4_sfx, cam=dict(kind='tilt', amount=0.07), lines=[
            ('Your finger is full of salty water, so it conducts electricity.', 'Your finger CONDUCTS'),
            ('Bring it close, and it pulls away a little of that charge.', 'It STEALS a little charge')], tail=0.8),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='punch', amount=0.1, start=4.2, dur=0.5, focus=(690, 700)), lines=[
            ('A chip scans every row and every column, many times a second.', 'A chip SCANS every line'),
            ("Where the charge dipped, that's your tap.", 'The DIP is your tap')], tail=1.2),
        dict(name='gloves', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='still'), lines=[
            ("That's why normal gloves fail: wool doesn't conduct, so nothing changes.", "GLOVES don't conduct"),
            ('Touchscreen gloves hide metal thread in the fingertips.', 'Special gloves use METAL thread')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='pull', amount=0.14, focus=(600, 700)), lines=[
            ("Here's the wild part: a banana can tap your phone too.", 'A BANANA can tap your phone'),
            ("It's full of water and minerals, just like your finger.", 'Water and MINERALS, like you')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='push', amount=0.04), lines=[
            ('A hidden grid, a tiny charge, and a finger that steals a bit of it.', 'GRID, CHARGE, and a DIP'),
            ('Next: why hot air rises.', 'Next: why HOT AIR rises'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
