"""Two mothers, one child, and a knife. Sahih al-Bukhari 3427 and 6769. The one colour is the rose of the child's blanket. Nobody is drawn: two cradles, two pairs of sandals, a stone table. Solomon is only named, and there is no throne."""
from inkkit import *
SPOT = '#D0667F'; SOURCE = 'Sahih al-Bukhari 3427, 6769'; END = '4.2'
def swaddle(K, loc=(0, 0, 0), rot=0., s=1., par=None, name='blanket', light=.72):
    """a baby's basket with a hood, the small blanket tucked into it; its long side along x, the hood on the left. Nobody is seen in it"""
    e = K.empty('basket', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s * .72,) * 3; W, D = tone(K, 'wicker', .80, bump=(60, .6, .004)), tone(K, 'weave', .10); t = np.linspace(0, TAU, 90); A, B = .40, .225; f = lambda z: 1 + .16 * z / .22
    v, h = np.meshgrid(t, np.linspace(0, .22, 12)); surf(K, 'basket', A * f(h) * np.cos(v), B * f(h) * np.sin(v), h, W, .012, par=e); [tube(K, [(A * f(z) * math.cos(q) * 1.012, B * f(z) * math.sin(q) * 1.02, z + .006 * math.sin(q * 22 + i * math.pi)) for q in np.linspace(0, TAU, 132, endpoint=False)], .0042, D, 'weave', e, cyc=True) for i, z in enumerate((.035, .075, .115, .155))]; tube(K, [(A * f(.22) * math.cos(q), B * f(.22) * math.sin(q), .222) for q in t[:-1:3]], .015, W, 'rim', e, cyc=True)
    p, q = np.meshgrid(np.linspace(0, math.pi, 50), np.linspace(math.radians(14), math.pi / 2 + .10, 26)); X0 = -.02; surf(K, 'hood', X0 - A * 1.10 * np.sin(p) ** .9 * np.sin(math.pi / 2 - q + .0) * 0 - A * 1.12 * np.cos(q) - .02, B * 1.17 * np.cos(p) * np.sin(q) ** .62, .215 + .30 * np.sin(p) * np.sin(q) ** .75, W, .010, par=e)
    for k in (.34, .62, .86, 1.0): g = math.radians(14) + (math.pi / 2 + .10 - math.radians(14)) * k; tube(K, [(X0 - A * 1.12 * math.cos(g) - .02, B * 1.19 * math.cos(w) * math.sin(g) ** .62, .215 + .306 * math.sin(w) * math.sin(g) ** .75) for w in np.linspace(0, math.pi, 30)], .0045 if k < 1 else .013, D if k < 1 else W, 'rib', e)
    x, y = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 50)); r = np.sqrt(np.clip(1 - y ** 2, 0, 1)); m = tone(K, f'{name}{light}', light); surf(K, name, .43 * x * r, .242 * y, .20 + .10 * np.clip(1 - x ** 2 * .8 - y ** 2, 0, 1) ** .6 + .008 * np.sin(x * 9 + y * 6), m, par=e)
    u, w = np.meshgrid(np.linspace(-1.05, .35, 40), np.linspace(0, 1, 14)); R = 1.075 + .02 * np.sin(u * 14) * w; surf(K, name, A * 1.09 * R * np.cos(u), B * 1.09 * R * np.sin(u) - .010 * w, .236 - (.13 + .018 * np.sin(u * 14)) * w, m, .005, par=e); return e
