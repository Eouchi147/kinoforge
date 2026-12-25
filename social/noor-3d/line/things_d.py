"""One Line: shapes shared by hour, kin, mercy, mother, near, neighbour, road, sleep, smile, thanks, worker (and wall, heart, stone, animal): pictures laid on things, leaf shade, skies, fallen things, drops."""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from things import *
HERE = os.path.dirname(os.path.abspath(__file__))
def uv(o, f):
    """a UV map from the points of the mesh: f(co N x 3) -> N x 2"""
    m = o.data; co = np.zeros(len(m.vertices) * 3, np.float32); m.vertices.foreach_get('co', co); q = np.asarray(f(co.reshape(-1, 3)), np.float32); li = np.zeros(len(m.loops), np.int32); m.loops.foreach_get('vertex_index', li); L = m.uv_layers.new(name='uv') if not m.uv_layers else m.uv_layers[0]; L.data.foreach_set('uv', q[li].reshape(-1)); return o
def pic(n, l, K, path, interp='Linear', ext='EXTEND', vec=None, data=False):
    x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(path, check_existing=True); x.interpolation = interp; x.extension = ext
    if data: x.image.colorspace_settings.name = 'Non-Color'
    if vec is not None: l.new(vec, x.inputs[0])
    return x
def math_(n, l, op, a, b=0., clamp=False):
    z = n.new('ShaderNodeMath'); z.operation = op; z.use_clamp = clamp
    for i, v in enumerate((a, b)): l.new(v, z.inputs[i]) if hasattr(v, 'links') else setattr(z.inputs[i], 'default_value', v)
    return z.outputs[0]
def mixc(n, l, a, b, k, how='MIX'):
    m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = how
    for i, v in ((0, k), (6, a), (7, b)):
        if hasattr(v, 'links'): l.new(v, m.inputs[i])
        else: m.inputs[i].default_value = lin(v) if isinstance(v, str) else v
    return m.outputs[2]
def noi(n, l, scale, detail=5, rough=.5, at='Object', stretch=None, w=None):
    c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; t.inputs['Roughness'].default_value = rough; s = c.outputs[at]
    if stretch: m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = stretch; l.new(s, m.inputs[0]); s = m.outputs[0]
    l.new(s, t.inputs[0]); return t.outputs[0]
def ramp(n, l, x, *P):
    """P: (place, colour or grey)"""
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; c = lambda v: lin(v) if isinstance(v, str) else (v, v, v, 1); e[0].position, e[0].color = P[0][0], c(P[0][1]); e[1].position, e[1].color = P[-1][0], c(P[-1][1])
    for p, v in P[1:-1]: e.new(p).color = c(v)
    l.new(x, r.inputs[0]); return r.outputs[0]
def bump(n, l, p, h, strength=.5, dist=.001, after=None):
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = strength; b.inputs['Distance'].default_value = dist; l.new(h, b.inputs['Height'])
    if after is not None: l.new(after, b.inputs['Normal'])
    l.new(b.outputs[0], p.inputs['Normal']); return b.outputs[0]
def leaf(L=.07, w=.022, n=9):
    u = np.linspace(0, 1, n); h = w * np.sin(math.pi * u ** .8) ** .9; V = [(x * L, y, 0) for x, y in zip(u, h)] + [(x * L, -y, 0) for x, y in zip(u, h)]; return V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]
def shade(K, to, d, far=1.6, size=(1., 1.), n=140, seed=1, L=.085, hole=None, stems=7):
    """Leaves between the sun and the thing, out of the picture: only their shadow is seen. Returns fn(t): they stir. hole: (x, y, r) kept free, in metres of the shade"""
    g = np.random.default_rng(seed); q = mathutils.Vector(d).normalized(); e = K.empty('shade', tuple(mathutils.Vector(to) + q * far)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = q.to_track_quat('Z', 'Y'); b = K.mat('leafshade', '#0a1206', 1.); O = []; k = 0
    for s in range(stems):
        x0, y0, a = g.uniform(-size[0] / 2, size[0] / 2), g.uniform(-size[1] / 2, size[1] / 2), g.uniform(0, 6.3); m = K.empty('twig', (x0, y0, 0), par=e); V, F = [], []
        for i in range(n // stems):
            u = i / (n // stems); px, py = (u - .4) * .55 * math.cos(a), (u - .4) * .55 * math.sin(a); wx, wy = x0 + px, y0 + py
            if hole and math.hypot(wx - hole[0], wy - hole[1]) < hole[2]: continue
            r = a + (1 if i % 2 else -1) * g.uniform(.5, 1.2); v, f = leaf(L * g.uniform(.7, 1.25), L * .34 * g.uniform(.8, 1.2)); c, z = math.cos(r), math.sin(r); o = len(V); V += [(px + c * x - z * y, py + z * x + c * y, g.uniform(-.05, .05) + 0 * x) for x, y, _ in v]; F += [tuple(o + j for j in p) for p in f]
        if not V: continue
        o = K.mesh('leaves', V, F, b, par=m); O.append((m, g.uniform(0, 9), g.uniform(.5, 1.)))
        for v in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission'): setattr(o, v, False)
    def f(t, wind=1.):
        for m, p, k in O: m.rotation_euler = (0, 0, wind * k * (.035 * math.sin(.9 * t + p) + .018 * math.sin(2.3 * t + 2 * p))); m.delta_location = (wind * .012 * math.sin(.7 * t + 3 * p), wind * .009 * math.sin(1.1 * t + p), 0)
    return f
def sky(K, name, power=1., rot=0., seen=None):
    """a photographed sky as light; seen: colour the camera sees in its place"""
    w = K.D.worlds.new('sky'); K.b.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; e = n.new('ShaderNodeTexEnvironment'); e.image = K.D.images.load(os.path.join(HERE, '..', 'assets', 'skies', name + '.hdr'), check_existing=True); c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value = (0, 0, rot); l.new(c.outputs['Generated'], m.inputs[0]); l.new(m.outputs[0], e.inputs[0]); b = n['Background']; l.new(e.outputs[0], b.inputs[0]); b.inputs[1].default_value = power; return w
def fall(t, t0, h, g=9.81, e=.25, n=3):
    """height over its rest of something dropped from h at t0, with n small rebounds"""
    if t <= t0: return h
    x = t - t0; T = math.sqrt(2 * h / g)
    if x < T: return h - .5 * g * x * x
    x -= T; v = g * T * e
    for _ in range(n):
        d = 2 * v / g
        if x < d: return v * x - .5 * g * x * x
        x -= d; v *= e
    return 0.
def tip(n=400, a0=.10):
    """angle (from a0 to pi, as 0..1) of something that tips over from standing, over its own time 0..1"""
    th, w, L = a0, .25, [a0]; dt = .01
    while th < math.pi: w += math.sin(th) * dt; th += w * dt; L.append(th)
    L = (np.array(L) - a0) / (L[-1] - a0); return np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(L)), L)
def tube(K, P, r, m, par=None, seg=14, twist=0., lobes=0, name='tube', close=False):
    """a round thing along points; r a number or one for each point; lobes and twist make it a rope"""
    P = np.array(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; N = np.zeros_like(P); a = np.array([.13, .21, .97]); a = np.array([.97, .1, .1]) if abs(T[0] @ a) > .9 else a; N[0] = np.cross(T[0], a); N[0] /= np.linalg.norm(N[0])
    for i in range(1, len(P)): v = N[i - 1] - T[i] * (N[i - 1] @ T[i]); N[i] = v / (np.linalg.norm(v) + 1e-12)
    B = np.cross(T, N); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; an = np.linspace(0, 2 * math.pi, seg + 1)[:-1]; tw = an[None] + (s * twist)[:, None]; R = np.broadcast_to(np.asarray(r, float).reshape(-1, 1), (len(P), 1)) * (1 + (.14 * np.cos(lobes * an)[None] if lobes else 0))
    V = P[:, None] + R[..., None] * (N[:, None] * np.cos(tw)[..., None] + B[:, None] * np.sin(tw)[..., None]); F = [(i * seg + j, i * seg + (j + 1) % seg, i * seg + seg + (j + 1) % seg, i * seg + seg + j) for i in range(len(P) - 1) for j in range(seg)] + ([] if close else [tuple(range(seg))[::-1], tuple(range((len(P) - 1) * seg, len(P) * seg))])
    if K is None: return V.reshape(-1, 3)
    return K.mesh(name, V.reshape(-1, 3), F, m, par=par)
def hdr(name): return os.path.exists(os.path.join(HERE, '..', 'assets', 'skies', name + '.hdr'))
def words(here, **k):
    """changes to the time.js that when.film has just written: src = [from, to] in seconds, or any other key of LINE"""
    import json; p = os.path.join(here, 'time.js'); s = open(p, encoding='utf8').read(); i = s.index('{'); d = json.loads(s[i:s.rindex(';')])
    if 'src' in k: a, b = k.pop('src'); d['src'][:2] = [round(a, 2), round(b, 2)]
    d.update(k); open(p, 'w', encoding='utf8').write(s[:i] + json.dumps(d, ensure_ascii=False) + ';\n')
def hairs(K, name, P, D, L, R, col, mat, par=None, n=5, bend=.0, seed=1):
    """fur: one curve from every root P along D, length L, thickness R, colour col (N x 3, linear); bend: how much it hangs"""
    N = len(P); g = np.random.default_rng(seed); h = K.D.hair_curves.new(name); h.add_curves([n] * N); u = np.linspace(0, 1, n); side = np.cross(D, g.normal(size=(N, 3))); side /= np.linalg.norm(side, axis=1)[:, None] + 1e-9; k = g.uniform(-1, 1, N) * .35
    X = P[:, None] + (u[None, :, None] * D[:, None] + (u[None, :, None] ** 2) * side[:, None] * k[:, None, None]) * np.asarray(L).reshape(-1, 1, 1) + np.array([0, 0, -bend])[None, None] * (u[None, :, None] ** 2) * np.asarray(L).reshape(-1, 1, 1); h.attributes['position'].data.foreach_set('vector', X.astype(np.float32).reshape(-1))
    a = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.asarray(R).reshape(-1, 1) * np.ones((N, 1)) * (1 - .85 * u[None] ** 1.5)).astype(np.float32).reshape(-1)); c = h.attributes.new('hue', 'FLOAT_COLOR', 'CURVE'); c.data.foreach_set('color', np.c_[col, np.ones(N)].astype(np.float32).reshape(-1)); h.materials.append(mat); return K.add(name, h, par=par)
