# ------------------------------------------------------------------ PYQ #31 maths: JEE Main 2013 (offline), subsets of A x B with 3 or more elements (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2013  .  Offline", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A and B have 2 and 4 elements. The number of", 150, 40, INKB, "K", 8, {"hl": ["2 and 4 elements"]}),
    (0.0, "subsets of A × B having 3 or more elements is", 150, 40, INKB, "K", 0, {"hl": ["3 or more"]}),
    (0.0, "(a) 219    (b) 211    (c) 256    (d) 220", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  A × B has 2 × 4 = 8 pairs", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("all subsets  =  2⁸  =  ", INKB), ("256", BLUE)], 230, 46, INKB, "Kb", 0, {"id": "all"}),
    (0.6, "Step 2:  remove sizes 0, 1 and 2", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1", PURPLE), (" + ", INKB), ("8", ORANGE), (" + ", INKB), ("⁸C₂ = 28", RED), ("   =  37", INKB)], 230, 46,
     INKB, "Kb", 0, {"id": "rem"}),
    (0.2, "why? 220 is the trap: the empty set counts too!", 170, 46, RED, "C", 0, {"id": "why1"}),
    (0.4, "256 - 37  =  219", 230, 56, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (a) 219", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for counting subsets", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  n elements:  2ⁿ subsets, empty set included.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  \"At least k\":  total minus the small sizes.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  |A × B| = |A| × |B|, not |A| + |B|.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #32, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
