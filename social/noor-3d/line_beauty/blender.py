"""One Line, "God is beautiful" (Sahih Muslim 91): two brown shoes grey with dust, under a lamp. A white cotton cloth with blue stripes is pulled to and fro over one of them, and the leather comes up out of the dust until the lamp stands in its toe. Then we go down, from above to the floor, where nobody can look down on anyone: beside them stand somebody's worn sandals."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-beauty', lead=.7, gap=.45, wait={1: .3, 3: .4, 5: .7}, top=[2, 3], logo=1310, src=2); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .72}
NP, NU = 150, 64; PH = np.linspace(0, 2 * math.pi, NP, endpoint=False)  # angle round the shoe: 0 the toe (it looks at us, along -y), pi the heel
OUT_ = W.b(1) + .15; LAMP = np.array((-.155, .10, .435))
def sole(k=1., grow=0.):
    """outline of a right shoe seen from above: y runs from toe to heel, the inner side (big toe) is straighter"""
    Y = [-.150, -.142, -.122, -.095, -.062, -.020, .030, .075, .108, .128, .138, .1405]; IN = [0, .021, .035, .0405, .0400, .0330, .0270, .0285, .0305, .0265, .0150, 0]; OU = [0, .016, .030, .0405, .0465, .0455, .0400, .0360, .0330, .0275, .0155, 0]
    from scipy.interpolate import PchipInterpolator, splprep, splev
    a = np.concatenate([np.stack([-np.array(IN), Y], -1), np.stack([np.array(OU), Y], -1)[::-1][1:-1]]) * k; t, _ = splprep(np.r_[a, a[:1]].T, s=0, per=1); q = np.stack(splev(np.linspace(0, 1, 2000), t), -1); d = np.gradient(q, axis=0); n = np.stack([-d[:, 1], d[:, 0]], -1); n /= np.linalg.norm(n, axis=1)[:, None]; n *= np.sign((n * q).sum()); q = q + n * grow; g = np.unwrap(np.arctan2(q[:, 0], -(q[:, 1]) )); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; i = np.linspace(0, L[-1], NP, endpoint=False); q = np.stack([np.interp(i, L, q[:, j]) for j in (0, 1)], -1); s = int(np.argmin(q[:, 1])); return np.roll(q, -s, 0)
A_ = sole()
def upper():
    """the leather: from each point of the sole's edge a curve goes up, over, and in to the opening for the foot"""
    y = A_[:, 1]; w = np.clip((y + .150) / .29, 0, 1); f = np.clip((-.02 - y) / .13, 0, 1)  # 1 at the toe
    ang = np.arctan2(A_[:, 0], -(A_[:, 1] - .055)); cx = .0245 * np.sin(ang) * np.where(np.cos(ang) > 0, .86, 1.) + .002; cy = .062 - .060 * np.cos(ang) * np.where(np.cos(ang) > 0, 1.22, 1.05); cz = np.interp(cy, [-.012, .02, .06, .10, .126], [.088, .078, .066, .068, .079]) ; C = np.stack([cx, cy, cz], -1); A = np.concatenate([A_ * .985, np.full((NP, 1), .012)], 1); k = np.clip(np.cos(ang), 0, 1) ** 1.5
    n = A_ / (np.linalg.norm(A_, axis=1)[:, None]); up = mix(.034, .046, k); B1 = A + np.stack([n[:, 0] * .0045, n[:, 1] * .0045 * (1 - .3 * k), up], -1); pull = mix(.012, .075, k ** 1.2); d = A[:, :2] - C[:, :2]; d /= np.linalg.norm(d, axis=1)[:, None]; B2 = C + np.stack([d[:, 0] * pull, d[:, 1] * pull, -.35 * pull * k - .020 * (1 - k)], -1)
    u = np.linspace(0, 1, NU)[:, None, None]; return (1 - u) ** 3 * A + 3 * u * (1 - u) ** 2 * B1 + 3 * u * u * (1 - u) * B2 + u ** 3 * C
