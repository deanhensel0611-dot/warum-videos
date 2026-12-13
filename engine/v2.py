"""Shot-list runner for look-v2 episodes (see skills/shorts-style).

An episode module defines EPISODE (scenes with lines; captions are chunks separated by '|'),
a SHOTS list and `frame = make_frame(SHOTS, ...)`.

SHOTS entry: dict(at=(scene, line, frac), bg=plate name, draw=fn(c, t, s, u), cam=((cx,cy,z),(cx,cy,z)),
rot=(deg0, deg1), fg=mote colour or None, shake=seconds-of-impact). s = seconds since the cut, u = 0..1.
"""
import math
import skia
from look import *
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, prog, font

_PLATES, _OVER = {}, []

PLATE_SPECS = {
    'night':  ('#0e1740', '#05060f', ['#3553c8', '#7a3bd0', '#1c8f9c', '#ffcf6b'], 11),
    'dusk':   ('#2a3f86', '#c0586f', ['#ffb45c', '#ff6f91', '#8fd0ff'], 4),
    'room':   ('#20406e', '#7a3b63', ['#ffb45c', '#ff6f91', '#5fd0ff', '#ffe08a'], 7),
    'warm':   ('#ffb25e', '#8a2f55', ['#ffe08a', '#ff7a6b', '#ffd23f'], 8),
    'tissue': ('#3a1248', '#140a2c', ['#8a2a66', '#5b2a90', '#c2476a', '#2a3a90'], 9),
    'void':   ('#0b1038', '#05051a', ['#2b4bd0', '#6a2bd0', '#127a9a'], 12),
    'teal':   ('#0f6f7a', '#062632', ['#2fd0c0', '#8fe8ff', '#1b5fa0'], 13),
    'sky':    ('#2f9bff', '#cfeeff', ['#ffffff', '#ffe9a8', '#9fd8ff'], 14),
    'garden': ('#9fdcff', '#4f9a4a', ['#c6f27a', '#ffe27a', '#3f8a3a', '#ffffff'], 15),
    'rain':   ('#4a6488', '#1b2638', ['#8fb0d8', '#5f7fa8', '#c0d4ee'], 16),
    'rust':   ('#7a3316', '#1d0b08', ['#e8772e', '#b5451b', '#ffb35c'], 17),
    'steel':  ('#56708a', '#141d2b', ['#b8d4ee', '#7f9ab8', '#dfeeff'], 18),
    'cabin':  ('#31456e', '#141a30', ['#ffd9a0', '#7fb8ff', '#b890ff'], 19),
}


def get_plate(name):
    if name not in _PLATES:
        top, bot, blobs, seed = PLATE_SPECS[name]
        _PLATES[name] = bokeh_plate(top, bot, blobs, seed=seed)
    return _PLATES[name]


def tag(c, text, x, y, tx=None, ty=None, age=1.0, size=44, bg='#ffffff', fg='#1b2a4a'):
    """Small label pill at (x, y), with a pointer line to (tx, ty)."""
    k = ease_back(clamp(age / 0.25), 2.0)
    if age <= 0 or k <= 0: return
    f = font(size); w = f.measureText(text) + 44
    if tx is not None:
        ex, ey = lerp(x, tx, clamp(age / 0.3)), lerp(y, ty, clamp(age / 0.3))
        c.drawLine(x, y, ex, ey, P(color=col('#000000', 110), stroke=12))
        c.drawLine(x, y, ex, ey, P(color=col(bg), stroke=6))
        c.drawCircle(ex, ey, 11, P(color=col(bg)))
    c.save(); c.translate(x, y + math.sin(age * 3) * 4); c.scale(k, k)
    r = skia.Rect(-w / 2, -size * 0.85, w / 2, size * 0.65)
    c.drawRoundRect(r.makeOffset(0, 8), 26, 26, P(color=col('#000000', 90), blur=10))
    c.drawRoundRect(r, 26, 26, P(color=col(bg)))
    c.drawString(text, -w / 2 + 22, size * 0.32, f, P(color=col(fg)))
    c.restore()


def _chunks(timeline):
    out = []
    for si, tl in enumerate(timeline):
        for cu in tl['cues']:
            parts = cu['caption'].split('|')
            total = sum(len(p) + 4 for p in parts); acc = 0
            a, b = tl['start'] + cu['start'], tl['start'] + cu['end']
            for i, p in enumerate(parts):
                s0 = a + (b - a) * acc / total; acc += len(p) + 4
                s1 = a + (b - a) * acc / total + (0.25 if i == len(parts) - 1 else 0)
                out.append((s0, s1, p))
    return out


