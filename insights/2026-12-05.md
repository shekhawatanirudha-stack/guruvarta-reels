# Insights 2026-12-05 (first reviewer run)

Followers: 4 (log had about 5 on 4 Dec, so -1). Needed: 9,996 in 20 days = about 500 a day.
Data: Windsor cache, pulled 22:45 IST; 5 Dec reels are only 1-17 hours old, so totals will still grow.

| Reel | Posted IST | Hook | Views | Reach | Likes | Com | Shr | Save | Avg watch | Skip <3 s |
|---|---|---|---|---|---|---|---|---|---|---|
| Monkey + 350 N rope (manual, short caption) | 4 Dec 23:27 | yes/no stakes "Will it break?" | 984 | 822 | 10 | 3* | 3 | 6 | 6.1 s | 76% |
| Parabola area 9/8 (manual) | 5 Dec 00:29 | statement | 289 | 252 | 5 | 0 | 0 | 1 | 4.6 s | 76% |
| C4H8O cyclic ethers (manual) | 5 Dec 01:01 | "most miss" | 239 | 214 | 2 | 0 | 0 | 1 | 2.7 s | 83% |
| Blood group O (Meta scheduled) | 09:01 | yes/no "Can child be O?" | 168 | 124 | 1 | 0 | 1 | 2 | 3.5 s | 77% |
| #10 Sugar 0.1 M, grams | 10:41 | plain recall number | 159 | 143 | 2 | 1* | 0 | 1 | 2.3 s | 87% |
| #11 10 identical + 21 distinct | 12:26 | how many ways | 155 | 130 | 2 | 1* | 0 | 1 | 4.1 s | 75% |
| #12 Thalassemia carriers | 14:12 | chance | 158 | 128 | 2 | 1* | 0 | 3 | 3.2 s | 78% |
| #6 Tower 20 to 80 m/s | 15:56 | how tall | 189 | 160 | 0 | 1* | 0 | 0 | 3.7 s | 71% |
| #7 Calcium Faradays | 17:41 | trap "Most students say 2" | 141 | 111 | 1 | 1* | 0 | 3 | 3.2 s | 78% |
| #8 Hexagon equilateral | 19:27 | chance | 96 | 65 | 1 | 1* | 0 | 1 | 3.4 s | 63% |
| #9 DNA length | 21:12 | surprising fact | 129 | 104 | 2 | 1* | 0 | 0 | 3.2 s | 71% |

*all comments are the account's own first comments; no viewer comments yet.

## What the numbers say
- The problem is the first 3 seconds: 63-87% of viewers skip before 3 s, average watch is 2.3-6 s on 38-41 s reels.
  Nobody reaches the answer or the follow card, so reel length, tips page and end card do not matter yet.
- Today's frames: for the first 2.3 s the screen is a static text card in the top 45% and an empty lined page
  below; nothing moves except the text pop-in. The animation (the strongest asset) is hidden under the card.
- The one reel that broke out (Monkey + rope, 984 views, 6x the median, 3 shares, 6 saves) had a physical
  yes/no stakes question and a one-line caption. The weakest (sugar grams) was a plain recall number:
  worst skip (87%) and shortest watch (2.3 s). One outlier is not proof, so it is tested below.
- Reach is entirely non-followers (4 followers), so trial reels add nothing now; collab with @guruvarta is the
  only lever that brings a new, warm audience.
- Hook subtitle said "answer in 60 seconds" on 39 s reels; fixed in engine/hook.py to "solve it before the pen does".
- Slot time: too little data (each slot has one reel, and older reels have had longer to collect views).

## Do next (builds A and B, from 6 Dec)
1. A/B hook length: odd slots (1, 3, 5, 7) call `hook_card(..., t_end=1.0)` so the animation is moving by
   1.2 s; even slots keep the default 2.3 s. Compare skip rate and average watch. (Evidence: 63-87% skip.)
2. Hook wording: at least 5 of 8 reels open with a yes/no or "which one" stakes question about something
   physical you can picture ("Will the rope break?", "Can their child be blood group O?", "Which bulb glows
   brighter?"). No plain "how many grams/how much" recall hooks. Choose PYQs that allow such a hook.
   Never invent statistics ("Most students say X" only if it is a well-known trap answer, no numbers).
3. Collab: put `"collaborators": ["guruvarta"]` on slots 1, 5 and 7 (the reels with the strongest stakes hook).
4. Trial reels: none for now (`trial` unset); revisit when followers pass 300.
5. A/B caption: slots 1, 2, 5, 6 use a short caption: hook line, blank line, "<Exam year> PYQ #N of 100.
   Answer in the video.", "Follow for #N+1 tomorrow.", then 4 hashtags (#JEE or #NEET, topic, #PYQ, #Guruvarta),
   plus the AI label. Slots 3, 4, 7, 8 keep the current longer caption.
6. Series: badge text "PYQ #N of 100" (continue from log/series.json next_number) and the same in the caption.
7. Every reel must state exam and year in the notebook header (5 Dec slot 8 showed "NEET . previous year
   question"); if the year cannot be verified, pick another question.
