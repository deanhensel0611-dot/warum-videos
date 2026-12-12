"""Look v2: full-bleed 2.5D toolkit (depth, light, constant motion, small captions).

Rules behind it: skills/shorts-style/SKILL.md. Draw in a 1080x1920 space; the caller scales if needed.
"""
import math, multiprocessing, os, random, subprocess
import skia
from lib import col, P, clamp, lerp, ease_out, ease_in_out, ease_back, font

W, H = 1080, 1920


def grad(x0, y0, x1, y1, cols, pos=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(x0, y0), skia.Point(x1, y1)], cols, pos))


def glow(c, x, y, r, hexcol, a=200):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(
        skia.Point(x, y), r, [col(hexcol, a), col(hexcol, 0)])))


def bokeh_plate(top, bottom, blobs, seed=1, n=26, blur=38):
    """Pre-rendered out-of-focus background (made once, then only moved). Bigger than the frame for camera room."""
    pw, ph = int(W * 1.5), int(H * 1.5)
    s = skia.Surface(pw, ph); c = s.getCanvas()
    c.drawRect(skia.Rect(0, 0, pw, ph), grad(0, 0, 0, ph, [col(top), col(bottom)]))
    rnd = random.Random(seed)
    for _ in range(n):
        c.drawCircle(rnd.uniform(0, pw), rnd.uniform(0, ph), rnd.uniform(40, 190),
                     P(color=col(rnd.choice(blobs), rnd.randint(60, 150)), blur=blur))
    return s.makeImageSnapshot()


def plate(c, img, x=0.0, y=0.0, zoom=1.0):
    c.save(); c.translate(W / 2 + x, H / 2 + y); c.scale(zoom, zoom)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear))
    c.restore()


def camera(c, cx, cy, zoom, rot=0.0, shake=0.0, t=0.0):
    """Look at world point (cx, cy). Always call inside save()/restore()."""
    sx = math.sin(t * 61) * shake; sy = math.cos(t * 47) * shake
    c.translate(W / 2 + sx, H / 2 + sy); c.rotate(rot); c.scale(zoom, zoom); c.translate(-cx, -cy)


def shaded(c, path, light, base, dark, rim='#ffffff', depth=34, lx=-1.0, ly=-1.0, shadow=True, outline=None):
    """Volume shading: drop shadow, key-to-dark gradient, inner core shadow and a rim light."""
    b = path.getBounds()
    if shadow:
        c.save(); c.translate(-lx * depth * 0.8, -ly * depth * 0.8)
        c.drawPath(path, P(color=col('#000000', 80), blur=depth * 0.9)); c.restore()
    c.drawPath(path, grad(b.left() if lx < 0 else b.right(), b.top(), b.right() if lx < 0 else b.left(), b.bottom(),
                          [col(light), col(base), col(dark)], [0.0, 0.45, 1.0]))
    c.save(); c.clipPath(path, doAntiAlias=True)
    c.save(); c.translate(lx * depth, ly * depth)
    c.drawPath(path, P(color=col(dark, 150), stroke=depth * 2.0, blur=depth * 0.7)); c.restore()
    c.save(); c.translate(-lx * depth * 0.42, -ly * depth * 0.42)
    c.drawPath(path, P(color=col(rim, 130), stroke=depth * 0.55, blur=depth * 0.28)); c.restore()
    c.restore()
    if outline:
        c.drawPath(path, P(color=col(outline, 170), stroke=3))


def speckle(c, path, seed, hexcol, n=220, r=(2, 7), a=70):
    b = path.getBounds(); rnd = random.Random(seed)
    c.save(); c.clipPath(path, doAntiAlias=True)
    for _ in range(n):
        c.drawCircle(rnd.uniform(b.left(), b.right()), rnd.uniform(b.top(), b.bottom()), rnd.uniform(*r),
                     P(color=col(hexcol, rnd.randint(a // 2, a))))
    c.restore()


def motes(c, t, seed, n, rect, hexcol, r=(3, 10), speed=30, a=170, blur=0.0):
    """Drifting particles: something always moves."""
    x0, y0, x1, y1 = rect; rnd = random.Random(seed)
    for i in range(n):
        px, py, ph = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0, 6.3)
        rr = rnd.uniform(*r); v = rnd.uniform(0.4, 1.0) * speed
        x = x0 + (px - x0 + t * v * 0.7 + math.sin(t * 1.7 + ph) * 26) % (x1 - x0)
        y = y0 + (py - y0 - t * v + math.cos(t * 1.3 + ph) * 18) % (y1 - y0)
        k = 0.6 + 0.4 * math.sin(t * 3 + ph)
        c.drawCircle(x, y, rr, P(color=col(hexcol, int(a * k)), blur=blur))


def overlay_plate():
    """Vignette + fine grain, rendered once."""
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(0)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(W / 2, H * 0.46), H * 0.66, [col('#000000', 0), col('#000000', 0), col('#05030f', 150)], [0.0, 0.55, 1.0])))
    rnd = random.Random(5)
    for _ in range(26000):
        c.drawRect(skia.Rect.MakeXYWH(rnd.uniform(0, W), rnd.uniform(0, H), 2, 2),
                   skia.Paint(Color=col(rnd.choice(['#ffffff', '#000000']), 14)))
    return s.makeImageSnapshot()


