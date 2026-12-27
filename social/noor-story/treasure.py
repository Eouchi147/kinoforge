from storyplaces import *
begin('treasure', ['The wall in the', 'unkind town'], ("Read it in Qur'an 18:77-82", 'اقرأها في سورة الكهف 77-82'))
SUN = (-.7, .45, -.3)
def lane(e, u, open_=0., day=.85, z=0., hz=760, lit=1., seed=221, wide=4.4): V = View(0, 1.65, z, 0, hz, 1250); heaven(e, V, day, f.t, .4, seed=seed); flat(e, V, tone=(.16 * lit, .98 * lit)); street(e, V, wide, 9, .95 * lit, 22, open_=open_); return V
def doorstep(e, a, view=None, lit=1.): room(e, .74 * lit, 1210, day=.95, seed=222, bricks=True, t=f.t, floor=.72 * lit); door_(e, 600, 1210, 430, 760, a, view, lit); step_(e, 600, 1210, 620, lit); put(e, foodbowl(0), 330, 1262, h=112, lit=1.05)
@pic(push=(1, 1.06, 540, 850))
def _(e, u): turn(e, 'asked', lambda e: lane(e, u, 1 - e_((u - .7) / 1.7), z=.25 * u), lambda e: doorstep(e, .9 * (1 - on('no', .8, -.5)), lambda g: room(g, .30, 1230, lamp=(560, 700, 380, 1.), t=f.t, seed=6, bricks=False)), 1., -.6)
@pic(push=(1.05, 1, 540, 850))
def _(e, u):
    q = lambda X, Z: 1.4 * fbm(X, Z, 40) * step(14, 40, Z) + 60 * step(120, 340, Z) * ridges(X, Z, 170, 6, .5, 9); V = View(0, 7.5, 1.2 * u, 0, 560, 1250); heaven(e, V, .92, f.t, .45, seed=222); land(e, V, q, sun=(-.6, .45, -.2), far=3000, haze=1900, tone=(.14, 1.)); p = on('part', 1.6, -.9)
    for sd in (-1, 1):  # the road; it divides where they must part
        w = lambda z: V.xy(sd * (.10 * max(0., z - 26) * (1 + .010 * z)) * p + 1.6 * math.sin(z / 19.), z, ground(q, sd * (.10 * max(0., z - 26) * (1 + .010 * z)) * p + 1.6 * math.sin(z / 19.), z) + .03); Z = np.geomspace(4.6 + 1.2 * u, 118, 46); S = [[(w(z)[0] + c * .8 * w(z)[2] * (1 + .10 * math.sin(3.1 * z + c)), w(z)[1]) for z in Z] for c in (-1, 1)]; e.fill(S[0] + S[1][::-1], .80, lambda X, Y: Y + 5 * np.sin(X / 60 + Y / 40), edge=0); [e.line(l, 3, 120) for l in S]
    [stand(e, V, q, bush(i, 1.), x, z, 1.1, lit=.95) for i, (x, z) in enumerate(((-7, 30), (6.2, 21), (-16, 48), (-11, 36), (-22, 62), (-5, 52), (3.2, 60), (30, 70), (7.6, 18.5), (-9.5, 24), (22, 80)))]; stones(e, V, q, 30, 8)
    label('al-Khidr', 170, 560, 60, on('taught', .8, -.2), side='c', ar='الخضر'); label('Moses', 900, 860, 60, on('moses', .8, -.2), side='c', ar='موسى')
