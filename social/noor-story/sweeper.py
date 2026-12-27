from storyplaces import *
begin('sweeper', ['The woman nobody', 'told him about'], ('Read it in Sahih al-Bukhari, 458', 'اقرأها في صحيح البخاري ومسلم'))
def leaves(e, L, k=1., lit=1.): [put(e, dryleaf(i), x, y, h=h, rot=r, mid=True, lit=lit, sh=.5) for i, (x, y, h, r) in enumerate(L[:int(round(len(L) * k))])]
@pic(push=(1.04, 1.12, 560, 900))
def _(e, u):
    room(e, .56, 1130, win=(230, 420, 120, 170), day=.95, seed=181, bricks=True, t=f.t, view=lambda g: yardview(230, 600, 80, 1., f.t)(g)); put(e, broom(), 720, 1262, h=900, rot=7, lit=1.); r = np.random.default_rng(3); L = [(620 + 260 * r.uniform() ** .7 + 60 * r.normal(), 1215 + 80 * r.uniform(), r.uniform(30, 48), r.uniform(-60, 60)) for _ in range(17)]; leaves(e, L); dust(e, 740, 1300, 420, 60, .35, 3)
    k = min(1., u / 2.8); q = 1 - (1 - k) ** 2; put(e, dryleaf(1), 120 + 420 * q, 1240 - 46 * abs(math.sin(5.5 * q)) * (1 - q), h=46, rot=520 * q, mid=True, lit=1.05, sh=.5)
def floor_(e, k, n=99, seed=28):
    """an earth floor from above, swept in half circles; k: how fresh the pattern is; n: how many strokes are done"""
    soil(e, .74, 0, 0, seed)
    if k > .01:
        for i in range(min(n, 24)):
            j, c = divmod(i, 3); x, y = (190 + 350 * c) if j % 2 == 0 else (890 - 350 * c), 1180 - 150 * j; d = np.hypot(xx - x, (yy - y) * 1.0); m = (d < 262) & (yy < y + 40); a = np.clip((262 - d) / 40, 0, 1) * k; e.v = np.where(m & (a > .35), d * 1.0 + 3 * NZ, e.v).astype(np.float32); e.t = np.where(m, e.t * (1 - a) + a * (.84 - .24 * (.5 + .5 * np.sin(d / 9.)) ** 3 - .10 * (d > 236)), e.t).astype(np.float32); e.o = np.where(m & (a > .5), 0, e.o).astype(np.uint8)
def tome(e, x, y, w, h, tone):  # a big closed book on a table, from above
    e.fill([(x - w / 2 + 26, y - h / 2 + 34), (x + w / 2 + 34, y - h / 2 + 34), (x + w / 2 + 34, y + h / 2 + 36), (x - w / 2 + 26, y + h / 2 + 36)], .10, soft=16); e.fill([(x - w / 2 + 6, y - h / 2 + 10), (x + w / 2 + 14, y - h / 2 + 10), (x + w / 2 + 14, y + h / 2 + 14), (x - w / 2 + 6, y + h / 2 + 14)], .92, lambda X, Y: Y, edge=4)
    e.fill([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], lambda X, Y: tone + .05 * np.sin(X / 37 + Y / 61), lambda X, Y: Y + .3 * X, edge=6); e.fill([(x - w / 2, y - h / 2), (x - w / 2 + 34, y - h / 2), (x - w / 2 + 34, y + h / 2), (x - w / 2, y + h / 2)], tone * .6, lambda X, Y: Y, edge=4)
    for k, t in ((56, 5), (72, 2)): P = [(x - w / 2 + k + 14, y - h / 2 + k - 22), (x + w / 2 - k + 22, y - h / 2 + k - 22), (x + w / 2 - k + 22, y + h / 2 - k + 22), (x - w / 2 + k + 14, y + h / 2 - k + 22)]; e.line(P + P[:1], t, 235)
    e.fill([(x - w / 2 + 96, y - 92), (x + w / 2 - 60, y - 92), (x + w / 2 - 60, y + 96), (x - w / 2 + 96, y + 96)], .97, lambda X, Y: Y, edge=4)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):  # the first mosque, dry leaves blowing out of it; then the two books that speak of her, then a page of the old reports
    def A(e):
        V = mosque(e, up=2.0, hz=600, z=.25 * u, lit=.9)
        for i in range(16): z = 3.6 + ((i * .77 + 3.2 * u) % 9.5); x, y, s = V.xy(1.9 * math.sin(i * 2.4) + .3 * math.sin(f.t * 2 + i), z); put(e, dryleaf(i % 4), x, y - 16 * abs(math.sin(f.t * 4 + i)), h=.16 * s, rot=60 * i + 160 * f.t, mid=True, lit=1., sh=.4)
    def B2(e):
        boards(e, .60, (240, 420, 820)); tome(e, 300, 700, 420, 620, .26); tome(e, 790, 730, 420, 620, .40); [label(q, x, y, 40, 1., False, 'c', ar=False) for q, x, y in (('Sahih', 318, 690), ('al-Bukhari', 318, 738), ('Sahih', 808, 720), ('Muslim', 808, 768))]
    def C(e): boards(e, .50, (300, 420, 760)); sheetof(e, 'swept', 540, 1210, 900, 2)
    if on('passed', 1.1, -.5) > 0: turn(e, 'passed', B2, C, 1.1, -.5)
    else: turn(e, 'famous', A, B2, 1.1, -.9)
