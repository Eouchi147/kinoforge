"""Roofs of a town of today, tonight (The Night of Decree, 'one night that is better than a thousand months'): the sun goes down and the stars turn until dawn; windows go out one after the other; one window stays awake; a tea glass, cushions and washing on a roof. Nobody is shown and no light stands for anyone."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('decree', 'homes'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .9, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; num = lambda a, b, k: a + (b - a) * k
MOON = dict(sun=(-.62, -.50), high=.66, warm=(.50, .66, 1.), power=.35, sky=(.008, .016, .046), low=(.10, .062, .050), mid=(.030, .034, .062), glow=0.); SET = dict(sun=(.55, .84), high=.05, warm=(1., .50, .24), power=3.2, sky=(.06, .12, .30), low=(1., .46, .22), mid=(.52, .32, .36), glow=1.1); DAWN = dict(sun=(-.45, .90), high=.03, warm=(1., .56, .36), power=.5, sky=(.045, .095, .22), low=(.80, .42, .28), mid=(.28, .22, .32), glow=.3)
def blend(a, b, k): return {q: (mix(a[q], b[q], k) if isinstance(a[q], tuple) else num(a[q], b[q], k)) for q in a}
Z = 10.0  # the roof we stand on
def build(bpy, ctx):
    import cast, town as T, wear, things as I; from kit3d import Kit, prop, tile; import citynow
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); bpy.context.scene.cycles.transparent_max_bounces = 24; K = Kit(bpy); I.mats(); W = T.Winds(); C = citynow.City(bpy, K, T, 4); st = dict(K=K, T=T, W=W, C=C, cv=cv, ns=ns, now=None)
    # our roof: tiles, a low wall round it, a rug with cushions, a tray with tea and dates, washing, plants
    fl = tile(K, 'rooftile', 'floor_tiles_06' if os.path.isdir(f'{stage.N3}/assets/floor_tiles_06') else 'white_plaster_02', 1.6, '#a88f74', .85); wl = tile(K, 'parapet', 'white_plaster_02', 2.4, '#c9b294', .9, .8); K.box('ourroof', (11, 9, .3), fl, 0, loc=(0, 0, Z - .15)); K.box('ourhouse', (11, 9, Z - .3), wl, 0, loc=(0, 0, (Z - .3) / 2))
    for q in ((0, 4.4, 11, .2), (-5.4, 0, .2, 9), (5.4, 0, .2, 9)): K.box('par', (q[2], q[3], .95), wl, .02, loc=(q[0], q[1], Z + .47)); K.box('cop', (q[2] + .1, q[3] + .1, .06), wl, .015, loc=(q[0], q[1], Z + .97))
    import flat; f = type('F', (), {})(); f.K, f.T, f.wear, f._tile, f.g = K, T, wear, tile, np.random.default_rng(3); flat.Flat.rug(f, -1.6, 2.75, Z, 2.3, 1.5, '#7a2f24', .10); T.put([wear.sack((-2.5, 3.45, Z + .22), (.62, .24, .44), 'dye-madder', 3, sag=.1, e=.5), wear.sack((-1.5, 3.60, Z + .22), (.62, .24, .44), 'dye-indigo', 5, sag=.1, e=.5), wear.sack((-.55, 3.70, Z + .21), (.60, .24, .42), 'dye-saffron', 7, sag=.1, e=.5)], 'cushions')
    p = prop(K, 'potted_plant_01'); q = prop(K, 'periwinkle_plant')
    for m, x, y, h in ((p, 3.0, 3.75, 1.0), (q, 2.1, 3.9, .55), (p, 4.6, 3.2, 1.15), (q, -4.7, 3.7, .6), (q, 3.8, 4.42 - .02, .5)):
        if m: o = K.add('plant', m, loc=(x, y, Z if y < 4.3 else Z + 1.0), rot=(0, 0, x)); o.scale = (h / max(m['size']),) * 3
    c = wear.rope((-5.3, 1.2, Z + 2.35), (5.3, 3.4, Z + 2.30), .22, 40); T.put([wear.tube(c, .006, 'rope', 6), wear.tube([(-5.3, 1.2, Z), (-5.3, 1.2, Z + 2.4)], .03, 'pole', 8), wear.tube([(5.3, 3.4, Z), (5.3, 3.4, Z + 2.35)], .03, 'pole', 8)], 'line')
    for k, (i, m, w, h) in enumerate(((25, 'cream', 1.0, 1.3), (30, 'teal', .7, .9), (34, 'linen', .9, 1.5))): W.add(T.hanging(c[i][0] - w / 2, c[i][1] - .1, c[i][0] + w / 2, c[i][1] + .1, c[i][2] - .01, h, 2.4, .04, 60 + k, 1., 30, 26), 'dye-' + m, (1.4, 2))
    I_ = [I.bowl((-1.55, 2.55, Z + .020), .14, .05, 'turned', 3)] if hasattr(I, 'bowl') else []; T.put(sum(I_, []) + I.dates((-1.55, 2.55, Z + .05), 9, .09, 4) if False else sum(I_, []), 'tray'); st['lamp'] = K.point((1.6, 4.17, Z + 1.24), 7., '#ffb060', .04); tin = K.mat('tin', '#8a6a35', .4, .9); am = K.mat('amber', '#ff9d2e', .25, emit=.75)
    # a row of lanterns on the wall, never one alone (the words here are about God)
    for i, x0 in enumerate((1.6, -3.7, -2.0, -.35, .72, 1.17, 2.40, 4.1)):
        L0 = (x0, 4.35, Z + 1.235); K.lathe('glass', [(.055, -.19), (.085, -.17), (.125, .02), (.085, .13), (.05, .145)], am, 6, loc=L0); K.lathe('tins', [(0, -.235), (.075, -.225), (.09, -.175), (.06, -.17)], tin, 6, loc=L0); K.lathe('tins', [(.09, .125), (.10, .145), (.045, .235), (.015, .26), (0, .265)], tin, 6, loc=L0); T.put([wear.tube([(L0[0] + r * math.cos(a), L0[1] + r * math.sin(a), L0[2] + z) for r, z in ((.057, -.19), (.088, -.17), (.129, .02), (.088, .13))], .0065, 'brass', 5) for a in np.linspace(0, 2 * math.pi, 7)[:-1]], 'ribs')
        if i: K.point((x0, 4.17, Z + 1.24), 5., '#ffb060', .04)
    st['hl'] = stage.hills(420., 2600., 1.0, 6); st['hl'].location = (0, 60, -8); st['hl'].scale = (1, 1, .42); C.awake(); H = [r for r in C.near[:60] if r[1] > 14 and abs(r[0]) < 16]; st['one'] = max(H, key=lambda r: r[4] * 2 - abs(r[0] - 4) * .3 - r[1] * .1); st['cam'] = K.cam(32, 4.); st['sky'] = cv.heaven(**{k: v for k, v in MOON.items()}); st['dv'] = mk.Doves(14, (-30, 40, 16), (34, 62, 24), 9., 4., 1.4, 6); return st
def light(st, bpy, L, stars, turn, expo, air, k=1.):
    st['sky'] = st['cv'].heaven(old=st['sky'], **L); w = st['sky']['w']
    if stars > .03: st['ns'].night(bpy, w); mount.stars(bpy, w, k=stars).inputs['Rotation'].default_value = mount.milky(70, 34, 30, turn)
    st['T'].haze(col=air, far=460., most=.80, power=1.); st['T'].finish(); bpy.context.scene.view_settings.exposure = expo
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, C = st['K'], st['C']; new = st['now'] != n; st['now'] = n; aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w); day = 0.
    if n == 'dusk':  # from sunset to dawn in one picture
        a = S_((u - .02) / .30); d = S_((u - .74) / .26); L = blend(blend(SET, MOON, a), DAWN, d); L['sun'] = SET['sun'] if a < .5 else MOON['sun'] if d < .5 else DAWN['sun']; L['power'] = SET['power'] * max(0, 1 - a * 2.4) + .30 * min(1, a * 1.5) * (1 - d) + .5 * d; k = a * (1 - d); light(st, bpy, L, .75 * k, 60 * u, 1.05 + .55 * k, blend(blend(dict(c=(.62, .36, .30)), dict(c=(.040, .034, .046)), a), dict(c=(.30, .22, .25)), d)['c']); C.set(.10 + .52 * S_((u - .06) / .22) - .50 * S_((u - .36) / .22) + .34 * S_((u - .80) / .16), S_((u - .10) / .10) * (1 - .6 * d), S_((u - .10) / .10))
        loc = aim((-1.2, -3.6, Z + 1.75), (.2, -3.3, Z + 2.0), (4, 60, Z + 9.), lens=26, fs=0); day = 1. if a < .4 or d > .6 else 0.
    else:
        V = {'night': (.42, .8, 0, 1.55, 1.), 'roofs': (.30, .8, 46, 1.6, 1.), 'above': (.34, .6, 0, 1.6, 1.), 'verse': (.16, .85, 24, 1.65, .8), 'stars': (.10, 1., 12, 1.75, .6), 'calm': (.12, .9, 14, 1.7, .7), 'one': (0., .6, 10, 1.7, .55)}
        if n == 'dawn': d = S_(u * 1.05); light(st, bpy, blend(MOON, DAWN, d), .7 * (1 - d), 60 + 12 * u, 1.65 - .35 * d, mix((.040, .034, .046), (.34, .24, .26), d)); C.set(.05 + .40 * S_((u - .15) / .7), 1 - .7 * d, 1.)
        else:
            lit, k, turn, e, s = V[n]
            if new: [setattr(o, 'hide_render', n in ('stars', 'calm')) for o in bpy.data.objects if o.name.startswith(('cushions', 'tray', 'rug'))]  # no seats under his words
            if new or n == 'verse': light(st, bpy, MOON, k, turn + 9 * u * (n == 'verse'), e, (.040, .034, .046))
            C.set(lit - .10 * u if n == 'verse' else lit, s, 1.)
        if n != 'one': C.awake()
        if n == 'night': loc = aim((.6, .4, Z + 1.55), (.1, 1.6, Z + 1.62), (9, 60, Z + 4.), lens=30, fs=2.8, sharp=30.)
        if n == 'roofs': loc = aim((-34, -18, Z + 17), (-24, -14, Z + 15.), (22, 66, 6.), lens=34)
        if n == 'above': loc = aim((-8, 34, 70), (-2, 38, 62), (4, 46, 0.), lens=34)
        if n == 'verse': loc = aim((1.0, -2.6, Z + 1.5), (.6, -2.0, Z + 1.55), (6, 60, Z + 26.), lens=26)
        if n == 'stars': loc = aim((-2.6, .6, Z + .62), (-2.3, .9, Z + .72), (2.4, 10, Z + 3.0), lens=26, fs=2.8, sharp=2.8)
        if n == 'calm': loc = aim((2.8, 1.6, Z + 1.30), (2.5, 1.9, Z + 1.32), (1.0, 7.5, Z + 1.3), lens=36, fs=2.4, sharp=3.0)
        if n == 'one': r = st['one']; m = round(r[2] / 2.6); f = int(r[4] / 3.1 + .1) - 1; p = C.face(r, m // 2, f); C.awake(r, m // 2, f); a = r[5]; at = lambda x, y, z: (p[0] + x * math.cos(a) + y * math.sin(a), p[1] + x * math.sin(a) - y * math.cos(a), p[2] + z); loc = aim(at(-5.5, 15., 1.2), at(-3.6, 9.6, .7), at(.6, 0, .1), at(.3, 0, 0), k=S_(u), lens=34, fs=4., sharp=p)
        if n == 'dawn': loc = aim((-.4, -1.0, Z + 1.60), (-.9, 1.4, Z + 1.95), (-2, 60, Z + 6.), lens=30, fs=0); day = 1. if u > .55 else 0.
    st['cam'].data.clip_end = 6000; st['W'].set(t + 2); st['dv'](tt + (0 if n == 'dusk' else -5.2)); [setattr(o[0], 'hide_render', day < .5) for o in st['dv'].o]
