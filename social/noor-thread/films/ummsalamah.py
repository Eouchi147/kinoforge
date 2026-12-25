"""The Thread: Umm Salamah. A brown wool field with exactly fourteen hundred white knots, a green tent in its middle. The thread passes them three times and nobody stirs; then it leaves her tent in one straight line, without a word, and the white rises row after row like wind over a field."""
from thread import *
T = Talk('thread-ummsalamah', [3, 6, 4, 2, 3, 3], hold={0: .5, 1: .3, 3: .7, 4: 1.2}); TOTAL = round(T.end + 5.7, 2); B = T.B + [T.end]
w = work = Work(3000, 5520, '#5f4433', 'wool', 'oak_veneer_01', (.46, .40, .34), '#a98a72', '#8a6a54', .12); WOOL, GREEN, GREEN2, BLACK, GOLD, SAND, RED, MIL = '#f3ecdf', '#2f6b45', '#4f8f5f', '#1a1715', '#e3a73f', '#c9a57c', '#a8432f', '#b98a5e'
def heal(z, ta, tb): K_ = [None]; w.at(ta, lambda: K_.__setitem__(0, w.C[z].astype(f32))); [w.at(tb + .06 * k, lambda a=1 / (6 - k): w.C.__setitem__(z, (w.C[z] * (1 - a) + K_[0] * a).astype(np.uint8))) for k in range(6)]  # the cloth closes over the pulled stitches
rn = np.random.default_rng(14); TX, TY = 1500, 3080  # the tent stands in the middle of them
# ---- the field: fourteen hundred knots, row behind row, an open place around the tent and one straight way out of it
K = []; rows = []
for j, y in enumerate(np.arange(2230, 4880, 58)):
    r_ = []
    for x in np.arange(150 + (j % 2) * 29, 2880, 58):
        q = np.array([x + rn.normal(0, 7), y + rn.normal(0, 6)])
        e = q - [TX, TY]
        if abs(e[0] / 660) ** 2.6 + abs((e[1] - 60) / 740) ** 2.6 < 1 or abs(e[0] / 960) ** 4 + abs((e[1] + 530) / 125) ** 4 < 1 or abs(e[0]) < 80 and e[1] > 0: continue
        r_.append(q)
    rows.append(r_)
A_ = [q for r_ in rows for q in r_]; far = sorted(range(len(A_)), key=lambda i: -np.hypot((A_[i][0] - TX) / 1.0, (A_[i][1] - 3420) * 1.05)); drop = set(far[:max(0, len(A_) - 1400)]); K = [q for i, q in enumerate(A_) if i not in drop]; assert len(K) == 1400, len(A_)
K = np.array(sorted(K, key=lambda q: (round(q[1] / 58), q[0]))); size = 25.
up = T(15) + .15; path3 = [(1500, 3300), (1500, 3560), (1500, 3860)]; goal = np.array([1500, 4060]); when = up + .25 + np.hypot(K[:, 0] - goal[0], (K[:, 1] - goal[1]) * 1.15) / 1850 * (T.L[17][1] - up - 1.1) + rn.uniform(0, .25, len(K))
k0 = w.now(); w.knots(K, [('#f3ecdf', '#e6dccb', '#fbf6ec')[i % 3] for i in rn.integers(0, 3, len(K))], -9, -8, size); k1 = w.now()
class Rise:
    """a knot stands up: it opens into a tuft of wool, sways once, and stays"""
    def __call__(s, t):
        for (x, y), t0 in zip(K[(when <= t) & (when > t - 1.1)], when[(when <= t) & (when > t - 1.1)]): standing(x, y, go((t - t0) / .34), .30 * np.sin((t - t0) * 9) * np.exp(-(t - t0) * 3.4))
def standing(x, y, u, lean=0.):
    c = hexa(WOOL); w.box(x + M - 50, y + M - 86, x + M + 50, y + M + 34) if w.saved is not None else None
    for d, h, k in ((-9, 44, .90), (10, 47, .95), (0, 60, 1.)): w.one([x + M + d * .3, y + M + 8, x + M + d * (1 + u) + h * u * lean, y + M + 4 - h * u, 13, *(c * k), 1.2 + 1.6 * u])  # a tuft of wool, three threads
