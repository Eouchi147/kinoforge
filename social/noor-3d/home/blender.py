"""A home today, for Faith or Culture: the dishes, the armchair, a needle in a sleeve, clean plates; and the blue glass eye people hang on cots, doors and cars. No person; metres. Sets stand 40 m apart, each with its own light."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
SETTINGS = {'samples': 80, 'look': 'AgX - Medium High Contrast', 'exposure': .6, 'max_bounces': 9}; EACH = 10.
P = {k: i * 40. for i, k in enumerate(('sink', 'rack', 'chair', 'needle', 'cot', 'door', 'car', 'many', 'table'))}
def V(on, a, b, lens=(40, 44), stop=5.6, amb=.05, **k): return dict(on=on, a=a, b=b, lens=lens, stop=stop, amb=amb, **k)
SHOTS = [
 V('sink', ((-.50, -.72, 1.62), (.03, .13, .93)), ((-.26, -.66, 1.56), (.03, .13, .94)), (46, 50)),          # 0 a sink full of dishes
 V('sink', ((.40, -1.02, 1.50), (.0, .16, 1.06)), ((.22, -.96, 1.47), (.0, .16, 1.06)), (36, 38)),              # 1 the same, evening in the window
 V('chair', ((-.55, -2.15, 1.22), (.16, .1, .66)), ((-.15, -2.0, 1.16), (.20, .1, .66)), (38, 40)),              # 2 an armchair, tea, the light of a television
 V('needle', ((-.13, -.24, .30), (.015, .01, .025)), ((-.03, -.20, .26), (.02, .012, .025)), (52, 58), 6.),         # 3 a needle in a sleeve, a patch half sewn
 V('sink', ((.30, -.42, 1.20), (.02, .16, 1.00)), ((.18, -.36, 1.17), (.02, .16, 1.00)), (44, 48)),              # 4 the tap, close
 V('rack', ((-.42, -.72, 1.40), (.02, .08, 1.0)), ((-.12, -.74, 1.35), (.02, .08, 1.0)), (40, 43)),                # 5 clean plates, morning
 V('cot', ((-.55, -1.55, 1.32), (.0, .05, .98)), ((-.25, -1.30, 1.24), (.0, .05, 1.0)), (34, 38)),               # 6 the blue eye over a cot
 V('cot', ((-.10, -.34, 1.16), (.0, .0, 1.15)), ((.03, -.22, 1.15), (.0, .0, 1.15)), (50, 58), 4.),              # 7 the eye, very close
 V('cot', ((.02, -.42, 1.13), (.0, .0, 1.09)), ((.0, -.44, 1.06), (.0, .0, 1.00)), (44, 42), 5., fall=1),        # 8 its thread lets go
 V('door', ((-.50, -1.05, 1.46), (.0, .0, 1.42)), ((-.26, -.80, 1.46), (.0, .0, 1.44)), (38, 42)),              # 9 on the door
 V('car', ((-.12, -.58, 1.22), (.0, .0, 1.24)), ((.06, -.52, 1.22), (.0, .0, 1.24)), (38, 40), 1.6),             # 10 in the car
 V('many', ((-.55, -.95, 1.42), (-.05, .0, 1.38)), ((.40, -.90, 1.34), (.10, .0, 1.38)), (36, 38), 3.2),         # 11 a wall of them, for sale
 V('table', ((-.36, -.46, 1.10), (.0, .02, .76)), ((-.14, -.44, 1.08), (.0, .02, .77)), (42, 46), 5.),           # 12 taken down, on the table by the bed
 V('cot', ((.62, -1.25, 1.42), (.0, .08, .62)), ((.30, -1.10, 1.36), (.0, .08, .62)), (36, 40), bare=1),         # 13 the cot without it
 V('many', ((.02, -.42, 1.33), (.0, .0, 1.40)), ((-.10, -.98, 1.36), (.0, .0, 1.38)), (48, 40), 3.2),            # 14 one of them, then all the others
 V('sink', ((.72, -.72, 1.42), (.34, .14, .98)), ((.50, -.70, 1.40), (.20, .14, .98)), (44, 46)),               # 15 and what is still beside the sink
 V('needle', ((.17, -.19, .13), (.045, .035, .022)), ((.11, -.21, .16), (.035, .025, .022)), (60, 62), 4.),       # 16 the needle and its thread, from the other side, closer
 V('rack', ((.44, -.80, 1.30), (.0, .08, 1.0)), ((.16, -.86, 1.34), (.0, .08, 1.0)), (40, 38))]                    # 17 the clean plates from the other side
STEP = {8: 1}
DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    K = Kit(bpy); G = {}; rng = np.random.default_rng(8); W = K.world('#7f94b0', .05)
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    at = lambda k, x, y, z=0.: (x, P[k] + y, z)
    def tube(k, pts, r, m, res=8, n='tube'): c = K.D.curves.new(n, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; c.resolution_u = 12; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); [setattr(s.points[i], 'co', (q[0], P[k] + q[1], q[2], 1)) for i, q in enumerate(pts)]; s.use_endpoint_u = True; s.order_u = 4; return g(k, K.add(n, c, m))
    chrome = K.mat('chrome', '#cfd3d6', .12, 1); steel = K.mat('steel', '#b4b8ba', .30, 1, bump=(300, .1, .0004)); cer = K.mat('ceramic', '#ece7db', .12, Coat_Weight=.6); blu = K.mat('cerb', '#5c7a8c', .15, Coat_Weight=.6); plaster = tile(K, 'plast', 'white_plaster_02', 2.4, '#d8cbb2', .92, .5); oak = tile(K, 'oak', 'oak_veneer_01', 1.1, '#a5764a', .42, .7); wood = tile(K, 'wood', 'wood_table_worn', 1.0, '#8a6240', bump=1.); dark = K.mat('dark', '#1b1c1e', .5)
    linen = tile(K, 'linen', 'rough_linen', .22, '#efe6d2', rough=.95); wool = tile(K, 'wool', 'rough_linen', .16, '#7c8a96', rough=.98, bump=1.4); glass = K.mat('glass', '#ffffff', .02, Transmission_Weight=1., IOR=1.45); tea = K.mat('tea', '#a3470f', .02, Transmission_Weight=1., IOR=1.33); water = K.mat('water', '#ffffff', .0, Transmission_Weight=1., IOR=1.33); sauce = K.mat('sauce', '#7a2f12', .35, bump=(90, .4, .002)); brass = K.mat('brass', '#b98a3c', .28, 1)
    plate = [(0, 0), (.055, 0), (.060, .004), (.085, .010), (.122, .022), (.127, .024), (.122, .0265), (.085, .015), (.058, .008), (0, .007)]; dish = K.lathe('pl', plate, cer, 120, loc=(0, 0, -9)).data; dish2 = K.lathe('pl2', plate, blu, 120, loc=(0, 0, -9)).data
    gl = lambda r, h: [(0, 0), (r * .80, 0), (r * .84, .004), (r, h), (r - .0018, h), (r * .82, .009), (0, .009)]
    # kitchen: used for the full sink and for the clean rack
    def kitchen(k, sky, power, col, low):
        g(k, K.box('wl', (1.5, .1, 2.8), plaster, 0, loc=at(k, -1.25, .52, 1.4)), K.box('wr', (1.5, .1, 2.8), plaster, 0, loc=at(k, 1.25, .52, 1.4)), K.box('wb', (1.0, .1, 1.18), plaster, 0, loc=at(k, 0, .52, .59)), K.box('wt', (1.0, .1, .5), plaster, 0, loc=at(k, 0, .52, 2.45)))
        fr = K.mat('fr' + k, '#e6e0d2', .5); [g(k, K.box('fr', q, fr, .004, loc=at(k, x, .50, z))) for q, x, z in (((.05, .07, 1.06), -.475, 1.69), ((.05, .07, 1.06), .475, 1.69), ((.035, .05, 1.04), 0, 1.69), ((1.0, .07, .05), 0, 2.18), ((1.06, .20, .04), 0, 1.18))]
        g(k, K.box('sky', (9, .1, 7), K.mat('sky' + k, sky, 1, emit=low), 0, loc=at(k, 0, 6, 2.5))); r2 = np.random.default_rng(4); hs = K.mat('hs' + k, '#2c2b2c' if k == 'sink' else '#8f8578', .9); lit = K.mat('lit' + k, '#ffbf70', 1, emit=3.)
        for i in range(7):
            h = r2.uniform(1.1, 2.2); g(k, K.box('hs', (1.0, .5, h), hs, 0, loc=at(k, -3 + i * 1.0, 5.2, h / 2 + .2)))
            if k == 'sink': [g(k, K.box('lw', (.12, .02, .16), lit, 0, loc=at(k, -3 + i + dx, 4.93, h * q + .2))) for dx in (-.25, .15) for q in (.55, .8) if r2.random() < .55]
        g(k, K.box('cab', (3, .60, .69), oak, .005, loc=at(k, 0, .15, .345)), K.box('cf', (3, .022, .175), oak, .003, loc=at(k, 0, -.139, .7775))); top = tile(K, 'top' + k, 'marble_01', 1.4, '#cfc7ba', .28, .2); g(k, *[K.box('ct', q, top, .004, loc=at(k, x, y, .885)) for q, x, y in (((1.2, .66, .04), -.93, .14), ((1.2, .66, .04), .93, .14), ((.66, .13, .04), 0, .405), ((.66, .09, .04), 0, -.145))])
        g(k, *[K.box('tub', q, steel, .004, loc=at(k, x, y, z)) for q, x, y, z in (((.66, .44, .006), 0, .12, .70), ((.006, .44, .20), -.33, .12, .80), ((.006, .44, .20), .33, .12, .80), ((.66, .006, .20), 0, .34, .80), ((.66, .006, .20), 0, -.10, .80))])
        g(k, K.lathe('tb', [(0, 0), (.026, 0), (.026, .008), (.016, .012), (.015, .16), (0, .165)], chrome, 60, loc=at(k, 0, .40, .905))); tube(k, [(0, .40, 1.05), (0, .40, 1.20), (0, .38, 1.29), (0, .29, 1.32), (0, .20, 1.29), (0, .185, 1.23), (0, .185, 1.20)], .0105, chrome); tube(k, [(.0, .40, 1.03), (.04, .395, 1.04), (.09, .385, 1.065)], .005, chrome)
        g(k, K.area(at(k, .5, 3.2, 3.0), at(k, 0, 0, .9), 1.6, power, col))
        # behind the camera: the rest of the kitchen, so the steel has something to mirror
        g(k, K.box('bk', (6, .1, 3), plaster, 0, loc=at(k, 0, -3.4, 1.5)), K.box('fl', (6, 5, .1), oak, 0, loc=at(k, 0, -1.2, -.05)), K.box('ce', (6, 5, .1), plaster, 0, loc=at(k, 0, -1.6, 2.85)))
    k = 'sink'; kitchen(k, '#41506e', 60, '#8fb0e0', .9); g(k, K.area(at(k, -.6, -.9, 2.6), at(k, 0, .15, .95), .5, 34, '#ffc88c'))
    z = .708
    for i in range(12):  # plates one on the other, never quite straight
        o = g(k, K.add('pl', dish2 if i in (3, 8) else dish, loc=at(k, -.13 + rng.normal(0, .009), .11 + rng.normal(0, .009), z), rot=(rng.normal(0, .035), rng.normal(0, .035), rng.uniform(0, 6)))); z += .0215
    t = np.linspace(0, 2 * math.pi, 40, endpoint=False); r_ = .040 * (1 + .25 * np.sin(3 * t + 1) + .12 * np.sin(7 * t)); g(k, K.flat('sc', [list(zip(r_ * np.cos(t), r_ * np.sin(t)))], .002, .0008, sauce, loc=at(k, -.125, .105, z - .0115)))
    fork = lambda x, y, zz, a, b: [tube(k, [tuple(np.array([x, y, zz]) + np.array([math.cos(a) * d, math.sin(a) * d, b * d + .01 * math.sin(d * 16)])) for d in np.linspace(0, .19, 7)], .0032, chrome)] + [tube(k, [(x + math.cos(a) * .185 - math.sin(a) * q * w, y + math.sin(a) * .185 + math.cos(a) * q * w, zz + b * .185 - e) for q, w, e in ((s, .4, 0), (s, 1, .002), (s, 1, .004))] + [(x + math.cos(a) * .235 - math.sin(a) * s, y + math.sin(a) * .235 + math.cos(a) * s, zz + b * .235)], .0013, chrome) for s in (-.009, -.003, .003, .009)]
    fork(-.23, .02, z - .002, .5, .02); fork(-.20, .20, z + .002, -.55, .03)
    pan = g(k, K.lathe('pan', [(0, 0), (.10, 0), (.115, .012), (.122, .085), (.119, .085), (.110, .014), (0, .005)], dark, 100, loc=at(k, .175, .10, .73), rot=(.18, .30, 0))); tube(k, [(.27, .06, .80), (.34, .02, .87), (.42, -.03, .93)], .009, dark)
    for i, (x, y, zz, a, b) in enumerate(((.13, .10, .765, .25, .5), (.20, .15, .76, -.35, .2), (.38, .20, .905, 0, 0), (.47, .12, .905, 0, 0), (-.42, .22, .905, 0, 0), (-.50, .10, .905, 0, 0))):
        g(k, K.lathe('gs', gl(.034, .105), glass, 70, loc=at(k, x, y, zz), rot=(a, b, 0)))
        if i in (2, 5): g(k, K.lathe('tl', [(0, .0095), (.0282, .0095), (.0290, .026), (0, .026)], tea, 60, loc=at(k, x, y, zz)))
    for i in range(5): g(k, K.add('pl', dish if i % 2 else dish2, loc=at(k, .60 + rng.normal(0, .006), .13, .906 + .0215 * i), rot=(0, rng.normal(0, .03), 0)))
    g(k, K.lathe('bw', [(0, 0), (.04, 0), (.043, .01), (.075, .045), (.082, .068), (.079, .068), (.07, .046), (.036, .014), (0, .012)], blu, 90, loc=at(k, .60, .13, 1.02), rot=(.10, .05, 0)))
    zz = np.linspace(0, 1, 50); g(k, K.lathe('drop', [(0, -.012)] + [(.0058 * math.sin(q * math.pi) ** .8 * (1.25 - .7 * q), -.012 + .021 * q) for q in zz[1:-1]] + [(0, .009)], water, 30, loc=at(k, 0, .185, 1.188)))
    k = 'rack'; kitchen(k, '#cfe0ee', 330, '#ffe2b4', 1.8); g(k, K.area(at(k, -1.0, -1.3, 2.3), at(k, 0, .05, 1.), .9, 52, '#ffe9cc')); rk = steel  # a rack of wire, plates standing in it
    for y in (-.02, .19): tube(k, [(-.34, y, .925), (0, y, .925), (.34, y, .925)], .003, rk); tube(k, [(-.34, y, .99), (0, y, .99), (.34, y, .99)], .003, rk)
    g(k, K.box('tray', (.74, .32, .012), linen, .004, loc=at(k, 0, .085, .911)))
    for i in range(17): x = -.32 + i * .04; tube(k, [(x, -.02, .99), (x, -.02, .93), (x, .02, .922), (x, .15, .922), (x, .19, .93), (x, .19, .99)], .002, rk)
    for i in range(8): g(k, K.add('pl', dish2 if i in (2, 5) else dish, loc=at(k, -.285 + i * .04, .085, 1.045), rot=(0, math.pi / 2 + .16, 0)))
    for i, x in enumerate((.10, .19, .28)): o = g(k, K.lathe('gs', gl(.034, .105), glass, 70, loc=at(k, x, .09, 1.032), rot=(math.pi, 0, 0)))
    tw = np.meshgrid(np.linspace(-.17, .17, 90), np.linspace(-.13, .15, 70)); g(k, K.grid('tw', tw[0], tw[1], .006 + .010 * noise(tw[0] * 9, tw[1] * 5, 3, 4), linen, loc=at(k, .62, .10, .905), rot=(0, 0, .2)))
    # the armchair: tea that somebody else made
    k = 'chair'; rug = tile(K, 'rug', 'rough_linen', .5, '#6b2f26', rough=.98, bump=1.6); g(k, K.box('fl', (7, 7, .1), oak, 0, loc=at(k, 0, 0, -.05)), K.box('w', (7, .1, 3), plaster, 0, loc=at(k, 0, 1.3, 1.5)), K.box('rg', (2.4, 1.8, .012), rug, .004, loc=at(k, 0, -.3, .006)), K.box('sk', (7, .02, .10), oak, .004, loc=at(k, 0, 1.24, .05)))
    c = prop(K, 'ArmChair_01'); o = g(k, K.add('ch', c, loc=at(k, 0, .15, .012), rot=(0, 0, .28)))
    st = prop(K, 'wooden_stool_01'); h = c and st and st['size'][2] or .45; g(k, K.add('st', st, loc=at(k, .66, -.28, 0))); g(k, K.lathe('sa', [(0, 0), (.035, 0), (.062, .010), (.060, .012), (.034, .004), (0, .003)], cer, 80, loc=at(k, .62, -.30, h)), K.lathe('tg', gl(.030, .085), glass, 70, loc=at(k, .62, -.30, h + .004)), K.lathe('tt', [(0, .0095), (.0250, .0095), (.0277, .066), (0, .066)], tea, 60, loc=at(k, .62, -.30, h + .004)), K.box('rc', (.045, .16, .018), dark, .006, loc=at(k, .73, -.24, h + .010), rot=(0, 0, .5)))
    g(k, K.lathe('lb', [(0, 0), (.14, 0), (.14, .02), (.012, .03), (.012, 1.45), (0, 1.45)], brass, 60, loc=at(k, -.62, .75, 0)), K.lathe('ls', [(.15, 1.36), (.21, 1.36), (.15, 1.66), (.148, 1.66), (.208, 1.362)], K.mat('shade', '#f1d6a4', .9, emit=.9), 80, loc=at(k, -.62, .75, 0)), K.point(at(k, -.62, .75, 1.48), 75, '#ffc27a', .06)); g(k, K.area(at(k, .5, -3.2, .9), at(k, 0, .2, .6), 1.1, 70, '#86a9ff', .65))
    # a needle, a sleeve, a patch half sewn
    k = 'needle'; X, Y = np.meshgrid(np.linspace(-.5, .5, 420), np.linspace(-.5, .7, 420)); hh = lambda x, y: .045 * noise(x * 4.2 + 4, y * 2.6 + 2, 11, 3) + .014 * np.sin(x * 9 + 2.2 * noise(x * 2, y * 2, 5, 2)) * np.clip((y - .05) * 5, 0, 1); g(k, K.grid('cl', X, Y, hh(X, Y), wool, loc=at(k, 0, 0, 0)), K.box('tb', (2, 2, .05), wood, 0, loc=at(k, 0, 0, -.05)))
    px, py = np.meshgrid(np.linspace(-.075, .075, 120), np.linspace(-.055, .055, 100)); lift = .020 * np.clip((px - .03) / .045, 0, 1) ** 2 * np.clip((py + .055) / .11, 0, 1); pc = g(k, K.grid('pt', px, py, hh(px, py) + .0022 + lift, tile(K, 'pw', 'rough_linen', .10, '#8d6a44', rough=.95, bump=1.6), loc=at(k, 0, 0, 0))); q = pc.modifiers.new('t', 'SOLIDIFY'); q.thickness = .0016
    th = K.mat('thread', '#f0e4c6', .9); S_ = [(-.068, y) for y in np.linspace(-.045, .045, 11)] + [(x, -.048) for x in np.linspace(-.06, .066, 14)] + [(x, .048) for x in np.linspace(-.06, .012, 9)]
    for i, (x, y) in enumerate(S_): v = i < 11; a, b = (x - .006, y), (x + .005, y + .002); a, b = (a, b) if v else ((x, y - math.copysign(.005, -y) * -1), (x + .002, y + math.copysign(.006, y))); f = lambda q: float(hh(np.array([[q[0]]]), np.array([[q[1]]]))[0, 0]); tube(k, [(*a, f(a) + .003), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, f(a) + .0052), (*b, f(b) + .002)], .00065, th, 3)
    f = lambda x, y: float(hh(np.array([[x]]), np.array([[y]]))[0, 0]); e = g(k, K.lathe('nd', [(0, 0), (.0003, .001), (.0009, .012), (.0011, .040), (.0010, .050), (0, .0515)], chrome, 24, loc=at(k, .020, .046, f(.02, .046) + .0035), rot=(0, 1.32, .35))); tube(k, [(.0705, .064, f(.07, .064) + .0165), (.095, .085, f(.09, .08) + .012), (.12, .05, f(.12, .05) + .004), (.10, -.01, f(.1, -.01) + .003), (.13, -.06, f(.13, -.06) + .003), (.18, -.05, f(.18, -.05) + .003)], .00065, th, 3)
    g(k, K.lathe('sp', [(0, 0), (.016, 0), (.016, .003), (.007, .005), (.007, .030), (.016, .032), (.016, .035), (0, .035)], oak, 50, loc=at(k, -.17, .13, f(-.17, .13) + .002)), K.lathe('sq', [(.007, .005)] + [(.0125 + .0006 * (i % 2), .006 + i * .0012) for i in range(20)] + [(.007, .031)], th, 50, loc=at(k, -.17, .13, f(-.17, .13) + .002))); g(k, K.area(at(k, -.7, .5, .55), at(k, 0, 0, 0), .14, 16, '#ffd09a'), K.area(at(k, .8, -.6, .9), at(k, 0, 0, 0), .8, 6, '#9db8dc'))
    # the blue glass eye
    eb, ew, ec, ek = K.mat('eb', '#0b2fae', .04, Transmission_Weight=.35, Coat_Weight=1., IOR=1.5), K.mat('ew', '#f4f4ee', .08, Coat_Weight=1.), K.mat('ec', '#4fb4e6', .06, Coat_Weight=1.), K.mat('ek', '#06070c', .04, Coat_Weight=1.)
    def eye(k, x, y, z, s=1., cord=.6, par=True):
        e = g(k, K.empty('eye', at(k, x, y, z))); e.scale = (s,) * 3; R = (math.pi / 2, 0, 0); g(k, K.lathe('e1', [(0, -.005), (.016, -.0045), (.0195, -.002), (.0200, 0), (.0190, .003), (.014, .0052), (0, .0062)], eb, 90, rot=R, par=e), K.lathe('e2', [(0, .0068), (.0085, .0064), (.0116, .0056), (.0122, .0045)], ew, 80, loc=(0, 0, .0004), rot=R, par=e), K.lathe('e3', [(0, .0079), (.0055, .0076), (.0076, .0070), (.0080, .0060)], ec, 80, loc=(0, 0, .0006), rot=R, par=e), K.lathe('e4', [(0, .0090), (.0028, .0087), (.0040, .0080), (.0043, .0070)], ek, 60, loc=(0, 0, .0006), rot=R, par=e))
        c = K.D.curves.new('ring', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .0007; s_ = c.splines.new('POLY'); s_.points.add(23); s_.use_cyclic_u = True; [setattr(p, 'co', (0, .0035 * math.cos(a), .0225 + .0035 * math.sin(a), 1)) for p, a in zip(s_.points, np.linspace(0, 6.283, 24, endpoint=False))]; g(k, K.add('ring', c, brass, par=e))
        if cord: t = g(k, K.lathe('cord', [(0, 0), (.0006, 0), (.0006, cord / s), (0, cord / s)], K.mat('cord' + k, '#1c2a5c', .9) if 'cord' + k not in K.D.materials else K.D.materials['cord' + k], 8, loc=(0, 0, .0255), par=e)); e['cord'] = t.name
        return e
    # the cot: wooden bars, a folded blanket, a morning curtain
    k = 'cot'; white = K.mat('cw', '#ede6d8', .45); g(k, K.box('fl', (6, 6, .1), oak, 0, loc=at(k, 0, 0, -.05)), K.box('w', (6, .1, 3), tile(K, 'cwall', 'white_plaster_02', 2.4, '#c5cbb0', .92, .4), 0, loc=at(k, 0, 1.4, 1.5)))
    for y in (-.32, .42):
        g(k, K.box('ra', (1.16, .03, .035), white, .010, loc=at(k, 0, y, .86)), K.box('rb', (1.16, .03, .035), white, .010, loc=at(k, 0, y, .34))); [g(k, K.lathe('ba', [(0, .34), (.008, .34), (.008, .86), (0, .86)], white, 20, loc=at(k, -.54 + i * .09, y, 0))) for i in range(13)]
    for x in (-.58, .58): [g(k, K.box('po', (.045, .045, 1.0), white, .012, loc=at(k, x, y, .5))) for y in (-.32, .42)]; g(k, K.box('hd', (.03, .72, .40), white, .02, loc=at(k, x, .05, .72)))
    g(k, K.box('mt', (1.08, .68, .10), linen, .035, loc=at(k, 0, .05, .42))); bx, by = np.meshgrid(np.linspace(-.26, .26, 90), np.linspace(-.24, .24, 80)); ed = np.clip(np.minimum(.26 - abs(bx), .24 - abs(by)) / .035, 0, 1) ** .5
    for i in range(3): q = g(k, K.grid('bl', bx, by, .018 * ed + .010 * noise(bx * 7, by * 7, 20 + i, 4), (wool, tile(K, 'bl2', 'rough_linen', .16, '#c9a25a', rough=.98, bump=1.4), linen)[i], loc=at(k, .16, .05, .468 + i * .024), rot=(0, 0, .02 * i)))
    G['bead'] = []; tube(k, [(-.58, .05, .94), (-.58, .05, 1.35), (-.52, .04, 1.62), (-.30, .02, 1.72), (-.08, .0, 1.70), (0, 0, 1.66)], .008, white); E1 = eye(k, 0, 0, 1.15, 1.6, .47); g(k, K.area(at(k, -2.4, -1.0, 2.0), at(k, 0, 0, .9), 1.1, 95, '#ffe3bb'), K.area(at(k, 1.8, -2.2, 1.6), at(k, 0, 0, .9), 1.6, 18, '#b4c8e8'))
    # the front door
    k = 'door'; dw = tile(K, 'dw', 'oak_veneer_01', .9, '#4d5a3c', .45, .8); g(k, K.box('do', (.96, .05, 2.1), dw, .004, loc=at(k, 0, .06, 1.05)), K.box('wl', (2, .3, 3), plaster, .01, loc=at(k, -1.56, .12, 1.5)), K.box('wr', (2, .3, 3), plaster, .01, loc=at(k, 1.56, .12, 1.5)), K.box('wt', (1.14, .3, .8), plaster, .01, loc=at(k, 0, .12, 2.55)), *[K.box('ja', (.07, .16, 2.18), oak, .006, loc=at(k, x, .0, 1.09)) for x in (-.525, .525)], K.box('jt', (1.12, .16, .07), oak, .006, loc=at(k, 0, .0, 2.145)))
    for x in (-.23, .23):
        for z0, h_ in ((.55, .62), (1.50, .82)): g(k, *[K.box('mo', q, dw, .006, loc=at(k, x + dx, .028, z0 + dz)) for q, dx, dz in (((.34, .018, .022), 0, h_ / 2), ((.34, .018, .022), 0, -h_ / 2), ((.022, .018, h_), -.17, 0), ((.022, .018, h_), .17, 0))])
    g(k, K.lathe('kn', [(0, 0), (.026, 0), (.026, .006), (.010, .010), (.010, .035), (.024, .045), (.028, .060), (.020, .074), (0, .078)], brass, 60, loc=at(k, .40, .034, 1.02), rot=(math.pi / 2, 0, 0)), K.lathe('nl', [(0, 0), (.004, 0), (.004, .02), (0, .02)], brass, 16, loc=at(k, 0, .036, 1.605), rot=(math.pi / 2, 0, 0))); eye(k, 0, .018, 1.42, 2.7, .118); g(k, K.sun((.55, .75, -.55), 4.2, '#ffd9a4', .02))
    # the car: a mirror, a street of lights
    k = 'car'; vin = K.mat('vin', '#1b1c1e', .6, bump=(400, .3, .0006)); g(k, K.box('mir', (.24, .025, .062), vin, .014, loc=at(k, 0, .04, 1.37)), K.box('mg', (.224, .003, .050), chrome, .004, loc=at(k, 0, .026, 1.37)), K.box('rf', (1.6, 1.2, .05), vin, .02, loc=at(k, 0, -.45, 1.53)), K.box('ds', (1.7, .7, .10), vin, .04, loc=at(k, 0, .42, .84)), K.box('st', (.03, .05, .10), vin, .01, loc=at(k, 0, .055, 1.43)))
    [tube(k, [(s * .80, .95, .88), (s * .74, .50, 1.22), (s * .62, .05, 1.50)], .035, vin) for s in (-1, 1)]; eye(k, 0, .02, 1.215, 1.9, .078)
    hue = [K.mat(f'bk{i}', c, 1, emit=q) for i, (c, q) in enumerate((('#ffb45a', 16), ('#ffd9a8', 11), ('#ff4a2a', 9), ('#ffe9cf', 14), ('#7fbf9a', 7)))]; ball = K.lathe('bl', [(0, -.5)] + [(.5 * math.cos(a), .5 * math.sin(a)) for a in np.linspace(-1.4, 1.4, 12)] + [(0, .5)], hue[0], 20, loc=(0, 0, -20)).data; BL = []
    for m in hue: q = ball.copy(); q.materials.clear(); q.materials.append(m); BL.append(q)
    g(k, K.box('rd', (30, 30, .1), K.mat('road', '#1d1e20', .22, bump=(3, .4, .01)), 0, loc=at(k, 0, 16.5, -.05)), K.box('ev', (60, .1, 40), K.mat('ev', '#0c1526', 1, emit=1.), 0, loc=at(k, 0, 31, 6)))
    for i in range(46): o = g(k, K.add('wl', BL[int(rng.choice(5, p=(.35, .28, .14, .18, .05)))], loc=at(k, rng.uniform(-8, 8), rng.uniform(14, 28), rng.uniform(.6, 6.5)))); o.scale = (rng.uniform(.10, .26),) * 3
    g(k, K.area(at(k, -.7, -.7, 1.55), at(k, 0, 0, 1.24), .25, 14, '#ffcf98'), K.area(at(k, .9, -.2, 1.2), at(k, 0, 0, 1.24), .3, 6, '#86a8e6'))
    # a stall wall of them
    k = 'many'; g(k, K.box('w', (4, .1, 3), wood, 0, loc=at(k, 0, .16, 1.5))); src = None
    for j in range(2, 8):  # the wall above stays free: the words stand there
        tube(k, [(-1.2, .0, 1.86 - j * .19), (0, .0, 1.845 - j * .19), (1.2, .0, 1.86 - j * .19)], .003, brass)
        for i in range(17): x = -1.12 + i * .14 + (.07 if j % 2 else 0); s = rng.choice((1.3, 1.7, 2.3), p=(.4, .4, .2)); e = eye(k, x, -.005, 1.845 - j * .19 - .055 - .024 * s, s, .055); e.rotation_euler = (0, 0, rng.normal(0, .22))
    g(k, K.area(at(k, -1.4, -1.6, 2.4), at(k, 0, 0, 1.3), .5, 60, '#ffdcae'), K.area(at(k, 1.6, -1.4, 1.2), at(k, 0, 0, 1.3), .7, 12, '#a8c0ea'))
    # taken down: the bead on a small table by the bed, a glass of water, a lamp
    k = 'table'; g(k, K.box('tb', (.62, .46, .03), oak, .008, loc=at(k, 0, .06, .735)), K.box('w', (5, .1, 3), plaster, 0, loc=at(k, 0, .7, 1.5)), K.box('fl', (5, 5, .1), dark, 0, loc=at(k, 0, 0, -.05))); e = eye(k, -.03, -.05, .7585, 1.6, 0); e.rotation_euler = (-math.pi / 2, .0, .5)
    a = np.linspace(0, 1, 22); sx = -.03 - .036 * math.sin(.5) + .10 * a * np.cos(a * 5 + .8) - .05 * a; sy = -.05 + .036 * math.cos(.5) + .11 * a * np.sin(a * 5 + .8); tube(k, [(x, y, .7515) for x, y in zip(sx, sy)], .0010, K.mat('cd2', '#1c2a5c', .9), 4)
    g(k, K.lathe('gs', gl(.036, .12), glass, 80, loc=at(k, .13, .10, .75)), K.lathe('wa', [(0, .0095), (.0302, .0095), (.0338, .075), (0, .075)], water, 80, loc=at(k, .13, .10, .75)), K.lathe('lb', [(0, 0), (.055, 0), (.058, .01), (.030, .05), (.045, .10), (.030, .15), (.008, .17), (.008, .20), (0, .20)], blu, 80, loc=at(k, -.18, .17, .75)), K.lathe('ls', [(.075, .19), (.115, .19), (.080, .36), (.078, .36), (.113, .192)], K.mat('sh2', '#f3d9a8', .9, emit=1.), 80, loc=at(k, -.18, .17, .75)), K.point(at(k, -.18, .17, 1.03), 5.5, '#ffc27a', .035), K.area(at(k, 1.2, -1.2, 1.7), at(k, 0, 0, .75), .7, 5, '#8fb0e6'))
    return dict(K=K, G=G, W=W, cam=K.cam(40, 5.6), eye=E1, eyeparts=[E1] + [o for o in G['cot'] if o.parent == E1])
def shot(S, n, u):
    s = SHOTS[n]; K = S['K']; org = P[s['on']]
    if S.get('n') != n:
        S['n'] = n; [setattr(o, 'hide_render', q != s['on']) for q, obs in S['G'].items() for o in obs]; S['W'].node_tree.nodes['Background'].inputs[1].default_value = s['amb']; K.b.context.scene.cycles.samples = SETTINGS['samples']
        for o in S['eyeparts']: o.hide_render = s['on'] != 'cot' or bool(s.get('bare'))
    if s['on'] == 'cot':
        d = 0.
        if s.get('fall'): t = max(0., u - .30) * 3.4; d = min(2., 4.9 * t * t)  # the thread lets go and the glass drops out of the picture
        S['eye'].location = (0, org, 1.15 - d); S['eye'].rotation_euler = (d * 1.1, d * .5, .25 * math.sin(u * 5) if s.get('fall') else 0); c = K.D.objects[S['eye']['cord']]; c.scale = (1, 1, max(.02, 1 - d * 6)) if d else (1, 1, 1)
    e = u * u * (3 - 2 * u) * .35 + u * .65; q = [np.array([mix(x, y, e) for x, y in zip(*p)]) for p in zip(s['a'], s['b'])]; [p.__setitem__(1, p[1] + org) for p in q]
    f = float(np.linalg.norm(q[1] - q[0])); c = S['cam'].data; c.dof.use_dof = True; c.dof.focus_distance = f; c.dof.aperture_fstop = s['stop']; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
