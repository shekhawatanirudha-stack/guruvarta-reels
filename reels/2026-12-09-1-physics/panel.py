# ------------------------------------------------------------------ panel: lamp on a pool floor, rays inside C escape, the rest reflect; top view shows the lit circle
WATER = "#2f7fbf"; LAMP = "#ffd23f"; SKY = "#eaf4ff"
SY, FY, LX = 200, 520, 700       # surface y, floor y, lamp x
D = FY - SY                      # 5 m
CRIT = math.asin(1 / 1.33)


def ray(th, prog, col_mode, alpha=1):
    """one ray from the lamp at angle th (rad from vertical); prog 0..1 is how far it has travelled."""
    if prog <= .01: return
    xs = LX + D * math.tan(th)
    escape = abs(th) < CRIT
    if col_mode == 0:
        c1 = c2 = LAMP
    else:
        c1 = LAMP if escape else "#ff8a80"; c2 = c1
    # leg 1 lamp -> surface (60 % of prog)
    p1 = min(1, prog / .6)
    xe = LX + (xs - LX) * p1; ye = FY + (SY - FY) * p1
    if -40 < xe < 1440:
        ax.plot([LX, xe], [FY, ye], color=c1, lw=4, alpha=alpha, zorder=8, solid_capstyle="round")
    if prog <= .6 or not (0 < xs < 1400): return
    p2 = (prog - .6) / .4
    if escape:
        ph = math.asin(min(1, 1.33 * math.sin(th)))
        L = 120 * p2
        ax.plot([xs, xs + L * math.sin(ph)], [SY, SY - L * math.cos(ph)], color=c2, lw=4, alpha=alpha, zorder=8,
                solid_capstyle="round")
    else:
        L = D / math.cos(th) * p2
        ax.plot([xs, xs + L * math.sin(th)], [SY, SY + L * math.cos(th)], color=c2, lw=4, alpha=alpha * .9, zorder=8,
                ls=(0, (6, 4)))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2, t3 = ID["s1"]["t0"], ID["s2"]["t0"], ID["s3"]["t0"]
    # side view of the pool
    ax.add_patch(patches.Rectangle((0, 70), 1400, SY - 70, fc=SKY, ec="none", zorder=1))
    ax.add_patch(patches.Rectangle((0, SY), 1400, D, fc=WATER, ec="none", alpha=.85, zorder=2))
    ax.add_patch(patches.Rectangle((0, FY), 1400, 40, fc="#9aa7b0", ec="none", zorder=2))
    xs_w = np.linspace(0, 1400, 80)
    ax.plot(xs_w, SY + 4 * np.sin(xs_w / 40 + t * 3), color="white", lw=3, zorder=3)
    ptxt(110, 110, "side view", 36, MUT, 1, font="K")
    # depth arrow
    ax.annotate("", xy=(1190, SY + 6), xytext=(1190, FY - 6),
                arrowprops=dict(arrowstyle="<|-|>", color="white", lw=4), zorder=13)
    ax.add_patch(patches.FancyBboxPatch((1212, (SY + FY) / 2 - 30), 90, 60, boxstyle="round,pad=0,rounding_size=14",
                                        fc="#14324f", ec="none", zorder=13))
    ptxt(1257, (SY + FY) / 2, "5 m", 40, "white", 1, z=14)
    # lamp
    glow = .5 + .5 * math.sin(t * 6)
    ax.add_patch(patches.Circle((LX, FY - 6), 34 + 6 * glow, fc=LAMP, ec="none", alpha=.35, zorder=9))
    ax.add_patch(patches.Circle((LX, FY - 6), 18, fc=LAMP, ec=BLACK, lw=2, zorder=10))
    angles = [math.radians(a) for a in range(-75, 76, 10)]
    if t < t1:
        u = (t % 1.6) / 1.6
        for th in angles: ray(th, u * 1.15, 0, .9)
    else:
        mode = 1
        for th in angles: ray(th, ap(t, t1, 1.0) * 1.0 + 0.0, mode)
        kc = ap(t, ID["eq"]["t0"], .5)
        if kc > .01:
            for s in (-1, 1):
                ax.plot([LX, LX + s * D * math.tan(CRIT)], [FY, SY], color=ORANGE, lw=5, ls="--", alpha=kc, zorder=11)
            ax.plot([LX, LX], [FY, SY], color="white", lw=2, ls=":", alpha=kc, zorder=11)
            arc = patches.Arc((LX, FY), 220, 220, theta1=-90, theta2=-90 + math.degrees(CRIT), color=ORANGE, lw=4,
                              alpha=kc, zorder=11)
            ax.add_patch(arc)
            ax.add_patch(patches.FancyBboxPatch((LX + 120, FY - 205), 190, 64, boxstyle="round,pad=0,rounding_size=14",
                                                fc="#14324f", ec=ORANGE, lw=2, alpha=kc, zorder=13))
            ptxt(LX + 215, FY - 173, "C ≈ 49°", 40, "#ffe08a", kc, z=14)
        kw = ap(t, ID["why1"]["t0"], .4) * (1 - ap(t, t2, .4))
        ptxt(1110, 465, "reflected back", 38, "#ffd0cc", kw, z=12)
        ptxt(290, 465, "reflected back", 38, "#ffd0cc", kw, z=12)
        kr = ap(t, ID["r"]["t0"], .5)
        if kr > .01:
            R = D * math.tan(CRIT) * kr
            ax.add_patch(patches.Rectangle((LX - R, SY - 8), 2 * R, 16, fc=LAMP, ec="none", alpha=.9, zorder=12))
            ax.annotate("", xy=(LX + R, SY - 40), xytext=(LX, SY - 40),
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3), zorder=12)
            ptxt(LX + R / 2, SY - 80, "r ≈ 5.7 m", 40, BLUE, ap(t, ID["r"]["t0"] + .3, .3), z=12)
    # top view
    ax.add_patch(patches.Rectangle((0, 560), 1400, 470, fc="#fffdf7", ec="none", zorder=1))
    kq = 1 - ap(t, ID["pic"]["t0"] - .8, .4)
    ptxt(700, 700, "From above: does the WHOLE surface glow?", 46, BLACK, kq)
    ptxt(700, 790, "or just a circle?  how big?", 46, RED, kq * ap(t, 2.8, .4))
    kt = ap(t, ID["pic"]["t0"] - .4, .5)
    if kt > .01:
        ptxt(700, 600, "seen from above", 38, MUT, kt, font="K")
        ax.add_patch(patches.FancyBboxPatch((230, 630), 940, 290, boxstyle="round,pad=0,rounding_size=24",
                                            fc="#14324f", ec=BLACK, lw=3, alpha=kt, zorder=3))
        kg = ap(t, ID["pic"]["t0"], 1.0)
        rr = 150 * kg
        for f, a in ((1.25, .15), (1.1, .3)):
            ax.add_patch(patches.Circle((520, 775), rr * f * .85, fc=LAMP, ec="none", alpha=a * kt, zorder=4))
        ax.add_patch(patches.Circle((520, 775), max(1, rr * .85), fc=LAMP, ec="#e0a800", lw=3, alpha=kt, zorder=5))
        ka = ap(t, ID["area"]["t0"], .4)
        ptxt(900, 735, "lit circle", 40, "#ffe08a", kt * ap(t, ID["pic"]["t0"] + .6, .3), z=6)
        ptxt(900, 810, "πr² ≈ 102 m²", 48, "white", ka, z=6)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((300, 940), 800, 72, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kb), zorder=30))
        ptxt(700, 976, "102 m²: nearest option is 100", 42 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("A lamp on the floor", BLACK), ("of a 5 m deep pool.", BLACK), ("Lit area: 30 or 120 m²?", RED)],
              "PYQ #25 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["eq"]["t0"], 0),
            ("pop", ID["r"]["t0"], 0), ("whoosh", ID["pic"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
