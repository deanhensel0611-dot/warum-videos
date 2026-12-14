"""Episode 102 (EN, general audience, look v2): Why does your voice sound strange in recordings?
Facts checked (Scientific American "Why does my voice sound different" - T. Hullar; The Conversation / PopSci
"Why your voice sounds weird on recordings" - N. Bhatt):
- You hear yourself two ways: through the air and directly through the tissues/bones of your head (bone conduction).
- The bone path boosts low frequencies, so you perceive yourself deeper and richer than others do.
- A recording has only the air-borne part: it can sound thinner and higher, and is closer to what others hear.
- Plugging your ears makes your own hum louder (mostly bone conduction then). Part of the dislike is unfamiliarity.

Treatment:
1. Candidates: (a) two roads to the ear; (b) a voice message cringe story; (c) equaliser with sliders.
   Chosen (a) framed by (b): the phone playback opens and closes the film.
2. Arc: cringe -> air road -> hidden bone road -> the bass boost (aha) -> recording removes it -> hum test ->
   friends know that voice -> back to the phone.
3. Benchmark: cut-away anatomy explainers - learn one clear path per colour; copy no drawings.
4. Signature shot: head in profile, the skull lights up and carries the buzz to the inner ear.
5. Camera: close on phone, pull to face, profile cut-away, push into the inner ear, back out.
6. Not yesterday's film: violet room and a side view instead of cabin blue.
"""
import math
import skia
from look import *
from v2 import make_frame, tag
from props_v2 import path, oval, rrect, union, line, stroke, radial
from props_body import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font

AIR = path(('M', 840, 1000), ('C', 1060, 880, 960, 420, 620, 420), ('C', 340, 420, 190, 620, 250, 850))
BONE_P = path(('M', 534, 1290), ('C', 560, 1140, 440, 1040, 450, 900))


def you(c, t, s, expr, prev='neutral', x=540, y=880, size=1.05, look=(0, 0), k=None):
    person(c, x, y, t, size, expr=expr, prev=prev, k=prog(s, 0.15, 0.25) if k is None else k, look=look, shirt=SHIRT_C)


def room(c, t, top='#3a2a6e', bot='#171232'):
    backdrop(c, top, bot)
    for i in range(3):
        x = 80 + i * 460
        shaded(c, rrect(x - 130, 430, x + 130, 760, 28), '#6a58a8', '#43347a', '#1f1844', depth=16)
    glow(c, 930 + math.sin(t) * 20, 380, 300, '#ffd9a0', 120)


def d_thumb(c, t, s, u):
    room(c, t)
    phone(c, 540, 880, 1.25, t)
    gesture(c, 'point', 540 + math.sin(t * 3) * 6, 1155 + 90 * (1 - ease_out(prog(s, 0.0, 0.35))), (900, 1900), s=1.3, shirt=SHIRT_C)
    waves(c, 790, 640, t, -35, reach=260)
    waves(c, 290, 640, t, 215, reach=260)


def d_cringe(c, t, s, u):
    room(c, t)
    you(c, t, s, 'wince', y=860, size=1.15)
    phone(c, 900, 1130, 0.45, t, rot=-14)
    waves(c, 840, 960, t, 225, reach=240)


def d_others(c, t, s, u):
    room(c, t)
    person(c, 290, 900, t, 0.72, expr='aha', prev='neutral', k=prog(s, 0.2, 0.25), shirt=SHIRT_B, hair=HAIR_B, look=(0.8, 0))
    person(c, 800, 940, t + 1, 0.72, expr='neutral', shirt=SHIRT_A, hair=HAIR_C, look=(-0.8, 0))
    phone(c, 540, 700, 0.42, t)
    waves(c, 540, 700, t, 90, reach=260, spread=120)
    tag(c, "it's really you", 540, 470, age=s - 0.2)


