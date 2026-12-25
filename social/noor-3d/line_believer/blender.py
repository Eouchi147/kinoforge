"""One Line, "How strange is the believer" (Sahih Muslim 2999): an old wooden toy with a round, heavy foot, in a morning room. A pomegranate rolls in and bumps it: it bows, and stands. An iron ball comes from the other side and strikes it almost flat: it swings, and stands. In the end both lie there, and it stands between them."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-believer', lead=.7, gap=.5, wait={3: .9, 4: 1.5, 5: .8}, top=True, ink=1, up=262, srcy=200, logo=285, src=1); DURATION = W.dur
SETTINGS = {'samples': 48, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .16}
SC = 1.2; R = .046 * SC; RF, RI = .0420, .0360; JOY = W.a(3) + .35; HIT = W.word(4, 'comes') + .25
def swing():
    """a heavy foot: whatever it is given, it comes back (the equation of a pendulum, solved once)"""
    dt = 1 / 480; n = int((DURATION + 1) / dt); th = np.zeros(n); a, w = 1.22, 0.; j = [False, False]
    for i in range(n):
        t = i * dt
        if t >= JOY and not j[0]: w = -3.6; a = a * .2; j[0] = True
        if t >= HIT and not j[1]: w = 13.4; a = 0; j[1] = True
        c = 1.25 if t < JOY else 1.0 if t < HIT else 1.15; w += dt * (-62. * math.sin(a) - c * w - 1.2 * np.sign(w) * (abs(a) < .05)); a += dt * w; th[i] = a
    return th
TH = swing(); lean = lambda t: float(np.interp(t, np.arange(len(TH)) / 480, TH))
def fruit(t):
    """x, y of the pomegranate and how far it has rolled"""
    c = R + RF - .001; v = .34
    if t < JOY: s = (JOY - t); x = c + v * s + .035 * s * s; return x, .004 + .02 * s, -(x - c)
    k = 1 - math.exp(-(t - JOY) / .55); return c + .052 * k, .004 + .088 * k, .10 * k
def iron(t):
    c = R + RI - .002; s = HIT - t
    if s > 0: x = c + 1.05 * s; return -x, .012 * min(1, s * 3), -(x - c)
    k = 1 - math.exp(s / .50); return -c - .046 * k, -.094 * k, .10 * k
def paint(K):
    """bands of old paint, worn through to the wood where hands and tables have touched it"""
    def f(n, l, p):
        c = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], x.inputs[0]); a, _ = mask_nodes(n, l, 26, 9, .66); b, _ = mask_nodes(n, l, 7, 4, .55); g, _ = mask_nodes(n, l, 90, 5, .6, stretch=(1, 1, .10)); z = math_(n, l, 'ADD', x.outputs[2], math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', a, .5), .0025)); q = None
        r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; m = n.new('ShaderNodeMapRange'); m.inputs[1].default_value = -.046; m.inputs[2].default_value = .115; l.new(z, m.inputs[0]); l.new(m.outputs[0], r.inputs[0]); e = r.color_ramp.elements; P = [(0, '#b32318'), (.285, '#efe2c4'), (.345, '#1c4f8f'), (.555, '#efe2c4'), (.60, '#e0a01e'), (.70, '#b32318'), (.745, '#efe2c4'), (.80, '#1c4f8f')]; e[0].position, e[0].color = 0, lin(P[0][1]); e[1].position, e[1].color = P[1][0], lin(P[1][1])
        for u, v in P[2:]: e.new(u).color = lin(v)
        s = math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', a, .55), math_(n, l, 'MULTIPLY', b, .45)); at = n.new('ShaderNodeAttribute'); at.attribute_name = 'rub'; s = math_(n, l, 'ADD', s, math_(n, l, 'MULTIPLY', at.outputs['Fac'], .13)); chip = ramp(n, l, s, [(0, 0.), (.575, 0.), (.59, 1.), (1, 1.)]); fade = ramp(n, l, b, [(.4, 0.), (.85, .22)]); wood = ramp(n, l, g, [(.3, '#6d4524'), (.55, '#b07c46'), (.8, '#caa067')]); col = blend(n, l, chip, blend(n, l, fade, r.outputs[0], '#cdbb98'), wood); l.new(col, p.inputs['Base Color'])
        l.new(ramp(n, l, chip, [(0, .34), (1, .75)]), p.inputs['Roughness']); u = n.new('ShaderNodeBump'); u.invert = True; u.inputs['Strength'].default_value = .7; u.inputs['Distance'].default_value = .0007; l.new(math_(n, l, 'ADD', chip, math_(n, l, 'MULTIPLY', g, .25)), u.inputs['Height']); l.new(u.outputs[0], p.inputs['Normal'])
    return K.mat('paint', '#b32318', .35, tex=f, Coat_Weight=.25, Coat_Roughness=.15)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#eaf0ff', .75); planks(K, 'wood', 3., 1.55, 20, '#efe3cc', (0, -.12, 0), wear=.575, wood='#9a6a3c'); K.box('wall', (7, .05, 3), K.mat('wall', '#6ba6d2', .9, bump=(9, .4, .006)), 0, loc=(0, 1.15, 1.2)); K.box('rail', (7, .03, .09), K.mat('rail', '#fffaf0', .5, bump=(60, .3, .001)), .006, loc=(0, 1.11, .03))
    window(K, (.05, .30, .16), (.80, -.50, .46), (1.05, 1.30), (3, 4), 11., '#ffdcaa', .010, 2.6, .036); K.area((-1.2, -1., 1.3), (0, 0, .1), 1.4, 9., '#e8eefc'); K.area((.3, .1, 1.7), (-.1, 1.15, .5), 1.2, 9., '#fff3d8')
    a = np.linspace(-math.pi / 2, .30, 40); P = [(.046 * math.cos(q), .046 * math.sin(q)) for q in a]; P += [(.0425, .0165), (.0405, .0205), (.0398, .0215), (.0398, .0235), (.0392, .0245), (.0350, .036), (.0290, .048), (.0232, .0575), (.0200, .0635), (.0196, .0645), (.0196, .0665), (.0200, .0675), (.0235, .0730), (.0252, .0800), (.0240, .0880), (.0195, .0950), (.0125, .0995), (.0070, .1012), (.0052, .1030), (.0052, .1050), (.0072, .1075), (.0078, .1100), (.0062, .1128), (0, .1140)]
    from scipy.interpolate import interp1d
    q = np.array(P); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; u = np.unique(np.r_[d, np.linspace(0, d[-1], 160)]); q = np.stack([np.interp(u, d, q[:, i]) for i in (0, 1)], -1); q[0, 0] = q[-1, 0] = 0; o = S['toy'] = K.lathe('toy', [tuple(x) for x in q], paint(K), 160); o.scale = (SC,) * 3; at = o.data.attributes.new('rub', 'FLOAT', 'POINT'); V = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3); r = np.hypot(V[:, 0], V[:, 1]); at.data.foreach_set('value', np.clip(np.exp(-((V[:, 2] - .010) / .012) ** 2) * .8 + np.exp(-((V[:, 2] - .080) / .010) ** 2) * .9 + (V[:, 2] > .104) * .9 + .4 * (V[:, 2] < -.036), 0, 1).astype(np.float32))
    me = prop(K, 'food_pomegranate_01'); s = 2 * RF / (sum(list(me['size'])[:2]) / 2); f = S['f'] = K.empty('fruit'); m = K.add('pom', me, par=f); m.scale = (s,) * 3; m.rotation_euler = (math.radians(98), 0, .3); c = mathutils.Matrix.Rotation(.3, 3, 'Z') @ mathutils.Matrix.Rotation(math.radians(98), 3, 'X') @ mathutils.Vector((0, 0, list(me['size'])[2] * .47 * s)); m.location = -c
    ir = K.mat('iron', '#2b2725', .5, .85, tex=lambda n, l, p: (l.new(ramp(n, l, mask_nodes(n, l, 34, 8, .65)[0], [(.35, '#1d1b1c'), (.55, '#3a2f2a'), (.72, '#7a4424')]), p.inputs['Base Color']), l.new(ramp(n, l, mask_nodes(n, l, 34, 8, .65)[0], [(.4, .32), (.7, .85)]), p.inputs['Roughness']), l.new(ramp(n, l, mask_nodes(n, l, 34, 8, .65)[0], [(.45, 1.), (.7, .1)]), p.inputs['Metallic'])), bump=(130, .5, .0009)); b = S['b'] = K.lathe('ball', [(RI * math.cos(q), RI * math.sin(q)) for q in np.linspace(-math.pi / 2, math.pi / 2, 70)], ir, 110)
    S['motes'] = motes(K, ((-.35, -.2, .02), (.35, .6, .5)), 60, .0005); S['cam'] = K.cam(70, 3.2); return S
CAM = [(0, (-.08, -.80, .13), (0, 0, .040), 70, 2.8), (JOY - 1.4, (-.03, -.84, .14), (.004, 0, .045), 70, 3.), (JOY + 1.2, (.05, -.90, .16), (.026, 0, .045), 68, 3.4), (HIT + 1., (.0, -.93, .17), (.004, 0, .045), 67, 3.6), (W.a(5), (-.03, -.92, .17), (0, 0, .045), 68, 4.), (W.end + .4, (.0, -.90, .18), (0, 0, .045), 70, 4.), (W.dur, (.0, -.89, .18), (0, 0, .045), 70, 4.)]; SHIFT = .16
def frame(bpy, ctx, S, i, t):
    K = S['K']; a = lean(t); o = S['toy']; o.location = (R * a, 0, R); o.rotation_euler = (0, a, .5); o.rotation_mode = 'ZYX' if False else 'QUATERNION'; o.rotation_quaternion = mathutils.Quaternion((0, 1, 0), a) @ mathutils.Quaternion((0, 0, 1), .5)
    x, y, r = fruit(t); f = S['f']; f.location = (x, y, RF - .0006); f.rotation_mode = 'QUATERNION'; f.rotation_quaternion = mathutils.Quaternion((0, 1, 0), (x if t < JOY else R + RF + r) / RF + .8); x, y, r = iron(t); b = S['b']; b.location = (x, y, RI); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = mathutils.Quaternion((0, 1, 0), x / RI); b.hide_render = t < HIT - 1.2; f.children[0].hide_render = t < JOY - 1.6
    S['motes'](t); shoot(S, CAM, t, SHIFT, focus=(R * a * .5, -.02, .06))
