"""Jerusalem in the night of the journey (The Road, 'And there he prays'): the bare old platform of worn stone, broken blocks at its edge, olive trees that move a little, the dark hills and the stars. Nobody is there, and nothing stands for anybody: no light, no mat, no shadow of a person."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('road', 'jerusalem'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': 1.5, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
MOON = dict(sun=(-.62, .50), high=.46, power=1.7, warm=(.54, .70, 1.), sky=(.006, .012, .034), glow=0.)
def build(bpy, ctx):
    import town as T, wear, cast, green, stonehouse; from kit3d import Kit, prop, noise
    cv = stage.load('cv', 'alive_caravan/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); green.mats(); K = Kit(bpy); bpy.context.scene.cycles.transparent_max_bounces = 64; g = np.random.default_rng(8); st = dict(K=K, T=T)
    land = lambda x, y: -3.2 * np.clip((np.maximum(np.abs(x) - 17, np.asarray(y, float) - 26)) / 3, 0, 1) + .10 * T.nz(np.asarray(x, float) * .4, np.asarray(y, float) * .4, 5); m = T.mat('street'); a = np.concatenate([-np.geomspace(24, 900, 90)[::-1], np.linspace(-23.8, 23.8, 300), np.geomspace(24, 900, 90)]); b = np.concatenate([np.linspace(-14, 60, 460), np.geomspace(60.2, 1200, 90)]); X, Y = np.meshgrid(a, b); K.grid('land', X, Y, land(X, Y) - .10, m)
    P = []; y = -6.   # the paving: worn slabs in rows, some sunk, some gone and grass in their place
    while y < 25.5:
        d = g.uniform(.9, 1.5); x = -16.5 + g.uniform(0, .8)
        while x < 16.2:
            w = g.uniform(1.0, 2.5); h = g.normal() * .018 - (.05 if g.random() < .12 else 0)
            if g.random() > .07: P.append(wear.sack((x + w / 2, y + d / 2, h - .10), (w - .035, d - .035, .24), 'kstone', int(g.integers(9999)), sag=0, n=14, m=20, e=.16))
            x += w
        y += d
    for i in range(26):  # fallen blocks and the low broken wall at the far edge
        x = -16 + 32 * i / 25; k = 1 + int(g.integers(3) * (abs(x) > 5)); P += [wear.sack((x + g.normal() * .1, 25.6 + g.normal() * .12, .36 + .68 * j), (g.uniform(1.1, 1.5), .9, .70), 'kstone', 300 + i * 5 + j, sag=0, n=14, m=20, e=.18) for j in range(k)]
    for x, y, s, r in ((-6.2, 8.6, .8, .3), (-7.3, 9.4, .6, 1.), (6.9, 5.8, .7, .5), (8.0, 14.2, .9, .2), (-9.6, 15.5, 1., .6)): P += T.moved([wear.sack((0, 0, s * .36), (s * 1.5, s, s * .74), 'kstone', int(x * 10) + 200, sag=0, n=14, m=20, e=.18)], (x, y, 0), math.degrees(r))
    stonehouse.stone((1.05, .98, .84)); T.put(P, 'kstone'); tr = [green.mesh(green.tree(40 + i, 'oliveleaf', 3000, True, .075), 'olive') for i in range(3)]; st['trees'] = []
    for x, y, s, r in ((-5.4, 8.5, 3.6, 0), (7.4, 9.5, 4.2, 2), (-11.5, 17, 4.4, 4), (12.5, 19.5, 4.0, 1), (4.5, 31, 4.6, 3), (-3.5, 34, 4.2, 5), (-20, 30, 5., 2), (19, 34, 5., 0), (11.5, 38, 4.6, 1)): o = K.add('olive', tr[int(r) % 3], loc=(x, y, float(land(x, y)) - .05), rot=(0, 0, r)); o.scale = (s,) * 3; st['trees'].append((o, r))
    gr = stage.load('cv_hills', 'cave_hills/blender.py'); st['G'] = gr.Grass(bpy, cast, 900, lambda q, i: (q.uniform(-14, 14), q.uniform(-4, 25)), 5, lambda x, y: -.06); h = stage.hills(90., 1900., .20, 11, (.80, .76, .62)); h.location = (0, 60, -16)
    H = []
    for i in range(60): x, y = g.uniform(-95, 95), g.uniform(120, 230); H += T.moved(T.house(-g.uniform(3, 5), -3.4, g.uniform(3, 5), 3.4, g.choice([3.2, 4.2, 6.]), 600 + i, 's', None, False), (x, y, 5. + .05 * (y - 120) + 3 * math.sin(x * .05)), g.uniform(-30, 30))
    T.put(H, 'far'); ns.lit(T, .3, 2.); st['cam'] = K.cam(28, 4.); w = cv.heaven(**MOON)['w']; ns.night(bpy, w); mount.stars(bpy, w, k=.9, rot=mount.milky(88, 40, 150)); T.haze(col=(.030, .040, .070), far=520., most=.72, power=1.); T.finish(); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; stage.aim(st['K'], st['cam'], u, (-1.5, -4.2, .95), (-1.1, -3.2, 1.12), (.6, 16, 3.5), lens=26, fs=4., sharp=9.); st['cam'].data.clip_end = 6000; st['G'](t)
    for o, r in st['trees']: o.rotation_euler = (.012 * math.sin(t * 1.3 + r), .014 * math.sin(t * 1.7 + 2 * r), r)
