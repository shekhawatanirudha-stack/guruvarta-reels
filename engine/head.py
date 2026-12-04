"""Guruvarta reel v4: notebook-style solution of JEE Main 2022 (26 July S1) monkey-rope PYQ."""
import sys, math, json, subprocess, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib import patches
from matplotlib.path import Path
from matplotlib.textpath import TextPath
from PIL import Image, ImageEnhance

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "assets", "fonts") + "/"
sys.path.insert(0, os.path.join(ROOT, "engine"))
for f in ("kalam-latin-400-normal.ttf", "kalam-latin-700-normal.ttf", "caveat-latin-700-normal.ttf",
          "caveat-latin-400-normal.ttf"):
    fm.fontManager.addfont(FD + f)
plt.rcParams.update({"font.family": ["Kalam", "DejaVu Sans"], "mathtext.fontset": "custom",
                     "mathtext.rm": "Kalam", "mathtext.it": "Kalam", "mathtext.bf": "Kalam:bold",
                     "mathtext.fallback": "cm", "axes.unicode_minus": False})
W, H, FPS = 1080, 1920, 30
PX = 72 / 100
FP = {"K": fm.FontProperties(family=["Kalam", "DejaVu Sans"]),
      "Kb": fm.FontProperties(family=["Kalam", "DejaVu Sans"], weight="bold"),
      "C": fm.FontProperties(family=["Caveat", "DejaVu Sans"], weight="bold")}

PAPER = "#fbf8f0"; RULE = "#b9d3ea"; MARGIN = "#e7a0a0"
INKB = "#1c2f7a"; RED = "#d0392f"; GREEN = "#1f8a4c"; PURPLE = "#6d3fc4"; ORANGE = "#e07a10"; BLACK = "#22262b"
HL = "#ffe36b"
ROPE = "#b07a3a"; FUR = "#8a5a3b"; FUR2 = "#6e4429"; SKIN = "#eccba0"; MUT = "#7b858c"; TEAL = "#0f9aa8"
m, g, LIM = 50.0, 10.0, 350.0
LH = 66
CPS = 0.027          # seconds per character of handwriting

_lg = Image.open(os.path.join(ROOT, "assets", "logo.png")).convert("RGB").resize((360, 360), Image.LANCZOS)
LOGO = np.asarray(ImageEnhance.Contrast(ImageEnhance.Sharpness(_lg).enhance(2.0)).enhance(1.6))


def ease(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def ap(t, t0, d=0.5): return ease((t - t0) / d)


def back(x):
    x = min(1, max(0, x)); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


_wcache = {}
def width(s, px, font):
    k = (s, px, font)
    if k not in _wcache:
        if not s.strip(): _wcache[k] = 0.0
        else: _wcache[k] = TextPath((0, 0), s, size=px * PX, prop=FP[font]).get_extents().x1 * 100 / 72
    return _wcache[k]


