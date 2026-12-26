from storyplaces import *
begin('trench', ['The meal that', 'would not end'], ('Read it in Sahih al-Bukhari, 4101', 'اقرأها في صحيح البخاري ومسلم'))
def yard(e, u, up=1.5, near=1., day=.92, hz=760, sunx=0., crowd_=0.):  # a tiny yard with a mud wall; the lane behind it fills with dust; near: how far that dust has come, 0 to 1
    V = View(0, up, 0, 0, hz, 1200); heaven(e, V, day, f.t, .45, seed=231); flat(e, V, tone=(.16, .98)); L = .5 + .5 * day
    if up > 1.9: street(e, V, 6.4, 9, .95, 23, open_=.4)
    if crowd_ > 0: crowd(e, V, lambda X, Z: X * 0., int(420 * crowd_), (-2.8, 2.8), (14 + 34 * (1 - near), 62), 15, 1.7, (.16, .60), 1.)
    y0 = V.xy(0, 16, 2.4)[1]; [dust(e, 540 + 260 * i, y0 + 20 * (i % 2) - 40 * near, 760 + 260 * near, 170 + 190 * near, (.32 + .34 * near) * min(1, u / 1.2 + .3), 3 + i) for i in (-1, 0, 1)]
    quad(e, V, [(-9, 7.4, 0), (9, 7.4, 0), (9, 7.4, 2.05), (-9, 7.4, 2.05)], .84 * L, lambda X, Y: Y + 5 * np.sin(X / 70), 5); quad(e, V, [(-9, 7.4, 2.05), (9, 7.4, 2.05), (9, 7.9, 2.05), (-9, 7.9, 2.05)], .98, lambda X, Y: Y, 4); return V
def potat(e, V, lid=False, steam=1., x=0., z=5.0, k=1.): X, Y, s = V.xy(x, z); cook(e, X, Y, .62 * s * k, lid, 1., steam)
@pic(push=(1, 1, 540, 850))
def _(e, u): k = e_((u - .9) / 3.); V = yard(e, u, 1.25 + 1.85 * k, .25 + .75 * k, hz=700 - 180 * k, crowd_=k); potat(e, V)
def plan(e, u):  # Madinah from straight above, as on an old plan: houses, palm gardens, black stone fields; the trench along its open side
    e.t = (.93 + .05 * NF).astype(np.float32); e.v = (yy * .8 + xx * .5 + 8 * NZ).astype(np.float32); r = np.random.default_rng(12)
    for cx, s_ in ((-20, 1), (1100, -1)): m = np.clip((330 + 60 * NF + 30 * np.sin(yy / 90.) - np.abs(xx - cx)) / 26, 0, 1) * np.clip((yy - 560) / 90, 0, 1); e.t = (e.t * (1 - .42 * m) - .16 * m * (NZ > .25)).astype(np.float32); e.v = np.where(m > .5, xx * .9 + 10 * np.sin(yy / 30) + 9 * NZ, e.v).astype(np.float32)
    for _ in range(120): x, y = 540 + 235 * r.normal() * .62, 1010 + 330 * r.normal() * .5; abs(x - 540) < 250 and 680 < y < 1330 and (lambda w, h: (e.fill([(x + 7, y + 9), (x + w + 7, y + 9), (x + w + 7, y + h + 9), (x + 7, y + h + 9)], .3, edge=0), e.fill([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], r.uniform(.72, 1.), lambda X, Y: Y, edge=3)))(r.uniform(22, 44), r.uniform(18, 38))
    for _ in range(46): x, y = r.uniform(300, 800), 1240 + 170 * r.uniform(); e.fill(arc(x, y, 13, 13, 0, 6.283, 9), .34, lambda X, Y: X + Y, edge=2)
    k = min(1., max(0., (u - .3) / 3.)); P = curve([(150, 660), (300, 560), (470, 520), (640, 516), (800, 548), (940, 640)], 60, False); n = max(2, int(60 * k)); Q = P[:n]; d = np.gradient(Q, axis=0) if n > 2 else np.array([[1, 0]] * n); d = d / np.hypot(d[:, 0], d[:, 1])[:, None]; N = np.column_stack([-d[:, 1], d[:, 0]]); wb = 19 + 2 * np.sin(np.arange(n) * 1.7)[:, None]; e.fill(np.vstack([Q - N * (wb + 9), (Q + N * (wb + 9))[::-1]]), .70, lambda X, Y: Y, edge=3); e.fill(np.vstack([Q - N * wb, (Q + N * wb)[::-1]]), .07, edge=5); r = np.random.default_rng(6)
    for i in range(int(4.5 * n)): j = i / 4.5; p = P[min(59, int(j))] + N[min(n - 1, int(j))] * (36 + 16 * r.uniform()); e.fill(arc(p[0], p[1], r.uniform(6, 12), r.uniform(5, 9), 0, 6.283, 8), .82, lambda X, Y: X, edge=2)
    a = on('army', 3.2, -.4); r = np.random.default_rng(9)
    for i in range(620): x, y = 90 + 900 * r.uniform(), -330 + 330 * r.uniform() ** .8 + 390 * a; y += 26 * math.sin(x / 90) + 2.2 * math.sin(f.t * 6 + i); y < 470 and y > -20 and e.fill(arc(x, y, 6, 6, 0, 6.283, 9), .05, edge=0)
    label('Madinah', 540, 650, 60, min(1., u / .8), side='c', ar='المدينة')