U_ = upper()
def crease(P):
    """the folds a foot has walked into it, behind the toes"""
    P = P.copy(); y, z = P[..., 1], P[..., 2]; k = np.exp(-((y + .062 + .10 * np.abs(P[..., 0])) / .020) ** 2) * np.clip((z - .030) / .02, 0, 1); P[..., 2] -= .0022 * k * (.5 + .5 * np.sin(y * 520 + 3 * np.sin(P[..., 0] * 90) + 2)) + .0008 * k * noise(P[..., 0] * 160 + 50, y * 420 + 90, 4, 3); return P
U_ = crease(U_)
def on(ph, u, off=0.):
    """a point of the leather, a little above it"""
    i, j = (np.asarray(ph) % (2 * math.pi)) / (2 * math.pi) * NP, np.clip(np.asarray(u), 0, 1) * (NU - 1); a = np.floor(i).astype(int); b = np.minimum(np.floor(j).astype(int), NU - 2); x, y = (i - a)[..., None], (j - b)[..., None]; g = lambda p, q: U_[q, p % NP]; P = (g(a, b) * (1 - x) + g(a + 1, b) * x) * (1 - y) + (g(a, b + 1) * (1 - x) + g(a + 1, b + 1) * x) * y; du = g(a, b + 1) - g(a, b); dp = g(a + 1, b) - g(a - 1, b); n = np.cross(dp, du); n /= np.linalg.norm(n, axis=-1)[..., None] + 1e-12; n *= np.where((n * (P - np.array((0, .02, .02)))).sum(-1, keepdims=True) < 0, -1, 1); return P + n * off
