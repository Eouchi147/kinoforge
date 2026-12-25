from storyplaces import *
begin('taif', ['The hardest day'], ('Read it in Sahih al-Bukhari, 3231', 'اقرأها في صحيح البخاري ومسلم'))
def hv(w=20., top=330.):  # a valley between two mountains; w: half of its width
    def h(X, Z):
        c = 12 * np.sin(Z / 130.) + 5 * np.sin(Z / 41.); d = np.abs(X - c) - w * (.9 + .2 * np.sin(Z / 63. + (X > c) * 2)); r = ridges(X, Z, 120, 6, .55, 31); return .022 * fbm(X, Z, 3.4) + np.clip(d, 0, None) ** .92 * (.55 + .85 * r) * (d > 0) * 1.0 * step(2400, 900, Z) + 260 * step(1500, 2600, Z) * ridges(X, Z, 700, 5, .5, 7)
    return lambda X, Z: np.minimum(h(X, Z), top + 26 * fbm(X, Z, 60.))
def mounts(e, u, w=20., day=.62, up=1.7, hz=930, z=0., f_=880, tone=(.05, .92), haze=1500, sun=(-.8, .42, -.1), seed=191, lit=1., **q):
    h = hv(w); V = View(0, up, z, 0, hz, f_); heaven(e, V, day, f.t, .55, seed=seed, **q); land(e, V, h, sun=sun, far=4200, haze=haze, tone=(tone[0] * lit, tone[1] * lit)); return V, h
def hop(e, V, u, k=1., n=34, seed=4):  # pebbles that tremble and jump on the ground
    r = np.random.default_rng(seed)
    for z, x, m, i in sorted(((4.2 + 9 * r.uniform() ** 1.6, r.uniform(-4.2, 4.2), r.uniform(.05, .15), i) for i in range(n)), reverse=True):
        q = (u * 2.9 + i * .37) % 1; j = k * (.05 + .16 * (i % 3) / 2) * 4 * q * (1 - q); X, Y, s = V.xy(x, z, 0); e.fill(arc(X, Y, m * s * 1.1, m * s * .25, 0, 6.283, 14), .12, soft=3); X, Y, s = V.xy(x + .012 * k * math.sin(f.t * 60 + i), z, j); put(e, chunk(i % 5), X, Y + .02 * s, h=m * s * 1.3, rot=r.uniform(-20, 20) + 40 * j * (1 if i % 2 else -1), lit=1.05, sh=0, edge=2)
@pic(push=(1.05, 1, 540, 800))
def _(e, u): V, h = mounts(e, u, 15.); stones(e, V, h, 60, 5); hop(e, V, u); dust(e, 540, 1290, 900, 70, .28, 2)
@pic(push=(1, 1.06, 480, 880))
def _(e, u):
    room(e, .34, 1120, win=(330, 520, 150, 200), day=.72, lamp=(830, 900, 420, 1.), t=f.t, seed=192, bricks=False)
    def out(g): V = View(0, 40, 0, 0, 560, 900); heaven(g, V, .74, f.t, .3, seed=9); land(g, V, lambda X, Z: 200 * step(1300, 1900, Z) * step(900, 160, np.abs(X + 420)) * (.55 + .8 * ridges(X, Z, 300, 6, .5, 12)) + .4 * fbm(X, Z, 40.), sun=(-.8, .4, -.2), far=5000, haze=5200, tone=(.10, .98))
    opening(e, [(204, 344), (456, 344), (456, 696), (204, 696)], out); e.fill([(560, 1130), (1020, 1130), (1020, 1160), (560, 1160)], .36, lambda X, Y: Y, edge=5); [e.fill([(x, 1160), (x + 34, 1160), (x + 30, 1290), (x + 4, 1290)], .22, lambda X, Y: X, edge=4) for x in (590, 956)]
    lampdish(e, 850, 1086, 84, 1., f.t); put(e, prop('jar'), 650, 1140, h=230, lit=.8); [e.fill([(150 + 5 * i, 1290 - 34 * i), (520 - 4 * i, 1290 - 34 * i), (516 - 4 * i, 1256 - 34 * i), (156 + 5 * i, 1256 - 34 * i)], (.62, .42, .66)[i], lambda X, Y: Y + 3 * np.sin(X / 40), edge=5) for i in range(3)]; label('Uhud', 330, 300, 50, on('friends', 1.), side='c', ar='أحد')
