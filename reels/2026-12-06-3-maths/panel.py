# ------------------------------------------------------------------ panel: 1000 computers, defective ones removed
from matplotlib.colors import to_rgba
GX0, GY0, CS, NC, NR = 150, 210, 26, 40, 25
_rng = np.random.default_rng(16)
_cells = [(c, r) for c in range(NC) for r in range(NR)]
_t1 = [i for i, (c, r) in enumerate(_cells) if c < 8]
_t2 = [i for i, (c, r) in enumerate(_cells) if c >= 8]
DEF = set(_rng.choice(_t1, 50, replace=False).tolist()) | set(_rng.choice(_t2, 20, replace=False).tolist())
XY = np.array([(GX0 + CS * c + CS / 2, GY0 + CS * r + CS / 2) for c, r in _cells])
ORD = np.array([r * NC + c for c, r in _cells])  # pop-in order: row by row


def mix(a, b, k):
    a, b = np.array(to_rgba(a)), np.array(to_rgba(b)); return a + (b - a) * k


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    kpop = min(1, max(0, (t - 0.9) / 3.0))
    kc = ap(t, ID["s1"]["t0"], .6)
    kd1 = ap(t, ID["t1"]["t0"], .6); kd2 = ap(t, ID["t2"]["t0"], .6)
    kw = ap(t, ID["why"]["t0"], .6); kp = ap(t, ID["pic"]["t0"], .6)
    cols, sizes = [], []
    for i, (c, r) in enumerate(_cells):
        shown = ORD[i] < kpop * 1000
        base = mix("#c9ced4", "#f2b8b2" if c < 8 else "#bcd4fb", kc)
        if i in DEF:
            kd = kd1 if c < 8 else kd2
            col = mix(base, "#7a1d16", kd); col[3] = 1 - .85 * kw
        else:
            col = mix(base, "#f7d9d6" if c < 8 else "#57c27f", kp * (0.4 if c < 8 else 1))
        if not shown: col[3] = 0
        cols.append(col)
    sz = (CS * .78 * 72 / 100 * 0.7 * 100 / 72) ** 2  # marker size in points^2 (panel axes scale ~0.7 px per unit)
    ax.scatter(XY[:, 0], XY[:, 1], s=(CS * 0.7 * 0.8) ** 2 * (72 / 100) ** 2, c=np.array(cols), marker="s", lw=0, zorder=5)
    # crosses on defective
    for i in DEF:
        c, r = _cells[i]; kd = kd1 if c < 8 else kd2
        a = kd * (1 - kw)
        if a > .02:
            x, y = XY[i]; d = 8
            ax.plot([x - d, x + d], [y - d, y + d], color="white", lw=2, alpha=a, zorder=6)
            ax.plot([x - d, x + d], [y + d, y - d], color="white", lw=2, alpha=a, zorder=6)
    # divider and labels
    xd = GX0 + 8 * CS
    ax.plot([xd, xd], [GY0 - 20, GY0 + NR * CS + 20], color=BLACK, lw=4, alpha=kc, zorder=7)
    ptxt(GX0 + 4 * CS, 160, "T1: 200", 40, RED, kc)
    ptxt(xd + 16 * CS, 160, "T2: 800", 40, BLUE, kc)
    if t < ID["s1"]["t0"]:
        ptxt(700, 120, "1000 computers", 44, BLACK, ap(t, 1.0, .4) * (1 - kc))
    yb = GY0 + NR * CS + 70
    ptxt(GX0 + 4 * CS, yb, "50 bad", 36, "#7a1d16", kd1 * (1 - kw), font="K")
    ptxt(xd + 16 * CS, yb, "20 bad", 36, "#7a1d16", kd2 * (1 - kw), font="K")
    ptxt(GX0 + 4 * CS, yb, "150 fine", 38, RED, kw)
    ptxt(xd + 16 * CS, yb, "780 fine", 42, GREEN, kw)
    if kp > 0:
        ax.add_patch(patches.FancyBboxPatch((xd + 4, GY0 - 6), 32 * CS - 8, NR * CS + 12, boxstyle="round,pad=0,rounding_size=10",
                                            fc="none", ec=GREEN, lw=5, alpha=kp, zorder=8))
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((330, 420), 740, 150, boxstyle="round,pad=0,rounding_size=24", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kt), zorder=30))
        ptxt(700, 495, "780 / 930 = 78/93", 64 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("This computer works fine.", BLACK), ("Plant T1 or plant T2:", BLACK), ("which one made it?", RED)],
              "PYQ #15 of 100", t_end=1.0)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 0.9, 0), ("pop", ID["t1"]["t0"], 0), ("pop", ID["t2"]["t0"], 0),
            ("whoosh", ID["why"]["t0"], 0), ("pop", ID["pic"]["t0"], 0)]
