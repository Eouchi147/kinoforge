"""One Line, "Whoever hides a fault" (Sahih Muslim 2699): somebody's bicycle has left a track in the snow, at the blue hour. It wobbles, there is a big hole where the rider fell, and it goes on to the door of a house: anyone who comes by can see it. It snows. The track grows soft, shallow, and is gone. Then we see that the one who came by and watched has left a crooked track too, and the snow covers that one as well. (No footprints: the words are the Prophet's.)"""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-hide', lead=1.35, gap=.45, wait={0: .3, 2: .9, 4: .9}, top=True, up=255, srcy=196, logo=285, src=1); DURATION = W.dur
SETTINGS = {'samples': 44, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .85}
YH = 8.6; DOOR = (-.55, YH)
def ride(P, wob, seed):
    """the two wheels of a bicycle along a path, the front one steering: two thin lines that cross and part. wob = how much the rider sways, along the way (0..1)"""
    q = smooth(np.c_[np.array(P, float), np.zeros(len(P))], 900)[:, :2]; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], -1); w = np.interp(d / d[-1], *zip(*wob)); s = np.sin(d * 2.9 + seed) + .5 * np.sin(d * 5.3 + 2 * seed)
    return q + N * (w * s * .5)[:, None], q + N * (w * np.sin(d * 2.9 + seed - .75) * .34)[:, None]
THEIRS = ride([(-.62, -1.2), (-.42, .4), (-.12, 1.7), (.10, 3.4), (-.05, 5.2), (-.42, 7.0), (-.55, 8.1)], [(0, .10), (.12, .22), (.27, .40), (.33, .30), (.42, .10), (.6, .07), (1, .04)], 1.); FELL = [(.20, 2.02, .75, .23, .10, .075), (.02, 1.78, 1.9, .10, .065, .060), (.38, 2.34, .3, .085, .055, .05), (.47, 2.10, 1.2, .06, .045, .04), (-.08, 2.16, -.35, .24, .018, .035)]
OURS = ride([(.95, -1.4), (.62, -.4), (.46, .45), (.62, 1.35), (1.25, 2.3), (2.4, 3.1)], [(0, .05), (.5, .12), (1, .05)], 3.)
NR, NC = 900, 620; v_ = np.linspace(0, 1, NR); Y0, Y1 = -.75, 9.4; YR = (Y0 + 1.55) * ((Y1 + 1.55) / (Y0 + 1.55)) ** v_ - 1.55; UC = np.linspace(-1, 1, NC); X, Y = np.meshgrid(UC, YR); X = X * (.95 + .58 * (Y - Y0)) + .10
BASE = .085 * (noise(X * .55 + 20, Y * .55 + 20, 3, 3) - .5) + .020 * (noise(X * 2.6 + 20, Y * 2.6 + 20, 8, 3) - .5) + .0035 * (noise(X * 22 + 40, Y * 22 + 40, 9, 3) - .5) + .10 * np.clip((Y - 7.4) / 1.4, 0, 1) ** 2 * (1 - np.exp(-((X - DOOR[0]) / .55) ** 2)) + .05 * np.clip(np.abs(X - .1) - 1.6, 0, 3)
def press(L, fell=None):
    """what the wheels have done to the snow: the sharp groove with its rim and tread, and the soft one that is left when it has half filled; and the hole where somebody fell"""
    from scipy.spatial import cKDTree
    D, S_ = np.zeros_like(X), np.zeros_like(X); P = np.c_[X.ravel(), Y.ravel()]; W_ = np.zeros_like(X)
    for q in L:
        k = cKDTree(q); d, j = k.query(P, distance_upper_bound=.16); m = np.isfinite(d); d = np.where(m, d, 1.).reshape(X.shape); u = (np.where(m, j, 0) * .0115).reshape(X.shape); d = d + .005 * (noise(X * 40 + 60, Y * 40 + 60, 12, 3) - .5)
        dep = .046 * np.clip(.5 - (d - .021) / .014, 0, 1) - .003 * (np.sin(u * 2 * math.pi / .03) > .1) * (d < .014); rim = .011 * np.exp(-((d - .040) / .013) ** 2) * (1 + 1.6 * (noise(X * 26 + 9, Y * 26 + 9, 14, 3) - .5)); D = np.where(d < .11, np.minimum(D, -dep) + rim * (D > -.01), D); S_ = np.minimum(S_, -.034 * np.clip(.5 - (d - .03) / .07, 0, 1) ** 1.6)
    for x, y, a, l, w_, dp in fell or ():  # where somebody fell: side, knee, elbow, hand, and the groove of the handlebar
        c, s = math.cos(a), math.sin(a); u = (X - x) * c + (Y - y) * s; w = -(X - x) * s + (Y - y) * c; r = np.hypot(u / l, w / w_) + (.7 * (noise(X * 7 + 3 + x, Y * 7 + 3, 17, 4) - .5)) * min(1, w_ / .06); h = np.clip(1.1 - r, 0, 1) ** .6; D = np.minimum(D, -dp * h * (.7 + .6 * noise(X * 13 + 3, Y * 13 + 3, 18, 3))) + .24 * dp * np.exp(-((r - 1.3) / .2) ** 2) * noise(X * 9 + 1, Y * 9 + 1, 19, 3) * (D > -.012); S_ = np.minimum(S_, -.7 * dp * np.clip(1.25 - r, 0, 1) ** 1.3)
    return D, S_
