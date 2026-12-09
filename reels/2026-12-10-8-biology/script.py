# ------------------------------------------------------------------ PYQ #40 biology: NEST 2025, 250 bacteria, 3 h, 1:1000 dilution, 102 colonies, doubling time (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2025", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. 250 bacteria grow fast for 3 h. Then 0.01 mL of", 150, 40, INKB, "K", 8, {"hl": ["3 h"]}),
    (0.0, "culture goes into 9.99 mL diluent; 0.1 mL of this", 150, 40, INKB, "K", 0, {}),
    (0.0, "gives 102 colonies on a plate. Doubling time?", 150, 40, INKB, "K", 0, {"hl": ["102 colonies"]}),
    (0.0, "(a) 15 min   (b) 10 min   (c) 20 min   (d) 40 min", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  cells per mL after 3 h", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("102 / 0.1 mL", BLUE), (" × ", INKB), ("1000", PURPLE), (" = 1.02 × 10⁶", INKB)], 230, 46, INKB, "Kb", 0,
     {"id": "eq"}),
    (0.2, "why ×1000? 0.01 mL into 10 mL is a 1 : 1000 dilution.", 170, 44, RED, "C", 0, {"id": "why1"}),
    (0.6, "Step 2:  count the doublings", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1.02 × 10⁶ / 250 ≈ ", INKB), ("4096 = 2¹²", GREEN), ("   so 180 / 12", INKB)], 230, 46, INKB, "Kb", 0,
     {"id": "h"}),
    (0.4, "doubling time = 15 min", 230, 54, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (a) 15 minutes", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for bacterial growth questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Undo the dilution first: colonies / volume × dilution.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Fold growth = final / initial. Find n in 2ⁿ.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Doubling time = total time / n.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #41, physics  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
