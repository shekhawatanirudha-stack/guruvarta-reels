# guruvarta_phd insights, 14 Dec 2026 (reviewer, 23:20 IST)

## Followers
- **7,914** today (Windsor followers_count, fresh pull). Last log 7,690 on 11 Dec: **+224 in 3 days** (about 75 a day). No reviewer log on 12-13 Dec.
- Gross new followers (Instagram, 1 day): 11 Dec 88, **12 Dec 114**, 13 Dec 44, 14 Dec 0 so far (day incomplete).
- Account reach: 11 Dec 8,327, 12 Dec 9,963, 13 Dec 3,854, 14 Dec 1,430 so far.
- Target 10,000 by 25 Dec: 2,086 to go in 11 days = **190 a day** (165 on 11 Dec). At the 3-day pace (75 a day) the account ends near 8,700.

## What moved followers: the owner's own reels, not the automated ones
| Reel (owner, posted manually) | Posted | Views | Reach | Comments | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|
| "Paid 2027 Summer Internships: Portals & Info for Bachelor's & Master's Students" | 12 Dec | **15,589** | 12,312 | 240 | 263 | 517 | 8.4 s | 54% |
| "Best university scholarship portals for high school and Bachelor's students" | 13 Dec | 2,373 | 1,917 | 9 | 21 | 21 | 4.9 s | 66% |
| "Application and scholarship portal for school and bachelors students" | 12 Dec | 1,979 | 1,709 | 25 | 13 | 20 | 5.5 s | 63% |
| "2 Research Papers That Helped Me Write My PhD Thesis at 25" (lifetime) | 8 Dec | 76,548 | 59,319 | 1,909 | 1,603 | 4,136 | 12.3 s | 40% |
| "The best email any PhD student can receive" (lifetime) | 8 Dec | 10,802 | 7,829 | 38 | 53 | 164 | 8.0 s | 40% |

The two biggest follow days (8 Dec 356, 12 Dec 114) are the days of the papers reel and the internships reel. Both are
"useful resource list" reels from the owner, with a person on screen, aimed at students before or around the PhD.

## Automated position reels
| Date | Slot | Field | Zoom intro | Views | Reach | Likes | Shares | Saves | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 Dec | 4 | Physics (about 3.5 h old) | no | 246 | 183 | 0 | 0 | 1 | 3.1 s | 82% |
| 11 Dec | 1 | AI & CS (lifetime) | no | 254 | 218 | 1 | 0 | 2 | 2.5 s | 87% |
| 11 Dec | 2 | Biology | no | 277 | 216 | 0 | 0 | 3 | 2.9 s | 88% |
| 11 Dec | 3 | Chemistry | no | 293 | 240 | 1 | 0 | 2 | 2.8 s | 84% |
| 11 Dec | 4 | Psych & Neuro | no | **329** | **263** | 1 | 1 | 3 | **3.55 s** | **77%** |

- 12 Dec slots 1-2 were built but never posted; 12 Dec slots 3-4, all of 13 Dec and 14 Dec slots 1-2 were never built; 14 Dec slot 3
  (chemistry) was built but not posted. Scheduled-task history shows "usage limit reached" for build P1 on 14 Dec (00:57 IST) and the
  17:25 posting run today. Only 1 of the last 12 planned reels went out.
- Therefore the zoom-intro A/B planned for 12 Dec has **no data yet** (both zoom videos are unposted).
- 11 Dec banner A/B at lifetime: question banner (slots 1, 3) 2.5-2.8 s, skip 84-87%; deadline banner (slots 2, 4) 2.9-3.55 s,
  skip 77-88%. Two reels per arm: not a conclusion.
- Over 8 days, position reels sit at 98-329 views and 77-98% early skip; owner reels sit at 1,250-76,548 views and 40-66% skip.
- Reused programme-wide calls: ISTA graduate school (5 Dec, 8 Dec, 14 Dec) and IMPRS Cellular Biophysics (9 Dec, 14 Dec) were posted
  again under a different field. Not wrong (both still open), but repeats within 30 days.

## Video check (frames at 0.1, 1, 5, 10, 22 s of both 14 Dec reels)
- Both 24.8 s, positions first, AAC audio present. Banner, card and safe zones fine; titles, flags, salary chips readable at phone size.
- Physics (no zoom): frames 0.1, 1 and 5 s are identical; the first change comes at the swipe. Chemistry (zoom): 0.1 s frame shows the
  card enlarged, 1 s settled; works as intended.
- No engine change tonight: the last change (zoom) has not been measured, and new complexity raises the risk of failed runs while the
  usage limit is already stopping runs.

## Conclusion
- The automated reels do not drive follows; the owner's resource-list reels do. 190 a day needs at least one owner reel a day in the
  internships / scholarship-portal / papers style until 25 Dec. The automation should cost less and fail less, so it stops eating the
  usage that also runs the posts.

## Do next (builds P1 and P2 for 15 Dec apply this)
- **Reuse, do not rebuild (saves usage, avoids failed runs):**
  - Slot 1 (AI & CS): reuse the unposted 12 Dec video `phd/videos/2026-12-12-1-ai_cs.mp4` and its caption from
    `phd/posts/2026-12-12-1/caption.txt`. First open the 6 official links; if any is closed or under 3 days from 15 Dec, build a fresh
    slot 1 instead. Do not log the positions again.
  - Slot 3 (Chemistry): reuse the unposted 14 Dec video `phd/videos/2026-12-14-3-chemistry.mp4` with its caption, same check
    (first deadline Uppsala 23 Dec, fine).
  - Slot 2 (Biology) and slot 4 (Tuesday = Mathematics): build new.
- **Opening:** `"open": "positions"` on the new builds.
- **Zoom A/B (rerun, never measured):** the reused slots 1 and 3 already have zoom; new slots 2 and 4 leave `intro` unset.
- **Banner:** new builds keep `"hook_top": "Want a *paid PhD in Europe*? These 6 are open now"` so zoom is the only video variable.
- **Trial reel test (new):** slot 4 (maths) gets `"trial": true` to measure non-follower distribution. Compare its reach with slot 2.
- **Eligibility filter:** unchanged: at most 1 of 6 restricted to nationals / Home fees / local language; never citizenship-only.
- **No repeats of programme-wide calls:** treat a URL already in `log/phd_used_positions.json` in the last 30 days as used in every
  field (ISTA, IMPRS Cellular Biophysics, Tampere, Sussex Neuroscience are used).
- **Caption first line:** under 90 characters, lead with the first deadline; add "open to international applicants" only if the
  official ads show at least 5 of 6 accept them.
- **First comment:** one short question, varied, e.g. "Pure or applied maths? One word." / "Which country is your first choice?"
  Never promise to find or send anything (comment replies are off).
- **No carousels, no collaborators** (Instagram rejected collaborator "guruvarta" on 8 Dec).
- **If a build fails with "slide N overflows":** shorten `link_short` first, then the topic (2 lines max).
- Posting times unchanged.