@pic(push=(1, 1.05, 480, 850))
def _(e, u):
    d = u / 1.55; k = max(.0, 1 - u / 6.); floor_(e, k, 24); r = np.random.default_rng(5); day = .5 + .5 * math.cos(2 * math.pi * d); P = [[(120, 1700), (300, 1300), (640, 900), (900, 300)], [(1000, 1500), (700, 1200), (360, 760), (200, 100)], [(100, 700), (420, 640), (800, 760), (1100, 700)], [(560, 1800), (520, 1200), (620, 700), (480, 60)]]
    leaves(e, [(90 + 340 * r.uniform() ** 1.6, 90 + 420 * r.uniform() ** 1.6, r.uniform(34, 56), r.uniform(-180, 180)) for _ in range(34)], min(1., u / 6.5)); e.t = np.clip(e.t * (.40 + .56 * day), 0, 1.03).astype(np.float32)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    # the town by night: its windows go dark one by one; nobody wakes the Prophet
    n = on('night', 1.4, -.6); k = max(0., since('night', .2)) / 5.; V = View(0, 5.2, .4 * u, 0, 560, 1300); heaven(e, V, .60 - .52 * n, f.t, .4, seed=182, stars=.9 * n); flat(e, V, tone=(.05, .80 - .50 * n)); r = np.random.default_rng(4)
    for i, (x, z, w, d, h) in enumerate(sorted(((r.uniform(-1, 1) * (3 + .5 * z), z, r.uniform(4, 6), r.uniform(3, 5), r.uniform(2.6, 3.6)) for z in np.linspace(9, 60, 26)), key=lambda q: -q[1])): cube(e, V, x, z, w, d, h, 0, 1. - .62 * n, i, lamp=(.95 if n > .4 and k < .12 + .8 * ((i * .618) % 1) else 0.), open_=0)
    [palm(e, *V.xy(x, z)[:2], h * V.xy(x, z)[2], f.t, .03, i) for i, (x, z, h) in enumerate(((-9.5, 30, 7), (8.5, 24, 6.5), (-5.2, 13, 5.6)))]
def desk_(e): boards(e, .74)  # letters with seals on a table, from above, by day
def topmap(e, k):  # a map of Arabia on that table; k: how far it is rolled up from the right, then it is put aside
    x0, x1, y0, y1 = 110, 960, 470, 1290; r = max(0., min(1., k * 1.4)); X = x1 - (x1 - x0 - 30) * r; dx = -760 * max(0., (k - .72) / .28) ** 2
    if r < .985: P = [(x0, y0), (X, y0 + 6), (X, y1 - 4), (x0, y1)]; e.fill([(a + 12, b + 16) for a, b in P], .06, soft=12); G = E(1.); chart(G, 45.2, 22.6, 38); opening(e, P, lambda g: [setattr(g, q, getattr(G, q)) for q in ('t', 'v', 'o', 'w')])
    if r > .01: w = 30 + 34 * r; a = X + dx; e.fill([(a - w + 16, y0 + 10), (a + w + 26, y0 + 10), (a + w + 26, y1 + 26), (a - w + 16, y1 + 26)], .06, soft=14); e.fill([(a - w, y0 - 8), (a + w, y0 - 8), (a + w, y1 + 8), (a - w, y1 + 8)], lambda A, B: np.clip(1.0 - .62 * np.abs((A - a) / w + .3) ** 1.6, .1, 1), lambda A, B: A * 1.3 + B * .1, edge=6); r > .95 and e.fill([(a - w - 4, 850), (a + w + 4, 850), (a + w + 4, 896), (a - w - 4, 896)], .3, lambda A, B: B, edge=5)
@pic(push=(1.05, 1, 560, 800))
def _(e, u):
    desk_(e); topmap(e, min(1., max(0., since('show', -1.) / 1.7))); [put(e, sealed(), x, y, h=h, rot=r, mid=True, lit=.92) for x, y, h, r in ((210, 300, 190, -14), (520, 210, 170, 8), (900, 1180, 180, 24))]
