# ------------------------------------------------------------------ panel: four M+ ions as orbital boxes; the 2nd electron is tugged out; IE2 bars (kJ/mol)
COLS = [("Cr", PURPLE, 5, 1, 5, 0, "3d⁵ 4s¹", 1591), ("Mn", "#1f6feb", 5, 2, 5, 1, "3d⁵ 4s²", 1509),
        ("Cu", RED, 10, 1, 10, 0, "3d¹⁰ 4s¹", 1958), ("Zn", GREEN, 10, 2, 10, 1, "3d¹⁰ 4s²", 1733)]
# name, colour, d (neutral), s (neutral), d (M+), s (M+), neutral config, IE2
CX = [175, 480, 785, 1090]
BW = 40


def arrow_e(x, y, up, c, a, z=14):
    dy = 16 if up else -16
    ax.annotate("", xy=(x, y - dy), xytext=(x, y + dy), arrowprops=dict(arrowstyle="-|>", color=c, lw=3, alpha=a),
                zorder=z)


def orbitals(cx, cy, d, s, k, hi=None, hk=0):
    """5 boxes of 3d + one 4s box; hi = ('d', i, up) or ('s', 0, up) marks the electron to be pulled."""
    x0 = cx - (5 * BW + 16 + BW) / 2
    for i in range(5):
        ax.add_patch(patches.Rectangle((x0 + i * BW, cy - 27), BW, 54, fc="white", ec=BLACK, lw=2, alpha=k, zorder=12))
    xs = x0 + 5 * BW + 16
    ax.add_patch(patches.Rectangle((xs, cy - 27), BW, 54, fc="white", ec=BLACK, lw=2, alpha=k, zorder=12))
    ptxt(x0 + 2.5 * BW, cy + 52, "3d", 30, MUT, k, font="K")
    ptxt(xs + BW / 2, cy + 52, "4s", 30, MUT, k, font="K")
    for j in range(d):
        i = j % 5; up = j < 5
        xx = x0 + i * BW + BW / 2 + (-7 if up else 7) * (d > 5 and (j % 5) < d - 5 or j >= 5)
        if hi and hi[0] == "d" and hi[1] == i and hi[2] == up:
            continue
        arrow_e(xx, cy, up, INKB, k)
    for j in range(s):
        up = j == 0
        xx = xs + BW / 2 + ((-7 if up else 7) if s == 2 else 0)
        if hi and hi[0] == "s" and hi[2] == up:
            continue
        arrow_e(xx, cy, up, INKB, k)
    if hi:
        kind, i, up = hi
        if kind == "d":
            xx = x0 + i * BW + BW / 2 + ((-7 if up else 7) if d > 5 and i < d - 5 else 0)
        else:
            xx = xs + BW / 2 + ((-7 if up else 7) if s == 2 else 0)
        pull = hk
        yy = cy - 150 * pull
        a = k * (1 - ap(pull, .85, .15))
        arrow_e(xx, yy, up, RED, a, z=16)
        if pull > .02:
            ax.add_patch(patches.Circle((xx, yy), 26, fc="none", ec=RED, lw=3, alpha=a, zorder=15))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    ion = ap(t, ID["c1"]["t0"], .6)
    for j, (nm, col, d0, s0, d1, s1, cfg, ie) in enumerate(COLS):
        cx = CX[j]
        ax.add_patch(patches.FancyBboxPatch((cx - 145, 110), 290, 410, boxstyle="round,pad=0,rounding_size=24",
                                            fc="white", ec=col, lw=4, zorder=10))
        lab = nm + ("⁺" if ion > .5 else "")
        ptxt(cx, 185, lab, 84, col, 1, z=13)
        if t < t1:
            ptxt(cx, 280, cfg, 40, INKB, 1, font="K", z=13)
            orbitals(cx, 420, d0, s0, 1)
        else:
            # first electron flies away (always the 4s one)
            kf = ap(t, t1 + .2, .8)
            if ion < 1:
                orbitals(cx, 420, d0, s0, 1 - ion)
                ax.annotate("", xy=(cx + 60, 300 - 120 * kf), xytext=(cx + 60, 330 - 120 * kf),
                            arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=3, alpha=1 - kf), zorder=16)
            if ion > .01:
                hi = None; hk = 0
                if t >= t2:
                    hi = ("s", 0, True) if s1 else ("d", 4, d1 == 5)
                    if d1 == 10 and not s1: hi = ("d", 4, False)
                    key = {"Mn": "e1", "Zn": "e1", "Cr": "e2", "Cu": "e3"}[nm]
                    tk = ID[key]["t0"]
                    hk = .25 * ap(t, t2 + .2, .4) + .75 * ap(t, tk, .8 if nm != "Cu" else 2.0)
                    if nm == "Cu": hk = min(hk, .25 + .07 * (1 + math.sin(t * 9)) * ap(t, tk, .3))
                orbitals(cx, 420, d1, s1, ion, hi, hk)
                cfg1 = {"Cr": "3d⁵", "Mn": "3d⁵ 4s¹", "Cu": "3d¹⁰", "Zn": "3d¹⁰ 4s¹"}[nm]
                kx = ap(t, ID["e3"]["t0"], .4) if nm == "Cu" else 0
                ptxt(cx, 280, cfg1, 40, col, ion * (1 - kx), font="Kb", z=13)
        if nm == "Cu":
            kfull = ap(t, ID["e3"]["t0"], .4) * (1 - ap(t, FLIP - .5, .3))
            ptxt(cx, 280, "full: holds on!", 30, RED, kfull, z=17)
    # bars
    ax.add_patch(patches.Rectangle((0, 540), 1400, 490, fc="#fffdf7", ec="none", zorder=1))
    kq = ap(t, 2.6, .4) * (1 - ap(t, ID["e1"]["t0"] - .5, .4))
    ptxt(700, 700, "Strip one electron from each.", 46, BLACK, kq)
    ptxt(700, 790, "Which fights hardest for the 2nd?", 46, RED, kq * ap(t, ID["s1"]["t0"], .4))
    kh = ap(t, ID["e1"]["t0"], .4)
    ptxt(700, 585, "second ionization energy, kJ/mol", 38, MUT, kh, font="K")
    order = {"Mn": "e1", "Zn": "e1", "Cr": "e2", "Cu": "e3"}
    for j, (nm, col, d0, s0, d1, s1, cfg, ie) in enumerate(COLS):
        y = 650 + 80 * j
        kb = ap(t, ID[order[nm]]["t0"] + .2, .9)
        if kb <= .01: continue
        ptxt(250, y, nm + "⁺", 44, col, min(1, kb * 3), ha="right")
        w = 760 * ie / 1958 * kb
        ax.add_patch(patches.Rectangle((280, y - 28), w, 56, fc=col, ec=BLACK, lw=2, alpha=.8, zorder=10))
        ptxt(290 + w, y, f"  {int(ie * kb)}", 40, col, min(1, kb * 3), ha="left")
    kc = back((t - ID["tot"]["t0"]) / .45)
    if kc > 0:
        ax.add_patch(patches.FancyBboxPatch((260, 958), 880, 62, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kc), zorder=30))
        ptxt(700, 989, "Cu wins: 1958 kJ/mol", 42 * max(.3, min(1.1, kc)), GREEN, min(1, kc), z=31)
    hook_card(t, [("Copper in your charger,", BLACK), ("zinc in your sunscreen.", BLACK),
                  ("Who guards electron #2?", RED)], "PYQ #26 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["c1"]["t0"], 0), ("pop", ID["e1"]["t0"], 0), ("pop", ID["e2"]["t0"], 0),
            ("whoosh", ID["e3"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