def hairmat(K, name='fur', rough=.55, trans=.35):
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; a = n.new('ShaderNodeAttribute'); a.attribute_name = 'hue'; l.new(a.outputs['Color'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .35; t = n.new('ShaderNodeBsdfTranslucent'); l.new(a.outputs['Color'], t.inputs[0]); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = trans; l.new(p.outputs[0], x.inputs[1]); l.new(t.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0]); return m
class Bee:
    """A bumblebee, ten times as large as life (20 cm): fur in bands, dark shining eyes, six jointed legs that stand on what is under them, four veined wings, a tongue. x is forward."""
    HIP = np.array([(.026, .030, -.030), (.000, .034, -.034), (-.026, .031, -.032)])
    def __init__(s, K, seed=2, fur=1.):
        s.K = K; g = np.random.default_rng(seed); s.e = K.empty('bee'); s.th = K.empty('thorax', (0, 0, 0), s.e); s.ab = K.empty('abdomen', (-.034, 0, .004), s.e); s.hd = K.empty('head', (.040, 0, -.008), s.e)
        bl = K.mat('chitin', '#0b0807', .28, Coat_Weight=.4, bump=(260, .3, .0006)); eye = K.mat('eye', '#120a06', .10, Coat_Weight=1., Coat_Roughness=.03, bump=(1500, .25, .0002)); fm = hairmat(K); Y, B, Wt = np.array(lin('#ffc02a')[:3]), np.array(lin('#17100b')[:3]), np.array(lin('#f2e7cf')[:3])
        def ell(par, c, r, name, m=bl, seg=40):
            u = np.linspace(0, math.pi, seg // 2); o = K.lathe(name, [(math.sin(x), -math.cos(x)) for x in u], m, seg, loc=c, rot=(0, math.pi / 2, 0), par=par); o.scale = (r[2], r[1], r[0]); return o
        def fz(par, c, r, N, L, f, hang, seed, keep=lambda n: n[:, 0] * 0 == 0):
            n = g.normal(size=(int(N * fur), 3)); n /= np.linalg.norm(n, axis=1)[:, None]; n = n[keep(n)]; p = n * r + c; d = n / r; d /= np.linalg.norm(d, axis=1)[:, None]; d = d + (-.55, 0, 0) + g.normal(0, .22, d.shape); d /= np.linalg.norm(d, axis=1)[:, None]; k = f(n)[:, None]; col = np.clip(k * Y + (1 - k) * B, 0, 1) if k.ndim == 2 else k; w = np.clip((-n[:, :1] - .70) / .06, 0, 1) * (hang > 1); col = col * (1 - w) + Wt * w; col *= g.uniform(.65, 1.2, (len(n), 1)); return hairs(K, 'fur', p, d, L * g.uniform(.6, 1.25, len(n)), .00042, col, fm, par, seed=seed, bend=.12)
        st = lambda a, b, c=.05: lambda n: np.clip((n[:, 0] - a) / c, 0, 1) * np.clip((b - n[:, 0]) / c, 0, 1)
        ell(s.th, (0, 0, 0), (.043, .043, .039), 'thorax'); fz(s.th, np.zeros(3), np.array([.042, .042, .038]), 15000, .019, st(.18, .98, .10), 1, 3)
        A = np.array([.070, .053, .050]); ell(s.ab, (-.058, 0, -.004), A * .98, 'abdomen'); fz(s.ab, np.array([-.058, 0, -.004]), A * .97, 21000, .015, st(.12, .52, .10), 2, 4)
        ell(s.hd, (.020, 0, -.006), (.021, .027, .031), 'head'); fz(s.hd, np.array([.020, 0, -.006]), np.array([.021, .027, .031]), 3600, .011, lambda n: .25 * (n[:, 2] > .55), 1, 5, lambda n: (n[:, 0] < .75) & (abs(n[:, 1]) < .80))
        for y in (-1, 1): o = ell(s.hd, (.022, .0225 * y, -.001), (.0125, .0085, .0215), 'eye', eye, 48); o.rotation_euler = (.25 * y, math.pi / 2, .30 * y)
        for x, y, z in ((.026, .0, .026), (.021, .008, .027), (.021, -.008, .027)): ell(s.hd, (x, y, z), (.0032, .0032, .0028), 'ocellus', eye, 24)
        s.legs = [K.mesh('leg', np.zeros((9 * 12, 3)) + np.arange(108)[:, None] * 1e-6, [(i * 9 + j, i * 9 + (j + 1) % 9, i * 9 + 9 + (j + 1) % 9, i * 9 + 9 + j) for i in range(11) for j in range(9)], bl) for _ in range(6)]; s.ant = [K.mesh('ant', np.zeros((9 * 14, 3)) + np.arange(126)[:, None] * 1e-6, [(i * 9 + j, i * 9 + (j + 1) % 9, i * 9 + 9 + (j + 1) % 9, i * 9 + 9 + j) for i in range(13) for j in range(9)], bl, par=s.hd) for _ in range(2)]
        s.tg = K.mesh('tongue', np.zeros((9 * 16, 3)) + np.arange(144)[:, None] * 1e-6, [(i * 9 + j, i * 9 + (j + 1) % 9, i * 9 + 9 + (j + 1) % 9, i * 9 + 9 + j) for i in range(15) for j in range(9)], K.mat('tongue', '#5a2412', .35, Coat_Weight=.5)); s.foot = None
        def wg(n, l, p):
            u = n.new('ShaderNodeUVMap'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(u.outputs[0], sp.inputs[0]); v = n.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (4.2, 3.2, 1); l.new(u.outputs[0], m.inputs[0]); l.new(m.outputs[0], v.inputs['Vector']); v.inputs['Scale'].default_value = 1.; k = ramp(n, l, v.outputs['Distance'], (0, 1.), (.045, .0)); a = n.new('ShaderNodeAttribute'); a.attribute_name = 'rim'; k = math_(n, l, 'MAXIMUM', k, a.outputs['Fac']); l.new(mixc(n, l, '#c9b48c', '#2a150a', k), p.inputs['Base Color']); q = n.new('ShaderNodeValue'); q.name = 'THIN'; q.outputs[0].default_value = 1.; l.new(math_(n, l, 'MULTIPLY', math_(n, l, 'ADD', .30, math_(n, l, 'MULTIPLY', k, .65)), q.outputs[0]), p.inputs['Alpha'])
        s.wm = K.mat('wing', '#c8b088', .16, tex=wg, Coat_Weight=.6, Thin_Film_Thickness=420., Thin_Film_IOR=1.5); s.wing = []
        for y in (-1, 1):
            for k, (l_, w_, x0) in enumerate(((.150, .046, .012), (.100, .034, -.008))):
                nu, nv = 30, 12; U, V_ = np.meshgrid(np.linspace(0, 1, nu), np.linspace(-1, 1, nv), indexing='ij'); hw = w_ / 2 * (np.sin(math.pi * np.clip(U * .93 + .035, 0, 1) ** .72) ** .62); P = np.stack([-U * l_, y * (hw * V_ + .28 * w_ * U), .004 * np.sin(9 * U + 3 * V_) * U * (1 - .4 * U) + .0012 * np.sin(31 * U + 9 * V_)], -1); o = K.mesh('wing', P.reshape(-1, 3), [(i * nv + j, i * nv + j + 1, i * nv + nv + j + 1, i * nv + nv + j) for i in range(nu - 1) for j in range(nv - 1)], s.wm, par=s.th); o.location = (x0, .020 * y, .050 - .004 * k); uv(o, lambda c, U=U, V_=V_: np.stack([U.reshape(-1), V_.reshape(-1) * .5 + .5 + k], -1)); a = o.data.attributes.new('rim', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.clip((V_ * 1. - .86) / .1, 0, 1) if y > 0 else np.clip((-V_ - .86) / .1, 0, 1)).astype(np.float32).reshape(-1)); s.wing.append((o, y, k))
        s.gh = []; gm = s.wm.copy(); gm.node_tree.nodes['THIN'].outputs[0].default_value = .30  # beating wings: the same wings again in every place of the stroke, thin as breath
        for o, y, k in list(s.wing):
            for q in np.linspace(-.75, .95, 7): c = K.add('beat', o.data.copy(), par=s.th); c.data.materials.clear(); c.data.materials.append(gm); c.location = o.location; c.rotation_euler = (y * q, .10, -y * (1.15 - .25 * k)); c.hide_render = True; c.visible_shadow = False; s.gh.append(c)
    def pose(s, at, yaw, pitch=0., lift=1., feet=None, look=(0., 0.), ant=(0., 0.), pump=0., tongue=None, spread=0., beat=None, t=0.):
        """at: middle of the thorax; feet: six points in the world (left front, middle, back, then right); look: head pitch, yaw; ant: how high the feelers stand (0 limp, 1 up); tongue: a point in the world it reaches, or None; beat: angle of the wings while they fly"""
        import mathutils as mu
        s.e.location = at; s.e.rotation_euler = (0, -pitch, yaw); s.ab.rotation_euler = (0, .16 + .05 * pump, 0); s.ab.scale = (1 + .035 * pump, 1 - .02 * pump, 1 - .02 * pump); s.hd.rotation_euler = (0, look[0], look[1]); M = mu.Matrix.Translation(at) @ mu.Euler((0, -pitch, yaw)).to_matrix().to_4x4(); Mi = M.inverted()
        for i in range(6):
            y = 1 if i < 3 else -1; h = s.HIP[i % 3] * (1, y, 1); A = np.array(M @ mu.Vector(h)); F = np.array(feet[i], float); d = F - A; r = np.linalg.norm(d); l1, l2 = (.052, .060) if i % 3 < 2 else (.062, .078); r2 = min(r, (l1 + l2) * .985); a = math.acos(max(-1, min(1, (l1 * l1 + r2 * r2 - l2 * l2) / (2 * l1 * r2)))); u = d / r; up = np.array([0, 0, 1.]) - u * u[2]; up /= np.linalg.norm(up) + 1e-9; k = A + l1 * (math.cos(a) * u + math.sin(a) * up); T = F + np.array([*(d[:2] / (np.hypot(*d[:2]) + 1e-9) * .016), -.001]); C = k + (F - k) * .55
            P = np.array([A, A * .7 + k * .3 + up * .002, A * .3 + k * .7 + up * .003, k, k * .8 + C * .2, C, C * .5 + F * .5, F * .85 + C * .15, F, F * .6 + T * .4 + (0, 0, .001), F * .25 + T * .75, T]); R = np.array([.0062, .0075, .0066, .0046, .0050, .0062 if i % 3 == 2 else .0048, .0046, .0030, .0026, .0022, .0020, .0012]); setv(s.legs[i].data, tube(None, P, R, None, seg=9))
        for i, y in enumerate((1, -1)):
            b = np.array([.038, .009 * y, .006]); q = b + (.012, .016 * y, .022 * (ant[0] if i == 0 else ant[1]) + .004); an = (ant[0] if i == 0 else ant[1]); e = q + (.040, .012 * y, -.030 + .040 * an); P = np.array([b + (q - b) * k for k in np.linspace(0, 1, 6)] + [q + (e - q) * k + (0, 0, .006 * math.sin(math.pi * k)) for k in np.linspace(.12, 1, 8)]); setv(s.ant[i].data, tube(None, P, np.r_[np.full(6, .0016), np.linspace(.0021, .0025, 7), .0014], None, seg=9))
        s.tg.hide_render = tongue is None
        if tongue is not None: H_ = M @ mu.Matrix.Translation((.040, 0, -.008)) @ mu.Euler((0, look[0], look[1])).to_matrix().to_4x4(); a = np.array(H_ @ mu.Vector((.030, 0, -.030))); a0 = np.array(H_ @ mu.Vector((.022, 0, -.022))); z = np.array(tongue, float); u = np.linspace(0, 1, 14)[:, None]; c = np.array([a[0] * .45 + z[0] * .55, a[1] * .45 + z[1] * .55, max(a[2], z[2]) + .004]); P = (1 - u) ** 2 * a + 2 * u * (1 - u) * c + u * u * z; P = np.vstack([a0, P, z + (0, 0, -.004)]); setv(s.tg.data, tube(None, P, np.r_[.0055, np.linspace(.0050, .0018, 14), .0010], None, seg=9))
        for o, y, k in s.wing:
            o.hide_render = beat is not None
            if beat is None: o.rotation_euler = (y * (-.16 - .05 * k), .10 + .05 * k - .02 * math.sin(t * 40) * spread, y * (.10 + .16 * k + .75 * spread))
        for c in s.gh: c.hide_render = beat is None
def bayx(K, x, y, z, *a, **k):
    """table.bay, but in a wall that stands to the left of the table (its opening looks along +x); y, z: from, to"""
    old = set(K.D.objects); m = bay(K, 0, y, z, *a, **k); e = K.empty('bayx', (x, 0, 0)); e.rotation_euler = (0, 0, math.pi / 2)
    for o in [o for o in K.D.objects if o not in old and o is not e]: o.parent = e
    return m
def spot(K, loc, to, power, col, size=.9, blend=.5, r=.003, par=None):
    L = K.D.lights.new('sp', 'SPOT'); L.energy = power; L.color = lin(col)[:3]; L.spot_size = size; L.spot_blend = blend; L.shadow_soft_size = r; o = K.add('spot', L, loc=loc, par=par); o.rotation_euler = (mathutils.Vector(to) - mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
class Bus:
    """A tin toy bus, number 7, 12 cm long, a spring inside and a key at its side. It drives towards -y."""
    def __init__(s, K, art):
        s.e = K.empty('bus'); s.body = K.empty('busbody', (0, 0, 0), s.e); q = s.body; w, L, h, z0 = .046, .120, .043, .0125; top = z0 + h
        def tin(n, l, p): c = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], sp.inputs[0]); k = ramp(n, l, math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', sp.outputs[2], 10.), .5), (.545, 0.), (.55, 1.)); wr = ramp(n, l, noi(n, l, 90, 8, .7), (.62, 0.), (.66, 1.)); l.new(mixc(n, l, mixc(n, l, '#b81a14', '#ecd9ab', k), '#6e6257', wr), p.inputs['Base Color']); l.new(math_(n, l, 'MULTIPLY', wr, .8), p.inputs['Metallic'])
        def pr(warm):
            def f(n, l, p): u = n.new('ShaderNodeUVMap'); im = pic(n, l, K, art, 'Cubic', vec=u.outputs[0]); wr = ramp(n, l, noi(n, l, 70, 9, .72), (.615, 0.), (.65, 1.)); wr = math_(n, l, 'MULTIPLY', wr, im.outputs[1]); l.new(mixc(n, l, '#0b0d10', mixc(n, l, im.outputs[0], '#7d7266', wr), im.outputs[1]), p.inputs['Base Color']); l.new(math_(n, l, 'MULTIPLY', wr, .8), p.inputs['Metallic']); l.new(mixc(n, l, '#ffb45c', '#000000', im.outputs[1]), p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = warm; l.new(ramp(n, l, im.outputs[1], (0, .06), (1, .30)), p.inputs['Roughness'])
            return f
        side, end = K.mat('tinside', '#ffffff', .3, tex=pr(1.1), Coat_Weight=.6, Coat_Roughness=.08), K.mat('tinend', '#ffffff', .3, tex=pr(1.5), Coat_Weight=.6, Coat_Roughness=.08); b = K.box('body', (w, L, h), K.mat('tin', '#b81a14', .3, tex=tin, Coat_Weight=.6, Coat_Roughness=.1), .0055, loc=(0, 0, z0 + h / 2), par=q); b.modifiers[0].segments = 5; chrome = K.mat('chrome', '#cfcac0', .16, 1., bump=(200, .2, .0003)); black = K.mat('rubber', '#15130f', .75, bump=(200, .3, .0004)); s.lampm = K.mat('lamp', '#ffd9a0', .3, emit=16.)
        def panel(P, U, m): o = K.mesh('print', P, [(0, 1, 2, 3)], m, False, par=q); L_ = o.data.uv_layers.new(name='uv'); L_.data.foreach_set('uv', np.array(U, np.float32).reshape(-1))
        ya, yb, za, zb = -L / 2 + .005, L / 2 - .005, z0 + .0045, top - .0045; V = lambda y, z: ((y + L / 2) / L, 1 - (500 * (1 - (z - z0) / h)) / 1700)
        for x in (1, -1): P = [(x * (w / 2 + .0003), y, z) for y, z in ((ya, za), (yb, za), (yb, zb), (ya, zb))]; panel(P if x > 0 else P[::-1], [V(y, z) for _, y, z in (P if x > 0 else P[::-1])], side)
        xe = w / 2 - .005; f = lambda x, z, o: ((o + 575 * (x + w / 2) / w) / 1500, 1 - (540 + 540 * (1 - (z - z0) / h)) / 1700); P = [(-xe, za), (xe, za), (xe, zb), (-xe, zb)]; panel([(x, -L / 2 - .0003, z) for x, z in P], [f(x, z, 0) for x, z in P], end); P2 = [(-x, z) for x, z in P]; panel([(x, L / 2 + .0003, z) for x, z in P2], [f(-x, z, 700) for x, z in P2], end)
        K.box('ridge', (w - .014, L - .018, .003), K.D.materials['tin'], .0014, loc=(0, 0, top + .001), par=q); K.box('signbox', (.036, .007, .0115), black, .0012, loc=(0, -L / 2 + .012, top + .0068), par=q)
        sg = K.mat('sign', '#0c0d0b', .4, tex=lambda n, l, p: (lambda im: (l.new(im.outputs[0], p.inputs['Emission Color']), setattr(p.inputs['Emission Strength'], 'default_value', 1.7)))(pic(n, l, K, art, 'Cubic', vec=n.new('ShaderNodeUVMap').outputs[0]))); y = -L / 2 + .0083; P = [(-.0165, top + .0023), (.0165, top + .0023), (.0165, top + .0113), (-.0165, top + .0113)]; o = K.mesh('signp', [(x, y, z) for x, z in P], [(0, 1, 2, 3)], sg, False, par=q); o.data.uv_layers.new(name='uv').data.foreach_set('uv', np.array([(20 / 1500, 1 - 1405 / 1700), (1080 / 1500, 1 - 1405 / 1700), (1080 / 1500, 1 - 1125 / 1700), (20 / 1500, 1 - 1125 / 1700)], np.float32).reshape(-1))
        for sy in (-1, 1): K.box('bumper', (w + .003, .004, .0042), chrome, .0016, loc=(0, sy * (L / 2 + .0022), z0 + .0035), par=q)
        for x in (-.0155, .0155): K.lathe('ring', [(.0050, 0), (.0056, .0008), (.0056, .0022), (.0046, .0026)], chrome, 40, loc=(x, -L / 2, z0 + .0125), rot=(math.pi / 2, 0, 0), par=q); K.lathe('lampg', [(0, .0032), (.0026, .0028), (.0046, .0016)], s.lampm, 32, loc=(x, -L / 2, z0 + .0125), rot=(math.pi / 2, 0, 0), par=q); K.lathe('tail', [(0, .0016), (.0016, .0012), (.0022, 0)], K.mat('tail', '#d01208', .3, emit=2.2) if 'tail' not in K.D.materials else K.D.materials['tail'], 24, loc=(x * 1.12, L / 2 + .0003, z0 + .010), rot=(-math.pi / 2, 0, 0), par=q)
        s.spots = [spot(K, (x, -L / 2 - .004, z0 + .0125), (x * 1.6, -L / 2 - .30, -.012), .30, '#ffc67a', 1.0, .7, .003, q) for x in (-.0155, .0155)]; s.wh = []; s.r = .0128
        for y in (-.036, .037):
            for x in (-1, 1):
                e = K.empty('wheel', (x * .0205, y, s.r), s.e); s.wh.append(e); o = K.lathe('tyre', [(.0070, -.0042), (.0112, -.0042), (.0128, -.0030), (.0128, .0030), (.0112, .0042), (.0070, .0042)], black, 56, rot=(0, math.pi / 2, 0), par=e); K.lathe('hub', [(0, .0052), (.0020, .0050), (.0028, .0036), (.0060, .0030), (.0074, .0040), (.0074, .001)], chrome, 48, rot=(0, x * math.pi / 2, 0), par=e)
                for k in range(5): a = k * 1.2566; K.lathe('bolt', [(0, .0012), (.0008, .0010), (.0009, 0)], black, 12, loc=(x * .0034, .0046 * math.cos(a), .0046 * math.sin(a)), rot=(0, x * math.pi / 2, 0), par=e)
        s.key = K.empty('key', (w / 2, .046, z0 + .013), q); K.lathe('shaft', [(0, 0), (.0016, 0), (.0016, .013), (0, .013)], chrome, 20, rot=(0, math.pi / 2, 0), par=s.key)
        for k in (-1, 1): u = np.linspace(0, 2 * math.pi, 40); tube(K, np.stack([.0150 + .0030 * np.sin(u / 2) ** 2 * 0 + .0055 * np.cos(u), 0 * u, k * .0062 + .0058 * np.sin(u)], -1), .0013, chrome, s.key, 10, close=True)
    def drive(s, at, yaw, dist, hop=(0., 0.), pitch=0., key=0.):
        s.e.location = at; s.e.rotation_euler = (pitch, 0, yaw); s.body.location = (0, 0, hop[0]); s.body.rotation_euler = (hop[1], hop[1] * .3, 0); s.key.rotation_euler = (key, 0, 0)
        for e in s.wh: e.rotation_euler = (dist / s.r, 0, 0)
def enamel(K, name, col, rimcol, z=(0, .08), chips=.60):
    """enamelled iron: glossy, chipped at the rim and the foot, where the dark iron shows"""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); u = math_(n, l, 'DIVIDE', math_(n, l, 'SUBTRACT', s.outputs[2], z[0]), z[1] - z[0]); ed = math_(n, l, 'POWER', math_(n, l, 'MULTIPLY', math_(n, l, 'ABSOLUTE', math_(n, l, 'SUBTRACT', u, .5)), 2.), 9.); k = math_(n, l, 'ADD', noi(n, l, 85, 4, .55), math_(n, l, 'MULTIPLY', ed, .13)); hole = ramp(n, l, k, (chips + .062, 0.), (chips + .070, 1.)); ring = ramp(n, l, k, (chips + .036, 0.), (chips + .060, 1.)); rim = ramp(n, l, u, (.955, 0.), (.965, 1.))
        b = mixc(n, l, col, rimcol, rim); b = mixc(n, l, b, '#e9e2d0', math_(n, l, 'MULTIPLY', ring, .5)); l.new(mixc(n, l, mixc(n, l, b, '#a89a80', ramp(n, l, noi(n, l, 26, 7, .65), (.5, 0.), (.9, .5)), 'MULTIPLY'), '#1d1613', hole), p.inputs['Base Color']); l.new(math_(n, l, 'ADD', .12, math_(n, l, 'MULTIPLY', hole, .6)), p.inputs['Roughness']); bump(n, l, p, math_(n, l, 'SUBTRACT', math_(n, l, 'MULTIPLY', noi(n, l, 30, 2), .3), hole), .5, .0006)
    return K.mat(name, col, .14, tex=f, Coat_Weight=.5, Coat_Roughness=.04)
def mug(K, r, h, m, inner, par=None):
    """an enamel mug; its handle points along +x"""
    e = K.empty('mug', par=par); K.lathe('cup', [(0, .0018), (r * .80, .0018), (r * .84, .0004), (r * .93, .0012), (r * .97, .005), (r, .012), (r, h - .004), (r * 1.018, h - .0016), (r * 1.022, h), (r * 1.01, h + .0012), (r * .985, h), (r * .980, h - .004)], m, 120, par=e); K.lathe('in', [(r * .980, h - .004), (r * .975, .012), (r * .90, .0045), (0, .004)], inner, 120, par=e)
    u = np.linspace(0, 1, 34); a = np.pi * u; P = np.stack([r * .985 + (.030 + .004 * np.sin(2 * a)) * np.sin(a) ** .75, 0 * u, h * .86 - (h * .62) * u - .002 * np.sin(2 * a)], -1); o = tube(K, P, .0052 * r / .042, m, e, 16, name='handle'); o.scale = (1, 1.35, 1); return e
def attrs(o, **k):
    """numbers on the points of a mesh, for its material"""
    for a, v in k.items(): q = o.data.attributes.get(a) or o.data.attributes.new(a, 'FLOAT', 'POINT'); q.data.foreach_set('value', np.asarray(v, np.float32).reshape(-1))
def att(n, name): a = n.new('ShaderNodeAttribute'); a.attribute_name = name; return a.outputs['Fac']
def steam(K, src, glow=.05, seed=0.):
    """the steam over something hot: like Smoke, but it never began and never stops. Returns fn(t)"""
    s = Smoke(K, src, 0., 1e9, glow)
    def f(t, k=1.): s.t0 = t - 4.6; s.o.hide_render = k < .02; s.draw(t); s.o.scale = (1, 1, 1)
    return f
def handprint(X, Y, at, rot, left=False, size=1.):
    """the print of a flat hand, fingers along +y of its own frame, seen from above: (how deep it is pressed 0..1, the rim pushed up around it 0..1). A right hand on the ground has its thumb to the left"""
    c, s = math.cos(rot), math.sin(rot); u, v = ((X - at[0]) * c + (Y - at[1]) * s) / size, (-(X - at[0]) * s + (Y - at[1]) * c) / size; u = u if left else -u  # below: thumb at +u
    def cap(a, b, r0, r1): a, b = np.array(a), np.array(b); d = b - a; k = np.clip(((u - a[0]) * d[0] + (v - a[1]) * d[1]) / (d @ d), 0, 1); return np.hypot(u - a[0] - k * d[0], v - a[1] - k * d[1]) - (r0 + (r1 - r0) * k)
    parts = [cap((-.024, .030), (-.028, .088), .0096, .0080), cap((-.006, .034), (-.006, .101), .0102, .0085), cap((.013, .034), (.016, .097), .0102, .0084), cap((.031, .026), (.040, .078), .0092, .0072) if False else cap((-.040, .020), (-.050, .066), .0086, .0070), cap((.026, -.030), (.058, .018), .0135, .0095)]; palm = np.minimum(np.minimum(cap((-.028, .012), (.014, .016), .0190, .0190), cap((-.022, -.036), (.014, -.036), .0215, .0225)), cap((-.026, -.012), (.012, -.010), .0190, .0200)); d = palm
    for p in parts: k = .0032; h = np.clip(.5 + .5 * (d - p) / k, 0, 1); d = d * (1 - h) + p * h - k * h * (1 - h)
    d = d * size; hollow = .28 * np.exp(-(((u + .006) / .017) ** 2 + ((v + .010) / .020) ** 2)); return np.clip(-d / .0065, 0, 1) ** .7 * (1 - hollow), np.exp(-((d - .0035) / .0035) ** 2)
def palmling(K, seed=1, n=7, h=.30, name='palm'):
    """a young date palm: a fibrous foot, stiff feathered leaves that arch out; returns (root empty, [empties of the leaves])"""
    g = np.random.default_rng(seed); e = K.empty(name)
    def gr(n_, l, p): a = noi(n_, l, 1., 5, .6, stretch=(30, 30, 30)); l.new(mixc(n_, l, '#7fae3a', '#3f7a2a', a), p.inputs['Base Color'])
    m = K.mat('leafg', '#5d9434', .42, tex=gr, Coat_Weight=.15); t = m.node_tree; b = t.nodes['Principled BSDF']; tr = t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = lin('#9ad13a'); x = t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = .38; t.links.new(b.outputs[0], x.inputs[1]); t.links.new(tr.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], t.nodes['Material Output'].inputs[0]); fb = K.mat('fibre', '#6b4a2c', .95, bump=(260, .9, .002)); st = K.mat('rachis', '#a8b04a', .5)
    z = np.linspace(0, 1, 18); K.lathe('foot', [(0, -.03)] + [((.022 + .006 * math.sin(9 * q)) * (1 - q ** 2.2 * .55), -.03 + .085 * q) for q in z] + [(0, .055)], fb, 40, par=e); L = []
    for i in range(16): a = g.uniform(0, 6.3); q = np.linspace(0, 1, 8); z0 = g.uniform(.0, .045); tube(K, np.stack([(.020 + .010 * q) * math.cos(a), (.020 + .010 * q) * math.sin(a), z0 + (.040 + g.uniform(-.02, .02)) * q], -1), .0016 * (1 - .8 * q), fb, e, 5)
    for i in range(n):
        a = i * 2.4 + g.uniform(-.2, .2); up = 1.42 - .13 * i + g.uniform(-.04, .04); ln = h * g.uniform(.85, 1.1) * (1 - .04 * (i % 3)); f = K.empty('frond', (0, 0, .040), e); f.rotation_euler = (0, 0, a); u = np.linspace(0, 1, 26); th = up - (.55 + .10 * i) * u ** 1.6; P = np.cumsum(np.c_[np.cos(th), 0 * th, np.sin(th)] * ln / 25, axis=0); P[:, 0] += .008; tube(K, P, .0030 * (1 - .8 * u), st, f, 7); V, F = [], []
        for k in range(4, 26):
            q = k / 25; T = np.array([math.cos(th[k]), 0, math.sin(th[k])]); U = np.array([-math.sin(th[k]), 0, math.cos(th[k])])
            for s in (-1, 1):
                l_ = ln * .30 * math.sin(math.pi * min(1, .22 + .80 * q)) ** .7 * g.uniform(.85, 1.1); d = T * (.62 + .25 * q) + np.array([0, s, 0]) * .78 + U * .30; d /= np.linalg.norm(d); w = np.cross(d, U); w /= np.linalg.norm(w); w0 = .0042; o = len(V); sag = np.array([0, 0, -.10 * l_])
                for v_, wd in ((0, .5), (.35, 1.), (.7, .75), (1, .05)): c = P[k] + d * l_ * v_ + sag * v_ ** 2; V += [c + w * w0 * wd, c - U * w0 * .35 * wd, c - w * w0 * wd]
                F += [(o + 3 * r + j, o + 3 * r + j + 1, o + 3 * r + j + 4, o + 3 * r + j + 3) for r in range(3) for j in range(2)]
        K.mesh('pinna', V, F, m, par=f); L.append(f)
    return e, L
def rough(K, name, size, m, seed=1, n=34, amp=.0014, chip=.006, corner=.004, **kw):
    """a cast or fired block: soft uneven faces, worn corners, a chip here and there; stands on z = 0 of its own frame"""
    V, F = [], []; k = np.linspace(-1, 1, n); u, v = np.meshgrid(k, k); s = np.array(size) / 2
    for ax in range(3):
        for sg in (-1, 1):
            p = np.zeros((n, n, 3)); p[..., ax] = sg; p[..., (ax + 1) % 3] = u * sg; p[..., (ax + 2) % 3] = v; q = p * s; i = np.clip(q, -(s - corner), s - corner); d = q - i; L = np.linalg.norm(d, axis=-1)[..., None]; q = i + d / np.maximum(L, 1e-9) * np.minimum(L, corner); q0 = q * 38 + seed * 5.1 + 60; w = noise(q0[..., 0] + q0[..., 2] * .7, q0[..., 1] + q0[..., 2] * .9, seed, 5) - .5; e = np.sort(np.abs(p), -1)[..., 1]; c = np.clip((noise(q0[..., 0] * .55 + q0[..., 2] * .4, q0[..., 1] * .55 + q0[..., 2] * .5, seed + 7, 3) - .60) / .12, 0, 1) * np.clip((e - .72) / .28, 0, 1); nn = p / np.linalg.norm(p, axis=-1)[..., None]; q = q + nn * (w * amp * 2 - c * chip)[..., None] + (0, 0, s[2]); b = len(V); V += list(q.reshape(-1, 3)); F += [(b + i_ * n + j, b + i_ * n + j + 1, b + i_ * n + n + j + 1, b + i_ * n + n + j) for i_ in range(n - 1) for j in range(n - 1)]
    o = K.mesh(name, V, F, m, **kw); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0004); b.to_mesh(o.data); b.free(); o.data.shade_smooth(); return o
