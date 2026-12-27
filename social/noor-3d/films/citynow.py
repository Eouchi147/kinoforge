"""A town of today at night, seen from a roof: rows of plain houses with real rows of windows that go on and off one by one, roofs with water tanks, washing and small walls, streets with lamps, a mosque with its dome and minaret. Everything is drawn from code; nobody is shown.
City(K, T, seed).lit = the share of windows awake (0..1), .street = the strength of the street lamps, .day = 0 at night, 1 by day (dark glass)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import stage
FL = 3.1; WIN = 2.6
def wall_mat(bpy, lit, street):
    m = bpy.data.materials.new('townwall'); m.use_nodes = True; t = m.node_tree; N, L = t.nodes, t.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = .85
    def M(op, a, b=None, c=None):
        n = N.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'uv'; s = N.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], s.inputs[0]); u, v = M('DIVIDE', s.outputs[0], WIN), M('DIVIDE', s.outputs[1], FL); fu, fv = M('FRACT', u), M('FRACT', v); iu, iv = M('FLOOR', u), M('FLOOR', v)
    box = lambda a, b, x: M('MULTIPLY', M('GREATER_THAN', x, a), M('LESS_THAN', x, b)); up = M('GREATER_THAN', s.outputs[1], .1)
    win = M('MULTIPLY', M('MULTIPLY', box(.30, .70, fu), box(.34, .80, fv)), up); frame = M('MULTIPLY', M('MULTIPLY', box(.27, .73, fu), box(.305, .835, fv)), up); bar = M('MULTIPLY', box(.49, .51, fu), win)
    ob = N.new('ShaderNodeAttribute'); ob.attribute_name = 'house'; c = N.new('ShaderNodeCombineXYZ'); L.new(iu, c.inputs[0]); L.new(iv, c.inputs[1]); L.new(ob.outputs['Fac'], c.inputs[2]); w = N.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions = '3D'; L.new(c.outputs[0], w.inputs['Vector']); c2 = N.new('ShaderNodeVectorMath'); c2.operation = 'ADD'; c2.inputs[1].default_value = (37.3, 11.7, 0); L.new(c.outputs[0], c2.inputs[0]); w2 = N.new('ShaderNodeTexWhiteNoise'); w2.noise_dimensions = '3D'; L.new(c2.outputs[0], w2.inputs['Vector'])
    one = N.new('ShaderNodeCombineXYZ'); one.name = 'one'; one.inputs[0].default_value = -99; ds = N.new('ShaderNodeVectorMath'); ds.operation = 'DISTANCE'; L.new(c.outputs[0], ds.inputs[0]); L.new(one.outputs[0], ds.inputs[1]); on = M('MULTIPLY', M('MAXIMUM', M('LESS_THAN', w.outputs['Value'], lit), M('LESS_THAN', ds.outputs['Value'], .5)), M('SUBTRACT', win, bar)); cur = M('ADD', .45, M('MULTIPLY', .55, M('SMOOTH_MIN', 1., M('ABSOLUTE', M('SUBTRACT', M('FRACT', M('ADD', M('MULTIPLY', fu, 2.5), w2.outputs['Value'])), .5)), .2)))
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].position, e[0].color = 0, (1., .46, .15, 1); e[1].position, e[1].color = .45, (1., .55, .23, 1)
    for q, k in ((.72, (1., .70, .40, 1)), (.90, (.55, .72, 1., 1)), (.95, (1., .36, .13, 1))): a = e.new(q); a.color = k
    L.new(w2.outputs['Value'], r.inputs[0]); L.new(r.outputs[0], p.inputs['Emission Color']); fall = M('ADD', .55, M('MULTIPLY', fv, .6)); L.new(M('MULTIPLY', M('MULTIPLY', M('MULTIPLY', on, fall), cur), M('ADD', .45, M('MULTIPLY', w2.outputs['Value'], .75))), p.inputs['Emission Strength'])
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'tone'; no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .35; no.inputs['Detail'].default_value = 8.; g = N.new('ShaderNodeNewGeometry'); L.new(g.outputs['Position'], no.inputs['Vector']); mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value, mr.inputs['From Max'].default_value, mr.inputs['To Min'].default_value, mr.inputs['To Max'].default_value = .3, .7, .55, .92; L.new(no.outputs[0], mr.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.; L.new(at.outputs['Color'], mx.inputs[6]); gr = N.new('ShaderNodeCombineColor'); [L.new(mr.outputs[0], gr.inputs[i]) for i in range(3)]; L.new(gr.outputs[0], mx.inputs[7])
    f1 = N.new('ShaderNodeMix'); f1.data_type = 'RGBA'; L.new(frame, f1.inputs[0]); L.new(mx.outputs[2], f1.inputs[6]); f1.inputs[7].default_value = (.62, .58, .52, 1); f2 = N.new('ShaderNodeMix'); f2.data_type = 'RGBA'; L.new(win, f2.inputs[0]); L.new(f1.outputs[2], f2.inputs[6]); f2.inputs[7].default_value = (.018, .024, .034, 1); L.new(f2.outputs[2], p.inputs['Base Color'])
    ro = N.new('ShaderNodeMix'); L.new(win, ro.inputs[0]); ro.inputs[2].default_value = .88; ro.inputs[3].default_value = .08; L.new(ro.outputs[0], p.inputs['Roughness']); b = N.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .05; L.new(M('ADD', M('SUBTRACT', frame, M('MULTIPLY', win, 2.)), M('MULTIPLY', no.outputs[0], .4)), b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal']); return m
class City:
    def __init__(s, bpy, K, T, seed=4, half=150., clear=(0., 0., 7.), mosque=(24., 70.), tall=1.):
        s.bpy, s.K, s.T = bpy, K, T; g = np.random.default_rng(seed); s.g = g; import wear
        def val(name, v):  # one number that every material reads
            q = bpy.data.objects.new(name, None); return q
        s.mat = None; m = wall_mat(bpy, 0., 0.); t = m.node_tree; v = s.v = t.nodes.new('ShaderNodeValue'); v.outputs[0].default_value = .5; lt = next(n for n in t.nodes if n.type == 'MATH' and n.operation == 'LESS_THAN' and n.inputs[0].links and n.inputs[0].links[0].from_node.type == 'TEX_WHITE_NOISE'); t.links.new(v.outputs[0], lt.inputs[1])
        V, F, UV, TO, RV, RF, ID = [], [], [], [], [], [], []; s.roofs = []; TONE = [(.74, .62, .47), (.80, .72, .60), (.62, .50, .38), (.70, .60, .52), (.82, .77, .68), (.66, .52, .42), (.58, .56, .52)]; mx, my = mosque
        def ring(P, z0, z1, w): return P
        def block(x, y, w, d, h, a, tone, k):
            c, q = math.cos(a), math.sin(a); B = [(x + sx * w / 2 * c - sy * d / 2 * q, y + sx * w / 2 * q + sy * d / 2 * c) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; n = len(V); top = h + .9; V.extend([(*b, -.3) for b in B] + [(*b, top) for b in B]); o = 0; ID.extend([k] * 16)
            for j in range(4): D = w if j % 2 == 0 else d; r = round(D / WIN) * WIN; F.append((n + j, n + (j + 1) % 4, n + 4 + (j + 1) % 4, n + 4 + j)); u0 = o + j * 8 * WIN; UV.extend([(u0, -.3), (u0 + r, -.3), (u0 + r, top if False else h + .9), (u0, h + .9)]); TO.extend([tone] * 4)
            I = [(x + sx * (w / 2 - .28) * c - sy * (d / 2 - .28) * q, y + sx * (w / 2 - .28) * q + sy * (d / 2 - .28) * c) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; n = len(RV); RV.extend([(*b, top) for b in B] + [(*b, top) for b in I] + [(*b, h) for b in I])
            for j in range(4): e = (j + 1) % 4; RF.append((n + j, n + e, n + 4 + e, n + 4 + j)); RF.append((n + 4 + j, n + 4 + e, n + 8 + e, n + 8 + j))
            RF.append((n + 8, n + 9, n + 10, n + 11)); s.roofs.append((x, y, w, d, h, a))
        k = 0; y = -half * .35
        while y < half * 1.5:  # rows of houses along winding streets
            row = g.uniform(9, 13); x = -half + g.uniform(0, 8); st = 6.5 if g.random() < .5 else 3.6; q = g.uniform(-.05, .05)
            while x < half:
                w = round(g.uniform(3, 6)) * WIN; X = x + w / 2; Y = y + 3.5 * math.sin(X / 38. + y / 50.) + q * X; n = int(g.choice([2, 3, 3, 4, 4, 5, 6])) if tall else 3; h = n * FL; far = math.hypot(X - clear[0], Y - clear[1])
                if far > clear[2] + w / 2 and not (abs(X - mx) < 19 and -21 < Y - my < 24): block(X, Y, w - .02, row, min(h, 3 * FL if far < 26 else 2 * FL if Y < my and abs(X - mx * Y / my) < 13 + Y * .1 else 99), .07 * math.cos(X / 38. + y / 50.), TONE[int(g.integers(7))], k); k += 1
                x += w + (g.uniform(3.5, 6) if g.random() < .16 else g.uniform(0, .3))
            y += row + st
        def mesh(name, V, F, mat): me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
        o = mesh('town', V, F, m); me = o.data; u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array(UV, np.float32).reshape(-1)); c = me.color_attributes.new('tone', 'FLOAT_COLOR', 'CORNER'); c.data.foreach_set('color', np.array([(*q, 1) for q in TO], np.float32).reshape(-1)); c = me.attributes.new('house', 'FLOAT', 'CORNER'); c.data.foreach_set('value', np.array(ID, np.float32)); mesh('roofs', RV, RF, K.mat('roofm', '#8d7d69', .95)); print('houses', k, flush=True)
        # what stands on the roofs
        near = sorted(s.roofs, key=lambda r: math.hypot(r[0], r[1])); tank = K.mat('tank', '#c9c6bd', .5); tank2 = K.mat('tank2', '#39485a', .5); box = K.mat('stairbox', '#a99680', .9); me1 = K.lathe('tk', [(0, 0), (.62, 0), (.64, .1), (.64, 1.15), (.52, 1.32), (.18, 1.38), (.18, 1.46), (0, 1.46)], tank, 20); dish = K.lathe('dish', [(0, 0), (.22, .035), (.42, .13), (.44, .135), (.22, .05), (0, .012)], K.mat('dishm', '#b9b6ae', .5), 24)
        for i, (x, y, w, d, h, a) in enumerate(near[:420]):
            at = lambda u, v: (x + u * w / 2 * math.cos(a) - v * d / 2 * math.sin(a), y + u * w / 2 * math.sin(a) + v * d / 2 * math.cos(a)); q = at(g.uniform(-.6, .6), g.uniform(.2, .6)); K.box('stair', (2.4, 3.0, 2.3), box, .02, loc=(*q, h + 1.15), rot=(0, 0, a))
            if i % 3: q = at(g.uniform(-.7, .7), g.uniform(-.6, 0)); o = K.add('tk', me1.data, loc=(*q, h + .5)); o.data = me1.data; K.box('stand', (1.2, 1.2, .5), box, .01, loc=(*q, h + .25), rot=(0, 0, a))
            if i % 2 and i < 200: q = at(g.uniform(-.8, .8), g.uniform(-.8, .8)); K.add('dish', dish.data, loc=(*q, h + 1.15), rot=(1.0, 0, 2.3))
        me1.hide_render = dish.hide_render = True; s.near = near; s.one = t.nodes['one']; s.details(near[:70])
        gr = K.mat('road', '#3a3530', .7); K.box('ground', (half * 3.2, half * 3.2, .2), gr, 0, loc=(0, half * .5, -.4))
        # lamps in the streets: warm pools of light between the houses
        s.lamps = []; gl = K.mat('lampg', '#ffb765', .4, emit=9.); s.lg = gl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; bulb = K.lathe('bulb', [(0, -.09), (.08, -.05), (.10, .03), (0, .10)], gl, 10); bulb.hide_render = True; pole = K.mat('pole', '#2a2a2a', .5)
        cand = [(g.uniform(-half * .8, half * .8), g.uniform(-20, half * 1.1)) for _ in range(5000)]; free = lambda x, y, p: all(abs((x - r[0]) * math.cos(r[5]) + (y - r[1]) * math.sin(r[5])) > r[2] / 2 + p or abs(-(x - r[0]) * math.sin(r[5]) + (y - r[1]) * math.cos(r[5])) > r[3] / 2 + p for r in s.roofs); P = []
        for x, y in cand:
            if len(P) >= 70: break
            if all(math.hypot(x - a, y - b) > 13 for a, b in P) and free(x, y, .6): P.append((x, y))
        for i, (x, y) in enumerate(P): K.add('bulb', bulb.data, loc=(x, y, 5.2)); K.box('post', (.09, .09, 5.6), pole, 0, loc=(x, y, 2.4)); s.lamps.append((K.point((x, y, 4.95), 420., '#ffab5c', .12), 420.)) if i < 46 else None
        old = {o.name for o in bpy.data.objects}; s.mosque(0, 0); e = K.empty('mosque', (mx, my, 0)); e.scale = (1.4,) * 3
        for o in list(bpy.data.objects):
            if o.name not in old and o is not e and o.parent is None: o.parent = e
    def face(s, r, n, f, out=0., up=0.):
        """where window n of floor f sits in the front of a house"""
        x, y, w, d, h, a = r; m = round(w / WIN); u = ((n + .5) / m - .5) * w; v = -d / 2 - out; return (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), f * FL + .57 * FL + up)
    def awake(s, r=None, n=0, f=0): s.one.inputs[0].default_value, s.one.inputs[1].default_value, s.one.inputs[2].default_value = (n, f, s.roofs.index(r)) if r else (-99, 0, 0)
    def details(s, houses):
        """what makes a front a home: sills, shutters, air boxes, balconies with plants, a pipe"""
        from kit3d import prop; K, g = s.K, np.random.default_rng(9); hid = []
        def one(o): o.hide_render = True; hid.append(o); return o.data
        sill = one(K.box('sill', (1.32, .20, .07), K.mat('sillm', '#b7a78d', .8), .01)); sh = [one(K.box('shut', (.54, .04, 1.50), K.mat(f'shm{i}', c, .7), .01)) for i, c in enumerate(('#2f5a4c', '#6b3a24', '#39566f', '#7d6a45'))]; ac = one(K.box('ac', (.84, .34, .58), K.mat('acm', '#cfcbc0', .5), .03)); fan = one(K.lathe('fan', [(0, .0), (.20, .0), (.22, .02), (.22, .0)], K.mat('fanm', '#3a3a38', .6), 24)); slab = one(K.box('slab', (2.0, 1.0, .12), K.mat('sillm', '#b7a78d', .8), .02)); rail = one(K.box('rail', (2.0, .04, .04), K.mat('railm', '#22201c', .5), .01)); bar = one(K.box('bar', (.02, .02, .92), K.mat('railm', '#22201c', .5), 0)); pipe = one(K.box('pipe', (.10, .10, 1.), K.mat('pipem', '#8b8172', .7), .02)); pl = [m for m in (prop(K, q) for q in ('potted_plant_01', 'periwinkle_plant')) if m]
        for i, r in enumerate(houses):
            a = r[5]; m = round(r[2] / WIN); R = (0, 0, a); c = i % 4; put = lambda d, p, rot=R: K.add('d', d, loc=p, rot=rot); q = s.face(r, 0, 0, .07); e = lambda n, f, du, out, up: (lambda p: (p[0] + du * math.cos(a), p[1] + du * math.sin(a), p[2]))(s.face(r, n, f, out, up)); o = put(pipe, e(0, 0, -WIN * .42, .08, 0)); o.scale = (1, 1, r[4]); o.location.z = r[4] / 2
            for f in range(int(r[4] / FL + .1)):
                for n in range(m):
                    put(sill, e(n, f, 0, .06, -.80)); z = g.random()
                    if c != 1: op = g.uniform(.05, .9); [put(sh[c], e(n, f, k * (.58 + .27 * math.cos(op)), .04 + .27 * math.sin(op), .0), (0, 0, a - k * op)) for k in (-1, 1)]
                    if z < .22: put(ac, e(n, f, .75 if n < m - 1 else -.75, .22, -1.28)); put(fan, e(n, f, .75 if n < m - 1 else -.75, .40, -1.28), (math.pi / 2, 0, a))
                    elif z < .40 and f: put(slab, e(n, f, 0, .5, -.92)); put(rail, e(n, f, 0, .98, .06)); [put(bar, e(n, f, k, .98, -.40)) for k in np.linspace(-.97, .97, 13)]; [put(rail, e(n, f, k * .98, .5, .06), (0, 0, a + math.pi / 2)).__setattr__('scale', (.5, 1, 1)) for k in (-1, 1)]; pl and put(pl[i % len(pl)], e(n, f, .6, .55, -.86)).__setattr__('scale', (.6 / max(pl[i % len(pl)]['size']),) * 3)
    def mosque(s, x, y):
        K = s.K; st = K.mat('mstone', '#d9c9ae', .8); h = 8.5; s.mz = 0; K.box('hall', (22, 20, h), st, .05, loc=(x, y, h / 2)); [K.box('merl', (.7, .4, .9), st, .05, loc=(x + a, y - 10, h + .4)) for a in np.arange(-10.3, 10.4, 1.47)]; [K.box('merl', (.4, .7, .9), st, .05, loc=(x + q * 11, y + a, h + .4)) for a in np.arange(-9.3, 9.4, 1.47) for q in (-1, 1)]
        d = K.lathe('dome', [(5.2 * math.cos(a) * (1 + .06 * math.sin(3 * a)), 5.5 * math.sin(a)) for a in np.linspace(0, 1.45, 30)] + [(.34, 5.9), (.16, 6.4), (.2, 6.6), (.04, 7.1), (0, 7.3)], K.mat('domem', '#6fa79a', .45), 90); d.location = (x, y + 1, h + 2.); K.lathe('drum', [(5.4, -2.2), (5.4, 0), (5.1, .03)], st, 90).location = (x, y + 1, h + 2.)
        m = K.lathe('minaret', [(1.6, 0), (1.6, 17.0), (1.85, 17.3), (2.4, 18.0), (2.4, 18.3), (2.3, 18.32), (2.3, 19.2), (2.22, 19.2), (2.22, 18.35), (1.25, 18.35), (1.2, 23.4), (1.55, 23.8), (1.55, 24.0), (1.25, 24.05), (.95, 25.2), (.38, 26.6), (.07, 27.4), (.05, 28.4), (0, 28.4)], st, 60); m.location = (x + 9., y - 8., 0)
        s.ml = [(K.area((x - 2, y - 13, h + 1.6), (x, y + 1, h + 5.), 2.4, 2600, '#ffd3a0'), 2600), (K.area((x + 4.6, y - 11.5, 9.), (x + 9, y - 8, 20.), 1.6, 3200, '#ffbd78'), 3200)] + [(K.point((x + 9 + 1.85 * math.cos(a), y - 8 + 1.85 * math.sin(a), 18.7), 80, '#ffb860', .12), 80) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
        gm = K.mat('archl', '#ffc983', .6, emit=2.2); s.ag = gm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for a in np.linspace(-8, 8, 6):
            for f in range(9): z = 3.6 + f * .28; w = 1.5 * math.sqrt(max(0, 1 - (f / 9.) ** 1.7)); K.box('win', (max(.1, w), .06, .29), gm, 0, loc=(x + a, y - 10.02, z + .6))
            K.box('win', (1.5, .06, 2.2), gm, 0, loc=(x + a, y - 10.02, 2.95))
    def set(s, lit, street=1., mosque=1.):
        s.v.outputs[0].default_value = lit; s.lg.default_value = 9. * street; s.ag.default_value = 2.2 * mosque
        for o, e in s.lamps: o.data.energy = e * street; o.hide_render = street < .01
        for o, e in s.ml: o.data.energy = e * mosque * .55; o.hide_render = mosque < .01