@pic(push=(1.05, 1, 540, 800), words='dark')
def _(e, u): plan(e, u)
def ditch_(e, u, up=2.9, hz=560, day=.9, z=0., lit=1., seed=232, w=3.4, dep=2.6):  # standing on the floor of the trench, looking along it: its walls of cut earth, the heaps above them
    V = View(0, up, z, 0, hz, 1150); heaven(e, V, day, f.t, .45, seed=seed); F = lambda P, t, v, ed=5: quad(e, V, P, t, v, ed); bend = lambda q: .0042 * (q - z) ** 2 - .25
    e.fill([(-9, V.hz - 6), (W + 9, V.hz - 6), (W + 9, Hh + 9), (-9, Hh + 9)], .9, edge=0); Z = [z + q for q in (1.2, 2, 3, 4.2, 5.8, 8, 11, 15, 21, 30, 44)]
    for j in range(len(Z) - 2, -1, -1):
        a, b = Z[j], Z[j + 1]; A, B = bend(a), bend(b); F([(A - w / 2, a, 0), (A + w / 2, a, 0), (B + w / 2, b, 0), (B - w / 2, b, 0)], .70 * lit, lambda X, Y: Y + 5 * np.sin(X / 60 + Y / 30), 0)
        F([(A + w / 2, a, 0), (B + w / 2, b, 0), (B + w / 2 + .7, b, dep), (A + w / 2 + .7, a, dep)], lambda X, Y: (.86 + .06 * np.sin(Y / 37)) * lit, lambda X, Y: Y + 9 * np.sin(X / 50) + 5 * np.sin(Y / 23), 0); F([(A - w / 2, a, 0), (B - w / 2, b, 0), (B - w / 2 - .7, b, dep), (A - w / 2 - .7, a, dep)], .34 * lit, lambda X, Y: X * .8 + 9 * np.sin(Y / 40), 0)
        for s_ in (-1, 1): F([(A + s_ * (w / 2 + .7), a, dep), (B + s_ * (w / 2 + .7), b, dep), (B + s_ * 7, b, dep + .5), (A + s_ * 7, a, dep + .5)], (.94 if s_ > 0 else .80) * lit, lambda X, Y: Y + 6 * np.sin(X / 70), 0)
    for s_ in (-1, 1):
        for u0 in (0, dep): e.line([V.xy(bend(q) + s_ * (w / 2 + .7 * u0 / dep), q, u0)[:2] for q in Z], 6)
    return V, bend
