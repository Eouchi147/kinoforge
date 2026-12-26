from storyplaces import *
begin('archers', ['Do not', 'leave the hill'], ('Read it in Sahih al-Bukhari, 3039', 'اقرأها في صحيح البخاري'))
R_ = np.random.default_rng(5); HX, HZ = 0., 62.
h = lambda X, Z: dem(X, Z, 'uhud', look=8, rough=1.2) - 597 + 9.5 * np.exp(-(((X - HX) / 25) ** 2 + ((Z - HZ) / 19) ** 2) ** 1.25) * (1 + .05 * fbm(X, Z, 11, 4)) + .025 * fbm(X, Z, 4, 3)
def hill(e, x=0., z=0., up=2.2, hz=800, f_=1750, day=.95, sun=(-.8, .42, -.3), clouds=.35, tone=(.05, 1.), **q): V = cam(h, x, up, z, 0, hz, f_); heaven(e, V, day, f.t, clouds, seed=4, **q); land(e, V, h, sun=sun, far=14000, haze=15000, tone=tone); return V
def bows(e, V, show=lambda i: 1., lean=lambda i: 0., n=50, lit=1., w=17.):
    for i in range(n):
        k = show(i)
        if k > 0: X = (i - (n - 1) / 2) * w * 2 / n; stand(e, V, h, bow(), X, HZ - 2 + 1.0 * math.sin(i * 1.9), 2.7 * k, rot=lean(i), lit=lit, sh=.2, flip=i % 2 > 0, edge=2)
@pic(push=(1, 1, 540, 800))
def _(e, u): V = hill(e, z=24 + .6 * u, up=1.3, hz=1010, f_=1500); bows(e, V)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    V = hill(e, x=2 + .2 * u, z=27, up=1.3, hz=1060, f_=1500); bows(e, V); gulls(e, f.t, 6, 540, 330, 380, 120); r = np.random.default_rng(2)
    for i in range(5): a = f.t * .5 * (1 + .1 * i) + i * 1.25; X, Z = 16 * math.cos(a) + 3, 52 + 10 * math.sin(a); x, y, k = V.xy(X, Z, ground(h, X, Z)); e.dark(cv2.GaussianBlur(cv2.fillPoly(np.zeros((Hh, W), np.float32), [np.int32(arc(x, y, 1.5 * k, .30 * k, 0, 6.283, 20))], 1.), (0, 0), 4), .7)
@pic(push=(1, 1, 540, 900))
def _(e, u):
    V = cam(h, 0, 6.5, HZ + 24, 0, 720, 1500); heaven(e, V, .95, f.t, .35, seed=7); land(e, V, h, sun=(-.8, .42, -.3), far=14000, haze=15000, tone=(.05, 1.)); k = on('winning', 5, -1.5); r = np.random.default_rng(1)
    for i in range(56): z = V.z + r.uniform(16, 44) + 20 * k * (1 if i % 2 else .55); x = r.uniform(-11, 11); run = i % 2; stand(e, V, h, shield(), x + (1.5 * k * r.uniform(-1, 1) if run else 0), z + (8 if run else 0), 1.5, rot=(50 * k * r.uniform(-1, 1) if run else 6 * math.sin(f.t * 5 + i)), sh=.3, edge=2)
    [dust(e, *V.xy(x, V.z + 40 + 20 * k)[:2], 260, 90, .35 + .3 * math.sin(f.t + x), i) for i, x in enumerate((-12, -2, 9))]
@pic(push=(1, 1, 540, 900))
def _(e, u):
    V = cam(h, -.4 + .10 * u, 2.4, HZ + 40, 0, 640, 1500); heaven(e, V, .95, f.t, .35, seed=9); land(e, V, h, sun=(-.8, .42, -.3), far=14000, haze=15000, tone=(.05, 1.)); r = np.random.default_rng(8)
    L = [(shield(), .8, .9)] * 9 + [(saddle(), .6, 1.), (bag(), .55, .9), (helmet(), .32, 1.)] * 5; L = [(r.uniform(6, 40), r.uniform(-1, 1), p, m, l, r.uniform(-24, 24)) for p, m, l in L]
    for z, x, p, m, l, a in sorted(L, key=lambda q: -q[0]): stand(e, V, h, p, x * (1.2 + z * .32), V.z + z, m, rot=a, lit=l)
    x, y, k = V.xy(.5, V.z + 5.2, ground(h, .5, V.z + 5.2)); chest(e, x, y, 1.25 * k, 0, 1., .8); g = np.random.default_rng(3); [e.fill(arc(x + g.uniform(-.62, .62) * k, y + g.uniform(-.02, .26) * k, 13, 6, 0, 6.283, 14), 1., edge=2) for _ in range(60)]; e.w[int(y - .5 * k):int(y + .3 * k), int(x - .7 * k):int(x + .8 * k)] = .35
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    V = hill(e, z=HZ - 13, up=1.4, hz=900, f_=1500, sun=(-.8, .4, .1)); d = on('went', 1.2)
    for i in range(-4, 5):
        a = 0 if i == 0 else (7 * math.sin(f.t * (6 + i % 3) + i * 2) * min(1, u / 2) * (1 - d) + (64 + 9 * i % 20) * (1 if i > 0 else -1) * e_(d * 1.6 - .1 * abs(i))); stand(e, V, h, bow(), i * .95, V.z + 6.2 + (0 if i == 0 else .5 * abs(math.sin(i * 2.4))), 1.75, rot=a, lit=1. if i == 0 else .8)
    label('Abdullah ibn Jubayr,', 540, 170, 56, on('commander', .7), side='c'); label('their commander', 540, 236, 50, on('commander', .7, .2), side='c', ar='عبد الله بن جبير')
