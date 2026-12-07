# ------------------------------------------------------------------ panel: small cell X and double-width cell Y breathing O2; O2 meter 1 vs 8 blocks
XC, YC = (300, 310), (830, 310)
RX, RY = 85, 170
CELLC = "#bfe8c8"


def cell(c, r, lab, col, k):
    ax.add_patch(patches.Circle(c, r, fc=CELLC, ec="#2f8f4e", lw=5, alpha=k, zorder=6))
    ax.add_patch(patches.Circle((c[0] - r * .25, c[1] - r * .2), r * .28, fc="#8fc9a0", ec="#2f8f4e", lw=2, alpha=k,
                                zorder=7))
    for a in range(0, 360, 60):
        th = math.radians(a + 20)
        ax.add_patch(patches.Ellipse((c[0] + r * .55 * math.cos(th), c[1] + r * .55 * math.sin(th)), r * .22, r * .12,
                                     angle=a, fc=ORANGE, ec="none", alpha=.7 * k, zorder=7))
    ptxt(c[0], c[1] + r + 45, lab, 44, col, k)


def bubbles(t, c, r, n, k, seed):
    if k <= .01: return
    rng = np.random.default_rng(seed)
    for i in range(n):
        th = rng.uniform(1.12 * math.pi, 1.8 * math.pi); ph = rng.uniform(0, 1)
        u = ((t * .45 + ph) % 1.0)
        d = r + 75 * (1 - u)
        a = k * min(1, (1 - u) * 4) * min(1, u * 4)
        ax.add_patch(patches.Circle((c[0] + d * math.cos(th), c[1] + d * math.sin(th)), 11, fc="#9fd3ff", ec=BLUE,
                                    lw=1.5, alpha=a, zorder=9))


def blocks(y, n, col, lab, k, kn):
    ptxt(250, y + 30, lab, 40, col, k, ha="right")
    shown = int(math.floor(n * kn + 1e-6))
    for i in range(shown):
        ax.add_patch(patches.FancyBboxPatch((280 + i * 110, y), 96, 60, boxstyle="round,pad=0,rounding_size=10",
                                            fc=col, ec=BLACK, lw=2, alpha=.85 * k, zorder=10))
        ptxt(280 + i * 110 + 48, y + 30, "O₂", 30, "white", k, z=11)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    cell(XC, RX, "X: 10 µm", BLUE, 1)
    cell(YC, RY, "Y: 20 µm", RED, 1)
    kc = ap(t, ID["s1"]["t0"], .5)
    bubbles(t, XC, RX, 4, kc, 1)
    bubbles(t, YC, RY, 26, kc, 2)
    # scale ratios beside the cells
    ks = ap(t, ID["why1"]["t0"], .4)
    ptxt(1190, 200, "surface x4", 40, PURPLE, ks)
    kv = ap(t, ID["vol"]["t0"], .4)
    ptxt(1190, 270, "volume x8", 46, RED, kv)
    ptxt(1190, 330, "(2 x 2 x 2)", 36, RED, kv, font="K")
    # oxygen meter
    km = ap(t, ID["prop"]["t0"], .5)
    if km > 0:
        ptxt(700, 660, "O₂ used per hour", 40, BLACK, km, font="K")
        blocks(720, 1, BLUE, "X", km, 1)
        blocks(840, 8, RED, "Y", km, ap(t, ID["vol"]["t0"] + .3, 2.0) if t >= ID["vol"]["t0"] else 1 / 8)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((1060, 420), 230, 110, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1175, 475, "8 : 1", 60 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("Double a cell's width.", BLACK), ("Same food, same air.", BLACK), ("2x, 4x or 8x the O₂?", RED)],
              "PYQ #24 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["vol"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
