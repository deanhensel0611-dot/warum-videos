"""Episode 97 (EN, general audience): Why do knuckles crack?
Facts checked (Wikipedia "Joint cracking" incl. Kawchuk et al. 2015 real-time MRI, 2018 collapse model, 2011 study of
215 people, Unger's self-experiment; Novant Health "Cracking knuckles"):
- A knuckle sits in a capsule filled with synovial fluid that holds dissolved gas. Pulling or bending separates the
  joint surfaces, pressure drops and a gas cavity forms.
- 2015 real-time MRI: the cavity was still there after the crack, suggesting the sound comes from its formation; a
  2018 model argues a (partial) collapse makes it. Still debated.
- About 20 minutes before the same joint can crack again (gas goes back into the fluid).
- No good evidence that it causes arthritis (e.g. 2011 study, 215 people aged 50-89). One doctor cracked only his left
  hand for over 50 years; neither hand developed arthritis. Pain or swelling is different and should be checked.

Treatment:
1. Candidates: (a) myth -> truth about arthritis; (b) inside-the-joint journey; (c) "slow motion of one pop".
   Chosen: (a) frames it, (c) is the middle: one pull, frame by frame.
2. Arc: claim (no arthritis) -> capsule and fluid -> pull -> pressure drops -> bubble (turn / aha) -> MRI -> debate and
   reload time -> one-hand experiment -> the hand from the hook.
3. Benchmark: medical 3D animations of joints and soda-bottle demonstrations - learn the slow-motion cut-away; copy no
   figures.
4. Signature shot: the two bones slide apart and a bubble snaps into existence between them with a ring of light
   (scene 4, signature=True).
5. Camera plan: s1 pull, s2 push into the capsule, s3 tilt, s4 punch on the pop, s5 push, s6 pan, s7 still (breath),
   s8 pull.
6. Not yesterday's film: ep_096 opened on a skate gliding over a rink; this opens on two hands.
Experiment E4: scene 1 opens with the surprising claim, the question comes second.
"""
import math, random
import skia
from lib import *

NAVY = '#1b2a4a'; GOLD = '#ffd23f'; HOT = '#ff5c85'; SKYB = '#2f9bff'

def bg(c, a='#e8f3ff', b='#ffffff'): sky(c, a, b)

def cross_mark(c, x, y, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.drawCircle(0, 0, 80, P(color=col('#35b558')))
    p = skia.Path(); p.moveTo(-36, 2); p.lineTo(-10, 30); p.lineTo(40, -28)
    c.drawPath(p, P(color=col('#ffffff'), stroke=22))
    c.restore()

def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c, '#8fd0ff', '#eef8ff'); sunbeams(c, 540, 1150, t, a=40)
    bend = max(0, math.sin(t * 3.2))
    plain_hand(c, 310, 1200 - 14 * bend, 1.12, flip=True, crack=bend ** 3, t=t)
    plain_hand(c, 730, 1200, 1.12)
    if t > t1:
        for i in range(3):
            v = (t * 1.6 + i / 3) % 1
            c.drawCircle(280, 1090, 40 + 190 * v, P(color=col(HOT, int(220 * (1 - v))), stroke=9))
        k = ease_back(prog(t, t1 + 0.2, 0.4))
        c.save(); c.translate(540, 870); c.scale(k, k); c.rotate(-6)
        text_block(c, 'POP!', 0, 0, size=130, fill=HOT, hi=HOT, stroke='#ffffff')
        c.restore()
    stage_pill(c, 'ARTHRITIS?', t, 0.5, t1, size=56)
    cross_mark(c, 800, 690, ease_back(prog(t, 1.6, 0.4)) * (1 - prog(t, t1 - 0.2, 0.2)))

def s1_sfx(D, cues):
    return [(0.05, 'whoosh'), (0.5, 'pop'), (1.6, 'sparkle'), (cues[1]['start'] + 0.2, 'boing')]

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#fff0f4', '#ffffff')
    k = ease_back(prog(t, t0 + 0.1, 0.5))
    joint_section(c, 540, 1180, 1.3 * max(k, 0.01), gap=0.0, t=t)
    if t > t1:
        for i in range(12):
            u = ((t - t1) * 0.35 + i / 12) % 1
            x = 540 + math.cos(u * 6.28) * 150; y = 1180 + math.sin(u * 6.28) * 36 + (i % 3 - 1) * 14
            r = 10 * ease_back(prog(t, t1 + 0.2 + i * 0.05, 0.3))
            if r > 0.5:
                c.drawCircle(x, y, r + 4, P(color=col('#ffffff'))); c.drawCircle(x, y, r, P(color=col(SKYB)))
    stage_pill(c, 'a sealed CAPSULE', t, t0 + 0.5, t1, hi=HOT)
    stage_pill(c, 'dissolved GAS', t, t1 + 0.4, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t1 + 0.4, 'sparkle')]