def road_(e, u, open_, z=0., day=.8, lit=1., seed=193):  # a road up to a town with a wall, among mountains
    V = View(0, 1.7, z, 0, 800, 1300); heaven(e, V, day, f.t, .5, seed=seed); g = lambda X, Z: .03 * fbm(X, Z, 5.) + 190 * step(130, 420, Z) * ridges(X, Z, 210, 6, .5, 22); land(e, V, g, sun=(-.7, .4, -.2), far=2600, haze=1900, tone=(.10 * lit, .98 * lit), look=lambda X, Z, l, d: (.10 + .88 * l) * lit * (1 + .10 * step(1.7, 1.2, np.abs(X - .3 * np.sin(Z / 5)))))
    town(e, V, 26, (-26, 26), (33, 60), lit=.92 * lit, seed=5, h=(3.4, 6.5), gap=lambda x, z: abs(x) < 2.2); return V, g
def wallgate(e, V, z, a, lit=1.):  # the wall of the town with towers, and its two doors
    [quad(e, V, [(d * 1.9, z, 0), (d * 24, z, 0), (d * 24, z, 4.2), (d * 1.9, z, 4.2)], .84 * lit, lambda X, Y: Y + 4 * np.sin(X / 50), 4) for d in (-1, 1)]; quad(e, V, [(-1.9, z, 3.4), (1.9, z, 3.4), (1.9, z, 4.2), (-1.9, z, 4.2)], .80 * lit, lambda X, Y: Y, 4)
    for d in (-1, 1): [quad(e, V, [(d * (2 + .9 * j), z - .02, 4.2), (d * (2.5 + .9 * j), z - .02, 4.2), (d * (2.5 + .9 * j), z - .02, 4.7), (d * (2 + .9 * j), z - .02, 4.7)], .84 * lit, lambda X, Y: Y, 3) for j in range(24)]; quad(e, V, [(d * 1.9, z - .5, 0), (d * 4.2, z - .5, 0), (d * 4.0, z - .5, 6.0), (d * 2.1, z - .5, 6.0)], .74 * lit, lambda X, Y: X, 5); quad(e, V, [(d * 1.9, z - .5, 0), (d * 1.9, z, 0), (d * 1.9, z, 6.0), (d * 2.1, z - .5, 6.0)], .3 * lit, lambda X, Y: X, 3)
    b = 1.48 * a
    for d in (-1, 1): w = 1.9; P = [(d * w, z, .02), (d * (w - w * math.cos(b)), z + w * math.sin(b), .02), (d * (w - w * math.cos(b)), z + w * math.sin(b), 3.4), (d * w, z, 3.4)]; quad(e, V, P, .40 * lit, lambda X, Y: X, 5); [quad(e, V, [(P[0][0] * .999, P[0][1] - .02, q), (P[1][0], P[1][1] - .02, q), (P[1][0], P[1][1] - .02, q + .16), (P[0][0] * .999, P[0][1] - .02, q + .16)], .24 * lit, None, 3) for q in (.5, 1.7, 2.8)]
def tmap(e, u): X = chart(e, 40.12, 21.18, 440); a, b = X(39.83, 21.42), X(40.42, 21.27); route(e, curve([a, (a[0] + 80, a[1] - 60), (b[0] - 80, b[1] - 70), b], 40, False), min(1., u / 1.6), dash=1); [spot(e, *q) for q in (a, b)]; label('Makkah', a[0] - 104, a[1] + 6, 54, 1., side='c', ar='مكّة'); label("Ta'if", b[0] + 36, b[1] - 40, 58, 1., side='l', ar='الطائف')
@pic(words='dark')
def _(e, u):
    def A(e): tmap(e, u + .4)
    def B(e): q = max(0., since('leader', -.2)); V, g = road_(e, u, 0, z=.9 * q); quad(e, V, [(-1.9, 27.9, 0), (1.9, 27.9, 0), (1.9, 27.9, 3.4), (-1.9, 27.9, 3.4)], .5, lambda X, Y: Y, 0); wallgate(e, V, 26, 1. - on('refused', 1.1, -.1)); stones(e, V, g, 40, 3)
    turn(e, 'leader', A, B, 1., -.9)
