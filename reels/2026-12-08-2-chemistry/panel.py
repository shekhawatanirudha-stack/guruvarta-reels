# ------------------------------------------------------------------ panel: baking soda into 4 acids, three fizz, phenol stays quiet; pKa ladder
BX = [215, 545, 875, 1205]
NAMES = ["benzoic", "sulphonic", "salicylic", "phenol"]
KEYS = ["a1", "a2", "a3", "a4"]
PKA = [4.2, -2.0, 3.0, 10.0]
LIQ = ["#d9ecff", "#e6dcff", "#dff5e6", "#ffe9d6"]


def beaker(i, t, fizz, powder):
    x = BX[i]; top, bot, hw = 190, 470, 105
    ax.add_patch(patches.Rectangle((x - hw, 300), 2 * hw, bot - 300, fc=LIQ[i], ec="none", zorder=5))
    ax.plot([x - hw - 10, x - hw, x - hw, x + hw, x + hw, x + hw + 10], [top - 8, top, bot, bot, top, top - 8],
            color=BLACK, lw=4, solid_joinstyle="round", zorder=8)
    for yy in (340, 390, 440):
        ax.plot([x - hw, x - hw + 25], [yy, yy], color=MUT, lw=2, zorder=8)
    if powder > 0:
        ax.add_patch(patches.Ellipse((x, 300 + 6), 90 * powder, 14, fc="white", ec=MUT, lw=1.5, zorder=6))
    if fizz > 0:
        rng = np.random.default_rng(i + 5)
        for j in range(22):
            ph = rng.uniform(0, 1); sp = rng.uniform(.6, 1.1); bx = x + rng.uniform(-hw + 15, hw - 15)
            yy = bot - 10 - ((t * sp * 220 + ph * 300) % 300)
            r = rng.uniform(5, 11)
            if yy < 300:
                ax.add_patch(patches.Circle((bx, yy), r * .8, fc="white", ec=TEAL, lw=1.5, alpha=fizz * .7, zorder=7))
            else:
                ax.add_patch(patches.Circle((bx, yy), r, fc="white", ec=TEAL, lw=1.5, alpha=fizz, zorder=7))
        ptxt(x, 140, "CO₂ !", 40, GREEN, fizz, z=20)
    ptxt(x, 520, NAMES[i], 40, BLACK, 1, font="Kb")


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t_eq = ID["eq"]["t0"]
    # spoon of baking soda drops into each beaker
    for i in range(4):
        td = t_eq + .25 * i
        powder = ap(t, td + .5, .3)
        if td <= t < td + .55:
            y = 90 + 210 * ease((t - td) / .5)
            ax.add_patch(patches.Circle((BX[i], y), 16, fc="white", ec=MUT, lw=2, zorder=12))
        fz = ap(t, ID[KEYS[i]]["t0"], .5) if i != 3 else 0
        beaker(i, t, fz, powder)
        if i == 3 and t >= ID["a4"]["t0"]:
            ptxt(BX[3], 140, "no fizz", 42, RED, ap(t, ID["a4"]["t0"], .4), z=20)
    if t < t_eq:
        ph = (t * 1.2) % 4; i = int(ph); hop = 30 * math.sin((ph % 1) * math.pi)
        ptxt(BX[i], 130 - hop, "?", 80, RED, ap(t, .2, .3))
    else:
        ptxt(700, 600, "NaHCO₃ (baking soda) added", 38, MUT, ap(t, t_eq, .4) * (1 - ap(t, ID["s2"]["t0"], .4)),
             font="K")
    # pKa ladder
    kl = ap(t, ID["s2"]["t0"], .5)
    if kl > .01:
        x0, x1, yl = 140, 1260, 800
        px_ = lambda p: x0 + (p + 3) / 14 * (x1 - x0)
        kb = ap(t, ID["bar"]["t0"], .4)
        if kb > 0:
            ax.add_patch(patches.Rectangle((x0, yl - 120), px_(6.4) - x0, 190, fc="#dff5e6", ec="none", alpha=.8 * kb, zorder=3))
            ax.add_patch(patches.Rectangle((px_(6.4), yl - 120), x1 - px_(6.4), 190, fc="#fde2df", ec="none", alpha=.8 * kb, zorder=3))
            ptxt((x0 + px_(6.4)) / 2, yl + 110, "stronger: fizz", 38, GREEN, kb)
            ptxt((x1 + px_(6.4)) / 2, yl + 110, "weaker: no fizz", 38, RED, kb)
        ax.annotate("", xy=(x1 + 30, yl), xytext=(x0 - 10, yl), arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=3),
                    zorder=6)
        ptxt(x1 + 60, yl - 40, "pKa", 36, BLACK, kl, font="K")
        for p in (0, 5, 10):
            ax.plot([px_(p), px_(p)], [yl - 10, yl + 10], color=BLACK, lw=2, alpha=kl, zorder=6)
            ptxt(px_(p), yl + 40, str(p), 32, MUT, kl, font="K")
        cols = [BLUE, PURPLE, TEAL, ORANGE]
        for i in range(4):
            k = back((t - ID[KEYS[i]]["t0"]) / .4)
            if k <= 0: continue
            up = i % 2 == 0
            ax.add_patch(patches.Circle((px_(PKA[i]), yl), 14 * min(1.1, k), fc=cols[i], ec=BLACK, lw=2, zorder=8))
            ptxt(px_(PKA[i]) + [35, 0, -45, 0][i], yl + [-48, -48, -100, -48][i], NAMES[i], 34, cols[i], min(1, k))
        if kb > 0:
            xb = px_(6.4)
            ax.plot([xb, xb], [yl - 125, yl + 75], color=RED, lw=4, ls="--", alpha=kb, zorder=7)
            ptxt(xb, yl - 140, "H₂CO₃ 6.4", 36, RED, kb)
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((300, 940), 800, 75, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kt), zorder=30))
        ptxt(700, 977, "only phenol stays quiet", 46 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("Your kitchen baking soda", BLACK), ("meets 4 acids.", BLACK), ("Which one won't fizz?", RED)],
              "PYQ #18 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["a2"]["t0"], 0),
            ("pop", ID["bar"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