A_, B_ = press(THEIRS, FELL), press(OURS); T1, T1E = W.b(0) + .1, W.a(2) + 1.0; T2, T2E = W.a(2) + 1.5, W.a(3) + 2.0
def ground(t):
    """the snow comes down everywhere at the same pace; first the sharp edges go, then the depth. (Whoever watches comes after three seconds, out of the picture)"""
    Z = BASE.copy()
    for (D, S_), a, b in ((A_, T1, T1E), (B_, T2, T2E))[:1 if t < 3 else 2]: k = np.clip((t - a) / (b - a) + .16 * (noise(X * 1.7 + 5, Y * 1.7 + 5, 21, 3) - .5) * (0 < (t - a) / (b - a) < 1), 0, 1); k = k * k * (3 - 2 * k); e = np.clip(1 - k * 1.35, 0, 1); Z += D * e + S_ * (1 - e) * (1 - k) ** 1.15
    return Z
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); w = K.world('#3d62a4', .62)
    n, l = w.node_tree.nodes, w.node_tree.links; c = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], x.inputs[0]); l.new(ramp(n, l, x.outputs[2], [(0, '#8f9fc4'), (.10, '#6d86bd'), (.35, '#35589c'), (1, '#16305f')]), n['Background'].inputs[0])
    def snow(n, l, p):
        c = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 230; a.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], a.inputs[0]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .45; b.inputs['Distance'].default_value = .003; l.new(a.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
        v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 330; l.new(c.outputs['Object'], v.inputs[0]); q = n.new('ShaderNodeSeparateXYZ'); l.new(v.outputs['Color'], q.inputs[0]); k = math_(n, l, 'GREATER_THAN', q.outputs[0], .985); f = math_(n, l, 'LESS_THAN', v.outputs['Distance'], .28); g = math_(n, l, 'MULTIPLY', k, f); l.new(math_(n, l, 'MULTIPLY', g, .9), p.inputs['Metallic']); l.new(ramp(n, l, g, [(0, .62), (1, .10)]), p.inputs['Roughness'])
    sn = K.mat('snow', '#eef3fc', .62, tex=snow, Subsurface_Weight=.35, Subsurface_Radius=(.010, .016, .028), Subsurface_Scale=.6); S['g'] = K.grid('ground', X, Y, ground(0), sn); far = K.box('far', (60, 60, .1), sn, 0, loc=(0, YH + 32, -.02))
    wl = tile(K, 'wall', 'worn_plaster_wall', 1.9, '#8c93a8', rough=.95, bump=1.2); wd = tile(K, 'door', 'blue_painted_planks', 1.15, '#5f8a86', rough=.6, bump=1.2); bm = tile(K, 'beam', 'weathered_brown_planks', .9, '#6d5a4c', rough=.8); st = tile(K, 'stone', 'rock_boulder_dry', .8, '#8d8f98', rough=.95)
    dx, hw, hh = DOOR[0], .50, 2.02; x0, x1, zt = -3.1, 2.3, 2.75
    for a, b, z0, z1 in ((x0, dx - hw, -.2, zt), (dx + hw, x1, -.2, zt), (dx - hw, dx + hw, hh, zt)): K.box('wall', (b - a, .4, z1 - z0), wl, .01, loc=((a + b) / 2, YH + .2, (z0 + z1) / 2))
    o = K.box('door', (hw * 2, .06, hh), wd, .004, loc=(dx, YH + .16, hh / 2), rot=(0, 0, 0)); o.data.transform(mathutils.Matrix.Rotation(0, 4, 'Z'))
    for a in (-1, 1): K.box('jamb', (.11, .16, hh + .1), bm, .01, loc=(dx + a * (hw + .03), YH + .02, hh / 2))
    K.box('lintel', (hw * 2 + .4, .20, .16), bm, .012, loc=(dx, YH, hh + .08)); K.box('step', (1.3, .42, .16), st, .02, loc=(dx, YH - .18, .03)); K.lathe('knob', [(0, -.05), (.022, -.045), (.030, -.03), (.022, -.012), (.010, 0)], K.mat('br', '#c79a45', .3, 1.), 30, loc=(dx + .36, YH + .13, 1.02), rot=(math.pi / 2, 0, 0) if False else (-math.pi / 2, 0, 0))
    K.box('win', (.74, .05, .9), K.mat('pane', '#e8a45a', .3, emit=.9), 0, loc=(1.15, YH - .005, 1.45))
    for a in (-.37, 0, .37): K.box('bar', (.05, .07, .98), bm, .004, loc=(1.15 + a, YH - .02, 1.45))
    for a in (-.45, .45): K.box('bar', (.80, .07, .05), bm, .004, loc=(1.15, YH - .02, 1.45 + a))
    def heap(name, a, b, y, z, dep, h, seed): u, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 1, 14)); e = np.clip(np.minimum(u, 1 - u) * (b - a) / .12, 0, 1) ** .5; r = .8 + .4 * noise(u * (b - a) * 3 + 3, u * 0 + 3, seed, 3); K.grid(name, a + (b - a) * u, y - dep * np.sin(math.pi * v * .5 + 0) * (1 if True else 0) * r, z + h * np.cos(math.pi * v * .5) * r * e - .02 * v, sn)
    heap('s', .72, 1.58, YH + .02, .96, .12, .09, 2); heap('s', dx - hw - .2, dx + hw + .2, YH + .02, hh + .16, .14, .09, 5)
    u, v = np.meshgrid(np.linspace(x0 - .35, x1 + .35, 130), np.linspace(0, 1, 60)); r = .75 + .5 * noise(u * 1.4 + 9, v * 2 + 9, 6, 4); K.grid('roof', u, YH - .55 + 3.0 * v - .02, zt - .28 + 1.5 * v + .30 * r * np.clip(v / .06, 0, 1) ** .5, sn); K.box('eave', (x1 - x0 + .7, .7, .08), bm, .01, loc=((x0 + x1) / 2, YH - .22, zt - .20), rot=(.46, 0, 0)); K.box('chim', (.5, .5, 1.2), st, .02, loc=(1.3, YH + 1.7, 3.55)); K.box('chims', (.56, .56, .16), sn, .06, loc=(1.3, YH + 1.7, 4.22))
    me = prop(K, 'wooden_lantern_01'); k = .62; L = (dx + .86, YH - .20, 1.66); q = K.add('lantern', me, loc=(L[0], L[1], L[2] - .14)); q.scale = (k,) * 3; q.visible_shadow = False; tube(K, 'hook', smooth([(L[0], YH, 2.12), (L[0], YH - .12, 2.16), (L[0], L[1], 2.10), (L[0], L[1], 1.86)], 30), .008, K.mat('hook', '#15120f', .6, .8), 10); fl = K.mesh('fl', [(L[0] + r_ * math.cos(a), L[1] + r_ * math.sin(a), L[2] + z) for z, r_ in ((-.05, .012), (-.02, .030), (.02, .026), (.06, .004)) for a in np.linspace(0, 6.283, 14, endpoint=False)], tube_f(4, 14), K.mat('flame', '#ff9d3c', .5, emit=60.)); fl.visible_shadow = False; S['L'] = K.point(L, 92., '#ff9a48', .05); K.point((L[0], L[1] - .25, L[2]), 6., '#ff9a48', .05)
    g = np.random.default_rng(9)
    for i in range(26):  # bare trees behind the house, only shapes
        bx, by = g.uniform(-9, 10), YH + g.uniform(5, 13); hgt = g.uniform(3.2, 5.6); tr = K.mat('tree', '#1d2740', .9) if i == 0 else K.D.materials['tree']; tube(K, 'trunk', smooth([(bx, by, 0), (bx + g.normal(0, .15), by, hgt * .5), (bx + g.normal(0, .4), by, hgt)], 20), np.linspace(.11, .012, 20), tr, 7)
        for j in range(16): z = hgt * g.uniform(.3, .95); a = g.uniform(0, 6.283); ln = (hgt - z) * .55 + .3; tube(K, 'br', smooth([(bx, by, z), (bx + .5 * ln * math.cos(a), by + .5 * ln * math.sin(a), z + .35 * ln), (bx + ln * math.cos(a), by + ln * math.sin(a), z + .85 * ln)], 8), np.linspace(.03, .005, 8), tr, 5, False)
    fk = K.mat('flake', '#f2f6ff', .8, emit=.16, Subsurface_Weight=.0); d0 = K.lathe('f', [(0, -.5), (.8, -.35), (1, 0), (.8, .35), (0, .5)], fk, 8); d0.hide_render = True; N = 900; S['fk'] = (np.c_[g.uniform(-1, 1, N), g.random(N) ** 1.4, g.random(N)], g.uniform(.0022, .0048, N), g.uniform(0, 6.283, (N, 2)), g.uniform(.75, 1.2, N)); S['fo'] = [K.add('flake', d0.data) for _ in range(N)]; K.area((-5, -3, 4), (0, 2, 0), 3., 60., '#8fb0ea'); S['cam'] = K.cam(40, 1.2); return S
