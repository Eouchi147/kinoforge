"""Flames seen from near: thin sheets that always face the camera, torn into tongues by a noise that rises. at: rows of (x, y, z of the foot, width, height)."""
import math
import numpy as np
class Flames:
    def __init__(s, K, at, strength=2.2, name='flames'):
        s.K, s.L = K, []
        for i, (x, y, z, w, h) in enumerate(at):
            m = K.D.materials.new(f'{name}{i}'); m['noair'] = 1; m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; [n.remove(q) for q in list(n)]; o = n.new('ShaderNodeOutputMaterial'); uv = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); l.new(uv.outputs['UV'], sp.inputs[0]); U, V = sp.outputs[0], sp.outputs[1]
            def M(op, a, b=None, c=None, cl=False):
                q = n.new('ShaderNodeMath'); q.operation = op; q.use_clamp = cl
                for k, v in enumerate((a, b, c)):
                    if v is None: continue
                    if isinstance(v, (int, float)): q.inputs[k].default_value = v
                    else: l.new(v, q.inputs[k])
                return q.outputs[0]
            def noise(sx, sy, det, seed): mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, 1); l.new(uv.outputs['UV'], mp.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.; t.inputs['Detail'].default_value = det; l.new(mp.outputs[0], t.inputs['Vector']); return mp, t.outputs[0], seed
            k = w / h; a = noise(9 * k, 2.6, 4, i * 7.3); b = noise(4 * k, 1.5, 2, i * 3.1 + 40); u = M('ADD', U, M('MULTIPLY', M('MULTIPLY', M('SUBTRACT', b[1], .5), V), .9)); side = M('SUBTRACT', 1., M('POWER', M('ABSOLUTE', M('MULTIPLY', M('SUBTRACT', u, .5), 2.1)), 2.2)); d = M('SUBTRACT', M('ADD', M('MULTIPLY', side, .95), M('MULTIPLY', M('SUBTRACT', a[1], .5), 2.6)), M('ADD', M('MULTIPLY', V, 1.45), .22)); foot = M('MULTIPLY', V, 5., cl=True); d = M('MULTIPLY', M('MULTIPLY', d, 1.5, cl=True), foot, cl=True)
            r = n.new('ShaderNodeValToRGB'); E = r.color_ramp.elements; E[0].position = 0; E[0].color = (.55, .03, .002, 1); E[1].position = 1; E[1].color = (1, .60, .19, 1); q = E.new(.45); q.color = (1, .20, .018, 1); l.new(d, r.inputs[0]); e = n.new('ShaderNodeEmission'); l.new(r.outputs[0], e.inputs[0]); l.new(M('MULTIPLY', M('ADD', d, .12), strength), e.inputs[1]); t = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); l.new(M('MULTIPLY', d, .92), mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
            me = K.D.meshes.new(name); me.from_pydata([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, h), (-w / 2, 0, h)], [], [(0, 1, 2, 3)]); uvl = me.uv_layers.new(name='uv'); uvl.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); me.materials.append(m); ob = K.add(name, me, loc=(x, y, z)); ob.visible_shadow = False; ob.visible_diffuse = False; s.L.append((ob, a, b, h))
    def __call__(s, t, cam):
        for ob, a, b, h in s.L:
            ob.rotation_euler.z = math.atan2(cam[1] - ob.location.y, cam[0] - ob.location.x) + math.pi / 2
            for (mp, _, sd), v in ((a, .62), (b, .34)): mp.inputs['Location'].default_value = (sd, -t * v / h * mp.inputs['Scale'].default_value[1], sd * 2)
