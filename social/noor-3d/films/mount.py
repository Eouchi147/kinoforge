"""The mountain above Makkah for the long films: from its foot (its real measured shape, open elevation data), its rocky path, and the leaning rocks near the top with the valley and the town far below."""
import math, os, stage
import numpy as np
R = np.load(os.path.join(stage.N3, 'cave', 'relief.npz'))['near'].astype(float) / 10.
def relief(x, y):
    """metres above the plain; the top of the mountain stands at 0, 0; north is up"""
    from scipy.ndimage import map_coordinates; x, y = np.asarray(x, float), np.asarray(y, float); x, y = np.broadcast_arrays(x, y); return map_coordinates(R, [170 - y.ravel() / 8.9, 170 + x.ravel() / 8.9], order=3, mode='nearest').reshape(x.shape) - 345.
def foot(K, T, cast, at, rock, soil, flat=60.):
    """the valley floor in front of the mountain; at: where the eye is. gives the height of the ground"""
    from kit3d import noise; ax, ay = at; h0 = float(relief(ax, ay)); a = 2100 * np.sinh(6.2 * np.linspace(-1, 1, 1150)) / math.sinh(6.2); X, Y = np.meshgrid(ax + a, ay + a)
    def g(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); r = np.hypot(x - ax, y - ay); z = np.maximum(relief(x, y), -20); k = np.clip((r - flat) / 160, 0, 1); k = k * k * (3 - 2 * k); s = np.clip((z - h0 - 12) / 60, 0, 1) * k; s = s ** .7
        return h0 + (z - h0) * k + s * (26 * (noise(x / 95., y / 95., 5, 8, .56, ridge=True) - .4) + 13 * (noise(x / 38., y / 38., 8, 7, .60, ridge=True) - .4) + 5 * (noise(x / 13., y / 13., 6, 6, .58, ridge=True) - .4)) + .5 * T.nz(x * .05, y * .05, 3) + .10 * T.nz(x * .35, y * .35, 4)
    Z = g(X, Y); gy, gx = np.gradient(Z, axis=(0, 1)); st = np.clip(Z - h0 - 9, 0, 14) / 14; K.grid('plain', X, Y, Z, soil); K.grid('mountain', X, Y, Z + np.where(st > 0, .25, -3.), rock); return lambda x, y: float(g(x, y))
def steep(x, y):
    """the path up: rises away from us in broken steps, the way winds a little"""
    import town as T; from kit3d import noise
    x, y = np.asarray(x, float), np.asarray(y, float); w = np.abs(x - 1.2 * np.sin(y / 5)); k = np.clip(y / 9, .25, 1); s = np.clip(y, -400, 90) * .70 + k * (2.4 * noise(x * .13 + 2, y * .10 + 4, 5, 6, .55, ridge=True) - .8 + 1.1 * noise(x * .45, y * .33, 8, 6, .55, ridge=True)) * np.clip((w - .6) / 2.2, .12, 1) + .35 * T.nz(x * .38, y * .38, 6) * np.clip(w / 2.5, .2, 1) + np.clip(w - 2.2, 0, 14) * .42 * noise(x * .09 + 9, y * .08, 11, 5, .5, ridge=True); u = y / .62; f = u - np.floor(u); return s + np.clip(1 - w / 1.1, 0, 1) * (.31 * (np.floor(u) + np.clip((f - .72) / .28, 0, 1) - u) * .55) + .05 * T.nz(x * 1.3, y * 1.3, 2)
