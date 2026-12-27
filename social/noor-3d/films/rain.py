"""Rain that falls through a set at night: streaks in the air, drops that jump from the ground, rings on water, sand that turns dark and hard. Needs a visible light behind it (the moon)."""
import math
import numpy as np
import bpy
def wet(mat, k=.52, rough=.42):
    """sand after rain: darker and a little shiny; returns a function(amount 0..1)"""
    t = mat.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); l = p.inputs['Base Color'].links; m = t.nodes.new('ShaderNodeMixRGB'); m.blend_type = 'MULTIPLY'; m.inputs[2].default_value = (k, k * .97, k * .95, 1); m.inputs[0].default_value = 0.
    if l: t.links.new(l[0].from_socket, m.inputs[1])
    else: m.inputs[1].default_value = p.inputs['Base Color'].default_value
    t.links.new(m.outputs[0], p.inputs['Base Color']); r0 = p.inputs['Roughness'].default_value; [t.links.remove(x) for x in list(p.inputs['Roughness'].links)]
    def f(a): m.inputs[0].default_value = a; p.inputs['Roughness'].default_value = r0 + (rough - r0) * a; p.inputs['Specular IOR Level'].default_value = .5 - .25 * a
    return f
def _mat(name, a, s, col=(.62, .74, 1.)):
    m = bpy.data.materials.new(name); m['noair'] = 1; m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); x = t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = a; e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = s; t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); t.links.new(e.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0]); return m, e.inputs[1]
class Rain:
    """n streaks in a box in front of the camera; ground(x, y) gives the height where they end"""
    def __init__(s, n=2600, size=(9., 13., 6.), speed=8.2, slant=(.7, .2), strength=.05, seed=1, ground=lambda x, y: 0., splash=420):
        g = np.random.default_rng(seed); s.g = g.random((n, 4)); s.n, s.size, s.v, s.sl, s.gr, s.ns = n, np.array(size), speed, np.array(slant), ground, splash; m, s.power = _mat('rain', .34, strength); s.k = strength; me = bpy.data.meshes.new('rain'); F = [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(n)]; me.from_pydata([(0, 0, 0)] * (4 * n), [], F); me.materials.append(m); s.o = bpy.data.objects.new('rain', me); s.sp = None
        me2 = bpy.data.meshes.new('splash'); me2.from_pydata([(0, 0, 0)] * (4 * splash * 5), [], [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(splash * 5)]); me2.materials.append(m); s.s = bpy.data.objects.new('splash', me2); s.q = g.random((splash, 4)); s.qd = g.random((splash, 5, 3))
        for o in (s.o, s.s): bpy.context.scene.collection.objects.link(o); [setattr(o, a, False) for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission')]
    def hide(s, h): s.o.hide_render = s.s.hide_render = bool(h)
    def __call__(s, t, cam, to, amount=1.):
        """cam, to: where the camera stands and looks; the box of rain goes with it, the drops do not"""
        cam, to = np.array(cam, float), np.array(to, float); f = to - cam; f[2] = 0; f /= np.linalg.norm(f); r = np.array([f[1], -f[0], 0]); X, Y, Z = s.size; g = s.g; per = Z / s.v; k = np.floor(t / per + g[:, 2]); u = (t / per + g[:, 2]) % 1; h = lambda a, b: (np.sin((g[:, 3] * 1e3 + k * a) * b) * 43758.5453) % 1
        a = (h(12.9, 1.7) - .5) * X * 2; d = .5 + h(78.2, 2.3) ** .7 * Y; wx = X * (d / Y + .12); P = cam + r * (a / X * wx)[:, None] + f * d[:, None]; top = cam[2] + Z * .62; P[:, 2] = top - u * Z; P[:, :2] += s.sl * ((u - .5) * per)[:, None]; dn = np.array([s.sl[0], s.sl[1], -s.v]) / 48. * 1.15; E = P + dn; w = (.0011 + .00042 * d)[:, None]; on = (np.arange(s.n) < s.n * amount) & (P[:, 2] > cam[2] - Z); P[~on] = E[~on] = (0, 0, -50.); V = np.stack([P - r * w, P + r * w, E - r * w, E + r * w], 1); s.o.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); s.o.data.update()
        q = s.q; life = .20; k = np.floor(t / .42 + q[:, 2]); age = ((t / .42 + q[:, 2]) % 1) * .42; hh = lambda a, b: (np.sin((q[:, 3] * 1e3 + k * a) * b) * 43758.5453) % 1; d = .55 + hh(11.3, 1.9) ** 1.3 * 7.; a = (hh(51.7, 2.9) - .5) * 1.5 * (d + .5); C = cam + r * a[:, None] + f * d[:, None]; C[:, 2] = [s.gr(x, y) for x, y in C[:, :2]]; an = s.qd[:, :, 0] * 6.283; sp = .25 + .45 * s.qd[:, :, 1]; up = .75 + .75 * s.qd[:, :, 2]; A = age[:, None]; D = np.stack([C[:, None, 0] + np.cos(an) * sp * A, C[:, None, 1] + np.sin(an) * sp * A, C[:, None, 2] + up * A - 4.9 * A * A * 1.6], -1); vv = np.stack([np.cos(an) * sp, np.sin(an) * sp, up - 15.7 * A], -1) * .012; w = (.0016 + .0007 * d)[:, None, None]; dead = (age > life) | (np.arange(s.ns) > s.ns * amount); D[dead] = (0, 0, -50.); vv[dead] = 0; V = np.stack([D - r * w, D + r * w, D + vv - r * w, D + vv + r * w], 2); s.s.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); s.s.data.update()
