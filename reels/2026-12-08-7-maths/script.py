# ------------------------------------------------------------------ PYQ #23 maths: JEE Advanced 2013 P1, four solvers, at least one succeeds
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2013  .  Paper 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Four persons independently solve a certain", 150, 40, INKB, "K", 8, {"hl": ["independently"]}),
    (0.0, "problem correctly with probabilities 1/2, 3/4,", 150, 40, INKB, "K", 0, {"hl": ["1/2, 3/4,"]}),
    (0.0, "1/4, 1/8. The probability that the problem is", 150, 40, INKB, "K", 0, {"hl": ["1/4, 1/8"]}),
    (0.0, "solved correctly by at least one of them is", 150, 40, INKB, "K", 0, {"hl": ["at least one"]}),
    (0.0, "(A) 235/256   (B) 21/256   (C) 3/256   (D) 253/256", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  flip it", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("P(at least one)  =  1  -  ", INKB), ("P(all four fail)", RED)], 230, 46, INKB, "Kb", 0, {"id": "flip"}),
    (0.2, "why? 'at least one' has 15 cases; 'all fail' has 1.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  each one fails", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1/2", BLUE), ("     1/4", PURPLE), ("     3/4", ORANGE), ("     7/8", TEAL)], 230, 46, INKB, "Kb", 0,
     {"id": "fails"}),
    (0.2, [("all fail  =  (1·1·3·7) / (2·4·4·8)  =  ", INKB), ("21/256", RED)], 230, 44, INKB, "K", 0,
     {"id": "allf"}),
    (0.3, "independent events: just multiply!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (1.0, "Step 3:  1 - 21/256", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.6, "= 235/256,  about 92% solved", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (A) 235/256", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'at least one' questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  At least one = 1 - none.", 120, 40, RED, "Kb", 18, {}),
    (0.3, "2.  Independent: multiply the probabilities.", 120, 40, INKB, "Kb", 8, {}),
    (0.3, "3.  Fail = 1 - success, for each person.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Check: answer + complement must be 1.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Option = the complement? It is the trap (B).", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Denominator 2·4·4·8 = 256: options match.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #24, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = True
