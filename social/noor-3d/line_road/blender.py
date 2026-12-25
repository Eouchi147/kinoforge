"""One Line, "Whoever takes a road to learn" (Sahih Muslim 2699): before sunrise a tin bus, number 7, drives over a road of school books, to the edge of the table: there the road ends. It runs into the last book, which stands there shut; the book tips over, and lies across the gap: a bridge. The bus drives over it, and on, into the morning."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-road', lead=.6, wait={1: .5, 3: .2, 4: .4}, logo=1300); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 7, 'look': 'AgX - Medium High Contrast', 'exposure': .75}
BT, HY = .018, .232; HIT = W.a(2) - .75; LAND = HIT + 1.35; GO = LAND + .75  # the bus touches the book; the book lies; the bus drives on
R0 = .22; Y1 = -.17; S1 = .80 - Y1; S2 = S1 + R0 * math.pi / 2
def road(s):
    """place and heading of the bus after s metres"""
    if s < S1: return 0., .80 - s, 0.
    if s < S2: a = (s - S1) / R0; return -R0 + R0 * math.cos(a), Y1 - R0 * math.sin(a), -a
    return -R0 - (s - S2), Y1 - R0, -math.pi / 2
SC = .80 - (HY + BT + .062)  # its bumper stands at the book
def gone(t):
    if t < HIT: v = SC / (HIT + 1.6); return max(0, v * (t + 1.6))
    push = .020 * ease(HIT, LAND - .25, t); x = max(0., t - GO); return SC + push + (.120 * (x - .6 * (1 - math.exp(-x / .6))) if x else 0.)
def lean(t):
    k = (t - HIT) / (LAND - HIT)
    if k <= 0: return 0.
    if k < 1: return .16 * ease(0, .45, k) + (math.pi / 2 - .16) * max(0, (k - .38) / .62) ** 2.3
    x = t - LAND; return math.pi / 2 - .045 * math.exp(-9 * x) * abs(math.sin(22 * x))
def copybook(K, at, turn, w=.17, d=.22):
    """a school copybook lying open: ruled pages, a red margin"""
    e = K.empty('copy', at); e.rotation_euler = (0, 0, turn); X, Y = np.meshgrid(np.linspace(-w, w, 120), np.linspace(-d / 2, d / 2, 60)); u = np.abs(X) / w; Z = .0035 + .0085 * u ** .35 * (1 - u) ** .7 * 1.6 * (1 + .1 * np.sin(5 * Y / d + X * 9)) - .0032 * np.exp(-(X / .004) ** 2)
    def tx(n, l, p): c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); y = math_(n, l, 'ABSOLUTE', math_(n, l, 'SUBTRACT', math_(n, l, 'FRACT', math_(n, l, 'DIVIDE', s.outputs[1], .0080)), .5)); ln = math_(n, l, 'GREATER_THAN', y, .462); mg = math_(n, l, 'LESS_THAN', math_(n, l, 'ABSOLUTE', math_(n, l, 'SUBTRACT', math_(n, l, 'ABSOLUTE', s.outputs[0]), .030)), .0004); l.new(mixc(n, l, mixc(n, l, mixc(n, l, '#f3ead2', '#d9c9a2', ramp(n, l, noi(n, l, 14, 6), (.45, 0.), (.8, 1.))), '#6f8fc0', ln), '#c8402e', mg), p.inputs['Base Color'])
    K.grid('pages', X, Y, Z, K.mat('ruled', '#f3ead2', .8, tex=tx, bump=None), par=e); K.box('under', (2 * w + .008, d + .008, .003), K.mat('copyc', '#24406a', .7, bump=(300, .4, .0005)), .001, loc=(0, 0, .0015), par=e); return e
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); S['w'] = K.world('#33548c', .5); wd = tile(K, 'wood', 'old_wooden_floor_01', .62, '#b99b7c', rough=.55, bump=.9, sat=.8); eA, eB = .165, -.022
    K.box('tA', (1.5, 1.35, .034), wd, .004, loc=(0, eA + .675, -.017)); K.box('tB', (2.75, 1.5, .034), wd, .004, loc=(-.55, eB - .75, -.017))
    for x, y in ((-.60, eA + .05), (.60, eA + .05), (-.60, eB - .05), (.60, eB - .05)): K.box('leg', (.05, .05, .7), wd, .004, loc=(x, y, -.38))
    for y in (eA + .02, eB - .02): K.box('rail', (1.3, .02, .07), wd, .003, loc=(0, y, -.07))
    K.box('floor', (9, 9, .04), tile(K, 'floor', 'herringbone_parquet', 1.4, '#7f8ea8', rough=.45), 0, loc=(0, 0, -.75)); K.box('back', (9, .1, 5), tile(K, 'back', 'painted_plaster_wall' if os.path.exists(os.path.join(H, '..', 'assets', 'painted_plaster_wall')) else 'white_plaster_02', 1.8, '#4f6c96', rough=.95), 0, loc=(0, 2.4, 1.2))
    S['sky'] = bayx(K, -2.75, (-1.35, .55), (.05, 1.95), [(.0, '#ffd27a'), (.22, '#ff9d4a'), (.42, '#f0776a'), (.68, '#7f7fb8'), (1., '#3f62a8')], 1., (4, 3), tile(K, 'wl', 'white_plaster_02', 1.8, '#48618a', rough=.95), '#1c2433', .05, glow=(20., '#ffa060')); S['glow'] = [o for o in K.D.objects if o.type == 'LIGHT'][0]; S['sun'] = K.sun((1, .10, -.20), 4., '#ff9a4a', .015); S['blue'] = K.area((1.5, -1.6, 1.7), (0, .1, 0), 1.6, 16., '#6f9bff'); S['back'] = K.area((.6, 1.6, 1.3), (0, .4, 0), 1.2, 26., '#6f97f0')
    book(K, (.004, .392, 0), (.165, .284, BT), '#7a2a20', 0, 'r1'); book(K, (-.006, .700, 0), (.170, .300, BT), '#27506a', .03, 'r2'); book(K, (.004, 1.0, 0), (.165, .28, BT), '#6d5a22', -.02, 'r3')
    S['hinge'] = K.empty('hinge', (0, HY, 0)); b = book(K, (0, -.150, 0), (.150, .300, BT), '#1f5a44', 0, 'br'); b.parent = S['hinge']; S['hinge'].rotation_euler = (0, 0, 0)
    for i, (x, y, sx, sy, r, c) in enumerate(((0, -.195, .165, .235, 0, '#a8741c'), (-.150, -.408, .190, .300, math.pi / 2 + .02, '#6b2333'), (-.452, -.392, .180, .285, math.pi / 2 - .03, '#23486e'), (-.755, -.388, .175, .30, math.pi / 2 + .02, '#4c6a2c'), (-1.065, -.392, .180, .30, math.pi / 2, '#8c3a1c'), (-1.37, -.392, .18, .28, math.pi / 2, '#2c3f63'))): book(K, (x, y, 0), (sx, sy, BT), c, r, f's{i}')
    copybook(K, (-.02, -.665, 0), 1.45, .12, .17); book(K, (-.42, .60, 0), (.17, .24, .035), '#5b2130', .4, 'p1'); book(K, (-.41, .59, .035), (.15, .21, .028), '#2b5a52', .1, 'p2'); book(K, (-.42, .60, .063), (.14, .20, .022), '#8a6424', .6, 'p3'); pe = K.mat('pencil', '#e0a21c', .35, Coat_Weight=.4); q = K.empty('pen', (.155, .50, .0046)); q.rotation_euler = (0, 0, -.55)
    K.lathe('pen', [(0, 0), (.0040, 0), (.0040, .135), (.0036, .1355)], pe, 6, rot=(0, math.pi / 2, 0), par=q); K.lathe('tip', [(.0036, .135), (.0011, .151)], K.mat('cedar', '#d9b07c', .7), 24, rot=(0, math.pi / 2, 0), par=q); K.lathe('lead', [(.0011, .151), (0, .156)], K.mat('lead', '#26262a', .4), 16, rot=(0, math.pi / 2, 0), par=q); K.lathe('rub', [(.0042, -.002), (.0042, -.010)], K.mat('fer', '#c9c2b0', .3, 1.), 24, rot=(0, math.pi / 2, 0), par=q); K.lathe('rubb', [(.0040, -.010), (.0040, -.018), (.003, -.020), (0, -.020)], K.mat('rubber2', '#d4766a', .8), 24, rot=(0, math.pi / 2, 0), par=q)
    S['bus'] = Bus(K, os.path.join(H, 'bus.png')); S['motes'] = motes(K, ((-.9, -.7, .02), (.4, .9, .55)), 90, .0006, '#fff0d8'); g = np.random.default_rng(5); S['pd'] = (np.stack([g.uniform(-.10, .10, 60), g.choice([eA - .0, -.068, eB], 60) + g.uniform(-.01, .01, 60), g.uniform(.0, .012, 60)], -1), g.normal(0, 1, (60, 3)) * (.16, .12, .10) + (0, 0, .10)); m = K.D.meshes.new('d'); o = K.lathe('pf', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], K.mat('puff', '#d8c9b0', .95), 6); S['puff'] = [K.add('puff', o.data) for _ in range(60)]; o.hide_render = True
    S['cam'] = K.cam(50, 4.); return S
CAM = [(0, (.150, .455, .070), (.004, .700, .044), 50, 5.), (3.2, (.185, .300, .080), (.0, .540, .044), 50, 5.), (HIT - 1.4, (.36, .13, .125), (.0, .315, .062), 48, 5.), (HIT, (.515, .110, .165), (0, .222, .078), 43, 5.6), (LAND - .2, (.515, .080, .180), (0, .170, .055), 43, 5.6), (GO + 2., (.47, -.03, .165), (0, .075, .035), 44, 5.6), (GO + 4.6, (.43, -.25, .140), (-.02, -.150, .040), 45, 5.6), (GO + 7.2, (.36, -.41, .135), (-.22, -.350, .050), 45, 5.6), (GO + 9.8, (.17, -.47, .130), (-.52, -.385, .066), 45, 5.6), (DURATION, (.02, -.47, .125), (-.80, -.385, .080), 45, 5.6)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; day = ease(W.a(2) - .3, W.b(3) + 1.2, t); S['sun'].data.energy = 5.5 * day; S['sky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = mix(.55, 2.1, day); S['glow'].data.energy = mix(9, 24, day); b = S['w'].node_tree.nodes['Background']; b.inputs[1].default_value = mix(.85, .62, day); S['blue'].data.energy = mix(46, 12, day)
    s = gone(t); x, y, a = road(s); z = BT; hop = [0., 0.]; run = t < HIT or t > GO
    if run: hop[0] = .00035 * nz(t * 1.6, 3); hop[1] = .006 * nz(t * 1.1, 7)
    for c, g in ((HY + .012, .018), (.542, .012), (-.076, .012)):  # the joints between two books: each axle dips, a little
        for ax, sg in ((-.036, 1), (.037, -1)): d = (y + ax) - c; hop[1] += sg * .035 * math.exp(-(d / (g * .6)) ** 2) * (abs(a) < .3); hop[0] -= .0010 * math.exp(-(d / (g * .6)) ** 2) * (abs(a) < .3)
    push = math.sin(26 * t) * .004 * (HIT < t < LAND); S['bus'].drive((x, y, z), a, s + (.02 * (t - HIT) if HIT < t < LAND else 0), (hop[0], hop[1] + push), 0, t * 5.); S['bus'].lampm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = mix(16, 9, day)
    for o in S['bus'].spots: o.data.energy = mix(.34, .12, day)
    S['hinge'].rotation_euler = (lean(t) - math.pi / 2, 0, 0); S['motes'](t); u = t - LAND
    for o, p, v in zip(S['puff'], *S['pd']): k = max(0, u); q = p + v * (1 - math.exp(-3.2 * k)) / 3.2 + (0, 0, -.045 * k * k); o.hide_render = not bool(0 < u < 2.2); o.location = q; o.scale = (.0009 * (1 - k / 2.4) * (.6 + abs(v[0]) * 3),) * 3
    ps = np.array([x, y, .045]); shoot(S, CAM, t, -.20, 1., focus=mix(ps, np.array([0, .16, .03]), ease(HIT, LAND, t) * (1 - ease(GO, GO + .8, t)) * .6))
