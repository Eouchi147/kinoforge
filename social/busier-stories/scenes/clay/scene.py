"""Busier clay stop-motion scene (Blender 5.3 bpy, Cycles CPU).  Units are metres-ish, camera looks along +Y.
Usage: python3 -I scene.py --out DIR [--poses a b | --still FRAME30] [--w 720 --h 1280 --spp 24 --threads 1]
Pose p (0..208) is shown on 30 fps frames 2p and 2p+1 (animated on twos). Every channel is a pure function of p."""
import math, os, sys, zlib, argparse
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, Quaternion

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True); ap.add_argument('--tex', default=None)
ap.add_argument('--poses', nargs=2, type=int); ap.add_argument('--still', type=int)
ap.add_argument('--w', type=int, default=720); ap.add_argument('--h', type=int, default=1280)
ap.add_argument('--spp', type=int, default=24); ap.add_argument('--threads', type=int, default=1)
ap.add_argument('--png', action='store_true'); ap.add_argument('--nosss', action='store_true'); ap.add_argument('--bounces', type=int, default=4)
A = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
TEX = A.tex or os.path.join(A.out, 'tex')
if not os.path.exists(TEX + '/obama.png'):
    os.system(f'python3 -I {HERE}/tex.py {TEX}')

FPS = 30; NPOSE = 209
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'

# ---------------------------------------------------------------- tiny helpers
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def sm(u): u = clamp(u); return u * u * (3 - 2 * u)
def jit(p, tag, amp=1.0):
    h = zlib.crc32(f'{p}|{tag}'.encode()) & 0xffffffff
    return (h / 4294967295.0 * 2 - 1) * amp
def lerpv(a, b, u):
    if isinstance(a, (tuple, list)): return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u
def K(keys, t):
    """keys [(t, v[, ease])]: smooth between keys, 'h' hold-then-snap, 'o' ease out (fast start), 'i' ease in."""
    if t <= keys[0][0]: return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            u = (t - k0[0]) / max(1e-6, k1[0] - k0[0]); e = k1[2] if len(k1) > 2 else 's'
            u = {'s': sm(u), 'l': u, 'o': 1 - (1 - u) ** 3, 'i': u * u * u, 'h': 0.0 if u < 1 else 1.0, 'O': 1 - (1 - u) ** 2}[e]
            return lerpv(k0[1], k1[1], u)
    return keys[-1][1]
def srgb(c):
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0] / 255), f(c[1] / 255), f(c[2] / 255), 1.0)

# ---------------------------------------------------------------- scene / render setup
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; cy = sc.cycles
cy.device = 'CPU'; cy.samples = A.spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.04; cy.adaptive_min_samples = 8
cy.use_denoising = True
try: cy.denoiser = 'OPENIMAGEDENOISE'
except Exception as e: print('denoiser', e)
try: cy.denoising_quality = 'BALANCED'
except Exception: pass
cy.max_bounces = A.bounces; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.caustics_reflective = False; cy.caustics_refractive = False
cy.sample_clamp_indirect = 5.0
sc.render.threads_mode = 'FIXED'; sc.render.threads = A.threads
sc.render.resolution_x = A.w; sc.render.resolution_y = A.h; sc.render.resolution_percentage = 100
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.view_settings.exposure = -0.25
sc.render.image_settings.file_format = 'PNG' if A.png else 'JPEG'; sc.render.image_settings.quality = 96
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True
bg = W.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.02, 0.03, 0.05, 1); bg.inputs[1].default_value = 0.6

N = bpy.data.node_groups  # unused
def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    return m, nt, [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]

def principled(nt, out, col, rough=0.55, sss=0.0, bumpn=None, **kw):
    p = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(p.outputs[0], out.inputs[0])
    if isinstance(col, tuple): p.inputs['Base Color'].default_value = col
    else: nt.links.new(col, p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rough
    if sss and not A.nosss:
        p.inputs['Subsurface Weight'].default_value = sss
        p.inputs['Subsurface Radius'].default_value = (1.0, 0.5, 0.4); p.inputs['Subsurface Scale'].default_value = 0.06
        try: p.subsurface_method = 'BURLEY'
        except Exception: pass
    for k, v in kw.items(): p.inputs[k.replace('_', ' ')].default_value = v
    if bumpn is not None: nt.links.new(bumpn.outputs[0], p.inputs['Normal'])
    return p

MATS = {}
def clay(name, rgb, rough=0.5, sss=0.22, bump=0.25, scale=55.0, var=0.12):
    if name in MATS: return MATS[name]
    m, nt, out = new_mat(name); c = srgb(rgb)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = scale; n1.inputs['Detail'].default_value = 5.0
    nt.links.new(tc.outputs['Object'], n1.inputs['Vector'])
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 7.0; n2.inputs['Detail'].default_value = 2.0
    nt.links.new(tc.outputs['Object'], n2.inputs['Vector'])
    add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
    nt.links.new(n1.outputs['Fac'], add.inputs[0]); nt.links.new(n2.outputs['Fac'], add.inputs[1])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.03
    nt.links.new(add.outputs[0], bp.inputs['Height'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs['A'].default_value = (c[0] * (1 - var), c[1] * (1 - var), c[2] * (1 - var), 1)
    mix.inputs['B'].default_value = (min(1, c[0] * (1 + var)), min(1, c[1] * (1 + var)), min(1, c[2] * (1 + var)), 1)
    nt.links.new(n2.outputs['Fac'], mix.inputs['Factor'])
    principled(nt, out, mix.outputs['Result'], rough, sss, bp, Coat_Weight=0.06, Coat_Roughness=0.4)
    MATS[name] = m; return m

def plain_mat(name, rgb, rough=0.6, **kw):
    if name in MATS: return MATS[name]
    m, nt, out = new_mat(name); principled(nt, out, srgb(rgb), rough, **kw); MATS[name] = m; return m

def emit_mat(name, rgb, strength):
    m, nt, out = new_mat(name); e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = srgb(rgb); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], out.inputs[0]); MATS[name] = m; return m, e

def tex_mat(name, path, rough=0.7, emit=0.0, bump=0.0, sss=0.0):
    m, nt, out = new_mat(name); im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(path); im.image.colorspace_settings.name = 'sRGB'
    im.interpolation = 'Smart'
    p = principled(nt, out, im.outputs['Color'], rough)
    if emit:
        nt.links.new(im.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
    MATS[name] = m; return m, im, p

# ---------------------------------------------------------------- geometry helpers
def sphere_mesh(name='sph', seg=36, rings=18, r=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * r[0], v.co.y * r[1], v.co.z * r[2]))
    for f in bm.faces: f.smooth = True
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return me
UNIT_SPH = sphere_mesh('unit')
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent is not None: o.parent = parent
    return o
def ell(name, mat, r, loc=(0, 0, 0), parent=None, seg=36, rings=18, shared=True):
    me = UNIT_SPH if shared else sphere_mesh(name, seg, rings)
    o = bpy.data.objects.new(name, me); o.scale = r; o.location = loc; o.data.materials.clear() if False else None
    o.data = me
    if not o.material_slots: o.data = me
    o.active_material = mat if False else None
    link(o, parent); o.material_slots  # noqa
    # per-object material via slot link='OBJECT'
    if len(o.material_slots) == 0: o.data.materials.append(None) if me.users > 1 and False else None
    return setmat(o, mat)
def setmat(o, mat):
    if len(o.material_slots) == 0:
        o.data.materials.append(mat)
    else:
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mat
    return o
def ell2(name, mat, r, loc=(0, 0, 0), parent=None):
    """Ellipsoid with scale on the object, shared unit mesh, material per object."""
    o = bpy.data.objects.new(name, UNIT_SPH); o.scale = r; o.location = loc; link(o, parent)
    if len(o.material_slots) == 0: o.data.materials.append(None) if False else None
    o.active_material = None
    # shared mesh has no slots: add one slot on the object, link=OBJECT
    bpy.context.view_layer.objects  # noqa
    return o
def box(name, mat, size, loc=(0, 0, 0), parent=None, bevel=0.03):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); o.location = loc; link(o, parent)
    if bevel:
        b = o.modifiers.new('bv', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    me.materials.append(mat)
    for f in me.polygons: f.use_smooth = False
    return o

def mesh_obj(name, me, mat, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, me); o.location = loc; link(o, parent); me.materials.append(mat); return o

def E(name, mat, r, loc=(0, 0, 0), parent=None):
    """Own sphere mesh (so each ellipsoid gets its own material slot, scale object-level)."""
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v.co) for v in UNIT_SPH.vertices], [], [])  # placeholder replaced below
    bpy.data.meshes.remove(me)
    me = UNIT_SPH.copy(); me.materials.clear(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); o.scale = r; o.location = loc; link(o, parent); return o

def empty(name, parent=None):
    o = bpy.data.objects.new(name, None); link(o, parent); return o

def seg_between(o, p0, p1, r, ext=0.55):
    d = p1 - p0; L = d.length
    o.location = (p0 + p1) / 2
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    o.scale = (r, r, L / 2 + r * ext)

def rotm(pitch=0.0, yaw=0.0, roll=0.0):
    return Euler((pitch, roll, yaw), 'XYZ').to_matrix().to_4x4()   # pitch about X, roll about Y, yaw about Z (applied X then Y then Z)

