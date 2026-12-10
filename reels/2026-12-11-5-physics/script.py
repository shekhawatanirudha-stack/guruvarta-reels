# ------------------------------------------------------------------ PYQ #45 physics: JEE Advanced 2017 Paper 2, depth of a well from the splash time, fractional error
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2017  .  Paper 2", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A person finds the depth of a well by timing from", 150, 40, INKB, "K", 8, {}),
    (0.0, "dropping a stone to hearing the splash. Time error", 150, 40, INKB, "K", 0, {}),
    (0.0, "δT = 0.01 s, depth found L = 20 m. g = 10 m/s²,", 150, 40, INKB, "K", 0, {"hl": ["δT = 0.01 s", "L = 20 m"]}),
    (0.0, "sound speed 300 m/s. Then δL/L is closest to:", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 0.2%      (b) 1%      (c) 3%      (d) 5%", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  the time has two parts", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("T  =  ", INKB), ("√(2L/g)", BLUE), ("  +  ", INKB), ("L / v", ORANGE)], 230, 48, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, [("=  ", INKB), ("2 s", BLUE), ("  +  ", INKB), ("0.07 s", ORANGE), ("   (fall + sound up)", INKB)], 230, 44,
     INKB, "K", 0, {"id": "num"}),
    (0.2, "why? the splash still has to climb back up to you.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  small change in L, small change in T", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("δT  =  δL × (", INKB), ("1 / √(2gL)", BLUE), ("  +  ", INKB), ("1 / v", ORANGE), (")", INKB)], 230, 44, INKB,
     "Kb", 0, {"id": "dt"}),
    (0.2, [("0.01  =  δL × (", INKB), ("1/20", BLUE), (" + ", INKB), ("1/300", ORANGE), (")  =  δL × 16/300", INKB)], 230,
     42, INKB, "K", 0, {"id": "sub"}),
    (0.2, "δL = 3/16 m, about 19 cm", 230, 44, PURPLE, "Kb", 0, {"id": "dl"}),
    (0.6, "δL/L = 0.19/20 ≈ 0.94%", 230, 56, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (b) 1%", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for error questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Write the full formula first: T = fall + sound.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Differentiate: δT = (dT/dL) δL.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "3.  Put numbers in only at the end.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "4.  Sound is fast, but its 1/300 still counts.", 120, 40, ORANGE, "Kb", 8, {}),
    (0.3, "5.  Shortcut: fall time ∝ √L, so δL/L ≈ 2 δT/T.", 120, 40, RED, "Kb", 8, {"box": RED}),
]
NEXT_TXT = "Next:  PYQ #46, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
