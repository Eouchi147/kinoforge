from storyplaces import *
begin('ayyub', ['It rained gold', 'on Job'], ("Read it in the Qur'an, 21:83 and 38:42", 'اقرأها في سورة الأنبياء وسورة ص'), verse={2: dict(part='021083', a=.3, b=13.7, ar='0-4 5-8 9-11', en=['And [mention] Job, when he called to his Lord,', '“Indeed, adversity has touched me, and you are', 'the Most Merciful of the merciful.”'], ref="Qur'an 21:83")})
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
def home(e, lit=.55, night=0., marks=0, beds=1, cups=0):
    room(e, .60, 1200, win=(820, 560, 120, 190), day=1 - .93 * night, seed=21); g = lit
    for i in range(cups): put(e, art(90, 90, ('M8 10L82 10L70 84L20 84Z', .8), ('e 45 10 37 9', .4)), 90 + 84 * (i % 6), 420 + 150 * (i // 6), h=74, lit=g + .3)
    if cups: [e.fill([(40, 422 + 150 * j), (600, 420 + 150 * j), (600, 442 + 150 * j), (40, 446 + 150 * j)], .5, edge=3) for j in range((cups + 5) // 6)]
    for i in range(beds): put(e, prop('bed'), 330 + 330 * i, 1330 + 90 * i, k=.86, lit=g + .2)
def wallmarks(e, n, x0=70, y0=250, dx=30, dy=128, per=30, s=74):
    r = np.random.default_rng(2)
    for i in range(int(n)): x, y = x0 + dx * (i % per) + r.uniform(-4, 4), y0 + dy * (i // per) + r.uniform(-7, 7); e.line([(x, y), (x + r.uniform(-7, 7), y + s + r.uniform(-9, 9))], 6)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, 1.7, 0, 0, 720); heaven(e, V, 1., f.t, .3, seed=2); flat(e, V, tone=(.3, 1.), far=900); cloth(e, 540, 1200, 420, min(1., .15 + u / 9)); gold(e, f.t)
@pic(push=(1, 1.07, 640, 800))
def _(e, u): home(e, .4); k = max(0., 1 - u / 2.2); k > .02 and gold(e, f.t, int(120 * k)); [e.line([(120 + 90 * i, 330), (120 + 90 * i, 366), (134 + 90 * i, 374)], 7) for i in range(5)]; e.line([(80, 330), (560, 326)], 9)
@pic(push=(1, 1.08, 540, 700))
def _(e, u): room(e, .56, 1290, lamp=(820, 1150, 330, 1.), t=f.t, seed=8); wallmarks(e, min(170, 120 + u * 9)); put(e, prop('bed'), 330, 1480, k=.9, lit=.6); lampdish(e, 830, 1290, 80, 1., f.t)
@pic(push=(1.05, 1.18, 540, 640))
def _(e, u):
    room(e, .70, 1700, lamp=(300, 800, 620, .95), t=f.t, seed=8, bricks=False); wallmarks(e, 60, 60, 240, 98, 330, 10, 230); x, y = 180 + 66 * u, 800 - 26 * u + 16 * math.sin(u * 3); a = .5 + .5 * abs(math.sin(u * 7))
    for d in (-1, 1): e.fill([(x, y - 6), (x + d * 92 * a, y - 74), (x + d * 104 * a, y - 10), (x + d * 48 * a, y + 34), (x, y + 18)], .92, lambda X, Y: Y + d * X * .5, edge=3)
    e.fill(arc(x, y, 9, 34, 0, 6.283, 20), .5, edge=2); e.line([(x - 3, y - 32), (x - 26, y - 62)], 3); e.line([(x + 3, y - 32), (x + 26, y - 62)], 3)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    k = on('water', 2.2, -.2); s = since('strike'); j = 3 * math.sin(f.t * 60) * (0 < s < .5); soil(e, .88, 1.1, 34, 5, wet=(540 + j, 830, 40 + 470 * k) if k > 0 else None)
    if k > .1:
        for i in range(26): p = (f.t * 1.4 + i * .618) % 1; a = i * 2.4; q = 60 + 170 * ((i * .37) % 1); X, Y = 540 + q * p * math.cos(a), 830 + q * .5 * p * math.sin(a) - 330 * k * 4 * p * (1 - p); e.fill(arc(X, Y, 8 + 7 * (1 - p), 12 + 8 * (1 - p), 0, 6.283, 14), 1.05, edge=2)
        ripples(e, 540, 830, 260 * k, f.t); ripples(e, 540, 830, 150 * k, f.t + .6)
@pic(push=(1, 1.05, 500, 850))
def _(e, u): home(e, .8, beds=1 + int(on('family', .3) > .5) + int(on('again', .3) > .5), cups=int(min(12, max(0, since('family') * 6)))) 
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
    x = 260 + 90 * u; room(e, .58, 1220, win=(170, 420, 130, 190), day=.9, seed=21, beam=False); L = np.exp(-((xx - 180 - x * .6) / 420) ** 2); e.t = (e.t * (.75 + .6 * L)).astype(np.float32); e.fill([(-9, 1090), (W + 9, 1086), (W + 9, 1150), (-9, 1156)], .84, edge=4); bowl(e, 300, 1092, 190); bowl(e, 780, 1092, 190); r = np.random.default_rng(4)
    for i in range(46): a, q = r.uniform(3.14, 6.283), r.uniform(0, 1) ** .5; put(e, locust(), 780 + 160 * q * math.cos(a), 946 + 76 * q * math.sin(a), h=44, rot=r.uniform(-40, 40), flip=i % 2, mid=True, sh=0, edge=2, wash_=.75)
finish()
