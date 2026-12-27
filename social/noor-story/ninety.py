from storyplaces import *
begin('ninety', ['He killed ninety', 'nine people'], ('Read it in Sahih al-Bukhari, 3470', 'اقرأها في صحيح البخاري ومسلم'), verse={10: dict(part='aaqib-039053', a=0.00, b=25.56, t=[0.0, 8.18, 12.87, 19.17], ar='0-5 6-10 11-15 16-19', en=['Say, “O My servants who have transgressed against', 'themselves [by sinning], do not despair of the mercy', 'of Allah. Indeed, Allah forgives all sins. Indeed, it', 'is He who is the Forgiving, the Merciful.”'], ref="Qur'an 39:53")})
G = lambda X, Z: X * 0.
def village(e, V, x, z, n, seed, lit, windows=0., w=17, tw=1.7):  # low houses close together; windows: how brightly their lamps burn
    r = np.random.default_rng(seed); L = sorted([(z + r.uniform(-7, 7), x + r.uniform(-1, 1) * w, r.uniform(3.4, 6), r.uniform(3, 6.4), i) for i in range(n)], reverse=True)
    for zz, xx_, d, h, i in L:
        if abs(xx_ - x) < 2.6 and zz < z + 2: xx_ += 5
        if zz < V.z + 2.5: continue
        cube(e, V, xx_ - d / 2, zz, d, d * .8, h, 0, lit, seed + i, doors=False); X, Y, s = V.xy(xx_, zz - .02)
        for j in range(1 + i % 2):
            a, b = X + (-.22 + .44 * j) * d * s * .8, Y - (.55 + .1 * (i % 3)) * h * s; u, v = .30 * s, .46 * s; e.fill([(a - u, b - v), (a + u, b - v), (a + u, b + v), (a - u, b + v)], .03 + 1. * windows, edge=3 if s > 9 else 1)
            if windows > .1: y0, x0 = max(0, int(b - 6 * v)), max(0, int(a - 7 * u)); q = np.s_[y0:max(y0, int(b + 6 * v)), x0:max(x0, int(a + 7 * u))]; g = np.exp(-((xx[q] - a) / (3.4 * u)) ** 2 - ((yy[q] - b) / (3. * v)) ** 2) * windows; e.w[q] = np.maximum(e.w[q], g); e.t[q] = np.clip(e.t[q] + .5 * g, 0, 1.03)
def way(e, V, tone=.72, z0=None, z1=150, w=1.7): P = [(1.6 * math.sin(z / 24.), z) for z in np.geomspace(z0 or V.z + 1.2, z1, 60)]; e.fill([V.xy(x - w, z, .02)[:2] for x, z in P] + [V.xy(x + w, z, .02)[:2] for x, z in P][::-1], tone, lambda X, Y: Y + 3 * np.sin(X / 50), edge=0)
wx = lambda z: 1.6 * math.sin(z / 24.)
def road(e, up=15., hz=330, day=.30, near=17., far=92., z=0., glow=1., f_=1150, prints=None, tone=(.05, .62), yaw=0., stars=.5):  # the long road: a dark town at the near end, a town with lamps at the far end
    V = View(0, up, z, yaw, hz, f_); heaven(e, V, day, f.t, .35, stars=stars, seed=91); h = lambda X, Z: .5 * fbm(X, Z, 26) * step(4, 14, np.abs(X)) + 70 * step(170, 420, Z) * ridges(X, Z, 160, 6, .5, 4); land(e, V, h, sun=(.5, .45, .5), far=2600, haze=1500, tone=tone); way(e, V, tone[1] * 1.25); village(e, V, wx(far), far, 17, 3, tone[1] * 1.0, glow, 24)
    if prints: tread_(e, V, prints)
    near is not None and village(e, V, wx(near) if near < 40 else 0, near, 9, 8, tone[1] * .55, 0., 13); return V
def tread_(e, V, q, dk=.10):  # prints of sandals along the road from z0 as far as z1; drag: the last one is long
    z0, z1, drag = q
    for i, z in enumerate(np.arange(z0, z1, .80)):
        x = wx(z) + .24 * (1 if i % 2 else -1); X, Y, s = V.xy(x, z, .03); k = s * V.y / max(.5, z - V.z); last = drag and z + .80 >= z1
        if Y > 1320: continue  # none where the words stand
        for c, a_, b_ in ((.12, .12, .20 if not last else .62), (-.18, .10, .10)): X, Y, s = V.xy(x, z + c + (.45 if last and c > 0 else 0), .03); e.fill(arc(X, Y, max(1.6, a_ * s), max(1.2, b_ * k), 0, 6.283, 18), dk, edge=0)
