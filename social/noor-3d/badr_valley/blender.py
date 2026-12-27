"""The sandy valley beside the wells (The Wells of Badr, 'It is Friday morning'): the empty valley at sunrise, dust between the lines, riders far off, two hawks that dive, wind over the grass, the army that runs away over its dune, and what it leaves behind.
Only the army of Makkah is seen: nameless, from behind or far off. The believers, the two boys, and the help that nobody could see are never shown, and nothing stands for them: under those lines there is only sand, wind and sky."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
BA = stage.load('b_army', 'badr_army/blender.py'); B = BA.B; SHOTS = stage.shots('badr', 'valley'); SETTINGS = B.SETTINGS; mix, S_ = stage.mix, stage.soft
EARLY = dict(sun=(.30, -.95), high=.19, power=7., warm=(1., .58, .34), sky=(.10, .20, .44), low=(1., .66, .42), mid=(.56, .52, .56), glow=1.4); DAY = dict(sun=(-.55, -.62), high=.62, power=9.5, warm=(1., .84, .64), sky=(.17, .36, .70), low=(.96, .82, .62), mid=(.62, .68, .74)); DUSTY = dict(sun=(.60, .78), high=.42, power=8.5, warm=(1., .74, .48), sky=(.24, .36, .54), low=(1., .76, .50), mid=(.78, .68, .56)); EVE = dict(sun=(-.88, .30), high=.10, power=6.5, warm=(1., .54, .28), sky=(.095, .17, .40), low=(1., .58, .32), mid=(.54, .44, .48), glow=1.4)
A1 = dict(col=(.96, .70, .50), far=560., most=.80, power=.9); A2 = dict(col=(.95, .80, .60), far=760., most=.76, power=.95); A3 = dict(col=(.98, .74, .48), far=95., most=.86, power=.95); A4 = dict(col=(1., .60, .38), far=520., most=.80, power=.85)
LIGHT = {'sun': (EARLY, A1, .40), 'dune': (EARLY, A1, .40), 'sand': (EARLY, dict(A1, far=300.), .40), 'sky': (dict(DAY, sun=(-.80, -.35), high=.40), dict(A2, far=1400.), .20), 'meet': (DUSTY, A3, .20), 'spears': (DUSTY, dict(A3, far=70.), .25), 'dust': (DUSTY, dict(A3, far=60.), .25), 'horse': (DUSTY, dict(A3, far=110.), .20), 'banner': (DUSTY, dict(A3, far=150.), .15), 'hawks': (dict(DAY, sun=(.70, .50), high=.50), dict(A2, far=1200.), .10), 'wind': (dict(DUSTY, sun=(-.70, .62), high=.30), dict(A3, far=240.), .25), 'verse': (dict(DAY, sun=(.80, -.10), high=.36, warm=(1., .76, .50)), dict(A2, far=520.), .20), 'run': (dict(DAY, sun=(-.50, -.80), high=.80), dict(A2, far=260.), .20), 'left': (dict(DAY, sun=(-.62, .55), high=.50), dict(A2, far=420.), .20), 'cups': (dict(DAY, sun=(-.62, .55), high=.36, warm=(1., .72, .46)), dict(A2, far=420.), .25), 'graves': (EVE, A4, .50), 'sky2': (dict(EVE, high=.045, power=4.5), A4, .55)}
WELLS, FIELD = (-74., 262.), (-6., 206.)  # the palms by the wells; where things are left lying (from the way)
class Hawks:
    """two hawks: they circle, then fold their wings and dive side by side"""
    def __init__(s, wear):
        import bpy, cast; s.o = []; x = cast.Net('hawk', .7); u = x.n('TexCoord'); c = x.ramp(x.noise(u.outputs['Object'], 9., 4), [(.35, (.10, .060, .032)), (.65, (.24, .15, .085))]); x.l(c, x.p.inputs['Base Color'])
        U, V = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(0, 1, 9)); s.U, s.V = U, V
        for i in range(2):
            gv, gf, _, _ = wear.grid(0 * np.stack([U, V, U], -1), 'x'); bd = wear.sack((0, 0, 0), (.15, .50, .15), 'x', 1, sag=0, n=14, m=18, e=.96)[0]; bd = np.array(bd); bd[:, :1] *= (1 - .55 * np.clip(bd[:, 1:2] / .25, 0, 1)); bd[:, 2:] *= (1 - .55 * np.clip(bd[:, 1:2] / .25, 0, 1)); bf = wear.sack((0, 0, 0), (.15, .50, .15), 'x', 1, sag=0, n=14, m=18, e=.96)[1]; hd = wear.sack((0, -.27, .035), (.095, .13, .095), 'x', 2, sag=0, n=9, m=12, e=.98); bk = wear.sack((0, -.345, .025), (.022, .05, .030), 'x', 2, sag=0, n=6, m=8, e=.9); a = np.linspace(-.24, .24, 9); tl = [(0, .20, 0)] + [(math.sin(k) * .36, .20 + math.cos(k) * .36, .005) for k in a]; tf = [(0, j, j + 1) for j in range(1, 9)]
            parts = [(gv, gf), (bd, bf), (hd[0], hd[1]), (bk[0], bk[1]), (np.array(tl), tf)]; Vv = []; F = []; o0 = 0
            for v, f in parts: Vv.append(np.asarray(v, float)); F += [tuple(int(k) + o0 for k in q) for q in f]; o0 += len(v)
            me = bpy.data.meshes.new('hawk'); me.from_pydata(np.concatenate(Vv).tolist(), [], F); me.materials.append(x.m); me.polygons.foreach_set('use_smooth', [True] * len(F)); o = bpy.data.objects.new('hawk', me); bpy.context.scene.collection.objects.link(o); s.o.append((o, me, len(Vv[0]), np.concatenate(Vv[1:]), Vv[4].shape[0]))
    def wing(s, k, flap):
        """k 0: wide open; 1: folded for the dive"""
        U, V = s.U, s.V; a = np.abs(U); sp = .62 * (1 - .42 * k); x = np.sign(U) * a * sp; ch = .21 * (1 - .62 * a ** 2.2) * (1 - .15 * k); sw = (.10 * a - .06 * np.sin(a * math.pi)) * (1 - k) + k * (.30 * a ** 1.1 - .16 * np.sin(np.clip(a * 1.5, 0, 1) * math.pi)); fin = .030 * np.sin(a * 46) * np.clip((a - .72) / .28, 0, 1) * V * (1 - k); y = -.10 + sw + ch * V + fin; z = .03 + a * sp * (.10 + flap) - .03 * k * a - .03 * V ** 2; return np.stack([x, y, z], -1).reshape(-1, 3)
    def __call__(s, st, t, secs, base, r, f, up=(0, 0, 1)):
        """base: the place in the sky before the camera, r: to the right, f: away"""
        import mathutils
        for i, (o, me, n, rest, nt) in enumerate(s.o):
            def path(q):
                T0 = secs * .40; a = .9 + i * .34 + q * .85; c = np.array([1.5 * math.cos(a) + .5 + i * .3, 2.2 * math.sin(a), 1.35 + i * .30]); 
                if q <= T0: return c
                a0 = .9 + i * .34 + T0 * .85; c = np.array([1.5 * math.cos(a0) + .5 + i * .3, 2.2 * math.sin(a0), 1.35 + i * .30]); v0 = np.array([-1.5 * math.sin(a0) * .85, 2.2 * math.cos(a0) * .85, 0.]); d = q - T0; return c + v0 * d + np.array([-1.25 - i * .12, .6, -2.05]) * (d ** 2.05) * 1.05
            w = lambda p: np.array(base) + np.array(r) * p[0] + np.array(f) * p[1] + np.array(up) * p[2]; p = w(path(t)); d = w(path(t + .04)) - w(path(t - .04)); k = float(stage.soft((t - secs * .36) / .45)); d = mathutils.Vector(d).normalized(); o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (-d).to_track_quat('Y', 'Z') @ mathutils.Quaternion((0, 1, 0), (.85 - .35 * i) * (1 - k)); fl = (1 - k) * .10 * math.sin(t * 5.2 + i * 2); me.vertices.foreach_set('co', np.concatenate([s.wing(k, fl), rest]).reshape(-1).astype(np.float32)); me.update()
def build(bpy, ctx):
    st = BA.build(bpy, ctx); K, C, cv, T, G, w = st['K'], st['C'], st['cv'], st['T'], st['cv'].ground, st['w']; import cast, wear, things as I; from kit3d import prop; g = np.random.default_rng(11); wl = stage.load('wells', 'alive_wells/blender.py'); wl.ground = G; [setattr(o, 'hide_render', True) for o in st['camp']]; [setattr(a['o'], 'hide_render', True) for a in st['J'].actors]; st['drum'].hide_render = True
    x0, y0 = w(WELLS[1]) + WELLS[0], WELLS[1]; st['S'] = [wl.Palms(K, [(x0 + a, y0 + b, h, 0) for a, b, h in ((-6, 2, 7.2), (-2, 8, 8.2), (4, 3, 6.6), (9, 11, 7.8), (-12, 9, 7.0), (15, 5, 8.4), (1, 16, 7.4), (-9, 18, 6.8), (21, 14, 7.2), (-19, 4, 8.0), (28, 8, 6.6), (12, 22, 8.2))])]
    st['hl'] = stage.hills(560., 3800., .62, 17); st['hl'].location = (0, 200, -5); st['hl'].visible_shadow = False; A = st['camels'] = cast.Cast(); fur = [(1, 1, 1), (.78, .64, .54), (1.22, 1.16, 1.06), (.52, .42, .36), (.95, .80, .66)]
    for i, (a, b, f, mv) in enumerate(((-3, -4.5, 210, 'low'), (1.5, -2.0, 160, 'stand'), (6.5, -5.0, 250, 'low'), (-7.5, .5, 120, 'stand'), (10.5, 0, 200, 'low'), (4.0, 6, 95, 'stand'), (-1, 11, 20, 'low'), (14, 9, 230, 'stand'), (-13, 5, 150, 'low'), (19, 2, 260, 'low'), (8, 16, 10, 'low'), (-16, 13, 80, 'stand'), (24, 11, 170, 'low'), (-5, 19, 200, 'low'))): A.add('camel', mv, ('halter',) if i % 3 else ('halter', 'sacks'), at=(x0 + a, y0 + b, 0), face=f, ground=G, phase=i * 23, fur=fur[i % 5], smooth=1 if i < 4 else 0)
    A.add('horse2', 'stand', (), at=(x0 + 3.6, y0 - 8.4, 0), face=235, ground=G, phase=12, smooth=1, fur=(1., .92, .86)); mk = stage.load('mk', 'alive_market/set.py'); st['bird'] = mk.Doves(26, (x0 - 20, y0 - 14, G(x0, y0) + 3), (x0 + 60, y0 - 26, G(x0, y0) + 17), 6.5, 6., 1., 5); st['bird2'] = mk.Doves(20, (w(176) - 60, 214, 9), (w(176) + 30, 230, 17), 6.5, 6., 1.2, 8)
    # what lies about when they have gone
    fx, fy = w(FIELD[1]) + FIELD[0], FIELD[1]; st['f'] = (fx, fy); z = lambda a, b: G(fx + a, fy + b); at = lambda a, b, h=0.: (fx + a, fy + b, z(a, b) + h); P = []
    def shield(a, b, tilt, deg, r=.30, m='hide'):
        Q = [I.turn((0, 0, 0), [(.001, .075), (r * .3, .070), (r * .7, .042), (r * .97, .006), (r, 0), (r * .97, -.008), (r * .7, .026), (r * .3, .056), (.001, .062)], m, (3, 2)), I.turn((0, 0, .066), [(.001, .034), (.030, .028), (.048, .010), (.056, 0)], 'brass', (1, 1))] + [I.turn((r * .80 * math.cos(q), r * .80 * math.sin(q), .028), [(.001, .010), (.010, .007), (.013, 0)], 'brass', (1, 1)) for q in np.linspace(0, 6.283, 9)[:-1]]; c, s_ = math.cos(tilt), math.sin(tilt); return T.moved([(np.stack([np.asarray(v)[:, 0] * c + np.asarray(v)[:, 2] * s_, np.asarray(v)[:, 1], -np.asarray(v)[:, 0] * s_ + np.asarray(v)[:, 2] * c], -1), *k) for v, *k in Q], at(a, b, .02 + r * abs(math.sin(tilt)) * .92), deg)
    def spear(p, q, r=.013):
        p, q = np.array(p, float), np.array(q, float); d = (q - p) / np.linalg.norm(q - p); return [wear.tube([p, (p + q) / 2 + [0, 0, .01], q], [r, r * 1.05, r * .85], 'pole', 9, uv=(1, 6)), wear.tube([q - d * .02, q + d * .05, q + d * .11, q + d * .24], [r * 1.1, r * 1.5, .024, .001], 'darkiron', 8, squash=.35)]
    P += shield(-.25, .25, .12, 20) + shield(1.25, 1.5, -.9, 60, .27, 'hide2') + shield(-2.6, 3.4, .2, 200, .29) + shield(3.4, 5.2, .15, 90, .30, 'hide2') + spear(at(-1.1, -.15, .03), at(.95, .85, .05)) + spear(at(.6, 2.6, .03), at(-1.5, 3.1, .04)) + spear(at(2.1, 3.6, -.25), at(2.55, 3.9, 1.65)) + spear(at(-3.3, 5.6, -.25), at(-3.75, 5.5, 1.60)) + spear(at(1.8, 8.2, .03), at(3.9, 8.9, .04)) + I.waterskin(at(-1.35, 1.35, .01), 70, 1.) + I.satchel(at(.95, -.10, .01), 34, 1., .8) + [wear.tube(wear.rope(at(-.7, .95, .012), at(.4, 1.5, .012), .0), .010, 'rope', 6)]
    for i in range(26):
        a, b = g.normal() * 9, 8 + abs(g.normal()) * 24; P += shield(a, b, g.normal() * .3, g.uniform(0, 360), .28, ['hide', 'hide2'][i % 2]) if i % 3 == 0 else spear(at(a, b, .03), at(a + g.uniform(-1.6, 1.6), b + g.uniform(-1.2, 1.2), .04)) if i % 3 == 1 else spear(at(a, b, -.25), at(a + g.uniform(-.7, .7), b + g.uniform(-.4, .4), 1.65))
    st['left'] = T.put(P, 'left'); R_ = []  # a row of spears that stand in the sand, two shields against them
    for i in range(9): a = -2.4 + i * .62 + g.normal() * .05; b = 1.7 + .12 * math.sin(i * 2.1); R_ += spear(at(a, b, -.3), at(a + g.normal() * .05, b + .05 + g.normal() * .06, 1.62 + .1 * g.random()), .015)
    R_ += shield(-.62, 1.52, -1.25, 268, .31) + shield(1.18, 1.52, -1.22, 275, .29, 'hide2'); st['row'] = T.put(R_, 'row')
    cx, cy = w(188) + 2., 188.; q = lambda a, b, h=0.: (cx + a, cy + b, G(cx + a, cy + b) + h); st['c'] = (cx, cy); Q = BA.drum(I, T, wear, q(.55, .55, .02), .26, .13, .30, 30)
    for i, (a, b, d) in enumerate(((-.30, .10, 20), (.05, -.18, 140), (-.62, .42, 260), (.30, .20, 60))):  # cups that fell over
        v = I.cup((0, 0, 0), .042, .085, 'brass' if i % 2 else 'silver', i); Q += T.moved([(np.stack([np.asarray(p)[:, 2] - .04, np.asarray(p)[:, 1], np.asarray(p)[:, 0] + .042], -1), *k) for p, *k in v], q(a, b, .003), d)
    jar = T.jar((0, 0, 0), .46, 'clay', 4, 0); Q += T.moved([(np.stack([np.asarray(p)[:, 2] - .23, np.asarray(p)[:, 1], np.asarray(p)[:, 0] + .145], -1), *k) for p, *k in jar], q(-.35, .85, .0), 200) + T.jar(q(-.95, 1.05, -.01), .52, 'clay', 6, 1) + wear.roll(q(.35, 1.55, .13), 1.4, .13, 'rug', 'rollend', (1, .2, 0), 3); st['feast'] = T.put(Q, 'feast')
    # a long low heap of earth and stones, far from the camera: the field is quiet again
    mx, my = w(150) - 30, 150.; X, Y = np.meshgrid(np.linspace(-9, 9, 200), np.linspace(-2.2, 2.2, 60)); H = .62 * np.clip(1 - (np.abs(X) / 8.8) ** 2.4, 0, 1) ** .8 * np.clip(1 - (Y / 1.55) ** 2, 0, 1) ** 1.2 * (1 + .25 * T.nz(X * .7, Y * .9, 5)) + .05 * T.nz(X * 3, Y * 3, 7) - .06; st['mound'] = K.grid('mound', X + mx, Y + my, cv._g(X + mx, Y + my) + H, cv.sand()); a = st['mound'].data.attributes.new('trail', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(X.size, .9, np.float32)); st['m'] = (mx, my); RK = [m for m in (prop(K, q_) for q_ in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]
    for i in range(130): a, b = g.uniform(-8, 8), g.normal() * .75; s = g.uniform(.12, .34); m = RK[i % len(RK)]; K.add('stone', m, loc=(mx + a, my + b, G(mx + a, my + b) + .62 * max(0, 1 - (abs(a) / 8.4) ** 6) * max(0, 1 - (b / 1.55) ** 2) ** 1.2), rot=(g.normal() * .4, g.normal() * .4, g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
    hg = stage.load('hills_', 'cave_hills/blender.py'); st['gr'] = hg.Grass(bpy, cast, 620, lambda q_, i: (lambda y: (w(y) - 26 + q_.normal() * 7, y))(150 + 60 * q_.random()), 3, G); st['gust'] = cv.Dust(120, lambda k, t: (lambda x, y: (x, y, G(x, y) + .15))(w(180) - (22 + 40 * max(0, math.sin(k * 4.7))) + 24 * math.sin(k * 12.9), 190 + 46 * math.sin(k * 4.7)), col=(1., .80, .56), size=(.8, 5.5), dens=.30, life=2.6, wind=(6.5, 1.2), seed=9)
    st['cloud'] = cv.Dust(170, lambda k, t: (w(212) + 8 + 9 * math.sin(k * 12.9), 212 + 16 * math.sin(k * 4.7), G(w(212) + 8, 212) + .1 + .5 * abs(math.sin(k * 3.3))), col=(1., .78, .52), size=(.9, 6.5), dens=.46, life=3.6, wind=(-1.6, .6), seed=6); st['hawk'] = Hawks(wear); st['mv'] = 'fwd'; st['act0'] = [(a, a['at'].copy(), a['v'], a['face']) for a in C.actors]; st['mod'] = None; return st
def turn(st, away):
    """toward us, or away from us over the dune (then only some of them, running)"""
    if st['mv'] == ('away' if away else 'fwd'): return
    st['mv'] = 'away' if away else 'fwd'; w = st['w']
    for i, (a, at, v, f) in enumerate(st['act0']):
        if 'on' in a: continue
        if away: r = 1.55 + .35 * math.sin(i * 7.7); d0 = 16 + 34 * (abs(math.sin(i * 3.1)) ** 1.3); y = at[1]; a['path'] = (lambda x0, y0, vv, dg: (lambda t: (x0 + vv * t, y0 + .08 * vv * t * math.sin(y0), dg)))(w(y) + d0, y, max(v, 1.15) * r, 90 + 9 * math.sin(i * 1.9))
        else: a['path'] = None
ARMY = {'meet', 'dust', 'horse', 'banner', 'run', 'dune', 'spears'}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; cv, C, T, w, G = st['cv'], st['C'], st['T'], st['w'], st['cv'].ground
    if st['now'] != n:
        st['now'] = n; L, A, e = LIGHT[n]; st['sky'] = cv.heaven(old=st['sky'], **L); T.haze(**A); T.finish(); bpy.context.scene.view_settings.exposure = e; turn(st, n == 'run')
        for j, (a, *_) in enumerate(st['act0']): a['o'].hide_render = n not in ARMY or (n == 'run' and ('on' in a and j % 2 == 0 or j % 5 == 3))
        for a, *_ in st['act0']:
            if 'on' in a and n == 'run': a['o'].hide_render = a['on']['o'].hide_render
        for k, ns in (('dust', ('meet', 'horse', 'banner', 'dune')), ('far', ('run',)), ('feet', ()), ('gust', ('sand', 'wind', 'verse', 'sun')), ('cloud', ('meet', 'spears', 'dust', 'horse', 'verse'))): [setattr(o, 'hide_render', n not in ns) for o in st[k].o]
        st['left'].hide_render = n not in ('left', 'verse'); st['row'].hide_render = n != 'spears'; st['hl'].hide_render = n in ARMY; [setattr(a['o'], 'hide_render', n in ARMY or n in ('left', 'cups')) for a in st['camels'].actors]; [setattr(o[0], 'hide_render', n != 'sun') for o in st['bird'].o]; [setattr(o[0], 'hide_render', n not in ('sky', 'sky2', 'graves')) for o in st['bird2'].o]; st['feast'].hide_render = n != 'cups'; [setattr(h[0], 'hide_render', n != 'hawks') for h in st['hawk'].o]
    aim = lambda a, b, to, to2=None, k=u, **v: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **v); st['cam'].data.clip_end = 6000; at = lambda d, y, h: (w(y) + d, y, G(w(y) + d, y) + h); fx, fy = st['f']; cx, cy = st['c']; mx, my = st['m']; k = tt + 2
    if n == 'sun': loc = aim(at(WELLS[0] + 17, WELLS[1] - 25, 1.35), at(WELLS[0] + 13.5, WELLS[1] - 23, 1.5), at(WELLS[0] + 1, WELLS[1], 2.6), lens=30, fs=5.6, sharp=22.)
    if n == 'dune': loc = aim(at(-24, 196, 1.1), at(-22.5, 197, 1.2), at(26, 224, 5.4), lens=50, fs=4., sharp=50.); k = tt
    if n == 'sand': loc = aim(at(-22, 166, .34), at(-22, 167, .34), at(-20, 178, .35), lens=36, fs=3.2, sharp=3.)
    if n == 'sky': loc = aim(at(-18, 160, 1.7), at(-18, 160, 1.7), at(-36, 260, 12.), at(-36, 260, 26.), k=S_(u), lens=22)
    if n == 'meet': loc = aim(at(-2.5, 210, 1.5), at(-3.6, 210, 1.55), at(24, 214, 2.4), lens=36, fs=4., sharp=17.); k = tt * 1.5 + 5
    if n == 'spears': loc = aim((fx - 1.9, fy - 1.0, G(fx, fy) + .80), (fx - 1.2, fy - 1.15, G(fx, fy) + .84), (fx + 1.3, fy + 2.2, G(fx, fy) + .98), lens=34, fs=3.2, sharp=2.9); k = tt + 2
    if n == 'dust': loc = aim(at(-6, 200, 1.3), at(-5.2, 201, 1.35), at(22, 214, 2.6), lens=44, fs=4., sharp=24.); k = tt + 7
    if n == 'horse': loc = aim(at(-4, 226, 1.4), at(-3.2, 226, 1.45), at(24, 219, 3.0), lens=62, fs=4., sharp=22.); k = tt + 3
    if n == 'banner': loc = aim(at(-2, 206, 1.2), at(-2, 206.6, 1.25), at(20, 212, 5.2), at(20, 212, 6.4), lens=60, fs=4., sharp=24.); k = tt + 5
    if n == 'hawks': loc = aim(at(-20, 168, 1.6), at(-20, 168, 1.6), at(-26, 200, 11.5), at(-27, 200, 8.5), k=S_((u - .35) / .5), lens=38)
    if n == 'wind': loc = aim(at(-25.5, 158, .55), at(-25.2, 160, .62), at(-27, 178, 1.0), lens=32, fs=3.5, sharp=4.)
    if n == 'verse': loc = aim(at(-44, 218, 1.9), at(-46, 223, 1.9), at(WELLS[0] - 2, WELLS[1] + 2, 4.2), lens=30, fs=8., sharp=40.)
    if n == 'run': loc = aim(at(-9, 214, 2.4), at(-7.5, 215, 2.7), at(34, 224, 5.4), lens=40, fs=5., sharp=32.); k = (tt + 1.) * 1.75
    if n == 'left': loc = aim((fx - 1.5, fy - 2.6, G(fx, fy) + .95), (fx - .6, fy - 2.7, G(fx, fy) + .90), (fx + .25, fy + 1.0, G(fx, fy) + .22), lens=34, fs=3.5, sharp=2.9)
    if n == 'cups': loc = aim((cx - .9, cy - 1.55, G(cx, cy) + .62), (cx - .6, cy - 1.6, G(cx, cy) + .60), (cx - .02, cy + .45, G(cx, cy) + .12), lens=36, fs=2.8, sharp=1.9)
    if n == 'graves': loc = aim((mx + 13, my - 13, G(mx + 13, my - 13) + 1.6), (mx + 11.5, my - 13.4, G(mx + 12, my - 13) + 1.6), (mx - 2, my + 2, G(mx, my) + .9), lens=36, fs=5.6, sharp=17.)
    if n == 'sky2': loc = aim(at(-30, 190, 1.4), at(-31.5, 196, 1.5), at(-68, 262, 6.4), lens=32, fs=5.6, sharp=60.)
    if n in ARMY:
        C.set(k)
        for a in C.actors:
            if 'on' in a: b = a['on']['o']; a['o'].location = b.location; a['o'].location.z += a['up']; a['o'].rotation_euler = b.rotation_euler
        st['dust'](tt + 6, loc); st['far'](tt + 6, loc)
    st['gust'](tt + 6, loc); st['cloud'](tt * (.45 if n == 'verse' else 1.) + 6, loc); st['gr'](t * (1.8 if n == 'wind' else 1.)); [f(t, loc) for f in st['S']]; st['camels'].set(tt + 1); st['bird'](tt + .6); st['bird2'](tt + 1.)
    if n == 'hawks':
        import mathutils; m = st['cam'].matrix_basis.to_quaternion(); f = m @ mathutils.Vector((0, 0, -1)); r = m @ mathutils.Vector((1, 0, 0)); d0 = mathutils.Vector((w(168) - 20, 168., 0)); fh = np.array([w(200) - 26.4 - d0.x, 32., 0]); fh /= np.linalg.norm(fh); rh = np.array([fh[1], -fh[0], 0]); st['hawk'](st, tt, q['shot']['dur'], np.array(loc) + fh * 7.6 + [0, 0, 1.4], rh, fh)
    if st.get('nr') != n: st['nr'] = n; [setattr(m, 'show_render', n in ARMY and math.dist(a['o'].location[:2], loc[:2]) < 6.5) for a in C.actors for m in a['o'].modifiers]
