"""The Story, places inside and outside that many films use: halls, tents, wells, gardens, fires, crowds."""
from storykit import *
from storyprops import *
def flat(e, V, tone=(.10, .95), sun=(-.6, .45, -.4), rough=.016, far=600, haze=700, k=0, line=0, peb=40, **q):
    h = lambda X, Z: rough * fbm(X, Z, 3, k=k); land(e, V, h, sun=sun, far=far, haze=haze, tone=tone, line=line, **q)
    if peb: stones(e, V, h, peb, k, lit=min(1., tone[1] + .05))
    return e
def yardview(X0, Y0, s, lit=.85, t=0.):  # what a far door opens on: sky, a wall, houses and two palms in the wind; (X0, Y0) the foot of the door, s a metre there
    def view(g):
        heaven(g, None, .92 * lit + .05, t, .4, seed=17); [g.fill([(X0 + a * s, Y0 - .5 * s), (X0 + a * s, Y0 - h * s), (X0 + b * s, Y0 - h * s), (X0 + b * s, Y0 - .5 * s)], q * lit, lambda A, B: B, edge=3) for a, b, h, q in ((-1.6, -.18, 1.05, .74), (.30, 1.7, .92, .62))]
        [palm(g, X0 + a * s, Y0 - .5 * s, h * s, t, .1, i) for a, h, i in ((-.30, 1.9, 1), (.46, 1.55, 2))]; g.fill([(-9, Y0 - .52 * s), (W + 9, Y0 - .52 * s), (W + 9, Hh), (-9, Hh)], .96 * lit, lambda A, B: B, edge=3)
    return view
def hall(e, V, w=9., d=26., h=5., kind='palm', n=6, lit=.8, door=(0., 1.6, 3.4), gap=None, t=0., floor=.62, view=None, wall=.46, lamp=0.):
    """a long room with two rows of pillars and daylight in the door at its far end; kind: palm trunks under a roof of branches, or stone"""
    f0 = lambda X, Z: X * 0 + .012 * fbm(X, Z, 1.2); e.t[:] = .05; blank(e); zb = V.z + d; q = lambda P, t_, v=None, ed=3: quad(e, V, P, t_, v, ed); a = w / 2; z0 = V.z + .5; dx, dw, dh = door
    q([(-a, z0, 0), (-a, zb, 0), (-a, zb, h), (-a, z0, h)], wall * lit, lambda X, Y: Y + X * .1); q([(a, z0, 0), (a, zb, 0), (a, zb, h), (a, z0, h)], wall * lit * .62, lambda X, Y: Y - X * .1); q([(-a, zb, 0), (a, zb, 0), (a, zb, h), (-a, zb, h)], wall * lit * .9)
    q([(-a, z0, h), (a, z0, h), (a, zb, h), (-a, zb, h)], .20 * lit + .03, (lambda X, Y: X * .5 + Y * .8 + 9 * np.sin(X / 23)) if kind == 'palm' else (lambda X, Y: Y))
    for i in range(int(d / 1.6), 0, -1): z = V.z + i * 1.6; X0, Y0, s = V.xy(-a, z, h); X1 = V.xy(a, z, h)[0]; e.fill([(X0, Y0), (X1, Y0), (X1, Y0 + .20 * s), (X0, Y0 + .20 * s)], .30 * lit + .02, edge=2)
    q([(-a, z0, 0), (a, z0, 0), (a, zb, 0), (-a, zb, 0)], lambda X, Y: np.clip(floor * lit * (.55 + .75 * np.exp(-((X - V.xy(dx, zb)[0]) / (60 + .55 * (Y - V.xy(0, zb)[1]).clip(0))) ** 2)), 0, 1.05), lambda X, Y: Y + 3 * np.sin(X / 60 + Y / 40)); X0, Y0, s = V.xy(dx, zb); P = [(X0 - dw * s / 2, Y0), (X0 - dw * s / 2, Y0 - dh * s), (X0 + dw * s / 2, Y0 - dh * s), (X0 + dw * s / 2, Y0)]
    if view or dw > .3: opening(e, P, view or yardview(X0, Y0, s * dh / 2.6, lit, t))
    else: e.fill(P, .06 + 1.0 * lit, edge=4)
    for i in range(n, -1, -1):
        z = V.z + 2.2 + (d - 3.5) * i / n
        for sd in (-1, 1):
            x = sd * (w * .27); r = .20 if kind == 'palm' else .30; X, Y, s = V.xy(x, z); Yt = V.xy(x, z, h)[1]; g = lambda A, B, X=X, s=s, r=r: np.clip((.80 if sd < 0 else .62) * lit * (1.05 - .75 * np.abs((A - X) / (r * s) - (-.35)) ** 1.5), .04, 1); e.fill(arc(X + r * s * .7, Y, r * s * 1.7, r * s * .22, 0, 6.283, 20), .12, soft=max(2, r * s * .1))
            sway_ = [(X + sx * r * s * (1 + .06 * math.sin(k * 2.1)), Y + (Yt - Y) * k / 12) for sx, ks in ((-1, range(13)), (1, range(12, -1, -1))) for k in ks]; e.fill(sway_, g, (lambda A, B, X=X, s=s, r=r: B + 7 * np.sign(np.sin(B / max(3., .11 * s))) + 10 * ((A - X) / (r * s)) ** 2) if kind == 'palm' else (lambda A, B: A * .9 + B * .1), edge=3)
            if kind != 'palm': [e.fill([(X - k * r * s, y_), (X + k * r * s, y_), (X + k * r * s, y_ - g2 * s), (X - k * r * s, y_ - g2 * s)], .7 * lit, edge=3) for y_, g2, k in ((Y, .22, 1.45), (Yt + .5 * s, .20, 1.3), (Yt + .3 * s, .30, 1.6))]
    return e
def tentin(e, t=0., day=1., lamp=None, gap=(800, 1120, .8), view=None, y=1290, patch=True):  # inside a tent of woven cloth; gap: where its flap stands open (x, height, how wide 0 to 1); patch: daylight on the mats (never under words about a prophet or angels)
    ax, ay = 500, -260; an = np.arctan2(xx - ax, yy - ay); fold = np.sin(an * 46 + .3 * np.sin(yy / 300 + t * .7)); r = np.hypot(xx - ax, yy - ay); e.t = (.34 + .16 * day + .13 * fold + .03 * NZ).astype(np.float32); e.v = (r * .9 + 10 * fold).astype(np.float32); e.o[:] = 0
    for k in range(-7, 8): a = k * .1365; e.line([(ax, ay), (ax + 2300 * math.sin(a), ay + 2300 * math.cos(a))], 3, 150)
    x, h, w = gap; w = w * 210
    if w > 4: P = [(x, y - h), (x + w * 1.1 + 6 * math.sin(t), y + 6), (x - w, y + 6)]; (opening(e, P, view) if view else e.fill(P, .10 + .95 * day, edge=5)); e.fill([(x, y - h), (x + w * 1.1 + 6 * math.sin(t), y + 6), (x + w * 1.5, y + 6)], .72 * (.3 + .7 * day), lambda X, Y: X, edge=4)
    e.fill([(ax - 13, -9), (ax + 13, -9), (ax + 17, y + 20), (ax - 17, y + 20)], lambda X, Y: .5 - .3 * np.clip((X - ax) / 16, -1, 1), lambda X, Y: X, edge=4); e.fill([(-9, y), (W + 9, y + 4), (W + 9, Hh + 9), (-9, Hh + 9)], lambda X, Y: .40 + .22 * day + .09 * np.sign(np.sin(46 * np.log(np.maximum(Y - y + 60, 1)))) * (np.sin(9 * np.log(np.maximum(Y - y + 60, 1))) > -.2), lambda X, Y: Y + 3 * np.sin(X / 26) * np.sign(np.sin(23 * np.log(np.maximum(Y - y + 60, 1)))), edge=4)  # mats, side by side on the ground
    if day and w > 4 and patch: m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32([(x - w, y + 6), (x + w, y + 6), (x + w * .2 - 160, Hh), (x - w * 2.2 - 260, Hh)])], 255); m = cv2.GaussianBlur(m, (0, 0), 12).astype(np.float32) / 255; e.t = e.t + (.98 - e.t) * m * .6 * day; e.w = np.maximum(e.w, .4 * m * day)
    if lamp: lx, ly, lr, k = lamp; L = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * (lr * 1.6) ** 2)) * k * (1 + .04 * math.sin(t * 13) + .03 * math.sin(t * 7.3)); e.t = (e.t * (.30 + 1.2 * L)).astype(np.float32); e.w = np.maximum(e.w, .5 * L)
    return e
