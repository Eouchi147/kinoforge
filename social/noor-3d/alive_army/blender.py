"""The army of Makkah comes over the dune, about a thousand men on foot, on horses and on camels, the low sun behind them (the trailer, 'stood in front of an army'; The Wells of Badr).
Nameless men only, dark against the light, the cloth across the face; nobody is picked out."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='crest', dur=2.5)]
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .05, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
SUN = dict(sun=(.985, .10), high=.115, power=9., warm=(1., .58, .28)); AIR = dict(col=(1., .60, .32), far=210., most=.86, power=1.05)
D = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']
def build(bpy, ctx):
    sp = importlib.util.spec_from_file_location('cv', os.path.join(H, '..', 'alive_caravan', 'set.py')); cv = importlib.util.module_from_spec(sp); sp.loader.exec_module(cv); import cast, town as T
    from kit3d import Kit
    bpy.context.scene.cycles.transparent_max_bounces = 64; K = Kit(bpy); C = cast.Cast(); cv.FILES = (); cv.trail = lambda x, y: 0 * x; cv.land(K); cv.scatter(K, 900) if False else None; cv.heaven(**SUN); g = np.random.default_rng(21); way = lambda y: float(cv.way(y)); n = 0
    for i in range(2100):  # on foot: thick groups with gaps between them, the first ones already down the slope
        y = g.uniform(176, 268); w = .5 + .5 * math.sin(y * .33) * math.sin(y * .121 + 1); d = 21 + 50 * g.random() ** .85 + 4 * w
        if g.random() > .30 + .70 * w: continue
        el = i % 2; mv = ['m_walk_neutral', 'm_walk_slow_01'][i // 2 % 2] if not el else ['m_walk_neutral_02', 'm_walk_stroll_01'][i // 2 % 2]
        C.add(['man', 'elder'][el], mv, ('turban', 'veil', 'spear') if i % 3 else ('turban', 'veil'), at=(way(y) + d, y, 0), face=270 + g.normal() * 5, go=True, phase=int(g.integers(4)) * 6, ground=cv.ground, smooth=0, cloak=i % 7 == 0, robe=D[int(g.integers(12))], head=D[int(g.integers(12))], mantle=D[int(g.integers(12))], mantles=float(i % 2)); n += 1
    for i in range(70):  # riders between them and in front
        y = 178 + i * 1.28 + g.normal() * .6; d = g.uniform(20, 62) if i % 4 else g.uniform(17, 24); hs = i % 5 != 4; ph = int(g.integers(6)) * 3; an = ['horse', 'horse2'][i % 2] if hs else 'camel'; f = 270 + g.normal() * 4
        b = C.add(an, 'walk', () if hs else ('ride', 'halter'), at=(way(y) + d, y, 0), face=f, go=True, phase=ph, ground=cv.ground, smooth=1 if d < 28 else 0, fur=[(1, 1, 1), (.6, .5, .45), (.35, .28, .25), (1.3, 1.25, 1.2)][i % 4]); r = C.add(['man', 'elder'][i % 2], 'ride', ('turban', 'veil', 'spear'), at=(way(y) + d, y, 0), face=f, go=True, phase=ph, ground=cv.ground, smooth=1 if d < 28 else 0, robe=D[int(g.integers(12))], head=D[int(g.integers(12))], mantle='brown'); r['v'] = b['v']; r['on'] = b; r['up'] = .74 if hs else 1.30
    print('on foot', n, flush=True); act = [a for a in C.actors if a['v'] and 'on' not in a]; q = np.random.default_rng(5); P = [(act[int(q.integers(len(act)))], q.uniform(-.4, .4), q.uniform(-.4, .4)) for _ in range(300)]
    dust = cv.Dust(150, lambda k, t: (lambda a, dx, dy, p: (p[0] + dx, p[1] + dy, p[2]))(*P[k % 300], C.where(P[k % 300][0], t)), size=(.5, 4.2), dens=.40, life=3.4, seed=4); T.haze(**AIR); T.finish(); return dict(K=K, C=C, cv=cv, cam=K.cam(60, 4.), dust=dust)
def frame(bpy, ctx, st, i, t):
    cv = st['cv']; u = t / 2.5; y = 219 + 2.2 * u; x = float(cv.way(y)) - 13; g = cv.ground; c = st['cam']; loc = (x, y, g(x, y) + 1.05 + .5 * u); st['K'].look(c, loc, (x + 50, y + 2.5, g(x, y) + 7.2)); c.data.lens = 58; c.data.dof.aperture_fstop = 4.; c.data.dof.focus_distance = 40; c.data.clip_end = 6000; st['C'].set(t + 1.)
    for a in st['C'].actors:
        if 'on' in a: b = a['on']['o']; a['o'].location = b.location; a['o'].location.z += a['up']; a['o'].rotation_euler = b.rotation_euler
    st['dust'](t + 6, loc)