def ik2(S, T, l1, l2, pole):
    d = T - S; dist = clamp(d.length, 0.08, l1 + l2 - 0.02); dn = d.normalized()
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); h = math.sqrt(max(0.0, l1 * l1 - a * a))
    pv = pole - dn * pole.dot(dn)
    if pv.length < 1e-4: pv = Vector((0, -1, 0))
    pv.normalize(); Tc = S + dn * dist
    return S + dn * a + pv * h, Tc

# ---------------------------------------------------------------- materials
M = {}
M['skinA'] = clay('skinA', (150, 98, 66), 0.5, 0.3)
M['skinB'] = clay('skinB', (232, 176, 140), 0.5, 0.3)
M['hoodie'] = clay('hoodie', (232, 108, 40), 0.62, 0.12, 0.35)
M['shirt'] = clay('shirt', (232, 188, 62), 0.62, 0.12, 0.35)
M['collar'] = clay('collar', (245, 240, 228), 0.6, 0.1)
M['hairA'] = clay('hairA', (34, 26, 24), 0.55, 0.05)
M['hairB'] = clay('hairB', (150, 70, 38), 0.55, 0.08)
M['eye'] = plain_mat('eye', (250, 248, 240), 0.2)
M['pupil'] = plain_mat('pupil', (18, 14, 14), 0.1)
M['brow'] = clay('brow', (40, 28, 24), 0.55, 0.0, 0.1)
M['lipA'] = clay('lipA', (128, 66, 52), 0.5, 0.2, 0.1)
M['lipB'] = clay('lipB', (208, 122, 108), 0.5, 0.2, 0.1)
M['mouth'] = plain_mat('mouth', (50, 12, 14), 0.8)
M['glass'] = plain_mat('glass', (30, 30, 36), 0.35)
M['pants'] = clay('pants', (44, 56, 90), 0.7, 0.05)
M['wood'] = clay('wood', (150, 98, 58), 0.55, 0.05, 0.12, 14.0)
M['chair'] = clay('chair', (106, 66, 70), 0.6, 0.08)
M['wall'] = clay('wall', (54, 88, 98), 0.8, 0.0, 0.18, 9.0, 0.08)
M['trim'] = clay('trim', (232, 224, 205), 0.6, 0.0, 0.1, 20.0)
M['ceramic'] = plain_mat('ceramic', (180, 215, 220), 0.12, Coat_Weight=0.5)
M['milk'] = plain_mat('milk', (245, 240, 230), 0.15)
M['flake'] = clay('flake', (232, 170, 70), 0.55, 0.1, 0.3)
M['red'] = clay('red', (200, 50, 50), 0.6, 0.1); M['blue'] = clay('blue', (50, 84, 170), 0.6, 0.1); M['white'] = clay('white', (240, 240, 235), 0.6, 0.1)
M['metal'] = plain_mat('metal', (120, 120, 126), 0.3, Metallic=0.8)
M['cord'] = plain_mat('cord', (30, 30, 30), 0.5)
M['pencil'] = clay('pencil', (240, 190, 50), 0.5, 0.05)
M['pink'] = clay('pink', (230, 140, 150), 0.6, 0.05)
M['tvbody'] = clay('tvbody', (190, 70, 60), 0.5, 0.1)
M['steam'] = None
M['wallet'] = clay('wallet', (110, 60, 40), 0.55, 0.05, 0.3)
M['book'] = clay('book', (70, 110, 90), 0.6, 0.05)
shade_m, shade_e = None, None

mcl, mclim, mclp = tex_mat('cloth', f'{TEX}/gingham.png', 0.8)
# gingham: tile it via mapping
nt = mcl.node_tree; mp = nt.nodes.new('ShaderNodeMapping'); tcn = nt.nodes.new('ShaderNodeTexCoord')
mp.inputs['Scale'].default_value = (2.2, 1.6, 1); nt.links.new(tcn.outputs['UV'], mp.inputs['Vector']); nt.links.new(mp.outputs[0], mclim.inputs['Vector'])
M['cloth'] = mcl
M['obama'] = tex_mat('obama', f'{TEX}/obama.png', 0.55)[0]
M['mccain'] = tex_mat('mccain', f'{TEX}/mccain.png', 0.55)[0]
M['plain'] = tex_mat('plainbox', f'{TEX}/plain.png', 0.75)[0]
M['cardboard'] = clay('cardboard', (200, 164, 112), 0.8, 0.0, 0.25, 90.0, 0.05)
M['letter'] = tex_mat('letter', f'{TEX}/letter.png', 0.85)[0]
M['paper'] = clay('paper', (244, 240, 226), 0.85, 0.0, 0.1, 120.0, 0.03)
M['tag'] = tex_mat('tag', f'{TEX}/tag.png', 0.7)[0]
padm, padim, padp = tex_mat('pad', f'{TEX}/sketch0.png', 0.85)
M['pad'] = padm
SKETCH = [bpy.data.images.load(f'{TEX}/sketch{k}.png') for k in range(6)]
tvm, tvim, tvp = tex_mat('tvscreen', f'{TEX}/tv0.png', 0.3, emit=1.0)
TVIMG = [bpy.data.images.load(f'{TEX}/tv{k}.png') for k in range(3)]

# ---------------------------------------------------------------- the room
def cube(name, mat, size, loc, bevel=0.0):
    return box(name, mat, size, loc, None, bevel)

# wall with window hole (window centre x=-2.0, z=5.9, 1.7 w, 2.3 h)
WY = 2.5
wx0, wx1, wz0, wz1 = -3.05, -1.35, 4.2, 6.5
cube('wallL', M['wall'], (6.0, 0.3, 14), (wx0 - 3.0, WY, 3.5))
cube('wallR', M['wall'], (30.0, 0.3, 14), (wx1 + 15.0, WY, 3.5))
cube('wallB', M['wall'], (wx1 - wx0, 0.3, wz0 + 5), ((wx0 + wx1) / 2, WY, (wz0 - 5) / 2))
cube('wallT', M['wall'], (wx1 - wx0, 0.3, 6), ((wx0 + wx1) / 2, WY, wz1 + 3))
# wainscot band + trim
cube('wain', M['trim'], (30, 0.12, 0.28), (0, WY - 0.2, 2.65), 0.03)
# window frame
fr = 0.14
cube('fr_l', M['trim'], (fr, 0.34, wz1 - wz0 + 2 * fr), (wx0 - fr / 2 + 0.02, WY - 0.02, (wz0 + wz1) / 2), 0.02)
cube('fr_r', M['trim'], (fr, 0.34, wz1 - wz0 + 2 * fr), (wx1 + fr / 2 - 0.02, WY - 0.02, (wz0 + wz1) / 2), 0.02)
cube('fr_t', M['trim'], (wx1 - wx0 + 2 * fr, 0.34, fr), ((wx0 + wx1) / 2, WY - 0.02, wz1 + fr / 2 - 0.02), 0.02)
cube('fr_b', M['trim'], (wx1 - wx0 + 0.5, 0.5, fr * 1.4), ((wx0 + wx1) / 2, WY - 0.12, wz0 - fr * 0.4), 0.03)
cube('fr_m', M['trim'], (0.07, 0.2, wz1 - wz0), ((wx0 + wx1) / 2, WY + 0.02, (wz0 + wz1) / 2), 0.01)
cube('fr_h', M['trim'], (wx1 - wx0, 0.2, 0.07), ((wx0 + wx1) / 2, WY + 0.02, (wz0 + wz1) / 2 + 0.2), 0.01)
# night backdrop plane + bokeh city lights beyond the window
bk = bpy.data.meshes.new('bk'); bk.from_pydata([(-12, 9, -2), (8, 9, -2), (8, 9, 12), (-12, 9, 12)], [], [(0, 1, 2, 3)])
sky_m, sky_nt, sky_out = new_mat('sky'); g = sky_nt.nodes.new('ShaderNodeTexGradient'); tc = sky_nt.nodes.new('ShaderNodeTexCoord')
sep = sky_nt.nodes.new('ShaderNodeSeparateXYZ'); cr = sky_nt.nodes.new('ShaderNodeValToRGB')
sky_nt.links.new(tc.outputs['Generated'], sep.inputs[0])
sky_nt.links.new(sep.outputs['Z'], cr.inputs[0]); cr.color_ramp.elements[0].color = srgb((26, 28, 62)); cr.color_ramp.elements[1].color = srgb((6, 8, 24))
cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].position = 0.7
em = sky_nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 1.2; sky_nt.links.new(cr.outputs[0], em.inputs[0]); sky_nt.links.new(em.outputs[0], sky_out.inputs[0])
mesh_obj('sky', bk, sky_m)
import random
rr = random.Random(7)
bokeh_mats = []
for k, (rgbc, st) in enumerate([((255, 190, 90), 40), ((255, 230, 160), 55), ((120, 190, 255), 40), ((255, 120, 90), 35)]):
    mm, _e = emit_mat(f'bk{k}', rgbc, st); bokeh_mats.append(mm)
for k in range(70):
    x = rr.uniform(-6.5, 3.5); z = rr.uniform(0.2, 8.5); s = rr.uniform(0.05, 0.14); y = rr.uniform(6.0, 8.5)
    E(f'bokeh{k}', bokeh_mats[k % 4], (s, s, s), (x, y, z))