def wellup(e, r=210, x=540, y=560, day=1., t=0., ring=88):  # from the bottom of a well: stones all round, a small round piece of sky
    d = np.hypot(xx - x, yy - y); a = np.arctan2(yy - y, xx - x); n = np.log(np.maximum(d, 1) / r) / math.log(1.24); i = np.floor(n); q = a / 6.2832 * 13 + (i % 2) * .5; c = np.sin(np.floor(q) * 12.99 + i * 78.2) * .5; L = np.exp(-(d - r).clip(0) / 420) * day; e.t = np.clip((.62 + .22 * c) * (.10 + .95 * L) + .04 * NZ, .02, 1).astype(np.float32); e.v = (d * .9 + a * 40 * c).astype(np.float32)
    seam = np.minimum(np.abs(n - np.round(n)) * d * .21, np.abs(q - np.round(q)) * d * 6.2832 / 13); e.o = np.maximum(e.o, (np.clip(3.4 - seam, 0, 1) * 235 * (d > r)).astype(np.uint8)); s = E(1.); heaven(s, None, day, t, .5, stars=max(0, 1 - 1.5 * day)); m = d < r + 5 * NZ
    for k in ('t', 'v', 'o', 'w'): getattr(e, k)[m] = getattr(s, k)[m]
    return e
def welldown(e, x=540, y=900, r=330, sq=.42, day=1., wet=.6, t=0.):  # a stone well in the ground, seen from its edge
    e.fill(arc(x + 40, y + 40, r * 1.5, r * 1.5 * sq, 0, 6.283, 80), .2, soft=14); [e.fill(arc(x, y + o, r * k, r * k * sq, 0, 6.283, 90), t_ * day, lambda X, Y: np.hypot(X - x, (Y - y) / sq) * .9, edge=4) for k, o, t_ in ((1.36, 46, .42), (1.34, 0, .86))]
    for k in range(20): a = k / 20 * 6.283 + .1; e.line([(x + r * math.cos(a), y + r * sq * math.sin(a)), (x + 1.34 * r * math.cos(a), y + 1.34 * r * sq * math.sin(a))], 4)
    e.fill(arc(x, y, r, r * sq, 0, 6.283, 90), lambda X, Y: np.clip(.34 * day * (1 - (Y - y + r * sq) / (1.3 * r * sq)), .02, 1), lambda X, Y: Y, edge=5)
    if wet: e.fill(arc(x + r * .06, y + r * sq * .34, r * .62, r * .36 * sq, 0, 6.283, 60), lambda X, Y: .10 + wet * np.clip(np.sin(Y / 5 + 2 * np.sin(X / 40 + t * 1.5)), 0, 1), lambda X, Y: Y + 3 * np.sin(X / 30 + t * 2))
@functools.lru_cache(40)
def drywell(e, u, t):  # a dry well in the empty land, and far away a caravan going by
    h = lambda X, Z: dunes(X, Z, 5, 70, 2) * step(16, 60, Z); V = View(0, 4, 0, 0, 470, 1300); heaven(e, V, .9, t, .5, seed=18); land(e, V, h, sun=(-.6, .4, -.2), far=3000, haze=2500, tone=(.14, 1.)); stones(e, V, h, 40, 6); [stand(e, V, h, prop('camel'), -11 + 1.1 * u + 3.6 * i, 34 + .9 * i, 2.7, up=.05 * math.sin(t * 3 + i), lit=.7, sh=.3, edge=2) for i in range(5)]; welldown(e, 540, 940, 300, .42, .95, 0., t)
def granary(e, u, t):  # the storehouses of Egypt: heaps of grain and sacks down a long hall
    G = lambda X, Z: X * 0.; V = View(.3, 2.0, .3 * u, 0, 700, 1350); hall(e, V, 13, 26, 7, 'stone', 5, .85, door=(0, 2.6, 4.6), t=t, floor=.8)
    for j in range(6, 0, -1):  # none so near that words would lie on it
        for sx in (-1, 1): x, y, s = V.xy(sx * 2.7, 5.4 + 2.7 * j); P = [(x - 1.45 * s, y)] + [(x + 1.45 * s * a, y - 1.5 * s * (1 - abs(a) ** 1.6)) for a in np.linspace(-1, 1, 21)] + [(x + 1.45 * s, y)]; e.fill(P, lambda X, Y, x=x, s=s: np.clip(.98 - .34 * (X - x + s) / (2 * s), .2, 1.03), lambda X, Y, x=x, s=s: Y + .5 * np.abs(X - x) + 3 * np.sin(X * 1.3 + Y), edge=4); q = np.s_[max(0, int(y - 1.5 * s)):int(y), max(0, int(x - 1.4 * s)):max(0, int(x + 1.4 * s))]; e.w[q] = np.maximum(e.w[q], .30); stand(e, V, G, bag(), sx * 1.0, 4.9 + 2.7 * j, .8, lit=.95)
def bush(seed=0, alive=1., grapes=True, w=300, h=250):
    r = np.random.default_rng(seed); it = [(f'M{x:.0f} {h}Q{x + r.uniform(-30, 30):.0f} {h * .6:.0f} {x + r.uniform(-70, 70):.0f} {h * r.uniform(.1, .5):.0f}', .18, 6) for x in r.uniform(w * .3, w * .7, 6)]
    if alive > .1:
        it.append((f'e {w / 2} {h * .5} {w * .44} {h * .44}', .16))
        for _ in range(int(64 * alive)): a, q = r.uniform(0, 6.283), r.uniform(0, 1) ** .5; x, y, s, g = w / 2 + w * .47 * q * math.cos(a), h * .48 + h * .46 * q * math.sin(a), r.uniform(15, 27), r.uniform(0, 360); it.append((f'e {x:.0f} {y:.0f} {s:.0f} {s * .5:.0f} {g:.0f}', float(np.clip(.92 - .40 * (x / w) - .30 * (y / h) + r.uniform(-.14, .14), .2, 1))))
        if grapes and alive > .6:
            for _ in range(4): x, y = r.uniform(w * .2, w * .8), r.uniform(h * .45, h * .72); it += [(f'c {x + dx:.0f} {y + dy:.0f} 8', .10 + .18 * (dx < 0)) for dx, dy in ((-14, 0), (0, 0), (14, 0), (-7, 13), (8, 13), (0, 26))]
    else: it += [(f'M{x:.0f} {y:.0f}l{r.uniform(-40, 40):.0f} {r.uniform(-34, 10):.0f}', .12, 4) for x, y in zip(r.uniform(w * .2, w * .8, 16), r.uniform(h * .2, h * .8, 16))]
    return art(w, h, *it)
@functools.lru_cache(40)
def tree(seed=0, alive=1., h=600, w=460, fruit=False):
    r = np.random.default_rng(seed); it = []; T = []
    def go(x, y, a, l, th, k):
        x2, y2 = x + l * math.cos(a), y + l * math.sin(a); it.append((f'M{x:.0f} {y:.0f}Q{(x + x2) / 2 + r.uniform(-l, l) * .12:.0f} {(y + y2) / 2:.0f} {x2:.0f} {y2:.0f}', .24, th))
        if k == 0: T.append((x2, y2)); return
        for d in (-.55, .1, .6)[:3 if k > 1 else 2]: go(x2, y2, a + d + r.uniform(-.2, .2), l * r.uniform(.62, .80), max(3, th * .62), k - 1)
    go(w / 2, h, -math.pi / 2 + r.uniform(-.08, .08), h * .30, h * .055, 3)
    if alive > .05:
        for x, y in T:
            for _ in range(int(9 * alive)): a, q = r.uniform(0, 6.283), r.uniform(0, 44); X, Y, s = x + q * math.cos(a), y + q * math.sin(a), r.uniform(13, 24); it.append((f'e {X:.0f} {Y:.0f} {s:.0f} {s * .55:.0f} {r.uniform(0, 360):.0f}', float(np.clip(.95 - .45 * (X / w) - .20 * (Y / h) + r.uniform(-.14, .14), .2, 1))))
            if fruit: it.append((f'c {x + 6:.0f} {y + 26:.0f} 12', .5))
    return art(w, h, *it)
def fire(e, x, y, s, t, n=5, glow=1., logs=True):
    if logs: [put(e, art(300, 60, ('M0 22L280 0L300 24L16 60Z', .30), ('e 10 42 12 18', .6)), x + dx * s, y, k=s / 300, rot=r_, sh=0) for dx, r_ in ((-.18, -12), (.2, 14), (0, 0))]
    e.lamp(x, y - s * .5, s * 2.1, .9 * glow); r = np.random.default_rng(3)
    for i in sorted(range(n), key=lambda i: abs(i - (n - 1) / 2)): a = (i - (n - 1) / 2) / max(1, n); tongue(e, x + a * s * 1.0, y - .04 * s, s * (1.25 - 1.3 * abs(a)) * (1 + .10 * math.sin(t * (5 + i) + i * 2)), t * 1.3 + i * .7, i)
def crowd(e, V, h, n, x, z, seed=0, m=1.7, tone=(.2, .55), lit=1., up=None):  # people far away, from behind
    r = np.random.default_rng(seed); L = sorted(((r.uniform(*z), r.uniform(*x), i) for i in range(n)), reverse=True)
    for Z, X, i in L: p = person(i % 9, round(tone[0] + (tone[1] - tone[0]) * ((i * .618) % 1), 2)); stand(e, V, h, p, X, Z, m * (.94 + .12 * ((i * .37) % 1)) + (up(X, Z) if up else 0), lit=lit, sh=.3)
