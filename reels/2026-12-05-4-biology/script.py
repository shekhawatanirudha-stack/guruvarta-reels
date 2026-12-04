
# ------------------------------------------------------------------ PYQ #12 biology: NEET 2013 thalassemia carriers
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2013  .  inheritance", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Both parents are carriers of thalassemia,", 150, 40, INKB, "K", 8, {"hl": ["carriers"]}),
    (0.0, "an autosomal recessive disorder. Chance that", 150, 40, INKB, "K", 0, {}),
    (0.0, "a pregnancy gives an affected child?", 150, 40, INKB, "K", 0, {}),
    (0.0, "options:    no chance     50%     25%     100%", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  carrier means one faulty copy", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("Aa", BLUE), ("  ×  ", INKB), ("Aa", RED)], 230, 50, INKB, "Kb", 0, {"id": "cross"}),
    (0.2, "carriers look healthy: A hides a", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  Punnett square", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "AA : Aa : aa  =  1 : 2 : 1", 230, 46, INKB, "K", 0, {"id": "ratio"}),
    (0.3, "only aa (both faulty copies) is affected", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "P(aa) = 1/2 × 1/2 = 1/4", 230, 50, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  25%", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for pedigree and carrier questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Carrier x carrier: 25% affected, 50% carriers.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Normal child of carriers: 2/3 chance carrier.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  Autosomal recessive: thalassemia, sickle cell, PKU.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  X-linked: haemophilia, colour blindness.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Every pregnancy is a fresh 1 in 4.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Draw the 2 x 2 square every time.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  physics PYQ at 4 pm  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "b"
