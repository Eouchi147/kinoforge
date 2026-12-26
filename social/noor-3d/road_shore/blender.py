"""The coast of the Red Sea, about the year 615 (The Road, 'Across the water'): an old sewn boat waits at the edge of the water at night, half a coin a place; riders reach an empty beach; sails far out; the bow turns to a green coast at dawn.
Those who left are never shown and nothing stands for them: boats, bundles, tracks in the sand. The hunters are nameless, several together, from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('road', 'shore'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft; TV = ('turban', 'veil')
MOON = dict(sun=(.22, .92), high=.42, power=1.5, glow=0., warm=(.52, .68, 1.), sky=(.006, .012, .034)); DAWN = dict(sun=(.45, .90), high=.085, power=5., warm=(1., .52, .28), sky=(.085, .15, .34), low=(.98, .56, .34), mid=(.46, .40, .48), glow=1.3)
LIGHT = {'night': MOON, 'boat': dict(MOON, sun=(-.80, -.15), high=.80, power=1.9), 'coins': dict(MOON, sun=(-.60, .55), high=.62, power=2.2), 'hunters': dict(DAWN, sun=(.30, .95), high=.05, power=2.6, sky=(.05, .10, .26)), 'sail': DAWN, 'sail2': dict(DAWN, sun=(-.80, .42), high=.20, power=7.5, warm=(1., .68, .42), sky=(.14, .28, .56), low=(1., .74, .52), mid=(.62, .58, .58))}
EXPO = {'night': 1.55, 'boat': 2.0, 'coins': 1.5, 'hunters': .95, 'sail': .55, 'sail2': .35}; SLOPE = .052
beach = lambda x, y: -SLOPE * np.asarray(y, float) * np.where(np.asarray(y) > 0, 1.5, 1.)  # the water's edge lies along y = 0, the sea beyond
class Sea:
    """a sea of long swells with small waves on it, that runs up the sand and leaves foam"""
    def __init__(s, K, cast, T, seed=3):
        import bpy; g = np.random.default_rng(seed); s.w = [(L, a, g.normal() * .55 + (math.pi * 1.5 if L > 3 else g.uniform(0, 6.3)), g.uniform(0, 6.3)) for L, a in [(34, .10), (21, .075), (13, .050), (8.5, .034), (5.6, .022), (3.7, .014)] + [(3. * .78 ** i, .010 * .80 ** i) for i in range(12)]]
        x = np.concatenate([-np.geomspace(9.2, 2600, 150)[::-1], np.linspace(-9.1, 9.1, 330), np.geomspace(9.2, 2600, 150)]); y = np.concatenate([np.linspace(-3.4, 16, 430), np.geomspace(16.05, 3800, 260)]); s.X, s.Y = np.meshgrid(x, y); n = cast.Net('sea', .07); p = n.p; p.inputs['IOR'].default_value = 1.33; p.inputs['Base Color'].default_value = (.006, .022, .030, 1)
        q = n.n('TexNoise', noise_dimensions='4D'); q.inputs['Scale'].default_value = 1.5; q.inputs['Detail'].default_value = 7; q.inputs['Roughness'].default_value = .62; n.l(T.pos(n, 1.), q.inputs['Vector']); s.W = q.inputs['W']; n.l(n.bump(q.outputs[0], .055), p.inputs['Normal']); a = n.n('Attribute', attribute_name='foam'); f = n.noise(T.pos(n, 1.), 11., 7); m = n.n('Math', operation='MULTIPLY'); n.l(a.outputs['Fac'], m.inputs[0]); r = n.ramp(f, [(.42, (0, 0, 0)), (.60, (1, 1, 1))]); n.l(r, m.inputs[1]); c = n.n('MixRGB'); c.inputs[1].default_value = (.006, .022, .030, 1); c.inputs[2].default_value = (.62, .66, .68, 1); n.l(m.outputs[0], c.inputs[0]); n.l(c.outputs[0], p.inputs['Base Color']); v = n.n('MapRange'); v.inputs['To Min'].default_value = .07; v.inputs['To Max'].default_value = .85; n.l(m.outputs[0], v.inputs[0]); n.l(v.outputs[0], p.inputs['Roughness'])
        s.o = K.grid('sea', s.X, s.Y, 0 * s.X, n.m); s.me = s.o.data; s.f = s.me.attributes.new('foam', 'FLOAT', 'POINT')
    def h(s, X, Y, t):
        Z = 0
        for L, a, d, p in s.w: k = 2 * math.pi / L; om = math.sqrt(9.8 * k) * .92; ph = k * (X * math.cos(d) + Y * math.sin(d)) - om * t + p; Z = Z + a * (np.sin(ph) + .22 * np.sin(2 * ph + .6)) * np.clip(1 - np.hypot(X, Y) / (260 * L ** .7), 0, 1)
        return Z
    def __call__(s, t, high=1.):
        d = np.clip(-beach(0, s.Y) * -1, 0, 9); X, Y = s.X, s.Y; b = -beach(X, Y); sh = np.clip(b / .9, 0, 1); run = .085 * np.sin(t * 1.02 + .5 * np.sin(X * .35) + X * .10) + .03 * np.sin(t * 2.3 + X * .6); Z = high * s.h(X, Y, t) * (.12 + .88 * sh) + run * (1 - sh); br = np.sin(2 * math.pi * (Y / 6.5 + t * .21 + .12 * np.sin(X * .30) + .05 * np.sin(X * 1.1))); ridge = np.clip((br - .55) / .45, 0, 1) ** 2 * np.clip(Y / 3, 0, 1) * np.clip(1 - Y / 15, 0, 1); Z = Z + .16 * ridge * high
        dep = Z - beach(X, Y); foam = np.clip(1 - dep / .075, 0, 1) * (dep > -.02) * .95 + np.clip(ridge * 1.5 - .45, 0, 1) + .20 * np.clip(np.sin(2 * math.pi * (Y / 6.5 + t * .21) - .9), 0, 1) * np.clip(1 - Y / 9, 0, 1) * (Y > 0); s.me.vertices.foreach_set('co', np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)); s.f.data.foreach_set('value', np.clip(foam, 0, 1).reshape(-1).astype(np.float32)); s.me.update(); s.W.default_value = t * .55
    def at(s, x, y, t): return float(s.h(np.array(float(x)), np.array(float(y)), t))
def boat(T, wear, I, sail=1., load=True, seed=2):
    """an old ship of planks sewn together with rope, pointed at both ends, about nine metres; its bow looks to +y"""
    g = np.random.default_rng(seed); s = np.linspace(-1, 1, 90); b = 1.28 * np.clip(1 - np.abs(s) ** 2.6, 0, 1) ** .72 + .015; zk = -.42 + .75 * np.abs(s) ** 4.5; zg = .62 + .62 * np.abs(s) ** 2.6 + .10 * s; y = s * 4.6 + .30 * np.sign(s) * np.abs(s) ** 6; v = np.linspace(-1, 1, 33); P = []
    def sec(k): return np.stack([np.stack([k * b * np.sign(q) * abs(q) ** .62, y * (1 - (1 - k) * .1), zk + (1 - k) * .10 + (zg - zk - (1 - k) * .10) * abs(q) ** 1.9], -1) for q in v], 1)
    P += [wear.grid(sec(1.), 'hull', False, (1, 1)), wear.grid(sec(.945)[:, ::-1], 'hull', False, (1, 1))]
    for sd in (-1, 1):
        for q in (.34, .52, .68, .82, .93): L = np.stack([sd * 1.006 * b * q ** .62, y, zk + (zg - zk) * q ** 1.9], -1); P.append(wear.tube(L, .010, 'seam', 5)); P += [wear.tube([L[i] + [sd * .004, 0, -.030], L[i] + [sd * .016, .01, 0], L[i] + [sd * .004, 0, .030]], .0055, 'rope', 5) for i in range(4, 86, 2)]
        P.append(wear.tube(np.stack([sd * b * .99, y, zg + .015], -1), .040, 'hull', 8))
    for i in range(9): j = int(np.interp(-.78 + .195 * i, s, np.arange(90))); P.append(wear.tube([(.925 * b[j] * np.sign(q_) * abs(q_) ** .62, y[j], zk[j] + .10 + (zg[j] - zk[j] - .10) * abs(q_) ** 1.9) for q_ in np.linspace(-1, 1, 41)], .032, 'hull', 7))
    for a in (-2.7, -1.15, .55, 2.2): j = int(np.interp(a / 4.6, s, np.arange(90))); P.append(T.box((0, a, .34 + .10 * abs(a / 4)), (2 * b[j] * .82, .30, .05), 'hull'))
    P += [wear.tube([(0, .55, -.35), (.01, .58, 3.), (0, .62, 6.0)], [.082, .070, .046], 'pole', 12, uv=(1, 5)), wear.tube([(0, 4.75, zg[-1] - .3), (0, 4.98, zg[-1] + .35)], .055, 'hull', 9), wear.tube([(0, -4.75, zg[0] - .3), (0, -4.95, zg[0] + .30)], .055, 'hull', 9)]
    yd = [(-.10, 3.7, 3.3), (-.12, 1.0, 5.3), (-.08, -2.4, 7.5)]; P.append(wear.tube([mix(yd[0], yd[1], k) for k in np.linspace(0, 1, 6)] + [mix(yd[1], yd[2], k) for k in np.linspace(.15, 1, 6)], .050, 'pole', 9, uv=(1, 6)))
    for a, c in (((0, .62, 5.9), (0, 4.8, 1.15)), ((0, .62, 5.9), (0, -4.7, 1.1)), ((0, .6, 5.6), (1.22, -.5, .66)), ((0, .6, 5.6), (-1.22, -.5, .66)), ((0, .6, 5.6), (1.22, 1.5, .66)), ((0, .6, 5.6), (-1.22, 1.5, .66))): P.append(wear.tube(wear.rope(a, c, .06), .010, 'rope', 6))
    if load: P += [wear.sack((.45, 1.35, .26), (.72, .55, .46), 'hessian', 3, sag=.45), wear.sack((-.42, 1.45, .24), (.60, .50, .42), 'dye-madder', 5, sag=.5), wear.sack((-.35, -.35, .22), (.66, .52, .42), 'dye-linen', 8, sag=.45), wear.sack((.48, -.42, .20), (.50, .44, .36), 'dye-indigo', 4, sag=.5)] + T.jar((.50, -2.0, -.10), .62, 'clay', 3, 0) + T.jar((-.05, -2.1, -.12), .55, 'clay', 6, 1) + T.basket((-.55, -1.95, -.02), .24, .28, 'spice-dates', 3) + T.moved(I.waterskin((0, 0, 0), 0, 1.1), (.40, .62, .40), 80) + wear.roll((-.42, 2.45, .46), 1.0, .11, 'rug', 'rollend', (1, .1, 0), 3)
    return P
def sailcloth(t, k=1., seed=0.):
    """the big three cornered sail, full of wind"""
    U, V = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 34)); A = np.array([-.10, 3.6, 3.25]); B = np.array([-.08, -2.35, 7.35]); C = np.array([-.25, -3.9, 1.25]); D = np.array([-.12, 3.5, 2.75]); top = A + (B - A) * U[..., None]; top[..., 2] += .25 * np.sin(math.pi * U); bot = D + (C - D) * U[..., None]; P = top + (bot - top) * V[..., None]; be = np.sin(math.pi * U) ** .8 * np.sin(math.pi * V) ** .75; P[..., 0] -= k * (1.05 * be * (1 + .05 * np.sin(t * 1.7 + seed)) + .05 * np.sin(U * 9 - t * 5 + V * 4 + seed) * V * U); return P
def build(bpy, ctx):
    import cast, town as T, wear, things as I; from kit3d import Kit, tile, prop; K = Kit(bpy); I.mats(); bpy.context.scene.cycles.transparent_max_bounces = 48; M = stage.load('cv', 'alive_caravan/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); g = np.random.default_rng(6); st = dict(K=K, T=T, M=M, ns=ns, now=None, sky=M.heaven(**DAWN), wear=wear)
    T._t['hull'] = tile(K, 'hull', 'weathered_planks' if os.path.isdir(f'{stage.N3}/assets/weathered_planks') else 'dark_wood', 1.1, '#a87a55', bump=1.4); x = cast.Net('seam', .9); x.p.inputs['Base Color'].default_value = (.045, .028, .018, 1); T._t['seam'] = x.m
    # the beach: dry sand, darker and smoother where the water has just been
    x = cast.Net('beachsand', .92); p = T.pos; c = x.ramp(x.noise(p(x, 1.), .7, 5), [(.3, (.50, .36, .23)), (.7, (.64, .48, .32))]); c = x.mul(c, x.ramp(x.noise(p(x, 1.), 420, 2), [(.35, (.80, .76, .72)), (.65, (1.12, 1.10, 1.08))])); q = x.n('SeparateXYZ'); x.l(x.n('NewGeometry').outputs['Position'], q.inputs[0]); wt = x.ramp(q.outputs[2], [(.0, (.36, .32, .30)), (.13, (.40, .36, .34)), (.20, (1, 1, 1))]); c = x.mul(c, wt); x.l(c, x.p.inputs['Base Color']); r = x.ramp(q.outputs[2], [(.08, (.20,) * 3), (.19, (.92,) * 3)]); x.l(r, x.p.inputs['Roughness']); x.l(x.bump(x.noise(p(x, 1.), 260, 3), .0020, 1.), x.p.inputs['Normal'])
    f = lambda X, Y: beach(X, Y) + (.10 * T.nz(np.asarray(X, float) * .22, np.asarray(Y, float) * .22, 5) + .035 * T.nz(np.asarray(X, float) * .9, np.asarray(Y, float) * .9, 7)) * np.clip(-np.asarray(Y, float) / 5 - .15, 0, 1) + np.clip((-np.asarray(Y, float) - 16) / 30, 0, 1) * 3.2 * (1 + T.nz(np.asarray(X, float) * .05, np.asarray(Y, float) * .05, 4)); gz = lambda a, b: float(f(a, b)); st['gz'] = gz
    sd = stage.load('sd', 'cave_sand/blender.py'); a = np.concatenate([-np.geomspace(7.03, 900, 200)[::-1], np.linspace(-7, 7, 760), np.geomspace(7.03, 900, 200)]); b = np.concatenate([-np.geomspace(14.02, 900, 160)[::-1], np.linspace(-14, 4, 980), np.geomspace(4.05, 40, 40)]); X, Y = np.meshgrid(a, b); Z = f(X, Y); L = []
    for w_, x0 in ((0, -.6), (1, .1), (2, .75), (3, 1.35), (4, -1.3)):  # tracks that end at the water
        yy = -13.8
        for i in range(24): L.append((x0 + .28 * math.sin(yy * .4 + w_) + (.11 if i % 2 else -.11), yy, math.pi / 2 + g.normal() * .1, .27 if w_ < 3 else .24, i % 2)); yy += .60 + g.normal() * .03
    Z = sd.press(X, Y, Z, [l for l in L if l[1] < -.9], .026); K.grid('beach', X, Y, Z, x.m); st['sea'] = Sea(K, cast, T); st['hl'] = stage.hills(700., 5200., .9, 21, (.50, .54, .38)); st['hl'].visible_shadow = False
    for i in range(130):  # shells, stones, dry weed along the line of the last tide
        m = prop(K, ['namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09'][i % 3]); xx, yy = g.normal() * 9, -1.6 + g.normal() * .45 if i % 3 else g.uniform(-13, -2); s = .02 * 9 ** (g.random() ** 2.4)
        if m and not (abs(xx) < 1.6 and s > .05): K.add('stone', m, loc=(xx, yy, gz(xx, yy) - s * .2), rot=(0, 0, g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
    Gr = stage.load('hills_', 'cave_hills/blender.py').Grass; st['gr'] = Gr(bpy, cast, 700, lambda q, i: (q.normal() * 16, -15 - abs(q.normal()) * 7), 4, gz)
    st['B'] = []
    for i, (x_, y_, deg, k, sl) in enumerate(((1.55, 2.5, 12, 1., False), (14, 118, -28, 1.35, True), (-22, 176, -20, 1.35, True), (40, 260, -24, 1.35, True), (0, 0, 0, 1., True))):  # the first waits at the beach, three are far out, the last one is ours
        e = K.empty('boat', (x_, y_, 0)); o = T.put(boat(T, wear, I, 1., i in (0, 4), 2 + i), 'ship'); o.parent = e; e.scale = (k,) * 3; e.rotation_euler.z = math.radians(deg); so = None
        if sl: so = T.put([wear.grid(sailcloth(0., 1., i), 'dye-linen', False, (3, 3))], 'sail'); so.parent = e
        else: so = T.put([wear.sack((0, 0, 0), (.30, 3.4, .30), 'dye-linen', 4, sag=.2, e=.7)] + [wear.tube([(.155 * math.cos(b_), y__, .155 * math.sin(b_)) for b_ in np.linspace(0, 6.3, 14)], .011, 'rope', 5) for y__ in np.linspace(-1.4, 1.4, 7)], 'furled'); so.parent = e; so.location = (-.16, .2, 5.72); so.rotation_euler.x = math.radians(-34)
        st['B'].append(dict(e=e, o=o, s=so, at=(x_, y_), deg=deg, k=k, i=i))
    # a plank from the boat to the sand, a rope to a stake, the price of a place
    P = [wear.tube([(1.20, -.25, gz(1.2, -.3) + .05), (1.35, .2, .22)], .02, 'pole', 6)]; sx, sy = -.85, -2.1; P = [wear.tube([(sx, sy, gz(sx, sy) - .3), (sx - .05, sy - .10, gz(sx, sy) + .55)], .045, 'pole', 9), *[wear.tube([(sx - .03 + .062 * math.cos(b_), sy - .06 + .062 * math.sin(b_), gz(sx, sy) + .34 + .016 * k) for b_ in np.linspace(0, 6.3, 14)], .011, 'rope', 6) for k in range(4)]]; st['stake'] = T.put(P, 'stake'); st['line'] = None; st['sk'] = (sx - .03, sy - .06, gz(sx, sy) + .37)
    cx, cy = .95, -1.75; cz = gz(cx, cy); st['c'] = (cx, cy, cz); P = [T.box((cx, cy, cz + .16), (.86, .36, .045), 'hull'), wear.sack((cx - .32, cy, cz + .05), (.22, .32, .20), 'hull', 3, sag=0, e=.3), wear.sack((cx + .32, cy, cz + .05), (.22, .32, .20), 'hull', 4, sag=0, e=.3)] + I.pouch((cx - .17, cy + .05, cz + .184), 1.05, 'hide3', 'madder', 4, 20); st['bench'] = T.put(P, 'bench'); st['co'] = []
    for i in range(8): o = T.put(I.coins((0, 0, 0), 1, .001, i, ('silver', 'coin') if i % 3 else ('coin', 'coin')), 'coin'); st['co'].append((o, cx + .06 + .052 * (i % 4) + g.normal() * .006, cy - .06 + .075 * (i // 4) + g.normal() * .006, .15 + .27 * i))
    st['lamp'] = ns.Lamp(K, (cx + .33, cy + .06, cz + .184), 9., 2, 1.15, 3.6)
    # those who come too late
    C = cast.Cast(); st['C'] = C; D = ['wool', 'rust', 'indigo', 'sand', 'olive', 'grey', 'madder']
    for i, (w_, mv, x_, y_, fc, go) in enumerate((('man', 'm_walk_neutral', -2.4, -7.6, 176, True), ('elder', 'm_walk_stroll_01', -1.1, -8.6, 182, True), ('man', 'm_walk_slow_01', .9, -7.0, 180, True), ('elder', 'm_idle_look_around_01', 2.6, -3.2, 168, False), ('man', 'm_gestic_listen_neutral_01', 3.5, -3.0, 190, False), ('man', 'm_gestic_talk_neutral_01', -3.6, -3.4, 160, False), ('horse', 'stand', 4.9, -5.6, 150, False), ('horse2', 'stand', 6.3, -4.6, 170, False), ('horse', 'walk', -5.2, -8.6, 172, True), ('horse2', 'stand', -6.4, -5.2, 200, False))):
        C.add(w_, mv, () if 'horse' in w_ else TV + (('spear',) if go else ()), at=(x_, y_, 0), face=fc, go=go, phase=i * 9, ground=gz, smooth=1, **({} if 'horse' in w_ else dict(robe=D[i % 7], head=D[(i + 3) % 7], robes=float(i % 2), cloak=mv in ('m_gestic_listen_neutral_01', 'm_idle_look_around_01', 'm_walk_slow_01') and w_ != 'elder', mantle='brown')))
    st['dv'] = stage.load('mk', 'alive_market/set.py').Doves(7, (-6, 26, 4.5), (9, 40, 6.), 5., 1.6, 1.3, 6); st['cam'] = K.cam(30, 4.); return st
def cam(n, u, st):
    gz = st['gz']
    if n == 'night': return dict(a=(-3.6, -8.6, gz(-3.6, -8.6) + 1.35), b=(-2.7, -7.7, gz(-2.7, -7.7) + 1.35), to=(1.7, 3.0, 1.75), lens=27, fs=5.6, sharp=9.)
    if n == 'boat': return dict(a=(-1.55, -1.6, 1.55), b=(-1.35, -.9, 1.75), to=(1.6, 2.6, .85), lens=28, fs=4., sharp=4.)
    if n == 'coins': c = st['c']; return dict(a=(c[0] - .20, c[1] - .74, c[2] + .56), b=(c[0] - .06, c[1] - .66, c[2] + .50), to=(c[0] + .08, c[1] + .02, c[2] + .19), lens=40, fs=2.8)
    if n == 'hunters': return dict(a=(1.7, -13.4, gz(1.7, -13.4) + 1.45), b=(1.1, -12.2, gz(1.1, -12.2) + 1.55), to=(-.2, 6, .95), lens=30, fs=4., sharp=6.)
    if n == 'sail': return dict(a=(-9.5, -5.0, 2.6), b=(-8.6, -4.4, 3.1), to=(4, 118, 4.2), lens=42, fs=0)
    return dict(a=(.55, -2.85, 1.42), b=(.42, -2.35, 1.46), to=(-.55, 9., 2.05), lens=24, fs=5.6, sharp=6.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt, T = q['name'], q['u'], q['t'], st['T']; dark = n in ('night', 'boat', 'coins'); sea = st['sea']; far = n == 'sail2'
    if st['now'] != n:
        st['now'] = n; st['sky'] = st['M'].heaven(old=st['sky'], **LIGHT[n]); w = st['sky']['w']; T.haze(col=(.030, .040, .066) if dark else (.62, .46, .40) if n != 'sail2' else (.92, .74, .58), far=1500. if dark else 2600., most=.82, power=1. if dark else .92); T.finish(); bpy.context.scene.view_settings.exposure = EXPO[n]
        if dark: st['ns'].night(bpy, w); mount.stars(bpy, w, k=.9, rot=mount.milky(74, 30, 38))
        on = {'night': (0,), 'boat': (0,), 'coins': (0,), 'hunters': (3,), 'sail': (1, 2, 3), 'sail2': (4,)}[n]
        for b in st['B']: b['o'].hide_render = b['s'].hide_render = b['i'] not in on
        [setattr(a['o'], 'hide_render', n != 'hunters') for a in st['C'].actors]; st['stake'].hide_render = n not in ('night', 'boat'); st['bench'].hide_render = n not in ('night', 'coins', 'boat'); st['lamp'].l.hide_render = st['lamp'].f.hide_render = n not in ('coins', 'night', 'boat'); [setattr(c[0], 'hide_render', n != 'coins') for c in st['co']]
        for o in bpy.data.objects:
            if o.name.split('.')[0] in ('beach', 'stone', 'tuft'): o.hide_render = far
            if o.name.startswith('siraj'): o.hide_render = n not in ('coins', 'night', 'boat')
        [setattr(o[0], 'hide_render', n not in ('sail', 'sail2')) for o in st['dv'].o]; st['hl'].hide_render = not far; st['hl'].location = (0, 0, -6)
    T0 = t + 20; c = cam(n, u, st)
    for b in st['B']:
        if b['o'].hide_render: continue
        x, y = b['at']; v = 1.1 * tt if b['i'] else 0; a = math.radians(b['deg']); x, y = (x - math.sin(a) * v, y + math.cos(a) * v) if b['i'] in (1, 2, 3) else (x, y); X_ = [sea.at(x + dx, y + dy, T0) if b['i'] else .035 * math.sin(T0 * 1.02 + dx * .1) + (.03 * math.sin(T0 * .8 + dy)) for dx, dy in ((0, 0), (0, 3), (0, -3), (1, 0), (-1, 0))]; k = 1.6 if b['i'] == 4 else 1.
        e = b['e']; e.location = (x, y, X_[0] * k + (.30 if b['i'] == 0 else .12)); e.rotation_euler = (math.atan2((X_[1] - X_[2]) * k, 6.) + (.03 if b['i'] == 0 else 0), -math.atan2((X_[3] - X_[4]) * k, 2.) * .7 + (.035 * math.sin(T0 * .9) if b['i'] else .02 * math.sin(T0 * 1.1)) + (.05 if b['i'] in (1, 2, 3) else 0), a)
        if b['i']: b['s'].data.vertices.foreach_set('co', sailcloth(T0, 1., b['i']).reshape(-1).astype(np.float32)); b['s'].data.update()
    if n == 'sail2':  # we stand on board: the picture moves with the ship, half as much
        e = st['B'][4]['e']; import mathutils; bpy.context.view_layer.update(); m = e.matrix_basis; ident = mathutils.Matrix.Translation(e.location); k = lambda p: tuple(ident @ mathutils.Vector(p) * .35 + m @ mathutils.Vector(p) * .65); c['a'], c['b'] = k(c['a']), k(c['b'])
    loc = stage.aim(st['K'], st['cam'], u, **c); cd = st['cam'].data; cd.clip_end = 9000; cd.clip_start = .03; sea(T0, 1.6 if far else 1.)
    if n == 'sail2': st['cam'].rotation_euler.z += .010 * math.sin(T0 * .7)
    st['gr'](t); st['C'].set(tt + .5); st['dv'](tt + 1.); st['lamp'](t)
    if st['line']: bpy.data.objects.remove(st['line']); st['line'] = None
    if n in ('night', 'boat'):
        import mathutils; bpy.context.view_layer.update(); p = st['B'][0]['e'].matrix_basis @ mathutils.Vector((-.35, -4.2, 1.0)); st['line'] = T.put([st['wear'].tube(st['wear'].rope(st['sk'], tuple(p), .10), .013, 'rope', 7)], 'line')
    if n == 'coins':
        z = st['c'][2] + .1835
        for o, x, y, a in st['co']: h = max(0., .30 - 4.9 * max(0, tt - a) ** 2); w = max(0, 1 - (tt - a - .247) / .5); o.location = (x, y, z + (h if tt > a else 9) + (.004 * w * abs(math.sin(tt * 40)) if h <= 0 else 0)); o.rotation_euler = ((tt - a) * 11, .3, x * 90) if h > 0 else (.16 * w * math.sin(tt * 43), .16 * w * math.cos(tt * 39), x * 90)
