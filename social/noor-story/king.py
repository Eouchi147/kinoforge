from storyplaces import *
begin('king', ['The king who would', 'not hand them over'], ("Read it in Musnad Ahmad, 1740", 'اقرأها في مسند أحمد وسورة مريم'), verse={5: dict(part='019016', a=0, b=9.5, ar='0-3 4-7 8-9', en=['And mention, [O Muhammad], in the Book [the', 'story of] Mary, when she withdrew from her', 'family to a place toward the east.'], ref="Qur'an 19:16")})
G = lambda X, Z: X * 0.
def carpet(e, V, k=99., high=1, lit=1., blow=0., z1=20., skip=None):  # rolls of leather in rows on the floor; k: how many lie there
    L = [(z, x, j) for j, z in enumerate(np.arange(5.4, z1, 1.25)) for x in (-1.65, 0, 1.65)]
    for i, (z, x, j) in sorted(enumerate(L), key=lambda q: -q[1][0]):
        if i > k or (skip and skip(x, z)): continue
        for q in range(high): b = blow * abs(math.sin(f.t * 7 + z)) * math.exp(-abs(z - 16) / 12); stand(e, V, G, hide(i + q), x + .12 * math.sin(i * 7 + q), z + .02 * q, .40, up=.36 * q + .05 * b, rot=3 * b, lit=lit, sh=.45 if q == 0 else 0, edge=3)
@pic(push=(1, 1.06, 540, 700))
def _(e, u): V = greathall(e, day=.8, t=f.t, throne=True); carpet(e, V, 5 + 9.5 * u)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    def A(e): P = chart(e, 39.4, 17.35, 118); C = curve([P(39.83, 21.42), P(39.12, 21.0), P(38.75, 19.8), P(39.5, 17.9), P(40.0, 16.5), P(39.5, 15.62), P(38.75, 14.15)], 80, False); route(e, C, min(1, u / 5.5), 10, 1); [spot(e, *P(*q)) for q in ((39.83, 21.42), (38.75, 14.13))]; label('Makkah', P(39.83, 21.42)[0] + 26, P(39.83, 21.42)[1] + 12, 50, ar='مكة'); label('Abyssinia', P(38.75, 14.13)[0] - 40, P(38.75, 14.13)[1] + 76, 58, on('fled', .8, -.6), side='c', ar='الحبشة')
    def B2(e):
        q = lambda X, Z: 5 * fbm(X, Z, 40) * step(16, 60, Z) + 130 * step(110, 380, Z) * ridges(X, Z, 170, 6, .5, 12); V = cam(q, up=2.4, hz=760, f=1250); heaven(e, V, .9, f.t, .5, seed=71); land(e, V, q, sun=(-.6, .45, -.2), far=3500, haze=2600, tone=(.15, 1.)); stones(e, V, q, 44)
        for x, z, h in ((-5, 27, 3.), (3.6, 24, 3.), (-1.8, 15, 3.)): stand(e, V, q, tent(), x, z, h, lit=1.)
        X, Y, s = V.xy(1.5, 9, ground(q, 1.5, 9)); fire(e, X, Y, 100, f.t); [put(e, tree(i, 1.), *V.xy(x, z, ground(q, x, z))[:2], h=7 * V.xy(0, z)[2], lit=.9) for i, (x, z) in enumerate(((-12, 44), (9, 40), (14, 60)))]
    turn(e, 'live', A, B2, 1.4, -1.3)
@pic(push=(1, 1.07, 540, 820))
def _(e, u):
    k = on('presents', 2.4, -.4); V = greathall(e, day=.78, t=f.t, throne=True, up=2.3, hz=600)
    for i in range(6, -1, -1):
        for s in (-1, 1): z = 6 + 2.0 * i; stand(e, V, G, prop('chair'), s * 2.45, z, 1.5, lit=.85, flip=s > 0); a = np.clip(k * 7 - (6 - i), 0, 1); a > .02 and stand(e, V, G, hide(i), s * 1.62, z - .25, .42 * a, lit=1.)