def d_why(c, t, s, u):
    room(c, t)
    you(c, t, s, 'thinking', 'wince', look=(0.7, -0.6))
    pop_text(c, '?', 850, 640, s - 0.2, 260)


def d_talk(c, t, s, u):
    side_head(c, t, cords=0.6, mouth=0.5 + 0.5 * math.sin(t * 13), inner=0)
    waves(c, 845, 1005, t, 0, reach=230)


def d_air(c, t, s, u):
    side_head(c, t, cords=0.4, mouth=0.5 + 0.5 * math.sin(t * 13))
    flow_arrows(c, AIR, t, s, '#8fe8ff', size=46, gap=110, speed=420)
    tag(c, 'through the air', 620, 330, age=s - 0.4, size=52)


def d_air_ear(c, t, s, u):
    side_head(c, t)
    waves(c, 300, 890, t, 180, reach=230, inward=True, spread=100, hexcol='#8fe8ff')
    highlight(c, oval(265, 918, 78, 130), t, s - 0.2, hexcol='#8fe8ff', width=10, fill=30)


def d_mic(c, t, s, u):
    room(c, t)
    mic(c, 540, 820, 1.1, t)
    for y in (680, 800, 920):
        flow_arrows(c, path(('M', -40, y), ('L', 380, y)), t, s, '#8fe8ff', size=36, gap=100, speed=400)
    tag(c, 'air only', 800, 560, age=s - 0.5, size=56)


def d_inside(c, t, s, u):
    room(c, t)
    you(c, t, s, 'surprised', 'thinking', y=900, size=1.3)
    for i in range(3):
        v = (t * 1.2 + i / 3) % 1
        c.drawOval(skia.Rect(540 - 260 - 200 * v, 880 - 300 - 200 * v, 540 + 260 + 200 * v, 880 + 300 + 200 * v),
                   P(color=col('#ffd23f', int(230 * (1 - v))), stroke=16))


def d_cords(c, t, s, u):
    side_head(c, t, cords=1.0, mouth=0.4, inner=0)
    highlight(c, oval(534, 1300, 66, 46), t, s - 0.2, hexcol='#ffd23f', width=9, fill=20)
    tag(c, 'vocal cords', 700, 1180, 560, 1292, s - 0.3)
    for i in range(3):
        v = (t * 1.8 + i / 3) % 1
        c.drawCircle(534, 1300, 70 + 190 * v, P(color=col('#ffd23f', int(220 * (1 - v))), stroke=12))


def d_skull(c, t, s, u):
    """Signature shot: the skull lights up and carries the buzz."""
    side_head(c, t, bone=ease_in_out(prog(s, 0.1, 0.8)), cords=0.8)
    flow_arrows(c, BONE_P, t, s - 0.3, '#ffd23f', size=44, gap=80, speed=330)
    tag(c, 'through your head', 560, 330, age=s - 0.5, size=52, bg='#ffd23f')


def d_inner(c, t, s, u):
    side_head(c, t, bone=0.7, cords=0.8)
    flow_arrows(c, BONE_P, t, s, '#ffd23f', size=40, gap=70, speed=330)
    highlight(c, oval(450, 862, 80), t, s - 0.2, hexcol='#8dff9e', width=10, fill=30)
    tag(c, 'inner ear', 560, 700, 468, 840, s - 0.4)
    for i in range(3):
        v = (t * 1.5 + i / 3) % 1
        c.drawCircle(450, 862, 70 + 160 * v, P(color=col('#ffd23f', int(220 * (1 - v))), stroke=10))


