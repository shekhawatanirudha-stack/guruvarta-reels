
# ------------------------------------------------------------------ maths panel: graph, crossing points, sweeping strips
X0, X1, Y0g, Y1g = -2.0, 3.0, -0.35, 1.75
PL, PR, PT, PBm = 150, 1290, 150, 900


def gx(x): return PL + (x - X0) / (X1 - X0) * (PR - PL)
def gy(y): return PBm - (y - Y0g) / (Y1g - Y0g) * (PBm - PT)


def fpar(x): return x * x / 4
def flin(x): return (x + 2) / 4
def F(x): return .25 * ((x * x / 2 + 2 * x - x ** 3 / 3) - (.5 - 2 + 1 / 3))


def axes(k):
    if k <= .01: return
    for xv in range(-2, 4):
        ax.plot([gx(xv)] * 2, [PT - 20, PBm + 10], color="#e3e7ee", lw=1.5, alpha=k, zorder=2)
        ptxt(gx(xv), gy(0) + 32, f"{xv}", 32, MUT, k, font="K", z=5)
    for yv in (0.5, 1.0, 1.5):
        ax.plot([PL, PR], [gy(yv)] * 2, color="#e3e7ee", lw=1.5, alpha=k, zorder=2)
        ptxt(gx(0) - 26, gy(yv), f"{yv:g}", 30, MUT, k, ha="right", font="K", z=5)
    ax.annotate("", xy=(PR + 30, gy(0)), xytext=(PL - 20, gy(0)),
                arrowprops=dict(arrowstyle="-|>", lw=2.5, color=BLACK, alpha=k), zorder=4)
    ax.annotate("", xy=(gx(0), PT - 40), xytext=(gx(0), PBm + 20),
                arrowprops=dict(arrowstyle="-|>", lw=2.5, color=BLACK, alpha=k), zorder=4)
    ptxt(PR + 20, gy(0) - 30, "x", 40, BLACK, k, font="Kb")
    ptxt(gx(0) + 30, PT - 40, "y", 40, BLACK, k, font="Kb")


