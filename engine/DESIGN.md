# Design pass – directing method for every episode

Read this before writing an episode, together with `style_guide.md` (look, palette, sounds) and `ep_001` (code structure).
The brand look in `style_guide.md` stays as it is. This page is about **directing**: structure, camera, staging,
sound and review.

*Credit:* the method is adapted from the directing guide of **Lemo-Opuscar** by Lemomo / LemoLab
(https://github.com/lemomo-ai/lemo-opuscar). Its guides are CC BY-NC 4.0 and its code is MIT. Nothing is copied
here: the rules are rewritten for our Python/Skia engine and our 9:16 explainer format. The library itself (Node,
headless Chrome, 99 film styles) is **not** used, because the channel's look is fixed.

## 1. Treatment first (in the episode docstring, before any drawing code)

Under the fact list, add a short `Treatment:` block:

1. **Three candidate structures** (one line each), for example a myth → truth flip, a journey along one path, a
   before/after, a size/scale reveal, a countdown, a comparison of two things. Then say which one you chose and why.
   The first idea is usually the cliché, so don't just take it.
2. **Arc:** setup → turn (the aha) → ending that echoes the hook (bookend, scale reveal, or the hook question
   answered in one image).
3. **Benchmark:** one or two reference works for this topic. Write what to learn from them (pacing, staging, colour
   logic) and what not to take (designs, characters, shots).
4. **Signature shot:** one moment only animation can do, placed on the aha. Examples: a feather's comb turning big
   swirls into small ones, a ring that becomes the next scene, a number that rolls and lands. Mark that scene
   `signature=True`.
5. **Camera plan:** one line per scene with the move and the reason (§2).
6. **Not yesterday's film:** the opening image, signature shot and ending must differ from the previous episode's.

## 2. Camera grammar (engine: per-scene `cam=dict(...)`, see `lib.cam_transform`)

Use **at least 4 different moves per episode**, each with a reason. A scene without `cam` gets the slow push.

| `kind` | Means | Use for | Typical `amount` |
|---|---|---|---|
| `push` (default) | attention, reading time | an explanation scene, a label being read | 0.035–0.06 |
| `pull` | reveal: "here's the whole picture / the real scale" | a cold open on a detail; the bonus fact | 0.15–0.25 |
| `punch` | impact | the aha beat (`start=` cue time + offset, `focus=(x, …)`) | 0.12–0.25 |
| `pan` | travel, comparison side by side | a journey; A vs B | 0.06–0.12 |
| `tilt` | descend / look down | depth, below sea level, roots, layers | 0.06–0.12 |
| `still` | a held breath | the beat right before the aha, or the outro | – |

Zooms always pivot on the label line (y≈700). The stage spreads downward and sideways, so pills at y≈690 never
drift into the caption zone. Only `focus` x is used. Keep subjects inside 620–1580 at the **zoomed** size.

## 3. Staging

- At key moments the subject fills **at least a third of the frame height**. Too small or too far away is the most
  common failure.
- **One label or one number per screen.** Comparisons go in the voice; the screen shows a name and a number.
- Never colour on the same colour (red on red, cream on cream). Dark scenes need light subjects.
- Captions never cover the subject. Nothing important in the right 150 px or the bottom 300 px.

## 4. Motion

- Meaningful moves get **anticipation → action → overshoot → settle**: a small dip before a jump, `ease_back` for
  arrivals.
- Blend between poses with easing; never switch a pose inside an `if`. The only exception is a deliberate one-frame
  pop.
- Pace: alternate fast and slow, put in one clear acceleration, and give the viewer **one breath** (a held, calmer
  shot) per video. A video at one even speed feels long.

## 5. Sound

- **Every visible action has a sound**, matched to it: pop = appears (no whoosh, ever – Dean 2026-12-14), click = small mechanical, boing
  = impact. Signature sounds stay as in `style_guide.md`.
- **One near-silence before the aha:** leave at least 0.6 s with no sfx right before the `ding`.
- **Sound bridges:** at least twice per video, start the next scene's sound (never a whoosh) in the last 0.2 s of a scene, or let the
  ambience run across the cut.

## 6. Review loop (mandatory, before the render)

1. `python3 engine/run.py <ep> /tmp/out/ep_NNN preview` (writes the audio and timeline).
2. `python3 engine/review.py <ep> /tmp/out/ep_NNN` gives contact sheets, a frame every 1.5 s across the whole video, in
   `/tmp/out/ep_NNN/review/`, plus the automatic checks (caption hold times, number of camera moves, signature
   scene, transitions, length).
3. Look at every sheet (Read tool), **two passes**: first story and staging, then details (overlaps, cut-off text,
   jaggies, tiny subjects).
4. For each key action (aha, punch, a reveal), render a strip of frames 0.2 s apart and check them enlarged.
5. **Fix everything in one round**, re-run `review.py` once, then render.

## 7. Failures we keep seeing (check these on the contact sheet)

- Subject too small, or pushed against the frame edge.
- A stage label that says something different from the spoken line at the same moment.
- Text or objects in the caption zone (clouds, satellites, rings).
- A camera move that pushes a label or subject out of the safe area.
- Too dark to read, or colour on the same colour.
- Messy props: random branches, overlapping arrows, two things that look alike but mean different things.
