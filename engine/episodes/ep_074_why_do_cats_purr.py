"""Episode 74 (EN, general audience): Why do cats purr?
Facts checked (Herbst et al. 2023, Current Biology, "Domestic cat larynges can produce purring frequencies without
neural input" + University of Vienna press release; Remmers & Gautier 1972 / classic laryngeal-muscle model;
McComb et al. 2009, Current Biology, "The cry embedded within the purr"; Cornell Feline Health Center / ISFM on why cats purr):
- The purr is made in the larynx (voice box). Classic model: small laryngeal muscles rapidly open and close the
  glottis between the vocal folds; the sound is made on both the in- and the out-breath, so it seems continuous.
- Domestic cat purr fundamental frequency is roughly 20–30 Hz (often quoted ~25 Hz).
- 2023: the vocal folds contain pads of connective tissue embedded in them; excised larynges purred with just
  airflow, without cyclical nerve signals. The extra mass lets the folds vibrate at very low frequencies.
- Cats purr when content, but also when stressed, hurt or giving birth; kittens purr while nursing within days of
  birth – it is widely seen as a calming / social signal.
- McComb 2009: some cats embed a higher, cry-like component in a 'solicitation purr' when asking for food;
  people rated those purrs as more urgent and less pleasant (harder to ignore), similar to how we react to infant cries.
"""
import math
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'

def bg(c):
    sky(c, '#fff6ea', '#ffffff')

def floor_(c, y=1500):
    c.drawRect(skia.Rect(0, y, W, H), lin(c, (0, y, 0, H), [col('#f3e2c8'), col('#e6cfae')]))
    c.drawLine(0, y, W, y, P(color=col('#d9bf98'), stroke=6))

def rumble(c, t, y, k=1.0, amp=34, wl=120, colr=HOT, x0=120, x1=960, extra=0.0):
    """Purr waveform: low wave; extra 0..1 adds the higher 'cry' ripple on top."""
    if k <= 0: return
    p = skia.Path(); n = 220
    for i in range(n + 1):
        u = i / n; x = lerp(x0, x1, u)
        if u > k: break
        v = amp * math.sin(2 * math.pi * (x - x0) / wl - t * 9) * (0.8 + 0.2 * math.sin(t * 1.3))
        v += extra * 14 * math.sin(2 * math.pi * (x - x0) / 18 - t * 30)
        (p.moveTo if i == 0 else p.lineTo)(x, y + v)
    c.drawPath(p, P(color=col(colr, 90), stroke=22, blur=8))
    c.drawPath(p, P(color=col(colr), stroke=9))

def breath_arrows(c, x, y, t, inward, k=1.0):
    """Little air arrows at the cat's nose: inward=True points them into the nose."""
    for i in range(3):
        u = (t * 1.4 + i / 3) % 1
        al = int(230 * math.sin(u * math.pi) * k)
        if inward:
            xx = lerp(x + 200, x + 20, u)
            arrow(c, xx + 50, y, xx, y, colr=SKYB, w=10, alpha=al)
        else:
            xx = lerp(x + 20, x + 200, u)
            arrow(c, xx, y, xx + 50, y, colr=SKYB, w=10, alpha=al)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c); floor_(c)
    loaf_cat(c, 470, 1480, 1.15, t, purr=1.0, eyes=0.35)
    purr_rings(c, 790, 1220, t, k=ease_out(prog(t, 0.1, 0.4)))
    rumble(c, t, 1690 - 60, k=ease_out(prog(t, 0.2, 1.0)), amp=26)
    if t > t1:
        inward = ((t - t1) % 2.4) < 1.2
        breath_arrows(c, 880, 1170, t, inward)
        label_pill(c, 'breathing IN' if inward else 'breathing OUT', 540, 760, size=44,
                   k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.15, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.25, 'pop')]

# ---------- 2: The voice box ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); floor_(c, 1560)
    z = ease_in_out(prog(t, 0.0, 1.4))
    loaf_cat(c, lerp(470, 330, z), 1540, lerp(1.15, 1.45, z), t, purr=1.0, eyes=0.35, throat=prog(t, t0 + 0.6, 0.5))
    S_ = lerp(1.15, 1.45, z); tx, ty = lerp(470, 330, z) + 225 * S_, 1540 - 100 * S_
    label_pill(c, 'VOICE BOX', 540, 700, size=46, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1 - 0.1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        k = ease_back(prog(t, t1, 0.5))
        mx, my = 720, 900
        c.save()
        c.drawLine(tx, ty, mx - 120 * k, my + 150 * k, P(color=col('#ffffff', int(220 * k)), stroke=8))
        c.restore()
        gap = 0.25 + 0.2 * math.sin(t * 2.0)
        magnifier(c, mx, my, 210 * k, lambda cc: (cc.drawRect(skia.Rect(0, 0, W, H), P(color=col('#f0bfa8'))),
                                                     larynx_top(cc, mx, my, 0.72 * k, t, gap=gap)), t)
        label_pill(c, 'two vocal FOLDS', 540, 1660, size=42, k=ease_back(prog(t, t1 + 0.8, 0.4)), fill=NAVY, hi=HOT)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1, 'whoosh'), (t1 + 0.8, 'pop')]

