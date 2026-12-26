from storyplaces import *
begin('three', ['The beggar who looked', 'like his old self'], ('Read it in Sahih al-Bukhari, 3464', 'اقرأها في صحيح البخاري ومسلم'))
def coin(e, x, y, r, q=1.): e.fill(arc(x, y, r, max(3, r * abs(q)), 0, 6.283, 30), .82, lambda X, Y: X + Y, edge=4); abs(q) > .3 and e.fill(arc(x, y, r * .7, r * .7 * abs(q), 0, 6.283, 26), .62, lambda X, Y: X + Y, edge=2)
@pic(push=(1.05, 1, 540, 850))
def _(e, u):
    soil(e, .70, 0, 0, 41); P = [(70, 470), (1010, 450), (1030, 1180), (50, 1200)]; e.fill([(a + 14, b + 34) for a, b in P], .10, soft=18); e.fill(P, .84, lambda X, Y: Y + 5 * np.sin(X / 90), edge=7); e.fill([P[3], P[2], (1034, 1250), (46, 1270)], .42, lambda X, Y: Y, edge=6); [e.line(np.array(curve([(x, y), (x + 60, y + 40), (x + 90, y + 120), (x + 150, y + 150)], 20)), 3, 120) for x, y in ((130, 520), (800, 960))]
    for i, (x, y, s) in enumerate(((270, 700, 128), (560, 830, 142), (840, 680, 122))): e.fill(arc(x + 22, y + 30, s * 1.02, s * .94, 0, 6.283, 40), .30, soft=12); e.fill(arc(x, y, s, s * .94, 0, 6.283, 50), .62, lambda X, Y: np.hypot(X - x, (Y - y) * 1.06), edge=6); e.fill(arc(x, y + 4, s * .82, s * .76, 0, 6.283, 46), lambda A, B: .18 + .34 * np.clip(((A - x) * .5 + (B - y)) / s + .3, 0, 1), lambda X, Y: np.hypot(X - x, (Y - y) * 1.06), edge=4)
    t = u - .5; q = min(1., max(0., t / .9)); r = min(1., max(0., (t - .9) / 1.5)); x, y = (1150 - 430 * q, 300 + 690 * q - 260 * 4 * q * (1 - q)) if q < 1 else (720 + 130 * e_(r), 990 + 78 * math.sin(2.2 * r)); 0 < q and (e.fill(arc(x + 8, y + 12 + 120 * 4 * q * (1 - q), 34, 26, 0, 6.283, 20), .3, soft=8), coin(e, x, y, 40, math.cos(9 * t * max(0, 1 - r * .9)) if r < 1 else 1.))
def pegs(e, k=(0., 0., 0.), lit=.9, day=.9):  # a street wall with a peg for each man; k: how far his thing has fallen
    room(e, .58 * lit, 1240, day=day, seed=201, bricks=True, t=f.t)
    e.fill([(120, 1240), (960, 1240), (985, 1300), (95, 1300)], .80, lambda X, Y: Y, edge=6); e.fill([(95, 1300), (985, 1300), (985, 1352), (95, 1352)], .46, lambda X, Y: Y, edge=6)
    [e.fill([(x - 7, y - 6), (x + 7, y - 6), (x + 10, y + 26), (x - 10, y + 26)], .16, edge=4) for x, y in ((270, 420), (590, 640))]
    a, b, c = k; q = min(1., a) ** 2; put(e, hoodcloak(), 270, 736, h=640, rot=1.6 * math.sin(f.t * 1.1), mid=True, lit=lit, sh=.4) if q <= 0 else lay(e, hoodcloak(), 270, 736 + 510 * q, 640, rot=6 * q, sq=1 - .84 * e_((q - .30) / .70), lit=lit)
    q = min(1., b) ** 2; put(e, cap_(), 590 - 26 * q, 700 + 548 * q, h=130, rot=-150 * q + 150 * q * q, mid=True, lit=lit, sh=.5); q = min(1., c) ** 2; put(e, stick(), 800 + 10 * q, 1262 + 12 * q, h=620, rot=9 + 72 * q, lit=lit, sh=.4)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    g = E(1.); pegs(g); a, b, z = on('second', 1.5, -.7), on('third', 1.5, -.7), on('see', 2.0, -.6); x = 270 + 320 * a + 230 * b; y = 760 - 20 * a + 200 * b; k = 1.55 + .04 * u - .45 * z; closer(e, g, k, x + (560 - x) * z, y + (840 - y) * z, 0, -190 * (1 - z))