def _text(c, text, x, y, size, fill, stroke='#140c24', sw=0.2):
    f = font(size); w = f.measureText(text)
    c.drawString(text, x - w / 2, y + 6, f, P(color=col('#000000', 110), blur=8))
    sp = P(color=col(stroke), stroke=size * sw); sp.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(text, x - w / 2, y, f, sp)
    c.drawString(text, x - w / 2, y, f, P(color=col(fill)))
    return w


def caption_small(c, words, age, y=1420, size=68, hi=None):
    """2-4 words in the lower third; CAPS words are yellow."""
    k = 0.85 + 0.15 * ease_back(clamp(age / 0.18), 2.0)
    f = font(size); space = f.measureText(' ')
    widths = [f.measureText(w) for w in words]; total = sum(widths) + space * (len(words) - 1)
    c.save(); c.translate(W / 2 - 30, y); c.scale(k, k)
    x = -total / 2
    for w, ww in zip(words, widths):
        caps = len([ch for ch in w if ch.isalpha()]) >= 3 and w.upper() == w
        _text(c, w, x + ww / 2, 0, size, '#ffd93d' if caps else '#ffffff')
        x += ww + space
    c.restore()


def sticker(c, lines, age, y=340, size=96, fill='#ff3d7f', rot=-3.0):
    """Big hook title on a chunky sticker, only for the first seconds."""
    k = ease_back(clamp(age / 0.35), 2.2)
    if k <= 0: return
    f = font(size); wmax = max(f.measureText(l) for l in lines); lh = size * 1.12
    c.save(); c.translate(W / 2 - 20, y); c.rotate(rot); c.scale(k, k)
    r = skia.Rect(-wmax / 2 - 46, -size * 0.95 - 26, wmax / 2 + 46, -size * 0.95 + lh * len(lines) + 30)
    c.drawRoundRect(r.makeOffset(0, 16), 46, 46, P(color=col('#000000', 90), blur=14))
    c.drawRoundRect(r, 46, 46, P(color=col(fill)))
    c.drawRoundRect(r, 46, 46, P(color=col('#ffffff'), stroke=10))
    for i, l in enumerate(lines):
        _text(c, l, 0, i * lh, size, '#ffffff', stroke='#7a0f3c', sw=0.14)
    c.restore()


# ---------------- production runner: 1440x2560, 60 fps, two processes ----------------
OUT_W, OUT_H, OUT_FPS = 1440, 2560, 60
_JOB = {}


def still(frame_fn, t, path, scale=0.5):
    s = skia.Surface(int(W * scale), int(H * scale)); c = s.getCanvas(); c.scale(scale, scale)
    frame_fn(c, t); s.makeImageSnapshot().save(path, skia.kPNG)


def _chunk(k):
    frame_fn, first, last, path = _JOB['fn'], *_JOB['parts'][k], f"{_JOB['out']}.part{k}.mp4"
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{OUT_W}x{OUT_H}',
                          '-r', str(OUT_FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', path],
                         stdin=subprocess.PIPE)
    s = skia.Surface(OUT_W, OUT_H); c = s.getCanvas()
    for n in range(first, last):
        c.resetMatrix(); c.scale(OUT_W / W, OUT_H / H); frame_fn(c, n / OUT_FPS)
        p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError('ffmpeg failed for ' + path)
    return path


def render_video(frame_fn, dur, audio, out):
    """Render frame_fn(canvas, t) (1080x1920 space) and mux with audio at -14 LUFS."""
    n = int(round(dur * OUT_FPS)); mid = n // 2
    _JOB.update(fn=frame_fn, out=out, parts=[(0, mid), (mid, n)])
    with multiprocessing.get_context('fork').Pool(2) as pool: parts = pool.map(_chunk, [0, 1])
    lst = out + '.txt'
    with open(lst, 'w') as f: f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', audio, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', out], check=True)
    for p in parts + [lst]: os.remove(p)
