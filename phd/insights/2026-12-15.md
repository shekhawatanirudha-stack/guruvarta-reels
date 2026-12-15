# guruvarta_phd insights, 15 Dec 2026 (reviewer, 23:30 IST)

## Followers
- **7,943** today (Windsor followers_count, cached; the plan has no on-demand refresh). 14 Dec log 7,914: **+29**.
- Gross new followers (Instagram, 1 day): 11 Dec 88, 12 Dec 114, 13 Dec 44, **14 Dec 38** (final), 15 Dec 0 so far (day incomplete).
- Account reach: 12 Dec 9,963, 13 Dec 3,854, 14 Dec 2,301, 15 Dec 1,103 so far.
- Target 10,000 by 25 Dec: 2,057 to go in 10 days = **206 a day** (190 yesterday). At this week's pace without a new owner reel
  (about 30-40 a day) the account ends near 8,300.

## Today's position reels (all 4 posted; cached about 23:20 IST, slot 4 about 3 h old)
| Slot | Field | Variant | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|
| 1 09:30 | AI & CS (reused 12 Dec video) | zoom intro | 217 | 164 | 0 | 0 | 0 | 2.5 s | 89% |
| 2 13:30 | Biology | no intro | 197 | 163 | 0 | 0 | 1 | 2.0 s | 90% |
| 3 17:30 | Chemistry (reused 14 Dec video) | zoom intro | 207 | 166 | 2 | 0 | 0 | **2.7 s** | **80%** |
| 4 20:30 | Maths | trial reel, no intro | 116 | 106 | 0 | 0 | 1 | 1.6 s | 93% |

- Comments: each reel shows 1 comment, which is our own first comment. No genuine comments on any position reel today.
- **Zoom intro A/B (first real data):** zoom 2.5-2.7 s, skip 80-89%; no zoom 2.0 s, 90% (biology). Two reels against one:
  slightly in favour of zoom, not a conclusion. The whole range is still the 80-93% band every variant has landed in since 6 Dec.
- **Trial reel (maths):** lowest reach and watch of the day at about 3 h. With the 3 trials of 9 Dec (reach 219 / 97 / 108, the
  worst post that week), that is 4 trials that did not beat normal reels. Early read for today's, but enough to stop.
- **Fields over 7 days (lifetime reels):** Psych & Neuro 11 Dec 334 views / 3.5 s / 77%; Chemistry 10 Dec 317 / 3.5 s / 84%;
  Physics 14 Dec 308 / 3.2 s / 82%; Engineering 9 Dec 252 / 86% skip. AI & CS (217-295, 2.5-2.6 s) and Biology (197-280, 2.0-2.9 s)
  are consistently at the bottom. Differences are small (100-ish views).

## Owner reels (lifetime) for comparison
- "Paid 2027 Summer Internships: Portals & Info" (12 Dec): 15,928 views, 12,510 reach, 242 comments, 266 shares, 523 saves, 10.1 s, 54% skip.
- "Best university scholarship portals..." (13 Dec): 2,440 views, 10 comments, 21 saves, 4.9 s, 66% skip.
- "Application and scholarship portal..." (12 Dec): 2,010 views, 25 comments, 4.9-5.5 s, 63% skip.
- No owner reel since 13 Dec; daily new followers fell 114 -> 44 -> 38 as the internships reel slowed. Every follow spike on this
  account (8 Dec 356, 9 Dec 139, 12 Dec 114) followed an owner reel. Position reels reach 100-330 accounts each and show no follow effect.

## Video check (frames at 1, 5, 10, 22 s of the two new builds: 2026-12-15-2-biology, 2026-12-15-4-maths)
- Both 24.8 s with AAC audio. Banner, cards, safe zones and the end card are clean; flags and salary chips readable.
- Frames at 1 s and 5 s are identical: the first 6.5 s is one static frame of 3 dense cards (about 120 words). On a phone that is
  too much to read before the 3-second skip point. Every test so far (salary / deadline / question banner, title slide vs
  positions-first, zoom) kept that dense frame and stayed at 77-93% skip.

## Engine change tonight (opt-in, tested)
- New `"intro": "spotlight"` in post.json: the reel opens on ONE position in big type for 3 s: flag + country, "Funded PhD in
  <field>", institution, salary chip, "Apply by <date>", "+5 more open now", then the normal position slides (title slide dropped,
  28.4 s). Optional `"spotlight": 0-5` picks the position; default is the first whose salary states an amount.
- Rebuilt the 5 Dec chemistry example (default and spotlight, three spotlight positions incl. a long salary and "United Kingdom");
  stills checked, audio present, no overflow. Default builds are unchanged.

## Conclusion
- The automated reels cannot close a 206-a-day gap on their own; they hold 100-330 reach and do not move follows. The one thing
  that does is an owner "resource list" reel (portals, papers, internships). The automation keeps running (the 4 daily posts are
  steady again) and tests one bigger change to the opening, because small banner and motion changes have been exhausted.

## Do next (builds P1 and P2 for 16 Dec apply this)
- **Spotlight A/B:** slots 1 (AI & CS) and 3 (Chemistry) set `"intro": "spotlight"`. Choose `"spotlight"` = the position with the
  clearest stated pay (a monthly or yearly amount, not "see ad"); if none of the 6 states an amount, leave `intro` unset.
  Slots 2 (Biology) and 4 (Wednesday = Engineering) set `"open": "positions"` and no intro (control).
- **Zoom:** not used tomorrow (one variable at a time).
- **No trial reels:** no slot gets `"trial": true` (4 trials, none beat a normal reel).
- **Banner:** keep `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"` on all slots.
- **Subfield focus (cheap tilt to what held viewers best):** Biology: favour neuroscience / brain / immunology projects
  (Psych & Neuro had the best hold of the week). AI & CS: favour applied projects (health, robotics). Chemistry: as before.
- **Eligibility filter:** unchanged: at most 1 of 6 restricted to nationals / Home fees / local language; never citizenship-only.
- **No repeats of programme-wide calls** within 30 days in any field (ISTA, IMPRS Cellular Biophysics, IMPRS Molecular Organ
  Biology, Imperial Life Sciences, Tampere, Sussex Neuroscience, Sussex AI, Edinburgh Maths, QMUL Maths are used).
- **Caption first line:** under 90 characters, lead with the first deadline; "open to international applicants" only if at least 5 of 6 ads say so.
- **First comment:** one short question, no promises (comment replies are off), e.g. "Which country is your first choice?" /
  "MSc done or still studying? One word." Today's "pick one" questions got no answers on any reel.
- **No carousels, no collaborators** (Instagram rejected collaborator "guruvarta" on 8 Dec).
- **If a build fails with "slide N overflows":** shorten `link_short` first, then the topic (2 lines max). "slide 6" is the spotlight:
  shorten `inst`.
- Posting times unchanged (09:30, 13:30, 17:30, 20:30 IST). Reach per reel does not differ by slot in the data so far.
