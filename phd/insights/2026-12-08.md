# guruvarta_phd insights, 8 Dec 2026 (reviewer, 23:30 IST)

## Status: no data tonight
- The Windsor.ai Instagram token for guruvarta_phd was invalidated (password change or security reset) at
  about 20:25 IST. Every read tonight failed ("session has been invalidated", then "account not available").
  No follower count, no reel metrics, no comments. The owner was alerted and must reconnect.
- Followers: last known **7,155** (7 Dec). Target 10,000 by 25 Dec: 2,845 to go in 17 days = **168 a day**.

## What happened today (from the queue)
| Slot | Field | Format / hook | Result |
|---|---|---|---|
| 1 09:30 | AI & CS | reel, salary banner "Paid €3,204–4,051/month" | posted 09:27 |
| 2 13:30 | Biology | carousel, collab @guruvarta | posted 13:27 **without** collab: Instagram rejected 'guruvarta' ("no access to that user") |
| 3 17:30 | Chemistry | (planned salary banner, trial) | **skipped**: only 5 verified open funded positions |
| 4 20:30 | Mathematics | reel, deadline banner | **not posted**: token invalidated |

So the salary-vs-deadline A/B has only one arm live (slot 1), and the trial and carousel tests have no numbers yet.

## Video check (frames at 1, 5, 10, 22 s of today's reels)
- Hook banner and card are on screen from frame 0; positions appear at 2.6 s as planned. Safe zones clear.
- Phone readability is the weak spot: on the position slides the topic line, salary chip and link chip render
  at about 16-17 px on a 1080 px frame, too small to read on a phone without pausing. The institution names
  are fine. A larger-text card layout is the next video change to test, but not tonight: the 7 Dec
  change (2 s opening) has no data yet, and two changes at once could not be told apart.
- No engine change tonight.

## Do next (builds P1 and P2 for 9 Dec apply this)
- **Nothing posts until the owner reconnects Windsor.** Build as usual anyway; posting runs will post once the
  token works.
- **Repeat the 8 Dec tests, since they produced no data:**
  - Slot 1 (AI & CS) and slot 3 (chemistry): `hook_top` = the best pay figure in the reel, copied exactly as
    the ad states it (max 60 chars). If no position states an amount, leave it unset.
  - Slot 4 (Wednesday, Engineering): leave `hook_top` unset (deadline banner) as the comparison arm.
  - Slot 3 keeps `"trial": true`; no other trial.
  - Slot 2 (biology): carousel again (`"format": "carousel"`, all 5 images, keep `video` as fallback). Keep
    `"collaborators": ["guruvarta"]` only if the 8 Dec note's collab error has been fixed by the owner;
    otherwise omit `collaborators` (the carousel itself is still a format test against the reels).
- **Chemistry slot 3**: if 6 verified positions are not found, widen within the rules: computational,
  materials, polymer, analytical and electro-chemistry, Nordic portals (Varbi via the university page), German
  and Swiss university job pages. Never pad.
- **Engineering slot 4 fallback**: if 6 verified engineering positions are not found, re-queue the unposted
  8 Dec mathematics reel (`phd/videos/2026-12-08-4-maths.mp4`, same caption and first comment) as slot 4, only
  if every position in it still has a deadline at least 3 days after 9 Dec (its first is 7 Jan).
- **Caption first line**: under 90 characters, lead with the pay figure or the first deadline.
- **First comment**: tag prompts, varied per slot ("Tag a friend applying for a PhD this winter."). Never promise to
  find positions.
- **Field focus**: unchanged. AI & CS reached most on 5 and 7 Dec; favour ML, robotics, AI-for-science.
- Posting times unchanged.
