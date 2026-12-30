"""The Thread: Hajar. Ochre hemp lying on sand; two hills, one tree. The rose thread follows a dashed line that goes away, makes one firm knot and turns back by itself; then it runs seven times between the hills, and on the seventh line one blue stitch comes up."""
from thread import *
T = Talk('thread-hajar', [5, 4, 4, 4, 3, 3], hold={1: .4, 2: 2.6, 3: .5, 4: .9, 5: .6}); TOTAL = round(T.end + 5.9, 2); B = T.B + [T.end]
w = work = Work(3100, 5150, '#d6a868', 'hemp', 'red_sand', (.86, .74, .62), '#8a5c3a', '#c3935a', .24); ROSE, ROSE2, BROWN, EARTH, BLUE, SKY, SAND, OLIVE, WHITE, BLACK, GOLD = '#c4425c', '#e58a95', '#4b2b18', '#8a5a34', '#1f78b4', '#8fd0ee', '#e8c78f', '#77763c', '#f7f0e2', '#1c1a1d', '#e2a63c'
rn = np.random.default_rng(17); WX, WY = 960, 3330  # where the water will come up
for i in range(26): x, y = rn.uniform(100, 2850), rn.uniform(300, 5000); w.row([(x, y), (x + rn.uniform(60, 130), y - 14), (x + rn.uniform(170, 260), y)], ('#b88548', '#e3bb80')[i % 2], -6, -5, 24, 12, 7) if not (abs(x - WX + 60) < 560 and abs(y - WY) < 660) and not (200 < x < 1300 and 1550 < y < 2150) and not (1360 < x < 2700) and not (100 < x < 1150 and 900 < y < 1450) else None
# ---- 1 one tree, a few dates, a little water; a dashed line goes away
def tree(x, y, h, t0, t1):
    w.row([(x - 40, y + 6), (x - 10, y - h * .28), (x + 34, y - h * .56)], BROWN, t0, t0 + .3, 30, -14, 40); 
    for i, (a, b) in enumerate(((-260, -.70), (-130, -.86), (40, -.92), (190, -.84), (300, -.68))): w.row([(x + 20, y - h * .46), (x + a * .45, y + h * (b * .80)), (x + a, y + h * b)], BROWN, t0 + .25 + i * .05, t0 + .5 + i * .05, 24, -10, 17)
    m = Shape(840, 340).poly([(20, 200), (90, 100), (230, 40), (420, 14), (600, 44), (760, 110), (820, 210), (700, 268), (560, 236), (420, 282), (280, 240), (140, 280)]).m; w.fill(m, (x - 400, y - h - 30), '#5d5f2f', t0 + .4, t0 + 1.1, .5, 7, 30, edge=False, blend='#41441f'); w.seeds(m, (x - 400, y - h - 34), '#98975a', t0 + .8, t1, 520, 17, 6, 1.1); w.seeds(m, (x - 398, y - h - 40), '#b8b478', t0 + 1., t1 + .1, 170, 14, 5, .5)
