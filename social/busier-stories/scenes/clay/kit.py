"""Clay kit for the cereal scene: maths, easing, geometry builders and materials (bpy 5.3, Cycles CPU).
Builds on the studio's first clay film (proto/p10-clay/blender.py): its sweep, tube, sphere and paper helpers are reused."""
import importlib.util, math, os, zlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
_spec = importlib.util.spec_from_file_location('p10lib', os.path.join(ROOT, 'proto', 'p10-clay', 'blender.py'))
P10 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P10)
srgb, sock, catmull, round_caps, sweep, mesh_obj, uv_sphere, tube, lid_mesh, empty, paper, _mat, _camera_branch = (
    P10.srgb, P10.sock, P10.catmull, P10.round_caps, P10.sweep, P10.mesh_obj, P10.uv_sphere, P10.tube, P10.lid_mesh, P10.empty,
    P10.paper, P10._mat, P10._camera_branch)

D = math.radians
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def smooth(a, b, x):
    u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u)

def ease(u, k='s'):
    u = clamp(u)
    if k == 'l': return u
    if k == 's': return u * u * (3 - 2 * u)
    if k == 'o': return 1 - (1 - u) ** 3
    if k == 'i': return u * u
    if k == 'I': return u ** 3
    if k == 'h': return 0.0 if u < 1 else 1.0
    if k == 'b':                                   # back-out: overshoot ~10 %, then settle (clay snap)
        c = 1.70158; v = u - 1; return 1 + (c + 1) * v ** 3 + c * v * v
    if k == 'B':                                   # bigger overshoot
        c = 2.9; v = u - 1; return 1 + (c + 1) * v ** 3 + c * v * v
    if k == 'a':                                   # anticipation: dips back first, then goes
        c = 1.70158; return (c + 1) * u ** 3 - c * u * u
    raise ValueError(k)

def lerp(a, b, u):
    if isinstance(a, (tuple, list)): return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u

def ev(keys, t):
    """keys = [(time_s, value[, ease into this key]), ...]; values are numbers or tuples."""
    if t <= keys[0][0]: return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            e = k1[2] if len(k1) > 2 else 's'
            return lerp(k0[1], k1[1], ease((t - k0[0]) / max(1e-9, k1[0] - k0[0]), e))
    return keys[-1][1]

def jit(p, tag, amp=1.0):
    """Deterministic per-pose jitter in [-amp, amp]."""
    h = zlib.crc32(f'{p}|{tag}'.encode()) & 0xffffffff
    return (h / 4294967295.0 * 2.0 - 1.0) * amp

def rnd01(*tag):
    return (zlib.crc32('|'.join(str(x) for x in tag).encode()) & 0xffffffff) / 4294967295.0

# ------------------------------------------------------------------------------------------------ geometry
def box_obj(bpy, name, size, mat, coll, bevel=0.0, seg=2, noise_amp=0.0, noise_freq=40.0, seed=0, smooth_shade=True):
    """Rounded box centred on its origin (size = full extents)."""
    import bmesh
    from mathutils import Vector, noise
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=bevel, segments=seg, profile=0.5, affect='EDGES')
    if noise_amp > 0:
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
        off = Vector((seed * 3.17, seed * 1.31, seed * 2.03)); bm.normal_update()
        for v in bm.verts: v.co += v.normal * noise_amp * noise.noise(v.co * noise_freq + off)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth_shade:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.update()
    if mat is not None: me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    if smooth_shade and bevel > 0:
        try:
            md = ob.modifiers.new('wn', 'WEIGHTED_NORMAL'); md.keep_sharp = True
        except Exception: pass
    return ob