def beasts(e, V, L, h=None, day=1.):  # (kind, x, z, metres)
    h = h or (lambda X, Z: X * 0.); P = (dromedary(0), cow(), ewe())
    for k, x, z, m, i in sorted(L, key=lambda q: -q[2]):
        X, Y, s = V.xy(x, z, ground(h, x, z)); m > .05 and -90 < X < W + 90 and stand(e, V, h, dromedary(i % 3) if k == 0 else P[k], x, z, m, flip=i % 2 == 0, lit=day * (1. - .22 * ((i * 7) % 3) / 2), edge=3 if m * s > 60 else 1)
def tied(e, u):
    V = View(0, 1.7, 0, 0, 760, 1300); heaven(e, V, .85, f.t, .5, seed=202); g = lambda X, Z: .012 * fbm(X, Z, 5.) + 150 * step(130, 420, Z) * ridges(X, Z, 200, 6, .5, 29); land(e, V, g, sun=(-.7, .45, -.2), far=2600, haze=1900, tone=(.14, 1.)); L = [(0, -1.55, 7.6, 2.3, 1), (1, .35, 6.6, 1.45, 1), (2, 1.72, 5.9, .95, 1)]; beasts(e, V, L, g); [e.fill([(X - .05 * s, Y + 4), (X - .04 * s, Y - .55 * s), (X + .04 * s, Y - .55 * s), (X + .05 * s, Y + 4)], .3, lambda A, B: A, edge=4) for X, Y, s in (V.xy(x, 5.0) for x in (-1.62, -.35, 1.05))]
    for (k, x, z, m, i), px, (dx, dy) in zip(L, (-1.62, -.35, 1.05), ((-.40, .82), (-.48, .62), (-.29, .58))): a, b = (np.array(V.xy(*q)[:2]) for q in ((px, 5.0, .45), (x + dx * m, z, m * dy))); cord(e, [a + (b - a) * t + (0, 150 * t * (1 - t)) for t in np.linspace(0, 1, 30)], 9)
@pic(push=(1, 1.05, 540, 850))
def _(e, u): turn(e, 'animal', lambda e: pegs(e, [max(0., (u - .3 - .42 * i) / .75) for i in range(3)]), lambda e: tied(e, u), 1., -.7)
@pic(push=(1.06, 1, 540, 700))
def _(e, u):
    V = View(0, 21., -8, 0, 330, 1050); heaven(e, V, .85, f.t, .5, seed=203); wall_ = lambda X, Z: (1.0 + .075 * (Z + 8)) * np.exp(-((np.abs(X / (Z + 8.01) - .035 * np.sin(Z / 8.5 + 1.) * step(4, 16, Z)) - .172) / .048) ** 2) * (.35 + 1.1 * ridges(X, Z, 13., 5, .5, 14)) * step(-2, 10, Z); g = lambda X, Z: np.maximum(0, wall_(X, Z)) + 200 * step(110, 420, Z) * ridges(X, Z, 210, 6, .5, 36) + .06 * fbm(X, Z, 6.); land(e, V, g, sun=(-.7, .45, -.2), far=2600, haze=1700, tone=(.12, 1.)); r = np.random.default_rng(4); L = []
    for k, (w, c) in enumerate((('camel', -1), ('cow', 0), ('sheep', 1))):
        q = max(0., since(w, -.1)); n = int(1 + 46 * min(1., q / 2.3) ** 2.4); r = np.random.default_rng(40 + k)
        for i in range(n):
            z = 13 if i == 0 else 12 + 62 * ((i * .618) % 1) ** 1.2; x = (z + 8) * (.345 * c + (0 if i == 0 else r.uniform(-1, 1) * .095) + .035 * math.sin(z / 8.5 + 1.) * min(1, max(0, (z - 4) / 12))); L.append((k, x, z, (3.3, 2.3, 1.7)[k] * min(1., .3 + (q - 2.3 * (i / 46) ** (1 / 2.4)) * 4), i))
    beasts(e, V, L, g)
