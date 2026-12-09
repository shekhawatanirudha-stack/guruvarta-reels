# ------------------------------------------------------------------ panel: two cards flip (put back each time); then a 13 x 13 grid of (draw 1, draw 2): ace row + ace column = 25 cells, not 26
GX0, GY0, CS = 620, 150, 46    # grid origin and cell size
SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "7", "K", "3", "A", "Q", "9", "5", "J", "2"]


def card(x, y, lab, col, a=1, w=150, h=210, face=True):
    ax.add_patch(patches.FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=14",
                                        fc="white" if face else "#2f4f8f", ec=BLACK, lw=3, alpha=a, zorder=20))
    if face:
        ptxt(x, y, lab, 70, col, a, z=21)
    else:
        ax.add_patch(patches.FancyBboxPatch((x - w / 2 + 14, y - h / 2 + 14), w - 28, h - 28,
                                            boxstyle="round,pad=0,rounding_size=8", fc="none", ec="white", lw=2,
                                            alpha=a, zorder=21))


def grid(t, a=1, fill=0.0, show_twice=False):
    for i in range(13):
        for j in range(13):
            ace = (i == 0 or j == 0)
            fc = "#ffffff"
            if ace and fill > 0:
                n = i + j
                if n <= fill * 13:
                    fc = "#9fe0b4"
                if i == 0 and j == 0 and fill >= 1:
                    fc = ORANGE if show_twice else "#9fe0b4"
            ax.add_patch(patches.Rectangle((GX0 + j * CS, GY0 + i * CS), CS, CS, fc=fc, ec="#b8c2cc", lw=1, alpha=a,
                                           zorder=10))
    ax.add_patch(patches.Rectangle((GX0, GY0), 13 * CS, 13 * CS, fc="none", ec=BLACK, lw=3, alpha=a, zorder=11))
    ptxt(GX0 + 6.5 * CS, GY0 - 40, "draw 2", 36, MUT, a, font="K")
    ax.text(GX0 - 40, GY0 + 6.5 * CS, "draw 1", fontproperties=FP["K"], fontsize=36 * PX, color=MUT, alpha=a,
            rotation=90, ha="center", va="center", zorder=12)
    ptxt(GX0 + CS / 2, GY0 + CS / 2, "A", 30, BLACK, a, z=13)


def panel(t):
    global ax
    ax = PANEL; ax.clear(); ax.axis("off")
    vis = 1 - ap(t, FLIP - .1, .4)
    PANEL.set_visible(vis > 0.01)
    if vis <= .01: return
    panel_frame()
    t1, t2 = ID["s1"]["t0"], ID["s2"]["t0"]
    # left: two draws, the card goes back each time
    loop = 1.6
    n = int(t // loop); tl = t % loop
    r1, r2 = RANKS[(2 * n) % 10], RANKS[(2 * n + 1) % 10]
    s1, s2 = SUITS[n % 4], SUITS[(n + 1) % 4]
    c1 = RED if s1 in "♥♦" else BLACK; c2 = RED if s2 in "♥♦" else BLACK
    card(190, 300, r1 + s1, c1, 1, face=tl > .2)
    card(430, 300, r2 + s2, c2, 1, face=tl > .6)
    ptxt(190, 450, "draw 1", 36, MUT, 1, font="K"); ptxt(430, 450, "draw 2", 36, MUT, 1, font="K")
    ax.annotate("", xy=(310, 520), xytext=(190, 520), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=3,
                connectionstyle="arc3,rad=.4"), zorder=10)
    ptxt(310, 590, "put back", 34, BLUE, 1, font="K")
    if t < t1:
        grid(t, ap(t, 2.6, .4))
        ptxt(310, 760, "At least one ace?", 52, RED, ap(t, 3.0, .4))
        ptxt(310, 850, "169 equal outcomes", 40, BLACK, ap(t, 3.5, .4))
    else:
        f = min(1, max(0, (t - ID["eq"]["t0"]) / 1.6))
        grid(t, 1, f, show_twice=t > ID["why1"]["t0"])
        ke = ap(t, ID["eq"]["t0"], .4)
        ptxt(310, 720, "13 + 13 = 26 ?", 50, RED, ke * ap(t, ID["why1"]["t0"], .4))
        kh = ap(t, ID["h"]["t0"], .4)
        ptxt(310, 800, "(A, A) counted twice", 40, ORANGE, ke * ap(t, ID["why1"]["t0"], .4))
        ptxt(310, 900, "13 + 13 - 1 = 25", 54, GREEN, kh)
    kb = back((t - ID["tot"]["t0"]) / .45)
    if kb > 0:
        ax.add_patch(patches.FancyBboxPatch((800, 860), 420, 100, boxstyle="round,pad=0,rounding_size=20", fc="white",
                                            ec=GREEN, lw=4, alpha=min(1, kb), zorder=30))
        ptxt(1010, 910, "25/169", 60 * max(.3, min(1.1, kb)), GREEN, min(1, kb), z=31)
    hook_card(t, [("Draw a card. Put it back.", BLACK), ("Draw again. 1+ ace?", BLACK), ("25/169 or 26/169?", RED)],
              "PYQ #39 of 100")
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="none", ec=BLACK, lw=3, zorder=299))
    ax = BASE
    return vis


def mini_draw(t, k):
    pass


def extra_events():
    return [("pop", 0.05, 0), ("whoosh", 3.0, 0), ("pop", ID["eq"]["t0"], 0), ("whoosh", ID["s2"]["t0"], 0),
            ("pop", ID["tot"]["t0"], 0)]