def quad_obj(bpy, name, w, h, mat, coll, nx=1, nz=1, bend=None):
    """A sheet in the XZ plane facing -Y, centred, UV 0..1 (u along +X, v along +Z). bend(u, v) -> y offset."""
    V, F, UV = [], [], []
    for j in range(nz + 1):
        for i in range(nx + 1):
            u, v = i / nx, j / nz
            V.append(((u - 0.5) * w, bend(u, v) if bend else 0.0, (v - 0.5) * h)); UV.append((u, v))
    for j in range(nz):
        for i in range(nx):
            a = j * (nx + 1) + i; F.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update()
    uvl = me.uv_layers.new(name='UVMap')
    for poly in me.polygons:
        for li in poly.loop_indices: uvl.data[li].uv = UV[me.loops[li].vertex_index]
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if mat is not None: me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    return ob

def lathe(bpy, name, profile, mat, coll, seg=40, noise_amp=0.0, noise_freq=60.0, seed=0):
    """Surface of revolution about Z from a profile [(r, z), ...] (bottom to top)."""
    V, F = [], []; n = len(profile)
    for r, z in profile:
        for j in range(seg):
            a = 2 * math.pi * j / seg; V.append((r * math.cos(a), r * math.sin(a), z))
    for k in range(n - 1):
        for j in range(seg):
            a = k * seg + j; b = k * seg + (j + 1) % seg; F.append((a, b, b + seg, a + seg))
    return mesh_obj(bpy, name, V, F, mat, coll, noise_amp, noise_freq, seed)

def torus(bpy, name, R, r, mat, coll, seg=28, ring=12, scale=(1, 1, 1), noise_amp=0.0, seed=0):
    V, F = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(ring):
            b = 2 * math.pi * j / ring
            V.append(((R + r * math.cos(b)) * math.cos(a) * scale[0], (R + r * math.cos(b)) * math.sin(a) * scale[1], r * math.sin(b) * scale[2]))
    for i in range(seg):
        for j in range(ring):
            a = i * ring + j; b = i * ring + (j + 1) % ring; c = ((i + 1) % seg) * ring + (j + 1) % ring; d = ((i + 1) % seg) * ring + j
            F.append((a, d, c, b))
    return mesh_obj(bpy, name, V, F, mat, coll, noise_amp, 90.0, seed)

