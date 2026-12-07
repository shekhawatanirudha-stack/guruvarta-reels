# ------------------------------------------------------------------ panel: cockroach (top view), ventral nerve cord lights up, head cut off, body walks on
BODY = "#a0602e"; BODY2 = "#7a4421"; NERVE = "#ffd23f"
CY = 400


def legs(x, t, k, phase):
    for side in (-1, 1):
        sw = 22 * math.sin(t * 9 + phase + (0 if side > 0 else math.pi)) * k
        ax.plot([x, x + 30 + sw, x + 70 + sw], [CY + side * 40, CY + side * 120, CY + side * 175], color=BODY2, lw=6,
                solid_capstyle="round", zorder=4)


def roach(t, xray, cut, walk):
    hx = 300 - 110 * cut          # head slides away when cut
    # antennae + head
    for side in (-1, 1):
        xs = np.linspace(hx - 40, hx - 260, 30)
        ys = CY + side * (20 + 70 * ((hx - 40 - xs) / 220) ** 1.4) + 8 * np.sin(xs / 25 + t * 3)
        ax.plot(xs, ys, color=BODY2, lw=3, zorder=5)
    ax.add_patch(patches.Ellipse((hx, CY), 110, 120, fc=BODY, ec=BODY2, lw=3, alpha=1 - .55 * xray, zorder=6))
    for side in (-1, 1):
        ax.add_patch(patches.Ellipse((hx - 15, CY + side * 35), 26, 40, fc="#3b2414", ec="none", alpha=1 - .5 * xray,
                                     zorder=7))
    # legs (thorax) keep moving if walking
    for i, x in enumerate((420, 500, 580)):
        legs(x, t, walk, i * 2.1)
    # thorax plates
    for i, x in enumerate((420, 500, 580)):
        ax.add_patch(patches.FancyBboxPatch((x - 38, CY - 95), 76, 190, boxstyle="round,pad=0,rounding_size=22",
                                            fc=BODY, ec=BODY2, lw=3, alpha=1 - .55 * xray, zorder=6))
    # abdomen segments, tapering
    for i in range(8):
        x = 660 + i * 62; hh = 200 - i * 14
        ax.add_patch(patches.FancyBboxPatch((x - 30, CY - hh / 2), 60, hh, boxstyle="round,pad=0,rounding_size=20",
                                            fc=BODY if i % 2 else "#b06c36", ec=BODY2, lw=3, alpha=1 - .55 * xray, zorder=6))
    # folded wings over the back (hidden in the x-ray view)
    kw = 1 - xray
    if kw > .01:
        for side in (-1, 1):
            ax.add_patch(patches.Ellipse((800, CY + side * 42), 720, 120, angle=side * 3, fc="#c8894f", ec=BODY2, lw=3,
                                         alpha=.92 * kw, zorder=8))
        ax.plot([440, 1150], [CY, CY], color=BODY2, lw=3, alpha=kw, zorder=9)
    ax.plot([1145, 1200], [CY - 30, CY - 60], color=BODY2, lw=4, zorder=5)
    ax.plot([1145, 1200], [CY + 30, CY + 60], color=BODY2, lw=4, zorder=5)


