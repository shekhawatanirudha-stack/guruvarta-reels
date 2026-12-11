# guruvarta_phd insights, 11 Dec 2026 (reviewer, 23:30 IST)

## Followers
- **7,690** today (Windsor followers_count, cached). Last reading 7,660 on 10 Dec: **+30** (+51 the day before).
- Gross new followers (Instagram, 1 day): 8 Dec 356, 9 Dec 139, **10 Dec 35** (final), 11 Dec 0 so far (day incomplete).
- Account reach: 8 Dec 39,723, 9 Dec 15,162, 10 Dec 3,450, 11 Dec 1,485 so far.
- Target 10,000 by 25 Dec: 2,310 to go in 14 days = **165 a day** (156 yesterday). At the last two days' pace (30-51 net) the
  account ends near 8,200-8,400. The gap only closes with reels that reach tens of thousands.
- Followers by country (Instagram audience): India 4,878, US 592, Pakistan 423, UK 137, Canada 90, Germany 82 (about 63% India).

## Owner's own reels (posted manually), lifetime now
| Reel | Views | Reach | Likes | Comments | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| "2 Research Papers That Helped Me Write My PhD Thesis at 25" (8 Dec) | **68,796** | 53,426 | 1,255 | 1,706 | 1,475 | 3,785 | 12.3 s | 40% |
| "The best email any PhD student can receive" (8 Dec) | 9,585 | 7,080 | 195 | 33 | 52 | 148 | 8.1 s | 40% |
| "Listen this if you are a PhD student" (9 Dec) | 1,250 | 1,124 | 16 | 3 | 7 | 16 | 7.8 s | 50% |

The papers reel added about 2,800 views since last night and is slowing; no new owner reel since 9 Dec, and daily follows fell
356 -> 139 -> 35. The papers reel still collects comments ("Paper", "Info", "Tips"): its 1,706 comments are a demand signal.

## Today's position reels (11 Dec, cached at about 23:20 IST; slot 4 is about 3 hours old)
| Slot | Banner (A/B) | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| 1 AI & CS | question "Want a paid PhD in Europe?" | 180 | 152 | 1 | 0 | 1 | **2.6 s** | 89% |
| 2 Biology | deadline | 179 | 145 | 0 | 0 | **3** | 2.1 s | 89% |
| 3 Chemistry | question | 173 | 143 | 0 | 0 | 0 | 2.1 s | 87% |
| 4 Psych & Neuro | deadline | 176 | 148 | 0 | 1 | 1 | 2.0 s | 88% |

- **Banner A/B result:** question banner 2.3 s average watch, 88% skip; deadline banner 2.0 s, 88% skip. No real difference: the
  wording of the banner does not move the 3-second skip. All four reels got the same reach (143-152), whatever the field.
- 7 days of position reels (22 posts): reach 98-287, skip 77-98%, at most 4 shares, no genuine comment. None shows a follow effect
  in the daily follower numbers. Positions-first opening stays (10 Dec lean: 2.55 s vs 1.55 s).
- Audience fit problem: several of today's 24 positions are closed to most of our audience (Edinburgh "UK nationals only", KTH
  chemistry "Swedish citizenship required", Tampere psychology "good spoken Finnish", Glasgow "UK home applicants only").
  With 63% of followers in India, a reel where 1 in 4 positions excludes them is weaker than it looks.

## Video check (frames at 1, 5, 10, 22 s of today's 4 reels)
- All 24.8 s, positions first, audio present (AAC). Banner, card and safe zones fine; text readable at phone size.
- The frame does not change between 0 and about 6.5 s: the card is completely static until the first swipe. With wording ruled out,
  the next variable to test is motion at frame 0.

## Change made tonight (engine `phd/engine/build.py`)
- New opt-in `"intro": "zoom"` in post.json: the card punches in from 112% to 100% over the first 0.9 s (top edge fixed so the hook
  banner stays fully visible), then everything is as before. Default (no `intro`) is unchanged. Tested: a copy of
  `phd/examples/2026-12-05-chemistry/` with zoom + positions-first rendered (24.8 s, audio present, frames at 0, 0.3, 0.6, 1, 5 s
  checked), and the example itself rebuilt unchanged (26.9 s, audio present, check_1s.png fine). Documented in AGENT.md.

## Do next (builds P1 and P2 for 12 Dec apply this)
- **Opening:** `"open": "positions"` on all 4 slots.
- **Motion A/B (new):** slots 1 and 3 set `"intro": "zoom"`; slots 2 and 4 leave it unset.
- **Banner:** all 4 slots set `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"` so motion is the only variable
  (on 11 Dec both banners scored the same).
- **Eligibility filter (new):** prefer positions open to international (non-EU) applicants. At most 1 of the 6 may be restricted to
  nationals, UK Home fee status or require a local language; never pick one that requires citizenship. Keep writing the restriction in
  `note`. If 6 such positions cannot be found, skip the slot rather than pad.
- **Caption first line (`hook`):** under 90 characters, lead with the first deadline. If the official ads show that at least 5 of 6
  accept international applicants, add "open to international applicants" (only then).
- **No trial reels, no carousels, no collaborators** (8 Dec: Instagram rejected collaborator "guruvarta").
- **First comment:** one short question, varied, e.g. "Which country would you move to for a PhD?" / "Masters done or still
  studying? One word." / "Which subfield should we cover next?" Never promise to find positions for anyone.
- **Field focus:** unchanged (no field differs in reach). Slot 1 favours ML, robotics and AI-for-science. Saturday slot 4 is
  Literature & Languages: skip it if 6 funded, open positions are not confirmed (it failed on 5 Dec).
- **If a build fails with "slide N overflows":** shorten `link_short` first, then the topic (2 lines max).
- Posting times unchanged (09:30-20:30 slots all reached 143-152 today).