@pic(push=(1, 1.05, 540, 820))
def _(e, u): d = on('hear', 2.6, -.8); V = greathall(e, day=.52 + .4 * d, door=d, t=f.t, up=2.2, hz=640, view=lambda g: (heaven(g, None, .95, f.t, .4, seed=72), g.fill([(-9, 900), (W + 9, 880), (W + 9, Hh), (-9, Hh)], .9, lambda X, Y: Y))); carpet(e, V, 99, lit=.7 + .35 * d, blow=d * math.exp(-.5 * since('hear', 1.)))
def panel(e): tiles(e, .74, (540, 720, 620), seed=9)
@pic(push=(1, 1.06, 540, 800))
def _(e, u):
    def A(e): panel(e); put(e, big(boulder(), 1.), 540, 940, h=560, lit=.95, sh=0); put(e, foodbowl(1), 560, 1220, h=210, lit=1., sh=0); label("Ja'far ibn Abi Talib", 540, 250, 58, on('one', .7) * (1 - on('stones', .6, -.2)), side='c', ar='جعفر بن أبي طالب')
    def B2(e): panel(e); s = min(1, since('strong') / 2.6); put(e, fishy(0), 215 - 60 * s, 800 + 14 * math.sin(f.t * 2), h=110, mid=True, lit=1., sh=0); put(e, fishy(1), 690 - 150 * s, 780 + 9 * math.sin(f.t * 1.3), h=400, mid=True, lit=.95, sh=0); [e.line([(x, y + 6 * math.sin(x / 30 + f.t)) for x in range(90, 1000, 14)], 3, 120) for y in (520, 1040, 1100)]
    def C2(e): panel(e); k = on('good', 1.2, -.6); put(e, house(1), 250, 1010, h=420, lit=1., sh=0); put(e, house(4), 830, 1010, h=420, lit=1., sh=0); x = 300 + 420 * e_(since('good', -.6) / 2.4); put(e, foodbowl(1), x, 1250, h=190, lit=1.05, sh=0); e.line([(330, 1262), (780, 1262)], 4, 110)
    if on('truth', 1., -1.4) > 0: turn(e, 'truth', B2, C2, 1.2, -1.4)
    else: turn(e, 'strong', A, B2, 1.2, -.7)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    q = lambda X, Z: 1.2 * fbm(X, Z, 26) * step(5, 30, Z) + 120 * step(130, 420, Z) * ridges(X, Z, 170, 6, .5, 5); V = cam(q, up=2.2, hz=880, f=1250); d = .30 + .30 * min(1, u / 12); heaven(e, V, d, f.t, .4, stars=max(0, .35 - .03 * u), seed=73); land(e, V, q, sun=(.1, .25, .95), far=4000, haze=2400, tone=(.04, .9)); P = curve([(.2, 2.6), (.45, 5), (.1, 8), (.9, 12), (1.4, 16)], 50, False); L, R = [], []
    for x, z in P: w = .42; L.append(V.xy(x - w, z, ground(q, x - w, z) + .03)[:2]); R.append(V.xy(x + w, z, ground(q, x + w, z) + .03)[:2])
    e.fill(L + R[::-1], .62, lambda X, Y: Y, edge=0); X, Y, s = V.xy(4.2, 30, ground(q, 4.2, 30)); palm(e, X, Y, 9.5 * s, f.t, .06, 4); g = np.exp(-((xx - 620) / 520) ** 2 - ((yy - 860) / 170) ** 2) * (yy < 900); e.t = np.clip(e.t + .35 * g * min(1, u / 8), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .8 * g * min(1, u / 8)).astype(np.float32)
