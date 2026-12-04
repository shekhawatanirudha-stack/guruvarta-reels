
# ------------------------------------------------------------------ panel: DNA ladder unrolling next to a student
BASEC = ["#e8590c", "#1f6feb", "#2f9e44", "#d6336c"]


def helix(x0, y0, y1, k, ph):
    """vertical double helix from y0 to y0+(y1-y0)*k"""
    yy = np.linspace(y0, y0 + (y1 - y0) * k, 120)
    if len(yy) < 2 or k <= 0: return
    a = 55 * np.sin((yy - y0) / 38 + ph); b = 55 * np.sin((yy - y0) / 38 + ph + np.pi)
    for i in range(0, len(yy), 6):
        ax.plot([x0 + a[i], x0 + b[i]], [yy[i], yy[i]], color=BASEC[(i // 6) % 4], lw=4, zorder=6)
    ax.plot(x0 + a, yy, color=BLUE, lw=5, zorder=7)
    ax.plot(x0 + b, yy, color=RED, lw=5, zorder=7)


def person(x, ground, h):
    s = h / 600
    ax.add_patch(patches.Circle((x, ground - 540 * s), 55 * s, fc="#f3c9a0", ec=BLACK, lw=3, zorder=8))
    ax.add_patch(patches.FancyBboxPatch((x - 70 * s, ground - 470 * s), 140 * s, 230 * s, boxstyle="round,pad=0,rounding_size=20", fc=ORANGE, ec=BLACK, lw=3, zorder=8))
    for dx in (-35, 35):
        ax.plot([x + dx * s, x + dx * s * 1.2], [ground - 240 * s, ground], color=BLACK, lw=10, zorder=7, solid_capstyle="round")
        ax.plot([x + dx * 2 * s, x + dx * 2.6 * s], [ground - 450 * s, ground - 300 * s], color=BLACK, lw=8, zorder=7, solid_capstyle="round")


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    G = 930
    ax.plot([60, 1340], [G, G], color=BLACK, lw=3, zorder=4)
    ph = t * 1.4
    t1 = ID["eq"]["t0"]
    # zoomed ladder at first: count base pairs
    if t < ID["s3"]["t0"]:
        helix(260, 120, 900, ap(t, 2.4, 1.5), ph)
        ptxt(340, 90, "zoom: 1 rung = 0.34 nm", 34, RED, ap(t, t1, .4))
        kc = ap(t, t1, 2.5)
        n = 6.6 * kc
        ax.add_patch(patches.FancyBboxPatch((480, 200), 820, 260, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=BLUE, lw=3, zorder=20))
        ptxt(890, 260, "base pairs counted", 38, BLUE, 1, z=21)
        ptxt(890, 350, f"{n:.1f} × 10⁹", 70, BLUE, 1, z=21)
        km = ap(t, ID["mul"]["t0"], .6)
        if km > 0:
            ax.add_patch(patches.FancyBboxPatch((480, 520), 820, 220, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=3, alpha=km, zorder=20))
            ptxt(890, 580, "stretched out length", 38, GREEN, km, z=21)
            ptxt(890, 665, "2.244 × 10⁹ nm", 62, GREEN, km, z=21)
    else:
        # real-world scale: 2.2 m DNA beside a 1.7 m student
        k = ap(t, ID["s3"]["t0"], 1.2)
        SC = 360          # panel units per metre
        top = G - 2.2 * SC * k
        if k > 0: helix(820, G, top, 1, ph)
        person(1050, G, 1.7 * SC)
        ptxt(1050, G - 1.7 * SC - 50, "you: 1.7 m", 38, ORANGE, 1)
        ax.annotate("", xy=(680, top), xytext=(680, G), arrowprops=dict(arrowstyle="<->", lw=3, color=GREEN), zorder=9)
        ptxt(570, (top + G) / 2, f"{2.2 * k:.1f} m", 60, GREEN, 1)
        for m in (0, 1, 2):
            ax.plot([650, 710], [G - m * SC, G - m * SC], color=MUT, lw=2, zorder=3)
        kp = ap(t, ID["pic"]["t0"], .5)
        if kp > 0:
            ax.add_patch(patches.Circle((230, 300), 110, fc="#f3e8ff", ec=PURPLE, lw=4, alpha=kp, zorder=10))
            ax.add_patch(patches.Circle((230, 300), 45, fc="#d0bfff", ec=PURPLE, lw=3, alpha=kp, zorder=11))
            ptxt(230, 460, "one cell, nucleus 6 µm", 34, PURPLE, kp)
            ptxt(230, 140, "all of it fits in here", 34, PURPLE, kp)
    hook_card(t, [("Your DNA, stretched out,", BLACK), ("is longer than you.", BLACK), ("How long exactly?", RED)], "PYQ #9")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["eq"]["t0"], 0), ("pop", ID["mul"]["t0"], 0), ("whoosh", ID["s3"]["t0"], 0), ("pop", ID["pic"]["t0"], 0)]