def ganglia(t, kh, kt, ka, cut, glow):
    hx = 300 - 110 * cut
    pts = []
    if kh > 0:
        for dx, r in ((-10, 20), (20, 16)):
            ax.add_patch(patches.Circle((hx + dx, CY), r, fc=RED, ec="white", lw=2, alpha=kh, zorder=12))
    if kt > 0 or ka > 0:
        xs_t = [420, 500, 580]; xs_a = [660 + i * 80 for i in range(6)]
        x_end = (580 if ka <= 0 else 580 + (xs_a[-1] - 580) * ka)
        ax.plot([360, x_end], [CY, CY], color=NERVE, lw=6, alpha=max(kt, ka), zorder=11)
        if cut < .05 and kt > 0:
            ax.plot([hx + 20, 360], [CY, CY], color=NERVE, lw=6, alpha=kt, zorder=11)
        pulse = 1 + .15 * math.sin(t * 8) * glow
        for x in xs_t:
            ax.add_patch(patches.Circle((x, CY), 18 * pulse, fc=PURPLE, ec="white", lw=2, alpha=kt, zorder=12))
        for i, x in enumerate(xs_a):
            ka_i = ap(ka, i / 7, .2) if ka < 1 else 1
            ax.add_patch(patches.Circle((x, CY), 15 * pulse, fc=GREEN, ec="white", lw=2, alpha=ka_i, zorder=12))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    xray = ap(t, ID["g0"]["t0"], .5)
    cut = ap(t, ID["cut"]["t0"], .7)
    walk = 1 if t < ID["g0"]["t0"] or t > ID["cut"]["t0"] + .7 else .15
    roach(t, xray, cut, walk)
    kh = ap(t, ID["g1"]["t0"], .4); kt = ap(t, ID["g2"]["t0"], .4); ka = ap(t, ID["g2"]["t0"] + .4, 1.0)
    ganglia(t, kh, kt, ka, cut, walk)
    ptxt(700, 120, "x-ray view: ventral nerve cord", 40, MUT, xray * (1 - cut), font="K")
    if xray > 0:
        ptxt(250, 610, "head", 38, RED, kh * (1 - cut), font="Kb")
        ptxt(500, 610, "thorax: 3", 38, PURPLE, kt, font="Kb")
        ptxt(880, 610, "abdomen: 6", 38, GREEN, ka, font="Kb")
    # cut line before / during
    if t < ID["cut"]["t0"] + .3:
        kc = ap(t, .2, .3) * (1 - ap(t, ID["g0"]["t0"], .3)) + ap(t, ID["s2"]["t0"], .3)
        kc = min(1, kc)
        if kc > 0:
            ax.plot([360, 360], [CY - 170, CY + 170], color=RED, lw=4, ls="--", alpha=kc, zorder=20)
            ptxt(360, CY - 200, "cut here", 38, RED, kc)
    if t < ID["g0"]["t0"]:
        ptxt(800, 150, "dead or alive?", 48, RED, ap(t, 2.5, .4))
    if cut > .5:
        ptxt(780, 130, "still walks for days", 50, GREEN, ap(t, ID["cut"]["t0"] + .7, .4))
        ptxt(200, 665, "head: small part", 36, RED, ap(t, ID["cut"]["t0"] + .9, .4), font="Kb")
    # share bar: 2 head ganglia vs 9 in the body
    kb = ap(t, ID["cut"]["t0"] + .4, .5) * (1 - ap(t, ID["tot"]["t0"] - .3, .3))
    if kb > .01:
        ptxt(700, 720, "ganglia: in the head vs along the body", 38, MUT, kb, font="K")
        for i in range(11):
            x = 330 + i * 74
            ax.add_patch(patches.Circle((x, 800), 26, fc=RED if i < 2 else (PURPLE if i < 5 else GREEN), ec="white",
                                        lw=2, alpha=kb, zorder=12))
        ax.plot([440, 440], [760, 840], color=BLACK, lw=3, ls="--", alpha=kb, zorder=13)
        ptxt(365, 870, "2 lost", 36, RED, kb, font="Kb")
        ptxt(780, 870, "9 still working", 36, GREEN, kb, font="Kb")
    kt2 = back((t - ID["tot"]["t0"]) / .45)
    if kt2 > 0:
        ax.add_patch(patches.FancyBboxPatch((130, 760), 1140, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kt2), zorder=30))
        ptxt(700, 805, "(b) small part in head, rest ventral", 42 * max(.3, min(1.1, kt2)), GREEN, min(1, kt2), z=31)
    hook_card(t, [("Cut off a cockroach's", BLACK), ("head. What happens?", BLACK), ("Dead or alive?", RED)],
              "PYQ #20 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["g1"]["t0"], 0), ("pop", ID["g2"]["t0"], 0),
            ("snap", ID["cut"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
