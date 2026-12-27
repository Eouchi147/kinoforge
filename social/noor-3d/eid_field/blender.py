"""The prayer of Eid on the grass, and the way home through the trees (the Eid film): one imam alone in front, the men in straight rows behind him, the women in rows of their own behind the men; mats of every colour that touch each other on the same ground; a family that goes home by another path. Everybody is of today, nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('eid', 'field'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .45, 'max_bounces': 6, 'denoising_prefilter': 'FAST'}; S_ = stage.soft; PX = 90.
SOFT = [(1.12, 1.10, 1.02), (.62, .84, .96), (1.08, .80, .62), (.80, 1.0, .80), (1.10, .98, .64), (.96, .74, .84), (.90, .92, 1.05), (.70, .74, .82)]; RUGS = ('#e8685a', '#5fc0a4', '#6a9be0', '#f2b04e', '#b088c8', '#a8c05c', '#f09a78', '#58b0c4', '#e0688a')
ground = lambda x, y: .10 * math.sin(x * .11 + 1) * math.sin(y * .09) * min(1., max(0., (math.hypot(x if x < 45 else x - PX, y - 6) - 14) / 14.))
def build(bpy, ctx):
    import cast, town as T, wear, green, flat; from kit3d import Kit, tile; K = Kit(bpy); g = np.random.default_rng(12); green.mats(); cv = stage.load('cv', 'alive_caravan/set.py'); hl = stage.load('cv_hills', 'cave_hills/blender.py'); st = dict(K=K, T=T)
    st['sky'] = cv.heaven(sun=(.62, .78), high=.80, warm=(1., .85, .62), power=7.0, sky=(.30, .52, .84), low=(1., .88, .68), mid=(.74, .82, .90), gain=1.5, glow=1.4)
    x = cast.Net('lawn', .9); n1 = x.noise(T.pos(x, 1.), 2.2, 8); n2 = x.noise(T.pos(x, 1.), 60., 4); c = x.mul(x.ramp(n1, [(.30, (.060, .095, .022)), (.62, (.125, .175, .045)), (.85, (.19, .21, .07))]), x.ramp(n2, [(.3, (.62, .66, .60)), (.7, (1.2, 1.18, 1.1))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(n2, .035), x.p.inputs['Normal'])
    X, Y = np.meshgrid(np.linspace(-60, 150, 200), np.linspace(-40, 130, 160)); K.grid('lawn', X, Y, np.vectorize(ground)(X, Y) - .004, x.m)
    GC = (((.060, .110, .018), (.20, .30, .060)), ((.075, .130, .022), (.26, .34, .075)), ((.050, .095, .020), (.17, .26, .055)), ((.090, .135, .030), (.30, .35, .10)), ((.065, .120, .020), (.22, .31, .06)))
    # the rows: feet on one line, mats side by side
    MEN = [5.2 - 1.42 * i for i in range(4)]; WOMEN = [-1.9 - 1.42 * i for i in range(3)]; N = 17; W = .74; C = st['C'] = cast.Cast(); fl = type('F', (), {})(); fl.K, fl.T, fl.g, fl.wear, fl._tile = K, T, g, wear, tile; R_ = [flat.Flat.rug(fl, 0, 0, 0, W - .03, 1.20, c) for c in RUGS]
    for o in R_: o.hide_render = True
    def mat(px, y): o = K.add('mat', R_[int(g.integers(len(RUGS)))].data, loc=(px, y + .30, .004), rot=(0, 0, g.normal() * .008)); return o
    SO = [(.05, .05, .055), (.80, .78, .72), (.16, .17, .20), (.70, .68, .64)]; st['rows'] = [mat(0, 7.9)]
    def one(who, px, y, i): C.add('now-' + who, 'bow', (), at=(px, y, .012), face=180 + g.normal() * 1.2, phase=int(g.integers(4, 9)), size=g.uniform(.955, 1.03) * (.78 if who in ('boy', 'girl') else 1), smooth=1 if abs(px) < 3.2 else 0, coat=SOFT[i % 8] if who in ('kameez', 'thobe', 'scarf', 'shirt', 'hood') else (1, 1, 1), socks=(*SO[i % 4], 1.))
    one('thobe', 0, 7.9, 0)
    for r, y in enumerate(MEN + WOMEN):
        fem = r >= len(MEN); order = ['scarf', 'abaya', 'scarf', 'girl', 'scarf'] if fem else ['kameez', 'shirt', 'thobe', 'hood', 'kameez', 'shirt', 'thobe', 'boy']
        for j in range(N):
            px = (j - (N - 1) / 2) * W; who = order[int(g.integers(len(order)))]
            if r == 1 and j in (7, 8, 9): who = ('thobe', 'hood', 'kameez')[j - 7]
            elif who in ('girl', 'boy') and abs(j - 8) < 2: who = 'scarf' if fem else 'shirt'
            st['rows'].append(mat(px, y)); one(who, px, y, int(g.integers(99)) if not (r == 1 and j in (7, 8, 9)) else (0, 7, 3)[j - 7])
    st['G'] = hl.Grass(bpy, cast, 2600, lambda g, i: ((lambda a, b: (a, b))(g.uniform(-7, 7), g.uniform(-6, 13)) if i % 3 == 0 else (g.uniform(-6.6, 6.6), g.choice(MEN + [7.9]) + g.uniform(.92, 1.05))), 4, lambda x, y: 0., GC, .30)
    tr = [green.mesh(green.tree(60 + i, ('treeleaf', 'vineleaf', 'treeleaf')[i % 3], 5200, True, .055), 'tree') for i in range(5)]; sp = [(px, 30 + 6 * math.sin(px * .4) + g.uniform(-2, 2), 0, g.uniform(0, 6), g.uniform(8, 13)) for px in np.arange(-44, 46, 5.2)] + [(px, 46 + g.uniform(-4, 4), 0, g.uniform(0, 6), g.uniform(11, 16)) for px in np.arange(-60, 62, 7)] + [(sx * g.uniform(12, 17), y, 0, g.uniform(0, 6), g.uniform(7, 10)) for y in np.arange(-6, 28, 6.5) for sx in (-1, 1)]; green.many(K, tr, sp, 'tree')
    # houses behind the trees
    for i in range(13): w_, h_ = g.uniform(9, 15), g.uniform(9, 17); K.box('home', (w_, 9, h_), K.mat(f'hm{i % 4}', ('#d9c3a0', '#c9a98a', '#d3cdbb', '#c6b08f')[i % 4], .9), .05, loc=((i - 6) * 13, 78 + g.uniform(-5, 5), h_ / 2)); [K.box('win', (1.2, .1, 1.6), K.mat('hwin', '#2f3a42', .2), 0, loc=((i - 6) * 13 + a, 73.3, b)) for a in np.arange(-w_ / 2 + 1.6, w_ / 2 - 1, 2.6) for b in np.arange(2, h_ - 1.4, 3.)]
    # the way home: a path under trees
    q = np.linspace(-14, 60, 120); cx = lambda y: PX + 1.6 * np.sin(y * .085); U = np.linspace(-1, 1, 14); Q, V = np.meshgrid(q, U, indexing='ij'); sand = tile(K, 'path', 'sandy_gravel', 1.6, '#e8d2ae', rough=.95); K.grid('path', cx(Q) + V * (1.35 + .12 * np.sin(Q * 1.7 + 3 * V)), Q, .010 + .012 * (1 - V ** 2), sand); st['cx'] = cx
    sp = [(cx(y) + sx * g.uniform(2.9, 4.4), y + g.uniform(-1, 1), 0, g.uniform(0, 6), g.uniform(6.5, 9.5)) for y in np.arange(5, 62, 8.4) for sx in (-1, 1)] + [(cx(y) + sx * g.uniform(11, 24), y, 0, g.uniform(0, 6), g.uniform(8, 13)) for y in np.arange(12, 90, 8.) for sx in (-1, 1)]; green.many(K, tr, sp, 'tree2'); st['G2'] = hl.Grass(bpy, cast, 1500, lambda g, i: (lambda y, s_: (cx(y) + s_ * g.uniform(1.35, 4.2), y))(g.uniform(-3, 13), 1 if i % 2 else -1), 9, lambda x, y: 0., tuple((a, b) for a, b in GC), .75)
    fw = [green.mesh([wear.tube([(0, 0, 0), (.01, 0, .16), (.012, .006, .24)], .0022, 'vinewood', 5)] + [green.leaf((.012, .006, .24), (math.cos(a), math.sin(a), .35), (0, 0, 1), .045, 'petal%d' % i, .10, 3) for a in np.linspace(0, 2 * math.pi, 7)[:-1]], 'flower') for i in range(3) if (T._t.__setitem__('petal%d' % i, K.mat('petal%d' % i, ('#e8b52e', '#f4efe4', '#d86a78')[i], .7, Subsurface_Weight=.2)) or True)]; green.many(K, fw, [(cx(y) + s_ * g.uniform(1.5, 3.4), y, 0, g.uniform(0, 6), g.uniform(.8, 1.5)) for y, s_ in ((g.uniform(-2, 16), 1 if g.random() < .5 else -1) for _ in range(150))], 'flower')
    D = st['P'] = cast.Cast(); f = lambda y: 180 - math.degrees(math.atan(float((cx(y + .5) - cx(y - .5)))))
    def walk(who, d, y, size, ph, coat, mv='walk_stroll_01'): fem = who in ('scarf', 'abaya', 'girl'); v = dict(at=(float(cx(y)) + d, y, .014), face=f(y + 1), go=True, phase=ph, size=size, smooth=1 if y < 12 else 0, coat=coat, socks=(0, 0, 0, 0.)); D.add('now-' + who, ('f_' if fem else 'm_') + mv, (), **v)
    for a in (('shirt', -.62, 4.2, 1., 4, (1.1, 1.08, 1.0)), ('boy', -.06, 4.0, .72, 12, (1.0, 1.0, .62)), ('girl', .42, 4.35, .80, 18, (1.2, .74, .82)), ('scarf', .98, 4.5, .97, 8, (.64, .86, .98)), ('kameez', -.5, 13.5, 1., 2, SOFT[0]), ('abaya', .35, 13.9, .98, 7, (1, 1, 1)), ('thobe', .1, 21., 1., 9, SOFT[3]), ('scarf', -.7, 21.4, .97, 15, SOFT[2]), ('hood', .6, 28., 1., 5, SOFT[6])): walk(*a)
    T.haze(col=(.95, .87, .70), far=170., most=.66, power=1.); T.finish(); st['cam'] = K.cam(35, 2.8); st['now'] = None; print('people', len(C.actors) + len(D.actors), flush=True); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, c = st['K'], st['cam']; aim = lambda a, b, to, to2=None, lens=35, fs=0, sharp=None, k=u: stage.aim(K, c, k, a, b, to, to2, lens, fs, sharp); home = n in ('two', 'home')
    if n == 'rows': aim((-.34, 1.85, 1.60), (.26, 1.80, 1.58), (.02, 3.85, 1.40), (.12, 3.85, 1.38), 32, 1.8, (.0, 3.7, 1.3))
    if n == 'ground': aim((-2.9, 4.50, .62), (-2.3, 4.55, .26), (2.2, 5.1, .22), (2.2, 5.15, .08), 32, 2.4, (-1.0, 4.75, .1), S_(u))
    if n == 'two': aim((PX + .9, -.6, 2.3), (PX + .6, .2, 2.0), (PX + .6, 9., 1.0), None, 32, 2.8, 5.2)
    if n == 'home': aim((PX - 1.7, 1.0, .62), (PX - 1.5, 1.7, .85), (PX + .75, 7.6, 1.15), (PX + 1.1, 9., 1.5), 30, 2.4, (PX + .3, 5.4 + 1.6 * u, 1.))
    c.data.clip_end = 3000; bpy.context.scene.view_settings.exposure = .85 if home else .45; T_ = bpy.data.node_groups['air'].nodes; T_['far'].inputs[1].default_value = 420. if home else 170.
    for a in st['C'].actors: a['o'].hide_render = bool(n == 'rows' and a['at'][1] < 3. and abs(a['at'][0]) < 2.4)  # where we stand
    if home: st['P'].set(tt + .2); st['G2'](t)
    else: st['C'].set({'rows': .1 + .25 * tt, 'ground': .8 + tt}[n]); st['G'](t)