# building silhouettes
for k in range(9):
    bx = -6.5 + k * 1.05 + rr.uniform(-.2, .2); bh = rr.uniform(2.5, 6.5)
    cube(f'bld{k}', plain_mat(f'bld{k}', (14, 16, 34), 0.9), (0.9, 0.5, bh), (bx, 5.6, bh / 2 - 1.2))
    for w in range(int(bh * 2)):
        if rr.random() < 0.28:
            E(f'bw{k}_{w}', bokeh_mats[(k + w) % 2], (0.045, 0.01, 0.06), (bx + rr.uniform(-.3, .3), 5.3, rr.uniform(-1, bh - 1.5)))
# curtain
cu = clay('curtain', (200, 150, 70), 0.8, 0.05, 0.3, 30.0)
for k in range(4):
    E(f'cur{k}', cu, (0.12, 0.22, 2.2), (wx0 + 0.02 + k * 0.1, WY - 0.3, 5.4))
cube('rod', M['metal'], (2.2, 0.06, 0.06), ((wx0 + wx1) / 2, WY - 0.3, wz1 + 0.35), 0.0)
# floor shadow plane
cube('floor', clay('floor', (60, 42, 40), 0.8, 0.0, 0.2, 10.0), (30, 14, 0.2), (0, 0, -0.9))

# table
cube('table', M['cloth'], (8.5, 4.0, 0.22), (0, -2.3, 1.62), 0.06)
# fix table uv: recompute simple box uv via smart project
bpy.context.view_layer.objects.active = bpy.data.objects['table']
bpy.data.objects['table'].select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode='OBJECT')

# TV on a shelf, right wall
TVX, TVZ = 1.35, 5.0
cube('shelf', M['wood'], (2.1, 0.55, 0.12), (TVX, WY - 0.38, TVZ - 0.84), 0.03)
tvbody = box('tvbody', M['tvbody'], (1.7, 0.7, 1.35), (TVX, WY - 0.5, TVZ), None, 0.12)
scr = bpy.data.meshes.new('scr'); scr.from_pydata([(-0.66, 0, -0.5), (0.66, 0, -0.5), (0.66, 0, 0.5), (-0.66, 0, 0.5)], [], [(0, 1, 2, 3)])
scr.uv_layers.new(name='UVMap')
uv = scr.uv_layers[0].data; uv[0].uv = (0, 0); uv[1].uv = (1, 0); uv[2].uv = (1, 1); uv[3].uv = (0, 1)
mesh_obj('scr', scr, tvm, (TVX, WY - 0.5 - 0.37, TVZ + 0.02))
for s in (-0.55, 0.55): E(f'tvfoot{s}', M['wood'], (0.1, 0.1, 0.1), (TVX + s, WY - 0.5, TVZ - 0.7))
E('ant1', M['metal'], (0.015, 0.015, 0.5), (TVX - 0.1, WY - 0.5, TVZ + 0.95)).rotation_euler = (0, math.radians(30), 0)
E('ant2', M['metal'], (0.015, 0.015, 0.5), (TVX + 0.2, WY - 0.5, TVZ + 0.95)).rotation_euler = (0, math.radians(-25), 0)
for k, kn in enumerate((0.45, 0.2)):
    E(f'knob{k}', M['trim'], (0.07, 0.04, 0.07), (TVX + 0.78, WY - 0.88, TVZ + kn - 0.15))
# bunting garland across the wall
bun = []
cols = [M['red'], M['white'], M['blue']]
for k in range(11):
    x = -1.3 + k * 0.5; z = 6.9 - 0.35 * math.sin((k / 10.0) * math.pi)
    me = bpy.data.meshes.new(f'fl{k}'); me.from_pydata([(-0.17, 0, 0), (0.17, 0, 0), (0, 0, -0.38)], [], [(0, 1, 2)])
    me.materials.append(cols[k % 3]); o = bpy.data.objects.new(f'flag{k}', me); o.location = (x, WY - 0.2, z); link(o); bun.append(o)
    for v in me.vertices: pass
E('bunstring', M['cord'], (2.9, 0.012, 0.012), (1.3, WY - 0.2, 6.8)).rotation_euler = (0, 0, 0)
# pendant lamp (right of centre-left, above table)
LX, LZ = -0.35, 6.3
lamp_cord = E('lampcord', M['cord'], (0.012, 0.012, 3.0), (LX, -0.4, LZ + 3.0))
shade_mat, shade_e = emit_mat('shade', (255, 190, 110), 1.6)
shade = box('shade', plain_mat('shadeouter', (230, 190, 70), 0.6), (0.9, 0.9, 0.5), (LX, -0.4, LZ), None, 0.05)
bulbm, bulbe = emit_mat('bulb', (255, 214, 150), 90)
bulb = E('bulb', bulbm, (0.16, 0.16, 0.16), (LX, -0.4, LZ - 0.25))
# cone shape for the shade: use cone mesh
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=0.62, radius2=0.2, depth=0.55)
me = bpy.data.meshes.new('cone'); bm.to_mesh(me); bm.free()
for f in me.polygons: f.use_smooth = True
bpy.data.objects.remove(shade)
cone = mesh_obj('cone', me, plain_mat('shadecone', (232, 188, 70), 0.55, Coat_Weight=0.2), (LX, -0.4, LZ))
cone.modifiers.new('sol', 'SOLIDIFY').thickness = 0.03

