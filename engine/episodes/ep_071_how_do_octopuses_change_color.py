"""Episode 71 (EN, general audience): How do octopuses change color?
Facts checked (Smithsonian Ocean "How Octopuses and Squids Change Color"; Live Science "How do octopuses change
color?"; National Geographic "reasons octopuses change shape and color"; Ramirez & Oakley 2015, J. Exp. Biol.
"Eye-independent, light-activated chromatophore expansion in the skin of Octopus bimaculoides"):
- Octopuses can change colour in a fraction of a second; most cephalopods have one type of photoreceptor and are
  thought to be colour-blind.
- Chromatophores: elastic sacs of pigment (red, yellow, brown, black) in the skin, ringed by radial muscles. The muscles
  contract and stretch the sac wide so the colour shows; when they relax the sac shrinks to a tiny dot.
- The muscles are controlled directly by nerves from the brain, which is why the change is so fast.
- Deeper layers: iridophores reflect light (iridescent blues/greens), leucophores scatter all light (white).
- Papillae: octopuses can raise bumps and spikes in the skin to change texture (rock, algae).
- Octopus skin contains opsins (light-sensitive proteins also used in eyes); in O. bimaculoides the skin's
  chromatophores expand in response to light even when cut off from the brain/eyes.
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
PIG = ['#d23c2a', '#f2b51f', '#8a4a22', '#2a1a14']
OCTO = '#d9673f'

def reef(c, t):
    underwater(c, t, floor=1680)

def skin_bg(c):
    c.drawRect(skia.Rect(0, 0, W, H), lin(c, (0, 0, 0, H), [col('#f8e6dc'), col('#efcfc0')]))

def field(c, t, opens, n_cols=6, n_rows=7, x0=110, y0=690, dx=172, dy=150, r=52, muscles=False):
    for j in range(n_rows):
        for i in range(n_cols):
            x = x0 + i * dx + (dx / 2 if j % 2 else 0); y = y0 + j * dy
            if x > W - 60: continue
            k = (i * 7 + j * 3) % 4
            chromatophore(c, x, y, r, opens(i, j, x, y), PIG[k], t, seed=i * 11 + j, muscles=muscles)

# ---------- 1: Hook – rapid flashes ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    reef(c, t)
    ph = t * 1.6
    seq = [('#d23c2a', 0.0, 0.0), ('#d9673f', 0.0, 0.9), ('#d9673f', 1.0, 0.0), ('#8a5a3a', 0.6, 0.0)]
    i0 = int(ph) % 4; i1 = (i0 + 1) % 4; f = ease_in_out(clamp((ph % 1) * 4))
    a0, a1 = seq[i0], seq[i1]
    colr = mix_hx(a0[0], a1[0], f); mot = lerp(a0[1], a1[1], f); pale = lerp(a0[2], a1[2], f)
    octopus(c, 540, 1080, 0.95, t, colr=colr, mottle=mot, pale=pale)
    if t > t1:
        label_pill(c, 'COLOR-BLIND?', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (0.7, 'sparkle'), (t1 + 0.4, 'pop')]

# ---------- 2: Skin full of colour sacs ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    skin_bg(c)
    z = ease_in_out(prog(t, 0.0, 1.2))
    def op(i, j, x, y):
        return 0.35 + 0.25 * math.sin(t * 1.3 + i * 0.9 + j * 0.7)
    c.save(); c.translate(540, 1100); c.scale(lerp(0.6, 1.0, z), lerp(0.6, 1.0, z)); c.translate(-540, -1100)
    field(c, t, op)
    c.restore()
    label_pill(c, 'CHROMATOPHORES', 540, 700 - 40, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        for k, (lab, x) in enumerate([('red', 200), ('yellow', 420), ('brown', 660), ('black', 880)]):
            label_pill(c, lab, x, 1560, size=36, k=ease_back(prog(t, t1 + 0.3 + k * 0.35, 0.35)), fill=PIG[k] if k != 1 else '#b07a00', hi=PIG[k] if k != 1 else '#b07a00')

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop')] + [(t1 + 0.3 + k * 0.35, 'click') for k in range(4)]

# ---------- 3: Muscles stretch one sac ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    skin_bg(c)
    if t < t1:
        op = ease_in_out(prog(t, t0 + 1.0, 1.4))
    else:
        op = 1 - ease_in_out(prog(t, t1 + 0.3, 1.2))
    chromatophore(c, 540, 1120, 250, op, '#d23c2a', t, seed=3)
    label_pill(c, 'MUSCLES pull', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'relax = a DOT', 540, 1560, size=44, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'pop'), (t0 + 1.0, 'whoosh'), (t1 + 0.3, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 4: Wired to the brain – like pixels (AHA) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    skin_bg(c)
    def op(i, j, x, y):
        if t < t1:
            front = (t - t0 - 0.5) * 500
            return 0.15 + 0.85 * clamp((front - (x - 100)) / 160)
        # stripes pattern sweeping
        s_ = math.sin((y * 0.02) - (t - t1) * 4)
        return 0.12 + 0.88 * clamp(s_ * 2)
    field(c, t, op, r=46, dx=156, dy=136, x0=100, y0=700)
    # nerve lines from the left edge
    if t < t1:
        for j in range(7):
            yy = 700 + j * 136
            k = prog(t, t0 + 0.2, 0.6)
            c.drawLine(0, yy, 70 * k, yy, P(color=col('#ffd23f'), stroke=6))
    label_pill(c, 'wired to the BRAIN', 540, 660, size=44, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'like PIXELS', 540, 1600, size=48, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 0.5, 'whoosh'), (t1 + 0.4, 'ding')]

# ---------- 5: Deeper layers: mirrors and white ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e8f6ff', '#ffffff')
    s1_ = 1.0
    s2_ = prog(t, t0 + 1.2, 0.6)
    s3_ = prog(t, t1 + 0.3, 0.6)
    ceph_skin_section(c, 90, 760, 990, 1520, t, open_=0.5 + 0.4 * math.sin(t * 1.5), show=(s1_, s2_, s3_))
    label_pill(c, 'color SACS', 820, 720 - 20, size=36, k=1.0, fill=NAVY, hi=HOT)
    if s2_ > 0:
        label_pill(c, 'MIRROR cells', 540, 1120, size=40, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
    if s3_ > 0:
        label_pill(c, 'WHITE cells', 540, 1600, size=40, k=ease_back(prog(t, t1 + 0.5, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.2, 'sparkle'), (t0 + 1.4, 'pop'), (t1 + 0.5, 'pop')]

# ---------- 6: Texture – bumps like rock ----------
def s6(c, t, D, cues):
    t0 = cues[0]['start']
    reef(c, t)
    # rock
    rp = skia.Path(); rp.moveTo(560, 1690); rp.cubicTo(560, 1380, 760, 1240, 900, 1280); rp.cubicTo(1040, 1320, 1100, 1500, 1100, 1690); rp.close()
    c.drawPath(rp, lin(c, (0, 1250, 0, 1690), [col('#9a8a78'), col('#6b5c4c')]))
    rnd = random.Random(4)
    for i in range(30):
        x, y = rnd.uniform(620, 1060), rnd.uniform(1330, 1660); r = rnd.uniform(6, 16)
        c.drawCircle(x, y, r, P(color=col('#b5a590')))
    b = ease_in_out(prog(t, t0 + 0.8, 1.5))
    octopus(c, 360, 1200, 0.75, t, colr=mix_hx(OCTO, '#8a7a66', b), mottle=b, bumps=b)
    label_pill(c, 'raised BUMPS', 540, 700, size=46, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0 = cues[0]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'sparkle'), (t0 + 1.2, 'pop')]

# ---------- 7: Wild part – skin that senses light ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    skin_bg(c)
    lx, ly = 600, 1150
    beam = prog(t, t1 + 0.2, 0.6)
    def op(i, j, x, y):
        d = math.hypot(x - lx, y - ly)
        inside = clamp((260 - d) / 80)
        return 0.15 + 0.8 * inside * ease_in_out(prog(t, t1 + 0.6, 1.2))
    field(c, t, op, r=46, dx=156, dy=136, x0=100, y0=760)
    if beam > 0:
        bp = skia.Path(); bp.moveTo(lx - 30, 620); bp.lineTo(lx + 30, 620); bp.lineTo(lx + 260, ly); bp.lineTo(lx - 260, ly); bp.close()
        c.drawPath(bp, lin(c, (0, 620, 0, ly), [col('#fff6b0', int(150 * beam)), col('#fff6b0', int(40 * beam))]))
        c.drawOval(skia.Rect(lx - 260, ly - 260, lx + 260, ly + 260), P(color=col('#fff6b0', int(70 * beam)), blur=20))
    label_pill(c, 'LIGHT sensors in skin', 540, 700, size=40, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'no EYES needed', 540, 1600, size=44, k=ease_back(prog(t, t1 + 1.4, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'sparkle'), (t1 + 1.4, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    reef(c, t)
    ph = t * 0.8
    colr = mix_hx('#d23c2a', '#d9673f', 0.5 + 0.5 * math.sin(ph))
    octopus(c, 540, 1100, 0.85, t, colr=colr, mottle=0.5 + 0.5 * math.sin(ph * 1.3))
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'MUSCLES + pigment', 540, 680, size=44, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: HICCUPS', 540, 800, size=44, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do octopuses change color?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('An octopus can change color in a fraction of a second.', 'Color change in a FLASH'),
            ("And it's most likely color-blind.", "It's COLOR-BLIND")], tail=0.6),
        dict(name='sacs', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Its skin is packed with tiny color sacs, called chromatophores.', 'Tiny COLOR SACS'),
            ('Each one holds a single pigment: red, yellow, brown or black.', 'One PIGMENT each')], tail=0.6),
        dict(name='muscles', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Little muscles around each sac pull it wide, like stretching a balloon of paint.', 'MUSCLES stretch it'),
            ('Relax them, and it shrinks back to a dot.', 'Relax: back to a DOT')], tail=0.6),
        dict(name='pixels', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Those muscles are wired straight to the brain, so thousands of sacs switch at once.', 'Wired to the BRAIN'),
            ('Like pixels on a screen.', 'Like PIXELS')], tail=1.0),
        dict(name='layers', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Deeper down, mirror-like cells add shimmering blues and greens,', 'MIRROR cells below'),
            ('and white cells reflect every color back.', 'And WHITE cells')], tail=0.6),
        dict(name='texture', draw=s6, sfx_fn=s6_sfx, lines=[
            ('It can even raise little bumps, to copy the texture of a rock.', 'Even the TEXTURE')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: octopus skin contains light-sensing proteins, the same kind our eyes use.", 'Skin that SENSES light'),
            ('In one species, the skin reacts to light all by itself.', 'No EYES needed')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So an octopus paints itself with muscles and tiny sacs of pigment.', 'MUSCLES and PIGMENT'),
            ('Next: why we get hiccups.', 'Next: HICCUPS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
