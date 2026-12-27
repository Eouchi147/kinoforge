"""The Last Days, parts 7 to 10 (The young man who said no, The return of Jesus, The wall between two mountains, The morning the sun turns back): the places those films need and no other set has. Every place is a stage of its own, built the first time a shot asks for it. Nobody, no shadow of anybody, nothing that stands for anybody: places, weather, traces, things that were left; metres."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
import mathutils
import kit3d, heavens, lands
from kit3d import *
from heavens import Heavens, SKY
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': 0., 'max_bounces': 5, 'clamp_indirect': 4}; EACH = 10.
SHOTS, STEP, STAGES = {}, {}, {}
def V(n, stage, a, b, lens=(45, 47), stop=0, step=0, ex=0., **k):
    SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, k=k)
    if step: STEP[n] = step
def stage(f): STAGES[f.__name__] = f; return f
def load(name): q = importlib.util.spec_from_file_location('o2_' + name, f'{D}/{name}/blender.py'); M = importlib.util.module_from_spec(q); q.loader.exec_module(M); return M
OM = load('omens'); tube, ring, shaft, beam, dust, flame_, oil, sandal = (getattr(OM, q) for q in ('tube', 'ring', 'shaft', 'beam', 'dust', 'flame_', 'oil', 'sandal'))
def own(f, K, *a, **k):
    """tile or prop, from this set's own assets."""
    old = kit3d.__file__; kit3d.__file__ = os.path.join(H, 'kit3d.py')
    try: return f(K, *a, **k)
    finally: kit3d.__file__ = old
MINE = '../omens2/assets/'; sm = lands.sm; one = lands.one; unit = lambda v: np.array(v, float) / np.linalg.norm(v)
SKY.update(storm=(('#a8907a', '#8a7462', '#6a584a', '#4c4038', '#352d28'), '#d8bc9c', .9, .2, .30, 0, 0, .9), pearl=(('#d9b6a6', '#a9aec2', '#6f8fb8', '#3b6197', '#1b3a6b'), '#ffd2a8', 1., .30, .20, .02, .12, .9), blue=(('#7e93b8', '#4d6fa3', '#274a80', '#122c57', '#081833'), '#f2b48a', 1., .45, .13, .10, .5, .9), iron=(('#6b7178', '#4d565f', '#343d47', '#222a33', '#141a21'), '#9a8f84', .6, .0, .3, 0, 0, .8))
# ---- small things made once
def attr(o, name, a): q = o.data.attributes.new(name, 'FLOAT', 'POINT'); q.data.foreach_set('value', np.asarray(a, np.float32).reshape(-1)); return o
def setz(o, X, Y, Z): o.data.vertices.foreach_set('co', np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)); o.data.update()
def billow(X, Y, seed, oct=5, gain=.52):
    s, a, f, t = 0, 1., 1., 0
    for o in range(oct): s = s + a * np.abs(2 * noise(X * f + 3.7 * o, Y * f + 1.3 * o, seed + o, 1) - 1); t += a; a *= gain; f *= 2.07
    return s / t
def cells(X, Y, size, seed=1):
    """Distance to the nearest edge between cells that lie like cracked plates: 0 on the edge."""
    T = np.random.default_rng(seed).random((512, 512, 2)); x, y = X / size, Y / size; i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = np.full(X.shape, 9.), np.full(X.shape, 9.)
    for p in (-1, 0, 1):
        for q in (-1, 0, 1): t = T[(i + p) % 512, (j + q) % 512]; d = np.hypot(i + p + t[..., 0] - x, j + q + t[..., 1] - y); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
    return (b - a) * size
def domes(X, Y, size, seed=1):
    """Round heads side by side, as a cloud's or a cauliflower's: 1 on top of each, 0 in the creases."""
    T = np.random.default_rng(seed).random((512, 512, 3)); x, y = X / size, Y / size; i, j = np.floor(x).astype(int), np.floor(y).astype(int); m = np.zeros(X.shape)
    for p in (-1, 0, 1):
        for q in (-1, 0, 1): t = T[(i + p) % 512, (j + q) % 512]; d = np.hypot(i + p + t[..., 0] - x, j + q + t[..., 1] - y) / (.72 + .38 * t[..., 2]); m = np.maximum(m, np.sqrt(np.clip(1 - d * d, 0, 1)) * (.7 + .3 * t[..., 2]))
    return m
def look_nodes(m):
    n, l = m.node_tree.nodes, m.node_tree.links; N = lambda k, **kw: (lambda x: ([setattr(x, a, b) for a, b in kw.items()], x)[1])(n.new('ShaderNode' + k))
    mt = lambda op, a, b=None, c=None: (lambda x: ([l.new(q, x.inputs[i]) if hasattr(q, 'links') else setattr(x.inputs[i], 'default_value', q) for i, q in enumerate((a, b, c)) if q is not None], x.outputs[0])[1])(N('Math', operation=op))
    def rng(x, a, b, c=0., d=1., smooth=False): r = N('MapRange'); r.interpolation_type = 'SMOOTHSTEP' if smooth else 'LINEAR'; [setattr(r.inputs[q], 'default_value', v) for q, v in (('From Min', a), ('From Max', b), ('To Min', c), ('To Max', d))]; l.new(x, r.inputs[0]); return r.outputs[0]
    def mixc(f, a, b, how='MIX'): x = N('Mix', data_type='RGBA', blend_type=how); [l.new(q, x.inputs[i]) if hasattr(q, 'links') else setattr(x.inputs[i], 'default_value', lin(q) if isinstance(q, str) else q) for i, q in ((0, f), (6, a), (7, b))]; return x.outputs[2]
    return n, l, N, mt, rng, mixc
def at(N, name): x = N('Attribute'); x.attribute_name = name; return x.outputs['Fac']
def storm(K, name, R, hh, a0, a1, cols=('#2b211b', '#6b5645', '#c2a588'), n=(900, 220), seed=3, c=(0, 0), hz=None, soft=.46, puff=1., glow=.8, size=.42, sun=(-.7, -.4, .6), smooth=None, fine=(11, 5, .47)):
    """The front of a great dust storm that stands around c: round heads of dust one over the other, open at the top; its edges are soft, and light goes round inside it, so its shadows are never black."""
    t, s = np.meshgrid(np.linspace(a0, a1, n[0]), np.linspace(0, 1, n[1])); X = t * R / hh; wx, wy = X + .16 * (noise(X * 2.2, s * 2.2, seed, 3) - .5), s + .16 * (noise(X * 2.2 + 9, s * 2.2, seed + 1, 3) - .5); d = sum(a * domes(wx + 3.1 * i, wy * 1.1 + 1.7 * i, size * q, seed + i) for i, (a, q) in enumerate(((.62, 1.), (.32, .48), (.17, .23), (.08, .11)))) / 1.19; import cv2; d = cv2.GaussianBlur(d, (0, 0), smooth or n[1] / 100); d2 = cv2.GaussianBlur(d, (0, 0), n[1] / 26); tq = sm((s - .42) / .3); d = d * (1 - tq) + d2 * tq; big = noise(X * .7 + 4, s * .6, seed + 9, 3)
    top = .72 + .56 * noise(X * .8, X * 0 + 3, seed + 9, 4); r = R + hh * (.50 * s ** 1.5 - puff * (.36 * d + .55 * (big - .5)) * (.25 + .75 * np.sin(np.clip(s * 1.12, 0, 1) * math.pi) ** .7)); z = hh * top * s ** .94 + hh * .20 * (d - .5) * s; o = K.grid(name, c[0] + r * np.cos(t), c[1] + r * np.sin(t), z - hh * .02, None); attr(o, 'up', s); attr(o, 'hol', d)
    m = K.D.materials.new(name); m.use_nodes = True; nn, l, N, mt, rng, mixc = look_nodes(m); nn.remove(nn['Principled BSDF']); up, ho = at(N, 'up'), at(N, 'hol'); g = N('NewGeometry'); dt = N('VectorMath', operation='DOT_PRODUCT'); dt.name = 'SUN'; dt.inputs[1].default_value = tuple(unit(sun)); tc = N('TexCoord'); tn = N('TexNoise'); tn.inputs['Scale'].default_value = 7 / hh; fn = N('TexNoise'); fn.inputs['Scale'].default_value = fine[0] / hh; fn.inputs['Detail'].default_value = fine[1]; fn.inputs['Roughness'].default_value = fine[2]; l.new(tc.outputs['Object'], fn.inputs['Vector']); bp = N('Bump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = hh * .034; l.new(fn.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs[0], dt.inputs[0]); tn.inputs['Detail'].default_value = 8; tn.inputs['Roughness'].default_value = .62; l.new(tc.outputs['Object'], tn.inputs['Vector'])
    sh = mt('MULTIPLY', rng(dt.outputs['Value'], -.95, 1., 0, 1), rng(ho, .05, .8, .62, 1.)); sh = mt('ADD', mt('MULTIPLY', sh, rng(up, 0, .9, .62, 1.)), mt('ADD', mt('MULTIPLY', mt('SUBTRACT', tn.outputs['Fac'], .5), .50), mt('MULTIPLY', mt('SUBTRACT', fn.outputs['Fac'], .5), .30))); q = mixc(rng(sh, .10, .52, smooth=True), cols[0], cols[1]); q = mixc(rng(sh, .50, .95, smooth=True), q, cols[2]); e0 = N('Emission'); e0.name = 'E'; e0.inputs[1].default_value = glow; l.new(q, e0.inputs[0])
    lw = N('LayerWeight'); lw.inputs[0].default_value = .5; fa = rng(lw.outputs['Facing'], 1., 1 - soft * 2, smooth=True); al = mt('MULTIPLY', mt('ADD', mt('MULTIPLY', fa, rng(up, .55, .85, smooth=True)), rng(up, .85, .55, smooth=True)), rng(mt('ADD', up, mt('MULTIPLY', mt('SUBTRACT', fn.outputs['Fac'], .5), .9)), .97, .50, smooth=True)); out = e0.outputs[0]
    if hz: cd = N('CameraData'); e = N('Emission'); e.inputs[0].default_value = lin(hz[2]); e.inputs[1].default_value = glow; x = N('MixShader'); l.new(rng(cd.outputs['View Distance'], hz[0], hz[1], 0, hz[3]), x.inputs[0]); l.new(out, x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); out = x.outputs[0]
    tr = N('BsdfTransparent'); x = N('MixShader'); l.new(al, x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(out, x.inputs[2]); l.new(x.outputs[0], nn['Material Output'].inputs['Surface']); o.data.materials.append(m); o.visible_shadow = False; return o
def sole(u, v, s):
    """How far inside the sole of a sandal a point is (u across, v towards the toes; s: 1 right, -1 left); metres."""
    t = np.clip(v / .135, -1, 1); w = (.040 + .010 * t - .0055 * np.cos(t * 3.2)) * (1 - t * t) ** .30; return np.where(np.abs(v) < .135, w - np.abs(u + s * .009 * np.cos(v * 14) - .004 * s), -.05)
def press(ax, ay, Z, M, steps, deep=.026, mud=1., seed=5):
    """Feet that were here: every step is (x, y, turn, side); Z is the ground, M how much of the dark mud under the crust one sees."""
    for k, (x, y, a, s) in enumerate(steps):
        i0, i1 = np.searchsorted(ax, (x - .24, x + .24)); j0, j1 = np.searchsorted(ay, (y - .24, y + .24))
        if i1 - i0 < 3 or j1 - j0 < 3: continue
        X, Y = np.meshgrid(ax[i0:i1] - x, ay[j0:j1] - y); c, q = math.cos(a), math.sin(a); u, v = X * c + Y * q, -X * q + Y * c; r = .010 * (noise(X * 42 + k, Y * 42 + 3 * k, seed, 3) - .5); d = sole(u, v, s) + r; w = sm((d + .003) / .010); rim = np.exp(-((d + .012) / .010) ** 2) * (.4 + 1.2 * noise(X * 55 + k, Y * 55, seed + 1, 2)); dp = deep * (1 + .35 * sm((-v - .05) / .06) - .25 * np.exp(-((v + .01) / .04) ** 2))
        z = Z[j0:j1, i0:i1]; f = Z[j0:j1, i0:i1][w > .5]; base = f.mean() if f.size else z.mean(); Z[j0:j1, i0:i1] = z * (1 - w) + w * (base - dp + .006 * (noise(X * 60, Y * 60 + k, seed + 2, 3) - .5)) + .009 * rim * (1 - w); M[j0:j1, i0:i1] = np.maximum(M[j0:j1, i0:i1], w * mud * (.75 + .4 * noise(X * 30 + k, Y * 30, seed + 3, 3)))
def walk(p, a, n, stride=.70, wide=.085, r=None):
    """n steps from p along a (0: +y), the last two side by side."""
    q = []; d = np.array((-math.sin(a), math.cos(a))); e = np.array((math.cos(a), math.sin(a))); j = (lambda s: r.normal(0, s)) if r is not None else (lambda s: 0.)
    for i in range(n): s = 1 if i % 2 else -1; k = (n - 1 - i) if i < n - 1 else 0; k = 0 if i >= n - 2 else k - 1; c = np.array(p) - d * k * stride + e * s * wide + e * j(.02); q.append((c[0] + d[0] * j(.03), c[1] + d[1] * j(.03), a - s * .10 + j(.04), s))
    return q
PER = 32.4  # the plates of the salt repeat after so many metres; one drawing serves the colour, the light and the ground itself
def pn(x, y, n, seed, oct=4, gain=.5):
    r = np.random.default_rng(seed); s, a, t = 0, 1., 0
    for o in range(oct):
        k = n * 2 ** o; T = r.random((k, k)); u, v = x / PER * k, y / PER * k; i, j = np.floor(u).astype(int), np.floor(v).astype(int); u, v = u - i, v - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); g = lambda p, q: T[(j + q) % k, (i + p) % k]; s = s + a * ((g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v); t += a; a *= gain
    return s / t
def seams(x, y):
    """Dry salt: plates about a step wide, their edges pushed up into white seams, 0 to 1."""
    def cl(x, y, n, seed):
        T = np.random.default_rng(seed).random((n, n, 2)); q = PER / n; x, y = x / q, y / q; i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = np.full(x.shape, 9.), np.full(x.shape, 9.)
        for p in (-1, 0, 1):
            for o in (-1, 0, 1): t = T[(i + p) % n, (j + o) % n]; d = np.hypot(i + p + t[..., 0] - x, j + o + t[..., 1] - y); b = np.where(d < a, a, np.minimum(b, d)); a = np.minimum(a, d)
        return (b - a) * q
    wx, wy = x + .42 * (pn(x, y, 30, 41) - .5), y + .42 * (pn(x, y, 30, 42) - .5); lump = .35 + 1.1 * pn(x, y, 220, 43, 3); r = np.exp(-(cl(wx, wy, 25, 7) / .060) ** 1.3) * lump; r2 = np.exp(-(cl(wx, wy, 76, 8) / .022) ** 1.4) * lump * np.clip(pn(x, y, 24, 45, 3) * 2 - .7, 0, 1); return np.clip(r + .45 * r2, 0, 1.3)
def swell(x, y): return .14 * (noise(x * .10, y * .10, 44, 3) - .5)
def crust(x, y): r = seams(x, y); return swell(x, y) + .034 * r, r
def saltmat(K, name, hz=None, holes=0):
    """fine (a value of the mesh): 1 where the ground itself carries the seams, 0 where only the light on it does. holes: boxes cut out, where a finer piece lies."""
    if 'o2_seams' not in K.D.images: q = (np.arange(4096) + .5) / 4096 * PER; X, Y = np.meshgrid(q, q); K.image((np.clip(seams(X, Y) / 1.3, 0, 1)[::-1, :, None] * 255).repeat(3, 2).astype(np.uint8), 'o2_seams', True)
    m = K.mat(name, '#ffffff', .72, haze=hz, Specular_IOR_Level=.35); n, l, N, mt, rng, mixc = look_nodes(m); p = n['Principled BSDF']; tc = N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (1 / PER, 1 / PER, 1); l.new(tc.outputs['Object'], mp.inputs[0]); im = N('TexImage'); im.image = K.D.images['o2_seams']; l.new(mp.outputs[0], im.inputs[0]); se = im.outputs[0]
    a = N('TexNoise'); a.inputs['Scale'].default_value = .16; a.inputs['Detail'].default_value = 9; l.new(tc.outputs['Object'], a.inputs['Vector']); f = N('TexNoise'); f.inputs['Scale'].default_value = 130; f.inputs['Detail'].default_value = 4; l.new(tc.outputs['Object'], f.inputs['Vector'])
    q = mixc(rng(a.outputs['Fac'], .36, .66), '#e9e6e2', '#c6c0ba'); q = mixc(rng(se, .08, .7), q, '#ffffff'); md = mt('MULTIPLY', at(N, 'mud'), rng(f.outputs['Fac'], .25, .6, .75, 1.)); q = mixc(md, q, '#46382e'); l.new(q, p.inputs['Base Color']); l.new(rng(md, 0, 1, .72, .42), p.inputs['Roughness'])
    v = N('TexVoronoi'); v.inputs['Scale'].default_value = 55; l.new(tc.outputs['Object'], v.inputs['Vector']); h = mt('ADD', mt('MULTIPLY', f.outputs['Fac'], .6), mt('MULTIPLY', v.outputs['Distance'], .8)); b = N('Bump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .008; l.new(h, b.inputs['Height']); b2 = N('Bump'); b2.inputs['Distance'].default_value = .05; l.new(mt('SUBTRACT', 1., at(N, 'fine')), b2.inputs['Strength']); l.new(se, b2.inputs['Height']); l.new(b.outputs[0], b2.inputs['Normal']); l.new(b2.outputs[0], p.inputs['Normal'])
    if holes:
        sp = N('SeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); tot = None
        for i in range(holes):
            V_ = [N('Value') for _ in range(4)]
            for q_, w in zip(V_, 'abcd'): q_.name = f'HOLE{i}{w}'; q_.outputs[0].default_value = 9e5
            c = [q_.outputs[0] for q_ in V_]; ins = mt('MULTIPLY', mt('LESS_THAN', mt('ABSOLUTE', mt('SUBTRACT', sp.outputs['X'], c[0])), c[1]), mt('LESS_THAN', mt('ABSOLUTE', mt('SUBTRACT', sp.outputs['Y'], c[2])), c[3])); tot = ins if tot is None else mt('MAXIMUM', tot, ins)
        old = n['Material Output'].inputs['Surface'].links[0].from_socket; tr = N('BsdfTransparent'); x = N('MixShader'); l.new(tot, x.inputs[0]); l.new(old, x.inputs[1]); l.new(tr.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs['Surface'])
    return m
def holes(m, W, k):
    for i in range(k):
        x0, x1, y0, y1 = W[i] if i < len(W) else (9e5, 9e5, 9e5, 9e5)
        for w, v in zip('abcd', ((x0 + x1) / 2, (x1 - x0) / 2 - .10 if i < len(W) else 0, (y0 + y1) / 2, (y1 - y0) / 2 - .10 if i < len(W) else 0)): m.node_tree.nodes[f'HOLE{i}{w}'].outputs[0].default_value = v
# ---- part 7: the young man who said no
@stage
def eye(b, K):
    """A dust storm as high as a mountain comes up to the city of palms from every side, and stops. Over the city the sky is clear."""
    He = Heavens(K, 6000.); He.set('storm', toward=(-.8, -.25), sun=8., height=.75, sunc='#fff0d8', glow=.5, power=1.); r = np.random.default_rng(6); hz = (500, 2600, '#8a6b4e', .85)
    gy = lands.ground(K, 'o2_land', [('coast_sand_05', 2.6)], '#dcc6a4', haze=hz, bump=.7); road = lambda x, y: np.exp(-(np.minimum(np.abs(x - 6 * np.sin(y / 70)) / 3.2, 9)) ** 4) * (y < -96)
    fz = lambda x, y: 1.6 * (noise(x / 40, y / 40, 3, 5) - .5) * np.clip((np.hypot(x, y) - 90) / 60, 0, 1) - .45 * road(x, y); u = lands.lod(1000, 4200, 5.2); X, Y = np.meshgrid(u, u - 60); K.grid('o2_g', X, Y, fz(X, Y), gy)
    ry = np.linspace(-1200, -118, 700); q = np.linspace(-1, 1, 9)[:, None]; xr = 6 * np.sin(ry / 70) + q * 3.6 * (1 + .25 * (noise(ry / 9, ry * 0, 5, 3) - .5)); yr = np.repeat(ry[None], 9, 0); rm = lands.ground(K, 'o2_road', [('coast_sand_05', 3.)], '#ffffff', haze=hz, bump=.5, sat=.55); next(q_ for q_ in rm.node_tree.nodes if q_.type == 'HUE_SAT').inputs['Value'].default_value = 1.5; K.grid('o2_rd', xr, yr, fz(xr, yr) + .10 - .10 * q ** 4, rm)
    ad = tile(K, 'o2_adobe', 'plastered_wall_04', 5., '#f0dcc0', .95, 1.2, sat=.6); dk = K.mat('o2_dk', '#1a110b', .9); wood = K.mat('o2_wd', '#5b3d28', .8)
    def house(i):  # a clay house: a box with an edge around its roof, small openings, a door
        w, d, h = r.uniform(6, 11), r.uniform(6, 10), r.uniform(3.2, 6.4); P = [((w, d, h), (0, 0, h / 2))] + [((w, .35, .55), (0, s * (d / 2 - .17), h + .22)) for s in (-1, 1)] + [((.35, d, .55), (s * (w / 2 - .17), 0, h + .22)) for s in (-1, 1)]; v, f, mi = [], [], []
        def bx(s, c, k): j = len(v); v.extend([(c[0] + s[0] / 2 * a, c[1] + s[1] / 2 * b_, c[2] + s[2] / 2 * c_) for c_ in (-1, 1) for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); f.extend([tuple(j + z for z in q_) for q_ in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]); mi.extend([k] * 6)
        [bx(s, c, 0) for s, c in P]; bx((1.1, .12, 2.1), (r.uniform(-w / 4, w / 4), -d / 2, 1.05), 1)
        for z in ((1.9, h - 1.1) if h > 4.6 else (1.9,)):
            for x in np.arange(-w / 2 + 1.2, w / 2 - .9, r.uniform(1.7, 2.6)):
                if z > 2 or r.random() < .5: [bx((.5, .12, .7), (x, s * d / 2, z), 1) for s in (-1, 1)]
            for y in np.arange(-d / 2 + 1.4, d / 2 - 1, 2.4): [bx((.12, .5, .7), (s * w / 2, y, z), 1) for s in (-1, 1)]
        me = K.D.meshes.new('o2_h%d' % i); me.from_pydata([tuple(map(float, q_)) for q_ in v], [], f); me.materials.append(ad); me.materials.append(dk); me.polygons.foreach_set('material_index', np.array(mi, np.int32)); me.update(); return me
    HS = [house(i) for i in range(14)]; put = []
    for i in range(2600):
        rr = 92 * math.sqrt(r.random()); a = r.uniform(0, 6.283); x, y = rr * math.cos(a), rr * math.sin(a)
        if any((x - p) ** 2 + (y - q_) ** 2 < 11.2 ** 2 for p, q_ in put) or (abs(x) < 6 and y < 10) or math.hypot(x, y - 4) < 17: continue
        put.append((x, y)); K.add('o2_ho', HS[i % 14], loc=(x, y, -.1), rot=(0, 0, r.normal(0, .09) + r.integers(4) * math.pi / 2))
    RP = OM.load('r_palms'); tr, lf, dr = K.mat('o2_tr', '#7d6248', .95), K.mat('o2_lf', '#48603a', .55), K.mat('o2_dr', '#a98a55', .9); K.mat('date', '#b5712c', .4); PM = [RP.palm(K, 'o2_palm%d' % i, h, i + 3, tr, lf, dr) for i, h in enumerate((8., 10.5, 13.))]; K.D.materials['date'].name = 'o2_dt'
    # the yard in the middle, open and quiet
    for s, c in (((26, .7, 3.2), (0, 17.5, 1.6)), ((26, .7, 3.2), (0, -9.5, 1.6)), ((.7, 27.7, 3.2), (-13, 4, 1.6)), ((.7, 27.7, 3.2), (13, 4, 1.6))): K.box('o2_yw', s, ad, .05, loc=c)
    lr = K.mat('o2_leafroof', '#7d6a44', .95, bump=(3, .8, .05)); K.box('o2_yr', (25, 9, .4), lr, .05, loc=(0, 12.6, 3.3))
    for i in range(2300):
        a = r.uniform(0, 6.283); rr = r.uniform(96, 215) if i > 150 else r.uniform(20, 92); x, y = rr * math.cos(a), rr * math.sin(a) + (0 if i > 150 else 4)
        if abs(x) < 9 and y < 0 or (i > 150 and 108 < math.hypot(x, y) < 124) or (i <= 150 and any((x - p) ** 2 + (y - q_) ** 2 < 36 for p, q_ in put)) or r.random() > 1.25 - (rr - 96) / 130: continue
        s = r.uniform(.75, 1.15); o = K.add('o2_p', PM[i % 3], loc=(x, y, float(fz(np.array([x]), np.array([y]))[0]) - .1), rot=(r.normal(0, .05), r.normal(0, .05), r.uniform(0, 6))); o.scale = (s,) * 3
    WR = lambda a: 116 + 9 * np.sin(2 * a + 1.1) * np.clip(np.abs(((a + math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi) * 2, 0, 1) + 5 * np.sin(5 * a) * np.clip(np.abs(((a + math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi) * 2, 0, 1)
    A = np.linspace(-math.pi / 2 + .047, 1.5 * math.pi - .047, 97)  # the wall of the city, one gate to the road
    for i in range(96):
        p0, p1 = [np.array((WR(q_) * math.cos(q_), WR(q_) * math.sin(q_))) for q_ in (A[i], A[i + 1])]; dv = p1 - p0; L = float(np.hypot(*dv)); yw = math.atan2(dv[1], dv[0]); mid = (p0 + p1) / 2; K.box('o2_cw', (L + .6, 1.5, 6.4), ad, .08, loc=(*mid, 3.0), rot=(0, 0, yw)); [K.box('o2_cr', (1.0, .5, .8), ad, .04, loc=(*(p0 + dv * q_ + np.array((dv[1], -dv[0])) / L * .5), 6.5), rot=(0, 0, yw)) for q_ in (.1, .35, .6, .85)]
        if i % 8 == 0 and i: K.lathe('o2_tw', [(0, 0), (4.2, 0), (3.6, 8.6), (3.9, 8.8), (3.9, 9.8), (3.4, 9.8), (3.4, 9.), (0, 9.)], ad, 28, loc=(WR(A[i]) * math.cos(A[i]), WR(A[i]) * math.sin(A[i]), 0))
    for s in (-1, 1): K.box('o2_gt', (4.6, 5., 11), ad, .10, loc=(s * 5.4, -116, 5.4)); [K.box('o2_gc', (.9, .5, .9), ad, .04, loc=(s * 5.4 + q_, -118.2, 11.3)) for q_ in (-1.8, -.6, .6, 1.8)]
    K.box('o2_gl', (6.6, 4., 2.6), ad, .08, loc=(0, -116, 8.4)); K.box('o2_gd', (6.4, .3, 7.2), wood, .03, loc=(0, -115., 3.6)); K.area((0, -121, 9), (0, -116, 3), 4, 0)
    T = dict(He=He, st=storm(K, 'o2_storm', 760, 1000, -math.pi, math.pi, n=(1700, 340), seed=3, hz=(500, 3000, '#6a584a', .5))); T['base'] = storm(K, 'o2_skirt', 520, 80, -math.pi, math.pi, cols=('#4d3f34', '#8d7763', '#cbb499'), n=(1700, 50), seed=31, hz=(300, 1600, '#7a6858', .6), soft=.49, smooth=2.2, fine=(2.6, 3, .42), size=.9); T['v'] = []
    for i, (y, w, h, sc, d) in enumerate(((-500, 1500, 520, .0055, .80), (-430, 1200, 300, .008, .85), (-370, 1000, 150, .013, .85))): o, m = lands.veil(K, 'o2_veil%d' % i, w, h, (0, y, -6), ('#54412f', '#cfae8a'), sc, .30, .62, d, .55, (1, 1, 1.1), fade=.25); T['v'].append((o, m))
    return T
def mv_eye(T, K, k, u): T['st'].rotation_euler = (0, 0, .014 * u); T['base'].rotation_euler = (0, 0, .030 * u); [(setattr(o, 'hide_render', not k.get('dusty')), lands.blow(m, 6 * u + 2 * i, (3. + i, 0, .6), 1.5)) for i, (o, m) in enumerate(T['v'])]
def camp(K, i, x, y, z, w, d, h, a, n, wool, wood, band):
    """A long low tent of black goat hair: a ridge that hangs a little between its poles and comes down at both ends, the front open and dark, ropes to pegs in the ground."""
    c, s_, O = math.cos(a), math.sin(a), []; P = lambda u, v: (x + u * c - v * s_, y + u * s_ + v * c)
    rg = lambda u: h * (1 - .11 * (1 - np.cos(math.pi * (n - 1) * (u + 1))) / 2 * (np.abs(u) < 1)) * (1 - .38 * sm((np.abs(u) - .62) / .38))
    def top(u, v): e = np.where(v < 0, .66, .42) * h * (1 - .14 * sm((np.abs(u) - .7) / .3)); q = np.abs(v); return e + (rg(u) - e) * (1 - q ** 1.25) - .05 * h * np.sin(np.pi * q) + .02 * h * (noise(u * 5 + i, v * 4 + 3, 90 + i, 4) - .5)
    for k_, (v0, v1) in enumerate(((-1, -.52), (-.52, -.40), (-.40, .34), (.34, .46), (.46, 1))): u, v = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(v0, v1, 14)); O.append(K.grid('o2_ct', u * w / 2, v * d / 2, top(u, v), band if k_ % 2 else wool, loc=(x, y, z), rot=(0, 0, a)))
    q, t = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 8)); O.append(K.grid('o2_cb', q * w / 2, d / 2 * (1 + .10 * (1 - t)) + .06 * np.sin(q * 40 + i), top(q, q * 0 + 1) * t, wool, loc=(x, y, z), rot=(0, 0, a)))
    for e in (-1, 1): v, t = np.meshgrid(np.linspace(-.55, 1, 30), np.linspace(0, 1, 8)); O.append(K.grid('o2_cs', e * w / 2 * (1 + .05 * (1 - t)) + .05 * np.sin(v * 16), v * d / 2, top(v * 0 + e, v) * t, wool, loc=(x, y, z), rot=(0, 0, a)))
    for u in np.linspace(-.97, .97, n + 1): zt = float(top(np.array([u]), np.array([-1.]))[0]); O.append(K.lathe('o2_cp', [(0, 0), (.05, 0), (.045, zt), (0, zt)], wood, 8, loc=(*P(u * w / 2, -d / 2 + .03), z))); O.append(tube(K, 'o2_cr', [(*P(u * w / 2, -d / 2), z + zt), (*P(u * w / 2 * 1.03, -d / 2 - 1.35 * h), z)], .022, wood))
    return O
@stage
def salt(b, K):
    """The dry land outside: salt, white to the horizon, under the standing storm. The tents of a camp, one line of footprints, the ground trodden by a crowd, a crack, a sword."""
    He = Heavens(K, 6000.); r = np.random.default_rng(11); T = dict(He=He); hz = (260, 2600, '#8a7a6a', .9); sm_ = saltmat(K, 'o2_salt', hz); T['hz'] = sm_; T['wide'] = sw_ = saltmat(K, 'o2_saltw', hz, 3)
    k = lands.lod(1000, 5200, 8.4); X, Y = np.meshgrid(k, k); sp_ = np.maximum(np.gradient(X, axis=1), np.gradient(Y, axis=0)); fn = np.clip((.055 - sp_) / .025, 0, 1); T['plain'] = o = K.grid('o2_pl', X, Y, swell(X, Y) + .034 * seams(X, Y) * fn, sw_); attr(o, 'fine', fn); T['ringmud'] = np.clip((np.hypot(X, Y) - 5.) / 1.5, 0, 1) * np.clip((19 - np.hypot(X, Y)) / 5, 0, 1) * np.clip(noise(X * .8, Y * .8, 55, 5) * 1.5 - .35, 0, 1) * .55; attr(o, 'mud', X * 0)
    def patch(name, x0, x1, y0, y1, d, steps, deep=.026):
        ax, ay = np.arange(x0, x1, d), np.arange(y0, y1, d); X, Y = np.meshgrid(ax, ay); Z, R_ = crust(X, Y); M = Z * 0; press(ax, ay, Z, M, steps, deep); e = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Y - y0, y1 - Y)); w = sm(e / .12); o = K.grid(name, X, Y, Z - .008 * (1 - w), sm_); attr(o, 'fine', Z * 0 + 1); attr(o, 'mud', M); return o, None, (x0, x1, y0, y1)
    one_ = walk((0, 0), 0, 58, r=r); T['strip'] = patch('o2_strip', -.75, .75, -34, 1.6, .0115, one_)
    far = [(q[0] + .5 * math.sin((q[1] + 34) / 60) * min(1, max(0, -(q[1] + 30)) / 40), *q[1:]) for q in walk((0, -33.7), 0, 620, r=r)]  # the same line, further back: only its dark marks
    def marks(name, steps, lift=.012, size=1., n=18):
        a = np.linspace(-1, 1, n); v0 = a * .131 * size; w = (.040 + .010 * a - .0055 * np.cos(a * 3.2)) * (1 - a * a) ** .30 * size; out = np.concatenate([np.stack([w, v0], -1), np.stack([-w[::-1], v0[::-1]], -1)]); S_ = np.array([(q[0], q[1], q[2], q[3]) for q in steps]); c, s = np.cos(S_[:, 2]), np.sin(S_[:, 2]); px = S_[:, 0, None] + out[None, :, 0] * c[:, None] - out[None, :, 1] * s[:, None]; py = S_[:, 1, None] + out[None, :, 0] * s[:, None] + out[None, :, 1] * c[:, None]; pz = crust(S_[:, 0], S_[:, 1])[0]; pz = np.repeat(pz[:, None], 2 * n, 1) + lift; me = K.D.meshes.new(name); m = 2 * n
        me.from_pydata(np.stack([px, py, pz], -1).reshape(-1, 3), [], [tuple(range(i * m, i * m + m)) for i in range(len(S_))]); me.materials.append(mk); me.update(); return K.add(name, me)
    mk = K.mat('o2_mark', '#57463a', .5, bump=(60, .6, .006), haze=hz); T['far'] = marks('o2_far', far); T['on'] = marks('o2_on', walk((0, 46), 0, 64, r=r)[2:])
    # a crowd that stood round one place, two and two feet, all turned to the middle; and the coming and going behind it
    P = []; 
    for i in range(26000):
        a = r.uniform(0, 6.283); q = 5.4 + 14 * r.random() ** .80; x, y = q * math.cos(a), q * math.sin(a)
        if abs(x) < 1.0 and y < 0: continue
        P.append((x, y))
        if len(P) > 7200: break
    P = np.array(P); T0 = {}; keep = []
    for x, y in P:
        h = (int(math.floor(x / .47)), int(math.floor(y / .47)))
        if h in T0: continue
        T0[h] = 1; keep.append((x, y))
    st = []
    for x, y in keep:
        f = math.atan2(-x, y) + math.pi + r.normal(0, .22)
        for s in (-1, 1): st.append((x + s * .105 * math.cos(f), y + s * .105 * math.sin(f), f - s * .16 + r.normal(0, .06), s))
        if r.random() < .5: st.append((x + r.normal(0, .3), y + r.normal(0, .3), f + r.normal(0, .8), 1))
    inn = lambda q: 1.75 < q[0] < 7.05 and -12.25 < q[1] < -5.75; T['crowd'] = marks('o2_crowd', [q for q in st if not inn(q)], .010); near = [q for q in st if inn(q)]; T['crowdin'] = marks('o2_crowdin', near, .010); T['near'] = patch('o2_near', 1.6, 7.2, -12.4, -5.6, .0105, near, .022)
    T['next'] = patch('o2_next', -1.1, 1.1, -2.6, 2.2, .0085, one_[-6:] + [(-.085, .62, .10, -1), (.085, .62, -.10, 1)]); T['stand'] = patch('o2_stand', -1.1, 1.1, -2.6, 2.2, .0085, one_[-6:])
    # the crack: the same ground, and how far a point is from it
    X, Y = np.meshgrid(np.arange(-5, 5, .0125), np.arange(-3.6, 5.2, .0125)); Z, R_ = crust(X, Y); M = Z * 0; press(X[0], Y[:, 0], Z, M, one_[-8:]); path = .02 + .34 * (noise(X * .9 + 3, X * 0 + 2, 61, 5) - .5) * 2 * np.clip(np.abs(X) / .5, .25, 1) + .10 * (noise(X * 6, X * 0, 62, 4) - .5) + .05 * X; q = Y - path; e = np.minimum(np.minimum(X + 5, 5 - X), np.minimum(Y + 3.6, 5.2 - Y)); T['cr'] = (X, Y, Z - .008 * (1 - sm(e / .15)), q); o = K.grid('o2_crack', X, Y, Z, sm_); attr(o, 'fine', Z * 0 + 1); T['crmud'] = M; T['crack'] = o; attr(o, 'mud', M)
    wool, band = K.mat('o2_wool', '#2b211b', .98, bump=(60, .5, .004)), K.mat('o2_band', '#6a5542', .98, bump=(60, .5, .004)); pole = K.mat('o2_pole', '#3a2a1e', .9); T['tents'] = []
    for i in range(46):
        x, y = r.uniform(-95, 95), 95 + r.uniform(0, 95); x *= y / 120
        if any((x - p) ** 2 + (y - q_) ** 2 < 150 for p, q_ in T.setdefault('tp', [])): continue
        T['tp'].append((x, y)); T['tents'] += camp(K, i, x, y, float(crust(np.array([x]), np.array([y]))[0][0]), r.uniform(10, 17), r.uniform(5, 7), r.uniform(2.3, 3.0), r.uniform(-.4, .4), int(r.integers(2, 4)), wool, pole, band)
    T['tents'] += camp(K, 99, 4, 128, 0., 34, 13, 5.6, .10, 5, wool, pole, band)
    T['st'] = storm(K, 'o2_sstorm', 1150, 1250, -.35, math.pi + .35, n=(1300, 340), seed=8, hz=(500, 3600, '#6a584a', .5), glow=.56); T['sk'] = storm(K, 'o2_sskirt', 900, 110, -.35, math.pi + .35, cols=('#4d3f34', '#8d7763', '#cbb499'), n=(1300, 50), seed=31, hz=(300, 2600, '#7a6858', .6), soft=.49, smooth=2.2, fine=(2.6, 3, .42), size=.9, glow=.62)
    # the sword: a straight old blade, the guard bent down over it, the grip wrapped; whole, and broken
    stl = K.mat('o2_steel', '#aeb4ba', .22, 1, bump=(220, .12, .0004)); br = K.mat('o2_brass', '#a97c3f', .35, 1, bump=(90, .3, .001)); lea = K.mat('o2_grip', '#2b1a12', .7, bump=(120, .7, .002))
    def blade(par, x0, x1, jag0=None, jag1=None, bend=0., notch=()):
        n = 420; x = np.linspace(x0, x1, n); w = .0235 * np.clip((.86 - x) / .10, 0, 1) ** .55; w = np.where(x < .76, .0245 - .003 * x, np.minimum(w, .0225)); hw = np.stack([-w, -w * .42, -w * .25, w * 0, w * .25, w * .42, w]); th = np.stack([x * 0 + .0002, x * 0 + .0031, x * 0 + .0020, x * 0 + .0017, x * 0 + .0020, x * 0 + .0031, x * 0 + .0002]) * np.clip(w / .012, .12, 1); X_ = np.repeat(x[None], 7, 0).copy()
        for q, wd, dp in notch: hw[6] = np.where(np.abs(x - q) < wd, np.minimum(hw[6], w - dp * np.sqrt(np.clip(1 - ((x - q) / wd) ** 2, 0, 1))), hw[6]); th[6] += .0022 * np.exp(-((x - q) / wd) ** 2)
        if jag1 is not None: X_[:, -1] += np.array(jag1); X_[:, -2] += np.array(jag1) * .6
        if jag0 is not None: X_[:, 0] += np.array(jag0); X_[:, 1] += np.array(jag0) * .6
        up = bend * np.clip((X_ - x0) / (x1 - x0), 0, 1) ** 3
        for s in (-1, 1): K.grid('o2_bl', X_, hw, s * th + up, stl, par=par)
    def hilt(par):
        K.lathe('o2_gr', [(0, -.125), (.0135, -.120), (.0150, -.09), (.0128, -.06), (.0148, -.03), (.0140, 0), (0, 0)], lea, 48, rot=(0, math.pi / 2, 0), par=par).scale = (1, .8, 1); [ring(K, 'o2_wr', .0142, .0009, br, par=par, loc=(-.018 - .013 * i, 0, 0), rot=(0, math.pi / 2, 0)) for i in range(8)]
        K.lathe('o2_pm', [(0, -.016), (.013, -.013), (.0195, 0), (.013, .013), (0, .016)], br, 48, loc=(-.138, 0, 0), rot=(0, math.pi / 2, 0), par=par)
        tube(K, 'o2_gd', [(.034, -.052, 0), (.012, -.043, 0), (.004, -.022, 0), (.002, 0, 0), (.004, .022, 0), (.012, .043, 0), (.034, .052, 0)], .0062, br, par=par); [K.lathe('o2_gk', [(0, -.009), (.009, 0), (0, .009)], br, 24, loc=(.036, s * .053, 0), par=par) for s in (-1, 1)]
    zs = lambda x, y: float(crust(np.array([x]), np.array([y]))[0][0]); T['sw'] = K.empty('o2_sw', (.60, -.66, zs(.60, -.66) + .030)); T['sw'].rotation_euler = (.10, -.02, 2.90); T['whole'] = K.empty('o2_whole', par=T['sw']); hilt(T['whole']); blade(T['whole'], 0, .86); T['two'] = K.empty('o2_two', par=T['sw']); hilt(T['two']); J = (.012, -.004, .009, -.010, .004, .013, -.006); blade(T['two'], 0, .46, jag1=J, notch=((.21, .010, .009), (.30, .016, .013), (.385, .008, .007))); e = K.empty('o2_tip', (.545, .085, -.004), par=T['two']); e.rotation_euler = (-.06, .05, .52); blade(e, 0, .40, jag0=J, notch=((.05, .012, .008),)); 
    for i in range(16): K.mesh('o2_ch', [np.array(q) * r.uniform(.002, .006) * (1, 1, .3) for q in r.normal(0, 1, (4, 3))], [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)], stl, smooth=False, loc=(.50 + r.normal(0, .06), .05 + r.normal(0, .06), -.004), par=T['two'])
    T['cloud'] = K.grid('o2_cl', *np.meshgrid(np.linspace(-6000, 6000, 3), np.linspace(-6000, 6000, 3)), np.zeros((3, 3)), K.mat('o2_clm', '#000000', 1), loc=(0, 0, 900)); T['cloud'].visible_camera = T['cloud'].visible_diffuse = T['cloud'].visible_glossy = False
    m = shaft(K, 'o2_ray', '#ffe6bd', .10, 1.); T['rays'] = [beam(K, m, (x, y, 700), (.42, .30, -.62), 1050, w, (0, -6, 2)) for x, y, w in ((-700, 420, 120), (-480, 640, 70), (-250, 520, 150), (-60, 700, 60), (-880, 650, 90))]; return T
def mv_salt(T, K, k, u):
    on = k.get('on', 'strip far tents storm').split(); sh = lambda q, v: setattr(q, 'hide_render', not v); He = T['He']; calm = 'calm' in on
    if calm: He.set('dusk', toward=(.35, 1), sun=3.2, height=.13, sunc='#ffb27a', moon=.9, moonto=(-.5, .6, -.6)); hz = (120, 2600, '#7f86a0', .9)
    else: He.set('storm', toward=(-.9, .1), sun=k.get('sun', 6.), height=k.get('height', .34), sunc='#fff4e6', glow=.6, power=k.get('sky', .62)); hz = (260, 2600, '#8a7a6a', .9)
    heavens.haze(K, [T['hz'], T['wide'], K.D.materials['o2_mark']], *hz); W = []
    for n in ('strip', 'near', 'next', 'stand'): o, g, box = T[n]; sh(o, n in on); W += [box] if n in on else []
    sh(T['crack'], 'crack' in on); W += [(-5, 5, -3.6, 5.2)] if 'crack' in on else []
    holes(T['wide'], W, 3); T['plain'].data.attributes['mud'].data.foreach_set('value', (T['ringmud'] * ('crowd' in on)).astype(np.float32).reshape(-1))
    sh(T['far'], 'far' in on); sh(T['on'], 'go' in on); sh(T['crowd'], 'crowd' in on); sh(T['crowdin'], 'crowd' in on and 'near' not in on); [sh(q, 'tents' in on) for q in T['tents']]; sh(T['st'], not calm); sh(T['sk'], not calm); K.show(T['whole'], 'sword' in on); K.show(T['two'], 'broken' in on); [sh(q, 'rays' in on) for q in T['rays']]; sh(T['cloud'], 'cloud' in on)
    if 'crack' in on:
        X, Y, Z, q = T['cr']; f = ease(.05, .55, u) if k['way'] > 0 else 1 - ease(.12, .80, u); w = k.get('wide', .30) * f * (.35 + .65 * np.exp(-(X / 3.2) ** 2)); d = q - 0; s = np.sign(d); a = np.abs(d); near = np.exp(-(a / .5) ** 2); hw = w / 2; y = Y + s * hw * np.exp(-(a / 1.6) ** 2); lip = np.exp(-(a / .16) ** 2); crumb = .012 * (noise(X * 16, Y * 16, 71, 4) - .5) * lip; edge = 1 - np.clip(a / (.018 + .02 * noise(X * 9, Y * 9, 72, 2)), 0, 1); z = Z + (.045 * lip * f + crumb * min(1, f * 3 + .35)) - (.012 + .85 * f) * edge; setz(T['crack'], X, y, z); T['crack'].data.attributes['mud'].data.foreach_set('value', np.clip(T['crmud'] + edge * (f + .35) * 1.2 + .25 * lip * f, 0, 1).astype(np.float32).reshape(-1))
    if 'cloud' in on: E = k['shade'][1] + (k['shade'][0] - k['shade'][1]) * (1 - ease(.0, .80, u)) ** 3; T['cloud'].location = (0, E + 81 - 6000, 250)  # its shadow falls 81 m nearer than it stands
@stage
def gate(b, K):
    """Inside the gate of the city: two high leaves of old wood, a bar across them, dust in the cracks. Then one leaf stands open and the white land is there."""
    He = Heavens(K, 6000.); He.set('storm', toward=(-.9, .1), sun=7., height=.42, sunc='#fff4e6', glow=.6, power=.9); r = np.random.default_rng(4); ad = tile(K, 'o2_gadobe', 'plastered_wall_04', 1.9, '#c9a57e', .95, 1.6, sat=.7); wd = tile(K, 'o2_gwood', 'weathered_brown_planks', 1.6, '#8a6446', None, 1.6); bm = tile(K, 'o2_gbeam', 'wood_table_worn', 1.1, '#7a563a', None, 1.4); iron = K.mat('o2_giron', '#3d3833', .5, .85, bump=(70, .5, .002)); T = dict(He=He)
    # the passage: thick walls, an arch at its mouth, beams above
    a = np.linspace(0, math.pi, 60); W_, H_ = 1.62, 2.75; arch = [(-W_, 0)] + [(-W_ * math.cos(q), H_ + 1.25 * math.sin(q) ** .9) for q in a] + [(W_, 0)]; loop = [(-9, 0), (-9, 9), (9, 9), (9, 0)] + arch[::-1]; K.flat('o2_garch', [loop], .9, .02, ad, loc=(0, .62, 0), rot=(math.pi / 2, 0, 0))
    for s in (-1, 1): y, z = np.meshgrid(np.linspace(-9, .4, 160), np.linspace(0, 5.6, 110)); K.grid('o2_gwall', s * (2.35 + .05 * (noise(y * 1.2, z * 1.2, 5 + s, 5) - .5)) + 0 * y, y, z, ad)
    for y in np.arange(-8.6, .1, .62): K.lathe('o2_gb', [(0, -2.6), (.085, -2.6), (.075, 2.6), (0, 2.6)], bm, 14, loc=(0, y, 4.65 + r.normal(0, .015)), rot=(r.normal(0, .02), math.pi / 2, r.normal(0, .02)))
    K.box('o2_gceil', (5.4, 10, .2), ad, 0, loc=(0, -4.6, 4.85)); K.box('o2_gback', (5.4, .3, 6), ad, 0, loc=(0, -9.4, 3))
    ax, ay = np.arange(-2.4, 2.4, .012), np.arange(-7.2, .9, .012); X, Y = np.meshgrid(ax, ay); Z = .030 * (noise(X * 1.1, Y * 1.1, 3, 5) - .5) + .010 * (noise(X * 9, Y * 9, 4, 3) - .5); M = Z * 0; press(ax, ay, Z, M, walk((.42, .5), -.05, 12, r=r), .017); fm = tile(K, 'o2_gsand', 'coast_sand_05', 1.4, '#d9bd98', .95, 1.); K.grid('o2_gfl', X, Y, Z, fm); K.box('o2_gf2', (6, 4, .1), fm, 0, loc=(0, -8.8, -.07))
    # outside: the same white land, the same storm
    q = lands.lod(500, 4200, 6.); X, Y = np.meshgrid(q, np.concatenate([np.linspace(.75, 6, 120), np.geomspace(6.05, 5000, 200)])); g = swell(X, Y) - .06; sw_ = saltmat(K, 'o2_gsalt', (260, 2600, '#8a7a6a', .9)); K.grid('o2_gpl', X, Y, g, sw_); storm(K, 'o2_gstorm', 1150, 1250, .4, math.pi - .4, n=(700, 220), seed=8, hz=(500, 3600, '#6a584a', .5)); storm(K, 'o2_gskirt', 900, 110, .4, math.pi - .4, cols=('#4d3f34', '#8d7763', '#cbb499'), n=(700, 40), seed=31, hz=(300, 2600, '#7a6858', .6), soft=.49, smooth=2.2, fine=(2.6, 3, .42), size=.9)
    mk = K.mat('o2_gmark', '#57463a', .5, bump=(60, .6, .006)); v, f = [], []
    for x, y, an, sd in walk((-1.2, 60), .03, 84, r=r):
        if y < 1.1: continue
        t = np.linspace(-1, 1, 12); w = (.040 + .010 * t - .0055 * np.cos(t * 3.2)) * (1 - t * t) ** .3; P = np.concatenate([np.stack([w, t * .131], -1), np.stack([-w[::-1], t[::-1] * .131], -1)]); j = len(v); c, q_ = math.cos(an), math.sin(an); z = float(swell(np.array([x]), np.array([y]))[0]) - .045; v += [(x + p0 * c - p1 * q_, y + p0 * q_ + p1 * c, z) for p0, p1 in P]; f.append(tuple(range(j, j + 24)))
    K.mesh('o2_gmk', v, f, mk, smooth=False)
    # the leaves: planks, iron straps, nails; hinged at the sides
    T['lv'] = []
    for s in (-1, 1):
        h = K.empty('o2_gh', (s * 1.66, .12, 0)); T['lv'].append(h); x0 = np.linspace(0, 1.645, 7)
        for i in range(6): w = x0[1] - x0[0]; hh = 4.05; K.box('o2_gp', (hh, .085 + .008 * (i % 2), w - .008), wd, .007, loc=(-s * (x0[i] + w / 2), r.normal(0, .003), hh / 2 + .035), rot=(0, math.pi / 2, 0), par=h)
        for z in (.55, 1.72, 2.95): K.box('o2_gs', (1.60, .018, .115), iron, .004, loc=(-s * .82, -.058, z), par=h); [K.lathe('o2_gn', [(0, .016), (.010, .013), (.017, .004), (.019, 0)], iron, 20, loc=(-s * (.10 + .137 * i), -.067, z), rot=(math.pi / 2, 0, 0), par=h) for i in range(12)]
        br_ = K.empty('o2_gbr', (-s * 1.28, -.10, 1.28), par=h); [K.box('o2_gk', q_, iron, .005, loc=l, par=br_) for q_, l in (((.07, .16, .03), (0, -.04, -.115)), ((.07, .025, .17), (0, -.115, -.045)), ((.07, .02, .26), (0, .02, -.02)))]
    T['bar'] = K.box('o2_gbar', (2.55, .115, .165), bm, .014, loc=(0, -.155, 1.30)); T['lean'] = K.box('o2_gbar2', (.165, .115, 2.55), bm, .014, loc=(-1.98, -1.05, 1.25), rot=(.0, .13, .0))
    T['in'] = K.area((.0, -6.5, 3.9), (0, -1, 1.2), 1.6, 95, '#c9d2e6'); T['lampl'] = K.point((-1.75, -3.4, 1.98), 46, '#ff9f4a', .03); K.box('o2_gniche', (.02, .02, .02), iron, 0, loc=(-2.3, -3.4, 1.9)); o = oil(K, (-2.13, -3.4, 1.80), K.mat('o2_gclay', '#b5653f', .8), -.2)[0]; K.box('o2_gsh', (.30, .34, .05), bm, .01, loc=(-2.2, -3.4, 1.77)); T['out'] = K.area((0, 1.15, 2.1), (0, -3, .2), 2.6, 0, '#fff2e0', 3.6)
    m = shaft(K, 'o2_gray', '#ffeccc', .20, .9); T['slit'] = [beam(K, m, (.0, .02, z), (-.10, -1., -.42), 4.2, .16, (0, -7, 1.6)) for z in (3.4, 2.6, 1.9)]; m2 = shaft(K, 'o2_gray2', '#fff0d6', .10, .8); T['open'] = [beam(K, m2, (.70, .2, 2.6), (-.24, -1., -.55), 5., 1.6, (0, -7, 1.6))]; T['dust'] = dust(K, '#ffe6c4', 300, (-1.7, -5.0, .05), (1.7, -.2, 3.4), 3, .0017, 1.1); T['du0'] = tuple(T['dust'].location); return T
def mv_gate(T, K, k, u):
    o = ease(.04, .86, u) if k.get('open') else 0; T['lv'][1].rotation_euler = (0, 0, -1.50 * o + (0 if o else .0035 * math.sin(u * 37))); T['lv'][0].rotation_euler = (0, 0, .0035 * math.sin(u * 41 + 1) * (not k.get('open'))); T['bar'].hide_render = bool(k.get('open')); T['lean'].hide_render = not k.get('open'); T['out'].data.energy = 420 * o; [setattr(q, 'hide_render', True) for q in T['slit']]; [setattr(q, 'hide_render', o < .02) for q in T['open']]; T['open'][0].data.materials[0].node_tree.nodes['P'].outputs[0].default_value = .10 * o; T['dust'].location = (.10 * u, -.75 * u, -.12 * u); T['bar'].rotation_euler = (0, .003 * math.sin(u * 45), 0)
@stage
def kahf(b, K):
    """Chapter 18 open at its beginning, on a low stand by a window. One blade of sun goes down the page, verse after verse."""
    import json; from PIL import Image, ImageDraw, ImageFont
    J = json.load(open(os.path.join(H, 'kahf.json')))['ayat']; W, Hh = 1100, 1560; ar = lambda n: ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n)); F = ImageFont.truetype(os.path.join(D, '..', 'noor-films', 'fonts', 'amiri-quran-arabic-400-normal.woff2'), 44); kw = dict(font=F, direction='rtl', language='ar'); words = [w for i, t in enumerate(J) for w in t.split() + ['\u06dd' + ar(i + 1)]]; pages = []
    ln = lambda q: ImageDraw.Draw(Image.new('L', (8, 8))).textlength(q, **kw); sp = ln(' '); WW = W - 300; L, l = [], []
    for w in words:
        if l and sum(map(ln, l + [w])) + sp * len(l) > WW: L.append(l); l = [w]
        else: l.append(w)
    n = 13; T = {}
    for pg in range(2):
        im = Image.new('RGB', (W, Hh), (246, 238, 219)); d = ImageDraw.Draw(im)
        for q, c, wd in ((70, (38, 92, 84), 9), (86, (176, 134, 62), 5), (104, (38, 92, 84), 3)): d.rectangle((q, q, W - q, Hh - q), outline=c, width=wd)
        for i, l in enumerate(L[pg * n:pg * n + n]):
            gap = (WW - sum(map(ln, l))) / max(1, len(l) - 1); x = W - 150; y = 175 + i * 97
            for w in l: d.text((x, y), w, fill=(150, 104, 40) if w[0] == '\u06dd' else (28, 22, 18), anchor='ra', **kw); x -= ln(w) + gap
        pages.append(np.array(im))
    T['lines'] = len(L); K.world('#33445c', .42); wd = tile(K, 'o2_kw', 'dark_wood', .7, '#a06a44', .4, .7, .2); fl = tile(K, 'o2_kr', 'floral_jacquard', .9, '#8a4a3c', .95, 1.); K.box('o2_kf', (5, 5, .06), fl, 0, loc=(0, .4, -.03)); K.box('o2_kb', (6, .2, 4), tile(K, 'o2_kwall', 'white_plaster_02', 2.2, '#c9b496', .95, 1.), 0, loc=(0, 1.75, 1.9))
    e = K.empty('o2_ke', (0, .12, .265)); e.scale = (1.75,) * 3; e.rotation_euler = (.50, 0, 0); T['bk'] = e; OM.openbook(K, e, [OM.paperm(K, 'o2_kl', pages[1], (.135, .195)), OM.paperm(K, 'o2_kr2', pages[0], (.135, .195))])
    c_, s_ = math.cos(.5), math.sin(.5); at_ = lambda t, d: (.12 + t * c_ + d * s_, .265 + t * s_ - d * c_)  # the stand: a sloping board under the book, two legs, a small edge that holds it
    y, z = at_(0, .034); K.box('o2_kst', (.44, .42, .018), wd, .005, loc=(0, y, z), rot=(.5, 0, 0)); y, z = at_(-.212, .012); K.box('o2_kst', (.44, .016, .05), wd, .004, loc=(0, y, z), rot=(.5, 0, 0))
    for t in (-.13, .15): y, z = at_(t, .045); K.box('o2_kst', (.36, .02, z), wd, .004, loc=(0, y, z / 2))
    src = np.array((1.9, .35, 2.4)); to = np.array((.10, .12, .32)); dv = unit(to - src); L_ = b.data.lights.new('o2_ksun', 'SPOT'); L_.energy = 900; L_.color = lin('#ffd9a4')[:3]; L_.spot_size = math.radians(30); L_.spot_blend = .2; L_.shadow_soft_size = .012; o = K.add('o2_ksun', L_, loc=src); o.rotation_euler = mathutils.Vector(dv).to_track_quat('-Z', 'Y').to_euler(); up = unit(np.cross(np.cross(dv, (0, 1, 0)), dv)); sd = np.cross(dv, up); Mx = mathutils.Matrix((sd, up, -dv)).transposed().to_euler(); T['sh'] = []
    bk = K.mat('o2_kblack', '#000000', 1)
    for s in (-1, 1): q = K.box('o2_kgobo', (3., 1.2, .004), bk, 0, loc=src + dv * .9); q.rotation_euler = Mx; q.visible_camera = False; T['sh'].append((q, src + dv * .9, up, s))
    K.area((-1.4, -1.3, 1.6), (0, .1, .3), 1.1, 30, '#8fb0dc'); K.area((1.6, 1.0, 1.8), (0, .2, .3), .6, 34, '#ffd9a4'); dust(K, '#ffdca8', 70, (-.4, -.2, .4), (.8, .6, 1.3), 5, .0010, 1.2); return T
def mv_kahf(T, K, k, u):
    c = mix(*k.get('sweep', (.115, -.075)), u * .97 + .015); w = .020
    for q, p, up, s in T['sh']: q.location = p + up * (c + s * (w / 2 + .6))
# ---- part 8: the return of Jesus
def weld(K, name, objs, smooth=True):
    """Many small things made one, with all their materials, so that it can stand in a hundred places."""
    b = K.b; b.context.view_layer.update(); dg = b.context.evaluated_depsgraph_get(); V_, F_, M_, mats, n = [], [], [], [], 0
    for o in objs:
        if o.data is None: continue
        me = b.data.meshes.new_from_object(o.evaluated_get(dg)); v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); w = np.array(o.matrix_world); V_.append(v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]); mm = [mats.index(m) if m in mats else (mats.append(m) or len(mats) - 1) for m in me.materials]
        for q in me.polygons: F_.append(tuple(i + n for i in q.vertices)); M_.append(mm[q.material_index] if mm else 0)
        n += len(v) // 3; b.data.meshes.remove(me)
    me = K.D.meshes.new(name); me.from_pydata(np.concatenate(V_), [], F_); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', np.array(M_, np.int32)); me.polygons.foreach_set('use_smooth', np.full(len(F_), smooth)); me.update()
    for o in objs: b.data.objects.remove(o)
    return me
