"""Episode 76 (EN, general audience): How do mirrors work?
Facts checked (Britannica "How do mirrors work?"; HowStuffWorks "How Mirrors Work"; Explain That Stuff "Mirrors";
Wikipedia "Mirror" (silvering, aluminium coatings, protective paint); PBS / Physics Girl "What's on the other side
of a mirror"; Feynman Lectures / standard optics: law of reflection, ~4 % reflection from a glass surface):
- Household mirrors are glass with a very thin metal layer (silver or aluminium, a fraction of a micrometre – far
  thinner than a hair, ~70 µm) on the back, protected by paint.
- Most objects reflect light; white paper reflects most of the light that hits it, but its surface is rough, so the
  light is scattered in all directions (diffuse reflection) and no image forms.
- A mirror is very smooth: every ray obeys angle of incidence = angle of reflection (specular reflection), so the
  rays keep their arrangement and an image forms.
- Uncoated glass reflects only about 4 % of light at each surface; metals reflect strongly because their free
  electrons oscillate with the light wave and re-emit it.
- A mirror does not swap left and right; it reverses front and back (depth): the reflection of your right hand is on
  the same side of the picture as your right hand.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
RAY = '#ffd23f'

def bg(c):
    sky(c, '#eef5ff', '#ffffff')

def sky_refl(cc, x, y, t):
    cc.drawRect(skia.Rect(0, 0, W, H), lin(cc, (0, y - 300, 0, y + 300), [col('#8fd0ff'), col('#dff2ff')]))
    cloud(cc, x - 80 + 20 * math.sin(t * 0.4), y - 120, 0.7)
    cloud(cc, x + 120, y + 60, 0.5)

def angle_arc(c, x, y, a0, sweep, r=70, colr=GOLD, k=1.0):
    if k <= 0: return
    p = skia.Path(); p.addArc(skia.Rect(x - r, y - r, x + r, y + r), a0, sweep * k)
    c.drawPath(p, P(color=col(colr), stroke=8))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    sh = ease_in_out(prog(t, t1, 0.8))
    mx = lerp(540, 330, sh); mw = lerp(520, 400, sh)
    wall_mirror(c, mx, 1120, mw, lerp(760, 640, sh), t, glint=prog(t, 0.15, 1.4), inner=lambda cc: sky_refl(cc, mx, 1120, t))
    if sh > 0:
        a = int(255 * sh)
        mirror_section(c, 760, 820, 1430, glass=70, alpha=a)
        for i in range(3):
            y = 900 + i * 220
            k = prog(t, t1 + 0.6 + i * 0.2, 0.5)
            light_ray(c, 600, y - 100, 836, y, RAY, k=k, w=10, alpha=a)
            if k >= 1:
                light_ray(c, 836, y, 600, y + 100, RAY, k=prog(t, t1 + 1.1 + i * 0.2, 0.5), w=10, alpha=a)
        label_pill(c, 'GLASS', 795, 760, size=36, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'METAL', 840, 1500, size=36, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.15, 'sparkle'), (t1, 'whoosh'), (t1 + 0.5, 'pop'), (t1 + 0.9, 'pop')]

# ---------- 2: Paper reflects light too ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    on = prog(t, t0 + 0.6, 0.3)
    # sheet of paper
    pr = skia.Rect(520, 820, 900, 1360)
    c.drawRect(pr.makeOffset(10, 14), P(color=col('#0b1a3a', 40), blur=12))
    c.drawRect(pr, lin(c, (0, 820, 0, 1360), [col('#ffffff'), col('#f1f4f8')]))
    c.drawRect(pr, P(color=col('#c9d3e2'), stroke=3))
    if on > 0:
        c.drawOval(skia.Rect(560, 900, 860, 1280), rad(710, 1090, 200, [col('#fff3b0', int(230 * on)), col('#fff3b0', 0)]))
        # light bouncing back off the paper in all directions
        for i in range(7):
            ang = math.radians(150 + i * 10)
            u = (t * 0.8 + i / 7) % 1
            x0, y0 = 700, 1090
            light_ray(c, x0, y0, x0 + math.cos(ang) * 420, y0 + math.sin(ang) * 420 - 200 + i * 60, RAY, k=u, w=6, alpha=int(150 * on * (1 - u)))
    flashlight(c, 200, 1500, -40, 1.0, on=on)
    if t > t1:
        text_block(c, '?', 710, 1090, size=200 * ease_back(prog(t, t1 + 0.3, 0.4)), fill='#ffffff', hi='#ffffff', stroke=NAVY)
        label_pill(c, 'no FACE in it?', 540, 1660, size=44, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'paper REFLECTS too', 540, 700, size=44, k=ease_back(prog(t, t0 + 1.5, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'click'), (t0 + 1.5, 'pop'), (t1 + 0.3, 'boing'), (t1 + 0.6, 'pop')]

# ---------- 3: Rough surface scatters ----------
def s3(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    pts = rough_surface(c, 60, 1020, 1300, seed=5, amp=42, depth=320)
    label_pill(c, 'PAPER, zoomed in', 540, 1660, size=40, k=ease_back(prog(t, 0.3, 0.4)), fill=NAVY, hi=SKYB)
    rnd = random.Random(3)
    hits = pts[2:-2:3]
    for i, (hx, hy) in enumerate(hits):
        st = t0 + 0.4 + i * 0.18
        k1 = ease_out(prog(t, st, 0.5))
        light_ray(c, hx - 260, hy - 520, hx, hy, RAY, k=k1, w=9)
        if k1 >= 1:
            ang = math.radians(rnd.uniform(-170, -10))
            k2 = ease_out(prog(t, st + 0.5, 0.6))
            light_ray(c, hx, hy, hx + math.cos(ang) * 380, hy + math.sin(ang) * 380, RAY, k=k2, w=9, fade=0.7)
        else:
            rnd.uniform(-170, -10)
    label_pill(c, 'light SCATTERS', 540, 700, size=46, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.3, 'pop'), (t0 + 0.4, 'whoosh'), (t0 + 2.2, 'pop')]

# ---------- 4: AHA – smooth surface, same angle ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    my = 1360
    c.drawRect(skia.Rect(80, my, 1000, my + 40), lin(c, (0, my, 0, my + 40), [col('#e6f6ff'), col('#c3e6fb')]))
    c.drawRect(skia.Rect(80, my + 40, 1000, my + 54), lin(c, (80, 0, 1000, 0), [col('#f4f6fa'), col('#aab4c3'), col('#eef1f6'), col('#9aa5b6')], vertical=False, pos=[0, 0.35, 0.6, 1]))
    c.drawLine(80, my, 1000, my, P(color=col('#9fd3ff'), stroke=4))
    label_pill(c, 'MIRROR, zoomed in', 540, 1660, size=40, k=ease_back(prog(t, 0.3, 0.4)), fill=NAVY, hi=SKYB)
    cols_ = [RAY] * 3 if t < t1 else ['#ff3b3b', '#ffd23f', '#2f7bff']
    for i, x0 in enumerate((420, 540, 660)):
        st = t0 + 0.6 + i * 0.12
        k1 = ease_out(prog(t, st, 0.6))
        light_ray(c, x0 - 330, my - 560, x0, my, cols_[i], k=k1, w=12)
        if k1 >= 1:
            light_ray(c, x0, my, x0 + 330, my - 560, cols_[i], k=ease_out(prog(t, st + 0.6, 0.6)), w=12)
    if t > t0 + 1.9:
        c.drawLine(540, my, 540, my - 300, P(color=col(NAVY, 160), stroke=4))
        kk = ease_out(prog(t, t0 + 1.9, 0.5))
        angle_arc(c, 540, my, -90, -30 * kk, r=110, colr=HOT)
        angle_arc(c, 540, my, -90, 30 * kk, r=110, colr=HOT)
        label_pill(c, 'same ANGLE', 540, 700, size=46, k=ease_back(prog(t, t0 + 2.1, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'the PICTURE survives', 540, 700, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 2.1, 'ding'), (t1, 'sparkle'), (t1 + 0.4, 'pop')]

# ---------- 5: The metal coat does the work ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    gx = 520; gw = 120
    coat = ease_out(prog(t, t0 + 2.4, 0.6))
    mirror_section(c, gx, 760, 1560, glass=gw, coat=coat)
    for i, y in enumerate((980, 1300)):
        k1 = ease_out(prog(t, t0 + 0.4 + i * 0.2, 0.5))
        light_ray(c, 120, y - 180, gx, y, RAY, k=k1, w=14)
        # weak 4 % reflection at the glass front
        light_ray(c, gx, y, 120, y + 180, RAY, k=ease_out(prog(t, t0 + 0.9 + i * 0.2, 0.5)), w=3, alpha=170)
        if coat > 0:
            light_ray(c, gx + gw + 2, y + 10, 120, y + 10 + 200, RAY, k=ease_out(prog(t, t0 + 2.8 + i * 0.2, 0.6)), w=14)
    label_pill(c, 'glass alone: ~4%', 540, 700, size=40, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - prog(t, t1 - 0.2, 0.3)), fill=NAVY, hi=SKYB)
    if coat > 0:
        label_pill(c, 'METAL coat', 860, 1660 - 40, size=40, k=ease_back(prog(t, t0 + 2.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        ex = gx + gw + 6
        for i in range(9):
            yy = 800 + i * 90
            jig = 10 * math.sin(t * 14 + i * 0.9) * prog(t, t1 + 0.3, 0.4)
            electron_dot(c, ex + jig, yy, r=14, glow=0.5)
        label_pill(c, 'ELECTRONS shake', 540, 700, size=44, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 1.0, 'pop'), (t0 + 2.4, 'sparkle'), (t0 + 2.6, 'pop'), (t1 + 0.5, 'pop')]

# ---------- 6: Wild part – front/back, not left/right ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    up = ease_in_out(prog(t, t1 + 0.4, 0.7))
    mx, my = 730, 1060
    wall_mirror(c, mx, my, 440, 660, t,
                inner=lambda cc: (sky_refl(cc, mx, my, t), plain_figure(cc, mx, my + 420, 0.62, t, raise_r=up)))
    plain_figure(c, 250, 1660, 0.85, t, back=True, raise_r=up)
    label_pill(c, 'no LEFT-RIGHT swap', 540, 700, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if up > 0.6:
        k = ease_back(prog(t, t1 + 1.1, 0.4))
        for (hx, hy) in ((250 + 216 * 0.85, 1660 - 593 * 0.85), (mx + 216 * 0.62, my + 420 - 593 * 0.62)):
            rr = 70 + 8 * math.sin(t * 5)
            c.drawCircle(hx, hy, rr * k, P(color=col(GOLD, 230), stroke=10))
        label_pill(c, 'SAME side', 540, 700, size=44, k=k * (1 - prog(t, t1 + 2.6, 0.3)), fill=NAVY, hi=GOLD)
        label_pill(c, 'FRONT and BACK flip', 540, 700, size=44, k=ease_back(prog(t, t1 + 2.9, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.4, 'whoosh'), (t1 + 1.1, 'pop'), (t1 + 2.9, 'pop')]

# ---------- 7: Outro ----------
def s7(c, t, D, cues):
    bg(c)
    wall_mirror(c, 540, 1120, 460, 640, t, glint=prog(t, 0.4, 1.6), inner=lambda cc: sky_refl(cc, 540, 1120, t))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'SMOOTH metal', 540, 690, size=46, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why we YAWN', 540, 1580 - 20, size=42, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1620)

def s7_sfx(D, cues): return [(0.4, 'sparkle'), (cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do mirrors work?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a mirror work?', 'How do MIRRORS work?'),
            ("It's plain glass, with a coat of metal much thinner than a hair.", 'Glass plus METAL')], tail=0.6),
        dict(name='paper', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Almost everything bounces light. White paper reflects most of the light that hits it.', 'Paper REFLECTS too'),
            ("So why can't you see your face in it?", 'So why no FACE?')], tail=0.6),
        dict(name='rough', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Up close, paper is rough. Light scatters in every direction, like a ball thrown onto gravel.', 'Light SCATTERS')], tail=0.8),
        dict(name='smooth', draw=s4, sfx_fn=s4_sfx, lines=[
            ('A mirror is perfectly smooth. Every ray leaves at the same angle it came in.', 'Same ANGLE'),
            ('So the light keeps its order, and the picture survives.', 'The PICTURE survives')], tail=0.8),
        dict(name='metal', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Glass alone reflects only about four percent. The metal coat does the real work.', 'The METAL does it'),
            ('Its loose electrons shake with the light, and send it right back.', 'ELECTRONS send it back')], tail=0.6),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: a mirror doesn't actually swap left and right.", 'No LEFT-RIGHT swap'),
            ('Raise your right hand, and the hand on that same side goes up. A mirror flips front and back.', 'It flips FRONT and BACK')], tail=1.0),
        dict(name='outro', draw=s7, sfx_fn=s7_sfx, lines=[
            ('So a mirror is smooth metal, that keeps light in order.', 'SMOOTH metal'),
            ('Next: why we yawn.', 'Next: why we YAWN'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
