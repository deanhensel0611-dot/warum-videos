"""Episode 64 (EN, general audience): Why is the sea blue?
Facts checked (WHOI "Why is the ocean blue?"; NOAA Ocean Service "Why is the ocean blue?"; NOAA Ocean Explorer
"Why are so many deep-sea animals red?" / "How does depth affect the color of marine animals?"; Braun & Smirnov,
"Why is water blue?", J. Chem. Educ. 1993):
- The blue is created by the water itself, not mainly by reflecting the sky (WHOI). Water absorbs the red part of the
  spectrum (NOAA); blue light travels farthest and part of it is scattered back to our eyes.
- The effect is weak per centimetre, so a glass of water looks clear; it takes a lot of water to see the blue.
- "As soon as we get more than a few meters underwater, most red and orange have vanished entirely" (WHOI).
- Water can look green where there is lots of phytoplankton, and brown where silt/sediment is stirred up (WHOI).
- Many deep-sea animals are red because red light does not reach those depths, so red looks black - camouflage
  (NOAA Ocean Explorer).
"""
import math, random
from lib import *

NAVY = '#1b2a4a'
SKYB = '#2f9bff'
HOT = '#ff5c85'
GOLD = '#e0a000'
GREEN = '#2f9a5a'

def ocean_scene(c, t, horizon=1060):
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    sun(c, 860, 950, 62, t)
    cloud(c, 230 + 10 * math.sin(t * 0.3), 900, 0.9, a=210)
    water_body(c, horizon, t, c1='#3fa9ff', c2='#0b3f8f', amp=8)
    for i in range(6):
        x = (i * 190 + t * 40) % 1180 - 50; y = horizon + 60 + (i % 3) * 120
        c.drawLine(x, y, x + 80, y, P(color=col('#ffffff', 90), stroke=5))

def under_bg(c, top=620):
    c.drawRect(skia.Rect(0, 0, 1080, 1920), lin(c, (0, top, 0, 1700), [col('#3fa9ff'), col('#1a5fc9'), col('#06173a')], pos=[0, 0.4, 1]))

# ---------- 1: Hook (cold open: open sea) ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    ocean_scene(c, t)
    label_pill(c, 'NOT just the sky', 540, 700, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'the WATER is blue', 540, 1500, size=48, k=ease_back(prog(t, t1 + 1.3, 0.4)), fill=NAVY, hi=SKYB)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'whoosh'), (t1 + 0.2, 'pop'), (t1 + 1.3, 'pop')]

