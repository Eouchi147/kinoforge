"""One Line, "He is not the one who pays back" (Sahih al-Bukhari 5991): the foot of a bolted door, from inside. A letter comes in under the door, out of the light: To my brother. The light goes, and comes back, and there is another one. We go back slowly, and see how many lie there, some of them yellow, none of them opened. And one more comes."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-kin', lead=.9, wait={0: .5, 2: .2, 3: .5, 4: .5}, top=True, up=250, srcy=205, logo=285, src=1); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': 1.15}
EW, EH, GAP = .162, .114, .0175; COME = [.30, W.a(1) + .9, W.word(3, 'cut') - .3, W.word(3, 'again') - .55, W.a(4) + 1.0]; NS = 34; g = np.random.default_rng(21)
HM = np.zeros((420, 300)); HX0, HY0, HS = -.60, -1.66, .004  # how high the letters lie, on a grid of 4 mm
def rest(x, y, a, H_):
    """a letter that lies on what is there: height of its middle and its tilt"""
    u, v = np.meshgrid(np.linspace(-.48, .48, 9) * EW, np.linspace(-.48, .48, 7) * EH); c, s = math.cos(a), math.sin(a); X, Y = x + c * u - s * v, y + s * u + c * v; i = np.clip(((Y - HY0) / HS).astype(int), 0, 419); j = np.clip(((X - HX0) / HS).astype(int), 0, 299); h = H_[i, j] * (Y < -.02); A = np.stack([u.ravel(), v.ravel(), np.ones(63)], -1); w = 1 + 40 * (h.ravel() > h.max() * .75); p = np.linalg.lstsq(A * w[:, None], h.ravel() * w, rcond=None)[0]; r = (h.ravel() - A @ p).max(); return p[2] + max(0, r) * .8 + .0012, float(np.clip(p[0], -.2, .2)), float(np.clip(p[1], -.2, .2)), (i, j)
def lay(x, y, a, H_): z, p, q, _ = rest(x, y, a, H_); u, v = np.meshgrid(np.linspace(-.5, .5, 44) * EW, np.linspace(-.5, .5, 32) * EH); c, s = math.cos(a), math.sin(a); X, Y = x + c * u - s * v, y + s * u + c * v; i = np.clip(((Y - HY0) / HS).astype(int), 0, 419); j = np.clip(((X - HX0) / HS).astype(int), 0, 299); np.maximum.at(H_, (i, j), z + p * u + q * v + .0010); return z, p, q
OLD = []
for k in range(NS):
    f = k / NS; y = -1.18 + .86 * f + g.normal(0, .07); x = g.normal(.0, .175) * (1.15 - .45 * f); x = float(np.clip(x, -.46, .46)); y = float(np.clip(y, -1.42, -.24)); a = g.normal(0, .8) + (math.pi if g.random() < .25 else 0); OLD.append((x, y, a, *lay(x, y, a, HM), k))
NEW = []
for k, (x, y, a) in enumerate(((.030, -.262, .13), (-.105, -.345, -.34), (.12, -.450, .85), (-.020, -.560, -.16), (.030, -.760, .24))): before = HM.copy(); NEW.append((x, y, a, *lay(x, y, a, HM), before))
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); S['w'] = K.world('#93a8bd', .3); K.box('floor', (3, 3.2, .04), tile(K, 'floor', 'weathered_brown_planks', 1.3, '#a48f7c', rough=.55, bump=1., sat=.7), 0, loc=(0, -1.2, -.02)); K.box('out', (6, 5, .04), K.mat('outs', '#c9c4b8', .8, bump=(30, .4, .002)), 0, loc=(0, 2.9, -.021))
    dr = tile(K, 'door', 'green_rough_planks', .62, '#8fc4a8', rough=.62, bump=1., sat=1.2); n = dr.node_tree.nodes; [setattr(q.inputs['Rotation'], 'default_value', (0, math.pi / 2, 0)) for q in n if q.type == 'MAPPING']
    for i in range(6): K.box('plank', (.1485, .036, 2.0), dr, .003, loc=(-.375 + .150 * i, .020, GAP + 1.0 + .0008 * (i % 2)))
    K.box('ledge', (.880, .006, 1.75), K.mat('ledge', '#1a1612', .9), 0, loc=(0, .044, 1.145))  # outside, over the joints: the light finds its way in only near the ground, below the words
    fr = tile(K, 'frame', 'dark_wood', .5, '#6f6a5c', rough=.7); wl = tile(K, 'wall', 'worn_plaster_wall', 1.4, '#8b98a0', rough=.95)
    for s in (-1, 1): K.box('jamb', (.09, .10, 2.4), fr, .004, loc=(s * .499, .02, 1.2)); K.box('wall', (2, .12, 3), wl, 0, loc=(s * 1.544, .02, 1.5)); K.box('skirt', (2, .018, .11), fr, .003, loc=(s * 1.544, -.048, .055))
    ir = K.mat('iron', '#4a2f20', .75, .55, bump=(170, .9, .0012)); K.box('strap', (.60, .005, .042), ir, .0015, loc=(-.14, -.0005, .235)); [K.lathe('stud', [(0, .0055), (.005, .0045), (.0085, 0)], ir, 24, loc=(x, -.003, .235 + .001 * (i % 2)), rot=(math.pi / 2, 0, 0)) for i, x in enumerate((-.40, -.27, -.14, -.01, .12))]
    K.lathe('bolt', [(0, -.012), (.0062, -.012), (.0062, .205), (.0045, .208), (0, .208)], ir, 24, loc=(.305, -.012, .012)); K.box('knob', (.007, .020, .007), ir, .002, loc=(.305, -.026, .150)); [K.box('clasp', (.036, .008, .012), ir, .002, loc=(.305, -.012, z)) for z in (.052, .118, .185)]; K.lathe('hole', [(0, .0006), (.010, .0006), (.014, .0002), (.014, 0)], ir, 32, loc=(.305, -.012, 0))
    im = os.path.join(H, 'letters.png')
    def pa(n, l, p):
        o = n.new('ShaderNodeObjectInfo'); c = pic(n, l, K, im, 'Cubic', vec=n.new('ShaderNodeUVMap').outputs[0]).outputs[0]; d = ramp(n, l, noi(n, l, 30, 7, .65), (.40, 0.), (.75, 1.)); x = mixc(n, l, c, o.outputs['Color'], 1., 'MULTIPLY'); sp = ramp(n, l, noi(n, l, 13, 5, .6), (.60, 0.), (.72, 1.)); al = o.outputs['Alpha']; x = mixc(n, l, x, '#8a6a3a', math_(n, l, 'MULTIPLY', math_(n, l, 'MULTIPLY', sp, al), .55), 'MULTIPLY'); l.new(mixc(n, l, x, '#9a9284', math_(n, l, 'MULTIPLY', math_(n, l, 'MULTIPLY', d, al), .62)), p.inputs['Base Color']); bump(n, l, p, noi(n, l, 260, 4), .22, .0004)
    pm = K.mat('paper', '#f4ead2', .85, tex=pa); q = np.random.default_rng(8)
    def env(k, back, age):
        u, v = np.meshgrid(np.linspace(-.5, .5, 13), np.linspace(-.5, .5, 9)); c1, c2 = q.normal(0, .0022, 2); Z = c1 * (4 * u * u) + c2 * (4 * v * v) + .0012 * (1 - 4 * u * u) * (1 - 4 * v * v); Z -= Z.min(); o = K.grid('letter', u * EW, v * EH, Z, pm); uv(o, lambda c: np.stack([(c[:, 0] / EW * .985 + .5 + back) / 2, 1 - (k % 4 + .5 - c[:, 1] / EH * .985) / 4], -1)); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .0011; m.offset = 1; y = np.array([1, 1, 1.]) * (1 - age) + np.array([.80, .62, .36]) * age; o.color = (*y, age); return o
    S['old'] = [env(k + int(q.integers(0, 4)), int(q.random() < .32), float(np.clip(1.0 - .85 * k / NS + q.normal(0, .08), .05, 1))) for (*_, k) in OLD]
    for o, (x, y, a, z, tx, ty, k) in zip(S['old'], OLD): o.location = (x, y, z); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = mathutils.Euler((0, 0, a)).to_quaternion() @ mathutils.Euler((math.atan(ty), -math.atan(tx), 0)).to_quaternion()
    S['new'] = [env(k, b, 0.) for k, b in ((0, 0), (1, 0), (3, 0), (2, 0), (0, 0))]
    for o in S['new']: o.rotation_mode = 'QUATERNION'
    S['sky'] = K.mat('outsky', '#dfeaf5', 1., emit=3.); o = K.box('sky', (5, .02, 2.2), S['sky'], 0, loc=(0, 3.4, 1.0)); o.visible_shadow = False; S['sun'] = K.sun((0, -1, -.1), 0, '#ffd9a0', .012); S['hall'] = spot(K, (-1.75, -1.05, .95), (.05, -.62, 0), 60., '#b9d2f0', .62, .35, .05); S['motes'] = motes(K, ((-.4, -.9, .01), (.4, -.05, .35)), 60, .0005, '#fff4dc'); S['cam'] = K.cam(45, 4.); return S
DAYS = [(-9, '#ffd49a', 1., .10, .02), (W.a(0) + 2.6, '#7fa0d8', .06, .0, .3), (COME[1] - 1.5, '#eef4ff', .55, -.35, .0), (COME[1] + 1.7, '#7fa0d8', .06, 0, .3), (COME[2] - 1.35, '#ffb070', .95, .32, .0), (COME[3] - .75, '#ffe9c8', 1., -.14, .0), (COME[4] - 1.2, '#fff0d8', 1.1, .06, .0)]
CAM = [(0, (.085, -.665, .215), (.022, -.185, .050), 47, 3.2), (W.b(0), (.070, -.70, .245), (.018, -.190, .050), 47, 3.2), (COME[1] + 1.2, (.05, -1.04, .31), (.0, -.17, .080), 42, 4.), (W.a(3), (.02, -1.24, .43), (.0, -.26, .070), 41, 4.5), (W.a(4) - .3, (-.02, -1.62, .66), (-.0, -.44, .035), 40, 5.), (W.a(4) + 2.2, (-.03, -1.92, .86), (-.0, -.56, .020), 40, 5.6), (DURATION, (-.03, -1.99, .91), (-.0, -.58, .015), 40, 5.6)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; w = np.array([ease(a - .45, a + .45, t) for a, *_ in DAYS] + [0]); w[0] = 1; col, en, dx = np.array(lin(DAYS[0][1])[:3]), DAYS[0][2], DAYS[0][3]
    for k, (a, c, e, x, _) in enumerate(DAYS[1:], 1): col = col * (1 - w[k]) + np.array(lin(c)[:3]) * w[k]; en = mix(en, e, w[k]); dx = mix(dx, x, w[k])
    S['sun'].rotation_euler = mathutils.Vector((-dx, -1, -.092)).to_track_quat('-Z', 'Y').to_euler(); S['sun'].data.energy = 26 * en; S['sun'].data.color = tuple(map(float, col)); p = S['sky'].node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (*map(float, col), 1); p.inputs['Emission Strength'].default_value = .25 + 3.6 * en; S['w'].node_tree.nodes['Background'].inputs[1].default_value = .07 + .12 * en; S['hall'].data.energy = 22 + 62 * en
    for o, (x, y, a, z, tx, ty, before), c in zip(S['new'], NEW, COME):
        k = (t - c) / 1.15; o.hide_render = bool(k < -.25)
        if k >= 1: zz, px, py = z, tx, ty; X, Y, A = x, y, a
        else: q = 1 - (1 - max(0, k)) ** 2.6; X, Y, A = mix(x * .5, x, q), mix(.13, y, q), mix(a * .15, a, q); zz, px, py, _ = rest(X, Y, A, before); zz = zz if Y < -.09 else mix(.0020, zz, ease(-.02, -.09, Y)); px, py = (px, py) if Y < -.09 else (0., 0.)
        o.location = (X, Y, zz); o.rotation_quaternion = mathutils.Euler((0, 0, A)).to_quaternion() @ mathutils.Euler((math.atan(py), -math.atan(px), 0)).to_quaternion()
    S['motes'](t); q = path(CAM, t); shoot(S, CAM, t, .13, 1., focus=np.array([q[3], mix(-.24, -.50, ease(W.a(3), W.a(4) + 1, t)), .02]))
