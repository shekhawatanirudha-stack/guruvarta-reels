# ------------------------------------------------------------------ panel: a ladder slides down a wall; at top height 1 m the foot moves at 25/√3 cm/s
WALLC = "#c9b79c"; FLOORC = "#d8cbb5"; WOOD = "#b07a3a"
SCL = 300          # panel units per metre


def scene(x0, y0, s, yh, a=1, z=10, labels=False):
    """wall at x0, floor at y0, scale s (units per m), top height yh (m). returns top and foot points"""
    if a <= .01: return None
    xf = math.sqrt(max(0, 4 - yh * yh))
    ax.add_patch(patches.Rectangle((x0 - 40 * s / SCL, y0 - 2.2 * s), 40 * s / SCL, 2.2 * s, fc=WALLC, ec=BLACK, lw=2,
                                   alpha=a, zorder=z))
    for k in range(1, 8):
        yy = y0 - k * .3 * s
        ax.plot([x0 - 40 * s / SCL, x0], [yy, yy], color="#a8957a", lw=1.5, alpha=a, zorder=z + .1)
    ax.add_patch(patches.Rectangle((x0 - 40 * s / SCL, y0), 2.6 * s, 30 * s / SCL, fc=FLOORC, ec=BLACK, lw=2, alpha=a,
                                   zorder=z))
    top = (x0, y0 - yh * s); foot = (x0 + xf * s, y0)
    dx, dy = foot[0] - top[0], foot[1] - top[1]
    L = math.hypot(dx, dy); nx, ny = -dy / L * 14 * s / SCL, dx / L * 14 * s / SCL
    for sgn in (-1, 1):
        ax.plot([top[0] + sgn * nx + 6, foot[0] + sgn * nx], [top[1] + sgn * ny, foot[1] + sgn * ny - 4], color=WOOD,
                lw=6 * s / SCL + 1, alpha=a, zorder=z + 2, solid_capstyle="round")
    for k in range(1, 9):
        u = k / 9
        px, py = top[0] + dx * u, top[1] + dy * u
        ax.plot([px - nx, px + nx], [py - ny, py + ny], color=WOOD, lw=4 * s / SCL + 1, alpha=a, zorder=z + 2)
    return top, foot


def arrow(x0, y0, x1, y1, c, a=1, z=40, lw=7):
    if a <= .01: return
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle="-|>,head_length=1.2,head_width=.7", color=c, lw=lw, alpha=a))


def hook_pic(t):
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .3) * k
    ax.add_patch(patches.Rectangle((300, 560), 800, 300, fc="#fffdf7", ec="none", alpha=kk, zorder=202.5))
    yh = 1.8 - .5 * ((t * .6) % 1)
    r = scene(560, 830, 130, yh, kk, z=203)
    if r:
        (tx, ty), (fx, fy) = r
        arrow(tx - 30, ty, tx - 30, ty + 70, BLUE, kk, z=210, lw=5)
        ptxt(tx - 140, ty + 30, "25 cm/s", 34, BLUE, kk, z=211)
        arrow(fx + 10, fy - 25, fx + 80, fy - 25, ORANGE, kk, z=210, lw=5)
        ptxt(fx + 130, fy - 70, "?", 70, ORANGE, kk, z=211)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    X0, Y0 = 200, 840
    if t < t1:
        loop = 3.4
        u = min(1, (t % loop) / 2.6)
        yh = 1.9 - .9 * u
    else:
        yh = 1.0
    top, foot = scene(X0, Y0, SCL, yh)
    if t < t1:
        arrow(X0 - 70, top[1] - 20, X0 - 70, top[1] + 90, BLUE, ap(t, 2.4, .3))
        ptxt(X0 - 20, top[1] - 60, "25 cm/s down", 40, BLUE, ap(t, 2.4, .3), ha="left")
        kq = ap(t, 2.6, .4)
        ptxt(900, 140, "How fast does the foot slide?", 42, BLACK, kq)
        ptxt(930, 205, "(when the top is 1 m up)", 38, MUT, kq)
        arrow(foot[0] + 20, Y0 - 40, foot[0] + 140, Y0 - 40, ORANGE, kq)
        ptxt(foot[0] + 80, Y0 - 100, "?", 70, ORANGE, kq)
    else:
        k1 = ap(t, t1, .5)
        ptxt(X0 - 80, (top[1] + Y0) / 2, "y", 54, BLUE, k1)
        ks0 = ap(t, ID["sub"]["t0"], .5)
        ptxt((X0 + foot[0]) / 2, Y0 + 80, "x", 54, ORANGE, k1 * (1 - ks0))
        ptxt((X0 + foot[0]) / 2 + 60, (top[1] + Y0) / 2 - 40, "2 m", 50, GREEN, k1)
        ax.plot([X0, X0 + 30, X0 + 30], [Y0 - 30, Y0 - 30, Y0], color=BLACK, lw=3, alpha=k1, zorder=20)
        ke = ap(t, ID["eq"]["t0"], .5)
        if ke > .01:
            ax.add_patch(patches.FancyBboxPatch((830, 110), 500, 130, boxstyle="round,pad=0,rounding_size=22",
                                                fc="white", ec=BLACK, lw=3, alpha=ke, zorder=25))
            ptxt(1080, 175, "x² + y² = 4", 54, BLACK, ke, z=26)
        ks = ap(t, ID["sub"]["t0"], .5)
        if ks > .01:
            ptxt(X0 + 100, top[1] - 10, "y = 1 m", 40, BLUE, ks, ha="left")
            ptxt((X0 + foot[0]) / 2, Y0 + 80, "x = √3 m", 44, ORANGE, ks)
        kd = ap(t, ID["d"]["t0"], .5)
        if kd > .01:
            arrow(X0 - 70, top[1] - 40, X0 - 70, top[1] + 120 * kd, BLUE, kd)
            ptxt(X0 - 30, top[1] - 80, "25", 44, BLUE, kd, ha="left")
        kv = ap(t, ID["val"]["t0"], .6)
        if kv > .01:
            arrow(foot[0] + 20, Y0 - 40, foot[0] + 20 + 160 * .577 * kv, Y0 - 40, ORANGE, kv)
            ptxt(foot[0] + 70, Y0 - 100, "14.4", 44, ORANGE, kv)
        kl = ap(t, ID["slow"]["t0"], .5)
        if kl > .01:
            ax.add_patch(patches.FancyBboxPatch((800, 290), 570, 250, boxstyle="round,pad=0,rounding_size=22",
                                                fc="white", ec=PURPLE, lw=3, alpha=kl, zorder=25))
            ptxt(1085, 345, "top:   25 cm/s", 40, BLUE, kl, z=26)
            ptxt(1085, 415, "foot:  14.4 cm/s", 40, ORANGE, kl, z=26)
            ptxt(1085, 485, "slower!", 42, PURPLE, kl, z=26)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((700, 580), 690, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1045, 635, "foot speed = 25/√3 cm/s", 40 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("Ladder top slides 25 cm/s.", BLACK), ("Foot: faster or slower?", RED)], "PYQ #43 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["val"]["t0"], 0), ("pop", ID["slow"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
