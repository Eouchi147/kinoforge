"""The workshop of Small World: a real place as a model on a round board, on a dark table, under one lamp. One unit is half the board; a house is three hundredths high.
Model(b, K) is the Bench of ../made/kit.py (materials, merge, cut, turn, bar, cord, drops) plus the board, the land, the water, the lights of day and night, and Mini: thousands of small solids in one mesh, each point with its own colour, its own moment to rise, and, if it is a window or a lamp, its own moment to light up.
Nobody is drawn: people are small beads or lanterns; where a story of a prophet is told there are not even beads."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D]
_q = importlib.util.spec_from_file_location('small_made_kit', D + '/made/kit.py'); MK = importlib.util.module_from_spec(_q); _q.loader.exec_module(MK); globals().update({k: v for k, v in vars(MK).items() if not k.startswith('__') and k != 'H'})
def rgb(c): return A(lin(c)[:3], float) if isinstance(c, str) else A(c, float)
def rot2(P, a): c, s = math.cos(a), math.sin(a); P = A(P, float); return np.stack([P[..., 0] * c - P[..., 1] * s, P[..., 0] * s + P[..., 1] * c], -1)
def ss(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def nz(x, y, seed=0, o=3): return noise(np.asarray(x, float) + 37.7, np.asarray(y, float) + 11.3, seed, o)  # soft noise, 0 to 1
def way(P, n=80): return spl([(*p, 0) if len(p) == 2 else p for p in P], n)
def near(P, x, y):
    """how far every point (x, y) is from the line P"""
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.full(x.shape, 9.); Q = A(P)[:, :2]
    for a, b in zip(Q[:-1], Q[1:]): v = b - a; t = np.clip(((x - a[0]) * v[0] + (y - a[1]) * v[1]) / (v @ v + 1e-12), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * v[0], y - a[1] - t * v[1]))
    return d
class Mini:
    def __init__(s, seed=1): s.v, s.q, s.t, s.c, s.l, s.a, s.z, s.sq, s.st, s.n, s.g = [], [], [], [], [], [], [], [], [], 0, np.random.default_rng(seed)
    def put(s, V, F, col, z0=0., birth=0., lit=0., soft=False):
        """V points, F faces of four or of three, col one colour or one for each point; z0: where it grows from; lit 0: no light, else the moment of the evening (0 to 1) when it goes on; soft: round, not with edges"""
        V = np.asarray(V, float); n = len(V); F = np.asarray(F); (s.q if F.shape[1] == 4 else s.t).append(F + s.n); (s.sq if F.shape[1] == 4 else s.st).append(np.full(len(F), not soft)); s.v.append(V); s.c.append(np.broadcast_to(rgb(col), (n, 3))); s.l.append(np.full(n, lit, float)); s.a.append(np.full(n, birth, float)); s.z.append(np.full(n, z0, float)); s.n += n; return s
    def tint(s, c, k=.10): c = rgb(c); return np.clip(c * (1 + s.g.normal(0, k)) * (1 + s.g.normal(0, k * .25, 3)), 0, 1)
    def box(s, c, size, ang=0., z=0., col='#c79a63', birth=0., lip=0., lit=0., taper=0., z0=None, top=None):
        """a block standing at c; lip: a flat roof with a low wall round it; taper: how much narrower at the top"""
        w, d, h = size; o = A([(-1, -1), (1, -1), (1, 1), (-1, 1)]) * (w / 2, d / 2); c = A(c[:2], float); z0 = z if z0 is None else z0; col = rgb(col); L = lambda k, y: np.concatenate([rot2(o * k, ang) + c, np.full((4, 1), y)], 1); V = [L(1, z), L(1 - taper, z + h)]; F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        if lip: k = 1 - taper - 2 * lip / min(w, d); V += [L(k, z + h), L(k, z + h - lip * 1.2)]; F += [(4 + i, 4 + (i + 1) % 4, 8 + (i + 1) % 4, 8 + i) for i in range(4)] + [(8 + i, 8 + (i + 1) % 4, 12 + (i + 1) % 4, 12 + i) for i in range(4)] + [(12, 13, 14, 15)]
        else: F += [(4, 5, 6, 7)]
        s.put(np.concatenate(V), F, col, z0, birth, lit)
        if top is not None: s.put(L(1 - taper, z + h + .0004), [(0, 1, 2, 3)], top, z0, birth)
        return s
    def roof(s, c, size, rise, ang=0., z=0., col='#a8482c', birth=0., over=.12, hip=0., z0=None, th=.0022):
        """a pitched roof, its ridge along x; hip 0: two gables, 1: four slopes to a point"""
        w, d = size[0] * (1 + over), size[1] * (1 + over); r = w / 2 * (1 - hip); r = r if hip else w / 2; P = A([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-r, 0, rise), (r, 0, rise)]); V = np.concatenate([P + (0, 0, th), P]); V = np.concatenate([rot2(V[:, :2], ang) + A(c[:2]), V[:, 2:] + z], 1); z0 = z if z0 is None else z0
        s.put(V, [(0, 1, 5, 4), (2, 3, 4, 5), (6, 7, 1, 0), (8, 9, 3, 2), (7, 8, 2, 1), (9, 6, 0, 3), (6, 9, 8, 7)], col, z0, birth); return s.put(V, [(1, 2, 5), (3, 0, 4)], col, z0, birth)
    def curl(s, c, size, rise, ang=0., z=0., col='#4a5358', birth=0., lift=.25, hip=.35, z0=None, n=9, m=6, ridge=None):
        """the hanging roof of old China: hollow slopes, corners that turn up; hip as in roof"""
        w, d = size; u, v = np.linspace(-1, 1, n), np.linspace(0, 1, m); U, V = np.meshgrid(u, v); r = w / 2 * (1 - hip); zz = lambda k: rise * (1 - V) ** 1.7 + rise * lift * np.abs(U) ** 5 * V ** 3; z0 = z if z0 is None else z0; f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]
        for q in (0, 1):
            for sg in (-1, 1): X, Y = ((U * (r + (w / 2 - r) * V), sg * d / 2 * V) if q == 0 else (sg * (r + (w / 2 - r) * V), U * d / 2 * V)); P = np.stack([X, Y, zz(0)], -1).reshape(-1, 3); P = np.concatenate([rot2(P[:, :2], ang) + A(c[:2]), P[:, 2:] + z], 1); s.put(P, f, col, z0, birth, soft=True)
        P = A([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]) * .97; s.put(np.concatenate([rot2(P, ang) + A(c[:2]), np.full((4, 1), z + .0005)], 1), [(0, 3, 2, 1)], '#5a2f22', z0, birth)
        if ridge is not None and r > 0: s.box(c, (2 * r * 1.06, .0035, .004), ang, z + rise - .001, ridge, birth, z0=z0)
        return s
    def lathe(s, c, prof, seg=16, z=0., col='#d8c39a', birth=0., lit=0., z0=None, rot=0., soft=True):
        n = len(prof); a = np.arange(seg) * TAU / seg + rot; P = A(prof, float); V = np.stack([c[0] + np.cos(a)[:, None] * P[None, :, 0], c[1] + np.sin(a)[:, None] * P[None, :, 0], np.broadcast_to(z + P[None, :, 1], (seg, n))], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(seg), np.arange(n - 1), indexing='ij'); k = (i + 1) % seg; return s.put(V, np.stack([i * n + j, k * n + j, k * n + j + 1, i * n + j + 1], -1).reshape(-1, 4), col, z if z0 is None else z0, birth, lit, soft)
    def ball(s, c, r, col='#ffffff', birth=0., lit=0., z0=0., sub=1): V, F = FK.ico(sub); return s.put(V * A(r, float) + A(c, float), F, col, z0, birth, lit, True)
    def part(s, vf, col, birth=0., lit=0., z0=0.): return s.put(vf[0], vf[1], col, z0, birth, lit, True)
    def win(s, c, size, ang, z, w=.0034, h=.0040, n=None, z0=0., birth=0., share=.8, dark='#2a1c12', y=.5, sides=(0, 1, 2, 3)):
        """small windows on the walls of a block; most of them light up in the evening"""
        W, D_, H_ = size
        for q in sides:
            L, off = (W, D_ / 2) if q % 2 == 0 else (D_, W / 2); a = ang + q * math.pi / 2; k = n or max(1, int(L / (w * 2.6)))
            for x in (np.arange(k) - (k - 1) / 2) * L / k: s.box(rot2(A((x, -off - .0003)), a) + A(c[:2]), (w, .0008, h), a, z + H_ * y - h / 2, dark, birth, lit=float(s.g.uniform(.05, .95)) if s.g.random() < share else 0., z0=z0)
        return s
    def make(s, K, name, mat, par=None):
        V = np.concatenate(s.v); s.V, s.Z, s.A_ = V.astype(np.float32), np.concatenate(s.z).astype(np.float32), np.concatenate(s.a).astype(np.float32); q = np.concatenate(s.q) if s.q else np.zeros((0, 4), int); t = np.concatenate(s.t) if s.t else np.zeros((0, 3), int); m = K.D.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co', s.V.reshape(-1)); m.loops.add(q.size + t.size); m.loops.foreach_set('vertex_index', np.concatenate([q.reshape(-1), t.reshape(-1)]).astype(np.int32)); m.polygons.add(len(q) + len(t)); m.polygons.foreach_set('loop_start', np.concatenate([np.arange(len(q)) * 4, q.size + np.arange(len(t)) * 3]).astype(np.int32)); m.update(calc_edges=True); a = m.attributes.new('sharp_face', 'BOOLEAN', 'FACE'); a.data.foreach_set('value', np.concatenate(s.sq + s.st))
        a = m.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([np.concatenate(s.c), np.ones((len(V), 1))], 1).reshape(-1).astype(np.float32)); a = m.attributes.new('lit', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.concatenate(s.l).astype(np.float32)); s.o = K.add(name, m, mat, par=par); return s
    def rise(s, t, d=.75, down=None):
        """every piece grows out of the ground at its own moment; down (a time): and sinks back"""
        k = np.clip((t - s.A_) / d, 0, 1); k = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2; k = np.clip(k, 0, 1.2)
        if down is not None: q = np.clip((t - down) / 1.6, 0, 1); k = k * (1 - q * q * (3 - 2 * q))
        v = s.V.copy(); v[:, 2] = np.where(k > .002, s.Z + (v[:, 2] - s.Z) * k, -.5); s.o.data.vertices.foreach_set('co', v.reshape(-1)); s.o.data.update()
class Model(MK.Bench):
    def lit_(s, m, em='#ffab47', attr=True):
        """makes a material whose points light up in the evening, one after the other"""
        n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; v = n.new('ShaderNodeValue'); v.name = 'NIGHT'; a = n.new('ShaderNodeAttribute'); a.attribute_name = 'lit'; r = n.new('ShaderNodeMath'); r.operation = 'SUBTRACT'; l.new(v.outputs[0], r.inputs[0]); l.new(a.outputs['Fac'], r.inputs[1]); q = n.new('ShaderNodeMapRange'); q.inputs[2].default_value = .04; l.new(r.outputs[0], q.inputs[0]); g = n.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .001; l.new(a.outputs['Fac'], g.inputs[0]); x = n.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; l.new(q.outputs[0], x.inputs[0]); l.new(g.outputs[0], x.inputs[1]); y = n.new('ShaderNodeMath'); y.name = 'POWER'; y.operation = 'MULTIPLY'; y.inputs[1].default_value = 7.; l.new(x.outputs[0], y.inputs[0]); l.new(y.outputs[0], p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value = lin(em); s.LIT = getattr(s, 'LIT', []) + [m]; return m
    def mini(s, name='mini', rough=.85, bump=(90, .35, .0012), speck=.22, em='#ffab47', **kw):
        """the paint of the small solids: every point has its own colour"""
        if name in s.M: return s.M[name]
        def f(N, L, p): a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 55; t.inputs['Detail'].default_value = 6; r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - speck; r.inputs[4].default_value = 1 + speck; c = N.new('ShaderNodeTexCoord'); L.new(c.outputs['Object'], t.inputs['Vector']); L.new(t.outputs['Fac'], r.inputs[0]); x = N.new('ShaderNodeVectorMath'); x.operation = 'SCALE'; L.new(a.outputs['Color'], x.inputs[0]); L.new(r.outputs[0], x.inputs['Scale']); L.new(x.outputs[0], p.inputs['Base Color'])
        s.M[name] = s.lit_(s.K.mat('mini_' + name, '#ffffff', rough, bump=bump, tex=f, **kw), em); return s.M[name]
    def night(s, k, power=7.):
        for m in getattr(s, 'LIT', []): m.node_tree.nodes['NIGHT'].outputs[0].default_value = k * 1.06; m.node_tree.nodes['POWER'].inputs[1].default_value = power
    def ground(s, tex='sand_01', size=.35, rough=.95, bump=1.):
        """a photographed surface whose colour comes from the land"""
        n_ = 'land' + tex
        if n_ in s.M: return s.M[n_]
        AS = D + '/assets/' + tex
        def f(N, L, p):
            c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; L.new(c.outputs['Object'], mp.inputs[0]); im = {}
            for k in ('diff', 'disp'):
                if os.path.exists(f'{AS}/{k}.jpg'): t = N.new('ShaderNodeTexImage'); t.image = s.D.images.load(f'{AS}/{k}.jpg', check_existing=True); t.projection = 'BOX'; t.projection_blend = .2; t.image.colorspace_settings.name = 'Non-Color'; L.new(mp.outputs[0], t.inputs[0]); im[k] = t
            b = N.new('ShaderNodeRGBToBW'); L.new(im['diff'].outputs[0], b.inputs[0]); a_ = np.empty(len(im['diff'].image.pixels), np.float32); im['diff'].image.pixels.foreach_get(a_); me = float(a_.reshape(-1, 4)[:, :3].mean()); r = N.new('ShaderNodeMath'); r.operation = 'DIVIDE'; r.inputs[1].default_value = me; L.new(b.outputs[0], r.inputs[0]); a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; x = N.new('ShaderNodeVectorMath'); x.operation = 'SCALE'; L.new(a.outputs['Color'], x.inputs[0]); L.new(r.outputs[0], x.inputs['Scale']); L.new(x.outputs[0], p.inputs['Base Color'])
            if 'disp' in im: q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = min(1, .7 * bump); q.inputs['Distance'].default_value = size * .02 * bump; L.new(im['disp'].outputs[0], q.inputs['Height']); L.new(q.outputs[0], p.inputs['Normal'])
        s.M[n_] = s.K.mat(n_, '#ffffff', rough, tex=f); return s.M[n_]
    def table(s, land=lambda x, y: 0 * x, col=lambda x, y, z: '#c9a878', R=1., tex='sand_01', size=.35, rim='dark', top='leather', c='#6e4a38', night='#8fb0ff', n=(170, 420), warm='#ffe2b8', bump=1.):
        """the table, the round board, the land on it (land: height at x, y; col: its colour, one or one for each point), and the lights"""
        K = s.K; s.R, s.land = R, land; s.dust, s.L = [], {}; w_ = K.world('#a8b2c8', .05); N, L_ = w_.node_tree.nodes, w_.node_tree.links; q_ = N.new('ShaderNodeBackground'); q_.inputs[0].default_value = lin('#0d0a08'); q_.inputs[1].default_value = .6; lp, mx = N.new('ShaderNodeLightPath'), N.new('ShaderNodeMixShader'); L_.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L_.new(N['Background'].outputs[0], mx.inputs[1]); L_.new(q_.outputs[0], mx.inputs[2]); L_.new(mx.outputs[0], N['World Output'].inputs[0]); s.TB = K.grid('table', *np.meshgrid(np.linspace(-9, 9, 2), np.linspace(-9, 9, 2)), np.full((2, 2), -.085), tile(K, 'tb', dict(leather='brown_leather', wood='dark_wood', oak='wood_table_worn')[top], dict(leather=.55, wood=1.1, oak=1.2)[top], c, .42, .7, coat=.12)); s.turn('board', [(0, -.0845), (R + .004, -.0845), (R + .010, -.079), (R + .010, -.012), (R + .004, -.006), (R - .004, -.006), (R - .004, -.05), (0, -.05)], rim, 220)
        r, a = np.meshgrid(np.r_[np.linspace(0, R - .006, n[0]), R - .0045, R - .0045], np.linspace(0, TAU, n[1] + 1)); X, Y = r * np.cos(a), r * np.sin(a); Z = np.asarray(land(X, Y), float) * np.ones(X.shape); Z[:, -1] = -.045; o = K.grid('land', X, Y, Z, s.ground(tex, size, bump=bump)); C = col(X, Y, Z) if callable(col) else col; C = np.broadcast_to(rgb(C) if isinstance(C, str) else C, X.shape + (3,)); at_ = o.data.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at_.data.foreach_set('color', np.concatenate([C, np.ones(X.shape + (1,))], -1).reshape(-1).astype(np.float32)); s.O = o
        P = lambda *q, **k: K.area(*q, **k); s.L = dict(key=P((-2.3, 1.5, 1.75), (0, 0, 0), .42, 175, warm), fill=P((1.6, -1.6, 2.4), (0, 0, 0), 1.6, 26, '#a9c3e6'), moon=P((1.2, 1.9, 2.2), (0, 0, 0), .8, 0, night)); [(setattr(o_, 'visible_camera', False), setattr(o_.data, 'spread', 1.9), setattr(o_, 'visible_glossy', o_ is not s.L['fill'] and o_ is not s.L['moon'])) for o_ in s.L.values()]; s.W0 = K.b.context.scene.world; return s
    def sky(s, day=1., night=0., low=0., side=0., lamps=None, power=7., col=None):
        """day: how strong the lamp over the table is; low 0 to 1: it sinks and turns gold; side: it walks round (radians); night: moonlight and the small windows"""
        import mathutils; a = math.atan2(1.5, -2.3) + side; e = math.radians(33 * (1 - low) + 5 * low); d = 3.25; p = mathutils.Vector((d * math.cos(e) * math.cos(a), d * math.cos(e) * math.sin(a), d * math.sin(e))); k = s.L['key']; k.location = p; k.rotation_euler = (-p).to_track_quat('-Z', 'Y').to_euler(); g = rgb('#ffe2b8') * (1 - low) + rgb('#ff9a4a') * low if col is None else rgb(col); k.data.color = tuple(g); k.data.energy = 140 * day * (1 - .45 * low); k.visible_glossy = day > .15; s.L['fill'].data.energy = 26 * day * (1 - .3 * low) + 1.6; s.L['moon'].data.energy = 20 * night; s.W0.node_tree.nodes['Background'].inputs[1].default_value = .03 + .13 * day * (1 - .4 * low) + .05 * night; s.night(night if lamps is None else lamps, power)
    def sea(s, z, R=None, c='#1d4a55', c2='#2f7a80', w=.0016, scale=26., loc=(0, 0), rough=.08):
        """water at the height z; flow(t) lets its small waves move"""
        K = s.K; h = []
        def f(N, L, p):
            c_ = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(c_.outputs['Object'], mp.inputs[0]); h.append(mp); t = N.new('ShaderNodeTexNoise'); t.noise_dimensions = '4D'; h.append(t); t.inputs['Scale'].default_value = scale; t.inputs['Detail'].default_value = 4; L.new(mp.outputs[0], t.inputs['Vector']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = w; L.new(t.outputs['Fac'], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal']); q = N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 3.; L.new(c_.outputs['Object'], q.inputs['Vector']); m = N.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.inputs[6].default_value = lin(c); m.inputs[7].default_value = lin(c2); L.new(q.outputs['Fac'], m.inputs[0]); L.new(m.outputs[2], p.inputs['Base Color'])
        R = R or s.R - .0055; o = K.lathe('sea', [(0, 0), (R, 0), (R, -.02)], K.mat('sea%d' % len(s.M), c, rough, tex=f, Coat_Weight=.6, Specular_IOR_Level=.6), 220, loc=(*loc, z)); s.M['sea%d' % len(s.M)] = o.active_material
        def flow(t, v=(.004, .002)): h[0].inputs['Location'].default_value = (v[0] * t, v[1] * t, 0); h[1].inputs['W'].default_value = t * .35
        s.flows = getattr(s, 'flows', []) + [flow]; return o, flow
    def wipe(s, a, b, on='#e9dab8', ink='#23170e', rtl=True, tint=1.):
        """a written page of made/img/ that is being written: drawing a, then drawing b from one side to the other; put(k) with k from 0 to 1"""
        K = s.K; h = []
        def f(N, L, p):
            I = [s.D.images.load(f'{MK.H}/img/{n}.png', check_existing=True) for n in (a, b)]; T = []
            for im in I: t = N.new('ShaderNodeTexImage'); t.image = im; t.extension = 'EXTEND'; T.append(t)
            c = N.new('ShaderNodeTexCoord'); x = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['UV'], x.inputs[0]); g = N.new('ShaderNodeMath'); g.operation = 'GREATER_THAN' if rtl else 'LESS_THAN'; g.inputs[1].default_value = 1.; h.append(g); L.new(x.outputs[0], g.inputs[0]); m = N.new('ShaderNodeMix'); L.new(g.outputs[0], m.inputs[0]); L.new(T[0].outputs[0], m.inputs[2]); L.new(T[1].outputs[0], m.inputs[3]); q = N.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.inputs[6].default_value = lin(on); q.inputs[7].default_value = lin(ink); L.new(m.outputs[0], q.inputs[0]); L.new(q.outputs[2], p.inputs['Base Color'])
        m = K.mat('wipe' + a + b, on, .85, tex=f, bump=(60, .12, .002))
        def put(k): h[0].inputs[1].default_value = (1 - k) if rtl else k
        return m, put
    # ---- growing things, shared meshes set out many times
    def kind(s, k):
        """a small tree of its kind; the foot at the origin, one unit high"""
        n = 'kind_' + k
        if n in s.D.meshes: return s.D.meshes[n]
        q = np.random.default_rng(len(k) * 7 + 1); m = Mini(3); leaf = dict(tree='#4d6b2f', olive='#76855a', cypress='#2f4a2c', palm='#5f7a34', bush='#5b7436', dwarf='#3f5f3a', plane='#5c7a34', thorn='#8a8a55')[k]; bark = '#5b4330'
        if k == 'palm':
            m.part(tube([(0, 0, 0), (.03, 0, .35), (.02, .01, .72)], (.045, .032, .028), 7), bark)
            for i in range(13):
                a = i * TAU / 13 + .2 * (i % 2); u = np.linspace(0, 1, 7); r = .46 * u; z = .72 + .20 * np.sin(u * 2.5) - .30 * u ** 2.2 + .05 * (i % 3); w = .062 * np.sin(math.pi * np.minimum(1, .15 + u * .88)) + .004; e = A((math.cos(a), math.sin(a), 0)); f = A((-math.sin(a), math.cos(a), 0)); C = e[None] * r[:, None] + A((.02, .01, 0)) + A((0, 0, 1))[None] * z[:, None]; V = np.stack([C - f * w[:, None] - (0, 0, .03), C, C + f * w[:, None] - (0, 0, .03)], 1).reshape(-1, 3); m.put(V, [(3 * j + b, 3 * j + b + 1, 3 * j + b + 4, 3 * j + b + 3) for j in range(6) for b in (0, 1)], m.tint(leaf, .14))
        elif k == 'cypress': [m.ball((0, 0, z), (r, r, .13), m.tint(leaf, .1), sub=2) for z, r in ((.16, .10), (.30, .125), (.46, .12), (.62, .10), (.76, .075), (.90, .045))]; m.part(tube([(0, 0, 0), (0, 0, .1)], .03, 6), bark)
        else:
            H_, R_, N_ = dict(tree=(.62, .30, 16), olive=(.55, .32, 14), bush=(.40, .42, 12), dwarf=(.66, .30, 10), plane=(.66, .36, 20), thorn=(.70, .40, 10))[k]; k != 'bush' and m.part(tube([(0, 0, 0), (.02, .01, H_ * .5), (-.01, .0, H_)], (.05, .038, .025), 7), bark)
            for i in range(N_): v = q.normal(0, 1, 3); v /= np.linalg.norm(v); v[2] = abs(v[2]) * (.35 if k in ('thorn', 'dwarf') else .75) - .1; r = R_ * q.uniform(.34, .52); V, F = FK.ico(1); m.put(V * (1 + q.normal(0, .10, (len(V), 1))) * (r, r, r * (.45 if k in ('thorn', 'dwarf') else .8)) + v * R_ * .72 + (0, 0, H_), F, m.tint(leaf, .13))
        me = m.make(s.K, 'tmpk', s.mini('leafy', .9, (30, .6, .01), .35)); d = me.o.data; d.name = n; s.D.objects.remove(me.o); return d
    def grow(s, k, P, size=.05, jit=.25, z=None, par=None, seed=2):
        """trees of one kind at the points P (x, y); returns them"""
        g = np.random.default_rng(seed); d = s.kind(k); O = []
        for p in P: h = size * (1 + g.uniform(-jit, jit)); o = s.K.add('tr_' + k, d, loc=(p[0], p[1], (float(s.land(A(p[0]), A(p[1]))) if z is None else z) - .001), rot=(g.normal(0, .05), g.normal(0, .05), g.uniform(0, 6.28)), par=par); o.scale = (h, h, h * (1 + g.uniform(-.1, .1))); O.append(o)
        return O
    def scatter(s, n, ok, R=None, gap=0., seed=5):
        """n places on the board where ok(x, y) is true, none closer than gap to another"""
        g = np.random.default_rng(seed); R = R or s.R * .97; P = []; k = 0
        while len(P) < n and k < 400:
            k += 1; Q = g.uniform(-R, R, (max(64, n), 2)); Q = Q[np.hypot(*Q.T) < R]; Q = Q[np.asarray(ok(Q[:, 0], Q[:, 1]), bool)]
            for q in Q:
                if len(P) >= n: break
                if gap and P and min(np.hypot(*(A(P) - q).T)) < gap: continue
                P.append(q)
        return A(P)
    # ---- things that move over the board
    def drops(s, n, r, mat, sub=1, stretch=1.):
        """n small balls in one piece; put(P, k) moves the first len(P) of them (k: size of each), the others are gone; every shot begins without any"""
        V, F = FK.ico(sub); V = V * (r, r, r * stretch); P0 = np.tile((0., 0., -30.), (n, 1)); o = s.merge('drops', [(V + p, F) for p in P0], s.m(mat) if isinstance(mat, str) else mat); s.puts = getattr(s, 'puts', [])
        def put(P, k=1.): P = A(P, float).reshape(-1, 3)[:n]; q = np.zeros(n); q[:len(P)] = np.broadcast_to(np.asarray(k, float), (len(P),) if np.ndim(k) == 0 or len(np.atleast_1d(k)) == 1 else np.shape(k))[:len(P)]; Q = P0.copy(); Q[:len(P)] = P; Q = np.where(q[:, None] > .001, Q, P0); o.data.vertices.foreach_set('co', (V[None] * q[:, None, None] + Q[:, None]).reshape(-1).astype(np.float32)); o.data.update()
        s.puts.append((put, P0)); return put
    def rest(s, *more):
        """remembers how everything stands; base(t) puts it back, lets the water move, turns the small lights off and hides what stands in more"""
        b0 = MK.Bench.rest(s); F = getattr(s, 'flows', [])
        def base(t): b0(t); [f(t) for f in F]; [show_(o, False) for o in more]; s.night(0)
        return base
    def beads(s, n, r=.0045, c='#f4ead6', lit=False): return s.drops(n, r, s.K.mat('bd' + c, c, .5) if not lit else s.K.mat('bl' + c, c, .5, emit=9))
    def cloud(s, loc, size=(.16, .10, .06), c='#d9dadb', par=None, seed=3, n=60, wire=True):
        """a cloud of cotton wool on a wire"""
        q = np.random.default_rng(seed); e = s.K.empty('cloud', loc, par); d = FK.ball(q, n) * q.uniform(.2, 1, (n, 1)) ** .5; V = []; T = []; m = s.K.mat('cot' + c, c, 1., Sheen_Weight=.9, Subsurface_Weight=.35, Subsurface_Radius=(.02, .02, .02), bump=(70, .7, .006))
        P = [egg(tuple(v * size), tuple(A((.30, .30, .34)) * size[0] * q.uniform(.6, 1.1) * (1 - .35 * abs(v[0])))) for v in d]; s.merge('cl', P, m, par=e); N_ = A([v * size * 1.15 for v in d]); s.merge('cf', [FK.fuzz(np.repeat(A([v * size for v in d]), 90, 0) + (g_ := FK.ball(q, n * 90)) * size[0] * .24, g_, size[0] * .055, size[0] * .0022, q, wild=1.6)], m, par=e); wire and s.bar('wi', (0, 0, size[2] * .8), (0, 0, 2.2), .0005, 'steel', 6, e); return e
    def rain(s, n=120, r=.0011, c='#8fa3ad', emit=.05):
        """threads of rain: put(t, x, y, radius, from height, to height)"""
        q = np.random.default_rng(4); U = q.random((n, 4)); pu = s.drops(n, r, s.K.mat('rain%g' % emit, c, .1, emit=emit), 1, 9.)
        def put(t, x, y, R, z1, z0=0., v=1.5, k=1.): a = U[:, 0] * TAU; d = R * np.sqrt(U[:, 1]); f = (U[:, 2] + t * v / max(.05, z1 - z0) * (.85 + .3 * U[:, 3])) % 1.; pu(np.stack([x + d * np.cos(a), y + d * np.sin(a), z1 + (z0 - z1) * f], 1), (U[:, 3] < k) * 1.)
        return put
    def camel(s, par=None, loc=(0, 0, 0), rot=0., k=.06, load='#a3402c', lamp=True, glow=0.):
        """a camel with its load and a lantern; k: its height; glow: the strength of a real light in the lantern"""
        if 'camelm' not in s.D.meshes:
            m = Mini(8); f, g = '#c79a63', '#b08350'; [m.part(p, f) for p in (egg((0, 0, .60), (.30, .125, .15)), egg((-.02, 0, .76), (.15, .10, .14)), tube([(.26, 0, .62), (.38, 0, .58), (.46, 0, .72), (.50, 0, .92)], (.085, .070, .055, .045), 9), egg((.56, 0, .95), (.095, .045, .048)), egg((.64, 0, .925), (.045, .036, .032)))]; [m.part(tube([(x, y, .60), (x + .01, y, .32), (x, y, 0)], (.055, .028, .024), 7), g) for x in (-.21, .20) for y in (-.075, .075)]; m.part(tube([(-.29, 0, .66), (-.35, 0, .56), (-.35, 0, .42)], .012, 5), g); [m.part(egg((.52, y, 1.0), (.012, .012, .028)), g) for y in (-.03, .03)]; me = m.make(s.K, 'camelm_', s.mini('hide', .95, (40, .4, .004), .12, Sheen_Weight=.4)); me.o.data.name = 'camelm'; s.D.objects.remove(me.o)
        e = s.K.empty('camel', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; s.K.add('ca', s.D.meshes['camelm'], par=e); c = s.K.mat('ld' + load, load, .9, Sheen_Weight=.4); s.merge('lo', [egg((-.02, y, .60), (.15, .085, .15)) for y in (-.15, .15)] + [egg((-.02, 0, .87), (.17, .15, .04))], c, par=e)
        if lamp: s.merge('ll', [egg((.10, -.22, .42), (.030, .030, .042))], s.K.mat('lant', '#ffc05e', 1, emit=11), par=e)
        if glow: s.L['cam%d' % len(s.L)] = s.K.point((.10, -.32, .42), glow, '#ffb050', .004, par=e)
        return e
    def boat(s, par=None, loc=(0, 0, 0), rot=0., k=.10, sail='#f1e6cc', hull='#5b3a22', kind='dhow', lamp=True):
        """a sailing boat, its bow along +x; k: its length"""
        e = s.K.empty('boat', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; u = np.linspace(-1, 1, 17); w = .13 * np.sqrt(np.clip(1 - .97 * np.abs(u) ** 2.4, 0, 1)); z = .10 + .09 * u ** 2 + (.05 * (u > .5) * (u - .5) * 2 if kind == 'dhow' else 0); P = [(.5 * a, sg * b * q, c * y) for a, b, c in zip(u, w, z) for sg, q, y in ((-1, 1, 1), (-1, .7, .3), (0, 0, -.35), (1, .7, .3), (1, 1, 1), (1, .85, .92), (0, 0, .45), (-1, .85, .92))]; n = 8; s.K.mesh('hull', P, [(n * i + j, n * i + (j + 1) % n, n * i + n + (j + 1) % n, n * i + n + j) for i in range(16) for j in range(n)], s.K.mat('hl' + hull, hull, .6), par=e)
        ma = s.m('oak'); cl = s.K.mat('sl' + sail, sail, .85, Sheen_Weight=.3, bump=(18, .3, .01)); U, V = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 1, 14))
        if kind == 'dhow': s.bar('mast', (.05, 0, .05), (.08, 0, .62), .010, ma, 8, e); s.bar('yard', (.42, 0, .20), (-.30, 0, .98), .008, ma, 8, e); a, b, c = A((.42, 0, .20)), A((-.30, 0, .98)), A((-.36, .02, .20)); X = (a + (b - a) * U[..., None]) * (1 - V[..., None]) + (a + (c - a) * U[..., None]) * V[..., None]; X[..., 1] += .10 * np.sin(U * math.pi) * np.sin(V * math.pi); s.K.grid('sail', X[..., 0], X[..., 1], X[..., 2], cl, par=e)
        elif kind == 'junk':
            for x, h, w_ in ((.18, .62, .26), (-.18, .50, .20)): s.bar('mast', (x, 0, .05), (x, 0, h + .1), .011, ma, 8, e); s.K.grid('sail', x - w_ * .35 + w_ * U, .015 + .04 * np.sin(U * math.pi), .16 + h * V * (.86 + .22 * U), cl, par=e); [s.bar('rib', (x - w_ * .35, .012, .16 + h * v * .86), (x + w_ * .65, .012, .16 + h * v * 1.08), .005, ma, 6, e) for v in np.linspace(.02, 1, 6)]
        elif kind == 'row': pass
        if lamp: s.bar('lp', (-.40, 0, .12), (-.42, 0, .30), .006, ma, 6, e); s.merge('ll', [egg((-.42, 0, .32), (.024, .024, .034))], s.K.mat('lant', '#ffc05e', 1, emit=11), par=e)
        return e
    def bird(s, par=None, loc=(0, 0, 0), k=.05, c='#8a5f3c', belly='#e9dcc4', wire=True):
        """a small bird, its head along +x; flap(a) lifts the wings"""
        e = s.K.empty('bird', loc, par); e.scale = (k,) * 3; m, w = s.K.mat('bi' + c, c, .8, Sheen_Weight=.5), s.K.mat('bb' + belly, belly, .8, Sheen_Weight=.5); s.merge('bo', [egg((0, 0, 0), (.30, .13, .13)), egg((.27, 0, .08), (.105, .095, .095)), tube([(-.24, 0, .02), (-.42, 0, .04), (-.60, 0, .05)], (.07, .05, .06), 8)], m, par=e); s.merge('be', [egg((.05, 0, -.045), (.23, .11, .10))], w, par=e); s.merge('bk', [tube([(.36, 0, .075), (.45, 0, .065)], (.022, .002), 8)], s.m('#3a2a1c'), par=e); W = []
        for sg in (-1, 1): q = s.K.empty('wi', (.06, sg * .09, .06), e); U, V = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 1, 6)); s.K.grid('wg', .16 - .34 * V * (1 - .55 * U ** 2) - .20 * U ** 2, sg * .62 * U, .03 * np.sin(U * 3) - .02 * V, m, par=q); W.append(q)
        wire and s.bar('wr', (0, 0, .1), (0, 0, 60), .010, 'steel', 6, e)
        def flap(a): [setattr(q, 'rotation_euler', (sg * a, 0, 0)) for q, sg in zip(W, (-1, 1))]
        return e, [lambda a: [setattr(q, 'rotation_euler', (sg * a, 0, 0)) for q, sg in zip(W, (1, -1))]][0]
def town(M, W, ok, z=lambda x, y: 0 * x, cell=.034, R=.95, size=(.70, .98), h=(.014, .034), cols=('#c79a63', '#d2a873', '#b98a55', '#dab783'), style='flat', turn=None, skip=.06, birth=None, seed=4, wins=True, roofs=('#a8482c', '#b85a38', '#95402a'), lanes=(5, 6), centre=(0, 0), up=.22):
    """a town: houses on a grid that is bent by turn(x, y), wherever ok(x, y); lanes: every so many houses a street stays free; returns where the houses stand (x, y, w, d, h, angle)"""
    g = np.random.default_rng(seed); n = int(2 * R / cell) + 2; H_ = []
    for i in range(-n // 2, n // 2 + 1):
        for j in range(-n // 2, n // 2 + 1):
            if lanes and (i % lanes[0] == 0 or j % lanes[1] == 0) and g.random() < .96: continue
            x, y = centre[0] + i * cell, centre[1] + j * cell; a = float(turn(x, y)) if turn else 0.; x, y = x + g.normal(0, .05) * cell + cell * .5 * math.sin(3 * y + seed), y + g.normal(0, .05) * cell + cell * .5 * math.sin(3 * x + 2 * seed)
            if math.hypot(x - centre[0], y - centre[1]) > R or g.random() < skip or not bool(ok(A(x), A(y))): continue
            w, d = cell * g.uniform(*size), cell * g.uniform(*size); q = float(h[0] + (h[1] - h[0]) * g.random() ** 1.6); a += g.normal(0, .04); b = birth(x, y) + .5 * g.random() if birth else 0.; z_ = float(z(A(x), A(y))) - .002; c = M.tint(cols[int(g.integers(len(cols)))], .07); H_.append((x, y, w, d, q, a, z_))
            if style == 'flat':
                M.box((x, y), (w, d, q), a, z_, c, b, lip=.0014)
                if g.random() < up: M.box((x + g.uniform(-.2, .2) * w, y + g.uniform(-.2, .2) * d), (w * .5, d * .5, q * .4), a, z_ + q - .0012, c, b + .12, lip=.0011, z0=z_)
            elif style == 'red': r = a + (math.pi / 2 if d > w else 0); L, T = max(w, d), min(w, d); M.box((x, y), (L, T, q), r, z_, c, b); M.roof((x, y), (L, T), T * g.uniform(.34, .46), r, z_ + q - .0004, M.tint(roofs[int(g.integers(len(roofs)))], .09), b + .1, hip=g.choice([0, .45]), z0=z_)
            elif style == 'grey': r = a + (math.pi / 2 if d > w else 0); L, T = max(w, d), min(w, d); M.box((x, y), (L * .92, T * .86, q * .7), r, z_, c, b); M.curl((x, y), (L * 1.08, T * 1.14), T * .42, r, z_ + q * .7 - .0005, M.tint(roofs[int(g.integers(len(roofs)))], .09), b + .1, .10, .12, z_, 5, 4)
            elif style == 'reed': M.box((x, y), (w, d, q * .7), a, z_, c, b); M.roof((x, y), (w, d), q * .7, a, z_ + q * .7 - .0005, M.tint(roofs[int(g.integers(len(roofs)))], .09), b + .1, .28, .6, z_)
            if wins: W.win((x, y), (w, d, q) if style in ('flat', 'red') else (w * .92, d * .86, q * .7), a if style in ('flat', 'reed') else (r if style != 'flat' else a), z_, .0036, .0044, share=.55, birth=b + .2, z0=z_) if style in ('flat', 'reed') else W.win((x, y), (L, T, q) if style == 'red' else (L * .92, T * .86, q * .7), r, z_, .0036, .0044, share=.55, birth=b + .2, z0=z_)
    return H_
def wall(M, P, h=.03, th=.012, col='#c08a52', merlon=.012, birth=lambda i: 0., z=lambda x, y: 0 * x):
    """a wall along the line P with its teeth"""
    P = A(P)[:, :2]
    for i, (a, b) in enumerate(zip(P[:-1], P[1:])):
        d = b - a; L = float(np.hypot(*d)); g = math.atan2(d[1], d[0]); c = (a + b) / 2; z_ = float(z(A(c[0]), A(c[1]))) - .003; M.box(c, (L * 1.04, th, h + .003), g, z_, M.tint(col, .04), birth(i)); k = max(1, int(L / merlon))
        for x in (np.arange(k) - (k - 1) / 2) * L / k: q = rot2(A((x, -th * .36)), g) + c; M.box(q, (L / k * .55, th * .26, .0050), g, z_ + h + .0028, col, birth(i) + .08, z0=z_)
def comb(w, h, n, a=.36, spring=.45, k=1.):
    """a wall with n round arches, open below"""
    P = [(-w / 2, 0), (-w / 2, h), (w / 2, h), (w / 2, 0)]; s = w / n; r = s * a
    for i in range(n): x = w / 2 - s * (i + .5); P += [(x + r, 0), (x + r, h * spring)] + [(x + r * math.cos(q), h * spring + k * r * math.sin(q)) for q in np.linspace(0, math.pi, 12)[1:-1]] + [(x - r, h * spring), (x - r, 0)]
    return P
def cap(r, k=1., n=10): return [(r * math.cos(a), r * k * math.sin(a)) for a in np.linspace(0, math.pi / 2, n)]  # a dome, half round
def onion(r, h, n=16): t = np.linspace(0, 1, n); return [(r * (1 + .16 * math.sin(math.pi * min(1, x * 1.9))) * (1 - x ** 2.4) ** .62 if x < 1 else 0, h * x) for x in t]
def tent(M, c, size=(.06, .045), h=.026, ang=0., z=0., col='#3b2a20', birth=0., glow=True, z0=None):
    """a low tent of woven hair, open in front, a small light inside"""
    w, d = size; n = 9; u, v = np.linspace(-1, 1, n), np.linspace(0, 1, 7); U, V = np.meshgrid(u, v); sag = .82 + .18 * np.abs(U) ** 2; f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(6) for i in range(n - 1)]; z0 = z if z0 is None else z0
    for sg in (-1, 1): Y = sg * d * .5 * (V ** (1.25 if sg > 0 else .8)); Z = h * sag * (1 - (V ** 1.3 if sg > 0 else .42 * V)); P = np.stack([U * w / 2 * (1 + .1 * V), Y, Z], -1).reshape(-1, 3); M.put(np.concatenate([rot2(P[:, :2], ang) + A(c[:2]), P[:, 2:] + z], 1), f, col, z0, birth, soft=True)
    for x in (-.46, 0, .46): M.box(rot2(A((x * w, -d * .5)), ang) + A(c[:2]), (.0012, .0012, h * .52), ang, z, '#6d4e33', birth, z0=z0)
    glow and M.ball((*(rot2(A((w * .18, d * .05)), ang) + A(c[:2])), z + h * .32), h * .11, '#ffcf8a', birth, float(M.g.uniform(.05, .5)), z0)
def kaaba(M, c, k=1., ang=0., z=0., birth=0.):
    """the Kaaba: a plain black cube, a gold band, a gold door; k: its height"""
    w, d = .88 * k, .78 * k; M.box(c, (w * 1.06, d * 1.06, .035 * k), ang, z, '#cfc7b8', birth); M.box(c, (w, d, k), ang, z, '#0b0a0b', birth); M.box(c, (w * 1.006, d * 1.006, .075 * k), ang, z + .70 * k, '#d9a640', birth, z0=z); M.box(rot2(A((-.24 * w, -d / 2 - .004 * k)), ang) + A(c[:2]), (.15 * k, .02 * k, .26 * k), ang, z + .17 * k, '#d9a640', birth, z0=z)
def mud(s, name, dry='#b07a42', wet='#6b4224', bump=(140, .8, .0016), fine=22.):
    """mud: light where it is dry, dark and shining where it is new. H: up to which height it is new; R: how far the rain has reached from a point"""
    h = {}
    def f(N, L, p):
        g = N.new('ShaderNodeNewGeometry'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sx.inputs[0]); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = fine; t.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], t.inputs['Vector'])
        def m(op, a, b=None): q = N.new('ShaderNodeMath'); q.operation = op; [L.new(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((a, b)) if v is not None]; return q.outputs[0]
        def val(k, v): q = N.new('ShaderNodeValue'); q.outputs[0].default_value = v; h[k] = q.outputs[0]; return q.outputs[0]
        n = m('MULTIPLY', m('SUBTRACT', t.outputs['Fac'], .5), val('N', .05)); a = m('DIVIDE', m('ADD', m('SUBTRACT', val('H', -9.), sx.outputs[2]), n), val('S', .010)); d = N.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; c = N.new('ShaderNodeCombineXYZ'); h['P'] = c; L.new(g.outputs['Position'], d.inputs[0]); L.new(c.outputs[0], d.inputs[1]); b = m('DIVIDE', m('ADD', m('SUBTRACT', val('R', -9.), d.outputs['Value']), n), h['S']); k = N.new('ShaderNodeClamp'); L.new(m('MAXIMUM', a, b), k.inputs[0])
        v = N.new('ShaderNodeMapRange'); v.inputs[1].default_value, v.inputs[2].default_value, v.inputs[3].default_value, v.inputs[4].default_value = .3, .7, .80, 1.16; L.new(t.outputs['Fac'], v.inputs[0]); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value, x.inputs[7].default_value = lin(dry), lin(wet); L.new(k.outputs[0], x.inputs[0]); y = N.new('ShaderNodeVectorMath'); y.operation = 'SCALE'; L.new(x.outputs[2], y.inputs[0]); L.new(v.outputs[0], y.inputs['Scale']); L.new(y.outputs[0], p.inputs['Base Color']); r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value, r.inputs[4].default_value = .95, .36; L.new(k.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs['Roughness'])
    m_ = s.K.mat(name, dry, .95, bump=bump, tex=f); s.M[name] = m_
    def put(H=-9., R=-9., P=(0, 0, 0)): h['H'].default_value, h['R'].default_value = H, R; [setattr(h['P'].inputs[i], 'default_value', v) for i, v in enumerate(P)]
    put.h = h; return m_, put
def cone(c, w, h, z, d=None):
    """a pillar that ends in a soft point"""
    d = d or w; return [brick((w, d, h), (c[0], c[1], z + h / 2)), egg((c[0], c[1], z + h - w * .1), (w * .54, w * .54, w * 1.45))]
def sticks(M, P, n, L=.012, r=.0011, col='#5b3d25', q=None):
    """bundles of palm wood that stick out of the wall at the points P, pointing along n"""
    q = q or np.random.default_rng(6); n = A(n, float); sd = np.cross(n, (0, 0, 1.))
    for p in P:
        for k in (-1, 0, 1): a = A(p, float) + sd * k * r * 2.1 + (0, 0, (abs(k) - .5) * -r * 1.6); M.part(tube([a - n * L * .4, a + n * L * q.uniform(.85, 1.1) + (0, 0, q.normal(0, .05) * L)], r, 6), M.tint(col, .12)); M.part(egg(tuple(a + n * L * .98), (r, r, r)), '#8a6844')
def frond(M, a, b, w=.10, sag=.04, col='#8c8a4a', n=16, birth=0., lit=0., droop=.25):
    """one leaf of a palm, from a to b: a rib, and narrow leaves on both sides"""
    a, b = A(a, float), A(b, float); d = b - a; L = np.linalg.norm(d); d /= L; s_ = np.cross(d, (0, 0, 1.)); s_ /= np.linalg.norm(s_) + 1e-9; u = np.linspace(0, 1, 7); R = a + (b - a) * u[:, None]; R[:, 2] += sag * np.sin(u * math.pi) - sag * .6 * u ** 2; M.part(tube(R, np.linspace(.012, .003, 7) * w * 2.2, 5), M.tint(col, .08), birth)
    V, F = [], []
    for i in range(n):
        t = .06 + .92 * i / (n - 1); p = A([np.interp(t, u, R[:, j]) for j in range(3)]); l = w * (.35 + .65 * math.sin(math.pi * min(1, .18 + t * .80))) * M.g.uniform(.85, 1.12)
        for sg in (-1, 1): e = p + d * l * .55 + s_ * sg * l + (0, 0, -droop * l * M.g.uniform(.4, 1.5)); c = d * w * .045; q = len(V); V += [p - c, p + c, (p + e) / 2 + c * 1.5 + (0, 0, .03 * w), (p + e) / 2 - c * 1.5 + (0, 0, .03 * w), e]; F += [(q, q + 1, q + 2, q + 3), (q + 3, q + 2, q + 4, q + 4)]
    F = A(F); M.put(V, F[::2], M.tint(col, .10), 0., birth, lit); M.put(V, F[1::2][:, :3], M.tint(col, .10), 0., birth, lit)
def trunk(M, c, h, r, z=0., col='#7d5f40', birth=0., n=None):
    """the trunk of a palm as a pillar: ring over ring"""
    n = n or int(h / (r * .55)); P = []
    for i in range(n): P += [(r * (.93 + .05 * math.sin(i * 2.1)), h * i / n), (r * 1.10, h * (i + .75) / n)]
    M.lathe(c, P + [(r * .9, h), (0, h)], 12, z, M.tint(col, .08), birth, rot=M.g.uniform(0, 6))
SKIN = ['#d9a878', '#b98556', '#8a5a38', '#6b4229', '#e3bd94', '#a87048']
def peg(M, c, z=0., k=1., robe='#efe8da', head=None, turban=None, sit=False, ang=-math.pi / 2, scarf=None, H=None):
    """a wooden peg instead of a person: a robe, a round head without a face; ang: the way it looks (sitting ones have their knees there)"""
    q = M.g; H = H or M; head = head or q.choice(SKIN); x, y = c; d = A((math.cos(ang), math.sin(ang)))
    if sit: M.part(egg((x + d[0] * .010 * k, y + d[1] * .010 * k, z + .010 * k), (.036 * k, .036 * k, .015 * k)), M.tint(robe, .03)); M.lathe((x, y), [(r * k, h * k) for r, h in ((.029, .004), (.028, .020), (.0245, .045), (.0235, .062), (.0185, .080), (.0085, .090), (0, .091))], 18, z, M.tint(robe, .02)); t = .107
    else: M.lathe((x, y), [(r * k, h * k) for r, h in ((.031, 0), (.032, .010), (.029, .045), (.0265, .085), (.0275, .110), (.025, .135), (.0185, .158), (.0095, .168), (0, .169))], 18, z, M.tint(robe, .02)); t = .186
    if scarf: M.part(egg((x - d[0] * .003 * k, y - d[1] * .003 * k, z + (t + .001) * k), (.0225 * k, .0225 * k, .0255 * k)), M.tint(scarf, .02)); M.lathe((x, y), [(r * k, (t + h) * k) for r, h in ((.026, -.040), (.024, -.022), (.016, -.012))], 16, z, M.tint(scarf, .02))
    H.ball((x + d[0] * (.0055 if scarf else 0) * k, y + d[1] * (.0055 if scarf else 0) * k, z + t * k), (.0195 * k, .0195 * k, .0212 * k), H.tint(head, .05), sub=3)
    if turban: M.lathe((x, y), [(r * k, (t + h) * k) for r, h in ((.0185, .001), (.0235, .005), (.0240, .011), (.0205, .016), (.0130, .0205), (.0060, .0235), (0, .024))], 16, z, M.tint(turban, .03))
def shaft(M, c, h, r, z=0., col='#d8cdb8', cap_='#c9bca2', birth=0., base=True):
    """a column with its foot and its head"""
    base and M.box(c, (r * 3., r * 3., r * .8), 0, z, cap_, birth); M.lathe(c, [(r * 1.35, 0), (r * 1.45, r * .4), (r * 1.1, r * .8), (r, r * 1.2), (r * .97, h * .5), (r * .88, h - r * 2.6), (r * 1.05, h - r * 2.5), (r * .95, h - r * 2.2), (r * 1.5, h - r * .8), (r * 1.55, h - r * .7)], 18, z + (r * .8 if base else 0), col, birth, z0=z); M.box(c, (r * 3.3, r * 3.3, r * .8), 0, z + h - r * .1, cap_, birth, z0=z)
def lantern(s, loc=(0, 0, 0), k=1., par=None, power=.6, name='lan'):
    """a lantern of brass and glass, its flame inside; about .3 high"""
    e = s.K.empty(name, loc, par); e.scale = (k,) * 3; s.turn('lb', [(0, 0), (.075, 0), (.078, .012), (.060, .022), (.058, .030), (0, .030)], 'brass', 8, par=e); s.turn('lt', [(.066, .185), (.070, .192), (.050, .215), (.022, .245), (.012, .262), (.014, .272), (0, .280)], 'brass', 8, par=e); s.merge('lp', [tube([(.060 * math.cos(a), .060 * math.sin(a), .024), (.060 * math.cos(a), .060 * math.sin(a), .19)], .0042, 6) for a in np.arange(8) * TAU / 8] + [tube(A([(.022 * math.cos(a), 0, .298 + .022 * math.sin(a)) for a in np.linspace(0, TAU, 25)]), .0038, 6)], s.m('brass'), par=e)
    s.turn('lc', [(0, .030), (.018, .030), (.017, .085), (0, .087)], s.K.mat('wax', '#efe2c4', .5, Subsurface_Weight=.4, Subsurface_Radius=(.02, .01, .005)), 20, par=e); s.merge('lf', [egg((0, 0, .112), (.0105, .0105, .026))], s.K.mat('flm', '#ffc868', 1, emit=24), par=e); s.L['lan%d' % len(s.L)] = p = s.K.point((0, 0, .12), power, '#ffb457', .012, par=e); return e, p
def palmtree(s, loc, h=1., r=.042, n=19, L=.52, k=1., par=None, col='#5d7a35'):
    """a palm close by: a trunk of rings and a crown of leaves that can move: wind(t, how much)"""
    m = s.mini('leafp', .7, (60, .3, .003), .22); M = Mini(3); e = s.K.empty('palm', loc, par); e.scale = (k,) * 3; trunk(M, (0, 0), h, r, 0, '#6f563c'); M.make(s.K, 'tk', m, par=e); W_ = []
    for i in range(n):
        q = Mini(20 + i); low = i / n; p = s.K.empty('fr', (0, 0, h), e); frond(q, (0, 0, 0), (L * (1 - .10 * low), 0, -.10 - .24 * low), .13, .24 - .10 * low, col if i % 5 else '#7f7f42', 22, droop=.45); q.make(s.K, 'f', m, par=p); a0, b0 = i * 2.399, -.42 + .62 * low; p.rotation_euler = (0, b0, a0); W_.append((p, a0, b0, i * 1.7))
    def wind(t, k=1.): [setattr(p, 'rotation_euler', (.05 * k * math.sin(t * 1.9 + f), b + .045 * k * math.sin(t * 1.4 + f * .7), a + .05 * k * math.sin(t * 1.1 + f))) for p, a, b, f in W_]
    return e, wind
def dusk(s, cols, R=4., z0=-.1, z1=3., a0=20, a1=160, emit=1., name='dusk'):
    """a curved card of evening sky far behind the model; cols from the bottom to the top"""
    a, k = np.meshgrid(np.radians(np.linspace(a0, a1, 60)), np.linspace(0, 1, 40)); o = s.K.grid(name, R * np.cos(a), R * np.sin(a), z0 + (z1 - z0) * k); C = A([rgb(c) for c in cols]); q = k * (len(C) - 1); i = np.minimum(q.astype(int), len(C) - 2); f = (q - i)[..., None]; C = C[i] * (1 - f) + C[i + 1] * f
    at_ = o.data.attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at_.data.foreach_set('color', np.concatenate([C, np.ones(k.shape + (1,))], -1).reshape(-1).astype(np.float32))
    def f_(N, L, p): c = N.new('ShaderNodeAttribute'); c.attribute_name = 'Col'; L.new(c.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
    m = s.K.mat(name + 'm', '#000000', 1., tex=f_); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; o.data.materials.clear(); o.data.materials.append(m); o.visible_shadow = False; return o, m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def chhatri(M, c, r, z, col='#a5583c', dome='#e9e2d4', n=8, h=1.5):
    """a small open kiosk on a roof: pillars, eaves, a dome"""
    [M.box((c[0] + r * .82 * math.cos(a), c[1] + r * .82 * math.sin(a)), (r * .17, r * .17, r * h), a, z, col) for a in (np.arange(n) + .5) * TAU / n]; M.lathe(c, [(0, 0), (r * 1.32, 0), (r * 1.10, r * .14), (r * .95, r * .16), (r * .95, r * .32), (0, r * .32)], n, z + r * h, col, rot=math.pi / n, soft=False); M.lathe(c, onion(r * .86, r * 1.02), 20, z + r * (h + .32), dome); M.lathe(c, [(r * .07, 0), (r * .05, r * .35), (0, r * .42)], 8, z + r * (h + 1.32), '#c9a04a')
def arcade(M, a, b, z, h, n, col, dark='#2a1a12', d=.6, th=.004, lit=0.):
    """a row of pointed arches drawn dark on a wall from a to b (the wall's outside is on the right of a to b)"""
    a, b = A(a, float), A(b, float); L = float(np.hypot(*(b - a))); u = (b - a) / L; o = A((u[1], -u[0])); w = L / n
    for i in range(n):
        c = a + u * w * (i + .5) + o * .0006; q = [(-.5, 0), (.5, 0), (.5, .56), (.36, .80), (0, 1.), (-.36, .80), (-.5, .56)]; P = A([(*(c + u * x * w * d + o * th * 0), z + y * h) for x, y in q]); M.put(P, [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6)] if False else [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6)], dark, z, 0., lit)
