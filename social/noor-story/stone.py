from storyplaces import *
begin('stone', ['The army that lost', 'to a river'], ("Read it in the Qur'an, 2:249 to 251", 'اقرأها في سورة البقرة'), verse={5: dict(part='002250', a=0, b=22.4, ar='0-3 4-8 9-10 11-14', en=['And when they went forth to [face] Goliath and his', 'soldiers, they said, “Our Lord, pour upon us patience', 'and plant firmly our feet and give us victory', 'over the disbelieving people.”'], ref="Qur'an 2:250")})
Q0 = lambda X, Z: .16 * fbm(X, Z, 14)
FAR = lambda X, Z: Q0(X, Z) + 60 * step(150, 360, Z) * ridges(X, Z, 170, 6, .5, 17)
def water(e, V, z0, z1, u, k=1., wob=.8):  # a river across the way; k: how wide it already is
    x = np.linspace(-90, 90, 60); n = lambda z, s: z + wob * (np.sin(x / 9 + s) + .5 * np.sin(x / 3.7 + 2 * s)); zm = (z0 + z1) / 2; a, b = zm - (zm - z0) * k, zm + (z1 - zm) * k; A = [V.xy(p, q)[:2] for p, q in zip(x, n(a, 1.))]; B = [V.xy(p, q)[:2] for p, q in zip(x, n(b, 2.))]; Zf = lambda Y: V.f * V.y / np.maximum(1., Y - V.hz)
    e.fill(A + B[::-1], lambda X, Y: np.clip(.62 + .34 * np.sin(Zf(Y) * 3.2 + 1.8 * np.sin((X - 540) * Zf(Y) / V.f * .9 + 1.2 * u) - 1.6 * u), .10, 1.03), lambda X, Y: Y + 5 * np.sin(X / 50 + Y / 23 + 2 * u), edge=5); e.line([(p, q + 5) for p, q in A], 7, 170)
def spear(e, a, b, w): a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.hypot(*(b - a)); n = np.array([-d[1], d[0]]); e.fill([a + d * 6 * w - n * w * .5, b - n * w * .6, b + n * w * .6, a + d * 6 * w + n * w * .5], .40, lambda X, Y: X, edge=3); e.fill([a, a + d * 5 * w + n * w * 1.7, a + d * 9 * w, a + d * 5 * w - n * w * 1.7], .92, lambda X, Y: Y, edge=4)
def spears(e, V, L, m=3.4, lean=.0, dk=.10):  # spears held upright: (x, z)
    for x, z in sorted(L, key=lambda q: -q[1]):
        X, Y, s = V.xy(x, z, 0); l = lean(x, z) if callable(lean) else lean; yw = 1.1 * math.sin(x * 9 + z * 5) - .5 if callable(lean) else 0.; T = V.xy(x + m * math.sin(l) * math.cos(yw), z + m * math.sin(l) * math.sin(yw), m * math.cos(l))[:2]; w = max(1.2, .028 * s); e.fill([(X - w, Y), (T[0] - w, T[1]), (T[0] + w, T[1]), (X + w, Y)], dk, edge=0); d = np.array(T) - (X, Y); d = d / max(1e-6, np.hypot(*d)); p = (-d[1], d[0]); h = .34 * s * (.5 + .5 * abs(math.cos(l)) if callable(lean) else 1); e.fill([(T[0] + d[0] * h, T[1] + d[1] * h), (T[0] + p[0] * h * .24, T[1] + p[1] * h * .24), (T[0] - d[0] * h * .2, T[1] - d[1] * h * .2), (T[0] - p[0] * h * .24, T[1] - p[1] * h * .24)], .06, edge=0)
