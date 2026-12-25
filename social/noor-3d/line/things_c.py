"""One Line: shapes shared by the films anger to hide (line_anger, line_beauty and so on): a tube along any path, a wall of hand made tiles, steam, a ring of gas flames, chipped enamel, worn paint."""
from things import *
def frames(P):
    """a frame that travels along a path without twisting: tangents, normals, binormals"""
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12; N = np.zeros_like(P); a = np.eye(3)[np.argmin(abs(T[0]))]; n = np.cross(T[0], a); n /= np.linalg.norm(n)
    for i in range(len(P)): n = n - T[i] * (n @ T[i]); n /= np.linalg.norm(n) + 1e-12; N[i] = n
    return T, N, np.cross(T, N)
def tube_v(P, r, seg=16, flat=1., twist=None, lobes=0, deep=0., N=None):
    """points of a tube: r one number or one a point; flat squeezes it; lobes with deep make strands that turn by twist (radians at each point)"""
    P = np.asarray(P, float); T, n, b = frames(P)
    if N is not None: n = np.asarray(N, float); n = n - T * (n * T).sum(1)[:, None]; n /= np.linalg.norm(n, axis=1)[:, None]; b = np.cross(T, n)
    r = np.broadcast_to(np.asarray(r, float), (len(P),)); a = np.linspace(0, 2 * math.pi, seg, endpoint=False); tw = np.zeros(len(P)) if twist is None else np.asarray(twist); A = a[None] + (tw[:, None] if lobes else 0); R = r[:, None] * (np.ones_like(a)[None] - (deep * (1 - np.abs(np.cos(lobes * A / 2))) if lobes else 0)); return P[:, None] + n[:, None] * (R * np.cos(a))[..., None] + b[:, None] * (R * flat * np.sin(a))[..., None]