def slope(K, prop, rock, n=620, seed=2):
    import cast, town as T; g = np.random.default_rng(seed); a = np.concatenate([-np.geomspace(14, 240, 90)[::-1], np.linspace(-13.9, 13.9, 460), np.geomspace(14, 240, 90)]); b = np.concatenate([-np.geomspace(12.1, 400, 90)[::-1], np.linspace(-12, 34, 760), np.geomspace(34.2, 120, 130)]); X, Y = np.meshgrid(a, b); O = [K.grid('steep', X, Y, steep(X, Y), rock)]
    B = [m for m in (prop(K, q) for q in ('namaqualand_boulder_03', 'namaqualand_boulder_04', 'namaqualand_boulder_06', 'boulder_01', 'namaqualand_boulder_02')) if m]
    for i in range(n):
        x, y = g.normal() * 13, g.uniform(-9, 62); w = abs(x - 1.2 * math.sin(y / 5)); s = .22 * 15 ** (g.random() ** 2.2)
        if w < 1.25 + s * .55: s = min(s, .13)
        m = B[i % len(B)]; k = s / max(m['size']); m.materials.clear(); m.materials.append(rock); o = K.add('boulder', m, loc=(x, y, float(steep(x, y)) - s * .12), rot=(g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(0, 6.3))); o.scale = (k,) * 3; O.append(o)
    return O
def slab(K, mat, at, size, rot, seed, name='slab', n=260):
    """one great rock: a rounded block, split and weathered"""
    from kit3d import noise; a = np.linspace(0, 2 * math.pi, n * 2); b = np.linspace(-math.pi / 2, math.pi / 2, n); A, B = np.meshgrid(a, b); p = lambda v, e: np.sign(v) * np.abs(v) ** e; X, Y, Z = p(np.cos(B), .5) * p(np.cos(A), .55), p(np.cos(B), .5) * p(np.sin(A), .55), p(np.sin(B), .55); s = seed * 7.3
    U, V, W = X * size[0], Y * size[1], Z * size[2]; m = noise(U * .55 + s + W * .4, V * .55 - W * .5 + 3, seed, 6, .5, ridge=True); f = noise(U * 1.9 + W * 1.7 + s, V * 1.9 - W * 1.3, seed + 1, 7, .56, ridge=True); c = np.clip(1 - np.abs(noise(U * .5 + W * .8, V * .5 + s, seed + 2, 4) - .5) / .03, 0, 1); d = .34 * (m - .35) + .10 * (f - .4) - .10 * c; r = np.sqrt(X * X + Y * Y + Z * Z) + 1e-6
    o = K.grid(name, U + X / r * d * 1.3, V + Y / r * d * 1.3, W + Z / r * d, mat); o.location = at; o.rotation_euler = rot; return o
CORE = (-0.0370, 0.8601, -0.5088)  # where the heart of the Milky Way stands in the star map
TOWN = (-140., -960., -232.)  # where Makkah lies, seen from the leaning rocks
def crest(x, y):
    """the ground round the leaning rocks: a small terrace in front, the fall of the mountain, the valley"""
    import town as T; from kit3d import noise
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.maximum(-y - 3.6 + 1.2 * T.nz(x * .3, y * .1, 5), 0); fall = 1 - np.exp(-(d / 210.) ** 1.15); up = np.clip(y - 1.5, 0, 14) * .62; side = np.clip(np.abs(x) - 5, 0, 60); r = np.hypot(x, y); k = np.clip((r - 2.2) / 6, 0, 1)
    z = -232 * fall + up - side * .42 * np.exp(-d / 60) + k * (1.5 * (noise(x * .16 + 3, y * .16, 5, 7, .55, ridge=True) - .4) + 14 * (noise(x * .02, y * .02 + 5, 6, 7, .55, ridge=True) - .4) * np.clip((r - 20) / 80, 0, 1) * (1 - np.clip((d - 420) / 200, 0, 1)))
    ring = np.clip((np.hypot(x - TOWN[0], y - TOWN[1]) - 330) / 420, 0, 1) * np.clip((d - 500) / 200, 0, 1); return z + ring * ring * 150 * noise(x / 330. + 2, y / 330., 9, 8, .52, ridge=True) + .10 * T.nz(x * .6, y * .6, 4) * np.clip(1.4 - r / 60, 0, 1)
