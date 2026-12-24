"""Things the later films share: ground of scanned rock and sand, stones thrown over it, a tree made of branches and leaves, low tents of dark wool, fires, wells, and veils of dust or light that move."""
import math, os
import numpy as np
from kit3d import *
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def one(f): return lambda x, y: float(f(np.array([float(x)]), np.array([float(y)]))[0])
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1))
def ground(K, name, sets, tint, haze=None, bump=.8, wet=0, sat=1.):
    """Scanned surfaces laid over each other at several sizes: sets = [(texture, metres)]. wet: how dark and shining it can be; the material's node WET sets it."""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); q = nor = None
        for i, (t, size) in enumerate(sets):
            m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; m.inputs['Rotation'].default_value = (.3 * i, .2 * i, .7 * i); l.new(c.outputs['Object'], m.inputs[0]); o = {}
            for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{t}/{k}.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .35; l.new(m.outputs[0], x.inputs[0]); o[k] = x
            o['disp'].image.colorspace_settings.name = 'Non-Color'; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = size * .04; l.new(o['disp'].outputs[0], b.inputs['Height']); nor and l.new(nor.outputs[0], b.inputs['Normal']); nor = b
            if q is None: q = o['diff'].outputs[0]
            else: a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'OVERLAY'; a.inputs[0].default_value = .7; l.new(q, a.inputs[6]); l.new(o['diff'].outputs[0], a.inputs[7]); q = a.outputs[2]
        h = n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; l.new(q, h.inputs['Color']); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); l.new(h.outputs[0], a.inputs[6]); out = a.outputs[2]; l.new(nor.outputs[0], p.inputs['Normal'])
        if wet:
            v = n.new('ShaderNodeValue'); v.name = 'WET'; v.outputs[0].default_value = 0; w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = .5; w.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], w.inputs['Vector']); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .40; r.inputs['From Max'].default_value = .58; l.new(w.outputs['Fac'], r.inputs[0]); r.inputs['To Min'].default_value = .45; mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(r.outputs[0], mu.inputs[0]); l.new(v.outputs[0], mu.inputs[1]); d = n.new('ShaderNodeMix'); d.data_type = 'RGBA'; d.blend_type = 'MULTIPLY'; d.inputs[7].default_value = (.32, .30, .29, 1); l.new(mu.outputs[0], d.inputs[0]); l.new(out, d.inputs[6]); out = d.outputs[2]; o = n.new('ShaderNodeMapRange'); o.inputs['To Min'].default_value = .95; o.inputs['To Max'].default_value = .95 - wet; l.new(mu.outputs[0], o.inputs[0]); l.new(o.outputs[0], p.inputs['Roughness'])
        l.new(out, p.inputs['Base Color'])
    return K.mat(name, '#a08060', .95, tex=f, haze=haze, Specular_IOR_Level=.25)
def land(K, name, fn, far, k, n, m, m2=None, thr=.4, loc=(0, 0, 0)):
    """A height field, fine near 0, 0 and wide far away; steep ground gets the second material."""
    u = lod(n, far, k); X, Y = np.meshgrid(u, u); Z = fn(X, Y); o = K.grid(name, X, Y, Z, m, loc=loc)
    if m2: o.data.materials.append(m2); gy, gx = np.gradient(Z, u, u); s = np.hypot(gx, gy); s = (s[:-1, :-1] + s[1:, 1:]) / 2; o.data.polygons.foreach_set('material_index', (s > thr).astype(np.int32).reshape(-1)); o.data.update()
    return o
def stones(K, fz, n, rad, lo, hi, rng, org=(0, 0), at=(0, 0), clear=None, p=2.4, sets=('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')):
    RK = [m for m in (prop(K, q) for q in sets) if m]; out = []
    for i in range(n):
        r = rad * rng.random() ** .62; a = rng.uniform(0, 6.3); x, y = at[0] + r * math.cos(a), at[1] + r * math.sin(a); s = lo * (hi / lo) ** (rng.random() ** p)
        if clear and clear(x, y, s): continue
        m = RK[i % len(RK)]; o = K.add('r', m, loc=(org[0] + x, org[1] + y, fz(x, y) - s * .18), rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(0, 6.3))); q = s / max(m['size']); o.scale = (q, q * rng.uniform(.8, 1.2), q * rng.uniform(.8, 1.3)); out.append(o)
    return out
