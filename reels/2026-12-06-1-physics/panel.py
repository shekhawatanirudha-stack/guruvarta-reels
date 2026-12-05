# ------------------------------------------------------------------ panel: two bulbs in series on 440 V, one fuses
YEL = "#ffd23f"
WY, BY = 470, 900          # top wire (bulbs) and bottom wire (supply)
XL, XR = 200, 1100
BX = {25: 420, 100: 880}


def perim_pt(u):
    """point at fraction u along the loop (clockwise from top-left)."""
    w, h = XR - XL, BY - WY; L = 2 * (w + h); d = (u % 1) * L
    if d < w: return XL + d, WY
    d -= w
    if d < h: return XR, WY + d
    d -= h
    if d < w: return XR - d, BY
    d -= w
    return XL, BY - d


def bulb(x, glow, broken, kfl):
    cy = 330
    if glow > 0:
        for r, a in ((210, .10), (160, .16), (120, .25)):
            ax.add_patch(patches.Circle((x, cy), r * (0.6 + 0.4 * glow), fc=YEL, ec="none", alpha=a * glow, zorder=6))
    fc = "#fff3b0" if glow > .05 else "#eef3f7"
    ax.add_patch(patches.Circle((x, cy), 92, fc=fc, ec=BLACK, lw=4, zorder=8))
    ax.add_patch(patches.Rectangle((x - 42, 405), 84, WY - 405, fc="#9aa3ab", ec=BLACK, lw=3, zorder=8))
    for yy in (420, 440):
        ax.plot([x - 42, x + 42], [yy, yy + 8], color=BLACK, lw=2, zorder=9)
    # filament
    fx = np.linspace(x - 40, x + 40, 60); fy = cy + 10 + 14 * np.sin((fx - x) / 80 * 6 * math.pi)
    col = ORANGE if glow > .05 else MUT
    if broken:
        ax.plot(fx[:24], fy[:24], color=MUT, lw=3, zorder=9); ax.plot(fx[36:], fy[36:], color=MUT, lw=3, zorder=9)
        ax.plot([x - 20, x + 5, x - 5, x + 25], [cy - 60, cy - 20, cy + 5, cy + 50], color=BLACK, lw=2.5, zorder=10)
    else:
        ax.plot(fx, fy, color=col, lw=3 + 2 * glow, zorder=9)
    ax.plot([x - 40, x - 40], [cy + 10, 405], color=BLACK, lw=2, zorder=9)
    ax.plot([x + 40, x + 40], [cy + 10, 405], color=BLACK, lw=2, zorder=9)
    if kfl > 0:
        for i in range(10):
            an = i * math.pi / 5
            ax.plot([x + 110 * math.cos(an), x + (110 + 90 * kfl) * math.cos(an)],
                    [cy + 110 * math.sin(an), cy + (110 + 90 * kfl) * math.sin(an)], color=RED, lw=5, alpha=1 - kfl * .6, zorder=12)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    on_t = ID["s2"]["t0"]; pop_t = ID["pic"]["t1"] - .2
    on = ap(t, on_t, .5) if t < pop_t else 0
    broken = t >= pop_t
    # wires
    ax.plot([XL, XR, XR, XL, XL], [WY, WY, BY, BY, WY], color=BLACK, lw=5, solid_joinstyle="round", zorder=4)
    # battery in the bottom wire
    bx = 930
    ax.add_patch(patches.Rectangle((bx - 40, BY - 50), 80, 100, fc="#fffdf7", ec="none", zorder=5))
    ax.plot([bx - 22, bx - 22], [BY - 50, BY + 50], color=BLACK, lw=6, zorder=6)
    ax.plot([bx + 22, bx + 22], [BY - 28, BY + 28], color=BLACK, lw=10, zorder=6)
    ptxt(bx, BY + 85, "440 V supply", 42, INKB, 1, z=7)
    # moving charges while current flows
    if on > 0:
        for i in range(16):
            px_, py_ = perim_pt(i / 16 + (t - on_t) * .12)
            if abs(px_ - BX[25]) < 50 and py_ == WY or abs(px_ - BX[100]) < 50 and py_ == WY: continue
            ax.add_patch(patches.Circle((px_, py_), 9, fc=TEAL, ec="none", alpha=on, zorder=7))
    # bulbs
    flick = 0.85 + 0.15 * math.sin(t * 40)
    g25 = on * flick if not broken else 0
    g100 = on * .28 if not broken else 0
    kfl = ap(t, pop_t, .35) if pop_t <= t < pop_t + .6 else 0
    if pop_t <= t < pop_t + .15:
        ax.add_patch(patches.Circle((BX[25], 330), 260, fc="white", alpha=.8, zorder=11))
    bulb(BX[25], g25, broken, kfl)
    bulb(BX[100], g100, False, 0)
    ptxt(BX[25], 545, "25 W", 46, BLACK, 1)
    ptxt(BX[100], 545, "100 W", 46, BLACK, 1)
    ka = ap(t, ID["r25"]["t0"], .4); kb = ap(t, ID["r100"]["t0"], .4)
    ptxt(BX[25], 605, "R = 1936 Ω", 42, RED, ka, font="K")
    ptxt(BX[100], 605, "R = 484 Ω", 42, BLUE, kb, font="K")
    if t < on_t:  # "which one?" teaser: a question mark hops between the bulbs
        ph = (t * 1.1) % 2; side = BX[25] if ph < 1 else BX[100]; f = ph % 1
        hop = 40 * math.sin(f * math.pi)
        ax.add_patch(patches.Circle((side, 330), 135, fc="none", ec=RED, lw=4, ls="--", alpha=.7, zorder=11))
        ptxt(side, 150 - hop, "?", 90, RED, 1)
        ptxt(700, 680, "Which one blows?", 50, RED, .9 * ap(t, 1.2, .4))
    if t >= on_t and not broken:
        kp = ap(t, ID["pic"]["t0"], .4)
        ptxt(BX[25], 150, "64 W !", 50, RED, kp)
        ptxt(BX[100], 150, "16 W, dim", 40, BLUE, kp, font="K")
    if broken:
        kb2 = ap(t, pop_t + .2, .4)
        ptxt(BX[25], 150, "FUSED", 58, RED, kb2)
        ptxt(BX[100], 150, "safe, but no current", 38, BLUE, kb2, font="K")
    # voltage bar: 440 V split 4 : 1, with the 220 V limit
    ks = ap(t, ID["split"]["t0"], .5) * (1 - ap(t, ID["tot"]["t0"] - .3, .3))
    if ks > 0.01:
        x0, x1, yb = 260, 1040, 720
        kx = ap(t, ID["split"]["t0"], .5); xm = x0 + (x1 - x0) * .8 * kx + (x1 - x0) * .5 * (1 - kx)
        ax.add_patch(patches.Rectangle((x0, yb), xm - x0, 60, fc="#f6c9c4", ec=RED, lw=3, alpha=ks, zorder=10))
        ax.add_patch(patches.Rectangle((xm, yb), x1 - xm, 60, fc="#dbe9ff", ec=BLUE, lw=3, alpha=ks, zorder=10))
        kv = ap(t, ID["v25"]["t0"], .4) * ks; kw = ap(t, ID["v100"]["t0"], .4) * ks
        ptxt(x0 + (x1 - x0) * .25, yb + 31, "352 V", 40, RED, kv, z=12)
        ptxt((xm + x1) / 2, yb + 31, "88 V", 36, BLUE, kw, z=12)
        xl = x0 + (x1 - x0) * .5
        kl = ap(t, ID["v25"]["t0"] + .3, .4) * ks
        if kl > 0:
            ax.plot([xl, xl], [yb - 30, yb + 95], color=BLACK, lw=3, ls="--", alpha=kl, zorder=13)
            ptxt(xl, yb + 125, "220 V limit", 36, BLACK, kl, font="K", z=13)
    kt = back((t - ID["tot"]["t0"]) / .45)
    if kt > 0:
        ax.add_patch(patches.FancyBboxPatch((300, 700), 800, 90, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=3, alpha=min(1, kt), zorder=30))
        ptxt(700, 745, "only the 25 W bulb fuses", 48 * max(.3, min(1.1, kt)), GREEN, min(1, kt), z=31)
    hook_card(t, [("25 W and 100 W bulbs", BLACK), ("in series on 440 V.", BLACK), ("Which one blows?", RED)],
              "PYQ #13 of 100", t_end=1.0)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["split"]["t0"], 0),
            ("pop", ID["pic"]["t1"] - .2, 0)]
