"""The Thread: Asiyah. Royal purple silk, far too much gold, and one plain white thread that is hers. Heavy golden columns are sewn from the top down; her white stitch lies across the blades; and while the columns unravel and fall down the whole cloth as loose thread, the small white house stays, with a light in its window."""
from thread import *
from scipy.interpolate import PchipInterpolator as PCHIP
T = Talk('thread-asiyah', [4, 3, 3, 4, 3, 4, 3], hold={0: .4, 1: .4, 2: .7, 3: .6, 4: .7, 5: .6, 6: 1.0}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]
w = work = Work(2800, 6200, '#5b3a7c', 'silk', 'marble_01', (.46, .42, .40), '#a98fc4', '#7a5a9c', .15); GOLD, GOLD2, GOLD3, WHITE, WHITE2, NILE, NILE2, NILE3, GREY, GREY2, RED, TURQ, TAR, CREAM = '#dc9c2c', '#f6ca62', '#a8701a', '#fffdf6', '#dcd8ea', '#2f9a94', '#5fc4b4', '#1f6f7c', '#8f959c', '#d3d7db', '#b23a2e', '#3fa79a', '#2c1c16', '#fbeecb'
rn = np.random.default_rng(41)
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
def sat(P, col, t0, t1, ang=0., blend=None, th=6.4, most=64, edge=True, on=None): m, o = poly(P); (on or w).fill(m, o, col, t0, t1, ang, th, most, blend=blend, edge=edge)
def box(x, y, a, h, *k, **q): sat([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], *k, **q)
# ---- 1 columns, too many and too heavy
w.words(T, 0, (1400, 230), 112, CREAM, t0=-2.4, t1=1.5, col2=GOLD2, wide=1240, k=.8); COL = []; order = [3, 2, 4, 1, 5, 0, 6]
for n, k in enumerate(order):
    x = 1400 + 372 * (k - 3); t = -3.2 + n * 1.35; d = 2.6; a = w.now()
    sat([(x - 118, 612), (x + 118, 612), (x + 96, 690), (x + 66, 760), (x - 66, 760), (x - 96, 690)], GOLD2, t, t + d * .16, 0, GOLD, 7, 80); [w.row([(x + 26 * j, 752), (x + 40 * j, 622)], (TURQ, RED)[abs(j) % 2], t + d * .14, t + d * .2, 22, -7, 9) for j in (-2, -1, 0, 1, 2)]
    for i in range(6): y = 770 + 112 * i; box(x - 66 - 1.5 * i, y, 132 + 3 * i, 100, GOLD, t + d * (.2 + .12 * i), t + d * (.32 + .12 * i), 0, GOLD3, 7.4, 84); box(x - 72 - 1.5 * i, y + 98, 144 + 3 * i, 14, (TURQ, RED)[i % 2], t + d * (.30 + .12 * i), t + d * (.33 + .12 * i), 0, None, 6, 40)
    box(x - 112, 1444, 224, 52, GOLD2, t + d * .92, t + d, 0, GOLD, 7, 70); COL.append((a, w.now(), x))
