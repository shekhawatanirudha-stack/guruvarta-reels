# ------------------------------------------------------------------ PYQ #25 physics: NEST 2024 Session 1, lamp at the bottom of a 5 m pool
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2024  .  Session 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A powerful point light source lies at the bottom", 150, 40, INKB, "K", 8, {}),
    (0.0, "of a pool of water 5 m deep (n = 1.33). What area of", 150, 40, INKB, "K", 0, {"hl": ["5 m", "1.33"]}),
    (0.0, "the surface (in m²) looks lit when seen from above?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(A) 30    (B) 100    (C) 60    (D) 120", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  only rays inside angle C get out", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("sin C  =  1/n  =  1/1.33  ≈  ", INKB), ("0.75", ORANGE)], 230, 46, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why? steeper rays reflect back: total internal reflection.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  radius of the bright circle", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("cos C  ≈  0.66,   tan C  =  0.75/0.66  ≈  ", INKB), ("1.14", ORANGE)], 230, 42, INKB, "K", 0,
     {"id": "tan"}),
    (0.2, [("r  =  h tan C  =  5 × 1.14  ≈  ", INKB), ("5.7 m", BLUE)], 230, 46, INKB, "K", 0, {"id": "r"}),
    (0.3, "the light leaves through a round window!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (1.0, "Step 3:  area of that window", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.2, [("A  =  π r²  =  3.14 × 5.7²  ≈  ", INKB), ("102 m²", RED)], 230, 46, INKB, "K", 0, {"id": "area"}),
    (0.6, "lit area  ≈  100 m²", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (B) 100", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for light-under-water questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Light goes dense to rare: think critical angle.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  sin C = 1/n.  For water C ≈ 49°.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Lit circle: r = h tan C = h / √(n² − 1).", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "4.  Deeper lamp = bigger circle (r grows with h).", 120, 40, INKB, "K", 8, {}),
    (0.3, "5.  A fish sees the whole sky in the same cone.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Options far apart? Round, then pick the nearest.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #26, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
