"""The Wells of Badr, the things: a cup turned over, dates and a little water, a bundle, a stick, the goods of the caravan, an empty saddle, a knot, date stones in the sand, iron, silver cups, a map in the sand, the dates of Umayr and how they fall, cut rope, the bread and the dates, an empty purse, a necklace. Every scene stands on its own piece of ground, 12 metres from the next. No person, no hand; metres."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import *
from drape import drape
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 6}; EACH = 10.
P = {k: i * 12. for i, k in enumerate(('cup', 'few', 'bundle', 'staff', 'goods', 'saddle', 'knot', 'stones', 'iron', 'wine', 'map', 'dates', 'rope', 'bread', 'purse', 'neck', 'spears'))}
def V(on, sky, a, b, lens=(42, 46), lamp=0, **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, lamp=lamp, k=k)
HOT = dict(toward=(.6, -.5), sun=6.5, height=1.1, sunc='#fff0d4', soft=.01); LATE = dict(toward=(-.9, .35), sun=5.5, height=.30, sunc='#ffbe86'); BACK = dict(toward=(.55, .8), sun=6, height=.36, sunc='#ffcf9c'); DWN = dict(toward=(.9, .4), sun=4.6, height=.24, sunc='#ffc79c'); NT = dict(moon=2.4, moonto=(-.5, .5, -.6))
SHOTS = [
 V('cup', 'day', ((-.62, -.95, .52), (0, .02, .05)), ((-.30, -.80, .36), (0, .02, .05)), **HOT),
 V('few', 'gold', ((-.42, -.72, .46), (.02, .02, .03)), ((.22, -.72, .38), (.04, .02, .03)), **LATE),
 V('bundle', 'gold', ((-.95, -1.25, .55), (0, .05, .16)), ((-.60, -1.05, .44), (0, .05, .16)), **BACK),
 V('staff', 'day', ((-1.1, -1.15, .40), (.0, .1, .02)), ((-.1, -1.25, .36), (.25, .1, .02)), (36, 38), **HOT),
 V('goods', 'gold', ((-1.35, -1.55, .85), (.05, .2, .26)), ((-.65, -1.35, .66), (.1, .2, .24)), (36, 40), **BACK),
 V('saddle', 'dawn', ((-1.5, -1.6, .85), (0, .1, .34)), ((-1.0, -1.45, .74), (0, .1, .34)), (38, 42), **DWN),
 V('saddle', 'gold', ((1.35, -1.35, .62), (.0, .1, .36)), ((.55, -1.65, .66), (.0, .1, .36)), (38, 40), **LATE),
 V('knot', 'gold', ((-.50, -.62, .42), (0, .0, .15)), ((-.30, -.50, .34), (0, .0, .15)), (46, 52), **LATE),
 V('knot', 'gold', ((.46, -.52, .30), (0, .0, .15)), ((.20, -.56, .32), (0, .0, .15)), (48, 52), **BACK),
 V('knot', 'gold', ((-.10, -.42, .30), (.0, .0, .15)), ((-.04, -.33, .27), (.0, .0, .15)), (56, 62), **BACK),
 V('stones', 'gold', ((-.16, -.30, .22), (0, .0, .0)), ((-.05, -.24, .17), (0, .0, .0)), (50, 56), **LATE),
 V('iron', 'cloud', ((-1.35, -1.45, .70), (-.05, .1, .22)), ((.25, -1.55, .60), (.05, .1, .22)), (38, 40), toward=(.4, .9), sun=2.2, height=.5, sunc='#cfe0f2', soft=.2),
 V('wine', 'night', ((-.80, -1.05, .55), (0, .1, .12)), ((-.35, -.95, .44), (.05, .1, .12)), (40, 44), 75, **NT),
 V('map', 'night', ((-.55, -.95, .75), (0, .08, .0)), ((-.25, -.85, .60), (.02, .08, .0)), (38, 42), 70, **NT),
 V('map', 'night', ((.55, -.80, .34), (.20, .10, .09)), ((.10, -.82, .32), (.20, .10, .10)), (42, 46), 75, **NT),
 V('dates', 'dawn', ((-.40, -.50, .34), (0, .0, .13)), ((-.22, -.40, .27), (0, .0, .13)), (48, 54), **DWN),
 V('dates', 'dawn', ((.26, -.34, .24), (0, .0, .135)), ((.05, -.36, .23), (0, .0, .135)), (54, 58), **DWN),
 V('dates', 'gold', ((-.03, -.30, .42), (0, .0, .13)), ((-.02, -.22, .36), (0, .0, .13)), (52, 58), **DWN),
 V('fall', 'gold', ((-.10, -.52, .16), (.0, .0, .06)), ((-.05, -.50, .14), (.0, .0, .04)), (50, 54), **BACK),
 V('rope', 'gold', ((-.72, -.90, .38), (.0, .05, .02)), ((-.35, -.80, .30), (.0, .05, .02)), (42, 46), **LATE),
 V('bread', 'gold', ((-.62, -.82, .48), (.0, .02, .06)), ((-.32, -.74, .38), (.0, .02, .06)), (42, 46), **LATE),
 V('bread', 'gold', ((.55, -.62, .30), (.12, .02, .06)), ((.36, -.58, .27), (.13, .02, .06)), (46, 52), **BACK),
 V('purse', 'dusk', ((-.40, -.52, .36), (.0, .02, .03)), ((-.18, -.46, .28), (.0, .02, .03)), (46, 52), 45, toward=(.5, .8), sun=1.6, height=.2),
 V('neck coins', 'night', ((-.46, -.55, .42), (.02, .0, .02)), ((-.22, -.44, .30), (.0, .0, .02)), (44, 52), 24, **NT),
 V('neck', 'night', ((.26, -.36, .22), (.0, .0, .01)), ((.04, -.36, .21), (.0, .0, .01)), (50, 56), 20, **NT),
 V('neck', 'night', ((-.13, -.20, .11), (-.03, -.02, .008)), ((-.02, -.20, .10), (.02, -.025, .008)), (58, 64), 20, **NT),
 V('neck', 'night', ((.0, -.36, .10), (.0, .05, .04)), ((.0, -.40, .10), (.05, .3, .11)), (46, 42), 22, **NT),
 V('neckfold', 'night', ((-.30, -.50, .32), (.0, .0, .03)), ((-.12, -.48, .28), (.0, .0, .03)), (48, 52), 20, **NT),
 V('bread', 'dawn', ((-.05, -.86, .40), (.0, .02, .05)), ((-.03, -.70, .33), (.0, .02, .05)), (42, 46), **DWN),
 V('knot', 'dawn', ((-.42, -.50, .30), (.0, .0, .15)), ((-.24, -.46, .28), (.0, .0, .15)), (50, 56), **DWN),
 V('spears', 'dusk', ((-6, -14, .9), (0, 2, 1.7)), ((-6, -13.4, .9), (0, 2, 3.0)), (38, 38), toward=(.1, 1), sun=2.6, height=.10)]
STEP = {18: 1}; DURATION = EACH * len(SHOTS)
def date(K, dm, name='date'):  # one date: wrinkled, a little cap where it hung
    o = K.lathe(name, [(0, -.021)] + [(.0108 * math.sin(a) ** .72, -.021 * math.cos(a)) for a in np.linspace(.12, 3.02, 22)] + [(0, .021)], dm, 36); v = np.array([q.co[:] for q in o.data.vertices]); a = np.arctan2(v[:, 1], v[:, 0]); n = noise(np.cos(a) * 3.4 + v[:, 2] * 38 + 9, np.sin(a) * 3.4 + 4, 7, 5, ridge=True); v[:, :2] *= (.80 + .34 * n)[:, None]; o.data.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); o.data.update(); me = o.data; K.D.objects.remove(o); return me
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 3000.); G = {}; rng = np.random.default_rng(21); LP = {}
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    at = lambda k, x=0, y=0, z=0: (x, P[{'coins': 'neck'}.get(k, k)] + y, z); sand = ground(K, 'sand', [('sand_03', 1.6), ('sandy_gravel', .8)], '#f2dcb8'); hard = ground(K, 'hard', [('sandy_gravel', 1.4)], '#e2c49c'); stone = ground(K, 'stone', [('rock_boulder_dry', 1.1)], '#e0cdb0'); clay = tile(K, 'clayf', 'clay_plaster', 1.2, '#c49a72', bump=1.2)
    wood = tile(K, 'wood', 'wood_table_worn', .8, '#7a5a3e', bump=1.4); linen = tile(K, 'linen', 'rough_linen', .22, '#d8cbb0', rough=.96, bump=1.4); wool = tile(K, 'wool', 'rough_linen', .26, '#6d5138', rough=.97, bump=1.6); redw = tile(K, 'redw', 'rough_linen', .22, '#7d2e22', rough=.97, bump=1.6); blue = tile(K, 'bluew', 'rough_linen', .2, '#2f4a5c', rough=.96, bump=1.5); lea = tile(K, 'lea', 'clay_plaster', .3, '#6f452a', rough=.62, bump=1.); rope = K.mat('rope', '#a1814f', .97, bump=(240, .9, .003), Specular_IOR_Level=.1)
    pot = K.mat('pot', '#a5694a', .75, bump=(26, .35, .003)); pale = K.mat('pale', '#c9a27c', .8, bump=(26, .35, .003)); silver = K.mat('silver', '#cfd2d4', .22, 1, bump=(60, .12, .001)); brass = K.mat('brass', '#b08a48', .3, 1, bump=(60, .12, .001)); steel = K.mat('steel', '#9ba1a8', .34, 1, bump=(30, .25, .002)); gold = K.mat('gold', '#e0ae52', .22, 1, bump=(120, .15, .0006)); water = K.mat('water', '#eef6f8', .0, Transmission_Weight=1., IOR=1.33); dm = K.mat('dt', '#6e3516', .44, bump=(260, .35, .0006), Coat_Weight=.5, Coat_Roughness=.2); pit = K.mat('pit', '#a07a50', .7, bump=(300, .5, .0008)); crust = K.mat('crust', '#c08c50', .85, bump=(26, .8, .006)); dme = date(K, dm); silk = K.mat('silk', '#8a2438', .34, Sheen_Weight=.6)
    pm = K.D.materials['crust']  # darker blisters on the bread
    n, l = pm.node_tree.nodes, pm.node_tree.links; p = n['Principled BSDF']; c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 22; t.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], t.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .44; e[0].color = lin('#d9ae74'); e[1].position = .68; e[1].color = lin('#5a3214'); e.new(.58).color = lin('#b98148'); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    F = {}
    def floor(k, m, size=3.2, amp=.02, dig=None, seed=None, res=700):  # its own piece of ground, falling away softly into a wide plain
        u = lod(res, 60., 4.6); X, Y = np.meshgrid(u, u); s = (seed or int(P[k])) + 3; fn = lambda x, y: amp * (noise(x / .5 + s, y / .5, s, 5) - .5) + .3 * (noise(x / 9 + s, y / 9, s + 1, 4) - .5) * np.clip((np.hypot(x, y) - 2) / 10, 0, 1) - (amp * (noise(np.array([s * 1.]), np.array([0.]), s, 5)[0] - .5)); Z = fn(X, Y); Z = Z + (dig(X, Y) if dig else 0); F[k] = lambda x, y: float((fn(np.array([x * 1.]), np.array([y * 1.])) + (dig(np.array([x * 1.]), np.array([y * 1.])) if dig else 0))[0]); return g(k, K.grid('fl', X, Y, Z, m, loc=(0, P[k], 0)))
    small = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if m]
    def peb(k, num, rad, lo=.006, hi=.05, clear=.0):
        for i in range(num):
            a, r = rng.uniform(0, 6.28), rad * rng.random() ** .6; x, y = r * math.cos(a), r * math.sin(a); s = lo * (hi / lo) ** rng.random() ** 2.4
            if math.hypot(x, y) < clear: continue
            m = small[i % 3]; o = g(k, K.add('p', m, loc=at(k, x, y, F[k](x, y) - s * .2), rot=tuple(rng.uniform(0, 6, 3)))); o.scale = (s / max(m['size']),) * 3
    def rock(k, x, y, s, top=.13, rz=0., sq=.62): m = small[0]; q = s / max(m['size']); o = g(k, K.add('rk', m, rot=(0, 0, rz))); o.scale = (q, q, q * sq); K.b.context.view_layer.update(); z = max((o.matrix_world @ __import__('mathutils').Vector(v)).z for v in o.bound_box); o.location = at(k, x, y, top - z); return o
    def onto(k, x, y):  # how high the stone is under a point
        import mathutils; K.b.context.view_layer.update(); o = [q for q in G[k] if q.name.startswith('rk')][0]; i = o.matrix_world.inverted(); a = i @ mathutils.Vector(at(k, x, y, 3)); d = (i.to_3x3() @ mathutils.Vector((0, 0, -1))).normalized(); h, q, _, _ = o.ray_cast(a, d); return (o.matrix_world @ q).z if h else F[k](x, y)
    def tube(k, name, pts, r, m, res=8): c = K.D.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; sp = c.splines.new('NURBS'); sp.points.add(len(pts) - 1); [setattr(sp.points[i], 'co', (*q, 1)) for i, q in enumerate(pts)]; sp.use_endpoint_u = True; sp.order_u = 4; sp.resolution_u = 6; c.materials.append(m); o = K.D.objects.new(name, c); K.C.objects.link(o); return g(k, o)
    def twist(k, pts, r, m, turns=26.):  # a real rope: three strands turned around each other
        pts = np.array(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; N = max(80, int(d[-1] / r * 2.2)); s = np.linspace(0, d[-1], N); q = np.stack([np.interp(s, d, pts[:, i]) for i in range(3)], -1)
        for _ in range(6): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
        w = np.gradient(q, axis=0); w /= np.linalg.norm(w, axis=1)[:, None]; a = np.cross(w, (.31, .22, .92)); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(w, a)
        for i in range(3): f = s / r * .75 + i * 2.094; tube(k, 'strand', q + r * .52 * (np.cos(f)[:, None] * a + np.sin(f)[:, None] * b), r * .56, m, 4)
    def dat(k, x, y, z, a=None, tilt=0): o = g(k, K.add('date', dme, loc=at(k, x, y, z), rot=(math.pi / 2 + tilt, rng.uniform(0, 6), rng.uniform(0, 6) if a is None else a))); o.scale = (1, 1, rng.uniform(.9, 1.15)); return o
    BOWL = lambda r, h, t=.006: [(0, 0), (r * .42, 0), (r * .44, h * .06)] + [(r * (.44 + .56 * math.sin(a)), h * (.06 + .94 * (1 - math.cos(a)))) for a in np.linspace(.1, math.pi / 2, 18)] + [(r - t * .4, h + t * .5), (r - t, h)] + [((r - t) * (.40 + .60 * math.sin(a)), h * (.10 + .90 * (1 - math.cos(a)))) for a in np.linspace(math.pi / 2, .1, 18)] + [(0, h * .10)]
    bowl = lambda k, x, y, r, h, m, z=0, rot=(0, 0, 0): g(k, K.lathe('bowl', BOWL(r, h), m, 96, loc=at(k, x, y, z), rot=rot)); JAR = lambda s: [(0, 0), (.055 * s, 0), (.09 * s, .05 * s), (.12 * s, .13 * s), (.115 * s, .20 * s), (.07 * s, .27 * s), (.042 * s, .30 * s), (.040 * s, .34 * s), (.055 * s, .365 * s), (.050 * s, .368 * s), (.034 * s, .34 * s), (.034 * s, .30 * s), (0, .29 * s)]
    def weave(n, l, p):  # flat strips of palm leaf, 7 mm wide, one over the other; the checker says which one is on top
        c = n.new('ShaderNodeTexCoord'); w = [n.new('ShaderNodeTexWave') for _ in range(2)]; ck = n.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = 1 / .007; l.new(c.outputs['Object'], ck.inputs['Vector'])
        for q, d in zip(w, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = math.pi / 10 / .007; l.new(c.outputs['Object'], q.inputs['Vector'])
        m = n.new('ShaderNodeMix'); m.data_type = 'FLOAT'; l.new(ck.outputs['Fac'], m.inputs[0]); l.new(w[0].outputs['Fac'], m.inputs[2]); l.new(w[1].outputs['Fac'], m.inputs[3]); h = n.new('ShaderNodeMath'); h.operation = 'POWER'; l.new(m.outputs[0], h.inputs[0]); h.inputs[1].default_value = .35
        z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 34; z.inputs['Detail'].default_value = 6; l.new(c.outputs['Object'], z.inputs['Vector']); k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; l.new(z.outputs['Fac'], k.inputs[0]); k.inputs[1].default_value = .9; o = n.new('ShaderNodeMath'); o.operation = 'MULTIPLY_ADD'; l.new(h.outputs[0], o.inputs[0]); o.inputs[1].default_value = .55; o.inputs[2].default_value = -.45; l.new(o.outputs[0], k.inputs[2])
        r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#5e4a28'); r.color_ramp.elements[1].color = lin('#d6bd88'); l.new(k.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = .0016; l.new(h.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    straw = K.mat('straw', '#c9ad75', .9, tex=weave); mat_ = lambda k, w, d, a=0, x=0, y=0: g(k, K.grid('mat', *(lambda xx, yy: (xx, yy, (.022 + .012 * noise(xx * 1.7 + 3, yy * 1.7, 5, 3)) * np.clip(np.minimum(w / 2 - np.abs(xx), d / 2 - np.abs(yy)) / .03, 0, 1) ** .5 - .003))(*np.meshgrid(w / 2 * np.sin(np.linspace(-1, 1, 160) * math.pi / 2), d / 2 * np.sin(np.linspace(-1, 1, 120) * math.pi / 2))), straw, loc=at(k, x, y), rot=(0, 0, a)))
    # a cup turned over on a mat
    floor('cup', hard); mat_('cup', 1.7, 1.1, .12); CUP = [(0, 0), (.032, 0), (.034, .006), (.045, .05), (.050, .10), (.047, .101), (.041, .05), (.029, .012), (0, .010)]; o = g('cup', K.lathe('cup', CUP, pot, 96, loc=at('cup', 0, .02, .128), rot=(math.pi, 0, 0))); g('cup', K.lathe('ring', [(.049, 0), (.056, .0006), (.058, 0)], K.mat('damp', '#6a5230', .7), 80, loc=at('cup', .16, -.06, .031)))
    # dates and a little water
    floor('few', hard, seed=31); mat_('few', 1.6, 1.1, -.1); bowl('few', -.13, .10, .105, .058, pale, .028); g('few', K.lathe('wt', [(0, .022), (.077, .022), (.066, .008), (0, .008)], water, 80, loc=at('few', -.13, .10, .028)))
    for x, y in ((.05, .0), (.085, .03), (.10, -.02), (.135, .02), (.07, -.05), (.12, .065), (.03, .055)): dat('few', x, y, .040)
    # everything they own, tied in one cloth
    floor('bundle', sand); u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 220), np.linspace(0, 1, 120)); th = v * math.pi * .93; R = .24 * np.sin(th) ** .8 * (1 + .12 * noise(np.cos(u) * 2 + 4, np.sin(u) * 2 + th, 9, 4)) * (1 + .11 * np.sin(9 * u + 2 * np.sin(3 * u)) * np.clip((v - .45) * 2.4, 0, 1)); Z = .19 - .20 * np.cos(math.pi - th) * -1; Z = .185 * (1 - np.cos(th)) * (1 + .06 * noise(np.cos(u) * 2, np.sin(u) * 2 + 7, 11, 3)); g('bundle', K.grid('bd', R * np.cos(u) * 1.2, R * np.sin(u), Z, blue, loc=at('bundle', 0, .05, -.01)))
    for i, a in enumerate((.5, 2.1, 3.7, 5.2)): q, w = np.meshgrid(np.linspace(0, 1, 60), np.linspace(-1, 1, 24)); L = .20 + .03 * (i % 2); x = q * L; wd = (.018 + .075 * q ** .8 * (1 - .75 * q ** 5)); y = w * wd; z = .355 + .10 * np.sin(q * 2.4) - .14 * q ** 2 + .018 * np.cos(w * 5) * q; g('bundle', K.grid('ear', x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z, blue, loc=at('bundle', 0, .05, 0))).modifiers.new('t', 'SOLIDIFY').thickness = .004
    g('bundle', *[K.lathe('kn', [(.030 + .017 * math.cos(a), .017 * math.sin(a)) for a in np.linspace(0, 6.283, 16)], blue, 40, loc=at('bundle', .003 * i, .05, .350 + .022 * i), rot=(.4 - .7 * i, .3 * i, i)) for i in range(2)]); peb('bundle', 60, 1.6, clear=.35); g('bundle', K.lathe('st', [(0, -.75), (.012, -.75), (.014, 0), (.011, .75), (0, .75)], wood, 16, loc=at('bundle', .36, .22, .03), rot=(math.pi / 2 + .02, 0, .5)))
    # a stick thrown away in the dust
    floor('staff', sand, dig=lambda x, y: -.012 * np.exp(-((y - .1 - .22 * x) / .04) ** 2) * (np.abs(x) < .75)); g('staff', K.lathe('st', [(0, -.72)] + [(.016 + .003 * math.sin(i * 1.7) + .002 * math.sin(i * 4.1), -.72 + 1.44 * i / 40) for i in range(41)] + [(0, .72)], wood, 24, loc=at('staff', 0, .1, .010), rot=(math.pi / 2 + .012, 0, math.atan(.22) + math.pi / 2))); peb('staff', 160, 1.6, .005, .045, .0)
    # the goods of the caravan: sacks, silver, folded silk, leather, spice
    floor('goods', sand); mat_('goods', 2.2, 1.5, .1, .1, .25)
    def sack(k, x, y, s, m, seed, openm=None):
        u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 200), np.linspace(0, 1, 100)); R = s * (.30 * np.sin(np.clip(v * 1.18, 0, 1) * math.pi * .80 + .25) ** .7) * (1 + .07 * noise(np.cos(u) * 2 + seed, np.sin(u) * 2 + v * 3, seed, 4)) * (1 + .10 * np.sin(11 * u + seed) * np.clip((v - .75) * 4, 0, 1)); Z = s * .62 * v; o = g(k, K.grid('sack', R * np.cos(u), R * np.sin(u), Z, m, loc=at(k, x, y, .02))); o.modifiers.new('t', 'SOLIDIFY').thickness = .008
        if openm: r = np.linspace(0, .22 * s, 40); q, w = np.meshgrid(np.linspace(0, 6.283, 90), r); g(k, K.grid('fill', w * np.cos(q), w * np.sin(q), .58 * s + .10 * s * (1 - (w / (.22 * s)) ** 2) + .006 * noise(w * np.cos(q) * 90, w * np.sin(q) * 90, 5, 3), openm, loc=at(k, x, y, .0)))
    spice = K.mat('spice', '#b5561c', .95, bump=(300, .8, .003)); pepper = K.mat('pepper', '#2a211b', .8, bump=(260, 1., .006)); sack('goods', -.46, .55, .62, linen, 3, spice); sack('goods', .05, .72, .70, wool, 5, pepper); sack('goods', .55, .62, .58, linen, 8)
    for i, m in enumerate((silk, blue, silk, K.mat('silk2', '#d3a13c', .36, Sheen_Weight=.6))):
        q, w = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 60)); o = g('goods', K.grid('fold', q * .19, w * .14 * (1 + .03 * np.sin(q * 5 + i)), .02 * np.sqrt(np.clip(1 - np.abs(w) ** 6, 0, 1)) + .004 * np.sin(q * 6 + 2 * i), m, loc=at('goods', -.34 + .012 * i, .08 + .008 * i, .035 + .036 * i), rot=(0, 0, .15 + .05 * i))); o.modifiers.new('t', 'SOLIDIFY').thickness = .022
    bowl('goods', .18, .10, .13, .085, silver, .034); g('goods', K.lathe('jar', JAR(.75), silver, 96, loc=at('goods', .46, .16, .034)), K.lathe('jar', JAR(.52), brass, 96, loc=at('goods', .66, .02, .034))); bowl('goods', .02, -.17, .07, .045, brass, .032); CN = [(0, -.001), (.0105, -.001), (.0115, 0), (.0105, .001), (0, .001)]
    for i in range(46): a, r = rng.uniform(0, 6.28), .10 * math.sqrt(rng.random()); g('goods', K.lathe('cn', CN, silver, 28, loc=at('goods', .18 + r * math.cos(a), .10 + r * math.sin(a), .085 + .035 * rng.random()), rot=(rng.uniform(-.6, .6), rng.uniform(-.6, .6), 0)))
    # an empty pack saddle on a stone
    floor('saddle', sand); rock('saddle', 0, .1, 1.05, .27, .4, .55); peb('saddle', 90, 2.2, clear=.5); e = g('saddle', K.empty('sd', at('saddle', 0, .1, .075))); e.rotation_euler = (0, 0, .35); u, v = np.meshgrid(np.linspace(-1, 1, 110), np.linspace(-1, 1, 90))
    for j, (m, k1, k2, lift) in enumerate(((wool, .46, .40, 0), (redw, .40, .36, .03))): o = g('saddle', K.grid('pad', u * k1 + .01 * np.sin(v * 7), np.sin(v * 1.45) * k2, k2 * .95 * np.cos(v * 1.45) - .10 + lift + .03 * np.cos(u * 3) + .014 * noise(u * 4 + j, v * 4, 5, 4), m, par=e)); o.modifiers.new('t', 'SOLIDIFY').thickness = .035
    for q in (-.25, .25):
        for s in (-1, 1): g('saddle', K.box('bow', (.048, .045, .56), wood, .014, loc=(q, s * .12, .36), rot=(s * .46, 0, 0), par=e))
        g('saddle', *[K.lathe('tie', [(.030 + .007 * math.cos(a), .007 * math.sin(a)) for a in np.linspace(0, 6.283, 12)], lea, 30, loc=(q, 0, .575 + .012 * i), rot=(0, .15 * i, 0), par=e) for i in range(3)])
    for s in (-1, 1): g('saddle', K.box('bar', (.70, .05, .045), wood, .014, loc=(0, s * .205, .265), par=e))
    twist('saddle', [(-.36, P['saddle'] - .20, .295), (-.44, P['saddle'] - .34, .13), (-.40, P['saddle'] - .46, .03), (-.15, P['saddle'] - .58, .022), (.18, P['saddle'] - .50, .022), (.36, P['saddle'] - .60, .022)], .011, rope)
    # a knot, tied well, lying over a stone
    floor('knot', sand); rock('knot', 0, 0, .60, .115, .7, .5); peb('knot', 70, 1.3, clear=.3); y0 = P['knot']; t = np.linspace(-1.02, 1.02, 90); zt = onto('knot', 0, 0); K_ = []
    ph = np.linspace(.20, 2 * math.pi - .20, 130); kx = (np.sin(ph) + 2 * np.sin(2 * ph)) * .021; ky = (np.cos(ph) - 2 * np.cos(2 * ph)) * .021; kz = -np.sin(3 * ph) * .017
    core = np.stack([ky, kx, kz], -1); a0, a1 = core[0], core[-1]; tail = lambda p, d: [(p[0] + d * q, p[1] + .10 * q * q * d * 6 + .02 * math.sin(q * 9), None) for q in np.linspace(.03, .55, 26)]; L = [(x, y0 + y, max(onto('knot', x, y), F['knot'](x, y)) + .020) for x, y, _ in tail(a0, -1)][::-1]; M = [(x, y0 + y, z + zt + .036) for x, y, z in core]; Rr = [(x, y0 + y, max(onto('knot', x, y), F['knot'](x, y)) + .020) for x, y, _ in tail(a1, 1)]; twist('knot', L + M + Rr, .0135, rope)
    # date stones in the sand
    floor('stones', sand, amp=.012, res=1000); pt = [(0, -.0125), (.0022, -.0118), (.0038, -.005), (.0040, .001), (.0034, .007), (.0016, .0118), (0, .0125)]
    for x, y, a in ((-.022, .004, .4), (.018, .020, 1.9), (.020, -.022, 2.8)): g('stones', K.lathe('pit', pt, pit, 30, loc=at('stones', x, y, F['stones'](x, y) + .0030), rot=(math.pi / 2, .3, a))); G['stones'][-1].scale = (1.35, 1.1, 1.3)
    crumb = K.mat('crumb', '#4a3a22', 1, bump=(400, 1., .004))
    for i in range(42): a, r = rng.uniform(0, 6.28), .015 + .05 * rng.random(); m = small[i % 3]; q = rng.uniform(.004, .017) / max(m['size']); o = g('stones', K.D.objects.new('cr', m.copy())); K.C.objects.link(o); o.data.materials.clear(); o.data.materials.append(crumb); x, y = r * math.cos(a), r * math.sin(a); o.location = at('stones', x, y, F['stones'](x, y) + .001); o.scale = (q,) * 3; o.rotation_euler = tuple(rng.uniform(0, 6, 3))
    peb('stones', 130, .7, .003, .014)
    # iron: helmets, mail, round shields, a bundle of swords in their sheaths
    floor('iron', hard); mail = K.mat('mail', '#8d939a', .38, 1)
    n, l = mail.node_tree.nodes, mail.node_tree.links; c = n.new('ShaderNodeTexCoord'); w = [n.new('ShaderNodeTexWave') for _ in range(2)]
    for q, d in zip(w, ('X', 'Y')): q.bands_direction = d; q.inputs['Scale'].default_value = 34; q.inputs['Distortion'].default_value = .3; l.new(c.outputs['Object'], q.inputs['Vector'])
    mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(w[0].outputs['Fac'], mu.inputs[0]); l.new(w[1].outputs['Fac'], mu.inputs[1]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = .006; l.new(mu.outputs[0], b.inputs['Height']); l.new(b.outputs[0], n['Principled BSDF'].inputs['Normal']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin('#15171a'); r.color_ramp.elements[1].color = lin('#aab0b6'); l.new(mu.outputs[0], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color'])
    fl = G['iron'][0]; bx = [K.box('b', (.60, .40, .22), None, .05, loc=at('iron', -.15, .25, .11), rot=(0, 0, .3)), K.box('b', (.34, .3, .16), None, .05, loc=at('iron', .35, .12, .08), rot=(0, 0, -.4))]; [setattr(q, 'hide_render', True) for q in bx]; g('iron', drape(K, 'b_mail', (1.05, .85), at('iron', -.12, .22, .34), bx + [fl], mail, .25, 120, 45, crumple=.05, seed=5), drape(K, 'b_mail2', (.7, .6), at('iron', .36, .10, .26), bx + [fl], mail, -.5, 100, 45, crumple=.07, seed=8)); [g('_no', q) for q in bx]
    HM = [(.112, 0), (.116, .03), (.110, .09), (.090, .15), (.050, .200), (.016, .226), (.006, .262), (0, .266)]
    for x, y, z, rot in ((-.33, .18, .245, (.1, -.12, .5)), (.05, .33, .235, (-.12, .1, 2.)), (.42, .02, .175, (.15, .2, 1.)), (-.62, -.14, .012, (1.15, .2, .6)), (.12, -.22, .012, (.0, .0, .3))): e = g('iron', K.empty('hm', at('iron', x, y, z))); e.rotation_euler = rot; g('iron', K.lathe('hm', HM, steel, 80, par=e), K.lathe('rm', [(.111, 0), (.122, 0), (.122, .022), (.112, .024)], brass, 80, par=e), K.box('ns', (.020, .006, .075), steel, .003, loc=(0, -.118, -.03), par=e))
    for x, y, a, tl in ((.78, .30, .3, 1.15), (-.85, .42, -.5, 1.2)): e = g('iron', K.empty('sh', at('iron', x, y, .30))); e.rotation_euler = (tl, 0, a); g('iron', K.lathe('sh', [(0, .10), (.12, .092), (.26, .05), (.335, .0), (.34, -.012), (.25, .035), (.12, .075), (0, .083)], lea, 110, par=e), K.lathe('bs', [(0, .15), (.03, .145), (.055, .12), (.075, .092), (0, .08)], brass, 50, par=e), K.lathe('rm', [(.326, .006), (.345, .004), (.347, -.012), (.33, -.014)], steel, 110, par=e))
    peb('iron', 90, 2.0, clear=.2)
    # silver cups, a wine jar, a rich carpet: only things
    floor('wine', hard); carpet = K.mat('carp', '#5e1c18', .95, bump=(160, .8, .003)); n, l = carpet.node_tree.nodes, carpet.node_tree.links; c = n.new('ShaderNodeTexCoord'); ck = n.new('ShaderNodeTexVoronoi'); ck.distance = 'MANHATTAN'; ck.inputs['Randomness'].default_value = 0; ck.inputs['Scale'].default_value = 7; l.new(c.outputs['Object'], ck.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = lin('#c39a52'); e[1].position = .14; e[1].color = lin('#5e1c18'); e.new(.40).color = lin('#22304a'); e.new(.52).color = lin('#74231c'); l.new(ck.outputs['Distance'], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color']); g('wine', K.grid('cp', *(lambda x, y: (x, y, .018 + .012 * noise(x * 1.5, y * 1.5, 6, 3)))(*np.meshgrid(np.linspace(-1.3, 1.3, 160), np.linspace(-.9, .9, 120))), carpet, loc=at('wine'), rot=(0, 0, .14)))
    GOB = [(0, 0), (.036, 0), (.037, .004), (.012, .012), (.008, .022), (.009, .045), (.022, .055), (.036, .075), (.043, .105), (.044, .125), (.0415, .125), (.040, .105), (.033, .078), (.018, .062), (0, .060)]
    for i, (x, y, f) in enumerate(((-.17, .02, 0), (.04, -.09, 0), (.22, .06, 0), (-.30, .22, 0), (.10, .25, 0), (-.02, .11, 1))): g('wine', K.lathe('gob', GOB, silver, 90, loc=at('wine', x, y, .024 + (.043 if f else 0)), rot=(math.pi / 2 - .12, 0, 2.4) if f else (0, 0, 0)))
    g('wine', K.lathe('jar', JAR(1.15), pot, 100, loc=at('wine', .42, .34, .02)), K.lathe('jar', JAR(.85), brass, 100, loc=at('wine', -.5, .42, .02))); LP['wine'] = (-.35, -.05, .75)
    # a map drawn in the sand with a stick
    def seg(x, y, p, w=.010, d=.012):
        z = x * 0
        for (x0, y0), (x1, y1) in zip(p, p[1:]): L = math.hypot(x1 - x0, y1 - y0) + 1e-9; s = np.clip(((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / L ** 2, 0, 1); q = np.hypot(x - x0 - s * (x1 - x0), y - y0 - s * (y1 - y0)); z = np.minimum(z, -d * np.exp(-(q / w) ** 4) + .0 * q); z = np.where(z > -d * .2, np.maximum(z, .006 * np.exp(-((q - 2.0 * w) / (.8 * w)) ** 2)), z)
        return z
    arc = lambda cx, cy, r, a0, a1, m=40, sy=1.: [(cx + r * math.cos(a), cy + sy * r * math.sin(a)) for a in np.linspace(a0, a1, m)]; MAP = [arc(-.05, .15, .30, .35, 2.7, 40, .8), arc(.0, -.36, .55, .9, 2.2, 40, .8), arc(-.12, .10, .035, 0, 6.3), arc(.02, .02, .035, 0, 6.3), arc(-.02, .17, .035, 0, 6.3), [(-.42, -.18), (-.20, -.06), (-.12, .05)], [(.36, .30), (.22, .20), (.07, .06)]]
    X_ = lambda x, y: sum(seg(x, y, p) for p in MAP); floor('map', sand, amp=.010, dig=X_, res=1200); e = g('map', K.empty('stick', at('map', .20, .12, F['map'](.20, .12) - .02))); e.rotation_euler = (.16, .22, 0); g('map', K.lathe('st', [(0, 0), (.004, 0), (.0085, .05), (.0095, .3), (.0085, .62), (0, .62)], wood, 18, par=e)); peb('map', 60, 1.3, .005, .03, .42)
    for x, y in ((-.30, .30), (-.24, .335), (-.36, .335), (-.30, .365)): m = small[1]; o = g('map', K.add('p', m, loc=at('map', x, y, F['map'](x, y) + .004), rot=tuple(rng.uniform(0, 6, 3)))); o.scale = (.026 / max(m['size']),) * 3
    LP['map'] = (-.75, .25, .42)
    # the dates of Umayr on a flat stone; then falling into the sand
    floor('dates', sand); rock('dates', 0, 0, .62, .12, 1.2, .42); peb('dates', 80, 1.2, clear=.32)
    for x, y, a in ((-.028, .006, .5), (.012, .018, 1.7), (.018, -.020, 2.7)): dat('dates', x, y, onto('dates', x, y) + .0100, a)
    FA = []
    for i, (x, y, a, t0) in enumerate(((-.045, .01, .4, .16), (.035, .03, 1.9, .24), (.02, -.035, 2.6, .33), (-.01, .06, 1.1, .45))):
        o = K.add('date', dme, loc=at('dates', x, y, 1)); g('fall', o); FA.append((o, x, y, a, t0))
    # cut rope
    floor('rope', sand); q = np.linspace(0, 1, 70); y0 = P['rope']; twist('rope', [(-.34 + .30 * s, y0 + .10 * math.sin(s * 7) + .02, F['rope'](-.34 + .30 * s, .1 * math.sin(s * 7)) + .010) for s in q], .010, rope); twist('rope', [(.06 + .36 * s, y0 + .09 * math.sin(s * 6 + 2) + .0, F['rope'](.06 + .36 * s, .09 * math.sin(s * 6 + 2)) + .010) for s in q], .010, rope); a = np.linspace(.4, 5.6, 80); twist('rope', [(.05 + .11 * math.cos(s), y0 + .16 + .08 * math.sin(s), F['rope'](.05, .16) + .012 + .003 * s) for s in a], .010, rope)
    for sx, x in ((1, -.035), (-1, .055)):
        for i in range(26): b = rng.uniform(-.9, .9); L = rng.uniform(.015, .045); tube('rope', 'fr', [(x, y0 + (.07 if sx > 0 else .08) + rng.uniform(-.006, .006), F['rope'](x, .05) + .010)] + [(x + sx * L * q * math.cos(b), y0 + (.07 if sx > 0 else .08) + L * q * math.sin(b), F['rope'](x, .05) + .010 + rng.uniform(-.004, .012) * q) for q in (.5, .8, 1.)], .0009, rope, 2)
    peb('rope', 110, 1.2)
    # two bowls: the bread they gave away, the dates they kept
    floor('bread', hard); mat_('bread', 1.8, 1.2, .06); bowl('bread', .15, .04, .15, .055, wood, .028); bowl('bread', -.19, .0, .095, .05, pot, .028)
    LOAF = [(0, 0), (.095, .001), (.112, .010), (.110, .022), (.098, .030), (.05, .032), (0, .031)]
    for i, (x, y, z, rx, ry) in enumerate(((.13, .05, .050, .05, 0), (.17, .035, .078, -.05, .04), (.145, .05, .106, .03, -.10))): o = g('bread', K.lathe('loaf', LOAF, crust, 90, loc=at('bread', x, y, z), rot=(rx, ry, i * 1.3))); v = np.array([q.co[:] for q in o.data.vertices]); v[:, 2] += .010 * (noise(v[:, 0] * 16 + i, v[:, 1] * 16, 12 + i, 4) - .5) * (v[:, 2] > .012); v[:, :2] *= (1 + .05 * noise(v[:, 0] * 9 + 3 * i, v[:, 1] * 9, 5, 3))[:, None]; o.data.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); o.data.update()
    for i in range(9): a, r = i * 2.4, .016 * math.sqrt(i); dat('bread', -.19 + r * math.cos(a), .0 + r * math.sin(a), .048 + .006 * (i % 2))
    # an empty purse on a table
    g('purse', K.box('table', (1.5, .9, .05), wood, .008, loc=at('purse', 0, .1, -.025)), K.box('wall', (4, .1, 2.4), clay, 0, loc=at('purse', 0, 1.3, .6))); u, v = np.meshgrid(np.linspace(0, 2 * math.pi, 180), np.linspace(0, 1, 90)); th = v ** .8 * math.pi * .93; fl_ = 1 + .10 * np.sin(8 * u + 2 * np.sin(2 * u)) * np.clip((v - .4) * 2, 0, 1); g('purse', K.grid('bag', .085 * np.sin(th) ** .75 * fl_ * np.cos(u) + .03 * v ** 3, .068 * np.sin(th) ** .75 * fl_ * np.sin(u) - .05 * v ** 3, .030 * (1 - np.cos(th)) * (1 + .25 * noise(np.cos(u) * 2, np.sin(u) * 2, 13, 4)) * .9, lea, loc=at('purse', -.01, .02, 0)))
    tube('purse', 'cord', [(.035 + .11 * s + .02 * math.sin(9 * s), P['purse'] - .05 - .05 * math.sin(4 * s), .046 * (1 - s) ** 3 + .003) for s in np.linspace(0, 1, 24)], .0022, rope, 4); tube('purse', 'cord', [(.03 - .02 * s, P['purse'] - .06 - .10 * s + .02 * math.sin(7 * s), .046 * (1 - s) ** 3 + .003) for s in np.linspace(0, 1, 24)], .0022, rope, 4); LP['purse'] = (-.38, .24, .34)
    # the necklace: onyx, carnelian and small gold beads on a dark cloth; silver and coins beside it; then folded away
    g('neck', K.box('table', (1.6, 1.1, .05), wood, .008, loc=at('neck', 0, .1, -.026))); fl = G['neck'][0]; cx, cy = np.meshgrid(np.linspace(-.42, .42, 260), np.linspace(-.30, .34, 200)); g('neck', K.grid('cloth', cx, cy, .003 + .010 * np.clip(noise(cx * 5 + 2, cy * 5, 61, 3, ridge=True) - .55, 0, 1) * np.clip(np.hypot(cx, cy) / .2 - .5, 0, 1) + .0004 * noise(cx * 90, cy * 90, 62, 2), tile(K, 'velv', 'rough_linen', .12, '#23303a', rough=.97, bump=1.), loc=at('neck'), rot=(0, 0, .1))); on = K.mat('onyx', '#15120f', .12, Coat_Weight=1.); cr = K.mat('carn', '#a5341a', .14, Coat_Weight=1., Subsurface_Weight=.25, Subsurface_Radius=(.01, .003, .001)); B = []
    t = np.linspace(-2.62, 2.62, 400); cu = np.stack([.105 * np.sin(t) * (1 + .06 * np.sin(3 * t + 1)), -.105 * np.cos(t) * .80 + .02 * np.cos(2 * t + .5) + .02], -1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cu, axis=0), axis=1))]; s = 0; i = 0; mid = d[-1] / 2
    while s < d[-1]:
        big = 1 - min(1, abs(s - mid) / mid); r = .0036 + .0040 * big if i % 3 == 0 else .0022 if i % 3 == 1 else .0030 + .0012 * big; ln = r * (1.35 if i % 3 == 0 else .62 if i % 3 == 1 else 1.); s += ln; x, y = np.interp(s, d, cu[:, 0]), np.interp(s, d, cu[:, 1]); x2, y2 = np.interp(s + .002, d, cu[:, 0]), np.interp(s + .002, d, cu[:, 1]); a = math.atan2(y2 - y, x2 - x); g('neck', K.lathe('bd', [(.0006, -ln)] + [(r * math.cos(q), ln * math.sin(q)) for q in np.linspace(-1.35, 1.35, 13)] + [(.0006, ln)], (cr if i % 6 else on) if i % 3 == 0 else gold if i % 3 == 1 else on, 28, loc=at('neck', x, y, .0045 + r), rot=(0, math.pi / 2, a))); s += ln; i += 1
    drop = [(0, -.012), (.0045, -.0105), (.0072, -.005), (.0066, .001), (.0030, .008), (.0010, .012), (0, .0125)]; m0 = cu[200]; g('neck', K.lathe('pend', [(q * 1.25, z * 1.25) for q, z in drop], cr, 48, loc=at('neck', m0[0], m0[1] - .024, .0125), rot=(-math.pi / 2, 0, .0)), K.lathe('cap', [(0, -.003), (.0042, -.003), (.0045, .001), (.0016, .005), (0, .005)], gold, 32, loc=at('neck', m0[0], m0[1] - .0095, .0105), rot=(-math.pi / 2, 0, 0)))
    for k, dd in (('neck', .0),): tube(k, 'thread', [(cu[i, 0] + 0, P['neck'] + cu[i, 1], .0075) for i in range(0, 400, 5)], .0006, rope, 3)
    for i in range(38): a, r = rng.uniform(0, 6.28), .06 * math.sqrt(rng.random()); g('coins', K.lathe('cn', CN, silver if i % 5 else gold, 36, loc=at('neck', .26 + r * math.cos(a), .10 + r * math.sin(a), .006 + .010 * (1 - r / .06) * rng.random() * 2), rot=(rng.uniform(-.3, .3), rng.uniform(-.3, .3), 0)))
    g('coins', K.lathe('brc', [(.032 + .0035 * math.cos(q), .0035 * math.sin(q)) for q in np.linspace(0, 6.283, 14)], silver, 90, loc=at('neck', -.24, .12, .009), rot=(.05, 0, 0)), K.lathe('brc', [(.030 + .003 * math.cos(q), .003 * math.sin(q)) for q in np.linspace(0, 6.283, 14)], silver, 90, loc=at('neck', -.215, .14, .015), rot=(.12, .08, 0))); bowl('coins', -.24, -.04, .05, .03, silver, .006)
    q, w = np.meshgrid(np.linspace(-1, 1, 160), np.linspace(-1, 1, 120)); vm = K.D.materials['velv']; o = g('fold', K.grid('fo', q * .125, w * .085 * (1 + .04 * np.sin(q * 4)), .010 + .020 * np.sqrt(np.clip(1 - np.abs(w) ** 5, 0, 1)) * np.clip(1 - np.abs(q) ** 9, 0, 1) + .006 * noise(q * 2 + 4, w * 2, 71, 4) + .010 * np.exp(-((w - .25 * q) / .10) ** 2), vm, loc=at('neck', 0, 0, .002), rot=(0, 0, .12))); o.modifiers.new('t', 'SOLIDIFY').thickness = .008; tube('fold', 'cord', [(.0, P['neck'] - .085 + .17 * s, .0405 + .004 * math.sin(3 * s)) for s in np.linspace(0, 1, 16)], .0024, redw, 5); LP['neck'] = (-.42, .32, .36)
    # one lamp of brass behind the necklace
    lb = [(0, 0), (.022, 0), (.024, .004), (.010, .010), (.010, .040), (.030, .052), (.034, .066), (.022, .080), (.008, .084), (0, .084)]; g('neck', K.lathe('lb', lb, brass, 80, loc=at('neck', .16, .36, 0)), K.lathe('lf', [(.0001, 0), (.0045, .005), (.0055, .011), (.0036, .021), (.0014, .031), (0, .037)], K.mat('lflame', '#ff9d3c', 1, emit=26), 28, loc=at('neck', .16, .325, .085)), K.lathe('sp', [(.006, 0), (.004, .035), (0, .035)], brass, 20, loc=at('neck', .16, .352, .068), rot=(1.1, 0, 0)))
    # tips of spears over a ridge
    u = lod(500, 300., 4.); X, Y = np.meshgrid(u, u); ridge = lambda x, y: 1.35 * np.exp(-((y - 1.) / 5.) ** 2) + .12 * (noise(x / 3, y / 3, 81, 5) - .5) - .7; g('spears', K.grid('rd', X, Y, ridge(X, Y), sand, loc=at('spears')))
    for i in range(150): x, y = rng.uniform(-26, 26), rng.uniform(2.6, 11); e = g('spears', K.empty('sp', at('spears', x, y, float(ridge(np.array([x]), np.array([y]))[0]) - .3))); e.rotation_euler = (rng.normal(0, .03), rng.normal(0, .03), rng.uniform(0, 3)); L = rng.uniform(2.2, 2.9); g('spears', K.lathe('sf', [(0, 0), (.015, 0), (.013, L), (0, L)], wood, 8, par=e), K.lathe('tp', [(.014, L - .02), (.016, L + .04), (.034, L + .10), (.020, L + .24), (0, L + .36)], steel, 4, par=e)); G['spears'][-1].scale = (1, .35, 1)
    lp = K.point((0, 0, 0), 0, '#ffb060', .03); bn = K.area((0, 0, 2), (0, 0, 0), 1.2, 0, '#9fc0e8'); K.world  # one lamp and one soft light, moved from scene to scene
    return dict(K=K, H=H, G=G, cam=K.cam(45, 4.), FA=FA, F=F, lp=lp, bn=bn, LP=LP)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; k0 = {'fall': 'dates', 'coins': 'neck', 'neckfold': 'neck'}.get(on[0], on[0]); org = P[k0]
    if S.get('n') != n:
        S['n'] = n; vis = set(on) | ({'neck', 'fold'} if 'neckfold' in on else set()) | ({'dates'} if 'fall' in on else set())
        for q, obs in S['G'].items():
            for o in obs:
                h = q not in vis
                if 'neckfold' in on and q == 'neck' and o.name.split('.')[0] in ('bd', 'pend', 'cap', 'thread'): h = True
                if 'fall' in on and q == 'dates' and o.name.split('.')[0] in ('date', 'rk'): h = True
                o.hide_render = h
        S['H'].set(s['sky'], **s['k'])
        for o in S['H'].stars: o.location = (0, org, 0)
        c = S['LP'].get(k0, (-.6, .4, .6)); S['lp'].location = (c[0], org + c[1], c[2]); K.b.context.scene.cycles.samples = SETTINGS['samples'] if 'fall' not in on else 40
    t = u * 11; S['lp'].data.energy = s['lamp'] * (1 + .05 * math.sin(5.1 * t) + .04 * math.sin(8.7 * t + 1)) * .22
    for o, x, y, a, t0 in S['FA']:
        gz = S['F']['dates'](x, y) + .006; b = (u - t0) * 11 * .5; h = max(0., .55 - 4.9 * max(b, 0) ** 2 * .5) if b >= 0 else .55; hit = math.sqrt(.55 / 2.45); a2 = max(0, b - hit); hop = max(0., .22 * a2 - 2.4 * a2 * a2); o.location = (x + .02 * min(a2, .12), org + y, gz + h + hop); o.rotation_euler = (math.pi / 2 + (3.2 * max(0, hit - b) if b < hit else 0), 1.0 + 2 * max(0, hit - b), a)
    e, q = camera_move(s, u); [p.__setitem__(1, p[1] + org) for p in q]; f = float(np.linalg.norm(q[1] - q[0])); c = S['cam'].data; c.dof.use_dof = 'spears' not in on; c.dof.focus_distance = f; c.dof.aperture_fstop = 5.6 if f > .8 else 9.
    K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