@pic(push=(1.05, 1, 540, 850))
def _(e, u):
    V = road(e, up=26, hz=120, near=24, far=96, day=.25); k = min(1, max(0, u - .5) / 2.4); pairs(e, V, [(wx(54) - .1, 54, 20)], 1.5)
    P = [V.xy(wx(z) + 2.7, z, .05)[:2] for z in np.linspace(30, 30 + 58 * k, 40)]; k > .02 and cord(e, P, 6)
def wall(e, lit=1.): room(e, .40 * lit, 1500, lamp=(260, 640, 640, 1.0), t=f.t, seed=92, bricks=False, floor=.4); e.v = e.v + 6 * NZ
def tally(e, n, x0=90, y0=250, lit=1.):  # scratches in fives
    r = np.random.default_rng(4)
    for i in range(int(np.ceil(n))):
        g, j = divmod(i, 5); c, q = g % 5, g // 5; x, y = x0 + 188 * c, y0 + 265 * q; a = min(1, n - i); jit = r.uniform(-5, 5, 4)
        L = ((x + 30 * j + jit[0], y + jit[1]), (x + 30 * j + jit[2], y + 150 + jit[3])) if j < 4 else ((x - 24, y + 128 + jit[0]), (x + 116, y + 18 + jit[1])); A_, B_ = map(np.array, L); B_ = A_ + (B_ - A_) * a; d = (B_ - A_) / (np.hypot(*(B_ - A_)) + .01); m = np.array([-d[1], d[0]]); e.fill([A_, (A_ + B_) / 2 + m * 6.5, B_, (A_ + B_) / 2 - m * 6.5], .02, edge=0); e.line([A_ + m * 8, (A_ + B_) / 2 + m * 11, B_ + m * 4], 3, 0); e.fill([A_ + m * 7, (A_ + B_) / 2 + m * 12, B_ + m * 5, (A_ + B_) / 2 + m * 7], 1.0, edge=0)
@pic(push=(1.10, 1.0, 860, 1250))
def _(e, u): wall(e); n = 99 * min(1, .55 + .45 * e_(u / 2.6)); tally(e, n)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    def A(e):
        o = .40 * e_((u - .2) / 1.0) * (1 - on('no', .5, .1)); V = View(0, 1.7, .5 * u, 0, 760, 1300); h = lambda X, Z: .3 * fbm(X, Z, 16) * step(2, 8, np.abs(X)) + 60 * step(60, 220, Z) * ridges(X, Z, 90, 6, .5, 7); heaven(e, V, .55, f.t, .5, seed=93); land(e, V, h, sun=(-.6, .4, -.2), far=1800, haze=1400, tone=(.05, .85)); e.fill([V.xy(x, z, .02)[:2] for x, z in ((-.7, V.z + 1.4), (.7, V.z + 1.4), (.5, 13), (-.5, 13))], .92, lambda X, Y: Y, edge=0); stones(e, V, h, 40)
        cube(e, V, -2.8, 13, 5.6, 4, 3.3, 0, .8, 5, doors=False); X, Y, s = V.xy(0, 12.98); e.fill([(X - .55 * s, Y), (X - .55 * s, Y - 2.1 * s), (X + .55 * s, Y - 2.1 * s), (X + .55 * s, Y)], .04, edge=5); a = 1.35 * o / .4; quad(e, V, [(-.55, 12.97, 0), (-.55 + 1.1 * math.cos(a), 12.97 - 1.1 * math.sin(a), 0), (-.55 + 1.1 * math.cos(a), 12.97 - 1.1 * math.sin(a), 2.1), (-.55, 12.97, 2.1)], .42, lambda X, Y: X, 5); put(e, tree(4, .4), *V.xy(4.6, 15, ground(h, 4.6, 15))[:2], h=5 * V.xy(0, 15)[2], lit=.9)
    def B2(e): wall(e); tally(e, 99 + on('hundred', .5, -.4))
    turn(e, 'killed', A, B2, 1., -.6)
