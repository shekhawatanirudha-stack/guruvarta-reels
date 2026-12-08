# ------------------------------------------------------------------ panel: a person lifts 10 kg 1000 times; work meter climbs; fat energy splits 20% work / 80% heat; fat burned grows to 12.9 g
PX0, FLOOR = 380, 930          # person position and floor line (panel units)
FATC = "#f4c542"; HEATC = "#e8553b"


def lifts(t):
    t0, t1 = 2.7, ID["w"]["t1"] + .6
    p = min(1, max(0, (t - t0) / (t1 - t0)))
    return 1000 * p ** 2.2


def person(t, n, k):
    if k <= .01: return
    ph = n % 1 if n < 999.99 else 0
    up = math.sin(math.pi * ph) ** 2            # 0 at hips, 1 overhead
    by = 700 - 260 * up                         # bar height
    hx, hy = PX0, 470
    ax.add_patch(patches.Circle((hx, hy), 44, fc=SKIN, ec=BLACK, lw=3, alpha=k, zorder=12))
    ax.plot([hx, hx], [hy + 44, 730], color=BLACK, lw=7, alpha=k, solid_capstyle="round", zorder=11)
    ax.plot([hx, hx - 50, hx - 60], [730, 830, FLOOR], color=BLACK, lw=7, alpha=k, solid_capstyle="round", zorder=11)
    ax.plot([hx, hx + 50, hx + 60], [730, 830, FLOOR], color=BLACK, lw=7, alpha=k, solid_capstyle="round", zorder=11)
    for s in (-1, 1):   # arms: shoulder to elbow to bar
        ex = hx + s * (95 - 25 * up); ey = 560 + (by - 560) * .5 + 40 * (1 - up)
        ax.plot([hx, ex, hx + s * 110], [545, ey, by], color=BLACK, lw=6, alpha=k, solid_capstyle="round", zorder=13)
    ax.plot([hx - 190, hx + 190], [by, by], color="#555b61", lw=9, alpha=k, solid_capstyle="round", zorder=14)
    for s in (-1, 1):
        ax.add_patch(patches.FancyBboxPatch((hx + s * 170 - 22, by - 62), 44, 124, boxstyle="round,pad=0,rounding_size=10",
                                            fc=BLUE, ec=BLACK, lw=3, alpha=k, zorder=15))
    ptxt(hx + 235, by, "10 kg", 34, BLUE, k, z=16, ha="left")
    # 1 m marker
    ax.annotate("", xy=(hx - 250, 440), xytext=(hx - 250, 700),
                arrowprops=dict(arrowstyle="<|-|>", color=ORANGE, lw=3, alpha=k), zorder=10)
    ptxt(hx - 250, 395, "1 m", 36, ORANGE, k, z=16)
    ax.plot([60, 640], [FLOOR, FLOOR], color=BLACK, lw=4, alpha=k, zorder=10)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    n = lifts(t)
    person(t, n, 1)
    # lift counter and work meter (top left)
    ax.add_patch(patches.FancyBboxPatch((60, 60), 520, 230, boxstyle="round,pad=0,rounding_size=18", fc="white",
                                        ec=BLACK, lw=3, zorder=20))
    ptxt(320, 115, f"lifts:  {int(n)}", 52, BLACK, 1, z=21)
    kw = ap(t, ID["s1"]["t0"], .4)
    ptxt(320, 215, f"work:  {int(round(n * 98)):,} J", 44, BLUE, max(.25, kw), z=21)
    # right side: fat energy
    k2 = ap(t, ID["s2"]["t0"], .5)
    if k2 > .01:
        ax.add_patch(patches.Ellipse((860, 150), 220, 120, fc=FATC, ec="#b88a10", lw=3, alpha=k2, zorder=20))
        ptxt(860, 150, "1 kg fat", 38, "#6b4c00", k2, z=21)
        ptxt(860, 245, "3.8 × 10⁷ J", 38, BLACK, k2, z=21, font="K")
        # 20 / 80 split bar
        y0 = 320
        ax.add_patch(patches.Rectangle((720, y0), 560, 80, fc="white", ec=BLACK, lw=3, alpha=k2, zorder=20))
        fw = ap(t, ID["use"]["t0"], .8)
        ax.add_patch(patches.Rectangle((720, y0), 112 * fw, 80, fc=GREEN, ec="none", alpha=k2, zorder=21))
        kh = ap(t, ID["pic"]["t0"], .8)
        ax.add_patch(patches.Rectangle((832, y0), 448 * kh, 80, fc=HEATC, ec="none", alpha=.85 * k2, zorder=21))
        ptxt(720, y0 + 115, "20% work", 36, GREEN, fw * k2, z=22)
        ptxt(1060, y0 + 40, "80% heat", 40, "white", kh * k2, z=22)
        for j in range(4):   # heat wiggles rising
            u = (t * .7 + j / 4) % 1
            xs = 1060 + 70 * j + 14 * np.sin(np.linspace(0, 3 * math.pi, 20) + t * 6)
            ys = np.linspace(y0 - 10, y0 - 10 - 70, 20) - 40 * u
            ax.plot(xs, ys, color=HEATC, lw=3, alpha=kh * k2 * (1 - u), zorder=19)
        ptxt(1000, 500, "useful: 7.6 × 10⁶ J per kg", 36, ORANGE, ap(t, ID["use"]["t0"] + .4, .4), z=22, font="K")
    # step 3: fat burned grows
    k3 = ap(t, ID["s3"]["t0"], .5)
    if k3 > .01:
        g = 12.89 * ap(t, ID["m"]["t0"], 1.6)
        r = 20 + 70 * (g / 12.89) ** (1 / 3)
        ax.add_patch(patches.FancyBboxPatch((720, 560), 560, 330, boxstyle="round,pad=0,rounding_size=20",
                                            fc="white", ec=FATC, lw=4, alpha=k3, zorder=20))
        ptxt(1000, 610, "fat burned", 40, MUT, k3, z=21, font="K")
        ax.add_patch(patches.Circle((860, 760), r, fc=FATC, ec="#b88a10", lw=3, alpha=k3, zorder=21))
        ptxt(1110, 760, f"{g:.1f} g", 70, RED, k3, z=22)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((720, 900), 560, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1000, 945, "(d) 12.89 × 10⁻³ kg", 44 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("Lift 10 kg, 1000 times.", BLACK), ("Fat you burn:", BLACK), ("2 g or 13 g?", RED)],
              "PYQ #29 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["w"]["t0"], 0),
            ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["m"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
