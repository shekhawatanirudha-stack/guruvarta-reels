# ------------------------------------------------------------------ PYQ #20 biology: NEET 2020, headless cockroach lives for days
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2020", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. If the head of a cockroach is removed, it may", 150, 40, INKB, "K", 8, {"hl": ["head"]}),
    (0.0, "live for a few days because:", 150, 40, INKB, "K", 0, {"hl": ["a few days"]}),
    (0.0, "(a) the cockroach has no nervous system", 150, 36, BLACK, "K", 4, {}),
    (0.0, "(b) the head holds a small part of the nervous", 150, 36, BLACK, "K", 0, {}),
    (0.0, "      system; the rest lies along the ventral side", 150, 36, BLACK, "K", 0, {}),
    (0.0, "(c) the head holds 1/3; the rest lies dorsally", 150, 36, BLACK, "K", 0, {}),
    (0.0, "(d) supra-oesophageal ganglia are in the abdomen", 150, 36, BLACK, "K", 0, {}),
    (0.8, "Step 1:  where is its nervous system?", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, "a chain of ganglia on the VENTRAL side:", 230, 42, INKB, "K", 0, {"id": "g0", "hl": ["VENTRAL"]}),
    (0.2, [("head: ", RED), ("supra + sub-oesophageal ganglia", RED)], 230, 42, INKB, "K", 0, {"id": "g1"}),
    (0.2, [("thorax: ", PURPLE), ("3 ganglia", PURPLE), ("    abdomen: ", GREEN), ("6 ganglia", GREEN)], 230, 42, INKB,
     "Kb", 0, {"id": "g2"}),
    (0.2, "why? each ganglion runs its own segment: legs, breathing.", 170, 46, RED, "C", 0, {"id": "why1"}),
    (1.0, "Step 2:  cut off the head", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "only a small part of the system is lost", 230, 42, INKB, "K", 0, {"id": "cut"}),
    (0.2, "(a) no: it has one.  (c) no: it is ventral.", 230, 40, INKB, "K", 0, {"id": "x1"}),
    (0.2, "(d) no: the supra-oesophageal ganglia sit in the head.", 230, 40, INKB, "K", 0, {"id": "x2"}),
    (0.3, "It dies days later, mostly of starvation: no mouth!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "small part in head, rest ventral", 230, 50, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (b)", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for cockroach (Periplaneta) questions", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Insect nerve cord: VENTRAL.  Ours: dorsal.", 120, 40, RED, "Kb", 18, {}),
    (0.3, "2.  Ganglia: 3 in thorax, 6 in abdomen.", 120, 40, INKB, "Kb", 8, {}),
    (0.3, "3.  Brain = supra-oesophageal ganglion (in head).", 120, 40, INKB, "K", 8, {}),
    (0.3, "4.  Heart is dorsal, 13 chambers.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Breathes by spiracles, not through the head.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Open circulation: blood (haemolymph) in sinuses.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #21, physics  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
BIG_HOOK = False
