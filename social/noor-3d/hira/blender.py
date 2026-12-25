"""The mountain of the cave, all its moments in the long film: the approved scene (cave/blender.py: the real mountain, scanned rock, the space between the stones) under one changing sky. No person, no shadow of one; where the angel is told of, only stone, light and words.
On the mountain one unit is ten metres, W3(a, b, c): a to the side, b away from the cave, c up; g: that high above the ground. Inside (key 'in') metres."""
import importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
from heavens import *
q = importlib.util.spec_from_file_location('cavescene', os.path.join(HERE, '..', 'cave', 'blender.py')); CV = importlib.util.module_from_spec(q); q.loader.exec_module(CV)
SETTINGS = dict(CV.SETTINGS, samples=48); EACH = 10.; IN = CV.IN
def V(on, sky, a, b, lens=(30, 32), hz=(30, 620, '#3c5f86', .93), lamp=None, **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, lamp=lamp, k=k)
G_ = lambda a, b, g: (a, b, ('g', g)); NM = dict(moon=3.4, moonto='side'); MK = dict(milky=(5.229, 5.985, 3.294)); SW = (-.86, -.51)
SHOTS = [
 # the mountain
 V('', 'dusk', ((-52, 74, 3), (-26, 0, -5)), ((-46, 68, 5), (-21, 0, -3)), (31, 32), toward=SW, sun=.8, height=.10, **NM),
 V('', 'day', ((-40, 60, 6), (-20, 5, -4)), ((-30, 64, 7), (-14, 5, -4)), (30, 31), (60, 900, '#b9c4c8', .85), toward=(.4, -.9), sun=5, height=1.1, sunc='#fff3df', soft=.01),
 V('', 'dawn', ((-50, 70, 0), (-20, 0, -3)), ((-40, 66, 2), (-16, 0, -3)), (31, 33), (40, 700, '#b7a49b', .85), toward=(.95, .3), sun=4, height=.16),
 # the climb
 V('house', 'dusk', ((3.0, 47, ('g', .75)), (0, 12, -3)), ((2.0, 41, ('g', .75)), (0, 10, -2)), (28, 30), toward=SW, sun=.7, height=.10, **NM),
 V('', 'night', ((5.0, 30, ('g', .5)), (1.2, 12, -3.2)), ((3.6, 25, ('g', .7)), (.8, 9, -2.2)), (28, 30), (30, 620, '#1f3d60', .93), moon=4, moonto='side', **MK),
 V('', 'night', ((8, 52, ('g', .7)), (0, 4, -5)), ((8, 49, ('g', .7)), (0, 4, 13)), (30, 27), (30, 620, '#1f3d60', .93), moon=3, moonto='side', **MK),
 V('', 'night', ((6.0, 22, ('g', 1.0)), (10, 60, -12)), ((7.0, 27, ('g', .9)), (11, 66, -13)), (27, 28), (30, 620, '#182c48', .95), moon=1.5, moonto='side', power=.8),
 V('', 'dawn', ((5.0, 30, ('g', .45)), (1.0, 12, -4)), ((3.8, 26, ('g', .75)), (.8, 8, -1.5)), (28, 28), (30, 620, '#b7a49b', .9), toward=(.95, .3), sun=5, height=.3),
 V('', 'cloud', ((6.5, 36, ('g', .5)), (1.4, 14, -5)), ((4.0, 27, ('g', .75)), (.8, 8, -2.4)), (28, 30), (20, 420, '#7f8b94', .95), toward=(.9, .2), sun=1.5, height=.5, soft=.3),
 # the cave from outside
 V('glow', 'dusk', ((-1.4, 4.6, .95), (0, -.1, .22)), ((-.5, 2.5, .45), (0, -.1, .14)), (31, 32), toward=SW, sun=.8, height=.10, moon=3.4, moonto='side'),
 V('', 'dawn', ((-1.0, 3.6, .62), (0, -.1, .2)), ((-.3, 1.7, .26), (0, -.1, .11)), (31, 32), (30, 620, '#8f8fa0', .9), toward=(.95, .3), sun=.8, height=.12, moon=1.2, moonto='side'),
 V('glow', 'night', ((-.25, 1.3, .22), (0, -.1, .1)), ((-1.9, 6.6, 1.5), (0, -.1, 1.7)), (32, 24), (30, 620, '#1f3d60', .93), moon=4, moonto='side', **MK),
 # inside
 V('in things', 'dusk', ((-.25, .75, .52), (.40, 1.9, .06)), ((.05, .65, .46), (.44, 1.9, .10)), (34, 38), lamp=60, toward=(0, 1), milky=CV.SKYIN),
 V('in', 'night', ((.10, -1.2, .75), (.05, 4, .95)), ((.06, -.9, .77), (.05, 4, .98)), (24, 24), lamp=13, toward=(0, 1), beam=60, milky=CV.SKYIN),
 V('in town', 'night', ((.05, 1.5, .62), (-.1, 6, .60)), ((.02, 3.1, .75), (-.15, 7, .5)), (26, 30), lamp=5, toward=(0, 1), milky=CV.SKYIN),
 V('in', 'night', ((-.50, 1.55, .32), (-.70, 2.5, .01)), ((-.62, 1.95, .22), (-.70, 2.5, .015)), (44, 52), lamp=6, toward=(0, 1), milky=CV.SKYIN),
 V('in', 'dawn', ((.03, .4, .80), (.05, 4, 1.0)), ((.10, -1.3, .74), (.05, 4, .96)), (25, 24), toward=(.3, 1), beam=20, milky=CV.SKYIN),
 V('in bare', 'cloud', ((.10, -1.2, .75), (.05, 4, .95)), ((.08, -1.0, .75), (.05, 4, .95)), (24, 24), toward=(0, 1), milky=CV.SKYIN),
 V('in bare sweep', 'day', ((-.05, -.4, 1.15), (-.1, 2.6, .0)), ((-.0, -.35, 1.12), (-.1, 2.6, .0)), (26, 26), toward=(0, 1), milky=CV.SKYIN),
 V('in bare', 'dawn', ((.10, -1.6, .7), (.05, 4, .85)), ((.0, 2.7, .95), (.05, 9, 1.2)), (24, 26), toward=(.3, 1), beam=10, milky=CV.SKYIN),
 V('in', 'night', ((.12, -.9, .72), (-.2, 3, .55)), ((-.25, .5, .5), (-.6, 2.7, .16)), (26, 32), lamp=13, toward=(0, 1), milky=CV.SKYIN),
 V('in grow', 'night', ((-.45, 1.3, .42), (-.70, 2.5, .05)), ((-.66, 2.05, .20), (-.70, 2.5, .03)), (36, 48), lamp=5, toward=(0, 1), milky=CV.SKYIN),
 # only stone and light
 V('in stone', 'night', ((-.1, 1.2, .9), (-1.4, 2.2, .95)), ((-.25, 1.25, .92), (-1.4, 2.15, .97)), (34, 36), toward=(0, 1), breath=.7, milky=CV.SKYIN),
 V('in stone', 'night', ((-.25, 1.25, .92), (-1.4, 2.15, .97)), ((-.55, 1.4, .95), (-1.4, 2.1, 1.0)), (36, 42), toward=(0, 1), breath=.7, milky=CV.SKYIN),
 V('in stone', 'night', ((-.55, 1.4, .95), (-1.4, 2.1, 1.0)), ((.0, 1.0, .9), (-1.4, 2.2, .9)), (40, 32), toward=(0, 1), breath=.7, milky=CV.SKYIN),
 V('in stone dust', 'night', ((.1, .6, .8), (-.7, 2.8, 1.0)), ((-.1, 1.1, .85), (-.5, 3.6, 1.15)), (32, 36), toward=(0, 1), breath=.7, milky=CV.SKYIN),
 # the morning over the real hills
 V('', 'dawn', ((-20, 40, 9), (60, 120, -14)), ((-20, 40, 10), (60, 120, 4)), (28, 26), (40, 640, '#d0a888', .93), toward='out', sun=5, height=.07, glow=1.),
 V('', 'gold', ((-40, 60, 8), (-14, 0, -8)), ((-28, 56, 5), (-14, 0, -10)), (30, 32), (40, 640, '#d8c0a2', .88), toward='out', sun=6, height=.22)]