@pic(push=(1, 1.09, 540, 900))
def _(e, u):
    boards(e, .30, (400, 500, 700)); e.fill([(70, 330), (1010, 330), (1030, 1270), (50, 1270)], .12, soft=20)
    for s in (-1, 1): e.fill([(540, 330), (540 + s * 200, 300), (540 + s * 450, 326), (540 + s * 460, 1226), (540 + s * 200, 1200), (540, 1236)], lambda X, Y, s=s: .98 - .3 * np.exp(-np.abs(X - 540) / 40), lambda X, Y: Y + 5 * np.sin(X / 80), edge=5); [e.line([(540 + s * 60, 440 + 70 * i), (540 + s * 400, 434 + 70 * i)], 7, 150) for i in range(11)]
    r = np.random.default_rng(3)
    for i in range(9):
        t0 = .15 + .55 * i; x, y = 180 + 90 * ((i * 5) % 9) + r.uniform(-20, 20), 470 + 80 * ((i * 4) % 9); q = (u - t0) / .5
        if 0 < q < 1: yy_ = y - 900 * (1 - q); e.fill([(x, yy_ - 34), (x + 14, yy_ - 4), (x + 13, yy_ + 9), (x, yy_ + 20), (x - 13, yy_ + 9), (x - 14, yy_ - 4)], .9, lambda X, Y: X, edge=4)
        elif q >= 1: g = min(1, (q - 1) / 5); R_ = 20 + 52 * g; e.fill([(x + R_ * (1 + .16 * math.sin(5 * a + i)) * math.cos(a), y + R_ * (1 + .16 * math.cos(4 * a + i)) * math.sin(a)) for a in np.linspace(0, 6.283, 40)], .56, lambda X, Y, x=x, y=y: np.hypot(X - x, Y - y) * 1.2, edge=0, soft=5); g > .2 and [e.line([(x + d, y + 10), (x + d + 3 * math.sin(y), y + 10 + 150 * g)], 5, 120) for d in (-14, 10)]
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    m = on('tried', 2.4, .3); V = greathall(e, day=.30 + .5 * m, t=f.t, throne=True, up=2.5, hz=580); carpet(e, V, 99, high=2 if m > .5 else 1, lit=.5 + .5 * m); k = on('agreed', 5, -1.5); X0, Y0, s = V.xy(0, 4); a = 540; e.dark(cv2.GaussianBlur(cv2.fillPoly(np.zeros((Hh, W), np.float32), [np.int32([(a - 330, Hh), (a - 330 + 170 * k, Hh - 900 * k), (a + 330 - 170 * k, Hh - 900 * k), (a + 330, Hh)])], 1.), (0, 0), 9), .5) if k > .01 else None
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    o = on('pure', 2.2, -1.2); V = greathall(e, day=.42 + .45 * o, door=o, t=f.t, up=2.2, hz=640, view=lambda g: (heaven(g, None, .95, f.t, .4, seed=72), g.fill([(-9, 900), (W + 9, 880), (W + 9, Hh), (-9, Hh)], .95, lambda X, Y: Y)))
    if o < .98:
        X, Y, s = V.xy(0, 26); g = (1 - o) * np.exp(-((xx - X) / (1.9 * s)) ** 2 - ((yy - Y) / (.8 * s)) ** 2) * (yy > Y - 5); e.t = np.clip(e.t + .8 * g, 0, 1.04).astype(np.float32); e.w = np.maximum(e.w, g).astype(np.float32); e.fill([(X - 1.68 * s, Y - .13 * s), (X + 1.68 * s, Y - .13 * s), (X + 1.68 * s, Y), (X - 1.68 * s, Y)], 1.04, edge=0); e.w[int(Y - .13 * s):int(Y), int(X - 1.68 * s):int(X + 1.68 * s)] = 1
        for i in range(7): x = X + (-1.4 + .46 * i + .03 * math.sin(f.t * 1.4 + i * 2)) * s; e.fill([(x - .085 * s, Y - .13 * s), (x + .085 * s, Y - .13 * s), (x + .16 * s, Y + .9 * s), (x - .16 * s, Y + .9 * s)], .12, edge=0, soft=2)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    def A(e): tiles(e, .74, (540, 760, 640), seed=9); [put(e, hide(i), x, y, h=210, rot=a, mid=True, lit=.95) for i, (x, y, a) in enumerate(((90, 460, 86), (120, 1040, 93), (985, 420, 91), (960, 1010, 87)))]; k = on('stick', 1.4, -.4); put(e, twig(), 540, 800 - 26 * k, h=78 + 8 * k, rot=-6 + 4 * k, mid=True, lit=1.05, sh=.55); q = on('more', 1.2, -.8); q > .02 and (e.line([(170, 905), (170 + 740 * q, 905)], 7, 200), [e.line([(x, 880), (x, 930)], 7, 200) for x in (170, 910) if x < 172 + 740 * q])
    def B2(e):
        q = lambda X, Z: 260 * np.exp(-(((X + 10) / 190) ** 2 + ((Z - 520) / 170) ** 2)) * (.62 + .55 * ridges(X, Z, 120, 6, .5, 9)) + 3 * fbm(X, Z, 60) * step(20, 80, Z); V = cam(q, up=3, hz=960, f=1250); heaven(e, V, .8, f.t, .4, seed=74); land(e, V, q, sun=(-.6, .45, -.2), far=3000, haze=6000, tone=(.12, 1.04)); m = np.zeros((Hh, W), np.float32); y = [V.xy(x, z, ground(q, x, z))[1] for x, z in ((0, 0),)] ; sky = np.exp(-((xx - 520) / 470) ** 4) * np.clip((yy - 380) / 120, 0, 1) * np.clip((985 - yy) / 40, 0, 1); e.w = np.maximum(e.w, .95 * sky * (e.d[..., :] > 0 if getattr(e, 'd', None) is not None and e.d.shape == e.w.shape else 1)).astype(np.float32); stones(e, V, q, 40)
    turn(e, 'mountain', A, B2, 1.3, -1.)