def eq(c, t, x, y, boost, labels=True):
    """Low ... high bars; boost raises the low ones."""
    shaded(c, rrect(x - 460, y - 620, x + 460, y + 120, 60), '#3a4478', '#1f2650', '#0c1028', depth=24)
    for i in range(9):
        base = 200 + 60 * math.sin(i * 1.7)
        h = base + (260 - i * 75) * boost * (1 if i < 4 else 0) + 24 * math.sin(t * 9 + i * 1.3)
        h = max(60, h)
        bx = x - 390 + i * 98
        colr = '#ffd23f' if i < 4 else '#8fd0ff'
        c.drawRoundRect(skia.Rect(bx, y - h, bx + 70, y), 22, 22, grad(0, y - h, 0, y, [col(colr), col('#ff5c85' if i < 4 else '#3a5ac8')]))
    if labels:
        tag(c, 'low', x - 300, y + 70, size=46)
        tag(c, 'high', x + 300, y + 70, size=46)


def d_boost(c, t, s, u):
    eq(c, t, 540, 1150, ease_back(prog(s, 0.5, 0.5), 2.0))
    pop_text(c, 'BOOST!', 330, 420, s - 0.7, 140)


def d_deep(c, t, s, u):
    room(c, t)
    you(c, t, s, 'aha', y=940, size=0.95, look=(0, -0.3))
    wave_line(c, 60, 1020, 520, t, 130, 14, '#ffd23f', w=30, speed=7)
    tag(c, 'in your head: deep and rich', 540, 300, age=s - 0.3, bg='#ffd23f')


def d_real(c, t, s, u):
    eq(c, t, 540, 1150, 1 - ease_in_out(prog(s, 0.3, 0.8)))
    tag(c, 'what others hear', 540, 400, age=s - 0.9, size=54)


def d_remove(c, t, s, u):
    side_head(c, t, bone=max(0, 1 - prog(s, 0.5, 0.5)), cords=0)
    waves(c, 300, 890, t, 180, reach=230, inward=True, spread=100, hexcol='#8fe8ff')
    k = ease_back(prog(s, 0.55, 0.3), 2.0)
    if k > 0:
        c.save(); c.translate(540, 1110); c.scale(k, k)
        for sg in (-1, 1):
            line(c, -110, -110 * sg, 110, 110 * sg, '#2a0a18', 66); line(c, -110, -110 * sg, 110, 110 * sg, '#ff3d6e', 44)
        c.restore()
    tag(c, 'no bone path', 700, 500, age=s - 0.7, size=52)


def d_thin(c, t, s, u):
    room(c, t, '#2a78d0', '#10285a')
    phone(c, 540, 1010, 0.9, t)
    wave_line(c, 60, 1020, 500, t, 60, 40, '#8fe8ff', w=12, speed=14)
    tag(c, 'thinner + higher', 540, 330, age=s - 0.3, size=52)


def d_notme(c, t, s, u):
    room(c, t, '#ff7aa8', '#7a2458')
    you(c, t, s, 'surprised', y=900, size=1.2, look=(0.8, 0.2))
    pop_text(c, "THAT'S ME?!", 540, 470, s - 0.3, 130)
    phone(c, 930, 1150, 0.4, t, rot=-12)


def d_plug(c, t, s, u):
    room(c, t, '#3fd0c0', '#0d5a6a')
    you(c, t, s, 'neutral', y=860, size=1.05)
    e = ease_out(prog(s, 0.2, 0.55))
    gesture(c, 'point', lerp(40, 318, e), lerp(1250, 885, e), (60, 1900), s=0.95, rot=62, shirt=SHIRT_C)
    gesture(c, 'point', lerp(1040, 762, e), lerp(1250, 885, e), (1020, 1900), s=0.95, rot=-62, mirror=True, shirt=SHIRT_C)
    tag(c, 'try it: plug and hum', 540, 420, age=s - 0.6, size=52)


def d_hum(c, t, s, u):
    room(c, t, '#ffb45c', '#a83a5c')
    you(c, t, s, 'aha', y=860, size=1.05)
    gesture(c, 'point', 318, 885, (60, 1900), s=0.95, rot=62, shirt=SHIRT_C)
    gesture(c, 'point', 762, 885, (1020, 1900), s=0.95, rot=-62, mirror=True, shirt=SHIRT_C)
    for i in range(4):
        v = (t * 1.4 + i / 4) % 1
        c.drawCircle(540, 860, 260 + 260 * v, P(color=col('#ffd23f', int(230 * (1 - v))), stroke=18))
    pop_text(c, 'mmmm', 540, 440, s - 0.2, 120, rot=4)