def tube_f(n, seg, caps=True): return [(i * seg + j, i * seg + (j + 1) % seg, i * seg + seg + (j + 1) % seg, i * seg + seg + j) for i in range(n - 1) for j in range(seg)] + ([tuple(range(seg))[::-1], tuple((n - 1) * seg + j for j in range(seg))] if caps else [])
def tube(K, name, P, r, mat, seg=16, caps=True, flat=1., **kw): V = tube_v(P, r, seg, flat); return K.mesh(name, V.reshape(-1, 3), tube_f(len(V), seg, caps), mat, **kw)
def smooth(P, n=80, k=3):
    """a soft curve through the points, n points equally far apart"""
    from scipy.interpolate import splprep, splev
    P = np.asarray(P, float); t, _ = splprep(P.T, s=0, k=min(k, len(P) - 1)); q = np.stack(splev(np.linspace(0, 1, n * 6), t), -1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; u = np.linspace(0, d[-1], n); return np.stack([np.interp(u, d, q[:, i]) for i in range(3)], -1)
def tiles(K, w, h, s, cols, y, z0=0., x0=0., gap=.0022, rough=.12, seed=3, tilt=.012, joint='#b9b2a2'):
    """hand made glazed tiles on a wall: each one a little tilted, a little another colour"""
    g = np.random.default_rng(seed); ms = [K.mat(f'tl{i}', c, rough, bump=(38, .22, .0016), Coat_Weight=.7, Coat_Roughness=.06) for i, c in enumerate(cols)]; K.box('joint', (w + .02, .02, h + .02), K.mat('joint', joint, .95, bump=(300, .4, .001)), 0, loc=(x0, y + .0125, z0 + h / 2)); base = K.box('t', (s - gap, .006, s - gap), None, .0014).data; b = K.D.objects['t'] if 't' in K.D.objects else None; O = [o for o in K.D.objects if o.data == base]; o0 = O[0]; o0.hide_render = True; md = []
    for m in ms: d = base.copy(); d.materials.append(m); md.append(d)
    for i in range(int(w / s)):
        for j in range(int(h / s)):
            o = K.add('tile', md[int(g.integers(len(ms)))], loc=(x0 - w / 2 + (i + .5) * s, y + g.uniform(-.0006, .0006), z0 + (j + .5) * s), rot=(g.normal(0, tilt), g.normal(0, tilt * .4), g.normal(0, tilt))); q = o.modifiers.new('b', 'BEVEL'); q.width = .0016; q.segments = 2
class Steam:
    """Steam: a cloud that rises, widens and breaks up, cut into thin sheets that face the camera (a true volume costs ten times the light). at: where it leaves; bend: how far it is thrown to the side; r0, grow: its width; top: where it is gone; ring: it leaves from a slit this wide"""
    def __init__(s, K, at, size=(.32, .36), deep=.07, sheets=7, r0=.008, grow=.16, bend=(0, 0), h0=.05, top=.33, scale=30., ring=0., glow=.0):
        K.b.context.scene.cycles.transparent_max_bounces = 40; m = K.D.materials.new('steam'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); g = n.new('ShaderNodeNewGeometry'); o = n.new('ShaderNodeVectorMath'); o.operation = 'SUBTRACT'; l.new(g.outputs['Position'], o.inputs[0]); o.inputs[1].default_value = tuple(at); x = n.new('ShaderNodeSeparateXYZ'); l.new(o.outputs[0], x.inputs[0])
        def M(op, a, b=None, cl=False): return math_(n, l, op, a, b, cl)
        z = x.outputs[2]; e = M('SUBTRACT', 1., M('EXPONENT', M('MULTIPLY', z, -1 / h0))); s.sw = M('ADD', M('MULTIPLY', z, 17.), 0.).node; w = M('MULTIPLY', M('MULTIPLY', M('SINE', s.sw.outputs[0]), .011), M('MULTIPLY', z, 5., True))
        dx = M('SUBTRACT', M('SUBTRACT', x.outputs[0], M('MULTIPLY', e, bend[0])), w); dy = M('SUBTRACT', x.outputs[1], M('MULTIPLY', e, bend[1])); d = M('SQRT', M('ADD', M('MULTIPLY', dx, dx), M('MULTIPLY', dy, dy)))
        if ring: d = M('ABSOLUTE', M('SUBTRACT', d, M('MULTIPLY', M('SUBTRACT', 1., M('MULTIPLY', z, 6., True)), ring)))
        k = M('DIVIDE', d, M('ADD', M('MULTIPLY', M('MAXIMUM', z, 0.), grow), r0)); body = M('EXPONENT', M('MULTIPLY', M('MULTIPLY', k, k), -1.2)); fade = M('MULTIPLY', M('SUBTRACT', 1., M('DIVIDE', z, top), True), M('MULTIPLY', M('ADD', z, .001), 200., True)); s.up = M('ADD', M('MULTIPLY', z, .62), 0.).node
        c = n.new('ShaderNodeCombineXYZ'); l.new(dx, c.inputs[0]); l.new(dy, c.inputs[1]); l.new(s.up.outputs[0], c.inputs[2]); t = s.t = n.new('ShaderNodeTexNoise'); t.noise_dimensions = '4D'; t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 3; t.inputs['Roughness'].default_value = .56; t.inputs['Distortion'].default_value = .6; l.new(c.outputs[0], t.inputs['Vector'])
        q = M('MULTIPLY', M('SUBTRACT', t.outputs[0], M('ADD', M('MULTIPLY', M('MINIMUM', M('MULTIPLY', z, 4.), 1.), .10), .36)), 4., True); s.k = M('MULTIPLY', M('DIVIDE', M('MULTIPLY', M('MULTIPLY', body, fade), q), M('ADD', M('MULTIPLY', M('MAXIMUM', z, 0.), 9.), 1.)), 1.).node; al = M('SUBTRACT', 1., M('EXPONENT', M('MULTIPLY', s.k.outputs[0], -1.)))
        b = n.new('ShaderNodeBsdfDiffuse'); r = n.new('ShaderNodeBsdfTranslucent'); a = n.new('ShaderNodeAddShader'); l.new(b.outputs[0], a.inputs[0]); l.new(r.outputs[0], a.inputs[1]); b.inputs[0].default_value = r.inputs[0].default_value = (.52, .53, .55, 1); o = a.outputs[0]; up = n.new('ShaderNodeCombineXYZ'); up.inputs[0].default_value = .3; up.inputs[1].default_value = -.6; up.inputs[2].default_value = .75; [l.new(up.outputs[0], v.inputs['Normal']) for v in (b, r)]
        if glow: em = n.new('ShaderNodeEmission'); em.inputs[0].default_value = (.7, .78, .9, 1); em.inputs[1].default_value = glow; ad = n.new('ShaderNodeAddShader'); l.new(o, ad.inputs[0]); l.new(em.outputs[0], ad.inputs[1]); o = ad.outputs[0]
        tr = n.new('ShaderNodeBsdfTransparent'); X = n.new('ShaderNodeMixShader'); l.new(al, X.inputs[0]); l.new(tr.outputs[0], X.inputs[1]); l.new(o, X.inputs[2]); l.new(X.outputs[0], n['Material Output'].inputs[0]); V, F = [], []; s.mid = np.array((at[0] + bend[0], at[1] + bend[1], at[2]))
        for i in range(sheets): y = (i / max(1, sheets - 1) - .5) * deep; b_ = len(V); V += [(-size[0] / 2, y, -.004), (size[0] / 2, y, -.004), (size[0] / 2, y, size[1]), (-size[0] / 2, y, size[1])]; F.append((b_, b_ + 1, b_ + 2, b_ + 3))
        s.n = sheets; s.o = K.mesh('steam', V, F, m, smooth=False, loc=tuple(s.mid)); [setattr(s.o, v, False) for v in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission')]
    def draw(s, t, k, speed=.16, cam=(0, -1, 0)):
        """k: how thick it is"""
        s.k.inputs[1].default_value = k * 3. / s.n; s.up.inputs[1].default_value = -speed * t; s.t.inputs['W'].default_value = .5 * t; s.sw.inputs[1].default_value = -1.7 * t; s.o.hide_render = k < .01; s.o.rotation_euler = (0, 0, math.atan2(cam[1] - s.mid[1], cam[0] - s.mid[0]) + math.pi / 2)
def emit_mix(K, name, ramp, power, alpha, attr='u', blend=None):
    """a glowing, half clear thing coloured along a point attribute: ramp, alpha = [(0..1, value)]"""
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); a = n.new('ShaderNodeAttribute'); a.attribute_name = attr; r = n.new('ShaderNodeValToRGB'); q = n.new('ShaderNodeValToRGB')
    for x, P, f in ((r, ramp, lin), (q, alpha, lambda v: (v, v, v, 1))):
        l.new(a.outputs['Fac'], x.inputs[0]); e = x.color_ramp.elements; e[0].position, e[0].color = P[0][0], f(P[0][1]); e[1].position, e[1].color = P[-1][0], f(P[-1][1])
        for p, c in P[1:-1]: e.new(p).color = f(c)
    w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; i = n.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1.; l.new(w.outputs['Facing'], i.inputs[1]); y = n.new('ShaderNodeMath'); y.operation = 'MULTIPLY'; l.new(i.outputs[0], y.inputs[0]); l.new(q.outputs[0], y.inputs[1]); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = power; l.new(r.outputs[0], em.inputs[0]); t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); l.new(y.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(em.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0]); return m