class ArmTube:
    """A clay sausage arm whose centre line is re-posed every pose (same topology, new vertex positions)."""
    def __init__(self, bpy, name, mat, coll, radii, n=20, ring=14):
        self.n, self.ring = n, ring
        self.r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(radii)), radii)
        V = [(0, 0, 0)] * (n * ring + 2); F = []
        for k in range(n - 1):
            for j in range(ring):
                a = k * ring + j; b = k * ring + (j + 1) % ring; F.append((a, b, b + ring, a + ring))
        c0, c1 = n * ring, n * ring + 1
        F += [(c0, (j + 1) % ring, j) for j in range(ring)]
        base = (n - 1) * ring
        F += [(c1, base + j, base + (j + 1) % ring) for j in range(ring)]
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update()
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat)
        self.ob = bpy.data.objects.new(name, me); coll.objects.link(self.ob); self.me = me

    def pose(self, S, E, H, stretch_r=1.0):
        """Shoulder S, elbow E, wrist H (world): a quadratic Bezier whose middle passes through E."""
        S, E, H = np.asarray(S, float), np.asarray(E, float), np.asarray(H, float)
        Cc = 2 * E - 0.5 * (S + H)
        u = np.linspace(0, 1, self.n)[:, None]
        C = (1 - u) ** 2 * S + 2 * u * (1 - u) * Cc + u ** 2 * H
        T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
        ref = np.array([0.0, 0.0, 1.0]) if abs(T[0][2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        N = np.cross(T[0], ref); N /= np.linalg.norm(N)
        co = np.zeros((self.n * self.ring + 2, 3))
        ph = 2 * math.pi * np.arange(self.ring) / self.ring
        for k in range(self.n):
            if k:                                    # parallel transport: no twist flips between poses
                N = N - T[k] * np.dot(N, T[k]); N /= np.linalg.norm(N)
            Bn = np.cross(T[k], N)
            co[k * self.ring:(k + 1) * self.ring] = C[k] + self.r[k] * stretch_r * (np.cos(ph)[:, None] * N + np.sin(ph)[:, None] * Bn)
        co[-2] = C[0] - T[0] * self.r[0] * 0.6; co[-1] = C[-1] + T[-1] * self.r[-1] * 0.5
        self.me.vertices.foreach_set('co', co.ravel()); self.me.update()
        return T[-1]

def ik_elbow(S, H, l1, l2, pole):
    """Two-bone IK: elbow position and the stretch factor (clay arms stretch a little when the reach is long)."""
    S, H, pole = np.asarray(S, float), np.asarray(H, float), np.asarray(pole, float)
    d = H - S; dist = float(np.linalg.norm(d)); dn = d / max(1e-9, dist)
    reach = l1 + l2
    if dist >= reach * 0.985:
        k = dist / (reach * 0.985); l1 *= k; l2 *= k
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * max(1e-9, dist))
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    pp = pole - dn * np.dot(pole, dn); n = np.linalg.norm(pp)
    pp = pp / n if n > 1e-6 else np.array([0.0, 0.0, -1.0])
    return S + dn * a + pp * h

# ------------------------------------------------------------------------------------------------ materials
def clay(bpy, name, col, col2=None, rough=0.52, sss=0.28, bump=0.22, seed=0.0, finger=1.0, sss_scale=0.010, boil=None):
    """Plasticine: subsurface scattering, thumb-worked lumps, pressed dents, fingerprint ridges in patches, fine tooth.
    boil: a shared Value node name; when given, the fine marks shift a little each time the animator touches the puppet."""
    m, N, L, p, out = _mat(bpy, name)
    tc = N.new('ShaderNodeTexCoord')
    mp0 = N.new('ShaderNodeMapping'); mp0.inputs['Location'].default_value = (seed * 1.37, seed * 0.71, seed * 2.11)
    L.new(tc.outputs['Object'], mp0.inputs['Vector'])
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 70.0; n1.inputs['Detail'].default_value = 1.5; n1.inputs['Roughness'].default_value = 0.55
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, 4.0)
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 34.0; n2.inputs['Detail'].default_value = 0.0
    n3 = N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 520.0; n3.inputs['Detail'].default_value = 0.0
    L.new(mp0.outputs['Vector'], n1.inputs['Vector']); L.new(mp0.outputs['Vector'], mp.inputs['Vector'])
    L.new(mp.outputs['Vector'], n2.inputs['Vector']); L.new(mp0.outputs['Vector'], n3.inputs['Vector'])
    if boil is not None:
        for nn in (n1, n3):
            nn.noise_dimensions = '4D'; nn.inputs['W'].default_value = 0.0
        m['kf_boil'] = True
    dent = N.new('ShaderNodeMapRange'); dent.inputs['From Min'].default_value = 0.58; dent.inputs['From Max'].default_value = 0.72
    L.new(n2.outputs['Fac'], dent.inputs['Value'])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(n3.outputs['Fac'], a.inputs[0]); a.inputs[1].default_value = 0.16; L.new(n1.outputs['Fac'], a.inputs[2])
    b = N.new('ShaderNodeMath'); b.operation = 'MULTIPLY_ADD'; L.new(dent.outputs['Result'], b.inputs[0]); b.inputs[1].default_value = -0.40; L.new(a.outputs['Value'], b.inputs[2])
    h_out = b.outputs['Value']
    if finger > 0:                                  # fingerprint ridges: distorted rings, only inside soft patches
        wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'RINGS'; wv.inputs['Scale'].default_value = 300.0
        wv.inputs['Distortion'].default_value = 5.0; wv.inputs['Detail'].default_value = 1.0; wv.inputs['Detail Scale'].default_value = 0.6
        mpw = N.new('ShaderNodeMapping'); mpw.inputs['Location'].default_value = (seed * 0.31 + 0.013, seed * 0.17 + 0.007, 0.011)
        L.new(tc.outputs['Object'], mpw.inputs['Vector']); L.new(mpw.outputs['Vector'], wv.inputs['Vector'])
        nm = N.new('ShaderNodeTexNoise'); nm.inputs['Scale'].default_value = 48.0; nm.inputs['Detail'].default_value = 0.0
        L.new(mp0.outputs['Vector'], nm.inputs['Vector'])
        mk = N.new('ShaderNodeMapRange'); mk.inputs['From Min'].default_value = 0.50; mk.inputs['From Max'].default_value = 0.62
        L.new(nm.outputs['Fac'], mk.inputs['Value'])
        fm = N.new('ShaderNodeMath'); fm.operation = 'MULTIPLY'; L.new(wv.outputs['Fac'], fm.inputs[0]); L.new(mk.outputs['Result'], fm.inputs[1])
        fa = N.new('ShaderNodeMath'); fa.operation = 'MULTIPLY_ADD'; L.new(fm.outputs['Value'], fa.inputs[0]); fa.inputs[1].default_value = 0.20 * finger; L.new(h_out, fa.inputs[2])
        h_out = fa.outputs['Value']
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.008
    L.new(h_out, bp.inputs['Height']); L.new(bp.outputs['Normal'], p.inputs['Normal'])
    c1 = srgb(col); c2 = srgb(col2) if col2 else tuple(x * 0.80 for x in c1[:3]) + (1.0,)
    n4 = N.new('ShaderNodeTexNoise'); n4.inputs['Scale'].default_value = 22.0; n4.inputs['Detail'].default_value = 0.5
    L.new(mp0.outputs['Vector'], n4.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.38; mr.inputs['From Max'].default_value = 0.66
    L.new(n4.outputs['Fac'], mr.inputs['Value'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; sock(mx.inputs, 'A_Color').default_value = c1; sock(mx.inputs, 'B_Color').default_value = c2
    L.new(mr.outputs['Result'], sock(mx.inputs, 'Factor_Float')); L.new(sock(mx.outputs, 'Result_Color'), p.inputs['Base Color'])
    # worked clay is shinier where it was pressed smooth
    rr = N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough - 0.10; rr.inputs['To Max'].default_value = rough + 0.08
    L.new(n1.outputs['Fac'], rr.inputs['Value']); L.new(rr.outputs['Result'], p.inputs['Roughness'])
    p.inputs['Subsurface Weight'].default_value = sss
    p.inputs['Subsurface Radius'].default_value = (1.0, 0.5, 0.35)
    p.inputs['Subsurface Scale'].default_value = sss_scale
    try: p.subsurface_method = 'BURLEY'
    except Exception: pass
    try: p.inputs['Coat Weight'].default_value = 0.12; p.inputs['Coat Roughness'].default_value = 0.35
    except Exception: pass
    _camera_branch(N, L, p, out, {'Base Color': ('link', sock(mx.outputs, 'Result_Color')), 'Roughness': rough})
    return m

def set_boil(bpy, w):
    for m in bpy.data.materials:
        if m.get('kf_boil'):
            for n in m.node_tree.nodes:
                if n.bl_idname == 'ShaderNodeTexNoise' and n.noise_dimensions == '4D': n.inputs['W'].default_value = w

def simple(bpy, name, col, rough=0.5, metallic=0.0, coat=0.0, coat_rough=0.1, bump=0.0, bump_scale=300.0, spec=0.5):
    m, N, L, p, out = _mat(bpy, name)
    p.inputs['Base Color'].default_value = srgb(col); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metallic
    try: p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = coat_rough
    except Exception: pass
    if bump > 0:
        tc = N.new('ShaderNodeTexCoord'); nt = N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value = bump_scale; nt.inputs['Detail'].default_value = 1.0
        L.new(tc.outputs['Object'], nt.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.004
        L.new(nt.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], p.inputs['Normal'])
    return m

def emit(bpy, name, col, strength=1.0):
    m, N, L, p, out = _mat(bpy, name)
    e = N.new('ShaderNodeEmission'); e.inputs['Color'].default_value = srgb(col); e.inputs['Strength'].default_value = strength
    L.new(e.outputs['Emission'], out.inputs['Surface']); m['kf_emit'] = True
    return m

def image_mat(bpy, name, path, rough=0.6, emission=0.0, alpha=False, coat=0.0, tooth=0.04, mix_diffuse=1.0):
    """Printed card / paper / a screen: an image made in code (tex.py), mapped by UV. Returns (material, image node, emission node)."""
    m, N, L, p, out = _mat(bpy, name)
    tx = N.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(path, check_existing=True); tx.extension = 'EXTEND'
    L.new(tx.outputs['Color'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough
    try: p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = 0.25
    except Exception: pass
    em = None
    if emission > 0:
        p.inputs['Base Color'].default_value = (0.01, 0.01, 0.012, 1)
        for lk in list(p.inputs['Base Color'].links): L.remove(lk)
        L.new(tx.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emission
        p.inputs['Roughness'].default_value = 0.12; em = p.inputs['Emission Strength']
    if alpha:
        L.new(tx.outputs['Alpha'], p.inputs['Alpha'])
        try: m.blend_method = 'HASHED'
        except Exception: pass
    if tooth > 0 and emission == 0:
        tc = N.new('ShaderNodeTexCoord'); nt = N.new('ShaderNodeTexNoise'); nt.inputs['Scale'].default_value = 700.0; nt.inputs['Detail'].default_value = 0.0
        L.new(tc.outputs['Object'], nt.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = tooth; bp.inputs['Distance'].default_value = 0.004
        L.new(nt.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], p.inputs['Normal'])
    return m, tx, em

def wood(bpy, name, col, col2, rough=0.45, grain=(1.0, 14.0, 1.0)):
    """Painted balsa table top: long grain streaks, a soft sheen."""
    m, N, L, p, out = _mat(bpy, name)
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = grain
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 9.0; n1.inputs['Detail'].default_value = 3.0; n1.inputs['Roughness'].default_value = 0.6
    n1.inputs['Distortion'].default_value = 0.6
    L.new(mp.outputs['Vector'], n1.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.35; mr.inputs['From Max'].default_value = 0.70
    L.new(n1.outputs['Fac'], mr.inputs['Value'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; sock(mx.inputs, 'A_Color').default_value = srgb(col); sock(mx.inputs, 'B_Color').default_value = srgb(col2)
    L.new(mr.outputs['Result'], sock(mx.inputs, 'Factor_Float')); L.new(sock(mx.outputs, 'Result_Color'), p.inputs['Base Color'])
    rr = N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough - 0.08; rr.inputs['To Max'].default_value = rough + 0.15
    L.new(n1.outputs['Fac'], rr.inputs['Value']); L.new(rr.outputs['Result'], p.inputs['Roughness'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.10; bp.inputs['Distance'].default_value = 0.004
    L.new(n1.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], p.inputs['Normal'])
    _camera_branch(N, L, p, out, {'Base Color': ('link', sock(mx.outputs, 'Result_Color')), 'Roughness': rough})
    return m

def light(bpy, coll, name, kind, loc, target=None, energy=1.0, size=0.1, color=(1, 1, 1), spot=None, spread=None, shape='DISK'):
    from mathutils import Vector
    ld = bpy.data.lights.new(name, type=kind); ld.energy = energy; ld.color = color
    if kind == 'AREA':
        ld.shape = shape; ld.size = size
        if spread is not None:
            try: ld.spread = spread
            except Exception: pass
    elif kind == 'SPOT':
        ld.shadow_soft_size = size; ld.spot_size = spot or 1.2; ld.spot_blend = 0.6
    elif kind == 'POINT':
        ld.shadow_soft_size = size
    ob = bpy.data.objects.new(name, ld); coll.objects.link(ob); ob.location = loc
    if target is not None:
        ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    try: ob.visible_camera = False
    except Exception: pass
    return ob
