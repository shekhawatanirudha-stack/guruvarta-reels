# ------------------------------------------------------------------ panel: 6 girls + 4 boys; two cases (15 + 80 teams); a crown hops over the 4 members (x 4)
GIRL = "#8e44ad"; BOY = "#1f6feb"; GOLD = "#f2b705"


def person(x, y, girl, k=1, sel=False, sc=1.0):
    if k <= .01: return
    c = GIRL if girl else BOY
    if sel:
        ax.add_patch(patches.Circle((x, y + 10 * sc), 48 * sc, fc="#fff3b0", ec=GOLD, lw=3, alpha=k, zorder=9))
    ax.add_patch(patches.Circle((x, y - 22 * sc), 18 * sc, fc=SKIN, ec=BLACK, lw=2, alpha=k, zorder=11))
    if girl:
        body = [(x - 26 * sc, y + 46 * sc), (x + 26 * sc, y + 46 * sc), (x, y - 4 * sc)]
        ax.add_patch(patches.Polygon(body, closed=True, fc=c, ec=BLACK, lw=2, alpha=k, zorder=10))
    else:
        ax.add_patch(patches.FancyBboxPatch((x - 20 * sc, y - 2 * sc), 40 * sc, 48 * sc,
                                            boxstyle="round,pad=0,rounding_size=8", fc=c, ec=BLACK, lw=2, alpha=k,
                                            zorder=10))


def crown(x, y, k=1, sc=1.0):
    if k <= .01: return
    pts = [(x - 24 * sc, y), (x - 24 * sc, y - 26 * sc), (x - 12 * sc, y - 12 * sc), (x, y - 32 * sc),
           (x + 12 * sc, y - 12 * sc), (x + 24 * sc, y - 26 * sc), (x + 24 * sc, y)]
    ax.add_patch(patches.Polygon(pts, closed=True, fc=GOLD, ec="#a07800", lw=2, alpha=k, zorder=20))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # the club
    xs = [150 + 105 * i for i in range(10)]
    girls = [True] * 6 + [False] * 4
    if t < ID["c"]["t0"]:
        rng = np.random.default_rng(int(t * 2.5))
        pick = set(rng.choice(10, 4, replace=False).tolist())
        nb = sum(1 for i in pick if not girls[i])
    else:
        pick = set(); nb = 0
    for i, x in enumerate(xs):
        person(x, 210, girls[i], 1, i in pick)
    ptxt(412, 310, "6 girls", 38, GIRL, 1)
    ptxt(1042, 310, "4 boys", 38, BOY, 1)
    if t < ID["c"]["t0"] and t > 2.6:
        ok = nb <= 1
        ptxt(700, 380, "allowed" if ok else f"{nb} boys: not allowed", 40, GREEN if ok else RED, 1)
        kq = ap(t, 2.6, .4)
        ptxt(700, 620, "Pick 4.  At most 1 boy.", 52, BLACK, kq)
        ptxt(700, 720, "Then crown a captain.", 52, RED, kq * ap(t, 3.4, .4))
    # two cases
    kc = ap(t, ID["c"]["t0"], .5)
    if kc > .01:
        for (x0, lab, n_g, n_b, val, col) in ((80, "0 boys", 4, 0, "⁶C₄ = 15", GIRL), (720, "1 boy", 3, 1, "4 × 20 = 80", BOY)):
            ax.add_patch(patches.FancyBboxPatch((x0, 360), 560, 300, boxstyle="round,pad=0,rounding_size=24",
                                                fc="white", ec=col, lw=4, alpha=kc, zorder=5))
            ptxt(x0 + 280, 400, lab, 40, col, kc)
            for j in range(4):
                person(x0 + 100 + 120 * j, 500, j < n_g, kc, False, sc=.9)
            ptxt(x0 + 280, 615, val, 46, col, ap(t, ID["c"]["t0"] + .5, .4))
        kt = ap(t, ID["teams"]["t0"], .4)
        ptxt(700, 712, "15 + 80 = 95 teams", 48, ORANGE, kt)
    # captain
    k2 = ap(t, t2, .5)
    if k2 > .01:
        team = [True, True, True, False]
        cx = [460, 610, 760, 910]
        for j, x in enumerate(cx):
            person(x, 860, team[j], k2, False, sc=1.1)
        hop = int(max(0, t - t2 - .3) / .5) % 4
        crown(cx[hop], 812, k2, sc=1.1)
        ptxt(250, 860, "captain?", 40, RED, k2)
        ptxt(1120, 860, "4 ways", 44, RED, k2)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((230, 950), 940, 66, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kb), zorder=30))
        ptxt(700, 983, "95 teams × 4 captains = 380", 40 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("6 girls, 4 boys.", BLACK), ("Team of 4 + a captain.", BLACK), ("At most 1 boy: 95 or 380?", RED)],
              "PYQ #27 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["c"]["t0"], 0), ("pop", ID["teams"]["t0"], 0),
            ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
