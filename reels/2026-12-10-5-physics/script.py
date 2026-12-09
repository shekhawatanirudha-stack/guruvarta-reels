# ------------------------------------------------------------------ PYQ #37 physics: NEET 2019 (5 May), soap bubble excess pressure = water depth Z0 (short format)
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2019  .  5 May", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A soap bubble of radius 1 mm (T = 2.5×10⁻² N/m)", 150, 40, INKB, "K", 8, {"hl": ["1 mm"]}),
    (0.0, "has the pressure found at depth Z₀ in water. Z₀ = ?", 150, 40, INKB, "K", 0, {"hl": ["depth Z₀"]}),
    (0.0, "(a) 1 cm    (b) 0.5 cm    (c) 100 cm    (d) 10 cm", 150, 38, BLACK, "K", 4, {}),
    (0.6, "Step 1:  extra pressure inside the bubble", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("ΔP = ", INKB), ("4T", PURPLE), (" / ", INKB), ("R", BLUE), (" = 4 × 0.025 / 0.001 = 100 Pa", INKB)],
     230, 46, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why 4T? a soap film has two surfaces.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (0.6, "Step 2:  the same pressure under water", 150, 42, BLACK, "Kb", 18, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("ρgZ₀ = 100", BLUE), ("   so   Z₀ = 100 / 10⁴ = 0.01 m", INKB)], 230, 46, INKB, "Kb", 0, {"id": "h"}),
    (0.4, "Z₀ = 1 cm", 230, 56, GREEN, "Kb", 12, {"box": GREEN, "id": "tot"}),
    (0.5, "Answer:  (a) 1 cm", 150, 52, GREEN, "Kb", 8, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for surface tension", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Soap bubble in air: 4T/R (two surfaces).", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Drop or air bubble in water: 2T/R (one surface).", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Smaller bubble = higher pressure inside.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #38, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
