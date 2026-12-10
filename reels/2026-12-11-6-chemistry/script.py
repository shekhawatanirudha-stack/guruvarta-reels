# ------------------------------------------------------------------ PYQ #46 chemistry, FORMAT TEST "revision_sheet": shapes of molecules (VSEPR) on one page + NEET 2016 bond angles of CH4, NH3, H2O
BLUE = "#1f6feb"
LH = 56            # denser ruling: the whole sheet fits on one page
NB_YMIN = 520      # notebook starts right under the short panel (see panel.py)
P1 = [
    (0.3, "Shapes of molecules on one page", 140, 46, RED, "Kb", -336, {"ul": RED, "id": "h"}),
    (1.2, [("Count pairs on the centre:  ", BLACK), ("bond pairs", BLUE), ("  +  ", INKB), ("lone pairs", RED)], 140, 38,
     INKB, "Kb", 0, {"id": "c"}),
    (0.1, [("2 pairs:  ", BLACK), ("linear 180°", BLUE), ("   CO₂, BeCl₂", INKB)], 140, 38, INKB, "Kb", 0, {"id": "p2"}),
    (0.1, [("3 pairs:  ", BLACK), ("trigonal planar 120°", BLUE), ("  BF₃;  ", INKB), ("1 lp: bent", RED), ("  SO₂", INKB)],
     140, 38, INKB, "Kb", 0, {"id": "p3"}),
    (0.1, [("4 pairs:  ", BLACK), ("tetrahedral 109.5°", BLUE), ("   CH₄", INKB)], 140, 38, INKB, "Kb", 0, {"id": "p4"}),
    (0.1, [("1 lp: ", RED), ("pyramidal 107°", PURPLE), (" NH₃;   ", INKB), ("2 lp: ", RED), ("bent 104.5°", PURPLE),
           (" H₂O", INKB)], 200, 38, INKB, "Kb", 0, {"id": "p4b"}),
    (0.1, [("5 pairs:  ", BLACK), ("trigonal bipyramid", BLUE), ("  PCl₅;  ", INKB), ("1 lp: see-saw", RED), ("  SF₄", INKB)],
     140, 38, INKB, "Kb", 0, {"id": "p5"}),
    (0.1, [("2 lp: ", RED), ("T-shape", PURPLE), (" ClF₃;   ", INKB), ("3 lp: ", RED), ("linear", PURPLE),
           (" XeF₂, I₃⁻", INKB)], 200, 38, INKB, "Kb", 0, {"id": "p5b"}),
    (0.1, [("6 pairs:  ", BLACK), ("octahedral", BLUE), (" SF₆;  ", INKB), ("1 lp:", RED), (" BrF₅;  ", INKB),
           ("2 lp: sq. planar", RED), (" XeF₄", INKB)], 140, 38, INKB, "Kb", 0, {"id": "p6"}),
    (0.3, "Rules they ask again and again:", 140, 44, RED, "C", 0, {"id": "ex"}),
    (0.1, [("Repulsion:  ", BLACK), ("lp-lp  >  lp-bp  >  bp-bp", TEAL)], 140, 36, INKB, "K", 0, {"id": "r1"}),
    (0.1, [("5 pairs: lone pairs sit in the ", BLACK), ("equatorial", PURPLE), (" plane", INKB)], 140, 36, INKB, "K", 0,
     {"id": "r2"}),
    (0.5, "PYQ  NEET 2016:  CH₄, NH₃, H₂O. Which statement is false?", 140, 36, BLACK, "Kb", 0, {"ul": ORANGE, "id": "q"}),
    (0.2, [("CH₄ 109.5°", BLUE), ("  >  ", INKB), ("NH₃ 107°", PURPLE), ("  >  ", INKB), ("H₂O 104.5°", RED)], 180, 40,
     INKB, "Kb", 0, {"id": "q2"}),
    (0.2, "why? 0, 1, 2 lone pairs: each one squeezes the bonds", 160, 42, RED, "C", 0, {"id": "why"}),
    (0.4, "Answer:  (b) false: 'H₂O angle > CH₄ angle'", 140, 44, GREEN, "Kb", 0, {"box": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Want this page as a PDF?", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Comment PDF below.", 120, 44, RED, "Kb", 18, {}),
    (0.3, "2.  Free download: link in bio (Notes page).", 120, 40, INKB, "Kb", 8, {}),
    (0.3, "3.  A new one-page sheet every day.", 120, 40, GREEN, "Kb", 8, {}),
]
NEXT_TXT = "Tomorrow:  a new sheet  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
END_LINES = ["Comment PDF", "for the free notes.", "Follow Guruvarta for", "a new sheet daily."]
