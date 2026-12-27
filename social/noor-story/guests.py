from storyplaces import *
begin('guests', ['The guests who', 'would not eat'], ("Read it in the Qur'an, 11:69 to 73", 'اقرأها في سورة هود'), verse={5: dict(part='aaqib-011073', a=0.00, b=17.48, t=[0.0, 8.47, 11.82], ar='0-4 5-7 8-10', en=['They said, “Are you amazed at the decree of', 'Allah? May the mercy of Allah and His blessings', 'be upon you, people of the house.”'], ref="Qur'an 11:73")})
def plain(day=1.):
    def g(e): V = View(0, 1.6, 0, 0, 790); heaven(e, V, day, f.t, .4, seed=25); land(e, V, lambda X, Z: 60 * step(150, 420, Z) * ridges(X, Z, 160, 6, .5, 1), sun=(-.6, .45, -.2), far=3000, haze=2500, tone=(.2, 1.)); stones(e, V, lambda X, Z: 0 * X, 40, 8); [stand(e, V, lambda X, Z: 0 * X, prop('sheep') if s else tent(), x, z, m, lit=.95, edge=3, sh=.4, flip=x > 2) for x, z, m, s in ((1.3, 40, 3.4, 0), (5.2, 33, 3.4, 0), (9.6, 38, 3.4, 0), (-3.6, 36, 3.4, 0), (4.4, 24, .95, 1), (3.1, 21, .95, 1), (5.4, 19, .95, 1), (.6, 23, .95, 1))]
    return g
def meal(e, full=1., steam=1., lit=1.):
    boards(e, .50 * lit, (260, 420, 800)); put(e, roast(), 540, 760, h=640, mid=True, lit=lit, wash_=.14); [put(e, art(260, 180, ('e 130 90 124 84', .84), ('e 130 86 90 56', .74), ('M70 70Q130 40 190 74', .4, 5)), x, y, h=170, rot=a, mid=True, lit=lit) for x, y, a in ((190, 340, -12), (860, 380, 14))]; [e.fill(arc(x, y, 96, 88, 0, 6.283, 40), .74 * lit, edge=4) or e.fill(arc(x, y, 70, 62, 0, 6.283, 40), .36, edge=3) for x, y in ((880, 1190), (220, 1200), (540, 300))]
    for i in range(6):
        q = [(400 + 60 * i + 24 * math.sin(y / 60 + f.t * 1.3 + i), y) for y in range(660, 660 - int(420 * steam) - 1, -20)]; len(q) > 2 and e.line(q, 4, int(120 * min(1, steam * 1.5)))
def camp(e, day, stars):  # the whole camp of this house in the wide land: many tents, first under the stars, then in the morning
    q = lambda X, Z: .35 * fbm(X, Z, 26) * step(8, 40, Z) + 80 * step(160, 420, Z) * ridges(X, Z, 170, 6, .5, 5); V = View(0, 3.4, .06 * f.t, 0, 760, 1300); heaven(e, V, day, f.t, .45, stars=stars, seed=29); land(e, V, q, sun=(-.7, .45, -.2) if day > .5 else (-.6, .3, .2), far=4000, haze=2600, tone=(.05 + .1 * day, .42 + .58 * day)); stones(e, V, q, 40, 6); lit = .5 + .48 * day
    for x, z, m, i in sorted(((-4.6, 21, 3.3, 0), (5.4, 23, 3.5, 0), (-10.5, 30, 3.3, 0), (.6, 31, 3.2, 0), (12, 33, 3.4, 0), (-4.4, 40, 3.2, 0), (6.6, 43, 3.3, 0), (17, 47, 3.4, 0), (-15, 46, 3.3, 0), (.8, 19, .95, 1), (2.2, 20.5, .9, 2), (-1.1, 22.5, .95, 3), (8.6, 20, .95, 4), (9.8, 22, .9, 5), (-8.2, 24, .95, 6), (-9.3, 26, .9, 7)), key=lambda p: -p[1]):
        if z > V.z + 2: stand(e, V, q, tent() if not i else prop('sheep'), x + (.05 * math.sin(f.t * .5 + i) if i else 0), z, m, lit=lit, edge=3 if not i else 2, sh=.4, flip=i % 2 == 0 and i > 0)
@pic(push=(1, 1.08, 540, 780))
def _(e, u): meal(e, 1., max(0., 1 - u / 7))
@pic(push=(1, 1.05, 760, 900))
def _(e, u): tentin(e, f.t, .95, patch=False, gap=(700, 1080, 1.), view=lambda g: (plain()(g), dust(g, 700, 900, 420, 180, .6 * max(0, 1 - u / 6), 2))); put(e, basket_(0.), 130, 1290, h=190, lit=.9); put(e, prop('jar'), 330, 1300, h=250, lit=.9); put(e, basket_(1.), 520, 1300, h=150, lit=.95)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    def A(e): room(e, .42, 1130, lamp=(520, 1080, 520, 1.05), t=f.t, seed=27, bricks=True); [put(e, boulder(), 300 + 95 * i, 1330 + 14 * (i % 2), h=130, lit=.7) for i in range(6)]; fire(e, 540, 1300, 300, f.t, 7); [e.line([(x, 1310), (x + d * 30, 880)], 12) for x, d in ((190, 1), (890, -1))]; e.line([(180, 950), (900, 944)], 13); put(e, joint(), 560, 946, h=230, mid=True, lit=1., sh=0, wash_=.3)
    def B2(e): meal(e, 1., 1.)
    turn(e, 'close', A, B2, 1.1, -.8)