# ---------------------------------------------------------------- lights
def mk_light(name, kind, loc, energy, rgb, size=1.0, rot=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = rgb[:3] if len(rgb) > 3 else rgb
    if kind == 'AREA': ld.size = size
    if kind == 'POINT': ld.shadow_soft_size = size
    o = bpy.data.objects.new(name, ld); o.location = loc
    if rot: o.rotation_euler = rot
    link(o); return o
lamp_light = mk_light('lamp', 'POINT', (LX, -0.4, LZ - 0.28), 520, (1.0, 0.72, 0.42), 0.28)
tv_light = mk_light('tvl', 'AREA', (TVX, WY - 1.6, TVZ - 0.4), 260, (0.45, 0.62, 1.0), 1.6, (math.radians(90) + 0.1, 0, 0))
win_light = mk_light('winl', 'AREA', ((wx0 + wx1) / 2, WY - 0.6, 5.3), 160, (0.45, 0.55, 1.0), 1.6, (math.radians(90), 0, 0))
key = mk_light('key', 'AREA', (-0.4, -6.5, 5.2), 240, (1.0, 0.82, 0.62), 4.0, (math.radians(75), 0, 0))
rim = mk_light('rim', 'AREA', (2.8, 1.2, 3.8), 150, (0.7, 0.8, 1.0), 2.0, (math.radians(90), 0, math.radians(120)))

# ---------------------------------------------------------------- camera
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 50; cam_d.sensor_fit = 'HORIZONTAL'; cam_d.sensor_width = 36
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 0.55
cam = bpy.data.objects.new('cam', cam_d); link(cam); sc.camera = cam
focus = bpy.data.objects.new('focus', None); link(focus); cam_d.dof.focus_object = focus
def set_cam(t):
    u = sm(t / 13.9)
    loc = Vector((lerpv(0.1, -0.15, u), lerpv(-6.0, -5.2, u), lerpv(4.8, 4.5, u)))
    tgt = Vector((lerpv(-0.3, -0.45, u), 0.0, lerpv(2.95, 3.05, u)))
    cam.location = loc
    d = tgt - loc; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    focus.location = (tgt.x, -0.2, tgt.z)

# ---------------------------------------------------------------- characters
def gap(rx, ry, rz, x, z):
    return -ry * math.sqrt(max(0.0, 1 - (x / rx) ** 2 - (z / rz) ** 2))

class Char:
    def __init__(s, name, cfg):
        s.n = name; s.c = cfg; c = cfg
        s.hip = Vector(c['hip']); s.skin = M[c['skin']]
        s.torso = empty(name + '_torso'); s.head = empty(name + '_head')
        E(name + '_body', M[c['cloth']], c['tr'], (0, 0, c['tr'][2] * 0.88), s.torso)
        E(name + '_belly', M[c['cloth']], (c['tr'][0] * 0.95, c['tr'][1] * 1.0, c['tr'][2] * 0.5), (0, -0.03, c['tr'][2] * 0.42), s.torso)
        E(name + '_neck', s.skin, (0.19, 0.19, 0.24), (0, 0, c['neckz'] - 0.04), s.torso)
        s.sh = Vector((c['tr'][0] * 0.98, 0.0, c['shz']))
        for sd in (-1, 1): E(name + f'_shj{sd}', M[c['cloth']], (0.31, 0.3, 0.3), (sd * s.sh.x, 0, s.sh.z), s.torso)
        s.up = [E(name + f'_up{sd}', M[c['cloth']], (1, 1, 1)) for sd in (-1, 1)]
        s.fo = [E(name + f'_fo{sd}', M[c['cloth'] if c['sleeve'] else c['skin']], (1, 1, 1)) for sd in (-1, 1)]
        s.mit = [E(name + f'_mit{sd}', s.skin, (0.2, 0.17, 0.22)) for sd in (-1, 1)]
        s.thb = [E(name + f'_thb{sd}', s.skin, (0.085, 0.085, 0.13)) for sd in (-1, 1)]
        s.el = [E(name + f'_elj{sd}', M[c['cloth']], (0.24, 0.24, 0.24)) for sd in (-1, 1)]
        # head
        hr = c['hr']; s.hr = hr
        E(name + '_skull', s.skin, hr, (0, 0, 0), s.head)
        E(name + '_nose', s.skin, (0.085, 0.09, 0.085), (0, gap(*hr, 0, -0.06) + 0.02, -0.06), s.head)
        for sd in (-1, 1): E(name + f'_ear{sd}', s.skin, (0.075, 0.1, 0.12), (sd * hr[0] * 0.97, 0.03, -0.02), s.head)
        c['hair'](s, name)
        s.ex = c['ex']; s.er = 0.145
        s.eyes = []; s.pup = []; s.lid = []; s.brow = []
        for sd in (-1, 1):
            ec = Vector((sd * s.ex, gap(*hr, sd * s.ex, 0.08) + 0.04, 0.08))
            s.eyes.append(ec)
            E(name + f'_eye{sd}', M['eye'], (s.er,) * 3, ec, s.head)
            s.pup.append(E(name + f'_pup{sd}', M['pupil'], (0.072,) * 3, ec, s.head))
            s.lid.append(E(name + f'_lid{sd}', s.skin, (s.er * 1.05,) * 3, ec, s.head))
            s.brow.append(E(name + f'_brow{sd}', M[c['browm']], (0.15, 0.05, 0.04), ec, s.head))
        lip = M['lipA' if c['skin'] == 'skinA' else 'lipB']
        s.mup = [E(name + f'_mu{k}', lip, (0.052,) * 3, (0, 0, 0), s.head) for k in range(15)]
        s.mlo = [E(name + f'_ml{k}', lip, (0.054,) * 3, (0, 0, 0), s.head) for k in range(15)]
        s.mint = E(name + '_mint', M['mouth'], (0.1, 0.03, 0.03), (0, 0, 0), s.head)
        if c.get('glasses'):
            for sd in (-1, 1):
                bpy.ops.mesh.primitive_torus_add(major_radius=0.19, minor_radius=0.022, major_segments=40, minor_segments=10)
                t = bpy.context.active_object; t.name = name + f'_gl{sd}'; t.data.materials.append(M['glass'])
                for ob in bpy.context.collection.objects: pass
                try: bpy.context.collection.objects.unlink(t)
                except Exception: pass
                bpy.context.scene.collection.objects.link(t) if t.name not in bpy.context.scene.collection.objects else None
                t.parent = s.head; t.location = (sd * s.ex, gap(*hr, sd * s.ex, 0.08) - 0.06, 0.08); t.rotation_euler = (math.radians(90), 0, 0)
            E(name + '_br', M['glass'], (0.07, 0.02, 0.02), (0, gap(*hr, 0, 0.1) - 0.07, 0.11), s.head)

    def pose(s, p, t, P):
        c = s.c; hip = s.hip + Vector((P['sway'], 0, P['lift']))
        s.torso.matrix_world = Matrix.Translation(hip) @ rotm(P['lean'], P['tyaw'], P['troll'])
        Mt = s.torso.matrix_world
        neck_w = Mt @ Vector((0, 0, c['neckz'] + 0.3))
        hp = Vector((P['hdx'], P['hdy'], P['hdz']))
        hc = Mt @ Vector((0, 0, c['neckz'] + 0.38 + hp.z)) + Vector((hp.x, hp.y, 0))
        sq = P['squash']
        s.head.matrix_world = Matrix.Translation(hc) @ rotm(P['hpitch'], P['hyaw'], P['hroll']) @ Matrix.Diagonal((1 / math.sqrt(sq), 1 / math.sqrt(sq), sq, 1))
        Mh = s.head.matrix_world; Mhi = Mh.inverted()
        hr = s.hr
        # eyes
        look = Vector(P['look'])
        for i, sd in enumerate((-1, 1)):
            ec = s.eyes[i]; ecw = Mh @ ec
            dirl = (Mhi @ look - ec); dirl.normalize()
            dirl = Vector((dirl.x, min(dirl.y, -0.25), dirl.z)); dirl.normalize()
            pr = P['pupil']; s.pup[i].scale = (0.072 * pr,) * 3
            s.pup[i].location = ec + dirl * (s.er * 0.62 + 0.072 * pr * 0.55)
            cl = P['lidL' if i == 0 else 'lidR']
            s.lid[i].location = ec + Vector((0, -0.005, 0.2 * (1 - cl) + 0.0 * cl))
            s.lid[i].scale = (s.er * 1.06,) * 3
            br_raise = P['browL' if i == 0 else 'browR']; tilt = P['tilt' if i == 0 else 'tiltR']
            bz = 0.34 + br_raise * 0.12 + (0.15 if c.get('glasses') else 0.0) * 0
            bx = sd * s.ex * (1.0 - 0.02 * br_raise)
            by = gap(*hr, bx, bz) + 0.0
            s.brow[i].location = (bx, by - 0.015, bz)
            s.brow[i].rotation_euler = (0, math.radians(tilt * 28) * (1 if sd < 0 else -1), 0)
        # mouth
        w = P['mw']; cv = P['mcurv']; op = P['mopen']; z0 = -0.23 + P['mdz']; sk = P['mskew']
        for k in range(15):
            xx = (k / 14 * 2 - 1) * w; u = xx / w
            zz = z0 + cv * (0.11 * u * u - 0.05) + sk * 0.04 * u
            s.mup[k].location = (xx, gap(*hr, xx, zz) - 0.012, zz)
            lz = zz - op * 0.3 * (1 - u * u)
            s.mlo[k].location = (xx, gap(*hr, xx, lz) - 0.012, lz)
            s.mup[k].scale = (0.052,) * 3
        s.mint.location = (0, gap(*hr, 0, z0 - op * 0.15) + 0.0, z0 - op * 0.15 - 0.01)
        s.mint.scale = (max(0.001, w * 0.98 * min(1, op * 5)), 0.03, max(0.001, op * 0.15 + 0.004)) if op > 0.04 else (0.001, 0.001, 0.001)
        # arms
        for i, sd in enumerate((-1, 1)):
            S = Mt @ Vector((sd * s.sh.x, 0, s.sh.z))
            T = Vector(P['hand' + ('L' if i == 0 else 'R')]); pole = Vector((sd * 0.5, -0.6, -1.0))
            Ew, Tc = ik2(S, T, c['l1'], c['l2'], pole)
            seg_between(s.up[i], S, Ew, 0.27 if c['sleeve'] else 0.25, 0.3)
            seg_between(s.fo[i], Ew, Tc, 0.235, 0.3)
            s.el[i].location = Ew; s.el[i].scale = (0.24,) * 3
            d = (Tc - Ew).normalized(); q = d.to_track_quat('Z', 'Y')
            s.mit[i].location = Tc + d * 0.1; s.mit[i].rotation_mode = 'QUATERNION'; s.mit[i].rotation_quaternion = q
            s.mit[i].scale = (0.2 * P['fist'], 0.16, 0.22)
            side = q @ Vector((-sd * 0.2, -0.05, 0.02)); s.thb[i].location = Tc + d * 0.1 + side
            s.thb[i].rotation_mode = 'QUATERNION'; s.thb[i].rotation_quaternion = q
        return Mh

def hair_A(s, n):
    hr = s.hr; m = M['hairA']
    E(n + '_hair', m, (hr[0] * 1.03, hr[1] * 1.02, hr[2] * 0.62), (0, 0.09, hr[2] * 0.42), s.head)
    for k in range(8):
        a = k / 7 * math.pi
        E(n + f'_tuft{k}', m, (0.13, 0.13, 0.17), (math.cos(a) * 0.4, 0.0 + 0.04 * math.sin(a), 0.5 + 0.06 * math.sin(a * 3)), s.head).rotation_euler = (0, (a - math.pi / 2) * 0.5, 0)
    E(n + '_hood', M['hoodie'], (0.5, 0.2, 0.2), (0, 0.4, -0.5), s.head)
def hair_B(s, n):
    hr = s.hr; m = M['hairB']
    E(n + '_hair', m, (hr[0] * 1.03, hr[1] * 1.02, hr[2] * 0.58), (0, 0.09, hr[2] * 0.44), s.head)
    E(n + '_swoop', m, (0.4, 0.2, 0.17), (-0.18, -0.34, 0.43), s.head).rotation_euler = (0, math.radians(-18), 0)
    E(n + '_swoop2', m, (0.2, 0.17, 0.13), (0.25, -0.36, 0.42), s.head)

HERO = {'name': 'A'}
CA = dict(hip=(-1.6, 0.35, 1.3), skin='skinA', cloth='hoodie', sleeve=True, tr=(0.72, 0.5, 1.0), neckz=1.82, shz=1.55, hr=(0.56, 0.5, 0.55), ex=0.21,
          hair=hair_A, browm='brow', l1=1.0, l2=1.0)
CB = dict(hip=(1.0, 0.4, 1.35), skin='skinB', cloth='shirt', sleeve=False, tr=(0.64, 0.47, 0.82), neckz=1.55, shz=1.3, hr=(0.6, 0.53, 0.56), ex=0.22,
          hair=hair_B, browm='hairB', l1=0.95, l2=0.95, glasses=True)
chA = Char('A', CA); chB = Char('B', CB)

# chair backs
for nm, x in (('A', -1.55), ('B', 0.95)):
    E('chairback' + nm, M['chair'], (0.95, 0.1, 1.3), (x, 1.0, 2.4)).rotation_euler = (0, 0, 0)

# ---------------------------------------------------------------- props
TZ = 1.73  # table top
# plain cereal box (before) and finished boxes
def cereal_box(name, mat, w, h, d):
    o = box(name, M['cardboard'], (w, d, h), (0, 0, 0), None, 0.025)
    me = o.data; me.materials.append(mat)
    # front face = -Y normal -> slot 1 with UV mapped
    uvl = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]
    for pl in me.polygons:
        if pl.normal.y < -0.9:
            pl.material_index = 1
            for li in pl.loop_indices:
                v = me.vertices[me.loops[li].vertex_index].co
                uvl.data[li].uv = ((v.x / w) + 0.5, (v.z / h) + 0.5)
    return o
