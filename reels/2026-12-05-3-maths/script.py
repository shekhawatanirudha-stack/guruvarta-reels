
# ------------------------------------------------------------------ PYQ #11 maths: JEE Main 2019 choosing 10 of 31 objects
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  12 April, Shift 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. 31 objects: 10 are identical, 21 are distinct.", 150, 40, INKB, "K", 8, {"hl": ["10 are identical", "21 are distinct"]}),
    (0.0, "Number of ways to choose 10 objects?", 150, 40, INKB, "K", 0, {}),
    (0.0, "options:   2²⁰ - 1     2²¹     2²⁰     2²⁰ + 1", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  r distinct + the rest identical", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, "identical ones can be picked in only 1 way", 170, 46, RED, "C", 0, {}),
    (0.3, [("ways", GREEN), ("  =  ", INKB), ("²¹C₀ + ²¹C₁ + ... + ²¹C₁₀", BLUE)], 230, 46, INKB, "Kb", 0, {"id": "sum"}),
    (1.0, "Step 2:  use symmetry  ²¹Cᵣ = ²¹C₂₁₋ᵣ", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "the 22 terms of row 21 split into two equal halves", 170, 46, PURPLE, "C", 0, {"id": "half"}),
    (0.2, "whole row = 2²¹", 230, 46, INKB, "K", 0, {"id": "row"}),
    (0.2, "one half = 2²¹ / 2", 230, 46, INKB, "K", 0, {"id": "one"}),
    (0.6, "ways = 2²⁰", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  2²⁰", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for selection questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Identical items: only HOW MANY matters, 1 way.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Split by cases, then add the cases.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  nC0 + nC1 + ... + nCn = 2ⁿ.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  nCr = nC(n-r): Pascal's row is symmetric.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  n odd: each half of the row is 2ⁿ⁻¹.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Options with 2ⁿ ± 1 test the edge cases.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #12, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "m"
