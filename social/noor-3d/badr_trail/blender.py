"""The way from Madinah to the wells (The Wells of Badr, 'Three to a camel'): camels ready by the last palms, two horses and seventy camels on the plain, tracks and hooves, long shadows, a resting place at night, the road back.
Those who travel are Companions: nobody is shown, only animals, what they carry, and tracks in the sand; no empty saddle stands for anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('badr', 'trail'); SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
MORN = dict(sun=(.92, .30), high=.24, power=8.5, warm=(1., .68, .42)); LATE = dict(sun=(-.90, .36), high=.17, power=8.5, warm=(1., .60, .32)); EVE = dict(sun=(.93, .30), high=.075, power=7.5, warm=(1., .52, .24), sky=(.10, .18, .40), low=(1., .56, .28), mid=(.56, .42, .44)); DAWN = dict(sun=(-.78, -.30), high=.26, power=6., warm=(1., .56, .34), sky=(.085, .17, .40), low=(1., .62, .40), mid=(.54, .48, .54), glow=1.2)
NIGHT = dict(sun=(-.60, -.45), high=.55, power=.42, warm=(.52, .68, 1.), sky=(.006, .012, .034), low=(.020, .026, .046), mid=(.012, .019, .04), gain=1., glow=0.)
A1 = dict(col=(.95, .72, .48), far=620., most=.80); A2 = dict(col=(1., .60, .34), far=380., most=.82); AN = dict(col=(.05, .07, .12), far=420., most=.62)
LIGHT = {'ready': (MORN, A1, .30, .95), 'start': (MORN, A1, .30, .95), 'tracks': (LATE, A2, .35, .95), 'feet': (LATE, A2, .20, .95), 'saddle': (MORN, A1, .30, .95), 'neck': (EVE, A2, .35, .95), 'fork': (dict(MORN, sun=(-.55, -.60), high=.50, power=9.), dict(A1, far=900.), .20, .95), 'fire': (NIGHT, AN, 1.45, .30), 'fire2': (NIGHT, AN, 1.45, .30), 'back': (DAWN, dict(A1, col=(.92, .64, .50)), .60, .85), 'last': (dict(EVE, sun=(.35, -.93), high=.13), A2, .40, .95), 'back2': (DAWN, dict(A1, col=(.92, .64, .50)), .60, .85), 'neck2': (dict(EVE, high=.05, power=6.), A2, .50, .95)}
GROVE, REST, FORK = 470., (-70., 170.), -40.  # the palms of the town, the resting place, where the path parts
def build(bpy, ctx):
    M = stage.load('cv', 'alive_caravan/set.py'); sd = stage.load('sd', 'cave_sand/blender.py'); aw = stage.load('wells', 'alive_wells/blender.py'); ns = stage.load('nightset', 'alive_night/blender.py'); import cast, town as T, wear, things as I; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 64; I.mats(); K = Kit(bpy); C = cast.Cast(); g = np.random.default_rng(9); M.FILES = (0.,); G = M.ground; w = lambda y: float(M.way(y)); aw.ground = G; M.land(K); M.scatter(K, 3400); st = dict(K=K, C=C, M=M, T=T, G=G, w=w, ns=ns, now=None, sky=None, S=[], sets={}); hl = stage.hills(420., 3400., .75, 11); hl.location = (0, 170, -4); hl.visible_shadow = False
    cm = C.file('camel'); v = st['v'] = float(cm['i_walk'][0] / cm['i_walk'][1]); fur = [(1, 1, 1), (.78, .64, .54), (1.22, 1.16, 1.06), (.52, .42, .36), (.95, .80, .66)]; LO = [('halter', 'sacks'), ('halter', 'rugs'), ('halter', 'sacks'), ('halter', 'jars')]
    walk = lambda d, y0, v=v: (lambda t: (w(y0 + v * t) + d, y0 + v * t, 180 - math.degrees(math.atan(float(M.slope(y0 + v * t))))))
    def add(name, *a, **k): o = C.add(*a, ground=G, **k); st['sets'].setdefault(name, []).append(o); return o
    for i in range(70):  # seventy camels, in a loose line two or three wide
        r, c = divmod(i, 3); y = 62 - r * 4.3 + g.normal() * .8; d = (c - 1) * 3.1 + g.normal() * .6; add('way', 'camel', 'walk', LO[i % 4], phase=int(g.integers(12)) * 7, path=walk(d, y), fur=fur[i % 5], smooth=1 if y > 40 else 0)
    for d, y, p, f in ((-1.1, 69.5, 0, (1., .92, .86)), (1.5, 71.2, 11, (.46, .38, .34))): add('way', 'horse2', 'walk', (), phase=p, path=walk(d, y, 1.55), fur=f, smooth=1)
    for i in range(15): y = 196 + i * 5.2 + g.normal() * .5; add('ridge', 'camel', 'walk', LO[(i * 3 + 1) % 4], phase=i * 13 % 90, path=walk(39 + g.normal() * .4, y), fur=fur[(i * 2) % 5], smooth=0)
    # by the last palms, ready to go; and tired, in the evening
    for i, (d, y, f, mv) in enumerate(((-4.2, -13., 118, 'stand'), (-1.0, -10.4, 150, 'stand'), (2.8, -12.0, 205, 'low'), (6.2, -7.0, 235, 'stand'), (-7.2, -5.6, 95, 'low'), (.6, -4.8, 170, 'low'), (9.0, -14., 240, 'low'))): add('grove', 'camel', mv, LO[i % 4] if mv == 'stand' else ('halter',), at=(w(GROVE + y) + d, GROVE + y, 0), face=f, phase=i * 31, fur=fur[i % 5], smooth=1)
    for i, (d, y, f) in enumerate(((-3.0, -16.8, 60), (4.9, -15.6, 285))): add('grove', 'horse2', 'stand', (), at=(w(GROVE + y) + d, GROVE + y, 0), face=f, phase=i * 40, fur=((1., .92, .86), (.46, .38, .34))[i], smooth=1)
    st['S'].append(aw.Palms(K, [(w(GROVE + y) + d, GROVE + y, h, n) for d, y, h, n in ((-6.6, -8.5, 7.2, 1), (4.6, -5.2, 8.0, 1), (-2.4, 1.5, 6.6, 0), (9.4, -2.5, 7.6, 0), (-10.5, .5, 8.2, 0))] + [(w(GROVE) + g.normal() * 42 + (-1) ** i * 6, GROVE + 8 + abs(g.normal()) * 38, 6 + 2.6 * g.random(), 0) for i in range(150)])); P = []
    for i in range(16): x, y = w(GROVE) + (-1) ** i * g.uniform(12, 60), GROVE + g.uniform(16, 62); P += T.moved([p for p in T.house(-3.6, -3.1, 3.6, 3.1, g.choice([3.3, 3.8, 5.9]), 70 + i, 's', None, False)], (x, y, G(x, y) - .1), g.uniform(-14, 14))
    T.put(P, 'homes'); x, y = w(GROVE - 15) + .6, GROVE - 15.; T.put(I.satchel((x - 1.0, y - 1.1, G(x - 1, y - 1.1) + .01), 20, 1., .9) + I.waterskin((x - .2, y - 1.4, G(x, y - 1.4) + .01), 40, 1.) + I.folded((x + .7, y - 1.0, G(x + .7, y - 1.) + .01), .6, .46, 3, 'dye-madder', 10, 4, .034), 'ready')
    # the resting place: camels round a fire, their loads, two water skins on sticks
    x0, y0 = w(REST[1]) + REST[0], REST[1]; st['rest'] = (x0, y0, G(x0, y0)); st['fire'] = ns.Fire(bpy, T, st['rest'], 95, .27, 3); st['fires'] = [ns.Fire(bpy, T, (x0 + a, y0 + b, G(x0 + a, y0 + b)), 70, .24, i) for i, (a, b) in enumerate(((-13, 15), (11, 19), (-3, 32), (21, 33), (-3.4, 9.5), (4.6, 13.)))]; st['smoke'] = [T.smoke(None, (x0, y0, st['rest'][2] + .3), 6., .5, .22, (.55, .34, .20), 1)]
    for i in range(26):
        a = 1.0 + i * 2.4; r = 4.4 + i * 1.05; x, y = x0 + r * math.cos(a), y0 + 3 + abs(r * math.sin(a)) if i > 3 else y0 + r * math.sin(a); f = g.uniform(0, 360)
        if i < 4: x, y, f = [(x0 - 3.3, y0 + 2.2, 300), (x0 + 3.1, y0 + 3.0, 40), (x0 + .4, y0 + 5.6, 95), (x0 - 6.8, y0 + 5.8, 260)][i]
        add('rest', 'camel', 'low' if i % 5 != 3 else 'stand', ('halter', 'ride') if i % 3 == 1 else ('halter',), at=(x, y, 0), face=f, phase=i * 17, fur=fur[i % 5], smooth=1 if i < 4 else 0)
        if i < 9: aw.goods(K, T, g, (x + 1.9, y - 1.3), g.uniform(0, 360), [3, 0, 7, 4, 1, 9, 6, 3, 0][i]) if i not in (0,) else None
    # tracks: a fine piece of ground where one camel has passed with two who walked beside it; and two lines that go back to the town
    def pads(X, Y, Z, x, y0, y1, seed):  # the round soft foot of a camel
        r = np.random.default_rng(seed); y = y0; i = 0
        while y < y1:
            for a, b in ((x + (.19 if i % 2 else -.19) + r.normal() * .02, y),): q = np.hypot((X - a) / .098, (Y - b) / .112); cl = np.exp(-(((X - a) / .012) ** 2)) * (Y > b + .02); Z += .024 * (-1 / (1 + np.exp((q - .95) * 11)) + .30 * np.exp(-((q - 1.25) / .20) ** 2)) + .010 * cl * (q < .95)
            y += .74; i += 1
        return Z
    def patch(name, d, y0, y1, prints, camels, half=1.7):
        xx = np.linspace(-half, half, int(half * 2 * 130)); yy = np.linspace(y0, y1, int((y1 - y0) * 130)); X, Y = np.meshgrid(xx + w((y0 + y1) / 2) + d, yy); Z = np.zeros_like(X); r = np.random.default_rng(5); L = []
        for x, side in prints:
            y = y0 + r.random() * .5; i = 0
            while y < y1: L.append((w((y0 + y1) / 2) + d + x + (.075 if i % 2 else -.075) + r.normal() * .012, y, math.pi / 2 + r.normal() * .07, .275, i % 2)); y += .70 + r.normal() * .03; i += 1
        Z = sd.press(X, Y, Z, L, .020); [pads(X, Y, Z, w((y0 + y1) / 2) + d + x, y0, y1, 3) for x in camels]; e = np.clip(np.minimum((half - np.abs(X - w((y0 + y1) / 2) - d)) / .35, np.minimum(Y - y0, y1 - Y) / .5), 0, 1); Z += M._g(X, Y) - .05 * M.trail(X, Y) + .022 * e - .012 + .010 * T.nz(X * 3.1, Y * 3.1, 5) * e; o = K.grid(name, X, Y, Z, M.sand()); a = o.data.attributes.new('trail', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(X.size, .55, np.float32)); return o
    patch('tracks', 5.6, 96., 106., (((-.78), 0), (.80, 1)), (0.,)); patch('homeward', -.4, GROVE - 62, GROVE - 50, ((-.34, 0), (.36, 1)), (), 1.4); add('tracks', 'camel', 'walk', ('halter', 'sacks'), phase=20, path=walk(5.6 - (w(101) - w(101)), 103.6), fur=(1, 1, 1), smooth=1)
    hg = stage.load('hills_', 'cave_hills/blender.py'); st['gr'] = [hg.Grass(bpy, cast, 420, lambda q, i: (lambda y: (w(y) + (-1) ** i * (2.6 + abs(q.normal()) * 6), y))(q.uniform(GROVE - 74, GROVE - 2)), 3, G), hg.Grass(bpy, cast, 420, lambda q, i: (lambda y: (w(y) + (-1) ** i * (6.8 + abs(q.normal()) * 6), y))(q.uniform(40, 112)), 5, G)]
    r = np.random.default_rng(2); near = [a for a in st['sets']['way'] if a['path'](0)[1] > 34]; Pk = [(near[int(r.integers(len(near)))], r.uniform(-.3, .3), r.uniform(-.8, .9)) for _ in range(300)]; st['dust'] = M.Dust(150, lambda k, t: (lambda a, dx, dy, p: (p[0] + dx, p[1] + dy, G(p[0], p[1])))(*Pk[k % 300], Pk[k % 300][0]['path'](t)), size=(.3, 2.6), dens=.42, life=2.8, seed=1); st['cam'] = K.cam(35, 4.); return st
SHOW = {'ready': ('grove',), 'start': ('way',), 'tracks': ('tracks',), 'feet': ('way',), 'saddle': ('way',), 'neck': ('ridge',), 'fork': ('way',), 'fire': ('rest',), 'fire2': ('rest',), 'back': ('grove',), 'last': ('grove',), 'back2': ('grove',), 'neck2': ('ridge',)}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; M, T, G, w, v = st['M'], st['T'], st['G'], st['w'], st['v']; night = n in ('fire', 'fire2')
    if st['now'] != n:
        st['now'] = n; L, A, e, p = LIGHT[n]; st['sky'] = M.heaven(old=st['sky'], **L); night and st['ns'].night(bpy, st['sky']['w']); T.haze(**A, power=p); T.finish(); bpy.context.scene.view_settings.exposure = e; [setattr(o, 'hide_render', n not in ('start', 'feet', 'saddle')) for o in st['dust'].o]
        for k, S in st['sets'].items(): [setattr(a['o'], 'hide_render', k not in SHOW[n]) for a in S]
    aim = lambda a, b, to, to2=None, k=u, **m: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **m); st['cam'].data.clip_end = 6000; z = lambda d, y: (w(y) + d, y, G(w(y) + d, y)); at = lambda d, y, h: (lambda p: (p[0], p[1], p[2] + h))(z(d, y)); k = tt; Y = GROVE
    if n == 'ready': loc = aim(at(-3.4, Y - 21.6, 1.25), at(-1.6, Y - 21.2, 1.35), at(.6, Y - 9, 1.55), lens=32, fs=4., sharp=9.)
    if n == 'start': loc = aim(at(-12.5, 88, 1.9), at(-11.5, 90, 2.4), at(1.5, 62, 1.4), at(1.0, 58, 1.4), lens=36, fs=5.6, sharp=24.)
    if n == 'tracks': loc = aim(at(5.9, 96.7, 1.05), at(5.8, 98.4, 1.05), at(5.6, 100.6, .10), at(5.6, 102.6, .20), lens=32, fs=3.2, sharp=2.2)
    if n == 'feet': y = 66 + v * tt; loc = aim(at(-8.2, y - 1.0, .42), at(-8.2, y - .2, .40), at(-3., y + 1.2, .66), k=0 if False else u, lens=42, fs=3.2, sharp=5.0); k = tt + 5
    if n == 'saddle': y = 66.5 + v * tt; loc = aim(at(-7.0, y + 2.4, 1.75), at(-6.6, y + 2.8, 1.85), at(-3., y + 1.0, 1.95), lens=52, fs=2.8, sharp=4.2); k = tt + 5
    if n == 'neck': loc = aim(at(4., 236, 1.6), at(4., 241, 2.0), at(39, 254, 7.2), lens=42, fs=5.6, sharp=36.)
    if n == 'neck2': loc = aim(at(15., 212, 1.5), at(15., 215, 1.6), at(39, 234, 5.4), lens=58, fs=5.6, sharp=30.); k = tt + 9
    if n == 'fork': loc = aim(at(-15., 101, 2.6), at(-14., 104, 2.8), at(1., 66, .8), lens=38, fs=8., sharp=30.); k = tt + 3
    if night: x, y, h = st['rest']; loc = aim((x - .9, y - 4.6, h + .80), (x - .5, y - 4.0, h + .85), (x + .1, y + 2.5, h + .72), lens=30, fs=3.2, sharp=4.4) if n == 'fire' else aim((x + 7.5, y - 9.5, h + 2.4), (x + 6.2, y - 9.8, h + 2.6), (x - 1.5, y + 9, h + 1.0), lens=30, fs=5.6, sharp=14.)
    if n == 'back': loc = aim(at(-.35, Y - 63.0, 1.05), at(-.35, Y - 60.6, 1.12), at(-.3, Y - 50, .55), at(0, Y - 30, 1.5), lens=30, fs=4.5, sharp=4., sharp2=30.)
    if n == 'back2': loc = aim(at(-2.6, Y - 57.4, .50), at(-2.3, Y - 57.0, .50), at(.2, Y - 52.6, .10), lens=40, fs=3.2, sharp=3.6)
    if n == 'last': loc = aim(at(9.5, Y - 21.0, 1.10), at(8.2, Y - 21.6, 1.2), at(-1.2, Y - 11, 1.35), lens=36, fs=4.5, sharp=11.)
    st['C'].set(k); [f(t, loc) for f in st['S']]; [g(t) for g in st['gr']]; st['dust'](k + 6, loc) if n in ('start', 'feet', 'saddle') else None
    if night: st['fire'](t); [f(t, loc) for f in st['fires']]; [f(t + 4, loc) for f, _ in st['smoke']]
    if st.get('nr') != n: st['nr'] = n; [setattr(m, 'show_render', math.dist(a['o'].location[:2], loc[:2]) < 6.5) for a in st['C'].actors for m in a['o'].modifiers]
