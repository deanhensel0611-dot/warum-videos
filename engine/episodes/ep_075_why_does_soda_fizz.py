"""Episode 75 (EN, general audience): Why does soda fizz?
Facts checked (American Chemical Society / ChemMatters on carbonation; Liger-Belair, "The physics behind the fizz in
champagne and sparkling wines" (Eur. Phys. J. 2012); Chandrashekar et al. 2009, Science, "The taste of carbonation"
+ NIH news release "Scientists discover protein receptor for carbonation taste"; NPR 2009):
- Soda is carbonated by dissolving CO2 into the drink under pressure (Henry's law: more pressure -> more gas dissolves),
  then sealing it. Far more CO2 is dissolved than the drink can hold at normal air pressure.
- Opening the bottle releases the pressure (the 'pssst' is escaping gas); the drink is now supersaturated and the gas
  slowly leaves.
- Bubbles don't easily form on their own; they grow at nucleation sites – tiny scratches, specks of dust, fibres –
  which is why they rise in steady chains from the same spots.
- Gases are less soluble in warm liquid, so warm soda loses its CO2 (goes flat) faster.
- 2009: sour-sensing taste cells carry the enzyme carbonic anhydrase 4, which turns CO2 into bicarbonate and acid
  (protons); the sour cells detect that – so we 'taste' carbonation, not just feel the bubbles.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#eaf6ff', '#ffffff')

def counter(c, y=1580):
    c.drawRect(skia.Rect(0, y, W, H), lin(c, (0, y, 0, H), [col('#dfe8f3'), col('#c9d6e6')]))
    c.drawLine(0, y, W, y, P(color=col('#b9c8db'), stroke=6))

def escaping(c, x, y, t, k, n=10, spread=90, seed=2):
    """CO2 molecules drifting up and out of an opening at (x, y)."""
    if k <= 0: return
    for i in range(n):
        u = (t * 0.7 + i / n) % 1.0
        xx = x + spread * math.sin(i * 2.1) * u
        yy = y - 260 * u
        co2_molecule(c, xx, yy, 14, t, seed=i + seed, alpha=int(255 * k * math.sin(u * math.pi)))

def pssst(c, x, y, t, s0, size=80):
    u = t - s0
    if 0 < u < 1.4:
        k = ease_back(prog(u, 0, 0.25)); a = int(255 * (1 - prog(u, 1.0, 0.4)))
        c.save(); c.translate(x, y - 30 * u); c.rotate(-6)
        text_block(c, 'PSSST!', 0, 0, size=size * k, fill='#ffffff', hi='#ffffff', stroke=SKYB, alpha=a)
        c.restore()

def big_bubble(c, x, y, r):
    c.drawCircle(x, y, r, rad(x - r * 0.3, y - r * 0.3, r * 1.4, [col('#ffffff', 120), col('#bfe6ff', 200)]))
    c.drawCircle(x, y, r, P(color=col('#4f9fd6'), stroke=max(3, r * 0.1)))
    c.drawCircle(x - r * 0.35, y - r * 0.35, r * 0.22, P(color=col('#ffffff')))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c); counter(c)
    open_t = 0.35
    cap = 1 - ease_out(prog(t, open_t, 0.6))
    sp = prog(t, open_t, 1.2)
    soda_bottle(c, 540, 1580, 1.2, t, cap=cap, fizz=ease_out(prog(t, open_t + 0.1, 0.8)), spray=sp if sp < 1 else 0, gas=0.0)
    pssst(c, 760, 760, t, open_t + 0.05)
    if t > t1:
        # gas molecules hidden in the liquid fade in
        k = ease_out(prog(t, t1 + 0.4, 0.8))
        for i in range(14):
            gx = 540 + 1.2 * ((i * 37) % 180 - 90) + 6 * math.sin(t * 2 + i)
            gy = 1580 - 1.2 * (60 + (i * 53) % 380)
            co2_molecule(c, gx, gy, 16, t, seed=i, alpha=int(255 * k))
        label_pill(c, 'hidden GAS', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.35, 'whoosh'), (0.45, 'pop'), (t1 + 0.4, 'sparkle'), (t1 + 0.6, 'pop')]

# ---------- 2: Pressure at the factory ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); counter(c)
    fill = ease_in_out(prog(t, t0 + 0.6, 3.0))
    soda_bottle(c, 400, 1580, 1.2, t, cap=1.0 if t > t1 else 0.999, gas=0.15 + 0.85 * fill, bulge=fill)
    if t < t1 + 0.3:
        # molecules being pushed in through the neck
        for i in range(5):
            u = (t * 1.1 + i / 5) % 1.0
            co2_molecule(c, 400 + 10 * math.sin(i), lerp(560, 860, u), 16, t, seed=i, alpha=int(255 * math.sin(u * math.pi) * (1 - prog(t, t1, 0.3))))
        arrow(c, 400, 600, 400, 700, colr=HOT, w=14, alpha=int(255 * (1 - prog(t, t1, 0.3))))
    gauge(c, 790, 1100, 120, 0.1 + 0.8 * fill, label=None)
    label_pill(c, 'PRESSURE', 790, 1300, size=40, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'squeezed IN', 540, 700, size=46, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 0.8, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 3: Open – pressure gone, gas leaves ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); counter(c)
    ot = t0 + 1.1
    cap = 1 - ease_out(prog(t, ot, 0.6))
    rel = ease_out(prog(t, ot, 1.0))
    soda_bottle(c, 400, 1580, 1.2, t, cap=cap, gas=lerp(1.0, 0.45, prog(t, ot, 4.0)), bulge=1 - rel, fizz=rel)
    escaping(c, 400, 790, t, rel, n=9)
    pssst(c, 640, 720, t, ot + 0.05, size=70)
    gauge(c, 790, 1100, 120, lerp(0.9, 0.08, rel), label=None)
    label_pill(c, 'PRESSURE', 790, 1300, size=40, k=1.0, fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'too much GAS', 540, 1660, size=44, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 1.1, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.5, 'pop')]

# ---------- 4: AHA – bubbles start at scratches ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    zo = ease_in_out(prog(t, t1 - 0.2, 0.9))
    if zo < 1:
        a = int(255 * (1 - zo))
        st = t0 + 1.2
        R = 430 * (1 - 0.3 * zo); CX, CY = 540, 1100
        def inner(cc):
            cc.drawRect(skia.Rect(0, 0, W, H), lin(cc, (0, CY - R, 0, CY + R), [col(mix_hx(SODA, '#ffffff', 0.35)), col(SODA)]))
            wx = CX - R + 170
            cc.drawRect(skia.Rect(0, 0, wx, H), lin(cc, (wx - 160, 0, wx, 0), [col('#cfe8fa'), col('#eef8ff')], vertical=False))
            cc.drawLine(wx, 0, wx, H, P(color=col('#9fc7e8'), stroke=6))
            sy = CY + 200
            sc = skia.Path(); sc.moveTo(wx, sy - 40); sc.lineTo(wx + 20, sy - 18); sc.lineTo(wx + 8, sy); sc.lineTo(wx + 26, sy + 20); sc.lineTo(wx, sy + 40)
            cc.drawPath(sc, P(color=col(NAVY), stroke=6))
            if t > st:
                per = 1.0
                u = ((t - st) % per) / per
                n_done = int((t - st) / per)
                r = lerp(6, 46, ease_out(min(1, u / 0.7)))
                big_bubble(cc, wx + r * 0.9 + 12, sy - (0 if u < 0.7 else (u - 0.7) * 400), r)
                for k in range(min(n_done, 6)):
                    yy = sy - 120 - ((t - st) % per) * 400 - k * 260
                    big_bubble(cc, wx + 58 + 6 * math.sin(k), yy, 46 + k * 3)
            # a few dissolved molecules drifting towards the bubble
            for i in range(6):
                co2_molecule(cc, CX + 60 + (i * 83) % 260, CY - 250 + (i * 131) % 480 + 10 * math.sin(t * 2 + i), 15, t, seed=i)
        c.saveLayerAlpha(None, a)
        magnifier(c, CX, CY, R, inner, t)
        c.restore()
        label_pill(c, 'a tiny SCRATCH', 540, 1640, size=44, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - zo), fill=NAVY, hi=HOT)
    if zo > 0:
        soda_glass(c, 540, 1560, lerp(2.4, 2.1, zo), t, fizz=1.0, alpha=int(255 * zo), sites=((-70, -40), (20, -150), (75, -60)), level=-260)
        label_pill(c, 'same SPOTS', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'pop'), (t0 + 1.9, 'ding'), (t1 - 0.2, 'whoosh'), (t1 + 0.9, 'pop')]

# ---------- 5: Warm soda goes flat faster ----------
def s5(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c); counter(c)
    k = prog(t, t0 + 1.0, 3.5)
    soda_glass(c, 330, 1580, 1.3, t, fizz=0.6, sites=((-60, -40), (40, -110)), level=-250)
    soda_glass(c, 750, 1580, 1.3, t * 1.6, fizz=lerp(1.0, 0.15, k), sites=((-60, -40), (30, -120), (70, -30)), level=-250, seed=2)
    escaping(c, 750, 1200, t, 1 - k * 0.7, n=7, spread=70, seed=5)
    thermometer(c, 120, 1150, 0.7, level=0.2, hot=SKYB)
    thermometer(c, 900, 1150, 0.7, level=0.85)
    label_pill(c, 'COLD', 330, 760, size=42, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'WARM', 750, 760, size=42, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'goes FLAT faster', 540, 1660, size=44, k=ease_back(prog(t, t0 + 2.4, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.8, 'pop'), (t0 + 2.4, 'pop')]

# ---------- 6: Wild part – you taste the gas ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    sour = ease_out(prog(t, t1 + 1.2, 0.8))
    tongue(c, 540, 1230, 1.0, t, sour=sour)
    if t < t1 + 0.6:
        # bubbles popping on the tongue, then a big NO-cross
        for i in range(8):
            u = (t * 0.9 + i / 8) % 1.0
            gas_bubble(c, 380 + (i * 47) % 320, lerp(1350, 1050, u), lerp(8, 22, u), alpha=int(230 * math.sin(u * math.pi)))
    if t0 + 1.4 < t < t1:
        kx = ease_back(prog(t, t0 + 1.4, 0.3))
        label_pill(c, 'not the BUBBLES', 540, 700, size=46, k=kx, fill=NAVY, hi=HOT)
    if t > t1:
        for i in range(6):
            u = clamp((t - t1 - 0.2 - i * 0.12) / 1.0)
            co2_molecule(c, 360 + i * 70, lerp(700, 1100 + (i % 3) * 60, ease_in_out(u)), 18, t, seed=i, alpha=int(255 * (1 - prog(u, 0.85, 0.15))))
        label_pill(c, 'SOUR cells', 540, 700, size=44, k=ease_back(prog(t, t1 + 1.3, 0.4)), fill=NAVY, hi=GOLD)
        label_pill(c, 'you TASTE the gas', 540, 1660, size=44, k=ease_back(prog(t, t1 + 2.2, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'boing'), (t1 + 0.2, 'whoosh'), (t1 + 1.2, 'sparkle'), (t1 + 1.3, 'pop'), (t1 + 2.2, 'pop')]

# ---------- 7: Outro ----------
def s7(c, t, D, cues):
    bg(c); counter(c)
    soda_glass(c, 540, 1580, 1.6, t, fizz=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'PRESSURE in, GAS out', 540, 700, size=44, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how MIRRORS work', 540, 820, size=42, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s7_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why does soda fizz?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why does soda fizz?', 'Why does soda FIZZ?'),
            ("Before you open it, the bubbles don't exist yet. The gas is hiding inside the drink.", 'Hidden GAS')], tail=0.6),
        dict(name='pressure', draw=s2, sfx_fn=s2_sfx, lines=[
            ('At the factory, carbon dioxide is pushed into the drink under high pressure.', 'Under PRESSURE'),
            ('It squeezes in far more gas than the drink could normally hold.', 'Squeezed IN')], tail=0.6),
        dict(name='open', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Twist the cap, and that pressure escapes with a pssst.', 'PSSST'),
            ('Now the drink holds too much gas, so the gas starts to leave.', 'Too much GAS')], tail=0.8),
        dict(name='scratch', draw=s4, sfx_fn=s4_sfx, lines=[
            ('But a bubble needs a place to start: a tiny scratch, or a speck of dust.', 'A tiny SCRATCH'),
            ("That's why bubbles rise in neat chains, always from the same spots.", 'Same SPOTS')], tail=0.8),
        dict(name='warm', draw=s5, sfx_fn=s5_sfx, lines=[
            ("Warm soda goes flat faster, because warm liquid can't hold as much gas.", 'WARM goes flat')], tail=1.0),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: the bite of soda isn't just the bubbles.", 'Not just BUBBLES'),
            ('An enzyme on your sour taste cells turns the gas into a pinch of acid. You actually taste the fizz.', 'You TASTE the gas')], tail=0.8),
        dict(name='outro', draw=s7, sfx_fn=s7_sfx, lines=[
            ('So: pressure locks the gas in, and opening the bottle lets it out.', 'PRESSURE in, GAS out'),
            ('Next: how mirrors work.', 'Next: MIRRORS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