class Rings:
    """rings that run over still water where drops fall: at(x, y) on an ellipse of rx, ry round a centre"""
    def __init__(s, centre, rx, ry, mat, n=46, seed=2):
        g = np.random.default_rng(seed); s.c, s.rx, s.ry, s.n = centre, rx, ry, n; s.g = g.random((n, 3)); a = np.linspace(0, 2 * math.pi, 48, endpoint=False); b = np.linspace(0, math.pi, 6); s.a, s.b = a, b; F = []
        for i in range(n * 2):
            o = i * 48 * 6; F += [(o + j * 48 + k, o + j * 48 + (k + 1) % 48, o + (j + 1) * 48 + (k + 1) % 48, o + (j + 1) * 48 + k) for j in range(5) for k in range(48)]
        me = bpy.data.meshes.new('rings'); me.from_pydata([(0, 0, 0)] * (n * 2 * 288), [], F); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True] * len(F)); s.o = bpy.data.objects.new('rings', me); bpy.context.scene.collection.objects.link(s.o)
    def __call__(s, t, amount=1.):
        V = np.zeros((s.n * 2, 6, 48, 3)); g = s.g; cs, sn = np.cos(s.a), np.sin(s.a)
        for i in range(s.n):
            T = .95; k = math.floor(t / T + g[i, 2]); age = (t / T + g[i, 2]) % 1; h = lambda a: (math.sin((g[i, 0] * 977 + k * 13.7) * a) * 43758.5453) % 1; q = h(1.3) * 6.283; r = math.sqrt(h(2.1)) * .88; x, y = s.c[0] + s.rx * r * math.cos(q), s.c[1] + s.ry * r * math.sin(q); room = min(s.rx, s.ry) * max(.05, 1 - r) + .02
            for j in (0, 1):
                R = (age * .34 - j * .045); w = .0055 * (1 - age) ** .8 * (1 - .4 * j)
                if R < .004 or i > s.n * amount: V[i * 2 + j] = (s.c[0], s.c[1], s.c[2] - 1); continue
                R = min(R, room)
                for m, b in enumerate(s.b): V[i * 2 + j, m] = np.stack([x + (R + w * math.cos(b)) * cs, y + (R + w * math.cos(b)) * sn, np.full(48, s.c[2] + w * .42 * math.sin(b) - .0002)], -1)
        s.o.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); s.o.data.update()