def stay(i): return lambda: (w.out(np.array([K[i][0] + M, K[i][1] + M, 0, 0, -size, 0, 0, 0, -1.])), standing(*K[i], 1.))
RISE = Rise(); w.live.append((up, 1e9, RISE)); [w.at(when[i] + 1.1, stay(i)) for i in range(len(K))]; [w.at(when[i] - .001, (lambda i: lambda: w.out(np.array([K[i][0] + M, K[i][1] + M, 0, 0, -size, 0, 0, 0, -1.])))(i)) for i in range(len(K))]
# ---- 1 the thread goes past them, once, twice, three times
P = [(-160, 3560), (500, 3610), (1300, 3580), (2200, 3640), (3160, 3600)]
for i, (y, t0, t1) in enumerate(((3985, -1.4, 3.2), (4217, T(1, .2), T(1, 1.) + .3), (4449, T(1, 1.) + .35, T(2, .8)))): Q = [(-120, y), (700, y + 8), (1500, y - 6), (2300, y + 6), (3120, y)]; Q = Q if i % 2 == 0 else Q[::-1]; w.trail(Q, GOLD, t0, t1, 13)
# ---- 2 why: a long road of white cloths and garlanded animals, to a black gate that is sewn shut
gt = B[1] - .4; gx, gy = 1500, 900; wall = [(300, 1000), (300, 560), (380, 560), (380, 500), (470, 500), (470, 560), (560, 560), (560, 500), (650, 500), (650, 560), (740, 560), (740, 500), (830, 500), (830, 560), (980, 560), (980, 330), (2020, 330), (2020, 560), (2170, 560), (2170, 500), (2260, 500), (2260, 560), (2350, 560), (2350, 500), (2440, 500), (2440, 560), (2530, 560), (2530, 500), (2620, 500), (2620, 560), (2700, 560), (2700, 1000)]
m = Shape(3000, 1010).poly(wall, False).m; tw = T(2, .9); stone = piece(m, '#8d6f55', None, 'felt', .5)
def lay(t): u = go((t - tw) / .8); w.put(stone, 1504, 509, 1 + .02 * (1 - u), 0, 1.4 + 10 * (1 - u), about=(1504, 509)) if u > .02 else None
w.move(lay, tw, tw + .8); w.hem(m, (-4, -4), SAND, tw + .8, tw + 2.0, 13, 18, 5); r = np.random.default_rng(3)
for i in range(46):
    x, y = r.uniform(330, 2640), r.uniform(600, 960)
    if 1150 < x + 40 < 1900 or m[int(y), int(x)] < 127: continue
    w.row([(x, y), (x + 74, y), (x + 74, y + 34), (x, y + 34), (x, y)], '#6f543f', tw + 1 + i * .02, tw + 1.2 + i * .02, 16, 6, 5)
