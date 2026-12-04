
# ------------------------------------------------------------------ 3D panel
from mol3d import thf, me_oxetane, ethyl_oxirane, dimethyl_oxirane, rot, draw as mdraw, nz

M_THF = thf(); M_OX2 = me_oxetane(1); M_OX3 = me_oxetane(2); M_EO = ethyl_oxirane()
M_22 = dimethyl_oxirane("22"); M_CIS = dimethyl_oxirane("cis"); M_TR = dimethyl_oxirane("trans")
ZV = np.array([0, 0, 1.0])


def plane_through(m, i_a, i_b_list, a=2.3, b=1.7):
    pa = m.p[i_a]; pb = np.mean([m.p[j] for j in i_b_list], axis=0)
    u = nz(pb - pa); mid = (pa + pb) / 2
    return [mid + a * u + b * ZV, mid + a * u - b * ZV, mid - a * u - b * ZV, mid - a * u + b * ZV]


PL_OX3 = plane_through(M_OX3, 0, [2], 2.0, 1.9)
PL_CIS = plane_through(M_CIS, 0, [1, 2], 1.9, 2.0)

rng0 = np.random.default_rng(11)
CLOUD = [np.array([rng0.uniform(-3.2, 3.2), rng0.uniform(-1.8, 1.8), rng0.uniform(-1.5, 1.5)]) for _ in M_THF.el]

TALLY = [(ID["r5"]["t1"], 1), (ID["ox2"]["t1"], 3), (ID["ox3"]["t1"], 4), (ID["ep1"]["t1"], 6),
         (ID["ep2"]["t1"], 7), (ID["ep3"]["t1"], 8), (ID["ep4"]["t1"], 10)]


def scene_k(t, t0, t1):
    return ap(t, t0, .45) * (1 - ap(t, t1 - .35, .35))


def ptxt(x, y, s, px, c, a=1, ha="center", font="Kb", z=90):
    if a <= .01: return
    ax.text(x, y, s, fontproperties=FP[font], fontsize=px * PX, color=c, alpha=a, ha=ha, va="center", zorder=z)


def mirror_line(k):
    ax.plot([700, 700], [190, 860], color=PURPLE, lw=3, ls=(0, (10, 8)), alpha=k, zorder=5)
    ptxt(700, 165, "mirror", 40, PURPLE, k, font="C")


def pair(t, mol, k, s=104, yaw0=0.0, overlap=0.0):
    R = rot(t * .9 + yaw0)
    mdraw(ax, mol, 370, 520, s, R, k, z0=20)
    xr = 1030 - 660 * overlap
    mdraw(ax, mol, xr, 520, s, R, k * (1 - .35 * overlap), flipx=True, z0=40)
    if overlap < .2: mirror_line(k * (1 - overlap * 5))


