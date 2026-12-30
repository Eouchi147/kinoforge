"""The night of the journey, the sky (The Road): the stars over the sleeping town under the verse; then up through moonlit clouds, a sea of clouds, and higher where only thin veils and stars are left. Only the sky that everybody can see: no being, no door, no house, no light that could be taken for one."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
B = stage.load('cv_night', 'cave_night/blender.py'); SHOTS = stage.shots('road', 'sky'); SETTINGS = dict(B.SETTINGS, samples=40); mix, S_ = stage.mix, stage.soft
MOON = dict(sun=(-.80, .55), high=.24, power=4.2, warm=(.62, .76, 1.), sky=(.006, .012, .034), glow=0.)
def clouds(bpy, name, z0, z1, size, k, thick, seed, box=(16000, 16000)):
    """real clouds: a volume between two heights, torn by noise; k: how much of the sky they fill"""
    me = bpy.data.meshes.new(name); a, b = box; V = [(x * a, y * b, z) for z in (z0, z1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; me.from_pydata(V, [], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    m = bpy.data.materials.new(name); m['noair'] = 1; m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = lambda ty, **q: [n := t.nodes.new('ShaderNode' + ty), [setattr(n, i, j) for i, j in q.items()]][0]; l = t.links.new; out = N('OutputMaterial'); s = N('VolumeScatter'); s.inputs['Color'].default_value = (.98, .98, 1., 1); s.inputs['Anisotropy'].default_value = .35; l(s.outputs[0], out.inputs['Volume'])
    def ma(op, a_, b_=None, clamp=False):
        n = N('Math', operation=op); n.use_clamp = clamp
        for i, v in enumerate((a_, b_)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: l(v, n.inputs[i])
        return n.outputs[0]
    g = N('NewGeometry'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (1 / size, 1 / size, 1.5 / size); mp.inputs['Location'].default_value = (seed * 3.7, seed * 1.9, 0); l(g.outputs['Position'], mp.inputs[0]); no = N('TexNoise'); no.inputs['Scale'].default_value = 1; no.inputs['Detail'].default_value = 7; no.inputs['Roughness'].default_value = .56; l(mp.outputs[0], no.inputs['Vector']); bg = N('TexNoise'); bg.inputs['Scale'].default_value = .22; bg.inputs['Detail'].default_value = 2; l(mp.outputs[0], bg.inputs['Vector'])
    sp = N('SeparateXYZ'); l(g.outputs['Position'], sp.inputs[0]); h = ma('DIVIDE', ma('SUBTRACT', sp.outputs[2], z0), z1 - z0); f = ma('ADD', no.outputs[0], ma('MULTIPLY', ma('SUBTRACT', bg.outputs[0], .5), .75)); top = ma('POWER', h, 1.6); d = ma('SUBTRACT', ma('ADD', f, k - .5), ma('ADD', ma('MULTIPLY', top, .52), .25)); d = ma('MULTIPLY', d, 9., True); base = ma('MULTIPLY', h, 9., True); l(ma('MULTIPLY', ma('MULTIPLY', d, base), thick), s.inputs['Density']); m.cycles.volume_step_rate = 2. if hasattr(m.cycles, 'volume_step_rate') else 1.; me.materials.append(m); return o, mp.inputs['Location']
def build(bpy, ctx):
    st = B.build(bpy, ctx) if 'only' not in ctx else dict(); S = bpy.context.scene; before = list(S.collection.all_objects); st['down'] = [o for o in before if not o.hide_render]; st['low'] = clouds(bpy, 'sea', 900., 1560., 640., .57, .020, 2); st['mid'] = None; st['mine'] = None; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; S = bpy.context.scene
    st['low'][0].hide_render = n == 'stars'
    if n == 'stars':
        B.frame(bpy, stage.alias(ctx, {'stars': 'roofs'}), st, i, t); k = S_((tt - 1.) / 21.); m = st['m']; [setattr(a['o'], 'hide_render', True) for a in m.C.actors if a['o'].name.split('.')[0] in ('man', 'elder', 'woman')]; stage.aim(m.K, st['cam'], 0, mix((-37, -60, 10.2), (-34, -56.5, 12.6), u), (0, 0, 0), mix((-6, -21, 4.0), (-4, -18.5, 33.), k), lens=28); st['share'].default_value = .17 - .08 * u; S.view_settings.exposure = 1.15 + .15 * k; return
    if st['mine'] != 'up':
        st['mine'] = 'up'; [setattr(o, 'hide_render', True) for o in st['down']]; cv = stage.load('cv', 'alive_caravan/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); st['sky'] = cv.heaven(**MOON); ns.night(bpy, st['sky']['w']); st['turn'] = mount.stars(bpy, st['sky']['w'], k=.8, rot=mount.milky(85, 38, 150)); S.view_settings.exposure = 1.1; from kit3d import Kit; st['c'] = Kit(bpy).cam(28, 0)
    c = st['c']; S.camera = c; z = {'up': 1260 + 430 * u ** .8, 'cloud1': 1660 + 120 * u, 'cloud3': 1860 + 420 * S_(u)}[n]; import mathutils; c.location = ({'up': 0, 'cloud1': 900, 'cloud3': -2200}[n], 46 * tt + {'up': 0, 'cloud1': 150, 'cloud3': 900}[n], z); c.rotation_euler = mathutils.Vector((.05, 1., {'up': .16 - .10 * u, 'cloud1': -.05 + .03 * u, 'cloud3': .06 + .16 * S_(u)}[n])).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = 26; c.data.clip_end = 60000; c.data.dof.use_dof = False
    if q['shot']['name'] == 'cloud3~b': c.location = (3400, 2100 + 46 * tt, 2240 + 160 * S_(u)); c.rotation_euler = mathutils.Vector((-.62, 1., .05 + .05 * S_(u))).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = 38  # the second camera
