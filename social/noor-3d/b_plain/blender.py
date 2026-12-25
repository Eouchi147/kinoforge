"""The Wells of Badr, the place itself: a sandy valley between pale dunes and dark hills, its wells, one tree, two camps at night, the rain, the dawn, the dust of the day, the long evening, and the same plain today. The battle is dust and light only. No person, no shadow of one, no form in the light; metres."""
import importlib.util, math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import *
SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 4}; EACH = 10.; MW = (5.229, 5.985, 3.294)
def V(on, sky, a, b, lens=(30, 32), hz=(120, 2200, '#c9b79c', .88), **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, hz=hz, k=k)
NGT = (100, 1700, '#1b3552', .93); DSK = (120, 2200, '#6a7890', .9); EVN = (120, 2200, '#d2b48e', .88); DWN = (120, 2200, '#c6ac9c', .88); RN = (30, 700, '#24384c', .95)
MOON = dict(moon=4.2, moonto=(-.62, .55, -.50)); WELL, TREE, FIRE = (0., 0.), (-46., 30.), (38., -30.)
SHOTS = [
 V('', 'gold', ((-4.6, -6.0, 1.7), (.2, .4, .75)), ((-2.6, -5.2, 1.5), (.2, .4, .75)), (32, 36), EVN, toward=(-.8, -.5), sun=5, height=.34, sunc='#ffd7a4'),                       # 0 an old well
 V('fire', 'night', ((34.6, -36, 1.3), (38, -30, .5)), ((36.0, -34.6, 1.05), (38, -30, .45)), (32, 36), NGT, **MOON),                                                               # 1 a small fire, saddles around it
 V('fire', 'night', ((36.4, -31.9, .62), (38, -30, .34)), ((36.9, -32.2, .60), (38, -30, .34)), (40, 44), NGT, **MOON),
 V('fire sparks', 'night', ((37.2, -33.6, .8), (38, -30, 1.2)), ((37.2, -33.8, .8), (38, -26, 4.6)), (32, 28), NGT, milky=MW, **MOON),
 V('', 'dusk', ((-70, -170, 52), (30, 60, 0)), ((-30, -150, 40), (24, 60, 2)), (28, 31), DSK, toward=(.2, 1), sun=3, height=.13, moon=1.4, moonto=(.5, .6, -.6)),                    # 4 the valley
 V('camp', 'night', ((-30, 150, 9), (40, 330, 6)), ((-6, 158, 10), (50, 330, 6)), (30, 32), NGT, **MOON),                                                                          # 5 the great camp
 V('fire few', 'night', ((12, -66, 5.5), (46, -10, 1.0)), ((20, -64, 5.0), (46, -10, 1.2)), (32, 34), NGT, **MOON),                                                                 # 6 the small one
 V('', 'night', ((0, -60, 2), (-120, 200, 92)), ((0, -60, 2), (-120, 200, 98)), (26, 27), NGT, moon=3., moonto=(-.62, .55, -.50), over='clouds'),                                   # 7 clouds
 V('embers', 'night', ((36.5, -31.7, .60), (38, -30, .14)), ((37.0, -31.1, .44), (38, -30, .12)), (40, 46), NGT, moon=1.6, moonto=(-.6, .5, -.5)),                                   # 8 embers
 V('drops', 'night', ((58.0, -31.2, .42), (58.1, -29.9, .0)), ((58.0, -31.0, .36), (58.1, -29.9, .02)), (40, 42), RN, moon=6, moonto=(.2, -.8, -.45)),                                      # 9 rain on sand, close
 V('wetcamp', 'cloud', ((41.5, -26.5, 1.25), (45.2, -21.6, .85)), ((42.3, -26.3, 1.2), (45.3, -21.6, .95)), (36, 38), RN, sun=0, power=.55, moon=11, moonto=(.35, .55, -.45), wet=1, over='rain'),        # 10 rain on a tent
 V('', 'cloud', ((-60, -150, 34), (10, 80, 2)), ((-54, -148, 34), (12, 80, 2)), (28, 29), (60, 900, '#33475a', .96), sun=0, power=.22, moon=2.6, moonto=(.3, -.8, -.5), wet=1, over='rain'),        # 11 rain on the valley
 V('', 'night', ((-66, 4, 2.2), (-45, 31, 2.6)), ((-61, 11, 2.0), (-45, 31, 2.7)), (32, 34), NGT, moon=5, moonto=(.62, .55, -.50), milky=MW, wet=1),                                    # 12 one tree
 V('', 'night', ((-40, 21, 1.4), (-46.4, 31, 3.0)), ((-43, 20.4, 1.4), (-46.2, 31, 3.3)), (30, 31), NGT, moon=5, moonto=(-.3, .8, -.55), milky=MW, wet=1),
 V('', 'night', ((-47.4, 27.9, .9), (-45.6, 30.4, 5.2)), ((-47.0, 28.2, 1.0), (-45.4, 30.4, 5.8)), (24, 25), NGT, moon=5, moonto=(.5, .5, -.65), milky=MW, wet=1),
 V('fallen', 'night', ((-44.2, 26.6, 1.0), (-45.2, 28.9, .06)), ((-44.7, 27.2, .78), (-45.2, 28.9, .06)), (36, 40), NGT, moon=5.6, moonto=(.5, .7, -.50), wet=1),                      # 15 the cloak
 V('folded', 'night', ((-46.6, 26.7, .85), (-45.0, 28.9, .08)), ((-45.9, 27.0, .75), (-45.0, 28.9, .08)), (38, 42), NGT, moon=5.6, moonto=(.5, .7, -.50), wet=1),
 V('', 'line', ((-49, 19.6, 1.5), (-46, 31, 2.8)), ((-51, 14.2, 1.7), (-46, 31, 3.0)), (32, 30), DSK, toward=(.12, 1), sun=1.4, height=.05, moon=1.2, moonto=(.5, .5, -.5), power=1.7, wet=.7),         # 17 first line of light
 V('', 'dawn', ((-160, -420, 330), (20, 60, 0)), ((-90, -400, 300), (20, 60, 0)), (30, 32), (300, 2600, '#c6ac9c', .85), toward=(.9, .35), sun=5, height=.16, wet=.5),                      # 18 from a great height
 V('drawn', 'dawn', ((90, -24, 1.5), (91.5, 10, .2)), ((90.4, -14, 1.3), (91.6, 24, .4)), (28, 31), DWN, toward=(.95, .2), sun=5.5, height=.15, sunc='#ffc48c'),                           # 19 one straight line
 V('', 'gold', ((60, -120, 3), (60, 100, 6)), ((60, -116, 3), (60, 100, 62)), (22, 20), EVN, toward=(0, 1), sun=4, height=.13, glow=1.4),                                              # 20 the sky opens
 V('', 'day', ((84, -40, 1.3), (110, 40, 1.4)), ((90, -40, 1.3), (116, 40, 1.4)), (28, 30), (60, 900, '#d9c8a8', .93), toward=(-.4, .7), sun=6, height=.9, sunc='#fff0d6', soft=.01, over='wind'),      # 21 empty ground
 V('swords', 'day', ((98.6, -3.4, .9), (100.2, .4, .55)), ((99.8, -3.6, .85), (100.4, .4, .55)), (36, 38), (60, 900, '#d9c8a8', .93), toward=(-.6, .6), sun=6, height=.6, sunc='#ffe9c4', over='wind'),
 # dust and light
 V('dust a', 'gold', ((0, 0, 2.2), (0, 60, 9)), ((0, 7, 2.2), (0, 60, 10)), (28, 30), EVN, t=0, pace=1., cover=.75, toward=(0, 1), sun=0, height=.3),
 V('dust a', 'gold', ((3, 6, 2.4), (10, 60, 13)), ((-3, 6, 2.4), (6, 60, 14)), (30, 32), EVN, t=14, pace=1.7, cover=1., toward=(0, 1), sun=0, height=.3),
 V('dust a', 'gold', ((0, 10, 2.0), (2, 50, 24)), ((0, 12, 2.0), (2, 50, 32)), (24, 24), EVN, t=30, pace=1.3, cover=.85, toward=(0, 1), sun=0, height=.3),
 V('dust a', 'gold', ((-4, 8, 1.6), (14, 60, 5)), ((6, 12, 1.6), (18, 60, 6)), (30, 34), EVN, t=44, pace=4.2, cover=1., toward=(0, 1), sun=0, height=.3),
 V('dust b', 'gold', ((0, 8, 2.0), (0, 50, 20)), ((0, 8, 2.0), (0, 50, 27)), (24, 23), EVN, t=60, pace=.5, cover=.8, toward=(0, 1), sun=0, height=.3),
 V('dust b', 'gold', ((0, 6, 2.2), (0, 60, 10)), ((0, 5, 2.2), (0, 60, 9)), (28, 28), EVN, t=80, pace=.25, cover=.55, thin=1, toward=(0, 1), sun=0, height=.3),
 # after
 V('marks', 'day', ((108, -26, 2.2), (116, 14, 0)), ((112, -20, 1.9), (118, 18, .4)), (28, 30), (80, 1300, '#dccbac', .9), toward=(.4, .6), sun=6.5, height=.75, sunc='#fff0d6', soft=.01, over='wind'),   # 29 noon, marks everywhere
 V('marks left', 'day', ((116.2, -4.6, .75), (118.2, -1.4, .10)), ((117.8, -4.8, .7), (118.6, -1.4, .10)), (36, 38), (80, 1300, '#dccbac', .9), toward=(.5, .6), sun=6, height=.55, sunc='#ffe9c4'),
 V('', 'gold', ((-90, -120, 24), (20, 60, 0)), ((-50, -112, 20), (26, 60, 2)), (30, 32), EVN, toward=(.85, .6), sun=5, height=.13, sunc='#ffb878'),                                          # 31 long evening
 V('', 'gold', ((4.4, -5.6, 1.5), (0, .2, .6)), ((3.2, -4.0, 1.45), (0, .2, .5)), (32, 34), EVN, toward=(.8, .5), sun=5, height=.16, sunc='#ffb06a'),                                       # 32 the well
 V('', 'gold', ((.9, -1.5, 1.75), (.0, .0, .2)), ((.35, -.62, 1.62), (.0, .12, -1.2)), (30, 28), EVN, toward=(.8, .5), sun=5, height=.5, sunc='#ffc48c'),
 V('', 'dusk', ((3.0, -7, 1.6), (0, 0, .9)), ((9.0, -26, 4.4), (0, 0, 2.6)), (32, 30), DSK, toward=(-.35, 1), sun=3, height=.09, moon=1.4, moonto=(.4, .7, -.5)),
 # the same plain today
 V('', 'gold', ((-20, -130, 16), (60, 60, 2)), ((14, -126, 14), (66, 60, 3)), (30, 32), EVN, toward=(-.7, .7), sun=4.6, height=.16, sunc='#ffbf86'),                                           # 35
 V('', 'dusk', ((14, -126, 14), (66, 60, 10)), ((18, -125, 14), (67, 60, 11)), (32, 32), DSK, toward=(-.5, .9), sun=2.6, height=.10, moon=1.6, moonto=(.5, .7, -.5)),
 V('', 'dawn', ((-58, 14, 1.7), (-45, 31, 2.8)), ((-54, 15, 1.7), (-45, 31, 2.9)), (32, 34), DWN, toward=(.9, .5), sun=5, height=.20, sunc='#ffc894'),                                      # 37 the tree, first light
 V('fallen', 'dawn', ((-43.6, 26.9, .85), (-45.2, 28.9, .06)), ((-44.1, 27.4, .66), (-45.2, 28.9, .06)), (38, 42), DWN, toward=(.9, .5), sun=5, height=.24, sunc='#ffc894')]
