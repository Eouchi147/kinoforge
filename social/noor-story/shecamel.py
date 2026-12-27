from storyplaces import *
begin('shecamel', ['One day for her,', 'one day for you'], ("Read it in the Qur'an, 26:141 to 158", 'اقرأها في سورة الشعراء وصحيح مسلم'), verse={2: dict(part='aaqib-026155', a=0.00, b=10.76, t=[0.0, 2.61, 4.45], ar='0-2 3-4 5-8', en=['He said, “This is a she-camel. For her is a', '[time of] drink, and for you is a [time of] drink,', '[each] on a known day.”'], ref="Qur'an 26:155")})
F0 = lambda X, Z: X * 0 + .012 * fbm(X, Z, 1.4)
def cliff(e, y0, top, day=1., lamps=None, seed=9, dx=0.):  # a red wall of rock with houses cut into it; lamps: how many of its windows still have light, 0 to 1
    r = np.random.default_rng(seed); x = np.linspace(-20, W + 20, 60); t = top + 70 * np.sin(x / 210 + seed) + 34 * np.sin(x / 67 + 1) + r.uniform(-9, 9, 60); g = lambda X, Y: np.clip((.66 + .20 * np.sin(X / 60 + 2 * np.sin(Y / 160) + seed) - .20 * np.clip((Y - top) / (y0 - top), 0, 1) + .10 * np.sin(Y / 23 + X / 300)) * day, .04, 1)
    e.fill(list(zip(x, t)) + [(W + 20, y0), (-20, y0)], g, lambda X, Y: X * .82 + 12 * np.sin(Y / 46) + Y * .12, edge=6); n = 0; L = []
    for j, (yy_, h, m) in enumerate(((y0 - 6, 104, 5), (y0 - 160, 64, 7))):
        for i in range(m):
            cx = (i + .5 + .25 * (j % 2)) * W / m + r.uniform(-22, 22); w = h * .30
            if yy_ - h < np.interp(cx, x, t) + 24: continue
            e.fill([(cx - w * 1.6, yy_), (cx - w * 1.6, yy_ - h * 1.24), (cx + w * 1.6, yy_ - h * 1.24), (cx + w * 1.6, yy_)], .86 * day, lambda X, Y: Y, edge=4); e.fill([(cx - w * 1.9, yy_ - h * 1.24), (cx - w * 1.9, yy_ - h * 1.36), (cx + w * 1.9, yy_ - h * 1.36), (cx + w * 1.9, yy_ - h * 1.24)], .7 * day, edge=4); L.append((cx, yy_, w, h))
    for i, (cx, y, w, h) in enumerate(L):
        on_ = 0. if lamps is None else float(np.clip(lamps * len(L) - ((i * 7) % len(L)), 0, 1)); e.fill([(cx - w, y), (cx - w, y - h), (cx + w, y - h), (cx + w, y)], .06 + .92 * on_, lambda X, Y: Y, edge=4)
        if on_: e.w = np.maximum(e.w, .9 * on_ * np.exp(-((xx - cx) / (w * 1.5)) ** 2 - ((yy - y + h / 2) / (h * .8)) ** 2)).astype(np.float32)
def oasis(e, V, day=1., lamps=None, green=1., top=610, stars=0., palms=((-6.6, 20, 5.0, 1), (-9.6, 25, 5.6, 2), (7.0, 22, 5.2, 3), (10.2, 26, 5.6, 4))):
    heaven(e, V, day, f.t, .35, seed=141, stars=stars); cliff(e, V.hz + 40, top, .25 + .75 * day, lamps); s = E(1.); flat(s, V, tone=(.10 + .1 * day, .25 + .75 * day)); m = yy > V.hz + 34; [getattr(e, a).__setitem__(m, getattr(s, a)[m]) for a in ('t', 'v', 'o')]; e.w[m] *= .3; blank(e)
    if green > .02: [palm(e, *V.xy(x, z)[:2], h * V.xy(0, z)[2] * green, f.t, .08 + .06 * day, i) for x, z, h, i in palms]; [put(e, bush(i, 1.), *V.xy(x, z)[:2], h=1.5 * V.xy(0, z)[2] * green, lit=.35 + .6 * day) for i, (x, z) in enumerate(((-7.6, 18), (-4.9, 17.5), (5, 17.6), (7.6, 18.6), (-3.4, 22), (3.6, 23)))]