def tree(K, name, seed, bark, leaf, h=2.2, r0=.24, spread=.8, flat=.0, leaves=26000, size=.035, blob=(.5, .5, .22), wide=.34):
    """A tree of branches that divide, and thousands of leaves around their ends. flat: how much the crown is pressed into a level roof, as an acacia's is."""
    r = np.random.default_rng(seed); VV, FF, MM, n = [], [], [], 0; tips = []
    def put(v, f, m): nonlocal n; VV.append(v); FF.append(f + n); MM.append(np.full(len(f), m)); n += len(v)
    def limb(p, d, L, a0, a1, bend, up, foot=0):
        N, Q = 20, 14; t = np.linspace(0, 1, N); c = [np.array(p, float)]; dd = np.array(d, float); dd /= np.linalg.norm(dd)
        for i in range(N - 1): dd = dd + r.normal(0, bend, 3) + (0, 0, up); dd /= np.linalg.norm(dd); c.append(c[-1] + dd * L / (N - 1))
        c = np.array(c); a = np.linspace(0, 2 * math.pi, Q, endpoint=False); R = mix(a0, a1, t ** .8)[:, None] * (1 + .12 * np.sin(3 * a + 2.5 * t[:, None] * 3 + seed) + .07 * np.sin(5 * a + 9 * t[:, None])) * (1 + foot * np.exp(-t[:, None] * 9)); w = np.gradient(c, axis=0); w /= np.linalg.norm(w, axis=1)[:, None]; x = np.cross(w, (.3, 1, .1)); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross(w, x)
        v = c[:, None] + R[..., None] * (np.cos(a)[None, :, None] * x[:, None] + np.sin(a)[None, :, None] * y[:, None]); i, j = np.meshgrid(np.arange(N - 1), np.arange(Q), indexing='ij'); q = (i * Q + j, i * Q + (j + 1) % Q, (i + 1) * Q + (j + 1) % Q, (i + 1) * Q + j); put(v.reshape(-1, 3), np.stack(q, -1).reshape(-1, 4), 0); return c, dd
    c, d = limb((0, 0, -.15), (.18 * r.normal(), .18 * r.normal(), 1), h, r0, r0 * .62, .06, .02, .6)
    for i in range(5):
        a = i * 1.257 + r.uniform(-.35, .35); c1, d1 = limb(c[-1] - d * .06, (math.cos(a) * spread, math.sin(a) * spread, .75), h * r.uniform(.62, .85), r0 * .42, r0 * .18, .09, -.02 * flat)
        for j in range(4):
            b = a + r.uniform(-1., 1.); s = c1[r.integers(10, 20)]; c2, d2 = limb(s, (math.cos(b), math.sin(b), .55 - .4 * flat), h * r.uniform(.35, .6), r0 * .16, r0 * .05, .10, .01)
            for k in range(4): e = b + r.uniform(-1.2, 1.2); c3, _ = limb(c2[r.integers(9, 20)], (math.cos(e), math.sin(e), .45 - .35 * flat), h * r.uniform(.14, .3), r0 * .05, r0 * .012, .10, .01); tips += [c3[-1], c3[12]]
    tips = np.array(tips)
    if flat: z = np.quantile(tips[:, 2], .72); tips[:, 2] += (z - tips[:, 2]) * flat * .75
    N = leaves; k = r.integers(0, len(tips), N); p = tips[k] + r.normal(0, 1, (N, 3)) * np.array(blob) * h * .24; d = r.normal(0, 1, (N, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, r.normal(0, 1, (N, 3))); s /= np.linalg.norm(s, axis=1)[:, None]; L = (size * r.uniform(.7, 1.3, N))[:, None]; w = L * wide
    put(np.stack([p - d * L, p + s * w, p + d * L, p - s * w], 1).reshape(-1, 3), np.arange(4 * N).reshape(-1, 4), 1); F = np.concatenate(FF); me = K.D.meshes.new(name); me.from_pydata(np.concatenate(VV), [], F); [me.materials.append(m) for m in (bark, leaf)]; me.polygons.foreach_set('material_index', np.concatenate(MM).astype(np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.update(); return me
def tent(K, i, x, y, z, w, d, h, a, wool, wood):
    u, v = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 70)); r = 1 - np.abs(v) ** 1.15; Z = h * r * (.90 + .12 * np.cos(u * 2 * math.pi)) - .06 * np.cos(3 * u * math.pi) * (1 - r) * r + .03 * noise(u * 5 + i, v * 5 + 3, 90 + i, 4) + .22 * (1 - r)
    o = K.grid('tent', u * w / 2 * (1 - .05 * r), v * d / 2 * (1.12 - .10 * r), Z, wool, loc=(x, y, z - .05), rot=(0, 0, a)); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .02
    return [o] + [K.lathe('pole', [(0, 0), (.03, 0), (.026, h + .14), (0, h + .14)], wood, 10, loc=(x + q * w / 2 * math.cos(a), y + q * w / 2 * math.sin(a), z - .05)) for q in (-.94, 0, .94)]
def flame(K, name='flame', col=('#ff5a12', '#ffd27a'), power=9.):
    """A fire's flame: thin torn sheets, brighter below. One mesh to be used many times; its node T moves it."""
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); mp = n.new('ShaderNodeMapping'); mp.name = 'T'; mp.inputs['Scale'].default_value = (5, 5, 1.6); l.new(c.outputs['Object'], mp.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Detail'].default_value = 4; t.inputs['Distortion'].default_value = .6; l.new(mp.outputs[0], t.inputs['Vector']); a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = -.62; a.inputs[2].default_value = .16; l.new(s.outputs['Z'], a.inputs[0]); b = n.new('ShaderNodeMath'); b.operation = 'ADD'; l.new(a.outputs[0], b.inputs[0]); l.new(t.outputs['Fac'], b.inputs[1]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .42; r.inputs['From Max'].default_value = .62; l.new(b.outputs[0], r.inputs[0]); co = n.new('ShaderNodeMix'); co.data_type = 'RGBA'; co.inputs[6].default_value = lin(col[0]); co.inputs[7].default_value = lin(col[1]); l.new(r.outputs[0], co.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = power; l.new(co.outputs[2], e.inputs[0]); tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); fa = n.new('ShaderNodeMath'); fa.operation = 'MULTIPLY'; fa.inputs[1].default_value = .55; l.new(r.outputs[0], fa.inputs[0]); l.new(fa.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs['Surface'])
    V, F = [], []
    for i in range(5):
        a = i * math.pi / 5; q = np.linspace(-1, 1, 14); z = np.linspace(0, 1, 18); X, Z = np.meshgrid(q, z); w = .30 * (1 - Z ** 1.6) * (.55 + .8 * np.sin(np.clip(Z * 2.2 + .35, 0, math.pi))); x, y = X * w, .07 * np.sin(Z * 5 + i); b = len(V) * 14 * 18; V.append(np.stack([x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), Z], -1).reshape(-1, 3)); ii, jj = np.meshgrid(np.arange(17), np.arange(13), indexing='ij'); F.append((np.stack([ii * 14 + jj, ii * 14 + jj + 1, (ii + 1) * 14 + jj + 1, (ii + 1) * 14 + jj], -1)).reshape(-1, 4) + b)
    me = K.D.meshes.new(name); me.from_pydata(np.concatenate(V), [], np.concatenate(F)); me.materials.append(m); me.update(); return me, m
