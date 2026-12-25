"""One Line, "Show mercy to those on earth" (Jami at-Tirmidhi 1924): noon on a hot window sill, and a bumblebee that can go no further. A spoon with a little water is pushed towards it. It comes, and drinks. Then the light goes soft, and the first drops of rain fall on the dry wood, and into the spoon. The bee flies. Everything is ten times as large as life."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_d import *
W = when.film(H, 'line-mercy', lead=.7, wait={0: .7, 3: .7, 4: .6}, ink=True, logo=1300); DURATION = W.dur
SETTINGS = {'samples': 40, 'max_bounces': 6, 'look': 'AgX - Medium High Contrast', 'exposure': .55}
IN0, IN1 = W.b(0) - .3, W.a(1) + 1.1; WK0, WK1 = IN1 - .1, IN1 + 1.7; DR0, DR1 = WK1 + .3, W.a(4) + .5; RAIN = W.a(3) + .3; FLY = W.a(4) + 1.35
PHI = -.62; TIPP = np.array([.105, .012]); RIM, LVL = .046, .0385; NS, NU = 150, 41
def spoon(s, u):
    """a teaspoon: s along it from the tip (metres x 10), u across it -1..1"""
    from scipy.interpolate import PchipInterpolator as PI; q = lambda x, y: PI(np.sqrt(x), y)(np.sqrt(np.clip(s, 0, 1.70)))
    w = q([0, .008, .03, .07, .13, .20, .27, .33, .39, .44, .50, .60, 1.2, 1.5, 1.62, 1.68, 1.70], [.0, .043, .080, .115, .140, .147, .134, .104, .064, .038, .028, .027, .044, .064, .066, .040, .0]); d = q([0, .03, .10, .20, .30, .40, .46, .6, 1.7], [0, .018, .040, .046, .034, .012, .002, -.004, -.007]); c = q([0, .05, .20, .34, .46, .60, .9, 1.3, 1.7], [RIM, RIM, RIM, RIM + .006, .078, .098, .100, .072, .046])
    return w * u, c + d * (np.abs(u) ** 2.4 - 1) * 1.
def smooth_(a, k): w = np.hanning(k + 2)[1:-1]; return np.convolve(np.pad(a, k // 2, 'edge'), w / w.sum(), 'valid')
g0 = np.random.default_rng(11); ND = 96
RT = RAIN + np.sort(7.2 * g0.random(ND) ** .75); RP = np.stack([g0.uniform(-.55, .85, ND), g0.uniform(-.36, .60, ND)], -1); RR = g0.uniform(.015, .034, ND)
RP[0], RT[0] = (.02, -.20), RAIN; RP[1], RT[1] = (-.20, .10), RAIN + .55; RP[2], RT[2] = (.27, -.09), RAIN + 1.0; RP[6], RP[13], RP[24], RP[37] = (.30, -.13), (.24, -.05), (.33, -.10), (.27, -.12)
BODY = lambda t: np.array([-.085, 0])
for i in range(ND):
    if abs(RP[i, 0] + .01) < .15 and abs(RP[i, 1]) < .09: RP[i, 1] -= .24  # none on the bee
AX = np.array([math.cos(PHI), math.sin(PHI)]); AY = np.array([-AX[1], AX[0]])
def inspoon(p): q = np.asarray(p) - TIPP; s, y = q @ AX, q @ AY; return (0.03 < s < .37) and abs(y) < .11
SP = [i for i in range(ND) if inspoon(RP[i])]
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); S['w'] = K.world('#cfe0ff', 1.); D = (-.35, .62, 1.05); S['sun'] = K.sun(tuple(-np.array(D)), 7., '#fff0cf', .012)
    def sill(n, l, p):
        c = n.new('ShaderNodeTexCoord'); a = os.path.join(H, '..', 'assets', 'blue_plaster_weathered')
        def im(f, data): m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1 / 1.9, 1 / 1.9, 1); m.inputs['Rotation'].default_value = (0, 0, 1.57); l.new(c.outputs['Object'], m.inputs[0]); return pic(n, l, K, os.path.join(a, f), 'Cubic', 'REPEAT', m.outputs[0], data).outputs[0]
        d, h = im('diff.jpg', 0), im('disp.jpg', 1); gr = noi(n, l, 1., 8, .62, stretch=(5, 130, 5)); cr = n.new('ShaderNodeTexVoronoi'); cr.feature = 'DISTANCE_TO_EDGE'; cr.inputs['Scale'].default_value = 8.; mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.7, 1); wob = n.new('ShaderNodeTexNoise'); wob.inputs['Scale'].default_value = 9; wob.inputs['Detail'].default_value = 6; l.new(c.outputs['Object'], wob.inputs[0]); mv = n.new('ShaderNodeMix'); mv.data_type = 'RGBA'; mv.inputs[0].default_value = .13; l.new(c.outputs['Object'], mv.inputs[6]); l.new(wob.outputs[1], mv.inputs[7]); l.new(mv.outputs[2], mp.inputs[0]); l.new(mp.outputs[0], cr.inputs['Vector']); ck = ramp(n, l, cr.outputs['Distance'], (0, 1.), (.010, .55), (.026, 0.)); fl = ramp(n, l, noi(n, l, 3.1, 9, .66), (.565, 0.), (.585, 1.))
        paint = mixc(n, l, mixc(n, l, d, '#e9fff6', .55, 'SOFT_LIGHT'), '#bfe9dc', .35); wood = mixc(n, l, '#d9c3a0', '#8f7656', ramp(n, l, gr, (.3, 0.), (.7, 1.))); k = math_(n, l, 'MAXIMUM', fl, ck); base = mixc(n, l, paint, wood, k)
        at = n.new('ShaderNodeAttribute'); at.attribute_name = 'wet'; e = noi(n, l, 60, 5, .6); wet = ramp(n, l, math_(n, l, 'ADD', at.outputs['Fac'], math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', e, .5), .35)), (.44, 0.), (.56, 1.)); l.new(mixc(n, l, base, mixc(n, l, base, '#8fb0a8', 1., 'MULTIPLY'), wet), p.inputs['Base Color']); l.new(math_(n, l, 'SUBTRACT', .72, math_(n, l, 'MULTIPLY', wet, .60)), p.inputs['Roughness'])
        hh = math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', h, .5), math_(n, l, 'SUBTRACT', math_(n, l, 'MULTIPLY', gr, .25), math_(n, l, 'MULTIPLY', k, .55))); bump(n, l, p, hh, .75, .010)
    m = K.mat('sill', '#bfe9dc', .7, tex=sill); X, Y = np.meshgrid(np.linspace(-.75, 1.05, 320), np.linspace(-.80, .70, 260)); S['X'], S['Y'] = X, Y; S['g'] = K.grid('sill', X, Y, X * 0, m); S['g'].data.attributes.new('wet', 'FLOAT', 'POINT')
    for sx, sy, lx, ly in ((6, 5.2, 0, -3.40), (6, .45, 0, .925), (2.2, 1.5, -1.85, -.05), (2, 1.5, 2.05, -.05)): K.box('sill2', (sx, sy, .3), m, 0, loc=(lx, ly, -.15))
    fr = K.mat('frame', '#7fc0b2', .6, bump=(60, .5, .004)); K.box('post', (.30, .5, 6), fr, .02, loc=(-1.10, 1.30, 2.9)); K.box('edge', (6, .10, .12), fr, .02, loc=(0, 1.2, -.03))
    def gd(n, l, p):
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], s.inputs[0]); v = n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = .85; l.new(c.outputs['Object'], v.inputs['Vector']); b = ramp(n, l, v.outputs['Distance'], (.05, 1.), (.55, 0.)); w = noi(n, l, .42, 5, .6); up = ramp(n, l, math_(n, l, 'ADD', math_(n, l, 'DIVIDE', math_(n, l, 'ADD', s.outputs[2], 3.6), 5.), math_(n, l, 'MULTIPLY', math_(n, l, 'SUBTRACT', w, .5), .9)), (.02, '#5d8a3a'), (.25, '#3f7030'), (.42, '#86a83f'), (.55, '#d9d98a'), (.68, '#fff2cf'), (.95, '#cfe4ff')); l.new(mixc(n, l, up, '#fff6c8', math_(n, l, 'MULTIPLY', b, .45)), p.inputs['Emission Color'])
    S['gd'] = K.mat('garden', '#000000', 1., emit=1.5, tex=gd); K.box('garden', (22, .1, 13), S['gd'], 0, loc=(0, 9, 3.2)).visible_shadow = False; S['bounce'] = K.area((.3, -2.6, 2.0), (0, 0, .05), 2., 26, '#ffeccc')
    s = np.r_[.06 * np.linspace(0, 1, 44) ** 2.2, np.linspace(.065, .5, 74), np.linspace(.52, 1.70, 50)]; s[-6:] = [1.62, 1.65, 1.67, 1.685, 1.695, 1.70]; u = np.linspace(-1, 1, NU); U, SS = np.meshgrid(u, s); y, z = spoon(SS, U); z = np.apply_along_axis(lambda a: smooth_(a, 5), 0, z); st = K.mat('silver', '#c9c6c0', .17, 1., tex=lambda n, l, p: (l.new(ramp(n, l, noi(n, l, 9, 7, .6), (.35, .10), (.75, .34)), p.inputs['Roughness']), l.new(mixc(n, l, '#d8d5cf', '#8a7a62', ramp(n, l, noi(n, l, 5, 7, .7), (.52, 0.), (.80, .75))), p.inputs['Base Color']), bump(n, l, p, noi(n, l, 1., 3, stretch=(14, 420, 14)), .12, .0010)))
    e = S['sp'] = K.empty('spoon'); e.rotation_euler = (0, 0, PHI); o = K.grid('spoon', SS, y, z, st, par=e); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .0085; q.offset = -1; q = o.modifiers.new('b', 'BEVEL'); q.width = .003; q.segments = 3; q.limit_method = 'ANGLE'
    A, M = 110, 46; th = np.linspace(0, 2 * math.pi, A, endpoint=False); c0 = .20; rr = np.linspace(0, .22, 200); edge = []  # where the water meets the metal
    for a in th: xs = c0 + rr * math.cos(a) * 1.05; ys = rr * math.sin(a); ws = np.maximum(1e-4, np.interp(xs, s, y[:, -1])); uu = np.clip(ys / ws, -1, 1); d = np.interp(xs, s, z[:, NU // 2]); r = np.interp(xs, s, z[:, 0]); zb = d + (r - d) * np.abs(uu) ** 2.4; k = np.argmax((zb > LVL) | (abs(ys) >= ws)); edge.append(rr[k])
    edge = smooth_(np.r_[edge[-6:], edge, edge[:6]], 7)[6 - 0:6 + A]; k = np.linspace(0, 1, M) ** .8; S['wx'] = c0 + 1.05 * k[:, None] * edge[None] * np.cos(th); S['wy'] = k[:, None] * edge[None] * np.sin(th); S['wk'] = k[:, None] + 0 * S['wx']; F = [(i * A + j, i * A + A + j, i * A + A + (j + 1) % A, i * A + (j + 1) % A) for i in range(M - 1) for j in range(A)]; S['wa'] = K.mesh('water', np.stack([S['wx'], S['wy'], S['wx'] * 0 + LVL], -1).reshape(-1, 3), F, clear(K, 'water', '#fbfdff', 1.33), par=e).data
    S['bee'] = Bee(K); wt = clear(K, 'drop', '#ffffff', 1.33); S['bead'] = []; uu = np.linspace(0, math.pi / 2, 9)
    for i in range(ND):
        o = K.lathe('bead', [(RR[i] * .42 * math.sin(x), RR[i] * .20 * math.cos(x)) for x in uu], wt, 28, loc=(*RP[i], 0)); o.scale = (0, 0, 0); S['bead'].append(o)
    S['st'] = [K.lathe('rain', [(0, 0), (.0045, .02), (.0050, .10), (.0030, .30), (0, .42)], wt, 10) for _ in range(6)]; S['sx'] = [[K.lathe('spl', [(0, -1), (.8, -.6), (1, 0), (.8, .6), (0, 1)], wt, 12) for _ in range(9)] for _ in range(4)]
    S['cam'] = K.cam(60, 8.); return S
REST = np.array([(.085, .075), (.020, .098), (-.075, .092), (.085, -.075), (.020, -.098), (-.075, -.092)])
def body(t):
    k = np.clip((t - WK0) / (WK1 - WK0), 0, 1); k = k * k * (3 - 2 * k); return mix(-.115, .000, k), mix(-.02, .0, k)
def feet(t):
    """six feet that stand while the body goes over them: three lift, then the other three"""
    n = 3; F = []
    for i in range(6):
        late = .5 * ((i in (0, 2, 4)) ^ 1); p0 = np.array([-.115, -.02]) + REST[i] * (1.12, 1.12); p1 = np.array([0, 0]) + REST[i] * ((1.06, .62) if i % 3 == 0 else (1, 1)); q = np.clip((t - WK0) / (WK1 - WK0), 0, 1) * n - late; k = 0.; up = 0.
        for j in range(n): x = np.clip((q - j) / .5, 0, 1); k += x * x * (3 - 2 * x) / n; up = max(up, math.sin(math.pi * x))
        x, y = p0 + (p1 - p0) * k; F.append((x, y, .002 + .022 * up + (RIM - .001) * ease(.7, 1., k) * (i % 3 == 0)))
    return F
def frame(bpy, ctx, S, i, t):
    K = S['K']; dim = ease(RAIN - 1.6, RAIN + 1.2, t); S['sun'].data.energy = 7. * (1 - .90 * dim); b = S['w'].node_tree.nodes['Background']; b.inputs[0].default_value = [mix(x, y, dim) for x, y in zip(lin('#cfe0ff'), lin('#b9c6d6'))]; b.inputs[1].default_value = mix(.75, .85, dim); S['gd'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = mix(1.5, .62, dim); S['bounce'].data.energy = mix(26, 12, dim)
    wet = np.zeros_like(S['X'])
    for p, r, x in zip(RP, RR, RT):
        if t > x and not inspoon(p): d = np.hypot(S['X'] - p[0], S['Y'] - p[1]); wet = np.maximum(wet, np.clip(1.5 - d / (r * mix(.75, 1.25, 1 - math.exp(-(t - x) / .8))), 0, 1))
    S['g'].data.attributes['wet'].data.foreach_set('value', wet.astype(np.float32).reshape(-1)); S['g'].data.update()
    sl = 1 - out(IN0, IN1, t); off = 1.45 * sl; S['sp'].location = (TIPP[0] + AX[0] * off, TIPP[1] + AX[1] * off, .0005); S['sp'].hide_render = False
    wx, wy = S['wx'], S['wy']; h = np.zeros_like(wx); a = (t - IN1 + .35); h += (.0030 * math.exp(-max(0, a) / .55) * math.sin(13 * a) * (wx - .2) / .17 if a > -1.2 else 0)
    if t > DR0:
        q = np.array([.165, .0]) - TIPP; tx, ty = q @ AX, q @ AY; d = np.hypot(wx - tx, wy - ty); k = ease(DR0, DR0 + .4, t) * (1 - ease(DR1, DR1 + .8, t)); h += k * .00075 * np.sin(95 * d - 21 * t) * np.exp(-d / .11) * (.6 + .4 * math.sin(5 * t))
    for j in SP:
        x = t - RT[j]
        if 0 < x < 2.6: q = RP[j] - TIPP; d = np.hypot(wx - q @ AX, wy - q @ AY); c = .42; h += .0042 * np.exp(-((d - c * x) / .045) ** 2) * np.sin(80 * (d - c * x)) * math.exp(-x / .7) + (.016 * math.sin(math.pi * min(1, x / .16)) * np.exp(-(d / .016) ** 2) * (x < .16))
    setv(S['wa'], np.stack([wx, wy, LVL + h + .0022 * np.clip((S['wk'] - .9) / .1, 0, 1) ** 2 - .0025 * ease(DR0, DR1, t)], -1))
    B = S['bee']; x, y = body(t); wake = ease(IN1 - .7, IN1, t); dr = ease(WK1 - .3, DR0, t) * (1 - ease(DR1, DR1 + .5, t)); br = .5 + .5 * math.sin(2 * math.pi * (1.1 if t < IN1 else 2.6) * t); fl = max(0., t - FLY); z = mix(.049, .066, wake) + .014 * ease(WK0 + .6, WK1, t); F = feet(t); yaw = .10 * (1 - wake); at = np.array([x, y, z]); pt = mix(-.02, .20, ease(WK0 + .6, WK1, t))
    if fl: k = min(1, fl / .25); at = at + np.array([-.35 * fl ** 2, .55 * fl ** 2, .10 * fl + 1.55 * fl ** 2]); pt += .35 * k; F = [(np.array(f) * (1 - k) + k * (at + np.array([(-.02 + .05 * (1 - q % 3)), (1 if q < 3 else -1) * .045, -.085]))) for q, f in enumerate(F)]; F = [tuple(f) for f in F]
    tw = max(0, math.sin(2.1 * t + 1)) ** 20 * (t < IN0); warm = ease(FLY - .7, FLY - .1, t)
    B.pose(tuple(at), yaw, pt, 1., F, (mix(.42, .10, wake) + .25 * dr, .10 * math.sin(1.3 * t) * wake * (1 - dr)), (mix(.05, .95, wake) + .12 * math.sin(3.1 * t) * wake, mix(.0, .90, wake) + .12 * math.sin(2.7 * t + 1) * wake), br * (.5 + .5 * wake), (.165 + .002 * math.sin(9 * t), 0, LVL - .001) if dr > .5 else None, spread=max(tw, warm), beat=1. if fl else None, t=t)
    for j, o in enumerate(S['bead']): x = t - RT[j]; k = 0. if inspoon(RP[j]) else ease(0, .10, x) * (1 + .3 * math.exp(-8 * max(0, x)) * math.sin(40 * x)) if x > 0 else 0.; o.scale = (max(k, 1e-4),) * 3; o.hide_render = bool(k <= 0 or j % 3 == 1)
    near = sorted(range(ND), key=lambda j: abs(t - RT[j] + .02))[:6]
    for o, j in zip(S['st'], near): x = RT[j] - t; o.hide_render = not bool(0 <= x < .10); o.location = (*RP[j], 8.0 * x)  # the drop that is about to land
    last = [j for j in range(ND) if 0 < t - RT[j] < .26][-4:]
    for q, G in enumerate(S['sx']):
        for v, o in enumerate(G):
            if q >= len(last): o.hide_render = True; continue
            j = last[q]; x = t - RT[j]; a = v * .698 + j; sp = .28 + .10 * math.sin(3 * v + j); z = (.75 + .25 * math.sin(5 * v + j)) * x - 4.9 * x * x * 1.; o.hide_render = bool(z <= 0); o.location = (RP[j][0] + sp * x * math.cos(a), RP[j][1] + sp * x * math.sin(a), z + .004); o.scale = (.0042 + .0016 * math.sin(7 * v),) * 3
    shoot(S, CAM, t, -.20, 1.)
CAM = [(0, (.0, -.66, .20), (-.150, 0, .052), 62, 9.), (IN0, (.0, -.70, .21), (-.140, 0, .052), 62, 9.), (IN1, (.08, -.90, .46), (-.01, -.02, .035), 60, 9.), (DR0 + .5, (.05, -.82, .47), (.065, -.02, .035), 62, 9.), (RAIN - .5, (.03, -.74, .42), (.060, -.02, .035), 62, 9.), (RAIN + 2.4, (.0, -.88, .52), (.090, -.03, .02), 60, 9.), (DURATION, (.05, -.82, .54), (.17, -.05, .015), 60, 9.)]
