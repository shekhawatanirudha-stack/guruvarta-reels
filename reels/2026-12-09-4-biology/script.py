# ------------------------------------------------------------------ PYQ #28 biology: NEST 2025, malaria: infective form X (sporozoite) and fever toxin Y (haemozoin), short format
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2025", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Plasmodium is stored in the mosquito's salivary", 150, 40, INKB, "K", 8, {"hl": ["salivary"]}),
    (0.0, "gland as form X. Infected red cells later burst and", 150, 40, INKB, "K", 0, {}),
    (0.0, "release toxin Y: chills and high fever. X and Y?", 150, 40, INKB, "K", 0, {"hl": ["toxin Y"]}),
    (0.0, "(A) sporozoite, haemozoin   (B) trophozoite, haemozoin", 150, 34, BLACK, "K", 4, {}),
    (0.0, "(C) merozoite, hemagglutinin   (D) sporozoite, hemagglutinin", 150, 34, BLACK, "K", 0, {}),
    (0.6, "Step 1:  X enters with the bite", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("X  =  ", INKB), ("sporozoite", GREEN), (" (infective stage)", INKB)], 230, 44, INKB, "Kb", 0, {"id": "x"}),
    (0.6, "Step 2:  red cells burst, fever starts", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("Y  =  ", INKB), ("haemozoin", RED), (" (toxic pigment)", INKB)], 230, 44, INKB, "Kb", 0, {"id": "y"}),
    (0.2, "why? hemagglutinin is a virus protein, not malaria's.", 170, 44, RED, "C", 0, {"id": "why1"}),
    (0.5, "Answer:  (A)", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for malaria questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Sporozoite: enters you.  Merozoite: attacks RBCs.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Haemozoin from burst RBCs: chills, high fever.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Female Anopheles carries it; gametes fuse in her gut.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #29, physics  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
