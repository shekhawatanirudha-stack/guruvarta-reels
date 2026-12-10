
# ------------------------------------------------------------------ shared ending, frame loop, sound events
def follow_end(t):
    k = ap(t, FOLLOW, .5)
    if k <= 0: return
    y0 = 1010
    ax.plot(np.linspace(120, 960, 50), y0 - 40 + 4 * np.sin(np.linspace(0, 20, 50)), color=MUT, lw=2, alpha=k, zorder=10)
    kl = back((t - FOLLOW) / .5); sz = 240 * max(.05, kl)
    cx, cy = 260, y0 + 190
    ax.add_patch(patches.Rectangle((cx - sz / 2 - 12, cy - sz / 2 - 12), sz + 24, sz + 24, fc="white", ec="#d6d0c2",
                                   lw=2, zorder=20, alpha=k))
    ax.imshow(LOGO, extent=[cx - sz / 2, cx + sz / 2, cy + sz / 2, cy - sz / 2], zorder=21, alpha=min(1, k))
    for (tx, ty, an) in ((cx - sz / 2 - 10, cy - sz / 2 - 4, 30), (cx + sz / 2 + 10, cy - sz / 2 - 4, -30)):
        ax.add_patch(patches.Rectangle((tx - 40, ty - 12), 80, 24, angle=an, rotation_point="center",
                                       fc="#f3e7b6", ec="none", alpha=.85 * k, zorder=22))
    lines = [("Found this useful?", 46, BLACK, "Kb", 0.3), ("Follow Guruvarta for", 44, INKB, "K", 0.9),
             ("one PYQ a day: JEE,", 44, INKB, "K", 1.5), ("NEET and NEST.", 44, INKB, "K", 2.0)]
    if globals().get("END_LINES"):   # notes reels: e.g. ["Comment PDF", "for the free notes.", "Follow for", "tomorrow's sheet."]
        e = END_LINES
        lines = [(e[0], 46, RED, "Kb", 0.3)] + [(s_, 44, INKB, "K", .9 + .55 * i) for i, s_ in enumerate(e[1:4])]
    for i, (s, px, c, f, dt) in enumerate(lines):
        t0 = FOLLOW + dt; wp = min(1, max(0, (t - t0) / max(.4, len(s) * CPS)))
        if wp > 0: txt(440, y0 + 70 + 66 * i, s, px, c, 1, font=f, wipe=wp)
    kb = ap(t, FOLLOW + 2.8, .3)
    if kb > 0:
        tap = 1 - .07 * math.sin(min(1, (t - FOLLOW - 3.4) / .25) * math.pi) if FOLLOW + 3.4 < t < FOLLOW + 3.65 else 1
        on = t > FOLLOW + 3.55
        ax.text(640, y0 + 352, "Following  ✓" if on else "Follow", fontproperties=FP["Kb"], fontsize=44 * PX * tap,
                color="white", ha="center", va="center", zorder=30, alpha=kb,
                bbox=dict(boxstyle="round,pad=0.45", fc=MUT if on else RED, ec="none", alpha=kb))
    kn = ap(t, FOLLOW + 4.0, .4)
    txt(150, y0 + 440, NEXT_TXT, 40, PURPLE, kn, font="Kb")


def mini(t):
    global ax
    k = 0
    MINI.set_visible(False)
    if k <= 0: return
    ax = MINI; ax.clear(); ax.axis("off"); ax.patch.set_alpha(0)
    mini_draw(t, k)
    ax = BASE


def frame(t):
    global ax
    flipped = t >= FLIP + .45
    ax = BASE; ax.clear(); ax.axis("off"); ax.set_xlim(0, W); ax.set_ylim(H, 0)
    if not flipped:
        off = 0.0
        for d in S1:
            off = max(off, max(0, d["y"] - SAFE_BOTTOM) * ap(t, d["t0"] - .35, .6))
        notebook_bg(off)
        head = write_lines(t, S1, off, ymin=globals().get("NB_YMIN", 880))  # NB_YMIN: sheet reels with a short panel
    else:
        notebook_bg(900 - 280 - 40 + 30)
        head = write_lines(t, S2, 0)
        follow_end(t)
    mini(t)
    vis = panel(t)
    ax = TOP; ax.clear(); ax.axis("off"); ax.set_xlim(0, W); ax.set_ylim(H, 0)
    if vis and not flipped:
        ax.add_patch(patches.Rectangle((390, 96), 300, 52, angle=-2, rotation_point="center", fc="#f3e7b6", ec="none",
                                       alpha=.92 * vis, zorder=5))
        ax.text(540, 124, TAPE_TXT, fontproperties=FP["C"], fontsize=44 * PX, color=BLACK, alpha=vis,
                ha="center", va="center", rotation=-2, zorder=6)
    if not flipped: hook_banner(t)
    spiral()
    if FLIP <= t < FLIP + .9:
        u = ease((t - FLIP) / .8); x = W * (1 - u)
        ax.add_patch(patches.Rectangle((x - 40, 0), 40, H, fc="black", alpha=.12, zorder=60))
        ax.add_patch(patches.Rectangle((x, 0), W, H, fc=PAPER, zorder=61))
        for yy in range(194, H, LH): ax.plot([x, W], [yy, yy], color=RULE, lw=1.4, zorder=62)
        ax.plot([x + 104, x + 104], [0, H], color=MARGIN, lw=2, zorder=62)
    if head is not None:
        pencil(head[0], head[1], t, head[2])
    ax.add_patch(patches.Rectangle((0, H - 8), W * t / DUR, 8, fc=TEAL, ec="none", zorder=95))
    fig.canvas.draw()
    return np.asarray(fig.canvas.buffer_rgba())[:, :, :3]


def events():
    ev = [("write", d["t0"], d["t1"] - d["t0"]) for d in S1 + S2]
    ev += [("flip", FLIP, 0), ("ding", ID["ans"]["t0"], 0), ("pop", FOLLOW, 0), ("tap", FOLLOW + 3.45, 0),
           ("ding", FOLLOW + 3.55, 0)]
    ev += extra_events()
    return dict(dur=DUR, ev=ev)


def panel_frame():
    ax.set_xlim(0, 1400); ax.set_ylim(1030, 0)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="#fffdf7", zorder=0))
    for xg in range(0, 1400, 50): ax.plot([xg, xg], [0, 1030], color="#eef0f4", lw=1, zorder=0)
    for yg in range(0, 1030, 50): ax.plot([0, 1400], [yg, yg], color="#eef0f4", lw=1, zorder=0)


def ptxt(x, y, s, px, c, a=1, ha="center", font="Kb", z=90):
    if a <= .01: return
    ax.text(x, y, s, fontproperties=FP[font], fontsize=px * PX, color=c, alpha=a, ha=ha, va="center", zorder=z)


def scene_k(t, t0, t1):
    return ap(t, t0, .45) * (1 - ap(t, t1 - .35, .35))


if __name__ == "__main__":
    if sys.argv[1] == "info":
        print(json.dumps(dict(DUR=DUR, FLIP=FLIP, FOLLOW=FOLLOW, frames=int(DUR * FPS))))
        json.dump(events(), open(EVFILE, "w"))
    elif sys.argv[1] == "still":
        for tt in map(float, sys.argv[2:]):
            frame(tt); fig.savefig(f"{PREFIX}_{tt:05.1f}.png", dpi=100)
    else:
        i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                              "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                              "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
