"""One Line, "Gentleness makes everything beautiful" (Sahih Muslim 2594): white sand on an old iron tray that hangs from three ropes, in firelight. The ropes are pulled, back and forth: the sand leaps and lies there in ugly heaps. The pull lets go; a soft hum goes through the iron, as a quiet voice does, and the sand walks by itself into a rose. One hard pull, and it is gone. (Real: Chladni's figures. The sand gathers where the plate is still.)"""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-gentle', lead=.6, gap=.4, wait={1: .3, 2: .6, 3: .9, 4: 1.3}, logo=1320, src=1); DURATION = W.dur
SETTINGS = {'samples': 52, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .8}
RT = .150; N = 30000; FPS, SUB = 24, 3; RG = .00074
SOFT, HARD, AGAIN = W.word(1, 'gentle') + .3, W.word(3, 'turns') - .25, W.a(4) + 1.2
PULLS = [x for x in np.arange(.25, SOFT - 1.1, 1.18)] + [HARD, HARD + .62]  # when the ropes are torn at
def modes():
    from scipy.special import jv
    k = np.linspace(-1, 1, 640); x, y = np.meshgrid(k, k); r = np.hypot(x, y); a = np.arctan2(y, x) + .2; O = []
    for z in (jv(8, 18 * r) * np.cos(8 * a) + .45 * jv(0, 18 * r), .8 * jv(0, 15 * r) + jv(8, 15 * r) * np.cos(8 * a) - jv(16, 25 * r) * np.cos(16 * a)): z = z / np.abs(z[r < 1]).max(); gy, gx = np.gradient(z, k[1] - k[0]); O.append((z, gx, gy))
    return O
def tray(t):
    """where the tray is and how it leans: thrown up at each pull, and falling back into its ropes"""
    z = ax = ay = 0.
    for j, p in enumerate(PULLS):
        u = t - p
        if u > 0: z += (.030 if p < HARD else .040) * math.exp(-u / .16) * math.sin(min(math.pi, u / .16 * math.pi / 2 + .0)) + .007 * math.exp(-u / .28) * math.sin(22 * u); s = 1 if j % 2 else -1; k = math.exp(-u / .42) * math.sin(15.5 * u); ax += .095 * s * k * math.cos(1.3 * j); ay += .095 * s * k * math.sin(1.3 * j + .8)
    return z, ax + .004 * math.sin(1.1 * t), ay + .004 * math.sin(.9 * t + 1)
