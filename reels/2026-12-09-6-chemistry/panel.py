# ------------------------------------------------------------------ panel: radiator water freezes into ice at -6 °C; glycol molecules break up the ice; 4 kg x 3.23 mol/kg -> 12.9 mol -> 800 g
TX0, TY0, TX1, TY1 = 60, 170, 600, 900       # radiator tank
WATERC = "#3d8bfd"; ICEC = "#9fd3f5"; GLYC = PURPLE
_rng = np.random.default_rng(7)
NM = 42
LIQ = np.c_[_rng.uniform(TX0 + 40, TX1 - 40, NM), _rng.uniform(TY0 + 80, TY1 - 40, NM)]
PH = _rng.uniform(0, 2 * math.pi, (NM, 2))
_ice = []
for r in range(7):
    for c in range(6):
        _ice.append((TX0 + 75 + c * 80 + (40 if r % 2 else 0), TY0 + 130 + r * 90))
ICE = np.array(_ice[:NM], dtype=float)
NG = 10
GL = np.c_[_rng.uniform(TX0 + 60, TX1 - 60, NG), _rng.uniform(TY0 + 100, TY1 - 60, NG)]
GPH = _rng.uniform(0, 2 * math.pi, NG)


def temp_of(t):
    return 4 - 10 * ap(t, 2.6, max(1.5, ID["dt"]["t0"] + .8 - 2.6))


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    T = temp_of(t)
    ice = ap(t, 3.2, 2.0) * (1 - ap(t, ID["why1"]["t0"] + .6, 1.5))
    kgl = ap(t, ID["why1"]["t0"], .8)
    # tank
    ax.add_patch(patches.FancyBboxPatch((TX0, TY0), TX1 - TX0, TY1 - TY0, boxstyle="round,pad=0,rounding_size=30",
                                        fc="#eaf4fd", ec="#4a5560", lw=5, zorder=2))
    ptxt((TX0 + TX1) / 2, TY0 - 40, "car radiator: 4 kg water", 38, BLACK, 1, font="K", z=5)
    for x in range(TX0 + 60, TX1 - 40, 70):   # radiator fins
        ax.plot([x, x], [TY0 + 20, TY0 + 60], color="#9aa4ad", lw=4, zorder=3)
    # water molecules: liquid jiggle <-> ice lattice
    for i in range(NM):
        lx = LIQ[i, 0] + 18 * math.sin(t * 2.2 + PH[i, 0]); ly = LIQ[i, 1] + 18 * math.cos(t * 1.9 + PH[i, 1])
        x = lx + (ICE[i, 0] - lx) * ice; y = ly + (ICE[i, 1] - ly) * ice
        ax.add_patch(patches.Circle((x, y), 17, fc=WATERC if ice < .5 else ICEC, ec="#1d4f91", lw=2, zorder=6))
    if ice > .05:   # ice bonds
        for i in range(NM):
            for j in range(i + 1, NM):
                if np.hypot(*(ICE[i] - ICE[j])) < 95:
                    ax.plot([ICE[i, 0], ICE[j, 0]], [ICE[i, 1], ICE[j, 1]], color="#5aa9d6", lw=2, alpha=ice ** 2,
                            zorder=5)
        ptxt(30, 965, "ice: it expands and cracks!", 36, RED, ap(ice, .6, .3), z=9, ha="left")
        if ice > .7:
            ax.plot([TX1 - 5, TX1 - 40, TX1 - 15, TX1 - 55], [TY0 + 250, TY0 + 300, TY0 + 340, TY0 + 400],
                    color=RED, lw=4, alpha=min(1, (ice - .7) / .3), zorder=8)
    # glycol molecules
    if kgl > .01:
        for i in range(NG):
            drop = 1 - ap(t, ID["why1"]["t0"] + .1 * i, .8)
            x = GL[i, 0] + 25 * math.sin(t * 1.6 + GPH[i]); y = GL[i, 1] + 25 * math.cos(t * 1.3 + GPH[i]) - 700 * drop
            if y < TY0 - 60: continue
            ang = t * 1.5 + GPH[i]
            dx, dy = 22 * math.cos(ang), 22 * math.sin(ang)
            ax.plot([x - dx, x + dx], [y - dy, y + dy], color=GLYC, lw=6, alpha=kgl, zorder=7)
            for s in (-1, 1):
                ax.add_patch(patches.Circle((x + s * dx, y + s * dy), 13, fc=GLYC, ec="white", lw=2, alpha=kgl, zorder=7))
        ptxt(30, 965, "glycol gets in the way: no ice", 36, GLYC, ha="left", a=
             ap(t, ID["why1"]["t0"] + 1.4, .4) * (1 - ice), z=9)
    # thermometer
    ax.add_patch(patches.FancyBboxPatch((672, 200), 46, 560, boxstyle="round,pad=0,rounding_size=23", fc="white",
                                        ec=BLACK, lw=3, zorder=10))
    ax.add_patch(patches.Circle((695, 800), 42, fc=BLUE if T < 0 else RED, ec=BLACK, lw=3, zorder=11))
    hgt = 40 + (T + 10) / 16 * 480
    ax.add_patch(patches.Rectangle((684, 760 - hgt), 22, hgt + 10, fc=BLUE if T < 0 else RED, ec="none", zorder=12))
    y0c = 760 - (40 + 10 / 16 * 480)
    ax.plot([660, 730], [y0c, y0c], color=BLACK, lw=2, zorder=13)
    ptxt(750, y0c, "0 °C", 30, BLACK, 1, font="K", ha="left", z=13)
    ptxt(695, 900, f"{T:+.0f} °C", 46, BLUE if T < 0 else RED, 1, z=13)
    # right column: the numbers
    k1 = scene_k(t, ID["s1"]["t0"], ID["s2"]["t0"])
    if k1 > .01:
        ax.add_patch(patches.FancyBboxPatch((860, 240), 470, 300, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=RED, lw=4, alpha=k1, zorder=20))
        ptxt(1095, 300, "freezing point must drop", 34, MUT, k1, font="K", z=21)
        ptxt(1095, 400, "0 °C  to  -6 °C", 50, BLACK, k1, z=21)
        ptxt(1095, 480, "ΔTf = 6 K", 50, RED, k1 * ap(t, ID["dt"]["t0"], .4), z=21)
    k2 = ap(t, ID["s2"]["t0"], .5)
    if k2 > .01:
        for j in range(4):
            kj = ap(t, ID["pic"]["t0"] + .25 * j, .4) if j else k2
            x = 880 + 115 * j
            ax.add_patch(patches.FancyBboxPatch((x, 230), 95, 150, boxstyle="round,pad=0,rounding_size=14",
                                                fc="#d6ebfc", ec="#1d4f91", lw=3, alpha=kj, zorder=20))
            ptxt(x + 47, 275, "1 kg", 34, "#1d4f91", kj, z=21)
            ptxt(x + 47, 335, "3.23", 38, BLUE, kj * ap(t, ID["mol"]["t0"], .4), z=21)
        ptxt(1100, 425, "mol of glycol per kg", 36, MUT, k2 * ap(t, ID["mol"]["t0"], .4), font="K", z=21)
    k3 = ap(t, ID["s3"]["t0"], .5)
    if k3 > .01:
        ax.add_patch(patches.FancyBboxPatch((860, 480), 470, 300, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GLYC, lw=4, alpha=k3, zorder=20))
        ptxt(1095, 530, "glycol to pour in", 34, MUT, k3, font="K", z=21)
        nm = 12.9 * ap(t, ID["n"]["t0"], 1.0)
        ptxt(1095, 610, f"{nm:.1f} mol", 50, ORANGE, k3, z=21)
        gm = 800 * ap(t, ID["g"]["t0"], 1.2)
        ptxt(1095, 710, f"{gm:.0f} g", 66, RED, k3 * ap(t, ID["g"]["t0"], .3), z=21)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((860, 820), 470, 100, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1095, 870, "(a) 804.32 g", 50 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("-6 °C tonight.", BLACK), ("Your car radiator", BLACK), ("holds 4 kg water.", BLACK),
                  ("How much glycol?", RED)], "PYQ #30 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.2, 0), ("pop", ID["dt"]["t0"], 0), ("whoosh", ID["why1"]["t0"], 0),
            ("pop", ID["mol"]["t0"], 0), ("pop", ID["g"]["t0"], 0), ("pop", ID["tot"]["t0"], 0)]
