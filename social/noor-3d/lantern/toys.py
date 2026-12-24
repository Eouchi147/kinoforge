"""Toys that other Little Lantern films share. S is the state of lantern/blender.py after build()."""
import math
import numpy as np
from kit3d import *
def bird(S, c1, c2, seed=0, loc=(0, 0, 0), thread=0):
    """A felt bird about 1.6 long that faces +x: root, body, head, the two wings (they beat around x)."""
    K, wool, merge, tube, F = S['K'], S['wool'], S['merge'], S['tube'], S['F']; e = K.empty('bird', loc); b = K.empty('bb', par=e)
    merge('bbody', wool((0, 0, 0), (.55, .36, .36), 3200, .07, 200 + seed), F[c1], par=b); merge('bbelly', wool((.12, 0, -.10), (.42, .29, .30), 1800, .06, 201 + seed), F[c2], par=b)
    t = np.linspace(0, 1, 10); tl = lambda a: [(-.45 - .62 * x, a * (.05 + .22 * x), .06 + .16 * x) for x in t]; merge('btail', [tube(tl(a), np.interp(t, (0, .5, 1), (.05, .085, .03)), 8) for a in (-1, 0, 1)], F[c1], par=b)
    h = K.empty('bh', (.46, 0, .28), par=b); merge('bhead', wool((.06, 0, .06), (.27, .26, .26), 1700, .06, 202 + seed), F[c1], par=h); K.lathe('beak', [(0, .24), (.02, .22), (.085, 0), (0, 0)], F['gold'], 24, loc=(.29, 0, .04), rot=(0, math.radians(100), 0), par=h)
    for s in (-1, 1): K.lathe('beye', [(0, .055), (.035, .04), (.05, 0), (.035, -.04), (0, -.055)], S['bead'], 24, loc=(.22, s * .175, .13), rot=(math.radians(-90 * s), 0, 0), par=h)
    W = []
    for s in (-1, 1):
        w = K.empty('bw', (.05, s * .27, .12), par=b); u = np.linspace(0, 1, 14); v = np.linspace(-1, 1, 9); ch = .40 * np.sin(math.pi * np.clip(u * .86 + .14, 0, 1)) ** .6; G = np.stack([ch[:, None] * v[None] - .30 * (u ** 1.6)[:, None], s * 1.02 * u[:, None] * np.ones(9), .10 * np.sin(u * 2.6)[:, None] - .10 * (v ** 2)[None] * ch[:, None]], -1)
        o = K.grid('wing', G[..., 0], G[..., 1], G[..., 2], F[c1], par=w); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05; m.offset = 0
        merge('wst', [tube([(.62 * ch[j] - .30 * u[j] ** 1.6, s * 1.02 * u[j], .10 * math.sin(u[j] * 2.6) + .025), (.62 * ch[j + 1] - .30 * u[j + 1] ** 1.6, s * 1.02 * u[j + 1], .10 * math.sin(u[j + 1] * 2.6) + .025)], .012, 5) for j in range(2, 12, 2)], F[c2], par=w); W.append((w, s))
    if thread: merge('bth', [tube([(0, 0, .3), (0, 0, thread)], .012, 5)], S['felt']('bthread', '#8a7a58'), par=e)
    return dict(e=e, b=b, h=h, w=W)
def flap(B, h, beat=9, big=.75, base=.15):
    a = base + big * math.sin(h * beat)
    for w, s in B['w']: w.rotation_euler = (s * a, 0, 0)
    B['b'].location.z = -.10 * math.sin(h * beat) * min(1, big * 1.4)