@pic(push=(1, 1.08, 560, 800))
def _(e, u): boards(e, .42, (300, 420, 700)); put(e, dagger(), 540, 800, h=170, rot=-24, mid=True, lit=1., sh=.55); r = np.random.default_rng(5); [e.fill(arc(r.uniform(0, W), (r.uniform(0, 1500) + f.t * r.uniform(26, 60)) % 1500, 4, 3, 0, 6.283, 7), 1.02, edge=0) for _ in range(70)]
@pic(push=(1, 1.06, 700, 850))
def _(e, u):
    room(e, .34, 1230, lamp=(420, 900, 560, 1.05), t=f.t, seed=94, bricks=False, floor=.5); V = View(0, 1.7, 0, 0, 760, 1300)
    def out(g): heaven(g, V, .92, f.t, .4, seed=95); flat(g, V, tone=(.2, 1.)); way(g, V, 1.0, 2.2, 90, .8)
    shelves(e, (520, 880), (420, 800, 520), 7); e.t[:930, 590:] = .34; e.v[:930, 590:] = (yy + 9 * np.sin(xx / 60) + 4 * NZ)[:930, 590:]; e.o[:930, 590:] = 0; e.w[:930, 590:] *= .6
    e.fill([(610, 1234), (610, 380), (1000, 380), (1000, 1234)], .6, edge=6); opening(e, [(650, 1232), (650, 420), (960, 420), (960, 1232)], out); e.fill([(960, 1232), (960, 420), (1090, 330), (1090, 1340)], .40, lambda X, Y: X, edge=5); e.fill([(650, 1234), (960, 1234), (900, 1500), (430, 1500)], .98, lambda X, Y: Y + 3 * np.sin(X / 60), edge=0, soft=3)
    e.fill([(-9, 1130), (540, 1130), (540, 1180), (-9, 1180)], .56, lambda X, Y: Y, edge=5); [e.line([(x, 1180), (x - 6, 1360)], 26, 220) for x in (60, 490)]; put(e, prop('lantern'), 420, 1130, h=260, lit=1.1); e.fill(curve([(60, 1112), (190, 1092), (300, 1108), (310, 1130), (60, 1130)], 40), .96, lambda X, Y: Y, edge=4); [e.line([(90, 1112 - q), (285, 1108 - q)], 3, 120) for q in (0, 7)]
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    oldmap(e); A_, B_ = (300, 1130), (770, 440); g_ = on('that', 2.4, -.4); C = curve([A_, (420, 1000), (380, 850), (600, 740), (560, 600), B_], 80, False); e.line(C, 15, 90); e.line(C, 5, 255)
    for (x, y), t_, s0 in ((A_, .20, 2), (B_, .92, 5)):
        r = np.random.default_rng(s0)
        for i in range(7): a, b = x + (i % 4 - 1.6) * 62 + 20 * (i // 4), y + 34 - 58 * (i // 4) * 1. + r.uniform(-8, 8); w, h = r.uniform(46, 62), r.uniform(50, 78); o = 58 * (1 - i // 4); e.fill([(a, b + o), (a, b + o - h), (a + w, b + o - h), (a + w, b + o)], t_, lambda X, Y: X * (t_ < .5) + Y, edge=4); e.fill([(a + w * .36, b + o - h * .35), (a + w * .36, b + o - h * .72), (a + w * .64, b + o - h * .72), (a + w * .64, b + o - h * .35)], .02 if t_ < .5 else 1.03, edge=3)
    x, y = C[int(79 * g_)]; L = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * 250 ** 2)); e.t = np.clip(e.t * (.42 + .72 * L), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .75 * L).astype(np.float32); lampdish(e, x + 150, y + 170, 80, 1., f.t); lift(e, 80)
