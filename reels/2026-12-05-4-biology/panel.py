
# ------------------------------------------------------------------ panel: carrier parents, gametes, Punnett square
def kid(x, y, s, col, a=1, z=14):
    ax.add_patch(patches.Circle((x, y - 46 * s), 22 * s, fc="#f3c9a0", ec=BLACK, lw=2, alpha=a, zorder=z))
    ax.add_patch(patches.FancyBboxPatch((x - 26 * s, y - 20 * s), 52 * s, 60 * s, boxstyle="round,pad=0,rounding_size=10", fc=col, ec=BLACK, lw=2, alpha=a, zorder=z))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    # parents
    kp = ap(t, ID["s1"]["t0"], .5)
    kid(170, 330, 2.2, "#a5d8ff", kp); ptxt(170, 475, "Dad  Aa", 40, BLUE, kp)
    kid(170, 680, 2.2, "#ffc9c9", kp); ptxt(170, 825, "Mum  Aa", 40, RED, kp)
    # Punnett grid
    gx, gy, S = 520, 270, 250
    kg = ap(t, ID["cross"]["t0"], .5)
    if kg > 0:
        # gametes
        for i, g in enumerate("Aa"):
            ptxt(gx + S * (i + .5), gy - 60, g, 60, BLUE, kg)
            ptxt(gx - 60, gy + S * (i + .5), g, 60, RED, kg)
        ax.annotate("", xy=(gx - 10, gy - 60), xytext=(260, 300), arrowprops=dict(arrowstyle="-|>", lw=3, color=BLUE, alpha=kg), zorder=6)
        ax.annotate("", xy=(gx - 100, gy + S), xytext=(260, 650), arrowprops=dict(arrowstyle="-|>", lw=3, color=RED, alpha=kg), zorder=6)
    ks = ap(t, ID["s2"]["t0"], .4)
    cells = [("AA", "normal", "#e6f6ec", GREEN), ("Aa", "carrier", "#fff3bf", ORANGE),
             ("Aa", "carrier", "#fff3bf", ORANGE), ("aa", "affected", "#ffe3e3", RED)]
    if ks > 0:
        for j, (g, lab, fc, ec) in enumerate(cells):
            r, c = divmod(j, 2)
            kc = back((t - ID["s2"]["t0"] - .35 * j) / .45)
            if kc <= 0: continue
            x, y = gx + c * S, gy + r * S
            hl = ap(t, ID["pic"]["t0"], .4)
            fade = 1 - .6 * hl if g != "aa" else 1
            ax.add_patch(patches.Rectangle((x, y), S, S, fc=fc, ec=BLACK, lw=3, alpha=min(1, kc) * fade, zorder=8))
            ptxt(x + S / 2, y + 52, g, 50 * max(.3, min(1.1, kc)), ec, min(1, kc) * fade, z=9)
            kid(x + S / 2, y + 165, 1.0, fc if g != "aa" else "#ff8787", min(1, kc) * fade, z=9)
            ptxt(x + S / 2, y + S - 26, lab, 30, ec, min(1, kc) * fade, z=9, font="K")
        if ap(t, ID["pic"]["t0"], .4) > 0:
            ax.add_patch(patches.Rectangle((gx + S, gy + S), S, S, fc="none", ec=RED, lw=8, alpha=ap(t, ID["pic"]["t0"], .4), zorder=10))
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((1050, 400), 310, 220, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=4, alpha=min(1, kb), zorder=20))
        ptxt(1205, 460, "1 of 4", 52 * max(.3, min(1.1, kb)), RED, min(1, kb), z=21)
        ptxt(1205, 550, "= 25%", 60 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=21)
    hook_card(t, [("Both parents are healthy.", BLACK), ("Can their child", BLACK), ("have thalassemia?", RED)], "PYQ #12")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("pop", ID["cross"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["pic"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
