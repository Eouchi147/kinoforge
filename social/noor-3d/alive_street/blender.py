"""A street tonight in Ramadan: lanterns from wall to wall, lit shops, the ground still wet, families on their way to the mosque at its end (the trailer, 'a night that is worth more than your whole life'; The Night of Decree).
Everybody is of today, nameless and seen from behind; the shops carry no names."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'alive'), os.path.join(H, '..')]
SHOTS = [dict(name='walk', dur=3.5), dict(name='lanterns', dur=.625)]
SETTINGS = {'samples': 36, 'look': 'AgX - Medium High Contrast', 'exposure': .85, 'max_bounces': 5, 'denoising_prefilter': 'FAST'}
HALF = 3.9
def load(name, path): s = importlib.util.spec_from_file_location(name, os.path.join(H, '..', path)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def bend(y): return .9 * math.sin(max(0., y - 6) / 17.)
def rect(x0, z0, x1, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
class Street:
    def __init__(s, bpy):
        import cast, town as T, wear; from kit3d import Kit, tile, prop, lin
        s.T, s.wear, s.prop, s.bpy = T, wear, prop, bpy; K = s.K = Kit(bpy); s.g = np.random.default_rng(11); s.C = cast.Cast(); s.L = []; M = s.M = {}
        for i, (t, c) in enumerate((('painted_plaster_wall', '#e8c9a0'), ('beige_wall_001', '#d9b98f'), ('peeling_painted_wall', '#cfd2c2'), ('painted_plaster_wall', '#d79f7d'), ('beige_wall_001', '#e9dcc2'))): M[f'wall{i}'] = tile(K, f'wall{i}', t, 2.8, c, bump=1.1)
        for i, c in enumerate(('#2f5a4c', '#6b3a24', '#39566f', '#7d6a45')): M[f'shut{i}'] = tile(K, f'shut{i}', 'blue_painted_planks' if i % 2 == 0 else 'brown_planks_03', .9, c, sat=.35)
        M['frame'] = K.mat('frame', '#3b2a1d', .6); M['iron'] = K.mat('iron', '#17140f', .5, .7); M['stone'] = tile(K, 'stone', 'beige_wall_001', 1.6, '#c9b395'); M['in'] = K.mat('in', '#c99a63', .9); M['dark'] = K.mat('dark', '#0d1118', .25); M['crate'] = tile(K, 'crate', 'brown_planks_03', .7, '#c69a63')
        M['lit'] = [K.mat(f'lit{i}', c, .8, emit=e) for i, (c, e) in enumerate((('#ffbe72', 1.5), ('#ffd19a', .8), ('#ff9f55', 1.0)))]
        M['glass'] = [K.mat(f'fan{i}', c, .25, emit=e) for i, (c, e) in enumerate((('#ffa52e', 2.4), ('#f0300f', 2.2), ('#129a7a', 1.7), ('#ffc04d', 2.4), ('#1f57d8', 2.0)))]
        x = cast.Net('wet', .5); d = x.tex(f'{H}/../assets/cobblestone_floor_08/diff.jpg', vec=T.pos(x, 1 / 2.4)).outputs[0]; h = x.tex(f'{H}/../assets/cobblestone_floor_08/disp.jpg', True, T.pos(x, 1 / 2.4)).outputs[0]; w = x.ramp(x.noise(T.pos(x, 1.), .55, 5), [(.42, (0, 0, 0)), (.60, (1, 1, 1))]); x.l(x.mul(x.mul(d, (.62, .55, .50)), x.mul(d, (.30, .27, .26)), w, 'MIX'), x.p.inputs['Base Color']); r = x.n('Mix', data_type='FLOAT'); x.l(w, r.inputs[0]); r.inputs[2].default_value = .55; r.inputs[3].default_value = .09; x.l(r.outputs[0], x.p.inputs['Roughness']); x.p.inputs['Specular IOR Level'].default_value = .5; x.l(x.bump(h, .020), x.p.inputs['Normal']); M['wet'] = x.m
        K.box('ground', (60, 140, .2), M['wet'], 0, loc=(0, 40, -.1))
    def lantern(s, x, y, z, i, size=1., light=0., drop=.35):
        """a tin lantern with coloured glass, six-sided, on a cord"""
        K = s.K; k = i % 5
        if ('b', k) not in s.M: s.M['b', k] = K.lathe('fanus', [(.055, -.19), (.085, -.17), (.125, .02), (.085, .13), (.05, .145)], s.M['glass'][k], 6).data; s.bpy.data.objects.remove(s.bpy.data.objects['fanus'])
        if 'tin' not in s.M: s.M['tin'] = [K.lathe('t', p, K.mat('tin', '#8a6a35', .4, .9), 6).data for p in ([(0, -.235), (.075, -.225), (.09, -.175), (.06, -.17)], [(.09, .125), (.10, .145), (.045, .235), (.015, .26), (0, .265)])] + [s.T.put([s.wear.tube([(r * math.cos(a), r * math.sin(a), z) for r, z in ((.057, -.19), (.088, -.17), (.129, .02), (.088, .13))], .0065, 'brass', 5) for a in np.linspace(0, 2 * math.pi, 7)[:-1]], 't').data]; [s.bpy.data.objects.remove(o) for o in list(s.bpy.data.objects) if o.name.split('.')[0] == 't']  # upright ribs only: a ring round the glass would draw a cross on it
        if ('cord', drop) not in s.M: o = K.lathe('t', [(.004, .26), (.004, .26 + drop)], s.M['iron'], 5); s.M['cord', drop] = o.data; s.bpy.data.objects.remove(o)  # never above the string it hangs on
        e = K.empty('lantern', (x, y, z + drop + .26)); e.scale = (size,) * 3; e.rotation_euler.z = i * .7
        for m in [s.M['b', k], s.M['cord', drop]] + s.M['tin']: K.add('l', m, par=e, loc=(0, 0, -drop - .26))
        if light: K.point((x, y, z), light, ('#ffb45e', '#ff7a50', '#8ee6cf', '#ffc67a', '#9ab8ff')[k], .10)
        s.L.append((e, i))
    def house(s, side, y0, y1, storeys, seed, shop):
        """one house front: a wall with real openings, shutters, some windows awake, balconies, a cornice; x runs along the street"""
        K, M, g = s.K, s.M, np.random.default_rng(seed); w = y1 - y0; ym = (y0 + y1) / 2; h = 3.5 + 3.05 * (storeys - 1) + .5; b = s.K.empty('house', (bend(ym) + side * HALF, ym, 0)); b.rotation_euler = (0, 0, -side * math.pi / 2 - math.atan((bend(y1) - bend(y0)) / w)); m = M[f'wall{seed % 5}']; sh = M[f'shut{seed % 4}']; holes = []; n = max(2, int(w / 2.1)); add = lambda size, at, mat, bev=.012: K.box('p', size, mat, bev, loc=at, par=b)
        # in this house's own axes: x along the front, -y out to the street, z up
        xs = [(-w / 2 + w * (i + .5) / n) for i in range(n)]
        if shop: holes.append(rect(-w / 2 + .55, .0001, w / 2 - 1.55, 2.75)); holes.append(rect(w / 2 - 1.25, .0001, w / 2 - .35, 2.3))
        else: holes.append(rect(-.6, .0001, .6, 2.45))
        for f in range(1, storeys):
            for x in xs: holes.append(rect(x - .46, 3.5 + 3.05 * (f - 1) + .75, x + .46, 3.5 + 3.05 * (f - 1) + 2.35))
        o = K.flat('front', [rect(-w / 2, 0, w / 2, h)] + holes, .34, .012, m, par=b); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .17, 0); add((w, 5, .2), (0, 2.6, h - .3), m); add((w + .1, .34, .16), (0, -.02, h - .08), M['stone'], .04); add((w + .04, .16, .12), (0, -.04, 3.32), M['stone'], .03); add((w, .12, .45), (0, -.05, .22), M['stone'], .03)
        for f in range(1, storeys):
            z = 3.5 + 3.05 * (f - 1) + .75
            for j, x in enumerate(xs):
                on = g.random() < .55; add((1.0, .04, 1.7), (x, .36, z + .8), M['lit'][int(g.integers(3))] if on else M['dark'], 0)
                for dx in (-.44, 0, .44): add((.05, .06, 1.6), (x + dx, .24, z + .8), M['frame'], .004)
                add((.92, .06, .05), (x, .24, z + .03), M['frame'], .004); add((.92, .06, .05), (x, .24, z + 1.57), M['frame'], .004); add((1.12, .22, .07), (x, -.05, z - .04), M['stone'], .015)
                if seed % 3 != 1:
                    for q in (-1, 1): op = g.uniform(.1, .5); a = s.K.empty('hinge', (x + q * .48, -.03, z + .8), par=b); a.rotation_euler.z = q * (-op); K.box('shutter', (.46, .035, 1.62), sh, .008, loc=(q * .24, -.01, 0), par=a)
                if f == 1 and (seed + j) % 3 == 0 or f == 2 and (seed + j) % 4 == 1:  # a balcony with plants or washing
                    add((1.5, .75, .10), (x, -.38, z - .78), M['stone'], .02); add((1.5, .035, .035), (x, -.74, z + .12), M['iron'], .006); [add((.018, .018, .86), (x + d, -.74, z - .31), M['iron'], 0) for d in np.linspace(-.74, .74, 14)]; [add((.035, .70, .035), (x + q * .74, -.38, z + .12), M['iron'], .006) for q in (-1, 1)]
                    p = s.prop(K, 'potted_plant_01' if j % 2 else 'periwinkle_plant')
                    if p: c = K.add('plant', p, par=b, loc=(x + .45, -.45, z - .72)); c.scale = (.55 / max(p['size']),) * 3
        if shop: s.shop(b, w, seed, side, ym)
        else: add((1.1, .07, 2.4), (0, .30, 1.2), sh); add((1.4, .5, .14), (0, -.12, .07), M['stone'], .02); s.lantern(*(b.matrix_basis @ __import__('mathutils').Vector((.95, -.35, 2.3))), seed, 1.1, 9.)
        return b
    def shop(s, b, w, seed, side, ym):
        K, M, T, g = s.K, s.M, s.T, np.random.default_rng(seed + 50); x0, x1 = -w / 2 + .55, w / 2 - 1.55; c = (x0 + x1) / 2; W = x1 - x0; add = lambda size, at, mat, bev=.012: K.box('p', size, mat, bev, loc=at, par=b); inn = K.mat(f'in{seed}', ('#a88a68', '#9c7f6a', '#a39a82')[seed % 3], .9)
        add((W + .6, .1, 3), (c, 3.2, 1.5), inn, 0); add((.1, 3, 3), (x0 - .2, 1.75, 1.5), inn, 0); add((.1, 3, 3), (x1 + .2, 1.75, 1.5), inn, 0); add((W + .6, 3, .1), (c, 1.75, 2.9), inn, 0); add((W + .6, 3, .04), (c, 1.75, .02), M['crate'], 0); K.point((c, 1.5, 2.4), 60, '#ffc37a', .20, par=b); add((.9, .05, 2.3), (w / 2 - .8, .28, 1.15), M[f'shut{(seed + 1) % 4}'])
        def put(P, at): o = T.put(P, 'goods', at); o.parent = b; return o
        for r in range(4):  # shelves on the back wall, full
            add((W, .35, .04), (c, 2.95, .75 + r * .5), M['crate']); k = int(W / .24)
            for i in range(k): q = (i + .5) / k; put([T.jar((0, 0, 0), .26 + .06 * g.random(), ['clay', 'brass', 'dye-silkgreen', 'dye-madder', 'dye-saffron'][int(g.integers(5))], i, int(g.integers(3)))[0]], (x0 + W * q, 2.95, .77 + r * .5))
        for q, xw in ((-1, x0 - .12), (1, x1 + .12)):  # and along the side walls, which the street sees
            for r in range(4):
                add((.30, 2.4, .04), (xw - q * .12, 1.6, .75 + r * .5), M['crate'])
                for i in range(9): put([T.jar((0, 0, 0), .24 + .08 * g.random(), ['clay', 'brass', 'dye-silkgreen', 'dye-madder', 'dye-saffron', 'dye-indigo'][int(g.integers(6))], i, int(g.integers(3)))[0]], (xw - q * .12, .52 + i * .27, .77 + r * .5))
        kind = seed % 3; fr = ['spice-dates', 'spice-turmeric', 'spice-figs', 'spice-almonds', 'spice-sumac', 'fruit', 'fruit2', 'spice-raisins', 'spice-henna']
        if kind in (0, 1):  # crates leaning toward the street, heaped
            nx = int(W / .62)
            for i in range(nx):
                for r in range(3): x = x0 + W * (i + .5) / nx; y = -.95 + r * .42; z = .50 + r * .22; add((.58, .40, .20), (x, y, z), M['crate'], .008); put([T.heap((0, 0, 0), .26, .13, fr[int(g.integers(len(fr)))], int(g.integers(99)))], (x, y, z + .09))
            add((W, 1.2, .42), (c, -.50, .21), M['crate'])
        else:  # lanterns for sale, and bread
            [s.lantern(*(b.matrix_basis @ __import__('mathutils').Vector((x0 + W * (i + .5) / 6, -.25 - .3 * (i % 2), 1.95 + .32 * (i % 3)))), i + seed, .95 + .3 * (i % 2), 0, .5) for i in range(6)]; add((W, .7, .85), (c, -.35, .42), M['crate']); put([T.heap((0, 0, 0), .30, .14, 'bread', i) if False else T.heap((-W / 2 + W * (i + .5) / 5, 0, 0), .26, .12, 'bread', i) for i in range(5)], (c, -.35, .86))
        cl = ['silkred', 'silkgreen', 'saffron', 'indigo'][seed % 4]; u = np.linspace(0, 1, 26); v = np.linspace(0, 1, 9); U, V = np.meshgrid(u, v); P = np.stack([x0 - .15 + (W + .3) * U, -.02 - 1.35 * V, 3.05 - .62 * V - .05 * np.sin(V * 3.1) + .018 * np.sin(U * 40) * V], -1); fl = np.stack([P[-1][:, 0], P[-1][:, 1] - .01, P[-1][:, 2]], -1); F = np.stack([fl, fl - [0, .01, .11], fl - np.stack([0 * u, 0 * u + .015, .20 + .035 * np.abs(np.sin(u * 13 * math.pi))], -1)]); put([s.wear.grid(P, 'dye-' + cl, False, (6, 1)), s.wear.grid(F, 'dye-' + cl, False, (6, 1))], (0, 0, 0))
def mosque(s, ct, y):
    """the mosque at the end: a high wall with a pointed gate full of light, a dome, a minaret with its lamps on"""
    K, M = s.K, s.M; x = bend(y); st = M['stone']; o = K.flat('gate', [ct.arcade(K, st, 15, 3, top=7.4, w=1.7, foot=2.9, tip=5.2)], .6, .03, st); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, 0); K.box('inwall', (16, .2, 7), M['in'], 0, loc=(x, y + 6, 3.5)); K.box('roof', (15, 6.2, .3), st, .02, loc=(x, y + 3, 7.4)); [K.box('merlon', (.5, .3, .6), st, .03, loc=(x + a, y, 7.8)) for a in np.arange(-7.2, 7.3, 1.0)]; [K.point((x + a, y + 2.6, 4.2), 420, '#ffc27a', .3) for a in (-5, 0, 5)]; K.box('step', (15, 1.6, .22), st, .03, loc=(x, y - .9, .11))
    d = K.lathe('dome', [(4. * math.cos(a) * (1 + .06 * math.sin(3 * a)), 4.3 * math.sin(a)) for a in np.linspace(0, 1.45, 30)] + [(.26, 4.6), (.12, 5.0), (.16, 5.2), (.03, 5.6), (0, 5.8)], K.mat('domem', '#6fa79a', .45), 90); d.location = (x, y + 9, 9.); K.lathe('drum', [(4.2, -2.), (4.2, 0), (3.9, .03)], st, 90).location = (x, y + 9, 9.)
    m = K.lathe('minaret', [(1.5, 0), (1.5, 13.0), (1.7, 13.3), (2.2, 13.9), (2.2, 14.2), (2.1, 14.22), (2.1, 15.0), (2.03, 15.0), (2.03, 14.25), (1.15, 14.25), (1.1, 18.6), (1.4, 18.9), (1.4, 19.1), (1.15, 19.15), (.85, 20.1), (.34, 21.3), (.06, 22.0), (.05, 22.8), (0, 22.8)], st, 60); m.location = (x + 5.6, y + 3.5, 0); s.K.area((x + 3.2, y - 3.5, 7.9), (x + 5.6, y + 3.5, 15.), 1.4, 2600, '#ffbd78'); s.K.area((x, y + 1., 8.2), (x, y + 9, 12.), 2., 1500, '#ffd3a0')
    for a in np.linspace(0, 2 * math.pi, 7)[:-1]: K.point((x + 5.6 + 1.7 * math.cos(a), y + 3.5 + 1.7 * math.sin(a), 14.5), 60, '#ffb860', .12)
def build(bpy, ctx):
    ct = load('ct', 'alive_court/blender.py'); nt = load('nt', 'alive_night/blender.py'); cv = load('cv', 'alive_caravan/set.py'); s = Street(bpy); T, K, C, g = s.T, s.K, s.C, s.g; cv.heaven(sun=(-.6, -.4), high=.8, power=.18, warm=(.5, .64, 1.), sky=(.012, .028, .085), low=(.12, .13, .22), mid=(.05, .075, .16), glow=0.); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = 1.1
    for side, L in ((-1, (6.2, 5.4, 7.0, 5.6, 6.4, 5.2, 6.6, 5.8)), (1, (5.6, 6.8, 5.2, 6.4, 5.8, 7.0, 5.4, 6.2))):
        y = -5.0
        for i, w in enumerate(L): s.house(side, y, y + w - .02, 3 + (i * 7 + side) % 2, i * 2 + (side > 0) + 3, i % 4 != 3); y += w
    mosque(s, ct, 49.)
    for i in range(13):  # strings of lanterns from house to house
        y = 1.2 + i * 3.4; n = 7; x0 = bend(y); a = np.linspace(-1, 1, 25); z = 4.9 + .5 * (i % 2); Z = z - .75 * (1 - a ** 2); T.put([s.wear.tube(np.stack([x0 + a * (HALF - .1), 0 * a + y + .4 * a * (-1) ** i, Z], 1), .007, 'rope', 5)], 'cord')
        for j, q in enumerate(np.linspace(-.82, .82, n)): s.lantern(x0 + q * (HALF - .1), y + .4 * q * (-1) ** i, z - .75 * (1 - q * q) - .55, i * 3 + j, 1.15, 16. if j % 3 == 0 else 0, .25)
    SO = [(.05, .05, .055, 0.)]; CO = {'kameez': [(1, 1, 1), (.86, .78, .62), (.62, .70, .82)], 'scarf': [(1, 1, 1), (.75, .85, 1.25), (1.15, .8, .8)], 'thobe': [(1, 1, 1), (.80, .74, .66)], 'shirt': [(1, 1, 1), (.9, .7, .6)], 'hood': [(1, 1, 1), (.55, .6, .75)], 'boy': [(1, 1, 1), (.9, 1.1, .5)], 'girl': [(1, 1, 1), (1.2, .8, 1.4)], 'abaya': [(1, 1, 1)]}
    def walk(who, x, y, i, size=1., d=0.): fem = who in ('scarf', 'abaya', 'girl'); mv = [('f_walk_neutral', 'f_walk_slow_01', 'f_walk_stroll_01') if fem else ('m_walk_neutral', 'm_walk_slow_01', 'm_walk_stroll_01')][0][i % 3]; C.add('now-' + who, mv, (), at=(bend(y) + x, y, 0), face=180 - math.degrees(math.atan((bend(y + 1) - bend(y)))) + d, go=True, phase=(i * 5) % 26, size=size, smooth=1 if y < 13 else 0, coat=CO[who][i % len(CO[who])], socks=(0, 0, 0, 0.))
    for i, (who, x, y, z) in enumerate((('kameez', .55, 4.6, 1.), ('girl', -.05, 4.75, .80), ('scarf', -.68, 4.55, 1.), ('boy', 1.25, 6.4, .86), ('hood', 1.95, 6.2, 1.02), ('abaya', -2.2, 7.0, 1.), ('girl', -1.65, 7.2, .95), ('thobe', .25, 8.8, 1.02), ('shirt', .95, 8.6, 1.), ('scarf', -1.15, 10.2, .98), ('kameez', -1.8, 10.4, 1.), ('boy', -.6, 10.6, .78))): walk(who, x, y, i, z)
    for i in range(64):
        y = 12.5 + i * .52 + g.normal() * .3; walk(['kameez', 'scarf', 'thobe', 'abaya', 'shirt', 'hood', 'boy', 'scarf', 'kameez', 'girl'][int(g.integers(10))], g.uniform(-2.3, 2.3), y, i + 13, g.uniform(.94, 1.03), g.normal() * 3)
    for i, (who, x, y, f) in enumerate((('shirt', -2.75, 5.6, 262), ('scarf', 2.8, 11.3, 96), ('kameez', 2.7, 3.2, 100), ('abaya', -2.7, 14.6, 268), ('hood', 2.7, 18., 92), ('thobe', -2.6, 21., 264))): C.add('now-' + who, ('f' if who in ('scarf', 'abaya') else 'm') + '_idle_look_around_01', (), at=(bend(y) + x, y, 0), face=f, phase=i * 17, coat=CO[who][i % len(CO[who])], socks=(0, 0, 0, 0.))
    print('people', len(C.actors), 'sets', len(C.sets), flush=True); T.haze(col=(.115, .085, .085), far=110., most=.75, power=.9); T.finish(); return dict(s=s, cam=K.cam(35, 2.8))
def frame(bpy, ctx, st, i, t):
    u = t / 3.5; s = st['s']; c = st['cam']; loc = (.25 - .35 * u, -.6 + 3.4 * u, 1.15 + .75 * u); s.K.look(c, loc, (bend(24) * .8, 24, 3.0 + .3 * u)); c.data.lens = 32; c.data.dof.aperture_fstop = 2.8; c.data.dof.focus_distance = 5.4 + .4 * u; c.data.clip_end = 3000; s.C.set(t)
    if t >= 3.5 - 1e-4: q = (t - 3.5) / .625; loc = (-.9 + .10 * q, 7.6 + .5 * q, 2.5); s.K.look(c, loc, (bend(22) * .9, 22, 5.0)); c.data.lens = 48; c.data.dof.aperture_fstop = 2.; c.data.dof.focus_distance = 7.
    for e, k in s.L: e.rotation_euler.x = .05 * math.sin(t * 1.5 + k); e.rotation_euler.y = .045 * math.sin(t * 1.2 + k * 2)
