# ------------------------------------------------------------------ panel: a lift climbs 15 floors and drops 10 people at random floors (clashes flash red); then 15^10 vs 15 x 14 x ... x 6
GY0, FH = 975, 58             # ground line y, floor height
BX0, BX1 = 50, 450            # building x range
LIFT_W = 110
PCOLS = ["#d0392f", "#1f6feb", "#1f8a4c", "#6d3fc4", "#e07a10", "#0f9aa8", "#b03a8c", "#8a5a3b", "#2f4f8f", "#c49a00"]


def fy(i): return GY0 - FH * i


def dot(x, y, c, a=1, r=13):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y - r), r, fc=c, ec=BLACK, lw=1.5, alpha=a, zorder=20))


def building(a=1):
    ax.add_patch(patches.Rectangle((BX0, fy(15) - 10), BX1 - BX0, GY0 - fy(15) + 10, fc="#f4efe4", ec=BLACK, lw=3,
                                   alpha=a, zorder=3))
    ax.add_patch(patches.Rectangle((BX0, fy(15) - 10), LIFT_W + 20, GY0 - fy(15) + 10, fc="#e3e7ec", ec=BLACK,
                                   lw=2, alpha=a, zorder=4))
    for i in range(0, 16):
        ax.plot([BX0 + LIFT_W + 20, BX1], [fy(i), fy(i)], color=MUT, lw=2, alpha=a, zorder=5)
        if i in (1, 5, 10, 15):
            ptxt(BX1 + 34, fy(i) - 24, str(i), 30, MUT, a, font="K")


def lift(y, people, a=1):
    ax.add_patch(patches.Rectangle((BX0 + 10, y - FH + 6), LIFT_W, FH - 8, fc="#ffd88a", ec=BLACK, lw=2.5, alpha=a,
                                   zorder=8))
    for j, c in enumerate(people):
        dot(BX0 + 24 + (j % 5) * 21, y - 4 - (j // 5) * 22, c, a, r=9)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    building()
    if t < t1:
        loop = 4.2
        n = int(t // loop); tl = t % loop
        rng = np.random.default_rng(n + 4)
        floors = rng.integers(1, 16, 10)
        h = min(15, max(0, (tl - .2) / 3.0 * 15))
        inside = [PCOLS[j] for j in range(10) if floors[j] > h]
        lift(fy(h), inside)
        clash = set()
        for f in range(1, 16):
            who = [j for j in range(10) if floors[j] == f]
            if f <= h and who:
                for m, j in enumerate(who):
                    dot(BX0 + LIFT_W + 60 + 34 * m, fy(f), PCOLS[j], 1)
                if len(who) > 1:
                    clash.add(f)
                    ax.add_patch(patches.Rectangle((BX0 + LIFT_W + 22, fy(f) - FH + 4), BX1 - BX0 - LIFT_W - 24, FH - 6,
                                                   fc=RED, ec="none", alpha=.18, zorder=6))
        kq = ap(t, 2.5, .4)
        ptxt(890, 200, "10 people, 15 floors.", 46, BLACK, kq)
        ptxt(890, 285, "Will each get off alone?", 46, RED, kq * ap(t, 3.0, .4))
        if clash:
            ptxt(890, 560, f"clash on {len(clash)} floor" + ("s" if len(clash) > 1 else ""), 52, RED, 1)
    else:
        k2 = ap(t, t2, .5)
        lift(fy(15), [], 1)
        # ten people, each with its number of choices
        ka = ap(t, t1, .4)
        ptxt(915, 150, "choices for each person", 40, MUT, ka, font="K")
        for j in range(10):
            x = 625 + 64 * j
            dot(x, 250, PCOLS[j], ka, r=20)
            kj = ap(t, t2 + .25 + .22 * j, .25)
            ptxt(x, 300, "15", 38, BLUE, ka * (1 - kj))
            ptxt(x, 300, str(15 - j), 38, PURPLE, kj)
            # in the building: person j on floor 15 - j (all different)
            dot(BX0 + LIFT_W + 60 + 30 * (j % 2), fy(15 - j), PCOLS[j], kj)
        ptxt(900, 420, "all ways  =  15¹⁰", 48, BLUE, ap(t, ID["all"]["t0"], .4))
        ptxt(900, 520, "all different  =  15!/5!", 48, PURPLE, ap(t, ID["fav"]["t0"], .4))
        kw = ap(t, ID["why1"]["t0"], .4)
        ptxt(900, 610, "15 × 14 × ... × 6", 44, PURPLE, kw)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((560, 700), 720, 200, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(920, 760, "P = 15! / (5! × 15¹⁰)", 44 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
        ptxt(920, 845, "about 2 in 100", 46 * max(.3, min(1.1, kb)), RED, min(1, kb), z=31)
    hook_card(t, [("A lift with 10 people.", BLACK), ("15 floors. All alone?", BLACK), ("Chance: 2% or 20%?", RED)],
              "PYQ #35 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["all"]["t0"], 0),
            ("pop", ID["fav"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
