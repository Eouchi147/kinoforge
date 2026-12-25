"""One Line, "The strong one is not the wrestler" (Sahih al-Bukhari 6114): each wooden tile knocks down the next, all the way to a glass that is full to the edge. It is struck, the water climbs over its rim, and it doesn't spill: there the chain ends."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-strong', lead=.7, wait={2: .5}, logo=1300); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 9, 'look': 'AgX - Medium High Contrast', 'exposure': .35}
R, HG, TH = .036, .112, .0021; HIT = W.a(2) - .25  # the blow lands just before "the strong one is not"
h, d, p, wd = .092, .0125, .040, .046; START = -1.3
PTS = np.array([(.62, 1.05), (.36, 1.02), (.06, .93), (-.22, .78), (-.40, .57), (-.47, .33), (-.42, .13), (-.27, .025), (0, 0)])
def line():
    from scipy.interpolate import CubicSpline
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PTS, axis=0), axis=1))]; f = CubicSpline(s, PTS); u = np.linspace(0, s[-1], 4000); q = f(u); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; end = L[-1] - R - .0295; n = int((end - .02) / p); at = [end - p * (n - 1 - i) for i in range(n)]; O = []
    for a in at: k = np.searchsorted(L, a); t = q[min(k + 4, 3999)] - q[max(k - 4, 0)]; O.append((*q[k], math.atan2(t[1], t[0])))
    return O
def lean(n, t):
    """angles of all tiles: the front one falls, those behind it lie on it"""
    STEP = (HIT - START) / n; T0 = START; k = (t - T0) / STEP; th = np.zeros(n); f = int(math.floor(k)); g = (p - d) / h; top = math.asin((.0295) / h)
    if k < 0: return th
    if f < n: th[f] = (math.asin(g) if f < n - 1 else top) * (k - f) ** 1.35; i = f - 1
    else: th[-1] = top - .012 * math.exp(-3 * (t - HIT)) * math.sin(26 * (t - HIT)); i = n - 2
    for j in range(i, -1, -1): a = th[j + 1]; th[j] = min(1.32, a + math.asin(min(1., max(-1, (p * math.cos(a) - d) / h))))
    return th
A, M = 120, 34; rr = np.linspace(0, 1, M) ** .8; ang = np.linspace(0, 2 * math.pi, A, endpoint=False)
def surface(t, head):
    """height of the water over the rim: a held dome, the rings of every fall, and after the blow a swing that climbs on the far lip"""
    from scipy.special import j0, j1
    x = t - HIT; dome = .0021 * (1 - rr ** 5); Z = np.repeat(dome[:, None], A, 1); near = min(1, max(0, (t - .2) / HIT)) if x < 0 else math.exp(-x / 1.6)
    Z += (.00022 * near ** 2.2 * (np.sin(17 * t) * j0(5.52 * rr) + np.sin(23 * t + 1) * j0(8.65 * rr)) * (1 - rr ** 8))[:, None]
    if x > 0: a = np.cos(ang - head)[None]; e = math.exp(-x / 1.75); Z += e * (.0074 * math.sin(8.6 * x) * j1(3.83 * rr)[:, None] * a + .0016 * math.sin(14.5 * x + .4) * (j0(5.52 * rr) - j0(5.52))[:, None] * (1 - rr[:, None] ** 6) + .0009 * math.exp(-x) * math.sin(27 * x) * j0(11.8 * rr)[:, None] * (1 - rr[:, None] ** 8))
    return Z
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#6a4a4e', .16); K.box('table', (2.6, 3.0, .05), tile(K, 'wood', 'brown_planks_03', .9, '#b07a5c', bump=.7, coat=.12), .006, loc=(0, .3, -.025))
    bay(K, 2.6, (-.95, 1.0), (-.05, 1.75), [(.0, '#ffb14e'), (.25, '#ff8f45'), (.5, '#e8624a'), (.78, '#8e4a63'), (1., '#4a3a66')], 1.5, (4, 3), tile(K, 'wall', 'worn_plaster_wall', 2.2, '#7d4a3c', rough=.95), '#24130e', .055, glow=(26., '#ff9a5c'))
    K.sun((-.20, -1, -.235), 5.5, '#ff9446', .012); K.area((-.9, -1.1, .8), (-.1, .1, .04), .9, 3.2, '#c79a86')
    g = clear(K, 'glass', '#ffffff', 1.47); w = clear(K, 'water', '#fffdf6', 1.333); e = S['e'] = K.empty('gl'); z0 = .013
    K.lathe('glass', [(0, .0), (R - .004, 0), (R - .001, .0015), (R, .006), (R, HG - .0008), (R - .0005, HG), (R - TH + .0005, HG), (R - TH, HG - .0008), (R - TH, z0 + .005), (R - TH - .004, z0), (0, z0)], g, 160, par=e)
    ri = R - TH + .00025; low = [(ri, HG - .0006), (ri, HG * .7), (ri, HG * .35), (ri, z0 + .006), (ri - .004, z0 + .0003), (0, z0 + .0003)]; v = np.zeros((M * A + len(low) * A, 3)); S['v'] = v; S['ri'] = ri; f = [(i * A + j, i * A + A + j, i * A + A + (j + 1) % A, i * A + (j + 1) % A) for i in range(M + len(low) - 1) for j in range(A)]
    for i, (r, z) in enumerate(low): v[(M + i) * A:(M + i + 1) * A] = np.stack([r * np.cos(ang), r * np.sin(ang), ang * 0 + z], -1)
    S['w'] = K.mesh('water', v + 1e-6, f, w, par=e).data; tw = tile(K, 'tile', 'oak_veneer_01', .35, '#e0b27c', rough=.42, bump=.4, coat=.2); S['O'] = line(); S['T'] = []
    for i, (x, y, a) in enumerate(S['O']):
        q = K.empty('t', (x, y, 0)); q.rotation_euler = (0, 0, a); b = K.box('tile', (d, wd, h), tw, .0014); b.data.transform(mathutils.Matrix.Translation((-d / 2, 0, h / 2))); b.parent = q; S['T'].append(b)
    S['motes'] = motes(K, ((-.35, -.1, .02), (.35, .8, .5)), 70, .0005); S['cam'] = K.cam(70, 2.8); S['head'] = S['O'][-1][2]; return S
TOP = (0, 0, HG)
CAM = [(0, (.05, -.44, .150), (-.012, 0, .072), 56, 2.8), (HIT - 1.2, (.03, -.45, .148), (-.030, 0, .070), 54, 2.8), (HIT + .5, (.012, -.40, .136), (-.012, 0, .074), 56, 3.6), (HIT + 4., (0, -.385, .133), (-.004, 0, .076), 57, 3.6), (W.a(3) + .8, (-.01, -.40, .136), (-.004, 0, .074), 56, 4.), (W.end + .2, (-.02, -.66, .23), (-.05, .02, .055), 48, 4.), (W.dur, (-.02, -.69, .24), (-.05, .02, .055), 48, 4.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; th = lean(len(S['T']), t)
    for o, a in zip(S['T'], th): o.rotation_euler = (0, a, 0)
    x = t - HIT; j = math.exp(-x / .5) * math.sin(30 * x) if x > 0 else 0; c, s = math.cos(S['head']), math.sin(S['head']); S['e'].location = (c * .0011 * (1 - math.exp(-9 * max(0, x))), s * .0011 * (1 - math.exp(-9 * max(0, x))), 0); S['e'].rotation_euler = (-s * .008 * j, c * .008 * j, 0)
    Z = surface(t, S['head']); v = S['v']; r = rr[:, None] * S['ri'] * (1 + .02 * (rr[:, None] > .9) * np.clip(Z / .004, 0, 1)); v[:M * A] = np.stack([r * np.cos(ang), r * np.sin(ang), HG - .0006 + Z], -1).reshape(-1, 3); setv(S['w'], v); S['motes'](t)
    k = ease(-2., -1., t) * (1 - ease(HIT - 2.2, HIT - .5, t)); shoot(S, CAM, t, -.20, focus=mix(np.array((0, -.02, HG)), np.array((-.30, .45, .05)), k))
