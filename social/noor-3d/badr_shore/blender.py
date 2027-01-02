"""Two horses walk into the sea at sunrise (The Wells of Badr, 'If you told us to ride our horses into the sea'). Nobody rides them: those who said it are never shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('r_shore', 'road_shore/blender.py'); SHOTS = stage.shots('badr', 'shore'); SETTINGS = B.SETTINGS; B.LIGHT['hunters'] = dict(B.DAWN, sun=(-.94, .22), high=.17, power=7.); B.EXPO['hunters'] = .55  # the sun stays outside the picture
B.cam = lambda n, u, st: dict(a=(-3.3, -2.5, .95), b=(-2.5, -1.1, 1.05), to=(.5, 5.0, .92), to2=(.75, 6.4, .95), lens=32, fs=4., sharp=6.)
class Spray:
    """drops that jump where a hoof goes into the water"""
    def __init__(s, n=420, seed=3):
        import bpy, cast; g = np.random.default_rng(seed); s.g = g.random((n, 6)); s.n = n; x = cast.Net('spray', .15); x.p.inputs['Base Color'].default_value = (.85, .90, .95, 1); x.p.inputs['Emission Color'].default_value = (1., .80, .62, 1); x.p.inputs['Emission Strength'].default_value = .25; import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.); v = np.array([q.co[:] for q in bm.verts]); f = [tuple(q.index for q in p.verts) for p in bm.faces]; bm.free(); s.v = v; me = bpy.data.meshes.new('spray'); me.from_pydata([(0, 0, -9)] * (n * len(v)), [], [tuple(i * len(v) + a for a in p) for i in range(n) for p in f]); me.materials.append(x.m); s.o = bpy.data.objects.new('spray', me); bpy.context.scene.collection.objects.link(s.o)
    def __call__(s, t, feet, step=.62):
        g = s.g; u = t / step + np.floor(g[:, 0] * 8) / 8.; k = np.floor(u); age = (u % 1) * step; h = lambda a: (np.sin((g[:, 1] * 991 + k) * a) * 43758.5453) % 1; P = np.array([feet(int(i) % 8, t - a) for i, a in zip(g[:, 0] * 8, age)]); an = h(12.9) * 6.283; sp = .15 + .75 * h(78.2) ** 2; up = .5 + 1.7 * g[:, 3]; Q = P + np.stack([np.cos(an) * sp * age, np.sin(an) * sp * age + .25 * age, up * age - 4.9 * age ** 2], -1); r = (.004 + .010 * g[:, 4] ** 3) * (Q[:, 2] > P[:, 2] - .02) * (P[:, 1] > .8); s.o.data.vertices.foreach_set('co', (Q[:, None] + s.v[None] * r[:, None, None]).reshape(-1).astype(np.float32)); s.o.data.update()
def build(bpy, ctx):
    import cast; st = B.build(bpy, ctx); gz = lambda a, b: st['gz'](a, b); C = st['H'] = cast.Cast(); st['h'] = [C.add('horse2', 'walk', (), at=(x, y, 0), face=f, go=True, phase=p, ground=gz, smooth=1, fur=c) for x, y, f, p, c in ((-.15, 1.6, 176, 0, (1.05, .95, .9)), (1.75, 2.7, 178, 17, (.46, .38, .34)))]; st['spray'] = Spray(); return st
def frame(bpy, ctx, st, i, t):
    B.frame(bpy, stage.alias(ctx, {'horses': 'hunters'}), st, i, t); q = ctx['timeline'].at(t + 1e-6); tt = q['t']; [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]; C = st['H']; C.set(tt + .3); [setattr(b['o'], 'hide_render', True) for b in st['B']]; [setattr(b['s'], 'hide_render', True) for b in st['B'] if b.get('s')]
    k = stage.soft((tt - 3.2) / 1.7); import mathutils; cam = bpy.context.scene.camera; cam.rotation_euler = (mathutils.Matrix.Rotation(math.radians(-33 * k), 3, 'Z') @ cam.rotation_euler.to_matrix()).to_euler(); bpy.context.view_layer.update()  # under the last line (the face of the Prophet lit up) only the sea is left
    def feet(k, t0):
        a = st['h'][k // 4]; x, y = C.where(a, t0 + .3)[:2]; return (x + (.17 if k % 2 else -.17), y + (.62 if k % 4 < 2 else -.62), .02)
    st['spray'](tt + 4, lambda k, t0: feet(k, t0 - 4))
