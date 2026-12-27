"""The mosque of mud and palm trunks in the town of palms (The Road): rows of bricks drying in the sun and a wall that rises faster than the day goes by, a pile that gets smaller, bread broken for a full house, the finished shade under palm leaves, and the high roof beside it when the first call goes over the town. Nobody is shown: those who built it and the one who calls are left to the words."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('rd_palms', 'road_palms/blender.py'); SHOTS = stage.shots('road', 'mosque'); SETTINGS = B.SETTINGS; mix, S_ = stage.mix, stage.soft
X0, X1, Y0, Y1 = 19., 41., 11., 29.; TALL = (13.9, 23., 8.6); MEAL = (24.4, 33.6)
MORN, DAY = B.MORN, B.DAY
LIGHT = {'bricks': (dict(MORN, sun=(-.72, -.10), high=.34, power=8.), dict(col=(.95, .78, .56), far=420.), .85), 'trunks': (dict(MORN, sun=(-.70, .30), high=.42, power=8.), dict(col=(.95, .78, .56), far=420.), .75), 'bread': (dict(MORN, sun=(-.88, -.20), high=.46, power=8.5), dict(col=(.96, .80, .58), far=300.), .70),
         'roof': (dict(DAY, sun=(.42, -.62), high=.80, power=10.), dict(col=(.90, .80, .64), far=420.), 1.6), 'morning': (dict(MORN, sun=(.88, .12), high=.20, power=9.5, warm=(1., .62, .34)), dict(col=(1., .74, .48), far=1500.), .72)}
def mud(name='mudbrick', wet=0.):
    """bricks of mud and straw, every one a little different"""
    import cast, town as T; x = cast.Net(name, .30 if wet else .95); A = f'{stage.N3}/assets/brown_mud_dry/'; p = T.pos(x, 1 / 1.3); c = x.mul(x.tex(A + 'diff.jpg', vec=p, box=True).outputs[0], (.62, .56, .50) if wet else (1.12, .98, .82)); g = x.n('NewGeometry'); c = x.mul(c, x.ramp(g.outputs['Random Per Island'], [(0, (.72, .68, .64)), (1, (1.24, 1.18, 1.08))]))
    s = x.noise(T.pos(x, 1.), 58., 3); x.l(x.mul(c, x.ramp(s, [(.60, (1, 1, 1)), (.68, (1.5, 1.36, 1.05))])), x.p.inputs['Base Color']); x.l(x.bump(x.noise(T.pos(x, 1.), 34, 6), .008, 1., x.bump(x.tex(A + 'disp.jpg', True, p, True).outputs[0], .02)), x.p.inputs['Normal']); T._t[name] = x.m
def frond(seed, L=3.0):
    """one leaf of a palm, laid flat"""
    import wear; g = np.random.default_rng(seed); u = np.linspace(0, 1, 9); r = np.stack([u * L, .10 * L * u ** 2 * g.normal() * .6, .05 * np.sin(u * 3)], -1); P = [wear.tube(r, np.interp(u, [0, 1], [.022, .005]), 'driedleaf', 6)]
    for i in range(52):
        k = .06 + .93 * i / 52; q = np.array([np.interp(k, u, r[:, j]) for j in range(3)]); s = 1 if i % 2 else -1; l = .62 * math.sin(math.pi * min(1, k * .8 + .16)) * g.uniform(.8, 1.15); a = math.radians(s * (48 - 18 * k) + g.normal() * 5); d = np.array([math.cos(a), math.sin(a), 0]); n = np.array([-d[1], d[0], 0]) * .019; t = np.linspace(0, 1, 5)[:, None]; m = q + d * l * t + np.array([0, 0, -1]) * (.10 * l * t ** 2 + g.normal() * .02 * t); w = np.array([.7, 1, .9, .6, .08])[:, None]; P.append(wear.grid(np.stack([m - n * w, m + n * w + [0, 0, .006]], 1), 'driedleaf'))
    return P
def half(at, r, seed, deg):
    """half a loaf, torn"""
    import town as T, things as I; out = []
    for v, f, u, m in I.loaf((0, 0, 0), r, seed): v = v.copy(); e = .06 * r * np.sin(v[:, 1] * 62 / (r / .13) + seed) + .05 * r * np.sin(v[:, 1] * 171 / (r / .13)); v[:, 0] = np.maximum(v[:, 0], e); out.append((v, f, u, m))
    return T.moved(out, at, deg)
def build(bpy, ctx):
    free = lambda x, y, m=2.: X0 - 9 - m < x < X1 + 2 + m and -4 - m < y < 38 + m; st = B.build(bpy, ctx, free); import town as T, wear, cast, green, things as I; K, G = st['K'], st['G']; g = np.random.default_rng(4); mud(); mud('wetmud', 1.); x = cast.Net('driedleaf', .8); x.l(x.mul(x.ramp(x.noise(T.pos(x, 1.), 3., 3), [(.35, (.30, .27, .11)), (.65, (.52, .42, .21))]), (1, 1, 1)), x.p.inputs['Base Color']); T._t['driedleaf'] = x.m
    a, b = np.linspace(X0 - 8, X1 + 3, 300), np.linspace(-5, 38, 300); X, Y = np.meshgrid(a, b); K.grid('yard', X, Y, B.land(X, Y) + .03 + .02 * T.nz(X * 1.3, Y * 1.3, 9), T.mat('street')); gy = lambda x, y: G(x, y) + .03
    # the walls, brick on brick; cut into eighty steps so that they can rise
    W = []; N = 80; cs = .148
    def brick(p, d, seed): return T.moved([wear.sack((0, 0, .066), (.405, .33, .128), 'mudbrick', seed, sag=0, n=7, m=12, e=.22)], p, d)[0]
    for sd, (p, q, gate) in enumerate((((X0, Y1), (X1, Y1), None), ((X1, Y1), (X1, Y0), (11., 12.4)), ((X0, Y0), (X0, Y1), (8.2, 9.8)), ((X1, Y0), (X0, Y0), (10.2, 12.)))):
        L = math.dist(p, q); dx, dy = (q[0] - p[0]) / L, (q[1] - p[1]) / L; an = math.degrees(math.atan2(dy, dx))
        for c in range(15):
            for i in range(int(L / .42)):
                s = (i + .5 * (c % 2) + .25) * .42
                if s > L or gate and gate[0] < s < gate[1]: continue
                xx, yy = p[0] + dx * s, p[1] + dy * s; key = c + 2.4 * float(T.nz(np.array(s * .22 + sd * 7), np.array(sd * 1.), 3)) + .6 * g.random(); W.append((key, sd, brick((xx + g.normal() * .008, yy + g.normal() * .008, gy(p[0], p[1]) + c * cs - .03), an + g.normal() * 1.2 + (180 if g.random() < .5 else 0), int(g.integers(400)))))
    W.sort(key=lambda q: q[0]); st['wall'] = []; st['south'] = T.put([q[2] for q in W if q[1] == 3], 'southwall'); V = [q[2] for q in W if q[1] != 3]; k0 = len(V) // 6; T.put(V[:k0], 'wall0'); R = V[k0:]; st['wall'] = [T.put(R[i * len(R) // N:(i + 1) * len(R) // N], 'wallstep') for i in range(N)]
    # the place where the bricks are made: rows in the sun, the pit of wet mud, the frame, water, straw
    P = []; O = []
    for i in range(17):
        for j in range(11):
            xx, yy = 22.4 + i * .66 + g.normal() * .02, 1.2 + j * .52 + g.normal() * .02
            if g.random() < .05: continue
            P.append(brick((xx, yy, gy(xx, yy) - .01), g.normal() * 3, int(g.integers(400))))
    pit = (34.9, 5.4); u, v = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 6.283, 120)); r = u * (1.55 + .16 * np.sin(v * 3) + .08 * np.sin(v * 7)); XX, YY = pit[0] + r * np.cos(v) * 1.25, pit[1] + r * np.sin(v); K.grid('pit', XX, YY, np.vectorize(lambda a_, b_: gy(a_, b_))(XX, YY) + .10 * np.exp(-((u - .86) / .10) ** 2) + .02 + .055 * T.nz(XX * 3, YY * 3, 4) * (u < .84), T.mat('wetmud'))
    def mould(at, d): return T.moved([T.box((0, s * .21, .07), (.62, .035, .15), 'door') for s in (-1, 1)] + [T.box((s * .22, 0, .07), (.035, .40, .15), 'door') for s in (-1, 1)], at, d)
    P += mould((33.0, 2.55, gy(33, 2.5)), 12) + [brick((33.0, 2.55, gy(33, 2.5) - .02), 12, 3)] + T.jar((36.9, 7.0, gy(36.9, 7.)), .62, 'clay', 3, 1) + T.jar((37.4, 6.3, gy(37.4, 6.3)), .5, 'clay', 5, 0) + T.basket((33.3, 7.2, gy(33.3, 7.2)), .30, .24, None, 4) + T.basket((32.6, 6.8, gy(32.6, 6.8)), .27, .22, 'driedleaf', 6) + [T.heap((37.6, 3.2, gy(37.6, 3.2)), .95, .55, 'driedleaf', 3)]
    for i in range(9): z = [0, 0, 0, 0, 1, 1, 1, 2, 2][i]; o_ = [0, 1, 2, 3, .5, 1.5, 2.5, 1, 2][i]; yy = 7.9 + o_ * .37; e = 17.1 + g.uniform(-.25, .25); zz = gy(19, yy) + .18 + z * .32; P.append(wear.tube([(e, yy, zz), (e + 1.8, yy + .03, zz + .02), (e + 3.9, yy + g.normal() * .05, zz)], [.18, .165, .15], 'palmwood', 12, uv=(1, 5)))  # palm trunks
    T.put(P, 'work'); st['work'] = [o for o in bpy.data.objects if o.name.split('.')[0] in ('work', 'pit')]
    # the pile that is carried away, brick by brick
    st['pile'] = []; pa = (28.2, 8.7)
    for c in range(7):
        for i in range(7 - (c > 4)):
            for j in range(3): xx, yy = pa[0] + (i - 3) * .425 + g.normal() * .012 + .04 * (c % 2), pa[1] + (j - 1) * .345 + g.normal() * .01; st['pile'].append((c + .9 * g.random(), T.put([brick((xx, yy, gy(*pa) + c * .132 - .01), g.normal() * 2.5 + 180 * (g.random() < .5), int(g.integers(400)))], 'pilebrick')))
    st['pile'].sort(key=lambda q: -q[0]); st['pile'] = [o for _, o in st['pile']]; st['pa'] = (*pa, gy(*pa))
    # the shade: palm trunks for columns, beams, a roof of palm leaves with holes that let the sun in
    P = []; zt = gy(30, 26) + 2.55
    for i in range(8):
        for j in range(3): xx, yy = X0 + 1.7 + i * 2.66, Y1 - .9 - j * 2.7; b0 = g.normal(size=2) * .07; P.append(wear.tube([(xx, yy, gy(xx, yy) - .15), (xx, yy, gy(xx, yy) + 1.3), (xx, yy, zt)], [.20, .165, .15], 'palmwood', 14, uv=(1, 4)))
    for j in range(3): yy = Y1 - .9 - j * 2.7; P += [wear.tube([(X0 + .4 + i * 5.33, yy, zt + .10), (X0 + 5.9 + i * 5.33, yy + .05, zt + .10)], .12, 'palmwood', 10, uv=(1, 5)) for i in range(4)]
    P += [wear.tube([(xx, Y1 + .2, zt + .24), (xx + g.normal() * .1, Y1 - 6.9, zt + .24)], .05, 'pole', 7, uv=(1, 5)) for xx in np.arange(X0 + .3, X1, .74)]; T.put(P, 'shade'); F = [green.mesh(frond(i), 'frond') for i in range(5)]; st['roof'] = [o for o in bpy.data.objects if o.name.split('.')[0] == 'shade']
    for i in range(560):
        xx, yy = g.uniform(X0 - .1, X1 - .2), g.uniform(Y1 - 7.1, Y1 + .3); an = (math.pi / 2 if i % 2 else 0) + (math.pi if g.random() < .5 else 0) + g.normal() * .22; o = K.add('frondr', F[i % 5], loc=(xx - 1.4 * math.cos(an), yy - 1.4 * math.sin(an), zt + .30 + .10 * g.random() + .0002 * i), rot=(g.normal() * .05, g.normal() * .03, an)); st['roof'].append(o)
    T.put(T.jar((X0 + 1.1, Y1 - 6.6, gy(20, 22.4)), .66, 'clay', 8, 1) + T.jar((X0 + 1.75, Y1 - 6.9, gy(20, 22)), .5, 'clay', 9, 0) + T.moved([wear.grid(np.stack([*np.meshgrid(np.linspace(-1.5, 1.5, 20), np.linspace(-.9, .9, 14)), .012 + 0 * np.meshgrid(np.linspace(-1.5, 1.5, 20), np.linspace(-.9, .9, 14))[0]], -1), 'mat', False, (3, 2))], (33.4, 25.2, gy(33.4, 25.2) + .035), 4), 'inside_')
    # the high house beside it, and a flat roof with nobody on it
    x, y, z = TALL; T.put(T.house(x - 3.3, y - 3.4, x + 3.3, y + 3.4, z, 71, 'e', 'house2'), 'tallhouse'); T.put([T.box((x, y, z - .55), (6.3, 6.5, .25), 'roof')] + T.jar((x + 2.3, y - 2.5, z - .42), .55, 'clay', 13, 1) + T.basket((x + 1.5, y - 2.6, z - .42), .28, .22, 'spice-dates', 5), 'talltop')
    # bread for a full house, on a cloth beside a garden wall, a door that stands open behind it
    x, y = MEAL; z = gy(x, y); T.put([p for p in T.wall((x + 6, y + 2.1), (x - 5, y + 2.1), z - .3, z + 3.1, 'house3', [(4.6, 5.7, -1, z + 2.0)], 81, .45, .06) if p[3] != 'inside'] + [T.box((x + .85, y + 4.6, z + 1.5), (5., .2, 3.4), 'house2'), T.box((x + .85, y + 3.5, z + 3.0), (5., 2.4, .2), 'roof')], 'house'); D = [T.box((x - .22 + i * .19, y + 2.75, z + 1.0), (.18, .05, 1.96), 'door') for i in range(6)]; T.put(T.moved([(v - np.array([x - .3, y + 2.75, 0]), f, u, m) for v, f, u, m in D], (x + .32, y + 2.55, 0), 72), 'opendoor')
    M_ = [wear.grid(np.stack([A_, B_, z + .072 + .006 * T.nz(A_ * 5, B_ * 5, 3)], -1), 'rug', False, (1, 1)) for A_, B_ in [np.meshgrid(np.linspace(x - 1.0, x + 1.0, 60), np.linspace(y - .62, y + .62, 40))]]; q = z + .086
    M_ += half((x + .035, y - .10, q + .004), .155, 4, -14) + half((x - .045, y - .085, q + .004), .155, 4, 172) + I.loaf((x + .70, y - .22, q + .010), .15, 6) + I.loaf((x + .68, y - .20, q + .048), .145, 9, .05) + I.loaf((x - .74, y - .16, q + .010), .15, 11) + I.bowl((x + .30, y - .36, q), .115, .07, 'clay', 12) + I.bowl((x - .36, y - .34, q), .115, .07, 'turned', 14) + I.cup((x + .56, y + .20, q), .042, .078, 'clay', 8) + I.cup((x - .58, y + .22, q), .042, .078, 'clay', 9) + I.cup((x + .06, y - .40, q), .042, .078, 'clay', 10) + I.bowl((x - .42, y + .02, q), .125, .075, 'turned', 2, 'wheat' if False else None) + I.bowl((x + .42, y - .02, q), .125, .075, 'turned', 5) + I.bowl((x + .02, y + .27, q), .15, .06, 'clay', 7) + I.dates((x + .02, y + .27, q + .030), 34, .105, 3) + I.cup((x - .25, y + .27, q), .042, .078, 'clay', 3) + I.cup((x + .29, y + .25, q), .042, .078, 'clay', 5) + T.jar((x + .80, y + .42, q), .40, 'clay', 4, 0) + I.folded((x - .82, y + .42, q), .30, .22, 3, 'dye-olive', 8, 4, .024); T.put(M_, 'meal'); st['steam'] = None
    for xx, yy, fc, who, mv in ((36.2, 9.0, 200, 'goat', 'stand'), (37.6, 9.6, 150, 'goat2', 'graze'), (31.3, 7.7, 110, 'hen', 'rest'), (30.6, 8.3, 230, 'hen', 'rest'), (x - 1.75, y + .9, 20, 'hen', 'rest'), (x - 2.2, y + .45, 70, 'hen', 'rest'), (21.0, 16.0, 120, 'sparrow', 'rest'), (39.3, 14.5, 215, 'donkey', 'stand')): st['C'].add(who, mv, ('panniers',) if who == 'donkey' else (), at=(xx, yy, 0), face=fc, ground=gy, phase=int(xx * 3) % 20, smooth=1)
    st['mv'] = st['M'].Doves(60, (13, 18, 7.6), (40, 46, 26), 4.4, 7., 1., 9); st['cv_dust'] = st['cv'].Dust(40, lambda k, t: (30 + 6 * math.sin(k * 5.1), 10 + 5 * math.sin(k * 3.7), gy(30, 10) + .1), col=(1., .86, .66), size=(.3, 2.6), dens=.12, life=3., wind=(.8, .3), seed=6); st['tall'] = TALL; st['gy'] = gy; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, gy = st['K'], st['gy']; hide = lambda L, h: [setattr(o, 'hide_render', bool(h)) for o in L]
    if st['now'] != n:
        st['now'] = n; B.light(st, bpy, *LIGHT[n]); hide([o[0] for o in st['up'].o] + [o[0] for o in st['over'].o], True); hide([o[0] for o in st['mv'].o], n != 'morning'); work = n in ('bricks', 'trunks'); hide(st['work'] + st['pile'], not work); hide(st['roof'] + [o for o in bpy.data.objects if o.name.startswith('inside_')] + [st['south']], work); hide(st['cv_dust'].o, n not in ('bricks', 'trunks')); hide(st['wall'], False); [setattr(e, 'rotation_euler', (0, 0, sd * math.pi / 2 - sd * 1.6 * (n == 'morning'))) for e, sd, yy, k in st['doors']]
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w); x, y, z = TALL; mx, my = MEAL; mz = gy(mx, my)
    if work_ := n in ('bricks', 'trunks'):  # days go by: the walls rise and the pile sinks while the shadows turn
        k = S_(tt / 3.1) if n == 'bricks' else 1.; [setattr(o, 'hide_render', j / len(st['wall']) > k * .98) for j, o in enumerate(st['wall'])]; j0 = .15 + .75 * tt / 1.9 if n == 'trunks' else 0.; [setattr(o, 'hide_render', j / len(st['pile']) < j0) for j, o in enumerate(st['pile'])]
        import mathutils; s = LIGHT[n][0]; az = math.atan2(s['sun'][1], s['sun'][0]) - (.55 * u if n == 'bricks' else .16 * u); st['sky']['sun'].rotation_euler = (-mathutils.Vector((math.cos(az), math.sin(az), s['high'] * (1 + .5 * u)))).to_track_quat('-Z', 'Y').to_euler()
    if n == 'bricks': loc = aim((22.6, -1.6, gy(23, 0) + 1.25), (24.6, -.4, gy(24, 0) + 1.7), (31.5, 24, 1.1), lens=26, fs=5.6, sharp=6., sharp2=24.)
    if n == 'trunks': loc = aim((st['pa'][0] - 1.9, st['pa'][1] - 2.7, st['pa'][2] + .85), (st['pa'][0] - 1.6, st['pa'][1] - 2.5, st['pa'][2] + .80), (st['pa'][0] + .5, st['pa'][1] + 1.6, st['pa'][2] + .55), lens=32, fs=3.2, sharp=(st['pa'][0], st['pa'][1] - .4, st['pa'][2] + .5))
    if n == 'bread': loc = aim((mx - .50, my - 1.42, mz + .64), (mx + .22, my - 1.36, mz + .68), (mx + .03, my + .26, mz + .16), lens=38, fs=2.8, sharp=(mx, my - .08, mz + .10))
    if n == 'roof': loc = aim((39.2, 27.3, gy(39, 27) + 1.35), (36.4, 26.4, gy(36, 26) + 1.55), (22, 22.6, 2.0), (18, 22.2, 3.1), lens=26, fs=5.6, sharp=9.)
    if n == 'morning': loc = aim((x + 2.4, y - 8.6, z + .9), (x + 3.6, y - 12.0, z + 6.0), (x + 2.6, y + 14, z - 1.2), (x + 9, y + 30, z - 5.5), lens=26, fs=5.6, sharp=10., k=S_(u) * .7 + u * .3)
    B.alive(st, t, tt, loc); st['mv'](tt + .3); st['cv_dust'](tt + 5, loc)