def rich(e, a, view=None, cloak=True, lit=.95, day=.95, k=1):  # the rich man's house from the street: the carved door, dust before it
    room(e, .80 * lit, 1230, day=day, seed=203 + k, bricks=False, t=f.t, floor=.74 * lit); [e.line([(0, y), (W, y + 2)], 3, 90) for y in range(120, 1230, 111)]; [e.line([(60 + 180 * i + 90 * (j % 2), 120 + 111 * j), (60 + 180 * i + 90 * (j % 2), 231 + 111 * j)], 3, 80) for j in range(-1, 10) for i in range(6)]
    bigdoor(e, 610, 1236, 460, 830, a, view, lit); e.fill([(286, 1232), (934, 1232), (960, 1282), (260, 1282)], .92 * lit, lambda X, Y: Y, edge=5); e.fill([(260, 1282), (960, 1282), (960, 1310), (260, 1310)], .5 * lit, lambda X, Y: Y, edge=5)
    cloak and (e.fill([(142, 498), (156, 498), (160, 536), (138, 536)], .16, edge=4), put(e, hoodcloak(), 150, 530 + 300, h=620, rot=1.6 * math.sin(f.t * .9), mid=True, lit=.86 * lit, sh=.4))
@pic(push=(1, 1.05, 520, 850))
def _(e, u): rich(e, 0., cloak=False); e.fill([(142, 498), (156, 498), (160, 536), (138, 536)], .16, edge=4); put(e, hoodcloak(), 150, 830, h=620, rot=1.6 * math.sin(f.t * .9), mid=True, lit=.82, sh=.4); r = np.random.default_rng(6); [dust(e, 300 + 640 * ((i * .37 + .02 * f.t) % 1), 1268, 160, 24, .34, i) for i in range(5)]
def herd(k, hz=880, up=2.2, f_=1150):
    def V_(g):
        V = View(0, up, 0, 0, hz, f_); heaven(g, V, .9, f.t, .4, seed=204 + k); h = lambda X, Z: .4 * fbm(X, Z, 60.) + 170 * step(260, 700, Z) * ridges(X, Z, 240, 6, .5, 50 + k); land(g, V, h, sun=(-.7, .45, -.2), far=2600, haze=1900, tone=(.14, 1.)); r = np.random.default_rng(9 + k); M = (2.3, 1.45, .95)[k]; L = [(k, r.uniform(-1, 1) * (2.2 + .42 * z), z, M * r.uniform(.9, 1.08), i) for i, z in enumerate(9 + 150 * np.linspace(0, 1, 300) ** 1.7)]; beasts(g, V, L, h)
    return V_