CAM = [(0, (-.10, .60, .80), (-.12, 1.72, .0), 42, 2.0), (.35, (-.10, .57, .82), (-.12, 1.80, .02), 42, 2.0), (1.75, (-.12, .05, 1.16), (-.10, 2.6, .30), 38, 1.6), (W.b(0), (-.12, .0, 1.18), (-.08, 2.7, .33), 38, 1.6), (W.a(2) - .6, (-.02, -.35, 1.22), (.02, 3.0, .44), 37, 1.6), (W.a(2) + 1.2, (.42, -.95, 1.38), (.50, 2.8, .46), 35, 1.6), (W.a(3) + 1.8, (.40, -1.0, 1.40), (.36, 2.9, .52), 35, 1.6), (W.end, (.14, -1.0, 1.34), (.0, 3.2, .62), 36, 1.6), (W.dur, (.13, -.99, 1.34), (.0, 3.2, .62), 36, 1.6)]; SHIFT = lambda t: mix(mix(mix(.10, .40, ease(.2, 1.9, t)), .475, ease(3.1, 4.5, t)), .31, ease(9.6, 12., t))
def frame(bpy, ctx, S, i, t):
    K = S['K']; V = np.stack([X, Y, ground(t)], -1); setv(S['g'].data, V); P, r, ph, vz = S['fk']; q = keys(t, (0, .30), (W.b(0), .55), (W.a(1) + 1., 1.), (W.a(3), 1.), (W.end - .5, .16)); y = -.85 + 9.2 * P[:, 1]; hz = 1.1 + .8 * (y + 1.); z = np.mod(P[:, 2] * hz - 1.05 * vz * t, hz); x = P[:, 0] * (.35 + .62 * (y + 1.)) + .06 * np.sin(1.3 * t + ph[:, 0]) + .10 * np.mod(P[:, 2] * hz - 1.05 * vz * t, hz) + .05; y = y + .05 * np.sin(1.1 * t + ph[:, 1])
    for j, (o, a, b, c, s) in enumerate(zip(S['fo'], x, y, z, r)): o.location = (a, b, c); o.scale = (s * (1 + .10 * b),) * 3; o.hide_render = bool(j / len(r) > q or c < .02)
    S['L'].data.energy = 92 * (1 + .04 * nz(t, 3)); shoot(S, CAM, t, SHIFT(t), focus=(0, mix(1.7, 2.6, ease(0, W.b(0), t)), 0), sway=2.5)
