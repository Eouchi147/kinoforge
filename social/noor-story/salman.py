from storyplaces import *
begin('salman', ['He crossed the world', 'for the truth'], ('Read it in Musnad Ahmad, 23737', 'اقرأها في مسند أحمد وصحيح البخاري'))
def crownup(e, x, y, r, seed=0, dk=.22, t=0.):  # the head of a palm tree seen from straight above: a star of leaves
    g = np.random.default_rng(seed)
    for i in range(15):
        a = i * 2.4 + g.uniform(-.15, .15) + .02 * math.sin(t + i); l = r * g.uniform(.8, 1.08); q = np.linspace(0, 1, 12); c = np.column_stack([x + l * q * math.cos(a), y + l * q * math.sin(a)]); n = np.array([-math.sin(a), math.cos(a)]); w = r * .16 * np.sin(math.pi * np.clip(q, .05, .98) ** .7); j = 1 + .35 * (np.arange(12) % 2); e.fill(np.vstack([c + n * (w * j)[:, None], (c - n * (w * j)[:, None])[::-1]]), dk + .10 * (i % 3), lambda X, Y, a=a: X * math.sin(a) - Y * math.cos(a) + .4 * (X * math.cos(a) + Y * math.sin(a)), edge=3); e.line(c, 2, 160)
@pic(push=(1.04, 1.14, 540, 700))
def _(e, u):
    s = 6 * math.sin(f.t * .9); soil(e, .80, 0, 40, 21); e.t = (e.t * (.80 + .25 * np.exp(-((xx - 540) ** 2 + (yy - 620) ** 2) / 4e5))).astype(np.float32); X, Y = 540 + s, 600
    for x, y, r, i in ((140, 330, 120, 1), (900, 230, 130, 2), (960, 820, 140, 3), (90, 860, 120, 4)): e.fill(arc(x + 40, y + 46, r * .9, r * .8, 0, 6.283, 24), .42, soft=20); crownup(e, x, y, r, i, .26, f.t)
    e.fill(arc(700, 660, 60, 46, 0, 6.283, 30), .3, edge=0, soft=8); e.fill(arc(690, 640, 56, 50, 0, 6.283, 34), .72, lambda A, B: np.hypot(A - 690, B - 640), edge=5); e.fill(arc(690, 640, 42, 37, 0, 6.283, 30), .24, edge=3); [e.fill(arc(690 + 24 * math.cos(i * 2.4) * ((i % 5) / 5), 640 + 21 * math.sin(i * 2.4) * ((i % 5) / 5), 8, 5, i, i + 6.283, 10), .5, edge=1) for i in range(16)]
    k = since('nearly', .2) / 1.8; k = min(1., k)
    q = np.linspace(0, 1, 40) ** 1.9; w = 17 + 290 * q; cy = Y + (2100 - Y) * q; cx = X + (540 - X) * q; e.fill(list(zip(cx + 60 - w * 1.1, cy - 10)) + list(zip((cx + 90 + w * 1.5)[::-1], cy[::-1])), .5, soft=26); e.fill(list(zip(cx - w, cy)) + list(zip((cx + w)[::-1], cy[::-1])), lambda A, B: np.clip(.80 - .55 * np.clip((A - 540) / (17 + 290 * ((B - Y) / 1500).clip(0, 1)) + .25, 0, 1) ** 1.5, .06, 1), lambda A, B: B + 24 * ((A - 540) / 170) ** 2 + 3 * np.sin(A / 9), edge=6)
    for i in range(1, 26): z = (i / 26) ** 1.9; yy_ = Y + (2100 - Y) * z; ww = 17 + 290 * z; [e.line([(540 + o * ww - .3 * ww, yy_ - .10 * ww), (540 + o * ww, yy_ + .16 * ww), (540 + o * ww + .3 * ww, yy_ - .10 * ww)], max(2, int(ww / 34)), 190) for o in ((-.66, 0, .66) if i % 2 else (-.33, .33))]
    for o in (0, 30): c = 1190 + o; w1 = 17 + 290 * (c - Y) / 1500; e.fill([(540 - w1 * 1.05 + 2.1 * w1 * j / 20, c + 26 * math.sin(math.pi * j / 20)) for j in range(21)] + [(540 + w1 * 1.05 - 2.1 * w1 * j / 20, c + 25 + 26 * math.sin(math.pi * j / 20)) for j in range(21)], .92, lambda A, B: A * 1.3 + B, edge=5)
    if k > 0 and k < 1: z = 1 - k; put(e, dagger(), 800 - 60 * k, 1080 - 520 * k ** .8, h=100 * (.10 + .9 * z ** 1.6), rot=-60 + 420 * k, mid=True, lit=1.05, sh=0)
    for (x, y, r, l) in ((130, 1000, 150, 1.), (950, 1060, 30, 1.)): put(e, palmleaf(), x + s, y + (0 if x < 500 else 60), h=330, rot=r, mid=True, lit=.55, sh=.4)
    put(e, palmleaf(), 90 + s, 100, h=310, rot=212, mid=True, lit=.42, sh=0); put(e, palmleaf(), 1010 + s, 90, h=310, rot=-36, mid=True, lit=.42, sh=0)
    for i in range(22): a = i * 2.4; [e.fill(arc(810 + 62 * math.cos(a) * (i / 22) ** .5 + s, 1235 + 74 * math.sin(a) * (i / 22) ** .5, 23, 15, 0, 6.283, 16), (.34, .46, .28)[i % 3], lambda A, B: A + B, edge=4)]
