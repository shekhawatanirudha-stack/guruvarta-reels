# ------------------------------------------------------------------ PYQ #16 biology: NEET 2017 residual volume
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2017", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Lungs are made up of air-filled sacs, the alveoli.", 150, 40, INKB, "K", 8, {"hl": ["alveoli"]}),
    (0.0, "They do not collapse even after forceful", 150, 40, INKB, "K", 0, {"hl": ["do not collapse"]}),
    (0.0, "expiration, because of:", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) Inspiratory Reserve Volume   (b) Tidal Volume", 150, 38, BLACK, "K", 4, {}),
    (0.0, "(c) Expiratory Reserve Volume   (d) Residual Volume", 150, 38, BLACK, "K", 0, {}),
    (0.8, "Step 1:  the four lung volumes (NCERT)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("TV", TEAL), ("  about 500 mL: one quiet breath", INKB)], 230, 42, INKB, "K", 0, {"id": "tv"}),
    (0.2, [("IRV", BLUE), ("  2500-3000 mL: extra air forced IN", INKB)], 230, 42, INKB, "K", 0, {"id": "irv"}),
    (0.2, [("ERV", ORANGE), ("  1000-1100 mL: extra air forced OUT", INKB)], 230, 42, INKB, "K", 0, {"id": "erv"}),
    (0.2, [("RV", RED), ("  1100-1200 mL: can NEVER be breathed out", INKB)], 230, 42, INKB, "K", 0, {"id": "rv"}),
    (1.0, "Step 2:  what is left after the hardest breath out?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "ERV is gone, only the residual volume stays", 230, 44, INKB, "K", 0, {"id": "left"}),
    (0.3, "why? that air keeps the alveoli open, gas exchange goes on", 170, 46, RED, "C", 0, {"id": "pic"}),
    (0.6, "Residual Volume", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (d) Residual Volume", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for lung volumes", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Vital capacity = ERV + TV + IRV.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Total lung capacity = VC + RV.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  FRC = ERV + RV (left after a normal breath out).", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  Inspiratory capacity = TV + IRV.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  A spirometer can NOT measure RV, FRC or TLC.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Healthy adult: 12-16 breaths a minute.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #17, physics  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
