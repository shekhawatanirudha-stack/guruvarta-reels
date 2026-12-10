# Guruvarta daily reels: instructions for the automated runs

## ON HOLD (owner, 11 Dec 2026): ALL POSTING ON guruvarta_classes IS STOPPED

The owner stopped both the PYQ reels and the notes reels below. Do not build, queue or post anything for guruvarta_classes,
and do not propose posting plans, until the owner starts it again himself. Any run that reads this: report only, change nothing.

## (stopped) Notes plan drafted 11 Dec 2026: 2 notes reels a day, each with a free PDF

The 8-a-day PYQ reels are STOPPED (posting runs 1-4 and builds A/B are switched off). guruvarta_classes now posts
**two notes reels a day**, and each one has a free one-page PDF. This section overrides everything below it. The older sections
stay only as a reference for the engine (script.py/panel.py format, safe zones, build.sh).

Why: 40 automated PYQ reels stayed at 110-230 views each. The owner's own notes reel (8 Dec) got 3,300+ views, 49 saves,
133 comments ("Pdf") and nearly all new followers. A resource people can keep works; solved single questions did not.

**Slots (IST):** slot 1 at 11:00, slot 2 at 19:00. Use two different subjects each day, rotating
physics -> chemistry -> maths -> biology (biology is NEET-only, maths is JEE-only). Pick the highest-yield chapters first.

