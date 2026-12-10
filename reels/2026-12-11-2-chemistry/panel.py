# ------------------------------------------------------------------ panel (short, 980x400 on screen): main-group periodic table with trend arrows that change with each sheet line
PANEL.set_position([50 / W, 1 - (120 + 400) / H, 980 / W, 400 / H])
PH = 1400 * 400 / 980          # panel height in panel units (571)
# hold the finished sheet longer before the page flips
_D = 1.8
FLIP += _D
for _d in S2: _d["t0"] += _D; _d["t1"] += _D
FOLLOW += _D; DUR += _D

EL = [["Li", "Be", "B", "C", "N", "O", "F", "Ne"],
      ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"],
      ["K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"]]
GX, GY, CW, CH = 130, 120, 110, 100


def cell_xy(sym, x0=GX, y0=GY, cw=CW, ch=CH):
    for r, row in enumerate(EL):
        if sym in row:
            c = row.index(sym); return x0 + c * cw + cw / 2, y0 + r * ch + ch / 2
    return None


def table(x0=GX, y0=GY, cw=CW, ch=CH, z=10, a=1, fs=40, radii=0):
    if a <= .01: return
    fills = ["#ffe1dc", "#ffe1dc", "#e3f0ff", "#e3f0ff", "#e3f0ff", "#e3f0ff", "#fff3c4", "#eeeeee"]
    for r, row in enumerate(EL):
        for c, s in enumerate(row):
            ax.add_patch(patches.Rectangle((x0 + c * cw, y0 + r * ch), cw, ch, fc=fills[c], ec=BLACK, lw=1.5, alpha=a,
                                           zorder=z))
            cx, cy = x0 + c * cw + cw / 2, y0 + r * ch + ch / 2
            if radii > .01 and c < 7:
                rr = (14 + 9 * r - 1.6 * c) * radii * cw / 110
                ax.add_patch(patches.Circle((cx, cy), rr * 1.6, fc="#9cc3ff", ec=BLUE, lw=1.5, alpha=.55 * a, zorder=z + .5))
            ax.text(cx, cy, s, fontproperties=FP["Kb"], fontsize=fs * PX, color=BLACK, ha="center", va="center", alpha=a,
                    zorder=z + 1)


def arrow(x0, y0, x1, y1, c, a=1, z=40, lw=6):
    if a <= .01: return
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle="-|>,head_length=1.0,head_width=.6", color=c, lw=lw, alpha=a))


def ring(sym, c, a, lw=5, z=30):
    if a <= .01: return
    x, y = cell_xy(sym)
    ax.add_patch(patches.Circle((x, y), 46, fc="none", ec=c, lw=lw, alpha=a, zorder=z))


