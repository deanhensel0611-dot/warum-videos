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
| ours | old look, ep_094–097 | – | 4–8 per 62–67 s | 27–58 % |

## Rules
1. Full-bleed world in every shot. No white or empty gradient background, no small object floating in the middle. [S1 0.3–25.0 s; S3 6.4 s]
2. Start in the middle of an action, no intro. [S1 0.3 s; S4 0.2 s]
3. Hook title on a sticker for the first ~2.5 s. [S4 0.2–2.2 s; S3 0.3 s]
4. New shot every ~2 s, with a hard cut. [S2; S3; S4]
5. Nothing ever stands still: camera move plus moving particles/parts in every shot. [S2; S3]
6. Change distance between shots: wide, medium, extreme close-up. [S1 0.3 / 4.5 / 9.1 / 18.2 s]
7. Show the mechanism from inside (cut-away, x-ray, zoom into the body/object). [S1 9.1–22.7 s]
8. Depth: blurred background or foreground, light from one side, shadows, rim light. [S2 16.3 s; S3 32.1 s]
9. Captions small, lower third, 2–4 words. [S1–S4]
10. Labels as small tags pointing at the thing. [S3 32.1 s; S4 5.2 s]
11. End by returning to the opening picture. [S3 70.6 vs 6.4 s; S1 25.0 s]

## Checklist before rendering / before posting
- [ ] Every shot passes rules 1, 5, 6, 8 (look at the preview stills at full size).
- [ ] No two neighbouring shots with the same framing.
- [ ] `python3 engine/motion.py video.mp4`: bigChanges ≥ 25 per 60 s and nearlyStill ≤ 10 % of samples.
- [ ] Captions never cover the key object; nothing important in the right 150 px / bottom 300 px.
- [ ] Facts checked; nothing scary; no third-party characters or brands.

## How to build it
- Toolkit: `engine/look.py` (bokeh_plate, plate, camera, shaded, speckle, motes, glow, caption_small, sticker, overlay_plate).
- Reference: `engine/samples/look_v2_knuckle.py` (shot list, cuts, punch on cut).
- Production episode = module in `engine/episodes/` with `EPISODE` (scenes with `name`, `draw=None`, `lines`, `sfx_fn`, `tail`)
  plus `def frame(c, t, timeline)` drawing in 1080x1920 space. `timeline[i]` has `D` and `cues[j]['start']` (seconds inside
  scene i). `run.py <ep> <out> preview` writes 4 stills per scene, `render` writes 1440x2560/60 fps. `review.py` does not
  apply to v2 episodes – use the preview stills and `motion.py`.

## Learning log (newest first; max. 2 changes per day)
- 2026-12-13: first version (rules 1–11). Open: hands and faces still look simple; no character yet; no data yet on whether viewers watch longer.
