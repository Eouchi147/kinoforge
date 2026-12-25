"""One Line, "The best of you" (Sahih al-Bukhari 5027): a floor cushion and a low wooden stand with the Qur'an open on it, in an empty hall. The sun of one day crosses the rugs, then of the next; the cushion gets a deeper hollow; and after each night more stands are there, facing the first: one, a ring, four rings, a hall full. The one seat in front is worn hollow. (The pages are al-Fatiha and the first five verses of al-Baqarah, in the Uthmani text.)"""
import os, sys, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'line')); from things_c import *
W = when.film(H, 'line-best', lead=.6, gap=.45, wait={2: .5, 3: 1.6, 4: .9}, top=True, up=250, srcy=196, logo=300, src=1); DURATION = W.dur
SETTINGS = {'samples': 56, 'max_bounces': 5, 'look': 'AgX - Medium High Contrast', 'exposure': .8}
T0, T1 = W.word(2, 'sat') - .3, W.a(4) + .9; NIGHTS = 7  # the days run between these seconds
def day(t):
    """days gone by: .5 is noon, whole numbers are midnight. Slow, then a day in a second, then slow again"""
    u = min(1, max(0, (t - T0) / (T1 - T0))); s = u * u * (3 - 2 * u); return .40 + .020 * min(t, T0) + s * (NIGHTS - .04) + .005 * max(0, t - T1)
B = math.radians(43); AX = .105
def half(u, h): return u * math.cos(B) - h * math.sin(B), AX + u * math.sin(B) + h * math.cos(B)
def pages(K, s):
    """one half of an open book on one board of the stand (s = 1: the right hand page)"""
    n, m = 26, 14; q = np.linspace(0, 1, n); h = .0125 + .0135 * (1 - np.exp(-q * 9)) - .0035 * q ** 3; u = .0118 + q * .146; V, F, UV = [], [], []
    for j in range(m):
        for i in range(n): x, z = half(u[i], h[i] + .0006 * math.sin(3 * j / m + 2 * q[i])); V.append((s * x, (j / (m - 1) - .5) * .215, z)); UV.append((q[i] if s > 0 else 1 - q[i], j / (m - 1)))
    F = [(j * n + i, j * n + i + 1, j * n + n + i + 1, j * n + n + i)[::s] for j in range(m - 1) for i in range(n - 1)]; o = K.mesh('page', V, F, K.D.materials['pr' if s > 0 else 'pl']); l = o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv', np.array([UV[v.vertex_index] for v in o.data.loops], np.float32).reshape(-1)); b = []; f = []  # the block of leaves under the page
    for j in (0, m - 1): b += [V[j * n + i] for i in range(n)] + [(s * half(u[i], .0085)[0], V[j * n][1], half(u[i], .0085)[1]) for i in range(n)]
    for e in (0, 2 * n): f += [(e + i, e + i + 1, e + n + i + 1, e + n + i) for i in range(n - 1)]
    f += [(n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1)]; k = K.mesh('leaves', b, f, K.D.materials['leaves'], smooth=False); return o, k
def shelf(K, bd, s, name):
    """one board of the stand: an arch cut into its foot, a rounded head"""
    a = np.linspace(0, math.pi, 26); w = .118; top = [(w * math.cos(q) , .196 + .020 * math.sin(q) ** .7) for q in a]; arch = [(.062 * math.cos(q), -.150 + .062 * math.sin(q) * (1 + .25 * math.sin(q) ** 6)) for q in a]; L = [(w, -.150)] + top + [(-w, -.150)] + arch[::-1]; o = K.flat(name, [L], .013, .0016, bd); M = mathutils.Matrix(((0, s * math.cos(B), -s * math.sin(B), 0), (1, 0, 0, 0), (0, math.sin(B), math.cos(B), AX), (0, 0, 0, 1))); o.matrix_world = M; return o
