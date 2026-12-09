# ------------------------------------------------------------------ PYQ #35 maths: NEST 2026 Mathematics Q13, lift with 10 people and 15 floors, all on different floors (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2026  .  Mathematics", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A lift starts at the ground floor with 10 people and", 150, 40, INKB, "K", 8, {"hl": ["10 people"]}),
    (0.0, "stops at every floor up to the 15th. No one gets in.", 150, 40, INKB, "K", 0, {"hl": ["15th"]}),
    (0.0, "P(at most one person gets off at each floor) = ?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(A) 15!/(5! 15¹⁰)  (B) 10!/15¹⁰  (C) 15!/10¹⁵  (D) 15!/(5! 10¹⁵)", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  all ways to get off", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("each person picks 1 of 15 floors:  ", INKB), ("15¹⁰", BLUE)], 230, 44, INKB, "Kb", 0, {"id": "all"}),
    (0.6, "Step 2:  everyone on a different floor", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("15 × 14 × 13 × ... × 6  =  ", INKB), ("15!/5!", PURPLE)], 230, 44, INKB, "Kb", 0, {"id": "fav"}),
    (0.2, "why? each floor taken leaves one fewer.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (0.4, "P = 15! / (5! × 15¹⁰)  ≈  2%", 230, 52, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (A)", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'all different' questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Each person picks freely: total = floors^people.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  All different: n!/(n − r)!, here 15!/5!.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Like the birthday problem: clashes are likely.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #36, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