def well(K, fz, stone, wood, rope, rng, x, y, r=.95, h=.62, org=(0, 0), curb=True):
    """An old well: rough stones around a dark hole, two forked posts, a beam, a rope."""
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if m]; z = fz(x, y); X, Y = x + org[0], y + org[1]; O = []
    for lay in range(4):
        for i in range(17): a = (i + .5 * lay) * 2 * math.pi / 17 + rng.normal(0, .03); m = RK[(i + lay) % len(RK)]; s = rng.uniform(.38, .50) / max(m['size']); o = K.add('ws', m, loc=(X + (r + .14) * math.cos(a), Y + (r + .14) * math.sin(a), z + .05 + lay * h / 4), rot=(rng.uniform(-.12, .12), rng.uniform(-.12, .12), a + rng.uniform(-.25, .25))); o.scale = (s, s, s * .85); O.append(o)
    O += [K.lathe('core', [(r, 0), (r, h * .92), (r + .10, h * .97), (r + .24, h * .90), (r + .30, h * .4), (r + .34, -.2)], stone, 90, loc=(X, Y, z)), K.lathe('shaft', [(r, h * .75), (r * .98, -1), (r * .95, -9)], stone, 64, loc=(X, Y, z)), K.lathe('dark', [(0, -8.5), (r, -8.5)], K.mat('welldark', '#020304', .12) if 'welldark' not in K.D.materials else K.D.materials['welldark'], 40, loc=(X, Y, z))]
    for s in (-1, 1): O.append(K.lathe('post', [(0, 0), (.075, 0), (.06, 1.75), (0, 1.76)], wood, 14, loc=(X + s * (r + .42), Y, z - .05), rot=(0, -s * .06, 0)))
    O += [K.lathe('beam', [(0, -r - .7), (.055, -r - .7), (.05, r + .7), (0, r + .7)], wood, 14, loc=(X, Y, z + 1.66), rot=(0, math.pi / 2, 0)), K.lathe('rope', [(.011, 1.62), (.011, -7)], rope, 10, loc=(X + .12, Y, z))] + [K.lathe('coil', [(.058 + .011 * math.cos(q), .011 * math.sin(q)) for q in np.linspace(0, 6.283, 12)], rope, 24, loc=(X + .06 + .021 * i, Y, z + 1.66), rot=(0, math.pi / 2, 0)) for i in range(7)]
    return O
