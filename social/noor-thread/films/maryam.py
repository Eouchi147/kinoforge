"""The Thread: Maryam. Bare unbleached hemp and one palm trunk, sewn row by row down the whole height of the cloth. The thread is as thin as a hair against it. It lies once round the trunk and gives one small pull, and the dates come down like rain; only at the end, when we pull back, does the palm get its green crown."""
from thread import *
VF, VT, GO = .24, 13.54, 1.3  # what is heard of 19:25 (all of it), and the seconds the camera needs to climb to it
T = Talk('thread-maryam', [2, 6, 2, 1, 4, 3, 3], hold={0: 1.0, 1: 1.2, 2: 1.0, 3: GO + VT - VF + 1.0, 4: 1.7, 5: 1.0, 6: 1.0}); TOTAL = round(T.end + 7.6, 2); B = T.B + [T.end]; V0 = T.L[10][1] + GO; V1 = V0 + VT - VF
w = work = Work(2900, 6300, '#e8dcc4', 'hemp', 'coast_sand_05', (.66, .60, .52), '#9b8c74', '#b8a888', .16); BARK, BARK2, BARK3, GREEN, GREEN2, GREEN3, DATE, DATE2, WATER, WATER2, WHITE, INK, CREAM, GOLD = '#8a5c3c', '#6b432a', '#a87a52', '#4c7f3c', '#74a34e', '#35602f', '#8e1f26', '#b8353a', '#3b8fb5', '#8fcbe0', '#fffdf6', '#43291c', '#f6ecd8', '#d9a441'
rn = np.random.default_rng(51); CX = 1450; TOP, FOOT = 1180, 5120; wid = lambda y: 118 + 74 * go((y - TOP) / (FOOT - TOP)) ** 1.4 + 46 * go((y - FOOT + 260) / 260)
# ---- 1 only the trunk, down the whole height of the cloth
def trunk(y0, y1, t0, t1):
    n = max(1, int((y1 - y0) / 62)); dt = (t1 - t0) / n
    for i in range(n):
        y = y0 + (y1 - y0) * i / n; h = wid(y); t = t0 + dt * i; st = []
        for j, x in enumerate(np.arange(-h, h, 9.5)): u = x / h; c = hexa((BARK, BARK2, BARK3)[(i * 5 + j) % 3]) * (1.12 - .5 * abs(u + .25) ** 1.6) * rn.uniform(.9, 1.08); st.append([CX + x, y + 34 * u * u + rn.uniform(-5, 5), CX + x + 3, y + 74 + 34 * u * u + rn.uniform(-7, 7), 10, *c, 1.6])
        w.add(st, t, t + dt * .8); w.row([(CX - h, y + 34), (CX - h * .5, y + 10), (CX, y), (CX + h * .5, y + 10), (CX + h, y + 34)], BARK2, t + dt * .6, t + dt, 22, -8, 11)
        if i % 3 == 1: s_ = 1 if i % 2 else -1; w.row([(CX + s_ * h * .96, y + 50), (CX + s_ * (h + 34), y + 14)], BARK3, t + dt * .8, t + dt, 20, -8, 15)
