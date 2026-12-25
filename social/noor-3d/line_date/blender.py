"""One Line, "Half a date can save you" (Sahih al-Bukhari 1417): fire eats a sheet of paper from its far corner. Half a date lies on it. The fire goes round it, and dies there."""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things import *
W = when.film(H, 'line-date', lead=.8, wait={0: .3, 2: 1.2}, top=[0, 1], logo=1300, src=0); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 7, 'look': 'AgX - Medium High Contrast', 'exposure': .7}
PW, PH = .34, .46; C0 = np.array((.23, .27)); CLOSE = W.b(2) - .1; NX, NY = 300, 400  # the fire has gone all the way round when "half a date" has been said
X, Y = np.meshgrid(np.linspace(-PW / 2, PW / 2, NX), np.linspace(-PH / 2, PH / 2, NY)); RAD = np.hypot(X - C0[0], Y - C0[1]); n1 = noise(X * 14 + 5, Y * 14 + 9, 3, 5) - .5; n2 = noise(X * 60 + 5, Y * 60 + 9, 5, 4) - .5
T_ = np.interp(RAD + .10 * n1 + .012 * n2, [.10, .17, .27, .36, .455, .57, .70], [-1.2, 0, W.a(1) + .2, W.word(1, 'said') + .4, W.a(2) + .2, CLOSE, CLOSE + .9])  # when the fire reaches each point of the sheet: it comes, it is there, it goes round
def egg(x, y): return np.hypot(x / 1.45, y / 1.)  # the island is a little longer than wide, as the date is
th0 = .42; c0, s0 = math.cos(th0), math.sin(th0); RHO = egg(X * c0 + Y * s0, -X * s0 + Y * c0) + .010 * (noise(X * 30 + 3, Y * 30 + 1, 8, 4) - .5) * 2; CAP = (RHO - .0335) / .0075
G = np.random.default_rng(3); NF = 96; RAY = np.sort(G.uniform(math.radians(178), math.radians(272), NF)); RSD = G.uniform(0, 90, NF); RSZ = G.uniform(.35, 1.2, NF)
def front(phi, t):
    """where the fire stands on a line drawn from the burning corner"""
    r = np.linspace(.02, .66, 260); x, y = C0[0] + r * math.cos(phi), C0[1] + r * math.sin(phi); i = np.clip(((x + PW / 2) / PW * (NX - 1)).round().astype(int), 0, NX - 1); j = np.clip(((y + PH / 2) / PH * (NY - 1)).round().astype(int), 0, NY - 1); inside = (abs(x) < PW / 2) & (abs(y) < PH / 2); a = t - T_[j, i]; k = np.where(inside & (a > -.05))[0]
    if not len(k): return None
    k = k[-1]; return (x[k], y[k], inside[min(k + 1, 259)] and CAP[j[k], i[k]] > .1)