def drawwell(e, x, y, s, lit=1., wet=.6): e.fill(arc(x + .3 * s, y + .4 * s, 1.7 * s, .42 * s, 0, 6.283, 40), .2 * lit, soft=8); q = np.linspace(0, math.pi, 30); O = [(x + 1.2 * s * math.cos(a), y + .36 * s * math.sin(a)) for a in q]; e.fill(O + [(a, b + .5 * s) for a, b in O[::-1]], .74 * lit, lambda X, Y: Y + 6 * np.sign(np.sin(X / (.15 * s))), edge=5); e.fill(arc(x, y, 1.2 * s, .36 * s, 0, 6.283, 40), .92 * lit, lambda X, Y: X * .3 + Y, edge=5); e.fill(arc(x, y, .96 * s, .27 * s, 0, 6.283, 40), .06, edge=5); e.fill(arc(x, y + .07 * s, .80 * s, .17 * s, 0, 6.283, 40), lambda X, Y: np.clip(.25 + wet * np.sin(Y / 4 + 2 * np.sin(X / 30 + f.t * 1.5)), 0, 1) * lit, edge=0)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 2.0, 0, 0, 640, 1250); heaven(e, V, .98, f.t, .3, seed=142); h = lambda X, Z: .05 * fbm(X, Z, 3.) + 70 * step(120, 330, Z) * ridges(X, Z, 170, 6, .5, 9); land(e, V, h, sun=(-.6, .6, -.2), far=3000, haze=2000, tone=(.16, 1.)); stones(e, V, h, 26, 5); [stand(e, V, h, tent(), x, z, 3., lit=1.) for x, z in ((-11, 38), (-5, 44), (2, 40), (8.4, 36), (14, 46))]; d = on('dough', 1.2, -.6)
    for i, (x, z) in enumerate(((-4.6, 17), (3.2, 18.5), (7.4, 16.6))): X, Y, s = V.xy(x + 1.4 * (1 - d) * (1 if x > 0 else -1), z, 0); put(e, dromedary(i), X, Y, h=2.4 * s, lit=.95, flip=x < 0); d > .3 and put(e, foodbowl(0, .8), X + (1.35 if x < 0 else -1.35) * s, Y + 8, h=.36 * s * d, lit=1.)
    for i, (x, z) in enumerate(((-1.9, 7.2), (.5, 6.6), (-1.15, 5.4), (1.15, 5.0))):
        X, Y, s = V.xy(x, z); k = min(1., max(0., (u - .25 * i) / 3.2)); f_ = 1 - .92 * k; L_ = (1.2 * min(1., u / 1.2)) * (1 - min(1., max(0., (u - 4.2 - .3 * i) / 3.4))); g = L_ > .05
        if g: q = np.linspace(0, 6.283, 50); e.fill([(X + 1.25 * s * .5 + .62 * s * L_ * math.cos(a) * (1 + .12 * math.sin(3 * a + i)) + .45 * s * L_, Y + .02 * s + .13 * s * L_ * math.sin(a) * (1 + .2 * math.sin(4 * a + i))) for a in q], lambda A, B: np.clip(.62 + .38 * np.sin(B / 4 + 2.2 * np.sin(A / 26 + f.t * 5)), .1, 1.03), lambda A, B: B + 4 * np.sin(A / 22 - f.t * 6), edge=4)
        put(e, skin_(round(max(.0, f_), 2)), X, Y, h=.56 * s, lit=1.)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    V = View(0, 2.0, 0, 0, 850, 1250); g = min(1., u / 2.6)
    if g < 1:
        soil(e, .84, 0, 40, 23); r = 520 * e_(u / 1.6); m = np.clip((r - np.hypot(xx - 540, (yy - 800) * 1.1) + 26 * NF) / 30, 0, 1); e.t = (e.t * (1 - .45 * m)).astype(np.float32); q = np.random.default_rng(3)
        for i in range(60): a, d = i * 2.4, (i / 60) ** .5 * 400; k = e_((u - .5 - d / 420) / .7); x, y = 540 + d * math.cos(a), 800 + d * math.sin(a) * .9; k > .02 and [e.fill(curve([(x, y), (x + s * 16 * k, y - 30 * k), (x + s * 34 * k, y - 62 * k), (x + s * 10 * k, y - 34 * k)], 16), .2 + .1 * (i % 3), edge=2) for s in (-1, 1)]
        G = E(1.); oasis(G, V, .95, None, e_((u - 1.2) / 1.6)); k = e_((u - 1.3) / 1.2); e.t = e.t * (1 - k) + G.t * k; e.v = np.where(k > .5, G.v, e.v); e.o = (e.o * (1 - k) + G.o * k).astype(np.uint8); e.w = e.w * (1 - k) + G.w * k
    else: oasis(e, V, .95)
    label('Thamud', 540, 320, 70, on('gardens', .8, -.2), side='c', ar='ثمود')
