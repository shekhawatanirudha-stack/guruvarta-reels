# ------------------------------------------------------------------ panel: a grass leaf in cross-section; bulliform cells on the upper side swell (blue) or go limp (orange) and the blade rolls up
LEAFD = "#2f7a2b"; MESO = "#8cc97a"; SUNY = "#ffc83a"
SKYD = "#fff4d8"


def leaf(cx, cy, Lh, th, curl, cellr, a=1, z=20, cellc=BLUE, n=101, labels=False):
    """cross-section along s in [-1, 1]; curl 0 = flat, 1 = rolled (edges up towards the upper side)"""
    if a <= .01: return
    th_max = 2.5 * curl
    R = Lh / th_max if th_max > 1e-3 else 1e9
    def pt(s, off):
        q = s * th_max
        if th_max <= 1e-3:
            x, y, nx, ny = cx + s * Lh, cy, 0.0, -1.0
        else:
            x, y = cx + R * math.sin(q), cy - R * (1 - math.cos(q))
            nx, ny = -math.sin(q), -math.cos(q)
        return x + nx * off, y + ny * off, nx, ny
    S = np.linspace(-1, 1, n)
    up = [pt(s, th / 2)[:2] for s in S]; lo = [pt(s, -th / 2)[:2] for s in S]
    ax.add_patch(patches.Polygon(up + lo[::-1], closed=True, fc=MESO, ec=LEAFD, lw=3, alpha=a, zorder=z))
    for s in (-.75, -.25, .25, .75):                       # vascular bundles
        x, y, _, _ = pt(s, 0)
        ax.add_patch(patches.Circle((x, y), th * .22, fc="#d9c27a", ec=LEAFD, lw=2, alpha=a, zorder=z + 1))
    for s in (-.5, 0, .5):                                 # bulliform cells, on the upper side
        x, y, nx, ny = pt(s, th / 2)
        for j in (-1, 0, 1):
            rr = cellr * (1.15 if j == 0 else .9)
            ox = j * cellr * .95
            px_, py_ = x + ox * (-ny), y + ox * nx
            ax.add_patch(patches.Ellipse((px_ - nx * rr * .25, py_ - ny * rr * .25), rr * 1.5, rr * .95,
                                         angle=math.degrees(math.atan2(ny, nx)),
                                         fc="#e8f4ff" if cellc == BLUE else "#ffe8cc", ec=cellc, lw=2.5, alpha=a,
                                         zorder=z + 2 + (j == 0)))
    return pt


def sun(x, y, r, a=1, z=10, t=0):
    if a <= .01: return
    for i in range(12):
        q = i * math.pi / 6 + t * .4
        ax.plot([x + 1.25 * r * math.cos(q), x + 1.6 * r * math.cos(q)], [y + 1.25 * r * math.sin(q), y + 1.6 * r * math.sin(q)],
                color=SUNY, lw=5, alpha=a, zorder=z, solid_capstyle="round")
    ax.add_patch(patches.Circle((x, y), r, fc=SUNY, ec="#e09a10", lw=3, alpha=a, zorder=z + .1))


def drop(x, y, a=1, z=40, s=1.0):
    if a <= .01: return
    ax.add_patch(patches.Polygon([(x, y - 22 * s), (x - 12 * s, y), (x + 12 * s, y)], closed=True, fc="#6fb3e8", ec="none",
                                 alpha=a, zorder=z))
    ax.add_patch(patches.Circle((x, y + 2 * s), 12 * s, fc="#6fb3e8", ec="none", alpha=a, zorder=z))


def arrow(x0, y0, x1, y1, c, a=1, z=40, lw=5):
    if a <= .01: return
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                arrowprops=dict(arrowstyle="-|>,head_length=1.0,head_width=.6", color=c, lw=lw, alpha=a))