def wall3(e, V, lean, x=-1.0, z0=4.6, z1=17., h=4.4, lit=1., seed=5, grass=0.):  # a wall of stones along the street; lean: metres its top hangs over
    r = np.random.default_rng(seed); X = lambda up: x + lean * (up / h) ** 1.15; F = lambda P, t, v, ed: quad(e, V, P, t, v, ed); th = .8
    if lean > .05: quad(e, V, [(x, z0 + .2, .01), (x + 1.5 * lean + .6, z0 + .6, .01), (x + 1.5 * lean + .6, z1, .01), (x, z1, .01)], .30 * lit, lambda X_, Y: Y, 0)
    F([(X(0), z0, 0), (X(0), z1, 0), (X(h), z1, h), (X(h), z0, h)], .08, None, 5); n = 11; dh = h / n
    for j in range(n):
        z = z0 - .7 * (j % 2) * .6
        while z < z1:
            w = r.uniform(.55, 1.25); a, b = max(z, z0) + .03, min(z + w, z1) - .03; u0, u1 = j * dh + .03, (j + 1) * dh - .02 - r.uniform(0, .03); q = r.uniform(.52, .78) * lit; b > a + .08 and F([(X(u0), a, u0), (X(u0), b, u0), (X(u1), b, u1), (X(u1), a, u1)], q, lambda A, B: B + .22 * A, 3 if z < 10 else 2); z += w
    F([(x - th, z0, 0), (x, z0, 0), (X(h), z0, h), (X(h) - th, z0, h)], .10, None, 5)
    for j in range(n):
        c = r.uniform(.35, .65); u0, u1 = j * dh + .03, (j + 1) * dh - .03
        for a, b in ((.02, c - .02), (c + .02, .98)): F([(X(u0) - th * (1 - a), z0 - .01, u0), (X(u0) - th * (1 - b), z0 - .01, u0), (X(u1) - th * (1 - b), z0 - .01, u1), (X(u1) - th * (1 - a), z0 - .01, u1)], r.uniform(.80, .98) * lit, lambda A, B: B, 4)
    if grass > 0:
        for i in range(60): z = z0 + .1 + (z1 - z0) * r.uniform() ** 1.6; X_, Y, s = V.xy(x + r.uniform(.02, .3), z); [e.line([(X_, Y), (X_ + d * .07 * s + 3 * math.sin(f.t * 1.7 + i), Y - grass * r.uniform(.2, .5) * s)], max(2, int(.012 * s)), 235) for d in (-1, 0, 1)]
def sand(e, x, y0, y1, k=1., w=7): [e.fill(arc(x + 2.5 * math.sin(i * 3.1 + f.t * 9), y0 + (y1 - y0) * ((i / 26 + f.t * 1.6) % 1) ** 1.6, w * .4, w * .9, 0, 6.283, 8), .97 if i % 3 else .3, edge=0) for i in range(int(26 * k))]
@pic(push=(1, 1.06, 480, 800))
def _(e, u):
    s = on('straight', 2.2, -.7); L = 1.25 * (1 - s) + .02 * math.sin(f.t * 3) * (1 - s); V = lane(e, u, 0., z=0., hz=800, seed=223, wide=7.4); wall3(e, V, L); k = max(0., 1 - s * 1.1)
    for z, up in ((5.6, 2.9), (7.2, 3.5), (9.4, 2.4)): a, b = V.xy(-1.0 + L * (up / 4.4) ** 1.15 + .02, z, up), V.xy(-1.0 + L * (up / 4.4) ** 1.15 + .02, z, 0); k > .1 and sand(e, a[0], a[1], b[1], k, .045 * a[2]); e.fill(arc(b[0], b[1], .24 * b[2], .06 * b[2], 0, 6.283, 20), .98, lambda A, B: B, edge=2)
    X, Y, q = V.xy(.55, 6.3); put(e, lying_cat(), X, Y, h=.30 * q, lit=.62 + .4 * s)
@pic(push=(1.04, 1, 540, 850))
def _(e, u):
    e.t[:] = .7; coursed(e, -40, 1240, 118, 9, 1.); e.fill([(-9, 1240), (W + 9, 1240), (W + 9, Hh + 9), (-9, Hh + 9)], lambda A, B: .92 - .16 * np.clip((B - 1240) / 600, 0, 1), lambda X, Y: Y + 7 * np.sin(X / 120 + Y / 60), edge=5); k = max(0., 1 - max(0., u - 1.) / 2.6); k > 0 and sand(e, 372, 660, 1246, k, 9); e.fill([(372 - 78, 1268), (372 - 20, 1218), (372, 1210), (372 + 24, 1220), (372 + 84, 1268)], .98, lambda X, Y: Y + .5 * np.abs(X - 372), edge=4); put(e, foodbowl(0), 770, 1318, h=150, lit=1.05)
