# ------------------------------------------------------------------ panel: 1 N2 + 3 H2 atoms regroup into 2 NH3 (atoms conserved); then x10 gives 30 H2 for 20 NH3
NCOL = "#3b6fd8"; HCOL = "#ffffff"
RN, RH = 52, 34
# reactant positions: N2, then three H2
R_POS = [(170, 400), (270, 400),
         (440, 250), (508, 250), (440, 400), (508, 400), (440, 550), (508, 550)]


def nh3(cx, cy):
    hs = [(cx + 76 * math.cos(math.radians(a)), cy + 76 * math.sin(math.radians(a))) for a in (-150, -30, 90)]
    return (cx, cy), hs


_A = nh3(1010, 270); _B = nh3(1010, 530)
P_POS = [_A[0], _B[0], _A[1][0], _A[1][1], _A[1][2], _B[1][0], _B[1][1], _B[1][2]]


def atom(x, y, n, a=1, sc=1.0):
    r = (RN if n else RH) * sc
    ax.add_patch(patches.Circle((x, y), r, fc=NCOL if n else HCOL, ec=BLACK, lw=2.5, alpha=a, zorder=20 if n else 21))
    ax.add_patch(patches.Circle((x - r * .35, y - r * .35), r * .28, fc="white", ec="none", alpha=.6 * a, zorder=22))
    if n: ptxt(x, y + 2, "N", 30 * sc, "white", a, z=23)


def molecules(u, a=1):
    for i in range(8):
        (x0, y0), (x1, y1) = R_POS[i], P_POS[i]
        x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
        atom(x, y, i < 2, a)
    if u > .98:   # bonds in products
        for (c, hs) in (_A, _B):
            for h in hs:
                ax.plot([c[0], h[0]], [c[1], h[1]], color=BLACK, lw=4, alpha=a, zorder=19)
    if u < .02:
        ax.plot([R_POS[0][0], R_POS[1][0]], [400, 400], color=BLACK, lw=8, alpha=a, zorder=19)
        for k in range(3):
            ax.plot([440, 508], [R_POS[2 + 2 * k][1]] * 2, color=BLACK, lw=4, alpha=a, zorder=19)


def mini_icon(x, y, n_h, a):
    if n_h == 0:   # NH3 icon
        ax.add_patch(patches.Circle((x, y), 13, fc=NCOL, ec=BLACK, lw=1.5, alpha=a, zorder=20))
        for ang in (-150, -30, 90):
            ax.add_patch(patches.Circle((x + 17 * math.cos(math.radians(ang)), y + 17 * math.sin(math.radians(ang))),
                                        7, fc=HCOL, ec=BLACK, lw=1.2, alpha=a, zorder=21))
    else:          # H2 icon
        for dx in (-8, 8):
            ax.add_patch(patches.Circle((x + dx, y), 9, fc=HCOL, ec=BLACK, lw=1.5, alpha=a, zorder=21))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    ax.annotate("", xy=(860, 410), xytext=(640, 410), arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=4), zorder=10)
    ptxt(750, 360, "Haber", 34, MUT, 1, font="K")
    k2 = ap(t, t2, .5)
    top_a = 1 - .75 * k2
    if t < t1:
        loop = 3.4
        tl = t % loop
        u = ap(tl, .6, 1.4)
        molecules(u, top_a)
        kq = ap(t, 2.5, .4)
        ptxt(640, 750, "Atoms only regroup.", 50, BLACK, kq)
        ptxt(640, 840, "Count the H₂ that go in.", 50, RED, kq * ap(t, 3.2, .4))
    else:
        molecules(0, .3 * top_a)
        molecules(1, top_a)
        k1 = ap(t, ID["eq"]["t0"], .4) * (1 - k2)
        ptxt(220, 690, "1 N₂", 46, PURPLE, k1)
        ptxt(474, 690, "3 H₂", 46, BLUE, k1)
        ptxt(1010, 690, "2 NH₃", 46, GREEN, k1)
        kr = ap(t, ID["why1"]["t0"], .4) * (1 - k2)
        ptxt(640, 830, "3 H₂  for every  2 NH₃", 56, RED, kr)
    if k2 > .01:
        # x10: 20 NH3 icons and 30 H2 icons
        ax.add_patch(patches.FancyBboxPatch((60, 640), 1180, 370, boxstyle="round,pad=0,rounding_size=24",
                                            fc="white", ec=BLACK, lw=3, alpha=k2, zorder=15))
        n_show = int(min(1, max(0, (t - t2 - .3) / 1.6)) * 10)
        for j in range(n_show):
            for m in range(2):
                i = 2 * j + m
                mini_icon(470 + (i % 10) * 70, 700 + (i // 10) * 62, 0, k2)
            for m in range(3):
                i = 3 * j + m
                mini_icon(470 + (i % 10) * 70, 850 + (i // 10) * 50, 1, k2)
        ptxt(250, 730, "20 NH₃", 50, GREEN, k2)
        ptxt(250, 900, f"{3 * n_show} H₂", 50, BLUE, k2)
        ptxt(250, 800, "× 10", 40, ORANGE, k2 * ap(t, t2 + .4, .3))
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((560, 100), 560, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(840, 145, "30 mol of H₂", 52 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("20 moles of ammonia.", BLACK), ("Haber's process.", BLACK), ("H₂ needed: 30 or 40?", RED)],
              "PYQ #34 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.0, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
