# Guruvarta PhD positions reels: instructions for the automated runs

Owner: Dr. Anirudha Shekhawat. Instagram: **guruvarta_phd** ("Guruvarta / PhD Guidance", a group of 50+
researchers posting PhD positions, advice and research papers daily). This pipeline is separate from the
guruvarta_classes PYQ reels in the rest of this repo: never touch `queue/*.json` at the top level,
`engine/`, `insights/` or `log/used_questions.json`.

The owner asked for **4 reels a day, posted automatically without manual review**, covering the PhD
fields people search for most. Each reel is the 5-slide "Funded PhD Positions in [field]" design
rendered as a 27-second 1080x1920 video (see `phd/examples/2026-12-05-chemistry/`).

Every reel carries the owner's background track (`phd/assets/bg_audio.m4a`, his own audio), mixed in by
`build.py`. Never post a reel without it.

Videos are served by GitHub Pages from `docs/phd/videos/`:
`https://shekhawatanirudha-stack.github.io/guruvarta-reels/phd/videos/<file>.mp4`

## Daily slots (India time, IST) and fields: `phd/fields.json`

| Slot | IST | Field | Built by |
|---|---|---|---|
| 1 | 09:30 | AI & Computer Science | build P1 |
| 2 | 13:30 | Biology | build P1 |
| 3 | 17:30 | Chemistry | build P2 |
| 4 | 20:30 | Mon Physics, Tue Mathematics, Wed Engineering, Thu Economics, Fri Psychology & Neuroscience, Sat Literature & Languages, Sun Arts & Humanities (weekday of the post date in IST) | build P2 |

## Build runs (P1 = slots 1-2, P2 = slots 3-4)

Target date: the IST date of the run (builds run between 00:00 and 06:00 IST). If a slot's time has already
passed when you finish, add the entry with `"skip": true` and a `"note"`.

First read `phd/insights/latest.md` and apply its "Do next" list. For each slot:

1. **Research 6 positions** for the field with web search, then open every official page with web fetch.
   Each position must be:
   - a **funded** PhD/doctoral position (salary, stipend or scholarship), real and **still open**: the
     deadline is at least 3 days after the post date. "Open until filled" ads count only if the official
     page is live today; give them the date the page names for review, else skip them.
   - **mostly Europe**: at least 4 of 6 in Europe (UK and Switzerland count); at most 2 per country.
   - clearly in the field (a chemistry reel shows chemistry projects).
   - not in `log/phd_used_positions.json` from the last 30 days (match by URL or institution + topic).
   - confirmed on an **official source**: the university or institute job page, or its official portal
     (AcademicTransfer, jobs.ac.uk, Varbi, EURAXESS, a national job portal). An aggregator (phdfinder,
     applykite, jobteaser, researchersjob) is only a lead: find the official page or drop the position.
2. **Salary rule** (never break it): write the pay exactly as the official ad states it: monthly or yearly,
   gross or tax-free, with its currency, e.g. `€3,204–4,051/month gross`, `£21,805/yr stipend`. A pay grade
   only is written as the grade (`TV-L E13 · 65% · see ad`). No amount published: `see official ad`.
   Never guess, average or convert.
3. Sort the 6 by deadline (soonest first). Slide 2 shows the first 3, slide 3 the last 3. The engine writes
   the titles ("Closing in the next 2 weeks", "More time: till 12 January") from the dates.
4. Write `phd/posts/<date>-<slot>/post.json` (schema below), then run
   `phd/engine/setup.sh` (once per run) and `python3 phd/engine/build.py phd/posts/<date>-<slot>/post.json`.
   On an error, fix the data (shorter topic or name, sort order, missing field) and rerun. Open
   `slides/slide2.png`, `slides/slide3.png` and `check_1s.png` once and fix anything wrong (wrong flag,
   text cut off, nonsense). Do not change the engine unless it is broken.
5. If you cannot find 6 positions that pass every rule, do NOT pad with weaker ones: add the queue entry with
   `"skip": true` and a note saying why.
6. Add to `queue/phd/<date>.json` (a JSON list; keep other entries; one entry per slot):
   `{"slot": 1, "ist": "09:30", "field_key": "ai_cs", "video": "phd/videos/<file>.mp4",
     "caption": <contents of caption.txt>, "first_comment": <text>, "posted": false}`.
   First comment: invite answers, e.g. "Which country would you pick? Comment PhD + your subfield and we'll
   look for positions for you." Vary it daily.
7. Append each position to `log/phd_used_positions.json`
   (`{"date","slot","field_key","inst","topic","deadline","link"}`).
8. `git pull --rebase`, then add only `phd/`, `queue/phd/`, `docs/phd/` and `log/phd_used_positions.json`,
   commit and push to main. Other runs push to this repo too: on a push conflict pull and retry.
9. Finish with a short summary per slot: field, the 6 institutions with deadlines, anything skipped.

### post.json schema

