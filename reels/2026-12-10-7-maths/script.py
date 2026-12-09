# ------------------------------------------------------------------ PYQ #39 maths: JEE Main 2019, 9 Jan Shift 1, two cards with replacement, P(at least one ace) (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  9 Jan Shift 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Two cards are drawn one by one, with replacement,", 150, 40, INKB, "K", 8, {"hl": ["with replacement"]}),
    (0.0, "from 52 cards. X = number of aces. P(X=1) + P(X=2) = ?", 150, 40, INKB, "K", 0, {"hl": ["aces"]}),
    (0.0, "(a) 24/169    (b) 52/169    (c) 49/169    (d) 25/169", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  each draw on its own", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("P(ace) = 4/52 = ", INKB), ("1/13", GREEN), ("    P(no ace) = ", INKB), ("12/13", RED)], 230, 46, INKB,
     "Kb", 0, {"id": "eq"}),
    (0.2, "why? card goes back, so the draws are independent.", 170, 44, RED, "C", 0, {"id": "why1"}),
    (0.6, "Step 2:  at least one ace = 1 - no ace at all", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1 - ", INKB), ("(12/13)²", RED), (" = 1 - 144/169 = ", INKB), ("25/169", GREEN)], 230, 46, INKB, "Kb", 0,
     {"id": "h"}),
    (0.4, "P(X ≥ 1) = 25/169", 230, 54, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (d) 25/169", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'at least one'", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  At least one = 1 - none. Always quicker.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  1/13 + 1/13 = 26/169 counts (ace, ace) twice.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  With replacement: multiply, the deck resets.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #40, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
