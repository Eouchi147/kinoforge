"""Madinah, the town of palms, in The Night of Decree: a bucket goes down into a well under the words about the heart; the town falls silent; then door after door, for the written pieces of the Qur'an; the last door at dusk, and the palms in the first light for the verse (9:128). The set is road_palms. At night (the children who heard it in the dark, the last ten nights, the question of the prayer) the town itself: stars, small lamps beside the doors, windows that wake up one after the other; never a room, a bed or a lamp alone. Nobody of this town is shown and nothing stands for anyone: no man walks from door to door, only the doors are seen."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
P = stage.load('bd_palms', 'badr_palms/blender.py'); R = P.R; SHOTS = stage.shots('decree', 'palms'); SETTINGS = R.SETTINGS; S_ = stage.soft; M, D = R.MORN, R.DAY; mix = stage.mix
GREY = dict(M, sun=(-.70, .40), high=.42, power=1.6, warm=(.86, .88, 1.), sky=(.16, .20, .27), low=(.46, .45, .46), mid=(.32, .34, .39), glow=.2)
NIGHT = dict(sun=(-.62, -.60), high=.75, power=.95, warm=(.50, .66, 1.), sky=(.006, .012, .034), low=(.022, .030, .052), mid=(.013, .021, .044), gain=1., glow=0.); AN = dict(col=(.045, .065, .115), far=420., power=.30); DARK = ('night', 'wake', 'family', 'asked')
LIGHT = {**{k: (NIGHT, AN, 2.1) for k in DARK}, 'ear': (P.DUSK, dict(col=(.36, .25, .27), far=520.), 2.0), 'cried': (P.DUSK, dict(col=(.30, .22, .26), far=700.), 1.8), 'well': (dict(D, sun=(.35, -.60), high=.95), dict(col=(.93, .82, .64), far=360.), .80), 'silent': (P.DUSK, dict(col=(.30, .22, .26), far=700.), 2.0), 'empty': (GREY, dict(col=(.46, .44, .46), far=240.), 1.05), 'door1': (dict(M, sun=(.75, -.35), high=.40, power=8.), dict(col=(.95, .76, .54), far=420.), .80), 'door2': (dict(D, sun=(-.50, -.45), high=.85), dict(col=(.93, .82, .64), far=360.), .62), 'door3': (P.EVE, dict(col=(.95, .60, .38), far=420.), 1.25), 'last': (dict(P.EVE, high=.24), dict(col=(.90, .54, .36), far=400.), 1.0), 'verse': (P.FIRST, dict(col=(.34, .22, .24), far=1500.), 1.75)}
WELL = (.35, -9.4); DOOR = {'door1': 1, 'door2': 4, 'door3': 6, 'last': 9}; SUN = {'door1': (.70, -.45), 'door2': (.55, .30), 'door3': (.80, .35), 'last': (.80, .42)}
def build(bpy, ctx):
    import numpy as np, wear, cast, things as I
    st = R.build(bpy, ctx); an = st['an'] = stage.load('nightset', 'alive_night/blender.py'); K, G, T = st['K'], st['G'], st['T']; x, y = WELL; z = float(G(x, y)); g = np.random.default_rng(3); st['z'] = z; old = {o.name for o in bpy.data.objects}; Q = []
    # a well of rough stones with a beam, a rope, and a leather bucket that hangs from it
    for r in range(5):
        for j in range(17): a = 2 * math.pi * (j + .5 * (r % 2)) / 17; q = .78 + .02 * g.normal(); Q.append(wear.sack((x + q * math.cos(a), y + q * math.sin(a), z + .07 + .145 * r), (.31, .30, .165), 'stones', r * 17 + j, sag=.04, n=10, m=14, e=.62))
    for s in (-1, 1): Q.append(wear.tube([(x + s * 1.02, y, z - .1), (x + s * 1.0, y + .02, z + 1.2), (x + s * .98, y, z + 1.98)], .065, 'pole', 12, uv=(1, 3)))
    Q.append(wear.tube([(x - 1.2, y, z + 1.93), (x, y + .01, z + 1.96), (x + 1.2, y, z + 1.92)], .055, 'pole', 12, uv=(1, 3))); T.put(Q, 'wellhead'); w = K.lathe('wellwater', [(0, 0), (.66, 0)], K.mat('deep', '#0b1512', .06), 40); w.location = (x, y, z + .10); K.lathe('wellin', [(.70, .1), (.70, .72)], K.mat('wellin', '#4a3c2e', .95), 40).location = (x, y, z)
    b = st['bucket'] = K.empty('bucket', (x, y, z + 1.2)); u = np.linspace(0, 2 * math.pi, 40)[:-1]; o = T.put([wear.grid(np.stack([np.stack([r * np.cos(np.append(u, 0)) * (1 + .05 * math.sin(h * 30)), r * np.sin(np.append(u, 0)), np.full(40, h)], -1) for r, h in ((.02, -.17), (.11, -.165), (.145, -.10), (.155, 0.), (.15, .10), (.165, .115))]), 'leather'), wear.tube([(-.155, 0, .10), (0, 0, .30), (.155, 0, .10)], .010, 'rope', 7), wear.tube([(.16 * math.cos(a), .16 * math.sin(a), .11) for a in u], .010, 'pole', 7, closed=True)], 'bk'); o.parent = b
    r = st['rope'] = T.put([wear.tube([(0, 0, 0), (0, 0, 1.)], .011, 'rope', 7, uv=(1, 12))], 'wrope'); T.put([wear.tube([(x + .075 * math.cos(a) * 1.0, y - .10 + .035 * k, z + 1.955 + .075 * math.sin(a)) for a in np.linspace(0, 6.28, 16)[:-1]], .011, 'rope', 6, closed=True) for k in range(6)] and [wear.tube([(x - .10 + .035 * k, y + .075 * math.cos(a), z + 1.955 + .075 * math.sin(a)) for a in np.linspace(0, 6.28, 16)[:-1]], .011, 'rope', 6, closed=True) for k in range(6)], 'coil')
    D_ = sorted(st['doors'], key=lambda d: d[2]); [T.put([T.box((e.location.x + sd * 2.9, yy + .5, float(G(e.location.x + sd * 1.2, yy + .5)) + .03), (5.4, 5.4, .12), 'street')], 'floor') for e, sd, yy, k in (D_[DOOR['door1']], D_[DOOR['last']])]; from kit3d import tile; dm = tile(K, 'palmdoor', 'brown_planks_03', 1.1, '#a87f62', .85); [o.data.materials.__setitem__(0, dm) for o in bpy.data.objects if o.name.startswith('leafo')]; st['wellset'] = [o for o in bpy.data.objects if o.name not in old and not o.name.startswith('floor')]
    # small lamps on a wooden peg beside the doors of the street, and windows that wake up in the houses round it
    an.lit(T, -1.); n_ = T.mat('inside').node_tree.nodes; st['share'] = next(q for q in n_ if q.type == 'MATH' and q.operation == 'LESS_THAN').inputs[1]; st['LP'] = []; n0 = {o.name for o in bpy.data.objects}
    for j, (e, sd, yy, k) in enumerate(D_):
        lx, ly = e.location.x - sd * .37, yy + (1.42 if j % 2 else -.32); lz = float(G(lx, ly)) + (1.46 if j % 2 else 1.52); T.put([T.box((lx + sd * .05, ly, lz - .02), (.34, .20, .035), 'palmwood'), wear.tube([(lx + sd * .20, ly, lz - .22), (lx - sd * .02, ly, lz - .04)], .016, 'pole', 7)], 'peg'); st['LP'].append((an.Lamp(K, (lx, ly, lz), 13., j * 1.7, 1.35, math.pi if sd > 0 else 0.), ly))
    st['lampset'] = [o for o in bpy.data.objects if o.name not in n0]; return st
def stars(bpy, st, n):
    if n in DARK: st['an'].night(bpy, bpy.context.scene.world)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, G = st['K'], st['G']; x, y, z = R.TOWER; wx, wy = WELL; wz = st['z']
    D_ = sorted(st['doors'], key=lambda d: d[2])
    if n in DOOR: e, sd, yy, k = D_[DOOR[n]]; st['near'] = (yy,)
    if st['now'] != n: st['now'] = n; L, A_, X = LIGHT[n]; R.light(st, bpy, dict(L, sun=(-sd * SUN[n][0], SUN[n][1])) if n in DOOR else L, A_, X); [setattr(o[0], 'hide_render', True) for o in st['up'].o]; [setattr(o[0], 'hide_render', n != 'silent') for o in st['over'].o]; [setattr(o, 'hide_render', n != 'well') for o in st['wellset']]; [setattr(o, 'hide_render', n not in DARK) for o in st['lampset']]; [setattr(o, 'hide_render', n == 'asked') for o, _ in st['W'].L]; [setattr(a['o'], 'hide_render', n in DARK + ('ear', 'cried', 'last')) for a in st['C'].actors]; st['share'].default_value = -1.; stars(bpy, st, n)
    for e_, sd_, yy, k in st['doors']: a = {'door1': S_((tt - .55) / .9) * (abs(yy - st['near'][0]) < .5) if 'near' in st else 0., 'last': .35 * (abs(yy - st['near'][0]) < .5) if 'near' in st else 0.}.get(n, 0.); e_.rotation_euler.z = sd_ * math.pi / 2 - sd_ * math.radians(80 * a)
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w)
    if n == 'well': h = 1.35 - .95 * S_(tt / 2.3); b = st['bucket']; b.location = (wx + .012 * math.sin(tt * 5), wy, wz + h - .18); b.rotation_euler = (0, .05 * math.sin(tt * 4.4), .4 * tt); r = st['rope']; r.location = (wx, wy, wz + h + .10); r.scale = (1, 1, 1.86 - h - .02); loc = aim((wx - .95, wy - 1.55, wz + 1.75), (wx - .80, wy - 1.35, wz + 1.85), (wx, wy, wz + .75), (wx, wy, wz + .55), lens=30, fs=2.8, sharp=(wx, wy, wz + .8))
    if n == 'silent': loc = aim((-22, -56, 14.), (-18.5, -51, 14.4), (18, 30, 4.), lens=32)
    if n == 'empty': loc = aim((.2, -6.4, .62), (.15, -5.2, .66), (-.1, 14, 1.7), lens=28, fs=4., sharp=7.)
    if n == 'last': loc = aim((.9, -7.2, 1.55), (.7, -6.0, 1.60), (-.3, 14, 2.1), lens=26, fs=4., sharp=8.)  # the street with all its doors, never one door alone under his name
    elif n in DOOR:
        p = e.location; s = -sd
        yy = D_[DOOR[n]][2]; cy = yy + .55; A = {'door1': ((3.9, -2.6, 1.45), (3.4, -2.2, 1.45), 30), 'door2': ((4.0, 1.9, 1.15), (3.6, 1.6, 1.20), 30), 'door3': ((3.4, -.9, 1.50), (2.9, -.6, 1.46), 32), 'last': ((4.6, -3.4, 1.35), (3.9, -2.9, 1.40), 30)}[n]
        loc = aim((p.x + s * A[0][0], cy + A[0][1], A[0][2]), (p.x + s * A[1][0], cy + A[1][1], A[1][2]), (p.x, cy, 1.15), lens=A[2], fs=4.); print('door', n, round(p.x, 2), round(yy, 1))
    if n in DARK:
        st['share'].default_value = {'wake': .16, 'family': .16 + .50 * S_((tt + .1) / 2.6)}.get(n, .22)
        for j, (l, ly) in enumerate(st['LP']): l(tt + 1); k = 1. if n != 'family' else S_((tt - .15 * j) / .3); l.l.data.energy *= k; l.f.hide_render = k < .05
    if n == 'night': loc = aim((-.55, .6, 1.30), (-.25, 1.7, 1.34), (.25, 14, 1.75), lens=28, fs=4., sharp=6.)
    if n == 'ear': loc = aim((x + 15, y - 17, 8.6), (x + 12.5, y - 15.4, 9.0), (x - 2, y + 18, 5.0), lens=32, fs=5.6, sharp=16.)
    if n == 'cried': loc = aim((x + 16, y - 7, 8.2), (x + 15.2, y - 4, 8.5), (x + 7, y + 40, 5.6), (x + 7, y + 40, 6.6), lens=30, fs=5.6, sharp=24.)
    if n == 'wake': loc = aim((-24, -60, 13.), (-21, -56, 13.2), (16, 30, 12.), (17, 30, 14.), lens=28, fs=0)
    if n == 'family': loc = aim((-34, -46, 19.), (-29, -41, 17.6), (12, 40, 1.), lens=34, fs=0)
    if n == 'asked': loc = aim((-.15, 5.2, 1.35), (.0, 5.9, 1.40), (-2.6, 17, 4.6), (-3.4, 17, 9.4), k=S_(u) * .7 + u * .3, lens=26, fs=4., sharp=9.)
    if n == 'verse': loc = aim((x + 5., y - 15, 6.2), (x + 6.8, y - 13.6, 6.5), (x + 52, y + 16, 9.6), lens=28, fs=0)
    R.alive(st, t, tt, loc); st['over'](tt)
