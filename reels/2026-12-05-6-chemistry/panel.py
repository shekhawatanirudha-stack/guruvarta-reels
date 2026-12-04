
# ------------------------------------------------------------------ panel: electrolysis cell, Ca2+ ions grabbing 2 e-
import random as _r
_r.seed(7)
IONS = [(_r.uniform(560, 1000), _r.uniform(420, 860), _r.uniform(0, 6.28)) for _ in range(10)]


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    # beaker with molten salt
    ax.add_patch(patches.Rectangle((300, 380), 800, 520, fc="#ffe2c2", ec="none", zorder=2))
    ax.plot([300, 300, 1100, 1100], [300, 900, 900, 300], color=BLACK, lw=4, zorder=6)
    ptxt(700, 940, "molten CaCl₂", 40, ORANGE, 1, font="C")
    # electrodes
    ax.add_patch(patches.Rectangle((380, 220), 50, 560, fc="#8a8f96", ec=BLACK, lw=3, zorder=5))
    ax.add_patch(patches.Rectangle((970, 220), 50, 560, fc="#8a8f96", ec=BLACK, lw=3, zorder=5))
    ptxt(405, 840, "cathode (-)", 36, BLUE, 1, z=12)
    ptxt(995, 840, "anode (+)", 36, RED, 1, z=12)
    ax.plot([405, 405, 995, 995], [220, 90, 90, 220], color=BLACK, lw=3, zorder=4)
    ax.add_patch(patches.Rectangle((610, 60), 180, 60, fc="#ffd43b", ec=BLACK, lw=3, zorder=12))
    ptxt(700, 90, "battery", 26, BLACK, 1, z=13, font="K")
    t0 = ID["eq"]["t0"]
    # electrons flowing along wire toward cathode
    if t > t0:
        for i in range(6):
            p = ((t - t0) * .35 + i / 6) % 1
            L = [(995, 220), (995, 90), (405, 90), (405, 220)]
            seg = p * 3; j = min(2, int(seg)); f = seg - j
            x = L[j][0] + (L[j + 1][0] - L[j][0]) * f; y = L[j][1] + (L[j + 1][1] - L[j][1]) * f
            ax.add_patch(patches.Circle((x, y), 13, fc=RED, ec="none", zorder=9))
    # ions drifting to cathode and turning into Ca atoms
    tm = ID["s2"]["t0"]
    done = 0
    for i, (x, y, ph) in enumerate(IONS):
        ki = ap(t, tm + .35 * i, 1.3)
        xx = x + (450 - x) * ki + 10 * np.sin(2 * t + ph) * (1 - ki)
        yy = y + (300 + 48 * i - y) * ki
        if ki < 1:
            ax.add_patch(patches.Circle((xx, yy), 40, fc="#dbe9ff", ec=BLUE, lw=3, zorder=10))
            ptxt(xx, yy, "Ca²⁺", 32, BLUE, 1, z=11)
            if ki > .6:
                for s in (-1, 1):
                    ax.add_patch(patches.Circle((xx - 52, yy + 24 * s), 11, fc=RED, ec="none", zorder=11))
        else:
            done += 1
            ax.add_patch(patches.Circle((xx, yy), 22, fc="#c9c2a8", ec=GREEN, lw=3, zorder=10))
    # counters
    ax.add_patch(patches.FancyBboxPatch((1130, 330), 250, 300, boxstyle="round,pad=0,rounding_size=18", fc="white", ec=GREEN, lw=3, zorder=30))
    ptxt(1255, 370, "Ca atoms", 34, GREEN, 1, z=31)
    ptxt(1255, 430, f"{done}", 60, GREEN, 1, z=31)
    ptxt(1255, 510, "electrons", 34, RED, 1, z=31)
    ptxt(1255, 570, f"{2 * done}", 60, RED, 1, z=31)
    kp = ap(t, ID["el"]["t0"], .5)
    if kp > 0:
        ptxt(700, 330, "1 Ca  needs  2 e⁻", 38, PURPLE, kp)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((490, 560), 460, 140, boxstyle="round,pad=0,rounding_size=20", fc="white", ec=GREEN, lw=4, alpha=min(1, kb), zorder=40))
        ptxt(720, 605, "0.5 mol Ca", 34, INKB, min(1, kb), z=41, font="K")
        ptxt(720, 665, "1 mol e⁻  =  1 F", 40 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=41)
    hook_card(t, [("20 g of calcium.", BLACK), ("How many Faradays?", BLACK), ("Most students say 2.", RED)], "PYQ #7")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", ID["s2"]["t0"], 0), ("pop", ID["el"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
