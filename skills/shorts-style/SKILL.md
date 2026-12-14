---
name: shorts-style
description: Visual and motion rules for Little Why Lab science shorts, learned from high-view niche videos (cited by video and second). Use when writing, checking or restyling an episode, and in the daily style research.
---

# Little Why Lab – visual style (look v2)

Learn principles, never copy characters, designs, scripts or music from other creators.

## Sources studied (stills + frame-difference measurement; audio not analysed)
| ID | Video | Views when studied | Big picture changes | Nearly still |
|----|-------|--------------------|---------------------|--------------|
| S1 | Zack D. Films, "Why This Hiccup Trick Might Work" youtube.com/shorts/hcahsvfK6W4 | 2.7 M | not measured | not measured |
| S2 | Zack D. Films, "What Makes Tornadoes So Dangerous" /shorts/cR9b05Eykug | 2.5 M | 56 in 36 s | 0 % |
| S3 | Kurzgesagt, "Dust Is Not What You Think" /shorts/YqAI0oqtt7w | 3.1 M | 38 in 60 s | 3 % |
| S4 | Kurzgesagt, "Humans Can Regrow an Organ" /shorts/oNTaHYXQ4MM | 1.6 M | 32 in 60 s | 7 % |
| S5 | Zack D. Films, "How Having Four Arms Would Work" /shorts/1WCrN4aBesg (2026-12-13) | 2.6 M | 51 in 36 s | 0 % |
| S6 | Kurzgesagt, "Could You Have Two Hearts?" /shorts/_ak28Nr7JAU (2026-12-13) | 1.1 M | 16 in 74 s | 28 % |
| S7 | Zack D. Films (older, live-action stock), "Why Do We Yawn?" /shorts/G6_RZDvYdsk (2026-12-13) | 4.3 M | 19 in 29 s | 0 % |
| S8 | Zack D. Films, "Why Dirty Soap Still Cleans Your Hands" /shorts/zi__hgwsAhU (2026-12-14) | 1.9 M | 55 in 30 s | 0 % |
| S9 | Kurzgesagt, "Can Earth Run Out of Water?" /shorts/tZ8i1RxGSYM (2026-12-14) | 4.2 M | 29 in 78 s | 13 % |
| S10 | MinuteEarth, "The Coyote Paradox" /shorts/RYCVihgO3g8 (2026-12-14; counter-example) | 1.5 M | 1 in 73 s | 91 % |
| ours | ep_101 (ears, v2), 2026-12-14 | – | 27 in 64 s | 0 % |
| ours | v2 sample (knuckle, 21 s), 2026-12-13 | – | 11 in 21 s | 0 % |
| ours | old look, ep_094–097 | – | 4–8 per 62–67 s | 27–58 % |

## Rules
1. Full-bleed world in every shot. No white or empty gradient background, no small object floating in the middle. [S1 0.3–25.0 s; S3 6.4 s]
2. Start in the middle of an action, no intro. The first shot is a close-up of that action: the hands or object doing it
   fill most of the frame (at least 60 % of the width). No wide establishing shot (a plane in the sky) as the opener.
   [S1 0.3 s; S4 0.2 s; S8 0.2–3.0 s; S9 0.2–1.5 s]
3. Hook title on a sticker for the first ~2.5 s. [S4 0.2–2.2 s; S3 0.3 s]
4. New shot every ~2 s, with a hard cut. [S2; S3; S4]
5. Nothing ever stands still: camera move plus moving particles/parts in every shot. [S2; S3]
6. Change distance between shots: wide, medium, extreme close-up. [S1 0.3 / 4.5 / 9.1 / 18.2 s]
7. Show the mechanism from inside (cut-away, x-ray, zoom into the body/object). [S1 9.1–22.7 s]
8. Depth: blurred background or foreground, light from one side, shadows, rim light. [S2 16.3 s; S3 32.1 s]
9. Captions small, lower third, 2–4 words. [S1–S4]
10. Labels as small tags pointing at the thing. [S3 32.1 s; S4 5.2 s]
11. End by returning to the opening picture. [S3 70.6 vs 6.4 s; S1 25.0 s]
12. Give the viewer someone to feel with: a person with a clear reaction in the hook (where the topic touches the body or daily life) and again at the surprise or the ending. The expression must change on screen, not just sit there. [S6 0.2 s and 72 s; S5 2.0 s; S7 0.2–10 s]
13. Mark the thing being talked about: glowing outline on that part while it is named, moving chevrons for forces and flows. One mark at a time. [S5 16 s, 21 s, 26 s; S6 10 s]
14. When a person does something (pinch, point, hold, touch, stop), show it with a real hand on a sleeve, moving into
   place; never with cones, sticks or floating shapes. [S8 0.2–3.0 s, 8.5 s, 20 s; S9 78 s]

