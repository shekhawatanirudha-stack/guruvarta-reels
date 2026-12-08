# ------------------------------------------------------------------ PYQ #26 chemistry: NEST 2024 Session 1, highest second ionization energy among Cr, Mn, Cu, Zn
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEST 2024  .  Session 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Among the elements Cr, Mn, Cu and Zn, the one", 150, 40, INKB, "K", 8, {}),
    (0.0, "having the highest SECOND ionization energy is:", 150, 40, INKB, "K", 0, {"hl": ["SECOND"]}),
    (0.0, "(A) Cr    (B) Mn    (C) Cu    (D) Zn", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  remove the first electron (write M⁺)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("Cr⁺ ", PURPLE), ("3d⁵", PURPLE), ("        Mn⁺ ", BLUE), ("3d⁵ 4s¹", BLUE)], 230, 46, INKB, "Kb", 0,
     {"id": "c1"}),
    (0.2, [("Cu⁺ ", RED), ("3d¹⁰", RED), ("       Zn⁺ ", GREEN), ("3d¹⁰ 4s¹", GREEN)], 230, 46, INKB, "Kb", 0,
     {"id": "c2"}),
    (0.2, "why? 2nd IE = pull one more electron out of M⁺.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  which electron leaves next?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "Mn⁺, Zn⁺:  a lone 4s electron, easy to remove", 230, 40, INKB, "K", 0, {"id": "e1"}),
    (0.2, "Cr⁺:  breaks a half-filled 3d⁵, harder", 230, 40, INKB, "K", 0, {"id": "e2"}),
    (0.2, "Cu⁺:  breaks a FULL 3d¹⁰ shell, hardest", 230, 40, RED, "Kb", 0, {"id": "e3"}),
    (0.3, "a full d shell is the most stable thing to break!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "IE₂:  Cu > Zn > Cr > Mn", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (C) Cu", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for ionization-energy questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  For IE₂, first write the M⁺ configuration.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Breaking d¹⁰ or d⁵ costs extra energy.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "3.  A lone 4s electron leaves easily.", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Cr and Cu: 4s¹ already, so IE₂ is high.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Same idea: Na⁺ (neon core) has a huge IE₂.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Transition metals lose 4s before 3d.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #27, maths  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
