# ------------------------------------------------------------------ PYQ #14 chemistry: NEET 2019 visible hydrogen lines
BLUE = "#1f6feb"
P1 = [
    (0.3, "NEET 2019  .  5 May", 150, 34, RED, "Kb", 0, {"ul": RED}),
    (0.0, "Q. Which of the following series of transitions in", 150, 40, INKB, "K", 8, {}),
    (0.0, "the spectrum of hydrogen atom falls in the", 150, 40, INKB, "K", 0, {}),
    (0.0, "visible region?", 150, 40, INKB, "K", 0, {"hl": ["visible"]}),
    (0.0, "options:   Lyman    Balmer    Paschen    Brackett", 150, 38, BLACK, "K", 4, {}),
    (0.8, "Step 1:  name a series by where the electron LANDS", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s1"}),
    (0.2, [("Lyman:", PURPLE), ("  down to n = 1   (ultraviolet)", INKB)], 230, 44, INKB, "K", 0, {"id": "ly"}),
    (0.2, [("Balmer:", RED), ("  down to n = 2   (visible)", INKB)], 230, 44, INKB, "K", 0, {"id": "ba"}),
    (0.2, [("Paschen:", ORANGE), (" n = 3,  ", INKB), ("Brackett:", "#8a5a3b"), (" n = 4   (infrared)", INKB)], 230, 44, INKB, "K", 0, {"id": "pa"}),
    (0.2, "why? bigger drop = more energy = shorter wavelength.", 170, 46, RED, "C", 0, {}),
    (1.0, "Step 2:  check one Balmer line (3 to 2)", 150, 42, BLACK, "Kb", 22, {"ul": ORANGE, "id": "s2"}),
    (0.2, [("1/λ", BLUE), ("  =  R (1/4 - 1/9)  =  ", INKB), ("5R / 36", GREEN)], 230, 46, INKB, "K", 0, {"id": "eq"}),
    (0.2, [("λ", BLUE), ("  =  36 / (5 × 1.097 × 10⁷)  m  =  ", INKB), ("656 nm", RED)], 230, 44, INKB, "K", 0, {"id": "num"}),
    (0.3, "eyes see 400 to 700 nm: 656 nm is RED light!", 170, 46, PURPLE, "C", 0, {"id": "pic"}),
    (0.6, "Balmer series is visible", 230, 52, GREEN, "Kb", 14, {"box": GREEN, "id": "tot"}),
    (0.6, "Answer:  Balmer series", 150, 52, GREEN, "Kb", 10, {"ul": GREEN, "id": "ans"}),
]
P2 = [
    (0.0, "Tips for the hydrogen spectrum", 120, 50, BLACK, "Kb", 0, {"ul": ORANGE}),
    (0.4, "1.  1/λ = R (1/n1² - 1/n2²),  R = 1.097 × 10⁷ /m.", 120, 40, INKB, "Kb", 18, {}),
    (0.3, "2.  Lyman (n1 = 1): UV.  Balmer (n1 = 2): visible.", 120, 40, INKB, "K", 8, {}),
    (0.3, "3.  Paschen 3, Brackett 4, Pfund 5: infrared.", 120, 40, RED, "Kb", 8, {}),
    (0.3, "4.  Longest line of a series: n2 = n1 + 1.", 120, 40, BLUE, "Kb", 8, {}),
    (0.3, "5.  Lines from level n:  n(n - 1) / 2.", 120, 40, PURPLE, "Kb", 8, {}),
    (0.3, "6.  Balmer lines: 656, 486, 434, 410 nm.", 120, 40, GREEN, "Kb", 8, {"box": GREEN}),
]
NEXT_TXT = "Next:  PYQ #15, maths  →"
TAPE_TXT = "imagine it"
EVFILE = "events.json"; PREFIX = "p"
