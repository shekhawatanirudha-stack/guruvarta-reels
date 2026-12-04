
# ------------------------------------------------------------------ script (biology: NEET UG Re-Exam 2026)
BLUE = "#1f6feb"; ABP = "#8b3fc4"
P1 = [
    (0.3, "NEET UG Re-Exam 2026  .  21 June", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Mother is heterozygous for blood group A,", 150, 40, INKB, "K", 8, {"hl": ["heterozygous"]}),
    (0.0, "father is heterozygous for B. What is the chance", 150, 40, INKB, "K", 0, {}),
    (0.0, "of a child with blood group O ?", 150, 40, INKB, "K", 0, {"hl": ["blood group O"]}),
    (0.0, "options:    0%      25%      50%      75%", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  write the genotypes", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, r"Mother (A, heterozygous)   is   $I^A\,i$", 150, 42, RED, "Kb", 0, {"id": "gm"}),
    (0.3, r"Father (B, heterozygous)   is   $I^B\,i$", 150, 42, BLUE, "Kb", 0, {"id": "gf"}),
    (0.3, r"why? $I^A$ and $I^B$ beat i, so the i stays hidden.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (0.0, "Group O appears only as  i i  (two hidden i's together).", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  each gamete carries ONE allele", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.3, r"eggs:  $I^A$  or  i            sperm:  $I^B$  or  i", 150, 42, PURPLE, "Kb", 0, {"id": "gam"}),
    (1.6, "Step 3:  Punnett square  (2 × 2)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.6, r"$I^AI^B$ = AB      $I^A\,i$ = A      $I^B\,i$ = B      i i = O", 150, 40, INKB, "Kb", 0, {"id": "pun"}),
    (0.3, r"why AB? $I^A$ and $I^B$ are codominant: both show up.", 170, 46, RED, "C", 0, {"id": "why2"}),
    (0.6, "only 1 box out of 4 is  i i", 150, 42, GREEN, "Kb", 0, {"id": "one"}),
    (0.8, "P(O) = 1/2 × 1/2 = 1/4 = 25%", 150, 46, GREEN, "Kb", 22, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  25%", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
    (0.6, "Bonus: this is the only cross that gives all 4 groups.", 170, 46, PURPLE, "C", 0, {"id": "bonus"}),
]
P2 = [
    (0.0, "Tips for blood group questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, r"1.  Turn 'heterozygous A' into  $I^A\,i$  first.", 120, 40, INKB, "K", 18, {}),
    (0.3, "2.  Each gamete gets only ONE allele.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Always draw the 2 × 2 Punnett square.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, r"4.  $I^A$, $I^B$ codominant; both dominant over i.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Group O only when the child is  i i.", 120, 40, RED, "Kb", 8, {"hl": ["i i"]}),
    (0.3, "6.  Probability = boxes you want ÷ 4.", 120, 40, INKB, "K", 8, {}),
    (0.3, "7.  A het × B het  →  A, B, AB, O at 25% each.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Tomorrow:  a JEE maths PYQ  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "b"
