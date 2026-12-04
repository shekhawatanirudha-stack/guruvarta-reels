# ------------------------------------------------------------------ figure
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
BASE = fig.add_axes([0, 0, 1, 1])
PB = (50, 120, 980, 720)   # panel box on screen: x, y, w, h
PANEL = fig.add_axes([PB[0] / W, 1 - (PB[1] + PB[3]) / H, PB[2] / W, PB[3] / H])
MINI = fig.add_axes([860 / W, 1 - 1250 / H, 200 / W, 250 / H]); MINI.set_visible(False)
TOP = fig.add_axes([0, 0, 1, 1]); TOP.patch.set_alpha(0)
ax = BASE


def txt(x, y, s, px, c, a=1, ha="left", va="baseline", font="K", z=10, wipe=None, rot=0):
    if a <= 0.01: return None
    tt = ax.text(x, y, s, fontproperties=FP[font], fontsize=px * PX, color=c, alpha=a, ha=ha, va=va,
                 zorder=z, rotation=rot)
    if wipe is not None and wipe < 1:
        tt.set_clip_on(True)
        tt.set_clip_path(patches.Rectangle((x - 6, y - px * 1.4), max(0.5, (width(s, px, font) + 12) * wipe),
                                           px * 2.2, transform=ax.transData))
    return tt


def scribble_box(x, y, w, h, c, k, seed):
    if k <= 0: return
    rng = np.random.default_rng(seed)
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y + 6)]
    path = []
    for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
        n = 12
        for j in range(n):
            u = j / n
            path.append((a0 + (a1 - a0) * u + rng.normal(0, 1.2), b0 + (b1 - b0) * u + rng.normal(0, 1.2)))
    n = max(2, int(len(path) * k))
    xs, ys = zip(*path[:n])
    ax.plot(xs, ys, color=c, lw=3, alpha=.9, zorder=11, solid_capstyle="round", solid_joinstyle="round")


def underline(x, y, w, c, k, seed):
    if k <= 0: return
    xs = np.linspace(x, x + w * k, 30)
    ax.plot(xs, y + 12 + 3 * np.sin(xs / 23 + seed), color=c, lw=3.5, alpha=.85, zorder=11, solid_capstyle="round")


def pencil(x, y, t=0.0, ink=INKB):
    """ballpoint pen; body takes the colour of the ink being written"""
    ang = math.radians(-60 + 3 * math.sin(t * 11))
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    ax.add_patch(patches.Polygon([P(0, 0), P(30, -9), P(30, 9)], fc="#c9ced6", ec="#6b7280", lw=1.5, zorder=82))   # metal tip
    ax.add_patch(patches.Polygon([P(0, 0), P(8, -2.5), P(8, 2.5)], fc=ink, zorder=83))
    ax.add_patch(patches.Polygon([P(30, -9), P(70, -12), P(70, 12), P(30, 9)], fc="#2b2f36", zorder=81))           # grip
    for u in (38, 48, 58): ax.plot(*zip(P(u, -10), P(u, 10)), color="#4b5563", lw=1.5, zorder=82)
    ax.add_patch(patches.Polygon([P(70, -12), P(205, -12), P(205, 12), P(70, 12)], fc=ink, ec="#111", lw=1.5, zorder=81))
    ax.add_patch(patches.Polygon([P(80, -6), P(195, -6), P(195, -2), P(80, -2)], fc="white", alpha=.35, zorder=82))
    ax.add_patch(patches.Polygon([P(205, -12), P(225, -10), P(225, 10), P(205, 12)], fc="#2b2f36", zorder=81))       # end cap
    ax.add_patch(patches.Polygon([P(150, 12), P(215, 12), P(215, 18), P(160, 18)], fc="#c9ced6", ec="#6b7280", lw=1, zorder=83))  # clip


def notebook_bg(off, flipped=False):
    ax.add_patch(patches.Rectangle((0, 0), W, H, fc=PAPER, zorder=0))
    y0 = 900 + 14 - off
    k0 = math.floor((0 - y0) / LH)
    for k in range(k0, k0 + 40):
        y = y0 + k * LH
        if 0 < y < H: ax.plot([0, W], [y, y], color=RULE, lw=1.4, zorder=1)
    ax.plot([104, 104], [0, H], color=MARGIN, lw=2, zorder=1)
    ax.plot([110, 110], [0, H], color=MARGIN, lw=1, zorder=1)


def spiral():
    for x in range(70, W, 78):
        ax.add_patch(patches.Circle((x, 46), 11, fc="#d8d2c4", ec="none", zorder=90))
        ax.add_patch(patches.Arc((x, 34), 30, 50, theta1=0, theta2=180, ec="#8f959c", lw=4, zorder=91))


def write_lines(t, sched, off=0.0, ymin=0):
    head = None
    for i, d in enumerate(sched):
        if t < d["t0"]: break
        yy = d["y"] - off
        if yy < ymin - 40 or yy > H + 60: continue
        fade = min(1, max(0, (yy - ymin + 20) / 60)) if ymin else 1
        wp = min(1, (t - d["t0"]) / (d["t1"] - d["t0"]))
        rot = 0
        o = d["o"]
        for j, sub in enumerate(o.get("hl", [])):
            pre = d["s"].split(sub)[0]
            x0 = d["x"] + width(pre, d["px"], d["f"]); w = width(sub, d["px"], d["f"])
            k = ap(t, d["t1"] + 0.1 + .25 * j, .35)
            if k > 0:
                ax.add_patch(patches.Rectangle((x0 - 4, yy - d["px"] * .72), (w + 8) * k, d["px"] * .95, fc=HL,
                                               alpha=.75 * fade, zorder=5))
        w = width(d["s"], d["px"], d["f"])
        if "segs" in o:
            xo = 0.0
            for sub, col in o["segs"]:
                ws = width("a" + sub + "a", d["px"], d["f"]) - 2 * width("a", d["px"], d["f"])
                f_ = 1 if wp >= .999 else min(1, max(0, (wp * w - xo) / max(1, ws)))
                if f_ > 0 and sub.strip():
                    txt(d["x"] + xo, yy, sub, d["px"], col, fade, font=d["f"], wipe=f_, z=10)
                xo += ws
        else:
            txt(d["x"], yy, d["s"], d["px"], d["c"], fade, font=d["f"], wipe=wp, rot=rot, z=10)
        if "ul" in o: underline(d["x"], yy, w, o["ul"], ap(t, d["t1"], .3) * fade, i)
        if "box" in o:
            scribble_box(d["x"] - 14, yy - d["px"] * .95, w + 28, d["px"] * 1.35, o["box"], ap(t, d["t1"], .45) * fade, i)
        if wp < 1:
            head = (d["x"] + w * wp, yy + 4, d["c"])
    return head


