"""The Thread: Asma. Undyed wool, copper, a dark blue mountain. A woven belt lies right across the cloth and is torn in two along its length; the halves tie the food and the water, and their ends run on together as the path up to a cave."""
from thread import *
T = Talk('thread-asma', [3, 5, 3, 4, 3, 3], t=.5, hold={0: .3, 2: .3, 3: .6, 4: .8}); TOTAL = round(T.end + 5.7, 2); B = T.B + [T.end]
w = work = Work(2700, 5460, '#dbd0ba', 'flannel', 'herringbone_parquet', (.50, .44, .38), '#7d6f5c', '#c5b79d', .22); COP, COP2, RUST, INK, NIGHT, BLUE, CREAM, CLAY, STONE, WOOD, DARK = '#b4662f', '#d9924e', '#7c3b1c', '#27364c', '#22344b', '#4a6a8c', '#f2e9d8', '#b98c62', '#8f8f8c', '#7b4d2e', '#1b1a1e'
rn = np.random.default_rng(21)
# ---- the woven belt, and its two halves with their torn edge
BW, BH = 2800, 208
def weave(p):
    n = np.arange(0, BW, 5.2); [p.row([(0, y), (BW, y)], c, 0, 1, 38, -10, 11, .3) for y, c in ((8, RUST), (20, INK), (32, CREAM), (176, CREAM), (188, INK), (200, RUST))]; st = []
    for i, x in enumerate(np.arange(2, BW, 6.6)):  # the pattern: diamonds, woven thread by thread
        u = (x % 176) / 176; h = 62 * (1 - abs(2 * u - 1)); m = 104; q = [(44, m - h, COP), (m - h, m - h * .52, CREAM), (m - h * .52, m + h * .52, INK if h > 20 else COP), (m + h * .52, m + h, CREAM), (m + h, 164, COP)]
        for a, b, c in q: st.append([x, a, x, b, 7.4, *(hexa(c) * rng.uniform(.93, 1.05)), .7]) if b - a > 4 else None
    p.add(st, 0, 1)
belt = piece(rect(BW, BH), COP, weave, 'twill', .4); jag = cv2.GaussianBlur(rn.standard_normal((1, BW)).astype(f32), (0, 0), 9)[0]; jag = jag / jag.std() * 6 + rn.normal(0, 2.2, BW); fr = np.zeros(BW); [fr.__setitem__(slice(i, i + int(rn.integers(2, 4))), rn.uniform(8, 30)) for i in rn.integers(0, BW - 4, 560)]
def half(up):
    C, A = belt[0].copy(), belt[1].copy(); y = np.mgrid[0:A.shape[0], 0:A.shape[1]][0].astype(f32); j = np.pad(104 + jag, (0, A.shape[1] - BW), 'edge')[None]; f = np.pad(fr, (0, A.shape[1] - BW))[None]; d = (j + f * .8 - y) if up else (y - j + f * .8); A *= np.clip(d, 0, 1); e = np.clip(((j - y) if up else (y - j)) / 14, 0, 1)[..., None]; C = C * (.70 + .30 * e) * (1 - (e < .01) * .0); return C[:112 + 26] if up else C[104 - 34:], A[:112 + 26] if up else A[104 - 34:]
UP, LOW = half(1), half(0); hu, hl = UP[1].shape[0], LOW[1].shape[0]; by = 2380; t0, t1 = .35, 2.7  # the tear
def front(t): u = np.clip((t - t0) / (t1 - t0), 0, 1); return -200 + 3300 * (u * u * (3 - 2 * u) * .8 + .2 * u)
def way(t, up):  # where a half lies: tight in front of the tear, open and curling behind it
    x = np.arange(-60, 2762, 40.); g = np.clip((front(t) - x) / 1000, 0, 1.4) ** 1.5; s = -1 if up else 1; tail = np.clip((front(t) - 2300 - x) / 1500, 0, 1); y = by + (-104 + hu / 2 if up else 104 - hl / 2) + s * ((46 if up else 200) * g + (14 if up else 24) * np.sin(x / 230 + (0 if up else 1.4) + .5 * t) * np.minimum(g, 1)); return np.stack([x, y], 1)
