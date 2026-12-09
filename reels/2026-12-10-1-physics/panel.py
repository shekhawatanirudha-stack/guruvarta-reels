# ------------------------------------------------------------------ panel: jet flies in from the north, its sound rings spread; the ring from P reaches you just as the jet is overhead
SKY = "#eaf4ff"; GRASS = "#9fcf8a"; JET = "#5b6b7a"
GY, AX, PY = 880, 300, 270          # ground y, person x, plane altitude y
HH = GY - PY                        # height
PX0 = AX + HH / math.tan(math.radians(60))   # point P where the heard sound was emitted (x)
X_START = 1140
TRAVEL, PAUSE = 3.0, 0.9


def jet(x, y, a=1, sc=1.0):
    if a <= .01: return
    body = [(x - 70 * sc, y), (x - 40 * sc, y - 16 * sc), (x + 80 * sc, y - 16 * sc), (x + 100 * sc, y - 46 * sc),
            (x + 116 * sc, y - 46 * sc), (x + 108 * sc, y + 10 * sc), (x - 40 * sc, y + 14 * sc)]
    ax.add_patch(patches.Polygon(body, closed=True, fc=JET, ec=BLACK, lw=2, alpha=a, zorder=20))
    wing = [(x - 5 * sc, y), (x + 45 * sc, y + 50 * sc), (x + 70 * sc, y + 50 * sc), (x + 45 * sc, y)]
    ax.add_patch(patches.Polygon(wing, closed=True, fc="#3f4b57", ec=BLACK, lw=2, alpha=a, zorder=21))
    ax.add_patch(patches.Circle((x - 38 * sc, y - 4 * sc), 8 * sc, fc="#cfe8ff", ec=BLACK, lw=1.5, alpha=a, zorder=22))


def person(x, y, a=1):
    ax.add_patch(patches.Circle((x, y - 150), 26, fc=SKIN, ec=BLACK, lw=2, alpha=a, zorder=20))
    ax.plot([x, x], [y - 124, y - 50], color=BLACK, lw=5, alpha=a, zorder=19, solid_capstyle="round")
    ax.plot([x, x - 26], [y - 50, y], color=BLACK, lw=5, alpha=a, zorder=19, solid_capstyle="round")
    ax.plot([x, x + 26], [y - 50, y], color=BLACK, lw=5, alpha=a, zorder=19, solid_capstyle="round")
    ax.plot([x, x + 30, x + 22], [y - 110, y - 135, y - 160], color=BLACK, lw=5, alpha=a, zorder=19,
            solid_capstyle="round")   # hand to ear


def rings(xn, hi_on, a=1):
    """sound rings emitted along the path; the plane is now at xn. Sound speed = 2 x plane speed."""
    clip = patches.Rectangle((0, 70), 1300, GY - 70, transform=ax.transData)
    for xe in np.arange(X_START, xn, -95):
        r = 2 * (xe - xn)
        if r < 4: continue
        c = ax.add_patch(patches.Circle((xe, PY), r, fc="none", ec="#8aa6c1", lw=2, alpha=.45 * a, zorder=6))
        c.set_clip_path(clip)
    if hi_on and xn <= PX0:
        r = 2 * (PX0 - xn)
        c = ax.add_patch(patches.Circle((PX0, PY), r, fc="none", ec=BLUE, lw=5, alpha=a, zorder=7))
        c.set_clip_path(clip)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    ax.add_patch(patches.Rectangle((0, 0), 1400, GY, fc=SKY, ec="none", zorder=1))
    ax.add_patch(patches.Rectangle((0, GY), 1400, 1030 - GY, fc=GRASS, ec="none", zorder=1))
    ptxt(1090, 950, "north  →", 40, "#2f5d1f", 1, font="Kb", z=5)
    ptxt(120, 950, "south", 40, "#2f5d1f", 1, font="Kb", z=5)
    person(AX, GY)
    if t < t1:
        # the jet flies in; rings spread; the blue ring from P lands on you when the jet is overhead
        loop = TRAVEL + PAUSE
        u = min(1, (t % loop) / TRAVEL)
        xn = X_START + (AX - X_START) * u
        rings(xn, True)
        jet(xn, PY)
        if u >= 1:
            kk = ap(t % loop, TRAVEL, .2)
            ax.add_patch(patches.Circle((AX, GY - 150), 46, fc="none", ec=RED, lw=4, alpha=kk, zorder=23))
            ptxt(AX + 40, PY + 110, "it's overhead!", 42, RED, kk, ha="left")
            ptxt(PX0 + 200, 560, "but the sound came", 40, BLUE, kk)
            ptxt(PX0 + 200, 615, "from 60° over there", 40, BLUE, kk)
        kq = ap(t, 2.5, .4)
        ptxt(920, 120, "How fast is the jet?", 50, BLACK, kq)
    else:
        xn = AX
        rings(xn, True, .6)
        jet(AX, PY)
        k1 = ap(t, t1, .5)
        jet(PX0, PY, .35 * k1)
        ptxt(PX0 + 10, PY - 75, "P (then)", 40, ORANGE, k1)
        ptxt(AX - 95, PY - 75, "O (now)", 40, BLACK, k1)
        ptxt(AX - 75, GY - 30, "A", 44, BLACK, k1)
        ke = ap(t, ID["eq"]["t0"], .5)
        if ke > .01:
            ax.plot([PX0, AX + (PX0 - AX) * (1 - ke)], [PY, PY + HH * ke], color=BLUE, lw=6, alpha=1, zorder=24,
                    solid_capstyle="round")
            ax.plot([PX0, PX0 + (AX - PX0) * ke], [PY + 40, PY + 40], color=ORANGE, lw=6, zorder=24,
                    solid_capstyle="round")
            ptxt((PX0 + AX) / 2, PY + 80, "ut", 46, ORANGE, ap(t, ID["eq"]["t0"] + .4, .3))
            ptxt((PX0 + AX) / 2 + 95, (PY + GY) / 2 - 10, "vt", 46, BLUE, ap(t, ID["eq"]["t0"] + .4, .3))
        kr = ap(t, t2, .5)
        if kr > .01:
            ax.plot([AX, AX], [PY + 60, GY - 190], color=MUT, lw=3, ls=(0, (8, 6)), alpha=kr, zorder=18)
            ax.plot([AX, AX + 30, AX + 30], [PY + 70, PY + 70, PY + 40], color=BLACK, lw=3, alpha=kr, zorder=24)
            arc = patches.Arc((AX, GY), 230, 230, theta1=-60, theta2=0, color=RED, lw=5, alpha=kr, zorder=24)
            ax.add_patch(arc)
            ptxt(AX + 165, GY - 50, "60°", 46, RED, kr)
            ax.plot([AX, AX + 260], [GY, GY], color=RED, lw=3, alpha=kr, zorder=23)
        kc = ap(t, ID["cos"]["t0"], .5)
        if kc > .01:
            ax.add_patch(patches.FancyBboxPatch((760, 400), 500, 150, boxstyle="round,pad=0,rounding_size=22",
                                                fc="white", ec=BLACK, lw=3, alpha=kc, zorder=25))
            ptxt(1010, 445, "cos 60° = 1/2", 46, BLACK, kc, z=26)
            ptxt(1010, 510, "ut = vt / 2", 46, PURPLE, ap(t, ID["vp"]["t0"], .4), z=26)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((720, 600), 560, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1000, 645, "jet speed u = v/2", 44 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("You hear a jet at 60°.", BLACK), ("Look up: it's overhead!", BLACK), ("Jet: v/2 or √3v/2?", RED)],
              "PYQ #33 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["cos"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
