"""The house of stone when the town of Makkah stands round it (The Cave, 'But they had filled it with idols'): rough standing stones by the hundred, bowls, smoke, the people of the town passing. The stones have no face and no figure. The people are nameless, from behind or far off; nobody bows.
The last picture is the shade of the wall: birds drink from a bowl, goats rest. No seat and no rug stands for anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'idols'); SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil')
LIGHT = {'walk': dict(sun=(-.70, .66), high=.32), 'stones': dict(sun=(.82, .35), high=.34), 'rows': dict(sun=(-.86, -.20), high=.42), 'smoke': dict(sun=(-.52, .82), high=.27), 'rug': dict(sun=(-.45, .62), high=.72)}
AIR = dict(col=(.93, .69, .46), far=330., most=.80, power=.95)
def build(bpy, ctx):
    cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); import cast, town as T, wear, stonehouse as SH, things as I; bpy.context.scene.cycles.transparent_max_bounces = 48
    m = mk.City(near=(0, -34, 42), stone=False); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('hills') or o.type == 'LIGHT']; hl = stage.hills(150., 1300., .62); G = m.ground; g = np.random.default_rng(11); SH.stone(); T.put(SH.blocks(4.6), 'stonehouse', (0, 0, G(0, 0) - .06)); C = m.C
    for a in C.actors:  # the people keep off the stones near the house
        r = math.hypot(a['at'][0] / 1.08, a['at'][1])
        if r < 20.5: k = 20.8 / max(r, .1); a['at'][0] *= k; a['at'][1] *= k
    x = cast.Net('idol', .88); x.l(cast.photo(x, 'rock_face_03', 1.2, (.95, .60, .44), T.pos(x, .9)) if False else x.mul(x.tex(f'{stage.N3}/assets/rock_face_03/diff.jpg', vec=T.pos(x, .7), box=True).outputs[0], (1.25, .80, .62)), x.p.inputs['Base Color']); x.l(x.bump(x.tex(f'{stage.N3}/assets/rock_face_03/disp.jpg', True, T.pos(x, .7), True).outputs[0], .05), x.p.inputs['Normal']); T._t['idol'] = x.m
    P = []; n = 0; spots = []
    for ring, (d, c) in enumerate(((1.1, 62), (2.7, 60), (4.6, 58), (6.8, 58), (9.2, 60))):  # rows round the four walls
        w, q = SH.W + d, SH.Q + d; L = 2 * (2 * w + 2 * q)
        for i in range(c):
            s = (i + .5 * (ring % 2)) / c * L + g.normal() * .16
            if s < 2 * w: x_, y_ = -w + s, -q
            elif s < 2 * w + 2 * q: x_, y_ = w, -q + s - 2 * w
            elif s < 4 * w + 2 * q: x_, y_ = w - (s - 2 * w - 2 * q), q
            else: x_, y_ = -w, q - (s - 4 * w - 2 * q)
            x_ += g.normal() * .14; y_ += g.normal() * .14
            if x_ > SH.W and abs(y_ + 1.35) < 1.3 or (y_ < -SH.Q and 1.2 < x_ < 5.0 and ring < 3) or math.hypot(x_ + 3.4, y_ + 10.9) < 1.15 or math.hypot(x_ + 2.9, y_ + 12.4) < 1.0: continue  # the way to the door, and the shady place of the rug
            h = g.uniform(.6, 1.25) + (.7 * g.random() if i % 9 == 0 else 0); spots.append((x_, y_, h)); P += SH.idol((x_, y_, G(x_, y_)), h, 100 + n, n); n += 1
    T.put(P, 'idols'); print('stones', n, flush=True); P = []
    for i in range(46):  # what people leave in front of them: bowls, jars, baskets
        x_, y_, h = spots[int(g.integers(len(spots)))]; k = 1 + .46 / math.hypot(x_, y_); u, v = x_ * k, y_ * k; q = (u, v, G(u, v)); P += [wear.sack((u, v, q[2] + .035), (.22, .22, .08), 'clay', i, sag=0, n=9, m=22, e=.7)] if i % 3 == 0 else T.jar(q, g.uniform(.18, .34), 'clay', i, int(g.integers(3))) if i % 3 == 1 else T.basket(q, .15, .14, 'spice-' + ['dates', 'lentils', 'resin', 'figs'][i % 4], i, top=.5)
    # a brass bowl on three feet with glowing resin, its smoke going up
    B = (-3.4, -10.9); z = G(*B); a_ = np.linspace(0, 2 * math.pi, 48, endpoint=False); P += [wear.grid(np.array([np.stack([B[0] + r * np.cos(a_), B[1] + r * np.sin(a_), np.full(48, z + h)], -1) for r, h in ((.03, .34), (.16, .37), (.235, .46), (.25, .53), (.262, .53), (.245, .515), (.22, .47), (.02, .455))]), 'brass', True, (4, 1)), *[wear.tube([(B[0] + .10 * math.cos(q), B[1] + .10 * math.sin(q), z + .37), (B[0] + .22 * math.cos(q), B[1] + .22 * math.sin(q), z - .02)], .017, 'brass', 8) for q in (.5, 2.6, 4.7)], T.heap((B[0], B[1], z + .46), .20, .06, 'spice-resin', 4)]
    co = bpy.data.materials.new('coal'); co.use_nodes = True; b = co.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.03, .015, .01, 1); b.inputs['Emission Color'].default_value = (1, .22, .03, 1); b.inputs['Emission Strength'].default_value = 1.1; T._t['coal'] = co; P += [wear.sack((B[0] + .10 * math.cos(i * 2.4) * (i / 9), B[1] + .10 * math.sin(i * 2.4) * (i / 9), z + .515), (.05, .045, .04), 'coal', i, sag=0, n=7, m=10, e=.8) for i in range(9)]; T.put(P, 'gifts')
    S = [T.smoke(None, (B[0], B[1], z + .52), 6.5, .34, .95, (.80, .70, .58), 3)[0], T.smoke(None, (6.6, -13.2, G(6.6, -13.2) + .3), 7., .5, .5, (.80, .70, .58), 8)[0], T.smoke(None, (-10, 3, G(-10, 3) + .3), 7., .5, .5, (.80, .70, .58), 5)[0]]
    # the shade of the south wall: jars, a bowl of water, small birds and two goats. No rug, no cushion: no seat stands for the grandfather
    R0 = (3.1, -SH.Q - 1.35); gx = lambda x, y, h=0.: (x, y, G(x, y) + h); fr = T.jar(gx(4.45, -SH.Q - .60), .40, 'clay', 9, 1) + T.jar(gx(5.35, -SH.Q - .75), .60, 'clay', 12, 0) + [wear.sack(gx(1.70, -SH.Q - .50, .20), (.70, .46, .46), 'hessian', 6, sag=.4), *I.bowl(gx(3.35, -SH.Q - 1.30), .20, .085, 'turned', 3), I.turn(gx(3.35, -SH.Q - 1.30, .055), [(.001, .001), (.12, .001), (.165, 0)], 'stillwater')]
    w = cast.Net('stillwater', .03); w.p.inputs['Base Color'].default_value = (.05, .06, .06, 1); w.p.inputs['IOR'].default_value = 1.33; T._t['stillwater'] = w.m
    for i, (x_, y_, f) in enumerate(((3.05, -1.42, 60), (3.62, -1.10, 250), (3.30, -1.68, 10), (2.55, -1.75, 330), (2.80, -1.05, 120), (4.05, -1.62, 200))): C.add('sparrow', 'rest', (), at=(x_, -SH.Q + y_, 0), face=f, ground=G, phase=i * 7, smooth=1, size=1.25)
    C.add('goat', 'stand', (), at=(4.9, -SH.Q - 1.75, 0), face=205, ground=G, phase=4, smooth=1); C.add('goat2', 'graze', (), at=(5.9, -SH.Q - 2.3, 0), face=150, ground=G, phase=17, smooth=1)
    fr += T.jar((4.95, -SH.Q - .52, G(4.95, -SH.Q - .52)), .52, 'clay', 5, 0); T.put(fr, 'shadethings')
    for i, (w_, mv, x_, y_, f, dr) in enumerate((('elder', 'm_walk_stroll_01', -10.8, -14.7, 95, ('cream', 'madder')), ('man', 'm_walk_neutral', -13.6, -13.9, 92, ('olive', 'linen')), ('woman', 'f_walk_neutral', -15.0, -15.6, 90, ('indigo', 'indigo')), ('man', 'm_walk_slow_01', 3.0, -15.4, 268, ('rust', 'cream')), ('elder', 'm_walk_neutral_02', 6.0, -17.0, 272, ('sand', 'teal')), ('elder', 'm_walk_stroll_01', -6.5, -13.2, 88, ('wool', 'saffron')), ('man', 'm_walk_neutral', 9.5, -18.6, 268, ('grey', 'madder')))): C.add(w_, mv, () if w_ == 'woman' else TV, at=(x_, y_, 0), face=f, go=True, ground=G, robe=dr[0], head=dr[1], phase=i * 7, cloak=i in (0, 3), mantle='brown', robes=float(i % 2))
    dv = mk.Doves(18, (-12, -9, 6.6), (12, -2, 8.5), 6., 2.6, 1.3, 4); D = cv.Dust(60, lambda k, t: (g_ := np.random.default_rng(k * 3 + 2), (g_.uniform(-16, 12), g_.uniform(-20, -10), .1))[1], size=(.3, 2.6), dens=.26, life=3.4, wind=(.9, .2), seed=2)
    st = dict(m=m, K=m.K, cv=cv, T=T, S=S, dv=dv, D=D, B=(*B, z), R0=(*R0, G(*R0)), hills=hl, cam=m.K.cam(35, 4.), sky=cv.heaven(sun=(-.7, .6), high=.3, warm=(1., .76, .50), power=9.), now=None); T.haze(**AIR); T.finish(); return st
def cam(n, u, st):
    B, R0 = st['B'], st['R0']
    if n == 'walk': return dict(a=(-9.0, -18.6, .92), b=(-7.4, -18.0, 1.12), to=(-2.5, -6, 2.3), lens=30, fs=5.6, sharp=7.)
    if n == 'stones': return dict(a=(-9.4, -11.0, .72), b=(-8.6, -10.6, .80), to=(-3.4, -8.2, .85), lens=38, fs=2.8, sharp=2.2, sharp2=4.6)
    if n == 'rows': return dict(a=(-16.5, -17.5, 7.2), b=(-15.0, -16.6, 7.9), to=(1.5, -2, .6), lens=28)
    if n == 'smoke': return dict(a=(B[0] + .55, B[1] - 1.75, B[2] + .62), b=(B[0] + .48, B[1] - 1.95, B[2] + .80), to=(B[0] + .1, B[1], B[2] + .62), to2=(B[0] - .2, B[1] + 2, B[2] + 5.6), lens=32, fs=3.2, sharp=1.8)
    if n == 'rug': return dict(a=(R0[0] - 2.5, R0[1] - 2.5, R0[2] + 1.25), b=(R0[0] - 1.9, R0[1] - 2.6, R0[2] + 1.05), to=(R0[0] + .25, R0[1] + .1, R0[2] + .42), lens=32, fs=4.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; m = st['m']
    if st['now'] != n: st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **{**dict(warm=(1., .76, .50), power=9.), **LIGHT[n]}); st['hills'].visible_shadow = False; bpy.context.scene.view_settings.exposure = SETTINGS['exposure'] + (.5 if n == 'rug' else 0.)
    loc = stage.aim(st['K'], st['cam'], S_((u - .25) / .75) if n == 'smoke' else u, **cam(n, u, st)); m.set(tt + 1.5, loc); st['dv'](tt + 1.2); st['D'](t + 7, loc); [f(t + 5, loc) for f in st['S']]