**Each notes post =**
1. A sheet reel, 40-45 s: copy `reels/2026-12-11-2-chemistry/` (or `reels/2026-12-11-6-chemistry/`) to
   `reels/<date>-notes-<n>-<slug>/`. The notebook writes a dense, colour-coded one-page summary of ONE chapter (formulas, rules,
   exceptions, traps, 10-14 lines; LH 56, NB_YMIN 520, short 980x400 panel that animates the line being written), then ONE
   verified PYQ solved with the sheet in 2-3 lines and an `Answer:` line (id `ans`). The hook card reads "<Chapter> / on one page /
   Screenshot this" (last line under 22 characters), with the chapter's key picture already on the card. Keep `P2` and
   `END_LINES` exactly as in those examples ("Want this page as a PDF? / Comment PDF below / Free download: link in bio
   (Notes page) / A new one-page sheet every day"; END_LINES "Comment PDF / for the free notes. / Follow Guruvarta for /
   a new sheet daily."). `NEXT_TXT = "Tomorrow:  a new sheet  →"`. Render with
   `./build.sh reels/<folder> docs/videos/<date>-notes-<n>-<slug>.mp4` and check the hook, a busy middle frame, the answer frame
   and the end card first (safe zones: nothing in the bottom 480 px or right 120 px).
2. A PDF: write `notes/<date>-<slug>.json` (see the two 11 Dec examples: title, subject, exams, number, blocks, pyq, tips; the PDF
   may hold MORE than the reel: extra rows, memory hooks, the full PYQ with options), then run
   `python3 engine/notes_pdf.py notes/<date>-<slug>.json docs/notes/<date>-<slug>.pdf`. It must stay ONE page: render it
   with pdftoppm and look at it. Every fact must be textbook-correct (NCERT level); verify the PYQ's exam, year and official
   answer with at least one web source (prefer two). Never invent a year.
3. Append the sheet to `log/notes.json` (number, date, title, subject, exams, chapter, pdf file name, pyq), run
   `python3 engine/notes_index.py` (rebuilds the link-in-bio page `docs/notes/index.html`), and never repeat a chapter
   already in log/notes.json. Also append the PYQ to log/used_questions.json.
4. Queue entry in `queue/<date>.json`: slot, ist, subject, "format": "notes", notes_number, title, exam, video, pdf, caption,
   first_comment, hook, posted false. Caption: "Save this: <Chapter> on one page (JEE + NEET)" / "Written by Dr. Anirudha Shekhawat"
   / one line of what is on it plus the PYQ / "Comment PDF and download the free one-page PDF from the link in bio (Notes page)." /
   "Follow for a new sheet every day." / 8-10 hashtags. First comment: "Free PDF of this page: link in bio, Notes page.
   Tomorrow: a new chapter on one page." No emojis.

**Link-in-bio page:** https://shekhawatanirudha-stack.github.io/guruvarta-reels/notes/ (the owner puts it in the Instagram bio).
**Comment replies:** reply to every "PDF"/"notes" comment with a short line saying where to get it, for example "Here you go: the free PDF
is on the Notes page, link in our bio. A new sheet comes every day, so follow so you don't miss one." Vary the wording a little and never paste a URL into a comment.
The system cannot send DMs; the owner may DM the PDF himself.
**Reviewer:** measure saves, shares, comments ("PDF" count), reach and follows per notes reel vs the old PYQ reels, and keep
the "Do next" list focused on this format (chapters, hooks, sheet density, slot times).


Owner: Dr. Anirudha Shekhawat (Guruvarta). Instagram: **guruvarta_classes**
(Windsor.ai connector `instagram`, account id `17841446497736056`).
Videos are served publicly by GitHub Pages from `docs/videos/`:
`https://shekhawatanirudha-stack.github.io/guruvarta-reels/videos/<file>.mp4`

The owner asked for fully automatic posting: four reels a day, no manual review.

## GOAL: 10,000 followers on guruvarta_classes by 25 December 2026

Everything below serves this target (about 500 new followers a day from a near-zero start). The reviewer
owns the strategy and may change anything in this repo to hit it; builds and posting runs follow the queue.

Levers (use them, measure them, keep what works, drop what does not):
1. **Series hook**: number every reel as a series ("PYQ #12 of 100" in the hook card and caption) so
   viewers follow to keep up. Keep the count in `log/series.json`.
2. **Collab posts with @guruvarta** (the owner's 7k-follower account): set `"collaborators": ["guruvarta"]`
   on the strongest 2-3 reels a day; the reel then shows to both audiences. The owner must accept each invite
   in the Instagram app, so list them in the nightly email.
   NOTE (7 Dec): Windsor create_video_post no longer accepts collaborators; only create_image_post and
   create_carousel_post do. Do not set collaborators on reels until this changes.
   NOTE (9 Dec): on the guruvarta_phd account a carousel with collaborators ["guruvarta"] was rejected by
   Instagram ("no access to that user"). Leave collaborators off until the owner confirms @guruvarta allows
   collab invites (public professional account, tags/mentions allowed from everyone).
3. **Trial reels** (shown only to non-followers, auto-shared to followers if they perform): set
   `"trial": true` on 2 of the 8 reels a day to reach new people; the reviewer adjusts the share.
4. **First comment**: every post gets a first comment from the account that invites answers
   ("Which option did you pick? A, B, C or D") to start the comment thread.
5. **Reply to comments**: the reviewer replies to every new genuine comment with a short, correct,
   friendly answer (no spam, no links, never argue), which lifts engagement and ranking.
6. **Hooks**: test hook styles (trap question, "which one breaks?", surprising number, 3-second challenge,
   "only 1 in 4 options is right"); never use invented statistics.
7. **Volume and timing**: the reviewer may skip weak slots (`"skip": true`) to post fewer, better reels,
   move subjects between slots, and propose extra slots or new times to the owner by email. Posting runs
   exist for 8 slots; anything beyond needs the owner.
8. **Formats**: shorter reels (30-45 s) if watch time is low; Hinglish versions if Indian viewers respond;
   carousels for saves (create_carousel_post with 4:5 JPEG slides; `engine/carousel_from_reel.py` cuts them
   from a rendered reel: `python3 engine/carousel_from_reel.py docs/videos/<file>.mp4 docs/carousels/<name> <t1> <t2> ...`,
   times = hook card ~1.5 s, diagram, worked steps + answer, tips page; check every slide before pushing).
9. **Profile**: suggest bio, highlights and pinned-reel changes to the owner by email (the system cannot
   edit the profile).

Queue entry fields the posting run honours: `video`, `caption`, `posted`, `skip` (post nothing),
`trial` (post as a Trial Reel with graduation SS_PERFORMANCE), `collaborators` (list of usernames),
`first_comment` (text posted as the first comment right after publishing).
`format: "carousel"` with `images` (list of `carousels/<name>/<i>.jpg` paths under `docs/`) posts a carousel
instead of the reel; keep `video` as the fallback.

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
- The engine draws the last hook_card line as a big banner in the empty notebook area for the first ~3 s
  (`hook_banner` in engine/hook.py); keep that line short (under 22 characters). `BIG_HOOK = False` turns it off.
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
   If the entry has `"skip": true`, post nothing. If `"trial": true`, add
   `"trial_params": {"graduation_strategy": "SS_PERFORMANCE"}`. If `collaborators` is set, pass it.
   If the entry has `"format": "carousel"`: use `create_carousel_post` instead, with `image_urls` = the Pages URLs
   of `images` in order (`https://shekhawatanirudha-stack.github.io/guruvarta-reels/<image>`; check the first one
   answers), `caption`, `collaborators` if set, `is_ai_generated: true` (no trial). If the carousel call fails,
   post `video` as a normal reel and note it in the entry.
5. If `first_comment` is set, post it with `create_comment` on the new media id.
6. Set `posted: true` with the returned media id, commit, push. Notify the owner with the permalink.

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
5. Track progress toward 10,000 followers by 25 Dec in `log/followers.json` (date, count, daily gain,
   gain needed per day from now). Choose tomorrow's levers from that gap.
6. Reply to new comments on recent reels (Windsor `reply_to_comment`), following lever 5.
7. Commit and push, then give the owner a short summary: best and worst reel of the day, follower change,
   and the changes you made.
