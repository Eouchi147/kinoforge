"""Makkah at night, about the year 600: the town from above with its oil lamps (the closed market street is alive_lane). Moonlight and lamps only.
Everybody in it is nameless and seen from behind."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive_market'))
import numpy as np
SHOTS = [dict(name='town', dur=1.375)]
SETTINGS = {'samples': 32, 'look': 'AgX - Medium High Contrast', 'exposure': 1.0, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
MOON = dict(sun=(.55, .62), high=.62, power=.75, warm=(.46, .62, 1.), sky=(.006, .012, .034), skyp=1.)
def night(bpy, w):
    """the sky of the night, a little lighter over the hills, with its stars"""
    t = w.node_tree; r = [n for n in t.nodes if n.type == 'VALTORGB'][0].color_ramp; r.elements[0].color = (.030, .040, .066, 1); r.elements[1].color = (.013, .020, .046, 1); r.elements[2].color = (.005, .010, .028, 1)
    N, l = t.nodes, t.links; c = N.new('ShaderNodeTexCoord'); v = N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 190; l.new(c.outputs['Generated'], v.inputs['Vector']); m = N.new('ShaderNodeMapRange'); m.inputs['From Min'].default_value = .085; m.inputs['From Max'].default_value = .02; l.new(v.outputs['Distance'], m.inputs[0]); q = N.new('ShaderNodeSeparateColor'); l.new(v.outputs['Color'], q.inputs[0]); p = N.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 7; l.new(q.outputs[0], p.inputs[0]); a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; l.new(m.outputs[0], a.inputs[0]); l.new(p.outputs[0], a.inputs[1])
    e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (.80, .88, 1, 1); s = N.new('ShaderNodeMath'); s.operation = 'MULTIPLY'; s.inputs[1].default_value = 5; l.new(a.outputs[0], s.inputs[0]); l.new(s.outputs[0], e.inputs[1]); b = t.nodes['Background']; x = N.new('ShaderNodeAddShader'); l.new(b.outputs[0], x.inputs[0]); l.new(e.outputs[0], x.inputs[1]); l.new(x.outputs[0], t.nodes['World Output'].inputs[0])
def lit(T, share=.42, power=2.6):
    """light behind some of the windows and doors: every house has its own number, and only a share of them is awake"""
    m = T.mat('inside'); t = m.node_tree; b = t.nodes['Principled BSDF']; o = t.nodes.new('ShaderNodeObjectInfo'); c = t.nodes.new('ShaderNodeMath'); c.operation = 'LESS_THAN'; c.inputs[1].default_value = share; t.links.new(o.outputs['Random'], c.inputs[0]); k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = power; t.links.new(c.outputs[0], k.inputs[0]); b.inputs['Emission Color'].default_value = (1., .36, .085, 1); t.links.new(k.outputs[0], b.inputs['Emission Strength'])
class Lamp:
    """a small oil lamp that stands on something, its flame alive"""
    def __init__(s, K, at, power=5., seed=0, size=1., turn=0.):
        import bpy; e = K.empty('lamp', at); e.scale = (size,) * 3; e.rotation_euler.z = turn; K.siraj('siraj', par=e); s.f = K.flame('flame', .046, .0085, 9, loc=(.0715, 0, .0375), par=e); s.l = K.point((at[0] + .0715 * size * math.cos(turn), at[1] + .0715 * size * math.sin(turn), at[2] + .075 * size), power, '#ff9a45', .018); s.p = power; s.k = seed
    def __call__(s, t, cam=None): f = 1 + .10 * math.sin(t * 9.1 + s.k) + .07 * math.sin(t * 15.7 + s.k * 2.3) + .05 * math.sin(t * 27 + s.k); s.l.data.energy = s.p * f
class Fire:
    """a cooking fire: sticks, embers, tongues of flame"""
    def __init__(s, bpy, T, at, power=60., r=.28, seed=0):
        import wear; g = np.random.default_rng(seed); s.at = np.array(at, float); s.p = power; s.k = seed; T.put([wear.tube([s.at + [r * 1.5 * math.cos(a), r * 1.5 * math.sin(a), .03], s.at + [-.08 * math.cos(a), -.08 * math.sin(a), .16]], .024, 'pole', 7, uv=(1, 1)) for a in np.linspace(0, 6.28, 8)[:-1] + g.normal(size=7) * .2], 'sticks')
        m = bpy.data.materials.new('fire'); m.use_nodes = True; m['noair'] = 1; t = m.node_tree; n, l = t.nodes, t.links; [n.remove(x) for x in list(n)]; o = n.new('ShaderNodeOutputMaterial'); e = n.new('ShaderNodeEmission'); u = n.new('ShaderNodeTexCoord'); z = n.new('ShaderNodeSeparateXYZ'); l.new(u.outputs['UV'], z.inputs[0]); c = n.new('ShaderNodeValToRGB'); q = c.color_ramp.elements; q[0].color = (1, .44, .045, 1); q[1].color = (.62, .03, .001, 1); q_ = q.new(.42); q_.color = (1, .19, .008, 1); l.new(z.outputs[1], c.inputs[0]); l.new(c.outputs[0], e.inputs[0]); e.inputs[1].default_value = 1.15  # brighter than this the flames turn into a flat white shape
        tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader'); w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; f = n.new('ShaderNodeMath'); f.operation = 'MAXIMUM'; l.new(w.outputs['Facing'], f.inputs[0]); l.new(z.outputs[1], f.inputs[1]); l.new(f.outputs[0], mx.inputs[0]); l.new(e.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0]); s.t = []; a = np.linspace(0, 2 * math.pi, 14); v = np.linspace(0, 1, 18); s.v = v; s.a = a
        for i in range(14):
            P = np.zeros((18, 14, 3)); gv, gf, gu, _ = wear.grid(P, 'x'); me = bpy.data.meshes.new('tongue'); me.from_pydata(gv.tolist(), [], [tuple(int(k) for k in f_) for f_ in gf]); me.materials.append(m); uv = me.uv_layers.new(name='uv'); L = np.concatenate([np.asarray(f_) for f_ in gf]); hv = np.repeat(v, 14)[L]; uv.data.foreach_set('uv', np.stack([0 * hv, hv], -1).reshape(-1).astype(np.float32)); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); ob = bpy.data.objects.new('tongue', me); bpy.context.scene.collection.objects.link(ob); ob.visible_shadow = False; s.t.append((me, g.normal(size=2) * r * .42, g.uniform(.22, .66), g.uniform(0, 7), g.uniform(.030, .072)))
        d = bpy.data.lights.new('fire', 'POINT'); d.color = (1, .40, .12); d.shadow_soft_size = .16; s.l = bpy.data.objects.new('fire', d); s.l.location = s.at + [0, 0, .42]; bpy.context.scene.collection.objects.link(s.l)
    def __call__(s, t, cam=None):
        s.l.data.energy = s.p * (1 + .16 * math.sin(t * 8.3 + s.k) + .11 * math.sin(t * 13.9 + 2 * s.k) + .07 * math.sin(t * 23)); s.l.location.x = s.at[0] + .04 * math.sin(t * 7)
        for me, off, h, ph, w in s.t:
            hh = h * (.78 + .30 * math.sin(t * 7.7 + ph) + .12 * math.sin(t * 17 + ph * 2)); R = w * np.sin(np.pi * np.clip(s.v * .93 + .07, 0, 1)) ** .8 * (1 - s.v * .45); X = off[0] + .07 * s.v ** 1.4 * np.sin(t * 9 + ph - s.v * 4.5); Y = off[1] + .07 * s.v ** 1.4 * np.cos(t * 8 + ph * 1.7 - s.v * 4); P = np.stack([X[:, None] + R[:, None] * np.cos(s.a), Y[:, None] + R[:, None] * np.sin(s.a), np.repeat((s.v * hh)[:, None], len(s.a), 1) + .05], -1) + s.at; me.vertices.foreach_set('co', P.reshape(-1).astype(np.float32)); me.update()
def glow(m, T, g, roofs, here):
    """doors that stand open with a lamp behind them, all over the town, each with its warm patch on the ground"""
    import bpy; import wear
    k = bpy.data.materials.new('doorlight'); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.05, .02, .01, 1); b.inputs['Emission Color'].default_value = (1., .30, .055, 1); b.inputs['Emission Strength'].default_value = 1.1; n = 0; T._t['doorlight'] = k
    for i, (x, y, z, an, a, b_) in enumerate(roofs):
        d = math.hypot(x - here[0], y - here[1])
        if d < 7 or g.random() > .62: continue
        c = math.cos(an + math.pi / 2); s_ = math.sin(an + math.pi / 2); f = -1 if (s_ * (y - here[1] + 12) * 0 + c * 1) > 0 else 1; h = m.ground(x, y); o = g.uniform(-.28, .28) * a; q = b_ / 2 + .06; w = g.uniform(.30, .5); e = 1.9 if i % 3 else .5; lo = 0. if i % 3 else 1.5
        P = np.array([[(o - w) * c - f * q * s_, (o - w) * s_ + f * q * c, lo], [(o + w) * c - f * q * s_, (o + w) * s_ + f * q * c, lo], [(o - w) * c - f * q * s_, (o - w) * s_ + f * q * c, lo + e], [(o + w) * c - f * q * s_, (o + w) * s_ + f * q * c, lo + e]]) + [x, y, h]
        T.put([wear.grid(P.reshape(2, 2, 3), 'doorlight')], 'door', smooth=False)
        if n < 40 and d < 70: n += 1; m.K.point((x + o * c - f * (q + .5) * s_, y + o * s_ + f * (q + .5) * c, h + 1.3), 14, '#ff8f3c', .25)
def town(bpy, ctx):
    import set as M, town as T
    m = M.City(**MOON); night(bpy, bpy.context.scene.world); lit(T); g = np.random.default_rng(3); near = sorted(m.roofs, key=lambda q: math.hypot(q[0] + 14, q[1] + 34))
    for i, (x, y, z, an, a, b) in enumerate(near[:26]):
        if i % 3 == 0: c, s = math.cos(an + math.pi / 2), math.sin(an + math.pi / 2); d = (-1) ** i * b * .56; m.S.append(Lamp(m.K, (x - s * d, y + c * d, m.ground(x, y) + 1.5), 16., i, 1.6))
    x, y, z, an, a, b = near[2]; m.S.append(Fire(bpy, T, (x, y, z + .02), 75, .26, 4))
    for i, q in enumerate(np.linspace(.4, 5.4, 5)): m.C.add(['elder', 'man', 'woman', 'man', 'elder'][i], ['m_gestic_talk_relaxed_01', 'm_crouch_gestic', 'f_idle_look_around_01', 'm_crouch_gestic', 'm_gestic_listen_neutral_01' if False else 'm_idle_look_around_01'][i], () if i == 2 else ('turban', 'veil'), at=(x + 1.25 * math.cos(q), y + 1.25 * math.sin(q), z), face=math.degrees(q) - 90, phase=i * 17, robe=['cream', 'wool', 'rust', 'olive', 'sand'][i], head=['madder', 'linen', 'indigo', 'saffron', 'cream'][i])
    for w in bpy.data.materials:  # smoke only shows what little light there is
        if w.name.startswith('smoke'): [setattr(n.inputs[0], 'default_value', (.030, .036, .055, 1)) for n in w.node_tree.nodes if n.type == 'EMISSION']
    glow(m, T, g, m.roofs, (x, y)); T.haze(col=(.020, .030, .058), far=420., most=.80, power=1.); T.finish(); return dict(m=m, fire=(x, y, z))
def build(bpy, ctx):
    st = town(bpy, ctx); st['cam'] = st['m'].K.cam(30); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; m = st['m']; x, y, z = st['fire']; mix = lambda a, b: tuple(p + (r - p) * u for p, r in zip(a, b)); loc = mix((x - 7.5, y - 13.5, z + 6.4), (x - 5.6, y - 11.2, z + 5.2)); m.K.look(st['cam'], loc, mix((x + 4, y + 14, z - 2.5), (x + 4, y + 14, z - 2.2))); m.set(t + 1.5, loc)
