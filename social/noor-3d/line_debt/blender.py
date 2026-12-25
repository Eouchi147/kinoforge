"""One Line, "He was easy on people" (Sahih al-Bukhari 3480): a string on a roof, in the wind; pegged to it, what people owe him: 40, 15, 70. One peg lets go, and the paper is gone into the sky. Another. Another. At the end of the string hangs one more sheet, much longer, close with tallies: I owe. Its pegs open too."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-debt', lead=.6, gap=.5, wait={1: .3, 2: 1.0, 3: .9, 4: 1.6}, logo=1310, src=1); DURATION = W.dur
SETTINGS = {'samples': 44, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .48}
T1, T2, T3 = W.word(1, 'let') + .1, W.a(2) + .35, W.word(2, 'things') + .3; T4 = W.word(4, 'let') + .1; XL = .66
# middle of its top edge, width, height, picture, when it goes, its own rhythm
P_ = [(-.128, .118, .152, 'a', T1, 1.3), (.004, .118, .152, 'b', T3, 2.9), (.136, .118, .152, 'c', T2, 4.4), (XL, .205, .488, 'long', T4, 6.1)]
gust = lambda t: .62 + .22 * math.sin(.9 * t + .6) + .16 * math.sin(2.3 * t + 1.9) + sum(.55 * math.exp(-((t - x[4] + .15) / .45) ** 2) for x in P_)
line = lambda x, t: -.012 * (1 - ((x - .25) / .75) ** 2) + .0045 * math.sin(3.1 * t + 5 * x) * gust(t)  # the string gives a little
NU, NV = 17, 34; UU, VV = np.meshgrid(np.linspace(-.5, .5, NU), np.linspace(0, 1, NV))
def sheet(k, t):
    """a paper in the wind: it is held at the top, lifts, and waves run down it; once free it folds and turns as it flies"""
    x0, w, h, _, T, s = P_[k]; f = max(0., t - T); g = gust(t) + .5 * min(1, f * 2); v = VV[:, 0]; big = k == 3; pull = ease(T - .55, T, t) * (f == 0)
    a = (.30 if not big else .20) * g * v ** .8 + .10 * pull * v + (.22 if not big else .15) * g * np.sin((4.6 if not big else 8.5) * v - 10.5 * t + s) * np.minimum(1, v * 2.2) + (.10 * np.sin(11 * v - 17 * t + 2 * s) * v); a = a + min(1, f * 1.8) * (.9 * np.sin(3.2 * v - 5.5 * f + 1.) + .25) * (1. if not big else .75)
    ds = h / (NV - 1); y = np.cumsum(np.sin(a)) * ds; z = -np.cumsum(np.cos(a)) * ds; y -= y[0]; z -= z[0]; c = (.55 if big else .8) * g * np.sin(6.2 * t + s + 2.5 * VV) * VV * w * UU ** 2 * 1.4 + .10 * w * UU * np.sin(5.3 * t + 2 * s) * VV * g
    X = UU * w * np.cos(.5 * c / w); Y = y[:, None] + c; Z = z[:, None] + 0 * UU; Q = np.stack([X, Y, Z], -1); yaw = .12 * math.sin(3.4 * t + s) * g * (0 if big else 1); o = np.array((x0, .0045, line(x0, t) + .004))
    if f > 0:
        m = np.array((0, y.mean(), z.mean())); e = 1 - math.exp(-f * 1.6); r = [mathutils.Matrix.Rotation(q, 3, ax) for q, ax in ((-1.15 * e * f ** .4 * (.8 if big else 1.) - .5 * f * (not big), 'X'), ((.55 if k % 2 else -.7) * f * (.35 if big else 1), 'Y'), ((.7 if k % 2 else -.5) * f * (.4 if big else 1), 'Z'))]; R = np.array(r[2] @ r[1] @ r[0]); d = np.array(((.10 if big else .16) * f + (.16 if big else .26) * f * f, .30 * f + .95 * f * f, (.26 if big else .10) * f + (.42 if big else .34) * f * f + .02 * math.sin(6 * f))); Q = (Q - m) @ R.T + m * (1, 1, 1) + d
    c_, s_ = math.cos(yaw), math.sin(yaw); return np.stack([Q[..., 0] * c_ - Q[..., 1] * s_, Q[..., 0] * s_ + Q[..., 1] * c_, Q[..., 2]], -1) + o
def paper(K, n, h):
    def f(nn, l, p):
        u = nn.new('ShaderNodeUVMap'); u.uv_map = 'u'; i = nn.new('ShaderNodeTexImage'); i.image = K.D.images.load(os.path.join(H, n + '.jpg')); i.extension = 'EXTEND'; l.new(u.outputs[0], i.inputs[0]); m = nn.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1, h / .118 * .8, 1); l.new(u.outputs[0], m.inputs[0]); t = nn.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 5; t.inputs['Detail'].default_value = 7; l.new(m.outputs[0], t.inputs[0]); q = blend(nn, l, ramp(nn, l, t.outputs[0], [(.42, 0.), (.75, .30)]), i.outputs[0], '#c9a366'); mx = q.node; mx.blend_type = 'MULTIPLY'; l.new(q, p.inputs['Base Color']); w = nn.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 60; w.inputs['Detail'].default_value = 4; l.new(m.outputs[0], w.inputs[0])
        x = nn.new('ShaderNodeSeparateXYZ'); l.new(u.outputs[0], x.inputs[0]); fo = [math_(nn, l, 'EXPONENT', math_(nn, l, 'MULTIPLY', math_(nn, l, 'POWER', math_(nn, l, 'SUBTRACT', x.outputs[a_], v_), 2.), -9000.)) for a_, v_ in (((0, .5), (1, .5)) if n != 'long' else ((1, .25), (1, .5), (1, .75)))]; s = fo[0]
        for z in fo[1:]: s = math_(nn, l, 'ADD', s, z)
        b = nn.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .0012; l.new(math_(nn, l, 'SUBTRACT', math_(nn, l, 'MULTIPLY', w.outputs[0], .5), s), b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal']); tr = nn.new('ShaderNodeBsdfTranslucent'); l.new(q, tr.inputs[0]); X = nn.new('ShaderNodeMixShader'); X.inputs[0].default_value = .30; l.new(p.outputs[0], X.inputs[1]); l.new(tr.outputs[0], X.inputs[2]); l.new(X.outputs[0], nn['Material Output'].inputs[0])
    return K.mat('paper' + n, '#f0e6cf', .85, tex=f)
def peg(K, wood, wire):
    """a wooden peg, jaws down over the string: two halves that turn about the spring"""
    e = K.empty('peg'); J = []
    for sg in (-1, 1):
        j = K.empty('jaw', (0, 0, .020), e); J.append(j); pr = [(.0009, -.034), (.0052, -.034), (.0066, -.026), (.0068, -.004), (.0062, .010), (.0092, .036), (.0070, .038), (.0030, .012), (.0022, .002), (.0022, -.012), (.0008, -.018)]; n = len(pr); w = .0050; V = [(q * w, sg * y, z) for q in (-1, 1) for y, z in pr]; K.mesh('half', V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], wood, smooth=False, par=j)
    a = np.linspace(-.6, 4 * math.pi + .6, 60); tube(K, 'spring', np.stack([np.linspace(-.0062, .0062, 60), .0036 * np.cos(a), .0205 + .0036 * np.sin(a)], -1), .0006, wire, 8, par=e); return e, J
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); w = K.world('#ffffff', 1.); n, l = w.node_tree.nodes, w.node_tree.links; e = n.new('ShaderNodeTexEnvironment'); im = e.image = K.D.images.load(os.path.join(H, '..', 'assets', 'skies', 'kloofendal_48d_partly_cloudy_puresky_2k.hdr')); c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); l.new(c.outputs['Generated'], m.inputs[0]); l.new(m.outputs[0], e.inputs[0]); b = n['Background']; b.inputs[1].default_value = .62
    mn = n.new('ShaderNodeVectorMath'); mn.operation = 'MINIMUM'; mn.inputs[1].default_value = (4., 4., 4.); l.new(e.outputs[0], mn.inputs[0]); l.new(mn.outputs[0], b.inputs[0]); iw, ih = im.size; A = np.empty(iw * ih * 4, np.float32); im.pixels.foreach_get(A); L = A.reshape(ih, iw, 4)[..., :3].sum(-1); y, x = np.unravel_index(int(L.argmax()), L.shape); az = (x / iw - .5) * 2 * math.pi; el = (y / ih - .5) * math.pi; aim = math.radians(212.5); m.inputs['Rotation'].default_value = (0, 0, -(aim + az) if False else -az - aim); S['sun'] = (az, el)
    d = np.array((math.cos(aim) * math.cos(.68), math.sin(aim) * math.cos(.68), math.sin(.68))); K.sun(tuple(-d), 6.0, '#fff0d6', .01); K.area((.3, -1.6, .5), (.3, 0, -.1), 1.8, 9., '#fff2dd')
    st = K.mat('string', '#b89a6a', .9, bump=(900, .8, .0006)); wd = tile(K, 'pegw', 'oak_veneer_01', .10, '#d8b27a', rough=.7); wi = K.mat('wire', '#8f8f8c', .3, 1.); S['x'] = np.linspace(-1.1, 1.9, 160); S['str'] = K.mesh('string', tube_v([(x, 0, 0) for x in S['x']], .0016, 8).reshape(-1, 3), tube_f(160, 8), st); S['sh'], S['pg'] = [], []; F = [(a * NU + b, a * NU + b + 1, a * NU + NU + b + 1, a * NU + NU + b) for a in range(NV - 1) for b in range(NU - 1)]
    for k, q in enumerate(P_):
        o = K.mesh('paper', sheet(k, 0).reshape(-1, 3), F, paper(K, q[3], q[2])); u = o.data.uv_layers.new(name='u'); ix = np.zeros(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', ix); u.data.foreach_set('uv', np.stack([UU + .5, 1 - VV], -1).reshape(-1, 2)[ix].reshape(-1).astype(np.float32)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .0002; S['sh'].append(o)
        for dx in ((0,) if k < 3 else (-.072, .072)): S['pg'].append((*peg(K, wd, wi), q[0] + dx, q[4]))
    S['sh'][3].visible_shadow = False  # it flies up into the sun: its shadow would cross the wall beside the words about God
    for x in (.33, .43, -.42): S['pg'].append((*peg(K, wd, wi), x, 99.))
    # the wall round the roof, red clay in the sun (the sun stands so that the long sheet's own shadow falls outside the picture: no shadow beside the words about God)
    K.box('wall', (7, .16, 3), tile(K, 'clay', 'clay_plaster', 1.3, '#e08a5c', rough=.95, bump=1.4), .01, loc=(.4, .44, -1.72)); K.box('cap', (7, .23, .034), tile(K, 'capt', 'clay_plaster', .9, '#efb184', rough=.9, bump=1.2), .010, loc=(.4, .44, -.205))
    # the town below, far out of focus: white roofs in the sun
    g = np.random.default_rng(8); wl = [K.mat(f'h{i}', c, .9, bump=(3, .3, .02)) for i, c in enumerate(('#e8d9bd', '#d9c19a', '#efe6d4', '#c9a67c', '#dccab0'))]; dk = K.mat('win', '#2c2622', .6)
    for i in range(260):
        y = 26 * (1 + 3.2 * g.random() ** 1.6); x = g.uniform(-.62, .85) * y; s = g.uniform(3.2, 7.); h = g.uniform(5., 11.); z = -11. - .060 * y; o = K.box('house', (s, s, h), wl[int(g.integers(5))], .05, loc=(x, y, z + h / 2), rot=(0, 0, g.normal(0, .35)))
        for j in range(int(g.integers(1, 5))): K.box('w', (.50, .06, .85), dk, 0, loc=(g.uniform(-.38, .38) * s, -s / 2, g.uniform(-.1, .40) * h), par=o)
        if g.random() < .4: K.box('stair', (s * .4, s * .4, 1.6), wl[int(g.integers(5))], .04, loc=(s * .2, s * .1, h / 2 + .8), par=o)
    K.box('ground', (300, 300, .1), K.mat('gr', '#b99d78', .95), 0, loc=(0, 140, -14.)); S['cam'] = K.cam(62, 3.2); return S
XC = lambda t: 0
CAM = [(0, (-.17, -.50, -.10), (-.112, 0, -.092), 60, 2.8), (W.a(0) + 2.6, (-.09, -.66, -.115), (-.030, 0, -.112), 58, 3.2), (T1 - .3, (-.03, -.72, -.125), (-.01, 0, -.115), 57, 3.4), (W.b(2) - .4, (.05, -.76, -.13), (.03, 0, -.115), 56, 3.6), (W.b(2) + .5, (.18, -.80, -.13), (.17, 0, -.12), 54, 3.8), (W.a(3) + .5, (XL + .02, -.99, -.20), (XL - .005, 0, -.215), 52, 4.5), (T4, (XL + .05, -1.02, -.23), (XL, 0, -.22), 52, 4.5), (T4 + 2.4, (XL + .02, -1.08, -.24), (XL, 0, -.17), 50, 4.5), (W.dur, (XL + .01, -1.10, -.24), (XL, 0, -.16), 50, 4.5)]; SHIFT = -.18
def frame(bpy, ctx, S, i, t):
    K = S['K']; setv(S['str'].data, tube_v([(x, .0015 * math.sin(4 * t + 7 * x), line(x, t)) for x in S['x']], .0016, 8))
    for k, o in enumerate(S['sh']): o.hide_render = t > P_[k][4] + 4.; setv(o.data, sheet(k, t)); o.data.normals_split_custom_set if False else None
    for e, J, x, T in S['pg']:
        f = t - T; op = math.radians(13) * (ease(-.16, 0, f) - ease(.12, .34, f)) + math.radians(1.6 if f < 0 else 0); e.location = (x, 0, line(x, t) + .010); e.rotation_euler = (.10 * math.sin(3.1 * t + 9 * x) * gust(t) + .06 + (.5 * math.exp(-f / .25) * math.sin(24 * f) if f > 0 else 0), .05 * math.sin(2.3 * t + 4 * x), 0)
        for sg, j in zip((-1, 1), J): j.rotation_euler = (sg * op, 0, 0)
    shoot(S, CAM, t, SHIFT, focus=(0 if t < W.b(2) else XL, -.01, 0) if False else tuple(np.array(path(CAM, t)[3:6]) * (1, 0, 1)))
