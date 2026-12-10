# ------------------------------------------------------------------ panel: a deep well in cross-section; the stone falls (blue), splashes, the sound climbs back (orange); stopwatch and timeline
SOIL = "#c99a6b"; SOIL2 = "#a8784c"; WATER = "#6fb3e8"; SKYC = "#e6f3ff"
GY = 300                      # ground level (panel units, y down)
WX0, WX1 = 360, 560           # well walls
WY = 930                      # water surface
SX = (WX0 + WX1) / 2


def scene_bg(a=1, z=1):
    ax.add_patch(patches.Rectangle((0, 0), 1400, GY, fc=SKYC, ec="none", alpha=a, zorder=z))
    ax.add_patch(patches.Rectangle((0, GY), 1400, 1030 - GY, fc=SOIL, ec="none", alpha=a, zorder=z))
    for i in range(14):
        yy = GY + 40 + i * 50
        ax.plot([20 + (i % 3) * 30, 300], [yy, yy + 6], color=SOIL2, lw=2, alpha=.5 * a, zorder=z + .1)
    ax.add_patch(patches.Rectangle((WX0, GY), WX1 - WX0, 1030 - GY, fc="#3b3026", ec="none", alpha=a, zorder=z + .2))
    ax.add_patch(patches.Rectangle((WX0, WY), WX1 - WX0, 1030 - WY, fc=WATER, ec="none", alpha=a, zorder=z + .3))
    for xw in (WX0 - 30, WX1):
        ax.add_patch(patches.Rectangle((xw, GY - 70), 30, 70, fc="#9a9a9a", ec=BLACK, lw=2, alpha=a, zorder=z + .4))
    ax.plot([0, WX0 - 30], [GY, GY], color=BLACK, lw=3, alpha=a, zorder=z + .4)
    ax.plot([WX1 + 30, 1400], [GY, GY], color=BLACK, lw=3, alpha=a, zorder=z + .4)


def person(x, y, a=1, z=20):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y - 150), 28, fc=SKIN, ec=BLACK, lw=2.5, alpha=a, zorder=z))
    ax.plot([x, x], [y - 122, y - 50], color=BLACK, lw=5, alpha=a, zorder=z)
    ax.plot([x, x - 22], [y - 50, y], color=BLACK, lw=5, alpha=a, zorder=z)
    ax.plot([x, x + 22], [y - 50, y], color=BLACK, lw=5, alpha=a, zorder=z)
    ax.plot([x, x - 55], [y - 105, y - 120], color=BLACK, lw=5, alpha=a, zorder=z)   # arm out over the well
    ax.plot([x, x + 30], [y - 105, y - 70], color=BLACK, lw=5, alpha=a, zorder=z)
    ax.add_patch(patches.Circle((x + 38, y - 66), 14, fc="white", ec=BLACK, lw=2, alpha=a, zorder=z + 1))  # stopwatch


def stone(x, y, a=1, z=30, r=18):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y), r, fc="#6b6b6b", ec=BLACK, lw=2, alpha=a, zorder=z))


def arcs(x, y, n, a, z=32, c=ORANGE, r0=30):
    for i in range(n):
        ax.add_patch(patches.Arc((x, y), 2 * (r0 + 28 * i), 2 * (r0 + 28 * i), theta1=200, theta2=340, ec=c, lw=4,
                                 alpha=a * (1 - i / (n + 1)), zorder=z))


def arrow(x0, y0, x1, y1, c, a=1, z=40, lw=6):
    if a <= .01: return
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle="-|>,head_length=1.0,head_width=.6", color=c, lw=lw, alpha=a))


def drop_cycle(t, t0, period=3.2):
    """stone falls (slow-motion), splash, sound arcs climb; repeats"""
    u = ((t - t0) % period) / period
    if u < .62:
        f = (u / .62) ** 2
        stone(SX, GY - 60 + f * (WY - GY + 40))
        ptxt(SX - 170, GY + 70 + f * (WY - GY - 160), "falls", 38, BLUE, 1, z=35) if u > .05 else None
    else:
        v = (u - .62) / .38
        ka = 1 - v * .6
        for j in range(3):
            ax.add_patch(patches.Circle((SX - 45 + 45 * j, WY - 12 - 30 * math.sin(min(1, v * 3) * math.pi)), 9,
                                        fc="white", ec=WATER, lw=2, alpha=ka, zorder=34))
        yy = WY - 40 - v * (WY - GY - 40)
        arcs(SX, yy, 3, ka, r0=25)
        ptxt(SX - 170, yy, "sound up", 38, ORANGE, ka, z=35)


