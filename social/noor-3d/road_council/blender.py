"""The house where the leaders of Makkah meet (The Road): men who go in one after the other while the evening sinks, then a ring of men round one lamp. Every one of them is nameless, from behind or with the cloth across the face; nobody is singled out."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
import room as R, mount
SHOTS = stage.shots('road', 'council'); SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 6, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
def build(bpy, ctx):
    r = R.Room(bpy, 9); K, T, I, wear = r.K, r.T, r.I, r.wear; fl = r.floor; st = dict(r=r, now=None, cam=K.cam(35, 2.8), who={}); g = np.random.default_rng(4); lamp = lambda n, at, p, s, k, a: st.setdefault('L', {}).__setitem__(n, r.nt.Lamp(K, at, p, s, k, a))
    x, y = .1, .0; z = fl(x, y); P = [wear.sack((x, y, z + .20), (.86, .74, .44), 'stones', 5, sag=.05, e=.45)] + I.cup((x + .22, y - .16, z + .415), .040, .072, 'clay', 2) + I.cup((x - .24, y + .10, z + .415), .040, .072, 'clay', 4) + I.bowl((x + .04, y + .19, z + .41), .11, .055, 'turned', 3, 'spice-dates'); U, V = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 60)); P.append(wear.grid(np.stack([x + U * 1.95, y + V * 1.55, z + .012 + .006 * T.nz(U * 5, V * 4, 3)], -1), 'rug2', False, (3, 3)))
    P += T.jar((-2.55, 1.9, fl(-2.5, 1.9)), .8, 'clay', 3, 0) + T.jar((-2.0, 2.1, fl(-2, 2.1)), .5, 'clay', 6, 1) + [wear.tube([(2.55 + .05 * i, 2.28, 0), (2.60 + .04 * i, 2.42, 2.2)], .014, 'pole', 7) for i in range(4)]
    for i, a in enumerate(np.linspace(.4, 6.0, 6)): P += [wear.sack((x + 1.42 * math.cos(a), y + 1.18 * math.sin(a), z + .075), (.56, .48, .15), ['dye-madder', 'hide', 'dye-indigo', 'rug', 'hide2', 'dye-olive'][i], i, sag=.2, e=.6)]
    r.group('hall', lambda: T.put(P, 'hall')); lamp('mid', (x - .02, y - .06, z + .415), 78., 1, 1.5, 1.2); lamp('niche', (-R.W + 3.65, R.Q + .13, 1.055), 7., 3, 1.3, 4.7)
    ring = [('elder', 'm_gestic_listen_neutral_01', 0), ('man', 'm_gestic_talk_neutral_01', 0), ('man', 'm_gestic_listen_neutral_01', 1), ('elder', 'm_gestic_talk_relaxed_01', 0), ('man', 'm_gestic_listen_neutral_01', 1), ('elder', 'm_idle_look_around_01', 1), ('man', 'm_gestic_talk_neutral_01', 0), ('elder', 'm_gestic_listen_neutral_01', 0)]
    D = ['madder', 'wool', 'indigo', 'sand', 'brown', 'olive', 'grey', 'rust', 'cream']; names = lambda: {o.name for o in bpy.data.objects}; st['ring'] = []; st['go'] = []
    for i, (w, m, c) in enumerate(ring): a = -1.1 + i * 2 * math.pi / 8; px, py = x + 1.62 * math.cos(a), y + 1.42 * math.sin(a); st['ring'].append(r.C.add(w, m, ('turban', 'veil'), at=(px, py, 0), face=math.degrees(math.atan2(y - py, x - px)) + 90 + g.normal() * 5, ground=fl, phase=i * 21, smooth=1, cloak=bool(c), robe=D[i], head=D[(i * 2 + 3) % 9], mantle=['brown', 'grey', 'indigo'][i % 3]))
    yd = R.Q - (R.DOOR[0] + R.DOOR[1]) / 2; W = R.W; G = lambda u, v: -.10 if u > W + .3 else 0.
    for i, (d, w, m) in enumerate(((1.0, 'man', 'm_walk_neutral'), (2.5, 'elder', 'm_walk_stroll_01'), (3.7, 'man', 'm_walk_slow_01'), (5.3, 'elder', 'm_walk_neutral_02'))): st['go'].append(r.C.add(w, m, ('turban', 'veil'), at=(W + .5 + d, yd + .07 * math.sin(i * 2), 0), face=270, go=True, ground=G, phase=i * 7, smooth=1, cloak=i in (0, 3), robe=D[(i * 3) % 9], head=D[(i * 2 + 1) % 9], mantle=['brown', 'grey', 'indigo', 'brown'][i]))
    st['rest'] = [r.C.add('donkey', 'stand', (), at=(W + 2.4, yd + 3.0, 0), face=250, ground=G, smooth=1), r.C.add('horse2', 'stand', (), at=(W + 2.6, yd - 2.9, 0), face=300, ground=G, smooth=1)]
    XX, YY = np.meshgrid(np.linspace(-40, W + 60, 90), np.linspace(-60, 60, 90)); K.grid('ground', XX, YY, 0 * XX - .118, T.mat('street')); lamp('door', (W + .62, yd - 1.05, .62), 30., 5, 1.4, 1.6); r.group('stand', lambda: T.put([wear.sack((W + .62, yd - 1.05, .25), (.46, .46, .72), 'stones', 8, sag=.05, e=.45)], 'stand')); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; r = st['r']; C = r.C; W = R.W; yd = R.Q - (R.DOOR[0] + R.DOOR[1]) / 2; hr = lambda L, v: [setattr(o, 'hide_render', bool(v)) for o in L]
    if st['now'] != n:
        st['now'] = n; r.light('gold' if n == 'door' else 'night', (.70, -.70) if n == 'door' else (.5, -.7), .20 if n == 'door' else .5, 6., .0 if n == 'door' else .7); hr([o for o in bpy.data.objects if o.name.startswith('yardwall')], True); mount.stars(bpy, bpy.context.scene.world, k=.5, rot=mount.milky(100, 34, 24)) if n != 'door' else None; hr([a['o'] for a in st['ring']], n == 'door'); hr([a['o'] for a in st['go'] + st['rest']], n != 'door'); r.din.data.energy *= 0. if n == 'door' else 1.; bpy.context.scene.view_settings.exposure = 1.05 if n == 'door' else 2.5
    if n == 'door': r.open(92 - 88 * S_((tt - 6.0) / 1.5)); loc = stage.aim(r.K, st['cam'], u, (W + 5.6, yd - 2.35, 1.42), (W + 4.7, yd - 1.85, 1.38), (W + .2, yd + .15, 1.18), lens=30, fs=3.5, sharp=4.6)
    else: r.open(2); loc = stage.aim(r.K, st['cam'], S_(u), (-2.55, -1.55, 2.02), (-1.95, -1.80, 1.86), (.25, .15, .80), lens=24, fs=4., sharp=2.8)
    r.set(tt + .2, loc); [l(t) for l in st['L'].values()]
    if n == 'door': [setattr(a['o'], 'hide_render', bool(C.where(a, tt + .2)[0] < W - .9)) for a in st['go']]
