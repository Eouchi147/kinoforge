"""The Road, the open land: the steep road of sharp stones up to the green town, its closed gate, the two bare mountains and the valley between them (bare, then years later green), the long straight road, the narrow valley with the low tents. No person, no shadow of one; metres. Four lands, far apart along y."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from drape import drape
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.; ORG = dict(up=0., mounts=14000., long=28000., camp=42000.)
def V(on, sky, a, b, lens=(30, 32), hz=(120, 1800, '#bfae98', .88), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
MW = (5.229, 5.985, 3.294); GREY = (60, 900, '#8a9298', .94); DSK = (100, 1500, '#5d7189', .9); NGT = (100, 1500, '#1b3552', .92); CL = dict(toward=(.4, -.8), sun=1.1, height=.9, soft=.5)
SHOTS = [
 # the road to the green town
 V('up town', 'day', ((-46, -120, 40), (12, 90, 8)), ((-24, -96, 34), (12, 90, 8)), (30, 34), toward=(-.7, -.7), sun=5.5, height=.8, sunc='#fff0d6'),
 V('up', 'night', ((40, -260, 30), (60, 420, 170)), ((60, -210, 32), (60, 420, 176)), (30, 32), NGT, moon=3.4, moonto=(-.7, .5, -.5), milky=MW),
 V('up', 'day', ((-1.3, -8.5, 1.35), (.3, 9, 1.9)), ((-.5, -3.4, 1.35), (.8, 15, 3.2)), (30, 32), toward=(-.6, -.8), sun=6, height=.9, sunc='#fff0d6'),
 V('up thrown', 'day', ((-2.0, -1.4, .85), (.6, 2.6, .25)), ((.4, -1.9, .8), (1.2, 2.6, .25)), (32, 34), toward=(-.8, -.4), sun=5, height=.5, sunc='#ffe2b8'),
 V('up thrown sandals', 'gold', ((-.95, -.9, .95), (.02, .55, .12)), ((-.42, -.38, .58), (.05, .55, .06)), (38, 44), toward=(-.9, -.4), sun=4, height=.34),
 V('up sandals', 'dusk', ((-.9, -1.0, .55), (.1, 2.2, .35)), ((-.5, -1.6, .75), (.1, 4.2, .8)), (34, 30), DSK, toward=(.8, .5), sun=3.4, height=.20, moon=2.6, moonto=(-.4, .8, -.5)),
 V('up town gate', 'day', ((-4.0, 41, 1.7), (.4, 62, 3.0)), ((-1.2, 47, 1.7), (.3, 62, 2.7)), (32, 38), toward=(-.6, -.8), sun=5.5, height=.8, sunc='#fff0d6'),
 V('up', 'cloud', ((1.6, 14, 1.6), (-.6, -22, -1.8)), ((1.2, 9.5, 1.5), (-1.0, -28, -2.8)), (30, 32), GREY, **CL),
 V('up cloud', 'day', ((.4, -14, 1.5), (3, 60, 13)), ((.4, -13, 1.5), (3, 60, 36)), (28, 27), (120, 1800, '#a9b7c2', .88), toward=(.25, .95), sun=5, height=1.0, sunc='#fff3dc', soft=.02),
 # the two mountains
 V('mounts', 'cloud', ((-190, -760, 150), (0, 300, 150)), ((-60, -800, 170), (0, 300, 150)), (28, 29), (300, 3200, '#8a9298', .9), **CL),
 V('mounts', 'dusk', ((0, -620, 62), (0, 420, 96)), ((0, -470, 56), (0, 420, 90)), (32, 36), (200, 2600, '#6d7488', .9), toward=(.05, 1), sun=2.8, height=.11),
 V('mounts fields', 'dawn', ((-26, -470, 74), (0, 200, 30)), ((14, -330, 58), (0, 200, 16)), (30, 33), (200, 2600, '#d9c6a4', .82), toward=(-.75, .35), sun=5.5, height=.36, sunc='#ffd9a0'),
 # the long road
 V('long', 'gold', ((-26, -40, 15), (4, 160, 0)), ((-6, -46, 19), (3, 160, 2)), (28, 30), (120, 1900, '#d9b790', .88), toward=(.8, .7), sun=5, height=.20),
 V('long torches', 'night', ((-30, -30, 9), (20, 400, 34)), ((10, -34, 10), (40, 400, 36)), (34, 38), NGT, moon=2.6, moonto=(-.7, .45, -.5), milky=MW),
 V('long', 'dawn', ((-60, -90, 60), (2, 200, 0)), ((-20, -50, 44), (2, 260, 6)), (28, 30), (120, 1900, '#d8b49a', .86), toward=(.06, 1), sun=4, height=.10, sunc='#ffc48c'),
 V('long', 'dawn', ((-1.2, -8, 1.6), (.4, 60, 2.6)), ((-.4, 4, 1.7), (.4, 80, 3.0)), (30, 33), (120, 1900, '#e2be9c', .86), toward=(.02, 1), sun=5, height=.12, sunc='#ffc48c', glow=1.),
 V('long', 'dawn', ((-.4, 4, 1.7), (.4, 80, 4.0)), ((-.2, 9, 1.8), (.4, 80, 9.0)), (33, 32), (120, 1900, '#e9c8a4', .88), toward=(.02, 1), sun=5.5, height=.15, sunc='#ffcf98', glow=1.),
 # the narrow valley
 V('camp', 'day', ((-7, -34, 13), (1, 14, 0)), ((-3, -29, 7.5), (1, 14, .8)), (28, 31), (60, 900, '#b9ab95', .85), toward=(.2, -.9), sun=4.5, height=1.4, sunc='#fff0d6'),
 V('camp glow', 'night', ((-3, -20, 1.7), (1, 30, 5)), ((-3, -21, 1.8), (1, 30, 13)), (30, 28), NGT, moon=2.6, moonto=(-.55, .55, -.65), milky=MW),
 V('camp lampsc', 'night', ((-5.5, -19, 2.4), (1, 12, 1.4)), ((-1.8, -17, 2.0), (1.4, 12, 1.4)), (30, 34), NGT, moon=2.2, moonto=(-.55, .55, -.65), milky=MW)]
DURATION = EACH * len(SHOTS)
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def one(f): return lambda x, y: float(f(np.array([float(x)]), np.array([float(y)]))[0])
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1))
def g_up(x, y):  # a road that climbs between walls of rock towards y > 0; the green town on a shelf at the top
    line = .9 * np.sin(y / 9) + 2.2 * np.sin(y / 31 + 1); d = np.abs(x - line * np.clip(1 - np.abs(y) / 260, 0, 1)); base = np.where(y < 40, .16 * y, 6.4 + .02 * (y - 40)) * np.exp(-np.clip(-y - 60, 0, 1e9) / 260); side = sm((d - 2.6) / 7); r = noise(x / 13 + 4, y / 13 + 4, 21, 7, .52, ridge=True); far = sm((np.hypot(x, y - 40) - 60) / 420); shelf = np.exp(-(np.hypot(x - 10, y - 88) / 42) ** 4)
    z = base * (1 - .6 * far) + side * (1.2 + 6.5 * r) * (1 - .9 * shelf) + .10 * (noise(x / 1.4, y / 1.4, 22, 5) - .5) + far * (260 * noise(x / 520 + 3, y / 520 + 1, 23, 8, .5, ridge=True) * (1 - .8 * np.exp(-((x + 30) / 120) ** 2 * (y < 0))) - 20 * (y < 0) * np.exp(-((x + 30) / 160) ** 2)); return z
def g_mt(x, y):
    p = lambda cx, cy, R, H, s: H * np.clip(1 - (np.hypot(x - cx, (y - cy) * .82) / R), 0, 1) ** 1.12 * (.70 + .62 * noise(x / 170 + s, y / 170 + s, 31 + s, 9, .52, ridge=True)); far = np.clip((np.hypot(x, y) - 1100) / 2600, 0, 1); v = np.exp(-(x / 90) ** 2)
    return p(-470, 160, 560, 520, 1) + p(500, 220, 590, 560, 4) + 14 * noise(x / 60, y / 60, 36, 6, ridge=True) * (1 - .85 * v) + 330 * far * noise(x / 800 + 2, y / 800, 37, 7, ridge=True) * (1 - .7 * np.exp(-(x / 420) ** 2)) + .3 * noise(x / 6, y / 6, 38, 4)
def g_lg(x, y): r = np.hypot(x, y); d = np.abs(x - 6 * np.sin(y / 170) * np.clip(np.abs(y) / 60, 0, 1)); return .9 * noise(x / 40, y / 40, 41, 5) * sm((d - 3) / 30) + .10 * (noise(x / 3, y / 3, 42, 5) - .5) * sm((d - 1.2) / 2) - .10 * np.exp(-(d / 1.9) ** 4) + 280 * np.clip((r - 380) / 2600, 0, 1) ** 1.25 * noise(x / 640 + 5, y / 640, 43, 8, ridge=True) * (1 - .82 * np.exp(-(x / 230) ** 2) * (y > 0)) + 26 * np.exp(-((np.hypot(x - 70, y - 420)) / 150) ** 2) * noise(x / 40, y / 40, 44, 6, ridge=True)
def g_cp(x, y): c = 5 * np.sin(y / 27); d = np.abs(x - c); w = 9 + 5 * noise(y / 24, y * 0 + 2, 51, 3); s = sm((d - w) / 26); r = noise(x / 24 + 2, y / 24 + 2, 52, 8, .54, ridge=True); return s * (14 + 54 * r) + 4 * sm((d - w + 3) / 7) * noise(x / 5, y / 5, 53, 6, ridge=True) + .10 * (noise(x / 2, y / 2, 54, 5) - .5) + .012 * y
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 9000.); G = {}; rng = np.random.default_rng(9); hz = (120, 1800, '#bfae98', .88)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    def rockm(name, sets, tint, flat=None):
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); q = nor = None
            for i, (t, size) in enumerate(sets):
                m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; m.inputs['Rotation'].default_value = (.3 * i, .2 * i, .7 * i); l.new(c.outputs['Object'], m.inputs[0]); o = {}
                for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{t}/{k}.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .35; l.new(m.outputs[0], x.inputs[0]); o[k] = x
                o['disp'].image.colorspace_settings.name = 'Non-Color'; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = size * .05; l.new(o['disp'].outputs[0], b.inputs['Height']); nor and l.new(nor.outputs[0], b.inputs['Normal']); nor = b
                if q is None: q = o['diff'].outputs[0]
                else: a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'OVERLAY'; a.inputs[0].default_value = .7; l.new(q, a.inputs[6]); l.new(o['diff'].outputs[0], a.inputs[7]); q = a.outputs[2]
            a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); l.new(q, a.inputs[6]); l.new(nor.outputs[0], p.inputs['Normal']); out = a.outputs[2]
            if flat:  # green where the ground is flat: fields, after the years
                ge = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Normal'], s.inputs[0]); po = n.new('ShaderNodeSeparateXYZ'); l.new(ge.outputs['Position'], po.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .90; r.inputs['From Max'].default_value = .97; l.new(s.outputs['Z'], r.inputs[0]); r2 = n.new('ShaderNodeMapRange'); r2.inputs['From Min'].default_value = 60; r2.inputs['From Max'].default_value = 25; l.new(po.outputs['Z'], r2.inputs[0]); m2 = n.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; l.new(r.outputs[0], m2.inputs[0]); l.new(r2.outputs[0], m2.inputs[1]); gm = n.new('ShaderNodeMath'); gm.operation = 'MULTIPLY'; gm.name = 'GREEN'; gm.inputs[1].default_value = 0; l.new(m2.outputs[0], gm.inputs[0])
                br = n.new('ShaderNodeTexVoronoi'); br.inputs['Scale'].default_value = .028; br.distance = 'CHEBYCHEV'; l.new(c.outputs['Object'], br.inputs['Vector']); cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; e = cr.color_ramp.elements; e[0].color = lin('#5f7d35'); e[1].position = .3; e[1].color = lin('#86984a'); e.new(.5).color = lin('#4d6e2f'); e.new(.7).color = lin('#a8a85c'); e.new(.86).color = lin('#6b8a3c'); sp = n.new('ShaderNodeSeparateColor'); l.new(br.outputs['Color'], sp.inputs[0]); l.new(sp.outputs[0], cr.inputs[0]); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(gm.outputs[0], mx.inputs[0]); l.new(out, mx.inputs[6]); l.new(cr.outputs[0], mx.inputs[7]); out = mx.outputs[2]
            l.new(out, p.inputs['Base Color'])
        return K.mat(name, '#8a6b52', .95, tex=f, haze=hz, Specular_IOR_Level=.12)
    hill = rockm('hill', [('rock_face_03', 30.), ('rock_boulder_dry', 5.)], '#f3d9bd'); dirt = rockm('dirt', [('sandy_gravel', 2.6), ('sand_03', 11.)], '#ffe4c2'); big = rockm('big', [('rock_face_03', 150.), ('aerial_rocks_02', 60.)], '#f0d8c0', True); mats = [hill, dirt, big]
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if m]
    def land(k, fn, far, kk, n, m, m2=None, thr=.35):
        u = lod(n, far, kk); X, Y = np.meshgrid(u, u); Z = fn(X, Y); o = K.grid(k, X, Y, Z, m, loc=(0, ORG[k], 0))
        if m2: o.data.materials.append(m2); gy, gx = np.gradient(Z, u, u); s = np.hypot(gx, gy); s = (s[:-1, :-1] + s[1:, 1:]) / 2; o.data.polygons.foreach_set('material_index', (s > thr).astype(np.int32).reshape(-1)); o.data.update()
        return g(k, o)
    land('up', g_up, 3600., 5.0, 1500, dirt, hill); land('mounts', g_mt, 5200., 2.6, 1500, big); land('long', g_lg, 4600., 5.4, 1300, dirt, hill, .5); land('camp', g_cp, 900., 3.6, 1300, dirt, hill, .55)
    def scatter(k, key, fn, n, rad, lo, hi, cx=0, cy=0, clear=None, p=2.4):
        f = one(fn)
        for i in range(n):
            r = rad * rng.random() ** .62; a = rng.uniform(0, 6.3); x, y = cx + r * math.cos(a), cy + r * math.sin(a); s = lo * (hi / lo) ** (rng.random() ** p)
            if clear and clear(x, y) and s > .12 or k == 'up' and math.hypot(x - .05, y - .55) < .30 + s * .9: continue
            m = RK[i % len(RK)]; o = g(key, K.add('r', m, loc=(x, ORG[k] + y, f(x, y) - s * .18), rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(0, 6.3)))); q = s / max(m['size']); o.scale = (q, q * rng.uniform(.8, 1.2), q * rng.uniform(.8, 1.3))
    onroad = lambda x, y: abs(x - (.9 * math.sin(y / 9) + 2.2 * math.sin(y / 31 + 1)) * max(0, 1 - abs(y) / 260)) < 1.5
    scatter('up', 'up', g_up, 2600, 34, .05, 1.7, 0, 4, onroad); scatter('up', 'up', g_up, 1500, 9, .02, .10, 0, 0); scatter('up', 'thrown', g_up, 320, 3.8, .05, .13, .4, 1.8, None, 1.); scatter('camp', 'camp', g_cp, 1500, 46, .06, 2.2, 0, 0, lambda x, y: abs(x - 5 * math.sin(y / 27)) < 8); scatter('long', 'long', g_lg, 1600, 60, .03, .5, 0, 20, lambda x, y: abs(x) < 2.2)
    # sandals on the road, the edge of the soles dark
    lea = K.mat('leather', '#5e4028', .82, bump=(55, .8, .006)); stain = K.mat('stain', '#3a120c', .5, bump=(40, .4, .004)); fu = one(g_up)
    for d in (-1, 1):
        x, y = .05 + d * .075, .55 + d * .035; t = np.linspace(0, 6.283, 64, endpoint=False); L = [((.046 + .008 * math.sin(q)) * math.cos(q) * (1 + .12 * math.sin(q)), .135 * math.sin(q)) for q in t]; e = K.empty('sandal', (x, y, fu(x, y) + .035)); e.rotation_euler = (.16, 0, d * .10); K.flat('sole', [L], .012, .002, lea, loc=(0, 0, .009), par=e); st = K.flat('st', [[(a * 1.012, b * 1.008) for a, b in L]], .005, .001, stain, loc=(0, 0, .0045), par=e)
        for yy, h in ((.038, .042), (-.048, .046)):
            c = K.D.curves.new('strap', 'CURVE'); c.dimensions = '3D'; c.extrude = .011; c.bevel_depth = .0014; sp = c.splines.new('NURBS'); pts = [(-.046, yy, .010), (-.046, yy, h), (0, yy + .008, h * 1.25), (.046, yy, h), (.046, yy, .010)]; sp.points.add(4); [setattr(q, 'co', (*w, 1)) for q, w in zip(sp.points, pts)]; sp.use_endpoint_u = True; sp.order_u = 3; K.add('strap', c, lea, par=e)
        g('sandals', e, *e.children)
    # the green town on its shelf: a wall with a closed gate, houses, trees
    clays = [tile(K, 'clay%d' % i, 'plastered_wall_04', 3.4, c, bump=1.5, sat=.85) for i, c in enumerate(('#cfa67c', '#bb946c', '#d9bb94'))]; wood = tile(K, 'wood', 'wood_table_worn', 1.1, '#7a5638', bump=1.6); dark = K.mat('dark', '#120d0a', 1, Specular_IOR_Level=0); iron = K.mat('iron', '#3b3630', .5, .8); leaf = K.mat('leaf', '#4c5c30', .8, haze=hz); mats.append(leaf); import bmesh; me = K.D.meshes.new('tree'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=4, radius=1); b.to_mesh(me); b.free(); v = np.array([q.co[:] for q in me.vertices]); q = noise(v[:, 0] * 3 + v[:, 2] * 2 + 9, v[:, 1] * 3 - v[:, 2] * 1.5 + 9, 70, 5, ridge=True); v = v * (.60 + .8 * q)[:, None]; me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); me.update(); me.materials.append(leaf); z0 = fu(0, 62)
    for s in (-1, 1): g('town', K.box('tw', (3.4, 3.0, 6.4), clays[0], .16, loc=(s * 3.6, 62.4, z0 + 2.7)), *[K.box('mer', (.62, .5, .6), clays[0], .08, loc=(s * 3.6 - 1.35 + .9 * i, 61.1, z0 + 6.2)) for i in range(4)])
    g('town', K.box('over', (4.0, 1.6, 1.7), clays[0], .1, loc=(0, 62.6, z0 + 4.75)))
    for i in range(12): g('town', K.box('gp', (.322, .14, 4.1), wood, .015, loc=(-1.79 + .3255 * i, 62.0, z0 + 1.9)))
    for z in (.7, 2.1, 3.4): g('town', K.box('gb', (3.8, .06, .2), iron, .012, loc=(0, 61.91, z0 + z)), *[K.lathe('nl', [(0, 0), (.045, 0), (.034, .03), (0, .04)], iron, 16, loc=(-1.7 + .31 * i, 61.88, z0 + z), rot=(math.pi / 2, 0, 0)) for i in range(12)])
    for s in (-1, 1):
        for i in range(12): x = s * (7.2 + i * 4.1); y = 62.8 + .012 * i * i * 4; g('town', K.box('wl', (4.3, 1.2, 4.6 + .3 * math.sin(i * 2.1)), clays[i % 2], .12, loc=(x, y, fu(x, y) + 1.7), rot=(0, 0, s * .024 * i)))
    for i in range(120):
        x, y = rng.uniform(-46, 62), rng.uniform(68, 128); w, d, h = rng.uniform(4.5, 8), rng.uniform(4.5, 7), rng.choice([3.2, 3.6, 5.8, 6.6]); z = fu(x, y); g('town', K.box('h', (w, d, h + 1), clays[i % 3], .12, loc=(x, y, z + h / 2 - .4), rot=(0, 0, rng.normal(0, .12))), K.box('w', (.5, .1, .6), dark, 0, loc=(x - w * .2, y - d / 2 - .02, z + h - 1.2)), K.box('w', (.5, .1, .6), dark, 0, loc=(x + w * .22, y - d / 2 - .02, z + h - 1.2)))
    for i in range(420): x, y = rng.uniform(-60, 80), rng.uniform(64, 150); s = rng.uniform(1.1, 2.7); o = g('town', K.add('t', me, loc=(x, y, fu(x, y) + s * .9), rot=(0, 0, rng.uniform(0, 6)))); o.scale = (s, s, s * rng.uniform(.9, 1.4))
    # the green years: trees along the fields
    fm = one(g_mt)
    for i in range(1500):
        x, y = rng.normal(0, 85), rng.uniform(-420, 700); z = fm(x, y)
        if z > 34 or noise(np.array([x / 30 + 9]), np.array([y / 30 + 9]), 81, 3)[0] < .46: continue
        s = rng.uniform(1.6, 4.2); o = g('fields', K.add('t', me, loc=(x, ORG['mounts'] + y, z + s * .8), rot=(0, 0, rng.uniform(0, 6)))); o.scale = (s, s, s * 1.2)
    for i in range(90): x, y = rng.normal(10, 26), rng.normal(130, 40); w = rng.uniform(5, 9); g('fields', K.box('h', (w, w * .8, 4.4), clays[i % 3], .15, loc=(x, ORG['mounts'] + y, fm(x, y) + 1.4), rot=(0, 0, rng.uniform(0, 3))))
    # torches far off on the hills
    tm = K.mat('torch', '#ffab4d', 1, emit=60); fl_ = one(g_lg)
    for i in range(17): x, y = rng.uniform(-90, 190), rng.uniform(330, 470); g('torches', K.lathe('to', [(0, -.5), (.42, 0), (0, .9)], tm, 10, loc=(x, ORG['long'] + y, fl_(x, y) + 1.9)))
    # low tents of dark wool between the rocks
    wool = [tile(K, 'wool%d' % i, 'rough_linen', .5, c, rough=.98, bump=1.5) for i, c in enumerate(('#54402f', '#7a6047', '#3f3228', '#8d7657'))]; fc = one(g_cp); C = ORG['camp']; lm = K.mat('lampc', '#ffab4d', 1, emit=26)
    for i in range(23):
        y = -13 + i * 2.6 + rng.normal(0, .5); x = 5 * math.sin(y / 27) + (4.3 if i % 2 else -3.9) + rng.normal(0, .9); w, d, h, a = rng.uniform(3.2, 4.6), rng.uniform(2.4, 3.2), rng.uniform(1.35, 1.8), rng.normal(0, .3) + (.3 if i % 2 else -.3); u, v = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 70)); ridge = 1 - np.abs(v) ** 1.15; sag = .16 * np.cos(u * math.pi) * ridge; z = h * ridge * (.90 + .12 * np.cos(u * 2 * math.pi)) - .06 * np.cos(3 * u * math.pi) * (1 - ridge) * ridge + .03 * noise(u * 5 + i, v * 5 + 3, 90 + i, 4) + .22 * (1 - ridge); zb = fc(x, y); o = g('camp', K.grid('tent', u * w / 2 * (1 - .05 * ridge), v * d / 2 * (1.12 - .10 * ridge), z, wool[i % 4], loc=(x, C + y, zb - .05), rot=(0, 0, a))); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .02
        for q in (-.94, 0, .94): g('camp', K.lathe('pl', [(0, 0), (.03, 0), (.026, h + .14), (0, h + .14)], wood, 10, loc=(x + q * w / 2 * math.cos(a), C + y + q * w / 2 * math.sin(a), zb - .05)))
        if i % 4 == 1: q = (x - math.copysign(1.5, x) * 1.0, y - 1.3); zz = fc(*q); g('lampsc', K.lathe('l', [(0, 0), (.05, .02), (.07, .09), (.05, .17), (0, .2)], lm, 16, loc=(q[0], C + q[1], zz + .03)), K.point((q[0], C + q[1], zz + .5), 26, '#ffab57', .08))
    for i in range(6): g('glow', K.point((-60 + i * 26, C + 175 + 5 * (i % 2), 96), 90000, '#ff9f4a', 6.))
    # one cloud, light around its edge
    cm = K.D.materials.new('cloud'); cm.use_nodes = True; n, l = cm.node_tree.nodes, cm.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; tc = n.new('ShaderNodeTexCoord'); nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.1; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .58; l.new(tc.outputs['Object'], nz.inputs['Vector']); gr = n.new('ShaderNodeVectorMath'); gr.operation = 'LENGTH'; mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.1, 1.35); l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], gr.inputs[0]); su = n.new('ShaderNodeMath'); su.operation = 'MULTIPLY_ADD'; su.inputs[1].default_value = -1.05; l.new(gr.outputs['Value'], su.inputs[0]); am = n.new('ShaderNodeMath'); am.operation = 'MULTIPLY_ADD'; am.inputs[1].default_value = 3.0; am.inputs[2].default_value = -.98; l.new(nz.outputs['Fac'], am.inputs[0]); l.new(am.outputs[0], su.inputs[2]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -.10; r.inputs['From Max'].default_value = .22; r.inputs['To Max'].default_value = .075; l.new(su.outputs[0], r.inputs[0]); vs = n.new('ShaderNodeVolumeScatter'); vs.inputs['Anisotropy'].default_value = .55; vs.inputs['Color'].default_value = (.98, .98, 1, 1); l.new(r.outputs[0], vs.inputs['Density']); l.new(vs.outputs[0], n['Material Output'].inputs['Volume']); cb = K.box('cloud', (2, 2, 2), cm, 0, loc=(30, 420, 300)); cb.modifiers.clear(); cb.scale = (170, 80, 75); g('cloud', cb)
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, big=big, F=dict(up=fu, mounts=fm, long=fl_, camp=fc))
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); org = ORG[on[0]]; K = S['K']
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = k not in on
        S['H'].set(s['sky'], **s['k']); haze(K, S['mats'], *s['hz']); S['big'].node_tree.nodes['GREEN'].inputs[1].default_value = 1 if 'fields' in on else 0
        for o in S['H'].stars: o.location = (0, org, 0)
        K.b.context.scene.cycles.volume_bounces = 3 if 'cloud' in on else 0
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]
    if on[0] in ('up', 'camp', 'long') and q[0][2] < 20 and 'gate' not in on:  # heights are above the ground under them
        f = S['F'][on[0]]; h0 = mix(f(*s['a'][0][:2]), f(*s['b'][0][:2]), e); h1 = mix(f(*s['a'][1][:2]), f(*s['b'][1][:2]), e) if np.hypot(*(q[1] - q[0])[:2]) < 30 else h0; q[0][2] += h0; q[1][2] += h1
    if 'gate' in on: f = S['F']['up']; q[0][2] += mix(f(*s['a'][0][:2]), f(*s['b'][0][:2]), e); q[1][2] += f(0, 62)
    for p in q: p[1] += org
    K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
