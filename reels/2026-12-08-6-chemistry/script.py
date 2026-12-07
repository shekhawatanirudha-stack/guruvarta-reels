# ------------------------------------------------------------------ PYQ #22 chemistry: NEET 2020, 1 g of Mg / O2 / Li / Ag: most atoms
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2020  .  13 September", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Which one of the following has the maximum", 150, 40, INKB, "K", 8, {}),
    (0.0, "number of atoms?", 150, 40, INKB, "K", 0, {"hl": ["number of atoms"]}),
    (0.0, "(1) 1 g of Mg(s)  [Mg = 24]   (2) 1 g of O₂(g)  [O = 16]", 150, 36, BLACK, "K", 4, {}),
    (0.0, "(3) 1 g of Li(s)  [Li = 7]     (4) 1 g of Ag(s)  [Ag = 108]", 150, 36, BLACK, "K", 0, {}),
    (0.8, "Step 1:  atoms = (mass / molar mass) × Nₐ", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("Mg:  1/24 Nₐ", PURPLE), ("        Li:  1/7 Nₐ", GREEN)], 230, 44, INKB, "Kb", 0, {"id": "a1"}),
    (0.2, [("Ag:  1/108 Nₐ", MUT), ("      O₂:  (1/32) × 2 = 1/16 Nₐ", BLUE)], 230, 44, INKB, "Kb", 0, {"id": "a2"}),
    (0.2, "why? O₂ is a molecule: 2 atoms in each one. Trap!", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  compare the fractions", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1/7", GREEN), ("  >  ", INKB), ("1/16", BLUE), ("  >  ", INKB), ("1/24", PURPLE), ("  >  ", INKB),
           ("1/108", MUT)], 230, 50, INKB, "Kb", 0, {"id": "cmp"}),
    (0.3, "lightest atoms: the most of them fit in one gram!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "1 g Li  ≈  8.6 × 10²² atoms", 230, 50, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (3) 1 g of Li", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for counting atoms", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  moles = mass / molar mass.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Gas molecules: O₂, N₂, H₂ carry 2 atoms each.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Same mass: smaller molar mass = more atoms.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Nₐ = 6.022 × 10²³ per mole.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Compare fractions; no need to multiply by Nₐ.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Atoms vs molecules: read the question twice.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #23, maths  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