def stand(K, o): """A drawn outline that was set up as a wall: now its courses of stone lie level."""; return K.add('o2_up', weld(K, o.name, [o], False))
def stonehouse(K, name, r, wall, dark, lit, w, d, h, p=.3, roof=None):
    """A plain old house with a flat roof and an edge around it; a few of its windows are lit. Its own materials: wall, dark, lit."""
    v, f, mi = [], [], []
    def bx(s, c, k): j = len(v); v.extend([(c[0] + s[0] / 2 * a, c[1] + s[1] / 2 * b_, c[2] + s[2] / 2 * c_) for c_ in (-1, 1) for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); f.extend([tuple(j + z for z in q_) for q_ in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]); mi.extend([k] * 6)
    bx((w, d, h + 6), (0, 0, h / 2 - 3), 0); [bx((w + .1, .3, .6), (0, s * (d / 2 - .14), h + .25), 0) for s in (-1, 1)]; [bx((.3, d, .6), (s * (w / 2 - .14), 0, h + .25), 0) for s in (-1, 1)]
    if r.random() < .45: ww, hh = w * r.uniform(.35, .55), r.uniform(2.2, 2.9); bx((ww, d * .5, hh), (r.choice([-1, 1]) * (w - ww) / 2.3, 0, h + hh / 2), 0)
    for z in np.arange(1.7, h - .8, 2.9):
        for x in np.arange(-w / 2 + 1.1, w / 2 - .7, r.uniform(1.6, 2.3)):
            for s in (-1, 1):
                if r.random() < .8: bx((.62, .10, 1.05), (x, s * d / 2, z), 2 if r.random() < p else 1)
        for y in np.arange(-d / 2 + 1.2, d / 2 - .8, r.uniform(1.8, 2.5)):
            for s in (-1, 1):
                if r.random() < .8: bx((.10, .62, 1.05), (s * w / 2, y, z), 2 if r.random() < p else 1)
    me = K.D.meshes.new(name); me.from_pydata([tuple(map(float, q_)) for q_ in v], [], f); [me.materials.append(m) for m in (wall, dark, lit)]; me.polygons.foreach_set('material_index', np.array(mi, np.int32)); me.update(); return me
def rock(K, name, sets, tint, haze=None, bump=.8, sat=1.): return lands.ground(K, name, sets, tint, haze=haze, bump=bump, sat=sat)
@stage
def banks(b, K):
    """Two towns on the two sides of one river, before the same morning. The windows of the one are lit, then of the other; in the water their lights run together."""
    He = Heavens(K, 5000.); He.set('blue', toward=(.05, 1), moon=.9, moonto=(-.4, .7, -.6), glow=1.); hz = (120, 1700, '#7f95ba', .88); r = np.random.default_rng(5); T = dict(He=He)
    def ht(x, y): a = np.abs(x + 7 * np.sin(y / 90)); return -2.2 + 2.6 * sm((a - 15) / 5) + 74 * sm((a - 17) / 260) ** 1.25 * (.75 + .5 * noise(x / 90, y / 120, 4, 4)) + 160 * np.clip((y - 700) / 1200, 0, 1) * noise(x / 420 + 3, y / 420, 9, 7, ridge=True)
    q = lands.lod(900, 3600, 4.6); X, Y = np.meshgrid(q, q + 150); K.grid('o2_bk', X, Y, ht(X, Y), rock(K, 'o2_bkm', [('sandy_gravel', 5.), ('rocky_terrain_02', 60.)], '#a9a08c', hz)); w = K.mat('o2_bw', '#050b14', .055, bump=(.55, .22, .05), haze=(400, 2600, '#8a9dc0', .8), Specular_IOR_Level=.7); K.box('o2_river', (90, 5200, .02), w, 0, loc=(0, 2100, 0))
    wall = tile(K, 'o2_bwall', 'beige_wall_001', 4., '#c9bfae', .95, 1., sat=.6); dk = K.mat('o2_bdk', '#0d0f14', .8); T['lit'] = [K.mat('o2_blit%d' % i, '#ffb35e', 1, emit=6) for i in range(2)]; MS = [[stonehouse(K, 'o2_bh%d%d' % (s, i), r, wall, dk, T['lit'][s], r.uniform(7, 12), r.uniform(7, 10), r.choice([5.2, 6.4, 8.2, 9.4]), .42) for i in range(9)] for s in range(2)]; n = 0
    for s in (0, 1):
        put = []
        for i in range(5200):
            y = -40 + 760 * r.random() ** 1.25; d = 20 + 150 * r.random() ** 1.35; x = (-1 if s == 0 else 1) * d - 7 * math.sin(y / 90)
            if any((x - p) ** 2 + (y - q_) ** 2 < 118 for p, q_ in put[-900:]): continue
            put.append((x, y)); K.add('o2_bho', MS[s][i % 9], loc=(x, y, float(ht(np.array([x]), np.array([y]))[0]) - .3), rot=(0, 0, r.normal(0, .16) + math.pi / 2 * r.integers(4))); n += 1
    print('houses', n); return T
def mv_banks(T, K, k, u): [q.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value', 9. * mix(*k[a], ease(.05, .9, u))) for q, a in zip(T['lit'], ('left', 'right'))]
@stage
def spring(b, K):
    """A palm by itself, and a small stream that comes from its foot; ripe dates in the sand (19:23 to 26)."""
    He = Heavens(K, 5000.); He.set('blue', toward=(-.35, 1), sun=.6, height=.12, sunc='#ffc9a0', moon=2.6, moonto=(.55, .6, -.5), milky=(4.5, 3.679, 3.561)); hz = (50, 1100, '#7d92b6', .9); r = np.random.default_rng(8); T = dict(He=He)
    cx = lambda y: .55 - .30 * y * .28 + .55 * np.sin(y * .55 + .4) * np.clip((3.4 - y) / 4, 0, 1); ww = lambda y: .10 + .30 * np.clip((3.4 - y) / 7, 0, 1)
    def ht(x, y): c = np.abs(x - cx(y)) / ww(y); return .22 * (noise(x * .35, y * .35, 3, 4) - .5) + .03 * (noise(x * 3, y * 3, 4, 4) - .5) + 1.2 * noise(x / 14, y / 14, 5, 4) * np.clip((np.hypot(x, y) - 7) / 20, 0, 1) - (.17 * np.exp(-(c / 1.05) ** 4) - .05 * np.exp(-((c - 1.9) / .5) ** 2)) * (y < 3.9) * np.clip((3.95 - y) / .6, 0, 1) + 90 * np.clip((np.hypot(x, y) - 260) / 700, 0, 1) * noise(x / 230 + 3, y / 230, 9, 7, ridge=True)
    y = np.linspace(-9.2, 3.75, 300); lv = np.minimum.accumulate(np.array([float(ht(np.array([cx(v)]), np.array([v]))[0]) for v in y])[::-1])[::-1]; lv = np.convolve(np.pad(lv, 20, 'edge'), np.ones(41) / 41, 'valid'); h0 = ht
    def ht(x, y_): c = np.abs(x - cx(y_)) / ww(y_); bed = np.interp(y_, y, lv) + .17 * (1 - np.exp(-(c / 1.05) ** 4)) + .45 * np.maximum(0, c - 1.7) * ww(y_); z = h0(x, y_); return np.where(y_ < 3.7, np.minimum(z, bed), z)
    gx = np.concatenate([-np.geomspace(1500, 6.1, 110), np.linspace(-6, 6, 620), np.geomspace(6.1, 1500, 110)]); gy = np.concatenate([np.linspace(-9, 6, 760), np.geomspace(6.05, 1600, 150)]); X, Y = np.meshgrid(gx, gy); Z = ht(X, Y); gm = lands.ground(K, 'o2_sg', [('coast_sand_05', 2.2)], '#d8bd98', haze=hz, bump=.8, wet=.62); K.grid('o2_sgr', X, Y, Z, gm); gm.node_tree.nodes['WET'].outputs[0].default_value = .35
    q = np.linspace(-1, 1, 15)[:, None]; lv = lv + .085; wm = K.mat('o2_sw_', '#0a1626', .03, Specular_IOR_Level=.8); nn, l, N, mt, rng, mixc = look_nodes(wm); tc = N('TexCoord'); mp = N('Mapping'); mp.name = 'FLOW'; mp.inputs['Scale'].default_value = (7, 2.4, 1); l.new(tc.outputs['Object'], mp.inputs[0]); tn = N('TexNoise'); tn.inputs['Detail'].default_value = 4; l.new(mp.outputs[0], tn.inputs['Vector']); bp = N('Bump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .02; l.new(tn.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs[0], nn['Principled BSDF'].inputs['Normal']); K.grid('o2_swat', cx(y)[None] + q * ww(y)[None] * 1.45, np.repeat(y[None], 15, 0), np.repeat(lv[None], 15, 0), wm); T['wm'] = wm
    RP = load('r_palms'); tr, lf, dr = K.mat('o2_str', '#6d543d', .95, bump=(9, .8, .03)), K.mat('o2_slf', '#4d6a3a', .5, Subsurface_Weight=.1), K.mat('o2_sdr', '#8f7547', .9); dt = K.mat('date', '#8a3a1c', .28, Coat_Weight=.5); o = K.add('o2_sp', RP.palm(K, 'o2_spalm', 6.4, 5, tr, lf, dr), loc=(.62, 4.2, float(ht(np.array([.62]), np.array([4.2]))[0]) - .08)); K.D.materials['date'].name = 'o2_sdate'
    v = K.lathe('o2_sdt', [(0, -.019), (.006, -.017), (.0098, -.008), (.0102, .004), (.0075, .015), (.003, .0195), (0, .0195)], dt, 24); dm = v.data; K.D.objects.remove(v)
    for i in range(64): a = r.uniform(0, 6.283); q_ = .35 + 1.7 * r.random() ** 1.3; x, y_ = .62 + q_ * math.cos(a), 3.5 + q_ * math.sin(a) * .9; o = K.add('o2_sda', dm, loc=(x, y_, float(ht(np.array([x]), np.array([y_]))[0]) + .012), rot=(math.pi / 2 + r.normal(0, .25), 0, r.uniform(0, 6.3))); o.scale = (1.5,) * 3
    gb = K.mat('o2_sgrass', '#56703c', .6, Subsurface_Weight=.1); V_, F_ = [], []
    for i in range(1500): y0 = r.uniform(-7, 3.6); sd = r.choice([-1, 1]); x0 = cx(y0) + sd * ww(y0) * (1.5 + 1.1 * abs(r.normal(0, .5))); z0 = float(ht(np.array([x0]), np.array([y0]))[0]); h_, a = r.uniform(.05, .20), r.uniform(0, 6.283); dx, dy = math.cos(a) * h_ * .5, math.sin(a) * h_ * .5; j = len(V_); w_ = .0030; V_ += [(x0 - w_, y0, z0 - .01), (x0 + w_, y0, z0 - .01), (x0 + dx * .4 + w_, y0 + dy * .4, z0 + h_ * .7), (x0 + dx, y0 + dy, z0 + h_), (x0 + dx * .4 - w_, y0 + dy * .4, z0 + h_ * .7)]; F_.append((j, j + 1, j + 2, j + 3, j + 4))
    K.mesh('o2_sgb', V_, F_, gb, smooth=False); return T
def mv_spring(T, K, k, u): T['wm'].node_tree.nodes['FLOW'].inputs['Location'].default_value = (0, 1.1 * u * k.get('secs', 3.6), .25 * u)
@stage
def upper(b, K):
    """An upper room of clay: the door has been broken in, torches burn outside, and there is nobody. In the roof there is an opening, and the sky."""
    He = Heavens(K, 3000.); He.set('night', toward=(.2, 1), moon=9.5, moonto=(.20, .34, -1.), milky=(4.5, 3.679, 3.561), glow=.4); cl = tile(K, 'o2_ucl', 'clay_plaster', 1.6, '#a98a68', .95, 1.7, sat=.75); fl = tile(K, 'o2_ufl', 'stone_floor', 2.6, '#8a7864', .85, 1.1); bm = tile(K, 'o2_ubm', 'wood_table_worn', .9, '#6d4c33', None, 1.4); wd = tile(K, 'o2_uwd', 'weathered_brown_planks', 1.1, '#7d5a3e', None, 1.5); T = dict(He=He); r = np.random.default_rng(4)
    K.box('o2_uf', (5.4, 7.4, .2), fl, 0, loc=(0, 0, -.1)); [K.box('o2_uw', (.3, 7.4, 3.6), cl, 0, loc=(s * 2.55, 0, 1.6)) for s in (-1, 1)]; K.box('o2_ub', (5.4, .3, 3.6), cl, 0, loc=(0, -3.6, 1.6)); [K.box('o2_uw', (q, .34, 3.6), cl, 0, loc=(x, 3.1, 1.6)) for q, x in ((2.55, -1.42), (1.35, 2.02))]; K.box('o2_ul', (1.6, .338, 1.35), cl, 0, loc=(.6, 3.1, 2.75)); K.box('o2_uln', (1.7, .40, .14), bm, .01, loc=(.6, 3.09, 2.10))
    ox, oy, hw = -.55, .95, .58
    x0, x1 = ox - hw, ox + hw; y0, y1 = oy - hw, oy + hw
    for a0, a1, c0, c1 in ((-2.7, x0, -3.7, 3.7), (x1, 2.7, -3.7, 3.7), (x0, x1, -3.7, y0), (x0, x1, y1, 3.7)): K.box('o2_ur', (a1 - a0, c1 - c0, .34), cl, 0, loc=((a0 + a1) / 2, (c0 + c1) / 2, 3.42))
    for y in np.arange(-3.3, 3.0, .56):
        y += r.normal(0, .02)
        if y0 - .06 < y < y1 + .06: [K.lathe('o2_ubb', [(0, a0), (.075, a0), (.07, a1), (0, a1)], bm, 14, loc=(0, y, 3.18), rot=(0, math.pi / 2, 0)) for a0, a1 in ((-2.6, x0 - .02), (x1 + .02, 2.6))]
        else: K.lathe('o2_ubb', [(0, -2.6), (.075, -2.6), (.07, 2.6), (0, 2.6)], bm, 14, loc=(0, y, 3.18), rot=(r.normal(0, .01), math.pi / 2, 0))
    for c, q in (((ox, y0 - .03, 3.32), (2 * hw + .2, .07, .36)), ((ox, y1 + .03, 3.32), (2 * hw + .2, .07, .36)), ((x0 - .03, oy, 3.32), (.07, 2 * hw, .36)), ((x1 + .03, oy, 3.32), (.07, 2 * hw, .36))): K.box('o2_uk', q, bm, .008, loc=c)
    # the door, off one hinge, a plank of it on the floor
    h = K.empty('o2_uh', (1.28, 2.93, .02)); h.rotation_euler = (.055, .03, -2.15); [K.box('o2_up', (.205, .045, 1.95), wd, .005, loc=(-.105 - .212 * i, 0, .98), par=h) for i in range(6) if i != 3]; [K.box('o2_uq', (1.24, .035, .11), wd, .004, loc=(-.63, -.038, z), par=h) for z in (.4, 1.6)]; K.box('o2_upf', (.205, 1.55, .045), wd, .005, loc=(.42, 2.25, .035), rot=(.02, .03, .5)); K.box('o2_ubf', (.10, 1.35, .10), bm, .008, loc=(.02, 2.35, .055), rot=(.0, .1, 1.15))
    K.box('o2_uo', (14, 6, .1), fl, 0, loc=(0, 6.3, -.06)); K.box('o2_uow', (14, .3, 4), cl, 0, loc=(0, 7.4, 1.8)); T['tor'] = K.point((2.35, 5.2, 1.9), 130, '#ff8f3c', .10); T['tor2'] = K.point((-1.6, 5.8, 1.8), 60, '#ff8f3c', .10); K.lathe('o2_ujar', [(0, 0), (.06, 0), (.095, .05), (.115, .12), (.095, .20), (.05, .24), (.046, .27), (.060, .285), (.050, .285), (.036, .26), (0, .24)], K.mat('o2_ucj', '#a8623c', .78, bump=(26, .5, .004)), 72, loc=(-1.9, 2.2, 0)); K.box('o2_umat', (.9, 1.7, .018), tile(K, 'o2_umt', 'floral_jacquard', .8, '#a05a48', rough=.95), .006, loc=(-1.55, -.2, .012), rot=(0, 0, .12)); K.lathe('o2_ucup', [(0, 0), (.028, 0), (.034, .07), (.030, .07), (.024, .01), (0, .01)], K.D.materials['o2_ucj'], 40, loc=(-1.0, .75, .001))
    m = shaft(K, 'o2_uray', '#b9d0ff', .055, .8); d = unit((.20, .34, -1.)); T['ray'] = beam(K, m, (ox, oy, 3.3), d, 3.5, .86, (.3, -3, 1.3)); dust(K, '#cfe0ff', 170, (-1.1, .7, .1), (.6, 2.2, 3.0), 5, .0016, 1.2); K.area((1.7, -3.2, 2.6), (-.4, 2, .8), 1.4, 260, '#7f9cd0'); K.area((-2.2, 1.6, 2.9), (-.2, .6, 0), .8, 60, '#8fb0ea'); return T
def mv_upper(T, K, k, u):
    T['He'].set('blue' if k.get('up') else 'night', toward=(.2, 1), moon=9.5, moonto=(.20, .34, -1.), milky=(4.5, 3.679, 3.561), glow=.4, power=2.2 if k.get('up') else 1.);     a = 1 + .10 * math.sin(u * 31) + .08 * math.sin(u * 53 + 1); T['tor'].data.energy = 520 * a; T['tor2'].data.energy = 240 * (1 + .12 * math.sin(u * 37 + 2)); T['ray'].hide_render = bool(k.get('up'))
@stage
def sham(b, K):
    """An old city of pale stone at the foot of a mountain, gardens around it, and in its east one white tower, higher than all the rest. Before the dawn, and in its first light."""
    He = Heavens(K, 9000.); hz = (180, 4200, '#8ea0c4', .86); r = np.random.default_rng(9); T = dict(He=He, hz=[])
    def ht(x, y): d = np.hypot(x, y); return -2.5 + 5 * noise(x / 260, y / 260, 3, 4) * sm((d - 30) / 200) + 1500 * sm((-x * .0 + y - 1300) / 3000) * (.35 + .9 * noise(x / 1500 + 2.2, y / 1300 + 1, 5, 8, .52, ridge=True)) + 260 * sm((np.abs(x) - 1500) / 2200) * noise(x / 700, y / 700, 8, 7, ridge=True)
    gm = rock(K, 'o2_hg', [('sandy_gravel', 9.), ('aerial_grass_rock' if 0 else 'rocky_terrain_02', 90.)], '#8f937e', hz); q = lands.lod(1000, 9000, 4.8); X, Y = np.meshgrid(q, q); Z = ht(X, Y); o = K.grid('o2_hgr', X, Y, Z, gm); T['hz'] += [gm]
    sn = K.mat('o2_snow', '#eef0f4', .8, haze=hz, Specular_IOR_Level=.2); T['hz'].append(sn); X, Y = np.meshgrid(np.linspace(-5200, 5200, 900), np.linspace(1500, 5200, 420)); Z = ht(X, Y); cut = 900 + 420 * (noise(X / 420, Y / 420, 12, 7) - .5); gy, gx = np.gradient(Z, 3700 / 419, 10400 / 899); sl = np.hypot(gx, gy); o = K.grid('o2_hsn', X, Y, Z + 7, sn); attr(o, 'snow', sm((Z - cut) / 420) * (1 - .75 * sm((sl - .7) / .9))); n, l = sn.node_tree.nodes, sn.node_tree.links; mo = n['Material Output']; q = mo.inputs['Surface'].links[0].from_socket; x, tr, w_ = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeAttribute'); w_.attribute_name = 'snow'; l.new(w_.outputs['Fac'], x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(q, x.inputs[2]); l.new(x.outputs[0], mo.inputs['Surface'])
    wall = tile(K, 'o2_hwall', 'beige_wall_001', 5., '#d6cab6', .95, 1., sat=.55); dk = K.mat('o2_hdk', '#12131a', .8); lit = T['lit'] = K.mat('o2_hlit', '#ffb45f', 1, emit=6); MS = [stonehouse(K, 'o2_hh%d' % i, r, wall, dk, lit, r.uniform(8, 15), r.uniform(8, 13), r.choice([5.4, 6.6, 8.4, 9.6]), .16) for i in range(14)]; put = []
    ang = .16; R2 = np.array(((math.cos(ang), -math.sin(ang)), (math.sin(ang), math.cos(ang))))
    for i in range(9000):
        d = 24 + 520 * r.random() ** .72; a = r.uniform(0, 6.283); x, y = d * math.cos(a), d * math.sin(a) * .8 + 60
        if math.hypot(x, y) < 22 or (abs(x) < 34 and -6 < y < 56) or any((x - p) ** 2 + (y - q_) ** 2 < 165 for p, q_ in put[-2400:]): continue
        put.append((x, y)); x, y = R2 @ (x, y); K.add('o2_hho', MS[i % 14], loc=(x, y, float(ht(np.array([x]), np.array([y]))[0]) + .2 + (3 * r.random())), rot=(0, 0, ang + r.normal(0, .05) + math.pi / 2 * r.integers(4)))
    print('houses', len(put)); white = own(tile, K, 'o2_white', 'white_sandstone_blocks_02', 3.4, '#ffffff', .8, .8, sat=.05); next(q for q in white.node_tree.nodes if q.type == 'HUE_SAT').inputs['Value'].default_value = 1.75; pl = K.mat('o2_hdome', '#e6e1d8', .7, bump=(.8, .3, .04)); led = K.mat('o2_hlead', '#8d97a3', .5, .3, bump=(.6, .3, .05)); brs = K.mat('o2_hbr', '#d1a75a', .25, 1)
    dome = lambda R_, x, y, z, m: K.lathe('o2_hd', [(R_ * math.cos(a), R_ * (.95 * math.sin(a)) ** 1.0) for a in np.linspace(0, math.pi / 2, 28)] , m, 56, loc=(x, y, z))
    for i in range(34): d = r.uniform(60, 420); a = r.uniform(0, 6.283); x, y = d * math.cos(a), d * math.sin(a) * .8 + 60; R_ = r.uniform(3, 5.5); z = r.uniform(7.5, 11); K.box('o2_hdb', (R_ * 2.3, R_ * 2.3, z), wall, .06, loc=(x, y, z / 2 - 1)); K.lathe('o2_hdr', [(R_ * 1.02, 0), (R_ * 1.02, 1.5), (0, 1.5)], pl, 40, loc=(x, y, z - 1)); dome(R_, x, y, z + .4, pl)
    # the house of prayer beside the tower: long, low, one dome over its middle
    K.box('o2_hm', (60, 17, 11), white, .08, loc=(-3, 32, 4)); K.box('o2_hm', (13, 19, 15.5), white, .08, loc=(-3, 32, 6)); K.lathe('o2_hmd', [(6.1, 0), (6.1, 4.2), (6.4, 4.4), (0, 4.6)], white, 64, loc=(-3, 32, 13.6)); dome(6., -3, 32, 18.2, led)
    # the tower: square and white, narrower twice, a small dome at its end
    P = lambda s, l, m=white, bv=.05: K.box('o2_tw', s, m, bv, loc=l); P((9.4, 9.4, 3), (0, 0, .5)); P((8., 8., 34), (0, 0, 17)); P((9.6, 9.6, .5), (0, 0, 34.1)); P((5.8, 5.8, 15), (0, 0, 41)); P((7.2, 7.2, .4), (0, 0, 48.5)); K.lathe('o2_t3', [(2.05, 0), (2.05, 6.0), (2.45, 6.2), (2.45, 6.6), (0, 6.6)], white, 8, loc=(0, 0, 48.6)); dome(2.0, 0, 0, 55.1, white).scale = (1, 1, 1.25)
    K.lathe('o2_tf', [(0, 0), (.10, 0), (.10, .5), (.34, .75), (.10, 1.05), (.08, 1.3), (.22, 1.5), (.06, 1.72), (.03, 2.5), (0, 2.6)], brs, 24, loc=(0, 0, 57.4))
    def opening(w, h, x, z, fc, dep, mat=dk):  # a tall window with a round head, on face fc of a square tower of half width dep
        a = np.linspace(0, math.pi, 18); L = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(q), h + w / 2 * math.sin(q)) for q in a]; e = K.empty('o2_te', (0, 0, 0)); e.rotation_euler = (0, 0, fc * math.pi / 2); K.flat('o2_twi', [L], .08, 0, mat, loc=(x, -dep - .01, z), rot=(math.pi / 2, 0, 0), par=e); fr = [(-w / 2 - .22, -.2), (w / 2 + .22, -.2)] + [((w / 2 + .22) * math.cos(q), h + (w / 2 + .22) * math.sin(q)) for q in a]; K.flat('o2_tfr', [fr, L[::-1]], .24, .02, white, loc=(x, -dep - .06, z), rot=(math.pi / 2, 0, 0), par=e)
    for fc in range(4):
        for z in (8, 17, 26): [opening(.8, 2.2, x, z, fc, 4.) for x in ((-1.1, 1.1) if z > 8 else (0,))]
        [opening(1.15, 3.6, x, 41.4, fc, 2.9) for x in (-1.5, 0, 1.5)]; [opening(.55, 1.5, x, 36.6, fc, 2.9) for x in (0,)]
        e = K.empty('o2_tb', (0, 0, 0)); e.rotation_euler = (0, 0, fc * math.pi / 2)
        for hw_, z, n_ in ((4.75, 34.35, 15), (3.55, 48.7, 11)): [K.box('o2_tp', (.16, .16, .95), white, .02, loc=(x, -hw_ + .1, z + .47), par=e) for x in np.linspace(-hw_ + .1, hw_ - .1, n_)]; K.box('o2_tr', (hw_ * 2, .24, .16), white, .02, loc=(0, -hw_ + .1, z + 1.0), par=e)
        for z, hw_, n_ in ((33.4, 4.0, 13), (48.0, 2.9, 10)): [K.box('o2_tc', (.30, .75, .55), white, .04, loc=(x, -hw_ - .32, z + .25), par=e) for x in np.linspace(-hw_ + .2, hw_ - .2, n_)]
    for i in range(8): a = (i + .5) * math.pi / 4; w = np.array((math.cos(a), math.sin(a))) * 1.92; q_ = K.flat('o2_t3w', [[(-.42, 0), (.42, 0)] + [(.42 * math.cos(t), 3.2 + .42 * math.sin(t)) for t in np.linspace(0, math.pi, 14)]], .08, 0, dk, loc=(w[0], w[1], 49.6)); q_.rotation_euler = (math.pi / 2, 0, a + math.pi / 2)
    bark, leaf = K.mat('o2_hbk', '#5a4a3a', .95), K.mat('o2_hlf', '#4e5e44', .6, haze=hz); T['hz'].append(leaf); TR = [lands.tree(K, 'o2_htr%d' % i, 20 + i, bark, leaf, h=2.4, leaves=7000, size=.17, spread=.45, blob=(.6, .6, 1.1)) for i in range(3)]
    for i in range(1500):
        d = r.uniform(26, 1500); a = r.uniform(0, 6.283); x, y = d * math.cos(a), d * math.sin(a)
        if d < 470 and (r.random() < .86 or abs(x + 3) < 34 and -4 < y < 45): continue
        o = K.add('o2_htree', TR[i % 3], loc=(x, y, float(ht(np.array([x]), np.array([y]))[0]) - .2), rot=(0, 0, r.uniform(0, 6))); s_ = r.uniform(1.3, 2.6); o.scale = (s_ * .75, s_ * .75, s_ * r.uniform(1., 1.6))
    T['mist'] = []
    for i, (y, h, dn) in enumerate(((-90, 16, .30), (120, 22, .40), (260, 30, .50), (430, 46, .60))): o, m = lands.veil(K, 'o2_hmist%d' % i, 1500, h, (0, y, -4), ('#6f83aa', '#c9cfdf'), .010, .34, .66, dn, .42, (1, 1, 2.4), fade=.15); T['mist'].append((m, dn))
    return T
def mv_sham(T, K, k, u):
    m = k.get('sky', 'blue'); f = k.get('up', (0, 0)); w = mix(*f, ease(0, 1, u))
    if m == 'blue': T['He'].set('blue', toward=k.get('to', (.9, .5)), moon=1.7, moonto=(.5, .55, -.6), glow=1., milky=(4.5, 3.679, 3.561)); hz = (180, 5200, '#435a8c', .80)
    else: T['He'].set('pearl', toward=k.get('to', (.9, -.4)), sun=mix(.4, 5.2, w), height=mix(.05, .16, w), sunc='#ffe4cc', glow=1., power=mix(.75, 1., w)); hz = (220, 5200, '#b9b4c4', .80)
    heavens.haze(K, T['hz'], *hz); T['lit'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7. if m == 'blue' else 3.
    for q, d in T['mist']: lands.blow(q, 3 * u, (3., .2, 0)); q.node_tree.nodes['DENS'].outputs[0].default_value = d * (1 if m == 'blue' else .75)
@stage
def hall(b, K):
    """The house of prayer from inside, before sunrise: rows and rows of carpet, columns, small lamps, the first light in the high windows. It is ready, and nobody is shown."""
    K.world('#5d78a8', .32); r = np.random.default_rng(3); st = own(tile, K, 'o2_mst', 'white_sandstone_blocks_02', 2.6, '#efe6d8', .85, .7, sat=.35); pl = tile(K, 'o2_mpl', 'white_plaster_02', 3., '#d9cdb9', .9, .8, sat=.6); wd = tile(K, 'o2_mwd', 'dark_wood', 1.2, '#8f6142', .55, .9); mb = tile(K, 'o2_mmb', 'marble_01', 1.6, '#cfc6ba', .28, .4); brs = K.mat('o2_mbr', '#b98a45', .3, 1); gl = K.mat('o2_mgl', '#ff9640', .12, emit=1.0); T = {}
    def carpet(n, l, p):
        t = look_nodes(K.D.materials['o2_carpet']); n, l, N, mt, rng, mixc = t; tc = N('TexCoord'); sp = N('SeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); f = mt('FRACT', mt('DIVIDE', mt('ADD', sp.outputs['Y'], 60.), 1.25)); a = N('TexNoise'); a.inputs['Scale'].default_value = 260; l.new(tc.outputs['Object'], a.inputs['Vector']); g = N('TexNoise'); g.inputs['Scale'].default_value = 1.3; g.inputs['Detail'].default_value = 6; l.new(tc.outputs['Object'], g.inputs['Vector']); fx = mt('ABSOLUTE', mt('SUBTRACT', mt('FRACT', mt('DIVIDE', mt('ADD', sp.outputs['X'], 60.35), .70)), .5)); q = mixc(rng(g.outputs['Fac'], .3, .7), '#5e1f24', '#7a2a2c'); vine = mt('GREATER_THAN', mt('SINE', mt('MULTIPLY', sp.outputs['X'], 26.)), .55); band = mt('MULTIPLY', mt('GREATER_THAN', f, .80), mt('LESS_THAN', f, .97)); q = mixc(mt('MULTIPLY', band, mt('ADD', .55, mt('MULTIPLY', vine, .45))), q, '#1f2c4a'); ln = mt('MAXIMUM', mt('MULTIPLY', mt('GREATER_THAN', f, .775), mt('LESS_THAN', f, .80)), mt('GREATER_THAN', f, .97)); q = mixc(ln, q, '#e2cfa4'); l.new(mixc(mt('MULTIPLY', rng(a.outputs['Fac'], .3, .7), .35), q, '#000000'), p.inputs['Base Color']); b_ = N('Bump'); b_.inputs['Strength'].default_value = .6; b_.inputs['Distance'].default_value = .004; l.new(a.outputs['Fac'], b_.inputs['Height']); l.new(b_.outputs[0], p.inputs['Normal'])
    cm = K.mat('o2_carpet', '#5e1f24', .95, Sheen_Weight=.35); carpet(None, None, cm.node_tree.nodes['Principled BSDF']); K.box('o2_mfl', (34, 52, .1), cm, 0, loc=(0, 0, -.05)); K.box('o2_mce', (34, 52, .3), wd, 0, loc=(0, 0, 9.35)); [K.box('o2_mbm', (34, .34, .5), wd, .02, loc=(0, y, 9.05)) for y in np.arange(-24, 25, 1.9)]
    # the front wall and its niche
    a = np.linspace(0, math.pi, 50); nh = [(-1.25, 0)] + [(-1.25 * math.cos(q), 3.1 + 1.45 * math.sin(q) ** .92) for q in a] + [(1.25, 0)]; stand(K, K.flat('o2_mfw', [[(-17, 0), (-17, 9.3), (17, 9.3), (17, 0)] + nh[::-1]], .6, .01, st, loc=(0, 22.3, 0), rot=(math.pi / 2, 0, 0))); fr = [(-1.75, 0)] + [(-1.75 * math.cos(q), 3.1 + 2.0 * math.sin(q) ** .92) for q in a] + [(1.75, 0)]; K.flat('o2_mfr', [fr + nh[::-1]], .16, .02, mb, loc=(0, 21.96, 0), rot=(math.pi / 2, 0, 0))
    t, z = np.meshgrid(np.linspace(0, math.pi, 50), np.linspace(0, 1, 60)); zz = z * 4.6; rr = 1.27 * np.where(zz < 3.1, 1, np.sqrt(np.clip(1 - ((zz - 3.1) / 1.5) ** 2, 0, 1))); K.grid('o2_mni', rr * np.cos(t), 22.1 + rr * np.sin(t) * 1.0, zz, tile(K, 'o2_mnm', 'marble_01', 1.6, '#c9bfae', .75, .5))
    for x in (-1.5, 1.5): K.lathe('o2_mnc', [(.16, 0), (.16, .12), (.10, .20), (.09, 2.7), (.15, 2.9), (.17, 3.05), (0, 3.05)], mb, 40, loc=(x, 21.82, 0))
    for s in (-1, 1):  # side walls with high windows
        hs = [[(y0 - .8, 4.6), (y0 - .8, 6.6)] + [(y0 - .8 * math.cos(q), 6.6 + .8 * math.sin(q)) for q in a[1:-1]] + [(y0 + .8, 6.6), (y0 + .8, 4.6)] for y0 in np.arange(-20, 21, 5.)]; e = K.empty('o2_mse', (s * 15.2, 0, 0)); e.rotation_euler = (0, 0, math.pi / 2); K.flat('o2_msw', [[(-26, 0), (-26, 9.3), (26, 9.3), (26, 0)]] + [h[::-1] for h in hs], .5, .01, pl, rot=(math.pi / 2, 0, 0), par=e)
        for y0 in np.arange(-20, 21, 5.): [K.box('o2_mgr', (.05, .05, 2.9), wd, .005, loc=(s * 15.1, y0 + q, 6.0)) for q in (-.4, 0, .4)]; [K.box('o2_mgr', (.05, 1.6, .05), wd, .005, loc=(s * 15.1, y0, z)) for z in (5.2, 5.9, 6.6)]
    col = [(.62, 0), (.62, .20), (.50, .26), (.50, .34), (.56, .42), (.44, .52), (.41, .60), (.36, 4.0), (.44, 4.1), (.44, 4.2), (.58, 4.62), (.62, 4.66), (.62, 4.9), (0, 4.9)]
    for x in (-9.6, -4.1, 4.1, 9.6):
        for y in np.arange(-22, 20, 5.2): K.lathe('o2_mco', col, mb, 48, loc=(x, y, 0))
        loop = [(-26, 4.9), (-26, 9.1), (24, 9.1), (24, 4.9)]; ys = np.arange(-22, 20, 5.2); hs = []
        for y0 in ys[:-1]: c = y0 + 2.6; hs.append([(c - 2.2 * math.cos(q) , 4.95 + 2.45 * math.sin(q)) for q in a])
        pts = [(-26, 4.9)] + [(-26, 9.1), (24, 9.1), (24, 4.9)]; low = []
        for h in hs[::-1]: low += h[::-1]
        e = K.empty('o2_mae', (x, 0, 0)); e.rotation_euler = (0, 0, math.pi / 2); stand(K, K.flat('o2_mar', [pts + low], .8, .012, st, rot=(math.pi / 2, 0, 0), par=e))
    # lamps of glass on long chains
    lamp = [K.lathe('o2_mlg', [(0, 0), (.05, 0), (.045, .02), (.10, .07), (.135, .15), (.10, .23), (.085, .27), (.13, .38), (.125, .38), (.08, .27), (.095, .23), (.125, .15), (.09, .08), (0, .03)], gl, 48)] + [tube(K, 'o2_mlc', [(.12 * math.cos(q), .12 * math.sin(q), .37), (0, 0, .85)], .0035, brs) for q in (0, 2.094, 4.189)] + [tube(K, 'o2_mlr', [(0, 0, .84), (0, 0, 6.1)], .0045, brs)]; lm = weld(K, 'o2_mlamp', lamp)
    for x in (-6.85, 0, 6.85):
        for y in np.arange(-19.4, 19, 5.2): K.add('o2_mlo', lm, loc=(x, y, 3.05)); K.point((x, y, 3.32), 46 if y > -12 else 24, '#ffb163', .10)
    K.point((0, 21.2, 3.9), 10, '#ffbf7a', .2); K.area((0, 17.6, 4.4), (0, 19.9, 0), .8, 95, '#ffc98e'); mat_ = own(tile, K, 'o2_mrug', 'rust_coarse_01', 9., '#2f4a44', .95, .2, sat=.2) if 0 else K.mat('o2_mrug', '#2f7264', .95, bump=(260, .5, .003), Sheen_Weight=.4); cr = K.mat('o2_mrc', '#f0e2bb', .95, bump=(260, .5, .003)); K.box('o2_mru', (.86, 1.32, .012), cr, .004, loc=(0, 19.55, .008)); K.box('o2_mru', (.76, 1.20, .014), mat_, .004, loc=(0, 19.55, .010)); [K.box('o2_mfg', (.004, .07, .003), cr, 0, loc=(x, 19.55 + s * .69, .004), rot=(0, 0, r.normal(0, .2))) for s in (-1, 1) for x in np.linspace(-.42, .42, 60)]
    T['sun'] = K.sun((.86, .22, -.44), 0, '#ffd2a4', .02); m = shaft(K, 'o2_mray', '#ffd9b0', .040, 1.); T['rm'] = m; T['ray'] = [beam(K, m, (-15., y0, 6.1), (.86, .22, -.44), 14., 1.5, (0, -12, 1.4)) for y0 in np.arange(-15, 21, 5.)]; T['sky'] = [K.area((s * 14.6, y0, 6.2), (0, y0, 1.5), 1.6, 120, '#9db9ee', 2.6) for s in (-1, 1) for y0 in np.arange(-15, 21, 5.)]; dust(K, '#ffe2bc', 160, (-6, -9, .4), (6, 9, 4.5), 5, .0035, 1.0); return T
def mv_hall(T, K, k, u): w = mix(*k.get('day', (0, 0)), ease(0, 1, u)); T['sun'].data.energy = 5.5 * w; T['rm'].node_tree.nodes['P'].outputs[0].default_value = .042 * w; [setattr(q.data, 'energy', 120 + 60 * w) for q in T['sky']]
@stage
def door(b, K):
    """The door of the house of prayer before sunrise: the light comes out over the step, and row by row stand the shoes of those who are inside."""
    K.world('#4f6da4', .34); r = np.random.default_rng(12); st = own(tile, K, 'o2_dst', 'white_sandstone_blocks_02', 2.4, '#d9d6d2', .85, .9, sat=.3); fl = tile(K, 'o2_dfl', 'marble_01', 2.2, '#b9b7b6', .35, .5); wd = tile(K, 'o2_dwd', 'dark_wood', 1., '#8a5638', .5, .9); T = {}
    a = np.linspace(0, math.pi, 50); W_ = 1.35; dr = [(-W_, 0)] + [(-W_ * math.cos(q), 2.9 + 1.55 * math.sin(q) ** .9) for q in a] + [(W_, 0)]; stand(K, K.flat('o2_dw', [[(-9, 0), (-9, 9), (9, 9), (9, 0)] + dr[::-1]], .9, .015, st, loc=(0, 3.45, .32), rot=(math.pi / 2, 0, 0))); fr = [(-W_ - .4, 0)] + [(-(W_ + .4) * math.cos(q), 2.9 + 2.0 * math.sin(q) ** .9) for q in a] + [(W_ + .4, 0)]; stand(K, K.flat('o2_dfr', [fr + dr[::-1]], .18, .02, st, loc=(0, 2.95, .32), rot=(math.pi / 2, 0, 0)))
    K.box('o2_df', (18, 12, .3), fl, 0, loc=(0, -3.2, -.15)); K.box('o2_dpl', (18.4, 1.3, .4), st, .012, loc=(0, 3.5, .117)); K.box('o2_ds', (6.4, 1.0, .16), fl, .015, loc=(0, 2.65, .08)); K.box('o2_ds', (5.2, .7, .16), fl, .015, loc=(0, 2.80, .24)); K.box('o2_dif', (8, 9, .1), K.mat('o2_dcar', '#6a2226', .95, Sheen_Weight=.3), 0, loc=(0, 7.6, .27)); K.box('o2_dib', (9, .2, 6), K.mat('o2_dwb', '#e4cda6', .9), 0, loc=(0, 11.6, 3)); [K.box('o2_dis', (.2, 8.4, 6), K.D.materials['o2_dwb'], 0, loc=(s * 3.2, 7.8, 3)) for s in (-1, 1)]; K.box('o2_dic', (8, 9, .2), wd, 0, loc=(0, 7.8, 5.8))
    for s in (-1, 1): h = K.empty('o2_dh', (s * 1.33, 3.85, .32)); h.rotation_euler = (0, 0, -s * 1.42); K.box('o2_dl', (1.30, .07, 3.6), wd, .01, loc=(-s * .65, 0, 1.82), par=h); [K.box('o2_dp', (.50, .03, .95), wd, .012, loc=(-s * x, -.045, z), par=h) for x in (.34, .95) for z in (.65, 1.8, 2.95)]
    T['in'] = [K.area((0, 6.6, 4.9), (0, 3.4, .3), 1.8, 330, '#ffbd78'), K.point((-1.4, 8.6, 3.2), 90, '#ffb163', .2), K.point((1.4, 8.6, 3.2), 90, '#ffb163', .2)]; K.area((-5, -7, 6), (0, 0, 0), 4, 60, '#8fb0ea')
    cols_ = [('#5b3520', '#9a6a42'), ('#2e2018', '#6d4a31'), ('#7a5236', '#b98a5c'), ('#3d3a36', '#7d7264')]; PR = []
    for i, (c1, c2) in enumerate(cols_):
        lea, soft = K.mat('o2_dle%d' % i, c1, .6, bump=(60, .5, .002)), K.mat('o2_dso%d' % i, c2, .75, bump=(90, .4, .001)); old = set(K.D.objects); e = K.empty('o2_dpe'); [sandal(K, lea, soft, K.empty('o2_dse', (s * .062, 0, 0), par=e), s) for s in (-1, 1)]; nw = [o for o in K.D.objects if o not in old]; PR.append(weld(K, 'o2_dpair%d' % i, [o for o in nw if o.data]))
    n = 0
    for row in range(9):
        for i in range(17):
            x = -2.75 + .345 * i + r.normal(0, .025); y = 1.92 - .47 * row + r.normal(0, .025)
            if r.random() < .05 + (row > 6) * .3 or (row < 9 and abs(x) < .34): continue
            o = K.add('o2_dsh', PR[int(r.integers(4))], loc=(x, y, .004), rot=(0, 0, r.normal(0, .10))); s_ = r.choice([1., .96, .9, .68], p=[.4, .3, .2, .1]); o.scale = (s_,) * 3; n += 1
    print('pairs', n); return T
def fade(m, name):
    """The attribute `name` says where this ground is there and where the land below it shows through."""
    n, l = m.node_tree.nodes, m.node_tree.links; mo = n['Material Output']; q = mo.inputs['Surface'].links[0].from_socket; x, tr, w_ = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeAttribute'); w_.attribute_name = name; l.new(w_.outputs['Fac'], x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(q, x.inputs[2]); l.new(x.outputs[0], mo.inputs['Surface']); return m
def age(me, col):
    """A thing of today made old: its paint turns to the colour of worn wood and rust."""
    for m in me.materials:
        n, l = m.node_tree.nodes, m.node_tree.links; b_ = next(q for q in n if q.type == 'BSDF_PRINCIPLED').inputs['Base Color']
        if not b_.links or m.get('aged'): continue
        m['aged'] = 1
        h_, x = n.new('ShaderNodeHueSaturation'), n.new('ShaderNodeMix'); h_.inputs['Saturation'].default_value = .30; x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1.; x.inputs[7].default_value = lin(col); l.new(b_.links[0].from_socket, h_.inputs['Color']); l.new(h_.outputs[0], x.inputs[6]); l.new(x.outputs[2], b_)
def cord(K, name, P, r, m, pitch=.05):
    """A rope: three strands laid round one another along the points P."""
    d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); a = np.cross(d, (0, 0, 1.)); a /= np.linalg.norm(a, axis=1)[:, None]; b_ = np.cross(a, d); return [tube(K, name, [tuple(p) for p in P + .52 * r * (a * np.cos(L / pitch * 6.283 + f)[:, None] + b_ * np.sin(L / pitch * 6.283 + f)[:, None])], r * .56, m) for f in (0, 2.094, 4.189)]
def glass(K, name, col='#ffffff', rough=.0, ior=1.333, **kw): return K.mat(name, col, rough, Transmission_Weight=1., IOR=ior, **kw)
def tufts(K, name, pts, fz, m, r, lo=.05, hi=.22, w=.0028, per=9):
    """Small bunches of grass: thin blades that bend, one mesh."""
    V_, F_ = [], []
    for x, y in pts:
        z = fz(x, y)
        for i in range(per): a = r.uniform(0, 6.283); h = r.uniform(lo, hi); q = r.uniform(.2, .7) * h; x0, y0 = x + r.normal(0, .02), y + r.normal(0, .02); dx, dy = math.cos(a), math.sin(a); j = len(V_); V_ += [(x0 - dy * w, y0 + dx * w, z - .01), (x0 + dy * w, y0 - dx * w, z - .01), (x0 + dx * q * .4 + dy * w * .7, y0 + dy * q * .4 - dx * w * .7, z + h * .65), (x0 + dx * q, y0 + dy * q, z + h), (x0 + dx * q * .4 - dy * w * .7, y0 + dy * q * .4 + dx * w * .7, z + h * .65)]; F_.append((j, j + 1, j + 2, j + 3, j + 4))
    return K.mesh(name, V_, F_, m, smooth=False)
def stamp(ax, ay, Z, marks, shape, deep, R, seed=5):
    """Any foot that was here: shape(u, v) says how far inside it a point is (v: ahead)."""
    for k, (x, y, a) in enumerate(marks):
        i0, i1 = np.searchsorted(ax, (x - R, x + R)); j0, j1 = np.searchsorted(ay, (y - R, y + R))
        if i1 - i0 < 3 or j1 - j0 < 3: continue
        X, Y = np.meshgrid(ax[i0:i1] - x, ay[j0:j1] - y); c, q = math.cos(a), math.sin(a); d = shape(X * c + Y * q, -X * q + Y * c) + R * .02 * (noise(X * 60 + k, Y * 60, seed, 2) - .5); w = sm((d + R * .015) / (R * .05)); z = Z[j0:j1, i0:i1]; f = z[w > .5]; base = f.mean() if f.size else z.mean(); Z[j0:j1, i0:i1] = z * (1 - w) + w * (base - deep) + deep * .32 * np.exp(-((d + R * .07) / (R * .05)) ** 2) * (1 - w)
def paw(u, v): e = lambda x, y, a, b: (1 - np.sqrt(((u - x) / a) ** 2 + ((v - y) / b) ** 2)) * min(a, b); return np.maximum.reduce([e(0, -.018, .024, .020), e(-.014, -.030, .016, .014), e(.014, -.030, .016, .014)] + [e(x, y, .0115, .0185) for x, y in ((-.031, .008), (-.0135, .036), (.0135, .036), (.031, .008))] + [e(x, y, .0032, .0065) for x, y in ((-.037, .034), (-.0145, .063), (.0145, .063), (.037, .034))])
def hoof(u, v): h = lambda s: (1 - np.sqrt(((u - s * (.0095 - .10 * np.clip(v, -.02, .03))) / .0082) ** 2 + ((v) / .025) ** 2)) * .0082; return np.maximum(h(1), h(-1))
@stage
def drops(b, K):
    """Still water before sunrise, a broad leaf over it. Drops run off its end; on the leaf they stand round and shine like pearls."""
    He = Heavens(K, 3000.); r = np.random.default_rng(6); T = dict(He=He); hz = (6, 90, '#93a2c0', .9); g = lambda a, n, far: np.concatenate([-np.geomspace(far, a * 1.01, 60), np.linspace(-a, a, n), np.geomspace(a * 1.01, far, 60)]); X, Y = np.meshgrid(g(.42, 330, 200), g(.42, 330, 200)); T['X'], T['Y'] = X, Y
    w = K.mat('o2_wwat', '#081426', .02, Specular_IOR_Level=.9, haze=hz); T['w'] = K.grid('o2_wgr', X, Y, X * 0, w); hm = K.mat('o2_whill', '#33425e', .95, haze=(10, 260, '#8b9bbd', .93)); x, z = np.meshgrid(np.linspace(-260, 260, 400), np.linspace(0, 1, 60)); K.grid('o2_whl', x, 120 + 60 * z, z * (10 + 30 * noise(x / 60, x * 0 + 3, 4, 6)), hm)
    q = lambda u: (lambda u: np.stack([.46 * (1 - u) ** 1.1 - .012, .10 * (1 - u) ** 2, .172 + .155 * (1 - u) ** .8 - .10 * (1 - u) ** 2.4], -1))(np.minimum(u, 1.)); u, v = np.meshgrid(np.linspace(0, 1, 260), np.linspace(-1, 1, 90)); wd = .092 * np.clip(np.sin(math.pi * np.clip(u, 0, 1) ** .72), 0, 1) ** .72 * (1 - .4 * u ** 7) + .0012; c = q(u); du = q(np.clip(u + .004, 0, 1.004)) - q(np.clip(u - .004, 0, 1)); du /= np.linalg.norm(du, axis=-1)[..., None]; sd = np.cross(du, (0, 0, 1.)); sd /= np.linalg.norm(sd, axis=-1)[..., None]; nr = np.cross(sd, du)
    P = lambda uu, vv: None; lift = .16 * np.abs(v) ** 1.6 * wd + .0035 * np.cos(u * 44 + np.abs(v) * 5) * np.abs(v) - .004 * np.exp(-(v / .05) ** 2); S = c + sd * (v * wd)[..., None] + nr * lift[..., None]; T['S'], T['N'] = S, nr
    lm = K.mat('o2_wleaf', '#2f5a34', .34, Subsurface_Weight=.25, Coat_Weight=.25, Coat_Roughness=.25); lm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value = (.004, .008, .002); nn, l, N, mt, rng, mixc = look_nodes(lm); av, au = at(N, 'av'), at(N, 'au'); ve = mt('POWER', mt('ABSOLUTE', mt('SINE', mt('ADD', mt('MULTIPLY', au, 40.), mt('MULTIPLY', mt('ABSOLUTE', av), -9.)))), 14.); ve = mt('MAXIMUM', mt('MULTIPLY', ve, .5), rng(mt('ABSOLUTE', av), .05, .012)); l.new(mixc(ve, mixc(rng(au, .0, 1.), '#2c5a36', '#3d6d3a'), '#8fae78'), nn['Principled BSDF'].inputs['Base Color']); bp = N('Bump'); bp.inputs['Strength'].default_value = .4; bp.inputs['Distance'].default_value = .0012; l.new(ve, bp.inputs['Height']); l.new(bp.outputs[0], nn['Principled BSDF'].inputs['Normal'])
    o = K.grid('o2_wlf', S[..., 0], S[..., 1], S[..., 2], lm); attr(o, 'av', v); attr(o, 'au', u); sld = o.modifiers.new('s', 'SOLIDIFY'); sld.thickness = .0012; sld.offset = -1; tube(K, 'o2_wst', [tuple(q(np.array(a)) + (0, 0, -.003)) for a in (0., -.02, -.05)] if 0 else [tuple(q(np.array(0.))), tuple(q(np.array(0.)) + (.06, .03, -.012)), tuple(q(np.array(0.)) + (.2, .10, -.10))], .0032, lm)
    gm = glass(K, 'o2_wdrop'); sph = lambda R, sq=1.: K.lathe('o2_wd', [(R * math.sin(a), -R * sq * math.cos(a)) for a in np.linspace(0, math.pi, 34)], gm, 48); T['fall'] = [sph(.0050) for i in range(5)]; tear = [(0, -.0052), (.0030, -.0043), (.0050, -.0015), (.0052, .0008), (.0043, .0038), (.0026, .0066), (.0014, .0088), (0, .0100)]; T['tip'] = K.lathe('o2_wt', tear, gm, 48); T['tipat'] = S[45, -1] + (0, 0, -.004)
    put = []
    for i in range(700):  # beads on the leaf
        a, b_ = int(260 * r.uniform(.10, .93)), int(90 * r.uniform(.06, .94)); R = .0010 + .0062 * r.random() ** 2.6; p_ = S[b_, a] + nr[b_, a] * R * .80
        if any(np.linalg.norm(p_ - p1) < (R + R1) * 1.08 for p1, R1 in put): continue
        put.append((p_, R)); o = sph(R, .90); o.location = tuple(p_)
        if len(put) > 170: break
    m = shaft(K, 'o2_wray', '#ffe0c0', .0, 1.); dust(K, '#ffe9d2', 40, (-.2, -.1, .05), (.3, .5, .5), 5, .0004, 1.); return T
def mv_drops(T, K, k, u):
    w = ease(0, 1, u) if k.get('shine') else .35; T['He'].set('pearl', toward=(-.42, 1), sun=mix(.8, 6.5, w), height=mix(.16, .34, w), sunc='#ffe0c2', glow=1.1, power=mix(.8, 1.05, w)); t = u * k.get('secs', 2.6) + 4.; X, Y = T['X'], T['Y']; tx, ty, tz = T['tipat']; per, dur = .62, 1.05; g2 = 2 * tz / dur ** 2; Z = .00045 * (noise(X * 5 + t * .3, Y * 5, 3, 3) - .5) * (np.hypot(X, Y) < 3); r = np.hypot(X - tx, Y - ty)
    for i in range(int(t / per) + 1):
        a = t - i * per - dur
        if 0 < a < 3.2: f = .17 * a; Z += .0042 * math.exp(-a * 1.25) * np.cos((r - f) * 230) * np.exp(-((r - f) / (.016 + .012 * a)) ** 2) * min(1, a / .05) + (.010 * math.exp(-((a - .16) / .09) ** 2) - .006 * math.exp(-((a - .03) / .05) ** 2)) * np.exp(-(r / .006) ** 2)
    setz(T['w'], X, Y, Z); n = int(t / per)
    for j, o in enumerate(T['fall']): a = t - (n - j) * per; on = 0 <= a < dur; o.hide_render = not on; o.location = (tx, ty, tz - g2 * a * a / 2) if on else (0, 0, -9); o.scale = (1 - .06 * math.sin(a * 21),) * 2 + (1 + .10 * math.sin(a * 21),)
    a = (t % per) / per; T['tip'].location = (tx, ty, tz - .002); T['tip'].scale = (.35 + .65 * a,) * 3
@stage
def lump(b, K):
    """A piece of rock salt that looks like a mountain as long as one stands near it; it lies in a bowl of water, and it is going."""
    He = Heavens(K, 3000.); He.set('pearl', toward=(-.5, 1), sun=5., height=.34, sunc='#ffd9b0', glow=1., power=.85); r = np.random.default_rng(6); T = dict(He=He); a = np.linspace(-.175, .175, 560); X, Y = np.meshgrid(a, a); T['X'], T['Y'] = X, Y
    m = K.mat('o2_lsalt', '#f4efe9', .30, Subsurface_Weight=.75, Transmission_Weight=.12, IOR=1.5, bump=(150, .35, .0012)); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Radius'].default_value = (.030, .022, .018); p.inputs['Subsurface Scale'].default_value = .8; T['o'] = K.grid('o2_lump', X, Y, X * 0 - .02, m)
    cy = K.mat('o2_lbowl', '#1d2735', .22, Coat_Weight=.5, bump=(30, .25, .002)); K.lathe('o2_lbw', [(0, -.012), (.10, -.012), (.12, -.022), (.13, -.022), (.128, -.010), (.20, .004), (.265, .030), (.292, .062), (.296, .066), (.291, .069), (.284, .064), (.257, .036), (.195, .011), (.10, .0), (0, 0)][::-1], cy, 200)
    wm = glass(K, 'o2_lwat', '#dfeaf2', .0, bump=(9, .10, .003)); wm.node_tree.nodes['Noise Texture'].name = 'RIP'; K.lathe('o2_lw', [(0, .044), (.268, .044)], wm, 160).visible_shadow = False
    cl = K.D.materials.new('o2_lcloud'); cl.use_nodes = True; nn, l, N, mt, rng, mixc = look_nodes(cl); tc = N('TexCoord'); mp = N('Mapping'); mp.name = 'DRIFT'; l.new(tc.outputs['Object'], mp.inputs[0]); sp = N('SeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); rr = mt('SQRT', mt('ADD', mt('MULTIPLY', sp.outputs['X'], sp.outputs['X']), mt('MULTIPLY', sp.outputs['Y'], sp.outputs['Y']))); tn = N('TexNoise'); tn.inputs['Scale'].default_value = 26; tn.inputs['Detail'].default_value = 8; tn.inputs['Distortion'].default_value = 2.2; l.new(mp.outputs[0], tn.inputs['Vector']); rad = N('Value'); rad.name = 'RAD'; al = mt('MULTIPLY', rng(tn.outputs['Fac'], .42, .66, smooth=True), rng(mt('DIVIDE', rr, rad.outputs[0]), 1., .25, smooth=True)); df = N('BsdfTranslucent'); df.inputs[0].default_value = lin('#e9eef2'); d2 = N('BsdfDiffuse'); d2.inputs[0].default_value = lin('#e4eaf0'); ad = N('MixShader'); l.new(df.outputs[0], ad.inputs[1]); l.new(d2.outputs[0], ad.inputs[2]); tr = N('BsdfTransparent'); x = N('MixShader'); l.new(mt('MULTIPLY', al, .8), x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(ad.outputs[0], x.inputs[2]); l.new(x.outputs[0], nn['Material Output'].inputs['Surface']); T['cl'] = cl; K.lathe('o2_lc', [(0, .030), (.235, .030)], cl, 120); K.lathe('o2_lc', [(0, .018), (.215, .018)], cl, 120, rot=(0, 0, 1.1))
    st = tile(K, 'o2_lst', 'stone_floor', 1.6, '#a3a9b4', .8, 1.); K.box('o2_ltab', (14, 14, .2), st, .02, loc=(0, 5, -.122)); T['lmo'] = [lands.veil(K, 'o2_lmist%d' % i, 3.4, .42 + .2 * i, (0, .33 + .5 * i, .0), ('#7f8fb0', '#e6dcd8'), 3.4, .30, .62, .55, .6, (1, 1, 2.), fade=.2) for i in range(3)]; T['mist'] = [m for _, m in T['lmo']]; hm = K.mat('o2_lhill', '#46587a', .95, haze=(10, 260, '#97a4c2', .93)); x, z = np.meshgrid(np.linspace(-260, 260, 400), np.linspace(0, 1, 60)); K.grid('o2_lhl', x, 120 + 60 * z, -3 + z * (8 + 26 * noise(x / 60, x * 0 + 7, 4, 6)), hm); return T
def mv_lump(T, K, k, u):
    [setattr(o, 'hide_render', bool(k.get('down'))) for o, _ in T['lmo']]  # seen from above the mist would be only sheets
    s = mix(*k.get('left', (1., .97)), ease(.0, 1., u)); X, Y = T['X'] / s, T['Y'] / s; g = mix(.62, .30, 1 - s); r = np.hypot(X * 1.05, Y * 1.2) + .030 * (noise(X * 14, Y * 14, 3, 3) - .5); a = np.arctan2(Y, X); h = np.clip(1 - r / .098, 0, 1) ** mix(1.15, .62, 1 - s); rd = noise(X * 9.5 + 3.3, Y * 9.5 + .6, 7, 6, g * .82, ridge=True) + .10 * (noise(X * 46, Y * 46, 9, 4) - .5); Z = s ** 1.15 * (.172 * h * (.42 + .80 * rd) + .020 * np.clip(1 - np.hypot(X - .055, Y + .02) / .05, 0, 1) * (.5 + rd)) + .003 * (h > 0) - .004; setz(T['o'], T['X'], T['Y'], Z); T['cl'].node_tree.nodes['RAD'].outputs[0].default_value = mix(*k.get('cloud', (.10, .13)), u); T['cl'].node_tree.nodes['DRIFT'].inputs['Location'].default_value = (.012 * u, -.008 * u, .035 * u); [lands.blow(m, 2.5 * u + i, (.10, .01, 0)) for i, m in enumerate(T['mist'])]
@stage
def ludd(b, K):
    """An old gate of pale stone at the end of a white road, morning. Dust stands in it; it settles, and the light comes through."""
    He = Heavens(K, 5000.); r = np.random.default_rng(15); hz = (60, 1500, '#c9bda8', .86); T = dict(He=He); road = lambda y: 3.2 * np.sin(y / 34.) * np.clip(-y / 40, 0, 1)
    def ht(x, y): q = np.abs(x - road(y)); d = np.hypot(x, y); return (.5 * (noise(x / 9, y / 9, 3, 5) - .5) + .07 * (noise(x * 1.3, y * 1.3, 5, 4) - .5)) * sm((q - 1.7) / 2.6) - .10 * sm((2.6 - q) / 1.2) + .03 * (noise(x * 1.1, y * .5, 9, 4) - .5) + 9 * np.clip((d - 60) / 260, 0, 1) * (noise(x / 90, y / 90, 6, 5) - .3) + 170 * np.clip((y - 420) / 1700, 0, 1) * noise(x / 420, y / 420, 7, 7, ridge=True)
    q = lands.lod(1100, 3200, 5.4); X, Y = np.meshgrid(q, q - 6); g = rock(K, 'o2_ugr', [('sandy_gravel', 1.9), ('aerial_beach_01' if 0 else 'coast_sand_05', 14.)], '#d6c3a0', hz); K.grid('o2_ugd', X, Y, ht(X, Y), g); wl = own(tile, K, 'o2_ust', 'sandstone_blocks_05', 3.1, '#dfcfb2', .95, 1.6, sat=.75); W_, H_ = 2.05, 3.3; a = np.linspace(0, math.pi, 60); arch = [(-W_, -1)] + [(-W_ * math.cos(t), H_ + 2.25 * math.sin(t) ** .92) for t in a] + [(W_, -1)]
    top = []; x, z = -5.2, 8.6
    while x < 5.2: top.append((x, z)); w = r.uniform(.5, 1.2); x = min(5.2, x + w); top.append((x, z)); z = 8.5 + 1.0 * noise(np.array([x * .35]), np.array([2.]), 3, 3)[0] - .45 * (r.random() < .35)
    stand(K, K.flat('o2_ugate', [[(-5.2, -1)] + top + [(5.2, -1)] + arch[::-1]], 3.0, .03, wl, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)))
    vs = tile(K, 'o2_uvs', 'beige_wall_001', 1.8, '#d9c8a8', .95, 1.4, sat=.7); nV = 17
    for i in range(nV):
        t = math.pi * (i + .5) / nV; c = (-(W_ + .34) * math.cos(t), H_ + (2.25 + .34) * math.sin(t) ** .92); tn = math.atan2(math.sin(t) * (2.25 + .34), -math.cos(t) * (W_ + .34)); K.box('o2_uv', (.70 + .05 * (i == 8), .5, .40 + r.normal(0, .008)), vs, .02, loc=(c[0], -1.62 + r.normal(0, .015), c[1]), rot=(0, -tn, 0))
    for s in (-1, 1):  # the towers and what is left of the walls
        tp = [(-2.4, -1)]; x = -2.4; z = 11.2 if s < 0 else 9.4
        while x < 2.4: tp.append((x, z)); x = min(2.4, x + r.uniform(.6, 1.1)); tp.append((x, z)); z = (11.0 if s < 0 else 9.0) + r.uniform(-.8, .7)
        stand(K, K.flat('o2_utow', [tp + [(2.4, -1)]], 5.2, .04, wl, loc=(s * 7.3, .4, 0), rot=(math.pi / 2, 0, 0))); K.box('o2_ucor', (5.1, 5.5, .32), vs, .03, loc=(s * 7.3, .4, 7.3)); [K.box('o2_usl', (.22, .3, 1.5), K.D.materials.get('o2_udk') or K.mat('o2_udk', '#1a1613', .9), 0, loc=(s * 7.3, -2.18, zz)) for zz in (4.8,)]
        x = 9.6; z = 7.5; wp = [(9.6, -2)]
        while x < 74: wp.append((x, z)); x += r.uniform(.8, 2.6); wp.append((x, z)); z = max(.6, 7.2 * math.exp(-(x - 9) / 46) + 2.2 * (noise(np.array([x * .16]), np.array([s + 5.]), 4, 4)[0] - .5) * 2)
        stand(K, K.flat('o2_uwall', [[(s * p0, p1) for p0, p1 in wp + [(x, -2)]]], 2.0, .04, wl, loc=(0, .8, 0), rot=(math.pi / 2, 0, 0)))
    fz = one(ht); lands.stones(K, fz, 150, 34, .10, .75, r, at=(0, -9), clear=lambda x, y, s: abs(x - road(y - 9)) < 2.3 + s); [K.box('o2_ufb', (r.uniform(.4, .8), r.uniform(.35, .5), r.uniform(.3, .42)), vs, .04, loc=(x, y, fz(x, y) + .10), rot=(r.normal(0, .15), r.normal(0, .15), r.uniform(0, 6))) for x, y in [(s * r.uniform(3.4, 10), r.uniform(-7, -2.8)) for s in (-1, 1) for _ in range(9)]]
    bark, leaf = K.mat('o2_ubk', '#5d5042', .95, bump=(9, .8, .03)), K.mat('o2_ulf', '#6d7a55', .6, haze=hz); TR = [lands.tree(K, 'o2_utr%d' % i, 30 + i, bark, leaf, h=1.9, r0=.26, spread=.9, leaves=26000, size=.045, blob=(.5, .5, .32)) for i in range(3)]
    for i in range(70):
        y = r.uniform(-150, -8); x = float(road(np.array([y]))[0]) + r.choice([-1, 1]) * (4.8 + 46 * r.random() ** 1.6); o = K.add('o2_uol', TR[i % 3], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6))); o.scale = (r.uniform(.85, 1.4),) * 3
    gs = K.mat('o2_ugrs', '#a89a66', .8, Subsurface_Weight=.1); pt = []
    while len(pt) < 5200:
        y = r.uniform(-60, -1.7) if len(pt) < 3400 else r.uniform(-16, -1.7); x = r.uniform(-16, 16)
        if abs(x - float(road(np.array([y]))[0])) > 2.0 + r.random(): pt.append((x, y))
    tufts(K, 'o2_utf', pt, fz, gs, r, .06, .30, .004, 7); T['v'] = [lands.veil(K, 'o2_uvl%d' % i, w, h, (x, y, -.3), ('#8d7a5e', '#efdcb8'), sc, .32, .64, .8, .8, (1, 1, 1.), fade=.5) [1] for i, (x, y, w, h, sc) in enumerate(((0, 1.2, 4.1, 6.2, .42), (0, 3.6, 16, 9, .25), (0, -3.6, 24, 4.5, .22), (0, 14, 120, 26, .06)))]
    m = shaft(K, 'o2_uray', '#ffe2b4', .06, .9); T['rm'] = m; T['ray'] = [beam(K, m, (x, 1.8, 5.2), (.30, -1., -.42), 11., 1.5, (0, -12, 1.4)) for x in (-1., .4)]; return T
