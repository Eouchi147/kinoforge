from storyplaces import *
begin('wind', ['The people who', 'thought it was rain'], ("Read it in Qur'an 46:21-25", 'اقرأها في سورة الأحقاف 21-25'), verse={3: dict(part='aaqib-046024', a=0.00, b=26.50, t=[0.0, 8.03, 13.73, 19.39], ar='0-4 5-8 9-13 14-17', en=['And when they saw it as a cloud approaching their valleys, they said,', '“This is a cloud bringing us rain!” Rather, it is that for which', 'you were impatient: a wind, within it a painful punishment,'], ref="Qur'an 46:24")})
SUN = (-.7, .42, -.3); Q0 = lambda X, Z: X * 0.
def tower(e, V, x, z, w, H, y=0., lit=1., seed=0):  # a proud tall building of cut stone: three steps, tall pillars along its front, a heavy crown, almost no window
    F = lambda P, t, v=None, ed=4: quad(e, V, P, t * lit, v, ed); b = y; k = w; ed = 5 if V.xy(x, z, 0)[2] > 22 else 3; vx = V.x > x
    for j in range(3):
        h = H * (.52, .30, .18)[j]; a, a2 = k / 2, k * .45; s, s2 = (x + a, x + a2) if vx else (x - a, x - a2)
        F([(s, z, b), (s, z + k, b), (s2, z + k * .95, b + h), (s2, z + .05 * k, b + h)], .28, lambda X, Y: X, ed); F([(x - a, z, b), (x + a, z, b), (x + a2, z + .05 * k, b + h), (x - a2, z + .05 * k, b + h)], .74, lambda X, Y: Y + 3 * np.sin(X / 40), ed)
        n = (6, 5, 3)[j]
        for c in range(n): u = (c + .5) / n * 2 - 1; g = .30 * 2 * a / n; F([(x + u * a * .92 - g, z - .02, b + .05 * h), (x + u * a * .92 + g, z - .02, b + .05 * h), (x + u * a * .86 + g * .9, z + .04 * k, b + .84 * h), (x + u * a * .86 - g * .9, z + .04 * k, b + .84 * h)], .98, lambda X, Y: X, 3 if ed > 3 else 1)
        F([(x - a2 * 1.12, z - .05, b + .88 * h), (x + a2 * 1.12, z - .05, b + .88 * h), (x + a2 * 1.18, z - .1, b + h), (x - a2 * 1.18, z - .1, b + h)], .95, lambda X, Y: Y, ed)
        if j == 0: F([(x - .07 * k, z - .04, b), (x + .07 * k, z - .04, b), (x + .06 * k, z - .02, b + .34 * h), (x - .06 * k, z - .02, b + .34 * h)], .04, None, 3)
        b += h; k *= .70
def country(e, u, day=.85, up=16., hz=820, f_=1150, z=0., seed=241):
    g = lambda X, Z: 1.2 * fbm(X, Z, 60.) + 15 * step(60, 150, Z) * (.4 + .6 * np.sin(X / 31. + 1.) ** 2) + 120 * step(230, 520, Z) * ridges(X, Z, 260, 6, .5, 63); V = View(0, up, z, 0, hz, f_); heaven(e, V, day, f.t, .30, seed=seed); return V, g
def fields(X, Z, l, d): c = np.minimum(np.abs(np.sin(X / 3.1 + 1.6 * np.sin(Z / 7.))), np.abs(np.sin(Z / 3.7 + 1.4 * np.sin(X / 6.)))); return np.where((c < .10) & (Z < 90), .16, .14 + .86 * l)
@pic(push=(1, 1.04, 540, 800))
def _(e, u):
    V, g = country(e, u); k = min(1., u / 7.); stormcloud(e, 700 - 90 * k, 690 + 40 * k, 760 + 300 * k, 330 + 130 * k, f.t); fr = 330 - 290 * e_(k); land(e, V, g, sun=SUN, far=2600, haze=1700, tone=(.10, 1.), look=lambda X, Z, l, d: fields(X, Z, l, d) * (1 - .55 * step(fr - 12, fr + 12, Z + 8 * np.sin(X / 17.)) * step(420, 380, Z)))
    town(e, V, 16, (-26, 22), (38, 66), lit=1. - .4 * step(60, 40, fr), seed=16, hgt=g, open_=.5)
