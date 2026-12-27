"""The town of palms in the second year (The Wells of Badr): noon in the street, camels in the shade, the black stone fields in the heat, first light over the gardens, the empty road that leads out, and the evening of the day the good news came.
The people of this town are never shown. Under the line about the grave there is only the evening over the gardens: no grave, nobody, nothing that stands for one."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('r_palms_', 'road_palms/blender.py'); SHOTS = stage.shots('badr', 'palms'); SETTINGS = R.SETTINGS; S_ = stage.soft; M, D = R.MORN, R.DAY
HOT = dict(D, sun=(-.30, -.34), high=1.15, power=11., warm=(1., .90, .74), low=(.96, .88, .72), mid=(.66, .74, .80)); FIRST = dict(sun=(.92, .10), high=.018, power=.9, warm=(1., .46, .26), sky=(.030, .060, .17), low=(.92, .44, .24), mid=(.26, .19, .28), gain=.75, glow=.6); RISE = dict(M, sun=(.80, .46), high=.070, power=4.6, warm=(1., .52, .28), sky=(.085, .17, .40), low=(1., .60, .34), mid=(.50, .44, .50), glow=.9); EVE = dict(M, sun=(-.90, .30), high=.085, power=5., warm=(1., .50, .26), sky=(.080, .14, .34), low=(1., .52, .28), mid=(.50, .38, .44)); DUSK = dict(EVE, high=.012, power=.7, sky=(.028, .052, .15), low=(.84, .36, .22), mid=(.24, .17, .27), gain=.95, glow=.5)
LIGHT = {'noon': (HOT, dict(col=(.95, .86, .70), far=420.), .55), 'shade': (dict(D, sun=(.42, -.40), high=.95), dict(col=(.93, .82, .64), far=360.), .75), 'gate': (dict(M, sun=(-.70, .40), high=.24), dict(col=(.92, .74, .56), far=2600.), .85), 'hot': (HOT, dict(col=(.98, .88, .70), far=900.), .45), 'dawn': (FIRST, dict(col=(.34, .22, .24), far=1500.), 1.75), 'permit': (RISE, dict(col=(.95, .62, .42), far=1700.), .75), 'far': (dict(M, sun=(-.78, -.52), high=.30), dict(col=(.95, .76, .54), far=1500.), .75), 'rider': (dict(M, sun=(-.90, .10), high=.34, power=8.), dict(col=(.95, .74, .50), far=520.), .80), 'evening': (EVE, dict(col=(1., .58, .36), far=900.), .85), 'gate2': (DUSK, dict(col=(.32, .20, .23), far=420.), 2.1)}
def build(bpy, ctx):
    st = R.build(bpy, ctx); G = st['G']; T = st['T']; import things as I, wear; z = lambda x, y: G(x, y) + .012; T.put(T.jar((4.0, -14.6, z(4., -14.6)), .52, 'clay', 3, 0) + I.waterskin((3.4, -14.9, z(3.4, -14.9)), 30, 1.) + I.folded((4.65, -15.0, z(4.65, -15.)), .55, .42, 3, 'dye-olive', 20, 5, .034) + T.basket((3.2, -14.2, z(3.2, -14.2)), .22, .17, 'spice-dates', 6), 'shadethings'); st['C'].add('goat2', 'stand', (), at=(7.6, -15.0, 0), face=250, ground=G, smooth=1); st['C'].add('camel', 'stand', ('halter',), at=(8.9, -10.5, 0), face=215, ground=G, smooth=1, phase=20, fur=(.78, .64, .54)); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.split('.')[0] == 'green' and 1.5 < o.location.x < 8.5 and -18 < o.location.y < -11.5]; stones(st); return st
def stones(st):
    """black stones and dry grass in front of the town"""
    import numpy as np, cast, bpy; from kit3d import prop; K, G = st['K'], st['G']; g = np.random.default_rng(12); L = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]; spots = lambda q: (-34 + q.normal() * 4.5, -98.5 + abs(q.normal()) * 6)
    for i in range(210):
        x, y = spots(g); s = .05 * 13 ** (g.random() ** 2.2)
        if math.hypot(x + 37, y + 104) < 2.6 or math.hypot(x + 36, y + 102) < 2.: continue
        m = L[i % len(L)]; K.add('lava', m, loc=(x, y, G(x, y) - s * .15), rot=(g.normal() * .4, g.normal() * .4, g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
    stage.load('cv_hills', 'cave_hills/blender.py').Grass(bpy, cast, 90, lambda q, i: spots(q), 8, G)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, G = st['K'], st['G']; x, y, z = R.TOWER
    if st['now'] != n: st['now'] = n; R.light(st, bpy, *LIGHT[n]); [setattr(o[0], 'hide_render', n != 'rider') for o in st['up'].o]; [setattr(o[0], 'hide_render', n not in ('permit', 'evening')) for o in st['over'].o]
    for e, sd, yy, k in st['doors']: e.rotation_euler.z = sd * math.pi / 2 - sd * math.radians(70 if n == 'noon' and k % 4 == 1 else 0)
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w)
    if n == 'noon': loc = aim((.9, -5.4, 1.30), (.6, -3.6, 1.42), (-.5, 14, 2.5), lens=28, fs=5.6, sharp=9.)
    if n == 'shade': loc = aim((1.7, -17.6, .85), (2.6, -17.8, .92), (5.6, -12.8, .95), lens=32, fs=3.5, sharp=5.2)
    if n == 'gate': loc = aim((66, -60, 24), (57, -55, 23), (-4, 44, 1), lens=34)
    if n == 'hot': loc = aim((-37, -104, G(-37, -104) + .62), (-36.2, -102.6, G(-36, -102.6) + .72), (0, 30, 6.), lens=38, fs=8., sharp=9.)
    if n == 'dawn': loc = aim((x + 5., y - 9, 8.6), (x + 6.2, y - 8.4, 8.8), (x + 48, y + 9, 7.6), lens=32, fs=5.6, sharp=18.)
    if n == 'permit': loc = aim((-46, -92, 17.), (-41, -86, 17.), (22, 40, 11.), lens=30)
    if n == 'far': loc = aim((-1.6, -21, 1.9), (-1.0, -26, 2.3), (6., -120, 2.6), lens=30, fs=5.6, sharp=16.)
    if n == 'rider': loc = aim((.9, .4, 1.15), (.5, 1.8, 1.3), (-.3, 15, 2.6), (-.4, 17, 4.8), lens=28, fs=4., sharp=8.)
    if n == 'evening': loc = aim((38, -46, 11.), (34, -43, 11.6), (-26, 40, 6.5), lens=34, fs=0)
    if n == 'gate2': loc = aim((-.35, -7.4, 1.42), (-.15, -5.6, 1.46), (.25, 14, 2.0), lens=30, fs=4., sharp=8.)
    R.alive(st, t, tt, loc); st['up'](tt + .5); st['over'](tt)
