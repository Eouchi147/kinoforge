"""Little Lantern, a preview: a tiny world sewn from felt, wool and paper. An ant feels the ground shake, climbs a wooden spool to look, sees an army of huge horses, and calls her friends home before she goes in herself (Qur'an 27:18). One unbroken shot. The characters move twelve times a second, like puppets moved by hand. The king and his soldiers are never shown, only the legs of the horses."""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
DURATION = 14.; SETTINGS = {'samples': 48, 'denoise': True, 'look': 'AgX - Medium High Contrast', 'max_bounces': 5, 'exposure': .25}
HOME = np.array([-6.4, 2.6]); DOOR = HOME + (.55, -2.02); SPOOL = np.array([-.75, 1.05]); TOP = 1.5; HERO = 3; BOOM = (3.3, 4.25, 5.1, 5.9, 6.6, 7.3, 8.0, 8.7, 9.4, 10.1, 10.8, 11.5, 12.2)
def land(X, Y): return .55 * (noise(X * .13 + 5, Y * .13 + 2, 4, 3) - .5) * np.clip(np.hypot(X + 1, (Y - .2) * 1.6) / 5, .12, 1)
def lz(x, y): return float(land(np.array([[x]]), np.array([[y]]))[0, 0])
def path(Y, X): return np.exp(-((Y - .12 * np.sin(X * .7) + .05) / .62) ** 4)
def fuzz(P, N, L, W, r, comb=(0, 0, 0), wild=.5):
    """Fibres as thin bent blades, so a whole fleece is one mesh and copies cost nothing."""
    n = len(P); d = N + wild * (r.random((n, 3)) - .5) + np.array(comb); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, r.random((n, 3)) - .5); s /= np.linalg.norm(s, axis=1)[:, None] + 1e-9; l = L * r.uniform(.5, 1.25, n)[:, None]; b = np.cross(d, s) * l * r.uniform(-.45, .45, n)[:, None]
    a, m, e = P - N * L * .15, P + d * l * .55 + b * .4, P + d * l + b * 1.2; v = np.stack([a - s * W, a + s * W, m - s * W * .8, m + s * W * .8, e], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 5; return v, np.concatenate([i + (0, 1, 3), i + (0, 3, 2), i + (2, 3, 4)])
def ball(r, n): z = r.uniform(-1, 1, n); a = r.uniform(0, 2 * math.pi, n); q = np.sqrt(1 - z * z); return np.stack([q * np.cos(a), q * np.sin(a), z], 1)
def build(bpy, ctx):
    import bmesh, mathutils; K = Kit(bpy); r = np.random.default_rng(5); S = dict(K=K); K.world('#cfd9d2', .55)
    def felt(name, c, rough=.95, b=22): return K.mat(name, c, rough, bump=(b, .35, .03), Sheen_Weight=.55, Sheen_Roughness=.5, Specular_IOR_Level=.1)
    F = {k: felt(k, c) for k, c in dict(moss='#8b9a4c', moss2='#a3ad5c', olive='#5f6d2f', path='#e6cf9c', ant='#8a3f22', ant2='#a4502a', gold='#edad33', linen='#f3e6c8', home='#c98a4e', home2='#b57840', brown='#7a4a2c', cream='#ead9bb', grey='#8c8276', coral='#d9694a', teal='#5d9a94').items()}
    paper = lambda n, c: K.mat(n, c, .8, bump=(60, .12, .004), Specular_IOR_Level=.2); bead = K.mat('bead', '#0b0908', .06, Coat_Weight=1.); wood = K.mat('wood', '#d2a064', .5, bump=(14, .15, .01)); wire = felt('wire', '#5a2614')
    def merge(name, parts, mat, smooth=True, **kw):
        o = 0; V, T = [], []
        for v, f in parts: V.append(v); T.append(f + o); o += len(v)
        V, T = np.concatenate(V), np.concatenate(T); m = K.D.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); m.loops.add(len(T) * 3); m.loops.foreach_set('vertex_index', T.reshape(-1).astype(np.int32)); m.polygons.add(len(T)); m.polygons.foreach_set('loop_start', np.arange(len(T)) * 3); m.update(calc_edges=True); m.shade_smooth(); return K.add(name, m, mat, **kw) if mat else m
    def ico(sub): b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); b.verts.ensure_lookup_table(); v = np.array([q.co for q in b.verts]); f = np.array([[q.index for q in p.verts] for p in b.faces]); b.free(); return v, f
    IV, IF = ico(4)
    def wool(c, a, n, L, seed=0, lump=.05):  # a felted ball: centre, radii, fibres
        q = np.random.default_rng(seed); a = np.array(a); w = 1 + lump * (noise(IV[:, :1] * 1.6 + 3 + seed, IV[:, 1:2] * 1.6 + IV[:, 2:] * 1.3, seed, 3) - .5) * 2; d = ball(q, n); nn = d / a; nn /= np.linalg.norm(nn, axis=1)[:, None]; v, f = fuzz(np.array(c) + d * a, nn, L, .0035, q, wild=1.5); return [(np.array(c) + IV * a * w, IF), (v, f)]
    def tube(P, R, seg=8):
        P = np.array(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s = np.cross(T, (.3, .9, .2)); s /= np.linalg.norm(s, axis=1)[:, None]; u = np.cross(T, s); a = np.linspace(0, 2 * math.pi, seg, endpoint=False); R = np.broadcast_to(np.asarray(R, float), (len(P),))
        v = (P[:, None] + R[:, None, None] * (np.cos(a)[None, :, None] * s[:, None] + np.sin(a)[None, :, None] * u[:, None])).reshape(-1, 3); f = [];
        for i in range(len(P) - 1):
            for j in range(seg): k = (j + 1) % seg; A, B, C_, D = i * seg + j, i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j; f += [(A, B, C_), (A, C_, D)]
        return v, np.array(f)
    bez = lambda *p: [tuple(sum(math.comb(len(p) - 1, i) * (1 - t) ** (len(p) - 1 - i) * t ** i * np.array(q, float) for i, q in enumerate(p))) for t in np.linspace(0, 1, 12)]
    # the ground: felt with a trodden path of pale wool
    X, Y = np.meshgrid(np.linspace(-34, 34, 500), np.linspace(-7, 40, 380)); gp = np.stack([X, Y, land(X, Y)], -1)
    def gt(n, l, p):
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = .8; w = n.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.inputs[6].default_value = lin('#7f8f43'); w.inputs[7].default_value = lin('#a9b160'); l.new(c.outputs['Object'], q.inputs[0]); l.new(q.outputs[0], w.inputs[0]); l.new(w.outputs[2], p.inputs['Base Color'])
    K.grid('ground', X, Y, gp[..., 2], K.mat('ground', '#8b9a4c', .97, tex=gt, Sheen_Weight=.5, Specular_IOR_Level=.05)); n = 420000; px = r.uniform(-11, 9, n); py = -4.6 + 15 * r.random(n) ** 1.5; w = path(py, px); on = r.random(n) < w
    for nm, sel, mt, L in (('g1', ~on & (r.random(n) < .55), F['moss'], .15), ('g2', ~on & (r.random(n) >= .55), F['moss2'], .13), ('g3', on, F['path'], .05)):
        P = np.stack([px[sel], py[sel], land(px[sel][None], py[sel][None])[0]], 1); L = L * (.55 + .9 * noise(px[sel][None] * .9, py[sel][None] * .9, 21, 2)[0])[:, None]; N = np.tile((0., 0., 1.), (len(P), 1)); q = np.random.default_rng(3); d = N + 1.1 * (q.random((len(P), 3)) - .5); d[:, 2] = np.abs(d[:, 2]); s = np.cross(d, q.random((len(P), 3)) - .5); s /= np.linalg.norm(s, axis=1)[:, None]; W = .006
        a, m, e = P, P + d * L * .6 + s * L * .1, P + d * L + np.cross(d, s) * L * .35; v = np.stack([a - s * W, a + s * W, m - s * W * .8, m + s * W * .8, e], 1).reshape(-1, 3); i = np.arange(len(P))[:, None] * 5; merge(nm, [(v, np.concatenate([i + (0, 1, 3), i + (0, 3, 2), i + (2, 3, 4)]))], mt)
    # the paper grass, each blade cut and folded, and flowers of paper with a wool heart
    gr = [paper('b%d' % i, c) for i, c in enumerate(('#6c7d33', '#8b9b45', '#b3b768', '#55652a'))]; S['blade'] = []
    def blade(h, w, bend): t = np.linspace(0, 1, 9); u = np.array([-1, 0, 1]); W = w * (1 - t ** 1.7) + .004; return np.stack([(u[None] * W[:, None]), np.abs(u)[None] * .35 * -W[:, None] + (bend * t ** 2)[:, None], np.repeat((h * t * (1 - .12 * bend * t))[:, None], 3, 1)], -1)
    BL = []
    for i in range(6): G = blade(1.7 + .35 * i, .12 + .012 * (i % 3), .35 + .13 * i); o = K.grid('bl', G[..., 0], G[..., 1], G[..., 2], None); BL.append(o.data); K.D.objects.remove(o)
    def tuft(x, y, k, s=1.):
        for _ in range(k):
            m = BL[int(r.integers(6))].copy() if len(BL) < 7 else BL[0]; m.materials.clear(); m.materials.append(gr[int(r.integers(4))]); a, q = r.uniform(0, 6.3), r.uniform(0, .42) * s; bx, by = x + q * math.cos(a), y + q * math.sin(a); o = K.add('blade', m, loc=(bx, by, lz(bx, by) - .03), rot=(r.uniform(-.12, .12), r.uniform(-.12, .12), r.uniform(0, 6.3))); o.scale = (s, s, s * r.uniform(.7, 1.2)); S['blade'].append((o, tuple(o.rotation_euler), r.uniform(0, 6.3), r.uniform(.6, 1.2)))
    for x, y, k, s in ((2.7, 1.7, 8, .8), (-3.0, 1.9, 7, .75), (4.6, 1.3, 7, .9), (6.6, 2.4, 9, 1.), (1.2, 2.9, 7, .8), (-2.2, 3.7, 9, .9), (3.4, 4.6, 10, 1.1), (-9.4, 1.6, 8, .9), (-10.5, 3.8, 9, 1.1), (0, 6.2, 9, 1.), (-4.2, -1.5, 5, .55), (1.6, -1.35, 5, .5), (5.4, -1.5, 6, .6), (-8.3, -1.0, 5, .6), (7.8, 5.4, 9, 1.2), (-3.4, 7.0, 9, 1.1)): tuft(x, y, k, s)
    def flower(x, y, h, c, R=.42):
        zz = lz(x, y); P = bez((0, 0, 0), (.1, 0, h * .5), (-.05, -.12, h)); v = [tube(P, .025)]; merge('stem', v, gr[0], loc=(x, y, zz)); e = K.empty('fl', (x - .05, y - .12, zz + h)); e.rotation_euler = (1.0, 0, 0)
        for j in range(9):
            a = np.linspace(0, 1, 9); u = np.linspace(-1, 1, 5); W = .16 * np.sin(math.pi * np.clip(a * .92 + .06, 0, 1)) ** .7; G = np.stack([(u[None] * W[:, None]), (.08 + a * R)[:, None] * np.ones(5), (.10 * np.sin(a * 2.4))[:, None] + .25 * W[:, None] * u[None] ** 2], -1); o = K.grid('petal', G[..., 0], G[..., 1], G[..., 2], c, par=e); o.rotation_euler = (0, 0, j * 2 * math.pi / 9)
        merge('heart', wool((0, 0, .07), (.13, .13, .09), 700, .05, 9), F['gold'], par=e); S['blade'].append((e, tuple(e.rotation_euler), r.uniform(0, 6), .5))
    cp = [paper('p%d' % i, c) for i, c in enumerate(('#f7efdc', '#e58a63', '#f0c04f', '#7fb3ac'))]
    for x, y, h, i in ((2.2, 2.1, 1.9, 0), (3.1, 2.5, 2.5, 1), (-2.7, 2.6, 2.1, 2), (5.2, 2.1, 2.2, 3), (-1.7, 4.4, 2.9, 0), (-9.7, 2.6, 2.4, 1), (1.7, 5.4, 3.0, 2), (-4.0, 5.4, 2.6, 3), (6.9, 3.6, 2.8, 0)): flower(x, y, h, cp[i])
    # wool pebbles that hop when the ground shakes
    S['peb'] = []
    for i in range(22):
        x, y = r.uniform(-8, 6), r.choice([-1, 1]) * r.uniform(.75, 1.5) - .1; q = r.uniform(.07, .19)
        if abs(x - SPOOL[0]) < 1 and y > 0 or (abs(x - DOOR[0]) < 1.4 and y > 0): continue
        S['peb'].append((merge('peb', wool((0, 0, 0), (q, q * .9, q * .7), 500, .05, 40 + i), F[('linen', 'grey', 'coral', 'teal', 'gold')[i % 5]], loc=(x, y, lz(x, y) + q * .55)), lz(x, y) + q * .55, r.uniform(.6, 1.3), r.uniform(-1, 1)))
    # a wooden spool, wound with thread
    z0 = lz(*SPOOL); K.lathe('sp', [(0, 0), (.62, 0), (.66, .05), (.66, .13), (.6, .2), (.36, .24), (.36, 1.26), (.6, 1.3), (.66, 1.37), (.66, 1.45), (.62, TOP), (.1, TOP), (.1, TOP - .1), (0, TOP - .1)], wood, loc=(*SPOOL, z0)); a = np.linspace(0, 2 * math.pi * 26, 26 * 40); merge('thr', [tube(np.stack([.42 * np.cos(a), .42 * np.sin(a), .27 + .96 * a / a[-1]], 1), .021, 6)], felt('thread', '#d9694a', .6), loc=(*SPOOL, z0))
    # the home: a felted mound with a round door and warm windows
    hz0 = lz(*HOME); q = np.random.default_rng(8); prof = lambda h: 2.35 * (1 - h) ** .62 * (1 + .10 * np.sin(h * 9)); A, H = np.meshgrid(np.linspace(0, 2 * math.pi, 220), np.linspace(0, .995, 120)); lum = 1 + .10 * (noise(np.cos(A) * 1.5 + 4, np.sin(A) * 1.5 + H * 3, 6, 3) - .5) * 2; R = prof(H) * lum; K.grid('mound', R * np.cos(A), R * np.sin(A), H * 3.5, F['home'], loc=(*HOME, hz0 - .05))
    n = 60000; h = q.random(n) ** 1.25 * .985; a = q.uniform(0, 2 * math.pi, n); R = prof(h) * (1 + .10 * (noise(np.cos(a)[None] * 1.5 + 4, np.sin(a)[None] * 1.5 + h[None] * 3, 6, 3)[0] - .5) * 2); P = np.stack([R * np.cos(a), R * np.sin(a), h * 3.5], 1); N = np.stack([np.cos(a), np.sin(a), np.full(n, .55)], 1); N /= np.linalg.norm(N, axis=1)[:, None]; merge('mfuzz', [fuzz(P, N, .09, .005, q, wild=1.6)], F['home2'], loc=(*HOME, hz0 - .05))
    glow = K.mat('glow', '#ff9a35', .9, emit=1.7); dz = lz(*DOOR); D = K.empty('door', (DOOR[0], DOOR[1], dz + .62)); D.rotation_euler = (math.radians(-6), 0, .13); S['door'] = D
    c = K.lathe('in', [(0, 0), (.62, 0), (.62, .7)], K.mat('hall', '#6b3a1c', .95), par=D, rot=(math.radians(90), 0, 0), loc=(0, .55, 0)); lamp = K.point((0, .25, .2), 9, '#ffb45c', .08, par=D); S['lamp'] = lamp; a = np.linspace(0, 2 * math.pi, 90); merge('rim', [tube(np.stack([.68 * np.cos(a), 0 * a, .68 * np.sin(a)], 1), .085, 10)] + [tube([(.62 * math.cos(b), -.085, .62 * math.sin(b)), (.69 * math.cos(b), -.10, .69 * math.sin(b)), (.76 * math.cos(b), -.075, .76 * math.sin(b))], .014, 6) for b in np.linspace(0, 2 * math.pi, 30, endpoint=False)], F['gold'], par=D)
    dl = K.empty('leaf', (1.5, -.16, 0), par=D); K.lathe('leaf', [(0, -.05), (.66, -.05), (.68, 0), (.66, .05), (0, .05)], F['coral'], par=dl, rot=(math.radians(90), 0, 0)); merge('st', [tube([(.56 * math.cos(b), -.055, .56 * math.sin(b)), (.56 * math.cos(b + .07), -.075, .56 * math.sin(b + .07)), (.56 * math.cos(b + .14), -.055, .56 * math.sin(b + .14))], .014, 6) for b in np.linspace(0, 2 * math.pi, 26, endpoint=False)], F['linen'], par=dl); merge('knob', wool((.3, -.12, 0), (.09, .09, .09), 300, .03, 2), F['gold'], par=dl); S['leaf'] = dl
    for x, z, s in ((-.75, 1.75, .24), (.62, 2.05, .2), (1.25, 1.35, .2)): t = z / 3.5; y = -math.sqrt(max(.01, prof(t) ** 2 - x * x)) * 1.0; e = K.empty('win', (HOME[0] + x, HOME[1] + y - .06, hz0 + z)); e.rotation_euler = (math.radians(-32), 0, math.atan2(x, -y)); K.lathe('w', [(0, 0), (s, 0)], glow, par=e, rot=(math.radians(90), 0, 0)); merge('wr', [tube(np.stack([s * np.cos(a), 0 * a, s * np.sin(a)], 1), .045, 8)], F['linen'], par=e)
    # hills of cut felt with a running stitch, a paper sky, a sun and clouds on threads
    def hill(y, z, amp, c, st, seed, f): x = np.linspace(-46, 46, 160); h = z + amp * noise(x[None] * f + seed, x[None] * 0 + seed, seed, 3)[0]; K.flat('hill', [[(-46, -8)] + list(zip(x, h)) + [(46, -8)]], .35, .08, felt('h%d' % seed, c), loc=(0, y, 0), rot=(math.radians(90), 0, 0)); u = np.arange(-40, 40, .62); g = lambda v: float(np.interp(v, x, h)) - .42; merge('stitch', [tube([(v, -.27, g(v)), (v + .17, -.31, g(v + .17)), (v + .34, -.27, g(v + .34))], .045, 5) for v in u], felt('s%d' % seed, st), loc=(0, y, 0))
    hill(15.5, 1.0, 5.5, '#a7ad58', '#f3e6c8', 3, .07); hill(22, 3.6, 8.5, '#7f9550', '#dfe0a8', 7, .055); hill(30, 7.5, 12, '#67907f', '#cfe0cf', 12, .045); K.mesh('sky', [(-4000, 44, -10), (4000, 44, -10), (4000, 44, 4000), (-4000, 44, 4000)], [(0, 1, 2, 3)], K.mat('skyp', '#f5d9a0', 1, emit=.38, bump=(9, .1, .05), Specular_IOR_Level=0)); th = felt('string', '#8a7a58')
    sn = K.empty('sun', (9.5, 38, 33)); S['sunp'] = sn; K.lathe('sd', [(0, .3), (3.0, .3), (3.1, .15), (3.0, 0), (0, 0)], F['gold'], par=sn, rot=(math.radians(90), 0, 0)); ry = paper('ray', '#f3c65c')
    for j in range(16): b = j * math.pi / 8; o = K.mesh('ray', [(-.42, 0, 3.5), (.42, 0, 3.5), (0, 0, 5.1 + .5 * (j % 2))], [(0, 1, 2)], ry, par=sn); o.rotation_euler = (0, b, 0)
    merge('sth', [tube([(0, 0, 5), (0, 0, 40)], .04, 5)], th, par=sn); S['cl'] = []
    for i, (x, y, z, s) in enumerate(((-13, 33, 28, 1.5), (0, 35, 38, 1.2), (17, 31, 24, 1.3))): e = K.empty('cl', (x, y, z)); merge('cloud', sum([wool((cx * s, 0, cz * s), (cr * s, cr * s * .6, cr * s * .85), 3500, .3, 60 + j + i * 9, .1) for j, (cx, cz, cr) in enumerate(((-2.3, 0, 1.2), (-.8, .7, 1.7), (1.1, .5, 1.5), (2.5, -.1, 1.05)))], []), F['linen'], par=e); merge('cth', [tube([(-.5, 0, s), (-.5, 0, 50)], .04, 5)], th, par=e); S['cl'].append((e, x, i))
    # the ants
    AB = [merge('body%d' % i, wool((-.60, 0, .47), (.39, .30, .30), 2600, .06, 11 + i) + wool((0, 0, .46), (.21, .17, .18), 900, .05, 14 + i), None) for i in range(2)]; HD = merge('head', wool((.16, 0, .06), (.27, .27, .26), 1700, .05, 17), None); EY = merge('eye', [(IV * .082, IF)], None); LG = []
    for s in (-1, 1):
        for fx in (.55, 0, -.6): LG.append((s, fx, merge('leg', [tube(bez((0, 0, 0), (fx * .3, s * .20, .20), (fx * .62, s * .42, .12), (fx * .8, s * .46, -.40)), np.linspace(.034, .022, 12), 7)], None)))
    AN = [merge('antn', [tube(bez((0, 0, 0), (.08, s * .05, .24), (.30, s * .13, .42), (.42, s * .15, .30)), .017, 6), (np.array((.42, s * .15, .30)) + IV * .042, IF)], None) for s in (-1, 1)]; own = lambda m, mt: (m.materials.clear(), m.materials.append(mt), m)[2]
    for m in [HD, *AB]: own(m, F['ant'])
    own(AB[1], F['ant2']); own(EY, bead); [own(m, wire) for *_, m in LG]; [own(m, wire) for m in AN]; load = [merge('seed%d' % i, wool((0, 0, 0), a, 900, .045, 70 + i), None) for i, a in enumerate(((.27, .2, .2), (.2, .24, .2), (.3, .17, .16)))]; [own(m, F[c]) for m, c in zip(load, ('gold', 'coral', 'linen'))]; S['ant'] = []
    white = K.mat('spark', '#ffffff', .3, emit=.6)
    for k in range(8):
        e = K.empty('ant'); b = K.empty('b', par=e); K.add('body', AB[k % 2], par=b); h = K.empty('h', (.27, 0, .56), par=b); K.add('head', HD, par=h); an = []
        for s, m in zip((-1, 1), AN): an.append(K.add('an', m, loc=(.20, s * .10, .28), par=h))
        for s in (-1, 1): K.add('ey', EY, loc=(.345, s * .135, .135), par=h); K.lathe('sp', [(0, .02), (.014, .014), (.02, 0)], white, 12, loc=(.415, s * .150 - .018, .172), rot=(0, 1.2, 0), par=h)
        lg = [(K.add('leg', m, loc=(fx * .22, s * .13, .42), par=e), s, i) for i, (s, fx, m) in enumerate(LG)]; ld = K.add('load', load[k % 3], loc=(.46, 0, .98), par=e) if k in (1, 2, 3, 5, 6, 8) else None
        if k == HERO:  # her scarf
            a = np.linspace(0, 2 * math.pi, 40); merge('scarf', [tube(np.stack([.20 + .03 * np.sin(a), .205 * np.cos(a), .50 + .19 * np.sin(a)], 1), .085, 10), tube([(.15, .16, .58), (.0, .24, .66), (-.18, .28, .62), (-.34, .29, .66)], (.07, .09, .095, .07), 8)], F['gold'], par=b)
        S['ant'].append((e, b, h, an, lg, ld, k))
    # the horses: only legs, bellies and a fringed cloth
    S['horse'] = []; cols = [('brown', 'cream'), ('cream', 'brown'), ('grey', 'linen'), ('home', 'brown'), ('brown', 'grey'), ('cream', 'grey')]; PF = [(0, 0), (.74, 0), (.80, .12), (.64, .85), (.46, 1.1), (.36, 1.6), (.33, 3.6), (.42, 4.6), (.52, 5.1), (.42, 5.7), (.48, 7), (.85, 9.0), (1.25, 11.0), (1.2, 12.2)]
    for i, (hx, hy) in enumerate(((22, 13.5), (31, 15.5), (27, 20.5), (40, 13.5), (39, 19.5), (49, 16.5))):
        e = K.empty('horse'); c1, c2 = cols[i]; lg = []; merge('belly', wool((0, 0, 13.6), (5.4, 2.15, 2.3), 9000, .28, 80 + i, .03) + wool((3.6, 0, 14.0), (2.3, 1.9, 2.5), 3000, .28, 81 + i, .03) + wool((-3.7, 0, 14.0), (2.3, 2.0, 2.4), 3000, .28, 82 + i, .03), F[c1], par=e)
        U, V = np.meshgrid(np.linspace(-3.4, 3.4, 60), np.linspace(-1.75, 1.75, 90)); K.grid('cloth', U * .8, 2.55 * np.sin(V), 13.6 + 2.75 * np.cos(V) - .1, F[('coral', 'teal', 'gold')[i % 3]], par=e)
        for s in (-1,): merge('fringe', [tube([(u, s * 2.52, 13.2), (u + .03, s * 2.6, 12.7), (u, s * 2.54, 12.2)], .10, 6) for u in np.linspace(-2.68, 2.68, 24)], F['gold'], par=e)
        nk = K.empty('neck', (4.6, 0, 14.8), par=e); np_ = np.array(bez((0, 0, -.6), (1.2, 0, 1.2), (1.5, 0, 3.6), (3.0, 0, 5.4))); merge('neck', [tube(np_, np.linspace(1.75, .85, 12), 20)] + wool((3.35, 0, 5.2), (1.05, .78, .95), 1500, .2, 83 + i, .03) + wool((4.35, 0, 4.2), (.95, .58, .62), 1100, .16, 84 + i, .03) + wool((5.0, 0, 3.55), (.62, .52, .52), 700, .12, 85 + i, .03) + [tube([(2.75, s * .4, 5.8), (2.78, s * .5, 6.5), (2.95, s * .45, 7.05)], (.24, .2, .03), 8) for s in (-1, 1)], F[c1], par=nk); S.setdefault('neck', []).append((nk, i))
        merge('mane', [tube([np_[q] + (-.55 * (1.75 - q * .075), s * .1, .2), np_[q] + (-.9 - .1 * s, s * .75, -.1), np_[q] + (-.7, s * 1.15, -1.2 - .3 * (q % 3))], (.17, .15, .07), 7) for q in range(3, 12) for s in (-1, .4)] + [tube([(3.0, 0, 6.3), (3.9, -.15, 6.0), (4.1, -.3, 5.2)], (.2, .16, .06), 7)], F[c2], par=nk); [merge('he', [((3.75, s * .70, 5.35) + IV * .17, IF)], bead, par=nk) for s in (-1, 1)]
        th_ = np.linspace(0, 2 * math.pi, 30); merge('bridle', [tube(np.stack([4.2 + .28 * np.sin(th_), .66 * np.cos(th_), 4.35 + .68 * np.sin(th_)], 1), .075, 7), tube([(4.2, -.66, 4.4), (3.6, -.86, 5.0), (3.0, -.75, 5.7)], .07, 7)], F['gold'], par=nk); merge('tail', [tube([(-5.8, a * .2, 15), (-6.9 - .1 * a, a * .3, 14.2), (-7.2, a * .5, 11), (-6.9, a * .55, 8.4 + .3 * abs(a))], (.22, .24, .2, .05), 7) for a in range(-2, 3)], F[c2], par=e)
        for j, (lx, ly) in enumerate(((3.7, -1.1), (4.0, 1.1), (-4.2, -1.1), (-3.9, 1.1))):
            g = K.empty('leg', (lx, ly, 11.6), par=e); P = np.array(PF); K.lathe('hoof', [(a, z - 11.6) for a, z in PF[:4]] + [(0, .85 - 11.6)], F['olive'] if 0 else felt('hf', '#3f3226'), 40, par=g); K.lathe('shin', [(a, z - 11.6) for a, z in PF[3:]], F[c1], 40, par=g); q = np.random.default_rng(i * 7 + j); m = 2600; a, z = q.uniform(0, 6.283, m), np.concatenate([q.uniform(.55, 1.7, m // 2), q.uniform(1.7, 8, m - m // 2)]); R = np.interp(z, P[2:, 1], P[2:, 0]); N = np.stack([np.cos(a), np.sin(a), np.full(m, -.7)], 1); N /= np.linalg.norm(N, axis=1)[:, None]; w = z < 1.7
            for mk, ln, mt in ((w, .5, F[c2]), (~w, .16, F[c1])): merge('lf', [fuzz(np.stack([R * np.cos(a), R * np.sin(a), z - 11.6], 1)[mk], N[mk], ln, .02, q, wild=.7)], mt, par=g)
            lg.append((g, j))
        S['horse'].append((e, lg, hx, hy, i))
    S['dust'] = []; dm = K.mat('puff', '#f1e2bf', 1, Sheen_Weight=.6)
    for i in range(12): a, q = r.uniform(0, 6.28), r.uniform(.5, 1); S['dust'].append((merge('puff', wool((0, 0, 0), (.09, .09, .08), 160, .06, 90 + i), dm), a, q))
    K.sun((-.62, .75, -.72), 3.4, '#ffe0ac', .06); K.area((-9, -8, 9), (-1, 1, 0), 7, 420, '#fff1d8'); K.area((9, -6, 6), (0, 1, 1), 6, 160, '#cfe3e6'); [setattr(o, 'visible_camera', False) for o in K.D.objects if o.type == 'LIGHT']; S['cam'] = K.cam(30, 2.2); S.update(merge=merge, wool=wool, tube=tube, felt=felt, paper=paper, F=F, bez=bez, fuzz=fuzz, bead=bead, wood=wood); return S
def shake(t): return sum(math.exp(-(t - b) * 5.5) * (1 if t >= b else 0) * min(1.6, .55 + .12 * i) for i, b in enumerate(BOOM))
def route(pts, s):  # a point s units along a line, and its heading
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        if s <= d: return a[0] + (b[0] - a[0]) * s / d, a[1] + (b[1] - a[1]) * s / d, math.atan2(b[1] - a[1], b[0] - a[0])
        s -= d
    return *pts[-1], math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])
def ant(k, t):
    """x, y, z, heading, steps walked, look (0 down, 1 up), call"""
    x0 = 2.15 + 1.9 * (k - HERO); y0 = -.05 + .16 * math.sin(k * 2.3); v = 1.12; stop = 3.35 + .05 * abs(k - HERO); s = v * min(t, stop); x = x0 - s; up = ease(3.4, 3.9, t); y = y0; inn = (DOOR[0] + .02, DOOR[1] + 1.1)
    if k == HERO:
        x1 = x0 - v * stop
        if t < 4.5: return x, y, 0, math.pi, s, up, 0
        if t < 5.35: q = ease(4.5, 5.35, t); return mix(x1, SPOOL[0], q), mix(y, SPOOL[1], q), TOP * q + 1.0 * math.sin(math.pi * q), mix(math.pi, .95, ease(4.5, 5.3, t)), s + q * 1.2, 1, 0
        if t < 9.6: c = ease(6.5, 6.9, t) * (1 - ease(9.0, 9.4, t)); return SPOOL[0], SPOOL[1], TOP + .22 * c * abs(math.sin((t - 6.5) * 6.2)), mix(.95, 3.7, ease(6.1, 6.6, t)), s, 1 - .6 * ease(6.1, 6.6, t), c
        if t < 10.25: q = ease(9.6, 10.25, t); return mix(SPOOL[0], -2.1, q), mix(SPOOL[1], .05, q), TOP * (1 - q) + .5 * math.sin(math.pi * q), 3.4, s + q, 0, 0
        d = 3.5 * (t - 10.25); X, Y, a = route([(-2.1, .05), (-4.6, -.25), (DOOR[0] + .12, DOOR[1] - .55), inn], d); return X, Y, 0, a, s + d, 0, 0
    go = 6.75 + .1 * k; q = max(0, t - go); x1 = x0 - v * stop; d = max(3.5, (x1 - DOOR[0] + 1.8) / (10.0 - .22 * (7 - k) - go)) * q * ease(0, .3, q)
    if x1 < DOOR[0] + .1: x1 = x; X, Y, a = route([(x1, y0), (DOOR[0] + .1, DOOR[1] - .6), inn], d)
    else: X, Y, a = route([(x1, y0), (max(DOOR[0] + 1.2, min(x1 - .1, -4.4)), -.3), (DOOR[0] + .1, DOOR[1] - .6), inn], d)
    if t < go: X, a = x, mix(math.pi, math.pi - .9 * (1 if k > HERO else .7), up)
    else: a = a if a > 0 else a + 2 * math.pi
    return X, Y, 0, a, s + d, up * (1 - ease(go, go + .3, t)), 0
def frame(bpy, ctx, S, i, t):
    K = S['K']; h = math.floor(t * 12 + 1e-6) / 12; sh = shake(h); r = np.random.default_rng(int(h * 12) + 5)
    for e, b, hd, an, lg, ld, k in S['ant']:
        x, y, z, a, s, up, call = ant(k, h); e.location = (x, y, lz(x, y) + z + (.10 * abs(math.sin(h * 40)) * min(1, sh) if z == 0 else 0)); e.rotation_euler = (0, 0, a); run = t > 6.5; w = s * (8 if not run else 6.5); mv = 1 if (h < 3.35 or (h > 6.8 and s > 4)) and up < .5 else 0
        b.location.z = .035 * math.sin(w * 2) * mv; b.rotation_euler = (.05 * math.sin(w) * mv, -.10 * up, 0); hd.rotation_euler = (.12 * math.sin(h * 5 + k) * up, -.42 * up - .25 * call * abs(math.sin((h - 6.5) * 6.2)), (.35 * math.sin(h * 2.1 + k * 1.7)) * up * (0 if k == HERO else 1))
        for j, o in enumerate(an): o.rotation_euler = (.0, -.35 * up + .16 * math.sin(h * 7 + j * 1.3 + k) - .3 * call * math.sin(h * 13 + j * 2), .12 * math.sin(h * 5 + j + k))
        for o, sd, q in lg: f = w + math.pi * (q % 2) + (0 if sd > 0 else math.pi); o.rotation_euler = (-sd * .30 * max(0, math.cos(f)) * mv, 0, .42 * math.sin(f) * mv * (1 if sd > 0 else -1) * -1)
        if ld:
            f = max(0, h - (3.45 + .06 * abs(k - HERO))); q = min(1, f * 2.6); ld.parent = None; X, Y, _, A, *_ = ant(k, min(h, 3.45)); c, n = math.cos(A), math.sin(A); L = (X + .46 * c, Y + .46 * n, lz(X, Y) + .98 + .035 * math.sin(w * 2) * mv); ld.location = (L[0] + .25 * c * q, L[1] - .55 * q * (1 if k % 2 else -.9), mix(L[2], lz(X, Y) + .16, q * q) + .06 * min(1, sh) * q); ld.rotation_euler = (q * 1.4, 0, A)
    for o, rot, p, g in S['blade']: o.rotation_euler = (rot[0] + g * (.03 * math.sin(h * 1.7 + p) + .09 * sh * math.sin(h * 26 + p)), rot[1] + g * (.03 * math.sin(h * 1.3 + p * 2) + .07 * sh * math.cos(h * 23 + p)), rot[2])
    for o, z, g, q in S['peb']: o.location.z = z + sum(g * .30 * min(1.5, .7 + .1 * j) * max(0, math.sin(math.pi * min(1, max(0, (h - b) / .3)))) for j, b in enumerate(BOOM)); o.rotation_euler = (q * h * .4 * (h > 3.3), 0, q)
    S['sunp'].rotation_euler = (0, .10 * math.sin(h * .9), .06 * math.sin(h * .7))
    for e, x, j in S['cl']: e.location.x = x + .10 * h; e.rotation_euler = (0, 0, .05 * math.sin(h * .8 + j))
    for e, lg, hx, hy, j in S['horse']:
        x = hx + 9 * (1 - ease(2.4, 5.6, h)) - 1.05 * max(0, h - 1.2) - (0 if j else .35 * ease(8, 12.6, h) * 4); e.location = (x, hy, .22 * abs(math.sin(h * 3.6 + j)) - .1); e.rotation_euler = (0, 0, math.pi)
        S['neck'][j][0].rotation_euler = (0, .07 * math.sin(h * 3.6 + j), 0)
        for g, n in lg: f = h * 3.75 + j * 1.1 + (0, math.pi, math.pi * 1.5, math.pi * .5)[n]; g.rotation_euler = (0, -.20 * math.sin(f), 0); g.location.z = 11.6 + .9 * max(0, math.cos(f))
    q = ease(12.35, 12.95, t); S['leaf'].location = (1.5 * (1 - q), -.16, 0); S['leaf'].rotation_euler = (0, 2.2 * (1 - q), 0); S['lamp'].data.energy = 9 * (1 - .5 * q) * (1 + .06 * math.sin(h * 9))
    for o, a, g in S['dust']: k = h - 12.9; s = max(0, min(1, k * 6)) * (1 - ease(.25, .8, k)); o.scale = (s * g * 1.6,) * 3; o.location = (DOOR[0] + .1 + (.6 + 1.0 * out(0, .8, k)) * math.cos(a), DOOR[1] - .30 - .3 * abs(math.sin(a)), lz(*DOOR) + .12 + .35 * out(0, .8, k) * g)
    # one move: beside her on the path, up to what she sees, then down with her to the door
    ax, ay, az, *_ = ant(HERO, t); fx = mix(2.15 - 1.12 * min(t, 3.35), SPOOL[0], ease(3.8, 5.6, t)); u1, u2, u3 = ease(3.6, 6.0, t), ease(6.4, 8.6, t), ease(9.3, 12.0, t)
    P = [np.array([fx - 1.0, -3.1, .62]), np.array([SPOOL[0] - 1.9, -3.9, 1.0]), np.array([SPOOL[0] - 2.4, -5.6, 1.7]), np.array([DOOR[0] + 1.2, -4.7, 1.15])]; T = [np.array([fx - .05, .1, 1.35]), np.array([SPOOL[0] + 1.5, 3.6, 4.6]), np.array([-2.7, 2.2, 3.3]), np.array([DOOR[0] + .15, 1.2, 2.35])]
    m = lambda Q: mix(mix(mix(Q[0], Q[1], u1), Q[2], u2), Q[3], u3); loc, to = m(P), m(T); j = .035 * shake(t) * np.array([math.sin(t * 61), 0, math.cos(t * 53)]); foc = (mix(ax, DOOR[0], u3), mix(ay, DOOR[1], u3), .6 + az * (1 - u3)); K.look(S['cam'], loc + j, to + j, 0, focus=foc, lens=mix(mix(30, 25, u1), 29, u3))