def cushion(D, a=.31, b=.29, h=.115, n=96, m=60):
    """a round, stuffed seat; D: how deep the years have pressed it"""
    p = np.linspace(-math.pi / 2, math.pi / 2, m)[:, None]; q = np.linspace(0, 2 * math.pi, n, endpoint=False)[None]; c = np.sign(np.cos(p)) * np.abs(np.cos(p)) ** .42; z = np.sign(np.sin(p)) * np.abs(np.sin(p)) ** .75; X = a * c * np.cos(q) * (1 + .05 * D / .06); Y = b * c * np.sin(q) * (1 + .05 * D / .06); Z = h / 2 + z * h / 2 * np.ones_like(q); r = np.hypot(X / a, Y / b); up = np.clip(z, 0, 1); Z = Z - up * D * np.exp(-((X + .012) ** 2 + (Y - .01) ** 2) / .034) + up * .16 * D * np.exp(-((r - .80) / .13) ** 2); fold = np.sin(q * 11 + 2 * np.sin(q * 3)) * np.clip((r - .35) * 2.2, 0, 1) * np.clip(1.25 - r, 0, 1); Z = Z + up * fold * (.0012 + .055 * D); return np.stack([X, Y, np.maximum(Z - .20 * h, .0)], -1).reshape(-1, 3)
