from storyplaces import *
begin('fire', ['The fire that was', 'told to be cool'], ("Read it in the Qur'an, 21:51 to 70", 'اقرأها في سورة الأنبياء'), verse={8: dict(part='021069', a=.2, b=11.1, ar='0-1 2-4 5-6', en=['Allah said, “O fire, be coolness', 'and safety upon Abraham.”'], ref="Qur'an 21:69")})
G = lambda X, Z: X * 0.
def temple(e, broken=0, food=True, lit=.62, up=1.7, hz=760, z=0., big=1): 
    V = View(0, up, z, 0, hz, 1350); hall(e, V, 13, 26 - z, 7.5, 'stone', 4, lit, door=(0, 1.8, 4.2), t=f.t, floor=.7); r = np.random.default_rng(9)
    if big and 24 > V.z + 2: stand(e, V, G, idol(0), 0, 21, 5.4, up=.9, lit=lit + .12, sh=0); stand(e, V, G, plinth(), 0, 20.9, 1.2, lit=lit + .2)
    for j in range(6, -1, -1):
        for sx in (-1, 1):
            Z = 4.6 + 2.5 * j; X = sx * 1.95
            if Z < V.z + 2.2: continue
            if broken:
                for i in range(7): stand(e, V, G, chunk((i * 3 + j) % 5), X + r.uniform(-1.0, .9), Z + r.uniform(-.9, .9), r.uniform(.25, .75), rot=r.uniform(-40, 40), lit=lit + .25, sh=.4)
            else: stand(e, V, G, idol((j + (sx > 0)) % 3), X, Z, 2.0, up=.72, lit=lit + .16, sh=0)
            stand(e, V, G, plinth(), X, Z - .02, .82, lit=lit + .2, sh=.5)
            if food and not broken: x, y, s = V.xy(X - sx * .75, Z - .5); bowl(e, x, y, .24 * s, lit + .2); [e.fill(arc(x + a * .1 * s, y - .19 * s, .07 * s, .06 * s, 0, 6.283, 14), .35, edge=2) for a in (-1, 0, 1)]
    return V
