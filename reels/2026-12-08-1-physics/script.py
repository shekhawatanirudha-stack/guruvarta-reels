# ------------------------------------------------------------------ PYQ #17 physics: JEE Advanced 2017 P2, escape the Sun-Earth system
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2017  .  Paper 2", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A rocket is fired from Earth straight away from", 150, 40, INKB, "K", 8, {}),
    (0.0, "the Sun. Sun = 3×10⁵ Earth masses, at 2.5×10⁴", 150, 40, INKB, "K", 0, {"hl": ["3×10⁵", "2.5×10⁴"]}),
    (0.0, "Earth radii. vₑ = 11.2 km/s. Least speed to leave", 150, 40, INKB, "K", 0, {"hl": ["11.2 km/s"]}),
    (0.0, "the Sun-Earth system?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 22    (b) 42    (c) 62    (d) 72   km/s", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  climb out of TWO wells", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("½ v²", RED), ("  =  ", INKB), ("GMₑ/Rₑ", BLUE), ("  +  ", INKB), ("GMₛ/r", ORANGE)], 230, 50, INKB, "Kb", 0,
     {"id": "eq"}),
    (0.2, "why? 11.2 km/s frees you from Earth, not the Sun.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  how deep is the Sun's well here?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("GMₛ/r  =  (3×10⁵ / 2.5×10⁴) GMₑ/Rₑ  =  ", INKB), ("12", ORANGE), (" GMₑ/Rₑ", INKB)], 230, 42, INKB, "K", 0,
     {"id": "ratio"}),
    (0.3, "far away, but so heavy: 12 times deeper than Earth's!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (1.0, "Step 3:  add the wells", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.2, [("v²  =  vₑ² (1 + 12)  =  ", INKB), ("13 vₑ²", RED)], 230, 46, INKB, "K", 0, {"id": "sum"}),
    (0.2, [("v  =  11.2 × √13  ≈  ", INKB), ("40.4 km/s", RED)], 230, 46, INKB, "K", 0, {"id": "v"}),
    (0.6, "closest option:  42 km/s", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (b) 42 km/s", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for escape-speed questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Escape = total energy ≥ 0 at infinity.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Energies ADD, speeds do not: add the v² terms.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Well depth = GM/r: mass on top, distance below.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  vₑ = √(2GM/R) = 11.2 km/s for Earth.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Options far apart? Round, then pick the nearest.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Ignore spin and orbit unless the question asks.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #18, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = True