@pic(push=(1, 1.02, 540, 850))
def _(e, u): a = e_((u - .1) / 1.6) * (1 - on('bills', 1.6, -.7)); g = E(1.); rich(g, a, herd(0)); closer(e, g, 1 + .55 * e_(u / 4.2), 540 + 60 * e_(u / 4.2), 960 - 60 * e_(u / 4.2)); lift(e, int(130 + 100 * e_(u / 4.2)))
@pic(push=(1, 1, 540, 850))
def _(e, u): g = E(1.); rich(g, 0.); k = e_(u / 7.); closer(e, g, 1.55 + .15 * k, 600 - 330 * k, 900 - 40 * k, 0, 20 - 150 * k); lift(e, int(255 + 65 * k))
@pic(push=(1.04, 1, 540, 850))
def _(e, u): rich(e, .55 * (1 - e_((u - .7) / 1.1)), herd(1), cloak=False, lit=.80, day=.75, k=2); e.fill([(136, 780), (150, 780), (154, 818), (132, 818)], .16, edge=4); put(e, cap_(), 146, 850, h=120, rot=3 * math.sin(f.t), mid=True, lit=.8, sh=.4)
def fold(e, V, g, a, n=60):  # a low wall round the sheep, and its gate
    r = np.random.default_rng(12); beasts(e, V, [(2, r.uniform(-1, 1) * (1.4 + .40 * z), z, r.uniform(.86, 1.02), i) for i, z in enumerate(np.linspace(9.2, 34, n))], g); gate(e, V, 8.2, a, 1., 2.6, 1.15)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    q = e_((u - .3) / 1.6); room(e, .74, 1230, day=.98, seed=209, bricks=True, t=f.t, floor=.70); D = [(330, 1232), (330, 470), (930, 470), (930, 1232)]; e.fill([(276, 1232), (276, 412), (984, 412), (984, 1232)], .42, lambda X, Y: X, edge=6); P = lambda g: herd(2, 800, 1.7, 1050)(g); opening(e, D, P); e.fill([(930, 470), (930 + 120 * q, 440), (930 + 120 * q, 1290), (930, 1232)], .40, lambda X, Y: X, edge=6); q < 1 and e.fill([(330 + 600 * q, 470), (930, 470), (930, 1232), (330 + 600 * q, 1232)], .44, lambda X, Y: X, edge=6)
    e.fill([(116, 566), (130, 566), (134, 604), (112, 604)], .16, edge=4); put(e, stick(), 126, 1140, h=560, rot=1.5, lit=1., sh=.5)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 1.75, 0, 0, 720, 1200); heaven(e, V, .92, f.t, .5, seed=210); g = lambda X, Z: .012 * fbm(X, Z, 5.) + 9 * step(24, 120, Z) * (.5 + .5 * np.sin(X / 22.)) + 170 * step(200, 600, Z) * ridges(X, Z, 230, 6, .5, 52); land(e, V, g, sun=(-.7, .5, -.2), far=2600, haze=1900, tone=(.16, 1.)); fold(e, V, g, e_((u - .5) / 2.2)); stones(e, V, g, 30, 4)
@pic(push=(1, 1.10, 420, 800))
def _(e, u):
    room(e, .66, 1400, day=.9, seed=211, bricks=False, t=f.t, floor=.5)
    def view(g):
        V = View(-1., 2.6, 0, 0, 700, 1350); heaven(g, V, .92, f.t, .4, seed=212); h = lambda X, Z: .02 * fbm(X, Z, 6.) + 160 * step(200, 600, Z) * ridges(X, Z, 230, 6, .5, 55); land(g, V, h, sun=(-.7, .5, -.2), far=2600, haze=1900, tone=(.18, 1.), look=lambda X, Z, l, d: (.18 + .82 * l) * (1 + .12 * step(1.7, 1.2, np.abs(X - 1.0 * np.sin(Z / 9) - .3)))); town(g, V, 9, (-16, 20), (44, 60), lit=1., seed=8, gap=lambda x, z: abs(x) < 3); r = np.random.default_rng(5); [stand(g, V, h, person(i % 9, .14 + .07 * (i % 6)), 1.0 * math.sin(z / 9) + r.uniform(-1.2, 1.2) + .3, z - (.35 * u if i % 2 else -.3 * u), 1.7 if i % 5 else 1.1, lit=1., edge=2) for i, z in enumerate(np.linspace(36, 11, 19))]
    D = [(470, 1402), (470, 380), (1130, 380), (1130, 1402)]; e.fill([(404, 1402), (404, 314), (1130, 314), (1130, 1402)], .34, lambda X, Y: X, edge=6); opening(e, D, view); e.fill([(196, 418), (216, 418), (222, 470), (190, 470)], .14, edge=5); put(e, stick(), 214, 1270, h=850, rot=1.6, lit=1.05, sh=.6)
finish()