```json
{
 "date": "2026-12-05", "slot": 3, "field_key": "chemistry",
 "hook": "first caption line: specific and true, e.g. 6 funded chemistry PhDs in Europe, first deadline 10 December",
 "hashtags": ["#PhDPositions", "#FundedPhD", "#ChemistryPhD", "#PhDinEurope", "#PhDLife", "#Guruvarta"],
 "positions": [
  {"flag": "NL", "city": "Amsterdam", "deadline": "2026-12-15", "deadline_note": "optional, e.g. 12:00 UK time",
   "inst": "University of Amsterdam (HIMS)  (max 40 chars)",
   "topic": "one line, max 115 chars", "salary": "as the ad states, max 34 chars",
   "link_short": "short readable link, max 36 chars", "link_full": "https://official page",
   "note": "optional, e.g. search \"computational chemistry\" or apply by email"}
 ]
}
```
Flags: ISO codes (`UK` for the United Kingdom); `phd/engine/art.py` draws them, unknown codes show the code.
Optional: `"title1"`, `"title2"` override the slide 2/3 highlight text; `"country"` overrides the name;
`"hook_top"` (max 60 chars, must fit 2 lines, *stars* mark the accent-coloured part) sets the black hook banner
above the card, visible from the first frame. Default: `6 funded <field> PhDs · *first deadline <date>*`.
`"open": "positions"` starts the video directly on the 3 soonest positions and drops the title slide (24.8 s); without it
the video opens on the title slide for 2 s (26.9 s). The reviewer decides per slot in the "Do next" list.
`"intro": "zoom"` (11 Dec A/B) punches the card in from 112% to 100% in the first 0.9 s (top edge fixed, banner stays visible) so frame 0 has motion; without it the card is static.
`"intro": "spotlight"` (15 Dec A/B) opens on ONE position in large type (flag + country, "Funded PhD in <field>", institution, salary chip, "Apply by <date>") for 3 s, then the position slides without the title slide (28.4 s). The position is `"spotlight": 0-5` if set, else the first one whose salary states an amount. Its salary must be the official wording, as everywhere.
The design (paper background, accent colour per field, mascot in a black graduation cap, no emoji in the
video) is fixed by the engine and the owner's brief: keep it.

## Growth (nightly reviewer)

A nightly reviewer run is the growth lead for guruvarta_phd. It reads the real Instagram numbers, writes
`phd/insights/<date>.md` with a "Do next" list and copies it to `phd/insights/latest.md`, replies to
comments, and emails the owner. **Builds read `phd/insights/latest.md` first and apply every "Do next" item**
(hooks, first comments, which fields or subfields to favour, trial or collab flags, skipping weak slots).
## GOAL: 10,000 followers on guruvarta_phd by 25 December 2026

Everything serves this target. The gain still needed per day is in `log/phd_followers.json` (142/day on 5 Dec, 159/day on 7 Dec, 150/day on 9 Dec, 165/day on 11 Dec, 190/day on 14 Dec, 206/day on 15 Dec, 225/day on 16 Dec, 246/day on 17 Dec, 453/day on 21 Dec, 597/day on 22 Dec, 864/day on 23 Dec, 1,660 in the last day on 24 Dec). The reviewer owns the strategy and may change
anything under `phd/` to hit it: the plan, captions, hooks, fields, slot use, and the video itself (engine
`phd/engine/`: hook slide, timing, layout, colours, length), as long as the design stays recognisably
Guruvarta and every fact stays verified. After any engine change, render one test still and check it before
pushing; never push a broken engine (builds would fail).

Levers: hook styles (first deadline, "salary shown", country count, "open to international students");
subfield focus inside a field (e.g. chemistry: catalysis, organic, computational); trial reels (shown to
non-followers first); collab posts with @guruvarta (the owner's main account; the owner accepts each invite in
the app); first comments that invite answers; replying to every genuine comment; posting times; skipping weak
slots. Never invent statistics or positions.

Queue entry fields the posting run honours: `video`, `caption`, `posted`, `skip`, `trial` (post as a Trial
Reel, graduation SS_PERFORMANCE), `collaborators` (list of usernames), `first_comment`, `format`, `images`.

**Collabs only work on carousels.** Windsor `create_video_post` (reels) has no `collaborators` parameter;
`create_carousel_post` does. `build.py` also writes the 5 slides as 4:5 JPEGs to
`docs/phd/carousels/<date>-<slot>-<field_key>/1.jpg`..`5.jpg` (listed as `"carousel"` in its JSON output).
A queue entry with `"format": "carousel"` carries `"images": ["phd/carousels/<name>/1.jpg", ... "5.jpg"]`
and usually `"collaborators": ["guruvarta"]`; keep `video` too as the fallback.

## Posting runs

One run fires about 5 minutes before each slot. It posts the queue entry for that slot to **guruvarta_phd**
only, with the Windsor.ai connector (`instagram`): find the account named `guruvarta_phd` with
`get_connectors`; if it is not connected, post nothing and tell the owner to connect it in Windsor.ai.
Before posting, check the video has an audio stream (`ffprobe -select_streams a`). If it does not, run
`python3 phd/engine/add_audio.py docs/<entry.video>`, point the entry's `video` at the new `-a.mp4` file, commit,
push, and wait until the Pages URL answers (up to 5 minutes) before posting.
Action `create_video_post` with `video_url` (Pages URL), `caption`, `share_to_feed: true`,
`is_ai_generated: true`, plus `trial_params: {"graduation_strategy": "SS_PERFORMANCE"}` when the entry has `"trial": true` and `collaborators` when it has them; then the first comment with `create_comment`. Mark the entry `"posted": true`
with the media id and time, commit and push.
If the entry has `"format": "carousel"`: use action `create_carousel_post` instead, with `image_urls` = the Pages
URLs of `images` in order (`https://shekhawatanirudha-stack.github.io/guruvarta-reels/<image>`; check the first
one answers before posting), `caption`, `collaborators` if set, `is_ai_generated: true` (no audio, no trial).
If the carousel call fails, post the `video` as a normal reel instead and note it in the entry.