def mv_ludd(T, K, k, u):
    c = mix(*k.get('clear', (0, 0)), ease(0, .95, u)); T['He'].set('gold', toward=k.get('to', (-.34, 1)), sun=mix(2.2, 6.5, c), height=k.get('h', .42), sunc='#ffe0b0', glow=1., power=mix(.62, .85, c)); [(lands.blow(m, 6 * u + 3 * i, (k.get('wind', .5), .1, -.25 * c), 1.4), setattr(m.node_tree.nodes['DENS'].outputs[0], 'default_value', d * (1 - c * .97))) for i, (m, d) in enumerate(zip(T['v'], (.75, .8, .55, .9)))]; T['rm'].node_tree.nodes['P'].outputs[0].default_value = .075 * c
@stage
def tracks(b, K):
    """The edge of a quiet water in the morning: beside one another in the wet sand the marks of a wolf's paws and of a lamb's hooves; they went to drink together."""
    He = Heavens(K, 4000.); He.set('gold', toward=(.45, 1), sun=6.5, height=.20, sunc='#ffcf96', glow=1.1, power=.75); r = np.random.default_rng(21); hz = (14, 700, '#d8cdb8', .9); T = dict(He=He); ax = np.concatenate([-np.geomspace(300, 2.02, 90), np.arange(-2, 2, .0062), np.geomspace(2.02, 300, 90)]); ay = np.concatenate([np.arange(-3.2, 2.6, .0062), np.geomspace(2.62, 6, 40)]); X, Y = np.meshgrid(ax, ay); edge = 1.75 + .32 * np.sin(X * .9 + 1) + .12 * np.sin(X * 2.7); Z = -.085 * (Y - edge) * np.clip(1.2 - .10 * Y, .5, 2) + .05 * (noise(X * .8, Y * .8, 3, 4) - .5) * np.clip((edge - Y) / .8, 0, 1) + .008 * (noise(X * 11, Y * 11, 4, 4) - .5) + .25 * np.clip((np.abs(X) - 3) / 30, 0, 1); M = []
    c = lambda x0, y, a, w: x0 + a * y + w * np.sin(y * 1.3 + x0)
    for i in range(18):  # the wolf: long steps, foot before foot
        y = -3.1 + .31 * i; s = 1 if i % 2 else -1; M.append((float(c(-.36, y, .06, .05)) + s * .085 + r.normal(0, .008), y + r.normal(0, .02), -.06 - s * .10 + r.normal(0, .05)))
    M += [(-.36 + .06 * 1.85 - .10, 1.63, .02), (-.36 + .06 * 1.85 + .09, 1.66, -.04)]; L = []
    for i in range(34): y = -3.1 + .155 * i; s = 1 if i % 2 else -1; L.append((float(c(.30, y, -.05, .06)) + s * .045 + r.normal(0, .006), y + r.normal(0, .014), .05 - s * .06 + r.normal(0, .08)))
    L = [q for q in L if q[1] < 1.58] + [(.17, 1.60, .0), (.255, 1.58, .1)]; stamp(ax, ay, Z, [q for q in M if q[1] < 1.9], paw, .017, .10); stamp(ax, ay, Z, L, hoof, .013, .045); gm = rock(K, 'o2_tsand', [('damp_sand', 1.7)], '#e2cba6', hz, .35); gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .62; K.grid('o2_tgr', X, Y, Z, gm)
    w = K.mat('o2_twat', '#26343a', .035, haze=(20, 800, '#d8cdb8', .8), Specular_IOR_Level=.8, bump=(1.6, .12, .03)); T['w'] = w; w.node_tree.nodes['Noise Texture'].name = 'RIP'; K.box('o2_twt', (900, 420, .02), w, 0, loc=(0, 211, -.012)); hm = K.mat('o2_thill', '#8d8a6a', .95, haze=(60, 900, '#d5cbb9', .88)); x, z = np.meshgrid(np.linspace(-700, 700, 700), np.linspace(0, 1, 60)); K.grid('o2_thl', x, 230 + 260 * z, -.5 + z ** .8 * (16 + 74 * noise(x / 160, x * 0 + 2, 4, 6)), hm)
    bark, leaf = K.mat('o2_tbk', '#4d4234', .95), K.mat('o2_tlf', '#5b6b3c', .6, haze=(40, 900, '#d5cbb9', .8)); TR = [lands.tree(K, 'o2_ttr%d' % i, 40 + i, bark, leaf, h=2.6, leaves=12000, size=.10, spread=.8, blob=(.7, .7, .5)) for i in range(3)]
    for i in range(70): x = r.uniform(-130, 130); o = K.add('o2_ttree', TR[i % 3], loc=(x, 224 + r.uniform(0, 26), -.2), rot=(0, 0, r.uniform(0, 6))); o.scale = (r.uniform(1.4, 3.2),) * 3
    T['hz'] = [(gm, (14, 700, '#d8cdb8', .9)), (w, (20, 800, '#d8cdb8', .8)), (hm, (60, 900, '#d5cbb9', .88)), (leaf, (40, 900, '#d5cbb9', .8))]
    fz = lambda x, y: float(-.085 * (y - (1.75 + .32 * math.sin(x * .9 + 1) + .12 * math.sin(x * 2.7)))); pt = [(s * (.95 + 1.6 * r.random()), r.uniform(-2.2, 1.7)) for s in (-1, 1) for _ in range(260)]; tufts(K, 'o2_ttf', pt, fz, K.mat('o2_tgs', '#7f8f4c', .6, Subsurface_Weight=.15), r, .05, .24, .0026, 9); return T
