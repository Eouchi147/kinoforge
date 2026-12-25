"""One Line: what several films of the series share beside table.py: a window the sun comes through, clear glass, water, dust in the air, the camera."""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from table import *; import when
try: import mathutils
except ImportError: mathutils = None  # `python3 blender.py` alone writes only the film's time.js
def clear(K, name, col='#ffffff', ior=1.45, rough=0., shade=.92):
    """glass or water that lets the sun through (a plain refraction shader throws a black shadow)"""
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); g = n.new('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value = lin(col); g.inputs['IOR'].default_value = ior; g.inputs['Roughness'].default_value = rough; t = n.new('ShaderNodeBsdfTransparent'); c = lin(col); t.inputs[0].default_value = (c[0] * shade, c[1] * shade, c[2] * shade, 1)
    p = n.new('ShaderNodeLightPath'); a = n.new('ShaderNodeMath'); a.operation = 'MAXIMUM'; l.new(p.outputs['Is Shadow Ray'], a.inputs[0]); l.new(p.outputs['Is Diffuse Ray'], a.inputs[1]); x = n.new('ShaderNodeMixShader'); l.new(a.outputs[0], x.inputs[0]); l.new(g.outputs[0], x.inputs[1]); l.new(t.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0]); return m
def window(K, to, at, size=(.9, 1.3), bars=(2, 3), power=6., col='#ffc27a', ang=.012, far=3., bar=.045, room=6.):
    """The sun, let in by one window. at: direction from the thing to the sun; to: the middle of the patch of light. The window itself stands outside the picture; only its light is seen."""
    d = mathutils.Vector(at).normalized(); K.day = K.sun(tuple(-d), power, col, ang); c = mathutils.Vector(to) + d * far; e = K.empty('win', tuple(c)); q = d.to_track_quat('Z', 'Y'); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = q; b = K.mat('gobo', '#050505', 1.); w, h = size; O = []
    for s in (-1, 1): O.append(K.box('g', (room, room, .01), b, 0, loc=(s * (w / 2 + room / 2), 0, 0), par=e)); O.append(K.box('g', (w, room, .01), b, 0, loc=(0, s * (h / 2 + room / 2), 0), par=e))
    for i in range(1, bars[0]): O.append(K.box('g', (bar, h, .01), b, 0, loc=(-w / 2 + w * i / bars[0], 0, 0), par=e))
    for i in range(1, bars[1]): O.append(K.box('g', (w, bar, .01), b, 0, loc=(0, -h / 2 + h * i / bars[1], 0), par=e))
    for o in O:
        for v in ('visible_camera', 'visible_diffuse', 'visible_glossy', 'visible_transmission'): setattr(o, v, False)
    return e
def air(K, size, loc, dens=.02, ani=.35, col='#ffffff'):
    """a little dust in the air, so a beam of light can be seen"""
    m = K.D.materials.new('air'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); v = n.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = dens; v.inputs['Anisotropy'].default_value = ani; v.inputs['Color'].default_value = lin(col); l.new(v.outputs[0], n['Material Output'].inputs['Volume']); return K.box('air', size, m, 0, loc=loc)
def motes(K, box, n=60, r=.0006, col='#fff0d0', emit=.0, seed=4):
    """specks of dust that hang and drift: returns fn(t)"""
    g = np.random.default_rng(seed); lo, hi = np.array(box[0], float), np.array(box[1], float); P = g.uniform(lo, hi, (n, 3)); V = g.normal(0, .006, (n, 3)) + (0, 0, .002); W = g.uniform(0, 6.3, (n, 3)); m = K.mat('mote', col, .9, emit=emit); o = [K.lathe('mote', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], m, 6) for _ in range(1)][0]; S = g.uniform(.4, 1.3, n) * r; O = [K.add('mote', o.data) for _ in range(n)]; o.hide_render = True
    def f(t):
        q = P + V * t + .008 * np.sin(W + t * .5); q = lo + np.mod(q - lo, hi - lo)
        for a, b, c in zip(O, q, S): a.location = b; a.scale = (c,) * 3
    return f
def shoot(S, CAM, t, shift=0., sway=1., focus=None):
    """the one camera: along CAM (time, from, to, lens, f-stop, [focus point is `to` when nothing else is said])"""
    K = S['K']; q = path(CAM, t); p = q[:3] + sway * np.array([.0025 * nz(t * .05, 1), 0, .0018 * nz(t * .06, 4)]); K.look(S['cam'], tuple(p), tuple(q[3:6]), lens=float(q[6])); d = S['cam'].data; d.shift_y = shift; d.dof.use_dof = True; d.dof.aperture_fstop = float(q[7]); d.dof.focus_distance = float(np.linalg.norm(np.array(q[3:6] if focus is None else focus) - p))
def keys(t, *P):
    """soft steps through (time, value) pairs"""
    if t <= P[0][0]: return P[0][1]
    for (a, x), (b, y) in zip(P, P[1:]):
        if t < b: return mix(x, y, ease(a, b, t))
    return P[-1][1]
def setv(me, V): me.vertices.foreach_set('co', np.asarray(V, np.float32).reshape(-1)); me.update()
def bay(K, y, x, z, sky, power=1., bars=(3, 3), wall=None, frame='#2a1d15', bar=.05, deep=.16, glow=None):
    """A wall across the room with a real opening (x, z: from, to), wooden bars, and the sky behind it: sky = [(height 0..1, colour), ...], brightest colours give the light. glow (watts, colour): the soft light that comes in with it"""
    w = wall or tile(K, 'baywall', 'worn_plaster_wall', 2.2, '#8a6a58', rough=.95); f = K.mat('bayfr', frame, .55); (a, b), (c, e) = x, z
    for u, v, p, q in ((-6, a, -3, 6), (b, 6, -3, 6), (a, b, -3, c), (a, b, e, 6)): K.box('wall', (v - u, deep, q - p), w, 0, loc=((u + v) / 2, y + deep / 2, (p + q) / 2))
    for u in (a, b): K.box('bar', (bar * 1.3, .07, e - c), f, .006, loc=(u, y + .05, (c + e) / 2))
    for v in (c, e): K.box('bar', (b - a, .07, bar * 1.3), f, .006, loc=((a + b) / 2, y + .05, v))
    for i in range(1, bars[0]): K.box('bar', (bar, .05, e - c), f, .006, loc=(a + (b - a) * i / bars[0], y + .05, (c + e) / 2))
    for i in range(1, bars[1]): K.box('bar', (b - a, .05, bar * .8), f, .006, loc=((a + b) / 2, y + .05, c + (e - c) * i / bars[1]))
    def tx(n, l, p):
        t = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(t.outputs['Generated'], s.inputs[0]); l.new(s.outputs[2], r.inputs[0]); q = r.color_ramp.elements; q[0].position, q[0].color = sky[0][0], lin(sky[0][1]); q[1].position, q[1].color = sky[-1][0], lin(sky[-1][1])
        for h, k in sky[1:-1]: q.new(h).color = lin(k)
        l.new(r.outputs[0], p.inputs['Emission Color'])
    m = K.mat('baysky', '#000000', 1, emit=power, tex=tx); o = K.box('sky', (b - a + 1.6, .01, e - c + 1.2), m, 0, loc=((a + b) / 2, y + deep + .5, (c + e) / 2)); o.visible_shadow = False
    if glow: K.area(((a + b) / 2, y - .08, (c + e) / 2), ((a + b) / 2, y - 2, (c + e) / 2 - .9), b - a, glow[0], glow[1], e - c)
    return m