class Sand:
    def __init__(s): s.M = modes(); s.reset()
    def reset(s):
        g = s.g = np.random.default_rng(6); r = RT * .90 * np.sqrt(g.random(N)); a = g.uniform(0, 2 * math.pi, N); s.p = np.stack([r * np.cos(a), r * np.sin(a)], -1); s.z = np.zeros(N); s.v = np.zeros((N, 3)); s.i = 0; s.u = g.random(N); s.heap(3.); s.big = g.random(N) * .5 + .75
    def field(s, q, j): k = np.clip(((q / RT + 1) / 2 * 639).astype(int), 0, 639); return [m[k[:, 1], k[:, 0]] for m in s.M[j]]
    def heap(s, amount):
        """a hard hand leaves the sand in lumps"""
        g = np.random.default_rng(int(s.i) + 40); X, Y = s.p.T; ph = g.uniform(0, 90, 4); f = lambda e: noise(X * 34 + ph[0] + e[0], Y * 34 + ph[1] + e[1], int(s.i) % 97 + 3, 4); e = .02; dx, dy = f((e, 0)) - f((-e, 0)), f((0, e)) - f((0, -e)); s.p += amount * np.stack([dx, dy], -1) * .055 + g.normal(0, .0012, (N, 2))
    def step(s):
        g = np.random.default_rng(90000 + s.i); t = s.i / FPS / SUB; dt = 1 / FPS / SUB
        for q in PULLS:
            if q <= t < q + dt: a = g.uniform(0, 6.283); up = g.random(N) < .92; s.v[up] = np.stack([g.normal(.10 * math.cos(a), .11, up.sum()), g.normal(.10 * math.sin(a), .11, up.sum()), np.abs(g.normal(.52, .24, up.sum()))], -1); s.z[up] += 1e-5; s.fresh = True
        fly = s.z > 0; s.v[fly, 2] -= 9.81 * dt; s.p[fly] += s.v[fly, :2] * dt; s.z[fly] += s.v[fly, 2] * dt; land = fly & (s.z <= 0); s.z[land] = 0; s.v[land] = 0
        k = [ease(SOFT, SOFT + 1.0, t) * (t < HARD), .75 * ease(AGAIN, AGAIN + 2.2, t)]
        for j, a in enumerate(k):
            if a > 0: z, gx, gy = s.field(s.p, j); q = gx * gx + gy * gy + 9.; m = ~fly; d = -np.stack([z * gx / q, z * gy / q], -1) * RT * 2.3 * a * dt + g.normal(0, 1, (N, 2)) * (np.abs(z) * .020 + .0011)[:, None] * a * math.sqrt(dt); s.p[m] += d[m]
        r = np.hypot(*s.p.T); o = r > RT * .955; s.p[o] *= (RT * .955 / r[o])[:, None]; s.i += 1
        if any(q + .34 <= t < q + .34 + dt for q in PULLS): s.heap(2.2)
    def at(s, t):
        n = int(round(t * FPS * SUB))
        if n < s.i: s.reset()
        while s.i < n: s.step()
        B = 150; h, _, _ = np.histogram2d(s.p[:, 1], s.p[:, 0], bins=B, range=[[-RT, RT]] * 2)
        from scipy.ndimage import gaussian_filter
        h = gaussian_filter(h, .8) * (math.pi * RG ** 2 * .72) / (2 * RT / B) ** 2 * RG * 2; k = np.clip(((s.p / RT + 1) / 2 * B).astype(int), 0, B - 1); lay = np.minimum(h[k[:, 1], k[:, 0]], .010); hum = max(ease(SOFT, SOFT + .8, t) * (t < HARD), .7 * ease(AGAIN, AGAIN + 2., t)); j = 0 if t < HARD else 1; z = np.abs(s.field(s.p, j)[0]); q = np.random.default_rng(700 + n); hop = hum * z * np.abs(q.normal(0, .0026, N)) * (s.z <= 0); return np.c_[s.p, RG * .8 + s.u * lay + s.z + hop]
def iron(n, l, p):
    a, _ = mask_nodes(n, l, 30, 9, .65); b, _ = mask_nodes(n, l, 7, 5, .6); s = math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', a, .6), math_(n, l, 'MULTIPLY', b, .4)); l.new(ramp(n, l, s, [(.36, '#10151c'), (.52, '#1d2630'), (.62, '#3a2a22'), (.72, '#6b3a20')]), p.inputs['Base Color']); l.new(ramp(n, l, s, [(.4, .34), (.66, .8)]), p.inputs['Roughness']); l.new(ramp(n, l, s, [(.52, .9), (.68, .1)]), p.inputs['Metallic'])
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#33507a', .40); K.box('wall', (7, .1, 4), tile(K, 'wall', 'peeling_painted_wall', 1.5, '#a08468', rough=.8, bump=1.2), 0, loc=(0, 1.55, 1.2)); K.point((1.25, .95, -.30), 34., '#ff8a3c', .08); K.box('floor', (6, 6, .1), tile(K, 'floor', 'stone_floor', .9, '#7d7468', rough=.75, bump=1.4), 0, loc=(0, 0, -.62)); ir = K.mat('iron', '#1d2630', .5, .8, tex=iron, bump=(140, .35, .0006)); T = S['t'] = K.empty('tray'); K.lathe('plate', [(0, -.0030), (.146, -.0030), (.1535, -.0020), (.1590, .0040), (.1620, .0125), (.1636, .0132), (.1640, .0118), (.1612, .0030), (.1550, -.0045), (.146, -.0060), (0, -.0060)][::-1], ir, 200, par=T); K.lathe('top', [(0, 0), (.1500, 0), (.1545, .0012), (.1600, .0125)], ir, 200, par=T)
    rp = K.mat('rope', '#b08a55', .9, bump=(500, .7, .0008), tex=lambda n, l, p: l.new(ramp(n, l, mask_nodes(n, l, 160, 5, .6)[0], [(.35, '#7c5a30'), (.7, '#c9a46c')]), p.inputs['Base Color'])); S['A'] = [np.array((.1625 * math.cos(a), .1625 * math.sin(a), .0128)) for a in np.radians((90, 210, 330))]; br = K.mat('ring', '#a97c34', .3, 1.); S['rp'] = []
    for a in S['A']: tube(K, 'eye', [(a[0] * 1.012 + .0075 * math.cos(q) * a[0] / .1625, a[1] * 1.012 + .0075 * math.cos(q) * a[1] / .1625, a[2] + .0050 + .0075 * math.sin(q)) for q in np.linspace(0, 6.283, 28)], .0014, br, 10, False, par=T); S['rp'].append(K.mesh('rope', np.zeros((70 * 21, 3)) + np.arange(70 * 21)[:, None] * 1e-6, tube_f(70, 21), rp)); K.lathe('knot', [(0, -.007), (.006, -.005), (.0078, 0), (.006, .005), (0, .007)], rp, 24, loc=tuple(a * (1.05, 1.05, 1) + (0, 0, .015)), par=T)
    pc = S['pc'] = bpy.data.pointclouds.new('sand'); pc.resize(N); s = S['s'] = Sand(); r = pc.attributes.get('radius') or pc.attributes.new('radius', 'FLOAT', 'POINT'); r.data.foreach_set('value', (RG * s.big).astype(np.float32)); sm = K.mat('sand', '#f1e8d6', .85, tex=lambda n, l, p: (lambda i: l.new(ramp(n, l, i.outputs['Random'], [(0, '#cbb692'), (.5, '#efe5cf'), (1, '#fffaf0')]), p.inputs['Base Color']))(n.new('ShaderNodeObjectInfo'))); pc.materials.append(sm); S['po'] = K.add('sand', pc, par=T)
    S['fire'] = [K.point((x, y, z), 0, c, .05) for x, y, z, c in ((.95, .30, .16, '#ff9a4e'), (.90, .16, .24, '#ffbd7c'))]; K.area((-.5, .5, 1.3), (0, 0, 0), .5, 8., '#9dbdf0'); g = np.random.default_rng(5); fm = K.mat('ember', '#ff6a1c', .6, emit=9.)
    S['motes'] = motes(K, ((-.3, -.3, -.2), (.3, .3, .4)), 40, .0004); S['cam'] = K.cam(50, 3.5); return S
