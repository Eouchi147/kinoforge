"""A lane of Makkah in The Road, with a small square before one house: the evening they are told where to go, doors tied shut, loaded animals that leave, the white noon with a knock at a door, and the night when armed men stand round the house. Those who leave are never shown; the armed men are nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
import mount
SHOTS = stage.shots('road', 'lane'); SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; S_ = stage.soft; DY = (7.45, 8.55)  # the door of the house on the square
LIGHT = {'evening': (dict(sun=(-.42, .90), high=.10, power=1.6, warm=(1., .50, .28), sky=(.055, .10, .24), low=(.86, .42, .22), mid=(.30, .27, .36), gain=1.0, glow=1.2), dict(col=(.46, .32, .30), far=420.), 2.8),
         'locked': (dict(sun=(.62, -.55), high=.95, power=8., warm=(1., .72, .46), sky=(.20, .38, .68), low=(.95, .70, .45), mid=(.62, .60, .58)), dict(col=(.90, .70, .50), far=260.), 1.15),
         'donkeys': (dict(sun=(.30, .95), high=.16, power=7., warm=(1., .60, .34), sky=(.16, .30, .58), low=(1., .64, .36), mid=(.60, .52, .48), gain=1.2, glow=1.6), dict(col=(.96, .68, .44), far=420.), 1.65),
         'noon': (dict(sun=(-.34, .16), high=.95, power=10.5, warm=(1., .92, .80), sky=(.22, .42, .74), low=(.90, .82, .72), mid=(.62, .68, .74), gain=1.2), dict(col=(.92, .84, .72), far=300.), .72),
         'guard': (dict(sun=(-.62, -.36), high=.66, power=.80, warm=(.46, .62, 1.), sky=(.004, .009, .028), low=(.030, .042, .072), mid=(.012, .020, .044), gain=.9, glow=0.), dict(col=(.018, .026, .050), far=140.), 1.55)}
LIGHT['door'] = LIGHT['noon']
def build(bpy, ctx):
    import town as T, wear, cast, things as I
    from kit3d import Kit
    M = stage.load('mk', 'alive_market/set.py'); nt = stage.load('nightset', 'alive_night/blender.py'); cv = stage.load('cv', 'alive_caravan/set.py'); I.mats(); K = Kit(bpy); W = T.Winds(); C = cast.Cast(); g = np.random.default_rng(12); gz = lambda x, y: float(.9 * M.ground(x, y)); st = dict(K=K, T=T, W=W, C=C, cv=cv, gz=gz, S=[], sky=None, now=None, shot={})
    X = np.concatenate([-np.geomspace(9.2, 90, 20)[::-1], np.linspace(-9, 3, 190), np.geomspace(3.2, 90, 20)]); Y = np.concatenate([-np.geomspace(6, 60, 14)[::-1], np.linspace(-5.8, 34, 520), np.geomspace(34.5, 120, 20)]); X, Y = np.meshgrid(X, Y); K.grid('street', X, Y, .9 * M.ground(X, Y), T.mat('street'))
    for n in ('house', 'house2', 'house3', 'house4'): T.mat(n)
    clear = lambda P: [p for p in P if p[3] != 'inside']; dress = lambda P, n='house': T.put(P, n)
    # right side: a row, and in it the house on the square; left side: a row that opens to a small square, and houses behind it
    for i, (a, b, h, f) in enumerate(((-8, -2.2, 5.7, 'w'), (-2.2, 4.4, 3.4, 'w'), (11.6, 17.4, 3.5, 'w'), (17.4, 23.6, 5.9, 'w'), (23.6, 30, 3.3, 'w'))): o = .22 * math.sin(i * 2.1); dress(T.house(1.75 + o, a, 8, b - .04, h, 40 + i, f)); i % 2 and dress(T.house(3.3, a + 1, 8, b - 1.2, h + 2.3, 70 + i, 'w'), 'upper')
    for i, (a, b, h, f) in enumerate(((-9, -3, 3.4, 'e'), (-3, 3.2, 5.8, 'e'), (13.0, 19, 5.7, 'e'), (19, 25, 3.4, 'e'), (25, 31, 5.8, 'e'))): o = .2 * math.sin(i * 1.7 + 1); dress(T.house(-8, a, -1.75 - o, b - .04, h, 50 + i, f))
    dress(T.house(-15, 1.5, -8.2, 8.0, 3.5, 61, 'e')); dress(T.house(-15, 8.04, -8.4, 15, 5.8, 62, 'e'))
    for i in range(22):
        a = g.uniform(0, 6.28); d = g.uniform(24, 70); x, y = d * math.cos(a), 12 + d * math.sin(a)
        if (abs(x) < 14 and -14 < y < 34) or (abs(x + 2) < 12 and y > 30): continue
        dress(T.house(x, y, x + g.uniform(5, 8), y + g.uniform(5, 8), g.choice([3.2, 3.7, 5.8]), 90 + i, '', None, True), 'far')
    st['hill'] = stage.hills(110., 900., .6)
    # the house on the square: stone and clay, a real door on its hinges, a small window above, a step
    P = clear(T.wall((1.75, 11.6), (1.75, 4.4), -.25, 4.1, 'house3', [(11.6 - DY[1], 11.6 - DY[0], -1, 2.0), (1.1, 1.5, 2.35, 2.85), (5.6, 6.0, 2.35, 2.85)], 21, .42, .05)); P += [T.box((1.98, y, 2.6), (.03, .5, .6), 'inside') for y in (10.3, 5.8)]
    for y in (10.3, 5.8): P += [wear.tube([(1.86, y + d, 2.33), (1.86, y + d, 2.87)], .016, 'palmwood', 6) for d in (-.07, .07)] + [T.box((1.74, y, 2.90), (.16, .74, .09), 'palmwood')]
    P += [T.box((5, 8, 4.0), (6.4, 7.2, .3), 'roof'), T.box((3.6, 8, 1.4), (.1, 7, 2.9), 'house3'), T.box((1.98, DY[0] - .05, 1.0), (.16, .10, 2.05), 'palmwood'), T.box((1.98, DY[1] + .05, 1.0), (.16, .10, 2.05), 'palmwood'), T.box((1.90, 8, 2.06), (.34, 1.62, .15), 'palmwood'), T.box((1.60, 8, .03), (.55, 1.5, .16), 'stones')]
    for y in np.arange(4.9, 11.4, .74): P.append(wear.tube([(2.4, y, 3.62), (1.36 + .06 * math.sin(y * 7), y, 3.60)], .055, 'pole', 9))
    T.put(P, 'home'); D = st['door'] = K.empty('door', (2.02, DY[1] - .01, .06)); w = DY[1] - DY[0] - .03; L = [T.box((0, -w / 7 * (i + .5), .97), (.05, w / 7 - .008, 1.93 - .02 * (i % 2)), 'door') for i in range(7)] + [T.box((-.045, -w / 2, z), (.045, w - .06, .11), 'door') for z in (.34, 1.0, 1.64)] + [wear.tube([(-.07 - .025 * math.sin(a), -w + .14 + .055 * math.cos(a), 1.06 - .055 + .055 * math.sin(a)) for a in np.linspace(0, 6.28, 18)[:-1]], .009, 'darkiron', 6, closed=True), T.box((-.045, -w + .14, 1.07), (.05, .06, .07), 'darkiron')]; o = T.put(L, 'leaf'); o.parent = D
    # things along the walls and in the square
    P = []; Z = lambda x, y: gz(x, y) - .01
    for i, (x, y, h) in enumerate(((1.35, 6.75, .62), (1.30, 6.15, .44), (1.38, 12.2, .7), (-1.45, 2.4, .6), (-1.40, 14.1, .72), (-7.7, 6.2, .66), (-7.6, 5.5, .5), (1.40, 1.0, .55), (-1.45, 20.4, .7), (-7.7, 11.8, .6))): P += T.jar((x, y, Z(x, y)), h, 'clay', i, i % 3)
    P += T.basket((1.32, 9.35, Z(1.3, 9.3)), .26, .30, None, 5) + [wear.sack((1.35, 13.0, .26), (.5, .62, .5), 'hessian', 3, sag=.5), wear.sack((-7.5, 7.2, .24), (.5, .62, .46), 'hessian2', 4, sag=.5)] + [wear.tube([(-7.6 + .09 * i, 9.6 + .05 * i, .06 + .07 * (i % 4)), (-7.5 + .08 * i, 10.9 + .04 * i, .06 + .07 * (i % 4))], .032, 'pole', 7) for i in range(12)] + [wear.sack((-5.6, 9.9, .22), (.95, .66, .52), 'stones', 6, sag=.05, e=.5), wear.sack((-6.4, 4.4, .18), (.62, .56, .42), 'stones', 8, sag=.05, e=.5)]
    for i in range(420): x = g.uniform(-7.6, 1.5) if g.random() < .5 else g.uniform(-1.5, 1.5); y = g.uniform(-5, 26); r = g.uniform(.007, .026); P.append(wear.sack((x, y, gz(x, y)), (r * 2, r * 2.3, r * 1.3), 'roof', i, sag=0, n=6, m=8, e=.9))
    T.put(P, 'things')
    for i, (y, c) in enumerate(((1.0, 'dye-cream'), (15.6, 'dye-madder'), (21.5, 'dye-linen'))): W.add(T.awning((-1.7, y - .9, 3.0), (1.7, y - .8, 3.25), (1.7, y + 1.0, 3.2), (-1.7, y + .9, 2.95), .42, seed=30 + i, amp=1.4), c, (5, 2))
    c = wear.rope((-8.2, 11.0, 3.3), (1.6, 12.0, 3.4), .32, 30); T.put([wear.tube(c, .009, 'rope', 6)], 'line'); [W.add(T.hanging(c[k][0] - .5, c[k][1], c[k][0] + .5, c[k][1], c[k][2] - .01, 1.2 + .2 * (k % 3), 2.2, .04, 60 + k, 1., 26, 24), 'dye-' + m, (1.4, 2)) for k, m in ((8, 'indigo'), (13, 'cream'), (19, 'rust'))]
    # a door across the lane that was tied shut: a wooden bar in two brackets, rope wound round it, a jar turned upside down
    def tied(x, y0, y1, s=-1):
        w = y1 - y0; q = [T.box((x + .03 * (i % 2), y0 + w / 7 * (i + .5), 1.0), (.05, w / 7 - .008, 1.98), 'door') for i in range(7)] + [T.box((x - .04 * s * -1, (y0 + y1) / 2, z), (.045, w - .06, .11), 'door') for z in (.36, 1.66)] + [T.box((x + .10, (y0 + y1) / 2, 1.04), (.07, w + .50, .11), 'palmwood')]
        q += [T.box((x + .10, y, 1.04 + d), (.20, .09, .05), 'palmwood') for y in (y0 - .13, y1 + .13) for d in (-.085, .085)] + [T.box((x - .02, y, 1.0), (.20, .11, 2.1), 'palmwood') for y in (y0 - .05, y1 + .05)] + [T.box((x, (y0 + y1) / 2, 2.08), (.30, w + .5, .15), 'palmwood')]
        yc = (y0 + y1) / 2 + .12
        for k in range(5): q.append(wear.tube([(x + .10 + (.058 + .004 * k) * math.cos(a), yc - .09 + .036 * k + .012 * math.sin(a * 2 + k), 1.04 + (.074 + .003 * k) * math.sin(a)) for a in np.linspace(0, 6.28, 20)[:-1]], .0125, 'rope', 7, closed=True))
        return q + [wear.tube([(x + .17, yc + .02, 1.02), (x + .19, yc + .04, .88), (x + .17, yc + .02, .72), (x + .18, yc + .05, .60)], .011, 'rope', 7), wear.tube([(x + .17, yc - .04, 1.02), (x + .20, yc - .10, .92), (x + .18, yc - .09, .78)], .011, 'rope', 7), wear.sack((x + .18, yc - .02, 1.03), (.075, .085, .08), 'rope', 3, sag=0)]
    q = clear(T.wall((-1.42, 13.5), (-1.42, 18.0), -.25, 3.3, 'house2', [(1.6, 2.7, -1, 2.0)], 33, .40, .05)); q += tied(-1.60, 15.1, 16.2); q += T.moved([p for p in T.jar((0, 0, 0), .5, 'clay', 9, 1)], (-1.12, 14.55, Z(-1.1, 14.5)), 0) + [wear.sack((-1.05, 16.75, .20), (.34, .50, .40), 'stones', 9, sag=.05, e=.5)]; old = {o.name for o in bpy.data.objects}; T.put(q, 'tied'); st['tied'] = [o for o in bpy.data.objects if o.name not in old]
    # who is there, picture by picture
    def who(n, *L):
        for a in L: st['shot'].setdefault(n, []).append(C.add(a[0], a[1], a[2], at=(a[3], a[4], 0), face=a[5], ground=gz, **a[6]))
    M1, E1 = 'man', 'elder'; TV = ('turban', 'veil')
    who('evening', (E1, 'm_walk_stroll_01', TV, -.30, 14.5, 180, dict(robe='sand', head='linen', mantle='brown', cloak=True, smooth=1)), (M1, 'm_walk_neutral', TV, .42, 15.1, 180, dict(robe='olive', head='madder', phase=8, smooth=1)), ('woman', 'f_walk_slow_01', (), -.65, 19.8, 180, dict(robe='plum', head='plum', phase=5)), ('goat', 'stand', (), 1.05, 10.3, 250, {}), ('hen', 'rest', (), -2.6, 9.0, 40, {}), ('donkey', 'stand', (), -5.6, 11.4, 120, {}))
    who('donkeys', ('donkey', 'walk', ('panniers',), .35, 9.2, 180, dict(smooth=1)), ('camel', 'walk', ('rugs', 'halter'), -.35, 13.2, 180, dict(phase=8, smooth=1)), ('donkey', 'walk', ('panniers',), .30, 17.4, 180, dict(phase=13, fur=(.74, .84, .92))), ('goat', 'walk', (), -.75, 8.6, 180, dict(phase=4, smooth=1)), ('goat2', 'walk', (), -.85, 10.0, 180, dict(phase=11)))
    who('noon', ('hen', 'rest', (), .75, 6.3, 210, dict(smooth=1)), ('hen', 'rest', (), 1.02, 5.7, 160, dict(phase=9, smooth=1)), ('goat', 'stand', (), -5.0, 11.7, 100, {}), ('goat2', 'graze', (), -6.6, 11.3, 40, dict(phase=20)))
    for i, (x, y, f, kind) in enumerate(((-.55, 6.6, 118, M1), (-1.35, 8.35, 92, E1), (-.35, 9.75, 66, M1), (.75, 5.2, 150, E1), (.55, 11.5, 28, M1), (-2.6, 6.9, 100, M1), (-3.3, 11.6, 60, E1))): who('guard', (kind, ('m_gestic_listen_neutral_01', 'm_idle_look_around_01')[kind == E1], TV, x, y, f, dict(robe=['wool', 'grey', 'brown', 'indigo', 'madder', 'olive', 'sand'][i], head=['linen', 'indigo', 'rust', 'wool', 'grey', 'cream', 'madder'][i], mantle=['brown', 'grey', 'indigo', 'brown', 'grey', 'wool', 'brown'][i], cloak=i in (0, 1, 4, 6), phase=i * 19, smooth=1)))
    q = []  # their spears lean on the wall beside the door
    for i, y in enumerate((6.95, 7.08, 9.02, 9.18, 9.31)): q += [wear.tube([(1.12 + .04 * i, y, .0), (1.62, y + .05 * (-1) ** i, 2.12 + .05 * i)], .014, 'pole', 8), T.moved([wear.grid(np.array([[(-.028, 0, 0), (0, .006, .0), (.028, 0, 0)], [(-.034, 0, .06), (0, .009, .06), (.034, 0, .06)], [(-.001, 0, .22), (0, .001, .22), (.001, 0, .22)]], float), 'darkiron')], (1.62, y + .05 * (-1) ** i, 2.10 + .05 * i), 90)[0]]
    old = {o.name for o in bpy.data.objects}; T.put(q, 'spears'); st['spears'] = [o for o in bpy.data.objects if o.name not in old]; st['fire'] = nt.Fire(bpy, T, (-1.9, 10.0, Z(-1.9, 10.0)), 60, .22, 4); st['fo'] = [o for o in bpy.data.objects if o.name.split('.')[0] in ('sticks', 'tongue', 'fire')]
    b = T.mat('inside').node_tree.nodes['Principled BSDF'].inputs; nt.lit(T, .30, 1.6); st['lit'] = [n for n in T.mat('inside').node_tree.nodes if n.type == 'MATH' and n.operation == 'MULTIPLY'][0].inputs[1]
    st['dust'] = cv.Dust(26, lambda k, t: (.4 * math.sin(k * 2.4), 9 + 1.4 * t + .33 * k, .05), col=(1., .74, .48), size=(.14, .9), life=2., dens=.32, wind=(-.2, .2), seed=3); st['doves'] = M.Doves(9, (-3.5, 9, .3), (3, 22, 9), 3.0, 1.4, .9, 5); st['cam'] = K.cam(35, 2.8); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; T, K = st['T'], st['K']; hr = lambda L, v: [setattr(o, 'hide_render', bool(v)) for o in L]
    if st['now'] != n:
        st['now'] = n; L, A, e = LIGHT[n]; st['sky'] = st['cv'].heaven(old=st['sky'], **L); T.haze(**A, most=.80); T.finish(); n == 'guard' and mount.stars(bpy, bpy.context.scene.world, k=.6, rot=mount.milky(100, 34, 24)); bpy.context.scene.view_settings.exposure = e
        on = {a['o'].name for a in st['shot'].get(n, [])}; [hr([a['o']], a['o'].name not in on) for a in st['C'].actors]; hr(st['tied'], n != 'locked'); hr(st['spears'], n != 'guard'); hr(st['fo'], n != 'guard'); st['lit'].default_value = {'evening': 1.6, 'guard': 1.2}.get(n, 0.)
    st['C'].set(tt + .6); st['W'].set(t * .9 + 1); D = st['door'].rotation_euler; D.z = 0.; loc = None; gz = st['gz']; aim = lambda a, b, to, to2=None, **k: stage.aim(K, st['cam'], u if n != 'locked' else S_(u), a, b, to, to2, **k)
    if n == 'evening': loc = aim((-.35, -1.6, 1.55), (-.20, -.5, 1.50), (.05, 12, 1.75), lens=30, fs=3.5, sharp=9.)
    if n == 'locked': loc = aim((-.20, 14.75, 1.30), (-.48, 15.05, 1.18), (-1.55, 15.78, 1.04), lens=34, fs=2.8)
    if n == 'donkeys': loc = aim((-.25, 4.9, .72), (-.15, 6.2, .80), (.05, 16, 1.25), lens=32, fs=3.2, sharp=4.6)
    if n == 'noon': loc = aim((-5.9, 4.7, 1.62), (-3.5, 6.3, 1.45), (1.9, 8.1, 1.45), lens=28, fs=5.6, sharp=6.)
    if n == 'door':
        k = max(0., math.sin((tt - .35) * 14.)) ** 6 * (0 <= tt - .35 < 1.0) * .35; D.z = math.radians((k + 26 * S_((tt - 3.0) / 1.9))); loc = aim((.10, 7.35, 1.46), (.45, 7.55, 1.38), (1.98, 7.86, 1.22), lens=34, fs=2.6, sharp=1.75)
    if n == 'guard': loc = aim((-5.5, 5.3, 1.10), (-5.0, 6.0, 1.30), (1.2, 9.0, 1.40), lens=27, fs=3.2, sharp=5.0); st['fire'](t)
    hr([o[0] for o in st['doves'].o], n != 'donkeys'); st['doves'](tt + .6); hr([getattr(o, 'o', o[0] if isinstance(o, tuple) else o) for o in getattr(st['dust'], 'o', [])], n != 'donkeys')
    if n == 'donkeys': st['dust'](tt + 3, loc)
