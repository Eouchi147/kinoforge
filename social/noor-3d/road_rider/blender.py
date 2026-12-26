"""The rider who follows them (The Road): the back door that stands open and the spear that is gone, the race over the sand seen from the saddle, the horse with its legs in the sand, the sand that rises like smoke, the spear that lies still, the horse on guard in the evening. The rider later became a Companion: nobody is shown, no hand and no shadow of anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
import room as R
SHOTS = stage.shots('road', 'rider'); SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; S_ = stage.soft; OX = 300.  # the desert is a place of its own
RACE = dict(sun=(-.55, .75), high=.42, power=9., warm=(1., .78, .54), sky=(.16, .35, .68), low=(.98, .74, .50), mid=(.62, .62, .64), gain=1.); EVE = dict(sun=(.55, .85), high=.07, power=4.5, warm=(1., .50, .26), sky=(.05, .10, .26), low=(1., .46, .22), mid=(.42, .30, .38), gain=.9, glow=1.3)
LIGHT = {'run': (RACE, dict(col=(.95, .74, .52), far=1900.), .80), 'down': (dict(RACE, sun=(-.80, -.10), high=.45), dict(col=(.95, .74, .52), far=1500.), .85), 'sand': (dict(RACE, sun=(.30, .90), high=.34), dict(col=(.95, .74, .52), far=1500.), .85), 'still': (dict(RACE, sun=(-.72, .50), high=.24, warm=(1., .64, .38)), dict(col=(1., .70, .46), far=1500.), .95), 'guard': (EVE, dict(col=(.86, .48, .32), far=900.), 1.25)}
def dune(x, y):
    import town as T; x, y = np.asarray(x, float) - OX, np.asarray(y, float); far = np.clip((np.hypot(x, y) - 60) / 200, 0, 1); u = x * .35 + y * .94 + 1.4 * T.nz(x * .12, y * .12, 5); near = np.exp(-np.hypot(x, y) / 60)
    return (.9 + 3.6 * far) * T.nz(x * .022 + 2, y * .022, 4) + .10 * T.nz(x * .22, y * .22, 6) + .012 * near * np.sin(u * 24 + 2 * T.nz(x * .5, y * .5, 7))
def build(bpy, ctx):
    r = R.Room(bpy, 7); K, T, I, wear, cast = r.K, r.T, r.I, r.wear, r.cast; from kit3d import prop; cv = r.cv; bpy.context.scene.cycles.transparent_max_bounces = 128; st = dict(r=r, now=None, cam=K.cam(35, 2.8), cv=cv, sky=None, T=T, K=K); fl = r.floor; g = np.random.default_rng(3); W, Q = R.W, R.Q; yd = Q - (R.DOOR[0] + R.DOOR[1]) / 2; names = lambda: {o.name for o in bpy.data.objects}; old = names()
    def spear(a, b, m='pole'):  # shaft, iron head, a strip of cloth
        a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); n = np.cross(d, [0, 0, 1.]) if abs(d[2]) < .9 else np.cross(d, [1., 0, 0]); n /= np.linalg.norm(n); q = np.cross(d, n); return [wear.tube([a, (a + b) / 2 + n * .004, b], .0135, m, 9, uv=(1, 6)), wear.grid(np.array([[b - n * w - d * .02, b + q * .008, b + n * w - d * .02] if k == 0 else [b + d * k - n * w, b + d * k + q * .009, b + d * k + n * w] for k, w in ((0, .013), (.07, .034), (.20, .018), (.30, .002))]), 'darkiron', False), wear.grid(np.array([[b + n * w - d * .02, b - q * .008, b - n * w - d * .02] if k == 0 else [b + d * k + n * w, b + d * k - q * .009, b + d * k - n * w] for k, w in ((0, .013), (.07, .034), (.20, .018), (.30, .002))]), 'darkiron', False), wear.tube(np.array([a * 0 + b - d * .10 + (n * math.cos(t) + q * math.sin(t)) * .017 - d * .006 * t for t in np.linspace(0, 19, 60)]), .0045, 'rope', 5)]
    # the room: two pegs in the wall where the spear hung, a saddle gone from its stand, food left on the mat
    P = []
    for y_ in (1.0, -.25): P += [wear.tube([(-W + .02, y_, 1.60), (-W + .17, y_, 1.65)], [.022, .017], 'palmwood', 8), wear.tube([(-W + .16, y_, 1.645), (-W + .17, y_, 1.69)], .014, 'palmwood', 7)]
    P += I.folded((-1.9, 1.9, fl(-1.9, 1.9)), .62, .46, 4, 'dye-indigo', 10, 3, .034) + T.jar((-2.5, -1.75, fl(-2.5, -1.7)), .72, 'clay', 3, 0) + T.jar((2.45, -.7, fl(2.4, -.7)), .5, 'clay', 5, 1); U, V = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 50)); mx, my = .35, .25; P.append(wear.grid(np.stack([mx + U * .95, my + V * .62, fl(mx, my) + .014 + .006 * T.nz(U * 5, V * 4, 3)], -1), 'mat', False, (6, 3))); P += I.bowl((mx - .1, my + .08, fl(mx, my) + .02), .16, .07, 'turned', 3, 'spice-dates') + I.loaf((mx + .30, my - .12, fl(mx, my) + .02), .12, 4) + T.moved([wear.sack((0, 0, .037), (.085, .085, .074), 'clay', 3, sag=0, e=.8)], (mx + .10, my - .30, fl(mx, my) + .018), 30); r.group('things', lambda: T.put(P, 'things'))
    st['spear'] = T.put(spear((-W + .11, -1.1, 1.67), (-W + .11, 1.45, 1.67), 'palmwood'), 'spear'); C = r.C; Gy = lambda x, y: -.10; st['yard'] = [C.add('horse2', 'stand', (), at=(W + 2.7, yd - .75, 0), face=200, ground=Gy, smooth=1)]; st['room'] = [o for o in bpy.data.objects]
    # the desert
    old = names(); a = np.concatenate([-np.geomspace(14.1, 1500, 160)[::-1], np.linspace(-14, 14, 420), np.geomspace(14.1, 1500, 160)]); b = np.concatenate([-np.geomspace(10.1, 900, 110)[::-1], np.linspace(-10, 150, 1500), np.geomspace(150.3, 1700, 130)]); X, Y = np.meshgrid(a, b); Z = dune(X + OX, Y); D = st['D'] = lambda x, y: float(dune(x, y))
    tr = np.zeros_like(X)  # hoof marks of one horse that ran, and the hollow where it went in
    PX = lambda y: .9 * np.sin(y / 17.) - .4; st['PX'] = PX
    for i, y in enumerate(np.arange(-2, 146, .62)):
        cx = float(PX(y)) + .16 * (-1) ** i; k = (np.abs(X[0] - cx) < .4); j = np.abs(Y[:, 0] - y - .1 * (i % 3)) < .4; q = np.ix_(j, k); d = np.hypot((X[q] - cx) / .065, (Y[q] - y - .1 * (i % 3)) / .080); Z[q] += -.035 * np.exp(-d ** 4) + .012 * np.exp(-((d - 1.35) / .35) ** 2); tr[q] = np.maximum(tr[q], np.exp(-(d / 1.3) ** 4))
    Z0 = Z.copy(); HX, HY = 7.5, 4.; d = np.hypot((X - HX) / 1.05, (Y - HY) / .62); Z = Z - .34 * np.exp(-d ** 2 * 1.4) + .11 * np.exp(-((d - 1.35) / .34) ** 2) * (1 + .5 * T.nz(X * 3, Y * 3, 4)); st['hole'] = (OX + HX, HY); m = cv.sand(); o = K.grid('desert', X + OX, Y, Z, m); at = o.data.attributes.new('trail', 'FLOAT', 'POINT'); at.data.foreach_set('value', (.55 * np.clip(tr, 0, 1)).reshape(-1).astype(np.float32)); h = stage.hills(300., 1800., .62, 5); h.location = (OX, 60, -6); st['hill'] = h
    U, V = np.meshgrid(np.linspace(-2.2, 2.2, 260), np.linspace(-1.9, 1.9, 220)); e_ = np.clip((1 - np.maximum(np.abs(U) / 2.2, np.abs(V) / 1.9)) / .3, 0, 1); pile = sum(.06 * np.exp(-((np.hypot(U - a_, V - b_) - .17) / .12) ** 2) for a_, b_ in ((-.05, -.15), (-.05, .15))) + .035 * np.exp(-(U / .9) ** 2 - (V / .8) ** 2) * (1 + .8 * T.nz(U * 4, V * 4, 3)) + .03 * T.nz(U * 9, V * 9, 5); st['pile'] = K.grid('pile', OX + HX + U, HY + V, dune(OX + HX + U, HY + V) + .02 + pile * e_ - .10 * (1 - e_), m)
    m = [q for q in (prop(K, n) for n in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if q]; sh = [q for q in (prop(K, n) for n in ('shrub_03',)) if q]
    for i in range(900):
        x, y = g.normal() * 34, g.uniform(-30, 220)
        if abs(x - float(PX(y))) < 1.6 or math.hypot(x - HX, y - HY) < 2.4 or (abs(x + 6) < 3 and abs(y - 6) < 4): continue
        s = .05 * 12 ** (g.random() ** 2.4); me = m[i % len(m)] if i % 3 else sh[i % len(sh)]; s = s if i % 3 else g.uniform(.3, .9); K.add('bit', me, loc=(OX + x, y, D(OX + x, y) - s * (.08 if i % 3 else .02)), rot=(0, 0, g.uniform(0, 6.3))).scale = (s / max(me['size']),) * 3
    gr = stage.load('cv_hills', 'cave_hills/blender.py'); gr.Grass(bpy, cast, 420, lambda q_, i_: (lambda y: (OX + float(PX(y)) + q_.choice([-1, 1]) * q_.uniform(1.4, 14), y))(q_.uniform(-6, 150)), 3, D)
    # the horse whose legs went into the sand; the horse in the evening; the spear that lies still
    st['deep'] = C.add('horse2', 'stand', (), at=(OX + HX + .55, HY, 0), face=270, ground=lambda x, y: 0., smooth=1); st['late'] = C.add('horse2', 'stand', (), at=(OX - 6., 60., 0), face=96, ground=D, phase=40, smooth=1); st['run'] = C.add('horse2', 'walk', (), at=(OX, 0, 0), face=180, ground=lambda x, y: 0., smooth=1); x, y = OX - 6, 6.
    P = spear((x - 1.0, y - .50, D(x - 1, y - .5) + .030), (x + 1.0, y + .42, D(x + 1, y + .42) + .035)); T.put(P, 'lying'); x, y = OX - 4.6, 60.9; P = spear((x, y, D(x, y) - .3), (x + .04, y + .02, D(x, y) + 1.95)); T.put(P, 'planted')
    st['smoke'] = [T.smoke(None, (OX + HX + .1 * i, HY + .1 * i, D(OX + HX, HY) - .15), 3.4, .95, .55, (.84, .64, .44), 5 + i) for i in range(2)]; st['dust'] = cv.Dust(26, lambda k, t: st['foot'](k, t), col=(.96, .74, .50), size=(.10, 1.1), life=1.3, dens=.55, wind=(-.2, -.6), seed=3); st['blow'] = cv.Dust(20, lambda k, t: (OX - 8.5 + 5 * ((k * .37) % 1), 4 + 5 * ((k * .61) % 1), D(OX - 7, 6) + .02), col=(1., .78, .54), size=(.2, 1.0), life=2.2, dens=.16, wind=(1.5, .3), seed=6); st['foot'] = lambda k, t: (OX, 0, 0); st['desert'] = [o for o in bpy.data.objects if o.name not in old]; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; r, K, D, T = st['r'], st['K'], st['D'], st['T']; hr = lambda L, v: [setattr(o, 'hide_render', bool(v)) for o in L]; bpy.context.scene.view_settings.exposure = 1.
    if st['now'] != n:
        st['now'] = n
        if n == 'door': r.light('gold', (.96, -.10), .34, 7., 1.); bpy.context.scene.view_settings.exposure = .9
        else: L, A, e = LIGHT[n]; r.sky = st['cv'].heaven(old=r.sky, **L); T.haze(**A, most=.80); T.finish(); st['e'] = e
        hr([o for o in st['room'] if o.type != 'CAMERA'], n != 'door'); hr(st['desert'], n == 'door'); hr([a['o'] for a in st['yard']], n != 'door'); [setattr(a['o'], 'hide_render', n != k) for a, k in ((st['deep'], 'down'), (st['late'], 'guard'), (st['run'], 'run'))]; hr([o for _, o in st['smoke']], n != 'sand'); hr(st['dust'].o, n not in ('run', 'down')); hr(st['blow'].o, n != 'still'); hr([st['pile']], n != 'down')
    if n != 'door': bpy.context.scene.view_settings.exposure = st['e']
    else: bpy.context.scene.view_settings.exposure = 1.65 if tt < 4.6 else 1.15
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w); hx, hy = st['hole']; W = R.W; yd = R.Q - (R.DOOR[0] + R.DOOR[1]) / 2; cut = tt >= 4.6
    if n == 'door':
        k = S_((tt - 1.2) / 1.1); st['spear'].hide_render = tt > 4.6; r.open(6 + 74 * S_((tt - 5.2) / 1.6)); st['yard'][0]['o'].hide_render = False
        if not cut: loc = aim((-.35, -1.05, 1.42), (-1.05, -.55, 1.55), (-W + .1, .45, 1.62), lens=38, fs=2.8, k=tt / 4.6)
        else: loc = aim((-2.35, -.35, 1.45), (-1.75, -.05, 1.38), (W, yd, 1.02), lens=30, fs=4., sharp=4.6, k=(tt - 4.6) / 5.8)
    if n == 'run':  # from the saddle: the neck and the ears in front of us, the ground flies under them
        v = 11.5; y = 3 + v * tt; f = tt * 2 * math.pi * 2.1; px = float(st['PX'](y)); x = OX + px; bob = .075 * math.sin(f); a = st['run']; a['at'] = (x, y, 0); a['o'].location = (x, y, D(x, y) - .02 + bob * .8) if False else a['o'].location; st['pos'] = (x, y, D(x, y) + bob); st['foot'] = lambda k, tb: (x + (k % 5 - 2) * .25, max(3., 3 + v * tb) + .8, D(x, 3 + v * tb) + .02); loc = aim((x + .02, y - .20, D(x, y) + 2.32 + bob), (x + .02, y - .20, D(x, y) + 2.32 + bob), (OX + float(st['PX'](y + 9)), y + 9, D(x, y + 9) + 1.0 + .5 * bob), lens=24, fs=5.6, sharp=6.)
    if n == 'down': st['foot'] = lambda k, tb: (hx + .55 + .6 * math.cos(k * 2.4), hy + .45 * math.sin(k * 2.4), D(hx, hy) - .05); loc = aim((hx - 1.75, hy - 1.45, D(hx, hy) + .50), (hx - 1.55, hy - 1.30, D(hx, hy) + .52), (hx + .0, hy, D(hx, hy) + .26), lens=40, fs=3.2)
    if n == 'sand': loc = aim((hx - 2.0, hy - 2.3, D(hx, hy) + .75), (hx - 1.85, hy - 2.05, D(hx, hy) + .85), (hx, hy, D(hx, hy) + .25), (hx, hy, D(hx, hy) + .95), lens=32, fs=3.5, sharp=2.8); [f(tt + 1.2 + j, loc) for j, (f, _) in enumerate(st['smoke'])]
    if n == 'still': loc = aim((OX - 7.0, 3.9, D(OX - 7, 4) + .42), (OX - 6.7, 4.1, D(OX - 7, 4) + .50), (OX - 5.9, 6.1, D(OX - 6, 6) + .06), lens=34, fs=2.8); st['blow'](tt + 3, loc)
    if n == 'guard': loc = aim((OX - 9.6, 52.2, D(OX - 9, 52) + 1.15), (OX - 9.0, 52.6, D(OX - 9, 52) + 1.25), (OX - 4.4, 63, D(OX - 6, 60) + 1.55), lens=34, fs=4., sharp=8.6)
    if n in ('run', 'down'): st['dust'](tt + 3, loc)
    r.set(tt * (3.2 if n == 'run' else 1.) + .3, loc)
    if n == 'run': o = st['run']['o']; o.location = st['pos']; o.rotation_euler.x = .05 * math.sin(tt * 2 * math.pi * 2.1 + .8)
    if n == 'down': o = st['deep']['o']; k = S_(tt / .35); o.location = (hx + .55, hy, D(hx, hy) - .36 - .08 * k + .03 * math.sin(tt * 9) * math.exp(-tt)); o.rotation_euler.y = math.radians(-9 * k)