def under(e, y, chest_=True, open_=False):  # the street cut open: y = how far down we are, in pixels
    r = np.random.default_rng(3); g = 700 - y; e.t = (.62 - .30 * np.clip((yy - g) / 1700, 0, 1) + .05 * NF + .05 * NZ).astype(np.float32); e.v = (yy + 16 * np.sin(xx / 130 + (yy + y) / 90) + 6 * NZ).astype(np.float32)
    for j, (d, t_) in enumerate(((150, .50), (430, .40), (800, .34), (1200, .26))): e.fill([(-9, g + d)] + [(x, g + d + 22 * math.sin(x / 140 + j * 2) + 9 * math.sin(x / 47 + j)) for x in range(0, W + 40, 40)] + [(W + 9, Hh + 2600), (-9, Hh + 2600)], lambda A, B, t_=t_, d=d: t_ + .06 * np.sin((B + y) / 60) * (j % 2), lambda X, Y, j=j: Y + 14 * np.sin(X / (90 + 30 * j) + j) + 6 * np.sin(X / 31), edge=5)
    for i in range(46): x, d, m = r.uniform(-20, W + 20), r.uniform(60, 2100), r.uniform(22, 84); -90 < g + d < Hh + 90 and not (abs(x - 540) < 380 and 1180 < d < 1760) and put(e, chunk(i % 5), x, g + d, h=m, rot=r.uniform(0, 360), mid=True, lit=.86 - .0001 * d, sh=.2)
    for i in range(9):  # roots
        x = 60 + 120 * i + r.uniform(-30, 30); l = r.uniform(300, 760); P = [(x + 40 * math.sin(q * 5 + i) * q + 60 * (i % 3 - 1) * q, g + 4 + l * q) for q in np.linspace(0, 1, 14)]; [e.line(P[a:a + 2], max(2, int(12 * (1 - a / 14))), 235) for a in range(13)]; [e.line([P[a], (P[a][0] + s_ * 60, P[a][1] + 70), (P[a][0] + s_ * 84, P[a][1] + 150)], 3, 220) for a, s_ in ((5, 1), (8, -1), (10, 1))]
    if g > -60: e.fill([(-9, -400), (W + 9, -400), (W + 9, g), (-9, g)], .9, edge=0); g > 0 and (coursed(e, -40, g - 34, 104, 9, 1.), e.fill([(-9, g - 34), (W + 9, g - 34), (W + 9, g), (-9, g)], .95, lambda X, Y: Y, edge=6))
    c = g + 1500
    if c < Hh + 500: e.fill(curve([(170, c + 210), (150, c - 60), (300, c - 250), (560, c - 290), (800, c - 240), (930, c - 40), (910, c + 214), (540, c + 236)], 80), .05, soft=6); G = np.exp(-((xx - 540) / 330) ** 2 - ((yy - c) / 230) ** 2); put(e, coffer(open_), 540, c + 200, h=330, lit=.9, sh=.3); e.fill([(170, c + 196), (910, c + 200), (910, c + 236), (170, c + 236)], .22, lambda X, Y: Y, edge=4)
def lyingopen(e, u):
    V = lane(e, u, .6, seed=224); X, Y, s = V.xy(.1, 4.3); put(e, coffer(True), X, Y, h=1.05 * s, lit=1.05); r = np.random.default_rng(5); [e.fill(arc(X + r.normal() * 230, Y + 16 + 60 * r.uniform(), 19, 9, 0, 6.283, 14), .95, lambda A, B: A, edge=3) for _ in range(26)]
    for i, (x, z) in enumerate(((-1.7, 9.), (-.9, 11.5), (.9, 10.2), (1.7, 13.), (1.5, 8.2))): k = e_((since('open', .1) - .25 * i) / .8); k > 0 and stand(e, V, lambda X, Z: X * 0., person(i, .16 + .05 * i), x * (1.6 - .6 * k), z + 3 * (1 - k), 1.7, lit=.9)
@pic(push=(1, 1.03, 540, 900), words='light')
def _(e, u):
    y = 1500 * e_((u - .5) / 4.6)
    turn(e, 'picture', lambda e: under(e, y), lambda e: turn(e, 'lord', lambda e: lyingopen(e, u), lambda e: under(e, 1500 - 60 * on('grow', 4.)), 1., -.9), 1., -.6)
@pic(push=(1, 1.05, 540, 950))
def _(e, u):
    q = min(1., max(0., u - 1.) / 7.5); d = (u * .52) % 1; e.t[:] = .7; coursed(e, -40, 1190, 118, 9, .92); e.fill([(-9, 1190), (W + 9, 1190), (W + 9, Hh + 9), (-9, Hh + 9)], .84, lambda X, Y: Y + 6 * np.sin(X / 110 + Y / 60), edge=5); r = np.random.default_rng(7)
    for i in range(40): x = r.uniform(-10, W); [e.line([(x, 1198), (x + d * 9, 1198 - 26 - 12 * (i % 3)), (x + d * 20 + 5 * math.sin(f.t * 1.6 + i), 1198 - r.uniform(40, 80))], 3, 235) for d in (-1, 0, 1)]
    [palm(e, x, 1236 + 8 * i, (150, 190)[i] + (700, 620)[i] * q, f.t, .12, i) for i, x in enumerate((250, 830))]  # the years pass: two small palms by the wall grow tall
    x = -500 + 2100 * d; m = np.exp(-((xx - x - .45 * (yy - 700)) / 230) ** 4); e.t = np.clip(e.t * (.62 + .45 * m), 0, 1.04).astype(np.float32); e.w = np.maximum(e.w, .30 * m).astype(np.float32)