def hills(e, u, k, day=.9, z=0.):
    V, g = country(e, u, day, 9., 900, seed=242, z=z); land(e, V, g, sun=SUN, far=2600, haze=1700, tone=(.12, 1.)); r = np.random.default_rng(7); L = [(sd * (7 + r.uniform(0, 1) * z_ * .33), z_, i) for i, z_ in enumerate(np.linspace(190, 26, 26)) for sd in (-1 if i % 2 else 1,)]
    for x, z_, i in L: q = e_((k * 2.9 - .06 * i) / .8); q > .01 and (lambda y: tower(e, V, x, z_, 5.5 + 3.5 * ((i * .37) % 1), (15 + 12 * ((i * .61) % 1)) * q, y - .4, 1. - .15 * (z_ / 190), i))(ground(g, x, z_))
    return V, g
@pic(push=(1, 1.05, 540, 850))
def _(e, u): hills(e, u, max(0., since('hill', -1.2)) / 1.9 + .28 * min(1., u / 1.5), z=.4 * u)
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    def A(e): X = chart(e, 48.5, 19.2, 62); p = X(50.6, 18.1); spot(e, *p); label('Aad', p[0], p[1] - 104, 70, min(1., u / .7), side='c', ar='عاد'); q = X(39.83, 21.42); spot(e, *q, 8); label('Makkah', q[0] + 26, q[1] - 26, 44, .9, side='l', ar='مكّة')
    def B(e):
        V = View(0, 1.75, 0, 0, 780, 1250); heaven(e, V, .82, f.t, .4, seed=243); flat(e, V, tone=(.14, 1.)); [tower(e, V, x, z, w, H, 0., 1., i) for i, (x, z, w, H) in enumerate(((-15, 48, 9, 24), (14, 44, 9, 27), (-5.5, 36, 7, 20), (7, 30, 6.5, 17), (-9.5, 24, 6, 15)))]; gate(e, V, 15., 0., .95, 3.2, 3.4); k = since('they', -.7); k > 0 and dust(e, 540, 1120, 900, 130, .34 * min(1., k / 2.), 5)
    turn(e, 'god', A, B, 1., -1.2)
def near(e, u, k=1.):
    V = View(0, 1.75, 0, 0, 1010, 1150); heaven(e, V, .55, f.t, .3, seed=244); stormcloud(e, 560, 900 + 40 * k, 1700 + 300 * k, 900 + 160 * k, f.t * 2.2, .16, 2); flat(e, V, tone=(.06, .62)); street(e, V, 5.4, 8, .62, 26, open_=.3); r = np.random.default_rng(5)
    for i in range(7): sd = -1 if i % 2 else 1; z = 5.2 + 2.6 * i; X, Y, s = V.xy(sd * 2.5, z, 3.0 + .5 * (i % 3)); [e.fill([(X, Y), (X - sd * .02 * s, Y + .9 * s), (X - (.55 + .12 * math.sin(f.t * 9 + i)) * s, Y + (.80 + .10 * math.sin(f.t * 11 + i)) * s), (X - (.62 + .10 * math.sin(f.t * 8 + i)) * s, Y + (.12 + .08 * math.sin(f.t * 12 + i)) * s)], (.86, .5)[i % 2], lambda A, B: A + B, edge=4)]
    gale(e, f.t, .10 + .10 * k, 170, 3)