# ---------- 3: Muscles snap them open and shut, both ways ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    f = 2.2  # slow-motion flutter
    ph = 0.5 + 0.5 * math.sin(t * 2 * math.pi * f)
    m = 1.0 if ph > 0.5 else 0.0
    inward = t > t1 and ((t - t1) % 2.4) < 1.2
    larynx_top(c, 540, 1130, 1.25, t, gap=lerp(0.05, 0.6, ph), muscles=m * prog(t, t0 + 0.4, 0.3),
               air=prog(t, t1, 0.4), air_dir=-1 if inward else 1)
    label_pill(c, 'SLOW MOTION', 540, 700, size=38, k=ease_back(prog(t, 0.2, 0.4)), fill=NAVY, hi=GOLD)
    k = ease_back(prog(t, t0 + 1.8, 0.4))
    if k > 0:
        label_pill(c, '~25x per SECOND', 540, 1600, size=44, k=k * (1 - prog(t, t1 - 0.2, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'air IN' if inward else 'air OUT', 540, 1600, size=46, k=ease_back(prog(t, t1 + 0.1, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.2, 'pop'), (t0 + 0.4, 'click'), (t0 + 1.8, 'pop'), (t1 + 0.1, 'whoosh')]

# ---------- 4: AHA – soft pads, like a thick string ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    pk = ease_out(prog(t, t0 + 1.4, 0.6))
    up = ease_in_out(prog(t, t1 - 0.2, 0.8))
    ph = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 1.2)
    larynx_top(c, 540, lerp(1130, 1000, up), lerp(1.25, 0.85, up), t, gap=lerp(0.1, 0.45, ph), pads=pk)
    if pk > 0 and up < 0.5:
        label_pill(c, 'soft PADS', 540, 1600, size=46, k=ease_back(prog(t, t0 + 1.6, 0.4)) * (1 - up * 2), fill=NAVY, hi=GOLD)
    label_pill(c, '2023 discovery', 540, lerp(700, 660, up), size=40, k=ease_back(prog(t, t0 + 0.3, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        kk = ease_out(prog(t, t1 + 0.4, 0.8))
        # thin string (fast, small) vs thick string (slow, big)
        for j, (y, amp, wl, w, lab) in enumerate(((1400, 10, 60, 7, 'thin: HIGH buzz'), (1550, 34, 260, 22, 'thick: LOW rumble'))):
            c.drawCircle(150, y, 12, P(color=col(NAVY))); c.drawCircle(930, y, 12, P(color=col(NAVY)))
            env = lambda x: math.sin(math.pi * (x - 150) / 780)
            p = skia.Path()
            for i in range(121):
                x = lerp(150, 930, i / 120)
                v = amp * env(x) * math.sin(t * (40 if j == 0 else 9))
                (p.moveTo if i == 0 else p.lineTo)(x, y + v * kk)
            c.drawPath(p, P(color=col('#c9a46a' if j else '#7d8aa3'), stroke=w))
            label_pill(c, lab, 540, y - 62, size=32, k=ease_back(prog(t, t1 + 0.5 + 0.3 * j, 0.4)), fill=NAVY, hi=SKYB if j == 0 else HOT)
            c.drawPath(p, P(color=col('#ffffff', 120), stroke=max(2, w * 0.25)))
        label_pill(c, 'like a THICK string', 540, 1690 - 30, size=40, k=ease_back(prog(t, t1 + 1.0, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 1.4, 'sparkle'), (t0 + 1.7, 'ding'), (t1 + 0.4, 'boing'), (t1 + 1.0, 'pop')]

# ---------- 5: Not just happy – a calming signal ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); floor_(c, 1500)
    loaf_cat(c, 400, 1480, 1.0, t, purr=1.0, eyes=0.3)
    purr_rings(c, 670, 1240, t, k=0.9)
    kit = ease_out(prog(t, t1 + 0.2, 0.6))
    if kit > 0:
        loaf_cat(c, lerp(1200, 860, kit), 1490, 0.48, t + 1.3, purr=1.0, eyes=0.15, kitten=True)
    words = [('RELAXED', SKYB), ('NERVOUS', GOLD), ('HURT', HOT)]
    for i, (wd, hc) in enumerate(words):
        k = ease_back(prog(t, t0 + 0.9 + i * 0.75, 0.35)) * (1 - prog(t, t1 - 0.2, 0.3))
        if k > 0: label_pill(c, wd, 260 + i * 280, 760 + (i % 2) * 110, size=40, k=k, fill=NAVY, hi=hc)
    if t > t1:
        label_pill(c, 'a CALMING signal', 540, 760, size=46, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.9 + i * 0.75, 'pop') for i in range(3)] + [(t1 + 0.2, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 6: Wild part – the hidden cry ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c); floor_(c, 1500)
    food_bowl(c, 860, 1500, 0.9, fill=0.0)
    loaf_cat(c, 390, 1480, 0.95, t, purr=1.0, eyes=0.7, head_turn=1.0)
    ex = ease_in_out(prog(t, t0 + 2.0, 0.8))
    rumble(c, t, 800, k=ease_out(prog(t, 0.3, 0.9)), amp=30, wl=150, extra=ex)
    if ex > 0:
        label_pill(c, 'a hidden CRY', 540, 940, size=44, k=ease_back(prog(t, t0 + 2.2, 0.4)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'harder to IGNORE', 540, 1660, size=44, k=ease_back(prog(t, t1 + 1.4, 0.4)), fill=NAVY, hi=GOLD)
        c.save(); c.translate(860, 1300); c.rotate(8 * math.sin((t - t1) * 6) * (1 - prog(t, t1 + 2.0, 1.0)))
        text_block(c, '?', 0, 0, size=110, fill='#ffffff', hi='#ffffff', stroke=NAVY, alpha=int(255 * prog(t, t1 + 0.3, 0.3)))
        c.restore()

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.3, 'whoosh'), (t0 + 2.0, 'sparkle'), (t0 + 2.2, 'pop'), (t1 + 0.3, 'boing'), (t1 + 1.4, 'pop')]

# ---------- 7: Outro ----------
def s7(c, t, D, cues):
    bg(c); floor_(c)
    loaf_cat(c, 470, 1480, 1.05, t, purr=1.0, eyes=0.3)
    purr_rings(c, 760, 1240, t, k=0.8)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'a BUZZ both ways', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: why SODA fizzes', 540, 820, size=42, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s7_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do cats purr?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why do cats purr?', 'Why do cats PURR?'),
            ("It's one long buzz, that keeps going even while they breathe in.", 'Even breathing IN')], tail=0.6),
        dict(name='voicebox', draw=s2, sfx_fn=s2_sfx, lines=[
            ('The purr comes from the voice box, in the throat.', 'The VOICE BOX'),
            ('Inside sit two vocal folds, like a pair of curtains.', 'Two vocal FOLDS')], tail=0.6),
        dict(name='flutter', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Tiny muscles snap them open and shut, about twenty-five times a second.', '25 times a SECOND'),
            ('Air rattles through on the way in, and on the way out.', 'IN and OUT')], tail=0.8),
        dict(name='pads', draw=s4, sfx_fn=s4_sfx, lines=[
            ('In 2023, scientists found something extra: soft pads inside the folds.', 'Soft PADS inside'),
            ('Heavy folds wobble slowly, like a thick guitar string. That makes the deep rumble.', 'A deep RUMBLE')], tail=0.8),
        dict(name='calm', draw=s5, sfx_fn=s5_sfx, lines=[
            ("Cats don't only purr when they're happy. Also when they're nervous, or hurt.", 'Not just HAPPY'),
            ('Kittens purr while they nurse. It seems to say: all good, stay close.', 'A CALMING signal')], tail=0.6),
        dict(name='wild', draw=s6, sfx_fn=s6_sfx, lines=[
            ("Here's the wild part: some cats hide a cry inside their purr, when they want food.", 'A hidden CRY'),
            ('It works a bit like a baby crying, and people find it harder to ignore.', 'Harder to IGNORE')], tail=0.8),
        dict(name='outro', draw=s7, sfx_fn=s7_sfx, lines=[
            ('So a purr is a buzzing voice box, running both ways.', 'A BUZZ both ways'),
            ('Next: why soda fizzes.', 'Next: why SODA fizzes'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