def hook_pic(t):
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .35) * k
    ax.add_patch(patches.Rectangle((330, 560), 740, 300, fc=SOIL, ec=BLACK, lw=2, alpha=kk, zorder=203))
    ax.add_patch(patches.Rectangle((630, 560), 140, 300, fc="#3b3026", ec="none", alpha=kk, zorder=204))
    ax.add_patch(patches.Rectangle((630, 820), 140, 40, fc=WATER, ec="none", alpha=kk, zorder=205))
    f = min(1, (t % 1.2) / 1.0) ** 2
    ax.add_patch(patches.Circle((700, 590 + f * 220), 13, fc="#6b6b6b", ec=BLACK, lw=2, alpha=kk, zorder=206))
    ax.add_patch(patches.FancyBboxPatch((380, 600), 200, 80, boxstyle="round,pad=0,rounding_size=14", fc="white",
                                        ec=BLACK, lw=2, alpha=kk, zorder=206))
    ax.text(480, 642, f"{min(2.07, t * 1.2):.2f} s", fontproperties=FP["Kb"], fontsize=40 * PX, color=BLACK,
            ha="center", va="center", alpha=kk, zorder=207)
    ax.text(920, 710, "depth?", fontproperties=FP["Kb"], fontsize=52 * PX, color="#ffd75e", ha="center",
            va="center", alpha=kk, zorder=207)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    scene_bg()
    person(WX0 - 110, GY)
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # depth marker on the right wall
    kd = ap(t, 2.6, .4)
    if kd > .01:
        ax.plot([WX1 + 55, WX1 + 55], [GY, WY], color="white", lw=3, alpha=kd, zorder=25)
        for yy in (GY, WY):
            ax.plot([WX1 + 40, WX1 + 70], [yy, yy], color="white", lw=3, alpha=kd, zorder=25)
        ptxt(WX1 + 95, (GY + WY) / 2 + 120, "L = 20 m", 40, "white", kd, ha="left", z=26)
    # falling stone loop before step 2, then the stone rests at the bottom
    if t < t2:
        drop_cycle(t, 2.4)
    # stopwatch card (right)
    kw = ap(t, 2.6, .4)
    if kw > .01:
        ax.add_patch(patches.FancyBboxPatch((850, 40), 420, 210, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                            ec=BLACK, lw=3, alpha=kw, zorder=45))
        ptxt(1060, 95, "stopwatch", 36, MUT, kw, z=46)
        if t < t2:
            ptxt(1060, 175, f"{((t - 2.4) % 3.2) / 3.2 * 2.07:.2f} s", 66, BLACK, kw, z=46)
        else:
            ptxt(1060, 175, "2.07 ± 0.01 s", 46, RED, kw, z=46)
    kq = ap(t, 2.6, .4) * (1 - ap(t, t1, .3))
    ptxt(1000, 420, "How sure is the", 46, BLACK, kq, z=50)
    ptxt(1000, 485, "depth?", 46, BLACK, kq, z=50)
    # step 1: timeline of the two parts
    k1 = ap(t, ID["eq"]["t0"], .5) * (1 - ap(t, t2, .4))
    if k1 > .01:
        ax.add_patch(patches.FancyBboxPatch((680, 330), 600, 330, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                            ec=BLACK, lw=3, alpha=k1, zorder=45))
        ptxt(980, 380, "where the 2.07 s goes", 36, BLACK, k1, z=46)
        L0, L1 = 720, 1230
        fb = L0 + (L1 - L0) * 2 / 2.07 * ap(t, ID["eq"]["t0"] + .3, 1.0)
        ax.add_patch(patches.Rectangle((L0, 440), fb - L0, 60, fc=BLUE, ec="none", alpha=k1, zorder=46))
        ks = ap(t, ID["num"]["t0"], .5) * k1
        ax.add_patch(patches.Rectangle((L1 - (L1 - L0) * .07 / 2.07, 440), (L1 - L0) * .07 / 2.07, 60, fc=ORANGE,
                                       ec="none", alpha=ks, zorder=47))
        ptxt(960, 545, "fall: 2 s", 40, BLUE, ap(t, ID["num"]["t0"], .4) * k1, z=46)
        ptxt(1110, 610, "sound: 0.07 s", 34, ORANGE, ks, z=46)
        arrow(1210, 585, 1226, 505, ORANGE, ks, z=48, lw=3)
    # step 2: an error in time becomes an error in depth
    k2 = ap(t, ID["dt"]["t0"], .5)
    if k2 > .01:
        stone(SX, WY - 25, 1, z=30)
        ax.add_patch(patches.Rectangle((WX0, WY - 70 * k2), WX1 - WX0, 140 * k2, fc="#ffd75e", ec="none", alpha=.45 * k2,
                                       zorder=29))
        ptxt(WX1 + 95, WY - 60, "± δL", 44, "#ffd75e", k2, ha="left", z=31)
        ax.add_patch(patches.FancyBboxPatch((680, 330), 600, 330, boxstyle="round,pad=0,rounding_size=22", fc="white",
                                            ec=BLACK, lw=3, alpha=k2, zorder=45))
        ptxt(980, 385, "0.01 s off on the watch", 38, RED, k2, z=46)
        ptxt(980, 455, "means the bottom could be", 30, BLACK, k2, z=46)
        kl = ap(t, ID["dl"]["t0"], .4)
        ptxt(980, 535, "about 19 cm off", 50, PURPLE, max(.0, kl) * k2, z=46)
        ptxt(980, 610, "out of 20 m", 38, BLACK, kl * k2, z=46)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((660, 700), 620, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=60))
        ptxt(970, 755, "δL/L ≈ 0.94% ≈ 1%", 40 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=61)
    hook_card(t, [("Drop a stone. Time it.", BLACK), ("0.01 s off: how far?", RED)], "PYQ #45 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["dt"]["t0"], 0), ("pop", ID["dl"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
