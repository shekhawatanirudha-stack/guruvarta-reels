# ------------------------------------------------------------------ PYQ #24 biology: NEST 2026, oxygen use of two spherical cells (10 and 20 µm)
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2026  .  Biology", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Two spherical unicellular organisms X and Y", 150, 40, INKB, "K", 8, {}),
    (0.0, "have the same cytoplasm and metabolic pathways,", 150, 40, INKB, "K", 0, {"hl": ["same"]}),
    (0.0, "in the same nutrient-rich aerobic medium. Their", 150, 40, INKB, "K", 0, {}),
    (0.0, "diameters are 10 and 20 µm. With nutrients not", 150, 40, INKB, "K", 0, {"hl": ["10 and 20 µm"]}),
    (0.0, "limiting, total O₂ used per cell per hour, Y : X = ?", 150, 40, INKB, "K", 0, {}),
    (0.0, "(A) 8 : 1     (B) 1 : 2     (C) 2 : 1     (D) 4 : 1", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  what burns the oxygen?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, "every bit of cytoplasm, at the same rate", 230, 42, INKB, "K", 0, {"id": "cyto", "hl": ["same rate"]}),
    (0.2, "so total O₂ use  ∝  volume of the cell", 230, 44, INKB, "Kb", 0, {"id": "prop"}),
    (1.0, "Step 2:  volume of a sphere  ∝  d³", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("V(Y)", RED), (" / ", INKB), ("V(X)", BLUE), ("  =  (20/10)³  =  2³  =  ", INKB), ("8", RED)], 230,
     48, INKB, "Kb", 0, {"id": "vol"}),
    (0.2, "why not 4? surface grows 4x, but the question says", 170, 44, RED, "C", 0, {"id": "why1"}),
    (0.0, "nutrients are not limiting: the trap option (D).", 170, 44, RED, "C", 0, {"id": "why2"}),
    (0.3, "double the width = 8 times the living stuff!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "Y : X  =  8 : 1", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (A) 8 : 1", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for cell size questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Volume ∝ d³, surface ∝ d².", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Double d: surface x4, volume x8.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Total metabolism follows volume.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Supply follows surface: S/V falls as d grows.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  That is why cells stay small or divide.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Read 'not limiting': it decides the answer.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #25, physics  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
