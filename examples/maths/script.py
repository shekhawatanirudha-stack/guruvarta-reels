
# ------------------------------------------------------------------ script (maths: JEE Main 2019, 11 Jan Shift 1)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  11 Jan, Shift 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Area bounded by the curve  x² = 4y", 150, 42, INKB, "K", 8, {"hl": ["x² = 4y"]}),
    (0.0, "and the straight line  x = 4y - 2  is ?", 150, 42, INKB, "K", 0, {"hl": ["x = 4y - 2"]}),
    (0.0, "options:    5/4      9/8      7/8      3/4", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  write both as  y = ...", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, "parabola:  y = x²/4", 230, 44, RED, "Kb", 0, {"id": "par"}),
    (0.3, "line:  y = (x + 2)/4", 230, 44, BLUE, "Kb", 0, {"id": "lin"}),
    (1.0, "Step 2:  where do they meet?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "x²/4 = (x + 2)/4   so   x² - x - 2 = 0", 150, 42, INKB, "K", 0, {"id": "meet"}),
    (0.2, "(x - 2)(x + 1) = 0   so   x = -1  and  x = 2", 150, 42, PURPLE, "Kb", 0, {"id": "roots"}),
    (0.3, "why? The region lives between these two crossings.", 170, 46, RED, "C", 0, {}),
    (1.2, "Step 3:  area = add up thin strips", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.2, "test x = 0:  line 1/2,  parabola 0,  so line is on top", 150, 40, INKB, "K", 0, {"id": "test"}),
    (0.3, "strip height = top - bottom = (x + 2 - x²)/4", 150, 42, GREEN, "Kb", 0, {"id": "strip"}),
    (0.3, "why? Each strip is height × dx. Add them all up.", 170, 46, RED, "C", 0, {"id": "why3"}),
    (0.6, "A = 1/4 [ x²/2 + 2x - x³/3 ]  from -1 to 2", 150, 42, INKB, "K", 0, {"id": "int"}),
    (0.2, "= 1/4 [ 10/3 - (-7/6) ] = 1/4 × 9/2", 150, 42, INKB, "K", 0, {"id": "calc"}),
    (0.3, "A = 9/8  square units", 150, 48, GREEN, "Kb", 10, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  9/8", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for area-between-curves questions", 120, 48, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Rewrite every curve as  y = f(x).", 120, 40, INKB, "K", 18, {}),
    (0.3, "2.  Solve f(x) = g(x): those x's are your limits.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Test one x in between to see which is on top.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "4.  Area = ∫ (top - bottom) dx, never negative.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Always sketch first: it catches sign mistakes.", 120, 40, INKB, "K", 8, {}),
    (0.3, "6.  Shortcut, parabola and line:  |a|(β - α)³ / 6", 120, 40, RED, "Kb", 8, {"hl": ["|a|(β - α)³ / 6"]}),
    (0.3, "     here  (1/4)(2 - (-1))³ / 6 = 27/24 = 9/8", 120, 40, GREEN, "Kb", 0, {"box": GREEN}),
]
NEXT_TXT = "Tomorrow:  a NEST physics PYQ  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "m"