def mv_tracks(T, K, k, u):
    late = k.get('late'); T['He'].set('dusk' if late else 'gold', toward=(.45, 1), sun=3.5 if late else 6.5, height=.05 if late else .20, sunc='#ff9a5c' if late else '#ffcf96', glow=1.3 if late else 1.1, power=.8 if late else .75); [heavens.haze(K, [m], n, f, '#a98e96' if late else c, q) for m, (n, f, c, q) in T['hz']]
    T['w'].node_tree.nodes['RIP'].noise_dimensions = '4D'; T['w'].node_tree.nodes['RIP'].inputs['W'].default_value = .5 * u
@stage
def gold(b, K):
    """A basket of gold that somebody put down beside a path. Nobody took it; grass and flowers have grown through it."""
    He = Heavens(K, 4000.); He.set('gold', toward=(-.8, .75), sun=6., height=.36, sunc='#ffdca4', glow=1., power=.85); r = np.random.default_rng(5); hz = (14, 700, '#d3d2bb', .85); T = dict(He=He); ht = lambda x, y: .10 * (noise(x * .5, y * .5, 3, 4) - .5) + .025 * (noise(x * 4, y * 4, 5, 4) - .5) - .07 * np.exp(-((x - 1.15 - .18 * y) / .45) ** 2) + 60 * np.clip((np.hypot(x, y) - 60) / 700, 0, 1) * noise(x / 190 + 4, y / 190, 7, 6); q = lands.lod(900, 1600, 6.4); X, Y = np.meshgrid(q, q); gm = rock(K, 'o2_ngr', [('farm_soil', 1.6), ('coast_sand_05', 9.)], '#b9a47c', hz); K.grid('o2_ngd', X, Y, ht(X, Y), gm); fz = one(ht)
    me = prop(K, 'wicker_basket_01'); S_ = me['size'] if me else (.4, .4, .3); f = .62 / max(S_[0], S_[1]); o = K.add('o2_nbk', me, loc=(0, 0, fz(0, 0) - .02), rot=(.05, -.03, .4)); o.scale = (f,) * 3; top = S_[2] * f; print('basket', S_, f, top); gd = K.mat('o2_ngold', '#e2aa3c', .24, 1, bump=(420, .35, .0006))
    pr = [(0, .0011), (.0094, .0011), (.0100, .0016), (.0110, .0016), (.0114, .0010), (.0114, -.0010), (.0110, -.0016), (0, -.0016)]; cm = K.lathe('o2_ncn', pr, gd, 40); cd = weld(K, 'o2_ncoin', [cm]); R = .225
    for i in range(2400): q_ = R * math.sqrt(r.random()); a = r.uniform(0, 6.283); z = top * .80 + .105 * (1 - (q_ / R) ** 1.6) + r.uniform(-.004, .004); o = K.add('o2_nco', cd, loc=(q_ * math.cos(a), q_ * math.sin(a), z), rot=(r.normal(0, .42), r.normal(0, .42), r.uniform(0, 6))); o.scale = (1.25,) * 3
    for i in range(90): a = r.uniform(3.3, 6.2); q_ = .34 + .35 * r.random() ** 2; x, y = q_ * math.cos(a), q_ * math.sin(a); o = K.add('o2_nco', cd, loc=(x, y, fz(x, y) + .006), rot=(r.normal(0, .25), r.normal(0, .25), r.uniform(0, 6))); o.scale = (1.25,) * 3
    pt = []
    while len(pt) < 9000:
        q_ = .20 + (2.2 if len(pt) < 2400 else 16) * r.random() ** (1.4 if len(pt) < 2400 else .8); a = r.uniform(0, 6.283); x, y = q_ * math.cos(a), q_ * math.sin(a)
        if abs(x - 1.15 - .18 * y) > .42 + .2 * r.random() and q_ > .33 and not (y < 0 and q_ < 1.5 and r.random() < .72): pt.append((x, y))
    gs = K.mat('o2_ngs', '#7d9148', .55, Subsurface_Weight=.2); tufts(K, 'o2_ntf', [p_ for p_ in pt if math.hypot(*p_) > 1.25], fz, gs, r, .06, .28, .0026, 7); tufts(K, 'o2_ntf3', [p_ for p_ in pt if math.hypot(*p_) <= 1.25], fz, gs, r, .03, .13, .0018, 7); tufts(K, 'o2_ntf2', [(.21 * math.cos(a), .21 * math.sin(a)) for a in r.uniform(0, 6.28, 26)], lambda x, y: top * .82, gs, r, .06, .22, .0022, 4); fl = [K.mat('o2_nfl%d' % i, c, .5, Subsurface_Weight=.3) for i, c in enumerate(('#f4f1e6', '#e8c04a', '#d8604a'))]; V_ = {i: ([], []) for i in range(3)}
    for i in range(900):
        x, y = pt[int(r.integers(len(pt)))]; j = int(r.choice(3, p=(.5, .35, .15))); v, F_ = V_[j]; z = fz(x, y) + (r.uniform(.12, .30) if math.hypot(x, y) > 1.25 else r.uniform(.05, .13)); a0 = r.uniform(0, 6); k0 = len(v); R_ = r.uniform(.008, .015); v.append((x, y, z)); [v.extend([(x + R_ * math.cos(a0 + p * 1.257 - .4), y + R_ * math.sin(a0 + p * 1.257 - .4), z + .003), (x + R_ * 1.25 * math.cos(a0 + p * 1.257), y + R_ * 1.25 * math.sin(a0 + p * 1.257), z + .005), (x + R_ * math.cos(a0 + p * 1.257 + .4), y + R_ * math.sin(a0 + p * 1.257 + .4), z + .003)]) for p in range(5)]; F_ += [(k0, k0 + 1 + 3 * p, k0 + 2 + 3 * p, k0 + 3 + 3 * p) for p in range(5)]
    [K.mesh('o2_nfw%d' % i, v, F_, fl[i], smooth=False) for i, (v, F_) in V_.items()]
    bark, leaf = K.mat('o2_nbk_', '#5a4c3a', .95), K.mat('o2_nlf', '#5f7440', .6, haze=hz); TR = [lands.tree(K, 'o2_ntr%d' % i, 50 + i, bark, leaf, h=2.4, leaves=14000, size=.09, spread=.8, blob=(.6, .6, .45)) for i in range(2)]
    for i in range(40): y = r.uniform(24, 130); x = r.uniform(-.7, .7) * y; o = K.add('o2_ntree', TR[i % 2], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6))); o.scale = (r.uniform(.9, 1.7),) * 3
    return T
