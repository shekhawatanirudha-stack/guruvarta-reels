
# ------------------------------------------------------------------ script (chemistry: JEE Advanced 2019 P2)
BLUE = "#1f6feb"
P1 = [
    (0.3, "JEE Advanced 2019  .  Paper 2", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Total number of isomers (structural + stereo)", 150, 40, INKB, "K", 8, {}),
    (0.0, "of cyclic ethers with formula C₄H₈O  =  ?", 150, 40, INKB, "K", 0, {"hl": ["C₄H₈O"]}),
    (0.8, "Step 1:  what does C₄H₈O allow?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.0, "DoU = (2C + 2 - H) / 2 = (8 + 2 - 8) / 2 = 1", 150, 40, INKB, "K", 0, {"id": "dou"}),
    (0.3, "why? DoU = 1 means one ring or one double bond.", 170, 46, RED, "C", 0, {}),
    (0.0, "Cyclic ether: the O sits in the ring, so no C=C.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.2, "Step 2:  5-atom ring  (4 C + O)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.5, "oxolane (THF):  no chiral C   →   1", 150, 42, GREEN, "Kb", 0, {"id": "r5"}),
    (1.6, "Step 3:  4-atom ring  +  one CH₃", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s3"}),
    (0.5, "CH₃ on C2:  C2 is chiral (C*)   →   2", 150, 42, PURPLE, "Kb", 0, {"id": "ox2"}),
    (0.3, "why? C2 holds H, CH₃, O and CH₂: four different", 170, 46, RED, "C", 0, {"id": "why2"}),
    (0.0, "groups, so it has a mirror twin that never overlaps.", 170, 46, RED, "C", 0, {}),
    (1.2, "CH₃ on C3:  mirror plane, not chiral   →   1", 150, 42, PURPLE, "Kb", 0, {"id": "ox3"}),
    (1.6, "Step 4:  3-atom ring  +  two C", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s4"}),
    (0.5, "2-ethyl:  one C*   →   2", 150, 42, BLUE, "Kb", 0, {"id": "ep1"}),
    (2.2, "2,2-dimethyl:  no C*   →   1", 150, 42, BLUE, "Kb", 0, {"id": "ep2"}),
    (2.2, "2,3-dimethyl, cis:  meso   →   1", 150, 42, BLUE, "Kb", 0, {"id": "ep3"}),
    (0.3, "why? Two C*, but a mirror plane cuts it in half.", 170, 46, RED, "C", 0, {}),
    (1.6, "2,3-dimethyl, trans:  mirror pair   →   2", 150, 42, BLUE, "Kb", 0, {"id": "ep4"}),
    (2.0, "Total = 1 + (2 + 1) + (2 + 1 + 1 + 2) = 10", 150, 44, GREEN, "Kb", 22, {"box": GREEN, "id": "tot"}),
    (0.8, "Answer:  10", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for isomer-counting questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Find DoU first: it tells you rings or π bonds.", 120, 38, INKB, "K", 18, {}),
    (0.3, "2.  Go ring size by ring size, biggest first.", 120, 38, INKB, "K", 8, {}),
    (0.3, "3.  Each C* (4 different groups) can double the count.", 120, 38, PURPLE, "Kb", 8, {}),
    (0.3, "4.  Mirror plane inside?  Meso  =  only 1.", 120, 40, RED, "Kb", 8, {"hl": ["only 1"]}),
    (0.3, "5.  Small rings: check cis and trans separately.", 120, 38, BLUE, "Kb", 8, {}),
    (0.3, "6.  Keep a running tally so nothing is missed.", 120, 38, INKB, "K", 8, {}),
    (0.3, "7.  Unsure? Draw the mirror image and try to overlap.", 120, 38, GREEN, "Kb", 8, {"box": GREEN}),
]


NEXT_TXT = "Tomorrow:  a NEET biology PYQ  →"
TAPE_TXT = "imagine it in 3D"
EVFILE = "events.json"; PREFIX = "c"
