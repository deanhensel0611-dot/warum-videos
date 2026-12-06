"""Episode 87 (EN, general audience): How do dolphins sleep?
Facts checked (Live Science "How do dolphins sleep?"; Scientific American "Meet the animals that literally sleep with
one eye open" and "How do whales and dolphins sleep without drowning?"; UT Marine Science Institute "Sleeping
dolphins"; CNRS News "Cetaceans keep an eye open"; Lyamin et al. 2005, Nature "Continuous activity in cetaceans after
birth"; review PMC8742503):
- Dolphins are voluntary (conscious) breathers: each breath means surfacing and opening the blowhole on purpose.
- They show unihemispheric slow-wave sleep: one brain half sleeps while the other stays awake; the halves take turns.
- The eye opposite the awake hemisphere is often open - used to watch for predators and keep contact with the group.
- Resting styles: "logging" (floating still at the surface) or slow swimming, often beside a companion.
- Bottlenose dolphin (and killer whale) mothers and newborn calves showed almost no typical rest for the first weeks
  after birth; the calf swims close beside the mother (in her slipstream) and surfaces with her.

Treatment:
1. Candidates: (a) a night-shift analogy with two guards; (b) "what if you had to remember every breath?" - a
   human vs dolphin comparison; (c) a split-screen brain that lights left/right as the dolphin rolls. Chosen: (b) as
   the hook (it's the surprising angle), (c) as the visual spine, (a) only as the spoken analogy.
2. Arc: dolphin breathes at the surface (setup) -> our autopilot vs its choice -> half the brain sleeps -> one eye
   open -> the halves swap (turn / aha) -> logging -> calves that barely rest -> outro on the surface again (bookend).
3. Benchmark: BBC Earth "Blue Planet" surfacing shots - learn the calm surface / underwater split and slow pacing;
   don't take footage looks, music or narration lines.
4. Signature shot: the dolphin rolls to its other side and in the same motion the lit brain half and the open eye
   swap (scene 5, signature=True).
5. Camera plan: s1 pull (reveal the sea from the blowhole), s2 push, s3 tilt (look down at the brain), s4 pan (glide
   with the dolphin), s5 punch on the swap, s6 still (the one calm breath of the film), s7 push, s8 pull.
6. Not yesterday's film: ep_086 opened at night on a burst; this opens in daylight on a breath.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'

def surface(c, t, wy=1080):
    sky(c, '#bfe4ff', '#f2fbff', mid='#dff2ff')
    water_body(c, wy, t, c1='#3aa8f0', c2='#0f4f9c', amp=8)

def deep(c, t):
    underwater(c, t, floor=1750, weeds=False)

def blowpuff(c, x, y, k, t):
    if k <= 0 or k >= 1: return
    for i in range(5):
        ph = clamp(k * 1.3 - i * 0.06)
        if ph <= 0: continue
        puff(c, x + (i - 2) * 22 * ph, y - 200 * ph - i * 22, 52 * ph + 16, alpha=int(235 * (1 - k * 0.8)), colr='#ffffff', shade='#8fb8db')

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    surface(c, t)
    rise = ease_out(prog(t, 0.0, 1.0))
    dy = lerp(1230, 1110, rise)
    dolphin(c, 520, dy, 1.25, t, blow=ease_out(prog(t, t1 - 0.2, 0.3)) * (1 - prog(t, t1 + 1.4, 0.4)))
    water_body(c, 1100, t, c1='#3aa8f0', c2='#0f4f9c', amp=8, a=150)
    hx, hy = dolphin_hole(520, dy, 1.25)
    blowpuff(c, hx, hy, prog(t, t1, 1.6), t)
    if t > t1:
        label_pill(c, 'every BREATH', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.1, 'whoosh'), (t1, 'whoosh'), (t1 + 0.6, 'pop')]

# ---------- 2: Autopilot vs on purpose ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    if t < t1:
        sky(c, '#eef4ff', '#ffffff')
        br = 0.5 + 0.5 * math.sin(t * 2.6)
        k = ease_back(prog(t, t0, 0.5))
        if k > 0: lungs(c, 540, 1230, 1.55 * k, fill=0.25 + 0.6 * br)
        zzz_k = ease_out(prog(t, t0 + 0.8, 0.5))
        if zzz_k > 0:
            for i in range(3):
                ph = (t * 0.5 + i / 3) % 1
                text_block(c, 'z', 830 + i * 30 + ph * 30, 1000 - ph * 160, size=50 + i * 8, fill=NAVY, stroke='#ffffff', alpha=int(255 * zzz_k * (1 - ph)))
        label_pill(c, 'AUTOPILOT', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=SKYB)
    else:
        surface(c, t, wy=1000)
        u = t - t1
        dolphin(c, 540, lerp(1150, 1035, ease_out(prog(u, 0, 0.8))), 1.7, t, blow=ease_out(prog(u, 0.9, 0.3)))
        water_body(c, 1020, t, c1='#3aa8f0', c2='#0f4f9c', amp=8, a=150)
        hx, hy = dolphin_hole(540, 1035, 1.7)
        if prog(u, 0.9, 0.3) > 0:
            c.drawCircle(hx, hy, 70, P(color=col(GOLD, int(120 * (0.6 + 0.4 * math.sin(t * 6)))), stroke=8))
        label_pill(c, 'on PURPOSE', 540, 690, size=50, k=ease_back(prog(u, 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0, 'pop'), (t0 + 0.5, 'pop'), (t1, 'whoosh'), (t1 + 0.2, 'pop'), (t1 + 0.9, 'click')]

# ---------- 3: Half the brain sleeps ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#dff0ff', '#ffffff')
    dim = ease_in_out(prog(t, t0 + 0.8, 1.0))
    sw = ease_in_out(prog(t, t1 + 1.0, 1.0))
    left = lerp(1.0, 0.0, dim) if sw <= 0 else lerp(0.0, 1.0, sw)
    right = 1.0 if sw <= 0 else lerp(1.0, 0.0, sw)
    brain(c, 540, 1150, 2.1, t=t, left=left, right=right)
    # tags under each half
    for side, val in ((-1, left), (1, right)):
        txt = 'AWAKE' if val > 0.5 else 'asleep'
        k = ease_back(prog(t, t0 + 1.6, 0.4))
        if k > 0: label_pill(c, txt, 540 + side * 220, 1500, size=40, k=k, fill=NAVY, hi=GOLD if val > 0.5 else NAVY)
    label_pill(c, 'HALF asleep', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'taking TURNS', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.8, 'click'), (t0 + 1.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 1.0, 'click')]

# ---------- 4: One eye open ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    deep(c, t)
    for i, (x, y, s) in enumerate([(240, 1460, 0.45), (820, 1520, 0.4)]):
        k = ease_out(prog(t, t1 + 0.3 + i * 0.3, 0.6))
        if k > 0: dolphin(c, x + 30 * math.sin(t * 0.7 + i), y, s, t + i, alpha=200 * k)
    dolphin(c, 470 + 40 * math.sin(t * 0.5), 1120, 1.45, t, eye=1.0, swim=0.6)
    ex, ey = 470 + 40 * math.sin(t * 0.5) + 214 * 1.45, 1120 - 6 * 1.45
    gk = ease_out(prog(t, t0 + 0.6, 0.5))
    if gk > 0:
        c.drawCircle(ex, ey, 46, P(color=col(GOLD, int(230 * gk)), stroke=7))
    label_pill(c, 'ONE eye open', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'on WATCH', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'whoosh')]

# ---------- 5: AHA - the halves swap (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ts = t0 + 1.3          # swap moment
    deep(c, t)
    sw = ease_in_out(prog(t, ts, 0.8))
    # panel with the brain
    c.drawRoundRect(skia.Rect(260, 800, 820, 1150), 40, 40, P(color=col('#ffffff', 225)))
    c.drawRoundRect(skia.Rect(260, 800, 820, 1150), 40, 40, P(color=col(NAVY), stroke=5))
    brain(c, 540, 975, 1.05, t=t, left=lerp(0.0, 1.0, sw), right=lerp(1.0, 0.0, sw))
    # the dolphin rolls: squash to a sliver, then show the other side
    roll = math.cos(math.pi * sw)
    sx = max(0.06, abs(roll))
    c.save(); c.translate(540, 1390); c.scale(1.0, sx); c.translate(-540, -1390)
    dolphin(c, 540, 1390, 1.05, t, flip=(roll < 0), eye=1.0, swim=0.5)
    c.restore()
    label_pill(c, 'they SWAP', 540, 690, size=48, k=ease_back(prog(t, ts, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'never fully OFF', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    ts = t0 + 1.3
    return [(0.05, 'whoosh'), (ts + 0.4, 'ding'), (t1 + 0.2, 'pop')]

# ---------- 6: Logging ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    if t < t1:
        surface(c, t, wy=1100)
        dolphin(c, 540, 1100 + 6 * math.sin(t * 1.2), 1.35, t, swim=0.1, eye=0.0, rot=2 * math.sin(t * 0.9))
        water_body(c, 1112, t, c1='#3aa8f0', c2='#0f4f9c', amp=6, a=140)
        label_pill(c, 'like a LOG', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.5, 0.4)), fill=NAVY, hi=GOLD)
    else:
        deep(c, t)
        u = t - t1; ang = u * 0.55
        for i in range(2):
            a2 = ang + i * 0.5
            x = 540 + 300 * math.cos(a2); y = 1200 + 120 * math.sin(a2)
            dolphin(c, x, y, 0.7 - 0.08 * i, t, flip=math.sin(a2) < 0, swim=0.4, eye=0.5)
        label_pill(c, 'SLOW laps', 540, 690, size=50, k=ease_back(prog(u, 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.5, 'pop'), (t1, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part - mom and calf ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    deep(c, t)
    x = lerp(380, 640, prog(t, 0, D))
    dolphin(c, x, 1150, 1.1, t, swim=1.2)
    ck = ease_out(prog(t, t0 + 0.6, 0.6))
    if ck > 0: dolphin(c, x - 40, 1370, 0.55, t * 1.3 + 1, swim=1.4, alpha=255 * ck)
    if t > t1:
        for i in range(5):   # slipstream lines
            ph = (t * 1.2 + i / 5) % 1
            yy = 1260 + (i - 2) * 30
            c.drawLine(x - 330 - ph * 120, yy, x - 230 - ph * 120, yy, P(color=col('#ffffff', int(150 * (1 - ph))), stroke=5))
    label_pill(c, 'barely REST for weeks', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.8, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'mom swims NONSTOP', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.8, 'pop'), (t1 + 0.2, 'whoosh'), (t1 + 0.3, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    surface(c, t)
    dolphin(c, 520, 1110, 1.1, t, blow=0.0, eye=1.0)
    water_body(c, 1100, t, c1='#3aa8f0', c2='#0f4f9c', amp=8, a=150)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'HALF a brain at a time', 540, 690, size=44, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: see-through GLASS', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do dolphins sleep?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.2, focus=(560, 700)), lines=[
            ('How do dolphins sleep without drowning?', 'How do DOLPHINS sleep?'),
            ('For them, every single breath is a choice.', 'Every BREATH is a choice')], tail=0.6),
        dict(name='breath', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='push', amount=0.05), lines=[
            ('We breathe on autopilot, even in deep sleep.', 'We breathe on AUTOPILOT'),
            ('A dolphin has to surface and open its blowhole on purpose.', 'Dolphins breathe on PURPOSE')], tail=0.6),
        dict(name='half', draw=s3, sfx_fn=s3_sfx, ambience=None, cam=dict(kind='tilt', amount=0.08), lines=[
            ('So it rests only half of its brain at a time.', 'HALF the brain sleeps'),
            ('Like two guards taking turns on the night shift.', 'Two guards taking TURNS')], tail=0.8),
        dict(name='eye', draw=s4, sfx_fn=s4_sfx, cam=dict(kind='pan', amount=0.08), lines=[
            ('The eye on the awake side often stays open,', 'ONE eye stays open'),
            ('watching for danger and keeping track of its group.', 'Keeping WATCH')], tail=0.8),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='punch', amount=0.12, start=1.9, dur=0.5), lines=[
            ('After a while, the two halves swap shifts.', 'The halves SWAP'),
            ('Each side gets hours of rest, and the dolphin never fully switches off.', 'Never fully OFF')], tail=0.9),
        dict(name='rest', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='still'), lines=[
            ('Some rest floating at the surface, like a log.', 'Floating like a LOG'),
            ('Others keep swimming slow, lazy laps next to a buddy.', 'Or SLOW laps')], tail=0.8),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='push', amount=0.045), lines=[
            ("Here's the wild part: newborn calves and their moms barely rest for weeks.", 'Calves barely REST'),
            ('Mom keeps swimming, and the calf rides along in her wake.', 'Riding in mom’s WAKE')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.12, focus=(540, 700)), lines=[
            ('Dolphins sleep with half a brain, so they never forget to breathe.', 'HALF asleep, still breathing'),
            ('Next: why glass is see-through.', 'Next: see-through GLASS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