def skin(K, name, cols, sun, glow=.8, hz=None, fs=.03, fd=6.):
    """Dust that shines a little by itself and has no hard edge: attributes al (how thick) and hol (1 on its heads, 0 in its folds)."""
    m = K.D.materials.new(name); m.use_nodes = True; nn, l, N, mt, rng, mixc = look_nodes(m); nn.remove(nn['Principled BSDF']); tc = N('TexCoord'); fn = N('TexNoise'); fn.inputs['Scale'].default_value = fs; fn.inputs['Detail'].default_value = 7; fn.inputs['Roughness'].default_value = .52; l.new(tc.outputs['Object'], fn.inputs['Vector']); bp = N('Bump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = fd; l.new(fn.outputs['Fac'], bp.inputs['Height']); dt = N('VectorMath', operation='DOT_PRODUCT'); dt.inputs[1].default_value = tuple(unit(sun)); l.new(bp.outputs[0], dt.inputs[0]); sh = mt('ADD', mt('MULTIPLY', rng(dt.outputs['Value'], -.95, 1.), rng(at(N, 'hol'), .05, .8, .60, 1.)), mt('MULTIPLY', mt('SUBTRACT', fn.outputs['Fac'], .5), .45)); lw = N('LayerWeight'); lw.inputs[0].default_value = .5; al = mt('MULTIPLY', rng(mt('ADD', at(N, 'al'), mt('MULTIPLY', mt('SUBTRACT', fn.outputs['Fac'], .5), .9)), .20, .80, smooth=True), rng(lw.outputs['Facing'], 1., .72, smooth=True)); q = mixc(rng(sh, .10, .52, smooth=True), cols[0], cols[1]); q = mixc(rng(sh, .50, .95, smooth=True), q, cols[2]); e = N('Emission'); e.name = 'E'; e.inputs[1].default_value = glow; l.new(q, e.inputs[0]); out = e.outputs[0]
    if hz: cd = N('CameraData'); e2 = N('Emission'); e2.inputs[0].default_value = lin(hz[2]); e2.inputs[1].default_value = glow; x = N('MixShader'); l.new(rng(cd.outputs['View Distance'], hz[0], hz[1], 0, hz[3]), x.inputs[0]); l.new(out, x.inputs[1]); l.new(e2.outputs[0], x.inputs[2]); out = x.outputs[0]
    tr = N('BsdfTransparent'); x = N('MixShader'); l.new(al, x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(out, x.inputs[2]); l.new(x.outputs[0], nn['Material Output'].inputs['Surface']); return m
def setattrs(o, **k):
    for n, a in k.items(): (o.data.attributes.get(n) or o.data.attributes.new(n, 'FLOAT', 'POINT')).data.foreach_set('value', np.asarray(a, np.float32).reshape(-1))
def puffs(X, Y, size, seed): return sum(a * domes(X + 3.1 * i * size, Y + 1.7 * i * size, size * q, seed + i) for i, (a, q) in enumerate(((.60, 1.), (.30, .47), (.16, .22)))) / 1.06
BLK = (3.2, 1.6, 74, 47)  # the blocks of the wall: width, height, how many courses, how many in one
@stage
def gap(b, K):
    """Two mountains with one narrow way between them, a road to it, a small village at its foot; and the wall of iron that is built there, burns, is covered in copper, stands, and one day is dust (18:93 to 98)."""
    He = Heavens(K, 14000.); r = np.random.default_rng(18); hz = (260, 6200, '#747f8c', .88); T = dict(He=He, hz=[], G={}); G = T['G']
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    PL = np.array([(1900, -760), (1100, -420), (620, -230), (300, -104), (150, -62), (84, -46), (57, -32), (47, -8), (44, 22), (47, 80), (60, 190), (100, 380), (240, 640), (600, 1000)], float); sg = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(PL, axis=0).T))]); mid = sg[7]; far = np.sort(np.concatenate([mid + 240 * np.sinh(np.linspace(-1, 1, 760) * 2.6) / math.sinh(2.6), np.linspace(0, mid - 241, 330), np.linspace(mid + 241, sg[-1], 160)])); ln = np.linspace(0, sg[-1], 5200); px, py = (np.convolve(np.pad(np.interp(ln, sg, PL[:, i]), 60, 'reflect', reflect_type='odd'), np.hanning(121) / np.hanning(121).sum(), 'valid') for i in (0, 1)); t_ = np.stack([np.gradient(px), np.gradient(py)]); t_ /= np.hypot(*t_); wn = np.hanning(1601) / np.hanning(1601).sum(); lnx, lny = (np.interp(far, ln, np.convolve(np.pad(q, 800, 'edge'), wn, 'valid')) for q in (-t_[1], t_[0])); px, py = np.interp(far, ln, px), np.interp(far, ln, py)  # lnx, lny: which way the whole mountain leans back, the same for a long stretch, so that its top never folds over
    cm = rock(K, 'o2_pcl', [('cliff_side', 46.), ('rock_face_03', 230.)], '#a9a6a2', hz, 1., .55); T['hz'].append(cm); vv = np.linspace(0, 1, 470)
    for s in (-1, 1):
        tx, ty = np.gradient(px, far), np.gradient(py, far); n_ = np.hypot(tx, ty); nx, ny = -ty / n_, tx / n_; u, v = np.meshgrid(far, vv); H_ = 470 + 330 * (noise(far / 300 + 3 * s, far * 0 + 5, 11 + s, 5) - .5) * 2 + 24 * (noise(far / 60, far * 0 + 2, 13 + s, 4) - .5) * 2 + 150 * np.exp(-((far - mid) / 260) ** 2) - 260 * sm((np.abs(far - mid) - 700) / 900); z = v ** 1.35 * H_[None]; q = z / H_[None]; sd = 31 + 7 * s; big = noise(u / 190, z / 210, sd, 5); rid = noise(u / 52, z / 190, sd + 1, 6, ridge=True); st = z / 31 + 2.6 * noise(u / 120, z / 60, sd + 2, 4); led = (st - np.floor(st)) ** 2.2; sm_ = noise(u / 9, z / 13, sd + 3, 5); near = np.exp(-((u - mid - 4) / 44) ** 2) * np.exp(-(z / 150) ** 2)
        d = (88 * (big - .5) + 40 * (rid - .5) - 9 * led * np.clip(3 * big - 1, 0, 1) + 9 * (sm_ - .5)) * (1 - .78 * near) * (1 - .78 * q ** 3); le = -.17 * z - 170 * q ** 4; PX, PY = px[None] + nx[None] * d + lnx[None] * le, py[None] + ny[None] * d + lny[None] * le; K.grid('o2_pcf%d' % s, s * PX, PY, z - 8, cm); w = np.linspace(0, 1, 70)[:, None] ** 1.6 * 460; tx, ty = PX[-1:] - lnx[None] * w, PY[-1:] - lny[None] * w; K.grid('o2_pcp%d' % s, s * tx, ty, z[-1:] - 8 - .12 * w + 44 * (noise(tx / 60, ty / 60, 31 + s, 6, ridge=True) - .5) * sm(w / 50), cm)  # and a top, so that nobody looks into it over its low places
    fy = lambda ax: np.interp(ax, px[:np.argmin(np.abs(far - mid))][::-1], py[:np.argmin(np.abs(far - mid))][::-1]); road = lambda y: 16 * np.sin(y / 120.) * np.clip(-(y + 60) / 200, 0, 1)
    def ht(x, y):
        a = np.abs(x); fh = 330 * np.clip((-y - 1500) / 2200, 0, 1) * noise(x / 520 + 3, y / 520, 15, 7, ridge=True); wo = sm((a - 38) / 20); sc = 17 * (.4 + 1.1 * noise(x / 17, y / 17, 6, 5)) * (wo * np.exp(-np.clip(fy(a) - y, 0, None) / 20) + (1 - wo) * np.exp(-np.clip(56 - a, 0, None) / 20) * np.clip((a - 18) / 28, 0, 1) * np.exp(-np.clip(-34 - y, 0, None) / 16)); q = np.abs(x - road(y)); return fh + 13 * (noise(x / 210, y / 210, 3, 5) - .5) * sm((q - 6) / 60) * np.clip(-(y + 30) / 160, 0, 1) + 1.1 * (noise(x / 14, y / 14, 4, 5) - .5) * sm((q - 3) / 5) + sc - .5 * sm((5 - q) / 2.5)
    qx = lands.lod(1100, 4600, 5.2); X, Y = np.meshgrid(qx, qx - 60); gm = rock(K, 'o2_pgr', [('sandy_gravel', 6.5), ('rocky_terrain_02', 90.)], '#8f8b7f', hz); T['hz'].append(gm); T['gm'] = gm; K.grid('o2_pgd', X, Y, ht(X, Y), gm); rd = rock(K, 'o2_prd', [('coast_sand_05', 5.)], '#d6c6a8', hz); T['hz'].append(rd); yy = np.concatenate([np.linspace(-1500, -640, 200), np.linspace(-638, 900, 900)]); q = np.linspace(-1, 1, 41)[:, None]; w = 4.6 + .8 * noise(yy / 11, yy * 0 + 2, 5, 4); xx = road(yy)[None] + q * w[None]; Yq = np.repeat(yy[None], 41, 0); o = K.grid('o2_prb', xx, Yq, ht(xx, Yq) + .10, rd); attr(o, 'fade', 1 - sm((np.abs(q) + .9 * (noise(xx / 1.6, Yq / 5, 6, 5) - .5) - .38) / .42)); fade(rd, 'fade')
    fz = one(ht); RK = [m for m in (prop(K, q_) for q_ in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if m]
    for i in range(420):
        s_ = r.choice([-1, 1]); a = 44 + 330 * r.random() ** 1.7; y = float(fy(np.array([a]))[0]) - 6 - 60 * r.random() ** 1.6; 
        if a < 58: y = r.uniform(-60, -16)
        z_ = .9 * 11 ** (r.random() ** 2.6); m = RK[i % len(RK)]; ro = (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 6.3)); z_ = min(z_, 1.6) if a < 66 else z_; lo = min(fz(s_ * a + p * z_ * .4, y + w_ * z_ * .4) for p in (-1, 0, 1) for w_ in (-1, 0, 1)); o = K.add('o2_prk', m, loc=(s_ * a, y, lo - z_ * .10), rot=ro);  # it lies as low as the lowest ground under it
        q_ = z_ / max(m['size']); o.scale = (q_, q_ * r.uniform(.8, 1.2), q_ * r.uniform(.8, 1.3))
    # what comes from the other side: dust, no more
    dk = storm(K, 'o2_pst', 760, 640, math.pi * .22, math.pi * .78, cols=('#15110f', '#4a3a30', '#a07a58'), n=(620, 260), seed=17, c=(0, 120), hz=(500, 4200, '#5e6068', .55), size=.36, sun=(.2, -.6, .7), glow=.62); g('dust', dk); T['dm'] = []
    for i, (y, w_, h_, d) in enumerate(((150, 150, 120, .9), (60, 120, 70, .7), (-36, 190, 34, .6))): o, m = lands.veil(K, 'o2_pv%d' % i, w_, h_, (0, y, -3), ('#2c241f', '#b08e6c'), .020 + .012 * i, .34, .64, d, .55, (1, 1, 1.), fade=.3); T['dm'].append((m, d)); g('dust', o)
    # the village
    cl = tile(K, 'o2_pcw', 'clay_plaster', 3., '#a58f74', .95, 1.4, sat=.7); dkm = K.mat('o2_pdk', '#120f0d', .9); lt = T['lit'] = K.mat('o2_plt', '#ffb25c', 1, emit=5); HS = [stonehouse(K, 'o2_ph%d' % i, r, cl, dkm, lt, r.uniform(6, 10), r.uniform(5.5, 8), r.choice([3.0, 3.4, 4.0]), .22) for i in range(9)]; put = []
    for i in range(4000):
        x, y = r.normal(0, 46), -300 + r.normal(0, 46)
        if abs(x - float(road(np.array([y]))[0])) < 9 or not -440 < y < -190 or any((x - p0) ** 2 + (y - p1) ** 2 < 150 for p0, p1 in put): continue
        put.append((x, y)); g('town', K.add('o2_pho', HS[i % 9], loc=(x, y, fz(x, y) + .1), rot=(0, 0, r.normal(0, .3) + math.pi / 2 * r.integers(4))))
        if len(put) > 64: break
    bark, leaf = K.mat('o2_pbk_', '#5a4c3a', .95), K.mat('o2_plf', '#55683f', .7, haze=hz); T['hz'].append(leaf); TR = [lands.tree(K, 'o2_ptr%d' % i, 70 + i, bark, leaf, h=2.2, leaves=7000, size=.13, spread=.7, blob=(.6, .6, .6)) for i in range(4)]; fg = rock(K, 'o2_pfg', [(MINE + 'aerial_grass_rock', 16.)], '#7f9468', hz); T['hz'].append(fg)
    for i in range(1500):
        x, y = r.normal(0, 105), -330 + r.normal(0, 95)
        if not -440 < y < -170 or abs(x - float(road(np.array([y]))[0])) < 9 or r.random() < .45 or math.hypot(x - 28, y + 318) < 34 or math.hypot(x + 30, y + 500) < 60 or any((x - p0) ** 2 + (y - p1) ** 2 < 85 for p0, p1 in put): continue
        o = K.add('o2_ptr_', TR[i % 4], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6.3))); s_ = r.uniform(.55, 1.05); o.scale = (s_, s_, s_ * r.uniform(.9, 1.4)); g('trees', o)
    for i in range(64):  # small green fields
        x, y = r.normal(0, 150), -350 + r.normal(0, 150); w_, d_, an = r.uniform(12, 30), r.uniform(10, 24), r.normal(.1, .25)
        if not -425 < y < -190 or abs(x - float(road(np.array([y]))[0])) < w_ * .8 + 6: continue
        X, Y = np.meshgrid(np.linspace(-w_, w_, 24), np.linspace(-d_, d_, 24)); XX, YY = x + X * math.cos(an) - Y * math.sin(an), y + X * math.sin(an) + Y * math.cos(an); g('trees', K.grid('o2_pfd', XX, YY, ht(XX, YY) + .35 - .8 * sm((np.maximum(np.abs(X) / w_, np.abs(Y) / d_) - .85) / .15), fg))
    for i in range(5): x, y = put[i * 9]; o, m = lands.veil(K, 'o2_psm%d' % i, 9, 34, (x, y, 4), ('#6d7076', '#b9bcc0'), .13, .36, .66, .42, .7, (1, 1, .6), fade=.2); T['dm'].append((m, .42)); g('town', o)
    # the wall: blocks of iron, one course on the other
    bw, bh, nr, nc = BLK; im = K.D.materials.new('o2_piron'); im.use_nodes = True; T['im'] = im; nn, l, N, mt, rng, mixc = look_nodes(im); P = nn['Principled BSDF']; geo = N('NewGeometry'); pos = geo.outputs['Position']; sp = N('SeparateXYZ'); l.new(pos, sp.inputs[0]); X_, Z_ = sp.outputs['X'], sp.outputs['Z']
    def val(n, v=0.): x = N('Value'); x.name = n; x.outputs[0].default_value = v; return x.outputs[0]
    def tn(sc, sx=1., sz=1., det=5, w=0.): mp = N('Mapping'); mp.inputs['Scale'].default_value = (sx, 1, sz); mp.inputs['Location'].default_value = (w, 0, 0); l.new(pos, mp.inputs[0]); t = N('TexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; l.new(mp.outputs[0], t.inputs['Vector']); return t.outputs['Fac']
    def im_(k, size): mp = N('Mapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; l.new(pos, mp.inputs[0]); x = N('TexImage'); x.image = K.D.images.load(os.path.join(H, 'assets', 'rust_coarse_01', k + '.jpg'), check_existing=True); x.projection = 'BOX'; x.projection_blend = .3; l.new(mp.outputs[0], x.inputs[0]); k != 'diff' and setattr(x.image.colorspace_settings, 'name', 'Non-Color'); return x.outputs[0]
    ob = N('ObjectInfo'); rnd = ob.outputs['Random']; df = mixc(.5, im_('diff', 7.), im_('diff', 1.9)); base = mixc(.66, df, '#565b62'); base = mixc(1., base, mixc(rnd, '#b4b5b7', '#e8e4de'), 'MULTIPLY'); HEAT, HTOP, POUR, COP = val('HEAT'), val('HTOP', 40), val('POUR', 200), val('COP')
    ht_ = mt('MULTIPLY', HEAT, mt('MULTIPLY', rng(mt('SUBTRACT', Z_, HTOP), 34, -22, smooth=True), mt('ADD', .52, mt('MULTIPLY', tn(.05, det=3), .75)))); ht_ = mt('MULTIPLY', ht_, mt('ADD', .72, mt('MULTIPLY', rnd, .50)))
    front = mt('ADD', POUR, mt('ADD', mt('MULTIPLY', mt('SUBTRACT', tn(.16, 1, 0, 3), .5), 74.), mt('MULTIPLY', mt('SUBTRACT', tn(.42, 1, 0, 3, 9.), .5), 26.))); up = mt('SUBTRACT', Z_, front); st = tn(.34, 1., .035, 5, 3.); wet = mt('MULTIPLY', rng(up, 0, 1.6, smooth=True), rng(mt('SUBTRACT', st, mt('MULTIPLY', rng(up, 0, 55), .16)), .30, .37, smooth=True)); hot = mt('MULTIPLY', wet, mt('ADD', mt('MULTIPLY', rng(up, 74, 0), .75), .25)); hot = mt('MULTIPLY', hot, mt('SUBTRACT', 1., mt('MULTIPLY', COP, 1.)))
    tmp = mt('MINIMUM', mt('ADD', mt('MULTIPLY', ht_, .82), hot), 1.); rp = N('ValToRGB'); e = rp.color_ramp.elements; e[0].position, e[1].position = 0., 1.; e[0].color, e[1].color = lin('#000000'), lin('#ffb347')
    for p_, c_ in ((.22, '#3a0500'), (.45, '#c22a02'), (.72, '#ff5f0c')): e.new(p_).color = lin(c_)
    l.new(tmp, rp.inputs[0]); l.new(rp.outputs[0], P.inputs['Emission Color']); l.new(mt('MULTIPLY', mt('POWER', tmp, 1.5), 2.1), P.inputs['Emission Strength']); cop = mt('MAXIMUM', wet, mt('MULTIPLY', COP, rng(mt('ADD', st, mt('MULTIPLY', rng(Z_, 0, 118), .10)), .36, .47, smooth=True))); cc = mixc(rng(tn(.35, 1, .4), .35, .7), '#86503a', '#5d7d74'); cc = mixc(rng(tn(.9, 1, .08), .3, .7), cc, '#4d3a33'); l.new(mixc(cop, base, cc), P.inputs['Base Color']); l.new(mt('MULTIPLY_ADD', cop, .15, .55), P.inputs['Metallic']); l.new(mt('SUBTRACT', .62, mt('MULTIPLY', cop, .22)), P.inputs['Roughness']); bp = N('Bump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .10; l.new(mt('ADD', mt('ADD', im_('disp', 7.), mt('MULTIPLY', im_('disp', 1.9), .55)), mt('MULTIPLY', cop, 1.4)), bp.inputs['Height']); l.new(bp.outputs[0], P.inputs['Normal'])
    cd = N('CameraData'); e2 = N('Emission'); e2.name = 'HAZE'; e2.inputs[0].default_value = lin(hz[2]); mr = N('MapRange'); l.new(cd.outputs['View Distance'], mr.inputs[0]); [setattr(mr.inputs[q_], 'default_value', v_) for q_, v_ in (('From Min', hz[0]), ('From Max', hz[1]), ('To Max', hz[3]))]; x = N('MixShader'); l.new(mr.outputs[0], x.inputs[0]); l.new(P.outputs[0], x.inputs[1]); l.new(e2.outputs[0], x.inputs[2]); l.new(x.outputs[0], nn['Material Output'].inputs['Surface']); im.cycles.emission_sampling = 'NONE'; T['hz'].append(im)
    BM = []
    for i in range(7): o = K.box('o2_pbk', (bw * r.uniform(.982, .994), 6., bh * r.uniform(.970, .985)), im, r.uniform(.05, .10)); BM.append(weld(K, 'o2_pbm%d' % i, [o], False))
    T['blk'] = []; T['pos'] = np.zeros((nr * nc, 8))
    for j in range(nr):
        for i in range(nc):
            x = (i - (nc - 1) / 2 + .5 * (j % 2)) * bw; z = (j + .5) * bh - 1.2; y = r.normal(0, .045); k = j * nc + i; T['pos'][k] = (x, y, z, j + .55 * abs(x) / 75 + r.uniform(0, 1.6), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1), r.random()); o = K.add('o2_pb', BM[int(r.integers(7))], loc=(x, y, z), rot=(r.normal(0, .0008), 0, r.normal(0, .0010))); T['blk'].append(o)
    G['wall'] = T['blk']; T['hl'] = [K.area((x, -7, 28), (x * .9, -120, -6), 42, 0, '#ff7a2c', 60) for x in (-26, 26)]; T['sky2'] = K.area((0, -40, 190), (0, 0, 40), 90, 0, '#9fb2cc')
    sk = dust(K, '#ff9a3c', 900, (-44, -30, 0), (44, -8, 90), 9, .16, 14.); g('fire', sk); T['sk'] = sk; T['fv'] = []
    for i, (y, h_, d, c0, c1, pw) in enumerate(((-9, 46, .85, '#8a1c02', '#ffb14a', 3.2), (-14, 26, .8, '#6e1402', '#ffd070', 4.2), (-20, 90, .55, '#1a1412', '#7a4a2c', .7))): o, m = lands.veil(K, 'o2_pfv%d' % i, 112, h_, (0, y, -1), (c0, c1), .055 if i < 2 else .03, .40, .66, d, pw, (1, 1, .55), fade=.12); T['fv'].append((m, d)); g('fire' if i < 2 else 'smoke', o)
    T['cr'] = []
    for i, (y, w_, h_, d) in enumerate(((-8, 170, 120, .95), (-18, 220, 70, .9), (-40, 300, 46, .75))): o, m = lands.veil(K, 'o2_pcr%d' % i, w_, h_, (0, y, -4), ('#4a4038', '#cdb79a'), .024 + .008 * i, .30, .60, d, .75, (1, 1, 1.), fade=.25); T['cr'].append((m, d)); g('crumble', o)
    # ladders somebody brought: the longest reaches a tenth of it
    lw = tile(K, 'o2_plw', 'weathered_planks', 1.2, '#8d6c4a', None, 1.4) if os.path.exists(os.path.join(D, 'assets', 'weathered_planks', 'diff.jpg')) else K.mat('o2_plw', '#7a5a3c', .9); old = set(K.D.objects); [K.lathe('o2_pls', [(0, 0), (.13, 0), (.10, 15), (0, 15)], lw, 12, loc=(q, 0, 0)) for q in (-.55, .55)]; [K.lathe('o2_pls', [(0, -.62), (.055, -.62), (.055, .62), (0, .62)], lw, 8, loc=(0, 0, .5 + .52 * i), rot=(0, math.pi / 2, 0)) for i in range(28) if i not in (17, 22)]; lad = weld(K, 'o2_plad', [o for o in K.D.objects if o not in old])
    for x, y, tl, yaw in ((-13, -7.4, .285, .0), (-4.5, -7.0, .27, .05), (9., -7.8, .30, -.06)): o = K.add('o2_pla', lad, loc=(x, y, fz(x, y) - .1), rot=(-tl, 0, yaw)); g('ladder', o)
    for x, y, yaw in ((-20, -15, 1.2), (3, -13, -.9)): o = K.add('o2_pla', lad, loc=(x, y, fz(x, y) + .18), rot=(math.pi / 2, 0, yaw)); g('ladder', o)
    # iron waiting on the road
    for i in range(46): L_ = i // 14; k = i % 14; sd = -1 if k < 7 else 1; x = sd * (8.2 + 3.5 * (k % 7 % 3) + r.normal(0, .15)) + (1.2 if L_ else 0); y = -96 - 6.6 * (k % 7 // 3) + r.normal(0, .2); o = K.add('o2_ppl', BM[i % 7], loc=(x, y, fz(x, y) + bh * (.5 + L_)), rot=(r.normal(0, .01), r.normal(0, .01), r.normal(0, .06) + (.5 if k % 7 == 6 else 0))); g('pile', o)
    # near the camera, far down the road: the cloth, the tools, the burnt houses. At this place the road runs straight to the gap.
    ox, oy = float(road(np.array([-620.]))[0]) + 6.5, -620.; oz = fz(ox, oy) + .16; T['near'] = (ox, oy, oz); a = np.linspace(-1, 1, 260); X, Y = np.meshgrid(a, a); f_ = .018 * noise(X * 3, Y * 3, 3, 5) + .012 * np.abs(noise(X * 2.2 + Y, Y * 1.4, 5, 3) - .5); GX, GY = np.meshgrid(np.linspace(-9, 9, 700), np.linspace(-5, 11, 620)); nz = lambda x, y: oz + .10 * (noise(x * .6, y * .6, 3, 5) - .5) + .018 * (noise(x * 6, y * 6, 5, 4) - .5) + .10; g('cloth', K.grid('o2_png', ox + GX, oy + GY, nz(GX, GY) - .5 * sm((np.hypot(GX / 9, (GY - 3) / 8) - .82) / .18), lands.ground(K, 'o2_pnm', [('sandy_gravel', 1.5)], '#a39a88'))); G['tools'] = [G['cloth'][0]]; G['ruin'] = []
    rug = tile(K, 'o2_prug', 'quatrefoil_jacquard_fabric', .5, '#7a2f2a', .95, 1.); g('cloth', K.grid('o2_pcl_', ox + X * .62 * (1 + .03 * noise(Y * 3, X * 0, 3, 3)), oy + Y * .46 * (1 + .04 * noise(X * 3, Y * 0, 4, 3)), nz(X * .62, Y * .46) + .012 + f_, rug)); gd, sv = K.mat('o2_pgold', '#dfa63c', .26, 1, bump=(420, .35, .0006)), K.mat('o2_psilv', '#c9ccd2', .24, 1, bump=(420, .35, .0006)); pr = [(0, .0011), (.0094, .0011), (.0100, .0016), (.0110, .0016), (.0114, .0010), (.0114, -.0010), (.0110, -.0016), (0, -.0016)]; CN = [weld(K, 'o2_pcoin%d' % i, [K.lathe('o2_pcn', pr, m_, 40)]) for i, m_ in enumerate((gd, sv))]
    for i in range(760):
        hp, (cx, cy) = i % 3, ((-.17, .03), (.16, .08), (.02, -.14))[i % 3]; q_ = .125 * math.sqrt(r.random()) if i < 640 else .36 * r.random() ** .7; an = r.uniform(0, 6.283); x, y = cx + q_ * math.cos(an), cy + q_ * math.sin(an) * .9; z = nz(x, y) + .022 + (.075 * max(0, 1 - q_ / .125) ** .9 if i < 640 else 0) + r.uniform(0, .004); o = K.add('o2_pc_', CN[0 if hp != 1 else 1], loc=(ox + x, oy + y, z), rot=(r.normal(0, .30), r.normal(0, .30), r.uniform(0, 6))); o.scale = (1.2,) * 3; g('cloth', o)
    [g('cloth', ring(K, 'o2_pbr', .034, .0042, gd if i % 2 else sv, loc=(ox + x, oy + y, nz(x, y) + .03), rot=(.25 * i, .2, 0))) for i, (x, y) in enumerate(((.36, -.10), (.40, -.05), (-.38, .20), (-.05, .24)))]; bb = prop(K, 'brass_pot_01'); o = K.add('o2_pbb', bb, loc=(ox + .36, oy + .22, nz(.36, .22) + .015)); o.scale = (.24 / max(bb['size']),) * 3; g('cloth', o)
    tx, ty = -1.9, .1; wdm = tile(K, 'o2_pwd', 'wood_table_worn', .8, '#6d4c33', None, 1.4); rp_ = K.mat('o2_prp', '#86693f', .98, bump=(420, .7, .0012))
    for i, (x, y, z, a_) in enumerate(((-.55, .62, 0, .06), (.42, .70, 0, -.05), (-.05, .66, 1, .02))): o = K.box('o2_ptb', (.92, .44, .40), im, .025, loc=(ox + tx + x, oy + ty + y, nz(tx + x, ty + y) + .20 + .405 * z), rot=(0, 0, a_)); g('tools', o)
    for nm, x, y, rot_, s_ in (('sledgehammer_01', -.36, .33, (-.30, .06, .10), .98), ('wooden_hammer_01', .16, .10, (0, 0, 1.9), .34), ('sledgehammer_01', .60, .36, (-.33, -.10, -.12), .92)):
        me = own(prop, K, nm); age(me, '#a87c55'); S_ = me['size']; print(nm, tuple(round(q_, 2) for q_ in S_)); o = K.add('o2_ptl', me, loc=(ox + tx + x, oy + ty + y, nz(tx + x, ty + y) + .01), rot=rot_); o.scale = (s_ / max(S_),) * 3; g('tools', o)
    me = prop(K, 'wicker_basket_01'); o = K.add('o2_pwb', me, loc=(ox + tx - .72, oy + ty - .02, nz(tx - .72, ty) + .0), rot=(0, 0, .6)); o.scale = (.40 / max(me['size']),) * 3; g('tools', o)
    t = np.concatenate([np.linspace(-2.8, 0, 160), np.linspace(.02, 7 * 6.283, 1500)]); ou = np.clip(-t, 0, None); R_ = .15 * (1 + .5 * ou) + .008 * np.sin(t * 1.7); P_ = np.stack([ox + tx + .52 + R_ * np.cos(t) + .004 * np.sin(t * .9), oy + ty - .10 + R_ * np.sin(t), nz(tx + .52 + R_ * np.cos(t), ty - .1 + R_ * np.sin(t)) + .016 + .0225 * np.clip(t, 0, None) / 6.283], -1); [g('tools', o) for o in cord(K, 'o2_prr', P_, .0125, rp_)]
    # houses after they came through
    rx, ry = float(road(np.array([-520.]))[0]), -520.; ch = K.mat('o2_pch', '#15110f', .9, bump=(16, 1., .03)); sw = tile(K, 'o2_psw', 'stone_01' if os.path.exists(os.path.join(D, 'assets', 'stone_01', 'diff.jpg')) else 'clay_plaster', 2.2, '#8f8475', .95, 1.6, sat=.6); T['ruin'] = (rx, ry, fz(rx, ry))
    for i, (x, y, L_, a_, h_) in enumerate(((-6.2, 0, 6.5, 1.45, 3.0), (-9, 4.2, 6., .05, 2.6), (6.6, 1.5, 7., 1.62, 2.8), (9.6, 6, 6.4, -.06, 3.2), (-7.2, 13, 7., 1.5, 3.2), (7.4, 15, 7.6, 1.6, 3.), (-11.5, 20, 9., .1, 2.7), (12, 24, 9, -.1, 3.))):
        t = np.linspace(-L_ / 2, L_ / 2, 60); tp = h_ * (.30 + .95 * noise(t * .55 + 7 * i, t * 0 + i, 40 + i, 5)) + .20 * (noise(t * 3.1, t * 0 + i, 50 + i, 3) - .5); o = stand(K, K.flat('o2_prw', [[(-L_ / 2, -.8)] + list(zip(t, tp)) + [(L_ / 2, -.8)]], .5, .05, sw, loc=(rx + x, ry + y, fz(rx + x, ry + y)), rot=(math.pi / 2, 0, a_))); g('ruin', o)
    for i, (x, y, z, L_, rt) in enumerate(((-4.6, -.6, .9, 4.2, (.0, .55, .3)), (-5.2, .8, .7, 4.6, (.2, .42, -.4)), (5.0, .6, .8, 4.4, (0, -.5, .2)), (4.6, 2.4, .5, 3.6, (0, -.24, -.7)), (-5.4, 11, .8, 5, (0, .5, .5)), (6, 13, .9, 5, (0, -.45, .4)), (-2.8, -1.4, .16, 2.6, (.05, .02, 1.0)))): g('ruin', K.box('o2_pbe', (L_, .20, .20), ch, .03, loc=(rx + x, ry + y, fz(rx + x, ry + y) + z), rot=rt))
    for i in range(90): s_ = r.choice([-1, 1]); x, y = s_ * (2.6 + 6 * r.random()), r.uniform(-3, 24); m = RK[i % len(RK)]; z_ = r.uniform(.12, .55); o = K.add('o2_prs', m, loc=(rx + x, ry + y, fz(rx + x, ry + y) - .03), rot=(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6))); o.scale = (z_ / max(m['size']),) * 3; g('ruin', o)
    o = K.lathe('o2_pjg', [(0, 0), (.09, 0), (.15, .08), (.18, .19), (.15, .31), (.08, .37), (.072, .42), (.095, .445), (.08, .445), (.058, .41), (.13, .30), (0, .10)], K.mat('o2_pjm', '#74503a', .9, bump=(26, .5, .004)), 64, loc=(rx + 1.5, ry - 1.9, fz(rx + 1.5, ry - 1.9) + .16), rot=(1.62, .1, 1.1)); g('ruin', o); T['rv'] = []
    for i, (x, y, w_, h_, d) in enumerate(((-7, 6, 7, 16, .75), (8, 9, 8, 20, .7), (-8, 22, 10, 26, .7), (0, 40, 60, 9, .5))): o, m = lands.veil(K, 'o2_prv%d' % i, w_, h_, (rx + x, ry + y, fz(rx, ry) + .2), ('#1c1a1a', '#86807a'), .20 if i < 3 else .07, .34, .66, d, .45, (1, 1, .55), fade=.15); T['rv'].append((m, d)); g('ruin', o)
    T['em'] = [K.point((rx - 5.4, ry + 1.2, fz(rx, ry) + .4), 0, '#ff6a20', .3), K.point((rx + 6.0, ry + 3, fz(rx, ry) + .4), 0, '#ff6a20', .3)]; return T
def mv_gap(T, K, k, u):
    on = k.get('on', '').split(); [setattr(o, 'hide_render', n not in on) for n, L in T['G'].items() if n != 'wall' for o in L]; [setattr(o, 'hide_render', False) for n in on if n in T['G'] and n != 'wall' for o in T['G'][n]]
    m = k.get('sky', 'iron'); hz = dict(iron=(260, 6200, '#66717f', .88), pearl=(300, 5200, '#a9a8b8', .88), gold=(300, 5600, '#d6c4a4', .84), night=(200, 5200, '#1f2b3c', .92))[m]; heavens.haze(K, T['hz'], *hz)
    if m == 'iron': T['He'].set('iron', toward=k.get('to', (-.8, -.55)), sun=k.get('sun', 4.2), height=.8, sunc='#cdd8e6', soft=.25, glow=1.2, power=k.get('pw', 2.3))
    elif m == 'pearl': T['He'].set('pearl', toward=k.get('to', (-.9, -.5)), sun=k.get('sun', 4.5), height=.55, sunc='#ffe0c0', glow=1., power=1.1)
    elif m == 'gold': T['He'].set('gold', toward=k.get('to', (-.9, -.35)), sun=k.get('sun', 6.5), height=.50, sunc='#ffe2b8', glow=1., power=1.)
    else: T['He'].set('night', toward=(.2, 1), moon=k.get('moon', 1.1), moonto=(.5, .7, -.7), glow=.5, power=.7)
    n = T['im'].node_tree.nodes; q = lambda name, v: setattr(n[name].outputs[0], 'default_value', float(v)); heat = mix(*k.get('heat', (0, 0)), ease(0, 1, u)); q('HEAT', heat); q('HTOP', mix(*k.get('htop', (20, 20)), ease(0, 1, u))); q('POUR', mix(*k.get('pour', (400, 400)), u)); q('COP', k.get('cop', 0))
    e = mix(*k.get('lamp', (0, 0)), ease(0, 1, u)) * (1 + .05 * math.sin(u * 47) + .04 * math.sin(u * 91 + 1)); [setattr(o.data, 'energy', e) for o in T['hl']]
    if 'wall' in on:
        c = mix(*k.get('built', (999, 999)), u); fall = k.get('fall'); P = T['pos']
        for o, p in zip(T['blk'], P):
            if fall:
                a = mix(*fall, u) * 1.0 - (.55 * (1 - p[2] / 118) + .45 * p[7]); a = max(0., a) * 3.0; o.hide_render = bool(a > 1.5); o.location = (p[0] + 5 * p[4] * a * a, p[1] - 9 * a * (.5 + p[7]), max(-2, p[2] - 52 * a * a)); o.rotation_euler = (1.8 * p[5] * a, 1.6 * p[6] * a, 1.2 * p[4] * a); s_ = max(.05, 1 - .62 * a); o.scale = (s_, s_, s_)
            else: a = np.clip((c - p[3]) * .9, 0, 1); o.hide_render = bool(a <= 0); o.location = (p[0], p[1], p[2] + 2.6 * (1 - a) ** 2); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
    else: [setattr(o, 'hide_render', True) for o in T['blk']]
    t = u * k.get('secs', 3.); w = k.get('wind', 5.); [lands.blow(m_, t + 3 * i, (w * .4, -.0, .5 * w * (i > 2)), 1.) for i, (m_, d) in enumerate(T['dm'])]; [(lands.blow(m_, 9 * u + i, (.6, 0, 3.4 if i < 2 else 2.), 5.), setattr(m_.node_tree.nodes['DENS'].outputs[0], 'default_value', d * min(1., heat * 1.3 + (i > 1) * .2))) for i, (m_, d) in enumerate(T['fv'])]; T['sk'].location = (3 * u, -5 * u, 34 * u - 14); [lands.blow(m_, 3 * u + i, (.5, 0, 1.4), 2.) for i, (m_, d) in enumerate(T['rv'])]; T['lit'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k.get('lit', 4.)
    if k.get('fall'): f = mix(*k['fall'], u); [(lands.blow(m_, 6 * u + i, (.8, 0, 2.2), 2.4), setattr(m_.node_tree.nodes['DENS'].outputs[0], 'default_value', d * ease(0, .55, f))) for i, (m_, d) in enumerate(T['cr'])]
@stage
def hole(b, K):
    """Close to the foot of the wall: iron and old copper, a seam, and in it a small hole. Light comes through it (al-Bukhari 3346)."""
    K.world('#3a475c', .42); r = np.random.default_rng(3); T = {}; ir = own(tile, K, 'o2_eir', 'rust_coarse_01', 1.5, '#8d8a88', .55, 1.6, sat=.8); ir.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .45; cu = own(tile, K, 'o2_ecu', 'rust_coarse_01', .8, '#9a6a4c', .38, 1.2, sat=.9); cu.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .8
    a = np.linspace(0, 2 * math.pi, 90, endpoint=False); R = .056 * (1 + .30 * (noise(np.cos(a) * 1.6 + 5, np.sin(a) * 1.6 + 5, 3, 4) - .5) * 2 + .10 * np.sin(a * 7)); hx, hz_ = .03, 1.02; ho = [(hx + q * math.cos(t), hz_ + q * 1.12 * math.sin(t)) for q, t in zip(R, a)]
    K.flat('o2_emid', [[(-.86, .60), (-.86, 1.40), (.84, 1.40), (.84, .60)], ho[::-1]], .34, .014, ir, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0))
    for x0, x1, z0, z1 in ((-2.6, -.875, .60, 1.40), (.855, 2.6, .60, 1.40), (-2.6, -.02, 1.415, 2.2), (-.005, 2.6, 1.415, 2.2), (-2.6, .10, -.22, .585), (.115, 2.6, -.22, .585), (-2.6, -.9, 2.215, 3.2), (-.885, .9, 2.215, 3.2), (.915, 2.6, 2.215, 3.2)): K.box('o2_ebk', (x1 - x0, .34, z1 - z0), ir, .014, loc=((x0 + x1) / 2, r.normal(0, .006), (z0 + z1) / 2))
    for i in range(26):  # copper that once ran down
        x = r.uniform(-1.5, 1.5); L_ = r.uniform(.5, 2.4); w = r.uniform(.015, .05); z = np.linspace(0, 1, 90); q = np.linspace(-1, 1, 11)[:, None]; zz = 3.2 - z * L_ * 1.25; xx = x + .05 * (noise(z * 4 + i, z * 0 + 3, i, 3) - .5); ww = w * (1 + .5 * (noise(z * 9 + i, z * 0, i + 50, 3) - .5)) * np.where(z > .94, np.sqrt(np.clip(1 - ((z - .94) / .06) ** 2, 0, 1)), 1); near = np.any(np.hypot(xx - hx, zz - hz_) < .11 + w)
        if near: continue
        K.grid('o2_ecs', xx[None] + q * ww[None], -.172 - .012 * np.sqrt(np.clip(1 - q ** 2, 0, 1)) * np.minimum(1, ww[None] / .012), np.repeat(zz[None], 11, 0), cu)
    fl = rock(K, 'o2_efl', [('sandy_gravel', 1.1)], '#8d8377'); q = np.linspace(-3, 3, 420); X, Y = np.meshgrid(q, q - 1.5); K.grid('o2_egd', X, Y, .03 * noise(X * 3, Y * 3, 3, 5) - .22 + .24 * np.exp(-((Y + .1) / .35) ** 2) * (.4 + .6 * noise(X * 2, Y * 2, 5, 4)), fl); lp = K.mat('o2_elp', '#ffd9a0', 1, emit=9); T['lp'] = lp; K.box('o2_eli', (1.4, .02, 1.4), lp, 0, loc=(hx, .60, hz_)); T['sp'] = K.D.lights.new('o2_esp', 'SPOT'); T['sp'].energy = 0; T['sp'].color = lin('#ffd9a4')[:3]; T['sp'].spot_size = .42; T['sp'].shadow_soft_size = .012; o = K.add('o2_espo', T['sp'], loc=(hx + .055, .55, hz_ + .30)); o.rotation_euler = mathutils.Vector((-.055, -.55, -.30)).to_track_quat('-Z', 'Y').to_euler(); m = shaft(K, 'o2_eray', '#ffe0b0', .5, .9); T['rm'] = m; d = unit((-.05, -.55, -.22)); T['ray'] = [beam(K, m, (hx, -.09, hz_ + .004), d, 1.8, .115, (.3, -2., 1.2)), beam(K, m, (hx + .014, -.09, hz_ + .012), d, 1.6, .06, (.3, -2., 1.2))]
    T['du'] = dust(K, '#ffe6c0', 90, (-.20, -.62, .45), (.14, -.18, 1.05), 5, .0008, 1.6); T['cb'] = [K.box('o2_ecb', (q_, q_ * .7, q_ * .8), ir, q_ * .2, loc=(0, 0, -9)) for q_ in r.uniform(.006, .02, 14)]; T['r'] = r.random((14, 4)); K.area((-2.4, -2.0, 3.0), (0, 0, 1), 1.0, 190, '#9fbce4'); K.area((2.2, -2.2, .6), (0, 0, 1), 1., 26, '#5f7ba6'); return T
def mv_hole(T, K, k, u):
    w = ease(0, .8, u) * (1 + .03 * math.sin(u * 60)); T['lp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3 + 11 * w; T['sp'].energy = 30 + 240 * w; T['rm'].node_tree.nodes['P'].outputs[0].default_value = .04 + .11 * w; T['du'].location = (.02 * u, -.06 * u, -.05 * u)
    for o, q in zip(T['cb'], T['r']): t = u * 2.8 - q[0] * 2.2; o.location = (.03 + .06 * (q[1] - .5) + .05 * (q[1] - .5) * t, -.17 - .10 * max(0, t) * (.4 + q[2]), max(-.10, .985 - 4.9 * max(0, t) ** 2 * .35)); o.rotation_euler = (q[1] * 6 + 5 * t, q[2] * 6 + 3 * t, 0); o.hide_render = bool(t < 0)
@stage
def flood(b, K):
    """Bare hills, one behind another, and dust that comes down from all of them at once (21:96). Nobody is seen in it."""
    He = Heavens(K, 9000.); He.set('iron', toward=(-.9, .25), sun=4.5, height=.55, sunc='#ffd9b4', soft=.12, glow=1.2, power=2.1); T = dict(He=He); hz = (160, 4600, '#8b8178', .84); r = np.random.default_rng(4)
    def ht(x, y): q = np.clip((y - 30) / 420, 0, 1); return 6 * (noise(x / 40, y / 40, 3, 5) - .5) + 300 * q ** 1.15 * (.12 + 1.15 * sm((noise(x / 190 + 2, y / 230, 7, 4, .42) - .25) / .55)) + 16 * q * (noise(x / 38, y / 38, 5, 5) - .5) + 60 * np.exp(-(((x + 95) / 80) ** 2 + ((y - 200) / 90) ** 2)) + 74 * np.exp(-(((x - 120) / 90) ** 2 + ((y - 260) / 100) ** 2)) + 700 * np.clip((y - 700) / 2200, 0, 1) * noise(x / 900 + 5, y / 900, 8, 7, ridge=True)
    q = lands.lod(1000, 4200, 4.4); X, Y = np.meshgrid(q, q + 200); K.grid('o2_fgd', X, Y, ht(X, Y), rock(K, 'o2_fgr', [('sandy_gravel', 8.), ('rock_face_03', 130.)], '#9d8f7e', hz)); T['v'] = []; fz = one(ht)
    for i, (y, w, h, sc, d) in enumerate(((640, 1700, 470, .0062, .97), (500, 1400, 390, .0074, .97), (390, 1150, 300, .009, .97), (300, 950, 230, .011, .96), (225, 760, 165, .015, .95), (160, 600, 108, .020, .93), (105, 460, 62, .028, .88))): z0 = min(fz(x, y) for x in np.linspace(-w * .3, w * .3, 40)); o, m = lands.veil(K, 'o2_fv%d' % i, w, h, (0, y, z0 - 8), ('#5a4535', '#e0c09a'), sc, .27, .53, d, .70, (1, 1, 1.25), fade=.42); T['v'].append((m, d))
    return T
def mv_flood(T, K, k, u):
    a = mix(*k.get('go', (.1, .8)), u)
    for i, (m, d) in enumerate(T['v']): c = ease(i * .10 - .25, i * .10 + .30, a); m.node_tree.nodes['DENS'].outputs[0].default_value = d * c; lands.blow(m, 7 * u + 2.3 * i, (.8 * (-1) ** i, 0, -3.2 + .25 * i), 3.)
@stage
def lake(b, K):
    """A great lake between hills; then its bed: cracked mud, and a boat that lies where the water was."""
    He = Heavens(K, 7000.); T = dict(He=He); hz = (60, 3000, '#b9a892', .86); T['hz'] = []; r = np.random.default_rng(12)
    def ht(x, y): sh = -5 + 3 * np.sin(x / 17) + 8 * (noise(x / 40, x * 0 + 2, 4, 3) - .5); d = np.minimum(y - sh, 520 + .15 * np.abs(x) - y); return np.where(d < 0, -d * .055, -.050 * d / (1 + d / 260)) + .10 * (noise(x / 5, y / 5, 3, 4) - .5) + 300 * np.clip((y - 640) / 1500, 0, 1) * (.2 + noise(x / 520 + 1, y / 520, 7, 7, ridge=True)) + 260 * np.clip((np.abs(x) - 380 - .25 * y) / 900, 0, 1) * noise(x / 400, y / 400, 9, 7, ridge=True)
    T['ht'] = ht; q = lands.lod(1000, 3600, 5.8); X, Y = np.meshgrid(q, q + 12); gm = rock(K, 'o2_kgr', [('mud_cracked_dry_03', 3.4), ('brown_mud_dry', 31.)], '#cdc0ae', hz, 1.2, .62); T['hz'].append(gm)
    nn, l, N, mt, rng, mixc = look_nodes(gm); P = nn['Principled BSDF']; src = P.inputs['Base Color'].links[0].from_socket; sz = N('SeparateXYZ'); l.new(N('NewGeometry').outputs['Position'], sz.inputs[0]); wv = N('Value'); wv.name = 'WETV'; wf = mt('MULTIPLY', rng(sz.outputs['Z'], .16, -.04, smooth=True), wv.outputs[0]); l.new(mixc(wf, src, mixc(1., src, '#7d6f63', 'MULTIPLY')), P.inputs['Base Color']); l.new(mt('SUBTRACT', .95, mt('MULTIPLY', wf, .62)), P.inputs['Roughness']); T['gm'] = gm; K.grid('o2_kgd', X, Y, ht(X, Y), gm); w = K.mat('o2_kwat', '#14262e', .05, haze=(60, 3000, '#b9a892', .8), Specular_IOR_Level=.8, bump=(.8, .16, .05)); w.node_tree.nodes['Noise Texture'].name = 'RIP'; w.node_tree.nodes['RIP'].noise_dimensions = '4D'; T['w'] = w; T['hz'].append(w); T['wt'] = K.box('o2_kwt', (5000, 560, .02), w, 0, loc=(0, 270, 0))
    wm = K.mat('o2_kwet', '#1a130d', .22, haze=hz, bump=(2.2, .5, .03)); T['ring'] = wm; pk, dk = tile(K, 'o2_kpl', 'wood_table_worn', 1.3, '#8a6a4c', bump=1.8), tile(K, 'o2_kdk', 'wood_table_worn', .9, '#54402f', bump=1.8); rp_ = tile(K, 'o2_krp', 'rough_linen', .12, '#b99a6c', rough=.98)
    e = T['boat'] = K.empty('o2_kbt'); t = np.linspace(-1, 1, 110); half = lambda q, h: (1 - np.abs(q) ** 2.6) ** .75 * (.35 + .65 * h ** .55) * .92; top = lambda q: .72 + .55 * np.abs(q) ** 2.4; keel = lambda q: -.10 + .30 * np.abs(q) ** 4
    for sd in (-1, 1):
        for i in range(8): h0, h1 = i / 8, (i + 1.18) / 8; hh = np.linspace(h0, min(h1, 1.), 4)[:, None]; T_ = np.repeat(t[None], 4, 0); o = K.grid('o2_kp', T_ * 2.9, sd * (half(T_, hh) + .018 * (1 - (hh - h0) * 8 / 1.18)), keel(T_) + (top(T_) - keel(T_)) * hh, pk, par=e); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .028; m.offset = 0
        o = K.grid('o2_kr', np.repeat((t * 2.92)[None], 2, 0), np.stack([sd * (half(t, 1.) - .03), sd * (half(t, 1.) + .05)]), np.stack([top(t) + .02] * 2), dk, par=e); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .05
    [K.box('o2_ks', (.10, .09, 1.35), dk, .02, loc=(q * 2.93, 0, .72), rot=(0, q * .16, 0), par=e) for q in (-1, 1)]; [K.box('o2_kse', (.24, 2 * float(half(np.array([q]), .72)[0]) - .03, .04), pk, .008, loc=(q * 2.9, 0, .50), par=e) for q in (-.55, -.1, .38)]; [K.box('o2_kri', (.05, 2 * float(half(np.array([q]), .5)[0]) - .06, .05), dk, .01, loc=(q * 2.9, 0, .10), par=e) for q in (-.7, -.33, .14, .6)]; [K.lathe('o2_koa', [(0, 0), (.02, 0), (.02, 2.0), (.06, 2.15), (.06, 2.6), (0, 2.65)], pk, 16, loc=(-1.2, .25 + q, .62), rot=(0, 1.5, .02), par=e).__setattr__('scale', (1, .5, 1)) for q in (-.2, .1)]
    fz = one(ht); T['at'] = (3.4, 21.); g = [tube(K, 'o2_krope', [(3.4 - 2.6 + .5 * math.sin(a * 5) * a * .4, 21 - 1.6 - a * 7.5, fz(3.4 - 2.6, 21 - 1.6 - a * 7.5) + .03) for a in np.linspace(0, 1, 40)], .018, rp_)]; T['rope'] = g; st = prop(K, 'namaqualand_boulder_05'); o = K.add('o2_kst', st, loc=(.9, 11.7, fz(.9, 11.7) - .05)); o.scale = (.62 / max(st['size']),) * 3; T['stone'] = o
    T['v'] = [lands.veil(K, 'o2_kv%d' % i, 900, 40 + 50 * i, (0, 330 + 200 * i, -14), ('#8c7660', '#e0c8a8'), .012, .34, .64, .5, .8, (1, 1, 1.8), fade=.2)[1] for i in range(2)]; return T
def mv_lake(T, K, k, u):
    lv = mix(*k.get('level', (-99, -99)), ease(.0, 1., u)); dry = lv < -50; T['gm'].node_tree.nodes['WETV'].outputs[0].default_value = float(not dry); T['He'].set('gold' if not dry else 'day', toward=(-.5, 1) if not dry else (-1, -.25), sun=5. if not dry else 5.5, height=.28 if not dry else .55, sunc='#ffcf9a' if not dry else '#fff0d8', glow=1., power=.7 if not dry else .8); heavens.haze(K, T['hz'], 60, 3000, '#c9b08e' if not dry else '#cdbfa8', .86); T['wt'].hide_render = dry; T['wt'].location = (0, 270, lv); T['w'].node_tree.nodes['RIP'].inputs['W'].default_value = 1.2 * u; x, y = T['at']; bd = float(T['ht'](np.array([x]), np.array([y]))[0]); fl = max(lv - .18, bd + .06); g = 1 - np.clip((fl - bd - .06) / .5, 0, 1); T['boat'].location = (x, y, fl); T['boat'].rotation_euler = (.03 + .26 * g, -.02, .62); [setattr(o, 'hide_render', not dry) for o in T['rope']]; [lands.blow(m, 5 * u + i, (2., 0, .1)) for i, m in enumerate(T['v'])]
@stage
def tur(b, K):
    """A mountain by night, and dust that lies around it like a sea. Up on a ledge some mats are spread on the rock. In the last picture the dust is gone and the land is empty and still under the moon."""
    He = Heavens(K, 12000.); He.set('night', toward=(-.3, 1), moon=3.2, moonto=(.62, .55, -.52), milky=(4.5, 3.679, 3.561), glow=1.); T = dict(He=He); hz = (500, 9000, '#1a2c47', .92); r = np.random.default_rng(6); lx, ly = 0., 0.
    def mt_(x, y): d = np.hypot(x / 1.15, y); q = np.clip(1 - d / 900, 0, 1); return 900 * q ** 1.7 * (.42 + .72 * noise(x / 420 + 2, y / 420 + 1, 5, 9, .52, ridge=True)) + 26 * (noise(x / 60, y / 60, 6, 6) - .5) * np.minimum(1, q * 5)
    def ht(x, y): return -4 + 14 * noise(x / 300, y / 300, 3, 5) + mt_(x, y - 1500) + 420 * np.clip((np.hypot(x, y - 1500) - 2600) / 3000, 0, 1) * noise(x / 900, y / 900, 9, 7, ridge=True)
    q = lands.lod(900, 9000, 2.6); X, Y = np.meshgrid(q, q + 1500); gm = rock(K, 'o2_rgr', [('rocky_terrain_02', 60.), ('rock_face_03', 420.)], '#8d8a86', hz); K.grid('o2_rgd', X, Y, ht(X, Y), gm); a = np.linspace(-1, 1, 820); X, Y = np.meshgrid(a * 3300, 1500 + a * 3300); Z = ht(X, Y); T['S'] = (X, Y, Z); sk = T['sea'] = K.grid('o2_rse', X, Y, Z * 0, skin(K, 'o2_rdu', ('#0b0b0d', '#2c2a2b', '#74675a'), (-.62, -.55, .56), .36, (500, 9000, '#1a2c47', .9), 1 / 150, 30.)); sk.visible_shadow = False
    # the ledge: its own rock, high in the air of the same night
    lz = T['lz'] = 1500.; e = T['ledge'] = K.empty('o2_rle', (0, -4000, lz)); u, v = np.meshgrid(np.linspace(-9, 9, 760), np.linspace(-4, 9, 560)); rim = 5.0 + 1.2 * (noise(u * .5, u * 0 + 3, 4, 5) - .5) * 2; zz = .16 * (noise(u * .7, v * .7, 3, 6) - .5) + .05 * (noise(u * 3, v * 3, 5, 5) - .5) - 9 * sm((v - rim) / 1.4) ** 1.3 + 1.9 * sm((np.abs(u) - 3.6 - .8 * noise(v * .6, v * 0 + 5, 8, 4)) / 2.2) * (.4 + noise(u * .8, v * .8, 9, 6)) * (v < rim + .4); lm = rock(K, 'o2_rlm', [('rock_face_03', 3.6), ('cliff_side', 9.)], '#9a948c'); K.grid('o2_rlg', u, v, zz, lm, par=e); hz1 = lambda x, y: .16 * (float(noise(np.array([x * .7]), np.array([y * .7]), 3, 6)[0]) - .5) + .05 * (float(noise(np.array([x * 3.]), np.array([y * 3.]), 5, 5)[0]) - .5)
    ms = [tile(K, 'o2_rm%d' % i, t, .5, c, .95, 1.) for i, (t, c) in enumerate((('rough_linen', '#b9a27c'), ('hessian_230', '#8f7a5c'), ('quatrefoil_jacquard_fabric', '#5e3a34'), ('rough_linen', '#6f7c74')))]
    for j in range(3):
        for i in range(5):
            x, y = (i - 2) * .92 + r.normal(0, .03), 3.5 - 1.45 * j + r.normal(0, .03); X, Y = np.meshgrid(np.linspace(-.34, .34, 40), np.linspace(-.58, .58, 66)); hh = .16 * (noise((X + x) * .7, (Y + y) * .7, 3, 6) - .5) + .05 * (noise((X + x) * 3, (Y + y) * 3, 5, 5) - .5); hh = .5 * hh + .5 * hh.max() + .012 + .006 * noise(X * 5 + i, Y * 5 + j, 7, 4); o = K.grid('o2_rmt', X + x, Y + y, hh, ms[int(r.integers(4))], par=e); sld = o.modifiers.new('s', 'SOLIDIFY'); sld.thickness = .012
    ew = np.linspace(-1, 1, 820); X, Y = np.meshgrid(ew * 5200, 900 + (ew + 1) * 3600); T['L'] = (X, Y); s2 = T['sea2'] = K.grid('o2_rs2', X, Y - 4000, X * 0 + lz - 260, K.D.materials['o2_rdu']); s2.visible_shadow = False; T['pl'] = K.grid('o2_rpl', *np.meshgrid(lands.lod(500, 9000, 4.), lands.lod(500, 9000, 4.) - 2000), 0 * np.zeros((500, 500)) + lz - 420, gm); return T
def mv_tur(T, K, k, u):
    w = k.get('at', 'far'); t = u * k.get('secs', 3.); far = w == 'far'; T['sea'].hide_render = not far; T['sea2'].hide_render = far or bool(k.get('gone')); T['pl'].hide_render = far; [setattr(o, 'hide_render', far) for o in T['ledge'].children_recursive]; T['He'].set('night', toward=(-.3, 1), moon=k.get('moon', 3.2), moonto=(.62, .55, -.52), milky=(4.5, 3.679, 3.561), glow=1.)
    if far:
        X, Y, Z = T['S']; lv = mix(*k.get('level', (120, 124)), u); d = puffs(X + 26 * t, Y - 9 * t, 230., 3); d2 = puffs(X + 40 * t, Y, 78., 7); h = lv + 95 * (.6 * d + .4 * d2) - 60; q = sm((h - Z) / 34); setz(T['sea'], X, Y, np.maximum(h, Z - 40)); setattrs(T['sea'], hol=.55 * d + .45 * d2, al=q * k.get('dens', .97))
    elif not k.get('gone'): X, Y = T['L']; d = puffs(X + 26 * t, Y - 9 * t, 260., 3); d2 = puffs(X + 40 * t, Y, 84., 7); setz(T['sea2'], X, Y - 4000, T['lz'] - 330 + 120 * (.6 * d + .4 * d2)); setattrs(T['sea2'], hol=.55 * d + .45 * d2, al=np.full(X.shape, .98))
@stage
def worm(b, K):
    """A sword that nobody needed, half in the sand, and on its blade a worm no longer than a grain of rice."""
    He = Heavens(K, 3000.); He.set('dawn', toward=(-.6, 1), sun=4.2, height=.30, sunc='#ffd9ac', glow=1., power=.7); r = np.random.default_rng(7); T = dict(He=He); q = np.concatenate([-np.geomspace(60, .31, 60), np.linspace(-.3, .3, 560), np.geomspace(.31, 60, 60)]); X, Y = np.meshgrid(q, q); Z = .012 * (noise(X * 6, Y * 6, 3, 4) - .5) + .0035 * np.sin(Y * 95 + 6 * noise(X * 5, Y * 5, 5, 3)) * np.exp(-(np.hypot(X, Y) / 1.6) ** 2) + .0007 * (noise(X * 300, Y * 300, 6, 2) - .5) * (np.abs(X) < .3) * (np.abs(Y) < .3); K.grid('o2_ogd', X, Y, Z - .012, rock(K, 'o2_ogr', [('sand_03', .30)], '#d8b78c', (2, 60, '#d3bfa6', .9)))
    st = K.mat('o2_ost', '#aab0b6', .30, 1, bump=(130, .35, .0004)); nn, l, N, mt, rng, mixc = look_nodes(st); tc = N('TexCoord'); tn = N('TexNoise'); tn.inputs['Scale'].default_value = 34; tn.inputs['Detail'].default_value = 7; l.new(tc.outputs['Object'], tn.inputs['Vector']); f = rng(tn.outputs['Fac'], .50, .62, smooth=True); P = nn['Principled BSDF']; l.new(mixc(f, '#a9afb5', '#6d4630'), P.inputs['Base Color']); l.new(rng(f, 0, 1, .24, .85), P.inputs['Roughness']); l.new(rng(f, 0, 1, 1, .1), P.inputs['Metallic'])
    e = K.empty('o2_osw', (-.02, .0, .021)); e.rotation_euler = (.10, -.055, .16); t = np.linspace(0, 1, 160); w = np.where(t < .86, .0235 - .004 * t, (.0235 - .00344) * np.sqrt(np.clip((1 - t) / .14, 0, 1))); L_ = .84; q_ = np.array((-1, -.55, -.14, 0, .14, .55, 1)); th = np.array((0, .0019, .0026, .0020, .0026, .0019, 0)); X, Y, Z = np.repeat((-.42 + t * L_)[None], 7, 0), q_[:, None] * w[None], th[:, None] * np.minimum(1, w / .02)[None]; K.grid('o2_obl', X, Y, Z, st, par=e); K.grid('o2_obl', X, Y, -Z, st, par=e); br = K.mat('o2_obr', '#7d5c34', .4, 1, bump=(80, .5, .001)); K.box('o2_ogu', (.018, .15, .020), br, .006, loc=(-.43, 0, 0), par=e); K.lathe('o2_ogp', [(0, 0), (.013, 0), (.0145, .05), (.012, .10), (0, .10)], tile(K, 'o2_ogl', 'brown_leather', .1, '#5a3a26', .7, 1.4), 40, loc=(-.44, 0, 0), rot=(0, -math.pi / 2, 0), par=e)
    T['e'] = e; wm = K.mat('o2_owm', '#efe0c6', .28, Subsurface_Weight=.8, Coat_Weight=.4); wm.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value = (.0016, .0010, .0007); a, v = np.meshgrid(np.linspace(0, 2 * math.pi, 26), np.linspace(0, 1, 170)); T['av'] = (a, v); T['wm'] = K.grid('o2_oworm', a, v, a * 0, wm, par=e); return T
def mv_worm(T, K, k, u):
    a, v = T['av']; t = u * k.get('secs', 3.); L_ = .0125; sq = .5 + .5 * math.sin(t * 3.4); R = .00135 * np.sin(math.pi * np.clip(v * .96 + .02, 0, 1)) ** .42 * (1 + .10 * np.cos(v * 2 * math.pi * 12)) * (1 + .13 * np.sin(v * 7 - t * 3.4)); x = (v - .5) * L_ * (1 - .10 * sq); y = .0011 * np.sin(v * 5.2 + .6); hump = .0011 * sq * np.exp(-((v - .55) / .16) ** 2); setz(T['wm'], .055 + .0032 * t + x, .001 + y + R * np.cos(a), .0021 + R * (1 + np.sin(a)) * .92 + hump)
@stage
def fruit(b, K):
    """The earth gives its fruit again: a pomegranate, open, in the first sun (Muslim 2937)."""
    He = Heavens(K, 3000.); He.set('gold', toward=(-1, .02), sun=6.5, height=.36, sunc='#ffdcae', glow=1., power=.95); T = dict(He=He); r = np.random.default_rng(2); st = tile(K, 'o2_ast', 'stone_floor', .9, '#b3a48e', .8, 1.); K.box('o2_aw', (2.4, .52, .12), st, .012, loc=(0, .06, -.06)); me = prop(K, 'food_pomegranate_01'); S_ = me['size']; print('pomegranate', tuple(round(q, 3) for q in S_)); o = K.add('o2_apo', me, loc=(0, 0, 0), rot=(0, 0, .5)); o.scale = (.17 / max(S_),) * 3
    ar = K.mat('o2_aar', '#8e0f1c', .12, Transmission_Weight=.55, IOR=1.36, Subsurface_Weight=.2, Coat_Weight=.6); sd = K.lathe('o2_asd', [(0, -.0046), (.0022, -.0040), (.0036, -.0012), (.0037, .0010), (.0026, .0036), (.0010, .0050), (0, .0053)], ar, 9); m_ = weld(K, 'o2_aseed', [sd])
    for i in range(46): a, q = r.uniform(3.0, 6.4), .095 + .09 * r.random(); o = K.add('o2_ase', m_, loc=(q * math.cos(a), q * math.sin(a), .0034), rot=(math.pi / 2, r.uniform(0, 6), r.uniform(0, 6))); o.scale = (1.15,) * 3
    hz = (3, 260, '#e2d3ae', .85); q = lands.lod(500, 700, 4.); X, Y = np.meshgrid(q, q + 40); K.grid('o2_agd', X, Y, -1.3 + 1.0 * noise(X / 8, Y / 8, 3, 4) + 46 * np.clip((Y - 80) / 420, 0, 1) * noise(X / 90, Y / 90, 6, 6), rock(K, 'o2_agr', [('farm_soil', 3.), ('coast_sand_05', 12.)], '#9fae6c', hz)); bark, leaf = K.mat('o2_abk', '#5a4c3a', .95), K.mat('o2_alf', '#6d8a3e', .5, haze=hz, Subsurface_Weight=.2); TR = [lands.tree(K, 'o2_atr%d' % i, 60 + i, bark, leaf, h=1.8, r0=.13, leaves=16000, size=.07, spread=.85, blob=(.6, .6, .5)) for i in range(2)]; rd = K.mat('o2_ard', '#a3202a', .35); BL = K.lathe('o2_abl', [(0, -.05), (.035, -.042), (.052, -.01), (.050, .02), (.030, .045), (.012, .052), (.018, .068), (0, .066)], rd, 24); bm_ = weld(K, 'o2_aball', [BL])
    for i in range(46):
        x, y = r.uniform(-16, 16), r.uniform(4.5, 46); z = -1.3 + float(noise(np.array([x / 8]), np.array([y / 8]), 3, 4)[0]); o = K.add('o2_atree', TR[i % 2], loc=(x, y, z), rot=(0, 0, r.uniform(0, 6))); s_ = r.uniform(.85, 1.25); o.scale = (s_,) * 3
        for j in range(16): a = r.uniform(0, 6.3); q_ = r.uniform(.5, 1.5) * s_; K.add('o2_aba', bm_, loc=(x + q_ * math.cos(a), y + q_ * math.sin(a), z + s_ * r.uniform(1.7, 3.1)))
    return T
@stage
def seat(b, K):
    """A bench that looks east. The sky there is still dark; the light comes from behind it, and the shadow falls the wrong way. Then the camera turns round: the sun comes up in the west."""
    He = Heavens(K, 6000.); T = dict(He=He); hz = (40, 2600, '#6a7590', .9); r = np.random.default_rng(14); ht = lambda x, y: .22 * (noise(x / 5, y / 5, 3, 5) - .5) + .04 * (noise(x * 1.4, y * 1.4, 5, 4) - .5) - 30 * sm((y - 7) / 60) + 8 * noise(x / 60, y / 60, 6, 5) * sm((y - 16) / 60) + 210 * np.clip((y - 400) / 1700, 0, 1) * noise(x / 420, y / 420, 7, 7, ridge=True) + 34 * sm((-y - 60) / 300) * noise(x / 120, y / 120, 8, 6); T['ht'] = ht; q = lands.lod(1000, 3600, 5.6); X, Y = np.meshgrid(q, q); gm = rock(K, 'o2_jgr', [('sandy_gravel', 1.6), ('coast_sand_05', 11.)], '#a89a80', hz); T['hz'] = [gm]; K.grid('o2_jgd', X, Y, ht(X, Y), gm); fz = one(ht); me = own(prop, K, 'painted_wooden_bench'); S_ = me['size']; print('bench', tuple(round(q, 2) for q in S_)); o = T['bench'] = K.add('o2_jbe', me, loc=(0, 0, fz(0, 0) - .02), rot=(0, 0, math.pi)); o.scale = (1.55 / max(S_),) * 3
    pt = [(r.normal(0, 4.6), r.uniform(-7, 8)) for _ in range(2600)]; pt = [(x, y) for x, y in pt if not (abs(x) < 1.0 and -1.2 < y < 1.6)]; tufts(K, 'o2_jtf', pt, fz, K.mat('o2_jgs', '#9c9668', .7, Subsurface_Weight=.15), r, .04, .15, .0022, 8)
    T['disc'] = K.lathe('o2_jsun', [(112 * math.sin(a), -112 * math.cos(a)) for a in np.linspace(0, math.pi, 40)], K.mat('o2_jsm', '#ffab5a', 1, emit=14), 64, loc=(-260, -5200, 0)); T['disc'].visible_shadow = T['disc'].visible_diffuse = False; return T
def mv_seat(T, K, k, u):
    w = ease(0, 1, u); lo, hi = k.get('up', (0, 1)); w = mix(lo, hi, w); T['He'].set('line' if not k.get('sky') else k['sky'], toward=k.get('to', (0, -1)), sun=6.5 * w, height=mix(.02, k.get('h', .20), w), sunc='#ffb070', glow=k.get('glow', 1.), power=mix(.8, 1.3, w), milky=(4.5, 3.679, 3.561)); heavens.haze(K, T['hz'], 40, 2600, k.get('hzc', '#2a3a58'), .9); z = k.get('disc'); T['disc'].hide_render = not z; T['disc'].location = (-260, -5200, mix(*z, u) if z else 0)
# ---- part 10: the morning the sun turns back
SKY.update(rose=(('#f0a78c', '#cf8d98', '#8f7fa6', '#506190', '#22365f'), '#ff7a48', 1., .15, .24, 0, .04, 1.), east=(('#5d5478', '#3f4676', '#283563', '#162449', '#0a1532'), '#b06a7a', .4, .2, .2, .05, .25, .9), after=(('#b4614a', '#6b4a66', '#34406f', '#182a57', '#081634'), '#ff6a34', 1., .30, .16, .05, .35, .9))
def thin(K, name, col, amt=.5, rough=.55, hz=None):
    """A thin skin, of a flower or of cloth: light goes through it."""
    m = K.mat(name, col, rough); n, l = m.node_tree.nodes, m.node_tree.links; t, x = n.new('ShaderNodeBsdfTranslucent'), n.new('ShaderNodeMixShader'); t.inputs[0].default_value = lin(col); x.inputs[0].default_value = amt; l.new(n['Principled BSDF'].outputs[0], x.inputs[1]); l.new(t.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs['Surface']); return air(m, hz) if hz else m
def air(m, hz):
    """The air in front of any material (haze of kit3d, for one that has none)."""
    n, l = m.node_tree.nodes, m.node_tree.links; q = n['Material Output'].inputs['Surface'].links[0].from_socket; c, r, e, x = (n.new('ShaderNode' + k) for k in ('CameraData', 'MapRange', 'Emission', 'MixShader')); e.name = 'HAZE'; e.inputs[0].default_value = lin(hz[2]); [setattr(r.inputs[a], 'default_value', v) for a, v in (('From Min', hz[0]), ('From Max', hz[1]), ('To Max', hz[3]))]; l.new(c.outputs['View Distance'], r.inputs[0]); l.new(r.outputs[0], x.inputs[0]); l.new(q, x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs['Surface']); return m
class Soup:
    """Many small sheets gathered into one mesh, fast."""
    def __init__(s): s.v, s.q, s.m, s.n = [], [], [], 0
    def sheet(s, P, m): h, w = P.shape[:2]; i = np.arange(h * w).reshape(h, w) + s.n; q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); s.v.append(P.reshape(-1, 3)); s.q.append(q); s.m.append(np.full(len(q), m)); s.n += h * w
    def all(s): return np.concatenate(s.v), np.concatenate(s.q), np.concatenate(s.m)
def sheets(K, name, V_, Q, M, mats):
    me = K.D.meshes.new(name); me.vertices.add(len(V_)); me.vertices.foreach_set('co', V_.reshape(-1).astype(np.float32)); me.loops.add(len(Q) * 4); me.loops.foreach_set('vertex_index', Q.reshape(-1)); me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start', np.arange(len(Q)) * 4); me.update(calc_edges=True); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', M.astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(Q), bool)); me.update(); return me
