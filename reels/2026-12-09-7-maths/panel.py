# ------------------------------------------------------------------ panel: 8 pairs of A x B on a circle; 2^8 = 256 on/off patterns; strike out empty set, 8 singles and 28 pairs (lines); 219 left
CX, CY, CR = 430, 560, 330
LBL = [f"({a},{b})" for a in (1, 2) for b in "pqrs"]
PTS = [(CX + CR * math.cos(-math.pi / 2 + 2 * math.pi * i / 8), CY + CR * math.sin(-math.pi / 2 + 2 * math.pi * i / 8))
       for i in range(8)]
EDGES = [(i, j) for i in range(8) for j in range(i + 1, 8)]


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    ptxt(CX, 95, "A = {1, 2}     B = {p, q, r, s}", 40, BLACK, ap(t, 2.5, .4))
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # pair lines (the 28 two-element subsets)
    ke = ap(t, ID["rem"]["t0"] + .9, 1.4)
    ne = int(28 * ke)
    for (i, j) in EDGES[:ne]:
        ax.plot([PTS[i][0], PTS[j][0]], [PTS[i][1], PTS[j][1]], color=RED, lw=2.5, alpha=.7, zorder=4)
    # subset flicker during step 1: a random on/off pattern
    flick = scene_k(t, ID["all"]["t0"], t2)
    pat = int(t * 8) * 37 % 256
    ks = ap(t, ID["rem"]["t0"] + .45, .3) * (1 - ap(t, ID["rem"]["t0"] + .9, .3))
    for i, (x, y) in enumerate(PTS):
        k = ap(t, 2.6 + .1 * i, .35)
        on = flick > .5 and (pat >> i) & 1
        fc = BLUE if on else "white"
        if ks > .3: fc = ORANGE
        ax.add_patch(patches.FancyBboxPatch((x - 75, y - 38), 150, 76, boxstyle="round,pad=0,rounding_size=22",
                                            fc=fc, ec=INKB, lw=3, alpha=k, zorder=10))
        ptxt(x, y, LBL[i], 38, "white" if fc != "white" else INKB, k, z=11)
    # empty set
    kz = ap(t, ID["rem"]["t0"], .3)
    ptxt(CX, CY, "{ }", 80, PURPLE, kz, z=11)
    ptxt(CX, CY + 70, "empty set", 32, PURPLE, kz, font="K", z=11)
    # counter on the right
    k1 = ap(t, t1, .4)
    if k1 > .01:
        ax.add_patch(patches.FancyBboxPatch((900, 180), 440, 300, boxstyle="round,pad=0,rounding_size=20",
                                            fc="white", ec=BLUE, lw=4, alpha=k1, zorder=20))
        ptxt(1120, 235, "subsets", 38, MUT, k1, font="K", z=21)
        cnt = 2 ** (8 * ap(t, ID["all"]["t0"], 1.0))
        cut = 37 * ap(t, ID["rem"]["t0"], 2.4)
        val = int(round(cnt - cut))
        ptxt(1120, 360, f"{val}", 110, GREEN if cut > 36.5 else BLUE, k1, z=21)
    k2 = ap(t, t2, .4)
    if k2 > .01:
        rows = [("size 0:  1", PURPLE, 0), ("size 1:  8", ORANGE, .45), ("size 2:  28", RED, .9)]
        for j, (s, c, d) in enumerate(rows):
            kk = ap(t, ID["rem"]["t0"] + d, .3)
            ptxt(1120, 560 + 75 * j, s, 46, c, kk * k2, z=21)
            ax.plot([990, 1250], [560 + 75 * j, 560 + 75 * j], color=c, lw=3, alpha=ap(t, ID["tot"]["t0"], .3) * .8,
                    zorder=22)
    kt = ap(t, ID["why1"]["t0"], .4) * (1 - ap(t, ID["ans"]["t0"], .3))
    ptxt(1120, 820, "220 forgets { }", 44, RED, kt, z=21)
    kb = back((t - ID["ans"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((900, 780), 440, 100, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1120, 830, "(a) 219", 56 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("8 pairs in A × B.", BLACK), ("Subsets with 3 or more:", BLACK), ("220 or 219?", RED)],
              "PYQ #31 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["all"]["t0"], 0),
            ("whoosh", ID["rem"]["t0"] + .9, 0), ("pop", ID["tot"]["t0"], 0)]
