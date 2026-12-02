"""Episode 72 (EN, general audience): Why do we get hiccups?
Facts checked (Harvard Health "What's up with hiccups?"; healthdirect Australia "Hiccups"; MSD Manual "Hiccups";
Scientific American "What's the science behind why we hiccup?"; WSU Ask Dr. Universe "Why do we get hiccups?";
Straus et al. 2003, BioEssays, "A phylogenetic hypothesis for the origin of hiccough"):
- The diaphragm is a dome-shaped sheet of muscle under the lungs; contracting (flattening) pulls air into the lungs.
- A hiccup is a sudden involuntary contraction (spasm) of the diaphragm (and the muscles between the ribs) that
  draws in a quick breath; a fraction of a second later the glottis / vocal cords snap shut, which makes the "hic".
- Common triggers: eating too much or too fast, carbonated drinks, swallowing air, excitement – e.g. a stretched
  stomach can irritate the diaphragm / nerves.
- It is a reflex: an arc involving the vagus and phrenic nerves and a control centre in the brainstem, so it is not
  under voluntary control.
- Why we have it is not known for sure; one hypothesis (Straus 2003) links it to the gill-ventilation movements of
  tadpoles/amphibians, which also pump while the glottis is closed.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#eef7ff', '#ffffff')

def breath(t, rate=0.9):
    return 0.5 - 0.5 * math.cos(t * rate)

def hic_pulse(t, starts):
    v = 0.0
    for s0 in starts:
        u = t - s0
        if 0 <= u < 0.7:
            v = max(v, (u / 0.08) if u < 0.08 else math.exp(-(u - 0.08) * 6))
    return v

def hic_text(c, x, y, t, s0, size=70):
    u = t - s0
    if 0.06 < u < 1.0:
        k = ease_back(prog(u, 0.06, 0.25)); a = int(255 * (1 - prog(u, 0.7, 0.3)))
        c.save(); c.translate(x, y - 40 * u); c.rotate(-8)
        text_block(c, 'HIC!', 0, 0, size=size * k, fill='#ffffff', hi='#ffffff', stroke=HOT, alpha=a)
        c.restore()

# ---------- 1: Hook ----------
HOOK_HICS = [0.6, 2.4, 4.2]
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    h = hic_pulse(t, HOOK_HICS)
    g = 1.0 if h > 0.3 else 0.0
    body_torso(c, 540, 1180, 0.95, t, dia=lerp(breath(t) * 0.5, 1.0, h), glottis=g, air=0.4 + 0.3 * breath(t) + 0.2 * h)
    jolt = 14 * h
    for s0 in HOOK_HICS: hic_text(c, 720, 640 + 130 - jolt, t, s0)
    if t > t1:
        label_pill(c, 'a breathing GLITCH', 540, 1630 - 40, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(s0, 'boing') for s0 in HOOK_HICS if s0 < D - 0.3] + [(t1 + 0.3, 'pop')]

# ---------- 2: The diaphragm ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    z = ease_in_out(prog(t, 0.0, 1.2))
    b = breath(t, 1.3)
    body_torso(c, 540, lerp(1180, 1000, z), lerp(0.95, 1.4, z), t, dia=b, air=0.3 + 0.6 * b, hi='dia' if t > t0 + 1.0 else None)
    label_pill(c, 'DIAPHRAGM', 540, 1560, size=46, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        y0 = 660
        arrow(c, 900, 1150, 900, 1150 + 120 * (1 if b > 0.5 else 0.3), colr=HOT, w=12)
        label_pill(c, 'pulls DOWN = air IN', 540, 720, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 3: A sudden twitch ----------
def s3(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    hs = [t0 + 1.6]
    h = hic_pulse(t, hs)
    body_torso(c, 540, 1000, 1.4, t, dia=lerp(0.2, 1.0, h), air=0.35 + 0.45 * h, hi='dia')
    if h > 0.05:
        for i in range(3):
            u = ((t - hs[0]) * 2.5 + i / 3) % 1
            y = lerp(330, 800, u)
            arrow(c, 540 + 120, y, 540 + 120, y + 50, colr=SKYB, w=10, alpha=int(255 * h))
    label_pill(c, 'a sudden TWITCH', 540, 1600, size=46, k=ease_back(prog(t, t0 + 1.6, 0.3)), fill=NAVY, hi=HOT)
    label_pill(c, 'quick GULP of air', 540, 720, size=40, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 1.6, 'whoosh'), (t0 + 1.6, 'pop'), (t0 + 2.2, 'pop')]

# ---------- 4: Vocal cords slam shut (AHA) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    shut = t0 + 2.0
    g = ease_out(prog(t, shut, 0.08))
    if t > t1 + 0.6: g = 1.0 - ease_in_out(prog(t, t1 + 2.0, 0.6))
    # zoom on the throat
    z = ease_in_out(prog(t, 0.0, 1.0))
    s_ = lerp(1.4, 3.2, z)
    cy = lerp(1000, 1000 + 470 * 3.2 - 30, z) - 470 * (s_ - 3.2) * 0  # throat (y=-470) moves toward ~1000
    ty = 1050 + 470 * s_
    body_torso(c, 540, ty, s_, t, dia=0.6, glottis=g, air=0.6, hi='glottis')
    # air arrows rushing up the windpipe toward the cords, blocked after the slam
    if t > t0 + 0.5:
        for i in range(4):
            u = ((t - t0) * 1.8 + i / 4) % 1
            y = lerp(1700, 1120, u) if g < 0.5 else lerp(1700, 1300, u)
            arrow(c, 540, y, 540, y - 60, colr=SKYB, w=12, alpha=int(220 * math.sin(u * math.pi)))
    hic_text(c, 760, 900, t, shut, size=96)
    label_pill(c, 'VOCAL CORDS', 540, 700, size=44, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'a door SLAMMING shut', 540, 1600, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'pop'), (t0 + 2.0, 'boing'), (t0 + 2.2, 'ding'), (t1 + 0.3, 'pop')]

# ---------- 5: Triggers – stomach right under the diaphragm ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    st = ease_in_out(prog(t, t0 + 1.0, 2.0))
    body_torso(c, 470, 1000, 1.25, t, dia=0.2 * breath(t), stomach=st, air=0.5, hi='stomach' if t > t0 + 1.0 else None)
    # fizzy bubbles in the stomach
    if st > 0.1:
        rising_bubbles(c, t, seed=4, n=10, x0=560, x1=760, y0=1260, y1=1420, rmin=5, rmax=11, speed=60, alpha=int(200 * st))
    for k, (lab, y) in enumerate([('eating FAST', 660), ('FIZZY drinks', 780)]):
        label_pill(c, lab, 760 if k == 0 else 320, y, size=38, k=ease_back(prog(t, t0 + 0.4 + k * 1.0, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'right UNDER it', 760, 1600, size=40, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t0 + 1.0, 'sparkle'), (t0 + 1.4, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 6: A reflex loop ----------
def s6(c, t, D, cues):
    t0 = cues[0]['start']
    bg(c)
    nv = prog(t, t0 + 0.6, 0.8)
    hs = [t0 + 2.6, t0 + 4.4]
    h = hic_pulse(t, hs)
    body_torso(c, 540, 1100, 1.1, t, dia=lerp(0.2, 1.0, h), glottis=1.0 if h > 0.3 else 0.0, air=0.5, nerve=nv)
    # brainstem dot at the base of the head
    c.drawCircle(540, 1100 - 560 * 1.1, 26, P(color=col('#ffd23f'), blur=6))
    c.drawCircle(540, 1100 - 560 * 1.1, 16, P(color=col('#fff3b0')))
    for s0 in hs: hic_text(c, 760, 760, t, s0, size=70)
    label_pill(c, 'a REFLEX loop', 540, 1630 - 30, size=46, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0 = cues[0]['start']
    return [(t0 + 0.6, 'sparkle'), (t0 + 1.0, 'pop'), (t0 + 2.6, 'boing'), (t0 + 4.4, 'boing')]

# ---------- 7: Wild part – a tadpole leftover? ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    underwater(c, t, floor=1700)
    sw = (t * 40) % 200
    gul = 0.5 + 0.5 * math.sin(t * 5)
    tadpole(c, 520, 1150, 1.3, t, gulp=gul)
    if t > t1:
        for i in range(4):
            u = ((t - t1) * 0.9 + i / 4) % 1
            x = lerp(760, 960, u)
            arrow(c, x, 1150 + 20 * math.sin(u * 6), x + 50, 1150 + 20 * math.sin(u * 6), colr='#ffffff', w=9, alpha=int(230 * math.sin(u * math.pi)))
        label_pill(c, 'GILL pumping', 540, 1460, size=42, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'one THEORY', 540, 700, size=44, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 8: Outro ----------
OUT_HICS = [1.4]
def s8(c, t, D, cues):
    bg(c)
    h = hic_pulse(t, OUT_HICS)
    body_torso(c, 540, 1150, 0.95, t, dia=lerp(breath(t) * 0.5, 1.0, h), glottis=1.0 if h > 0.3 else 0.0, air=0.5)
    for s0 in OUT_HICS: hic_text(c, 720, 760, t, s0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'TWITCH + SLAM', 540, 680, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: NORTHERN LIGHTS', 540, 800, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (1.4, 'boing'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do we get hiccups?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do we hiccup?', 'Why do we HICCUP?'),
            ("It's a glitch in the muscle you breathe with.", 'A breathing GLITCH')], tail=0.8),
        dict(name='diaphragm', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Under your lungs sits a dome of muscle: the diaphragm.', 'The DIAPHRAGM'),
            ('When it pulls down, air rushes into your lungs.', 'Pulls down: air IN')], tail=0.6),
        dict(name='twitch', draw=s3, sfx_fn=s3_sfx, lines=[
            ('In a hiccup, it suddenly twitches, and yanks in a quick gulp of air.', 'A sudden TWITCH')], tail=1.0),
        dict(name='slam', draw=s4, sfx_fn=s4_sfx, lines=[
            ('A split second later, your vocal cords snap shut, and block the air.', 'Vocal cords SNAP shut'),
            ("That slam is the hic, like a door slamming in a draft.", "That's the HIC")], tail=1.0),
        dict(name='triggers', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Eating fast, fizzy drinks, or a stuffed stomach can set it off.', 'FIZZY drinks, eating FAST'),
            ('Your stomach sits right under the diaphragm.', 'Right UNDER it')], tail=0.6),
        dict(name='reflex', draw=s6, sfx_fn=s6_sfx, lines=[
            ("It's a reflex loop, run by nerves and your brainstem, so you can't just decide to stop.", 'A REFLEX loop')], tail=1.0),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, ambience='water', lines=[
            ("Here's the wild part: one theory says hiccups are a leftover from our distant ancestors.", 'A LEFTOVER from ancestors?'),
            ('Tadpoles use a very similar move to pump water over their gills.', 'Like a TADPOLE')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So a hiccup is a diaphragm twitch, plus a vocal cord slam.', 'TWITCH plus SLAM'),
            ('Next: what makes the northern lights glow.', 'Next: NORTHERN LIGHTS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
