from storyplaces import *
begin('hunter', ['The hunter with', 'the sinking horse'], ('Read it in Sahih al-Bukhari, 3906', 'اقرأها في صحيح البخاري'))
G = lambda X, Z: X * 0.
def spear(e, a, b, w=9, tip=True, lit=1.):  # a long spear from its point a to b
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); e.fill([a + d * 6 * w - n * w * .5, b - n * w * .62, b + n * w * .62, a + d * 6 * w + n * w * .5], .42 * lit, lambda X, Y: X * n[0] + Y * n[1], edge=3)
    if tip: e.fill([a, a + d * 5 * w + n * w * 1.7, a + d * 11 * w + n * w * .6, a + d * 11 * w - n * w * .6, a + d * 5 * w - n * w * 1.7], lambda X, Y: np.where((X - a[0]) * n[0] + (Y - a[1]) * n[1] > 0, .95, .45) * lit, lambda X, Y: X * d[0] + Y * d[1], edge=4)
    for q in (12, 13.4): e.line([a + d * q * w - n * w, a + d * q * w + n * w], 5)
def coast(e, V, day, sea_=True, tone=(.12, 1.), seed=51, road=True, **q):  # the way along the shore: the sea on the left, sand and far hills on the right
    heaven(e, V, day, f.t, .4, seed=seed, **q); h = lambda X, Z: 3.2 * step(7, 60, X) + 1.3 * step(5, 40, X) * fbm(X, Z, 30) + 130 * step(90, 420, X) * step(60, 500, Z) * ridges(X, Z, 150, 6, .5, 3) - 3. * step(8, 13, -X); land(e, V, h, sun=(.6, .45, -.3) if day > .5 else (-.7, .3, .2), far=4000, haze=2600, tone=tone)
    if sea_: S_ = E(1.); sea(S_, V, f.t, level=-.7, h=.35, L=14, tone=(tone[0] + .05, tone[1] * .9), haze=2600); m = np.zeros((Hh, W), np.float32); P = [V.xy(-9.5, z, -.7)[:2] for z in np.geomspace(V.z + 1.2, V.z + 3000, 40)]; cv2.fillPoly(m, [np.int32(np.clip(P + [(P[-1][0] - 3000, P[-1][1]), (-3000, Hh + 900)], -9000, 9000))], 1.); m = cv2.GaussianBlur(m, (0, 0), 1.2); m[:int(V.hz)] = 0; [np.copyto(getattr(e, n), getattr(S_, n) * m + getattr(e, n) * (1 - m) if n != 'o' else (S_.o * m + e.o * (1 - m)).astype(np.uint8)) for n in ('t', 'v', 'o', 'w')]; e.line([(x, y) for x, y in P if y < Hh + 80], 5, 220)
    return h