STEP = {14: 6, 15: 4, 19: 2, 21: 3}; DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    S = CV.build(bpy, ctx); K = S['K']; old = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']
    for o in old: o.data.energy = 0
    for o in list(bpy.data.objects):  # thin spikes in the land, seen only from the path, are worn down
        if o.type == 'MESH' and o.name == 'ter':
            me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); ed = np.zeros(len(me.edges) * 2, np.int32); me.edges.foreach_get('vertices', ed); ed = ed.reshape(-1, 2); N = len(v); dg = np.bincount(ed.reshape(-1), minlength=N).clip(1); z = v[:, 2].astype(np.float64); b = z.copy()
            for _ in range(60): b = (np.bincount(ed[:, 0], b[ed[:, 1]], N) + np.bincount(ed[:, 1], b[ed[:, 0]], N)) / dg
            k = z - b > .22; print('land', o.name, N, 'worn', int(k.sum()), round(float((z - b).max()), 2)); z = np.where(k, b + .22 + .2 * (z - b - .22), z); v[:, 2] = z; me.vertices.foreach_set('co', v.reshape(-1)); me.update()
    for o in S['stars'].children: o.hide_render = True
    H = Heavens(K, 3000.); P = bpy.data.objects; rock = [m for m in bpy.data.materials if m.get('haze')]; W3 = S['W3']; clay = tile(K, 'hclay', 'clay_plaster', .35, '#cda27a', bump=1.5); lm = K.mat('hl', '#ffab4d', 1, emit=18)
    S['fl'].name = 'oldfl'; S['fl'].hide_render = True; S = dict(S, fl=K.lathe('flame2', [(.0001, 0), (.0078, .008), (.0094, .018), (.0066, .034), (.0026, .050), (0, .060)], K.mat('flame2', '#ff9d3c', 1, emit=26), 32, loc=(-.628, 2.5, S['fl'].location.z - .014)))  # a small pointed flame
    x, y, _ = W3(3.9, 43.2, 0); z = S['H'](x, y); yaw = math.atan2(S['side'][1], S['side'][0]); hs = [K.box('hb', (.62, .55, .34), clay, .012, loc=(x, y, z + .13), rot=(0, 0, yaw)), K.box('hw', (.05, .012, .06), lm, 0, loc=tuple(np.array(W3(3.75, 43.485, 0))[:2]) + (z + .2,), rot=(0, 0, yaw)), K.point(tuple(np.array(W3(3.75, 43.6, 0))[:2]) + (z + .18,), .5, '#ffab57', .02)]
    things = [o for o in P if any(o.name.startswith(k) for k in ('jar', 'bowl', 'bread', 'foodbag', 'mat', 'oil', 'flame', 'dust'))]; tl = [K.add('tl', bpy.data.meshes['s'] if 's' in bpy.data.meshes else None, lm)] ; K.D.objects.remove(tl[0]); r = np.random.default_rng(8); town = []
    ab = K.mat('abr', '#000000', 1); q = ab.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value = lin('#6f86a6'); q['Emission Strength'].default_value = .55; hm = []  # far below in the moonlight: dark roofs round one pale house
    for i, c in enumerate(('#1a3352', '#234265', '#16293f')): m = K.mat('far%d' % i, '#000000', 1); q = m.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value = lin(c); q['Emission Strength'].default_value = 1.; hm.append(m)
    cx, cy, cz = -60, 700, IN - 96; town.append(K.box('house0', (11, 11, 8), ab, .2, loc=(cx, cy, cz + 4), rot=(0, 0, .5)))
    for i in range(420):
        a, b = r.normal(0, 1, 2); x, y = cx + a * 62, cy + b * 42; w, d, h = r.uniform(6, 11), r.uniform(6, 10), r.uniform(3, 6.5)
        if math.hypot(x - cx, y - cy) < 26: continue
        town.append(K.box('far', (w, d, h), hm[i % 3], .1, loc=(x, y, cz + h / 2 - .02 * abs(x - cx) * 0), rot=(0, 0, r.uniform(-.4, .4))))
        if i % 3 == 0: town.append(K.box('farw', (1.1, .2, .9), lm, 0, loc=(x + r.uniform(-w / 3, w / 3), y - d / 2 - .4, cz + h * .55)))
    br = K.area((1.6, 6.2, IN + 3.4), (-1.35, 2.1, IN + .9), .16, 0, '#8fb0f4'); br.visible_camera = False; sw = K.sun((0, -1, -1), 0, '#fff0d8', .01)
    near = K.flame('flamenear', .060, .0096, 5); near.hide_render = True
    return dict(S, fl_=(S['fl'].data, near.data), HV=H, rock=rock, hs=hs, things=things, town=town, br=br, sw=sw)