@pic(push=(1, 1.07, 540, 1000))
def _(e, u):
    V, b = ditch_(e, u); r = np.random.default_rng(5); [stand(e, V, lambda X, Z: X * 0., chunk(i % 5), b(z) + r.uniform(-1.1, 1.1), z, r.uniform(.12, .45), lit=1.) for i, z in enumerate(np.linspace(14, 5.6, 26))]; X, Y, s = V.xy(-.95, 5.9); put(e, pickaxe(), X, Y, h=1.05 * s, rot=-7, lit=1.); X, Y, s = V.xy(.50, 6.0); lay(e, beltstone(), X, Y, .84 * s, rot=-4, sq=.86, lit=1.06); label('Jabir ibn Abdullah', 540, 330, 62, on('man', .9, -.2), side='c', ar='جابر بن عبد الله')
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    k = on('ground', 1.4, -1.); p = on('pot', 1.0, -.5); room(e, .62, 1130, win=(250, 470, 130, 180), day=1., lamp=(860, 1100, 380, .95 * p) if p > .02 else None, t=f.t, seed=233, bricks=False); y = 1290
    a = e_((since('bag', -.3)) / 1.6) * (1 - .9 * k); g = min(1., since('bag', .7) / 2.4)
    e.fill(curve([(330 - 150 * g, y), (330 - 90 * g, y - 40 * g), (330, y - 74 * g), (330 + 95 * g, y - 38 * g), (330 + 160 * g, y)], 40), .84, lambda X, Y: Y + 3 * np.sin(X / 9), edge=4) if g > .02 else None
    bx, by = 240 - 40 * k, 1040 + 170 * k; put(e, barleybag(), bx, by, h=330 - 60 * k, rot=112 * a, mid=True, lit=1., sh=.4 * (1 - a)); 0 < g < 1 and [e.fill(arc(352 + 9 * math.sin(i * 2.7), 1090 + 170 * ((i / 40 + f.t * 1.7) % 1) ** 1.5, 5, 8, .3, 6.6, 8), .95 if i % 2 else .3, edge=0) for i in range(40)]
    q = 2 * math.pi * .75 * since('ground', -.3); mx = 610; put(e, quern_(), mx, y + 24, h=170, lit=1.05); h_ = (mx + 128 * math.cos(q), y - 74 + 20 * math.sin(q)); e.fill([(h_[0] - 9, h_[1]), (h_[0] - 7, h_[1] - 92), (h_[0] + 7, h_[1] - 92), (h_[0] + 9, h_[1])], .30, lambda X, Y: X, edge=4); m = min(1., since('ground', 0) / 2.2)
    m > .03 and [e.fill(curve([(mx + d * (176 - 40 * m), y + 30), (mx + d * 176, y + 30 - 34 * m), (mx + d * (176 + 50 * m), y + 30)], 14), .99, lambda X, Y: Y, edge=3) for d in (-1, 1)]
    p > .02 and cook(e, 900, y + 10 + 60 * (1 - p), 250 * (.6 + .4 * p), False, p, p)
@pic(push=(1, 1.05, 560, 850))
def _(e, u):
    room(e, .36, 1240, day=.5, lamp=(120, 1100, 330, .7), t=f.t, seed=234, bricks=False); D = [(330, 1242), (330, 420), (790, 420), (790, 1242)]; e.fill([(276, 1242), (276, 360), (844, 360), (844, 1242)], .22, lambda X, Y: X, edge=6); opening(e, D, lambda g: lane(g)); s = 1.25 * math.exp(-u / 2.1) * math.cos(u * 3.4); P = [(330 + 460 * q, 420) for q in np.linspace(0, 1, 9)]; B = [(330 + 460 * q + 190 * s * (.6 + .4 * q) + 9 * math.sin(q * 9 + u * 3), 1218 - 90 * abs(s) * q) for q in np.linspace(1, 0, 9)]; e.fill(P + B, lambda A, Y: .74 + .16 * np.sin((A - 190 * s * np.clip((Y - 420) / 800, 0, 1) ** 1.5) / 21), lambda X, Y: X - 190 * s * np.clip((Y - 420) / 800, 0, 1) ** 1.5 + 3 * np.sin(Y / 60), edge=5); e.fill([(300, 404), (820, 404), (820, 426), (300, 426)], .16, edge=4); [e.line([(330 + 460 * q + 190 * s * h * (.6 + .4 * q), 420 + 800 * h ** (1 / 1.5)) for h in np.linspace(0, .985, 14)], 4, 120) for q in (.16, .34, .52, .70, .86)]
