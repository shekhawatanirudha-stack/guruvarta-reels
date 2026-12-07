# ------------------------------------------------------------------ panel: rocket leaves Earth but the Sun pulls it back; energy wells 1 + 12
SUNC = "#ffb703"; EARTH = "#2a9df4"
YR = 300            # line Sun - Earth - rocket
EX = 420            # Earth centre x


def rocket(x, y, k, flame, face=1):
    if k <= .01: return
    s = face
    body = [(x - 46 * s, y - 18), (x + 22 * s, y - 18), (x + 52 * s, y), (x + 22 * s, y + 18), (x - 46 * s, y + 18)]
    ax.add_patch(patches.Polygon(body, closed=True, fc="white", ec=BLACK, lw=3, alpha=k, zorder=20))
    ax.add_patch(patches.Polygon([(x - 46 * s, y - 18), (x - 62 * s, y - 34), (x - 30 * s, y - 18)], closed=True,
                                 fc=RED, ec=BLACK, lw=2, alpha=k, zorder=21))
    ax.add_patch(patches.Polygon([(x - 46 * s, y + 18), (x - 62 * s, y + 34), (x - 30 * s, y + 18)], closed=True,
                                 fc=RED, ec=BLACK, lw=2, alpha=k, zorder=21))
    ax.add_patch(patches.Circle((x + 6 * s, y), 7, fc=BLUE, ec=BLACK, lw=1.5, alpha=k, zorder=22))
    if flame > 0:
        fl = 30 + 18 * flame * (0.8 + 0.2 * math.sin(x * .3))
        ax.add_patch(patches.Polygon([(x - 46 * s, y - 12), (x - (46 + fl) * s, y), (x - 46 * s, y + 12)], closed=True,
                                     fc=ORANGE, ec="none", alpha=k, zorder=19))


def bar(y, w, col, label, val, k, kv):
    if k <= .01: return
    x0 = 330
    ptxt(x0 - 20, y, label, 40, BLACK, k, ha="right", font="K")
    ax.add_patch(patches.Rectangle((x0, y - 30), max(2, w), 60, fc=col, ec=BLACK, lw=2.5, alpha=.85 * k, zorder=10))
    for i in range(1, int(w / 60 + .01)):
        ax.plot([x0 + 60 * i, x0 + 60 * i], [y - 30, y + 30], color="white", lw=2, alpha=k, zorder=11)
    ptxt(x0 + w + 20, y, val, 44, col if col != SUNC else ORANGE, kv, ha="left")


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2, t3 = ID["s1"]["t0"], ID["s2"]["t0"], ID["s3"]["t0"]
    # space strip
    ax.add_patch(patches.Rectangle((0, 70), 1400, 460, fc="#14213d", ec="none", zorder=1))
    rng = np.random.default_rng(3)
    for sx, sy in zip(rng.uniform(250, 1390, 40), rng.uniform(85, 515, 40)):
        ax.add_patch(patches.Circle((sx, sy), 2.5, fc="white", ec="none", alpha=.7, zorder=2))
    for r, a in ((330, .10), (290, .2)):
        ax.add_patch(patches.Circle((-90, YR), r, fc=SUNC, ec="none", alpha=a, zorder=3))
    ax.add_patch(patches.Circle((-90, YR), 250, fc=SUNC, ec="#e07a10", lw=4, zorder=4))
    ptxt(70, 470, "Sun", 44, "#ffe08a", 1, z=5)
    ax.add_patch(patches.Circle((EX, YR), 52, fc=EARTH, ec="white", lw=3, zorder=6))
    ax.add_patch(patches.Ellipse((EX - 12, YR - 10), 40, 26, fc="#3aa655", ec="none", zorder=7))
    ptxt(EX, YR + 95, "Earth", 40, "#bfe3ff", 1, z=7)
    # rocket motion
    x0 = EX + 105
    if t < t1:
        rocket(x0, YR, 1, 0)
    elif t < t2:
        u = ((t - t1) % 3.4) / 3.4
        x = x0 + 640 * math.sin(math.pi * u)
        rocket(x, YR, 1, 1 if u < .12 else 0)
        out = u < .5
        ptxt(x, YR - 70, "11.2 km/s" if out else "pulled back!", 40, "#ffe08a" if out else "#ff8a80", 1, z=25)
        ax.annotate("", xy=(x + (90 if out else -90), YR + 60), xytext=(x, YR + 60),
                    arrowprops=dict(arrowstyle="-|>", color="#ff8a80" if not out else "white", lw=3), zorder=25)
    elif t < t3:
        rocket(x0, YR, 1, 0)
        ptxt(900, 160, "the Sun's grip is 12 times Earth's", 42, "#ffe08a", ap(t, ID["pic"]["t0"], .4), z=25)
    else:
        x = x0 + max(0, t - ID["v"]["t0"]) * 420
        rocket(min(x, 1500), YR, 1, 1 if t >= ID["v"]["t0"] else 0)
        kf = ap(t, ID["v"]["t0"] + 1.6, .4)
        ptxt(1080, 160, "40.4 km/s: free!", 52, "#9ef0b0", kf, z=25)
    # energy bars below
    ax.add_patch(patches.Rectangle((0, 530), 1400, 500, fc="#fffdf7", ec="none", zorder=1))
    kh = ap(t, ID["eq"]["t0"], .4)
    ptxt(700, 575, "energy to climb out (per kg), in Earth units", 38, MUT, kh, font="K")
    ke = ap(t, ID["eq"]["t0"], .5)
    bar(650, 60 * ke, BLUE, "Earth well", "1", kh, ke)
    ks = ap(t, ID["ratio"]["t0"], 1.2)
    bar(750, 60 * 12 * ks, SUNC, "Sun well", "12", kh * ap(t, ID["ratio"]["t0"] - .2, .3), ks)
    kt = ap(t, ID["sum"]["t0"], 1.0)
    bar(850, 60 * 13 * kt, RED, "you need", "13", ap(t, ID["sum"]["t0"] - .2, .3), kt)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((200, 910), 1000, 80, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kb), zorder=30))
        ptxt(700, 950, "11.2 × √13 ≈ 40.4: nearest is 42", 42 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("You blast off at 11.2 km/s.", BLACK), ("Earth lets you go.", BLACK), ("Does the Sun?", RED)],
              "PYQ #17 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["ratio"]["t0"], 0),
            ("whoosh", ID["v"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