G1, G2 = (760, 3010), (1960, 3010); tie = T(7) - 1.0  # the necks of the bag and of the skin
KN = lambda c: curve([(c[0] - 128, c[1] - 8), (c[0] - 60, c[1] + 24), (c[0] + 40, c[1] + 22), (c[0] + 128, c[1] - 12), (c[0] + 120, c[1] - 52), (c[0] + 30, c[1] - 46)] )
def lie(P, n=70): d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; g = np.linspace(0, d[-1], n); return np.stack([np.interp(g, d, P[:, 0]), np.interp(g, d, P[:, 1])], 1)
E1 = lie(curve([(540, 2870), (600, 2960), (690, 3010), (800, 3018), (900, 2980), (930, 2900), (1010, 2800), (1160, 2730), (1310, 2700)])); E2 = lie(curve([(1310, 2700), (1450, 2716), (1610, 2790), (1770, 2900), (1830, 2990), (1930, 3026), (2050, 2998), (2130, 2930), (2170, 2830)]))
def small(p, k): h = p[1].shape[0]; return tuple(cv2.resize(x, (int(BW * k), int(h * k)), interpolation=cv2.INTER_AREA) for x in p)
THIN = {k: (small(UP, k), small(LOW, k)) for k in (1, .8, .62, .48)}
def belts(t):
    if t < t0: return w.band(way(-9, True), UP, .8), w.band(way(-9, False), LOW, .8)
    for i, up in enumerate((True, False)):
        u = go((t - tie - i * (T(7, .55) - T(7))) / 1.3); P = lie(way(min(t, tie + 2), up)); Q = E1 if up else E2; a = P * (1 - u) + Q * u + np.array([[0, -260 * np.sin(np.pi * u)]]); k = 1 if u < .15 else .8 if u < .4 else .62 if u < .7 else .48; w.band(a, THIN[k][i], 1.2 + 2 * min(1, max(0, t - t0)) * (1 - u) + 7 * np.sin(np.pi * u))
    if t < t1 + .1:
        f = front(t); [w.strand(curve([(f - d, way(t, True)[0, 1] * 0 + by - 100 * max(0, (d) / 1000) ** 1.5 - 4), (f - d + 14, by + 3), (f - d - 5, by + 150 * max(0, d / 1000) ** 1.5 + 6)]), 3.4, c, 1) for d, c in zip(range(20, 330, 19), (COP, CREAM, COP2, INK) * 5)] if f < 2900 else None; w.needle((f + 70, by + 4), .03, 330, 20, 5)
