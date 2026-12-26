"""The narrow valley near Makkah where a whole family was shut in for about three years (The Road): cloths tied between the rocks, a pot that hangs over cold ashes, leaves in a bowl, two men who watch the way in, and the morning it ended. The people who were shut in are never shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_hills', 'cave_hills/blender.py'); SHOTS = stage.shots('road', 'gorge'); SETTINGS = B.SETTINGS; g = B.ground; cx = lambda y: 160 + 3.5 * math.sin(y / 13)
for k in SHOTS: B.HERD[k['name']] = []
B.LIGHT.update({'wide': dict(B.DAY, sun=(.10, .75), high=1.3, power=9.), 'guards': dict(B.DAY, sun=(.25, .85), high=.75, power=9.), 'leaves': dict(B.DAY, sun=(-.12, .60), high=1.2, power=9.), 'out': dict(B.GOLD, sun=(.12, .98), high=.24, power=9.)})
B.AIRS.update({k: dict(col=(.86, .74, .60), far=560., most=.72) for k in ('wide', 'guards', 'leaves')}); B.AIRS['out'] = dict(col=(1., .74, .50), far=340., most=.80); B.EXPO.update({'wide': 1.05, 'guards': .85, 'leaves': 1.15, 'out': 1.65})
def cam(n, u):
    x = cx
    if n == 'wide': return dict(a=(x(-9) + .5, -9., g(x(-9), -9) + 1.15), b=(x(-7.6) + .2, -7.6, g(x(-7.6), -7.6) + 1.35), to=(x(5) - .1, 6., g(x(5), 5) + 1.55), lens=25, fs=5.6, sharp=7.)
    if n == 'guards': return dict(a=(x(9.), 9., g(x(9), 9) + 1.35), b=(x(10) + .1, 10., g(x(10), 10) + 1.4), to=(x(22), 22, g(x(22), 22) + 1.9), lens=34, fs=3.2, sharp=(x(16), 16., g(x(16), 16) + 1.2))
    if n == 'leaves': y = 1.1; return dict(a=(x(y) + .10, y - 1.15, g(x(y), y) + .72), b=(x(y) + .16, y - .98, g(x(y), y) + .62), to=(x(y) - .34, y + .08, g(x(y), y) + .06), lens=38, fs=2.8)
    return dict(a=(x(3) + .3, 3., g(x(3), 3) + 1.2), b=(x(12), 12., g(x(12), 12) + 1.55), to=(x(30), 32, g(x(30), 30) + 3.0), lens=26, fs=5.6, sharp=9.)
B.cam = cam
def build(bpy, ctx):
    st = B.build(bpy, ctx); import cast, town as T, wear, things as I; K = st['K']; I.mats(); W = T.Winds(); st['W'] = W; P = []; q = np.random.default_rng(8); x = cx
    for i, (y, s, m, w, d) in enumerate(((-3.2, -1, 'dye-linen', 2.0, 2.4), (.6, 1, 'dye-rust', 1.8, 2.6), (4.2, -1, 'dye-indigo', 1.9, 2.3), (7.6, 1, 'dye-linen', 1.8, 2.4))):  # cloths tied from the rock to a pole
        X0, X1 = x(y) + s * 2.7, x(y) + s * .95; z = g(x(y), y); W.add(T.awning((X0, y - d / 2, z + 2.25), (X1, y - d / 2 + .1, z + 1.55), (X1 + .05 * s, y + d / 2, z + 1.60), (X0, y + d / 2, z + 2.35), .22, seed=i + 2, amp=1.2), m, (4, 4))
        for yy in (y - d / 2 + .1, y + d / 2): P += [wear.tube([(X1, yy, z - .15), (X1 + .02, yy, z + .8), (X1, yy, z + 1.62)], .032, 'pole', 8), wear.tube(wear.rope((X1, yy, z + 1.60), (X1 - s * .62, yy + (-.5 if yy < y else .5), g(X1 - s * .6, yy) + .02), .04), .010, 'rope', 6)]
        P += T.moved(I.folded((0, 0, 0), .60, .44, 3 + i % 2, ['dye-wool', 'dye-madder', 'dye-sand', 'dye-olive'][i], 0, i + 3, .032), (x(y) + s * 1.7, y + .3, z + .02), 30 * i) + T.jar((x(y) + s * 1.35, y - .55, z - .01), .40 + .05 * i, 'clay', i + 2, i % 2)
        P += T.moved(I.waterskin((0, 0, 0), 0, .9), (x(y) + s * 1.6, y - .85, z + .01), 60 + 40 * i)
    y = 1.1; a, z = x(y) - .34, g(x(y) - .34, y + .08); P += I.bowl((a, y + .08, z), .150, .070, 'turned', 3); ax, ay = a + .05, y + .95; az = g(ax, ay)
    P += [wear.tube([(ax + .55 * math.cos(b), ay + .55 * math.sin(b), az - .05), (ax, ay, az + 1.02)], .018, 'pole', 7) for b in (.3, 2.4, 4.5)] + [wear.tube([(ax, ay, az + 1.0), (ax + .005, ay, az + .62)], .006, 'rope', 5), I.turn((ax, ay, az + .34), [(.001, 0), (.10, .01), (.150, .07), (.155, .14), (.120, .20), (.128, .22), (.110, .22), (.112, .20), (.142, .13), (.09, .03), (.001, .02)], 'darkiron')] + [wear.sack((ax + .3 * math.cos(b), ay + .3 * math.sin(b), g(ax + .3 * math.cos(b), ay + .3 * math.sin(b)) + .04), (.13, .11, .10), 'stones', i, sag=.1) for i, b in enumerate(np.linspace(0, 6.28, 9)[:-1])] + [wear.tube([(ax + .20 * math.cos(b), ay + .2 * math.sin(b), az + .03), (ax - .10 * math.cos(b), ay - .1 * math.sin(b), az + .05)], .013, 'darkiron', 6) for b in (.4, 1.6, 2.9)]
    T.put(P, 'camp'); v = cast.Net('leafdry', .7); v.p.inputs['Base Color'].default_value = (.19, .22, .075, 1); T._t['leafdry'] = v.m; v = cast.Net('leafdry2', .7); v.p.inputs['Base Color'].default_value = (.30, .22, .085, 1); T._t['leafdry2'] = v.m; P = []
    for i in range(64):  # leaves of thorn trees, plucked and put in a bowl, some beside it
        r, b = (.115 * math.sqrt(q.random()), q.uniform(0, 6.3)) if i < 48 else (q.uniform(.18, .42), q.uniform(0, 6.3)); c = np.array([a + r * math.cos(b), y + .08 + r * math.sin(b), z + .050 + .022 * q.random() if i < 48 else g(a + r * math.cos(b), y + .08 + r * math.sin(b)) + .006]); d = q.normal(size=3) * [1, 1, .35]; d /= np.linalg.norm(d); sd = np.cross(d, q.normal(size=3)); sd /= np.linalg.norm(sd); L = q.uniform(.045, .075); k = np.linspace(0, 1, 9); w = .012 * np.sin(math.pi * k ** .8); P.append(wear.grid(np.stack([c + d * L * (k[:, None] - .5) + sd * (w * e)[:, None] + np.array([0, 0, 1]) * (.010 * np.sin(k * 3) + .004 * abs(e))[:, None] for e in (-1, 0, 1)], 1), ['leafdry', 'leafdry', 'leafdry2'][i % 3]))
    st['lv'] = T.put(P, 'leaves'); C = cast.Cast(); st['C3'] = C
    for i, (w_, mv, dx, yy, f) in enumerate((('man', 'm_gestic_listen_neutral_01', -.95, 16., 172), ('elder', 'm_idle_look_around_01', .55, 16.8, 188), ('man', 'm_gestic_talk_neutral_01', 1.05, 18.6, 120))): C.add(w_, mv, ('turban', 'veil'), at=(x(yy) + dx, yy, 0), face=f, phase=i * 23, ground=g, smooth=1, cloak=i < 2, robe=['wool', 'madder', 'sand'][i], head=['indigo', 'linen', 'rust'][i], mantle=['brown', 'grey', 'brown'][i])
    return st
def frame(bpy, ctx, st, i, t):
    n = ctx['timeline'].at(t + 1e-6)['name']
    if st['now'] != n: [setattr(a['o'], 'hide_render', n != 'guards') for a in st['C3'].actors]; st['g0'] = n
    B.frame(bpy, ctx, st, i, t); st['W'].set(t * .9 + 1); st['C3'].set(t); q = ctx['timeline'].at(t + 1e-6)
    for w_ in st['gl']: w_.hide_render = False
    [setattr(o[0], 'hide_render', n != 'out') for o in st['dv2'].o]; st['dv2'](q['t'] + 1.6)
