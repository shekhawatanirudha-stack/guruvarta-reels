# ------------------------------------------------------------------ panel: 10 sweets and 2 dividers shuffle (every split of x + y + z = 10); then a bar chart of ways for each z, even bars green
CAND = ["#e2574c", "#f0a030", "#4a90d9", "#3fae6a", "#a06cd5"]
rng_c = np.random.default_rng(11)
SPLITS = [tuple(sorted(rng_c.choice(12, 2, replace=False))) for _ in range(40)]


def sweet(x, y, r, c, a=1, z=20):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y), r, fc=c, ec=BLACK, lw=2, alpha=a, zorder=z))
    for s in (-1, 1):
        ax.add_patch(patches.Polygon([(x + s * r * .9, y), (x + s * r * 1.6, y - r * .55), (x + s * r * 1.6, y + r * .55)],
                                     closed=True, fc=c, ec=BLACK, lw=1.5, alpha=a, zorder=z - .5))
    ax.add_patch(patches.Circle((x - r * .3, y - r * .35), r * .25, fc="white", ec="none", alpha=.7 * a, zorder=z + .1))


def lineup(t, bars, x0, dx, y, r, a=1, z=20, labels=True, hl_z=False):
    """12 places; 'bars' = the two places holding dividers. Returns (x, y, z) counts."""
    xs = [x0 + dx * i for i in range(12)]
    k = 0
    groups = [[], [], []]
    g = 0
    for i in range(12):
        if i in bars:
            ax.plot([xs[i], xs[i]], [y - 2.2 * r, y + 2.2 * r], color=BLUE, lw=max(3, r * .35), alpha=a, zorder=z + 1,
                    solid_capstyle="round")
            g += 1
        else:
            sweet(xs[i], y, r, CAND[k % 5], a, z); groups[g].append(xs[i]); k += 1
    if labels:
        for gi, (nm, gx) in enumerate(zip("xyz", groups)):
            cx = np.mean(gx) if gx else (xs[bars[0]] + xs[bars[1]]) / 2 if gi == 1 else (xs[0] - dx * .6 if gi == 0 else xs[-1] + dx * .6)
            c = GREEN if (gi == 2 and hl_z and len(gx) % 2 == 0) else (RED if gi == 2 and hl_z else BLACK)
            ptxt(cx, y + 3.3 * r, f"{nm} = {len(gx)}", 1.6 * r if r < 30 else 40, c, a, z=z + 2)
    return [len(gx) for gx in groups]


def hook_pic(t):
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .35) * k
    bars = SPLITS[int(t / .45) % len(SPLITS)]
    lineup(t, bars, 330, 68, 680, 20, kk, z=205)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # the line-up: shuffles fast until Step 2, then shows a z-even example
    if t < t2:
        bars = SPLITS[int(t / .55) % len(SPLITS)]
    else:
        bars = (2, 7)
    ka = ap(t, 2.4, .4)
    lineup(t, bars, 205, 90, 230, 30, ka, hl_z=t > ID["s2"]["t0"])
    kq = ap(t, 2.6, .4) * (1 - ap(t, t1, .3))
    ptxt(700, 560, "Every split is equally likely.", 46, BLACK, kq)
    ptxt(700, 640, "Is z even half the time?", 50, RED, kq)
    k1 = ap(t, ID["eq"]["t0"], .4) * (1 - ap(t, t2, .4))
    if k1 > .01:
        ax.add_patch(patches.FancyBboxPatch((220, 480), 960, 250, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                            ec=BLACK, lw=3, alpha=k1, zorder=45))
        ptxt(700, 540, "12 places, choose 2 for the bars", 38, BLACK, k1, z=46)
        ptxt(700, 640, "C(12, 2)  =  66 splits", 58, BLUE, ap(t, ID["eq"]["t0"] + .6, .4) * k1, z=46)
    # Step 2: bar chart of ways for each z
    k2 = ap(t, ID["ways"]["t0"], .5)
    if k2 > .01:
        base, hu = 900, 36
        ptxt(100, 560, "ways", 34, PURPLE, k2)
        for zz in range(11):
            x = 200 + 98 * zz
            h = (11 - zz) * hu * ap(t, ID["ways"]["t0"] + .08 * zz, .4)
            ev = zz % 2 == 0
            ke = ap(t, ID["ev"]["t0"], .4) if ev else ap(t, ID["od"]["t0"], .4)
            col = GREEN if ev and ke > .5 else ("#b8bec4" if (not ev and ke > .5) else PURPLE)
            ax.add_patch(patches.Rectangle((x - 34, base - h), 68, h, fc=col, ec=BLACK, lw=1.5, alpha=.85 * k2, zorder=30))
            ptxt(x, base - h - 26, str(11 - zz), 34, BLACK, k2 * ap(t, ID["ways"]["t0"] + .08 * zz + .3, .3), z=31)
            ptxt(x, base + 40, str(zz), 36, GREEN if ev else MUT, k2, z=31)
        ptxt(80, base + 40, "z =", 34, BLACK, k2, ha="left")
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((740, 430), 540, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kt), zorder=60))
        ptxt(1010, 485, "even 36  vs  odd 30", 40 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=61)
    hook_card(t, [("10 sweets, 3 kids.", BLACK), ("Kid 3 even or odd?", RED)], "PYQ #47 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["ways"]["t0"], 0), ("pop", ID["ev"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
