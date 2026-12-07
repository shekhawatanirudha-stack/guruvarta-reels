# ------------------------------------------------------------------ PYQ #19 maths: JEE Main 2018 (8 April), bag with bonus balls
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2018  .  8 April (offline)", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A bag has 4 red and 6 black balls. One ball is", 150, 40, INKB, "K", 8, {"hl": ["4 red", "6 black"]}),
    (0.0, "drawn, its colour noted, and it goes back with 2", 150, 40, INKB, "K", 0, {}),
    (0.0, "more balls of that colour. Now P(next ball red) = ?", 150, 40, INKB, "K", 0, {"hl": ["P(next ball red)"]}),
    (0.0, "(1) 3/4      (2) 3/10      (3) 2/5      (4) 1/5", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  two ways the first draw can go", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("red first: ", RED), ("4/10 = 2/5", RED), ("   bag becomes 6 R, 6 B", INKB)], 230, 42, INKB, "K", 0,
     {"id": "r1"}),
    (0.6, [("black first: ", BLACK), ("6/10 = 3/5", BLACK), ("   bag becomes 4 R, 8 B", INKB)], 230, 42, INKB, "K", 0,
     {"id": "b1"}),
    (1.0, "Step 2:  add both paths (total probability)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.3, [("P(R) = ", INKB), ("2/5 × 6/12", RED), ("  +  ", INKB), ("3/5 × 4/12", PURPLE)], 230, 48, INKB, "Kb", 0,
     {"id": "sum"}),
    (0.5, [("      = ", INKB), ("1/5", RED), ("  +  ", INKB), ("1/5", PURPLE), ("  =  ", INKB), ("2/5", GREEN)], 230, 48,
     INKB, "Kb", 0, {"id": "eq2"}),
    (0.3, "why? the bonus balls help whichever colour came out,", 170, 46, RED, "C", 0, {"id": "why"}),
    (0.0, "and the two effects cancel exactly.", 170, 46, RED, "C", 0, {}),
    (0.6, "P(red) = 2/5, same as at the start!", 230, 50, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (3) 2/5", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for two-stage draws", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Split on the first draw: draw a tree.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Multiply along a branch, add across branches.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Update the bag after every draw.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Polya's urn: adding same-colour balls keeps", 120, 40, BLUE, "Kb", 8, {}),
    (0.0, "     the next-draw chance equal to the start.", 120, 40, BLUE, "Kb", 0, {}),
    (0.3, "5.  Check: P(red) + P(black) must be 1.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Spot a symmetry and skip the algebra.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #20, biology  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = True
