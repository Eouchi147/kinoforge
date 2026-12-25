"""One Line, "Like one wall" (Sahih al-Bukhari 481): a builder's bench after the rain. A small wooden ball on a string touches a brick that stands alone; it falls. We go along the bench to a wall, and in it is a brick just like that one. Now the ball is iron, and as big as a head. It strikes that very brick, water jumps out of all the joints, and nothing moves: the ball stops."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-wall', lead=.6, wait={0: .3, 1: .6, 4: .2, 5: .5}, logo=1300, src=2); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
BL, BD, BH, J = .210, .100, .065, .0095; X1, X2 = -.55, .86; WL = X2 - .32; HIT1 = min(W.word(0, 'push'), 2.9); HIT2 = W.word(3, 'holding') - .1; RB = .078; ZB = 2 * (BH + J) + BH / 2 + .001; LS, LB = .85, 1.55; WS, WB = math.sqrt(9.81 / LS), math.sqrt(9.81 / LB); R1 = .019
def swing(t):
    """angles of the small ball and of the iron one (0: it hangs straight; below 0: to the left)"""
    a = -.16 * math.sin(WS * (HIT1 - t)) if t < HIT1 else .050 * math.exp(-(t - HIT1) / 3.) * math.sin(WS * (t - HIT1)); T = math.pi / WB; b = -.50 if t < HIT2 - T / 2 else -.50 * math.sin(WB * (HIT2 - t)); A = .15; u = t - HIT2
    if u >= 0:
        b = 0.
        for _ in range(5):
            if u < T: b = -A * math.sin(WB * u); break
            u -= T; A *= .32
    return a, b
FALL = np.array([0.] * 8 + list(np.linspace(0, 1, 60) ** 2.3)); TF = .62
def tipping(t):
    """the lone brick: it leans, goes over, lies"""
    x = t - HIT1
    if x <= 0: return 0.
    if x < TF: k = x / TF; return .09 * math.sin(math.pi / 2 * min(1, k * 2.6)) + (math.pi / 2 - .09) * max(0, (k - .22) / .78) ** 2.5
    x -= TF; return math.pi / 2 - .050 * math.exp(-10 * x) * abs(math.sin(24 * x))
def courses():
    """five courses of a bond that goes on at both ends: half bricks and whole ones in turn, like fingers"""
    O = []
    for c in range(6):
        x = WL if c % 2 == 0 else WL + .0; seq = [1, 1, 1] if c % 2 == 0 else [.5, 1, 1, .5]
        for i, q in enumerate(seq): b = BL * q - (J / 2 if q == .5 else 0); O.append((x + b / 2, c, b, c == 2 and i == 0)); x += b + J
    return O
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); sky(K, 'greenwich_park_03_1k', 1.0, 2.3)
    def wetw(n, l, p):
        c = n.new('ShaderNodeTexCoord'); A = os.path.join(H, '..', 'assets', 'weathered_brown_planks'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (.95,) * 3; m.inputs['Rotation'].default_value = (0, 0, math.pi / 2); l.new(c.outputs['Object'], m.inputs[0]); d, h = pic(n, l, K, A + '/diff.jpg', 'Linear', 'REPEAT', m.outputs[0]).outputs[0], pic(n, l, K, A + '/disp.jpg', 'Linear', 'REPEAT', m.outputs[0], True).outputs[0]; pu = ramp(n, l, math_(n, l, 'SUBTRACT', noi(n, l, 3.4, 6, .6), math_(n, l, 'MULTIPLY', h, .22)), (.36, 0.), (.40, 1.)); l.new(mixc(n, l, mixc(n, l, d, '#8d7f74', 1., 'MULTIPLY'), '#4d4540', math_(n, l, 'MULTIPLY', pu, .55), 'MULTIPLY'), p.inputs['Base Color']); l.new(ramp(n, l, pu, (0, .34), (1, .035)), p.inputs['Roughness']); b = n.new('ShaderNodeBump'); l.new(h, b.inputs['Height']); b.inputs['Distance'].default_value = .010; l.new(ramp(n, l, pu, (0, .9), (1, .04)), b.inputs['Strength']); l.new(b.outputs[0], p.inputs['Normal'])
    K.box('bench', (4.2, .74, .06), K.mat('wetwood', '#7a6a5c', .3, tex=wetw), .006, loc=(.2, .10, -.03))
    def bk(n, l, p):
        o = n.new('ShaderNodeObjectInfo'); g = noi(n, l, 24, 8, .66); f = noi(n, l, 170, 6, .7); c = mixc(n, l, o.outputs['Color'], '#5d1f14', ramp(n, l, g, (.48, 0.), (.70, .8)), 'MULTIPLY'); c = mixc(n, l, c, '#e9d8c2', ramp(n, l, noi(n, l, 9, 9, .72), (.53, 0.), (.68, .62))); c = mixc(n, l, c, '#2a1a16', ramp(n, l, noi(n, l, 120, 4, .6), (.66, 0.), (.72, .9))); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeNewGeometry'); l.new(q.outputs['Position'], s.inputs[0]); l.new(mixc(n, l, c, '#8a7468', .7, 'MULTIPLY'), p.inputs['Base Color']); l.new(ramp(n, l, g, (.35, .22), (.65, .62)), p.inputs['Roughness']); bump(n, l, p, math_(n, l, 'ADD', f, math_(n, l, 'MULTIPLY', ramp(n, l, noi(n, l, 120, 4, .6), (.64, 0.), (.72, 1.)), -.9)), .8, .0024)
        cb = n.new('ShaderNodeCombineXYZ'); [l.new(math_(n, l, 'MULTIPLY', o.outputs['Random'], k), cb.inputs[i]) for i, k in enumerate((7.3, 3.1, 5.7))]  # no two bricks with the same marks
        for t in [t for t in n if t.type == 'TEX_NOISE']: v = n.new('ShaderNodeVectorMath'); l.new(t.inputs[0].links[0].from_socket, v.inputs[0]); l.new(cb.outputs[0], v.inputs[1]); l.new(v.outputs[0], t.inputs[0])
    bm = K.mat('brick', '#b4452a', .5, tex=bk); g = np.random.default_rng(7); yel = (*lin('#d9a55c')[:3], 1); reds = ['#ab5038', '#97452f', '#8f4a36', '#b5654a', '#83402f', '#a2553c']; S['wall'] = []
    for i, (x, c, b, own) in enumerate(courses()): o = rough(K, 'brick', (b, BD, BH), bm, 3 + i, 40 if own else 26, .0012, .006, .0045); o.location = (x + g.uniform(-.0012, .0012), g.uniform(-.0022, .0022), c * (BH + J) + .001); o.rotation_euler = (0, g.uniform(-.006, .006), g.uniform(-.010, .010)); o.color = yel if own else lin(reds[int(g.integers(0, 6))]); S['wall'].append((o, tuple(o.location)))
    mt = K.mat('mortar', '#a49c90', .8, tex=lambda n, l, p: (l.new(ramp(n, l, noi(n, l, 60, 8, .7), (.35, '#77706a'), (.65, '#b9b1a4')), p.inputs['Base Color']), bump(n, l, p, noi(n, l, 210, 7, .7), .9, .003))); n_ = 90; XX, ZZ = np.meshgrid(np.linspace(WL + .004, WL + 3 * BL + 2 * J - .004, 420), np.linspace(.0, 6 * (BH + J) - J - .002, 260))
    for s in (-1, 1): K.grid('mortar', XX, s * (BD / 2 - .0062 + .0035 * (noise(XX * 60 + 9, ZZ * 60 + 9, 4 + s, 5) - .5)), ZZ, mt)
    for x in (WL + .005, WL + 3 * BL + 2 * J - .005): K.box('mortarE', (.004, BD - .013, 6 * (BH + J) - J - .003), mt, .001, loc=(x, 0, 3 * (BH + J) - J / 2))
    K.box('mortarT', (3 * BL + 2 * J - .012, BD - .014, .004), mt, .001, loc=(WL + 1.5 * BL + J, 0, 6 * (BH + J) - J - .006))
    q = S['lone'] = K.empty('pivot', (X1 + BH / 2, 0, .0)); o = rough(K, 'alone', (BL, BD, BH), bm, 41, 60, .0012, .007, .0045); o.color = yel; o.parent = q; o.rotation_euler = (0, -math.pi / 2, 0); o.location = (0, 0, BL / 2)
    wd = K.mat('ballw', '#b9874f', .4, tex=lambda n, l, p: l.new(mixc(n, l, '#c9975c', '#8a5a2c', noi(n, l, 1., 5, .6, stretch=(40, 40, 260))), p.inputs['Base Color']), Coat_Weight=.4); ir = K.mat('ironb', '#3b3633', .45, .85, tex=lambda n, l, p: (l.new(mixc(n, l, mixc(n, l, '#4a4643', '#2b2725', noi(n, l, 30, 6)), '#8a4a26', ramp(n, l, noi(n, l, 11, 9, .7), (.52, 0.), (.66, .85))), p.inputs['Base Color']), l.new(ramp(n, l, noi(n, l, 11, 9, .7), (.5, .30), (.66, .8)), p.inputs['Roughness']), l.new(ramp(n, l, noi(n, l, 11, 9, .7), (.52, 1.), (.66, .1)), p.inputs['Metallic']), bump(n, l, p, noi(n, l, 40, 8, .65), .5, .004)))
    rp = K.mat('rope', '#b9a27c', .95); br = K.mat('eye', '#8c7a52', .35, 1.); u = np.linspace(0, math.pi, 48)
    S['p1'] = K.empty('p1', (X1 - BH / 2 - R1, 0, BL * .86 + LS)); K.lathe('small', [(R1 * math.sin(a), -R1 * math.cos(a)) for a in u], wd, 72, loc=(0, 0, -LS), par=S['p1']); tube(K, np.stack([0 * u, 0 * u, np.linspace(-LS + R1 - .001, 0, 48)], -1), .0013, rp, S['p1'], 9, 1500, 3)
    S['p2'] = K.empty('p2', (WL - RB - .001, 0, ZB + LB)); K.lathe('iron', [(RB * math.sin(a), -RB * math.cos(a)) for a in np.linspace(0, math.pi, 90)], ir, 128, loc=(0, 0, -LB), par=S['p2']); K.lathe('neck', [(.018, -.006), (.018, .012), (.013, .016), (0, .016)], ir, 48, loc=(0, 0, -LB + RB), par=S['p2'])
    for i in range(40):  # a chain
        a = np.linspace(0, 2 * math.pi, 26); z = -LB + RB + .031 + i * .0305; P = np.stack([.0105 * np.cos(a), 0 * a, .0195 * np.sin(a)], -1); P = P if i % 2 else P[:, [1, 0, 2]]; tube(K, P + (0, 0, z), .0040, ir, S['p2'], 9, close=True)
    S['iron'] = list(S['p2'].children)
    K.box('post', (.085, .085, 3), tile(K, 'post', 'dark_wood', .5, '#8a7a68', rough=.45), .004, loc=(.115, -.36, 1.2)); wt = clear(K, 'drop', '#ffffff', 1.33); S['sp'] = []
    for i in range(150):
        o = K.lathe('dr', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], wt, 10) if i == 0 else K.add('dr', S['sp'][0][0].data); c = int(g.integers(0, 6)); x = WL + g.random() ** 1.4 * .64; f = -1 if g.random() < .8 else 1; p = np.array([x, f * (BD / 2 + .002), c * (BH + J) + g.choice([-.004, BH / 2, BH + .004])]) if i < 110 else np.array([x, g.uniform(-.05, .05), 6 * (BH + J) + .001]); v = np.array([g.normal(.22, .25), f * g.uniform(.15, .75), g.uniform(.0, .9)]) if i < 110 else np.array([g.normal(.25, .3), g.normal(-.1, .3), g.uniform(.5, 1.6)]); S['sp'].append((o, p, v, g.uniform(.0008, .0024), .0007 * (x - WL) / .01 * .2))
    for i in range(70): x, y, r = g.uniform(-1.0, 1.7), g.uniform(-.24, .40), g.uniform(.0016, .0050); K.lathe('bead', [(0, .52), (.5, .45), (.86, .24), (1, 0)], wt, 20, loc=(x, y, .0002)).scale = (r,) * 3
    S['key'] = K.area((-1.2, -1.6, 1.8), (.2, 0, .1), 1.2, 18, '#dfe9f5'); S['kr'] = K.area((2.0, .9, 1.2), (.8, 0, .2), .7, 14, '#fff2dc'); S['cam'] = K.cam(50, 4.); return S
T0, T1 = max(W.a(1) - .55, HIT1 + 1.1), W.a(1) + 1.95
CAM = [(0, (X1 + .02, -.74, .270), (X1 + .035, 0, .115), 50, 3.2), (HIT1 + .6, (X1 + .06, -.76, .260), (X1 + .060, 0, .085), 50, 3.2), (T0, (X1 + .08, -.76, .250), (X1 + .070, 0, .080), 50, 3.5), (T1, (X2 - .30, -1.06, .335), (X2 - .175, 0, .185), 47, 5.), (HIT2, (X2 - .28, -.98, .315), (X2 - .185, 0, .185), 47, 5.), (HIT2 + 2.5, (X2 - .36, -.86, .300), (X2 - .235, 0, .180), 47, 5.), (DURATION, (X2 - .44, -.70, .275), (X2 - .285, 0, .175), 47, 5.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; a, b = swing(t); hid = bool(t < HIT2 - math.pi / WB / 2 - .1); [setattr(o, 'hide_render', hid) for o in S['iron']]; S['p1'].rotation_euler = (0, -a, 0); S['p2'].rotation_euler = (0, -b, 0); S['lone'].rotation_euler = (0, tipping(t), 0); u = t - HIT2
    for k, (o, p) in enumerate(S['wall']): j = .0006 * math.exp(-u / .06) * math.exp(-(p[0] - WL) / .35) if u > 0 else 0.; o.location = (p[0] + j, p[1], p[2])
    for o, p, v, r, d in S['sp']:
        x = u - d; o.hide_render = not bool(0 < x < 1.6)
        if 0 < x: q = p + v * x * np.array([1, 1, 1]) - (0, 0, 4.9 * x * x); land = q[2] < .001; o.hide_render = o.hide_render or bool(land); o.location = q; o.scale = (r, r, r * (1 + .4 * min(1, abs(v[2] - 9.8 * x) / 2)))
    f = np.array([X1, -.03, .12]) if t < (T0 + T1) / 2 else np.array([WL + .08, -.05, ZB]); shoot(S, CAM, t, -.20, 1., focus=f)
