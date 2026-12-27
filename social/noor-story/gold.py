from storyplaces import *
begin('gold', ['The man whose keys', 'were too heavy'], ("Read it in the Qur'an, 28:76 to 82", 'اقرأها في سورة القصص'), verse={4: dict(part='aaqib-028081', a=0.00, b=20.50, t=[0.0, 2.97, 11.94, 13.86], ar='0-3 4-9 10-12 13-16', en=['And We caused the earth to swallow him and his', 'home. And there was for him no company to aid', 'him other than Allah, nor was he of those who', '[could] defend themselves.'], ref="Qur'an 28:81")})
G = lambda X, Z: X * 0.
def town_(e, day=1., gap=0., open_=0., z=0., crack=0., sink=0., up=2.2, lit=1.):
    V = View(0, up, z, 0, 720, 1350); heaven(e, V, day, f.t, .4, seed=18); flat(e, V, tone=(.05 + .2 * day, .3 + .7 * day)); street(e, V, 7.2, 7, (.35 + .65 * day) * lit, 41, open_=open_)
    if crack > .01:
        r = np.random.default_rng(7); n = 26; Z = V.z + .8 * (75.) ** np.linspace(0, 1, n); o = r.uniform(-.35, .35, n); m = int(2 + (n - 2) * min(1, crack * 1.6)); w = .05 + 1.5 * max(0., crack - .35) / .65; P = [(o[i] * (1 + w) - w * (.55 + .45 * abs(math.sin(i * 1.7))), Z[i], .01) for i in range(m)] + [(o[i] * (1 + w) + w * (.55 + .45 * abs(math.cos(i * 1.3))), Z[i], .01) for i in range(m - 1, -1, -1)]; quad(e, V, P, .02, lambda X, Y: X, 5); quad(e, V, [(x - .10 * w, zz, .012) for x, zz, _ in P[:m]] + [(x, zz, .012) for x, zz, _ in P[:m][::-1]], .5, lambda X, Y: X, 2)
    return V
def keydown(e, x, y, k):  # one key left lying in the empty street
    M = lambda L: [(x + k * (a * .86 + b * .5), y + k * .46 * (-a * .5 + b * .86)) for a, b in L]; [e.fill([(p + 7, q + 13) for p, q in M(P)], .2, edge=0, soft=8) for P in (arc(-150, 0, 78, 78, 0, 6.283, 40), [(-80, -17), (190, -17), (190, 17), (-80, 17)])]
    e.fill(M([(-80, -16), (200, -16), (200, 74), (166, 74), (166, 34), (140, 34), (140, 60), (108, 60), (108, 16), (-80, 16)]), .72, lambda X, Y: X, edge=4); e.fill(M(arc(-150, 0, 78, 78, 0, 6.283, 40)), .74, lambda X, Y: np.hypot(X - x + 130, Y - y), edge=4); e.fill(M(arc(-150, 0, 40, 40, 0, 6.283, 30)), .62, edge=4); q = np.s_[int(y - 110):int(y + 110), int(x - 260):int(x + 260)]; e.w[q] = np.maximum(e.w[q], .0)
def palace(e, V, down=0.):  # his house at the end of the street; it goes down behind the edge of the crack
    for x, h, i in ((-4.4, 7, 2), (4.4, 7, 5), (0, 11, 3)): sunk(e, V.xy(0, 30)[1], lambda: stand(e, V, G, house(i), x, 30, h, up=-down * 13, lit=.95, sh=0, rot=down * (3 if x <= 0 else -4)))