def sunflower(seed, fine=True):
    """One sunflower that looks to +y. Materials: 0 stem, 1 petal, 2 heart, 3 its rim, 4 leaf."""
    r = np.random.default_rng(seed); S = Soup(); L = r.uniform(1.42, 1.72); tl = r.uniform(.05, .34); nr, ex = np.array([0, math.cos(tl), -math.sin(tl)]), np.array([1., 0, 0]); up = np.cross(ex, nr); C = np.array([0, .13, L + .09]); R = r.uniform(.082, .104); P = lambda rho, th, d: C + (rho * np.cos(th))[..., None] * ex + (rho * np.sin(th))[..., None] * up + np.asarray(d)[..., None] * nr
    pts = np.array([(0, 0, -.06), (r.normal(0, .02), 0, L * .3), (r.normal(0, .025), -.01, L * .7), (0, .0, L * .97), (0, .045, L + .075), tuple(C - .028 * nr)]); t = np.linspace(0, 1, 26); s = np.linspace(0, 1, 6); c = np.stack([np.interp(t, s, pts[:, i]) for i in range(3)], -1); c = np.stack([np.convolve(np.pad(c[:, i], 2, 'edge'), np.ones(5) / 5, 'valid') for i in range(3)], -1); a = np.linspace(0, 2 * math.pi, 9); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; x = np.cross(d, (0, .2, 1.) if 0 else (1., 0, 0)); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross(d, x); rr = (.015 - .004 * t)[:, None, None]; S.sheet(c[:, None] + rr * (np.cos(a)[None, :, None] * x[:, None] + np.sin(a)[None, :, None] * y[:, None]), 0)
    rho, th = np.meshgrid(np.linspace(0, R, 7), np.linspace(0, 2 * math.pi, 33)); S.sheet(P(rho, th, .016 * (1 - (rho / R) ** 2) - .012 * np.exp(-(rho / (.30 * R)) ** 2)), 2); S.sheet(P(rho * 1.02, th, -.030 * np.sqrt(np.clip(1 - (rho / R) ** 2, 0, 1)) - .002), 0)
    N = 460 if fine else 90
    for i in range(N):
        q = R * math.sqrt((i + .5) / N); th = i * 2.399963; h = (.0045 + .006 * (q / R) ** 3) * r.uniform(.7, 1.3); w = .0034 if fine else .0075; d0 = .016 * (1 - (q / R) ** 2) - .012 * math.exp(-(q / (.30 * R)) ** 2); c_ = P(np.array(q), np.array(th), np.array(d0)); e1, e2 = math.cos(th) * ex + math.sin(th) * up, -math.sin(th) * ex + math.cos(th) * up; b_ = [c_ + w * (e1 * i_ + e2 * j_) for i_, j_ in ((1, 1), (-1, 1), (-1, -1), (1, -1), (1, 1))]; tp = c_ + nr * h; S.sheet(np.stack([np.array(b_), tp + .30 * (np.array(b_) - c_)]), 3 if q / R > .70 else 2)
    def blade(th, r0, Lp, wp, lift, droop, m, n=8, k=5, tw=0.):
        u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, k), indexing='ij'); w = wp * np.sin(math.pi * np.clip(.10 + .90 * u, 0, 1) ** .80) ** .75 * (1 - .15 * u); q = r0 + Lp * u; d = lift * u - droop * u ** 2 + .30 * w * v ** 2 + tw * v * w * u; e1, e2 = math.cos(th) * ex + math.sin(th) * up, -math.sin(th) * ex + math.cos(th) * up; S.sheet(C + q[..., None] * e1 + (v * w)[..., None] * e2 + d[..., None] * nr, m)
    for j in range(2):
        for i in range(19): blade(i * 2 * math.pi / 19 + j * .165 + r.normal(0, .045), R * .93, r.uniform(.092, .128), r.uniform(.016, .022), r.uniform(-.004, .045) + .012 * j, r.uniform(0, .055), 1, tw=r.normal(0, .5), n=8 if fine else 4, k=5 if fine else 3)
    for i in range(17): blade(i * 2 * math.pi / 17 + r.normal(0, .06), R * .62, r.uniform(.078, .10), .017, -.035, r.uniform(-.02, .03), 4, n=5, k=3)
    for j in range(9):
        z = L * (.14 + .088 * j); az = j * 2.4 + r.normal(0, .3); pl, Lf = r.uniform(.08, .15), r.uniform(.17, .27) * (1.1 - .35 * j / 9); o = np.array([math.cos(az), math.sin(az), 0]); sd = np.array([-math.sin(az), math.cos(az), 0]); u, v = np.meshgrid(np.linspace(0, 1, 10), np.linspace(-1, 1, 7), indexing='ij'); w = Lf * .46 * np.clip(u + .02, 0, 1) ** .42 * np.clip(1 - u, 0, 1) ** .72 * 1.35; dz = r.uniform(.25, .7); b0 = np.array([0, 0, z]) + o * .01; e = b0 + o * pl + np.array([0, 0, pl * .7]); q = np.linspace(0, 1, 5)[:, None, None]; S.sheet(b0 + (e - b0) * q + np.linspace(-.004, .004, 2)[None, :, None] * sd, 0); S.sheet(e + (Lf * u * (1 - .25 * u))[..., None] * o + (v * w)[..., None] * sd + (.10 * Lf * u - dz * Lf * u ** 2 + .22 * w * np.abs(v) ** 1.3 + .010 * np.sin(u * 9 + j) * np.abs(v))[..., None] * np.array([0, 0, 1.]), 4)
    return S.all()
