"""Episode 88 (EN, general audience): Why is glass see-through?
Facts checked (Penn State MATSE 81 "Why is glass transparent?"; HowStuffWorks "What makes glass transparent?";
Scientific American "What determines whether a substance is transparent?"; Corning / Glass Alliance notes on window
glass and UV):
- Glass is made mostly from silica sand (quartz). A heap of sand looks white/opaque because its many grain surfaces
  reflect and scatter light; melted and cooled into one smooth solid, there are no inner surfaces to scatter it.
- Light comes in packets (photons) of energy. A material absorbs a photon only if the photon can lift an electron to
  an allowed higher energy level. In glass the gap is larger than the energy of visible-light photons, so visible
  light is not absorbed and passes through.
- In opaque materials such as wood, molecules absorb visible light (and scatter it), so it doesn't get through.
- Ultraviolet photons carry more energy; ordinary window glass absorbs nearly all UVB (the main cause of sunburn),
  though a good part of UVA still passes.
- The edge of a window pane looks green: small amounts of iron in ordinary soda-lime glass absorb some red light.

Treatment:
1. Candidates: (a) a myth -> truth "it's made of sand, and sand isn't clear"; (b) a race of light packets through
   glass vs wood; (c) a staircase that's too tall to climb. Chosen: (a) as the hook (a real paradox), then (c) as
   the core image, (b) for the comparison scene.
2. Arc: sand turns into a clear pane (setup / paradox) -> grains scatter, melted glass doesn't -> packets lift
   electrons -> in glass the step is too tall, light flies through (turn / aha) -> wood soaks it up -> green edge ->
   UV is strong enough and gets stopped -> outro: the same pane, now explained (bookend).
3. Benchmark: minutephysics whiteboard explanations of photons and energy levels - learn the one-diagram-per-idea
   rhythm; don't take their hand-drawn look or wording.
4. Signature shot: packets of every colour bounce off the tall step, pass through the pane and merge into one
   white sunbeam on the other side (scene 4, signature=True).
5. Camera plan: s1 pull (from the pane to the whole frame), s2 push, s3 tilt (look down the step), s4 punch (aha),
   s5 pan (glass vs wood side by side), s6 push (to the green edge), s7 still (held beat before the UV stop), s8 pull.
6. Not yesterday's film: ep_087 opened on a dolphin at the sea surface; this opens on a heap of sand.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
UV = '#9b5cff'
RAINBOW = ['#ff4d5e', '#ffa53d', '#ffe14d', '#4fd66b', '#3d8bff', '#7a5cff']

def bg(c):
    sky(c, '#eaf6fb', '#ffffff')

def view(c, x0, y0, x1, y1, t):
    """Sunny outside view seen through a window."""
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1), doAntiAlias=True)
    c.drawRect(skia.Rect(x0, y0, x1, y1), lin(c, (0, y0, 0, y1), [col('#7cc8ff'), col('#d6f0ff')]))
    c.drawCircle(x1 - 140, y0 + 140, 60, P(color=col(GOLD))); c.drawCircle(x1 - 140, y0 + 140, 110, rad(x1 - 140, y0 + 140, 110, [col('#fff3b0', 160), col('#fff3b0', 0)]))
    cloud(c, x0 + 170 + 20 * math.sin(t * 0.4), y0 + 160, 0.55)
    hp = skia.Path(); hp.moveTo(x0, y1 - 120); hp.cubicTo(x0 + 200, y1 - 200, x0 + 400, y1 - 110, x1, y1 - 170); hp.lineTo(x1, y1); hp.lineTo(x0, y1); hp.close()
    c.drawPath(hp, lin(c, (0, y1 - 200, 0, y1), [col('#7ed957'), col('#4fae3a')]))
    c.restore()

def packet(c, x, y, colr, L=210, amp=30, wl=62, t=0.0, alpha=255):
    wave_line(c, x - L, y, x, y, amp, wl, phase=-t * 12, colr=colr, w=11, k=1.0, alpha=alpha)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    m = ease_in_out(prog(t, t1 + 0.2, 1.2))
    x0, y0, x1, y1 = 230, 860, 850, 1460
    if m > 0:
        view(c, x0, y0, x1, y1, t)
        glass_pane(c, x0, y0, x1, y1, alpha=255 * m, shine=prog(t, t1 + 0.6, 2.0))
    if m < 1:
        sand_pile(c, 540, 1500, lerp(760, 520, m), lerp(560, 200, m), alpha=255 * (1 - m))
    if t > t1:
        label_pill(c, 'made of SAND', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.5, 'pop'), (t1 + 1.4, 'sparkle')]

# ---------- 2: Grains scatter, smooth glass doesn't ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    melt = ease_in_out(prog(t, t1 + 0.3, 1.2))
    box = skia.Rect(180, 900, 900, 1480)
    rnd = random.Random(7)
    grains = [(rnd.uniform(220, 860), rnd.uniform(940, 1440), rnd.uniform(34, 56)) for _ in range(34)]
    # smooth glass slab fades in
    if melt > 0:
        c.drawRoundRect(box, 30, 30, P(color=col('#bfe8ff', int(120 * melt))))
        c.drawRoundRect(box, 30, 30, P(color=col('#7cc7e8', int(255 * melt)), stroke=6))
    for i, (gx, gy, gr) in enumerate(grains):
        if melt >= 1: break
        a = int(255 * (1 - melt))
        p = skia.Path()
        for j in range(6):
            an = j * math.pi / 3 + i
            (p.moveTo if j == 0 else p.lineTo)(gx + math.cos(an) * gr, gy + math.sin(an) * gr * 0.8)
        p.close()
        c.drawPath(p, lin(c, (0, gy - gr, 0, gy + gr), [col('#fff4dc', a), col('#e1c38c', a)]))
        c.drawPath(p, P(color=col('#b8945a', a), stroke=3))
    # light rays
    rk = ease_out(prog(t, t0 + 0.6, 0.8))
    if rk > 0 and melt < 1:
        a = 255 * (1 - melt)
        light_ray(c, 0, 1180, 330, 1180, GOLD, k=rk, w=12, alpha=a)
        for j, ang in enumerate([-140, -60, 30, 110, 170]):
            k2 = ease_out(prog(t, t0 + 1.2 + j * 0.1, 0.6))
            light_ray(c, 330, 1180, 330 + math.cos(math.radians(ang)) * 240, 1180 + math.sin(math.radians(ang)) * 240, GOLD, k=k2, w=9, alpha=a, fade=0.6)
    if melt > 0:
        light_ray(c, 0, 1180, 1080, 1180, GOLD, k=ease_out(prog(t, t1 + 1.3, 0.8)), w=12)
    label_pill(c, 'edges SCATTER light', 540, 690, size=44, k=ease_back(prog(t, t0 + 1.2, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'melted: NO edges', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'whoosh'), (t1 + 1.3, 'sparkle')]

# ---------- 3: Packets lift electrons ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    # a packet flies in
    if t < t1:
        for i in range(3):
            x = 250 + (t - t0 - 0.3) * 420 - i * 380
            if 0 < x < 1300: packet(c, x, 1180, RAINBOW[i * 2], t=t)
        label_pill(c, 'light = PACKETS', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=GOLD)
    else:
        u = t - t1
        hit = 1.0
        x = min(380 + 0, 60 + u * 420)
        up = ease_back(prog(u, hit, 0.5))
        energy_steps(c, 540, 1460, 320, 240, lvl=up, e_glow=0.6 * up, step_col=NAVY, lw=14)
        if u < hit:
            packet(c, 60 + u * 420, 1420, '#4fd66b', t=t)
        else:
            fl = 1 - prog(u, hit, 0.3)
            if fl > 0: c.drawCircle(540, 1420, 60 * (1 + (1 - fl)), P(color=col('#4fd66b', int(160 * fl)), blur=10))
        if u > hit + 0.4:
            label_pill(c, 'ABSORBED', 760, 1200, size=38, k=ease_back(prog(u, hit + 0.4, 0.4)), fill=NAVY, hi=HOT)
        label_pill(c, 'lift an ELECTRON', 540, 690, size=46, k=ease_back(prog(u, 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'whoosh'), (t0 + 0.4, 'pop'), (t1 + 0.2, 'pop'), (t1 + 1.0, 'boing'), (t1 + 1.4, 'pop')]

# ---------- 4: AHA - the step is too tall (signature) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    gx0, gx1 = 640, 760
    # glass slab, side view
    c.drawRect(skia.Rect(gx0, 820, gx1, 1560), P(color=col('#bfe8ff', 120)))
    c.drawRect(skia.Rect(gx0, 820, gx1, 1560), P(color=col('#7cc7e8'), stroke=6))
    # tall step diagram on the left
    hop = 0.18 * max(0, math.sin(math.pi * clamp((t - t0 - 1.4) / 0.5)))
    energy_steps(c, 300, 1470, 260, 560, lvl=hop, step_col=NAVY, lw=14)
    hk = ease_back(prog(t, t0 + 0.6, 0.4))
    if hk > 0:
        arrow(c, 470, 1420, 470, lerp(1420, 940, ease_out(prog(t, t0 + 0.6, 0.6))), colr=HOT, w=10, head=hk)
    # packets: first one bounces off the step and flies on through the glass
    for i, colr in enumerate(RAINBOW):
        st = t0 + 1.0 + (i * 0.35 if t < t1 else i * 0.35)
        x = (t - st) * 520
        if x <= 0: continue
        y = 1300 - i * 70 if x > 600 else lerp(1420, 1300 - i * 70, clamp((x - 300) / 300))
        if x < 1300: packet(c, x, y, colr, t=t, L=180, amp=26)
    if t > t1 + 0.6:   # then a steady stream of every colour flows straight through the pane
        for i, colr in enumerate(RAINBOW):
            x = ((t - t1 - 0.6) * 520 + i * 210) % 1400 - 100
            packet(c, x, 1300 - i * 70, colr, t=t, L=180, amp=26, alpha=255 * ease_out(prog(t, t1 + 0.6, 0.5)))
    # merge into a white beam on the right
    bk = ease_out(prog(t, t1 + 0.4, 1.0))
    if bk > 0:
        c.drawRect(skia.Rect(gx1, 1010, 1080, 1320), lin(c, (gx1, 0, 1080, 0), [col('#ffffff', int(200 * bk)), col('#fff7c2', int(120 * bk))], vertical=False))
        c.drawRect(skia.Rect(gx1, 1010, 1080, 1320), P(color=col(GOLD, int(120 * bk)), blur=30))
    label_pill(c, 'step too TALL', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'light goes THROUGH', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.4, 'boing'), (t1 + 0.2, 'pop'), (t1 + 1.0, 'ding')]

# ---------- 5: Glass vs wood ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    for side, (x, is_glass) in enumerate(((300, True), (780, False))):
        if is_glass:
            c.drawRect(skia.Rect(x - 60, 950, x + 60, 1500), P(color=col('#bfe8ff', 120)))
            c.drawRect(skia.Rect(x - 60, 950, x + 60, 1500), P(color=col('#7cc7e8'), stroke=6))
        else:
            wood_block(c, x, 1225, 140, 550)
        k = ease_back(prog(t, t0 + 0.3 + side * 0.4, 0.4))
        if k > 0: label_pill(c, 'GLASS' if is_glass else 'WOOD', x, 1590, size=40, k=k, fill=NAVY, hi=SKYB if is_glass else '#a86a35')
    for i in range(4):
        st = t0 + 0.6 + i * 0.5
        x = ((t - st) * 380) % 700 if t > st else -1
        y = 1050 + i * 120
        if x > 0:
            packet(c, 80 + x, y, RAINBOW[i], t=t, L=150, amp=22)       # passes the glass
        st2 = t1 + i * 0.4
        x2 = (t - st2) * 380 if t > st2 else -1
        if 0 < x2 < 180:
            packet(c, 520 + x2, y, RAINBOW[i + 1], t=t, L=150, amp=22)   # stops in the wood
        elif x2 >= 180:
            fl = 1 - prog(x2, 180, 120)
            if fl > 0: c.drawCircle(712, y, 30, P(color=col(RAINBOW[i + 1], int(170 * fl)), blur=10))
    label_pill(c, 'glass lets it PASS', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'wood SOAKS it up', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi='#a86a35')

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 0.7, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.5, 'click')]

# ---------- 6: The green edge ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    turn = ease_in_out(prog(t, t0 + 0.3, 1.2))
    # pane turning from face-on to almost edge-on (perspective)
    fw = lerp(560, 150, turn); ex = 60 + 40 * turn
    x0 = 540 - fw / 2 - ex / 2
    face = skia.Path(); face.moveTo(x0, 880); face.lineTo(x0 + fw, 880 + 40 * turn); face.lineTo(x0 + fw, 1500 - 40 * turn); face.lineTo(x0, 1500); face.close()
    c.drawPath(face, P(color=col('#bfe8ff', 90))); c.drawPath(face, P(color=col('#7cc7e8'), stroke=5))
    edge = skia.Path(); edge.moveTo(x0 + fw, 880 + 40 * turn); edge.lineTo(x0 + fw + ex, 880 + 40 * turn + 10); edge.lineTo(x0 + fw + ex, 1500 - 40 * turn - 10); edge.lineTo(x0 + fw, 1500 - 40 * turn); edge.close()
    c.drawPath(edge, lin(c, (x0 + fw, 0, x0 + fw + ex, 0), [col('#3fae7a'), col('#1f7a56')], vertical=False))
    c.drawPath(edge, P(color=col('#1b5a40'), stroke=4))
    if t > t1:
        rnd = random.Random(9)
        for i in range(16):
            ik = ease_back(prog(t, t1 + 0.3 + i * 0.05, 0.3))
            if ik > 0:
                c.drawCircle(x0 + fw + ex / 2 + rnd.uniform(-14, 14), rnd.uniform(940, 1440), 9 * ik, P(color=col('#b5562a')))
        light_ray(c, 980, 1000, x0 + fw + ex + 10, 1000, '#ff4d5e', k=ease_out(prog(t, t1 + 0.8, 0.6)), w=10, fade=0.0)
    label_pill(c, 'the EDGE is green', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.2, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi='#2f9a6a')
    if t > t1:
        label_pill(c, 'a little IRON', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi='#b5562a')

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'sparkle'), (t1 + 0.8, 'whoosh')]

# ---------- 7: Wild part - UV is strong enough ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    gx0, gx1 = 640, 760
    c.drawRect(skia.Rect(gx0, 820, gx1, 1560), P(color=col('#bfe8ff', 120)))
    c.drawRect(skia.Rect(gx0, 820, gx1, 1560), P(color=col('#7cc7e8'), stroke=6))
    ts = t0 + 1.6
    up = ease_back(prog(t, ts, 0.5))
    energy_steps(c, 300, 1470, 260, 560, lvl=up, e_glow=0.7 * up, step_col=NAVY, lw=14)
    if t < ts:
        x = lerp(-60, 300, prog(t, t0 + 0.4, ts - t0 - 0.4))
        packet(c, x, 1420, UV, t=t * 1.5, L=230, amp=40, wl=34)
    else:
        fl = 1 - prog(t, ts, 0.4)
        if fl > 0: c.drawCircle(300, 1420, 70 * (2 - fl), P(color=col(UV, int(180 * fl)), blur=12))
    if t > t1:
        # UV coming at the window from the right side stops at the pane
        x = lerp(1180, gx1 + 10, ease_out(prog(t, t1 + 0.2, 0.9)))
        wave_line(c, x, 1100, x + 230, 1100, 40, 34, phase=t * 18, colr=UV, w=11, k=1.0)
        if prog(t, t1 + 1.1, 0.3) > 0:
            c.drawRect(skia.Rect(gx1 - 8, 1040, gx1 + 4, 1160), P(color=col(UV, int(200 * ease_out(prog(t, t1 + 1.1, 0.3)))), blur=8))
    label_pill(c, 'UV packets are BIGGER', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=UV)
    if t > t1:
        label_pill(c, 'glass BLOCKS most UV', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=UV)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.6, 'boing'), (t1 + 0.2, 'whoosh'), (t1 + 1.1, 'click')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c)
    x0, y0, x1, y1 = 230, 880, 850, 1420
    view(c, x0, y0, x1, y1, t)
    glass_pane(c, x0, y0, x1, y1, shine=0.4 + 0.1 * math.sin(t * 0.8))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'step too TALL for light', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: CAMELS', 540, 810, size=40, k=kk, fill=NAVY, hi='#c98d4f')
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why is glass see-through?',
    music=False, faces=False, ambience=None,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.18, focus=(540, 700)), lines=[
            ('Why is glass see-through at all?', 'Why is GLASS see-through?'),
            ("It's made from sand, and sand definitely isn't.", "It's made of SAND")], tail=0.8),
        dict(name='grains', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.05), lines=[
            ('Sand is a heap of tiny grains, and every edge bounces light around.', 'Edges SCATTER light'),
            ('Melt it and let it cool, and you get one smooth solid with no edges inside.', 'Melted: NO edges')], tail=0.6),
        dict(name='packets', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='tilt', amount=0.07), lines=[
            ('Light travels in tiny packets of energy.', 'Light comes in PACKETS'),
            ('To be absorbed, a packet has to lift an electron up a step.', 'It must lift an ELECTRON')], tail=0.8),
        dict(name='aha', draw=s4, sfx_fn=s4_sfx, signature=True, cam=dict(kind='punch', amount=0.1, start=4.4, dur=0.5), lines=[
            ("In glass, that step is too tall for visible light.", 'The step is too TALL'),
            ("So the light can't be absorbed. It passes straight through.", 'Light goes straight THROUGH')], tail=1.0),
        dict(name='wood', draw=s5, sfx_fn=s5_sfx, cam=dict(kind='pan', amount=0.08), lines=[
            ('Glass lets those packets pass.', 'Glass lets it PASS'),
            ('In wood, the molecules take the energy, so the light gets soaked up.', 'Wood SOAKS it up')], tail=0.6),
        dict(name='edge', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='push', amount=0.06, focus=(600, 700)), lines=[
            ('Look at the edge of a window pane. It looks green.', 'The EDGE looks green'),
            ('A little iron in the glass soaks up some red light.', 'A little IRON inside')], tail=0.6),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='still'), lines=[
            ("Here's the wild part: ultraviolet packets are bigger. They can climb the step.", 'UV can CLIMB the step'),
            ('So window glass blocks most of the UV that causes sunburn.', 'Glass BLOCKS most UV')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.12, focus=(540, 700)), lines=[
            ("Glass is clear because visible light can't climb its step.", 'Light slips RIGHT through'),
            ('Next: how camels survive without water.', 'Next: CAMELS without water'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