trunk(TOP, 3300, -4.5, 0); trunk(3300, FOOT, 0, T(1, .15)); w.words(T, 0, (760, 2360), 112, INK, t0=-1.8, t1=1.7, col2=BARK2, wide=800, k=.8)
# the thread: thin, tight, shaking, low against the bark
th = '#fdfaf0'; w.zigzag([(2560, 4760), (2300, 4720), (2060, 4790), (1880, 4760), (1760, 4820)], th, T(1), T(1, .98), lambda k: 10 + 16 * k, 15, 9); w.zigzag([(1760, 4820), (1720, 4700), (1735, 4560), (1716, 4430)], th, T(1, .98), T(2) - .2, 13, 14, 9)
w.text('Maryam', (1955, 4170), 116, GREEN3, T(2, .25), T(2, .9)); w.text('مريم', (1955, 4316), 136, GREEN3, T(2, .7), T(3) - .1, ar=True); w.text('عليها السلام', (1955, 4448), 70, GREEN3, T(3), T(3, .9), ar=True)
w.words(T, 4, (892, 4240), 76, INK, col2=BARK2, wide=600, k=.84)
# ---- 2 a stream under her
def stream(t):  # light moves along it
    f = go((t - T(9) + .1) / 2.6) ** .8
    if f <= 0: return
    P = SM[:max(4, int(f * len(SM)))]; [w.strand(P + np.c_[0 * P[:, 0], o + 7 * np.sin(P[:, 0] / 70. + t * 2.6 + o)], z, c, 1.0) for o, z, c in ((0, 40, WATER), (-20, 19, '#5fb0d0'), (18, 17, '#2c7697'))]; n = len(P)
    for k in range(9): a = int(((k / 9 + t * .10) % 1) * n); q = P[a:a + 34]; w.strand(q + [0, -6 + 15 * np.sin(k * 2.1) + 0], 7, WATER2 if k % 3 else WHITE, .8) if len(q) > 8 else None
SM = curve([(CX - 40, 5214), (1300, 5250), (1000, 5230), (760, 5300), (420, 5290), (60, 5370), (-420, 5380)], 9.); w.row([(CX - 26, 5190), (CX + 6, 5196)], WATER, T(8, .5), T(8, .6), 22, -8, 16); w.move(stream, T(9) - .1, 1e9, False)
for i, (x, y) in enumerate(((1150, 5180), (930, 5190), (640, 5240), (330, 5226), (1080, 5320), (560, 5360), (250, 5370))): [w.leaf(x + 9 * j, y, -1.571 + .38 * j, 62 - 9 * abs(j), (GREEN, GREEN2, GREEN3)[(i + j) % 3], T(9, .3) + .16 * i, T(9, .3) + .16 * i + .5, .15) for j in (-2, -1, 0, 1, 2)]
# ---- the verse, sewn beside the trunk, word after word as it is recited; the ripe dates in their own red
AY = 'وَهُزِّىٓ إِلَيْكِ|بِجِذْعِ ٱلنَّخْلَةِ|تُسَٰقِطْ عَلَيْكِ|رُطَبًۭا جَنِيًّۭا'; WT = [.24, 3.18, 3.75, 4.62, 7.09, 8.43, 9.92, 11.75]; TR = ['And shake toward you', 'the trunk of the palm tree;', 'it will drop upon you', 'ripe, fresh dates.', "Qur'an 19:25"]
def verse(txt, xm, y, size, pitch, cols, times, th=5.4):
    """each word when the reciter says it"""
    f = lettering(size, True); kw = dict(direction='rtl', language='ar'); k = 0; m0 = len(w.marks)
    for l, col in zip(txt.split('|'), cols):
        W_ = l.split(); xr = xm + f.getlength(l, **kw) / 2; a = w.now(); w.text(l, (xm, y), size, col, 0, 1, ar=True, w=th); it = w.items[a:]; del w.items[a:]; X = [xr - f.getlength(' '.join(W_[:i]), **kw) if i else xr + 60 for i in range(len(W_))] + [-1e9]
        for i in range(len(W_)):
            t0 = times[k]; t1 = min(times[k + 1] if k + 1 < len(times) else t0 + 1.1, t0 + 1.5) - .04; k += 1
            for j, (_, _, q, s_) in enumerate(it):
                c = (q[:, 0] + q[:, 2]) / 2; q = q[(c <= X[i]) & (c > X[i + 1])]
                if len(q): w.items.append((t0 + .10 * (j > 0), t1, q, s_))
        y += pitch
    del w.marks[m0:]