def d_hum_inside(c, t, s, u):
    side_head(c, t, bone=1.0, cords=1.0, mouth=0.0)
    flow_arrows(c, BONE_P, t, s, '#ffd23f', size=44, gap=70, speed=360)
    c.drawCircle(262, 920, 52, P(color=col('#ff7a5c')))
    c.drawCircle(248, 906, 16, P(color=col('#ffd0c0')))
    tag(c, 'ear plugged', 300, 1150, 262, 940, s - 0.3)
    for i in range(3):
        v = (t * 1.5 + i / 3) % 1
        c.drawCircle(450, 862, 70 + 200 * v, P(color=col('#ffd23f', int(220 * (1 - v))), stroke=12))


def friends(c, t, s, e1='aha', e2='aha', pal=('#3a2a6e', '#171232')):
    room(c, t, *pal)
    person(c, 285, 960, t, 0.74, expr=e1, prev='neutral', k=prog(s, 0.2, 0.25), shirt=SHIRT_B, hair=HAIR_B, look=(0.7, 0))
    person(c, 800, 990, t + 1.2, 0.74, expr=e2, prev='neutral', k=prog(s, 0.5, 0.25), shirt=SHIRT_A, hair=HAIR_C, skin=SKIN_B, look=(-0.7, 0))


def hearts(c, t, s):
    for i in range(8):
        v = (t * 0.45 + i / 8) % 1
        x, y = 120 + i * 120 + math.sin(t * 2 + i) * 30, 800 - 500 * v
        k = 26 * min(1, v * 5)
        h = path(('M', x, y + k), ('C', x - 2 * k, y - k * 0.3, x - k, y - 1.5 * k, x, y - k * 0.4),
                 ('C', x + k, y - 1.5 * k, x + 2 * k, y - k * 0.3, x, y + k), ('Z',))
        c.drawPath(h, P(color=col('#ff5c85', int(255 * (1 - v)))))


def d_friends(c, t, s, u):
    friends(c, t, s)
    tag(c, 'they know that voice', 540, 450, age=s - 0.3, size=52)


def d_anyway(c, t, s, u):
    friends(c, t, s, 'aha', 'surprised', pal=('#ffc870', '#c04a6a'))
    hearts(c, t, s)


def d_replay(c, t, s, u):
    room(c, t)
    phone(c, 540, 820, 1.0, t)
    for i in range(3):
        v = (t * 0.9 + i / 3) % 1
        c.drawArc(skia.Rect(160, 440, 920, 1200), v * 360, 70, False, P(color=col('#ffd23f', 220), stroke=22))
    tag(c, 'just unfamiliar', 540, 330, age=s - 0.3, size=54)


def d_used(c, t, s, u):
    room(c, t)
    you(c, t, s, 'aha', 'wince', y=880, size=1.15)
    phone(c, 900, 1150, 0.42, t, rot=-14)
    sparks(c, 540, 860, t, 330, 480)


def d_two(c, t, s, u):
    side_head(c, t, bone=1.0, cords=0.8, mouth=0.5 + 0.5 * math.sin(t * 13))
    flow_arrows(c, AIR, t, s, '#8fe8ff', size=42, gap=110, speed=380)
    flow_arrows(c, BONE_P, t, s - 0.5, '#ffd23f', size=38, gap=70, speed=330)
    tag(c, 'you hear BOTH', 620, 330, age=s - 0.6, size=54, bg='#ffd23f')