def axe(): return art(300, 760, ('M130 80L160 80L176 750L138 750Z', .36), ('M150 60L270 20Q300 110 270 200L150 160Z', .72), ('M270 20Q300 110 270 200', 1., 9))
@pic(push=(1, 1.06, 540, 850))
def _(e, u): temple(e, z=.18 * u)
@pic(push=(1, 1.08, 540, 780))
def _(e, u):
    room(e, .36, 1290, lamp=(230, 1090, 520, .95), t=f.t, seed=6); put(e, idol(0), 640, 1010, h=1100, lit=.9, sh=0); put(e, plinth(), 640, 1290, h=330, lit=.95); lampdish(e, 210, 1370, 90, 1., f.t); bowl(e, 640, 1420, 190, 1.); r = np.random.default_rng(3); [put(e, prop('fruit'), 640 + 44 * (i % 5 - 2) + 16 * (i // 5), 1290 - 26 * (i // 5), h=70, rot=20 * math.sin(i * 2), sh=0) for i in range(9)] if 0 else [e.fill(arc(640 + 46 * (i % 6 - 2.5) + 20 * (i // 6), 1268 - 30 * (i // 6), 40, 27, 0, 6.283, 26), .36 + .1 * (i % 3), lambda X, Y: X + Y, edge=3) for i in range(12)]
@pic(push=(1, 1.07, 480, 900))
def _(e, u): V = temple(e, z=6., up=1.2, hz=700, lit=.58, food=False); put(e, axe(), 330, 1390, h=900, rot=-13, lit=1.1); label('Abraham', 720, 1120, 62, on('Abraham', .7), side='c', ar='إبراهيم عليه السلام')
@pic(push=(1.05, 1, 540, 850))
def _(e, u): temple(e, 1); k = 1 - min(1, u / 4); dust(e, 540, 1300, 1100, 800, .7 * k, 2)
@pic(push=(1, 1.07, 540, 700))
def _(e, u):
    room(e, .34, 1330, lamp=(230, 760, 640, 1.), t=f.t, seed=7, bricks=False); put(e, idol(0), 560, 1210, h=1240, lit=.95, sh=0); put(e, plinth(), 560, 1420, h=260, lit=.95); r = np.random.default_rng(2); [put(e, chunk(i % 5), 90 + 112 * i, 1390 + 26 * (i % 3), h=r.uniform(90, 180), rot=r.uniform(-20, 20), lit=.8) for i in range(9)]; put(e, axe(), 860, 1400, h=640, rot=17, lit=1.); put(e, prop('lantern'), 160, 1390, h=330, lit=1.)
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    V = View(0, 1.75, 0, 0, 760, 1350); hall(e, V, 13, 26, 7.5, 'stone', 4, .5, door=(0, 1.8, 4.2), t=f.t, floor=.7); stand(e, V, G, idol(0), 0, 21, 5.4, up=.9, lit=.62, sh=0); r = np.random.default_rng(5); [stand(e, V, G, chunk(i % 5), r.uniform(-2.6, 2.6), z, r.uniform(.3, .7), rot=r.uniform(-30, 30), lit=.8) for i, z in enumerate(np.linspace(18, 9, 22))]; k = on('looked', 1.) - on('pride', 1.)
    for i in range(14): sx = -1 if i % 2 else 1; X = sx * (.75 + .55 * (i // 2 % 4) - .12 * k); Z = 6.0 + .75 * (i // 2); [stand(e, V, G, person(i % 9, .18 + .05 * (i % 5)), X, Z, 1.72, rot=-sx * 5 * k, lit=.9, sh=.4) for _ in (0,)] if 0 else None
    for i in sorted(range(14), key=lambda i: -(i // 2)): sx = -1 if i % 2 else 1; stand(e, V, G, person(i % 9, .18 + .05 * (i % 5)), sx * (.7 + .5 * ((i // 2) % 4) - .15 * k), 5.6 + .7 * (i // 2), 1.72, rot=-sx * 5 * k, lit=.9, sh=.4)
@pic(push=(1, 1.10, 540, 760))
def _(e, u): room(e, .30, 1500, lamp=(240, 600, 560, 1.), t=f.t, seed=7, bricks=False); k = .5; put(e, idol(0), 560, 1700, h=1420, lit=.95, sh=0); e.line([(600, 420), (566, 560), (620, 700), (570, 860), (610, 1040)], 6)
@pic(push=(1, 1.04, 540, 900))
def _(e, u):
    q = lambda X, Z: .25 * fbm(X, Z, 14) + 30 * step(90, 260, Z) * ridges(X, Z, 90, 6, .5, 3); V = View(0, 3.2, 0, 0, 1000, 1400); k = on('fire', 3.5, -.2); heaven(e, V, .12, f.t, .5, stars=.6, seed=6); land(e, V, q, sun=(-.5, .3, .1), far=2500, haze=2500, tone=(.02, .40), grain=0); x, y, s = V.xy(0, 34, ground(q, 0, 34)); r = np.random.default_rng(8)
    for i in range(46): a = r.uniform(-1, 1); b = r.uniform(0, 1) * (1 - abs(a)); put(e, art(300, 40, ('M0 14L290 0L300 18L10 38Z', .5), ('e 8 26 8 12', .8)), x + a * 11 * s, y - b * 6.5 * s, h=.5 * s, rot=r.uniform(-32, 32), lit=.35 + .6 * k, sh=0, edge=2)
    if k > .03: pyre(e, x, y, 19 * s, 17 * s * k, f.t, 15, 3, 1., .8 * k)
    crowd(e, V, q, 60, (-20, 20), (14, 25), 6, 1.7, (.04, .16), lit=.8)
@pic(n=1, push=(1, 1.03, 540, 800))
def _(e, u):
    c = on('spoke', 5., .6); e.t[:] = .05 + .10 * (yy / Hh); e.v = (yy + 10 * np.sin(xx / 90)).astype(np.float32); blaze(e, 2060, f.t * (1 - .0 * c), 1., c, 1750)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    q = lambda X, Z: (.02 * fbm(X, Z, 3)) + 24 * step(90, 260, Z) * ridges(X, Z, 90, 6, .5, 3); V = View(0, 1.8, 0, 0, 640, 1400); heaven(e, V, .55 + .3 * on(.2, 3), f.t, .5, seed=6, sun=(760, 520)); land(e, V, q, sun=(.6, .3, .5), far=2500, haze=2500, tone=(.16, 1.)); stones(e, V, q, 40); r = np.random.default_rng(8)
    for i in range(80): z = 5 + 15 * r.uniform(0, 1) ** .7; X = r.uniform(-7, 7); abs(X - .5 * math.sin(z / 3)) > .75 and stand(e, V, q, art(300, 40, ('M0 14L290 0L300 18L10 38Z', .06), ('e 8 26 8 12', .3)), X, z, .16, rot=r.uniform(-30, 30), lit=1., sh=.3, edge=2)
    steps_(e, [V.xy(.5 * math.sin(z / 3), z, 0)[:2] for z in np.linspace(17, 2.8, 24)], 1., n=1 + u * 5.2, dk=.10); [e.line([(300 + 170 * i + 26 * math.sin(yy_ / 90 + f.t * 1.2 + i), yy_) for yy_ in range(760, 380, -20)], 3, 70) for i in range(4)]
@pic(push=(1.04, 1, 540, 850))
def _(e, u):
    q = lambda X, Z: (.05 * fbm(X, Z, 14)) + 30 * step(130, 300, Z) * ridges(X, Z, 90, 6, .5, 3); V = View(0, 9, 0, 0, 540, 1350); heaven(e, V, .85, f.t, .5, seed=6); land(e, V, q, sun=(-.7, .35, -.2), far=2500, haze=2500, tone=(.10, .98)); x, y, s = V.xy(0, 44, 0); e.fill(arc(x, y, 9 * s, 2.6 * s, 0, 6.283, 50), .06, soft=8); r = np.random.default_rng(8); [stand(e, V, q, art(300, 40, ('M0 14L290 0L300 18L10 38Z', .16), ('e 8 26 8 12', .3)), 8 * math.sin(a) * b, 44 + 8 * math.cos(a) * b, .5, rot=r.uniform(-30, 30), sh=0, edge=2) for a, b in zip(r.uniform(0, 6.283, 50), r.uniform(0, 1, 50))]
    L = [(a, 15 + (i % 3) * 1.5) for i, a in enumerate(np.linspace(-2.5, 2.5, 90))]; [stand(e, V, q, person(i % 9, .14 + .06 * (i % 5)), R * math.sin(a), 44 + R * math.cos(a), 1.75, sh=.3, edge=1) for i, (a, R) in sorted(enumerate(L), key=lambda z: -math.cos(z[1][0]) * z[1][1])]; steps_(e, [V.xy(.6 * math.sin(z / 5), z)[:2] for z in np.linspace(41, 9, 40)], .55, dk=.06)
@pic(push=(1, 1.07, 540, 820))
def _(e, u):
    V = View(0, 34, 0, 0, 500, 1300); heaven(e, V, 0., f.t, .4, stars=.9, moon=(260, 220), seed=3); e.t = np.where(yy > 500, .05, e.t).astype(np.float32); r = np.random.default_rng(4); L = [(r.uniform(-90, 90), r.uniform(46, 240), r.uniform(9, 16), r.uniform(12, 46), i) for i in range(70)] + [(-7, 60, 14, 26, 99)]
    for X, Z, w, h_, i in sorted(L, key=lambda q: -q[1]):
        x0, y0, s = V.xy(X, Z); x1 = V.xy(X + w, Z)[0]; Yt = V.xy(X, Z, h_)[1]; e.fill([(x0, y0 + 40), (x0, Yt), (x1, Yt), (x1, y0 + 40)], .16 + .10 * (i % 3) / 2, lambda A, B: B, edge=3)
        for a in range(3):
            for b in range(int(h_ / 5)): p = x0 + (a + .28) * (x1 - x0) / 3; q_ = Yt + (b + .4) * 5 * s; on_ = i == 99 and a == 1 and b == 2; e.fill([(p, q_), (p + .44 * (x1 - x0) / 3, q_), (p + .44 * (x1 - x0) / 3, q_ + 2.2 * s), (p, q_ + 2.2 * s)], 1.05 if on_ else .03, edge=1); on_ and e.lamp(p + 12, q_ + 14, 130, .9)
finish()