def donkey(s, k=.4, crates=True, c='#85786c'):
    """a small donkey, its head along +x, with its load; walk(t) moves its legs, k is the height of its back"""
    e = s.K.empty('donkey', (0, 0, 0)); e.scale = (k / .8,) * 3; bd = s.K.empty('bd', (0, 0, 0), e); hd = s.K.empty('hd', (.27, 0, .72), bd); m = s.K.mat('dk', c, .95, Sheen_Weight=.6, bump=(60, .5, .004)); m2 = s.K.mat('dk2', '#d8cdbd', .95, Sheen_Weight=.6, bump=(60, .5, .004)); dk = s.K.mat('dk3', '#2c2420', .6)
    s.merge('bo', [egg((0, 0, .62), (.37, .165, .185)), egg((-.22, 0, .65), (.17, .155, .175))], m, par=bd); s.merge('be', [egg((.02, 0, .52), (.27, .12, .10))], m2, par=bd); s.merge('ne', [tube([(-.06, 0, -.06), (.08, 0, .10), (.20, 0, .27)], (.135, .105, .080), 14), egg((.27, 0, .29), (.150, .082, .092))], m, par=hd); s.merge('mz', [egg((.39, 0, .245), (.072, .064, .064))], m2, par=hd)
    s.merge('ey', [egg((.30, y * .076, .325), (.014, .010, .016)) for y in (-1, 1)] + [egg((.448, y * .026, .260), (.008, .010, .008)) for y in (-1, 1)], dk, par=hd); s.merge('ma', [egg((.02 + .035 * i, 0, .10 + .042 * i), (.030, .016, .045)) for i in range(6)], dk, par=hd); E_ = []
    for y in (-1, 1): q = s.K.empty('ear', (.17, y * .048, .355), hd); s.merge('ea', [egg((0, 0, .12), (.022, .034, .135))], m, par=q); s.merge('ei', [egg((.012, 0, .125), (.014, .023, .105))], m2, par=q); E_.append((q, y))
    s.merge('ta', [tube([(-.37, 0, .70), (-.43, 0, .60), (-.42, 0, .42)], (.018, .014, .012), 8), egg((-.42, 0, .37), (.022, .022, .06))], dk, par=bd); G = []
    for x, y, f in ((.24, -.085, 0), (.24, .085, .5), (-.25, -.085, .75), (-.25, .085, .25)): q = s.K.empty('leg', (x, y, .54), e); s.merge('lg', [tube([(0, 0, .04), (.005, 0, -.24), (0, 0, -.47)], (.058, .036, .029), 10)], m, par=q); s.merge('ho', [tube([(0, 0, -.47), (.006, 0, -.54)], (.036, .044), 10)], dk, par=q); G.append((q, f))
    X, Y = np.meshgrid(np.linspace(-.20, .16, 10), np.linspace(-1.9, 1.9, 24)); s.K.grid('bl', X, np.sin(Y) * .185, .62 + .205 * np.cos(Y) - .0 * Y, s.K.mat('bl', '#b5322a', .9, Sheen_Weight=.5, bump=(70, .4, .003)), par=bd)
    if crates:
        w = tile(s.K, 'crt', 'weathered_planks', .7, '#c79a62', .85, .7); o_ = s.K.mat('org', '#e8862a', .5, bump=(60, .3, .003)); g = np.random.default_rng(3)
        def cr(c_, z, sz, fruit): [s.box('cr', (sz[0], sz[1], .052), w, .004, par=bd, loc=(c_[0], c_[1], z + .030 + .068 * j)) for j in range(3)]; fruit and s.merge('or', [egg((c_[0] + a * sz[0] * .19, c_[1] + b * sz[1] * .24, z + .205 + .015 * g.random()), (.043,) * 3) for a in (-2, -1, 0, 1, 2) for b in (-1.4, -.5, .5, 1.4)], o_, par=bd)
        [cr((-.02, sg * .285), .50, (.44, .23), True) for sg in (-1, 1)]; cr((-.02, 0), .835, (.50, .50), False); cr((-.02, .02), 1.045, (.44, .42), True); s.merge('rp', [tube([(x, -.41, .52), (x, -.40, .72), (x, -.262, 1.0), (x, -.23, 1.25), (x, .25, 1.25), (x, .262, 1.0), (x, .40, .72), (x, .41, .52)], .008, 6) for x in (-.13, .09)], s.K.mat('rpm', '#d9c69a', .9), par=bd)
    def walk(t, f=1.45, go=1.):
        for q, h in G: a = TAU * (t * f + h); q.rotation_euler = (0, -.36 * go * math.sin(a), 0); q.location.z = .54 + .035 * go * max(0, math.cos(a))
        bd.location.z = .012 * go * math.sin(TAU * t * f * 2); bd.rotation_euler = (.028 * go * math.sin(TAU * t * f), 0, 0); hd.rotation_euler = (0, .07 * math.sin(TAU * t * f * 2 + 1) * go, .05 * math.sin(t * 1.1)); [setattr(q, 'rotation_euler', (y * (-.34 - .12 * math.sin(t * 2.3 + y)), -.16, 0)) for q, y in E_]
    return e, walk