@pic(push=(1, 1.06, 540, 900))
def _(e, u): d = on('dying', 1.4, -.4); V = road(e, up=7, hz=430, near=None, far=88, day=.26, z=0, prints=None); tread_(e, V, (5.2, min(5.2 + 4.2 * u, 27.), d > .3))
@pic(push=(1, 1.03, 540, 850))
def _(e, u): a = math.sin(u * .55); V = road(e, up=20 + 3 * a, hz=240 - 70 * a, near=22, far=92, day=.24); tread_(e, V, (30, 55, True), .05)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    k = min(1, u / 2.6); V = road(e, up=5.2, hz=380, near=None, far=88, day=.26); tread_(e, V, (4.6, 14.2, True)); P = [V.xy(wx(z) + 1.25, z, .05)[:2] for z in np.linspace(3.6, 3.6 + 68 * k ** 1.6, 60)]; cord(e, P, 9); X, Y, s = V.xy(wx(14.) + 1.25, 14., .05); m = on('closer', .6, -1.6); m > 0 and e.fill(arc(X, Y, .22 * s * m, .13 * s * m, 0, 6.283, 24), .02, edge=5)
@pic(push=(1, 1.02, 540, 850))
def _(e, u):
    a = on('come', 4.2, -.4); b = on('move', 3.6, -.6); j = 5 * math.sin(f.t * 43) * max(math.sin(math.pi * a), math.sin(math.pi * b)); V = road(e, up=20, hz=240, near=22 - 7.5 * b, far=92 - 30 * a, day=.24); tread_(e, V, (30, 48, True), .05); X, Y, s = V.xy(0, 92 - 30 * a - 9); dust(e, X, Y + 20, 900, 60, .6 * math.sin(math.pi * a), 3); X, Y, s = V.xy(0, 22 - 7.5 * b + 8); dust(e, X, Y, 1100, 90, .5 * math.sin(math.pi * b), 5); e.t = np.roll(e.t, int(j), 1); e.o = np.roll(e.o, int(j), 1)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    k = on('hand', 1.4, -.9); soil(e, .70, 0, 30, 8); Y_ = lambda x: 790 + 14 * math.sin(x / 170); cord(e, [(x, Y_(x)) for x in range(-20, W + 40, 20)], 20)
    for x in (470, 690): y = Y_(x); e.fill([(x - 13, y - 34), (x + 13, y - 34), (x + 13, y + 34), (x - 13, y + 34)], .04, edge=0); k > .02 and e.line([(x, y + 60), (x, y + 60 + 150 * k)], 5, 200)
    if k > .02: e.line([(476, 965), (476 + 208 * k, 965)], 5, 200); [e.fill([(x, 965), (x - d * 22, 953), (x - d * 22, 977)], .02) for x, d in ((474, -1), (686, 1)) if k > .95]
    q = f.t > quiet()[0] - .2 and e_((f.t - quiet()[0] + .2) / 2.5); 0 < q and (e.__setattr__('t', np.clip(e.t * (1 - .25 * q), 0, 1).astype(np.float32)), e.__setattr__('w', np.maximum(e.w, .55 * q * np.exp(-((xx - 580) / 380) ** 2 - ((yy - 850) / 260) ** 2)).astype(np.float32)))
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    d = min(1, u / 7); V = View(0, 2.4, .15 * u, 0, 640, 1300); heaven(e, V, .55 + .35 * d, f.t, .4, seed=96); h = lambda X, Z: .4 * fbm(X, Z, 20) * step(3, 9, np.abs(X)) + 60 * step(90, 260, Z) * ridges(X, Z, 110, 6, .5, 4); land(e, V, h, sun=(.5, .4, .4), far=2000, haze=1500, tone=(.08, .75 + .22 * d)); e.fill([V.xy(x, z, .02)[:2] for x, z in ((-1.3, V.z + 1.2), (1.3, V.z + 1.2), (1.1, 17), (-1.1, 17))], .98, lambda X, Y: Y, edge=0); village(e, V, 0, 28, 14, 5, .8 + .2 * d, 1. - .75 * d, 14)
    for s in (-1, 1): quad(e, V, [(s * 1.5, 17, 0), (s * 14, 17, 0), (s * 14, 17, 2.9), (s * 1.5, 17, 2.9)], .84, lambda X, Y: Y + 4 * np.sin(X / 60), 5); quad(e, V, [(s * 1.5, 16.9, 0), (s * 2.3, 16.9, 0), (s * 2.3, 16.9, 4.2), (s * 1.5, 16.9, 4.2)], .72, lambda X, Y: X, 5); quad(e, V, [(s * 1.5, 16.95, 0), (s * 1.9, 15.6, 0), (s * 1.9, 15.6, 2.8), (s * 1.5, 16.95, 2.8)], .36, lambda X, Y: X, 4)
    quad(e, V, [(-2.3, 16.88, 4.2), (2.3, 16.88, 4.2), (2.3, 16.88, 4.9), (-2.3, 16.88, 4.9)], .78, lambda X, Y: Y, 5)
    for i, z in enumerate(np.arange(5.6, 10.9, .85)):  # his steps stop half way: he never arrived
        x = .20 * (1 if i % 2 else -1)
        if V.xy(x, z, .03)[1] > 1320: continue
        for c, a_, b_ in ((.12, .10, .19), (-.18, .085, .09)): X, Y, s = V.xy(x, z + c, .03); e.fill(arc(X, Y, max(1.6, a_ * s), max(1.2, b_ * s * V.y / (z - V.z)), 0, 6.283, 18), .20, edge=0)
finish()