[w.row([(c + 186 * f, 1506), (c + 186 * f + 30 * f, 1530), (c + 186 * f + 14 * f, 1546)], '#40265a', 6 + .1 * i, 6.4 + .1 * i, 16, -5, 7) for i, c in enumerate(range(656, 2200, 372)) for f in (-1, 1)]
t = T(3) - .3
for j in range(13): w.soft = True; w.row([(x, 1580 + 14 * j + 9 * np.sin(x / 120. + j * .8)) for x in range(8, 2794, 46)], (NILE, NILE2, NILE3, NILE, '#3fb0a6')[j % 5], t + .10 * j, t + 1.5 + .10 * j, 58, 4 if j % 3 else 16, 10.5)
w.soft = False
bm = Shape(260, 150).poly([(6, 34), (254, 34), (236, 146), (24, 146)], False).poly([(0, 8), (260, 8), (260, 40), (0, 40)], False).m
def crate(p): [box(6 + 2 * i, 36 + 28 * i, 248 - 4 * i, 28, (TAR, '#3d281d')[i % 2], 0, 1, 0, '#1d120d', 6.4, 80, False, p) for i in range(4)]; box(0, 8, 260, 32, '#4a3022', 0, 1, 0, TAR, 6.4, 80, False, p); p.row([(8, 22), (252, 22)], GOLD3, 0, 1, 16, 8, 6); [p.row([(x, 40), (x, 144)], '#6b4a34', 0, 1, 18, -6, 8) for x in (70, 190)]
ark = piece(bm, TAR, crate, bevel=.8); fl = PCHIP([T(4) - .4, T(4, .8), T(5, .8), T(6), T(9)], [-150, 760, 1330, 1470, 1500]); ripple = [curve([(x, 1700 + 9 * np.sin(x / 120. + 5)) for x in range(-300, 2900, 60)])]
def river(t): x = float(fl(min(t, T(9)))); y = 1606 + 9 * np.sin(t * 2.1); w.put(ark, x, y, .92, .05 * np.sin(t * 1.7), 2.2); [w.strand(np.array([(x + u, 1672 + 13 * j + 7 * np.sin((x + u) / 60. + t * 2 + j)) for u in range(-170, 171, 20)]), 9, (NILE2, NILE)[j], 1.2) for j in (0, 1)]
w.move(river, T(4) - .4, 1e9, False)
# ---- 2 blades on the bank; her one white stitch across them
KN = 130
for i in range(7):
    x = 620 + 260 * i; t = T(6) - .3 + .14 * i; w.row([(x, 2040 + KN), (x, 2190 + KN)], '#6b4a34', t, t + .3, 24, -8, 24); w.knots([(x, 2034 + KN)], GOLD3, t + .2, t + .3, 40); w.knots([(x, 2198 + KN)], GOLD3, t + .3, t + .35, 34); sat([(x + a_, b_ + KN) for a_, b_ in ((-15, 2206), (15, 2206), (18, 2290), (70, 2380), (74, 2460), (26, 2540), (30, 2460), (18, 2394), (-24, 2310))], GREY, t + .3, t + .8, .5, GREY2, 6, 60)
