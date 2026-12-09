# ------------------------------------------------------------------ panel: four microbes over a salt lake; brine pulls water out of a normal cell; dropped in, only the archaebacterium survives
LAKE = "#f2b8c6"; LAKE2 = "#e88aa3"; SALT = "#ffffff"
LY = 620                       # lake surface y
CANDS = [("Myco", 200, "#b5835a"), ("Archaea", 520, "#d0392f"), ("Eu", 840, "#6d3fc4"), ("Cyano", 1140, "#1f8a7a")]


def microbe(kind, x, y, a=1, shrink=0.0, sc=1.4):
    """shrink 0..1: 1 = shrivelled and grey"""
    if a <= .01: return
    name, _, col = kind
    c = col if shrink < .5 else "#9aa0a6"
    s = sc * (1 - .45 * shrink)
    if name == "Cyano":
        for j in range(3):
            ax.add_patch(patches.Circle((x - 56 * s + 56 * s * j, y), 28 * s, fc=c, ec=BLACK, lw=2, alpha=a, zorder=20))
    elif name == "Archaea":
        th = np.linspace(0, 2 * math.pi, 40)
        r = 52 * s * (1 + .12 * np.sin(5 * th))
        ax.add_patch(patches.Polygon(np.c_[x + r * np.cos(th), y + r * np.sin(th)], closed=True, fc=c, ec=BLACK, lw=2.5,
                                     alpha=a, zorder=20))
    else:
        w = (130 if name == "Myco" else 110) * s
        ax.add_patch(patches.FancyBboxPatch((x - w / 2, y - 26 * s), w, 52 * s,
                                            boxstyle=f"round,pad=0,rounding_size={24 * s}", fc=c, ec=BLACK, lw=2.5,
                                            alpha=a, zorder=20))
    if shrink > .3:   # wrinkles
        for dx in (-18, 0, 18):
            ax.plot([x + dx * s - 6, x + dx * s + 6], [y - 8, y + 8], color=BLACK, lw=2, alpha=a * shrink, zorder=21)


def lake():
    ax.add_patch(patches.Rectangle((0, LY), 1400, 1030 - LY, fc=LAKE, ec="none", zorder=2))
    ax.add_patch(patches.Rectangle((0, LY + 220), 1400, 1030 - LY - 220, fc=LAKE2, ec="none", alpha=.5, zorder=2))
    xs = np.linspace(0, 1400, 80)
    ax.plot(xs, LY + 5 * np.sin(xs / 45), color="white", lw=3, zorder=3)
    rng = np.random.default_rng(7)
    for _ in range(22):
        x = rng.uniform(20, 1280); y = rng.uniform(LY - 28, LY - 6); s = rng.uniform(10, 20)
        ax.add_patch(patches.Rectangle((x, y), s, s, angle=rng.uniform(0, 40), fc=SALT, ec="#c9c9c9", lw=1.5, zorder=4))
    ptxt(1150, 980, "salt lake", 40, "#8c2440", 1, font="Kb", z=5)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    lake()
    if t < t1:
        for i, cd in enumerate(CANDS):
            bob = 10 * math.sin(t * 3 + i)
            microbe(cd, cd[1], 330 + bob)
            ptxt(cd[1], 450, cd[0], 38, cd[2], 1)
        kq = ap(t, 2.5, .4)
        ptxt(650, 170, "Drop them in the brine.", 50, BLACK, kq)
        ptxt(650, 760, "Who is still alive?", 54, RED, kq * ap(t, 3.2, .4))
    elif t < t2:
        # a normal cell in brine: water leaves, the cell shrivels
        k = ap(t, t1, .4)
        u = ap(t, ID["osm"]["t0"], 1.4)
        r = 150 - 55 * u
        th = np.linspace(0, 2 * math.pi, 60)
        rr = r * (1 + .07 * u * np.sin(9 * th))
        ax.add_patch(patches.Polygon(np.c_[650 + rr * np.cos(th), 360 + rr * np.sin(th)], closed=True, fc="#cfe8d8",
                                     ec=GREEN, lw=4, alpha=k, zorder=10))
        ax.add_patch(patches.Circle((650, 360), 34, fc="#8fbf9f", ec=BLACK, lw=2, alpha=k, zorder=11))
        for j in range(10):
            ang = 2 * math.pi * j / 10
            ph = ((t - t1) * .8 + j * .1) % 1
            d = 110 + 120 * ph
            ax.add_patch(patches.Circle((650 + d * math.cos(ang), 360 + d * math.sin(ang)), 13, fc="#6fb6ff",
                                        ec="#1f6feb", lw=1.5, alpha=k * (1 - ph), zorder=12))
        ptxt(650, 120, "a normal cell in brine", 44, MUT, k, font="K")
        ptxt(650, 560, "water out: it shrivels", 48, RED, ap(t, ID["osm"]["t0"] + .3, .4), z=12)
    else:
        kd = ap(t, t2 + .2, 1.0)
        for i, cd in enumerate(CANDS):
            y = 330 + (780 - 330) * kd
            sh = 0 if cd[0] == "Archaea" else ap(t, t2 + 1.2, .8)
            microbe(cd, cd[1], y, 1, sh)
            ptxt(cd[1], y - 125, cd[0], 38, cd[2] if sh < .5 else MUT, 1)
            if cd[0] == "Archaea":
                kg = ap(t, t2 + 1.4, .4)
                ax.add_patch(patches.Circle((cd[1], y), 95, fc="none", ec=GREEN, lw=5, alpha=kg, zorder=19))
                ptxt(cd[1], y + 125, "alive", 40, GREEN, kg, z=21)
        kh = ap(t, ID["halo"]["t0"], .4)
        ptxt(650, 200, "salt lover = archaebacterium", 50, GREEN, kh)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((230, 290), 840, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(650, 345, "Answer: Archaebacteria", 48 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("A lake saltier than sea.", BLACK), ("Most cells shrivel here.", BLACK),
                  ("Who survives the salt?", RED)], "PYQ #36 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["s2"]["t0"] + 1.4, 0), ("pop", ID["tot"]["t0"], 0)]
