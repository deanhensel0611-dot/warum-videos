"""Episode 62 (EN, general audience): How do geckos climb walls?
Facts checked (Wikipedia "Gecko feet" with Autumn et al., PNAS 2002; Scientific American "How geckos get a grip";
Autumn et al. 2002 "Mechanisms of adhesion in geckos", Integr. Comp. Biol.; Autumn et al. 2006 J. Exp. Biol.
"Frictional adhesion: a new angle on gecko attachment"):
- Gecko toes carry ridges (lamellae) covered in millions of microscopic hairs (setae); a tokay gecko has ~6.5 million.
- Each seta branches into hundreds of finer tips (spatulae) - about 1,000 per seta (Wikipedia), "hundreds" (SciAm).
- The grip comes from van der Waals forces (distance-dependent attraction between molecules); no glue, not suction
  (water-based capillary forces were ruled out as the main mechanism).
- Geckos release by curling (hyperextending) the toes from the tip and peeling the setae off at a steep angle.
- Theoretical capacity if all setae engaged: ~130 kg (Wikipedia: "hold up a 130 kg linebacker").
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#2f9a5a'

def window_bg(c, t):
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    cloud(c, 260 + 10 * math.sin(t * 0.3), 760, 1.0, a=200)
    cloud(c, 820 - 8 * math.sin(t * 0.25), 1380, 1.3, a=190)
    for (x0, w_) in ((-200, 160), (60, 60)):
        sh = skia.Path(); xx = x0 + (t * 12) % 60
        sh.moveTo(xx, 1920); sh.lineTo(xx + w_, 1920); sh.lineTo(xx + w_ + 900, 0); sh.lineTo(xx + 900, 0); sh.close()
        c.drawPath(sh, P(color=col('#ffffff', 34)))
    fr = P(color=col('#f4f7fb'))
    c.drawRect(skia.Rect(0, 0, 54, 1920), fr); c.drawRect(skia.Rect(1026, 0, 1080, 1920), fr)
    c.drawRect(skia.Rect(0, 1700, 1080, 1920), fr)
    c.drawRect(skia.Rect(54, 1700, 1026, 1716), P(color=col('#c9d3e2')))
    c.drawRect(skia.Rect(54, 0, 66, 1700), P(color=col('#c9d3e2'))); c.drawRect(skia.Rect(1014, 0, 1026, 1700), P(color=col('#c9d3e2')))

def lab_bg(c):
    sky(c, '#0b1430', '#1b2a4a')

# ---------- 1: Hook (cold open: gecko already running up a window) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    window_bg(c, t)
    y = lerp(1560, 900, ease_in_out(prog(t, 0.0, D)))
    gecko(c, 520 + 14 * math.sin(t * 1.6), y, 1.05, t, rot=-90 + 8 * math.sin(t * 1.6))
    k = ease_back(prog(t, t1 + 0.3, 0.4))
    label_pill(c, 'NO glue', 330, 700, size=48, k=k, fill=NAVY, hi=HOT)
    label_pill(c, 'NO suction', 750, 700, size=48, k=ease_back(prog(t, t1 + 1.1, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 1.1, 'pop')]

# ---------- 2: The toe and its ridges ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    gecko(c, 230, 1330, 0.5, t, rot=-90, walk=0.0)
    ky = lerp(1900, 1120, ease_out(prog(t, 0.0, 0.9)))
    hr = None
    if t > t1: hr = int((t - t1) * 5) % 9
    gecko_toe(c, 640, ky, 1.15, t, glow=0.5 * prog(t, t1, 0.6), hi_ridge=hr)
    # magnifier link from the gecko's front foot to the big toe
    if t > 0.8:
        k = prog(t, 0.8, 0.5)
        c.drawCircle(275, 1255, 34, P(color=col('#ffd23f', int(220 * k)), stroke=6))
        c.drawLine(300, 1240, lerp(300, 500, k), lerp(1240, 1160, k), P(color=col('#ffd23f', int(200 * k)), stroke=5))
    label_pill(c, 'UNDER the toe', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'soft RIDGES', 820, 1560, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'whoosh'), (t0 + 0.4, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 3: Millions of hairs ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    z = lerp(0.82, 1.0, ease_out(prog(t, 0.0, 1.2)))
    c.save(); c.translate(540, 1150); c.scale(z, z); c.translate(-540, -1150)
    setae_field(c, 140, 940, 900, 1480, t, n=13, split=0.0)
    c.drawRect(skia.Rect(100, 1480, 980, 1500), P(color=col('#9fb4d0')))
    c.restore()
    n = int(lerp(0, 6.5, ease_out(prog(t, t1 + 0.2, 1.6))) * 10) / 10
    label_pill(c, 'microscopic HAIRS', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, f'{n:.1f} MILLION', 540, 1590, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.2, 'sparkle')]

# ---------- 4: Each hair splits ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    sp = ease_in_out(prog(t, t0 + 0.3, 2.6))
    seta_tree(c, 540, 780, 1460, sp, levels=4, spread=500, colr='#8fb86a')
    c.drawRect(skia.Rect(80, 1462, 1000, 1480), P(color=col('#9fb4d0')))
    label_pill(c, 'ONE hair', 830, 820, size=44, k=ease_back(prog(t, t0 + 0.2, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'up to 1,000 TIPS', 540, 1580, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'pop'), (t0 + 0.9, 'sparkle'), (t1 + 0.2, 'pop')]

# ---------- 5: Molecules attract (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    if t < t1 - 0.2:
        # molecule close-up: a spatula tip lowering onto the wall's molecules
        wy = 1330
        for i in range(9):
            x = 140 + i * 100
            c.drawCircle(x, wy + 40, 42, rad(x - 12, wy + 28, 52, [col('#d8e4f4'), col('#8fa6c6')]))
        dy = lerp(-220, 0, ease_out(prog(t, t0 + 0.2, 1.6)))
        ty = 1150 + dy
        c.drawLine(540, 800, 540, ty - 40, P(color=col('#8fb86a'), stroke=26))
        c.drawRoundRect(skia.Rect(240, ty - 60, 840, ty), 24, 24, P(color=col('#8fb86a')))
        for i in range(6):
            x = 290 + i * 100
            c.drawCircle(x, ty + 30, 36, rad(x - 10, ty + 20, 46, [col('#d6efc0'), col('#6f9a4a')]))
            if dy > -40:
                k = prog(t, t0 + 1.6, 0.5); fl = 0.6 + 0.4 * math.sin(t * 9 + i)
                for dx in (-50, 50):
                    c.drawLine(x, ty + 60, x + dx * 0.5, wy + 6, P(color=col('#ffd23f', int(200 * k * fl)), stroke=5, blur=1))
        label_pill(c, 'VAN DER WAALS force', 540, 700, size=46, k=ease_back(prog(t, t0 + 1.7, 0.4)), fill=NAVY, hi=GOLD)
    else:
        z = lerp(1.25, 1.0, ease_out(prog(t, t1 - 0.2, 0.8)))
        c.save(); c.translate(540, 1150); c.scale(z, z); c.translate(-540, -1150)
        setae_field(c, 140, 940, 900, 1480, t, n=13, split=1.0, contact=0.5 + 0.5 * prog(t, t1, 1.0))
        c.drawRect(skia.Rect(100, 1480, 980, 1500), P(color=col('#9fb4d0')))
        c.restore()
        label_pill(c, 'NO glue needed', 540, 700, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 1.7, 'pop'), (t1 - 0.2, 'whoosh'), (t1 + 0.3, 'ding')]

# ---------- 6: Letting go: peel like tape ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    lab_bg(c)
    c.drawRect(skia.Rect(0, 1250, 1080, 1290), P(color=col('#9fb4d0')))
    c.drawRect(skia.Rect(0, 1290, 1080, 1600), lin(c, (0, 1290, 0, 1600), [col('#6a7f9e'), col('#1b2a4a')]))
    cyc = ((t - t0) * 0.42) % 1 if t > t0 else 0
    pe = ease_in_out(clamp(cyc * 2.2)) if cyc < 0.6 else ease_in_out(clamp((1 - cyc) * 2.5))
    toe_side(c, 520, 1250, 1.9, peel=0.62 * pe)
    label_pill(c, 'curl from the TIP', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        # tape analogy: a strip peeling off the floor, bottom left
        kp = ease_in_out(prog(t, t1 + 0.2, 1.4))
        c.save(); c.translate(160, 1450)
        xe = 300 - 180 * kp
        c.drawRoundRect(skia.Rect(0, -10, xe, 4), 4, 4, P(color=col('#ffd23f')))
        tp = skia.Path(); tp.moveTo(xe, -3); tp.cubicTo(xe + 30, -3, xe + 40, -40 * kp, xe + 40 + 60 * kp, -150 * kp)
        c.drawPath(tp, P(color=col('#f2c22a'), stroke=14))
        c.restore()
        label_pill(c, 'like TAPE', 760, 1460, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.9, 'whoosh'), (t1 + 0.3, 'pop')]

# ---------- 7: Wild part: 130 kg in theory ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    # glass ceiling
    c.drawRect(skia.Rect(0, 620, 1080, 700), lin(c, (0, 620, 0, 700), [col('#e8f4ff', 230), col('#b8d8f4', 230)]))
    c.drawRect(skia.Rect(0, 696, 1080, 704), P(color=col('#7fa8d0')))
    drop = ease_back(prog(t, t0 + 1.4, 0.7))
    wy = lerp(700, 1080, drop)
    if drop > 0:
        c.drawLine(500, 800, 540, wy + 10, P(color=col('#8a6a3a'), stroke=8))
        kettle_weight(c, 540, wy, 0.9)
    gecko(c, 520, 800, 0.95, t, rot=180, walk=0.0)
    label_pill(c, 'about 130 KG', 300, 1560, size=48, k=ease_back(prog(t, t0 + 2.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'in THEORY', 790, 1560, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t0 + 1.4, 'whoosh'), (t0 + 2.0, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    window_bg(c, t)
    y = lerp(1500, 1050, ease_in_out(prog(t, 0.0, D)))
    gecko(c, 560 + 14 * math.sin(t * 1.6), y, 0.95, t, rot=-90 + 8 * math.sin(t * 1.6))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'MILLIONS of hairs', 540, 700, size=46, k=k0, fill=NAVY, hi=GREEN)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: NOISE-cancelling', 540, 820, size=42, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do geckos climb walls?',
    music=False, faces=False, ambience='forest',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do geckos climb walls?', 'How do GECKOS climb walls?'),
            ('They run straight up glass, with no glue and no suction.', 'No GLUE. No SUCTION.')], tail=0.8),
        dict(name='toe', draw=s2, sfx_fn=s2_sfx, lines=[
            ('The secret is on the underside of their toes.', 'The secret: their TOES'),
            ('Each toe is lined with soft ridges.', 'Soft RIDGES')], tail=0.8),
        dict(name='hairs', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Zoom in, and every ridge is covered in microscopic hairs.', 'Microscopic HAIRS'),
            ('A tokay gecko has about six and a half million.', '6.5 MILLION hairs')], tail=0.8),
        dict(name='split', draw=s4, sfx_fn=s4_sfx, lines=[
            ('And each hair splits into hundreds of even finer tips,', 'Each hair SPLITS'),
            ('up to about a thousand per hair.', 'Up to 1,000 TIPS')], tail=0.9),
        dict(name='attract', draw=s5, sfx_fn=s5_sfx, lines=[
            ('The tips get so close to the wall that their molecules attract each other.', 'Molecules ATTRACT'),
            ('Each pull is tiny, but billions of them add up to a firm grip.', 'BILLIONS of tiny pulls')], tail=1.2),
        dict(name='peel', draw=s6, sfx_fn=s6_sfx, lines=[
            ('To let go, a gecko curls its toes up from the tip,', 'Curl the toes UP'),
            ('peeling the hairs off like a strip of tape.', 'Peel like TAPE')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: if every hair gripped at once, a gecko's feet could hold about a hundred and thirty kilos.", '130 KILOS of grip'),
            ("That's in theory, but it means geckos have grip to spare.", 'Grip to SPARE')], tail=1.1),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So geckos climb with millions of tiny hairs and billions of tiny pulls.', 'MILLIONS of tiny hairs'),
            ('Next: how noise-cancelling headphones work.', 'Next: NOISE-CANCELLING'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