def lane(g, open_=0.): V = View(0, 1.65, 0, 0, 800, 1200); heaven(g, V, .92, f.t, .4, seed=235); flat(g, V, tone=(.2, 1.)); street(g, V, 4.4, 8, 1., 25, open_=open_); return V
def spades_(e, V, b, fall=0., lit=1.):
    for i in range(11, -1, -1):
        z = 4.6 + 1.5 * i; x = b(z) + 1.42; X, Y, s = V.xy(x, z, 0); w = min(1., fall) ** 2; Y < 1330 and put(e, oldspade(), X, Y + 4, h=1.45 * s, rot=-7 - 2 * (i % 3) - 76 * w, lit=lit, sh=.5)
@pic(push=(1, 1.04, 540, 850))
def _(e, u): V, b = ditch_(e, u, day=.98, seed=236, z=0.); spades_(e, V, b, 0., 1.05); [dust(e, 200 + 330 * i + 60 * math.sin(f.t * .5 + i), 660 + 60 * i, 420, 60, .30, 4 + i) for i in range(3)]
@pic(push=(1, 1, 540, 850))
def _(e, u):
    k = on('people', 2.8, -.2); w = max(0., since('called', .2)) / .55; V, b = ditch_(e, u, up=2.9 + 5.4 * k, hz=560 - 150 * k, day=.95, seed=237); spades_(e, V, b, w, 1.05); w > .8 and k < .5 and dust(e, 760, 1180, 600, 90, .42 * max(0., 1 - (w - .8) / 3), 6)
    if k > .02:
        r = np.random.default_rng(8); D = sorted(((5.5 + 38 * r.uniform() ** 1.2 - 1.7 * max(0., u - 1.4), r.uniform(-1, 1), i) for i in range(230)), reverse=True); q = lambda X, Z: X * 0.
        [stand(e, V, q, person(i % 9, .13 + .05 * (i % 7)), b(z) + 1.3 * x, z, 1.7 * min(1., k * 1.6), lit=1., edge=2 if z > 14 else 3) for z, x, i in D if z > 9.4 and b(z) < 14]
@pic(push=(1, 1.08, 540, 900))
def _(e, u):
    n = min(1., .15 + u / 5.); V = yard(e, 9, 2.95, .35 + .5 * n, day=.85, hz=640, crowd_=.12)
    crowd(e, V, lambda X, Z: X * 0., int(40 + 420 * n), (-7, 7), (9.6 + 9 * (1 - n), 40), 21, 1.72, (.14, .62), 1.); [dust(e, 540 + 300 * i, V.xy(0, 22, 1.5)[1], 760, 110, .34, 6 + i) for i in (-1, 1)]
    quad(e, V, [(-9, 7.4, 0), (9, 7.4, 0), (9, 7.4, 2.05), (-9, 7.4, 2.05)], .78, lambda X, Y: Y + 5 * np.sin(X / 70), 5); quad(e, V, [(-9, 7.4, 2.05), (9, 7.4, 2.05), (9, 7.9, 2.05), (-9, 7.9, 2.05)], .98, lambda X, Y: Y, 4); potat(e, V, z=5.6, k=.90 - .12 * n)
@pic(push=(1, 1.06, 540, 900))
def _(e, u): room(e, .56, 1080, day=.85, lamp=(690, 1080, 420, .6), t=f.t, seed=238, bricks=True, floor=.62); cook(e, 700, 1270, 470, True, .8, .35); put(e, coveredbowl(), 270, 1290, h=250, lit=1.05); lift(e, 70)
def feast(e, u):  # from above: bread breaks, meat lands on it, bowls go out to the left and to the right
    boards(e, .74, (180 + 800 * min(1., u / 9.), 420, 900)); t = u * (.55 + .085 * u); n = int(t); q = t - n
    for m in range(n + 1, n - 2, -1):  # the bowls: one goes left, the next goes right
        if m < 0: continue
        g = t - m; s_ = -1 if m % 2 else 1; X = 540 + s_ * 1080 * e_((g - .62) / .62) if g > .62 else 540; Y = 1010 + (1 - e_((g + .30) / .34)) * 1100
        if abs(X - 540) > 760 or g < -.30: continue
        e.fill(arc(X + 16, Y + 26, 236, 222, 0, 6.283, 40), .22, soft=14); e.fill(arc(X, Y, 232, 220, 0, 6.283, 60), .70, lambda A, B: np.hypot(A - X, B - Y), edge=6); e.fill(arc(X, Y + 6, 196, 184, 0, 6.283, 56), .46, lambda A, B: np.hypot(A - X, B - Y), edge=4)
        b = e_((g - .05) / .28); o = 60 * b
        if g > -.05:
            for c in (-1, 1): e.fill([(X + c * o * .55 + 122 * math.cos(a), Y + 112 * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 22) + (0 if c > 0 else math.pi)], lambda A, B: .92 - .12 * (NZ[:A.shape[0], :A.shape[1]] > .3), lambda A, B: B + 6 * np.sin(A / 24), edge=5)
        for i, (x, y) in enumerate(((-66, -30), (58, -46), (74, 44), (-50, 52), (4, 4))): h = min(1., max(0., (g - .24 - .05 * i) / .13)); h > 0 and put(e, meat_(), X + x, Y + y - 260 * (1 - h) ** 2, h=74 + 40 * (1 - h), rot=50 * i, mid=True, lit=1., sh=.5)
    potabove(e, 540, 420, 250, f.t, lid=.5 - .5 * math.cos(2 * math.pi * min(1, q * 1.3)))
