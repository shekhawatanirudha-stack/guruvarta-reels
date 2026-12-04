
# ------------------------------------------------------------------ PYQ #6 physics: NEET 2020 ball from tower
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2020  .  13 September", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A ball is thrown vertically DOWN at 20 m/s from", 150, 40, INKB, "K", 8, {"hl": ["20 m/s"]}),
    (0.0, "the top of a tower and hits the ground at 80 m/s.", 150, 40, INKB, "K", 0, {"hl": ["80 m/s"]}),
    (0.0, "Height of the tower?  (g = 10 m/s²)", 150, 40, INKB, "K", 0, {}),
    (0.0, "options:    340 m     320 m     300 m     360 m", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  no time given? use the no-time equation", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("v²", GREEN), ("  =  ", INKB), ("u²", BLUE), ("  +  ", INKB), ("2gh", RED)], 230, 50, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why? we know u, v and g, but not the time t.", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  put in the numbers", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("80²", GREEN), ("  =  ", INKB), ("20²", BLUE), ("  +  ", INKB), ("2 × 10 × h", RED)], 230, 46, INKB, "K", 0, {"id": "num"}),
    (0.2, "6400 = 400 + 20h", 230, 46, INKB, "K", 0, {"id": "num2"}),
    (0.2, "20h = 6000", 230, 46, INKB, "K", 0, {"id": "num3"}),
    (0.3, "picture it: big square 80², small square 20²,", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.0, "the L-shape left over is 2gh.", 170, 46, PURPLE, "C", 0, {}),
    (0.6, "h = 300 m", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  300 m", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for motion under gravity", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  No time given?  Use  v² = u² + 2as.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Thrown DOWN: u and g point the same way.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Thrown UP from a tower: take u as negative.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  Dropped (u = 0):  h = v² / 2g.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Time, if asked:  t = (v - u) / g = 6 s here.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Check: units of v²/g are metres.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #7, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