verse(AY, 2110, 1880, 172, 288, (GREEN3, GREEN3, GREEN3, DATE), [V0 + q - VF for q in WT])
# ---- 3 the thread goes once round the trunk; one small pull
RY = 4560; pull = T.L[14][1] + .25; h = wid(RY)
def rope(t_, t=T(11), h=h):
    g = go((t_ - t) / 1.6); p = np.sin(np.pi * go((t_ - pull) / .55)); s_ = 34 * p; A = curve([(CX - h - 4, RY - 26), (CX - h * .5, RY + 6 + s_ * .3), (CX, RY + 16 + s_ * .3), (CX + h * .5, RY + 6), (CX + h + 6, RY - 30), (CX + h + 150 + s_, RY + 40 + s_ * 1.4), (1880 + s_, RY + 110 + s_ * 1.6), (1960 + s_, RY + 230 + s_)]); w.strand(A[:max(3, int(g * len(A)))], 13, th, 2 + 2 * p)
w.move(rope, T(11), 1e9, False)
# red rain: every date falls from above the picture, lands, rolls a little and stays
dt_ = piece(disc(24, 17), DATE, lambda p: p.fill(disc(24, 17), (0, 0), DATE, 0, 1, .3, 5, 40, blend=DATE2, edge=False), 'silk', 1.2); r = np.random.default_rng(4); D = [(pull + .55, 1250, 5040)]
D += [(pull + 1.0 + 3.6 * (i / 74) ** .75, *((r.uniform(1000, 1330) if i % 2 else r.uniform(1620, 2420)), r.uniform(4990, 5150))) for i in range(74)]; D.sort(key=lambda q: q[2])
def rain(t_):
    for i, (a, x, y) in enumerate(D):
        u = t_ - a
        if u < 0: continue
        f = min(1, u / .62); hop = 46 * abs(np.sin((u - .62) * 8)) * np.exp(-(u - .62) * 5) if u > .62 else 0; w.put(dt_, x + 26 * go((u - .62) / .5) * (1 if i % 2 else -1), y - 2600 * (1 - f * f) - hop, 1, i * 1.7 + 3 * (1 - f), 1.4 + 9 * (1 - f) + hop / 12)
w.move(rain, pull, 1e9, False)
t = T(15) - .2; cp = Shape(300, 190).poly([(8, 30), (150, 58), (292, 26), (240, 140), (150, 182), (66, 144)]).m; w.fill(cp, (700, 4960), GREEN2, t, t + .6, .5, 6.4, 50, blend=GREEN3); w.row([(712, 4996), (850, 5024), (988, 4992)], GREEN3, t + .5, t + .7, 18, -6, 9); w.row([(740, 5008), (850, 5030), (960, 5006)], WATER2, t + .7, t + .9, 18, -5, 12); w.knots([(806, 4990), (850, 4998), (894, 4988), (830, 4964), (872, 4962)], DATE2, t + .8, t + 1.2, 36)
RG = [(CX + 1010 * np.cos(v), 5110 + 330 * np.sin(v)) for v in np.linspace(-1.40, 4.54, 60)]; w.trail(RG, WHITE, T(17) - .2, T.L[17][1] + .7, 13)
# ---- 4 morning: the crown at last
w.dim = lambda t_: .92 + .08 * go((t_ - B[6] + .4) / 1.6); w.lamp(700, 1300, 2300, lambda t_: .30 * go((t_ - B[6] + .4) / 2), '#ffe0a8'); cr = T.end + .3; TIP = (CX, TOP + 14); r = np.random.default_rng(2)
for i, a in enumerate((-1.571, -2.0, -1.14, -2.42, -.72, -2.86, -.28, -3.25, .11, -3.62, .48)):
    L = r.uniform(820, 960) * (1 if abs(a + 1.571) > .7 else .86); c, d = np.cos(a), np.sin(a); P = curve([TIP, (TIP[0] + c * L * .4, TIP[1] + d * L * .42 - 60), (TIP[0] + c * L * .78, TIP[1] + d * L * .72 + 30), (TIP[0] + c * L, TIP[1] + d * L * .8 + 230)]); t = cr + .13 * i; w.row(P[::8], GREEN3, t, t + .8, 26, -9, 14); st = []
    for k in np.arange(16, len(P) - 4, 5): e = P[min(k + 4, len(P) - 1)] - P[k - 4]; e /= np.linalg.norm(e) + 1e-6; q = k / len(P); l = 150 * np.sin(np.pi * min(1, q * .86 + .14)) ** .7; col = hexa((GREEN, GREEN2, GREEN3)[int(k) % 3]) * r.uniform(.92, 1.08); st += [[*P[k], *(P[k] + (e * .75 + s_ * np.array([-e[1], e[0]]) * .72) * l), 8.4, *(col * (1.06 if s_ < 0 else .92)), 1.8] for s_ in (-1, 1)]
    w.add(st, t + .1, t + 1.0)