TR = [("r", "smaller", RED, "bigger", GREEN, "atomic radius"), ("ie", "rises", GREEN, "falls", RED, "ionisation energy"),
      ("eg", "more −ve", GREEN, "less −ve", RED, "electron gain"), ("en", "rises", GREEN, "falls", RED, "electronegativity"),
      ("mc", "less", RED, "more", GREEN, "metallic character"), ("ox", "basic to acidic", ORANGE, "", BLACK, "oxides")]


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame(); ax.set_ylim(PH, 0)
    kr = ap(t, ID["r"]["t0"], .6) * (1 - ap(t, ID["ie"]["t0"], .4))
    table(radii=kr)
    # trend arrows: across (top) and down (left), labels follow the line being written
    cur = None
    for i, (k, *_r) in enumerate(TR):
        if t >= ID[k]["t0"] - .2: cur = TR[i]
    if t >= ID["ex"]["t0"] - .2: cur = None
    if cur is not None:
        _, at, ac, dt, dc, nm = cur
        ka = ap(t, ID[cur[0]]["t0"] - .2, .35)
        arrow(GX, 80, GX + 8 * CW, 80, ac, ka)
        ax.add_patch(patches.FancyBboxPatch((1030, 130), 350, 290, boxstyle="round,pad=0,rounding_size=18",
                                            fc="white", ec=BLACK, lw=3, alpha=ka, zorder=40))
        ptxt(1205, 175, nm, 28 if len(nm) > 14 else 32, BLACK, ka, z=41)
        ptxt(1205, 255, "→  " + at, 34 if len(at) < 12 else 28, ac, ka, z=41)
        if dt:
            arrow(70, GY, 70, GY + 3 * CH, dc, ka)
            ptxt(1205, 340, "↓  " + dt, 34, dc, ka, z=41)
    else:
        ptxt(1205, 70, "", 30, BLACK, 0)
    # exceptions
    for (k, pairs, note) in (("e1", [("Be", "B"), ("N", "O")], "Be > B,  N > O"),
                             ("e2", [("Cl", "F")], "Cl, not F"), ("e3", [("Ga", "Al")], "Ga < Al")):
        ke = ap(t, ID[k]["t0"], .4) * (1 - ap(t, ID[k]["t1"] + 1.2, .3))
        if ke > .01:
            for p_ in pairs:
                ring(p_[0], PURPLE, ke); ring(p_[1], MUT, ke, lw=3)
            ax.add_patch(patches.FancyBboxPatch((1020, 190), 370, 140, boxstyle="round,pad=0,rounding_size=18",
                                                fc="white", ec=PURPLE, lw=3, alpha=ke, zorder=40))
            ptxt(1205, 235, "exception", 32, RED, ke, z=41)
            ptxt(1205, 290, note, 28 if len(note) > 12 else 34, PURPLE, ke, z=41)
    # ions: Na+ < Na < Cl- picture
    ki = ap(t, ID["e4"]["t0"], .4) * (1 - ap(t, ID["q"]["t0"], .3))
    if ki > .01:
        ax.add_patch(patches.FancyBboxPatch((1030, 150), 350, 260, boxstyle="round,pad=0,rounding_size=18",
                                            fc="white", ec=TEAL, lw=3, alpha=ki, zorder=40))
        for (x, r, s) in ((1090, 22, "Na⁺"), (1185, 38, "Na"), (1305, 52, "Cl⁻")):
            ax.add_patch(patches.Circle((x, 260), r, fc="#bfe9ee", ec=TEAL, lw=2, alpha=ki, zorder=41))
            ptxt(x, 350, s, 32, BLACK, ki, z=42)
    # the PYQ: rank the five atoms 1..5
    kq = ap(t, ID["q"]["t0"], .4)
    if kq > .01:
        for s in ("C", "O", "F", "Cl", "Br"): ring(s, ORANGE, kq, lw=4)
        for i, s in enumerate(("F", "O", "C", "Cl", "Br")):
            kk = back((t - ID["q2"]["t0"] - .35 * i) / .35)
            if kk <= 0: continue
            x, y = cell_xy(s)
            ax.add_patch(patches.Circle((x + 38, y - 34), 22 * max(.3, min(1.1, kk)), fc=GREEN, ec="white", lw=2,
                                        alpha=min(1, kk), zorder=45))
            ptxt(x + 38, y - 34, str(i + 1), 30, "white", min(1, kk), z=46)
        ax.add_patch(patches.FancyBboxPatch((1030, 160), 350, 200, boxstyle="round,pad=0,rounding_size=18",
                                            fc="white", ec=ORANGE, lw=3, alpha=kq, zorder=40))
        ptxt(1205, 205, "smallest first", 32, BLACK, kq, z=41)
        ptxt(1205, 265, "F < O < C", 38, BLUE, ap(t, ID["q2"]["t0"], .4), z=41)
        ptxt(1205, 320, "< Cl < Br", 38, ORANGE, ap(t, ID["q2"]["t0"] + 1.0, .4), z=41)
    # hook card (first 2.2 s): title + "Screenshot this", with the mini table already visible on it
    hk = 1 - ap(t, 2.2, .4)
    if hk > .01:
        ax.add_patch(patches.Rectangle((0, 0), 1400, PH, fc="#fffdf7", alpha=hk, zorder=200))
        ax.add_patch(patches.FancyBboxPatch((30, 30), 440, 70, boxstyle="round,pad=0,rounding_size=35", fc=RED,
                                            ec="none", alpha=hk, zorder=201))
        ax.text(250, 66, "PYQ #42 of 100", fontproperties=FP["Kb"], fontsize=34 * PX, color="white", ha="center",
                va="center", alpha=hk, zorder=202)
        for i, (s, c) in enumerate((("Periodic trends", BLACK), ("on one page", BLACK), ("Screenshot this", RED))):
            kk = back((t - .12 * i) / .35) * hk
            if kk <= 0: continue
            ax.text(440, 180 + 120 * i, s, fontproperties=FP["Kb"], fontsize=68 * PX * max(.3, min(1.1, kk)), color=c,
                    ha="center", va="center", alpha=min(1, kk), zorder=202)
        km = ap(t, .1, .35) * hk
        table(890, 150, 60, 80, z=203, a=km, fs=26)
        arrow(890, 125, 890 + 480, 125, RED, km, z=210, lw=4)
        ptxt(1130, 100, "radius shrinks", 28, RED, km, z=211)
        arrow(870, 150, 870, 390, GREEN, km, z=210, lw=4)
        ptxt(1130, 440, "JEE + NEET", 34, BLACK, km, z=211)
    ax.add_patch(patches.Rectangle((0, 0), 1400, PH, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.2, 0), ("pop", ID["ex"]["t0"], 0), ("whoosh", ID["q"]["t0"], 0),
            ("pop", ID["q2"]["t0"], 0)]