def d_next(c, t, s, u):
    """Teaser: a growling tummy."""
    room(c, t)
    you(c, t, s, 'surprised', y=640, size=0.85, look=(0, 0.9))
    for i in range(3):
        v = (t * 1.3 + i / 3) % 1
        c.drawCircle(540, 1150, 60 + 190 * v, P(color=col('#ffd23f', int(230 * (1 - v))), stroke=14))
    pop_text(c, 'grrrowl', 540, 1190, s - 0.2, 120, fillc='#ffffff', rot=5)


SHOTS = [
    dict(at=(0, 0, 0), bg='room', draw=d_thumb, cam=((540, 960, 1.22), (540, 920, 1.05))),
    dict(at=(0, 0, 0.3), bg='room', draw=d_cringe, cam=((560, 900, 1.05), (560, 880, 1.2)), shake=0.1),
    dict(at=(0, 0, 0.62), bg='cabin', draw=d_others, cam=((540, 820, 1.0), (540, 820, 1.12))),
    dict(at=(0, 1, 0), bg='room', draw=d_why, cam=((580, 860, 1.2), (560, 860, 1.05)), rot=(-4, 2)),
    dict(at=(1, 0, 0), bg='dusk', draw=d_talk, cam=((640, 1050, 1.35), (660, 1030, 1.55))),
    dict(at=(1, 0, 0.45), bg='teal', draw=d_air, cam=((560, 800, 0.95), (540, 780, 1.05))),
    dict(at=(1, 0, 0.8), bg='teal', draw=d_air_ear, cam=((360, 900, 1.5), (340, 900, 1.75))),
    dict(at=(1, 1, 0), bg='room', draw=d_mic, cam=((540, 860, 1.0), (560, 840, 1.18))),
    dict(at=(2, 0, 0), bg='dusk', draw=d_inside, cam=((540, 880, 0.95), (540, 870, 1.15))),
    dict(at=(2, 1, 0), bg='void', draw=d_cords, cam=((590, 1260, 1.45), (570, 1270, 1.7))),
    dict(at=(2, 1, 0.3), bg='void', draw=d_skull, cam=((500, 900, 0.95), (500, 900, 1.08)), shake=0.4),
    dict(at=(2, 1, 0.68), bg='void', draw=d_inner, cam=((500, 850, 1.5), (480, 860, 1.85)), rot=(-3, 2)),
    dict(at=(3, 0, 0), bg='void', draw=d_boost, cam=((540, 860, 0.98), (500, 880, 1.1)), shake=0.7),
    dict(at=(3, 1, 0), bg='warm', draw=d_deep, cam=((540, 800, 1.0), (540, 820, 1.14))),
    dict(at=(3, 1, 0.55), bg='void', draw=d_real, cam=((540, 860, 1.08), (540, 860, 0.98))),
    dict(at=(4, 0, 0), bg='tissue', draw=d_remove, cam=((520, 900, 1.0), (500, 920, 1.18)), shake=0.55),
    dict(at=(4, 1, 0), bg='teal', draw=d_thin, cam=((540, 800, 1.0), (540, 780, 1.15))),
    dict(at=(4, 1, 0.5), bg='room', draw=d_notme, cam=((540, 880, 1.15), (540, 860, 1.0)), shake=0.3),
    dict(at=(5, 0, 0), bg='cabin', draw=d_plug, cam=((540, 920, 0.95), (540, 900, 1.08))),
    dict(at=(5, 1, 0), bg='warm', draw=d_hum, cam=((540, 860, 1.0), (540, 860, 1.18))),
    dict(at=(5, 1, 0.55), bg='void', draw=d_hum_inside, cam=((440, 920, 1.3), (430, 900, 1.5))),
    dict(at=(6, 0, 0), bg='room', draw=d_friends, cam=((540, 860, 1.0), (540, 880, 1.12))),
    dict(at=(6, 0, 0.6), bg='dusk', draw=d_anyway, cam=((540, 850, 1.15), (540, 850, 1.02))),
    dict(at=(6, 1, 0), bg='teal', draw=d_replay, cam=((540, 820, 1.0), (540, 800, 1.16))),
    dict(at=(6, 1, 0.55), bg='warm', draw=d_used, cam=((540, 880, 1.0), (540, 870, 1.2))),
    dict(at=(7, 0, 0), bg='tissue', draw=d_two, cam=((540, 820, 0.92), (520, 850, 1.05))),
    dict(at=(7, 0, 0.6), bg='room', draw=d_others, cam=((540, 800, 1.18), (540, 820, 1.04))),
    dict(at=(7, 1, 0), bg='cabin', draw=d_next, cam=((540, 900, 1.0), (540, 960, 1.15)), shake=0.2),
    dict(at=(7, 2, 0), bg='room', draw=d_thumb, cam=((540, 920, 1.0), (540, 940, 1.18))),
]

