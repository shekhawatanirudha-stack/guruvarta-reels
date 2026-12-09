# guruvarta_phd insights, 9 Dec 2026 (reviewer, 23:40 IST)

## Followers
- **7,609** today (Windsor, cached). Last reading 7,155 on 7 Dec, so **+454 in 2 days**.
- Gross new followers (Instagram, 1 day): 7 Dec 2, **8 Dec 356**, 9 Dec 0 so far (day incomplete in the API).
- Account reach: 7 Dec 300, **8 Dec 39,723**, 9 Dec 12,141.
- Target 10,000 by 25 Dec: 2,391 to go in 16 days = **150 a day** (was 168 on 8 Dec).
- Windsor works again (the 8 Dec token problem is fixed).

## Where the 454 came from: the owner's own reels, not the position reels
| Reel (owner, posted manually) | Posted (IST) | Views | Reach | Likes | Comments | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|
| "2 Research Papers That Helped Me Write My PhD Thesis at 25" | 8 Dec 14:00 | **60,429** | **47,962** | 1,091 | 1,465 | 1,297 | 3,410 | 12.3 s | 40% |
| "The best email any PhD student can receive" | 8 Dec 23:16 | 8,182 | 6,147 | 166 | 18 | 43 | 127 | 8.1 s | 39% |
| "Listen this if you are a PhD student" | 9 Dec 18:52 | 898 | 731 | 15 | 2 | 1 | 10 | 8.1 s | 43% |
| "3-pass method" research tip | 4 Dec 05:26 | 346 | 268 | 9 | 1 | 3 | 12 | 10.8 s | 63% |

The 8 Dec papers reel alone matches the follower jump (356 new on 8 Dec). Nearly all its comments are "PDF" (a comment-for-PDF
offer): about 1,400 of them; the account answered about 35 on 8 Dec (16:00-22:10 IST) and none since.

## Automated position posts, last 7 days (lifetime numbers at 23:30 IST)
| Post | Posted (IST) | Hook | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|
| 8 Dec S1 AI & CS | 8 Dec 09:27 | salary banner | 319 | 270 | 1 | 0 | 0 | 2.9 s | 86% |
| 5 Dec S1 AI & CS | 5 Dec 09:26 | deadline | 287 | 257 | 3 | 0 | 0 | 2.0 s | 89% |
| 5 Dec S3 Chemistry (trial) | 5 Dec 05:22 | deadline | 265 | 219 | 3 | 0 | 4 | 5.1 s | 78% |
| 7 Dec S2 Biology | 7 Dec 13:27 | question | 256 | 229 | 1 | 2 | 0 | 2.3 s | 89% |
| 7 Dec S4 Physics | 7 Dec 20:27 | question | 253 | 219 | 0 | 0 | 0 | 2.1 s | 88% |
| 7 Dec S1 AI & CS | 7 Dec 09:27 | deadline | 247 | 225 | 2 | 0 | 2 | 2.3 s | 85% |
| 5 Dec S2 Biology | 5 Dec 13:26 | deadline | 228 | 203 | 1 | 0 | 1 | 2.2 s | 85% |
| **9 Dec S1 AI & CS** | 9 Dec 09:27 | salary banner | 222 | 189 | 0 | 0 | 1 | 2.6 s | 84% |
| 8 Dec S2 Biology (carousel) | 8 Dec 13:27 | - | 220 | 94 | 0 | 0 | 2 | - | - |
| **9 Dec S2 Biology (carousel)** | 9 Dec 13:31 | - | 179 | 71 | 1 | 0 | 1 | - | - |
| **9 Dec S4 Engineering** | 9 Dec 20:27 | deadline banner | 169 | 145 | 0 | 1 | 1 | 3.5 s | 86% |
| 7 Dec S3 Chemistry (trial) | 7 Dec 17:27 | deadline | 117 | 97 | 0 | 1 | 1 | 2.0 s | 93% |
| **9 Dec S3 Chemistry (trial)** | 9 Dec 17:26 | salary banner | 113 | 108 | 0 | 0 | 0 | 1.0 s | **98%** |

No position post has a genuine comment; the only comment on each is our own first comment.
The 8 Dec slot 4 maths reel was never posted (token), 8 Dec slot 3 was skipped (5 positions). All 4 slots posted on 9 Dec.

## What the data says (position posts are small numbers: direction, not proof)
1. **Content type decides growth.** Owner reels with a personal researcher angle and a concrete takeaway (papers, an email,
   advice) hold viewers 8-12 s with ~40% skip and drove ~450 follows in 2 days. Position reels hold 1-3.5 s with 84-98% skip and
   no measurable follows. At 150 follows/day needed, the position reels cannot close the gap alone.
2. **Trial reels lose**: 3 tries, reach 219 / 97 / 108; today's trial was the worst post of the week (98% skip, 1.0 s). Stop.
3. **Carousels lose on reach**: 94 and 71 accounts vs 145-270 for reels, and the collab invite was rejected anyway. Stop.
4. **Salary vs deadline banner**: no difference (salary 84-86% skip, deadline 85-86%). Not worth more slots.
5. **The opening is still the problem.** At 1 s every position reel shows a static "Funded PhD Positions in X" title card; the
   first real position appears after 2.6 s, by when 84-98% have gone.
6. **AI & CS still reaches most** of the position reels (189-270).

## Video check (frames at 1, 5, 10, 22 s of today's 4 reels)
- Hook banner and card visible from frame 0; safe zones clear; audio present; 26.9 s each.
- 1 s: title card only (generic). 5 s and 10 s: position slides, institution names readable, but topic, salary and link
  chips were 16-17 px after scaling: hard to read on a phone. 22 s: follow card, fine.

## Changes made tonight (engine `phd/engine/build.py`)
- **Readability**: on the position cards the topic is 24 px (was 21) and darker, the salary chip 24 px bold (was 20), the link
  chip 21 px (was 19), the country line 24 px (was 22); card spacing tightened so 3 cards still fit. Applies to every reel.
- **New option `"open": "positions"` in post.json**: the video starts directly on the 3 soonest positions (frame 0) and drops
  the title slide (24.8 s instead of 26.9 s). The carousel JPEGs are unchanged. Default (option absent) is the old opening.
- Tested on `phd/examples/2026-12-05-chemistry/` both ways: renders, no overflow, audio present, stills checked.

## Do next (builds P1 and P2 for 10 Dec apply this)
- **A/B the opening**: slots 1 and 3 set `"open": "positions"`; slots 2 and 4 leave it out (title opening).
- **No trial reels**: never set `"trial"`.
- **No carousels**: slot 2 (biology) is a normal reel again: no `"format"`, no `"images"`, no `"collaborators"`.
- **Hook banner**: leave `hook_top` unset on all slots (deadline banner), so only the opening differs between arms.
- **Caption first line** (`hook`): under 90 characters, lead with the first deadline.
- **First comment**: one question about the viewer, varied per slot, no tag prompts (0 answers in 8 posts), e.g.
  "Masters student or already applying? Tell us in one word." / "Which country is first on your list?" Never promise to find positions.
- **If a build fails with "slide N overflows"** after the bigger text: shorten `link_short` first, then the topic (2 lines max).
- **Field focus**: unchanged; slot 1 favours ML, robotics and AI-for-science. Thursday slot 4 is Economics.
- Posting times unchanged (no time data yet that separates slots).