plainbox = cereal_box('plainbox', M['plain'], 1.0, 1.4, 0.4)
obama = cereal_box('obamabox', M['obama'], 1.12, 1.55, 0.42)
mccain = cereal_box('mccainbox', M['mccain'], 1.0, 1.4, 0.4)
# bowl by revolve
def bowl():
    prof = [(0.0, 0.0), (0.22, 0.0), (0.3, 0.03), (0.42, 0.14), (0.52, 0.27), (0.5, 0.27), (0.4, 0.15), (0.28, 0.06), (0.0, 0.05)]
    bm = bmesh.new(); vs = [bm.verts.new((x, 0, z)) for x, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=40)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    me = bpy.data.meshes.new('bowl'); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    return mesh_obj('bowl', me, M['ceramic'])
bowl_o = bowl(); bowl_o.location = (0.55, -0.55, TZ + 0.11)
milk = E('milk', M['milk'], (0.43, 0.43, 0.02), (0.55, -0.55, TZ + 0.3))
for k in range(14):
    a = k * 2.4; rr_ = 0.06 + 0.3 * math.sqrt((k + 0.5) / 14)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.032, major_segments=18, minor_segments=8)
    t = bpy.context.active_object; t.data.materials.append(M['flake']); t.location = (0.55 + rr_ * math.cos(a), -0.55 + rr_ * math.sin(a), TZ + 0.33)
    t.rotation_euler = (math.radians(rr_ * 40 * math.cos(k)), math.radians(rr_ * 40 * math.sin(k * 2)), a)
# mug, pad, pencil, wallet, letters, tag, crumpled rejects
mug = box('mug', M['ceramic'], (0.4, 0.4, 0.5), (1.2, -2.5, TZ + 0.3), None, 0.14)
mugh = E('mugh', M['ceramic'], (0.19, 0.05, 0.15), (1.45, -2.5, TZ + 0.3))
steam = []
steam_m, steam_nt, steam_out = new_mat('steam')
tr_ = steam_nt.nodes.new('ShaderNodeBsdfTransparent'); em_ = steam_nt.nodes.new('ShaderNodeEmission'); em_.inputs['Color'].default_value = (0.9, 0.9, 0.95, 1); em_.inputs['Strength'].default_value = 0.6
mixs = steam_nt.nodes.new('ShaderNodeMixShader'); mixs.inputs[0].default_value = 0.25
steam_nt.links.new(tr_.outputs[0], mixs.inputs[1]); steam_nt.links.new(em_.outputs[0], mixs.inputs[2]); steam_nt.links.new(mixs.outputs[0], steam_out.inputs[0])
steam_m.blend_method = 'BLEND' if hasattr(steam_m, 'blend_method') else None
for k in range(5): steam.append(E(f'steam{k}', steam_m, (0.07, 0.07, 0.07), (1.2, -2.5, TZ + 0.7)))
PADP = Vector((-1.2, -1.15, TZ + 0.065))
pad = box('pad', M['paper'], (1.15, 1.5, 0.05), PADP, None, 0.0)
pad.data.materials.append(padm)
pad.data.materials.clear(); pad.data.materials.append(M['paper']); pad.data.materials.append(padm)
puv = pad.data.uv_layers.new(name='UVMap')
for pl in pad.data.polygons:
    if pl.normal.z > 0.9:
        pl.material_index = 1
        for li in pl.loop_indices:
            v = pad.data.vertices[pad.data.loops[li].vertex_index].co; puv.data[li].uv = (v.x / 1.15 + 0.5, v.y / 1.5 + 0.5)
pad.rotation_euler = (0, 0, math.radians(-8))
pencil = box('pencil', M['pencil'], (0.07, 0.8, 0.07), (-0.55, -1.25, TZ + 0.1), None, 0.02)
E('ptip', M['pencil'], (0.035, 0.1, 0.035), (0, -0.4, 0), pencil)
E('eraser', M['pink'], (0.04, 0.05, 0.04), (0, 0.42, 0), pencil)
wallet = box('wallet', M['wallet'], (0.8, 0.54, 0.12), (0, 0, 0), None, 0.04)
E('wflap', M['wallet'], (0.34, 0.24, 0.05), (0, 0, 0.09), wallet)
E('wstitch', M['trim'], (0.3, 0.01, 0.015), (0, -0.0, 0.065), wallet)
letters = []
for k in range(3):
    lt = box(f'letter{k}', M['paper'], (1.0, 0.7, 0.035), (0, 0, 0), None, 0.0)
    lt.data.materials.append(M['letter']); lt.data.materials.pop(index=0) if False else None
    luv = lt.data.uv_layers.new(name='UVMap')
    for pl in lt.data.polygons:
        if pl.normal.z > 0.9:
            pl.material_index = 1
            for li in pl.loop_indices:
                v = lt.data.vertices[lt.data.loops[li].vertex_index].co; luv.data[li].uv = (v.x / 1.0 + 0.5, v.y / 0.7 + 0.5)
    letters.append(lt)
tagpiv = Vector((-0.2, -0.75, 7.4))
tagobj = box('tag', M['paper'], (0.85, 0.05, 0.6), (0, 0, 0), None, 0.02)
tagobj.data.materials.append(M['tag'])
tuv = tagobj.data.uv_layers.new(name='UVMap')
for pl in tagobj.data.polygons:
    if pl.normal.y < -0.9:
        pl.material_index = 1
        for li in pl.loop_indices:
            v = tagobj.data.vertices[tagobj.data.loops[li].vertex_index].co; tuv.data[li].uv = (v.x / 0.85 + 0.5, v.z / 0.6 + 0.5)
tagstr = E('tagstr', M['cord'], (0.012, 0.012, 1.0), (0, 0, 0))
tagring = E('tagring', M['metal'], (0.05, 0.02, 0.05), (0, 0, 0), tagobj)
# 2008 clay text
bpy.ops.object.text_add(); t8 = bpy.context.active_object; t8.data.body = '2008'
t8.data.font = bpy.data.fonts.load(FONT); t8.data.extrude = 0.12; t8.data.bevel_depth = 0.03; t8.data.bevel_resolution = 3; t8.data.size = 0.8
t8.data.align_x = 'CENTER'; t8.data.align_y = 'CENTER'; t8.data.materials.append(clay('digits', (240, 205, 70), 0.5, 0.2, 0.3))
t8.rotation_euler = (math.radians(90), 0, 0)
# crumpled reject paper balls on the table foreground
for k, (x, y) in enumerate([(-0.3, -2.6), (0.45, -2.15), (-1.9, -2.5)]):
    E(f'ball{k}', M['paper'], (0.17, 0.15, 0.14), (x, y, TZ + 0.1)).rotation_euler = (k, k * 2, k * 3)
E('salt', M['white'], (0.1, 0.1, 0.2), (2.0, -1.2, TZ + 0.2))
# spoon
E('spoon', M['metal'], (0.06, 0.2, 0.025), (0.25, -2.0, TZ + 0.04))

# ---------------------------------------------------------------- animation
T = lambda: None
def lookpt(name):
    return {'tv': (0.95, 2.0, 5.5), 'box': (-0.1, -0.5, 2.3), 'table': (-0.6, -1.3, 1.8), 'pad': (-1.2, -1.15, 1.8), 'B': (0.95, -0.2, 3.4),
            'A': (-1.55, -0.2, 3.5), 'cam': (0, -8, 4), 'letters': (0.05, -1.35, 1.8), 'wallet': (0.4, -0.9, 2.7), 'hero': (-0.5, -1.1, 3.0), 'up': (0, -3, 6)}[name]

def blink(t, times, d=0.16):
    for b in times:
        if b <= t <= b + d: return math.sin((t - b) / d * math.pi)
    return 0.0

BLA = [1.6, 4.9, 7.2, 8.9, 10.6, 12.5]
BLB = [0.9, 3.7, 6.1, 8.2, 9.3, 11.4, 13.2]
def breath(t, f=0.28, ph=0.0): return math.sin((t * f + ph) * 2 * math.pi)

