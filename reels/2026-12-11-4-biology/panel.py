# ------------------------------------------------------------------ panel: one tree, small thick sun leaves on top, big thin shade leaves below; then leaf sections and a statement check
SUNC = "#ffc83d"; BARK = "#8a5a3b"; LEAFD = "#2f7d2b"; LEAFL = "#7cc46b"; CHL = "#1e7a1e"


def leaf(x, y, L, wd, ang, c, a=1, z=20, ec=BLACK):
    if a <= .01: return
    ca, sa = math.cos(ang), math.sin(ang)
    us = np.linspace(0, 1, 30)
    half = wd / 2 * np.sin(np.pi * us) ** .8
    top = [(x + L * u * ca - h * sa, y + L * u * sa + h * ca) for u, h in zip(us, half)]
    bot = [(x + L * u * ca + h * sa, y + L * u * sa - h * ca) for u, h in zip(us[::-1], half[::-1])]
    ax.add_patch(patches.Polygon(top + bot, closed=True, fc=c, ec=ec, lw=1.8, alpha=a, zorder=z))
    ax.plot([x, x + L * ca], [y, y + L * sa], color="#1d4d1a", lw=1.5, alpha=a, zorder=z + .1)


def tree(cx, base, s=1.0, a=1, z=10, sun=True):
    if a <= .01: return
    ax.add_patch(patches.Rectangle((cx - 22 * s, base - 380 * s), 44 * s, 380 * s, fc=BARK, ec=BLACK, lw=2, alpha=a,
                                   zorder=z))
    for (bx, by, dx, dy) in ((0, -330, -170, -90), (0, -330, 170, -90), (0, -200, -230, 10), (0, -200, 230, 10),
                             (0, -380, 0, -110)):
        ax.plot([cx + bx * s, cx + (bx + dx) * s], [base + by * s, base + (by + dy) * s], color=BARK, lw=10 * s,
                alpha=a, zorder=z, solid_capstyle="round")
    # small thick sun leaves at the top
    for i, (lx, ly) in enumerate(((-170, -420), (-90, -490), (0, -510), (90, -490), (170, -420), (-120, -380),
                                  (120, -380), (40, -440), (-40, -440))):
        leaf(cx + lx * s, base + ly * s, 60 * s, 30 * s, -.6 + .35 * (i % 4), LEAFD, a, z + 1)
    # big thin shade leaves lower down
    for i, (lx, ly) in enumerate(((-260, -180), (-200, -130), (200, -140), (250, -185), (-150, -210), (150, -215))):
        sg = -1 if lx < 0 else 1
        leaf(cx + lx * s, base + ly * s, 120 * s, 60 * s, (math.pi if sg < 0 else 0) + sg * .35, LEAFL, a * .95, z + 1)
    if sun:
        sx, sy = cx + 480 * s, base - 700 * s
        ax.add_patch(patches.Circle((sx, sy), 50 * s, fc=SUNC, ec="#e2a400", lw=2, alpha=a, zorder=z + 2))
        for k in range(10):
            an = k * math.pi / 5
            ax.plot([sx + 62 * s * math.cos(an), sx + 85 * s * math.cos(an)],
                    [sy + 62 * s * math.sin(an), sy + 85 * s * math.sin(an)], color="#e2a400", lw=4 * s, alpha=a,
                    zorder=z + 2)


def section(x, y, w, thick, kind, a=1, z=30, dots=1.0):
    """leaf cross-section: epidermis, palisade (1 or 2 rows), spongy, epidermis; chloroplast dots"""
    if a <= .01: return
    rng = np.random.default_rng(3 if kind == "sun" else 5)
    ax.add_patch(patches.Rectangle((x, y), w, thick, fc="#f3fbe9", ec=BLACK, lw=2, alpha=a, zorder=z))
    ep = 14
    ax.add_patch(patches.Rectangle((x, y), w, ep, fc="#e9f2ff", ec=BLACK, lw=1, alpha=a, zorder=z + .1))
    ax.add_patch(patches.Rectangle((x, y + thick - ep), w, ep, fc="#e9f2ff", ec=BLACK, lw=1, alpha=a, zorder=z + .1))
    rows = 2 if kind == "sun" else 1
    ph = (thick - 2 * ep) * (.62 if kind == "sun" else .4) / rows
    cw = 24
    for r in range(rows):
        for xx in np.arange(x + 3, x + w - cw, cw + 3):
            yy = y + ep + r * ph
            ax.add_patch(patches.FancyBboxPatch((xx, yy + 2), cw, ph - 4, boxstyle="round,pad=0,rounding_size=8",
                                                fc="#dff2cf", ec="#5c8a4a", lw=1, alpha=a, zorder=z + .2))
            for _ in range(int(3 * dots)):
                ax.add_patch(patches.Circle((xx + rng.uniform(5, cw - 5), yy + rng.uniform(6, ph - 6)), 3.4,
                                            fc=CHL, ec="none", alpha=a, zorder=z + .3))
    sp_top = y + ep + rows * ph; sp_h = y + thick - ep - sp_top
    for xx in np.arange(x + 18, x + w - 12, 36):
        for yy in np.arange(sp_top + 14, sp_top + sp_h - 8, 30):
            ax.add_patch(patches.Circle((xx + rng.uniform(-5, 5), yy), 12, fc="#eef8e4", ec="#7aa36a", lw=1, alpha=a,
                                        zorder=z + .2))
            if kind == "shade":
                ax.add_patch(patches.Circle((xx + rng.uniform(-5, 5), yy), 3.2, fc=CHL, ec="none", alpha=a, zorder=z + .3))


