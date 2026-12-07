"""Episode 90 (EN, general audience): Why do we get brain freeze?
Facts checked (Wikipedia "Cold-stimulus headache"; Johns Hopkins Medicine "How to Ease Brain Freeze"; Houston
Methodist "What's happening during a brain freeze"; Scientific American blog "Brain Freeze Might Help Solve Migraine
Mysteries" (Serrador et al., 2012)):
- Brain freeze (cold-stimulus headache, sphenopalatine ganglioneuralgia) is triggered when something very cold
  touches the roof of the mouth (palate) / back of the throat.
- The cold makes blood vessels there constrict, then rapidly widen again; the sudden change in blood flow is sensed.
- The trigeminal nerve carries the signal; because the same nerve also serves the forehead, the brain reports the
  pain there (referred pain). The brain itself is not getting cold.
- It usually fades within seconds to a minute; pressing the tongue or a thumb to the roof of the mouth or sipping
  something warm helps it pass faster.
- People who get migraines are more prone to brain freeze; researchers study it as a safe model of headache blood flow.

Treatment:
1. Candidates: (a) a "wrong address" story - the pain is felt somewhere it doesn't come from; (b) a 10-second
   slow-motion countdown of one bite; (c) a hose analogy for the vessels as the spine. Chosen: (a) as the spine with
   (c) inside scene 3 - the misaddressed signal is the real surprise; the countdown would be too even in pace.
2. Arc: icy bite, forehead hurts, "brain is not cold" (setup) -> palate chilled -> vessels clamp then rush ->
   nerve alarm -> brain pins the pain on the forehead (turn / aha) -> tongue fix -> migraine research -> outro:
   same head, calm bite (bookend).
3. Benchmark: medical explainer cut-aways (Kurzgesagt / TED-Ed anatomy shots) - learn the single highlighted path
   through a calm cross-section; don't take their character designs or colours.
4. Signature shot: the nerve pulse runs to the brain and a map pin drops onto the forehead while the real source
   (the icy palate) keeps glowing below - "wrong address" in one image (scene 5, signature=True).
5. Camera plan: s1 pull (from the forehead to the whole head - reveal), s2 push (into the mouth), s3 pan (travel
   along the vessel), s4 tilt (follow the nerve), s5 punch on the pin, s6 still (the calm fix = breath), s7 pull
   (from a brain to the research picture), s8 push.
6. Not yesterday's film: ep_089 opened on a walking camel outdoors; this opens on a face close-up indoors.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
ICE = '#7fd6ff'

HX, HY, HS = 470, 1560, 1.12          # head position used in most scenes

def bg(c):
    sky(c, '#d6efff', '#ffffff')

def mouth_pt(x=HX, y=HY, s=HS): return x + 300 * s, y - 192 * s
def fore_pt(x=HX, y=HY, s=HS): return x + 225 * s, y - 480 * s

def pain_glow(c, x, y, t, k, r=120):
    if k <= 0: return
    pul = 0.75 + 0.25 * math.sin(t * 9)
    c.drawCircle(x, y, r, rad(x, y, r, [col(HOT, int(220 * k * pul)), col(HOT, 0)]))
    for i in range(8):
        an = i * math.pi / 4 + t * 0.6
        r0, r1 = r * 0.62 + 10 * pul, r * 0.95 + 14 * pul
        c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * r1, y + math.sin(an) * r1, P(color=col(HOT, int(255 * k)), stroke=9))

def pop_at_mouth(c, t, t_in, x=HX, y=HY, s=HS, bite=0.0):
    mx, my = mouth_pt(x, y, s)
    k = ease_out(prog(t, t_in, 0.6))
    px = lerp(mx + 360, mx + 95, k); py = lerp(my - 150, my - 5, k)
    ice_pop(c, px, py, 0.75, rot=-72, bite=bite)
    return px, py

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    bg(c)
    head_profile(c, HX, HY, HS, t, eyes=1.0 - 0.75 * ease_in_out(prog(t, 1.0, 0.4)))
    bite = ease_out(prog(t, 0.8, 0.25))
    pop_at_mouth(c, t, 0.0, bite=bite)
    mx, my = mouth_pt()
    cold_puffs(c, mx + 40, my, t, k=prog(t, 0.8, 0.3) * (1 - prog(t, D - 0.8, 0.6)))
    fx, fy = fore_pt()
    pain_glow(c, fx, fy, t, ease_out(prog(t, 1.2, 0.5)))
    if t > t1:
        label_pill(c, 'the brain is NOT cold', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=SKYB)
    else:
        label_pill(c, 'OUCH', 540, 690, size=56, k=ease_back(prog(t, 1.3, 0.35)) * (1 - prog(t, t1, 0.25)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (0.8, 'click'), (1.3, 'pop'), (t1 + 0.3, 'pop')]

# ---------- 2: Roof of the mouth ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    ins = ease_in_out(prog(t, 0.1, 0.8))
    head_profile(c, HX, HY, HS, t, inside=ins)
    cold = ease_in_out(prog(t, t1 + 0.2, 1.0))
    freeze_overlay(c, HX, HY, HS, t, cold=cold, alpha=255 * ins)
    pop_at_mouth(c, t, -1.0, bite=1.0)
    mx, my = mouth_pt()
    cold_puffs(c, mx - 40, my - 30, t, k=cold, r=26, spread=90)
    # pointer to the palate
    k = ease_back(prog(t, t0 + 0.6, 0.4))
    if k > 0:
        px, py = HX + 190 * HS, HY - 232 * HS
        c.drawCircle(px, py, 70 * k, P(color=col(GOLD, 255), stroke=8))
    label_pill(c, 'ROOF of the mouth', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'ICE cold, fast', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.5, 'sparkle')]

# ---------- 3: Vessels clamp, then rush ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#fff1ee', '#ffffff')
    sq = ease_in_out(prog(t, t0 + 0.6, 0.9)) - 1.8 * ease_out(prog(t, t1 + 0.3, 0.5))
    sq = max(-1.0, sq)
    vessel_tube(c, -60, W + 60, 1200, 220, t, squeeze=sq, flow=1.0 if sq < 0.5 else 0.35)
    # cold side / warm rush arrows
    if sq > 0.3:
        for i in range(3):
            fx_, fy_ = 540 + (i - 1) * 170, 860 + 18 * math.sin(t * 3 + i)
            c.drawCircle(fx_, fy_, 52, P(color=col(SKYB, int(230 * min(1, sq)))))
            snowflake(c, fx_, fy_, 38, t, i, alpha=int(255 * min(1, sq)))
    if t > t1 + 0.3:
        rk = ease_out(prog(t, t1 + 0.3, 0.5))
        for i in range(3):
            xx = (180 + i * 260 + (t - t1) * 520) % 1200 - 60
            arrow(c, xx, 1520, xx + 150, 1520, colr=HOT, w=18, alpha=int(255 * rk))
    label_pill(c, 'vessels CLAMP', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=SKYB)
    if t > t1:
        label_pill(c, 'blood RUSHES in', 540, 690, size=50, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t0 + 0.9, 'click'), (t1 + 0.2, 'pop'), (t1 + 0.35, 'whoosh')]

# ---------- 4: The nerve sends an alarm ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    head_profile(c, HX, HY, HS, t, inside=1.0)
    nv = prog(t, t0 + 0.4, max(0.8, D - t0 - 0.8))
    freeze_overlay(c, HX, HY, HS, t, cold=1.0, vessel=0.7, nerve=nv)
    label_pill(c, 'TRIGEMINAL nerve', 540, 690, size=48, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'ALARM to the brain', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.4, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 5: AHA - wrong address (signature) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    head_profile(c, HX, HY, HS, t, inside=1.0)
    pin = ease_out(prog(t, t1 + 0.6, 0.45))
    freeze_overlay(c, HX, HY, HS, t, cold=1.0, vessel=0.7, nerve=1.0, pain=ease_out(prog(t, t1 + 0.6, 0.6)), wrong=pin)
    # dashed "wrong address" arc from the palate (real source) to the forehead
    if t > t0 + 0.6:
        k = ease_in_out(prog(t, t0 + 0.6, 1.2))
        x0, y0 = HX + 200 * HS, HY - 236 * HS
        x1, y1 = HX + 330 * HS, HY - 470 * HS
        pth = skia.Path(); pth.moveTo(x0, y0); pth.cubicTo(x0 + 190, y0 - 40, x1 + 110, y1 + 60, x1 - 10, y1)
        m = skia.PathMeasure(pth, False); L = m.getLength()
        seg = skia.Path(); m.getSegment(0, L * k, seg, True)
        pp = P(color=col(NAVY), stroke=8); pp.setPathEffect(skia.DashPathEffect.Make([22, 16], 0))
        c.drawPath(seg, pp)
        c.drawCircle(x0, y0, 34, P(color=col(ICE), stroke=7))
    label_pill(c, 'wrong ADDRESS', 540, 690, size=50, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'felt in the FOREHEAD', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.65, 'ding')]

# ---------- 6: The fix ----------
def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    bg(c)
    head_profile(c, HX, HY, HS, t, inside=1.0)
    press = ease_in_out(prog(t, t0 + 0.6, 0.7))
    warm = ease_in_out(prog(t, t1 + 0.2, 1.6))
    freeze_overlay(c, HX, HY, HS, t, cold=1.0, vessel=0.7 * (1 - warm), nerve=1.0 - warm, pain=1 - warm, warm=warm)
    # tongue pushing up against the palate
    if press > 0:
        c.save(); c.translate(HX, HY); c.scale(HS, HS)
        tg = skia.Path(); tg.moveTo(262, -176); tg.cubicTo(220, -176 - 34 * press, 150, -186 - 40 * press, 100, -178); tg.cubicTo(120, -160, 200, -158, 262, -170); tg.close()
        c.drawPath(tg, P(color=col('#ff6f8e', int(255 * press))))
        c.drawPath(tg, P(color=col('#c2456a', int(255 * press)), stroke=3))
        if warm > 0:
            c.drawCircle(185, -214, 70, rad(185, -214, 70, [col('#ffb347', int(150 * warm)), col('#ffb347', 0)]))
        c.restore()
    thermometer(c, 850, 1480, 0.9, level=lerp(0.2, 0.75, warm))
    label_pill(c, 'TONGUE up', 540, 690, size=52, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'WARM again', 540, 690, size=52, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.6, 'sparkle')]

# ---------- 7: Wild part - migraines ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#eef3ff', '#ffffff')
    k = ease_back(prog(t, 0.1, 0.5))
    c.save(); c.translate(540, 1150); c.scale(k, k)
    brain(c, 0, 0, 1.25, t, glow=0.3 + 0.2 * math.sin(t * 3))
    c.restore()
    # vessel ring around the brain pulsing
    pul = 0.5 + 0.5 * math.sin(t * 4)
    for i in range(2):
        rr = 300 + i * 40 + 12 * pul
        c.drawCircle(540, 1150, rr, P(color=col(HOT, int(80 * k * (1 - i * 0.5))), stroke=8))
    if t > t1:
        mk = ease_back(prog(t, t1 + 0.3, 0.4))
        c.save(); c.translate(820, 1450); c.rotate(-12); c.scale(mk, mk)
        c.drawRoundRect(skia.Rect(-120, -150, 120, 150), 18, 18, P(color=col('#ffffff')))
        c.drawRoundRect(skia.Rect(-120, -150, 120, 150), 18, 18, P(color=col(NAVY), stroke=6))
        pl = skia.Path(); pl.moveTo(-90, 60)
        for i in range(1, 9): pl.lineTo(-90 + i * 22, 60 - 70 * math.sin(i * 0.9) * (i / 8) - i * 8)
        c.drawPath(pl, P(color=col(SKYB), stroke=8))
        for yy in (-110, -80): c.drawLine(-90, yy, 70, yy, P(color=col(NAVY, 120), stroke=6))
        c.restore()
    label_pill(c, 'MIGRAINES', 540, 690, size=52, k=ease_back(prog(t, t0 + 1.2, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'a safe TEST headache', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (0.1, 'pop'), (t0 + 1.2, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.3, 'whoosh')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    bg(c)
    head_profile(c, HX, HY, HS, t)
    pop_at_mouth(c, t, -1.0, bite=1.0)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'COLD, RUSH, wrong ADDRESS', 540, 690, size=40, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: TOUCHSCREENS', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why do we get brain freeze?',
    music=False, faces=False, ambience=None,
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.18, focus=(720, 700)), lines=[
            ('Why does something icy give you brain freeze?', 'Why do we get BRAIN FREEZE?'),
            ("Fun fact: your brain isn't cold at all.", 'Your brain is NOT cold')], tail=0.9),
        dict(name='palate', draw=s2, sfx_fn=s2_sfx, cam=dict(kind='push', amount=0.06, focus=(640, 700)), lines=[
            ('It starts on the roof of your mouth.', 'It starts on the ROOF of your mouth'),
            ('Something icy chills it, really fast.', 'Something icy CHILLS it fast')], tail=0.8),
        dict(name='vessels', draw=s3, sfx_fn=s3_sfx, cam=dict(kind='pan', amount=0.08), lines=[
            ('The blood vessels there clamp down, like a pinched garden hose.', 'Vessels CLAMP down like a hose'),
            ('Then they suddenly open wide, and blood rushes in.', 'Then blood RUSHES in')], tail=0.9),
        dict(name='nerve', draw=s4, sfx_fn=s4_sfx, cam=dict(kind='tilt', amount=0.07), lines=[
            ('A big face nerve, the trigeminal nerve, picks up that sudden change in blood flow.', 'The TRIGEMINAL nerve notices'),
            ('And it sends an alarm to your brain.', 'It sends an ALARM')], tail=0.7),
        dict(name='aha', draw=s5, sfx_fn=s5_sfx, signature=True, cam=dict(kind='punch', amount=0.1, start=3.6, dur=0.5, focus=(640, 700)), lines=[
            ('But the brain reads the address wrong.', 'The brain gets the ADDRESS wrong'),
            ('The same nerve also covers your forehead, so that is where it hurts.', 'So your FOREHEAD hurts')], tail=1.2),
        dict(name='fix', draw=s6, sfx_fn=s6_sfx, cam=dict(kind='still'), lines=[
            ('The fix: press your tongue to the roof of your mouth.', 'Press your TONGUE up'),
            ('It warms up, and the pain fades in seconds.', 'WARM it, and it fades')], tail=1.0),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='pull', amount=0.15, focus=(540, 700)), lines=[
            ("Here's the wild part: people who get migraines get brain freeze more often.", 'MIGRAINE sufferers get it more'),
            ('So scientists use it as a safe way to study headaches.', 'Scientists use it to STUDY headaches')], tail=0.8),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='push', amount=0.04), lines=[
            ('A cold mouth, a rush of blood, and a nerve with the wrong address.', 'COLD, RUSH, wrong ADDRESS'),
            ('Next: how touchscreens know where you tap.', 'Next: TOUCHSCREENS'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