@pic(push=(1, 1.02, 540, 800))
def _(e, u): near(e, u, min(1., u / 20.))
def trunkdown(e, V, x, z, L, rot, d=.34, seed=0):  # a palm trunk that lies in the sand, hollow
    a = math.radians(rot); c, s_ = math.cos(a), math.sin(a); A, B = (x - c * L / 2, z - s_ * L / 2), (x + c * L / 2, z + s_ * L / 2); n = (-s_, c); a0, b0 = np.array(V.xy(A[0], A[1], d * .5)), np.array(V.xy(B[0], B[1], d * .5)); r0, r1 = d * a0[2] * .5, d * b0[2] * .42; v = (b0 - a0)[:2]; m = np.array([-v[1], v[0]]) / np.hypot(*v); e.fill([(p[0] + 18, p[1] + 16) for p in (a0[:2] - m * r0, b0[:2] - m * r1, b0[:2] + m * r1, a0[:2] + m * r0)], .20, soft=5)
    ang = math.atan2(v[1], v[0]); D = np.hypot(*v); rn = np.random.default_rng(seed); J = lambda p, q, c, d_: [p + (q - p) * t + m * c * (1 + .09 * (-1) ** i) * (r0 + (r1 - r0) * (t if d_ else 1 - t)) for i, t in enumerate(np.linspace(0, 1, 25))]; e.fill(J(a0[:2], b0[:2], -1, 1) + J(b0[:2], a0[:2], 1, 0), lambda X, Y: .84 - .62 * np.clip((((X - a0[0]) * m[0] + (Y - a0[1]) * m[1]) * (1 if m[1] > 0 else -1) / max(r0, 1) + .35), 0, 1) ** 1.2, lambda X, Y: ((X - a0[0]) * v[0] + (Y - a0[1]) * v[1]) / D * 1.0 + 9 * np.abs(((X - a0[0]) * m[0] + (Y - a0[1]) * m[1]) / max(r0, 1)) ** 2, edge=5)
    for p, r_ in (((a0, r0),) if a0[1] > b0[1] - 4 else ((b0, r1),)): E_ = lambda k: [(p[0] + r_ * k * (.55 * math.cos(t) * math.cos(ang) - math.sin(t) * math.sin(ang)), p[1] + r_ * k * (.55 * math.cos(t) * math.sin(ang) + math.sin(t) * math.cos(ang))) for t in np.linspace(0, 6.283, 30)[:-1]]; e.fill(E_(1.02), .92, lambda X, Y: np.hypot(X - p[0], Y - p[1]), edge=4); e.fill([q + rn.uniform(-.07, .07, 2) * r_ for q in map(np.array, E_(.72))], .04, edge=3)
def after(e, u, t=0.):
    V = View(0, 7.5, .22 * t, 0, 430, 1200); heaven(e, V, .92, f.t, .35, seed=245); g = lambda X, Z: .22 * fbm(X, Z, 9.) + .12 * np.sin(Z / 1.3 + X / 5. + 2 * np.sin(X / 7.)) + 90 * step(160, 520, Z) * ridges(X, Z, 260, 6, .5, 63); land(e, V, g, sun=SUN, far=2600, haze=1700, tone=(.14, 1.)); town(e, V, 15, (-24, 18), (34, 58), lit=1., seed=16, hgt=g, open_=1., h=(3.0, 5.0)); r = np.random.default_rng(8)
    [trunkdown(e, V, x + r.uniform(-.4, .4), z, r.uniform(3.0, 5.0), r.uniform(-34, 34) + (180 if i % 2 else 0), r.uniform(.60, .84), i) for i, (z, x) in enumerate((z, x) for z in (26, 21.5, 17.4, 13.8, 10.8) for x in ((-8.4, -2.8, 2.8, 8.4) if int(z * 2) % 2 == 0 else (-5.6, 0, 5.6)))]
def storm(e, u, k):
    V = View(0, 1.75, .3 * u, .02 * math.sin(f.t * 7) * k, 800, 1150); heaven(e, V, .34, f.t * 3, .8, seed=246); flat(e, V, tone=(.10, .7)); street(e, V, 5.4, 8, .7, 26, open_=min(1., .2 + u / 5)); r = np.random.default_rng(12)
    for i in range(9): v = 900 + 260 * (i % 4); x = (r.uniform(0, 1500) + v * f.t) % 1700 - 300; y = r.uniform(250, 1250) + 60 * math.sin(f.t * 5 + i * 2); p = (dryleaf(i), blanket(), palmleaf(), shirt())[i % 4]; put(e, p, x, y, h=(60, 150, 190, 170)[i % 4], rot=(f.t * (240 + 40 * i) + 70 * i) % 360, mid=True, lit=.95, sh=0)
    [dust(e, 200 + 340 * i, 1080 + 30 * i, 760, 210, .5 * k, 6 + i) for i in range(3)]; gale(e, f.t, k)