@pic(push=(1, 1.05, 540, 900))
def _(e, u): V = View(0, 2.0, 0, 0, 850, 1250); oasis(e, V, .95); drawwell(e, 330, 1180, 118); k = e_(u / 4.2); b = 7 * abs(math.sin(u * 3.2)) * (1 - step(3.6, 4.2, u)); put(e, dromedary(1), 1330 - 620 * k, 1262 - b, h=620, lit=1.)
def jars(e, k, L): [put(e, prop('jar'), x + (1 - k) * (260 if x > 540 else -260), y, h=h, lit=.95) for x, y, h in L]
@pic(push=(1, 1.04, 540, 900))
def _(e, u):
    V = View(0, 2.0, 0, 0, 850, 1250); a = since('next', -.7) / 1.7; a = min(1., max(0., a)); n = math.sin(math.pi * a) ** 1.5; oasis(e, V, .95 - .80 * n, .9 if n > .3 else None, 1., stars=.9 * max(0., n - .5) * 2); L = .95 - .55 * n; k = e_(a * 1.5); j = e_(a * 1.5 - .5); k < 1 and put(e, dromedary(1), 720 + 760 * k, 1262, h=600, lit=L); jars(e, j, [(80, 1200, 190), (200, 1296, 230), (890, 1296, 230), (1000, 1210, 190), (760, 1190, 170)]) if j > .01 else None; drawwell(e, 470, 1190, 132, L)
def jartop(e, x, y, r, lit=1.): e.fill(arc(x + r * .3, y + r * .34, r, r, 0, 6.283, 30), .14, soft=6); e.fill(arc(x, y, r, r, 0, 6.283, 40), lambda A, B: np.clip((.66 - .26 * (A - x) / r) * lit, .05, 1), lambda A, B: np.hypot(A - x, B - y) * 1.1, edge=5); e.fill(arc(x, y, r * .54, r * .54, 0, 6.283, 34), .82 * lit, edge=4); e.fill(arc(x, y, r * .42, r * .42, 0, 6.283, 34), .07, edge=3)
def eye(e, x=540, y=760, r=250, lit=1., rings=(), sky=0., cl=3):  # straight down into a well; rings: how far each circle has run
    soil(e, .80 * lit, 0, 34, 24); e.fill(arc(x + 30, y + 34, r * 1.5, r * 1.5, 0, 6.283, 70), .16, soft=22)
    for i in range(16): a0, a1 = i / 16 * 6.283 + .02, (i + 1) / 16 * 6.283 - .02; q = np.linspace(a0, a1, 9); e.fill([(x + r * 1.42 * math.cos(a), y + r * 1.42 * math.sin(a)) for a in q] + [(x + r * 1.02 * math.cos(a), y + r * 1.02 * math.sin(a)) for a in q[::-1]], (.74 + .14 * ((i * 5) % 3 - 1)) * lit, lambda A, B, a=(a0 + a1) / 2: A * math.sin(a) - B * math.cos(a), edge=5)
    e.fill(arc(x, y, r, r, 0, 6.283, 80), .05, edge=5); s = E(1.); heaven(s, None, max(.15, lit), f.t, .5, seed=cl); d = np.hypot(xx - x, yy - y); m = d < r * .88; e.t[m] = np.clip((s.t * .92 if sky else .20 + .16 * np.sin(yy / 9 + 2 * np.sin(xx / 60 + f.t))) + .0, .03, 1.03)[m]; e.v[m] = (s.v if sky else yy + 4 * np.sin(xx / 50 + f.t))[m]; e.o[m] = 0; e.w[m] = 0
    for g in rings: 0 < g < 1 and [e.line(arc(x + 20, y + 10, r * .86 * g * o, r * .86 * g * o, 0, 6.283, 70), max(2, int(9 * (1 - g))), int(220 * (1 - g * .8))) for o in (1., .82) if r * .86 * g * o + 24 < r * .88]
