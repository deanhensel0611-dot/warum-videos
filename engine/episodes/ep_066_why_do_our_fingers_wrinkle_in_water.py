"""Episode 66 (EN, general audience): Why do our fingers wrinkle in water?
Facts checked (Smithsonian "Ask Smithsonian: Why do we get prune fingers?"; Scientific American "Water-logged
'prune' fingers grip better"; Nature news 2013 "Wrinkly fingers help us grip"; PBS NewsHour "Wrinkled when wet:
accidental or adaptive?"; Popular Science "Why do fingers wrinkle in water?"):
- Water wrinkling is an active process run by the sympathetic (autonomic) nervous system: blood vessels under the skin
  of fingertips constrict, the pad loses volume and the skin buckles. It takes roughly five minutes to start.
- Fingers whose nerve has been cut do not wrinkle (observed in the 1930s; doctors used it as a test of nerve function).
- Changizi et al. (2011) proposed the wrinkles act like rain treads that channel water away.
- Kareklas et al. 2013 (Biology Letters): people with wrinkled fingers moved submerged marbles faster; with dry objects
  there was no difference.
- A 2014 study (Haseleu et al., PLOS ONE) found no grip benefit -> the purpose is still debated.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bath_bg(c, t, wl=1380):
    sky(c, '#cfeeff', '#ffffff', mid='#e8f7ff')
    # tiled wall
    for i in range(10):
        c.drawLine(i * 120, 600, i * 120, wl, P(color=col('#b8dcf2', 120), stroke=3))
    for j in range(7):
        c.drawLine(0, 600 + j * 120, W, 600 + j * 120, P(color=col('#b8dcf2', 120), stroke=3))
    water_body(c, wl, t, amp=8)

def sponge(c, x, y, s, swell=0.0, alpha=255):
    a = int(alpha); c.save(); c.translate(x, y); k = s * (1 + 0.18 * swell); c.scale(k, k)
    r = skia.Rect(-170, -110, 170, 110)
    c.drawRoundRect(r.makeOffset(0, 10), 40, 40, P(color=col('#0b1a3a', int(a * 0.2)), blur=10))
    c.drawRoundRect(r, 40, 40, lin(c, (0, -110, 0, 110), [col('#ffe680', a), col('#f2c230', a)]))
    for (hx, hy, hr) in ((-110, -50, 18), (-40, -70, 12), (40, -40, 20), (110, -70, 11), (-90, 30, 14), (0, 20, 22), (90, 40, 16), (-20, 75, 10), (130, 0, 9)):
        c.drawCircle(hx, hy, hr, P(color=col('#c9951a', a)))
    if swell > 0:
        for (dx, dy) in ((-150, 90), (150, 85), (0, 115)):
            c.drawCircle(dx, dy + 30 * ((swell * 3) % 1), 9, P(color=col('#7fd0ff', int(a * swell))))
    c.drawRoundRect(r, 40, 40, P(color=col('#b5860f', a), stroke=4))
    c.restore()

def cross(c, x, y, r, k):
    if k <= 0: return
    pp = P(color=col(HOT), stroke=24)
    c.drawLine(x - r, y - r, lerp(x - r, x + r, min(1, k * 2)), lerp(y - r, y + r, min(1, k * 2)), pp)
    if k > 0.5:
        u = (k - 0.5) * 2
        c.drawLine(x + r, y - r, lerp(x + r, x - r, u), lerp(y - r, y + r, u), pp)

# ---------- 1: Hook (cold open: finger rising from the bath, wrinkling) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bath_bg(c, t)
    fy = lerp(1180, 900, ease_out(prog(t, 0.0, 1.2)))
    finger_pad(c, 540, fy, 1.15, wrinkle=ease_in_out(prog(t, 0.2, 1.6)), wet=1.0)
    water_body(c, 1380, t + 0.7, amp=8, a=215)
    label_pill(c, '5 MIN in water', 300, 760, size=44, k=ease_back(prog(t, 0.5, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        k = ease_back(prog(t, t1 + 0.6, 0.4))
        label_pill(c, 'your NERVES', 830, 1180, size=46, k=k, fill=NAVY, hi=GOLD)
        for i in range(3):
            u = (t * 1.2 + i / 3) % 1
            c.drawCircle(540, lerp(1500, fy + 120, u), 14, P(color=col('#ffd23f', int(220 * math.sin(u * math.pi) * prog(t, t1 + 0.4, 0.3))), blur=3))

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (0.5, 'pop'), (t1 + 0.4, 'sparkle'), (t1 + 0.6, 'pop')]

# ---------- 2: Not a sponge ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    sw = ease_in_out(prog(t, t0 + 0.6, 1.6))
    sponge(c, 540, 1080, 1.25, swell=sw)
    for i in range(6):
        u = (t * 0.8 + i / 6) % 1
        c.drawCircle(300 + i * 95, lerp(700, 960, u), 12, P(color=col('#7fd0ff', int(230 * (1 - u)))))
    label_pill(c, 'SOAKS up water?', 540, 1450, size=46, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        cross(c, 540, 1080, 230, prog(t, t1 + 0.3, 0.5))

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'pop'), (t0 + 0.7, 'whoosh'), (t1 + 0.3, 'boing')]

# ---------- 3: The clue: a cut nerve, no wrinkles ----------
def nerve_line(c, x, ytop, ybot, t, cut=False, k=1.0):
    if k <= 0: return
    ye = lerp(ybot, ytop, k)
    if not cut:
        c.drawLine(x, ybot, x, ye, P(color=col('#f2c94c'), stroke=10))
        for i in range(2):
            u = (t * 0.9 + i / 2) % 1
            if lerp(ybot, ytop, u) > ye:
                c.drawCircle(x, lerp(ybot, ytop, u), 13, P(color=col('#ffffff'))); c.drawCircle(x, lerp(ybot, ytop, u), 24, P(color=col('#ffd23f', 120), blur=6))
    else:
        mid = (ytop + ybot) / 2
        c.drawLine(x, ybot, x, max(ye, mid + 30), P(color=col('#f2c94c'), stroke=10))
        if ye < mid - 30: c.drawLine(x, mid - 30, x, ye, P(color=col('#f2c94c', 130), stroke=10))

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    k = ease_out(prog(t, 0.0, 0.8))
    wr = ease_in_out(prog(t, t0 + 1.4, 1.4))
    finger_pad(c, 310, lerp(900, 760, k), 1.0, wrinkle=wr, wet=0.8)
    finger_pad(c, 770, lerp(900, 760, k), 1.0, wrinkle=0.0, wet=0.8)
    nk = prog(t, t0 + 0.4, 0.9)
    nerve_line(c, 310, 820, 1300, t, cut=False, k=nk)
    nerve_line(c, 770, 820, 1300, t, cut=True, k=nk)
    if nk > 0.5: cross(c, 770, 1060, 34, prog(t, t0 + 0.9, 0.3))
    label_pill(c, 'nerve OK', 310, 1420, size=44, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=GOLD)
    label_pill(c, 'nerve CUT', 770, 1420, size=44, k=ease_back(prog(t, t0 + 0.7, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'stays SMOOTH', 770, 1540, size=40, k=ease_back(prog(t, t1 - 0.6, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'ON PURPOSE', 310, 1540, size=40, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 0.7, 'pop'), (t0 + 0.9, 'click'), (t1 - 0.6, 'pop'), (t1 + 0.6, 'pop')]

# ---------- 4: Vessels tighten, skin buckles ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    sig = prog(t, t0 + 0.3, 0.5)
    sq = ease_in_out(prog(t, t0 + 1.0, 1.8))
    wr = ease_in_out(prog(t, t1 + 0.3, 1.6))
    ny = skin_vessels(c, 80, 820, 1000, 1500, t, squeeze=sq, wrinkle=wr, signal=sig)
    if sq > 0.05:
        for vy, r0 in ((990, 34), (1120, 26)):
            r = r0 * (1 - 0.6 * sq)
            for x in (300, 780):
                arrow(c, x, vy - r - 60, x, vy - r - 8, colr='#ffffff', w=8, alpha=int(220 * min(1, sq * 3)) if t < t1 + 0.3 else int(220 * (1 - prog(t, t1 + 0.3, 0.4))))
                arrow(c, x, vy + r + 60, x, vy + r + 8, colr='#ffffff', w=8, alpha=int(220 * min(1, sq * 3)) if t < t1 + 0.3 else int(220 * (1 - prog(t, t1 + 0.3, 0.4))))
    label_pill(c, 'NERVE signal', 820, 1290, size=38, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    label_pill(c, 'vessels TIGHTEN', 540, 1580, size=44, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'skin BUCKLES', 540, 700, size=46, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'sparkle'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'whoosh'), (t1 + 0.5, 'pop')]

# ---------- 5: Like tyre treads ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#6f8fb0', '#c9d8e6')
    for i in range(18):   # rain
        u = (t * 1.4 + i / 18) % 1
        x = (i * 67) % W
        c.drawLine(x, lerp(600, 1600, u), x - 10, lerp(600, 1600, u) + 40, P(color=col('#ffffff', 140), stroke=4))
    k = ease_out(prog(t, 0.0, 0.8))
    tire_tread(c, lerp(-200, 300, k), 1100, 1.0, t, water=prog(t, t0 + 0.6, 0.6))
    label_pill(c, 'TREADS', 300, 1530, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1 - 0.6:
        kf = ease_out(prog(t, t1 - 0.6, 0.8))
        fy = lerp(1700, 860, kf)
        finger_pad(c, 760, fy, 1.05, wrinkle=1.0, wet=1.0)
        if t > t1 + 0.3:
            for i in range(6):
                u = (t * 0.9 + i / 6) % 1
                side = -1 if i % 2 else 1
                c.drawCircle(760 + side * lerp(10, 120, u), fy + 40 + i * 22 + u * 30, 9, P(color=col('#7fd0ff', int(240 * (1 - u)))))
        label_pill(c, 'better WET grip', 760, 1530, size=42, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t1 - 0.6, 'whoosh'), (t1 + 0.5, 'pop')]

# ---------- 6: The marble test (AHA) ----------
MCOLS = ['#2f9bff', '#ff5c85', '#ffd23f', '#3fbf7a', '#9b6bff', '#ff9a2c']

def bowl(c, x, y, w_, water=True):
    p = skia.Path(); p.moveTo(x - w_, y); p.cubicTo(x - w_, y + w_ * 0.9, x + w_, y + w_ * 0.9, x + w_, y); p.close()
    c.drawPath(p, lin(c, (0, y, 0, y + w_ * 0.7), [col('#ffffff'), col('#cdd6e4')]))
    if water: c.drawOval(skia.Rect(x - w_ * 0.92, y - 14, x + w_ * 0.92, y + 18), P(color=col('#4fb3ff', 220)))
    c.drawPath(p, P(color=col('#8a97ad'), stroke=4))
    c.drawOval(skia.Rect(x - w_, y - 16, x + w_, y + 16), P(color=col('#8a97ad'), stroke=4))

def lane(c, t, y, rate, wr, label, hi, start, dry=False):
    finger_pad(c, 110, y - 70, 0.32, wrinkle=wr, wet=0.0 if dry else 1.0)
    bowl(c, 330, y + 40, 120, water=not dry)
    bowl(c, 850, y + 40, 120, water=False)
    n = len(MCOLS)
    moved = 0 if t < start else (t - start) * rate
    done = min(n, int(moved))
    for i in range(n):
        if i < done:
            mx, my = 790 + (i % 3) * 55, y + 30 - (i // 3) * 40
        elif i == done and done < n:
            u = ease_in_out(moved - done)
            mx = lerp(290 + (i % 3) * 40, 790 + (i % 3) * 55, u); my = y + 30 - math.sin(u * math.pi) * 105
        else:
            mx, my = 270 + (i % 3) * 55, y + 30 - (i // 3) * 40
        marble(c, mx, my, 24, MCOLS[i], wet=0.0 if dry else 1.0)
    label_pill(c, f'{label}: {done}', 590, y - 150, size=40, k=1.0, fill=NAVY, hi=hi)

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#ffffff')
    dry = t > t1
    if not dry:
        lane(c, t, 930, 2.2, 1.0, 'WRINKLED', GOLD, t0 + 0.4)
        lane(c, t, 1330, 1.6, 0.0, 'SMOOTH', SKYB, t0 + 0.4)
    else:
        lane(c, t, 930, 1.3, 1.0, 'WRINKLED', GOLD, t1 + 0.4, dry=True)
        lane(c, t, 1330, 1.3, 0.0, 'SMOOTH', SKYB, t1 + 0.4, dry=True)
        label_pill(c, 'DRY: no difference', 540, 1560, size=40, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'whoosh'), (t0 + 0.4 + 6 / 2.2, 'ding'), (t1 + 0.2, 'whoosh'), (t1 + 0.5, 'pop')]

# ---------- 7: Wild part: still debated ----------
def card(c, x, y, txt, sub, hi, k, rot):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    r = skia.Rect(-170, -120, 170, 120)
    c.drawRoundRect(r.makeOffset(0, 10), 24, 24, P(color=col('#000000', 70), blur=10))
    c.drawRoundRect(r, 24, 24, P(color=col('#ffffff')))
    text_block(c, txt, 0, -40, size=40, fill=NAVY, hi=NAVY, stroke='#ffffff')
    text_block(c, sub, 0, 40, size=58, fill=hi, hi=hi, stroke='#ffffff')
    c.restore()

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0b1430', '#1b2a4a')
    tilt = 8 * math.sin(t * 1.6) * prog(t, t0 + 1.0, 0.6)
    c.save(); c.translate(540, 1050)
    c.drawLine(0, 0, 0, 430, P(color=col('#c9d3e2'), stroke=16))
    c.drawRoundRect(skia.Rect(-120, 420, 120, 460), 16, 16, P(color=col('#c9d3e2')))
    c.rotate(tilt)
    c.drawLine(-330, 0, 330, 0, P(color=col('#c9d3e2'), stroke=14))
    c.drawCircle(0, 0, 22, P(color=col('#ffd23f')))
    c.restore()
    a = math.radians(tilt)
    lx, ly = 540 - 330 * math.cos(a), 1050 - 330 * math.sin(a)
    rx, ry = 540 + 330 * math.cos(a), 1050 + 330 * math.sin(a)
    for (x, y) in ((lx, ly), (rx, ry)): c.drawLine(x, y, x, y + 110, P(color=col('#c9d3e2'), stroke=5))
    card(c, lx, ly + 210, 'one study', 'GRIP +', '#2f9a5a', ease_back(prog(t, t0 + 0.9, 0.4)), -3)
    card(c, rx, ry + 210, 'later study', 'NO gain', HOT, ease_back(prog(t, t0 + 1.6, 0.4)), 3)
    if t > t1:
        k = ease_back(prog(t, t1 + 0.3, 0.5))
        text_block(c, '?', 540, 800, size=int(200 * max(k, 0.01)), fill='#ffd23f', hi='#ffd23f', stroke='#0b1430')

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.9, 'pop'), (t0 + 1.6, 'pop'), (t1 + 0.3, 'sparkle')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bath_bg(c, t)
    finger_pad(c, 540, 930 + 10 * math.sin(t * 1.5), 1.05, wrinkle=1.0, wet=1.0)
    water_body(c, 1380, t + 0.7, amp=8, a=215)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'NERVES, not soggy skin', 540, 700, size=42, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how CATS land', 540, 820, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do our fingers wrinkle in water?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do your fingers wrinkle in the bath?', 'Why do fingers WRINKLE?'),
            ("It's not the water soaking in. It's your nerves.", "It's your NERVES")], tail=0.7),
        dict(name='sponge', draw=s2, sfx_fn=s2_sfx, lines=[
            ('For a long time, people thought skin just soaked up water, like a sponge.', 'Like a SPONGE?'),
            ("But that's not the whole story.", 'Not the WHOLE story')], tail=0.6),
        dict(name='clue', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Doctors noticed something odd: if the nerve to a finger is cut, that finger stays smooth.', 'Cut NERVE = no wrinkles'),
            ('So your body does it on purpose.', 'Your body does it on PURPOSE')], tail=0.7),
        dict(name='vessels', draw=s4, sfx_fn=s4_sfx, lines=[
            ('After a few minutes in water, nerves tell tiny blood vessels to tighten.', 'Blood vessels TIGHTEN'),
            ('The fingertip loses a little volume, and the skin buckles into ridges.', 'The skin BUCKLES')], tail=0.8),
        dict(name='treads', draw=s5, sfx_fn=s5_sfx, lines=[
            ('One idea: the wrinkles work like tire treads.', 'Like TIRE treads'),
            ('The grooves channel water away, for a better grip on wet things.', 'Better WET grip')], tail=0.8),
        dict(name='marbles', draw=s6, sfx_fn=s6_sfx, lines=[
            ('In one study, people with wrinkled fingers moved wet marbles faster.', 'WRINKLED fingers = faster'),
            ('With dry marbles, there was no difference.', 'DRY marbles: no difference')], tail=1.2),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: a later study found no grip boost at all.", 'Later study: NO boost'),
            ("Your body does it every time, and we still don't know exactly why.", "We still don't know WHY")], tail=1.0),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So wrinkly fingers are your nerves at work, not soggy skin.', 'NERVES at work'),
            ('Next: how cats land on their feet.', 'Next: CATS landing'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