@pic(push=(1, 1, 540, 850))
def _(e, u): turn(e, 'strong', lambda e: storm(e, u, 1. - .55 * on('strong', 1., -1.4)), lambda e: after(e, u, max(0., since('strong'))), 1.4, -.9)
def restless(e, u):  # the same town from nearer: the palms are thrown to and fro under the cloud
    V = View(0, 3.2, 0, 0, 760, 1150); heaven(e, V, .62, f.t, .4, seed=247); stormcloud(e, 470 + 24 * u, 330, 900, 300, f.t, .26, 4); flat(e, V, tone=(.12, .86)); town(e, V, 16, (-24, 22), (26, 60), lit=.86, seed=21, open_=.3, h=(2.6, 3.8))
    [palm(e, X, Y, r_ * s, f.t * 1.5 + i, .34, i) for i, (x, z, r_) in enumerate(((-9.5, 30, 8.), (6.5, 27, 7.2), (-3.4, 22, 6.6), (9.2, 19, 7.4), (-6.2, 15, 6.2))) for X, Y, s in (V.xy(x, z),)]; gale(e, f.t, .28, 60, 5)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e):
        V = View(0, 15., 0, 0, 480, 1150); heaven(e, V, .9, f.t, .4, seed=248); g = lambda X, Z: 90 * step(150, 420, Z) * ridges(X, Z, 230, 6, .5, 71) + .3 * fbm(X, Z, 30.); fr = 170 - 26 * u; sh = lambda X, Z: step(fr + 40, fr + 30, Z + 6 * np.sin(X / 11.)) * step(fr - 30, fr - 20, Z + 6 * np.sin(X / 11.)); stormcloud(e, 300 + 60 * u, 330, 620, 200, f.t, .36, 4); land(e, V, g, sun=SUN, far=2600, haze=1700, tone=(.14, 1.), look=lambda X, Z, l, d: (.14 + .86 * l) * (1 - .45 * sh(X, Z))); r = np.random.default_rng(3); T = [(r.uniform(-34, 34), r.uniform(24, 110)) for _ in range(34)]
        town(e, V, 40, (-36, 30), (30, 100), lit=1., seed=18, hgt=g, open_=.4, h=(2.6, 3.8)); [palm(e, X, Y, r_ * s, f.t, .2, i) for i, (z, x, r_) in enumerate(sorted(((z, x, 5 + 3 * ((x * 7) % 1)) for x, z in T), reverse=True)) for X, Y, s in (V.xy(x, z, ground(g, x, z)),) if -60 < X < W + 60]; label('Madinah', 540, 1120, 66, on('town', .8, -.2), side='c', ar='المدينة'); k = max(0., 1 - u / 1.6); k > 0 and (gale(e, f.t, k, 150, 5), dust(e, 540, 900, 1300, 900, .7 * k, 3))
    turn(e, 'goes', A, lambda e: restless(e, max(0., since('goes', -1.))), 1., -1.1)
def ledge(e, u, day, drops=0.):  # a clay window ledge with an empty bowl
    room(e, .60 * (.55 + .45 * day), 1500, day=day, seed=249, bricks=True, t=f.t); D = [(250, 1130), (250, 470), (830, 470), (830, 1130)]; e.fill([(196, 1150), (196, 410), (884, 410), (884, 1150)], .52 * (.6 + .4 * day), lambda X, Y: X, edge=6)
    def out(g): V = View(0, 3., 0, 0, 900, 1100); heaven(g, V, .25 + .6 * day, f.t, .4, seed=250); stormcloud(g, 620 - 14 * u, 800, 900, 420, f.t, .20 + .22 * day, 4); flat(g, V, tone=(.10, .4 + .6 * day)); town(g, V, 12, (-16, 14), (26, 44), lit=.4 + .6 * day, seed=19)
    opening(e, D, out); e.fill([(196, 1130), (884, 1130), (940, 1190), (140, 1190)], .92 * (.5 + .5 * day), lambda X, Y: Y, edge=6); e.fill([(140, 1190), (940, 1190), (940, 1246), (140, 1246)], .5 * (.5 + .5 * day), lambda X, Y: Y, edge=6); put(e, foodbowl(0), 540, 1172, h=170, lit=.55 + .5 * day)
