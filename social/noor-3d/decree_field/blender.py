"""A field of barley at the edge of a town of palms (The Night of Decree): at night the wind goes through it in wave after wave under the turning stars; ears close by; the first light; and on a grey day the wind before a storm. Under the words about the angels there is only wind, barley and sky: no light and no shape stands for them."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
import numpy as np
SHOTS = stage.shots('decree', 'field'); SETTINGS = {'samples': 40, 'look': 'AgX - Medium High Contrast', 'exposure': 1., 'max_bounces': 5, 'denoising_prefilter': 'FAST'}; mix, S_ = stage.mix, stage.soft
MOON = dict(sun=(-.70, .55), high=.55, warm=(.55, .70, 1.), power=1.35, sky=(.006, .013, .038), low=(.030, .040, .070), mid=(.014, .022, .048), glow=0.); DAWN = dict(sun=(.35, .94), high=.035, warm=(1., .52, .30), power=2.4, sky=(.050, .10, .25), low=(1., .52, .30), mid=(.36, .28, .36), glow=.9); STORM = dict(sun=(-.60, .70), high=.24, warm=(1., .80, .56), power=2.6, sky=(.075, .095, .13), low=(.44, .42, .40), mid=(.20, .22, .26), glow=.3)
LIGHT = {'waves': (MOON, dict(col=(.040, .056, .10), far=420.), 1.55), 'ears': (dict(MOON, sun=(-.85, .30), power=1.7), dict(col=(.040, .056, .10), far=300.), 1.55), 'dawn': (DAWN, dict(col=(.62, .38, .32), far=420.), 1.35), 'wind': (dict(STORM, sun=(.62, -.70)), dict(col=(.36, .36, .38), far=260.), .95), 'last': (dict(MOON, sun=(.55, .75), high=.35), dict(col=(.040, .056, .10), far=420.), 1.6)}
WIND = {'waves': 1., 'ears': .7, 'dawn': .45, 'wind': 1.75, 'last': 1.}
def ground(x, y): return .55 * math.sin(x / 19. + .6) * math.cos(y / 23.) + .18 * math.sin(x / 7. + y / 9.)
def stalk(g, V, F, U, x, y, h, lean, n=5):
    """one stalk of barley: a thin stem, two leaves, an ear that nods with long hairs"""
    def strip(P, W, v):
        k = len(V); d = np.array([-lean[1], lean[0], 0.]) if v != 2 else np.array([lean[0], lean[1], 0.])
        for p, w in zip(P, W): V.extend([tuple(p - d * w), tuple(p + d * w)]); U.extend([(v, p[2] / h)] * 2)
        F.extend([(k + 2 * i, k + 2 * i + 1, k + 2 * i + 3, k + 2 * i + 2) for i in range(len(P) - 1)])
    L = np.array([lean[0], lean[1], 0.]); b = np.array([x, y, 0.]); q = np.linspace(0, 1, 5); nod = .10 * h
    strip([b + L * nod * k ** 2.5 + [0, 0, h * k] for k in q], .0022 + 0 * q, 0); top = b + L * nod + [0, 0, h]; dr = (L * 1.0 + np.array([0, 0, .55])); dr /= np.linalg.norm(dr); e = .085 * h / .8
    P = [top + dr * e * k + [0, 0, -.018 * k * k] for k in np.linspace(0, 1, 6)]; w = np.array([.002, .0075, .0085, .0075, .0055, .001]); strip(P, w, 1); strip(P, w * .8, 2)
    for k in range(6): s = np.array([-lean[1], lean[0], 0.]) * (.35 * (-1) ** k); p = P[1 + k % 4]; a = p + (dr + s + [0, 0, .25 * g.random()]) * .10; strip([p, a], [.0009, .0002], 3)
    for k in range(2): a = g.uniform(0, 6.28); d = np.array([math.cos(a), math.sin(a), 0]); r = np.linspace(0, 1, 4); z0 = h * g.uniform(.25, .6); strip([b + d * .20 * c + [0, 0, z0 + .10 * c - .20 * c * c] for c in r], .0045 * (1 - r ** 2) + .0004, 4)
def build(bpy, ctx):
    import cast, town as T; from kit3d import Kit; cv = stage.load('cv', 'alive_caravan/set.py'); ns = stage.load('nightset', 'alive_night/blender.py'); al = stage.load('awells', 'alive_wells/blender.py'); K = Kit(bpy); g = np.random.default_rng(5); bpy.context.scene.cycles.transparent_max_bounces = 24
    X, Y = np.meshgrid(np.concatenate([-np.geomspace(30, 900, 40)[::-1], np.linspace(-29, 29, 120), np.geomspace(30, 900, 40)]), np.concatenate([np.linspace(-14, 70, 170), np.geomspace(71, 1400, 50)])); Zg = .55 * np.sin(X / 19. + .6) * np.cos(Y / 23.) + .18 * np.sin(X / 7. + Y / 9.); K.grid('soil', X, Y, Zg * np.clip(1.6 - np.hypot(X, Y) / 200, 0, 1), T.mat('earth') if False else K.mat('soil', '#4a3a26', .95, bump=(9, .8, .03)))
    m = bpy.data.materials.new('barley'); m.use_nodes = True; t = m.node_tree; N, L = t.nodes, t.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = .85; p.inputs['Specular IOR Level'].default_value = .15; at = N.new('ShaderNodeUVMap'); at.uv_map = 'uv'; s = N.new('ShaderNodeSeparateXYZ'); L.new(at.outputs[0], s.inputs[0]); r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (.16, .15, .05, 1); e[1].color = (.62, .47, .20, 1); L.new(s.outputs[1], r.inputs[0]); oi = N.new('ShaderNodeObjectInfo'); h = N.new('ShaderNodeHueSaturation'); mr = N.new('ShaderNodeMapRange'); mr.inputs[3].default_value, mr.inputs[4].default_value = .78, 1.18; L.new(oi.outputs['Random'], mr.inputs[0]); L.new(mr.outputs[0], h.inputs['Value']); L.new(r.outputs[0], h.inputs['Color']); L.new(h.outputs[0], p.inputs['Base Color']); tr = N.new('ShaderNodeBsdfTranslucent'); L.new(h.outputs[0], tr.inputs[0]); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .35; L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0])
    def tuft(k, r, seed, name):
        q = np.random.default_rng(seed); V, F, U = [], [], []
        for _ in range(k): a = q.uniform(0, 6.28); d = r * math.sqrt(q.random()); th = .55 + q.normal() * .5; stalk(q, V, F, U, d * math.cos(a), d * math.sin(a), q.uniform(.68, .90), (math.cos(th), math.sin(th)))
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.array([U[i] for f in F for i in f], np.float32).reshape(-1)); me.materials.append(m); return me
    near = [tuft(26, .17, i, 'tuft') for i in range(6)]; far = [tuft(120, .75, 20 + i, 'plot') for i in range(4)]; O = []
    def path(y): return .9 * math.sin(y / 11.) - .4
    for i in range(60000):
        if len(O) >= 6200: break
        y = -7 + 21 * g.random() ** 1.15; x = g.normal() * (5 + y * .55) if y < 14 else g.uniform(-20, 20)
        if abs(x - path(y)) < .40: continue
        O.append((near[i % 6], x, y, 1.))
    for i in range(5200):
        y = 12.5 + 52 * g.random(); x = g.uniform(-1, 1) * (16 + y * .85)
        if abs(x - path(y)) < .85: continue
        O.append((far[i % 4], x, y, 1.))
    st = {}; st['o'] = [(lambda o: o)(K.add('barley', me, loc=(x, y, ground(x, y) - .02), rot=(0, 0, 0))) for me, x, y, k in O]; st['xy'] = np.array([(x, y) for _, x, y, _ in O]); st['sc'] = g.uniform(.86, 1.14, len(O)); st['ph'] = g.uniform(-.5, .5, len(O))
    for o, k in zip(st['o'], st['sc']): o.scale = (1, 1, k)
    al.ground = lambda x, y: ground(x, y) if abs(x) < 60 and y < 70 else 0.; Q = [(-17, 52, 7.5, False), (-22, 60, 6., False), (-11, 66, 8.5, False), (14, 64, 7., False), (21, 58, 8., False), (27, 66, 6.5, False), (33, 62, 9., False), (-31, 66, 7., False), (-38, 62, 8., False), (6, 70, 6., False), (-26, 71, 9., False), (41, 70, 7., False)] + [(float(g.uniform(-90, 90)), float(g.uniform(74, 120)), float(g.uniform(5.5, 9)), False) for _ in range(46)]; st['palms'] = al.Palms(K, Q); st['hl'] = stage.hills(560., 3800., .55, 17); st['hl'].location = (0, 260, -8)
    for a, b, w, d, hh, s in ((-20, 70, 8, 6, 3.4, 5), (-9, 76, 7, 6, 3.6, 8), (24, 74, 9, 6, 5.6, 11), (10, 82, 7, 7, 3.4, 14)): T.put(T.house(a, b, a + w, b + d, hh, s, 's', 'house') if True else [], 'house')
    st.update(K=K, T=T, cv=cv, ns=ns, now=None, cam=K.cam(32, 4.), sky=cv.heaven(**MOON), path=path); mk = stage.load('mk', 'alive_market/set.py'); st['bird'] = mk.Doves(12, (-26, 26, 3.), (30, 40, 8.), 5.5, 3., 1., 5); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; K = st['K']; T = st['T']
    if st['now'] != n:
        st['now'] = n; L, A, e = LIGHT[n]; st['sky'] = st['cv'].heaven(old=st['sky'], **L); w = st['sky']['w']; T.haze(**dict(most=.76, power=1., **A)); T.finish(); bpy.context.scene.view_settings.exposure = e; [setattr(o[0], 'hide_render', n not in ('dawn', 'wind')) for o in st['bird'].o]
        if n in ('waves', 'ears', 'last'): st['ns'].night(bpy, w)  # the angels come down: plain stars, never the bright band of the Milky Way
    # wind that goes over the field in waves: every tuft leans as the front passes
    x, y = st['xy'][:, 0], st['xy'][:, 1]; k = WIND[n]; T0 = t + 3; d = x * .86 + y * .50; f = d / 6.4 - T0 * .62 * (1 + .25 * (k - 1)) + .35 * np.sin(y / 9. + x / 13.) ; w = (.5 + .5 * np.sin(2 * math.pi * f)) ** 2.6 * (.75 + .25 * np.sin(x / 5. - y / 8. + T0 * .4)); a = k * (.05 + .40 * w) + .035 * k * np.sin(T0 * 5.3 + st['ph'] * 9); rx, ry = -.50 * a, .86 * a
    for o, p, r in zip(st['o'], rx, ry): o.rotation_euler = (p, r, 0)
    aim = lambda a, b, to, to2=None, k=u, **v: stage.aim(K, st['cam'], k, a, b, to, to2, **v); st['cam'].data.clip_end = 6000; st['cam'].data.clip_start = .02; g0 = lambda x, y, h: (x, y, ground(x, y) + h)
    path_ = st['path']
    if n == 'waves': loc = aim(g0(-3.4, -9.5, 2.5), g0(-1.6, -9.0, 2.9), (4, 44, 3.4), lens=28, fs=0)
    if n == 'ears': loc = aim(g0(path_(-1.2), -1.2, 1.04), g0(path_(-1.2) + .06, -1.05, 1.02), g0(path_(1.) + 1.0, 1.0, .84), lens=44, fs=4., sharp=1.25)
    if n == 'dawn': loc = aim(g0(-.35, -3.0, .98), g0(-.2, -1.9, 1.05), (3.5, 40, 3.4), lens=30, fs=3.2, sharp=2.6)
    if n == 'wind': loc = aim(g0(2.4, -4.6, 1.15), g0(1.6, -4.0, 1.05), (-9, 40, 3.8), lens=30, fs=5.6, sharp=5.)
    if n == 'last': loc = aim(g0(.2, -6.6, 1.7), g0(.4, -6.2, 2.6), (-3, 44, 4.), (-3, 44, 11.), lens=26, fs=0)
    st['palms'](t); st['bird'](tt + 1.2)