def paramsA(p, t):
    br = breath(t, 0.3)
    P = {}
    # torso lean forward and sink; head in hands
    P['lean'] = K([(0, 0.12), (0.7, 0.28), (3.3, 0.34), (3.5, 0.3), (3.6, 0.42), (4.0, 0.42), (4.1, 0.5), (4.4, 0.5), (4.5, 0.58), (5.0, 0.58), (5.7, 0.2), (7.45, 0.14), (7.75, 0.2),
                   (8.0, -0.05), (9.2, 0.18), (9.45, 0.0), (9.9, -0.12), (13.9, -0.1)], t)
    P['lean'] += br * 0.012
    P['tyaw'] = K([(0, 0.0), (5.6, 0.0), (7.0, 0.1), (8.0, -0.08), (9.5, 0.0), (10.0, 0.1), (13.9, 0.14)], t)
    P['troll'] = K([(0, 0.0), (4.5, 0.05), (5.0, 0.05), (6.0, -0.05), (9.5, 0.0), (13.9, 0.0)], t) + 0.01 * breath(t, 0.2, 0.3)
    P['sway'] = K([(0, 0), (4.5, 0.05), (9.4, 0.05), (9.9, 0.05), (13.9, 0.0)], t)
    P['lift'] = K([(0, 0), (3.3, -0.05), (4.5, -0.22), (5.0, -0.22), (5.7, 0.0), (9.4, 0.0), (9.7, 0.12), (10.0, 0.05), (13.9, 0.06)], t) + br * 0.02
    # head
    P['hpitch'] = K([(0, 0.40), (0.5, 0.50), (2.4, 0.5), (2.55, 0.55), (3.5, 0.55), (4.4, 0.7), (5.0, 0.7), (5.25, 0.5), (5.7, 0.0), (6.9, 0.05), (7.4, 0.2), (7.55, 0.3), (7.8, -0.1),
                    (8.1, 0.08), (8.6, 0.35), (9.1, 0.08), (9.35, 0.0), (9.5, -0.05), (9.9, -0.25), (10.5, -0.12), (11.4, -0.18), (13.9, -0.15)], t)
    P['hyaw'] = K([(0, 0), (4.9, 0.0), (5.7, 0.35), (6.8, 0.45), (7.3, 0.2), (7.7, -0.1), (8.2, -0.05), (9.0, -0.25), (9.4, 0.0), (10.0, 0.1), (10.9, 0.2), (13.9, 0.15)], t)
    P['hroll'] = K([(0, -0.1), (4.9, -0.12), (5.7, 0.0), (7.8, 0.0), (9.5, 0.12), (13.9, 0.1)], t)
    P['hdx'] = 0.0; P['hdy'] = K([(0, 0), (4.9, 0.0), (5.4, 0.2), (9.9, 0.0), (13.9, 0)], t) * 0 - 0.0; P['hdz'] = K([(0, -0.05), (4.5, -0.1), (5.0, -0.1), (5.6, 0.0), (13.9, 0.0)], t)
    sp = sm((t - 7.55) / 0.2) * (1 - sm((t - 7.8) / 0.25))
    P['squash'] = 1.0 - 0.06 * K([(7.45, 0.0), (7.65, 1.0), (7.8, -0.9), (8.1, 0.0)], t) + 0.0
    # eyes: closed-ish while in despair
    cl = K([(0, 0.55), (4.6, 0.8), (4.95, 0.85), (5.3, 0.1), (7.6, 0.0), (7.8, -0.5), (8.9, -0.1), (9.5, 0.0), (9.9, 0.12), (13.9, 0.14)], t)
    bl = blink(t, BLA)
    P['lidL'] = P['lidR'] = clamp(cl + bl * 0.9, -1.0, 1.0)
    P['pupil'] = K([(0, 1.0), (7.6, 1.0), (7.85, 0.8), (9.0, 1.0), (13.9, 1.0)], t)
    P['look'] = K([(0, lookpt('table')), (4.9, lookpt('table')), (5.3, lookpt('B')), (5.8, lookpt('tv')), (6.4, lookpt('tv')), (6.9, lookpt('letters')), (7.3, lookpt('box')), (7.7, lookpt('box')),
                   (8.0, lookpt('pad')), (8.6, lookpt('pad')), (8.9, lookpt('B')), (9.2, lookpt('pad')), (9.5, lookpt('hero')), (10.4, lookpt('B')), (11.5, lookpt('hero')), (13.9, lookpt('cam'))], t)
    P['browL'] = P['browR'] = K([(0, -0.6), (4.5, -0.9), (5.3, 0.0), (6.3, 0.2), (7.4, 0.3), (7.8, 1.2), (9.4, 0.5), (9.6, 1.0), (13.9, 0.7)], t)
    P['tilt'] = K([(0, -1.0), (4.5, -1.2), (5.3, 0.0), (7.5, 0.0), (7.9, 0.3), (9.5, -0.3), (13.9, -0.3)], t)
    P['tiltR'] = P['tilt']
    P['mw'] = K([(0, 0.17), (5.0, 0.15), (7.7, 0.2), (7.85, 0.15), (9.5, 0.24), (13.9, 0.27)], t)
    P['mcurv'] = K([(0, -1.0), (4.9, -1.3), (5.5, -0.2), (7.7, 0.0), (7.95, 0.3), (9.3, 0.6), (9.55, 2.0), (13.9, 2.1)], t)
    P['mopen'] = K([(0, 0.0), (0.4, 0.1), (0.9, 0.0), (7.7, 0.0), (7.9, 0.4), (8.1, 0.05), (9.45, 0.05), (9.65, 0.3), (10.4, 0.2), (13.9, 0.18)], t)
    P['mskew'] = 0.0; P['mdz'] = 0.0
    P['fist'] = 1.0
    return P

def pencil_pos(t):
    # scribble: small loops on the pad during 8.1 to 9.4
    ph = (t - 8.1) * 7.0
    return PADP + Vector((0.28 * math.sin(ph * 1.7) * 0.7 - 0.1, 0.32 * math.sin(ph * 2.3 + 1.0) * 0.5, 0.13))

def handsA(p, t, P):
    hz = Vector((-1.55, 0, 0))
    H = {}
    # head in hands: hands cup the cheeks (use head centre as ref via lean/pitch). Compute from head matrix next.
    return H