def hoofs(e, V, h, P, n=99, s=.15, dk=.30, back=False):  # hoof prints: small open rings along a way (x, z)
    P = np.array(curve(P, 160, False)); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = []
    for i in range(min(n, int(d[-1] / .62))): x, z = np.interp(i * .62, d, P[:, 0]), np.interp(i * .62, d, P[:, 1]); L.append((z, x + .20 * (1 if i % 2 else -1)))
    for z, x in sorted(L, reverse=True):
        if z < V.z + 1.4: continue
        X, Y, k = V.xy(x, z, ground(h, x, z) + .01); r = s * k; sg = 1 if back else -1; e.fill([(X + r * math.cos(a), Y + sg * r * .42 * math.sin(a)) for a in np.linspace(-.5, math.pi + .5, 18)] + [(X + r * .62 * math.cos(a), Y + sg * r * .25 * math.sin(a)) for a in np.linspace(math.pi + .3, -.3, 12)], dk, lambda X, Y: Y + X * .2, edge=2 if r > 9 else 0)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, .75, 0, 0, 800, 1300); heaven(e, V, .55, f.t, .4, seed=52); flat(e, V, tone=(.05, .85), rough=.02); X, Y, s = V.xy(-.5, 9.5); cube(e, V, -3.6, 9.2, 5.6, 4, 2.9, 0, .85, 4, doors=False); quad(e, V, [(-1.5, 9.19, 0), (-.4, 9.19, 0), (-.4, 9.19, 2.1), (-1.5, 9.19, 2.1)], .04, None, 4); a = 1.1 * math.exp(-.28 * u) * (1 + .12 * math.sin(3 * u)); quad(e, V, [(-1.5, 9.18, 0), (-1.5 + 1.1 * math.cos(a), 9.18 - 1.1 * math.sin(a), 0), (-1.5 + 1.1 * math.cos(a), 9.18 - 1.1 * math.sin(a), 2.1), (-1.5, 9.18, 2.1)], .40, lambda X, Y: X, 5)
    p = min(1.2, .16 + .15 * u); L = [V.xy(-.95 + 1.7 * t ** 1.4, 8.6 - 5.4 * t)[:2] for t in np.linspace(0, p, 40)]; L = [(x, y + 3 * math.sin(i * 1.9)) for i, (x, y) in enumerate(L)]; w = [2 + 11 * t for t in np.linspace(0, p, 40)]; e.fill([(x - w_, y) for (x, y), w_ in zip(L, w)] + [(x + w_, y) for (x, y), w_ in zip(L, w)][::-1], .12, edge=0); e.fill([(x + w_, y) for (x, y), w_ in zip(L, w)] + [(x + w_ * 1.9, y) for (x, y), w_ in zip(L, w)][::-1], 1., edge=2); x, y = L[-1]; k = .55 + .5 * p; spear(e, (x, y + 4), (x + 700 * k, y - 1500 * k), 15 * k); dust(e, x - 20, y + 10, 240, 60, .5, int(u * 3))
@pic(push=(1, 1.06, 540, 800))
def _(e, u):
    def A(e): tentin(e, f.t, .8, gap=(860, 1040, .8), view=lambda g: (lambda V: (heaven(g, V, .9, f.t, .4, seed=52), flat(g, V, tone=(.2, 1.))))(View(0, 1.6, 0, 0, 800))); [put(e, pad(t), x, y, h=h, lit=1.) for x, y, h, t in ((180, 1252, 74, .36), (560, 1248, 70, .5), (90, 1330, 96, .5), (660, 1330, 98, .36))]; [put(e, prop('cup'), x, y, h=h, lit=1.) for x, y, h in ((300, 1300, 62), (400, 1318, 70), (474, 1296, 58))]; put(e, prop('jug'), 370, 1276, h=130, lit=1.); label('Suraqa ibn Malik', 540, 300, 60, on('coast', .8, .9), side='c', ar='سراقة بن مالك')
    def B2(e): P = chart(e, 39.4, 22.9, 215); C = [P(*q) for q in ((39.83, 21.42), (39.52, 21.62), (39.24, 21.95), (39.10, 22.35), (39.02, 22.75), (38.93, 23.1))]; k = min(1., since('muhammad', -.6) / 7); C = curve(C, 60, False); route(e, C, k, 13); n = int(59 * k); x, y = C[n]; dust(e, x, y + 26, 150, 60, .75, n % 7); spot(e, *P(39.83, 21.42)); label('Makkah', P(39.83, 21.42)[0] + 26, P(39.83, 21.42)[1] + 12, 50, ar='مكة')
    turn(e, 'muhammad', A, B2, 1.4, -1.6)
@pic(push=(1.05, 1, 540, 850))
def _(e, u):
    q = lambda X, Z: .8 * fbm(X, Z, 40) + 110 * step(160, 600, Z) * ridges(X, Z, 190, 6, .5, 8); V = cam(q, up=9, hz=560, f=1300); heaven(e, V, .95, f.t, .4, seed=53); land(e, V, q, sun=(-.7, .45, -.2), far=4000, haze=3000, tone=(.15, 1.)); r = np.random.default_rng(9); L = []
    for j in range(13):
        for i in range(-8, 9): z = 17 + 4.6 * j; L.append((z + r.uniform(-1, 1), i * 3.1 + r.uniform(-.7, .7) + 1.5 * (j % 2), j))
    for z, x, j in sorted(L, reverse=True):
        if abs(V.xy(x, z)[0] - 540) > 660 or u * 6.5 < j: continue
        stand(e, V, q, dromedary(j + int(x * 5)), x + .05 * math.sin(f.t + x), z, 2.7 * min(1, (u * 6.5 - j) * 1.6), lit=.95, flip=int(x * 7) % 2 == 0, edge=2, sh=.4)