def woods(e, x, y, n):  # split logs piled up, n of them
    L = [(j, i) for j in range(4) for i in range(5 - j)]
    for j, i in L[:max(0, int(round(n)))]: X, Y = x + i * 92 + j * 46, y - 40 - j * 76; e.fill(arc(X, Y, 45, 41, 0, 6.283, 34), .60 - .08 * ((i + j) % 3), lambda A, B, X=X, Y=Y: np.hypot(A - X, B - Y) * 1.5, edge=6); e.line([(X, Y), (X + 22, Y - 24)], 3)
@pic(push=(1, 1.06, 540, 820))
def _(e, u):
    def A(e): P = chart(e, 50.6, 33.2, 78); a = P(51.67, 32.65); spot(e, *a); label('Persia', P(54.6, 34.6)[0], P(54.6, 34.6)[1], 60, side='c', ar='فارس'); label('Salman al-Farisi', a[0] - 30, a[1] + 90, 60, on('rich', .8, -.3), side='c', ar='سلمان الفارسي')
    def B2(e):
        u_ = since('work', -1.); room(e, .40, 1200, lamp=(400, 760, 560, 1.08), t=f.t, seed=131, bricks=True, floor=.42); e.fill([(220, 1210), (580, 1210), (560, 990), (240, 990)], .56, lambda X, Y: Y + 6 * np.sin(X / 40), edge=6); e.fill([(200, 990), (600, 990), (586, 946), (214, 946)], .74, lambda X, Y: Y, edge=5); fire(e, 400, 950, 190, f.t); c = u_ % 3.; n = 11 - 9 * min(1., c / 1.7) + 9 * max(0., (c - 2.2) / .8); woods(e, 690, 1230, min(11, n))
    turn(e, 'work', A, B2, 1.3, -1.1)