def graves(X, Z, fresh=(1.5, 27.)):  # low mounds of earth with no names on them
    a = 0.
    for i in range(-3, 4):
        for j in range(9):
            x, z = i * 3.3 + .4 * math.sin(i * 5 + j * 3), 8 + 4.6 * j + .5 * math.sin(i * 7 + j)
            if z < 26: x += .9 + .5 * (1 if i > 0 else -1)
            if i == 0 and z < 26: continue  # the way between the graves
            if (x - fresh[0]) ** 2 + (z - fresh[1]) ** 2 > 9: a = a + .40 * np.clip(1 - ((X - x) / .72) ** 2 - ((Z - z) / 1.45) ** 2, 0, 1) ** .75
    return a + .56 * np.clip(1 - ((X - fresh[0]) / .80) ** 2 - ((Z - fresh[1]) / 1.55) ** 2, 0, 1) ** .75
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    k = e_(u / 7.5); fx, fz = 1.5, 27.; base = lambda X, Z: (.03 * fbm(X, Z, 6.)) + 40 * step(150, 340, Z) * ridges(X, Z, 170, 6, .5, 18); h = lambda X, Z: base(X, Z) + graves(X, Z); z0 = 9.; V = View(.6, 6.4, z0 - 2, .02, 470, 1250); heaven(e, V, .80, f.t, .6, seed=183); land(e, V, h, sun=(-.7, .34, -.2), far=3000, haze=1700, tone=(.10, .98), look=lambda X, Z, l, d: (.10 + .88 * step(.02, .92, l)) * (1 - .52 * np.exp(-((X - fx) / .9) ** 4 - ((Z - fz) / 1.6) ** 4)))
    r = np.random.default_rng(9)
    for i in range(260):
        x, z = r.uniform(-14, 14), r.uniform(3, 60)
        if z - z0 < 1.6 or (abs(x - fx) < 1.4 and abs(z - fz) < 2.2) or z - z0 > 30: continue
        X, Y, s = V.xy(x, z, ground(h, x, z)); l = .34 * s; -40 < X < W + 40 and [e.line([(X, Y), (X + d * l * .22 + .04 * l * math.sin(f.t * 1.6 + i), Y - l * (.8 + .3 * math.sin(i + d)))], max(1, int(.012 * s)), 200) for d in (-1.6, -.6, .5, 1.5)]
@pic(push=(1, 1.05, 620, 800))
def _(e, u):
    desk_(e); [put(e, sealed(), x, y, h=h, rot=r, mid=True, lit=.95) for x, y, h, r in ((210, 300, 190, -14), (520, 210, 170, 8), (860, 860, 180, 24))]; put(e, rollmap(), 480, 620, h=112, rot=-12, mid=True, lit=1.); put(e, sealed(), 330, 1010, h=190, rot=-30, mid=True, lit=.95)
    k = e_(u / 4.6); g = E(1.); soil(g, .84, 0, 0, 29); q = np.clip((k * 2.9 - 1.25 + .5 * NF + .5 * np.sin(xx / 210. + yy / 330.)) * 4, 0, 1); G = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 6); e.t = (e.t * (1 - G) + G * g.t).astype(np.float32); e.v = np.where(G > .5, g.v, e.v); e.o = (e.o * (1 - G) + g.o * G).astype(np.uint8); e.w = (e.w * (1 - .7 * G)).astype(np.float32)
    s = on('swept', 1.2, -1.6); H_ = art(120, 640, ('M44 10L78 10L88 632L34 632Z', .62), ('M40 60L82 60M40 90L82 90', .2, 6)); s > .01 and (put(e, H_, 660, 1110, h=620 * s, rot=16, lit=1.05, sh=.5), e.fill(curve([(560, 1120), (610, 1080), (700, 1076), (790, 1116), (700, 1150), (610, 1152)], 40), .80, lambda A, B: B + .3 * A, edge=0))
