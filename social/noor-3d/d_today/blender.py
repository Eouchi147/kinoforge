"""The Night of Decree, tonight: water running in a basin, a closed Qur'an on its stand under a reading lamp, a taxi at work, a hospital corridor, one lit window in a sleeping building. No person; metres. Sets stand 60 m apart."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kit3d import *
from heavens import *
from lands import *
SETTINGS = {'samples': 80, 'look': 'AgX - Medium High Contrast', 'exposure': .5, 'max_bounces': 9}; EACH = 10.
P = {k: i * 60. for i, k in enumerate(('tap', 'page', 'cab', 'corridor', 'window'))}
def V(on, sky, a, b, lens=(40, 44), stop=5.6, **k): return dict(on=on, sky=sky, a=a, b=b, lens=lens, stop=stop, k=k)
SHOTS = [
 V('tap', 'day', ((-.62, -.78, 1.32), (.0, .02, .93)), ((-.34, -.62, 1.20), (.0, .02, .94)), (42, 48), toward=(-.7, -.7), sun=4.5, height=.62, sunc='#ffe6c4', soft=.02),   # 0 water running over a white basin
 V('page', 'night', ((-.72, -1.15, 1.16), (.10, .08, .97)), ((-.34, -1.02, 1.08), (.10, .08, .96)), (36, 40), moon=.8, moonto=(-.4, .5, -.6)),                                    # 1 a closed book on a stand, a reading lamp
 V('cab', 'night', ((.06, -.62, 1.22), (-.28, .85, 1.00)), ((-.04, -.42, 1.20), (-.26, .85, 1.02)), (28, 31), 1.2, moon=.5, moonto=(-.4, .5, -.6)),                          # 2 the wheel of a taxi, the lights of the street
 V('corridor', 'night', ((.35, -8.5, 1.5), (.0, 6, 1.25)), ((.15, -5.6, 1.5), (.0, 6, 1.25)), (28, 30), 8., moon=.3, moonto=(-.4, .5, -.6)),                                 # 3 a hospital corridor at night, one lit door
 V('window', 'night', ((-9, -30, 3.2), (.0, 0, 9.5)), ((-6, -25, 3.6), (1.2, 0, 9.8)), (32, 38), 11., moon=2.2, moonto=(.5, .6, -.6))]                                        # 4 one lit window in a dark building
DURATION = EACH * len(SHOTS)
def build(bpy, ctx):
    K = Kit(bpy); H = Heavens(K, 3000.); G = {}; rng = np.random.default_rng(5); L = {}
    def g(k, *o): G.setdefault(k, []).extend(x for x in o if x); return o[0]
    at = lambda k, x, y, z=0.: (x, P[k] + y, z)
    def tube(k, pts, r, m, res=10, cyc=False): c = K.D.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; c.resolution_u = 14; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); [setattr(s.points[i], 'co', (q[0], P[k] + q[1], q[2], 1)) for i, q in enumerate(pts)]; s.use_endpoint_u = not cyc; s.use_cyclic_u = cyc; s.order_u = 4; return g(k, K.add('tube', c, m))
    chrome = K.mat('chrome', '#cfd3d6', .08, 1); cer = K.mat('ceramic', '#e9e5dc', .12, Coat_Weight=.6); plaster = tile(K, 'plast', 'white_plaster_02', 2.4, '#cfc4b0', .92, .5); oak = tile(K, 'oak', 'oak_veneer_01', 1.1, '#a5764a', .42, .7); dark = K.mat('dark', '#17181a', .5); lea = tile(K, 'lea', 'brown_leather', .35, '#5b3a22', .5, 1.) if False else K.mat('lea', '#4a3020', .48, bump=(60, .4, .0012)); gold = K.mat('gold', '#c79a45', .3, 1); water = K.mat('water', '#ffffff', .0, Transmission_Weight=1., IOR=1.33); paper = K.mat('paper', '#e6dcc4', .9)
    # 0 the basin: glazed tiles behind, a stone shelf, a white bowl, a tap that runs
    k = 'tap'; tl = [K.mat(f'tl{i}', c, .16, Coat_Weight=.4, bump=(9, .12, .002)) for i, c in enumerate(('#7f8a5c', '#8b9566', '#747f52', '#96a072'))]; g(k, K.box('w', (4, .1, 3), K.mat('grout', '#cfc8b6', .9), 0, loc=at(k, 0, .47, 1.2))); [g(k, K.box('t', (.146, .014, .070), tl[rng.integers(4)], .003, loc=at(k, -1.2 + i * .15 + (.075 if j % 2 else 0), .415, .88 + j * .074))) for i in range(17) for j in range(14)]
    g(k, K.box('cb', (3, 1.0, .84), oak, .006, loc=at(k, 0, -.06, .40)), K.box('sh', (3, 1.06, .05), tile(K, 'stone', 'plastered_wall_04', .8, '#b9ab95', .5, .5), .006, loc=at(k, 0, -.08, .845))); R, h = .20, .115; pr = [(0, 0), (.09, 0), (.12, .006)] + [(.12 + (R - .12) * math.sin(q), .006 + (h - .006) * (1 - math.cos(q))) for q in np.linspace(.15, math.pi / 2, 16)] + [(R - .004, h + .004), (R - .010, h)] + [(.10 + (R - .112) * math.sin(q), .018 + (h - .018) * (1 - math.cos(q))) for q in np.linspace(math.pi / 2, .1, 16)] + [(.03, .016), (0, .015)]; g(k, K.lathe('bs', pr, cer, 180, loc=at(k, 0, .06, .87)), K.lathe('dr', [(0, .0185), (.018, .0185), (.021, .016)], chrome, 50, loc=at(k, 0, .06, .87)))
    g(k, K.lathe('tb', [(0, 0), (.028, 0), (.028, .008), (.017, .012), (.016, .20), (0, .205)], chrome, 70, loc=at(k, 0, .32, .87))); tube(k, [(0, .32, 1.05), (0, .32, 1.12), (0, .29, 1.17), (0, .20, 1.18), (0, .125, 1.17), (0, .10, 1.13), (0, .10, 1.105)], .0115, chrome); tube(k, [(.0, .32, 1.075), (.03, .32, 1.082), (.085, .315, 1.098)], .0055, chrome)
    z = np.linspace(0, 1, 60); g(k, K.lathe('st', [(0, -.225)] + [(.0062 * (1 - .32 * q) * (1 + .05 * math.sin(q * 34)), -.225 * q) for q in z[::-1]] + [(0, 0)], water, 40, loc=at(k, 0, .10, 1.106))); r_, a_ = np.meshgrid(np.linspace(0, .13, 90), np.linspace(0, 2 * math.pi, 181)); g(k, K.grid('wt', r_ * np.cos(a_), r_ * np.sin(a_), .0025 * np.cos(np.hypot(r_ * np.cos(a_), r_ * np.sin(a_) - .04) * 260) * np.exp(-r_ * 14), water, loc=at(k, 0, .06, .87 + .034)))
    # 1 the Qur'an, closed, on its folding stand; a lamp that shines on it
    k = 'page'; g(k, K.box('tb', (1.7, .9, .035), oak, .006, loc=at(k, 0, .1, .7325)), K.box('w', (6, .1, 3), plaster, 0, loc=at(k, 0, .95, 1.2)), K.box('fl', (6, 5, .1), dark, 0, loc=at(k, 0, 0, -.05)))
    for s in (-1, 1): g(k, K.box('rh', (.21, .30, .012), oak, .004, loc=at(k, s * .012, .06, .835), rot=(0, s * .62, 0)))
    e = g(k, K.empty('bk', at(k, 0, .045, .885))); e.rotation_euler = (0, 0, .04); grn = K.mat('grn', '#2f3a18', .5, bump=(70, .4, .001)); g(k, K.box('pp', (.150, .212, .034), paper, .002, loc=(.003, 0, .020), par=e), *[K.box('cv', (.160, .222, .0035), grn, .002, loc=(0, 0, q), par=e) for q in (.0017, .0385)], K.box('sp', (.005, .222, .040), grn, .003, loc=(-.079, 0, .020), par=e))
    for a, b in ((.140, .200), (.128, .188)): [g(k, K.box('ln', q, gold, 0, loc=w, par=e)) for q, w in (((a, .0014, .0005), (0, b / 2, .0404)), ((a, .0014, .0005), (0, -b / 2, .0404)), ((.0014, b, .0005), (a / 2, 0, .0404)), ((.0014, b, .0005), (-a / 2, 0, .0404)))]
    st = [((.034 if i % 2 else .024) * math.cos(i * math.pi / 8), (.034 if i % 2 else .024) * math.sin(i * math.pi / 8)) for i in range(16)]; g(k, K.flat('md', [st], .0006, 0, gold, loc=(0, 0, .0404), par=e)); tube(k, [(.02, -.065, .93), (.022, -.09, .905), (.03, -.10, .87)], .0016, K.mat('rib', '#a3772a', .7))
    g(k, K.lathe('lb', [(0, 0), (.075, 0), (.077, .010), (.02, .018), (0, .018)], dark, 80, loc=at(k, .42, .30, .75))); tube(k, [(.42, .30, .765), (.44, .31, .92), (.42, .30, 1.08), (.32, .24, 1.19), (.24, .20, 1.20)], .006, dark); e = g(k, K.empty('sh', at(k, .22, .19, 1.195))); e.rotation_euler = (.35, .45, 0); inn = K.mat('inn', '#f2dfb5', .8, emit=1.2)
    g(k, K.lathe('cone', [(.0, .05), (.022, .045), (.030, .02), (.082, -.075), (.079, -.075), (.028, .016), (0, .03)], dark, 90, par=e), K.lathe('bulb', [(0, -.062), (.018, -.055), (.024, -.036), (.014, -.008), (0, 0)], K.mat('bulb', '#ffd9a0', 1, emit=14), 40, par=e)); q = K.point(at(k, .19, .165, 1.125), 7., '#ffcf94', .03); g(k, q)
    # 2 a taxi: the wheel, the dashboard, the street in the glass
    k = 'cab'; vin = K.mat('vin', '#1b1c1e', .6, bump=(400, .3, .0006)); e = g(k, K.empty('wh', at(k, -.36, .52, .98))); e.rotation_euler = (1.18, 0, 0); g(k, K.lathe('rim', [(.182 + .0155 * math.cos(q), .0155 * math.sin(q)) for q in np.linspace(0, 6.283, 20)], K.mat('whl', '#141415', .38, bump=(300, .3, .0008)), 150, par=e), K.lathe('hub', [(0, -.006), (.058, -.010), (.066, -.022), (.05, -.05), (0, -.05)], vin, 80, par=e)); [g(k, K.box('sp', (.125, .034, .012), vin, .005, loc=(.115 * math.cos(q), .115 * math.sin(q), -.018), rot=(0, 0, q), par=e)) for q in (0, math.pi, -math.pi / 2)]
    X, Y = np.meshgrid(np.linspace(-.82, .82, 160), np.linspace(0, 1, 50)); hood = .055 * np.exp(-((X + .36) / .20) ** 2) * np.exp(-((Y - .18) / .16) ** 2); g(k, K.grid('dash', X, .66 + Y * .62, .93 + .045 * np.sin(np.clip(Y * 3, 0, 1.57)) - .02 * Y + hood, vin, loc=at(k, 0, 0)), K.box('df', (1.64, .06, .34), vin, .02, loc=at(k, 0, .69, .775)), K.box('cs', (.26, .5, .30), vin, .03, loc=at(k, 0, .50, .60)))
    g(k, K.box('fo', (1.7, 2.6, .1), vin, 0, loc=at(k, 0, .0, .30)), K.box('fw', (1.7, .06, .5), vin, 0, loc=at(k, 0, 1.0, .55))); g(k, K.box('gl', (.30, .004, .075), K.mat('gg', '#0a0c0e', .1), .01, loc=at(k, -.36, .655, .925))); [g(k, K.lathe('ga', [(.026, 0), (.028, 0), (.028, .002), (.026, .002)], K.mat('gauge', '#ffb45e', 1, emit=3.), 60, loc=at(k, x, .650, .925), rot=(math.pi / 2, 0, 0))) for x in (-.42, -.30)]; me = K.mat('mt', '#ff8a2e', 1, emit=5.); g(k, K.box('mb', (.115, .035, .040), vin, .006, loc=at(k, .02, .72, 1.005))); [g(k, K.box('md', (.010, .002, .020), me, 0, loc=at(k, .0 + .016 * i, .701, 1.005))) for i in range(4)]
    for s in (-1, 1): tube(k, [(s * .80, 1.24, .95), (s * .72, .95, 1.22), (s * .62, .62, 1.42)], .032, vin); g(k, K.box('dr', (.06, 3.4, .78), vin, .02, loc=at(k, s * .82, -.4, .64)))
    g(k, K.box('rf', (1.5, 1.4, .05), vin, .02, loc=at(k, 0, -.02, 1.44)), K.box('mir', (.21, .02, .055), vin, .012, loc=at(k, .02, .60, 1.365)), K.box('mg', (.195, .003, .043), chrome, .004, loc=at(k, .02, .589, 1.365)))
    hue = [K.mat(f'st{i}', c, 1, emit=q) for i, (c, q) in enumerate((('#ffb45a', 16), ('#ffd9a8', 11), ('#ff4a2a', 9), ('#ffe9cf', 14), ('#7fbf9a', 7)))]; ball = K.lathe('bl', [(0, -.5)] + [(.5 * math.cos(a), .5 * math.sin(a)) for a in np.linspace(-1.4, 1.4, 12)] + [(0, .5)], hue[0], 20, loc=at(k, 0, -50, -20)).data; g(k, K.box('rd', (40, 340, .1), K.mat('road', '#1d1e20', .22, bump=(3, .4, .01)), 0, loc=at(k, 0, 175, -.05)))
    BL = [];
    for m in hue: q = ball.copy(); q.materials.clear(); q.materials.append(m); BL.append(q)
    for s in (-1, 1): [g(k, K.add('sl', BL[0], loc=at(k, s * 7.5, 14 + 17 * i, 6.2))) for i in range(12)]; [setattr(o, 'scale', (.34,) * 3) for o in G[k][-12:]]
    for i in range(130):
        y = 22 + 200 * rng.random(); s = rng.choice((-1, 1)); o = g(k, K.add('wl', BL[int(rng.choice((0, 1, 3, 4), p=(.4, .3, .25, .05)))], loc=at(k, s * 11.3, y, 2 + 3 * int(rng.integers(0, 5))))); o.scale = (rng.uniform(.12, .34),) * 3
    [g(k, K.box('hs', (12, 19.6, rng.uniform(12, 22)), K.mat('hsm', '#22262c', .9) if 'hsm' not in K.D.materials else K.D.materials['hsm'], 0, loc=at(k, s * 17.5, 20 + 20 * i, 6))) for s in (-1, 1) for i in range(12)]
    for i in range(9): y = 20 + 15 * i; q = -1.7 if i % 2 else -4.4; [setattr(g(k, K.add('cr', BL[2 if i % 2 == 0 else 3], loc=at(k, (3.2 if i % 2 == 0 else -3.6) + d, y, .75))), 'scale', (.15,) * 3) for d in (-.62, .62)]
    g(k, K.point(at(k, -.36, .57, .95), .4, '#ffb45e', .05), K.point(at(k, 1.6, .3, 1.9), 26, '#ffb468', .15))
    # 3 the corridor: every door shut but one
    k = 'corridor'; wl = K.mat('cw', '#b9bcae', .7, bump=(12, .1, .002)); lo = K.mat('cl', '#7d876a', .5); door = K.mat('do', '#8a6a48', .45); fl = tile(K, 'lino', 'white_plaster_02', 3., '#8f958c', .10, .15); g(k, K.box('fl', (2.6, 34, .1), fl, 0, loc=at(k, 0, 7, -.05)), K.box('ce', (2.6, 34, .1), wl, 0, loc=at(k, 0, 7, 2.65)), K.box('en', (2.6, .1, 2.7), wl, 0, loc=at(k, 0, 22, 1.3)), K.box('ew', (1.1, .02, 1.2), K.mat('ew', '#33475e', .1, emit=.5), 0, loc=at(k, 0, 21.94, 1.6)))
    lit = 5.2
    for s in (-1, 1):
        ys = [-9.] + [q for y in (-4.8, .2, lit, 10.2, 15.2) for q in (y - .55, y + .55)] + [22.]
        for i in range(0, len(ys), 2): g(k, K.box('wa', (.12, ys[i + 1] - ys[i], 2.7), wl, 0, loc=at(k, s * 1.36, (ys[i] + ys[i + 1]) / 2, 1.3)), K.box('sk', (.012, ys[i + 1] - ys[i], .9), lo, 0, loc=at(k, s * 1.296, (ys[i] + ys[i + 1]) / 2, .5)), K.box('ra', (.05, ys[i + 1] - ys[i] - .06, .09), oak, .02, loc=at(k, s * 1.26, (ys[i] + ys[i + 1]) / 2, .92)))
        for y in (-4.8, .2, lit, 10.2, 15.2): g(k, K.box('hd', (.12, 1.1, .55), wl, 0, loc=at(k, s * 1.36, y, 2.375))); (s > 0 and y == lit) or g(k, K.box('do', (.05, 1.08, 2.08), door, .004, loc=at(k, s * 1.37, y, 1.05)), K.box('ha', (.05, .13, .02), chrome, .006, loc=at(k, s * 1.32, y - .4, 1.0)))
    g(k, K.box('rm', (.1, 4, 2.7), wl, 0, loc=at(k, 4.4, lit, 1.3)), K.box('rf', (3.1, 4, .1), fl, 0, loc=at(k, 2.9, lit, -.05)), K.box('rc', (3.1, 4, .1), wl, 0, loc=at(k, 2.9, lit, 2.65)), *[K.box('rs', (3.1, .1, 2.7), wl, 0, loc=at(k, 2.9, lit + q * 2, 1.3)) for q in (-1, 1)], K.box('od', (.95, .05, 2.05), door, .004, loc=at(k, 1.92, lit + .56, 1.05)), K.point(at(k, 2.4, lit + .2, 2.1), 260, '#ffd09a', .12))
    pn = K.mat('pn', '#dfe8ea', 1, emit=3.); po = K.mat('po', '#8d9494', .4); [g(k, K.box('lp', (.6, 1.2, .02), pn if i == 4 else po, 0, loc=at(k, 0, -6 + 5 * i, 2.592))) for i in range(6)]; ex = K.mat('ex', '#3aa56b', 1, emit=2.4); g(k, K.box('ex', (.34, .03, .14), ex, .006, loc=at(k, 0, 12.4, 2.42)), K.point(at(k, 0, 14, 2.45), 150, '#e6ead8', .3), K.point(at(k, 0, -9, 2.3), 170, '#c6c8bc', .4))
    # 4 a building asleep, one window awake
    k = 'window'; br = tile(K, 'bw', 'plastered_wall_04', 3., '#7e7466', .9, 1.); fr = K.mat('fr', '#34322e', .5); dg = K.mat('dg', '#0b0f14', .06); warm = K.mat('wm', '#ffc37a', 1, emit=2.6); cur = K.mat('cu', '#d49a55', 1, emit=1.1); g(k, K.box('bd', (30, 9, 24), br, .02, loc=at(k, 0, 4.7, 12)))
    for j in range(8):
        g(k, K.box('co', (30, .12, .10), br, .01, loc=at(k, 0, .18, 2.6 + j * 2.9)))
        for i in range(-5, 6):
            x, z = i * 2.6, 1.6 + j * 2.9; on = (i, j) == (1, 3); g(k, K.box('gs', (1.3, .02, 1.6), warm if on else dg, 0, loc=at(k, x, .19, z)), *[K.box('fr', q, fr, .005, loc=at(k, x + a, .16, z + b)) for q, a, b in (((1.4, .08, .06), 0, .82), ((1.4, .08, .06), 0, -.82), ((.06, .08, 1.64), -.67, 0), ((.06, .08, 1.64), .67, 0), ((.045, .06, 1.6), 0, 0))], K.box('si', (1.6, .25, .06), br, .01, loc=at(k, x, .10, z - .88)))
            if on: g(k, *[K.box('cu', (.30, .015, 1.58), cur, 0, loc=at(k, x + q * .48, .175, z)) for q in (-1, 1)], K.point(at(k, x, -.5, z + .1), 10, '#ffb869', .3))
            elif rng.random() < .4: g(k, K.box('bl', (1.28, .012, rng.uniform(.4, 1.5)), K.mat('blind', '#4c4a45', .8) if 'blind' not in K.D.materials else K.D.materials['blind'], 0, loc=at(k, x, .178, z + .1)))
    g(k, K.box('gd', (300, 300, .1), K.mat('gd', '#26282a', .6), 0, loc=at(k, 0, -60, -.05)))
    return dict(K=K, H=H, G=G, cam=K.cam(40, 5.6))
def shot(S, n, u):
    s = SHOTS[n]; K = S['K']; org = P[s['on']]
    if S.get('n') != n:
        S['n'] = n; [setattr(o, 'hide_render', q != s['on']) for q, obs in S['G'].items() for o in obs]; S['H'].set(s['sky'], **s['k']); K.b.context.scene.cycles.samples = SETTINGS['samples']
        for o in S['H'].stars: o.location = (0, org, 0)
    e, q = camera_move(s, u); [p.__setitem__(1, p[1] + org) for p in q]; f = float(np.linalg.norm(q[1] - q[0])); c = S['cam'].data; c.dof.use_dof = True; c.dof.focus_distance = .95 if s['on'] == 'cab' else f; c.dof.aperture_fstop = s['stop']; K.look(S['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e))
def frame(bpy, ctx, S, i, t): n = min(len(SHOTS) - 1, int(t / EACH)); shot(S, n, (t - n * EACH) / EACH)