def paper_mat(K):
    def f(n, l, p):
        a = n.new('ShaderNodeAttribute'); a.attribute_name = 'd'; h = n.new('ShaderNodeAttribute'); h.attribute_name = 'heat'; c = n.new('ShaderNodeTexCoord'); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 160; q.inputs['Detail'].default_value = 6; l.new(c.outputs['Object'], q.inputs[0])
        def m(op, x, y, cl=False): z = n.new('ShaderNodeMath'); z.operation = op; z.use_clamp = cl; [l.new(v, z.inputs[i]) if hasattr(v, 'links') else setattr(z.inputs[i], 'default_value', v) for i, v in enumerate((x, y))]; return z.outputs[0]
        d = m('ADD', a.outputs['Fac'], m('MULTIPLY', m('SUBTRACT', q.outputs[0], .5), .55)); u = m('DIVIDE', m('ADD', d, 2.), 4.)  # -2..2 to 0..1
        def ramp(P): r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = P[0][0], lin(P[0][1]); e[1].position, e[1].color = P[-1][0], lin(P[-1][1]); [setattr(e.new(x), 'color', lin(k)) for x, k in P[1:-1]]; l.new(u, r.inputs[0]); return r.outputs[0]
        fi = n.new('ShaderNodeTexNoise'); fi.inputs['Scale'].default_value = 30; fi.inputs['Detail'].default_value = 8; l.new(c.outputs['Object'], fi.inputs[0]); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = .25; l.new(ramp([(0, '#e9dcc0'), (.18, '#e2cfa6'), (.34, '#b98a4c'), (.44, '#5a3015'), (.495, '#120906'), (1, '#0b0908')]), mx.inputs[6]); l.new(fi.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], p.inputs['Base Color'])
        l.new(ramp([(.488, '#000000'), (.500, '#ff5a10'), (.514, '#ffb347'), (.530, '#ff5a12'), (.560, '#7a1404'), (.60, '#000000')]), p.inputs['Emission Color']); fl = n.new('ShaderNodeTexNoise'); fl.name = 'FLICK'; fl.noise_dimensions = '4D'; fl.inputs['Scale'].default_value = 55; l.new(c.outputs['Object'], fl.inputs[0]); l.new(m('MULTIPLY', m('MULTIPLY', h.outputs['Fac'], 26.), m('POWER', fl.outputs[0], 1.6)), p.inputs['Emission Strength'])
        ash = n.new('ShaderNodeTexNoise'); ash.inputs['Scale'].default_value = 38; ash.inputs['Detail'].default_value = 7; l.new(c.outputs['Object'], ash.inputs[0]); keep = m('GREATER_THAN', ash.outputs[0], m('ADD', .535, m('MULTIPLY', d, .012))); l.new(m('MAXIMUM', m('LESS_THAN', d, .42), keep), p.inputs['Alpha'])
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .35; b.inputs['Distance'].default_value = .0008; l.new(fi.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    return K.mat('paper', '#ffffff', .85, tex=f, Subsurface_Weight=0.)
def date_half(K, loc, rot, seed=1, pit=False):
    """half a date, cut along its length: folded dark skin outside, honey coloured flesh with the bed of its stone inside"""
    a, b, dp = .0262, .0108, .0106; N, M = 200, 60; th = np.linspace(0, 2 * math.pi, N, endpoint=False); rim = lambda t: 1 + .020 * np.sin(3 * t + seed) + .012 * np.sin(5 * t + 2 * seed)
    # outside: from the rim down to the back
    ph = np.linspace(0, math.pi / 2, M); V = []; g = np.random.default_rng(seed); A = np.array([1, 1.7, 2.6]); 
    for f in ph:
        c, s = math.cos(f), math.sin(f); x, y = a * c ** .85 * np.cos(th) * rim(th), b * c ** .85 * np.sin(th) * rim(th); w = np.arctan2(y / b, -s); fold = .0; env = np.clip(1 - (x / a) ** 4, 0, 1)
        fold = .00075 * env * (np.abs(np.sin(5.5 * w + 1.4 * np.sin(x * 160 + seed) + seed)) ** .6 - .6) + .0004 * env * np.sin(13 * w + 2 * np.sin(x * 240)); q = 1 + fold / b * (1.2 if f > .12 else f / .1); V.append(np.stack([x * q, y * q, -dp * s ** .9 * q], -1))
    V = np.concatenate(V); F = [(i * N + j, i * N + (j + 1) % N, i * N + N + (j + 1) % N, i * N + N + j) for i in range(M - 1) for j in range(N)]
    skin = K.mat(f'skin{seed}', '#3a1208', .30, bump=(420, .35, .0006), Subsurface_Weight=.35, Subsurface_Radius=(.006, .002, .0008), Subsurface_Scale=.6, Coat_Weight=.35, Coat_Roughness=.22); e = K.empty('date', loc); e.rotation_euler = rot; K.mesh('skin', V, F, skin, par=e)
    # inside: the cut face
    M2 = 46; r = np.linspace(0, 1, M2); X2 = a * r[:, None] * np.cos(th) * rim(th); Y2 = b * r[:, None] * np.sin(th) * rim(th); q = np.hypot(X2 / .0150, Y2 / .0046); bed = np.clip(1 - q ** 2, 0, 1) ** .55; z = -.0042 * bed + .0007 * np.exp(-((q - 1.12) / .16) ** 2) + .0005 * np.sin(9 * np.arctan2(Y2, X2) + 60 * X2) * r[:, None] * (1 - bed) + .0007 * (noise(X2 * 900 + 40, Y2 * 900 + 40, 4, 4) - .5) - .0010 * np.clip((r[:, None] - .90) / .1, 0, 1) ** 2
    V2 = np.stack([X2, Y2, z], -1).reshape(-1, 3); F2 = [(i * N + j, i * N + N + j, i * N + N + (j + 1) % N, i * N + (j + 1) % N) for i in range(M2 - 1) for j in range(N)]
    def tx(n, l, p):
        a_ = n.new('ShaderNodeAttribute'); a_.attribute_name = 'in'; x = n.new('ShaderNodeValToRGB'); l.new(a_.outputs['Fac'], x.inputs[0]); e_ = x.color_ramp.elements; e_[0].color = lin('#c98a45'); e_[1].color = lin('#4a1a0a')
        for h_, k_ in ((.28, '#e0b272'), (.40, '#efd3a0'), (.50, '#c47a34'), (.75, '#a4521c'), (.92, '#7c3312')): e_.new(h_).color = lin(k_)
        c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (160, 900, 300); l.new(c.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], t.inputs[0]); t.inputs['Scale'].default_value = 1.; m = n.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'OVERLAY'; m.inputs[0].default_value = .45; l.new(x.outputs[0], m.inputs[6]); l.new(t.outputs[0], m.inputs[7]); l.new(m.outputs[2], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = .0007; l.new(t.outputs[0], b.inputs['Height']); l.new(b.outputs[0], p.inputs['Normal'])
    fl = K.mat(f'flesh{seed}', '#b06a2c', .38, tex=tx, Subsurface_Weight=.5, Subsurface_Radius=(.006, .0025, .0008), Subsurface_Scale=.8, Coat_Weight=.25); o = K.mesh('flesh', V2, F2, fl, par=e); at = o.data.attributes.new('in', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.where(q < 1, .30 * q, np.clip(.36 + (r[:, None] - (np.hypot(.0150 * np.cos(th), .0046 * np.sin(th)) / np.hypot(a * np.cos(th), b * np.sin(th)))[None]) * 1.0, .34, 1)).astype(np.float32).reshape(-1))
    if pit: u = np.linspace(0, math.pi, 26); K.lathe('pit', [(.0040 * math.sin(x) ** .8, -.0125 * math.cos(x)) for x in u], K.mat('pit', '#8a5a34', .55, bump=(300, .5, .0006)), 40, loc=(0, 0, .0002), rot=(0, math.pi / 2, 0), par=e)
    return e
def whole(K, at, r, seed):
    u, w = np.meshgrid(np.linspace(0, math.pi, 40), np.linspace(0, 2 * math.pi, 48, endpoint=False), indexing='ij'); x = -.0225 * np.cos(u); q = .0112 * np.sin(u) ** .8 * (1 + .07 * (np.abs(np.sin(4 * w + 1.2 * np.sin(x * 170 + seed))) ** .6 - .6)); V = np.stack([x, q * np.cos(w), q * np.sin(w) * .95], -1).reshape(-1, 3); return K.mesh('date', V, [(i * 48 + j, i * 48 + (j + 1) % 48, i * 48 + 48 + (j + 1) % 48, i * 48 + 48 + j) for i in range(39) for j in range(48)], K.D.materials['skin1'], loc=at, rot=(0, .1, r))
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); K.world('#33425e', .22); K.box('table', (2.4, 2.4, .05), tile(K, 'wood', 'dark_wood', .7, '#8a7464', bump=.8), .006, loc=(0, .3, -.025)); K.area((-.9, .9, 1.0), (0, 0, 0), .8, 13., '#8fb0e6', 1.2); K.area((-.42, -.16, .26), (0, 0, .01), .10, .62, '#ffb066')  # a lamp to the left, just outside the picture
    S['base'] = .0012 + .0030 * noise(X * 9 + 3, Y * 9 + 7, 2, 3) + .010 * np.clip((np.maximum(abs(X) / (PW / 2), abs(Y) / (PH / 2)) - .7) / .3, 0, 1) ** 2 * (.4 + noise(X * 5, Y * 5, 9, 2)); S['base'] -= .0030 * np.exp(-(RHO / .03) ** 2); S['p'] = K.grid('paper', X, Y, S['base'], paper_mat(K)); [S['p'].data.attributes.new(k, 'FLOAT', 'POINT') for k in ('d', 'heat')]
    date_half(K, (0, 0, .0118), (math.radians(24), math.radians(-5), th0), 1); clay = K.mat('clay', '#8a4a2c', .8, bump=(160, .4, .001)); D0 = (-.115, .345, 0); K.lathe('dish', [(0, .004), (.045, .004), (.062, .012), (.072, .026), (.0755, .026), (.066, .009), (.048, 0), (0, 0)], clay, 96, loc=D0)
    for q, (x, y, z, r) in enumerate(((-.030, -.012, .018, .3), (.004, -.026, .017, -.2), (.030, .004, .018, .9), (-.010, .020, .018, 1.3), (.002, -.002, .036, .5), (-.024, .008, .034, -.7))): whole(K, (D0[0] + x, D0[1] + y, z), r, q + 3)
    S['fl'] = []; m = flame_mat(K, 'fire'); m.node_tree.nodes['Emission'].inputs[1].default_value = 1.15; e_ = m.node_tree.nodes['Emission'].inputs[0].links[0].from_node.color_ramp.elements
    for q, c in zip(e_, ((.10, .10, .5, 1), (.5, .12, .03, 1), (1., .30, .04, 1), (1., .52, .12, 1), (1., .22, .02, 1), (.9, .08, .01, 1))): q.color = c  # paper burns redder than a wick
    for i in range(NF): me = K.D.meshes.new('fl'); o = K.add('fl', me, m); o.visible_shadow = o.visible_diffuse = False; S['fl'].append(o)
    S['L'] = [K.point((0, 0, .02), 0, '#ff8a3a', .012) for _ in range(6)]; S['smoke'] = [Smoke(K, (.040, .032, .004), CLOSE + .8, CLOSE + 4.4, .05), Smoke(K, (-.046, -.012, .004), CLOSE + .5, CLOSE + 3.2, .05)]; S['motes'] = motes(K, ((-.17, -.15, .02), (.2, .3, .34)), 26, .0005, '#ff7a20', 9., 8); S['cam'] = K.cam(70, 2.8); return S
