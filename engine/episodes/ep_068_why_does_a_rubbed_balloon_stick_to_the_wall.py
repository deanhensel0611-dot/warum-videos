"""Episode 68 (EN, general audience): Why does a rubbed balloon stick to the wall?
Facts checked (Library of Congress "Everyday Mysteries: How does static electricity work?"; Scientific American
"Bring Science Home: Attraction with static electricity"; Case Western Reserve University "Why does rubbing a balloon
on your hair make it stick?"; Science News 2011 "New data zap views of static electricity"; UMD Physics lecture-demo
"Charged balloon"):
- Atoms: negative electrons around a positive nucleus; normally balanced (neutral).
- Rubbing a rubber balloon on hair transfers electrons to the balloon: balloon negative, hair positive.
- Hair strands with the same charge repel each other and stand up / spread out.
- A neutral wall is polarised: the balloon's negative charge pushes electrons in the wall's molecules slightly away,
  leaving the near surface slightly positive; the attraction to the closer positive side wins -> it sticks.
- Rubber is an insulator, so the charge stays put; it slowly leaks away, faster in humid air.
- Contact/triboelectric charging is still not fully understood; a 2011 Science study (Baytekin et al.) found charged
  surfaces are a mosaic of positive and negative patches.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
WX = 760   # wall face

RND = random.Random(8)
BAL_E = [(RND.uniform(-0.75, 0.75), RND.uniform(-0.85, 0.6)) for _ in range(9)]

def charged_balloon(c, x, y, r, t, ek=1.0, rot=0.0, alpha=255):
    balloon(c, x, y, r, colr='#ff5c85', rot=rot, t=t, alpha=alpha)
    n = int(round(len(BAL_E) * clamp(ek)))
    for i, (u, v) in enumerate(BAL_E[:n]):
        electron_dot(c, x + u * r * 0.85, y + v * r + 3 * math.sin(t * 3 + i), r=r * 0.12, alpha=alpha)

def wall_plus(c, x, y0, y1, k, t):
    n = 5
    for i in range(n):
        kk = ease_back(prog(k, i / n * 0.6, 0.4))
        if kk > 0: ion(c, x + 30, lerp(y0, y1, i / (n - 1)), 20 * kk, sign=1, colr='#ffd23f')

# ---------- 1: Hook (cold open: balloon flies to the wall and sticks) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    plain_wall(c, WX)
    u = ease_out(prog(t, 0.0, 0.9))
    bx = lerp(180, WX - 130, u); by = lerp(1350, 1050, u)
    wob = 4 * math.sin(t * 2.2) * prog(t, 0.9, 0.5)
    charged_balloon(c, bx, by, 130, t, ek=prog(t, t1 + 0.3, 0.8), rot=wob)
    wall_plus(c, WX, 960, 1160, prog(t, t1 + 0.6, 0.9), t)
    label_pill(c, 'NO glue', 330, 780, size=50, k=ease_back(prog(t, 1.0, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (0.9, 'boing'), (1.0, 'pop'), (t1 + 0.3, 'sparkle')]

# ---------- 2: Atoms: negative electrons, positive core, balanced ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    if t < t1:
        k = ease_back(prog(t, 0.1, 0.6))
        c.drawCircle(540, 1100, 260 * k, P(color=col('#7fd0ff', 60)))
        c.drawCircle(540, 1100, 260 * k, P(color=col('#7fd0ff', 140), stroke=3))
        ion(c, 540, 1100, 70 * k + 0.1, sign=1, colr='#ffd23f')
        for i in range(3):
            a = t * 1.6 + i * 2.094
            electron_dot(c, 540 + math.cos(a) * 230 * k, 1100 + math.sin(a) * 230 * k, r=30)
        label_pill(c, 'electrons: NEGATIVE', 540, 760, size=44, k=ease_back(prog(t, t0 + 0.9, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'core: POSITIVE', 540, 1480, size=44, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=GOLD)
    else:
        for i in range(9):
            kk = ease_back(prog(t, t1 + i * 0.06, 0.4))
            if kk > 0: atom_pair(c, 270 + (i % 3) * 270, 880 + (i // 3) * 270, 95 * kk + 0.1, shift=0.15 * math.sin(t * 2 + i))
        label_pill(c, '+ and - BALANCE', 540, 1560, size=46, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'pop'), (t0 + 0.9, 'pop'), (t0 + 2.2, 'pop'), (t1, 'sparkle'), (t1 + 0.6, 'pop')]

# ---------- 3: Rubbing moves electrons from hair to balloon ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    hair_head(c, 420, 1150, 1.25, t=t, frizz=0.15 * prog(t, t1, 1.0))
    rub = prog(t, t0 + 0.2, 0.3) * (1 - prog(t, t1 + 0.2, 0.4))
    bx = 620 + 70 * math.sin(t * 9) * rub + 120 * prog(t, t1 + 0.2, 0.6)
    by = 880 - 80 * prog(t, t1 + 0.2, 0.6)
    ek = prog(t, t0 + 0.8, 2.6)
    charged_balloon(c, bx, by, 120, t, ek=ek, rot=-35)
    if rub > 0.5:
        for i in range(4):
            u = (t * 1.3 + i / 4) % 1
            x = lerp(420 + (i - 1.5) * 60, bx - 30, u); y = lerp(1000, by + 40, u) - math.sin(u * math.pi) * 90
            electron_dot(c, x, y, r=15, glow=0.6)
    if t > t1:
        for i in range(6):
            kk = ease_back(prog(t, t1 + 0.4 + i * 0.1, 0.4))
            if kk > 0:
                ang = math.radians(lerp(-160, -40, i / 5))
                ion(c, 420 + math.cos(ang) * 230, 1130 + math.sin(ang) * 230, 22 * kk, sign=1, colr='#ffd23f')
        label_pill(c, 'hair: POSITIVE', 300, 1560, size=42, k=ease_back(prog(t, t1 + 0.8, 0.4)), fill=NAVY, hi=GOLD)
        label_pill(c, 'balloon: NEGATIVE', 720, 700, size=42, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    else:
        label_pill(c, 'GRABS electrons', 760, 1480, size=44, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.4, 'pop'), (t1 + 0.8, 'pop')]

# ---------- 4: Hair stands up: like charges repel ----------
def s4(c, t, D, cues):
    t0 = cues[0]['start']
    sky(c, '#e6f6ff', '#ffffff')
    fz = ease_out(prog(t, t0 + 0.6, 1.4))
    hair_head(c, 540, 1250, 1.35, t=t, frizz=fz)
    charged_balloon(c, lerp(820, 880, fz), lerp(900, 820, fz), 100, t, ek=1.0, rot=-30)
    if fz > 0.6:
        al = int(255 * prog(t, t0 + 2.0, 0.4))
        for (ax, ay, ang) in ((360, 900, -130), (700, 900, -50)):
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            arrow(c, ax, ay, ax + dx * 110, ay + dy * 110, colr='#ff5c85', w=12, alpha=al)
            arrow(c, ax, ay, ax - dy * 110, ay + dx * 110 * -1, colr='#ff5c85', w=12, alpha=al)
    label_pill(c, 'SAME charge = PUSH apart', 540, 1620 - 60, size=42, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.6, 'whoosh'), (t0 + 2.0, 'sparkle'), (t0 + 2.2, 'pop')]

# ---------- 5: The wall gets polarised (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    wx = 560
    plain_wall(c, wx)
    sh = ease_in_out(prog(t, t0 + 1.4, 1.4))
    for j in range(3):
        for i in range(4):
            atom_pair(c, wx + 110 + j * 150, 830 + i * 200, 62, shift=sh * (1.0 - 0.3 * j))
    mv = ease_in_out(prog(t, t1 + 0.3, 1.0))
    bx = lerp(260, wx - 140, mv)
    charged_balloon(c, bx, 1090, 140, t, ek=1.0)
    if sh > 0.3 and t < t1 + 0.3:
        for i in range(3):
            arrow(c, wx + 30, 900 + i * 220, wx + 120, 900 + i * 220, colr='#2f9bff', w=10, alpha=int(230 * prog(t, t0 + 1.8, 0.3)))
    label_pill(c, 'wall: NEUTRAL', 800, 700, size=40, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'OPPOSITES attract', 540, 1580, size=46, k=ease_back(prog(t, t1 + 1.3, 0.4)), fill=NAVY, hi=HOT)
        if mv > 0.95:
            c.drawCircle(wx - 4, 1090, 70 * (1 + 0.15 * math.sin(t * 6)), P(color=col('#ffd23f', 90), blur=14))

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'pop'), (t0 + 1.4, 'whoosh'), (t1 + 0.3, 'whoosh'), (t1 + 1.3, 'ding')]

# ---------- 6: Charge stays, slowly leaks; humid air speeds it up ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    plain_wall(c, WX)
    lk = prog(t, t0 + 1.0, 4.0) * 0.5 + prog(t, t1 + 0.4, 2.0) * 0.5
    ek = 1 - lk
    drop = ease_in_out(prog(t, t1 + 2.3, 1.0))
    by = 1000 + 450 * drop * drop
    charged_balloon(c, WX - 130 - 40 * drop, by, 130, t, ek=ek, rot=-12 * drop)
    for i in range(5):   # electrons drifting away
        st = t0 + 1.2 + i * 0.7
        if t > st:
            u = prog(t, st, 2.0)
            electron_dot(c, WX - 200 - u * 300, 950 + i * 40 - u * 120, r=14, alpha=int(255 * (1 - u)))
    if t > t1:
        for i in range(16):
            kk = prog(t, t1 + 0.2 + i * 0.05, 0.4)
            x = (i * 137) % 700 + 30; y = 760 + (i * 241) % 800
            c.drawCircle(x + 10 * math.sin(t + i), y, 10 * kk, P(color=col('#7fd0ff', 200)))
        label_pill(c, 'HUMID air', 330, 700, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'charge LEAKS away', 380, 1560, size=42, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 1.2, 'pop'), (t1 + 0.3, 'pop'), (t1 + 2.3, 'whoosh')]

# ---------- 7: Wild part: a patchwork of charges ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    if t < t1:
        k = ease_out(prog(t, 0.0, 0.6))
        charged_balloon(c, 330, 1100, 130 * k + 1, t, ek=0.0)
        hair_head(c, 760, 1180, 0.9 * k + 0.01, t=t, frizz=0.4)
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            text_block(c, '?', 540 + 60 * math.sin(u * 6 + i), lerp(1250, 850, u), size=90, fill='#ffd23f', hi='#ffd23f', stroke='#0b1430', alpha=int(255 * math.sin(u * math.pi)))
        label_pill(c, 'who STEALS electrons?', 540, 1560, size=42, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GOLD)
    else:
        zk = ease_out(prog(t, t1, 0.8))
        R = 380
        c.save(); pth = skia.Path(); pth.addCircle(540, 1100, R * zk + 1); c.clipPath(pth, doAntiAlias=True)
        c.drawRect(skia.Rect(0, 0, W, H), P(color=col('#ff5c85')))
        rnd = random.Random(3)
        for i in range(-6, 7):
            for j in range(-6, 7):
                x = 540 + i * 70 + (35 if j % 2 else 0); y = 1100 + j * 62
                neg = rnd.random() < 0.58
                kk = prog(t, t1 + 0.5 + rnd.random() * 1.2, 0.3)
                if kk > 0:
                    c.drawCircle(x, y, 30 * kk, P(color=col('#2f9bff' if neg else '#ffd23f', 200)))
                    c.drawLine(x - 10, y, x + 10, y, P(color=col('#ffffff'), stroke=5))
                    if not neg: c.drawLine(x, y - 10, x, y + 10, P(color=col('#1b2a4a'), stroke=5)); c.drawLine(x - 10, y, x + 10, y, P(color=col('#1b2a4a'), stroke=5))
        c.restore()
        c.drawCircle(540, 1100, R * zk + 1, P(color=col('#ffffff'), stroke=8))
        label_pill(c, 'a PATCHWORK', 540, 1560, size=48, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1, 'whoosh'), (t1 + 0.6, 'sparkle'), (t1 + 1.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    sky(c, '#e6f6ff', '#ffffff')
    plain_wall(c, WX)
    charged_balloon(c, WX - 130, 1100, 130, t, ek=1.0, rot=3 * math.sin(t * 2))
    wall_plus(c, WX, 1010, 1210, 1.0, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, '- and + ATTRACT', 400, 700, size=44, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how FRIDGES work', 420, 820, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why does a rubbed balloon stick to the wall?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Rub a balloon on your hair, and it sticks to the wall.', 'Why does it STICK?'),
            ('No glue. Just stolen electrons.', 'Just stolen ELECTRONS')], tail=0.7),
        dict(name='atoms', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Atoms have negative electrons around a positive core.', 'Electrons are NEGATIVE'),
            ('Normally, the charges balance out.', 'Charges BALANCE')], tail=0.7),
        dict(name='rub', draw=s3, sfx_fn=s3_sfx, lines=[
            ('When you rub, the balloon grabs electrons from your hair.', 'The balloon GRABS electrons'),
            ('Now the balloon is negative, and your hair is positive.', 'Balloon NEGATIVE, hair POSITIVE')], tail=0.7),
        dict(name='hair', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Each hair now has the same charge, so they push apart and stand up.', 'Same charge: hair STANDS UP')], tail=1.0),
        dict(name='wall', draw=s5, sfx_fn=s5_sfx, lines=[
            ("The wall is neutral, but the balloon pushes the wall's electrons slightly away.", 'Wall electrons shift AWAY'),
            ('That leaves the surface a bit positive, and opposites attract.', 'OPPOSITES attract')], tail=1.2),
        dict(name='leak', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Rubber holds the charge in place, until it slowly leaks away.', 'It slowly LEAKS away'),
            ('On humid days, the moist air drains it faster.', 'HUMID air drains it faster')], tail=1.4),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: physicists still can't fully explain why rubbing moves electrons.", "Still not fully EXPLAINED"),
            ('Up close, a charged balloon is a patchwork of plus and minus spots.', 'A PATCHWORK of charges')], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So the balloon sticks because opposite charges pull together.', 'OPPOSITES attract'),
            ('Next: how a fridge keeps food cold.', 'Next: how FRIDGES work'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
