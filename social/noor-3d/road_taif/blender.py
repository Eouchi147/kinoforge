"""The green town in the mountains (The Road): terraces and orchards, the steep path, doors that close, two rows of people who throw stones, a garden wall under vines and a plate of grapes, the town at sunrise.
The people in the street are nameless and seen from behind; those they aim at, the three leaders and the man with the grapes are never shown, nor anything that stands for them."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
SHOTS = stage.shots('road', 'taif'); SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 5, 'transparent_max_bounces': 24, 'denoising_prefilter': 'FAST'}; S_ = stage.soft; FX, GX = 600., 60.  # the slope with the town, and the garden, each at a place of its own
DAY = dict(sun=(-.60, .45), high=.72, power=8., warm=(1., .86, .68), sky=(.16, .36, .72), low=(.80, .80, .78), mid=(.52, .64, .80), gain=1.1); GOLD = dict(sun=(-.86, -.30), high=.42, power=8., warm=(1., .70, .42), sky=(.15, .32, .62), low=(1., .74, .48), mid=(.58, .60, .66), gain=1.)
HARD = dict(sun=(.45, .55), high=.85, power=9., warm=(1., .84, .64), sky=(.18, .38, .70), low=(.88, .80, .70), mid=(.58, .66, .74)); RISE = dict(sun=(.94, -.10), high=.16, power=7., warm=(1., .55, .30), sky=(.07, .14, .34), low=(1., .52, .28), mid=(.44, .36, .46), gain=1., glow=1.6)
A_ = dict(col=(.66, .72, .78), far=1100., most=.78); G_ = dict(col=(.80, .74, .68), far=2600., most=.72); N_ = dict(col=(.86, .78, .66), far=500., most=.7)
LIGHT = {'far': (GOLD, G_, .85), 'path': (GOLD, G_, .95), 'door1': (dict(HARD, sun=(-.60, -.34), high=.72), N_, .95), 'door2': (dict(HARD, sun=(-.60, -.34), high=.72), N_, 1.0), 'door3': (dict(HARD, sun=(-.60, -.34), high=.72), N_, 1.1), 'rows': (dict(HARD, sun=(.28, .90), high=.55), dict(col=(.90, .74, .54), far=170., most=.8), 1.25), 'stones': (dict(HARD, sun=(-.10, .75), high=1.1, power=10.), N_, 1.5), 'wall': (dict(GOLD, sun=(-.62, -.50), high=.62), N_, 1.0), 'shade': (dict(DAY, sun=(.30, .52), high=.95, power=9.), N_, 1.5), 'grapes': (dict(DAY, sun=(.52, .60), high=.60, power=9.), N_, 1.35), 'vines': (dict(GOLD, sun=(.55, .80), high=.34), dict(col=(.96, .76, .54), far=800., most=.72), 1.05), 'plate': (dict(GOLD, sun=(.62, .55), high=.46), N_, 1.4), 'town': (GOLD, G_, .85), 'dawn': (RISE, dict(col=(.74, .48, .40), far=2400., most=.75), 1.45), 'play': (dict(GOLD, sun=(-.50, -.42), high=.80), N_, 1.05), 'pray': (dict(RISE, sun=(-.92, -.26), high=.26, power=8., sky=(.12, .24, .52)), dict(col=(.95, .66, .46), far=2800., most=.70), .95)}
sm = lambda a, b, v: (lambda k: k * k * (3 - 2 * k))(np.clip((v - a) / (b - a), 0, 1)); PX = lambda y: 11 * np.sin(np.asarray(y, float) / 26) * sm(6, 60, np.asarray(y, float))
def slope(x, y):
    """a mountain side cut into terraces, a path that winds up through it, a shoulder on which the town stands"""
    import town as T; from kit3d import noise
    x, y = np.asarray(x, float), np.asarray(y, float); h = 74 * sm(8, 215, y) + 10 * sm(200, 330, y) + 6 * T.nz(x * .012 + 3, y * .012, 5) * sm(0, 90, y) + 2.0 * T.nz(x * .05, y * .05, 6) * sm(10, 60, y); st = 2.7; f = h / st - np.floor(h / st); te = (np.floor(h / st) + sm(.72, .94, f)) * st; w = np.abs(x - PX(y)); k = sm(1.2, 2.6, w) * sm(10, 22, y) * (1 - sm(196, 225, y)); h = h + (te - h) * k
    m = np.maximum(sm(250, 520, y), sm(170, 420, np.abs(x)) * sm(60, 260, y)); return h + m * (250 * noise(x / 520. + 4, y / 520. + 1, 6, 7, .42, ridge=True) + 26 * noise(x / 90., y / 90., 7, 6, .5, ridge=True) - 8) + .10 * T.nz(x * .5, y * .5, 4)
def build(bpy, ctx):
    import town as T, wear, cast, green, things as I; from kit3d import Kit, prop, noise
    M = stage.load('mk', 'alive_market/set.py'); cv = stage.load('cv', 'alive_caravan/set.py'); I.mats(); green.mats(); K = Kit(bpy); bpy.context.scene.cycles.transparent_max_bounces = 64; W = T.Winds(); C = cast.Cast(); g = np.random.default_rng(5); st = dict(K=K, T=T, W=W, C=C, cv=cv, sky=None, now=None, on={}); names = lambda: {o.name for o in bpy.data.objects}
    def part(name, fn): old = names(); fn(); st['on'][name] = [o for o in bpy.data.objects if o.name not in old]
    AS = f'{stage.N3}/assets/'; x = cast.Net('terrace', .95); p = T.pos; n = x.n('NewGeometry'); z = x.n('SeparateXYZ'); x.l(n.outputs['Normal'], z.inputs[0]); a = x.mul(x.tex(AS + 'rocky_terrain_02/diff.jpg', vec=p(x, 1 / 7.), box=True).outputs[0], (1.05, 1.0, .85)); b = x.mul(x.tex(AS + 'farm_soil/diff.jpg', vec=p(x, 1 / 6.), box=True).outputs[0], (1.7, 1.55, 1.35)); s = x.mul(x.tex(AS + 'rock_wall_10/diff.jpg', vec=p(x, 1 / 4.2), box=True).outputs[0], (1.55, 1.45, 1.3)); f = x.mul(b, a, x.ramp(x.noise(p(x, 1.), .06, 6), [(.30, (0, 0, 0)), (.46, (1, 1, 1))]), 'MIX'); c = x.mul(s, f, x.ramp(z.outputs['Z'], [(.62, (0, 0, 0)), (.86, (1, 1, 1))]), 'MIX')
    at = x.n('Attribute', attribute_name='way'); c = x.mul(c, x.mul(b, (1.15, 1.1, 1.0)), at.outputs['Fac'], 'MIX'); x.l(x.mul(c, x.ramp(x.noise(p(x, 1.), .02, 7), [(.32, (.72, .70, .66)), (.68, (1.15, 1.12, 1.05))])), x.p.inputs['Base Color']); x.l(x.bump(x.tex(AS + 'rock_wall_10/disp.jpg', True, p(x, 1 / 4.2), True).outputs[0], .16), x.p.inputs['Normal']); terr = x.m
    # the slope with its terraces, its orchards, its town
    def far():
        a = np.concatenate([-np.geomspace(121, 900, 70)[::-1], np.linspace(-120, 120, 620), np.geomspace(121, 900, 70)]); b = np.concatenate([-np.geomspace(6, 200, 30)[::-1], np.linspace(-5, 300, 820), np.geomspace(301, 1300, 110)]); X, Y = np.meshgrid(a, b); o = K.grid('slope', X + FX, Y, slope(X, Y), terr); at = o.data.attributes.new('way', 'FLOAT', 'POINT'); at.data.foreach_set('value', ((1 - sm(.8, 1.7, np.abs(X - PX(Y)))) * (Y < 215)).reshape(-1).astype(np.float32)); H = lambda x, y: float(slope(x, y)); st['H'] = H
        P = []; k = 0; roofs = []; VA = [(w, d, h, green.mesh(T.moved(T.house(-w / 2, -d / 2, w / 2, d / 2, h + 1.4, 400 + j, 's', 'stones' if j % 4 else 'house2'), (0, 0, -.6)), 'homes')) for j, (w, d, h) in enumerate(((8.6, 7, 3.6), (6.6, 6, 6.4), (7.4, 7.6, 3.4), (8.8, 6.4, 6.2), (6.2, 6.8, 3.8), (7.8, 5.8, 6.6), (9, 7.4, 3.5), (6.8, 6.2, 5.9), (7.2, 7.2, 3.7)))]
        for i in range(900):
            if k >= 74: break
            y = g.uniform(170, 262); x = g.normal() * 40; w, d, h, me = VA[int(g.integers(9))]
            if abs(x) > 92 or any(abs(x - q[0]) < (w + q[2]) / 2 + .9 and abs(y - q[1]) < (d + q[3]) / 2 + .9 for q in roofs): continue
            zz = H(x, y - d / 2); roofs.append((x, y, w, d, zz + h)); K.add('home', me, loc=(x + FX, y, zz - .5), rot=(0, 0, g.normal() * .10)); k += 1
        T.put([p for i, (a, b) in enumerate(((-50, -18), (-17.5, 10), (10.5, 38), (38.5, 70))) for p in T.moved(T.wall((a, 0), (b, 0), -3, 2.6 + .4 * (i % 2), 'stones', (), 70 + i, .6, .12, .5, .3), (FX, 163 + 3 * math.sin(i * 2), H((a + b) / 2, 163)))], 'townwall'); st['roofs'] = roofs
        tr = [green.mesh(green.tree(i, ['treeleaf', 'vineleaf', 'oliveleaf'][i % 3], 2600, True, .085), 'tree') for i in range(6)]; bu = [green.mesh(green.tree(20 + i, ['vineleaf', 'treeleaf'][i % 2], 1500, False, .10), 'bush') for i in range(4)]; S1, S2 = [], []
        for i in range(16000):
            y = g.uniform(14, 330); x = g.normal() * (30 + y * .34); w = abs(x - float(PX(y)))
            if w < 2.3 + .5 * g.random() or any(abs(x - q[0]) < q[2] / 2 + .6 and abs(y - q[1]) < q[3] / 2 + .6 for q in roofs): continue
            z0 = H(x, y); flat = abs(H(x, y + .7) - H(x, y - .7)) < .75
            if not flat: continue
            if noise(np.array([[x / 22. + 5]]), np.array([[y / 22.]]), 3, 3)[0, 0] > .50: len(S1) < 1500 and S1.append((x + FX, y, z0 - .1, g.uniform(0, 6.3), g.uniform(2.6, 5.6) * (.65 if w < 5 else 1)))
            else: len(S2) < 4200 and S2.append((x + FX, y, z0 - .05, g.uniform(0, 6.3), g.uniform(.8, 1.7)))
        green.many(K, tr, S1); green.many(K, bu, S2); B = [m for m in (prop(K, q) for q in ('namaqualand_boulder_03', 'namaqualand_boulder_02', 'rock_09')) if m]
        for i in range(420): y = 5 + 70 * g.random() ** 1.6; x = float(PX(y)) + g.choice([-1, 1]) * (1.0 + abs(g.normal()) * 1.8); s = .10 * 6 ** (g.random() ** 2); m = B[i % len(B)]; K.add('stone', m, loc=(x + FX, y, H(x, y) - s * .1), rot=(g.normal() * .3, g.normal() * .3, g.uniform(0, 6.3))).scale = (s / max(m['size']),) * 3
        st['smoke'] = [T.smoke(None, (q[0] + FX, q[1], q[4] - .3), 11., .9, .42, (.80, .72, .66), i) for i, q in enumerate(roofs[::9][:7])]
        st['doves'] = M.Doves(16, (FX - 26, 150, 72), (FX + 34, 190, 84), 5.4, 7., 1.5, 5); st['doves2'] = M.Doves(14, (FX - 6, 128, 66), (FX + 40, 210, 92), 5.4, 5., 1.4, 8)
    part('far', far)
    # a street of the town: stone houses, a real door on its hinges, a window with shutters
    gz = st['gz'] = lambda x, y: float(.9 * M.ground(x, y) + .035 * y)
    def leaf(at, w, h, side, seed, ring=True):
        e = K.empty('leaf', at); L = [T.box((0, -side * w / 6 * (i + .5), h / 2), (.055, w / 6 - .008, h - .02 * (i % 2)), 'door') for i in range(6)] + [T.box((-.05, -side * w / 2, z), (.05, w - .05, .12), 'door') for z in (h * .16, h * .52, h * .86)]
        if ring: L += [wear.tube([(-.078 - .028 * math.sin(a), -side * (w - .15) + .058 * math.cos(a), h * .54 - .06 + .058 * math.sin(a)) for a in np.linspace(0, 6.28, 18)[:-1]], .0095, 'darkiron', 6, closed=True), T.box((-.05, -side * (w - .15), h * .54), (.05, .07, .08), 'darkiron')]
        o = T.put(L, 'leafo'); o.parent = e; return e
    def street():
        X = np.concatenate([-np.geomspace(4.2, 70, 20)[::-1], np.linspace(-4, 4, 110), np.geomspace(4.2, 70, 20)]); Y = np.concatenate([-np.geomspace(8, 60, 12)[::-1], np.linspace(-7.8, 44, 620), np.geomspace(45, 160, 20)]); X, Y = np.meshgrid(X, Y); K.grid('street', X, Y, .9 * M.ground(X, Y) + .035 * Y, T.mat('street')); clear = lambda P: [p for p in P if p[3] != 'inside']
        for i, (sd, a, b, h) in enumerate(((1, -7, -1, 6.2), (1, 11, 17.5, 3.8), (1, 17.6, 24, 6.4), (1, 24.1, 31, 3.7), (1, 31.1, 38, 6.0), (-1, -7, -.5, 3.7), (-1, -.4, 6, 6.4), (-1, 6.1, 12.6, 3.6), (-1, 12.7, 19, 6.2), (-1, 19.1, 26, 3.8), (-1, 26.1, 33, 6.3), (-1, 33.1, 40, 3.8))): o = 3.0 + .25 * math.sin(i * 2.3); T.put(T.moved(T.house(o if sd > 0 else -o - 6, a, o + 6 if sd > 0 else -o, b, h + .6, 500 + i, 'w' if sd > 0 else 'e', ['stones', 'house2', 'stones'][i % 3]), (0, 0, .035 * a - .1)), 'house')
        z = .035 * 5; P = clear(T.wall((3.0, 10.9), (3.0, -.9), -.3, 6.3, 'stones', [(10.9 - 5.75, 10.9 - 4.45, -1, 2.35), (10.9 - 8.6, 10.9 - 7.7, 1.15, 2.25), (10.9 - 2.4, 10.9 - 1.6, 3.7, 4.5), (10.9 - 8.4, 10.9 - 7.6, 3.7, 4.5)], 77, .5, .07)) + [T.box((5.2, 5, 3.1), (.1, 12, 6.4), 'house2'), T.box((4.2, 5, 6.1), (3.2, 12, .3), 'roof'), T.box((3.15, 5.1, 2.46), (.42, 1.9, .20), 'palmwood'), T.box((3.15, 8.15, 2.32), (.42, 1.3, .15), 'palmwood'), T.box((3.05, 8.15, 1.10), (.55, 1.1, .10), 'palmwood'), T.box((2.70, 5.1, .06), (.8, 1.9, .24), 'stones')] + [T.box((3.28, y, 1.15), (.16, .10, 2.4), 'palmwood') for y in (4.42, 5.78)] + [T.box((3.4, y, 4.1), (.04, .9, .9), 'inside') for y in (2., 8.)]; T.put(P, 'big', (0, 0, z))
        st['L1'] = leaf((3.30, 5.73, z + .06), .64, 2.26, 1, 1); st['L2'] = leaf((3.30, 4.47, z + .06), .64, 2.26, -1, 2); st['S1'] = leaf((3.10, 8.58, z + 1.17), .42, 1.06, 1, 3, False); st['S2'] = leaf((3.10, 7.72, z + 1.17), .42, 1.06, -1, 4, False)
        P = []
        for i, (x, y, h) in enumerate(((2.55, 6.5, .72), (2.5, 7.05, .5), (-2.5, 4.2, .7), (-2.6, 9.4, .6), (2.5, 13.2, .7), (-2.5, 15.8, .7))): P += T.jar((x, y, gz(x, y) - .01), h, 'clay', i, i % 3)
        P += T.basket((2.45, 3.5, gz(2.4, 3.5)), .30, .30, 'spice-figs', 5) + T.basket((-2.5, 5.2, gz(-2.5, 5.2)), .28, .28, 'spice-almonds', 6)
        for i in range(900): x, y = g.uniform(-2.7, 2.7), g.uniform(-4, 24); r = g.uniform(.008, .034) if i > 90 else g.uniform(.03, .055); P.append(wear.sack((x, y, gz(x, y)), (r * 2, r * 2.3, r * 1.3), 'stones', i, sag=0, n=7, m=9, e=.9))
        T.put(P, 'things'); W.add(T.awning((-3.1, 12, 3.4), (3.1, 12.1, 3.7), (3.1, 14.2, 3.6), (-3.1, 14.1, 3.3), .5, seed=4, amp=1.4), 'dye-cream', (5, 2)); q = [[p for p in green.sprig(60 + i, 1.5, 24, .9)] for i in range(4)]; T.put([p for i in range(11) for p in T.moved(q[i % 4], (2.90, -.4 + i * .5 + .2 * math.sin(i * 3), 5.2 + .4 * math.sin(i) + z), 180 + 20 * math.sin(i * 1.7))], 'creeper')
        st['hill'] = stage.hills(120., 900., .55)
    part('street', street)
    def people():
        for i in range(22):
            sd = 1 if i % 2 else -1; y = 3.6 + (i // 2) * 1.28 + g.normal() * .15; x = sd * (1.62 + .30 * g.random()); f = (270 if sd > 0 else 90) + sd * g.uniform(-34, 10); el = i % 3 == 0; C.add('elder' if el else 'man', ['m_gestic_talk_neutral_01', 'm_gestic_talk_relaxed_01'][i % 2] if i % 4 else 'm_gestic_presentation_right_01', ('turban', 'veil'), at=(x, y, 0), face=f, ground=gz, phase=int(g.integers(60)), smooth=1 if i < 5 else 0, robe=['wool', 'grey', 'rust', 'olive', 'sand', 'indigo', 'cream', 'madder'][i % 8], head=['linen', 'madder', 'cream', 'saffron', 'grey', 'wool'][i % 6], size=g.uniform(.95, 1.03))
    part('people', people)
    def stones():  # the stones that are thrown: each flies in a bow, lands, jumps twice, rolls and lies still
        st['fly'] = []; me = [green.mesh([wear.sack((0, 0, 0), (1, .84, .66), 'stones', 30 + i, sag=0, n=14, m=18, e=.8)], 'pebble') for i in range(4)]
        for i in range(46): sd = g.choice([-1, 1]); o = K.add('thrown', me[i % 4]); s = g.uniform(.035, .075); o.scale = (s,) * 3; y1 = g.uniform(1.2, 13); st['fly'].append((o, s, (sd * 1.55, y1 + g.uniform(-1, 2.2), 1.55), (g.uniform(-.75, .75), y1), g.uniform(-1.0, 6.4), g.uniform(.45, .7), g.uniform(-9, 9, 3), g.uniform(0, 6)))
        st['dust'] = cv.Dust(24, lambda k, t: (.7 * math.sin(k * 2.4), 2 + (k * 1.31) % 12, gz(0, 2 + (k * 1.31) % 12) + .02), col=(.95, .76, .54), size=(.06, .55), life=1.5, dens=.40, wind=(.12, .1), seed=3)
    part('stones', stones)
    def play():  # what the grandchildren will play with: a ball of cloth, small animals of clay on a doorstep, two kids of the goats
        st['ball'] = T.put([wear.sack((0, 0, 0), (.23, .23, .225), 'dye-madder', 3, sag=0, e=.95)] + [wear.tube([(.118 * math.cos(a) * math.cos(q), .118 * math.sin(a), .118 * math.cos(a) * math.sin(q)) for a in np.linspace(0, 6.28, 26)[:-1]], .0055, 'rope', 5, closed=True) for q in (0, 1.05, 2.1)], 'ball'); P = []
        for i, (x, y, a) in enumerate(((2.42, 4.70, 200), (2.46, 4.98, 175), (2.40, 5.30, 160))): P += T.moved([wear.sack((0, 0, .062), (.115, .045, .05), 'clay', i, sag=.1, n=14, m=18), wear.sack((.066, 0, .098), (.046, .030, .032), 'clay', i + 5, sag=0, n=10, m=12)] + [wear.tube([(sx * .036, sy * .013, .05), (sx * .040, sy * .015, 0)], [.009, .008], 'clay', 7) for sx in (-1, 1) for sy in (-1, 1)] + [wear.tube([(.062, sy * .010, .108), (.050, sy * .020, .132)], [.004, .002], 'clay', 5) for sy in (-1, 1)] + [wear.tube([(.045, 0, .072), (.066, 0, .096)], .013, 'clay', 7)], (x, y, z0 := .035 * 5 + .185), a)
        T.put(P, 'toys'); C.add('goat', 'walk', (), at=(.9, 7.2, 0), face=20, ground=gz, size=.55, smooth=1); C.add('goat2', 'stand', (), at=(-.8, 9.2, 0), face=60, ground=gz, size=.55, smooth=1)
    part('play', play)
    # the garden: a wall of stones, a roof of vines with grapes, rows of vines, a flat stone in the shade
    G = st['G'] = lambda x, y: float(.05 * T.nz(np.asarray(x) * .6, np.asarray(y) * .6, 5) + .012 * T.nz(np.asarray(x) * 3., np.asarray(y) * 3., 6))
    def garden():
        a = np.concatenate([-np.geomspace(9.1, 300, 40)[::-1], np.linspace(-9, 9, 300), np.geomspace(9.1, 300, 40)]); b = np.concatenate([-np.geomspace(7.1, 200, 34)[::-1], np.linspace(-7, 26, 460), np.geomspace(26.3, 400, 40)]); X, Y = np.meshgrid(a, b); r = sm(60, 200, np.hypot(X, Y)); K.grid('garden', X + GX, Y, .05 * T.nz((X + GX) * .6, Y * .6, 5) + .012 * T.nz((X + GX) * 3., Y * 3., 6) - 14 * r, T.mat('street')); m = [m_ for m_ in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09', 'namaqualand_boulder_03')) if m_]
        for r_ in range(7):  # laid stone by stone
            for i in range(44):
                x = -9 + 18 * (i + .5 * (r_ % 2)) / 43; me = m[int(g.integers(len(m)))]; s = g.uniform(.44, .60); o = K.add('wallstone', me, loc=(GX + x, g.normal() * .03, .02 + r_ * .245 + g.normal() * .02), rot=(g.normal() * .25, g.normal() * .25, g.choice([0, math.pi]) + g.normal() * .2)); o.scale = (s / max(me['size']), s / max(me['size']) * 1.05, .40 / max(me['size']))
        T.put(T.wall((-9.2, -.17), (9.2, -.17), -.3, 1.70, 'stones', (), 4, .34, .05, .12, .10) + T.wall((9.2, .17), (-9.2, .17), -.3, 1.70, 'stones', (), 5, .34, .05, .12, .10), 'core', (GX, 0, 0)); P = []
        for x in np.arange(-8, 8.1, 2.65):
            for y in (.55, 3.6, 6.7): P.append(wear.tube([(x + .05 * math.sin(x * 3 + y), y, -.1), (x + .04, y, 1.2), (x, y, 2.32)], [.065, .055, .05], 'vinewood', 9)); 
        for y in (.55, 3.6, 6.7): P.append(wear.tube([(-8.4, y, 2.36), (0, y, 2.32), (8.4, y, 2.36)], .045, 'pole', 8, uv=(1, 6)))
        for x in np.arange(-8.2, 8.3, .92): P.append(wear.tube([(x, -.35, 2.42), (x + .05, 3.6, 2.38), (x, 7.1, 2.43)], .026, 'pole', 7, uv=(1, 5)))
        for i, (x, y) in enumerate(((-5.4, .9), (-.2, .95), (5.1, .85), (-2.6, 6.4), (2.9, 6.5))): P.append(wear.tube([(x, y, -.1), (x + .10, y + .05, .6), (x - .06, y - .04, 1.3), (x + .10, y + .02, 1.95), (x + .5, y + .4, 2.40), (x + 1.4, y + 1.2, 2.45)], [.075, .06, .055, .045, .035, .02], 'vinewood', 9))
        T.put(P, 'arbour', (GX, 0, 0)); sp = [green.mesh(green.sprig(i, 1.15, 22, .16 + .12 * (i % 3)), 'sprig') for i in range(8)]; S = []
        for i in range(620):
            x, y = g.uniform(-8.6, 8.4), g.uniform(-.75, 7.2)
            if noise(np.array([[x * .9 + 9]]), np.array([[y * .9]]), 4, 3)[0, 0] < .33: continue
            S.append((GX + x, y, 2.44 + .10 * g.random(), g.uniform(0, 6.3), g.uniform(.75, 1.15)))
        for i in range(80): x = g.uniform(-8.6, 8.6); S.append((GX + x, -.30, 2.30 - .25 * g.random(), -math.pi / 2 + g.normal() * .5, g.uniform(.8, 1.2)))  # some hang over the wall
        green.many(K, sp, S, 'vine'); bu = [green.mesh(green.grapes((0, 0, 0), .19 + .015 * i, 40 + i, .0122, False, 190), 'bunch') for i in range(5)]; O = st['bunch'] = []
        for i in range(120): x, y = g.uniform(-8, 8), g.uniform(-.2, 7); O.append(K.add('bunch', bu[i % 5], loc=(GX + x, y, 2.24 - .10 * g.random()), rot=(0, 0, g.uniform(0, 6.3))))
        for i, (x, y, z) in enumerate(((.62, 2.15, 1.72), (.86, 2.45, 1.80), (.42, 2.62, 1.86), (1.10, 2.10, 1.90))): o = K.add('bunch', bu[i], loc=(GX + x, y, z), rot=(0, 0, i * 1.3)); O.append(o); T.put([wear.tube([(0, 0, 0), (.015, 0, .3), (0, 0, 2.40 - z)], .0045, 'vinewood', 5)] + [q for j in range(3) for q in [green.leaf((.01, 0, .12 + .09 * j), (math.cos(j * 2.2 + i), math.sin(j * 2.2 + i), -.35), (0, 0, 1), .13)]], 'stalk', (GX + x, y, z + .05))
        gr = [green.mesh([wear.tube([(0, 0, -.05), (.03, .01, .4), (-.02, 0, .8)], [.05, .04, .03], 'vinewood', 7)] + [q for j in range(7) for q in T.moved(green.sprig(70 + i * 7 + j, .85, 15, .55), (0, 0, .78), j * 52)], 'stock') for i in range(4)]; S = []
        for r_ in range(9):
            for k in range(26): S.append((GX - 22 + k * 1.75 + g.normal() * .12, 9.6 + r_ * 2.4, G(GX, 9) - .02, g.uniform(0, 6.3), g.uniform(.9, 1.15)))
        green.many(K, gr, S, 'stock'); P = [wear.sack((.55, 1.95, .075), (1.25, .86, .19), 'stones', 7, sag=.02, e=.42, n=40, m=60)]; z = st['zt'] = .172
        P += I.turn((.60, 1.92, z), [(.001, .006), (.07, .004), (.16, .010), (.205, .028), (.225, .046), (.228, .052), (.216, .050), (.195, .036), (.15, .020), (.001, .016)], 'turned', (3, 1)) and [I.turn((.60, 1.92, z), [(.001, .006), (.07, .004), (.16, .010), (.205, .028), (.225, .046), (.228, .052), (.216, .050), (.195, .036), (.15, .020), (.001, .016)], 'turned', (3, 1))]; P += I.cup((.98, 2.12, z - .01), .042, .080, 'clay', 2); T.put(P, 'table', (GX, 0, 0)); st['full'] = []; st['some'] = []
        for i, (x, y, a, k, L) in enumerate(((-.05, .05, 20, 1, .19), (.06, -.06, 200, 1, .17), (.02, .08, 100, 0, .18), (-.06, -.05, 290, 0, .16))): o = T.put(T.moved(green.grapes((0, 0, 0), L, 80 + i, .0112, True, 60), (.60 + x, 1.92 + y, z + .018 + .012 * (i > 1)), a), 'lying', (GX, 0, 0)); st['full' if not k else 'some'].append(o)
        P = []
        for i in range(90): x, y = g.uniform(-6, 6), g.uniform(-3.5, 6.5); P.append(green.leaf((x, y, G(GX + x, y) + .012), (g.normal(), g.normal(), .05), (.2 * g.normal(), .2 * g.normal(), 1), g.uniform(.07, .12), 'dryvine', .30))
        q = cast.Net('dryvine', .85); q.p.inputs['Base Color'].default_value = (.32, .19, .075, 1); T._t['dryvine'] = q.m
        for i in range(700): x, y = g.uniform(-8, 8), g.uniform(-6.5, 8); r = g.uniform(.006, .024) if i > 40 else g.uniform(.03, .06); P.append(wear.sack((x, y, G(GX + x, y)), (r * 2, r * 2.3, r * 1.3), 'stones', i, sag=0, n=7, m=9, e=.9))
        P += T.jar((-1.9, .62, G(GX - 1.9, .6)), .62, 'clay', 4, 1) + T.basket((-1.25, .70, G(GX - 1.25, .7)), .26, .26, None, 6); T.put(P, 'ground', (GX, 0, 0)); gr = stage.load('cv_hills', 'cave_hills/blender.py'); st['grass'] = gr.Grass(bpy, cast, 240, lambda q_, i_: (GX + q_.uniform(-8.5, 8.5), (q_.uniform(-.55, -.25) if q_.random() < .4 else q_.uniform(.25, 8))), 3, G)
    part('garden', garden); st['cam'] = K.cam(35, 2.8); return st
USE = {'far': 'far', 'path': 'far', 'town': 'far', 'dawn': 'far', 'pray': 'far', 'door1': 'street', 'door2': 'street', 'door3': 'street', 'rows': 'street people stones', 'stones': 'street stones', 'play': 'street play', 'wall': 'garden street', 'shade': 'garden', 'grapes': 'garden', 'vines': 'garden', 'plate': 'garden'}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; T, K, H, G = st['T'], st['K'], st['H'], st['G']; hr = lambda L, v: [setattr(o, 'hide_render', bool(v)) for o in L]; e = S_(u); keep = ('sprig', 'stock0', 'tree', 'bush', 'pebble', 'bunch0')
    if st['now'] != n:
        st['now'] = n; L, A, x = LIGHT[n]; st['sky'] = st['cv'].heaven(old=st['sky'], **L); T.haze(**A); T.finish(); bpy.context.scene.view_settings.exposure = x; on = USE[n].split()
        for k, L in st['on'].items(): hr([o for o in L if o.type != 'LIGHT' and not (o.parent is None and tuple(o.location) == (0, 0, 0) and o.name.split('.')[0] in ('sprig', 'stock', 'tree', 'bush', 'pebble', 'bunch', 'homes'))], k not in on)
        hr([st['hill']], USE[n] == 'far'); n == 'wall' and hr([o for o in st['on']['street'] if o != st['hill']], True); hr(st['full'], n == 'plate')
    st['C'].set(tt + .5); st['W'].set(t * .9 + 1); aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w); s = lambda x, y, h: (FX + x, y, H(x, y) + h); loc = None; D = lambda k, v: setattr(st[k].rotation_euler, 'z', math.radians(v)); gz = st['gz']
    D('L1', 4); D('L2', -4); D('S1', -160); D('S2', 160)
    if n == 'far': loc = aim(s(-7, -34, 1.8), s(-4.5, -30, 2.4), (FX + 4, 150, 50), lens=33, fs=8, sharp=60.)
    if n == 'path': y = 13.; loc = aim(s(float(PX(y)) + .1, y, .75), s(float(PX(y + 2)) + .1, y + 2, .95), s(float(PX(38)), 38, 3.2), s(float(PX(40)), 40, 4.2), lens=26, fs=4., sharp=6.)
    if n == 'town': loc = aim((FX - 74, 118, H(-60, 160) + 26), (FX - 62, 122, H(-60, 160) + 29), (FX + 8, 212, H(0, 200) + 3), lens=32)
    if n == 'dawn': loc = aim((FX - 34, 122, H(-20, 160) + 13), (FX - 26, 126, H(-20, 160) + 17), (FX + 22, 230, H(0, 220) + 6), lens=34)
    if n == 'pray': loc = aim((FX + 46, 136, H(30, 170) + 16), (FX + 40, 142, H(30, 170) + 20), (FX - 6, 216, H(0, 210) + 4), lens=34)
    if n == 'door1': k = 1 - S_((tt - 1.5) / 1.5); D('L1', 3 + 78 * k); D('L2', -3 - 78 * k); loc = aim((-1.5, 2.6, 1.75), (-.7, 3.0, 1.68), (3.0, 5.2, 1.55), lens=27, fs=4.)
    if n == 'door2': k = S_((tt - 1.3) / .9); D('S1', -128 + 128 * k); D('S2', 128 - 128 * S_((tt - 1.7) / .9)); loc = aim((.35, 7.3, 1.80), (.62, 7.45, 1.84), (3.05, 8.12, 1.95), lens=38, fs=2.8)
    if n == 'door3': k = 1 - S_((tt - .9) / .55); D('L1', 1.); D('L2', -62 * k); loc = aim((1.55, 4.75, 1.44), (1.72, 4.85, 1.42), (3.2, 5.05, 1.42), lens=38, fs=2.6, sharp=1.55)
    if n in ('rows', 'stones'):
        for o, z, (x0, y0, h0), (x1, y1), t0, fl, sp, a0 in st['fly']:
            a = tt - (t0 if n == 'rows' else t0 * .30 - .1); y0, y1 = (y0, y1) if n == 'rows' else (y0 * .10 + 2.4, y1 * .10 + 2.45); x1 = x1 if n == 'rows' else x1 * .75; g1 = gz(x1, y1) + z * .3; dx, dy = (x1 - x0) / fl, (y1 - y0) / fl; o.hide_render = a < 0
            if a < fl: k = max(a, 0) / fl; p = (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, h0 + (g1 - h0) * k * k + .35 * 4 * k * (1 - k)); r = a
            else:
                b = a - fl; b1, b2 = .24, .15; sl = lambda v: 1 - math.exp(-v * 3.2); d = .10 * sl(b) * fl; h = .16 * 4 * (b / b1) * (1 - b / b1) if b < b1 else .05 * 4 * ((b - b1) / b2) * (1 - (b - b1) / b2) if b < b1 + b2 else 0.; p = (x1 + dx * d * 1.6, y1 + dy * d * 1.6, 0); p = (p[0], p[1], gz(p[0], p[1]) + z * .3 + h); r = fl + .5 * sl(b)
            o.location = p; o.rotation_euler = tuple(a0 + v * r for v in sp)
        if n == 'rows': loc = aim((.25, -1.7, .62), (.10, .2, .70), (0, 12, 1.45), lens=27, fs=4., sharp=5.)
        else: loc = aim((.30, 1.45, .26), (.22, 1.62, .24), (0, 3.6, .22), lens=34, fs=2.6, sharp=1.5)
        st['dust'](tt + 3, loc)
    if n == 'play':
        a = min(tt, 3.6); y = 8.8 - 5.0 * (1 - math.exp(-a * .75)) ; x = .55 + .9 * (1 - math.exp(-a * .5)); st['ball'].location = (x, y, gz(x, y) + .115 + .10 * abs(math.sin(a * 5.2)) * math.exp(-a * 1.1)); st['ball'].rotation_euler = ((y - 8.8) / .115, 0, .3); loc = aim((.75, 2.35, .52), (.95, 2.65, .50), (1.9, 6.0, .50), lens=32, fs=2.8, sharp=2.7)
    if n == 'wall': loc = aim((GX - 3.6, -5.6, 1.35), (GX - 2.4, -4.9, 1.32), (GX + .9, 0, 1.45), lens=28, fs=4., sharp=5.)
    if n == 'shade': loc = aim((GX - 1.1, 3.0, .62), (GX - .4, 2.8, .56), (GX - 1.25, .30, .55), (GX - .9, .30, .55), lens=30, fs=3.2, sharp=2.4)
    if n == 'grapes': k = S_((tt - 1.5) / 3.1); a = stage.mix((GX + .20, 1.05, 1.72), (GX + .10, 1.08, .92), k); loc = aim(a, tuple(p + d for p, d in zip(a, (.10, .06, 0))), stage.mix((GX + .72, 2.30, 1.70), (GX + .62, 1.94, .20), k), lens=36, fs=2.6)
    if n == 'plate': loc = aim((GX + 1.30, 1.30, .56), (GX + 1.12, 1.42, .48), (GX + .60, 1.93, .20), lens=42, fs=2.4)
    if n == 'vines': loc = aim((GX - 5., 7.6, 1.7), (GX - 4., 8.0, 2.1), (GX + 3, 26, 1.1), lens=30, fs=4., sharp=5.)
    if USE[n] == 'far': [f(tt + 2, loc) for f, _ in st['smoke']]; [d(tt) for d in (st['doves'], st['doves2'])]; hr([o[0] for o in st['doves'].o], n not in ('town', 'far')); hr([o[0] for o in st['doves2'].o], n not in ('pray', 'dawn'))
    if 'garden' in USE[n]: [setattr(o.rotation_euler, 'x', .05 * math.sin(t * 1.4 + j)) for j, o in enumerate(st['bunch'])]
