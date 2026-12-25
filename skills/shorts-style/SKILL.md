---
name: shorts-style
description: Visual and motion rules for Little Why Lab science shorts, learned from high-view niche videos (cited by video and second). Use when writing, checking or restyling an episode, and in the daily style research.
---

# Little Why Lab – visual style (current: look v3 paper collage)

Learn principles, never copy characters, designs, scripts or music from other creators.

## Look v3 (current since 2026-12-14) – rules
Code: `engine/paper.py`, template `engine/samples/paper_ears.py`. Where the v2 parts below disagree, this section wins.
- V1. Nothing freezes: `idle(c, t)` before `presenter` (slow sway), `boil(t, n)` on each card (stop-motion re-placing, 8 fps).
  [P1 0 % still samples]
- V2. The feeling shows outside the face too: call `accents(c, t, st)` right after `presenter` (dashes = surprise, drops =
  worry, "?" = thinking; neutral/smile/yawn draw nothing). Choose `Acting` faces so this has a reason. [P1 1.0–26 s]
- V3. Colour mood at turning points only, 2–3 per video: `wash(c, colour, t, start, end)` right after the background, with a
  paper slide on its start. Terracotta `#b9503c` = the problem/pain, teal `#2f6f6a` = the aha, blue `#3d5a80` = warning.
  Never more than ~6 s each. [P1 20 s; K7 7 s vs 16 s]
- V4. Card on top, caption in the middle, presenter below; one key word per caption in terracotta; numbered badge for
  steps. [P1 2.5–26 s]
- V5. Hook title from frame 0: `hook_title(c, t, ('WHY DO EARS', 'POP?'), end)` drawn last, about 5 words, gone by the
  first layout change (~2–3 s). Use the `'hook'` layout for the opening so the card sits under the title.
  [K8 0.1–3.0 s; K7 0–2.5 s]
- V6. Open inside the action: call `closeup(c, age, fx, fy)` first in the first card's `inner()`, aimed at the thing that
  acts (wings, eardrum, hand); it holds ~1 s and pulls back. Check frame 0: the object must fill the card, not be on
  its way in from outside. [Z10 0.1–1.0 s; Z11 0.1–2.5 s]
- V7. One dial for the one quantity of the story: `meter(c, t, meter_value(t, keys), label, age=…)` right after
  `cards`, so it stays while the cards change. The needle moves on the sentence that changes the quantity. Label ≤ 12
  characters. Not during the hook title, not in the `host` layout; only if the topic really has such a quantity
  (pressure, nerve signal, speed). [K9 8–17 s]
- V8. The presenter holds the thing of the topic: gesture `'hold'` plus `presenter(..., held=prop if
  st['gesture'] == 'hold' else None)`; use it in the hook (from frame 0) and again at the "try it" ending where it fits.
  Draw the prop around (0, 0) = grip, up negative, ≤ 200 wide. [Z12 2.0–16 s; same idea as older rule 14]
- V9. More pictures per card: `swap(c, age, [(0, fn, colour), (1.5, fn2, colour2), ...])` inside a card's `inner()` cuts
  between pictures every ~1.5 s with a paper strip sweeping across; use clearly different colours per beat. Aim at 1 big
  change per ~2 s overall (niche videos 0.4–1.6 per s, ours 0.23). [K10 4.6–34.6 s; Z14 4.6–27 s (every 0.4 s); K11 7–37 s]
- V10. Amounts as paper bars: `bars(c, age, [(label, 0..1, colour, shown), ...], unit)` (2–3 rows, grow one after the
  other, value pops at the end) instead of only a dial. [K11 49–57 s]
- V11. Name things with a pointing label: `tag(c, age, 'Isobutane', x, y, tx, ty, colour, delay=…)` inside a card; it pops
  in on the word. One tag per beat, ≤ 12 characters. [K12 15 s]
- V12. Single-object beats: `hero(c, age, fn)` puts ONE object alone on a full colour field (pop-in, then breathing) as a
  `swap` beat; change the field colour every beat (blue → white → purple → teal → magenta). [K12 20 s, 28 s, 36 s, 45 s]
- V13. Big numbers count up: `stat(c, age, 180000, 'Preventable cases', hexcol, x, y)` – paper pill, number counts
  from 0 in ~1 s, label strip above (≤ 28 characters). Use it where the story has one striking figure; only figures
  from a checked source. [K13 22 s "180,000"; K13 40 s "~25 %" with arrow]
- V14. Flow shown as chevrons on the object: `flow(c, age, x0, y0, x1, y1, hexcol)` streams paper chevrons along a line
  (one flow per card, over the object that moves or is pushed). [Z17 19–29 s; same idea as older rule 13]
