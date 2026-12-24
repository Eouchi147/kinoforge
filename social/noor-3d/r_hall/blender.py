"""The Road, the king's hall across the water: old wood, stone floor, candles, one high window, two tall doors. Every seat is empty: the king is only told about. No symbol of any faith is shown; metres. The hall runs along y: the window at the far end (+y), the doors at the near end (-y)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from drape import drape
SETTINGS = {'samples': 80, 'look': 'AgX - Medium High Contrast', 'exposure': 1.15, 'max_bounces': 7}; EACH = 10.
def V(on, a, b, lens=(28, 30), win=1., sun=1., cand=1., door=0., dk=0., grow=0, sky=.12): return dict(on=on, a=a, b=b, lens=lens, win=win, sun=sun, cand=cand, door=door, dk=dk, grow=grow, sky=sky)
SHOTS = [
 V('', ((0, -11.5, 2.0), (0, 12, 3.0)), ((0, -7.5, 1.8), (0, 12, 2.8)), (26, 27)),
 V('', ((-3.0, -1.5, 1.7), (.6, 5.0, .3)), ((-1.5, -2.4, 1.6), (.8, 4.6, .3)), (30, 32), sun=1.5),
 V('', ((1.4, -7.5, 1.25), (-2.2, 3, 1.35)), ((1.0, -4.6, 1.2), (-2.3, 5, 1.3)), (38, 42), win=.12, sun=0, cand=1.5, sky=.03),
 V('', ((-.6, -3.5, 1.5), (-2.6, 2.5, 2.2)), ((-.4, -3.0, 1.5), (-2.0, 3.0, 7.0)), (28, 25), win=.6),
 V('', ((0, -4.5, 1.9), (0, 12, 4.2)), ((0, 1.0, 2.1), (0, 12, 4.8)), (30, 32), grow=1),
 V('', ((1.6, 6.5, 1.7), (0, -13, 1.9)), ((.5, 4.8, 1.7), (0, -13, 1.8)), (30, 33), door=1., dk=1., win=.5),
 V('', ((-1.9, 6.0, 1.5), (.15, 9.6, 1.05)), ((-1.0, 6.9, 1.35), (.15, 9.6, .98)), (34, 38), sun=.6),
 V('', ((-1.95, -1.55, 1.42), (-2.45, -.6, 1.42)), ((-2.2, -1.12, 1.46), (-2.46, -.6, 1.45)), (54, 64), win=.35, sun=0, cand=1.2, sky=.05),
 V('', ((0, 4.0, 2.0), (0, -13, 2.0)), ((0, -1.0, 1.8), (0, -13, 1.9)), (30, 30), door=1.5, dk=1.6, win=.6),
 V('gifts', ((-.9, 5.0, 1.45), (.0, 6.4, .95)), ((.8, 5.0, 1.4), (.05, 6.4, .95)), (38, 42), sun=.8),
 V('lampg', ((.5, 4.9, 1.35), (.0, 6.4, 1.12)), ((.18, 5.45, 1.25), (.0, 6.4, 1.13)), (46, 54), win=.10, sun=0, cand=.5, sky=.02)]
DURATION = EACH * len(SHOTS); L, B, HT = 13., 5.2, 7.0  # half length, half width, height of the walls
def build(bpy, ctx):
    K = Kit(bpy); G = {}; rng = np.random.default_rng(17); W = K.world('#8ea6c2', .12); g = lambda k, *o: (G.setdefault(k, []).extend(x for x in o if x), o[0])[1]; T = lambda n, t, s, c, **k: tile(K, n, t, s, c, **k)
    wood = T('wood', 'wood_table_worn', 1.6, '#8a6040', bump=1.5); dark = T('dark', 'wood_table_worn', 1.1, '#54392a', bump=1.6); stonef = T('floor', 'plastered_wall_04', 1.9, '#9a8468', bump=1.2, rough=.42); wall = T('wall', 'plastered_wall_04', 3.0, '#c7ab86', bump=1.5, sat=.75); brass = K.mat('brass', '#b98a3c', .3, 1, bump=(60, .2, .002)); wax = K.mat('wax', '#f3e6c4', .5, bump=(12, .2, .004), Subsurface_Weight=.4); red = T('red', 'rough_linen', .3, '#7c2a22', rough=.95)
    # floor of broad flags, walls, one high window, two doors
    for i in range(-7, 8):
        for j in range(-17, 18): o = K.box('fg', (.745, .77, .08), stonef, .012, loc=(i * .75 + (.37 if j % 2 else 0), j * .78, -.04 + rng.normal(0, .003)), rot=(rng.normal(0, .003), rng.normal(0, .003), 0))
    for s in (-1, 1): K.box('wl', (.5, 2 * L + 1, HT + .6), wall, .03, loc=(s * (B + .25), 0, HT / 2 + .1)); K.box('wn', (B - .85, .5, HT + 3), wall, .03, loc=(s * (B + .85) / 2, L + .25, HT / 2 + 1.4)); K.box('wd', (B - 1.5, .5, HT + 3), wall, .03, loc=(s * (B + 1.5) / 2, -L - .25, HT / 2 + 1.4))
    K.box('wb', (1.72, .5, 3.1), wall, .03, loc=(0, L + .25, 1.5)); K.box('wt', (1.72, .5, 3.6), wall, .03, loc=(0, L + .25, 8.2)); K.box('dt', (3.02, .5, 6.0), wall, .03, loc=(0, -L - .25, 7.2)); K.box('sill', (2.0, .8, .14), dark, .02, loc=(0, L + .1, 3.08)); [K.box('jb', (.16, .7, 3.5), dark, .02, loc=(s * .86, L + .1, 4.75)) for s in (-1, 1)]; K.box('lt', (2.0, .8, .2), dark, .02, loc=(0, L + .1, 6.42))
    dr = []
    for s in (-1, 1):
        h = K.empty('hinge', (s * 1.46, -L - .02, 0)); [K.box('pl', (.283, .09, 4.1), wood, .012, loc=(-s * (.145 + .29 * i), 0, 2.08), par=h) for i in range(5)]; [K.box('br', (1.4, .05, .22), dark, .01, loc=(-s * .72, .07, z), par=h) for z in (.6, 2.1, 3.6)]; ring = K.lathe('ring', [(.11 + .012 * math.cos(a), .012 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)], brass, 48, loc=(-s * 1.25, .12, 1.35), rot=(math.pi / 2, 0, 0), par=h); dr.append((s, h))
    # pillars, brackets, beams, rafters, boards
    PY = [-10.2, -6.6, -3.0, .6, 4.2, 7.8]
    for y in PY:
        for s in (-1, 1):
            x = s * 3.25; K.lathe('pil', [(0, 0), (.34, 0), (.34, .22), (.27, .30), (.235, .42), (.21, 2.6), (.235, 2.68), (.235, 2.80), (.205, 2.90), (.20, 5.5), (.26, 5.6), (.30, 5.75), (.30, 5.95), (0, 5.95)], dark, 48, loc=(x, y, 0)); K.box('cap', (.7, 1.5, .26), dark, .05, loc=(x, y, 6.08)); K.box('bm', (.34, .30, .02), brass, .004, loc=(x, y, 2.74)) if False else None
            K.box('tie', (2.2, .26, .3), dark, .03, loc=(s * 4.25, y, 6.35)); K.box('brc', (.16, .16, 2.0), dark, .02, loc=(s * 2.62, y, 5.7), rot=(0, -s * .72, 0))
        K.box('bmx', (6.7, .32, .38), dark, .04, loc=(0, y, 6.45))
    for s in (-1, 1): K.box('pln', (.36, 2 * L, .34), dark, .03, loc=(s * 3.25, 0, 6.38))
    ang = math.atan2(2.7, B + .3)
    for s in (-1, 1):
        for i in range(27): K.box('rf', (6.35, .15, .2), dark, .015, loc=(s * (B + .3) / 2, -L + i, 7.95), rot=(0, s * ang, 0))
        for i in range(24): u = (i + .5) / 24; K.box('bd', (.262, 2 * L + .9, .04), wood, .006, loc=(s * (B + .4) * u, 0, 9.42 - 2.72 * u + .02), rot=(0, s * ang, 0))
    # empty seats along both walls, candle stands between the pillars, a carpet up the middle
    for s in (-1, 1):
        for y in np.arange(-9.5, 7.5, 2.4): K.box('bs', (.46, 2.0, .06), wood, .012, loc=(s * 4.65, y, .5)); K.box('bk', (.05, 2.0, .62), wood, .012, loc=(s * 4.92, y, .92)); [K.box('bl', (.40, .07, .47), dark, .01, loc=(s * 4.66, y + d, .235)) for d in (-.85, .85)]
    def rug(n, l, p):
        c = n.new('ShaderNodeTexCoord'); q = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], q.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'ABSOLUTE'; l.new(q.outputs['X'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = lin('#6e2219'); e[1].position = .66; e[1].color = lin('#c79a4a'); e.new(.70).color = lin('#22333f'); e.new(.80).color = lin('#c79a4a'); e.new(.83).color = lin('#6e2219'); l.new(a.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); w = n.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 220; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .004; l.new(c.outputs['Object'], w.inputs['Vector']); l.new(w.outputs['Fac'], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    xx, yy = np.meshgrid(np.linspace(-.95, .95, 60), np.linspace(-12, 8.4, 500)); K.grid('rug', xx, yy, .012 + .012 * noise(xx * 1.5, yy * .8, 5, 4), K.mat('rug', '#6e2219', .95, tex=rug))
    fm = K.mat('flame', '#ffb35c', 1, emit=30); fp = [(.0001, 0), (.0062, .006), (.0078, .015), (.0056, .030), (.0022, .046), (0, .055)]; LP, FL = [], []
    def candle(x, y, z, h, r=.028, lit=True, k=None):
        dr_ = [(0, 0), (r * 1.18, 0), (r * 1.05, .01), (r, .03), (r * .99, h - .012), (r * .86, h), (r * .45, h - .006), (0, h - .008)]; o = [K.lathe('cn', dr_, wax, 40, loc=(x, y, z))]
        for i in range(4): a = rng.uniform(0, 6.3); q = h * rng.uniform(.25, .7); o.append(K.lathe('dp', [(0, -q), (.0045, -q + .003), (.0034, -q * .5), (.003, 0), (0, .002)], wax, 14, loc=(x + r * .98 * math.cos(a), y + r * .98 * math.sin(a), z + h - .008)))
        o.append(K.lathe('wk', [(0, 0), (.0012, 0), (.0010, .012), (0, .013)], K.D.materials.get('wick') or K.mat('wick', '#1b130d', 1), 8, loc=(x, y, z + h - .008))); f = K.lathe('fl', fp, fm, 24, loc=(x, y, z + h)); f.visible_shadow = False; o.append(f); FL.append(f); g(k, *o) if k else None; return o
    for y in (-8.4, -4.8, -1.2, 2.4, 6.0):
        for s in (-1, 1):
            x = s * 2.45; yy_ = y + .6; K.lathe('st', [(0, 0), (.2, 0), (.19, .02), (.05, .05), (.022, .1), (.018, .6), (.034, .64), (.018, .68), (.016, 1.2), (.11, 1.23), (.115, 1.25), (0, 1.245)], brass, 48, loc=(x, yy_, 0)); candle(x, yy_, 1.245, .17 + .05 * rng.random()); LP.append((K.point((x, yy_, 1.55), 1, '#ffad5e', .03), 26.))
    # the seat of the king, empty, on two steps; a closed scroll beside it
    for i, (w, d) in enumerate(((3.4, 2.4), (2.6, 1.8))): K.box('stp', (w, d, .17), stonef, .02, loc=(0, 10.2 + .2 * i, .085 + .17 * i))
    cx, cy, cz = 0, 10.3, .34; [K.box('lg', (.10, .10, .52), dark, .015, loc=(cx + a * .36, cy + b * .3, cz + .26)) for a in (-1, 1) for b in (-1, 1)]; K.box('seat', (.86, .72, .10), dark, .025, loc=(cx, cy, cz + .50)); cu = K.box('cush', (.70, .56, .10), red, .045, loc=(cx, cy - .02, cz + .60)); K.box('back', (.82, .09, 1.15), dark, .03, loc=(cx, cy + .33, cz + 1.10)); [K.box('pst', (.10, .12, 1.45), dark, .02, loc=(cx + a * .42, cy + .33, cz + 1.02)) for a in (-1, 1)]; [K.lathe('knob', [(0, 0), (.05, .01), (.065, .06), (.045, .11), (.015, .15), (0, .16)], brass, 32, loc=(cx + a * .42, cy + .33, cz + 1.74)) for a in (-1, 1)]; [K.box('arm', (.10, .72, .08), dark, .025, loc=(cx + a * .42, cy - .02, cz + .86)) for a in (-1, 1)]; [K.box('ap', (.08, .08, .34), dark, .012, loc=(cx + a * .42, cy - .32, cz + .69)) for a in (-1, 1)]
    for i in range(5): K.box('slt', (.05, .03, .9), wood, .01, loc=(cx - .26 + .13 * i, cy + .275, cz + 1.12))
    pm = T('paper', 'rough_linen', .5, '#e3cfa2', rough=.9, bump=.3); tb = lambda x, y, z: (K.lathe('tb', [(0, 0), (.22, 0), (.2, .03), (.045, .07), (.035, .5), (.05, .6), (.27, .64), (.28, .67), (0, .675)], dark, 64, loc=(x, y, z))); tb(.85, 9.75, .17 * 1); K.lathe('scr', [(0, -.17), (.028, -.17), (.029, -.165), (.029, .165), (.028, .17), (0, .17)], pm, 40, loc=(.85, 9.75, .875), rot=(0, math.pi / 2, .5)); K.lathe('tie', [(.0298, -.008), (.0312, 0), (.0298, .008)], red, 40, loc=(.85, 9.75, .875), rot=(0, math.pi / 2, .5))
    # a table for the gifts, or for one lamp of glass
    for k in ('gifts', 'lampg'): g(k, K.box('top', (2.1, .85, .07), wood, .015, loc=(0, 6.4, .80)), *[K.box('tl', (.09, .09, .77), dark, .012, loc=(a * .95, 6.4 + b * .34, .385)) for a in (-1, 1) for b in (-1, 1)])
    lea = [K.mat('lea%d' % i, c, .55, bump=(26, .35, .004), Coat_Weight=.1) for i, c in enumerate(('#6d3a1e', '#8c5327', '#43261a', '#a06a34'))]
    for i in range(6): r = .052 - .003 * (i % 3); lo = .62 - .05 * (i % 2); g('gifts', K.lathe('roll', [(0, -lo / 2), (r * .3, -lo / 2 + .004), (r * .34, -lo / 2), (r * .94, -lo / 2), (r, -lo / 2 + .008), (r, lo / 2 - .008), (r * .94, lo / 2), (r * .34, lo / 2), (r * .3, lo / 2 - .004), (0, lo / 2)], lea[i % 4], 56, loc=(-.72 + (i if i < 3 else i - 2.5) * .108, 6.42, .888 + (.092 if i > 2 else 0) ), rot=(math.pi / 2 + .03, 0, .06 * (i % 3 - 1))))
    [g('gifts', K.box('fold', (.46 - .02 * i, .34 - .015 * i, .042), lea[(i + 1) % 4], .019, loc=(.02 + .012 * math.sin(i * 2), 6.44 + .01 * math.cos(i * 3), .857 + .044 * i), rot=(0, 0, .05 * math.sin(i * 5)))) for i in range(5)]; g('gifts', K.box('strap', (.03, .365, .232), lea[2], .012, loc=(.02, 6.44, .950)), K.box('strap', (.49, .028, .232), lea[2], .012, loc=(.02, 6.44, .9495))); gold = K.mat('gold', '#e0ab45', .22, 1)
    g('gifts', K.lathe('bw', [(0, 0), (.06, 0), (.062, .012), (.13, .06), (.155, .10), (.15, .10), (.12, .058), (0, .02)], brass, 72, loc=(.62, 6.36, .835)))
    for i in range(70): a, r_ = rng.uniform(0, 6.3), .115 * math.sqrt(rng.random()); g('gifts', K.lathe('co', [(0, 0), (.0135, 0), (.0145, .001), (.0145, .0022), (.0135, .003), (0, .0028)], gold, 24, loc=(.62 + r_ * math.cos(a), 6.36 + r_ * math.sin(a), .868 + .05 * (1 - (r_ / .13) ** 2) * rng.random() + .012), rot=(rng.uniform(-.5, .5), rng.uniform(-.5, .5), 0)))
    gl = K.mat('glass', '#fff6e8', .03, Transmission_Weight=1., IOR=1.06); g('lampg', K.lathe('gls', [(0, 0), (.05, 0), (.052, .008), (.024, .022), (.02, .05), (.05, .072), (.098, .105), (.112, .135), (.108, .137), (.094, .11), (.046, .08), (0, .078)], K.mat('green', '#2f7d6b', .08, Transmission_Weight=.75, IOR=1.2, Coat_Weight=.5), 96, loc=(0, 6.4, .835)), K.lathe('oil', [(0, .124), (.101, .124), (.101, .126), (0, .126)], K.mat('oil', '#d99a2e', .06), 64, loc=(0, 6.4, .835)), K.lathe('wick', [(0, .11), (.003, .11), (.003, .142), (0, .143)], dark, 10, loc=(0, 6.4, .835))); f = K.lathe('fl', [(a * 1.3, b * 1.3) for a, b in fp], fm, 24, loc=(0, 6.4, .972)); f.visible_shadow = False; g('lampg', f); lp = K.point((0, 6.4, 1.03), 0, '#ffb35c', .02)
    # light: the sky in the window, the sun through it, day in the doors, dust in the beam
    win = K.area((0, L - .1, 4.75), (0, 0, 1.0), 1.7, 1, '#cfe0f5'); win.visible_camera = False; dy_ = K.area((0, -L + .3, 2.2), (0, 2, 1), 2.8, 1, '#fff1dc'); dy_.visible_camera = False; sun = K.sun((-.10, -1, -.62), 1, '#ffe0b0', .012); pane = K.mesh('pane', [(-3, L + 1.5, 1), (3, L + 1.5, 1), (3, L + 1.5, 9), (-3, L + 1.5, 9)], [(0, 1, 2, 3)], K.mat('pane', '#dfeaf7', 1, emit=4), smooth=False); pane.visible_shadow = False; out = K.mesh('out', [(-7, -L - 6, -1), (7, -L - 6, -1), (7, -L - 6, 9), (-7, -L - 6, 9)], [(0, 1, 2, 3)], K.mat('out', '#fff3df', 1, emit=5), smooth=False); out.visible_shadow = False; dm = K.mat('dustm', '#fff0d4', 1, emit=.5)
    for i in range(240): u = rng.random(); K.lathe('d', [(0, -.0032), (.0032, 0), (0, .0032)], dm, 6, loc=(-1.0 * u + rng.uniform(-.7, .7), 12 - 9 * u, 4.6 - 4.3 * u + rng.uniform(-1, 1) + .4))
    fil = K.area((0, -2, 6.0), (0, 2, 0), 4.0, 60, '#ffd9ae'); fil.visible_camera = False; fil.visible_glossy = False
    return dict(fil=fil, K=K, W=W, G=G, LP=LP, FL=FL, win=win, dy=dy_, sun=sun, lp=lp, dr=dr, cam=K.cam(30, 0))
def shot(S, n, u):
    K, s = S['K'], SHOTS[n]; on = s['on'].split(); w = 1 + 2.2 * ease(.05, .95, u) if s['grow'] else 1
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = k not in on
        for sx, h in S['dr']: h.rotation_euler = (0, 0, -sx * 1.45 * min(1, s['door']))
        for p, e in S['LP']: p.data.energy = e * s['cand']
        for o in S['FL']: o.hide_render = s['cand'] <= 0
        S['W'].node_tree.nodes['Background'].inputs[1].default_value = s['sky'] * 4.5; S['dy'].data.energy = 420 * s['dk']; S['lp'].data.energy = 34 if 'lampg' in on else 0
    S['fil'].data.energy = 40 + 150 * min(1, s['win'] + s['dk']) * w; S['win'].data.energy = 230 * s['win'] * w; S['sun'].data.energy = 9 * s['sun'] * w; K.D.materials['pane'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4 * s['win'] * w
    e = u * u * (3 - 2 * u) * .35 + u * .65; at = lambda i: tuple(mix(np.array(s['a'][i], float), np.array(s['b'][i], float), e)); K.look(S['cam'], at(0), at(1), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
