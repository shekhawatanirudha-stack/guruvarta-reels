# Guruvarta daily reels: instructions for the automated runs

Owner: Dr. Anirudha Shekhawat (Guruvarta). Instagram: **guruvarta_classes**
(Windsor.ai connector `instagram`, account id `17841446497736056`).
Videos are served publicly by GitHub Pages from `docs/videos/`:
`https://shekhawatanirudha-stack.github.io/guruvarta-reels/videos/<file>.mp4`

The owner asked for fully automatic posting: four reels a day, no manual review.

## Daily slots (India time, IST = UTC+5:30): 8 reels, 2 per subject, every 1 h 45 min

| Slot | IST | Subject | Built by |
|---|---|---|---|
| 1 | 09:00 | Physics | build A |
| 2 | 10:45 | Chemistry | build A |
| 3 | 12:30 | Maths | build A |
| 4 | 14:15 | Biology | build A |
| 5 | 16:00 | Physics | build B |
| 6 | 17:45 | Chemistry | build B |
| 7 | 19:30 | Maths | build B |
| 8 | 21:15 | Biology | build B |

Exam rotation per subject (pick by day-of-year, and give the two reels of a subject different exams):
Physics: JEE Main, NEET, JEE Advanced, NEST. Chemistry: NEET, JEE Main, JEE Advanced, NEST.
Maths: JEE Main, JEE Advanced, NEST. Biology: NEET, NEST.

## Growth rules (read every time)

- Read `insights/latest.md` first. It is written daily by the reviewer from real Instagram numbers.
  Apply its "Do next" list to every reel you build; it overrides the defaults below when they conflict.
- Hook in the first 2 seconds: the panel must open with a large, bold hook line drawn from the question
  itself (a surprising number, a "which one breaks?" choice, a common trap), readable without sound,
  before the notebook starts writing. Never use fake claims ("99% fail") or invented statistics.
- Caption: first line is the hook (under 80 characters), then the exam + year, then one line of method,
  then a comment prompt ("Comment your answer before the pen does"), then the follow line, then hashtags.
- Every post carries Instagram's AI info label (see section B).

## A. Nightly build run (prepares tomorrow)

1. Clone this repo. `pip install matplotlib numpy pillow --break-system-packages` if missing; ffmpeg must exist.
2. Work out the target IST date (tomorrow; if the run starts before 08:00 IST, today) and build only the
   slots assigned to this run (build A: slots 1-4, build B: slots 5-8). Skip slots already in the queue.
3. For each slot choose ONE important, frequently tested previous-year question:
   - It must be a real PYQ. Confirm the exam, year (and shift/paper) AND the official answer with at least
     one web source; prefer two. Never invent a year. If you cannot verify, pick another question.
   - It must not appear in `log/used_questions.json`.
   - Prefer questions stated fully in words (no figure needed) that can be visualised.
4. Build each reel by copying the closest example folder in `examples/` to `reels/<date>-<slot>-<subject>/`
   and rewriting:
   - `script.py`: `P1` = notebook lines (question header with exam+year, question, options, steps, colour-coded
     equations, red "why?" notes in font "C", boxed result, `Answer:` line with id `ans`), `P2` = 6-7 tips,
     `NEXT_TXT`, `TAPE_TXT`, `EVFILE = "events.json"`, `PREFIX`.
     Line tuple: `(min_gap_s, text, x, px, colour, font "K"/"Kb"/"C", extra_gap, {opts})`.
     opts: `id`, `ul` (underline colour), `box` (box colour), `hl` (list of substrings to highlight).
     Text may include `$...$` mathtext (e.g. `$I^A$`); inside such a line do NOT use → (use "=" or words).
     Equation lines can be colour-coded: pass a list `[(text, colour), ...]` instead of a string.
   - `panel.py`: `panel(t)` draws the "imagine it" animation in a 1400x1030 box (call `panel_frame()` first,
     use `ID["<id>"]["t0"/"t1"]` to sync scenes with the writing, `scene_k`, `ptxt`, `ap`, `back`, `ease`;
     3D molecules via `mol3d`). Also define `mini_draw(t, k)` (may `pass`) and `extra_events()` (sound cues).
   - Keep the style: notebook, pen writing, colourful but clean, no emojis, English, nothing that looks AI-made.
5. Render: `./build.sh reels/<folder> docs/videos/<date>-<slot>-<subject>.mp4`. Check 3-4 still frames
   (`python3 build/reel_<folder>.py still <t>` from `build/<folder>/`) before the full render: text must not
   overflow, labels must not collide, and NOTHING may be drawn in Instagram's UI zones
   (bottom 480 px and right 120 px of the 1080x1920 frame; the engine's SAFE_RIGHT/SAFE_BOTTOM handle the
   notebook text, but check panel content too).
6. Write or extend `queue/<date>.json` (keep existing entries):
   `[{"slot":1,"ist":"09:00","subject":"physics","exam":"...","video":"videos/<file>.mp4","caption":"...","posted":false}, ...]`
   Caption: hook question, exam + year, one-line method, "Pause and solve before the pen does!",
   "Follow @guruvarta_classes for one PYQ a day: JEE, NEET and NEST.", 8-10 relevant hashtags. No emojis.
7. Append the four questions to `log/used_questions.json`, commit and push to `main`
   (GitHub Pages publishes `docs/` within a few minutes).
8. Send the owner a short summary (questions, exams, answers) as a notification.

## B. Posting run (one per slot)

1. Read `queue/<today IST>.json` from the repo (raw GitHub or a fresh clone) and take the item for this slot.
2. If it is missing or already `posted`, stop and notify the owner.
3. Confirm the public URL `https://shekhawatanirudha-stack.github.io/guruvarta-reels/<video>` responds.
4. Post with Windsor.ai: `execute_action` connector `instagram`, account `17841446497736056`,
   action `create_video_post`, params
   `{"video_url": <url>, "caption": <caption>, "share_to_feed": true, "is_ai_generated": true}`
   (always set is_ai_generated: Instagram only accepts the AI label when the post is created).
5. Set `posted: true` with the returned media id, commit, push. Notify the owner with the permalink.

## C. Daily reviewer run (performance analysis)

1. Pull Instagram numbers with Windsor.ai (`get_fields` / `get_data`, connector `instagram`,
   account `17841446497736056`) for every reel in the last 7 days: plays/views, reach, likes, comments,
   shares, saves, average watch time if available, and follower count change.
   Match reels to `queue/*.json` entries by caption so you know subject, exam, slot and hook used.
2. Watch the reels: for the last day's videos in `docs/videos/`, extract frames at 0.5 s, 1.5 s, 3 s and
   the middle (`ffmpeg -ss <t> -i <file> -frames:v 1 f.jpg`) and judge the hook, readability on a phone,
   pacing, clutter and safe zones.
3. Write `insights/<date>.md` and copy it to `insights/latest.md`:
   - a table of the reels with their numbers,
   - what worked and what did not (by subject, exam, slot time, hook style, length),
   - **Do next**: 3-7 concrete, testable changes for the next builds (hook wording patterns, first-frame
     design, reel length, caption first line, hashtag mix, posting-slot changes to propose, topics students
     respond to), each with the evidence behind it. Keep changes small enough to measure.
4. If a template change is clearly justified (for example hooks need a bigger font), you may edit the
   engine or examples, but render one still to check nothing breaks before pushing.
5. Commit and push, then give the owner a short summary: best and worst reel of the day, follower change,
   and the changes you made.