def ten(T, K, k, u, near=60, far=2600, most=.86):
    """The light of part 10: k says where it stands (to), how high it is (h), how strong (sun), the sky, and the disc one sees."""
    w = ease(0, 1, u) if k.get('soft', 1) else u; T['He'].sun.visible_glossy = k.get('gl', True); T['He'].set(k.get('sky', 'gold'), toward=k.get('to', (0, 1)), sun=mix(*k.get('sun', (3, 5)), w), height=mix(*k.get('h', (.12, .2)), w), sunc=k.get('sc', '#ffb27a'), glow=mix(*k.get('glow', (1, 1)), w), power=mix(*k.get('pw', (1, 1)), w), milky=(4.5, 3.679, 3.561), moon=k.get('moon', 0), moonto=k.get('moonto', (.3, .6, -.7))); heavens.haze(K, T['hz'], near, far, k.get('hzc', '#c89a86'), most); z = k.get('disc'); d = np.array(k.get('dto', k.get('to', (0, 1))), float); d = d / np.linalg.norm(d) * 5200
    if 'disc' in T: T['disc'].hide_render = not z; T['disc'].location = (d[0], d[1], mix(*z, w) if z else 0); T['dm'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin(k.get('dc', '#ffb469')); T['dm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k.get('dp', 14)
def suns(K, T, R=100): T['dm'] = K.mat('o2_disc', '#ffb469', 1, emit=14); T['disc'] = K.lathe('o2_disc', [(R * math.sin(a), -R * math.cos(a)) for a in np.linspace(0, math.pi, 40)], T['dm'], 64, loc=(0, 5200, 0)); T['disc'].visible_shadow = T['disc'].visible_diffuse = False
@stage
def field(b, K):
    """A field of sunflowers. All of them look east, as they do every morning. That morning the sun comes up behind them."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(21); hz = (60, 2600, '#c89a86', .86); ht = lambda x, y: .10 * (noise(x / 3, y / 3, 3, 4) - .5) + 5 * (noise(x / 120, y / 120, 5, 4) - .5) * sm((np.hypot(x, y) - 40) / 160) + 230 * np.clip((np.hypot(x, y) - 700) / 2000, 0, 1) * noise(x / 480 + 2, y / 480, 7, 7, ridge=True); q = lands.lod(700, 4200, 5.6); X, Y = np.meshgrid(q, q); gm = rock(K, 'o2_xgr', [('farm_soil', 1.4), ('brown_mud_dry', 13.)], '#8d7458', hz); K.grid('o2_xgd', X, Y, ht(X, Y), gm); fz = one(ht)
    M = [thin(K, 'o2_xst', '#6f8a3c', .10, .85, hz), thin(K, 'o2_xpe', '#f4b21a', .50, .5, hz), K.mat('o2_xhe', '#3a2412', .85, haze=hz), K.mat('o2_xri', '#8a5a1c', .8, haze=hz), thin(K, 'o2_xle', '#4f7434', .34, .8, hz)]; T['hz'] = [gm, *M]; FV = [sunflower(40 + i) for i in range(6)]; FS = [sunflower(60 + i, False) for i in range(5)]; ME = [sheets(K, 'o2_xf%d' % i, *f, M) for i, f in enumerate(FV)]; T['near'], T['far'] = [], []; n = 0
    for y in np.arange(-13.5, 13.5, .60):
        for x in np.arange(-(3 + .62 * abs(y)), 3 + .62 * abs(y), .46):
            x_, y_ = x + r.normal(0, .06), y + r.normal(0, .06)
            if math.hypot(x_, y_) < 1.45: continue
            o = K.add('o2_xfl', ME[int(r.integers(6))], loc=(x_, y_, fz(x_, y_)), rot=(r.normal(0, .03), r.normal(0, .03), r.normal(0, .16))); s = r.uniform(.90, 1.08); o.scale = (s,) * 3; T['near'].append((o, o.rotation_euler[2], r.uniform(-.09, .09))); n += 1
    PM = []
    for p in range(3):  # further off, four metres of the field at a time
        V_, Q, MI, k = [], [], [], 0
        for x in np.arange(-1.8, 1.9, .5):
            for y in np.arange(-1.8, 1.9, .56): v, q_, m = FS[int(r.integers(5))]; a = r.normal(0, .16); s = r.uniform(.9, 1.1); c, z = math.cos(a) * s, math.sin(a) * s; V_.append(np.stack([v[:, 0] * c - v[:, 1] * z + x + r.normal(0, .06), v[:, 0] * z + v[:, 1] * c + y + r.normal(0, .06), v[:, 2] * s], -1)); Q.append(q_ + k); MI.append(m); k += len(v)
        PM.append(sheets(K, 'o2_xpa%d' % p, np.concatenate(V_), np.concatenate(Q), np.concatenate(MI), M))
    for y in np.arange(-230, 231, 4.):
        if abs(y) < 15: continue
        for x in np.arange(-(8 + .66 * abs(y)), 8 + .66 * abs(y), 4.): o = K.add('o2_xpf', PM[int(r.integers(3))], loc=(x, y, fz(x, y))); T['far'].append((o, 0., r.uniform(-.09, .09)))
    suns(K, T, 150); print('flowers', n, 'patches', len(T['far'])); return T
def mv_field(T, K, k, u):
    ten(T, K, k, u); a = k.get('turn', (0, 0))
    if T.get('ta') != (a, u if a[0] != a[1] else 0): T['ta'] = (a, u if a[0] != a[1] else 0); [setattr(o, 'rotation_euler', (*o.rotation_euler[:2], z + math.radians(mix(*a, ease(0, .92, min(1, max(0, u + dl))))))) for o, z, dl in T['near'] + T['far']]
@stage
def flat(b, K):
    """A wide plain of sand at evening, thin water left in it; the sun goes down behind its far hills. Later, at the same place, the light comes back."""
    He = Heavens(K, 6000.); T = dict(He=He); hz = (60, 4200, '#a86a5a', .9)
    def ht(x, y): d = np.hypot(x, y); w = noise(x * .55, y * .55, 8, 3); p = (y * 1.0 + .22 * x + 1.7 * w) * 7.2; return .16 * (noise(x / 6.5 + 3, y / 2.6, 3, 5) - .53) + .011 * (np.sin(p) + .35 * np.sin(2 * p + .9)) * np.clip(1 - d / 26, 0, 1) * (.4 + 1.1 * noise(x * .3, y * .3, 9, 3)) + 210 * np.clip((y - 2600) / 1500, 0, 1) * (.12 + noise(x / 620 + 1.4, y / 620, 7, 7, ridge=True)) - 1.2 * np.clip((-y - 3) / 4, 0, 1)
    gx = np.concatenate([-np.geomspace(5200, 3.05, 260), np.linspace(-3, 3, 420), np.geomspace(3.05, 5200, 260)]); gy = np.concatenate([np.linspace(-6, .4, 60), np.geomspace(.42, 5000, 1500)]); X, Y = np.meshgrid(gx, gy); gm = rock(K, 'o2_fgr', [('coast_sand_05', 1.8)], '#b59a80', hz, .35); gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .42; gm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .5; K.grid('o2_fgd', X, Y, ht(X, Y), gm)
    w = K.mat('o2_fwa', '#0d141c', .03, Specular_IOR_Level=.9, haze=hz, bump=(1.1, .10, .02)); w.node_tree.nodes['Noise Texture'].name = 'RIP'; w.node_tree.nodes['RIP'].noise_dimensions = '4D'; T['w'] = w; K.box('o2_fwt', (9000, 2700, .004), w, 0, loc=(0, 1345, -.004)); T['hz'] = [gm, w]; suns(K, T, 150); return T
def mv_flat(T, K, k, u): ten(T, K, k, u, 200, 4600, .82); T['w'].node_tree.nodes['RIP'].inputs['W'].default_value = .45 * u
@stage
def lamp(b, K):
    """A small oil lamp on a ledge of clay. At night it is all the light there is. In full sun nobody sees its flame."""
    K.world('#6f86b0', .1); T = dict(w=K.b.context.scene.world); cl = tile(K, 'o2_lcl', 'clay_plaster', 1.5, '#b48e68', .95, 1.6, sat=.75); r = np.random.default_rng(3); x, z = np.meshgrid(np.linspace(-2.2, 2.2, 300), np.linspace(-1., 2.6, 260)); K.grid('o2_lwa', x, .02 * (noise(x * 1.6, z * 1.6, 3, 5) - .5), z, cl); K.box('o2_lle', (4.4, .46, .16), cl, .03, loc=(0, -.20, -.08)); K.box('o2_lfl', (6, 5, .1), cl, 0, loc=(0, -2.6, -1.05))
    ym = K.mat('o2_lcy', '#a5613a', .72, bump=(60, .4, .002)); T['e'], T['f'], T['p'] = oil(K, (0, -.20, .001), ym, -.35); T['e'].scale = (1.5,) * 3; K.lathe('o2_ljr', [(0, 0), (.034, 0)] + [(.030 + .033 * math.sin(math.pi * q ** .85) - .010 * q, .003 + .142 * q) for q in np.linspace(0, 1, 30)] + [(.0205 + .013 * q ** 2.2, .147 + .045 * q) for q in np.linspace(0, 1, 12)] + [(.029, .193), (.018, .172), (0, .16)], ym, 72, loc=(-.30, -.17, .001))
    out = [(-1.5, -1.), (1.5, -1.), (1.5, 2.2), (-1.5, 2.2)]; hole = [(-.30, .18), (-.30, .86), (-.22, 1.02), (0, 1.08), (.22, 1.02), (.30, .86), (.30, .18)]; g = K.flat('o2_lsh', [out, hole], .20, 0, cl, loc=(-1.30, -1.00, -.10), rot=(math.pi / 2, 0, math.pi / 2 - .15)); g.scale = (1.15, 1.15, 1); g.visible_camera = False; T['sun'] = K.sun((1., .62, -.36), 0, '#ffd9a8', .012); K.sun((0, 1, -.4), 0); T['fill'] = K.area((1.4, -2.2, 1.3), (0, -.1, .1), 1.4, 0, '#a9bfe6'); T['du'] = dust(K, '#fff0d8', 130, (-1.2, -.9, .0), (.3, -.05, .9), 4, .0010, 1.5); return T
def mv_lamp(T, K, k, u):
    w = mix(*k.get('day', (0, 0)), ease(0, 1, u)); T['sun'].data.energy = 17 * w; T['du'].hide_render = w < .3; T['fill'].data.energy = .35 + 60 * w; T['w'].node_tree.nodes['Background'].inputs[1].default_value = .012 + .9 * w; a = 1 + .07 * math.sin(u * 29) + .06 * math.sin(u * 47 + 1); T['p'].data.energy = 3.2 * a; T['f'].scale = (1, 1, a * (1 + .05 * math.sin(u * 71))); T['f'].rotation_euler = (.05 * math.sin(u * 19), .06 * math.sin(u * 23 + 1), 0)
@stage
def way(b, K):
    """A door in a long wall of clay, and behind it a garden in the morning. It stands open; its light lies on the ground as far as one can see. That morning it closes."""
    He = Heavens(K, 5000.); T = dict(He=He); r = np.random.default_rng(31); hz = (30, 900, '#c9a58c', .9); W_, H_ = .98, 2.35; az = lambda x: H_ + .92 * math.sqrt(max(0, 1 - (x / W_) ** 2)); ht = lambda x, y: (.10 * (noise(x / 2.2, y / 2.2, 3, 5) - .5) + .02 * (noise(x * 3, y * 3, 5, 3) - .5)) * sm((np.hypot(x / 1.3, y) - 1.2) / 1.5) - .05 * np.exp(-(x / (.7 + .03 * np.abs(y))) ** 2) * (y < 0) + 3.5 * noise(x / 60, y / 60, 6, 5) * sm((np.hypot(x, y) - 40) / 80); q = lands.lod(800, 1600, 5.6); X, Y = np.meshgrid(q, q - 3); gm = rock(K, 'o2_ygr', [('sandy_gravel', 1.7), ('coast_sand_05', 11.)], '#c6ab88', hz); o = K.grid('o2_ygd', X, Y, ht(X, Y), gm); gr = own(rock, K, 'o2_ygg', [(MINE + 'aerial_grass_rock', 5.)], '#7d9a55', hz) if 0 else rock(K, 'o2_ygg', [(MINE + 'aerial_grass_rock', 5.)], '#7d9a55', hz); o.data.materials.append(gr); yc = ((Y[:-1, :-1] + Y[1:, 1:]) / 2).reshape(-1); xc = ((X[:-1, :-1] + X[1:, 1:]) / 2).reshape(-1); o.data.polygons.foreach_set('material_index', ((yc > .7) & (np.abs(xc) > .75 + .25 * np.sin(yc * .9))).astype(np.int32)); fz = one(ht)
    cl = tile(K, 'o2_ycl', 'clay_plaster', 2.6, '#c09a74', .95, 1.8, sat=.75); tp = [(-60, -1.)]; x = -60
    while x < 60: tp.append((x, 5.9 + .5 * (noise(np.array([x * .12]), np.array([3.]), 4, 4)[0] - .5) + .08 * r.normal())); x += .7
    hole = [(-W_, -.02)] + [(x_, az(x_)) for x_ in np.linspace(-W_, W_, 40)] + [(W_, -.02)]; stand(K, K.flat('o2_ywl', [tp + [(60, -1.)], hole], 1.0, .03, cl, rot=(math.pi / 2, 0, 0))); st = own(tile, K, 'o2_yst', 'sandstone_blocks_05', 2.2, '#d9c6a6', .95, 1.2, sat=.7); fr = [(-W_ - .26, -.02)] + [(x_ * (W_ + .26) / W_, H_ + (.92 + .26) * math.sqrt(max(0, 1 - (x_ / W_) ** 2))) for x_ in np.linspace(-W_, W_, 40)] + [(W_ + .26, -.02)]; stand(K, K.flat('o2_yfr', [fr, hole], .16, .025, st, loc=(0, -.54, 0), rot=(math.pi / 2, 0, 0))); K.box('o2_ysp', (2.5, 1.5, .14), st, .025, loc=(0, -.28, .02)); K.box('o2_ysp', (3.0, .7, .10), st, .025, loc=(0, -1.20, -.02))
    wd, ir = tile(K, 'o2_ywd', 'weathered_brown_planks', 1.3, '#8a5f3d', None, 1.5), K.mat('o2_yir', '#2b2724', .55, .8, bump=(40, .4, .003)); T['h'] = []
    for s in (-1, 1):
        h = K.empty('o2_yh', (s * 1.04, .60, .10)); T['h'].append((h, s))
        for i in range(5): xx = 1.04 - (i + .5) * .2076; z = az(min(W_, abs(xx) - .09)) + .02; K.box('o2_ypl', (.2066, .06, z), wd, .004, loc=(-s * (i + .5) * .2076, 0, z / 2), par=h)
        if s > 0: K.box('o2_yse_', (.085, .03, 3.26), wd, .005, loc=(-1.04, -.046, 1.63), par=h)  # the strip that covers the seam
        [K.box('o2_yba', (.98, .02, .07), ir, .004, loc=(-s * .52, -.04, z), par=h) for z in (.45, 1.35, 2.2)]; ring(K, 'o2_yri', .065, .009, ir, loc=(-s * .90, -.055, 1.12), rot=(math.pi / 2, 0, 0), par=h)
    bark, leaf = K.mat('o2_ybk', '#5a4a3a', .95, bump=(9, .8, .03)), thin(K, 'o2_ylf', '#6f9440', .45, .5, hz); TR = [lands.tree(K, 'o2_ytr%d' % i, 80 + i, bark, leaf, h=1.7, r0=.17, spread=.85, leaves=20000, size=.05, blob=(.5, .5, .4)) for i in range(3)]; T['hz'] = [gm, gr, leaf]
    for i, (x, y) in enumerate([(-2.6, 6), (2.9, 7.5), (-3.4, 11), (3.4, 13.5), (-3.0, 17), (3.8, 20), (-4.5, 24), (4.6, 28)] + [(r.choice([-1, 1]) * r.uniform(5, 30), r.uniform(8, 60)) for _ in range(40)]): o = K.add('o2_yt', TR[i % 3], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6))); o.scale = (r.uniform(.9, 1.35),) * 3
    gs = thin(K, 'o2_ygs', '#83a84a', .45); pt = [(r.choice([-1, 1]) * (.95 + 7 * r.random() ** 1.6), .8 + 22 * r.random() ** 1.5) for _ in range(7000)]; tufts(K, 'o2_ytf', pt, fz, gs, r, .06, .24, .0032, 7); wf = [thin(K, 'o2_yfw%d' % i, c, .4) for i, c in enumerate(('#fbf6ea', '#f4d25a', '#e58a86'))]; S = Soup()
    for i in range(1500): x, y = pt[int(r.integers(len(pt)))]; z = fz(x, y) + r.uniform(.10, .26); R_ = r.uniform(.014, .026); a = np.linspace(0, 2 * math.pi, 11); q_ = np.where(np.arange(11) % 2, .45, 1.) * R_; S.sheet(np.stack([np.repeat([[x, y, z]], 11, 0), np.stack([x + q_ * np.cos(a), y + q_ * np.sin(a), z + 0 * a + .006], -1)]), int(r.choice(3, p=(.6, .25, .15))))
    K.add('o2_yfo', sheets(K, 'o2_yfo', *S.all(), wf)); o, m = lands.veil(K, 'o2_yve', 60, 17, (0, 34, -.5), ('#b99a72', '#fff0c8'), .06, .20, .66, .75, 1.05, (1, 1, 1.), fade=.5); T['v'] = m; lea, soft = K.mat('o2_yle', '#5b3520', .6, bump=(60, .5, .002)), K.mat('o2_yso', '#9a6a42', .75, bump=(90, .4, .001)); T['sa'] = K.empty('o2_ysa', (.30, -1.24, .032)); T['sa'].rotation_euler = (0, 0, .10); [sandal(K, lea, soft, K.empty('o2_yse', (s * .066, .012 * s, 0), par=T['sa']), s) for s in (-1, 1)]; return T
def mv_way(T, K, k, u):
    ten(T, K, k, u, 40, 900, .85); w = mix(*k.get('open', (1, 1)), ease(.04, .86, u)); [setattr(h, 'rotation_euler', (0, 0, -s * math.radians(108) * w)) for h, s in T['h']]; lands.blow(T['v'], 4 * u, (.3, 0, .1)); [q.__setattr__('hide_render', not k.get('shoes')) for q in T['sa'].children_recursive]
@stage
def pane(b, K):
    """A window of today with a thin curtain. Behind it the sun has come up, where it always does."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(17); hz = (60, 2600, '#e0b896', .88); wl = K.mat('o2_vwl', '#b9aa98', .95, bump=(70, .2, .002)); ht = lambda x, y: -7 + 6 * noise(x / 70, y / 70, 3, 5) * sm((y - 12) / 60) + 330 * np.clip((y - 700) / 2400, 0, 1) * (.15 + noise(x / 560 + 2, y / 560, 7, 7, ridge=True)); q = lands.lod(800, 4200, 5.4); X, Y = np.meshgrid(q, q + 8); gm = rock(K, 'o2_vgr', [(MINE + 'aerial_grass_rock', 22.)], '#8a9a62', hz); K.grid('o2_vgd', X, Y, ht(X, Y), gm); fz = one(ht); x0, x1, z0, z1 = -.66, .66, .92, 2.62
    stand(K, K.flat('o2_vw', [[(-3.4, -.1), (3.4, -.1), (3.4, 4.6), (-3.4, 4.6)], [(x0, z0), (x0, z1), (x1, z1), (x1, z0)]], .34, 0, wl, rot=(math.pi / 2, 0, 0))); K.box('o2_vfl', (6.8, 5, .1), tile(K, 'o2_vfl', 'old_wooden_floor_01', 2., '#8a6a4c', None, 1.), 0, loc=(0, -2.4, -.05)); [K.box('o2_vsw', (.2, 5, 4.8), wl, 0, loc=(s * 3.3, -2.5, 2.3)) for s in (-1, 1)]; K.box('o2_vce', (6.8, 5, .1), wl, 0, loc=(0, -2.4, 4.62)); K.box('o2_vbk', (6.8, .2, 4.8), wl, 0, loc=(0, -5, 2.3))
    fw = tile(K, 'o2_vfw', 'oak_veneer_01', .9, '#d8c3a4', .5, .6); [K.box('o2_vf', s, fw, .006, loc=c) for s, c in (((.07, .09, z1 - z0), (x0 + .035, .06, (z0 + z1) / 2)), ((.07, .09, z1 - z0), (x1 - .035, .06, (z0 + z1) / 2)), ((.085, .085, z1 - z0), (0, .06, (z0 + z1) / 2)), ((x1 - x0, .09, .07), (0, .06, z0 + .035)), ((x1 - x0, .09, .07), (0, .06, z1 - .035)))]; K.box('o2_vsi', (1.56, .30, .045), fw, .008, loc=(0, -.26, z0 - .022)); K.lathe('o2_vro', [(0, -1.15), (.013, -1.15), (.013, 1.15), (0, 1.15)], K.mat('o2_vrm', '#6a5a48', .4, .6), 16, loc=(0, -.36, 2.80), rot=(0, math.pi / 2, 0))
    cm = thin(K, 'o2_vcu', '#e6d2b6', .55, .9); u, v = np.meshgrid(np.linspace(0, 1, 260), np.linspace(0, 1, 50)); T['uv'] = (u, v); T['cu'] = [(K.grid('o2_vc', u, v, u * 0, cm), s) for s in (-1, 1)]; cy = K.mat('o2_vcp', '#e9e4d8', .28, Coat_Weight=.4); K.lathe('o2_vcup', [(0, 0), (.030, 0), (.036, .006), (.041, .045), (.042, .092), (.038, .092), (.036, .05), (.028, .012), (0, .010)], cy, 72, loc=(.40, -.28, z0)); ring(K, 'o2_vha', .023, .0050, cy, loc=(.452, -.28, z0 + .048), rot=(math.pi / 2, 0, 0)); K.lathe('o2_vte', [(0, .078), (.0385, .078)], K.mat('o2_vtm', '#4a1c08', .05), 48, loc=(.40, -.28, z0)); pp = prop(K, 'potted_plant_01')
    if pp: o = K.add('o2_vpl', pp, loc=(-.42, -.27, z0), rot=(0, 0, 1.)); o.scale = (.40 / pp['size'][2],) * 3; print('plant', pp['size'])
    bark, leaf = K.mat('o2_vbk_', '#4d4030', .95), K.mat('o2_vlf', '#5e7a3e', .7, haze=hz); T['hz'] = [gm, leaf]; TR = [lands.tree(K, 'o2_vtr%d' % i, 90 + i, bark, leaf, h=2.6, leaves=9000, size=.12, spread=.8, blob=(.6, .6, .5)) for i in range(3)]
    for i in range(150): y = 85 + 560 * r.random() ** 1.4; x = r.uniform(-.55, .55) * y; o = K.add('o2_vt', TR[i % 3], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6))); o.scale = (r.uniform(.8, 1.7),) * 3
    T['v'] = lands.veil(K, 'o2_vve', 1600, 60, (0, 620, -10), ('#c9a488', '#ffe6c0'), .008, .24, .66, .75, .9, (1, 1, 2.), fade=.2)[1]; T['fi'] = K.area((-1.2, -4.2, 2.4), (0, 0, 1.4), 2., 18, '#8fa6cf'); suns(K, T, 110); return T
def mv_pane(T, K, k, u):
    ten(T, K, k, u, 60, 2600, .86); a = mix(*k.get('open', (0, 0)), ease(.02, .85, u)); U_, V_ = T['uv']; T['fi'].data.energy = k.get('fill', 14); lands.blow(T['v'], 3 * u, (3., 0, 0))
    for o, s in T['cu']: w = mix(.80, .24, a); f = mix(5.5, 7.5, .5); A = mix(.022, .050, a) * (.45 + .55 * V_); x = s * (1.10 - 0 * a - w * U_ - (.30 * (1 - a)) * U_); y = -.36 + A * np.sin(2 * math.pi * f * U_ + 1.2 * np.sin(3 * U_ + s) + .3 * V_) + .010 * V_ * np.sin(u * 5 + 4 * U_ + s); setz(o, x + .006 * np.sin(V_ * 5 + 9 * U_), y, 2.79 - 2.05 * V_)
@stage
def town(b, K):
    """A town on its hills in a morning light that comes from the wrong side; ahead, where morning should be, it is night."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(27); hz = (90, 1900, '#6a5a7c', .9); ht = lambda x, y: 34 * noise(x / 170 + 2, y / 170, 4, 4) * sm((y + 60) / 160) + 6 * noise(x / 40, y / 40, 5, 4) - 8 + 420 * np.clip((y - 700) / 2200, 0, 1) * noise(x / 520 + 1, y / 520, 7, 7, ridge=True); q = lands.lod(800, 4200, 5.2); X, Y = np.meshgrid(q, q + 60); gm = rock(K, 'o2_cgr', [('sandy_gravel', 5.), ('rocky_terrain_02', 70.)], '#a88f74', hz); K.grid('o2_cgd', X, Y, ht(X, Y), gm); fz = one(ht); cl = [tile(K, 'o2_ccl%d' % i, 'clay_plaster', 3.4, c, .95, 1.4, sat=.7) for i, c in enumerate(('#c8a682', '#b8967a', '#d6bb98'))]; [air(m, hz) for m in cl]; dk = K.mat('o2_cdk', '#1c1512', .9, haze=hz); T['hz'] = [gm, *cl, dk]; HS = [stonehouse(K, 'o2_ch%d' % i, r, cl[i % 3], dk, dk, r.uniform(6, 11), r.uniform(6, 9), r.choice([3.2, 3.6, 6.2, 6.6]), 0.) for i in range(12)]; put = []
    for i in range(14000):
        y = r.uniform(-30, 520); x = r.uniform(-1, 1) * (50 + .55 * (y + 40))
        if abs(x - 9 * math.sin(y / 40)) < 4.4 or noise(np.array([x / 90]), np.array([y / 90]), 12, 3)[0] < .36 or any((x - p0) ** 2 + (y - p1) ** 2 < 116 for p0, p1 in put[-900:]): continue
        put.append((x, y)); K.add('o2_cho', HS[int(r.integers(12))], loc=(x, y, fz(x, y) + .1), rot=(0, 0, r.normal(0, .16) + math.pi / 2 * r.integers(4)))
        if len(put) > 760: break
    bark, leaf = K.mat('o2_cbk', '#4d4030', .95), K.mat('o2_clf', '#5c6f3c', .7, haze=hz); T['hz'].append(leaf); TR = [lands.tree(K, 'o2_ctr%d' % i, 100 + i, bark, leaf, h=2.6, leaves=8000, size=.13, spread=.7, blob=(.6, .6, .6)) for i in range(3)]
    for i in range(420):
        y = r.uniform(-30, 420); x = r.uniform(-1, 1) * (50 + .55 * (y + 40))
        if any((x - p0) ** 2 + (y - p1) ** 2 < 44 for p0, p1 in put): continue
        o = K.add('o2_cto', TR[i % 3], loc=(x, y, fz(x, y) - .1), rot=(0, 0, r.uniform(0, 6))); s = r.uniform(.8, 1.4); o.scale = (s, s, s * 1.2)
    print('houses', len(put)); return T
def mv_town(T, K, k, u): ten(T, K, k, u, 90, 1900, .86)
@stage
def lane(b, K):
    """A lane between houses; every door in it stands open, and nobody is there. At its end the sun is up, on the wrong side."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(29); hz = (14, 160, '#e09a80', .75); cb = tile(K, 'o2_acb', 'cobblestone_floor_08', 2.4, '#a8937c', .55, 1.2); air(cb, hz); X, Y = np.meshgrid(np.linspace(-8, 8, 80), np.linspace(-6, 90, 400)); K.grid('o2_agd', X, Y, .05 * (noise(X / 2, Y / 2, 3, 3) - .5) - .06 * np.exp(-(X / .5) ** 2) + .000 * Y, cb); cl = [air(tile(K, 'o2_acl%d' % i, 'clay_plaster', 2.4, c, .95, 1.6, sat=.7), hz) for i, c in enumerate(('#c8a27c', '#b48f70', '#d8bd9a', '#c39a86'))]; wd = [air(tile(K, 'o2_awd%d' % i, 'weathered_brown_planks', 1.2, c, None, 1.4), hz) for i, c in enumerate(('#7d5a3e', '#4f6a72', '#6d7a56'))]; dk = K.mat('o2_adk', '#0e0b0a', .95); st = tile(K, 'o2_ast', 'stone_floor', 1.1, '#b8a68c', .9, 1.); T['hz'] = [cb, *cl, *wd]; bm = air(tile(K, 'o2_abm', 'wood_table_worn', .9, '#5e4632', None, 1.4), hz); T['hz'].append(bm)
    for s in (-1, 1):
        y, i = -5., 0
        while y < 60:
            L, h = r.uniform(4.6, 6.8), r.uniform(5.0, 6.6) if s < 0 else r.uniform(2.9, 3.4); d0 = r.uniform(1.0, L - 2.4); dw, dh = r.uniform(1.0, 1.2), r.uniform(2.05, 2.3); xw = -1.9 - r.uniform(0, .45) if s < 0 else 3.5 + r.uniform(0, .5); loops = [[(0, -.3), (L, -.3), (L, h), (0, h)], [(d0, .12), (d0, dh), (d0 + dw, dh), (d0 + dw, .12)]]; win = [(w_, 3.0) for w_ in np.arange(.8, L - 1.2, 1.9)] if h > 4.6 else []; loops += [[(a, z), (a, z + .95), (a + .62, z + .95), (a + .62, z)] for a, z in win]
            o = K.flat('o2_aw', loops, .36, .02, cl[int(r.integers(4))], loc=(xw + s * .18, y, 0), rot=(math.pi / 2, 0, math.pi / 2)); K.box('o2_avo', (.1, L, h + .3), dk, 0, loc=(xw + s * 1.3, y + L / 2, h / 2)); K.box('o2_aro', (2.6, L, .22), cl[0], .02, loc=(xw + s * 1.25, y + L / 2, h + .05)); K.box('o2_asd', (2.4, .1, h), dk, 0, loc=(xw + s * 1.4, y + .02, h / 2)); K.box('o2_aln', (.44, dw + .4, .14), bm, .01, loc=(xw + s * .16, y + d0 + dw / 2, dh + .07)); K.box('o2_ath', (.50, dw + .1, .14), st, .02, loc=(xw + s * .10, y + d0 + dw / 2, .06)); m = wd[int(r.integers(3))]
            for e in (0, 1): hg = K.empty('o2_ah', (xw - s * .02, y + d0 + dw * e, .14)); hg.rotation_euler = (0, 0, (1 if e else -1) * -s * r.uniform(1.35, 2.2) * 1); K.box('o2_adl', (.045, dw / 2 - .01, dh - .16), m, .006, loc=(0, (dw / 4) * (-1 if e else 1), (dh - .16) / 2), par=hg)
            for a, z in win:
                for e in (0, 1): hg = K.empty('o2_ah', (xw - s * .02, y + a + .62 * e, z)); hg.rotation_euler = (0, 0, (1 if e else -1) * -s * r.uniform(1.5, 2.5)); K.box('o2_awl', (.03, .30, .93), m, .005, loc=(0, .155 * (-1 if e else 1), .475), par=hg)
            [K.lathe('o2_abe', [(0, 0), (.055, 0), (.05, .5), (0, .51)], bm, 12, loc=(xw + s * .2, y + a, h - .42), rot=(0, -s * math.pi / 2, 0)) for a in np.arange(.4, L, .8)]; y += L; i += 1
    pt = prop(K, 'potted_plant_01'); [K.add('o2_apo', pt, loc=(sx * 1.52, yy, 0), rot=(0, 0, yy)).__setattr__('scale', (.62 / pt['size'][2],) * 3) for sx, yy in ((-1.12, 5.0), (2.1, 9.8), (-1.12, 15))] if pt else 0; suns(K, T, 120); return T
