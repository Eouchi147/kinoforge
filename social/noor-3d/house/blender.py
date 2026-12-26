"""One small clay house, for twenty five moments of The Cave: the same room, its things and its light change. The world stands still in a shot (keys.py, between.py). No person, no shadow of one.
SHOTS[n]: what is in the room, the light, where the camera goes from and to."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from drape import drape
SETTINGS = {'samples': 64, 'look': 'AgX - Medium High Contrast', 'exposure': .85, 'max_bounces': 6}; DURATION = 250.; EACH = 10.; STEP = {5: 12, 6: 6, 7: 4, 9: 6, 15: 6, 23: 6}  # test time: shot n starts at n * 10 s
# light: lamp power, window sky, sun through (door, window), colour of the sky
NIGHT, DAWN, DAY, GOLD, WARM, STAR = dict(lamp=22, sky=.25, sun=0, col='#23406e'), dict(lamp=0, sky=1.3, sun=1.2, col='#8fa9c9', sunc='#ffc08a'), dict(lamp=0, sky=2.2, sun=9, col='#bcd3ee', sunc='#fff0d8'), dict(lamp=1, sky=1.2, sun=8, col='#a9b8cf', sunc='#ffb163'), dict(lamp=60, sky=.25, sun=0, col='#23406e'), dict(lamp=0, sky=.35, sun=0, col='#2a4a80')
def V(things, light, a, b, lens=(34, 36), door=.0, up=None, key=None): return dict(things=things.split(), light=light, a=a, b=b, lens=lens, door=door, up=up, key=key)  # key: (from, to, power, size, colour), a soft light of its own
W_, C_, S_ = '#ff9d4a', '#6f97d6', '#ffc889'  # warm, moon, low sun
SHOTS = [
 V('doll lamp', dict(NIGHT, lamp=9), ((.62, -.55, .34), (.16, .5, .05)), ((.42, -.12, .22), (.14, .5, .045)), (42, 46)),
 V('doll2 milk', DAY, ((-.55, 1.15, .26), (-.98, 1.92, .06)), ((.0, .55, .5), (-1.0, 2.0, .28)), (38, 34), door=1.4),
 V('cradle shawl', DAWN, ((-.35, -.5, 1.0), (.95, 1.35, .5)), ((.05, -.6, .95), (.95, 1.35, .48))),
 V('cradle shawl', dict(DAWN, sun=6), ((.15, -.35, 1.15), (.90, .98, .16)), ((.42, -.02, 1.04), (.90, .98, .12)), (35, 38)),
 V('pot bowls lamp', NIGHT, ((-1.0, -1.15, .75), (0, .35, .08)), ((.75, -1.2, .7), (0, .35, .08)), (32, 34)),
 V('shelf', GOLD, ((.1, -.55, 1.35), (1.98, .25, 1.52)), ((.65, -.25, 1.38), (1.98, .25, 1.51)), (40, 44), key=((-1.2, -1.6, 2.2), (1.9, .25, 1.35), 60, .12, S_)),
 V('gold lamp2', NIGHT, ((-.55, -.5, 1.2), (-1.98, .2, 1.12)), ((-1.0, -.15, 1.16), (-1.98, .2, 1.1)), (40, 44), key=((.2, -.9, 1.9), (-2, .2, 1.1), 5, .5, W_)),
 V('table cups lamp3', NIGHT, ((-.95, -.75, 1.15), (.1, .45, .45)), ((.95, -.7, 1.1), (.1, .45, .45)), (34, 34)),
 V('lampdoor', dict(NIGHT, lamp=34), ((.28, -.62, 1.05), (-1.05, 2.4, .50)), ((.16, -.44, 1.05), (-1.08, 2.4, .47)), (33, 34), door=.6, key=((1.2, .2, 2.2), (-1.0, 2.4, .9), 5, .6, C_)),
 V('table two lamp3', NIGHT, ((-.35, -.35, .78), (.12, .5, .47)), ((-.12, -.12, .7), (.12, .5, .47)), (46, 50)),
 V('sandals lampfloor', dict(NIGHT, lamp=30), ((-.75, 1.35, .24), (-1.05, 2.05, .03)), ((-.55, 1.0, .42), (-1.03, 2.1, .1)), (38, 32), key=((.2, .9, 1.4), (-1.0, 2.1, .0), 4, .4, W_)),
 V('sandals lampfloor', GOLD, ((-.1, .45, .66), (-.97, 2.12, .10)), ((-.5, 1.1, .46), (-.97, 2.05, -.02)), (34, 38), door=1.5),
 V('bag lampdoor', NIGHT, ((-.1, .55, .5), (-1.55, 2.0, .2)), ((-.5, 1.0, .42), (-1.55, 2.05, .2)), (38, 42), door=.25, key=((-.2, .6, 1.4), (-1.6, 2.0, .2), 3, .4, W_)),
 V('cloak lamp', NIGHT, ((.75, -1.1, .9), (-.35, 1.2, .4)), ((.4, -.5, .6), (-.2, .9, .18)), (32, 36), door=.9),
 V('cloak lamp two2', NIGHT, ((-.9, -.75, .55), (0, .55, .14)), ((.15, -.95, .5), (0, .55, .14)), (40, 42)),
 V('lamp', dict(NIGHT, lamp=6), ((.3, -.15, .30), (.37, .55, .015)), ((.32, .08, .25), (.37, .55, .022)), (46, 52)),
 V('cloak lamp', WARM, ((-.9, -1.2, .8), (.1, .7, .3)), ((.5, -1.35, .85), (.1, .7, .35)), (32, 32), up=(12, 70)),
 V('cloak lamp shelf two2', dict(WARM, lamp=75), ((.0, -.9, .8), (.0, 1.4, .6)), ((.0, -2.2, 1.2), (.0, 1.4, .8)), (28, 24)),
 V('lampwin outside', dict(WARM, lamp=2), ((2.3, 6.4, 1.3), (1.1, 2.6, 1.42)), ((1.7, 4.6, 1.4), (1.1, 2.6, 1.42)), (40, 46)),
 V('cloak', DAY, ((.8, -1.5, .7), (-.7, 1.5, .5)), ((.35, -.7, .75), (-.85, 1.9, .7)), (30, 30), door=1.5),
 V('', STAR, ((.2, -1.6, 1.0), (1.05, 2.5, 1.45)), ((.55, -.6, 1.15), (1.05, 2.5, 1.5)), (30, 36)),
 V('cradle shawl milk pot', dict(DAY, sun=12), ((.4, -.3, .9), (.5, 1.4, .3)), ((-.2, -1.5, 1.2), (.3, 1.4, .5)), (32, 28), door=1.5),
 V('bread', DAY, ((.1, .1, .65), (-1.0, 2.45, .24)), ((-.36, .85, .54), (-1.0, 2.6, .30)), (34, 40), door=1.55),
 V('table goldt silk lamp4', NIGHT, ((-.8, -.85, .95), (.15, .5, .5)), ((-.35, -.45, .8), (.2, .5, .5)), (36, 42)),
 V('cradle shawl lamp', dict(NIGHT, lamp=16), ((-.55, -.75, .95), (.70, .86, .03)), ((-.2, -.42, .84), (.75, .88, .03)), (34, 37))]
def fold(K, g, wool):
    """The cloak, folded by careful hands and laid on a mat. Never a heap: a heap of cloth reads as somebody lying under it."""
    path = []; h, w, n = .021, .15, 7
    for k in range(n):  # layer after layer, the cloth turning back at each side
        s = 1 if k % 2 == 0 else -1; m = w - .004 * k + .006 * math.sin(k * 2.3); path += [(s * x, k * h) for x in np.linspace(-m, m, 26)]
        if k < n - 1: path += [(s * (m + .5 * h * math.sin(a)), k * h + .5 * h * (1 - math.cos(a))) for a in np.linspace(.35, math.pi - .35, 7)]
    P = np.array(path); V = np.linspace(-.21, .21, 60); Y, X = np.meshgrid(P[:, 0], V); Z = np.meshgrid(P[:, 1], V)[0]; q = np.arange(len(P)) * .11; Q, R = np.meshgrid(q, V * 9)
    Z = Z * (1 + .10 * (noise(X * 5 + 3, Y * 5 + 3, 4, 3) - .5)) - .012 * (np.abs(X) / .21) ** 6 * (Z > .04) + .02 + .006 * (noise(Q, R, 11, 3) - .5); X = X * (1 + .02 * np.sin(Q * 1.7)) ; o = K.grid('fold', X, Y, Z, wool, loc=(-.32, .86, .002), rot=(0, 0, .42)); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .0125; m.offset = 0
    mat = tile(K, 'reed', 'rough_linen', .3, '#b8945e', rough=.9, bump=2.2); A, B = np.meshgrid(np.linspace(-.42, .42, 160), np.linspace(-.3, .3, 120)); r = K.grid('mat', A, B, .012 + .0022 * np.sin(B * 330) + .006 * (noise(A * 4, B * 4, 2, 3) - .5), mat, loc=(-.32, .86, 0), rot=(0, 0, .36)); g('cloak', o, r)
def build(bpy, ctx):
    K = Kit(bpy); G = {}; rng = np.random.default_rng(3); W = K.world('#23406e', .1)
    def g(name, *obs):  # things that come and go together
        G.setdefault(name, []).extend(o for o in obs if o); return obs[0] if obs else None
    clay = tile(K, 'wall', 'clay_plaster', 1.6, '#d9b48c', bump=1.6); earth = tile(K, 'earth', 'sandy_gravel', 1.8, '#a98562', bump=.35, sat=.7); wood = tile(K, 'wood', 'wood_table_worn', .9, '#8f6a48', bump=1.2); dark = tile(K, 'beam', 'wood_table_worn', .7, '#5c4330', bump=1.8); linen = tile(K, 'linen', 'rough_linen', .22, '#e9dcc3', rough=.95); wool = tile(K, 'wool', 'rough_linen', .16, '#8a5a3a', rough=.98, bump=1.6); red = tile(K, 'red', 'rough_linen', .2, '#a8452e', rough=.95); pot = K.mat('pot', '#a4643f', .75, bump=(18, .3, .006)); pale = K.mat('pale', '#c99a6b', .7, bump=(22, .25, .004)); leather = K.mat('leather', '#7a4b2b', .62, bump=(70, .35, .002))
    # the room: thick walls of clay, never quite straight; door and window are real openings
    def wall(name, x0, x1, z0, z1, holes, at, flip, thick=.34):
        n = lambda a, b, s: .045 * (noise(a * 1.1, b * 1.1, s, 5) - .5) + .012 * (noise(a * 7, b * 7, s + 1, 3) - .5); cx = sorted({x0, x1, *[v for h in holes for v in h[:2]]}); cz = sorted({z0, z1, *[v for h in holes for v in h[2:]]})
        def line(c): return np.concatenate([np.linspace(a, b, max(3, int((b - a) / .03)), endpoint=False) for a, b in zip(c, c[1:])] + [[c[-1]]])
        ax, az = line(cx), line(cz); X, Z = np.meshgrid(ax, az); D = n(X + at[0] * 3, Z + at[1] * 5, 5 + int(flip)); inn = np.stack([X, D, Z], -1).reshape(-1, 3); ou = inn + (0, thick, 0); w = len(ax); f = []; L = len(inn); solid = np.ones((len(az) - 1, w - 1), bool)
        for h in holes: solid[np.ix_((az[:-1] >= h[2] - 1e-6) & (az[1:] <= h[3] + 1e-6), (ax[:-1] >= h[0] - 1e-6) & (ax[1:] <= h[1] + 1e-6))] = False
        for j in range(len(az) - 1):
            for i in range(w - 1):
                if not solid[j, i]: continue
                a = j * w + i; f += [(a, a + 1, a + w + 1, a + w), (L + a, L + a + w, L + a + w + 1, L + a + 1)]
                for dj, di, p, q in ((0, -1, a, a + w), (0, 1, a + 1, a + w + 1), (-1, 0, a, a + 1), (1, 0, a + w, a + w + 1)):
                    jj, ii = j + dj, i + di
                    if not (0 <= jj < len(az) - 1 and 0 <= ii < w - 1 and solid[jj, ii]): f.append((p, q, L + q, L + p))
        o = K.mesh(name, np.concatenate([inn, ou]), f, clay); o.location = (at[0], at[1], 0); o.rotation_euler = (0, 0, flip); m = o.modifiers.new('b', 'EDGE_SPLIT'); m.split_angle = math.radians(50); return o
    wall('back', -2.1, 2.1, 0, 2.6, [(-1.42, -.62, 0, 1.92), (.78, 1.34, 1.12, 1.78)], (0, 2.5), 0); wall('right', -2.8, 2.8, 0, 2.6, [], (2.0, 0), -math.pi / 2); nich = [(-.02, .42, .95, 1.42)]; wall('left', -2.8, 2.8, 0, 2.6, nich, (-2.0, 0), math.pi / 2); K.box('nb', (.06, .7, .7), clay, 0, loc=(-2.27, .2, 1.18)); wall('front', -2.1, 2.1, 0, 2.6, [], (0, -2.6), math.pi)
    X, Y = np.meshgrid(np.linspace(-9, 9, 420), np.linspace(-3, 14, 420)); K.grid('floor', X, Y, .007 * (noise(X * 1.3, Y * 1.3, 8, 5) - .5), earth); K.box('roof', (4.8, 6, .16), clay, 0, loc=(0, 0, 2.72))
    for i in range(9): o = K.lathe('beam', [(0, 0), (.07, 0), (.062, 2.4), (.066, 4.6), (0, 4.6)], dark, 24, loc=(-2.3, -2.3 + i * .6, 2.54 + rng.uniform(-.01, .01)), rot=(0, math.pi / 2, 0)); o.rotation_euler.x = rng.uniform(0, 6)
    X, Y = np.meshgrid(np.linspace(-14, 14, 200), np.linspace(9.5, 16, 60)); g('outer', K.box('across', (16, .4, 2.7), clay, .05, loc=(1.5, 9.4, 1.3)))
    # door of planks, on its hinge
    door = K.empty('door', (-1.42, 2.62, 0)); 
    for i in range(5): K.box('plank', (.153, .04, 1.86), wood, .006, loc=(.08 + i * .158, 0, .95), par=door)
    for z in (.4, 1.5): K.box('bar', (.76, .035, .11), dark, .008, loc=(.4, -.035, z), par=door)
    # lamps: small clay oil lamps, one flame each
    LP = {}
    def lamp(key, p, s=1.):
        x, y, z = p; b = K.lathe('lamp', [(0, 0), (.036, 0), (.058, .016), (.06, .03), (.034, .042), (.018, .042), (0, .03)], pot, 48, loc=p); sp = K.lathe('spout', [(.017, 0), (.014, .045), (.009, .05), (0, .05)], pot, 20, loc=(x + .045, y, z + .024), rot=(0, 1.25, 0)); m = K.mat('flame' + key, '#ff9d3c', 1, emit=26); v = [(.0001, 0), (.0062, .006), (.0074, .013), (.0052, .024), (.002, .036), (0, .042)]; f = K.lathe('flame', v, m, 20, loc=(x + .094, y, z + .036)); f.visible_shadow = f.visible_diffuse = False; q = K.point((x + .10, y, z + .10), 1, '#ffb978', .03); g(key, b, sp, f, q); LP.setdefault(key, []).append((q, f, s))
    lamp('lamp', (.35, .55, .004)); lamp('lamp2', (-1.9, -.12, .955), .35); lamp('lamp3', (.41, .66, .413)); lamp('lamp4', (-.19, .53, .413)); lamp('lampdoor', (-1.5, 1.35, .004), .9); lamp('lampwin', (1.12, 2.62, 1.13), 1.); lamp('lampfloor', (-1.52, 2.20, .004), .34)
    g('lamp2', K.box('ledge', (.26, .24, .03), wood, .006, loc=(-1.97, -.10, .938)), *[K.box('peg', (.18, .03, .05), dark, .006, loc=(-1.99, -.10 + d, .90), rot=(0, .5, 0)) for d in (-.07, .07)])  # the lamp by the bags stands on a small shelf
    e = K.empty('near15', (.35, .55, .004)); e.scale = (1.315,) * 3; g('near15', *K.siraj(par=e))  # seen from near (shot 15) the lamp is a real one: a pinched bowl with oil in it
    near = K.flame('flamenear', core=7); near.hide_render = True; fl_ = (LP['lamp'][0][1], LP['lamp'][0][1].data, near.data)
    bowl = lambda s=1.: [(0, 0), (.045 * s, 0), (.05 * s, .008), (.10 * s, .05), (.115 * s, .075), (.108 * s, .076), (.092 * s, .052), (.04 * s, .014), (0, .012)]
    cup = [(0, 0), (.024, 0), (.032, .02), (.034, .06), (.037, .075), (.033, .076), (.029, .058), (.026, .02), (0, .01)]; disc = lambda r, z: [(0, z), (r, z)]; milk = K.mat('milk', '#f6efe0', .25); water = K.mat('water', '#27323a', .04)
    B = lambda k, x, y, z=.004, s=1., m=pot, fill=None: g(k, K.lathe('bowl', bowl(s), m, 72, loc=(x, y, z)), fill and K.lathe('fill', disc(.098 * s, .06), fill, 48, loc=(x, y, z)))
    B('milk', -.72, 1.82, m=pale, fill=milk)
    # many bowls around one pot
    g('pot', K.lathe('pot', [(0, 0), (.1, 0), (.19, .07), (.215, .15), (.18, .235), (.135, .265), (.15, .295), (.138, .297), (.122, .265), (.17, .22), (.19, .15), (0, .05)], K.mat('sooty', '#4a3428', .85, bump=(16, .35, .006)), 96, loc=(0, .35, .004)))
    for i in (1, 2, 3, 4, 5, 6, 7, 8): a = i / 9 * 6.283 + .55; B('bowls', .48 * math.cos(a), .35 + .46 * math.sin(a), s=rng.uniform(.72, .95), m=(pot, pale)[i % 2])
    # a low table; cups, water, gold
    rt = K.lathe('table', [(0, .37), (.40, .37), (.425, .378), (.43, .395), (.42, .412), (0, .412)], wood, 96, loc=(.15, .5, 0)); g('table', rt, *[K.lathe('leg', [(0, 0), (.028, 0), (.036, .2), (.03, .38), (0, .38)], dark, 24, loc=(.15 + .27 * math.cos(a), .5 + .27 * math.sin(a), 0)) for a in (.6, 2.7, 4.8)])
    B('cups', .12, .48, .413, 1.15, pale, water); 
    for i in range(1, 8): a = i / 8 * 6.283 + .4; g('cups', K.lathe('cup', cup, (pot, pale)[i % 2], 48, loc=(.15 + .29 * math.cos(a), .5 + .29 * math.sin(a), .413)))
    for k, z, y0 in (('two', .413, .44), ('two2', .004, .28)):
        for x in (.06, .19): g(k, K.lathe('cup', cup, pale if x < .1 else pot, 48, loc=(x if k == 'two' else x - .35, y0 + (.03 if x > .1 else 0), z)))
    def soft(o): o.modifiers.clear(); q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 2; return o
    def pouch(k, p, s, tie):  # a small bag, tied at the neck, each with its own thread
        o = K.lathe('pouch', [(0, 0), (.05, .002), (.066, .025), (.062, .055), (.035, .085), (.017, .097), (.022, .108), (.036, .128), (.03, .128), (.0, .105)], leather, 72, loc=p); me = o.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = np.arctan2(v[:, 1], v[:, 0]); q = 1 + .09 * np.sin(a * 9 + s * 30) * np.clip((v[:, 2] - .03) / .06, 0, 1) + .12 * (noise(np.cos(a) * 1.5 + 3 + s * 9, np.sin(a) * 1.5 + v[:, 2] * 14 + 3, 4, 3) - .5); v[:, :2] *= q[:, None]; me.vertices.foreach_set('co', (v * s).reshape(-1)); me.update(); t = K.lathe('thread', [(.0185, .092), (.0225, .096), (.0185, .101)], K.mat('th' + tie, tie, .8), 32, loc=p); t.scale = (s,) * 3; g(k, soft(o), t); return o
    for i, c in enumerate(('#b5382a', '#2f6b8a', '#d9a441', '#4c7a44', '#e6dcc8', '#7a3b6b')): pouch('gold', (-2.12 + .0 + .10 * (i % 2), .03 + .15 * (i // 2) + rng.uniform(-.01, .01), .955), (.95, 1.1, .85)[i % 3], c)
    for i, c in enumerate(('#b5382a', '#2f6b8a', '#d9a441', '#4c7a44')): pouch('goldt', (-.02 + .13 * i, .36 + .10 * (i % 2), .413), 1.1, c)
    coin = K.mat('coin', '#e0a83a', .28, 1, bump=(60, .2, .001))
    for i in range(46): o = K.lathe('coin', [(0, 0), (.0105, 0), (.011, .0006), (.0105, .0013), (0, .0013)], coin, 24, loc=(.14 + rng.normal(0, .05), .66 + rng.normal(0, .035), .4135 + max(0, .012 - i * .0002) * rng.random()), rot=(rng.normal(0, .15), rng.normal(0, .15), 0)); g('goldt', o)
    # shelf with one closed book
    g('shelf', K.box('shelf', (.26, .95, .035), dark, .006, loc=(1.86, .25, 1.24)), K.box('pages', (.13, .185, .034), K.mat('pages', '#e8d9b5', .9, bump=(200, .3, .001)), .002, loc=(1.835, .22, 1.281), rot=(0, 0, .12)), K.lathe('jarl', [(0, 0), (.05, 0), (.07, .06), (.05, .12), (.03, .135), (.036, .155), (0, .15)], pot, 64, loc=(1.86, .56, 1.258)))
    for z in (1.262, 1.3): g('shelf', K.box('cover', (.14, .195, .006), leather, .002, loc=(1.835, .22, z), rot=(0, 0, .12)))
    dm = K.mat('dust', '#ffe6bd', 1, emit=.06)
    for i in range(140): g('dust', K.lathe('d', [(0, -.0009), (.0009, 0), (0, .0009)], dm, 6, loc=(rng.uniform(.6, 1.9), rng.uniform(-.4, .9), rng.uniform(1.0, 1.9))))
    # small sandals by the door, four pairs, each a size
    def sandal(p, s, a, k='sandals'):
        t = np.linspace(0, 6.283, 48, endpoint=False); L = [((.034 + .006 * math.sin(q)) * math.cos(q) * (1 + .12 * math.sin(q)), .1 * math.sin(q)) for q in t]; e = K.empty('sandal', p); e.scale = (s,) * 3; e.rotation_euler = (0, 0, a); so = K.flat('sole', [L], .009, .0015, leather, loc=(0, 0, .007), par=e)
        for y, h in ((.028, .030), (-.035, .034)):
            c = K.D.curves.new('strap', 'CURVE'); c.dimensions = '3D'; c.extrude = .0085; c.bevel_depth = .0012; sp = c.splines.new('NURBS'); pts = [(-.034, y, .008), (-.034, y, h), (0, y + .006, h * 1.25), (.034, y, h), (.034, y, .008)]; sp.points.add(4)
            for q, w in zip(sp.points, pts): q.co = (*w, 1)
            sp.use_endpoint_u = True; sp.order_u = 3; K.add('strap', c, leather, par=e)
        g(k, e, *e.children)
    for i, (x, s) in enumerate(((-1.28, 1.15), (-1.09, 1.0), (-.92, .84), (-.78, .66))):
        for d in (-1, 1): sandal((x + d * .038 * s, 2.02 + rng.uniform(-.012, .012), .006), s, rng.uniform(-.1, .1) + d * .06)
    # one very small pair, and a string of clay beads: a little girl's things
    for k, x, y, a in (('doll', .10, .46, 1.1), ('doll2', -1.08, 1.84, .5)):
        for d in (-1, 1): sandal((x + d * .032 * math.cos(a) * .9, y + d * .032 * math.sin(a) * .9 + d * .008, .005), .62, a + d * .12 - (.5 if d > 0 else 0), k)
        for i in range(26): t = i / 26 * 6.283; q = .038 + .006 * math.sin(3 * t + 1); g(k, K.lathe('bead', [(0, -.0052), (.0042, -.0032), (.0056, 0), (.0042, .0032), (0, .0052)], K.mat('bead%d' % (i % 4), ('#c8452f', '#2f8a96', '#e2b04a', '#efe4cd')[i % 4], .35), 16, loc=(x - .13 + q * 1.35 * math.cos(t), y - .015 + q * math.sin(t), .009), rot=(math.pi / 2, 0, t)))
    floor = K.box('fl', (4, 5, .1), None, 0, loc=(0, 0, -.044)); floor.hide_render = True; bump = lambda *a, **k: g('_hid', K.box('u', *a, bevel=.03, **k))
    # cradle of woven reed, the cloth inside; bed; cloak; silk; rug; bag; bread
    bk = prop(K, 'wicker_basket_01')
    if bk: s = .95 / max(bk['size']); o = K.add('cradle', bk, loc=(.92, 1.05, .015), rot=(0, 0, .5)); o.scale = (s, s, s * .8); g('cradle', o); hz = bk['size'][2] * s * .8
    else: hz = .3
    pad = bump((.52, .34, .12), loc=(.92, 1.05, hz * .62), rot=(0, 0, .5)); g('shawl', drape(K, 'shawl', (.62, .5), (.92, 1.05, hz * .62 + .16), [pad], linen, .5, 80, 30, crumple=.05), drape(K, 'edge', (.34, .75), (.62, .80, hz + .12), [pad], wool, -.6, 70, 40, crumple=.03))
    # the bed: not in The Cave any more, but the rooms of The Road are built on it
    m = bump((.95, .5, .13), loc=(.55, 1.05, .07), rot=(0, 0, .1)); m2 = bump((.26, .3, .1), loc=(.2, 1.03, .17), rot=(0, 0, .1)); g('bed', drape(K, 'sheet', (1.35, .85), (.55, 1.05, .3), [m, m2, floor], linen, .1, 100, 40, crumple=.02), cv := drape(K, 'cover', (.8, .75), (.72, 1.05, .42), [m, m2, floor], wool, .15, 90, 45, crumple=.05, seed=4)); cv.location.z += .034; cv.scale = (1.0, 1.04, 1.0); cv.location.y -= .04
    fold(K, g, wool)
    g('silk', drape(K, 'silk', (.42, .7), (.40, .42, .55), [rt], K.mat('silkm', '#8c1f3c', .32, Sheen_Weight=.6), .5, 100, 45, stiff=1, crumple=.06, seed=3)); g('rug', drape(K, 'rug', (1.3, 1.9), (0, .1, .06), [floor], red, .05, 60, 12, crumple=.0))
    sk = K.lathe('sack', [(0, 0), (.13, .005), (.165, .06), (.16, .15), (.11, .235), (.045, .275), (.05, .30), (.085, .335), (.07, .335), (0, .28)], linen, 96, loc=(-1.62, 2.05, .01)); me = sk.data; v = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); a = np.arctan2(v[:, 1], v[:, 0]); v[:, :2] *= (1 + .07 * np.sin(a * 11) * np.clip((v[:, 2] - .1) / .15, 0, 1) + .22 * (noise(np.cos(a) * 1.6 + 4, np.sin(a) * 1.6 + v[:, 2] * 7 + 4, 9, 4) - .5))[:, None]; me.vertices.foreach_set('co', v.reshape(-1)); me.update(); g('bag', soft(sk), K.lathe('tie', [(.045, .262), (.056, .272), (.045, .283)], leather, 32, loc=(-1.62, 2.05, .01)))
    crust = K.mat('crust', '#c08a4e', .85, bump=(26, .6, .006)); fl = [(0, 0), (.10, .001), (.118, .012), (.105, .026), (.05, .034), (0, .033)]
    for i in range(3): g('bread', K.lathe('bread', fl, crust, 72, loc=((-1.0, -.985, -.86)[i], (2.62, 2.61, 2.55)[i], (.018, .050, .050)[i]), rot=((0, .015, .30)[i], (0, .01, .42)[i], i)))  # two in a pile, one leaning on them
    cx, cy = np.meshgrid(np.linspace(-.36, .36, 260), np.linspace(-.27, .27, 200)); cr = np.hypot(cx, cy); fo = np.clip((cr - .11) / .16, 0, 1); cz = .009 + fo * (.011 * np.abs(np.sin(cx * 17 + cy * 9 + 6 * noise(cx * 5, cy * 5, 61, 3))) ** 3 + .008 * noise(cx * 9, cy * 9, 62, 4)); ex, ey = cx + .025 * noise(cy * 6, cx * 2, 63, 3), cy + .02 * noise(cx * 6, cy * 2, 64, 3); c_, s_ = math.cos(.42), math.sin(.42)
    o = K.grid('bcl2', ex * c_ - ey * s_ - .97, ex * s_ + ey * c_ + 2.56, cz, linen); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .003; g('bread', o)  # a cloth lying on the ground, a little creased
    for o in G.pop('_hid'): o.hide_render = True
    area = K.area((1.06, 3.1, 1.6), (1.0, 1.0, .6), .6, 1, '#8fa9c9', .8); da = K.area((-1.02, 3.6, 1.3), (-.9, 0, .6), 1.0, 1, '#8fa9c9', 1.9); fill = K.area((.1, -.2, 2.35), (.1, .7, 0), 1.6, 1, '#ffc48f'); moon = K.area((1.06, 2.95, 2.0), (.2, .3, 0), .5, 1, '#7aa2e6'); key = K.area((0, 0, 2), (0, 0, 0), .5, 1); key.visible_camera = fill.visible_camera = moon.visible_camera = False; sun = K.sun((.28, -1, -.62), 1, '#ffd9a8', .012); star = K.lathe('star', [(0, -1), (1, 0), (0, 1)], K.mat('star', '#eaf1ff', 1, emit=40), 12, loc=(11.6, 60, 8.0)); star.scale = (.16,) * 3; g('star', star)
    sunrot = sun.rotation_euler.copy(); m = K.sun((-.7, -.4, -.6), 0); moonrot = m.rotation_euler.copy()
    return dict(fl_=fl_, sunrot=sunrot, moonrot=moonrot, K=K, cam=K.cam(35, 0), G=G, LP=LP, door=door, area=area, da=da, sun=sun, fill=fill, moon=moon, key=key, W=W)
def shot(S, n, u):
    K, s = S['K'], SHOTS[n]; L = s['light']; on = set(s['things']) | ({'star'} if L is STAR else set())
    if S.get('n') != n:
        S['n'] = n
        for k, obs in S['G'].items():
            for o in obs: o.hide_render = not (k in on or (k == 'outer' and s['door'] > .3))
        for o in S['G']['near15']: o.hide_render = n != 15
        if n == 15: S['G']['lamp'][0].hide_render = S['G']['lamp'][1].hide_render = True
        S['G']['lamp'][2].location.z = .004 + (.0495 if n == 15 else .036)
        S['door'].rotation_euler.z = s['door']; bg = S['W'].node_tree.nodes['Background']; bg.inputs[0].default_value = lin(L['col']); bg.inputs[1].default_value = L['sky']; o = 'outside' in on; S['sun'].data.energy = .9 if o else L['sun']; S['sun'].data.color = lin('#8fb0ea' if o else L.get('sunc', '#ffffff'))[:3]
        for a, k in ((S['area'], 60), (S['da'], 60 * min(1, s['door']))): a.data.energy = 0 if o else k * L['sky']; a.data.color = lin(L['col'])[:3]
    f, wide, close = S['fl_']; f.data = close if n == 15 else wide  # seen from near, the flame has an inside and an edge
    p = L['lamp'] if not s['up'] else mix(s['up'][0], s['up'][1], u)
    for k in S['LP']:
        for q, f, w in S['LP'][k]: q.data.energy = p * w; f.scale = (1, 1, .8 + .35 * min(1.6, p / 14))
    S['fill'].data.energy = .42 * p if L['lamp'] > 1 else 9 * L['sky']; S['moon'].data.energy = 26 if L['sun'] == 0 and 'outside' not in on else 0; k = s['key']; S['key'].data.energy = k[2] if k else 0
    if k: import mathutils; q = S['key']; q.location = k[0]; q.rotation_euler = (mathutils.Vector(k[1]) - mathutils.Vector(k[0])).to_track_quat('-Z', 'Y').to_euler(); q.data.size = k[3]; q.data.color = lin(k[4])[:3]
    S['sun'].rotation_euler = S['moonrot'] if 'outside' in on else S['sunrot']
    e = u * u * (3 - 2 * u) * .35 + u * .65; a, b = s['a'], s['b']; at = lambda i: tuple(mix(np.array(a[i], float), np.array(b[i], float), e)); K.look(S['cam'], at(0), at(1), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