tree(430, 3080, 640, -4, -1.6)
dt = Shape(200, 210).poly([(70, 44), (40, 90), (12, 150), (40, 198), (110, 204), (172, 192), (192, 146), (160, 88), (128, 44), (150, 12), (100, 22), (52, 10)]).m; w.fill(dt, (640, 2890), '#9a6a42', -2.4, -1.4, .7, 5.4, 44, blend='#69432a'); w.row([(704, 2938), (740, 2946), (774, 2938)], ROSE, -1.5, -1.4, 12, -4, 11); w.knots([(870 + a, 3080 + b) for a, b in ((0, 0), (-34, 10), (22, 22), (-12, 30))], '#6b2f1c', -1.4, -1.2, 27)
sk = Shape(330, 230).poly([(10, 40), (50, 26), (84, 60), (160, 40), (260, 56), (318, 120), (300, 190), (220, 222), (110, 216), (50, 170), (34, 90)]).m; skin = piece(sk, '#7d4d2c', lambda p: (p.fill(sk, (0, 0), '#8f5a34', 0, 1, .3, 5.6, 46, blend='#573320'), p.row([(110, 80), (200, 70), (270, 110)], SAND, 0, 1, 16, 7, 5), p.row([(36, 38), (62, 74)], ROSE, 0, 1, 10, -3, 11)), bevel=.6)
def water(t): u = go((t - T(9)) / 1.5); w.put(skin, 1060, 3096, 1 + .06 * u, .02, 1, about=(165, 224), squash=(1 + .10 * u, 1 - .60 * u), light=1 - .14 * u)
w.move(water, -9, 1e9, False)
TR = [(1190, 3010), (1430, 2650), (1470, 2050), (1270, 1400), (1060, 800), (940, 300), (900, -220)]
def prints(P, t0, t1):
    q = curve(P); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; st = []
    for i, g in enumerate(np.arange(0, d[-1], 62)): p = np.array([np.interp(g, d, q[:, 0]), np.interp(g, d, q[:, 1])]); e = np.array([np.interp(g + 5, d, q[:, 0]), np.interp(g + 5, d, q[:, 1])]) - p; e /= np.linalg.norm(e) + 1e-6; n = np.array([-e[1], e[0]]); c = p + n * (24 if i % 2 else -24); st += [[*(c + n * k * 9 - e * 14), *(c + n * k * 7 + e * 15), 14, *hexa('#855226'), 1.] for k in (-1, 1)] + [[*(c - e * 20 - n * 13), *(c - e * 20 + n * 13), 9, *hexa('#9a6431'), .8]]
    w.add(st, t0, t1)