def shot(S, n, u):
    import mathutils
    K, W3, s = S['K'], S['W3'], SHOTS[n]; on = s['on'].split(); ins = 'in' in on; k = dict(s['k']); beam, breath = k.pop('beam', 30 if ins else 0), k.pop('breath', None); side, dr = S['side'], S['dr']
    if S.get('n') != n:
        S['n'] = n
        if k.get('toward') == 'out': k['toward'] = tuple(dr * .8 + side * .5)
        if k.get('moonto') == 'side': k['moonto'] = tuple(-.72 * side - .50 * dr) + (-.48,)
        S['HV'].set(s['sky'], **k); haze(K, S['rock'], *s['hz'])
        for o in S['HV'].stars: o.location.z = IN if ins else 0
        for o in S['things']: o.hide_render = not ins or 'bare' in on or 'stone' in on
        for o in S['hs']: o.hide_render = 'house' not in on
        for q in ('far', 'ter'): K.D.objects[q].hide_render = ins  # the inside stands far below the outside: seen from in here the land above would hang in the sky
        K.D.objects['lamps'].hide_render = s['sky'] not in ('dusk', 'night'); K.D.materials['lamp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 5  # by day the town far below has no lamps lit
        for o in S['town']: o.hide_render = 'town' not in on
        for o, _, _ in S['dust']: o.hide_render = 'dust' not in on
        for o in P_out(K): o.hide_render = 'glow' not in on
        S['glow'].data.energy = .75 if 'glow' in on else 0; day = {'day': 1., 'cloud': .5, 'dawn': .35, 'gold': 1.}.get(s['sky'], 0); S['beam'].data.energy = 0 if breath is not None else beam + 260 * day; S['beam'].data.color = lin({'dawn': '#ffd9b0', 'day': '#eef3ff', 'cloud': '#dfe5ea'}.get(s['sky'], '#bcd2ff'))[:3]
        r = bpy_ridge(K); r.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin({'dawn': '#7f7f93', 'day': '#9fb4c6', 'cloud': '#7d8890', 'night': '#142a48'}.get(s['sky'], '#25476e'))
    p = s['lamp'] or 0; p = p * (1 + 7 * ease(0, 1, u) ** 2) if 'grow' in on else p; S['fp'].data.energy = p; S['fl'].hide_render = not p or not ins or 'bare' in on or 'stone' in on
    S['fl'].data = S['fl_'][n in (15, 21)]
    S['fl'].scale = (1, 1, 1. * (1 + (.9 * ease(0, 1, u) if 'grow' in on else 0)))
    if breath is not None: S['br'].data.energy = 420 * breath  # the moon, through the open mouth of the cave: it stays as it is, every light has a source one can believe
    else: S['br'].data.energy = 0
    S['sw'].data.energy = 5 if 'sweep' in on else 0
    if 'sweep' in on: S['sw'].rotation_euler = mathutils.Vector((mix(.75, -.75, u), -1, -.85)).to_track_quat('-Z', 'Y').to_euler()  # the light crosses the floor, one day in one shot
    e = u * u * (3 - 2 * u) * .35 + u * .65; C = S['cave']
    def place(v):
        if ins: return np.array((v[0], v[1], v[2] + IN), float)
        if isinstance(v[2], tuple): x, y, _ = W3(v[0], v[1], 0); return np.array((x, y, S['H'](x, y) + v[2][1]))
        return np.array(W3(*v), float)
    a, b = [place(v) for v in s['a']], [place(v) for v in s['b']]; K.look(S['cam'], tuple(mix(a[0], b[0], e)), tuple(mix(a[1], b[1], e)), lens=mix(*s['lens'], e))
def P_out(K): return [o for o in K.D.objects if o.name.startswith('o_')]  # the lamp and the things in the cave's mouth
def bpy_ridge(K): return K.D.materials['ridge']
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
