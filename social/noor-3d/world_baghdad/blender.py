"""Small World, "The round city" (Baghdad, 762): a model on a table. A line of fire draws the plan in the sand, the city grows out of it, night falls, and it sinks back.
The model is true to what is written: a circle about 2 km wide, double walls, four gates (Kufa, Basra, Khurasan, Syria), in the empty middle the mosque and the palace with the green dome.
One unit is a metre of table; the city is one metre wide, so 1 unit = 2 km; heights are twice too tall, as in every model."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from kit3d import *
DURATION = 32.; SETTINGS = {'samples': 40, 'denoise': True, 'view_transform': 'AgX', 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 5}
R0, R1, R2, R3 = .50, .445, .262, .405; GATE = [math.radians(a) for a in (45, 135, 225, 315)]  # NE Khurasan, NW Syria, SW Kufa, SE Basra
FIRE, OUT, GROW, NIGHT, DAY, SINK = 3.3, 4.3, 4.0, 17.4, 22.6, 23.0
nz = lambda t, k: np.sin(t * 7.3 + k) * .5 + np.sin(t * 12.9 + 2.1 * k) * .3 + np.sin(t * 23.7 + 3.7 * k) * .2
gap = lambda a: np.min([np.abs((a - g + np.pi) % (2 * np.pi) - np.pi) for g in GATE], 0)  # how far, as an angle, from the nearest gate
class City:
    """thousands of small solids in one mesh, each with its own moment to rise and to sink"""
    def __init__(s): s.v, s.f, s.z0, s.a, s.d, s.n = [], [], [], [], [], 0
    def put(s, v, f, birth, z0=0.):
        v = np.asarray(v, float); s.f += [tuple(i + s.n for i in q) for q in f]; s.v.append(v); s.n += len(v); s.z0.append(np.full(len(v), z0)); s.a.append(np.full(len(v), birth)); return s
    def box(s, c, size, ang, birth, z0=0., lip=0.):
        """a block; lip: a flat roof with a low wall around it"""
        w, d, h = size; q = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)]) * .5; ca, sa = math.cos(ang), math.sin(ang); T = lambda p, z: [(c[0] + x * ca - y * sa, c[1] + x * sa + y * ca, z) for x, y in p]; o = q * (w, d); v = T(o, z0) + T(o, z0 + h); f = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        if lip: i = o * (1 - 2 * lip / np.array([w, d])); v += T(i, z0 + h) + T(i, z0 + h - lip * 1.1); f += [(4, 5, 9, 8), (5, 6, 10, 9), (6, 7, 11, 10), (7, 4, 8, 11), (8, 9, 13, 12), (9, 10, 14, 13), (10, 11, 15, 14), (11, 8, 12, 15), (12, 13, 14, 15)]
        else: f += [(4, 5, 6, 7)]
        return s.put(v, f, birth, z0)
    def round(s, c, prof, birth, seg=14, z0=0.):
        v = [(c[0] + r * math.cos(a), c[1] + r * math.sin(a), z0 + z) for a in np.arange(seg) * 2 * math.pi / seg for r, z in prof]; n = len(prof); return s.put(v, [(i * n + j, ((i + 1) % seg) * n + j, ((i + 1) % seg) * n + j + 1, i * n + j + 1) for i in range(seg) for j in range(n - 1)], birth, z0)
    def make(s, K, name, mat, smooth=False):
        V = np.concatenate(s.v); s.V, s.Z0, s.A = V.astype(np.float32), np.concatenate(s.z0), np.concatenate(s.a); s.o = K.mesh(name, V, s.f, mat, smooth); return s
    def rise(s, t):
        k = np.clip((t - s.A) / .75, 0, 1); k = 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2; r = np.hypot(s.V[:, 0], s.V[:, 1]); q = np.clip((t - SINK - .9 * (1 - r / .6)) / 1.7, 0, 1); k = np.clip(k, 0, 1.2) * (1 - q * q * (3 - 2 * q)); v = s.V.copy(); v[:, 2] = np.where(k > .002, v[:, 2] * k, -.01) - .003 * (k < .02); s.o.data.vertices.foreach_set('co', v.ravel()); s.o.data.update()
def dome(r, h=1., seg=7): return [(r * math.cos(a), r * h * math.sin(a)) for a in np.linspace(0, math.pi / 2, seg)]
def wall(C, r, h, th, birth, cut, merlon):
    n = int(2 * math.pi * r / .012); a = np.arange(n) * 2 * math.pi / n
    for x in a[gap(a) > cut / r]: C.box((r * math.cos(x), r * math.sin(x)), (th, .0128, h), x, birth(x))
    n = int(2 * math.pi * r / merlon); a = np.arange(n) * 2 * math.pi / n
    for x in a[gap(a) > cut / r]: C.box(((r + th * .38) * math.cos(x), (r + th * .38) * math.sin(x)), (th * .24, merlon * .55, .0032), x, birth(x) + .12, h)
def river(y): return .74 + .05 * np.sin(y * 3.1 + .6) - .03 * np.sin(y * 6.3)
def build(bpy, ctx):
    K = Kit(bpy); g = np.random.default_rng(762); S = dict(K=K); birth = lambda x: GROW + .1 + .55 * abs(((x - math.pi / 4 + math.pi) % (2 * math.pi)) - math.pi) / math.pi
    S['world'] = K.world('#6f86ad', .05); K.box('wall', (44, .1, 9), K.mat('wall', '#4a4136', .95, bump=(6, .2, .02)), 0, loc=(0, 4.4, 1.5)); K.box('table', (9, 9, .05), tile(K, 'wood', 'wood_table_worn', .9, '#7a5a40', bump=1.), .004, loc=(0, 0, -.077))
    oak = tile(K, 'oak', 'oak_veneer_01', .5, '#8a5f3a', rough=.45); K.lathe('board', [(0, -.050), (1.02, -.050), (1.03, -.044), (1.03, -.004), (1.024, .002), (1.010, .002), (1.004, -.006), (0, -.006)], oak, 220)
    # the ground: sand, the river's bed, the lines of ash that show the plan
    def land(X, Y):
        X, Y = np.asarray(X, float), np.asarray(Y, float); r = np.hypot(X, Y); D = np.abs(X - river(Y)); Z = .0032 * (noise(X * 9 + 20, Y * 9 + 20, 3, 4) - .5) * np.clip((r - .52) / .1, .25, 1) + .0009 * (noise(X * 60 + 90, Y * 60 + 90, 5, 3) - .5) - .016 * np.clip(1 - (D / .060) ** 2, 0, 1) ** .6
        for q in (R0, R2): Z = Z - .0016 * np.exp(-((r - q) / .0045) ** 2)
        return Z
    rr, th = np.meshgrid(np.r_[np.linspace(.002, .24, 60), np.linspace(.243, 1.004, 420)], np.linspace(0, 2 * math.pi, 1500)); X, Y = rr * np.cos(th), rr * np.sin(th); Z = land(X, Y); Z[:, -1] = -.012
    sand = tile(K, 'sand', 'sand_01', .42, '#ffe2b6', rough=.95, bump=.9, sat=.8); K.grid('ground', X, Y, Z, sand)
    ash = K.mat('ash', '#1c1713', 1, Specular_IOR_Level=0); at = lambda x, y: land(np.atleast_2d(x), np.atleast_2d(y))[0] if np.ndim(x) else float(land([[x]], [[y]])[0, 0])
    def band(nm, P, w, m, dz=.0007):
        P = np.asarray(P, float); t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); q = np.stack([-t[:, 1], t[:, 0]], 1); ww = w * (1 + .5 * (noise(P[:, 0] * 40, P[:, 1] * 40, 7, 3) - .5))[:, None]; L, R = P + q * ww, P - q * ww; n = len(P); v = np.concatenate([np.c_[L, at(L[:, 0], L[:, 1]) + dz], np.c_[R, at(R[:, 0], R[:, 1]) + dz]]); return K.mesh(nm, v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m)
    circ = lambda r, n: [(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n)]
    band('a0', circ(R0, 900), .0036, ash); band('a1', circ(R2, 600), .0028, ash)
    for a in GATE: band('a2', [(r * math.cos(a), r * math.sin(a)) for r in np.linspace(R2, R0, 80)], .0026, ash)
    y = np.linspace(-.685, .61, 60); S['water'] = K.grid('water', np.stack([river(y) - .058, river(y) + .058]), np.stack([y, y]), np.full((2, 60), -.0042), K.mat('water', '#0f3a3d', .06, bump=(38, .22, .004), Specular_IOR_Level=.7))
    # the walls, the gates, the houses in their ring, the four covered streets
    clay = tile(K, 'clay', 'white_plaster_02', .16, '#d9a973', rough=.9, bump=.8); clays = [tile(K, f'c{i}', 'white_plaster_02', .11 + .02 * i, c, rough=.92, bump=.8) for i, c in enumerate(('#dfb587', '#cb9a6c', '#f0d6ae', '#bd8a62'))]; green = K.mat('green', '#2c7a4b', .28, bump=(300, .15, .0008), Coat_Weight=.5); W, H = City(), [City() for _ in clays]; G = City(); S['lamps'] = []
    wall(W, R0, .022, .012, birth, .030, .0075); wall(W, R1, .034, .015, lambda x: birth(x) + .25, .026, .0085); wall(W, R2, .016, .008, lambda x: birth(x) + 1.3, .020, .008)
    for i in range(112):
        x = (i + .5) * 2 * math.pi / 112
        if gap(x) > .075: W.round((R1 * math.cos(x), R1 * math.sin(x)), [(.0098, 0), (.0092, .038), (.0074, .038), (.0074, .0355), (0, .0355)], birth(x) + .35, 14)
    for a in GATE:
        c, s_ = math.cos(a), math.sin(a); b = birth(a) + .2; p = lambda r, o: (r * c - o * s_, r * s_ + o * c)
        for r, h, w, t in ((R0, .036, .020, .024), (R1, .050, .024, .030)):
            for o in (-1, 1): W.box(p(r, o * w * .86), (t, w * .72, h), a, b); W.round(p(r + t * .5, o * w * 1.22), [(.0085, 0), (.008, h * 1.06), (0, h * 1.06)], b, 16)
            W.box(p(r, 0), (t, w * 1.1, h * .46), a, b + .1, h * .54)
        W.round(p(R1, 0), [(.0165, 0), (.0165, .006)], b + .3, 24, .050); G.round(p(R1, 0), dome(.0162, 1.05), b + .35, 24, .056)
        for r in np.arange(R2 + .012, R1 - .02, .0118):  # shops on both sides of a vaulted street
            for o in (-1, 1): H[int(g.integers(4))].box(p(r, o * .0155), (.0104, .012, .013 + .002 * g.random()), a, b + .5 + 3 * (R1 - r), 0, .0012)
    for r in np.arange(R2 + .020, R3 + .012, .0172):
        n = int(2 * math.pi * r / .0168); lane = g.integers(5, 9)
        for i in range(n):
            x = 2 * math.pi * i / n + g.normal(0, .003)
            if gap(x) * r < .031 or i % lane == 0 or g.random() < .05: continue
            h = float(g.choice([.0085, .011, .0135, .017], p=[.3, .35, .25, .1]) * g.uniform(.9, 1.1)); q = (r * math.cos(x), r * math.sin(x)); sz = (.0125 * g.uniform(.85, 1.08), .0142 * g.uniform(.8, 1.06), h); b = GROW + .9 + 2.4 * (R3 - r) / (R3 - R2) * .6 + .7 * g.random(); C = H[int(g.integers(4))]; C.box(q, sz, x + g.normal(0, .05), b, 0, .0011)
            if g.random() < .33: C.box((q[0] + g.uniform(-.003, .003), q[1] + g.uniform(-.003, .003)), (.0055, .006, .005), x, b + .15, h)
            if g.random() < .06: C.round(q, dome(.0045, .9, 5), b + .15, 10, h)
            if g.random() < .85: S['lamps'].append((q, sz, x, h, b))
    # the middle: open ground, the mosque with its court, the palace under the green dome
    B = GROW + 3.1; M = City(); m0 = (.050, -.020); mw = .066
    for dx, dy, w, d, h in ((0, mw / 2, mw, .004, .017), (0, -mw / 2, mw, .004, .017), (mw / 2, 0, .004, mw, .017), (-mw / 2, 0, .004, mw, .017)): M.box((m0[0] + dx, m0[1] + dy), (w, d, h), 0, B)
    M.box((m0[0], m0[1] - mw * .30), (mw * .97, mw * .36, .0150), 0, B + .1, 0, .0010)
    for dx in np.linspace(-.40, .40, 9): [M.box((m0[0] + dx * mw, m0[1] + dy * mw), (.0024, .0024, .0125), 0, B + .15 + .02 * abs(dx)) for dy in (.36, -.10)]
    M.box((m0[0], m0[1] + mw * .42), (mw * .97, mw * .13, .0022), 0, B + .3, .0125); [M.box((m0[0] + s * mw * .43, m0[1] + mw * .12), (mw * .11, mw * .55, .0022), 0, B + .3, .0125) for s in (-1, 1)]
    p0 = (-.050, .018); pw = .112
    for w, d, h, o in ((pw, pw, .020, 0), (pw * .62, pw * .62, .032, 0), (pw * .34, pw * .34, .046, 0)): M.box((p0[0], p0[1]), (w, d, h), 0, B + .1 + 8 * h, 0, .0022)
    for sx in (-1, 1):
        for sy in (-1, 1): M.round((p0[0] + sx * pw * .5, p0[1] + sy * pw * .5), [(.0075, 0), (.0070, .027), (0, .027)], B + .1, 18); G.round((p0[0] + sx * pw * .24, p0[1] + sy * pw * .24), dome(.0085, 1.), B + .5, 18, .032)
    M.round(p0, [(.0190, 0), (.0190, .007)], B + .6, 36, .044); G.round(p0, dome(.0188, 1.12, 12) + [(0, .024)], B + .7, 36, .051)
    S['parts'] = [W.make(K, 'walls', clay), M.make(K, 'mid', clays[2]), G.make(K, 'domes', green, True)] + [h.make(K, f'h{i}', clays[i]) for i, h in enumerate(H)]
    # windows for the night
    L = City()
    for q, (w, d, h_), x, h, b in S['lamps']:
        for s in (-1, 1):
            if g.random() < .8: o = s * (w / 2 + .00025); L.box((q[0] + o * math.cos(x), q[1] + o * math.sin(x)), (.0004, .0030, .0036), x, b + .1, h * .42)
    for dx in np.linspace(-.38, .38, 8): L.box((m0[0] + dx * mw, m0[1] - .10 * mw - .0016), (.0034, .0006, .0072), 0, B, .002)
    for w in (.5, .31, .17):
        for a in np.linspace(-.36, .36, 6):
            for ax in (0, 1): [L.box((p0[0] + (a if ax else s * w * 1.004) * pw * (w * 2 if ax else 1), p0[1] + (s * w * 1.004 if ax else a) * pw * (1 if ax else w * 2)), ((.0034, .0005) if ax else (.0005, .0034)) + (.0052,), 0, B + .3, {.5: .010, .31: .0245, .17: .0375}[w]) for s in (-1, 1)]
    S['lm'] = K.mat('win', '#ffb14e', 1); S['lm'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin('#ffab47'); S['parts'].append(L.make(K, 'win', S['lm']))
    S['glow'] = [K.point((r * math.cos(a), r * math.sin(a), .030), 0, '#ffa552', .012) for r in (.33,) for a in np.arange(8) * math.pi / 4] + [K.point((m0[0], m0[1] + .012, .012), 0, '#ffb867', .006), K.point((p0[0] + .07, p0[1] - .06, .03), 0, '#ffb867', .01)]
    # fields, palms, a few houses and boats outside
    palm = K.D.meshes.new('palm'); v, f = [], []
    for i in range(6): a = i * math.pi / 3; v.append((.0011 * math.cos(a), .0011 * math.sin(a), 0)); v.append((.0008 * math.cos(a) + .001, .0008 * math.sin(a), .020))
    f += [(2 * i, 2 * ((i + 1) % 6), 2 * ((i + 1) % 6) + 1, 2 * i + 1) for i in range(6)]; nt = len(f)
    for i in range(11):
        a = i * 2 * math.pi / 11 + .2 * (i % 2); u = np.linspace(0, 1, 6); n = len(v)
        for q in u: r = .0125 * q; z = .020 + .0045 * math.sin(q * 2.4) - .0075 * q ** 2.2; w = .0019 * math.sin(math.pi * min(1, .15 + q * .9)) + .0002; v += [(.001 + r * math.cos(a) - w * math.sin(a), r * math.sin(a) + w * math.cos(a), z - .0008), (.001 + r * math.cos(a), r * math.sin(a), z), (.001 + r * math.cos(a) + w * math.sin(a), r * math.sin(a) - w * math.cos(a), z - .0008)]
        f += [(n + 3 * j + k, n + 3 * j + k + 1, n + 3 * j + k + 4, n + 3 * j + k + 3) for j in range(5) for k in (0, 1)]
    palm.from_pydata([tuple(map(float, x)) for x in v], [], f); palm.update(); palm.materials.append(K.mat('trunk', '#6b4a2e', .9)); palm.materials.append(K.mat('leaf', '#5f7a34', .6)); palm.polygons.foreach_set('material_index', np.r_[np.zeros(nt, int), np.ones(len(f) - nt, int)])
    k = 0
    while k < 420:
        x, y = g.uniform(-1, 1, 2); r = math.hypot(x, y); near = abs(x - river(y))
        if r < .56 or r > .97 or near < .072 or g.random() > math.exp(-((near - .08) / .10) ** 2) + .10 * (noise(np.array([[x * 5]]), np.array([[y * 5]]), 21, 2)[0, 0] > .52): continue
        if gap(math.atan2(y, x)) * r < .03: continue
        o = K.add('palm', palm, loc=(x, y, float(at(x, y)) - .0008), rot=(g.normal(0, .06), g.normal(0, .06), g.uniform(0, 6.3))); o.scale = (float(g.uniform(1.0, 1.75)),) * 3; k += 1
    fm = [K.mat(f'field{i}', c, .95, bump=(260, .9, .003)) for i, c in enumerate(('#6d7a36', '#8b8a45', '#a98f52', '#58692f'))]
    for i in range(150):
        x, y = g.uniform(-.95, .95, 2); r = math.hypot(x, y)
        if .60 < r < .88 and .095 < abs(x - river(y)) < .55 and gap(math.atan2(y, x)) * r > .07: o = K.box('field', (g.uniform(.05, .10), g.uniform(.03, .06), .0035), fm[int(g.integers(4))], .001, loc=(x, y, float(at(x, y))), rot=(0, 0, math.atan2(y, x) + g.normal(0, .1)))
    road = tile(K, 'road', 'sandy_gravel', .12, '#c79f74', rough=1.)
    for a in GATE: band('road', [((r + .0) * math.cos(a + .10 * (r - .5) ** 1.5), r * math.sin(a + .10 * (r - .5) ** 1.5)) for r in np.linspace(R0 + .012, .995 if abs(math.cos(a)) < .5 or math.cos(a) < 0 else .90, 60)], .0085, road, .0010)
    sail = K.mat('sail', '#f4e6c8', .8); hull = K.mat('hull', '#5b3a22', .6)
    for y in (-.52, -.18, .12, .44):
        x = float(river(y)) + g.uniform(-.02, .02); h = math.atan2(1, .15) + g.normal(0, .1); b = K.empty('boat', (x, y, -.004)); b.rotation_euler = (0, 0, h); u = np.linspace(-1, 1, 11); ww = .0055 * np.sqrt(1 - .96 * u ** 2); zz = .0035 + .004 * u ** 4
        K.mesh('hull', [(.020 * a, s * w * k_, z * q) for a, w, z in zip(u, ww, zz) for s, k_, q in ((-1, 1, 1), (-1, .6, 0), (1, .6, 0), (1, 1, 1))], [(4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4) for i in range(10) for j in range(3)], hull, par=b); K.mesh('sail', [(-.004, 0, .006), (.013, .003, .008), (.001, .0015, .030)], [(0, 1, 2)], sail, par=b); S.setdefault('boats', []).append((b, x, y))
    # the fire: a teardrop at every step of the plan, and lamps that follow it
    P = [(R0 * math.cos(a), R0 * math.sin(a), -.10 + (FIRE - .30) * abs(((a - GATE[2] + math.pi) % (2 * math.pi)) - math.pi) / math.pi) for a in np.linspace(0, 2 * math.pi, 560, endpoint=False)]
    for a in GATE: t0 = -.10 + (FIRE - .30) * abs(((a - GATE[2] + math.pi) % (2 * math.pi)) - math.pi) / math.pi; P += [(r * math.cos(a), r * math.sin(a), t0 + .5 * (R0 - r) / (R0 - R2)) for r in np.linspace(R0 - .006, R2 + .004, 42)]
    P += [(R2 * math.cos(a), R2 * math.sin(a), .45 + (FIRE - .30) * .82 * abs(((a - GATE[2] + math.pi) % (2 * math.pi)) - math.pi) / math.pi) for a in np.linspace(0, 2 * math.pi, 290, endpoint=False)]
    S['P'] = np.array(P); S['ph'] = g.uniform(0, 60, len(P)); S['sz'] = g.uniform(.7, 1.25, len(P)); S['fm'] = K.D.meshes.new('fire'); seg, pr = 7, np.array([(0, 0), (.62, .07), (1, .22), (.88, .42), (.52, .68), (.18, .90), (0, 1)]); S['pr'], S['seg'] = pr, seg
    n = len(P); m = len(pr) * seg; S['fv'] = np.zeros((n * m, 3)); F = np.concatenate([np.array([(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(len(pr) - 1) for i in range(seg)]) + q * m for q in range(n)]); S['fm'].from_pydata(np.zeros((n * m, 3)).tolist(), [], F.tolist())
    at_ = S['fm'].attributes.new('heat', 'FLOAT', 'POINT'); at_.data.foreach_set('value', np.tile(np.repeat(pr[:, 1], seg), n)); S['fm'].shade_smooth(); mt = K.D.materials.new('fire'); mt.use_nodes = True; nn, l = mt.node_tree.nodes, mt.node_tree.links; nn.remove(nn['Principled BSDF']); q = nn.new('ShaderNodeAttribute'); q.attribute_name = 'heat'; r = nn.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (1, .62, .22, 1); e[1].color = (.85, .10, .01, 1); e.new(.45).color = (1, .36, .06, 1); l.new(q.outputs['Fac'], r.inputs[0]); em = nn.new('ShaderNodeEmission'); em.inputs[1].default_value = 2.3; l.new(r.outputs[0], em.inputs[0])
    lw = nn.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; tr = nn.new('ShaderNodeBsdfTransparent'); mx = nn.new('ShaderNodeMixShader'); l.new(lw.outputs['Facing'], mx.inputs[0]); l.new(em.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], nn['Material Output'].inputs[0]); S['fo'] = K.add('fire', S['fm'], mt); S['fo'].visible_diffuse = False; S['fo'].visible_shadow = False
    ring = [i for i in range(0, 560, 14)]; S['fl'] = [(i, K.point((P[i][0], P[i][1], .034), 0, '#ff8a36', .03)) for i in ring + list(range(560 + 168, len(P), 24))]
    S['key'] = K.area((-2.3, 1.5, 1.75), (0, 0, 0), .55, 0, '#ffe2b8'); S['fill'] = K.area((1.6, -1.6, 2.4), (0, 0, 0), 2.4, 0, '#9db7dc'); S['moon'] = K.area((1.2, 1.9, 2.2), (0, 0, 0), .8, 0, '#7fa0e0'); S['cam'] = K.cam(50, 2.); return S
# seconds, where the camera is, what it looks at, lens, f-number
CAM = [(0, (-.500, -.540, .045), (-.350, -.350, .016), 50, 1.1), (1.0, (-.62, -.74, .16), (-.24, -.30, .0), 44, 1.4), (2.4, (-.60, -1.02, .84), (-.04, -.08, 0), 38, 2.2), (4.0, (-.42, -1.02, 1.55), (0, -.02, 0), 36, 2.8), (6.4, (-.30, -1.05, 1.42), (0, -.02, 0), 38, 2.8), (8.8, (-.80, -.96, .46), (-.21, -.25, .02), 44, 1.6), (11.4, (-.74, -.66, .20), (-.30, -.29, .026), 48, 1.4), (13.4, (-.36, -.52, .19), (-.02, -.02, .022), 54, 1.1), (16.0, (.10, -.50, .175), (.0, .0, .022), 58, 1.0), (18.6, (.36, -.46, .21), (.0, .02, .020), 54, .9), (21.4, (.46, -.70, .52), (.0, .0, 0), 44, 1.4), (24.6, (.16, -1.00, 1.42), (0, .02, 0), 37, 2.8), (32, (0, -.92, 1.62), (0, .03, 0), 36, 2.8)]
def path(P, t):
    """a smooth way through the keys, never stopping at one"""
    T = np.array([p[0] for p in P], float); V = np.array([[*p[1], *p[2], p[3], math.log(p[4])] for p in P]); m = np.gradient(V, T, axis=0); i = int(np.clip(np.searchsorted(T, t, 'right') - 1, 0, len(T) - 2)); h = T[i + 1] - T[i]; u = float(np.clip((t - T[i]) / h, 0, 1)); q = (2 * u ** 3 - 3 * u ** 2 + 1) * V[i] + (u ** 3 - 2 * u ** 2 + u) * h * m[i] + (3 * u ** 2 - 2 * u ** 3) * V[i + 1] + (u ** 3 - u ** 2) * h * m[i + 1]; q[7] = math.exp(q[7]); return q
def frame(bpy, ctx, S, i, t):
    K = S['K']; [p.rise(t) for p in S['parts']]; P = S['P']; pr, seg = S['pr'], S['seg']; k = np.clip((t - P[:, 2]) / .22, 0, 1) * np.clip((OUT + .9 - t + .4 * np.sin(S['ph'])) / .9, 0, 1); fl = 1 + .28 * nz(t * 1.1, S['ph']); h = (.0215 * S['sz'] * fl * k ** .7)[:, None, None]; r = (.0052 * S['sz'] * k ** .5)[:, None, None]; z = pr[None, :, 1, None]; th = np.arange(seg) * 2 * math.pi / seg
    lean = z ** 1.6 * .010; X = P[:, 0, None, None] + r * pr[None, :, 0, None] * np.cos(th) + lean * (nz(t * .9, S['ph'] + 1)[:, None, None] + .35) * k[:, None, None]; Y = P[:, 1, None, None] + r * pr[None, :, 0, None] * np.sin(th) + lean * nz(t * .8, S['ph'] + 4)[:, None, None] * k[:, None, None]; V = np.stack([X, Y, np.broadcast_to(-.002 + z * h - .02 * (k[:, None, None] < .01), X.shape)], -1); S['fm'].vertices.foreach_set('co', V.astype(np.float32).ravel()); S['fm'].update(); S['fo'].hide_render = bool(k.max() < .01)
    for j, L in S['fl']: L.data.energy = float(.24 * k[j] * (1 + .25 * nz(t, j)))
    day = ease(3.7, 6.2, t) * (1 - ease(NIGHT - .9, NIGHT + 1.1, t)) + ease(DAY - .6, DAY + 1.5, t); night = ease(NIGHT - .5, NIGHT + 1.2, t) * (1 - ease(DAY - .8, DAY + .5, t)); S['key'].data.energy = 330 * day; S['fill'].data.energy = 55 * day + 1.2; S['moon'].data.energy = 17 * night + 1.0 * (t < 5) ; S['world'].node_tree.nodes['Background'].inputs[1].default_value = (.05 + .50 * day + .05 * night)
    S['lm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7. * night
    for L in S['glow']: L.data.energy = .09 * night
    for b, x, y in S['boats']: b.location = (float(river(y + .004 * t)) + x - float(river(y)), y + .004 * t, -.0042); b.rotation_euler[0] = .05 * math.sin(t * 1.7 + 9 * y)
    q = path(CAM, t); K.look(S['cam'], tuple(q[:3]), tuple(q[3:6]), lens=float(q[6])); d = S['cam'].data; d.shift_y = -.10; d.dof.use_dof = True; d.dof.aperture_fstop = float(q[7]); d.dof.focus_distance = float(np.linalg.norm(q[3:6] - q[:3]))
