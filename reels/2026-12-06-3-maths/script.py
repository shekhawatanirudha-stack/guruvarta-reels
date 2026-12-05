# ------------------------------------------------------------------ PYQ #15 maths: JEE Advanced 2016 two plants, Bayes
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2016", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Plant T1 makes 20% of a factory's computers and", 150, 40, INKB, "K", 8, {"hl": ["20%"]}),
    (0.0, "T2 makes 80%. 7% of all computers are defective, and", 150, 40, INKB, "K", 0, {"hl": ["80%", "7%"]}),
    (0.0, "P(defective | T1) = 10 × P(defective | T2).", 150, 40, INKB, "K", 0, {}),
    (0.0, "A random computer is NOT defective. P(it is from T2)?", 150, 40, INKB, "K", 0, {"hl": ["NOT defective"]}),
    (0.0, "options:    36/73     47/79     78/93     75/83", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  find the two defect rates", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("P(D | T2) = ", INKB), ("p", BLUE), (",   P(D | T1) = ", INKB), ("10p", RED)], 230, 44, INKB, "K", 0, {"id": "p"}),
    (0.2, [("0.2 × ", INKB), ("10p", RED), ("  +  0.8 × ", INKB), ("p", BLUE), ("  =  0.07", INKB)], 230, 46, INKB, "K", 0, {"id": "eq"}),
    (0.2, [("2.8p = 0.07,   so   ", INKB), ("p = 0.025", BLUE)], 230, 46, INKB, "Kb", 0, {"id": "pv"}),
    (1.0, "Step 2:  imagine 1000 computers", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("T1:", RED), ("  200 made,  50 defective,  ", INKB), ("150 fine", GREEN)], 230, 44, INKB, "K", 0, {"id": "t1"}),
    (0.2, [("T2:", BLUE), ("  800 made,  20 defective,  ", INKB), ("780 fine", GREEN)], 230, 44, INKB, "K", 0, {"id": "t2"}),
    (0.2, "why? NOT defective means: look only at the fine ones.", 170, 46, RED, "C", 0, {"id": "why"}),
    (0.3, "fine:  150 + 780 = 930,  and 780 of them are from T2", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "P = 780 / 930 = 78/93", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  78/93", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for Bayes questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Turn % into counts: imagine 100 or 1000 items.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Total probability:  P(D) = sum of P(T) × P(D | T).", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  \"Given X\" shrinks the world to X only.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  P(T2 | not D) = P(T2) P(not D | T2) / P(not D).", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  P(not D | T) = 1 - P(D | T).", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Check: the answers for T1 and T2 add to 1.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #16, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