def links(e, P, w=46):  # an iron chain along a way
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(P, float), axis=0).T))]; P = np.array(P, float)
    for i, s in enumerate(np.arange(0, d[-1], w * 1.12)):
        x, y = np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1]); x2, y2 = np.interp(s + 8, d, P[:, 0]), np.interp(s + 8, d, P[:, 1]); a = math.atan2(y2 - y, x2 - x); b = .52 if i % 2 else .20; M = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); O = np.array(arc(0, 0, w * .82, w * b, 0, 6.283, 34)) @ M + (x, y); e.line(O + (7, 10), 14, 110); e.line(O, 17); I = O; n = np.gradient(I, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.maximum(1e-6, np.hypot(n[:, 0], n[:, 1]))[:, None] * 4.5; e.fill(np.vstack([I + n, (I - n)[::-1]]), .62, lambda X, Y: X + Y, edge=0)
def shackle(e, x, y, r, open_=0., rot=0.):  # an iron ring for a foot; open_: how wide it has opened
    for s, a0, a1 in ((-1, math.pi / 2, math.pi * 1.5), (1, -math.pi / 2, math.pi / 2)): th = rot + s * open_ * .5; q = np.linspace(a0, a1, 30); O = [(x + (r + 17) * math.cos(t), y + (r + 17) * .62 * math.sin(t)) for t in q] + [(x + (r - 17) * math.cos(t), y + (r - 17) * .62 * math.sin(t)) for t in q[::-1]]; p = np.array([x, y + r * .62]); M = np.array([[math.cos(th), math.sin(th)], [-math.sin(th), math.cos(th)]]); e.fill((np.array(O) - p) @ M + p, .40, lambda X, Y: X * .8 + Y, edge=6)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    def A(e):
        q = lambda X, Z: .7 * fbm(X, Z, 60) * step(12, 40, Z) + 26 * step(130, 340, Z) * ridges(X, Z, 170, 6, .5, 4); V = cam(q, up=1.9, hz=740, f=1250); s = min(1., u / 5.); heaven(e, V, .72 - .12 * s, f.t, .55, seed=132, sun=(690, 610 + 70 * s)); land(e, V, q, sun=(.25, .16, .95), far=3000, haze=1500, tone=(.08, .95)); w = lambda z: V.xy(1.4 * math.sin(z / 17.), z, ground(q, 1.4 * math.sin(z / 17.), z) + .01); z_ = np.geomspace(2.0, 90, 40); e.fill([(w(z)[0] - 1.3 * w(z)[2], w(z)[1]) for z in z_] + [(w(z)[0] + 1.3 * w(z)[2], w(z)[1]) for z in z_[::-1]], .95, lambda X, Y: Y, edge=0)
        for x, z, i in ((-9, 44, 1), (8, 36, 2), (-6.4, 23, 3), (5.6, 15, 4)): X, Y, k = V.xy(x, z, ground(q, x, z)); l = 1900 / z; e.fill([(X - .18 * k, Y), (X + .18 * k, Y), (X + (X - 690) * 1.1 * 5 / z + 1.7 * k, min(Y + l * 1.5, Y + 420)), (X + (X - 690) * 1.1 * 5 / z - 1.7 * k, min(Y + l * 1.5, Y + 420))], .16, soft=6); put(e, tree(i, 1.), X, Y + 4, h=5.6 * k, lit=.62, sh=0)
    def B2(e):
        o = on('free', 1., -.4); room(e, .26, 1000, lamp=(840, 620, 520, .95), t=f.t, seed=133, bricks=True, floor=.40); lampdish(e, 830, 640, 60, 1., f.t); e.fill([(740, 646), (940, 646), (940, 676), (740, 676)], .4, edge=5); links(e, curve([(-60, 1060), (120, 1130), (260, 1090), (420, 1160), (560, 1120), (660, 1170)], 120, False), 52); shackle(e, 790, 1170, 96, 1.5 * o)
    turn(e, 'chains', A, B2, 1.3, -1.8)
STOPS = [('Syria', 'الشام', 36.3, 33.5, (-20, 100)), ('Mosul', 'الموصل', 43.13, 36.34, (60, 74)), ('Nisibis', 'نصيبين', 41.21, 37.07, (-40, -104)), ('Amorium', 'عمورية', 31.28, 38.97, (90, -100))]
def lampat(e, x, y, k): lampdish(e, x - 14, y - 6, 34, k, f.t)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    P = chart(e, 41.6, 29.7, 48); pts = [P(51.67, 32.65)] + [P(a, b) for _, _, a, b, _ in STOPS]; T = [0.4, 1.9, 3.1, 4.2, 5.4]; spot(e, *pts[0])
    for i in range(4):
        a, b = pts[i], pts[i + 1]; q = e_((u - T[i]) / 1.0); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + (-70 if i != 1 else 90)); q > .01 and route(e, [a, ((a[0] + m[0]) / 2, (a[1] + m[1]) / 2 - 12), m, ((b[0] + m[0]) / 2, (b[1] + m[1]) / 2 - 12), b], q, 9)
        n = min(1., max(0., (u - T[i] - .7) / .5)); g = n * (1 - min(1., max(0., (u - T[i + 1] - .15) / .4))) if i < 3 else n
        if n > 0: spot(e, *b); g > .02 and lampat(e, b[0], b[1], g); nm, ar, _, _, (dx, dy) = STOPS[i]; label(nm, b[0] + dx, b[1] + dy, 48, n, side='c', ar=ar)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    room(e, .30, 1040, lamp=(250, 820, 520, 1.1), t=f.t, seed=134, bricks=False, floor=.40); e.fill([(-9, 1040), (W + 9, 1040), (W + 9, 1310), (-9, 1310)], .46, lambda X, Y: Y + 4 * np.sin(X / 90) + 3 * np.sin(X / 23), edge=6); e.fill([(-9, 1310), (W + 9, 1310), (W + 9, 1352), (-9, 1352)], .22, edge=5); e.fill([(120, 1284), (214, 1122), (886, 1122), (980, 1284)], .84, lambda X, Y: Y + 3 * np.sin(X / 90), edge=5); e.fill([(120, 1284), (980, 1284), (980, 1306), (120, 1306)], .40, lambda X, Y: Y, edge=4); lampdish(e, 170, 1010 + 56, 66, 1., f.t)
    a, b, c = on('palm', .7, -.2), on('stone', .7, -.2), on('eat', .7, -.2); a > .01 and put(e, palmleaf(), 500, 1150 - 90 * (1 - a), h=170, rot=-5, mid=True, lit=1.05); b > .01 and put(e, blackstone(), 640, 1262 - 110 * (1 - b), h=128, lit=1.); c > .01 and put(e, dates_(), 860, 1262 - 110 * (1 - c), h=130, lit=1.05)
