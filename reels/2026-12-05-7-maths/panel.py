
# ------------------------------------------------------------------ panel: hexagon, cycling through all 20 triangles
from itertools import combinations as _comb
HX, HY, HR = 470, 540, 330
VERT = [(HX + HR * np.cos(np.pi / 2 + i * np.pi / 3), HY - HR * np.sin(np.pi / 2 + i * np.pi / 3)) for i in range(6)]
NAMES = "ABCDEF"
TRIS = list(_comb(range(6), 3))
EQ = [(0, 2, 4), (1, 3, 5)]


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    ax.add_patch(patches.Polygon(VERT, closed=True, fc="#fff6d6", ec=BLACK, lw=4, zorder=3))
    for i, (x, y) in enumerate(VERT):
        ax.add_patch(patches.Circle((x, y), 16, fc=ORANGE, ec=BLACK, lw=2, zorder=8))
        dx, dy = (x - HX) / HR, (y - HY) / HR
        ptxt(x + 50 * dx, y + 50 * dy, NAMES[i], 44, BLACK, 1, z=9)
    t1 = ID["tot20"]["t0"]; t2 = ID["skip"]["t0"]
    seen = 0
    if t >= t1:
        # flick through all 20 triangles, faster and faster
        span = max(.1, t2 - t1 - .3)
        seen = min(20, int(20 * ((t - t1) / span) ** .8) + 1)
        if t < t2:
            tri = TRIS[seen - 1]
            col = GREEN if tri in EQ else BLUE
            ax.add_patch(patches.Polygon([VERT[k] for k in tri], closed=True, fc=col, alpha=.25, ec=col, lw=5, zorder=5))
            ptxt(HX, HY, "".join(NAMES[k] for k in tri), 46, col, 1, z=9)
    if t >= t2:
        seen = 20
        kA = ap(t, ID["two"]["t0"], .5); kB = ap(t, ID["two"]["t0"] + .7, .5)
        for tri, col, kk in ((EQ[0], GREEN, kA), (EQ[1], PURPLE, kB)):
            if kk > 0:
                ax.add_patch(patches.Polygon([VERT[k] for k in tri], closed=True, fc=col, alpha=.22 * kk, ec=col, lw=6, zorder=5))
        # skip arrows: A -> C -> E
        ks = ap(t, t2, .8)
        for a, b in ((0, 2), (2, 4), (4, 0)):
            if ks > 0 and t < ID["two"]["t0"] + .7:
                (x1, y1), (x2, y2) = VERT[a], VERT[b]
                ax.annotate("", xy=(x1 + (x2 - x1) * ks, y1 + (y2 - y1) * ks), xytext=(x1, y1),
                            arrowprops=dict(arrowstyle="-|>", lw=3, color=GREEN, connectionstyle="arc3,rad=0"), zorder=7)
    # tally board
    ax.add_patch(patches.FancyBboxPatch((900, 170), 440, 520, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=BLUE, lw=3, zorder=20))
    ptxt(1120, 215, "triangles", 40, BLUE, 1, z=21)
    for j in range(20):
        cx, cy = 950 + (j % 5) * 85, 290 + (j // 5) * 85
        on = j < seen
        is_eq = TRIS[j] in EQ
        fc = (GREEN if j == 5 else PURPLE) if (is_eq and t >= ID["two"]["t0"]) else ("#dbe9ff" if on else "#f2f2f2")
        ax.add_patch(patches.RegularPolygon((cx + 20, cy + 10), 3, radius=32, fc=fc, ec=BLUE if on else "#cccccc", lw=2, zorder=21))
    ptxt(1120, 650, f"{seen} / 20", 50, BLUE, 1, z=21)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ptxt(1120, 820, "P = 2/20 = 1/10", 54 * max(.3, min(1.1, kb)), GREEN, min(1, kb))
    hook_card(t, [("Pick 3 hexagon corners.", BLACK), ("Chance of an", BLACK), ("equilateral triangle?", RED)], "PYQ #8")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["tot20"]["t0"], 0), ("pop", ID["two"]["t0"], 0), ("pop", ID["two"]["t0"] + .7, 0), ("pop", ID["tot"]["t0"], 0)]
