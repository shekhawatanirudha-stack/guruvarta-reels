# ------------------------------------------------------------------ PYQ #21 physics: NEET 2019 (5 May), weight half way down to Earth's centre
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2019  .  5 May", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A body weighs 200 N on the surface of the", 150, 40, INKB, "K", 8, {"hl": ["200 N"]}),
    (0.0, "earth. How much will it weigh half way down", 150, 40, INKB, "K", 0, {"hl": ["half way down"]}),
    (0.0, "to the centre of the earth?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 250 N    (b) 100 N    (c) 150 N    (d) 200 N", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  who pulls you inside the earth?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, "only the ball of earth BELOW your depth", 230, 42, INKB, "K", 0, {"id": "ball", "hl": ["BELOW"]}),
    (0.2, "why? the shell above pulls equally every way: net 0.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  g at depth d", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.3, [("g(d)", BLUE), ("  =  g (1 - ", INKB), ("d", ORANGE), ("/R)", INKB)], 230, 50, INKB, "Kb", 0,
     {"id": "eq"}),
    (0.2, [("half way:  ", INKB), ("d = R/2", ORANGE), ("   so   g(d)", BLUE), ("  =  g/2", RED)], 230, 44,
     INKB, "K", 0, {"id": "half"}),
    (0.3, "g falls in a straight line to zero at the centre!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (1.0, "Step 3:  weight = m g", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.2, [("W  =  200 N  ×  ½  =  ", INKB), ("100 N", RED)], 230, 46, INKB, "K", 0, {"id": "w"}),
    (0.6, "lighter, not heavier!", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (b) 100 N", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for g with height and depth", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Depth:  g(d) = g (1 - d/R), a straight line.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Centre of the earth:  g = 0, you weigh nothing.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Height:  g(h) = g R² / (R + h)², falls as 1/r².", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Small h only:  g(h) ≈ g (1 - 2h/R).", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Mass never changes; only the weight does.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  g is largest at the surface itself.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #22, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = True
