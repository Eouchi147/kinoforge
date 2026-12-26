"""The sand outside Makkah (The Cave, 'Some of them take a small girl for a walk into the sand'): two lines of footprints go out, one comes back, then the wind covers everything while the verse is recited. No person is ever shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'sand'); SETTINGS = {'samples': 30, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
LIGHT = {'out': dict(sun=(-.80, .52), high=.19, power=8.5, warm=(1., .62, .36)), 'back': dict(sun=(-.80, .52), high=.13, power=8., warm=(1., .56, .32)), 'wind': dict(sun=(-.72, .70), high=.17, power=7., warm=(1., .54, .32), sky=(.10, .16, .34), low=(.92, .54, .34), mid=(.52, .42, .46))}
AIR = {'out': dict(col=(1., .70, .46), far=420., most=.78), 'back': dict(col=(1., .64, .42), far=420., most=.80), 'wind': dict(col=(.90, .56, .40), far=520., most=.82)}
def path(y): return .55 * np.sin(np.asarray(y) / 4.2) + .012 * np.maximum(np.asarray(y, float), 0) ** 1.5
def dune(x, y):
    """soft waves of sand with sharp crests, higher further out"""
    import town as T; x, y = np.asarray(x, float), np.asarray(y, float); r = np.clip((np.hypot(x * .8, y - 6) - 11) / 55, 0, 1); q = (x * .35 + y + 9 * T.nz(x * .02, y * .02, 3)) / 26.; f = q - np.floor(q); a = np.where(f < .72, (f / .72) ** 1.7, .5 - .5 * np.cos(np.pi * (1 - f) / .28)); return .30 * T.nz(x * .06, y * .06, 5) + r * (9. * a * (.55 + .9 * (T.nz(x * .018 + 4, y * .012, 8) + .5)) + 2.) - 2. * r + .05 * T.nz(x * .3, y * .3, 6)
def ripples(x, y):
    import town as T; w = 2.2 * T.nz(x * .5, y * .5, 9) + .7 * T.nz(x * 1.6, y * 1.6, 10); p = (x * 2.0 + y * 6.6 + w * 2.4) ; s = p - np.floor(p); return .011 * (np.where(s < .68, s / .68, (1 - s) / .32) - .5) * (.55 + .8 * np.clip(T.nz(x * .35 + 7, y * .35, 12) + .5, 0, 1))
def steps(kind):
    """where each foot falls: (x, y, angle, length, left or right)"""
    L = []; big, small = kind == 'big', kind == 'small'
    if kind in ('big', 'small'):
        st, ln, off, gap = (.70, .285, .085, 0.) if big else (.40, .165, .055, .52)
        for i, y in enumerate(np.arange(-1.5, 17, st)): a = math.atan(float(path(y + .1) - path(y - .1)) / .2); L.append((float(path(y)) + gap + (off if i % 2 else -off) + .012 * math.sin(i * 5.1), y + .02 * math.sin(i * 3.3), -a + (.10 if i % 2 else -.10), ln, i % 2))
    else:
        for i, y in enumerate(np.arange(-1.2, 17, .74)): L.append((float(path(y)) - .75 + (.085 if i % 2 else -.085) + .02 * math.sin(i * 4.1), y, math.pi + (.10 if i % 2 else -.10), .285, i % 2))
    return L
def press(X, Y, Z, L, deep):
    for x, y, a, ln, s in L:
        m = (np.abs(X - x) < ln) & (np.abs(Y - y) < ln)
        if not m.any(): continue
        c, d = math.cos(a), math.sin(a); u = ((X[m] - x) * c + (Y[m] - y) * d) / ln; v = (-(X[m] - x) * d + (Y[m] - y) * c) / ln; u = u * (1 if s else -1)
        w = .165 + .045 * np.clip(v / .5, -1, 1) - .055 * np.exp(-((v + .08) / .16) ** 2); r = np.hypot(np.clip((u - .02 - .03 * np.exp(-((v + .05) / .2) ** 2)) / w, -9, 9), np.clip(np.abs(v) - .30, 0, 9) / .20); ins = 1 / (1 + np.exp((r - .92) * 13)); rim = np.exp(-((r - 1.22) / .20) ** 2); Z[m] += deep * (-ins * (1. + .30 * np.exp(-((v - .28) / .14) ** 2) + .22 * np.exp(-((v + .34) / .12) ** 2)) + .34 * rim)
    return Z
def build(bpy, ctx):
    M = stage.load('cv', 'alive_caravan/set.py'); hl = stage.load('hl', 'cave_hills/blender.py'); import cast, town as T; from kit3d import Kit
    bpy.context.scene.cycles.transparent_max_bounces = 60; K = Kit(bpy); g = np.random.default_rng(5); st = dict(K=K, M=M, T=T, now=None, near={})
    x = cast.Net('finesand', .92); A = f'{stage.N3}/assets/'; p = T.pos; c = x.ramp(x.noise(p(x, 1.), .7, 5), [(.3, (.50, .275, .125)), (.7, (.68, .41, .21))]); c = x.mul(c, x.ramp(x.noise(p(x, 1.), 420, 2), [(.35, (.80, .76, .72)), (.65, (1.12, 1.10, 1.08))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.noise(p(x, 1.), 260, 3), .0022, 1.), x.p.inputs['Normal']); sm = x.m
    a = np.concatenate([-np.geomspace(4.42, 900, 520)[::-1], np.linspace(-4.4, 4.4, 820), np.geomspace(4.42, 900, 520)]); b = np.concatenate([-np.geomspace(2.2, 700, 160)[::-1], np.linspace(-2.18, 15.4, 1560), 15.4 + np.geomspace(.02, 900, 520)]); X, Y = np.meshgrid(a, b); base = dune(X, Y) + ripples(X, Y) * np.clip(1.6 - np.hypot(X, Y - 6) / 20, 0, 1); o = K.grid('dunes', X, Y, base, sm); st['me'] = o.data
    for n, kinds in (('out', ('big', 'small')), ('back', ('big', 'small', 'home')), ('wind', ())):
        Z = base.copy()
        for k in kinds: Z = press(X, Y, Z, steps(k), {'big': .030, 'home': .032, 'small': .020}[k])
        st['near'][n] = np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)
    gz = lambda x_, y_: float(dune(x_, y_)); st['G'] = hl.Grass(bpy, cast, 330, lambda q, i: (lambda s: ((s * (2.0 + abs(q.normal()) * 5)), q.uniform(-.5, 26)))((-1) ** i), 12, gz); st['h'] = stage.hills(700., 3400., .55, 8); st['h'].visible_shadow = False
    def crest(k, t): q = np.random.default_rng(k + 1000 * int(t // 5)); x_, y_ = q.uniform(-60, 60), q.uniform(10, 120); return (x_, y_, gz(x_, y_) + .05)
    st['veil'] = M.Dust(110, crest, col=(.95, .66, .44), size=(1.6, 9.), dens=.24, life=4.2, wind=(5.2, 1.4), seed=5)
    def low(k, t): q = np.random.default_rng(k * 7 + int(t * 2)); x_, y_ = q.uniform(-7, 4), q.uniform(1, 14); return (x_, y_, gz(x_, y_) + .02)
    st['skim'] = M.Dust(90, low, col=(.95, .68, .46), size=(.35, 1.7), dens=.20, life=1.7, wind=(3.4, .7), seed=8); st['gz'] = gz; st['cam'] = K.cam(35, 4.); st['sky'] = M.heaven(sun=(-.8, .5), high=.3, warm=(1., .76, .5), power=9.); return st
def cam(st, n):
    g = st['gz']; P = lambda y: float(path(y))
    if n == 'out': return dict(a=(P(.2) - .55, -.9, g(0, -.9) + .72), b=(P(2) - .35, 1.3, g(0, 1.3) + .80), to=(P(6) + .25, 6.2, g(0, 6) + .02), to2=(P(9) + .2, 9.5, g(0, 9) + .25), lens=30, fs=3.2, sharp=3.2)
    if n == 'back': return dict(a=(P(3) - .75, 1.6, g(0, 1.6) + .62), b=(P(3) - .75, 1.35, g(0, 1.35) + .66), to=(P(5) - .62, 4.4, g(0, 4.4)), lens=34, fs=2.8, sharp=2.4)
    return dict(a=(-1.4, 0.2, g(-1.4, .2) + 1.0), b=(-.4, 1.4, g(-.4, 1.4) + 1.5), to=(-6., 40., g(-6, 40) + 1.2), to2=(-4., 40., g(-6, 40) + 3.4), lens=30, fs=5.6, sharp=9.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['M'].heaven(old=st['sky'], **LIGHT[n]); T.haze(**AIR[n], power=.95); T.finish(); bpy.context.scene.view_settings.exposure = {'out': .3, 'back': .3, 'wind': .45}[n]; st['me'].vertices.foreach_set('co', st['near'][n]); st['me'].update()
    if n == 'wind': st['sky'] = st['M'].heaven(old=st['sky'], **{**LIGHT[n], 'high': .34 - .15 * u, 'power': 8. - 2.5 * u}); bpy.context.scene.view_settings.exposure = .35 + .3 * u
    loc = stage.aim(st['K'], st['cam'], S_(u) if n == 'wind' else u, **cam(st, n)); st['cam'].data.clip_end = 6000; st['G'](t * 1.8); st['veil'](tt + 9 + (30 if n == 'wind' else 0), loc); st['skim'](tt + 5, loc)