STEP = {3: 1, 9: 1, 1: 4, 2: 4, 23: 1, 24: 1, 25: 1, 26: 1, 27: 1, 28: 1}; DURATION = EACH * len(SHOTS); DUSTY = 9000.
def ht(x, y):  # low sand waves; pale dunes to the south, dark hills to the north and east
    r = np.hypot(x, y); d = sm((-y - 190) / 260) * (1 - sm((-y - 1500) / 900)); return .10 * (noise(x / 3, y / 3, 1, 4) - .5) + 1.3 * (noise(x / 60, y / 60, 2, 5) - .5) * sm(np.minimum(r - 14, 60) / 40) + d * (58 * noise(x / 260 + .3 * np.sin(y / 120), y / 130 + 2, 3, 4, .42, ridge=True) ** 1.5) + sm((np.maximum(y - 420, .7 * x + .5 * y - 330)) / 900) * 250 * noise(x / 760 + 3, y / 760 + 5, 4, 9, .50, ridge=True)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 9000.); G = {}; rng = np.random.default_rng(12); hz = (120, 2200, '#c9b79c', .88)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    f0 = one(ht); base0 = f0(0, 0); fn = lambda x, y: ht(x, y) - base0; f = one(fn)
    sand = ground(K, 'sand', [('sand_03', 2.2)], '#fff0d2', hz, wet=.72, bump=.45, sat=.9); rock = ground(K, 'rock', [('rock_face_03', 60.), ('rock_boulder_dry', 14.)], '#b79a80', hz); mats = [sand, rock]
    g('_', land(K, 'plain', fn, 5200., 5.2, 1700, sand, rock, .42)); wood = tile(K, 'wood', 'wood_table_worn', 1.1, '#6d4d34', bump=1.6); rope = K.mat('rope', '#9a7850', .98, bump=(180, .9, .004)); bark = K.mat('bark', '#5d4c3c', .95, bump=(14, .9, .03), haze=hz); leaf = K.mat('leaf', '#66743f', .6, haze=hz); dry = K.mat('dryb', '#8a7a58', .9, haze=hz); mats += [bark, leaf, dry]
    away = lambda x, y, s: math.hypot(x, y) < 2.4 or math.hypot(x - 38, y + 30) < 2.6 or math.hypot(x + 45, y - 29) < 2.2 or s > .10 and abs(x - 91) < 3 and -30 < y < 60
    g('_', *stones(K, f, 700, 70, .03, .7, rng, clear=away), *stones(K, f, 260, 26, .03, .4, rng, at=(38, -30), clear=away), *stones(K, f, 240, 22, .03, .45, rng, at=(-46, 26), clear=away), *stones(K, f, 200, 30, .03, .35, rng, at=(108, 0), clear=away))
    g('_', *well(K, f, rock, wood, rope, rng, 0, 0)); g('_', *well(K, f, rock, wood, rope, rng, 34, 46), *well(K, f, rock, wood, rope, rng, -30, 66))
    # the tree, and bushes of the wadi
    ac = tree(K, 'acacia', 5, bark, leaf, h=2.9, r0=.26, spread=.9, flat=.8, leaves=60000, size=.026, blob=(.62, .62, .16)); g('_', K.add('tree', ac, loc=(TREE[0], TREE[1], f(*TREE)), rot=(0, 0, .6))); bs = [m for m in (prop(K, 'shrub_03'), prop(K, 'wild_rooibos_bush')) if m]
    for i in range(150):
        x, y = rng.uniform(-170, 190), rng.uniform(-90, 190)
        if min(math.hypot(x, y), math.hypot(x + 46, y - 28), math.hypot(x - 38, y + 30)) < 8 or (80 < x < 124 and -45 < y < 60): continue
        m = bs[i % len(bs)] if bs else None
        if m: s = rng.uniform(.5, 1.5) / max(m['size']); o = g('_', K.add('bush', m, loc=(x, y, f(x, y) - .03), rot=(0, 0, rng.uniform(0, 6)))); o.scale = (s,) * 3
    pt = tree(K, 'tam', 9, bark, leaf, h=1.6, r0=.14, spread=.7, leaves=16000, size=.05, blob=(.6, .6, .5))
    for i in range(34): x, y = rng.normal(10, 90), rng.normal(120, 40); s = rng.uniform(.8, 1.5); o = g('_', K.add('tm', pt, loc=(x, y, f(x, y)), rot=(0, 0, rng.uniform(0, 6)))); o.scale = (s,) * 3
    # fires: sticks, coals, a flame made of torn sheets; saddles and loads around the near one
    fl, flm = flame(K); coal = K.mat('coal', '#1b1310', .9, bump=(40, .8, .01)); red = K.mat('red', '#ff4a12', 1, emit=5.); FL = []
    def fire(k, x, y, s=1., pw=70, big=True, r=.12):
        z = f(x, y)
        for i in range(9 if big else 4): a = i * 2.4; g(k, K.lathe('stick', [(0, -.42), (.028, -.42), (.034, .0), (.022, .42), (0, .42)], coal if i % 3 else wood, 9, loc=(x + .13 * math.cos(a) * s, y + .13 * math.sin(a) * s, z + .06 + .012 * i), rot=(math.pi / 2 + .12 * math.sin(i), 0, a))); G[k][-1].scale = (s,) * 3
        if big:
            for i in range(16): a = i * .3927; m = RK[i % 3]; q = rng.uniform(.12, .2) / max(m['size']); g(k, K.add('fs', m, loc=(x + .52 * math.cos(a), y + .52 * math.sin(a), z + .01), rot=(0, 0, i))); G[k][-1].scale = (q,) * 3
            for i in range(70): q = rng.normal(0, .15, 2); g(k, K.add('cl', cm_, red if i % 3 else coal, loc=(x + q[0], y + q[1], z + .025), rot=tuple(rng.uniform(0, 6, 3)))); s2 = rng.uniform(.5, 1.3); G[k][-1].scale = (s2,) * 3
        o = g(k + '!', K.add('fl', fl, loc=(x, y, z + .05))); o.scale = (.62 * s, .62 * s, .85 * s * rng.uniform(.85, 1.2)); o.rotation_euler[2] = rng.uniform(0, 3); p = g(k + '!', K.point((x, y, z + .5 * s), pw, '#ff9440', r)); FL.append((p, pw, rng.uniform(0, 9))); return z
    RK = [m for m in (prop(K, q) for q in ('namaqualand_boulder_02', 'namaqualand_boulder_05', 'namaqualand_boulder_06')) if m]; c = K.box('cc', (.05, .04, .035), None, .008); [c.modifiers.remove(m) for m in list(c.modifiers)]; cm_ = c.data; K.D.objects.remove(c)
    fire('fire', 38, -30, 1.1, 85); g('embers', *[o for o in G['fire']], K.point((38, -30, f(38, -30) + .16), 7, '#ff5a1e', .12)); wool = [tile(K, 'wool%d' % i, 'rough_linen', .5, c_, rough=.98, bump=1.5) for i, c_ in enumerate(('#4b3a2c', '#6d563f', '#3a2e25', '#7d6a4d'))]; lea = tile(K, 'lea', 'rough_linen', .3, '#7d5232', rough=.7, bump=1.)
    def saddle(k, x, y, a):  # a pack saddle: two bows of wood, a pad, straps
        z = f(x, y); e = g(k, K.empty('sd', (x, y, z))); e.rotation_euler = (0, 0, a); u, v = np.meshgrid(np.linspace(-1, 1, 50), np.linspace(-1, 1, 50)); pad = g(k, K.grid('pad', u * .42, np.sin(v * 1.35) * .36, .34 * np.cos(v * 1.35) + .045 * np.cos(u * 3) + .012 * noise(u * 4, v * 4, 5, 4), wool[1], par=e)); m = pad.modifiers.new('t', 'SOLIDIFY'); m.thickness = .05
        for q in (-.27, .27):
            for s in (-1, 1): g(k, K.box('bow', (.045, .04, .62), wood, .012, loc=(q, s * .13, .30), rot=(s * .48, 0, 0), par=e))
        for s in (-1, 1): g(k, K.box('bar', (.74, .05, .05), wood, .012, loc=(0, s * .19, .22), par=e))
        return e
    for k in ('fire', 'embers'): G[k] += [o for q in ((39.7, -28.9, .8), (36.4, -28.6, 2.2), (39.5, -31.6, -.7)) for o in (lambda e: [e, *e.children])(saddle('tmp', *q))]
    G.pop('tmp')
    few = [(48, -18), (54, -8), (44, -4), (61, -15), (52, 6), (66, 2)]
    for x, y in few: fire('few', x, y, .9, 60, False); g('few', *tent(K, int(x), x + 3.2, y + 2.2, f(x + 3.2, y + 2.2), 3.4, 2.6, 1.5, rng.normal(0, .5), wool[int(x) % 4], wood))
    g('wetcamp', *tent(K, 3, 45.4, -21.4, f(45.4, -21.4), 3.8, 2.8, 1.6, .5, wool[2], wood)); G['few'] += G['wetcamp']; big = [(rng.uniform(-110, 220), rng.uniform(205, 400)) for i in range(120)]
    for i, (x, y) in enumerate(big):
        z = f(x, y); o = g('camp!', K.add('fl', fl, loc=(x, y, z + .05))); s = rng.uniform(1.0, 1.7); o.scale = (.8 * s, .8 * s, 1.1 * s)
        if i % 2 == 0: p = g('camp!', K.point((x, y, z + 1.2), 420, '#ff9440', .3)); FL.append((p, 420, rng.uniform(0, 9)))
        g('camp', *tent(K, i, x + 5, y + 4, f(x + 5, y + 4), rng.uniform(5, 8), rng.uniform(3.5, 5), rng.uniform(2.2, 3.4), rng.normal(0, .5), wool[i % 4], wood))
    sp = K.mat('spark', '#ffb060', 1, emit=60); SP = [(g('sparks', K.lathe('sp', [(0, -.006), (.006, 0), (0, .006)], sp, 6)), rng.uniform(0, 1), rng.uniform(.5, 1.2), rng.uniform(0, 6.28), rng.uniform(.1, .5)) for i in range(110)]
    # rain, very close: a piece of wet sand with thin pools; the drops, their rings, their crowns
    px, py = np.meshgrid(np.linspace(-1.6, 1.6, 900), np.linspace(-1.4, 2.6, 1000)); pz = .035 * (noise(px / .7, py / .7, 31, 4) - .5) + .012 * noise(px / .12, py / .12, 32, 5); zz = f(58, -30); patch = g('drops', K.grid('patch', px, py, pz, ground(K, 'wsand', [('coast_sand_05', .9)], '#8f7a60', None), loc=(58, -30, zz + .05))); pool = K.mat('pool', '#1a2026', .02, Specular_IOR_Level=.6, Transmission_Weight=.6); wx, wy = np.meshgrid(np.linspace(-1.6, 1.6, 520), np.linspace(-1.4, 2.6, 640)); pw = g('drops', K.grid('water', wx, wy, wx * 0, pool, loc=(58, -30, zz + .05 + .0035))); dr = K.mat('drop', '#cfe0ee', .05, emit=.16); R = [dict(x=rng.uniform(-1.1, 1.1), y=rng.uniform(-1.1, 2.2), p=rng.uniform(0, 1), T=rng.uniform(.55, .95)) for i in range(230)]
    for q in R:
        q['s'] = g('drops', K.lathe('ln', [(0, -.09), (.0011, -.06), (.0011, .06), (0, .09)], dr, 6)); q['c'] = [g('drops', K.lathe('cr', [(0, -r), (r * .7, -r * .7), (r, 0), (r * .7, r * .7), (0, r)], dr, 8)) for r in (.0014, .0009, .0012, .0008, .0016, .0009, .0011, .0008, .0013)]
    # his cloak on the ground, then folded, both on the sand under the tree
    from drape import drape
    cl = tile(K, 'cloak', 'rough_linen', .45, '#3f5a42', rough=.95, bump=1.2)
    zc = f(-45.2, 28.9); cx, cy = np.meshgrid(np.linspace(-.62, .62, 260), np.linspace(-.44, .44, 190)); rg = noise(cx * 1.6 + cy * .7, cy * 5.5 - cx * 1.2, 43, 3)  # it lies flat and thin, with a few soft creases: a heap would read as somebody under it
    fz = fn(-45.2 + cx, 28.9 + cy); o = g('fallen', K.grid('cl', cx * (1 + .04 * np.sin(cy * 9)) + .015 * noise(cx * 3, cy * 3, 44, 3), cy * (1 + .05 * np.sin(cx * 7 + 1)), fz - zc + .012 + .055 * np.clip(rg - .52, 0, 1) + .004 * noise(cx * 14, cy * 14, 45, 3), cl, loc=(-45.2, 28.9, zc), rot=(0, 0, .3))); m = o.modifiers.new('t', 'SOLIDIFY'); m.thickness = .008; m.offset = 1
    sp = importlib.util.spec_from_file_location('housefold', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'house', 'blender.py')); HF = importlib.util.module_from_spec(sp); sp.loader.exec_module(HF); HF.fold(K, lambda k, o, r: (K.D.objects.remove(r), g('folded', o), setattr(o, 'location', (-45.0, 28.9, f(-45.0, 28.9) - .004)), setattr(o, 'rotation_euler', (0, 0, .25))), cl)
    # a long straight line, drawn with a stick
    lx, ly = np.meshgrid(np.arange(-1.1, 1.1, .012), np.concatenate([np.arange(-26, 6, .035), np.arange(6, 60, .12)])); wob = .05 * (noise(ly / 9, ly * 0, 41, 3) - .5); d = lx - wob; z = fn(lx + 91.2, ly) + .015 - .045 * np.exp(-(d / .045) ** 4) + .026 * (np.exp(-((d - .085) / .032) ** 2) + np.exp(-((d + .085) / .032) ** 2)) * (.5 + noise(lx * 9, ly * 9, 42, 4)); ed_ = np.clip((1.1 - np.abs(lx)) / .4, 0, 1); g('drawn', K.grid('drawn', lx, ly, z - .02 * (1 - ed_), sand, loc=(91.2, 0, 0)))
    # three swords standing in the sand, plain, with small guards
    st = K.mat('steel', '#b9bec4', .28, 1, bump=(40, .15, .002)); 
    def sword(k, x, y, a, lean, z0=0., flat=False):
        e = g(k, K.empty('sw', (x, y, f(x, y) + z0))); e.rotation_euler = (lean, .06, a) if not flat else (math.pi / 2 - .03, .0, a); v = []; t = np.linspace(0, 1, 40); w = .026 * (1 - .25 * t) * np.clip((1.02 - t) / .10, 0, 1) ** .6; bend = .03 * t ** 2; zz_ = .86 - .86 * t
        X = np.stack([bend - w, bend, bend + w]); Y = np.stack([0 * t, 0 * t + .004, 0 * t]); g(k, K.grid('bl', X, Y, np.stack([zz_] * 3), st, par=e), K.grid('bl', X, -Y, np.stack([zz_] * 3), st, par=e), K.box('gd', (.095, .026, .018), K.D.materials['brass'], .006, loc=(0, 0, .87), par=e), K.lathe('gr', [(0, 0), (.013, 0), (.015, .05), (.012, .10), (0, .10)], lea, 20, loc=(0, 0, .88), par=e), K.lathe('pm', [(0, -.018), (.018, 0), (0, .018)], K.D.materials['brass'], 20, loc=(0, 0, .995), par=e)); return e
    K.mat('brass', '#a98445', .35, 1); sword('swords', 99.9, .2, .5, .05, -.22); sword('swords', 100.6, .7, -.2, -.07, -.25); sword('swords', 101.2, .1, .9, .04, -.20)
    # what is left lying: round shields of hide, helmets, a broken shaft; the ground trodden by many feet and hooves
    mx, my = np.meshgrid(np.arange(102, 128, .032), np.arange(-22, 22, .032)); z = fn(mx, my) + .02; r2 = np.random.default_rng(3)
    for i in range(2600):
        x, y, a, s = r2.uniform(102.4, 127.6), r2.uniform(-21.6, 21.6), r2.uniform(0, 6.28), r2.uniform(.8, 1.4); i0, i1, j0, j1 = int((y + 22 - .4) / .032), int((y + 22 + .4) / .032), int((x - 102 - .4) / .032), int((x - 102 + .4) / .032); i0, j0 = max(i0, 0), max(j0, 0); X, Y = mx[i0:i1, j0:j1] - x, my[i0:i1, j0:j1] - y; u, v = X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a); e = np.hypot(u / (.13 * s), v / (.065 * s)); z[i0:i1, j0:j1] += -.035 * s / (1 + np.exp((e - 1) * 6)) + .016 * np.exp(-((e - 1.5) / .35) ** 2)
    w = np.clip(np.minimum(np.minimum(mx - 102, 128 - mx), np.minimum(my + 22, 22 - my)) / 1.5, 0, 1); b0 = fn(mx, my); g('marks', K.grid('marks', mx, my, b0 + (z - b0) * w - .03 * (1 - w), sand)); hide = tile(K, 'hide', 'clay_plaster', .5, '#7b5a3c', rough=.75, bump=1.2)
    def shield(x, y, a, tilt): e = g('left', K.empty('sh', (x, y, f(x, y) + .07))); e.rotation_euler = (tilt, .05, a); g('left', K.lathe('sh', [(0, .10), (.12, .092), (.26, .05), (.335, .0), (.34, -.012), (.25, .035), (.12, .075), (0, .083)], hide, 90, par=e), K.lathe('bs', [(0, .15), (.03, .145), (.055, .12), (.075, .092), (0, .08)], K.D.materials['brass'], 40, par=e), *[K.lathe('nl', [(0, .012), (.008, .009), (.011, 0)], K.D.materials['brass'], 12, loc=(.30 * math.cos(q), .30 * math.sin(q), .026), par=e) for q in np.linspace(0, 6.283, 17)[:-1]])
    def helm(x, y, a, tilt): e = g('left', K.empty('hm', (x, y, f(x, y) + .02))); e.rotation_euler = (tilt, .2, a); g('left', K.lathe('hm', [(.112, 0), (.115, .03), (.108, .09), (.085, .15), (.045, .195), (.012, .22), (0, .235)], st, 60, par=e), K.lathe('rm', [(.111, 0), (.121, 0), (.121, .022), (.112, .024)], K.D.materials['brass'], 60, par=e))
    shield(118.0, -1.2, .3, .12); shield(119.3, .4, 1.7, -.35); shield(116.6, 1.5, 2.5, .1); helm(117.2, -2.2, .5, 1.1); helm(119.4, -1.9, 2., 1.4); [g('left', K.lathe('sf', [(0, 0), (.013, 0), (.012, L), (0, L)], wood, 12, loc=(x, y, f(x, y) + .035), rot=(0, math.pi / 2 - .01, a))) for x, y, a, L in ((117.6, -2.9, .5, 1.1), (118.9, -2.3, .75, .8), (117.0, .3, 2.2, 1.5))]
    # veils of dust, one behind another, the sun somewhere behind them
    DA, DB = [], []; C1, C2 = ('#5d3f24', '#d9a768'), ('#7a5a3a', '#ffe3b0')
    for i in range(7): y = 13 + i * 8.5; w_, h_ = 60 + 22 * i, 22 + 9 * i; o, m = veil(K, 'da%d' % i, w_, h_, (0, DUSTY + y, -3), C1 if i < 3 else C2, scale=.085 / (1 + .32 * i), lo=.44, hi=.70, dens=.62, power=.13 + .05 * i, stretch=(1, .8, 1), glow=(4, 20 + 1.2 * i, 13 + 3 * i, .16 + .13 * i)); g('a', o); DA.append((m, .9 + .25 * (i % 3), 1 if i % 2 else .7))
    for i in range(7): y = 13 + i * 8.5; w_, h_ = 60 + 22 * i, 26 + 11 * i; o, m = veil(K, 'db%d' % i, w_, h_, (0, DUSTY + y, -3), ('#5f432a', '#f3d4a0'), scale=.075 / (1 + .32 * i), lo=.42, hi=.72, dens=.55, power=.15 + .055 * i, stretch=(1.4, .45, 1), glow=(4, 21 + 1.2 * i, 14 + 3 * i, .22 + .16 * i)); g('b', o); DB.append((m, .5, .7))
    bw = K.D.materials.new('back'); bw.use_nodes = True; n, l = bw.node_tree.nodes, bw.node_tree.links; [n.remove(q) for q in list(n) if q.type != 'OUTPUT_MATERIAL']; c = n.new('ShaderNodeTexCoord'); vd = n.new('ShaderNodeVectorMath'); vd.operation = 'DISTANCE'; vd.inputs[1].default_value = (4, 24, 0); l.new(c.outputs['Object'], vd.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = 0; r.inputs['From Max'].default_value = 110; l.new(vd.outputs['Value'], r.inputs[0]); cr = n.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = lin('#fff3d6'); e[1].color = lin('#20140c'); e.new(.034).color = lin('#fff0cc'); e.new(.046).color = lin('#f2b765'); e.new(.13).color = lin('#b87436'); e.new(.42).color = lin('#55351d'); l.new(r.outputs[0], cr.inputs[0]); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.15; l.new(cr.outputs[0], em.inputs[0]); l.new(em.outputs[0], n['Material Output'].inputs['Surface']); gx, gy = np.meshgrid(np.linspace(-90, 90, 420), np.linspace(-6, 81, 260)); gz = .5 * (noise(gx * .09, gy * .09, 71, 4) - .5) + .10 * (noise(gx * .8, gy * .8, 72, 3) - .5); g('dust', K.grid('dground', gx, gy + DUSTY, gz, K.mat('dgr', '#4a3018', .95)))
    for x, y, tx, ty, L in ((-3.4, 15, .16, .05, 2.3), (-1.9, 19, -.10, .12, 2.4), (5.2, 13.5, -.24, -.05, 2.2), (9.5, 24, .12, .1, 2.4), (-9, 27, -.18, .02, 2.4)):  # spears left standing in the ground, nobody near them
        dk = K.mat('dsp', '#1c110a', .8); r_ = (ty, tx, 0); g('dust', K.lathe('dsf', [(0, -.3), (.016, -.3), (.014, L), (0, L)], dk, 12, loc=(x, DUSTY + y, 0), rot=r_), K.lathe('dst', [(.004, L - .02), (.034, L + .07), (.0, L + .30)], dk, 8, loc=(x, DUSTY + y, 0), rot=r_))
    g('dust', K.grid('back', *np.meshgrid([-260., 260.], [-40., 160.]), np.zeros((2, 2)), bw, loc=(0, DUSTY + 82, 0), rot=(math.pi / 2, 0, 0)))
    return dict(K=K, H=H, G=G, cam=K.cam(30, 0), mats=mats, sand=sand, FL=FL, flm=flm, SP=SP, R=R, pw=pw, W=(wx, wy), DA=DA, DB=DB, zz=zz + .05, f=f, zf=f(38, -30))
def shot(S, n, u):
    s = SHOTS[n]; on = s['on'].split(); K = S['K']; k = dict(s['k']); wet, over = k.pop('wet', 0), k.pop('over', None); t0, pace, cover, thin = k.pop('t', n * 7.), k.pop('pace', 1), k.pop('cover', 1), k.pop('thin', 0); dust = 'dust' in on; t = t0 + u * 12 * (pace if dust else 1)
    if S.get('n') != n:
        S['n'] = n
        for q, obs in S['G'].items():
            v = q in on or q == '_' and not dust or q.endswith('!') and (q[:-1] in on)
            for o in obs: o['v'] = max(v, o.get('v', 0) if o.get('sn') == n else 0); o['sn'] = n; o.hide_render = not o['v']
        S['H'].set(s['sky'], **k); haze(K, S['mats'], *s['hz']); S['sand'].node_tree.nodes['WET'].outputs[0].default_value = wet; c = K.b.context.scene.cycles; c.samples = 14 if dust else SETTINGS['samples']; c.transparent_max_bounces = 20
    for p, pw, a in S['FL']: p.data.energy = pw * (1 + .16 * math.sin(9.1 * t + a) + .12 * math.sin(14.3 * t + 2 * a) + .08 * math.sin(23 * t + a))
    S['flm'].node_tree.nodes['T'].inputs['Location'].default_value = (0, 0, -2.4 * t)
    if 'sparks' in on:
        for o, a, v, d, w in S['SP']: q = (a + t * .22 * v) % 1; o.location = (38 + (.10 + w * q) * math.cos(d + 3 * q), -30 + (.10 + w * q) * math.sin(d + 4 * q), S['zf'] + .3 + 5.2 * q ** .85); z = 1.25 * (1 - q) ** .6; o.scale = (z, z, z)
    if 'drops' in on:
        X, Y = S['W']; Z = np.zeros_like(X); tt = t
        for q in S['R']:
            a = (tt / q['T'] + q['p']) % 1; cyc = int(tt / q['T'] + q['p']); r = np.random.default_rng(int(q['p'] * 1e6) + cyc); x, y = q['x'] + r.normal(0, .25), q['y'] + r.normal(0, .25); fall = .22
            q['s'].location = (58 + x, -30 + y, S['zz'] + max(-1, (fall - a) / fall * 1.9)); q['s'].hide_render = a > fall; b = (a - fall) / (1 - fall) * q['T']
            if b > 0:
                m = (np.abs(X - x) < .24) & (np.abs(Y - y) < .24); d = np.hypot(X[m] - x, Y[m] - y); Z[m] += .0032 * math.exp(-5 * b) * np.sin(130 * (d - .30 * b)) * np.exp(-((d - .30 * b) / .035) ** 2)
            for i, c in enumerate(q['c']): k1, k2, k3 = r.uniform(.35, 1.05), r.uniform(-.35, .35), r.uniform(.06, .26); h = k1 * b - 4.9 * b * b; c.hide_render = b <= 0 or h < 0; aa = i * .698 + k2 + q['p'] * 9; c.location = (58 + x + (.006 + k3 * b) * math.cos(aa), -30 + y + (.006 + k3 * b) * math.sin(aa), S['zz'] + h)
        S['pw'].data.vertices.foreach_set('co', np.stack([X, Y, Z], -1).reshape(-1).astype(np.float32)); S['pw'].data.update()
    e, q = camera_move(s, u)
    if dust:
        for i, (m, v, kk) in enumerate(S['DA'] if 'a' in on else S['DB']): blow(m, t + 3 * i, (2.4 * v * (1 if i % 2 else -.6) * (1 if 'a' in on else .3), -.35, 0), kk); m.node_tree.nodes['DENS'].outputs[0].default_value = cover * (mix(1, .35, ease(0, 1, u)) if thin else 1) * (.62 if i < 2 else .8)
        for p in q: p[1] += DUSTY
    elif abs(q[0][0]) < 260 and q[0][2] < 20:  # heights are above the ground
        f = S['f']; h0 = mix(f(*s['a'][0][:2]), f(*s['b'][0][:2]), e); h1 = mix(f(*s['a'][1][:2]), f(*s['b'][1][:2]), e); q[0][2] += h0; q[1][2] += h1 if q[1][2] < 8 and np.hypot(*(q[1] - q[0])[:2]) < 60 else h0
    K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