def parade(e, V, u, sink=0.):
    L = [(14 + 4.4 * i, (-.75 if i % 2 else .75), ('camel', 'chest', 'folk', 'horse')[i % 4]) for i in range(11)]
    for z, x, k in sorted(L, reverse=True):
        z = z - 1.0 * u; y = -sink * (1.5 + .3 * (z % 3)); sh = .5 if not sink else 0
        if z < V.z + 5: continue
        def one():
            if k == 'chest': [stand(e, V, G, person(int(z) % 9, .3), x + d * .75, z, 1.7, up=y, lit=.9) for d in (-1, 1)]; X, Y, s = V.xy(x, z - .05, .75 + y); chest(e, X, Y, 1.1 * s, 0, 1., .9); [e.fill(arc(X + (i - 3) * .13 * s, Y - .42 * s - .05 * s * (i % 2), .11 * s, .06 * s, 0, 6.283, 12), 1.05, edge=1) for i in range(7)]; q = np.s_[max(0, int(Y - .62 * s)):int(Y - .3 * s), max(0, int(X - .55 * s)):int(X + .55 * s)]; e.w[q] = np.maximum(e.w[q], .7)
            elif k == 'folk': stand(e, V, G, person(int(z) % 9, .6), x, z, 1.75, up=y, lit=1.)
            else: stand(e, V, G, prop(k), x, z, 2.6 if k == 'camel' else 2.2, up=y + .05 * abs(math.sin(f.t * 5 + z)), lit=1., wash_=.35)
        sunk(e, V.xy(x, z)[1] + 14, one) if sink else one()
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    room(e, .34, 1090, lamp=(260, 560, 640, 1.05), t=f.t, seed=19); r = np.random.default_rng(5); L = []
    for i in range(170): a = r.uniform(-1, 1); q = r.uniform(0, 1) ** .8; L.append((1270 - 540 * q * (1 - abs(a) ** 1.5) * 1.0, 560 + 500 * a * (1 - .35 * q), r.uniform(0, 360), r.uniform(150, 230)))
    e.fill([(30, 1330)] + [(560 + 520 * a, 1330 - 590 * (1 - abs(a) ** 1.5)) for a in np.linspace(-1, 1, 30)] + [(1090, 1330)], .12, edge=0)
    for y, x, a, s in sorted(L): put(e, prop('key'), x, y, h=s * .46, rot=a, mid=True, lit=.8 + .3 * math.exp(-((x - 260) / 420) ** 2), sh=.5, edge=2, wash_=.12)
    j = 3 * math.sin(f.t * 31) * (on('strong', .5) - on('only', .5)); e.line([(-9, 700 + j), (340, 830 + j), (560, 838), (800, 836 + j), (W + 9, 690 - j)], 15); e.line([(-9, 696 + j), (340, 826 + j), (560, 834), (800, 832 + j), (W + 9, 686 - j)], 3, 90); lift(e, 56)
@pic(push=(1, 1.16, 540, 800))
def _(e, u):
    e.t[:] = .10; e.v = (yy + 4 * np.sin(xx / 60)).astype(np.float32); z = (u * .16) % 1
    for i in range(8): s = 1.30 * .70 ** i; w, h_ = 470 * s, 760 * s; cx, cy = 540, 800 + 60 * (1 - s); t_ = .62 * .78 ** i; e.fill([(cx - w, cy + h_), (cx - w, cy - h_), (cx + w, cy - h_), (cx + w, cy + h_)], t_, lambda X, Y: Y + X * .1 * (-1) ** i, edge=5); e.fill([(cx - w * .72, cy + h_), (cx - w * .72, cy - h_ * .74), (cx + w * .72, cy - h_ * .74), (cx + w * .72, cy + h_)], .05, edge=5); e.fill([(cx + w * .72, cy + h_), (cx + w * .72, cy - h_ * .74), (cx + w * .92, cy - h_ * .66), (cx + w * .92, cy + h_ * 1.05)], t_ * .7, lambda X, Y: X, edge=4); q = np.s_[max(0, int(cy + h_ * .2)):int(cy + h_), max(0, int(cx - w * .6)):int(cx - w * .1)]
    put(e, prop('lantern'), 210, 1320, h=300, lit=1.); L = np.exp(-((xx - 210) ** 2 + (yy - 1170) ** 2) / (2 * 420 ** 2)); e.t = np.clip(e.t * (.6 + 1.0 * L), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .5 * L); label('Qarun', 540, 330, 66, on('moses', .7), side='c', ar='قارون')
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    boards(e, .60, (260, 420, 800)); k = on('share', 1.4); coin(e, 800, 560, 110, .96, True, .4)
    for d in (-1, 1):
        x, y = 470 + d * (6 + 150 * k) - 0 * k, 880 + d * 26 * k * 1.5; P = arc(x, y, 250, 235, -math.pi / 2, math.pi / 2, 40) if d > 0 else arc(x, y, 250, 235, math.pi / 2, 1.5 * math.pi, 40); e.fill(np.array(P) + (16, 20), .12, soft=12); e.fill(P, lambda X, Y, x=x, y=y: .86 - .34 * np.clip(np.hypot(X - x, (Y - y) * 1.06) / 250, 0, 1) ** 4, lambda X, Y, x=x, y=y: np.hypot(X - x, Y - y) * .9, edge=5)
        if k > .02: r = np.random.default_rng(3); e.fill([(x, y - 235)] + [(x + d * r.uniform(-9, 16), y - 235 + 47 * i) for i in range(1, 10)] + [(x, y + 235), (x + d * 34, y + 200), (x + d * 34, y - 200)], .98, lambda X, Y: X + 6 * np.sin(Y / 14), edge=3)
        [e.line([(x + d * 60, y - 150 + 90 * i), (x + d * 170, y - 170 + 100 * i)], 6, 140) for i in range(4)]