@pic(push=(1, 1, 540, 850))
def _(e, u):
    c = since('stumbled', -.12); V = View(.6 * math.sin(f.t * 1.1), 2.3, 13. * min(u, at('stumbled') - f.start[f.k]), 0, 800, 1200); b = 34 * math.sin(f.t * 15); V.hz += b * .6; coast(e, V, .92); stones(e, V, G, 60, 3)
    for i in range(80):
        z = 3.2 * i; x = (3.4 + (i * 37 % 13) * .35) * (1 if i % 2 else -1.4)
        if V.z + 1.6 < z < V.z + 70: X, Y, s = V.xy(x, z); put(e, chunk(i % 5) if i % 3 else bush(i % 7, .55, False), X, Y, h=(.5 if i % 3 else .9) * s, lit=.9, edge=2)
    put(e, mane(), 540 + 16 * math.sin(f.t * 7.5), 1960 + b + (900 * min(1, c * 1.8) ** 2), h=1240, rot=2.2 * math.sin(f.t * 7.5) + 16 * min(1, c * 1.6), lit=1., sh=0)
    if c > 0:  # the ground jumps up: the picture turns over, then only sand, then dust
        k = min(1, c / .75); M = cv2.getRotationMatrix2D((540, 960), -62 * k ** 1.5, 1 + 1.5 * k ** 1.3); M[1, 2] -= 900 * k ** 1.7
        for n in ('t', 'v', 'w'): a = getattr(e, n); setattr(e, n, cv2.warpAffine(a if n != 'v' else a, M, (W, Hh), borderMode=cv2.BORDER_REPLICATE))
        e.o = cv2.warpAffine(e.o, M, (W, Hh)); dust(e, 540, 1700, 2400, 1900, min(1., max(0, c - .25) * 2.4) * (1 - .35 * e_((c - 1.5) / 3)), 6)
        if c > .9: k = e_((c - .9) / 2.2); g = E(1.); V = View(0, .5, 0, 0, 900, 1200); heaven(g, V, .9, f.t, .4, seed=51); flat(g, V, tone=(.15, 1.), rough=.03); spear(g, *(V.xy(*q)[:2] for q in ((-.75, 2.4), (.95, 3.1))), 13); dust(g, 540, 1500, 1500, 900, .85 * (1 - e_((c - 1.6) / 3.5)), 6); [np.copyto(getattr(e, n), getattr(g, n) * k + getattr(e, n) * (1 - k) if n != 'o' else (g.o * k + e.o * (1 - k)).astype(np.uint8)) for n in ('t', 'v', 'w', 'o')]
def lots(e, u, w):  # wooden arrows with no point, shaken out of a leather bag on the sand
    soil(e, .80, 0, 30, 6); k = on(w, 1.3, -.2); s = 5 * math.sin(f.t * 26) * (1 - on(w, .4, -.4)); put(e, bag(False), 300, 640, h=620, rot=62 + s * .5, mid=True, lit=1.)
    for i, (x, y, a) in enumerate(((560, 850, 34), (590, 800, 27), (560, 900, 42))):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); g = (330 * k if i == 1 else 0) + s * (i - 1); p = np.array([x, y]) + d * (g - 60); n = np.array([-d[1], d[0]]); L = 330; Q = lambda v: [p + d * a_ * L + n * b_ for a_, b_ in v]; e.fill([(q[0] + 10, q[1] + 16) for q in Q([(0, -9), (1, -9), (1, 9), (0, 9)])], .2, soft=6); e.fill(Q([(0, -9), (1, -8), (1.02, 0), (1, 8), (0, 9)]), .66, lambda X, Y, n=n: X * n[0] + Y * n[1], edge=4); [e.fill(Q([(.06 + .0 * m, 9 * m), (.20, 9 * m), (.17, 30 * m), (.03, 30 * m)]), .34, edge=3) for m in (-1, 1)] if i != 1 or k > .5 else None
        if i == 1: e.line(Q([(.72, -16), (.76, 16)]), 8); e.line(Q([(.77, -16), (.81, 16)]), 8)