def host(e, V, n, x, z, seed, m=1.7, tone=(.14, .46), every=2, lean=0., lit=1.): r = np.random.default_rng(seed + 50); spears(e, V, [(r.uniform(*x), r.uniform(*z)) for _ in range(n // every)], lean=lean); crowd(e, V, Q0, n, x, z, seed, m, tone, lit)
@pic(push=(1, 1.06, 540, 850))
def _(e, u): V = View(0, 9., .25 * u, 0, 470, 1300); heaven(e, V, .9, f.t, .5, seed=171); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1900, tone=(.14, 1.)); water(e, V, 35, 72, u); host(e, V, 150, (-17, 17), (14.5, 32), 3)
@pic(push=(1, 1.06, 560, 800))
def _(e, u):
    def A(e):
        P = chart(e, 35.45, 32.0, 330); J = np.array(curve([P(35.60, 32.72), P(35.56, 32.5), P(35.60, 32.3), P(35.55, 32.12), P(35.58, 31.95), P(35.54, 31.76)], 90, False)); J = J + np.column_stack([9 * np.sin(np.arange(len(J)) * .9), 0 * J[:, 0]]); n = np.gradient(J, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.maximum(1e-6, np.hypot(n[:, 0], n[:, 1]))[:, None] * 10; e.fill(np.vstack([J + n, (J - n)[::-1]]), .42, lambda X, Y: X + Y, edge=4); route(e, [P(36.6, 31.9), P(36.3, 32.05), P(36.0, 32.0), P(35.8, 32.12), P(35.64, 32.14)], min(1., u / 3.4), 11, 1); label('Saul (Talut)', *P(36.18, 32.42), 66, on('Saul', .8, -.3), side='c', ar='طالوت')
    def B2(e): V = View(0, 3.0, .35 * u, 0, 620, 1300); heaven(e, V, .92, f.t, .4, seed=172); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1900, tone=(.14, 1.)); water(e, V, 44, 60, u); stones(e, V, Q0, 50, 8); host(e, V, 60, (-9, 9), (13, 34), 5)
    turn(e, 'test', A, B2, 1.4, -1.2)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    k = on('almost', 3.5, -.4); a = np.sin(yy / 40 + 1.5 * np.sin(xx / 110 + 1.2 * u) + 1.7 * u); e.t = (.50 + .16 * a + .30 * np.clip(1 - 5 * np.abs(a + np.sin(xx / 90 + 1.3 * np.sin(yy / 70 - u) + u)) / 2, 0, 1)).astype(np.float32); e.v = (yy + 12 * np.sin(xx / 88 + 1.2 * u + a) + 3 * NZ).astype(np.float32); r = np.random.default_rng(6)
    for i in range(26):
        t0 = r.uniform(0, 1.6) + (0 if i < 7 else 1.) ; x, y = r.uniform(40, 1040), r.uniform(90, 900); g = ((u * .8 + t0) % 1.5) / 1.5; q = 1. if i < 7 else float(np.clip(k * 26 - i, 0, 1)); q > .05 and [e.line(arc(x, y, 150 * g * o, 66 * g * o, 0, 6.283, 40), max(2, int(8 * (1 - g))), int(210 * (1 - g) * q)) for o in (1., .7)]
    B = curve([(-30, 1010), (200, 960), (420, 1010), (640, 985), (860, 1030), (1110, 980)], 80, False); s = E(1.); soil(s, .82, 0, 90, 27); m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(np.vstack([B, [(W + 40, Hh + 20), (-40, Hh + 20)]]))], 255); m = m > 127; [getattr(e, q).__setitem__(m, getattr(s, q)[m]) for q in ('t', 'v', 'o', 'w')]; e.line(B, 8, 220); e.line([(x, y + 14) for x, y in B], 4, 90)
    for i, (x, y, h, t_) in enumerate(((150, 1190, 190, 24), (390, 1250, 170, -30), (820, 1240, 190, 12), (1000, 1130, 160, -18))): put(e, helmet(), x, y, h=h, rot=t_, lit=.95)
@pic(push=(1, 1.06, 540, 760))
def _(e, u):
    s = on('stands', 2.2, -.8); V = View(0, 3.4, 0, 0, 1010 - 400 * s, 1300); heaven(e, V, .85, f.t, .5, seed=173); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1500, tone=(.14, 1.)); r = np.random.default_rng(8); L = [(r.uniform(-60, 60), r.uniform(58, 110)) for _ in range(520)]; spears(e, V, L, 4.6 * max(.02, s)); s > .02 and crowd(e, V, Q0, 230, (-52, 52), (58, 84), 11, 1.8 * s, (.10, .26))
    dust(e, 540 + 40 * u, V.xy(0, 30)[1], 1100, 130, .40, 4); [stand(e, V, Q0, bush(i, 1.), x, z, .9, lit=.9) for i, (x, z) in enumerate(((-4.6, 13), (5.2, 11), (3.1, 19), (-9, 24), (9.5, 27), (-2.2, 33)))]; stones(e, V, Q0, 40, 3)
