# ------------------------------------------------------------------ panel: asthma = inflamed, narrowed bronchiole (left); emphysema = alveolar walls break, sacs merge, surface bar shrinks (right)
BX, BY = 350, 520          # bronchiole cross-section centre
AX, AY, AR = 1030, 500, 80  # alveoli cluster
ALV = [(AX, AY)] + [(AX + 142 * math.cos(math.pi / 3 * i), AY + 142 * math.sin(math.pi / 3 * i)) for i in range(6)]
PINK = "#f6b8b8"; WALL = "#b03a4a"


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    ax.plot([700, 700], [120, 960], color=MUT, lw=2, ls=":", zorder=1)
    # ---- left: bronchiole
    inf = ap(t, ID["a1"]["t0"], 1.4)
    ptxt(BX, 110, "bronchiole (a small airway)", 36, MUT, 1, font="K")
    ptxt(BX, 175, "ASTHMA", 52, BLUE, ap(t, ID["s1"]["t0"], .4))
    rin = 190 - 120 * inf
    ax.add_patch(patches.Circle((BX, BY), 260, fc="#f2c6a8" if inf < .5 else "#e9846f", ec="#8a4b3a", lw=5, zorder=3))
    ax.add_patch(patches.Circle((BX, BY), rin, fc="#eaf6ff", ec="#8a4b3a", lw=4, zorder=4))
    if inf > .05:
        for j in range(10):   # swelling bumps on the inner wall
            th = 2 * math.pi * j / 10 + .3
            ax.add_patch(patches.Circle((BX + (rin + 8) * math.cos(th), BY + (rin + 8) * math.sin(th)), 22 * inf,
                                        fc="#d65f4c", ec="none", alpha=.8, zorder=4))
    # air arrows through the lumen
    na = 5 if inf < .5 else 2
    for j in range(na):
        u = (t * .8 + j / na) % 1
        y = BY - rin * .6 + (j % 3) * rin * .5
        ax.annotate("", xy=(BX - 120 + 240 * u + 40, y), xytext=(BX - 120 + 240 * u - 20, y),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3, alpha=.8 * math.sin(math.pi * u)), zorder=6)
    ptxt(BX, 860, "inflamed and narrowed", 40, RED, ap(t, ID["a1"]["t0"] + .6, .4))
    ptxt(BX, 920, "air squeezes through: wheeze", 34, MUT, ap(t, ID["a1"]["t0"] + 1.0, .4), font="K")
    # ---- right: alveoli
    mg = ap(t, ID["e1"]["t0"], 1.6)
    ptxt(AX, 110, "air sacs (alveoli)", 36, MUT, 1, font="K")
    ptxt(AX, 175, "EMPHYSEMA", 52, RED, ap(t, ID["s2"]["t0"], .4))
    for (x, y) in ALV:
        ax.add_patch(patches.Circle((x, y), AR, fc=PINK, ec=WALL, lw=4, zorder=5))
    if mg > .01:   # walls dissolve: cover inner edges
        ax.add_patch(patches.Polygon(ALV[1:], closed=True, fc=PINK, ec="none", alpha=mg, zorder=6))
        for (x, y) in ALV:
            ax.add_patch(patches.Circle((x, y), AR - 2, fc=PINK, ec="none", alpha=mg, zorder=6))
        for j in range(6):   # wall fragments drifting
            th = math.pi / 3 * j + math.pi / 6
            d = 30 + 40 * mg
            ax.plot([AX + d * math.cos(th) - 12, AX + d * math.cos(th) + 12], [AY + d * math.sin(th), AY + d * math.sin(th)],
                    color=WALL, lw=3, alpha=1 - mg, zorder=7)
    for (x, y) in ALV:   # oxygen dots on walls
        pass
    # surface bar
    ks = ap(t, ID["s2"]["t0"], .4)
    if ks > .01:
        frac = 1 - .55 * ap(t, ID["why1"]["t0"], 1.2)
        ax.add_patch(patches.Rectangle((800, 800), 460, 50, fc="white", ec=BLACK, lw=3, alpha=ks, zorder=10))
        ax.add_patch(patches.Rectangle((800, 800), 460 * frac, 50, fc=GREEN if frac > .7 else ORANGE, ec="none",
                                       alpha=ks, zorder=11))
        ptxt(1030, 760, "surface for gas exchange", 34, MUT, ks, font="K", z=12)
        ptxt(1030, 900, "less wall = less surface", 38, RED, ap(t, ID["why1"]["t0"] + .6, .4), z=12)
    kb = back((t - ID["ans"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((450, 945), 500, 70, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(700, 980, "Answer (c)", 46 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("Smoke breaks the walls", BLACK), ("between your air sacs.", BLACK), ("What do you lose?", RED)],
              "PYQ #32 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["a1"]["t0"], 0),
            ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["e1"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
