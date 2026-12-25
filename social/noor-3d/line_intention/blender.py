"""One Line, "Actions are only by intentions" (Sahih al-Bukhari 1): two gifts, the same brown paper, the same string, and a tag on each with its back to us. The draught from an open window turns the first tag: ME, in very large letters. It turns the second one: nothing on it. The draught grows, and the first gift, which weighs nothing, slides, tips over the edge and is gone. The other does not move."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-intention', lead=.9, wait={1: .3, 4: .5}, top=True, up=272, srcy=212, logo=285, src=2); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .35}
A, HB = .115, .105; XL, XR = -.080, .078; EDGE = -.150; T1, T2 = W.a(1) + .5, W.b(1) - 1.5; TIP = W.a(4) - 1.0; TL = .062; TW = .046
def crumple(n, seed): return .0016 * (noise(n[..., 0] * 30 + n[..., 2] * 21 + 60, n[..., 1] * 30 - n[..., 2] * 17 + 60, seed, 3, ridge=True) - .4)
def gift(K, x, seed, pa, co):
    """a box in brown paper: folded sides, a crossed string, a bow"""
    e = K.empty('gift', (x, 0, 0)); g = np.linspace(-1, 1, 70); V, F = [], []
    for ax in range(3):
        for sg in (-1, 1):
            u, v = np.meshgrid(g, g); p = np.zeros((70, 70, 3)); p[..., ax] = sg; p[..., (ax + 1) % 3] = u * sg; p[..., (ax + 2) % 3] = v; q = p / np.maximum(1, (np.abs(p) ** 34).sum(-1) ** (1 / 34))[..., None]; b = len(V) * 4900; q = q * (A / 2, A / 2, HB / 2); q = q + p / np.linalg.norm(p, axis=-1)[..., None] * crumple(q, seed)[..., None] - (np.array([1. if i == ax else 0 for i in range(3)]) * sg * .0016 * np.exp(-(np.minimum(abs(u), abs(v)) / .03) ** 2)[..., None])
            if ax == 0: k = np.clip(1 - abs(v), 0, 1); q[..., 0] += sg * .0012 * (abs(u) > .98 * v * .9 + .1) * (v > 0) * k  # the folded flap at the side
            V.append((q + (0, 0, HB / 2 + .0012)).reshape(-1, 3)); F += [(b + i * 70 + j, b + i * 70 + j + 1, b + i * 70 + 71 + j, b + i * 70 + 70 + j) for i in range(69) for j in range(69)]
    K.mesh('paper', np.concatenate(V), F, pa, par=e); a, h = A / 2 + .0012, HB + .0022
    for r in (0, 1):
        L = [(-a, .0012), (-a, h), (a, h), (a, .0012)]; P = []
        for (x0, z0), (x1, z1) in zip(L, L[1:]): P += [(x0 + (x1 - x0) * k, z0 + (z1 - z0) * k) for k in np.linspace(0, 1, 40)[:-1]]
        P = np.array(P + [L[-1]]); rope(K, np.stack([P[:, 0], 0 * P[:, 0] + .0004, P[:, 1]], -1) if r == 0 else np.stack([0 * P[:, 0], P[:, 0], P[:, 1] + .0006], -1), .0011, co, e)
    u = np.linspace(0, 2 * math.pi, 60)
    for s, k in ((1, .4), (-1, 2.6)): rr = .024 * np.sin(u / 2); rope(K, np.stack([s * rr * np.cos(.5 * np.sin(u) + .3) * 1.1, .010 * np.sin(u) + s * .004, h + .003 + .013 * np.sin(u / 2) ** 2 + .003 * np.sin(u)], -1), .0010, co, e)
    for s in (1, -1): u2 = np.linspace(0, 1, 24); rope(K, np.stack([s * .034 * u2, -.026 * u2 - .004 * np.sin(5 * u2), h + .004 * np.sin(3 * u2) * (1 - u2) + .0004], -1), .0010, co, e)
    return e
def rope(K, P, r, m, par):
    P = np.array(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; B = np.cross(T, (.13, .21, .97)); B /= np.linalg.norm(B, axis=1)[:, None] + 1e-9; N = np.cross(B, T); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); an = np.linspace(0, 2 * math.pi, 11)[:-1]; tw = an[None] + (s / .004)[:, None]; R = r * (1 + .16 * np.cos(3 * an))[None]
    V = P[:, None] + R[..., None] * (B[:, None] * np.cos(tw)[..., None] + N[:, None] * np.sin(tw)[..., None]); return K.mesh('rope', V.reshape(-1, 3), [(i * 10 + j, i * 10 + (j + 1) % 10, i * 10 + 10 + (j + 1) % 10, i * 10 + 10 + j) for i in range(len(P) - 1) for j in range(10)], m, par=par)
def pen(K, L, w, m, par):
    """thick strokes of a marker, by hand"""
    g = np.random.default_rng(3); V, F = [], []
    for P in L:
        P = np.array(P, float); k = np.linspace(0, len(P) - 1, 24 * (len(P) - 1)); P = np.stack([np.interp(k, range(len(P)), P[:, i]) for i in (0, 1)], -1); P += .00035 * np.stack([np.sin(k * 5 + g.random() * 6), np.sin(k * 4 + g.random() * 6)], -1); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], -1); c = np.linspace(0, math.pi, 8)
        E = np.concatenate([P + N * w, [P[-1] + w * (T[-1] * math.sin(q) + N[-1] * math.cos(q)) for q in c], (P - N * w)[::-1], [P[0] - w * (T[0] * math.sin(q) + N[0] * math.cos(q)) for q in c]]); b = len(V); V += [(x, 0, z) for x, z in E]; F.append(tuple(range(b, b + len(E))))
    return K.mesh('ink', V, F, m, par=par)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#c9b4c8', .42); K.box('wall', (6, .1, 5), tile(K, 'wall', 'white_plaster_02', 1.4, '#a14a72', rough=.95, bump=.9), 0, loc=(0, .85, 1.2)); K.box('floor', (6, 5, .05), tile(K, 'floor', 'brown_planks_03', 1.2, '#a88f80', rough=.7), 0, loc=(0, -1.5, -.745)); K.area((-.9, -.5, 1.1), (.15, .8, .25), .7, 7., '#ffe6cc'); wd = tile(K, 'wood', 'old_wooden_floor_01', .62, '#d8c3a8', rough=.6, bump=.8, sat=.75); K.box('table', (1.4, .52, .030), wd, .004, loc=(EDGE + .7, .06, -.015)); K.box('leg', (.05, .05, .7), wd, .003, loc=(EDGE + .06, -.13, -.37)); K.box('rail', (1.2, .022, .07), wd, .002, loc=(EDGE + .7, -.155, -.066))
    window(K, (0, 0, .06), (-.52, -.60, .50), (.62, .52), (2, 2), 6.2, '#ffe0b0', .010, 2.6, .030); K.area((.8, -.8, .6), (0, 0, .05), .8, 3.0, '#ffd9c0')
    pa = K.mat('kraft', '#b98a55', .8, bump=(210, .22, .0007)); co = K.mat('string', '#efe3c8', .9); S['g'] = [gift(K, XL, 4, pa, co), gift(K, XR, 4, pa, co)]; S['g'][1].rotation_euler[2] = 0
    card = K.mat('card', '#f7efdd', .85, bump=(300, .2, .0004)); ink = K.mat('ink', '#14100e', .5); S['t'] = []
    for i, e in enumerate(S['g']):
        # the tag hangs from the string at the upper front edge; its loop is the line it turns around
        h = K.empty('hang', (.0, -A / 2 - .0032, HB - .004), par=e); rope(K, [(0, .002, .002), (0, -.001, -.002), (0, -.0006, -.008), (0, 0, -.0145)], .0007, co, h); w, l, c = TW / 2, TL, .011; O = [(-w + c, -.010), (w - c, -.010), (w, -.010 - c), (w, -l), (-w, -l), (-w, -.010 - c)]; q = K.empty('turn', par=h); K.mesh('tag', [(x, d, z) for d in (-.0004, .0004) for x, z in O], [tuple(range(6))[::-1], tuple(range(6, 12))] + [(j, (j + 1) % 6, 6 + (j + 1) % 6, 6 + j) for j in range(6)], card, smooth=False, par=q); z0 = -l
        r = K.lathe('ring', [(.0016, -.0006), (.0030, -.0006), (.0030, .0006), (.0016, .0006), (.0016, -.0006)], K.mat('eyelet', '#b98a3e', .3, 1.), 24, loc=(0, 0, -.0155), rot=(math.pi / 2, 0, 0), par=q)
        if i == 0:
            Z = lambda x, z: (-x, z0 + z)  # written on the side that is turned away; read from there
            o = pen(K, [[Z(-.0185, .010), Z(-.0170, .036), Z(-.0100, .019), Z(-.0030, .036), Z(-.0012, .010)], [Z(.0175, .036), Z(.0050, .035), Z(.0055, .0105), Z(.0185, .011)], [Z(.0056, .0235), Z(.0150, .024)], [Z(-.0185, .0050), Z(.0185, .0056)]], .0017, ink, q); o.location.y = .00052
        S['t'].append((h, q))
    S['motes'] = motes(K, ((-.3, -.3, .0), (.3, .4, .45)), 60, .00045); S['cam'] = K.cam(60, 5.); return S
def turn(t, T0, sg, seed):
    """the tag twists on its string: trembles, goes round once to its other side, swings past it, and comes to rest"""
    u = t - T0; tr = (.16 * math.sin(2.3 * t + seed) + .10 * math.sin(5.1 * t + 2 * seed)) * (1 if u < 0 else .45)
    return tr + (0 if u < 0 else sg * math.pi * (1 - math.exp(-u / .42) * (math.cos(5.2 * u) + .30 * math.sin(5.2 * u))))
CAM = [(0, (.03, -.60, .150), (.0, 0, .066), 56, 5.), (T1 - .5, (.0, -.55, .125), (-.03, 0, .070), 58, 5.), (T2 - .2, (.05, -.54, .120), (.035, 0, .070), 58, 5.), (W.a(3) + .4, (.0, -.92, .185), (-.036, 0, .052), 56, 6.), (TIP + 1.1, (.0, -.92, .185), (-.036, 0, .052), 56, 6.), (DURATION, (.045, -.58, .140), (.055, 0, .062), 57, 6.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; gust = .35 * math.exp(-((t - .4) / .5) ** 2) + .5 * math.exp(-((t - T1) / .5) ** 2) + .5 * math.exp(-((t - T2) / .5) ** 2) + .9 * ease(TIP - .8, TIP + .3, t) * (1 - ease(TIP + 1.6, TIP + 3., t))
    for j, (h, q) in enumerate(S['t']): q.rotation_euler = (0, 0, turn(t, (T1, T2)[j], (1, -1)[j], j * 2.)); h.rotation_euler = (-.05 - .16 * gust * (.7 + .3 * math.sin(9 * t + j)), .24 * gust * (.8 + .35 * math.sin(8 * t + 1.3 * j)) + .03 * math.sin(2.9 * t + j), 0)
    # the light one: it slides in three little pushes to the edge, tips round it and falls
    e = S['g'][0]; x0, xe = XL, EDGE - .012; sl = .34 * ease(TIP - .7, TIP - .35, t) + .33 * ease(TIP - .2, TIP + .12, t) + .33 * ease(TIP + .25, TIP + .6, t); c = x0 + (xe - x0) * sl; u = t - TIP - .55; e.rotation_mode = 'XYZ'
    if u <= 0: rk = .05 * max(0, math.sin(math.pi * (sl * 3 % 1))) * (sl > .01) * (sl < .99); e.rotation_euler = (0, 0, .10 * sl); e.location = (c, 0, .0)
    else:
        a = min(1.15, .030 * (math.exp(5.6 * min(u, 1)) - 1)); ua = math.log(1.15 / .030 + 1) / 5.6; px, pz = EDGE, 0.; r = np.array((c - px, 0.)); ca, sa = math.cos(-a), math.sin(-a); lx = r[0] * math.cos(a); lz = -abs(r[0]) * math.sin(a) if r[0] < 0 else r[0] * math.sin(a); f = max(0, u - ua); w = 5.6 * 1.18; e.rotation_euler = (0, -(a + w * f), .10); e.location = (px + lx - .30 * f - .02 * a, 0, pz + lz - .7 * f - 4.9 * f * f)
    for o in [e] + list(e.children_recursive): o.hide_render = bool(u > 1.6)
    S['motes'](t + 1.2 * gust); shoot(S, CAM, t, .10, focus=(0, -A / 2, .06))
