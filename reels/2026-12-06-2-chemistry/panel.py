# ------------------------------------------------------------------ panel: hydrogen energy levels + spectrum strip
LEV = {1: 880, 2: 560, 3: 380, 4: 280, 5: 225, 6: 190}
def lev_y(n): return LEV[n]


def lam_y(l): return 180 + 700 * math.log(l / 90) / math.log(2000 / 90)


def wl_rgb(l):
    if l < 380: return (0.55, 0.45, 0.75)
    if l > 750: return (0.55, 0.25, 0.2)
    if l < 440: r, g_, b = -(l - 440) / 60, 0, 1
    elif l < 490: r, g_, b = 0, (l - 440) / 50, 1
    elif l < 510: r, g_, b = 0, 1, -(l - 510) / 20
    elif l < 580: r, g_, b = (l - 510) / 70, 1, 0
    elif l < 645: r, g_, b = 1, -(l - 645) / 65, 0
    else: r, g_, b = 1, 0, 0
    return (r, g_, b)


def lam(n1, n2): return 1e9 / (1.097e7 * (1 / n1 ** 2 - 1 / n2 ** 2))


SER = [("ly", 1, (2, 3, 4), 190, 70, PURPLE), ("ba", 2, (3, 4, 5, 6), 340, 55, RED), ("pa", 3, (4, 5), 560, 55, ORANGE)]
SX0, SX1 = 760, 860


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    # energy levels
    for n in range(1, 7):
        y = lev_y(n)
        ax.plot([140, 660], [y, y], color=BLACK, lw=3 if n <= 4 else 1.5, zorder=5)
        if n <= 4: ptxt(100, y, f"n={n}", 34, INKB, 1, font="K")
    ptxt(400, 960, "hydrogen energy levels", 38, MUT, 1, font="C")
    # spectrum strip (log wavelength)
    for l in np.geomspace(90, 2000, 140):
        y0, y1 = lam_y(l), lam_y(l * 1.023)
        c = wl_rgb(l); a = .9 if 400 <= l <= 700 else .25
        ax.add_patch(patches.Rectangle((SX0, y0), SX1 - SX0, y1 - y0 + 1, fc=c, ec="none", alpha=a, zorder=4))
    ax.add_patch(patches.Rectangle((SX0, 180), SX1 - SX0, 700, fc="none", ec=BLACK, lw=3, zorder=6))
    ptxt(890, 330, "ultraviolet", 36, PURPLE, 1, ha="left", font="K")
    ptxt(890, 580, "visible", 40, RED, 1, ha="left")
    ptxt(890, 780, "infrared", 36, "#8a5a3b", 1, ha="left", font="K")
    for yy in (lam_y(400), lam_y(700)):
        ax.plot([SX0 - 15, SX1 + 15], [yy, yy], color=BLACK, lw=2, ls="--", zorder=7)
    ptxt(SX0 - 20, lam_y(400), "400 nm", 26, MUT, 1, ha="right", font="K")
    ptxt(SX0 - 20, lam_y(700), "700 nm", 26, MUT, 1, ha="right", font="K")
    # teaser: electron jumps up and falls back, "which lines can you see?"
    s1 = ID["s1"]["t0"]
    if t < s1 + .5:
        ph = (t * .9) % 1; n_hi = 2 + int(t * .9) % 3
        yy = lev_y(1) + (lev_y(n_hi) - lev_y(1)) * (math.sin(ph * math.pi))
        ax.add_patch(patches.Circle((420, yy), 18, fc=TEAL, ec=BLACK, lw=2, alpha=1 - ap(t, s1, .4), zorder=20))
        ptxt(1150, 580, "?", 120, RED, (1 - ap(t, s1, .4)) * ap(t, 1.0, .3))
    # series arrows + their lines on the strip
    for sid, n1, ups, x0, dx, col in SER:
        k0 = ID[sid]["t0"]
        for i, n2 in enumerate(ups):
            k = ap(t, k0 + .25 * i, .4)
            if k <= 0: continue
            L = lam(n1, n2); c = wl_rgb(L) if sid == "ba" else col
            ya, yb = lev_y(n2), lev_y(n1)
            x = x0 + dx * i
            hl = sid == "ba" and n2 == 3 and t >= ID["eq"]["t0"]
            ax.annotate("", xy=(x, ya + (yb - ya) * k), xytext=(x, ya),
                        arrowprops=dict(arrowstyle="-|>,head_length=.8,head_width=.45", lw=7 if hl else 4, color=c), zorder=10)
            if 90 < L < 2000:
                ax.plot([SX0 - 8, SX1 + 8], [lam_y(L), lam_y(L)], color=c if sid == "ba" else BLACK, lw=5, alpha=k, zorder=8)
        if t >= k0:
            name = {"ly": "Lyman", "ba": "Balmer", "pa": "Paschen"}[sid]
            yl = {"ly": 760, "ba": 620, "pa": 140}[sid]
            ptxt(x0 + dx * (len(ups) - 1) / 2 + (230 if sid == "ly" else 0), yl, name, 36, col, ap(t, k0, .4))
    # photon from 3 -> 2 travelling to the strip at 656 nm
    ke = ID["eq"]["t0"]
    if t >= ke:
        u = min(1, (t - ke) / 1.4)
        X0, Y0 = 350, 470
        xs = np.linspace(X0, X0 + (SX0 - X0) * u, 120)
        ys0 = Y0 + (lam_y(656) - Y0) * (xs - X0) / (SX0 - X0)
        ax.plot(xs, ys0 + 14 * np.sin((xs - X0) / 18), color=RED, lw=4, zorder=12)
    kn = ap(t, ID["num"]["t0"] + .6, .4)
    ptxt(1050, lam_y(656) + 5, "656 nm", 40, RED, kn, ha="left")
    # eye bracket on the visible band
    kp = ap(t, ID["pic"]["t0"], .5)
    if kp > 0:
        ex, ey = 1150, 480
        th = np.linspace(0, math.pi, 40)
        ax.plot(ex + 70 * np.cos(th), ey - 38 * np.sin(th), color=BLACK, lw=4, alpha=kp, zorder=15)
        ax.plot(ex + 70 * np.cos(th), ey + 38 * np.sin(th), color=BLACK, lw=4, alpha=kp, zorder=15)
        ax.add_patch(patches.Circle((ex, ey), 24, fc=BLUE, ec=BLACK, lw=3, alpha=kp, zorder=16))
        ax.add_patch(patches.Circle((ex, ey), 10, fc=BLACK, alpha=kp, zorder=17))
        ax.annotate("", xy=(SX1 + 30, (lam_y(400) + lam_y(700)) / 2), xytext=(ex - 80, ey + 20),
                    arrowprops=dict(arrowstyle="-|>", lw=3, color=BLACK, alpha=kp), zorder=15)
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((700, 900), 560, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kt), zorder=30))
        ptxt(980, 945, "Balmer = visible", 50 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("Hydrogen glows.", BLACK), ("Which series of lines", BLACK), ("can your eyes see?", RED)],
              "PYQ #14 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["ly"]["t0"], 0), ("pop", ID["ba"]["t0"], 0), ("pop", ID["pa"]["t0"], 0),
            ("whoosh", ID["eq"]["t0"], 0), ("pop", ID["pic"]["t0"], 0)]
