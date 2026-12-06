"""Episode 86 (EN, general audience): How do fireworks get their colors?
Facts checked (PBS NOVA "The science of fireworks"; PBS NewsHour "How chemistry lights up the sky"; Smithsonian
Science Education Center "How fireworks rain color"; Imperial College "Light and colour"; Northeastern University
"The science behind fireworks"):
- The colours come from metal compounds (salts) packed into pellets called "stars" inside the shell - not from dyes.
- Heat from the burning fuel excites electrons in the metal atoms to higher energy levels; when they fall back they
  release the energy as light of specific wavelengths. Each element has its own levels, so its own colour
  (the same physics as a flame test / sodium street lamps).
- Strontium -> red, sodium -> yellow/orange, barium -> green, copper -> blue; strontium + copper -> purple.
- Blue is the hardest colour: the copper compound that emits blue breaks down if the flame is too hot, and the blue
  washes out to white.
Kept non-instructional: no recipes, no chemical names beyond the metals, nothing to imitate.

Treatment:
1. Candidates: (a) a recipe-card "spice rack" of metals; (b) one shell's journey from launch to burst;
   (c) myth -> truth: "it's not dye, it's metal" and then zoom into one atom. Chosen: (c) with a short (b) beat -
   the myth flip is the hook, and zooming from a sky-sized burst down to one electron is the most visual contrast.
2. Arc: red burst over a city (setup) -> inside the shell -> heat lifts an electron -> it drops and the drop IS the
   colour (turn / aha) -> palette of metals -> street-lamp analogy -> blue is hard -> outro: sky full of the four
   colours (echoes the hook, now explained).
3. Benchmark: Kurzgesagt-style atom close-ups (clean levels, one moving dot) - learn the calm single-idea staging;
   don't take their characters or colour grading.
4. Signature shot: the electron falls one step and the flash it gives off flies up and becomes the whole firework
   burst (scene 4, signature=True).
5. Camera plan: s1 pull (reveal skyline from the burst), s2 push (read the cut-away), s3 tilt (look down the energy
   staircase), s4 still -> punch on the drop (aha), s5 pan (four metals side by side), s6 push, s7 still (held breath
   on the washed-out blue), s8 pull (outro sky).
6. Not yesterday's film: ep_085 opened on a bright desert lake and ended on a float; this opens at night on a burst.
"""
import math
from lib import *

NAVY = '#1b2a4a'
GOLD = '#ffd23f'
HOT = '#ff5c85'
SKYB = '#2f9bff'
RED, YEL, GRN, BLU, PUR = FW_COLS['strontium'], FW_COLS['sodium'], FW_COLS['barium'], FW_COLS['copper'], FW_COLS['purple']

def night(c, t, sky_y=1640):
    night_sky(c, t, n=80, y1=1500)
    city_skyline(c, sky_y)

def darklab(c):
    sky(c, '#141a3f', '#2a2f6b', mid='#1d2350')

# ---------- 1: Hook ----------
def s1(c, t, D, cues):
    t1 = cues[1]['start']
    night(c, t)
    firework_burst(c, 540, 1040, 330, prog(t, 0.0, 3.2), RED, t=t, seed=1, n=46)
    firework_rise(c, 300, 1660, 1180, prog(t, t1 - 0.4, 0.7))
    firework_burst(c, 300, 1180, 200, prog(t, t1 + 0.3, 2.8), GRN, t=t, seed=2)
    if t > t1:
        label_pill(c, 'no DYE inside', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.6, 0.4)), fill=NAVY, hi=HOT)

def s1_sfx(D, cues):
    t1 = cues[1]['start']
    return [(0.05, 'sparkle'), (t1 - 0.4, 'whoosh'), (t1 + 0.3, 'sparkle'), (t1 + 0.6, 'pop')]