def potabove(e, x, y, r, t, lid=1., boil=1.):  # the pot from above; lid: 0 on it, 1 away
    e.fill(arc(x + 18, y + 30, r * 1.06, r * 1.02, 0, 6.283, 50), .16, soft=18); [e.fill(arc(x + d * r * 1.08, y, r * .16, r * .22, 0, 6.283, 24), .20, edge=5) for d in (-1, 1)]; e.fill(arc(x, y, r, r * .96, 0, 6.283, 70), .20, lambda A, B: np.hypot(A - x, B - y), edge=7); e.fill(arc(x, y, r * .88, r * .84, 0, 6.283, 66), .58, lambda A, B: np.hypot(A - x, B - y) + 7 * np.sin(np.arctan2(B - y, A - x) * 5 + t), edge=4); q = np.random.default_rng(3)
    [put(e, meat_(), x + r * .56 * math.cos(a), y + r * .5 * math.sin(a), h=r * .30, rot=40 * i + 5 * math.sin(t * 2 + i), mid=True, lit=.95, sh=.2) for i, a in enumerate(np.linspace(0, 5.4, 6))]
    for i in range(int(26 * boil)):
        a, R, p = q.uniform(0, 6.283), r * .78 * q.uniform() ** .6, (t * q.uniform(.8, 1.5) + q.uniform()) % 1; m = r * .085 * math.sin(math.pi * min(1, p * 1.15)); m > 2 and (e.fill(arc(x + R * math.cos(a), y + R * .95 * math.sin(a), m, m, 0, 6.283, 16), .92, lambda A, B: A + B, edge=3), e.fill(arc(x + R * math.cos(a) - m * .3, y + R * .95 * math.sin(a) - m * .3, m * .3, m * .25, 0, 6.283, 9), 1.03, edge=0))
    if lid < .999: X = x - 760 * lid; e.fill(arc(X, y, r * .98, r * .94, 0, 6.283, 66), .42, lambda A, B: np.hypot(A - X, B - y), edge=7); e.fill(arc(X, y, r * .2, r * .19, 0, 6.283, 30), .26, edge=5)
@pic(push=(1, 1, 540, 850), words='light')
def _(e, u): feast(e, u)
@pic(push=(1, 1.08, 540, 780))
def _(e, u): boards(e, .74, (300, 420, 900)); potabove(e, 540, 760, 430, f.t, e_((u - .5) / 1.1), 1.4)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 1.75, .30 * u, 0, 760, 1200); heaven(e, V, .86, f.t, .4, seed=239); flat(e, V, tone=(.18, 1.)); street(e, V, 4.6, 9, 1., 25, open_=.9, lamp=.25)
    t = max(0., since('give', -.2)); full = lambda i: e_((t - .55 * i) / .5)
    for i in range(8, -1, -1):
        s_ = -1 if i % 2 else 1; z = 5.2 + 2.6 * i; x = s_ * 1.62; q = full(i); q > .02 and (lambda P: (put(e, foodbowl(1), P[0], P[1] - 60 * math.sin(math.pi * q), h=.40 * P[2], lit=1.05, sh=.5 * q)))(V.xy(x * q, 3.6 + (z - 3.6) * q))
finish()
