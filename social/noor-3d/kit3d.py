"""Small Blender helpers for the Noor 3D formats (Cycles on CPU, everything made here, no downloaded assets)."""
import math, os
import numpy as np
def ease(a, b, t): x = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a); return x * x * x * (x * (6 * x - 15) + 10)
def out(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return 1 - (1 - x) ** 4
def mix(a, b, k): return a + (b - a) * k
def lin(h): h = h.lstrip('#'); return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1.,)
class Kit:
    def __init__(k, bpy): k.b = bpy; k.D = bpy.data; k.C = bpy.context.scene.collection
    def mat(k, name, col, rough=.5, metal=0, bump=None, emit=0, tex=None, haze=None, **kw):
        """bump: (scale, strength, distance) of a noise; tex: fn(nodes, links, bsdf); haze: (near, far, colour, most) mixes to a glow with distance from the camera"""
        m = k.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; p.inputs['Base Color'].default_value = lin(col) if isinstance(col, str) else col
        p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
        for a, v in kw.items(): p.inputs[a.replace('_', ' ')].default_value = v
        if emit: p.inputs['Emission Color'].default_value = p.inputs['Base Color'].default_value; p.inputs['Emission Strength'].default_value = emit
        if bump: t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bump[0]; t.inputs['Detail'].default_value = 8; q = n.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump[1]; q.inputs['Distance'].default_value = bump[2]; c = n.new('ShaderNodeTexCoord'); l.new(c.outputs['Object'], t.inputs['Vector']); l.new(t.outputs['Fac'], q.inputs['Height']); l.new(q.outputs['Normal'], p.inputs['Normal'])
        if tex: tex(n, l, p)
        if haze:
            a, z, c, most = haze; d = n.new('ShaderNodeCameraData'); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = a; r.inputs['From Max'].default_value = z; r.inputs['To Max'].default_value = most; e = n.new('ShaderNodeEmission'); e.inputs['Color'].default_value = lin(c); x = n.new('ShaderNodeMixShader')
            l.new(d.outputs['View Distance'], r.inputs['Value']); l.new(r.outputs['Result'], x.inputs[0]); l.new(p.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs['Surface']); m['haze'] = 1; m.node_tree.nodes[e.name].name = 'HAZE'
        return m
    def add(k, name, data, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), par=None):
        o = k.D.objects.new(name, data); k.C.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = par
        if mat and data is not None and not data.materials: data.materials.append(mat)
        return o
    def empty(k, name='e', loc=(0, 0, 0), par=None): return k.add(name, None, loc=loc, par=par)
    def mesh(k, name, v, f, mat=None, smooth=True, **kw):
        m = k.D.meshes.new(name); m.from_pydata([tuple(map(float, x)) for x in v], [], [tuple(map(int, x)) for x in f]); m.update()
        if smooth: m.shade_smooth()
        return k.add(name, m, mat, **kw)
    def grid(k, name, X, Y, Z, mat=None, **kw):  # a height field, fast
        h, w = Z.shape; m = k.D.meshes.new(name); m.vertices.add(h * w); m.vertices.foreach_set('co', np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)); i = np.arange(h * w).reshape(h, w); q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); n = len(q)
        m.loops.add(n * 4); m.loops.foreach_set('vertex_index', q.reshape(-1)); m.polygons.add(n); m.polygons.foreach_set('loop_start', np.arange(n) * 4); m.update(calc_edges=True); m.shade_smooth(); return k.add(name, m, mat, **kw)
    def box(k, name, size, mat=None, bevel=.01, **kw):
        import bmesh; m = k.D.meshes.new(name); b = bmesh.new(); bmesh.ops.create_cube(b, size=1)
        for v in b.verts: v.co = [v.co[i] * size[i] for i in range(3)]
        b.to_mesh(m); b.free(); o = k.add(name, m, mat, **kw)
        if bevel: q = o.modifiers.new('b', 'BEVEL'); q.width = bevel; q.segments = 3
        return o
    def lathe(k, name, prof, mat=None, seg=128, **kw):  # (r, z) points turned around z
        v, f = [], []; n = len(prof)
        for i in range(seg):
            a = 2 * math.pi * i / seg; v += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
        for i in range(seg):
            for j in range(n - 1): f.append((i * n + j, ((i + 1) % seg) * n + j, ((i + 1) % seg) * n + j + 1, i * n + j + 1))
        o = k.mesh(name, v, f, mat, **kw); q = o.modifiers.new('e', 'EDGE_SPLIT'); q.split_angle = math.radians(35); return o
    def flame(k, name, h=.042, r=.0076, core=11, **kw):  # a flame seen from near: pale inside, orange at its edge, thin and blue where it leaves the wick
        t = np.linspace(0, 1, 40); q = t ** .55 * (1 - t) ** 1.05; q *= r / q.max(); m = k.mat(name, '#ff9d3c', 1); n, l = m.node_tree.nodes, m.node_tree.links; N = lambda ty: n.new('ShaderNode' + ty)
        w = N('LayerWeight'); w.inputs[0].default_value = .5; c = N('ValToRGB'); e = c.color_ramp.elements; e[0].color = lin('#ffe9b8'); e[1].position = .85; e[1].color = lin('#ff7a1c'); e.new(.45).color = lin('#ffc25e'); l.new(w.outputs['Facing'], c.inputs[0])
        g = N('MapRange'); g.inputs['From Max'].default_value = .8; g.inputs['To Min'].default_value = core; g.inputs['To Max'].default_value = core * .3; l.new(w.outputs['Facing'], g.inputs[0]); x = N('TexCoord'); z = N('SeparateXYZ'); l.new(x.outputs['Generated'], z.inputs[0])
        b = N('MapRange'); b.interpolation_type = 'SMOOTHSTEP'; b.inputs['From Min'].default_value = .02; b.inputs['From Max'].default_value = .30; l.new(z.outputs['Z'], b.inputs[0]); mx = N('Mix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = lin('#3f6fd0'); l.new(b.outputs[0], mx.inputs[0]); l.new(c.outputs[0], mx.inputs[7])
        em = N('Emission'); l.new(mx.outputs[2], em.inputs[0]); st = N('Math'); st.operation = 'MULTIPLY'; l.new(g.outputs[0], st.inputs[0]); l.new(b.outputs[0], st.inputs[1]); l.new(st.outputs[0], em.inputs[1])
        a = N('MapRange'); a.interpolation_type = 'SMOOTHSTEP'; a.inputs['From Min'].default_value = .55; a.inputs['From Max'].default_value = .98; l.new(w.outputs['Facing'], a.inputs[0]); a2 = N('MapRange'); a2.inputs['From Max'].default_value = .25; a2.inputs['To Min'].default_value = .75; a2.inputs['To Max'].default_value = 0; l.new(z.outputs['Z'], a2.inputs[0]); mxx = N('Math'); mxx.operation = 'MAXIMUM'; l.new(a.outputs[0], mxx.inputs[0]); l.new(a2.outputs[0], mxx.inputs[1])
        tr = N('BsdfTransparent'); ms = N('MixShader'); l.new(mxx.outputs[0], ms.inputs[0]); l.new(em.outputs[0], ms.inputs[1]); l.new(tr.outputs[0], ms.inputs[2]); l.new(ms.outputs[0], n['Material Output'].inputs['Surface'])
        o = k.lathe(name, list(zip(q, h * t)), m, 48, **kw); o.modifiers.clear(); return o
    def siraj(k, name='siraj', par=None, col='#70421f', **kw):
        """An old open oil lamp: a small clay bowl whose rim is pinched into a lip, oil in it, a wick lying in the lip. Its wick ends at (.0715, 0, .0375): the flame stands there."""
        ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); th = np.linspace(0, 2 * math.pi, 121)
        def turn(prof):
            t = np.linspace(0, 1, len(prof)); q = np.linspace(0, 1, len(prof) * 5); r, z = (np.interp(q, t, [p[i] for p in prof]) for i in (0, 1)); h = np.hanning(7); h /= h.sum(); r, z = (np.convolve(np.pad(v, 3, 'edge'), h, 'valid') for v in (r, z)); r[0] = max(r[0], 0); R, T = np.meshgrid(r, th); Z = np.meshgrid(z, th)[0]; w, c = ss(.004, .028, Z), np.cos(T); g = ss(.50, .99, c)
            return R * np.cos(T) + .027 * w * g, R * np.sin(T) * (1 - .70 * w * ss(.25, .96, c)), Z + .003 * w * g
        clay = k.mat(name + 'c', col, .82, bump=(90, .5, .0012)); o = [k.grid(name, *turn([(0, 0), (.022, 0), (.027, .002), (.036, .009), (.0435, .019), (.0470, .029), (.0462, .0318), (.0436, .0300), (.0395, .020), (.031, .0115), (.016, .008), (0, .0075)]), clay, par=par, **kw), k.grid(name + 'o', *turn([(0, .0190), (.012, .0190), (.025, .0190), (.0375, .0190)]), k.mat(name + 'oil', '#3a2408', .06, Coat_Weight=1.), par=par, **kw)]
        q = np.linspace(0, 1, 26); C = np.stack([.012 + .0595 * q, .003 * np.sin(q * 5) * (1 - q), .0205 + .0105 * q + .0065 * ss(.82, 1, q)], 1); a = np.linspace(0, 2 * math.pi, 9); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.cross(T, (0, 1, 0)); N /= np.linalg.norm(N, axis=1)[:, None]; B = np.cross(T, N); P = C[:, None] + .0021 * (N[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]); o.append(k.grid(name + 'w', P[..., 0], P[..., 1], P[..., 2], k.mat(name + 'wk', '#8a7455', .95), par=par, **kw)); o.append(k.lathe(name + 'e', [(0, 0), (.0021, 0), (.0015, .0045), (0, .005)], k.mat(name + 'wb', '#17100a', .95), 10, loc=(.0713, 0, .0365), par=par, **kw)); return o
    def flat(k, name, loops, thick, bevel, mat=None, **kw):  # filled 2D outlines with holes, given a thickness
        c = k.D.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = thick / 2; c.bevel_depth = bevel; c.bevel_resolution = 2
        for L in loops:
            s = c.splines.new('POLY'); s.points.add(len(L) - 1); s.use_cyclic_u = True
            for p, q in zip(s.points, L): p.co = (q[0], q[1], 0, 1)
        return k.add(name, c, mat, **kw)
    def area(k, loc, to, size, power, col='#ffffff', sy=None):
        import mathutils; L = k.D.lights.new('a', 'AREA'); L.energy = power; L.color = lin(col)[:3]; L.size = size
        if sy: L.shape = 'RECTANGLE'; L.size_y = sy
        o = k.add('area', L, loc=loc); o.rotation_euler = (mathutils.Vector(to) - mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
    def point(k, loc, power, col='#ffb45e', r=.05, par=None): L = k.D.lights.new('p', 'POINT'); L.energy = power; L.color = lin(col)[:3]; L.shadow_soft_size = r; return k.add('point', L, loc=loc, par=par)
    def sun(k, to, power, col='#ffffff', ang=.01): import mathutils; L = k.D.lights.new('s', 'SUN'); L.energy = power; L.color = lin(col)[:3]; L.angle = ang; o = k.add('sun', L); o.rotation_euler = mathutils.Vector(to).to_track_quat('-Z', 'Y').to_euler(); return o
    def cam(k, lens=50, fstop=0):
        c = k.D.cameras.new('c'); c.lens = lens; c.sensor_fit = 'HORIZONTAL'; c.clip_end = 20000; c.clip_start = .005; o = k.add('cam', c); k.b.context.scene.camera = o
        if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop
        return o
    def look(k, o, loc, to, roll=0, focus=None, lens=None, up=(0, 0, 1)):
        import mathutils; l, t = mathutils.Vector(loc), mathutils.Vector(to); o.location = l; f = (t - l).normalized(); u = mathutils.Vector(up); r = f.cross(u).normalized(); m = mathutils.Matrix((r, r.cross(f), -f)).transposed(); q = m.to_quaternion(); o.rotation_euler = (q @ mathutils.Quaternion((0, 0, 1), roll)).to_euler(); o.data.dof.focus_distance = (mathutils.Vector(focus) - l).length if focus else (t - l).length
        if lens: o.data.lens = lens
    def world(k, col, power=1.):
        w = k.D.worlds.new('w'); k.b.context.scene.world = w; w.use_nodes = True; n = w.node_tree.nodes['Background']; n.inputs[0].default_value = lin(col); n.inputs[1].default_value = power; return w
    def image(k, arr, name='i', data=False):  # HxWx3 uint8, top row first
        h, w = arr.shape[:2]; i = k.D.images.new(name, w, h); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; a = np.ones((h, w, 4), np.float32); a[..., :3] = arr[::-1].reshape(h, w, -1) / 255.; i.pixels.foreach_set(a.reshape(-1)); i.update(); i.pack(); return i
def tile(K, name, tex, size, tint='#ffffff', rough=None, bump=1., coat=0, sat=1.):
    """A photographed surface (assets/<tex>) laid on from three sides, size metres a tile."""
    A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', tex)
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / size,) * 3; l.new(c.outputs['Object'], m.inputs[0])
        def im(k):
            q = os.path.join(A, k + '.jpg')
            if not os.path.exists(q): return None
            x = n.new('ShaderNodeTexImage'); x.image = K.D.images.load(q, check_existing=True); x.projection = 'BOX'; x.projection_blend = .2; l.new(m.outputs[0], x.inputs[0])
            if k != 'diff': x.image.colorspace_settings.name = 'Non-Color'
            return x
        d, h, r = im('diff'), im('disp'), im('rough'); a = n.new('ShaderNodeMix'); a.data_type = 'RGBA'; a.blend_type = 'MULTIPLY'; a.inputs[0].default_value = 1; a.inputs[7].default_value = lin(tint); u = n.new('ShaderNodeHueSaturation'); u.inputs['Saturation'].default_value = sat; l.new(d.outputs[0], u.inputs['Color']); l.new(u.outputs[0], a.inputs[6]); l.new(a.outputs[2], p.inputs['Base Color'])
        if h: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = min(1, bump); b.inputs['Distance'].default_value = size * .012 * bump; l.new(h.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
        if r and rough is None: l.new(r.outputs[0], p.inputs['Roughness'])
    return K.mat(name, '#ffffff', rough if rough is not None else .6, tex=f, Coat_Weight=coat)
_kept = {}
def prop(K, name):
    """One import for each object, however often it is asked for."""
    q = _kept.get(name)
    try:
        if q is not None and K.D.meshes.get(q.name) == q: return q
    except ReferenceError: pass
    _kept[name] = _prop(K, name); return _kept[name]
def _prop(K, name):
    """A photoscanned or hand-made CC0 object from assets/, one mesh, standing on z = 0, in metres. None when it is not there."""
    name, _, one = name.partition(':'); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', name, name + '.gltf'); b = K.b  # 'plants:a' takes only the piece whose name ends in _a
    if not os.path.exists(A) or not os.path.exists(A[:-4] + 'bin'): print('missing', name); return None
    old = set(K.D.objects); b.ops.import_scene.gltf(filepath=A); new = [o for o in K.D.objects if o not in old]; ms = [o for o in new if o.type == 'MESH' and (not one or o.name.endswith('_' + one))]
    b.context.view_layer.update(); b.ops.object.select_all(action='DESELECT')
    for o in ms: w = o.matrix_world.copy(); o.parent = None; o.data = o.data.copy(); o.data.transform(w); o.matrix_world.identity(); o.select_set(True)
    b.context.view_layer.objects.active = ms[0]
    if len(ms) > 1: b.ops.object.join()
    o = b.context.view_layer.objects.active; me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); lo, hi = v.min(0), v.max(0); v -= [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]; me.vertices.foreach_set('co', v.reshape(-1)); me.update(); me['size'] = [float(x) for x in hi - lo]; print('prop', name, [round(float(x), 2) for x in hi - lo], len(v))
    for q in list(K.D.objects):
        if q not in old: K.D.objects.remove(q)
    return me
def noise(X, Y, seed=0, oct=6, gain=.5, lac=2.03, ridge=False):
    """Smooth value noise in octaves; ridge gives sharp crests, as weathered rock has."""
    r = np.random.default_rng(seed); s = np.zeros_like(X, float); a = 1.; f = 1.; tot = 0; w = 1.
    for o in range(oct):
        T = r.random((256, 256)); x, y = X * f + o * 17.3, Y * f + o * 9.1; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; u = u * u * u * (u * (6 * u - 15) + 10); v = v * v * v * (v * (6 * v - 15) + 10); g = lambda p, q: T[(j + q) % 256, (i + p) % 256]
        n = (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v
        if ridge: n = 1 - np.abs(2 * n - 1); n = n * n * w; w = np.clip(n * 1.8, 0, 1)
        s += a * n; tot += a; a *= gain; f *= lac
    return s / tot
