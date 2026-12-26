"""The wells of Badr in the first Ramadan: seventy camels rest under the palms, the water basin is full, the cooking fires smoke (the trailer, 'three hundred tired people'; The Wells of Badr).
The people of this camp are Companions: nobody is shown, not even far away or as a shadow. The shelter of palm branches at dusk is seen from far off, dark and empty, with no light in it."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='camp', dur=2.0), dict(name='rows', dur=1.75), dict(name='shelter', dur=3.9)]
SETTINGS = {'samples': 28, 'look': 'AgX - Medium High Contrast', 'exposure': .1, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
LATE = dict(sun=(.62, .78), high=.24, power=8.5, warm=(1., .66, .38)); DUSK = dict(sun=(.30, .95), high=.035, power=1.0, warm=(1., .42, .20), sky=(.018, .045, .15), low=(1., .36, .10), mid=(.30, .17, .27), gain=.55, glow=.9)
AIR = {'late': dict(col=(1., .66, .40), far=300., most=.84, power=.95), 'dusk': dict(col=(.36, .15, .13), far=620., most=.78, power=.27)}
BASIN = (0., 0.); WELL = (3.6, 2.6); SHELTER = (9., 88.)
def load(name, path): s = importlib.util.spec_from_file_location(name, os.path.join(H, '..', path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def _g(x, y):
    import town as T
    x, y = np.asarray(x, float), np.asarray(y, float); far = np.clip((np.hypot(x, y - 25) - 60) / 90, 0, 1); rise = np.exp(-(((x - SHELTER[0]) / 26) ** 2 + ((y - SHELTER[1] - 4) / 17) ** 2) ** 1.3)
    return .30 * T.nz(x * .03 + 5, y * .03, 4) + .05 * T.nz(x * .4, y * .4, 6) + far * 3.0 * (T.nz(x * .012, y * .012 + 3, 5) + .3) + 5.2 * rise
def ground(x, y): return float(_g(x, y))
class Palms:
    """date palms that move in the wind; the near ones have a mesh of their own"""
    def __init__(s, K, P):
        s.b = load('rp', 'r_palms/blender.py'); m = [K.mat('ptrunk', '#6d5540', .95, bump=(9, .8, .03)), K.mat('pleaf', '#5b7436', .55), K.mat('pdry', '#a4854f', .9)]; K.mat('date', '#a8662a', .4); M = {}; s.o = []; s.live = []
        for i, (x, y, h, near) in enumerate(P):
            q = (round(h, 1), i % 3); me = M.get(q) or s.b.palm(K, 'palm%d' % i, h, i % 3 + 3, *m); M[q] = me; me = me.copy() if near else me; o = K.add('palm', me, loc=(x, y, ground(x, y) - .1)); o.rotation_euler.z = i * 2.1; s.o.append((o, i))
            if near: v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); r = np.hypot(v[:, 0], v[:, 1]); s.live.append((me, v, np.clip((r - .3) / 3., 0, 1) ** 1.4 * np.clip((v[:, 2] - h * .5) / 1.5, 0, 1), np.arctan2(v[:, 1], v[:, 0]), i))
    def __call__(s, t, cam=None):
        for o, i in s.o: o.rotation_euler.x = .010 * math.sin(t * .9 + i); o.rotation_euler.y = .012 * math.sin(t * .7 + i * 2)
        for me, v, k, a, i in s.live:
            w = .13 * np.sin(t * 2.1 + a * 3 + i) + .07 * np.sin(t * 4.7 + a * 7 + i * 2) + .10 * math.sin(t * .8 + i); q = v.copy(); q[:, 2] += k * w; q[:, 0] += k * (.10 + w * .5); me.vertices.foreach_set('co', q.reshape(-1).astype(np.float32)); me.update()
def basin(K, T, cast, at):
    """a low ring of stones and mud, full of water"""
    import wear; g = np.random.default_rng(4); a = np.linspace(0, 2 * math.pi, 160, endpoint=False); rx, ry = 1.75 * (1 + .04 * np.sin(3 * a)), 1.15 * (1 + .05 * np.sin(2 * a + 1)); z = ground(*at); prof = [(.42, -.2), (.36, .18), (.27, .36), (.13, .43), (-.01, .40), (-.08, .26), (-.11, -.05)]
    P = np.array([np.stack([(rx + d) * np.cos(a), (ry + d) * np.sin(a), np.full(160, h) + .030 * T.nz(a * 6 + 2, np.full(160, d * 3), 3) * (h > 0)], -1) for d, h in prof]); T.put([wear.grid(P, 'stones', True, (12, 1))], 'basin', (*at, z)); from kit3d import prop
    for i in range(34):
        m = prop(K, ['namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09'][i % 3]); q = i / 34 * 6.283 + g.normal() * .05; s = g.uniform(.20, .36) / max(m['size']); K.add('rim', m, loc=(at[0] + (1.75 + .22) * math.cos(q), at[1] + (1.15 + .22) * math.sin(q), z + .20 + .12 * g.random()), rot=(g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(0, 6))).scale = (s,) * 3
    x = cast.Net('water', .03); x.p.inputs['Base Color'].default_value = (.020, .030, .026, 1); x.p.inputs['Specular IOR Level'].default_value = .5; x.p.inputs['IOR'].default_value = 1.33; n = x.n('TexNoise', noise_dimensions='4D'); n.name = 'w'; n.inputs['Scale'].default_value = 5.; n.inputs['Detail'].default_value = 2; x.l(T.pos(x, 1.), n.inputs['Vector']); x.l(x.bump(n.outputs[0], .02, .5), x.p.inputs['Normal']); r = np.linspace(0, 1, 8); W = K.grid('water', at[0] + r[:, None] * 1.76 * np.cos(np.r_[a, a[:1]]), at[1] + r[:, None] * 1.17 * np.sin(np.r_[a, a[:1]]), np.full((8, 161), z + .27), x.m); return lambda t, cam=None: setattr(n.inputs['W'], 'default_value', t * .9)
def well(K, T, at):
    """the mouth of the well, two forked posts with a worn beam, the rope and the leather bucket that drips"""
    import wear; from kit3d import prop; g = np.random.default_rng(9); z = ground(*at); a = np.linspace(0, 2 * math.pi, 60, endpoint=False); prof = [(.98, -.1), (.95, .34), (.86, .46), (.72, .46), (.66, .36), (.64, -1.6)]; T.put([wear.grid(np.array([np.stack([r * np.cos(a), r * np.sin(a), np.full(60, h)], -1) for r, h in prof]), 'stones', True, (8, 2))], 'well', (*at, z))
    for i in range(30): m = prop(K, ['namaqualand_boulder_02', 'rock_09', 'namaqualand_boulder_05'][i % 3]); q = i / 15 * math.pi + g.normal() * .06; s = g.uniform(.24, .38) / max(m['size']); K.add('rim', m, loc=(at[0] + .90 * math.cos(q), at[1] + .90 * math.sin(q), z + (.36 if i < 15 else .12)), rot=(g.uniform(-.4, .4), g.uniform(-.4, .4), g.uniform(0, 6))).scale = (s,) * 3
    p = [wear.tube([(s * 1.02, 0, -.2), (s * 1.0, .02, 1.0), (s * .98, 0, 1.92)], [.085, .075, .065], 'pole', 10, uv=(1, 2)) for s in (-1, 1)] + [wear.tube([(s * .98, 0, 1.86), (s * .98 + k * .13, 0, 2.10)], [.05, .035], 'pole', 8, uv=(1, 1)) for s in (-1, 1) for k in (-1, 1)] + [wear.tube([(-1.16, 0, 1.97), (0, .01, 1.99), (1.16, 0, 1.97)], .058, 'pole', 10, uv=(1, 3))]; T.put(p, 'frame', (*at, z), .5)
    B = K.empty('bucket', (*at, z)); B.rotation_euler.z = .5; o = T.put([wear.tube([(0, 0, 2.04), (.004, 0, 1.4), (0, 0, .98)], .013, 'rope', 7), *[wear.tube([(.17 * math.cos(q), .17 * math.sin(q), .74), (0, 0, .98)], .008, 'rope', 6) for q in (0, 2.1, 4.2)], wear.grid(np.array([np.stack([r * (1 + .05 * np.sin(3 * a)) * np.cos(a), r * np.sin(a), np.full(60, h)], -1) for r, h in ((.01, .44), (.11, .45), (.17, .53), (.185, .66), (.175, .76), (.160, .755), (.165, .66))]), 'leather', True, (2, 1))], 'rope'); o.parent = B; D = [K.add('drop', T.put([wear.grid(np.array([np.stack([.007 * math.sin(v) * np.cos(a[::6]), .007 * math.sin(v) * np.sin(a[::6]), np.full(10, .010 * math.cos(v))], -1) for v in np.linspace(.01, 3.13, 7)]), 'water', True)], 'd').data, par=B) for _ in range(3)]
    def f(t, cam=None):
        B.rotation_euler.x = 0; o.rotation_euler.z = .3 * math.sin(t * .8); s = .02 * math.sin(t * 1.7); o.location = (s, 0, 0)
        for i, d in enumerate(D): u = (t * 1.1 + i / 3) % 1; d.location = (s, 0, .44 - 2.4 * u * u); d.hide_render = u > .8
    return f
def shelter(T, at):
    """four palm trunks with beams, thatched on top and at the back with palm branches; open toward us, dark, empty"""
    import wear; g = np.random.default_rng(3); z = ground(*at); P = [wear.tube([(x, y, -.3), (x + g.normal() * .04, y, 1.2), (x, y, 2.35)], [.12, .10, .095], 'pole', 10, uv=(1, 3)) for x in (-1.7, 1.7) for y in (-1.2, 1.2)] + [wear.tube([(-2.0, y, 2.38), (0, y, 2.36), (2.0, y, 2.38)], .075, 'pole', 9, uv=(1, 3)) for y in (-1.2, 1.2)]; S = [T.put(P, 'posts', (*at, z), -.25)]; L = []
    def frond(p, d, up, l, droop):  # a palm branch: a rib with narrow leaves on both sides
        d = np.array(d, float) / np.linalg.norm(d); s = np.linspace(0, 1, 16); c = np.array(p) + d * (s * l)[:, None] - np.array([0, 0, droop]) * (s ** 2)[:, None]; sd = np.cross(d, up); sd /= np.linalg.norm(sd); L.append(wear.tube(c, .014 * (1.1 - s * .8), 'mat', 4)); v = []; f = []
        for i in range(1, 16):
            for q in (-1, 1):
                w = .34 * math.sin(math.pi * (.18 + .72 * i / 16)); e = c[i] + sd * q * w + d * w * .75 - np.array([0, 0, .10 * w + .05 * g.random()]); j = len(v); v += [c[i] - d * .022, c[i] + d * .022, e]; f.append((j, j + 1, j + 2))
        L.append((np.array(v), f, [(0, 0)] * (3 * len(f)), 'dryleaf'))
    for i in range(64): x = -2.1 + 4.2 * i / 63 + g.normal() * .05; frond((x, -1.75 + g.normal() * .12, 2.46 + .10 * g.random()), (g.normal() * .10, 1, .02), (0, 0, 1), 3.5 + g.normal() * .15, .28) if i % 2 else frond((x, 1.75, 2.48 + .10 * g.random()), (g.normal() * .10, -1, .02), (0, 0, 1), 3.5, .28)
    for i in range(34): x = -1.95 + 3.9 * i / 33; frond((x, 1.32, 2.4), (g.normal() * .08, .05, -1), (0, 1, 0), 2.45, .0)
    o = T.put(L, 'thatch', (*at, z), -.25, smooth=False); v = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); k = np.clip(np.abs(v[:, 1]) - 1.2, 0, 1) * (v[:, 2] > 2.0)
    def f(t, cam=None): q = v.copy(); q[:, 2] += k * (.12 * np.sin(t * 3.1 + v[:, 0] * 2.3) + .07 * np.sin(t * 6.3 + v[:, 0] * 5)); o.data.vertices.foreach_set('co', q.reshape(-1)); o.data.update()
    return f
def goods(K, T, g, at, deg, i):
    """what tired travellers put down beside their camel: a saddle, a bag, a rolled mat, a water skin on three sticks"""
    import wear; x, y = at; z = ground(x, y); P = [wear.sack((0, 0, .17), (.62, .42, .34), ['hessian', 'hessian2', 'hide'][i % 3], i, sag=.5), wear.tube([(-.55, .52, .10), (0, .50 + g.normal() * .03, .11), (.55, .52, .10)], .095, ['rug', 'mat', 'blanket', 'mat'][i % 4], 12, squash=1., uv=(1, 2))]
    if i % 2: P += [wear.tube([(.95 + .42 * math.cos(q), .1 + .42 * math.sin(q), 0), (.95 - .05 * math.cos(q), .1 - .05 * math.sin(q), 1.22)], .017, 'pole', 6, uv=(1, 2)) for q in (0, 2.1, 4.2)] + [wear.tube([(.95, .1, 1.12), (.95, .1, .98)], .008, 'rope', 5), wear.sack((.95, .1, .70), (.25, .20, .56), 'hide2', i, sag=.9)]
    if i % 3 == 0: P += T.jar((-.75, .1, 0), .44, 'clay', i, 1)
    if i % 3 == 1: P += T.basket((-.62, -.1, 0), .19, .20, 'spice-dates', i)
    T.put(T.moved(P, (0, 0, 0), deg), 'goods', (x, y, z))
def build(bpy, ctx):
    cv = load('cv', 'alive_caravan/set.py'); mk = load('mk', 'alive_market/set.py'); nt = load('nt', 'alive_night/blender.py'); import cast, town as T, wear
    from kit3d import Kit, prop
    bpy.context.scene.cycles.transparent_max_bounces = 64; K = Kit(bpy); C = cast.Cast(); g = np.random.default_rng(6); S = []; bpy_, W_ = bpy, cast.Net('dryleaf', .8); W_.p.inputs['Base Color'].default_value = (.20, .16, .065, 1); T._t['dryleaf'] = W_.m
    a = np.concatenate([-np.geomspace(34, 900, 70)[::-1], np.linspace(-33, 33, 330), np.geomspace(34, 900, 70)]); b = np.concatenate([-np.geomspace(1, 300, 60)[::-1] - 14, np.linspace(-14, 60, 420), np.geomspace(60.4, 1100, 200)]); X, Y = np.meshgrid(a, b); tr = np.clip(1.25 - np.hypot(X / 13, (Y - 6) / 15), 0, 1); o = K.grid('land', X, Y, _g(X, Y), cv.sand()); at = o.data.attributes.new('trail', 'FLOAT', 'POINT'); at.data.foreach_set('value', tr.reshape(-1).astype(np.float32)); h = mk.hills(8, 260., 3400.); h.scale.z = .55; h.location = (0, 40, -5)
    S.append(basin(K, T, cast, BASIN)); S.append(well(K, T, WELL)); S.append(shelter(T, SHELTER)); S.append(Palms(K, [(-5.2, 6.5, 7.0, 1), (7.8, 6.2, 8.2, 1), (9.6, 9.4, 6.2, 0), (-9.5, 12.5, 8.6, 0), (-11.8, 17.5, 6.8, 0), (15.5, 21, 8.0, 0), (17.6, 24, 6.4, 0), (-17, 28, 7.6, 0), (-3.5, 34, 7.8, 0), (24, 38, 8.4, 0), (-25, 41, 7.2, 0), (-22, 38, 6.0, 0), (32, 52, 7.4, 0), (-6, 58, 7.0, 0), (1.5, 93, 7.6, 0), (17.5, 95, 8.8, 0), (20.5, 91, 6.4, 0)]))
    fur = [(1, 1, 1), (.78, .64, .54), (1.22, 1.16, 1.06), (.52, .42, .36), (.95, .80, .66)]; used = [(*BASIN, 3.2), (*WELL, 2.0)]; n = 0
    for x, y, mv, f in ((-2.9, 1.7, 'stand', 118), (-1.4, 3.1, 'stand', 160), (6.4, 4.4, 'low', 250)): C.add('camel', mv, ('halter',), at=(x, y, 0), face=f, ground=ground, phase=n * 23, fur=fur[n % 5]); used.append((x, y, 2.)); n += 1
    for k in range(4000):  # the rest of the seventy, lying in loose groups, some standing
        if n >= 70: break
        c = [(-8, 10), (6, 13), (-2, 20), (13, 25), (-14, 30), (4, 38), (20, 40)][n % 7]; x, y = c[0] + g.normal() * 4.2, c[1] + g.normal() * 3.4
        if any(math.hypot(x - u, y - v) < r + 1.35 for u, v, r in used) or y < 5.5 or abs(x - .9) < 1.5 and y < 17 or 17 < y < 27 and abs(x - .4) < 2.2: continue
        f = 215 + 40 * (n % 7 % 2) + g.normal() * 22; C.add('camel', 'stand' if n % 4 == 0 else 'low', ('halter',) if n % 3 else ('halter', 'ride'), at=(x, y, 0), face=f, ground=ground, phase=int(g.integers(12)) * 12, fur=fur[n % 5], smooth=1 if y < 17 else 0); used.append((x, y, 1.5)); n += 1
        if n % 2 and y < 36: q = math.radians(f); goods(K, T, g, (x + 1.55 * math.cos(q), y + 1.55 * math.sin(q)), g.uniform(0, 360), n)
    for x, y, f in ((9.0, 8.2, 200), (10.9, 8.6, 170)): C.add(['horse', 'horse2'][x > 10], 'stand', (), at=(x, y, 0), face=f, ground=ground, phase=30)
    F = [(4.6, 10.4), (-7.0, 15.6), (9.2, 18.0), (-1.0, 27.0), (15.0, 31.0), (-14.5, 23.5), (6.5, 44.0), (-9.0, 36.0), (-3.4, 24.0), (10.5, 52), (0, 55), (17, 60), (-8, 62), (4.5, 66), (24, 49), (13, 72)]; fires = []
    for i, (x, y) in enumerate(F):
        z = ground(x, y); fires.append(nt.Fire(bpy, T, (x, y, z), 26, .24, i)); fires[-1].t = [(m_, o_, h_ * .55, p_, w_ * .8) for m_, o_, h_, p_, w_ in fires[-1].t]; [K.add('hearth', prop(K, 'rock_09'), loc=(x + .36 * math.cos(q), y + .36 * math.sin(q), z + .06), rot=(q, .3, q)).__setattr__('scale', (.24 / max(prop(K, 'rock_09')['size']),) * 3) for q in np.linspace(0, 6.28, 4)[:-1]]; T.put(T.jar((0, 0, .20), .30, 'iron', i, 1), 'pot', (x, y, z)); f, o = T.smoke(None, (x, y, z + .3), h=6.5, r=.55, dens=.34, col=(.92, .66, .44), seed=i); S.append(f)
    S += fires; RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]; SH = [m for m in (prop(K, q) for q in ('wild_rooibos_bush', 'shrub_03')) if m]
    for i in range(1500):
        x, y = g.normal() * 34, g.uniform(-6, 150); bush = i % 5 == 0; m = (SH if bush else RK)[i % 2]; s = (g.uniform(.4, 1.0) if bush else .04 * 18 ** (g.random() ** 3)) / max(m['size'])
        if any(math.hypot(x - u, y - v) < r + .3 for u, v, r in used) or bush and y < 9 and abs(x) < 6: continue
        K.add('bush' if bush else 'stone', m, loc=(x, y, ground(x, y) - (0 if bush else s * m['size'][2] * .3)), rot=(0, 0, g.uniform(0, 6.3))).scale = (s,) * 3
    for i in range(5): q = 2.3 + i * .27 + .16 * (i % 2); C.add('sparrow', 'rest', (), at=(1.92 * math.cos(q), 1.32 * math.sin(q), ground(*BASIN) + .47), face=g.uniform(0, 360), size=.80)
    st = dict(K=K, C=C, S=S, cv=cv, T=T, cam=K.cam(32, 4.), sky=cv.heaven(**LATE), now='late', fires=fires, smoke=[m for m in bpy.data.materials if m.name.startswith('smoke')]); T.haze(**AIR['late']); T.finish(); print('camels', n, flush=True); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; name = q['name']; T = st['T']; mix = lambda a, b, k=None: tuple(p + (r - p) * (u if k is None else k) for p, r in zip(a, b)); now = 'dusk' if name == 'shelter' else 'late'
    if st['now'] != now:
        st['now'] = now; st['sky'] = st['cv'].heaven(old=st['sky'], **(DUSK if now == 'dusk' else LATE)); T.haze(**AIR[now]); T.finish()
        for m in st['smoke']: [setattr(n.inputs[0], 'default_value', (*((.16, .10, .10) if now == 'dusk' else (.92, .66, .44)), 1)) for n in m.node_tree.nodes if n.type == 'EMISSION']
    bpy.context.scene.view_settings.exposure = 1.0 if now == 'dusk' else .1; z = ground(0, 0)
    if name == 'camp': loc, to, lens, fs, sharp = mix((-1.9, -3.5, z + .86), (-1.0, -3.3, z + .98)), mix((1.1, 6., z + 1.0), (1.3, 6., z + 1.15)), 27, 5.6, 6.5
    elif name == 'rows': loc, to, lens, fs, sharp = mix((-3.5, 4.5, z + 3.6), (-2.6, 4.9, z + 3.9)), mix((1.5, 24, z + .2), (2., 24, z + .4)), 34, 6.3, 15
    else: loc, to, lens, fs, sharp = mix((.2, 18.0, ground(.2, 18) + 1.5), (.5, 20.4, ground(.5, 20.4) + 1.9)), (SHELTER[0] - 1.6, SHELTER[1], ground(*SHELTER) + .6), 56, 4., 60
    for f in st['fires']: f.p = 70 if now == 'dusk' else 26
    c = st['cam']; st['K'].look(c, loc, to); c.data.lens = lens; c.data.dof.aperture_fstop = fs; c.data.dof.focus_distance = sharp; c.data.clip_end = 6000; st['C'].set(t + 3)
    for f in st['S']: f(t + 2, loc)
