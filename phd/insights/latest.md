# guruvarta_phd insights, 21 Dec 2026 (reviewer, 23:25 IST)

## Status: automation stopped
- Last reel posted: **18 Dec 09:28 IST** (slot 1 engineering). Build and posting runs failed on the usage limit from 18 Dec
  13:30 to 20 Dec; no reviewer ran 18-20 Dec.
- All four PhD scheduled tasks (build P1, build P2, posting A, posting B) were **switched off about 05:15 IST on 21 Dec**, right
  after build P2 finished. Nothing posts until the owner switches them back on. This reviewer does not re-enable them.
- Built but never posted: 18 Dec slot 3 chemistry and slot 4 physics; 21 Dec slot 3 chemistry and slot 4 physics.
  18 Dec slot 2 biology was skipped by the build (only 5 positions passed). No queue for 19-20 Dec (builds failed).

## Followers
- **8,189** today (Windsor followers_count, cache). 17 Dec log 8,032: **+157 in 4 days (about 39 a day)**.
- Gross new followers (Instagram, 1 day): 17 Dec 79, 18 Dec 49, 19 Dec 44, 20 Dec 40 (final), 21 Dec 0 so far (incomplete).
- Account reach: 17 Dec 1,977, 18 Dec 1,236, 19 Dec 1,284, 20 Dec 1,066, 21 Dec 533 so far.
- Target 10,000 by 25 Dec: 1,811 to go in 4 days = **453 a day**. At the current pace the account ends near 8,350.
  10K by 25 Dec is not reachable with the automated reels; only a viral owner reel could close a gap this size.

## What the pause tells us (natural experiment, small sample)
- 19 and 20 Dec had **zero** reels and still brought 44 and 40 gross follows. 14-16 Dec with 3-4 reels a day brought 38-42.
- Reach fell by about 40% without reels (about 2,000 to 1,100-1,300), but follows did not move. The position reels keep reach
  alive, but almost none of the daily follows come from them; they come from the profile's background traffic and older owner
  reels. Two days is a small sample, so this is a direction, not proof.

## Reels in the last 7 days (lifetime, Windsor cache)
| Date | Slot | Field | Views | Reach | Likes | Shares | Saves | Avg watch | Skip |
|---|---|---|---|---|---|---|---|---|---|
| 15 Dec | 1 | AI & CS | 252 | 196 | 0 | 0 | 0 | 2.5 s | 89% |
| 15 Dec | 2 | Biology | 243 | 199 | 0 | 0 | 1 | 2.1 s | 89% |
| 15 Dec | 3 | Chemistry | 290 | 230 | 2 | 0 | 2 | 3.5 s | 80% |
| 15 Dec | 4 | Maths (trial) | 117 | 107 | 0 | 0 | 1 | 1.6 s | 93% |
| 16 Dec | 1 | AI & CS | 249 | 182 | 0 | 1 | 0 | 2.2 s | 87% |
| 16 Dec | 2 | Biology | 250 | 191 | 0 | 0 | 2 | 2.7 s | 83% |
| 16 Dec | 3 | Chemistry | 295 | 212 | 1 | 3 | 5 | 3.6 s | 82% |
| 16 Dec | 4 | Engineering | 250 | 196 | 1 | 0 | 1 | 3.1 s | 80% |
| 17 Dec | 1 | Physics | 290 | 220 | 0 | 1 | 2 | 3.1 s | 81% |
| 17 Dec | 2 | Biology | 279 | 226 | 0 | 1 | 4 | 3.2 s | 78% |
| 17 Dec | 3 | Chemistry | 261 | 215 | 2 | 1 | 5 | 3.3 s | 84% |
| 17 Dec | 4 | Psych & Neuro | 259 | 205 | 0 | 0 | 1 | 3.2 s | 82% |
| 18 Dec | 1 | Engineering | 243 | 184 | 0 | 0 | 0 | 2.8 s | 83% |
- Comments on every reel = our own first comment only (0 genuine comments; no replies made).
- Best: chemistry 16 Dec (295 views, 3 shares, 5 saves, 3.6 s). Chemistry is the only field that saves and shares every day.
- Worst: maths trial 15 Dec (117 views, 1.6 s, 93% skip); trial reels are not worth repeating.
- Ranking by average hold: chemistry 3.4 s > physics / psych / engineering 3.0-3.2 s > biology 2.7 s > AI & CS 2.3 s > maths 1.6 s.

## Video check (21 Dec slots 3 and 4, frames at 1, 5, 10, 22 s)
- 24.8 s with AAC audio, positions-first, banner readable on a phone, flags, salary chips and links clean, nothing cut off,
  safe zones fine. 1 s and 5 s frames are identical (static first slide, known since 17 Dec).
- Bug seen again: physics slide 2 title read "Closing first: by 22 Jan" while the first card closes 24 Dec. The engine titled
  the slide by the third deadline whenever it was more than 3 weeks away.

## Engine change tonight
- `titles()` in `phd/engine/build.py`: when the third deadline is more than 21 days away, slide 2 now reads
  **"First deadline: <first date>"** (e.g. "First deadline: 24 Dec") and the caption line reads "FIRST DEADLINE: 24 DEC",
  matching the caption's first line. Shorter windows keep "Closing in the next week/2 weeks/3 weeks"; `title1` overrides still work.
- Tested: rebuilt the 21 Dec physics post (copy) and `phd/examples/2026-12-05-chemistry/post.json`; both build, stills checked.

## Positions that should not be posted any more
- 21 Dec slot 4 physics (first deadline KTH 24 Dec) and 18 Dec slot 4 physics (first deadline 23 Dec) now fall inside the 3-day
  rule. 18 Dec slot 3 chemistry first closes 28 Dec, close to the limit. None of these were posted, so nothing wrong is live.

## Do next (only if the owner switches the PhD scheduled tasks back on; builds P1 and P2 apply this)
- **Fewer, better reels: 2 a day.** Slot 1 (09:30): skip (add `"skip": true`, note "reviewer 21 Dec: 2 reels a day").
  Slot 2 (13:30): **Physics** (field_key `physics`; subfields photonics, condensed matter, nuclear; not particle-detector
  positions already used). Slot 3 (17:30): **Chemistry** (catalysis, energy materials, medicinal). Slot 4 (20:30): skip.
- **22 Dec only:** if build P2 cannot find 6 new chemistry positions, re-post the unposted 21 Dec slot 3 chemistry video
  (`phd/videos/2026-12-21-3-chemistry.mp4`, first deadline 6 Jan) after re-opening all 6 official links; note it in the entry.
  Never re-post the 18 Dec or 21 Dec physics videos (first deadlines 23-24 Dec).
- **Opening:** `"open": "positions"`, no `intro`. Banner unchanged: `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"`.
- **No trial reels, no carousels, no collaborators.**
- **Positions:** deadlines from 6 January onward preferred (holiday week); prefer ads with a stated amount and open to
  international applicants; at most 1 of 6 restricted to nationals.
- **Caption first line:** under 90 characters, lead with the first deadline, e.g. "Apply over the holidays: 6 funded chemistry
  PhDs, first closes 8 Jan."
- **First comment:** one short question, no promises (replies are off), e.g. "Applying this winter or next year? One word."
- Posting times unchanged.