def car(M, L, c, ang=0., col='#b5322a', k=.05, z=0.):
    """a small toy car, its front along ang; its lamps go into L"""
    P = lambda x, y: tuple(A(c) + rot2(A((x, y)), ang) * k); M.box(P(0, 0), (1. * k, .46 * k, .17 * k), ang, z + .09 * k, col, lip=.03 * k); M.box(P(-.06, 0), (.56 * k, .40 * k, .17 * k), ang, z + .26 * k, '#20262c', lip=.05 * k, taper=.22); M.box(P(-.06, 0), (.42 * k, .32 * k, .02 * k), ang, z + .425 * k, col)
    for x in (-.30, .30):
        for y in (-.21, .21): M.box(P(x, y), (.20 * k, .07 * k, .20 * k), ang, z, '#17181a', lip=.03 * k)
    [L.ball((*P(.50, y), z + .17 * k), .040 * k, '#fff0c8', lit=.02) for y in (-.15, .15)]; [L.ball((*P(-.50, y), z + .19 * k), .034 * k, '#d8302a', lit=.0) for y in (-.16, .16)]
def raster(f, R=1.05, n=420):
    """a slow function of the place, measured once on a grid and then only looked up"""
    q = np.linspace(-R, R, n); X, Y = np.meshgrid(q, q); F = np.asarray(f(X.reshape(-1), Y.reshape(-1)), float).reshape(n, n)
    def g(x, y):
        a, b = [np.clip((np.asarray(v, float) + R) / (2 * R) * (n - 1), 0, n - 1.001) for v in (x, y)]; i, j = a.astype(int), b.astype(int); u, v = a - i, b - j; return (F[j, i] * (1 - u) + F[j, i + 1] * u) * (1 - v) + (F[j + 1, i] * (1 - u) + F[j + 1, i + 1] * u) * v
    return g
