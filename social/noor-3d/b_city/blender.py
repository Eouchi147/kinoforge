"""The Wells of Badr, in the city of palms: the first mosque in white heat, the quiet street, the city from far away, the first light over its roofs, four houses of prayer with the same lamp, the road home, a small heap of fresh earth, an open door. The places of r_palms/blender.py under other light. No person, no shadow of one; metres."""
import importlib.util, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from kit3d import *
from lands import *
q = importlib.util.spec_from_file_location('palmscene', os.path.join(HERE, '..', 'r_palms', 'blender.py')); RP = importlib.util.module_from_spec(q); q.loader.exec_module(RP); V, NOON, LATE, DUSKH = RP.V, RP.NOON, RP.LATE, RP.DUSKH; SETTINGS = RP.SETTINGS; EACH = 10.; MW = (5.229, 5.985, 3.294); HY = 6000.
SHOTS = [
 V('city mosque', 'day', ((26, -31, 1.8), (35, -12, 2.2)), ((30, -27, 1.7), (35.5, -12, 2.0)), (30, 33), (40, 500, '#eee5d2', .92), toward=(.4, -.8), sun=7.5, height=1.5, sunc='#fff4e0', soft=.01),
 V('city', 'dawn', ((1.4, -40, 1.8), (-.6, 0, 2.2)), ((.5, -31, 1.8), (-.6, 0, 2.2)), (30, 32), (40, 500, '#d9c2a8', .9), toward=(.9, .5), sun=5, height=.4, sunc='#ffd2a2'),
 V('city', 'gold', ((-120, -190, 34), (10, 0, 2)), ((-96, -196, 30), (14, 0, 2)), (34, 37), (90, 1200, '#dcbf98', .85), toward=(-.9, -.1), sun=5, height=.2, sunc='#ffb878'),
 V('city', 'day', ((-.4, -52, 1.1), (.2, 0, 1.6)), ((-.4, -47, 1.0), (.2, 0, 1.5)), (44, 52), (16, 210, '#f0e6d2', .95), toward=(.5, -.6), sun=7.5, height=1.4, sunc='#fff4e0', soft=.01),
 V('city', 'line', ((-9, -30, 5.2), (2, 30, 7.6)), ((-7, -28, 5.4), (2, 30, 9.6)), (28, 28), (50, 700, '#46566e', .9), toward=(.1, 1), sun=1., height=.05, power=3.4),
 V('city', 'dawn', ((-7, -28, 5.4), (2, 30, 14)), ((-6.6, -27.6, 5.5), (2, 30, 15)), (28, 28), (50, 700, '#a99a98', .88), toward=(.1, 1), sun=2.6, height=.09),
 V('garden', 'gold', ((-4.6, -1.7, 1.15), (-1.2, .3, .95)), ((-.2, -1.8, 1.10), (3.2, .3, .9)), (30, 30), DUSKH, toward=(-.95, -.30), sun=5, height=.26, sunc='#ffc894'),
 V('houses', 'night', ((-26, -86, 9), (0, 14, 6)), ((22, -88, 9), (0, 14, 6)), (32, 34), (60, 900, '#1b3552', .9), moon=3.4, moonto=(-.6, .55, -.5), milky=MW),
 V('houses', 'night', ((0, -74, 7), (0, 14, 9)), ((0, -74, 7), (0, 14, 32)), (28, 26), (60, 900, '#1b3552', .9), moon=3.4, moonto=(-.6, .55, -.5), milky=MW),
 V('city', 'gold', ((6, -104, 2.0), (0, -20, 3.4)), ((3, -80, 1.9), (0, -10, 3.4)), (34, 38), (60, 600, '#e2c197', .88), toward=(-.85, .3), sun=5.5, height=.24, sunc='#ffbe84'),
 V('city grave', 'gold', ((60.2, -33.2, 1.15), (62.4, -29.6, .22)), ((61.0, -32.7, .98), (62.4, -29.6, .20)), (36, 40), (40, 500, '#dcbf98', .88), toward=(-.8, .55), sun=5, height=.24, sunc='#ffbe84'),
 V('city grave', 'dusk', ((63.9, -33.0, 1.0), (62.4, -29.4, .3)), ((64.6, -35.6, 1.7), (62.4, -29.4, 1.3)), (36, 31), (60, 700, '#586d86', .9), toward=(-.4, 1), sun=2.2, height=.09, moon=1.6, moonto=(.5, .6, -.5)),
 V('city homelight', 'dusk', ((66.6, -71.2, 1.5), (63.6, -64.2, 1.25)), ((65.9, -69.5, 1.45), (63.6, -64.2, 1.2)), (34, 38), (40, 500, '#4d6078', .9), toward=(.2, 1), sun=.8, height=.06, moon=2.0, moonto=(.55, .75, -.55))]
