"""Houses of old Makkah from within (The Cave): the small house where a young woman waits, the crowded house of the uncle, the warm house of Khadijah. Never anybody in them, no shape under a cloth, no shadow of anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('cave', 'home'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 7, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
# what stands in the room, the light, exposure, the door (degrees), lamps that burn, the fire
SHOW = {'cradle': ('poor cradle', 'day', 1.0, 58, '', 0), 'lamp': ('poor lampwin lampjar', 'night', 2.0, 0, 'lampwin lampjar', 0), 'cradle2': ('poor wool lampnear lampwool', 'night', 1.5, 0, 'lampnear lampwool', 0), 'bowls': ('uncle', 'day', .75, 70, '', 0), 'door': ('rich', 'gold', .75, 0, '', 0), 'warm': ('rich food hearth', 'gold', .7, 62, '', 1), 'doorlight': ('rich lampfloor lampside', 'night', 1.5, 0, 'lampfloor lampside', 0), 'cloth': ('rich cloak lampchest lampwin', 'night', 1.4, 8, 'lampchest lampwin', 0), 'lamp2': ('rich lampchest lamptwo cloak', 'night', .45, 8, 'lampchest lamptwo', 0), 'warm2': ('rich lampfloor cloak lampchest hearth', 'night', 1.35, 10, 'lampfloor lampchest', 1), 'lamp3': ('rich food lampfood lampfood2', 'dawn', 1.35, 52, 'lampfood lampfood2', 0), 'warm3': ('rich food hearth', 'day', .75, 64, '', 1), 'bread': ('rich food hearth', 'day', .75, 64, '', 1)}
SUN = {'cradle': ((.97, -.13), .19), 'bowls': ((.97, -.02), .46), 'door': ((.98, -.03), .26), 'warm': ((.97, -.04), .30), 'lamp3': ((.98, -.02), .13), 'warm3': ((.97, -.13), .24), 'bread': ((.97, -.02), .40), 'doorlight': ((.97, -.05), .40)}
def build(bpy, ctx):
    import room as R; r = R.Room(bpy); T, I, wear, K, g = r.T, r.I, r.wear, r.K, np.random.default_rng(4); fl = r.floor; st = dict(r=r, R=R, L={}, now=None); mt = R.motes(r); r.S.append(mt)
    def mat_(x, y, w, d, m, deg=0., h=.012, uv=(2, 1)):
        U, V = np.meshgrid(np.linspace(-1, 1, 46), np.linspace(-1, 1, 34)); X, Y = U * w / 2, V * d / 2; Z = np.array([[fl(x + a, y + b) for a in X[0]] for b in Y[:, 0]]) + h + .006 * np.sin(U * 7 + V * 3) * np.abs(U) ** 2 + .004 * np.sin(V * 11); return T.moved([wear.grid(np.stack([X, Y, Z], -1), m, False, uv)], (x, y, 0), deg)
    def cushion(x, y, z, m, seed, deg=0., s=(.52, .30, .15)): return T.moved([wear.sack((0, 0, s[2] / 2), s, m, seed, sag=.15, e=.62)], (x, y, z), deg)
    def poor():
        P = mat_(-1.3, .9, 2.3, 1.5, 'mat', 2, uv=(5, 3)) + T.jar((-2.45, 2.0, fl(-2.4, 2.)), .62, 'clay', 2, 0) + T.jar((-1.95, 2.15, fl(-2., 2.1)), .38, 'clay', 7, 1) + I.folded((-2.45, .75, fl(-2.4, .7) + .012), .62, .40, 5, 'dye-wool', 86, 2) + I.folded((-2.45, .75, fl(-2.4, .7) + .15), .56, .36, 2, 'dye-madder', 90, 5) + T.basket((.65, 2.05, fl(.6, 2.)), .24, .26, None, 6) + I.bowl((-.55, 1.35, fl(-.5, 1.3) + .012), .115, .055, seed=2) + I.cup((-.32, 1.18, fl(-.3, 1.2) + .012)) + T.jar((R.W * -1 + 3.65, R.Q + .13, 1.06), .30, 'clay', 9, 2) + I.bowl((-3 + 4.85, R.Q + .13, 1.06), .10, .05, seed=6)
        P += [wear.tube([(-2.93, -.6, 1.75), (-2.80, -.6, 1.78)], .014, 'palmwood', 8), wear.sack((-2.80, -.6, 1.30), (.13, .34, .52), 'hessian', 5, sag=.7)]; T.put(P, 'poor'); r.W.add(T.hanging(-2.86, 1.45, -2.86, 2.25, 1.95, 1.75, 3, .05, 5, .25, 40, 44), 'dye-linen', (1.4, 3)); r.W.add(T.hanging(R.W + .06, .98, R.W + .06, .72, 1.95, 1.5, 2, .03, 8, .5, 20, 40), 'dye-sand', (.6, 2.4))
    r.group('poor', poor); cr = r.group('cradle', lambda: R.Cradle(r, (-.55, .55), .72, 14)); r.S.append(cr)
    def lamp(name, at, power, size, turn=0., stand=None): r.group(name, lambda: ([T.put(stand, 'stand')] if stand else [], st['L'].__setitem__(name, r.nt.Lamp(K, at, power, len(st['L']) * 2.1, size, turn))))
    wx = -3 + (R.WIN[0] + R.WIN[1]) / 2; lamp('lampwin', (wx + .09, R.Q + .045, R.WIN[2] + .004), 13., 1.25, 3.9)
    lamp('lampfloor', (.62, 1.05, fl(.6, 1.) + .30), 26., 1.3, 3.6, [I.turn((.62, 1.05, fl(.6, 1.)), [(.001, 0), (.13, 0), (.125, .02), (.05, .05), (.035, .10), (.032, .22), (.055, .27), (.115, .285), (.12, .30), (.001, .30)], 'clay', (3, 3), .01)])
    lamp('lampside', (1.95, 1.86, fl(1.95, 1.86) + .30), 15., 1.2, 2.2, [I.turn((1.95, 1.86, fl(1.95, 1.86)), [(.001, 0), (.13, 0), (.125, .02), (.05, .05), (.035, .10), (.032, .22), (.055, .27), (.115, .285), (.12, .30), (.001, .30)], 'clay', (3, 3), .01)])  # under the words of the Prophet no flame burns alone
    sx, sy = -1.28, .02; lamp('lampnear', (sx, sy, fl(sx, sy) + .30), 24., 1.3, .9, [I.turn((sx, sy, fl(sx, sy)), [(.001, 0), (.13, 0), (.125, .02), (.05, .05), (.035, .10), (.032, .22), (.055, .27), (.115, .285), (.12, .30), (.001, .30)], 'clay', (3, 3), .01)])
    lamp('lampjar', (-1.55, 1.62, fl(-1.5, 1.6) + .012), 11., 1.1, 2.8); lamp('lampwool', (-.42, .62, fl(-.4, .6) + .012), 9., 1.0, 2.4)
    # wool that is being spun and small cloths, folded: work of the evening
    r.group('wool', lambda: T.put(T.basket((-.95, .62, fl(-.95, .6)), .21, .17, None, 4) + [wear.sack((-.95 + .075 * math.cos(a), .62 + .075 * math.sin(a), fl(-.95, .6) + .175 + .02 * (i % 2)), (.115, .11, .105), 'dye-wool' if i % 2 else 'dye-cream', i, sag=.05, n=12, m=18, e=.9) for i, a in enumerate(np.linspace(0, 6.28, 6)[:-1])] + I.folded((-1.38, .42, fl(-1.4, .4) + .012), .36, .27, 5, 'dye-cream', 12, 3, .022) + [wear.tube([(-.80, .34, fl(-.8, .3) + .022), (-.58, .30, fl(-.6, .3) + .022)], .006, 'pole', 7), wear.sack((-.69, .32, fl(-.7, .3) + .026), (.10, .05, .05), 'dye-wool', 3, sag=0, n=10, m=14, e=.9), wear.sack((-.585, .30, fl(-.6, .3) + .024), (.022, .045, .045), 'door', 5, sag=0, n=8, m=12, e=.8)], 'wool'))
    def uncle():
        P = mat_(.3, .55, 2.7, 1.5, 'mat', -1, uv=(6, 3)); k = 0; Y = [(x_, y_) for y_ in (.30, .84) for x_ in np.linspace(-.72, 1.36, 5)]
        for i, (x_, y_) in enumerate(Y[:9]): x_ += g.normal() * .05; y_ += g.normal() * .04; s = [.105, .085, .095, .075, .11, .08, .09, .07, .10][i]; P += I.bowl((x_, y_, fl(x_, y_) + .014), s, s * .52, 'turned' if i % 3 else 'clay', i) + (I.liquid((x_, y_, fl(x_, y_) + .014 + s * .22), s * .56) if i in (0, 4) else [])
        P += I.loaf((.30, .57, fl(.3, .57) + .030), .165, 2) + I.loaf((.33, .56, fl(.3, .57) + .060), .15, 5, .05) + [wear.sack((.30, .57, fl(.3, .57) + .020), (.44, .40, .018), 'dye-cream', 4, sag=0, e=.8)] + I.dates((.62, .56, fl(.6, .56) + .016), 11, .06, 3, .010)
        P += [wear.roll((-2.45, y_, .13 + .0 * i), 1.0, .11, ['mat', 'rug', 'mat', 'hessian'][i % 4], 'rollend', (1, 0, 0), i)[k_] for i, y_ in enumerate((1.75, 1.50, 1.25, 1.0)) for k_ in range(3)] + I.folded((-2.5, .3, fl(-2.5, .3)), .60, .42, 7, 'dye-wool', 88, 4) + T.jar((-1.6, 2.15, fl(-1.6, 2.1)), .66, 'clay', 5, 0) + T.jar((-1.05, 2.2, fl(-1., 2.2)), .44, 'clay', 8, 1) + T.basket((.2, 2.15, fl(.2, 2.1)), .26, .28, None, 3) + T.jar((-3 + 3.65, R.Q + .13, 1.06), .26, 'clay', 4, 1) + I.bowl((-3 + 4.8, R.Q + .12, 1.06), .11, .05, seed=3) + I.bowl((-3 + 4.8, R.Q + .12, 1.085), .105, .05, seed=4)
        P += I.satchel((2.55, 1.72, fl(2.5, 1.7)), 205, .8, .8, 'hide2', 6); T.put(P, 'uncle'); [r.W.add(T.hanging(-2.86, a, -2.86, b, 1.95, h, 3, .05, i, .2, 30, 34), 'dye-' + m, (1.2, 2.4)) for i, (a, b, h, m) in enumerate(((-.6, .1, 1.2, 'rust'), (.2, .75, 1.35, 'olive'), (.85, 1.3, .9, 'sand')))]
    r.group('uncle', uncle)
    def rich():
        P = mat_(-.55, .55, 3.1, 1.95, 'blanket', 3, .020, (1.5, 1)) + mat_(1.75, 1.7, 1.2, .9, 'rug2', -8, .018, (1, 1)); z = fl(-1.6, 2.0); w = 1.05  # a low chest under the window
        P += [T.box((-1.38, 2.18, z + .22), (w, .42, .36), 'door'), T.box((-1.38, 2.18, z + .425), (w + .05, .46, .05), 'palmwood'), *[T.box((-1.38 + q, 1.965, z + .22), (.05, .02, .37), 'iron') for q in (-.42, .42)], wear.sack((-1.38, 1.955, z + .33), (.07, .03, .08), 'brass', 1, sag=0, n=10, m=14, e=.5)]
        for i, (x_, y_, m_, d_) in enumerate(((-2.55, 1.35, 'rug', 86), (-2.55, .75, 'silkroll', 92), (-2.52, .10, 'rug2', 88), (-2.45, -.5, 'dye-saffron', 95))): P += cushion(x_, y_, fl(x_, y_), m_, i, d_, (.56, .34, .17)) + T.moved([wear.sack((0, 0, 0), (.56, .15, .40), m_, i + 9, sag=.15, e=.62)], (x_ - .27, y_, fl(x_, y_) + .32), d_)
        P += T.jar((2.62, 2.12, fl(2.6, 2.1)), .74, 'clay', 2, 0) + T.jar((2.10, 2.22, fl(2.1, 2.2)), .40, 'brass', 5, 0) + T.basket((.35, 2.12, fl(.3, 2.1)), .27, .30, 'spice-almonds', 3) + T.basket((.93, 2.16, fl(.9, 2.1)), .22, .24, 'spice-lentils', 5) + T.jar((-3 + 3.52, R.Q + .14, 1.06), .30, 'brass', 4, 2) + T.jar((-3 + 3.78, R.Q + .13, 1.06), .22, 'clay', 6, 1) + I.bowl((-3 + 4.70, R.Q + .12, 1.06), .10, .05, 'brass', 3) + I.cup((-3 + 4.95, R.Q + .12, 1.06), .04, .08, 'brass')
        P += wear.roll((2.2, -1.9, .17), 1.4, .16, 'rug', 'rollend', (0, 1, 0), 3); T.put(P, 'rich'); r.W.add(T.hanging(-2.86, 1.0, -2.86, 2.0, 2.15, 1.65, 4, .05, 4, .18, 46, 44), 'dye-madder', (1.8, 3)); r.W.add(T.hanging(R.W + .05, .99, R.W + .05, .74, 1.96, 1.8, 2, .035, 9, .55, 20, 44), 'dye-saffron', (.6, 3)); r.W.add(T.hanging(-3 + 2.45, R.Q - .06, -3 + 3.1, R.Q - .06, 2.05, 1.1, 3, .03, 6, .15, 30, 30), 'dye-indigo', (1.2, 2))
    r.group('rich', rich)
    def food():
        x, y = -.35, .62; z = fl(x, y) + .02; P = [I.turn((x, y, z), [(.001, 0), (.20, 0), (.21, .02), (.05, .035), (.045, .10), (.10, .125), (.36, .135), (.375, .15), (.365, .153), (.001, .145)], 'tray', (6, 2))]; z += .147; P += I.loaf((x - .15, y + .07, z), .135, 1) + I.loaf((x - .13, y + .05, z + .030), .13, 2, .04) + I.loaf((x - .16, y + .08, z + .060), .125, 3, -.05) + I.bowl((x + .15, y + .12, z), .095, .045, 'turned', 2) + I.dates((x + .15, y + .12, z + .024), 46, .070, 4, .030) + I.bowl((x + .10, y - .16, z), .085, .055, 'clay', 4) + I.liquid((x + .10, y - .16, z + .040), .066) + I.cup((x - .15, y - .20, z), .036, .062, 'brass') + I.cup((x - .03, y - .24, z), .036, .062, 'brass') + I.cup((x + .245, y - .03, z), .036, .062, 'brass') + I.cup((x - .285, y - .10, z), .036, .062, 'brass') + I.cup((x + .02, y + .27, z), .036, .062, 'brass'); T.put(P, 'food'); st['F'] = (x, y, z)
    r.group('food', food); x, y, z = st['F']; lamp('lampfood', (x + .30, y + .06, z), 10., .95, 3.3); lamp('lampfood2', (x - .02, y + .16, z), 6., .9, 2.2)
    def hearth():
        x, y = 1.55, 1.95; z = fl(x, y); P = [wear.sack((x + .23 * math.cos(q), y + .23 * math.sin(q), z + .08), (.20, .17, .20), 'stones', i, sag=0, n=12, m=18, e=.6) for i, q in enumerate((.5, 2.6, 4.7))] + [I.turn((x, y, z + .17), [(.001, 0), (.10, .004), (.165, .05), (.18, .11), (.165, .17), (.135, .20), (.150, .215), (.14, .215), (.12, .195), (.15, .11), (.09, .02), (.001, .015)], 'pot', (4, 2), .01), I.turn((x, y, z + .32), [(.001, 0), (.14, 0)], 'spice-lentils')]; T.put(P, 'hearth'); f = r.nt.Fire(bpy, T, (x, y, z), 9., .10, 3); f.t = [(m_, o_, h_ * .42, p_, w_ * .62) for m_, o_, h_, p_, w_ in f.t]; s, o = T.smoke(None, (x, y, z + .36), 1.5, .10, .55, (.62, .56, .50), 4); st['fire'] = f; r.S.append(lambda t, c: (f(t, c), s(t, c)))
    pm = r.cast.Net('pot', .6); pm.p.inputs['Base Color'].default_value = (.035, .028, .024, 1); T._t['pot'] = pm.m; r.group('hearth', hearth)
    r.group('cloak', lambda: T.put(I.folded((-1.52, 2.17, fl(-1.6, 2.) + .45), .52, .34, 4, 'dye-brown', 3, 2, .034) + I.folded((-1.52, 2.17, fl(-1.6, 2.) + .582), .48, .32, 2, 'dye-wool', 5, 6, .030), 'cloak'))
    lamp('lampchest', (-1.07, 2.12, fl(-1.6, 2.) + .45), 17., 1.15, 3.7); lamp('lamptwo', (-.94, 2.26, fl(-1.6, 2.) + .45), 9., 1.0, 2.2); st['cam'] = K.cam(35, 2.8); return st
def cam(n, u, st):
    x, y, z = st['F']; e = S_(u)
    if n == 'cradle': return dict(a=(-1.75, -1.35, 1.22), b=(-1.55, -1.10, 1.18), to=(-.45, .6, .92), lens=32, fs=3.2)
    if n == 'lamp': return dict(a=(.30, -.20, 1.28), b=(-.05, .10, 1.24), to=(-1.52, 2.20, .80), lens=27, fs=2.8, sharp=2.7)
    if n == 'cradle2': return dict(a=(-1.55, -.72, .82), b=(-1.42, -.52, .74), to=(-.98, .52, .16), lens=38, fs=2.8)
    if n == 'bowls': return dict(a=(-1.25, -.62, .62), b=(.45, -.75, .78), to=(-.1, .62, .05), to2=(.95, .85, .16), lens=32, fs=3.2, sharp=1.35)
    if n == 'door': return dict(a=(-1.15, -.75, 1.22), b=(-.75, -.60, 1.18), to=(2.9, .75, .88), lens=28, fs=4., sharp=3.6)
    if n == 'warm': return dict(a=(-1.75, -1.55, 1.18), b=(-1.25, -1.45, 1.05), to=(.25, 1.35, .42), to2=(.55, 1.5, .42), lens=29, fs=3.5, sharp=2.6)
    if n == 'doorlight': return dict(a=(-.95, -.05, .92), b=(-.80, .02, .93), to=(2.9, .78, .62), lens=28, fs=3.2, sharp=2.2, sharp2=4.1)
    if n == 'cloth': return dict(a=(-.55, .75, .98), b=(-.72, .92, .95), to=(-1.42, 2.14, .60), lens=40, fs=2.4)
    if n == 'lamp2': return dict(a=(-.80, 1.42, .66), b=(-.86, 1.52, .655), to=(-1.12, 2.12, .56), lens=52, fs=2.)
    if n == 'warm2': return dict(a=(1.55, -1.70, 1.28), b=(.75, -1.25, 1.14), to=(-.8, 1.4, .55), to2=(-.75, 1.4, .55), lens=30, fs=2.8, sharp=3.0)
    if n == 'lamp3': return dict(a=(x - .85, y - .88, z + .42), b=(x - .62, y - .92, z + .34), to=(x + .12, y, z + .02), lens=40, fs=2.4)
    if n == 'warm3': return dict(a=(-2.35, -.55, .92), b=(-2.05, -.75, .98), to=(.9, .95, .42), lens=30, fs=4., sharp=2.6)
    if n == 'bread': return dict(a=(x - .55, y - .70, z + .34), b=(x - .30, y - .74, z + .32), to=(x - .06, y + .02, z + .03), lens=40, fs=2.6)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; r = st['r']; show, kind, ex, door, burn, fire = SHOW[n]
    if st['now'] != n:
        st['now'] = n; r.show(show.split()); s, h = SUN.get(n, ((.9, .2), .5)); r.light(kind, s, h); bpy.context.scene.view_settings.exposure = ex; st['ex'] = ex
        for o in bpy.data.objects:
            if o.name.startswith('mote'): o.hide_render = kind in ('night',)
        for k, l in st['L'].items(): l.l.hide_render = k not in burn.split(); l.f.hide_render = k not in burn.split()
        st['e'] = r.din.data.energy
    if n == 'door': door = 4 + 66 * S_(tt / 2.6); r.din.data.energy = st['e'] * (.06 + .94 * S_(tt / 2.6))
    if n == 'cradle': door = 66 - 62 * S_((tt - 2.2) / 2.2); r.din.data.energy = st['e'] * (1 - .93 * S_((tt - 2.2) / 2.2))
    if n == 'doorlight': door = 3 + 74 * S_(tt / .55) - 4 * math.sin(min(tt, 1.6) * 9) * math.exp(-tt * 2.6) * (tt > .5); r.din.data.energy = st['e'] * (.1 + .9 * S_(tt / .55))
    r.open(door); loc = stage.aim(r.K, st['cam'], S_(u) if n in ('bowls',) else u, **cam(n, u, st)); r.set(tt + 2, loc)
    for k, l in st['L'].items():
        if k in burn.split():
            l(tt + 1); g = 1 + (.55 if n == 'lamp2' else 0) * math.sin(tt * 13) * math.sin(tt * 5.1) * math.exp(-tt * .7) - (.62 * S_(tt / .5) * math.exp(-max(0, tt - .5) * 2.2) if n == 'doorlight' else 0); l.l.data.energy *= g; l.f.scale.z = max(.35, g); l.f.rotation_euler.y = (.5 * math.exp(-max(0, tt - .4) * 1.6) * S_(tt / .4) * math.cos(tt * 9) if n == 'doorlight' else .22 * math.sin(tt * 9) * math.exp(-tt * .7) if n == 'lamp2' else .04 * math.sin(tt * 5))