def curve(f, xa, xb, u, col, k, lw=5, z=20):
    if u <= 0 or k <= .01: return
    xs = np.linspace(xa, xa + (xb - xa) * u, 160)
    ax.plot([gx(x) for x in xs], [gy(f(x)) for x in xs], color=col, lw=lw, alpha=k, zorder=z, solid_capstyle="round")


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    k = 1.0
    axes(ap(t, .2, .5))
    up = ease((t - S1[1]["t0"]) / 1.6); ul = ease((t - S1[2]["t0"]) / 1.4)
    curve(fpar, -1.9, 2.6, up, RED, k)
    curve(flin, -2.0, 3.0, ul, BLUE, k)
    kl = ap(t, ID["par"]["t0"], .4)
    ptxt(gx(-1.95), gy(1.15), "y = x²/4", 44, RED, kl, ha="left")
    ptxt(gx(2.95), gy(0.6), "y = (x + 2)/4", 44, BLUE, ap(t, ID["lin"]["t0"], .4), ha="right")
    # crossing points
    kp = back((t - ID["roots"]["t0"] - .3) / .45)
    for xv, lab in ((-1, "(-1, 1/4)"), (2, "(2, 1)")):
        if kp > 0:
            ax.add_patch(patches.Circle((gx(xv), gy(fpar(xv))), 16 * min(1.2, kp), fc=PURPLE, ec="white", lw=3, zorder=40))
            ptxt(gx(xv) + (-30 if xv < 0 else -25), gy(fpar(xv)) - (50 if xv < 0 else 60), lab, 40, PURPLE, min(1, kp), ha="right")
            ax.plot([gx(xv)] * 2, [gy(fpar(xv)), gy(0)], color=PURPLE, lw=2.5, ls=(0, (6, 6)), alpha=min(1, kp) * .8, zorder=15)
    # shading appears with Step 3
    ks = ap(t, ID["s3"]["t0"], .6)
    if ks > 0:
        xs = np.linspace(-1, 2, 120)
        poly = [(gx(x), gy(flin(x))) for x in xs] + [(gx(x), gy(fpar(x))) for x in xs[::-1]]
        ax.add_patch(patches.Polygon(poly, fc=GREEN, ec="none", alpha=.12 * ks, zorder=10))
    # test point x = 0
    kt = ap(t, ID["test"]["t0"], .4) * (1 - ap(t, ID["strip"]["t0"] + .5, .4))
    if kt > 0:
        ax.add_patch(patches.Circle((gx(0), gy(.5)), 13, fc=BLUE, zorder=41, alpha=kt))
        ax.add_patch(patches.Circle((gx(0), gy(0)), 13, fc=RED, zorder=41, alpha=kt))
        ptxt(gx(0) + 30, gy(.5) - 30, "line: 1/2", 38, BLUE, kt, ha="left")
        ptxt(gx(0) + 30, gy(0) + 60, "parabola: 0", 38, RED, kt, ha="left")
    # strips sweep left to right and the area counter climbs
    t_sw0 = ID["why3"]["t0"]; t_sw1 = ID["tot"]["t0"]
    if t >= ID["strip"]["t0"]:
        u = ease((t - t_sw0) / max(1.0, (t_sw1 - t_sw0) - .4)) if t >= t_sw0 else 0.0
        N = 15; dx = 3.0 / N
        nshow = int(u * N + .999) if u > 0 else 0
        for i in range(nshow):
            xa = -1 + i * dx; xm = xa + dx / 2
            fade = 1 if i == nshow - 1 else .75
            ax.add_patch(patches.Rectangle((gx(xa) + 2, gy(flin(xm))), gx(xa + dx) - gx(xa) - 4,
                                           gy(fpar(xm)) - gy(flin(xm)), fc=GREEN, ec="#136b3a", lw=1.5,
                                           alpha=.55 * fade, zorder=12))
        xi = -1 + 1.7 * 1.0 if u == 0 else min(2 - dx / 2, -1 + (nshow - .5) * dx)
        kh = ap(t, ID["strip"]["t0"], .4) * (1 - ap(t, ID["tot"]["t0"], .4))
        if kh > 0:
            xb = xi
            ax.annotate("", xy=(gx(xb), gy(flin(xb))), xytext=(gx(xb), gy(fpar(xb))),
                        arrowprops=dict(arrowstyle="<->", lw=3, color=BLACK, alpha=kh), zorder=45)
            ptxt(gx(xb) + 24, (gy(flin(xb)) + gy(fpar(xb))) / 2, "top - bottom", 38, BLACK, kh, ha="left", z=46)
        area = F(-1 + u * 3)
        ka = ap(t, t_sw0, .4)
        if ka > 0:
            ax.add_patch(patches.FancyBboxPatch((800, 34), 550, 92, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                                ec=GREEN, lw=3, alpha=ka, zorder=95))
            ptxt(825, 80, "area so far", 40, MUT, ka, ha="left", font="C", z=96)
            ptxt(1320, 80, f"{area:.3f}", 56, GREEN, ka, ha="right", z=96)
    # final answer
    kb = back((t - ID["tot"]["t0"]) / .5)
    if kb > 0:
        xs = np.linspace(-1, 2, 120)
        poly = [(gx(x), gy(flin(x))) for x in xs] + [(gx(x), gy(fpar(x))) for x in xs[::-1]]
        glow = .35 + .1 * math.sin(t * 6)
        ax.add_patch(patches.Polygon(poly, fc=GREEN, ec="#136b3a", lw=3, alpha=glow, zorder=13))
        ptxt(gx(.5), gy(.42), "9/8", 70 * max(.3, min(1.15, kb)), "#0d5c30", min(1, kb), z=60)
        ptxt(700, 975, "= 1.125 square units", 48, GREEN, ap(t, ID["ans"]["t0"], .4))
    if t < ID["s3"]["t0"]:
        ptxt(700, 975, "two crossing points fence in the area", 44, PURPLE, ap(t, ID["roots"]["t1"], .4) * (1 - ap(t, ID["s3"]["t0"] - .3, .3)), font="C")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=99))
    ax = BASE
    return vis


def mini_draw(t, k):
    ax.set_xlim(-1.6, 2.6); ax.set_ylim(-0.3, 1.6)
    xs = np.linspace(-1.5, 2.4, 80)
    ax.plot(xs, xs ** 2 / 4, color=RED, lw=3, alpha=k)
    ax.plot(xs, (xs + 2) / 4, color=BLUE, lw=3, alpha=k)
    xx = np.linspace(-1, 2, 60)
    ax.fill_between(xx, xx ** 2 / 4, (xx + 2) / 4, color=GREEN, alpha=(.3 + .1 * math.sin(t * 5)) * k)


def extra_events():
    ev = [("pop", ID["roots"]["t0"] + .3, 0), ("pop", ID["roots"]["t0"] + .45, 0), ("whoosh", ID["s3"]["t0"], 0),
          ("pop", ID["tot"]["t0"], 0)]
    t_sw0 = ID["why3"]["t0"]; t_sw1 = ID["tot"]["t0"]
    for i in range(15):
        ev.append(("pop", t_sw0 + (t_sw1 - t_sw0 - .4) * (i / 15) ** 0.7 * .9, 0))
    return ev
