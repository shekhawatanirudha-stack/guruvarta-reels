# Insights 2026-12-07

Followers: 7 (5 Dec: 4, so +3 in 2 days, about 1.5 a day). Needed: 9,993 in 18 days = about 555 a day.
Data: Windsor cache, read 22:50 IST. Today's reels are 8-19 hours old; totals will still grow.
Nothing was posted on 6 Dec (every run hit the usage limit). 7 Dec: only slots 1-4 posted (the 6 Dec builds,
moved); slots 5-8 had no videos because build B never ran. The owner posted one reel by hand (notes).

## Today's reels (7 Dec)

| Reel | IST | Hook (A/B arm) | Caption | Views | Reach | Likes | Com | Shr | Save | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| #13 Bulbs 25 W/100 W on 440 V | 08:57 | which one blows (short card 1.0 s) | short | 142 | 113 | 1 | 1* | 0 | 2 | 3.6 s | 88% |
| #14 Hydrogen visible series | 10:42 | which one (default 2.3 s) | short | 180 | 136 | 2 | 1* | 1 | 3 | 3.6 s | 76% |
| #15 Bayes T1/T2 computers | 12:27 | which one (short card 1.0 s) | long | 172 | 135 | 0 | 1* | 0 | 0 | 3.0 s | 77% |
| #16 Lungs empty? (residual vol.) | 14:11 | yes/no about YOU (default 2.3 s) | long | 169 | 149 | 1 | 1* | 0 | 4 | 2.7 s | 83% |
| Owner's manual "free organic name reaction notes" | 17:30 | free notes offer | short | 265 | 241 | 5 | 2 | 4 | 1 | 3.2 s | 82% |

*own first comment only. The notes reel got the only genuine viewer comment ("Pdf", replied).

Earlier reels, updated totals: Monkey + rope 1,046 views (still the only breakout), parabola 326, DNA length 308
(3 shares, 4 saves), tower 271, cyclic ethers 268, blood group O 208, all other 5 Dec reels 152-165.

## What the numbers say
- Reach per automated reel is flat: 142-308 views whatever the subject, exam or hook. Followers convert at about
  1 per 500-1,000 views. At this rate 10K by 25 Dec cannot come from these reels alone; it needs either a much
  higher skip-through (the algorithm then pushes the reel further) or a bigger warm audience (owner levers below).
- The first 3 seconds are still the wall: 76-88% skip, average watch 2.7-3.6 s on 44 s reels. The answer
  (about 22 s) and the follow card are seen by almost nobody.
- A/B hook card length (1.0 s vs 2.3 s): short card skip 88% and 77% (mean 82.6%), default 76% and 83%
  (mean 79.4%). n=2 each, no sign the short card helps. Test ended.
- A/B caption length: short 142 and 180 views, long 172 and 169. No difference. Test ended; use short.
- "Which one" stakes hooks did not repeat the monkey result (all 142-180 views). The monkey reel differs in two
  ways the others do not: it was posted by hand with a 1-line caption, and it is a physical "will it break?"
  scene with a living thing in it. The best automated reels by skip rate are tower (68%), hexagon (68%) and
  DNA (71%, also the most shares and saves): short concrete numbers or "your body" surprises.
- The owner's free-notes reel got the most shares today (4) and the only real comment: a free resource offer
  pulls engagement. The automation cannot send DMs on request, so this stays an owner lever.
- Frames (today's 4 videos): for the first 3 s the top 45% shows the hook card or animation and the lower 55%
  of the screen is empty lined paper with two tiny lines being written. On a phone the first frame reads as
  "mostly blank page". Notebook text (34-40 px) is small on a phone; the panel text is fine.
  Safe zones: fine, nothing in the bottom 480 px or right 120 px.
- Collab with @guruvarta: was never applied. Windsor's create_video_post no longer accepts collaborators (the
  slot 1 posting run found this). Only create_image_post and create_carousel_post still take collaborators.

## Engine change made tonight (checked on a rendered still of reel #13)
`engine/hook.py` + `engine/ending.py`: new `hook_banner`. For the first 2.9 s the stakes line of the hook (the last
line passed to `hook_card`, e.g. "Which one blows?") is drawn very large (up to 104 px) in a framed box in the
empty notebook area (y 1075-1375), with "pause and pick before the pen does" under it; it fades out by 3.3 s,
before the notebook writing reaches that area. No change needed in reels; set `BIG_HOOK = False` in
`script.py` to switch it off.

## Do next (builds A and B, from 8 Dec)
1. A/B big hook banner: odd slots (1, 3, 5, 7) keep the new banner (default). Even slots (2, 4, 6, 8) put
   `BIG_HOOK = False` in script.py. Compare skip rate and average watch. (Evidence: 76-88% skip while 55% of the
   frame is blank paper.) Keep the stakes (last) hook line under 22 characters so it fits at full size.
2. All slots: `hook_card` with the default t_end (2.3 s). The 1.0 s card test showed no gain.
3. Hook style A/B: slots 1, 2, 5, 6 open with a "you / your body / your world" surprise (like "Your DNA is
   longer than you", "Breathe out hard: are your lungs empty?"); slots 3, 4, 7, 8 open with a concrete physical
   stakes choice (like "Will the rope break?"). Keep the stakes line short and concrete. No invented statistics.
4. Captions: short style for every slot (hook line, blank line, "<Exam year> PYQ #N of 100. Answer in the
   video.", "Follow for #N+1 next.", 4 hashtags, AI label). The long caption showed no advantage.
5. Collaborators: do not set `collaborators` on reels (the API drops it). Trial reels: still none (7 followers;
   all reach is non-followers already).
6. Volume: build all 8 slots. Reach per reel is flat at 150-300 views, so every missed slot is lost reach;
   6 Dec and 7 Dec slots 5-8 were lost to failed runs. If a run is short of time, build fewer reels well rather
   than none, and say so in the queue note.
7. Series: continue from log/series.json next_number (17). Every reel states exam and year in the header.