def cradle(K, loc=(0, 0, 0), rot=0., s=1., par=None, full=True, light=.50):
    """a wooden cradle on two rockers, its long side along x"""
    e = K.empty('cradle', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; b = K.empty('box', (0, 0, 0), par=e); W, D = tone(K, 'cot', light, bump=(30, .5, .004)), tone(K, 'cotdark', .26)
    for d in (-1, 1): [K.box('plank', (.98, .022, .108), W, .004, loc=(0, d * (.215 + .035 * i), .17 + .112 * i), rot=(-d * .30, 0, 0), par=b) for i in range(3)]
    for d in (-1, 1):
        t = np.linspace(0, 1, 24); H = .60 if d < 0 else .47; P = [(-.20, .10), (-.31, .44)] + [(-.31 + .62 * k, .44 + (H - .44) * math.sin(math.pi * k)) for k in t[1:-1]] + [(.31, .44), (.20, .10)]; o = K.flat('end', [P], .028, .003, W, par=b); o.location = (d * .49, 0, 0); o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
        A = np.linspace(-.62, .62, 26); o = K.flat('rocker', [[(.62 * math.sin(k), .60 - .60 * math.cos(k)) for k in A] + [(.62 * math.sin(k) * .94, .66 - .60 * math.cos(k) + .03 * math.cos(k * 2.4)) for k in A[::-1]]], .036, .003, D, par=b); o.location = (d * .40, 0, 0); o.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    K.box('floor_', (.94, .36, .02), W, 0, loc=(0, 0, .12), par=b)
    if full: x, y = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 40)); h = .30 + .10 * (1 - x ** 2) * (1 - y ** 2) + .05 * np.exp(-((x + .55) / .3) ** 2) + .012 * np.sin(x * 9 + y * 4) + .010 * np.sin(y * 11 - x * 3); surf(K, 'blanket', .44 * x, .26 * y, h, tone(K, 'blanket.72', .72), par=b); surf(K, 'blanket', .10 + .22 * x, -.30 - .035 * y, .30 + .10 * y + .01 * np.sin(x * 12), tone(K, 'blanket.72', .72), .006, par=b)
    return e, b
def tree(K, x, y, h=7., r=.20, seed=1, light=.30):
    g = np.random.default_rng(seed); M = tone(K, f'bark{light}', light, bump=(14, .8, .02)); p = np.array([[x + .10 * math.sin(i * 1.3 + seed) * i / 6, y, h * i / 6 - .1] for i in range(7)]); u, a = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, TAU, 20)); c = np.array([np.interp(u, np.linspace(0, 1, 7), p[:, k]) for k in range(3)]); R = r * (1 - .55 * u) * (1 + .7 * np.exp(-u * 26)) * (1 + .08 * np.sin(a * 5 + u * 9)); surf(K, 'trunk', c[0] + R * np.cos(a), c[1] + R * np.sin(a), c[2], M)
    for i in range(7): z = h * g.uniform(.32, .95); q = g.uniform(0, TAU); L = g.uniform(.6, 1.5) * (1.2 - z / h * .6); w = np.interp(z / h, np.linspace(0, 1, 7), p[:, 0]); tube(K, [(w, y, z), (w + .5 * L * math.cos(q), y + .5 * L * math.sin(q), z + .30 * L), (w + L * math.cos(q + .3), y + L * math.sin(q + .3), z + .85 * L)], r * .20, M, 'trunk')
def paws(K, P, s=1., light=.08):
    for x, y, a in P:
        e = K.empty('paw', (x, y, .003)); e.rotation_euler = (0, 0, a); e.scale = (s,) * 3; M = tone(K, 'paw', light); [K.lathe('paw', [(0, 0), (.02, 0)], M, 20, loc=(u, v, 0), par=e, scale=(w, h, 1)) if False else setattr(K.lathe('paw', [(0, 0), (.02, 0)], M, 20, loc=(u, v, 0), par=e), 'scale', (w, h, 1)) for u, v, w, h in ((0, 0, 1.9, 1.5), (-.066, .046, .6, .9), (-.024, .080, .6, 1.), (.024, .080, .6, 1.), (.066, .046, .6, .9))]