ga = archway(520, 640); w.fill(cv2.dilate(np.pad(ga, 40), np.ones((61, 61))), (1240 - 44, 356 - 44), '#a98766', tw + .9, tw + 1.5, 0, 6.4, 50, blend='#7d5f47'); w.fill(ga, (1240, 356), BLACK, tw + 1.5, tw + 2.3, 1.57, 6.4, 62)
w.row([(1504, 366), (1504, 990)], '#4b4038', tw + 2.2, tw + 2.4, 30, -8, 8); w.knots([(1240 + 60 + i * 64, 640 + j * 130) for j in range(3) for i in range(7) if i != 3], '#8b7a66', tw + 2.2, tw + 2.5, 22); shut = T(5, .15)
for i in range(5): y = 560 + i * 92; w.row([(1256, y), (1752, y + 82)], RED, shut + i * .16, shut + .12 + i * .16, 40, -10, 20); w.row([(1752, y), (1256, y + 82)], RED, shut + .1 + i * .16, shut + .24 + i * .16, 40, -10, 20)
road = [(1500, 1010), (1510, 1300), (1488, 1560), (1512, 1820), (1500, 2100), (1500, 2440)]
for s_ in (-1, 1): q = curve(road)[::14]; w.row(q + np.stack([s_ * (240 + 215 * np.clip((q[:, 1] - 1010) / 480, 0, 1)), 0 * q[:, 1]], 1), SAND, B[1] - .2, T(3, .9), 26, 12, 8)
def camel_(x, y, k, t0, t1, flip):  # an animal to offer, with its garland
    a = Shape(330, 270, k, flip).poly([(62, 128), (96, 96), (128, 82), (152, 40), (176, 34), (196, 66), (226, 92), (252, 112), (262, 142), (238, 166), (190, 172), (140, 170), (92, 164), (66, 150)]); n = Shape(330, 270, k, flip).line([(246, 130), (276, 126), (288, 92), (292, 58)], 30, 19).line([(286, 56), (304, 54), (326, 62)], 23, 14).line([(289, 48), (284, 38)], 7, 4); l = Shape(330, 270, k, flip)
    for q, d in ((82, -6), (108, 5), (212, -5), (238, 7)): l.line([(q, 150), (q + d, 198), (q + d * .4, 252)], 19, 9).line([(q + d * .4 - 2, 256), (q + d * .4 + 8, 257)], 10)
    d = (t1 - t0) / 3; w.fill(l.m, (x, y), MIL, t0, t0 + d, 0, 4.6, 40, blend='#8a6240'); w.fill(a.m, (x, y), MIL, t0 + d, t0 + 2 * d, .5 if not flip else -.5, 5.4, 46, blend='#93653f'); w.fill(n.m, (x, y), MIL, t0 + 2 * d, t1, 1.2 if not flip else 1.94, 4.8, 40); f = lambda p: (x + (p[0] if not flip else 330 - p[0]) * k + 4, y + p[1] * k + 4); w.beads([f(p) for p in ((262, 104), (270, 132), (286, 140), (304, 112))], RED, t1 - .1, t1 + .15, 15, 'knot'); w.beads([f(p) for p in ((264, 112), (274, 144), (292, 146), (304, 118))], WOOL, t1, t1 + .2, 11, 'knot')
for i, (x, y, f) in enumerate(((560, 1240, False), (1900, 1180, True), (420, 1620, False), (1990, 1560, True))): camel_(x, y, 1.45, B[1] + .2 + i * .45, B[1] + 1.4 + i * .45, f)
for i, (x, y) in enumerate(((1230, 1250), (1700, 1330), (1210, 1990), (1790, 2010), (1420, 2110), (1290, 1450))): w.fill(Shape(210, 70).poly([(6, 14), (204, 6), (206, 58), (10, 64)]).m, (x - 100, y - 30), WOOL, T(3, .2) + i * .16, T(3, .6) + i * .16, .05, 5.4, 60, blend='#d5cab8'); w.row([(x - 88, y + 6), (x, y + 2), (x + 96, y - 2)], SAND, T(3, .6) + i * .16, T(3, .7) + i * .16, 16, 8, 5)
pg = Shape(820, 560).poly([(8, 12), (810, 6), (816, 552), (4, 556)], False).m; pp = T(6) - .3
def ink(p): p.row([(40, 40), (780, 36), (782, 522), (38, 526), (40, 40)], RED, 0, 1, 22, 7, 8); p.row([(58, 58), (762, 54), (764, 504), (56, 508), (58, 58)], GREEN, 0, 1, 13, 9, 5); p.words(T, 7, (410, 190), 74, '#3b2c22', 0, 1, col2=RED, wide=640)
paper = piece(pg, '#e9dcc0', ink, 'silk', .5)
def pact(t): u = go((t - pp) / .7); w.put(paper, 1500 + 60 * (1 - u), 1560 + 420 * (1 - u), 1 + .12 * (1 - u), -.05 + .2 * (1 - u), 1.6 + 12 * (1 - u)) if u > .02 else None
w.move(pact, pp, pp + .7)
# ---- 3 the green tent, its flap half open, a small lamp inside
tt = B[2] - 1.1; body = Shape(900, 640).poly([(450, 14), (520, 120), (640, 300), (860, 560), (880, 624), (20, 624), (40, 560), (260, 300), (380, 120)], False).m; inn = Shape(330, 440).poly([(165, 10), (320, 432), (10, 432)], False).m; tent = piece(body, GREEN, lambda p: [p.row([(450, 30), (450 + a * .45, 330), (450 + a, 610)], c, 0, 1, 30, -9 if abs(a) < 300 else 8, 7) for a, c in ((-400, GREEN2), (-290, '#214d33'), (-200, GREEN2), (200, GREEN2), (290, '#214d33'), (400, GREEN2))], 'twill', .6); flap = piece(Shape(190, 440).poly([(12, 10), (182, 432), (10, 432)], False).m, GREEN2, lambda p: p.row([(24, 60), (150, 410)], WOOL, 0, 1, 18, 8, 6), 'twill', .6); room = piece(inn, '#3a2415', lambda p: (p.fill(inn, (0, 0), '#8a5a2a', 0, 1, 0, 6, 60, blend='#3a2314', edge=False), p.fill(Shape(90, 50).oval(45, 26, 38, 16).m, (120, 366), '#b98a4a', 0, 1, 0, 5, 40), p.fill(Shape(40, 60).poly([(20, 4), (32, 34), (20, 56), (8, 34)]).m, (146, 312), '#ffe08a', 0, 1, 1.57, 4.6, 40)), bevel=.4)
def pitch(t):
    u = go((t - tt) / .8)
    if u < .02: return
    w.put(tent, TX, TY - 60, 1 + .06 * (1 - u), 0, 2 + 10 * (1 - u), squash=(1, .2 + .8 * u)); w.put(room, TX, TY + 38, 1, 0, .4, squash=(u, u)) if u > .6 else None
    o = .30 + .05 * np.sin(t * .9) + .5 * go((t - T(9)) / .6) * (1 - go((t - T(9, 1) - .2) / .6)) + .62 * go((t - B[3] + .3) / .6); w.put(flap, TX + 6, TY + 38, 1, 0, 2 + 4 * o, about=(12, 220), squash=(1 - min(.86, o), 1)) if u > .6 else None
