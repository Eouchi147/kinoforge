"""One Line, "Like these two fingers" (Sahih al-Bukhari 5304): very small boots stand alone in the rain at a door. It opens. Inside the boots of a family stand in a row, and between them there is one free place, just as wide as those two."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-orphan', lead=.9, wait={2: .3, 3: 1.}, top=True, up=190, logo=1300, src=1); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .6}
G = np.random.default_rng(44); OPEN = W.word(1, 'takes') - .2; OPENED = OPEN + 3.4; GX = .055
NR = 420; RX = np.stack([G.uniform(-1.3, 1.3, NR), G.uniform(-1.9, -.12, NR), G.uniform(0, 1, NR)], -1); VR = 5.2; HR_ = 2.6  # rain: every streak falls again and again, elsewhere each time
ND = 90; DT = G.uniform(.9, 1.7, ND); DP = G.uniform(0, 1.7, ND)
def drops(t):
    """(x, y, age) of the drops that have just hit the ground"""
    O = []
    for k in range(ND):
        n = math.floor((t + DP[k]) / DT[k]); g = (math.sin(12.9898 * (k + 1) + 78.233 * n) * 43758.5453) % 1; h = (math.sin(39.346 * (k + 1) + 11.135 * n) * 24634.6345) % 1; O.append((-1.1 + 2.2 * g, -1.25 + 1.12 * h, (t + DP[k]) - n * DT[k]))
    return O
gx, gy = np.linspace(-1.15, 1.15, 460), np.linspace(-1.5, -.06, 330); X, Y = np.meshgrid(gx, gy)
def boots(K, at, k, col, turn=0., gap=.012, low=1.):
    """one pair, k times the size of a grown man's, in its own colour"""
    e = K.empty('pair', at); e.rotation_euler = (0, 0, turn); O = []
    for s, n in ((-1, 'l'), (1, 'r')):
        me = prop(K, f'rubber_boots:boots_{n}').copy(); m = me.materials[0].copy(); me.materials[0] = m; nd, l = m.node_tree.nodes, m.node_tree.links; b = next(x for x in nd if x.type == 'BSDF_PRINCIPLED'); c = b.inputs['Base Color']; h = nd.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = 0; h.inputs['Value'].default_value = 1.6; src = c.links[0].from_socket; l.new(src, h.inputs['Color']); x = nd.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MIX'; x.inputs[0].default_value = .88; l.new(h.outputs[0], x.inputs[6]); x.inputs[7].default_value = lin(col); l.new(x.outputs[2], c)
        for q in list(b.inputs['Roughness'].links): l.remove(q)
        b.inputs['Roughness'].default_value = .22; b.inputs['Coat Weight'].default_value = .3; o = K.add('boot', me, loc=(s * (me['size'][0] / 2 * k + gap / 2), .01 * s * k, 0), rot=(0, 0, s * .06), par=e); o.scale = (k * (1 + .28 * (1 - low) / .3), k, k * low); O.append(o)
    return e, O
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#7f9cc4', .85); st = tile(K, 'pave', 'cobblestone_floor_08', 1.1, '#7f8893', rough=.32, bump=1.3); hh = noise(X * 5 + 9, Y * 5 + 9, 3, 6); K.grid('ground', X, Y, .016 * (hh - .52), st); K.box('far', (6, 3, .02), st, 0, loc=(0, -3.0, -.02))
    S['w'] = K.grid('puddle', X, Y, X * 0, K.mat('pud', '#0a0d10', .02, IOR=1.6)).data; wl = tile(K, 'wall', 'worn_plaster_wall', 1.5, '#6d7f8f', rough=.8)
    for a, b, c, d in ((-3, -.44, -.05, 3), (.44, 3, -.05, 3), (-.44, .44, 2.05, 3)): K.box('wall', (b - a, .22, d - c), wl, .004, loc=((a + b) / 2, .11, (c + d) / 2))
    wd = tile(K, 'frame', 'weathered_brown_planks', .9, '#7a5a44', rough=.6, bump=1.2)
    for x in (-.44, .44): K.box('jamb', (.07, .15, 2.1), wd, .006, loc=(x, .05, 1.0))
    K.box('sill', (1.02, .34, .055), tile(K, 'sill', 'stone_floor', .8, '#9aa0a6', rough=.35, bump=1.2), .010, loc=(0, .0, .012)); K.box('floor', (3, 2.2, .04), tile(K, 'floor', 'old_wooden_floor_01', 1.3, '#c79a70', bump=.8, coat=.1), 0, loc=(0, 1.27, .018)); K.box('back', (3, .05, 3), tile(K, 'back', 'beige_wall_001', 1.8, '#e8c79a', rough=.95), 0, loc=(0, 1.75, 1.5)); K.box('skirt', (3, .02, .13), wd, .004, loc=(0, 1.715, .10)); K.box('ceil', (3, 2.4, .05), wl, 0, loc=(0, 1.3, 2.5))
    for x in (-1.5, 1.5): K.box('side', (.05, 2.2, 3), K.D.materials['back'], 0, loc=(x, 1.3, 1.5))
    d = S['door'] = K.empty('door', (-.402, .085, 0)); dw = tile(K, 'door', 'brown_planks_03', .9, '#4f7480', rough=.55, bump=1.3); ir = K.mat('iron', '#1b1b1d', .45, .8, bump=(90, .5, .001))
    for i in range(5): K.box('pl', (.158, .038, 1.98), dw, .005, loc=(.081 + i * .161, 0, 1.035 + .003 * (i % 2)), par=d)
    for z in (.32, 1.62): K.box('band', (.70, .012, .055), ir, .004, loc=(.36, -.024, z), par=d); [K.lathe('nail', [(.011, 0), (.009, .005), (0, .007)], ir, 16, loc=(.06 + .15 * q, -.030, z), rot=(math.pi / 2, 0, 0), par=d) for q in range(5)]
    K.lathe('knob', [(.0, 0), (.020, 0), (.018, .006), (.009, .012), (.009, .035), (.024, .045), (.026, .058), (.018, .070), (0, .073)], K.mat('br', '#b8873a', .3, 1.), 40, loc=(.745, -.019, .98), rot=(math.pi / 2, 0, 0), par=d); mt = K.mat('mat', '#7a5a38', .95, bump=(260, 1., .004)); K.box('mat', (.98, .40, .014), mt, .006, loc=(.03, .60, .044))
    S['tiny'], O = boots(K, (GX, -.40, .004), .44, '#d8261c', -.10, .008, .70); fl = .0505; r = lambda x, k, c, t, w=1.: boots(K, (x, .60, fl), k, c, t, .014, w); r(-.225, .92, '#31503a', .03); r(.262, .72, '#d99a2a', -.04); r(.435, .56, '#2f6f9a', .05, .85)  # the free place is at GX
    S['lamp'] = K.area((.35, 1.15, 1.95), (.02, .0, .0), .16, 42., '#ffb870'); S['lamp2'] = K.point((-.5, 1.2, 1.7), 5., '#ffb878', .12); K.area((-1.4, -2.2, 2.4), (0, 0, .2), 1.6, 95., '#8fb0e0')
    m = K.D.materials.new('rain'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); t = n.new('ShaderNodeBsdfTransparent'); g = n.new('ShaderNodeBsdfTranslucent'); g.inputs[0].default_value = (.85, .9, 1, 1); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (.5, .62, .8, 1); e.inputs[1].default_value = .10; a = n.new('ShaderNodeAddShader'); l.new(g.outputs[0], a.inputs[0]); l.new(e.outputs[0], a.inputs[1]); x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = .30; l.new(t.outputs[0], x.inputs[1]); l.new(a.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0])
    S['rain'] = K.mesh('rain', np.random.rand(NR * 4, 3), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(NR)], m, smooth=False); S['rain'].visible_shadow = False; b = K.lathe('bead', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], clear(K, 'bead', '#ffffff', 1.33), 10); b.hide_render = True; S['bd'] = [K.add('bead', b.data) for _ in range(ND * 2)]; S['cam'] = K.cam(50, 3.2); return S