# ---------- 2: The shell and its stars ----------
def s2(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    darklab(c)
    k = ease_back(prog(t, 0.0, 0.5))
    firework_shell(c, 540, 1110, 280 * k if k > 0 else 1, t=t, cut=prog(t, t0 + 0.6, 1.0))
    label_pill(c, 'STARS', 540, 690, size=50, k=ease_back(prog(t, t0 + 1.4, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'METAL + fuel', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)
        # one pellet lifts out and grows
        e = ease_in_out(prog(t, t1 + 0.4, 0.9))
        if e > 0:
            star_pellet(c, lerp(540 + 280 * 0.68, 540, e), lerp(1110, 1500, e), lerp(42, 70, e), RED)

def s2_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'pop'), (t0 + 0.6, 'whoosh'), (t0 + 1.4, 'pop'), (t1 + 0.2, 'pop'), (t1 + 0.4, 'whoosh')]

# ---------- 3: Heat kicks the electron up ----------
def s3(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    darklab(c)
    burn = ease_out(prog(t, t0 + 0.2, 0.6))
    star_pellet(c, 260, 1430, 90, RED, burn=burn)
    for i in range(6):   # heat rising from the burning pellet into the atom
        ph = (t * 0.8 + i / 6) % 1
        if burn > 0.3:
            c.drawCircle(260 + 40 * math.sin(i * 2 + t * 3), 1330 - ph * 260, 10 * (1 - ph) + 4, P(color=col('#ffb36b', int(200 * (1 - ph) * burn)), blur=4))
    up = ease_back(prog(t, t0 + 1.4, 0.7))
    energy_steps(c, 640, 1460, 330, 420, lvl=up, e_glow=0.6 * up)
    if t > t0 + 1.0:
        arrow(c, 860, 1400, 860, lerp(1400, 1080, ease_out(prog(t, t0 + 1.3, 0.6))), colr=GOLD, w=14, head=ease_out(prog(t, t0 + 1.3, 0.6)))
    label_pill(c, 'HEAT lifts it', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1:
        label_pill(c, 'one STEP up', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=GOLD)

def s3_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.2, 'sparkle'), (t0 + 0.6, 'pop'), (t0 + 1.4, 'boing'), (t1 + 0.2, 'pop')]

# ---------- 4: AHA - the drop is the colour (signature) ----------
def s4(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    td = t0 + 1.2                       # moment the electron drops
    darklab(c)
    sx = ease_in_out(prog(t, td + 0.8, 0.7))      # diagram slides away, sky takes over
    if sx > 0:
        c.save(); c.drawRect(skia.Rect(0, 0, W, H), P(color=col('#0b1036', int(255 * sx)))); stars(c, t, n=60, a=sx, y1=1500); c.restore()
    dn = ease_in_out(prog(t, td, 0.35))
    if sx < 1:
        energy_steps(c, 540, 1460, 330, 420, lvl=1 - dn, e_glow=0.6 * (1 - dn), alpha=255 * (1 - sx))
    # the flash: a red packet flies up and becomes the burst
    f = prog(t, td + 0.25, 1.0)
    if f > 0:
        fy = lerp(1300, 1040, ease_out(f))
        if f < 1:
            wave_line(c, 540, lerp(1400, 1300, f), 540, fy, 18, 60, phase=-t * 10, colr=RED, w=8, k=1.0, alpha=255 * (1 - f * 0.7))
            c.drawCircle(540, fy, 28, P(color=col(RED, 200), blur=12)); c.drawCircle(540, fy, 12, P(color=col('#ffd0d6')))
    firework_burst(c, 540, 1060, 340, 0.62 * ease_out(prog(t, td + 1.2, D - td - 1.2)) ** 0.5, RED, t=t, seed=4, n=48, fade=0.0)
    label_pill(c, 'it DROPS back', 540, 690, size=46, k=ease_back(prog(t, td, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=HOT)
    if t > t1:
        label_pill(c, 'its own COLOR', 540, 690, size=48, k=ease_back(prog(t, t1 + 0.3, 0.4)), fill=NAVY, hi=RED)

def s4_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    td = t0 + 1.2
    return [(td, 'whoosh'), (td + 1.25, 'ding'), (t1 + 0.3, 'pop')]

# ---------- 5: Palette of metals ----------
def s5(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    night(c, t, sky_y=1700)
    items = [(170, 'Sr', RED, t0 + 0.2), (400, 'Na', YEL, t0 + 1.1), (660, 'Ba', GRN, t0 + 2.0), (880, 'Cu', BLU, t1 + 0.1)]
    for i, (x, sym, cl, ts) in enumerate(items):
        firework_burst(c, x, 960 + (i % 2) * 150, 165, 0.6 * ease_out(prog(t, ts, 2.0)), cl, t=t, seed=10 + i, n=30, fade=0.0)
        k = ease_back(prog(t, ts, 0.4))
        if k > 0: label_pill(c, sym, x, 1450, size=50, k=k, fill=NAVY, hi=cl)
    if t > t1 + 1.3:
        firework_burst(c, 540, 1280, 130, 0.6 * ease_out(prog(t, t1 + 1.3, 1.6)), PUR, t=t, seed=20, n=26, fade=0.0)
    label_pill(c, 'each metal, one COLOR', 540, 690, size=44, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1 + 1.2, 0.3)), fill=NAVY, hi=GOLD)
    if t > t1 + 1.2:
        label_pill(c, 'red + blue = PURPLE', 540, 690, size=44, k=ease_back(prog(t, t1 + 1.3, 0.4)), fill=NAVY, hi=PUR)

def s5_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(t0 + 0.2, 'sparkle'), (t0 + 1.1, 'sparkle'), (t0 + 2.0, 'sparkle'), (t1 + 0.1, 'sparkle'), (t1 + 1.3, 'pop')]

# ---------- 6: Same trick: sodium street lamps ----------
def lamp(c, x, y, glow, t):
    c.drawRect(skia.Rect(x - 10, y, x + 10, 1700), P(color=col('#3a4060')))
    arm = skia.Path(); arm.moveTo(x, y); arm.cubicTo(x, y - 80, x + 60, y - 100, x + 130, y - 100)
    c.drawPath(arm, P(color=col('#3a4060'), stroke=18))
    hx, hy = x + 150, y - 92
    if glow > 0:
        c.drawCircle(hx, hy + 30, 260, rad(hx, hy + 30, 260, [col(YEL, int(150 * glow)), col(YEL, 0)]))
        cone = skia.Path(); cone.moveTo(hx - 40, hy + 10); cone.lineTo(hx + 40, hy + 10); cone.lineTo(hx + 230, 1700); cone.lineTo(hx - 230, 1700); cone.close()
        c.drawPath(cone, lin(c, (0, hy, 0, 1700), [col(YEL, int(110 * glow)), col(YEL, 0)]))
    c.drawRoundRect(skia.Rect(hx - 60, hy - 20, hx + 60, hy + 14), 16, 16, P(color=col('#4a5070')))
    c.drawOval(skia.Rect(hx - 44, hy + 4, hx + 44, hy + 26), P(color=col(mix_hx('#c9b08a', YEL, glow))))

def s6(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    sky(c, '#0f1438', '#2a2560', mid='#1b1f4c')
    stars(c, t, n=40, y1=900)
    c.drawRect(skia.Rect(0, 1640, W, H), P(color=col('#20243f')))
    lamp(c, 300, 1000, ease_out(prog(t, t0 + 0.5, 0.6)), t)
    lamp(c, 760, 1180, ease_out(prog(t, t0 + 0.9, 0.6)), t)
    label_pill(c, 'old STREET lamps', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.3, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=YEL)
    if t > t1:
        label_pill(c, 'SODIUM = orange', 540, 690, size=46, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=YEL)

def s6_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'whoosh'), (t0 + 0.5, 'click'), (t0 + 0.9, 'click'), (t1 + 0.2, 'pop')]

# ---------- 7: Wild part - blue is the hardest ----------
def s7(c, t, D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    night(c, t)
    wash = ease_in_out(prog(t, t1 + 0.4, 1.4))
    cl = mix_hx(BLU, '#f4f6ff', wash)
    firework_burst(c, 540, 1080, 300, 0.2 + 0.5 * prog(t, 0.0, D), cl, t=t, seed=30, n=44, fade=0.0)
    if t > t1:
        thermometer(c, 850, 1500, 0.9, level=lerp(0.4, 0.95, ease_out(prog(t, t1 + 0.1, 1.0))), hot=HOT)
    label_pill(c, 'BLUE is the hardest', 540, 690, size=46, k=ease_back(prog(t, t0 + 0.6, 0.4)) * (1 - prog(t, t1, 0.3)), fill=NAVY, hi=BLU)
    if t > t1:
        label_pill(c, 'too HOT = washed out', 540, 690, size=44, k=ease_back(prog(t, t1 + 0.2, 0.4)), fill=NAVY, hi=HOT)

def s7_sfx(D, cues):
    t0, t1 = cues[0]['start'], cues[1]['start']
    return [(0.05, 'sparkle'), (t0 + 0.6, 'pop'), (t1 + 0.1, 'whoosh'), (t1 + 0.2, 'pop')]

# ---------- 8: Outro ----------
def s8(c, t, D, cues):
    night(c, t)
    for i, (x, y, cl, ts) in enumerate([(250, 1000, RED, 0.0), (800, 900, GRN, 0.5), (560, 1180, BLU, 1.0), (330, 1320, YEL, 1.5)]):
        firework_burst(c, x, y, 170, ((t - ts) % 3.4) / 3.4 if t > ts else 0, cl, t=t, seed=40 + i + 7 * int(max(0, t - ts) // 3.4), n=32)
    fo = 1 - prog(t, cues[2]['start'] - 0.3, 0.4)
    k0 = ease_back(prog(t, cues[0]['start'] + 0.3, 0.4)) * fo
    if k0 > 0: label_pill(c, 'METALS glowing', 540, 690, size=46, k=k0, fill=NAVY, hi=GOLD)
    kk = ease_back(prog(t, cues[1]['start'], 0.5)) * fo
    if kk > 0: label_pill(c, 'next: DOLPHIN sleep', 540, 810, size=40, k=kk, fill=NAVY, hi=SKYB)
    follow_button(c, t, cues[2]['start'], y=1600)

def s8_sfx(D, cues): return [(0.05, 'sparkle'), (cues[0]['start'] + 0.3, 'pop'), (cues[1]['start'], 'whoosh'), (cues[2]['start'] + 0.1, 'chime')]

EPISODE = dict(
    title='How do fireworks get their colors?',
    music=False, faces=False, ambience='wind',
    scenes=[
        dict(name='hook', draw=s1, sfx_fn=s1_sfx, lead=0.1, cam=dict(kind='pull', amount=0.2, focus=(540, 700)), lines=[
            ('How do fireworks get their colors?', 'How do fireworks get COLOR?'),
            ("There's no dye in them. The color comes from metal.", "No dye. It's METAL")], tail=0.6),
        dict(name='shell', draw=s2, sfx_fn=s2_sfx, ambience=None, cam=dict(kind='push', amount=0.05), lines=[
            ('Inside each shell are pellets called stars.', 'Pellets called STARS'),
            ('Each star is packed with a metal salt and fuel.', 'METAL salt plus fuel')], tail=0.6),
        dict(name='heat', draw=s3, sfx_fn=s3_sfx, ambience=None, cam=dict(kind='tilt', amount=0.08), lines=[
            ('When a star burns, the heat kicks electrons up to a higher energy level.', 'HEAT kicks electrons up'),
            ("Like tossing a ball onto a higher step.", 'Up one STEP')], tail=0.5),
        dict(name='aha', draw=s4, sfx_fn=s4_sfx, ambience=None, signature=True,
             cam=dict(kind='punch', amount=0.14, start=2.75, dur=0.5), lines=[
            ("They can't stay up there. They drop back and give off the energy as light.", 'They drop and GLOW'),
            ('Every metal has its own step size, so it glows its own exact color.', 'Each metal, its own COLOR')], tail=1.0),
        dict(name='palette', draw=s5, sfx_fn=s5_sfx, cam=dict(kind='pan', amount=0.08), lines=[
            ('Strontium burns red, sodium yellow, barium green,', 'RED, yellow, GREEN'),
            ('and copper gives blue. Mix red and blue for purple.', 'Copper makes BLUE')], tail=0.8),
        dict(name='lamps', draw=s6, sfx_fn=s6_sfx, ambience=None, cam=dict(kind='push', amount=0.045), lines=[
            ("It's the same trick as those old orange street lamps.", 'Old orange STREET lamps'),
            ('They glow with sodium, the same yellow-orange.', 'Same SODIUM glow')], tail=0.5),
        dict(name='wild', draw=s7, sfx_fn=s7_sfx, cam=dict(kind='still'), lines=[
            ("Here's the wild part: blue is the hardest color to make.", 'BLUE is the hardest'),
            ('Too hot, and the copper breaks apart. The blue washes out.', 'Too HOT, blue washes out')], tail=0.6),
        dict(name='outro', draw=s8, sfx_fn=s8_sfx, cam=dict(kind='pull', amount=0.12, focus=(540, 700)), lines=[
            ('Fireworks are just metals, each glowing its own color.', 'Metals glowing their COLORS'),
            ('Next: how dolphins sleep.', 'Next: how DOLPHINS sleep'),
            ('Follow for more science, explained simply.', 'Follow for more SCIENCE')], tail=1.6),
    ])
