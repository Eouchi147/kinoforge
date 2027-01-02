"""The town of palms on the morning of a feast (the Eid film): the lane before the house where the singing is, one road to the prayer and another road home. The set is road_palms. Nobody of this town is shown and nothing stands for anyone: two empty roads, doves, cloth in the wind."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('rd_palms', 'road_palms/blender.py'); SHOTS = stage.shots('eid', 'town'); SETTINGS = R.SETTINGS; M, D = R.MORN, R.DAY
LIGHT = {'lane': (dict(M, sun=(-.62, .30), high=.52, power=8.5), dict(col=(.95, .80, .60), far=420.), .85), 'road1': (dict(M, sun=(.80, -.42), high=.30, power=8.), dict(col=(.96, .78, .56), far=620.), .85), 'road2': (dict(D, sun=(-.62, -.45), high=.62, power=9.5, warm=(1., .82, .60)), dict(col=(.92, .84, .70), far=700.), .74)}
def build(bpy, ctx):
    import numpy as np, wear; st = R.build(bpy, ctx); T, W = st['T'], st['W']; g = np.random.default_rng(8)
    # a day of joy: clean washing and dyed cloth on lines from roof to roof, goats that found the green beside the road
    for i, (y, z) in enumerate(((4.5, 4.2), (14.0, 4.4), (24., 4.3))):
        T.put([wear.tube(wear.rope((-3.5, y, z), (3.5, y + 1.0, z + .1), .35, 24), .009, 'rope', 6)], 'line')
        for j in range(4): a = (j + .62) / 4.2; w = (.62, .46, .72, .52)[(i + j) % 4]; xx = -3.5 + 7 * a; zz = z + .1 * a - .35 * 4 * a * (1 - a) + .02; W.add(T.hanging(xx - w, y + a - .1, xx + w, y + a + .1, zz, (1.35, 1.7, 1.15, 1.5)[(i * 3 + j) % 4], 3, .05, 200 + i * 9 + j, 1.2, 34, 30), 'dye-' + ('saffron', 'cream', 'madder', 'indigo', 'sand', 'silkgreen')[(i * 2 + j) % 6], (2, 2))
    for j, (x, y, f, w, m) in enumerate(((-3.9, -19.5, 200, 'goat', 'graze'), (-5.0, -21.0, 120, 'goat2', 'graze'), (-4.2, -23.2, 250, 'goat', 'stand'), (4.6, -27., 60, 'goat2', 'graze'), (.8, 41., 95, 'goat', 'stand'), (1.7, 42.2, 70, 'goat2', 'stand'), (2.6, 41.3, 140, 'goat', 'graze'), (.1, 43.4, 30, 'goat', 'graze'), (3.1, 43.6, 100, 'goat2', 'graze'))): st['C'].add(w, m, (), at=(x, y, 0), face=f, phase=7 * j, ground=st['G'], smooth=1)
    return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K = st['K']
    if st['now'] != n: st['now'] = n; R.light(st, bpy, *LIGHT[n]); [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]; [setattr(o[0], 'hide_render', n != 'lane') for o in st['up'].o]; [setattr(o[0], 'hide_render', n != 'road1') for o in st['over'].o]
    for e, sd, yy, k in st['doors']: e.rotation_euler.z = sd * 1.5708 - sd * 1.05 * (n == 'lane' and k in (3, 6))
    # the two roads are seen from above and the camera only rises: it never walks the way he walked; no animals under his words
    A = dict(lane=dict(a=(.9, -5.6, .95), b=(.6, -4.2, 1.10), to=(-.5, 14, 2.2), lens=27, fs=5.6, sharp=8.), road1=dict(a=(-2.2, -5.2, 4.0), b=(-1.4, -5.6, 5.2), to=(5.5, -60, 1.5), lens=30, fs=5.6, sharp=8.), road2=dict(a=(.9, 27., 4.0), b=(.1, 27.3, 5.2), to=(-1.5, 70, 1.8), lens=28, fs=5.6, sharp=9.))[n]; loc = stage.aim(K, st['cam'], u, A.pop('a'), A.pop('b'), A.pop('to'), **A); R.alive(st, t, tt, loc)