def build(bpy, ctx):
    K = Kit(bpy); S = dict(K=K); g = np.random.default_rng(12); K.world('#a9bbdc', .34)
    def pic(p, rough, rep=None, wear=None):
        def f(n, l, b):
            i = n.new('ShaderNodeTexImage'); i.image = K.D.images.load(os.path.join(H, p), check_existing=True); c = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); l.new(c.outputs['Object' if rep else 'UV'], m.inputs[0]); l.new(m.outputs[0], i.inputs[0])
            if rep: m.inputs['Scale'].default_value = (1 / rep[0], 1 / rep[1], 1); w, _ = mask_nodes(n, l, 1.6, 7, .62); l.new(blend(n, l, ramp(n, l, w, [(.45, 0.), (.75, .42)]), i.outputs[0], '#a5796a'), b.inputs['Base Color'])
            else: l.new(i.outputs[0], b.inputs['Base Color'])
        return f
    for k in ('pr', 'pl'): K.mat(k, '#ffffff', .75, tex=pic(k + '.jpg', .75))
    K.mat('leaves', '#d9c69c', .9, bump=(900, .5, .0006)); wood = K.mat('stand', '#5a321a', .42, tex=lambda n, l, p: l.new(ramp(n, l, mask_nodes(n, l, 30, 7, .6, stretch=(1, .10, 1))[0], [(.3, '#33190c'), (.5, '#6b3a1c'), (.72, '#a0642f')]), p.inputs['Base Color']), bump=(90, .3, .0006), Coat_Weight=.25, Coat_Roughness=.3)
    rug = K.mat('rug', '#7c1f1c', .95, tex=pic('rug.jpg', .95, (.42, .80)), bump=(420, .6, .003), Sheen_Weight=.35); K.box('floor', (9, 14, .02), rug, 0, loc=(0, 3.2, -.010))
    # the walls: green blue plaster, and on the left four tall windows with a wooden lattice
    wl = tile(K, 'wall', 'plastered_wall_04', 1.6, '#3f8f92', rough=.85, bump=1.3); lat = K.mat('lattice', '#2c190e', .6); x = -3.0; Z0, Z1, TOP = .55, 2.75, 8.; ys = [-1.95, .15, 2.25, 4.35, 6.45]; w = 1.2; K.box('w', (.3, 14, Z0), wl, 0, loc=(x - .15, 3.2, Z0 / 2)); K.box('w', (.3, 14, TOP - Z1), wl, 0, loc=(x - .15, 3.2, (Z1 + TOP) / 2)); e = [-3.8] + [v for y in ys for v in (y - w / 2, y + w / 2)] + [10.2]
    for a, b in zip(e[::2], e[1::2]): K.box('w', (.3, b - a, Z1 - Z0), wl, 0, loc=(x - .15, (a + b) / 2, (Z0 + Z1) / 2))
    for y in ys:
        for i in range(1, 6): K.box('l', (.03, .030, Z1 - Z0), lat, 0, loc=(x - .12, y - w / 2 + w * i / 6, (Z0 + Z1) / 2))
        for i in range(1, 13): K.box('l', (.03, w, .030), lat, 0, loc=(x - .12, y, Z0 + (Z1 - Z0) * i / 13))
    K.box('w', (.3, 14, TOP), wl, 0, loc=(3.35, 3.2, TOP / 2)); y = 6.6
    for i in range(-2, 3):  # the far wall: a row of pointed niches
        c = i * 1.30; a = np.linspace(0, 1, 18); arch = [(c + .46 * (1 - v ** 1.7), 1.25 + .72 * v ** .72) for v in a]; arch = [(c + .46, 0.)] + arch + [(2 * c - p, q) for p, q in arch[-2::-1]] + [(c - .46, 0.)]; o = K.flat('niche', [[(c - .65, 0), (c + .65, 0), (c + .65, TOP), (c - .65, TOP)], arch], .22, .004, wl); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, y, 0)
    K.box('back', (9, .1, TOP), tile(K, 'back', 'plastered_wall_04', 1.6, '#c9b48e', rough=.9, bump=1.3), 0, loc=(0, y + .32, TOP / 2)); K.box('dado', (9, .03, .10), K.mat('dado', '#d8c08c', .6), .004, loc=(0, y - .125, .05))
    # one stand, one book, used again and again
    P = [shelf(K, wood, 1, 'shr'), shelf(K, wood, -1, 'shl')]; P += [o for s in (1, -1) for o in pages(K, s)]; cv = [K.mat(f'cov{i}', c, .5, bump=(200, .3, .0004)) for i, c in enumerate(('#6d1a1a', '#1c4a3c', '#1d2f55', '#4a2c18', '#7a5a1c'))]; C = []
    for s in (1, -1): o = K.box('cover', (.158, .226, .0026), cv[0], .0008); q = half(.0118 + .077, .0080); o.location = (s * q[0], 0, q[1]); o.rotation_euler = (0, -s * B, 0); C.append(o)
    bpy.context.view_layer.update(); parts = [(o, o.matrix_world.copy()) for o in P + C]
    def stand(at, turn, c, seat):
        e = K.empty('stand', at); e.rotation_euler = (0, 0, turn); L = []
        for o, M in parts:
            d = o.data
            if o.name.startswith('cover'):
                k = f'cv{c}'; d = K.D.meshes.get(k)
                if d is None: d = o.data.copy(); d.name = k; d.materials.clear(); d.materials.append(cv[c])
            q = K.add('p', d, par=e); q.matrix_local = M; L.append(q)
        if seat is not None: L.append(K.add('mat', seat, par=e, loc=(0, -.40, 0)))
        return L
    S['first'] = stand((0, .44, 0), 0., 0, None)
    for o, _ in parts: o.hide_render = True
    f = lambda c1, c2: K.mat('cl' + c1, c1, .9, tex=lambda n, l, p: l.new(ramp(n, l, mask_nodes(n, l, 7, 7, .6)[0], [(.35, c1), (.72, c2)]), p.inputs['Base Color']), bump=(260, .6, .0016), Sheen_Weight=.4); ms = []
    fc = [(j * 96 + i, j * 96 + (i + 1) % 96, j * 96 + 96 + (i + 1) % 96, j * 96 + 96 + i) for j in range(59) for i in range(96)]
    for c in (('#2f4a78', '#6f86ad'), ('#c9b48a', '#efe2c2'), ('#275c50', '#6fa08e'), ('#b98a2c', '#e6c478'), ('#7d3a2c', '#b8715a')): o = K.mesh('m', cushion(.024, .23, .21, .060), fc, f(*c)); o.hide_render = True; ms.append(o.data)
    S['wear'] = []
    def weave(n, l, p):
        c = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Object'], x.inputs[0]); w = n.new('ShaderNodeValToRGB'); w.color_ramp.interpolation = 'CONSTANT'; e = w.color_ramp.elements; l.new(math_(n, l, 'FRACT', math_(n, l, 'MULTIPLY', x.outputs[0], 9.)), w.inputs[0]); e[0].position, e[0].color = 0, lin('#1f3a6b'); e[1].position, e[1].color = .50, lin('#e8dcc0')
        for q, c_ in ((.58, '#1f3a6b'), (.66, '#b4452f'), (.80, '#1f3a6b'), (.88, '#e8dcc0'), (.94, '#1f3a6b')): e.new(q).color = lin(c_)
        a, _ = mask_nodes(n, l, 9, 8, .65); r = math_(n, l, 'SQRT', math_(n, l, 'ADD', math_(n, l, 'MULTIPLY', x.outputs[0], x.outputs[0]), math_(n, l, 'MULTIPLY', x.outputs[1], x.outputs[1]))); v = n.new('ShaderNodeValue'); S['wear'].append(v); k = math_(n, l, 'MULTIPLY', ramp(n, l, math_(n, l, 'ADD', r, math_(n, l, 'MULTIPLY', a, .16)), [(.12, 1.), (.31, 0.)]), v.outputs[0]); l.new(blend(n, l, k, w.outputs[0], '#cdb692'), p.inputs['Base Color'])
    S['seat'] = K.mesh('seat', cushion(.004), fc, K.mat('weave', '#24406f', .92, tex=weave, bump=(330, .7, .0018), Sheen_Weight=.3)); q = np.linspace(0, 2 * math.pi, 140); S['pipe'] = tube(K, 'piping', np.stack([.312 * np.cos(q), .292 * np.sin(q), .0350 + .001 * np.sin(9 * q)], -1), .0062, K.mat('pipe', '#b4452f', .85, bump=(400, .5, .001)), 12, False); S['new'] = []; O = []
    for r, k, y0 in ((1.30, 3, 0), (1.95, 5, 1), (2.62, 7, 2), (3.32, 8, 3), (4.05, 9, 4), (4.80, 10, 5), (5.55, 11, 6)):
        for j in range(k): a = math.radians((j - (k - 1) / 2) * 32 / (r ** .72) * 1.02) + g.normal(0, .012); O.append((r + g.normal(0, .02), a, y0))
    first = min(O, key=lambda q: abs(q[1]) + (q[2] > 0) * 9)
    for r, a, k in O:
        L = stand((r * math.sin(a), .10 + r * math.cos(a), 0), math.pi - a + g.normal(0, .05), int(g.integers(5)), ms[int(g.integers(5))]); S['new'].append((1 if (r, a, k) == first else int(2 + k * .82 + g.random() * .5), L))
    S['sun'] = K.sun((1, 0, -1), 0, '#ffd9a0', .010); S['sky'] = K.area((-2.6, 2.4, 2.4), (0, 2.4, .2), 5., 0, '#b9d0ff', 1.8); K.area((.4, 1.5, 4.0), (0, 2.4, 0), 4.5, 60., '#ffe9cc'); S['motes'] = motes(K, ((-1.2, -.6, .1), (1., 1.6, 1.3)), 70, .0011); S['cam'] = K.cam(35, 5.6); return S
