# ------------------------------------------------------------------ PYQ #42 chemistry, FORMAT TEST "revision_sheet": periodic trends on one page + JEE Main 2020 (8 Jan, Shift 2) atomic radii of C, O, F, Cl, Br
BLUE = "#1f6feb"
LH = 56            # denser ruling: the whole sheet fits on one page
NB_YMIN = 520      # notebook starts right under the short panel (see panel.py)
UP, DN = GREEN, RED
P1 = [
    (0.3, "Periodic trends on one page", 140, 46, RED, "Kb", -336, {"ul": RED, "id": "h"}),
    (1.2, [("Radius:  ", BLACK), ("decreases →", DN), ("   ", INKB), ("increases ↓", UP)], 140, 38, INKB, "Kb", 0, {"id": "r"}),
    (0.1, [("Ionisation energy:  ", BLACK), ("increases →", UP), ("   ", INKB), ("decreases ↓", DN)], 140, 38, INKB, "Kb", 0, {"id": "ie"}),
    (0.1, [("Electron gain:  ", BLACK), ("more negative →", UP), ("  ", INKB), ("less ↓", DN)], 140, 38, INKB, "Kb", 0, {"id": "eg"}),
    (0.1, [("Electronegativity:  ", BLACK), ("increases →", UP), ("   ", INKB), ("decreases ↓", DN)], 140, 38, INKB, "Kb", 0, {"id": "en"}),
    (0.1, [("Metallic character:  ", BLACK), ("decreases →", DN), ("   ", INKB), ("increases ↓", UP)], 140, 38, INKB, "Kb", 0, {"id": "mc"}),
    (0.1, [("Oxides:  ", BLACK), ("basic", BLUE), ("  →  amphoteric  →  ", INKB), ("acidic", ORANGE)], 140, 38, INKB, "Kb", 0, {"id": "ox"}),
    (0.3, "Exceptions they ask again and again:", 140, 44, RED, "C", 0, {"id": "ex"}),
    (0.1, [("IE:  ", BLACK), ("Be > B", PURPLE), ("  and  ", INKB), ("N > O", PURPLE), ("  (full s, half-full p)", INKB)], 140, 36, INKB, "K", 0, {"id": "e1"}),
    (0.1, [("Most negative electron gain:  ", BLACK), ("Cl", PURPLE), (", not F", INKB)], 140, 36, INKB, "K", 0, {"id": "e2"}),
    (0.1, [("Radius:  ", BLACK), ("Ga < Al", PURPLE), ("  (poor shielding by 3d)", INKB)], 140, 36, INKB, "K", 0, {"id": "e3"}),
    (0.1, [("Ions:  ", BLACK), ("cation < atom < anion", TEAL), (";  same e⁻: more Z, smaller", INKB)], 140, 36, INKB, "K", 0, {"id": "e4"}),
    (0.5, "PYQ  JEE Main 2020:  C, O, F, Cl, Br by radius?", 140, 36, BLACK, "Kb", 0, {"ul": ORANGE, "id": "q"}),
    (0.2, [("period 2:  ", INKB), ("F < O < C", BLUE), (";   group 17:  ", INKB), ("F < Cl < Br", ORANGE)], 180, 38, INKB, "Kb", 0, {"id": "q2"}),
    (0.2, "why Cl > C? an extra shell beats the pull across a period", 160, 42, RED, "C", 0, {"id": "why"}),
    (0.4, "Answer:  (c)  F < O < C < Cl < Br", 140, 48, GREEN, "Kb", 0, {"box": GREEN, "id": "ans"}),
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
