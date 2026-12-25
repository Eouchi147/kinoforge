from storyplaces import *
begin('harvest', ['Let no poor man', 'in today'], ("Read it in the Qur'an, 68:17 to 32", 'اقرأها في سورة القلم'), verse={4: dict(part='068026x', a=.4, b=18.75, ar='0-2 3-4 5-7', en=['But when they saw it, they said, “Indeed, we', 'are lost; Rather, we have been deprived.”'], ref="Qur'an 68:26-27")})
G = lambda X, Z: X * 0.
def lamplit(e, x, y, r, k=1.):  # a lantern under a cloth: only a slit of light on the way
    e.t = np.clip(e.t + .55 * k * np.exp(-((xx - x) / r) ** 2 - ((yy - y) / (r * .5)) ** 2), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, k * np.exp(-((xx - x) / r) ** 2 - ((yy - y) / (r * .5)) ** 2))
def men(e, V, z0, n=5, basket=True, lit=.55):
    for i in range(n - 1, -1, -1):
        x = (-.62, .66, -.3, .8, -.8)[i % 5]; z = z0 + 1.7 * i; b = .05 * abs(math.sin(f.t * 5.2 + i * 1.3)); X, Y, s = V.xy(x + .55, z); lamplit(e, X, Y, .62 * s, .85); stand(e, V, G, person(i * 3 + 1, .2 + .06 * (i % 3)), x, z, 1.75, up=b, lit=lit, sh=.4)
        if basket and i % 2 == 0: put(e, basket_(0.), *V.xy(x - .46, z - .1, .62 + b)[:2], h=.52 * s, rot=4 * math.sin(f.t * 5.2 + i), lit=lit + .1, sh=0)
        X, Y, s = V.xy(x + .5, z - .15, .55 + b); e.line([(X, Y - .3 * s), (X, Y - .16 * s)], 3); e.fill([(X - .11 * s, Y), (X - .13 * s, Y - .22 * s), (X, Y - .30 * s), (X + .13 * s, Y - .22 * s), (X + .11 * s, Y)], .5 * lit + .1, lambda X, Y: X, edge=3); e.fill([(X - .10 * s, Y - .05 * s), (X + .10 * s, Y - .05 * s), (X + .10 * s, Y), (X - .10 * s, Y)], 1.03, edge=2); q = np.s_[max(0, int(Y - .1 * s)):int(Y + 2), max(0, int(X - .12 * s)):max(1, int(X + .12 * s))]; e.w[q] = 1.
@pic(push=(1.04, 1, 540, 850))
def _(e, u): z = 1.05 * u; V = View(0, 1.9, z, 0, 650, 1350); heaven(e, V, .16 + .012 * u, f.t, .35, stars=.8, seed=31); garden(e, V, day=.2, tone=(.03, .38), lit=.40, river=False, far=z + 34, near=2.6); men(e, V, z + 7.4)
@pic(push=(1, 1.06, 540, 700))
def _(e, u):
    d = on('night', 2.2); room(e, .52 - .16 * d, 1180, lamp=(170, 260, 720, 1.05), t=f.t, seed=36, bricks=True, floor=.5); put(e, bough(), 610, 420, h=660, rot=1.4 * math.sin(f.t * .7), mid=True, lit=1.02, sh=.2); put(e, prop('lantern'), 150, 420, h=270, lit=1.1, sh=0); e.line([(150, 160), (150, 60), (-9, 60)], 10); [put(e, foodbowl(0, .56 + .05 * (i % 2)), 130 + 205 * i, 1330 + 8 * (i % 2), h=104, lit=1.) for i in range(5)]
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    k = since('something', -.4) / 3.6; V = View(0, 3.4, 0, 0, 760, 1300); heaven(e, V, .12, f.t, .5, stars=.7, moon=(860, 250), seed=33, drift=30 + 60 * min(1, k)); garden(e, V, (lambda X, Z: 1 - float(np.clip((k * 1.5 - (X + 11) / 22 - .012 * Z) * 3.2, 0, 1))), tone=(.03, .42), lit=.46, river=False, far=36, near=6); [put(e, house(i), *V.xy(x, 30)[:2], h=6.6 * V.xy(0, 30)[2], lit=.42, sh=.3) for i, x in ((1, -1.2), (4, 6.4))]; r = np.random.default_rng(4)
    for i in range(70): q = (f.t * .22 + r.uniform(0, 1)) % 1; x = r.uniform(-60, 1140) + 160 * q; y = 760 + 700 * q + 20 * math.sin(f.t * 2 + i); 0 < k and x < 1500 * k and e.fill(arc(x, y, 9, 5, .6 * i, .6 * i + 6.283, 9), .16 + .3 * (i % 2), edge=1)
