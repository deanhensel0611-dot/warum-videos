"""Episode 94 (EN, general audience): Why do we have fingerprints?
Facts checked (Glover et al., Cell 2023 "The developmental basis of fingerprint pattern formation and variation" via
Science News "How fingerprints form was a mystery - until now"; Wikipedia "Fingerprint"; Warman & Ennos 2009,
J. Exp. Biol. on fingerprint friction; Henneberg et al. 1997 on koala prints):
- Ridges start forming around the 13th week of pregnancy and are set around the 15th ("about three months in").
- Ridges spread as waves from a few starting points (pad centre, under the nail, lowest crease), WNT/EDAR/BMP Turing
  pattern; small differences steer them - even identical twins have different fingerprints.
- Function is debated: on smooth glass the ridges REDUCE contact area; they may help grip rough or wet things and they
  amplify vibrations as a fingertip slides over a surface, which nerve endings pick up (fine texture).
- Koalas have fingerprints remarkably similar to human ones.

Treatment:
1. Candidates: (a) timeline from womb to adult; (b) myth -> truth: "they're for grip" broken by the glass close-up;
   (c) comparison of prints (twins, koala). Chosen: (b) as the spine with the growth waves of (a) as the setup.
2. Arc: claim (made before birth) -> waves build the print -> twins differ -> grip myth -> vibrations (turn / aha) ->
   koala -> ending on the same fingertip as the hook.
3. Benchmark: macro photography of skin and high-quality developmental-biology animations - learn the slow, clear
   growth and the side-view cut; copy no figures or designs.
4. Signature shot: the side-view fingertip slides over a bumpy surface, the ridges ring like a comb, waves travel up
   into nerve endings (scene 5, signature=True).
5. Camera plan: s1 pull (from a detail to the whole fingertip), s2 push (watch the waves), s3 pan (compare twins),
   s4 punch (the glass surprise), s5 punch on the signal, s6 tilt (down into wet grooves), s7 still (koala, breath),
   s8 pull.
6. Not yesterday's film: ep_093 opened on a meadow with a bee; this opens on a huge fingertip.
Experiment E4: scene 1 opens with the surprising claim, the question comes second.
"""
import math, random
import skia
from lib import *

NAVY = '#1b2a4a'; GOLD = '#ffd23f'; HOT = '#ff5c85'; SKYB = '#2f9bff'

def bg(c, top='#dff0ff', bot='#ffffff'):
    sky(c, top, bot)

def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c, '#8fd0ff', '#eef8ff'); sunbeams(c, 540, 1100, t, a=45)
    print_finger(c, 540, 1180, 1.22 + 0.02 * math.sin(t), ridges=1.0)
    u = (t * 0.55) % 1
    c.drawOval(skia.Rect(540 - 300 * u, 1150 - 360 * u, 540 + 300 * u, 1150 + 360 * u), P(color=col(GOLD, int(210 * (1 - u))), stroke=10))
    stage_pill(c, 'ready before BIRTH', t, 0.6, t1)
    stage_pill(c, 'but WHY?', t, t1 + 0.1, size=60)

def s1_sfx(D, cues):
    return [(0.05, 'whoosh'), (0.6, 'pop'), (cues[1]['start'] + 0.1, 'pop')]

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#fff0f4', '#ffffff')
    k = prog(t, t0 + 0.8, max(2.0, D - t0 - 1.8))
    print_finger(c, 540, 1190, 1.2, seeds_k=k)
    stage_pill(c, 'about WEEK 13', t, t0 + 0.4, t1, hi=HOT)
    stage_pill(c, 'THREE starting spots', t, t1 + 0.2, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t0 + 0.9, 'sparkle'), (t1 + 0.2, 'pop'), (t1 + 0.6, 'whoosh')]

