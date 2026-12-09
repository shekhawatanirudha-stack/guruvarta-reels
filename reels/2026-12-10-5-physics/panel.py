# ------------------------------------------------------------------ panel: a soap bubble (two film surfaces, arrows pushing out) vs a water tank with a gauge diving to Z0
BX, BY = 330, 430          # bubble centre
TX0, TX1, TY0, TY1 = 760, 1220, 250, 900   # tank (water surface at TY0)
WCOL = "#cfe6fb"


def bubble(t, a=1, r=170, film=False):
    w = 1 + .03 * math.sin(t * 5)
    ax.add_patch(patches.Circle((BX, BY), r * w, fc="#eef6ff", ec="#7aa7d8", lw=5, alpha=.9 * a, zorder=10))
    for c, dr in (("#c58ad8", 8), ("#6fc2c8", -8)):
        ax.add_patch(patches.Arc((BX, BY), 2 * (r + dr) * w, 2 * (r + dr) * w, theta1=200, theta2=320, color=c, lw=4,
                                 alpha=.8 * a, zorder=11))
    ax.add_patch(patches.Ellipse((BX - r * .4, BY - r * .45), r * .45, r * .22, angle=-35, fc="white", ec="none",
                                 alpha=.9 * a, zorder=12))
    if film:   # two surfaces callout
        ax.add_patch(patches.Circle((BX, BY), r * w + 14, fc="none", ec=PURPLE, lw=3, ls="--", alpha=a, zorder=12))
        ax.add_patch(patches.Circle((BX, BY), r * w - 14, fc="none", ec=PURPLE, lw=3, ls="--", alpha=a, zorder=12))


def arrows_out(t, a, r=170):
    for k in range(8):
        ang = k * math.pi / 4 + .2
        s = r * .35 + 25 * ((t * 1.3 + k * .13) % 1)
        x0, y0 = BX + s * math.cos(ang), BY + s * math.sin(ang)
        x1, y1 = BX + (s + 70) * math.cos(ang), BY + (s + 70) * math.sin(ang)
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-|>", color=RED, lw=3.5, alpha=a, mutation_scale=22), zorder=13)


def tank(a=1):
    ax.add_patch(patches.Rectangle((TX0, TY0), TX1 - TX0, TY1 - TY0, fc=WCOL, ec="none", alpha=a, zorder=3))
    ax.plot([TX0, TX0, TX1, TX1], [TY0 - 80, TY1, TY1, TY0 - 80], color=BLACK, lw=4, alpha=a, zorder=4)
    for i in range(6):
        xx = TX0 + 20 + i * 75
        ax.plot([xx, xx + 40], [TY0 + 4, TY0 + 4], color="#7aa7d8", lw=3, alpha=a, zorder=4)


def gauge(depth_px, a=1):
    y = TY0 + depth_px
    gx = (TX0 + TX1) / 2
    ax.plot([gx - 120, gx - 120], [TY0, y], color=BLUE, lw=3, alpha=a, zorder=6)
    ax.plot([gx - 135, gx - 105], [TY0, TY0], color=BLUE, lw=3, alpha=a, zorder=6)
    ax.plot([gx - 135, gx - 105], [y, y], color=BLUE, lw=3, alpha=a, zorder=6)
    ax.add_patch(patches.Circle((gx, y), 34, fc="white", ec=BLACK, lw=3, alpha=a, zorder=7))
    ax.plot([gx, gx + 22], [y, y - 16], color=RED, lw=3, alpha=a, zorder=8)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    tank()
    ptxt(990, 190, "water", 38, MUT, 1, font="K")
    if t < t1:
        bubble(t)
        arrows_out(t, ap(t, 2.6, .4))
        # gauge goes down and up searching
        d = 40 + 560 * (.5 - .5 * math.cos((t - 2.6) * 1.6)) if t > 2.6 else 40
        gauge(d)
        ptxt(BX, 720, "1 mm bubble", 46, BLACK, ap(t, 2.6, .4))
        ptxt(640, 965, "Same push as how deep?", 54, RED, ap(t, 3.2, .4))
    else:
        bubble(t, film=t > ID["why1"]["t0"])
        arrows_out(t, 1)
        ke = ap(t, ID["eq"]["t0"], .4)
        ptxt(BX, 700, "ΔP = 4T/R = 100 Pa", 48, PURPLE, ke)
        kw = ap(t, ID["why1"]["t0"], .4) * (1 - ap(t, t2, .4))
        ptxt(BX, 790, "2 surfaces: 2T/R + 2T/R", 36, RED, kw)
        # gauge: settles at 1 cm (drawn exaggerated) after step 2
        k2 = ap(t, t2, 1.2)
        d = 40 + (140 - 40) * k2 if t > t2 else 40
        gauge(d)
        kh = ap(t, ID["h"]["t0"], .4)
        ptxt(BX, 870, "ρgZ₀ = 100 Pa", 48, BLUE, kh)
        ax.plot([TX0 + 20, TX1 - 20], [TY0 + 140, TY0 + 140], color=GREEN, lw=3, ls="--", alpha=kh, zorder=6)
        ptxt(990, TY0 + 330, "only 1 cm down", 46, GREEN, kh)
        ptxt(990, TY0 + 400, "(not to scale)", 30, MUT, kh, font="K")
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((420, 60), 560, 100, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(700, 110, "Z₀ = 1 cm", 56 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("A 1 mm soap bubble.", BLACK), ("Its inside pressure =", BLACK), ("1 cm or 1 m of water?", RED)],
              "PYQ #37 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.0, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