w.trail([(x, y + KN) for x, y in ((300, 2330), (620, 2312), (880, 2326), (1140, 2312), (1400, 2326), (1660, 2312), (1920, 2326), (2180, 2312), (2520, 2330))], WHITE, T(7) - .1, T(7, .95), 17); w.words(T, 7, (1400, 2782), 120, WHITE, t0=T(7), t1=T.L[7][1] + .3, col2=WHITE, wide=1500, k=.86)
w.text('Asiyah', (1400, 3130), 160, WHITE2, T(8, .1), T(8, .9)); w.text('آسية', (1270, 3318), 150, WHITE2, T(8, .7), T(9, .2), ar=True); w.text('عليها السلام', (1580, 3314), 80, WHITE2, T(9, .1), T(9, .6), ar=True)
# ---- 3 two threads part
w.trail([(2520, 2330 + KN), (2660, 2760), (2600, 3170), (2100, 3390), (1420, 3420)], WHITE, T(9, .3), T(10) - .1, 14, False); t = T(10)
for j in range(6): w.row(curve([(1400 - 20 * j, 3440 + 16 * j), (1080 - 16 * j, 3560 + 22 * j), (720 - 10 * j, 3700 + 28 * j), (470, 3880 + 36 * j), (20, 4010 + 40 * j)])[::8], (GOLD, GOLD2, GOLD3)[j % 3], T(11) - .2 + .06 * j, T(11, .9) + .06 * j, 34, -12, 20)
for i in range(3): x = 300 + 210 * i; y = 3760 - 130 * i; box(x - 38, y - 250, 76, 230, GOLD, T(11, .5) + .2 * i, T(12) + .2 * i, 0, GOLD3, 6.6, 70); box(x - 58, y - 282, 116, 36, GOLD2, T(12) + .2 * i, T(12, .3) + .2 * i, 0, GOLD, 6.6, 70)
w.trail([(1420, 3420), (1660, 3500), (1840, 3720), (1960, 3960), (2130, 4060)], WHITE, T(12), T(13), 15); sx, sy = 2160, 3560
sat([(sx + 120 * np.cos(v), sy + 120 * np.sin(v)) for v in np.linspace(0, 6.283, 50)], '#ffd23f', T(13) - .2, T(13, .3), 0, '#ff9a2a', 7, 80)
for q in range(3): w.add([[sx + R0 * np.cos(v), sy + R0 * np.sin(v), sx + (R0 + 44) * np.cos(v), sy + (R0 + 44) * np.sin(v), 9, *(hexa(('#ffd23f', '#ff9a2a', '#fff0a8')[(i + q) % 3])), 1.6] for i, v in enumerate(np.linspace(0, 6.283, 25 + 8 * q)[:-1]) for R0 in [150 + 66 * q + 8 * (i % 2)]], T(13, .2 + .2 * q), T(13, .4 + .2 * q))
w.lamp(sx, sy + 200, 620, lambda t: .55 * go((t - T(13, .2)) / 1.2) * (1 - .6 * go((t - T(15)) / 1.5)) * (1 + .06 * np.sin(t * 6)), '#ffcf5a')
# ---- 4 what she asked for, in the order she asked for it
w.trail([(2130, 4060), (2300, 4180), (2500, 4400), (2520, 4800), (2380, 5200), (2100, 5480), (1700, 5500), (1660, 5492)], WHITE, T(14), T(16) - .1, 14); w.words(T, 15, (1400, 4400), 108, WHITE, t0=T(15) - .1, t1=T.L[15][1] + .2, col2=WHITE, wide=1500, k=1.05); w.words(T, 16, (1400, 4900), 108, WHITE, t0=T(16) - .1, t1=T.L[16][1] + .3, col2=WHITE, wide=1500, k=1.05)
hx, hy = 1400, 5492; t = T(16) - .1; box(hx - 200, hy - 270, 400, 270, WHITE, t, t + 1.3, 0, '#efeaf6', 7, 84); w.row([(hx - 226, hy - 280), (hx + 226, hy - 280)], WHITE, t + 1.2, t + 1.5, 30, -10, 26); w.row([(hx - 250, hy + 10), (hx + 260, hy + 10)], WHITE2, t + 1.2, t + 1.6, 30, -10, 18); box(hx - 130, hy - 176, 104, 176, '#7d6a9c', t + 1.4, t + 1.9, 1.571, '#665386', 6.2, 70); box(hx - 150, hy, 144, 22, '#efeaf6', t + 1.8, t + 2.0, 0, WHITE2, 6, 60); box(hx + 44, hy - 190, 96, 96, '#4a3468', t + 1.5, t + 1.9, 0, '#3a2754', 6, 60); L0 = T(20) - .1; box(hx + 44, hy - 190, 96, 96, '#ffdf7e', L0, L0 + .6, 0, '#ffc24a', 6, 60, edge=False)
[w.row(P, WHITE, a, a + .1, 20, -6, 8) for a in (t + 1.95, L0 + .65) for P in ([(hx + 92, hy - 190), (hx + 92, hy - 94)], [(hx + 44, hy - 142), (hx + 140, hy - 142)])]
w.lamp(hx + 92, hy - 130, 420, lambda t: 1.0 * go((t - L0 - .2) / .7) * (1 + .03 * np.sin(t * 5)), '#ffcf7a'); w.lamp(1400, 2800, 760, lambda t: .5 * go((t - T(7)) / 1), '#fff2e0'); w.lamp(1400, 4640, 700, lambda t: .42 * go((t - T(15)) / 1), '#fff2e0'); w.lamp(1400, 4440, 560, lambda t: .55 * go((t - T(18, .5)) / .8) * (1 - .55 * go((t - B[6]) / 1)), '#fff2d8'); w.dim = lambda t: 1 - .12 * go((t - B[4]) / 1.5) * (1 - .5 * go((t - B[6]) / 1.5))
# ---- 5 the gold comes undone and falls
r = np.random.default_rng(7); u0, u1 = T(21) + .1, T(22, .75); HEAP = []
for n, (a, b, x) in enumerate(sorted(COL, key=lambda c: abs(c[2] - 1400), reverse=True)):
    t = u0 + (u1 - u0 - 1.5) * n / 6; w.unpick(a, b, t, t + 1.5)
    for j in range(5): c = np.array([r.uniform(280, 560) if x < 1400 or (x == 1400 and j % 2) else r.uniform(2300, 2560), 5790 + r.uniform(-90, 90)]); HEAP.append((t + .25 * j, x + r.uniform(-60, 60), curve(c + np.c_[r.normal(0, 100, 7), r.normal(0, 52, 7)]), (GOLD, GOLD2, GOLD3)[j % 3]))
