"""The Wells of Badr, the caravans: a thousand loaded camels from very high, a thread of gold in the sand; the long line and its shadows; the short line of the others; one camel's track with two lines of footprints beside it; a thread of dust under the moon. The camels are far away and carry only loads; no rider, no person, no shadow of one; metres."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import *
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.; MW = (5.229, 5.985, 3.294); TY = 9000.
def V(on, sky, a, b, lens=(30, 32), hz=(200, 3000, '#d9b98f', .88), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
SHOTS = [
 V('many', 'gold', ((-330, -560, 430), (40, 40, 0)), ((-170, -590, 380), (70, 40, 0)), (34, 37), toward=(.9, .25), sun=5.5, height=.20, sunc='#ffb870'),
 V('many', 'gold', ((-150, -128, 22), (10, 40, 6)), ((-104, -132, 18), (46, 40, 7)), (38, 42), toward=(.55, .85), sun=5.5, height=.17, sunc='#ffb06a'),
 V('few', 'day', ((-120, -250, 70), (20, 20, 0)), ((-60, -250, 60), (30, 20, 0)), (32, 34), (200, 2600, '#d8c7a8', .9), toward=(.6, -.5), sun=6.5, height=.7, sunc='#fff0d4'),
 V('few', 'gold', ((-70, -120, 3), (40, 40, 16)), ((-44, -122, 3), (56, 40, 18)), (26, 27), toward=(.5, .87), sun=5, height=.14, sunc='#ffb06a'),
 V('steps', 'gold', ((-3.0, -7.5, 2.5), (.1, -1.5, 0)), ((-2.2, -2.5, 2.2), (.2, 3.5, 0)), (30, 32), toward=(.95, .3), sun=5.5, height=.30, sunc='#ffcf9c'),
 V('steps', 'gold', ((.2, -9, 1.5), (.3, 20, .8)), ((.3, -2, 1.5), (.3, 27, .8)), (30, 33), toward=(.12, 1), sun=5, height=.20, sunc='#ffc080', glow=1.2),
 V('steps', 'gold', ((.3, -2, 1.5), (.3, 14, .4)), ((.3, -1.2, 1.6), (.3, 60, 9)), (32, 30), toward=(.12, 1), sun=5, height=.18, sunc='#ffc080', glow=1.2),
 V('back', 'gold', ((-4.4, 6, 3.6), (.6, 13, 0)), ((-3.4, 2, 3.2), (.6, 9, 0)), (30, 32), toward=(.95, .3), sun=5.5, height=.28, sunc='#ffcf9c'),
 V('rider', 'night', ((-90, -260, 60), (60, 80, 6)), ((-50, -266, 54), (80, 80, 6)), (32, 34), (200, 2400, '#1b3552', .93), moon=5.4, moonto=(-.75, -.25, -.40), milky=MW),
 V('steps', 'dawn', ((-1.8, -5.5, 1.15), (.4, -1.0, 0)), ((-1.0, -1.6, 1.05), (.5, 3.2, 0)), (34, 36), (200, 2600, '#dcbfa2', .88), toward=(.9, .5), sun=5.5, height=.22, sunc='#ffc894')]
STEP = {0: 6, 1: 3, 2: 6, 3: 3, 8: 2}; DURATION = EACH * len(SHOTS)
def ht(x, y): r = np.hypot(x, y); w = .3 * np.sin(y / 90) + noise(x / 500, y / 500, 6, 2); return (46 * noise(x / 330 + w, y / 210 + 3, 1, 4, .4, ridge=True) ** 1.7) * sm((np.abs(y - 40) - 60) / 260) + 1.4 * (noise(x / 90, y / 90, 2, 5) - .5) + .10 * (noise(x / 4, y / 4, 3, 4) - .5) + 300 * sm((y - 1100) / 1900) * noise(x / 760 + 5, y / 760, 4, 8, .5, ridge=True)
def camel(K, name, legs, load, hide, cl):
    """A loaded camel, made as a thin skeleton with flesh around it; only ever seen small. legs: where the feet are in the step."""
    J = [((-.95, 0, 1.52), .20), ((-.55, 0, 1.56), .33), ((-.05, 0, 1.62), .38), ((.45, 0, 1.52), .34), ((.80, 0, 1.44), .23), ((1.10, 0, 1.36), .145), ((1.36, 0, 1.52), .115), ((1.52, 0, 1.86), .098), ((1.62, 0, 2.12), .095), ((1.80, 0, 2.16), .105), ((2.06, 0, 2.06), .068)]; E = [(i, i + 1) for i in range(10)]; n = len(J); J += [((-.05, 0, 1.94), .22), ((-.02, 0, 2.12), .12)]; E += [(2, n), (n, n + 1)]; J += [((-1.08, 0, 1.36), .040), ((-1.14, 0, .98), .026)]; E += [(0, n + 2), (n + 2, n + 3)]
    for (x, y, top), d in zip(((.66, .20, 1.34), (.66, -.20, 1.34), (-.72, .20, 1.36), (-.72, -.20, 1.36)), legs): i = len(J); J += [((x, y, top), .165), ((x + .45 * d, y, .74), .082), ((x + d, y, .10), .058), ((x + d + .05, y, .04), .085)]; E += [(4 if x > 0 else 1, i), (i, i + 1), (i + 1, i + 2), (i + 2, i + 3)]
    me = K.D.meshes.new(name); me.from_pydata([p for p, _ in J], E, []); o = K.add('sk', me); m = o.modifiers.new('s', 'SKIN'); m.use_smooth_shade = True
    for v, (_, r) in zip(me.skin_vertices[0].data, J): v.radius = (r, r)
    me.skin_vertices[0].data[1].use_root = True; q = o.modifiers.new('b', 'SUBSURF'); q.levels = q.render_levels = 2; K.b.context.view_layer.update(); out = K.D.meshes.new_from_object(o.evaluated_get(K.b.context.evaluated_depsgraph_get())); K.D.objects.remove(o); out.materials.clear(); out.materials.append(hide); out.shade_smooth()
    if load:
        import bmesh
        b = bmesh.new(); b.from_mesh(out); n0 = len(b.faces); import mathutils
        for s in (-1, 1): bmesh.ops.create_icosphere(b, subdivisions=3, radius=.42, matrix=mathutils.Matrix.Translation((-.05, s * .50, 1.52)) @ mathutils.Matrix.Diagonal((1.25, .62, .95, 1)))
        bmesh.ops.create_cube(b, size=1, matrix=mathutils.Matrix.Translation((-.05, 0, 1.98)) @ mathutils.Matrix.Diagonal((.95, .78, .20, 1))); b.faces.ensure_lookup_table(); [setattr(f, 'material_index', 1) for f in b.faces[n0:]]; [setattr(f, 'smooth', True) for f in b.faces]; b.to_mesh(out); b.free(); out.materials.append(cl)
    return out
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 9000.); G = {}; rng = np.random.default_rng(17); hz = (200, 3000, '#d9b98f', .88)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    f0 = one(ht)(0, 40); fn = lambda x, y: ht(x, y) - f0; f = one(fn); sand = ground(K, 'sand', [('sand_03', 2.4)], '#f8e2be', hz, bump=.5); far = ground(K, 'farsand', [('aerial_sand', 40.)], '#e6c69a', hz, bump=.6); rock = ground(K, 'rock', [('rock_face_03', 60.)], '#b79a80', hz); mats = [sand, far, rock]; G['land'] = [land(K, 'plain', fn, 6000., 3.6, 1700, far, rock, .55)]
    hides = [K.mat('hide%d' % i, c, .9, haze=hz) for i, c in enumerate(('#8f6a43', '#a98257', '#6f4f33'))]; loads = [K.mat('load%d' % i, c, .9, haze=hz) for i, c in enumerate(('#7a2f22', '#d8c7a2', '#39495c', '#8a6b3c'))]; mats += hides + loads; ph = [(.34, -.30, -.26, .32), (-.10, .16, .20, -.14), (-.32, .30, .30, -.28), (.12, -.10, -.18, .16)]; CM = [camel(K, 'cm%d' % i, ph[i % 4], True, hides[i % 3], loads[i % 4]) for i in range(8)]; CF = [camel(K, 'cf%d' % i, ph[i % 4], False, hides[i % 3], None) for i in range(4)]; WK = []
    path = lambda s: (s, 40 + 26 * math.sin(s / 95) + 9 * math.sin(s / 37 + 1))
    def line(k, s0, n_, gap, meshes, rows):
        s = s0
        for i in range(n_):
            for r in range(rows): x, y = path(s); x2, y2 = path(s + 1); a = math.atan2(y2 - y, x2 - x); d = (r - (rows - 1) / 2) * 3.4 + rng.normal(0, .5); px, py = x - d * math.sin(a), y + d * math.cos(a); m = meshes[int(rng.integers(len(meshes)))]; o = g(k, K.add('c', m, loc=(px, py, f(px, py)), rot=(0, 0, a))); q = rng.uniform(.92, 1.08); o.scale = (q,) * 3; WK.append((o, s, d, k, rng.uniform(0, 6)))
            s += gap * rng.uniform(.85, 1.25)
    line('many', -420, 250, 3.6, CM, 4); line('few', -30, 35, 3.6, CF, 2)
    # the tracks, on a piece of ground of their own: one camel, and two people walking beside it
    px, py = np.meshgrid(np.arange(-3.4, 4.2, .0125), np.concatenate([np.arange(-9, 16, .0125 * 1.6)])); b0 = .10 * (noise(px / 4, py / 4, 61, 4) - .5) + .003 * np.sin(py * 14 + 9 * noise(px, py, 62, 3)) + .012 * noise(px * 3, py * 3, 63, 4)
    def press(z, x, y, a, rx, ry, d, two=False):
        m = (np.abs(px - x) < .42) & (np.abs(py - y) < .42); X, Y = px[m] - x, py[m] - y; u_, v_ = X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a)
        if two: e = np.hypot(u_ / rx, v_ / ry); z[m] += -d / (1 + np.exp((e - 1) * 9)) + d * .35 * np.exp(-((e - 1.32) / .20) ** 2) + d * .55 * np.exp(-(u_ / .012) ** 2) * (v_ > .1 * ry) * (e < 1)
        else: hw = rx * (1 + .26 * np.tanh((v_ - .02) / .05) - .25 * np.exp(-((v_ + .02) / .045) ** 2)); e = np.maximum(np.hypot(u_ / hw, v_ / ry), 0); z[m] += -d * (.75 + .35 * np.clip(np.abs(v_ / ry), 0, 1)) / (1 + np.exp((e - 1) * 9)) + d * .4 * np.exp(-((e - 1.34) / .22) ** 2)
    def tracks(name, turn):
        z = b0.copy(); r = np.random.default_rng(5)
        for i in range(46): y = -8.8 + i * .54; s = 1 if i % 2 else -1; press(z, 1.15 + s * .17 + r.normal(0, .02), y, r.normal(0, .08), .088, .098, .034, True)
        for w, st in ((-.55, .66), (.18, .70)):
            for i in range(38):
                y = -8.7 + i * st + w * .3; s = 1 if i % 2 else -1; x = w + .06 * math.sin(y * .5 + w * 4)
                if turn:  # they stop, turn, and go home
                    if y > 11.2: continue
                    press(z, x + s * .09, y, -.10 * s, .045, .125, .026); press(z, x - 1.15 + s * .09, y - .2, -.10 * s, .045, .125, .026) if y < 10.4 else None
                else: press(z, x + s * .09 + r.normal(0, .012), y, -.12 * s + r.normal(0, .05), .045, .125, .026)
        if turn:
            for q in np.linspace(.25, math.pi - .25, 8): [press(z, w - .575 + .575 * math.cos(q), 11.1 + .75 * math.sin(q), q, .045, .125, .024) for w in (-.55, .18)]
        ew = np.minimum(np.minimum(px + 3.4, 4.2 - px), np.minimum(py + 9, 16 - py)); w = np.clip((ew - .5 - .7 * noise(px * 1.3, py * 1.3, 64, 3)) / .9, 0, 1); w = w * w * (3 - 2 * w); return K.grid(name, px, py, z * w + .004 - .018 * np.clip(1 - ew / .5, 0, 1) ** 2, sand, loc=(0, TY, 0))
    g('steps', tracks('steps', False)); g('back', tracks('back', True)); G['tl'] = [K.grid('tland', *(lambda X, Y: (X, Y, fn(X + 40, Y * .8 + 40) * sm((np.hypot(X, Y - 4) - 9) / 60) * .8 - .055 * (1 - sm((np.hypot(np.maximum(np.abs(X - .4) - 3.2, 0), np.maximum(np.abs(Y - 3.5) - 11.9, 0)) - .1) / .6))))(*np.meshgrid(*[lod(1300, 5200., 5.2)] * 2)), sand, loc=(0, TY, 0))]; G['steps'] += G['tl']; G['back'] += G.pop('tl')
    # one rider, who is only a thread of dust in the moonlight
    PF = [(veil(K, 'puff%d' % i, 20, 11, (0, 0, 0), ('#5f7690', '#dbe8f4'), scale=.16, lo=.36, hi=.72, dens=.0, power=.30, fade=.1)) for i in range(26)]; [g('rider', o) for o, _ in PF]
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, WK=WK, path=path, f=f, PF=PF)
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; tr = bool({'steps', 'back'} & set(on)); on = on + ([] if tr else ['land']); t = u * 11
    if S.get('n') != n:
        S['n'] = n
        for q, obs in S['G'].items():
            for o in obs: o['v'] = 1 if q in on else (o.get('v', 0) if o.get('sn') == n else 0); o['sn'] = n; o.hide_render = not o['v']
        S['H'].set(s['sky'], **s['k']); haze(K, S['mats'], *s['hz'])
        for o in S['H'].stars: o.location = (0, TY if tr else 0, 0)
    if on[0] in ('many', 'few'):
        for o, a, d, k, p in S['WK']:
            if k != on[0]: continue
            q = a + 1.15 * t; x, y = S['path'](q); x2, y2 = S['path'](q + 1); r = math.atan2(y2 - y, x2 - x); X, Y = x - d * math.sin(r), y + d * math.cos(r); o.location = (X, Y, S['f'](X, Y) + .03 * math.sin(5.2 * t + p)); o.rotation_euler = (0, .02 * math.sin(2.6 * t + p), r)
    if 'rider' in on:
        for i, (o, m) in enumerate(S['PF']): q = -40 + 13 * t - i * 4.6; age = i / 26; x, y = S['path'](q); o.location = (x, y, S['f'](x, y) - .6); z = .25 + 1.15 * age ** .7; o.scale = (z, z, z); d = np.array(s['a'][0]) - (x, y, 0); o.rotation_euler = (math.pi / 2, 0, math.atan2(d[1], d[0]) + math.pi / 2); nd = m.node_tree.nodes; nd['DENS'].outputs[0].default_value = .60 * (1 - age) ** 1.3 * min(1, i / 2 + .5); nd['W2'].inputs['W'].default_value = .3 * t + i; nd['DRIFT'].inputs['Location'].default_value = (i * 1.7, -.03 * t, 0)
    e, q = camera_move(s, u)
    if tr: [p.__setitem__(1, p[1] + TY) for p in q]
    elif q[0][2] < 30: q[0][2] += S['f'](q[0][0], q[0][1])
    K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