def shot_times(shots, timeline):
    times = []
    for sh in shots:
        si, li, fr = sh['at']
        tl = timeline[si]
        if li == 0 and fr == 0: t = tl['start']
        else:
            cu = tl['cues'][li]; t = tl['start'] + cu['start'] + fr * (cu['end'] - cu['start'])
        times.append(t)
    end = timeline[-1]['start'] + timeline[-1]['D']
    return times + [end]


def make_frame(shots, hook_title, hook_fill='#ff3d7f'):
    cache = {}

    def frame(c, t, timeline):
        key = id(timeline)
        if key not in cache:
            cache[key] = (shot_times(shots, timeline), _chunks(timeline))
        times, chunks = cache[key]
        if not _OVER: _OVER.append(overlay_plate())
        i = max(k for k in range(len(shots)) if t >= times[k] - 1e-6)
        sh = shots[i]
        s = t - times[i]; L = max(times[i + 1] - times[i], 0.1); u = clamp(s / L)
        e = ease_in_out(u) * 0.55 + u * 0.45
        c.save()
        if i > 0 and s < 0.16:
            z = 1 + 0.07 * (1 - s / 0.16); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        (x0, y0, z0), (x1, y1, z1) = sh.get('cam', ((540, 960, 1.0), (540, 960, 1.12)))
        r0, r1 = sh.get('rot', (0, 0))
        side = 1 if i % 2 else -1
        plate(c, get_plate(sh['bg']), side * (50 - 100 * u) - (x1 - x0) * 0.15 * u, side * 30 * u, 1.04 + 0.09 * u)
        motes(c, t, 100 + i, 24, (0, 0, W, H), sh.get('dust', '#ffffff'), r=(2, 9), speed=70, a=90, blur=3)
        shake = 16 * max(0, 1 - abs(s - sh['shake']) / 0.25) if 'shake' in sh else 0
        c.save()
        camera(c, lerp(x0, x1, e), lerp(y0, y1, e), lerp(z0, z1, e), rot=lerp(r0, r1, e), shake=shake, t=t)
        sh['draw'](c, t, s, u)
        c.restore()
        if sh.get('fg', '#ffffff'):
            motes(c, t, 500 + i, 9, (0, 0, W, H), sh.get('fg', '#ffffff'), r=(14, 34), speed=150, a=55, blur=14)
        c.restore()
        c.drawImage(_OVER[0], 0, 0)
        if t < 2.7:
            sticker(c, hook_title, t + 0.12 if t < 2.45 else 0.35 * (2.7 - t) / 0.25, fill=hook_fill)
        for s0, s1, text in chunks:
            if s0 <= t < s1:
                caption_small(c, text.split(), t - s0, size=68)
                break
    return frame


def sheet(mod, outdir, cols=8, scale=0.2):
    """Contact sheet: one still in the middle of every shot. python3 engine/v2.py <module> <outdir> [scale]"""
    import json, os
    m = __import__(mod); tl = json.load(open(os.path.join(outdir, 'timeline.json')))
    times = shot_times(m.SHOTS, tl)
    w, h = int(W * scale), int(H * scale); n = len(m.SHOTS)
    per = cols * 2
    for page in range((n + per - 1) // per):
        surf = skia.Surface(cols * w, 2 * (h + 26)); c = surf.getCanvas(); c.clear(col('#000000'))
        for j in range(page * per, min(n, (page + 1) * per)):
            k = j - page * per; x, y = (k % cols) * w, (k // cols) * (h + 26)
            t = times[j] + (times[j + 1] - times[j]) * 0.6
            c.save(); c.translate(x, y + 26); c.clipRect(skia.Rect(0, 0, w, h)); c.scale(scale, scale)
            m.frame(c, t, tl); c.restore()
            c.drawString(f'{j} {times[j]:.1f}s +{times[j+1]-times[j]:.1f}', x + 4, y + 20, font(18), P(color=col('#ffffff')))
        surf.makeImageSnapshot().save(os.path.join(outdir, f'sheet_{page}.png'), skia.kPNG)
    print('shots', n, 'total', round(times[-1], 1), 'sheets', (n + per - 1) // per)


if __name__ == '__main__':
    import sys, os
    here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, 'episodes'))
    sheet(sys.argv[1], sys.argv[2], scale=float(sys.argv[3]) if len(sys.argv) > 3 else 0.2)
