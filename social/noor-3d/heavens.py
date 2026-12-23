"""One sky for the long films: a slow fade of colour from the horizon up, a glow where the sun or the last light is, the real Milky Way (NASA), and stars. Every shot sets it anew."""
import math, os
import numpy as np
from kit3d import *
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
#        five colours from the horizon up,                               glow colour, how strong, how wide (dot from), how high,  milky way, stars, power
SKY = dict(
 dusk =(('#4d7396', '#2f5a86', '#153463', '#0a1a3c', '#050b1c'), '#d98a4c', 1., .35, .15, .10, .55, 1.),
 night=(('#1d3a5c', '#142c50', '#0c1e40', '#071430', '#040a1a'), '#35608c', .6, .2, .12, .34, 1., 1.),
 line =(('#16304e', '#0f2444', '#091834', '#050f26', '#03081a'), '#e08a48', 1., .72, .050, .26, .8, 1.),
 dawn =(('#c9a78f', '#8fa3bb', '#5f86b0', '#35639a', '#1c4378'), '#ffb469', 1., .2, .26, .0, .05, 1.1),
 gold =(('#e7c39a', '#b9bcc0', '#86a5c4', '#5484b5', '#2f6199'), '#ffcf8a', 1., .0, .34, 0, 0, 1.3),
 day  =(('#d6dde0', '#b3cbdd', '#86b0d3', '#5690c4', '#2f6fae'), '#ffffff', .5, .3, .4, 0, 0, 1.5),
 cloud=(('#a7adb1', '#8d979f', '#7a8791', '#69767f', '#5b6872'), '#c9c6bd', .5, -.2, .5, 0, 0, 1.))
class Heavens:
    def __init__(s, K, far=3000., seed=4):
        import bmesh
        s.K = K; W = K.world('#000000'); n, l = W.node_tree.nodes, W.node_tree.links; s.bg = n['Background']; N = lambda k: n.new('ShaderNode' + k); c = N('TexCoord'); s.sp = N('SeparateXYZ'); l.new(c.outputs['Generated'], s.sp.inputs[0]); r = s.r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[1].position = .8
        for p in (.09, .22, .42): e.new(p)
        l.new(s.sp.outputs['Z'], r.inputs[0]); s.dt = N('VectorMath'); s.dt.operation = 'DOT_PRODUCT'; l.new(c.outputs['Generated'], s.dt.inputs[0]); s.g, s.z = N('MapRange'), N('MapRange'); s.g.interpolation_type = s.z.interpolation_type = 'SMOOTHERSTEP'; l.new(s.dt.outputs['Value'], s.g.inputs[0]); l.new(s.sp.outputs['Z'], s.z.inputs[0]); m = N('Math'); m.operation = 'MULTIPLY'; l.new(s.g.outputs[0], m.inputs[0]); l.new(s.z.outputs[0], m.inputs[1]); s.pw = N('Math'); s.pw.operation = 'MULTIPLY'; l.new(m.outputs[0], s.pw.inputs[0]); s.w = N('Mix'); s.w.data_type = 'RGBA'; l.new(s.pw.outputs[0], s.w.inputs[0]); l.new(r.outputs[0], s.w.inputs[6])
        s.mp = N('Mapping'); l.new(c.outputs['Generated'], s.mp.inputs[0]); x = N('TexEnvironment'); x.image = K.D.images.load(AS + '/milkyway_2020_4k.jpg', check_existing=True); l.new(s.mp.outputs[0], x.inputs[0]); s.fd = N('MapRange'); s.fd.inputs['From Min'].default_value = .02; s.fd.inputs['From Max'].default_value = .4; l.new(s.sp.outputs['Z'], s.fd.inputs[0]); a = N('Mix'); a.data_type = 'RGBA'; a.blend_type = 'ADD'; l.new(s.fd.outputs[0], a.inputs[0]); l.new(s.w.outputs[2], a.inputs[6]); l.new(x.outputs[0], a.inputs[7]); l.new(a.outputs[2], s.bg.inputs[0])
        me = K.D.meshes.new('s'); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); b.to_mesh(me); b.free(); bv = np.array([v.co[:] for v in me.vertices]); bf = np.array([p.vertices[:] for p in me.polygons]); rng = np.random.default_rng(seed); s.stars, s.sm = [], []
        for g, (num, sz, col, em) in enumerate(((5200, .95, '#dfe8ff', 2.2), (900, 1.35, '#cfe0ff', 5), (110, 1.9, '#ffe9c8', 12), (60, 2.0, '#bcd2ff', 12))):
            z = rng.uniform(.0, 1, num); a = rng.uniform(0, 2 * math.pi, num); d = np.stack([np.sqrt(1 - z * z) * np.cos(a), np.sqrt(1 - z * z) * np.sin(a), z], -1); q = sz * rng.uniform(.55, 1.2, num) * far / 3000; m = K.mat('star%d' % g, col, 1, emit=em); o = K.mesh('stars%d' % g, (bv[None] * q[:, None, None] + d[:, None] * far).reshape(-1, 3), (bf[None] + (np.arange(num) * len(bv))[:, None, None]).reshape(-1, 3), m, smooth=False); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; s.stars.append(o); s.sm.append((m.node_tree.nodes['Principled BSDF'], em))
        s.sun = K.sun((0, 1, -.5), 1); s.moon = K.sun((0, 1, -1), 0, '#a9c4ff', .012)
    def set(s, name, toward=(1, 0), milky=(4.5, 3.679, 3.561), sun=0, height=.1, sunc='#ffb46a', soft=.02, moon=0, moonto=(-.5, .6, -.6), glow=1., power=1.):
        """toward: where on the ground the light is; height: how high the sun stands (its slope)"""
        import mathutils
        c, gc, gs, frm, hi, mw, st, pw = SKY[name]; e = s.r.color_ramp.elements
        for q, h in zip(sorted(e, key=lambda q: q.position), c): q.color = lin(h)
        t = np.array(toward, float); t = t / np.linalg.norm(t); s.dt.inputs[1].default_value = (*t, 0); s.g.inputs['From Min'].default_value = frm; s.g.inputs['From Max'].default_value = 1; s.z.inputs['From Min'].default_value = hi; s.z.inputs['From Max'].default_value = -.10; s.pw.inputs[1].default_value = gs * glow; s.w.inputs[7].default_value = lin(gc); s.mp.inputs['Rotation'].default_value = milky; s.fd.inputs['To Max'].default_value = mw; s.bg.inputs[1].default_value = pw * power
        for o, (p, em) in zip(s.stars, s.sm): o.hide_render = st == 0; p.inputs['Emission Strength'].default_value = em * st
        aim = lambda o, v: setattr(o, 'rotation_euler', mathutils.Vector(v).to_track_quat('-Z', 'Y').to_euler()); s.sun.data.energy = sun; s.sun.data.color = lin(sunc)[:3]; s.sun.data.angle = soft; aim(s.sun, (-t[0], -t[1], -height)); s.moon.data.energy = moon; aim(s.moon, moonto)
def haze(K, mats, near, far, colour, most):
    """The air between: far things take the colour of the horizon. Made with kit3d mat(haze=...)."""
    for m in mats:
        for q in m.node_tree.nodes:
            if q.type == 'MAP_RANGE' and any(l.from_node.type == 'CAMERA' for l in m.node_tree.links if l.to_node == q): q.inputs['From Min'].default_value = near; q.inputs['From Max'].default_value = far; q.inputs['To Max'].default_value = most
        m.node_tree.nodes['HAZE'].inputs['Color'].default_value = lin(colour)