for i, (x, y) in enumerate(((CX - 110, TOP + 130), (CX + 118, TOP + 120), (CX - 10, TOP + 170))): w.row([(CX, TOP + 20), (x, y - 60)], GOLD, cr + 1.2, cr + 1.4, 22, -8, 8); w.knots([(x + r.normal(0, 40), y + 60 * abs(r.normal()) - 20) for _ in range(24)], [(DATE, DATE2)[int(v)] for v in r.integers(0, 2, 24)], cr + 1.3 + .1 * i, cr + 1.9 + .1 * i, 32)
CAM = [(0, 1080, 2700, 1700, .12, .02), (1.8, 1090, 2760, 1660, .12, .01), (T.L[0][1] - .3, 1120, 2860, 1680, .12, 0), (T(1, .08), 1600, 4740, 1700, .10, 0), (T.L[1][1] + .4, 1700, 4740, 1620, .10, 0), (T(2, .4), 1800, 4740, 1600, .09, 0), (T.L[3][1] - .3, 1800, 4740, 1580, .09, 0), (T(4, .22), 1395, 4760, 1810, .09, 0), (T.L[7][1], 1395, 4750, 1760, .09, 0), (T(8, .3), 1400, 4770, 1740, .10, 0), (T(9), 1395, 4780, 1760, .10, 0), (T.L[9][1] + .5, 1345, 4790, 1840, .10, 0), (T(10, .5), 1410, 4780, 1790, .10, 0), (T.L[10][1] - .05, 1420, 4770, 1780, .10, 0), (V0 - .1, 1930, 2655, 1560, .06, 0), (V1 + .5, 1930, 2650, 1520, .06, 0),
    (T(11, .15), 1915, 4770, 1470, .10, 0), (T(12), 1915, 4770, 1430, .11, 0), (T.L[13][1], 1930, 4760, 1500, .10, 0), (T.L[14][1], 1920, 4770, 1440, .11, 0), (pull + .3, 1915, 4760, 1430, .11, 0), (pull + 1.4, 1480, 4640, 1920, .10, 0),
    (T(15, .4), 1430, 4720, 1960, .10, 0), (T(16), 1420, 4740, 1960, .09, 0), (T(17, .4), 1450, 4830, 2180, .07, 0), (T.L[17][1] + .6, 1450, 4830, 2190, .07, 0), (T.L[18][1], 1450, 4835, 2170, .07, 0), (T(19, .5), 1915, 4870, 1460, .09, 0), (T.L[19][1], 1915, 4870, 1430, .09, 0), (T(20, .5), 1420, 4830, 1800, .09, 0), (T.end, 1420, 4830, 1770, .09, 0), (T.end + 2.4, 1450, 3150, 3560, 0, 0), (TOTAL, 1450, 3150, 3640, 0, 0)]
def over(img, t):
    e = min(go((t - V0 - .3) / .8), go((V1 + .45 - t) / .5))
    if e > 0: k = Image.new('L', (W, 420)); d = ImageDraw.Draw(k); [d.text((655, 40 + 60 * i + 14 * (i == 4)), l, font=lettering(42 if i < 4 else 34, weight=560), fill=255 if i < 4 else 210, anchor='mm') for i, l in enumerate(TR)]; m = np.array(k, f32)[..., None] / 255 * e; img[1210:1630] = img[1210:1630] * (1 - m) + hexa(INK) * m
    return ending(subtitle(img, t, T, INK), t, TOTAL - 2.6, True)
if __name__ != '__main__' and 'frames' in sys.argv: print(f'verse {V0:.2f} to {V1:.2f} aaqib-019025.flac from {VF} for {VT - VF:.2f} | seconds {TOTAL}')
