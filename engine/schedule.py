
SAFE_RIGHT, SAFE_BOTTOM = 925, 1440   # Instagram UI: buttons on the right, caption at the bottom


def fit(s, x, px, f):
    w = width(s, px, f)
    return px * (SAFE_RIGHT - x) / w if x + w > SAFE_RIGHT else px


def build():
    sched, t, y = [], 0.0, 900
    for i, (mn, s, x, px, c, f, gap, o) in enumerate(P1):
        if isinstance(s, list):
            o = dict(o, segs=s); s = "".join(a for a, _ in s)
        start = mn if i == 0 else t + mn
        dur = max(0.5, len(s.replace("$", "").replace("\\,", "").replace("^", "")) * CPS)
        y += gap + (0 if i == 0 else LH)
        px = fit(s, x, px, f)
        sched.append(dict(p=1, s=s, x=x, px=px, c=c, f=f, o=o, t0=start, t1=start + dur, y=y))
        t = start + dur + 0.12
    return sched, t


S1, END1 = build()
ID = {d["o"]["id"]: d for d in S1 if "id" in d["o"]}
FLIP = END1 + 3.2
S2, t = [], FLIP + 0.9
y = 280
for i, (mn, s, x, px, c, f, gap, o) in enumerate(P2):
    start = t + mn; dur = max(0.5, len(s) * CPS * 0.9)
    y += gap + (0 if i == 0 else LH + 14)
    px = fit(s, x, px, f)
    S2.append(dict(p=2, s=s, x=x, px=px, c=c, f=f, o=o, t0=start, t1=start + dur, y=y))
    t = start + dur + 0.1
FOLLOW = t + 0.6
DUR = FOLLOW + 6.5
