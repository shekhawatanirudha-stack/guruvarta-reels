
# ------------------------------------------------------------------ panel: identical vs distinct balls, then Pascal row 21 bars
from math import comb as _C
VALS = [_C(21, r) for r in range(22)]
VMAX = max(VALS)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t2 = ID["s2"]["t0"]
    if t < t2 + .3:
        k0 = 1 - ap(t, t2, .3)
        # 10 identical red balls and 21 distinct numbered balls
        ptxt(330, 120, "10 identical", 42, RED, k0)
        for i in range(10):
            ax.add_patch(patches.Circle((150 + (i % 5) * 80, 220 + (i // 5) * 80), 32, fc=RED, ec="#7a1d16", lw=2, alpha=k0, zorder=8))
        ptxt(980, 120, "21 distinct", 42, BLUE, k0)
        for i in range(21):
            x, y = 700 + (i % 7) * 85, 220 + (i // 7) * 85
            ax.add_patch(patches.Circle((x, y), 34, fc="#dbe9ff", ec=BLUE, lw=2, alpha=k0, zorder=8))
            ptxt(x, y, str(i + 1), 28, BLUE, k0, z=9, font="K")
        # cycle r = number of distinct ones picked
        t1 = ID["sum"]["t0"]
        if t > ID["s1"]["t0"]:
            r = int(((t - ID["s1"]["t0"]) * 2.2) % 11)
            ax.add_patch(patches.FancyBboxPatch((140, 520), 1120, 380, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=3, alpha=k0, zorder=10))
            ptxt(700, 570, f"pick {r} distinct  +  {10 - r} identical", 44, GREEN, k0, z=11)
            for j in range(10):
                x = 210 + j * 108
                if j < r:
                    ax.add_patch(patches.Circle((x, 700), 36, fc="#dbe9ff", ec=BLUE, lw=3, alpha=k0, zorder=11))
                    ptxt(x, 700, "?", 34, BLUE, k0, z=12)
                else:
                    ax.add_patch(patches.Circle((x, 700), 36, fc=RED, ec="#7a1d16", lw=3, alpha=k0, zorder=11))
            ptxt(700, 830, f"ways = ²¹C{r}" if r < 10 else "ways = ²¹C10", 46, BLUE, k0, z=11)
    else:
        # Pascal row 21 as bars, left half (r = 0..10) vs right half
        k = ap(t, t2 + .3, .8)
        x0, base, W = 110, 860, 48
        kh = ap(t, ID["half"]["t0"], .5)
        for r, v in enumerate(VALS):
            h = 560 * v / VMAX * min(1, max(0, k * 1.6 - r / 22 * .6))
            col = GREEN if r <= 10 else PURPLE
            a = .3 + .5 * (kh if r <= 10 else kh * .6)
            ax.add_patch(patches.Rectangle((x0 + r * (W + 6), base - h), W, h, fc=col, alpha=a, ec=col, lw=2, zorder=8))
        ax.plot([x0 - 10, x0 + 22 * (W + 6)], [base, base], color=BLACK, lw=3, zorder=9)
        ax.plot([x0 + 11 * (W + 6) - 3] * 2, [240, base + 20], color=RED, lw=3, ls="--", alpha=kh, zorder=9)
        ptxt(x0 + 5.5 * (W + 6), 210, "r = 0 to 10", 40, GREEN, kh)
        ptxt(x0 + 16.5 * (W + 6), 210, "r = 11 to 21", 40, PURPLE, kh)
        ptxt(x0 + 5.5 * (W + 6), 900, "our sum", 36, GREEN, kh)
        ptxt(x0 + 16.5 * (W + 6), 900, "mirror copy", 36, PURPLE, kh)
        kr = ap(t, ID["row"]["t0"], .4)
        ptxt(700, 120, "whole row = 2²¹", 46, INKB, kr)
        kb = back((t - ID["tot"]["t0"]) / .45)
        if kb > 0:
            ax.add_patch(patches.FancyBboxPatch((130, 290), 400, 120, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=4, alpha=min(1, kb), zorder=20))
            ptxt(330, 350, "half = 2²⁰", 54 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=21)
    hook_card(t, [("10 identical + 21 distinct.", BLACK), ("Choose any 10.", BLACK), ("How many ways?", RED)], "PYQ #11")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["half"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
