# guruvarta_phd insights, 5 Dec 2026 (reviewer, 23:30 IST)

## Followers
- 7,163 followers today (first log entry). Target 10,000 by 25 Dec: 2,837 to go in 20 days = **142 a day**.
- Instagram "new followers (1 day)" over the last 14 days: 0 to 3 a day (4 Dec: 3). Account reach 7 to 555 a day.
  The current rate is about 1/70th of what the target needs.

## Reels, last 7 days (Windsor, lifetime numbers at 23:30 IST; under 24 h old for today's reels)
| Reel | Posted (IST) | Views | Reach | Likes | Com. | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|
| Research tip: "How to read a paper, 3-pass method" (owner, manual) | 4 Dec 05:26 | 178 | 148 | 5 | 1* | 2 | 6 | 8.1 s | 70% |
| Slot 1 AI & CS (pipeline) | 5 Dec 09:26 | 172 | 146 | 3 | 1* | 0 | 0 | 2.2 s | 90% |
| "Funded PhD positions in Electrochemistry" (owner, manual) | 5 Dec 04:11 | 155 | 131 | 3 | 0 | 0 | 1 | 3.0 s | 88% |
| Slot 3 Chemistry, trial reel, with audio (pipeline) | 5 Dec 05:22 | 143 | 125 | 2 | 1* | 0 | 2 | 2.6 s | 92% |
| "PhD positions in Biology" (owner, manual) | 5 Dec 12:00 | 142 | 127 | 1 | 0 | 0 | 2 | 2.0 s | 91% |
| Slot 2 Biology (pipeline) | 5 Dec 13:26 | 112 | 93 | 1 | 1* | 0 | 1 | 2.3 s | 82% |

\* the only comment is our own first comment. No genuine comments yet, so nothing to reply to.
Slot 4 (Literature & Languages) was skipped by build P2: only 5 verified positions.
The first, silent slot 3 upload (18074784566602925) is no longer on the account.

## What the data says (1 day of pipeline data: treat as direction, not proof)
1. **The opening loses almost everyone.** 82-92% of viewers of every position reel skip within 3 s and the
   average watch is 2-3 s of 27 s, so almost nobody sees slides 2-5. The research-tip reel kept people 3-4x
   longer (8.1 s, 70% skip) and was the only reel with shares (2) and more than 2 saves (6).
2. In the old engine the first frame was an empty dotted background (the card rose in over 0.55 s), and
   the only specific fact (first deadline) was a small handwritten line at the bottom of slide 1.
3. Trial vs normal: the chemistry trial reel reached 125 vs 93-146 for normal reels. No difference yet.
4. Field: AI & CS had the most reach (146), biology the least (93). One reel each: not significant.

## Video change made tonight (engine, `phd/engine/build.py`)
- The card is in place from frame 0 (no rise from the bottom).
- New black **hook banner** above the card, visible for the whole reel: "6 funded <field> PhDs · first deadline
  <date>" with the date in the field colour. Builds can override it with `"hook_top"` for A/B tests.
- Tested on `phd/examples/2026-12-05-chemistry/`: renders on 2 lines, clear of the top safe zone, audio present.

## Do next (builds P1 and P2 for 6 Dec apply this)
- **Hook A/B test.** Slots 1 and 3: leave `hook_top` unset (default deadline banner). Slots 2 and 4: set a
  question-style `hook_top`, e.g. `"Want a *paid* PhD in biology? Here are 6 open now"` (max 60 chars, must be true).
- **Caption first line** (the `hook`): lead with the benefit the viewer gets, under 100 characters, e.g.
  "Paid PhD positions in biology, salary and deadline for each. First one closes 13 December."
- **Collab:** slots 1 and 2 get `"collaborators": ["guruvarta"]` (owner accepts the invites in the app).
  Do not combine collab and trial on one reel.
- **Trial:** slot 3 keeps `"trial": true` (reaches non-followers, which is where new followers come from).
- **First comment:** make answering take one tap, e.g. "December or January deadline: which are you aiming
  for? Reply D or J." or "Which country would you pick? Reply with the flag." No promises to find positions.
- **Slot 4 (Sunday, Arts & Humanities):** if 6 positions cannot be verified, build **Engineering** instead of
  skipping (large pool of funded posts; still no padding, every rule in AGENT.md applies). Note the swap in the
  queue entry.
- Keep posting times as they are until there are 3+ days of data.