# ---------- 2: A glass looks clear; you need a lot of water ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#bfe3ff')
    water_glass(c, 270, 1420, 1.15, tint=0.03, t=t)
    label_pill(c, 'CLEAR', 270, 1530, size=46, k=ease_back(prog(t, t0 + 0.4, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        g = ease_out(prog(t, t1 + 0.1, 1.6))
        top = lerp(1420, 660, g)
        c.drawRoundRect(skia.Rect(580, top, 860, 1420), 20, 20, lin(c, (0, 660, 0, 1420), [col('#9fd3ff', 220), col('#1f6fd0', 240), col('#0b3f8f', 250)], pos=[0, 0.5, 1]))
        c.drawRoundRect(skia.Rect(580, top, 860, 1420), 20, 20, P(color=col('#ffffff'), stroke=6))
        c.drawLine(610, top + 30, 610, 1390, P(color=col('#ffffff', 120), stroke=8))
        label_pill(c, 'LOTS: blue', 720, 1530, size=46, k=ease_back(prog(t, t1 + 1.2, 0.4)), fill=NAVY, hi=SKYB)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.4, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 1.2, 'pop')]

# ---------- 3: Sunlight carries every colour ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#2f9bff', '#e6f6ff', mid='#8fd0ff')
    water_body(c, 1300, t, c1='#3fa9ff', c2='#0b3f8f', amp=8)
    sun(c, 200, 740, 80, t)
    kw = ease_out(prog(t, t0 + 0.1, 0.7))
    light_ray(c, 250, 800, 540, 1000, '#ffffff', k=kw, w=22)
    if t > t0 + 0.8:
        for i, h in enumerate(SPECTRUM):
            k = ease_out(prog(t, t0 + 0.8 + i * 0.12, 0.6))
            xe = 300 + i * 95
            light_ray(c, 540, 1000, xe, 1290, h, k=k, w=12)
            if t > t1:
                kd = ease_out(prog(t, t1 + 0.2 + i * 0.08, 0.8))
                light_ray(c, xe, 1300, xe + (xe - 540) * 0.6, 1580, h, k=kd, w=12, fade=0.3)
    label_pill(c, 'EVERY colour', 760, 760, size=46, k=ease_back(prog(t, t0 + 1.4, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.1, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'whoosh')]

# ---------- 4: Water absorbs red first ----------
ENDS = [760, 900, 1060, 1260, 1640, 1460]

def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    under_bg(c)
    c.drawRect(skia.Rect(0, 600, 1080, 640), P(color=col('#ffffff', 80)))
    depth_ruler(c, 790, 660, 1600, [(780, 'a few m'), (1560, 'deep')])
    for i, h in enumerate(SPECTRUM):
        x = 90 + i * 120
        k = ease_out(prog(t, t0 + 0.2 + i * 0.05, 2.2))
        light_ray(c, x, 640, x, ENDS[i], h, k=k, w=20, fade=0.8)
    if t > t1:
        label_pill(c, 'RED: gone', 330, 1560, size=42, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)
    label_pill(c, 'water ABSORBS', 330, 1450, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)), fill=NAVY, hi=SKYB)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 0.6, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 5: Blue goes deepest and bounces back (AHA) ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    under_bg(c, top=900)
    c.drawRect(skia.Rect(0, 600, 1080, 900), lin(c, (0, 600, 0, 900), [col('#8fd0ff'), col('#e6f6ff')]))
    water_body(c, 900, t, c1='#3fa9ff', c2='#1a5fc9', amp=8, y1=930)
    human_eye(c, 820, 760, 0.9, t, iris='#5b8f5a')
    rnd = random.Random(3)
    for j in range(5):
        x0 = 140 + j * 110
        dep = 1250 + rnd.uniform(0, 300)
        kd = ease_out(prog(t, t0 + 0.2 + j * 0.15, 1.0))
        light_ray(c, x0, 900, x0 + 40, dep, '#4f9bff', k=kd, w=12)
        if kd >= 1:
            ku = ease_out(prog(t, t0 + 1.3 + j * 0.15, 1.1))
            light_ray(c, x0 + 40, dep, 800, 790, '#7fb8ff', k=ku * 0.92, w=9, alpha=230)
    label_pill(c, 'BLUE comes back', 400, 1600, size=46, k=ease_back(prog(t, t0 + 1.8, 0.4)), fill=NAVY, hi=SKYB)
    if t > t1:
        kk = ease_back(prog(t, t1 + 0.2, 0.4))
        label_pill(c, 'deeper = BLUER', 400, 1600, size=48, k=kk, fill=NAVY, hi=GOLD)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 1.4, 'whoosh'), (t0 + 1.9, 'ding'), (t1 + 0.2, 'pop')]