def gauge_bar(c, x, y, level):
    c.drawRoundRect(skia.Rect(x - 42, y - 300, x + 42, y + 300), 42, 42, P(color=col('#ffffff')))
    c.drawRoundRect(skia.Rect(x - 42, y - 300, x + 42, y + 300), 42, 42, P(color=col(NAVY), stroke=8))
    h = 560 * level
    c.drawRoundRect(skia.Rect(x - 28, y + 286 - h, x + 28, y + 286), 26, 26, P(color=col(HOT if level > 0.5 else SKYB)))

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    gap = ease_in_out(prog(t, t0 + 0.9, 1.4))
    joint_section(c, 440, 1180, 1.2, gap=gap, t=t)
    if t0 + 0.9 < t:
        for sg in (-1, 1):
            y0 = 1180 + sg * 380
            arrow(c, 440, y0, 440, y0 + sg * 110, colr=HOT, w=26)
    drop = ease_in_out(prog(t, t1 + 0.3, 0.7))
    gauge_bar(c, 850, 1180, lerp(0.85, 0.2, drop))
    stage_pill(c, 'pressure', t, t0 + 0.4, x=850, y=830, size=38)
    stage_pill(c, 'PULL or BEND', t, t0 + 0.6, t1, x=440, hi=HOT)
    stage_pill(c, 'it DROPS fast', t, t1 + 0.5, x=440, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.9, 'whoosh'), (t1 + 0.5, 'click')]

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#1f2c55', '#34457a')
    pop_t = t0 + 2.0
    gap = lerp(0.55, 1.0, ease_in_out(prog(t, t0 + 0.3, 1.6)))
    b = ease_back(prog(t, pop_t, 0.25), 2.6)
    if t < t1:
        joint_section(c, 540, 1180, 1.4, gap=gap, bubble=b, t=t)
        u = prog(t, pop_t, 0.7)
        if 0 < u < 1:
            c.drawCircle(540, 1180, 90 + 430 * u, P(color=col(GOLD, int(255 * (1 - u))), stroke=18))
    else:
        k = ease_in_out(prog(t, t1, 0.5))
        c.save(); c.translate(-240 * k, 0); joint_section(c, 540, 1190, 1.4 - 0.45 * k, gap=1.0, bubble=1.0, t=t); c.restore()
        sk = ease_back(prog(t, t1 + 0.2, 0.5))
        soda_bottle(c, 800, 1480, 0.95 * max(sk, 0.01), t, cap=prog(t, t1 + 0.9, 0.5), fizz=prog(t, t1 + 0.9, 0.6))
    stage_pill(c, 'gas RUSHES out', t, t0 + 0.6, pop_t, hi=SKYB)
    stage_pill(c, 'POP!', t, pop_t, t1, size=84, hi=HOT)
    stage_pill(c, 'like SODA', t, t1 + 0.4, size=56)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 2.0, 'ding'), (t1 + 0.2, 'whoosh'), (t1 + 0.9, 'pop'), (t1 + 1.1, 'sparkle')]

