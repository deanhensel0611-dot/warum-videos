"""Episode 61 (EN, general audience): How do hummingbirds hover?
Facts checked (Warrick, Tobalske & Powers, Nature 2005 - reported by ScienceDaily "Ultra-fast camera captures how
hummingbirds hover", LiveScience "How hummingbirds hover", NBC News "Hummingbirds hover a bit like bugs"; Stanford Birds
essay "Hovering Flight"):
- Hovering hummingbirds hold the body nearly upright and sweep the wings forward and back in a roughly horizontal
  stroke; the wingtip traces a figure-eight-like path.
- On the backstroke (upstroke) the wing is inverted (flipped over), so it also produces lift.
- About 75 % of the weight support comes from the downstroke (the forward stroke while hovering) and about 25 % from
  the upstroke; hovering insects split it about evenly.
- Typical wingbeat rates are around 50 per second for mid-sized species (e.g. ruby-throated ~53/s), faster in tiny ones.
- Hovering is extremely energy-hungry; hummingbirds feed on nectar from hundreds of flowers a day.
- Heart rate can exceed 1,200 beats per minute in active hummingbirds (blue-throated hummingbird ~1,260/min).
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#2f9a5a'

def garden_bg(c, t):
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    hills(c, y=1620, t=t, trees=False, flowers=False)

def trumpet_flower(c, x, y, s=1.0, ang=200, colr='#ff5c3c', alpha=255):
    """Tubular flower on a stem; (x, y) = mouth of the flower, opening pointing at ang degrees."""
    a = int(alpha); c.save(); c.translate(x, y); c.rotate(ang - 180); c.scale(s, s)
    c.drawLine(150, 6, 300, 220, P(color=col('#3fae4a', a), stroke=12))
    tp = skia.Path(); tp.moveTo(0, -40); tp.cubicTo(40, -26, 80, -14, 160, -8); tp.lineTo(160, 10); tp.cubicTo(80, 14, 40, 26, 0, 40)
    tp.cubicTo(-14, 20, -14, -20, 0, -40); tp.close()
    c.drawPath(tp, lin(c, (0, -40, 0, 40), [col(mix_hx(colr, '#ffffff', 0.25), a), col(colr, a), col(mix_hx(colr, '#1b2a4a', 0.25), a)], pos=[0, 0.5, 1]))
    c.drawPath(tp, P(color=col(mix_hx(colr, '#1b2a4a', 0.4), a), stroke=3))
    c.drawOval(skia.Rect(-12, -38, 12, 38), P(color=col(mix_hx(colr, '#1b2a4a', 0.35), a)))
    c.restore()

def down_arrows(c, x, y, k, n=3, spread=90, colr='#ffffff'):
    if k <= 0: return
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * spread
        arrow(c, xx, y, xx, y + 140 * k, colr=colr, w=14, alpha=int(230 * min(1, k * 1.5)))

# ---------- 1: Hook (cold open: hovering at a flower) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    garden_bg(c, t)
    trumpet_flower(c, 800, 1060, 1.1, ang=170)
    hummingbird(c, 340 + 6 * math.sin(t * 2.3), 1150 + 10 * math.sin(t * 3.1), 1.5, t)
    label_pill(c, '~50 beats a SECOND', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.4, 'pop')]

# ---------- 2: Most birds: lift only on the downstroke ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    garden_bg(c, t)
    ph = (t * 0.9) % 1
    bird(c, 540, 1080 + 24 * math.cos(ph * 2 * math.pi), 2.0, t, flap=ph)
    down = ph < 0.5
    if down and t > t0 + 0.5:
        down_arrows(c, 540, 1240, 0.8)
    label_pill(c, 'DOWNSTROKE: lift', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'upstroke: just a RESET', 540, 1580, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 3: Slow motion: figure eight ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    sl = prog(t, t0 + 0.3, 0.8)
    beat = (t * lerp(3.0, 0.45, sl)) % 1
    pk = prog(t, t1, 1.5)
    hummingbird(c, 470, 1120, 1.45, t, beat=beat, path=pk)
    label_pill(c, 'SLOW MOTION', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'a figure EIGHT', 540, 1580, size=48, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t1 + 0.2, 'sparkle'), (t1 + 0.5, 'pop')]

# ---------- 4: The flip: lift both ways (AHA) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    beat = (t * 0.42) % 1
    hummingbird(c, 470, 1080, 1.45, t, beat=beat, flip_mark=True, path=1.0)
    back = 0.5 <= beat < 1.0
    sp = 1 - abs(math.cos(beat * 2 * math.pi))
    tip_x = 470 + 1.45 * 290 * math.cos(math.pi * (0.5 - 0.5 * math.cos(beat * 2 * math.pi)))
    if t > t1 - 0.3:
        down_arrows(c, tip_x, 1120, 0.6 + 0.4 * sp, n=2, spread=80, colr='#ffd23f')
    if not back:
        label_pill(c, 'FORWARD: push down', 540, 700, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    else:
        label_pill(c, 'BACK: wing FLIPPED', 540, 700, size=44, k=1.0, fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'lift BOTH ways', 540, 1580, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t1 + 0.2, 'ding')]

# ---------- 5: 75 / 25 split; insects 50 / 50 ----------
def split_bar(c, y, a_frac, k, lab_a, lab_b, ca, cb, title):
    x0, x1 = 120, 900
    if k <= 0: return
    xm = lerp(x0, x1, a_frac * k)
    c.drawRoundRect(skia.Rect(x0, y, x1, y + 90), 45, 45, P(color=col('#ffffff', 60)))
    c.drawRoundRect(skia.Rect(x0, y, xm, y + 90), 45, 45, P(color=col(ca)))
    if k >= 1:
        c.drawRoundRect(skia.Rect(xm - 40, y, x1, y + 90), 45, 45, P(color=col(cb)))
        c.drawRect(skia.Rect(xm - 4, y, xm + 4, y + 90), P(color=col('#1b2a4a')))
    text_block(c, lab_a, (x0 + xm) / 2, y + 45, size=44, fill='#ffffff', hi='#ffffff', stroke=NAVY)
    if k >= 1: text_block(c, lab_b, (xm + x1) / 2, y + 45, size=40, fill='#ffffff', hi='#ffffff', stroke=NAVY)
    label_pill(c, title, 510, y - 70, size=40, k=1.0, fill=NAVY, hi=ca)

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    hummingbird(c, 330, 1440, 0.6, t)
    split_bar(c, 820, 0.75, ease_out(prog(t, t0 + 0.5, 1.4)) if t < t0 + 1.9 else 1.0, '75 %', '25 %', SKYB, HOT, 'HUMMINGBIRD')
    if t > t1:
        split_bar(c, 1160, 0.5, ease_out(prog(t, t1 + 0.2, 0.9)) if t < t1 + 1.1 else 1.0, '50 %', '50 %', GOLD, GREEN, 'INSECT')

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'whoosh'), (t0 + 1.9, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 1.1, 'pop')]

# ---------- 6: Energy: hundreds of flowers a day ----------
FL6 = [(170, 1250, '#ff5c3c'), (420, 1380, '#ff5c85'), (680, 1260, '#ff8a3c'), (900, 1400, '#ff5c3c')]

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    garden_bg(c, t)
    for (x, y, cc) in FL6:
        trumpet_flower(c, x, y, 0.8, ang=150, colr=cc)
    u = (t * 0.55) % 1
    i = int(t * 0.55) % (len(FL6) - 1)
    (xa, ya, _), (xb, yb, _) = FL6[i], FL6[i + 1]
    k = ease_in_out(clamp((u - 0.5) * 2))
    bx, by = lerp(xa - 150, xb - 150, k), lerp(ya + 20, yb + 20, k) - 120 * math.sin(math.pi * k)
    hummingbird(c, bx, by, 0.55, t)
    n = int(lerp(0, 400, ease_out(prog(t, t1, D - t1 - 0.4))))
    label_pill(c, 'hovering = HUNGRY', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, f'{n}+ FLOWERS a day', 540, 820, size=46, k=ease_back(prog(t, t1 + 0.1, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'pop'), (t1 + 0.1, 'pop'), (t1 + 0.9, 'whoosh')]

# ---------- 7: Wild part: heart over 1,200 beats per minute ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#2b1030', '#5a1a3a')
    fast = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 20 / 3)  # visibly fast pulse
    heart(c, 540, 1240, 0.9, t, squeeze=0.25 * fast, glow=0.6 * fast)
    label_pill(c, '1,200+ beats/min', 540, 700, size=50, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'YOU: about 70', 540, 1580, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    garden_bg(c, t)
    trumpet_flower(c, 800, 1060, 1.1, ang=170)
    hummingbird(c, 340 + 6 * math.sin(t * 2.3), 1150 + 10 * math.sin(t * 3.1), 1.5, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'FLIP = lift both ways', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how GECKOS climb', 540, 820, size=42, k=kk, fill=NAVY, hi=GREEN)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do hummingbirds hover?',
    music=False, faces=False, ambience='forest',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do hummingbirds hover?', 'How do HUMMINGBIRDS hover?'),
            ('Their wings beat around fifty times a second, using a trick few birds can match.', 'FIFTY beats a second')], tail=0.8),
        dict(name='birds', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Most birds get their lift on the downstroke.', 'Lift on the DOWNSTROKE'),
            ('The upstroke is mostly just a reset.', 'Upstroke: a RESET')], tail=0.9),
        dict(name='eight', draw=s3, sfx_fn=s3_sfx, lines=[
            ('A hovering hummingbird holds its body upright and sweeps its wings forward and back,', 'Wings sweep FORWARD and BACK'),
            ('tracing a sideways figure eight.', 'A figure EIGHT')], tail=0.9),
        dict(name='flip', draw=s4, sfx_fn=s4_sfx, trans='punch', lines=[
            ('On the way back, each wing flips upside down,', 'The wing FLIPS'),
            ('so it pushes air down in both directions.', 'Lift BOTH ways')], tail=1.3),
        dict(name='split', draw=s5, sfx_fn=s5_sfx, lines=[
            ('High-speed cameras showed about seventy-five percent of the lift comes on the forward stroke.', '75 % FORWARD, 25 % back'),
            ('Hovering insects split it fifty-fifty.', 'INSECTS: fifty-fifty')], tail=0.9),
        dict(name='energy', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Hovering burns a huge amount of energy,', 'Hovering = HUNGRY'),
            ('so they sip nectar from hundreds of flowers a day.', 'HUNDREDS of flowers a day')], tail=0.9),
        dict(name='heart', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: a hummingbird's heart can beat over twelve hundred times a minute.", '1,200+ HEARTBEATS a minute'),
            ('Yours beats about seventy.', 'Yours: about SEVENTY')], tail=1.2),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So hummingbirds hover by flipping their wings to push air down both ways.', 'FLIPPED wings, lift both ways'),
            ('Next: how geckos climb walls.', 'Next: GECKOS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
