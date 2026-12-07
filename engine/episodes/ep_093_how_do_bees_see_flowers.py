"""Episode 93 (EN, general audience): How do bees see flowers?
Facts checked (Nature News "Bumblebees sense electric fields in flowers" (Clarke et al., Science 2013); National
Geographic "Bees can sense the electric fields of flowers"; NPR "Honey, It's Electric: Bees Sense Charge On
Flowers"; Science Friday segment; general references on bee vision, e.g. Britannica/US Forest Service "Bee vision"):
- Like us, honeybees have three types of colour receptors, but theirs respond to ultraviolet, blue and green light
  instead of our red, green and blue. Red is hard for them to tell apart and tends to look dark.
- Many flowers carry ultraviolet patterns (nectar guides, "bullseyes") that are invisible to us but visible to bees;
  they point towards the centre where the nectar and pollen are. A UV camera can show them.
- Bee-pollinated flowers are often blue, violet, yellow or white.
- A honeybee's compound eye is made of thousands of tiny units (ommatidia), each with its own lens; the image is
  coarse but very good at detecting motion.
- Bumblebees can detect the weak electric fields around flowers (flowers tend to be negatively charged, flying bees
  positively); a bee's visit changes a flower's field for a short time, which may signal a recent visit.

Treatment:
1. Candidates: (a) "two cameras" - the same meadow shown as we see it vs as a bee sees it; (b) a secret-message
   reveal: an invisible pattern uncovered by a lens; (c) a palette swap of colour channels. Chosen: (b) as the spine
   with (c) as the setup - the hidden bullseye reveal is the strongest "only animation can do this" moment.
2. Arc: a bee crosses a meadow (setup) -> RGB vs UV-B-G -> red goes dark -> a lens reveals hidden patterns ->
   the whole flower flips to bee view and the bee lands on the bullseye (turn / aha) -> compound eye -> electric
   fields -> outro: meadow again, bee flies on (bookend).
3. Benchmark: UV flower photography (e.g. black-eyed Susan in UV) and nature documentaries' "animal vision" sequences
   - learn the split-screen and the lens reveal; don't copy any photo or the documentaries' graphics.
4. Signature shot: the bee-vision lens grows to fill the flower, every petal's base turns dark violet into a bullseye,
   guide lines draw themselves inward and the bee follows them to touch down (scene 5, signature=True).
5. Camera plan: s1 pan (travel with the bee), s2 push (the colour chips), s3 tilt (down to the red flower),
   s4 push (into the lens), s5 punch on the landing, s6 still (compound eye - breath), s7 pull (field reveal),
   s8 pull.
6. Not yesterday's film: ep_092 opened on a balloon over hills; this opens on flowers at eye level with a bee.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
UV = '#8a4dff'

def meadow(c, t, y=1640):
    sky(c, '#8fd0ff', '#eaf7ff')
    clouds(c, t, n=2, y0=820, y1=1000, a=180)
    hills(c, y=y, t=t, trees=False, flowers=False)

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    meadow(c, t)
    for (fx, fy, sc, pc) in [(200, 1330, 0.55, '#ffd23f'), (520, 1260, 0.7, '#b48cff'), (850, 1340, 0.55, '#ffffff'), (380, 1480, 0.45, '#ff5c85'), (720, 1500, 0.45, '#ffd23f')]:
        uv_flower(c, fx, fy, sc, t, petal=pc)
    u = prog(t, 0, D)
    bx = lerp(-80, 760, ease_in_out(u)); by = 1000 + 60 * math.sin(u * 6.28)
    honeybee(c, bx, by, 0.75, t, rot=6 * math.sin(t * 3))
    if t > t1:
        label_pill(c, 'colors we CAN\'T see', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.4, 0.4)), fill=NAVY, hi=UV)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (t1 + 0.4, 'pop')]

# ---------- 2: Three colour receptors ----------
def chip(c, x, y, r, colr, label, k=1.0, glow=False):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    if glow:
        c.drawCircle(0, 0, r * 1.5, rad(0, 0, r * 1.5, [col(colr, 160), col(colr, 0)]))
    c.drawCircle(0, 0, r, rad(-r * 0.3, -r * 0.3, r * 1.5, [col(mix_hx(colr, '#ffffff', 0.4)), col(colr)]))
    c.drawCircle(0, 0, r, P(color=col(NAVY), stroke=6))
    c.restore()
    label_pill(c, label, x, y + r + 60, size=36, k=k, fill=NAVY)

def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#f2f6ff', '#ffffff')
    label_pill(c, 'YOU', 540, 900, size=40, k=ease_back(prog(t, t0 + 0.2, 0.4)), fill=NAVY, hi=SKYB)
    sw = ease_in_out(prog(t, t1 + 0.3, 0.8))
    # red chip drops out, UV chip slides in
    chip(c, 250, 1150 + 500 * ease_in_out(prog(t, t1 + 0.3, 0.6)), 125, '#ff4d5a', 'red', k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1 + 0.6, 0.3)))
    chip(c, 540, 1150, 125, '#5fd35a', 'green', k=ease_back(prog(t, t0 + 0.6, 0.4)))
    chip(c, 830, 1150, 125, SKYB, 'blue', k=ease_back(prog(t, t0 + 0.9, 0.4)))
    if sw > 0:
        chip(c, lerp(-200, 250, sw), 1150, 125, UV, 'ultraviolet', k=1.0, glow=True)
    if t > t1 + 0.4:
        label_pill(c, 'BEE', 540, 1440, size=40, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=UV)
    label_pill(c, 'RED, GREEN, BLUE', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'red OUT, UV in', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=UV)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'pop'), (t0 + 0.6, 'pop'), (t0 + 0.9, 'pop'), (t1 + 0.3, 'whoosh'), (t1 + 0.9, 'pop')]

# ---------- 3: Red looks dark ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    meadow(c, t, y=1700)
    split = ease_in_out(prog(t, t0 + 0.6, 0.8))
    xs = lerp(W, 540, split)
    uv_flower(c, 540, 1180, 0.95, t, petal='#ff3b4a', centre='#3a2a1a', sway=0)
    if split > 0:
        c.save(); c.clipRect(skia.Rect(xs, 600, W, H))
        c.drawRect(skia.Rect(xs, 600, W, H), P(color=col('#20243a', 120)))
        uv_flower(c, 540, 1180, 0.95, t, petal='#3a3640', centre='#1a1a20', sway=0)
        c.restore()
        c.drawLine(xs, 760, xs, 1640, P(color=col('#ffffff'), stroke=8))
        label_pill(c, 'you', 300, 1620, size=40, k=split, fill=NAVY)
        label_pill(c, 'bee', 780, 1620, size=40, k=split, fill=NAVY, hi=UV)
    if t > t1:
        k = ease_back(prog(t, t1 + 0.3, 0.4))
        for i, pc in enumerate([SKYB, UV, GOLD]):
            uv_flower(c, 170 + i * 30, 1000 + i * 120, 0.22 * k, t, petal=pc, stem=False)
    label_pill(c, 'RED looks dark', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'BLUE, PURPLE, YELLOW', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'whoosh'), (t0 + 0.7, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 4: A lens reveals hidden UV patterns ----------
FX, FY, FS = 540, 1160, 1.35

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    meadow(c, t, y=1760)
    uv_flower(c, FX, FY, FS, t, sway=0)
    lk = ease_back(prog(t, t0 + 0.5, 0.5))
    if lk > 0:
        u = ease_in_out(prog(t, t0 + 0.9, max(1.0, D - t0 - 1.4)))
        lx = lerp(330, 720, u); ly = lerp(1000, 1260, u)
        r = 190 * lk
        def inner(cc):
            cc.drawRect(skia.Rect(0, 0, W, H), P(color=col('#2a2240')))
            uv_flower(cc, FX, FY, FS, t, uv=1.0, guides=1.0, sway=0, stem=False)
        magnifier(c, lx, ly, r, inner, t)
        c.save(); c.translate(lx, ly); c.rotate(40)
        c.drawRoundRect(skia.Rect(r + 10, -26, r + 190, 26), 24, 24, P(color=col(NAVY)))
        c.restore()
    label_pill(c, 'HIDDEN patterns', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=UV)
    if t > t1:
        label_pill(c, 'UV camera view', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=UV)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'pop'), (t0 + 0.9, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 5: AHA - bullseye and landing (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    uvk = ease_in_out(prog(t, t0 + 0.3, 1.0))
    sky(c, mix_hx('#8fd0ff', '#2a2240', uvk), mix_hx('#eaf7ff', '#4a3a70', uvk))
    uv_flower(c, FX, FY, FS, t, uv=uvk, guides=ease_in_out(prog(t, t0 + 1.0, 1.0)), sway=0)
    # guide arrows running inward
    gk = prog(t, t0 + 1.2, 0.6)
    if gk > 0:
        for i in range(8):
            a = i * math.pi / 4 + 0.2
            ph = ((t - t0) * 0.8 + i * 0.13) % 1
            r = lerp(300, 90, ph) * FS / 1.35
            c.drawCircle(FX + math.cos(a) * r, FY + math.sin(a) * r, 9, P(color=col('#ffffff', int(220 * gk * (1 - ph)))))
    # bee comes in and lands on the centre
    land = ease_in_out(prog(t, t1 + 0.1, 1.2))
    bx = lerp(980, FX + 10, land); by = lerp(820, FY - 70, land) - 40 * math.sin(land * math.pi)
    honeybee(c, bx, by, 0.6, t, flip=True, fly=1.0 - 0.8 * prog(t, t1 + 1.2, 0.3))
    if land >= 1:
        kk = prog(t, t1 + 1.3, 0.6)
        if 0 < kk < 1:
            c.drawCircle(FX, FY, 80 + 160 * kk, P(color=col(GOLD, int(255 * (1 - kk))), stroke=8))
    label_pill(c, 'a BULLSEYE', 540, 690, size=52, k=ease_back(prog(t, t0 + 1.0, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'land HERE', 540, 690, size=52, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.3, 'sparkle'), (t0 + 1.0, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.3, 'pop'), (t1 + 1.3, 'ding')]

# ---------- 6: The compound eye ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#f2f0ff', '#ffffff')
    k = ease_back(prog(t, t0 + 0.2, 0.6))
    if k > 0:
        c.save(); c.translate(540, 1150); c.scale(k, k)
        bee_eye(c, 0, 0, 260, 360, t=t)
        c.restore()
    # small bee for context
    honeybee(c, 800, 1470, 0.55, t, flip=True, fly=0, legs=True)
    if t > t1:
        mk = ease_out(prog(t, t1 + 0.3, 0.5))
        for i in range(3):
            x = (t - t1) * 420 % 1300 - 150 + i * 80
            arrow(c, x, 1580, x + 60, 1580, colr=HOT, w=12, alpha=int(200 * mk))
    label_pill(c, 'THOUSANDS of lenses', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=UV)
    if t > t1:
        label_pill(c, 'great at MOTION', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'pop'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.3, 'whoosh')]

# ---------- 7: Wild part - electric fields ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    meadow(c, t, y=1700)
    visit = ease_in_out(prog(t, t1 + 0.3, 1.0))
    fx, fy = 470, 1180
    # field rings around the flower
    for i in range(4):
        u = ((t * 0.4 + i / 4) % 1)
        r = 120 + 260 * u
        c.drawCircle(fx, fy, r, P(color=col(SKYB, int(200 * (1 - u) * (1 - 0.75 * visit))), stroke=6))
    uv_flower(c, fx, fy, 0.75, t, petal='#b48cff', sway=0)
    for i in range(6):
        a = i * math.pi / 3 + 0.4
        sx, sy = fx + math.cos(a) * 250, fy + math.sin(a) * 250
        text_block(c, '−', sx, sy, size=46, fill='#ffffff', hi='#ffffff', stroke=SKYB, alpha=int(255 * (1 - 0.7 * visit)))
    # bumblebee hovering nearby with + charge
    bb = 820 + 20 * math.sin(t * 2); by = 940 + 16 * math.cos(t * 2.6)
    honeybee(c, bb, by, 0.55, t, flip=True, bumble=True)
    text_block(c, '+', bb + 10, by - 120, size=50, fill='#ffffff', hi='#ffffff', stroke=HOT)
    label_pill(c, 'a tiny ELECTRIC field', 540, 690, size=46, k=ease_back(prog(t, t0 + 1.2, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'a visit CHANGES it', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 1.2, 'pop'), (t1 + 0.3, 'pop'), (t1 + 0.5, 'sparkle')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    meadow(c, t)
    for (fx, fy, sc, pc) in [(200, 1330, 0.55, '#ffd23f'), (520, 1260, 0.7, '#b48cff'), (850, 1340, 0.55, '#ffffff')]:
        uv_flower(c, fx, fy, sc, t, petal=pc)
    u = prog(t, 0, D)
    honeybee(c, lerp(300, 760, u), 1000 + 40 * math.sin(t * 2), 0.6, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'UV, BULLSEYES, FIELDS', 540, 690, size=42, k=k0, fill=NAVY, hi=UV)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: FINGERPRINTS', 540, 810, size=40, k=kk, fill=NAVY, hi=HOT)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do bees see flowers?',
    music=False, faces=False, ambience='forest',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pan', amount=0.08), lines=[
            ('How do bees actually see flowers?', 'How do BEES see flowers?'),
            ("Not like you do. They see colors we can't.", "They see colors we CAN'T")], tail=0.8),
        dict(name='colors', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='push', amount=0.05), lines=[
            ('Our eyes build every color from red, green and blue.', 'We see RED, GREEN, BLUE'),
            ('Bees swap the red for ultraviolet.', 'Bees swap red for ULTRAVIOLET')], tail=0.8),
        dict(name='red', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='tilt', amount=0.07), lines=[
            ('So a bright red flower looks dull and dark to a bee.', 'RED looks dark to a bee'),
            ('Many bee flowers are blue, purple or yellow instead.', 'Bee flowers: BLUE, purple, yellow')], tail=0.7),
        dict(name='lens', draw=s4, sfx_fn=s4_sfx, cam=dict(kind='push', amount=0.05, focus=(540, 700)), lines=[
            ('And many flowers hide ultraviolet patterns on their petals.', 'Hidden ULTRAVIOLET patterns'),
            ('We only see them with a UV camera.', 'Only a UV CAMERA shows them')], tail=0.7),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='punch', amount=0.1, start=5.0, dur=0.5, focus=(540, 700)), lines=[
            ('To a bee, the flower wears a bullseye that points to the nectar.', 'A BULLSEYE to the nectar'),
            ('Like the landing lights on a runway.', 'Like RUNWAY lights')], tail=1.3),
        dict(name='eye', draw=s6, sfx_fn=s6_sfx, ambience=None, cam=dict(kind='still'), lines=[
            ('Their eyes are built from thousands of tiny lenses.', 'THOUSANDS of tiny lenses'),
            ('Blurry for detail, but great at spotting motion.', 'Great at spotting MOTION')], tail=0.7),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='pull', amount=0.14, focus=(540, 700)), lines=[
            ("Here's the wild part: bumblebees can sense a flower's tiny electric field.", 'Bumblebees sense ELECTRIC fields'),
            ('A visit changes that field, which may tell the next bee the nectar is gone.', 'A visit CHANGES the field')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.1, focus=(540, 700)), lines=[
            ('Ultraviolet colors, secret bullseyes and electric fields.', 'UV, BULLSEYES, and FIELDS'),
            ('Next: why we have fingerprints.', 'Next: FINGERPRINTS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