def leather(K, name, S, key):
    """brown leather that has worked: a coat of dust lies on it as far as it has not been wiped"""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); a, _ = mask_nodes(n, l, 9, 6, .6); g, _ = mask_nodes(n, l, 420, 3, .6); v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 520; l.new(c.outputs['Object'], v.inputs[0]); base = ramp(n, l, a, [(.25, '#2c1007'), (.5, '#6a2d10'), (.78, '#a85420')]); x = n.new('ShaderNodeAttribute'); x.attribute_name = 'edge'; base = blend(n, l, x.outputs['Fac'], base, '#1a0a05')
        d = n.new('ShaderNodeAttribute'); d.attribute_name = 'dust'; q = math_(n, l, 'ADD', d.outputs['Fac'], math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', a, .5), .9)); k = n.new('ShaderNodeMapRange'); k.inputs[1].default_value = .30; k.inputs[2].default_value = .85; l.new(q, k.inputs[0]); k = math_(n, l, 'MULTIPLY', math_(n, l, 'MULTIPLY', k.outputs[0], ramp(n, l, g, [(.30, .70), (.62, 1.)])), ramp(n, l, a, [(.36, .30), (.52, .74), (.66, .90)])); l.new(blend(n, l, k, base, '#7a6e61'), p.inputs['Base Color']); l.new(ramp(n, l, k, [(0, .20), (.25, .5), (1, .95)]), p.inputs['Roughness']); l.new(ramp(n, l, k, [(0, .85), (.4, 0.), (1, 0.)]), p.inputs['Coat Weight']); p.inputs['Coat Roughness'].default_value = .045; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .16; b.inputs['Distance'].default_value = .0005; l.new(v.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return K.mat(name, '#6a2d10', .3, tex=f)
def shoe(K, S, key, mirror, at, turn):
    e = K.empty(key, at); e.rotation_euler = (0, 0, turn); m = -1 if mirror else 1; F = [(j * NP + i, j * NP + (i + 1) % NP, j * NP + NP + (i + 1) % NP, j * NP + NP + i) for j in range(NU - 1) for i in range(NP)]; fl = lambda V: np.asarray(V, float).reshape(-1, 3) * (m, 1, 1); le = leather(K, 'le' + key, S, key); o = K.mesh('upper', fl(U_), F, le, par=e); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .0022; s.offset = 1 if mirror else -1; s.use_rim = True
    me = o.data; E = np.zeros((NU, NP)); E[0:3] = 1; E += .8 * np.exp(-((U_[..., 2] - .014) / .006) ** 2); S[key] = (o, U_ * (m, 1, 1)); at_ = me.attributes.new('edge', 'FLOAT', 'POINT'); at_.data.foreach_set('value', np.clip(E, 0, 1).reshape(-1).astype(np.float32)); me.attributes.new('dust', 'FLOAT', 'POINT')
    dk = K.mat('welt' + key, '#2a1509', .55, bump=(260, .5, .0006)); hl = K.mat('heel' + key, '#1c0f08', .5, bump=(200, .4, .0006)); th = K.mat('thread' + key, '#c9a468', .8)
    def slab(name, q, z0, z1, mat): v = np.concatenate([np.c_[q, np.full(len(q), z)] for z in (z0, z0 + .0012, z1 - .0012, z1)]); v[:len(q), :2] *= .985; v[-len(q):, :2] *= .99; n = len(q); K.mesh(name, fl(v), [(r * n + i, r * n + (i + 1) % n, r * n + n + (i + 1) % n, r * n + n + i) for r in range(3) for i in range(n)] + [tuple(range(n)), tuple(range(3 * n, 4 * n))], mat, par=e)
    q = sole(1., .0042); slab('welt', q, .0068, .0125, dk); h = q[q[:, 1] > .062]; h = np.r_[h, [[h[-1][0] * .5, h[-1][1] - .004], [h[0][0] * .5, h[0][1] - .004]]]; slab('heel', h, .0, .0075, hl); f_ = q[q[:, 1] < .070] * .985; slab('fore', f_, .0022, .0075, hl)
    for i in range(0, NP): p = q[i] * .982; r = q[(i + 1) % NP] * .982; pp = p + (r - p) * .15; rr = p + (r - p) * .75; tube(K, 'st', fl([(*pp, .0125), (*((pp + rr) / 2), .0132), (*rr, .0125)]), .00042, th, 5, par=e)
    line = lambda ph, u, off, r, mat, n=90: tube(K, 'ln', fl(on(*[smooth(np.c_[ph, u, np.zeros(len(ph))], n)[:, i] for i in (0, 1)], off)), r, mat, 8, par=e)
    P2 = 2 * math.pi
    for du in (0, .028): line([-.86, -.55, -.25, 0, .25, .55, .86], [.04, .30 + du, .43 + du, .455 + du, .43 + du, .30 + du, .04], .0002, .00045 if du else .0007, th if du else dk)  # the toe cap
    for sg in (-1, 1): line([sg * .28, sg * .62, sg * 1.02, sg * 1.45, sg * 1.75], [.955, .72, .52, .30, .04], .0003, .0008, dk); line([sg * .30, sg * .65, sg * 1.06, sg * 1.50, sg * 1.80], [.985, .76, .56, .33, .06], .0002, .00045, th)
    tube(K, 'bind', fl(np.r_[U_[-1], U_[-1][:1]]), .0016, dk, 10, False, par=e); ton = on(np.array([[-.16, 0, .16]] * 14), np.linspace(.70, 1.0, 14)[:, None] * np.ones((14, 3)), .0011); ton[-3:, :, 2] += np.array([0, .004, .010])[:, None]; ton[-3:, :, 1] += np.array([0, .003, .005])[:, None]
    lc = K.mat('lace' + key, '#20120a', .75, bump=(700, .5, .0004)); hole = K.mat('hole' + key, '#8f6a2c', .35, 1.)
    for i, u in enumerate(np.linspace(.735, .955, 5)):
        a = .215 + .045 * i / 4; L, R = on(-a, u, .0014), on(a, u, .0014); M = on(0, u, .0042); tube(K, 'lace', fl(smooth([L + (0, 0, -.001), L * .7 + M * .3 + (0, 0, .001), M, R * .7 + M * .3 + (0, 0, .001), R + (0, 0, -.001)], 24)), .00175, lc, 10, flat=.6, par=e)
        for q_ in (L, R): K.lathe('eye', [(.0011, 0), (.0024, .0002), (.0024, .0008), (.0011, .0009)], hole, 18, loc=tuple(fl(q_)[0] - (0, 0, .0004)), rot=(-.5, 0, 0), par=e)
    c = on(0, .955, .0052)
    for sg in (-1, 1): tube(K, 'bow', fl(smooth([c, c + (sg * .010, -.004, .006), c + (sg * .025, -.010, .002), c + (sg * .029, -.018, -.006), c + (sg * .018, -.016, -.003), c + (sg * .006, -.005, .002), c], 50)), .0016, lc, 10, flat=.6, par=e); tube(K, 'end', fl(smooth([c, c + (sg * .008, -.012, .003), c + (sg * .020, -.032, -.010), c + (sg * .031, -.040, -.027)], 40)), .0015, lc, 10, flat=.7, par=e)
    K.lathe('knot', [(0, -.003), (.0035, -.002), (.0042, 0), (.0035, .002), (0, .003)], lc, 20, loc=tuple(fl(c)[0]), par=e); I = U_[NU // 2:] * .97; K.mesh('sock', fl(np.c_[A_ * .93, np.full(NP, .018)]), [tuple(range(NP))], K.mat('sock' + key, '#3a2414', .9), par=e); return e
def sandal(K, at, turn, mirror, mat, strap):
    e = K.empty('sandal', at); e.rotation_euler = (0, 0, turn); m = -1 if mirror else 1; q = sole(.96, .002); n = len(q); lift = lambda p: .010 + .010 * np.clip((-p[:, 1] - .09) / .06, 0, 1) ** 2 + .004 * np.clip((p[:, 1] - .02) / .1, 0, 1); V = np.concatenate([np.c_[q * k, lift(q) * z] for k, z in ((.97, .0), (1., .12), (1., .85), (.985, 1.), (.6, .93), (.2, .90))]) * (m, 1, 1); K.mesh('slab', V, [(r * n + i, r * n + (i + 1) % n, r * n + n + (i + 1) % n, r * n + n + i) for r in range(5) for i in range(n)] + [tuple(range(n)), tuple(range(5 * n, 6 * n))], mat, par=e)
    for y, h, w, sk in ((-.072, .036, .017, .010), (-.030, .046, .015, -.012)):
        a = np.linspace(0, math.pi, 34); g = np.linspace(-1, 1, 7); x0, x1 = -.0375, .0435; V = np.array([[((x0 + x1) / 2 - (x1 - x0) / 2 * math.cos(t) * 1.02, y + sk * math.cos(t) + w * k + .002 * math.sin(5 * t + k), .007 + h * math.sin(t) ** .72 - .003 * k * k + .0012 * math.sin(9 * t + 2 * k)) for k in g] for t in a]) * (m, 1, 1); o = K.mesh('strap', V.reshape(-1, 3), [(i * 7 + j, i * 7 + j + 1, i * 7 + 8 + j, i * 7 + 7 + j) for i in range(33) for j in range(6)], strap, par=e); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .0026
    return e
AT, TURN = np.array((.080, -.035, 0.)), .10
def hull_top(P):
    """the way a tight cloth takes over things: the upper hull of the points"""
    P = P[np.argsort(P[:, 0])]; h = []
    for p in P:
        while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) >= 0: h.pop()
        h.append(p)
    return np.array(h)
NC, NS = 26, 260
def bows():
    """where the tied lace stands up from the shoe: the cloth has to go over it"""
    c = on(0, .955, .0052); return np.concatenate([smooth([c, c + (sg * .010, -.004, .006), c + (sg * .025, -.010, .002), c + (sg * .029, -.018, -.006), c + (sg * .018, -.016, -.003), c + (sg * .006, -.005, .002)], 60) for sg in (-1, 1)] + [smooth([c, c + (sg * .008, -.012, .003), c + (sg * .020, -.032, -.010), c + (sg * .031, -.040, -.027)], 60) for sg in (-1, 1)])
def cloth(t):
    """a strip of cloth held at both ends outside the picture, pulled to and fro over the shoe, then lifted away"""
    pull = math.sin(2 * math.pi * 1.55 * t) * .055 * (1 - ease(OUT_ - .5, OUT_, t)); up = ease(OUT_ - .15, OUT_ + 1.0, t); yb = keys(t, (0, -.098), (OUT_ * .40, -.066), (OUT_ * .95, -.100)); V = np.zeros((NC, NS, 3)); c, s = math.cos(TURN), math.sin(TURN); Q = U_.reshape(-1, 3); G = bows(); GX, GY, GZ = G[:, 0] * c - G[:, 1] * s + AT[0], G[:, 0] * s + G[:, 1] * c + AT[1], G[:, 2]; X = Q[:, 0] * c - Q[:, 1] * s + AT[0]; Y = Q[:, 0] * s + Q[:, 1] * c + AT[1]; Z = Q[:, 2]; w = .052
    for i in range(NC):
        k = i / (NC - 1) * 2 - 1; y = AT[1] + yb + w / 2 * k; m = abs(Y - y) < .007; P = np.stack([X[m], Z[m] + .0046 + .0104 * np.clip(((Y[m] - Y.min()) / np.ptp(Y) - .30) / .08, 0, 1)], -1) if m.any() else np.zeros((0, 2)); g_ = abs(GY - y) < .010; P = np.r_[P, np.stack([GX[g_], GZ[g_] + .0050], -1)]; tilt = .018 * k; a = np.array([(-.36, .010 + .016 * (1 + math.sin(2 * math.pi * 1.55 * t)) + tilt * .3 + .62 * up), (.50, .014 + .016 * (1 - math.sin(2 * math.pi * 1.55 * t)) + tilt * .3 + .62 * up)]); h = hull_top(np.r_[a, P]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]; u = np.linspace(0, d[-1], NS); x, z = np.interp(u, d, h[:, 0]), np.interp(u, d, h[:, 1])
        kz = np.ones(9) / 9; z = np.r_[z[:4], np.convolve(z, kz, 'valid'), z[-4:]]; z -= up * .05 * np.clip(1 - ((x - .04) / .40) ** 2, 0, 1); q = u - d[-1] / 2 + pull; V[i] = np.stack([x, np.full(NS, y) + .007 * k * np.sin(q * 21 + 1) * .5, z + .0011 * np.sin(q * 55 + 3 * k) * (1 + np.sin(q * 23 + 7 * k)) + .0016 * max(0, abs(k) - .8) / .2 * math.sin(3) + .010 * up * np.sin(q * 16 + 2.5 * k)], -1)
    return V, pull
def cotton(K):
    """white cotton with two blue stripes, grey where it has worked"""
    def f(n, l, p):
        a = n.new('ShaderNodeAttribute'); a.attribute_name = 'w'; m, _ = mask_nodes(n, l, 14, 5, .6); w, _ = mask_nodes(n, l, 900, 2, .5); q = ramp(n, l, a.outputs['Fac'], [(0, '#efe6d6'), (.135, '#efe6d6'), (.14, '#1d4a9c'), (.20, '#1d4a9c'), (.205, '#efe6d6'), (.795, '#efe6d6'), (.80, '#1d4a9c'), (.86, '#1d4a9c'), (.865, '#efe6d6'), (1, '#efe6d6')]); l.new(blend(n, l, ramp(n, l, m, [(.45, 0.), (.8, .55)]), q, '#8a7458'), p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .0006; l.new(w, b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return K.mat('cotton', '#efe6d6', .95, tex=f, Sheen_Weight=.3)
def wiped(t, P):
    """dust left on each point of the shoe: it goes under the cloth first, then all over"""
    y = P[..., 1]; z = P[..., 2]; k = ease(.0, OUT_ * .92, t); n_ = noise(P[..., 0] * 60 + 40, y * 60 + 40, 5, 4) - .5; b = np.clip(1 - np.abs(y + .085) / .075, 0, 1); return np.clip(1.05 - k * (1.15 + 1.3 * b) + .35 * n_ * (1 - k) + .55 * k * np.clip((.022 - z) / .012, 0, 1) * (1 - .8 * k), 0, 1)
G0 = 12.; IN_, BACK = W.a(2) - .22, W.a(4) - .20  # between these seconds the words speak of God and His Prophet: a bed of flowers in the morning, no shoe
def garden(K, S):
    """a bed of small blue flowers, far to the side of the room: the low sun comes from behind, the leaves move a little"""
    g = np.random.default_rng(12); x, y = np.linspace(-2.2, 2.2, 160), np.linspace(-1.2, 3.4, 160); X, Y = np.meshgrid(x, y); h = .05 * noise(X * 3 + 9, Y * 3 + 9, 3, 5); K.grid('soil', X + G0, Y, h - .03, tile(K, 'soil', 'farm_soil', 1.2, '#7a5a44', bump=1.2)); me = prop(K, 'periwinkle_plant'); k0 = .30 / me['size'][2]; S['fl'] = []
    for j in range(17):
        for i in range(11):
            e = K.add('plant', me, loc=(G0 + (i - 5) * .24 + (j % 2) * .12 + g.normal(0, .03), -.98 + j * .22 + g.normal(0, .03), -.02)); r = g.uniform(0, 6.28); e.rotation_euler = (0, 0, r); e.scale = (k0 * g.uniform(.8, 1.2),) * 3; S['fl'].append((e, r, g.uniform(0, 6)))
    m = K.D.materials.new('dawn'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); c = n.new('ShaderNodeTexCoord'); v = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], v.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = .9; l.new(ramp(n, l, v.outputs[2], [(0, '#f2b98a'), (.12, '#dca98f'), (.25, '#9c95a6'), (.42, '#5f7a9e'), (.65, '#365c8a'), (1, '#1a3558')]), e.inputs[0]); l.new(e.outputs[0], n['Material Output'].inputs[0]); K.box('dawn', (16, .02, 7), m, 0, loc=(G0, 9., 3.0)); K.box('side', (.05, 12, 8), K.mat('dk', '#1c1712', .9), 0, loc=(G0 - 7, 3, 3))
    K.area((G0 - 2.6, 3.4, 2.3), (G0, .3, .1), .7, 620., '#ffc88a'); K.area((G0 + 1.6, -2.2, 2.4), (G0, .3, .1), 2.4, 80., '#c4d4ee')
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#5d5346', .16); K.box('table', (2.4, 1.8, .05), tile(K, 'wood', 'old_wooden_floor_01', .75, '#8a6a4e', bump=1.3), .006, loc=(0, .25, -.025)); K.box('wall', (6, .05, 3), tile(K, 'wall', 'worn_plaster_wall', 1.5, '#7a5a3c', rough=.95), 0, loc=(0, .95, 1.2))
    S['e'] = shoe(K, S, 'R', True, tuple(AT), TURN); shoe(K, S, 'L', False, (-.055, .120, 0), -.05); sl, st = tile(K, 'sl', 'brown_leather', .2, '#ffdcae', rough=.8), tile(K, 'strap', 'brown_leather', .16, '#e8b585', rough=.75); sandal(K, (-.168, .020, 0), .10, False, sl, st); sandal(K, (-.268, .050, 0), -.05, True, sl, st)
    b = K.mat('bulb', '#ffe2b0', .3, emit=14.); K.lathe('bulb', [(0, -.030), (.012, -.027), (.021, -.016), (.0235, -.003), (.020, .012), (.012, .026), (.011, .034), (0, .035)], b, 48, loc=tuple(LAMP)).visible_shadow = False
    sh = K.mat('shade', '#23392f', .3, Coat_Weight=.5); wh = K.mat('shadei', '#5d5648', .5); K.lathe('shade', [(.020, .060), (.030, .054), (.060, .036), (.110, .004), (.128, -.012), (.131, -.013)], sh, 120, loc=tuple(LAMP)); K.lathe('shadei', [(.019, .058), (.029, .052), (.059, .034), (.109, .002), (.129, -.014)], wh, 120, loc=tuple(LAMP)); K.lathe('cap', [(0, .085), (.014, .083), (.020, .074), (.021, .058)], sh, 60, loc=tuple(LAMP)); tube(K, 'cord', [(LAMP[0], LAMP[1], LAMP[2] + z) for z in (.08, .5, 1.6)], .0028, K.mat('cord', '#15110f', .8), 10)
    K.point(tuple(LAMP - (0, 0, .012)), 5.4, '#ffd4a0', .022); K.area((.9, -.9, .9), (0, 0, .05), .8, 7.5, '#8fa6d0'); K.area((-.2, .3, 1.4), (0, .95, .3), .5, 3., '#ffc890'); bl = cotton(K); v = cloth(0)[0]; o = K.grid('cloth', v[..., 0], v[..., 1], v[..., 2], bl); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .0022; S['cl'] = o; o.data.attributes.new('w', 'FLOAT', 'POINT').data.foreach_set('value', np.repeat(np.linspace(0, 1, NC), NS).astype(np.float32))
    g = np.random.default_rng(4); S['pf'] = (g.uniform(0, OUT_, 420), g.normal(0, 1, (420, 3)), g.uniform(.5, 1.4, 420)); dm = K.mat('puff', '#cbb594', .95); d0 = K.lathe('d', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], dm, 6); d0.hide_render = True; S['pd'] = [K.add('dust', d0.data) for _ in range(420)]; S['motes'] = motes(K, ((-.35, -.3, .02), (.3, .3, .5)), 60, .0004); S['cam'] = K.cam(60, 2.8); garden(K, S); return S
CAM = [(0, (.13, -.60, .40), (.062, -.08, .000), 62, 2.8), (W.b(1), (.10, -.58, .37), (.062, -.09, .000), 60, 2.8), (W.a(3) + .4, (.07, -.52, .25), (.072, -.12, .020), 62, 2.8), (W.b(3), (.045, -.52, .19), (.065, -.12, .018), 60, 2.8), (W.a(5) + .2, (-.02, -.74, .080), (-.048, 0, .034), 46, 4.), (W.end, (-.05, -.75, .062), (-.060, 0, .034), 46, 4.), (W.dur, (-.055, -.76, .062), (-.060, 0, .034), 46, 4.)]; SHIFT = lambda t: mix(-.24, .17, ease(W.b(1) - .2, W.b(1) + 1.5, t) * (1 - ease(W.b(3) - .1, W.a(4) + 1.0, t)))  # while the words speak of God and His Prophet they stand above, never under the shoes
def frame(bpy, ctx, S, i, t):
    K = S['K']; V, pull = cloth(t); setv(S['cl'].data, V); S['cl'].hide_render = t > OUT_ + 1.2
    for k in 'RL': o, P = S[k]; o.data.attributes['dust'].data.foreach_set('value', (wiped(t, U_) if k == 'R' else np.clip(1. + .2 * (noise(U_[..., 0] * 60 + 40, U_[..., 1] * 60 + 40, 7, 4) - .5), 0, 1)).reshape(-1).astype(np.float32)); o.data.update()
    b, v, z = S['pf']; a = t - b
    for q, (o, u) in enumerate(zip(S['pd'], a)):
        o.hide_render = not 0 < u < 2.2
        if not o.hide_render: e = 1 - math.exp(-2.2 * u); s = 1 if q % 2 else -1; o.location = (AT[0] + s * (.040 + .11 * e * abs(v[q, 0])), -.10 + .035 * v[q, 1] + .03 * e * v[q, 2], .035 + .05 * e * abs(v[q, 2]) - .018 * u * u); o.scale = (z[q] * .00042 * (1 - u / 2.4),) * 3
    S['motes'](t)
    for o, r, p in S['fl']: o.rotation_euler = (.030 * math.sin(1.3 * t + p), .036 * math.sin(1.05 * t + 1.7 * p), r)
    path.__dict__.pop('f', None)  # two camera ways in one film: path() keeps the first one it was given
    if IN_ <= t < BACK: shoot(S, CAM2, t, .13, focus=np.array((G0, mix(-1.02, -.42, ease(IN_, IN_ + .9, t)) - .60 * ease(BACK - .55, BACK, t), .24))); return
    f = mix(np.array((.075, -.125, .045)), np.array((-.01, -.08, .04)), ease(W.b(3), W.a(5), t)); away = max(ease(IN_ - .55, IN_, t) if t < IN_ else 0, 1 - ease(BACK, BACK + .8, t) if t >= BACK else 0); shoot(S, CAM, t, SHIFT(t), focus=f + away * np.array((0, -.30, .05)))
CAM2 = [(IN_, (G0 - .16, -1.32, .40), (G0, -.30, .21), 50, 2.8), (BACK, (G0 + .08, -1.16, .37), (G0 + .03, -.30, .21), 50, 2.8)]
