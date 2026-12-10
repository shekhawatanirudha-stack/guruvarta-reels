# guruvarta_phd insights, 10 Dec 2026 (reviewer, 23:30 IST)

## Followers
- **7,660** today (Windsor followers_count, cached). Last reading 7,609 on 9 Dec: **+51**.
- Gross new followers (Instagram, 1 day): 8 Dec 356, **9 Dec 139** (final), 10 Dec 0 so far (day incomplete in the API).
- Account reach: 8 Dec 39,723, 9 Dec 15,162, 10 Dec 1,980 so far.
- Target 10,000 by 25 Dec: 2,340 to go in 15 days = **156 a day** (150 yesterday).

## Owner's own reels (posted manually), lifetime now
| Reel | Views | Reach | Likes | Comments | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| "2 Research Papers That Helped Me Write My PhD Thesis at 25" (8 Dec) | **65,958** | 51,498 | 1,203 | 1,628 | 1,409 | 3,650 | 12.3 s | 40% |
| "The best email any PhD student can receive" (8 Dec) | 9,161 | 6,754 | 187 | 25 | 49 | 138 | 8.1 s | 40% |
| "Listen this if you are a PhD student" (9 Dec) | 1,245 | 1,118 | 16 | 3 | 7 | 16 | 7.8 s | 50% |

The papers reel keeps growing (+5,500 views since last night) and is still the only real follower source. No owner reel on 10 Dec,
and the daily gain fell from 356 to 139 to (so far) about 51 net.

## Today's position reels (10 Dec, cached numbers at about 23:20 IST; slot 4 is only 3 hours old)
| Slot | Opening (A/B) | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| 1 AI & CS | positions first | 179 | 152 | 0 | 1 | 0 | 2.4 s | 93% |
| 2 Biology | title slide | 164 | 139 | 0 | 0 | 0 | 1.9 s | 91% |
| 3 Chemistry | positions first | 179 | 157 | 2 | **3** | 1 | **2.7 s** | **88%** |
| 4 Economics | title slide | 141 | 127 | 1 | 0 | 0 | 1.2 s | 93% |

- **Opening A/B (day 1):** positions-first averaged 2.55 s watch vs 1.55 s for the title opening; skip 90.5% vs 92%. Chemistry
  (positions first) was the best reel of the day and the first chemistry reel all week without a trial flag (trial chemistry reels
  had reach 97-108). Small numbers, one day: a lean, not proof. Positions-first is also 2 s shorter. Adopt it on every slot.
- No trial reels and no carousels today: all 4 got normal reach (127-157 so far).
- 9 Dec engineering now shows 10.1 s average watch (3.5 s yesterday) with 85% skip: a few viewers watched it on loop; it does not
  change the picture.
- Still no genuine comment on any position reel (only our own first comment).

## Video check (frames at 1, 5, 10, 22 s of today's 4 reels)
- Banner, card and safe zones fine; audio present (AAC) on all four; 24.8 s (positions first) and 26.9 s (title).
- Bigger topic and salary text from 9 Dec reads well at phone size.
- **Bug found:** when the 3rd deadline is more than 3 weeks away, slide 2 read "Closing in / by 12 Jan" (economics, also chemistry
  "CLOSING IN BY 10 JAN" in the caption). Fixed tonight (below).

## Change made tonight (engine `phd/engine/build.py`)
- Slide 2 heading is "Closing first: / by 12 Jan" (caption line "CLOSING FIRST: BY 12 JAN") when the 3rd deadline is more than
  3 weeks away; otherwise unchanged ("Closing in / the next 2 weeks"). Tested on `phd/examples/2026-12-05-chemistry/` with the
  normal date and with a shifted date that triggers the new heading: renders, audio present, stills checked.

## What the data says
1. The account needs 156 follows a day; position reels bring roughly 0 measurable follows each. The owner's personal advice reels
   are the lever: one of them made 356 follows in a day. Without another owner reel the target is out of reach.
2. Positions-first opening is slightly better: use it everywhere.
3. Next test: the hook banner. Owner reels that win speak to the viewer ("Listen this if you are a PhD student"); the position
   banner is a dry count. Test a viewer-question banner against the deadline banner.

## Do next (builds P1 and P2 for 11 Dec apply this)
- **Opening:** set `"open": "positions"` on all 4 slots.
- **Hook banner A/B:** slots 1 and 3 set `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"` (only if all 6 are open
  and funded, which the rules already require); slots 2 and 4 leave `hook_top` unset (deadline banner).
- **No trial reels, no carousels, no collaborators.**
- **Caption first line** (`hook`): under 90 characters, lead with the first deadline, as on 10 Dec.
- **First comment:** one short question, varied per slot, e.g. "Which country is first on your list?" / "Masters done or still
  studying? One word." / "Which subfield should we cover next?" Never promise to find positions.
- **Field focus:** unchanged. Slot 1 favours ML, robotics and AI-for-science. Friday slot 4 is Psychology & Neuroscience.
- **If a build fails with "slide N overflows":** shorten `link_short` first, then the topic (2 lines max).
- Posting times unchanged.