def sparrow(s, k=.1, par=None, loc=(0, 0, 0), rot=0., legs=True):
    """a sparrow (its beak along +x), k: its length; pose(t, flap, head) moves the wings and the head"""
    e = s.K.empty('spw', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; F = lambda n, c, r=.9: s.K.mat('sp_' + n, c, r, Sheen_Weight=.45, bump=(34, .35, .006)); br, gy, wh, bk, tn = F('br', '#7d4f2c'), F('gy', '#8d8678'), F('wh', '#e6ddca'), F('bk', '#1c1613'), F('tn', '#b98f62'); bd = s.K.empty('sb', (0, 0, .30), e); bd.rotation_euler = (0, -.42, 0); hd = s.K.empty('sh', (.205, 0, .100), bd)
    s.merge('bo', [egg((0, 0, 0), (.255, .165, .165)), egg((.10, 0, .015), (.175, .150, .150))], wh, par=bd); s.merge('bb', [egg((-.045, 0, .040), (.245, .155, .140))], tn, par=bd); s.merge('hd', [egg((.02, 0, .055), (.118, .110, .108))], wh, par=hd); s.merge('hc', [egg((.005, 0, .085), (.112, .100, .092))], gy, par=hd); s.merge('hs', [egg((-.005, sg * .055, .085), (.100, .062, .062)) for sg in (-1, 1)], br, par=hd); s.merge('bi', [egg((.075, 0, -.022), (.052, .050, .060)), egg((.104, 0, .040), (.026, .036, .022))], bk, par=hd)
    s.merge('bk', [tube([(.115, 0, .048), (.160, 0, .042), (.205, 0, .030)], (.036, .024, .002), 10)], s.K.mat('beak', '#3c332c', .4), par=hd); s.merge('ey', [egg((.070, sg * .086, .078), (.027, .016, .027)) for sg in (-1, 1)], s.K.mat('eye', '#2a1608', .06, Coat_Weight=1.), par=hd); s.merge('eg', [egg((.082, sg * .101, .090), (.0060, .003, .0060)) for sg in (-1, 1)], s.K.mat('eg', '#ffffff', 1, emit=3), par=hd)
    s.merge('tl', [(brick((.26, .040, .010), (-.34, .020 * i, .045 - .004 * abs(i)), (0, .06, -.05 * i))) for i in (-2, -1, 0, 1, 2)], br, par=bd); W = []
    for sg in (-1, 1):
        q = s.K.empty('sw', (.05, sg * .135, .070), bd); s.merge('wg', [egg((-.09, sg * .012, -.030), (.185, .030, .095)), egg((-.24, sg * .004, -.030), (.150, .018, .050))], br, par=q); s.merge('wb', [brick((.12, .010, .016), (-.06, sg * .044, -.02), (0, .30, 0))], wh, par=q); s.merge('wd', [brick((.16, .010, .010), (-.17, sg * .036, -.03 - .028 * i), (0, .10, 0)) for i in range(2)], bk, par=q)
        o = s.K.empty('so', (0, 0, 0), q); U, V = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 1, 6)); s.K.grid('sf', .10 - .32 * V * (1 - .45 * U ** 2) - .16 * U ** 2, sg * .56 * U, .02 * np.sin(U * 3), br, par=o); W.append((q, o, sg))
    if legs: s.merge('lg', [tube([(0, sg * .055, .20), (.02, sg * .06, .10), (.0, sg * .062, .012)], (.016, .010, .009), 6) for sg in (-1, 1)] + [tube([(-.035, sg * .062 + .0, .008), (.0, sg * .062, .012), (.065, sg * .062 + dy, .007)], .007, 5) for sg in (-1, 1) for dy in (-.030, 0, .030)], s.K.mat('leg', '#a8755a', .6), par=e)
    def pose(t=0., flap=0., head=0., nod=0.):
        hd.rotation_euler = (0, .42 - .1 + nod, head)
        for q, o, sg in W: [setattr(c, 'hide_render', flap > .01) for c in q.children if c is not o]; [setattr(c, 'hide_render', not flap > .01) for c in o.children]; o.rotation_euler = (sg * (.95 * math.sin(t * 34) * flap + .25), 0, 0)
    pose(); return e, pose
