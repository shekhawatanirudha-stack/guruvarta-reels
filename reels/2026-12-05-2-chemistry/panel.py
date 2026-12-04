
# ------------------------------------------------------------------ panel: 2 L bottle, sugar cubes, kitchen scale
def cube(x, y, s, a=1, z=12):
    ax.add_patch(patches.Rectangle((x, y), s, s, fc="white", ec="#9aa5ad", lw=2, alpha=a, zorder=z))
    ax.add_patch(patches.Polygon([(x, y), (x + s * .3, y - s * .3), (x + s * 1.3, y - s * .3), (x + s, y)], fc="#f1f3f5", ec="#9aa5ad", lw=2, alpha=a, zorder=z))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    G = 930
    ax.plot([60, 1340], [G, G], color=BLACK, lw=3, zorder=4)
    # two 1 L beakers
    kb = ap(t, ID["s1"]["t0"], .5)
    for i, x0 in enumerate((140, 420)):
        ax.add_patch(patches.Rectangle((x0, 520), 220, 400, fc="#dbefff", ec="none", alpha=.8, zorder=3))
        ax.plot([x0, x0, x0 + 220, x0 + 220], [440, G - 10, G - 10, 440], color=BLACK, lw=4, zorder=6)
        ptxt(x0 + 110, 400, "1 L", 44, BLUE, 1)
        # 0.1 mol per litre: one dot bundle
        if kb > 0:
            ax.add_patch(patches.FancyBboxPatch((x0 + 15, 640), 190, 90, boxstyle="round,pad=0,rounding_size=16", fc="white", ec=GREEN, lw=3, alpha=kb, zorder=8))
            ptxt(x0 + 110, 685, "0.1 mol", 32, GREEN, kb, z=9)
    ke = ap(t, ID["eq"]["t0"] + .6, .5)
    if ke > 0:
        ptxt(390, 300, "2 L  ×  0.1  =  0.2 mol", 50, GREEN, ke)
    # molar mass bars: C, H, O
    km = ap(t, ID["mm"]["t0"], .5)
    if km > 0:
        x0, y0 = 760, 160
        ptxt(1030, y0 - 50, "one mole of sugar", 38, INKB, km)
        tot = 0
        for lab, val, col in (("C  144", 144, BLACK), ("H  22", 22, BLUE), ("O  176", 176, RED)):
            k2 = ap(t, ID["mm"]["t0"] + .3 + tot / 342 * 1.2, .4)
            w = 540 * val / 342 * k2
            ax.add_patch(patches.Rectangle((x0 + 540 * tot / 342, y0), w, 80, fc=col, alpha=.25, ec=col, lw=3, zorder=8))
            if val > 50: ptxt(x0 + 540 * (tot + val / 2) / 342, y0 + 40, lab, 36, col, k2, z=9)
            tot += val
        ptxt(1030, y0 + 130, "= 342 g", 46, PURPLE, ap(t, ID["mm2"]["t0"], .4))
    # scale with sugar cubes
    ks = ap(t, ID["s3"]["t0"], .5)
    if ks > 0:
        ax.add_patch(patches.Rectangle((820, 840), 420, 80, fc="#ced4da", ec=BLACK, lw=3, alpha=ks, zorder=10))
        ax.add_patch(patches.Rectangle((870, 770), 320, 24, fc="#adb5bd", ec=BLACK, lw=3, alpha=ks, zorder=10))
        ax.add_patch(patches.Rectangle((930, 855), 200, 50, fc="#212529", ec="none", alpha=ks, zorder=11))
        n = int(17 * ap(t, ID["s3"]["t0"] + .3, 2.0))
        grams = 68.4 * n / 17
        ptxt(1030, 880, f"{grams:5.1f} g", 38, "#69db7c", ks, z=12, font="K")
        for j in range(n):
            r, c = divmod(j, 6)
            cube(890 + c * 48, 730 - r * 52, 40, 1, z=12)
    hook_card(t, [("2 L of 0.1 M sugar water.", BLACK), ("How many grams", BLACK), ("of sugar go in?", RED)], "PYQ #10")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["mm"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