- Targets: `motion.py` bigChanges ≥ 12 per 60 s, nearlyStill ≤ 10 % of samples (ears sample now 14 and 9 %).
- Open: card-only layout leaves the lower third empty; some cards stay half empty for >1 s (pinch and tips list);
  presenter never leaves the centre (P1 moves to one side at 16–18 s). Captions of long words: fixed in the template
  2026-12-18 (whole line shrinks to ≤ 940 px); older episodes unchanged.

## Sources studied (stills + frame-difference measurement; audio not analysed)
| ID | Video | Views when studied | Big picture changes | Nearly still |
|----|-------|--------------------|---------------------|--------------|
| Z17 | Zack D. Films, "How Air Pressure Traps A Ping-Pong Ball" /shorts/blaPTRIahfY (2026-12-25) | n/a | 30 in 30 s | 0 % |
| K13 | Kurzgesagt, "Something in Your Kitchen Could Save Millions of Lives!" /shorts/3X0UcSRQOY4 (2026-12-25) | n/a | 44 in 70 s | 7 % |
| Z16 | Zack D. Films, "How The Fake Bounce Trick Works" /shorts/f4maj812xzQ (2026-12-24) | n/a | 40 in 26 s | 0 % |
| Z15 | Zack D. Films, "Why Airplane Bathrooms Have Ashtrays" /shorts/l6wc3_g3phc (2026-12-24) | n/a | 34 in 30 s | 0 % |
| K12 | Kurzgesagt, "Cool Down Your Room... With a FRIDGE?" /shorts/NKeZ_HRk_O8 (2026-12-24) | n/a | 22 in 72 s | 28 % |
| K11 | Kurzgesagt, "There Is a Secret World Beneath Your Feet!" /shorts/Lz9FwIaCNIE (2026-12-22) | n/a | 29 in 76 s | 10 % |
| Z14 | Zack D. Films, "Why The Empire State Building Has A Mast" /shorts/aqI-PuWGJi0 (2026-12-22) | n/a | 55 in 35 s | 0 % |
| K10 | Kurzgesagt, "What Happens If We Spin the Earth Twice as Fast?" /shorts/hCkyIuXEGGk (2026-12-22) | n/a | 26 in 82 s | 7 % |
| Z13 | Zack D. Films, "Husband Builds Rotating House For His Wife" /shorts/Mgy7moopq5E (2026-12-18) | 1.2 M | 39 in 33 s (first 33 s measured) | 0 % |
| Z12 | Zack D. Films, "Why Alaskan Mud Flats Are So Dangerous" /shorts/sCt5wtDDwnY (2026-12-17) | 2.4 M | 33 in 32 s | 0 % |
| K9 | Kurzgesagt, "How Stress Changes Your Brain" /shorts/IvtsVHzMLwY (2026-12-17) | 2.1 M | 41 in 70 s | 11 % |
| B1 | Be Smart, "Why don't humans have tails?" /shorts/c1b6adSrK3g (2026-12-17; real host; first 60 s measured) | 2.7 M | 24 in 60 s | 32 % |
| ours | ep_107 (mint, v3), 2026-12-17 | – | 15 in 66 s | 7 % |
| P1 | Dean's approved paper-style reference, "How People Make These Animated Videos With Claude" /shorts/6xhyB8Hlznc (2026-12-15) | 0.28 M | 9 in 48 s | 0 % |
| Z10 | Zack D. Films, "How Piranhas Replace Their Teeth" /shorts/8R5i8MVBIJE (2026-12-16) | 2.6 M | 44 in 26 s | 0 % |
| Z11 | Zack D. Films, "How The Hollow Mask Illusion Works" /shorts/MCgVP8OKo5c (2026-12-16) | 1.7 M | 50 in 34 s | 0 % |
| K8 | Kurzgesagt, "What If You Never Slept?" /shorts/hiIIGMeMEuE (2026-12-16) | 3.1 M | 30 in 70 s | 21 % |
| ours | ep_106 (crickets, v3), 2026-12-16 | – | 16 in 62 s | 7 % |
| K7 | Kurzgesagt, "The Deadliest Thing in Your Kitchen" /shorts/2cK8l5Yg5w8 (2026-12-15) | 5.4 M | 43 in 67 s | 11 % |
| Z9 | Zack D. Films, "Why Moms Are So Good At Finding Things" /shorts/xgrfQMgRBw0 (2026-12-15) | 5.7 M | 96 in 43 s | 0 % |
| ours | v3 ears sample before 2026-12-15 | – | 4 in 62 s | 27 % |
| ours | v3 ears sample after 2026-12-15 | – | 15 in 62 s | 9 % |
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

