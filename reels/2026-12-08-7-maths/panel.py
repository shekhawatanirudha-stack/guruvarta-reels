# ------------------------------------------------------------------ panel: four students with success/fail bars, then a 16x16 grid: 21 red, 235 green
PEOPLE = [(190, 1 / 2, "1/2", BLUE), (480, 3 / 4, "3/4", PURPLE), (770, 1 / 4, "1/4", ORANGE), (1060, 1 / 8, "1/8", TEAL)]
FAILS = ["1/2", "1/4", "3/4", "7/8"]
GX, GY, CS = 330, 540, 25     # grid top-left and cell size (16 x 16)


def student(x, y, c, k, sad):
    ax.add_patch(patches.Circle((x, y), 48, fc=SKIN, ec=BLACK, lw=3, alpha=k, zorder=10))
    ax.add_patch(patches.Wedge((x, y), 50, 200, 340, fc="#3b2a20", ec="none", alpha=k, zorder=11))
    for dx in (-17, 17):
        ax.add_patch(patches.Circle((x + dx, y + 2), 5, fc=BLACK, ec="none", alpha=k, zorder=12))
    a0, a1 = (200, 340) if sad else (20, 160)
    ax.add_patch(patches.Arc((x, y + (38 if sad else 12)), 36, 22, theta1=a0, theta2=a1, color=BLACK, lw=3, alpha=k,
                             zorder=12))
    ax.add_patch(patches.FancyBboxPatch((x - 60, y + 56), 120, 90, boxstyle="round,pad=0,rounding_size=30", fc=c,
                                        ec=BLACK, lw=3, alpha=k, zorder=9))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    kf = ap(t, ID["s2"]["t0"], .5)
    for i, (x, p, lab, c) in enumerate(PEOPLE):
        student(x, 190, c, 1, kf > .5)
        # success / fail bar
        bw = 220
        ax.add_patch(patches.Rectangle((x - bw / 2, 370), bw * p, 40, fc=GREEN, ec=BLACK, lw=2, zorder=10))
        ax.add_patch(patches.Rectangle((x - bw / 2 + bw * p, 370), bw * (1 - p), 40, fc=RED, ec=BLACK, lw=2,
                                       alpha=.35 + .65 * kf, zorder=10))
        ptxt(x, 450, "solves " + lab, 36, GREEN, 1 - kf, font="K")
        ptxt(x, 450, "fails " + FAILS[i], 40, RED, ap(t, ID["fails"]["t0"] + .25 * i, .4))
    ptxt(645, 505, "", 10, BLACK, 0)
    # 16 x 16 grid of 256 equally likely outcomes
    kg = ap(t, ID["allf"]["t0"], .5)
    if kg > 0:
        nred = int(round(21 * ap(t, ID["allf"]["t0"] + .3, 1.2)))
        kgreen = ap(t, ID["s3"]["t0"] + .2, 1.2)
        ngreen = int(round(235 * kgreen))
        for j in range(256):
            r, cc = divmod(j, 16)
            if j < nred: fc = RED
            elif j - 21 < ngreen and j >= 21: fc = GREEN
            else: fc = "white"
            ax.add_patch(patches.Rectangle((GX + cc * CS, GY + r * CS), CS - 3, CS - 3, fc=fc, ec="#c9ccd1", lw=1,
                                           alpha=kg, zorder=10))
        ptxt(GX + 8 * CS, GY + 16 * CS + 35, "256 equally likely outcomes", 32, MUT, kg, font="K")
        ptxt(GX + 16 * CS + 40, GY + 40, "21 = all fail", 42, RED, ap(t, ID["allf"]["t0"] + 1.0, .4), ha="left")
        ptxt(GX + 16 * CS + 40, GY + 120, "235 = solved", 42, GREEN, kgreen, ha="left")
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((GX + 16 * CS + 20, GY + 200), 520, 110,
                                            boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=4,
                                            alpha=min(1, kb), zorder=30))
        ptxt(GX + 16 * CS + 280, GY + 255, "235/256 ≈ 92%", 42 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("4 students, 1 problem.", BLACK), ("Two are weak at it.", BLACK), ("Will it get solved?", RED)],
              "PYQ #23 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["fails"]["t0"], 0),
            ("pop", ID["allf"]["t0"], 0), ("whoosh", ID["s3"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