@pic(push=(1, 1, 540, 800))
def _(e, u):
    V = hill(e, z=HZ - 40 - .4 * u, up=5, hz=720, f_=1900, sun=(-.8, .35, .2), day=.8); bows(e, V, show=lambda i: 1. if i % 6 == 2 or i in (24, 25) else 0., lean=lambda i: 12 * math.sin(i))
    for j in range(7): P = [V.xy(X, Z, ground(h, X, Z))[:2] for X, Z in [(-12 + 4 * j + 2.2 * q * (j - 3) * .5 + .5 * math.sin(q * 3 + j), HZ - 4 - 20 * q) for q in np.linspace(0, 1, 12)]]; steps_(e, P, .42, dk=.2)
    k = since('horsemen')
    if k: [dust(e, *V.xy(-8 + 4.6 * k - 4 * i, HZ - 22, ground(h, -8, HZ - 22))[:2], 300, 110, .6, i) for i in range(4)]; [stand(e, V, h, prop('horse'), -7 + 4.6 * k - 2.6 * (i // 2) - (i % 2) * 1.2, HZ - 22 + 3 * (i % 2) + 1.2 * math.sin(i * 2), 2.5, up=.12 * abs(math.sin(f.t * 9 + i * 1.3)), rot=3 * math.sin(f.t * 9 + i), lit=.7, sh=.3) for i in range(9, -1, -1)]
@pic(push=(1, 1.07, 540, 900))
def _(e, u):
    soil(e, .84, .22, 26, 6); e.t *= (.55 + .6 * np.exp(-((xx - 300) / 700) ** 2 - ((yy - 600) / 700) ** 2)); put(e, helmet(True), 380, 760, h=430, rot=-24); bowl(e, 800, 1000, 170, 1.); a = on('cut', 2.); e.fill(arc(800, 862, 150, 30, 0, 6.283, 40), lambda X, Y: .75 - .55 * a * np.exp(-((X - 800) / 90) ** 2), lambda X, Y: Y + 3 * np.sin(X / 20 + f.t * 2))
    put(e, art(420, 200, ('M0 20L330 0L350 40L420 60L390 110L410 160L20 190Z', .74), *[(f'M{8 * i} {18 - i * .4}l14 164', .3, 4) for i in range(1, 40)], ('M330 0L350 40L420 60L390 110L410 160L300 172Q340 90 330 0Z', .06)), 330, 1200, h=230, rot=8, mid=True)
@pic(push=(1.06, 1, 540, 760))
def _(e, u): V = hill(e, z=26, up=1.2, hz=1040, f_=1500, day=.55, sun=(.9, .16, .5), clouds=.7, tone=(.02, .30), ); bows(e, V, show=lambda i: 1. if i % 7 == 3 else 0., lean=lambda i: 38 * math.sin(i * 1.7), lit=.25)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    tentin(e, f.t, .0, (330, 1010, 330, .4 + .6 * on('hide', 1.6)), gap=(800, 1000, 0)); e.fill([(-9, 1236), (W + 9, 1236), (W + 9, 1284), (-9, 1284)], .5, edge=4); sheetof(e, 'uhud', 660, 1236, 560, 4); lampdish(e, 250, 1236, 90, 1., f.t); x = 700 + 60 * math.sin(f.t * .7); e.dark(cv2.GaussianBlur(cv2.line(np.zeros((Hh, W), np.float32), (int(x), 200), (int(x - 190), 1290), 1., 16), (0, 0), 5), .5)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    V = hill(e, z=HZ - 34 + .2 * u, up=1.6, hz=1030, f_=1500); T0 = at(0.6); D = (f.stop[f.k] - T0 - 1.5) / 50; bows(e, V, show=lambda i: 1. if i % 6 == 2 or i in (24, 25) else e_((f.t - T0 - i * D) / .9), lean=lambda i: 60 * (1 - e_((f.t - T0 - i * D) / .9)) if not (i % 6 == 2 or i in (24, 25)) else 12 * math.sin(i) * (1 - e_((f.t - T0 - i * D) / .9)))
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = cam(h, 0, 2.3, HZ + 30, 0, 560, 1500); heaven(e, V, .0, f.t, .4, stars=1., seed=4); land(e, V, h, sun=(0, .5, -.2), far=9000, haze=9000, tone=(.05, .22), grain=0); L = [(3.1 * math.sin(a), V.z + 8.2 + 2.5 * math.cos(a), i) for i, a in enumerate(np.linspace(.39, 6.673, 9)[:-1])]
    for X, Z, i in sorted(L, key=lambda q: -q[1]):
        if Z < V.z + 8.2 and i >= 0 and X == 0: continue
        if Z > V.z + 8.2 - 1e-6: stand(e, V, h, foodbowl() if i % 2 else prop('cushion'), X, Z, .34 if i % 2 else .7, lit=1., sh=.3)
    x, y, k = V.xy(0, V.z + 8.2, ground(h, 0, V.z + 8.2)); fire(e, x, y, 150, f.t)
    [stand(e, V, h, foodbowl() if i % 2 else prop('cushion'), X, Z, .34 if i % 2 else .7, lit=.85, sh=.3) for X, Z, i in L if Z < V.z + 8.2 - 1e-6 and i != 4]
@pic(push=(1, 1, 540, 800))
def _(e, u): V = hill(e, z=22 + .4 * u, up=1.3, hz=1010, f_=1500, day=.95, sun=(-.7, .4, .1), clouds=.45); bows(e, V); steps_(e, [V.xy(X, Z, ground(h, X, Z))[:2] for X, Z in [(2.2 * math.sin(q * 3), V.z + 4 + 36 * q) for q in np.linspace(0, 1, 16)]], .8, dk=.25)
finish()