def scanner(c, x, y, t):
    c.drawCircle(x, y, 420, P(color=col('#dfe6f2')))
    c.drawCircle(x, y, 420, P(color=col('#8d9ab8'), stroke=14))
    c.drawCircle(x, y, 325, P(color=col('#10141f')))
    c.drawCircle(x, y, 325, P(color=col('#5b6682'), stroke=16))
    for i in range(3):
        a = t * 2.2 + i * 2.09
        c.drawArc(skia.Rect(x - 374, y - 374, x + 374, y + 374), math.degrees(a), 34, False, P(color=col(SKYB), stroke=16))

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#eef2fa', '#ffffff')
    scanner(c, 540, 1190, t)
    c.save(); clip = skia.Path(); clip.addCircle(540, 1190, 316); c.clipPath(clip, doAntiAlias=True)
    cyc = ((t - t0) % 2.6) / 2.6
    if t < t1:
        gap = ease_in_out(prog(cyc, 0.1, 0.5)); b = 1.0 if cyc > 0.55 else 0.0
    else:
        gap, b = 1.0, 1.0
    joint_section(c, 540, 1190, 0.85, gap=gap, bubble=b, t=t, mono=True)
    c.restore()
    if t > t1:
        u = (t * 1.1) % 1
        c.drawCircle(540, 1190, 80 + 60 * u, P(color=col(GOLD, int(255 * (1 - u))), stroke=10))
    stage_pill(c, 'live MRI, 2015', t, t0 + 0.6, t1, y=690, hi=SKYB)
    stage_pill(c, 'still THERE', t, t1 + 0.4, size=56)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 1.45, 'click'), (t1 + 0.4, 'pop')]

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#f2f6ff', '#ffffff')
    if t < t1:
        for i, (x, nm) in enumerate(((290, 'bubble FORMS'), (790, 'bubble COLLAPSES'))):
            k = ease_back(prog(t, t0 + 0.2 + i * 0.6, 0.4))
            if k <= 0: continue
            cyc = (t * 0.9) % 1
            r = 130 * (cyc if i == 0 else 1 - 0.6 * cyc)
            c.drawCircle(x, 1150, 175 * k, P(color=col(GOLD, 70)))
            c.drawCircle(x, 1150, max(r, 4) * k, rad(x, 1150, max(r, 4), [col('#ffffff'), col('#9fd6ff')]))
            c.drawCircle(x, 1150, max(r, 4) * k, P(color=col(SKYB), stroke=10))
            if i == 1:
                for j in range(6):
                    an = j * math.pi / 3
                    c.drawLine(x + math.cos(an) * (r + 50), 1150 + math.sin(an) * (r + 50), x + math.cos(an) * (r + 18), 1150 + math.sin(an) * (r + 18), P(color=col(HOT), stroke=10))
            stage_pill(c, nm, t, t0 + 0.3 + i * 0.6, x=x, y=1400, size=36)
        stage_pill(c, 'which SOUND?', t, t0 + 0.4, t1, hi=HOT)
    else:
        sweep = prog(t, t1 + 0.3, max(0.8, D - t1 - 1.0))
        x, y = 540, 1180
        c.drawCircle(x, y, 300, P(color=col('#ffffff'))); c.drawCircle(x, y, 300, P(color=col(NAVY), stroke=16))
        c.drawArc(skia.Rect(x - 250, y - 250, x + 250, y + 250), -90, 120 * sweep, True, P(color=col(SKYB, 150)))
        for i in range(12):
            a = i * math.pi / 6
            c.drawLine(x + math.cos(a) * 258, y + math.sin(a) * 258, x + math.cos(a) * 285, y + math.sin(a) * 285, P(color=col(NAVY), stroke=10))
        a = math.radians(-90 + 120 * sweep)
        c.drawLine(x, y, x + math.cos(a) * 225, y + math.sin(a) * 225, P(color=col(HOT), stroke=18))
        c.drawCircle(x, y, 26, P(color=col(NAVY)))
        stage_pill(c, 'gas DISSOLVES again', t, t1 + 0.3, hi=SKYB)
        stage_pill(c, '~20 min', t, t1 + 0.8, y=1570, size=60)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'pop'), (t0 + 0.8, 'pop'), (t1, 'whoosh'), (t1 + 0.8, 'click')]

