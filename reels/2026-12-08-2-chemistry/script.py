# ------------------------------------------------------------------ PYQ #18 chemistry: JEE Advanced 2013 P1, which acid does not fizz with NaHCO3
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2013  .  Paper 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. The compound that does NOT liberate CO₂ with", 150, 40, INKB, "K", 8, {"hl": ["NOT"]}),
    (0.0, "aqueous sodium bicarbonate (NaHCO₃) is:", 150, 40, INKB, "K", 0, {"hl": ["NaHCO₃"]}),
    (0.0, "(a) benzoic acid      (b) benzenesulphonic acid", 150, 38, BLACK, "K", 4, {}),
    (0.0, "(c) salicylic acid     (d) carbolic acid (phenol)", 150, 38, BLACK, "K", 0, {}),
    (0.8, "Step 1:  the fizz rule", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("HA", PURPLE), (" + NaHCO₃  =  NaA + H₂O + ", INKB), ("CO₂ ↑", RED)], 230, 46, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why? only an acid STRONGER than H₂CO₃ pushes CO₂ out.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  compare pKa (smaller = stronger)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("benzenesulphonic acid:  pKa < 0   ", INKB), ("fizz", GREEN)], 230, 42, INKB, "K", 0, {"id": "a2"}),
    (0.2, [("salicylic acid:  pKa ≈ 3.0   ", INKB), ("fizz", GREEN)], 230, 42, INKB, "K", 0, {"id": "a3"}),
    (0.2, [("benzoic acid:  pKa ≈ 4.2   ", INKB), ("fizz", GREEN)], 230, 42, INKB, "K", 0, {"id": "a1"}),
    (0.2, [("carbonic acid H₂CO₃:  pKa ≈ 6.4   ", RED), ("the bar", RED)], 230, 42, RED, "Kb", 0, {"id": "bar"}),
    (0.2, [("phenol:  pKa ≈ 10   ", INKB), ("no fizz", RED)], 230, 42, INKB, "K", 0, {"id": "a4"}),
    (0.3, "phenol is weaker than carbonic acid itself!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "only phenol stays quiet", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (d) carbolic acid (phenol)", 150, 50, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for acid-strength questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  NaHCO₃ test: fizz means stronger than H₂CO₃.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  -SO₃H  >  -COOH  >  H₂CO₃  >  phenol.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Phenol dissolves in NaOH, not in NaHCO₃.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  ortho-OH (salicylic) makes -COOH stronger.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Carbolic acid is just the old name of phenol.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Use this to separate phenol from acids.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #19, maths  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