def dog(s, loc=(0, 0, 0), rot=0., k=.4, c='#a87a4c', par=None):
    """a sleepy street dog lying down, its head along +x; breathe(t)"""
    e = s.K.empty('dog', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; m, w, d = [s.K.mat('dg' + q, q, .95, Sheen_Weight=.6, bump=(50, .5, .004)) for q in (c, '#e6d6bc', '#241a14')]; bd = s.K.empty('db', (0, 0, 0), e); hd = s.K.empty('dh', (.40, .03, .20), e)
    s.merge('bo', [egg((-.02, 0, .165), (.36, .185, .165)), egg((-.27, -.03, .16), (.19, .20, .155)), egg((.24, 0, .19), (.17, .15, .16)), egg((-.25, -.17, .09), (.17, .075, .085))], m, par=bd); s.merge('lg', [tube([(.22, sg * .11, .09), (.36, sg * .12, .045), (.60, sg * .115, .035)], (.060, .045, .036), 10) for sg in (-1, 1)] + [tube([(-.18, -.22, .05), (-.02, -.24, .035)], (.045, .032), 10)], m, par=e); s.merge('pw', [egg((.62, sg * .115, .036), (.050, .042, .034)) for sg in (-1, 1)] + [egg((.02, -.245, .034), (.045, .036, .030))], w, par=e); s.merge('tl', [tube([(-.42, 0, .13), (-.55, .10, .06), (-.50, .26, .035), (-.34, .34, .03)], (.045, .040, .034, .018), 10)], m, par=e)
    s.merge('hh', [egg((.03, 0, .075), (.130, .115, .105)), tube([(.06, 0, .05), (.17, 0, .025), (.235, 0, .012)], (.080, .058, .046), 12)], m, par=hd); s.merge('hm', [egg((.205, 0, -.004), (.065, .048, .035))], w, par=hd); s.merge('nn', [egg((.252, 0, .030), (.022, .026, .018))] + [tube([(.105, sg * .082, .108), (.130, sg * .080, .098), (.150, sg * .070, .102)], .0055, 6) for sg in (-1, 1)], d, par=hd); s.merge('er', [egg((-.02, sg * .125, .060), (.060, .022, .088)) for sg in (-1, 1)], s.K.mat('dge', '#7d5632', .95, Sheen_Weight=.6), par=hd)
    def breathe(t): q = .018 * math.sin(t * 1.9); bd.scale = (1, 1 + q, 1 + q * 1.6); hd.rotation_euler = (0, .10 + .02 * math.sin(t * 1.9), .12)
    breathe(0); return e, breathe
def dome(M, c, r, z, k=.62, col='#7f8f96', drum='#ddd3c0', n=28, birth=0., wins=True, tip=True):
    """a dome on its ring of small windows"""
    M.lathe(c, [(r * 1.02, 0), (r * 1.02, r * .18), (r * 1.06, r * .20), (r * 1.0, r * .22)], n, z, drum, birth); M.lathe(c, cap(r, k, 12), n, z + r * .21, col, birth); tip and M.lathe(c, [(r * .045, 0), (r * .03, r * .16), (0, r * .20)], 8, z + r * (.20 + k), '#d8a93a', birth)
    if wins:
        for a in np.arange(max(8, int(n * .6))) * TAU / max(8, int(n * .6)): M.box((c[0] + r * 1.02 * math.cos(a), c[1] + r * 1.02 * math.sin(a)), (r * .02, r * .10, r * .11), a, z + r * .04, '#2a2a30', birth)
def pencil(M, c, h, r, z=0., col='#e6dcc8', top='#6f7f88', birth=0.):
    """a slim tower with a pointed hat and two balconies"""
    M.lathe(c, [(r * 1.5, 0), (r * 1.5, h * .14), (r, h * .19), (r, h * .50), (r * 1.5, h * .515), (r * 1.5, h * .53), (r * .92, h * .535), (r * .92, h * .72), (r * 1.4, h * .735), (r * 1.4, h * .75), (r * .82, h * .755), (r * .82, h * .84)], 12, z, col, birth); M.lathe(c, [(r * 1.0, 0), (r * .5, h * .09), (0, h * .17)], 12, z + h * .84, top, birth)
def ottoman(M, c, k, z=0., ang=0., mins=2, col='#ddd3c0', lead='#7f8f96', birth=0., W=None):
    """a mosque of Istanbul: a big dome on half domes, small domes at the corners, slim towers"""
    P = lambda x, y: tuple(A(c) + rot2(A((x, y)), ang) * k); M.box(P(0, 0), (1. * k, 1. * k, .42 * k), ang, z - .02 * k, col, birth, lip=.01 * k); M.box(P(0, 0), (.66 * k, .66 * k, .24 * k), ang, z + .38 * k, col, birth)
    for q in range(4): x, y = rot2(A((.34, 0)), q * math.pi / 2); dome(M, P(x, y), .25 * k, z + .38 * k, .60, lead, col, 20, birth, False, False)
    for x in (-.37, .37):
        for y in (-.37, .37): dome(M, P(x, y), .105 * k, z + .39 * k, .75, lead, col, 14, birth, False)
    dome(M, P(0, 0), .33 * k, z + .60 * k, .72, lead, col, 32, birth); M.box(P(0, -.86), (1. * k, .72 * k, .20 * k), ang, z - .02 * k, col, birth); M.box(P(0, -.86), (.70 * k, .44 * k, .012 * k), ang, z + .175 * k, '#efe6d6', birth)
    for i in range(6): [dome(M, P((i - 2.5) * .165, -.86 + sg * .29), .072 * k, z + .17 * k, .7, lead, col, 10, birth, False, False) for sg in (-1, 1)]
    W and W.win(P(0, 0), (1. * k, 1. * k, .40 * k), ang, z, .030 * k, .060 * k, n=7, share=.8); [pencil(M, P(x, y), 1.55 * k, .036 * k, z, '#e9e0ce', '#6f7f88', birth) for x, y in ((-.52, -.50), (.52, -.50), (-.52, .50), (.52, .50))[:mins]]
def blocks(M, x0, x1, z0, z1, y, bw=.30, bh=.150, col='#cfc2a8', dep=.03, g=None):
    """a wall of cut stone, block by block"""
    g = g or np.random.default_rng(2)
    for j in range(int((z1 - z0) / bh) + 1):
        for i in range(int((x1 - x0) / bw) + 2): x = x0 + bw * (i + (.5 if j % 2 else 0)); M.box((x, y + g.uniform(0, .004)), (bw - .006, dep, bh - .006), 0, z0 + bh * j, M.tint(col, .07), lip=.004)
def bowl(M, c, r=.055, z=0., col='#e9e0cc', birth=0., n=20): M.lathe(c, [(0, .10 * r), (.45 * r, .10 * r), (.50 * r, 0), (.56 * r, 0), (.60 * r, .12 * r), (.90 * r, .42 * r), (r, .78 * r), (.95 * r, .79 * r), (.84 * r, .44 * r), (.55 * r, .20 * r), (0, .16 * r)], n, z, col, birth)
def heap(s, K, c, r, h, n, sz, m, st_=1., g=np.random.default_rng(4)): a = g.uniform(0, TAU, n); q = np.sqrt(g.random(n)); f = s.drops(n, sz, m, 1, st_); P = np.column_stack([c[0] + r * q * np.cos(a), c[1] + r * q * np.sin(a), c[2] + h * (1 - q ** 1.6) + sz * .5 * g.random(n)]); return lambda: f(P)
def tri(F): F = np.asarray(F); return np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])  # faces of four as faces of three, for merge
def bundle(s, K, e, m, k=1.):
    """things tied up in a cloth: the folds run together in the knot, two short ends stand up; e: the empty it hangs on, about .2 wide"""
    a = np.linspace(0, TAU, 96, endpoint=False); t = np.linspace(0, 1, 60); P = A([(0, 0), (.050, .001), (.080, .014), (.094, .040), (.090, .066), (.070, .088), (.040, .100), (.018, .107), (.013, .112), (.018, .118), (.010, .124), (0, .125)]); q = np.linspace(0, 1, len(P)); R, Z = np.interp(t, q, P[:, 0]), np.interp(t, q, P[:, 1]); kr = np.array([.25, .5, .25]); R, Z = [np.convolve(np.pad(x, 1, mode='edge'), kr, 'valid') for x in (R, Z)]; w = np.clip((t - .30) / .35, 0, 1) * .11; lump = 1 + .06 * np.sin(2 * a[:, None] + 1.) * np.sin(math.pi * t)[None] + .04 * np.sin(3 * a[:, None] + 2.2) * np.sin(math.pi * t)[None]
    r = R[None] * lump * (1 + w[None] * np.sin(11 * a[:, None] + 1.3 * np.sin(2 * a[:, None]))); V = np.stack([r * np.cos(a)[:, None], r * np.sin(a)[:, None], np.broadcast_to(Z, r.shape)], -1).reshape(-1, 3) * k; i, j = np.meshgrid(np.arange(96), np.arange(59), indexing='ij'); n = (i + 1) % 96; F = np.stack([i * 60 + j, n * 60 + j, n * 60 + j + 1, i * 60 + j + 1], -1).reshape(-1, 4); s.merge('bun', [(V, tri(F))], m, par=e)
    [s.merge('ear', [tube(A([(q * .004, 0, .112), (q * .022, .010 * q, .120), (q * .044, .018 * q, .112), (q * .060, .022 * q, .094)]) * k, A([.007, .011, .012, .004]) * k, 10)], m, par=e) for q in (-1, 1)]