GR = ((2.3, 11.6), (-2.6, 11.2), (-.2, 10.4), (1.7, 7.6), (-1.9, 7.2), (-.1, 5.4))
@pic(push=(1, 1.06, 540, 800))
def _(e, u):
    V = View(0, 13., .3 * u, 0, 560, 1200); heaven(e, V, .82, f.t, .55, seed=226); g = lambda X, Z: 11.2 * step(17, 7.5, Z + .05 * X * X) + .10 * fbm(X, Z, 5.) + 180 * step(170, 520, Z) * ridges(X, Z, 230, 6, .5, 61); m = lambda X, Z: g(X, Z) + .24 * sum(np.clip(1 - ((X - a) / .55) ** 2 - ((Z - b) / 1.05) ** 2, 0, 1) ** .7 for a, b in GR); land(e, V, m, sun=SUN, far=2600, haze=1900, tone=(.12, .84))
    town(e, V, 34, (-40, 34), (42, 96), lit=1., seed=14, hgt=g, gap=lambda x, z: abs(x - 2.5) < 6.5 and z < 60); z = 44.; [quad(e, V, [(x, z, j * .55), (x + 1.3, z, j * .55), (x + 1.3, z, j * .55 + .5), (x, z, j * .55 + .5)], (.98, .80, .9)[(i + 2 * j) % 3], lambda X, Y: Y, 2) for j in range(8) for i, x in enumerate(np.arange(-1.4 + .5 * (j % 2), 6.2, 1.36))]
    for a, b in GR: X, Y, s = V.xy(a, b + 1.2, ground(g, a, b + 1.2)); put(e, art(130, 220, ('M4 220L10 70Q14 40 44 22Q84 4 112 40Q122 60 126 220Z', .80)), X, Y + 4, h=.50 * s, lit=1., sh=.4)
    r = np.random.default_rng(3)
    for i in range(90): x, z = r.uniform(-3.2, 3.2), r.uniform(4.2, 8.6); X, Y, s = V.xy(x, z, ground(g, x, z)); all(abs(x - a) > .7 or abs(z - b) > 1.2 for a, b in GR) and Y < Hh + 60 and [e.line([(X, Y), (X + d * .07 * s, Y - .16 * s), (X + d * .13 * s + 9 * math.sin(f.t * 1.5 + x), Y - r.uniform(.24, .42) * s)], max(2, int(.010 * s)), 230) for d in (-1, .2, 1)]
@pic(push=(1.05, 1, 520, 850))
def _(e, u):
    e.t[:] = .7; coursed(e, -40, 1190, 118, 9, 1.); e.fill([(-9, 1190), (W + 9, 1190), (W + 9, Hh + 9), (-9, Hh + 9)], .88, lambda X, Y: Y + 6 * np.sin(X / 110 + Y / 60), edge=5); r = np.random.default_rng(7)
    for i in range(46): x = r.uniform(-10, W); [e.line([(x, 1198), (x + d * 12, 1198 - 40 - 20 * (i % 3)), (x + d * 26 + 6 * math.sin(f.t * 1.6 + i), 1198 - r.uniform(60, 130))], 4, 235) for d in (-1, 0, 1)]
    P = [(560, 1236), (900, 1230), (950, 1330), (530, 1340)]; e.fill(P, .07, edge=6); e.fill([P[0], P[1], (900, 1262), (566, 1270)], .30, lambda X, Y: Y, edge=3); [put(e, chunk(i % 5), 960 + 24 * (i % 4) - 6 * (i // 4), 1330 - 24 * (i // 4), h=44, lit=.9) for i in range(12)]; put(e, oldspade(), 978, 1240, h=720, rot=-6, lit=1.05, sh=.5); [palm(e, x, y, h, f.t, .12, i) for i, (x, y, h) in enumerate(((130, 1262, 900), (420, 1246, 800)))]; lift(e, 76)
finish()
