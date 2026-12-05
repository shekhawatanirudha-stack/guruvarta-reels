# ------------------------------------------------------------------ PYQ #13 physics: AIPMT 2001 bulbs in series on 440 V
BLUE = "#1f6feb"
P1 = [
    (0.3, "AIPMT (NEET) 2001", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Bulbs rated 25 W, 220 V and 100 W, 220 V are", 150, 40, INKB, "K", 8, {"hl": ["25 W", "100 W"]}),
    (0.0, "connected in series across a 440 V line. Then:", 150, 40, INKB, "K", 0, {"hl": ["440 V"]}),
    (0.0, "(a) only 25 W fuses      (b) only 100 W fuses", 150, 38, BLACK, "K", 4, {}),
    (0.0, "(c) both fuse                (d) none of these", 150, 38, BLACK, "K", 0, {}),
    (0.8, "Step 1:  resistance of each bulb", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.3, [("R", PURPLE), ("  =  ", INKB), ("V²", BLUE), (" / ", INKB), ("P", RED)], 230, 50, INKB, "Kb", 0, {"id": "eq"}),
    (0.2, [("R(25 W) = 220² / 25 = ", INKB), ("1936 Ω", RED)], 230, 44, INKB, "K", 0, {"id": "r25"}),
    (0.2, [("R(100 W) = 220² / 100 = ", INKB), ("484 Ω", BLUE)], 230, 44, INKB, "K", 0, {"id": "r100"}),
    (0.2, "why? the SMALLER watt bulb has the BIGGER resistance.", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  share the 440 V", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, "series: same current, voltage splits in ratio of R", 230, 40, INKB, "K", 0, {"id": "split"}),
    (0.2, [("V(25 W) = 440 × 4/5 = ", INKB), ("352 V", RED)], 230, 46, INKB, "K", 0, {"id": "v25"}),
    (0.2, [("V(100 W) = 440 × 1/5 = ", INKB), ("88 V", BLUE)], 230, 46, INKB, "K", 0, {"id": "v100"}),
    (0.3, "352 V on a 220 V bulb: it burns 64 W, not 25 W!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "only the 25 W bulb fuses", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  (a) only 25 W fuses", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for rated bulbs", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  Rating (P, V) gives resistance:  R = V² / P.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Series: same current, brighter = bigger R.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Parallel: same voltage, brighter = smaller R.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  In series the LOW-watt bulb glows more.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Fuses if its voltage (or current) beats the rating.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Once one fuses, the series circuit is open.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #14, chemistry  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
