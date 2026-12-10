# ------------------------------------------------------------------ panel (short, 980x400 on screen): a sketch of each shape as its line is written; lone pairs drawn as red lobes that squeeze the bonds
PANEL.set_position([50 / W, 1 - (120 + 400) / H, 980 / W, 400 / H])
PH = 1400 * 400 / 980          # panel height in panel units (571)
_D = 1.8                       # hold the finished sheet longer before the page flips
FLIP += _D
for _d in S2: _d["t0"] += _D; _d["t1"] += _D
FOLLOW += _D; DUR += _D

LPC = "#f3b0aa"
SH = {
    "c": [("CH₄", [90, 200, 270, 340], [], "count the pairs", "")],
    "p2": [("CO₂", [0, 180], [], "linear", "180°")],
    "p3": [("BF₃", [90, 210, 330], [], "trigonal planar", "120°"), ("SO₂", [210, 330], [90], "bent", "1 lone pair")],
    "p4": [("CH₄", [90, 200, 270, 340], [], "tetrahedral", "109.5°")],
    "p4b": [("NH₃", [200, 270, 340], [90], "pyramidal", "107°"), ("H₂O", [215, 325], [60, 120], "bent", "104.5°")],
    "p5": [("PCl₅", [90, 270, 180, 330, 30], [], "trig. bipyramid", "90° and 120°"), ("SF₄", [90, 270, 330, 30], [180], "see-saw", "1 lone pair")],
    "p5b": [("ClF₃", [90, 270, 180], [330, 30], "T-shape", "2 lone pairs"), ("XeF₂", [90, 270], [180, 330, 30], "linear", "3 lone pairs")],
    "p6": [("SF₆", [0, 90, 180, 270, 45, 225], [], "octahedral", "90°"), ("BrF₅", [0, 180, 45, 225, 90], [270], "sq. pyramid", "1 lp"),
           ("XeF₄", [0, 180, 45, 225], [90, 270], "square planar", "2 lp")],
    "r2": [("SF₄", [90, 270, 330, 30], [180], "lone pair: equatorial", "more room, less push")],
}
ORDER = ["c", "p2", "p3", "p4", "p4b", "p5", "p5b", "p6", "ex", "r1", "r2", "q"]


def mol(cx, cy, centre, bonds, lps, a=1, sc=1.0, z=20, bc=BLUE):
    if a <= .01: return
    L = 95 * sc
    for d in lps:
        r = math.radians(d)
        ex, ey = cx + .62 * L * math.cos(r), cy - .62 * L * math.sin(r)
        ax.add_patch(patches.Ellipse((ex, ey), 1.05 * L, .62 * L, angle=d, fc=LPC, ec=RED, lw=2, alpha=a, zorder=z))
        for s in (-1, 1):
            ax.add_patch(patches.Circle((ex + s * 9 * sc * math.sin(r), ey + s * 9 * sc * math.cos(r)), 5 * sc, fc=RED,
                                        ec="none", alpha=a, zorder=z + .5))
    for d in bonds:
        r = math.radians(d)
        x1, y1 = cx + L * math.cos(r), cy - L * math.sin(r)
        ax.plot([cx, x1], [cy, y1], color=BLACK, lw=5 * sc, alpha=a, zorder=z + 1, solid_capstyle="round")
        ax.add_patch(patches.Circle((x1, y1), 20 * sc, fc="#dfe9ff", ec=bc, lw=2.5, alpha=a, zorder=z + 2))
    ax.add_patch(patches.Circle((cx, cy), 34 * sc, fc="#ffe9a8", ec=BLACK, lw=2.5, alpha=a, zorder=z + 3))
    ptxt(cx, cy + 2, centre, 30 * sc if len(centre) < 4 else 24 * sc, BLACK, a, z=z + 4)


import re


def ctr(f):
    return re.match(r"[A-Z][a-z]?", f).group(0)


