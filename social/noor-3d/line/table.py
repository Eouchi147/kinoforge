"""One Line: one real thing on an old table, one slow shot, one saying. The table, the dusk in a far window, candles with living flames, smoke, books, cloth. Metres.
Every film of the series is a small scene beside this file (line_key, ...) that puts its own thing on the table."""
import math, os, sys
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, D)
from kit3d import *
SETTINGS = {'samples': 44, 'denoise': True, 'motion_blur': False, 'view_transform': 'AgX', 'look': 'AgX - Medium High Contrast', 'exposure': .75, 'film_transparent': False}
nz = lambda t, k: math.sin(t * 7.3 + k) * .5 + math.sin(t * 12.9 + 2.1 * k) * .3 + math.sin(t * 23.7 + 3.7 * k) * .2  # a quiet, never repeating unrest

def room(K, dusk=1.):
    """an old table in a dark room; far behind it a window with the last blue of the day"""
    K.world('#3a4a62', .16 * dusk); K.box('table', (2.6, 2.5, .045), tile(K, 'wood', 'wood_table_worn', .62, '#a07d5c', bump=1.1), .006, loc=(0, -.42, -.0225))
    K.box('wall', (9, .05, 5), tile(K, 'wall', 'plastered_wall_04', 1.6, '#6f6557', rough=.95), 0, loc=(0, 3.2, 1.1)); w = K.mat('fr', '#2a211a', .6)
    def sky(n, l, p):
        c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], s.inputs[0]); l.new(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].color = lin('#c98a62'); e[1].color = lin('#33507c'); e.new(.38).color = lin('#8892a4'); l.new(r.outputs[0], p.inputs['Emission Color'])
    X, Z = -1.42, 1.15; K.box('sky', (.92, .01, 1.32), K.mat('sky', '#000000', 1, emit=.55 * dusk, tex=sky), 0, loc=(X, 3.165, Z))
    for x in (-.48, 0, .48): K.box('bar', (.05, .06, 1.42), w, .006, loc=(X + x, 3.13, Z))
    for z in (-.70, -.23, .24, .70): K.box('bar', (1.02, .06, .045), w, .006, loc=(X, 3.13, Z + z))
    K.area((X + .3, 3.0, Z), (0, 0, .1), 0.9, 22 * dusk, '#7f9cc8', 1.3); K.area((-1.6, -1.2, 1.9), (.1, .6, 0), 1.2, 4.5 * dusk, '#6d8bbb')

def wax(K): return K.mat('wax', '#f3e3c2', .42, Subsurface_Weight=.75, Subsurface_Radius=(.030, .014, .006), Subsurface_Scale=.55, Coat_Weight=.15) if 'wax' not in K.D.materials else K.D.materials['wax']
def flame_mat(K, name):
    m = K.D.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n['Principled BSDF']); c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], s.inputs[0])
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (.02, .06, .5, 1); e[1].position = 1; e[1].color = (1., .24, .03, 1)
    for p, q in ((.13, (.25, .12, .10, 1)), (.30, (1., .50, .12, 1)), (.52, (1., .74, .32, 1)), (.80, (1., .46, .10, 1))): e.new(p).color = q
    a = n.new('ShaderNodeValToRGB'); f = a.color_ramp.elements; f[0].position = 0; f[0].color = (.10,) * 3 + (1,); f[1].position = 1; f[1].color = (.25,) * 3 + (1,)
    for p, q in ((.16, .22), (.34, .92), (.62, 1.), (.86, .7)): f.new(p).color = (q, q, q, 1)
    w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; i = n.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1; l.new(w.outputs['Facing'], i.inputs[1]); pw = n.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = .9; l.new(i.outputs[0], pw.inputs[0])
    al = n.new('ShaderNodeMath'); al.operation = 'MULTIPLY'; l.new(pw.outputs[0], al.inputs[0]); l.new(a.outputs[0], al.inputs[1]); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = 3.6; l.new(r.outputs[0], em.inputs[0]); t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader')
    l.new(s.outputs[2], r.inputs[0]); l.new(s.outputs[2], a.inputs[0]); l.new(al.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(em.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0]); return m