@pic(push=(1, 1.07, 540, 850))
def _(e, u):
    o = on('then', 1.6, -.5); V = View(0, 1.75, 1.6 * e_(min(1., u / 8)), 0, 740, 1350); heaven(e, V, .30, f.t, .5, stars=.25, seed=34); garden(e, V, lambda X, Z: 0., tone=(.02, .34), lit=.5, river=False, near=6.6, far=40); lamplit(e, 540, V.xy(0, 9)[1], 330 * (.2 + .8 * o), .9 * o); gate(e, V, 6.2, .04 + .92 * o, .55); [(put(e, prop('lantern'), x, 1340, h=250, lit=1.1), e.fill([(x - 92, 1340), (x - 74, 1150 - 0 * o), (x, 1100), (x + 74, 1150), (x + 92, 1340)], .40, lambda X, Y, x=x: np.abs(X - x) * 1.4 + Y * .1, edge=4) if o < .5 and x < 540 else None, lamplit(e, x, 1346, 210, .8 * (o if x < 540 else 1))) for x in (150, 940)]
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    V = View(0, 1.75, .35 * u, 0, 700, 1350); heaven(e, V, .34, f.t, .6, seed=34); garden(e, V, lambda X, Z: 0., tone=(.02, .40), lit=.55, river=False, near=3.4, far=44); lamplit(e, 330, 1330, 420, .8); put(e, prop('lantern'), 210, 1330, h=230, lit=1.1); [put(e, basket_(0.), x, y, h=h, rot=a, lit=.8) for x, y, h, a in ((620, 1290, 180, 0), (850, 1352, 230, -4))]; ash(e)
def ash(e, n=60, k=1.):
    r = np.random.default_rng(3); [e.fill(arc((x + (30 + 20 * (i % 3)) * f.t) % 1200 - 60, (y + 26 * f.t * (1 + i % 2)) % 1500, 6, 3.5, .5 * i + f.t, .5 * i + f.t + 6.283, 8), .12 if i % 3 else .7, edge=1) for i, (x, y) in enumerate(zip(r.uniform(0, 1200, int(n * k)), r.uniform(0, 1500, int(n * k))))]
@pic(push=(1, 1, 540, 850))
def _(e, u):
    q = e_(min(1., u / 7.5)); V = View(0, 1.5 + 4.6 * q, 0, 0, 620 - 330 * q, 1350); heaven(e, V, .55, f.t, .5, seed=34); garden(e, V, lambda X, Z: 0., tone=(.06, .6), lit=.75, river=False, near=14, far=44); [stand(e, V, G, basket_(0.), -3.4 + 1.36 * i, 12.6, 1.15, lit=.9) for i in range(6)]; quad(e, V, [(-14, 10.2, 1.2), (14, 10.2, 1.2), (14, 10.8, 1.2), (-14, 10.8, 1.2)], .97, lambda X, Y: Y, 4); quad(e, V, [(-14, 10.2, 0), (14, 10.2, 0), (14, 10.2, 1.2), (-14, 10.2, 1.2)], lambda X, Y: .70 - .10 * (np.sin(X / 37 + 3 * np.sin(Y / 19)) > .86), lambda X, Y: Y + 5 * np.sin(X / 70) + 2 * NZ[Y.astype(int).clip(0, Hh - 1), X.astype(int).clip(0, W - 1)], 4); [stand(e, V, G, foodbowl(0, .66), -2.35 + .94 * i, 8.8, .36, lit=1.) for i in range(6)]
@pic(push=(1, 1.10, 640, 1150))
def _(e, u):
    s = on('stop', 1.2); g = on('stop', 6, 1.); d = .3 + .7 * on('maybe', 5, -2.5); room(e, .36 + .32 * d, 1150, seed=37, bricks=True, floor=.34 + .3 * d, t=f.t, day=d); r = np.random.default_rng(8); [e.fill(arc(r.uniform(0, W), r.uniform(1165, 1420), r.uniform(14, 40), 7, 0, 6.283, 9), .12, edge=1) for _ in range(46)]; lamplit(e, 250, 1300, 330, .95 * (1 - s)); put(e, prop('lantern'), 250, 1310, h=380, lit=.7 + .4 * (1 - s), sh=.5); s < .98 and e.flame(250, 1232, 60 * (1 - s), f.t); g > .02 and put(e, prop('sprout'), 720, 1310, h=330 * g, rot=2.5 * math.sin(f.t * 1.3), lit=1.05); [e.line([(250 + 14 * math.sin(y / 40 + f.t), y) for y in range(900, 900 - int(220 * s), -12)], 4, int(90 * s * max(0, 1 - since('stop') / 5))) for _ in (0,) if s > .1]
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    o = .10 + .26 * on('leave', 2.2, -.3); V = View(0, 1.75, 0, 0, 740, 1350); heaven(e, V, 1., f.t, .4, seed=35); garden(e, V, lambda X, Z: 1., tone=(.25, 1.), river=False, near=7.2, far=40); gate(e, V, 6.2, o, 1.); put(e, basket_(1.), 800, 1352, h=290, lit=1.05, wash_=.10)
finish()