class Gas:
    """a ring of gas flames that can be turned up and down"""
    def __init__(s, K, at, r=.036, n=26, power=1.1):
        s.K, s.at, s.r, s.n, s.p = K, np.array(at, float), r, n, power; s.me = K.D.meshes.new('gas'); m = emit_mix(K, 'gas', [(0, '#1436ff'), (.3, '#0f2cff'), (.62, '#2a55ff'), (.85, '#5a4bff'), (1, '#ff7a3a')], 1.25, [(0, .95), (.25, .9), (.6, .6), (.9, .30), (1, 0.)]); s.o = K.add('gas', s.me, m); s.o.visible_shadow = False; s.o.visible_diffuse = False
        s.L = [K.point(tuple(s.at + (1.25 * r * math.cos(a), 1.25 * r * math.sin(a), .012)), 0, '#4a78ff', .012) for a in np.arange(5) * 2 * math.pi / 5 + .4]; s.W = [K.point(tuple(s.at + (1.9 * r * math.cos(a), 1.9 * r * math.sin(a), .020)), 0, '#ff9c62', .012) for a in np.arange(3) * 2 * math.pi / 3 + 1.2]
    def draw(s, t, k, roof=.030):
        """k: 0 out, 1 full; roof: how high above the ring the pot stands"""
        A, M = 10, 14; u = np.linspace(0, 1, M); V, F, U = [], [], []
        for i in range(s.n):
            a = 2 * math.pi * i / s.n; f = 1 + .13 * nz(t * 1.1, i * 1.7) ; H = (.010 + .036 * k) * f; w = (.0030 + .0018 * k) * np.interp(u, [0, .15, .4, .7, 1], [.55, .95, 1., .6, .03]); z = H * u; over = np.maximum(0, z - roof); z = z - over * .86; rr = s.r + .30 * H * u ** 1.2 + over * .9 + .0012 * k * np.sin(9 * u - 14 * t + i) * u; sw = a + .05 * nz(t * .8, i * .9 + 3) * u; b = len(V)
            for j in range(M):
                for q in np.arange(A) * 2 * math.pi / A: x = w[j] * math.cos(q); y = w[j] * math.sin(q); R = rr[j] + y; V.append((R * math.cos(sw[j]) - x * math.sin(sw[j]), R * math.sin(sw[j]) + x * math.cos(sw[j]), z[j])); U.append(u[j])
            F += [(b + j * A + q, b + j * A + (q + 1) % A, b + j * A + A + (q + 1) % A, b + j * A + A + q) for j in range(M - 1) for q in range(A)]
        s.me.clear_geometry(); s.me.from_pydata([tuple(map(float, v)) for v in np.array(V) + s.at], [], F); s.me.update(); s.me.shade_smooth(); at = s.me.attributes.new('u', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.array(U, np.float32)); s.o.hide_render = k <= .001
        for i, L in enumerate(s.L): L.data.energy = s.p * (.10 + .9 * k) * .2 * (1 + .1 * nz(t, i))
        for i, L in enumerate(s.W): L.data.energy = s.p * k * .10 * (1 + .25 * nz(t, i + 9))