def paramsB(p, t):
    br = breath(t, 0.27, 0.4); P = {}
    P['lean'] = K([(0, 0.18), (1.7, 0.22), (2.1, 0.32), (3.0, 0.3), (3.2, 0.4), (3.5, 0.4), (3.65, 0.44), (4.45, 0.52), (4.6, 0.58), (5.0, 0.58), (5.8, 0.4), (7.7, 0.3), (8.1, 0.2), (8.6, 0.1),
                   (9.0, 0.1), (9.3, -0.02), (9.7, -0.12), (13.9, -0.1)], t) + br * 0.012
    P['tyaw'] = K([(0, 0), (7.6, 0.0), (8.1, -0.18), (9.0, -0.18), (9.6, 0.0), (13.9, -0.05)], t)
    P['troll'] = K([(0, 0.06), (3.5, 0.1), (5.0, 0.1), (9.5, 0), (13.9, 0)], t)
    P['sway'] = K([(0, 0), (8.0, 0.0), (8.6, -0.15), (9.5, -0.1), (10.2, 0.0), (13.9, 0)], t)
    P['lift'] = K([(0, -0.1), (3.5, -0.18), (4.6, -0.3), (5.0, -0.3), (5.8, -0.18), (9.2, -0.14), (9.6, 0.1), (10.2, 0.03), (13.9, 0.04)], t) + br * 0.02
    P['hpitch'] = K([(0, 0.25), (1.8, 0.2), (2.3, 0.3), (2.7, 0.42), (3.1, 0.2), (3.5, 0.45), (4.0, 0.5), (4.45, 0.55), (4.7, 0.62), (5.0, 0.6), (5.6, 0.45), (7.6, 0.2), (8.4, 0.05), (9.0, -0.1),
                     (9.3, -0.05), (9.8, -0.25), (13.9, -0.15)], t)
    P['hyaw'] = K([(0, -0.15), (3.2, -0.15), (3.6, 0.0), (4.1, -0.1), (4.8, -0.2), (5.2, -0.35), (5.9, -0.35), (7.6, -0.25), (8.2, -0.45), (9.0, -0.3), (9.4, 0.0), (13.9, -0.1)], t)
    P['hroll'] = K([(0, 0.1), (5.0, 0.15), (7.6, 0.18), (8.4, 0.2), (9.0, 0.0), (9.6, -0.1), (13.9, -0.08)], t)
    P['hdx'] = 0.0; P['hdy'] = 0.0; P['hdz'] = K([(0, -0.1), (4.7, -0.18), (5.0, -0.18), (9.0, -0.05), (9.4, 0.1), (9.6, 0.0), (13.9, 0)], t)
    P['squash'] = 1.0 + 0.05 * K([(8.55, 0.0), (8.75, 1.0), (9.0, 0.0), (9.45, 0.0), (9.65, 1.0), (9.9, 0.0)], t)
    cl = K([(0, 0.4), (1.8, 0.1), (2.3, 0.0), (3.0, 0.4), (3.6, 0.2), (4.7, 0.6), (5.1, 0.45), (6.0, 0.35), (7.8, 0.3), (8.4, 0.3), (8.7, -0.4), (9.3, -0.1), (9.7, 0.05), (13.9, 0.12)], t)
    bl = blink(t, BLB)
    P['lidL'] = clamp(cl + bl * 0.9, -1.0, 1.0); P['lidR'] = clamp(cl + bl * 0.9 - 0.1 * K([(7.8, 0.0), (8.2, 1.0), (8.6, 0.0)], t), -1.0, 1.0)
    P['pupil'] = K([(0, 1.0), (8.6, 1.0), (8.8, 0.78), (9.3, 1.0), (13.9, 1.0)], t)
    P['look'] = K([(0, lookpt('table')), (1.6, lookpt('wallet')), (2.4, lookpt('wallet')), (3.0, lookpt('table')), (3.4, lookpt('letters')), (4.0, lookpt('letters')), (4.5, lookpt('letters')),
                   (4.9, lookpt('table')), (5.3, lookpt('A')), (6.0, lookpt('A')), (7.2, lookpt('tv')), (7.8, lookpt('A')), (8.2, lookpt('pad')), (8.8, lookpt('pad')), (9.1, lookpt('A')), (9.6, lookpt('hero')),
                   (11.0, lookpt('hero')), (12.0, lookpt('A')), (13.9, lookpt('hero'))], t)
    P['browL'] = K([(0, -0.8), (2.3, -0.2), (3.0, -1.0), (4.6, -1.2), (5.3, -0.4), (5.9, 0.3), (7.8, 0.3), (8.2, 0.8), (8.7, 1.3), (9.5, 1.2), (13.9, 0.8)], t)
    P['browR'] = K([(0, -0.8), (2.3, -0.2), (3.0, -1.0), (4.6, -1.2), (5.3, -0.4), (5.9, -0.3), (7.8, -0.5), (8.4, -0.6), (8.7, 1.3), (9.5, 1.2), (13.9, 0.8)], t)
    P['tilt'] = K([(0, -1.0), (4.6, -1.3), (5.5, 0.0), (7.8, 0.4), (8.4, 0.9), (8.7, -0.4), (13.9, -0.3)], t)
    P['tiltR'] = K([(0, -1.0), (4.6, -1.3), (5.5, 0.0), (7.8, -0.3), (8.4, -0.5), (8.7, -0.4), (13.9, -0.3)], t)
    P['mw'] = K([(0, 0.16), (2.4, 0.18), (8.5, 0.15), (8.9, 0.2), (9.6, 0.26), (13.9, 0.28)], t)
    P['mcurv'] = K([(0, -1.0), (2.2, -0.2), (2.7, -1.4), (4.6, -1.5), (5.3, -0.4), (7.8, -0.2), (8.4, -0.2), (8.75, 1.0), (9.6, 2.0), (13.9, 2.1)], t)
    P['mopen'] = K([(0, 0), (2.3, 0.2), (2.7, 0.0), (8.6, 0.0), (8.8, 0.35), (9.2, 0.1), (9.6, 0.32), (10.4, 0.22), (13.9, 0.2)], t)
    P['mskew'] = K([(0, 0), (7.8, 0.0), (8.1, 1.0), (8.6, 1.0), (8.8, 0.0)], t); P['mdz'] = 0.0
    P['fist'] = 1.0
    return P

def clamp01(x): return clamp(x)

def hands(p, t, MhA, MhB, PA, PB):
    """Return hand targets in world space for both characters (and prop transforms)."""
    jj = lambda tag, a=0.012: Vector((jit(p, tag + 'x', a), jit(p, tag + 'y', a), jit(p, tag + 'z', a)))
    out = {}
    # ---- A: hands cup the cheeks until 5.2, hands on table / pad, pencil, hero box
    cheekL = MhA @ Vector((-0.62, -0.18, -0.2)); cheekR = MhA @ Vector((0.62, -0.18, -0.2))
    tab = lambda x, y, z=0.0: Vector((x, y, TZ + 0.2 + z))
    # left/right in screen: index 0 = sd -1 (screen left)
    u_up = clamp((t - 5.0) / 0.9)
    # pencil scribble hand (screen right, i=1)
    pp = pencil_pos(t)
    pad_hold = Vector((-1.75, -1.0, TZ + 0.22))
    hero_c = Vector((-0.1, -1.4, 3.3)) + Vector((0.0, 0.0, 0.04 * math.sin(t * 2.2)))
    # hero lift: 9.2 .. 9.9
    uh = K([(9.0, 0.0), (9.45, 0.55, 'i'), (9.75, 1.0, 'o'), (9.95, 0.94), (10.2, 1.0)], t)
    hero_hands_L = hero_c + Vector((-0.62, -0.1, -0.2)); hero_hands_R = hero_c + Vector((0.62, -0.1, -0.2))
    # phases
    # LEFT hand A
    base_L = K([(0, cheekL)] , t)
    def mix(a, b, u): return a + (b - a) * u
    hl = cheekL; hr = cheekR
    if t >= 4.95:
        w = sm((t - 4.95) / 0.8)
        hl = mix(cheekL, pad_hold, w) ; hr = mix(cheekR, tab(-0.6, -1.15), w)
    if t >= 7.9:
        w = sm((t - 7.9) / 0.25)
        hr = mix(tab(-0.6, -1.15), pp, w)
    if t >= 9.3:
        w = sm((t - 9.3) / 0.45)
        hr = mix(pp, hero_hands_R, w); hl = mix(pad_hold, hero_hands_L, w)
    if t >= 9.7:
        w = sm((t - 9.7) / 0.25)
        hr = mix(hero_hands_R, hero_hands_R, w)
    hl = hl + jj('al'); hr = hr + jj('ar')
    out['A'] = (hl + Vector((0, 0, 0)), hr)
    out['hero_c'] = hero_c if t >= 9.45 else None
    out['hero_u'] = uh
    # ---- B
    wal_up = K([(1.5, 0.0), (2.0, 1.0), (3.05, 1.0), (3.25, 0.0)], t)
    restL = tab(0.5, -1.0); restR = tab(1.7, -0.95)
    # B's screen-left hand = i 0 : holds the wallet
    wpos = Vector((0.45, -0.95, 2.85)); wpos += Vector((0.0, 0.0, 0.1 * math.sin((t - 2.0) * 2.0 * math.pi * 1.1))) if 2.45 < t < 3.0 else Vector((0, 0, 0))
    shake = 0.0
    if 2.45 <= t <= 3.0: shake = 0.1 * math.sin((t - 2.45) * 2 * math.pi * 5.0)
    wpos.z += shake
    wrest = Vector((0.4, -1.05, TZ + 0.1))
    if t < 1.5: wh = wrest
    elif t < 1.95: wh = mix(wrest, wpos, sm((t - 1.5) / 0.45))
    elif t < 3.0: wh = wpos
    elif t < 3.25: wh = mix(wpos, wrest, K([(3.0, 0.0), (3.25, 1.0, 'i')], t))
    else: wh = wrest
    # flip: rotate 180 about x between 2.1 and 2.45
    flip = K([(1.9, 0.0), (2.05, -0.25), (2.45, math.pi, 'o'), (3.0, math.pi), (3.25, math.pi, 'h')], t)
    out['wallet'] = (wh, flip)
    hbL = wh + Vector((-0.4, 0.0, -0.05)) if t < 3.25 and t > 1.5 else restL
    if t < 1.5: hbL = restL
    elif t < 3.25: hbL = mix(restL, wh + Vector((-0.42, 0.0, -0.1)), sm((t - 1.5) / 0.45)) if t < 1.95 else wh + Vector((-0.42, 0.0, -0.1))
    else: hbL = mix(wh + Vector((-0.42, 0, -0.1)), restL, sm((t - 3.25) / 0.4)) if t < 3.65 else restL
    # B right hand: head support then chin / points then pump
    hbR = MhB @ Vector((0.62, -0.2, -0.22)) if t < 3.2 else restR
    if t < 0.2: hbR = MhB @ Vector((0.62, -0.2, -0.22))
    if 3.2 <= t < 3.6: hbR = mix(MhB @ Vector((0.62, -0.2, -0.22)), restR, sm((t - 3.2) / 0.4))
    if 7.9 <= t < 8.4: hbR = mix(restR, MhB @ Vector((0.4, -0.5, -0.4)), sm((t - 7.9) / 0.5))
    if 8.4 <= t < 9.4: hbR = MhB @ Vector((0.4, -0.5, -0.4))
    if 9.4 <= t: hbR = mix(MhB @ Vector((0.4, -0.5, -0.4)), Vector((1.85, -0.1, 3.7)), sm((t - 9.4) / 0.4)) + Vector((0.03 * math.sin(t * 7.0), 0.0, 0.10 * abs(math.sin(t * 3.6)))) * sm((t - 10.0) / 0.4)
    if t >= 9.4:
        hbL = mix(hbL, Vector((0.55, -1.0, 2.95)), sm((t - 9.4) / 0.5)) + Vector((0.0, 0.0, 0.03 * math.sin(t * 2.5)))
    if 7.9 <= t < 9.4: hbL = mix(restL, Vector((0.35, -1.0, TZ + 0.2)), sm((t - 7.9) / 0.5)) if t < 8.5 else Vector((0.35, -1.0, TZ + 0.2))
    out['B'] = (hbL + jj('bl'), hbR + jj('br'))
    return out