def tally(t):
    n, tc = 0, None
    for ti, v in TALLY:
        if t >= ti: n, tc = v, ti
    k = ap(t, ID["r5"]["t0"], .4)
    if k <= 0: return
    bump = 1 + .35 * (1 - ap(t, tc, .45)) if tc is not None else 1
    ax.add_patch(patches.FancyBboxPatch((1110, 34), 260, 92, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                        ec=GREEN, lw=3, alpha=k, zorder=95))
    ptxt(1175, 80, "count", 40, MUT, k, font="C", z=96)
    ptxt(1305, 80, f"{n}", 64 * bump, GREEN, k, z=96)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    ax.set_xlim(0, 1400); ax.set_ylim(1030, 0)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="#fffdf7", zorder=0))
    for xg in range(0, 1400, 50): ax.plot([xg, xg], [0, 1030], color="#eef0f4", lw=1, zorder=0)
    for yg in range(0, 1030, 50): ax.plot([0, 1400], [yg, yg], color="#eef0f4", lw=1, zorder=0)
    yaw = t * .9
    # S0: loose atoms -> ring
    t_m0 = ID["dou"]["t1"] + .1; t_end0 = ID["s2"]["t0"]
    if t < t_end0:
        k = 1 - ap(t, t_end0 - .35, .35)
        u = ease((t - t_m0) / 1.3) if t >= t_m0 else 0.0
        from mol3d import Mol
        mm = Mol(); mm.el = M_THF.el; mm.b = M_THF.b if u > .85 else []
        mm.p = [c + np.array([.3 * math.sin(t * 1.7 + i), .3 * math.cos(t * 1.3 + 2 * i), 0]) * (1 - u) + (q - c) * u
                for i, (c, q) in enumerate(zip(CLOUD, M_THF.p))]
        mdraw(ax, mm, 700, 540, 150, rot(yaw * u), k, z0=20)
        ptxt(50, 80, "C₄H₈O:  4 C  +  8 H  +  1 O", 50, BLACK, k * (1 - u), ha="left")
        ptxt(50, 80, "DoU = 1  →  the atoms close into ONE ring", 48, GREEN, k * u, ha="left")
        if u >= 1: ptxt(700, 960, "O stays inside the ring (cyclic ether)", 44, RED, ap(t, ID["why1"]["t0"], .4) * k, font="C")
    # S1: THF
    t0, t1 = ID["s2"]["t0"], ID["s3"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        mdraw(ax, M_THF, 700, 540, 165, rot(yaw), k)
        ptxt(50, 80, "5-atom ring", 48, BLACK, k, ha="left")
        ptxt(700, 960, "every C has two H  →  no C*  →  1 isomer", 46, GREEN, k * ap(t, ID["r5"]["t0"], .4))
    # S2: 2-methyloxetane mirror pair, with an overlap attempt
    t0, t1 = ID["s3"]["t0"], ID["ox3"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        ov = ap(t, ID["why2"]["t1"] + .3, .9) * (1 - ap(t, ID["why2"]["t1"] + 3.2, .9))
        pair(t, M_OX2, k, overlap=ov)
        ptxt(50, 80, "4-atom ring, CH₃ on C2", 48, BLACK, k, ha="left")
        if ov > .6:
            ptxt(700, 960, "slide one onto the other: CH₃ and H never match", 44, RED, k * ap(t, ID["why2"]["t1"] + 1.0, .4), font="C")
        else:
            ptxt(700, 960, "C* (red star)  →  mirror twins  →  2", 46, PURPLE, k * ap(t, ID["ox2"]["t0"], .4))
    # S3: 3-methyloxetane with mirror plane
    t0, t1 = ID["ox3"]["t0"], ID["s4"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        mdraw(ax, M_OX3, 700, 540, 165, rot(yaw), k, plane=PL_OX3 if t > t0 + .8 else None)
        ptxt(50, 80, "4-atom ring, CH₃ on C3", 48, BLACK, k, ha="left")
        ptxt(700, 960, "purple mirror plane cuts it in half  →  1", 46, PURPLE, k * ap(t, t0 + .9, .4))
    # S4: 2-ethyloxirane pair
    t0, t1 = ID["s4"]["t0"], ID["ep2"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        pair(t, M_EO, k, s=100)
        ptxt(50, 80, "3-atom ring, 2-ethyl", 48, BLACK, k, ha="left")
        ptxt(700, 960, "one C*  →  mirror twins  →  2", 46, BLUE, k * ap(t, ID["ep1"]["t0"], .4))
    # S5: 2,2-dimethyloxirane
    t0, t1 = ID["ep2"]["t0"], ID["ep3"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        mdraw(ax, M_22, 700, 540, 165, rot(yaw), k)
        ptxt(50, 80, "3-atom ring, 2,2-dimethyl", 48, BLACK, k, ha="left")
        ptxt(700, 960, "two identical CH₃ on one C  →  no C*  →  1", 46, BLUE, k * ap(t, t0 + .5, .4))
    # S6: cis-2,3-dimethyloxirane (meso)
    t0, t1 = ID["ep3"]["t0"], ID["ep4"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        mdraw(ax, M_CIS, 700, 540, 150, rot(yaw), k, plane=PL_CIS if t > t0 + 1.0 else None)
        ptxt(50, 80, "cis-2,3-dimethyl (same side)", 48, BLACK, k, ha="left")
        ptxt(700, 960, "2 C*, but a mirror plane inside  →  meso  →  1", 44, RED, k * ap(t, t0 + 1.1, .4))
    # S7: trans pair
    t0, t1 = ID["ep4"]["t0"], ID["tot"]["t0"]
    k = scene_k(t, t0, t1)
    if k > 0:
        pair(t, M_TR, k, s=108)
        ptxt(50, 80, "trans-2,3-dimethyl", 48, BLACK, k, ha="left")
        ptxt(700, 960, "no mirror plane  →  mirror twins  →  2", 46, BLUE, k * ap(t, t0 + .5, .4))
    # S8: all ten
    t0 = ID["tot"]["t0"]
    k = ap(t, t0, .4)
    if k > 0:
        lst = [(M_THF, 0), (M_OX2, 0), (M_OX2, 1), (M_OX3, 0), (M_EO, 0), (M_EO, 1), (M_22, 0), (M_CIS, 0), (M_TR, 0), (M_TR, 1)]
        for i, (mm, fl) in enumerate(lst):
            kk = back((t - t0 - .28 * i) / .4)
            if kk <= 0: continue
            cx = 150 + 275 * (i % 5); cy = 330 + 360 * (i // 5)
            mdraw(ax, mm, cx, cy, 47 * min(1.1, kk), rot(yaw + i), k * min(1, kk), flipx=bool(fl), z0=20 + i, star=False)
            ptxt(cx, cy + 135, f"{i + 1}", 44, GREEN, k * min(1, kk))
        ptxt(50, 80, "all cyclic ethers of C₄H₈O", 48, BLACK, k, ha="left")
        kb = back((t - ID["ans"]["t0"]) / .45)
        if kb > 0:
            ptxt(700, 960, "=  10 isomers", 70 * max(.3, min(1.15, kb)), GREEN, min(1, kb))
    tally(t)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=99))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    ev = [("whoosh", ID["dou"]["t1"] + .1, 0)] + [("pop", ti, 0) for ti, _ in TALLY]
    ev += [("pop", ID["tot"]["t0"] + .28 * i, 0) for i in range(10)]
    return ev
