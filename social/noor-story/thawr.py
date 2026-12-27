from storyplaces import *
begin('thawr', ['Two men in a cave,', 'and the hunters above'], ("Read it in the Qur'an, 9:40", 'اقرأها في سورة التوبة'))
G = lambda X, Z: X * 0.
top = lambda X, Z: 13 * np.exp(-(np.hypot((X - 1) / 26, (Z - 44) / 15)) ** 3.2) * (.80 + .36 * ridges(X, Z, 26, 7, .5, 4)) + .3 * fbm(X, Z, 9)
def night(g): heaven(g, None, .10, f.t, .4, stars=1., seed=4)
def dawnv(g): V = View(0, 160, 0, 0, 900); heaven(g, V, .8, f.t, .5, seed=6); land(g, V, lambda X, Z: 220 * ridges(X, Z, 900, 7, .5, 2) - 60, sun=(-.6, .4, -.2), near=30, far=12000, haze=9000, tone=(.10, 1.))
def hills(g): V = View(0, 60, 0, 0, 690, 1000); heaven(g, V, .8, f.t, .5, seed=6); land(g, V, lambda X, Z: 190 * step(150, 700, Z) * ridges(X, Z, 420, 7, .5, 2) + 5 * fbm(X, Z, 90.), sun=(-.6, .4, -.2), far=6000, haze=4500, tone=(.08, .74))  # the mountains outside, once the hunters are gone
def low(e, gap=1., view=dawnv, y=560, tint=.40): return incave(e, view, gap, f.t, 560, y + 60, 420, 235, .05, False, tint, 5, patch=False)
def feet(e, n=3, dx=0., sc=1., back=False, lift=lambda i: 0.):  # the hunters, as far as the roof of the cave lets us see them
    for i in range(n):
        x = 270 + 290 * i + dx * (1 if i % 2 else 1.1)
        for s in (-1, 1):
            X, y = x + 60 * s, 800 - lift(i) * (s > 0); w = 40; e.fill([(X - w, 300), (X + w, 300), (X + w * .8, y - 90), (X - w * .8, y - 90)], .30 + .08 * (i % 2), lambda A, B: B + 6 * np.sin(A / 9), edge=4); d = -1 if back else 1; e.fill(curve([(X - 36, y - 104), (X + 36, y - 104), (X + 42, y - 30), (X + 50, y + 4), (X - 50, y + 4), (X - 42, y - 30)], 30), .55, lambda A, B: B, edge=4); e.fill([(X - 58, y), (X + 58, y), (X + 58, y + 17), (X - 58, y + 17)], .10, edge=3); [e.line([(X - 46, y - 30), (X + (0 if back else 8 * s), y - 62), (X + 46, y - 30)], 8)]
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e): h = lambda X, Z: dunes(X, Z, 4, 80, 3) * step(20, 60, Z); V = View(0, 4.2, 0, 0, 640, 1400); heaven(e, V, .55, f.t, .6, seed=3); land(e, V, h, sun=(-.6, .3, .3), far=3000, haze=2500, tone=(.08, 1.)); stones(e, V, h, 30); [stand(e, V, h, prop('camel', 1., False), (i - 4.5) * 2.7 + (j % 2) * 1.3, 14 + 6.0 * j, 2.4, lit=.62, sh=.3, up=.03 * math.sin(f.t * 2 + i + j), edge=2) for j in range(9, -1, -1) for i in range(10)]
    def B2(e): V = View(0, 1.7, .4 * u, 0, 740, 1350); heaven(e, V, .10, f.t, .3, stars=1., seed=5); flat(e, V, tone=(.03, .44)); street(e, V, 5.0, 8, .44, 10)
    turn(e, 'prophet', A, B2, 1.3, -.6)
@pic(push=(1, 1.02, 540, 850))
def _(e, u):
    def A(e):
        P = chart(e, 40.6, 22.9, 190); m, d = P(39.826, 21.42), P(39.61, 24.47); spot(e, *m, 15); spot(e, *d, 15); label('Makkah', m[0] + 34, m[1] + 6, 60, ar='مكة'); label('Madinah', d[0] + 34, d[1] - 10, 60, ar='المدينة'); k = on('north', 1.4, -.5); q = [(m[0] + (d[0] - m[0]) * a + 60 * math.sin(a * 5) * (1 - a), m[1] + (d[1] - m[1]) * a) for a in np.linspace(.06, .94, 16)]; [e.line([q[i], q[i + 1]], 7) for i in range(int(15 * k)) if i % 2 == 0]; s = on('south', 1.); route(e, [m, (m[0] - 6, m[1] + 24), (m[0] + 6, m[1] + 48), (m[0] + 2, m[1] + 74)], s, 10)
    def B2(e):
        V = View(0, 2.4, 0, 0, 1080, 1500); heaven(e, V, .22, f.t, .5, stars=.8, seed=9); q = lambda X, Z: 52 * np.exp(-(np.hypot(X - 2, Z - 130) / 58) ** 2) * (.7 + .5 * ridges(X, Z, 46, 7, .5, 6)) + .6 * fbm(X, Z, 12); land(e, V, q, sun=(-.8, .4, -.2), far=3000, haze=3000, tone=(.03, .55)); c = since('climb', -.6)
    turn(e, 'climb', A, B2, 1.3, -.8)
