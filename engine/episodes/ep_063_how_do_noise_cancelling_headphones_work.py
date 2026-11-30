"""Episode 63 (EN, general audience): How do noise-cancelling headphones work?
Facts checked (Sonos "How do noise-canceling headphones work?", SoundGuys "How do noise cancelling headphones work",
Wikipedia "Active noise control"; Google Patents US2043416A "Process of silencing sound oscillations", filed 1934, granted 1936):
- Sound is a pressure wave. Microphones on the ear cups pick up outside noise; onboard electronics create the inverted
  wave (opposite phase, "anti-noise"), which the speaker plays; peaks meet troughs and the waves cancel (destructive
  interference).
- Many headsets also have a microphone inside the cup (feedback ANC) that measures what is left and corrects it.
- ANC works best on low, steady sounds (engine hum, air conditioning); higher, sudden sounds such as voices are mostly
  reduced passively by the cups and cushions.
- Cancelling sound with sound was patented in the 1930s (US2043416A, 1936).
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#2f9a5a'
NOISE = '#e8eef6'
ANTI = '#ff5c85'

def light_bg(c):
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')

def dark_bg(c):
    sky(c, '#0b1430', '#1b2a4a')

def noise_in(c, t, x0, x1, y, amp, wl, k_quiet=0.0, colr=NOISE, w=9):
    """Noise wave travelling right from x0 to x1; k_quiet flattens the last stretch (near the ear)."""
    n = 60
    p = skia.Path()
    for i in range(n + 1):
        u = i / n; x = lerp(x0, x1, u)
        damp = 1 - k_quiet * clamp((u - 0.45) / 0.4)
        yy = y + amp * damp * math.sin(2 * math.pi * (x / wl) - t * 9)
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    c.drawPath(p, P(color=col(colr, 90), stroke=w * 2.4, blur=w * 0.8))
    c.drawPath(p, P(color=col(colr), stroke=w))

# ---------- 1: Hook (cold open: noise flattens when ANC switches on) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    light_bg(c)
    q = ease_in_out(prog(t, t1 + 0.2, 1.0))
    for i, yy in enumerate((1020, 1140, 1260)):
        noise_in(c, t + i * 0.3, -40, 330, yy, 34, 150 + 30 * i, k_quiet=q, colr='#1b2a4a', w=7)
    plain_face(c, 600, 1150, 0.8, t)
    headphones(c, 600, 1150, 0.8, on=q, t=t)
    label_pill(c, 'ANC: ON', 600, 1600, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GREEN)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.2, 'click')]

# ---------- 2: Sound is a pressure wave ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark_bg(c)
    wl = 300; ph = t * 4
    # air dots: denser where pressure is high
    for j in range(7):
        yy = 860 + j * 34
        for i in range(70):
            x0 = i * 17
            x = x0 + 26 * math.sin(2 * math.pi * x0 / wl - ph + math.pi / 2)
            c.drawCircle(x, yy, 5, P(color=col('#9fb4d0', 150)))
    k = ease_out(prog(t, t0 + 0.2, 1.0))
    wave_line(c, 0, 1300, 1080, 1300, 120, wl, phase=ph, colr='#ffd23f', w=10, k=k)
    label_pill(c, 'PRESSURE wave', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        # mark one peak and one trough (they travel with the wave)
        xp = ((ph / (2 * math.pi)) * wl + wl * 0.25) % wl + 240
        label_pill(c, 'PEAK', xp, 1130, size=40, k=ease_back(prog(t, t1 + 0.1, 0.4)), fill=NAVY, hi=GOLD)
        label_pill(c, 'TROUGH', xp + wl / 2, 1480, size=40, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.1, 'pop'), (t1 + 0.6, 'pop')]

# ---------- 3: A mic listens, electronics flip the wave ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark_bg(c)
    noise_in(c, t, -40, 380, 1000, 40, 170)
    earcup_section(c, 640, 1150, 1.25, t, mic_out=prog(t, t0 + 0.8, 0.4) * (0.7 + 0.3 * math.sin(t * 8)), chip=prog(t, t1, 0.4))
    if t > t1:
        k = ease_out(prog(t, t1 + 0.2, 0.9))
        c.drawRoundRect(skia.Rect(80, 1420, 470, 1590), 30, 30, P(color=col('#0b1430', 200)))
        wave_line(c, 110, 1470, 440, 1470, 26, 110, phase=t * 9, colr=NOISE, w=6, k=k, glow=False)
        wave_line(c, 110, 1545, 440, 1545, -26, 110, phase=t * 9, colr=ANTI, w=6, k=k, glow=False)
        label_pill(c, 'FLIPPED', 640, 1540, size=44, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'outside MIC', 300, 760, size=44, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.8, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 4: Peaks meet troughs (AHA) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark_bg(c)
    m = ease_in_out(prog(t, t1 + 0.1, 1.0))
    y_top = lerp(880, 1120, m); y_bot = lerp(1360, 1120, m)
    ph = t * 4
    if m < 0.98:
        a = int(255 * (1 - m))
        wave_line(c, 60, y_top, 1020, y_top, 110, 320, phase=ph, colr=NOISE, w=10, k=ease_out(prog(t, t0, 0.8)), alpha=a)
        wave_line(c, 60, y_bot, 1020, y_bot, -110, 320, phase=ph, colr=ANTI, w=10, k=ease_out(prog(t, t0 + 0.6, 0.8)), alpha=a)
    if m > 0.6:
        k = prog(m, 0.6, 0.4)
        c.drawLine(60, 1120, 1020, 1120, P(color=col('#ffd23f', int(110 * k)), stroke=30, blur=10))
        c.drawLine(60, 1120, 1020, 1120, P(color=col('#ffd23f', int(255 * k)), stroke=10))
    if t < t1 + 0.6:
        label_pill(c, 'NOISE', 160, 760, size=42, k=ease_back(prog(t, t0, 0.4)) * (1 - m), fill=NAVY, hi=SKYB)
        label_pill(c, 'ANTI-NOISE', 760, 1530, size=42, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - m), fill=NAVY, hi=HOT)
    if m > 0.6:
        label_pill(c, '= QUIET', 540, 1330, size=56, k=ease_back(prog(t, t1 + 0.8, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0, 'pop'), (t0 + 0.6, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.9, 'ding')]

# ---------- 5: A second mic inside checks what's left ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark_bg(c)
    earcup_section(c, 520, 1150, 1.25, t, mic_in=prog(t, t0 + 0.6, 0.4) * (0.7 + 0.3 * math.sin(t * 8)),
                   chip=prog(t, t1, 0.4), driver=0.6)
    # ear on the right
    ep_ = skia.Path(); ep_.moveTo(930, 900); ep_.cubicTo(1060, 920, 1070, 1240, 930, 1400); ep_.cubicTo(980, 1240, 980, 1000, 930, 900); ep_.close()
    c.drawPath(ep_, lin(c, (930, 0, 1060, 0), [col('#f2c9a6'), col('#d9a07a')], vertical=False))
    left = 1 - 0.85 * ease_out(prog(t, t1 + 0.2, 1.6))
    wave_line(c, 740, 1150, 900, 1150, 30 * left, 70, phase=t * 9, colr=NOISE, w=6, glow=False)
    if t > t1:
        loop = skia.Path(); loop.moveTo(608, 1300); loop.cubicTo(560, 1420, 420, 1420, 410, 1330)
        c.drawPath(loop, P(color=col('#3fdc7a', int(230 * prog(t, t1, 0.4))), stroke=7))
        arrow(c, 418, 1350, 408, 1318, colr='#3fdc7a', w=7, alpha=int(230 * prog(t, t1, 0.4)))
    label_pill(c, 'INSIDE mic', 660, 760, size=44, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'checks + CORRECTS', 540, 1580, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GREEN)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.6, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.3, 'pop')]

# ---------- 6: Best on low hum, voices go to the cushions ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dark_bg(c)
    # top: low hum, cancelled
    q = ease_in_out(prog(t, t0 + 1.0, 1.2))
    noise_in(c, t, 60, 1020, 900, 70, 380, k_quiet=q, colr=NOISE, w=8)
    label_pill(c, 'low HUM', 230, 760, size=44, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=GREEN)
    if q > 0.5: label_pill(c, 'cancelled', 780, 760, size=40, k=ease_back(prog(t, t0 + 1.6, 0.4)), fill=NAVY, hi=GREEN)
    if t > t1:
        k = prog(t, t1, 0.5)
        # bottom: fast spiky voice wave hits the cushion
        c.drawRoundRect(skia.Rect(600, 1180, 700, 1480), 40, 40, lin(c, (0, 1180, 0, 1480), [col('#5a6a86', int(255 * k)), col('#3a4660', int(255 * k))]))
        p = skia.Path()
        for i in range(121):
            x = lerp(60, 600, i / 120); yy = 1330 + 60 * math.sin(x / 26 - t * 14) * (0.6 + 0.4 * math.sin(x / 70 + t * 3))
            (p.moveTo if i == 0 else p.lineTo)(x, yy)
        c.drawPath(p, P(color=col(HOT, int(255 * k)), stroke=6))
        wave_line(c, 700, 1330, 1000, 1330, 10, 52, phase=t * 14, colr=HOT, w=5, glow=False, alpha=int(200 * k))
        label_pill(c, 'VOICES', 230, 1200, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
        label_pill(c, 'CUSHIONS', 650, 1560, size=42, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.3, 'pop'), (t0 + 1.0, 'whoosh'), (t1 + 0.2, 'pop'), (t1 + 1.2, 'pop')]

# ---------- 7: Wild part: patented in the 1930s ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#3a2a1a', '#6a4a2a')
    k = ease_back(prog(t, t0 + 0.5, 0.6))
    patent_doc(c, 380 if t > t1 else 540, 1130, 1.05 if t <= t1 else 0.9, k=k, t=t, rot=-4 + 2 * math.sin(t * 0.6))
    if t > t1:
        kk = ease_back(prog(t, t1 + 0.3, 0.5))
        c.save(); c.translate(790, 1180); c.scale(kk, kk)
        headphones(c, 0, 0, 0.45, on=1.0, t=t)
        c.restore()
        label_pill(c, 'decades LATER', 760, 1460, size=40, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'the 1930s', 540, 700, size=50, k=ease_back(prog(t, t0 + 1.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    light_bg(c)
    for i, yy in enumerate((1020, 1140, 1260)):
        noise_in(c, t + i * 0.3, -40, 330, yy, 34, 150 + 30 * i, k_quiet=1.0, colr='#1b2a4a', w=7)
    plain_face(c, 600, 1150, 0.8, t)
    headphones(c, 600, 1150, 0.8, on=1.0, t=t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'sound + FLIPPED sound', 540, 700, size=44, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why the SEA is blue', 540, 820, size=42, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do noise-cancelling headphones work?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('How do noise-cancelling headphones work?', 'How does NOISE-CANCELLING work?'),
            ("They don't just block noise. They fight sound with more sound.", 'Fight sound with SOUND')], tail=0.8),
        dict(name='wave', draw=s2, sfx_fn=s2_sfx, lines=[
            ('Sound is a wave of air pressure, rising and falling many times a second.', 'Sound = a pressure WAVE'),
            ('Highs are peaks, lows are troughs.', 'PEAKS and TROUGHS')], tail=0.8),
        dict(name='mic', draw=s3, sfx_fn=s3_sfx, lines=[
            ('A tiny microphone on the outside of the ear cup listens to the noise.', 'A MICROPHONE listens'),
            ('Electronics flip that wave upside down.', 'The wave gets FLIPPED')], tail=0.9),
        dict(name='cancel', draw=s4, sfx_fn=s4_sfx, lines=[
            ('The speaker plays this anti-noise along with your music.', 'ANTI-NOISE'),
            ('Peaks meet troughs, and the two cancel out.', 'Peaks + troughs = QUIET')], tail=1.3),
        dict(name='inside', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Many headphones also have a mic inside the cup.', 'A mic INSIDE, too'),
            ("It checks what's left and corrects it.", "It FIXES what's left")], tail=0.9),
        dict(name='hum', draw=s6, sfx_fn=s6_sfx, lines=[
            ('It works best on low, steady sounds, like an engine hum.', 'Best on low HUM'),
            ('Voices and sudden noises are mostly stopped by the cushions.', 'Voices: the CUSHIONS')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: cancelling sound with sound was patented back in the 1930s.", 'PATENTED in the 1930s'),
            ('Decades before it fit into headphones.', 'Decades before HEADPHONES')], tail=1.1),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So noise-cancelling headphones beat noise by adding its mirror image.', 'Noise + its MIRROR = quiet'),
            ('Next: why the sea is blue.', 'Next: the BLUE sea'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
