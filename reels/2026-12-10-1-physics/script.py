# ------------------------------------------------------------------ PYQ #33 physics: JEE Main 2019 (12 Jan, Shift 1), jet heard at 60 deg but seen overhead (control length ~45 s)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Main 2019  .  12 Jan, Shift 1", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. A person on open ground hears a jet's sound coming", 150, 40, INKB, "K", 8, {}),
    (0.0, "from the north at 60° with the ground, but he finds", 150, 40, INKB, "K", 0, {"hl": ["60°"]}),
    (0.0, "the plane right above him. If v is the speed of sound,", 150, 40, INKB, "K", 0, {"hl": ["right above"]}),
    (0.0, "the speed of the plane is:", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) 2v/√3    (b) v    (c) v/2    (d) √3v/2", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  the sound left the plane earlier, at P", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("in time t:   sound  PA = ", INKB), ("vt", BLUE), (",   plane  PO = ", INKB), ("ut", ORANGE)], 230, 44,
     INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why? you hear where the plane WAS, not where it is.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  right angle at O, 60° at you", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("cos 60°  =  PO / PA  =  ", INKB), ("ut", ORANGE), (" / ", INKB), ("vt", BLUE)], 230, 46, INKB, "K", 0,
     {"id": "cos"}),
    (0.2, [("u  =  v cos 60°  =  ", INKB), ("v/2", GREEN)], 230, 46, INKB, "K", 0, {"id": "vp"}),
    (0.3, "plane covers half of what the sound covers", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "u  =  v/2", 230, 56, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (c) v/2", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'heard here, seen there' questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  You hear a moving source where it WAS.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Sound path = hypotenuse of the triangle.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "3.  Plane path = side next to the angle: u = v cos θ.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  θ = 60° gives v/2;  θ = 30° gives √3v/2.", 120, 40, INKB, "K", 8, {}),
    (0.3, "5.  Angle given from the vertical? Use sin, not cos.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Quick check: u must be less than v.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #34, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
