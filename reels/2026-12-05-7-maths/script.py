
# ------------------------------------------------------------------ PYQ #8 maths: JEE Main 2019 hexagon probability
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  12 April", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Three vertices of a regular hexagon are chosen", 150, 40, INKB, "K", 8, {}),
    (0.0, "at random. Probability that they form an", 150, 40, INKB, "K", 0, {}),
    (0.0, "equilateral triangle?", 150, 40, INKB, "K", 0, {"hl": ["equilateral"]}),
    (0.0, "options:    1/2     1/5     1/10     3/10", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  count ALL triangles", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("6C3", BLUE), ("  =  ", INKB), ("(6 × 5 × 4) / 6", INKB), ("  =  ", INKB), ("20", BLUE)], 230, 48, INKB, "Kb", 0, {"id": "tot20"}),
    (0.2, "any 3 of 6 corners make a triangle", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  count the equilateral ones", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "skip one corner each time:", 230, 46, INKB, "K", 0, {"id": "skip"}),
    (0.2, [("A C E", GREEN), ("   and   ", INKB), ("B D F", PURPLE)], 260, 48, INKB, "Kb", 0, {"id": "two"}),
    (0.3, "only 2 out of 20!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "P = 2 / 20 = 1/10", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  1/10", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for polygon counting", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Triangles from n points (no 3 in a line) = nC3.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Diagonals of an n-gon = nC2 - n.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Equilateral in a regular n-gon: n/3 (if 3 | n).", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  Right triangles in a regular 2m-gon: use diameters.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Draw it! Small cases beat long formulas.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  P = favourable / total, then simplify.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #9, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "m"
