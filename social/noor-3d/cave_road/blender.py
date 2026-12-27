"""A journey between two cities (The Cave): a small camp in the hot wind, the same camp at night when its fire goes down, and a morning when the way lies open. Nobody is shown and no shape stands for the mother or her child."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('cave', 'road'); SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': .35, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
LIGHT = {'litter': dict(sun=(-.80, .45), high=.36, power=9., warm=(1., .76, .50)), 'night': dict(sun=(.6, .5), high=.6, power=.36, warm=(.50, .66, 1.), sky=(.006, .012, .034), glow=0.), 'way': dict(sun=(-.50, .86), high=.17, power=8.5, warm=(1., .64, .38))}
AIR = {'litter': dict(col=(.98, .72, .46), far=300., most=.84), 'night': dict(col=(.020, .028, .052), far=420., most=.80), 'way': dict(col=(1., .70, .46), far=1000., most=.74)}; CAMP = 30.
def build(bpy, ctx):
    M = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); hl = stage.load('hl', 'cave_hills/blender.py'); ns = stage.load('nightset', 'alive_night/blender.py'); import cast, town as T, wear, things as I; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 40; M.FILES = (0.,); K = Kit(bpy); I.mats(); M.land(K); M.scatter(K, 2200); C = cast.Cast(); w = lambda y: float(M.way(y)); g = M.ground; h = stage.hills(420., 2600., .8, 5); h.location = (0, 120, -6); h.visible_shadow = False; x0 = w(CAMP) + 9.; z0 = g(x0, CAMP); W = T.Winds()
    # the camp: a low roof of goat hair on poles, bags, a water skin on three sticks, a small fire
    P = []; px = [(-2.3, -1.5, 1.55), (2.3, -1.6, 1.5), (-2.4, 1.6, 1.75), (2.4, 1.5, 1.7), (0, -1.7, 1.85), (0, 1.7, 2.0)]
    for a, b, hh in px: P += [wear.tube([(x0 + a, CAMP + b, z0 - .2), (x0 + a * .97, CAMP + b * .96, z0 + hh)], .034, 'pole', 8, uv=(1, 3))]; s_ = 1.75; P += [wear.tube([(x0 + a * .97, CAMP + b * .96, z0 + hh - .02), (x0 + a * s_, CAMP + b * s_, z0 - .02)], .009, 'rope', 5, uv=(1, 9))]
    u, v = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 40))
    def roof(t):
        r = 1.62 + .30 * (1 - np.abs(u)) - .16 * np.sin(np.pi * (u + 1)) ** 2 + .12 * v + .05 * np.sin(u * 5 + t * 3.1) * (1 - np.abs(v)) + .035 * np.sin(v * 7 - t * 4.3 + u * 3); return np.stack([x0 + u * 2.45, CAMP + v * 1.75, z0 + r], -1)
    W.add(roof, 'dye-brown' if False else 'dye-wool', (6, 4), True)
    def side(t): q = (v + 1) / 2; return np.stack([x0 + 2.45 + .10 * np.sin(u * 4 + t * 3.4) * q + .16 * q * np.sin(t * 2.1 + u * 2), CAMP + u * 1.7, z0 + 1.62 - 1.30 * q + .05 * np.sin(u * 3)], -1)
    W.add(side, 'dye-sand', (5, 3), True); sx, sy = x0 - 3.3, CAMP - .6; sz = g(sx, sy); P += [wear.tube([(sx + .55 * math.cos(a), sy + .55 * math.sin(a), sz), (sx - .05 * math.cos(a), sy - .05 * math.sin(a), sz + 1.35)], .020, 'pole', 7, uv=(1, 3)) for a in (0.4, 2.5, 4.6)] + T.moved(I.waterskin((0, 0, 0), 20, 1.15), (sx, sy, sz + .70)) + [wear.tube([(sx + q, sy + q * .36, sz + .82), (sx, sy, sz + 1.30)], .006, 'rope', 5) for q in (-.24, .24)]
    P += T.moved([wear.sack((0, 0, .24), (.80, .46, .48), 'dye-rust', 3, sag=.12)], (x0 - .9, CAMP + .7, z0), 20) + T.moved([wear.sack((0, 0, .22), (.72, .44, .44), 'hessian', 5, sag=.12)], (x0 + .1, CAMP + .9, z0), -12) + T.jar((x0 + 1.0, CAMP + .8, z0), .42, 'clay', 2, 0) + T.moved(I.folded((0, 0, 0), .70, .50, 4, 'dye-madder', 0, 5, .034), (x0 - 1.5, CAMP - .3, z0 + .01), 12) + I.bowl((x0 - .4, CAMP - .7, z0 + .01), .12, .06, 'turned', 2); T.put(P, 'camp')
    f = (x0 - 2.0, CAMP - 2.3); st = dict(K=K, M=M, T=T, ns=ns, C=C, W=W, now=None, fire=ns.Fire(bpy, T, (*f, g(*f) + .02), 34., .20, 3)); st['coal'] = bpy.data.lights.new('coal', 'POINT'); T.put([wear.sack((f[0] + .34 * math.cos(a), f[1] + .34 * math.sin(a), g(*f) + .05), (.20, .16, .15), 'stones', i, sag=0, e=.6) for i, a in enumerate(np.linspace(0, 6.28, 10)[:-1])], 'ring')
    for x, y, fc, mv, pt in ((x0 + 5.2, CAMP + 3.0, 200, 'stand', ('halter', 'sacks')), (x0 + 7.6, CAMP + 1.2, 228, 'low', ('halter',)), (x0 - 5.8, CAMP + 6.5, 150, 'stand', ('halter', 'jars')), (x0 + 3.4, CAMP + 8.2, 180, 'low', ('halter', 'rugs'))): C.add('camel', mv, pt, at=(x, y, 0), face=fc, ground=g, phase=int(x * 7) % 30, smooth=1)
    C.add('donkey', 'stand', (), at=(x0 - 3.9, CAMP + 3.0, 0), face=160, ground=g, smooth=1)
    # the way in the morning: heaps of stones that travellers left to mark it; far off a few camels already on it
    Q = []; r = np.random.default_rng(3)
    for y in (96., 116., 142., 176., 220.): x = w(y) + 2.6; z = g(x, y); Q += [wear.sack((x + .10 * r.normal(), y + .10 * r.normal(), z + .12 + .20 * k), (.62 - .12 * k, .56 - .11 * k, .25), 'stones', int(y) + k, sag=0, e=.55) for k in range(4)]
    T.put(Q, 'cairns'); st['far'] = [C.add('camel', 'walk', (['sacks', 'silk', 'rugs'][i % 3], 'halter'), at=(0, 0, 0), phase=i * 5, ground=M.trod, path=(lambda y0: lambda t: (w(y0 + 1.3 * t), y0 + 1.3 * t, 180 - math.degrees(math.atan(float(M.slope(y0 + 1.3 * t))))))(110. + i * 5.2)) for i in range(7)]
    st['G'] = hl.Grass(bpy, cast, 1500, lambda q, i: (x0 - 2 + q.normal() * 11, CAMP + q.normal() * 8) if i < 750 else (lambda y: (w(y) + (-1) ** i * (1.2 + abs(q.normal()) * 7), y))(84 + abs(q.normal()) * 26), 9, g)
    blow = lambda k, t: (lambda q: (q[0] - 7 + (k % 3) * 2, q[1] - 6, g(q[0], q[1])))((x0 + 16 * math.sin(k * 12.9), CAMP + 10 * math.sin(k * 7.7 + 1))); st['dust'] = M.Dust(60, blow, size=(.8, 5.), dens=.22, life=4., wind=(2.2, .5), seed=4); st['dv'] = mk.Doves(9, (w(110) - 14, 118, g(0, 110) + 6), (w(110) + 14, 128, g(0, 110) + 10), 7., 2.6, 1.1, 3); st['x0'], st['z0'] = x0, z0; st['cam'] = K.cam(35, 4.); st['sky'] = M.heaven(sun=(-.8, .5), high=.3, warm=(1., .76, .5), power=9.); return st
def cam(st, n):
    M = st['M']; g = M.ground; w = lambda y: float(M.way(y)); x0, z0 = st['x0'], st['z0']; y = CAMP
    if n == 'litter': return dict(a=(x0 - 9.0, y - 8.6, g(x0 - 9, y - 8.6) + 1.25), b=(x0 - 7.8, y - 8.2, g(x0 - 7.8, y - 8.2) + 1.35), to=(x0 + .9, y + 1.5, z0 + 1.25), lens=34, fs=4., sharp=(x0 - 1., y, z0 + 1.))
    if n == 'night': return dict(a=(x0 - 5.6, y - 7.0, g(x0 - 5.6, y - 7) + .72), b=(x0 - 5.2, y - 6.5, g(x0 - 5.2, y - 6.5) + .78), to=(x0 + .6, y + 1.8, z0 + 1.65), lens=27, fs=3.2, sharp=(x0 - 2., y - 2.3, z0 + .2))
    if n == 'way': return dict(a=(w(88) - 7.5, 88., g(w(88) - 7.5, 88) + 2.0), b=(w(88) - 8.2, 90., g(w(88) - 8.2, 90) + 4.6), to=(w(128) + 1.0, 128, g(w(128), 128) + 1.2), lens=34, fs=5.6, sharp=16.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['M'].heaven(old=st['sky'], **LIGHT[n]); T.haze(**AIR[n], power=1. if n == 'night' else .95); T.finish(); bpy.context.scene.view_settings.exposure = {'litter': .35, 'night': 1.35, 'way': .35}[n]; [setattr(o, 'hide_render', n != 'litter') for o in st['dust'].o]
        if n == 'night': st['ns'].night(bpy, st['sky']['w']); mount.stars(bpy, st['sky']['w'], k=.8, rot=mount.milky(62, 34, 30))
    loc = stage.aim(st['K'], st['cam'], S_(u) if n == 'way' else u, **cam(st, n)); st['cam'].data.clip_end = 6000; st['C'].set(tt + 1.); st['W'].set(t + 2); st['G'](t * (1.6 if n == 'litter' else 1.)); st['dust'](tt + 6, loc); st['dv'](tt + 1.)
    F = st['fire']; k = 1. if n == 'litter' else max(.10, 1 - 1.05 * S_(u)) if n == 'night' else .02; F.p = (150. if n != 'litter' else 8.) * k; F(t)  # the fire goes down
    for me, off, h, ph, wd in F.t:
        co = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); co[:, 2] = F.at[2] + (co[:, 2] - F.at[2]) * (.15 + .85 * k); co[:, :2] = F.at[:2] + (co[:, :2] - F.at[:2]) * (.4 + .6 * k); me.vertices.foreach_set('co', co.reshape(-1)); me.update()
