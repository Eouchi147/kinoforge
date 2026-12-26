from storyplaces import *
begin('bedouin', ['The man who used', 'the mosque as a toilet'], ('Read it in Sahih al-Bukhari, 220 and 6010', 'اقرأها في صحيح البخاري'))
@pic(push=(1, 1.05, 540, 900))
def _(e, u): V = mosque(e); x, y, k = V.xy(0, 4.6); w = 7 * math.sin(u * 13) * math.exp(-u * .9); put(e, stick(), x, y + 6, h=1.75 * k, rot=5 + w); e.fill(arc(x, y + 8, 60, 13, 0, 6.283, 30), .3, edge=2)
@pic(push=(1, 1.07, 640, 950))
def _(e, u):
    room(e, .62, 1010, win=(860, 520, 190, 490), day=1., seed=5, beam=False); L = np.exp(-((xx - 780) / 560) ** 2); e.t = np.where(yy > 1012, e.t * (.6 + 1.1 * L), e.t).astype(np.float32); [put(e, flatsandals(), 110 + 190 * i, 1130, h=170, mid=True, lit=.95, rot=2 * (i % 2)) for i in range(3)]; put(e, flatsandals(), 800, 1230, h=330, rot=-22, mid=True, lit=.8); r = np.random.default_rng(1); [e.fill(arc(r.uniform(620, 980), r.uniform(1080, 1390), 5, 3, 0, 6.283, 8), .2) for _ in range(70)]; lift(e, 130)
@pic(push=(1, 1.04, 700, 900))
def _(e, u):
    k = on('corner', 1.5, 1.); V = View(0, 1.9, 0, .55 * k, 640, 1350); hall(e, View(0, 1.9, 0, 0, 640, 1350), 10, 24, 3.6, 'palm', 5, .8, door=(0, 1.3, 2.6)) if k < .02 else None
    if k >= .02: room(e, .50, 1150, seed=14); e.t *= (.95 - .5 * np.clip((xx - 300) / 900, 0, 1)); e.line([(760, -9), (764, 1150)], 6); e.t = np.where((xx > 762) & (yy < 1150), e.t * .62, e.t).astype(np.float32)
    P = [(330, 1500), (420, 1300), (560, 1210), (690, 1172)] if k >= .02 else [(620, 1900), (560, 1500), (640, 1230), (800, 1080), (930, 1010)]; steps_(e, P, 1.5 if k < .02 else 1.2, n=u * 2.4 if k < .02 else 99, dk=.22)
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    V = mosque(e, up=2.4, hz=560); r = np.random.default_rng(7); q = min(1., u / .8); L = [(r.uniform(-2.7, 2.7), r.uniform(5.2, 13), 0) for _ in range(17)]; pairs(e, V, [(x + 1.2 * (1 - q) * (-1 if x < 0 else 1), z, 38 + r.uniform(-9, 9)) for x, z, _ in L], .34)
    dust(e, 560, 1150, 900, 360, .42 * math.exp(-u * .5), 2)
