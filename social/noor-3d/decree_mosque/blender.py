"""The mosque of the town of palms over the years (The Night of Decree): evening over its mud walls, sparrows between the trunks, wind in the roof of palm leaves, stars that turn over the yard, a grey morning, birds that fly up from the roof, lamps of which one goes out, clouds that come, rain through the roof, mud. Nobody is shown and nothing stands for anybody; no mark in the mud."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
M = stage.load('rd_mosque', 'road_mosque/blender.py'); B = M.B; SHOTS = stage.shots('decree', 'mosque'); SETTINGS = dict(B.SETTINGS, samples=36); mix, S_ = stage.mix, stage.soft; X0, X1, Y0, Y1 = M.X0, M.X1, M.Y0, M.Y1
NIGHT = dict(sun=(-.62, -.60), high=.75, power=.85, warm=(.50, .66, 1.), sky=(.006, .012, .034), low=(.022, .030, .052), mid=(.013, .021, .044), gain=1., glow=0.); EVE = dict(sun=(-.92, -.30), high=.20, power=8., warm=(1., .60, .32), sky=(.13, .25, .50), low=(1., .64, .36), mid=(.60, .52, .54), gain=1., glow=1.)
DUSK = dict(sun=(-.95, -.25), high=.035, power=.9, warm=(1., .46, .26), sky=(.045, .085, .22), low=(.88, .42, .24), mid=(.30, .24, .34), gain=.85, glow=.45); GREY = dict(sun=(.80, -.45), high=.50, power=.7, warm=(.86, .90, 1.), sky=(.20, .24, .30), low=(.42, .43, .45), mid=(.32, .35, .39), gain=.9, glow=.0); CLEAR = dict(sun=(.75, .50), high=.42, power=7.5, warm=(1., .80, .58), sky=(.13, .30, .62), low=(.92, .78, .62), mid=(.50, .60, .74), gain=1., glow=1.); FIRST = dict(sun=(.62, -.78), high=.20, power=5.5, warm=(1., .66, .46), sky=(.09, .14, .27), low=(.70, .48, .38), mid=(.34, .32, .40), gain=.9, glow=.3)
AN = dict(col=(.045, .065, .115), far=420., power=.30); AE = dict(col=(1., .68, .42), far=900.); AD = dict(col=(.46, .28, .28), far=700., power=.5); AG = dict(col=(.36, .38, .42), far=190., power=.8); AR = dict(col=(.060, .085, .14), far=120., power=.36); AF = dict(col=(.62, .46, .40), far=300., power=.6)
# light, air, exposure, stars, lamps that burn
LIGHT = {'evening': (EVE, AE, .85, 0, 0), 'sparrows': (dict(EVE, sun=(-.50, -.86), high=.30), AE, .9, 0, 0), 'leaves': (dict(EVE, sun=(-.70, -.50), high=.80, power=9.), AE, .95, 0, 0), 'light': (DUSK, AD, 2.7, 0, 0), 'stars': (NIGHT, AN, 2.3, 1, 0), 'morning': (GREY, AG, 1.15, 0, 0), 'columns': (GREY, AG, 1.5, 0, 0), 'sky': (CLEAR, dict(col=(.90, .80, .68), far=900.), .75, 0, 0),
         'lamp': (NIGHT, AN, 1.55, 1, 1), 'birds': (dict(DUSK, high=.05, power=1.3), AD, 1.6, 0, 0), 'out': (NIGHT, AN, 1.2, 1, 1), 'clouds': (dict(NIGHT, power=1.6, sun=(.5, .4), high=.9), AN, 2.3, 1, 0), 'rain': (dict(NIGHT, power=.35), AR, 2.0, 0, 1), 'mud': (FIRST, AF, 1.75, 0, 0)}
LAMPS = [(26.02, 25.4), (31.34, 25.4), (28.68, 28.1), (36.66, 25.4), (20.7, 28.1), (34.0, 28.1), (23.36, 25.4)]; ROW = (30.2, 23.5); PUD = (30.0, 24.2)
def build(bpy, ctx):
    st = M.build(bpy, ctx); K, T, G = st['K'], st['T'], st['gy']; import cast, rain, wear, things as I; bpy.context.scene.cycles.transparent_max_bounces = 96; an = st['an'] = stage.load('nightset', 'alive_night/blender.py'); cl = stage.load('r_sky', 'road_sky/blender.py').clouds; g = np.random.default_rng(8); zt = G(30, 26) + 2.55; st['zt'] = zt
    st['wet'] = rain.wet(T.mat('street'), .46, .60); st['sand'] = [a for a in bpy.data.objects if a.name.startswith('yard')]
    # small oil lamps, each on a brick beside a trunk; the row on a plank for the one that goes out
    st['L'] = []; b0 = st['B0'] = len(bpy.data.objects)
    def lamp(x, y, z, p, s, turn): st['L'].append(an.Lamp(K, (x, y, z), p, len(st['L']) * 1.7, s, turn))
    P = []
    for i, (x, y) in enumerate(LAMPS): xx, yy = x + .36, y - .30; z = G(xx, yy); P += T.moved([wear.sack((0, 0, .066), (.405, .33, .128), 'mudbrick', 40 + i, sag=0, n=7, m=12, e=.22)], (xx, yy, z - .01), 10 * i); lamp(xx, yy, z + .115, 15., 1.4, 3.6 + .7 * i)
    rx, ry = ROW; rz = G(rx, ry); st['row'] = (rx, ry, rz + .315); P += [T.box((rx, ry, rz + .295), (1.5, .26, .04), 'palmwood')] + [q for a in (-.58, .58) for q in [wear.sack((rx + a, ry, rz + .066 + c * .132), (.405, .33, .128), 'mudbrick', 60 + c, sag=0, n=7, m=12, e=.22) for c in (0, 1)]]; T.put(P[:len(LAMPS)], 'bricks_'); T.put(P[len(LAMPS):], 'stands')
    for i, a in enumerate((-.46, -.10, .24, .56, -.285, .07, .405)): lamp(rx + a, ry + (.02 * (i % 2) if i < 4 else .055), rz + .315, 9., 1.15, 4.4 + .25 * i)
    f, o = T.smoke(None, (rx - .10 + .0715 * 1.15 * math.cos(4.65), ry + .02 + .0715 * 1.15 * math.sin(4.65), rz + .315 + .055), .55, .011, .42, (.60, .62, .70), 3); st['wisp'] = (f, o)
    # the walls are full of clay inside: no light comes between the bricks
    T.put([T.box(((a + c) / 2, (b + d) / 2, G(30, 20) + .95), (abs(c - a) + .16, abs(d - b) + .16, 1.98), 'mudbrick') for a, b, c, d in ((X0, Y1, X1, Y1), (X1, Y1 - 11., X1, Y1), (X1, Y0, X1, Y1 - 12.4), (X0, Y0, X0, Y0 + 8.2), (X0, Y0 + 9.8, X0, Y1), (X1 - 10.2, Y0, X1, Y0), (X0, Y0, X1 - 12., Y0))], 'core')
    # palm mats on the ground, jars of water
    def mat(x, y, w, d, deg): U, V = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(-1, 1, 30)); return T.moved([wear.grid(np.stack([U * w / 2, V * d / 2, .035 + .008 * T.nz(U * 3 + x, V * 3, 4)], -1), 'mat', False, (w * 2.2, d * 2.2))], (x, y, G(x, y)), deg)
    T.put(mat(23.4, 26.7, 2.3, 1.2, 2) + mat(28.6, 26.75, 2.4, 1.2, -2) + mat(34.0, 26.7, 2.3, 1.2, 3) + mat(26.2, 23.9, 2.2, 1.1, -3) + mat(36.8, 24.0, 2.2, 1.1, 2) + T.jar((21.4, 27.2, G(21, 27)), .62, 'clay', 5, 1) + T.basket((39.9, 27.6, G(39, 27)), .30, .26, 'spice-dates', 4), 'mats')
    # sparrows on the ground between the trunks
    st['sp0'] = len(st['C'].actors); [st['C'].add('sparrow', 'rest', (), at=(x, y, 0), face=fc, ground=G, phase=i * 7, smooth=1) for i, (x, y, fc) in enumerate(((25.1, 21.2, 200), (25.7, 21.7, 150), (24.6, 22.0, 60), (26.4, 21.0, 250), (25.3, 22.6, 320), (24.2, 21.0, 20), (26.9, 22.3, 110)))]
    # rain that comes through the roof: drops from a few places, rings where they fall, standing water
    wm = cast.Net('puddle', .05); wm.p.inputs['Base Color'].default_value = (.016, .013, .010, 1); wm.p.inputs['IOR'].default_value = 1.33; n = wm.n('TexNoise', noise_dimensions='4D'); n.inputs['Scale'].default_value = 3.; wm.l(T.pos(wm, 1.), n.inputs['Vector']); st['pw'] = n.inputs['W']; wm.l(wm.bump(n.outputs[0], .003, .4), wm.p.inputs['Normal']); px, py = PUD; st['pud'] = []
    for a, b, s, k in ((px, py, 1.5, 30), (px + 3.6, py + 1.2, 1.7, 26), (px - 4.2, py + 1.5, 1.8, 26), (px + 1., py - 4., 2.6, 26)): X, Y = np.meshgrid(np.linspace(a - s, a + s, 70), np.linspace(b - s, b + s, 70)); lv = float(np.percentile(B.land(X, Y) + .03 + .02 * T.nz(X * 1.3, Y * 1.3, 9), k)); r = np.hypot(X - a, Y - b) / s; st['pud'].append(K.grid('puddle', X, Y, lv - .12 * np.clip(r - .70, 0, 1), wm.m)); st['lv'] = st.get('lv', lv)
    st['rings'] = rain.Rings((px, py, st['lv'] + .001), 1.0, .8, wm.m, 26, 3); st['rain'] = rain.Rain(2200, strength=.075, ground=G); dm, _ = rain._mat('dropm', .6, .5, (.80, .86, 1.)); me = K.lathe('drip', [(0, -1), (.6, -.75), (.8, -.3), (.5, .4), (0, 1)], dm, 10).data; bpy.data.objects.remove(next(o for o in bpy.data.objects if o.name.startswith('drip')))
    st['drips'] = [(K.add('dripo', me), px + g.uniform(-1.5, 1.7), py + g.uniform(-1.1, 1.9), g.uniform(.34, .8), g.random()) for _ in range(64)]; [setattr(q[0], 'visible_shadow', False) for q in st['drips']]
    # wet leaves that came down from the roof
    F = [q.data for q in bpy.data.objects if q.name.startswith('frondr')][:5]; st['fallen'] = [K.add('fallen', F[i % 5], loc=(px + a, py + b, G(px + a, py + b) + .045), rot=(.02, .03, r_)) for i, (a, b, r_) in enumerate(((.55, .65, 2.5), (-1.7, 1.1, .4)))]; [setattr(o, 'scale', (.55,) * 3) for o in st['fallen']]
    st['cl'] = cl(bpy, 'rainclouds', 900., 1300., 560., .47, .012, 7); st['burst'] = st['M'].Doves(34, (24, 26.0, zt + .5), (47, 14, zt + 11), 3.8, 3.0, 1.0, 4); return st
def turn_stars(st, bpy):
    """the stars turn round the north: their picture is turned before it is looked up"""
    t = bpy.context.scene.world.node_tree; v = next((n for n in t.nodes if n.type == 'TEX_VORONOI'), None)
    if v is None: return None
    m = t.nodes.new('ShaderNodeVectorRotate'); m.rotation_type = 'AXIS_ANGLE'; m.inputs['Axis'].default_value = (0, .91, .41); s = v.inputs['Vector'].links[0].from_socket; t.links.new(s, m.inputs['Vector']); t.links.new(m.outputs[0], v.inputs['Vector']); return m.inputs['Angle']
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K, G, zt = st['K'], st['gy'], st['zt']; hide = lambda L, h: [setattr(o, 'hide_render', bool(h)) for o in L]; rx, ry, rz = st['row']; px, py = PUD; pz = st['lv']
    if st['now'] != n:
        st['now'] = n; lt, air, ex, star, burn = LIGHT[n]; B.light(st, bpy, lt, air, ex); st['ang'] = None
        if star: st['an'].night(bpy, bpy.context.scene.world); st['ang'] = turn_stars(st, bpy)
        hide([o[0] for o in st['up'].o] + [o[0] for o in st['over'].o] + st['work'] + st['pile'] + st['cv_dust'].o, True); hide(st['roof'] + [st['south']] + st['wall'], False); hide([o for o in bpy.data.objects if o.name.startswith('inside_')], True); hide([o[0] for o in st['mv'].o], n != 'evening'); hide([o[0] for o in st['burst'].o], n != 'birds'); wet = n in ('rain', 'mud'); st['wet'](1. if wet else 0.); hide(st['pud'] + st['fallen'] + [st['rings'].o], not wet); hide([q_[0] for q_ in st['drips']], not wet); st['rain'].hide(n != 'rain'); st['cl'][0].hide_render = n not in ('clouds', 'sky'); st['wisp'][1].hide_render = n != 'out'
        for j, l in enumerate(st['L']): on = burn and (j < 7 if n in ('lamp', 'rain') else j >= 7); l.l.hide_render = l.f.hide_render = not on
        hide([o for o in bpy.data.objects if o.name.startswith('stands')], n != 'out'); hide([o for o in bpy.data.objects if o.name.startswith('bricks_')] + [c for l in st['L'][:7] for c in l.f.parent.children], n not in ('lamp', 'rain')); hide([c for l in st['L'][7:] for c in l.f.parent.children], n != 'out'); hide([a['o'] for a in st['C'].actors[st['sp0']:]], n != 'sparrows'); hide([a['o'] for a in st['C'].actors[:st['sp0']]], n not in ('evening', 'morning')); st['cam'].data.clip_end = 20000
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w)
    if n == 'evening': loc = aim((21.5, 1.0, G(21, 1) + 6.6), (23.2, 3.4, G(23, 3) + 5.8), (30, 24, 1.6), (30.5, 24.5, 1.7), lens=26, fs=5.6, sharp=20.)
    if n == 'sparrows': loc = aim((26.9, 19.6, G(26, 19) + .34), (26.5, 19.8, G(26, 19) + .34), (25.2, 22.2, G(25, 22) + .20), lens=42, fs=2.8, sharp=3.0)
    if n == 'leaves': loc = aim((27.2, 24.2, G(27, 24) + .85), (28.0, 24.4, G(28, 24) + .85), (29.4, 27.4, zt + .4), (30.6, 27.4, zt + .4), lens=24, fs=4., sharp=2.6)
    if n == 'light': loc = aim((34.6, 27.6, G(34, 27) + 1.15), (33.6, 26.8, G(33, 26) + 1.25), (22.5, 15.5, 2.6), (22., 15.2, 2.9), lens=26, fs=5.6, sharp=9.)
    if n == 'stars': loc = aim((36.4, 11.9, G(36, 12) + 1.05), (36.0, 11.9, G(36, 12) + 1.1), (27.5, 24.5, 5.4), (27.2, 24.5, 5.8), lens=20, fs=0)
    if n == 'morning': loc = aim((22.2, 11.9, G(22, 12) + 1.5), (23.4, 13.2, G(23, 13) + 1.5), (31.5, 25.5, 1.5), lens=26, fs=5.6, sharp=12.)
    if n == 'columns': loc = aim((21.4, 24.1, G(21, 24) + 1.35), (24.4, 24.1, G(24, 24) + 1.35), (33., 26.2, 1.15), (36., 26.4, 1.15), lens=27, fs=4., sharp=6.)
    if n == 'sky': loc = aim((31.2, 12.4, G(31, 12) + 1.4), (31.2, 12.4, G(31, 12) + 1.4), (29.6, 26.0, 5.2), (29.0, 25.6, 8.4), lens=22, fs=0)
    if n == 'lamp': loc = aim((36.2, 12.8, G(36, 13) + 1.7), (33.4, 17.6, G(33, 17) + 1.45), (29., 26., 1.45), (29., 26.5, 1.2), lens=26, fs=4., sharp=(29., 25.4, 1.), k=S_(u) * .6 + u * .4)
    if n == 'birds': loc = aim((37.6, 12.2, G(36, 12) + 1.5), (37.9, 12.2, G(36, 12) + 1.5), (31., 26., 3.7), (34., 24., 5.6), lens=27, fs=0)
    if n == 'out': loc = aim((rx + .62, ry - 1.02, rz + .24), (rx + .28, ry - .74, rz + .20), (rx + .04, ry, rz + .09), (rx - .06, ry, rz + .13), lens=40, fs=2.8)
    if n == 'clouds': loc = aim((24.0, 13.0, G(24, 13) + 1.2), (24.0, 13.0, G(24, 13) + 1.2), (32., 25., 7.8), (32.4, 25., 7.4), lens=19, fs=0)
    if n == 'rain': loc = aim((px + .9, py - 2.5, pz + .95), (px + .75, py - 2.3, pz + .95), (px - .1, py + 1.4, pz + .75), lens=28, fs=4., sharp=2.9)
    if n == 'mud': loc = aim((px + .85, py - 1.35, pz + .62), (px + .62, py - 1.12, pz + .50), (px + .05, py + .25, pz + .02), lens=34, fs=4., sharp=1.45)
    B.alive(st, t, tt, loc); st['mv'](tt + .6); L = st['L']; [l(tt + 1) for l in L]
    if n == 'birds': st['burst'](.06 + max(0, tt - .25))
    if n == 'sparrows':
        for j, a in enumerate(st['C'].actors[st['sp0']:]):  # small hops, and one of them flies off
            T0 = .3 + .47 * j; v = S_((tt - T0) / .16); w = S_((tt - T0 - .9) / .16); a['o'].location.x += .11 * (v + w) * (1 if j % 2 else -1); a['o'].location.z += .05 * (math.sin(math.pi * v) + math.sin(math.pi * w)); a['o'].rotation_euler.x = .5 * max(0, math.sin(tt * 3.4 + j * 2)) ** 8
    if n == 'light': st['sky']['sun'].data.energy = .9 * (1 - .75 * u); bpy.context.scene.view_settings.exposure = 2.7 - .6 * u
    if st['ang']: st['ang'].default_value = (.035 if n == 'stars' else .012) * tt + .3
    if n == 'clouds': st['cl'][1].default_value[0] = 5. + .055 * tt; st['cl'][0].location = (-2600 + 900 * tt, 0, 0)
    if n == 'sky': st['cl'][1].default_value[0] = 7 * 3.7 + .035 * tt + .2; bpy.context.scene.view_settings.exposure = .25 + .5 * S_(tt / 3.)
    if n == 'out':  # in the first breath of the shouting one flame bends, and is gone
        l = L[6]; k = 1 - S_((tt - 1.05) / .34); l.f.hide_render = k < .02; l.l.data.energy *= k; l.f.scale = (1, 1, max(.02, k)); l.f.rotation_euler.y = 1.1 * S_((tt - .8) / .4); st['wisp'][0](tt + 1.2, loc); o = st['wisp'][1]; o.scale = (1, 1, max(.02, S_((tt - 1.2) / 1.1))); o.hide_render = tt < 1.2
        for j in (5, 7, 8, 9, 10, 11): L[j].f.rotation_euler.y = .32 * math.exp(-((tt - 1.) / .35) ** 2) + .05 * math.sin(tt * 6 + j)
    if n in ('rain', 'mud'):
        st['pw'].default_value = t * .7; st['rings'](tt + 3, 1. if n == 'rain' else .45); top = zt + .2
        for o, a, b, p, f0 in st['drips']: s = (tt / p / (1 if n == 'rain' else 2.2) + f0) % 1 * p * (1 if n == 'rain' else 2.2); z = top - 4.905 * s * s; o.location = (a, b, z if z > G(a, b) else -9); v = 9.81 * s; o.scale = (.0030, .0030, .005 + v * .009)
    if n == 'rain': st['rain'](tt + 5, (px + .8, py - 14.5, 1.8), (px, py - 20, 1.6), .0)