frame = make_frame(SHOTS, ['Is that really', 'YOUR voice?'], hook_fill='#7a4ad0')

EPISODE = dict(
    title='Why does your voice sound strange in recordings?',
    music=False, faces=False,
    scenes=[
        sc('hook', [('That weird voice on the recording really is yours. It is what everyone else hears.',
                     'That weird VOICE|really is yours.|Everyone else|hears it.'),
                    ('So why does it sound so strange to you?', 'So why so|STRANGE?')],
           S((None, 0, 'pop'), (0, 1.6, 'boing'), (1, 0.0, 'click')), lead=0.1),
        sc('air', [('When you talk, the sound travels through the air and back into your ears.', 'You talk: sound|flies through AIR|back to your EARS.'),
                   ('That is the only part a microphone picks up.', 'A MIC only gets|that part.')],
           S((0, 1.6, 'pop'), (1, 0.6, 'click'))),
        sc('bone', [('But you also hear yourself from the inside.', 'But you also hear|from the INSIDE.'),
                    ('Your vocal cords set your head buzzing, and that buzz goes straight to your inner ear.',
                     'Your vocal cords|make your head BUZZ,|straight to your|inner EAR.')],
           S((0, 0.4, 'pop'), (1, 0.3, 'click'), (1, 1.6, 'sparkle')), signature=True),
        sc('boost', [('This hidden path boosts the low notes.', 'The hidden path|BOOSTS low notes.'),
                     ('So to you, your voice seems deeper and richer than it does to anyone else.',
                      'To you it seems|DEEPER and richer|than to anyone else.')],
           S((0, 0.7, 'ding'), (1, 0.4, 'pop')), tail=0.6),
        sc('record', [('A recording leaves that inside path out.', 'A recording LEAVES|that path out.'),
                      ('What is left sounds thinner and higher, and your brain goes: that is me?',
                       'What is left sounds|THINNER and higher.|That is ME?')],
           S((0, 0.6, 'click'), (1, 1.9, 'boing'))),
        sc('test', [('Try it. Plug your ears and hum.', 'Try it: PLUG|your ears and HUM.'),
                    ('The hum gets louder, because now it mostly reaches you through your head.',
                     'It gets LOUDER:|now it comes mostly|through your HEAD.')],
           S((0, 0.5, 'pop'), (1, 0.2, 'sparkle'))),
        sc('friends', [('Good news: your friends have known that voice all along.', 'Good news: FRIENDS|know that voice|all along.'),
                       ('Much of the weirdness is simply that it is unfamiliar to you.', 'Much of the WEIRD|is just that it is|UNFAMILIAR.')],
           S((0, 0.3, 'pop'), (1, 0.3, 'click'))),
        sc('outro', [('So you have two voices: the one you hear, and the one everyone else hears.',
                      'You have TWO voices:|yours, and the one|others HEAR.'),
                     ('Next: why your stomach growls.', 'Next: why your|STOMACH growls.'),
                     ('Follow for more science, explained simply.', 'Follow for more|SCIENCE.')],
           S((0, 0.4, 'sparkle'), (1, 0.2, 'boing'), (2, 0.1, 'chime')), tail=1.0),
    ])