CAM = [(0, (.13, -.74, .80), (.01, .32, .16), 40, 4.), (W.a(2), (.10, -.96, .92), (0, .34, .14), 38, 4.), (W.a(3) + .4, (.05, -1.30, 1.40), (0, .70, .10), 34, 6.), (W.a(4) - .5, (.0, -1.62, 2.20), (0, 1.30, .05), 29, 9.), (W.a(4) + .5, (.0, -1.56, 2.05), (0, 1.22, .05), 29.5, 9.), (W.b(4) + .5, (-.03, -1.02, 1.12), (0, .72, .08), 33, 5.6), (W.end + .4, (-.04, -.99, 1.08), (0, .70, .08), 33, 5.6), (W.dur, (-.04, -.98, 1.07), (0, .70, .08), 33, 5.6)]; SHIFT = lambda t: mix(.205, .13, ease(5., 8.4, t))
def frame(bpy, ctx, S, i, t):
    K = S['K']; d = day(t); f = d % 1; n = int(d); h = max(0., math.sin((f - .22) / .56 * math.pi)) if .22 < f < .78 else 0.; sp = np.clip((day(t + .04) - day(t - .04)) / .08, 0, 1.6); a = (f - .5) * 2.3; el = math.radians(15 + 14 * h); s = S['sun']; s.rotation_euler = mathutils.Vector((math.cos(a) * math.cos(el), -math.sin(a) * math.cos(el), -math.sin(el))).to_track_quat('-Z', 'Y').to_euler(); s.data.energy = 10.5 * h ** .55 * (1 - .22 * sp); s.data.color = lin('#ffb765')[:3] if h <= 0 else tuple(mix(p, q, min(1, h * 1.1)) for p, q in zip(lin('#ff9d4a'), lin('#ffe0b0')))[:3]; S['sky'].data.energy = 22 + 60 * h
    for k, L in S['new']:
        for o in L: o.hide_render = n < k
    D = .004 + .078 * min(1, d / NIGHTS) ** .8; setv(S['seat'].data, cushion(D)); S['pipe'].scale = (1 + .05 * D / .06, 1 + .05 * D / .06, 1); S['wear'][0].outputs[0].default_value = .85 * min(1, d / NIGHTS); S['motes'](t); y = keys(t, (W.a(2), .30), (W.a(4) + .5, 1.0), (W.b(4) + .5, .25)); shoot(S, CAM, t, SHIFT(t), focus=(0, y, .1))
if __name__ == '__main__': print(DURATION, T0, T1, [round(day(x), 2) for x in np.arange(0, DURATION, 1.)])