@pic(push=(1, 1.10, 540, 950))
def _(e, u): ledge(e, u, 1. - .75 * e_((u - 1.) / 6.))
def rings(e, u):  # looking down into the bowl: drops fall, rings run
    boards(e, .42, (300, 300, 900)); x, y, R = 540, 800, 460; e.fill(arc(x + 22, y + 34, R * 1.04, R, 0, 6.283, 70), .10, soft=20); e.fill(arc(x, y, R, R * .97, 0, 6.283, 90), .62, lambda A, B: np.hypot(A - x, B - y), edge=7); r = np.random.default_rng(6); D = []
    for i in range(26): t0 = .2 + (0 if i == 0 else 1.1 + 2.2 * (i / 26) ** .7 + .1 * r.uniform()); a, q = r.uniform(0, 6.283), 330 * r.uniform() ** .6 * (i > 0); D.append((t0, x + q * math.cos(a), y + q * math.sin(a)))
    def T(X, Y):
        v = np.full(X.shape, .50, f32) + .16 * np.clip((x - X - Y + y) / 900, -1, 1)
        for t0, a, b in D:
            if u > t0: d = np.hypot(X - a, Y - b); s = 210 * (u - t0); v = v + .42 * np.sin((d - s) / 15) * np.exp(-((d - s * .72) / (40 + s * .30)) ** 2) * math.exp(-(u - t0) / 1.6)
        return np.clip(v, .06, 1.03)
    e.fill(arc(x, y, R * .88, R * .85, 0, 6.283, 80), T, lambda A, B: B + 5 * np.sin(A / 60), edge=5); [e.fill(arc(a, b, 15, 15, 0, 6.283, 14), 1.03, edge=3) for t0, a, b in D if 0 < u - t0 < .12]
def tonight(e, u):  # a window tonight: rain on the glass, a street lamp behind it
    e.t[:] = .10; e.v = (yy + 3 * np.sin(xx / 80)).astype(np.float32); V = View(0, 5., 0, 0, 1000, 1000); heaven(e, V, .06, f.t, .3, seed=251); flat(e, V, tone=(.02, .22), peb=0); [cube(e, V, x, z, w, 8, h, 0, .26, i, lamp=.8, open_=0) for i, (x, z, w, h) in enumerate(((-17, 34, 9, 11), (6, 36, 11, 13), (-6, 40, 9, 9)))]; X, Y, s = V.xy(2.2, 14, 0); e.fill([(X - 9, Y), (X - 7, Y - 7.4 * s), (X + 7, Y - 7.4 * s), (X + 9, Y)], .05, edge=4); e.fill([(X - 6, Y - 7.4 * s), (X - 1.5 * s, Y - 7.7 * s), (X - 1.5 * s, Y - 7.5 * s), (X + 6, Y - 7.2 * s)], .05, edge=4); lx, ly = X - 1.5 * s, Y - 7.45 * s; e.fill([(lx - 38, ly), (lx + 38, ly), (lx + 24, ly + 26), (lx - 24, ly + 26)], 1.04, edge=4)
    G = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * 170 ** 2)); C = np.exp(-((xx - lx) / (60 + .42 * (yy - ly).clip(0))) ** 2) * (yy > ly) * np.exp(-(yy - ly).clip(0) / 700); e.t = np.clip(e.t + .55 * G + .34 * C, 0, 1.04).astype(np.float32); e.w = np.maximum(e.w, np.clip(.9 * G + .5 * C, 0, 1)).astype(np.float32); rain(e, f.t, 70, 1., 4, .06); r = np.random.default_rng(2)
    for i in range(150):  # drops on the glass; some of them run down
        x, y, m = r.uniform(40, 1040), r.uniform(60, 1600), r.uniform(5, 15); v = (46 + 60 * (i % 3)) if i % 4 == 0 else 0; y0 = (y + v * f.t) % 1640; v and e.line([(x + 3 * math.sin(q / 40 + i), y0 - q) for q in range(0, 190, 20)], 3, 90); e.fill(arc(x, y0, m, m * 1.2, 0, 6.283, 14), .30, lambda A, B: B, edge=2); e.fill(arc(x - m * .25, y0 + m * .35, m * .45, m * .4, 0, 6.283, 9), 1.03, edge=0)
    [e.fill(P, .20, v, edge=6) for P, v in (([(-9, -9), (56, -9), (56, Hh + 9), (-9, Hh + 9)], lambda X, Y: X), ([(1024, -9), (W + 9, -9), (W + 9, Hh + 9), (1024, Hh + 9)], lambda X, Y: X), ([(522, -9), (558, -9), (558, 1640), (522, 1640)], lambda X, Y: X), ([(-9, 1636), (W + 9, 1636), (W + 9, Hh + 9), (-9, Hh + 9)], lambda X, Y: Y))]
@pic(push=(1, 1.05, 540, 800), words='light')
def _(e, u): turn(e, 'hear', lambda e: rings(e, u), lambda e: tonight(e, u), 1.2, -1.)
finish()
