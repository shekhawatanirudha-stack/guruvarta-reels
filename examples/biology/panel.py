
# ------------------------------------------------------------------ biology panel: RBCs, chromosomes, gametes, Punnett square
GCOL = {"A": RED, "B": BLUE, "AB": ABP, "O": "#8a9099"}
AL = {"IA": ("$I^A$", RED), "IB": ("$I^B$", BLUE), "i": ("i", "#8a9099")}


def rbc(x, y, r, group, a=1.0, z=30, spin=0.0):
    if a <= .01: return
    ax.add_patch(patches.Ellipse((x, y), 2 * r, 1.7 * r, fc="#d9433a", ec="#8e1f19", lw=2.5, alpha=a, zorder=z))
    ax.add_patch(patches.Ellipse((x, y + r * .05), 1.1 * r, .85 * r, fc="#b8302a", ec="none", alpha=.6 * a, zorder=z + .1))
    ax.add_patch(patches.Ellipse((x - .35 * r, y - .35 * r), .5 * r, .25 * r, fc="white", ec="none", alpha=.25 * a, zorder=z + .2))
    n = 10
    for k in range(n):
        th = 2 * math.pi * k / n + spin
        px_, py_ = x + 1.08 * r * math.cos(th), y + .92 * r * math.sin(th)
        kind = None
        if group == "A": kind = "A"
        elif group == "B": kind = "B"
        elif group == "AB": kind = "A" if k % 2 == 0 else "B"
        if kind == "A":
            s = .17 * r
            ax.add_patch(patches.RegularPolygon((px_, py_), 3, radius=s, orientation=th + math.pi / 2, fc="#ffb703",
                                                ec="#8a5a00", lw=1.5, alpha=a, zorder=z + .3))
        elif kind == "B":
            ax.add_patch(patches.Circle((px_, py_), .13 * r, fc="#5ab0ff", ec="#174a7c", lw=1.5, alpha=a, zorder=z + .3))


def chrom(x, y, allele, a=1.0, h=230, z=40, dim=1.0):
    if a <= .01: return
    lab, col = AL[allele]
    ax.add_patch(patches.FancyBboxPatch((x - 30, y - h / 2), 60, h, boxstyle="round,pad=0,rounding_size=28",
                                        fc="#efe7d6", ec="#6b5a3e", lw=3, alpha=a, zorder=z))
    ax.add_patch(patches.Rectangle((x - 30, y - 30), 60, 60, fc=col, ec="none", alpha=a * dim, zorder=z + .1))
    ax.add_patch(patches.Ellipse((x, y - h / 2 + 45), 66, 14, fc="#6b5a3e", alpha=.5 * a, zorder=z + .1))
    ax.text(x, y + h / 2 + 40, lab, fontproperties=FP["Kb"], fontsize=56 * PX, color=col, alpha=a * max(.35, dim),
            va="center", ha="center", zorder=z + .2)


def cell(x, y, r, fc, ec, a=1.0, z=20):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y), r, fc=fc, ec=ec, lw=3, alpha=a, zorder=z))
    ax.add_patch(patches.Circle((x, y), r * .55, fc="none", ec=ec, lw=1.5, ls=(0, (4, 4)), alpha=.6 * a, zorder=z + .1))


def sperm(x, y, a, t, z=25):
    if a <= .01: return
    ax.add_patch(patches.Ellipse((x, y), 110, 82, fc="#dbe9ff", ec=BLUE, lw=3.5, alpha=a, zorder=z))
    xs = np.linspace(x + 54, x + 220, 36)
    ax.plot(xs, y + 14 * np.sin((xs - x) / 18 - t * 12), color=BLUE, lw=4, alpha=a, zorder=z)


def egg(x, y, a, z=25):
    if a <= .01: return
    ax.add_patch(patches.Circle((x, y), 78, fc="#ffe3ea", ec=RED, lw=3.5, alpha=a, zorder=z))
    ax.add_patch(patches.Circle((x, y), 92, fc="none", ec="#f3a6b6", lw=8, alpha=.6 * a, zorder=z))