w.move(belts, -9, T(7, 1.) + .6); w.words(T, 0, (1330, 1765), 104, INK, t0=-1.6, t1=1.9, col2=RUST, wide=1240, k=.95)
# ---- 2 a food bag and a waterskin, both open; the thread looks for something on an empty hook
t = B[1] - 1.0; bag = Shape(620, 560).poly([(200, 60), (420, 60), (452, 120), (560, 250), (600, 400), (540, 520), (310, 548), (80, 520), (20, 400), (60, 250), (168, 120)]).m; w.fill(bag, (G1[0] - 314, G1[1] - 40), CLAY, t, t + 1.5, .5, 6.4, 60, blend='#8d5f3c')
for k in range(3): w.row([(G1[0] - 230 + k * 26, G1[1] + 210 + k * 90), (G1[0], G1[1] + 250 + k * 92), (G1[0] + 226 - k * 26, G1[1] + 208 + k * 90)], (CREAM, INK, CREAM)[k], t + 1.2, t + 1.7, 22, 9, 8)
skin = Shape(720, 560).poly([(250, 60), (430, 60), (460, 130), (640, 240), (706, 380), (650, 500), (470, 552), (220, 546), (60, 480), (20, 360), (90, 230), (220, 130)]).m; w.fill(skin, (G2[0] - 344, G2[1] - 40), WOOD, t + .5, t + 2.1, -.45, 6.4, 60, blend='#4a2c1a'); w.row([(G2[0] - 250, G2[1] + 330), (G2[0] - 60, G2[1] + 420), (G2[0] + 200, G2[1] + 400)], '#3a2114', t + 1.9, t + 2.3, 24, 9, 7); w.row([(G2[0] + 60, G2[1] + 120), (G2[0] + 210, G2[1] + 210), (G2[0] + 268, G2[1] + 330)], '#a8744a', t + 1.9, t + 2.3, 24, 9, 7)
mouth = Shape(330, 190).poly([(40, 186), (60, 110), (14, 40), (70, 14), (165, 26), (260, 14), (316, 40), (270, 110), (290, 186)]).m
def neck(c1, c2): return piece(mouth, c1, lambda p: (p.fill(mouth, (0, 0), c1, 0, 1, 1.57, 5.6, 40, blend=c2, edge=False), p.fill(Shape(330, 90).oval(165, 46, 128, 22).m, (0, 0), DARK, 0, 1, 0, 5, 50), [p.row([(120 + i * 30, 86), (126 + i * 26, 180)], c2, 0, 1, 20, -5, 5) for i in range(4)]), bevel=.4)
N1, N2 = neck(CLAY, '#8d5f3c'), neck(WOOD, '#4a2c1a')
def necks(t_, t=t):
    for i, (N, c) in enumerate(((N1, G1), (N2, G2))):
        a = go((t_ - t - 1.2 - i * .5) / .5); k = go((t_ - tie - i * (T(7, .55) - T(7)) - .7) / .6); sway = .10 * np.sin((t_ - t) * 2.1 + i * 2) * (1 - k); w.put(N, c[0], c[1] + 40, 1, sway, 1, about=(165, 186), squash=(1 - .42 * k, 1 + .10 * k)) if a > .4 else None
