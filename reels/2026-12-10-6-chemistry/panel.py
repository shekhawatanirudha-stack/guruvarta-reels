# ------------------------------------------------------------------ panel: a balance shows 1 g O2 vs 4 g N2 (mass 1:4); then a jar fills with 7 O2 and 32 N2 molecules (count 7:32)
OCOL = "#e0453a"; NCOL = "#3b6fd8"
JX0, JX1, JY0, JY1 = 700, 1240, 230, 900


def dumbbell(x, y, c, a=1, r=16, ang=0.0):
    dx, dy = r * .8 * math.cos(ang), r * .8 * math.sin(ang)
    for s in (-1, 1):
        ax.add_patch(patches.Circle((x + s * dx, y + s * dy), r, fc=c, ec=BLACK, lw=1.5, alpha=a, zorder=20))


def balance(t, a=1):
    # beam tilts toward N2 side (heavier pile)
    tilt = math.radians(8) * (.5 + .5 * math.sin(min(t, 2.5) * 2)) if t < 2.6 else math.radians(8)
    cx, cy = 340, 330
    L = 230
    xl, yl = cx - L * math.cos(tilt), cy - L * math.sin(tilt)
    xr, yr = cx + L * math.cos(tilt), cy + L * math.sin(tilt)
    ax.plot([cx, cx], [cy, 700], color=BLACK, lw=6, alpha=a, zorder=5)
    ax.add_patch(patches.Polygon([(cx - 90, 720), (cx + 90, 720), (cx, 690)], fc=MUT, ec=BLACK, lw=2, alpha=a, zorder=5))
    ax.plot([xl, xr], [yl, yr], color=BLACK, lw=6, alpha=a, zorder=6)
    for (px, py, col, lab, n) in ((xl, yl, OCOL, "1 g O₂", 1), (xr, yr, NCOL, "4 g N₂", 4)):
        ax.plot([px - 70, px, px + 70], [py + 140, py, py + 140], color=BLACK, lw=2, alpha=a, zorder=6)
        ax.add_patch(patches.Rectangle((px - 90, py + 140), 180, 14, fc=BLACK, alpha=a, zorder=7))
        for j in range(n):
            ax.add_patch(patches.Rectangle((px - 80 + j * 40, py + 90), 36, 50, fc=col, ec=BLACK, lw=1.5, alpha=a,
                                           zorder=7))
        ptxt(px, py + 200, lab, 40, col, a)


def jar(a=1):
    ax.add_patch(patches.FancyBboxPatch((JX0, JY0), JX1 - JX0, JY1 - JY0, boxstyle="round,pad=0,rounding_size=30",
                                        fc="#f3f7fb", ec=BLACK, lw=4, alpha=a, zorder=3))


def molecules(t, n_o, n_n, a=1):
    rng = np.random.default_rng(7)
    pts = []
    for i in range(n_o + n_n):
        pts.append((JX0 + 45 + rng.random() * (JX1 - JX0 - 90), JY0 + 45 + rng.random() * (JY1 - JY0 - 90),
                    rng.random() * 6.28, rng.random() * 6.28))
    for i, (x, y, p, an) in enumerate(pts):
        x += 10 * math.sin(t * 2 + p); y += 10 * math.cos(t * 1.7 + p)
        dumbbell(x, y, OCOL if i < n_o else NCOL, a, 13, an + t)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    balance(t)
    ptxt(340, 120, "mass  1 : 4", 50, BLACK, 1)
    jar()
    ptxt(970, 170, "count the molecules", 40, MUT, 1, font="K")
    if t < t1:
        ptxt(640, 960, "Same jar. Molecules 1 : 4 ?", 52, RED, ap(t, 3.0, .4))
        molecules(t, 0, 0)
    else:
        ke = ap(t, ID["eq"]["t0"], .3)
        no = int(round(7 * min(1, max(0, (t - ID["eq"]["t0"]) / 1.5))))
        nn = int(round(32 * min(1, max(0, (t - ID["eq"]["t0"]) / 2.2))))
        molecules(t, no, nn)
        ptxt(600, 800, f"O₂: {no}", 48, OCOL, ke)
        ptxt(600, 870, f"N₂: {nn}", 48, NCOL, ke)
        kw = ap(t, ID["why1"]["t0"], .4)
        ptxt(340, 960, "lighter = more of them", 40, RED, kw * (1 - ap(t, t2, .3)))
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((720, 30), 500, 100, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(970, 80, "7 : 32", 60 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("O₂ and N₂ in one jar.", BLACK), ("Mass ratio 1 : 4.", BLACK), ("Molecules: 1:4 or 7:32?", RED)],
              "PYQ #38 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.0, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