def row(items, a, y=230, names=True):
    n = len(items)
    xs = [700] if n == 1 else [380, 1020] if n == 2 else [260, 680, 1100]
    for (f, b, l, nm, ang), x in zip(items, xs):
        mol(x, y, ctr(f), b, l, a)
        if names:
            ptxt(x, y + 160, f + "  " + nm if n < 3 else nm, 40 if n < 3 else 36, BLACK, a)
            if n == 3: ptxt(x, y + 210, f, 34, INKB, a)
            if ang: ptxt(x, y + (260 if n == 3 else 215), ang, 36, PURPLE if "°" in ang else RED, a)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame(); ax.set_ylim(PH, 0)
    # which sheet line is being written
    cur = None
    for k in ORDER:
        if t >= ID[k]["t0"] - .15: cur = k
    if cur in SH:
        k0 = ap(t, ID[cur]["t0"] - .15, .35)
        row(SH[cur], k0)
    elif cur in ("ex", "r1"):
        k0 = ap(t, ID["ex"]["t0"] - .15, .35)
        ptxt(1110, 80, "who pushes hardest?", 40, BLACK, k0)
        for i, (lab, w, c) in enumerate((("lp - lp", 1.0, RED), ("lp - bp", .7, PURPLE), ("bp - bp", .45, BLUE))):
            kk = ap(t, ID["r1"]["t0"] + .3 * i, .4) * k0
            ptxt(320, 170 + 120 * i, lab, 44, c, k0)
            ax.add_patch(patches.Rectangle((450, 140 + 120 * i), 700 * w * kk, 60, fc=c, ec="none", alpha=.8 * k0, zorder=20))
    elif cur == "q":
        kq = ap(t, ID["q"]["t0"], .4)
        items = [("C", [90, 200, 270, 340], [], "CH₄", "109.5°", BLUE), ("N", [200, 270, 340], [90], "NH₃", "107°", PURPLE),
                 ("O", [215, 325], [60, 120], "H₂O", "104.5°", RED)]
        for i, (c, b, l, nm, ang, col) in enumerate(items):
            x = 260 + 420 * i
            mol(x, 210, c, b, l, kq)
            ptxt(x, 385, nm, 44, BLACK, kq)
            ka = ap(t, ID["q2"]["t0"] + .45 * i, .4)
            ptxt(x, 470, ang, 50, col, ka)
            if i < 2: ptxt(x + 210, 470, ">", 50, BLACK, ap(t, ID["q2"]["t0"] + .45 * i + .3, .3))
        kw = ap(t, ID["why"]["t0"], .4)
        for i, s_ in enumerate(("0 lone pairs", "1 lone pair", "2 lone pairs")):
            ptxt(260 + 420 * i, 535, s_, 32, RED, kw)
        kx = ap(t, ID["ans"]["t0"], .4)
        if kx > .01:
            ax.add_patch(patches.FancyBboxPatch((1000, 432), 200, 76, boxstyle="round,pad=0,rounding_size=20",
                                                fc="none", ec=GREEN, lw=4, alpha=kx, zorder=40))
    # hook card (first 2.2 s): title + "Screenshot this", with CH4 / NH3 / H2O already drawn on it
    hk = 1 - ap(t, 2.2, .4)
    if hk > .01:
        ax.add_patch(patches.Rectangle((0, 0), 1400, PH, fc="#fffdf7", alpha=hk, zorder=200))
        ax.add_patch(patches.FancyBboxPatch((30, 30), 440, 70, boxstyle="round,pad=0,rounding_size=35", fc=RED,
                                            ec="none", alpha=hk, zorder=201))
        ax.text(250, 66, "PYQ #46 of 100", fontproperties=FP["Kb"], fontsize=34 * PX, color="white", ha="center",
                va="center", alpha=hk, zorder=202)
        for i, (s, c) in enumerate((("Molecule shapes", BLACK), ("on one page", BLACK), ("Screenshot this", RED))):
            kk = back((t - .12 * i) / .35) * hk
            if kk <= 0: continue
            ax.text(400, 180 + 120 * i, s, fontproperties=FP["Kb"], fontsize=68 * PX * max(.3, min(1.1, kk)), color=c,
                    ha="center", va="center", alpha=min(1, kk), zorder=202)
        km = ap(t, .1, .35) * hk
        for i, (c, b, l, ang) in enumerate((("C", [90, 200, 270, 340], [], "109.5°"), ("N", [200, 270, 340], [90], "107°"),
                                           ("O", [215, 325], [60, 120], "104.5°"))):
            x = 860 + 170 * i
            mol(x, 250, c, b, l, km, sc=.62, z=203)
            ax.text(x, 380, ang, fontproperties=FP["Kb"], fontsize=30 * PX, color=PURPLE, ha="center", va="center",
                    alpha=km, zorder=210)
        ax.text(1030, 460, "JEE + NEET", fontproperties=FP["Kb"], fontsize=34 * PX, color=BLACK, ha="center",
                va="center", alpha=km, zorder=210)
    ax.add_patch(patches.Rectangle((0, 0), 1400, PH, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.2, 0), ("pop", ID["ex"]["t0"], 0), ("whoosh", ID["q"]["t0"], 0),
            ("pop", ID["q2"]["t0"], 0)]