@pic(push=(1, 1.06, 540, 760))
def _(e, u):
    k = 1 - on('killed', 1.6, -.4) * .55; eye(e, r=170, lit=k); n = e_(u / 6.2)
    for j, (N, R0, R1, r) in enumerate(((11, 760, 330, 78), (16, 1040, 482, 82), (22, 1400, 640, 84))):
        for i in range(N): a = i / N * 6.283 + .15 * j + (1 - n) * .5; R_ = R1 + (R0 - R1) * (1 - e_(n * 1.25 - .02 * ((i * 5) % 9))); x, y = 540 + R_ * math.cos(a), 760 + R_ * math.sin(a) * .98; -120 < x < W + 120 and -120 < y < 1262 and jartop(e, x, y, r, k)
@pic(push=(1, 1.07, 540, 800))
def _(e, u):
    def A(e):
        eye(e, r=300, lit=.62, rings=((u / 2.6) % 1.,)); s = 8 * math.sin(f.t * .8); P = curve([(410 + s, 700), (470 + s, 640), (560 + s, 690), (610 + s, 780), (560 + s, 860), (470 + s, 850)], 60, False); n = np.gradient(P, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.maximum(1e-6, np.hypot(n[:, 0], n[:, 1]))[:, None] * 13; e.fill(np.vstack([P + n, (P - n)[::-1]]), .62, lambda A, B: A + B, edge=5); e.fill(curve([(596, 770), (560, 838), (580, 850), (640, 850), (660, 838), (624, 770)], 40), .50, lambda A, B: B, edge=5); e.fill(arc(610, 856, 11, 11, 0, 6.283, 16), .3, edge=4)
    def B2(e):
        V = View(0, 2.0, 0, 0, 850, 1250); c = since('cry'); L = 1. if c < 0 else max(0., 1 - (c - .5) / 2.6); oasis(e, V, .22 - .10 * (1 - L), L, 1., stars=.7); drawwell(e, 540, 1200, 118, .42, .3)
        if 0 < c < .9: j = int(9 * math.sin(f.t * 47) * (1 - c / .9)); e.t = np.roll(e.t, j, 1); e.o = np.roll(e.o, j, 1)
    turn(e, 'Three', A, B2, 1.4, -1.)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 2.0, 0, 0, 560, 1250); heaven(e, V, .95, f.t, .4, seed=143); h = lambda X, Z: .05 * fbm(X, Z, 3.) + 70 * step(120, 330, Z) * ridges(X, Z, 170, 6, .5, 9); land(e, V, h, sun=(-.6, .6, -.2), far=3000, haze=2000, tone=(.16, 1.)); [stand(e, V, h, tent(), x, z, 3., lit=1.) for x, z in ((-13, 38), (-7, 44), (8.4, 36), (14, 46))]; welldown(e, 540, 1010, 250, .42, 1., .5, f.t)
    c = since('other', -.3); y = 640 + 60 * math.sin(u * .7) if c < 0 else 640 + 470 * math.sin(math.pi * min(1., c / 3.4) * .5 if c < 3.4 else 0) if c < 1.7 else 640 + 470 * max(0., math.cos(math.pi * min(1., (c - 1.7) / 1.7) * .5)) ; full = c > 1.7
    b = y + (300 if full else 250); cord(e, [(540, q) for q in np.arange(-20, y + 30, 24)], 13)
    sunk(e, 1088, lambda: put(e, skinup(), 540, b, h=300 if full else 250, lit=1. if full else .8, sh=0))
    full and y < 760 and [e.fill(arc(530 + 26 * i, b + 20 + (f.t * 420 + 90 * i) % 160, 5, 11, 0, 6.283, 12), 1., edge=2) for i in range(-1, 2)]
    [put(e, skin_(1. if full else 0.), x, 1300, h=130, lit=1., flip=x < 540) for x in (130, 950)]
@pic(push=(1.1, 1, 540, 760))
def _(e, u): eye(e, r=330, lit=1., sky=1., cl=144, rings=[min(.999, max(0., (u - d) / 4.2)) for d in (0., .7, 1.5)])
finish()
