# ------------------------------------------------------------------ PYQ #41 physics: NEET 2017, two astronauts floating in gravitation-free space
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2017", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Two astronauts are floating in gravitational free", 150, 40, INKB, "K", 8, {}),
    (0.0, "space after having lost contact with their spaceship.", 150, 40, INKB, "K", 0, {"hl": ["lost contact"]}),
    (0.0, "The two will:", 150, 40, INKB, "K", 0, {}),
    (0.0, "(a) become stationary    (b) keep the same distance", 150, 38, BLACK, "K", 4, {}),
    (0.0, "(c) move towards each other    (d) move apart", 150, 38, BLACK, "K", 0, {}),
    (0.8, "Step 1:  'gravity free' = no planet nearby", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("but they still pull each other:  F = G", INKB), ("m₁", BLUE), ("m₂", ORANGE), (" / r²", INKB)], 230, 44,
     INKB, "Kb", 0, {"id": "eq"}),
    (0.2, "why? any two masses attract, even in empty space.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  no other force to cancel it", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("a₁ = F/m₁", BLUE), ("  and  ", INKB), ("a₂ = F/m₂", ORANGE), ("  point at each other", INKB)], 230, 44,
     INKB, "K", 0, {"id": "acc"}),
    (0.2, "centre of mass stays put; both slide towards it", 170, 46, PURPLE, "C", 0, {"id": "cm"}),
    (0.6, "they drift together", 230, 56, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (c) move towards each other", 150, 50, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for 'free space' questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Gravity free = no outside field, not no gravity.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Every pair of masses still attracts: Gm₁m₂/r².", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "3.  No external force: the centre of mass stays still.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  Lighter body moves more: a = F/m.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "5.  Slow does not mean zero: they still meet.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #42, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