KN = [(31.28, 38.97), (33.6, 38.3), (36.2, 37.0), (36.9, 34.6), (36.2, 32.2), (36.1, 30.0), (37.0, 28.2), (38.0, 26.65)]
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    def A(e):
        q = lambda X, Z: 2.0 * fbm(X, Z, 50) * step(14, 50, Z) + 44 * step(140, 340, Z) * ridges(X, Z, 170, 6, .5, 5); V = cam(q, x=0., up=3.3, hz=640, f=1250); heaven(e, V, .92, f.t, .45, seed=135); land(e, V, q, sun=(-.6, .42, -.2), far=3000, haze=1900, tone=(.14, 1.)); stones(e, V, q, 40, 6); d = .55 * u
        for i in range(6): x, z = -9.5 + 4.1 * i + d, 17 + .5 * (i % 2); X, Y, s = V.xy(x, z, ground(q, x, z) + .05 * abs(math.sin(f.t * 2.4 + i))); put(e, dromedary(i), X, Y, h=2.6 * s, flip=True, lit=.95)
        for i, (p, x, z, m) in enumerate(((cow(), -1.9, 8.6, 1.35), (ewe(), .15, 7.6, .78), (ewe(), .95, 8.6, .78), (cow(), 2.4, 9.4, 1.35), (ewe(), 1.5, 7.2, .78))): X, Y, s = V.xy(x + .25 * u - .6, z, ground(q, x, z)); put(e, p, X, Y, h=m * s, flip=True, lit=1.)
    def B2(e):
        P = chart(e, 36.6, 31.9, 62); C = np.array(curve([P(*q) for q in KN], 160, False)); k = min(1., since('slave', -.9) / 1.6); n = max(6, int(160 * k)); cord(e, [tuple(c) for c in C[:n]], 19); [spot(e, *P(*q)) for q in (KN[0],)]; w = on('ten', 2.6, -.4)
        for i in range(11): j = 10 + 13 * i; g = np.clip(w * 11 - i, 0, 1); (j < n and g > .05) and (e.fill(arc(C[j][0], C[j][1], 21 * g, 17 * g, 0, 6.283, 26), .84, lambda X, Y: X * .8 + Y, edge=5), [e.line([(C[j][0] - 15 * g, C[j][1] + o - 5), (C[j][0] + 15 * g, C[j][1] + o + 6)], 3) for o in (-6, 5)])
        label('Arabia', *P(40.6, 27.6), 60, side='c', ar='جزيرة العرب')
    turn(e, 'sold', A, B2, 1.4, -.7)
@pic(push=(1, 1.09, 540, 760))
def _(e, u):
    r = lambda X, Z: 1. - step(-34, -22, X) * (1 - step(24, 36, X)) * step(26, 34, Z) * (1 - step(150, 172, Z)); h = lambda X, Z: 9 * r(X, Z) * (.75 + .5 * ridges(X, Z, 30, 5, .55, 6)) + 60 * step(260, 500, Z) * ridges(X, Z, 190, 6, .5, 7); up = 46 - 8 * e_(u / 5.); V = View(0, up, 0, 0, 470, 1150); heaven(e, V, .95, f.t, .4, seed=136); land(e, V, h, sun=(-.6, .5, -.2), far=3500, haze=1500, tone=(.1, 1.), look=lambda X, Z, l, d: (.60 + .40 * step(.1, .95, l)) * (1 - r(X, Z)) + r(X, Z) * (.03 + .32 * step(.2, 1., l) + .5 * step(200, 330, Z)))
    g = np.random.default_rng(4); L = [(g.uniform(-24, 26), 56 + 92 * g.uniform() ** .8, i) for i in range(170)]; H_ = [(g.uniform(-13, 13), g.uniform(74, 108), 100 + i) for i in range(26)]
    for x, z, i in sorted(L + H_, key=lambda q: -q[1]):
        X, Y, s = V.xy(x, z, ground(h, x, z))
        if i >= 100 and i < 126 and (x, z, i) in H_: cube(e, V, x, z, 4.4, 3.6, 2.8, ground(h, x, z), 1., i, doors=False)
        elif not (abs(x) < 15 and 72 < z < 111): palm(e, X, Y, 7.4 * s, f.t, .10 + .06 * (i % 3), i % 9)