## Checklist before rendering / before posting
- [ ] Every shot passes rules 1, 5, 6, 8 (look at the preview stills at full size).
- [ ] No two neighbouring shots with the same framing.
- [ ] `python3 engine/motion.py video.mp4`: bigChanges ≥ 25 per 60 s and nearlyStill ≤ 10 % of samples.
- [ ] Captions never cover the key object; nothing important in the right 150 px / bottom 300 px.
- [ ] Facts checked; nothing scary; no third-party characters or brands.

## How to build it
- Toolkit: `engine/look.py` (bokeh_plate, plate, camera, shaded, speckle, motes, glow, caption_small, sticker, overlay_plate,
  person, highlight, flow_arrows).
- `person(c, x, y, t, s=1.2, expr='surprised', prev='neutral', k=prog(t, t0, 0.22), look=(0.7, 0.8))`: adult bust, head centre
  at (x, y). Expressions: neutral, surprised, thinking, worried, wince, yawn, aha. It blinks and breathes by itself.
  `skin` / `hair` / `shirt` take (light, base, dark) triples; one hair shape so far. Hands: `gesture` (below). Rule 12 does not
  mean every topic needs him: no person in topics where he would be decoration (planets, deep sea).
- `gesture(c, pose, ax, ay, elbow, s, rot, mirror, shirt=...)`: forearm + hand + cuff, drawn after `person`. Poses
  `open`, `point`, `fist`, `pinch`; (ax, ay) = fingertip / pinch point; put `elbow` low (about y + 850 from the head).
  Pinch on the nose: (x + 8, y + 80 + sin(t*2.1)*5), elbow (x + 330, y + 880), rot -32, mirror=True, person s=1.05.
  Animate by easing (ax, ay) in over ~0.4 s. `hand(...)` alone draws just the hand (wrist position).
- `highlight(c, path, t, age, behind=[front_paths])` and `flow_arrows(c, path, t, age)`; `age` = seconds since the word was spoken.
- Reference: `engine/samples/look_v2_knuckle.py` (shot list, cuts, punch on cut).
- Production episode = module in `engine/episodes/` with `EPISODE` (scenes with `name`, `draw=None`, `lines`, `sfx_fn`, `tail`)
  plus `def frame(c, t, timeline)` drawing in 1080x1920 space. `timeline[i]` has `D` and `cues[j]['start']` (seconds inside
  scene i). `run.py <ep> <out> preview` writes 4 stills per scene, `render` writes 1440x2560/60 fps. `review.py` does not
  apply to v2 episodes – use the preview stills and `motion.py`.

## Production notes (2026-12-13)
- Write v2 episodes with `engine/v2.py`: `SHOTS` list + `make_frame(...)`; captions are chunks split by `|`.
  Check with `python3 engine/v2.py <module> <out_dir>` (contact sheet, one still per shot) after `run.py ... audio`.
- Keep tags above world y≈1300 or they collide with the captions; zoomed shots need their own tag positions.

## Learning log (newest first; max. 2 changes per day)
- 2026-12-14 (research run): added hands and forearms (`hand`, `gesture`, rule 14) and sharpened rule 2 (opening
  close-up). Checked on stills (ep_101 pinch shot before/after), not yet in a posted video. Seen, not yet a rule: S9
  changes one object in place (lake drains and turns red, 3–6 s) instead of cutting. S10 reaches 1.5 M almost without
  motion (one video, established channel – unsicher; rules 4/5 stay). TikTok, Windsor 2026-12-14: v2 rust 28.7 s of 73 s
  (39 %, 34 views), v2 cat eyes 15.1 s of 62 s (24 %, 87 views) vs. mean 16 % for 21 old-look posts of the last 14 days
  – n=2 and under a day old: unsicher. YouTube: no v2 numbers in Windsor yet. Open: second character look, holding
  objects, hands seen from the palm side.
- 2026-12-13 (research run): added `person` (rule 12) and `highlight` / `flow_arrows` (rule 13); checked on stills and a 5 s probe
  (character hook + joint with marked capsule), not yet in a posted video. Seen, not yet a rule: S5 holds one continuous push-in
  for the first ~3 s before fast cuts. S6 reaches 1.1 M with far fewer cuts and 28 % still samples (one video, big existing
  audience – uncertain, rules 4/5 stay). No v2 video posted yet, so no retention comparison (unsicher). Open (then): hands, arms,
  second character look.
- 2026-12-13: first version (rules 1–11). Open: hands and faces still look simple; no character yet; no data yet on whether viewers watch longer.
