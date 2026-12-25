"""What the three later Little Lantern films share: the felt world of ../lantern2 emptied of its own story, soft fused shapes with wool on them, a lamb, the evening, and a camera that glides from key to key."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D, D + '/lantern']
from kit3d import *
import toys
q = importlib.util.spec_from_file_location('lantern2_', D + '/lantern2/blender.py'); L2 = importlib.util.module_from_spec(q); q.loader.exec_module(L2); LN = L2.LN; lz, key = L2.lz, L2.key; A = np.array; LOW = .155
def gone(o): o.hide_render = True; [gone(c) for c in o.children]
def world(bpy, ctx, all=False):
    """lantern2's world. The ants, the horses, their home and the stone are put away; all: everything is, only the workshop stays."""
    S = L2.build(bpy, ctx); K = S['K']; S['bpy'] = bpy
    for e, b, h, an, lg, ld, k in S['ant']: gone(e); ld and gone(ld)
    for e, *_ in S['horse']: gone(e)
    for B, _ in S['bird']: gone(B['e'])
    for o in list(K.D.objects):
        n = o.name.split('.')[0]
        if all or n in ('mound', 'mfuzz', 'stone', 'door', 'win', 'puff', 'lamp') or n == 'stitch' and abs(o.location.x - L2.STONE[0]) < .3 and o.location.y < 3:
            if o.type not in ('LIGHT', 'CAMERA'): gone(o)
    if all: [K.D.objects.remove(o) for o in list(K.D.objects) if o.type == 'LIGHT']
    return S
def rod(S, P, R):
    """A closed tube (round ends), so that shapes can be fused."""
    P = A(P, float); R = np.broadcast_to(np.asarray(R, float), (len(P),)); a, b = P[0] - P[1], P[-1] - P[-2]; a /= np.linalg.norm(a); b /= np.linalg.norm(b)
    return S['tube'](np.concatenate([[P[0] + a * R[0] * .62, P[0] + a * R[0] * .5], P, [P[-1] + b * R[-1] * .5, P[-1] + b * R[-1] * .62]]), np.concatenate([[.002, R[0] * .72], R, [R[-1] * .72, .002]]), 14)
_iv = {}
def egg(S, c, a, rot=None):
    if 'v' not in _iv: _iv['v'], _iv['f'] = S['wool']((0, 0, 0), (1, 1, 1), 1, .001, 0, 0)[0]
    v = _iv['v'] * A(a, float)
    if rot is not None: import mathutils; v = v @ A(mathutils.Euler(rot).to_matrix()).T
    return v + A(c, float), _iv['f']
def soft(S, name, parts, mat, hair=None, vox=.04, it=8, fur=None, **kw):
    """Shapes melted into one felted body. hair: (fibres, length, how wild, width), combed by nothing."""
    K, bpy = S['K'], S['bpy']; o = S['merge']('tmp', parts, mat); m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m.use_smooth_shade = True; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it
    me = K.D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); K.D.objects.remove(o); me.materials.clear(); me.shade_smooth(); b = K.add(name, me, mat, **kw)
    if hair:
        n, L, wild, W = hair; me.calc_loop_triangles(); T = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); a, b_, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; N = np.cross(b_ - a, c - a); ar = np.linalg.norm(N, axis=1) + 1e-12; r = np.random.default_rng(len(V)); i = r.choice(len(T), n, p=ar / ar.sum()); u, v = r.random((2, n)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; P = a[i] + (b_ - a)[i] * u[:, None] + (c - a)[i] * v[:, None]; NN = (N / ar[:, None])[i]
        if (NN * (P - V.mean(0))).sum(1).mean() < 0: NN = -NN
        S['merge'](name + 'h', [S['fuzz'](P, NN, L, W, r, wild=wild)], fur or mat, **kw)
    return b
def stitches(S, P, mat, n=.16, gap=.5, r=.016, lift=None, **kw):
    """A running stitch along a line of points; lift: how far each stitch stands out, as a vector or one a point."""
    P = A(P, float); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); g = lambda s: A([np.interp(s, d, P[:, k]) for k in range(3)]); l = (0, 0, r * 1.2) if lift is None else lift
    return S['merge']('stitches', [S['tube']([g(s), g(s + n * (1 - gap) / 2) + A(l), g(s + n * (1 - gap))], r, 5) for s in np.arange(0, d[-1] - n * .5, n)], mat, **kw)
def eye(S, r, loc, par, side, spark=True):
    """A glass bead sewn on, looking along y * side, with its small light."""
    K = S['K']; o = K.lathe('eye', [(0, r), (r * .62, r * .78), (r * .92, r * .3), (r, -r * .1), (r * .8, -r * .6), (0, -r)], S['bead'], 28, loc=loc, par=par); return o
