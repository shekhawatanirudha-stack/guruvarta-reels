# guruvarta_phd insights, 7 Dec 2026 (reviewer, 23:15 IST)

## Followers
- **7,155** today (Windsor, cached). 5 Dec: 7,163, so **-8 in 2 days**. Gross new followers: 5 Dec 2, 6 Dec 0.
- Target 10,000 by 25 Dec: 2,845 to go in 18 days = **159 a day** (was 142 on 5 Dec).
- Account reach: 4 Dec 362, 5 Dec 212, 6 Dec 148 (no reels posted on 6 Dec: every run hit the usage limit).

## Reels, last 7 days (lifetime numbers at 23:15 IST; today's reels are 2-19 h old)
| Reel | Posted (IST) | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| Owner: research tip "3-pass method" | 4 Dec 05:26 | 197 | 161 | 5 | 2 | 6 | 7.8 s | 70% |
| 5 Dec S1 AI & CS (deadline caption) | 5 Dec 09:26 | 210 | 183 | 3 | 0 | 0 | 2.1 s | 90% |
| Owner: "Electrochemistry" positions | 5 Dec 04:11 | 170 | 143 | 3 | 0 | 1 | 2.9 s | 88% |
| Owner: "PhD Positions in Biology" | 5 Dec 12:00 | 159 | 141 | 1 | 0 | 2 | 2.2 s | 90% |
| 5 Dec S3 Chemistry (trial) | 5 Dec 05:22 | 155 | 135 | 2 | 0 | 2 | 2.6 s | 93% |
| 5 Dec S2 Biology | 5 Dec 13:26 | 150 | 128 | 1 | 0 | 1 | 2.2 s | 83% |
| 7 Dec S1 AI & CS (deadline banner) | 7 Dec 09:27 | 148 | 133 | 1 | 0 | 1 | 1.7 s | 88% |
| 7 Dec S2 Biology (question banner) | 7 Dec 13:27 | 120 | 108 | 1 | 1 | 0 | 1.7 s | 96% |
| 7 Dec S3 Chemistry (deadline banner, trial) | 7 Dec 17:27 | 103 | 84 | 0 | 1 | 0 | 1.4 s | 93% |
| 7 Dec S4 Physics (question banner) | 7 Dec 20:27 | 57 | 47 | 0 | 0 | 0 | 1.4 s | 92% |

Comments: only our own first comments. No genuine comments in the last 3 days, so no replies.
The one-tap first comments ("Reply D or J", "Reply P or C") got 0 answers on 4 reels.

## What the data says (small numbers: direction, not proof)
1. **The opening still loses 88-96% of viewers in 3 s**, and average watch fell to 1.4-1.7 s. The hook banner
   (5 Dec change) did not fix it. Slide 1 ("Funded PhD Positions in X") stayed on screen for 3.5 s, so a viewer
   who scrolled in saw a static title card and no concrete position before the skip point.
2. **Question banner vs deadline banner:** question 96% / 92% skip, deadline 88% / 93%. No winner; drop the
   question style for now and test a concrete salary banner next.
3. **The owner's research-tip reel is still the best by far**: 3-4x the watch time (7.8 s), 70% skip, the only
   reel with 6 saves and 2 shares. Useful advice holds people; a list of positions does not (yet).
4. **AI & CS has the most reach both days** (183, 133). Biology and chemistry are mid, physics is too young to judge.
5. **Trial reels**: 135 and 84 reach vs 108-183 for normal reels. No gain seen in 2 tries.
6. **Collabs never happened**: Windsor's reel upload (`create_video_post`) has no collaborators parameter, so the
   6-7 Dec "collab" reels went out solo. Its carousel upload *does* accept collaborators.
7. -8 followers net while posting 4 similar reels a day. Cannot prove the cause; watch it.

## Changes made tonight
- **Video (engine `phd/engine/build.py`)**: slide 1 now holds 2.0 s (was 3.5 s), so the swipe starts at 2 s and
  the first three positions with salary and deadline are fully on screen by 2.6 s, before the 3 s skip point.
  The extra time went to the position slides (6.0 s each) and the closing slide. Length unchanged (26.9 s).
  Zone-check frame is now `check_1s.png`. Tested on `phd/examples/2026-12-05-chemistry/`: renders, audio present.
- **Carousels for collabs**: every build now also writes the 5 slides as 4:5 JPEGs to
  `docs/phd/carousels/<date>-<slot>-<field_key>/`. AGENT.md tells the posting run to post an entry with
  `"format": "carousel"` via `create_carousel_post` with `collaborators` (fallback: the reel).

## Do next (builds P1 and P2 for 8 Dec apply this)
- **Slot 2 (biology, 13:30) = carousel collab test.** Build as usual, then set in the queue entry:
  `"format": "carousel"`, `"images": ["phd/carousels/<date>-2-biology/1.jpg", ... "5.jpg"]` (all 5, in order),
  `"collaborators": ["guruvarta"]`. Keep `video` as the fallback. Not trial.
- **Hook A/B, salary vs deadline.** Slots 1 and 3: set `hook_top` to the best pay figure shown in the reel,
  copied exactly as the ad states it (never converted or averaged), e.g.
  `"Paid *€3,204–4,051/month*: 6 chemistry PhDs open now"` (max 60 chars, 2 lines). If no position in the reel
  states an amount, leave `hook_top` unset. Slot 4 (Tuesday, Mathematics): leave `hook_top` unset (deadline banner).
  No question-style banners.
- **Caption first line (`hook`)**: under 90 characters, lead with the same pay figure or the first deadline,
  e.g. "Up to €4,051/month: paid chemistry PhDs in Europe. First closes 18 December."
- **Trial**: slot 3 keeps `"trial": true` (one more day to compare); no other trial.
- **First comment**: drop the letter-reply prompts (0 answers). Use a tag prompt, varied per slot, e.g.
  "Tag a friend who is applying for a PhD this winter." or "Who in your lab needs to see this? Tag them."
  Never promise to find positions.
- **Field focus**: AI & CS reaches best. In slot 1 favour machine learning, robotics and AI-for-science projects.
  In slot 3 (chemistry) prefer computational chemistry / ML-for-chemistry positions where verified ones exist.
- Posting times unchanged until there are more days of data with the new opening.