@pic(push=(1, 1.09, 540, 820))
def _(e, u): meal(e, 1., 0., .72); L = np.exp(-((xx - 900) ** 2 + (yy - 260) ** 2) / (2 * 620 ** 2)); e.t = np.clip(e.t * (.5 + .7 * L), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .4 * L); lampdish(e, 930, 300, 80, 1., f.t + 2 * math.sin(f.t))
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    q = lambda X, Z: .5 * fbm(X, Z, 34) * step(10, 40, Z) + 90 * step(170, 420, Z) * ridges(X, Z, 170, 6, .5, 5); V = View(0, 13, 0, 0, 600, 1300); heaven(e, V, .9, f.t, .5, seed=26); land(e, V, q, sun=(-.7, .45, -.3), far=4000, haze=3000, tone=(.15, 1.)); stones(e, V, q, 40)
    for L in ([(0, 8), (0, 18), (6, 34), (18, 60), (34, 100), (40, 140)], [(0, 8), (0, 18), (-5, 32), (-12, 56), (-18, 90), (-22, 130)]): C = curve(L, 50, False); [quad(e, V, [(C[i][0] - 1.1, C[i][1], ground(q, *C[i]) + .05), (C[i][0] + 1.1, C[i][1], ground(q, *C[i]) + .05), (C[i + 1][0] + 1.1, C[i + 1][1], ground(q, *C[i + 1]) + .05), (C[i + 1][0] - 1.1, C[i + 1][1], ground(q, *C[i + 1]) + .05)], 1.0, lambda X, Y: Y, 0) for i in range(48)]
    r = np.random.default_rng(3); [cube(e, V, 32 + 13 * r.uniform(0, 1) + 4 * (i % 4), 172 - 6 * i, 7, 7, 5 + 3 * (i % 3), ground(q, 40, 172 - 6 * i) - .4, .85, i) for i in range(8)]; x, y, s = V.xy(-24, 136, ground(q, -24, 136)); put(e, tent(), x, y + 6, h=5.5 * s, lit=1., edge=2)
@pic(push=(1, 1.04, 540, 850))
def _(e, u): camp(e, .10, .7)
@pic(push=(1.04, 1.12, 560, 1050))
def _(e, u): d = on('mercy', 3.4, -1.); camp(e, .16 + .80 * d, .7 * (1 - d))
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e): meal(e, 1., 0.)
    def B2(e):
        k = since('promise', -.9) / 3.2; q = lambda X, Z: .3 * fbm(X, Z, 20) + 60 * step(120, 330, Z) * ridges(X, Z, 120, 6, .5, 1); V = View(0, 2.0, 0, 0, 1040, 1400); heaven(e, V, .9, f.t, .4, seed=25); land(e, V, q, sun=(-.6, .45, .2), far=3000, haze=2500, tone=(.2, 1.)); stones(e, V, q, 40); x, y, s = V.xy(.2, 10, ground(q, .2, 10)); put(e, tree(5, 1., 800, 620), x, y, h=max(8, 980 * min(1, .06 + e_(k) * .94)), lit=1.)
    turn(e, 'guests', A, B2, 1.2, -.6)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def mats(e, V, n, x, tone=.6, z0=5.4): [quad(e, V, [(i * 1.05 - .42, z, .01), (i * 1.05 + .42, z, .01), (i * 1.05 + .42, z + 1.25, .01), (i * 1.05 - .42, z + 1.25, .01)], tone + .1 * ((i + j) % 2), lambda X, Y: X * .8 + Y * .5, 3) for j in range(n, -1, -1) for i in range(-x, x + 1) for z in (z0 + 1.7 * j,)]
    def A(e): V = mosque(e, up=2.4, hz=600, lit=.8); mats(e, V, 6, 2)
    def B2(e): V = View(0, 2.4, 0, 0, 640, 1350); heaven(e, V, .9, f.t, .5, seed=28); flat(e, V, tone=(.3, 1.), peb=0); [cube(e, V, -46 + 13 * i, 90, 10, 9, 14 + 11 * (i * 7 % 4), 0, .85, i, doors=False) for i in range(8)]; mats(e, V, 12, 6, .5, 5.0)
    turn(e, 'family', A, B2, 1.2, -.4)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    def A(e): room(e, .46, 1210, lamp=(260, 520, 560, 1.05), t=f.t, seed=34, bricks=False); e.fill([(-9, 1190), (W + 9, 1186), (W + 9, 1290), (-9, 1294)], .56, edge=4); n = int(min(7, 1 + since('plates', -.4) * 2.6)); [e.fill(arc(420, 1176 - 34 * i, 220, 40, 0, 6.283, 60), .97 - .06 * (i % 2), lambda X, Y: np.hypot((X - 420) * .3, Y), edge=5) for i in range(n)]; put(e, prop('lantern'), 860, 1200, h=400, lit=1.05)
    def B2(e): room(e, .40, 1300, lamp=(230, 470, 560, 1.05), t=f.t, seed=33, bricks=False); g = np.exp(-((xx - 620) / 260) ** 2 - ((yy - 1310) / 60) ** 2); put(e, prop('door'), 620, 1306, h=1060, lit=.95); e.t = np.clip(e.t + .8 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, g); put(e, prop('lantern'), 200, 640, h=260, lit=1.1, sh=0); e.line([(200, 380), (200, 250), (290, 250)], 9)
    turn(e, 'guest', A, B2, 1.1, -.8)
finish()