def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#e8f3ff', '#ffffff')
    k = prog(t, t0 + 0.3, 2.0)
    if t < t1:
        print_finger(c, 540, 1170, 1.05, variant=1, seeds_k=k)
    else:
        u = ease_in_out(prog(t, t1, 0.6))
        print_finger(c, lerp(540, 290, u), 1130, lerp(1.05, 0.7, u), variant=1)
        print_finger(c, lerp(1300, 790, u), 1130, 0.7, variant=4)
        stage_pill(c, 'twin A', t, t1 + 0.6, x=290, y=1590, size=42)
        stage_pill(c, 'twin B', t, t1 + 0.9, x=790, y=1590, size=42)
        if t > t1 + 1.6:
            kk = ease_back(prog(t, t1 + 1.6, 0.45))
            c.save(); c.translate(540, 900); c.scale(kk, kk)
            c.drawCircle(0, 0, 62, P(color=col(HOT)))
            text_block(c, '≠', 0, -4, size=90, fill='#ffffff', hi='#ffffff', stroke=HOT)
            c.restore()
    stage_pill(c, 'growing RIDGES', t, t0 + 0.4, t1)
    stage_pill(c, 'same DNA', t, t1 + 0.3, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'pop'), (t1, 'whoosh'), (t1 + 0.6, 'click'), (t1 + 0.9, 'click'), (t1 + 1.6, 'pop')]

def glass(c, y, a=255):
    c.drawRoundRect(skia.Rect(90, y, 990, y + 130), 26, 26, lin(c, (0, y, 0, y + 130), [col('#d8f2ff', a), col('#9fd4f5', a)]))
    c.drawRoundRect(skia.Rect(90, y, 990, y + 130), 26, 26, P(color=col('#3a7fb8', a), stroke=6))
    for x in (170, 610):
        c.drawLine(x, y + 108, x + 90, y + 24, P(color=col('#ffffff', 190), stroke=16))

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#eef4ff', '#ffffff')
    down = ease_in_out(prog(t, t0 + 0.9, 0.9))
    y = lerp(1150, 1340, down)
    skin_profile(c, 130, 950, y, t, n=6, height=380, amp=85)
    glass(c, 1346)
    if t > t1:
        for i in range(6):
            k = ease_back(prog(t, t1 + 0.3 + i * 0.12, 0.3))
            if k > 0:
                x = 130 + (i + 0.5) * 820 / 6
                c.drawRoundRect(skia.Rect(x - 30 * k, 1332, x + 30 * k, 1352), 10, 10, P(color=col(HOT)))
        stage_pill(c, 'only the TIPS touch', t, t1 + 0.5)
    stage_pill(c, 'finger on GLASS', t, t0 + 0.3, t1)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 1.8, 'click'), (t1 + 0.3, 'pop'), (t1 + 0.55, 'pop'), (t1 + 0.8, 'pop')]