def mv_lane(T, K, k, u): ten(T, K, k, u, 14, 160, .66)
@stage
def quay(b, K):
    """A mooring post at the edge of a stone quay, its rope let go, and far out the boat that has left."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(33); hz = (80, 3600, '#d99a88', .9); w = K.mat('o2_qwa', '#0c1a26', .06, haze=hz, Specular_IOR_Level=.9, bump=(1.6, .30, .05)); w.node_tree.nodes['Noise Texture'].name = 'RIP'; w.node_tree.nodes['RIP'].noise_dimensions = '4D'; T['w'] = w; q = lands.lod(500, 5000, 6.); X, Y = np.meshgrid(q, q + 1500); d = np.hypot(X, Y); X, Y = np.meshgrid(q, np.concatenate([np.linspace(-12, 0, 60), np.geomspace(.1, 5200, 700)])); d = np.hypot(X, Y); K.grid('o2_qwt', X, Y, -.95 + .07 * (noise(X * .6, Y * .9, 3, 4) - .5) * np.clip(1 - d / 90, 0, 1), w); hm = K.mat('o2_qhi', '#4a4458', .95, haze=hz); x, z = np.meshgrid(np.linspace(-3600, 3600, 700), np.linspace(0, 1, 30)); K.grid('o2_qhl', x, 4300 + 500 * z, -8 + z * (30 + 230 * noise(x / 700 + .6, x * 0 + 3, 4, 7)), hm); T['hz'] = [w, hm]; st = own(tile, K, 'o2_qst', 'sandstone_blocks_05', 2.8, '#c9b59a', .8, 1.4, sat=.65)
    for i in range(16): L = r.uniform(.9, 1.5); [K.box('o2_qbl', (1.35 + r.normal(0, .01), .86, .55), st, .035, loc=((i - 8) * 1.37 + .5 * (j % 2), -.42 - .87 * j + r.normal(0, .008), -.275 + r.normal(0, .010)), rot=(0, 0, r.normal(0, .004))) for j in range(6)]
    K.box('o2_qfa', (24, 5, 2.2), st, .02, loc=(0, -2.52, -1.66)); pm = tile(K, 'o2_qpo', 'wood_table_worn', .8, '#6a5038', None, 1.8); K.lathe('o2_qpt', [(0, 0), (.150, 0), (.145, .42), (.125, .50), (.128, .60), (.160, .66), (.158, .74), (.10, .80), (0, .81)], pm, 48, loc=(.30, -.62, -.02)); rp_ = tile(K, 'o2_qro', 'rough_linen', .12, '#c3a779', rough=.98); a = np.linspace(0, 8 * math.pi, 300); P = np.stack([.30 + .152 * np.cos(a), -.62 + .152 * np.sin(a), .22 + .0066 * a], -1); t = np.linspace(0, 1, 160)[1:, None]; S0 = P[0]; pts = np.array([S0, S0 + (.07, .06, -.10), S0 + (.16, .20, -.19), S0 + (.20, .40, -.196), S0 + (.16, .57, -.21), S0 + (.13, .625, -.42), S0 + (.09, .61, -.90), S0 + (.04, .62, -1.5)]); tt = np.linspace(0, 1, len(pts)); C = np.stack([np.interp(t[:, 0], tt, pts[:, i]) for i in range(3)], -1); C = np.stack([np.convolve(np.pad(C[:, i], 6, 'edge'), np.ones(13) / 13, 'valid') for i in range(3)], -1); cord(K, 'o2_qrp', np.concatenate([C[::-1], P]), .017, rp_, .07)
    e = T['boat'] = K.empty('o2_qb', (24, 260, -.95)); wd = K.mat('o2_qwd', '#4a3526', .9, haze=hz); u, v = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 24)); K.grid('o2_qhu', u * 6.4, v * 1.9 * (1 - np.abs(u) ** 2.6) ** .7, -.5 + 1.9 * np.abs(v) ** 1.6 + 1.1 * np.abs(u) ** 2.4, wd, par=e); K.lathe('o2_qma', [(0, 0), (.12, 0), (.07, 10.5), (0, 10.5)], wd, 12, loc=(.4, 0, 0), par=e); sl = thin(K, 'o2_qsl', '#fff4e2', .5, .9, hz); T['hz'] += [wd, sl]; q0, q1 = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 40)); A, B, C_ = np.array([-5.0, 0, 2.0]), np.array([4.4, 0, 2.2]), np.array([1.4, 0, 11.4]); Pp = A + (B - A) * (q0 * (1 - q1))[..., None] + (C_ - A) * q1[..., None]; Pp[..., 1] += 1.3 * np.sin(math.pi * q0) * np.sin(math.pi * np.clip(q1 + .12, 0, 1)); K.grid('o2_qsa', Pp[..., 0], Pp[..., 1], Pp[..., 2], sl, par=e); suns(K, T, 110); return T
def mv_quay(T, K, k, u): ten(T, K, k, u, 80, 3600, .82); T['w'].node_tree.nodes['RIP'].inputs['W'].default_value = .5 * u; T['boat'].location = (-9 - 5 * u, 104 + 13 * u, -.95 + .10 * math.sin(u * 4)); T['boat'].rotation_euler = (.03 * math.sin(u * 4 + 1), 0, 2.5)
@stage
def basin(b, K):
    """The basin where a man waters his camels; half of it has new clay. He is not there. Then the water in it trembles."""
    He = Heavens(K, 6000.); T = dict(He=He); r = np.random.default_rng(35); hz = (40, 2200, '#d9a58c', .88); fx = lambda x, y: .09 * (noise(x / 1.8, y / 1.8, 3, 5) - .5) + 2.4 * (noise(x / 40, y / 40, 5, 4) - .5) * sm((np.hypot(x, y) - 7) / 25) + 210 * np.clip((y - 500) / 2000, 0, 1) * noise(x / 460 + 1, y / 460, 7, 7, ridge=True) - .05 * np.exp(-((np.hypot(x / 1.5, y / 1.15) - 1.45) / .35) ** 2)
    g = np.concatenate([-np.geomspace(3600, 4.55, 170), np.linspace(-4.5, 4.5, 1300), np.geomspace(4.55, 3600, 170)]); X, Y = np.meshgrid(g, g); Z = fx(X, Y); foot = lambda u, v: np.maximum(1 - np.sqrt(((u - .036) / .040) ** 2 + ((v) / .088) ** 2), 1 - np.sqrt(((u + .036) / .040) ** 2 + ((v) / .088) ** 2)) * .04; mk = []
    for i in range(60): a = r.uniform(0, 6.283); q = r.uniform(1.9, 4.2); x, y = 1.25 * q * math.cos(a), q * math.sin(a); mk.append((x, y, a + math.pi / 2 + r.normal(0, .35)))
    stamp(g, g, Z, mk, foot, .022, .13); gm = rock(K, 'o2_hgr', [('coast_sand_05', 1.3), ('sandy_gravel', 5.)], '#c7a681', hz); K.grid('o2_hgd', X, Y, Z, gm); fz = one(fx)
    a, t = np.meshgrid(np.linspace(0, 2 * math.pi, 620), np.linspace(0, 1, 190)); prof = np.array([(0, .10), (.80, .11), (.95, .17), (1.02, .34), (1.07, .52), (1.13, .575), (1.22, .56), (1.29, .46), (1.34, .20), (1.42, -.06)]); s = np.linspace(0, 1, len(prof)); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T))]); s /= s[-1]; pr, pz = np.interp(t, s, prof[:, 0]), np.interp(t, s, prof[:, 1]); new = sm((np.cos(a - .5) - .10 + .30 * (noise(a * 2.2, t * 4, 8, 4) - .5)) / .10); cx, cy = np.cos(a), np.sin(a); n1, n2 = noise(cx * 2.4 + 5, cy * 2.4 + t * 3.5, 4, 5) - .5, noise(cx * 9 + 5, cy * 9 + t * 11, 6, 5) - .5; q = pr + ((.10 * n1 + .055 * n2) * (1 - new) + (.05 * n1 + .012 * n2) * new + .012 * new) * (pr > .5); z = pz + (.05 * n1 + .04 * n2) * (1 - new) + (.03 * n1 + .010 * n2) * new; wear = np.clip((noise(cx * 3 + 9, cy * 3 + t, 11, 4) - .52) / .2, 0, 1) * (1 - new) * np.clip((pz - .3) / .2, 0, 1); z = z - .13 * wear; cm = own(rock, K, 'o2_hcl', [('clay_plaster', .9)], '#b8906a', None, 1.2) if 0 else tile(K, 'o2_hcl', 'clay_plaster', .9, '#b8906a', .95, 2.2, sat=.8); nn, l, N, mt, rng, mixc = look_nodes(cm); P = nn['Principled BSDF']; sc = P.inputs['Base Color'].links[0].from_socket; f = at(N, 'new'); l.new(mixc(f, sc, mixc(1., sc, '#7a5a42', 'MULTIPLY')), P.inputs['Base Color']); l.new(mt('SUBTRACT', .95, mt('MULTIPLY', f, .52)), P.inputs['Roughness']); [l.new(mt('SUBTRACT', 1., mt('MULTIPLY', f, .86)), q.inputs['Strength']) for q in nn if q.type == 'BUMP']; o = K.grid('o2_hba', 1.15 * q * cx, .95 * q * cy, z, cm); attr(o, 'new', new)
    x, y = np.meshgrid(np.linspace(-1, 1, 420), np.linspace(-1, 1, 420)); k = np.maximum(np.abs(x), np.abs(y)) / np.maximum(np.hypot(x, y), 1e-6); T['wx'], T['wy'] = x * k * 1.14, y * k * .95; T['w'] = K.grid('o2_hwa', T['wx'], T['wy'], x * 0 + .33, K.mat('o2_hwm', '#131f26', .02, Specular_IOR_Level=.9)); bw = prop(K, 'wooden_bowl_01')
    if bw: o = K.add('o2_hbw', bw, loc=(1.75, -1.25, fz(1.75, -1.25) - .01), rot=(.04, -.03, 0)); s_ = .46 / max(bw['size'][:2]); o.scale = (s_,) * 3; u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 60), np.linspace(0, 1, 24)); wc = K.mat('o2_hwc', '#6b4a35', .35, bump=(30, .6, .006)); K.grid('o2_hcy', 1.75 + .185 * v * np.cos(u), -1.25 + .185 * v * np.sin(u), fz(1.75, -1.25) + bw['size'][2] * s_ * .72 + .07 * (1 - v ** 2) + .05 * (noise(v * np.cos(u) * 3 + 4, v * np.sin(u) * 3, 5, 4) - .5) * (1 - v ** 4), wc)
    le = K.mat('o2_hle', '#5a3a24', .6, bump=(26, .6, .006)); a, t = np.meshgrid(np.linspace(0, 2 * math.pi, 120), np.linspace(0, 1, 40)); R = .15 + .05 * np.sin(t * 2.4) - .012 * np.sin(5 * a) * t; bx, by = -1.75, -1.35; o = K.grid('o2_hbu', bx + R * np.cos(a), by + R * np.sin(a) * .94, fz(bx, by) - .01 + .34 * t + .016 * np.sin(5 * a + 1) * t, le); o.modifiers.new('s', 'SOLIDIFY').thickness = .008; K.lathe('o2_hbw_', [(0, .0), (.16, .0)], K.mat('o2_hbd', '#120c08', .3), 40, loc=(bx, by, fz(bx, by) + .10)); rp_ = tile(K, 'o2_hrp', 'rough_linen', .12, '#bfa273', rough=.98); q = np.linspace(0, 1, 200); C = np.stack([bx - .18 + .22 * np.cos(q * 15) * (.5 + .5 * q), by - .42 - .20 * np.sin(q * 15) * (.5 + .5 * q), q * 0], -1); C[:, 2] = [fz(x_, y_) + .018 + .020 * (i / 200) for i, (x_, y_) in enumerate(C[:, :2])]; cord(K, 'o2_hro', C, .012, rp_, .05); bark, wd = K.mat('o2_hbk', '#5a4a3a', .95), tile(K, 'o2_hwd', 'wood_table_worn', .9, '#6a5038', None, 1.6); stn = tile(K, 'o2_hst', 'clay_plaster', 1.2, '#a88866', .95, 1.8, sat=.7); lands.well(K, fz, stn, wd, rp_, r, -2.6, 4.6); lands.stones(K, fz, 60, 26, .06, .45, r, at=(0, 8), clear=lambda x, y, s: math.hypot(x, y + 8) < 2.6 or math.hypot(x + 2.6, y + 3.4) < 1.6); T['hz'] = [gm]; suns(K, T, 110); return T
def mv_basin(T, K, k, u):
    ten(T, K, k, u, 40, 2200, .84); a = k.get('shake', 0) * ease(.18, .45, u) * (1 - .35 * ease(.7, 1, u)); x, y = T['wx'], T['wy']; q = 1 - np.hypot(x / 1.14, y / .95); t = u * k.get('secs', 3.); setz(T['w'], x, y, .33 + .0006 * (noise(x * 3 + .4 * t, y * 3, 3, 3) - .5) + a * .0024 * (np.cos(q * 74 - t * 17) * np.exp(-q * 1.3) + .6 * np.cos(q * 118 - t * 25 + 1) * np.exp(-q * 2.) + .30 * np.cos(np.hypot(x, y) * 74 - t * 15)))
#SHOTS
V(0, 'eye', ((-42, -262, 96), (0, 40, 112)), ((-16, -240, 88), (0, 40, 120)), (30, 32), 0, step=6, ex=.7)                               # 0 the storm stands around the city of palms and does not go in
V(1, 'eye', ((3.5, -122, 5.2), (0, -420, 118)), ((2.0, -134, 5.4), (0, -420, 118)), (34, 35), 0, step=6, ex=.7, dusty=1)                             # 1 the road out of the gate runs to the foot of the storm; there the storm stands
V(2, 'salt', ((-13, 70, 2.6), (3, 200, 44)), ((-9, 78, 2.4), (3, 200, 44)), (30, 31), 0, step=6, on='tents storm', ex=.75)                 # 2 a camp of black tents on white salt, the storm over it
V(3, 'salt', ((.34, -21.2, 1.35), (.0, 10, 1.05)), ((.26, -21.6, 2.15), (.0, 10, 1.25)), (31, 31), 0, on='strip far storm', ex=.75)                    # 3 one line of footprints, alone, from above
V(4, 'salt', ((-.95, -9.4, 1.35), (.12, 10, 2.5)), ((-.70, -7.8, 1.25), (.12, 10, 2.4)), (32, 33), 5.6, on='strip far tents storm', ex=.75, focus=(0, -4.5, 0))     # 4 the line goes on, straight at the camp
V(5, 'salt', ((.9, -2.7, 1.25), (-.05, 1.2, .72)), ((.62, -2.2, 1.12), (-.05, 1.2, .72)), (34, 36), 5.6, on='stand far tents storm', ex=.75, focus=(0, 0, 0))     # 5 here the feet stopped, side by side, before the camp
V(6, 'salt', ((.09, -1.08, .74), (.0, .35, .25)), ((.03, -.88, .66), (.0, .35, .22)), (37, 38), 4., on='stand far tents storm', ex=.75, focus=(0, 0, 0))      # 6 two feet, side by side, deep in the salt
V(7, 'salt', ((-2.5, -25, 15), (0, 1.5, 10.0)), ((1.5, -23, 17.5), (0, 1.5, 11.8)), (32, 32), 0, on='strip far crowd storm', ex=.75)                    # 7 a crowd stood round one place
V(8, 'salt', ((3.8, -11.9, .85), (3.0, -4, .32)), ((4.4, -11.5, .80), (3.6, -4, .32)), (34, 35), 4., on='near crowd storm', ex=.75, focus=(3.9, -9.6, 0))        # 8 all their feet are turned one way
V(9, 'salt', ((.75, -3.0, 1.75), (0, .85, .42)), ((.55, -2.7, 1.68), (0, .85, .42)), (33, 34), 5.6, step=2, on='crack far crowd storm', way=1, ex=.75, focus=(0, 0, 0))   # 9 the ground breaks, through the two feet
V(10, 'salt', ((-.70, -2.6, 1.6), (0, .85, .42)), ((-.45, -2.3, 1.45), (0, .75, .38)), (34, 36), 5.6, step=2, on='crack far crowd storm', way=-1, ex=.75, focus=(0, 0, 0))  # 10 it closes
V(11, 'salt', ((.2, -7.0, .95), (0, 12, 2.4)), ((.15, -5.8, .90), (0, 12, 2.4)), (30, 31), 5.6, on='strip far crowd storm', ex=.75, focus=(0, -2, 0))           # 11 the ring, from inside: nothing in it but the two feet
V(12, 'salt', ((-.9, -5.6, 1.7), (.1, 14, 4.6)), ((-.7, -4.8, 1.7), (.1, 14, 4.8)), (30, 31), 0, step=2, on='strip far crowd storm cloud', ex=.85, shade=(420, -34), sun=7.)   # 12 the cloud goes back, the light comes over the salt
V(13, 'salt', ((.55, -1.9, .95), (0, .95, .34)), ((.35, -1.55, .85), (0, .95, .30)), (37, 38), 4., on='next far crowd storm', ex=.8, sun=8., focus=(0, .4, 0))      # 13 the same two feet, and one step further on two more
V(14, 'salt', ((.32, -2.05, 1.02), (.16, -.2, .50)), ((.24, -1.85, .96), (.16, -.2, .46)), (38, 39), 3.2, on='stand crowd storm sword', ex=.75, focus=(.2, -.55, 0))    # 14 a sword on the salt
V(15, 'salt', ((.26, -1.34, .66), (.14, -.2, .27)), ((.18, -1.20, .60), (.14, -.2, .24)), (34, 35), 3.2, on='stand crowd storm broken', ex=.75, focus=(.16, -.55, 0))    # 15 its edge is torn, it lies in two pieces
V(16, 'salt', ((-1.6, -7.5, 1.5), (.6, 30, 5.0)), ((-1.3, -6.0, 1.7), (.6, 30, 5.4)), (30, 31), 0, on='strip far go calm', ex=.75)                          # 16 evening, the storm is gone, the line goes on
V(17, 'salt', ((16, 40, 2.4), (-6, 200, 105)), ((12, 48, 2.6), (-4, 200, 112)), (30, 32), 0, step=3, on='tents storm', ex=.45, sky=.5, sun=4.)                    # 17 the camp again, the storm stands higher
V(18, 'gate', ((-.35, -5.6, 1.45), (.05, 0, 2.55)), ((-.15, -4.7, 1.45), (.05, 0, 2.50)), (31, 32), 0, step=4, ex=1.25)                      # 18 inside: the gate is barred, the dust comes through the cracks
V(19, 'gate', ((-.15, -4.9, 1.45), (.10, 0, 2.50)), ((.05, -4.1, 1.45), (.25, 0, 2.45)), (32, 33), 0, step=2, ex=.4, open=1)              # 19 one leaf opens; footprints go out
V(21, 'kahf', ((.20, -.62, .92), (.03, .17, .46)), ((.10, -.52, .86), (.05, .17, .44)), (44, 46), 5.6, step=3, ex=.7, focus=(.1, .1, .34))         # 21 the first ten verses of the chapter of the cave, one after the other in the sun
V(25, 'salt', ((-.42, -2.1, .52), (.10, 14, 6.6)), ((-.30, -1.75, .46), (.10, 14, 6.9)), (27, 28), 4., step=6, on='stand far tents storm', ex=.75, focus=(0, 0, 0))     # 25 the two feet, and all that stands in front of them
V(26, 'salt', ((5.0, -13.7, 2.4), (.3, 2, 2.5)), ((4.2, -13.5, 2.3), (.3, 2, 2.5)), (31, 32), 8., step=6, on='strip near far crowd storm', ex=.75, focus=(3.6, -9.4, 0))            # 26 the ring again, from behind it: everybody waits
V(27, 'kahf', ((-.17, -.30, .74), (.03, .17, .44)), ((-.13, -.30, .72), (.03, .17, .41)), (56, 58), 4., step=3, ex=.2, sweep=(.045, -.02), focus=(.0, .12, .42))            # 27 close: one line of it in the sun
V(28, 'kahf', ((.40, -1.02, .90), (.02, .25, .56)), ((.30, -.84, .86), (.02, .25, .54)), (33, 34), 8., step=3, ex=1.1, sweep=(.24, .100), focus=(0, .1, .35))                   # 28 the book on its stand; the sun comes to its first line
V(30, 'banks', ((-1.5, -84, 17), (0, 200, 48)), ((-1.0, -76, 16), (0, 200, 48)), (36, 37), 0, step=2, ex=.3, left=(.0, 1.), right=(0, 0))        # 30 two towns on one river before morning: the windows of the one are lit
V(31, 'banks', ((-1.0, -76, 16), (0, 200, 48)), ((-.5, -68, 15), (0, 200, 48)), (37, 38), 0, step=2, ex=.3, left=(1., 1.), right=(0, 1.))        # 31 and of the other
V(32, 'banks', ((1.0, -60, 5.5), (0, 60, 3.0)), ((.6, -48, 5.0), (0, 70, 3.0)), (40, 42), 0, step=4, ex=.3, left=(1., 1.), right=(1., 1.))         # 32 in the water their lights are one
V(33, 'spring', ((-1.15, -7.2, 1.45), (.45, 4, 4.9)), ((-.75, -6.2, 1.35), (.50, 4, 4.8)), (29, 30), 0, step=2, ex=.85, secs=3.5)               # 33 a palm, a small stream at its foot
V(34, 'upper', ((-.35, -3.1, 1.35), (.12, 2.8, 1.50)), ((-.15, -2.5, 1.35), (.15, 2.8, 1.48)), (27, 28), 0, step=2, ex=.6)                        # 34 the door is broken in, and there is nobody
V(35, 'upper', ((-.28, -.62, 1.5), (-.52, .66, 3.3)), ((-.42, -.12, 1.62), (-.54, .82, 3.4)), (27, 28), 0, step=3, ex=.6, up=1)                    # 35 the opening in the roof, and the sky
V(22, 'sham', ((-196, -262, 50), (22, 40, 70)), ((-176, -240, 47), (20, 40, 70)), (40, 41), 0, step=6, ex=.35, sky='blue', to=(.75, .9))         # 22 the old city before dawn, one white tower over it
V(23, 'sham', ((-34, -62, 13), (0, 4, 60)), ((-31, -57, 13), (0, 4, 63)), (32, 32), 0, step=6, ex=.45, sky='blue', to=(-.6, -1))                    # 23 the end of the tower, and only sky over it
V(36, 'sham', ((-66, -100, 20), (4, 0, 49)), ((-56, -88, 19), (4, 0, 49)), (33, 34), 0, step=4, ex=.35, sky='pearl', up=(.25, 1.), to=(-.55, -1))        # 36 the first light comes down the white tower
V(37, 'sham', ((30, -44, 34), (-2, 0, 66)), ((27, -40, 35), (-2, 0, 69)), (30, 30), 0, step=6, ex=.35, sky='pearl', up=(.8, 1.), to=(.5, -1))              # 37 the end of the tower in the morning, the sky open
V(38, 'door', ((-.9, -4.1, 1.25), (.05, 3.4, 1.98)), ((-.5, -3.4, 1.20), (.05, 3.4, 1.95)), (31, 32), 0, ex=.45)                                   # 38 the shoes of those who stand inside
V(39, 'hall', ((1.9, 15.6, 1.75), (-.02, 21.0, 2.35)), ((1.55, 16.3, 1.65), (-.02, 21.0, 2.30)), (29, 30), 0, ex=.7, day=(.0, .1))                        # 39 the place in front, one mat
V(40, 'hall', ((-1.6, -11, 1.7), (.4, 14, 3.1)), ((-.9, -8.5, 1.6), (.3, 14, 3.1)), (27, 28), 0, ex=.7, day=(.15, .35))                             # 40 row behind row, all the same
V(41, 'hall', ((-6.8, -6.5, 1.15), (4.5, 9, 2.2)), ((-6.2, -4.5, 1.1), (4.8, 10, 2.2)), (28, 29), 0, step=4, ex=.7, day=(.3, 1.))                   # 41 the morning comes in over the rows
V(90, 'hall', ((-.55, 9.6, .95), (.1, 21.6, 2.85)), ((-.25, 11.0, .92), (.1, 21.6, 2.80)), (30, 31), 5.6, ex=.7, day=(.05, .15), focus=(0, 19.5, 0))             # 90 the front mat, seen from the first rows
V(91, 'hall', ((6.4, 1.5, .62), (-5, 4.2, 1.75)), ((6.4, 3.2, .60), (-5, 5.9, 1.75)), (30, 31), 5.6, ex=.7, day=(.1, .3), focus=(3.2, 2.6, 0))                      # 91 along one row, from its end
V(42, 'drops', ((-.05, -.34, .055), (.055, .02, .148)), ((-.02, -.31, .060), (.050, .02, .146)), (40, 42), 5.6, step=1, ex=.3, secs=2.8, focus=(0, 0, .1))               # 42 drops run off the end of a leaf into still water
V(43, 'drops', ((.070, -.105, .300), (.196, .022, .262)), ((.088, -.092, .292), (.200, .022, .262)), (44, 47), 8., step=4, ex=.3, shine=1, focus=(.19, .012, .243))            # 43 on the leaf they stand round; the light comes and they shine
V(44, 'lump', ((-.05, -.262, .078), (.0, .02, .128)), ((-.03, -.236, .076), (.0, .02, .126)), (30, 31), 8., step=4, ex=.3, left=(1., .97), cloud=(.10, .13), focus=(0, -.02, .08))          # 44 a white mountain in the mist
V(45, 'lump', ((.08, -.36, .62), (.0, .10, .0)), ((.05, -.27, .60), (.0, .07, .0)), (31, 33), 11., step=2, ex=.3, down=1, left=(.86, .30), cloud=(.15, .26), focus=(0, 0, .05))                   # 45 it is a lump of salt in a bowl of water, and it goes
V(46, 'ludd', ((-1.6, -52, 1.9), (0, 0, 8.4)), ((-1.2, -43, 1.8), (0, 0, 8.0)), (32, 33), 0, step=3, ex=.5, wind=2.6, clear=(0, .1), h=.5)                                 # 46 the white road, an old gate at its end, wind
V(47, 'ludd', ((-2.0, -17.5, 1.5), (.2, 0, 6.6)), ((-1.2, -14.5, 1.5), (.1, 0, 6.4)), (28, 29), 0, step=3, ex=.75, clear=(.05, .25))                                          # 47 the gate, dust in it
V(48, 'ludd', ((.9, -10.5, 1.2), (-.1, 0, 4.9)), ((.6, -8.8, 1.3), (-.1, 0, 4.8)), (28, 29), 0, step=3, ex=.6, clear=(.3, 1.), wind=.2)                                       # 48 it settles; the light comes through
V(49, 'tracks', ((.10, -1.75, 1.05), (-.04, 1.3, .22)), ((.05, -1.25, .98), (-.04, 1.6, .20)), (31, 33), 8., step=4, ex=.0, focus=(0, .2, 0))                                # 49 a wolf's paws and a lamb's hooves, side by side, down to the water
V(92, 'tracks', ((.1, .9, .80), (5.2, 13.5, 3.0)), ((.5, 1.5, .72), (5.2, 13.5, 3.0)), (32, 33), 0, step=6, ex=.35, late=1)                                              # 92 the same water in the evening: everything is still
V(24, 'gold', ((-.62, -1.30, .84), (.10, .5, .33)), ((-.42, -1.05, .72), (.08, .5, .33)), (33, 35), 5.6, step=6, ex=.0, focus=(0, 0, .28))                                    # 24 a basket of gold by the path, grown over; nobody took it
V(50, 'gap', ((-60, -1080, 70), (0, 0, 175)), ((-40, -980, 58), (0, 0, 175)), (40, 42), 0, step=8, ex=1.15, on='town', lit=2.)                                 # 50 a road through a wide land to two mountains
V(51, 'gap', ((-12, -300, 5.5), (0, 0, 128)), ((-6, -262, 5), (0, 0, 132)), (30, 31), 0, step=6, ex=1.10, on='dust')                                                 # 51 between them one narrow way
V(52, 'gap', ((-34, -520, 24), (0, -120, 74)), ((-26, -485, 20), (0, -120, 76)), (34, 35), 0, step=4, ex=1.05, on='town trees dust', lit=6.)                              # 52 a small village at the foot of it
V(53, 'gap', ((0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 0, 0)), (28, 29), 0, step=3, ex=1.40, on='ruin dust', org='ruin', near=((1.3, -7.6, 2.0), (-13, 520, 92), (.7, -6.0, 1.9), (-13, 520, 92)))                                  # 53 what is left of houses, the gap behind them
V(54, 'gap', ((4, -150, 2.2), (0, 60, 86)), ((2, -128, 2.2), (0, 60, 92)), (28, 29), 0, step=3, ex=0.5, on='dust', pw=1.3, sun=1.6, wind=9.)                              # 54 the dark way between the mountains, dust comes out of it; nobody
V(55, 'gap', ((0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 0, 0)), (30, 31), 11., step=6, ex=1.15, on='cloth town', near=((.10, -1.62, .94), (.0, 1.6, 1.0), (.05, -1.36, .86), (.0, 1.6, .98)))     # 55 gold and silver on a cloth, the gap behind
V(56, 'gap', ((0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 0, 0)), (44, 47), 2.8, step=8, ex=0.75, on='cloth town', near=((.62, -.66, .30), (.0, .06, .07), (.50, -.70, .36), (.0, .05, .08)))       # 56 it stays where it lies
V(57, 'gap', ((0, 0, 0), (0, 0, 0)), ((0, 0, 0), (0, 0, 0)), (31, 32), 8., step=8, ex=1.15, on='tools town', fn=(-1.9, .3, .2), near=((-1.75, -1.75, .95), (-1.92, 1.0, .72), (-1.85, -1.45, .88), (-1.92, 1.0, .70)))   # 57 hammers, ropes, a basket, on the first iron
V(58, 'gap', ((-3.2, -128, 3.6), (.5, -20, 33)), ((-2.2, -121, 3.3), (.5, -20, 35)), (28, 29), 0, step=6, ex=1.15, on='pile')                                      # 58 blocks of iron, each longer than a man, waiting on the road
V(59, 'gap', ((-22, -215, 34), (0, 0, 66)), ((-14, -200, 34), (0, 0, 70)), (30, 31), 0, step=2, ex=1.15, on='pile wall', built=(6, 74))                              # 59 the wall grows, course on course, from one mountain to the other
V(60, 'gap', ((-14, -170, 6), (0, 0, 62)), ((-9, -158, 6), (0, 0, 64)), (29, 30), 0, step=2, ex=.2, on='wall fire smoke', heat=(.25, 1.), htop=(-12, 62), lamp=(3e4, 5.2e5), pw=.42, sky='night')      # 60 fire at its foot, the iron begins to glow
V(61, 'gap', ((9, -205, 22), (0, 0, 73)), ((6, -186, 22), (0, 0, 72)), (31, 32), 0, step=2, ex=.2, on='wall smoke', heat=(.62, .45), htop=(60, 50), pour=(128, 6), lamp=(3e5, 7e5), sky='night')     # 61 molten copper runs down over it
V(62, 'gap', ((-17, -56, 2.4), (-1, 0, 66)), ((-14.5, -52, 2.4), (-1, 0, 65)), (23, 23.5), 0, step=6, ex=.45, on='wall ladder', cop=1, sky='pearl', to=(-.75, -.8))               # 62 it stands; the longest ladder reaches a tenth of it
V(63, 'gap', ((30, -330, 16), (0, 0, 84)), ((24, -300, 15), (0, 0, 84)), (34, 36), 0, step=6, ex=.45, on='wall trees', cop=1, sky='pearl', to=(-.75, -.8))                   # 63 nobody before it, no name on it
V(64, 'gap', ((-34, -44, 104), (12, -330, 30)), ((-24, -44, 100), (10, -330, 28)), (42, 44), 0, step=6, ex=.75, on='wall town trees', cop=1, sky='gold', lit=2.)              # 64 behind it the valley is safe: smoke of small fires, morning
V(65, 'gap', ((-20, -235, 14), (0, 0, 72)), ((-14, -222, 14), (0, 0, 66)), (31, 32), 0, step=2, ex=.2, on='wall crumble', cop=1, sky='pearl', fall=(0, 1.05), to=(-.75, -.8))      # 65 and one day it is dust
V(66, 'hole', ((-.30, -1.15, 1.02), (.02, 0, 1.14)), ((-.20, -.88, 1.00), (.02, 0, 1.10)), (34, 36), 8., step=2, ex=.3, focus=(0, -.17, 1.))                           # 66 a small hole in the iron, and light comes through
V(67, 'flood', ((-14, -96, 26), (0, 180, 74)), ((-8, -80, 22), (0, 180, 72)), (30, 31), 0, step=2, ex=.25, go=(.10, .95))                                              # 67 dust comes down from every hill
V(68, 'lake', ((-4.5, -4.5, 2.6), (2.0, 40, 6.4)), ((-3.6, -2.5, 2.4), (2.2, 40, 6.0)), (30, 31), 0, step=3, ex=.1, level=(-.02, -1.35))                                   # 68 the lake sinks away from its shore
V(69, 'lake', ((-9, 4, 3.6), (4, 60, 8.5)), ((-6.5, 6, 3.0), (4, 60, 8.0)), (30, 31), 0, step=6, ex=.0)                                                             # 69 its bed is dry
V(70, 'lake', ((-1.7, 13.2, -.15), (3.0, 21.5, 1.6)), ((-1.1, 14.0, -.25), (3.0, 21.5, 1.6)), (30, 31), 8., step=8, ex=.0, focus=(2.4, 20, 0))                           # 70 a boat lies where the water was
V(71, 'tur', ((-420, -560, 300), (0, 1500, 560)), ((-360, -420, 292), (0, 1500, 570)), (34, 35), 0, step=3, ex=1.2, moon=6., at='far', secs=3.)                                 # 71 a mountain, and the dust around it like a sea
V(72, 'tur', ((-1.3, -4003.4, 1501.75), (.1, -3990, 1501.6)), ((-.9, -4002.6, 1501.70), (.1, -3990, 1501.7)), (27, 28), 0, step=3, ex=1.1, at='near')              # 72 mats on the rock, high above it
V(73, 'tur', ((-300, -1500, 520), (0, 1500, 330)), ((-300, -1440, 520), (0, 1500, 330)), (32, 33), 0, step=3, ex=1.7, at='far', moon=5.5, level=(110, -260), secs=3.)             # 73 in one night it is gone, the land lies still
V(74, 'worm', ((-.010, -.105, .062), (.046, .004, .030)), ((.006, -.088, .052), (.050, .003, .029)), (62, 74), 5.6, step=2, ex=.0, focus=(.05, .0, .022), secs=3.)          # 74 a worm on the blade of a sword
V(75, 'fruit', ((-.10, -.52, .16), (.0, .1, .135)), ((-.04, -.46, .15), (.0, .1, .130)), (40, 43), 5.6, step=8, ex=.35, focus=(0, -.02, .07))                           # 75 a pomegranate, open
V(76, 'seat', ((.75, -3.5, 1.62), (-.05, 6, 2.25)), ((.55, -3.0, 1.55), (-.05, 6, 2.25)), (29, 30), 0, step=4, ex=.9, up=(.05, .75), h=.42)                                         # 76 a bench that looks east; there it is dark, and the light comes from behind
V(77, 'seat', ((1.35, 5.0, 1.10), (-.30, -6, 2.45)), ((1.10, 4.5, 1.05), (-.30, -6, 2.55)), (32, 33), 0, step=3, ex=.5, up=(.25, 1.), h=.16, sky='dusk', glow=1.7, to=(-.05, -1), hzc='#8a6c66', disc=(235, 430))      # 77 the camera has turned round: the sun comes up in the west
V(100, 'field', ((.5, -.3, 2.15), (1.2, 10, 1.95)), ((.35, .1, 2.2), (1.2, 10, 2.05)), (30, 31), 0, step=4, ex=.3, sky='gold', to=(.12, 1), sun=(1, 5), h=(.05, .16), pw=(.5, .85), disc=(60, 520), dc='#ffb060', dp=8)      # 100 a field of sunflowers, all turned to the east; the sun comes up in front of them
V(101, 'pane', ((.10, -2.75, 1.60), (.05, 0, 2.30)), ((.06, -2.5, 1.60), (.05, 0, 2.28)), (31, 32), 0, step=6, ex=.7, sky='gold', to=(.06, 1), sun=(5, 5.6), h=(.20, .24), disc=(700, 800))      # 101 a curtain that nobody opens, the sun behind it
V(102, 'flat', ((0, -2, 1.45), (0, 60, 7)), ((0, -1.6, 1.45), (0, 60, 7)), (32, 33), 0, step=4, ex=.3, sky='rose', to=(.05, 1), sun=(3, 2), h=(.12, .07), pw=(.9, .75), disc=(620, 380), dc='#ff9a58', dp=6, hzc='#a8687a')      # 102 the sun goes down over a wide plain
V(103, 'flat', ((.7, -1.7, .62), (.1, 4, .10)), ((.55, -1.4, .56), (.1, 4, .12)), (33, 34), 0, step=4, ex=.95, sky='after', to=(.05, 1), gl=False, sun=(3., 1.2), h=(.10, .06), pw=(1.1, .8), hzc='#4a3346')      # 103 it is gone; its last light lies over the sand
V(104, 'flat', ((-.3, -2, 1.05), (.6, 60, 6.0)), ((-.3, -1.7, 1.0), (.6, 60, 5.6)), (42, 43), 0, step=4, ex=.3, sky='rose', to=(.03, 1), sun=(1.6, .3), h=(.06, .02), pw=(.75, .45), disc=(290, 40), dc='#ff7a40', dp=3.5, hzc='#8a5266')      # 104 it goes under behind the far hills
V(105, 'field', ((0, .1, 2.0), (0, -10, 1.75)), ((0, .0, 2.0), (0, -10, 1.78)), (30, 30.5), 0, step=4, ex=.3, sky='gold', to=(.30, 1), sun=(1.5, 6), h=(.10, .34), pw=(.55, 1.))      # 105 the next morning, seen from the front: all their heads in the sun
V(106, 'field', ((0, .05, 2.0), (0, -10, 1.95)), ((0, .0, 2.0), (0, -10, 1.98)), (30, 30.5), 0, step=6, ex=.8, sky='night', to=(0, -1), sun=(0, 0), moon=.35, moonto=(-.5, -.7, -.7), pw=(1.1, 1.1), hzc='#14294a')      # 106 the same field at night, waiting, turned to the east
V(107, 'flat', ((-.3, -1.8, 1.05), (.6, 60, 6.0)), ((-.3, -1.7, 1.0), (.6, 60, 6.0)), (42, 42.5), 0, step=3, ex=.35, sky='after', to=(.03, 1), sun=(.1, 2.2), h=(.02, .06), glow=(.05, 1.), pw=(.35, .85), disc=(-140, 190), dc='#ff7a48', dp=3.5, hzc='#3a2944')      # 107 where it went under, the light comes back
V(108, 'field', ((0, .05, 2.0), (0, -10, 1.98)), ((0, .0, 2.0), (0, -10, 2.05)), (30, 30.5), 0, step=3, ex=.4, sky='rose', to=(-.10, -1), sun=(.6, 6.), h=(.03, .12), pw=(.45, .9), disc=(-60, 560), dc='#ff7a3c', dp=3.2, hzc='#a86e80', sc='#ff9a68')      # 108 they all look east, and behind their backs the sun comes up
V(109, 'town', ((6, -66, 36), (0, 120, 22)), ((4, -58, 35), (0, 120, 22)), (31, 32), 0, step=6, ex=.95, sky='east', to=(-.35, -1), sun=(2, 5), h=(.12, .20), sc='#ffc4a4', pw=(1.1, 1.4), hzc='#64587e')      # 109 a whole town in the light from the wrong side; ahead it is night
V(110, 'lane', ((.35, .6, 1.62), (2.3, 20, 3.6)), ((.25, 1.9, 1.62), (2.2, 20, 3.6)), (27, 28), 0, step=6, ex=.75, sky='east', to=(.62, -1), sun=(4.5, 6), h=(.34, .42), sc='#ffa67c', pw=(1.1, 1.3), hzc='#5f5480')      # 110 every door stands open, nobody is there; the light comes from the wrong end
V(111, 'quay', ((-.75, -3.3, 1.75), (1.0, 20, 1.6)), ((-.65, -3.0, 1.75), (1.0, 20, 1.6)), (31, 32), 0, step=4, ex=.4, sky='rose', to=(.16, 1), sun=(4, 5), h=(.12, .14), disc=(560, 620), hzc='#d99a88')      # 111 the rope is let go, the boat is far out
V(112, 'flat', ((0, -2, 1.5), (0, 60, 9)), ((0, -1.8, 1.5), (0, 60, 9)), (32, 33), 0, step=6, ex=.3, sky='gold', to=(0, 1), sun=(5, 6), h=(.22, .24), disc=(1000, 1060), dc='#fff0d2', dp=30, hzc='#d8b08c')      # 112 the sun over the plain, too bright to doubt
V(113, 'lamp', ((.36, -1.45, .46), (-.05, -.12, .36)), ((.30, -1.32, .42), (-.03, -.12, .33)), (42, 43), 5.6, step=3, ex=.3, day=(.10, 1.), focus=(.05, -.2, .06))      # 113 a small lamp in full sun: one hardly sees that it burns
V(114, 'lamp', ((.26, -1.25, .36), (.02, -.12, .31)), ((.20, -1.12, .33), (.02, -.12, .29)), (42, 43), 5.6, step=3, ex=.7, day=(0, 0), focus=(.05, -.2, .06))      # 114 the same lamp at night: it is all the light there is
V(115, 'way', ((.95, -13, 1.75), (.1, 0, 4.3)), ((.75, -12, 1.72), (.1, 0, 4.1)), (30, 31), 0, step=6, ex=.35, sky='blue', to=(.02, 1), sun=(6, 6), h=(.30, .30), moon=.55, moonto=(.45, .8, -.6), pw=(1.3, 1.3), hzc='#5a6a8c')      # 115 a door in a long wall stands open, its light lies on the ground
V(116, 'way', ((.30, -3.9, 1.62), (.02, 4, 2.15)), ((.18, -3.0, 1.62), (.02, 4, 2.1)), (33, 34), 0, step=6, ex=.25, sky='blue', to=(.02, 1), sun=(6, 6), h=(.30, .30), moon=.55, moonto=(.45, .8, -.6), pw=(1.3, 1.3), hzc='#c9a58c')      # 116 behind it a garden in the morning
V(117, 'way', ((-1.7, -10, 1.5), (.0, 0, 4.5)), ((-1.6, -9.6, 1.5), (.0, 0, 4.5)), (31, 31.5), 0, step=2, ex=.4, sky='blue', to=(.02, 1), sun=(6, 6), h=(.30, .30), moon=.55, moonto=(.45, .8, -.6), pw=(1.3, 1.3), open=(1, 0), hzc='#5a6a8c')      # 117 it closes; the light on the ground grows narrow and is gone
V(118, 'pane', ((.0, -2.6, 1.58), (.0, 0, 2.28)), ((.0, -2.35, 1.60), (.0, 0, 2.26)), (31, 32), 0, step=3, ex=.7, sky='gold', to=(.06, 1), sun=(5, 6), h=(.20, .24), disc=(640, 720), open=(.0, 1.))      # 118 the curtain is drawn aside
V(119, 'pane', ((.33, -.58, 1.66), (.33, 3, 2.00)), ((.33, -.50, 1.67), (.33, 3, 2.03)), (33, 34), 0, step=4, ex=.35, sky='gold', to=(.17, 1), sun=(5, 6), h=(.20, .24), disc=(430, 640), open=(1, 1))      # 119 the sun over the hills, in the east
V(120, 'way', ((2.1, -8.2, 1.45), (-.15, .4, 4.2)), ((1.9, -7.6, 1.45), (-.15, .4, 4.15)), (30, 31), 0, step=6, ex=.3, sky='gold', to=(.02, 1), sun=(6, 6.5), h=(.38, .40), pw=(.55, .7), hzc='#c9a58c')      # 120 the door, still open, broad day
V(121, 'way', ((1.05, -4.3, .70), (.12, -.3, 2.20)), ((.98, -3.95, .66), (.12, -.3, 2.18)), (30, 31), 0, step=6, ex=.35, sky='gold', to=(.02, 1), sun=(6, 6.5), h=(.38, .40), pw=(.55, .7), hzc='#c9a58c', shoes=1)      # 121 a pair of sandals before its step
V(122, 'field', ((0, .05, 2.0), (0, -10, 1.98)), ((0, .0, 2.0), (0, -10, 2.02)), (30, 30.5), 0, step=2, ex=.3, sky='gold', to=(-.10, -1), sun=(5, 6), h=(.22, .30), pw=(.8, .95), disc=(900, 1000), turn=(0, 172))      # 122 the flowers turn round to the west
V(123, 'basin', ((2.3, -5.4, 2.0), (-.05, 0, 1.35)), ((2.0, -5.0, 1.9), (-.05, 0, 1.30)), (31, 32), 0, step=6, ex=.85, sky='rose', to=(-1, .22), sun=(5, 5.5), h=(.30, .32), hzc='#c99088')      # 123 the basin, half of it new clay, the tools beside it
V(124, 'basin', ((-1.45, -1.55, 1.42), (.10, .30, .62)), ((-1.35, -1.42, 1.36), (.10, .30, .60)), (31, 32), 0, step=2, ex=.7, sky='rose', to=(-1, .22), sun=(5.5, 5.5), h=(.32, .32), hzc='#c99088', shake=1.)      # 124 nobody touched the water, and it trembles
STEP = {0: 6, 1: 6, 2: 6, 3: 12, 4: 12, 5: 12, 6: 12, 7: 12, 8: 12, 9: 2, 10: 2, 11: 12, 12: 2, 13: 12, 14: 12, 15: 12, 16: 12, 17: 3, 18: 4, 19: 2, 21: 3, 22: 6, 23: 6, 24: 6, 25: 6, 26: 6, 27: 3, 28: 3, 30: 2, 31: 2, 32: 4, 33: 2, 34: 2, 35: 3, 36: 4, 37: 6, 38: 12, 39: 12, 40: 12, 41: 4, 42: 1, 43: 4, 44: 4, 45: 2, 46: 3, 47: 3, 48: 3, 49: 4, 50: 8, 51: 6, 52: 4, 53: 3, 54: 3, 55: 6, 56: 8, 57: 8, 58: 6, 59: 2, 60: 2, 61: 2, 62: 6, 63: 6, 64: 6, 65: 2, 66: 2, 67: 2, 68: 3, 69: 6, 70: 8, 71: 3, 72: 3, 73: 3, 74: 2, 75: 8, 76: 4, 77: 3, 90: 12, 91: 12, 92: 6, 100: 4, 101: 6, 102: 4, 103: 4, 104: 4, 105: 4, 106: 6, 107: 3, 108: 3, 109: 6, 110: 6, 111: 4, 112: 6, 113: 3, 114: 3, 115: 6, 116: 6, 117: 2, 118: 3, 119: 4, 120: 6, 121: 6, 122: 2, 123: 6, 124: 2}  # how far apart the key pictures of each shot are; film.py reads this very line, so it repeats the step of the rows above
#END
class Stage(Kit):
    """A kit that puts everything into the collection of its place, and can hide a thing with all that hangs on it."""
    def show(k, o, on):
        for q in (o, *o.children_recursive): q.hide_render = not on
def place(S, name):
    b = S['b']; sc = b.context.scene
    if name not in S['P']:
        import time; t0 = time.time(); old, om = set(b.data.objects), set(b.data.materials); K = Stage(b); sc.world = None; T = STAGES[name](b, K); co = b.data.collections.new('o2_' + name); sc.collection.children.link(co)
        for o in [o for o in b.data.objects if o not in old]: [c.objects.unlink(o) for c in list(o.users_collection)]; co.objects.link(o)
        for m in b.data.materials:
            if m not in om and not m.name.startswith(('o2_', 'om_')): m.name = f'o2_{name}_{m.name}'
        T.update(K=K, world=sc.world, cam=sc.camera if sc.camera and sc.camera not in old else None, col=co); S['P'][name] = T; b.context.view_layer.update(); print('place', name, round(time.time() - t0, 1), 's', flush=True)
        if T['cam'] is None: T['cam'] = K.cam(45, 4); sc.collection.objects.unlink(T['cam']); co.objects.link(T['cam'])
    T = S['P'][name]
    if S.get('on') != name: S['on'] = name; [setattr(q['col'], 'hide_render', q is not T) for q in S['P'].values()]; sc.world = T['world']; sc.camera = T['cam']
    return T
def build(bpy, ctx): return dict(b=bpy, P={})
def shot(S, n, u):
    s = SHOTS[n]; T = place(S, s['stage']); K = T['K']; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; f = globals().get('mv_' + s['stage']); f and f(T, K, s['k'], u); e = u * u * (3 - 2 * u) * .4 + u * .6; near = s['k'].get('near'); s = {**s, 'a': [np.array(p) + T[s['k'].get('org', 'near')] for p in near[:2]], 'b': [np.array(p) + T[s['k'].get('org', 'near')] for p in near[2:]]} if near else s; q = [np.array([mix(x, y, e) for x, y in zip(*p)]) for p in zip(s['a'], s['b'])]; c = T['cam'].data; K.look(T['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e)); c.dof.use_dof = s['stop'] > 0; fo = np.array(s['k'].get('fn', (0, 0, .08))) + T['near'] if near else s['k'].get('focus'); c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float(np.linalg.norm((np.array(fo) if fo is not None else q[1]) - q[0]))
V(104, 'eye', ((26, 52, 30), (-10, -420, 74)), ((18, 40, 29), (-10, -420, 76)), (30, 32), 0, step=6, ex=.7)                               # 104 over the roofs and the wall of the city he came from: the storm stands behind them
V(105, 'salt', ((17, 88, 2.2), (-3, 200, 40)), ((13, 95, 2.1), (-3, 200, 41)), (32, 34), 0, step=6, on='tents storm', ex=.75)                 # 105 the camp of the deceiver from its other side
def frame(bpy, ctx, S, i, t): n = int(t / EACH); shot(S, n if n in SHOTS else 0, (t - n * EACH) / EACH)
DURATION = EACH * (max(SHOTS) + 1)