def book_(e, x, y, w, n, seed): r = np.random.default_rng(seed); [e.fill([(x + r.uniform(-14, 14) - w / 2, y - 52 * i), (x + w / 2 + r.uniform(-14, 14), y - 52 * i), (x + w / 2, y - 52 * i - 46), (x - w / 2, y - 52 * i - 46)], (.32, .56, .24, .44)[(i + seed) % 4], lambda A, B: B, edge=5) for i in range(n)]
@pic(push=(1, 1.07, 540, 880))
def _(e, u):
    room(e, .34, 860, lamp=(890, 560, 460, 1.1), t=f.t, seed=184, bricks=False, floor=.40); e.fill([(-9, 860), (W + 9, 860), (W + 9, 1330), (-9, 1330)], .46, lambda X, Y: Y + 4 * np.sin(X / 90), edge=6); e.fill([(-9, 1330), (W + 9, 1330), (W + 9, 1376), (-9, 1376)], .22, edge=5); book_(e, 160, 900, 260, 7, 1); book_(e, 430, 890, 220, 4, 2); lampdish(e, 880, 800, 80, 1., f.t); book_(e, 890, 880, 230, 1, 3)
    A, B, C, D = (150, 960), (930, 960), (1010, 1300), (70, 1300); m0, m1 = (540, 948), (540, 1290); e.fill([(a + 8, b + 16) for a, b in (A, B, C, D)], .06, soft=10); [e.fill(P, .97, lambda X, Y: Y + .02 * X, edge=5) for P in ((A, m0, m1, D), (m0, B, C, m1))]; T = lambda s, p, q: ((540 + s * (390 + 80 * q) * p), 954 + 340 * q)
    [e.line([T(s, .12, q), T(s, .90 if (i + (s > 0)) % 4 else .55, q)], 4, 130) for s in (-1, 1) for i, q in enumerate(np.linspace(.12, .90, 8)) if not (s > 0 and .36 < q < .66)]; k = max(0., u - .3) * 1.7; nmax = max(1., math.floor((at('name') - (f.t - u) - .5) * 1.7))
    if 0 < k < nmax:
        q = k % 1; c = math.cos(math.pi * q); h = 150 * math.sin(math.pi * q); e.fill([m0, (540 + 390 * c, 954 - h), (540 + 470 * c, 1294 - h), m1], .92 - .2 * math.sin(math.pi * q), lambda X, Y: Y + .02 * X, edge=5)
    label('Umm Mihjan', 768, 1034, 66, on('Here', .9, -.2), side='c', ar='أم محجن'); put(e, art(520, 40, ('M4 20L70 6L516 8L516 30L70 34Z', .58), ('M4 20L70 6L70 34Z', .2)), 660, 1322, h=30, rot=-3, mid=True, lit=1.); lift(e, 96)
@pic(push=(1, 1.08, 540, 820))
def _(e, u):
    V = View(0, 1.6, .25 * u, 0, 760, 1150); e.t[:] = .1; q = lambda P, t, v=None, ed=4: quad(e, V, P, t, v, ed); a, h, zb = 2.0, 3.0, 24.; fl = .92 + .08 * math.sin(f.t * 3); g = lambda z: .20 + .62 * fl * math.exp(-((z - 9) / 5.5) ** 2)
    for i in range(22, -1, -1):
        z = max(V.z + .4, i * 1.1); z2 = (i + 1) * 1.1; t = g((z + z2) / 2)
        if z2 <= V.z + .5: continue
        q([(-a, z, 0), (a, z, 0), (a, z2, 0), (-a, z2, 0)], t * .86 + .08 * (i % 2), lambda X, Y: Y, 0); q([(-a, z, h), (a, z, h), (a, z2, h), (-a, z2, h)], t * .7, lambda X, Y: Y, 0); [q([(s * a, z, 0), (s * a, z2, 0), (s * a, z2, h), (s * a, z, h)], t * (.95 if s < 0 else .76), lambda X, Y: Y * .4 + X * s * .3, 0) for s in (-1, 1)]
    q([(-a, zb, 0), (a, zb, 0), (a, zb, h), (-a, zb, h)], .16, None, 4); [e.line([V.xy(s * a, V.z + .5, y)[:2], V.xy(s * a, zb, y)[:2]], 5) for s in (-1, 1) for y in (0, .12, h)]
    for z in (5.5, 9.5, 13.5, 17.5): [q([(s * a * .998, z, 0), (s * a * .998, z + 1.3, 0), (s * a * .998, z + 1.3, 2.2), (s * a * .998, z, 2.2)], .42 * (g(z) + .3), lambda X, Y: X, 4) for s in (-1, 1)]
    for z in (4., 9., 14., 19.): on_ = z == 9.; q([(-.55, z, h - .02), (.55, z, h - .02), (.55, z + 1.1, h - .02), (-.55, z + 1.1, h - .02)], 1.03 if on_ else .28, None, 4)
    X, Y, s = V.xy(0, 9.5, h); k = np.exp(-((xx - X) / 150) ** 2 - ((yy - Y) / 70) ** 2) * fl; e.w = np.maximum(e.w, .95 * k).astype(np.float32); e.t = np.clip(e.t + .3 * k, 0, 1.03).astype(np.float32); G = np.exp(-((xx - 540) / 330) ** 2 - ((yy - 900) / 260) ** 2); e.w = np.maximum(e.w, .30 * G * fl).astype(np.float32); X, Y, s = V.xy(.55, 7.6); put(e, trolley(), X, Y, h=1.5 * s * 1.25, lit=1.05)
finish()
