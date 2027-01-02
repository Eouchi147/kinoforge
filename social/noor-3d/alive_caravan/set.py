"""The great caravan on its way home to Makkah: a thousand camels in four files, men, riders, dust, a dry plain with stones and bushes, hills far off."""
import math, os, sys
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '..', 'alive')); sys.path.insert(0, os.path.join(H_, '..'))
import numpy as np, bpy
from kit3d import Kit, prop, noise
import cast, wear, town as T
R = np.random.default_rng; GAP = 4.8; FILES = (-19.5, -6.5, 6.5, 19.5)
def way(y): return 8 * np.sin(y / 90) + 3.5 * np.sin(y / 37 + 1)
def slope(y): return 8 / 90 * np.cos(y / 90) + 3.5 / 37 * np.cos(y / 37 + 1)
def _g(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.abs(x - way(y)); far = np.clip((d - 26) / 60, 0, 1); far = far * far * (3 - 2 * far)
    z = .55 * T.nz(x * .016 + 3, y * .016, 4) + far * 5.5 * (T.nz(x * .012, y * .012 + 9, 5) + .35) + .05 * T.nz(x * .25, y * .25, 6)
    w = 7.5 + 2.5 * np.sin(y / 60); r = np.exp(-(np.abs(x - way(y) - 39) / w) ** 2.4) * np.clip((y - 90) / 110, 0, 1) * np.clip((760 - y) / 160, 0, 1) * (.72 + .28 * np.sin(y / 47 - 3.3)); return z + r * (5.4 + 1.6 * T.nz(x * .05, y * .05, 8))
def ground(x, y): return float(_g(x, y))
def trail(x, y): q = x - way(y); return sum(np.exp(-((q - f + .25 * np.sin(y * .4 + f)) / .62) ** 2) for f in FILES)  # where the camels go the sand is trodden down
def trod(x, y): return float(_g(x, y) - .05 * trail(x, y))
def sand():
    x = cast.Net('desert', .95); p = T.pos; tr = x.n('Attribute', attribute_name='trail').outputs['Fac']
    c = x.tex(f'{H_}/../assets/coast_sand_01/diff.jpg', vec=p(x, 1 / 2.2), box=True).outputs[0]; big = x.ramp(x.noise(p(x, .035), 1., 6), [(.32, (.74, .60, .46)), (.68, (1.04, .92, .76))]); stony = x.ramp(x.noise(p(x, .5), 1., 8), [(.48, (1, 1, 1)), (.62, (.78, .70, .62))])
    base = x.mul(x.mul(c, big), stony); worn = x.mul(base, (.80, .74, .68)); m = x.n('MixRGB'); x.l(tr, m.inputs[0]); x.l(base, m.inputs[1]); x.l(worn, m.inputs[2]); x.l(m.outputs[0], x.p.inputs['Base Color'])
    h1 = x.bump(x.tex(f'{H_}/../assets/coast_sand_01/disp.jpg', True, p(x, 1 / 2.2), True).outputs[0], .03); v = x.n('TexVoronoi'); v.inputs['Scale'].default_value = 1.; x.l(p(x, 3.1), v.inputs['Vector']); k = x.n('Math', operation='MULTIPLY'); x.l(x.ramp(v.outputs[0], [(.0, (0, 0, 0)), (.42, (1, 1, 1))]), k.inputs[0]); x.l(tr, k.inputs[1]); x.l(x.bump(k.outputs[0], .055, 1., x.bump(x.noise(p(x, 1.), 6., 8), .035, 1., h1)), x.p.inputs['Normal']); return x.m
def land(K):
    a = np.concatenate([-np.geomspace(60, 900, 70)[::-1], np.linspace(-59, 59, 300), np.geomspace(60, 900, 70)]); b = np.concatenate([-np.geomspace(1, 700, 260)[::-1], np.linspace(1.4, 330, 700), np.geomspace(331, 1100, 160)]); X, Y = np.meshgrid(a, b); X = X + way(Y) * np.exp(-(np.abs(X) / 260) ** 2); Z = _g(X, Y); tr = trail(X, Y); Z = Z - .05 * tr; m = sand(); o = K.grid('land', X, Y, Z, m); at = o.data.attributes.new('trail', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.clip(tr, 0, 1).reshape(-1).astype(np.float32)); return o
def scatter(K, n=2600, seed=2):
    g = R(seed); RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'rock_09')) if m]; SH = [m for m in (prop(K, q) for q in ('wild_rooibos_bush', 'shrub_03')) if m]
    for i in range(n):
        y = g.uniform(-60, 420); d = g.normal() * 60 if i % 3 else g.uniform(-34, 34); x = way(y) + d; q = min(abs(d - f) for f in FILES)
        if q < 1.7: continue
        bush = i % 9 == 0 and q > 3; m = (SH if bush else RK)[i % (len(SH) if bush else len(RK))]; s = (g.uniform(.5, 1.1) if bush else .05 * (22 ** (g.random() ** 3.2))) / max(m['size']); z = ground(x, y) - (0 if bush else s * m['size'][2] * .3); K.add('bush' if bush else 'stone', m, loc=(x, y, z), rot=(0 if bush else g.uniform(-.4, .4), 0 if bush else g.uniform(-.4, .4), g.uniform(0, 6.3))).scale = (s,) * 3