@functools.lru_cache(200)
def person(seed, tone): return folk(seed, tone)
def gulls(e, t, n=5, x=540, y=360, r=300, s=60, w=4, sp=.5):  # birds going round, far up
    for i in range(n):
        a = t * sp * (1 + .1 * i) + i * 6.283 / n; X, Y, k = x + r * (1 + .2 * math.sin(i * 3)) * math.cos(a), y + r * .32 * math.sin(a) + 40 * math.sin(i * 2.2), s * (1 + .25 * math.sin(a)) * (.8 + .1 * (i % 4)); f_ = .30 * math.sin(t * 5 + i * 1.7) * (math.sin(t * .8 + i) > 0); d = 1 if math.sin(a) > 0 else -1
        L = [(-1, -.30 - f_), (-.62, -.46 - f_ * .6), (-.2, -.10), (0, -.05), (.2, -.10), (.62, -.46 - f_ * .6), (1, -.30 - f_), (.6, -.26 - f_ * .4), (.22, .06), (.05, .16), (-.05, .16), (-.22, .06), (-.6, -.26 - f_ * .4)]; e.fill([(X + d * p * k, Y + q * k) for p, q in L], .06)
def dust(e, x, y, w, h, k, seed=0, tone=.98):  # a cloud of dust that hangs in the air
    if k <= .01: return
    r = np.random.default_rng(seed); m = np.zeros((Hh // 4, W // 4), np.float32)
    for _ in range(14): cv2.circle(m, (int((x + r.uniform(-.5, .5) * w) / 4), int((y - r.uniform(0, 1) * h) / 4)), int(r.uniform(.12, .28) * w / 4), 1., -1)
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), max(2, w * .03)), (W, Hh)) * k; e.t = e.t + (tone - e.t) * m * .85; e.v = np.where(m > .25, yy + 5 * np.sin(xx / 70 + yy / 40) + 3 * NZ, e.v).astype(np.float32); e.o = (e.o * (1 - m * .8)).astype(np.uint8)
def spears(e, V, L, m=3.4, lean=.0, dk=.10):  # spears held upright: (x, z)
    for x, z in sorted(L, key=lambda q: -q[1]):
        X, Y, s = V.xy(x, z, 0); l = lean(x, z) if callable(lean) else lean; yw = 1.1 * math.sin(x * 9 + z * 5) - .5 if callable(lean) else 0.; T = V.xy(x + m * math.sin(l) * math.cos(yw), z + m * math.sin(l) * math.sin(yw), m * math.cos(l))[:2]; w = max(1.2, .028 * s); e.fill([(X - w, Y), (T[0] - w, T[1]), (T[0] + w, T[1]), (X + w, Y)], dk, edge=0); d = np.array(T) - (X, Y); d = d / max(1e-6, np.hypot(*d)); p = (-d[1], d[0]); h = .34 * s * (.5 + .5 * abs(math.cos(l)) if callable(lean) else 1); e.fill([(T[0] + d[0] * h, T[1] + d[1] * h), (T[0] + p[0] * h * .24, T[1] + p[1] * h * .24), (T[0] - d[0] * h * .2, T[1] - d[1] * h * .2), (T[0] - p[0] * h * .24, T[1] - p[1] * h * .24)], .06, edge=0)
def mosque(e, x=0., up=1.5, lit=.85, hz=700, z=0., yaw=0.):  # the first mosque: palm trunks, a roof of branches
    V = View(x, up, z, yaw, hz, 1350); hall(e, V, 10, 24 - z, 3.6, 'palm', 5, lit, door=(0, 1.3, 2.6), t=f.t); return V
def pairs(e, V, L, m=.30, lit=.9):  # pairs of sandals: (x, z, turn)
    for X, Z, a in sorted(L, key=lambda q: -q[1]): x, y, k = V.xy(X, Z); put(e, flatsandals(), x, y, h=m * k * 1.6, rot=a, lit=lit, mid=True)
@functools.lru_cache(None)
def flatsandals(big_=False): s = ['M%d 8C%d 0 %d 20 %d 70C%d 110 %d 130 %d 176C%d 230 %d 236 %d 236C%d 236 %d 220 %d 176C%d 130 %d 110 %d 70C%d 20 %d 0 %d 8Z' % tuple(x + d for x in (50, 84, 92, 90, 84, 78, 82, 86, 74, 50, 26, 14, 18, 22, 16, 10, 8, 16, 50)) for d in (0, 112)]; return art(214, 240, (s[0], .46), (s[1], .46), *[(f'M{14 + d} 96L{50 + d} 44L{86 + d} 96', .12, 11) for d in (0, 112)], *[(f'M{24 + d} 190Q{50 + d} 204 {76 + d} 190', .2, 5) for d in (0, 112)])
def tongue(e, x, y, h, t, s=0, k=1., lit=1.):  # one flame of a big fire: three bent leaves inside one another
    a = .20 * math.sin(t * 2.6 + s * 1.9) + .10 * math.sin(t * 6.1 + s * 3.1); b = .16 * math.sin(t * 4.3 + s * 2.3); u = np.linspace(0, 1, 22); w = .21 + .04 * math.sin(s * 5.1)
    for j, (sc, tn, W_) in enumerate(((1., .70, .62), (.72, .90, .9), (.42, 1.05, 1.))):
        H_ = h * sc; c = x + H_ * (a * u ** 1.7 + b * np.sin(u * 5.2 + s) * u * .6); q = w * H_ * (1 - .10 * j) * np.sin(math.pi * np.clip(u, 0, 1) ** .62) * (1 - .35 * u); Y = y - H_ * u + 2 * j; P = np.vstack([np.column_stack([c - q, Y]), np.column_stack([c + q * .82, Y])[::-1]])
        e.fill(P, tn * lit, lambda A, B, c0=x: A + .22 * np.abs(A - c0) + 10 * np.sin(B / 60 + t * 5), edge=2 if j else 3); X0, Y0, X1, Y1 = max(0, int(P[:, 0].min())), max(0, int(P[:, 1].min())), min(W, int(P[:, 0].max()) + 2), min(Hh, int(P[:, 1].max()) + 2)
        if X1 > X0 and Y1 > Y0: m = np.zeros((Y1 - Y0, X1 - X0), np.uint8); cv2.fillPoly(m, [np.int32(P - (X0, Y0))], 255); g = e.w[Y0:Y1, X0:X1]; g[m > 0] = W_ * k
def pyre(e, x, y, w, h, t, n=13, seed=0, k=1., glow=1.):  # a fire as wide as w, its tallest flames in the middle; k: its heat (0: pale and cool)
    if glow: g = np.exp(-((xx - x) / (w * .9)) ** 2 - ((yy - y + h * .35) / (h * .95)) ** 2) * glow; e.t = (e.t + (1. - e.t) * g * .55).astype(np.float32); e.w = np.maximum(e.w, .62 * g * k)
    r = np.random.default_rng(seed); L = sorted(((i / max(1, n - 1) * 2 - 1) * .94 + r.uniform(-.05, .05) for i in range(n)), key=lambda a: abs(a))
    for i, a in enumerate(L): z = h * (1 - .62 * abs(a) ** 1.3) * r.uniform(.72, 1.04) * (1 + .07 * math.sin(t * (3 + i % 3) + i)); tongue(e, x + a * w / 2, y + 6 * r.uniform(0, 1), z, t * (1 + .08 * (i % 3)), i + seed * 7, k)
    for i in range(int(n * 1.6)): q = (t * r.uniform(.25, .5) + r.uniform(0, 1)) % 1; X, Y = x + w * .5 * r.uniform(-1, 1) * (1 - .3 * q) + 30 * math.sin(t * 2 + i), y - h * (.5 + 1.0 * q); e.fill(arc(X, Y, 4 * (1 - q) + 1, 6 * (1 - q) + 1, 0, 6.283, 8), 1.05 if i % 2 else .3, edge=1)
def blaze(e, y0, t, k=1., cool=0., h=1500.):  # fire everywhere; cool: its heat goes out of it
    for j, (n, sc, up) in enumerate(((9, 1., 330), (8, .8, 170), (9, .58, 0))):
        r = np.random.default_rng(j)
        for i in range(n): tongue(e, -60 + (W + 120) * (i + .5 * (j % 2) + r.uniform(-.15, .15)) / (n - 1), y0 - up, h * sc * r.uniform(.62, 1.05) * k, t * (1 + .06 * (i % 3)), i + 11 * j, 1 - cool, .74 + .13 * j)
def stones(e, V, h, n=46, seed=0, near=1.6, far=26., m=(.03, .13), lit=1., gap=0.):  # pebbles, so that the ground close by is sharp; gap: none so near the middle
    r = np.random.default_rng(90 + seed); L = sorted(((near + (far - near) * r.uniform(0, 1) ** 1.8, r.uniform(-1, 1), int(r.integers(4)), r.uniform(*m) ) for _ in range(n)), reverse=True)
    for z, a, k, s in L:
        X = V.x + a * z * .5 + math.sin(V.yaw) * z if hasattr(V, 'yaw') else V.x + a * z * .5
        if abs(X) < gap: continue
        stand(e, V, h, _peb(k), X, V.z + z, s, lit=lit, sh=.5, edge=2)
