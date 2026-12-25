from storyplaces import *
begin('hundred', ['His lunch was a', 'hundred years old'], ("Read it in the Qur'an, 2:259", 'اقرأها في سورة البقرة'))
G = lambda X, Z: X * 0.
def ground_(e, x=0., up=1.05, hz=560, day=.95, far=.0, z=0., seed=44, tone=(.2, 1.), town=True): V = View(x, up, z, 0, hz, 1300); heaven(e, V, day, f.t, .4, seed=seed); flat(e, V, tone=tone, rough=.02, peb=60); town and ruins(e, V, 3, .45 + .5 * day, 16, 0., near=20); return V
def rope(e, V, P, w=.035, lit=.8):  # a rope of palm fibre lying on the ground
    C = np.array(curve(P, 90, False)); L = [V.xy(x, z, .02) for x, z in C]; R = [np.array([(x, y - s * w) for x, y, s in L]), np.array([(x, y + s * w * .8) for x, y, s in L])]; e.fill(np.vstack([R[0] + (8, 14), (R[1] + (8, 14))[::-1]]), .3, edge=0, soft=5); e.fill(np.vstack([R[0], R[1][::-1]]), lit, lambda X, Y: X * .7 + Y, edge=3); [e.line([R[0][i], R[1][i + 1]], 2, 170) for i in range(0, 88, 2)]
WAY = [(-.62, 4.3), (-1.1, 4.0), (-1.7, 4.6), (-2.5, 4.1), (-3.3, 4.7), (-4.0, 4.4)]
def lunch(e, V, x=.45, z=4.0, k=1.): stand(e, V, G, foodbowl(1), x, z, .62 * k, lit=1.); stand(e, V, G, prop('cup'), x + .78 * k, z + .25, .40 * k, lit=1.)
def tether(e, V): stand(e, V, G, boulder(), -.55, 4.55, .55, lit=.95)
def bonesat(e, V, k=1.): stand(e, V, G, bones(), -5.0, 4.6, .95, lit=1.05)
@pic(push=(1, 1.02, 540, 900))
def _(e, u): x = .30 - 2.6 * e_((u - 1.6) / 4.2); V = ground_(e, x); rope(e, V, WAY); tether(e, V); lunch(e, V)
@pic(push=(1.05, 1, 540, 820))
def _(e, u): V = View(0, 2.2, 1.5 * u * .5, 0, 700, 1300); heaven(e, V, .9, f.t, .45, seed=45); flat(e, V, tone=(.15, 1.)); ruins(e, V, 3, 1., 26, 0., near=V.z + 6.5, tall=1.5)
@pic(push=(1, 1.09, 640, 760))
def _(e, u):
    V = View(0, 1.6, 0, 0, 800, 1300); heaven(e, V, .85, f.t, .45, seed=46); flat(e, V, tone=(.15, 1.)); ruins(e, V, 5, .95, 14, 0., near=15)
    P = [(-20, 1330), (-20, 380), (90, 350), (180, 400), (270, 370), (330, 430), (420, 410), (500, 480), (560, 470), (600, 560), (600, 1330)]
    e.fill([(x + 40, y) for x, y in P], .34, lambda X, Y: X, edge=5); e.fill(P, lambda X, Y: .74 + .16 * (X / 600) - .12 * (np.sin(X / 41 + 2 * np.sin(Y / 33)) * np.sin(Y / 27) > .8), lambda X, Y: Y + 7 * np.sin(X / 60) + 5 * np.sin(Y / 90 + X / 33), edge=6)
    for x, y in ((90, 560), (430, 620), (120, 980), (380, 1090), (470, 800)): [e.line(q, 4, 150) for q in ([(x, y), (x + 90, y + 2)], [(x + 20, y + 30), (x + 120, y + 32)], [(x + 90, y + 2), (x + 92, y + 30)], [(x + 20, y), (x + 20, y + 30)])]
    a = math.radians(90 + 13 * math.sin(f.t * 2.6) * math.exp(-.35 * u)); e.fill(arc(300, 700, 13, 13, 0, 6.283, 20), .1, edge=3); k = prop('key'); L = 330; put(e, k, 300 + .36 * L * math.cos(a), 700 + .36 * L * math.sin(a), h=L * k.h / max(k.w, k.h), rot=math.degrees(a), mid=True, lit=1.05, sh=.5)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    s = on('hundred', .9, -.2); q = 1.1 * u + 5.2 * s * max(0., since('hundred', -.2)); b = since('back', -.6); d = .5 + .46 * math.cos(q); d = d + (.95 - d) * min(1, b); V = View(0, 2.0, 0, 0, 720, 1300); g = .5 + .5 * math.sin(q / 5.5 - 1.2) if s else 0.; w = q % 6.283; m = (1.25 * W * ((w - 1.9) / 2.6) - 100, 300 - 110 * math.sin(math.pi * np.clip((w - 1.9) / 2.6, 0, 1))) if 1.7 < w < 4.8 and b <= 0 else None
    heaven(e, V, d, f.t + 14 * q, .5, stars=max(0., .7 - 1.3 * d), moon=m, seed=45); flat(e, V, tone=(.03 + .15 * d, .38 + .62 * d)); ruins(e, V, 3, .38 + .62 * d, 20, g * .95, near=8); X, Y, k = V.xy(-1.15, 5.2); put(e, wheel(), X, Y, h=1.5 * k, rot=-14, lit=.4 + .6 * d); r = np.random.default_rng(2)
    for i in range(46): x, z = r.uniform(-3, 3), r.uniform(4.6, 7); a, y, k = V.xy(x, z); [e.line([(a, y), (a + c * .09 * k + 6 * math.sin(f.t * 3 + i), y - g * r.uniform(.3, .8) * k)], 3) for c in (-1, 0, 1)] if g > .06 else None
