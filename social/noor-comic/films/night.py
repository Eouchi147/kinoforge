"""You could keep the herd and nobody would ever know. Sahih al-Bukhari 2215 and 2272. The one colour is the grass that grew from a handful of grain. Nobody is drawn: a sack, a gate, a herd, a shepherd's stick, a cave."""
from inkkit import *
SPOT = '#6A9F43'; SOURCE = 'Sahih al-Bukhari 2215, 2272'; END = '5.1'
def pow_(q, n): return np.sign(q) * np.abs(q) ** n
def blob(K, name, m, c, r, par, n=.8, rot=(0, 0, 0), k=36):
    """a rounded box: the body of an animal is made of these"""
    a, b = np.meshgrid(np.linspace(-math.pi, math.pi, k), np.linspace(-math.pi / 2, math.pi / 2, k // 2)); o = surf(K, name, r[0] * pow_(np.cos(b), n) * pow_(np.cos(a), n), r[1] * pow_(np.cos(b), n) * pow_(np.sin(a), n), r[2] * pow_(np.sin(b), n), m, par=par); o.location = c; o.rotation_euler = rot; return o
def cow(K, loc, rot=0., s=1., seed=1, graze=False):
    """a cow, white with dark patches; it looks along +x before it is turned"""
    g = np.random.default_rng(seed); e = K.empty('cow', loc); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; W, D = tone(K, 'hide', .92), tone(K, 'patch', .05); blob(K, 'cow', W, (0, 0, .98), (.74, .30, .36), e, .72); blob(K, 'cow', W, (.60, 0, 1.06), (.26, .20, .28), e, .8)
    for i in range(4):  # patches: pieces of a slightly larger body, with a wandering edge
        a0, b0, w = g.uniform(-math.pi, math.pi), g.uniform(-.2, 1.1), g.uniform(.5, .8); t, q = np.meshgrid(np.linspace(0, TAU, 40), np.linspace(0, 1, 9)); R = w * q * (1 + .22 * np.sin(3 * t + i) + .12 * np.sin(5 * t + 2 * i)); a, b_ = a0 + R * np.cos(t) * .9, np.clip(b0 + R * np.sin(t) * .7, -1.2, 1.5); o = surf(K, 'patch', .752 * pow_(np.cos(b_), .72) * pow_(np.cos(a), .72), .312 * pow_(np.cos(b_), .72) * pow_(np.sin(a), .72), .372 * pow_(np.sin(b_), .72), D, par=e); o.location = (0, 0, .98)
    for x, y in ((.52, .17), (.52, -.17), (-.56, .18), (-.56, -.18)): d = g.uniform(-.09, .09); tube(K, [(x, y, .80), (x + d * .5, y, .42), (x + d, y, .06)], .062, W, 'cow', e); K.lathe('hoof', [(0, 0), (.075, 0), (.062, .10), (0, .10)], D, 16, loc=(x + d, y, 0), par=e)
    hx, hz = (1.06, .30) if graze else (1.06, 1.36); tube(K, [(.60, 0, 1.12), (.86, 0, .86 if graze else 1.26), (hx - .04, 0, hz + (.16 if graze else .0))], .135, W, 'cow', e); h = K.empty('head', (hx, 0, hz), par=e); h.rotation_euler = (0, 1.15 if graze else .55, 0); blob(K, 'cow', W, (.10, 0, 0), (.26, .105, .125), h, .85); blob(K, 'patch', D, (.31, 0, -.012), (.075, .085, .085), h, .85); blob(K, 'patch', D, (.02, 0, .06), (.12, .112, .085), h, .9)
    for d in (-1, 1): tube(K, [(-.08, d * .07, .10), (-.10, d * .17, .16), (-.03, d * .20, .26)], .020, tone(K, 'horn', .80), 'horn', h); blob(K, 'patch', D, (-.10, d * .19, .03), (.05, .10, .03), h, .9, (0, 0, d * .3))
    tube(K, [(-.74, 0, 1.22), (-.86, 0, 1.0), (-.84, .03, .55)], .018, W, 'cow', e); blob(K, 'patch', D, (-.84, .03, .48), (.03, .03, .10), e, 1.); return e
def hill(K, name='grass', light=.62, z=1.9, y=15., w=11., d=9., base=0., size=60, off=0., y0=-6.):
    """a green hillside; gives the height of the ground at x, y"""
    f = lambda x, y_: base + z * np.exp(-(((x - off) / w) ** 2 + ((y_ - y) / d) ** 2)) + .05 * np.sin(x * .9 + 1) * np.cos(y_ * .7); X, Y = np.meshgrid(np.linspace(-size, size, 160), np.linspace(y0, size, 160)); surf(K, name, X, Y, f(X, Y), tone(K, f'{name}{light}', light)); return f
def tufts(K, f, n, x, y, seed=1, keep=lambda x, y: True, h=.16):
    g = np.random.default_rng(seed); V_, F = [], []
    for i in range(n):
        a, b = g.uniform(*x), y[0] + (y[1] - y[0]) * g.random() ** 1.5
        if not keep(a, b): continue
        for j in range(5): q = g.uniform(-.5, .5); u = a + g.uniform(-.09, .09); n_ = len(V_); z = float(f(a, b)); V_ += [(u - .012, b, z - .02), (u + .012, b, z - .02), (u + q * h * 1.2, b, z + h * g.uniform(.6, 1.2))]; F.append((n_, n_ + 1, n_ + 2))
    K.mesh('tuft', V_, F, tone(K, 'tuft', .05), False)
def stick(K, x, y, z=0., h=1.7, tilt=.06):
    """a shepherd's stick, planted in the ground"""
    e = K.empty('stick', (x, y, z)); e.rotation_euler = (0, tilt, 0); tube(K, [(0, 0, -.1), (0, 0, h * .8), (.01, 0, h), (.09, 0, h + .13), (.20, 0, h + .06), (.21, 0, h - .06)], .024, tone(K, 'beam', .24), 'stick', e); return e
def wall_(K, x0, x1, y=0., h=.95, d=.42, seed=1, name='stone'):
    """a dry stone wall"""
    s = land(K); g = np.random.default_rng(seed); z = 0.; r = 0
    while z < h - .02:
        t = .19 + .05 * g.random(); x = x0 - .15 * (r % 2)
        while x < x1: w = g.uniform(.24, .48); s.stone((w * 1.06, d, t * 1.10), int(g.integers(1, 14)), name, tone=.58 + .22 * g.random(), loc=(x + w / 2, y + g.uniform(-.02, .02), z + t / 2), rot=(0, 0, g.uniform(-.05, .05))); x += w
        z += t * .96; r += 1
    return z
def gate(K, x=0., y=0., w=1.7, ajar=0., posts=True):
    """a field gate: five bars and one slanting brace; it opens away from us"""
    W = tone(K, 'gatewood', .46); P = tone(K, 'beam', .30)
    if posts: [K.box('post', (.17, .17, 1.45), P, .01, loc=(x + d * (w / 2 + .10), y, .70)) for d in (-1, 1)]
    e = K.empty('gate', (x - w / 2, y, 0)); e.rotation_euler = (0, 0, ajar); [K.box('bar', (w, .05, .085), W, .006, loc=(w / 2, 0, .24 + .215 * i), par=e) for i in range(5)]; [K.box('bar', (.09, .06, 1.02), W, .006, loc=(q, -.01, .67), par=e) for q in (.05, w - .05)]; a = math.atan2(.80, w - .16); K.box('bar', (math.hypot(.80, w - .16), .05, .075), W, .006, loc=(w / 2, -.045, .67), rot=(0, -a, 0), par=e); return e
def herd(K, f, P, s=1.): return [cow(K, (x, y, float(f(x, y)) - .02), r, s, i + 2, gz) for i, (x, y, r, gz) in enumerate(P)]
@stage
def bag(b, K):
    """a small bag of grain on an empty wall"""
    slab(K, .84, 30, 30, bump=(3, .4, .03)); h = wall_(K, -4, 4, .9, .92, .5, 3); sack(K, (.04, .90, h - .01), .3, .62, .9, .86, seed=2); wheat(K, (-.30, .84, h - .01), .07, .02, 16, 4, 1.8); X, Y = np.meshgrid(np.linspace(-20, 20, 60), np.linspace(6, 20, 20)); surf(K, 'far', X, Y, .9 * np.exp(-((X - 3) / 6) ** 2) + .6 * np.exp(-((X + 6) / 5) ** 2) - .1, tone(K, 'far', .70)); sunlight(K, 214, 34, fill=.08)
V('bag', 'bag', ((.26, -1.35, 1.52), (.03, .9, .97)), ((.18, -1.0, 1.44), (.03, .9, .98)), (33, 33), sky='brush', hz=.50)
@stage
def grow(b, K):
    """the grain in the ground, coming up: one, then rows of them"""
    slab(K, .84, 30, 30, bump=(6, .5, .03)); g = np.random.default_rng(3); T = []
    for r in range(8):
        y = -.55 + r * .62; n = 1 if r == 0 else 4 + r
        for i in range(n):
            x = (i - (n - 1) / 2) * .52 + g.uniform(-.04, .04); e = K.empty('plant', (x, y + g.uniform(-.04, .04), 0)); q = (1.25 if r == 0 else 1.) * g.uniform(.9, 1.1); M = tone(K, 'grass.6', .60)
            for j, (a, l, z) in enumerate(((.2, .30, .10), (2.5, .30, .15), (4.3, .22, .20), (1.4, .20, .24))): t = np.linspace(0, 1, 12); d = np.array([math.cos(a), math.sin(a), 0]); w = np.array([-math.sin(a), math.cos(a), 0]); v, h = np.meshgrid(t, [-1, 0, 1]); R = l * v; H = z + l * (1.35 * v - 1.15 * v ** 2); S_ = .036 * np.sin(np.pi * np.clip(v ** .7 * .94 + .05, 0, 1)) * h; surf(K, 'grass', R * d[0] + S_ * w[0], R * d[1] + S_ * w[1], H + .02 * np.abs(h) * v, M, par=e)
            tube(K, [(0, 0, 0), (.01, 0, .16), (0, 0, .34)], .010, M, 'grass', e); e.scale = (q,) * 3; e.rotation_euler = (0, 0, g.uniform(0, 6)); T.append((e, q, .15 + r * .17 + .1 * g.random()))
        if r: K.box('furrow', (12, .05, .012), tone(K, 'furrow', .40), 0, loc=(0, y - .16, .004))
    sunlight(K, 214, 48, fill=.12); return dict(p=T)
@moves
def mv_grow(T, K, k, u): t = u * k['secs']; [setattr(e, 'scale', (max(.001, q * ease(a, a + .7, t)),) * 3) for e, q, a in T['p']]
V('grow', 'grow', ((.10, -2.0, 1.55), (.0, .95, .62)), ((.06, -2.0, 1.75), (.0, 1.05, .62)), (30, 30), spot='!grass', sky='paper')
@stage
def many(b, K):
    f = hill(K); g = np.random.default_rng(5); P = [(-1.5, 2.6, .3, 0), (1.7, 3.8, 2.7, 1)]; q = 0
    while len(P) < 17 and q < 900:
        q += 1; x, y = g.uniform(-6, 6), 5.2 + 9.5 * g.random()
        if abs(x) < .55 * y and all((x - a) ** 2 + ((y - b_) * .8) ** 2 > 2.3 for a, b_, *_ in P) and math.hypot(x - .3, y - 14.2) > 1.6: P.append((x, y, g.uniform(-.5, .5) + (math.pi if g.random() < .5 else 0), g.random() < .5))
    herd(K, f, P); stick(K, .3, 13.6, float(f(.3, 13.6)), 2.2); tufts(K, f, 260, (-6, 6), (-1, 13), 2); sunlight(K, 214, 46, fill=.16)
V('many', 'many', ((.2, -3.4, 2.9), (0, 6.2, 1.35)), ((.1, -2.6, 2.8), (0, 6.2, 1.35)), (36, 36), spot='!grass', sky='paper')
@stage
def back(b, K):
    """somebody at the gate, asking: sandals and an empty hand's worth of sack"""
    f = lambda x, y: 0; slab(K, .84, 30, 30, bump=(3, .4, .03)); [wall_(K, a, c, 0, .95, .42, i) for i, (a, c) in enumerate(((-4.2, -1.05), (1.05, 4.2)))]; gate(K); [cow(K, q, a, 1., i + 3, z) for i, (q, a, z) in enumerate((((-.9, 2.6, 0), .3, 0), ((1.3, 3.6, 0), 2.9, 0), ((-2.3, 4.6, 0), .1, 1)))]; shoes(K, (-.08, -1.15, 0), -.03, 1.6, light=.26, seed=5); limp(K, (.52, -1.18, 0), .3, .62, seed=2); sunlight(K, 214, 42, fill=.08)
V('back', 'back', ((.10, -3.5, 1.75), (0, 0, .72)), ((.07, -3.0, 1.65), (0, 0, .72)), (34, 34), sky='brush', hz=.40)
@stage
def keep(b, K):
    slab(K, .84, 30, 30, bump=(3, .4, .03)); [wall_(K, a, c, .6, 1.25, .42, i) for i, (a, c) in enumerate(((-4.2, .0), (.0, 4.2)))]; sack(K, (0, -.75, 0), .3, .72, .9, .86, seed=2); sunlight(K, 214, 42, fill=.08); [cow(K, (x, 1.9, .30), r, 1., i + 3) for i, (x, r) in enumerate(((-1.62, .22), (1.72, 2.95)))]
V('keep', 'keep', ((.10, -3.6, 1.35), (0, 0, .82)), ((.07, -3.25, 1.30), (0, 0, .82)), (32, 32), sky='paper')
@stage
def give(b, K):
    f = hill(K, z=1.5, y=13, w=9, d=7); [wall_(K, a, c, 0, .95, .42, i) for i, (a, c) in enumerate(((-4.2, -1.05), (1.05, 4.2)))]; gate(K, ajar=1.75); herd(K, f, ((-.1, 3.0, 1.9, 0), (-1.9, 5.4, .3, 1), (1.6, 6.2, 2.8, 0), (-.4, 8.4, .2, 1), (2.8, 9.4, .4, 0), (-3.2, 9.8, 2.9, 0))); sunlight(K, 214, 42, fill=.12)
V('give', 'give', ((.10, -3.9, 1.75), (0, 0, .82)), ((.07, -3.5, 1.68), (0, 0, .82)), (32, 32), spot='!grass', sky='paper')
@stage
def leave(b, K):
    """the herd walks out through the gate, towards us"""
    f = hill(K, z=1.7, y=16, w=11, d=8); [wall_(K, a, c, 0, .95, .42, i) for i, (a, c) in enumerate(((-6, -1.75), (1.75, 6)))]; gate(K, w=3.1, ajar=1.9); g = np.random.default_rng(8); O = [(cow(K, (0, 0, 0), -math.pi / 2 + g.uniform(-.12, .12), 1., i + 2), (.78 * (-1) ** i + g.uniform(-.15, .15)), 1.0 + i * 1.75) for i in range(9)]; s = stick(K, 0, 0, 0, 2.0, .10); tufts(K, f, 200, (-6, 6), (2, 13), 2, lambda x, y: abs(x) > 1.9); sunlight(K, 214, 46, fill=.16); return dict(o=O, s=s, f=f)
@moves
def mv_leave(T, K, k, u):
    t = u * k['secs']; f = T['f']
    for i, (e, x, y) in enumerate(T['o']): p = y - 1.05 * t; e.location = (x, p, float(f(x, p)) - .02 + .025 * abs(math.sin(4.2 * t + i))); e.rotation_euler[1] = .02 * math.sin(4.2 * t + i); [setattr(c, 'hide_render', p < -4.4) for c in e.children_recursive]
    p = 17.6 - 1.05 * t; T['s'].location = (.2, p, float(f(.2, p)) + .10 * abs(math.sin(2.1 * t)))
V('leave', 'leave', ((.9, -6.4, 2.9), (0, 3.2, 1.25)), ((.7, -6.2, 2.85), (0, 3.2, 1.25)), (36, 36), spot='!grass', sky='paper', step=2)
@stage
def none(b, K):
    f = hill(K, z=1.7, y=16, w=11, d=8); [wall_(K, a, c, 0, .95, .42, i) for i, (a, c) in enumerate(((-6, -1.75), (1.75, 6)))]; gate(K, w=3.1, ajar=1.9); g = np.random.default_rng(4); tufts(K, f, 260, (-6, 6), (2, 13), 2, lambda x, y: abs(x) > 1.6)
    for i in range(70): y = -3.2 + 15 * g.random(); x = g.uniform(-1.1, 1.1); o = K.lathe('hoofprint', [(0, .001), (.105, .001)], tone(K, 'hoofprint', .10), 16, loc=(x, y, float(f(x, y)) + .012)); o.scale = (.7, 1, 1)
    sunlight(K, 236, 28, fill=.14)
V('none', 'none', ((.9, -6.4, 2.9), (0, 3.2, 1.25)), ((.5, -5.4, 2.6), (0, 3.2, 1.25)), (36, 36), spot='!grass', sky='paper')
def cave(K, light=.10, seed=4):
    """a cave seen from inside: rough walls round a mouth; gives the outline of the mouth"""
    a = np.linspace(0, TAU, 220); g = np.random.default_rng(seed); w = sum(q * np.sin(k * a + p) for k, q, p in ((2, .10, .4), (3, .08, 2.), (5, .05, 1.), (9, .03, 3.), (17, .015, 0))); R = 1.0 + w; ox, oz = R * 1.05 * np.cos(a), 1.12 + R * 1.28 * np.sin(a); q = np.linspace(0, 1, 46)[:, None]; k = 1 + 3.4 * q ** 1.2; n = sum(h * np.sin(f * a[None] + 7 * q * j + j) for j, (f, h) in enumerate(((5, .22), (9, .14), (14, .09), (23, .06)), 1)) * (.15 + q); X, Z = ox * (k + .25 * n), 1.12 + (oz - 1.12) * (k + .25 * n); Y = 1.4 - 4.6 * q ** .8 + .5 * n; surf(K, 'rockwall', X, Y, np.maximum(Z, -.02 + .05 * n), tone(K, 'rockwall', light)); slab(K, light, 9, 9, loc=(0, -2.5)); return ox, oz
@stage
def shut(b, K):
    """night in a cave: a rock has closed it; one hair of light"""
    cave(K, .30); s = land(K); o = s.stone((3.0, 1.7, 3.5), 5, 'rock', tone=.30, loc=(-.30, 2.15, .95), rot=(.1, .1, .3)); K.box('sky', (12, .1, 9), tone(K, 'bright', .98, emit=1.6), 0, loc=(0, 5.5, 2.6)); K.world('#ffffff', .012); K.sun((-.35, -.8, -.45), 5., ang=.003)
V('shut', 'shut', ((.25, -4.6, 1.25), (0, 1, 1.45)), ((.18, -4.1, 1.22), (0, 1, 1.45)), (38, 38), ex=-3.4, sky='black')
V('hair', 'shut', ((.55, -2.6, 1.30), (.95, 1.2, 2.0)), ((.62, -1.7, 1.45), (.98, 1.2, 2.05)), (32, 32), ex=-3.4, sky='black')
@stage
def free(b, K):
    """the rock rolls away, and outside it is green"""
    cave(K, .30); s = land(K); e = K.empty('roll', (0, 2.15, 1.05)); o = s.stone((3.1, 1.5, 3.3), 5, 'rock', tone=.42, loc=(0, 0, 0), rot=(.1, .1, .3)); o.parent = e; f = hill(K, z=2.0, y=16, w=8, d=7, off=1.5, y0=1.7); g = np.random.default_rng(4); K.box('sky', (60, .1, 40), tone(K, 'bright', .98, emit=1.4), 0, loc=(0, 45, 8)); tufts(K, f, 240, (-4, 5), (4, 14), 2)
    for i in range(60): y = 3.5 + 11 * g.random(); x = .3 + .11 * y + g.uniform(-.7, .7); o = K.lathe('hoofprint', [(0, .001), (.12, .001)], tone(K, 'hoofprint', .10), 16, loc=(x, y, float(f(x, y)) + .015)); o.scale = (.7, 1.3, 1)
    K.world('#ffffff', .05); K.sun((-.35, -.8, -.6), 4., ang=.003); return dict(e=e)
@moves
def mv_free(T, K, k, u): q = ease(.2, 2.6, u * k['secs']); T['e'].location[0] = -.0 - 3.6 * q; T['e'].rotation_euler = (0, -2.3 * q, 0)
V('free', 'free', ((.25, -4.6, 1.25), (0, 1, 1.45)), ((.14, -3.6, 1.30), (0, 1, 1.45)), (38, 38), spot='!grass', sky='black')
cell(0, '0.0 0.1', 'bag')
cell(1, '1.0 1.1', 'grow many', cut=.62, sea=1.)
cell(2, '1.2', 'back')
ask(5, ('keep', 'KEEP QUIET', 'تسكت'), ('give', 'GIVE IT ALL', 'تعطيه كل شيء'))
cell(4, '3.0 3.1 3.2', 'leave', sea=1.)
cell(3, '3.3', 'none', sea=1.)
cell(6, '4.0', 'shut')
cell(7, '4.1', 'hair')
cell(8, '5.0 5.1', 'free', sea=1.)
