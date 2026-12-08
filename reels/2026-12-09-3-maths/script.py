# ------------------------------------------------------------------ PYQ #27 maths: JEE Advanced 2016 Paper 1, debate team with a captain, at most one boy (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2016  .  Paper 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A debate club has 6 girls and 4 boys. A team of 4", 150, 40, INKB, "K", 8, {"hl": ["6 girls", "4 boys"]}),
    (0.0, "with a captain (one of the 4) is chosen, with at most", 150, 40, INKB, "K", 0, {"hl": ["captain", "at most"]}),
    (0.0, "one boy. Number of ways?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 380    (b) 320    (c) 260    (d) 95", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  count the teams", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("0 boys:  ", PURPLE), ("⁶C₄ = 15", PURPLE), ("     1 boy:  ", BLUE), ("⁴C₁ × ⁶C₃ = 80", BLUE)], 230, 44,
     INKB, "Kb", 0, {"id": "c"}),
    (0.2, [("teams  =  15 + 80  =  ", INKB), ("95", ORANGE)], 230, 46, INKB, "Kb", 0, {"id": "teams"}),
    (0.2, "why? 95 is the trap: no captain chosen yet!", 170, 46, RED, "C", 0, {"id": "why1"}),
    (0.6, "Step 2:  pick the captain: 4 ways", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.4, "95 × 4  =  380", 230, 56, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (a) 380", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for selection questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  \"At most one\": split into 0 and 1, then add.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  A captain or leader is one more choice: × 4.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  The option that forgets a step is always there.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #28, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