def s7(c, t, D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    bg(c, '#fdf6e3', '#ffffff')
    if t < t2:
        bend = max(0, math.sin(t * 3.4)) if t < t1 else 0.0
        plain_hand(c, 310, 1180 - 12 * bend, 1.0, flip=True, crack=bend ** 3, t=t)
        plain_hand(c, 750, 1180, 1.0)
        stage_pill(c, 'LEFT: cracked', t, t0 + 0.8, x=310, y=1560, size=40, hi=HOT)
        stage_pill(c, 'RIGHT: not', t, t0 + 1.6, x=750, y=1560, size=40, hi=SKYB)
        cross_mark(c, 310, 826, ease_back(prog(t, t1 + 0.3, 0.4)))
        cross_mark(c, 750, 826, ease_back(prog(t, t1 + 0.7, 0.4)))
        stage_pill(c, '50+ YEARS', t, t0 + 0.6, t1, size=60)
        stage_pill(c, 'no ARTHRITIS', t, t1 + 0.3, size=56)
    else:
        plain_hand(c, 540, 1180, 1.25, flip=False)
        for i in range(2):
            v = (t * 1.2 + i / 2) % 1
            c.drawCircle(508, 1095, 30 + 130 * v, P(color=col(HOT, int(230 * (1 - v))), stroke=10))
        stage_pill(c, 'PAIN or SWELLING?', t, t2 + 0.1, size=50)
        stage_pill(c, 'ask a DOCTOR', t, t2 + 0.9, y=1590, size=50, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1, t2 = cues[0]['start'], cues[1]['start'], cues[2]['start']
    return [(0.05, 'whoosh'), (t0 + 0.8, 'pop'), (t0 + 1.6, 'pop'), (t1 + 0.3, 'sparkle'), (t2, 'whoosh'), (t2 + 0.9, 'pop')]

def s8(c, t, D, cues):
    bg(c, '#8fd0ff', '#eef8ff'); sunbeams(c, 540, 1150, t, a=40)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    if t < cues[1]['start']:
        joint_section(c, 540, 1190, 1.15, gap=0.8, bubble=0.9 + 0.1 * math.sin(t * 4), t=t)
        stage_pill(c, 'gas, not GRINDING', t, cues[0]['start'] + 0.3, cues[1]['start'], size=48)
    else:
        sky(c, '#0b1036', '#3b3f8f'); stars(c, t, 4, 40, y1=1700)
        for i, ex in enumerate((420, 660)):
            blink = 1 - max(0, 1 - abs((t % 2.4) - 1.2) * 9)
            c.drawCircle(ex, 1150, 130, rad(ex, 1150, 130, [col('#b6ff7a', 180), col('#b6ff7a', 0)]))
            c.drawOval(skia.Rect(ex - 70, 1150 - 48 * blink - 2, ex + 70, 1150 + 48 * blink + 2), P(color=col('#d8ff8a')))
            c.drawOval(skia.Rect(ex - 14, 1150 - 44 * blink, ex + 14, 1150 + 44 * blink), P(color=col('#0b1036')))
    follow_button(c, t, cues[2]['start'], y=1560)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do knuckles crack?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.16), lines=[
            ("Cracking your knuckles won't give you arthritis, studies suggest.", 'Probably NO arthritis'),
            ('So what is that loud pop?', 'So what is the POP?')], tail=0.6),
        dict(name='capsule', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.05), lines=[
            ('Each knuckle sits in a sealed capsule full of slippery fluid.', 'A capsule full of FLUID'),
            ('That fluid oils the joint, and it holds dissolved gas.', 'It holds dissolved GAS')], tail=0.6),
        dict(name='pull', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='tilt', amount=0.05), lines=[
            ('Pull or bend the finger, and the bones move apart.', 'The bones move APART'),
            ('Inside, the pressure suddenly drops.', 'Pressure DROPS')], tail=0.6),
        dict(name='aha', draw=s4, sfx_fn=s4_sfx, signature=True, cam=dict(kind='punch', amount=0.08, start=2.3, dur=0.35), lines=[
            ('Gas rushes out of the fluid and forms a bubble. Pop!', 'A BUBBLE forms: POP!'),
            ('A bit like opening a bottle of soda.', 'Like opening SODA')], tail=1.0),
        dict(name='mri', draw=s5, sfx_fn=s5_sfx, ambience=None, cam=dict(kind='push', amount=0.05), lines=[
            ('In 2015, scientists filmed it live inside an M R I scanner.', 'Filmed in an MRI'),
            ('The bubble was still there after the crack.', 'The bubble STAYS')], tail=0.6),
        dict(name='debate', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='pan', amount=0.05), lines=[
            ('Whether forming or collapsing makes the noise is still debated.', 'Still DEBATED'),
            ('Then the gas needs about twenty minutes to dissolve again.', 'Reload: about 20 MINUTES')], tail=0.6),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='still'), lines=[
            ("Here's the wild part: one doctor cracked only his left hand for over fifty years.", 'Only the LEFT hand'),
            ('Neither hand got arthritis.', 'NEITHER got arthritis'),
            ('Pain or swelling is different, so get that checked.', 'Pain? Get it CHECKED')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1), lines=[
            ('That pop is gas in your joint, not bones grinding.', 'GAS, not grinding'),
            ("Next: why cats' eyes shine in the dark.", "Next: cats' EYES"),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.4),
    ])
