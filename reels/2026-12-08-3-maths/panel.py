# ------------------------------------------------------------------ panel: bag of 4 red + 6 black, tree of the first draw, both paths give 1/5
BALLR = "#d0392f"; BALLB = "#2b2f36"


def ball(x, y, col, k=1, ring=False, r=19):
    if k <= .01: return
    ax.add_patch(patches.Circle((x, y), r, fc=col, ec="black", lw=1.5, alpha=k, zorder=12))
    ax.add_patch(patches.Circle((x - r * .35, y - r * .35), r * .28, fc="white", ec="none", alpha=.55 * k, zorder=13))
    if ring:
        ax.add_patch(patches.Circle((x, y), r + 7, fc="none", ec="#f2b705", lw=4, alpha=k, zorder=13))


def bag(cx, cy, nr, nb, k=1, new=None, cols=5, sc=1.0):
    """sack with nr red and nb black balls; new = (colour, count) drawn with a gold ring."""
    if k <= .01: return
    n = nr + nb; rows = math.ceil(n / cols); d = 46 * sc
    w = cols * d + 50; h = rows * d + 60
    ax.add_patch(patches.FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle="round,pad=0,rounding_size=40",
                                        fc="#efdcb4", ec="#8a6a3b", lw=4, alpha=k, zorder=10))
    ax.add_patch(patches.Rectangle((cx - 40, cy - h / 2 - 22), 80, 24, fc="#c9a46a", ec="#8a6a3b", lw=3, alpha=k, zorder=11))
    seq = [BALLR] * nr + [BALLB] * nb
    ringed = []
    if new:
        c, m = new; idx = [i for i, s in enumerate(seq) if s == c][-m:]; ringed = idx
    for i, c in enumerate(seq):
        r_, c_ = divmod(i, cols)
        x = cx - (cols - 1) * d / 2 + c_ * d; y = cy - (rows - 1) * d / 2 + r_ * d + 8
        ball(x, y, c, k, i in ringed, r=19 * sc)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1 = ID["s1"]["t0"]
    bx, by = 240, 530
    bag(bx, by, 4, 6, sc=1.3)
    ptxt(bx, by + 160, "4 red, 6 black", 40, BLACK, 1)
    if t < ID["r1"]["t0"]:   # a ball rises out, colour unknown
        u = (t * .8) % 1
        y = by - 140 - 150 * math.sin(u * math.pi)
        col = BALLR if int(t * 6) % 2 else BALLB
        ball(bx, y, col, 1, r=24)
        ptxt(bx + 60, y - 30, "?", 70, RED, 1)
    # tree
    tops = [(ID["r1"], 290, BALLR, "red  2/5", (6, 6, (BALLR, 2))), (ID["b1"], 770, BALLB, "black  3/5", (4, 8, (BALLB, 2)))]
    for d, yy, col, lab, (nr, nb, new) in tops:
        k = ap(t, d["t0"], .6)
        if k <= .01: continue
        x0, y0, x1 = 430, by, 780
        xe = x0 + (x1 - x0) * k; ye = y0 + (yy - y0) * k
        ax.plot([x0, xe], [y0, ye], color=col if col == BALLR else BLACK, lw=5, alpha=1, zorder=5)
        ptxt((x0 + x1) / 2 + 30, (y0 + yy) / 2 + (-45 if yy < by else 55), lab, 42, RED if col == BALLR else BLACK,
             ap(t, d["t0"] + .3, .3))
        kb = ap(t, d["t0"] + .5, .4)
        bag(1030, yy, nr, nb, kb, new, cols=6, sc=1.1)
        ptxt(1030, yy - 150 if yy < by else yy + 150, "+2 " + ("red" if col == BALLR else "black") + " added", 36,
             "#b38600", kb, font="K")
    # products
    ks = ap(t, ID["sum"]["t0"], .4)
    if ks > 0:
        ptxt(1030, 450, "2/5 × 6/12", 40, RED, ks)
        ptxt(1030, 615, "3/5 × 4/12", 40, PURPLE, ks)
    ke = ap(t, ID["eq2"]["t0"], .4)
    if ke > 0:
        ax.add_patch(patches.FancyBboxPatch((1225, 410), 140, 70, boxstyle="round,pad=0,rounding_size=16", fc="white",
                                            ec=RED, lw=3, alpha=ke, zorder=20))
        ptxt(1295, 445, "1/5", 46, RED, ke, z=21)
        ax.add_patch(patches.FancyBboxPatch((1225, 585), 140, 70, boxstyle="round,pad=0,rounding_size=16", fc="white",
                                            ec=PURPLE, lw=3, alpha=ke, zorder=20))
        ptxt(1295, 620, "1/5", 46, PURPLE, ke, z=21)
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((40, 920), 780, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kt), zorder=30))
        ptxt(430, 965, "P(red) = 2/5, unchanged", 42 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("4 red, 6 black balls.", BLACK), ("Draw one, add 2 more", BLACK),
                  ("of its colour.", BLACK), ("Red odds: up or down?", RED)], "PYQ #19 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["r1"]["t0"], 0), ("whoosh", ID["b1"]["t0"], 0),
            ("pop", ID["eq2"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