w.live.insert(0, (t, 1e9, necks))
hx, hy = 1350, 3120; w.fill(rect(330, 74), (hx - 169, hy - 116), WOOD, T(4), T(4, .25), .01, 6.4, 70, blend='#5a371f'); w.knots([(hx + d, hy - 76) for d in (-136, 136)], '#d9b98a', T(4, .25), T(4, .28), 17); w.row([(hx, hy - 60), (hx + 4, hy + 10), (hx - 30, hy + 52), (hx - 58, hy + 14)], INK, T(4, .2), T(4, .6), 18, -6, 15); w.knots([(hx, hy - 64)], INK, T(4, .2), T(4, .25), 40); w.lead([(1150, 3380), (1290, 3300), (1330, 3160), (1420, 3140), (1480, 3260), (1360, 3360)], COP2, T(4), T(5, .5), 9, 1, .1)
# ---- 3 the two ends run on as one path, up into a dark mountain with a small cave
MT = [(60, 1640), (330, 1180), (520, 1240), (820, 700), (1010, 820), (1390, 300), (1600, 560), (1760, 500), (2120, 1000), (2260, 960), (2640, 1640)]; m1 = Shape(2700, 1660).poly(MT, False).m; ridge = piece(m1, NIGHT, None, 'felt', .5); tm = B[2] - .7
def rise(t_): u = go((t_ - tm) / 1.0); w.put(ridge, 1354, 834 + 0 * u, 1 + .02 * (1 - u), 0, 1.2 + 12 * (1 - u), about=(1354, 834)) if u > .02 else None
w.move(rise, tm, tm + 1.0)
def face(P, c1, c2, a, t_): f = Shape(2700, 1660).poly(P, False).m; ys, xs = np.nonzero(f); o = np.array([xs.min(), ys.min()]); w.fill(cv2.bitwise_and(f, m1)[o[1]:ys.max() + 1, o[0]:xs.max() + 1], o, c1, t_, t_ + 1.1, a, 6.6, 60, blend=c2, edge=False)
for i, (P, a) in enumerate((([(1390, 306), (1010, 824), (960, 1180), (1180, 1500), (1330, 1100), (1420, 760)], -.9), ([(820, 706), (520, 1244), (480, 1560), (760, 1600), (800, 1180)], -.8), ([(1760, 506), (1610, 566), (1560, 980), (1700, 1360), (1830, 1000)], -1.0), ([(330, 1186), (90, 1620), (330, 1630), (380, 1400)], -.8), ([(2260, 966), (2130, 1004), (2060, 1330), (2230, 1620), (2330, 1300)], -.9))): face(P, BLUE, '#2f4a68', a, tm + .8 + i * .16)
cx, cy = 1500, 1010; cave = Shape(230, 200).poly([(12, 194), (26, 90), (80, 22), (140, 14), (204, 80), (220, 194)]).m; w.fill(cv2.dilate(cave, np.ones((25, 25))), (cx - 119, cy - 104), '#6d8cab', tm + .9, tm + 1.3, .6, 6, 40, edge=False); w.fill(cave, (cx - 119, cy - 104), '#0d1119', tm + 1.1, tm + 1.7, 1.57, 6, 60)
path = [(1310, 2700), (1270, 2520), (1500, 2330), (1560, 2170), (1180, 2050)] ; PATH = [(1310, 2700), (1440, 2590), (1840, 2560), (2140, 2330), (2170, 1980), (2030, 1720), (1700, 1560), (1330, 1420), (1330, 1250), (1520, 1180), (1500, 1098)]; w.trail(PATH, COP, T(7, .9), T(8, .75), 24, True, 40); q = curve(PATH); n = np.gradient(q, axis=0); n = np.stack([-n[:, 1], n[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None]; w.row(q[::12] + 0 * n[::12], CREAM, T(7, 1), T(8, .85), 15, 15, 6)
for x, y in ((300, 420), (620, 260), (930, 480), (1830, 240), (2140, 420), (2420, 260), (2480, 700), (180, 800), (1100, 190)): w.add([[x - 16, y, x + 16, y, 5, *hexa(INK), 1], [x, y - 16, x, y + 16, 5, *hexa(INK), 1], [x - 9, y - 9, x + 9, y + 9, 4, *hexa(BLUE), 1], [x - 9, y + 9, x + 9, y - 9, 4, *hexa(BLUE), 1]], tm + rn.uniform(.8, 2.4), tm + 2.6)
# ---- 4 the money place in the wall, and an old man's stick
W0 = 3960; hx, hy, ha, hh = 1010, 4280, 620, 420; t = T(8, .8); r = np.random.default_rng(2)
for j in range(6):
    y = W0 + 40 + j * 148
    for i in range(8):
        x = 90 + i * 330 - (j % 2) * 165; a = 306
        if x + a > hx - 30 and x < hx + ha + 30 and y + 124 > hy - 30 and y < hy + hh + 30: continue
        x2, x = min(x + a, 2620), max(x, 84)
        if x2 - x < 60: continue
        q = [(x, y), (x2, y + r.uniform(-4, 4)), (x2 - 2, y + 122), (x + 2, y + 122 + r.uniform(-4, 4)), (x, y)]; w.row(q, ('#a98a66', '#b99b76', '#9b7a58')[r.integers(3)], t + j * .12, t + j * .12 + .5, 24, 7, 7); w.seeds(rect(x2 - x - 40, 80), (x + 16, y + 18), '#b99b76', t + .5 + j * .12, t + .8 + j * .12, 7, 14, 5) if r.random() < .5 else None
w.fill(Shape(ha + 70, hh + 70).poly([(8, 20), (ha + 60, 8), (ha + 64, hh + 56), (6, hh + 64)]).m, (hx - 35, hy - 35), CLAY, t + .2, t + 1.0, 0, 6.6, 60, blend='#8c6440'); [w.row([(90, W0 + 960 + i * 16), (1350, W0 + 966 + i * 16), (2610, W0 + 958 + i * 16)], '#8a6a48', t + .9, t + 1.8, 34, 6 + 8 * i, 9 - 2 * i) for i in range(2)]; w.fill(rect(ha, hh), (hx, hy), DARK, t + 1.2, t + 1.9, 1.57, 6.4, 64)
def stone(i):
    r = np.random.default_rng(40 + i); a, b = r.uniform(62, 84), r.uniform(48, 62); u = np.linspace(0, 6.283, 10)[:-1]; P = [(100 + a * np.cos(q) * r.uniform(.88, 1.08), 80 + b * np.sin(q) * r.uniform(.88, 1.08)) for q in u]; m = Shape(200, 160).poly(P).m; c = ('#9a9a96', '#83827f', '#a89f93')[i % 3]; return piece(m, c, lambda p: (p.fill(m, (0, 0), c, 0, 1, r.uniform(0, 3), 5.4, 34, blend='#66645f'), p.seeds(m, (0, 0), '#c9c6be', 0, 1, 10, 9, 4)), bevel=.7)
ST = [(stone(i), hx + x, hy + hh - y, a) for i, (x, y, a) in enumerate(((90, 58, .1), (232, 54, -.1), (372, 60, .2), (516, 56, 0), (160, 148, .2), (304, 150, -.2), (448, 148, .1), (236, 236, 0), (384, 238, -.1)))]; ts = [T(12) + i * (T.L[12][1] - T(12) - .3) / 9 for i in range(9)]
def fall(i):
    p, x, y, a = ST[i]
    def f(t_): u = np.clip((t_ - ts[i]) / .42, 0, 1); h = 700 * (1 - u * u) if u < 1 else 26 * abs(np.sin((t_ - ts[i] - .42) * 14)) * np.exp(-(t_ - ts[i] - .42) * 9); w.put(p, x, y - h, 1, a + .9 * (1 - u), 1 + 3 * (1 - u))
    w.move(f, ts[i], ts[i] + .9)
[fall(i) for i in range(9)]
cw, ch = 760, 400; cm = Shape(cw, ch).poly([(6, 40), (120, 14), (300, 30), (470, 8), (640, 28), (752, 34), (744, 200), (752, 372), (600, 384), (420, 372), (260, 390), (110, 374), (10, 386), (16, 200)]).m; tc = T(13) - .2
drape = piece(cm, CREAM, lambda p: (p.row([(30, 60), (380, 48), (730, 58)], COP, 0, 1, 26, 8, 8), p.row([(30, 350), (380, 356), (730, 348)], COP, 0, 1, 26, 8, 8), p.row([(30, 74), (380, 62), (730, 72)], INK, 0, 1, 14, 12, 6), p.row([(30, 336), (380, 342), (730, 334)], INK, 0, 1, 14, 12, 6)), 'linen', .6); X_ = np.arange(cm.shape[1])[None]; Y_ = np.arange(cm.shape[0])[:, None]; fold = 1 + .09 * np.sin(X_ / 47 + 1.2 * np.sin(Y_ / 120)) + .05 * np.sin(X_ / 19 + 2) * np.sin(Y_ / 90); drape = (np.clip(drape[0] * fold[..., None], 0, 255).astype(f32), drape[1]); dx, dy = hx + ha / 2, hy + hh - 176
def cover(t_):
    u = go((t_ - tc) / 1.0); k = 1 + .010 * np.sin((t_ - T(14)) * 6) * go((t_ - T(14)) / .3) * (t_ < T(14) + 1.6); d = 1e4 - (1e4 - 420) * 0; lift_ = go((t_ - T(16) + .3) / 1.3); n = np.array([-.80, .60]); edge = n @ np.array([0, ch]); d = edge - 470 * lift_; s_ = X_ * n[0] + Y_ * n[1]; A = drape[1] * np.clip(d - s_ + 1, 0, 1) if lift_ > 0 else drape[1]
    w.put((drape[0], A), dx, dy - 900 * (1 - u) ** 1.3, k + .06 * (1 - u), .12 * (1 - u), 1.4 + 10 * (1 - u)) if u > .01 else None
    if lift_ > .01: F = drape[1] * np.clip(s_ - d, 0, 1); H3 = np.array([[1 - 2 * n[0] * n[0], -2 * n[0] * n[1], 2 * d * n[0]], [-2 * n[0] * n[1], 1 - 2 * n[1] * n[1], 2 * d * n[1]], [0, 0, 1.]]); w.put((drape[0] * np.clip(.68 + .3 * (s_ - d) / 260, .6, 1.02)[..., None], F.astype(f32)), 0, 0, H3=np.array([[1, 0, dx - cw / 2 - 4], [0, 1, dy - ch / 2 - 4], [0, 0, 1.]]) @ H3, lift=3 + 3 * lift_)
w.move(cover, tc, 1e9, False)
stk = Shape(1240, 170).line([(1230, 120), (700, 112), (120, 118)], 26, 34).line([(120, 118), (50, 100), (24, 56), (52, 18), (104, 22)], 36, 30).m; stick = piece(stk, WOOD, lambda p: (p.fill(stk, (0, 0), '#8a5a36', 0, 1, .02, 6, 70, blend='#6a4226'), p.row([(230, 118), (268, 118)], COP2, 0, 1, 9, -2, 36)), bevel=.4); tt = B[3 - 1] + (T(9) - B[2]) - .2
def cane(t_): u = go((t_ - tt) / .9); q = np.exp(-max(0, t_ - T(15) + .2) * 2.4) if t_ > T(15) - .2 else 1; w.put(stick, 2010 + 500 * (1 - u), 4906, 1, 1.40 + .22 * (1 - u) + (.010 * np.sin(t_ * 23) + .006 * np.sin(t_ * 37)) * q, 2.5, about=(1230, 120)) if u > 0 else None
w.move(cane, tt, 1e9, False)
# ---- 5 her name, where the two halves meet
w.text('Asma', (640, 2440), 210, INK, T(18), T(18, .7), w=6.4); w.text('أسماء', (800, 2650), 170, RUST, T(18, .4), T(18, 1), ar=True, w=6); w.text('رضي الله عنها', (480, 2650), 74, INK, T(18, .9), T(19, .3), ar=True)
def knot(t_):
    u = go((t_ - T(19)) / 1.6); c = np.array([1310, 2700]); P1 = curve([c + [-150 * u, 60 * u], c + [-90, -10], c, c + [120, -90 * u], c + [170 * u, -30 * u], c + [60, 16], c + [-10, 10]]); P2 = curve([c + [150 * u, 70 * u], c + [80, 6], c + [-10, -4], c + [-120, -100 * u], c + [-180 * u, -30 * u], c + [-60, 14], c + [0, 8]]); w.band(lie(P1, 40), KT[0], 1.4); w.band(lie(P2, 40), KT[1], 2.2); w.strand(curve([c + [-22, -26], c + [2, 0], c + [-18, 30]]), 20, COP2, 2) if u > .6 else None
KT = (small(UP, .36), small(LOW, .36)); w.move(knot, T(19), 1e9, False); w.lead([(1000, 2830), (1200, 2770), (1330, 2690), (1520, 2640), (1700, 2700)], COP, T(19) - .1, T(20, .4), 10, 1, .2)
CAM = [(0, 1350, 2330, 1500, .10, .012), (1.4, 1350, 2330, 1480, .10, .004), (2.9, 1350, 2350, 1540, .10, 0), (T.L[2][1], 1350, 2370, 1580, .08, -.01), (B[1] + .5, 1350, 2980, 1980, .10, 0), (T.L[4][1], 1350, 3010, 1860, .09, .01), (T(6), 1350, 2870, 1940, .08, 0), (T.L[7][1] - .1, 1350, 2900, 1880, .08, 0), (T(8, .04), 1400, 1465, 1760, .09, .01), (T.L[8][1] - .4, 1400, 1465, 1745, .08, .01), (T(9, .25), 1640, 4480, 1640, .11, -.01), (T.L[10][1], 1600, 4510, 1500, .09, 0), (T(12, .3), 1350, 4540, 1330, .10, .01), (T(14), 1330, 4540, 1240, .09, 0), (T.L[14][1], 1330, 4540, 1190, .08, 0), (T(15, .6), 1540, 4560, 1500, .09, 0), (T(16, .6), 1250, 4540, 1210, .08, -.01), (T.L[17][1], 1230, 4540, 1160, .07, 0), (T(18, .12), 1250, 2820, 2010, .07, 0), (T(20), 1250, 2825, 1980, .06, .01), (T.L[20][1], 1250, 2830, 1970, .06, .01), (T.end + 2.1, 1350, 2730, 3130, 0, 0), (TOTAL, 1350, 2730, 3170, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#1b2433'), t, TOTAL - 2.6, True)
