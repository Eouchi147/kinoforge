"""Caravans of Makkah (The Cave): one goes away into the evening and never comes back; the goods of a rich merchant woman pass; another comes home heavy with cloth. Its men are nameless and far away: near us only camels, so that nobody can be taken for the husband or for the young man who brings the goods home."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
SHOTS = stage.shots('cave', 'caravan'); SETTINGS = {'samples': 26, 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
LIGHT = {'away': dict(sun=(.76, .65), high=.13, power=8.5, warm=(1., .56, .28)), 'load': dict(sun=(-.72, .55), high=.42, power=8.5, warm=(1., .78, .54)), 'home': dict(sun=(.62, -.62), high=.30, power=9., warm=(1., .70, .42))}
AIR = {'away': dict(col=(1., .58, .32), far=330., most=.84), 'load': dict(col=(.92, .70, .48), far=700., most=.76), 'home': dict(col=(.95, .70, .46), far=560., most=.80)}
def build(bpy, ctx):
    M = stage.load('cv', 'alive_caravan/set.py'); import town as T
    bpy.context.scene.cycles.transparent_max_bounces = 48; M.FILES = (-26., 0.); q = M.Caravan(near=((-14, 90),), n=70); g = M.R(5); cars = q.cars
    def feet(L, seed): r = M.R(seed); P = [(L[int(r.integers(len(L)))][0], r.uniform(-.28, .28), r.uniform(-.7, .9)) for _ in range(300)]; return lambda k, t: (lambda a, dx, dy, p: (p[0] + dx, p[1] + dy, M.ground(p[0], p[1])))(*P[k % 300], P[k % 300][0]['path'](t))
    last = max((a for a in cars if a[2] == 1), key=lambda a: a[1])[0]; [setattr(min((a for a in cars if a[2] == j), key=lambda a: a[1])[0]['rope'], 'hide_render', True) for j in (0, 1)]; st = dict(q=q, M=M, T=T, now=None, cam=q.K.cam(35, 4.), tail=max(c[1] for c in cars if c[2] == 1)); D = lambda lo, hi, n, size, seed: M.Dust(n, feet([c for c in cars if lo < c[1] < hi and c[2] == 1] or cars, seed), size=size, dens=.44, life=2.8, seed=seed)
    st['dust'] = {'away': D(-60, 78, 120, (.4, 4.2), 1), 'load': D(34, 78, 70, (.2, 1.5), 2), 'home': D(-60, 80, 120, (.3, 3.), 3)}; hl = stage.load('hl', 'cave_hills/blender.py'); import cast, numpy as np
    st['G'] = hl.Grass(bpy, cast, 900, lambda r, i: (lambda y: (M.way(y) + (-1) ** i * (2.6 + abs(r.normal()) * 7), y))(r.uniform(-6, 96)), 6, M.ground); return st
def cam(st, n, u, tt):
    M = st['M']; w = lambda y: float(M.way(y)); g = M.ground; v = st['q'].v
    if n == 'away': y = 6. + .8 * u; x = w(y) - 2.7; return dict(a=(x, y, g(x, y) + 1.15), b=(x + .2, y, g(x, y) + 1.75), to=(w(y + 30) + .3, y + 30, g(w(y + 30), y + 30) + 2.6), lens=36, fs=4., sharp=16.)
    if n == 'load': y = 53.5 + v * tt; x = w(y) - 4.2; return dict(a=(x, y, g(x, y) + 1.75), b=(x - .2, y + 2.6, g(x, y) + 1.85), to=(w(y) + .2, y + 1.6, g(x, y) + 1.62), lens=36, fs=3.2, sharp=4.2)
    if n == 'home': y = 61.; x = w(y) + 2.6; return dict(a=(x, y, g(x, y) + .95), b=(x + .5, y + .8, g(x, y) + 1.15), to=(w(y - 14) - .6, y - 14, g(w(y - 14), y - 14) + 2.0), lens=34, fs=3.6, sharp=9.)
def people(bpy, n, loc):  # nobody near the camera while a line speaks of one man
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name.split('.')[0] in ('man', 'elder'): o.hide_render = n != 'load' and math.hypot(o.matrix_world.translation.x - loc[0], o.matrix_world.translation.y - loc[1]) < 400
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T, C = q['name'], q['u'], q['t'], st['T'], st['q']
    if st['now'] != n:
        st['now'] = n; T.haze(**AIR[n], power=.95); T.finish(); C.sky = st['M'].heaven(old=C.sky, **LIGHT[n]); bpy.context.scene.view_settings.exposure = {'away': .3, 'load': .35, 'home': .35}[n]
        for k, D in st['dust'].items(): [setattr(o, 'hide_render', k != n) for o in D.o]
    k = tt + {'away': 0., 'load': 0., 'home': 0.}[n]; loc = stage.aim(C.K, st['cam'], u, **cam(st, n, u, tt)); st['cam'].data.clip_end = 6000; C.set(k, loc); people(bpy, n, loc); st['dust'][n](tt + 6, loc); st['G'](t)