@pic(push=(1, 1.06, 560, 900))
def _(e, u):
    def A(e):
        k = on('tears', 1.2, -.2); q = on('tie', 1.2, -.3); boards(e, .56, (260, 520, 760)); put(e, bag(), 560, 800, h=560, mid=True, lit=1.)
        for s in (-1, 1):
            g = 40 * k * s; P = curve([(120, 380 + g * .6), (400, 330 + g), (700, 372 + g), (980, 340 + g * .6)], 50, False); T = curve([(300, 640), (430, 612 + 18 * s), (600, 630 + 20 * s), (840, 600)], 50, False); P = P * (1 - q) + T * q; w = 46 - 12 * k; e.fill(np.vstack([P + (0, -w if s < 0 else 0), (P + (0, 0 if s < 0 else w))[::-1]]), .84 - .3 * (s > 0), lambda X, Y: X * .6 + Y, edge=4)
    def B2(e): low(e, 1., night, 600); bowl(e, 540, 1330, 190, .9); e.fill(arc(540, 1176, 168, 32, 0, 6.283, 50), 1.04, edge=3); e.w = np.maximum(e.w, 0)
    turn(e, 'dark', A, B2, 1.2, -.9)
@pic(push=(1, 1.06, 540, 800))
def _(e, u):
    V = View(0, 2.0, 15, 0, 1120, 1450); heaven(e, V, .85, f.t, .6, seed=10); land(e, V, top, sun=(-.7, .5, .0), far=1500, haze=2500, tone=(.05, .95)); stones(e, V, top, 30); x, y, s = V.xy(1, 29, ground(top, 1, 29)); e.fill(curve([(x - 2.9 * s, y + .1 * s), (x - 2.2 * s, y - .9 * s), (x - .3 * s, y - 1.35 * s), (x + 1.9 * s, y - 1.0 * s), (x + 2.8 * s, y + .1 * s)], 50), .02, edge=5); k = on('hunters', 2., -.8)
    for i in range(9): X = -7.4 + 1.9 * i + .3 * math.sin(i * 3); Z = crest(V, top, X, 32, 60) - .2; stand(e, V, top, person(i, .06), X, Z, 2.1, up=-3.5 * (1 - k), lit=.9, sh=0); xx_, yy_, s2 = V.xy(X + .7, Z, ground(top, X + .7, Z) - 3.5 * (1 - k)); k > .6 and e.line([(xx_, yy_), (xx_ + 6, yy_ - 2.7 * s2)], 5)
@pic(push=(1, 1.07, 560, 640))
def _(e, u): low(e, 1., lambda g: (dawnv(g), feet(g, 3, 0, lift=lambda i: 9 * max(0, math.sin(f.t * 1.7 + i * 2))))); [e.fill(arc(420 + 70 * i, 720 + (f.t * 520 + 170 * i) % 620, 4, 5, 0, 6.283, 8), .8) for i in range(6)]
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e): cavern(e, (560, 1500, 520, .55), f.t, .05); e.w *= 0
    def B2(e): V = View(0, 2.2, 0, 0, 760); blank(heaven(e, V, .35, f.t, .3, stars=.7, seed=12)); land(e, V, lambda X, Z: 60 * step(150, 420, Z) * ridges(X, Z, 150, 6, .5, 4) - 1, sun=(-.6, .4, -.2), far=3000, haze=2500, tone=(.04, .6)); sea(e, V, f.t, 0, .05, 14, far=3000, haze=2500, tone=(.10, .62), wind=.1)
    turn(e, 'calm', A, B2, 1.8, -.8)
@pic(push=(1, 1.08, 560, 700))
def _(e, u): low(e, .42 + .12 * min(1, u / 3), hills, tint=.12); [e.fill(arc(500 + 50 * math.sin(f.t * .3 + i * 1.7) + 26 * i - 200, 760 + 60 * i + 20 * math.sin(f.t * .5 + i), 3, 3, 0, 6.283, 8), 1.05) for i in range(10)]
@pic(push=(1.06, 1, 560, 640))
def _(e, u): k = on('turned', .8, -.3); w = since('walked', -.2); low(e, 1., lambda g: (dawnv(g), feet(g, 3, 330 * w, back=k > .5, lift=lambda i: 26 * abs(math.sin(w * 5 + i)) * (w > 0))))
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    def A(e): V = View(0, 8, -2, 0, 520, 1350); heaven(e, V, .95, f.t, .5, seed=6); flat(e, V, tone=(.25, 1.)); town(e, V, 40, (-44, 38), (24, 130), 1., 12, open_=1.); [palm(e, *V.xy(X, Z)[:2], 8 * V.xy(X, Z)[2], f.t, .08, i) for i, (X, Z) in enumerate(((-9, 30), (9, 26), (-4, 44), (14, 40), (-18, 50), (3, 60)))]; gulls(e, f.t, 7, 540, 260, 380, 46)
    def B2(e): low(e, .54, hills, tint=.12)
    turn(e, 'everything', A, B2, 1.5, -.5)
def roofs(g): heaven(g, None, .35 + .6 * on('remember', 3, -.5), f.t, .5, seed=8); g.fill([(-9, 660), (W + 9, 656), (W + 9, Hh), (-9, Hh)], .7, lambda X, Y: Y, edge=3); [palm(g, x, 676, h, f.t, .12, i) for i, (x, h) in enumerate(((720, 260), (900, 210)))]; [put(g, house(i), x, 690, h=h, lit=.85, edge=2) for i, x, h in ((1, 800, 130), (2, 912, 110))]
@pic(push=(1, 1.07, 640, 760))
def _(e, u): d = on('remember', 3, -.5); room(e, .50, 1250, win=(800, 520, 140, 210), view=roofs, day=.30 + .55 * d, seed=31, beam=False, bricks=False); put(e, prop('bed'), 330, 1370, k=1.0, lit=.55 + .45 * d); put(e, prop('phone', 1., False), 700, 1420, h=60, rot=90, sh=.2) if 0 else None
finish()