# ---------------------------------------------------------------- per-pose dynamic props & scene state
def vis(o, on):
    o.hide_render = not on; o.hide_viewport = not on

def setup_frame(f):
    p = f // 2; pf = p * 2; t = pf / FPS
    set_cam(t)
    PA = paramsA(p, t); PB = paramsB(p, t)
    # character poses need head matrix first for cheek-cupping hands: do torso+head pass with placeholder hands, then final
    for P in (PA, PB):
        P['handL'] = Vector((0, -1, 2)); P['handR'] = Vector((0, -1, 2))
    MhA = chA.pose(p, t, PA); MhB = chB.pose(p, t, PB)
    H = hands(p, t, MhA, MhB, PA, PB)
    PA['handL'], PA['handR'] = H['A']; PB['handL'], PB['handR'] = H['B']
    # head wobble jitter (hand-on-puppet), tiny
    chA.pose(p, t, PA); chB.pose(p, t, PB)
    # ---- TV flicker and cuts
    k = int(t / 1.1) % 3; tvim.image = TVIMG[k if t > 0.2 else 0]
    fl = 1.0 + 0.35 * jit(p, 'tvf') + (0.5 if (p % 23 == 5) else 0)
    tvp.inputs['Emission Strength'].default_value = 1.1 * fl
    tv_light.data.energy = 260 * (0.8 + 0.5 * (fl - 0.65))
    # lamp sway
    sw = 0.05 * math.sin(t * 1.1 + 0.4)
    for o in (cone, bulb, lamp_cord):
        pass
    lamp_light.data.energy = 520 * (1.0 + 0.03 * jit(p, 'lamp'))
    lamp_light.location.x = LX + 0.4 * sw; cone.location.x = LX + 0.4 * sw; bulb.location.x = LX + 0.4 * sw
    cone.rotation_euler = (0, sw * 0.5, 0)
    # bunting sway
    for i, o in enumerate(bun): o.rotation_euler = (0, 0, 0.1 * math.sin(t * 1.6 + i * 0.7))
    # window light
    # steam
    for i, s_ in enumerate(steam):
        u = ((t * 0.35 + i / 5.0) % 1.0)
        s_.location = (1.2 + 0.07 * math.sin(u * 9 + i), -2.5, TZ + 0.65 + u * 0.9)
        sc_ = 0.05 + 0.1 * u; s_.scale = (sc_, sc_, sc_ * 1.3)
        vis(s_, 0.1 < u < 0.95)
    # ---- 2008 text: pops in at 0.47, holds, drops away at 3.25
    u_in = K([(0.40, 0.0), (0.52, 1.15, 'o'), (0.7, 0.96), (0.85, 1.0)], t)
    if t < 3.2: tz_ = 5.4
    else: tz_ = 5.4 - 12.0 * clamp((t - 3.2) / 0.5) ** 2
    vis(t8, 0.40 < t < 3.75)
    t8.location = (-0.55 + 0.0, -0.5, tz_)  # in front of the wall between window and tv? set below
    t8.scale = (u_in, u_in, u_in)
    t8.location = (-0.45, 1.0, 5.4 if t < 3.2 else tz_)
    t8.rotation_euler = (math.radians(90), 0, 0.03 * math.sin(t * 1.3))
    # ---- wallet
    wh, flip = H['wallet']
    vis(wallet, 1.4 < t < 3.9 or t < 1.5)
    wallet.location = wh + Vector((0, -0.05, 0.0)) if t > 1.5 and t < 3.25 else Vector((wh.x, wh.y, TZ + 0.1))
    wallet.rotation_euler = (math.radians(90) if 1.5 < t < 3.25 else 0.0, flip if 1.5 < t < 3.25 else 0.0, 0.0 if 1.5 < t < 3.25 else 0.3)
    # ---- NO letters land at 3.55, 4.0, 4.45 (fall in from the upper right with spin, small bounce)
    lt_t = [3.45, 3.88, 4.30]
    rest = [Vector((0.02, -1.3, TZ + 0.14 + 0.0)), Vector((0.2, -1.38, TZ + 0.18)), Vector((-0.12, -1.28, TZ + 0.22))]
    rz = [0.18, -0.12, 0.25]
    for i, lt in enumerate(letters):
        s0 = lt_t[i]
        if t < s0: vis(lt, False); continue
        vis(lt, True); u = (t - s0) / 0.24
        if u < 1.0:
            a = u * u
            lt.location = Vector((rest[i].x + 2.6 * (1 - u), rest[i].y - 0.6 * (1 - u), rest[i].z + 4.2 * (1 - a)))
            lt.rotation_euler = (0.9 * (1 - u), 0.5 * (1 - u), rz[i] + 1.8 * (1 - u))
        else:
            b = 0.06 * max(0.0, math.sin((t - s0 - 0.24) / 0.2 * math.pi)) if t < s0 + 0.44 else 0.0
            lt.location = rest[i] + Vector((0, 0, b)); lt.rotation_euler = (0, 0, rz[i])
    # ---- plain box, bowl, pad, pencil
    vis(plainbox, t < 9.45)
    plainbox.location = (-0.2, -0.45, TZ + 0.7); plainbox.rotation_euler = (0, 0, 0.1)
    # sketch progress
    st = 0 if t < 7.9 else min(5, int((t - 7.9) / 0.28) + 1) if t < 9.4 else 5
    padim.image = SKETCH[st]
    # pencil: on table until 7.9, in A's hand while sketching, dropped after
    if t < 7.8: pencil.location = Vector((-0.55, -1.25, TZ + 0.1)); pencil.rotation_euler = (0, 0, 0.5)
    elif t < 9.35:
        hh = H['A'][1]; pencil.location = hh + Vector((0.0, -0.1, -0.08)); pencil.rotation_euler = (math.radians(55), 0, 0.2)
    else:
        u = clamp((t - 9.35) / 0.3); pencil.location = Vector((-0.7, -1.7, TZ + 0.1 + 0.9 * (1 - u) ** 2)); pencil.rotation_euler = (0.2 * u, 0, 0.8 + 3 * (1 - u))
    # ---- hero box (A) and Cap'n box (table), pop in at 9.51 with squash
    u = K([(9.45, 0.0), (9.6, 1.18, 'o'), (9.8, 0.95), (9.98, 1.0)], t)
    vis(obama, t >= 9.5)
    hc = H['hero_c'] if H['hero_c'] is not None else Vector((-0.1, -1.4, 3.3))
    hc = hc + Vector((0, 0, 0.0))
    obama.location = hc + Vector((0, -0.05, 0.0)); obama.rotation_euler = (math.radians(-6), 0, math.radians(7) + 0.025 * math.sin(t * 1.9))
    obama.scale = (max(0.01, u), max(0.01, u), max(0.01, u) * (1 + 0.05 * (1 - u) if u < 1 else 1.0))
    u2 = K([(9.62, 0.0), (9.78, 1.2, 'o'), (10.0, 0.96), (10.2, 1.0)], t)
    vis(mccain, t >= 9.65)
    mccain.location = (0.4, -0.95, TZ + 0.7 * max(0.01, u2)); mccain.rotation_euler = (0, 0, -0.14)
    mccain.scale = (max(0.01, u2), max(0.01, u2), max(0.01, u2))
    # bowl moves back a bit? keep
    # ---- price tag pendulum, swings in from 9.7
    vis(tagobj, t >= 9.7); vis(tagstr, t >= 9.7)
    L = 2.55
    ang0 = 0.85
    tt = max(0.0, t - 9.7)
    ang = ang0 * math.exp(-tt * 0.55) * math.cos(tt * 2 * math.pi / 1.9)
    ang2 = 0.12 * math.exp(-tt * 0.3) * math.sin(tt * 2 * math.pi / 1.4)
    piv = tagpiv
    dirv = Vector((math.sin(ang), math.sin(ang2) * 0.6, -math.cos(ang)))
    dirv.normalize()
    endp = piv + dirv * L
    tagobj.location = endp - Vector((0, 0, 0.0)); tagobj.rotation_euler = (0, -ang * 0.9, 0)
    tagobj.location = endp + Vector((0, 0, -0.3))
    seg_between(tagstr, piv, endp + Vector((0, 0, 0.0)), 0.012, 0.0)
    return t

# ---------------------------------------------------------------- render loop
if os.environ.get('PROBE'):
    setup_frame(int(os.environ['PROBE']))
    print('B look', chB.pup[0].location, chB.eyes[0], 'headM', chB.head.matrix_world.to_euler(), 'headpos', chB.head.matrix_world.translation)
    sys.exit()
os.makedirs(A.out, exist_ok=True)
if A.still is not None:
    frames = [A.still]
else:
    a, b = A.poses; frames = [2 * p for p in range(a, b)]
import time
for f in frames:
    t0 = time.time(); t = setup_frame(f)
    sc.render.filepath = os.path.join(A.out, ('still_%04d' % f) if A.still is not None else ('p%04d' % (f // 2)))
    bpy.ops.render.render(write_still=True)
    print(f'frame {f} t={t:.2f} {time.time() - t0:.1f}s', flush=True)