def allele_tag(x, y, allele, a=1.0, z=60, px=62):
    if a <= .01: return
    lab, col = AL[allele]
    ax.text(x, y, lab, fontproperties=FP["Kb"], fontsize=px * PX, color=col, alpha=a, ha="center", va="center", zorder=z)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    spin = t * .6
    # S0: the parents' blood
    t1 = ID["s1"]["t0"] + .2
    k = scene_k(t, 0, t1)
    if k > 0:
        ptxt(60, 80, "Imagine their red blood cells", 50, BLACK, k, ha="left")
        rbc(400, 470, 150 * min(1, back(t / .6)), "A", k, spin=spin)
        rbc(1000, 470, 150 * min(1, back((t - .4) / .6)), "B", k, spin=-spin)
        ptxt(400, 690, "Mother: group A", 46, RED, k)
        ptxt(1000, 690, "Father: group B", 46, BLUE, k)
        ka = ap(t, S1[2]["t0"], .4) * k
        ax.add_patch(patches.RegularPolygon((300, 820), 3, radius=22, orientation=math.pi / 2, fc="#ffb703", ec="#8a5a00",
                                            lw=1.5, alpha=ka, zorder=40))
        ptxt(340, 820, "A antigen", 40, BLACK, ka, ha="left", font="K")
        ax.add_patch(patches.Circle((760, 820), 17, fc="#5ab0ff", ec="#174a7c", lw=1.5, alpha=ka, zorder=40))
        ptxt(795, 820, "B antigen", 40, BLACK, ka, ha="left", font="K")
        ptxt(700, 950, "group O cells carry NO antigen", 44, MUT, ap(t, S1[3]["t0"], .4) * k, font="C")
    # S1: genotypes as chromosome pairs
    t0, t1 = ID["s1"]["t0"], ID["s2"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        ptxt(60, 80, "Each parent has TWO alleles", 50, BLACK, k, ha="left")
        km = ap(t, ID["gm"]["t0"], .5) * k; kf = ap(t, ID["gf"]["t0"], .5) * k
        dim = 1 - .6 * ap(t, ID["why1"]["t0"], .6)
        cell(370, 470, 250, "#fff1f3", RED, km)
        chrom(300, 440, "IA", km); chrom(440, 440, "i", km, dim=dim)
        ptxt(370, 800, r"Mother  =  $I^A\,i$", 48, RED, km)
        cell(1030, 470, 250, "#eef5ff", BLUE, kf)
        chrom(960, 440, "IB", kf); chrom(1100, 440, "i", kf, dim=dim)
        ptxt(1030, 800, r"Father  =  $I^B\,i$", 48, BLUE, kf)
        ptxt(700, 940, "i is recessive: it hides behind A or B", 44, RED, ap(t, ID["why1"]["t0"], .4) * k, font="C")
    # S2: meiosis -> gametes
    t0, t1 = ID["s2"]["t0"], ID["s3"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        ptxt(60, 80, "Gametes: the pair splits, one allele each", 50, BLACK, k, ha="left")
        u = ease((t - t0 - .3) / 1.4)
        ym = 330; yf = 740
        if u < .98:
            cell(700 - 330, ym, 150 * (1 - .4 * u), "#fff1f3", RED, k * (1 - u))
            cell(700 + 330, ym, 150 * (1 - .4 * u), "#eef5ff", BLUE, k * (1 - u))
        for j, al in enumerate(("IA", "i")):
            x = 370 + (-170 + 340 * j) * u
            egg(x, ym, k * u); allele_tag(x, ym, al, k)
        for j, al in enumerate(("IB", "i")):
            x = 1030 + (-170 + 340 * j) * u
            sperm(x - 60, yf - 200 + 200 * u, k * u, t); allele_tag(x - 60, yf - 200 + 200 * u, al, k)
        ptxt(370, 480, "eggs", 42, RED, k * u, font="C")
        ptxt(1000, 870, "sperm", 42, BLUE, k * u, font="C")
        ptxt(700, 960, "50% chance each way", 46, PURPLE, ap(t, ID["gam"]["t1"], .4) * k)
    # S3: Punnett square
    t0, t1 = ID["s3"]["t0"], ID["tot"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        ptxt(60, 80, "Every egg meets every sperm", 50, BLACK, k, ha="left")
        gx, gy, cs = 540, 300, 290
        ax.add_patch(patches.Rectangle((gx, gy), 2 * cs, 2 * cs, fc="white", ec=BLACK, lw=3, alpha=k, zorder=10))
        ax.plot([gx + cs, gx + cs], [gy, gy + 2 * cs], color=BLACK, lw=3, alpha=k, zorder=11)
        ax.plot([gx, gx + 2 * cs], [gy + cs, gy + cs], color=BLACK, lw=3, alpha=k, zorder=11)
        hs = ap(t, t0 + .2, .7)
        for j, al in enumerate(("IB", "i")):
            x = gx + cs * (j + .5); sperm(x - 60, gy - 100, k * hs, t); allele_tag(x - 60, gy - 100, al, k * hs)
        for j, al in enumerate(("IA", "i")):
            y = gy + cs * (j + .5); egg(gx - 130, y, k * hs); allele_tag(gx - 130, y, al, k * hs)
        combos = [((0, 0), "$I^AI^B$", "AB"), ((1, 0), r"$I^B\,i$", "B"), ((0, 1), r"$I^A\,i$", "A"), ((1, 1), "i i", "O")]
        hl = ap(t, ID["one"]["t0"], .5)
        for n, ((cxi, ryi), lab, grp) in enumerate(combos):
            kk = back((t - ID["s3"]["t1"] - .3 - .55 * n) / .45)
            if kk <= 0: continue
            cx_ = gx + cs * (cxi + .5); cy_ = gy + cs * (ryi + .5)
            fade = (1 - .6 * hl) if grp != "O" else 1
            if grp == "O" and hl > 0:
                ax.add_patch(patches.Rectangle((cx_ - cs / 2 + 6, cy_ - cs / 2 + 6), cs - 12, cs - 12, fc="#e6f6ec",
                                               ec=GREEN, lw=6 * hl, alpha=k * hl, zorder=12))
            rbc(cx_, cy_ - 35, 62 * min(1.1, kk), grp, k * fade * min(1, kk), z=30, spin=spin)
            ptxt(cx_, cy_ + 85, f"{lab} = {grp}", 38, GCOL[grp], k * fade * min(1, kk))
        ptxt(1260, 560, "1 of 4", 56, GREEN, k * hl)
    # S4: answer
    t0 = ID["tot"]["t0"]
    k = ap(t, t0, .4)
    if k > 0:
        ptxt(60, 80, "Chance of a group O child", 50, BLACK, k, ha="left")
        for n, grp in enumerate(("A", "B", "AB", "O")):
            x = 250 + 300 * n
            on = grp == "O"
            rbc(x, 380, 95, grp, k * (1 if on else .45), spin=spin)
            ptxt(x, 520, grp, 52, GCOL[grp], k * (1 if on else .5))
            ptxt(x, 590, "25%", 40, GCOL[grp], k * ap(t, ID["bonus"]["t0"], .4) * (0 if on else 1))
        kb = back((t - ID["ans"]["t0"]) / .45)
        if kb > 0:
            ptxt(250 + 900, 600, "25%", 80 * max(.3, min(1.15, kb)), GREEN, min(1, kb))
        ptxt(700, 800, "1/2  (i from mother)   ×   1/2  (i from father)", 44, PURPLE, k)
        ptxt(700, 950, "all four groups possible, 25% each", 46, GREEN, ap(t, ID["bonus"]["t0"], .4) * k, font="C")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=99))
    ax = BASE
    return vis


def mini_draw(t, k):
    ax.set_xlim(-160, 160); ax.set_ylim(200, -200)
    for n, grp in enumerate(("A", "B", "AB", "O")):
        rbc(-70 + 140 * (n % 2), -80 + 160 * (n // 2), 55 * k, grp, k, spin=t * .8)


def extra_events():
    ev = [("pop", ID["s3"]["t1"] + .3 + .55 * n, 0) for n in range(4)]
    ev += [("whoosh", ID["s2"]["t0"] + .3, 0), ("pop", ID["one"]["t0"], 0)]
    return ev
