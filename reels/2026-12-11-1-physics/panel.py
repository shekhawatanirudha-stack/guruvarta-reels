# ------------------------------------------------------------------ panel: two astronauts adrift in deep space, the ship leaves; mutual gravity pulls them together to the centre of mass
SPACE = "#101a33"; SUIT = "#f2f4f7"; VISOR = "#f0b54a"
rng_st = np.random.default_rng(7)
STARS = [(rng_st.uniform(20, 1380), rng_st.uniform(20, 1010), rng_st.uniform(1.5, 4)) for _ in range(70)]
CY = 560


def astronaut(x, y, a=1, sc=1.0, z=20, tilt=0, col=BLUE):
    if a <= .01: return
    r = lambda u, v: (x + sc * (u * math.cos(tilt) - v * math.sin(tilt)), y + sc * (u * math.sin(tilt) + v * math.cos(tilt)))
    ax.add_patch(patches.Polygon([r(-48, -40), r(48, -40), r(44, 70), r(-44, 70)], closed=True, fc="#c9ced6", ec=BLACK,
                                 lw=2, alpha=a, zorder=z))                       # backpack outline
    ax.add_patch(patches.FancyBboxPatch((x - 40 * sc, y - 45 * sc), 80 * sc, 120 * sc,
                                        boxstyle=f"round,pad=0,rounding_size={22 * sc}", fc=SUIT, ec=BLACK, lw=2.5,
                                        alpha=a, zorder=z + 1))
    for (u0, v0, u1, v1) in ((-38, -25, -85, 25), (38, -25, 85, 20), (-20, 70, -34, 140), (20, 70, 36, 138)):
        ax.plot(*zip(r(u0, v0), r(u1, v1)), color=BLACK, lw=26 * sc + 4, alpha=a, zorder=z, solid_capstyle="round")
        ax.plot(*zip(r(u0, v0), r(u1, v1)), color=SUIT, lw=26 * sc, alpha=a, zorder=z, solid_capstyle="round")
    hx, hy = r(0, -80)
    ax.add_patch(patches.Circle((hx, hy), 44 * sc, fc=SUIT, ec=BLACK, lw=2.5, alpha=a, zorder=z + 2))
    ax.add_patch(patches.Ellipse((hx + 6 * sc, hy + 2 * sc), 60 * sc, 42 * sc, fc=VISOR, ec=BLACK, lw=2, alpha=a,
                                 zorder=z + 3))
    ax.add_patch(patches.Rectangle((x - 20 * sc, y - 10 * sc), 40 * sc, 22 * sc, fc=col, ec=BLACK, lw=1.5, alpha=a,
                                   zorder=z + 2))


def ship(x, y, a=1, z=10):
    if a <= .01: return
    ax.add_patch(patches.Polygon([(x - 90, y - 30), (x + 60, y - 30), (x + 120, y), (x + 60, y + 30), (x - 90, y + 30)],
                                 closed=True, fc="#b8c2cf", ec=BLACK, lw=2, alpha=a, zorder=z))
    ax.add_patch(patches.Polygon([(x - 90, y - 30), (x - 120, y - 60), (x - 60, y - 30)], fc=RED, ec=BLACK, lw=2, alpha=a, zorder=z))
    ax.add_patch(patches.Polygon([(x - 90, y + 30), (x - 120, y + 60), (x - 60, y + 30)], fc=RED, ec=BLACK, lw=2, alpha=a, zorder=z))
    ax.add_patch(patches.Circle((x + 40, y), 12, fc="#cfe8ff", ec=BLACK, lw=1.5, alpha=a, zorder=z + 1))


def sky(z=1, a=1, box=(0, 0, 1400, 1030)):
    x0, y0, x1, y1 = box
    ax.add_patch(patches.Rectangle((x0, y0), x1 - x0, y1 - y0, fc=SPACE, ec="none", alpha=a, zorder=z))
    for (sx, sy, sr) in STARS:
        if x0 < sx < x1 and y0 < sy < y1:
            ax.add_patch(patches.Circle((sx, sy), sr, fc="white", ec="none", alpha=.8 * a, zorder=z + .1))


def arrow(x0, y0, x1, y1, c, a=1, z=40, lw=7):
    if a <= .01: return
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle="-|>,head_length=1.2,head_width=.7", color=c, lw=lw, alpha=a))


