"""One Line, "He looks at your heart" (Sahih Muslim 2564): a cracked clay cup in the last sun. A piece of its rim breaks away and falls; something shines behind it. We rise over the edge: inside it is all gold."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-heart', lead=.5, wait={4: 2.2}, logo=1325, src=1); DURATION = W.dur
SETTINGS = {'samples': 60, 'max_bounces': 8, 'look': 'AgX - Medium High Contrast', 'exposure': .5}
BREAK = W.b(0) - .35; HC, A, M = .108, 360, 150; G = np.random.default_rng(6)
prof = lambda u: np.interp(u, [0, .02, .08, .25, .5, .75, .92, 1.], [.028, .031, .034, .0425, .0480, .0495, .0500, .0512])
th = np.linspace(-math.pi, math.pi, A + 1); uu = np.linspace(0, 1, M); TH, U = np.meshgrid(th, uu); F0 = -math.pi / 2 + .22  # the broken place looks at us
jag = lambda x, s: .016 * np.sin(23 * x + s) + .010 * np.sin(51 * x + 2 * s) + .007 * np.sin(97 * x + s)
hole = lambda t, u: 1 - .34 * np.clip(1 - np.abs((t - F0) / .50) ** 1.7, 0, 1) - jag(t, 1) * np.clip(1.2 - np.abs((t - F0) / .50) ** 3, 0, 1)  # the height at which the wall ends there
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#40557c', .30); K.box('table', (2., 2., .05), tile(K, 'wood', 'weathered_brown_planks', .6, '#a08672', bump=1.2), .006, loc=(0, .1, -.025)); K.box('wall', (6, .05, 4), tile(K, 'wall', 'worn_plaster_wall', 1.8, '#56606e', rough=.95), 0, loc=(0, 1.25, 1.4))
    window(K, (0, 0, .07), (.62, -.40, .55), (.34, .42), (2, 2), 9., '#ffb870', .010, 2.2, .022); K.area((-.7, .6, .7), (0, 0, .05), .5, 2.6, '#7d9ad0')
    def clay(n, l, p):
        c = n.new('ShaderNodeTexCoord'); a = n.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 26; a.inputs['Detail'].default_value = 9; l.new(c.outputs['Object'], a.inputs[0]); r = n.new('ShaderNodeValToRGB'); l.new(a.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = .30, lin('#4c3426'); e[1].position, e[1].color = .72, lin('#a47d5e'); e.new(.5).color = lin('#7d5a42')
        v = n.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 21; w = n.new('ShaderNodeVectorMath'); w.operation = 'MULTIPLY_ADD'; l.new(a.outputs['Color'], w.inputs[0]); w.inputs[1].default_value = (.03,) * 3; l.new(c.outputs['Object'], w.inputs[2]); l.new(w.outputs[0], v.inputs[0]); k = n.new('ShaderNodeMapRange'); k.inputs[1].default_value = 0; k.inputs[2].default_value = .035; l.new(v.outputs[0], k.inputs[0]); m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; l.new(k.outputs[0], m.inputs[0]); m.inputs[6].default_value = lin('#130b07'); l.new(r.outputs[0], m.inputs[7]); l.new(m.outputs[2], p.inputs['Base Color'])
        q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; l.new(k.outputs[0], q.inputs[0]); q.inputs[1].default_value = 1.; l.new(a.outputs[0], q.inputs[2]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = .0016; l.new(q.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    cl, gd = K.mat('clay', '#7d5a42', .92, tex=clay), K.mat('gold', '#eeb63a', .24, 1., bump=(55, .55, .0022)); S['c'] = K.empty('cup'); wob = 1 + .012 * np.sin(3 * TH + 1) + .010 * np.sin(5 * TH + 9 * U); T_ = .0052
    def part(mask, name, par):
        """the piece of the cup for which mask(angle, height) holds: outside clay, inside gold, torn clay between"""
        lo, hi = mask; u = lo + (hi - lo) * U; r = prof(u) * wob; z = .004 + HC * u; ok = (hi - lo)[0] > .004; O = np.stack([r * np.cos(TH), r * np.sin(TH), z], -1); ri = np.maximum(.0, r - T_); I = np.stack([ri * np.cos(TH), ri * np.sin(TH), np.maximum(z, .0095)], -1); n = A + 1
        q = lambda i, j: i * n + j; cols = [j for j in range(A) if ok[j] and ok[j + 1]]; fo = [(q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j)) for i in range(M - 1) for j in cols]; K.mesh(name, O.reshape(-1, 3), fo, cl, par=par); K.mesh(name + 'i', I.reshape(-1, 3), [f[::-1] for f in fo], gd, par=par)
        E = []; fe = []
        for i in ((0, M - 1) if name == 'shard' else (M - 1,)): b = len(E); mid = (O[i] + I[i]) / 2 + (0, 0, .0012 * (1 if i else -1)); E += list(O[i]) + list(mid) + list(I[i]); fe += [(b + k * n + j, b + k * n + j + 1, b + k * n + n + j + 1, b + k * n + n + j) for j in cols for k in (0, 1)]
        K.mesh(name + 'e', E, fe, cl, par=par)
    zt = 1 - .006 * np.sin(3 * TH) - .012 * np.exp(-((TH - 1.9) / .16) ** 2) - .010 * np.exp(-((TH + 2.7) / .10) ** 2); ed = np.minimum(hole(TH, U), zt); part((0 * TH, ed), 'cup', S['c']); K.lathe('floor', [(0, .0098), (.034, .0098)], gd, 90, par=S['c']); K.lathe('base', [(0, 0), (.026, 0), (.0285, .004)], cl, 90, par=S['c'])
    e = S['sh'] = K.empty('sh'); part((ed + .003, zt), 'shard', e); j = np.argmin(abs(th - F0)); c0 = prof(.86) - T_ / 2; S['p0'] = np.array((c0 * math.cos(F0), c0 * math.sin(F0), .004 + HC * .86))
    for o in e.children: o.data.transform(mathutils.Matrix.Translation(tuple(-S['p0'])))
    m = K.mat('crumb', '#8a644a', .95); ch = K.lathe('crumb', [(0, -1), (.9, -.4), (.6, .5), (0, 1)], m, 5); ch.hide_render = True; S['cr'] = [K.add('crumb', ch.data) for _ in range(60)]; S['cv'] = [(G.normal(0, .012), G.uniform(-.10, .0), G.normal(0, .06), G.uniform(-.1, .3), G.uniform(.0004, .0018), G.uniform(0, .5) ** 2) for _ in range(60)]
    S['glow'] = K.point((.0, .0, .055), 0., '#ffe9b8', .02); S['motes'] = motes(K, ((-.12, -.12, .05), (.14, .12, .32)), 40, .00035); S['cam'] = K.cam(70, 4.); return S
CAM = [(0, (-.05, -.42, .075), (.0, 0, .058), 62, 3.6), (BREAK, (-.03, -.40, .080), (.0, 0, .058), 62, 3.6), (W.a(2), (.0, -.40, .105), (.0, 0, .056), 62, 4.), (W.a(3) + 1., (.03, -.36, .20), (.0, 0, .058), 62, 4.5), (W.a(4) + .3, (.03, -.27, .275), (.0, .0, .060), 60, 5.), (W.b(4) + 1.6, (.02, -.150, .300), (.0, .003, .045), 56, 6.3), (DURATION, (.015, -.145, .305), (.0, .003, .045), 56, 6.3)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; u = max(0, t - BREAK); g = 5.; p = S['p0']; T = math.sqrt(2 * (p[2] - .030) / g); e = S['sh']; b = max(0, u - T); k = min(1, u / T); f = np.array((math.cos(F0), math.sin(F0), 0)); ax = np.cross((0, 0, 1.), f)
    r = 1 - math.exp(-b / .16); z = p[2] - .5 * g * min(u, T) ** 2 if u < T else mix(.030, .0068, min(1, r * 1.05)) + .010 * abs(math.sin(13 * b)) * math.exp(-7 * b); a = .55 * k * k + (math.pi / 2 - .55 - .12) * r; e.location = tuple(p + f * (.014 * k + .008 * r) + np.array((0, 0, z - p[2]))); e.rotation_mode = 'AXIS_ANGLE'; e.rotation_axis_angle = (a, *ax)
    e.location.x += -.0 if u else 0; w = .5 * math.exp(-u / .15) * math.sin(50 * u) * .004 if u > 0 else 0; S['c'].rotation_euler = (w, w * .5, 0)
    for n_, (o, (dx, vf, vx, vz, s, d)) in enumerate(zip(S['cr'], S['cv'])):
        if n_ < 14: s = .0009 + .0007 * (n_ % 3); vx = vx * .4; u = t - .22 - .05 * n_  # the first grains fall at once
        else: u = max(0, t - BREAK)
        v = u - d * .4; z0 = p[2] - .012; tl = (vz * .5 + math.sqrt(vz * vz * .25 + 2 * g * z0)) / g; q = min(max(0, v), tl); o.hide_render = bool(u <= 0 or v < 0); o.location = (p[0] + dx + vx * q, p[1] - .004 + vf * q, max(.0008, z0 + vz * .5 * q - .5 * g * q * q)); o.scale = (s, s * .7, s * .6); o.rotation_euler = (9 * q + dx * 99, 5 * q, 0)
    k = ease(W.a(3), W.a(4) + 1.2, t); S['glow'].data.energy = .012 * k; S['motes'](t); foc = mix(np.array((0, -.048, .07)), np.array((0, .02, .04)), ease(W.a(3) + .5, W.a(4) + .5, t)); shoot(S, CAM, t, mix(-.245, -.235, k), focus=foc, sway=.6)
