# ------------------------------------------------------------------ panel: four 1 g jars filled with atoms (heavier atom = bigger, fewer); then bars
COLS = [  # name, x, colour, atoms per g relative (x 10^22), dots, dot radius, pair?
    ("Mg", 210, PURPLE, 2.5, 9, 30, False, "a1"),
    ("O₂", 500, BLUE, 3.8, 14, 22, True, "a2"),
    ("Li", 790, GREEN, 8.6, 32, 16, False, "a1"),
    ("Ag", 1080, MUT, 0.56, 2, 46, False, "a2"),
]


def jar(x, k):
    ax.add_patch(patches.FancyBboxPatch((x - 120, 250), 240, 290, boxstyle="round,pad=0,rounding_size=24",
                                        fc="white", ec=BLACK, lw=3, alpha=k, zorder=5))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    ptxt(645, 105, "same mass in every jar: 1 gram", 40, BLACK, 1, font="K")
    for i, (nm, x, c, val, n, rad, pair, idk) in enumerate(COLS):
        jar(x, 1)
        ptxt(x, 195, "1 g " + nm, 46, c, 1)
        ka = ap(t, ID[idk]["t0"], 1.2)
        rng = np.random.default_rng(10 + i)
        shown = int(round(n * ka))
        # pack dots in rows from the bottom of the jar
        per = max(1, int(200 // (2.4 * rad)))
        for j in range(shown):
            row, col = divmod(j, per)
            cx = x - (per - 1) * 1.2 * rad + col * 2.4 * rad + rng.uniform(-3, 3)
            cy = 510 - rad - row * 2.3 * rad + rng.uniform(-3, 3)
            if cy - rad < 260: break
            if pair:
                ax.add_patch(patches.Circle((cx - rad * .5, cy), rad * .75, fc=c, ec=BLACK, lw=1.5, alpha=.9, zorder=7))
                ax.add_patch(patches.Circle((cx + rad * .5, cy), rad * .75, fc=c, ec=BLACK, lw=1.5, alpha=.9, zorder=7))
            else:
                ax.add_patch(patches.Circle((cx, cy), rad, fc=c, ec=BLACK, lw=1.5, alpha=.9, zorder=7))
        # bars
        kb = ap(t, ID["s2"]["t0"] + .3 * i, .8)
        if kb > 0:
            h = 30 * val * kb
            ax.add_patch(patches.Rectangle((x - 60, 900 - h), 120, h, fc=c, ec=BLACK, lw=2, alpha=.85, zorder=6))
            ptxt(x, 900 - h - 30, f"{val:g}", 40, c if c != MUT else BLACK, kb)
    kb0 = ap(t, ID["s2"]["t0"], .4)
    if kb0 > 0:
        ax.plot([60, 1240], [900, 900], color=BLACK, lw=3, alpha=kb0, zorder=8)
        ptxt(645, 950, "atoms in 1 g  (× 10²²)", 38, BLACK, kb0, font="K")
    kw = ap(t, ID["why1"]["t0"], .4) * (1 - ap(t, ID["s2"]["t0"], .4))
    ptxt(500, 590, "2 atoms each!", 40, RED, kw)
    kg = back((t - ID["tot"]["t0"]) / .45)
    if kg > 0:
        ax.add_patch(patches.FancyBboxPatch((790 - 140, 150), 280, 410, boxstyle="round,pad=0,rounding_size=30",
                                            fc="none", ec=GREEN, lw=6, alpha=min(1, kg), zorder=30))
        ptxt(1110, 700, "most atoms: Li!", 46 * max(.3, min(1.1, kg)), GREEN, min(1, kg), z=31)
    hook_card(t, [("1 g of silver: left hand.", BLACK), ("1 g of lithium: right.", BLACK),
                  ("Which has more atoms?", RED)], "PYQ #22 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["a1"]["t0"], 0), ("pop", ID["a2"]["t0"], 0),
            ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
