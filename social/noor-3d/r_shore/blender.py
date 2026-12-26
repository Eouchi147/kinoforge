"""The Road, by the sea: the shore at dusk, two small wooden boats at night, the green coast of Africa, the wide white shore of the ride, the marks of hooves. No person, no shadow of one; metres. The sea lies at y > 0, the land at y < 0. The water moves, so these shots have closer key pictures (STEP)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 5}; EACH = 10.; STEP = {0: 3, 1: 3, 2: 3, 3: 3, 4: 4, 5: 4, 8: 4, 9: 4, 10: 3, 11: 3}
def V(on, sky, a, b, lens=(30, 32), hz=(80, 2200, '#5b7596', .9), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
MW = (5.229, 5.985, 3.294); WHITE = (60, 1500, '#e6d3b6', .92)
SHOTS = [
 V('sand', 'dusk', ((-7, -11, 2.2), (6, 40, 1.0)), ((-3, -7, 1.9), (7, 40, 1.2)), (28, 31), toward=(.45, 1), sun=3, height=.09, moon=.8, moonto=(-.6, -.5, -.5)),
 V('sand boats lamp', 'night', ((-6.2, -4.6, 1.7), (1.0, 6.2, .75)), ((-3.6, -3.4, 1.45), (1.4, 6.2, .75)), (32, 36), (80, 2200, '#1b3552', .92), moon=5.2, moonto=(.62, .60, -.50), milky=MW),
 V('sand drag', 'night', ((.4, -7.6, 1.5), (1.4, 4, .1)), ((.4, -9.4, 2.6), (1.4, 26, 1.8)), (30, 27), (80, 2200, '#1b3552', .92), moon=5.2, moonto=(.62, .60, -.50), milky=MW),
 V('green', 'dawn', ((-60, 320, 24), (60, -90, 22)), ((-10, 300, 26), (90, -90, 24)), (30, 32), (150, 2400, '#c9c3b4', .8), toward=(.9, .25), sun=5, height=.36, sunc='#ffd7a4'),
 V('sand', 'night', ((-26, -16, 5.0), (60, 6, 1.0)), ((-8, -15, 4.2), (76, 6, 1.4)), (28, 30), (60, 1500, '#33516f', .92), moon=5.5, moonto=(-.7, .45, -.45), milky=MW),
 V('sand', 'gold', ((-9, -8, 1.9), (170, -7, 3.0)), ((-5, -8, 2.0), (170, -7, 3.2)), (52, 64), (40, 420, '#ecd3ae', .94), toward=(1, .22), sun=5, height=.16),
 V('hoof', 'gold', ((-3.0, -11.4, 1.15), (.1, -9.0, .0)), ((-1.7, -11.2, .85), (.15, -9.0, -.05)), (34, 40), WHITE, toward=(1, .25), sun=6, height=.26),
 V('hoof spear', 'gold', ((1.2, -11.5, 1.05), (2.6, -9.3, .05)), ((3.6, -11.4, .95), (2.7, -9.3, .05)), (36, 40), WHITE, toward=(1, .4), sun=5, height=.2),
 V('sand', 'gold', ((0, -9, 2.0), (120, 2, 2.0)), ((-3, -10, 5.5), (110, 6, 5.5)), (32, 28), (60, 1300, '#e9c79d', .92), toward=(1, .30), sun=5.5, height=.14, sunc='#ffa65a'),
 # for The Wells of Badr: down to the sea; the light over the water; the shore left behind
 V('sand', 'gold', ((-14, -24, 3.2), (16, 40, 1.0)), ((-9, -15, 2.4), (14, 40, 1.2)), (30, 32), (80, 1600, '#e9c79d', .88), toward=(.35, 1), sun=5, height=.2, sunc='#ffb870'),
 V('sand', 'dusk', ((-2, -5, 1.8), (9, 40, 2.0)), ((-1.4, -3.6, 2.0), (11, 40, 9.5)), (32, 28), toward=(.35, 1), sun=3, height=.07, moon=.8, moonto=(-.6, -.5, -.5)),
 # for When time runs faster: the same shore after the sun is gone, no path of light on the water
 V('sand', 'dusk', ((-7, -11, 2.2), (6, 40, 1.0)), ((-3, -7, 1.9), (7, 40, 1.2)), (28, 31), toward=(.45, 1), sun=0, height=.02, moon=1.6, moonto=(-.6, -.5, -.5))]
DURATION = EACH * len(SHOTS)
def lod(n, far, k): u = np.linspace(-1, 1, n); return far * np.sinh(k * u) / math.sinh(k)
def shore(x, y):  # the beach: under water at y > 0, a wet step, soft sand, low hills far behind
    return np.where(y > 0, -.055 * y, -.050 * y * np.exp(-np.abs(y) / 60) + .0) + .16 * (noise(x / 9, y / 9, 11, 4) - .5) * np.clip(-y / 5, 0, 1) + .03 * (noise(x / 1.3, y / 1.3, 12, 4) - .5) * np.clip(-y / 2, .05, 1) + 1.6 * noise(x / 40 + 3, y / 40, 13, 4) * np.clip((-y - 14) / 50, 0, 1) + 150 * np.clip((-y - 260) / 1400, 0, 1) ** 1.2 * noise(x / 620 + 2, y / 620, 14, 7, ridge=True)
WV = [(math.cos(a), math.sin(a), 2 * math.pi / L, amp, math.sqrt(9.81 * 2 * math.pi / L), ph) for a, L, amp, ph in ((-1.35, 26, .10, .3), (-1.75, 15, .055, 1.9), (-1.2, 8.7, .032, 4.1), (-2.0, 5.1, .018, .8), (-1.5, 3.1, .011, 2.7), (-.8, 1.9, .006, 5.0), (-2.4, 1.3, .004, 3.3))]
def sea(X, Y, t):
    dep = np.clip(Y / 14, .10, 1); far = 1 / (1 + (np.hypot(X, Y) / 420) ** 2); z = 0
    for c, s, k, a, w, p in WV: z = z + a * np.sin(k * (c * X + s * Y) - w * t * .8 + p) * (far if k > .5 else 1)
    return z * dep + .035 * np.sin(.55 * t + .18 * X) * np.exp(-(Y / 5) ** 2) + .02
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 9000.); G = {}; rng = np.random.default_rng(8); hz = (80, 2200, '#5b7596', .9)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    def sandy(name, tex, size, tint, wet=False):
        def f(n, l, p):
            c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; l.new(c.outputs['Object'], m.inputs[0]); x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(f'{AS}/{tex}/diff.jpg', check_existing=True); x.projection = 'BOX'; x.projection_blend = .3; l.new(m.outputs[0], x.inputs[0]); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); l.new(x.outputs[0], a.inputs[6]); out = a.outputs[2]
            if wet:  # dark and shining where the water has just been
                s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = .35; w.inputs['Detail'].default_value = 5; l.new(c.outputs['Object'], w.inputs['Vector']); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = 3.; q.inputs[2].default_value = -1.5; l.new(w.outputs['Fac'], q.inputs[0]); z = n.new('ShaderNodeMath'); z.operation = 'ADD'; l.new(s.outputs['Y'], z.inputs[0]); l.new(q.outputs[0], z.inputs[1]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -3.6; r.inputs['From Max'].default_value = -1.2; l.new(z.outputs[0], r.inputs[0]); d = n.new('ShaderNodeMix'); d.data_type = 'RGBA'; d.blend_type = 'MULTIPLY'; d.inputs[7].default_value = (.36, .33, .31, 1); l.new(r.outputs[0], d.inputs[0]); l.new(out, d.inputs[6]); out = d.outputs[2]; o = n.new('ShaderNodeMapRange'); o.inputs['To Min'].default_value = .95; o.inputs['To Max'].default_value = .16; l.new(r.outputs[0], o.inputs[0]); l.new(o.outputs[0], p.inputs['Roughness'])
            l.new(out, p.inputs['Base Color']); h = n.new('ShaderNodeTexImage'); h.image = K.D.images.load(f'{AS}/{tex}/disp.jpg', check_existing=True); h.image.colorspace_settings.name = 'Non-Color'; h.projection = 'BOX'; l.new(m.outputs[0], h.inputs[0]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = size * .012; l.new(h.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
        return K.mat(name, '#d9c3a0', .95, tex=f, haze=hz, Specular_IOR_Level=.3)
    sand = sandy('sand', 'coast_sand_05', 2.4, '#f4e2c6', True); soft = sandy('soft', 'sand_03', 2.0, '#f6dfbd'); green = sandy('green', 'rocky_terrain_02', 34., '#7f9a52'); mats = [sand, soft, green]
    u = lod(1300, 5200, 5.4); X, Y = np.meshgrid(u, u - 0); g('_shore', K.grid('beach', X, Y, shore(X, Y), sand))
    # the sea, rebuilt for each picture
    def wat(n, l, p):
        c = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 3.2; w.inputs['Detail'].default_value = 6; w.noise_dimensions = '4D'; w.name = 'RIP'; l.new(c.outputs['Object'], w.inputs['Vector']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .42; b.inputs['Distance'].default_value = .035; l.new(w.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    wm = K.mat('water', '#0b2a36', .06, tex=wat, haze=hz, Specular_IOR_Level=.6); mats.append(wm); us = lod(900, 6500, 6.2); ys = np.concatenate([-np.linspace(3.5, 0, 24)[:-1], 6500 * np.sinh(6.6 * np.linspace(0, 1, 640)) / math.sinh(6.6)]); SX, SY = np.meshgrid(us, ys); water = K.grid('sea', SX, SY, sea(SX, SY, 0), wm); g('_sea', water)
    def lace(n, l, p):  # broken lace of bubbles, thin at its edges, never a painted stripe
        c = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 2.2; a.inputs['Detail'].default_value = 7; a.inputs['Roughness'].default_value = .66; v = n.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 5.5; mv = n.new('ShaderNodeMix'); mv.data_type = 'VECTOR'; mv.inputs[0].default_value = .22; l.new(c.outputs['Object'], a.inputs['Vector']); l.new(c.outputs['Object'], mv.inputs[4]); l.new(a.outputs['Color'], mv.inputs[5]); l.new(mv.outputs[1], v.inputs['Vector']); e = n.new('ShaderNodeMapRange'); e.inputs['From Min'].default_value = .16; e.inputs['From Max'].default_value = .02; l.new(v.outputs['Distance'], e.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = .46; q.inputs['From Max'].default_value = .66; l.new(a.outputs['Fac'], q.inputs[0]); m = n.new('ShaderNodeMath'); m.operation = 'MAXIMUM'; e2 = n.new('ShaderNodeMath'); e2.operation = 'MULTIPLY'; e2.inputs[1].default_value = .55; l.new(e.outputs[0], e2.inputs[0]); l.new(e2.outputs[0], m.inputs[0]); l.new(q.outputs[0], m.inputs[1]); at = n.new('ShaderNodeAttribute'); at.attribute_name = 'edge'; o = n.new('ShaderNodeMath'); o.operation = 'MULTIPLY'; l.new(m.outputs[0], o.inputs[0]); l.new(at.outputs['Fac'], o.inputs[1]); l.new(o.outputs[0], p.inputs['Alpha'])
    foam = K.mat('foam', '#cfd3cf', .8, tex=lace)
    fx = np.linspace(-60, 90, 1600); rows = []
    for j, (y0, wd) in enumerate(((-1.6, .62), (1.9, .95), (6.4, .7))): yy = y0 + 1.5 * (noise(fx / 9 + 5 * j, fx * 0 + j, 21 + j, 5) - .5) * 2; w = wd * np.clip(noise(fx / 3.1 + 9 * j, fx * 0 + 2 + j, 31 + j, 5) * 2 - .55, 0, 1); q = np.linspace(-1, 1, 7)[:, None]; rows.append((np.repeat(fx[None], 7, 0), yy[None] + q * w[None], (1 - q ** 2) * .035 * np.clip(w / wd, 0, 1)[None] + .015)); 
    FM = [K.grid('foam', a, b, np.maximum(shore(a, b), sea(a, b, 0)) + c - .012, foam) for a, b, c in rows]; g('_foam', *FM)
    for o in FM: q = np.repeat(np.linspace(-1, 1, 7)[:, None], len(fx), 1); a = o.data.attributes.new('edge', 'FLOAT', 'POINT'); a.data.foreach_set('value', (.92 * (1 - np.abs(q) ** 1.6)).reshape(-1).astype(np.float32))
    # two boats of planks, clinker built, one lamp
    plank = tile(K, 'plank', 'wood_table_worn', 1.3, '#7a5638', bump=1.8); dk = tile(K, 'dk', 'wood_table_worn', .9, '#4c3524', bump=1.8); linen = tile(K, 'linen', 'rough_linen', .35, '#cdbb98', rough=.95); rope = tile(K, 'rope', 'rough_linen', .12, '#b99a6c', rough=.98)
    def boat(x, y, a, s, seed):
        e = K.empty('boat', (x, y, 0)); e.rotation_euler = (.03, 0, a); e.scale = (s,) * 3; P = [e]; t = np.linspace(-1, 1, 120)
        half = lambda q, h: (1 - np.abs(q) ** 2.6) ** .75 * (.35 + .65 * h ** .55) * .92; top = lambda q: .72 + .55 * np.abs(q) ** 2.4; keel = lambda q: -.10 + .30 * np.abs(q) ** 4
        for sd in (-1, 1):
            for i in range(8):
                h0, h1 = i / 8, (i + 1.18) / 8; hh = np.linspace(h0, min(h1, 1.0), 4)[:, None]; T_ = np.repeat(t[None], 4, 0); yy = sd * (half(T_, hh) + .012 * (i % 2) * 0 + .018 * (1 - (hh - h0) * 8 / 1.18)); zz = keel(T_) + (top(T_) - keel(T_)) * hh; o = K.grid('pl', T_ * 2.9, yy, zz, plank, par=e); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .028; m.offset = 0; P.append(o)
            r = np.linspace(-1, 1, 120); o = K.grid('rail', np.repeat((r * 2.92)[None], 2, 0), np.stack([sd * (half(r, 1.) - .03), sd * (half(r, 1.) + .05)]), np.stack([top(r) + .02] * 2), dk, par=e); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .05; P.append(o)
        for q in (-1, 1): P.append(K.box('stem', (.10, .09, 1.35), dk, .02, loc=(q * 2.93, 0, .72), rot=(0, q * .16, 0), par=e))
        for q in (-.55, -.1, .38): w = float(half(np.array([q]), .72)[0]); P.append(K.box('seat', (.24, 2 * w - .03, .04), plank, .008, loc=(q * 2.9, 0, .50), par=e))
        for q in (-.7, -.33, .14, .6): w = float(half(np.array([q]), .5)[0]); P.append(K.box('rib', (.05, 2 * w - .06, .05), dk, .01, loc=(q * 2.9, 0, .10), par=e))
        P += [K.lathe('mast', [(0, 0), (.052, 0), (.038, 3.6), (0, 3.62)], dk, 20, loc=(.3, 0, .05), par=e), K.lathe('furl', [(0, -1.7), (.04, -1.66), (.085, -.8), (.095, 0), (.08, .8), (.035, 1.66), (0, 1.7)], linen, 40, loc=(.36, 0, 1.55), rot=(0, 1.38, .0), par=e), K.box('bag', (.55, .42, .34), linen, .12, loc=(-1.35, .1, .42), rot=(0, 0, .3), par=e), K.box('bag', (.42, .36, .28), rope, .11, loc=(1.25, -.12, .40), rot=(0, 0, -.4), par=e)]
        for q in (-.2, .1): P.append(K.lathe('oar', [(0, 0), (.02, 0), (.02, 2.0), (.06, 2.15), (.06, 2.6), (0, 2.65)], plank, 16, loc=(-1.2, .25 + q, .62), rot=(0, 1.50, .02), par=e)); P[-1].scale = (1, .5, 1)
        g('boats', *P); return e
    b1, b2 = boat(-.4, 3.6, .55, 1.15, 1), boat(4.6, 7.4, .30, 1.15, 2); lg = K.mat('lampg', '#ffb35c', 1, emit=22); g('boats', K.lathe('lamp', [(0, 0), (.04, .02), (.055, .08), (.04, .14), (0, .16)], lg, 24, loc=(-1.05, -.05, .72), par=b1)); lp = K.point((-1.05, -.05, .95), 16, '#ffab57', .05, par=b1); g('boats', lp)
    # where the boats were pushed into the water
    def track(name, x0, slope):
        px, py = np.meshgrid(np.arange(-3.0, 4.6, .02), np.arange(-7.5, .8, .02)); z = shore(px, py) + .012; b = z.copy(); w = np.clip(np.minimum(np.minimum(px + 3.0, 4.6 - px), np.minimum(py + 7.5, .8 - py)) / .8, 0, 1)
        for x, sl in ((x0, slope), (x0 + 2.6, slope * .7)):
            d = px - (x + sl * (py + 4)) - .10 * (noise(py / 1.4 + x, px * 0, 45, 3) - .5); fade = np.clip((py + 6.6) / 1.2, 0, 1); z = z + fade * (-.075 * np.exp(-(d / .13) ** 4) + .05 * (np.exp(-((d - .24) / .09) ** 2) + np.exp(-((d + .24) / .09) ** 2)) * (.6 + .8 * noise(px * 5, py * 5, 46, 3)))
        for i in range(70):  # many feet, going in
            a = rng.uniform(-1.9, 3.8), rng.uniform(-6.8, -.2); m = np.hypot(px - a[0], (py - a[1]) * .55) < .3; q = np.hypot((px[m] - a[0]) / .055, (py[m] - a[1]) / .13); z[m] += -.022 / (1 + np.exp((q - 1) * 6)) + .008 * np.exp(-((q - 1.35) / .25) ** 2)
        return K.grid(name, px, py, b + (z - b) * w - .02 * (1 - w), sand)
    g('drag', track('drag', .1, .12))
    # the green coast: hills with trees on them, seen from the sea
    ug = lod(1100, 2600, 3.2); GX, GY = np.meshgrid(ug, -20 - (ug + 2600) / 5200 * 2400); hh = lambda x, y: np.clip((-y - 18) / 40, 0, 1) * (4 + 34 * noise(x / 150 + 1, y / 150, 51, 6) + 120 * np.clip((-y - 160) / 900, 0, 1) * noise(x / 420, y / 420, 52, 6)) - .8; g('green', K.grid('hills', GX, GY, hh(GX, GY), green)); tr = [m for m in (prop(K, 'shrub_03'), prop(K, 'wild_rooibos_bush')) if m]
    leaf = K.mat('leaf', '#4a6a2c', .8, haze=hz); mats.append(leaf); import bmesh; me = K.D.meshes.new('tree'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=4, radius=1); b.to_mesh(me); b.free(); v = np.array([q.co[:] for q in me.vertices]); q = noise(v[:, 0] * 3 + v[:, 2] * 2 + 9, v[:, 1] * 3 - v[:, 2] * 1.5 + 9, 70, 4, ridge=True); v = v * (.62 + .75 * q)[:, None]; me.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); me.update(); me.materials.append(leaf)
    n = 5200; tx, ty = rng.uniform(-420, 560, n), -24 - 420 * rng.random(n) ** 1.5; keep = noise(tx / 45, ty / 45, 61, 4) > .44; tx, ty = tx[keep], ty[keep]; tz = hh(tx, ty)
    for x, y, z in zip(tx, ty, tz): s = rng.uniform(1.6, 4.2); o = g('green', K.add('tr', me, loc=(x, y, z + s * .45), rot=(rng.uniform(-.2, .2), rng.uniform(-.2, .2), rng.uniform(0, 6)))); o.scale = (s, s, s * rng.uniform(.8, 1.25))
    # the marks of hooves: deep, the front ones sunk to the knee
    px, py = np.meshgrid(np.arange(-4.2, 6.2, .014), np.arange(-13.2, -5.6, .014)); base = shore(px, py) + .02; z = base + .010 * np.sin(px * 30 + 6 * noise(px, py, 71, 3)); P = []
    for i in range(9): x = -4.0 + i * .47; P.append((x, -9.0 + (.14 if i % 2 else -.14), .075, .05 + .006 * i))
    P += [(.18, -9.17, .13, .30), (.30, -8.82, .13, .33), (1.05, -9.12, .10, .14), (1.12, -8.86, .10, .12)] + [(1.7 + .5 * i, -9.0 + (.13 if i % 2 else -.13), .075, .05) for i in range(3)]
    for hx, hy, r, dep in P:
        m = np.hypot(px - hx, py - hy) < r * 5; dx, dy = (px[m] - hx) / r, (py[m] - hy) / r; e = np.hypot(dx * .9, dy) * (1 + .10 * np.sin(3 * np.arctan2(dy, dx) + hx * 9)); z[m] += -dep / (1 + np.exp((e - 1) * 7)) + min(dep * .42, .032) * np.exp(-((e - 1.55) / .42) ** 2) * (.5 + noise(px[m] * 14, py[m] * 14, 73, 3))
    w = np.clip(np.minimum(np.minimum(px + 4.2, 6.2 - px), np.minimum(py + 13.2, -5.6 - py)) / .9, 0, 1); g('hoof', K.grid('hoof', px, py, base + (z - base) * w - .03 * (1 - w), soft)); g('spear', K.lathe('spear', [(0, 0), (.013, .01), (.015, 1.0), (.013, 1.95), (0, 1.96)], plank, 20, loc=(1.75, -9.75, float(shore(np.array([2.6]), np.array([-9.5]))[0]) + .055), rot=(0, 1.5, .28)), K.lathe('tip', [(0, 0), (.016, 0), (.017, .05), (.034, .10), (.022, .24), (0, .36)], K.mat('iron', '#9a9ea3', .32, 1), 4, loc=(1.75 + 1.95 * math.cos(.28), -9.75 + 1.95 * math.sin(.28), float(shore(np.array([2.6]), np.array([-9.5]))[0]) + .19), rot=(0, 1.5, .28)))
    dm = K.mat('dust', '#fff0d4', 1, emit=.35)
    for i in range(130): a = rng.normal(0, 1, 3); g('hoof', K.lathe('d', [(0, -.0035), (.0035, 0), (0, .0035)], dm, 6, loc=(.4 + a[0] * .8, -9 + a[1] * .7, .75 + a[2] * .35)))
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, water=water, S=(SX, SY), FM=FM, rows=rows, b=(b1, b2), lp=lp)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; t = n * 37. + u * 11.
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = not (k in on or k in ('_shore', '_sea') and 'green' not in on or k == '_sea' or (k == '_foam' and 'green' not in on))
        S['H'].set(s['sky'], **s['k']); haze(K, S['mats'], *s['hz'])
    X, Y = S['S']; me = S['water'].data; v = np.stack([X, Y, sea(X, Y, t)], -1).reshape(-1).astype(np.float32); me.vertices.foreach_set('co', v); me.update(); K.D.materials['water'].node_tree.nodes['RIP'].inputs['W'].default_value = t * .32
    for o, (a, b, c) in zip(S['FM'], S['rows']): b2 = b - .5 * math.sin(.55 * t); o.data.vertices.foreach_set('co', np.stack([a, b2, np.maximum(shore(a, b2), sea(a, b2, t)) + c - .012], -1).reshape(-1).astype(np.float32)); o.data.update()
    for i, e in enumerate(S['b']): x, y = e.location[0], e.location[1]; e.location[2] = float(sea(np.array([x]), np.array([y]), t)[0]) + .04; e.rotation_euler[0] = .03 + .025 * math.sin(.9 * t + i); e.rotation_euler[1] = .018 * math.sin(.7 * t + 2 * i)
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e) for i in (0, 1)]; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