@pic(push=(1.04, 1, 540, 850))
def _(e, u): V = greathall(e, day=.85, door=1., t=f.t, up=2.4, hz=600, view=lambda g: (heaven(g, None, .95, f.t, .4, seed=72), g.fill([(-9, 900), (W + 9, 880), (W + 9, Hh), (-9, Hh)], .95, lambda X, Y: Y))); n = 36 * (1 - min(1, u / 2.6)); carpet(e, V, 99, skip=lambda x, z: (z - 5.4) / 1.25 * 3 + x < 36 - n); stand(e, V, G, twig(), .1, 5.2, .16, lit=1.05)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    q = lambda X, Z: 5 * fbm(X, Z, 40) * step(16, 60, Z) + 130 * step(110, 380, Z) * ridges(X, Z, 170, 6, .5, 12); V = cam(q, up=2.6, hz=760, f=1250); heaven(e, V, .92, f.t, .5, seed=71); land(e, V, q, sun=(-.6, .45, -.2), far=3500, haze=2600, tone=(.15, 1.)); stones(e, V, q, 44); [put(e, tree(i, 1.), *V.xy(x, z, ground(q, x, z))[:2], h=7 * V.xy(0, z)[2], lit=.9) for i, (x, z) in enumerate(((-12, 44), (12, 46), (18, 60)))]
    for i, (x, z, h) in enumerate(((6.5, 34, 4.4), (-6.5, 28, 4.2), (4.4, 21, 4.), (-2.9, 15.5, 3.8))): X, Y, s = stand(e, V, q, house(i), x, z, h, lit=1.); [e.line([(X + .3 * h * s + 9 * math.sin(p / 26 + f.t * 1.3 + i) + p * .3, Y - 1.0 * h * s - p) for p in range(0, int(1.9 * s), 10)], 4, 100)]
    a, b = V.xy(-1.2, 14, ground(q, -1.2, 14) + 2.3), V.xy(3.2, 18, ground(q, 3.2, 18) + 2.4); m = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 34 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 20)]; e.line(m, 4); [put(e, art(200, 220, ('M10 0L190 0L186 206Q100 226 14 206Z', t_)), m[j][0], m[j][1] + 62, h=122, rot=5 * math.sin(f.t * 1.5 + j), mid=True, sh=0) for j, t_ in ((3, .94), (7, .6), (11, .9), (15, .75))]
finish()
