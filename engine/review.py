"""Design review for an episode (see engine/DESIGN.md).

python3 engine/review.py <episode_module> <out_dir> [step_seconds]

Needs <out_dir>/timeline.json (run `run.py ... audio` or `preview` first). Writes
<out_dir>/review/sheet_N.jpg - contact sheets with a frame every `step` seconds (default 1.5) across the whole video,
each frame stamped with scene + time - and prints the automatic checks:
  - caption hold: every caption stays >= max(1.8 s, spoken line + 0.25 s) (captions are word-synced to the voice)
  - camera: number of different camera moves (goal >= 4) and whether one scene is marked signature=True
  - transitions: no type more than twice
  - length: 60-90 s (E2 window 62-68 s)
Exit code 1 if a hard check fails.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'episodes'))
import lib
from PIL import Image, ImageDraw

mod, outdir = sys.argv[1], sys.argv[2]
step = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
ep = __import__(mod).EPISODE
tl = json.load(open(os.path.join(outdir, 'timeline.json')))
total = sum(s['D'] for s in tl)
fails, warns = [], []

# --- caption hold times ---
for s in tl:
    cues = s['cues']
    for i, cu in enumerate(cues):
        shown_until = cues[i + 1]['start'] if i + 1 < len(cues) else s['D']
        hold = shown_until - cu['start']
        spoken = cu['end'] - cu['start']
        need = max(1.8, spoken + 0.25)   # word-synced captions: readable >= 1.8 s and never gone before the line ends
        if hold + 1e-3 < need:
            warns.append(f"scene {s['si']} caption '{cu['caption']}' shown {hold:.2f}s < {need:.2f}s")

# --- camera variety ---
kinds = []
for sc in ep['scenes']:
    cam = sc.get('cam', {}); kinds.append(cam.get('kind', 'push'))
distinct = sorted(set(kinds))
sig = [i for i, sc in enumerate(ep['scenes']) if sc.get('signature')]
if len(distinct) < 4: warns.append(f"only {len(distinct)} camera moves {distinct} (goal >= 4)")
if not sig: warns.append("no scene marked signature=True (one signature shot per episode)")

# --- transitions ---
from collections import Counter
tr = Counter()
for si in range(1, len(ep['scenes'])):
    tr[ep['scenes'][si].get('trans', lib.TRANSITIONS[(si - 1) % len(lib.TRANSITIONS)])] += 1
for k, v in tr.items():
    if v > 2: fails.append(f"transition '{k}' used {v}x (max 2)")

# --- length ---
if not (60 <= total <= 90): fails.append(f"length {total:.1f}s outside 60-90 s")
elif not (62 <= total <= 68): warns.append(f"length {total:.1f}s outside the E2 window 62-68 s")

# --- contact sheets ---
rdir = os.path.join(outdir, 'review'); os.makedirs(rdir, exist_ok=True)
frames = []; t_abs = 0.0; starts = []
acc = 0.0
for s in tl: starts.append(acc); acc += s['D']
tt = 0.3
while tt < total:
    si = max(i for i, st in enumerate(starts) if st <= tt)
    frames.append((si, tt - starts[si], tt)); tt += step
thumbs = []
for k, (si, t, ta) in enumerate(frames):
    s = tl[si]; prev = None if si == 0 else (tl[si - 1]['D'], tl[si - 1]['cues'])
    p = os.path.join(rdir, f'_f{k}.jpg')
    lib.frame(ep, si, t, s['D'], s['cues'], p, prev)
    im = Image.open(p).resize((270, 480)); os.remove(p)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 270, 22], fill=(27, 42, 74))
    d.text((6, 4), f"s{si} {ta:5.1f}s ({kinds[si]})", fill=(255, 255, 255))
    thumbs.append(im)
per = 24; cols = 8
for n in range(0, len(thumbs), per):
    chunk = thumbs[n:n + per]; rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new('RGB', (270 * cols, 480 * rows), 'white')
    for i, im in enumerate(chunk): sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(os.path.join(rdir, f'sheet_{n // per + 1}.jpg'), quality=85)

print(f"length {total:.1f}s | camera moves {distinct} | signature scenes {sig} | transitions {dict(tr)}")
for w in warns: print('WARN', w)
for f in fails: print('FAIL', f)
print('sheets:', sorted(x for x in os.listdir(rdir) if x.startswith('sheet_')))
sys.exit(1 if fails else 0)
