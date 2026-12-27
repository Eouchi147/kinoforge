"""The town of palms in the north (The Road): gardens and clay houses between dark stone fields, the road that people look along every morning, the flat roofs, a street where one door after the other flies open. The people of this town are never shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('road', 'palms'); SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
MORN = dict(sun=(.86, -.28), high=.26, power=7.5, warm=(1., .68, .40), sky=(.15, .32, .62), low=(1., .74, .48), mid=(.58, .60, .66), gain=1.); DAY = dict(sun=(-.40, -.52), high=.95, power=9.5, warm=(1., .88, .72), sky=(.18, .38, .72), low=(.86, .82, .76), mid=(.56, .66, .78), gain=1.1)
LIGHT = {'town': (MORN, dict(col=(.90, .72, .54), far=3600.), .95), 'road': (dict(MORN, sun=(.80, -.42), high=.20), dict(col=(.96, .74, .52), far=620.), .85), 'roofs': (DAY, dict(col=(.86, .80, .70), far=900.), .72), 'high': (dict(DAY, sun=(.35, -.30), high=1.1), dict(col=(.93, .84, .72), far=800.), .78), 'doors': (dict(DAY, sun=(-.52, .36), high=.80), dict(col=(.92, .80, .62), far=300.), .85), 'birds': (dict(MORN, sun=(-.90, .10), high=.60, power=8.), dict(col=(.95, .78, .56), far=420.), .85)}
sm = lambda a, b, v: (lambda k: k * k * (3 - 2 * k))(np.clip((v - a) / (b - a), 0, 1)); TOWER = (-9.5, 20., 9.6)
def land(x, y):
    import town as T; x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x, y - 30); return .05 * T.nz(x * .5, y * .5, 5) + .014 * T.nz(x * 2.4, y * 2.4, 6) * np.exp(-r / 80) + 1.6 * T.nz(x * .008 + 3, y * .008, 4) * sm(60, 200, r) + 5 * T.nz(x * .02, y * .02, 7) * sm(300, 480, r)
def build(bpy, ctx, extra=None):
    import town as T, wear, cast, green, things as I; from kit3d import Kit, prop, noise
    M = stage.load('mk', 'alive_market/set.py'); cv = stage.load('cv', 'alive_caravan/set.py'); w = stage.load('wells', 'alive_wells/blender.py'); I.mats(); green.mats(); K = Kit(bpy); bpy.context.scene.cycles.transparent_max_bounces = 48; W = T.Winds(); C = cast.Cast(); g = np.random.default_rng(6); G = lambda x, y: float(land(x, y)); w.ground = G; st = dict(K=K, T=T, W=W, C=C, cv=cv, G=G, M=M, sky=None, now=None, S=[]); clear = lambda P: [p for p in P if p[3] != 'inside']
    # the ground: earth and grass in the gardens, sand on the road, fields of black stones round the town
    AS = f'{stage.N3}/assets/'; x = cast.Net('oasis', .95); p = T.pos; at = x.n('Attribute', attribute_name='wet'); la = x.n('Attribute', attribute_name='lava'); a = x.mul(x.tex(AS + 'sandy_gravel/diff.jpg', vec=p(x, 1 / 3.), box=True).outputs[0], (.80, .60, .43)); b = x.mul(x.tex(AS + 'rocky_terrain_02/diff.jpg', vec=p(x, 1 / 5.), box=True).outputs[0], (1.15, .95, .85)); c = x.mul(x.tex(AS + 'aerial_rocks_04/diff.jpg', vec=p(x, 1 / 14.), box=True).outputs[0], (.34, .31, .30)); q = x.ramp(x.noise(p(x, 1.), .16, 6), [(.30, (0, 0, 0)), (.48, (1, 1, 1))]); f = x.mul(a, b, x.mul(at.outputs['Color'], q), 'MIX'); f = x.mul(f, c, la.outputs['Fac'], 'MIX'); x.l(f, x.p.inputs['Base Color']); x.l(x.bump(x.tex(AS + 'sandy_gravel/disp.jpg', True, p(x, 1 / 3.), True).outputs[0], .03), x.p.inputs['Normal'])
    a = np.concatenate([-np.geomspace(18.2, 1500, 170)[::-1], np.linspace(-18, 18, 260), np.geomspace(18.2, 1500, 170)]); b = np.concatenate([-np.geomspace(13, 1500, 170)[::-1], np.linspace(-12.8, 62, 540), np.geomspace(62.2, 1500, 170)]); X, Y = np.meshgrid(a, b); r = np.hypot(X * .8, Y - 60); road = np.minimum(sm(2.9, 4.2, np.abs(X - 26 * np.sin(np.minimum(Y + 10, 0) / 70) * .5)), 1.); gr = K.grid('land', X, Y, land(X, Y), x.m); wet = (1 - sm(120, 175, r + 26 * T.nz(X * .02, Y * .02, 3))) * road; lava = sm(190, 260, r + 60 * T.nz(X * .01, Y * .01, 9)) * (1 - sm(560, 700, r)) * sm(20, 60, np.abs(X - 13 * np.sin(np.minimum(Y + 10, 0) / 70)))
    q = gr.data.attributes.new('wet', 'FLOAT_COLOR', 'POINT'); q.data.foreach_set('color', np.stack([wet, wet, wet, wet * 0 + 1], -1).reshape(-1).astype(np.float32)); q = gr.data.attributes.new('lava', 'FLOAT', 'POINT'); q.data.foreach_set('value', lava.reshape(-1).astype(np.float32)); h = M.hills(8, 700., 3400.); h.scale.z = .75; h.location = (0, 40, -6)
    # the street: houses of clay with doors that swing, garden walls with palms behind them
    D = st['doors'] = []
    def leaf(at, w_, h_, sd, ang):
        e = K.empty('leaf', at); e.rotation_euler.z = ang; L = [T.box((-w_ / 6 * (i + .5), 0, h_ / 2), (w_ / 6 - .008, .05, h_ - .02 * (i % 2)), 'door') for i in range(6)] + [T.box((-w_ / 2, -.045, z), (w_ - .05, .045, .11), 'door') for z in (h_ * .17, h_ * .52, h_ * .85)]; o = T.put(L, 'leafo'); o.parent = e; return e
    k = 0
    for sd in (-1, 1):
        y = -3.; i = 0
        while y < 50:
            L = [7.2, 5.6, 8.4, 6.2, 7.0][(i * 2 + (sd > 0)) % 5]; f = 3.35 + .25 * math.sin(i * 2.7 + sd); hh = [3.3, 3.6, 6.1, 3.4][(i + (sd > 0)) % 4]
            if (i + (sd > 0)) % 3 == 1: T.put(T.wall((sd * f, y + L) if sd > 0 else (sd * f, y), (sd * f, y) if sd > 0 else (sd * f, y + L), -.2, 1.9, 'house', (), 30 + i, .45, .08, .3, .3), 'gwall')
            else:
                dc = L * (.36 if i % 2 else .6); a0, b0 = ((sd * f, y + L), (sd * f, y)) if sd > 0 else ((sd * f, y), (sd * f, y + L)); m = ['house', 'house3', 'house2'][i % 3]; win = [(max(.5, dc - 2.3), max(.5, dc - 2.3) + .5, 2.2, 2.7)] if dc > 2.6 else [(dc + 1.5, dc + 2.0, 2.2, 2.7)]; P = clear(T.wall(a0, b0, -.25, hh, m, [(dc - .55, dc + .55, -1, 2.05)] + win, 40 + i * 2 + (sd > 0), .42, .05)); yw = lambda s: y + L - s if sd > 0 else y + s; q0, q1 = sorted((yw(dc - .55), yw(dc + .55)))
                P += T.wall((sd * f, y), (sd * (f + 6), y), -.25, hh, m, (), 90 + i, .4, .05) if sd > 0 else T.wall((sd * (f + 6), y), (sd * f, y), -.25, hh, m, (), 90 + i, .4, .05); P += [T.box((sd * (f + 3.2), y + L / 2, hh - .12), (6.0, L - .3, .26), 'roof'), T.box((sd * (f + 2.6), y + L / 2, hh / 2), (.1, L - .2, hh), 'house4'), T.box((sd * (f + .14), (q0 + q1) / 2, 2.12), (.36, 1.7, .15), 'palmwood'), T.box((sd * (f - .15), (q0 + q1) / 2, .03), (.5, 1.4, .15), 'stones')] + [wear.tube([(sd * (f + .5), yy, hh - .42), (sd * (f - .42), yy, hh - .44)], .05, 'pole', 8) for yy in np.arange(y + .5, y + L - .2, .8)]
                T.put(P, 'house'); e = leaf((sd * (f + .22), q1 - .02 if sd > 0 else q0 + .02, .06), 1.06, 1.96, sd, 0); D.append((e, sd, q0, k)); k += 1
            y += L + .04; i += 1
    T.put(T.house(TOWER[0] - 3.4, TOWER[1] - 3.2, TOWER[0] + 3.2, TOWER[1] + 3.2, TOWER[2], 66, 'e', 'stones'), 'tower'); P = [T.box((TOWER[0], TOWER[1], TOWER[2] - .55), (6.3, 6.1, .25), 'roof')]
    P += T.jar((TOWER[0] - 1.2, TOWER[1] - 2.3, TOWER[2] - .42), .55, 'clay', 3, 1) + I.folded((TOWER[0] + .9, TOWER[1] - 2.2, TOWER[2] - .42), .6, .44, 3, 'dye-madder', 12, 4, .032) + T.basket((TOWER[0] + 1.7, TOWER[1] - 2.35, TOWER[2] - .42), .26, .22, 'spice-dates', 5); T.put(P, 'towertop')
    # what stands and lies in the street
    P = []
    for i in range(16): sd = g.choice([-1, 1]); y = g.uniform(-2, 40); xx = sd * g.uniform(2.6, 2.95); P += T.jar((xx, y, G(xx, y) - .01), g.uniform(.4, .75), 'clay', i, i % 3) if i % 3 else T.basket((xx, y, G(xx, y)), .28, .28, 'spice-dates', i)
    for i in range(420): xx = g.uniform(-2.9, 2.9); y = g.uniform(-14, 40); r_ = g.uniform(.007, .026); P.append(wear.sack((xx, y, G(xx, y)), (r_ * 2, r_ * 2.3, r_ * 1.3), 'roof', i, sag=0, n=6, m=8, e=.9))
    T.put(P, 'things'); [W.add(T.hanging(sd * 3.0 - .02 * j, y + j * .8, sd * 3.0 - .02 * j, y + .6 + j * .8, 2.9 + .1 * j, 1.2, 1.6, .04, 70 + i * 3 + j, 1.3, 22, 26), 'dye-' + ['saffron', 'indigo', 'cream', 'rust', 'madder'][(i * 2 + j) % 5], (1, 2)) for i, (sd, y) in enumerate(((-1, 6.5), (1, 11.5), (-1, 21.))) for j in range(2)]
    # palms: in the gardens, along the street, all round the town
    N = [(-5.3, 9.6, 7.4, 1), (5.6, 5.4, 8.2, 1), (6.4, 15.2, 6.8, 1), (-6.2, -4.5, 7.2, 1), (6.0, -7.5, 8.4, 1), (-4.9, 27, 8.0, 0), (5.2, 29, 7.4, 0)]; B = [(0, 0)]; H = [6.2, 7.0, 7.8, 8.6]; L = []
    for i in range(12000):
        if len(L) > 980: break
        r_ = 150 * math.sqrt(g.random()); a_ = g.uniform(0, 6.28); xx, y = r_ * math.cos(a_) * 1.35, 62 + r_ * math.sin(a_); hx = abs(xx - 13 * math.sin(min(y + 10, 0) / 70))
        if hx < 4.6 or (hx < 10.6 and -4 < y < 52 and abs(xx) < 10.6) or (abs(xx - TOWER[0]) < 5 and abs(y - TOWER[1]) < 5) or noise(np.array([[xx / 38. + 4]]), np.array([[y / 38.]]), 5, 3)[0, 0] < .40: continue
        if extra and extra(xx, y): continue
        if any((xx - q[0]) ** 2 + (y - q[1]) ** 2 < 6.5 for q in L[-260:]): continue
        L.append((xx, y, H[i % 4], 0))
    st['S'].append(w.Palms(K, N + L)); vh = [green.mesh(T.moved(T.house(-a_ / 2, -b_ / 2, a_ / 2, b_ / 2, h_, 300 + i, 's' if i % 2 else 'e'), (0, 0, 0)), 'homes') for i, (a_, b_, h_) in enumerate(((8, 7, 3.4), (7, 6, 3.7), (9, 6.4, 3.3), (7.4, 7.4, 6.2), (6.4, 6.4, 8.8)))]; O = st['homes'] = []
    for i in range(2600):
        if len(O) > 130: break
        r_ = 140 * math.sqrt(g.random()); a_ = g.uniform(0, 6.28); xx, y = r_ * math.cos(a_) * 1.3, 62 + r_ * math.sin(a_)
        if (abs(xx) < 15 and -30 < y < 60) or (extra and extra(xx, y, 9)) or any(math.hypot(xx - o.location.x, y - o.location.y) < 11 for o in O) or min((xx - q[0]) ** 2 + (y - q[1]) ** 2 for q in L) < 9 or (y < 0 and abs(xx - 13 * math.sin(min(y + 10, 0) / 70)) < 9): continue
        O.append(K.add('home', vh[int(g.integers(5)) if g.random() < .5 else int(g.integers(3))], loc=(xx, y, G(xx, y) - .1), rot=(0, 0, g.normal() * .12 + g.integers(4) * math.pi / 2)))
    bu = [green.mesh(green.tree(20 + i, ['vineleaf', 'treeleaf'][i % 2], 900, False, .11), 'bush') for i in range(3)]; S = []
    for i in range(1500):
        r_ = 150 * math.sqrt(g.random()); a_ = g.uniform(0, 6.28); xx, y = r_ * math.cos(a_) * 1.3, 62 + r_ * math.sin(a_)
        if (abs(xx) < 10.8 and -5 < y < 53) or abs(xx - 13 * math.sin(min(y + 10, 0) / 70)) < 4.4 or (extra and extra(xx, y)): continue
        S.append((xx, y, G(xx, y) - .05, g.uniform(0, 6.3), g.uniform(.7, 1.9)))
    green.many(K, bu, S); gr = stage.load('cv_hills', 'cave_hills/blender.py'); gr.Grass(bpy, cast, 520, lambda q_, i_: ((1 if q_.random() < .5 else -1) * q_.uniform(3.4, 9), q_.uniform(-46, -4)), 3, G); m = [m_ for m_ in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m_]
    for i in range(260): xx, y = g.normal() * 60, -70 - 160 * g.random(); s = .12 * 7 ** (g.random() ** 2); me = m[i % len(m)]; K.add('rock', me, loc=(xx, y, G(xx, y) - s * .1), rot=(g.normal() * .3, g.normal() * .3, g.uniform(0, 6.3))).scale = (s / max(me['size']),) * 3
    st['smoke'] = [T.smoke(None, (o.location.x, o.location.y, 3.4), 11., .9, .40, (.80, .72, .64), i) for i, o in enumerate(O[::9][:9])]
    st['up'] = M.Doves(46, (-2.5, 12, 1.2), (6, 34, 15), 3.0, 5.5, .95, 5); st['over'] = M.Doves(18, (-60, -20, 26), (40, 60, 32), 5.0, 9., 1.6, 8); C.add('hen', 'rest', (), at=(1.9, 5.2, 0), face=210, ground=G, smooth=1); C.add('hen', 'rest', (), at=(2.2, 4.6, 0), face=130, ground=G, phase=9, smooth=1); C.add('goat', 'stand', (), at=(-2.2, 13, 0), face=100, ground=G); C.add('donkey', 'stand', ('panniers',), at=(-3.4, -9.5, 0), face=160, ground=G, smooth=1); C.add('camel', 'low', ('halter',), at=(5.4, -13, 0), face=200, ground=lambda x, y: G(x, y) - .11, smooth=1)
    st['cam'] = K.cam(35, 2.8); return st
def light(st, bpy, L, A, e):
    st['sky'] = st['cv'].heaven(old=st['sky'], **L); st['T'].haze(**A, most=.78); st['T'].finish(); bpy.context.scene.view_settings.exposure = e
def alive(st, t, tt, loc): st['C'].set(tt + .5); st['W'].set(t * 1.1 + 1); [f(t * 1.2, loc) for f in st['S']]; [f(tt + 2, loc) for f, _ in st['smoke']]
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, G = st['K'], st['G']
    if st['now'] != n: st['now'] = n; light(st, bpy, *LIGHT[n]); [setattr(o[0], 'hide_render', n != 'birds') for o in st['up'].o]; [setattr(o[0], 'hide_render', n not in ('town', 'high')) for o in st['over'].o]
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w); x, y, z = TOWER
    for e, sd, yy, k in st['doors']:  # shut; in the picture of the doors one after the other flies open
        a = 0. if n in ('town', 'road', 'roofs', 'high') else 1. if n == 'birds' else S_((tt - .5 - .34 * abs(yy - 3) / 3) / .42); a = a * (1 + .10 * math.exp(-max(0, tt - 1.4) * 3) * math.sin(tt * 16) * (0 < a < 1.1)); e.rotation_euler.z = sd * math.pi / 2 - sd * math.radians(96 * a)
    if n == 'town': loc = aim((-108, -92, 40), (-98, -84, 38), (4, 40, 2), lens=32)
    if n == 'road': loc = aim((-1.1, -4.6, 1.5), (-.7, -7.6, 1.62), (5.5, -60, 1.5), lens=30, fs=5.6, sharp=8.)
    if n == 'roofs': loc = aim((x + 14, y - 16, 9.4), (x + 11, y - 14, 9.9), (x - 2, y + 16, 3.6), lens=30, fs=5.6, sharp=16.)
    if n == 'high': loc = aim((x + 1.7, y + 1.7, z + 1.35), (x + 1.1, y - .2, z + 1.30), (12, -120, 4.0), (9, -130, 3.4), lens=30, fs=5.6, sharp=8., sharp2=60.)
    if n == 'doors': loc = aim((.6, -1.4, 1.45), (.2, 1.3, 1.52), (-.1, 14, 1.75), lens=26, fs=4., sharp=6.)
    if n == 'birds': loc = aim((-.7, 4.2, 1.25), (-.3, 5.4, 1.5), (.9, 17, 5.0), (1.0, 18, 6.6), lens=25, fs=4., sharp=9.)
    alive(st, t, tt, loc); st['up'](tt); st['over'](tt)