@functools.lru_cache(None)
def _peb(k): return art(160, 90, (['M6 84Q0 30 60 10Q130 0 154 84Z', 'M4 84L30 26L96 8L150 50L156 84Z', 'M10 84Q20 16 90 20Q150 30 150 84Z', 'M2 84L50 20L120 24L158 84Z'][k], .82), (['M96 12Q140 30 154 84L90 84Z', 'M96 8L150 50L156 84L84 84Z', 'M100 22Q150 40 150 84L96 84Z', 'M120 24L158 84L100 84Z'][k], .46))
def boathull(e, hole=0., t=0., tone=.46, view=None, y=700, h=150, x0=330, x1=745):  # inside a wooden boat; hole: how far one plank has come away
    c = lambda Y: (Y - 700) * .00016; Yb = yy - 90 * ((xx - 540) / 540) ** 2 * np.sign(yy - 500) * np.clip(np.abs(yy - 500) / 700, 0, 1); i = np.floor((Yb - y) / h); fr = (Yb - y) / h - i; e.t = (tone * (.55 + .6 * np.exp(-((xx - 540) / 620) ** 2)) + .05 * np.sin(i * 2.7) + .03 * NF).astype(np.float32); e.v = (Yb + 7 * np.sin(xx / 120 + i * 2) + 3 * NZ).astype(np.float32); e.o = np.maximum(e.o, ((np.minimum(fr, 1 - fr) * h < 2.6) * 230).astype(np.uint8))
    B_ = lambda X, k: y + k * h + 90 * ((X - 540) / 540) ** 2 * .25; P = [(X, B_(X, 0) + 4) for X in np.linspace(x0, x1, 12)] + [(X, B_(X, 1) - 4) for X in np.linspace(x1, x0, 12)]
    if hole > .02:
        opening(e, P, view or (lambda g: g.fill([(-9, -9), (W, -9), (W, Hh), (-9, Hh)], 1.))); L = np.exp(-((xx - 540) / 420) ** 2 - ((yy - y - 330) / 420) ** 2) * hole; e.t = np.where((yy > y + h) | (yy < y), e.t + .35 * L, e.t).astype(np.float32); q = hole; pl = art(int(x1 - x0), h - 8, (f'M0 0L{x1 - x0} 0L{x1 - x0} {h - 8}L0 {h - 8}Z', .66), *[(f'M10 {k * 30 + 24}L{x1 - x0 - 10} {k * 30 + 20}', .3, 3) for k in range(4)]); put(e, pl, (x0 + x1) / 2 + 60 * q, y + h / 2 + 620 * q ** 1.6, h=h - 8, rot=22 * q, mid=True, lit=.95)
    for k, X in enumerate((60, 300, 780, 1020)): e.fill([(X - 28, -9), (X + 28, -9), (X + 28 + (X - 540) * .02, Hh + 9), (X - 28 + (X - 540) * .02, Hh + 9)], lambda A, B, X=X: np.clip(.62 - .5 * (A - X + 20) / 60, .06, .8), lambda A, B: A, edge=5)

def kaaba(e, V, x, z, lit=1., y=0.):  # the house that Abraham built: a plain high cube of stone, cloth of striped stuff on it, its door above the ground
    a, b, h_ = 5.6, 5.0, 12.5; F_ = lambda P, t_, v, ed=4: quad(e, V, [(X, Z, y + u) for X, Z, u in P], t_, v, ed)
    if V.x < x - a: F_([(x - a, z, 0), (x - a, z + 2 * b, 0), (x - a, z + 2 * b, h_), (x - a, z, h_)], .74 * lit, lambda X, Y: X)
    if V.x > x + a: F_([(x + a, z, 0), (x + a, z + 2 * b, 0), (x + a, z + 2 * b, h_), (x + a, z, h_)], .26 * lit, lambda X, Y: X)
    X0, _, s = V.xy(x, z, y); F_([(x - a, z, 0), (x + a, z, 0), (x + a, z, h_), (x - a, z, h_)], lambda X, Y: (.46 + .10 * np.sign(np.sin((X - X0) / s * 5.2)) + .05 * np.sin((X - X0) / s * 2.1)) * lit, lambda X, Y: X + 3 * np.sin(Y / 40)); F_([(x - a - .15, z - .1, 0), (x + a + .15, z - .1, 0), (x + a + .15, z - .1, .5), (x - a - .15, z - .1, .5)], .85 * lit, lambda X, Y: Y, 3)
    F_([(x + 1.6, z - .02, 2.0), (x + 3.5, z - .02, 2.0), (x + 3.5, z - .02, 5.2), (x + 1.6, z - .02, 5.2)], .16 * lit, lambda X, Y: X, 4); F_([(x - a, z - .02, 8.6), (x + a, z - .02, 8.6), (x + a, z - .02, 9.5), (x - a, z - .02, 9.5)], .80 * lit, lambda X, Y: X * .7 + Y, 3); return e
def incave(e, view, gap=1., t=0., x=560, y=760, rx=300, ry=250, lit=.05, rock=True, tint=.45, seed=3, roll=0., patch=True):
    """from inside a cave: its mouth, and a boulder in front that leaves a gap (0 shut, 1 open); the light falls on the floor as far as the gap lets it (patch=False: not under words about a prophet)"""
    r = np.random.default_rng(seed); a = np.linspace(0, 6.283, 40)[:-1]; P = np.column_stack([x + rx * np.cos(a) * (1 + .10 * np.sin(3 * a + seed) + r.uniform(-.04, .04, 39)), y + ry * np.sin(a) * (1 + .09 * np.sin(2 * a + 1) + r.uniform(-.05, .05, 39))]); g = float(np.clip(gap, 0, 1))
    cavern(e, (x, y, 300, .0), t, lit); edge_ = np.maximum(0, np.hypot((xx - x) / rx, (yy - y) / ry) - 1) * min(rx, ry); G_ = g ** .6 if g > .004 else 0.; Lw = G_ * (.52 * np.exp(-edge_ / 120) + .42 * np.exp(-((1240 - yy).clip(0) / 260)) * np.exp(-((xx - x + 60) / 560) ** 2)); e.t = np.clip((.66 + .20 * (ROCKT - .97) + .07 * FACET) * (lit + Lw), .02, 1.).astype(np.float32); e.w = (tint * .8 * Lw).astype(np.float32); f_ = np.clip((yy - 1230) / 60, 0, 1); lx = x - 120; m = np.exp(-((xx - lx - (yy - 1230) * -.18) / (60 + 250 * g + (yy - 1230).clip(0) * .22)) ** 2) * f_ * g ** .5 * patch; e.t = np.clip(e.t + .75 * m, 0, 1.03).astype(np.float32); e.v = np.where(f_ > .5, yy + 9 * np.sin(xx / 70 + yy / 50), e.v).astype(np.float32); e.o = (e.o * (1 - .8 * f_)).astype(np.uint8); e.w = np.maximum(e.w, tint * m)
    if g > .004 or not rock:
        def both(q):
            view(q)
            if rock and g < .999: put(q, boulder(), x - 2.15 * rx * g, y + 10, h=2.5 * max(rx, ry), rot=-roll - 150 * g, mid=True, lit=.30, sh=0, edge=5)
        opening(e, P, both)
    return P
def rain(e, t, n=150, k=1., seed=0, slant=.22):
    r = np.random.default_rng(seed)
    for i in range(n): x, z, l = r.uniform(-300, W + 60), r.uniform(0, 1), r.uniform(50, 130); y = (z * 2300 + t * (1500 + 500 * (i % 3))) % 2300 - 200; e.fill([(x + slant * y, y), (x + slant * y + 3, y), (x + slant * (y + l) + 2, y + l), (x + slant * (y + l), y + l)], .98 if i % 3 else .12, edge=0) if k > r.uniform(0, 1) else None
def lay(e, p, x, y, h, rot=0., sq=.36, lit=1., wash_=0.):  # a thing that lies on the ground seen from the side: turned first, then pressed flat by the look along the floor
    k = h / p.h; L = p.at(0, 0, k, rot, False); A = np.vstack([q for P, _, _ in L for q in P]); x0, x1 = A[:, 0].min(), A[:, 0].max(); M = np.array([1., sq]); e.fill(np.vstack(L[0][0]) * M + (x + 9, y + 12), .10 * lit + .02, soft=8)
    for i, (P, tn, wd) in enumerate(L):
        for q in P:
            q = np.asarray(q, float) * M + (x, y)
            if wd: e.line(q, max(2, round(wd * .8)), int(255 * (1 - tn * .75)))
            else: e.fill(q, lambda X, Y, tn=tn: (tn * lit * (1.10 - .32 * np.clip((X - x - x0) / (x1 - x0), 0, 1))).astype(np.float32), lambda X, Y: Y + .18 * X + 9 * np.sin(X / 44), edge=4)
def crest(V, h, X, z0, z1):  # how far away the skyline is over X, so that somebody can stand on it
    Z = np.linspace(z0, z1, 60, dtype=np.float32); q = (h(np.full_like(Z, X)[None], Z[None])[0] - V.y) / (Z - V.z); return float(Z[int(np.argmax(q))])
