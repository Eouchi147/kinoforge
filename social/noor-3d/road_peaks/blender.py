"""Makkah between its two mountains (The Road, 'the angel of the mountains'): the shadow of a cloud goes over them, then the shadow of one mountain creeps over the roofs toward the other, then a small green plant in the rock above the town. The angel is never shown and no light or shape stands for one; the people in the lanes are nameless and far away."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('road', 'peaks'); SETTINGS = {'samples': 30, 'look': 'AgX - Medium High Contrast', 'exposure': .3, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
LIGHT = {'light': dict(sun=(-.62, -.42), high=.52, power=9., warm=(1., .82, .62), sky=(.14, .32, .66)), 'two': dict(sun=(-.95, .16), high=.62, power=9., warm=(1., .72, .46), sky=(.12, .26, .56)), 'quiet': dict(sun=(.55, -.60), high=.42, power=9., warm=(1., .78, .54), sky=(.16, .34, .66))}
AIR = {'light': dict(col=(.84, .72, .58), far=1500., most=.74), 'two': dict(col=(.86, .64, .48), far=1300., most=.72), 'quiet': dict(col=(.94, .76, .56), far=700., most=.78)}; EXPO = {'light': .30, 'two': .45, 'quiet': .45}
LEDGE = (-88., -118., 30.)
def ridge(X, Y, side, seed):
    """one of the two mountains: steep and dark, its foot at the last houses"""
    from kit3d import noise
    d = np.abs(X - side * 255 - 26 * noise(Y / 140. + 5, Y * 0 + seed, seed, 3)); b = np.clip(1 - d / (150 + 26 * noise(Y / 90. + 3, X * 0, seed + 5, 3)), 0, 1); e = np.clip(1 - np.abs(Y - 20) / 520., 0, 1) ** .55; k = b ** 1.12 * e; r = noise(X / 95. + seed, Y / 95., seed, 7, .54, ridge=True); f = noise(X / 27., Y / 27. + seed, seed + 1, 7, .56, ridge=True); g = noise(X / 8., Y / 8., seed + 2, 5, .55, ridge=True)
    return 205 * k * (.62 + .62 * r) + np.clip(k * 6, 0, 1) * (15 * (f - .4) + 4.2 * (g - .4)) - 2.5 * (1 - np.clip(k * 9, 0, 1))
def build(bpy, ctx):
    M = stage.load('mk', 'alive_market/set.py'); cv = stage.load('cv', 'alive_caravan/set.py'); import town as T, wear, cast, green; from kit3d import noise; bpy.context.scene.cycles.transparent_max_bounces = 32; m = M.City(); m.sun.hide_render = True; K = m.K; h = stage.hills(700., 3000., .85, 4); st = dict(m=m, T=T, cv=cv, K=K, now=None, sky=cv.heaven(**LIGHT['light']))
    for s in (-1, 1): a = np.linspace(92, 470, 620) * s; X, Y = np.meshgrid(a if s > 0 else a[::-1], np.linspace(-560, 600, 1100)); K.grid('peak', X, Y, ridge(X, Y, s, 3 + s), h.data.materials[0])
    # more houses along the valley, so that the town follows the ground between the mountains
    H = [o for o in bpy.data.objects if o.name.split('.')[0] == 'home']; g = np.random.default_rng(12); Q = []
    for i in range(9000):
        if len(Q) > 210: break
        y = g.normal() * 95; x = g.uniform(-1, 1) * (112 - .16 * abs(y)) + 8 * math.sin(y / 40.); d = math.hypot(x / 1.08, y)
        if d < 113 or y < -205 or g.random() < (d - 113) / 120. or any((x - a) ** 2 + (y - b) ** 2 < 112 for a, b in Q): continue
        Q.append((x, y)); o = H[int(g.integers(len(H)))].copy(); o.location = (x, y, m.ground(x, y)); o.rotation_euler.z = .9 * math.atan2(y, x) + g.normal() * .3; bpy.context.scene.collection.objects.link(o)
    # a cloud that nobody sees: only its shadow on the land
    x = bpy.data.materials.new('cloudshade'); x['noair'] = 1; x.use_nodes = True; t = x.node_tree; t.nodes.clear(); N = lambda q, **k: [n := t.nodes.new('ShaderNode' + q), [setattr(n, i, j) for i, j in k.items()]][0]; o = N('OutputMaterial'); tr = N('BsdfTransparent'); c = N('TexCoord'); no = N('TexNoise'); no.inputs['Scale'].default_value = 1 / 380.; no.inputs['Detail'].default_value = 5; no.inputs['Roughness'].default_value = .5; r = N('ValToRGB'); r.color_ramp.elements[0].position = .46; r.color_ramp.elements[1].position = .56; r.color_ramp.elements[0].color = (1, 1, 1, 1); r.color_ramp.elements[1].color = (.17, .19, .24, 1); t.links.new(c.outputs['Object'], no.inputs['Vector']); t.links.new(no.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], tr.inputs[0]); t.links.new(tr.outputs[0], o.inputs[0])
    X, Y = np.meshgrid(np.linspace(-5000, 5000, 2), np.linspace(-5000, 5000, 2)); g = st['cloud'] = K.grid('cloud', X, Y, 0 * X, x); g.location.z = 1100; [setattr(g, 'visible_' + q, False) for q in ('camera', 'diffuse', 'glossy', 'transmission', 'volume_scatter')]
    # the rock above the town, and what grows in it
    green.mats(); T._t['sprout'] = sp = T._t['vineleaf'].copy(); [setattr(n.inputs['Distance'], 'default_value', .00012) for n in sp.node_tree.nodes if n.type == 'BUMP']; rk = stage.load('mo', 'alive_mouth/blender.py').rock(T, cast, 'ledgerock', .9, (.70, .60, .52)); L = LEDGE; st['ledge'] = [mount.slab(K, rk, (L[0], L[1], L[2] - .55), (1.5, 1.05, .55), (.04, -.05, .3), 6, 'ledge', 340), mount.slab(K, rk, (L[0] - 1.7, L[1] + .75, L[2] - .28), (1.0, .8, .75), (.1, .1, 1.1), 9, 'ledge', 200)]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); g = np.random.default_rng(4); P = []
    def at(x, y): ok, p, *_ = bpy.context.scene.ray_cast(dg, (x, y, L[2] + 5), (0, 0, -1), distance=8); return p.z if ok else L[2] - .1
    c0 = (L[0] + .10, L[1] - .28); z = at(*c0)
    for i in range(15):  # a small plant with round leaves, two of them just open
        a = i * 2.4 + g.normal() * .2; l = .050 + .0055 * i * g.uniform(.7, 1.1); u = np.linspace(0, 1, 9)[:, None]; b = np.array([c0[0], c0[1], z - .008]); d = np.array([math.cos(a), math.sin(a), 0]); C = b + d * l * .62 * u ** 1.5 + np.array([0, 0, 1]) * l * 1.35 * u ** .8; P.append(wear.tube(C, np.linspace(.0024, .0012, 9), 'vinewood', 6))
        for k in (1., .68) if i % 2 else (1.,): j = int(8 * k); P.append(green.leaf(tuple(C[j]), d + [0, 0, .45], (0, 0, 1) - d * .35, .034 + .016 * g.random(), 'sprout', .20, 1))
    st['plant'] = T.put(P, 'plant'); hl = stage.load('hl', 'cave_hills/blender.py'); st['G'] = hl.Grass(bpy, cast, 24, lambda q, i: (L[0] - .7 + q.normal() * .35, L[1] + .35 + q.normal() * .22), 3, at)
    st['dv'] = M.Doves(26, (-50, -60, 24), (60, -10, 34), 7., 7., 1.5, 5); st['cam'] = K.cam(30, 0); st['z'] = z; st['c0'] = c0; return st
def frame(bpy, ctx, st, i, t):
    import mathutils; q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; m, T = st['m'], st['T']; L = LEDGE
    if st['now'] != n: st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **LIGHT[n]); T.haze(**AIR[n], power=.92); T.finish(); bpy.context.scene.view_settings.exposure = EXPO[n]; [setattr(o, 'hide_render', n != 'quiet') for o in st['ledge'] + [st['plant']]]; [setattr(o, 'hide_render', n != 'quiet') for o in bpy.data.objects if o.name.startswith('grass')]; st['cloud'].hide_render = n == 'two'
    if n == 'light': loc = mix((-18, -262, 74), (6, -238, 66), u); st['cloud'].location.x = -760 + 74 * tt; stage.aim(st['K'], st['cam'], 0, loc, loc, (0, 20, 34), lens=25)
    if n == 'two':  # the evening comes: the shadow of the mountain in the west moves over the roofs
        loc = mix((-9, -108, 17.5), (-3, -96, 15.), S_(u)); a = LIGHT[n]; st['sky']['sun'].rotation_euler = (-mathutils.Vector((a['sun'][0], a['sun'][1], a['high'] - .17 * u))).to_track_quat('-Z', 'Y').to_euler(); stage.aim(st['K'], st['cam'], 0, loc, loc, (0, 30, 36), lens=20)
    if n == 'quiet': c, z = st['c0'], st['z']; loc = mix((c[0] - .16, c[1] - .62, z + .17), (c[0] - .10, c[1] - .50, z + .15), S_(u)); st['cloud'].location.x = -760 - 230 * tt; stage.aim(st['K'], st['cam'], 0, loc, loc, (c[0] + .05, c[1], z + .075), lens=40, fs=4., sharp=(c[0], c[1], z + .07))
    st['cam'].data.clip_start = .02; st['cam'].data.clip_end = 9000; m.set(t + 1.5, tuple(loc)); st['G'](t); st['dv'](tt + .5)
