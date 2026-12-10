# ------------------------------------------------------------------ PYQ #43 maths: JEE Main 2019 (12 April, Shift 1), sliding 2 m ladder, rate of the foot
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  12 April, Shift 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A 2 m ladder leans against a vertical wall. Its top", 150, 40, INKB, "K", 8, {}),
    (0.0, "slides down the wall at 25 cm/s. How fast (cm/s) does", 150, 40, INKB, "K", 0, {"hl": ["25 cm/s"]}),
    (0.0, "its bottom slide away when the top is 1 m above ground?", 150, 40, INKB, "K", 0, {"hl": ["1 m"]}),
    (0.0, "(a) 25     (b) 25√3     (c) 25/3     (d) 25/√3", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  the ladder never changes length", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("x", ORANGE), ("²  +  ", INKB), ("y", BLUE), ("²  =  ", INKB), ("2", GREEN), ("²", GREEN)], 230, 48, INKB,
     "Kb", 0, {"id": "eq"}),
    (0.2, "why? wall, floor and ladder make a right triangle.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  differentiate with time", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("2", INKB), ("x", ORANGE), (" (dx/dt)  +  2", INKB), ("y", BLUE), (" (dy/dt)  =  0", INKB)], 230, 46, INKB, "K", 0,
     {"id": "d"}),
    (0.2, [("y = 1", BLUE), (",   ", INKB), ("x = √3", ORANGE), (",   dy/dt = −25", INKB)], 230, 46, INKB, "K", 0, {"id": "sub"}),
    (0.2, [("dx/dt  =  ", INKB), ("1 × 25 / √3", GREEN), ("  ≈ 14.4 cm/s", INKB)], 230, 46, INKB, "K", 0, {"id": "val"}),
    (0.3, "the foot moves SLOWER than the top here", 170, 46, PURPLE, "C", 0, {"id": "slow"}),
    (0.6, "dx/dt  =  25/√3 cm/s", 230, 54, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (d) 25/√3", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for related-rates questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Write the rule that never changes (here x² + y² = L²).", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Differentiate first, put numbers in after.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Falling height: dy/dt is negative.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "4.  dx/dt = −(y/x) dy/dt: low top = slow foot.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "5.  Check: at y = x both move at the same speed.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #44, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
