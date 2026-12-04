"""Episode 78 (EN, general audience): How do batteries store energy?
Facts checked (US Dept. of Energy, "How Lithium-ion Batteries Work" (energy.gov); Argonne National Laboratory,
"Science 101: Batteries" (anl.gov); UL Research Institutes, "What are lithium-ion batteries?"):
- A lithium-ion cell has an anode (usually graphite), a cathode (a lithium metal oxide), an electrolyte that lets
  lithium ions move, and a separator that blocks electrons (and keeps the electrodes apart).
- Charging: the charger pushes lithium ions from the cathode through the electrolyte/separator into the graphite
  anode (stored between the graphite layers); energy is stored chemically.
- Discharging: the ions move back to the cathode; the electrons released cannot pass the separator, so they flow
  through the external circuit (the device) - that flow is the current that powers it.
- A battery stores chemical energy, not 'electricity' as such. Empty = the ions are back in the cathode.
- Full vs empty weigh the same for all practical purposes: no material enters or leaves the sealed cell; the stored
  energy's mass equivalent (E/c^2) is far below anything measurable on a scale.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#eef5ff', '#ffffff')

def wire(c, pts, alpha=255):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, P(color=col(NAVY, alpha), stroke=16))
    c.drawPath(p, P(color=col('#ff9f43', alpha), stroke=8))

def circuit_pts(term, top=780, bulb=(540, 720)):
    nx, ny = term['neg']; px, py = term['pos']
    return [(px, py), (px, top), (bulb[0] + 60, top)], [(bulb[0] - 60, top), (nx, top), (nx, ny)]

def electrons_on(c, pts, t, speed=0.35, n=6, alpha=255):
    for i in range(n):
        u = (t * speed + i / n) % 1.0
        ex, ey, _ = poly_at(pts, u)
        electron_dot(c, ex, ey, 18, alpha=alpha, glow=0.6)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    open_k = ease_in_out(prog(t, t1 + 0.2, 0.9))
    lv = lerp(0.82, 0.78, prog(t, 0, 6))
    if open_k < 1:
        phone_plain(c, 540, 1150, 0.92 * (1 - 0.35 * open_k), level=lv, alpha=int(255 * (1 - open_k)), t=t)
    if open_k > 0:
        battery_cell(c, 540, 1180, 1.0 * (0.6 + 0.4 * ease_back(open_k)), t, charge=1.0, alpha=int(255 * open_k))
    label_pill(c, 'no ELECTRICITY inside', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 2: Inside the cell ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    side = 'anode' if t0 + 0.6 < t < t0 + 2.6 else ('cathode' if t0 + 2.6 <= t < t1 else None)
    battery_cell(c, 540, 1180, 1.05, t, charge=1.0, glow_side=side, sep_hi=prog(t, t1, 0.4))
    label_pill(c, 'GRAPHITE', 340, 1520, size=38, k=ease_back(prog(t, t0 + 0.6, 0.35)), fill=NAVY, hi=NAVY)
    label_pill(c, 'METAL oxide', 760, 1520, size=38, k=ease_back(prog(t, t0 + 2.6, 0.35)), fill=NAVY, hi=HOT)
    label_pill(c, 'SEPARATOR', 540, 1630, size=38, k=ease_back(prog(t, t1 + 0.2, 0.35)), fill=NAVY, hi=SKYB)
    if t > t1:
        arrow(c, 540, 1585, 540, 1440, colr=NAVY, w=10, alpha=int(255 * prog(t, t1 + 0.3, 0.3)))

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 2.6, 'pop'), (t1 + 0.2, 'click')]

# ---------- 3: Charging = pushing uphill ----------
def hill_ball(c, x, y, s, k, t, alpha=255):
    """Slope from bottom-left to top-right; ball rolls up with k."""
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-260, 120); p.cubicTo(-120, 120, 60, -140, 260, -140); p.lineTo(260, 160); p.lineTo(-260, 160); p.close()
    c.drawPath(p, lin(c, (0, -140, 0, 160), [col('#8fd48a', a), col('#56b83a', a)]))
    m = skia.PathMeasure(); pth = skia.Path(); pth.moveTo(-230, 120); pth.cubicTo(-110, 120, 60, -140, 230, -140)
    m = skia.PathMeasure(pth, False); L = m.getLength()
    pos, tan = m.getPosTan(L * clamp(k))
    ion(c, pos.x(), pos.y() - 34, 34, sign=1, alpha=a, colr=LI_ION)
    c.restore()

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    ch = ease_in_out(prog(t, t0 + 0.8, 4.5))
    battery_cell(c, 540, 1000, 0.82, t, charge=ch)
    plug_k = ease_back(prog(t, t0 + 0.3, 0.4))
    if plug_k > 0:
        label_pill(c, 'CHARGING', 540, 690, size=46, k=plug_k, fill=NAVY, hi=GOLD)
    for i in range(3):
        u = (t * 0.8 + i / 3) % 1
        if t0 + 0.8 < t < t0 + 5.3:
            arrow(c, lerp(660, 420, u), 1000, lerp(660, 420, u) - 60, 1000, colr=HOT, w=12, alpha=int(230 * math.sin(u * math.pi)))
    if t > t1:
        hk = prog(t, t1, 0.4)
        hill_ball(c, 540, 1470, 0.8, ease_in_out(prog(t, t1 + 0.6, 3.0)), t, alpha=int(255 * hk))
        label_pill(c, 'pushed UPHILL', 760, 1660, size=38, k=ease_back(prog(t, t1 + 1.6, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 0.8, 'whoosh'), (t1, 'pop'), (t1 + 0.6, 'whoosh'), (t1 + 1.6, 'pop')]

# ---------- 4: AHA – electrons take the long way ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    dis = ease_in_out(prog(t, t1 + 0.4, 3.6))
    term = battery_cell(c, 540, 1240, 0.88, t, charge=1 - 0.75 * dis, sep_hi=prog(t, t0 + 1.8, 0.4) * (1 - prog(t, t1, 0.5)))
    on = prog(t, t1 + 0.6, 0.5)
    a_w = int(255 * prog(t, t0 + 0.3, 0.5))
    right, left = circuit_pts(term, top=886, bulb=(540, 800))
    if a_w > 0:
        wire(c, right, a_w); wire(c, left, a_w)
        light_bulb(c, 540, 800, 0.74, on=on, alpha=a_w)
    if t0 + 1.8 < t < t1:
        cx_, cy_ = 540, 1240
        k = ease_back(prog(t, t0 + 2.0, 0.4))
        electron_dot(c, cx_ - 80, cy_ - 40, 20, glow=0.5)
        if k > 0:
            for sgn in (-1, 1):
                c.drawLine(cx_ - 40 * k, cy_ - 40 - sgn * 40 * k, cx_ + 40 * k, cy_ - 40 + sgn * 40 * k, P(color=col(HOT), stroke=16))
    if t > t1 + 0.3:
        # electrons leave the negative terminal, go over the top through the bulb to the positive side
        path = [left[2], left[1], left[0], right[2], right[1], right[0]]
        electrons_on(c, path, t, speed=0.32, n=7, alpha=int(255 * prog(t, t1 + 0.3, 0.4)))
        label_pill(c, 'the LONG way', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    else:
        label_pill(c, 'electrons BLOCKED', 540, 690, size=44, k=ease_back(prog(t, t0 + 2.0, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 2.0, 'boing'), (t1 + 0.4, 'whoosh'), (t1 + 0.7, 'ding')]

# ---------- 5: Empty ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    dis = ease_in_out(prog(t, t0, 3.5))
    ch = lerp(0.25, 0.0, dis)
    if t > t1:
        ch = ease_in_out(prog(t, t1 + 0.6, 3.5))
    battery_cell(c, 540, 1050, 0.82, t, charge=ch)
    lv = 0.25 * (1 - dis) if t < t1 else ch
    phone_plain(c, 540, 1500, 0.32, level=lv, t=t, charging=1.0 if t > t1 + 0.3 else 0.0)
    if t < t1:
        label_pill(c, 'ions back HOME', 540, 690, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=HOT)
    else:
        label_pill(c, 'uphill AGAIN', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.3, 'click'), (t1 + 0.4, 'pop'), (t1 + 0.6, 'whoosh')]

# ---------- 6: Wild part – same weight ----------
def scale_balance(c, x, y, s, tilt, alpha=255):
    a = int(alpha); c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect(-20, -10, 20, 300), 10, 10, P(color=col(NAVY, a)))
    c.drawRoundRect(skia.Rect(-160, 290, 160, 330), 20, 20, P(color=col(NAVY, a)))
    c.save(); c.rotate(tilt)
    c.drawRoundRect(skia.Rect(-380, -14, 380, 14), 14, 14, P(color=col('#3a4a6e', a)))
    for sx in (-1, 1):
        c.drawLine(sx * 360, 0, sx * 360 - 80, 160, P(color=col('#7d8aa3', a), stroke=5))
        c.drawLine(sx * 360, 0, sx * 360 + 80, 160, P(color=col('#7d8aa3', a), stroke=5))
    c.restore()
    c.drawCircle(0, 0, 26, P(color=col(GOLD, a)))
    c.restore()

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    wob = math.sin(t * 3.0) * 6 * (1 - prog(t, t0 + 1.0, 2.5))
    scale_balance(c, 540, 1200, 1.0, wob, alpha=255)
    for sx, lv in ((-1, 1.0), (1, 0.0)):
        ang = math.radians(wob)
        px = 540 + sx * 360 * math.cos(ang); py = 1200 + sx * 360 * math.sin(ang) + 160
        c.drawRoundRect(skia.Rect(px - 120, py - 8, px + 120, py + 12), 8, 8, P(color=col('#7d8aa3')))
        phone_plain(c, px, py - 170, 0.4, level=lv, t=t)
    label_pill(c, 'SAME weight', 540, 690, size=46, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'atoms just MOVE', 540, 1680, size=40, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (0.4, 'pop'), (t0 + 2.2, 'pop'), (t1 + 0.6, 'pop')]

# ---------- 7: Outro ----------
def s7(c, t, D, cues):
    bg(c)
    ch = 0.5 + 0.5 * math.sin(t * 0.9)
    battery_cell(c, 540, 1160, 0.72, t, charge=ch)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'ions rolling DOWNHILL', 540, 690, size=42, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why we SNEEZE', 540, 810, size=40, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1600)

def s7_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do batteries store energy?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How does a battery store energy?', 'How do BATTERIES work?'),
            ("Surprise: there's no electricity sitting inside it.", 'No ELECTRICITY inside')], tail=0.6),
        dict(name='inside', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A phone battery has two sides: graphite on one, a metal oxide on the other.', 'GRAPHITE and metal oxide'),
            ('In between sits a thin wall, the separator.', 'A thin SEPARATOR')], tail=0.6),
        dict(name='charging', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Charging pushes lithium ions across, into the graphite.', 'Ions pushed INTO graphite'),
            ("It's like rolling a ball uphill. The energy is stored in where the ions sit.", 'Like a ball pushed UPHILL')], tail=0.6),
        dict(name='longway', draw=s4, sfx_fn=s4_sfx, lines=[
            ('When you use your phone, the ions roll back. But their electrons cannot pass the separator.', 'Electrons are BLOCKED'),
            ('So the electrons take the long way, through your phone. That flow is the current.', 'They take the LONG way')], tail=0.8),
        dict(name='empty', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Once the ions are all back home, the battery is empty.', 'Ions back HOME = empty'),
            ('Plug it in, and they get pushed uphill again.', 'Pushed uphill AGAIN')], tail=0.6),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: a full battery and an empty one weigh the same.", 'Full or empty: SAME weight'),
            ('Nothing gets added. The same atoms just move from one side to the other.', 'The atoms just MOVE')], tail=0.8),
        dict(name='outro', draw=s7, sfx_fn=s7_sfx, lines=[
            ('So a charged battery is ions waiting to roll back downhill.', 'Ions waiting to roll DOWNHILL'),
            ('Next: why we sneeze.', 'Next: why we SNEEZE'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