w.row(TR, '#9a6431', -3.2, T(1, .6), 46, 30, 13); q = curve(TR); n = np.gradient(q, axis=0); n = np.stack([-n[:, 1], n[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None]; L = q - n * 92; d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; stop = np.searchsorted(d, 2060); go_ = L[np.searchsorted(d, 150):stop:40]
n0, m0 = w.now(), len(w.marks); w.words(T, 0, (740, 1600), 108, BROWN, t0=-1.2, t1=2., col2=ROSE, wide=960); del w.marks[m0:]; w.unpick(n0, w.now(), T(20) - .25, T(20, .45))  # these words are taken out where the city comes up
def heal(z, ta, tb): K = [None]; w.at(ta, lambda: K.__setitem__(0, w.C[z].astype(f32))); [w.at(tb + .06 * k, lambda a=1 / (6 - k): w.C.__setitem__(z, (w.C[z] * (1 - a) + K[0] * a).astype(np.uint8))) for k in range(6)]
heal(np.s_[M + 1490:M + 1960, M + 370:M + 1110], -1.3, T(20, .45))
w.trail(go_, ROSE, T(2, .1), T(5, .35), 14)
# ---- 2 one firm knot, and it turns round by itself
kn = go_[-1]; tk = T(6, .55)
for i, (a, l) in enumerate(((.4, 40), (1.6, 42), (2.6, 38), (1.0, 34))): w.row([kn + [-l * np.cos(a), -l * np.sin(a)], kn + [8, -6], kn + [l * np.cos(a), l * np.sin(a)]], ROSE if i % 2 else '#a32f48', tk + i * .12, tk + .1 + i * .12, 22, -10, 20)
back = (L[np.searchsorted(d, 260):stop:40] + n[np.searchsorted(d, 260):stop:40] * -46)[::-1]; w.trail([kn + [-24, -34], kn + [-76, -30], *back, (1130, 2980)], ROSE2, T(8) - .3, T(9, .3), 14); w.words(T, 7, (640, 1010), 92, BROWN, col2=ROSE, wide=640, k=.9)
w.text('Hajar', (500, 3300), 126, ROSE, T(5, .1), T(6), w=5.4); w.text('هاجر', (500, 3462), 128, ROSE, T(5, .5), T(6, .8), ar=True, w=5.4); w.text('عليها السلام', (500, 3578), 62, BROWN, T(6), T(7), ar=True)
# ---- 3 seven times between two hills
w.hill(1650, 4960, 1330, 760, 5, T(9), T(10, .2)); w.hill(1620, 1180, 1370, 800, 8, T(9) + .4, T(10, .6)); XL = [2030 + i * 90 for i in range(7)]; top = lambda i: (XL[i] + 24 * np.sin(i * 2.), 830 - 50 * (i % 2)); bot = lambda i: (XL[i] + 20 * np.cos(i * 1.7), 4420 + 60 * (i % 2))
w.trail([(1150, 3000), (1330, 3110), (1410, 3500), (1420, 4100), (1640, 4400), bot(0)], ROSE2, T(10), T(10, .8), 14); RUN = []; ts = [T(11), *np.linspace(T(11, 1) + .1, B[3] - .9, 7)]
for i in range(7):
    a, b = (bot(i), top(i)) if i % 2 == 0 else (top(i), bot(i)); mid = [(XL[i] + 9 * np.sin(i + k), a[1] + (b[1] - a[1]) * k / 5) for k in range(1, 5)]; P = [a, *mid, b]; RUN.append(P); t0, t1 = ts[i], ts[i + 1] - .08; w.trail(P, ROSE, t0, t1, 14); w.knots([b], ROSE2, t1, t1 + .05, 36)
    if i < 6: n2 = top(i + 1) if i % 2 == 0 else bot(i + 1); w.row([b, ((b[0] + n2[0]) / 2, b[1] + (-34 if i % 2 == 0 else 34)), n2], ROSE, t1, t1 + .07, 22, -8, 13)
w.words(T, 12, (1770, 2960), 160, ROSE, col2=BROWN, wide=520, t0=T(12) - .1, t1=T(12) + 1.6)
# ---- 4 one blue stitch, then ten, then a hundred; and a ring of sand pressed round them
r = np.random.default_rng(4); st = []; tw = T(14, .75); t2 = T(16)
for i in range(560): g = 196 * np.sqrt((i + .5) / 560) ** 1.05; a = i * 2.39996; x, y = WX + g * np.cos(a), WY + 60 + g * np.sin(a) * .66; b = a + 1.57; l = r.uniform(13, 22); st.append([x - np.cos(b) * l, y - np.sin(b) * l * .66, x + np.cos(b) * l, y + np.sin(b) * l * .66, 9.5, *(hexa((BLUE, '#2f91c9', '#1a659c', '#57b2de')[r.integers(4)]) * r.uniform(.94, 1.05)), 1.3])
w.add(st[:1], tw, tw + .05); w.add(st[1:10], tw + .7, T(15)); w.add(st[10:90], T(15), T(15) + .7); w.add(st[90:], T(15) + .7, T(16, .5)); u = np.linspace(0, 6.283 * 4, 130); w.soft = True; w.couch(np.stack([WX + (212 + 15 * u / 6.283) * np.cos(u), WY + 60 + (150 + 12 * u / 6.283) * np.sin(u)], 1), SAND, EARTH, T(16) - .1, T(17) - .1, 15, 1, 40); w.soft = False
for k, h in ((.74, .0), (.42, .5)): q = np.linspace(.3 + h, 5.4 + h, 26); w.row(np.stack([WX + 196 * k * np.cos(q), WY + 60 + 128 * k * np.sin(q)], 1), SKY, T(16, .3), T(16, .8), 18, 9, 5)
def glint(t): k = go((t - T(15)) / 1.); [w.knots and w.one([WX + M + x - 16, WY + M + 60 + y, WX + M + x + 16, WY + M + 60 + y, 6, *(hexa('#d8f3ff')), 1.2]) if False else w.strand(np.array([[WX + x - 18, WY + 60 + y], [WX + x + 18, WY + 60 + y]]), 5, '#d8f3ff', .4, False) for x, y, f in ((-90, -30, 0), (40, 20, 1.3), (100, -50, 2.4), (-30, 70, 3.1), (10, -80, 4.4), (-130, 24, 5.2)) if np.sin(t * 2.1 + f) > .35 and k > .9]
w.move(glint, T(15), 1e9, False); w.lamp(WX, WY + 60, 380, lambda t: .35 * go((t - T(15)) / 1.4), '#8fd6ff'); E_, Z_ = fit(T.L[15][3].strip('.،'), 100, 360, True); T.sewn.add(T.map[15]); w.text(T.L[15][2], (WX - 320, 3780), 140, BLUE, T(15), T(15, 1)); w.text(' '.join(E_), (WX + 150, 3775), Z_, BLUE, T(15, .5), T(16, .4), ar=True)
# ---- 5 a bird turns over the water; travellers bend their way towards it and stop at a distance
bm = Shape(420, 220).poly([(8, 60), (90, 40), (170, 76), (200, 60), (210, 30), (222, 60), (250, 76), (330, 40), (412, 60), (340, 90), (262, 120), (236, 150), (262, 206), (210, 180), (158, 206), (184, 150), (158, 120), (80, 90)]).m; bird = piece(bm, '#3a2c26', lambda p: (p.fill(bm, (0, 0), '#4a3a32', 0, 1, 1.3, 5, 40, blend='#211815'), p.row([(40, 62), (100, 62), (170, 92)], WHITE, 0, 1, 15, 6, 6), p.row([(380, 62), (320, 62), (250, 92)], WHITE, 0, 1, 15, 6, 6)), bevel=.4)
def turn(t): a = -2.6 + (t - B[4] + .9) * 1.35; o = go((t - B[4] + .9) / .8); e = go((t - T(19)) / 1.6); w.put(bird, WX + 70 + 300 * np.cos(a) + 1500 * (1 - o) + 1500 * e, WY - 40 + 260 * np.sin(a) - 1300 * (1 - o) - 1500 * e, .74, a + 3.14, 15, squash=(1 - .16 * (.5 + .5 * np.sin(t * 7)) * (np.sin(t * .9) > -.2), 1)) if o > .01 else None
w.move(turn, B[4] - .9, T(19) + 1.7, False); u = np.linspace(-2.6, 3.4, 90); w.row(np.stack([WX + 372 * np.cos(u), WY - 40 + 300 * np.sin(u)], 1)[:2], BROWN, 1, 1.01, 5, 5, 1)
way = [(-140, 4720), (240, 4660), (700, 4680), (1060, 4610)]; prints(way, B[4] - .3, T(18)); [w.camel(x, y, 1.0, B[4] + .1 + i * .5, B[4] + 1.3 + i * .5, '#a9744a', '#7f5433', load=c) for i, (x, y, c) in enumerate(((760, 4330, ROSE), (420, 4380, BLUE), (90, 4360, WHITE)))]
# ---- 6 houses grow round the ring; the Kaaba; and a white crowd walks where she ran
ty = T(20) - .3
def home(x, y, a, h, c, t0, dome=False):
    w.fill(rect(a, h), (x, y - h), c, t0, t0 + .5, 0, 6, 60, blend='#8a5a34'); w.fill(archway(a * .3, h * .5), (x + a * .35, y - h * .5 - 4), BROWN, t0 + .4, t0 + .6, 1.57, 5, 40)
    if dome: w.fill(Shape(a, a * .55).poly([(6, a * .5), (a * .14, a * .22), (a * .5, 4), (a * .86, a * .22), (a - 6, a * .5)]).m, (x, y - h - a * .48), WHITE, t0 + .5, t0 + .7, .9, 5.4, 40, blend=SAND)
for i, (x, y, a, h, c, o) in enumerate(((110, 2330, 200, 190, SAND, 0), (336, 2330, 170, 220, '#dcae74', 1), (962, 2330, 170, 200, '#dcae74', 1), (1154, 2330, 190, 170, SAND, 0))): home(x, y, a, h, c, ty + i * .22, o)
[w.row([(70, 2338 + d), (560, 2334 + d), (980, 2340 + d), (1370, 2336 + d)], c, ty - .2, ty + .5, 34, g, h) for d, c, g, h in ((0, EARTH, -8, 13), (22, '#b88548', 14, 8))]  # they stand on one street
kx, ky = 536, 1920; tk2 = T(20, .55); w.fill(rect(400, 410), (kx, ky), BLACK, tk2, tk2 + .8, 1.57, 6, 60); w.fill(rect(400, 46), (kx, ky + 86), GOLD, tk2 + .7, tk2 + 1.0, 1.57, 5, 48, edge=False, blend='#b57a22'); w.fill(rect(84, 170), (kx + 268, ky + 236), GOLD, tk2 + .9, tk2 + 1.2, 0, 5, 60, edge=False, blend='#b57a22')
C_ = [curve([(x, y) for x, y in P]) for P in RUN]; r = np.random.default_rng(9); PIL = [(i, r.uniform(0, 1), r.uniform(-21, 21), r.uniform(.045, .062)) for i in range(7) for _ in range(74)]; tp = T(21) - .5
def crowd(t):
    e = go((t - tp) / 1.6)
    for i, o, x, v in PIL:
        if o > e * 1.02: continue
        q = C_[i]; k = (o + (t - tp) * v) % 1; k = k if i % 2 == 0 or True else 1 - k; p = q[min(len(q) - 1, int(k * len(q)))]; y = p[1] + M; X = p[0] + x + M; w.box(X - 18, y - 18, X + 20, y + 22); w.bead(np.array([X, y, 0, 0, 19, *(hexa(WHITE) * (.95 + .05 * np.sin(o * 90))), -1.]))
w.move(crowd, tp, 1e9, False)
CAM = [(0, 980, 2400, 1440, .12, .02), (1.8, 970, 2420, 1500, .12, .01), (T(1, .3), 960, 2540, 1540, .11, 0), (T(2, .97), 980, 2560, 1540, .11, 0), (T(3, .6), 890, 1530, 1600, .11, .01), (T.L[4][1], 850, 1492, 1580, .10, .01), (T(6), 870, 1514, 1540, .10, 0), (T.L[7][1], 900, 1450, 1470, .08, 0), (T(8, .8), 930, 1540, 1480, .09, 0), (T(9, .02), 940, 3340, 1480, .10, 0), (T(9, .9), 960, 3330, 1420, .10, 0), (T(10, .7), 1270, 3860, 1960, .11, .01), (T(11, .5), 1510, 2820, 2420, .10, 0), (T(12), 1560, 2600, 2720, .08, 0), (B[3] - 1.2, 1580, 2620, 2960, .06, 0), (T(13, .3), 860, 3190, 1400, .10, .01), (T(15), 860, 3380, 1260, .10, 0), (T.L[16][1], 860, 3390, 1220, .09, 0), (T(17, .7), 780, 3420, 1460, .10, 0), (T.L[17][1] - .15, 770, 3440, 1480, .10, 0), (T(18, .55), 700, 4180, 1680, .10, -.01), (T.L[19][1], 710, 4170, 1640, .09, 0), (T(20) - .1, 990, 2940, 2400, .07, 0), (T.L[20][1], 1040, 2960, 2460, .07, 0), (T(21, .3), 1330, 2915, 2600, .06, 0), (T(22), 1335, 2920, 2620, .06, 0), (T.L[22][1] + .3, 1340, 2690, 2800, .06, 0), (T.end + 2.2, 1550, 2575, 3150, 0, 0), (TOTAL, 1550, 2575, 3200, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#221108'), t, TOTAL - 2.6, True)