@pic(push=(1, 1.02, 540, 850))
def _(e, u):
    z = 2.3 * u; d = .85 - .42 * e_(u / 5.); V = View(.35 * math.sin(u * .7), 1.05, z, .03 * math.sin(u * .5), 760, 1150); heaven(e, V, d, f.t, .5, seed=194); g = lambda X, Z: .04 * fbm(X, Z, 5.) + 200 * step(160, 520, Z) * ridges(X, Z, 230, 6, .5, 41); L = .55 + .52 * d; land(e, V, g, sun=(-.7, .42 - .2 * e_(u / 5.), -.2), far=2600, haze=1700, tone=(.08 * L, L)); r = np.random.default_rng(12); T = []
    for i in range(11): s_ = -1 if i % 2 else 1; T += [(3.5 + 3.1 * i, s_ * r.uniform(1.5, 2.3), i)]
    for zz, x, i in sorted(T, reverse=True):
        if zz - z < 1.3: continue
        if i % 3 == 1: [stand(e, V, g, chunk((i + j) % 5), x + .32 * (j % 4 - 1.5) * (1 - .22 * (j // 4)), zz + .1 * (j % 2), .42, up=.26 * (j // 4), lit=L) for j in range(9)]
        else: stand(e, V, g, bush(i, .25, False), x, zz, 1.15, lit=L)
    stones(e, V, g, 40, 6, lit=L)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    soil(e, .93, 0, 0, 33); r = np.random.default_rng(7); [put(e, chunk(i % 5), r.uniform(40, 1040), r.uniform(80, 1840), h=r.uniform(40, 130), rot=r.uniform(-40, 40), mid=True, lit=1.05, sh=.8) for i in range(22)]; k = on('shade', 3.2, -.9); X = xx + 90 * np.sin(yy / 260 + .4 * u) + 60 * NF; G = np.clip((1500 * k - 200 - X * .8 + yy * .10) / 70, 0, 1); G = cv2.GaussianBlur(G.astype(np.float32), (0, 0), 5); e.t = (e.t * (1 - .50 * G)).astype(np.float32)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    k = on('close', 2.6, -.4); V, h = mounts(e, u, 15. - 7.5 * k, day=.50 - .18 * k, tone=(.04, .80)); stones(e, V, h, 60, 5, lit=.85); r = np.random.default_rng(3)
    for i in range(170):
        s_ = -1 if i % 2 else 1; z = 30 + 60 * ((i * .618) % 1); q = (u * (.10 + .05 * (i % 4)) + i * .137) % 1; x0 = s_ * (62 - 52 * q) * (z / 60) ** .4 + 2.4 * math.sin(i * 2.2) * q + 12 * math.sin(z / 130.); g = ground(h, x0, z); X, Y, s = V.xy(x0, z, g + .3); a = r.uniform(.10, .34) * s; -30 < X < W + 30 and (e.fill(arc(X + .5 * a, Y + .4 * a, a, a * .5, 0, 6.283, 10), .06, edge=0), e.fill(arc(X, Y, a * .8, a * .62, 0, 6.283, 9), .97, lambda A, B: A, edge=2))
    hop(e, V, u, .3 + .7 * k); [dust(e, x, 1090, 330, 120, .30 + .35 * k, 5 + i) for i, x in enumerate((240, 850))]
def cliffedge(e, day=.55):
    V = View(0, 90, 0, 0, 1190, 1100); heaven(e, V, day, f.t, .5, seed=195); land(e, V, lambda X, Z: 260 * step(500, 1700, Z) * ridges(X, Z, 420, 6, .5, 45) + 4 * fbm(X, Z, 90.), sun=(-.8, .4, -.2), far=5000, haze=3600, tone=(.10, .92)); return V
@pic(push=(1.02, 1.10, 520, 900))
def _(e, u):
    cliffedge(e); P = curve([(-20, 1040), (180, 1020), (420, 1032), (600, 1022), (668, 1050), (640, 1130), (690, 1240), (650, 1380), (700, 1560), (660, 1960), (-20, 1960)], 80); m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); m = m > 0; T = (.86 - .42 * np.clip((yy - 1040) / 260, 0, 1) + .16 * (ROCKT - .97) * 1.2 + .10 * FACET); e.t = np.where(m, np.clip(T, .05, 1.02), e.t).astype(np.float32); e.v = np.where(m, yy + 7 * np.sin(xx / 60 + yy / 40), e.v).astype(np.float32); e.o = np.where(m, 0, e.o).astype(np.uint8); e.line(P[:-3], 6)
    a = 13 * math.sin(u * 2.6) * (.75 + .25 * math.sin(u * 1.1)); x = 610 + a * 1.4; e.fill(arc(600, 1034, 74, 13, 0, 6.283, 24), .16, soft=6); put(e, chunk(2), x, 1036, h=116, rot=a, lit=1.05, sh=0)
def smoke_(e, x, y, t, h=330, k=1., seed=0): [e.fill(arc(x + 30 * math.sin(i * .5 + t * .7 + seed) * (i / 11) + 5 * i, y - h * i / 11, 9 + 3.4 * i, 11 + 3 * i, 0, 6.283, 16), .97, lambda A, B: A * .5 + B, soft=5 + i) for i in range(1, 12) if i / 11 < k]
@pic(push=(1, 1.06, 540, 980))
def _(e, u):
    q = on('children', 2.2, -1.2); V = View(-2, 9. - 3.4 * q, 6 * q, .02, 700, 1200); h = hv(24.); heaven(e, V, .80, f.t, .5, seed=196); land(e, V, h, sun=(-.8, .42, -.1), far=4200, haze=1800, tone=(.12, 1.)); town(e, V, 22, (-26, 22), (34, 74), lit=1., seed=6, open_=.8, hgt=h, h=(2.6, 3.8), gap=lambda x, z: abs(x + 1) < 3); [smoke_(e, *V.xy(x, z, 2.4)[:2], f.t, h_, 1., i) for i, (x, z, h_) in enumerate(((-10, 40, 300), (12, 46, 260), (3, 62, 210)))]
    A, B = V.xy(-4.4, 14, 0), V.xy(1.4, 15.5, 0); s = A[2]; [e.fill([(P[0] - 7, P[1]), (P[0] - 5, P[1] - 2.5 * P[2]), (P[0] + 5, P[1] - 2.5 * P[2]), (P[0] + 7, P[1])], .2, lambda X, Y: X, edge=3) for P in (A, B)]; a, b = (A[0], A[1] - 2.42 * A[2]), (B[0], B[1] - 2.42 * B[2]); C = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 26 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 30)]; e.line(C, 4)
    [put(e, shirt(), C[2 + 5 * i + 1][0], C[2 + 5 * i + 1][1] + .5 * (.52 + .1 * (i % 3)) * s, h=(.52 + .1 * (i % 3)) * s, rot=5 * math.sin(f.t * 1.6 + i), mid=True, lit=1.05, sh=0) for i in range(5)]; hop(e, V, 0, 0)
@pic(words='dark')
def _(e, u):
    def A(e): tmap(e, 9)
    def B(e):
        V = View(0, 3.0, .35 * max(0., since('hand')), 0, 640, 1150); heaven(e, V, .9, f.t, .45, seed=197); g = lambda X, Z: .012 * fbm(X, Z, 6.) + 190 * step(130, 420, Z) * ridges(X, Z, 210, 6, .5, 22); land(e, V, g, sun=(-.7, .5, -.2), far=2600, haze=1900, tone=(.14, 1.)); town(e, V, 24, (-24, 24), (32, 56), lit=1., seed=9, open_=.8, h=(3.2, 5.2), gap=lambda x, z: abs(x) < 3)
        mat = lambda x, z: quad(e, V, [(x - .34, z, .01), (x + .34, z, .01), (x + .34, z + 1.15, .01), (x - .34, z + 1.15, .01)], .52, lambda X, Y: X, 3)
        z0 = 6.4; [mat(-3.9 + .78 * i, z0 + 1.6 * j) for j in range(3, -1, -1) for i in range(11)]; mat(0, z0 + 8.6)
    turn(e, 'hand', A, B, 1., -.9); label('Uthman ibn Abi al-As', 540, 330, 58, on('town', 1., -.2) * (1 - on('hand', .7, -1.1)), side='c', ar='عثمان بن أبي العاص')
@pic(words='light')
def _(e, u):
    k = e_((u - .8) / 5.4); n = on('sides', 2.4, -1.); h0 = hv(34.); zK = 96.; h = lambda X, Z: h0(X, Z) * step(zK - 82, zK + 14, Z + .7 * np.abs(X)); up = 1.7 + 62 * k; V = View(0, up, -6. * (1 - k) - 26 * k, 0, 930 - 640 * k, 880 + 90 * k); heaven(e, V, .62 - .46 * n, f.t, .5, seed=198, stars=.6 * n); land(e, V, h, sun=(-.8, .42, -.1), far=4200, haze=1700, tone=(.05, .92 - .46 * n), look=lambda X, Z, l, d: np.maximum((.05 + (.87 - .46 * n) * l), .98 * n * step(1.0, .82, np.hypot(X, Z - zK - 5) / 46)))
    n > .02 and town(e, V, 150, (-150, 144), (60, 250), lit=.42 + .3 * (1 - n), seed=12, lamp=n, open_=.7, hgt=h, h=(5 * n + .3, 13 * n + .4), gap=lambda x, z: math.hypot(x, z - zK - 5) < 54 or z < 40)
    if n > .02:
        r = np.random.default_rng(6); D = []
        for i in range(1500): R = 9.5 + 34 * r.uniform() ** 1.25; a = r.uniform(0, 6.283) + u * .16 * (12 / R) ** .5; D.append((zK + 5 + R * math.sin(a), R * math.cos(a), r.uniform(1.5, 1.8), i))
        done = False
        for z, x, m, i in sorted(D, reverse=True):
            if not done and z < zK: kaabanow(e, V, 0, zK, 1.); done = True
            if abs(x) < 6.2 and zK - .5 < z < zK + 10.5: continue
            X, Y, s = V.xy(x, z, 0); e.fill([(X - .30 * s, Y), (X - .22 * s, Y - m * s), (X + .22 * s, Y - m * s), (X + .30 * s, Y)], (1.02, .30, .98, .12)[i % 4], edge=1)
        for a in np.linspace(.2, 6.0, 7): X, Y, s = V.xy(47 * math.cos(a), zK + 5 + 47 * math.sin(a), 0); e.line([(X, Y), (X, Y - 20 * s)], max(2, int(.5 * s)), 255); e.fill(arc(X, Y - 20.5 * s, 2.1 * s, 1.0 * s, 0, 6.283, 14), 1.04, edge=2); e.w = np.maximum(e.w, .8 * n * np.exp(-((xx - X) ** 2 + (yy - Y + 20 * s) ** 2) / (2 * (7 * s) ** 2))).astype(np.float32)
        r = np.random.default_rng(12); L = [(r.uniform(-150, 144), r.uniform(60, 250), r.uniform(5, 9), r.uniform(5, 9), r.uniform(5 * n + .3, 13 * n + .4), int(r.integers(1e6))) for _ in range(150)]
        for x, z, w, d_, hh, sd in L:
            if math.hypot(x + w / 2, z - zK - 5) < 54 or (sd % 97) / 97 > n * 1.3 - .3: continue
            y = ground(h, x + w / 2, z)
            for j in range(3): X, Y, s = V.xy(x + w * (.2 + .3 * j), z - .05, y + hh * (.35 + .4 * ((sd + j) % 2))); -20 < X < W + 20 and (e.fill([(X - .5 * s, Y), (X + .5 * s, Y), (X + .5 * s, Y - 1.3 * s), (X - .5 * s, Y - 1.3 * s)], 1.04, edge=0), e.fill(arc(X, Y - .6 * s, 1., 1., 0, 6.283, 6), 1.04, edge=0)); e.w = np.maximum(e.w, .5 * (np.hypot(xx - X, yy - Y) < 1.9 * s)).astype(np.float32)
        X, Y, s = V.xy(0, zK + 5); G = np.exp(-((xx - X) / (50 * s)) ** 2 - ((yy - Y) / (30 * s)) ** 2); e.w = np.maximum(e.w, .55 * n * G).astype(np.float32)
finish()