@pic(push=(1, 1.06, 700, 900))
def _(e, u):
    V = mosque(e, up=2.4, hz=560); r = np.random.default_rng(7); pairs(e, V, [(r.uniform(-2.7, 2.7), r.uniform(5.2, 13), 38 + r.uniform(-9, 9)) for _ in range(17)], .34); x = 90 + 280 * u; y = 690 + 70 * math.sin(u * 2.3) + 26 * math.sin(u * 7); e.fill(arc(x, y, 9, 6, 0, 6.283, 14), .04); s = 13 * abs(math.sin(f.t * 60)) + 5; [e.fill(arc(x - 3, y - s * .5, 11, s * .5, 0, 6.283, 12), .95, edge=1)]
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = mosque(e, up=2.3, hz=520, lit=.62); k = on('for', 1.6); x0, y0, s = V.xy(0, 5.1); g = max(.05, k); P = [(-.62, 4.9), (.62, 4.9), (.62, 4.9 + 2.1 * g), (-.62, 4.9 + 2.1 * g)]; quad(e, V, [(a, b, .01) for a, b in P], .95, lambda X, Y: Y + X * .2, 4); quad(e, V, [(a * .82, 5. + (b - 4.9) * .9, .015) for a, b in P], .62, lambda X, Y: X, 3); quad(e, V, [(a * .66, 5.1 + (b - 4.9) * .8, .02) for a, b in P], .98, lambda X, Y: Y, 2)
    if k < .98: X, Y, s = V.xy(0, 4.9 + 2.1 * g); e.fill([(X - .64 * s, Y), (X + .64 * s, Y), (X + .64 * s, Y - .22 * s * (1 - k)), (X - .64 * s, Y - .22 * s * (1 - k))], .7, edge=3)
    e.w = np.maximum(e.w, .5 * np.exp(-((xx - 540) / 330) ** 2 - ((yy - 1150) / 240) ** 2)); e.t = e.t + .22 * np.exp(-((xx - 540) / 360) ** 2 - ((yy - 1150) / 260) ** 2)
@pic(push=(1, 1.05, 540, 1000))
def _(e, u):
    k = on('water', 1.6, .2); c = on('clean', 1.6); soil(e, .80, .5, 40, 12, wet=(470, 1130, 230 * (1 - c) + 20) if c < .98 else None); a = 96 * k; put(e, bucket(), 760 - 60 * k, 860, h=520, rot=-a, lit=.95)
    if .25 < k and c < .9: P = [(560, 800), (500, 830), (466, 930), (452, 1090), (548, 1100), (556, 1000), (584, 930)]; e.fill(curve(P, 60), .98, lambda X, Y: X + 6 * np.sin(Y / 24 - f.t * 14), edge=4); ripples(e, 500, 1110, 190, f.t)
@pic(push=(1, 1.05, 540, 900))
def _(e, u): V = mosque(e, up=2.4, hz=560); r = np.random.default_rng(7); k = min(1., u / 3); pairs(e, V, [(r.uniform(-2.7, 2.7), r.uniform(5.2, 13), 38 + r.uniform(-9, 9) + k * (r.uniform(-1, 1) * 170)) for _ in range(17)], .34)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    h = lambda X, Z: dunes(X, Z, 5, 60, 1) * step(9, 40, Z) + .02 * fbm(X, Z, 3); V = View(0, 1.5, 0, 0, 640); heaven(e, V, 0., f.t, .3, stars=1., moon=(800, 250)); land(e, V, h, sun=(.6, .5, .3), far=3000, haze=3000, tone=(.03, .40), grain=0); x, y, k = V.xy(.35, 5.4); fire(e, 640, y, 190, f.t); put(e, flatsandals(), 300, y + 90, h=250, rot=-14, mid=True, lit=.8); e.w = np.maximum(e.w, .5 * np.exp(-((xx - 480) / 330) ** 2 - ((yy - y) / 230) ** 2))
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    room(e, .80, 1180, win=(790, 620, 170, 560), day=.0, seed=30, beam=False); e.t = np.clip(e.t * 2.1, 0, 1.0).astype(np.float32); q = (abs(xx - 790) < 168) & (yy > 62) & (yy < 1180); e.t[q] = (.10 + .10 * (yy[q] / 1200)); e.w[:] = np.maximum(e.w, .12); put(e, group(300, 300, (art(300, 270, ('M64 6Q150 -14 236 6L270 250L30 250Z', .56), ('M54 76Q150 100 246 76', .1, 6), ('M44 170Q150 194 256 170', .1, 6), ('e 150 250 120 22', .4)), 150, 150)), 360, 1296, h=330, lit=1.); k = u * 40; r = np.random.default_rng(3); [e.fill(arc(360 + r.uniform(-150, 150), 1296 + r.uniform(-4, 50), 9, 5, 0, 6.283, 10), .4) for _ in range(9)]
finish()
