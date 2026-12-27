from storyplaces import *
begin('ayyub', ['It rained gold', 'on Job'], ("Read it in the Qur'an, 21:83 and 38:42", 'اقرأها في سورة الأنبياء وسورة ص'), verse={2: dict(part='aaqib-021083', a=0.00, b=16.22, t=[0.0, 7.55, 12.7], ar='0-4 5-8 9-11', en=['And [mention] Job, when he called to his Lord,', '“Indeed, adversity has touched me, and you are', 'the Most Merciful of the merciful.”'], ref="Qur'an 21:83")})
r0 = np.random.default_rng(3); LOC = [(r0.uniform(-60, W + 60), r0.uniform(0, 1), r0.uniform(.5, 1.5), r0.uniform(0, 6.28)) for _ in range(120)]
@functools.lru_cache(None)
def locust(): return art(260, 120, ('M10 70Q30 40 70 46L230 60Q256 70 230 80L70 96Q24 100 10 70Z', .86), ('M70 46L250 22L226 60Z', .98), ('M80 50L190 4L216 40Z', .92), ('M150 84L196 30L214 100', .3, 6), ('M90 92L76 118', .3, 5), ('M116 92L108 118', .3, 5), ('M20 54L-6 20', .3, 4), ('c 32 64 6', .1))
def gold(e, t, n=120, y1=1500, k=1., v=300.):  # locusts of gold come down, turning
    for i, (x, p, s, a) in enumerate(LOC[:n]):
        y = ((p * 1900 + v * s * t) % 1900) - 120
        if y < y1: put(e, locust(), x + 30 * math.sin(t * 1.3 + a), y, h=62 * s * k, rot=24 * math.sin(t * 2.2 + a), flip=a > 3, mid=True, sh=0, edge=2, wash_=.75)
def cloth(e, x, y, w, heap): 
    e.fill(curve([(x - w, y), (x - w * .5, y + w * .16), (x, y + w * .22), (x + w * .6, y + w * .15), (x + w, y - 6), (x + w * .5, y - w * .16), (x - w * .5, y - w * .15)], 80), .86, lambda X, Y: Y + 12 * np.sin(X / 60), edge=4); r = np.random.default_rng(6)
    for i in range(int(130 * heap)): a, q = r.uniform(0, 6.283), r.uniform(0, 1) ** .6; X, Y = x + w * .66 * q * math.cos(a), y + w * .10 * q * math.sin(a) - w * .30 * heap * (1 - q) * r.uniform(.6, 1); put(e, locust(), X, Y, h=48, rot=r.uniform(-50, 50), flip=i % 2, mid=True, sh=0, edge=2, wash_=.75)
def farm(e, green=0., day=1., stars=0., full=0., hz=700):  # Job's land; green: 0 dry, 1 alive again; full: how many of its houses and trees are back
    V = View(0, 5.5, 0, 0, hz, 1200); heaven(e, V, .92 * day, f.t, .4, seed=21, stars=stars); h = lambda X, Z: 52 * step(100, 280, Z) * ridges(X, Z, 170, 6, .5, 61) + .25 * fbm(X, Z, 20.); land(e, V, h, sun=(-.6, .40, -.3), far=2200, haze=1500, tone=(.06 + .10 * day, .26 + .72 * day)); r = np.random.default_rng(17)
    T = sorted(((z + r.uniform(-1.5, 1.5), x + r.uniform(-1.5, 1.5)) for z in np.linspace(15, 62, 7) for x in np.linspace(-.5, .5, 5) * (7 + .7 * z)), reverse=True)
    town(e, V, 9, (-20, 20), (46, 74), lit=.25 + .75 * day, seed=23, hgt=h, open_=.6 * (1 - green), h=(2.8, 4.))
    for i, (z, x) in enumerate(T):
        q = e_(full * 2.4 - 1.4 * ((i * .618) % 1)); stand(e, V, h, tree(i % 5, 0., 800, 620), x, z, 3.6, lit=.25 + .75 * day, edge=3 if z < 30 else 2, sh=.3) if q < .5 else stand(e, V, h, tree(i % 5, 1., 800, 620), x, z, 3.6 + .8 * q, lit=.25 + .75 * day, edge=3 if z < 30 else 2, sh=.35)
