"""One Line, "One body" (Sahih al-Bukhari 6011): small lamps float apart on dark water. A drop puts one of them nearly out. The ring it makes reaches every other lamp; they burn higher, and come."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-body', lead=.9, logo=1310, src=2); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .8}
DROP = 1.05; G = np.random.default_rng(12); RB = .037; C_ = .17
P0 = np.array([(0, 0)] + [(.180 * math.cos(a) * 1.05, .180 * math.sin(a)) for a in np.radians((64, 128, 197, 236, 338))] + [(.35 * math.cos(a), .36 * math.sin(a)) for a in np.radians((38, 80, 112, 150, 182, 207, 318, 355))]) + np.r_[np.zeros((1, 2)), G.uniform(-.022, .022, (13, 2))]
def pack():
    """where they end: as close as bowls can lie, each on its own side"""
    q = P0 * np.r_[1, np.full(5, .46), np.full(8, .45)][:, None]
    for _ in range(900):
        q[1:] -= .006 * q[1:]
        for i in range(14):
            for j in range(i): d = q[i] - q[j]; L = np.hypot(*d) + 1e-9; o = 2 * RB + .0015 - L; k = d / L * o * .5; (q.__setitem__(i, q[i] + k * (1 if j else 2)), j and q.__setitem__(j, q[j] - k)) if o > 0 and i else None
    return q
P1 = pack(); T0 = W.a(1) + .9 + G.uniform(0, 1.5, 14) + .7 * (np.hypot(*P0.T) > .26); T1 = W.a(3) + .2 + G.uniform(-.9, .3, 14)
def at(i, t): k = ease(T0[i] - 1., T1[i], t); return P0[i] * (1 - k) + P1[i] * k + (.0035 * math.sin(.5 * t + i), .003 * math.sin(.43 * t + 2 * i))
def wave(x, y, t):
    """height of the water: a breath of air, the ring of the drop, and the trembling of the one that was hit"""
    z = .00030 * np.sin(31 * x + 17 * y + 1.7 * t) + .00026 * np.sin(-23 * x + 34 * y + 1.9 * t + 1) + .00016 * np.sin(61 * x - 40 * y + 3.1 * t + 2) + .00012 * np.sin(83 * x + 71 * y - 3.6 * t); r = np.hypot(x, y) + 1e-6
    for d, A in ((0, .0050), (.55, .0026), (1.2, .0018), (2.1, .0014), (3.2, .0011), (4.4, .0009)):
        u = t - DROP - d
        if u > 0: s = r - C_ * u; z = z + A * np.exp(-(s / (.022 + .006 * u)) ** 2) * np.cos(2 * math.pi * s / .040) / np.sqrt(1 + r / .05) * math.exp(-u / 4.5)
    return z
gx, gy = np.linspace(-.75, .75, 430), np.linspace(-.75, .95, 480); X, Y = np.meshgrid(gx, gy)
def sky(K):
    """the last blue of the evening; the water gets more of it than the eye does, or it would be a black hole"""
    w = K.world('#1d3357', .2); n, l = w.node_tree.nodes, w.node_tree.links; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].color = lin('#d98a5a'); e[1].color = lin('#14284e'); e.new(.16).color = lin('#7a7f9c'); e.new(.42).color = lin('#34598f'); b = n['Background']; l.new(r.outputs[0], b.inputs[0]); p = n.new('ShaderNodeLightPath'); m = n.new('ShaderNodeMath'); m.operation = 'MULTIPLY_ADD'; m.inputs[1].default_value = .62; m.inputs[2].default_value = .16; l.new(p.outputs['Is Glossy Ray'], m.inputs[0]); l.new(m.outputs[0], b.inputs[1])
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); sky(K); st = tile(K, 'st', 'stone_floor', .9, '#8c93a0', bump=1.2)
    for s, l in (((3.4, .30, .20), (0, 1.10, -.02)), ((.30, 3.4, .20), (.90, 0, -.02)), ((.30, 3.4, .20), (-.90, 0, -.02))): K.box('rim', s, st, .012, loc=l)
    K.box('floor', (8, 4, .1), tile(K, 'fl', 'cobblestone_floor_08', 1.4, '#6f7788', bump=1.2), 0, loc=(0, 3.2, -.06)); None
    S['w'] = K.grid('water', X, Y, X * 0, K.mat('wat', '#030a12', .03, IOR=2.05)); K.area((-1.4, 1.9, 1.7), (0, .1, 0), .7, 9., '#86a8e0').visible_glossy = False
    clay = K.mat('clay', '#6a2d17', .78, bump=(150, .5, .0012)); oil = K.mat('oil', '#c98222', .08, Transmission_Weight=.4, IOR=1.46); S['E'] = []; S['C'] = []
    for i in range(14):
        e = K.empty('lamp', (*P0[i], 0)); e.scale = (1, 1, 1); K.lathe('bowl', [(0, -.010), (.016, -.010), (.026, -.004), (.034, .008), (.037, .0165), (.0358, .0178), (.0340, .0165), (.030, .008), (.022, .000), (0, -.002)], clay, 72, par=e); K.lathe('oil', [(0, .0085), (.0304, .0085)], oil, 60, par=e)
        c = Candle(K, (0, 0, .002), .0125, .0135, 21 + i, .20, .66)
        for o in (c.body, c.fo, c.L, c.L2, next(q for q in K.D.objects if q.name.startswith('wick') and q.parent is None)): o.parent = e
        S['E'].append(e); S['C'].append(c)
    S['drop'] = K.lathe('drop', [(0, -.0034), (.0024, -.0026), (.0034, 0), (.0026, .0026), (.0011, .0052), (0, .0068)], clear(K, 'dw', '#ffffff', 1.33), 32); S['spl'] = [K.add('spl', S['drop'].data) for _ in range(16)]; S['sv'] = [(G.uniform(.10, .32), a, G.uniform(.28, .62), G.uniform(.16, .5)) for a in np.linspace(0, 6.28, 16, endpoint=False) + G.uniform(-.2, .2, 16)]
    n = S['C'][0].fo.data.materials[0].node_tree.nodes; S['red'] = n['Emission']; S['smoke'] = Smoke(K, (0, 0, .030), DROP + .05, DROP + 1.7, .05); S['cam'] = K.cam(50, 2.8); return S
CAM = [(0, (.05, -.40, .175), (.0, 0, .020), 50, 2.8), (DROP + .8, (.04, -.41, .19), (0, 0, .018), 50, 2.8), (W.a(1) + 2.0, (.02, -.80, .52), (0, .05, .0), 43, 3.6), (W.a(2) + 2.5, (.0, -.74, .47), (0, .02, .0), 46, 3.6), (W.a(4) + 1., (-.01, -.56, .33), (0, -.004, .012), 47, 3.2), (DURATION, (-.03, -.53, .30), (0, -.004, .012), 47, 3.2)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; setv(S['w'].data, np.stack([X, Y, wave(X, Y, t)], -1)); hurt = 1 - .80 * ease(DROP - .03, DROP + .30, t) + .80 * ease(W.b(3) - .6, W.a(4) + 1.6, t)
    for q, (e, c) in enumerate(zip(S['E'], S['C'])):
        x, y = at(q, t); z = float(wave(np.float64(x), np.float64(y), t)); dx = float(wave(x + .02, y, t) - wave(x - .02, y, t)) / .04; dy = float(wave(x, y + .02, t) - wave(x, y - .02, t)) / .04; hit = math.exp(-(t - DROP) / .7) * math.sin(13 * (t - DROP)) if q == 0 and t > DROP else 0
        e.location = (x, y, z - .004 * hit); e.rotation_euler = (dy * 1.5 + .10 * hit, -dx * 1.5, .4 * q); r = math.hypot(*P0[q]); u = t - DROP - r / C_; near = 1 + .42 * ease(0, .8, u) - .16 * ease(W.a(4), W.end, t); d = -np.array([x, y]) / (math.hypot(x, y) + 1e-6) if q else np.zeros(2)
        a = .4 * q; lean_ = .9 * ease(0, 1.2, u) * (1 - ease(T1[q] - .5, T1[q] + 1, t)) if q else 0; w = (d[0] * math.cos(a) + d[1] * math.sin(a)) * lean_ + 1.5 * math.exp(-(max(0, u) / .35) ** 2) * (u > 0) * (q > 0) * .5
        c.burn(t + 1.7 * q, (hurt * (1 + (.30 * nz(t * 1.3, 4) if hurt < .6 else 0)) if q == 0 else near), wind=w)
    k = ease(DROP, DROP + .5, t) * (1 - ease(W.b(3) - .6, W.a(4) + 1.2, t)); g = S['red'].inputs[0].links[0].from_node.color_ramp.elements; base = ((.02, .06, .5), (.25, .12, .10), (1., .50, .12), (1., .74, .32), (1., .46, .10), (1., .24, .03))
    for el, b in zip(g, base): el.color = (b[0], b[1] * (1 - .72 * k), b[2] * (1 - .8 * k), 1)
    S['C'][0].L.data.color = lin('#ffb873')[:3] if k < .01 else tuple(np.array(lin('#ffb873')[:3]) * (1, 1 - .6 * k, 1 - .7 * k)); u = DROP - t; S['drop'].location = (.004, 0, .034 + 4.9 * max(0, u) ** 2 * .55); S['drop'].scale = (1, 1, 1 + .8 * min(1, max(0, u) * 4)); S['drop'].hide_render = u < 0; v = t - DROP
    for o, (h, a, vz, s) in zip(S['spl'], S['sv']): z = .030 + vz * v - 4.9 * v * v; o.hide_render = bool(v < 0 or z < 0); o.location = (h * v * math.cos(a), h * v * math.sin(a), z); o.scale = (s, s, s * .8)
    S['smoke'].draw(t); shoot(S, CAM, t, mix(-.13, -.235, ease(1.5, 5, t)))
