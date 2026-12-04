import numpy as np, wave, json
import sys
SR = 44100; E = json.load(open(sys.argv[1])); DUR = E["dur"]
out = np.zeros(int(SR * (DUR + .5))); rng = np.random.default_rng(3)
def add(t, sig, g=1.0):
    i = int(t * SR); n = min(len(sig), len(out) - i)
    if n > 0: out[i:i + n] += g * sig[:n]
def env(n, a=.004, d=.1):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
def lp(x, c):
    y = np.zeros_like(x); a = 0.0
    for i in range(len(x)): a += c * (x[i] - a); y[i] = a
    return y
def scratch(d):
    n = int(SR * d); x = rng.normal(size=n)
    hp = x - lp(x, .08)                      # papery hiss
    tt = np.arange(n) / SR
    strokes = (0.55 + 0.45 * np.sin(2 * np.pi * (7 + 3 * np.sin(tt * 2.1)) * tt)) ** 2
    gaps = np.repeat(rng.random(int(d * 9) + 2) > .18, int(SR / 9) + 1)[:n]
    fade = np.minimum(1, tt / .03) * np.minimum(1, (d - tt) / .05)
    return lp(hp, .45) * strokes * gaps * fade * .35
def thud(f=70, d=.35):
    n = int(SR * d); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * f * tt * (1 - .3 * tt)) * env(n, .003, .12) + .3 * rng.normal(size=n) * env(n, .001, .02)
def snap():
    n = int(SR * .5); tt = np.arange(n) / SR
    return 1.4 * rng.normal(size=n) * env(n, .0005, .035) + thud(55, .5)[:n] * .8
def creak(d):
    n = int(SR * d); tt = np.arange(n) / SR; f = 90 + 140 * tt / d + 12 * np.sin(2 * np.pi * 9 * tt)
    return (2 * ((np.cumsum(f) / SR) % 1) - 1) * .35 * np.minimum(1, tt / .1) * (rng.random(n) < .55)
def ding():
    n = int(SR * 1.2); tt = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(1318, 1), (1760, .6), (2637, .25)]) * env(n, .002, .35) * .5
def pop():
    n = int(SR * .09); tt = np.arange(n) / SR; f = 500 + 600 * tt / .09
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)
def flip():
    n = int(SR * .6); x = rng.normal(size=n); tt = np.arange(n) / SR
    return lp(x, .3) * np.sin(np.pi * tt / .6) ** 2 * 1.6 + .5 * rng.normal(size=n) * env(n, .001, .015) * (tt > .45)
def tap():
    n = int(SR * .05); return (np.sin(2 * np.pi * 1900 * np.arange(n) / SR) + .5 * rng.normal(size=n)) * env(n, .001, .008)
def whoosh():
    n = int(SR * .5); return lp(rng.normal(size=n), .12) * np.sin(np.pi * np.arange(n) / n) ** 2 * 2.5
for kind, t, d in E["ev"]:
    if kind == "write": add(t, scratch(d), .07)
    elif kind == "snap": add(t, snap(), 1.0)
    elif kind == "thud": add(t, thud(65, .4), 1.0)
    elif kind == "flip": add(t, flip(), .8)
    elif kind == "ding": add(t, ding(), .8)
    elif kind == "creak": add(t, creak(d), .7)
    elif kind == "pop": add(t, pop(), .5)
    elif kind == "tap": add(t, tap(), 1.0)
    elif kind == "whoosh": add(t, whoosh(), .35)
out = out / np.abs(out).max() * .85
with wave.open(sys.argv[2], "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([out, out], 1) * 32767).astype(np.int16).tobytes())
print("ok", len(out) / SR)
