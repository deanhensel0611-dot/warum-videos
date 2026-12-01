"""Episode 67 (EN, general audience): How do cats land on their feet?
Facts checked (Wikipedia "Cat righting reflex"; Scientific American "Why do cats land on their feet? Physics
explains"; Live Science "How do cats land on their feet?"; PBS "Cats accidentally solved a physics mystery"):
- A falling cat starts with zero angular momentum and can't create net spin; it bends at the waist so front and rear
  halves rotate about different axes, tucking the front legs (low moment of inertia, rotates a lot) while the
  outstretched hind legs counter-rotate only a little; then it reverses: hind legs tucked, front legs out.
- The skater analogy (pulling arms in spins faster) is the standard illustration of moment of inertia.
- Étienne-Jules Marey photographed a falling cat in 1894 (chronophotography) to study it (no name shown in video).
- The vestibular apparatus in the inner ear (and vision) tells the cat which way is up.
- The reflex appears at about 3-4 weeks and is perfected at 6-7 weeks (Wikipedia).
- Minimum height to complete it is around 30 cm (Wikipedia); free fall of 0.3 m takes ~0.25 s.
- Safety: falls still injure cats -> "never test it".
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def room_bg(c, floor=1480):
    sky(c, '#dff1ff', '#ffffff', mid='#eef8ff')
    c.drawRect(skia.Rect(0, floor, W, H), lin(c, (0, floor, 0, H), [col('#c9a77c'), col('#a8845a')]))
    for i in range(9):
        c.drawLine(i * 140 - 40, floor, i * 140 - 120, H, P(color=col('#8e6c45', 90), stroke=4))

def cushion(c, x, y, w_=260, squash=0.0):
    h = 70 * (1 - 0.35 * squash)
    r = skia.Rect(x - w_, y - h, x + w_, y + 20)
    c.drawRoundRect(r.makeOffset(0, 10), 50, 50, P(color=col('#0b1a3a', 60), blur=12))
    c.drawRoundRect(r, 50, 50, lin(c, (0, y - h, 0, y + 20), [col('#7fc3ff'), col('#2f7fd6')]))
    c.drawRoundRect(r, 50, 50, P(color=col('#1b5fae'), stroke=4))

def pose(u):
    """Righting sequence, u 0..1 -> falling_cat params."""
    bend = prog(u, 0.0, 0.15) * (1 - prog(u, 0.82, 0.15))
    a = ease_in_out(prog(u, 0.15, 0.35)); b = ease_in_out(prog(u, 0.5, 0.33))
    rf = lerp(180, 0, a)
    rb = lerp(180, 155, a) if u < 0.5 else lerp(155, 0, b)
    tf = prog(u, 0.1, 0.1) * (1 - prog(u, 0.5, 0.15))
    tb = prog(u, 0.5, 0.1) * (1 - prog(u, 0.82, 0.12))
    return dict(roll_front=rf, roll_back=rb, tuck_front=tf, tuck_back=tb, bend=bend)

# ---------- 1: Hook (cold open: the cat is already falling) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    room_bg(c)
    fall = 2.4
    u = prog(t, 0.0, fall)
    y = lerp(800, 1225, u * u)
    sq = math.sin(prog(t, fall, 0.35) * math.pi) * (t > fall)
    cushion(c, 540, 1440, squash=sq)
    falling_cat(c, 520, y + 25 * sq, 1.2, **pose(u), t=t)
    if t < fall:
        for i in range(4):
            c.drawLine(380 + i * 90, max(640, y - 200 - i * 18), 380 + i * 90, max(660, y - 120 - i * 18), P(color=col('#8fb6d8', 150), stroke=6))
    label_pill(c, 'NOTHING to push on', 540, 700, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (2.4, 'boing'), (t1 + 0.3, 'pop')]

# ---------- 2: It looked impossible; filmed in 1894 ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    if t < t1 + 0.3:
        al = int(255 * (1 - prog(t, t1, 0.3)))
        falling_cat(c, 520, 1080 + 20 * math.sin(t * 2), 1.1, 180, 180, rot=6 * math.sin(t * 1.3), alpha=al, t=t)
        k = ease_back(prog(t, t0 + 0.6, 0.4))
        if k > 0: label_pill(c, 'needs a PUSH?', 540, 1440, size=48, k=k, fill=NAVY, hi=HOT, alpha=int(240 * al / 255))
        for i, (qx, qy) in enumerate(((250, 820), (820, 860), (760, 1300))):
            kq = ease_back(prog(t, t0 + 0.4 + i * 0.3, 0.4))
            if kq > 0: text_block(c, '?', qx, qy + 8 * math.sin(t * 2 + i), size=int(110 * kq) + 1, fill='#ffd23f', hi='#ffd23f', stroke='#0b1430', alpha=al)
    else:
        sx = lerp(1100, 0, ease_out(prog(t, t1, 0.8))) - (t - t1) * 25
        c.drawRect(skia.Rect(-20, 840, 3000, 1360), P(color=col('#111722')))
        for i in range(40):
            c.drawRoundRect(skia.Rect(sx + i * 70 - 20, 865, sx + i * 70 + 20, 895), 6, 6, P(color=col('#e8e2d0')))
            c.drawRoundRect(skia.Rect(sx + i * 70 - 20, 1305, sx + i * 70 + 20, 1335), 6, 6, P(color=col('#e8e2d0')))
        for k in range(6):
            fx = sx + 60 + k * 420
            c.drawRect(skia.Rect(fx, 920, fx + 390, 1280), P(color=col('#efe6cf')))
            c.save(); c.clipRect(skia.Rect(fx, 920, fx + 390, 1280))
            falling_cat(c, fx + 190, 1110, 0.62, **pose(k / 5), t=t)
            c.restore()
        label_pill(c, 'FILMED in 1894', 540, 1480, size=48, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.6, 'pop'), (t1, 'whoosh'), (t1 + 0.6, 'click')]

# ---------- 3: It bends in the middle ----------
def s3(c, t, D, cues):
    t0 = cues[0]['start']
    sky(c, '#e6f6ff', '#ffffff')
    b = ease_in_out(prog(t, t0 + 0.8, 1.0))
    sw = math.sin((t - t0) * 2.2) * prog(t, t0 + 2.0, 0.6)
    falling_cat(c, 540, 1100, 1.35, roll_front=180 - 60 * sw, roll_back=180 + 25 * sw, bend=b, t=t)
    if b > 0.5:
        al = int(255 * prog(t, t0 + 2.0, 0.4))
        curved_arrow(c, 760, 1080, 190, -150, -30, colr='#ff5c85', w=14, alpha=al)
        curved_arrow(c, 300, 1080, 170, -30, -150, colr='#2f9bff', w=14, alpha=al)
        label_pill(c, 'FRONT', 760, 1400, size=44, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=HOT)
        label_pill(c, 'BACK', 300, 1400, size=44, k=ease_back(prog(t, t0 + 2.4, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'BENDS at the waist', 540, 760, size=46, k=ease_back(prog(t, t0 + 0.9, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.8, 'whoosh'), (t0 + 0.9, 'pop'), (t0 + 2.2, 'pop'), (t0 + 2.4, 'pop')]

# ---------- 4: Skater analogy, then front half whips round ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    if t < t1 + 0.2:
        al = int(255 * (1 - prog(t, t1 - 0.1, 0.3)))
        pull = ease_in_out(prog(t, t0 + 1.4, 0.8))
        r = lerp(250, 90, pull)
        w = 1.6 * (250 / r) ** 2 * 0.35
        ang = getattr(s4, '_ang', 0.0)
        # integrate angle analytically: before pull slow, after fast
        tt = t - t0
        ang = 0.56 * min(tt, 1.4) + max(0.0, tt - 1.4) * w
        spinner(c, 540, 1100, r, ang, alpha=al)
        label_pill(c, 'arms OUT: slow' if pull < 0.5 else 'arms IN: FAST', 540, 1500, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB if pull < 0.5 else GOLD, alpha=int(240 * al / 255))
    else:
        u = ease_in_out(prog(t, t1 + 0.6, 1.6))
        falling_cat(c, 540, 1100, 1.3, roll_front=lerp(180, 0, u), roll_back=lerp(180, 155, u), tuck_front=prog(t, t1 + 0.2, 0.4), bend=1.0, t=t)
        label_pill(c, 'front legs TUCKED', 540, 760, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)
        if u > 0.2: curved_arrow(c, 760, 1080, 200, -150, lerp(-150, 0, u), colr='#ff5c85', w=14)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 1.4, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 0.6, 'whoosh')]

# ---------- 5: The swap (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    if t < t1:
        u = ease_in_out(prog(t, t0 + 0.3, 1.8))
        pr = dict(roll_front=0, roll_back=lerp(180, 155, u), tuck_front=1.0, tuck_back=0.0, bend=1.0)
        if u > 0.1: curved_arrow(c, 300, 1100, 180, -30, lerp(-30, -55, u), colr='#2f9bff', w=14)
        label_pill(c, 'back legs OUT', 300, 1420, size=42, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'barely TURNS', 300, 1530, size=40, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    else:
        u = ease_in_out(prog(t, t1 + 0.4, 1.6))
        pr = dict(roll_front=0, roll_back=lerp(155, 0, u), tuck_front=1 - prog(t, t1 + 0.2, 0.4), tuck_back=prog(t, t1 + 0.2, 0.4) * (1 - prog(t, t1 + 2.3, 0.4)),
                  bend=1 - prog(t, t1 + 2.1, 0.5))
        if 0.05 < u < 1: curved_arrow(c, 300, 1100, 180, -30, lerp(-30, -170, u), colr='#2f9bff', w=14)
        label_pill(c, 'SWAP!', 540, 760, size=54, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
        if u >= 1:
            label_pill(c, 'FEET DOWN', 540, 1500, size=50, k=ease_back(prog(t, t1 + 2.1, 0.4)), fill=NAVY, hi=GOLD)
    falling_cat(c, 540, 1100, 1.3, **pr, t=t)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 2.1, 'ding')]

# ---------- 6: Inner ear; kittens learn it early ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    room_bg(c)
    if t < t1:
        falling_cat(c, 470, 1270, 1.4, 0, 0, t=t)
        # inner-ear marker on the head
        hx, hy = 470 + 175 * 1.4, 1270 - 38 * 1.4
        pul = 0.5 + 0.5 * math.sin(t * 6)
        c.drawCircle(hx - 50, hy - 15, 30 + 10 * pul, P(color=col('#ffd23f', 120), blur=8))
        c.drawCircle(hx - 50, hy - 15, 16, P(color=col('#ffd23f')))
        c.drawCircle(hx - 50, hy - 15, 16, P(color=col('#1b2a4a'), stroke=4))
        # spirit level
        k = ease_back(prog(t, t0 + 0.6, 0.4))
        if k > 0:
            c.save(); c.translate(540, 800); c.scale(k, k)
            c.drawRoundRect(skia.Rect(-220, -45, 220, 45), 45, 45, P(color=col('#ffffff')))
            c.drawRoundRect(skia.Rect(-190, -25, 190, 25), 25, 25, P(color=col('#c6f07a')))
            bx = 40 * math.sin(t * 1.5)
            c.drawOval(skia.Rect(bx - 45, -18, bx + 45, 18), P(color=col('#f4ffe0')))
            c.drawLine(-55, -25, -55, 25, P(color=col('#1b2a4a'), stroke=4)); c.drawLine(55, -25, 55, 25, P(color=col('#1b2a4a'), stroke=4))
            c.restore()
        label_pill(c, 'INNER EAR', 800, 960, size=42, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=GOLD)
    else:
        cyc = 2.2; tt = (t - t1) % cyc
        u = prog(tt, 0.0, 1.5)
        y = lerp(820, 1277, u * u)
        sq = math.sin(prog(tt, 1.5, 0.3) * math.pi) * (tt > 1.5)
        cushion(c, 540, 1440, w_=200, squash=sq)
        falling_cat(c, 530, y + 12 * sq, 0.62, **pose(u), t=t)
        label_pill(c, '3-4 WEEKS old', 540, 720, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'pop'), (t0 + 0.6, 'click'), (t1, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 1.5, 'boing')]

# ---------- 7: Wild part: 30 cm, a quarter second ----------
def s7(c, t, D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    room_bg(c)
    # ruler
    c.drawRoundRect(skia.Rect(140, 780, 220, 1480), 12, 12, P(color=col('#ffd23f')))
    for i in range(31):
        yy = 1480 - i * (700 / 30)
        c.drawLine(140, yy, 140 + (40 if i % 10 == 0 else 22), yy, P(color=col('#1b2a4a'), stroke=3))
    text_block(c, '30 cm', 180, 740, size=38, fill='#1b2a4a', hi='#1b2a4a', stroke='#ffffff')
    cyc = 3.0; tt = max(0.0, t - (t0 + 0.4)) % cyc
    u = prog(tt, 0.0, 1.6)
    y = lerp(880, 1242, u * u)
    sq = math.sin(prog(tt, 1.6, 0.3) * math.pi) * (tt > 1.6)
    cushion(c, 600, 1440, w_=240, squash=sq)
    falling_cat(c, 590, y + 15 * sq, 0.85, **pose(u), t=t)
    if t > t1:
        stopwatch(c, 840, 760, 80, 0.25 * prog(t, t1 + 0.2, 0.8), label='0.25 s')
    if t > t2:
        label_pill(c, 'never TEST it', 600, 1560, size=44, k=ease_back(prog(t, t2 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    return [(t0 + 0.4, 'whoosh'), (t1 + 0.2, 'click'), (t2 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    room_bg(c)
    cushion(c, 540, 1440)
    falling_cat(c, 520, 1225, 1.0, 0, 0, t=t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'BEND, twist, SWAP', 540, 700, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: STICKY balloons', 540, 820, size=40, k=kk, fill=NAVY, hi=HOT)
    if kk > 0: balloon(c, 860, 1050 + 10 * math.sin(t * 2), 70, colr='#ff5c85', alpha=int(255 * min(1, kk)), t=t)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do cats land on their feet?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a falling cat land on its feet?', 'How do CATS land on their feet?'),
            ('It flips over in midair, with nothing to push against.', 'NOTHING to push against')], tail=0.7),
        dict(name='puzzle', draw=s2, sfx_fn=s2_sfx, lines=[
            ('For years, that looked impossible.', 'It looked IMPOSSIBLE'),
            ('So in 1894, a scientist filmed a falling cat to find out.', 'FILMED in 1894')], tail=0.8),
        dict(name='bend', draw=s3, sfx_fn=s3_sfx, lines=[
            ('The trick: the cat bends at the waist, so its front and back can turn separately.', 'It BENDS in the middle')], tail=1.2),
        dict(name='skater', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Pull weight in close and you spin faster, like a skater.', 'Arms IN = spin FASTER'),
            ('So the cat tucks its front legs, and its front half whips around.', 'Front legs TUCKED')], tail=0.8),
        dict(name='swap', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Its back legs stay out, so the rear barely turns.', 'The rear barely TURNS'),
            ('Then it swaps: back legs in, front legs out, and the rear catches up.', 'Then it SWAPS')], tail=1.2),
        dict(name='ear', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Its inner ear senses which way is down, and its eyes help too.', 'Inner EAR finds down'),
            ('Kittens can do it at three to four weeks old.', 'From 3 to 4 WEEKS old')], tail=0.8),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: it only needs about thirty centimeters.", 'Only about 30 CM'),
            ('About a quarter of a second.', 'A quarter of a SECOND'),
            ('Falls still hurt cats, so never test it.', 'Never TEST it')], tail=0.9),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So cats twist their two halves in turns.', 'Twist, SWAP, land'),
            ('Next: why a rubbed balloon sticks to the wall.', 'Next: STICKY balloons'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