@pic(push=(1, 1.05, 540, 860))
def _(e, u):
    q = lambda X, Z: .5 * fbm(X, Z, 26) * step(8, 26, Z) + 40 * step(140, 340, Z) * ridges(X, Z, 170, 6, .5, 3); V = cam(q, up=1.8, hz=720, f=1250); heaven(e, V, .92, f.t, .4, seed=137); land(e, V, q, sun=(-.6, .45, -.2), far=3000, haze=2000, tone=(.14, 1.)); [palm(e, *V.xy(x, z, ground(q, x, z))[:2], 8 * V.xy(0, z)[2], f.t, .12, i) for i, (x, z) in enumerate(((-15, 44), (9.5, 38), (-8.6, 30), (13, 27), (-5.4, 21)))]
    trunk(e, 700, 86, 1240, 1.); s = 46 * math.sin(2.1 * u) * math.exp(-.16 * u); R_ = [(570 + s * max(0, y / 1100) ** 1.6, y) for y in range(-20, 1010, 30)]; cord(e, R_, 20); x, y = R_[-1]; [e.line([(x + 2 * o, y - 6), (x + 7 * o + s * .1, y + 42 + 5 * (o % 2))], 4) for o in (-2, -1, 0, 1, 2)]
    put(e, bigbasket(), 330, 1262, h=250, rot=-72, lit=1.); r = np.random.default_rng(5); [e.fill(arc(430 + 280 * r.uniform() ** .8 - 40, 1236 + 90 * r.uniform(), 19, 12, 0, 6.283, 16), (.3, .42, .24)[i % 3], lambda A, B: A + B, edge=3) for i in range(30)]; put(e, dagger(), 850, 1290, h=62, rot=-12, mid=True, lit=1.05)
def garden_(g): V = View(0, 2.2, 0, 0, 560, 1250); heaven(g, V, .92, f.t, .4, seed=14); flat(g, V, tone=(.2, .95)); [palm(g, x, y, h, f.t, .08, i) for i, (x, y, h) in enumerate(((190, 640, 250), (330, 676, 320), (268, 610, 150)))]  # palm gardens behind the window
def bowlof(e, x, y, n, h=190, lit=1.05):  # a bowl of dates, n of them left
    put(e, foodbowl(0), x, y, h=h, lit=lit)
    for i in range(int(round(n))): j, k = i % 6, i // 6; e.fill(arc(x + (j - 2.5) * h * .26 + (k % 2) * h * .12, y - h * .80 - k * h * .13 + abs(j - 2.5) * h * .015, h * .135, h * .085, 0, 6.283, 18), (.30, .42, .24)[i % 3], lambda A, B: A + B, edge=4)
def matted(e, y=1080): e.fill([(110, y), (970, y), (1060, 1330), (20, 1330)], .74, lambda X, Y: (X - 540) * (1 - .25 * (1330 - Y) / 250) * 1. + 9 * np.sign(np.sin(Y / 9.)), edge=6); [e.fill([(110 - .36 * (a - y), a), (970 + .36 * (a - y), a), (970 + .36 * (b - y), b), (110 - .36 * (b - y), b)], .30, edge=0) for a, b in ((y + 24, y + 38), (1290, 1310))]
@pic(push=(1, 1.05, 540, 880))
def _(e, u):
    def A(e): room(e, .40, 1040, lamp=(260, 780, 520, 1.1), t=f.t, seed=138, bricks=True, floor=.44); matted(e); k = on('gave', 2.2, -.2); lampdish(e, 210, 1160, 84, 1., f.t); bowlof(e, 620 + 760 * k * k, 1262, 15)
    def B2(e): room(e, .60, 1040, win=(250, 520, 130, 180), day=.98, t=f.t, seed=138, bricks=True, floor=.5, view=garden_); matted(e); bowlof(e, 620, 1262, 15 * (1 - .7 * on('ate', 2.0, -.6)))
    turn(e, 'Another', A, B2, 1.3, -.5)