def chain(s, P, L=.05, r=.0045, m='iron', name='chain', par=None, roll=0.):
    """an iron chain along the points P: rings of length L, each turned a quarter from the last"""
    P = A(P); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; st = (L - 2 * r) * .92; n = int(d[-1] / st); at = lambda u: A([np.interp(u, d, P[:, k]) for k in range(3)]); t = np.linspace(0, 2 * math.pi, 23)[:-1]; parts = []
    for i in range(n):
        a, b = at(st * i), at(st * (i + 1)); f = (b - a) / max(np.linalg.norm(b - a), 1e-9); w = np.cross((0, 0, 1.), f); w /= max(np.linalg.norm(w), 1e-9); v = np.cross(f, w); q = roll + (.5 if i % 2 else -.5) * math.radians(76); h = w * math.cos(q) + v * math.sin(q); c = (a + b) / 2; R = L * .30; e = (L / 2 - R); parts.append(tube([tuple(c + f * (np.sign(math.cos(x)) * e + R * math.cos(x)) + h * R * math.sin(x)) for x in np.r_[t, t[:1]]], (r,) * (len(t) + 1), 7))
    return s.merge(name, parts, s.m(m) if isinstance(m, str) else m, par=par)
def skies(s, R=3.7, z0=-1.7, z1=3.4, **C):
    """several skies behind one model, named; the function shows one of them: sky_('day', .8), or none: sky_()"""
    D = {k: dusk(s, [c[0]] * 3 + c, R, z0, z1, 15, 165, .5, 'dusk' + k) for k, c in C.items()}
    s.TB.visible_camera = False
    def sky_(name='', emit=.8):
        for k, (o, e) in D.items(): show_(o, k == name); e.default_value = emit
    return sky_
