"""The street on the morning of Eid (the Eid film): the same street as in the nights of Ramadan (alive_street), now in the sun, balloons at the doors, and everybody on the way out: grandmothers, babies, the whole street seen from above, doves, a family that waves the day goodbye. Everybody is of today, nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
A = stage.load('street', 'alive_street/blender.py'); SHOTS = stage.shots('eid', 'street'); SETTINGS = {**A.SETTINGS, 'samples': 40, 'max_bounces': 6}; S_, bend, HALF = stage.soft, A.bend, A.HALF
SUN = dict(sun=(.16, .95), high=1.25, warm=(1., .87, .68), power=7.0, sky=(.30, .52, .84), low=(1., .88, .70), mid=(.74, .82, .90), gain=1.9, glow=1.2)
DAWN = dict(sun=(.30, .95), high=.10, warm=(.62, .70, 1.), power=.35, sky=(.075, .13, .34), low=(1.05, .56, .36), mid=(.36, .32, .46), gain=1.55, glow=.35)
def balloons(K, T, wear, at, n, seed, cols, h=2.0, k=1.):
    """a bunch of balloons on strings tied to one place; returns the empties, that lean in the wind"""
    g = np.random.default_rng(seed); out = []; q = np.linspace(-math.pi / 2, math.pi / 2, 26); me = {}
    for c in cols: o = K.lathe('ballo', [(max(0., .15 * math.cos(a) * (1 - .10 * math.sin(a) * -1 * (a < 0))), .185 * math.sin(a)) for a in q], K.mat('bal' + c, c, .16, Coat_Weight=.8, Subsurface_Weight=.25, Subsurface_Scale=.05), 40); o.hide_render = True; me[c] = o.data
    if 'string' not in K.D.materials: K.mat('string', '#e9e4da', .8)
    T._t['string'] = K.D.materials['string']
    for i in range(n):
        e = K.empty('bunch', at); a = i * 2.4; r = .20 * math.sqrt(i) * k; z = h - .11 * i * k * .5 + g.uniform(-.08, .08); p = np.array([r * math.cos(a), r * math.sin(a), z]); o = K.add('balloon', me[cols[i % len(cols)]], par=e, loc=tuple(p)); o.scale = (k,) * 3; o.rotation_euler = (g.normal() * .12, g.normal() * .12, 0); s = np.linspace(0, 1, 12)[:, None]; w = T.put([wear.tube(np.concatenate([p[None, :2] * s ** 1.6, (p[2] - .18 * k) * s], 1), .0022, 'string', 4)], 'str'); w.parent = e; out.append((e, i + seed))
    return out
def pram(K, T, wear, at, rot=0., col='#c98a3a'):
    """a baby carriage that stands with its brake on, its hood toward us"""
    e = K.empty('pram', at); e.rotation_euler.z = rot; st = K.mat('chrome2', '#cfd3d6', .12, 1.); ru = K.mat('rubber', '#191a1c', .7); cl = K.mat('hood' + col, col, .85, bump=(420, .5, .0008)); da = K.mat('tub', '#2c3a44', .8, bump=(420, .5, .0008)); T._t['chrome2'], T._t['hoodc'] = st, cl
    for x in (-.24, .24):
        for y in (-.33, .33): K.lathe('tyre', [(.125 + .016 * math.cos(a), .016 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)], ru, 44, par=e, loc=(x, y, .141), rot=(0, math.pi / 2, 0)); K.lathe('hub', [(0, -.014), (.022, -.012), (.022, .012), (0, .014)], st, 24, par=e, loc=(x, y, .141), rot=(0, math.pi / 2, 0)); o = T.put([wear.tube([(x, y, .141), (x, y + .118 * math.cos(a), .141 + .118 * math.sin(a))], .0028, 'chrome2', 5) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], 'spoke'); o.parent = e
    o = T.put([wear.tube([(x, -.33, .141), (x, -.10, .42), (x, .20, .60)], .011, 'chrome2', 8) for x in (-.24, .24)] + [wear.tube([(x, .33, .141), (x, .10, .42), (x, -.32, .70), (x, -.56, 1.0)], .011, 'chrome2', 8) for x in (-.24, .24)] + [wear.tube([(-.24, -.56, 1.0), (.24, -.56, 1.0)], .016, 'chrome2', 10)] + [wear.tube([(-.24, y, .141), (.24, y, .141)], .008, 'chrome2', 8) for y in (-.33, .33)], 'frame'); o.parent = e
    U, V = np.meshgrid(np.linspace(0, 2 * math.pi, 70), np.linspace(0, 1, 22)); r = np.clip(np.sin(V * math.pi / 2), 0, 1) ** .55; X = .235 * r * np.sign(np.cos(U)) * np.abs(np.cos(U)) ** .6; Y = .42 * r * np.sign(np.sin(U)) * np.abs(np.sin(U)) ** .6; o = K.grid('tubb', X, Y, .52 + .26 * V, da, par=e); o.modifiers.new('t', 'SOLIDIFY').thickness = .012; K.box('bed', (.42, .78, .05), K.mat('beds', '#f1ead8', .95), .02, par=e, loc=(0, .0, .70))
    a, b = np.meshgrid(np.linspace(0, math.pi, 50), np.linspace(-.10, 1.45, 34)); rib = 1 - .022 * np.abs(np.sin(b * 9.)); o = K.grid('hoodg', .245 * np.cos(a), -.06 - .36 * np.sin(b) * np.sin(a) ** .35 * rib, .78 + .36 * np.sin(a) * np.cos(b) * rib, cl, par=e); o.modifiers.new('t', 'SOLIDIFY').thickness = .006; K.box('basket', (.36, .50, .14), da, .03, par=e, loc=(0, 0, .27)); return e
def build(bpy, ctx):
    st = A.build(bpy, ctx); s = st['s']; K, T, C, M, wear = s.K, s.T, s.C, s.M, s.wear; cv = stage.load('cv', 'alive_caravan/set.py'); mk = stage.load('mk', 'alive_market/set.py'); g = np.random.default_rng(6); w = bpy.context.scene.world; sun = next(o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN'); cv.heaven(old=dict(sun=sun, w=w), **SUN)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type != 'SUN': o.hide_render = True
    b = lambda m: m.node_tree.nodes['Principled BSDF'].inputs
    for m in M['lit']: q = b(m); q['Emission Strength'].default_value = 0.; q['Base Color'].default_value = (.03, .045, .06, 1); q['Roughness'].default_value = .07
    for m in M['glass']: b(m)['Emission Strength'].default_value = .30
    for i, a in enumerate(C.actors):  # the best clothes, in light colours
        c = [(1.15, 1.12, 1.05), (.62, .86, .98), (1.1, .80, .62), (.80, 1.02, .80), (1.12, 1.0, .62), (.98, .74, .84), (.92, .92, 1.05)][int(g.integers(7))]; a['o']['coat'] = [float(v) for v in c]
    st['crowd'] = list(C.actors); st['bal'] = []; COL = ('#d8432f', '#e8a92e', '#f2efe6', '#2f8f86', '#e58aa0', '#3c6fb8')
    for i in range(9): y = 3.4 + 4.3 * i; sd = 1 if i % 2 else -1; st['bal'] += balloons(K, T, wear, (bend(y) + sd * (HALF - .55), y, 1.1), 7, 10 + i, COL[i % 3:] + COL[:i % 3], 1.75)
    # small groups for the near pictures
    G = st['G'] = {}
    def one(k, who, mv, x, y, size, ph, coat, face=180., go=True): fem = who in ('scarf', 'abaya', 'girl'); G.setdefault(k, []).append(C.add('now-' + who, ('f_' if fem else 'm_') + mv, (), at=(x, y, 0), face=face, go=go, phase=ph, size=size, smooth=1, coat=coat, socks=(0, 0, 0, 0.)))
    one('gran', 'abaya', 'walk_slow_01', -.28, 6.2, .93, 3, (1.0, 1.0, 1.0)); one('gran', 'girl', 'walk_slow_01', .34, 6.25, .74, 9, (1.25, .75, .80)); one('gran', 'scarf', 'walk_stroll_01', 1.25, 7.9, .97, 14, (.72, .92, 1.0)); one('gran', 'thobe', 'walk_stroll_01', -1.35, 8.6, 1.0, 5, (1.1, 1.08, 1.0))
    one('pram', 'kameez', 'idle_look_around_01', -.75, 8.35, 1.0, 20, (1.1, 1.06, .92), 172., False); one('pram', 'scarf', 'idle_look_around_01', .72, 8.15, .97, 70, (.70, .90, 1.02), 192., False); st['pram'] = pram(K, T, wear, (.0, 7.55, 0), .30); st['pb'] = balloons(K, T, wear, (.22, 7.10, .98), 3, 40, ('#e8a92e', '#d8432f', '#f2efe6'), 1.05, .8)
    one('happy', 'kameez', 'walk_stroll_01', -.62, 5.4, 1.0, 4, (1.15, 1.12, 1.0)); one('happy', 'boy', 'walk_stroll_01', .02, 5.15, .72, 12, (1.0, 1.0, .62)); one('happy', 'girl', 'walk_stroll_01', .52, 5.5, .80, 18, (1.2, .74, .82)); one('happy', 'scarf', 'walk_stroll_01', 1.12, 5.6, .97, 8, (.66, .88, .98))
    st['D'] = [mk.Doves(26, (-3.2, 7.5, .6), (4.5, 15., 9.5), 1.9, 1.7, 1.0, 5), mk.Doves(12, (3, 40, 11.), (-4, 14, 13.5), 7., 2.4, 1.2, 8)]
    # before the sun: the lanterns are still lit, a small bag stands on the step of two doors, and those who brought them walk on
    one('dawn', 'shirt', 'walk_neutral', .55, 18.6, 1.0, 6, (.86, .84, .80)); one('dawn', 'scarf', 'walk_neutral', -.25, 19.3, .97, 15, (.72, .92, 1.0)); one('dawn', 'boy', 'walk_neutral', .12, 17.9, .74, 21, (1.0, .95, .70))
    gf = stage.load('gf', 'eid_gift/blender.py'); at = lambda sd, y, a, b: (bend(y) + sd * (HALF - a), y + b, .145)
    T.put(gf.bag(T, wear, *at(-1, 16.4, .42, -.34), .80, 'hessian', 3, 'madder') + gf.bag(T, wear, *at(-1, 16.4, .30, .10), .76, 'dye-linen', 8, 'indigo') + gf.bag(T, wear, *at(1, 15.8, .42, .30), .80, 'dye-cream', 5, 'silkgreen'), 'gifts')
    T.haze(col=(1., .90, .74), far=210., most=.62, power=1.25); T.finish(); st['now'] = None; st['air'] = bpy.data.node_groups['air'].nodes; st['old'] = dict(sun=sun, w=w); st['cv'] = cv; st['lamps'] = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type != 'SUN']; st['m'] = [(m, .0, 2.2) for m in M['lit']] + [(m, .30, 2.6) for m in M['glass']]; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; s, c = st['s'], st['cam']; aim = lambda a, b, to, to2=None, lens=35, fs=0, sharp=None, k=u: stage.aim(s.K, c, k, a, b, to, to2, lens, fs, sharp)
    if st['now'] != n:
        dawn = n == 'dawn'; st['now'] = n; st['cv'].heaven(old=st['old'], **(DAWN if dawn else SUN)); st['air']['col'].inputs[0].default_value = (.42, .40, .52, 1) if dawn else (1., .90, .74, 1); st['air']['col'].inputs[1].default_value = .55 if dawn else 1.25
        for o in st['lamps']: o.hide_render = not dawn
        for m, day, night in st['m']: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = night if dawn else day
        near = {'dawn': 1e9, 'gran': 10.5, 'pram': 10.8, 'happy': 9.0}.get(n, -99.)
        for a in st['crowd']: a['o'].hide_render = bool(a['at'][1] < near)
        for k, L in st['G'].items(): [setattr(a['o'], 'hide_render', k != n) for a in L]
        [setattr(o, 'hide_render', n != 'pram') for o in st['pram'].children_recursive] + [setattr(o, 'hide_render', n != 'pram') for e, _ in st['pb'] for o in e.children]; bpy.context.scene.view_settings.exposure = {'above': .35, 'noise': .45, 'dawn': .95}.get(n, .60)
    if n == 'dawn': aim((-1.50, 12.55, .62), (-1.72, 13.25, .60), (-1.55, 17.2, .74), (-1.60, 17.6, .80), 32, 2.8, (-2.95, 16.06, .30), S_(u))
    if n == 'all': aim((-1.5, -1.0, .95), (-1.1, .6, 1.35), (bend(20) * .8, 20, 2.6), (bend(20) * .8, 20, 2.9), 27, 2.8, 5.2)
    if n == 'gran': aim((.55, 3.1, 1.25), (.30, 3.9, 1.22), (.02, 7.6, 1.02), (.02, 9., 1.05), 42, 2.0, (0, 6.4 + 1.1 * u, 1.0))
    if n == 'pram': aim((-1.15, 4.3, 1.28), (-.55, 4.6, 1.18), (.02, 7.6, .86), (.04, 7.6, .84), 40, 2.0, (0, 7.2, .9))
    if n == 'above': aim((-1.6, -1.5, 8.6), (.2, 6.5, 7.2), (.4, 12.5, .6), (bend(26) * .8, 24, 1.6), 26, 5.6, 14., S_(u))
    if n == 'noise': aim((-1.2, 1.6, 1.0), (-1.0, 2.2, 1.05), (.6, 13., 3.0), (1.0, 13., 4.4), 27, 2.8, 8.)
    if n == 'happy': aim((.75, 2.2, 1.05), (.45, 2.7, 1.10), (.10, 7., 1.12), None, 38, 2.0, (.1, 5.8, 1.))
    c.data.clip_end = 3000; s.C.set(t if n in ('all', 'above') else tt + .4); st['D'][0](tt if n == 'noise' else -9.); st['D'][1](tt + 1.)
    for o in st['D'][0].o: o[0].hide_render = n != 'noise'
    for e, k in s.L: e.rotation_euler.x = .06 * math.sin(t * 1.5 + k); e.rotation_euler.y = .055 * math.sin(t * 1.2 + k * 2)
    for e, k in st['bal'] + st['pb']: e.rotation_euler.x = .10 * math.sin(t * 1.1 + k * .5) + .03; e.rotation_euler.y = .09 * math.sin(t * .9 + k * .4 + 1)