class Scorpion:
    """A dark burrowing scorpion, twice as large as life. x is forward: pincers, eight legs with planted feet, plates on its back, five knotted joints of tail and the sting. Everything is laid anew in every frame."""
    SEG = np.array([.017, .019, .021, .024, .030]); HOOD = dict(rest=(176, 168, 150, 118, 78, 20), high=(148, 116, 82, 48, 14, -30), hit=(128, 84, 44, 14, -2, -22))
    def __init__(s, K, seed=3):
        s.K = K; s.e = K.empty('scorpion'); g = np.random.default_rng(seed)
        def sh(a, b, c, rough):
            def f(n, l, p): q = noi(n, l, 120, 6, .65); l.new(mixc(n, l, mixc(n, l, a, b, ramp(n, l, q, (.35, 0.), (.7, 1.))), '#a58a66', ramp(n, l, noi(n, l, 60, 9, .74), (.60, 0.), (.72, .55))), p.inputs['Base Color']); l.new(ramp(n, l, q, (.3, rough), (.7, rough + .16)), p.inputs['Roughness']); v = n.new('ShaderNodeTexVoronoi'); t = n.new('ShaderNodeTexCoord'); l.new(t.outputs['Object'], v.inputs['Vector']); v.inputs['Scale'].default_value = 780; bump(n, l, p, math_(n, l, 'SUBTRACT', math_(n, l, 'MULTIPLY', q, .8), v.outputs[0]), .55, c)
            return f
        s.sh = K.mat('shell', '#1c0e07', .22, tex=sh('#150a06', '#33190b', .0008, .20), Coat_Weight=.5, Coat_Roughness=.12); s.am = K.mat('amber', '#6a3210', .25, tex=sh('#4a210b', '#7d3f14', .0005, .22), Subsurface_Weight=.15, Subsurface_Radius=(.004, .0015, .0005), Subsurface_Scale=.6, Coat_Weight=.4, Coat_Roughness=.12); eye = K.mat('beads', '#050403', .04, Coat_Weight=1.)
        n, A = 230, 84; x = np.linspace(.046, -.060, n); a = np.linspace(0, 2 * math.pi, A + 1); w = np.interp(x, [-.060, -.056, -.045, -.020, .004, .008, .030, .042, .046], [.004, .0125, .0190, .0250, .0245, .0236, .0205, .0165, .004]); up = np.interp(x, [-.060, -.056, -.040, -.010, .004, .010, .030, .043, .046], [.003, .0085, .0125, .0145, .0135, .0135, .0125, .0095, .003]); edge = np.array([.0065, -.0010, -.0088, -.0170, -.0255, -.0345, -.0440, -.0600]); i = np.clip(np.searchsorted(-edge, -x) - 1, -1, 6); k = np.where(i >= 0, (edge[np.maximum(i, 0)] - x) / (edge[np.maximum(i, 0)] - edge[np.minimum(np.maximum(i, 0) + 1, 7)]), 0); saw = np.where(i >= 0, -.05 + .10 * np.clip(k, 0, 1) ** .6 - .10 * np.clip((k - .93) / .07, 0, 1), 0)
        c, z = np.cos(a), np.sin(a); Y = w[:, None] * (1 + saw)[:, None] * np.sign(c) * np.abs(c) ** .85; Z = np.where(z > 0, up[:, None] * (1 + 1.6 * saw)[:, None] * np.abs(z) ** .9, -.0075 * np.abs(z) ** .7 * (w / .025)[:, None]); Z = Z + .0009 * np.exp(-(Y / .0016) ** 2) * (z > 0) * (x < .004)[:, None] - .0012 * np.exp(-(Y / .0014) ** 2) * (z > 0) * (x > .010)[:, None] - .0010 * np.exp(-((np.abs(Y) - .011 + .1 * (x[:, None] - .02)) / .0016) ** 2) * (z > 0) * (x > .010)[:, None]; K.grid('body', np.repeat(x[:, None], A + 1, 1), Y, Z, s.sh, par=s.e)
        u = np.linspace(0, math.pi, 20)
        for y in (-.0026, .0026): K.lathe('eye', [(.0018 * math.sin(q), -.0018 * math.cos(q)) for q in u], eye, 24, loc=(.026, y, .0128), par=s.e)
        for y in (-1, 1):
            for j in range(3): K.lathe('eye', [(.0010 * math.sin(q), -.0010 * math.cos(q)) for q in u], eye, 16, loc=(.0425 - .002 * j, y * (.0135 + .0012 * j), .0058), par=s.e)
            tube(K, np.array([(.040, .0042 * y, .001), (.047, .0052 * y, .0015), (.053, .0046 * y, -.001), (.057, .0026 * y, -.004)]), [.0042, .0046, .0032, .0006], s.am, s.e, 16, name='jaw')
        s.tail = K.mesh('tail', np.arange(75 * 18 * 3).reshape(-1, 3) * 1e-7, [(i * 18 + j, i * 18 + (j + 1) % 18, i * 18 + 18 + (j + 1) % 18, i * 18 + 18 + j) for i in range(74) for j in range(18)], s.sh, par=s.e); s.sting = K.mesh('sting', np.arange(26 * 18 * 3).reshape(-1, 3) * 1e-7, [(i * 18 + j, i * 18 + (j + 1) % 18, i * 18 + 18 + (j + 1) % 18, i * 18 + 18 + j) for i in range(25) for j in range(18)], s.am, par=s.e)
        s.legs = [K.mesh('leg', np.arange(15 * 10 * 3).reshape(-1, 3) * 1e-7, [(i * 10 + j, i * 10 + (j + 1) % 10, i * 10 + 10 + (j + 1) % 10, i * 10 + 10 + j) for i in range(14) for j in range(10)], s.am, par=s.e) for _ in range(8)]; s.arm = [K.mesh('arm', np.arange(17 * 16 * 3).reshape(-1, 3) * 1e-7, [(i * 16 + j, i * 16 + (j + 1) % 16, i * 16 + 16 + (j + 1) % 16, i * 16 + 16 + j) for i in range(16) for j in range(16)], s.sh, par=s.e) for _ in range(2)]; s.hand, s.fin = [], []
        for y in (1, -1):
            h = K.empty('hand', par=s.e); v = np.linspace(0, 1, 30); r = np.interp(v, [0, .08, .3, .6, .85, 1], [.004, .0085, .0128, .0132, .0100, .0055]); an = np.linspace(0, 2 * math.pi, 41); lp = 1 + .05 * np.cos(6 * an); X = np.repeat(v[:, None], 41, 1) * .036; K.grid('palm', X, r[:, None] * np.cos(an) * lp + y * .0015 * np.sin(3 * X / .036), .70 * r[:, None] * np.sin(an) * lp, s.sh, par=h)
            q = np.linspace(0, 1, 22)[:, None]; F1 = np.array([.031, .0062 * y, 0]) + q * np.array([.034, 0, 0]) + np.array([0, -y, 0]) * (.0085 * q ** 2.2 - .0030 * np.sin(math.pi * q)); tube(K, F1, np.interp(q[:, 0], [0, .2, .8, 1], [.0060, .0046, .0024, .0005]), s.sh, h, 16, name='finger'); m = K.empty('mov', (.031, -.0052 * y, 0), h); F2 = q * np.array([.033, 0, 0]) + np.array([0, y, 0]) * (.0070 * q ** 2.4 - .0036 * np.sin(math.pi * q)); tube(K, F2, np.interp(q[:, 0], [0, .2, .8, 1], [.0050, .0040, .0022, .0005]), s.sh, m, 16, name='finger'); tt = np.random.default_rng(5)
            for j in range(7): K.lathe('tooth', [(0, .0010), (.0008, .0004), (.0010, 0)], s.am, 10, loc=tuple(F2[4 + 2 * j] + (0, -y * .0030 * (1 - j * .06), 0)), rot=(y * math.pi / 2, 0, 0), par=m)
            s.hand.append(h); s.fin.append((m, y))
    def pose(s, at, yaw, tail=(('rest', 1.),), wide=1., open=(.3, .3), reach=0., gone=0., t=0., sway=0.):
        """at: middle of the body; tail: names of HOOD with their shares; wide 0..1: arms and legs folded or spread; reach: how far the pincers go forward; gone: way walked, for the feet"""
        s.e.location = at; s.e.rotation_euler = (0, 0, yaw); an = np.radians(sum(np.array(s.HOOD[k], float) * w for k, w in tail)); P, R = [], []; p = np.array([-.056, 0, .0045])
        for i, L in enumerate(s.SEG): d = np.array([math.cos(an[i]), sway * (i + 1) * .05, math.sin(an[i])]); f = np.linspace(0, 1, 15); P += [p + d * L * x for x in f]; R += list((.0108 - .0007 * i) * np.interp(f, [0, .05, .18, .55, .85, .95, 1], [.52, .74, .92, .90, 1.02, .86, .52])); p = p + d * L
        N = np.array(P); N[1:-1] = .25 * N[:-2] + .5 * N[1:-1] + .25 * N[2:]; setv(s.tail.data, tube(None, N, np.array(R), None, seg=18, lobes=4)); a = an[5]; d, n = np.array([math.cos(a), sway * .3, math.sin(a)]), np.array([math.sin(a), 0, -math.cos(a)]); f = np.linspace(0, 1, 26); B = p + d * (f * .036)[:, None] + n * (.0030 * np.sin(math.pi * np.clip(f / .6, 0, 1)) + .017 * np.clip((f - .5) / .5, 0, 1) ** 2)[:, None]; s.point = B[-1]; setv(s.sting.data, tube(None, B, np.interp(f, [0, .06, .2, .4, .52, .62, .8, 1], [.0045, .0078, .0108, .0098, .0062, .0036, .0020, .0002]), None, seg=18))
        for i in range(8):
            y = 1 if i < 4 else -1; j = i % 4; h = np.array([.024 - .0125 * j, .0175 * y, -.002]); F = np.array([(.052, .058), (.022, .074), (-.016, .078), (-.060, .070)][j]); ph = (gone / .030 + [.0, .5, .12, .62][j] + (.5 if y < 0 else 0)) % 1; st, li = (.021 * (.5 - ph / .7), 0.) if ph < .7 else (.021 * (-.5 + (ph - .7) / .3), .008 * math.sin(math.pi * (ph - .7) / .3)); f = np.array([F[0] + st, y * F[1] * (.52 + .48 * wide), -at[2] + .0015 + li]); u = f - h; k = h + u * .42 + (0, 0, .026 - .004 * j); m = h + u * .78 + (0, 0, .010); Q = np.array([h, h * .8 + k * .2, h * .4 + k * .6, k * .9 + h * .1, k, k * .9 + m * .1, k * .5 + m * .5, m * .9 + k * .1, m, m * .85 + f * .15, m * .5 + f * .5, m * .15 + f * .85, f, f + u / np.linalg.norm(u) * .003, f + u / np.linalg.norm(u) * .006 - (0, 0, .001)]); setv(s.legs[i].data, tube(None, Q, np.array([.0036, .0050, .0058, .0050, .0036, .0044, .0043, .0036, .0026, .0033, .0030, .0024, .0018, .0014, .0004]), None, seg=10))
        for i, y in enumerate((1, -1)):
            w = np.array([.088 + reach, y * mix(.017, .040, wide), .0050 + .002 * math.sin(1.3 * t + i)]); a = np.array([.034, .0150 * y, .0]); e = np.array([.050 + .3 * reach, y * mix(.029, .052, wide), .011]); e2 = np.array([.076 + .7 * reach, y * mix(.030, .054, wide), .010]); Q = np.array([a, a * .7 + e * .3, a * .3 + e * .7, e * .93 + a * .07, e, e * .93 + e2 * .07, e * .6 + e2 * .4, e * .2 + e2 * .8, e2 * .97 + e * .03, e2, e2 * .9 + w * .1, e2 * .6 + w * .4, e2 * .3 + w * .7, w * .95 + e2 * .05, w, w, w]); Q[15:] += np.array([[.001, 0, 0], [.002, 0, 0]]); setv(s.arm[i].data, tube(None, Q, np.array([.0055, .0066, .0070, .0062, .0046, .0062, .0076, .0080, .0066, .0046, .0052, .0056, .0054, .0048, .0040, .0038, .0036]), None, seg=16)); s.hand[i].location = tuple(w); s.hand[i].rotation_euler = (y * .35, -.04, -y * mix(.10, .36, wide) + .04 * math.sin(.9 * t + 2 * i)); m, yy = s.fin[i]; m.rotation_euler = (0, 0, -yy * open[i])
