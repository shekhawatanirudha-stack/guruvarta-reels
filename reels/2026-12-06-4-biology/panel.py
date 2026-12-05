# ------------------------------------------------------------------ panel: spirogram + breathing alveoli
GXa, GXb = 150, 800


def vy(v): return 900 - 720 * v / 6000


def vol(u):
    if u < .35: return 2300 + 250 * (1 - math.cos(2 * math.pi * 3 * u / .35))
    if u < .5: return 2300 + 3500 * (1 - math.cos(math.pi * (u - .35) / .15)) / 2
    if u < .7: return 5800 - 4600 * (1 - math.cos(math.pi * (u - .5) / .2)) / 2
    if u < .78: return 1200 + 1100 * (1 - math.cos(math.pi * (u - .7) / .08)) / 2
    return 2300 + 250 * (1 - math.cos(2 * math.pi * 2 * (u - .78) / .22))


def prog(t):
    ks = [0.9, ID["irv"]["t0"], ID["irv"]["t1"] + .4, ID["erv"]["t0"], ID["erv"]["t1"] + .4, ID["rv"]["t0"], ID["s2"]["t0"]]
    return float(np.interp(t, ks, [0, .35, .5, .5, .7, .7, 1.0]))


BANDS = [("tv", "TV", 2300, 2800, TEAL), ("irv", "IRV", 2800, 5800, BLUE), ("erv", "ERV", 1200, 2300, ORANGE),
         ("rv", "RV", 0, 1200, RED)]
ALV = [(0, 0), (-1, -.9), (1, -.9), (-1.15, .6), (1.15, .6), (0, 1.25)]


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    # axes
    ax.plot([GXa, GXa, GXb + 20], [150, 900, 900], color=BLACK, lw=3, zorder=5)
    for v in (0, 2000, 4000, 6000):
        ax.plot([GXa - 10, GXa], [vy(v), vy(v)], color=BLACK, lw=2, zorder=5)
        ptxt(GXa - 18, vy(v), f"{v}", 26, MUT, 1, ha="right", font="K")
    ptxt(GXa + 10, 125, "volume of air in lungs (mL)", 32, MUT, 1, ha="left", font="C")
    ptxt((GXa + GXb) / 2, 950, "time", 32, MUT, 1, font="C")
    # RV band
    kr = ap(t, ID["rv"]["t0"], .5)
    if kr > 0:
        ax.add_patch(patches.Rectangle((GXa, vy(1200)), GXb - GXa, vy(0) - vy(1200), fc=RED, alpha=.18 * kr, ec="none", zorder=3))
        ptxt((GXa + GXb) / 2, (vy(0) + vy(1200)) / 2, "never breathed out", 40, RED, kr)
    # trace
    u = prog(t)
    if u > 0:
        us = np.linspace(0, u, max(2, int(400 * u)))
        xs = GXa + 10 + (GXb - GXa - 20) * us; ys = [vy(vol(q)) for q in us]
        ax.plot(xs, ys, color=INKB, lw=4, zorder=8)
        ax.add_patch(patches.Circle((xs[-1], ys[-1]), 12, fc=RED, ec="none", zorder=9))
    V = vol(u) if u > 0 else 2300
    # band brackets
    for sid, nm, a, b, col in BANDS:
        k = ap(t, ID[sid]["t0"], .4)
        if k <= 0: continue
        x = GXb + 50
        ax.plot([x, x + 18, x + 18, x], [vy(a) - 3, vy(a) - 3, vy(b) + 3, vy(b) + 3], color=col, lw=4, alpha=k, zorder=8)
        ptxt(x + 32, (vy(a) + vy(b)) / 2, nm, 38, col, k, ha="left")
        if sid != "rv":
            ax.plot([GXa, GXb], [vy(b), vy(b)], color=col, lw=1.5, ls="--", alpha=.6 * k, zorder=4)
    # alveoli cluster that breathes with V
    cx, cy = 1140, 520
    s = 28 + 75 * math.sqrt(V / 5800)
    rcore = 28 + 75 * math.sqrt(1200 / 5800)
    ax.plot([cx, cx], [cy + 2.4 * s, 980], color="#b5523b", lw=10, zorder=10)
    for dx, dy in ALV:
        x, y = cx + dx * s * 1.05, cy + dy * s * 1.05
        ax.plot([cx, x], [cy + 2.4 * s, y], color="#b5523b", lw=6, zorder=10)
    for dx, dy in ALV:
        x, y = cx + dx * s * 1.05, cy + dy * s * 1.05
        ax.add_patch(patches.Circle((x, y), s * .62, fc="#f6c3b7", ec="#b5523b", lw=3, zorder=11))
        if kr > 0:
            ax.add_patch(patches.Circle((x, y), rcore * .62 * 1.0, fc=RED, alpha=.35 * kr, ec="none", zorder=12))
    ptxt(cx, 120, "alveoli", 40, "#b5523b", 1)
    if t < ID["s1"]["t0"]:
        ptxt(cx, 900, "ever empty?", 40, RED, ap(t, 1.1, .4) * (1 - ap(t, ID["s1"]["t0"] - .4, .4)))
    kl = ap(t, ID["left"]["t0"], .4)
    if kl > 0:
        ptxt(cx, 900, "still open!", 44, GREEN, kl)
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((300, 380), 560, 110, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kt), zorder=30))
        ptxt(580, 435, "Residual Volume", 50 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("Breathe out as hard", BLACK), ("as you can. Are your", BLACK), ("lungs empty now?", RED)],
              "PYQ #16 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["irv"]["t0"], 0), ("whoosh", ID["erv"]["t0"], 0),
            ("pop", ID["rv"]["t0"], 0), ("pop", ID["left"]["t0"], 0)]