@pic(push=(1, 1.02, 540, 850))
def _(e, u): V = town_(e, 1.); palace(e, V); [stand(e, V, G, person(i % 9, .2 + .05 * (i % 5)), (-1 if i % 2 else 1) * (2.7 + .25 * (i % 3)), 8 + 1.5 * i, 1.7, lit=.8) for i in range(17, -1, -1)]; parade(e, V, u)
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    k = min(1., .30 * on('opened', 1.6, -.3) + .70 * on('opened', 4.6, .9)); j = 5 * math.sin(f.t * 47) * (.15 < k < .98); V = town_(e, 1. - .45 * min(1, k * 1.5), crack=k, lit=1. - .3 * k); s = max(0., (k - .30) / .45); s < 1.3 and palace(e, V, min(1, s / 1.2) ** 1.6)
    if s < 1.25: parade(e, V, f.stop[f.k - 1] - f.start[f.k - 1], 3.2 * s ** 2)
    if s: [dust(e, *V.xy(x, 16)[:2], 420, 330, .55 * min(1, 2 * s) * (1 - .75 * max(0., k - .7) / .3), i) for i, x in enumerate((-2.4, 2.4))]
    if j: e.t = np.roll(e.t, int(j), 1); e.o = np.roll(e.o, int(j), 1)
@pic(push=(1, 1.06, 700, 1000))
def _(e, u): V = town_(e, .8); keydown(e, 560, 1180, 1.); dust(e, 540, 1300, 900, 200, .4 * max(0., 1 - u / 4), 2)
def wash_line(e, V):
    a, b = V.xy(-3.6, 15, 3.3), V.xy(3.6, 13, 3.3); m = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 46 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 20)]; e.line(m, 4)
    for i, t in enumerate((3, 7, 11, 15)): x, y = m[t]; put(e, shirt() if i % 2 == 0 else art(200, 190, ('M10 0L190 0L186 180Q100 200 14 180Z', .9), ('M40 60L90 60L90 110L40 110Z', .5)), x, y + (95 if i % 2 == 0 else 55), h=190 if i % 2 == 0 else 120, rot=4 * math.sin(f.t * 1.4 + i), mid=True, sh=0)
def pot(e, x, y, h): put(e, art(300, 260, ('M20 60Q0 240 150 252Q300 240 280 60Z', .34), ('e 150 60 130 26', .12), ('M4 80Q-26 110 16 140', .2, 12), ('M296 80Q326 110 284 140', .2, 12)), x, y, h=h, sh=0); [e.line([(x + 34 * i + 16 * math.sin(q / 34 + f.t * 2 + i), y - h * .9 - q) for q in range(0, 260, 14)], 4, 90) for i in (-1, 0, 1)]
@pic(push=(1, 1.04, 540, 850))
def _(e, u): d = on('today', 2.); V = town_(e, .7 + .3 * d, open_=.3 + .7 * d); wash_line(e, V); x, y, s = V.xy(1.7, 7.4); fire(e, x, y + 8, 90, f.t); pot(e, x, y - 40, 150)
@pic(push=(1, 1.09, 540, 850))
def _(e, u): room(e, .66, 1120, win=(180, 470, 130, 200), day=.95, seed=22); e.line([(400, 250), (1090, 230)], 6); s = shirt(); put(e, s, 740, 560, h=640, rot=3 * math.sin(f.t * 1.1), mid=True); put(e, art(120, 120, ('M4 6L114 0L118 112L0 118Z', .52), *[(f'M{x} {y}l0 12', .1, 4) for x in (10, 34, 58, 82, 106) for y in (2, 104)]), 800, 700, h=100, rot=6 + 3 * math.sin(f.t * 1.1), mid=True, sh=0); fire(e, 360, 1370, 170, f.t); pot(e, 360, 1296, 270); lift(e, 110)
@pic(push=(1, 1.08, 540, 800))
def _(e, u):
    boards(e, .16, (540, 760, 420)); put(e, prop('phone', 1., True), 540, 800, h=1010, rot=-5, mid=True, lit=1.05); R = lambda L: [(540 + (x * .9962 + y * .0872), 800 + (y * .9962 - x * .0872)) for x, y in L]; e.fill(R([(-206, -400), (206, -400), (206, 380), (-206, 380)]), .95, edge=3); e.fill(R([(-206, 90), (206, 90), (206, 250), (-206, 250)]), .70, lambda X, Y: Y, edge=2); [palm(e, x, y_, 250, f.t, .22, i) for i, (x, y_) in enumerate(((392, 898), (686, 872)))]; put(e, house(3), 538, 960, h=330, rot=-5, sh=0, lit=1.08); [e.fill(R(arc(-170 + 58 * i, 312, 20, 20, 0, 6.283, 16)), .4, edge=2) for i in range(3)]; e.line(R([(40, 312), (180, 312)]), 8, 120); g = np.exp(-((xx - 540) ** 2 + (yy - 800) ** 2) / (2 * 430 ** 2)); e.w = np.maximum(e.w, .35 * g); e.t = np.clip(e.t * (.55 + .55 * g), 0, 1.03).astype(np.float32)
finish()
