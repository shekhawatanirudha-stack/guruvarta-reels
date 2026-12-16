# guruvarta_phd insights, 16 Dec 2026 (reviewer, 23:30 IST)

## Followers
- **7,982** today (Windsor followers_count, fresh pull). 15 Dec log 7,943: **+39**.
- Gross new followers (Instagram, 1 day): 12 Dec 114, 13 Dec 44, 14 Dec 38, **15 Dec 42** (final), 16 Dec 0 so far (day incomplete).
- Account reach: 13 Dec 3,854, 14 Dec 2,301, 15 Dec 1,980 (final), 16 Dec 1,133 so far.
- Target 10,000 by 25 Dec: 2,018 to go in 9 days = **225 a day** (206 yesterday). At the current 35-45 a day the account
  ends near 8,300-8,400.

## Today's position reels (all 4 posted; Windsor fresh pull about 23:20 IST, slot 4 about 3 h old)
| Slot | Field | Variant | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|
| 1 09:30 | AI & CS | spotlight (VU Amsterdam, 1 Mar) | 212 | 157 | 0 | 1 | 0 | 2.1 s | 88% |
| 2 13:30 | Biology | positions-first (control) | 205 | 155 | 0 | 0 | 1 | 2.8 s | 84% |
| 3 17:30 | Chemistry | spotlight (TU/e, 3 Jan) | 197 | 149 | 0 | 0 | 2 | 2.6 s | 86% |
| 4 20:30 | Engineering | positions-first (control) | 174 | 138 | 0 | 0 | 0 | 2.6 s | 84% |

- Comments: only our own first comment on each reel (read via Windsor; no replies made, replies are off). 0 genuine comments
  on 15 and 16 Dec position reels.
- **Spotlight A/B result:** spotlight 2.1-2.6 s / 86-88% skip vs control 2.6-2.8 s / 84%. No gain; slightly worse, within noise
  (2 reels each). Dropped.
- Six opening variants tested since 6 Dec (title slide, positions-first, 3 banner wordings, zoom, spotlight, trial): every one in the
  77-93% skip band, 117-343 views. The opening is not what limits these reels.
- **Fields over 7 days (lifetime):** Psych & Neuro 11 Dec 343 views / 3.5 s / 78%; Chemistry 10 Dec 330 / 3.5 s / 84%;
  Physics 14 Dec 328 / 3.4 s / 81%; Chemistry 11 Dec 309 / 2.8 s / 84%. Bottom: Maths trial 117 / 1.6 s / 93%; AI & CS 212-262,
  2.1-2.6 s, 87-92% (worst hold of the regular fields every day); Economics 10 Dec 237 / 2.1 s / 88%.

## Owner reels (lifetime) for comparison
- "Paid 2027 Summer Internships: Portals & Info" (12 Dec): 16,191 views, 12,773 reach, 244 comments, 270 shares, 531 saves, 10.3 s, 54% skip.
- "Best university scholarship portals..." (13 Dec): 2,507 views, 4.9 s, 66% skip. "Application and scholarship portal..." (12 Dec): 2,030 views, 5.5 s, 63%.
- No owner reel since 13 Dec. Every follow spike (8 Dec 356, 9 Dec 139, 11 Dec 88, 12 Dec 114) followed an owner reel.

## Video check (frames at 1, 5, 10, 22 s of all 4 videos)
- All with AAC audio; 28.4 s (spotlight) and 24.8 s (positions-first). Banner, cards, flags, salary chips and safe zones clean;
  no text cut off. Spotlight frame reads well on a phone but did not hold viewers better.
- Note: the AI spotlight showed a 1 March deadline (the default picks the first stated salary); a far deadline gives no urgency.

## Engine
- No engine change tonight. The data shows no opening variant beats another by a margin larger than noise, so another visual
  tweak is not justified. The spotlight option stays in the engine (opt-in) but is not used.

## Conclusion
- The automated reels hold 140-340 views and do not move follows; the gap (225 a day) can only be closed by reels like the
  owner's resource lists. Tomorrow the automation tests the one variable it has not tested: the field itself, moving two slots
  to the fields with the best hold this week.

## Do next (builds P1 and P2 for 17 Dec apply this)
- **Field test:** slot 1 (09:30) builds **Physics** (field_key `physics`) instead of AI & CS (AI & CS had the worst hold of the
  regular fields on every day this week). Slot 4 (Thursday) builds **Psychology & Neuroscience** (field_key `psychology`)
  instead of Economics. Slots 2 (Biology) and 3 (Chemistry) unchanged. Use the normal file names
  (`<date>-<slot>-<field_key>`). The 30-day no-repeat rule applies per position as usual.
- **Opening:** all 4 slots `"open": "positions"`, no `intro` (spotlight and zoom dropped; one variable at a time).
- **No trial reels, no carousels, no collaborators.**
- **Banner:** keep `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"`.
- **Subfields:** Physics: quantum, astrophysics, photonics. Psych & Neuro: cognitive neuroscience, brain imaging, clinical psych.
  Biology: neuroscience / immunology. Chemistry: catalysis, energy materials, medicinal.
- **Positions:** prefer ads that state an amount (monthly or yearly) and that accept international applicants; at most 1 of 6
  restricted to nationals / Home fees / local language; never citizenship-only. No programme-wide calls already used in 30 days.
- **Caption first line:** under 90 characters, lead with the first deadline.
- **First comment:** one short question, no promises (comment replies are off), e.g. "Which country is your first choice? One word."
  / "PhD next year or the year after?" None of the 8 questions on 15-16 Dec got an answer.
- **If a build fails with "slide N overflows":** shorten `link_short` first, then the topic (2 lines max).
- Posting times unchanged (09:30, 13:30, 17:30, 20:30 IST).