class Candle:
    """A wax candle that burns: uneven rim, a wet pool, runs of wax on its side, a bent wick with an ember, a flame that leans and breathes, and the light it really gives."""
    def __init__(s, K, at, r=.022, h=.10, seed=1, power=2.6, size=1.):
        s.K, s.at, s.h, s.seed, s.power, s.size = K, np.array(at, float), h, seed, power, size; g = np.random.default_rng(seed); A = 96; prof = [(1.0, 0), (1.0, .02), (1., .25), (1., .5), (1., .75), (1., .92), (.985, .985), (.93, 1.0), (.82, .985), (.66, .955), (.35, .945), (.0, .944)]; runs = [(g.uniform(0, 2 * math.pi), g.uniform(.10, .22), g.uniform(.25, .8)) for _ in range(5)]; v, f = [], []; n = len(prof); P = []
        for q in range(n - 1):  # finer along the side
            P += [tuple(np.array(prof[q]) * (1 - k / 4) + np.array(prof[q + 1]) * k / 4) for k in range(4)] if q < 5 else [prof[q]]
        P.append(prof[-1]); n = len(P); lip = lambda a: .025 * math.sin(a + seed) + .018 * math.sin(2 * a + 2 * seed) + .008 * math.sin(5 * a + seed)
        for i in range(A):
            a = 2 * math.pi * i / A
            for pr, pz in P:
                b = 0
                for a0, w, L in runs: d = (a - a0 + math.pi) % (2 * math.pi) - math.pi; z0 = 1 - L; b += .13 * math.exp(-(d / w) ** 2) * (1 if pz > z0 else math.exp(-((z0 - pz) / .03) ** 2)) * (1.25 - .4 * pz) * (pr > .9)
                R = r * (pr + b + .010 * math.sin(3 * a + 9 * pz + seed)); v.append((R * math.cos(a), R * math.sin(a), h * pz + r * lip(a) * 1.3 * max(0, (pz - .8) / .2) * (pr > .7)))
        for i in range(A):
            for j in range(n - 1): f.append((i * n + j, ((i + 1) % A) * n + j, ((i + 1) % A) * n + j + 1, i * n + j + 1))
        s.body = K.mesh('candle', v, f, wax(K), loc=at); top = h * .944; s.tip = s.at + (.0016 * size, .0006, top + .0105 * size); u = np.linspace(0, 1, 12); wk = []; wf = []
        for i, k in enumerate(u):
            for j in range(8): a = j * math.pi / 4; q = .00085 * size * (1.1 - .25 * k); wk.append((.0016 * size * k ** 2 + q * math.cos(a), .0006 * k + q * math.sin(a), top - .002 + (.0125 * size) * k))
        for i in range(11): wf += [(i * 8 + j, i * 8 + (j + 1) % 8, i * 8 + 8 + (j + 1) % 8, i * 8 + 8 + j) for j in range(8)]
        def ember(n, l, p): c = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeValToRGB'); l.new(c.outputs['Generated'], x.inputs[0]); l.new(x.outputs[2], q.inputs[0]); q.color_ramp.elements[0].position = .72; q.color_ramp.elements[0].color = (0, 0, 0, 1); q.color_ramp.elements[1].position = .95; q.color_ramp.elements[1].color = (1, .16, .02, 1); l.new(q.outputs[0], p.inputs['Emission Color'])
        s.wm = K.mat(f'wick{seed}', '#120d0a', .95, tex=ember); K.mesh('wick', wk, wf, s.wm, loc=at)
        s.fl = K.D.meshes.new('flame'); s.fo = K.add('flame', s.fl, flame_mat(K, f'fl{seed}')); s.L = K.point(tuple(s.tip + (0, 0, .012 * size)), power, '#ffb873', .0065 * size); s.L2 = K.point(tuple(s.tip + (0, 0, .012 * size)), power * .10, '#ffb068', .008 * size)
        far, near = K.D.collections.new('far'), K.D.collections.new('near'); far.objects.link(s.body); near.objects.link(s.body); far.collection_objects[0].light_linking.link_state = 'EXCLUDE'; s.L.light_linking.receiver_collection = far; s.L2.light_linking.receiver_collection = near  # its own wax stands a hair from the flame: it gets a tenth of the light, or it would burn out white
        for q in ('visible_shadow', 'visible_diffuse'): setattr(s.fo, q, False)
    def burn(s, t, k=1., wind=0., ember=1.):
        """k: 1 burns, 0 is out"""
        H = .040 * s.size * (1 + .07 * nz(t, s.seed) + .05 * nz(t * .37, s.seed + 5)) * k ** .7; N, A = 30, 28; u = np.linspace(0, 1, N); pr = np.interp(u, [0, .05, .16, .30, .45, .62, .8, .93, 1], [.10, .52, .88, 1., .93, .70, .38, .13, 0]) * .0068 * s.size * (.55 + .45 * k); th = np.linspace(0, 2 * math.pi, A, endpoint=False)
        bx = (.0016 * nz(t * .8, s.seed + 1) + .0022 * wind) * u ** 1.7 * 2.2 * s.size + .0008 * np.sin(9 * u - 11 * t + s.seed) * u; by = .0011 * nz(t * .7, s.seed + 9) * u ** 1.7 * 2 * s.size; X = s.tip[0] + bx[:, None] + pr[:, None] * np.cos(th); Y = s.tip[1] + by[:, None] + pr[:, None] * np.sin(th); Z = np.repeat((s.tip[2] - .0075 * s.size + u * H)[:, None], A, 1)
        V = np.stack([X, Y, Z], -1).reshape(-1, 3); s.fl.clear_geometry(); F = [(i * A + j, i * A + (j + 1) % A, i * A + A + (j + 1) % A, i * A + A + j) for i in range(N - 1) for j in range(A)]; s.fl.from_pydata([tuple(map(float, x)) for x in V], [], F); s.fl.update(); s.fl.shade_smooth(); s.fo.hide_render = k < .03
        s.L.data.energy = s.power * k * (1 + .06 * nz(t, s.seed) + .05 * nz(t * .37, s.seed + 5)); s.L2.data.energy = s.L.data.energy * .10; s.L2.location = s.L.location = (s.tip[0] + float(bx[N // 2]), s.tip[1] + float(by[N // 2]), s.tip[2] + .35 * H); s.wm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14 * ember

class Smoke:
    """The thread of smoke of a candle that has just gone out: thin sheets of it that rise straight, then curl; bright where a sheet folds away from the eye."""
    def __init__(s, K, src, start, stop, glow=.10):
        s.K, s.src, s.t0, s.t1 = K, np.array(src, float), start, stop; m = K.D.materials.new('smoke'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; n.remove(p); w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; i = n.new('ShaderNodeMath'); i.operation = 'SUBTRACT'; i.inputs[0].default_value = 1.05; l.new(w.outputs['Facing'], i.inputs[1])
        d = n.new('ShaderNodeMath'); d.operation = 'DIVIDE'; l.new(i.outputs[0], d.inputs[1]); at = n.new('ShaderNodeAttribute'); at.attribute_name = 'dens'; l.new(at.outputs['Fac'], d.inputs[0]); d.use_clamp = True
        b = n.new('ShaderNodeBsdfDiffuse'); b.inputs[0].default_value = (.72, .74, .78, 1); tr = n.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (.72, .74, .78, 1); a = n.new('ShaderNodeAddShader'); l.new(b.outputs[0], a.inputs[0]); l.new(tr.outputs[0], a.inputs[1]); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (.55, .60, .70, 1); e.inputs[1].default_value = glow; a2 = n.new('ShaderNodeAddShader'); l.new(a.outputs[0], a2.inputs[0]); l.new(e.outputs[0], a2.inputs[1])
        x = n.new('ShaderNodeMixShader'); t = n.new('ShaderNodeBsdfTransparent'); l.new(d.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(a2.outputs[0], x.inputs[2]); l.new(x.outputs[0], n['Material Output'].inputs[0]); s.me = K.D.meshes.new('smoke'); s.o = K.add('smoke', s.me, m); s.o.visible_shadow = False
    def draw(s, t):
        s.me.clear_geometry(); a1, a0 = t - s.t0, max(0., t - s.t1)
        if a1 <= .02: return
        V, F, C = [], [], []; N, M = 150, 26
        for sh in range(2):
            a = np.linspace(a0, a1, N); z = .10 * a + .008 * a ** 2; b = t - a; q = np.clip((z - .035) / .20, 0, 1) ** 1.35; ph = sh * 1.9; u = np.linspace(-1, 1, M)
            cx = q * (.020 * np.sin(5.1 * b + 13 * z + ph * .3) + .013 * np.sin(9.7 * b + 27 * z + 1.3) + .03 * np.sin(1.3 * b + 2)); cy = q * (.017 * np.sin(4.3 * b + 15 * z + 2.2 + ph * .3) + .010 * np.sin(8.9 * b + 24 * z)); w = .0012 + .030 * q + .008 * q * np.sin(3 * b + 17 * z + ph); th = ph + 1.4 * np.sin(2.2 * b + 7 * z) + 9 * z
            U = np.repeat(u[None], N, 0); fold = .45 * np.sin(2.6 * U + 6 * b[:, None] + 21 * z[:, None] + ph) * q[:, None]; X = cx[:, None] + w[:, None] * (U * np.cos(th)[:, None] - fold * np.sin(th)[:, None]); Y = cy[:, None] + w[:, None] * (U * np.sin(th)[:, None] + fold * np.cos(th)[:, None]); Z = z[:, None] + .35 * w[:, None] * np.sin(3 * U + 4 * b[:, None] + ph) * q[:, None]
            de = (.42 * (1 - .80 * q) + .035) * np.clip((a1 - a) / .5, 0, 1) * np.exp(-a / 3.4) * np.clip((s.t1 - b) / 1.6, 0, 1) * (.65 + .35 * np.sin(6 * b)); de = de[:, None] * (1 - U ** 4); o = len(V); V += list(np.stack([X + s.src[0], Y + s.src[1], Z + s.src[2]], -1).reshape(-1, 3)); C += list(de.reshape(-1)); F += [(o + i * M + j, o + i * M + j + 1, o + i * M + M + j + 1, o + i * M + M + j) for i in range(N - 1) for j in range(M - 1)]
        s.me.from_pydata([tuple(map(float, x)) for x in V], [], F); s.me.update(); s.me.shade_smooth(); at = s.me.attributes.new('dens', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.array(C, np.float32))

def stick(K, at, h=.075):
    """a small brass candlestick: a foot, a turned stem, a cup"""
    m = K.mat('brass', '#b8873a', .24, 1., bump=(60, .10, .0006)) if 'brass' not in K.D.materials else K.D.materials['brass']; p = [(0, 0), (.044, 0), (.046, .003), (.043, .007), (.030, .010), (.014, .015), (.0085, .022), (.0075, .030), (.0115, .035), (.0120, .038), (.0080, .042), (.0070, .050), (.0085, .057), (.0150, .061), (.0195, .0625), (.0195, .0650), (.0135, .0655), (.0130, .075), (.0118, .075), (.0112, .066), (0, .065)]; return K.lathe('stick', [(r, z * h / .075) for r, z in p], m, 96, loc=at)
def jar(K, at, h=.19, mat=None):
    """a clay water jar with a narrow neck"""
    p = [(0, 0), (.036, 0), (.040, .006), (.052, .030), (.063, .062), (.066, .085), (.060, .110), (.043, .132), (.026, .147), (.0215, .158), (.0215, .172), (.0265, .186), (.0285, .190), (.0265, .1915), (.0235, .187), (.0185, .172), (.0185, .158), (.024, .146), (.040, .130), (.056, .108), (.061, .085), (0, .02)]; o = K.lathe('jar', [(r * h / .19, z * h / .19) for r, z in p], mat, 128, loc=at)
    for z in (.104, .110): K.lathe('line', [(.0632 * h / .19, 0), (.0648 * h / .19, .0008), (.0632 * h / .19, .0016)], mat, 128, loc=(at[0], at[1], at[2] + z * h / .19 - .004))
    return o
def book(K, at, size=(.15, .21, .034), col='#5a2f22', turn=0., name='bk'):
    """an old bound book lying flat"""
    w, d, h = size; e = K.empty(name, at); e.rotation_euler = (0, 0, turn); c = K.mat(name + 'c', col, .62, bump=(420, .35, .0008), Coat_Weight=.12); g = K.mat(name + 'g', '#b98a3a', .35, 1.)
    def lines(n, l, p): x = n.new('ShaderNodeTexCoord'); m = n.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (1, 1, 900); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1.4; r = n.new('ShaderNodeBump'); r.inputs['Strength'].default_value = .5; r.inputs['Distance'].default_value = .001; l.new(x.outputs['Object'], m.inputs[0]); l.new(m.outputs[0], q.inputs[0]); l.new(q.outputs[0], r.inputs['Height']); l.new(r.outputs[0], p.inputs['Normal'])
    K.box('pages', (w - .010, d - .012, h - .007), K.mat(name + 'p', '#dcc9a0', .85, tex=lines), .001, loc=(.002, 0, h / 2), par=e)
    for z in (.0016, h - .0016): K.box('cover', (w, d, .0032), c, .0012, loc=(0, 0, z), par=e)
    v, f = [], []; A = 14
    for y in (-d / 2, d / 2):
        for i in range(A): a = math.pi / 2 + math.pi * i / (A - 1); v.append((-w / 2 + .003 + .011 * math.cos(a), y, h / 2 + h / 2 * math.sin(a)))
    f = [(i, i + 1, A + i + 1, A + i) for i in range(A - 1)]; o = K.mesh('spine', v, f, c, par=e); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .003
    for y in (-.34, -.12, .12, .34): vv = [(-w / 2 + .003 + .0135 * math.cos(math.pi / 2 + math.pi * i / 13), d * y + s_ * .0028, h / 2 + (h / 2 + .002) * math.sin(math.pi / 2 + math.pi * i / 13)) for s_ in (-1, 1) for i in range(14)]; o = K.mesh('band', vv, [(i, i + 1, 15 + i, 14 + i) for i in range(13)], g if abs(y) < .2 else c, par=e); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .0014
    return e
def cube(K, at, s, col, turn=0., name='cb'): return K.box(name, (s, s, s), tile(K, name, 'oak_veneer_01', .22, col, rough=.55, bump=.6), s * .07, loc=(at[0], at[1], at[2] + s / 2), rot=(0, 0, turn))
def path(P, t):
    """camera keys (time, from, to, lens, f-stop): one move that never stops hard"""
    from scipy.interpolate import PchipInterpolator
    if not hasattr(path, 'f'): path.f = PchipInterpolator([p[0] for p in P], np.array([[*p[1], *p[2], p[3], p[4]] for p in P]))
    u = np.linspace(-1, 1, 21); w = np.exp(-2.5 * u * u); return (path.f(np.clip(t + .8 * u, P[0][0], P[-1][0])) * w[:, None]).sum(0) / w.sum()