def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#1f2c55', '#34457a')
    slide = math.sin(max(0, t - t0 - 0.4) * 1.5) * 110
    moving = 1.0 if t > t0 + 0.4 else 0.0
    shake = moving * 5 * math.sin(t * 45)
    # bumpy surface
    p = skia.Path(); p.moveTo(0, 1700); p.lineTo(0, 1440)
    for i in range(0, 1081, 30):
        p.quadTo(i + 15, 1372, i + 30, 1440)
    p.lineTo(1100, 1700); p.close()
    c.drawPath(p, lin(c, (0, 1390, 0, 1650), [col('#ffd23f'), col('#c98f16')]))
    skin_profile(c, 190, 850, 1398 + shake * 0.4, t, n=5, shift=slide, height=620, amp=80)
    # vibration arcs at the contact
    for i in range(5):
        x = 190 + (i + 0.5) * 132 + slide
        for j in range(3):
            u = (t * 2.2 + j / 3 + i * 0.17) % 1
            r = 30 + 90 * u
            c.drawArc(skia.Rect(x - r, 1380 - r, x + r, 1380 + r), 222, 96, False, P(color=col(SKYB, int(255 * (1 - u) * moving)), stroke=12))
    # nerve endings and signal
    sig = prog(t, t1 + 0.1, 0.5)
    for i, nx in enumerate((300, 540, 780)):
        x = nx + slide * 0.35
        pth = skia.Path(); pth.moveTo(x, 1130); pth.cubicTo(x - 40, 1040, 540 - 30, 990, 540, 830)
        c.drawPath(pth, P(color=col(GOLD, 90 + int(150 * sig)), stroke=10))
        c.drawCircle(x, 1135, 30 + 6 * sig * math.sin(t * 8 + i), P(color=col(GOLD, 255)))
        if sig > 0:
            u = (t * 1.3 + i * 0.31) % 1
            meas = skia.PathMeasure(pth, False)
            pos = meas.getPosTan(meas.getLength() * u)
            if pos: c.drawCircle(pos[0].x(), pos[0].y(), 20, rad(pos[0].x(), pos[0].y(), 20, [col('#ffffff'), col(HOT, 0)]))
    stage_pill(c, 'NERVE endings', t, t1 + 0.4, y=690)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 1.2, 'ding')]

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c, '#e6f6ff', '#ffffff')
    skin_profile(c, 130, 950, 1250, t, n=5, height=340, amp=130)
    c.drawRoundRect(skia.Rect(90, 1256, 990, 1420), 20, 20, lin(c, (0, 1256, 0, 1420), [col('#8b93a6'), col('#5c6377')]))
    rnd = random.Random(4)
    for i in range(60):
        c.drawCircle(rnd.uniform(110, 970), rnd.uniform(1280, 1400), rnd.uniform(4, 10), P(color=col('#b9c0d0', 160)))
    # water running along the grooves
    k = prog(t, t0 + 0.5, 0.6)
    for i in range(6):
        gx = 130 + i * 164
        for j in range(3):
            u = (t * 0.9 + j / 3 + i * 0.13) % 1
            r = (20 - 5 * u) * k
            if r > 1: c.drawCircle(gx + 12 * math.sin(u * 5), 1240 - 90 * u, r, rad(gx - 6, 1234 - 90 * u, r * 1.6, [col('#ffffff'), col(SKYB, 220)]))
    stage_pill(c, 'WET and rough things', t, t0 + 0.5, t1, hi=SKYB)
    if t > t1:
        for i, (lab_, x) in enumerate((('GRIP?', 300), ('TOUCH?', 780))):
            stage_pill(c, lab_, t, t1 + 0.4 + 0.3 * i, x=x, y=1540, size=56)
        tilt = math.sin((t - t1) * 2.6) * 60
        c.drawLine(300, 1470 + tilt * 0.4, 780, 1470 - tilt * 0.4, P(color=col(NAVY), stroke=12))

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'sparkle'), (t1 + 0.4, 'pop'), (t1 + 0.7, 'pop')]

def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#cdeeff', '#f4fbff')
    # trunk and branch
    c.drawRoundRect(skia.Rect(-60, 1470, 1140, 1540), 35, 35, P(color=col('#8a6242')))
    c.drawRoundRect(skia.Rect(30, 640, 130, 1900), 40, 40, P(color=col('#7a553a')))
    for i, (lx, ly) in enumerate(((150, 700), (90, 620), (200, 1600), (900, 1560), (990, 1500))):
        c.save(); c.translate(lx, ly); c.rotate(-30 + 25 * i + 4 * math.sin(t * 2 + i))
        c.drawOval(skia.Rect(-70, -24, 70, 24), P(color=col('#4fae5a'))); c.restore()
    k = ease_back(prog(t, t0 + 0.2, 0.6))
    slide = ease_in_out(prog(t, t1, 0.6))
    koala(c, lerp(560, 360, slide), lerp(1100, 1120, slide), lerp(1.15, 0.85, slide) * max(k, 0.01), t)
    if t > t1 + 0.3:
        m = ease_back(prog(t, t1 + 0.3, 0.5))
        def inner(cc):
            cc.drawRect(skia.Rect(0, 0, W, H), P(color=col('#f2c9a6')))
            print_finger(cc, 760, 930, 0.95, variant=2, skin='#c9ced4', ridge='#4c535e')
        magnifier(c, 760, 930, 185 * m, inner, t)
        def inner2(cc):
            cc.drawRect(skia.Rect(0, 0, W, H), P(color=col('#f2c9a6')))
            print_finger(cc, 760, 1330, 0.95, variant=3)
        magnifier(c, 760, 1330, 185 * ease_back(prog(t, t1 + 0.8, 0.5)), inner2, t)
        stage_pill(c, 'koala', t, t1 + 0.9, x=700, y=1105, size=36)
        stage_pill(c, 'you', t, t1 + 1.3, x=700, y=1525, size=36)
    stage_pill(c, 'a KOALA', t, t0 + 0.5, t1)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'boing'), (t1 + 0.3, 'pop'), (t1 + 0.8, 'pop')]

