"""The box of Little Lantern: felt, wool, wood and thread, and the light on them. S = box(b, K) holds the tools; the puppets are in kin.py, the places of every film in a file of its own. A puppet is about 1.35 high (a rabbit child); it moves twelve times a second like real stop motion, the camera glides."""
import math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
from kit3d import *
A = np.array
def key(t, K):
    """a value that rests on each key and glides to the next"""
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return mix(x, y, ease(a, b, t))
    return K[-1][1]
def bump(t, a, d=.5): return math.sin(math.pi * min(1, max(0, (t - a) / d)))  # up and down once
def ball(r, n): z = r.uniform(-1, 1, n); a = r.uniform(0, 2 * math.pi, n); q = np.sqrt(1 - z * z); return np.stack([q * np.cos(a), q * np.sin(a), z], 1)
def fuzz(P, N, L, W, r, comb=(0, 0, 0), wild=.5):
    """Fibres as thin bent blades: a whole fleece is one mesh."""
    n = len(P); d = N + wild * (r.random((n, 3)) - .5) + A(comb); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, r.random((n, 3)) - .5); s /= np.linalg.norm(s, axis=1)[:, None] + 1e-9; l = L * r.uniform(.5, 1.25, n)[:, None]; b = np.cross(d, s) * l * r.uniform(-.45, .45, n)[:, None]
    a, m, e = P - N * L * .15, P + d * l * .55 + b * .4, P + d * l + b * 1.2; v = np.stack([a - s * W, a + s * W, m - s * W * .8, m + s * W * .8, e], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 5; return v, np.concatenate([i + (0, 1, 3), i + (0, 3, 2), i + (2, 3, 4)])
def rotm(e): import mathutils; return A(mathutils.Euler(e).to_matrix())
def bez(*p): return [tuple(sum(math.comb(len(p) - 1, i) * (1 - t) ** (len(p) - 1 - i) * t ** i * A(q, float) for i, q in enumerate(p))) for t in np.linspace(0, 1, 12)]
def tube(P, R, seg=8):
    P = A(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s = np.cross(T, (.3, .9, .2)); s /= np.linalg.norm(s, axis=1)[:, None]; u = np.cross(T, s); a = np.linspace(0, 2 * math.pi, seg, endpoint=False); R = np.broadcast_to(np.asarray(R, float), (len(P),))
    v = (P[:, None] + R[:, None, None] * (np.cos(a)[None, :, None] * s[:, None] + np.sin(a)[None, :, None] * u[:, None])).reshape(-1, 3); i = np.arange(len(P) - 1)[:, None] * seg; j = np.arange(seg)[None]; k = (j + 1) % seg; a_, b_, c_, d_ = i + j, i + k, i + seg + k, i + seg + j; f = np.concatenate([np.stack([a_, b_, c_], -1).reshape(-1, 3), np.stack([a_, c_, d_], -1).reshape(-1, 3)]); return v, f
def rod(P, R):
    """A closed tube with round ends, to be melted into a body."""
    P = A(P, float); R = np.broadcast_to(np.asarray(R, float), (len(P),)); a, b = P[0] - P[1], P[-1] - P[-2]; a /= np.linalg.norm(a); b /= np.linalg.norm(b); return tube(np.concatenate([[P[0] + a * R[0] * .62, P[0] + a * R[0] * .5], P, [P[-1] + b * R[-1] * .5, P[-1] + b * R[-1] * .62]]), np.concatenate([[.002, R[0] * .72], R, [R[-1] * .72, .002]]), 14)
_ico = {}
def ico(sub=4):
    if sub not in _ico: import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); b.verts.ensure_lookup_table(); _ico[sub] = A([q.co for q in b.verts]), A([[q.index for q in p.verts] for p in b.faces]); b.free()
    return _ico[sub]
def egg(c, a, rot=None):
    v, f = ico(3); v = v * A(a, float); return (v @ rotm(rot).T if rot is not None else v) + A(c, float), f
def brick(s, c, rot=None):
    """a soft block"""
    if 'b' not in _ico: import bmesh; b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.bevel(b, geom=b.edges[:] + b.verts[:], offset=.14, segments=3, profile=.6, affect='EDGES'); bmesh.ops.triangulate(b, faces=b.faces[:]); b.verts.ensure_lookup_table(); _ico['b'] = A([q.co for q in b.verts]), A([[q.index for q in p.verts] for p in b.faces]); b.free()
    v, f = _ico['b']; v = v * A(s, float); return (v @ rotm(rot).T if rot is not None else v) + A(c, float), f
class Box:
    """The tools of one place."""
    COL = dict(moss='#74852f', moss2='#8f9b45', olive='#5f6d2f', path='#e6cf9c', ant='#8a3f22', gold='#edad33', linen='#f3e6c8', home='#c98a4e', brown='#7a4a2c', cream='#ead9bb', grey='#8c8276', coral='#d9694a', teal='#5d9a94', plum='#8d5470', blue='#4f7fa0', night='#33475f', sand='#e2c795', dark='#3b2a20')
    def __init__(s, b, K): s.b, s.K, s.D, s.M = b, K, b.data, {}
    def felt(s, c, rough=.95, bmp=22):
        """felt of a named colour or of any other"""
        if c not in s.M: s.M[c] = s.K.mat('f_' + c, s.COL.get(c, c), rough, bump=(bmp, .35, .03), Sheen_Weight=.55, Sheen_Roughness=.5, Specular_IOR_Level=.1)
        return s.M[c]
    def mat(s, n, *a, **k):
        if n not in s.M: s.M[n] = s.K.mat(n, *a, **k)
        return s.M[n]
    def wood(s, c='#d2a064', rough=.5): return s.mat('w' + c, c, rough, bump=(14, .15, .01))
    bead = property(lambda s: s.mat('bead', '#0b0908', .06, Coat_Weight=1.)); spark = property(lambda s: s.mat('spark', '#ffffff', .3, emit=.6)); thread = property(lambda s: s.mat('mouth', '#9a3d2a', .7, Sheen_Weight=.4))
    def merge(s, name, parts, mat, smooth=True, **kw):
        o = 0; V, T = [], []
        for v, f in parts: V.append(v); T.append(f + o); o += len(v)
        V, T = np.concatenate(V), np.concatenate(T); m = s.D.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); m.loops.add(len(T) * 3); m.loops.foreach_set('vertex_index', T.reshape(-1).astype(np.int32)); m.polygons.add(len(T)); m.polygons.foreach_set('loop_start', np.arange(len(T)) * 3); m.update(calc_edges=True); smooth and m.shade_smooth(); return s.K.add(name, m, s.felt(mat) if isinstance(mat, str) else mat, **kw)
    def wool(s, name, c, a, n, L, mat, seed=0, lump=.05, W=.0035, **kw):
        """a felted ball: centre, radii, fibres"""
        q = np.random.default_rng(seed); a = A(a, float); V, F = ico(4); w = 1 + lump * (noise(V[:, :1] * 1.6 + 3 + seed, V[:, 1:2] * 1.6 + V[:, 2:] * 1.3, seed, 3) - .5) * 2; d = ball(q, n); nn = d / a; nn /= np.linalg.norm(nn, axis=1)[:, None]; return s.merge(name, [(A(c) + V * a * w, F), fuzz(A(c) + d * a, nn, L, W, q, wild=1.5)], mat, **kw)
    def on(s, me, n, q):
        """n points on a mesh and which way is out"""
        me.calc_loop_triangles(); T = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; N = np.cross(b - a, c - a); ar = np.linalg.norm(N, axis=1) + 1e-12; i = q.choice(len(T), n, p=ar / ar.sum()); u, v = q.random((2, n)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; P = a[i] + (b - a)[i] * u[:, None] + (c - a)[i] * v[:, None]; NN = (N / ar[:, None])[i]; return P, NN if (NN * (P - V.mean(0))).sum(1).mean() >= 0 else -NN
    def soft(s, name, parts, mat, hair=None, vox=.04, it=8, fur=None, paint=None, comb=(0, 0, 0), **kw):
        """Shapes melted into one felted body. hair: (fibres, length, how wild, width). paint: (function of the points → number, materials): fibres of several colours."""
        o = s.merge('tmp', parts, mat); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.use_smooth_shade = True; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it; s.b.context.view_layer.update()
        me = s.D.meshes.new_from_object(o.evaluated_get(s.b.context.evaluated_depsgraph_get())); s.D.objects.remove(o); me.materials.clear(); me.shade_smooth(); mt = s.felt(mat) if isinstance(mat, str) else mat; b = s.K.add(name, me, mt, **kw)
        if hair:
            n, L, wild, W = hair; q = np.random.default_rng(len(me.vertices)); P, N = s.on(me, n, q)
            if paint: z = paint[0](P); [s.merge(name + 'h', [fuzz(P[z == j], N[z == j], L, W, q, comb, wild)], c, **kw) for j, c in enumerate(paint[1]) if (z == j).any()]
            else: s.merge(name + 'h', [fuzz(P, N, L, W, q, comb, wild)], fur or mt, **kw)
        return b
    def stitches(s, P, mat='linen', n=.16, gap=.5, r=.016, lift=None, **kw):
        """A running stitch along a line of points."""
        P = A(P, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); g = lambda x: A([np.interp(x, d, P[:, k]) for k in range(3)]); l = (0, 0, r * 1.2) if lift is None else lift; return s.merge('stitches', [tube([g(x), g(x + n * (1 - gap) / 2) + A(l), g(x + n * (1 - gap))], r, 5) for x in np.arange(0, d[-1] - n * .5, n)], mat, **kw)
    # ---- the light
    def light(s, kind='day', to=(0, 0, .8)):
        """day: a warm sun from the left; room: a window from the left; eve: low and golden; night: blue, and lamps do the rest"""
        K = s.K; q = dict(day=(('#d6ddd4', .36), ((.62, .62, -.62), 4.4, '#ffdca6'), 110, '#fff0dc'), room=(('#efdcc0', .36), ((.62, .55, -.60), 2.4, '#ffdca6'), 170, '#fff0dc'), eve=(('#d8b79a', .40), ((.80, .50, -.30), 3.6, '#ffb873'), 90, '#cfd0e8'), night=(('#3d5688', .30), ((-.5, .6, -.75), .55, '#9db4f0'), 26, '#a9bdf2'))[kind]; K.world(*q[0]); s.sun = K.sun(*q[1], .05); x, y, z = to; s.fill = K.area((x + 3.2, y - 5.2, z + 3.4), to, 4, q[2], q[3]); s.fill.visible_camera = False; s.rim = K.area((x - 3.5, y + 3.0, z + 4.0), to, 2.5, q[2] * .55, '#ffe9c8' if kind != 'night' else '#a9bdf2'); s.rim.visible_camera = False; return s
    def sky(s, kind='day', hills=True, clouds=True, y=18, hc=('#8fa35a', '#6f8f63', '#5a7f6e'), sun=(4.5, 9.5), far=60, low=-1.):
        """The room round the toy world: paper sky, felt hills with sewn edges, wool clouds, a sun, stars or a moon on threads."""
        K = s.K; c = dict(day='#f0d6a2', eve='#efb98a', night='#243a5c', dusk='#5a5f86')[kind]; m = s.mat('skyp', c, .95, emit=dict(day=.42, eve=.42, night=.22, dusk=.30)[kind]); a = np.linspace(0, 2 * math.pi, 90); Q = A([far, far, far * .96, far * .8, far * .5, 0.])[:, None]; Z = A([-6, far * .8, far * 1.1, far * 1.4, far * 1.6, far * 1.7])[:, None]; o = K.grid('dome', Q * np.cos(a)[None], Q * np.sin(a)[None], Z + 0 * a[None], m); o.visible_shadow = o.visible_diffuse = False; r = np.random.default_rng(3); s.cl, s.st = [], []; dk = kind in ('night', 'dusk')
        if hills:
            for i, (h, c) in enumerate(zip((2.6, 3.9, 5.4), hc)):
                c = c if not dk else '#' + ''.join('%02x' % int(int(c[k:k + 2], 16) * f) for k, f in ((1, .42), (3, .55), (5, .85))); X = np.linspace(-34, 34, 160); q = h + (1.1 + .4 * i) * np.sin(X * (.21 - .03 * i) + 1.3 + 2 * i) + .6 * np.sin(X * .43 + i); yy = y + 4.5 * i; V = np.linspace(0, 1, 14)[:, None]; K.grid('hill', X[None] + 0 * V, yy - 1.6 * np.cos(V * 1.5) + 0 * X[None], (q[None] - low) * np.sin(V * math.pi / 2) + low, s.felt(c)); s.stitches(np.stack([X, 0 * X + yy - .60, q - .16], 1), 'linen' if not dk else '#7f93ad', .60, .45, .035, lift=(0, -.05, 0))
        if clouds and not dk:
            for i, (x, z, k) in enumerate(((-6.5, 10.5, 1.2), (3.4, 12.5, .9), (9.5, 9.8, 1.3), (-1.5, 15.5, 1.), (-12, 14, 1.4))): e = K.empty('cloud', (x, y + 1.5, z)); s.merge('cloudw', [p for j in range(6) for p in tuftball(r, (1.05 * (j - 2.5) * k * .75, 0, .35 * math.sin(j * 1.1) * k), (.85 * k, .5 * k, (.55 + .25 * math.sin(j * .63 + .5)) * k))], '#f5ecd6' if kind == 'day' else '#f3cfae', par=e); s.merge('cth', [tube([(0, 0, .5), (0, 0, 40)], .02, 5)], 'linen', par=e); s.cl.append((e, x))
        if kind in ('day', 'eve') and sun:
            e = K.empty('sun', (sun[0], y + 3, sun[1])); s.sunp = e; sm = s.mat('sunm', '#f0b23c' if kind == 'day' else '#ef8d4a', .9, emit=.55, bump=(22, .3, .02)); K.lathe('sd', [(0, .28), (1.05, .20), (1.2, 0), (0, -.1)], sm, 60, par=e, rot=(math.radians(90), 0, 0)); [K.flat('ray', [[(-.13, 1.42), (.13, 1.42), (0, 2.05)]], .10, .03, sm, par=e, rot=(math.radians(90), j * math.pi / 6, 0)) for j in range(12)]; s.merge('sth', [tube([(0, 0, 1), (0, 0, 40)], .02, 5)], 'linen', par=e)
        if dk:
            sm = s.mat('star', '#f6cf6a', .9, emit=1.1, bump=(22, .3, .02)); R0 = lambda k: np.where(np.arange(10) % 2, .42, .95) * k; an = np.arange(10) * math.pi / 5 + math.pi / 2
            for i in range(26): k = r.uniform(.30, .52); R = R0(k); x, z = -15 + 30 * ((i * .618) % 1), r.uniform(8.5, 24); e = K.empty('star', (x, y + 2 + 3 * (i % 3), z)); K.flat('sf', [list(zip(R * np.cos(an), R * np.sin(an)))], .10, .05, sm, par=e, rot=(math.radians(90), 0, 0)); s.merge('sth', [tube([(0, 0, .3), (0, 0, 40)], .012, 4)], '#7f93ad', par=e); s.st.append((e, z, r.uniform(0, 1.6), r.uniform(0, 6)))
        return s
    def moon(s, loc, R=1.2, phase=.80, emit=1.6):
        """a new moon cut from pale felt; phase 0 full, 1 nothing"""
        a = np.linspace(-math.pi / 2, math.pi / 2, 40); k = 2 * phase - 1; q = np.linspace(k, 1, 9)[:, None]; e = s.K.empty('moon', loc); o = s.K.grid('mo', R * q * np.cos(a)[None], 0 * q * a[None], R * np.sin(a)[None] + 0 * q, s.mat('moonm', '#fff0c4', .8, emit=emit, bump=(20, .3, .02)), par=e); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10; m.offset = 0; s.moons = getattr(s, 'moons', []) + [(e, R)]; s.merge('mth', [tube([(R * .3, 0, R * .9), (R * .3, 0, 40)], .012, 4)], '#7f93ad', par=e); return e
    def drift(s, t):  # what hangs on threads is never quite still
        for i, (e, x) in enumerate(s.cl): e.location.x = x + .05 * t; e.rotation_euler = (0, 0, .05 * math.sin(t * .8 + i))
        for e, z, d, p in s.st: e.rotation_euler = (0, .12 * math.sin(t * 1.1 + p), .4 * math.sin(t * .6 + p))
        if hasattr(s, 'sunp'): s.sunp.rotation_euler = (0, .10 * math.sin(t * .9), .06 * math.sin(t * .7))
    # ---- the ground
    def meadow(s, land=None, path=None, tufts=(), flowers=(), n=330000, x=(-7, 7), y=(-4.4, 10), c=('moss', 'moss2'), base='#6b7a30', L=.12, seed=5):
        K = s.K; land = land or (lambda X, Y: 0 * X); r = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(-34, 34, 240), np.linspace(-8, 26, 200)); K.grid('ground', X, Y, land(X, Y), s.felt(base)); px = r.uniform(*x, n); py = y[0] + (y[1] - y[0]) * r.random(n) ** 1.6; w = path(px, py) if path else 0 * px; on = r.random(n) < w; pick = r.random(n) < .55
        for sel, m, l, W in ((~on & pick, c[0], L, .0055), (~on & ~pick, c[1], L * .9, .0055), (on, 'path', .045, .005)):
            if sel.any(): P = np.stack([px[sel], py[sel], land(px[sel][None], py[sel][None])[0]], 1); s.merge('gr', [fuzz(P, np.tile((0., 0., 1.), (len(P), 1)), l * (.55 + .9 * noise(px[sel][None] * .9, py[sel][None] * .9, 21, 2)[0])[:, None], W, r, wild=.95)], m)
        s.bl = []; [s.tuft(*q, r=r, land=land) for q in tufts]; [s.flower(*q, r=r, land=land) for q in flowers]; return s
    def tuft(s, x, y, k=6, h=1., r=None, land=None):
        s.bl = getattr(s, 'bl', []); r = r or np.random.default_rng(int(abs(x * 100 + y * 10))); land = land or (lambda X, Y: 0 * X)
        for _ in range(k):
            H_ = h * r.uniform(.5, .95); w = .055 * h ** .5; bd = r.uniform(.1, .45) * H_; t = np.linspace(0, 1, 9); u = A([-1, 0, 1]); W = w * (1 - t ** 1.7) + .002; q = r.uniform(0, 6.3), r.uniform(0, .22) * h; bx, by = x + q[1] * math.cos(q[0]), y + q[1] * math.sin(q[0]); o = s.K.grid('blade', u[None] * W[:, None], np.abs(u)[None] * .35 * -W[:, None] + (bd * t ** 2)[:, None], np.repeat((H_ * t)[:, None], 3, 1), s.mat('gb%d' % r.integers(4), ('#6c7d33', '#8b9b45', '#b3b768', '#55652a')[int(r.integers(4))], .8, Specular_IOR_Level=.2), loc=(bx, by, float(land(A([[bx]]), A([[by]]))[0, 0]) - .02), rot=(r.uniform(-.15, .15), r.uniform(-.15, .15), r.uniform(0, 6.3))); s.bl.append((o, tuple(o.rotation_euler), r.uniform(0, 6)))
    def flower(s, x, y, h=.9, c='#f7efdc', R=.17, r=None, land=None):
        z = float(land(A([[x]]), A([[y]]))[0, 0]) if land else 0.; root = s.K.empty('flw', (x, y, z)); s.merge('stem', [tube(bez((0, 0, 0), (.05, 0, h * .5), (-.03, -.05, h)), .012)], '#6c7d33', par=root); e = s.K.empty('fl', (-.03, -.05, h), root); e.rotation_euler = (1.0, 0, 0); a = np.linspace(0, 1, 8); u = np.linspace(-1, 1, 5); W = R * .40 * np.sin(math.pi * np.clip(a * .92 + .06, 0, 1)) ** .7
        for j in range(9): s.K.grid('petal', u[None] * W[:, None], (.035 + a * R)[:, None] * np.ones(5), (.10 * R * np.sin(a * 2.4))[:, None] + .25 * W[:, None] * u[None] ** 2, s.mat('pt' + c, c, .8), par=e, rot=(0, 0, j * 2 * math.pi / 9))
        s.wool('heart', (0, 0, .02), (.055, .055, .035), 260, .02, 'gold', 9, par=e); getattr(s, 'bl', []).append((root, (0, 0, 0), x)); return root
    def wind(s, t, g=.03):
        for o, q, p in getattr(s, 'bl', []): o.rotation_euler = (q[0] + g * math.sin(t * 1.7 + p), q[1] + g * math.sin(t * 1.3 + p * 2), q[2])
    def sandy(s, land=None, c='sand', c2='#ecdcb8', n=230000, x=(-7, 7), y=(-3.6, 10), base=None):
        """sand of pale wool"""
        K = s.K; land = land or (lambda X, Y: 0 * X); r = np.random.default_rng(6); X, Y = np.meshgrid(np.linspace(-34, 34, 260), np.linspace(-8, 26, 240)); K.grid('floor', X, Y, land(X, Y), s.felt(base or c)); px = r.uniform(*x, n); py = y[0] + (y[1] - y[0]) * r.random(n) ** 1.5; s.merge('sandf', [fuzz(np.stack([px, py, land(px[None], py[None])[0]], 1), np.tile((0., 0., 1.), (n, 1)), .045, .006, r, wild=1.8)], c2); return s
    # ---- a room of the doll's house
    def room(s, wall='#a9c4b4', dots='linen', floor=('#c99c66', '#a5734a'), w=6.4, d=3.4, h=9., win=(1.4, 1.75), night=False, rug=('gold', 'coral'), rugat=(0, .3, 1.2), sides=True, y=2.0, skirt='#a8693a', dotz=2.7, paper='dots'):
        """back wall at y; the floor on z = 0. win: x and height of the window"""
        K = s.K; r = np.random.default_rng(8); f1, f2 = s.wood(floor[0]), s.wood(floor[1], .55); n = int(w / .56) + 1; K.box('fb', (w + 4, 9, .1), f2, .02, loc=(0, y - 4.4, -.07)); [K.box('plank', (.54, 9, .04), (f1, f2)[(i * 5) % 3 == 0], .010, loc=(-w / 2 - 1.6 + .555 * i, y - 4.5, -.02 + .003 * (i % 2))) for i in range(int((w + 3.2) / .555) + 1)]
        wm = s.felt(wall, .96, 14); wx, wz = win or (99, 0); ww, wh = 1.05, 1.15
        if win: x0, x1, z0, z1 = wx - ww / 2, wx + ww / 2, wz - wh / 2, wz + wh / 2; K.flat('bw', [[(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], [(x0, z0), (x0, z1), (x1, z1), (x1, z0)]], .14, 0, wm, loc=(0, y + .07, 0), rot=(math.pi / 2, 0, 0))
        else: K.box('bw', (w, .14, h), wm, .02, loc=(0, y + .07, h / 2))
        if sides: [K.box('sw', (.14, 5, h), wm, .02, loc=(k * (w / 2 + .05), y - 2.4, h / 2)) for k in (-1, 1)]
        K.box('sk', (w, .05, .20), s.wood(skirt, .5), .015, loc=(0, y - .02, .10))
        free = lambda x, z: not (win and abs(x - wx) < ww / 2 + .20 and abs(z - wz) < wh / 2 + .22)
        if dots and paper == 'stripes': s.merge('strip', [tube([(x, y - .004, z), (x, y - .004, z + .085)], .010, 5) for x in np.arange(-w / 2 + .2, w / 2, .30) for z in np.arange(.25, h - .2, .13) if free(x, z)], dots)
        elif dots and paper == 'sprigs': s.merge('sprig', [egg((x + g * .040, y - .006, z + .03), (.042, .010, .019), (0, -g * .7, 0)) for i in range(int(w / .5)) for j in range(int((dotz - .5) / .42)) for x, z in [(-w / 2 + .3 + .5 * i + .25 * (j % 2), .5 + .42 * j)] if free(x, z) for g in (-1, 1)] + [tube([(x, y - .004, z - .05), (x, y - .004, z + .02)], .006, 5) for i in range(int(w / .5)) for j in range(int((dotz - .5) / .42)) for x, z in [(-w / 2 + .3 + .5 * i + .25 * (j % 2), .5 + .42 * j)] if free(x, z)], dots)
        elif dots: s.merge('dots', [egg((-w / 2 + .35 + .52 * i + .26 * (j % 2), y - .01, .48 + .44 * j), (.055, .012, .055)) for i in range(int(w / .52)) for j in range(int((dotz - .5) / .44)) if not (win and abs(-w / 2 + .35 + .52 * i + .26 * (j % 2) - wx) < ww / 2 + .16 and abs(.48 + .44 * j - wz) < wh / 2 + .2)], dots)
        if win:
            m = s.mat('wsky', '#ffe9bf' if not night else '#22365a', .5, emit=1.0 if not night else .30); K.box('wp', (ww + .3, .02, wh + .3), m, 0, loc=(wx, y + .30, wz)); s.wsky = m; fr = s.felt('linen')
            if night: s.merge('wst', [egg((wx + q, y + .27, wz + z), (.022, .01, .022)) for q, z in ((-.3, .32), (.2, .40), (.34, .05), (-.12, .1), (-.36, -.2), (.1, -.3))], s.mat('star', '#f6cf6a', .9, emit=1.4))
            [K.box('fr', q, fr, .02, loc=(wx + a, y - (.03 if q[0] > q[2] else .024), wz + b)) for q, a, b in (((ww + .22, .09, .10), 0, wh / 2), ((ww + .34, .24, .10), 0, -wh / 2), ((.10, .09, wh + .1), ww / 2, 0), ((.10, .09, wh + .1), -ww / 2, 0), ((.045, .05, wh), 0, 0))]  # one bar only: a window here never makes a cross
        if rug: a = np.linspace(0, 2 * math.pi, 100); R = rugat[2]; K.lathe('rug', [(0, .02), (R * .96, .02), (R, 0)], s.felt(rug[0]), 90, loc=(rugat[0], rugat[1], .005)); s.merge('rugr', [tube(np.stack([k * R * np.cos(a), k * R * np.sin(a), 0 * a + .024], 1), .030, 7) for k in (.30, .52, .75, .97)], rug[1], loc=(rugat[0], rugat[1], .005))
        return s
    # ---- things
    def street(s, x=1.35, y=3.0, light=130):
        """what an open door of the old town shows: a sand street, two houses, a palm, a paper sky"""
        K = s.K; K.box('ssky', (30, .05, 16), s.mat('sskym', '#f0d6a2', .95, emit=.42), 0, loc=(x, y + 8, 6)); K.box('sgr', (16, 8, .05), s.felt('#d9c090'), 0, loc=(x, y + 4, -.03)); H_ = [s.house((x - .75, y + 2.9, 0), 1.25, 1., 1.55, '#d9a988', ((-.3, .95), (.3, .95)), .0), s.house((x + .95, y + 3.9, 0), 1.4, 1.1, 2.25, '#e8dcc0', ((-.35, 1.45), (.35, 1.45), (-.35, .8)), .3)]; p = s.palm(x + .28, y + 2.2, 2.3, .72, seed=4); a = K.area((x - .6, y + .2, 3.6), (x, y + 3.2, .6), 1.6, light, '#ffe6c2'); a.visible_camera = False; return dict(H=H_, p=p, light=a)
    def shelf(s, loc, w=1.0, d=.30): s.K.box('shf', (w, d, .06), s.wood('#a8693a'), .015, loc=loc); s.merge('shb', [tube([(loc[0] + k * w * .36, loc[1] + d / 2 - .02, loc[2] - .22), (loc[0] + k * w * .36, loc[1] - d * .3, loc[2] - .03)], .018, 6) for k in (-1, 1)], s.wood('#a8693a'))
    def house(s, loc, w=1.2, d=1.0, h=1.5, c='#e3c79a', wins=((-.3, .9), (.3, .9)), door=0., dome=False, rot=0., k=1.):
        """a small house of felt with a flat roof; every window is a thing of its own that can be lit: lit(i, on)"""
        K = s.K; e = K.empty('hs', loc); e.rotation_euler = (0, 0, rot); e.scale = (k,) * 3; K.box('hb', (w, d, h), s.felt(c), .04, par=e, loc=(0, 0, h / 2)); [K.box('par', q, s.felt(c), .02, par=e, loc=l) for q, l in (((w + .06, .07, .16), (0, -d / 2, h + .04)), ((w + .06, .07, .16), (0, d / 2, h + .04)), ((.07, d, .16), (-w / 2, 0, h + .04)), ((.07, d, .16), (w / 2, 0, h + .04)))]; s.stitches([(x, -d / 2 - .045, h - .10) for x in np.linspace(-w / 2 + .05, w / 2 - .05, 12)], 'linen', .10, .4, .010, lift=(0, 0, 0), par=e); W = []
        for x, z in wins: m = s.K.mat('win', '#ffc45e', .7, emit=0.); K.flat('wn', [[(-.10, -.13), (.10, -.13), (.10, .10), (.06, .16), (0, .18), (-.06, .16), (-.10, .10)]], .02, .004, m, par=e, loc=(x, -d / 2 - .012, z), rot=(math.pi / 2, 0, 0)); K.box('ws', (.28, .08, .035), s.wood('#a8693a'), .008, par=e, loc=(x, -d / 2 - .03, z - .155)); W.append(m)
        if door is not None: K.flat('dr', [[(-.15, 0), (.15, 0), (.15, .42), (.09, .52), (0, .55), (-.09, .52), (-.15, .42)]], .03, .005, s.wood('#8a5a34'), par=e, loc=(door, -d / 2 - .015, 0), rot=(math.pi / 2, 0, 0))
        if dome: K.lathe('dm', [(w * .36 * math.cos(a), h + .05 + w * .40 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 16)], s.felt(dome), 50, par=e)
        def lit(i, on=1.): m = W[i]; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = 3.2 * on; p.inputs['Base Color'].default_value = lin('#ffc45e' if on > .1 else '#3a4356'); p.inputs['Emission Color'].default_value = lin('#ffb84e')
        [lit(i, 0) for i in range(len(W))]; return dict(e=e, lit=lit, n=len(W))
    def town(s, y=9., z=-1.2, seed=3, n=(6, 5, 6), cs=('#e3c79a', '#d9a988', '#c9cfae', '#dcc7d0', '#e8dcc0', '#b9c9cf')):
        r = np.random.default_rng(seed); H_ = []
        for j, m in enumerate(n):
            for i in range(m): w, h = r.uniform(1.1, 1.6), r.uniform(1.1, 2.3); H_.append(s.house(((i - (m - 1) / 2) * 1.75 + r.uniform(-.2, .2), y + 2.0 * j, z + .12 * j), w, 1.1, h, cs[int(r.integers(len(cs)))], [(q * w * .26, h * v) for q in (-1, 1) for v in ((.62,) if h < 1.6 else (.45, .78))], r.uniform(-.1, .1), ('teal' if r.random() < .5 else 'coral') if r.random() < .22 else False, r.uniform(-.06, .06)))
        return H_
    def palm(s, x, y, h=2.6, k=1., dates=False, n=11, land=None, lean=.12, seed=1):
        """a palm of rolled felt; its crown is a thing of its own: turns and leans (returns root and crown)"""
        K = s.K; r = np.random.default_rng(seed); z = float(land(A([[x]]), A([[y]]))[0, 0]) if land else 0.; root = K.empty('palm', (x, y, z)); m = max(4, int(h / .20)); C = [(lean * h * .35 * (i / m) ** 2, 0, h * i / m) for i in range(m + 1)]
        s.merge('ptr', [egg(q, (.155 * k * (1.12 - .35 * i / m), .155 * k * (1.12 - .35 * i / m), h / m * .62)) for i, q in enumerate(C)], s.felt('#a9805a'), par=root); s.merge('ptz', [tube([(q[0] + .155 * k * (1.08 - .35 * i / m) * math.cos(a + i), q[1] + .155 * k * (1.08 - .35 * i / m) * math.sin(a + i), q[2]), (q[0] + .20 * k * math.cos(a + i), q[1] + .20 * k * math.sin(a + i), q[2] + .07)], (.03, .008), 4) for i, q in enumerate(C[:-1]) for a in np.linspace(0, 6.283, 6)[:-1]], '#8a6440', par=root)
        cr = K.empty('crown', C[-1], root); t = np.linspace(0, 1, 18)
        for i in range(n):
            a = 2 * math.pi * i / n + r.uniform(-.15, .15); L = k * r.uniform(1.0, 1.25); up = r.uniform(.25, .75) * L; X = L * t; Z = up * np.sin(t * 2.2) - .55 * L * t ** 2.2; W = .17 * k * np.sin(math.pi * np.clip(t * .93 + .05, 0, 1)) ** .55 * (1 - .30 * (np.arange(18) % 2)); v = A([-1, 0, 1]); o = s.K.grid('frond', np.repeat(X[:, None], 3, 1), W[:, None] * v[None], Z[:, None] - .45 * W[:, None] * np.abs(v)[None], s.felt(('#6c7d33', '#7f9142', '#8b9b45')[i % 3]), par=cr, rot=(0, 0, a)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .022; s.stitches(np.stack([X, 0 * X, Z + .012], 1)[1:-1], '#c9cf8a', .10, .4, .008, lift=(0, 0, .004), par=cr, rot=(0, 0, a))
        if dates: s.merge('dts', [p for a in np.linspace(.4, 6.7, 5)[:-1] for p in [tube(bez((0, 0, 0), (.18 * k * math.cos(a), .18 * k * math.sin(a), .10), (.30 * k * math.cos(a), .30 * k * math.sin(a), -.22 * k)), .014, 5)] + [egg((.30 * k * math.cos(a) + r.uniform(-.07, .07) * k, .30 * k * math.sin(a) + r.uniform(-.07, .07) * k, (-.24 - .035 * j) * k), (.034 * k, .034 * k, .050 * k)) for j in range(9)]], s.mat('gdate', '#d98f2c', .4, Coat_Weight=.4), par=cr)
        return dict(e=root, c=cr)
    def glove(s, c, k=1.):
        """a woollen glove that hangs by its cuff, fingers down; thumb(a) folds the thumb away"""
        e = s.K.empty('glove'); s.soft('gl', [brick((.26, .11, .28), (0, 0, -.22)), rod([(0, 0, 0), (0, 0, -.12)], .095)] + [rod([(x, 0, -.32), (x * 1.18, 0, -.32 - l)], .036) for x, l in ((-.10, .17), (-.034, .22), (.034, .20), (.10, .14))], c, (2200, .014, 1.3, .0024), .018, 3, par=e); s.merge('cf', [tube([(.10 * math.cos(a), .10 * math.sin(a), z) for a in np.linspace(0, 6.283, 24)], .020, 6) for z in (.0, -.035, -.07)], 'linen', par=e); j = s.K.empty('th', (-.10, 0, -.16), e); s.soft('thb', [rod([(0, 0, 0), (-.09, 0, -.09), (-.11, 0, -.19)], .040)], c, (500, .014, 1.3, .0024), .018, 3, par=j); e.scale = (k,) * 3
        def thumb(a): j.rotation_euler = (0, -2.0 * a, 0); j.location = (-.10 + .10 * a, .07 * a, -.16 - .02 * a)
        return dict(e=e, thumb=thumb)
    def cushion(s, loc, c='coral', k=1., par=None):
        e = s.K.empty('cushion', loc, par); s.soft('cush', [egg((0, 0, .09), (.36, .36, .085)), *[egg((x * .2, y * .2, .09), (.14, .14, .06)) for x in (-1, 1) for y in (-1, 1)]], c, (4000, .022, 1.3, .0028), .03, 6, par=e); a = np.linspace(0, 2 * math.pi, 50); s.stitches(np.stack([.375 * np.cos(a), .375 * np.sin(a), 0 * a + .09], 1), 'linen', .07, .4, .009, lift=(0, 0, 0), par=e); e.scale = (k,) * 3; return e
    def block(s, c, k=.26, par=None):
        """a toy block of felt with a sewn patch on every side"""
        e = s.K.empty('blk', par=par); s.soft('bl', [brick((k, k, k), (0, 0, 0))], c, (1500, .014, 1.2, .0024), .02, 2, par=e); q = .30 * k; P = [(-q, -q), (q, -q), (q, q), (-q, q), (-q, -q)]; f = .53 * k; s.stitches([(x, -f, z) for x, z in P], 'linen', .045, .4, .007, lift=(0, 0, 0), par=e); s.stitches([(f, x, z) for x, z in P], 'linen', .045, .4, .007, lift=(0, 0, 0), par=e); s.stitches([(-f, x, z) for x, z in P], 'linen', .045, .4, .007, lift=(0, 0, 0), par=e); return e
    def lamp(s, loc, k=.55, on=1., power=60, par=None):
        """the little lamp of the series"""
        K = s.K; e = K.empty('lamp', loc, par); g = s.mat('flame%g' % on, '#ffb04a', .9, emit=4.5 * on + .05); gl = s.mat('glass%g' % on, '#ffe2a8', .5, emit=.05 + .2 * on, Transmission_Weight=.6, IOR=1.1); F = s.felt('gold'); K.lathe('lb', [(0, 0), (.30, 0), (.32, .05), (.30, .12), (.24, .16), (0, .16)], F, par=e); K.lathe('lt', [(.27, .66), (.30, .70), (.22, .80), (.12, .90), (.05, .96), (0, .97)], F, par=e); K.lathe('lg', [(.22, .16), (.26, .30), (.26, .52), (.22, .67)], gl, par=e).visible_shadow = False; f = K.lathe('fl', [(0, .20), (.06, .25), (.085, .33), (.05, .44), (0, .55)], g, 32, par=e); f.visible_shadow = False
        for i in range(4): a = i * math.pi / 2 + .4; s.merge('lr', [tube([(.27 * math.cos(a), .27 * math.sin(a), .12), (.30 * math.cos(a), .30 * math.sin(a), .4), (.27 * math.cos(a), .27 * math.sin(a), .70)], .025, 6)], 'gold', par=e)
        a = np.linspace(-.3, math.pi + .3, 20); s.merge('lh', [tube(np.stack([.12 * np.cos(a), 0 * a, 1.05 + .12 * np.sin(a)], 1), .02, 6)], 'gold', par=e); e.scale = (k,) * 3; p = K.point((0, 0, .40), power * on, '#ffa64d', .07 * k, par=e); return dict(e=e, p=p, f=f, g=g, gl=gl)
    def table(s, loc, w=1.2, d=.8, h=.62, c='#d2a064', round_=False):
        m, m2 = s.wood(c), s.wood('#a8693a'); K = s.K; e = K.empty('table', loc)
        if round_: K.lathe('tt', [(0, h - .08), (w / 2 - .02, h - .08), (w / 2, h - .04), (w / 2 - .02, h), (0, h)], m, 70, par=e); K.lathe('tl', [(0, 0), (.24, 0), (.22, .05), (.07, .12), (.06, h - .19), (.14, h - .08), (0, h - .08)], m2, 40, par=e)
        else: K.box('tt', (w, d, .07), m, .025, par=e, loc=(0, 0, h - .035)); [K.lathe('tl', [(0, 0), (.035, 0), (.05, h - .07), (0, h - .07)], m2, 24, par=e, loc=(x * (w / 2 - .09), y * (d / 2 - .09), 0)) for x in (-1, 1) for y in (-1, 1)]
        return e
    def cup(s, loc, c='teal', k=1., par=None, fill=None):
        o = s.K.lathe('cup', [(0, .02), (.07, .02), (.09, .14), (.10, .14), (.08, 0), (0, 0)], s.felt(c), 40, loc=loc, par=par); o.scale = (k,) * 3
        if fill: q = s.K.lathe('cf', [(0, .115), (.084, .115)], s.mat('lq' + fill, fill, .1, Coat_Weight=.5), 30, loc=loc, par=par); q.scale = (k,) * 3
        return o
    def bowl(s, loc, R=.26, h=.15, c='#5d9a94', water=True, par=None):
        K = s.K; e = K.empty('bowl', loc, par); K.lathe('bw', [(0, 0), (R * .45, 0), (R * .50, .012), (R * .88, h * .60), (R, h), (R * .94, h), (R * .82, h * .60), (R * .44, .035), (0, .03)], s.mat('gz' + c, c, .30, bump=(9, .12, .006), Coat_Weight=.4), 80, par=e); s.stitches([(R * .80 * math.cos(q), R * .80 * math.sin(q), h * .50) for q in np.linspace(0, 6.283, 60)], 'linen', .085, .45, .007, lift=(0, 0, 0), par=e).scale = (1.03, 1.03, 1)
        if water: n = 60; X, Y = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 2 * math.pi, n)); o = K.grid('wt', X * R * .90 * np.cos(Y), X * R * .90 * np.sin(Y), 0 * X + h * .74, s.water(), par=e); return dict(e=e, w=o, X=X, Y=Y, R=R * .90, h=h * .74)
        return dict(e=e)
    def water(s): return s.mat('water', '#4fa3c4', .08, Transmission_Weight=.35, IOR=1.33, Coat_Weight=1.)
    def ripple(s, B, t, g=.006, f=9): o, X, Y = B['w'], B['X'], B['Y']; Z = B['h'] + g * np.sin(X * 14 - t * f) * (1 - .4 * X); o.data.vertices.foreach_set('co', np.stack([X * B['R'] * np.cos(Y), X * B['R'] * np.sin(Y), Z], -1).reshape(-1).astype(np.float32)); o.data.update()
    def drop(s, k=1., par=None): o = s.K.lathe('drop', [(0, .095), (.012, .075), (.034, .035), (.044, 0), (.034, -.032), (0, -.045)], s.mat('tear', '#6fc3ee', .04, Transmission_Weight=.55, IOR=1.36, Specular_IOR_Level=.9, Coat_Weight=1.), 28, par=par); o.scale = (k,) * 3; return o
    def puff(s, k=.2, c='#f1e2bf', seed=0): return s.wool('puff', (0, 0, 0), (k, k, k * .85), int(900 * k), k * .55, c, 90 + seed)
    def cloth(s, name, X, Y, Z, mat, th=.03, hair=None, off=-1, **kw):
        """a thick piece of cloth: a grid, with short wool on it if wanted"""
        m = s.felt(mat) if isinstance(mat, str) else mat; o = s.K.grid(name, X, Y, Z, m, **kw); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = th; q.offset = off
        if hair: r = np.random.default_rng(3); P, N = s.on(o.data, hair[0], r); N = np.where(N[:, 2:] < 0, -N, N) if abs(N[:, 2].mean()) > .2 else N; s.merge(name + 'h', [fuzz(P, N, hair[1], .003, r, wild=1.4)], m, **kw)
        return o
    def sheet(s, x, y, n, m, mat, th=.02, hair=0, **kw):
        """a cloth that can move: put(Z or (X, Y, Z)) sets its points"""
        X, Y = np.meshgrid(np.linspace(*x, n), np.linspace(*y, m)); mt = s.felt(mat) if isinstance(mat, str) else mat; o = s.K.grid('sheet', X, Y, 0 * X, mt, **kw)
        if th: q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = th; q.offset = -1
        def put(P): P = P if isinstance(P, tuple) else (X, Y, P); o.data.vertices.foreach_set('co', np.stack(P, -1).reshape(-1).astype(np.float32)); o.data.update()
        return dict(o=o, X=X, Y=Y, put=put)
    def patches(s, a, b, cs, k=6):
        """a quilt: squares of felt with sewn seams, as one picture for a grid of n x m"""
        import numpy as _n; n = 64; w, h = a * n, b * n; I = _n.zeros((h, w, 3)); r = _n.random.default_rng(k)
        for i in range(b):
            for j in range(a): c = cs[(i * 2 + j * 3 + int(r.integers(2))) % len(cs)]; I[i * n:(i + 1) * n, j * n:(j + 1) * n] = [int(s.COL.get(c, c)[q:q + 2], 16) for q in (1, 3, 5)]
        yy, xx = _n.mgrid[:h, :w]; seam = ((xx % n < 2) & (yy % 12 < 7)) | ((yy % n < 2) & (xx % 12 < 7)); I = I * (.88 + .24 * noise(xx / 9., yy / 9., 5, 2))[..., None]; I[seam] = (243, 230, 200); return _n.clip(I, 0, 255).astype(_n.uint8)
    def quilt(s, x, y, n, m, a, b, cs, th=.045):
        """a sheet() with patches on it"""
        q = s.sheet(x, y, n, m, 'linen', th); img = s.D.images.new('quilt%d' % len(s.D.images), a * 64, b * 64); P = s.patches(a, b, cs); img.pixels.foreach_set(np.concatenate([P / 255., np.ones(P.shape[:2] + (1,))], -1).astype(np.float32).reshape(-1)); img.pack()
        def tx(N, L, p): t = N.new('ShaderNodeTexImage'); t.image = img; L.new(t.outputs[0], p.inputs['Base Color'])
        me = q['o'].data; me.materials.clear(); me.materials.append(s.K.mat('quiltm', '#ffffff', .95, tex=tx, Sheen_Weight=.5, Specular_IOR_Level=.1)); uv = me.uv_layers.new(name='u'); V = np.stack([(q['X'] - x[0]) / (x[1] - x[0]), (q['Y'] - y[0]) / (y[1] - y[0])], -1).reshape(-1, 2); i = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', i); uv.data.foreach_set('uv', V[i].reshape(-1).astype(np.float32)); return q
    def ship(s, planks=9):
        """The toy boat: ribs, planks that can be nailed on one by one (n), a little house, a ramp on its near side. Its middle is at x = 0, the bow to +x, the keel at z = 0."""
        K = s.K; e = K.empty('ship'); W = lambda u: .46 * (1 - np.abs(u) ** 2.6) ** .62 + .004; top = lambda u: .62 + .26 * np.abs(u) ** 2.4; keel = lambda u: .30 * np.abs(u) ** 4; w1, w2 = s.wood('#c98f56', .6), s.wood('#b67a45', .6); P = []
        pt = lambda u, v: np.stack([1.18 * u, W(u) * np.sin(v * math.pi / 2), top(u) - (top(u) - keel(u)) * np.cos(v * math.pi / 2) ** .62], -1); V_ = np.linspace(-1, 1, 2 * planks + 1); U = np.linspace(-1, 1, 44)
        for i in range(planks):
            for g in (-1, 1): v0, v1 = V_[planks + g * i], V_[planks + g * (i + 1)]; q = np.linspace(v0 + .012 * g, v1 - .012 * g, 5); G = np.stack([pt(U, 0 * U + v) for v in q]); G = G if g < 0 else G[::-1]; o = K.grid('plank', G[..., 0], G[..., 1], G[..., 2], (w1, w2)[i % 2], par=e); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .035; m.offset = 0; s.merge('nails', [egg(tuple(pt(np.array([u]), np.array([(v0 + v1) / 2]))[0] + A([0, g * .018, 0])), (.016, .016, .016)) for u in (-.72, -.36, 0, .36, .72)], 'dark', par=o); P.append(o)
        ribs = s.merge('ribs', [tube(pt(0 * np.linspace(-1, 1, 24) + u, np.linspace(-1, 1, 24)) * A([1, .93, 1]) + A([0, 0, .02]), .028, 6) for u in np.linspace(-.85, .85, 9)] + [tube(pt(U, 0 * U) - A([0, 0, .015]), .035, 7)], w2, par=e); rail = s.merge('rail', [tube(pt(U, 0 * U + v), .034, 8) for v in (-1, 1)], w2, par=e); deck = K.grid('deck', *[a_ for a_ in (lambda u, v: (1.18 * u * .96, W(u) * .93 * v, .50 + .10 * np.abs(u) ** 2.4))(*np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 6)))], w1, par=e)
        h = K.empty('house', (-.12, 0, .50), e); wl = s.felt('linen'); K.box('hw', (.86, .56, .50), wl, .03, par=h, loc=(0, 0, .25)); rf = s.felt('coral')
        for g in (-1, 1): K.box('roof', (1.02, .46, .05), rf, .02, par=h, loc=(0, g * .19, .60), rot=(-g * .62, 0, 0))
        s.merge('gab', [(A([[x, -.28, .50], [x, .28, .50], [x, 0, .70]]), A([[0, 1, 2]])) for x in (-.43, .43)], wl, smooth=False, par=h); s.stitches([(x, -.375, .475) for x in np.linspace(-.5, .5, 12)], 'linen', .09, .4, .011, lift=(0, -.01, 0), par=h); gm = s.mat('hwin', '#ffcf6a', .6, emit=1.2)
        for x in (-.26, .02): K.lathe('win', [(0, .01), (.075, .01), (.085, 0)], gm, 30, par=h, loc=(x, -.285, .29), rot=(math.pi / 2, 0, 0)); a = np.linspace(0, 6.283, 30); s.merge('wr', [tube(np.stack([x + .088 * np.cos(a), 0 * a - .288, .29 + .088 * np.sin(a)], 1), .016, 6)], 'gold', par=h)
        K.flat('door', [[(-.085, 0), (.085, 0), (.085, .27), (.05, .33), (0, .35), (-.05, .33), (-.085, .27)]], .02, .005, s.felt('#7a4a2c'), par=h, loc=(.29, -.285, .02), rot=(math.pi / 2, 0, 0)); r = K.empty('ramp', (.17, -.44, .56), e); K.box('rmp', (.34, 1.10, .035), w1, .01, par=r, loc=(0, -.55, 0)); [K.box('rst', (.34, .03, .03), w2, .008, par=r, loc=(0, -.12 - .14 * i, .025)) for i in range(7)]; mast = s.merge('mast', [tube([(.62, 0, .5), (.62, 0, 1.62)], .028, 8)], w2, par=e); fl = s.sheet((0, .46), (-.13, .13), 14, 6, 'gold', .012, par=e, loc=(.64, 0, 1.47), rot=(math.pi / 2, 0, 0))
        def build(n):
            """n pairs of planks, then the deck, the house, the mast"""
            for i, o in enumerate(P): show_(o, i // 2 < n)
            [show_(o, n > planks) for o in (rail, deck, r)]; show_(h, n > planks + 1); [show_(o, False) for o in (mast, fl['o'])]; show_(ribs, n <= planks + 1)
        def ramp(a): r.rotation_euler = (a, 0, 0); show_(r, a > -1.4)
        def flag(t): fl['put'](.05 * np.sin(fl['X'] * 14 - t * 9) * fl['X'] / .46)
        ramp(.47); flag(0); return dict(e=e, build=build, ramp=ramp, flag=flag, r=r, h=h)
def show_(o, on): o.hide_render = not on; [show_(c, on) for c in o.children]
def tuftball(r, c, a): V, F = ico(3); c, a = A(c, float), A(a, float); d = ball(r, 420); nn = d / a; nn /= np.linalg.norm(nn, axis=1)[:, None]; w = 1 + .10 * (r.random((len(V), 1)) - .5); return [(c + V * a * w, F), fuzz(c + d * a, nn, .16, .010, r, wild=1.6)]