def hook_pic(t):
    k = 1 - ap(t, 2.3, .4)
    if k <= .01: return
    kk = ap(t, 0.05, .35) * k
    ax.add_patch(patches.FancyBboxPatch((300, 560), 800, 300, boxstyle="round,pad=0,rounding_size=20", fc=SKYD,
                                        ec=BLACK, lw=2, alpha=kk, zorder=203))
    sun(1010, 640, 34, kk, z=204, t=t)
    c = .5 - .5 * math.cos(min(1, t / 1.6) * math.pi)
    leaf(640, 770, 230, 40, c, 16, kk, z=205, cellc=BLUE if c < .5 else ORANGE)
    ax.text(1000, 790, "why?", fontproperties=FP["Kb"], fontsize=50 * PX, color=RED, ha="center", va="center",
            alpha=kk, zorder=210)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    tf = ID["tf"]["t0"]
    # dry-day background warms up at Step 2
    kd = ap(t, t2, .8)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc=SKYD, ec="none", alpha=kd, zorder=1))
    sun(1150, 170, 60, ap(t, 2.6, .4) * (.35 + .65 * kd), z=5, t=t)
    # before Step 1 the blade gently rolls and opens (the puzzle); from Step 1 it lies flat; from 'tf' it rolls for good
    if t < t1:
        curl = .45 - .45 * math.cos((t - 2.4) * 1.6) if t > 2.4 else 0
        curl *= .5
    elif t < tf:
        curl = 0
    else:
        curl = ap(t, tf + .3, 2.4)
    cellr = 46 - 24 * (ap(t, tf, 1.2) if t >= tf else 0)
    cc = ORANGE if t >= tf + .4 else BLUE
    pt = leaf(650, 620, 480, 140, curl, cellr, 1, z=20, cellc=cc)
    kq = ap(t, 2.6, .4) * (1 - ap(t, t1, .3))
    ptxt(560, 150, "Dry day: the grass blade rolls up.", 44, BLACK, kq)
    ptxt(560, 220, "What does the rolling?", 48, RED, kq)
    k1 = ap(t, ID["bc"]["t0"], .4) * (1 - ap(t, tf, .4))
    if k1 > .01:
        ptxt(650, 330, "bulliform cells (upper side)", 44, BLUE, k1)
        for s in (-.5, 0, .5):
            x, y, _, _ = pt(s, 70 + 50)
            arrow(x, 375, x, y - 10, BLUE, k1)
        ptxt(650, 800, "lower side", 38, LEAFD, k1)
    # water leaves the cells
    kw = ap(t, tf, .3) * (1 - ap(t, tf + 3.0, .4))
    if kw > .01:
        for i, s in enumerate((-.5, 0, .5)):
            x, y, nx, ny = pt(s, 80)
            u = ((t - tf) * .9 + i * .3) % 1
            drop(x + 30, y - 40 - 160 * u, kw * (1 - u))
    k2 = ap(t, ID["tf"]["t0"] + .6, .4)
    if k2 > .01:
        ax.add_patch(patches.FancyBboxPatch((50, 50), 620, 140, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=ORANGE, lw=3, alpha=k2, zorder=45))
        ptxt(360, 92, "water out", 40, BLUE, k2, z=46)
        ptxt(360, 150, "cells go limp (flaccid)", 36, ORANGE, k2, z=46)
    kr = ap(t, ID["roll"]["t0"], .4)
    if kr > .01:
        ptxt(650, 880, "edges fold in: less surface to the dry air", 40, PURPLE, kr)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((200, 930), 1000, 85, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=60))
        ptxt(700, 972, "flaccid bulliform cells roll the leaf", 38 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=61)
    hook_card(t, [("Dry day: grass rolls up.", BLACK), ("Which cells do it?", RED)], "PYQ #48 of 100")
    hook_pic(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 2.6, 0), ("whoosh", ID["s1"]["t0"], 0), ("pop", ID["bc"]["t0"], 0),
            ("whoosh", ID["tf"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