## Older general rules (from v2; 1, 9 and the cut pace do not apply to the paper look)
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
- [ ] Preview stills checked at full size; accents and washes cover no caption, badge or hand.
- [ ] `python3 engine/motion.py video.mp4` meets the v3 targets above.
- [ ] Captions never cover the key object; nothing important in the right 150 px / bottom 300 px.
- [ ] Facts checked; nothing scary; no third-party characters or brands.

## Learning log (newest first; max. 2 changes per day)
- 2026-12-25 (research run): measured Z17 and K13 (table; frame grids worked). Seen: Z17 starts with the object (ball)
  held in a hand at 0.1 s and cuts the camera every ~0.4 s in the first 3 s (hand close-up, into the funnel, face from above),
  then ends on macro shots of the mechanism with chevrons and particles on the object; K13 holds the hook title 3.5 s over a
  character with eyes, then each beat is a new colour field with one object or one big number (180,000). Added `stat`
  (V13) and `flow` (V14) to `engine/paper.py`; checked on a probe sheet (/tmp/probe/p2.png), not yet used in an episode,
  template unchanged. Windsor not queried (reads paused earlier) → no numbers (unsicher).
- 2026-12-24 (research run): measured Z15, Z16, K12 (table; frame grids worked in the pane). Seen: K12 holds the hook title
  ~3 s over a character that blinks and sweats, then every beat is one object on its own full colour field (aubergine on
  purple 20 s, tagged molecule 15 s, thermometer with eyes 36 s); Z15 cuts the camera every ~0.5–1 s, caption small in the
  lower third, a close reaction face (hand on chin) at 2 s, then single objects (sign + ashtray) at 8 s. Added `tag` (V11) and
  `hero` (V12) to `engine/paper.py`; checked on a probe sheet (/tmp/probe/p.png), not yet used in an episode, template
  unchanged. Windsor not queried (reads were paused earlier) → no numbers (unsicher).
- 2026-12-22 (research run): measured K10, K11, Z14 (table). Pace is the gap: 0.3–1.6 big changes per second vs 0.23 for
  our v3. Added `swap` (V9: hard cuts inside a card) and `bars` (V10) to `engine/paper.py`; checked on a probe sheet
  (/tmp/probe.png), not yet used in an episode, template unchanged. Seen, not yet rules: K10 holds the hook title 3 s while
  the globe visibly spins; Z14 keeps a moving 3D camera in every shot and a small one-line caption; K11 opens with the
  boot stomping into soil, then the camera drops underground. Windsor not queried (reads were paused) → no numbers (unsicher).
- 2026-12-18 (research run, short): browser pane was hidden, frame grids came out black, so only frame-difference was
  measured (Z13: 39 big changes in 33 s, 0 % still – same ~70/min pace as other Zack D. videos; our v3 is ~15/min).
  Change: template caption auto-fit for long words (Open item from 2026-12-17). Not yet in a posted video; checked by
  syntax only, no render. Windsor not queried (unsicher). Next: raise big-change rate of v3 cards toward ~30/min.
- 2026-12-17 (research run): added `meter` / `meter_value` (V7) and the `'hold'` gesture with `held=` prop (V8);
  template `paper_ears.py` uses both. Checked on stills and a full 62 s render; not yet in a posted video. Seen, not yet
  rules: K9 puts a jagged burst behind the person at the peak (10–17 s); B1 lets diagrams build piece by piece between
  host shots (70–138 s). Windsor: reads still paused (two accounts, one-account plan) → no numbers (unsicher).
- 2026-12-16 (research run): added `hook_title` + `'hook'` layout (V5) and `closeup` (V6); template `paper_ears.py` uses
  both (before, frame 0 was an almost empty sky with no text). Checked on frames of a full render; not yet in a posted
  video. Seen, not yet rules: Z11 marks forces with animated dashed arrows on the object (6–7 s); K8 changes one diagram
  in place while the frame stays (16–22 s). Windsor: reads still paused (two accounts, one-account plan) → no numbers
  (unsicher).
- 2026-12-15 (research run, first on v3): added (1) life: `boil`, `idle`, `accents`, and (2) colour `wash` at turning points;
  template `paper_ears.py` uses both. Checked on full-size stills and a full 62 s render; not yet in a posted video.
  Seen, not yet rules: K7 opens with a title banner held over 2.5 s while the objects change every ~1 s, and shows amounts
  as repeated icons (7 s); Z9 opens from inside the fridge looking out (0.2 s). Windsor: reads paused (two accounts on a
  one-account plan), so no comparison with our videos (unsicher).
- 2026-12-13/14 entries below describe the retired v2 look (`look.py`, `v2.py`, `props_v2.py`; old episodes still use them).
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