def hook_pic(t):
    """small version of the main picture, drawn ON the hook card (first 2.3 s)"""
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .35) * k
    sky(z=203, a=kk, box=(250, 560, 1150, 860))
    dx = 40 * math.sin(t * 2.2)
    astronaut(470 + dx, 720, kk, .62, z=204, tilt=.25)
    astronaut(930 - dx, 720, kk, .62, z=204, tilt=-.3, col=ORANGE)
    ptxt(700, 705, "?", 90, "#ffd75e", kk, z=210)
    arrow(640, 780, 560, 780, "#ffd75e", kk, z=210, lw=5); arrow(760, 780, 840, 780, "#ffd75e", kk, z=210, lw=5)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    sky()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # positions: before Step 2 they float almost still; from Step 2 on they slide towards the centre of mass (CM)
    XA0, XB0 = 330, 1070          # m1 heavier (blue, left), m2 lighter (orange, right)
    M1, M2 = 1.6, 1.0
    XCM = (M1 * XA0 + M2 * XB0) / (M1 + M2)
    u = ap(t, ID["cm"]["t0"], 3.5) * .5
    xa = XA0 + (XCM - XA0) * u
    xb = XB0 + (XCM - XB0) * u
    bob = 8 * math.sin(t * 1.6)
    # the ship drifts away at the start
    ks = 1 - ap(t, 6.0, 1.0)
    ship(700 + 160 * min(1, t / 6.0) + 60, 160 - 40 * min(1, t / 6.0), ks)
    if ks > .01 and t > 2.6:
        ptxt(980, 250, "contact lost", 40, "#ffd75e", ks * ap(t, 2.6, .4))
    astronaut(xa, CY + bob, 1, 1.0, tilt=.2)
    astronaut(xb, CY - bob, 1, .85, tilt=-.25, col=ORANGE)
    kq = ap(t, 2.6, .4) * (1 - ap(t, t1, .3))
    ptxt(700, 900, "Will they drift apart or together?", 46, "white", kq)
    k1 = ap(t, t1, .5)
    if k1 > .01:
        ptxt(xa, CY + 200, "m₁", 48, "#8fb7ff", k1)
        ptxt(xb, CY + 190, "m₂", 48, ORANGE, k1)
        ptxt(700, 110, "no planet, no Sun nearby", 42, "white", k1 * (1 - ap(t, t2, .4)))
    ke = ap(t, ID["eq"]["t0"], .5)
    if ke > .01:
        L = max(40, min(140, (xb - xa - 200) / 2 - 10))
        arrow(xa + 95, CY - 40, xa + 95 + L * ke, CY - 40, "#ffd75e", ke)
        arrow(xb - 95, CY - 40, xb - 95 - L * ke, CY - 40, "#ffd75e", ke)
        ptxt(xa + 95 + L / 2, CY - 95, "F", 50, "#ffd75e", ke)
        ptxt(xb - 95 - L / 2, CY - 95, "F", 50, "#ffd75e", ke)
        if xb - xa > 420:
            ax.plot([xa + 60, xb - 60], [CY + 130, CY + 130], color="white", lw=2, ls=(0, (8, 6)), alpha=.7 * ke, zorder=30)
            ptxt((xa + xb) / 2, CY + 165, "r", 44, "white", ke)
    kr = ap(t, ID["why1"]["t0"], .4) * (1 - ap(t, t2, .4))
    if kr > .01:
        ax.add_patch(patches.FancyBboxPatch((420, 150), 560, 120, boxstyle="round,pad=0,rounding_size=22",
                                            fc="white", ec=BLACK, lw=3, alpha=kr, zorder=45))
        ptxt(700, 210, "F = G m₁ m₂ / r²", 52, BLACK, kr, z=46)
    kc = ap(t, ID["acc"]["t0"], .5)
    if kc > .01:
        ax.add_patch(patches.FancyBboxPatch((330, 130), 740, 160, boxstyle="round,pad=0,rounding_size=22",
                                            fc="white", ec=BLACK, lw=3, alpha=kc, zorder=45))
        ptxt(700, 180, "nothing cancels F", 42, RED, kc, z=46)
        ptxt(700, 245, "each one: a = F / m", 42, BLACK, kc, z=46)
    km = ap(t, ID["cm"]["t0"], .5)
    if km > .01:
        ax.plot([XCM, XCM], [CY + 40, CY + 230], color="#ffd75e", lw=3, ls=(0, (6, 6)), alpha=km, zorder=12)
        ax.add_patch(patches.Circle((XCM, CY + 245), 14, fc="#ffd75e", ec="none", alpha=km, zorder=13))
        ptxt(XCM, CY + 290, "centre of mass (stays still)", 38, "#ffd75e", km)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((220, 905), 960, 95, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=60))
        ptxt(700, 952, "they move towards each other", 44 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=61)
    hook_card(t, [("Two astronauts, adrift.", BLACK), ("Drift apart or together?", RED)], "PYQ #41 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["acc"]["t0"], 0), ("whoosh", ID["cm"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
