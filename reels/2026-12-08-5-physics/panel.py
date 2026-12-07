# ------------------------------------------------------------------ panel: a body goes down a shaft to R/2; only the inner ball pulls; g-r graph
CX, CY, RR = 360, 560, 330      # earth cross-section centre and radius (panel units)
GX0, GY0, GW, GH = 790, 860, 470, 520   # graph origin (bottom-left) and size


def depth_f(t):
    t1 = ID["s1"]["t0"]; t2 = ID["half"]["t0"]
    return 0.5 * ap(t, t1 + .6, max(.8, t2 - t1 - .6))


def g_of(r):  # r in units of R
    return r if r <= 1 else 1 / (r * r)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    f = depth_f(t)
    r = 1 - f
    # earth layers
    ax.add_patch(patches.Circle((CX, CY), RR, fc="#cfe3f5", ec="#2a6fb0", lw=4, zorder=2))
    ax.add_patch(patches.Circle((CX, CY), RR * .55, fc="#f6c28b", ec="none", alpha=.6, zorder=3))
    ax.add_patch(patches.Circle((CX, CY), RR * .25, fc="#f08a4b", ec="none", alpha=.7, zorder=3))
    ptxt(CX, CY + RR + 45, "Earth (cut open)", 38, "#2a6fb0", 1, font="K")
    # pulling ball below the body
    kb = ap(t, ID["ball"]["t0"], .5)
    if kb > 0:
        ax.add_patch(patches.Circle((CX, CY), RR * r, fc=ORANGE, ec=RED, lw=4, alpha=.35 * kb, zorder=4))
        ax.add_patch(patches.Circle((CX, CY), RR * r, fc="none", ec=RED, lw=4, ls="--", alpha=kb, zorder=5))
        ptxt(CX, CY + 60, "only this", 40, RED, kb, z=8)
        ptxt(CX, CY + 108, "pulls", 40, RED, kb, z=8)
    kw = ap(t, ID["why1"]["t0"], .5) * (1 - ap(t, ID["s3"]["t0"], .4))
    if kw > 0:
        for a in (200, 250, 290, 340):
            th = math.radians(a)
            x, y = CX + RR * .82 * math.cos(th), CY + RR * .82 * math.sin(th)
            ax.annotate("", xy=(x + 50 * math.cos(th), y + 50 * math.sin(th)), xytext=(x, y),
                        arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=3, alpha=kw), zorder=9)
        ptxt(CX + 30, CY - RR - 35, "shell above: pulls cancel", 36, PURPLE, kw, z=9)
    # shaft and body
    ax.add_patch(patches.Rectangle((CX - 18, CY - RR - 10), 36, RR + 10, fc="#fffdf7", ec=BLACK, lw=2, zorder=6))
    by = CY - RR * r
    ax.add_patch(patches.FancyBboxPatch((CX - 28, by - 44), 56, 40, boxstyle="round,pad=0,rounding_size=8",
                                        fc=BLUE, ec=BLACK, lw=2.5, zorder=12))
    ax.add_patch(patches.Rectangle((CX - 30, by - 4), 60, 10, fc=BLACK, ec="none", zorder=12))
    ax.plot([CX - 230, CX + 230], [CY - RR * .5, CY - RR * .5], color=MUT, lw=2, ls=":", zorder=6)
    ptxt(CX - 230, CY - RR * .5 - 25, "R/2", 34, MUT, ap(t, ID["s1"]["t0"], .4), font="K", ha="left")
    # scale reading
    wt = 200 * r
    col = BLUE if f < .02 else (RED if f > .48 else ORANGE)
    ax.add_patch(patches.FancyBboxPatch((900, 90), 340, 150, boxstyle="round,pad=0,rounding_size=16", fc="white",
                                        ec=col, lw=4, zorder=20))
    ptxt(1070, 122, "scale reads", 30, MUT, 1, font="K", z=21)
    ptxt(1070, 192, f"{wt:.0f} N", 64, col, 1, z=21)
    # graph g vs r
    kg = ap(t, ID["s2"]["t0"], .5)
    if kg > 0:
        ax.annotate("", xy=(GX0 + GW + 10, GY0), xytext=(GX0, GY0),
                    arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=2.5, alpha=kg), zorder=10)
        ax.annotate("", xy=(GX0, GY0 - GH - 30), xytext=(GX0, GY0),
                    arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=2.5, alpha=kg), zorder=10)
        ptxt(GX0 + GW + 30, GY0, "r", 44, BLACK, kg)
        ptxt(GX0, GY0 + 40, "centre", 30, MUT, kg, font="K")
        ptxt(GX0 - 30, GY0 - GH - 10, "g", 44, BLUE, kg)
        sx = GW / 1.6
        kl = ap(t, ID["eq"]["t0"], 1.0)
        rs = np.linspace(0, 1.6 * min(1, kl * 1.0 + .001), 120)
        ax.plot(GX0 + rs * sx, GY0 - np.array([g_of(q) for q in rs]) * GH * .9, color=BLUE, lw=5, alpha=kg, zorder=11)
        ax.plot([GX0 + sx, GX0 + sx], [GY0, GY0 - GH * .9], color=MUT, lw=2, ls=":", alpha=kg, zorder=10)
        ptxt(GX0 + sx, GY0 + 40, "R", 34, MUT, kg, font="K")
        ptxt(GX0 + .5 * sx, GY0 + 40, "R/2", 34, ORANGE, kg, font="K")
        ax.add_patch(patches.Circle((GX0 + r * sx, GY0 - g_of(r) * GH * .9), 14, fc=RED, ec=BLACK, lw=2, alpha=kg,
                                    zorder=12))
        kh = ap(t, ID["half"]["t0"], .5)
        ptxt(GX0 + .5 * sx - 30, GY0 - .45 * GH - 40, "g/2", 46, RED, kh, ha="right")
    kb2 = back((t - ID["tot"]["t0"]) / .45)
    if kb2 > 0:
        ax.add_patch(patches.FancyBboxPatch((860, 90), 420, 150, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb2), zorder=30))
        ptxt(1070, 165, "lighter: 100 N", 44 * max(.3, min(1.1, kb2)), GREEN, min(1, kb2), z=31)
    hook_card(t, [("You weigh 200 N here.", BLACK), ("Dig half way to", BLACK), ("Earth's centre.", BLACK),
                  ("Heavier or lighter?", RED)], "PYQ #21 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"] + .6, 0), ("pop", ID["half"]["t0"], 0),
            ("pop", ID["w"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