w.move(pitch, tt, 1e9, False); [w.row([(TX + s_ * 420, TY + 230), (TX + s_ * 540, TY + 300)], WOOL, tt + .8, tt + 1.0, 18, -5, 8) or w.knots([(TX + s_ * 544, TY + 304)], SAND, tt + 1, tt + 1.02, 30) for s_ in (-1, 1)]; w.row([(TX, TY - 372), (TX, TY - 420)], SAND, tt + .8, tt + .9, 14, -4, 12)
w.text('Umm Salamah', (TX - 268, TY - 500), 94, '#f0b850', T(9, .2), T(9, 1.)); w.text('أم سلمة', (TX + 206, TY - 506), 102, '#f0b850', T(9, .5), T(10, .3), ar=True); w.text('رضي الله عنها', (TX + 446, TY - 506), 50, WOOL, T(10, .2), T(10, .6), ar=True)
w.lamp(TX, TY + 90, 330, lambda t: .95 * go((t - tt - .7) / .8) * (1 + .05 * np.sin(t * 8.3) + .03 * np.sin(t * 13)), '#ffb15e'); w.dim = lambda t: 1.12 - .30 * go((t - tt) / 1.2) * (1 - go((t - up) / 1.4))
slack = [(2260, 3960), (2120, 3640), (2180, 3380), (1900, 3440), (1960, 3250), (1720, 3330), (1640, 3240), (1540, 3230)]; w.trail(slack, SAND, T(8, .6), T(9, .9), 10)
# ---- 4 out of the tent, tight and straight, without one word
g_ = w.now(); w.trail([(1500, 3250), (1500, 3560), (1500, 3930)], GOLD, T(13), T(14, .3), 16); w.unpick(g_, w.now(), T(18, .75), T(19, .15)); heal(np.s_[M + 3340:M + 3945, M + 1440:M + 1560], T(13) - .1, T(19, .15)); gz = T(14, .1)
w.fill(Shape(330, 190).poly([(8, 20), (322, 8), (316, 176), (14, 184)]).m, (1336, 3960), WOOL, T(13, .5), T(14, .1), .04, 5.6, 60, blend='#cfc4b2'); w.fill(Shape(250, 70).poly([(8, 18), (150, 8), (240, 26), (236, 40), (150, 58), (10, 48)]).m, (1396, 4006), '#aeb4b6', gz, gz + .5, .05, 5, 70, blend='#6d7477'); w.row([(1404, 4040), (1366, 4060), (1350, 4100)], '#5b3a22', gz + .4, gz + .6, 16, -6, 20)
w.beads([(1290 + 60 * np.cos(a) - 30, 4060 + 74 * np.sin(a)) for a in np.linspace(-2.6, 2.4, 14)], RED, gz + .5, gz + .9, 24, 'knot'); w.beads([(1250 + 86 * np.cos(a) - 12, 4066 + 100 * np.sin(a)) for a in np.linspace(-2.5, 2.3, 14)], GREEN2, gz + .7, gz + 1.1, 20, 'knot')
hr = T(16); r = np.random.default_rng(31); fell = [(K[i], hr + r.uniform(0, T.L[17][1] - hr)) for i in r.choice(np.nonzero(K[:, 1] > 3300)[0], 260, replace=False)]
for q, t0 in fell: x, y = q + r.uniform(-20, 20, 2); w.row([(x - 14, y + 20), (x, y + 13 + r.uniform(-3, 8)), (x + 15, y + 22)], BLACK, t0, t0 + .06, 12, -3, 5)
def blades(t):  # small razors, too fast to follow
    n = int(t * 7); g = np.random.default_rng(n); f = t * 7 - n
    for _ in range(5): q = K[g.integers(len(K) // 3, len(K))]; a = g.uniform(-.6, .6); p = q + np.array([90 * (f - .5), -46 - 12 * np.sin(f * 3.1)]); w.strand(np.array([p, p + 52 * np.array([np.cos(a), np.sin(a)])]), 9, '#c8ced0', 3, False); w.strand(np.array([p + 52 * np.array([np.cos(a), np.sin(a)]), p + 84 * np.array([np.cos(a + .3), np.sin(a + .3)])]), 9, '#6b4629', 3, False)
w.move(blades, hr, T.L[17][1], False)
n0, m0 = w.now(), len(w.marks); w.words(T, 2, (1500, 2960), 150, WOOL, col2='#f0b850', t0=T(2) - .1, t1=T.L[2][1] + .2, wide=1000); w.unpick(n0, w.now(), T(3) - .3, T(3, .25)); del w.marks[m0:]; heal(np.s_[M + 2760:M + 3480, M + 920:M + 2080], T(2) - .2, T(3, .25))
CAM = [(0, 1000, 4030, 560, .34, .05), (1.2, 1060, 4040, 620, .32, .04), (T(1), 1440, 4060, 1080, .24, .015), (T(2), 1500, 3700, 1500, .16, 0), (T.L[2][1] + .3, 1500, 3640, 1540, .14, 0), (T(3, .4), 1450, 1880, 2250, .13, 0), (T(4, .8), 1500, 1620, 2120, .12, .01), (T(5, .6), 1500, 960, 1560, .10, 0), (T.L[5][1], 1500, 950, 1480, .09, 0), (T(6, .3), 1500, 1850, 1330, .10, -.01), (T.L[6][1], 1500, 1850, 1310, .10, 0), (T.L[7][1], 1500, 1720, 1240, .09, 0), (T(8, .4), 1500, 3850, 2580, .14, 0), (T.L[8][1], 1500, 3850, 2540, .13, 0), (T(9, .6), 1505, 3065, 1400, .10, .012), (T.L[12][1], 1505, 3075, 1360, .08, 0), (T(13, .7), 1500, 3700, 1500, .12, 0), (T.L[14][1], 1500, 3930, 1300, .12, 0), (up + 1.2, 1500, 4010, 1720, .16, 0), (T.L[17][1], 1500, 3856, 2700, .15, -.012), (T(18, .3), 1500, 3800, 2850, .06, 0), (T(18, .8), 1500, 3796, 2830, .06, 0), (T(19, .2), 1505, 3065, 1400, .08, 0), (T.L[20][1], 1505, 3075, 1350, .08, 0), (T.end + 2.1, 1500, 2760, 3340, 0, 0), (TOTAL, 1500, 2760, 3390, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, WOOL), t, TOTAL - 2.6)