RP.SHOTS = SHOTS; DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    S = RP.build(bpy, ctx); K, G, M = S['K'], S['G'], bpy.data.materials; rng = np.random.default_rng(31); g = lambda k, *o: (G.setdefault(k, []).extend(x for x in o if x), o[0])[1]; hz = (60, 900, '#1b3552', .9); lm = K.mat('lampw', '#ffb35c', 1, emit=7); st = tile(K, 'hst', 'beige_wall_001', 2.6, '#cdb994', .9, 1.2); hd = ground(K, 'hgr', [('rocky_terrain_02', 22.)], '#a08c6a', hz); S['mats'].append(hd)
    # four houses of prayer on one hill: the same stone, the same size, one lamp in each door; nothing on them says whose they are
    hf = lambda x, y: 7 * np.exp(-((np.hypot(x * .55, y - 20)) / 34) ** 2) + 1.4 * (noise(x / 26, y / 26, 41, 5) - .5) + 120 * np.clip((y - 260) / 900, 0, 1) * noise(x / 420 + 2, y / 420, 42, 7, .5, ridge=True); g('houses', land(K, 'hill', hf, 2600., 4.6, 900, hd, loc=(0, HY, 0))); f = one(hf)
    for i, (x, y, a) in enumerate(((-33, 14, .18), (-11.5, 6, .06), (11, 7, -.05), (33, 15, -.2))):
        e = g('houses', K.empty('hp', (x, HY + y, f(x, y) - .3))); e.rotation_euler = (0, 0, -a); P = [(-1.05, 0)] + [(-1.05 * math.cos(q), 2.1 + 1.15 * math.sin(q)) for q in np.linspace(0, math.pi, 30)] + [(1.05, 0)]; loop = [(-5, 0), (-5, 5.6), (5, 5.6), (5, 0)] + P[::-1]; g('houses', K.flat('front', [loop], .7, .03, st, loc=(0, -4, 0), rot=(math.pi / 2, 0, 0), par=e), *[K.box('w', (.7, 8, 5.6), st, .03, loc=(s * 4.65, 0, 2.8), par=e) for s in (-1, 1)], K.box('w', (10, .7, 5.6), st, .03, loc=(0, 4, 2.8), par=e), K.box('roof', (10.5, 8.8, .5), st, .08, loc=(0, 0, 5.8), par=e), K.box('fl', (9, 8, .3), st, 0, loc=(0, 0, .2), par=e), K.lathe('lmp', [(0, 0), (.13, .05), (.2, .25), (.13, .45), (0, .5)], lm, 24, loc=(0, -1.0, 2.35), par=e), K.point((0, -1.2, 2.3), 520, '#ffab57', .2, par=e), K.box('step', (3.4, 1.6, .5), st, .04, loc=(0, -4.9, .1), par=e))
    tr = tree(K, 'olv', 6, K.mat('bk2', '#5b4c3d', .95, bump=(14, .9, .03), haze=hz), K.mat('lf2', '#6b7750', .6, haze=hz), h=1.7, r0=.3, leaves=20000, size=.055); S['mats'] += [M['bk2'], M['lf2']]
    for i in range(40): x, y = rng.uniform(-75, 75), rng.uniform(-22, 44); (abs(x) < 44 and -6 < y < 24) or setattr(g('houses', K.add('ol', tr, loc=(x, HY + y, f(x, y) - .1), rot=(0, 0, rng.uniform(0, 6)))), 'scale', (rng.uniform(1., 1.6),) * 3)
    # a small heap of fresh earth, a branch of palm on it, two plain stones
    gx, gy = np.meshgrid(np.linspace(-1.9, 1.9, 420), np.linspace(-1.5, 1.5, 340)); h = .24 * np.exp(-(np.abs(gx / .95) ** 3.2 + np.abs(gy / .42) ** 2.6)); h = h * (1 + .35 * (noise(gx * 7, gy * 7, 51, 5) - .5)) + .035 * noise(gx * 16, gy * 16, 52, 4, ridge=True) * np.clip(h / .05, 0, 1) - .03 * np.clip(np.hypot(gx / 1.7, gy / 1.3) - .55, 0, 1); g('grave', K.grid('earth', gx, gy, h + .012, ground(K, 'earth', [('rocky_terrain_02', 1.6), ('sandy_gravel', .7)], '#c09468'), loc=(62.4, -29.6, 0), rot=(0, 0, .25)))
    m = prop(K, 'namaqualand_boulder_05')
    if m:
        for s in (-1, 1): q = .30 / max(m['size']); o = g('grave', K.add('gs', m, loc=(62.4 + s * 1.12 * math.cos(.25), -29.6 + s * 1.12 * math.sin(.25), .02), rot=(1.2, .1, .4 * s))); o.scale = (q,) * 3
    v, fa = [], []; r = np.random.default_rng(7); rb = lambda t: (-.75 + 1.5 * t, .10 * math.sin(2.4 * t), .27 + .05 * math.sin(math.pi * t) - .20 * t ** 3)
    for i in range(64):
        t = .06 + .94 * i / 64; p, p2 = np.array(rb(t)), np.array(rb(min(1, t + .01)))
        for s in (-1, 1): L = .34 * math.sin(math.pi * (.10 + .80 * t)) + .04; d = np.array((.55, s * .80, .10 + r.normal(0, .08))); d /= np.linalg.norm(d); n = len(v); w = np.array((.008, 0, .003)); v += [tuple(p - w), tuple(p + w), tuple(p + d * L * .55 + w * .8 + (0, 0, .015)), tuple(p + d * L - (0, 0, .07 * L * 4)), tuple(p + d * L * .55 - w * .8 + (0, 0, .015))]; fa.append((n, n + 1, n + 2, n + 3, n + 4))
    me = K.D.meshes.new('branch'); me.from_pydata(v, [], fa); me.materials.append(M['leaf']); me.update(); g('grave', K.add('branch', me, loc=(62.4, -29.6, .02), rot=(0, 0, .55))); c = K.D.curves.new('rib', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .007; sp = c.splines.new('POLY'); sp.points.add(29); [setattr(sp.points[i], 'co', (*rb(i / 29), 1)) for i in range(30)]; c.materials.append(M['dry']); g('grave', K.add('rib', c, loc=(62.4, -29.6, .02), rot=(0, 0, .55)))
    # an open door with a warm room behind it
    wl = M.get('clay') or st; ad = M['adobe']; e = g('homelight', K.empty('hm', (63.6, -64.2, 0))); e.rotation_euler = (0, 0, .42); loop = [(-3.2, 0), (-3.2, 3.5), (2.6, 3.5), (2.6, 0), (.52, 0), (.52, 2.05), (-.52, 2.05), (-.52, 0)]; g('homelight', K.flat('wall', [loop], .5, .04, ad, rot=(math.pi / 2, 0, 0), par=e), K.box('b', (5.8, .3, 3.5), ad, .02, loc=(-.3, 3.2, 1.75), par=e), *[K.box('s', (.4, 3.4, 3.5), ad, .02, loc=(x, 1.7, 1.75), par=e) for x in (-3.0, 2.4)], K.box('r', (6, 3.8, .3), ad, .05, loc=(-.3, 1.6, 3.5), par=e), K.box('lt', (1.5, .62, .16), M['trunk'], .02, loc=(0, 0, 2.12), par=e), K.point((-.9, 1.9, 1.5), 42, '#ffab57', .08, par=e), K.point((.4, 2.4, .9), 10, '#ffab57', .1, par=e)); dv = g('homelight', K.empty('dv', (.50, .16, 0), par=e)); dv.rotation_euler = (0, 0, -1.9)
    for i in range(5): g('homelight', K.box('pl', (.198, .045, 1.98), M['trunk'], .008, loc=(-.10 - .2 * i, 0, 1.01), par=dv))
    for z in (.4, 1.6): g('homelight', K.box('bt', (.96, .03, .12), M['trunk'], .008, loc=(-.5, -.035, z), par=dv))
    return S
def shot(S, n, u):
    RP.shot(S, n, u)
    if 'houses' in SHOTS[n]['on']:
        S['cam'].location.y += HY
        for o in S['H'].stars: o.location = (0, HY, 0)
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
