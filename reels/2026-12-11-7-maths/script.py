# ------------------------------------------------------------------ PYQ #47 maths: JEE Advanced 2017 Paper 2, x + y + z = 10 in non-negative integers, P(z even) = 6/11
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2017  .  Paper 2", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Three randomly chosen non-negative integers x, y, z", 150, 40, INKB, "K", 8, {}),
    (0.0, "satisfy x + y + z = 10. The probability that z is even is:", 150, 40, INKB, "K", 0, {"hl": ["z is even"]}),
    (0.0, "(a) 36/55      (b) 6/11      (c) 1/2      (d) 5/11", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  count every split (stars and bars)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("10 stars", ORANGE), (" + ", INKB), ("2 bars", BLUE), ("  :  C(12, 2)  =  66", INKB)], 230, 46, INKB, "Kb", 0,
     {"id": "eq"}),
    (0.2, "why? every row of 10 stars and 2 bars is one split.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  fix z, then x + y = 10 − z", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("x + y = k", INKB), ("  has  ", INKB), ("k + 1", PURPLE), ("  ways, so  ", INKB), ("11 − z", PURPLE),
           ("  ways", INKB)], 230, 42, INKB, "K", 0, {"id": "ways"}),
    (0.2, [("z even:  ", GREEN), ("11 + 9 + 7 + 5 + 3 + 1  =  36", GREEN)], 230, 44, INKB, "Kb", 0, {"id": "ev"}),
    (0.2, "z odd:  10 + 8 + 6 + 4 + 2  =  30", 230, 40, MUT, "K", 0, {"id": "od"}),
    (0.6, "P  =  36/66  =  6/11", 230, 56, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (b) 6/11", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'x + y + z = N' questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  n non-negative parts, sum N:  C(N + n − 1, n − 1).", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  x + y = k has exactly k + 1 solutions.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "3.  Fix one variable, count the rest, then add.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "4.  Small z leaves more room for x and y.", 120, 40, ORANGE, "Kb", 8, {}),
    (0.3, "5.  Trap: 1/2. Even and odd z are not equally likely.", 120, 40, RED, "Kb", 8, {"box": RED}),
]
NEXT_TXT = "Next:  PYQ #48, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