@pic(push=(1, 1.05, 540, 820))
def _(e, u): V = View(0, 4.6, 0, 0, 560, 1300); heaven(e, V, .88, f.t, .5, seed=174); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1700, tone=(.14, 1.)); host(e, V, 300, (-46, 46), (52, 92), 12, 1.75, (.10, .3), 1); dust(e, 300 + 60 * u, V.xy(0, 34)[1], 1000, 110, .42, 6); r = np.random.default_rng(7); [(spear(e, (X + .5 * s, Y - 3.0 * s), (X + .42 * s, Y + .02 * s), .05 * s), put(e, shield(), X, Y, h=1.2 * s, lit=.95)) for X, Y, s in (V.xy(-4.4 + 1.25 * i, 9.6 + .5 * (i % 2)) for i in range(8))]
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, 2.0, 0, 0, 640, 1250); heaven(e, V, .80, f.t, .5, seed=175); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1700, tone=(.14, 1.)); stones(e, V, Q0, 34, 9)
    for x, z in ((-2.1, 8.2), (-.4, 8.8), (1.5, 8.4), (-1.35, 6.5), (.75, 6.2)): X, Y, s = V.xy(x, z); put(e, skin_(0.), X, Y, h=.5 * s, lit=1., flip=x > 1)
    k = e_((u - .6) / 1.4) * (1 - e_((u - 4.6) / 1.2)); X, Y, s = V.xy(2.0, 6.0); p = prop('jar'); a = -112 * k; h = .95 * s; put(e, p, X, Y, h=h, lit=1.) if k < .02 else put(e, p, X - .1 * s * k, Y - h * .5 - .28 * s * k, h=h, rot=a, mid=True, lit=1., sh=0)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, 2.0, 0, 0, 640, 1250); heaven(e, V, .52, f.t, 1.0, seed=176); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1500, tone=(.08, .72))
    for i in range(5): x = -2.9 + 1.42 * i; X, Y, s = V.xy(x, 6.4 + .15 * (i % 2)); spear(e, (X + .48 * s, Y - 3.1 * s), (X + .40 * s, Y + .02 * s), .055 * s); put(e, shield(), X, Y, h=1.25 * s, lit=.92)
    rain(e, f.t, 170, min(1., u / 1.6), 3, .10)
    for i in range(30): r = np.random.default_rng(i + int(f.t * 3 + i * .37) * 100); x, z = r.uniform(-5, 5), r.uniform(4.2, 12); X, Y, s = V.xy(x, z); g = (f.t * 3 + i * .37) % 1; u > .8 and e.line(arc(X, Y, .22 * s * g, .06 * s * g, 0, 6.283, 20), 3, int(200 * (1 - g)))
def riverpage(e, x0, y0, x1, y1, u=0.):  # a small picture of a river, as it is printed in a book
    e.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .90, lambda X, Y: Y, edge=4); h = y1 - y0; q = np.linspace(0, 1, 26); e.fill([(x0 + (x1 - x0) * t, y0 + h * (.36 - .16 * abs(math.sin(5 * t)))) for t in q] + [(x1, y0 + h * .44), (x0, y0 + h * .44)], .56, lambda X, Y: X * .8 + Y, edge=3); m = (x0 + x1) / 2; A = [(m + (x1 - x0) * (.05 + .36 * t) * 1. + 16 * math.sin(6 * t), y0 + h * (.44 + .55 * t)) for t in q]; B = [(m - (x1 - x0) * (.05 + .30 * t) + 16 * math.sin(6 * t), y0 + h * (.44 + .55 * t)) for t in q]; e.fill(A + B[::-1], lambda X, Y: np.clip(.62 + .4 * np.sin(Y / 6 + 2 * np.sin(X / 30 + u)), .1, 1), lambda X, Y: Y + 5 * np.sin(X / 24 + u), edge=4)