CAM = [(0, (.20, -1.02, .22), (GX, -.38, .080), 52, 2.8), (OPEN, (.16, -1.10, .28), (GX, -.36, .090), 50, 3.2), (OPENED + .3, (.10, -1.62, .60), (.05, .02, .13), 47, 4.5), (W.a(3) + .3, (.07, -1.48, .62), (.055, .12, .10), 48, 4.5), (DURATION, (.06, -1.36, .60), (.055, .16, .09), 48, 4.5)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; a = .035 + .012 * math.sin(1.7 * t) * (t < OPEN) + 1.72 * ease(OPEN, OPENED, t) - .05 * math.exp(-max(0, t - OPENED) / .5) * math.sin(5 * max(0, t - OPENED)); S['door'].rotation_euler = (0, 0, a); D = drops(t); h = .0006 * np.sin(40 * X + 3 * t) * np.sin(33 * Y - 2 * t)
    for x, y, u in D:
        if u < .75:
            r = np.hypot(X - x, Y - y); k = r < .20; s = r[k] - .22 * u; h[k] += .0016 * np.exp(-(s / .012) ** 2) * np.cos(2 * math.pi * s / .016) * math.exp(-u / .22)
    setv(S['w'], np.stack([X, Y, h - .0008], -1))
    for j, o in enumerate(S['bd']): x, y, u = D[j // 2]; q = j * 2.4; v = .55 + .35 * math.sin(q * 3); z = v * u - 4.9 * u * u; o.hide_render = bool(z < 0 or u < .015); o.location = (x + .16 * u * math.cos(q), y + .16 * u * math.sin(q), z); o.scale = (.0016 + .0008 * math.sin(q),) * 3
    z = HR_ * (1 - ((RX[:, 2] + t * VR / HR_) % 1.)); n = np.floor(RX[:, 2] + t * VR / HR_); x = -1.3 + 2.6 * ((RX[:, 0] / 2.6 + .5 + n * .618) % 1.); y = -1.9 + 1.76 * (((RX[:, 1] + 1.9) / 1.76 + n * .381) % 1.); w, L = .0007, .085; V = np.stack([np.stack([x + s * w, y, z + q * L], -1) for s, q in ((-1, 0), (1, 0), (1, 1), (-1, 1))], 1).reshape(-1, 3); setv(S['rain'].data, V)
    k = ease(OPEN + .8, OPENED + .4, t); shoot(S, CAM, t, mix(-.13, -.16, k), focus=mix(np.array((GX, -.42, .08)), np.array((GX, mix(-.40, .45, ease(W.b(2) - 1.2, W.a(3) + .3, t)), .08)), k))
