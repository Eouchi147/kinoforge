from storyplaces import *
begin('garden', ['My garden will', 'never end'], ("Read it in the Qur'an, 18:32 to 44", 'اقرأها في سورة الكهف'))
def path(e, z, dead=0., **q): V = View(0, 2.5, z, 0, 640, 1300); heaven(e, V, .95 - .45 * dead, f.t, .35 + .5 * dead, seed=21); garden(e, V, (lambda X, Z: 1.) if not dead else (lambda X, Z: .0), river=not dead, tone=(.2, 1.) if not dead else (.05, .72), lit=1. - .22 * dead, far=z + 40); return V
@pic(push=(1.08, 1, 540, 800))
def _(e, u): path(e, .5 * u)
@pic(push=(1, 1, 540, 800))
def _(e, u): path(e, 3 + 1.5 * u)
@pic(push=(1, 1.08, 540, 1000))
def _(e, u):
    V = View(0, 1.7, 0, 0, 760, 1350); heaven(e, V, .95, f.t, .4, seed=21); flat(e, V, tone=(.25, 1.)); [put(e, bush(i, 1.), *V.xy(x, 9 + (i % 2))[:2], h=2.6 * V.xy(0, 9)[2], lit=.95) for i, x in enumerate((-7, -5, -3.2, 3.2, 5, 7))]; [palm(e, *V.xy(x, 14)[:2], 8 * V.xy(0, 14)[2], f.t, .1, i) for i, x in enumerate((-4, 4.6))]; gate(e, V, 6.2, 1., 1.); put(e, richshoes(), 330, 1236, h=200, rot=-7, mid=True, lit=1.); put(e, flatsandals(), 760, 1236, h=200, rot=9, mid=True, lit=.9)
@pic(push=(1, 1.10, 330, 1100))
def _(e, u): turn(e, 'walked', lambda e: madeof(e), lambda e: before(e, u), 1.3, -.9)  # God's name never stands under the shoes
def before(e, u): V = View(0, 1.7, .22 * u, 0, 760, 1350); heaven(e, V, .95, f.t, .4, seed=21); flat(e, V, tone=(.25, 1.)); [put(e, bush(i, 1.), *V.xy(x, 9 + (i % 2))[:2], h=2.6 * V.xy(0, 9)[2], lit=.95) for i, x in enumerate((-7, -5, -3.2, 3.2, 5, 7))]; [palm(e, *V.xy(x, 14)[:2], 8 * V.xy(0, 14)[2], f.t, .1, i) for i, x in enumerate((-4, 4.6))]; gate(e, V, 6.2, 1., 1.)
def madeof(e):
    k = on('dust', 3., -.5); soil(e, .86, .08, 30, 5)
    if k > .1: e.fill(curve([(410, 800), (500, 740 - 60 * k), (570, 720 - 80 * k), (670, 800), (610, 850), (500, 850)], 40), .56, lambda X, Y: Y + X * .3, edge=3)
    put(e, coffer(), 540, 1180, h=560, rot=-3, lit=1.); r = np.random.default_rng(2)  # what he was so proud of, in the dust he is made of (no shoe under words about God)
    for i in range(150):
        q = (f.t * 1.3 + r.uniform(0, 1)) % 1; x = 560 + r.uniform(-1, 1) * (16 + 60 * q); y = -40 + 700 * q ** 1.5
        if k > .05 and r.uniform(0, 1) < k: e.fill(arc(x, y, 4 + 3 * (i % 2), 5, 0, 6.283, 8), .25 if i % 3 else .7, edge=1)
@pic(push=(1, 1.12, 540, 800))
def _(e, u): V = View(0, 1.7, 0, 0, 760, 1350); heaven(e, V, .10, f.t, .8, stars=.6, moon=(270, 260), seed=17, drift=60); flat(e, V, tone=(.03, .45)); [put(e, bush(i, 1.), *V.xy(x + .1 * math.sin(f.t * 2 + i), 9)[:2], h=2.6 * V.xy(0, 9)[2], rot=6 * math.sin(f.t * 2.2 + i), lit=.35) for i, x in enumerate((-7, -5, -3, -1, 1, 3, 5, 7))]; gate(e, V, 6.2, .30 + .22 * math.sin(f.t * 1.7), .42)
@pic(push=(1, 1, 540, 800))
def _(e, u): path(e, 3 + .8 * u, 1.); r = np.random.default_rng(3); [e.fill(arc((x + 60 * f.t) % 1200 - 60, y + 30 * math.sin(f.t + i), 7, 4, .5 * i, .5 * i + 6.283, 9), .15, edge=1) for i, (x, y) in enumerate(zip(r.uniform(0, 1200, 26), r.uniform(560, 1500, 26)))]
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    soil(e, .50, .30, 30, 9); q = u * 1.15; w = math.cos(q * math.pi / 1.6); s = max(.05, abs(w)); up = w > 0
    for d in (-1, 1):
        p = hand(up == (d > 0) or up); p = hand(up); k = 900 / p.h; L = p.at(0, 0, k, 0, d < 0)
        for i, (P, tn, wd) in enumerate(L):
            for c in P:
                c = np.asarray(c, float) * (s, 1) + (540 + d * 250, 880)
                if wd: e.line(c, max(1, round(wd * 1.4)), int(255 * (1 - tn * .75)))
                else: e.fill(c, lambda X, Y, tn=tn: tn * (.98 - .28 * np.clip((X - 60) / 960, 0, 1)) - .10 * (np.sin(X / 13 + Y / 37) > .93), lambda X, Y: Y + X * .2 * d + 14 * np.sin(X / 70), edge=5)
@pic(push=(1, 1.06, 540, 800))
def _(e, u):
    def A(e): V = View(0, 1.7, 0, 0, 760, 1350); heaven(e, V, .95, f.t, .4, seed=21); flat(e, V, tone=(.25, 1.)); [put(e, bush(i, 1.), *V.xy(x, 9 + (i % 2))[:2], h=2.6 * V.xy(0, 9)[2], lit=.95) for i, x in enumerate((-7, -5, -3.2, 3.2, 5, 7))]; gate(e, V, 6.2, 1., 1.)
    def B2(e): room(e, .50, 1300, lamp=(250, 480, 620, 1.05), t=f.t, seed=33, bricks=False); put(e, prop('door'), 620, 1306, h=1060, lit=1.); put(e, prop('lantern'), 210, 640, h=260, lit=1.1, sh=0); e.line([(210, 380), (210, 250), (300, 250)], 9);
    turn(e, 'say', A, B2, 1.2, -.7)
finish()