def lamb(S, c='cream', f='brown', seed=0):
    """About 1.9 long, faces +x, its feet on z = 0."""
    K, F = S['K'], S['F']; r = np.random.default_rng(50 + seed); e = K.empty('lamb'); b = K.empty('lb', (0, 0, .98), e); d = LN.ball(r, 90); P = [egg(S, (0, 0, 0), (.74, .46, .46))]
    P += [egg(S, x * A([.70, .44, .44]), (q, q, q)) for x, q in zip(d, r.uniform(.12, .19, 90))]; soft(S, 'fleece', P, F[c], (15000, .085, 1.7, .0055), .035, 3, par=b)
    h = K.empty('lh', (.74, 0, .34), b); soft(S, 'face', [egg(S, (.10, 0, .06), (.24, .20, .22)), egg(S, (.27, 0, -.04), (.19, .145, .14))], F[f], (2500, .035, 1.2, .003), .03, 6, par=h); P = [egg(S, x * A([.17, .20, .14]) + A([-.03, 0, .22]), (.09, .09, .09)) for x in LN.ball(r, 16)]; soft(S, 'cap', P, F[c], (2600, .07, 1.7, .005), .03, 3, par=h)
    S_ = []
    for s in (-1, 1):
        j = K.empty('ear', (-.02, s * .17, .13), h); soft(S, 'earf', [egg(S, (0, s * .16, -.02), (.075, .19, .035), (s * .35, 0, 0))], F[f], (500, .03, 1.2, .003), .025, 4, par=j); S_.append((j, s)); eye(S, .05, (.235, s * .150, .12), h, s)
        S['merge']('nos', [S['tube']([(.445, s * .035, -.02), (.455, s * .06, -.035)], .011, 5)], S['bead'], par=h)
    S['merge']('smile', [S['tube']([(.40, y, -.12 + .9 * y * y - .012 * (abs(y) < .02)) for y in np.linspace(-.085, .085, 9)], .009, 5)], S['bead'], par=h); lg = []
    for i, (x, y) in enumerate(((.42, -.22), (.42, .22), (-.42, -.22), (-.42, .22))): j = K.empty('ll', (x, y, .80), e); soft(S, 'leg', [rod(S, [(0, 0, 0), (0, 0, -.35), (.01, 0, -.66)], (.10, .085, .075))], F[f], (900, .03, 1.2, .003), .025, 3, par=j); K.lathe('hoof', [(0, -.80), (.095, -.80), (.10, -.74), (.08, -.62), (0, -.60)], F['ant'], 28, par=j); lg.append(j)
    soft(S, 'ltail', [egg(S, (-.80, 0, .10), (.15, .10, .13))], F[c], (900, .08, 1.6, .005), .03, 3, par=b); return dict(e=e, b=b, h=h, ear=S_, leg=lg)
def trot(M, h, go, s, wild=.5):
    for i, j in enumerate(M['leg']): f = s * 5.2 + (0, math.pi, math.pi, 0)[i]; j.rotation_euler = (0, -wild * math.sin(f) * go, 0); j.location.z = .80 + .07 * max(0, math.cos(f)) * go
    M['b'].location.z = .98 + .05 * abs(math.sin(s * 5.2)) * go; M['b'].rotation_euler = (0, .04 * math.sin(s * 5.2) * go, 0)
    for j, k in M['ear']: j.rotation_euler = (k * (-.25 + .3 * math.sin(h * 5 + k) * max(go, .3)), 0, 0)
def evening(S, h, DUSK, lamp=170, dark=(.30, .55)):
    night = ease(DUSK, DUSK + 4.0, h); S['sunp'].location = (S.get('sunx', 9.5), 38, 21 - 24 * ease(DUSK - .2, DUSK + 3.2, h)); S['sunp'].rotation_euler = (0, .10 * math.sin(h * .9), .06 * math.sin(h * .7))
    for (e, x, j), z in zip(S['cl'], S['cl0']): e.location.x = x + .06 * h; e.location.z = z * .62 + 1 + 60 * ease(DUSK, DUSK + 4, h); e.rotation_euler = (0, 0, .05 * math.sin(h * .8 + j))
    for e, z, d_, p_ in S['star']: e.location.z = z + 45 * (1 - ease(DUSK + .5 + d_, DUSK + 2.9 + d_, h)); e.rotation_euler = (0, .12 * math.sin(h * 1.1 + p_), .5 * math.sin(h * .6 + p_))
    for o, e0 in S['sun']: o.data.energy = e0 * mix(1, dark[0], night); o.data.color = [mix(x, y, night) for x, y in zip(lin('#ffe0ac'), lin('#8fa9e8'))][:3]
    for o, e0 in S['area']: o.data.energy = e0 * mix(1, dark[1], night)
    k = S['skym'].inputs; k['Base Color'].default_value = [mix(x, y, night) for x, y in zip(lin('#f5d9a0'), lin('#33475f'))]; k['Emission Color'].default_value = [mix(x, y, night) for x, y in zip(lin('#f5d9a0'), lin('#3a5270'))]; k['Emission Strength'].default_value = mix(.38, .30, night); S['bg'].inputs[0].default_value = [mix(x, y, night) for x, y in zip(lin('#cfd9d2'), lin('#5a78b8'))]; S['bg'].inputs[1].default_value = mix(.55, .22, night)
    lit(S, h, DUSK + 1.2, lamp); return night
def lit(S, h, t0, lamp):
    n = ease(t0, t0 + 1.2, h) * (1 + .05 * math.sin(h * 11) + .04 * math.sin(h * 17)); S['lp'].data.energy = lamp * n; S['flame'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.5 * n; S['glassm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .22 * n
def seat(k, base, yb, low):
    """a camera key aimed so that the foot of its subject stands at yb of the height: the words begin under it"""
    a, b, lens, f = k; a, b, base = A(a, float), A(b, float), A(base, float); n = b[:2] - a[:2]; dh = np.linalg.norm(n); v = base - a; p = math.atan2(v[2], v[:2] @ (n / dh)) + math.atan((yb - .5) * 64 / lens); z = a[2] + dh * math.tan(p); to = A([b[0], b[1], z])
    for _ in range(4): to[2] = z + low * 30 / lens * np.linalg.norm(to - a)
    return a, to, lens, f
def glide(K, t, low=LOW):
    """K: (time, (from, to, lens, focus)); the picture sits high, the words stand under it."""
    t = max(t, 1e-4)
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: q = ease(a, b, t); x = [mix(A(m, float), A(n, float), q) for m, n in zip(x, y)]; break
    else: x = K[-1][1]
    x = [A(v, float) for v in x]; d = np.linalg.norm(x[1] - x[0]); return x[0], x[1] - A([0, 0, low * d * 30 / float(x[2])]), float(x[2]), x[3]