def top(K, prop, rock, seed=4):
    """rocks that lean on each other; between them a space just big enough for one person"""
    from kit3d import noise; g = np.random.default_rng(seed); a = 1500 * np.sinh(6.4 * np.linspace(-1, 1, 1100)) / math.sinh(6.4); X, Y = np.meshgrid(a, a); O = [K.grid('crest', X, Y, crest(X, Y), rock)]; G = lambda x, y: float(crest(x, y))
    for i, (at, sz, rot) in enumerate((((-1.62, .9, 1.35), (.95, 2.3, 1.75), (.05, .40, .08)), ((1.55, 1.0, 1.25), (.90, 2.4, 1.70), (-.04, -.46, -.10)), ((.05, 1.4, 3.0), (1.75, 2.0, .62), (.12, .10, .25)), ((-2.9, 1.9, 1.9), (1.4, 1.7, 1.9), (.1, .1, .5)), ((2.95, 2.1, 1.9), (1.5, 1.6, 2.0), (-.1, -.2, 1.1)), ((.1, 4.6, 2.2), (2.6, 1.3, 2.4), (.15, 0, .1)), ((-.9, 2.8, 4.0), (1.5, 1.4, .8), (.2, -.2, .8)), ((1.7, .2, 3.35), (.8, .7, .45), (.1, .3, .3)), ((-3.6, -.4, .6), (.9, .8, .7), (.2, .1, .9)), ((3.5, -.3, .5), (.8, 1., .7), (.1, -.2, .3)))): O.append(slab(K, rock, at, sz, rot, 3 + i))
    B = [m for m in (prop(K, q) for q in ('namaqualand_boulder_03', 'namaqualand_boulder_04', 'namaqualand_boulder_06', 'boulder_01', 'namaqualand_boulder_02')) if m]
    for i in range(900):
        x, y = (g.normal() * 6, g.normal() * 5) if i < 420 else (g.normal() * 60, -abs(g.normal()) * 90 + 8); s = .06 * 22 ** (g.random() ** 2.4) * (1 if i < 420 else 3.2)
        if abs(x) < 2.0 and -4.4 < y < 4: s = min(s, .10 + .10 * (abs(x) > .7))
        m = B[i % len(B)]; k = s / max(m['size']); m.materials.clear(); m.materials.append(rock); o = K.add('boulder', m, loc=(x, y, G(x, y) - s * .10), rot=(g.uniform(-.5, .5), g.uniform(-.5, .5), g.uniform(0, 6.3))); o.scale = (k,) * 3; O.append(o)
    return O, G