@pic(push=(1, 1.08, 640, 950))
def _(e, u): lots(e, u, 'answer')
@pic(push=(1, 1.10, 540, 780))
def _(e, u): V = View(0, 1.9, .25 * u, 0, 760, 1250); h = coast(e, V, .85, seed=54); stones(e, V, h, 40); [stand(e, V, h, bush(i % 7, .55, False), x, z, m, lit=.9, edge=2) for i, (x, z, m) in sorted(enumerate(((1.5, 7, .8), (3.4, 9, 1.1), (-1.6, 10, .7), (2.6, 13, 1.2), (6.5, 15, 1.5), (-2.2, 17, .9), (4.6, 20, 1.4), (1.2, 24, 1.1), (9, 27, 1.7), (-3, 31, 1.1), (6, 36, 1.5), (3, 46, 1.4))), key=lambda q: -q[1][1])]; r = np.random.default_rng(7); [e.line([(x, y), (x + 60, y + 5), (x + 130, y - 3)], 3, int(150 * math.sin(math.pi * q))) for i in range(14) for q in ((f.t * .35 + r.uniform(0, 1)) % 1,) for x, y in ((r.uniform(-100, 800) + 330 * q, r.uniform(900, 1330)),)]
@pic(push=(1, 1.05, 540, 950))
def _(e, u):
    def A(e):
        V = View(0, 1.0, 0, 0, 560, 1300); coast(e, V, .8, seed=55); k = on('sank', 1.8, -.2); o = on('out', 1.2, -.3); d = k * (1 - o); y = 1300; r = np.random.default_rng(2); j = 9 * math.sin(f.t * 23) * d
        s_ = 860 / 446; th = 20 * d; a = math.radians(th); FX = 620; hx, fx = FX + (484 - 300) * s_, FX + (190 - 300) * s_  # it turns round its hind feet, so only the front goes down
        ox, oy = (hx - FX) * (1 - math.cos(a)), (hx - FX) * math.sin(a); c_, w_ = FX + (216 - 300) * s_, 170
        if k > .1: e.fill(arc(c_, y - 4, w_, 34, 0, 6.283, 40), .03, edge=4)
        Y1 = y + 4; K = [getattr(e, n)[Y1:, :int(c_ + w_ + 20)].copy() for n in ('t', 'v', 'o', 'w')]; put(e, steed(), FX + ox + j, y + oy + 14 * d, h=860, rot=-th, lit=1., sh=.4 if d < .02 else 0)
        for n, q in zip(('t', 'v', 'o', 'w'), K if d > .02 else []): getattr(e, n)[Y1:, :int(c_ + w_ + 20)] = q
        if k > .1: e.fill([(c_ + w_ * math.cos(q), y - 4 + 34 * math.sin(q)) for q in np.linspace(.05, math.pi - .05, 26)] + [(c_ + (w_ + 24 + 10 * math.sin(q * 11)) * math.cos(q), y + 4 + 52 * math.sin(q)) for q in np.linspace(math.pi, 0, 26)], .88, lambda X, Y: Y * .9 + X * .3, edge=3)
        s = since('smoke', -1.6)
        if s > 0:
            for i in range(9):
                q = i / 8; r_ = min(1., max(0., s * 1.1 - 1.9 * q) / .9); dust(e, c_ + 30 * math.sin(5 * q + f.t * .7) + 120 * q, y + 20 - 1080 * q, 300 + 520 * q, 200 + 130 * q, .62 * r_ * (1 - .35 * q), 20 + i)
    turn(e, 'asked', A, lambda e: lots(e, u, 'again~2'), 1.2, -.9)