def slab(K, name, size, m, seed=1, amp=.16, n=90, **kw):
    """a flat stone: worn, uneven, broken at the edges; its middle at 0"""
    u, v = np.meshgrid(np.linspace(0, math.pi, n), np.linspace(0, 2 * math.pi, int(n * 1.6))); N = np.stack([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)], -1); q = np.sign(N) * np.abs(N) ** .55; k = 1 + amp * 2 * (noise(N[..., 0] * 1.6 + 5 + seed, N[..., 1] * 1.6 + N[..., 2] * 1.1 + 5, seed, 4) - .5) + amp * .35 * (noise(N[..., 0] * 7 + 9, N[..., 1] * 7 + N[..., 2] * 5 + 9, seed + 1, 5) - .5); s = np.array(size) / 2; return K.grid(name, q[..., 0] * k * s[0], q[..., 1] * k * s[1], q[..., 2] * k * s[2], m, **kw)
class Muzzle:
    """The head of a sand coloured dog up to its ears, life size: short fur, wet nose, dark eye, a tongue that laps. x points out of the nose, z up; it is placed by nose() and pitch."""
    def __init__(s, K, seed=5, n=52000):
        s.K = K; s.e = K.empty('dog'); g = np.random.default_rng(seed); from scipy.interpolate import PchipInterpolator as PI
        kx = np.array([-.26, -.21, -.17, -.14, -.115, -.095, -.075, -.050, -.028, -.010, .0]); T = PI(kx, [.060, .066, .064, .057, .043, .0285, .0235, .0220, .0205, .0170, .012]); B = PI(kx, [-.075, -.066, -.056, -.047, -.039, -.034, -.031, -.028, -.024, -.017, -.010]); Wd = PI(kx, [.058, .056, .053, .048, .041, .034, .029, .0260, .0235, .0185, .012])
        m = K.mat('hide', '#a87c4e', .8); a = np.linspace(0, 2 * math.pi, 97); x = np.linspace(.0, -.26, 150)
        def skin(x, a, off=0.):
            t, b, w = T(x) + off, B(x) - off, Wd(x) + off; c, q = np.cos(a), np.sin(a); mid = (t + b) / 2; y = w * np.sign(c) * np.abs(c) ** .84; z = mid + (t - b) / 2 * np.sign(q) * np.abs(q) ** .88; z = z - .0050 * np.exp(-(y / .007) ** 2) * (q > 0) * np.clip((x + .20) / .04, 0, 1) * np.clip((-.095 - x) / .03, 0, 1); y = y + np.sign(c) * .0045 * np.exp(-((x + .135) / .018) ** 2 - ((z - .040) / .012) ** 2); return np.stack([x, y, z], -1)
        X, A = np.meshgrid(x, a, indexing='ij'); P = skin(X, A); K.grid('head', P[..., 0], P[..., 1], P[..., 2], m, par=s.e); K.lathe('cap', [(0, .0), (.012, 0)], m, 24, loc=(0, 0, 0), rot=(0, math.pi / 2, 0), par=s.e)
        fm = hairmat(K, 'dogfur', .5, .42); u = g.random(n); hx = -.004 - .245 * u ** .8; ha = g.uniform(0, 2 * math.pi, n); p = skin(hx, ha); e = 1e-4; dx = skin(hx - e, ha) - p; da = skin(hx, ha + e) - p; N_ = np.cross(dx, da); N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-12; mid = np.stack([hx, 0 * hx, (T(hx) + B(hx)) / 2], -1); N_ *= np.sign(((p - mid) * N_).sum(1))[:, None]; dx /= np.linalg.norm(dx, axis=1)[:, None]; eyes = np.array([(-.128, y * .0425, .0300) for y in (-1, 1)]); far = np.min([np.linalg.norm(p - q, axis=1) for q in eyes], axis=0); keep = far > .0088; lift = np.interp(-hx, [0, .02, .10, .2], [.35, .42, .50, .55]); D = dx + N_ * lift[:, None] + g.normal(0, .13, (n, 3)) + np.array([0, 0, -.25]) * (np.sin(ha) < -.2)[:, None]; D /= np.linalg.norm(D, axis=1)[:, None]
        L = np.interp(-hx, [0, .02, .06, .10, .14, .20, .26], [.0022, .0035, .0060, .0085, .011, .016, .024]) * g.uniform(.65, 1.25, n) * np.where(np.sin(ha) < -.35, 1.35, 1); fa, dk, cr = [np.array(lin(c)[:3]) for c in ('#dba968', '#2e2016', '#f6e6c6')]; blot = noise(p[:, 0] * 22 + 9, p[:, 1] * 22 + p[:, 2] * 15 + 9, 3, 4) - .5; k = np.clip((hx + .052 + .05 * blot) / .035, 0, 1)[:, None]; q = np.clip((-np.sin(ha) - .25 + .8 * blot) / .5, 0, 1)[:, None]; bl = np.exp(-(p[:, 1] / .006) ** 2)[:, None] * (np.sin(ha) > 0)[:, None] * .5; C = fa * (1 - q) + cr * q; C = C * (1 - bl) + cr * bl; C = C * (1 - .88 * k) + dk * .88 * k; ring = np.exp(-((far - .012) / .004) ** 2)[:, None]; C = C * (1 - .7 * ring) + dk * .7 * ring; C = C * g.uniform(.6, 1.25, (n, 1)); hairs(K, 'dogfur', p[keep], D[keep], L[keep], .00020 + 0 * L[keep], C[keep], fm, s.e, seed=seed, bend=.10)
        # the nose: wet leather, two nostrils like commas
        u_, v_ = np.meshgrid(np.linspace(0, math.pi, 90), np.linspace(0, 2 * math.pi, 150)); q = np.stack([np.cos(u_), np.sin(u_) * np.cos(v_), np.sin(u_) * np.sin(v_)], -1); Q = np.sign(q) * np.abs(q) ** np.array([.8, .85, .85]) * np.array([.0125, .0165, .0125]) * (1 + .10 * q[..., 2:] * np.array([0, 1, 0])); no = np.zeros(Q.shape[:2])
        for y in (-1, 1): no += np.exp(-(((Q[..., 1] - y * .0078) / .0036) ** 2 + ((Q[..., 2] - .0008) / .0038) ** 2) ** 1.6) + .8 * np.exp(-(((Q[..., 1] - y * .0122) / .0034) ** 2 + ((Q[..., 2] + .0022) / .0016) ** 2) ** 1.4)
        Q = Q - np.array([1., 0, 0]) * (np.clip(no, 0, 1.2) * .0075 * (q[..., 0] > 0))[..., None] - q * (.0016 * np.exp(-(Q[..., 1] / .0010) ** 2) * (q[..., 0] > 0) * (Q[..., 2] < .006))[..., None]; nm = K.mat('nose', '#14100f', .30, tex=lambda n, l, p: (l.new(ramp(n, l, noi(n, l, 300, 3, .5), (.3, .22), (.7, .42)), p.inputs['Roughness']), (lambda v, t: (l.new(t.outputs['Object'], v.inputs['Vector']), setattr(v.inputs['Scale'], 'default_value', 760), bump(n, l, p, v.outputs[0], .5, .0005)))(n.new('ShaderNodeTexVoronoi'), n.new('ShaderNodeTexCoord'))), Coat_Weight=.6, Coat_Roughness=.12); K.grid('nose', Q[..., 0] + .0005, Q[..., 1], Q[..., 2] + .0060, nm, par=s.e)
        lid = K.mat('lid', '#17100c', .45, Coat_Weight=.3); ey = K.mat('eye', '#2c1507', .04, Coat_Weight=1., Coat_Roughness=.01, tex=lambda n, l, p: (lambda t, s_: (l.new(t.outputs['Object'], s_.inputs[0]), l.new(ramp(n, l, math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', s_.outputs[2], 40.), .5), (.72, '#3d1d09'), (.80, '#030202')), p.inputs['Base Color'])))(n.new('ShaderNodeTexCoord'), n.new('ShaderNodeSeparateXYZ'))); w = np.linspace(0, math.pi, 40)
        for y in (-1, 1):
            h = K.empty('eyeh', (-.128, y * .0372, .0300), s.e); h.scale = (.86,) * 3; h.rotation_euler = (-y * 1.36, 0, y * .25) if y > 0 else (1.36, 0, -.25); K.lathe('eye', [(.0100 * math.sin(q), -.0100 * math.cos(q)) for q in w], ey, 48, par=h); a_ = np.linspace(0, 2 * math.pi, 50); tube(K, np.stack([.0098 * np.cos(a_), .0066 * np.sin(a_) + .0012 * np.cos(2 * a_), .0062 + 0 * a_ - .0018 * np.cos(a_) ** 2], -1), .0021, lid, h, 12, close=True)
        s.jaw = K.empty('jaw', (-.115, 0, -.030), s.e); jx = np.linspace(-.022, -.150, 70); jt, jw, jb = PI([-.150, -.115, -.06, -.03, -.022], [-.032, -.030, -.026, -.0225, -.0245]), PI([-.150, -.115, -.06, -.03, -.022], [.040, .032, .0205, .0145, .005]), PI([-.150, -.115, -.06, -.03, -.022], [-.066, -.056, -.044, -.037, -.029]); Xj, Aj = np.meshgrid(jx, a, indexing='ij')
        def js(x, a): c, q = np.cos(a), np.sin(a); return np.stack([x + .115, jw(x) * c, np.where(q > 0, jt(x) + .001 * q, jt(x) + (jt(x) - jb(x)) * q) + .030], -1)
        P = js(Xj, Aj); K.grid('jawm', P[..., 0], P[..., 1], P[..., 2], K.mat('lip', '#1d1210', .4, Coat_Weight=.3), par=s.jaw); nj = 9000; hx = g.uniform(-.150, -.023, nj); ha = g.uniform(math.pi * 1.02, 1.98 * math.pi, nj); p = js(hx, ha); D = np.stack([-1 + 0 * hx, .45 * np.cos(ha), .55 * np.sin(ha)], -1) + g.normal(0, .15, (nj, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; hairs(K, 'jawfur', p, D, np.interp(-hx, [.02, .06, .15], [.004, .009, .016]) * g.uniform(.6, 1.3, nj), .00020 + 0 * hx, (cr * .9) * g.uniform(.55, 1.2, (nj, 1)), fm, s.jaw, seed=8, bend=.12)
        nw = 34; q = g.choice([-1, 1], nw); hx = g.uniform(-.050, -.018, nw); ha = np.where(q > 0, g.uniform(-.75, .15, nw), math.pi - g.uniform(-.75, .15, nw)); p = skin(hx, ha); D = np.stack([-.55 + .5 * g.random(nw), q * 1., -.35 + .5 * g.normal(size=nw)], -1); D /= np.linalg.norm(D, axis=1)[:, None]; hairs(K, 'whiskers', p, D, g.uniform(.022, .045, nw), .00026 + 0 * hx, np.tile(dk, (nw, 1)) * 2, fm, s.e, n=9, seed=9, bend=.35)
        s.ears = []
        for y in (-1, 1):
            h = K.empty('ear', (-.205, y * .050, .040), s.e); w, v = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(0, 1, 40)); hw = .036 * np.sin(math.pi * np.clip(v * .82 + .14, 0, 1)) ** .8; ex, ez = w * hw - .012 * v, -v * .125; ey_ = y * (.012 * np.sin(v * 2.4) + .008 * w ** 2 - .004); K.grid('earm', ex, ey_, ez, m, par=h); ne = 9000; w, v = g.uniform(-1, 1, ne), g.random(ne) ** .8; hw = .036 * np.sin(math.pi * np.clip(v * .82 + .14, 0, 1)) ** .8; p = np.stack([w * hw - .012 * v, y * (.012 * np.sin(v * 2.4) + .008 * w ** 2 - .004), -v * .125], -1); sd = np.where(g.random(ne) < .7, y, -y); D = np.stack([.25 * w, .30 * sd, -1 + 0 * w], -1) + g.normal(0, .14, (ne, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; hairs(K, 'earfur', p, D, .012 + .026 * v * g.uniform(.5, 1.2, ne), .00022 + 0 * v, (fa * .8 * (1 - v[:, None] * .5) + dk * v[:, None] * .5) * g.uniform(.6, 1.2, (ne, 1)), fm, h, seed=11, bend=.1); s.ears.append((h, y))
        s.tw, s.tl = 13, 34; F = [(i * s.tw * 2 + j, i * s.tw * 2 + (j + 1) % (s.tw * 2), (i + 1) * s.tw * 2 + (j + 1) % (s.tw * 2), (i + 1) * s.tw * 2 + j) for i in range(s.tl - 1) for j in range(s.tw * 2)] + [tuple(range(s.tw * 2))[::-1], tuple((s.tl - 1) * s.tw * 2 + j for j in range(s.tw * 2))]; s.tg = K.mesh('tongue', np.arange(s.tl * s.tw * 6).reshape(-1, 3) * 1e-7, F, K.mat('tongue', '#e0727a', .28, Subsurface_Weight=.6, Subsurface_Radius=(.012, .004, .003), Subsurface_Scale=1., Coat_Weight=.6, Coat_Roughness=.1, bump=(900, .3, .0004)))
    def pose(s, nose, pitch, yaw=0., roll=0., gape=0., tongue=None, ear=0.):
        """nose: where its tip is; pitch: how far it looks down; gape: how far the jaw hangs; tongue: points (world) from the mouth outward"""
        E = mathutils.Euler((roll, pitch, yaw)); M = mathutils.Matrix.Translation(nose) @ E.to_matrix().to_4x4() @ mathutils.Matrix.Translation((-.012, 0, -.006)); s.e.matrix_world = M; s.e.location, s.e.rotation_euler = M.to_translation(), M.to_euler(); s.M = M; s.jaw.rotation_euler = (0, gape, 0)
        for h, y in s.ears: h.rotation_euler = (y * (-.12 - .25 * abs(ear)), -pitch * .93 + .25 * ear, 0)
        s.tg.hide_render = tongue is None
        if tongue is not None:
            from scipy.interpolate import CubicSpline; T_ = np.array(tongue, float); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T_, axis=0), axis=1))]; u = np.linspace(0, 1, s.tl); C = CubicSpline(q / q[-1], T_)(u); d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; S_ = np.array(M.to_3x3() @ mathutils.Vector((0, 1, 0))); N_ = np.cross(d, S_); N_ /= np.linalg.norm(N_, axis=1)[:, None]; w = .0125 * np.interp(u, [0, .5, .8, .93, 1], [.82, 1., .98, .70, .18]); h = np.interp(u, [0, .6, 1], [.0034, .0026, .0012]); k = np.linspace(-1, 1, s.tw); up = np.sqrt(np.clip(1 - k ** 4, 0, 1)); cup = (k ** 2) * .0040 - .0016 * np.exp(-(k / .13) ** 2); V = np.concatenate([C[:, None] + S_ * (w[:, None] * k)[..., None] + N_[:, None] * (h[:, None] * up + cup)[..., None], (C[:, None] + S_ * (w[:, None] * k)[..., None] + N_[:, None] * (-h[:, None] * up + cup + .0002)[..., None])[:, ::-1]], 1); setv(s.tg.data, V)
class Butterfly:
    """a painted lady, 5 cm across; art: one side of its wings, seen from above"""
    def __init__(s, K, art, span=.030):
        s.e = K.empty('butterfly'); s.w = []; bd = K.mat('bfly', '#2a1a10', .7, bump=(900, .8, .0006)); u = np.linspace(0, 1, 40); tube(K, np.stack([.011 - .026 * u, 0 * u, .0035 + .0012 * np.sin(u * 4)], -1), np.interp(u, [0, .08, .16, .2, .30, .42, .5, .9, 1], [.0006, .0015, .0014, .0010, .0020, .0019, .0011, .0011, .0003]), bd, s.e, 18)
        for y in (-1, 1): tube(K, np.array([(.0105, .0005 * y, .0045), (.016, .003 * y, .0085), (.021, .0055 * y, .0110), (.0222, .006 * y, .0112)]), [.00016, .00016, .00018, .00042], bd, s.e, 8)
        for y in (-1, 1):
            for x in (.004, .0015, -.002): tube(K, np.array([(x, .001 * y, .0028), (x * 1.5, .0045 * y, .0042), (x * 2.2, .0075 * y, .0)]), [.0003, .00026, .00016], bd, s.e, 6)
        def wg(n, l, p): i = pic(n, l, K, art, 'Cubic', vec=n.new('ShaderNodeUVMap').outputs[0]); co = mixc(n, l, i.outputs[0], '#c2643a', 1., 'MULTIPLY'); l.new(co, p.inputs['Base Color']); t = n.new('ShaderNodeBsdfTranslucent'); l.new(co, t.inputs[0]); q = n.new('ShaderNodeMixShader'); q.inputs[0].default_value = .55; o = n['Material Output']; l.new(p.outputs[0], q.inputs[1]); l.new(t.outputs[0], q.inputs[2]); z = n.new('ShaderNodeBsdfTransparent'); r = n.new('ShaderNodeMixShader'); l.new(math_(n, l, 'GREATER_THAN', i.outputs[1], .5), r.inputs[0]); l.new(z.outputs[0], r.inputs[1]); l.new(q.outputs[0], r.inputs[2]); [l.remove(k) for k in list(l) if k.to_node == o and k.to_socket.name == 'Surface']; l.new(r.outputs[0], o.inputs[0])
        m = K.mat('wing', '#ffffff', .7, tex=wg)
        for y in (-1, 1): X, Y = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 1, 14)); h = K.empty('w', (.001, .0008 * y, .0050), s.e); o = K.grid('wing', (.5 - (1 - Y)) * span * 1.18 + .003, y * X * span, .0022 * np.sin(X * 2.6) + .0010 * np.sin(Y * 9) * X, m, par=h); uv(o, lambda c: np.stack([np.abs(c[:, 1]) / span, (c[:, 0] - .003) / (span * 1.18) + .5], -1)); s.w.append((h, y))
    def pose(s, at, yaw, up, pitch=0.):
        s.e.location = at; s.e.rotation_euler = (0, -pitch, yaw)
        for h, y in s.w: h.rotation_euler = (y * up, 0, 0)
