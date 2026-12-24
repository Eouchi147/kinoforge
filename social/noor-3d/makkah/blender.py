"""The valley of Makkah in The Cave: bare rock on every side, the simple house of stone in the middle, later the clay town around it, and the small hill of Safa. No person, no shadow of one; metres; the house stands at 0, 0.
The old house was low, of rough stones, without a roof (Ibn Hisham); no cloth is shown on it. The idols are only rough standing stones."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from drape import drape
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.
def V(on, sky, a, b, lens=(30, 32), hz=(120, 1500, '#8a93a0', .85), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
MN = dict(moon=2.6, moonto=(-.8, .35, -.45)); E1 = (-5.9, -5.2)  # the corner of the black stone
SHOTS = [
 V('', 'night', ((-170, -300, 165), (0, 30, 0)), ((-150, -230, 95), (0, 40, 8)), (26, 28), (200, 1700, '#23405f', .85), toward=(.3, 1), milky=(5.229, 5.985, 3.294), **MN),
 V('gorge', 'night', ((-12, 88, 5), (2, 170, 12)), ((2, 92, 4.5), (4, 170, 11)), (28, 30), (120, 900, '#1f3b59', .85), toward=(.6, 1), **MN),
 V('', 'dawn', ((-30, -62, 7), (1, 0, 4.5)), ((-19, -42, 4), (1, 0, 4)), (32, 34), (120, 1300, '#bfa594', .85), toward=(.9, -.5), sun=5, height=.5),
 V('', 'dawn', ((-9.5, -11.5, 1.5), (-2, -4.5, 2.4)), ((-8.6, -10.5, 1.4), (-2.5, -4.8, 7.6)), (28, 26), (120, 1300, '#bfa594', .85), toward=(-.3, -1), sun=4.5, height=.5),
 V('drift', 'gold', ((-15, -12.5, 2.6), (-1, -4, 1.8)), ((-4, -16, 2.6), (1, -4, 1.8)), (30, 32), toward=(-1, -.45), sun=5.5, height=.42),
 V('idols drift', 'dusk', ((-17, -19, 2.0), (0, -3, 2.4)), ((3, -23, 2.2), (0, -3, 2.4)), (28, 28), (120, 1300, '#5a7490', .85), toward=(-.5, 1), sun=2.0, height=.10, moon=1.2, moonto=(.6, .7, -.4)),
 V('staff', 'gold', ((-8.0, -9.2, 1.3), (-2.8, -5.2, 1.0)), ((-6.2, -8.6, 1.2), (-2.6, -5.2, .95)), (34, 38), toward=(-.6, -1), sun=5.5, height=.55),
 V('carpet two', 'day', ((-3.4, -9.6, 1.5), (.6, -6.4, .15)), ((-1.6, -9.2, 1.1), (.75, -6.4, .12)), (34, 40), toward=(.75, .5), sun=6, height=.8, sunc='#fff0d6', soft=.01, power=2.),
 V('carpet', 'dusk', ((-1.8, -9.0, 1.1), (.7, -6.4, .15)), ((-3.6, -11.2, 1.9), (.7, -6.0, 1.0)), (40, 32), (120, 1300, '#5a7490', .85), toward=(-1, .3), sun=1.8, height=.12, moon=1.2, moonto=(.3, .8, -.5)),
 V('broken town', 'cloud', ((-13.5, -9.5, 1.4), (-4.8, -4.6, 1.5)), ((-10.5, -12.2, 1.5), (-4.8, -4.6, 1.4)), (32, 34), (80, 900, '#8f979c', .85), toward=(-.6, -1), sun=1.2, height=.8, soft=.5),
 V('gate town', 'dawn', ((-1.5, -13, 1.7), (3, -40, 2.0)), ((.2, -20, 1.8), (3, -40, 2.0)), (32, 38), (60, 700, '#c9ad93', .85), toward=(.06, -1), sun=5.5, height=.42),
 V('gap swords', 'gold', ((-8.6, -8.4, 1.75), (-5.5, -4.9, 1.2)), ((-7.4, -7.0, 1.45), (-5.7, -5.0, 1.25)), (36, 42), toward=(-1, -.6), sun=4.5, height=.4),
 V('cloth', 'day', ((-9.0, -9.0, 3.6), (-8.9, -8.8, 0)), ((-9.0, -9.0, 2.5), (-8.9, -8.85, 0)), (32, 34), toward=(-.8, -.6), sun=5, height=.8, sunc='#fff0d6'),
 V('lifted', 'day', ((-9.05, -9.05, 2.35), (-8.38, -8.32, .92)), ((-8.95, -8.94, 2.45), (-8.38, -8.32, .92)), (34, 35), toward=(-.8, -.6), sun=5, height=.8, sunc='#fff0d6'),
 V('town idols', 'gold', ((-95, -75, 26), (0, 10, 2)), ((-62, -84, 23), (0, 10, 2)), (30, 32), (100, 1100, '#d7b591', .85), toward=(1, -.5), sun=5, height=.42),
 V('town lamps', 'dusk', ((-52, -66, 9), (-6, 0, 5)), ((-56, -72, 24), (-6, 0, 3)), (30, 30), (100, 1100, '#4f6c8b', .85), toward=(-.2, 1), sun=1., height=.06, moon=1.4, moonto=(.7, .5, -.4)),
 V('town', 'gold', ((44, -52, 9.5), (4, -4, 2)), ((26, -62, 9), (0, -6, 2)), (32, 34), (100, 1100, '#d7b591', .85), toward=(-1, -.2), sun=5, height=.42),
 V('town', 'cloud', ((70, -66, 21), (0, 0, 0)), ((52, -76, 19), (0, 0, 1)), (32, 33), (60, 700, '#8f979c', .9), toward=(-.6, -1), sun=.8, height=1, soft=.6),
 V('town idols', 'dawn', ((92, -88, 2.6), (72, -60, 6)), ((88, -92, 5.5), (70, -58, 9.5)), (28, 30), (100, 1100, '#c9ad93', .85), toward=(.9, -.3), sun=4.5, height=.45),
 V('town idols', 'dawn', ((77, -67, 16.4), (4, -6, 0)), ((70, -60, 15.2), (0, 0, 0)), (28, 30), (100, 1100, '#c9ad93', .85), toward=(.9, -.2), sun=5, height=.45),
 V('town idols', 'dawn', ((66, -58, 13.8), (150, 60, 46)), ((69, -55, 14.0), (170, 50, 52)), (28, 32), (100, 1100, '#c9ad93', .85), toward=(-.2, 1), sun=4, height=.3),
 V('town idols', 'gold', ((56, -48, 9), (2, -2, 3)), ((44, -39, 6.5), (0, 0, 3.2)), (32, 36), (100, 1100, '#d7b591', .85), toward=(.9, -.3), sun=5.5, height=.3),
 V('town idols dust', 'day', ((24, -31, 1.7), (2, -4, 2.2)), ((23, -30.4, 1.7), (2, -4, 2.2)), (32, 34), (40, 600, '#cbbb9f', .85), toward=(.9, -.3), sun=6, height=.6, sunc='#fff0d6'),
 V('town idols', 'cloud', ((62, -54, 13.2), (2, -2, 1)), ((68, -58, 15.6), (6, -8, 0)), (34, 28), (60, 700, '#8f979c', .9), toward=(-.6, -1), sun=.8, height=1, soft=.6)]
DURATION = EACH * len(SHOTS)
def ground(x, y):
    r = np.hypot(x * .9, y * .62); up = np.clip((r - 95) / 330, 0, 1); q = noise(x / 170 + 4, y / 170 + 4, 80, 7, .46, ridge=True); z = (up * up * (3 - 2 * up)) ** .9 * (40 + 135 * q); z = z + np.clip(r - 80, 0, 60) / 60 * 9 * (noise(x / 22, y / 22, 81, 6, ridge=True) - .2)
    s = np.exp(-((x - 74) ** 2 + (y + 62) ** 2) / 320.); z = z + 14.5 * s * (.72 + .5 * noise(x / 9, y / 9, 82, 6, ridge=True))  # Safa
    d = np.abs((x - 200) * .62 - (y - 160) * .78); m = np.clip(1 - np.hypot(x - 300, y - 240) / 160, 0, 1); z = z - m * np.clip(1 - d / 26, 0, 1) ** 1.3 * np.maximum(z - 14, 0)
    return z + .10 * (noise(x / 4, y / 4, 83, 4) - .5)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 4500.); G = {}; rng = np.random.default_rng(12); hz = (120, 1500, '#8a93a0', .85)
    def g(k, *o): G.setdefault(k, []).extend(o); return o[0]
    def rockm(name, sets, tint, dark=.6, h=hz):
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); q = nor = None
            for i, (t, size) in enumerate(sets):
                m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; m.inputs['Rotation'].default_value = (.3 * i, .2 * i, .7 * i); l.new(c.outputs['Object'], m.inputs[0]); o = {}
                for k in ('diff', 'disp'): x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{t}/{k}.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .35; l.new(m.outputs[0], x.inputs[0]); o[k] = x
                o['disp'].image.colorspace_settings.name = 'Non-Color'; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = size * .05; l.new(o['disp'].outputs[0], b.inputs['Height'])
                if nor: l.new(nor.outputs[0], b.inputs['Normal'])
                nor = b
                if q is None: q = o['diff'].outputs[0]
                else: a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'OVERLAY'; a.inputs[0].default_value = .7; l.new(q, a.inputs[6]); l.new(o['diff'].outputs[0], a.inputs[7]); q = a.outputs[2]
            v = n.new('ShaderNodeTexNoise'); v.inputs['Scale'].default_value = .05; v.inputs['Detail'].default_value = 8; l.new(c.outputs['Object'], v.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[0].color = (dark, dark * .93, dark * .87, 1); r.color_ramp.elements[1].position = .68; r.color_ramp.elements[1].color = lin(tint); l.new(v.outputs['Fac'], r.inputs[0]); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; l.new(q, a.inputs[6]); l.new(r.outputs[0], a.inputs[7]); l.new(a.outputs[2], p.inputs['Base Color']); l.new(nor.outputs[0], p.inputs['Normal'])
        return K.mat(name, '#8a6b52', .95, tex=f, haze=h, Specular_IOR_Level=.12)
    hill = rockm('hill', [('rock_face_03', 34.), ('rock_boulder_dry', 5.)], '#f3d9bd'); dirt = rockm('dirt', [('sandy_gravel', 3.), ('sand_03', 11.)], '#ffe4c2', .8); stone = rockm('stone', [('rock_boulder_dry', 2.2)], '#ecd2b4', .75); clay = tile(K, 'clay', 'plastered_wall_04', 3.2, '#cfa67c', bump=1.5, sat=.85); mats = [hill, dirt, stone]
    u = np.linspace(-1, 1, 1500); a = 1300 * np.sinh(4.2 * u) / math.sinh(4.2); X, Y = np.meshgrid(a, a); Z = ground(X, Y); t = K.grid('land', X, Y, Z, dirt)
    def on(x, y):  # the height of the land as it is drawn, so that stones lie on it
        i, j = np.clip(np.searchsorted(a, x) - 1, 0, 1498), np.clip(np.searchsorted(a, y) - 1, 0, 1498); u_, v_ = (x - a[i]) / (a[i + 1] - a[i]), (y - a[j]) / (a[j + 1] - a[j]); return (Z[j, i] * (1 - u_) + Z[j, i + 1] * u_) * (1 - v_) + (Z[j + 1, i] * (1 - u_) + Z[j + 1, i + 1] * u_) * v_; t.data.materials.append(hill); me = t.data; idx = ((Z[:-1, :-1] + Z[1:, 1:]) / 2 > 1.4).astype(np.int32).reshape(-1); me.polygons.foreach_set('material_index', idx); me.update()
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06', 'rock_09')) if m]
    n = 5200; x, y = rng.normal(0, 210, n), rng.normal(0, 210, n); x[:900], y[:900] = 74 + rng.normal(0, 13, 900), -62 + rng.normal(0, 13, 900); z = on(x, y)
    for i in range(n):
        if z[i] < .8 and rng.random() < .8 or np.hypot(x[i] - 10, y[i] + 10) > 112 or (i >= 900 and z[i] > 3): continue  # further off the haze would not reach them
        m = RK[i % len(RK)]; s = .35 * (5 / .35) ** (rng.random() ** 2.4) * (.45 if i < 900 else 1) / max(m['size']); o = K.add('b', m, loc=(x[i], y[i], z[i] - s * m['size'][2] * .25), rot=(rng.uniform(-.4, .4), rng.uniform(-.4, .4), rng.uniform(0, 6.3))); o.scale = (s, s * rng.uniform(.8, 1.2), s * rng.uniform(.8, 1.3))
    for i in range(1500): r = 6.5 + 60 * rng.random() ** 1.6; q = rng.uniform(0, 6.3); px, py = r * math.cos(q), r * math.sin(q); m = RK[i % len(RK)]; s = rng.uniform(.04, .16) / max(m['size']); o = K.add('p', m, loc=(px, py, float(on(px, py)) - .01), rot=(rng.uniform(-.3, .3), rng.uniform(-.3, .3), rng.uniform(0, 6))); o.scale = (s,) * 3
    # the house: rough stones laid in rows, each its own; low, open to the sky
    import bmesh; BV = []
    for i in range(14):
        b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=9, use_grid_fill=True); me = K.D.meshes.new('st'); b.to_mesh(me); b.free(); v = np.array([q.co[:] for q in me.vertices]) * 2; e = np.linalg.norm(np.abs(v) ** 16, axis=1, ord=1) ** (1 / 16); v = v / e[:, None]; k = noise(v[:, 0] * 1.1 + v[:, 2] * .8 + i * 3, v[:, 1] * 1.1 - v[:, 2] * .6 + 9, 90 + i, 5, .55); v = v * (.95 + .13 * (k - .35))[:, None] / 2; me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); me.update(); me.shade_smooth(); me.materials.append(stone); BV.append(me)
    WX, WY, HH = 5.9, 5.2, 4.6; corner = []
    def course(p, q, inward):  # one wall, from p to q
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); d = (q - p) / L; an = math.atan2(d[1], d[0]); z = -.1; row = 0
        while z < HH:
            h = rng.uniform(.36, .5); s = -.3 * (row % 2)
            while s < L:
                w = rng.uniform(.55, 1.15); w = min(w, L - s + .25); c = p + d * (s + w / 2) + np.array(inward) * rng.uniform(.28, .34); o = K.add('st', BV[int(rng.integers(14))], loc=(*c, z + h / 2), rot=(rng.normal(0, .012), rng.normal(0, .012), an + rng.normal(0, .012) + (math.pi if rng.random() < .5 else 0))); o.scale = (w * 1.02, .72, h * 1.04); g('house', o)
                if np.hypot(*(c - np.array(E1))) < 1.7: corner.append((o, z + h / 2, float(np.hypot(*(c - np.array(E1))))))
                s += w
            z += h * .97; row += 1
    course((-WX, -WY), (WX, -WY), (0, 1)); course((WX, -WY), (WX, WY), (-1, 0)); course((WX, WY), (-WX, WY), (0, -1)); course((-WX, WY), (-WX, -WY), (1, 0)); inner = K.box('core', (WX * 2 - 1.1, WY * 2 - 1.1, HH - .35), stone, .1, loc=(0, 0, HH / 2 - .3))
    G['gone'] = [o for o, z, r in corner if .9 < z < 1.75 and r < .85]; G['fallen'] = [o for o, z, r in corner if z > 1.1 and r < 1.5 + .25 * (z - 2)]
    black = K.mat('black', '#17120f', .22, bump=(9, .4, .02)); bs = BV[3].copy(); bs.materials.clear(); bs.materials.append(black)
    # sand blown against the wall; fallen stones after the flood
    xx, yy = np.meshgrid(np.linspace(-14, 14, 260), np.linspace(-13, -4.4, 110)); zz = 1.25 * np.exp(-((yy + 5.2) / 1.7) ** 2) * (.35 + noise(xx / 4, yy / 4, 95, 3)) * np.exp(-(xx / 8.5) ** 4) - .06; g('drift', K.grid('drift', xx, yy, zz, dirt))
    for i in range(34): px, py = -6.6 + rng.normal(0, 1.2) - .5 * rng.random(), -6.0 + rng.normal(0, 1.1); w = rng.uniform(.4, .85); o = g('fallenstones', K.add('f', BV[i % 14], loc=(px, py, .12 + rng.uniform(0, .22) * (np.hypot(px + 6, py + 5.3) < 1)), rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), rng.uniform(0, 6)))); o.scale = (w, w * .7, w * .5)
    wet = K.mat('wet', '#3a2f26', .05, Specular_IOR_Level=.6); g('fallenstones', K.lathe('pool', [(0, .012), (2.6, .012)], wet, 64, loc=(-9.4, -8.2, .0)), K.lathe('pool', [(0, .012), (1.4, .012)], wet, 64, loc=(-6.9, -9.9, .0)))
    # the idols: rough stones stood on end
    for i in range(15): q = i / 15 * 6.283 + .2; r = 13.5 + rng.uniform(-1, 1); h = rng.uniform(1.3, 2.7); o = g('idols', K.add('idol', BV[i % 14], loc=(r * 1.05 * math.cos(q), r * math.sin(q), h * .46), rot=(rng.normal(0, .06), rng.normal(0, .06), rng.uniform(0, 6)))); o.scale = (h * .36, h * .27, h)
    # small things by the wall
    fl = K.box('fl', (30, 30, .2), None, 0, loc=(-5, -9, -.09)); fl.hide_render = True; red = tile(K, 'red', 'rough_linen', .4, '#a5432e', rough=.95); linen = tile(K, 'linen', 'rough_linen', .4, '#e2d2b2', rough=.95); wood = tile(K, 'wood', 'wood_table_worn', .8, '#8a6242'); leather = K.mat('leather', '#7a4b2b', .6, bump=(40, .4, .004)); steel = K.mat('steel', '#b9bcc0', .28, 1)
    g('staff', K.lathe('staff', [(0, 0), (.02, .01), (.016, .8), (.02, 1.6), (.026, 1.66), (0, 1.69)], wood, 20, loc=(-2.62, -6.0, 0), rot=(-.36, .04, 0)))
    xx, yy = np.meshgrid(np.linspace(-1.5, 1.5, 200), np.linspace(-.85, .85, 120)); 
    def weave(n, l, p):
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); m = n.new('ShaderNodeMath'); m.operation = 'PINGPONG'; m.inputs[1].default_value = .25; l.new(s.outputs['X'], m.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = lin('#8f3324'); e[1].position = .10; e[1].color = lin('#d9b26a'); e.new(.125).color = lin('#23404e'); e.new(.18).color = lin('#8f3324'); r.color_ramp.elements.new(.225).color = lin('#e6d3ab'); l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 160; l.new(c.outputs['Object'], w.inputs['Vector']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = .004; l.new(w.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    g('carpet', K.grid('carpet', xx, yy, .03 + .02 * noise(xx * 2, yy * 2, 7, 3) + .02 * np.exp(-((xx - 1.4) / .08) ** 2), K.mat('weave', '#8f3324', .95, tex=weave), loc=(.7, -6.6, 0), rot=(0, 0, .06)))
    def cushion(k, x, y, s, m): o = g(k, K.add('cu', BV[5].copy(), loc=(x, y, .05 + .11 * s), rot=(0, 0, .15))); o.data.materials.clear(); o.data.materials.append(m); o.scale = (.62 * s, .46 * s, .2 * s)
    cushion('carpet', .95, -6.35, 1.15, linen); cushion('carpet', .22, -6.4, .62, red)
    for i in range(5): e = K.empty('sword', (-7.05 + .23 * i, -5.62 - .30 * (4 - i) * 0 - .02 * i, 0)); e.rotation_euler = (-.24 + .02 * i, .05 * (i - 2), .2 * i); g('swords', e, K.box('blade', (.045, .009, .82), steel, .003, loc=(0, 0, .45), par=e), K.box('guard', (.05, .03, .02), leather, .008, loc=(0, 0, .87), par=e), K.lathe('grip', [(0, .88), (.014, .88), (.017, .95), (.014, 1.0), (.026, 1.02), (.02, 1.05), (0, 1.055)], leather, 20, par=e))
    pad = K.add('bs', bs, loc=(-8.95, -8.85, .13), rot=(.2, .1, .4)); pad.scale = (.36, .30, .26); g('cloth', pad, drape(K, 'stonecloth', (1.7, 1.7), (-8.95, -8.85, .04), [fl], linen, .3, 90, 8)); s2 = K.add('bs', bs, loc=(-8.4, -8.35, .90), rot=(.2, .1, .4)); s2.scale = (.36, .30, .26); g('lifted', s2)
    n = 460; q = np.linspace(-1, 1, n); xx, yy = np.meshgrid(q * 1.5, q); rr = np.hypot(xx, yy); ax, ay = np.abs(xx) / 1.5, np.abs(yy); an = np.arctan2(yy, xx); pull = np.exp(-((np.abs(np.sin(2 * (an + 0))) - .96) / .22) ** 2)  # stretched by its four corners, which leave the picture; the hands are left out
    lx = xx * (1 - .40 * (1 - ay ** 2)); ly = yy * (1 - .46 * (1 - ax ** 2)); zz = .86 + .30 * (ax * ay) ** 1.2 + .10 * np.clip(rr - .18, 0, 1) ** 1.3 + (.017 * np.sin(an * 38 + 11 * noise(xx * 1.6, yy * 1.6, 5, 3)) * pull * (.25 + 1.2 * noise(xx * 2.2 + 9, yy * 2.2, 6, 3)) + .010 * np.sin(rr * 9 + an * 3)) * np.clip((rr - .22) / .5, 0, 1) - .05 * np.exp(-(rr / .26) ** 4)
    ca, sa = math.cos(-.72), math.sin(-.72); g('lifted', K.grid('lift', lx * ca - ly * sa - 8.4, lx * sa + ly * ca - 8.35, zz, linen))
    # the clay town: flat roofs, small windows, doors; lamps in the evening
    dark = K.mat('dark', '#120d0a', 1, Specular_IOR_Level=0); door = tile(K, 'door', 'wood_table_worn', 1.2, '#6d4a31'); lampm = K.mat('lampm', '#ffab4d', 1, emit=14); clays = [clay, tile(K, 'clay2', 'plastered_wall_04', 3.7, '#b98f68', bump=1.6, sat=.85), tile(K, 'clay3', 'plastered_wall_04', 3., '#d8b78f', bump=1.3)]; put = []
    for i in range(1500):
        q = rng.uniform(0, 6.283); r = 27 + 66 * rng.random() ** .8; x, y = r * math.cos(q) * 1.05, r * math.sin(q) * 1.1
        if np.hypot(x - 74, y + 62) < 24 or abs(x - 3) < 3.6 and y < 0 or float(ground(np.array([x]), np.array([y]))[0]) > 6: continue
        w, d = rng.uniform(4.5, 8.5), rng.uniform(4.5, 7.5)
        if any(abs(x - a) < (w + c) / 2 + .7 and abs(y - b) < (d + e) / 2 + .7 for a, b, c, e in put): continue
        put.append((x, y, w, d)); h = rng.choice([2.9, 3.2, 3.5, 5.6], p=[.35, .3, .25, .1]); z = float(ground(np.array([x]), np.array([y]))[0]) - .3; an = math.atan2(-y, -x) + math.pi / 2; an = round(an / (math.pi / 2)) * math.pi / 2 + rng.normal(0, .07); m = clays[int(rng.integers(3))]; e = K.empty('h', (x, y, z)); e.rotation_euler = (0, 0, an); P = [e, K.box('b', (w, d, h), m, .12, loc=(0, 0, h / 2), par=e)]
        for sx, sy, bx, by in ((0, 1, w, .3), (0, -1, w, .3), (1, 0, .3, d), (-1, 0, .3, d)): P.append(K.box('par', (bx, by, .55), m, .1, loc=(sx * (w / 2 - .15), sy * (d / 2 - .15), h + .2), par=e))
        P.append(K.box('dr', (.95, .1, 1.9), door, .02, loc=(rng.uniform(-w / 4, w / 4), d / 2 + .0, 1.2), par=e)); lit = rng.random() < .5
        for s in (-1, 1):
            wx = s * w * .36; P.append(K.box('win', (.42, .08, .55), dark, 0, loc=(wx, d / 2 + .01, h - 1.05), par=e))
            if lit and s > 0: L = K.box('glow', (.36, .03, .48), lampm, 0, loc=(wx, d / 2 + .055, h - 1.05), par=e); g('lamps', L)
        for sy, sx in ((-1, 0), (0, 1), (0, -1)):  # small windows on the other walls too
            for f in (-.27, .24):
                if rng.random() < .7: P.append(K.box('win', (.42, .08, .5) if sy else (.08, .42, .5), dark, 0, loc=(f * w if sy else sx * (w / 2 + .01), sy * (d / 2 + .01) if sy else f * d, h - rng.uniform(.95, 1.5)), par=e))
        for k in range(int(rng.integers(3, 7))): P.append(K.lathe('beam', [(0, 0), (.07, 0), (.07, .55), (0, .55)], door, 10, loc=(-w / 2 + .6 + k * w / 7, d / 2 - .1, h - .32), rot=(-math.pi / 2, 0, 0), par=e))
        g('town', *P)
    print('houses', len(put))
    xx, yy = np.meshgrid(np.linspace(46, 102, 420), np.linspace(-90, -34, 420)); far = np.clip((25 - np.hypot(xx - 74, yy + 62)) / 7, 0, 1); K.grid('safa', xx, yy, ground(xx, yy) - .5 + far * (.55 + 1.5 * noise(xx / 5, yy / 5, 87, 6, .5, ridge=True) ** 1.5 + .35 * noise(xx / 1.1, yy / 1.1, 88, 5)), rockm('safarock', [('rock_face_03', 7.), ('rock_boulder_dry', 1.6)], '#f0d6ba'))  # the hill is bare rock
    for sx in (-1, 1): g('gate', K.box('post', (3.6, .8, 3.3), clay, .12, loc=(3 + sx * 3.3, -33, 1.6)))
    g('gate', K.box('lintel', (4.2, .8, .7), clay, .1, loc=(3, -33, 3.3)))
    for i in range(6): px, py = -20 + i * 9 + rng.normal(0, 3), 128 + 4 * (i % 3) + rng.normal(0, 4); pz = float(ground(np.array([px]), np.array([py]))[0]); g('gorge', K.point((px, py, pz + 1.0), 160, '#ffab57', .08), K.lathe('l', [(0, 0), (.09, .1), (0, .3)], lampm, 12, loc=(px, py, pz + .75)))
    dm = K.mat('dust', '#e9d8b8', 1, emit=.18)
    for i in range(260): g('dust', K.lathe('d', [(0, -.006), (.006, 0), (0, .006)], dm, 6, loc=(rng.uniform(4, 24), rng.uniform(-30, -6), rng.uniform(.1, 3))))
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split()
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            if k in ('gone', 'fallen'): continue
            v = k in on or k == 'house' or (k == 'fallenstones' and 'broken' in on) or (k == 'swords' and 'swords' in on)
            for o in obs: o.hide_render = not v
        for o in S['G']['fallen'] if 'broken' in on else S['G']['gone'] if 'gap' in on else []: o.hide_render = True
        S['H'].set(s['sky'], **s['k']); haze(S['K'], S['mats'], *s['hz'])
    rise = .55 * (u * u * (3 - 2 * u) - 1) if 'lifted' in on else 0.  # the cloth goes up, and we go up with it: the ground sinks away
    for o in S['G']['lifted']: o.location.z = S.setdefault('z0', {}).setdefault(o.name, o.location.z) + rise
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]; p = q[0]; p[2] = max(p[2], max(float(ground(np.array([a[0][0]]), np.array([a[0][1]]))[0]) for a in (s['a'], s['b'])) + 1.5) if 'gorge' not in on and p[2] > 1.3 else p[2]; p[2] += rise; q[1][2] += rise; S['K'].look(S['cam'], tuple(p), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