def fall(t):
    for a, x, P, c in HEAP:
        if t < a: continue
        u = min(1, (t - a) / 2.3); e = u * u; k = np.linspace(0, 1, 60); Q = P[np.linspace(0, len(P) - 1, 60).astype(int)]; y0 = 700 + 800 * k; S_ = np.stack([x + 26 * np.sin(k * 9 + t * 3) * min(1, u * 4), y0], 1); m = go((u - .55) / .45) ** 1.5; C = S_ + np.array([(Q[:, 0].mean() - x) * go(u / .44), 4700 * u ** 3.2]); w.strand(C * (1 - m) + Q * m, 12, c, 2 + 6 * (1 - u))
w.move(fall, u0, 1e9, False)
CAM = [(0, 1400, 850, 1640, .10, .02), (1.0, 1400, 850, 1700, .10, .01), (T(1), 1400, 960, 1900, .09, 0), (T.L[2][1], 1400, 1010, 1980, .09, 0), (T(3, .5), 1400, 1130, 1740, .09, 0), (T(4, .3), 1100, 1210, 1640, .09, 0), (T.L[5][1], 1340, 1210, 1560, .09, 0), (T(6, .4), 1400, 2050, 1900, .08, 0), (T.L[6][1], 1400, 2100, 1860, .08, 0), (T(7, .5), 1400, 2450, 1780, .09, 0), (T(8, .4), 1400, 2770, 1700, .09, 0), (T.L[9][1], 1400, 2790, 1640, .09, 0), (T(10, .5), 1400, 3560, 2100, .08, 0), (T(12), 1300, 3640, 2300, .07, 0), (T(13, .3), 1640, 3700, 2080, .08, 0), (T.L[13][1], 1640, 3730, 2020, .08, 0),
    (T(14, .5), 1640, 4100, 1990, .08, 0), (T(15), 1400, 4480, 1760, .08, 0), (T.L[15][1], 1400, 4560, 1700, .08, 0), (T(16, .6), 1400, 4960, 1740, .08, 0), (T.L[17][1], 1400, 5010, 1680, .08, 0), (T(19), 1400, 4960, 1840, .08, 0), (T.L[19][1], 1400, 4960, 1800, .08, 0), (T(20, .6), 1400, 5060, 1500, .09, 0), (T.L[20][1] + .1, 1400, 5060, 1460, .09, 0), (T(21) - .05, 1400, 1174, 1640, .06, 0), (T(22, .84), 1400, 1180, 1600, .06, 0), (T(22, .87), 1400, 1184, 1604, .06, 0), (T(23, .18), 1400, 5010, 1860, .07, 0), (T.end, 1400, 5060, 1560, .08, 0), (T.end + .5, 1400, 5060, 1540, .08, 0), (T.end + 2.5, 1400, 3100, 3420, 0, 0), (TOTAL, 1400, 3100, 3480, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#f7eeff'), t, TOTAL - 2.6)