def brook(e, V, w=1., far=70, lit=1.):  # a straight stream down the middle: sky in it, small waves that shrink with the distance, dark wet banks
    def look(X, Y): Z = V.y * V.f / np.maximum(Y - V.hz, 1.5); x = (X - V.xy(0, V.z + 9)[0]) * Z / V.f; k = np.clip(1.4 - Z / 26, 0, 1); a = np.sin(Z * 5.2 + 1.7 * np.sin(x * 3.1 + f.t * .9) + f.t * 1.7) * np.sin(x * 4.3 - Z * 1.9 + 1.3 * np.sin(Z * .8)); return np.clip((.80 - .30 * np.clip(np.abs(x) / w, 0, 1) ** 4 - .42 * k * np.clip(a - .25, 0, 1) - .10 * k * np.clip(-a, 0, 1)) * lit, .05, 1)
    quad(e, V, [(-1.16 * w, V.z + .6, 0), (1.16 * w, V.z + .6, 0), (1.16 * w, far, 0), (-1.16 * w, far, 0)], .30 * lit, lambda X, Y: Y + 5 * np.sin(X / 19), 0); quad(e, V, [(-w, V.z + .6, 0), (w, V.z + .6, 0), (w, far, 0), (-w, far, 0)], look, lambda X, Y: Y, 3)
def garden(e, V, alive=lambda X, Z: 1., day=1., tone=(.22, 1.), lit=1., far=46, river=True, seed=0, sway=True, fruit=True, near=3.2):  # two gardens of grapes, palms round them, a river between; alive(X, Z): 1 green to 0 burnt
    flat(e, V, tone=tone, peb=20)
    if river: brook(e, V, 1.0, far + 30, lit)
    L = [(z, x, 'b') for z in np.arange(V.z + near, far, 2.3) for x in (-2.7, 2.7, -4.9, 4.9, -7.1, 7.1)] + [(z, x, 'p') for z in np.arange(V.z + near + 3.8, far + 14, 5.2) for x in (-10.5, 10.5)]
    for z, x, k in sorted(L, reverse=True):
        a = round(float(np.clip(alive(x, z), 0, 1)) * 8) / 8; i = int(z * 7 + x * 3 + seed) % 7; X, Y, s = V.xy(x, z)
        if not (-300 < X < W + 300): continue
        if k == 'p': (palm(e, X, Y, 8.5 * s, f.t, .10 + .1 * (1 - lit), i) if a > .4 else put(e, tree(i, 0.), X, Y, h=6 * s, lit=lit, sh=.3))
        else: [e.line([(X + d * .85 * s, Y), (X + d * .85 * s, Y - 1.15 * s)], max(2, round(.06 * s))) for d in (-1, 1)] if a < .5 else None; put(e, bush(i, a, fruit and a > .6), X, Y, h=(1.55 if a > .1 else .8) * s, lit=lit * (.45 + .55 * min(1, a + .2)), sh=.35, edge=2)
def gate(e, V, z=6., open_=.0, lit=1., wide=2.4, h=2.3, view=None):  # a mud wall across the way, and a wooden gate in it
    for d in (-1, 1): quad(e, V, [(d * wide / 2, z, 0), (d * 14, z, 0), (d * 14, z, h), (d * wide / 2, z, h)], .80 * lit, lambda X, Y: Y + 4 * np.sin(X / 60), 4); quad(e, V, [(d * (wide / 2 + .5), z - .1, 0), (d * wide / 2, z - .1, 0), (d * wide / 2, z - .1, h + .5), (d * (wide / 2 + .5), z - .1, h + .5)], .62 * lit, lambda X, Y: X, 5)
    a = 1.45 * open_; w = wide / 2
    for d in (-1, 1): P = [(d * w, z, .06), (d * (w - w * math.cos(a)), z + w * math.sin(a), .06), (d * (w - w * math.cos(a)), z + w * math.sin(a), h - .1), (d * w, z, h - .1)]; quad(e, V, P, .42 * lit, lambda X, Y: X, 5); [quad(e, V, [(P[0][0] * .999, P[0][1] - .02, u), (P[1][0], P[1][1] - .02, u), (P[1][0], P[1][1] - .02, u + .14), (P[0][0] * .999, P[0][1] - .02, u + .14)], .26 * lit, None, 3) for u in (.4, 1.6)]
def ruins(e, V, seed=3, lit=1., n=22, grass=0., near=9, tall=1.):  # a dead town: walls that end in the air, roofs lying under them
    r = np.random.default_rng(seed); L = [(near + 52 * r.uniform(0, 1), r.uniform(-1, 1), r.uniform(3, 6), r.uniform(1.2, 3.8) * tall, r.uniform(0, 1), i) for i in range(n)]
    for z, a, w, h, q, i in sorted(L, reverse=True):
        x = a * (4 + z * .42) + (2.6 if a > 0 else -2.6) - w / 2; r2 = np.random.default_rng(i); n_ = 7; hs = [max(.3, h * (1 - .8 * abs((t + .5) / n_ - q) ** 1.1) + r2.uniform(-.4, .4)) for t in range(n_)]; top_ = [p for t in range(n_) for p in ((x + w * t / n_, z, hs[t]), (x + w * (t + 1) / n_, z, hs[t] + r2.uniform(-.12, .12)))]; quad(e, V, [(x, z, 0), *top_, (x + w, z, 0)], .78 * lit, lambda X, Y: Y + 3 * np.sin(X / 40), 4)
        for j in range(int(7 * min(1, 14 / z))):
            u, v = r2.uniform(.05, .85), r2.uniform(.2, h * .5); [e.line([V.xy(x + w * u + d, z - .01, v + g)[:2], V.xy(x + w * u + d + .42, z - .01, v + g)[:2]], 2, 170) for d, g in ((0, 0), (.2, .2), (-.1, -.2))]
        quad(e, V, [(x + w, z, 0), top_[-1], (x + w, z + 2.4, r2.uniform(.4, 1.6)), (x + w, z + 2.4, 0)] if x < 0 else [(x, z, 0), top_[0], (x, z + 2.4, r2.uniform(.4, 1.6)), (x, z + 2.4, 0)], .36 * lit, lambda X, Y: X, 4)
        if i % 2 == 0 and h > 1.7: X, Y, s = V.xy(x + w * q, z); m = min(.62 * h, 2.); e.fill([(X - .42 * s, Y), (X - .42 * s, Y - m * s), (X + .42 * s, Y - m * s), (X + .42 * s, Y)], .07, edge=4)
        for j in range(5): stand(e, V, lambda X, Z: X * 0., chunk((i + j) % 5), x + r2.uniform(-.5, w + .5), z - r2.uniform(.2, 1.4), r2.uniform(.2, .6), rot=r2.uniform(-25, 25), lit=.95 * lit, sh=.4, edge=2)
        for j in range(3): X, Y, s = V.xy(x + w * r2.uniform(0, 1), z - 1.2); A = r2.uniform(-.5, .5); e.fill([(X - 1.2 * s, Y - A * .4 * s), (X + 1.2 * s, Y + A * .4 * s), (X + 1.2 * s, Y + A * .4 * s - .12 * s), (X - 1.2 * s, Y - A * .4 * s - .12 * s)], .34 * lit, edge=2)
        if grass > .05:
            for j in range(9): X, Y, s = V.xy(x + w * r2.uniform(-.2, 1.2), z - r2.uniform(.1, 1.6)); [e.line([(X, Y), (X + d * .1 * s + 4 * math.sin(f.t * 2 + j), Y - grass * r2.uniform(.25, .6) * s)], 3) for d in (-1, 0, 1)]
def sunk(e, Y, draw):  # draw something that goes down behind the near edge of a hole: nothing of it shows below the line Y
    Y = int(np.clip(Y, 0, Hh)); K = [a[Y:].copy() for a in (e.t, e.o, e.v, e.w)]; draw()
    for a, b in zip((e.t, e.o, e.v, e.w), K): a[Y:] = b
def tiles(e, tone=.72, light=(300, 500, 800), n=3, seed=5, sq=1.):  # a floor of big flat stones from above
    r = np.random.default_rng(seed); w = W / n; e.v = (yy + 3 * NZ).astype(np.float32); j = 0
    for row in range(int(Hh / (w * sq)) + 2):
        o = -(w * .5) * (row % 2)
        for c in range(n + 2): x0, y0 = o + c * w, row * w * sq; t = tone + r.uniform(-.09, .09); a = r.uniform(-.5, .5); g = 5; e.fill([(x0 + g, y0 + g), (x0 + w - g, y0 + g + r.uniform(-3, 3)), (x0 + w - g, y0 + w * sq - g), (x0 + g, y0 + w * sq - g + r.uniform(-3, 3))], t, lambda X, Y, a=a: Y + X * a * .3 + 5 * np.sin(X / 70 + a * 9), edge=4)
    lx, ly, R = light; e.t = np.clip(e.t * (.42 + .75 * np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * R * R))) - .10 * (NZ > .75), .02, 1.03).astype(np.float32)