# ---------- 6: Green = plankton, brown = mud ----------
def swatch(c, x, k, top, bot, c1, c2, dots=None, t=0.0):
    if k <= 0: return
    c.save(); c.translate(x, (top + bot) / 2); c.scale(k, k); c.translate(-x, -(top + bot) / 2)
    r = skia.Rect(x - 140, top, x + 140, bot)
    c.drawRoundRect(r.makeOffset(0, 10), 40, 40, P(color=col('#0b1a3a', 70), blur=12))
    c.drawRoundRect(r, 40, 40, lin(c, (0, top, 0, bot), [col(c1), col(c2)]))
    if dots:
        rnd = random.Random(7)
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 40, 40), doAntiAlias=True)
        for i in range(46):
            dx = rnd.uniform(-130, 130); dy = (rnd.uniform(0, 1) * (bot - top) - t * 20 * rnd.uniform(0.3, 1)) % (bot - top)
            c.drawCircle(x + dx, top + dy, rnd.uniform(4, 9), P(color=col(dots, 200)))
        c.restore()
    c.drawRoundRect(r, 40, 40, P(color=col('#ffffff'), stroke=6))
    c.restore()

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#e6f6ff', '#bfe3ff')
    swatch(c, 200, ease_back(prog(t, 0.0, 0.5)), 760, 1440, '#3fa9ff', '#0b3f8f', t=t)
    swatch(c, 540, ease_back(prog(t, t0 + 0.4, 0.5)), 760, 1440, '#4fcf9a', '#1a6a5a', dots='#bff28a', t=t)
    swatch(c, 880, ease_back(prog(t, t1 + 0.2, 0.5)), 760, 1440, '#b8a070', '#6a5030', dots='#e8d4a8', t=t)
    label_pill(c, 'clear', 200, 1530, size=40, k=ease_back(prog(t, 0.2, 0.4)), fill=NAVY, hi=SKYB)
    label_pill(c, 'PLANKTON', 540, 1530, size=40, k=ease_back(prog(t, t0 + 0.8, 0.4)), fill=NAVY, hi=GREEN)
    label_pill(c, 'MUD', 860, 1530, size=40, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=GOLD)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.1, 'pop'), (t0 + 0.4, 'pop'), (t0 + 0.8, 'pop'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part: red deep-sea animals look black ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    dk = ease_in_out(prog(t, t1 + 0.1, 1.4))
    top = mix_hx('#24406a', '#04102a', dk); bot = mix_hx('#0b1a3a', '#01060f', dk)
    sky(c, top, bot)
    rnd = random.Random(11)
    for i in range(28):
        x = rnd.uniform(40, 1040); y = (rnd.uniform(620, 1600) - t * 15 * rnd.uniform(0.5, 1.5)) % 1000 + 620
        c.drawCircle(x, y, rnd.uniform(2, 4), P(color=col('#cfe4ff', 90)))
    sc = mix_hx('#e8333a', '#1a0b0e', dk)
    deep_shrimp(c, 520 + 20 * math.sin(t * 0.7), 1150 + 12 * math.sin(t * 1.1), 1.35, t, colr=sc)
    if dk < 0.5:
        label_pill(c, 'in WHITE light', 540, 1560, size=44, k=ease_back(prog(t, t0 + 1.0, 0.4)), fill=NAVY, hi=HOT)
    else:
        label_pill(c, 'deep down: INVISIBLE', 540, 1560, size=44, k=ease_back(prog(t, t1 + 0.9, 0.4)), fill=NAVY, hi=SKYB)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'whoosh'), (t0 + 1.0, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.9, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    ocean_scene(c, t)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'water swallows RED', 540, 700, size=46, k=k0, fill=NAVY, hi=HOT)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: SOLAR panels', 540, 820, size=42, k=kk, fill=NAVY, hi=GOLD)
    follow_button(c, t, cues[2]['start'], y=1580)

def s8_sfx(D, cues): return [(cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='Why is the sea blue?',
    music=False, faces=False, ambience='water',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, lines=[
            ('Why is the sea blue?', 'Why is the SEA blue?'),
            ("It's not mainly the sky. The water itself is blue.", 'The WATER itself is blue')], tail=0.8),
        dict(name='glass', draw=s2, sfx_fn=s2_sfx, lines=[
            ('A glass of water looks clear,', 'A glass looks CLEAR'),
            ('because the effect is weak. You need a lot of water to see it.', 'You need a LOT of water')], tail=0.8),
        dict(name='sunlight', draw=s3, sfx_fn=s3_sfx, lines=[
            ('Sunlight carries every colour, from red to violet.', 'Sunlight: EVERY colour'),
            ('And all of it dives into the sea.', 'Into the SEA')], tail=0.8),
        dict(name='absorb', draw=s4, sfx_fn=s4_sfx, lines=[
            ('Water absorbs the red end of the rainbow first, then orange and yellow.', 'Water ABSORBS red'),
            ('A few meters down, most of the red is already gone.', 'Red: GONE in a few meters')], tail=0.9),
        dict(name='blue', draw=s5, sfx_fn=s5_sfx, lines=[
            ('Blue travels farthest, and some of it bounces back up to your eyes.', 'BLUE bounces back'),
            ('So the deeper and clearer the water, the bluer it looks.', 'Deeper = BLUER')], tail=1.2),
        dict(name='colours', draw=s6, sfx_fn=s6_sfx, lines=[
            ('Greener water usually means lots of tiny algae called phytoplankton.', 'Green = PLANKTON'),
            ('Brown water usually means stirred-up mud.', 'Brown = MUD')], tail=0.9),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, lines=[
            ("Here's the wild part: that's why so many deep-sea animals are red.", 'Deep-sea animals: RED'),
            ('With no red light down there, red looks black. Perfect camouflage.', 'Red looks BLACK')], tail=1.1),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, lines=[
            ('So the sea is blue because water swallows red light and sends blue back.', 'Water swallows RED'),
            ('Next: how solar panels make electricity.', 'Next: SOLAR panels'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