def s8(c, t, D, cues):
    bg(c, '#8fd0ff', '#eef8ff'); sunbeams(c, 540, 1100, t, a=45)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    print_finger(c, 540, 1180, 1.0)
    stage_pill(c, 'made in the WOMB, built to FEEL', t, cues[0]['start'] + 0.3, cues[1]['start'], size=40)
    if t > cues[1]['start']:
        glow_star(c, 850, 900, 80 * ease_back(prog(t, cues[1]['start'] + 0.3, 0.4)), glow=1.0, t=t, rot=12 * math.sin(t * 2), alpha=int(255 * fo))
    follow_button(c, t, cues[2]['start'], y=1560)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do we have fingerprints?',
    music=False, faces=False,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.18), lines=[
            ('Your fingerprints were finished before you were born.', 'Made BEFORE you were BORN'),
            ('So why do you even have them?', 'So WHY have them?')], tail=0.6),
        dict(name='waves', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.05), lines=[
            ('About three months into pregnancy, the skin starts folding into ridges.', 'Skin folds into RIDGES'),
            ('They spread like waves from three spots on each fingertip.', 'Spreading like WAVES')], tail=0.6),
        dict(name='twins', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='pan', amount=0.07), lines=[
            ('Tiny differences in growth steer those waves.', 'Tiny differences STEER them'),
            ('So even identical twins get different prints.', 'Even TWINS differ')], tail=0.8),
        dict(name='grip', draw=s4, sfx_fn=s4_sfx, cam=dict(kind='punch', amount=0.07, start=4.0, dur=0.5), lines=[
            ('You might think they are just for grip.', 'Just for GRIP?'),
            ('But on smooth glass, ridges actually touch less surface, not more.', 'On GLASS: LESS contact')], tail=0.8),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='push', amount=0.07), lines=[
            ('Slide a finger, and the ridges set off tiny vibrations.', 'Ridges make VIBRATIONS'),
            ('Nerve endings pick them up, so you can feel fine textures.', 'You FEEL fine textures')], tail=1.0),
        dict(name='wet', draw=s6, sfx_fn=s6_sfx, ambience='water', cam=dict(kind='tilt', amount=0.06), lines=[
            ('They may also help you hold wet or rough things.', 'Help with WET and ROUGH'),
            ('Scientists still debate which job matters most.', 'Scientists still DEBATE')], tail=0.6),
        dict(name='koala', draw=s7, sfx_fn=s7_sfx, ambience='forest', cam=dict(kind='still'), lines=[
            ("Here's the wild part: koalas have fingerprints too.", 'KOALAS have them TOO'),
            ('And theirs look so much like ours that they are hard to tell apart.', 'HARD to tell apart')], tail=1.1),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1), lines=[
            ('Ridges made in the womb, built to feel and hold.', 'Made to FEEL and HOLD'),
            ('Next: why glow stickers glow.', 'Next: GLOW stickers'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.4),
    ])
