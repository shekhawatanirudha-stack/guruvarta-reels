# ------------------------------------------------------------------ panel: cells double in a flask with a clock (every 15 min); then pipette 0.01 mL into a tube, plate 0.1 mL, 102 colonies; 2^12 = 4096
BCOL = "#6fbf73"; BCOL2 = "#3f8f47"


def rod(x, y, a=1, ang=0.0, s=1.0):
    ax.add_patch(patches.Ellipse((x, y), 34 * s, 15 * s, angle=math.degrees(ang), fc=BCOL, ec=BCOL2, lw=1.5, alpha=a,
                                 zorder=20))


def flask(a=1):
    pts = [(250, 300), (250, 420), (110, 760), (550, 760), (410, 420), (410, 300)]
    ax.add_patch(patches.Polygon(pts, closed=False, fc="#eef7ee", ec=BLACK, lw=4, alpha=a, zorder=5))
    ax.add_patch(patches.Polygon([(185, 580), (475, 580), (550, 760), (110, 760)], fc="#f4e6b0", ec="none", alpha=.8 * a,
                                 zorder=6))


def cells(n, t, a=1):
    rng = np.random.default_rng(3)
    for i in range(n):
        u = rng.random(); v = rng.random()
        y = 600 + v * 140
        half = 55 + (y - 580) * 75 / 180 * 2.2
        x = 330 + (u - .5) * 2 * min(half, 200)
        rod(x + 4 * math.sin(t * 3 + i), y, a, rng.random() * 3.14, .8)


def clock(mins, a=1, cx=330, cy=150, r=75):
    ax.add_patch(patches.Circle((cx, cy), r, fc="white", ec=BLACK, lw=3, alpha=a, zorder=20))
    ang = math.radians(90 - mins / 60 * 360)
    ax.plot([cx, cx + r * .8 * math.cos(ang)], [cy, cy - r * .8 * math.sin(ang)], color=RED, lw=4, alpha=a, zorder=21)
    ax.plot([cx, cx + r * .5 * math.cos(math.radians(90 - mins / 720 * 360))],
            [cy, cy - r * .5 * math.sin(math.radians(90 - mins / 720 * 360))], color=BLACK, lw=5, alpha=a, zorder=21)
    ptxt(cx + r + 15, cy, f"{int(mins)} min", 40, BLACK, a, ha="left")


def plate(n_col, a=1, cx=1000, cy=640, r=200):
    ax.add_patch(patches.Circle((cx, cy), r, fc="#fbefc8", ec=BLACK, lw=4, alpha=a, zorder=10))
    rng = np.random.default_rng(11)
    for i in range(n_col):
        rr = r * .88 * math.sqrt(rng.random()); th = rng.random() * 6.283
        ax.add_patch(patches.Circle((cx + rr * math.cos(th), cy + rr * math.sin(th)), 7, fc="#f2a03d", ec="#b86d12",
                                    lw=1, alpha=a, zorder=11))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    flask()
    if t < t1:
        loop = 3.0
        tl = t % loop
        g = min(5, int(tl / .5))           # 1, 2, 4, ... 32 cells shown
        cells(2 ** g, t)
        clock(15 * g)
        ptxt(330, 840, f"{2 ** g} cells", 44, GREEN, 1)
        ptxt(980, 380, "250 cells", 50, BLACK, ap(t, 2.6, .4))
        ptxt(980, 460, "3 hours later:", 50, BLACK, ap(t, 2.9, .4))
        ptxt(980, 560, "over a million", 56, RED, ap(t, 3.2, .4))
        ptxt(980, 650, "per mL", 56, RED, ap(t, 3.2, .4))
    else:
        cells(32, t)
        clock(180)
        # dilution tube and pipette
        ke = ap(t, ID["eq"]["t0"], .4)
        ax.add_patch(patches.FancyBboxPatch((700, 140), 70, 230, boxstyle="round,pad=0,rounding_size=30",
                                            fc="#e9f1fb", ec=BLACK, lw=3, zorder=8))
        ptxt(735, 410, "9.99 mL", 32, MUT, 1, font="K")
        ax.annotate("", xy=(690, 200), xytext=(520, 330), arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=3),
                    zorder=9)
        ptxt(560, 380, "0.01 mL", 34, PURPLE, 1, font="Kb")
        ptxt(1010, 230, "1 : 1000", 54, PURPLE, ke)
        ax.annotate("", xy=(940, 440), xytext=(780, 330), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3), zorder=9)
        ncol = int(102 * min(1, max(0, (t - t1) / 2.0)))
        plate(ncol)
        ptxt(1000, 890, f"{ncol} colonies in 0.1 mL", 40, BLUE, 1)
        kh = ap(t, ID["h"]["t0"], .4)
        if kh > .01:
            ax.add_patch(patches.FancyBboxPatch((80, 790), 500, 100, boxstyle="round,pad=0,rounding_size=20",
                                                fc="white", ec=GREEN, lw=3, alpha=kh, zorder=25))
            ptxt(330, 840, "250 × 2¹² ≈ 1.02 × 10⁶", 33, GREEN, kh, z=26)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((80, 915), 500, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(330, 960, "every 15 min", 52 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("250 bacteria. 3 hours.", BLACK), ("A million per mL.", BLACK), ("Doubling: 15 or 40 min?", RED)],
              "PYQ #40 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.0, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