def slingpage(e, x0, y0, x1, y1): m = (x0 + x1) / 2; e.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .90, lambda X, Y: Y, edge=4); y = (y0 + y1) / 2; cord(e, [tuple(p) for p in curve([(m - 120, y0 + 40), (m - 96, y - 20), (m - 50, y + 60), (m + 4, y + 90)], 40, False)], 9); cord(e, [tuple(p) for p in curve([(m + 130, y0 + 60), (m + 116, y - 10), (m + 70, y + 60), (m + 14, y + 90)], 40, False)], 9); e.fill(arc(m + 8, y + 96, 74, 30, 0, 6.283, 40), .40, lambda X, Y: X + Y, edge=5); e.fill(arc(m + 8, y + 78, 40, 32, 0, 6.283, 30), .84, lambda X, Y: Y - .4 * X, edge=5)
@pic(push=(1, 1.06, 560, 800))
def _(e, u):
    def A(e):
        V = View(0, 3.0, 0, 0, 640, 1300); w = since('won', -.7) * 34; heaven(e, V, .92, f.t, .4, seed=174); land(e, V, FAR, sun=(-.6, .4, -.2), far=3000, haze=1700, tone=(.14, 1.)); r = np.random.default_rng(8); L = [(r.uniform(-40, 40), r.uniform(26, 84)) for _ in range(330)] + [(-9. + 2.2 * i + .9 * math.sin(i * 7), 9 + 14 * abs(math.sin(i * 2.4))) for i in range(9)]; spears(e, V, L, 4.2, lambda x, z: 1.50 * e_((w - (x + 46) * .8) / 16.)); dust(e, 540, V.xy(0, 30)[1], 1200, 150, .40 * min(1., max(0., since('won', .4))) * max(0., 1 - max(0., since('won', 2.)) / 2.4), 4)
    def B2(e):
        boards(e, .42, (300, 460, 800)); a = since('three', -1.); n = 4; k = np.clip(a * 1.6, 0, n); x0, x1, y0, y1 = 80, 1000, 500, 1200; e.fill([(x0 + 14, y0 + 26), (x1 + 20, y0 + 26), (x1 + 20, y1 + 30), (x0 + 14, y1 + 30)], .08, soft=16); m = 540; page = lambda a_, b_, t=.96: e.fill([(a_, y0), (b_, y0 + 8), (b_, y1 + 8), (a_, y1)], t, lambda X, Y: Y + .03 * X, edge=5); page(m, x0); page(m, x1); [e.line([(x0 + 60, y0 + 90 + 62 * i), (m - 60, y0 + 90 + 62 * i)], 5, 120) for i in range(9)]; (riverpage if k > 0 else slingpage)(e, m + 60, y0 + 90, x1 - 50, y1 - 110, *((u,) if k > 0 else ()))
        if 0 < k < n:
            q = k % 1; c = math.cos(math.pi * q); X = m + (x1 - m) * c; h = 46 * math.sin(math.pi * q); e.fill([(m, y0), (X, y0 - h), (X, y1 - h * .4), (m, y1)], .90 - .2 * abs(math.sin(math.pi * q)), lambda A, B: B + .05 * A, edge=5); k < .5 and c > .25 and slingpage(e, m + 60 * c, y0 + 90, m + (x1 - m - 50) * c, y1 - 110)
        e.line([(m, y0), (m, y1)], 6); g = on('river', .8, -.2); e.w = np.maximum(e.w, .5 * g * np.exp(-((xx - 780) / 260) ** 4 - ((yy - 840) / 280) ** 4)).astype(np.float32)
    turn(e, 'three', A, B2, 1.3, -2.2)
@pic(push=(1, 1.07, 420, 950))
def _(e, u):
    room(e, .46, 1130, lamp=(330, 330, 760, 1.1), t=f.t, seed=177, bricks=False); e.t[:1130] = np.clip(e.t[:1130] + .05, 0, 1)
    for y in range(120, 1130, 150): e.line([(-9, y), (W + 9, y)], 3, 120)
    for y in range(120, 1130, 150): [e.line([(x + (75 if (y // 150) % 2 else 0), y), (x + (75 if (y // 150) % 2 else 0), y + 150)], 3, 120) for x in range(-30, W + 80, 150)]
    e.fill([(-9, 1130), (W + 9, 1130), (W + 9, 1330), (-9, 1330)], .90, lambda X, Y: Y + 3 * np.sin(X / 90), edge=6); e.fill([(-9, 1330), (W + 9, 1330), (W + 9, 1376), (-9, 1376)], .5, edge=5); e.fill(arc(250, 1246, 210, 44, 0, 6.283, 50), .36, lambda X, Y: Y, edge=6); c = since('One', -.2); fl = 1. if c < .3 else max(0., 1 - (c - .3) / .25); k = min(.34, .06 + .06 * u); put(e, tap_(), 330, 1212, h=560, lit=1., sh=0); X = 330 - 160 * 560 / 420 + 90 * 560 / 420 
    fl > .02 and e.fill([(X - 13 * fl, 895), (X + 13 * fl, 895), (X + 9 * fl, 1210), (X - 9 * fl, 1210)], lambda A, B: np.clip(.8 + .3 * np.sin(B / 11 - f.t * 26), .2, 1.03), lambda A, B: A, edge=4); put(e, glass_(round(k, 2)), X, 1258, h=200, lit=1.05, sh=.4)
    put(e, fullplate(), 720, 1236, h=170, lit=1.); put(e, prop('phone'), 940, 1300, h=250, rot=0, lit=1.) ; put(e, bankcard(), 560, 1316, h=78, rot=-4, lit=1.)
finish()
