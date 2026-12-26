"""The dry valley of Makkah long before the town (The Cave, 'In the middle of that desert is a valley'): bare rock, a river bed without water, then the house of stone, also while it is being built. Nobody is shown and nothing stands for the builders: only stones and tools."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'valley'); SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .25, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
LIGHT = {'wide': dict(sun=(-.80, .10), high=.62), 'bed': dict(sun=(-.55, .85), high=.34), 'rock': dict(sun=(-.70, .70), high=.40), 'goats': dict(sun=(.75, -.10), high=.42), 'house': dict(sun=(-.85, -.42), high=.42), 'wall': dict(sun=(.70, -.52), high=.50), 'door': dict(sun=(.80, -.42), high=.46), 'birds': dict(sun=(-.85, -.10), high=.50)}
AIR = dict(col=(.93, .70, .48), far=520., most=.82, power=.95)
def _g(x, y):
    import town as T
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x, y); bed = np.exp(-((x + 24 + 7 * np.sin(y / 26)) / 6.) ** 4); z = .8 * T.nz(x * .02, y * .02, 8) + .13 * T.nz(x * .22, y * .22, 9) + .03 * T.nz(x * 1.1, y * 1.1, 10); k = np.clip((r - 9) / 14, 0, 1); return z * (.12 + .88 * k) - bed * 1.1
def ground(x, y): return float(_g(x, y))
def soil(cast, T):
    x = cast.Net('valley', .95); A = f'{stage.N3}/assets/'; p = T.pos; a = x.mul(x.tex(A + 'sandy_gravel/diff.jpg', vec=p(x, 1 / 2.4), box=True).outputs[0], (.98, .78, .60)); b = x.mul(x.tex(A + 'mud_cracked_dry_03/diff.jpg', vec=p(x, 1 / 2.8), box=True).outputs[0], (1.05, .83, .64)); k = x.n('Attribute', attribute_name='bed').outputs['Fac']
    c = x.mul(a, b, k, 'MIX'); c = x.mul(c, x.ramp(x.noise(p(x, 1.), .10, 6), [(.3, (.76, .70, .64)), (.7, (1.08, 1.04, 1.0))])); x.l(c, x.p.inputs['Base Color']); kk = x.ramp(x.noise(p(x, 1.), .06, 7), [(.45, (0, 0, 0)), (.58, (1, 1, 1))]); c = x.mul(c, x.mul(x.tex(A + 'aerial_rocks_02/diff.jpg', vec=p(x, 1 / 9.), box=True).outputs[0], (.94, .84, 1.02)), kk, 'MIX'); x.l(c, x.p.inputs['Base Color']); h = x.n('Mix', data_type='FLOAT'); x.l(k, h.inputs[0]); x.l(x.tex(A + 'sandy_gravel/disp.jpg', True, p(x, 1 / 2.4), True).outputs[0], h.inputs[2]); x.l(x.tex(A + 'mud_cracked_dry_03/disp.jpg', True, p(x, 1 / 2.8), True).outputs[0], h.inputs[3]); x.l(x.bump(h.outputs[0], .05), x.p.inputs['Normal']); return x.m
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); import cast, town as T, wear, stonehouse as SH; from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 48; K = Kit(bpy); C = cast.Cast(); g = np.random.default_rng(3); a = 300 * np.sinh(3.6 * np.linspace(-1, 1, 640)) / math.sinh(3.6); X, Y = np.meshgrid(a - 6, a - 6); o = K.grid('valley', X, Y, _g(X, Y), soil(cast, T)); bed = np.exp(-((X + 24 + 7 * np.sin(Y / 26)) / 5.2) ** 6); q = o.data.attributes.new('bed', 'FLOAT', 'POINT'); q.data.foreach_set('value', bed.reshape(-1).astype(np.float32))
    hl = stage.hills(64., 1100., .58)
    RK = [m for m in (prop(K, q_) for q_ in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09', 'namaqualand_boulder_03')) if m]
    for i in range(4200):
        an, r = g.uniform(0, 6.283), 8.5 + 95 * g.random() ** 1.15; x, y = r * math.cos(an), r * math.sin(an)
        if i < 700: y = g.uniform(-46, 40); x = -24 - 7 * math.sin(y / 26) + g.normal() * 4.6
        s = .05 * 26 ** (g.random() ** 3.) * (1 + r / 90)
        if abs(x) < 8.2 and abs(y) < 7.6: continue
        m = RK[i % len(RK)]; K.add('stone', m, loc=(x, y, ground(x, y) - s * .22), rot=(g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
    big = [(-33, -20, 5.2), (-37, -12, 6.5), (-34.5, -4, 4.2), (-41, 4, 7.5), (-30.5, -27, 3.4)]  # a group of great rocks for the goats
    for i, (x, y, s) in enumerate(big): m = RK[i % len(RK)]; K.add('rock', m, loc=(x, y, ground(x, y) + s * .02), rot=(.1 * i, .15, i * 1.7)).scale = (s / max(m['size']),) * 3
    SH.stone()
    house = T.put(SH.blocks(4.6), 'stonehouse'); top = lambda i, c: [2.3 + .46 * math.floor(3.2 * c / 11.8), 3.2, 1.9, 2.8 - .46 * math.floor(3 * c / 10.4)][i]; half = [T.put(SH.blocks(4.6, top=top, seed=4), 'halfhouse')]
    P = []  # the works in front of the south wall: blocks that wait, one on a sledge of trunks with a rope, wooden levers, a hammer of stone, a basket and a jar
    for i in range(15): u, v = g.uniform(-5.4, 5.0), g.uniform(-10.4, -7.0); P += T.moved([wear.sack((0, 0, .24), (g.uniform(.6, 1.2), .74, .47), 'kstone', 60 + i, sag=0, n=14, m=30, e=.2)], (u, v, ground(u, v) - .03), g.uniform(-35, 35))
    z = ground(-1.9, -7.4); P += T.moved([wear.sack((0, 0, .50), (1.15, .78, .50), 'kstone', 90, sag=0, n=16, m=34, e=.18), *[wear.tube([(-1.1, q_, .19), (0, q_, .20), (1.25, q_, .24)], .085, 'pole', 10, uv=(1, 3)) for q_ in (-.32, .32)], *[wear.tube([(q_, -.62, .055), (q_, .62, .055)], .055, 'pole', 9, uv=(1, 2)) for q_ in (-.8, -.1, .6)], wear.tube(np.asarray(wear.rope((1.2, .32, .27), (2.6, .15, .03), .12, 20)), .017, 'rope', 7), wear.tube(np.asarray(wear.rope((1.2, -.32, .27), (2.5, -.25, .03), .14, 20)), .017, 'rope', 7)], (-1.9, -8.0, z), 14)
    z = ground(.8, -6.4); P += [wear.tube([(.9, -6.9, z), (.5, -5.35, z + 2.35)], .050, 'pole', 9, uv=(1, 3)), wear.tube([(1.55, -6.8, z), (1.2, -5.35, z + 2.3)], .045, 'pole', 9, uv=(1, 3)), *[wear.tube([(.86 - .40 * q_, -6.75 + 1.4 * q_, z + .1 + 2.15 * q_), (1.52 - .36 * q_, -6.67 + 1.32 * q_, z + .1 + 2.1 * q_)], .030, 'pole', 8, uv=(1, 1)) for q_ in np.linspace(.08, .94, 7)]]
    P += T.basket((-4.1, -7.2, ground(-4.1, -7.2)), .30, .30, 'spice-cumin', 3, top=.4) + T.jar((-4.8, -6.8, ground(-4.8, -6.8)), .55, 'clay', 2, 0) + T.moved([wear.sack((0, 0, .09), (.30, .17, .17), 'kstone', 7, sag=0, n=12, m=22, e=.5), wear.tube([(0, 0, .09), (.02, -.62, .05)], .020, 'pole', 8, uv=(1, 1))], (-3.35, -8.6, ground(-3.35, -8.6)), 40); half.append(T.put(P, 'works'))
    L_ = ((-33.0, -20.2, 130, 'stand'), (-37.0, -12.4, 95, 'stand'), (-35.6, -3.6, 150, 'graze'), (-30, -14, 40, 'walk'), (-31, -11.5, 60, 'graze')); zz = stage.drop([l[:2] for l in L_])
    for i, (x_, y_, f, mv) in enumerate(L_): C.add('goat2' if i % 2 else 'goat', mv, (), at=(x_, y_, zz[i]), face=f, phase=i * 19, fur=(.62, .50, .40), go=mv == 'walk')
    dove = {'birds': mk.Doves(26, (-7, -7.5, 1.2), (30, 13, 15.), 6.0, 3.2, 1.35, 3), 'house': mk.Doves(13, (-14, 6, 8.5), (12, -3, 7.5), 5., 2.0, 1.3, 5), 'door': mk.Doves(7, (10, -2, 5.4), (4, 3, 5.6), 4.4, 1.0, 1.2, 7)}
    r = np.random.default_rng(8); D = cv.Dust(70, lambda k, t: (g_ := np.random.default_rng(k * 7 + 1), (g_.uniform(-19, 10), g_.uniform(-24, 4), .1 + ground(0, 0)))[1], size=(.8, 5.), dens=.22, life=4.5, wind=(2.6, .5), seed=2)
    st = dict(K=K, C=C, cv=cv, T=T, house=house, half=half, dove=dove, dust=D, hills=hl, cam=K.cam(35, 4.), sky=cv.heaven(sun=(-.8, .5), high=.3, warm=(1., .76, .50), power=9.), now=None); T.haze(**AIR); T.finish(); return st
def cam(n, u):
    e = S_(u); g = ground
    if n == 'wide': return dict(a=(-34, -88, 27), b=(-27, -80, 24), to=(4, 6, 2), lens=27)
    if n == 'bed': return dict(a=(-24.5, -30, g(-24.5, -30) + .42), b=(-23.8, -27.8, g(-23.8, -27.8) + .50), to=(-22, 0, 2.2), lens=28, fs=5.6, sharp=3.5)
    if n == 'rock': return dict(a=(-12, -34, 1.6), b=(-11, -33, 1.7), to=(-44, -6, 7), to2=(-46, 2, 15), lens=36)
    if n == 'goats': return dict(a=(-23.5, -25, 1.5), b=(-24.2, -22.8, 1.7), to=(-36, -11.5, 4.6), lens=44, fs=6.3)
    if n == 'house': return dict(a=(-17, -33, 1.5), b=(-13.5, -27.5, 1.75), to=(0, 0, 3.4), lens=36)
    if n == 'wall': return dict(a=(-5.8, -12.6, 1.15), b=(-4.0, -12.2, 1.35), to=(-1.6, -6.6, 1.0), lens=30, fs=4.5, sharp=5.2)
    if n == 'door': return dict(a=(13.6, -4.6, 1.5), b=(10.4, -2.7, 1.55), to=(5.9, -1.35, 1.35), lens=36, fs=5.6)
    if n == 'birds': return dict(a=(-10.4, -13.6, 1.0), b=(-9.6, -12.4, 1.2), to=(-1, -2, 3.7), to2=(1.4, 1.6, 11.2), lens=26)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **{**dict(warm=(1., .76, .50), power=9.), **LIGHT[n]}); st['house'].hide_render = n in ('wide', 'bed', 'rock', 'goats', 'wall'); [setattr(o, 'hide_render', n != 'wall') for o in st['half']]; st['hills'].visible_shadow = n in ('wide', 'rock')
        for k, d in st['dove'].items(): [setattr(o[0], 'hide_render', k != n) for o in d.o]
    loc = stage.aim(st['K'], st['cam'], u if n != 'birds' else S_(u), **cam(n, u)); st['C'].set(t + 2); st['dust'](t + 9, loc)
    if n in st['dove']: st['dove'][n](tt + (.6 if n == 'birds' else 1.4))
