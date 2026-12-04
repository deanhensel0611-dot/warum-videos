"""Episode 79 (EN, general audience): Why do we sneeze?
Facts checked (Tang et al. 2013, PLOS ONE, "Qualitative real-time schlieren and shadowgraph imaging of human exhaled
airflows" (PMC3613375): max. sneeze airflow velocity measured 4.5 m/s ~ 10 mph; American Lung Association blog
"Sneeze versus cough" (popular 100 mph figure); Popular Science "How forceful is a sneeze?"; Wikipedia "Photic sneeze
reflex" (affects roughly 18-35 % of people); NIH/MedlinePlus on the sneeze reflex):
- Sneezing is a reflex: irritants (dust, pollen, pepper, cold air...) stimulate nerve endings in the nasal lining;
  the trigeminal nerve carries the signal to a 'sneeze centre' in the brainstem (medulla).
- The brainstem runs a fixed sequence: deep inhalation, chest/abdominal muscles tense, eyes close reflexively, the
  throat/tongue position directs a forceful exhalation through nose and mouth.
- Purpose: to expel irritants from the nasal passages.
- The often-quoted '100 mph' is not supported; high-speed imaging measured about 4.5 m/s (~10 mph).
- Photic sneeze reflex: roughly one in four people (18-35 %) sneeze when suddenly exposed to bright light.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#eef5ff', '#ffffff')

def sneeze_curve(t, start):
    """returns (lean, eyes, mouth, blast) for one sneeze starting at 'start' (~2.6 s)."""
    u = t - start
    if u < 0: return 0.0, 1.0, 0.0, 0.0
    if u < 1.4:   # ah... inhale, tip back
        k = ease_in_out(u / 1.4); return -10 * k, 1 - 0.7 * k, 0.6 * k, 0.0
    if u < 1.65:  # choo: snap forward
        k = ease_out((u - 1.4) / 0.25); return lerp(-10, 14, k), lerp(0.3, 0.0, k), lerp(0.6, 0.3, k), k
    if u < 2.6:
        k = (u - 1.65) / 0.95; return lerp(14, 0, ease_in_out(k)), clamp(k * 1.5), 0.3 * (1 - k), 1 - k
    return 0.0, 1.0, 0.0, 0.0

def cross(c, x, y, r, k):
    if k <= 0: return
    for sgn in (-1, 1):
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col(HOT), stroke=30))
        c.drawLine(x - r * k, y - sgn * r * k, x + r * k, y + sgn * r * k, P(color=col('#ffffff', 120), stroke=8))

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    lean, eyes, mouth, blast = sneeze_curve(t, -1.3)
    nose = head_profile(c, 330, 1640, 1.0, t, lean=lean, eyes=eyes, mouth=mouth)
    air_blast(c, nose[0] + 10, nose[1] + 10, blast, t, ang=12, length=560)
    k = ease_back(prog(t, t1 + 0.2, 0.4))
    if k > 0:
        gauge(c, 760, 880, 140 * k, ease_out(prog(t, t1 + 0.3, 1.0)) * 0.95, label='100 mph?')
        cross(c, 760, 880, 120, ease_back(prog(t, t1 + 1.9, 0.35)))

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.15, 'whoosh'), (t1 + 0.2, 'pop'), (t1 + 1.9, 'boing')]

# ---------- 2: The trigger ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    ins = prog(t, t0 + 0.2, 0.6)
    tick = prog(t, t0 + 2.4, 0.5)
    nose = head_profile(c, 420, 1560, 1.25, t, inside=ins, tickle=tick, nerve=0.0)
    # dust drifting into the nose
    for i in range(5):
        u = clamp(prog(t, t0 + 0.3 + i * 0.35, 2.4))
        dx = lerp(1000 + i * 30, nose[0] - 40, ease_in_out(u)); dy = lerp(900 + i * 60, nose[1] - 10, ease_in_out(u)) + math.sin(t * 2 + i) * 14 * (1 - u)
        if u < 0.98: dust_speck(c, dx, dy, 16 + (i % 2) * 6, seed=i, colr=['#b8954a', '#e0b000', '#8a7a5a'][i % 3])
    label_pill(c, 'DUST, pollen, pepper', 540, 690, size=40, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'NERVE endings', 780, 1720, size=38, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t0 + 2.4, 'sparkle'), (t1 + 0.4, 'pop')]

# ---------- 3: Brainstem switch ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    nv = prog(t, t0 + 0.4, 2.6)
    cen = prog(t, t0 + 2.9, 0.5)
    head_profile(c, 450, 1660, 1.2, t, inside=1.0, tickle=1.0, nerve=nv if nv < 1 else 1.0, center=cen)
    label_pill(c, 'SNEEZE center', 540, 690, size=44, k=ease_back(prog(t, t0 + 2.9, 0.4)) * (1 - prog(t, t1 + 0.2, 0.2)), fill=NAVY, hi=GOLD)
    if t > t1 + 0.4:
        label_pill(c, 'AUTOPILOT', 540, 690, size=40, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 2.9, 'pop'), (t1 + 0.4, 'click')]

# ---------- 4: The program + AHA ----------
STEPS = [('deep breath IN', SKYB), ('muscles TENSE', HOT), ('eyes SHUT', GOLD), ('BLAST out', SKYB)]
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    st = t0 + 0.4
    # slow sneeze to match the steps
    u = t - st
    if u < 0: lean, eyes, mouth, blast = 0.0, 1.0, 0.0, 0.0
    elif u < 3.0:
        k = ease_in_out(clamp(u / 3.0)); lean, eyes, mouth, blast = -12 * k, 1 - prog(u, 1.8, 0.6), 0.6 * k, 0.0
    else:
        lean, eyes, mouth, blast = sneeze_curve(t, st + 3.0 - 1.4)
        if t > st + 3.0 + 1.2: lean, eyes, mouth, blast = 0.0, 1.0, 0.0, 0.0
    if t > t1:
        lean, eyes, mouth, blast = sneeze_curve(t, t1 + 0.1)
    nose = head_profile(c, 330, 1600, 1.0, t, lean=lean, eyes=eyes, mouth=mouth)
    air_blast(c, nose[0] + 10, nose[1] + 10, blast, t, ang=14, length=600)
    if t1 + 1.6 < t < t1 + 4.5:
        for i in range(5):
            u2 = prog(t, t1 + 1.6, 1.2)
            dust_speck(c, nose[0] + 60 + u2 * (300 + i * 60), nose[1] + 20 + i * 18 + u2 * 120, 14, seed=i, alpha=int(255 * (1 - u2)))
    if t < t1 + 0.2:
        for i, (lab, hc) in enumerate(STEPS):
            k = ease_back(prog(t, st + i * 0.9, 0.35))
            if k > 0: label_pill(c, lab, 800, 860 + i * 125, size=34, k=k, fill=NAVY, hi=hc)
    else:
        label_pill(c, 'a nose LEAF BLOWER', 540, 690, size=44, k=ease_back(prog(t, t1 + 1.6, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    st = t0 + 0.4
    return [(0.05, 'whoosh')] + [(st + i * 0.9, 'pop') for i in range(4)] + [(t1 + 1.5, 'whoosh'), (t1 + 1.7, 'ding')]

# ---------- 5: Speed ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    fr = ease_out(prog(t, t0 + 0.3, 1.2)) * 0.95
    if t > t1:
        fr = lerp(0.95, 0.1, ease_in_out(prog(t, t1 + 0.4, 1.4)))
    gauge(c, 540, 1180, 300, fr, label='10 mph' if t > t1 + 1.2 else '100 mph?')
    cross(c, 540, 1180, 220, ease_back(prog(t, t0 + 2.4, 0.35)) * (1 - prog(t, t1 + 0.2, 0.3)))
    if t > t1:
        label_pill(c, 'about 4.5 m/s', 540, 1620, size=40, k=ease_back(prog(t, t1 + 1.4, 0.4)), fill=NAVY, hi=SKYB)
        label_pill(c, 'HIGH-SPEED camera', 540, 690, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)
    else:
        label_pill(c, 'the 100 mph MYTH', 540, 690, size=42, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 2.4, 'boing'), (t1 + 0.2, 'click'), (t1 + 0.4, 'whoosh'), (t1 + 1.4, 'pop')]

# ---------- 6: Wild part – sunlight sneeze ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    sk = prog(t, t0 + 1.0, 1.0)
    c.drawRect(skia.Rect(0, 0, W, H), P(color=col('#fff6c9', int(140 * sk))))
    sunbeams(c, 850, 880, t, a=int(60 * sk))
    sun(c, 850, 880, 120 * (0.5 + 0.5 * ease_back(sk)) if sk > 0 else 1, t, mood='happy', glow=True) if sk > 0 else None
    lean, eyes, mouth, blast = sneeze_curve(t, t0 + 2.0)
    eyes = min(eyes, 1 - 0.5 * sk) if t < t0 + 2.0 else eyes
    nose = head_profile(c, 330, 1600, 1.0, t, lean=lean, eyes=eyes, mouth=mouth)
    air_blast(c, nose[0] + 10, nose[1] + 10, blast, t, ang=14, length=520)
    label_pill(c, '1 in 4 people', 540, 690, size=46, k=ease_back(prog(t, t0 + 4.2, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'PHOTIC sneeze reflex', 540, 1720, size=38, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.0, 'sparkle'), (t0 + 3.5, 'whoosh'), (t0 + 4.2, 'pop'), (t1 + 0.4, 'pop')]

# ---------- 7: Outro ----------
def s7(c, t, D, cues):
    bg(c)
    lean, eyes, mouth, blast = sneeze_curve((t % 5.0), 1.0)
    nose = head_profile(c, 380, 1470, 0.85, t, lean=lean, eyes=eyes, mouth=mouth)
    air_blast(c, nose[0] + 10, nose[1] + 10, blast, t, ang=14, length=480)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'an emergency CLEAN-OUT', 540, 690, size=42, k=k0, fill=NAVY, hi=SKYB)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: how TALL trees drink', 540, 810, size=40, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1680)

def s7_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do we sneeze?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do we sneeze?', 'Why do we SNEEZE?'),
            ("And no, a sneeze doesn't hit a hundred miles per hour.", 'Not 100 MPH')], tail=0.6),
        dict(name='trigger', draw=s2, sfx_fn=s2_sfx, lines=[
            ('It starts when dust, pollen or pepper lands inside your nose.', 'DUST in your nose'),
            ('It irritates tiny nerve endings in the lining, and they fire off a warning.', 'Nerve endings IRRITATED')], tail=0.6),
        dict(name='switch', draw=s3, sfx_fn=s3_sfx, lines=[
            ('A nerve carries the alarm to a sneeze center in your brainstem.', 'Alarm to the BRAINSTEM'),
            ('From there, it runs on autopilot, like a smoke detector.', 'Like a SMOKE detector')], tail=0.6),
        dict(name='program', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Deep breath in. Chest muscles tense. Your eyes shut on their own.', 'Breath, TENSE, eyes shut'),
            ('Then a blast of air flushes your nose out, like a leaf blower.', 'Like a LEAF BLOWER')], tail=0.8),
        dict(name='speed', draw=s5, sfx_fn=s5_sfx, lines=[
            ('So how fast is it? The famous number says a hundred miles per hour.', 'The 100 mph MYTH'),
            ('When scientists filmed sneezes with high-speed cameras, the air moved at about ten.', 'Closer to 10 MPH')], tail=0.7),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: about one in four people sneeze when they step into bright sunlight.", 'Sunlight SNEEZES'),
            ("It's called the photic sneeze reflex, and nobody is fully sure why it happens.", 'The PHOTIC sneeze reflex')], tail=0.8),
        dict(name='outro', draw=s7, sfx_fn=s7_sfx, lines=[
            ("So a sneeze is your nose's emergency clean-out.", 'An emergency CLEAN-OUT'),
            ('Next: how tall trees pull water up.', 'Next: TALL trees'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
