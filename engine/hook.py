
# ------------------------------------------------------------------ shared 2-second hook card for the panel
def hook_card(t, lines, series, col="#d0392f", t_end=2.3, sub="solve it before the pen does"):
    """Big bold hook drawn over the whole panel for the first ~2 s, then it slides away.
    t_end: seconds the card stays (A/B test 1.0 = short card, motion starts sooner). sub: small grey line under the hook."""
    if t >= t_end + .4: return
    k = 1 - ap(t, t_end, .4)
    ax.add_patch(patches.Rectangle((0, 0), 1400, 1030, fc="#fffdf7", alpha=k, zorder=200))
    pw = max(360, 30 * len(series) + 90)  # pill grows for "PYQ #13 of 100"
    ax.add_patch(patches.FancyBboxPatch((700 - pw / 2, 70), pw, 80, boxstyle="round,pad=0,rounding_size=40", fc=col,
                                        ec="none", alpha=k, zorder=201))
    ax.text(700, 110, series, fontproperties=FP["Kb"], fontsize=44 * PX, color="white", ha="center", va="center",
            alpha=k, zorder=202)
    for i, (s, c) in enumerate(lines):
        kk = back((t - .12 * i) / .35) * k
        if kk <= 0: continue
        ax.text(700, 330 + 150 * i, s, fontproperties=FP["Kb"], fontsize=78 * PX * max(.3, min(1.1, kk)), color=c,
                ha="center", va="center", alpha=min(1, kk), zorder=202)
    ax.text(700, 900, sub, fontproperties=FP["C"], fontsize=50 * PX, color="#7b858c",
            ha="center", va="center", alpha=k * ap(t, min(.5, t_end * .3), .3), zorder=202)