def flame(o, at, h, w, t, k):
    N, A = 18, 14; u = np.linspace(0, 1, N); pr = np.interp(u, [0, .08, .22, .4, .6, .8, .93, 1], [.75, .95, 1., .84, .60, .33, .13, 0]) * w; th = np.linspace(0, 2 * math.pi, A, endpoint=False); bx = h * (.11 * np.sin(5 * u - 9 * t + k) * u ** 1.3 + .16 * nz(t * .6, k) * u ** 1.6); by = h * .08 * np.sin(4 * u - 8 * t + 2 * k) * u ** 1.4
    V = np.stack([bx[:, None] + pr[:, None] * np.cos(th) * 1.5, by[:, None] + pr[:, None] * np.sin(th) * .7, np.repeat((u * h)[:, None], A, 1)], -1).reshape(-1, 3); me = o.data; F = [(i * A + j, i * A + (j + 1) % A, i * A + A + (j + 1) % A, i * A + A + j) for i in range(N - 1) for j in range(A)]
    if len(me.vertices) != len(V): me.clear_geometry(); me.from_pydata([tuple(map(float, v)) for v in V], [], F); me.shade_smooth()
    setv(me, V); o.location = at; o.rotation_euler = (0, 0, k)
CAM = [(0, (-.03, -.235, .105), (-.004, .012, .034), 62, 2.8), (W.a(1) + .5, (-.03, -.24, .125), (.002, .006, .026), 62, 3.2), (W.a(2), (-.015, -.215, .185), (.002, .0, .010), 62, 4.5), (CLOSE + 1., (0, -.185, .215), (0, -.002, .008), 62, 5.), (DURATION, (.010, -.170, .205), (0, -.002, .008), 62, 5.)]
def frame(bpy, ctx, S, i, t):
    K = S['K']; a = t - T_; d = np.clip(np.minimum(a, CAP), -2, 6); over = np.clip(a - np.maximum(CAP, 0), 0, 9) * (CAP < 1.2); heat = np.exp(-over / 1.1) * math.exp(-max(0, t - CLOSE - .4) / .9); me = S['p'].data; me.attributes['d'].data.foreach_set('value', d.astype(np.float32).reshape(-1)); me.attributes['heat'].data.foreach_set('value', heat.astype(np.float32).reshape(-1))
    cur = np.clip((d + 1.1) / 1.5, 0, 1) ** 2 * .008 * np.clip((RHO - .024) / .02, 0, 1) - .006 * np.clip((d - .4) / 2, 0, 1); z = np.maximum(S['base'] + cur, .0006); setv(me, np.stack([X, Y, z], -1)); S['p'].active_material.node_tree.nodes['FLICK'].inputs['W'].default_value = t * 2.2
    die = 1 - ease(CLOSE - .5, CLOSE + 1.2, t); LP = []
    for k, o in enumerate(S['fl']):
        f = front(RAY[k], t); lv = max(0., .55 + .5 * nz(t * .55, RSD[k])) * RSZ[k] * die; o.hide_render = bool(f is None or lv < .12 or not f[2])
        if f is not None and f[2]: LP.append((f[0], f[1], lv))
        if not o.hide_render: flame(o, (f[0], f[1], .003), .040 * lv, .0036 * (.5 + .5 * lv), t, RSD[k])
    for k, L in enumerate(S['L']):
        q = LP[k * len(LP) // 6] if len(LP) > 5 else None; L.data.energy = 0 if q is None else .30 * (1 + .25 * nz(t, k)) * die
        if q is not None: L.location = (q[0], q[1], .022)
    for s in S['smoke']: s.draw(t)
    S['motes'](t * 6); K.D.materials['mote'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9 * die; shoot(S, CAM, t, mix(.10, -.12, ease(W.a(1) + 2.5, W.a(2) + .4, t)), focus=(0, -.004, .012))
