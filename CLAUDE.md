# Little Why Lab – daily production

Animated 60–75 s vertical explainer shorts: **science explained simply, for a general audience (curious adults and teens; families welcome)** – NOT kid-directed (since 2026-11-18, Dean's decision; episodes 1–13 were the old kids format). In **English**, for **TikTok and YouTube Shorts only** (Instagram is not used).
Owner: Dean. He talks German – write all chat messages to him in **German**, the videos themselves in **English**.

## Look v3 Papier-Collage – aktuelle Laufanleitung (ab 2026-12-14, von Dean freigegeben)
**Dieser Abschnitt ersetzt „Look v2“, „Daily run“ Schritt 2–6, „Episode format“ (Look und Ton) und alle Angaben zu 4 Videos pro Tag weiter unten und im Text der geplanten Aufgabe.**
- Dean: die gezeichneten Looks (v1/v2) wirken wie KI-Slop (auch laut Kommentaren). Den Papier-Stil hat er freigegeben. Vorbild: youtube.com/shorts/6xhyB8Hlznc (nur Stil, nichts kopieren).
- **3 Videos pro Tag seit 2026-12-18 (Deans Wunsch; vorher 1, davor 4)**, auf YouTube und TikTok. YouTube-Slots 14:00/16:00/18:00 New York, TikTok 13:00/18:00/21:00 New York. Länge **mindestens 60 s, höchstens 90 s**. Lieber gar keins als ein schwaches.
- Ablauf: erstes offenes Thema aus `topics.md` → Fakten per Websuche prüfen (Quellen in den Docstring) → `engine/samples/paper_ears.py` nach `engine/episodes/ep_NNN_<slug>.py` kopieren und für das Thema neu schreiben (`TITLE`, `LINES` ≈170 Wörter, eigene Karten, Gesten in `ACT`, `CUTS`, Ton-Zeitpunkte; keine Ohren-Karten oder -Indizes stehen lassen) → `python3 engine/episodes/ep_NNN_<slug>.py /tmp/out/ep_NNN stills` und in voller Größe prüfen → `... video` → Kontaktbogen aus dem fertigen Video prüfen, `ffprobe` (60–90 s), ca. −14 LUFS. Ausgabe: 1080x1920, 30 fps (ersetzt 1440x2560/60).
- Qualität: Hände nie vor Augen/Mund, außer die Geste verlangt es; Ellbogen hängt tief und außen; Mund zu, wenn die Figur das zeigt; nichts überlappt; Karten nie länger als ~1 s leer.
- Ton (Dean): Stimme, leises Papier (slide 0.08, rustle 0.022), Pop/`ding` nur mit Grund, `chime` am Ende. Keine Klopf-/Tipp-Geräusche, kein Whoosh, keine Musik. Kein Blush.
- Seit 2026-12-15 (Stil-Recherche): in jeder Folge `WASHES` (2–3 Farbwechsel an Wendepunkten) neu fürs Thema setzen, `idle`/`accents`/`boil` aus der Vorlage behalten; Regeln V1–V4 in `skills/shorts-style/SKILL.md`.
- Seit 2026-12-16: Eröffnung wie in der Vorlage – Layout `'hook'`, `hook_title(...)` (ca. 5 Wörter, Text fürs Thema) und `closeup(...)` auf die handelnde Sache in der ersten Karte; Bild 0 prüfen (Regeln V5/V6).
- Seit 2026-12-17: Gegenstand des Themas in der Hand (Geste `'hold'` + `held=prop`, `prop` neu zeichnen) und, wenn das Thema eine Größe hat (Druck, Signal, Tempo), eine Anzeige `meter(...)` mit neuen `METER_*`-Werten; sonst beides aus der Vorlage entfernen (Regeln V7/V8).
- Posten ohne Rückfrage wie bisher (YouTube Studio, TikTok über Chrome, Kontoprüfung!), je 1 Video pro Tag: YouTube 14:00 New York, TikTok 13:00 New York, jeweils am nächsten Tag, der im jeweiligen Plan noch kein Little-Why-Lab-Video hat.
- **Alte v1/v2-Videos, die noch nicht auf YouTube sind (ep_086–093, ep_101–105), nicht hochladen**, außer Dean verlangt es.
- Stil-Recherche: am v3-Look arbeiten, nicht mehr an v2.

## Look v2 (since 2026-12-13 – Dean was not satisfied with the graphics)
- **All new episodes use look v2.** Read `skills/shorts-style/SKILL.md` before writing; it overrides the older visual rules below and in style_guide.md (white/diagram backgrounds, big top captions, stage zone, slow camera only, review.py).
- Unchanged: facts check, voice, sfx, no music, 4 videos/day, posting, 1440x2560 60 fps CRF 16.
- Each episode: own shot list (~30 shots), drawn assets per topic with `engine/look.py`; put reusable assets (hand, joint, ...) into look.py. Render takes ~20 min per episode (estimate), so render in the background while writing the next one.
- Gate before posting: preview stills checked + `engine/motion.py` targets met. If a v2 episode cannot reach good quality, post fewer videos rather than weak ones and say so.
- A separate daily scheduled task "Little Why Lab Stil-Recherche" (1 h) studies niche videos and improves the skill.

## Daily run (what a scheduled run does)
0. **Style analysis first** (see "Daily style analysis" below), then read `style_guide.md` and apply it to today's episodes.
1. `bash setup.sh` (installs skia-python, kokoro-onnx, downloads the voice model into /tmp/kokoro).
2. Take the **first 4 open topics** from `topics.md` (4 videos per day since 2026-11-22, Dean's decision).
3. For each topic:
   - Fact-check the explanation with a web search before writing (kids must not learn wrong facts). Keep it simple but true; no invented facts.
   - **Design pass:** read `engine/DESIGN.md` (directing method adapted from Lemo-Opuscar). Write the `Treatment:` block (3 candidate structures, arc, benchmark, signature shot, camera plan) into the episode docstring before drawing.
   - Write `engine/episodes/ep_NNN_<slug>.py` (next free number) following `ep_001_why_is_the_sky_blue.py` as the reference for structure and quality. Use per-scene `cam=dict(kind=...)` (≥4 different camera moves, one scene `signature=True`).
   - `python3 engine/run.py ep_NNN_<slug> /tmp/out/ep_NNN preview`, then `python3 engine/review.py ep_NNN_<slug> /tmp/out/ep_NNN` → look at every contact sheet in `/tmp/out/ep_NNN/review/` (Read tool, two passes) and fix the WARN/FAIL lines. Fix overlapping text, elements in the caption zone, anything cut off or ugly.
   - **Quality pass (mandatory, before rendering)** – fix until every point holds:
     - Look: only the style_guide palette + accents, one illustration style, recurring props look identical in every scene.
     - Anti-slop: all text is real typography from `text_block`/captions; no scene that looks generic or interchangeable (redo it); no shot static for more than 3 s; no transition type more than twice (the engine cycles fade/slide/wipe/punch; override with `trans=` per scene if needed).
     - Rhythm: hook lands in the first 2 s; something visibly changes every 2–4 s; tempo varies; ending recaps and teases the next topic.
     - Sound: every sfx has a reason (**no whoosh or swoosh sounds, ever** – Dean 2026-12-14; transitions and movement stay silent; pop/click = element appears, `ding` = the one main aha moment, `chime` = outro). Set `ambience=` ('wind', 'water', 'space', 'forest') on the episode or per scene where it fits. No music.
     - Accuracy: every fact checked against a reliable source; nothing scary, no advertising.
   - Then `... render`.
   - Check the result: duration 60–90 s (`ffprobe`), loudness ≈ −14 LUFS (`ffmpeg -i video.mp4 -af ebur128 -f null -`), one frame from the middle looks right.
   - Copy the video to `/tmp/out/<Title_With_Underscores>.mp4` and send it to Dean with SendUserFile.
   - Also save it on Dean's Mac in `~/Video automatatiom` with `mcp__remote-devices__device_commit_files` (fileUuid from SendUserFile). If the folder is not connected yet, request it once with `device_request_folder_access`. If the Mac is offline, skip this and mention it in the summary.
4. Tick the topics off in `topics.md`, commit the new episode files + `topics.md` and push (no video files in git).
5. Send Dean ONE German message (SendUserMessage) with, per video: title, length, the 1-line fact summary, and ready-to-paste English texts for both platforms: **TikTok** caption with 4–5 hashtags; **YouTube** title (max 100 characters, ending with #shorts) plus a 1–2 sentence description. Posting slots (Dean's wish 2026-11-23): 10:00 / 14:00 / 16:00 / 18:00 US Eastern time (America/New_York), 4 per New York day; each new video takes the next FREE slot behind everything already scheduled/published on YouTube or in Metricool, at least 3 h in the future, never a taken slot; give Dean each time in Japan time too (he lives in Japan, UTC+9). Say which videos were scheduled on YouTube (with links) or why not, and that Dean posts the TikToks from the phone app. No approval question – Dean does not need to answer.
6. **Post without waiting for an OK** (Dean's decision, 2026-11-18): right after step 4, schedule the 4 videos on YouTube following "Posting" below – **Plan A** = his Mac's built-in browser, **Plan B (fallback, Dean's wish 2026-11-21)** = the Metricool (or Zapier) connector, which needs no Mac. Only if both fail: skip the upload, deliver the videos as usual and say in the summary what failed on each path. Never post anything that failed the quality pass or the fact-check.

## Daily style analysis (once per run, before producing)
Uses the Windsor.ai connector (`mcp__Windsor_ai_for_Social_Media__*`, connectors `tiktok_organic` and `youtube`; call `get_fields` before `get_data`). If the tools are missing or return no data, say so in the report and change nothing.
1. Fetch per video for the last 14 days: views, average watch time / watch-time share, completion rate, likes, comments, shares, saves, follower gain – whatever the connector offers; never invent numbers.
2. Tag each video with: hook type, pacing, caption style, transitions, sound set, ambience, topic, length, posting time, format (kids/general). Episode files hold most of this.
3. Compare the top 25 % with the bottom 25 % (priority: watch time + completion, then shares/saves, then likes). Fewer than 5 videos per feature → "uncertain". Separate style effects from topic and posting-time effects.
4. Change at most 1–2 style parameters per day; keep the core identity; test each change on ≥3 videos before it becomes a rule; keep ~20 % of videos as experiments.
5. Update `style_guide.md` (rules, data behind them, change history) and put a daily report of max. 10 lines at the top of its "Daily reports" section: what worked, what didn't, what changes tomorrow, what is still uncertain. Include the report in the German summary to Dean.

## Episode format (keep it consistent – it is the channel's brand)
- 7–8 scenes, 60–75 s total. Voice `af_heart`, no background music (`music=False`), sound design via sfx + quiet ambience only (see style_guide.md).
- Set `faces=False` in EPISODE (lib then draws no faces on sun, photons, molecules, …). Do NOT use `kid()` or other child characters. Visuals stay bright, clean and simple (diagram-like, infographic feel), but not cutesy: animals may keep natural eyes, but no blush cheeks, smiles or big cartoon eyes; props in lib that draw their own blush/smile get a `cute=` flag or a new plain variant.
- Tone: curious, friendly, conversational, like a good science YouTuber talking to adults. Simple words and everyday analogies are fine (“like a pinball machine”), baby talk is not (no “tiny, tiny bits”, no “Let's find out!”, never address the viewer as a child).
- Scene 1 hook: the question + a surprising angle, e.g. “Why does ice float? Almost every other frozen liquid sinks.”
- 4–5 explanation scenes, each ONE idea, with a concrete everyday analogy.
- 1 bonus fact scene that would surprise an adult (“Here's the wild part: …”).
- Outro: one-line recap + “Follow for more science, explained simply.” with the “+ Follow” button.
- Captions: max ~7 words, the key word in CAPS (CAPS words ≥3 letters get highlighted yellow). Caption zone is y≈330–560; keep the stage between y≈620 and y≈1580; keep important things away from the right 150 px and bottom 300 px (platform UI).
- Safe for all ages: nothing scary, gross-out, dangerous to imitate, or brand/character IP. No real people.
- TikTok captions/hashtags and YouTube texts: general audience (#science #funfacts #learnontiktok #explained …), no #kidslearning/#scienceforkids.

## Engine (engine/lib.py)
- Backgrounds: `sky`, `sunbeams`, `clouds`, `cloud`, `birds`, `hills(t=, trees=, dark=)`, `tree`, `dust`, `vignette` (auto).
- Characters: `sun`, `photon(vel=)`, `molecule`, `kid(wave=, helmet=)`, `face(mood='happy'|'wow')`.
- Sound: `sfx_fn` kinds 'pop', 'click', 'boing', 'whoosh' (silent since 2026-12-14, do not use), 'sparkle', 'ding' (signature aha), 'chime' (signature outro); `ambience=` on EPISODE or scene: 'wind', 'water', 'space', 'forest'. Caption pops are automatic; final mix is loudness-normalised to −14 LUFS.
- Transitions: automatic cycle fade/slide/wipe/punch; per scene override `trans='fade'|'slide'|'wipe'|'punch'`. Captions highlight word by word automatically.
- Helpers: `trail(c, points, hexcol, width)` (use this lib version for motion trails, no local copy), `col`, `P(color, stroke, blur)`, `lin`, `rad`, `ease_out/ease_in_out/ease_back`, `prog(t, start, dur)`, `text_block`.
- A scene = `dict(name, draw=fn(c,t,D,cues), lines=[(spoken, caption)], sfx_fn=fn(D,cues)->[(t,'pop'|'boing'|'sparkle')], tail=sec)`. `cues[i]['start']` is when line i is spoken – time animations to it.
- New characters/props are welcome – add reusable ones to lib.py so later episodes can use them.
- The engine handles voice (Kokoro), captions, crossfades, slow camera push-in and rendering.
- **Quality bar (Dean's explicit wish): very high quality.** Output is rendered supersampled at 1440x2560, 60 fps, x264 CRF 16 preset medium – do not lower these. Draw detailed, smooth, anti-aliased art; zoom into preview frames at full size and fix anything jagged, blurry, beaded or cheap-looking before rendering.

## Posting (automatic, no OK needed since 2026-11-18; YouTube automated – Plan A Mac browser, Plan B Metricool/Zapier –, TikTok by Dean)
Runs in every daily run without asking Dean. Needs his Mac on with the Claude desktop app open (built-in browser, `mcp__remote-devices__Claude_Browser__*`; signed in to YouTube Studio, channel UC3LqzSWi2dBYFOyedYj62QA). The pane is usually hidden, so clicks fail – do everything with `javascript_tool`.
1. Push the videos to the PUBLIC repo `deanhensel0611-dot/littlewhylab-media` as `v/<slug>.mp4` (attach with add_repo, push access). Raw URL: `https://raw.githubusercontent.com/deanhensel0611-dot/littlewhylab-media/main/v/<slug>.mp4`.
2. Per video in YouTube Studio: open `https://studio.youtube.com/channel/UC3LqzSWi2dBYFOyedYj62QA/videos/upload?d=ud`; in JS fetch the raw URL → `new File([...])` → `DataTransfer` → set `input[type=file]`.files + dispatch `change`.
3. Title/description: wait until `ytcp-uploads-dialog #textbox[contenteditable=true]` [0]/[1] exist, then wait 3 s more (YouTube fills the title from the file name and would overwrite yours), then focus, `execCommand('selectAll')`, `execCommand('insertText', …)`. Keep each javascript_tool call under ~40 s (split steps).
4. Audience: for new-format episodes (`faces=False`) click `tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]` (comments allowed); for old kid-format episodes (1–13) keep `VIDEO_MADE_FOR_KIDS_MFK`. Then `#next-button` 3×.
5. Schedule: click `#second-container-expand-button`; date: click `#datepicker-trigger`, then click the `ytcp-date-picker span.calendar-day` for the wanted day (`.today` = today; typing into the date input does not stick); for the time focus+click the `ytcp-visibility-scheduler tp-yt-paper-input input`, then click the `tp-yt-paper-item` whose text is the time (setting the input value directly does NOT stick). Browser time zone is Asia/Tokyo. Target the next free 10:00/14:00/16:00/18:00 America/New_York slots; convert with Python zoneinfo every time (DST changes!). In US winter time that is 00:00/04:00/06:00/08:00 JST on the following date. Then `#done-button`. Verify the confirmation text shows the right time. Afterwards check all uploads at `…/videos/short` (title, description) and on each `/video/<id>/edit` page that the audience setting matches the episode format; fix there and click `ytcp-button#save`.
**Plan B – fallback when Plan A fails** (Mac/built-in browser not reachable, or a step above fails twice; NOT on login expiry/CAPTCHA/upload limit of the channel – then stop and report):
- Use the scheduling connector Dean connected on 2026-11-21 (Metricool `mcp__*Metricool*` tools, e.g. `createScheduledPost`; if it isn't there, a Zapier connector with a YouTube upload action). Load it with ToolSearch ("metricool", "zapier youtube"). If neither is available, Plan B is not possible – say so.
- Video source: the raw URL from step 1 (media repo). Same title/description, same 10:00/14:00/16:00/18:00 America/New_York slots (next free ones), YouTube as Short, audience "not made for kids" if the tool offers the setting (otherwise say in the summary that Dean should check it).
- First run with Plan B: schedule ONE video, read back the scheduled post (e.g. `getScheduledPosts`) to confirm network = YouTube, time, title and video; only then the other three. Never schedule a video that is already scheduled/uploaded (check the scheduled list first – no duplicates across Plan A and Plan B).
- Do not delete the files from littlewhylab-media until the posts are live (the service may fetch the file at posting time) – delete them in the next run after checking they are published.
- In the summary say which plan was used for each video.

6. TikTok cannot be automated (its CSP blocks loading the file, and sounds can only be added in the app): send Dean the TikTok captions; he posts from the phone app with a trending sound at ~5–10 % volume.
7. After upload, delete the videos from littlewhylab-media again (git rm + push) – for Plan B only once the posts are live (see above).

## Erfahrungen (2026-12-07)
- The daily task must run **on Dean's Mac** ("Require this computer" in the desktop app): a cloud-only run has no built-in browser and no Chrome tools, so Plan A is impossible there. Dean signed in to YouTube Studio in the desktop app's built-in browser on 2026-12-07 (its sign-ins are separate from his Chrome).
- The task needs BOTH repos attached with push access (warum-videos + littlewhylab-media). Runs 12-05 to 12-07 had only warum-videos → `git push` to the media repo was refused by the proxy (403), so Plan B had no video URL. Check with `git push --dry-run` at the start.
- Metricool: posts on 11-29/30 failed with "account limit" (free plan = 20 published posts per calendar month, month boundary in Europe/Madrid time). Treat the limit as unverified until a real createScheduledPost returns the error – don't skip Plan B on the assumption alone.
- Renders: ~11 min per 63 s episode on 2 cores; run them one after another (a queue script that waits for `engine/run.py .* render` to finish); `pgrep -f` loops that match their own command line never end.
- ep_082–093 are finished but not on YouTube yet (as of 2026-12-07); schedule them first (oldest first) before new episodes if the slots allow.

## Erfahrungen (2026-12-12)
- TikTok: the Chrome extension browser was logged in as **@simplfacts**, not @littlewhylab1 (no account switcher in the menu) → TikTok was skipped. Before any TikTok step check `fetch('/passport/web/account/info/')` → `data.username` and stop if it is not the Little Why Lab account.
- YouTube Studio tags: focus the last `#text-input`, `execCommand('insertText', 'a,b,c,')`, then press Return with the computer tool (10 chips). Video language "Englisch (Vereinigte Staaten)" via `ytcp-form-language-input`. Altered-content question answered "No" (animation + synthetic voice); Dean has not confirmed this yet.
- ep_086–093 are still not on YouTube (ep_082–085 were re-rendered and scheduled on 12-12). Schedule them next, oldest first.
- Upload log: `upload_log.csv`.
- `lib.glow_star` with a tiny radius crashed only in the full render (CornerPathEffect returns None) – preview frames do not catch such cases; a sweep of all frames at `WARUM_SS=0.25` does.
- 2026-12-12 run: scheduled on YouTube ep_082–085 (12-12) and ep_094–097 (12-13); still open: ep_086–093. New videos therefore go to 12-14 or later. TikTok stayed blocked (Chrome still on @simplfacts at the end of the run); none of these 8 videos is on TikTok yet.
- The YouTube upload helper functions (`__up`, `__meta`, `__sched`, `__done`) are lost on every navigation: redefine them in the same javascript_tool call that runs `__up`.

## Erfahrungen (2026-12-13)
- First full look-v2 run (ep_098–101): write with `engine/v2.py` (shot list) + `engine/props_v2.py`; check the contact sheet (`python3 engine/v2.py <module> <out>` after `run.py <module> <out> audio`). Render ≈12 min per episode on 2 cores.
- v2 videos are 130–260 MB (over GitHub's 100 MB limit). Upload route: split into 90 MB parts, push to a temporary orphan branch `upload-<date>` of littlewhylab-media, fetch all parts in the YouTube Studio tab and build one `File([...parts])`. **Delete the branch `upload-2026-12-13` once its videos are live (from 2026-12-15).**
- Loudness after the render was −15 LUFS; a +1 dB pass with limiter (video stream copied) gives −14.2.
- TikTok 2026-12-13: Chrome was again signed in as @simplfacts → nothing scheduled on TikTok. Metricool's brand has TikTok @littlewhylab1 connected (possible route, only if Dean asks for it).
- ep_086–093 (old look) are still not uploaded; asked Dean whether he still wants them (do not post them without his answer).

## Erfahrungen (2026-12-13, TikTok)
- TikTok over the Chrome extension works. Check the account before EVERY upload and before "Planen": `fetch('/passport/web/account/info/')` → `data.username` must be `littlewhylab1`. It was `simplfacts` for a while and changed later the same day; if wrong, ask Dean and check again (never log out or log in yourself).
- `file_upload` takes max 10 MB: two-pass encode to 1080x1920, 30 fps, ≈9.3 MB (video kbit = 9.3e6*8/duration/1000-100, AAC 96k) into /mnt/user-data/outputs; quality was good.
- Schedule form: time zone field triple-click, Backspace, type "New York", click the option (if "No options", repeat). The default minute is not :00. Hours: click visible hours to scroll the list.
- "Kurze Inhaltsprüfung" often runs >10 min; after 5 min "Planen" → dialog "Jetzt veröffentlichen" keeps the schedule (verified twice in the content list).
- 2026-12-13 TikTok (New York): ep_098 12-13 13:00, ep_099 12-13 18:00, ep_100 12-13 21:00, ep_101 12-14 07:00.

## Erfahrungen (2026-12-14)
- Dean finds the whoosh sound terrible: removed for good (`lib.sfx('whoosh')` returns silence). Never add a similar noise sweep.
- Audio can be swapped without re-rendering: `run.py <module> <out> audio`, then ffmpeg `-c:v copy` with `loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.0dB,alimiter=limit=0.84:level=false`.
- YouTube daily upload limit reached after 6 re-uploads (plus 4 from the day before). Do not do the identity verification; retry later.
- ep_095-101 re-uploaded without whoosh, old uploads set to private (not deleted). Exception: ep_101 still missing (limit) – new file on media branch `upload-2026-12-13` (`v/why_do_ears_pop_on_a_plane_nw.mp4.p0/p1`), slot 2026-12-14 18:00 New York (= 12-15 08:00 JST); old upload oCYQ2CA_Zh0 is private. Upload it BEFORE new videos.
- TikTok: ep_098-100 went out with the whoosh; ep_101 was replaced (new post 12-14 07:00 New York).
- ep_086-093, when ever uploaded, need their audio rebuilt first.
- Do not delete media branch `upload-2026-12-13` or `v/*_nw.mp4` before the posts are live (from 2026-12-16).

## Erfahrungen (2026-12-14, Tageslauf ep_102–105)
- YouTube: „Tägliches Upload-Limit erreicht“ erneut → ep_101 und ep_102–105 sind NICHT auf YouTube. Nächster Lauf: diese zuerst (ältestes zuerst: 101, 102, 103, 104, 105), danach neue Videos. Bei Limit nicht weiter versuchen, nichts verifizieren.
- Dateien zum Upload (Media-Repo, in 90-MB-Teilen `v/<slug>.mp4.p0/.p1`, per `File([...parts])` zusammensetzen): ep_101 im Branch `upload-2026-12-13` (`why_do_ears_pop_on_a_plane_nw`), ep_102–105 im Branch `upload-2026-12-14` (`why_does_your_voice_sound_strange`, `why_does_your_stomach_growl`, `why_do_we_get_dizzy`, `why_does_your_foot_fall_asleep`). Branches erst löschen, wenn die Videos live sind.
- YouTube-Texte (Titel | Beschreibung), „Nicht für Kinder“:
  - 102: `Why Does Your Voice Sound Strange in Recordings? 🎙️ #shorts` | `You hear yourself partly through your own head. A recording leaves that path out. Science explained simply. #science #voice #humanbody #funfacts #explained`
  - 103: `Why Does Your Stomach Growl? 🍽️ #shorts` | `Not just hunger: your gut runs a cleaning wave between meals. Science explained simply. #science #humanbody #digestion #funfacts #explained`
  - 104: `Why Do We Get Dizzy After Spinning? 🌀 #shorts` | `You stop, but the fluid in your inner ear keeps flowing. Science explained simply. #science #humanbody #balance #funfacts #explained`
  - 105: `Why Does Your Foot Fall Asleep? 🦶 #shorts` | `It's mostly a squashed nerve, not a foot without blood. Science explained simply. #science #humanbody #nerves #funfacts #explained`
- v2/motion.py: ein harter Schnitt zählt nur, wenn sich die Nachbar-Einstellungen farblich deutlich unterscheiden. Also Hintergrundfarben abwechseln, sonst fehlen „bigChanges“.
- Vor dem Rendern Randabschnitt prüfen (Tags/pop_text ragen leicht aus dem Bild); Vorschau allein reicht nicht, Kontaktbogen genau ansehen.
- Windsor.ai: Lesen pausiert, weil 2 Konten verbunden sind und der Free-Plan 1 erlaubt → Dean muss eines trennen oder upgraden.
- TikTok-Zeitzonenfeld: anklicken, cmd+a, „New York“ tippen (Backspace allein reicht nicht).
- TikTok 2026-12-14 geplant und in der Liste geprüft (New York): ep_102 12-14 13:00, ep_103 12-14 18:00, ep_104 12-14 21:00, ep_105 12-15 07:00. Nächster freier Slot: 12-15 13:00.
- 2026-12-14 23:20 JST: ep_101 (no whoosh) uploaded and scheduled (IQxM3wHcDPs, 12-14 18:00 New York). Nothing left to retry; the "ep_101 still missing" line above is done.

## 2026-12-14: Ohren-Video ersetzt
- Die Papier-Version „Why Do Your Ears Pop on a Plane?“ (mpYHbQzsmu4) ist auf YouTube für 12-14 18:00 New York geplant (Deans Wunsch). Die alten gezeichneten Kopien IQxM3wHcDPs und oCYQ2CA_Zh0 stehen auf privat (nicht gelöscht). ep_101 nicht erneut hochladen.
- Media-Repo `v/why_do_ears_pop_paper.mp4` löschen, sobald das Video öffentlich ist.

## Erfahrungen (2026-12-15, Tageslauf ep_106 Grillen, Look v3)
- YouTube tf-FhlZvZpA geplant 12-15 14:00 New York (= 12-16 04:00 JST); TikTok geplant 12-16 13:00 New York (12-15 war dort schon mit ep_105 belegt).
- Neue Folge aus der Vorlage: allgemeine Teile (Kopf, `label`, `burst`, `cards`, `frame`, Render) übernehmen, nur Text, `ACT`, `CUTS`, Karten und Ton neu schreiben (siehe `ep_106_how_do_crickets_chirp.py`). Die `stills`-Ausgabe fasst nur 16 Bilder.
- Geste `small` sieht wie verschränkte Hände aus → nicht benutzen. `shrug`/`wow`/`open` werden im `host`-Layout (Skala 1,3) am Rand abgeschnitten → dort `pointup`/`rest`/`think`. `card`-Layout lässt das untere Drittel leer → `split`.
- Die TikTok-Beiträgeliste ist virtualisiert: beim Scrollen die „GMT“-Zeilen einsammeln, `innerText` am Ende zeigt nicht alles.
- TTS-Lautheit nach dem Rendern −14,9 LUFS → +1 dB mit Limiter (Video kopieren) = −14,2.

## Erfahrungen (2026-12-16, ep_107 Minze)
- Tägliche Aufgabe war wegen `device_absent` deaktiviert (Mac nicht erreichbar) → von Dean bestätigt wieder eingeschaltet. ep_107 in der Cloud produziert.
- ep_107 über Metricool auf YouTube geplant: 12-16 14:00 New York (= 12-17 04:00 JST), Post-ID 470673474. Dieser Slot ist belegt; vor dem nächsten YouTube-Termin auch Metricool prüfen (nicht nur Studio).
- TikTok ep_107 am 12-16 über Chrome nachgeholt und in der Liste geprüft: 12-17 13:00 New York (= 12-18 03:00 JST). Nächster freier TikTok-Slot: 12-18 13:00.
- Media-Repo `v/why_does_mint_feel_cold.mp4` erst löschen, wenn das YouTube-Video live ist.
- `motion.py`: benachbarte Karten in deutlich verschiedenen Farben (ein Ton-in-Ton-Wechsel zählt nicht): 10 → 15 bigChanges.

## Erfahrungen (2026-12-17, ep_108 Fliegen)
- **Metricool-Post ep_107 (Minze, 470673474) ist mit „You have reached your Metricool account limit“ gescheitert** – das Video ist NICHT auf YouTube. Dean gefragt, ob es nachgeholt werden soll; ohne seine Antwort nicht hochladen. Media-Datei `v/why_does_mint_feel_cold.mp4` behalten. Nach Metricool-Planungen den Status später mit `getScheduledPosts` prüfen.
- ep_108: YouTube jQP_bXXd0Ls geplant 12-17 14:00 New York (= 12-18 04:00 JST); TikTok 12-18 13:00 New York (= 12-19 03:00 JST). Nächste freie Slots: YouTube 12-18, TikTok 12-19.
- Fußnahaufnahmen: Haftpolster nicht als runde Ovale mit Haaren zeichnen (sehen wie Augen aus); Krallen als zwei getrennte Haken mit `line_`.

## Erfahrungen (2026-12-18, ep_109 Nachthimmel)
- ep_109: YouTube QRmtZLN0zws geplant 12-18 14:00 New York (= 12-19 04:00 JST); TikTok 12-19 13:00 New York. Nächste freie Slots: YouTube 12-19, TikTok 12-20.
- Neue Folge per Skript aus ep_108 zusammengesetzt (generische Teile übernehmen, Text/ACT/Karten neu); Stills ohne Fehler, Meter `sky glow`, Halte-Stern in Hook und Outro.
- YouTube `#done-button` hat `aria-disabled="false"` als String – nicht als Wahrheitswert prüfen. Datum 19 erscheint in der Kalenderliste zuerst im Dezember-Monat.
- Ordner „Video automatatiom“ war nicht verbunden (connectedFolders leer) → nicht auf den Mac kopiert.
- ep_107 (Minze) weiterhin nicht auf YouTube (Metricool-Limit); Datei `v/why_does_mint_feel_cold.mp4` im Media-Repo bleibt. Flies-Datei wurde gelöscht (live).

## Erfahrungen (2026-12-18, Umstellung)
- Dean will wieder 3 Videos pro Tag (Look v3 bleibt). Jedes Video muss den Qualitäts-Pass bestehen, sonst weniger. Die geplante Aufgabe wurde entsprechend angepasst. Renders nacheinander, ~10 min je Folge.

## Erfahrungen (2026-12-18, Nachlieferung ep_110/ep_111)
- Auf Deans Wunsch noch am 18.12. zwei weitere Folgen: ep_110 Thermos (YouTube 12-18 16:00 NY = 12-19 06:00 JST, TikTok 12-19 18:00 NY), ep_111 Gänsehaut/Musik (YouTube 12-18 18:00 NY = 12-19 08:00 JST, TikTok 12-19 21:00 NY). ep_109 Nachthimmel: YT 14:00, TikTok 13:00. Nächste freie Slots: YouTube 12-19 14:00/16:00/18:00 NY, TikTok 12-20 13:00/18:00/21:00 NY.
- Folgen aus ep_109 per Skript zusammensetzen (Kopf, Text, ACT, Karten, Meter/Washes neu; Rest übernehmen). Zwei Folgen in ~25 min fertig (Render ~6 min je Folge). Hook-Closeup so zielen, dass Bild 0 ein erkennbares Objekt zeigt (Flasche mit Deckel/Dampf, nicht nur Fläche).
- Chills-Folge: keine Dopamin-Aussage (nicht aus gelesener Quelle belegt); Quelle Smithsonian 2016 (Sachs), PMC2759002.
- TikTok-Zeitwahl: Stundenliste mit Klick auf den sichtbaren Eintrag zentrieren, dann Minutenliste nach oben scrollen; immer per Zoom prüfen, bevor „Planen“.
- Media-Repo: v/why_is_the_night_sky_dark.mp4, v/how_does_a_thermos_keep_drinks_hot.mp4, v/why_do_we_get_goosebumps_from_music.mp4 erst löschen, wenn live.

## Erfahrungen (2026-12-22, ep_112–114)
- Lauf kam 3 Tage zu spät (letzter Lauf 12-18). Nur 2 offene Themen in topics.md → drittes selbst ergänzt. **topics.md hat jetzt keine offenen Themen mehr – neue ergänzen.**
- Folgen per Generator zusammengesetzt (Kopf/ACT/Layout/Tail aus ep_111 übernommen, nur Text, Karten, Meter, Washes neu): 3 Folgen in ~40 min inkl. Render (~7 min je Folge).
- YouTube Plan A lief sauber: Standard-Datum im Zeitplan war schon der Folgetag (JST); nur Zeit per `tp-yt-paper-item` setzen. Slots: ep_112 12-22 14:00 NY, ep_113 16:00, ep_114 18:00 (= 12-23 04:00/06:00/08:00 JST).
- TikTok 12-22: Chrome war als **simplfacts** angemeldet → TikTok übersprungen, ep_112–114 NICHT auf TikTok. Konto vor jedem Schritt prüfen.
- Lautheit nach Render −14,8 → +1 dB mit alimiter ergibt −14,0.
- Ordner „Video automatatiom“ nicht verbunden.
- Faktenquellen: Sharks (UTMSI/KQED/American Scientist), Paper (Gizmodo, Science Focus, PMC7673017), Static (Live Science, Discovery). Keine Strom-/Ungefährlichkeits-Aussage bei Static, keine nV-Zahlen bei Sharks.
- ep_107 (Minze) weiter nicht auf YouTube; `v/why_does_mint_feel_cold.mp4` bleibt im Media-Repo. ep_112–114 liegen in v/ bis sie live sind (23.12.).

## Erfahrungen (2026-12-22, zweiter Lauf, ep_115–117)
- Zweiter Lauf am selben Tag (ep_112–114 hatten schon die NY-Slots 12-22). ep_115 Mond (Tidal Locking), ep_116 Kondensstreifen, ep_117 Schrumpelfinger; topics.md war leer → 3 neue Themen ergänzt (keine offenen mehr).
- Generator: `/tmp/.../gen/build.py` setzte Folgen aus ep_114 zusammen (Kopf/Layout/Tail übernehmen; nur LINES, ACT, Karten, Meter/Washes neu). Karten-Idee: Hilfsfunktionen `space/sky/wavy/checkmark`, Folgen in ~10 min Schreibzeit + ~6 min Render.
- YouTube Plan A: Zeit per JS (`ytcp-visibility-scheduler tp-yt-paper-input input` fokussieren+klicken, dann `tp-yt-paper-item` mit Text), Datum per Klick auf den Kalendertag (Koordinaten (278,446) = Tag 24). `#done-button` ist bis zum Ende des Uploads aria-disabled=true → warten. Slots: ep_115 12-23 14:00 NY (=12-24 04:00 JST) TJZreWt0xl4, ep_116 16:00 (06:00 JST) bhAHd_nSRDw, ep_117 18:00 (08:00 JST) yDaN-fb7Sqg. Nächste freie YouTube-Slots: 12-24 NY 14/16/18.
- TikTok: Chrome weiter als **simplfacts** angemeldet → ep_112–117 NICHT auf TikTok. 10-MB-Dateien (zweistufig kodiert, `-passlogfile` VOR dem Ausgabenamen) lagen bereit.
- Media-Repo: v/ enthält jetzt ep_112–117; löschen, sobald live (23./24.12.).

## Erfahrungen (2026-12-25, ep_118–120 Popcorn, Zwiebeln, Brotteig)
- topics.md war wieder leer → 3 Themen ergänzt (keine offenen mehr). Vögel/Sehnenmechanismus verworfen (Quellen widersprechen sich, BirdNote 2021).
- Folgen per Generator aus ep_117 (Kopf, ACT, Layout, Ton übernehmen; Zeilen, Karten, Meter, Washes neu). Stolperfallen: (1) `lib.tts` cached `v<i>.wav` im Ausgabeordner → vor jedem Neu-Rendern mit neuem Text `rm v*.wav`; (2) `swap(...)` crasht im Voll-Render bei age<0 → erste Beat-Startzeit `-1` statt `0` (Stills fangen das nicht); (3) Hook-Streifen `st_` in der Hook-Karte bei y≈930 setzen, sonst überlappt er mit dem Titel (Closeup-Zoom).
- Lautheit nach Render −14,9 → +1 dB mit alimiter = −14,1.
- YouTube Plan A: Standarddatum im Zeitplan war schon der Folgetag (JST); nur Uhrzeit per `tp-yt-paper-item` setzen (04:00/06:00/08:00 JST = 14/16/18 Uhr NY am 12-25). Nach `#done-button` NICHT sofort navigieren: wenn der Upload noch läuft, bleibt ein „Upload unterbrochen"-Entwurf zurück (musste gelöscht und neu hochgeladen werden). Erst warten, bis `ytcp-video-upload-progress` „Vorabprüfung abgeschlossen" zeigt.
- TikTok 12-25: Chrome war als **simplfacts** angemeldet → TikTok übersprungen, ep_118–120 NICHT auf TikTok (ep_112–117 ebenfalls nicht).
- Ordner „Video automatatiom" nicht verbunden.
- Media-Repo: v/ enthält ep_118–120 (live 26.12. JST) sowie ep_112–117 und mint; erst löschen, wenn live.