def town(bpy, K, T, cast, seed=3, n=520):
    """Makkah from far above: flat roofs, lamps, and in its middle the house of Abraham with fires round it"""
    import wear; g = np.random.default_rng(seed); cx, cy, _ = TOWN; G = lambda x, y: float(crest(x, y)); V, F, M = [], [], []; P = []; O = []
    for i in range(6000):
        if len(P) >= n: break
        r = 52 + 210 * g.random() ** .75; a = g.uniform(0, 6.28); x, y = r * math.cos(a) * 1.25, r * math.sin(a) * .85; w, d, h = g.uniform(6, 13), g.uniform(6, 13), g.uniform(3.2, 7.5)
        if math.hypot(x, y) < 50 or any(abs(x - q[0]) < (w + q[2]) / 2 - .5 and abs(y - q[1]) < (d + q[3]) / 2 - .5 for q in P): continue
        P.append((x, y, w, d, h)); z = G(cx + x, cy + y) - 1; t = .06 * (r % 7) - .2; c, s = math.cos(t), math.sin(t); k = len(V)
        for zz in (z, z + h + 1):
            for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): V.append((cx + x + (sx * w * c - sy * d * s) / 2, cy + y + (sx * w * s + sy * d * c) / 2, zz))
        F += [(k + 4, k + 5, k + 6, k + 7)] + [(k + j, k + (j + 1) % 4, k + 4 + (j + 1) % 4, k + 4 + j) for j in range(4)]
    me = bpy.data.meshes.new('town'); me.from_pydata(V, [], F); m = cast.Net('farwalls', .95); m.l(m.ramp(m.noise(T.pos(m, 1.), .09, 3), [(.3, (.36, .27, .19)), (.7, (.56, .44, .32))]), m.p.inputs['Base Color']); me.materials.append(m.m); o = bpy.data.objects.new('town', me); bpy.context.scene.collection.objects.link(o); O.append(o)
    z0 = G(cx, cy); h = K.box('house', (11, 12.5, 14), K.mat('housestone', '#4b443d', .9), 0, loc=(cx, cy, z0 + 4), rot=(0, 0, .5)); O.append(h); lm = K.mat('farlamp', '#ff9a40', 1, emit=70); me = bpy.data.meshes.new('l'); import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1.); b.to_mesh(me); b.free(); me.materials.append(lm)
    for i in range(170): x, y, w, d, hh = P[int(g.integers(len(P)))]; o = bpy.data.objects.new('lamp', me); o.location = (cx + x + g.uniform(-.5, .5) * w, cy + y + (d / 2 + .6) * (1 if g.random() < .75 else -1), G(cx + x, cy + y) + g.uniform(1.6, hh)); o.scale = (g.uniform(.22, .5),) * 3; o.visible_shadow = False; bpy.context.scene.collection.objects.link(o); O.append(o)
    L = []
    for a in np.linspace(.3, 6.58, 7)[:-1]: x, y = cx + 21 * math.cos(a), cy + 21 * math.sin(a); o = bpy.data.objects.new('fire', me); o.location = (x, y, z0 + 1.2); o.scale = (.8, .8, 1.1); bpy.context.scene.collection.objects.link(o); q = K.point((x, y, z0 + 3.5), 16000., '#ff9a45', .8); L.append(q); O += [o, q]
    return O, L
def milky(az, el, roll=0., turn=0.):
    """the turning that puts the bright heart of the Milky Way at this direction (degrees, seen from the eye); roll leans its band, turn lets the sky go round the pole"""
    import mathutils as M; a = math.radians; V = lambda z, e: M.Vector((math.cos(a(e)) * math.cos(a(z)), math.cos(a(e)) * math.sin(a(z)), math.sin(a(e)))); core = M.Vector(CORE).normalized(); d = V(az, el); q = d.rotation_difference(core); pole = M.Vector((0, .93, .37)).normalized()
    return tuple((M.Quaternion(core, a(roll)) @ q @ M.Quaternion(pole, a(turn))).to_euler())
def stars(bpy, world, rot=(4.5, 3.679, 3.561), k=.30, spin=0., glow=0.):
    """the real Milky Way (NASA's star map) added to a sky made by night() or heaven(). gives the turning part"""
    t = world.node_tree; N, l = t.nodes, t.links; o = next(n for n in N if n.type == 'OUTPUT_WORLD'); old = o.inputs[0].links[0].from_socket; c = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value = rot; l.new(c.outputs['Generated'], m.inputs[0]); x = N.new('ShaderNodeTexEnvironment'); x.image = bpy.data.images.load(os.path.join(stage.N3, 'assets', 'milkyway_2020_4k.jpg'), check_existing=True); l.new(m.outputs[0], x.inputs[0])
    z = N.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], z.inputs[0]); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .02; r.inputs['From Max'].default_value = .35; r.inputs['To Max'].default_value = k; l.new(z.outputs[2], r.inputs[0]); b = N.new('ShaderNodeBackground'); l.new(x.outputs[0], b.inputs[0]); l.new(r.outputs[0], b.inputs[1]); a = N.new('ShaderNodeAddShader'); l.new(old, a.inputs[0]); l.new(b.outputs[0], a.inputs[1]); l.new(a.outputs[0], o.inputs[0]); return m
