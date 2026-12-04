
# ------------------------------------------------------------------ panel: tower, falling ball, squares picture
GY, TOPY = 900, 210            # ground and tower top (panel units); 300 m = 690 units
TF = 6.0                       # physical fall time (s)


def fall_state(t):
    t0 = ID["s2"]["t0"]; dur = 5.0
    tau = min(TF, max(0, (t - t0) / dur * TF))
    s = 20 * tau + 5 * tau * tau
    return tau, s, 20 + 10 * tau


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    # ground and tower
    ax.add_patch(patches.Rectangle((0, GY), 1400, 130, fc="#e6dcc8", ec="none", zorder=2))
    ax.plot([0, 1400], [GY, GY], color=BLACK, lw=3, zorder=3)
    ax.add_patch(patches.Rectangle((150, TOPY), 150, GY - TOPY, fc="#c9b79c", ec=BLACK, lw=3, zorder=4))
    for yy in range(TOPY + 40, GY, 60):
        ax.add_patch(patches.Rectangle((185, yy), 30, 26, fc="#8fb3d9", ec=BLACK, lw=1.5, zorder=5))
        ax.add_patch(patches.Rectangle((235, yy), 30, 26, fc="#8fb3d9", ec=BLACK, lw=1.5, zorder=5))
    # height ruler
    kr = ap(t, ID["s1"]["t0"], .5)
    ax.annotate("", xy=(360, TOPY), xytext=(360, GY), arrowprops=dict(arrowstyle="<->", lw=3, color=PURPLE, alpha=kr), zorder=6)
    ptxt(380, (TOPY + GY) / 2, "h = ?" if t < ID["tot"]["t0"] else "h = 300 m", 46, PURPLE, kr, ha="left")
    # falling ball
    tau, s, v = fall_state(t)
    yb = TOPY - 30 + (GY - 30 - (TOPY - 30)) * s / 300
    ax.add_patch(patches.Circle((640, yb), 28, fc=RED, ec="#7a1d16", lw=3, zorder=20))
    ax.add_patch(patches.Circle((632, yb - 8), 8, fc="white", alpha=.6, zorder=21))
    ka = ap(t, ID["eq"]["t0"], .4)
    if ka > 0:
        L = 3.2 * v
        ax.annotate("", xy=(640, yb + 32 + L), xytext=(640, yb + 32),
                    arrowprops=dict(arrowstyle="-|>,head_length=1.2,head_width=.6", lw=6, color=GREEN, alpha=ka), zorder=19)
    ax.add_patch(patches.FancyBboxPatch((560, 40), 380, 130, boxstyle="round,pad=0,rounding_size=18", fc="white", ec=GREEN, lw=3, zorder=30))
    ptxt(580, 75, f"v = {v:.0f} m/s", 48, GREEN, 1, ha="left", z=31)
    ptxt(580, 135, f"fallen = {s:.0f} m", 40, INKB, 1, ha="left", z=31, font="K")
    if t >= ID["s2"]["t0"] and tau < TF:
        ptxt(960, 105, "slow motion", 36, MUT, 1, ha="left", font="C")
    # squares picture of v² - u² = 2gh
    kq = ap(t, ID["num"]["t0"], .5)
    if kq > 0:
        x0, y0, S = 760, 830, 560 / 80
        big = 80 * S * back((t - ID["num"]["t0"]) / .6); small = 20 * S * back((t - ID["num"]["t0"] - .4) / .6)
        ax.add_patch(patches.Rectangle((x0, y0 - big), big, big, fc="#e6f6ec", ec=GREEN, lw=4, alpha=kq, zorder=10))
        kl = ap(t, ID["pic"]["t0"], .5)
        if kl > 0:
            pts = [(x0 + small, y0), (x0 + big, y0), (x0 + big, y0 - big), (x0, y0 - big), (x0, y0 - small), (x0 + small, y0 - small)]
            ax.add_patch(patches.Polygon(pts, fc=RED, alpha=.30 * kl, ec=RED, lw=3, zorder=11))
            ptxt(x0 + big * .55, y0 - big * .55, "2gh = 6000", 50, RED, kl)
        ax.add_patch(patches.Rectangle((x0, y0 - small), small, small, fc="#dbe9ff", ec=BLUE, lw=4, alpha=kq, zorder=12))
        ptxt(x0 + small / 2, y0 - small / 2, "20²", 36, BLUE, kq, z=13)
        ptxt(x0 + big / 2, y0 - big - 30, "80² = 6400", 42, GREEN, kq)
        ptxt(x0 + small / 2, y0 + 40, "400", 34, BLUE, kq)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ptxt(1060, 960, "h = 6000 / 20 = 300 m", 50 * max(.3, min(1.1, kb)), GREEN, min(1, kb))
    hook_card(t, [("Thrown DOWN at 20 m/s,", BLACK), ("lands at 80 m/s.", BLACK), ("How tall is the tower?", RED)], "PYQ #6")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("whoosh", ID["s2"]["t0"], 0), ("pop", ID["num"]["t0"], 0), ("pop", ID["pic"]["t0"], 0), ("pop", 0.05, 0)]