def veil(K, name, w, h, loc, cols, scale=.02, lo=.40, hi=.68, dens=.9, power=1., stretch=(1, 1, .8), rot=(math.pi / 2, 0, 0), fade=.35, glow=None):
    """A hanging veil of dust or smoke that only shines: a flat sheet with moving, folded noise. Nodes: W1, W2 (time), DRIFT (where it has blown to), DENS (how thick). glow: (x, z, radius, how much) a bright place on it, as if the sun stood behind."""
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; N = lambda k, **kw: (lambda x: ([setattr(x, a, b) for a, b in kw.items()], x)[1])(n.new('ShaderNode' + k)); mt = lambda op, a, b, c=None: (lambda x: ([l.new(q, x.inputs[i]) if hasattr(q, 'links') else setattr(x.inputs[i], 'default_value', q) for i, q in enumerate((a, b, c)) if q is not None], x.outputs[0])[1])(N('Math', operation=op))
    c = N('TexCoord'); mp = N('Mapping'); mp.name = 'DRIFT'; l.new(c.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = tuple(scale * q for q in stretch); w1 = N('TexNoise', noise_dimensions='4D'); w1.name = 'W1'; w1.inputs['Scale'].default_value = .9; w1.inputs['Detail'].default_value = 3; l.new(mp.outputs[0], w1.inputs['Vector']); mv = N('Mix', data_type='VECTOR'); mv.inputs[0].default_value = .55; l.new(mp.outputs[0], mv.inputs[4]); l.new(w1.outputs['Color'], mv.inputs[5]); f = N('TexNoise', noise_dimensions='4D'); f.name = 'W2'; f.inputs['Scale'].default_value = 2.6; f.inputs['Detail'].default_value = 9; f.inputs['Roughness'].default_value = .56; l.new(mv.outputs[1], f.inputs['Vector'])
    r = N('MapRange', interpolation_type='SMOOTHERSTEP'); r.inputs['From Min'].default_value = lo; r.inputs['From Max'].default_value = hi; l.new(f.outputs['Fac'], r.inputs[0]); s = N('SeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); up = N('MapRange', interpolation_type='SMOOTHERSTEP'); up.inputs['From Min'].default_value = h; up.inputs['From Max'].default_value = h * fade; zz = mt('ADD', s.outputs['Y'], mt('MULTIPLY', w1.outputs['Fac'], h * .5)); l.new(zz, up.inputs[0]); ex = N('MapRange', interpolation_type='SMOOTHERSTEP'); ex.inputs['From Min'].default_value = w / 2; ex.inputs['From Max'].default_value = w * .33; l.new(mt('ABSOLUTE', s.outputs['X'], None), ex.inputs[0]); d = N('Value'); d.name = 'DENS'; d.outputs[0].default_value = dens; al = mt('MULTIPLY', mt('MULTIPLY', mt('MULTIPLY', r.outputs[0], up.outputs[0]), ex.outputs[0]), d.outputs[0])
    co = N('Mix', data_type='RGBA'); co.inputs[6].default_value = lin(cols[0]); co.inputs[7].default_value = lin(cols[1]); shade = mt('MULTIPLY_ADD', f.outputs['Fac'], 1.6, -.35); pw = mt('MULTIPLY_ADD', f.outputs['Fac'], power * .9, power * .45)
    if glow: g = N('MapRange', interpolation_type='SMOOTHERSTEP'); g.inputs['From Min'].default_value = glow[2]; g.inputs['From Max'].default_value = 0; vm = N('VectorMath', operation='DISTANCE'); vm.inputs[1].default_value = (glow[0], glow[1], 0); l.new(c.outputs['Object'], vm.inputs[0]); l.new(vm.outputs['Value'], g.inputs[0]); shade = mt('ADD', shade, g.outputs[0]); pw = mt('MULTIPLY_ADD', g.outputs[0], glow[3], pw)
    l.new(mt('MINIMUM', shade, 1.), co.inputs[0]); e = N('Emission'); l.new(co.outputs[2], e.inputs[0]); l.new(pw, e.inputs[1]); t = N('BsdfTransparent'); mx = N('MixShader'); l.new(al, mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs['Surface'])
    o = K.grid(name, *np.meshgrid([-w / 2, w / 2], [0., h]), np.zeros((2, 2)), m, loc=loc, rot=rot); o.visible_shadow = False; o.visible_diffuse = False; return o, m
def blow(m, t, drift=(1., 0, 0), k=1.):
    n = m.node_tree.nodes; s = n['DRIFT'].inputs['Scale'].default_value; n['DRIFT'].inputs['Location'].default_value = tuple(-t * d * q for d, q in zip(drift, s)); n['W1'].inputs['W'].default_value = .10 * k * t; n['W2'].inputs['W'].default_value = .16 * k * t
def camera_move(s, u): e = u * u * (3 - 2 * u) * .35 + u * .65; return e, [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]
