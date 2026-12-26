"""The great caravan (The Wells of Badr, 'A thousand camels'): five pictures cut to the narrator's words, after a map. Nobody in it has a name; faces are covered or turned away."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SHOTS = [dict(name=n, dur=d) for n, d in (('above', 3.25), ('feet', 1.25), ('goods', 2.75), ('face', 1.5), ('guards', 4.0))]
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
S_ = lambda u: u * u * (3 - 2 * u)
AIR = dict(col=(.92, .66, .42), far=1000., most=.80, power=1.)
LIGHT = {'above': dict(sun=(.97, .10), high=.26, power=9., exp=.35), 'feet': dict(sun=(.80, .55), high=.24, power=9., exp=.55), 'goods': dict(sun=(-.62, .62), high=.34, power=8.5, exp=.35), 'face': dict(sun=(.55, .80), high=.28, power=9., exp=.55), 'guards': dict(sun=(.975, .22), high=.135, power=9., warm=(1., .60, .30), exp=.25, air=dict(col=(1., .60, .32), far=260., most=.72))}
GUARDS = [(35.5, 209, 180, 1, 0), (37.0, 213.5, 176, 0, 0), (36.4, 217.5, 184, 1, 0), (38.0, 222, 180, 1, 1), (36.6, 227.2, 181, 0, 1), (37.4, 232, 180, 1, 1), (38.2, 237, 178, 1, 1), (37.0, 242, 181, 0, 1)]
def build(bpy, ctx):
    import set as M, town as T
    bpy.context.scene.cycles.transparent_max_bounces = 64; q = M.Caravan(near=((38, 76), (205, 236))); q.guards(GUARDS); g = M.R(3); cars = q.cars
    def pick(kind, j, lo): return min((c for c in cars if c[2] == j and c[1] > lo and kind in c[0]['q']['me'].materials), key=lambda c: c[1])
    near = [c for c in cars if 36 < c[1] < 80 and c[2] in (0, 1, 2)]; far = [c for c in cars if 195 < c[1] < 250]; wide = [c for c in cars if -40 < c[1] < 260]
    def feet(L, seed): r = M.R(seed); P = [(L[int(r.integers(len(L)))][0], r.uniform(-.28, .28), r.uniform(-.7, .9)) for _ in range(300)]; return lambda k, t: (lambda a, dx, dy, p: (p[0] + dx, p[1] + dy, M.ground(p[0], p[1])))(*P[k % 300], P[k % 300][0]['path'](t))
    st = dict(q=q, M=M, T=T, now=None, cam=q.K.cam(35, 4.)); st['dust'] = {'feet': M.Dust(110, feet([c for c in near if c[2] == 1 and c[1] < 62], 1), size=(.10, .8), dens=.8, life=1.6, seed=1), 'goods': M.Dust(70, feet(near, 2), size=(.2, 1.5), dens=.45, life=2.4, seed=2), 'above': M.Dust(90, feet(wide, 3), size=(1.0, 7.), dens=.30, life=5., seed=3), 'guards': M.Dust(130, feet(far, 4), size=(.5, 3.6), dens=.42, life=3.4, seed=4)}; st['dust']['face'] = st['dust']['goods']; T.haze(**AIR); T.finish(); return st
def cam(st, name, t, d):
    u = t / d; e = S_(u); mix = lambda a, b, k=u: tuple(p + (q - p) * k for p, q in zip(a, b)); M = st['M']; v = st['q'].v; w = lambda y: float(M.way(y)); g = lambda x, y: M.ground(x, y)
    if name == 'above': k = S_(min(1, max(0, (u - .10) / .95))); y = 26 + v * t; return mix((w(y) + 2.0, y, 27), (w(y) - 15., y - 26, 30), k), mix((w(y) + 2.0, y + 1.5, 0), (w(130) + 4, 130, 2), k ** 1.15), 35, 11, 30
    if name == 'feet': y = 49.3 + v * t * .55; x = w(y) - 6.5 - 2.7; return (x, y, g(x, y) + .30), (x + 3.4, y + 1.0, g(x, y) + .52), 38, 2.2, 2.6
    if name == 'goods': y = 52.6 + v * t + 4.2 * u; x = w(y) - 6.5 - 5.0; return (x, y + .4, g(x, y) + 2.05), (x + 4.7, y + 1.7 - .6 * u, g(x, y) + 1.62), 36, 3.2, 4.8
    if name == 'face': y = 73.0 + v * t; x = w(y) - 6.5; return (x - 1.75 + .25 * u, y + 2.85, g(x, y) + 1.98), (x + .02, y + 1.28, g(x, y) + 1.93), 52, 2.2, 2.3
    if name == 'guards': y = 214 + 4.5 * u; x = w(y) - 17.5; return (x, y, g(x, y) + 1.35), (x + 50, y + 7.5, g(x, y) + 8.9), 40, 5.6, 48
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); name = q['name']; tt = q['t']; c = st['cam']; T = st['T']; C = st['q']
    if st['now'] != name:
        L = dict(warm=(1., .70, .42), air=AIR); L.update(LIGHT[name]); bpy.context.scene.view_settings.exposure = L.pop('exp'); T.haze(**{**AIR, **L.pop('air')}); T.finish(); C.sky = st['M'].heaven(old=C.sky, **L); st['now'] = name; near = {'above': 1e9, 'guards': 1e9}.get(name, 130)
        for k, D in st['dust'].items():
            for o in D.o: o.hide_render = D is not st['dust'][name]
    loc, to, lens, fs, sharp = cam(st, name, tt, q['shot']['dur']); C.K.look(c, loc, to); c.data.lens = lens; c.data.dof.aperture_fstop = fs; c.data.dof.focus_distance = sharp; c.data.clip_end = 6000; C.set(tt, loc); st['dust'][name](tt + 6, loc)