def shelves(e, rows, glow=(880, 700, 420), seed=6):  # rows of old books; their names are worn away
    r = np.random.default_rng(seed); gx, gy, gr = glow
    for y in rows:
        x = 20
        while x < 1060:
            w, h = r.uniform(62, 118), r.uniform(250, 340); t = r.uniform(.24, .62); a = 0 if r.uniform() < .85 else r.uniform(18, 34); x0 = x; x += w + 4 + a; T = lambda u_, v: (x0 + u_ + a * v / h, y - v); g = .55 + .6 * math.exp(-((x0 - gx) / gr) ** 2 - ((y - gy) / (gr * 1.24)) ** 2)
            e.fill([T(0, 0), T(0, h), T(w * .5, h + 9), T(w, h), T(w, 0)], lambda X, Y, t=t, g=g, x0=x0, w=w: t * g * (1 - .45 * np.abs((X - x0) / w * 2 - 1) ** 3), lambda X, Y: X, edge=4)
            for v in (.12, .20, .80, .88): e.line([T(0, h * v), T(w, h * v)], 4, 200)
            e.fill([T(w * .16, h * .42), T(w * .16, h * .62), T(w * .84, h * .62), T(w * .84, h * .42)], .80 * g, lambda X, Y: Y + 9 * np.sin(X / 9 + x0), edge=2); [e.fill(arc(*T(w * r.uniform(.2, .8), h * r.uniform(.44, .6)), r.uniform(6, 15), r.uniform(4, 9), 0, 6.283, 9), .5 * g, edge=0) for _ in range(4)]
        e.fill([(-9, y), (W + 9, y), (W + 9, y + 44), (-9, y + 44)], .46, lambda X, Y: Y, edge=5)
def oldmap(e, k=1., box=(60, 260, 1020, 1300)):  # a sheet of old paper on a table, for maps that name no real place
    x0, y0, x1, y1 = box; boards(e, .40, (300, 500, 900)); r = np.random.default_rng(7); T = [(x0 + (x1 - x0) * t, y0 + r.uniform(-5, 5)) for t in np.linspace(0, 1, 14)] + [(x1 + r.uniform(-5, 5), y0 + (y1 - y0) * t) for t in np.linspace(0, 1, 14)] + [(x0 + (x1 - x0) * t, y1 + r.uniform(-5, 5)) for t in np.linspace(1, 0, 14)] + [(x0 + r.uniform(-5, 5), y0 + (y1 - y0) * t) for t in np.linspace(1, 0, 14)]
    e.fill([(x + 16, y + 20) for x, y in T], .1, soft=14); e.fill(T, lambda X, Y: .97 - .07 * (np.sin(X / 83 + 2 * np.sin(Y / 71)) > .9) - .10 * np.clip(np.maximum(np.abs(X - (x0 + x1) / 2) / (x1 - x0), np.abs(Y - (y0 + y1) / 2) / (y1 - y0)) * 2 - .86, 0, 1) * 5, lambda X, Y: Y + 6 * np.sin(X / 90), edge=5)
def seachart(e, box=(60, 260, 1020, 1300), names=False):  # an old chart: two shores, and the sea between them
    oldmap(e, 1., box); x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; A_ = curve([(x0 + 4, y0 + 4), (x0 + .22 * w, y0 + 4), (x0 + .16 * w, y0 + .2 * h), (x0 + .25 * w, y0 + .36 * h), (x0 + .19 * w, y0 + .54 * h), (x0 + .29 * w, y0 + .70 * h), (x0 + .21 * w, y0 + .86 * h), (x0 + .26 * w, y1 - 4), (x0 + 4, y1 - 4)], 120); B_ = curve([(x1 - 4, y0 + 4), (x1 - .22 * w, y0 + 4), (x1 - .28 * w, y0 + .16 * h), (x1 - .18 * w, y0 + .33 * h), (x1 - .26 * w, y0 + .5 * h), (x1 - .16 * w, y0 + .68 * h), (x1 - .25 * w, y0 + .84 * h), (x1 - .2 * w, y1 - 4), (x1 - 4, y1 - 4)], 120)
    A_, B_ = [np.clip(np.array(q), (x0 + 5, y0 + 6), (x1 - 5, y1 - 6)) for q in (A_, B_)]
    for y in range(int(y0 + 40), int(y1 - 20), 52): L = [(x, y + 7 * math.sin(x / 26 + y + f.t * .8)) for x in np.linspace(x0 + .32 * w, x1 - .30 * w, 60)]; [e.line(L[i:i + 7], 3, 120) for i in range(int(y) % 3 * 3, 58, 14)]
    for P in (A_, B_): e.fill(P, .74, lambda X, Y: X * .5 + Y + 8 * np.sin(X / 40), edge=5); C = np.array(P); c = C.mean(0); [e.line(C + (C - c) / np.hypot(*(C - c).T)[:, None] * d, 2, 150 - 3 * d) for d in (10, 20, 32)]
    for x, y in ((.07, .2), (.13, .45), (.08, .75), (.9, .24), (.88, .6), (.93, .8)): X, Y = x0 + x * w, y0 + y * h; e.fill([(X - 34, Y), (X - 6, Y - 48), (X + 8, Y - 30), (X + 22, Y - 52), (X + 46, Y)], .5, lambda X, Y: X + Y, edge=3)
    return (x0 + .25 * w, y0 + .36 * h), (x1 - .26 * w, y0 + .5 * h)
def greathall(e, up=2.6, z=0., hz=560, day=.8, door=0., t=0., view=None, throne=False, w=12., d=26., h=7.5):  # the hall of a king, stone pillars, one great door or a throne at its far end
    V = View(0, up, z, 0, hz, 1300); hall(e, V, w, d - z, h, 'stone', 4, day, door=(0, max(.05, 3.4 * door), 5.2) if not throne else (0, .02, .02), t=t, floor=.78, view=view if door > .03 else None)
    if not throne:
        for s in (-1, 1): a = 1.35 * door; x = s * 1.7; x2, z2 = x - s * 1.7 * math.cos(a), d - .1 - 1.7 * math.sin(a); quad(e, V, [(x, d - .1, 0), (x2, z2, 0), (x2, z2, 5.2), (x, d - .1, 5.2)], .34 * day, lambda X, Y: X, 5); [quad(e, V, [(x, d - .12, q), (x2, z2 - .02, q), (x2, z2 - .02, q + .2), (x, d - .12, q + .2)], .62 * day, None, 3) for q in (.8, 2.6, 4.3)]
    else:
        for i in range(3): W_ = 3.4 - .6 * i; quad(e, V, [(-W_, d - 5 + .6 * i, .3 * i), (W_, d - 5 + .6 * i, .3 * i), (W_, d - 5 + .6 * i, .3 * i + .3), (-W_, d - 5 + .6 * i, .3 * i + .3)], .5 * day, lambda X, Y: Y, 4); quad(e, V, [(-W_, d - 5 + .6 * i, .3 * i + .3), (W_, d - 5 + .6 * i, .3 * i + .3), (W_, d - 3.4, .3 * i + .3), (-W_, d - 3.4, .3 * i + .3)], .86 * day, lambda X, Y: Y, 3)
        stand(e, V, lambda X, Z: X * 0, prop('throne'), 0, d - 3.6, 3.6, up=.9, lit=day * 1.1, sh=.4)
    return V
def doorview(y=765, seed=72):  # what stands outside the great door at the end of a hall: sky, houses, palms; y: where the ground is seen in the opening
    def g_(g): heaven(g, None, .95, f.t, .5, seed=seed); g.fill([(-9, y - 62), (W + 9, y - 66), (W + 9, Hh), (-9, Hh)], .80, lambda X, Y: Y + 3 * np.sin(X / 40), edge=3); [put(g, house(i), x, y - 34 + 8 * i, h=h, lit=.9, edge=2) for i, x, h in ((1, 604, 96), (2, 520, 80))]; [palm(g, x, y - 22, h, f.t, .10, i) for i, (x, h) in enumerate(((566, 190), (486, 150)))]
    return g_
def seaview(e, x=0., up=3., hz=700, day=.9, h=1.0, L=30, clouds=.45, seed=3, sun=None, glint=None, wind=.4, foam=.0, tone=(.10, .92)):
    V = View(x, up, 0, 0, hz); blank(heaven(e, V, day, f.t, clouds, seed=seed, sun=sun)); sea(e, V, f.t, 0, h, L, far=5000, haze=3000, tone=tone, glint=glint, foam=foam); return V, (lambda X, Z: swell(X, Z, f.t, h, L, wind))
def cord(e, P, w=9):  # a cord that lies on something
    e.line([(x + 8, y + 12) for x, y in P], w + 3, 70); e.line(P, w + 5); C = np.array(P, float); e.fill(np.vstack([C + (0, -w * .5), (C + (0, w * .5))[::-1]]), .9, lambda X, Y: X * .8 + Y, edge=0)