@pic(push=(1, 1.04, 560, 1000))
def _(e, u):
    V = ground_(e, .55, day=.78, seed=47, tone=(.05, .95)); lunch(e, V, .20, 4.1)
    for i, (x, z) in enumerate(((1.12, 3.5), (1.44, 3.95), (1.22, 4.5), (1.50, 5.1))):
        for c, a_, b_, t_ in ((.09, .075, .13, .34), (-.12, .06, .065, .42)): X, Y, s = V.xy(x + .1 * c, z + c * 1.6); e.fill(arc(X, Y, a_ * s, b_ * s * .62, 0, 6.283, 30), t_ + .06 * i, lambda X, Y: Y * 1.1 + X * .15, edge=0, soft=2); e.line(arc(X, Y, a_ * s, b_ * s * .62, .1, 3.0, 16), 2, 150)
@pic(push=(1, 1.08, 700, 950))
def _(e, u):
    ground_(e, .55, up=.7, hz=640, day=.95, seed=47); put(e, foodbowl(1), 360, 1330, h=440, lit=1.05); put(e, prop('cup'), 850, 1300, h=360, lit=1.05); q = min(1., max(0., u - .7) / 3.2); y = 1015 + 210 * q ** 1.6; x = 800 + 12 * math.sin(q * 5); e.line([(800 + 12 * math.sin(a * 5), 1005 + 210 * a ** 1.6) for a in np.linspace(0, q, 14)], 5, 60); e.fill([(x, y - 34), (x + 13, y - 6), (x + 14, y + 8), (x, y + 20), (x - 14, y + 8), (x - 13, y - 6)], 1.04, lambda X, Y: X, edge=4)
@pic(push=(1, 1.03, 540, 1000))
def _(e, u): x = -.4 - 4.4 * e_((u - .3) / 4.4); V = ground_(e, x, day=.95); rope(e, V, WAY + [(-4.35, 4.5)]); tether(e, V); lunch(e, V); bonesat(e, V); dust(e, V.xy(-4.9, 4.4)[0], V.xy(-4.9, 4.4)[1] + 30, 760, 200, .9 * (1 - e_((u - 3.6) / 2.2)), 3)
def wipe(e, x, draw):  # draw only what lies left of x
    x = int(np.clip(x, 0, W)); K = [a[:, x:].copy() for a in (e.t, e.o, e.v, e.w)]; draw()
    for a, b in zip((e.t, e.o, e.v, e.w), K): a[:, x:] = b
