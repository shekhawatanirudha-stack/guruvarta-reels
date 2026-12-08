# ------------------------------------------------------------------ PYQ #29 physics: JEE Main 2016 (offline), lifting 10 kg 1000 times, fat burned at 20% efficiency
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2016  .  Offline", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A person lifts a 10 kg mass up 1 m, 1000 times.", 150, 40, INKB, "K", 8, {"hl": ["10 kg", "1000 times"]}),
    (0.0, "Energy lost while lowering it is dissipated.", 150, 40, INKB, "K", 0, {}),
    (0.0, "Fat gives 3.8 × 10⁷ J/kg at 20% efficiency.", 150, 40, INKB, "K", 0, {"hl": ["20%"]}),
    (0.0, "How much fat is used up?  (g = 9.8 m/s²)", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 2.45   (b) 6.45   (c) 9.89   (d) 12.89   × 10⁻³ kg", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  work done lifting", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("W", BLUE), ("  =  m g h × 1000", INKB)], 230, 48, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, [("=  10 × 9.8 × 1 × 1000  =  ", INKB), ("9.8 × 10⁴ J", BLUE)], 230, 44, INKB, "K", 0, {"id": "w"}),
    (0.2, "why? lowering gives nothing back: it is lost as heat.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  only 20% of fat energy becomes work", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.3, [("useful per kg  =  0.2 × 3.8 × 10⁷  =  ", INKB), ("7.6 × 10⁶ J", ORANGE)], 230, 44, INKB, "K", 0,
     {"id": "use"}),
    (0.2, "the other 80% warms your body!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (1.0, "Step 3:  fat  =  work ÷ useful energy per kg", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.2, [("m  =  9.8 × 10⁴ ÷ 7.6 × 10⁶  =  ", INKB), ("12.89 × 10⁻³ kg", RED)], 230, 44, INKB, "K", 0,
     {"id": "m"}),
    (0.6, "about 13 g of fat", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (d) 12.89 × 10⁻³ kg", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for work-energy-efficiency questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Work against gravity:  W = m g h per lift.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Read what happens on the way down.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Efficiency:  useful out = η × energy in.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  So energy in = useful work ÷ η (divide!).", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Keep powers of ten in a separate line.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Lower η always means more fuel burned.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #30, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