def trunk(e, x=540, r=105, y1=1240, lit=1., top=-30, light=None):  # one palm trunk that holds up the roof, close by; light: how bright it is at a height
    e.fill(arc(x + r * 1.1, y1 + 4, r * 2.2, r * .30, 0, 6.283, 30), .12, soft=16); q = np.linspace(y1, top, 40); w = lambda y: r * (1 + .035 * np.sin(y / 31.) + .16 * np.exp(-(y1 - y) / 60.)); g = lambda A, B: np.clip((.86 * lit if light is None else light(A, B)) * (1.06 - .74 * np.abs((A - x) / r + .35) ** 1.6), .04, 1.03)
    e.fill([(x - w(y), y) for y in q] + [(x + w(y), y) for y in q[::-1]], g, lambda A, B: B + 26 * ((A - x) / r) ** 2 + 3 * np.sin(A / 9), edge=6)
    for i, y in enumerate(np.arange(top + 20, y1 - 30, 58)): o = r * .36 * (i % 2); [e.line([(a - r * .34, y - 16), (a - r * .05, y + 24 + 5 * math.sin(i * 3 + j)), (a + r * .30, y - 14)], 4, 190) for j, a in enumerate((x - r * .72 + o, x - r * .02 + o, x + r * .62 + o)) if abs(a - x) < r * .72]
def coils(e, x, r, L, w=34, lit=1., part='front'):  # turns of thick rope round a post: (height, how much wider than the post, how round the ring looks); draw 'back' before the post, 'front' after it
    for y, a, b in L:
        q = np.linspace(0, math.pi, 34) if part == 'front' else np.linspace(math.pi, 2 * math.pi, 34); P = np.column_stack([x + (r + a) * np.cos(q), y + b * np.sin(q)]); e.fill(np.vstack([P, (P + (0, w))[::-1]]), lambda A, B: np.clip(lit * (.98 - .5 * np.clip((A - x + r * .5) / (r * 1.6), 0, 1)), .05, 1), lambda A, B, y=y: B * .9 + A * 1.5 + 5 * np.sin(A / 9), edge=5)
def ropeknot(e, x, y, k=1., lit=1., end=150):  # the knot, and its loose end; k: how tight
    P = curve([(x + 20, y + 20), (x + 60, y + 70), (x + 30, y + end * .7), (x + 56, y + end), (x + 40, y + end + 30)], 40, False); e.line([(a + 7, b + 6) for a, b in P], 30, 90); e.line(P, 30); n = np.array(P); e.fill(np.vstack([n + (-11, 0), (n + (11, 0))[::-1]]), .84 * lit, lambda A, B: B * .9 + A * 1.5, edge=0)
    for S_ in ([(-104, 12), (-64, -22), (-10, -26), (34, 4), (30, 44), (-12, 52), (-48, 30), (-44, -4), (4, -44), (60, -46), (108, -14)], [(-100, 52), (-50, 62), (0, 30), (40, -14), (84, 24), (110, 34)]): n = np.array(curve([(x + a * .8, y + b * .8 + 8) for a, b in S_], 70, False)); t = np.gradient(n, axis=0); t = np.column_stack([-t[:, 1], t[:, 0]]) / np.maximum(1e-6, np.hypot(t[:, 0], t[:, 1]))[:, None] * 13; [e.fill(np.vstack([n[i:j] + t[i:j], (n[i:j] - t[i:j])[::-1]]), .94 * lit, lambda A, B: B * .9 + A * 1.5, edge=0) or [e.line(n[i:j] + o * t[i:j], 5) for o in (-1, 1)] for i, j in ((0, 25), (23, 48), (46, 70))]
def kaabanow(e, V, x, z, lit=1., y=0.):  # the same house today: black cloth, a plain bright band round it, a bright door above the ground
    a, b, h_ = 5.6, 5.0, 12.5; F_ = lambda P, t_, v, ed=4: quad(e, V, [(X, Z, y + u) for X, Z, u in P], t_, v, ed)
    F_([(x - a, z, h_), (x + a, z, h_), (x + a, z + 2 * b, h_), (x - a, z + 2 * b, h_)], .90 * lit, lambda X, Y: Y, 4)
    F_([(x - a, z, 0), (x + a, z, 0), (x + a, z, h_), (x - a, z, h_)], .13 * lit, lambda X, Y: X, 4); F_([(x - a, z - .02, 8.4), (x + a, z - .02, 8.4), (x + a, z - .02, 9.4), (x - a, z - .02, 9.4)], .86 * lit, lambda X, Y: X * .5 + Y, 3)
    F_([(x - a - .2, z - .25, 0), (x + a + .2, z - .25, 0), (x + a + .2, z - .1, .7), (x - a - .2, z - .1, .7)], .88 * lit, lambda X, Y: Y, 3); F_([(x + 2.0, z - .02, 2.2), (x + 3.9, z - .02, 2.2), (x + 3.9, z - .02, 5.3), (x + 2.0, z - .02, 5.3)], .82 * lit, lambda X, Y: X, 4); return e
def closer(e, g, z, x, y, dx=0., dy=0.):  # a whole picture g, taken closer: z times, the point x, y goes to the middle (dx, dy: beside it); the lines keep their thickness
    M = np.array([[z, 0, np.clip(W / 2 - z * x + dx, W - z * W, 0)], [0, z, np.clip(Hh / 2 - z * y + dy, Hh - z * Hh, 0)]], f32)  # never beyond the edge of the picture
    for a in ('t', 'v', 'o', 'w'): q = getattr(g, a); setattr(e, a, cv2.warpAffine(q, M, (W, Hh), flags=cv2.INTER_NEAREST if a == 'v' else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    e.v = (e.v * z).astype(np.float32); return e
def bigdoor(e, x, y, w, h, a=0., view=None, lit=1.):  # a rich man's double door in a wall, carved with stars; a: how far it stands open; view: what is behind it
    e.fill([(x - w / 2 - 74, y), (x - w / 2 - 74, y - h - 84), (x + w / 2 + 74, y - h - 84), (x + w / 2 + 74, y)], .74 * lit, lambda X, Y: X, edge=6); e.fill([(x - w / 2 - 40, y), (x - w / 2 - 40, y - h - 48), (x + w / 2 + 40, y - h - 48), (x + w / 2 + 40, y)], .50 * lit, lambda X, Y: Y, edge=4); [e.fill(arc(x + (i - 5) * w / 11.5, y - h - 66, 9, 9, 0, 6.283, 12), .26, edge=3) for i in range(11)]
    D = [(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)]; opening(e, D, view) if view and a > .01 else e.fill(D, .05, edge=4); c = math.cos(1.42 * a); s_ = .10 * math.sin(1.42 * a)
    for d in (-1, 1):
        T = lambda p, q: (x + d * w / 2 * (1 - (1 - p) * c), y - h * q - (q - .5) * -2 * h * s_ * (1 - p) * .5)  # p: 0 the middle, 1 the hinge; q: height
        L = (.46 if d < 0 else .40) * lit * (1 - .25 * a); e.fill([T(1, 0), T(1, 1), T(0, 1), T(0, 0)], L, lambda X, Y: X, edge=6)
        if c > .12:
            for j in range(4):
                q0, q1 = .035 + .24 * j, .235 + .24 * j; e.fill([T(.92, q0), T(.92, q1), T(.08, q1), T(.08, q0)], L * 1.35, lambda X, Y: Y, edge=4); m = ((q0 + q1) / 2); A = np.linspace(0, 6.283, 17); rx = .30; ry = rx * w / 2 / h; e.fill([T(.5 + (rx if i % 2 == 0 else rx * .62) * math.cos(t), m + (ry if i % 2 == 0 else ry * .62) * math.sin(t)) for i, t in enumerate(A[:-1])], L * .62, lambda X, Y: X + Y, edge=4); e.fill([T(.5 + rx * .3 * math.cos(t), m + ry * .3 * math.sin(t)) for t in A], L * 1.7, edge=3)
            p = T(.10, .47); e.fill(arc(p[0] + d * 6, p[1], 17 * max(.3, c), 24, 0, 6.283, 20), .92 * lit, edge=4); e.fill(arc(p[0] + d * 6, p[1] + 4, 9 * max(.3, c), 14, 0, 6.283, 16), L, edge=3)
def door_(e, x, y, w, h, a=0., view=None, lit=1., left=True, frame=.42):  # a plain plank door in a wall; it opens inwards
    e.fill([(x - w / 2 - 34, y), (x - w / 2 - 34, y - h - 40), (x + w / 2 + 34, y - h - 40), (x + w / 2 + 34, y)], frame * lit, lambda X, Y: X, edge=6); D = [(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)]; opening(e, D, view) if view and a > .01 else e.fill(D, .06, edge=4)
    c = math.cos(1.36 * a); s_ = 34 * math.sin(1.36 * a); s = -1 if left else 1; h0, h1 = x + s * w / 2, x + s * w / 2 - s * w * c; T = lambda p, q: (h0 + (h1 - h0) * p, y - h * q + (q - .5) * 2 * s_ * p)
    e.fill([T(0, 0), T(0, 1), T(1, 1), T(1, 0)], .50 * lit * (1 - .3 * a), lambda X, Y: X, edge=6); [e.line([T(p, 0), T(p, 1)], 3) for p in (.2, .4, .6, .8)]; [e.fill([T(.02, q), T(.02, q + .05), T(.98, q + .05), T(.98, q)], .34 * lit, edge=4) for q in (.16, .76)]; p = T(.86, .46); c > .2 and e.fill(arc(p[0], p[1], 15, 19, 0, 6.283, 18), .14, edge=4); return D
def step_(e, x, y, w, lit=1.): e.fill([(x - w / 2 + 24, y), (x + w / 2 - 24, y), (x + w / 2, y + 48), (x - w / 2, y + 48)], .90 * lit, lambda X, Y: Y, edge=5); e.fill([(x - w / 2, y + 48), (x + w / 2, y + 48), (x + w / 2, y + 82), (x - w / 2, y + 82)], .50 * lit, lambda X, Y: Y, edge=5)
def coursed(e, y0, y1, row=112, seed=3, lit=1., dark=.0, x0=-40, x1=W + 40):  # a wall of rough stones without mortar, seen from the front
    r = np.random.default_rng(seed); e.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .10 * lit, edge=0)
    for j in range(int((y1 - y0) / row) + 1):
        y, x = y1 - row * j, x0 - 90 * (j % 2)
        while x < x1:
            w = r.uniform(.9, 2.1) * row; P = [(x + 5 + r.uniform(0, 8), y - 5), (x + 5, y - row + 7 + r.uniform(0, 9)), (x + w - 6 - r.uniform(0, 8), y - row + 6 + r.uniform(0, 9)), (x + w - 5, y - 6 - r.uniform(0, 6))]; q = r.uniform(.60, .88) * lit; o = r.uniform(-.2, .2)
            y > y0 and (e.fill(P, lambda A, B, q=q, y=y: q * (1.06 - .24 * np.clip((B - y + row) / row, 0, 1)), lambda X, Y, o=o: Y + o * X + 4 * np.sin(X / 37), edge=4)); x += w
def cook(e, x, y, h, lid=False, glow=1., steam=1., logs=True):  # a pot on three stones over a small fire; y: the ground under it
    fire(e, x, y, h * .62, f.t, 4, glow, logs); [put(e, chunk(i), x + d * h, y + 10, h=.24 * h, lit=.8) for i, d in enumerate((-.44, .44))]; put(e, cookpot(lid), x, y - .20 * h, h=h * .86, sh=0, lit=.95); put(e, chunk(3), x + .04 * h, y + 26, h=.20 * h, lit=.9)
    steam > 0 and [e.fill(arc(x + 30 * i + 22 * math.sin(q * 5 + f.t * 1.3 + i), y - h * (1.06 + .9 * q), h * (.05 + .10 * q), h * .06, 0, 6.283, 14), .97, soft=8 + 12 * q) for i in (-1, 0, 1) for q in [((f.t * .34 + .37 * i) % 1)] if steam * (1 - q) > .25]
def oillamp(e, x, y, s, bend=0., glow=1., r=420, flick=0.):  # a clay lamp; bend: how far its flame leans, -1 to 1
    put(e, art(300, 130, ('M10 60Q40 10 140 14Q220 18 288 52L290 70Q220 78 200 104Q150 128 96 122Q20 112 10 60Z', .50), ('e 120 34 40 11', .16), ('M4 50Q-16 90 26 96', .2, 9), ('M286 50L296 48L298 66L286 68Z', .2)), x, y, h=.62 * s, sh=.4); fx, fy = x + .68 * s, y - .40 * s; L = s * (1.05 + .05 * flick); q = np.linspace(0, 1, 16); mid = np.column_stack([fx + bend * L * .9 * q ** 1.8, fy - L * q * (1 - .30 * abs(bend) * q)]); w = .20 * s * np.sin(np.pi * np.clip(q, 0, 1) ** .62) ** .9 + .5; d = np.gradient(mid, axis=0); d /= np.hypot(d[:, 0], d[:, 1])[:, None]; n = np.column_stack([-d[:, 1], d[:, 0]])
    m = mid[6]; g = np.exp(-((xx - m[0]) ** 2 + (yy - m[1]) ** 2) / (2 * r * r)).astype(np.float32); e.w = np.maximum(e.w, .62 * glow * g); e.fill(np.vstack([mid + n * w[:, None], (mid - n * w[:, None])[::-1]]), 1.04, edge=4); e.w = np.maximum(e.w, .95 * glow * np.exp(-((xx - m[0]) ** 2 + (yy - m[1]) ** 2) / (2 * (.55 * s) ** 2))).astype(np.float32); return m
def lampwall(e, x, y, r, lit=.10, k=1., seed=5, row=126, floor=1300, tone=.86):  # a room of cut stone that one lamp lights
    coursed(e, -40, floor, row, seed, tone); e.fill([(-9, floor), (W + 9, floor), (W + 9, Hh + 9), (-9, Hh + 9)], .74, lambda X, Y: Y + 6 * np.sin(X / 130), edge=6); g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)); e.t = (e.t * np.clip(lit + 1.05 * k * g, 0, 1.15)).astype(np.float32)