@pic(push=(1, 1.08, 540, 800))
def _(e, u):
    soil(e, .84, 0, 40, 22); d = np.exp(-(((xx - 420) + .5 * (yy - 700)) / 420) ** 2); e.t = (e.t * (1 - .38 * d * (.8 + .2 * np.sin(xx / 60 + yy / 90)))).astype(np.float32)
    for x, y, t0, r in ((590, 760, .7, 74), (430, 960, 2.0, 60), (700, 1010, 2.9, 66)):
        k = min(1., max(0., (u - t0) / .5)); q = (u - t0 + .35) / .35
        if 0 < q < 1: yb = y - 900 * (1 - q); e.fill([(x, yb - 44)] + arc(x, yb, 19, 23, -.4, 3.54, 20), .95, lambda A, B: A, edge=5)
        if k > 0: e.fill([(x + r * k * (1 + .10 * math.sin(7 * a + x)) * math.cos(a), y + r * k * .86 * (1 + .10 * math.sin(7 * a + x)) * math.sin(a)) for a in np.linspace(0, 6.283, 50)], .24, lambda A, B: np.hypot(A - x, B - y), edge=4); [e.fill(arc(x + r * 1.5 * k * math.cos(i * .9 + x), y + r * 1.3 * k * math.sin(i * .9 + x), 8, 7, 0, 6.283, 12), .26, edge=2) for i in range(7)]
@pic(push=(1.05, 1, 540, 800))
def _(e, u):
    q = lambda X, Z: X * 0 + 30 * step(170, 380, Z) * ridges(X, Z, 170, 6, .5, 8); V = View(0, 9.5, 0, 0, 430, 1250); heaven(e, V, .95, f.t, .4, seed=139); land(e, V, q, sun=(-.6, .5, -.2), far=3000, haze=1700, tone=(.1, 1.), look=lambda X, Z, l, d: (.40 + .10 * np.sin(Z * 2.1) * np.exp(-Z / 60)) * (1 - step(80, 100, Z)) + step(80, 100, Z) * (.3 + .7 * step(.1, .9, l))); w = since('planted', -.6) / 3.2; w = min(1.2, w)
    for j in range(24, -1, -1):
        for i in range(12):
            x, z = (i - 5.5) * 2.5, 9.0 + 2.5 * j; X, Y, s = V.xy(x, z); k = np.clip((w * 1.0 - (j * 12 + i) / 330) * 9, 0, 1); 
            if not -120 < X < W + 120: continue
            e.fill(arc(X, Y, .42 * s, .42 * s * 9.5 / z, 0, 6.283, 20), .06, edge=3); s > 25 and e.line(arc(X, Y + .03 * s, .50 * s, .50 * s * 9.5 / z, .2, 2.94, 16), 3, 150)
            if k > .02:
                h = 2.3 * s * k * (.9 + .2 * ((i * 7 + j * 3) % 5) / 5)
                for a, l in ((-1.35, .72), (-1.0, .9), (-.45, 1.), (.0, 1.06), (.45, 1.), (1.0, .9), (1.35, .72)):
                    sw = .03 * math.sin(f.t * 1.3 + i + j); t = np.linspace(0, 1, 9); P = np.column_stack([X + h * l * np.sin(a + sw) * t * .8, Y - h * l * math.cos(a * .72) * t + h * .34 * abs(a) * t ** 2.2]); n = h * .062 * np.sin(math.pi * t ** .7) * (1 + .4 * (np.arange(9) % 2)); e.fill(np.vstack([P + np.column_stack([n * .5, n]), (P - np.column_stack([n * .5, n]))[::-1]]), .16 + .12 * abs(a), edge=2 if s > 40 else 0)
@pic(push=(1.12, 1, 540, 760))
def _(e, u):
    P = chart(e, 41.7, 29.8, 48); C = [P(51.67, 32.65), P(47, 33.6), P(41.5, 33.6), P(36.3, 33.5), P(39.2, 35.4), P(43.13, 36.34), P(42.4, 37.0), P(41.21, 37.07), P(36.5, 38.6), P(31.28, 38.97), P(33.6, 38.0), P(36.0, 36.6), P(36.6, 33.2), P(36.2, 30.4), P(37.6, 27.4), P(39.61, 24.47)]; route(e, C, e_((u - .2) / 4.6), 10); [spot(e, *q) for q in (C[0], C[3], C[5], C[7], C[9], C[-1])]; label('Persia', C[0][0] - 60, C[0][1] + 84, 54, side='c', ar='فارس'); label('Madinah', C[-1][0] + 34, C[-1][1] + 14, 58, on('took', .9), ar='المدينة')
finish()