def table(K, L=1.9, w=1.0, h=.62): M = tone(K, 'stone_', .74, bump=(9, .5, .006)); K.box('top', (w, L, .13), M, .02, loc=(0, 0, h - .065)); [K.box('foot', (w * .78, .28, h - .13), tone(K, 'stonefoot', .52, bump=(9, .5, .006)), .015, loc=(0, d * (L / 2 - .36), (h - .13) / 2)) for d in (-1, 1)]; return h
def knife(K, loc, rot=0., s=1., par=None):
    e = K.empty('knife_', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; t = np.linspace(0, 1, 20); K.flat('blade', [[(-.022, 0)] + [(-.022 - .012 * math.sin(math.pi * k * .9) + .044 * k ** 5, .34 * k) for k in t] + [(.022, .34 * (1 - k) * .98) for k in t]], .006, .001, tone(K, 'steel', .93), par=e); K.flat('edge', [[(.010, .01), (.022, .01), (.022, .325), (.012, .30)]], .007, 0, tone(K, 'edge', .55), loc=(0, 0, .0005), par=e); K.box('grip', (.040, .15, .026), tone(K, 'grip', .16), .008, loc=(0, -.075, .004), par=e); [K.lathe('rivet', [(0, .018), (.006, .018), (.006, .01)], tone(K, 'steel', .93), 12, loc=(0, y, 0), par=e) for y in (-.04, -.11)]; return e
def you(K, y=-1.30): return shoes(K, (0, y, 0), .02, 1.25, light=.26, seed=5)
def her(K, y=1.66): return shoes(K, (0, y, 0), math.pi + .03, 1.25, light=.62, seed=8)
def room(K): blocks(K, (9, 12), 1.15, .84, (0, .6), 5)
@stage
def wood(b, K):
    slab(K, .84, 60, 60, bump=(3, .5, .03)); g = np.random.default_rng(6); [tree(K, x, y, 8, .16 + .10 * g.random(), i, (.60, .80, .46)[i % 3]) for i, (x, y) in enumerate([(-4 + 8 * ((i * .618) % 1), 2.4 + i * .32) for i in range(26)])]; cradle(K, (-.78, .55, 0), .18, 1.05); e, q = cradle(K, (.80, .20, .30), -.35, 1.0, full=False); q.rotation_euler = (1.75, 0, 0); paws(K, [(.62 - .17 * i, -.42 - .10 * i + .13 * (i % 2) - .02 * i * i, 1.85) for i in range(9)], 2.2); sunlight(K, 214, 62, power=2.6, fill=.04)
V('wood', 'wood', ((.05, -3.7, 2.3), (.0, .5, .80)), ((.04, -3.2, 2.1), (.0, .5, .80)), (37, 37), spot='!blanket', sky='black')
@stage
def claim(b, K): room(K); cradle(K, (0, 0, 0), 0, 1.35); shoes(K, (-.12, -.95, 0), .02, 1.3, light=.26, seed=5); shoes(K, (.10, 1.22, 0), math.pi + .05, 1.3, light=.62, seed=8); sunlight(K, 146, 48, fill=.10)
V('claim', 'claim', ((.0, -1.9, 3.2), (.0, .16, .1)), ((.0, -1.7, 2.95), (.0, .14, .1)), (44, 44), spot='!blanket', sky='paper')
@stage
def judged(b, K): room(K); h = table(K); swaddle(K, (0, .50, h), 0, 1.45); you(K); her(K); sunlight(K, 146, 46, fill=.10)
V('judged', 'judged', ((.0, -2.75, 4.0), (.0, .22, .30)), ((.0, -2.5, 3.7), (.0, .22, .30)), (40, 40), spot='!blanket', sky='paper')
@stage
def cut(b, K): room(K); h = table(K); knife(K, (.02, -.50, h + .006), .0, 1.5); swaddle(K, (0, .42, h), .0, 1.45); you(K); her(K); sunlight(K, 146, 34, fill=.06)
V('cut', 'cut', ((.0, -2.0, 2.45), (.0, .16, .62)), ((.0, -1.75, 2.2), (.0, .16, .62)), (38, 38), spot='!blanket', sky='paper')
@stage
def hold(b, K): room(K); h = table(K); swaddle(K, (0, -.50, h), -math.pi / 2, 1.4); you(K, -1.30); her(K, 1.40); sunlight(K, 146, 46, fill=.10)
V('hold', 'hold', ((3.0, -.35, 2.2), (.0, .02, .30)), ((2.8, -.3, 2.1), (.0, .02, .30)), (30, 30), spot='!blanket', sky='paper')
@stage
def let(b, K): room(K); h = table(K); swaddle(K, (0, .50, h), -math.pi / 2, 1.4); you(K, -1.30); her(K, 1.40); sunlight(K, 146, 46, fill=.10)
V('let', 'let', ((3.0, -.35, 2.2), (.0, .02, .30)), ((2.8, -.3, 2.1), (.0, .02, .30)), (30, 30), spot='!blanket', sky='paper')
@stage
def push(b, K): room(K); h = table(K); T = dict(e=swaddle(K, (0, -.45, h), 0, 1.45), h=h); knife(K, (.36, -.15, h + .006), .3, 1.1); you(K); her(K); sunlight(K, 146, 46, fill=.10); return T
@moves
def mv_push(T, K, k, u): T['e'].location = (-.10 * math.sin(math.pi * ease(.5, 2.4, u * k['secs'])), -.45 + .95 * ease(.5, 2.4, u * k['secs']), T['h'])
V('push', 'push', ((.0, -2.75, 4.0), (.0, .22, .30)), ((.0, -2.5, 3.7), (.0, .22, .30)), (40, 40), spot='!blanket', sky='paper')
@stage
def bare(b, K): room(K); h = table(K, 3.0); swaddle(K, (0, 1.05, h), 0, 1.3); you(K, -1.85); sunlight(K, 214, 30, fill=.05)
V('bare', 'bare', ((.05, -3.7, 2.1), (.0, -.2, .70)), ((.04, -3.4, 2.0), (.0, -.2, .70)), (38, 38), spot='!blanket', sky='paper')
@stage
def back(b, K): room(K); h = table(K); T = dict(e=swaddle(K, (0, .5, h), 0, 1.45), h=h); you(K); her(K); sunlight(K, 146, 46, fill=.10); return T
@moves
def mv_back(T, K, k, u): T['e'].location = (.10 * math.sin(math.pi * ease(.3, 1.9, u * k['secs'])), .50 - .95 * ease(.3, 1.9, u * k['secs']), T['h'])
V('back', 'back', ((.0, -2.75, 3.8), (.0, .10, .34)), ((.0, -2.3, 3.2), (.0, -.05, .36)), (40, 40), spot='!blanket', sky='paper')
@stage
def idle(b, K): room(K); h = table(K); knife(K, (.0, -.52, h + .006), .9, 1.5); sunlight(K, 146, 46, fill=.10)
V('idle', 'idle', ((.0, -1.55, 1.75), (.0, -.10, .60)), ((.0, -1.45, 1.65), (.0, -.10, .60)), (34, 34), sky='paper')
@stage
def home(b, K):
    slab(K, .84, 60, 60, bump=(3, .5, .03)); g = np.random.default_rng(6); [tree(K, x, y, 8, .16 + .10 * g.random(), i, (.44, .60, .34)[i % 3]) for i, (x, y) in enumerate([(-6 + 12 * ((i * .618) % 1), 4.4 + i * .5) for i in range(16)])]; e, q = cradle(K, (0, 0, 0), .22, 1.25); shoes(K, (-.72, -.42, 0), -.9, 1.3, light=.26, seed=5); sunlight(K, 214, 40, fill=.14); return dict(q=q)
@moves
def mv_home(T, K, k, u): a = .16 * math.sin(TAU * u * k['secs'] / 2.2); T['q'].rotation_euler = (a, 0, 0); T['q'].location = (0, -.60 * a * .5, 0)
V('home', 'home', ((.05, -3.1, 1.65), (.0, .2, .62)), ((.04, -2.7, 1.55), (.0, .2, .62)), (36, 36), spot='!blanket', sky='paper')
cell(0, '0.0 0.1', 'wood', sea=1.)
cell(1, '0.2 0.3', 'claim', sea=1.)
cell(2, '1.0', 'judged', sea=1.)
cell(5, '1.1 1.2', 'cut', sea=1.)
ask(4, ('hold', 'HOLD ON', 'تتمسّكين به'), ('let', 'LET HIM GO', 'تتركينه'))
cell(3, '2.0 2.1', 'push', sea=1.)
cell(6, '2.2', 'bare', sea=1.)
cell(7, '3.0', 'back', sea=1.)
cell(8, '4.0 4.1 4.2', 'idle home', cut=.60, sea=1., when='4.0 4.2')