def curtain(e, x0, x1, y0, y1, s=0., t=0., lit=1.):  # a striped curtain in a doorway; s: how far the air pushes it
    P = [(x0 + (x1 - x0) * q, y0) for q in np.linspace(0, 1, 9)]; w = x1 - x0; h = y1 - y0; B = [(x0 + w * q + 190 * s * (.6 + .4 * q) + 9 * math.sin(q * 9 + t * 3), y1 - 90 * abs(s) * q) for q in np.linspace(1, 0, 9)]; b = lambda Y: 190 * s * np.clip((Y - y0) / h, 0, 1) ** 1.5
    e.fill(P + B, lambda A, Y: (.74 + .16 * np.sin((A - b(Y)) / 21)) * lit, lambda X, Y: X - b(Y) + 3 * np.sin(Y / 60), edge=5); e.fill([(x0 - 30, y0 - 16), (x1 + 30, y0 - 16), (x1 + 30, y0 + 6), (x0 - 30, y0 + 6)], .16, edge=4); [e.line([(x0 + w * q + 190 * s * m * (.6 + .4 * q), y0 + h * m ** (1 / 1.5)) for m in np.linspace(0, .98, 14)], 4, 120) for q in (.16, .34, .52, .70, .86)]
def stormcloud(e, x, y, w, h, t=0., dark=.30, seed=0):  # one huge cloud, made of threads that all move; x, y: the middle of its lower edge
    a = np.linspace(math.pi, 2 * math.pi, 90); r = 1 + .13 * np.abs(np.sin(a * 5.5 + seed + .05 * t)) + .06 * np.abs(np.sin(a * 13 + 2 * seed - .08 * t)); P = np.column_stack([x + w / 2 * np.cos(a) * r, y + h * np.sin(a) * r]); q = np.linspace(1, -1, 40); B = np.column_stack([x + w / 2 * q, y + .05 * h * np.sin(q * 9 + seed + .3 * t) + .03 * h * np.sin(q * 23 - .4 * t)])
    T = lambda X, Y: np.clip(dark + .55 * np.clip(((y - Y) / h - .45 - .25 * (X - x) / w) * 1.3, 0, 1) + .10 * np.sin((X - x) / w * 17 + 2.2 * np.sin((Y - y) / h * 7 + seed) + .25 * t) * np.sin((Y - y) / h * 11), .04, 1.); e.fill(np.vstack([P, B]), T, lambda X, Y: (Y - y) * .9 + .10 * w * np.sin((X - x) / w * 6 + (Y - y) / h * 3 + .22 * t) * .55 + .035 * h * np.sin((X - x) / w * 21 - .5 * t + (Y - y) / h * 9), edge=5)
def gale(e, t, k=1., n=170, seed=0):  # sand torn sideways by a wind; k: how strong
    r = np.random.default_rng(seed)
    for i in range(int(n * min(1, k))):
        v = r.uniform(1500, 3300); l = r.uniform(120, 460); y = r.uniform(-40, Hh + 40); x = (r.uniform(0, W + 900) + v * t) % (W + 900) - 500; y += .05 * x + 14 * math.sin(x / 130 + i); e.fill([(x, y), (x + l, y + .05 * l - 2), (x + l + 6, y + .05 * l), (x + l, y + .05 * l + 3)], 1.0 if i % 3 else .16, edge=0)
@functools.lru_cache(None)
def _rasm(n): return cv2.imread(str(H.parent / 'noor-3d/assets/rasm' / (n + '.png')), 0)
def sheetof(e, name, x, y, h, rot=0., lit=.95, wide=.80, edge=.09):  # a standing sheet with real old writing (noor-3d/rasm.py); x, y: the middle of its foot
    w = h * wide; put(e, art(560, 560 / wide, ('r 0 0 560 %d' % (560 / wide), '#F3E7CB')), x, y, h=h, rot=rot, lit=lit); m = _rasm(name); a = math.radians(rot); cx, cy = x + h / 2 * math.sin(a), y - h / 2 * math.cos(a); c, q = math.cos(a), math.sin(a); g = (.5 - edge)
    P = np.float32([(cx + X * w * g * c - Y * h * g * q, cy + X * w * g * q + Y * h * g * c) for X, Y in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    k = min(1., 3 * h / m.shape[0]); m = cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); M = cv2.getPerspectiveTransform(np.float32([(0, 0), (m.shape[1], 0), (m.shape[1], m.shape[0]), (0, m.shape[0])]), P); e.o = np.maximum(e.o, (cv2.warpPerspective(m, M, (W, Hh), flags=cv2.INTER_AREA) * .92).astype(np.uint8))