@pic(push=(1, 1.04, 540, 850))
def _(e, u): V = View(-.2 + .10 * u, 1.35, -.14 * u, 0, 600, 1300); h = coast(e, V, .8, seed=54); stones(e, V, h, 40, 4); a, b = V.xy(-.9, 3.6, .04), V.xy(1.5, 4.6, .04); e.fill([(a[0], a[1] + 12), (b[0], b[1] + 10), (b[0], b[1] + 24), (a[0], a[1] + 30)], .25, soft=8); spear(e, a[:2], b[:2], 14)
@pic(push=(1, 1.07, 480, 1150))
def _(e, u):
    V = View(0, 1.0, .05 * u, 0, 620, 1300); h = coast(e, V, .75, seed=55); stones(e, V, h, 40, 6); X, Y, s = V.xy(-.35, 3.9, 0); put(e, bag(), X, Y, h=.92 * s, lit=1.); put(e, prop('jug'), X + 1.02 * s, Y + 16, h=.80 * s, lit=1.); [loaf(e, X + (.42 + .30 * i) * s, Y + 30 + 10 * i, .15 * s) for i in range(2)]
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    def base(e): soil(e, .72, 0, 26, 12); e.fill(curve([(130, 560), (330, 360), (700, 330), (960, 520), (985, 900), (860, 1210), (520, 1290), (210, 1180), (90, 880)], 70), lambda X, Y: .88 - .2 * ((X - 540) / 460) ** 2, lambda X, Y: Y * .9 + X * .15 + 12 * np.sin(X / 80), edge=6)
    def A(e):
        base(e); e.fill([(x + 14, y + 18) for x, y in curve([(300, 520), (560, 500), (800, 530), (815, 800), (790, 1080), (540, 1100), (290, 1070), (275, 780)], 60)], .3, soft=10); e.fill(curve([(300, 520), (560, 500), (800, 530), (815, 800), (790, 1080), (540, 1100), (290, 1070), (275, 780)], 60), .62, lambda X, Y: X * .4 + Y + 10 * np.sin(X / 50), edge=5); r = np.random.default_rng(4); n = 7 * min(1, since('promise', -.6) / 3.4)
        for i in range(7):
            q = np.clip(n - i, 0, 1); y = 590 + 66 * i; q > 0 and e.line([(740 - 390 * q * t * (1 if i < 6 else .5), y + 4 * math.sin(t * 3)) for t in np.linspace(0, 1, 20)], 7, 190)
        put(e, art(60, 420, ('M22 0L38 0L42 330L30 412L18 330Z', .56), ('M22 330L30 412L38 330Z', .1), *[(f'M20 {y}L40 {y}', .2, 4) for y in (90, 200)]), 905, 760, h=420, rot=16, mid=True, lit=1.); e.fill(arc(210, 700, 66, 60, 0, 6.283, 40), .36, edge=5); e.fill(arc(210, 700, 44, 40, 0, 6.283, 40), .03, edge=4)
    def B2(e): base(e); put(e, rolled(), 545, 800, h=230, rot=-8, mid=True, lit=1.)
    turn(e, 'got', A, B2, 1.1, -.6)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    k = on('evening', 2.6, -1.); V = View(0, 2.3, 0, 0, 660, 1250); h = coast(e, V, .85 - .42 * k, seed=56, tone=(.12 - .06 * k, 1. - .22 * k)); A_ = [(-1.6, 2.6), (-.8, 5), (-.2, 9), (.5, 15), (.9, 24), (1., 38)]; B_ = [(1.8, 38), (.6, 24), (-1., 16), (.4, 10), (1.2, 6), (.7, 2.4)]; hoofs(e, V, h, A_, dk=.34); hoofs(e, V, h, B_, n=int(70 * min(1, max(0, since('evening', -.8)) / 3.4)), s=.18, dk=.10, back=True)
@pic(push=(1.04, 1, 540, 850))
def _(e, u):
    V = View(0, 1.9, 0, 0, 780, 1250); h = coast(e, V, .20, seed=57, tone=(.03, .5), stars=.12 + .05 * u); k = 1 - min(1., u / 4.5); q = min(1, u / 2.); a, b = 700, 330; e.t = np.clip(e.t - .3 * q * np.exp(-((xx - a) ** 2 + (yy - b) ** 2) / 2 / 170 ** 2), .02, 1).astype(np.float32); e.fill(arc(a, b, max(1, 34 * q), max(1, 34 * q), 0, 6.283, 40), 1.05, edge=0, soft=5); L = [V.xy(-.5 + .9 * math.sin(t * 2.2), 2.4 + 16 * t ** 1.6)[:2] for t in np.linspace(0, 1, 40)]; k > .02 and (e.line(L, 11, int(255 * k)), e.line([(x + 9, y) for x, y in L], 3, int(120 * k)))
finish()
