"""Rooms of The Night of Decree, with nobody in them: a dark house and one lamp, a closed door with light under it, a curtain that moves in the wind of the night, a lamp by the beds and cups by its light in the last ten nights, a small fire, and the stars in the window for the question of the prayer. No lamp goes out and nothing stands for anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_home', 'cave_home/blender.py'); SHOTS = stage.shots('decree', 'home'); SETTINGS = B.SETTINGS; S_ = stage.soft
B.SHOW.update({'dark': ('uncle lampfloor', 'night', 2.3, 0, 'lampfloor', 0), 'door': ('poor lampfloor', 'night', 2.2, 0, 'lampfloor', 0), 'curtain': ('poor drape lampnear', 'night', 2.2, 0, 'lampnear', 0), 'wake': ('beds lampnear', 'night', 2.2, 0, 'lampnear', 0), 'bowls': ('meal lampmeal', 'night', 1.75, 0, 'lampmeal', 0), 'hearth': ('poor hearth', 'night', 1.9, 0, '', 1), 'ask': ('poor lampnear', 'night', 2.0, 0, 'lampnear', 0)})
def build(bpy, ctx):
    import town; smoke = town.smoke; town.smoke = lambda w, at, h, r_, d, c, s: smoke(w, at, h, r_ * .8, d * .34, c, s); st = B.build(bpy, ctx); town.smoke = smoke; r = st['r']; R, T, wear, I, K = st['R'], r.T, r.wear, r.I, r.K; fl = r.floor
    def roll_(x, y, m, deg, k):  # a mat on the ground with its blanket folded back and a small cushion: the bed of a poor house, empty
        U, V = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 34)); P = [wear.grid(np.stack([U * .92, V * .40, .014 + .004 * np.sin(U * 9 + V * 3) + .010 * np.abs(U) ** 6], -1), 'mat', False, (5, 2))]; A, C = np.meshgrid(np.linspace(-1, 1, 110), np.linspace(0, 1, 100)); d = C * 1.02; back = np.clip(d - .66, 0, 1); X = .90 - np.where(d < .66, d, .66 - back * .95); lump = .030 * np.abs(T.nz(A * 2.2 + k, C * 3.1, k)) + .016 * np.abs(np.sin(A * 7 + C * 5 + k)) * (.4 + C) + .010 * T.nz(A * 6, C * 9, k + 1); Z = .024 + lump + np.where(back > 0, .040 * np.minimum(1, back * 14) + .012, .02 * np.exp(-((d - .66) / .05) ** 2)); P.append(wear.grid(np.stack([X + .03 * np.sin(A * 3 + k), A * (.46 + .03 * np.sin(C * 7 + k)) + .02 * np.sin(C * 11), Z * np.clip((1.02 - np.abs(A)) * 9, .25, 1)], -1), m, False, (3, 3))); P += I.folded((-.70, 0, .016), .26, .44, 3, 'dye-linen', 3, k, .030); return T.moved(P, (x, y, fl(x, y)), deg)
    r.group('beds', lambda: T.put(roll_(-.10, 1.12, 'dye-cream', 4, 2) + roll_(-.05, .10, 'dye-saffron', -3, 5) + T.jar((-2.45, 2.0, fl(-2.4, 2.)), .62, 'clay', 2, 0) + T.jar((-1.95, 2.15, fl(-2., 2.1)), .38, 'clay', 7, 1) + T.basket((1.15, 2.1, fl(1.1, 2.1)), .24, .26, None, 6) + I.bowl((-1.62, .30, fl(-1.6, .3)), .10, .05, seed=2) + I.cup((-1.42, .42, fl(-1.4, .4))) + T.jar((-3 + 3.65, R.Q + .13, 1.06), .30, 'clay', 9, 2) + I.bowl((-3 + 4.85, R.Q + .13, 1.06), .10, .05, seed=6), 'beds'))
    x, y = .15, .62; z = fl(x, y) + .014
    def meal():
        U, V = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 50)); P = [wear.grid(np.stack([x + U * .95, y + V * .62, z - .006 + .004 * np.sin(U * 9 + V * 3)], -1), 'mat', False, (5, 3)), wear.grid(np.stack([x + U * .44 + .01 * np.sin(V * 5), y + V * .33 + .01 * np.sin(U * 6), z + .006 + .005 * T.nz(U * 3, V * 3, 4)], -1), 'dye-cream', False, (2, 2))]
        P += I.loaf((x - .10, y + .06, z + .018), .13, 2) + I.loaf((x - .07, y + .04, z + .046), .12, 5, .05) + I.bowl((x + .20, y + .10, z + .010), .105, .05, 'turned', 3) + I.dates((x + .20, y + .10, z + .036), 30, .062, 4, .024) + T.jar((x - .52, y + .30, z), .34, 'clay', 5, 1)
        for i, (a, b) in enumerate(((-.26, -.20), (-.12, -.25), (.02, -.21), (.16, -.24), (.30, -.18))): P += I.cup((x + a, y + b, z + .008), .036, .060, 'clay') + I.liquid((x + a, y + b, z + .008 + .046), .029)
        T.put(P, 'meal')
    r.group('meal', meal); r.group('lampmeal', lambda: st['L'].__setitem__('lampmeal', r.nt.Lamp(K, (x + .50, y + .02, z + .006), 12., 1.05, 1.0, 3.0))); r.group('drape', lambda: r.W.add(T.hanging(-3 + 1.10, R.Q - .10, -3 + 2.15, R.Q - .10, 2.28, 1.55, 4, .06, 7, .34, 60, 60), 'dye-cream', (1.4, 2)))  # the linen before the window
    st['fire'].l.location.z = st['fire'].at[2] + .10; st['fire'].p = 24.; st['fire'].l.data.shadow_soft_size = .05  # under the pot, not in it
    return st
_cam = B.cam
def cam(n, u, st):
    wx = -3 + 1.625
    if n == 'dark': return dict(a=(-1.35, -1.05, .80), b=(-1.05, -.85, .74), to=(.45, 1.05, .34), to2=(.50, 1.05, .34), lens=32, fs=3.)
    if n == 'door': return dict(a=(-.55, -.85, 1.22), b=(-.10, -.55, 1.14), to=(2.9, .60, .84), lens=30, fs=4., sharp=3.2)
    if n == 'curtain': return dict(a=(.30, -.75, 1.42), b=(-.02, -.35, 1.42), to=(wx + .10, 2.40, 1.34), lens=31, fs=4.)
    if n == 'wake': return dict(a=(-2.30, -.85, .92), b=(-1.98, -.80, .82), to=(-.15, .72, .12), lens=31, fs=3.6, sharp=1.9)
    if n == 'bowls': return dict(a=(-.55, -.40, .52), b=(-.22, -.46, .46), to=(.20, .52, .06), lens=38, fs=3.4)
    if n == 'hearth': return dict(a=(.35, .55, .80), b=(.62, .78, .72), to=(1.55, 1.95, .36), lens=34, fs=2.8)
    if n == 'ask': return dict(a=(-1.02, 1.62, 1.12), b=(-1.12, 1.78, 1.16), to=(wx, 2.68, 1.80), lens=30, fs=0)
    return _cam(n, u, st)
B.cam = cam
def frame(bpy, ctx, st, i, t):
    import mount; n = ctx['timeline'].at(t + 1e-6)['name']; new = st['now'] != n; B.frame(bpy, ctx, st, i, t); r = st['r']
    if new and n in ('ask', 'curtain'): mount.stars(bpy, bpy.context.scene.world, rot=mount.milky(76, 30, 55, 6), k=.20); r.dwin.data.energy *= .3 if n == 'ask' else 1
    if n == 'door': r.open(0); r.din.data.energy = st['e'] * .05  # it stays closed