def heaven(sun, high, warm, power, sky=(.16, .34, .66), low=(.95, .66, .40), mid=(.62, .60, .60), gain=1.1, glow=2.2, old=None):
    """sun, and a sky that brightens round it"""
    import mathutils; S = bpy.context.scene
    if old: o = old['sun']; w = old['w']; w.node_tree.nodes.clear()
    else: L = bpy.data.lights.new('sun', 'SUN'); L.angle = .010; o = bpy.data.objects.new('sun', L); S.collection.objects.link(o); w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes.clear()
    o.data.energy = power; o.data.color = warm; d = mathutils.Vector((sun[0], sun[1], high)).normalized(); o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); t = w.node_tree; N = lambda ty, **k: [n := t.nodes.new('ShaderNode' + ty), [setattr(n, a, b) for a, b in k.items()]][0]; l = t.links.new
    tc = N('TexCoord'); z = N('SeparateXYZ'); l(tc.outputs['Generated'], z.inputs[0]); r = N('ValToRGB'); l(z.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (*low, 1); e[1].position = .50; e[1].color = (*sky, 1); q = e.new(.14); q.color = (*mid, 1)
    dt = N('VectorMath', operation='DOT_PRODUCT'); l(tc.outputs['Generated'], dt.inputs[0]); dt.inputs[1].default_value = d; cl = N('Math', operation='MAXIMUM'); l(dt.outputs['Value'], cl.inputs[0]); cl.inputs[1].default_value = 0; add = None
    for pw, k in ((14, .32), (90, .8), (1400, 3.2), (26000, 26.)): a = N('Math', operation='POWER'); l(cl.outputs[0], a.inputs[0]); a.inputs[1].default_value = pw; b = N('Math', operation='MULTIPLY'); l(a.outputs[0], b.inputs[0]); b.inputs[1].default_value = k * glow; add_ = b if add is None else N('Math', operation='ADD'); (l(add.outputs[0], add_.inputs[0]), l(b.outputs[0], add_.inputs[1])) if add is not None else None; add = add_
    vm = N('VectorMath', operation='SCALE'); vm.inputs[0].default_value = (1., .74, .44); l(add.outputs[0], vm.inputs['Scale']); lp = N('LightPath'); s2 = N('VectorMath', operation='SCALE'); l(vm.outputs[0], s2.inputs[0]); l(lp.outputs['Is Camera Ray'], s2.inputs['Scale']); va = N('VectorMath', operation='ADD'); l(r.outputs[0], va.inputs[0]); l(s2.outputs[0], va.inputs[1]); bg = N('Background'); l(va.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = gain; ou = N('OutputWorld'); l(bg.outputs[0], ou.inputs[0]); return dict(sun=o, w=w)
class Dust:
    """puffs of dust lifted by feet: soft see-through cards lit by the sun, that grow, drift and fade"""
    def __init__(s, n, where, col=(.80, .62, .42), size=(.18, 1.1), life=2.0, dens=.5, wind=(-.5, .15), seed=0):
        """where(k, time born) -> (x, y, z) of a foot"""
        s.n, s.where, s.size, s.life, s.wind, s.o = n, where, size, life, wind, []; x = cast.Net('dust'); x.m['noair'] = 1; t = x.m.node_tree; N = x.n; l = t.links.new; tc = N('TexCoord'); sp = N('VectorMath', operation='DISTANCE'); l(tc.outputs['UV'], sp.inputs[0]); sp.inputs[1].default_value = (.5, .5, 0); own = N('Attribute', attribute_type='OBJECT', attribute_name='a'); see = N('Attribute', attribute_type='OBJECT', attribute_name='s')
        no = N('TexNoise', noise_dimensions='4D'); no.inputs['Scale'].default_value = 2.6; no.inputs['Detail'].default_value = 5; l(tc.outputs['UV'], no.inputs['Vector']); l(see.outputs['Fac'], no.inputs['W']); M = lambda op, a, b: [n_ := N('Math', operation=op), [l(v, n_.inputs[i]) if not isinstance(v, (int, float)) else setattr(n_.inputs[i], 'default_value', v) for i, v in enumerate((a, b))]][0].outputs[0]
        f = M('MAXIMUM', M('SUBTRACT', 1., M('MULTIPLY', sp.outputs['Value'], 2.05)), 0.); a = M('MULTIPLY', M('MULTIPLY', M('POWER', f, 1.5), M('MAXIMUM', M('SUBTRACT', M('MULTIPLY', no.outputs[0], 2.6), .75), 0.)), M('MULTIPLY', own.outputs['Fac'], dens)); a = M('MINIMUM', a, .95); tr = N('BsdfTransparent'); d1 = N('BsdfTranslucent'); d2 = N('BsdfDiffuse'); d1.inputs[0].default_value = d2.inputs[0].default_value = (*col, 1); mx = N('MixShader'); l(d1.outputs[0], mx.inputs[1]); l(d2.outputs[0], mx.inputs[2]); m2 = N('MixShader'); l(a, m2.inputs[0]); l(tr.outputs[0], m2.inputs[1]); l(mx.outputs[0], m2.inputs[2]); l(m2.outputs[0], t.nodes['Material Output'].inputs[0])
        me = bpy.data.meshes.new('puff'); me.from_pydata([(-.5, 0, -.5), (.5, 0, -.5), (.5, 0, .5), (-.5, 0, .5)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); me.materials.append(x.m); g = R(seed); s.b = g.uniform(0, life, n); s.r = g.uniform(size=(n, 3))
        for i in range(n): o = bpy.data.objects.new('puff', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; o['s'] = float(i * 1.7); o['a'] = 0.; s.o.append(o)
    def __call__(s, t, cam):
        for i, o in enumerate(s.o):
            k = math.floor((t + s.b[i]) / s.life); born = k * s.life - s.b[i]; age = (t - born) / s.life; x, y, z = s.where(i, born); w = s.size[0] + (s.size[1] - s.size[0]) * age ** .6 * (.6 + .8 * s.r[i, 0]); dt = t - born; o.location = (x + s.wind[0] * dt + (s.r[i, 1] - .5) * .3, y + s.wind[1] * dt, z + w * .30 + .10 * dt); o.scale = (w * 1.5, 1, w); o.rotation_euler = (0, 0, math.atan2(cam[1] - o.location[1], cam[0] - o.location[0]) + math.pi / 2); o['a'] = float(min(1, age * 7) * (1 - age) ** 1.4) * getattr(s, 'mul', 1.)
    def glow(s, v=None, mul=1., warm=(1., 1., 1.)):
        """v: the dust gives the light it would get from the sun and sky by itself (no light is worked out on every puff: a picture of two armies in dust is five times faster); every second puff stays away and the others are mul times as thick. None: real light, all puffs"""
        t = s.o[0].data.materials[0].node_tree; out = [n for n in t.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output][0]; m = out.inputs[0].links[0].from_node; s.mul = mul
        if not hasattr(s, 'em'): s.real = m.inputs[2].links[0].from_socket; s.em = t.nodes.new('ShaderNodeEmission')
        k = [n for n in t.nodes if n.type == 'BSDF_DIFFUSE'][0].inputs[0].default_value; s.em.inputs[0].default_value = (k[0] * warm[0], k[1] * warm[1], k[2] * warm[2], 1)
        s.em.inputs[1].default_value = v or 1.; t.links.new(s.em.outputs[0] if v else s.real, m.inputs[2])
        for o in s.o[1::2] if v else []: o.hide_render = True
class Caravan:
    """near: (y from, y to) the stretch that a camera sees from close by is drawn finer"""
    def __init__(s, near=((40, 74),), n=250, men=True, light=None):
        s.K = Kit(bpy); s.C = cast.Cast(); land(s.K); scatter(s.K); import importlib.util; g = R(12); sp = importlib.util.spec_from_file_location('mk', os.path.join(H_, '..', 'alive_market', 'set.py')); mk = importlib.util.module_from_spec(sp); sp.loader.exec_module(mk); s.mk = mk; h = mk.hills(5, 620., 3800.); h.scale.z = .42; h.location = (0, 150, -4); s.hill = h
        L = dict(sun=(.96, .22), high=.27, warm=(1., .70, .42), power=8.5); L.update(light or {}); s.sky = heaven(**L)
        cm = s.C.file('camel'); s.v = float(cm['i_walk'][0] / cm['i_walk'][1]); LO = ['sacks', 'silk', 'jars', 'rugs']; s.ropes = {}; s.tie = cm['tie']; s.hb = list(cm['bones']).index('Head'); s.cars = []; D = ['linen', 'wool', 'sand', 'rust', 'grey', 'cream', 'teal', 'olive', 'madder', 'indigo', 'saffron', 'brown']
        def walk(f, y0, side=0., v=s.v): return lambda t: (way(y0 + v * t) + f + side, y0 + v * t, 180 - math.degrees(math.atan(slope(y0 + v * t))))
        fur = [(1, 1, 1), (.78, .64, .54), (1.22, 1.16, 1.06), (.52, .42, .36), (.95, .80, .66)]
        for j, f in enumerate(FILES):
            for i in range(n):
                y0 = -260 + i * GAP + j * 1.7; close = any(a < y0 < b for a, b in near) and j in (1, 2); ph = int(g.integers(9)) * 4; k = 'ride' if (i + (17, 0, 9, 24)[j]) % 31 == 6 else LO[int(g.integers(4))]; a = s.C.add('camel', 'walk', (k, 'halter'), at=(0, 0, 0), phase=ph, ground=trod, path=walk(f, y0), smooth=int(close), fur=fur[int(g.integers(5))]); s.cars.append((a, y0, j))
                if ph not in s.ropes: me = bpy.data.meshes.new('lead'); C = wear.rope((0, -1.64, 1.77), (0, -4.02, 1.78), .30, 16); v, fc, u, m = wear.tube(C, .012, 'rope', 6); me.from_pydata(v.tolist(), [], [tuple(q) for q in fc]); me.materials.append(cast.material('rope')); s.ropes[ph] = me
                o = bpy.data.objects.new('lead', s.ropes[ph]); bpy.context.scene.collection.objects.link(o); a['rope'] = o
                if k == 'ride': m = s.C.add(['man', 'elder'][i % 2], 'ride', ('turban', 'veil', 'spear'), phase=ph, smooth=int(close), robe=D[i % 12], head=D[(i * 5 + 1) % 12], at=(0, 0, 1.18), path=walk(f, y0)); m['on'] = a
                elif men and i % 5 == 2: q = i % 3; m = s.C.add(['man', 'elder', 'man'][q], ['m_walk_neutral', 'm_walk_stroll_01', 'm_walk_slow_01'][q], ('turban', 'veil'), phase=int(g.integers(12)) * 2, cloak=q == 0 or q == 2, smooth=int(close), ground=trod, path=walk(f, y0 - 1.1, -1.35 if i % 2 else 1.35), robe=D[int(g.integers(12))], head=D[int(g.integers(12))], mantle=D[int(g.integers(12))], mantles=float(i % 2))
        for y0, f, sd, w in ((56.3, -6.5, -.95, 0), (61.4, 6.5, -1.2, 1)): s.C.add(['elder', 'man'][w], ['m_walk_neutral_02', 'm_walk_slow_01'][w], ('turban', 'veil'), phase=8, cloak=True, ground=trod, path=walk(f, y0, sd), robe=['cream', 'teal'][w], head=['madder', 'cream'][w], mantle=['indigo', 'rust'][w], mantles=1.)  # two men beside the goods
        s.S = []
    def guards(s, L):
        """riders with spears: (x from the way, y, degrees, horse?, moves?)"""
        for i, (d, y, face, hs, go) in enumerate(L):
            z = lambda x, y_: ground(x, y_); x = way(y) + d; an = ['horse', 'horse2'][i % 2] if hs else 'camel'; b = s.C.add(an, 'walk' if go else 'stand', () if hs else ('ride', 'halter'), at=(x, y, 0), face=face, go=go, phase=i * 5, ground=ground, fur=[(1, 1, 1), (.6, .5, .45)][i % 2]); r = s.C.add(['man', 'elder'][i % 2], 'ride', ('turban', 'veil', 'spear'), at=(x, y, 0), face=face, go=go, phase=i * 5, ground=ground, robe=['cream', 'indigo', 'rust', 'wool'][i % 4], head=['linen', 'madder', 'cream'][i % 3], mantle='brown'); r['v'] = b['v']; r['on'] = b; r['up'] = .74 if hs else 1.30
    def set(s, t, cam):
        s.C.set(t); cm = s.C.file('camel'); TT = cm['T_walk']; n = len(TT)
        for ph, me in s.ropes.items():
            x = (t * cast.FPS + ph) % n; i = int(x); k = x - i; M = TT[i][s.hb] * (1 - k) + TT[(i + 1) % n][s.hb] * k; q = M[:, :3] @ s.tie + M[:, 3]; x2 = (t * cast.FPS + ph) / n * 2 * math.pi; C = wear.rope(q, (0, -4.02, 1.78 + .03 * math.sin(2 * x2)), .30, 16); v = wear.tube(C, .012, 'rope', 6)[0]; me.vertices.foreach_set('co', np.asarray(v, np.float32).reshape(-1)); me.update()
        for a in s.C.actors:
            if 'rope' in a: a['rope'].location = a['o'].location; a['rope'].rotation_euler = a['o'].rotation_euler
            if 'on' in a: b = a['on']['o']; a['o'].location = b.location; a['o'].location.z += a.get('up', 1.30); a['o'].rotation_euler = b.rotation_euler
        [f(t, cam) for f in s.S]