def mask_nodes(n, l, scale, detail=6, rough=.6, kind='noise', coord='Object', stretch=(1, 1, 1)):
    c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = stretch; l.new(c.outputs[coord], m.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = detail; t.inputs['Roughness'].default_value = rough; l.new(m.outputs[0], t.inputs[0]); return t.outputs[0], c
def ramp(n, l, x, P):
    r = n.new('ShaderNodeValToRGB'); l.new(x, r.inputs[0]); e = r.color_ramp.elements; f = lambda v: lin(v) if isinstance(v, str) else (v, v, v, 1); e[0].position, e[0].color = P[0][0], f(P[0][1]); e[1].position, e[1].color = P[-1][0], f(P[-1][1])
    for p, c in P[1:-1]: e.new(p).color = f(c)
    return r.outputs[0]
def math_(n, l, op, a, b=None, clamp=False):
    q = n.new('ShaderNodeMath'); q.operation = op; q.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): q.inputs[i].default_value = v
        else: l.new(v, q.inputs[i])
    return q.outputs[0]
def blend(n, l, k, a, b):
    m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; l.new(k, m.inputs[0])
    for i, v in ((6, a), (7, b)):
        if isinstance(v, str): m.inputs[i].default_value = lin(v)
        else: l.new(v, m.inputs[i])
    return m.outputs[2]