CAM = [(0, (.08, -.48, .20), (0, 0, .015), 44, 3.2), (SOFT, (.03, -.47, .30), (0, 0, .004), 44, 3.6), (W.a(2) + .2, (.0, -.36, .47), (0, 0, 0), 46, 4.), (HARD - .8, (-.03, -.16, .575), (0, 0, 0), 46, 4.), (HARD + 1.4, (-.05, -.33, .47), (0, 0, 0), 45, 3.6), (W.end, (.0, -.24, .55), (0, 0, 0), 45, 4.), (W.dur, (.0, -.21, .56), (0, 0, 0), 45, 4.)]; SHIFT = -.24
def frame(bpy, ctx, S, i, t):
    K = S['K']; z, ax, ay = tray(t); T = S['t']; T.location = (0, 0, z); T.rotation_euler = (ax, ay, 0); M = np.array(mathutils.Euler((ax, ay, 0)).to_matrix()); S['pc'].attributes['position'].data.foreach_set('vector', S['s'].at(t).astype(np.float32).reshape(-1)); S['pc'].update_tag(); top = np.array((0, 0, .95)); sl = .020 * math.exp(-min([9.] + [max(0, t - q) for q in PULLS if t > q]) / .3) + .003
    for a, o in zip(S['A'], S['rp']): b = M @ (a * (1.05, 1.05, 1) + (0, 0, .016)) + (0, 0, z); u = np.linspace(0, 1, 70)[:, None]; P = b + (top - b) * u; n = np.array((-a[1], a[0], 0)) / .1625; P = P + n * (sl * np.sin(math.pi * u * 2) * math.sin(31 * t)) - np.array((a[0], a[1], 0)) * .10 * np.sin(math.pi * u) * (.25 if z > .008 else 1) * .4; setv(o.data, tube_v(P, .0042, 21, lobes=3, deep=.30, twist=np.linspace(0, 60, 70)))
    f = 1 + .22 * nz(t * .9, 1) + .12 * nz(t * 2.1, 4); S['fire'][0].data.energy = 30 * f; S['fire'][1].data.energy = 19 * (1 + .25 * nz(t * 1.1, 8)); S['fire'][0].location = (.95, .30 + .02 * nz(t, 3), .16 + .015 * nz(t, 6)); S['motes'](t); shoot(S, CAM, t, SHIFT, focus=(0, -.03, 0))