def hook_pic(t):
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .3) * k
    tree(640, 860, .48, kk, z=203, sun=False)
    ax.add_patch(patches.Circle((880, 640), 30, fc=SUNC, ec="#e2a400", lw=2, alpha=kk, zorder=206))
    for j in range(10):
        an = j * math.pi / 5
        ax.plot([880 + 38 * math.cos(an), 880 + 52 * math.cos(an)], [640 + 38 * math.sin(an), 640 + 52 * math.sin(an)],
                color="#e2a400", lw=3, alpha=kk, zorder=206)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    ax.add_patch(patches.Rectangle((0, 930), 1400, 100, fc="#b9dc9a", ec="none", zorder=1))
    kt = 1 - ap(t, t1, .5)
    if kt > .01:
        tree(560, 930, 1.0, kt)
        kq = ap(t, 2.6, .4) * kt
        ptxt(960, 430, "sun leaves", 44, LEAFD, kq)
        ax.plot([850, 720], [430, 430], color=LEAFD, lw=3, alpha=kq, zorder=30)
        ptxt(1130, 640, "shade leaves", 44, "#4d9b3d", kq)
        ax.plot([1010, 860], [660, 735], color="#4d9b3d", lw=3, alpha=kq, zorder=30)
        ptxt(220, 110, "Same tree.", 46, BLACK, kq)
        ptxt(220, 190, "Which leaf", 46, BLACK, kq)
        ptxt(220, 270, "is bigger?", 46, RED, kq)
    k1 = ap(t, t1, .5)
    if k1 > .01:
        # the two leaves side by side, with their sections
        ptxt(250, 110, "sun leaf", 46, ORANGE, k1)
        leaf(180, 250, 150, 80, 0, LEAFD, k1, 20)
        ptxt(720, 110, "shade leaf", 46, LEAFD, k1)
        leaf(560, 250, 330, 170, 0, LEAFL, k1, 20)
        ks = ap(t, ID["sz"]["t0"], .5)
        ptxt(250, 360, "small, thick", 40, ORANGE, ks)
        ptxt(720, 400, "big, thin", 40, LEAFD, ks)
        section(100, 470, 300, 260, "sun", ks)
        section(560, 520, 330, 120, "shade", ks)
        ptxt(250, 780, "2 rows of palisade", 34, BLACK, ap(t, ID["why1"]["t0"], .4))
        ptxt(720, 690, "chloroplasts spread out", 34, BLACK, ap(t, ID["why1"]["t0"], .4))
        # stomata on the lower surface: more in the sun leaf
        kst = ap(t, ID["c2"]["t0"], .4)
        if kst > .01:
            for xx in np.arange(120, 390, 34):
                ax.add_patch(patches.Ellipse((xx, 738), 18, 9, fc="white", ec=BLUE, lw=2, alpha=kst, zorder=40))
            for xx in np.arange(590, 880, 90):
                ax.add_patch(patches.Ellipse((xx, 648), 18, 9, fc="white", ec=BLUE, lw=2, alpha=kst, zorder=40))
            ptxt(250, 845, "more stomata", 34, BLUE, kst)
            ptxt(720, 760, "fewer stomata", 34, BLUE, kst)
        # statement check
        kc = ap(t, ID["s2"]["t0"], .4)
        if kc > .01:
            ax.add_patch(patches.FancyBboxPatch((1000, 170), 360, 420, boxstyle="round,pad=0,rounding_size=22",
                                                fc="white", ec=BLACK, lw=3, alpha=kc, zorder=45))
            rows = [("iv", "sz", False), ("i", "c1", True), ("ii", "c2", False), ("iii", "c3", True)]
            for j, (lab, key, ok) in enumerate(rows):
                kk = ap(t, ID["s2"]["t0"] + .1, .3) if key == "sz" else ap(t, ID[key]["t1"], .3)
                y = 240 + 95 * j
                ptxt(1090, y, f"({lab})", 46, BLACK, kc, z=46)
                ptxt(1250, y, "true" if ok else "false", 46, GREEN if ok else RED, kk, z=46)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((1000, 630), 380, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=50))
        ptxt(1190, 685, "(b) i and iii", 46 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=51)
    hook_card(t, [("Top leaves vs low leaves.", BLACK), ("Which one is bigger?", RED)], "PYQ #44 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["sz"]["t0"], 0),
            ("pop", ID["c1"]["t1"], 0), ("pop", ID["c2"]["t1"], 0), ("pop", ID["c3"]["t1"], 0), ("pop", ID["tot"]["t0"], 0)]
