"""Tiny ball-and-stick builder + renderer for matplotlib (no external chemistry libs)."""
import math, numpy as np
from matplotlib import patches

CC, CO, CH = 1.52, 1.43, 1.09
TET = math.radians(109.47)
COL = {"C": "#3d434b", "O": "#e0453a", "H": "#f4f4f4"}
RAD = {"C": .36, "O": .34, "H": .21}


def nz(v): return v / np.linalg.norm(v)


class Mol:
    def __init__(self):
        self.el, self.p, self.b = [], [], []
        self.star = set()

    def add(self, el, pos, to=None):
        self.el.append(el); self.p.append(np.array(pos, float))
        i = len(self.el) - 1
        if to is not None: self.b.append((to, i))
        return i

    def nb(self, i):
        return [b if a == i else a for a, b in self.b if i in (a, b)]

    def dirs_used(self, i):
        return [nz(self.p[j] - self.p[i]) for j in self.nb(i)]

    def free(self, i):
        ex = self.dirs_used(i)
        if len(ex) == 1:
            v = ex[0]; a = np.array([0, 0, 1.0]) if abs(v[2]) < .9 else np.array([1.0, 0, 0])
            p = nz(np.cross(v, a)); q = np.cross(v, p)
            return [nz(v * math.cos(TET) + (p * math.cos(f) + q * math.sin(f)) * math.sin(TET))
                    for f in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
        if len(ex) == 2:
            b = nz(-(ex[0] + ex[1])); m = np.cross(ex[0], ex[1])
            m = nz(m) if np.linalg.norm(m) > 1e-6 else np.array([0, 0, 1.0])
            if m[2] < 0: m = -m
            h = math.radians(54.7)
            return [nz(b * math.cos(h) + m * math.sin(h)), nz(b * math.cos(h) - m * math.sin(h))]   # [up, down]
        if len(ex) == 3: return [nz(-(ex[0] + ex[1] + ex[2]))]
        return []

    def sub(self, i, el, slot=0, L=CC):
        d = self.free(i)[slot]
        return self.add(el, self.p[i] + d * L, i)

    def fill_h(self):
        for i in range(len(self.el)):
            if self.el[i] != "C": continue
            while len(self.nb(i)) < 4:
                d = self.free(i)[0]
                self.add("H", self.p[i] + d * CH, i)
        c = np.mean([p for e, p in zip(self.el, self.p) if e != "H"], axis=0)
        self.p = [q - c for q in self.p]
        return self

    def mirror(self):
        m = Mol(); m.el = list(self.el); m.b = list(self.b); m.star = set(self.star)
        m.p = [q * np.array([-1, 1, 1]) for q in self.p]
        return m


def ring(elems):
    n = len(elems); m = Mol()
    R = 1.48 / (2 * math.sin(math.pi / n))
    idx = []
    for k, e in enumerate(elems):
        a = 2 * math.pi * k / n + math.pi / 2
        idx.append(m.add(e, (R * math.cos(a), R * math.sin(a), 0)))
    for k in range(n): m.b.append((idx[k], idx[(k + 1) % n]))
    return m


def thf():
    return ring(["O", "C", "C", "C", "C"]).fill_h()


def me_oxetane(pos):
    m = ring(["O", "C", "C", "C"])
    m.sub(pos, "C", 0)
    if pos == 1: m.star.add(1)
    return m.fill_h()


def ethyl_oxirane():
    m = ring(["O", "C", "C"])
    c = m.sub(1, "C", 0); m.sub(c, "C", 0)
    m.star.add(1)
    return m.fill_h()


def dimethyl_oxirane(kind):
    m = ring(["O", "C", "C"])
    if kind == "22": m.sub(1, "C", 0); m.sub(1, "C", 0)
    elif kind == "cis": m.sub(1, "C", 0); m.sub(2, "C", 0); m.star |= {1, 2}
    else: m.sub(1, "C", 0); m.sub(2, "C", 1); m.star |= {1, 2}
    return m.fill_h()


def rot(yaw, tilt=math.radians(28), base=math.radians(-72)):
    cb, sb = math.cos(base), math.sin(base)
    Rb = np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]])
    cy, sy = math.cos(yaw), math.sin(yaw)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    ct, st = math.cos(tilt), math.sin(tilt)
    Rt = np.array([[1, 0, 0], [0, ct, -st], [0, st, ct]])
    return Rt @ Ry @ Rb


def draw(ax, mol, cx, cy, s, R, alpha=1.0, flipx=False, z0=20, star=True, plane=None, pcol="#6d3fc4", show_h=True):
    if alpha <= .01: return
    P = np.array([R @ q for q in mol.p])
    if flipx: P[:, 0] *= -1
    D = 14.0
    f = D / (D - P[:, 2])
    X = cx + s * P[:, 0] * f; Y = cy - s * P[:, 1] * f
    items = []
    for a, b in mol.b:
        if not show_h and "H" in (mol.el[a], mol.el[b]): continue
        items.append(((P[a, 2] + P[b, 2]) / 2 - .05, "b", a, b))
    for i, e in enumerate(mol.el):
        if not show_h and e == "H": continue
        items.append((P[i, 2], "a", i, None))
    if plane is not None:
        Q = np.array([R @ q for q in plane])
        if flipx: Q[:, 0] *= -1
        fq = D / (D - Q[:, 2])
        ax.add_patch(patches.Polygon(list(zip(cx + s * Q[:, 0] * fq, cy - s * Q[:, 1] * fq)), fc=pcol, ec=pcol,
                                     lw=2, alpha=.14 * alpha, zorder=z0 + 50))
    items.sort(key=lambda t: t[0])
    for k, (z, kind, a, b) in enumerate(items):
        zz = z0 + k * .01
        if kind == "b":
            mx, my = (X[a] + X[b]) / 2, (Y[a] + Y[b]) / 2
            w = s * .16 * (f[a] + f[b]) / 2 * 0.72
            for (x0, y0, x1, y1, e) in ((X[a], Y[a], mx, my, mol.el[a]), (mx, my, X[b], Y[b], mol.el[b])):
                ax.plot([x0, x1], [y0, y1], color="#2a2d31", lw=w + 2.2, alpha=alpha, zorder=zz, solid_capstyle="butt")
                ax.plot([x0, x1], [y0, y1], color=COL[e], lw=w, alpha=alpha, zorder=zz + .001, solid_capstyle="butt")
        else:
            e = mol.el[a]; r = s * RAD[e] * f[a]
            ax.add_patch(patches.Circle((X[a], Y[a]), r, fc=COL[e], ec="#22252a", lw=1.6, alpha=alpha, zorder=zz))
            ax.add_patch(patches.Circle((X[a] - .3 * r, Y[a] - .32 * r), .42 * r, fc="white",
                                        alpha=(.55 if e == "H" else .28) * alpha, ec="none", zorder=zz + .002))
            ax.add_patch(patches.Circle((X[a] - .38 * r, Y[a] - .42 * r), .16 * r, fc="white",
                                        alpha=.8 * alpha, ec="none", zorder=zz + .003))
            if star and a in mol.star:
                ax.text(X[a] + r * .9, Y[a] - r * .9, "*", fontsize=s * .55 * .72, color="#d0392f", fontweight="bold",
                        ha="center", va="center", alpha=alpha, zorder=z0 + 60)
    return X, Y
