# ------------------------------------------------------------------ panel: mosquito bite injects sporozoites (X); infected red cells burst and release haemozoin (Y); fever rises
SKINC = "#f1c9a5"; BLOODC = "#c0392b"; SPORO = "#1f8a4c"; HZ = "#4a2c1a"
MX, MY = 560, 205


def mosquito(x, y, k, t):
    if k <= .01: return
    flap = math.sin(t * 40) * 10
    for s in (-1, 1):
        ax.add_patch(patches.Ellipse((x - 10, y - 45 + flap * s * .3), 120, 40, angle=20 * s + 10, fc="#dde8f5",
                                     ec=MUT, lw=2, alpha=.8 * k, zorder=20))
    ax.add_patch(patches.Ellipse((x + 40, y - 8), 160, 34, angle=-18, fc="#5b4a3a", ec=BLACK, lw=2, alpha=k, zorder=21))
    ax.add_patch(patches.Circle((x - 55, y + 12), 22, fc="#3b2f25", ec=BLACK, lw=2, alpha=k, zorder=22))
    ax.plot([x - 70, x - 90], [y + 25, y + 95], color=BLACK, lw=3, alpha=k, zorder=19)   # proboscis
    for dx in (-20, 10, 40):
        ax.plot([x + dx, x + dx - 30, x + dx - 40], [y + 5, y + 55, y + 95], color=BLACK, lw=2, alpha=k, zorder=19)


def sporozoite(x, y, k, ang=0):
    if k <= .01: return
    ax.add_patch(patches.Ellipse((x, y), 34, 9, angle=ang, fc=SPORO, ec="#0d4d2a", lw=1.5, alpha=k, zorder=24))


def rbc(x, y, k, burst=0, infected=False, t=0):
    if k <= .01: return
    if burst < 1:
        a = k * (1 - burst)
        ax.add_patch(patches.Circle((x, y), 62 * (1 + .25 * burst), fc=BLOODC, ec="#7b1f16", lw=3, alpha=a, zorder=10))
        ax.add_patch(patches.Circle((x, y), 30, fc="#e06a5c", ec="none", alpha=a, zorder=11))
        if infected:
            for j in range(6):
                th = j * math.pi / 3 + t
                ax.add_patch(patches.Circle((x + 32 * math.cos(th), y + 32 * math.sin(th)), 9, fc="#7d3c98",
                                            ec="white", lw=1, alpha=a, zorder=12))
    if burst > 0:
        rng = np.random.default_rng(int(x))
        for j in range(14):
            th = rng.uniform(0, 2 * math.pi); r = 40 + 110 * burst * rng.uniform(.5, 1)
            ax.add_patch(patches.Circle((x + r * math.cos(th), y + r * math.sin(th)), 7, fc=HZ, ec="none",
                                        alpha=k * min(1, burst * 2), zorder=13))


def thermo(x, y, lvl, k):
    if k <= .01: return
    ax.add_patch(patches.FancyBboxPatch((x - 22, y - 300), 44, 300, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                        ec=BLACK, lw=3, alpha=k, zorder=10))
    ax.add_patch(patches.Circle((x, y + 20), 40, fc=RED, ec=BLACK, lw=3, alpha=k, zorder=11))
    h = 40 + 230 * lvl
    ax.add_patch(patches.Rectangle((x - 11, y - h), 22, h + 10, fc=RED, ec="none", alpha=k, zorder=12))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # skin cross-section
    ax.add_patch(patches.Rectangle((0, 330), 1400, 70, fc=SKINC, ec="#c99a72", lw=2, zorder=2))
    ax.add_patch(patches.Rectangle((0, 400), 1400, 120, fc="#f8dcc6", ec="none", zorder=2))
    ax.add_patch(patches.Rectangle((0, 440), 1400, 50, fc="#e57373", ec="#b03a2e", lw=2, zorder=3))
    ptxt(110, 365, "skin", 34, "#8a5a3b", 1, font="K", z=4)
    ptxt(1200, 465, "blood vessel", 32, "white", 1, font="K", z=4)
    land = ap(t, 2.4, 1.2)
    yy = MY - 120 * (1 - land) + (8 * math.sin(t * 5) if land < 1 else 0)
    mosquito(MX, yy + 40 * land, 1, t)
    tip_x, tip_y = MX - 90, yy + 40 * land + 95
    if t < t1:
        ptxt(MX + 230, 130, "what's in its spit?", 40, RED, ap(t, 2.8, .4), z=25)
    else:
        # sporozoites flow from the proboscis down into the vessel and away
        for j in range(8):
            u = ((t - t1) * .5 + j / 8) % 1
            if u < .35:
                x = tip_x; y = tip_y + (465 - tip_y) * (u / .35); ang = 90
            else:
                x = tip_x + (u - .35) / .65 * 800; y = 465 + 6 * math.sin(u * 30); ang = 0
            sporozoite(x, y, ap(t, t1, .5))
        kx = ap(t, ID["x"]["t0"], .4)
        ax.add_patch(patches.FancyBboxPatch((MX + 110, 95), 420, 70, boxstyle="round,pad=0,rounding_size=18",
                                            fc="white", ec=SPORO, lw=3, alpha=kx, zorder=25))
        ptxt(MX + 320, 130, "X = sporozoites", 42, SPORO, kx, z=26)
        ptxt(1000, 300, "to the liver, then red cells", 34, MUT, ap(t, ID["x"]["t0"] + .5, .4), font="K", z=25)
    # lower half: red cells and fever
    ax.add_patch(patches.Rectangle((0, 540), 1400, 490, fc="#fffdf7", ec="none", zorder=1))
    kq = ap(t, 2.8, .4) * (1 - ap(t, t2, .35))
    ptxt(600, 690, "Days later: chills,", 50, BLACK, kq)
    ptxt(600, 780, "then high fever. Why?", 50, RED, kq * ap(t, 3.5, .4))
    k2 = ap(t, t2, .5)
    if k2 > .01:
        ptxt(560, 580, "infected red blood cells", 36, MUT, k2, font="K")
        for j, x in enumerate((230, 450, 670, 890)):
            b = .8 * ap(t, ID["y"]["t0"] + .25 * j, .8)
            rbc(x, 700, k2, burst=b, infected=True, t=t * 2)
        ky = ap(t, ID["y"]["t0"] + .4, .4)
        ax.add_patch(patches.FancyBboxPatch((310, 815), 500, 70, boxstyle="round,pad=0,rounding_size=18",
                                            fc="white", ec=HZ, lw=3, alpha=ky, zorder=25))
        ptxt(560, 850, "Y = haemozoin", 42, HZ, ky, z=26)
        lvl = ap(t, ID["y"]["t0"] + .3, 2.0)
        thermo(1110, 900, lvl, k2)
        ptxt(1110, 565, "fever", 40, RED, ap(t, ID["y"]["t0"] + 1.0, .4) * k2, z=26)
    kb = back((t - ID["ans"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((180, 940), 860, 70, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kb), zorder=30))
        ptxt(610, 975, "(A) sporozoite and haemozoin", 42 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("A mosquito bites you.", BLACK), ("Days later: high fever.", BLACK),
                  ("What did it inject?", RED)], "PYQ #28 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["x"]["t0"], 0),
            ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["y"]["t0"], 0)]
