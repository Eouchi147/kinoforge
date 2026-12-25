"""One Line, "Pay the worker before the sweat dries" (Sunan Ibn Majah 2443): noon. Work gloves, dark with sweat, lie at the edge of a hot stone wall somebody has just finished; drops fall from a finger. The wet shrinks in the leather and leaves a white line of salt. Beside them stands a little tower of coins that nobody moves. In the end one last dark place is left, small as a thumb."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-worker', lead=.6, wait={0: .8, 2: .5, 4: 1.0}, ink=True, logo=1300, src=1); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .35}
GX, GY, GR = -.020, .075, -.35; COIN = np.array([.128, .135]); TIPF = None; T1 = W.a(3) + .2; T2 = W.a(4) + .1
DROPS = [.25, 1.5, 3.1, 5.6]  # the pauses grow
def glove_mat(K):
    def f(n, l, p):
        a = os.path.join(H, '..', 'assets', 'garden_gloves_01', 'textures', 'garden_gloves_01_'); d = pic(n, l, K, os.path.join(H, 'glove.jpg'), 'Cubic').outputs[0]; nm = pic(n, l, K, a + 'nor_gl_2k.jpg', 'Linear', data=True).outputs[0]; h = n.new('ShaderNodeSeparateColor'); h.mode = 'HSV'; l.new(d, h.inputs[0]); knit = ramp(n, l, math_(n, l, 'MULTIPLY', h.outputs[1], h.outputs[2]), (.16, 0.), (.30, 1.)); grain = noi(n, l, 230, 6, .65); dirt = ramp(n, l, noi(n, l, 16, 8, .66), (.44, 0.), (.72, 1.)); v = mixc(n, l, d, '#a58a70', math_(n, l, 'MULTIPLY', dirt, .45), 'MULTIPLY')
        w = att(n, 'wetness'); th = n.new('ShaderNodeValue'); th.name = 'DRY'; th.outputs[0].default_value = 0.; e = math_(n, l, 'SUBTRACT', math_(n, l, 'ADD', w, math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', noi(n, l, 45, 7, .62), .5), .30)), th.outputs[0]); wet = ramp(n, l, e, (.0, 0.), (.045, 1.)); salt = ramp(n, l, math_(n, l, 'ADD', e, .5), (.36, 0.), (.462, .55), (.492, 1.), (.503, 0.)); old = ramp(n, l, math_(n, l, 'SUBTRACT', w, .03), (.0, 0.), (.05, 1.)); salt = math_(n, l, 'MULTIPLY', math_(n, l, 'MULTIPLY', salt, old), ramp(n, l, noi(n, l, 380, 5, .7), (.35, .15), (.6, 1.)))
        c = mixc(n, l, v, mixc(n, l, v, '#80624a', 1., 'MULTIPLY'), wet); l.new(mixc(n, l, c, '#fbf6ea', math_(n, l, 'MULTIPLY', math_(n, l, 'MULTIPLY', salt, knit), .85)), p.inputs['Base Color']); l.new(math_(n, l, 'SUBTRACT', mixc(n, l, (.50,) * 3 + (1,), (.88,) * 3 + (1,), knit), math_(n, l, 'MULTIPLY', wet, .30)), p.inputs['Roughness']); q = n.new('ShaderNodeNormalMap'); q.inputs[0].default_value = .9; l.new(nm, q.inputs['Color']); bump(n, l, p, grain, .38, .0008, q.outputs[0])
    return K.mat('leather', '#cf9f66', .8, tex=f)
def coins(K, at, n, seed, m):
    """a little tower of old coins, none quite over the other"""
    g = np.random.default_rng(seed); P = [(0, 0), (.0040, 0), (.0046, .0003), (.0092, .0003), (.0098, .0006), (.0112, .0006), (.0119, .0003), (.0121, .0007), (.0121, .0017), (.0119, .0021), (.0112, .0019), (.0098, .0019), (.0092, .0022), (.0046, .0022), (.0040, .0025), (0, .0025)]; z = at[2]
    for i in range(n):
        o = K.lathe('coin', P, m, 80, loc=(at[0] + g.normal(0, .0007), at[1] + g.normal(0, .0007), z), rot=(0, 0, g.uniform(0, 6))); z += .0023
        if i == n - 1:
            for k in range(8): a = k * math.pi / 4; K.lathe('dot', [(0, .0005), (.0006, .0004), (.0008, 0)], m, 14, loc=(at[0] + .0069 * math.cos(a), at[1] + .0069 * math.sin(a), z - .0001))
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#a9c6ee', .42); D = (.42, -.30, 1.); K.sun(tuple(-np.array(D)), 9.2, '#fff1d8', .010)
    def st(n, l, p):
        c = n.new('ShaderNodeTexCoord'); a = os.path.join(H, '..', 'assets', 'concrete_wall_003'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1.6,) * 3; l.new(c.outputs['Object'], m.inputs[0]); d = pic(n, l, K, a + '/diff.jpg', 'Linear', 'REPEAT', m.outputs[0]); d.projection = 'BOX'; d.projection_blend = .2; b = mixc(n, l, mixc(n, l, d.outputs[0], '#d9d2c4', .62), '#fffaf0', .8, 'MULTIPLY'); w = ramp(n, l, math_(n, l, 'ADD', att(n, 'wet'), math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', noi(n, l, 170, 5, .6), .5), .5)), (.40, 0.), (.62, 1.)); r = att(n, 'ring'); l.new(mixc(n, l, mixc(n, l, b, mixc(n, l, b, '#75695a', 1., 'MULTIPLY'), w), '#fffdf6', math_(n, l, 'MULTIPLY', r, .55)), p.inputs['Base Color']); l.new(math_(n, l, 'SUBTRACT', .88, math_(n, l, 'MULTIPLY', w, .5)), p.inputs['Roughness']); g = math_(n, l, 'ADD', noi(n, l, 90, 9, .7), math_(n, l, 'MULTIPLY', ramp(n, l, noi(n, l, 210, 3), (.62, 0.), (.70, 1.)), -.5)); bump(n, l, p, g, .6, .0016)
    m = K.mat('stone', '#d9d2c4', .88, tex=st)
    for i, (x, sx) in enumerate(((-.52, .55), (.045, .565), (.62, .565))): K.box('cope', (sx, .52, .075), m, .010, loc=(x, .185, -.0375 - .0004 * i))
    X, Y = np.meshgrid(np.linspace(-.16, .16, 300), np.linspace(-.42, -.0765, 322)); S['X'], S['Y'] = X, Y  # the lower step, where the drops fall
    mo = K.mat('mortar', '#b9b2a4', .95, bump=(140, .9, .003)); K.box('joint', (1.8, .47, .02), mo, .004, loc=(.05, .19, -.083)); K.box('lower', (2.4, 1.1, .30), m, .010, loc=(0, -.02, -.243)); S['g'] = K.grid('step', X, Y, X * 0 - .0925, m); attrs(S['g'], wet=X * 0, ring=X * 0); K.box('wallb', (6, .1, 4), tile(K, 'wb', 'white_plaster_02', 1.6, '#e9e4d8', rough=.95), 0, loc=(0, 1.35, .9)); K.box('ground', (6, 3, .1), K.mat('gr', '#cfc4b0', .95), 0, loc=(0, 0, -.45))
    me = prop(K, 'garden_gloves_01'); me.materials.clear(); me.materials.append(glove_mat(K)); o = S['gl'] = K.add('glove', me); v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); S['gv'] = v; o.location = (GX, GY, .0005); o.rotation_euler = (0, 0, GR); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1
    lo, hi = v.min(0), v.max(0); u = (v - lo) / (hi - lo); c = np.array([.42, .46]); d = np.hypot((u[:, 0] - c[0]) * .8, (u[:, 1] - c[1]) * 1.); attrs(o, wetness=1.12 - 1.5 * d + .22 * (noise(u[:, 0][None] * 5, u[:, 1][None] * 5, 4, 4)[0] - .5)); print('glove', lo, hi)
    gm = K.mat('gold', '#e8b04a', .22, 1., bump=(500, .3, .0005)); sl = K.mat('silver', '#d8d2c6', .25, 1., bump=(500, .3, .0005)); coins(K, (COIN[0], COIN[1], 0), 13, 2, gm); coins(K, (COIN[0] + .030, COIN[1] - .012, 0), 8, 4, gm); coins(K, (COIN[0] + .014, COIN[1] + .031, 0), 10, 5, sl)
    t = prop(K, 'trowel_01'); K.add('trowel', t, loc=(-.30, .28, 0), rot=(0, 0, 2.2)); wt = clear(K, 'drop', '#ffffff', 1.33); S['dr'] = K.lathe('dr', [(0, -1), (.5, -.87), (.86, -.5), (1, 0), (.86, .55), (.5, 1.15), (.15, 1.75), (0, 1.95)], wt, 28); S['spl'] = [K.lathe('sp', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], wt, 12) for _ in range(8)]; S['heat'] = motes(K, ((-.3, -.2, .02), (.3, .5, .4)), 40, .0004, '#ffffff'); S['cam'] = K.cam(60, 4.); return S
TIP = np.array([.052, -.092, -.010])
CAM = [(0, (.13, -.56, .155), (.030, -.02, -.012), 58, 4.), (W.b(0), (.11, -.56, .210), (.022, -.005, .004), 58, 4.), (T1 - 1.2, (.07, -.50, .290), (.020, .040, .018), 58, 4.), (T1 + 1., (.085, -.36, .185), (.085, .085, .018), 50, 3.2), (T2 + .3, (.070, -.35, .190), (.078, .080, .018), 50, 3.2), (T2 + 2.4, (.02, -.47, .225), (.030, .055, .016), 53, 4.), (DURATION, (.01, -.47, .235), (.026, .055, .016), 55, 4.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; k = np.interp(t, [0, W.a(1), W.b(2), T2, DURATION], [.05, .30, .66, .90, 1.03]); S['gl'].active_material.node_tree.nodes['DRY'].outputs[0].default_value = float(k); X, Y = S['X'], S['Y']; wet = X * 0; ring = X * 0; hi = True
    for j, a in enumerate(DROPS):
        T = a + .13; px, py = TIP[0] + .004 * math.sin(5 * j), TIP[1] - .012 + .004 * math.cos(7 * j)
        if t > T: x = t - T; r0 = .0135 * (1 - math.exp(-x / .10)); r = r0 * max(0., 1 - (x / 5.2) ** 1.5); d = np.hypot(X - px, Y - py); wet = np.maximum(wet, np.clip(.5 + (r - d) / .004, 0, 1) if r > .001 else 0 * d); ring = np.maximum(ring, np.exp(-((d - .0128) / .0011) ** 2) * min(1., x / 3) * .45)
        if a - .9 < t < T: f = t - a; g = ease(a - .9, a, t); hi = False; S['dr'].location = (px, py + .012 * (1 - 1), TIP[2] - .0030 * g - (4.9 * f * f if f > 0 else 0)); s = .0026 * g; S['dr'].scale = (s, s, s * (1 if f < 0 else .8)); 
        x = t - T
        if 0 < x < .30:
            for q, o in enumerate(S['spl']): b = q * .785 + j; z = -.0925 + .42 * x * (1 + .3 * math.sin(3 * q)) - 4.9 * x * x; o.hide_render = z < -.0925; o.location = (px + .13 * x * math.cos(b), py + .13 * x * math.sin(b), z + .0006); o.scale = (.0007,) * 3
    if not any(0 < t - a - .13 < .30 for a in DROPS): [setattr(o, 'hide_render', True) for o in S['spl']]
    S['dr'].hide_render = hi; attrs(S['g'], wet=wet, ring=ring); S['g'].data.update(); S['heat'](t); q = path(CAM, t); f = keys(t, (T1 - .6, 0.), (T1 + .5, 1.), (T2 + .5, 1.), (T2 + 1.8, 0.)); shoot(S, CAM, t, keys(t, (1., -.27), (5., -.35), (T1 - 1., -.37), (T1 + 1., -.405), (T2 + .3, -.405), (T2 + 2.4, -.32)), 1., focus=mix(mix(np.array([.04, -.09, .0]), np.array([0, .045, .030]), ease(1., 4., t)), np.array([COIN[0], COIN[1] - .01, .015]), f))