def wallmarks(e, n, x0=70, y0=250, dx=30, dy=128, per=30, s=74):
    r = np.random.default_rng(2)
    for i in range(int(n)): x, y = x0 + dx * (i % per) + r.uniform(-4, 4), y0 + dy * (i // per) + r.uniform(-7, 7); e.line([(x, y), (x + r.uniform(-7, 7), y + s + r.uniform(-9, 9))], 6)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, 1.7, 0, 0, 720); heaven(e, V, 1., f.t, .3, seed=2); flat(e, V, tone=(.3, 1.), far=900); cloth(e, 540, 1200, 420, min(1., .15 + u / 9)); gold(e, f.t)
@pic(push=(1, 1.07, 640, 800))
def _(e, u): farm(e, 0., .62 + .30 * math.cos(u * 1.7)); k = max(0., 1 - u / 2.2); k > .02 and gold(e, f.t, int(120 * k))
@pic(push=(1, 1.08, 540, 700))
def _(e, u): farm(e, 0., .16, 1., hz=820)
@pic(push=(1.05, 1.18, 540, 640))
def _(e, u):
    # one line on the wall for every month of eighteen years; the light of the days goes over them
    room(e, .84, 1700, day=1., t=f.t, seed=8, bricks=False); wallmarks(e, 216, 66, 170, 27, 172, 36, 118); d = .5 + .5 * np.sin(xx / 420. - u * 2.2); e.t = (e.t * (.66 + .34 * d)).astype(np.float32)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    k = on('water', 2.2, -.2); s = since('strike'); j = 3 * math.sin(f.t * 60) * (0 < s < .5); soil(e, .88, 1.1, 34, 5, wet=(540 + j, 830, 40 + 470 * k) if k > 0 else None)
    if k > .1:
        r = np.random.default_rng(4)
        for i in range(110): p = (f.t * (1.2 + .4 * r.uniform()) + r.uniform()) % 1; a = r.uniform(0, 6.283); q = 40 + 210 * r.uniform() ** .7; X, Y = 540 + q * p * math.cos(a), 830 + q * .5 * p * math.sin(a) - 300 * k * 4 * p * (1 - p) * r.uniform(.6, 1.); w = r.uniform(4, 9) * (1.3 - .5 * p); e.fill(arc(X, Y, w, w * 1.4, 0, 6.283, 12), 1.05, edge=1)
        ripples(e, 540, 830, 260 * k, f.t); ripples(e, 540, 830, 150 * k, f.t + .6)
@pic(push=(1, 1.05, 500, 850))
def _(e, u): k = min(1., max(0., since('healed', -.8)) / 4.); farm(e, k, .80 + .20 * k, full=k)
@pic(push=(1, 1.06, 540, 950))
def _(e, u):
    soil(e, .74, .3, 30, 9); e.fill(arc(560, 950, 470, 400, 0, 6.283, 90), .12, soft=16); e.fill(arc(540, 920, 460, 390, 0, 6.283, 90), .74, lambda X, Y: np.hypot(X - 540, Y - 920) * .9, edge=5); g = E(1.); heaven(g, None, .75, f.t, .4, seed=3); gold(g, f.t, int(110 * on('washing', 9)), 1800, 1.1, -170); P = arc(540, 920, 392, 330, 0, 6.283, 90); m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255); q = m > 0
    for a in ('t', 'v', 'o', 'w'): getattr(e, a)[q] = getattr(g, a)[q]
    e.t[q] *= .86; e.v[q] += (9 * np.sin(np.hypot(xx - 540, yy - 920) / 26 - f.t * 3))[q]; e.line(np.vstack([P, P[:1]]), 6); gold(e, f.t + 3, int(26 * on('fall', 2)), 700)
@pic(push=(1.04, 1.12, 560, 950))
def _(e, u):
    V = View(0, 1.7, 0, 0, 560); heaven(e, V, 1., f.t, .3, seed=2); flat(e, V, tone=(.3, 1.), far=900); cloth(e, 500, 1090, 440, 1.); k = min(1., u / 1.6); a = min(u, 3.4) * 460 * (1 - min(u, 3.4) / 7); put(e, locust(), 820 + 60 * k, 1000 + 290 * k ** 2, h=110, rot=a, mid=True, edge=3, wash_=.8); e.lamp(880, 1290, 90, .4)
@pic(push=(1, 1.07, 540, 900))
def _(e, u):
    x = 260 + 90 * u; room(e, .58, 1220, win=(170, 420, 130, 190), day=.9, seed=21, view=lambda g: yardview(170, 620, 80, 1., f.t)(g)); L = np.exp(-((xx - 180 - x * .6) / 420) ** 2); e.t = (e.t * (.75 + .6 * L)).astype(np.float32); e.fill([(-9, 1090), (W + 9, 1086), (W + 9, 1150), (-9, 1156)], .84, edge=4); bowl(e, 300, 1092, 190); bowl(e, 780, 1092, 190); r = np.random.default_rng(4)
    for i in range(46): a, q = r.uniform(3.14, 6.283), r.uniform(0, 1) ** .5; put(e, locust(), 780 + 160 * q * math.cos(a), 946 + 76 * q * math.sin(a), h=44, rot=r.uniform(-40, 40), flip=i % 2, mid=True, sh=0, edge=2, wash_=.75)
finish()