def enamel(K, name, col, dark='#17110e', wear=.60, soot=None, rough=.16, ring='#e8ddcf'):
    """old enamel on iron: chips that show the black iron with a pale edge; soot: (from z, to z) in the thing's own height"""
    def f(n, l, p):
        a, c = mask_nodes(n, l, 34, 9, .62); b, _ = mask_nodes(n, l, 9, 3, .5); s = math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', a, .6), math_(n, l, 'MULTIPLY', b, .4)); chip = ramp(n, l, s, [(0, 0.), (wear, 0.), (wear + .012, 1.), (1, 1.)]); edge = ramp(n, l, s, [(0, 0.), (wear - .012, 0.), (wear - .004, 1.), (1, 1.)]); g, _ = mask_nodes(n, l, 6, 6, .55); cl = blend(n, l, ramp(n, l, g, [(.35, 0.), (.75, .45)]), col, '#2a0d08'); q = blend(n, l, edge, cl, ring); q = blend(n, l, chip, q, dark); R = ramp(n, l, chip, [(0, rough), (1, .8)])
        if soot: x = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], x.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = soot[0], soot[1], .92, 0.; l.new(math_(n, l, 'ADD', x.outputs[2], math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', b, .5), .05)), r.inputs[0]); q = blend(n, l, r.outputs[0], q, '#0d0a09')
        l.new(q, p.inputs['Base Color']); l.new(R, p.inputs['Roughness']); u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .6; u.inputs['Distance'].default_value = .0008; u.invert = True; l.new(chip, u.inputs['Height']); l.new(u.outputs[0], p.inputs['Normal'])
    return K.mat(name, col, rough, tex=f, Coat_Weight=.6, Coat_Roughness=.05)
def planks(K, name, w, d, n, col, loc=(0, 0, 0), wood='#8a6440', wear=.60, along='y', gap=.0016, seed=5, rough=.5, thick=.03):
    """a table top of single old boards, painted once: every board lies a hair higher or lower, the paint is thin at the edges and gone along the grain"""
    g = np.random.default_rng(seed)
    def f(n_, l, p):
        o = n_.new('ShaderNodeObjectInfo'); c = n_.new('ShaderNodeTexCoord'); ad = n_.new('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; cb = n_.new('ShaderNodeCombineXYZ'); [l.new(o.outputs['Random'], cb.inputs[i]) for i in range(3)]; l.new(cb.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = (3.7, 9.1, 0); l.new(c.outputs['Object'], ad.inputs[2]); st = (1, .07, 1) if along == 'y' else (.07, 1, 1)
        def N(sc, det=6, s_=(1, 1, 1), ro=.6): m = n_.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = s_; l.new(ad.outputs[0], m.inputs[0]); t = n_.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = ro; l.new(m.outputs[0], t.inputs[0]); return t.outputs[0]
        gr, big, fine = N(95, 6, st), N(6, 5), N(30, 7, tuple(.25 if q < 1 else 1 for q in st)); s = math_(n_, l, 'ADD', math_(n_, l, 'MULTIPLY', fine, .62), math_(n_, l, 'MULTIPLY', big, .38)); x = n_.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], x.inputs[0]); e = math_(n_, l, 'ABSOLUTE', x.outputs[0 if along == 'y' else 1]); r = n_.new('ShaderNodeMapRange'); bw = (w if along == 'y' else d) / n; r.inputs[1].default_value = bw * .40; r.inputs[2].default_value = bw * .5; r.inputs[4].default_value = .10; l.new(e, r.inputs[0]); s = math_(n_, l, 'ADD', s, r.outputs[0])
        chip = ramp(n_, l, s, [(0, 0.), (wear, 0.), (wear + .018, 1.), (1, 1.)]); wd = ramp(n_, l, gr, [(.3, wood), (.7, '#c9a67c')]); pa = blend(n_, l, ramp(n_, l, gr, [(.40, 0.), (.75, .20)]), blend(n_, l, ramp(n_, l, big, [(.35, 0.), (.75, .22)]), col, '#8f8576'), wood); l.new(blend(n_, l, chip, pa, wd), p.inputs['Base Color']); l.new(ramp(n_, l, chip, [(0, rough), (1, .8)]), p.inputs['Roughness']); b = n_.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = .0010; l.new(math_(n_, l, 'SUBTRACT', math_(n_, l, 'MULTIPLY', gr, .35), math_(n_, l, 'MULTIPLY', chip, .5)), b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    m = K.mat(name, col, rough, tex=f)
    for i in range(n):
        q = -(w if along == 'y' else d) / 2 + (i + .5) * (w if along == 'y' else d) / n; sz = ((w / n - gap, d, thick) if along == 'y' else (w, d / n - gap, thick)); K.box(name, sz, m, .0022, loc=(loc[0] + (q if along == 'y' else 0), loc[1] + (0 if along == 'y' else q), loc[2] - thick / 2 - abs(g.normal(0, .0005))), rot=(g.normal(0, .0012), g.normal(0, .0020), 0))
    K.box(name + 'u', (w * .98, d * .98, .02), K.mat(name + 'u', '#0c0907', .9), 0, loc=(loc[0], loc[1], loc[2] - thick - .012)); return m