@pic(push=(1, 1.05, 540, 950))
def _(e, u):
    V = ground_(e, -5.0, up=1.3, hz=700, day=.95); r = on('rise', 2.4, -.3); c = on('flesh', 3.4, -.4); X, Y, s = V.xy(-5.0, 4.6); h = 2.5 * s; w = h * 490 / 410
    if r < .46: sunk(e, Y + 20, lambda: put(e, bones(), X, Y + 300 * min(1, 2.2 * r), h=.95 * s, lit=1.05, sh=.5 * (1 - r)))
    if c < .99 and r > .42: sunk(e, Y + 6, lambda: put(e, skeleton(), X, Y + h * (1 - max(0., 1.7 * r - .7)), h=h, lit=1.05, sh=0 if r < .98 else .5))
    if c > 0: wipe(e, X - w * .56 + 1.12 * w * c, lambda: put(e, ass(), X, Y, h=h, lit=1.))
    dust(e, X, Y + 40, 900, 170, 1.6 * r * (1 - r) * 1.6, 5)
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    q = lambda X, Z: .3 * fbm(X, Z, 20) + 75 * step(60, 300, Z) * ridges(X, Z, 130, 6, .5, 4); V = cam(q, up=2.6, hz=700, f=1250); heaven(e, V, .97, f.t, .4, seed=48); land(e, V, q, sun=(-.7, .45, -.2), far=3000, haze=2600, tone=(.15, 1.)); stones(e, V, q, 50); k = max(0., 1 - u / 3.2); X, Y, s = V.xy(.2, 9, ground(q, .2, 9)); put(e, ass(), X + 7 * math.sin(f.t * 34) * k, Y, h=1.9 * s, rot=1.6 * math.sin(f.t * 30) * k, lit=1.); dust(e, X, Y - .9 * s, 420, 260, .55 * k, 3); palm(e, *V.xy(-4.2, 17, ground(q, -4.2, 17))[:2], 6.5 * V.xy(0, 17)[2], f.t, .12, 3)
@pic(push=(1, 1.08, 540, 800))
def _(e, u):
    room(e, .30, 1500, lamp=(880, 560, 620, 1.05), t=f.t, seed=49, bricks=False, floor=.3); r = np.random.default_rng(6)
    for j, y in enumerate((620, 1040, 1400)):
        x = 20
        while x < 1060:
            w, h = r.uniform(62, 118), r.uniform(250, 340); t = r.uniform(.24, .62); a = 0 if r.uniform() < .85 else r.uniform(18, 34); x0 = x; x += w + 4 + a; T = lambda u_, v: (x0 + u_ + a * v / h, y - v); g = .55 + .6 * math.exp(-((x0 - 880) / 420) ** 2 - ((y - 700) / 520) ** 2)
            e.fill([T(0, 0), T(0, h), T(w * .5, h + 9), T(w, h), T(w, 0)], lambda X, Y, t=t, g=g, x0=x0, w=w: t * g * (1 - .45 * np.abs((X - x0) / w * 2 - 1) ** 3), lambda X, Y: X, edge=4)
            for v in (.12, .20, .80, .88): e.line([T(0, h * v), T(w, h * v)], 4, 200)
            e.fill([T(w * .16, h * .42), T(w * .16, h * .62), T(w * .84, h * .62), T(w * .84, h * .42)], .80 * g, lambda X, Y: Y + 9 * np.sin(X / 9 + x0), edge=2); [e.fill(arc(*T(w * r.uniform(.2, .8), h * r.uniform(.44, .6)), r.uniform(6, 15), r.uniform(4, 9), 0, 6.283, 9), .5 * g, edge=0) for _ in range(4)]
        e.fill([(-9, y), (W + 9, y), (W + 9, y + 44), (-9, y + 44)], .46, lambda X, Y: Y, edge=5)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    q = lambda X, Z: .12 * fbm(X, Z, 9); V = cam(q, up=2.9, hz=700, f=1250); d = .62 - .02 * u; heaven(e, V, d, f.t, .5, seed=50); land(e, V, q, sun=(-.8, .3, .2), far=700, haze=500, tone=(.05, .85)); [palm(e, *V.xy(x, z)[:2], 7 * V.xy(0, z)[2], f.t, .08, i) for i, (x, z) in enumerate(((-9, 40), (-6, 46), (8, 38), (12, 50)))]; r = np.random.default_rng(3)
    for j in range(5, -1, -1):
        for i in range(-3, 4):
            x, z = 2.5 * i + .2 * r.uniform(-1, 1) + 1.2 * (j % 2), 7.4 + 4.2 * j; X, Y, s = V.xy(x, z, ground(q, x, z)); e.fill([(X + .72 * s * math.cos(a), Y + .10 * s - .26 * s * max(0, math.sin(a))) for a in np.linspace(0, math.pi, 16)], .52, lambda X, Y: Y + X * .2, edge=3); stand(e, V, q, chunk((i + j) % 5), x - .75, z - .05, .55 + .12 * r.uniform(0, 1), lit=.95, edge=3)
            for _ in range(5): a = X + r.uniform(-.9, .9) * s; [e.line([(a, Y + .12 * s), (a + c * .05 * s + 5 * math.sin(f.t * 1.8 + a), Y - .12 * s)], 3, 210) for c in (-1, 0, 1)]
    put(e, can_(), 800, 1366, h=170, lit=.95)
finish()
