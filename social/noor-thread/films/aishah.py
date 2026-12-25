"""The Thread: Aishah. Saffron cloth on blue velvet, an indigo curtain, dark striped beads. The necklace breaks in the second second, the beads roll away under a sleeping camel, and the same thread gathers them again, one after another, each with something she saw behind her door, until the string of beads is the first line of an open book."""
from thread import *
from scipy.interpolate import PchipInterpolator as PCHIP
T = Talk('thread-aishah', [3, 4, 3, 4, 3, 4], hold={0: .8, 1: .9, 2: .9, 3: .7, 4: .8, 5: 1.0}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]
w = work = Work(2800, 6330, '#eeb254', 'twill', 'velour_velvet', (.20, .42, .95), '#a06a24', '#d29440', .20); INDI, INDI2, INDI3, BEAD, BEAD2, CREAM, GOLD, SAND, SAND2, INK, WOOD, WHITE = '#28306f', '#3d4a9c', '#1a1f4a', '#45261a', '#6d402a', '#f7ecd0', '#ffd35c', '#c98a3f', '#a86a2c', '#241a3c', '#6b4427', '#fffaf0'
rn = np.random.default_rng(21)
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
def sat(P, col, t0, t1, ang=0., blend=None, th=6.4, most=64, edge=True, on=None): m, o = poly(P); (on or w).fill(m, o, col, t0, t1, ang, th, most, blend=blend, edge=edge)
def box(x, y, a, h, *k, **q): sat([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], *k, **q)
def onyx(k=1.):  # a dark bead with pale bands
    a, b = 62 * k, 46 * k; o = a + 4
    def sew(p):
        for x in np.arange(-a + 2, a - 1, 5.2): h = b * np.sqrt(max(.02, 1 - (x / a) ** 2)); s_ = abs(abs(x) - .34 * a) < .10 * a or abs(x) < .05 * a; p.add([[o + x, o - h, o + x, o + h, 7.4, *(hexa(CREAM if s_ else BEAD if abs(x) < .7 * a else BEAD2) * rn.uniform(.94, 1.05)), 1.5]], 0, 1)
    return piece(disc(a, b), BEAD, sew, 'silk', 1.4)
bd = onyx()
# ---- 1 the necklace breaks
w.words(T, 0, (1400, 268), 96, INDI, t0=-2.4, t1=1.4, col2=INDI3, wide=1240, k=.8); N = 17; br = 1.15; GY = 1652; hang = lambda k: np.array([470 + 1860 * k, 600 + 1560 * k * (1 - k)]); land = [1590 + 38 * i + rn.uniform(-10, 10) for i in range(N)]; drop = [(1 - abs(i - 8) / 9) for i in range(N)]
def necklace(t):
    u = max(0, t - br); f = go(u / .5)
    if u == 0: q = np.array([hang(k) for k in np.linspace(0, 1, 60)]); w.strand(q, 9, GOLD, 1.6)
    else:
        for s_ in (0, 1): a = hang(s_); th = (.10 + .9 * np.exp(-u * 1.1) * np.cos(u * 3.4)) * (1 if s_ == 0 else -1); L = 900; q = np.linspace(0, 1, 24); w.strand(np.stack([a[0] + L * q * np.sin(th * (.6 + .4 * q)) + 18 * np.sin(q * 7 + u), a[1] + L * q * np.cos(th * (.6 + .4 * q)) * .92], 1), 9, GOLD, 1.8)
    for i in range(N):
        x, y = hang((i + 1) / (N + 1)); d = u - .05 * abs(i - 8); a = np.arctan2(1560 * (1 - 2 * (i + 1) / (N + 1)), 1860)
        if d <= 0: w.put(bd, x, y, 1, a, 1.6); continue
        tf = np.sqrt((GY - y) / 1500); X = land[i]
        if d < tf: w.put(bd, x + (X - x) * .12 * d / tf, y + 1500 * d * d, 1, a + d * 5, 4)
        else: e = d - tf; g = 1 - np.exp(-e * 1.5); hop = 90 * abs(np.sin(e * 6)) * np.exp(-e * 3); xx = x + (X - x) * (.12 + .88 * g); w.put(bd, xx, GY - 10 * (i % 3) - hop, 1, a + 5 * tf + (xx - x) / 60, 1.6 + hop / 30)
w.move(necklace, -9, 1e9, False)
# sand, a caravan that has stopped, and one camel asleep
for x, a, h, s_, c, c2 in ((520, 1500, 150, 3, '#d99a4a', '#b97833'), (2250, 1500, 190, 5, '#cf8f42', '#ad6c2c')):
    q = np.linspace(0, 1, 40); sat([(max(6, min(2794, x - a / 2 + a * k)), 1600 - h * np.sin(np.pi * k) ** 1.6) for k in q] + [(max(6, min(2794, x + a / 2)), 1604), (max(6, x - a / 2), 1604)], c, -1.5, 1.6, .10, c2, 7, 80)
[w.row(curve([(20 + 90 * j, 1690 + 26 * j), (700, 1712 + 26 * j), (1500, 1688 + 26 * j), (2780 - 120 * j, 1706 + 26 * j)])[::10], (SAND, SAND2)[j % 2], .2 + .3 * j, 1.8 + .3 * j, 28, 16, 7) for j in range(3)]
w.camel(520, 1462, .74, 1.6, 2.8, '#a4662f', '#7c4a20'); w.camel(880, 1470, .82, 2.0, 3.2, '#b0713a', '#875226'); up_ = T(5) + .1
cap = []; Work.camel(type('R', (), {'fill': lambda s, m, *a, **k: cap.append(m)})(), 0, 0, 2., 0, 1, load='#a8483a'); LG, BO = cap[0], np.maximum.reduce(cap[1:]); LG = LG.copy(); LG[:300] = 0
def coat(which):
    def sew(p): keep = p.fill; n = [0]; p.fill = lambda m, *a, **k: (keep(m, *a, **k) if (n[0] == 0) == which else None, n.__setitem__(0, n[0] + 1)); p.camel(0, 0, 2., 0, 1, '#b5743a', '#7d4a22', load='#a8483a'); p.fill = keep
    return sew
legs, trunk = piece(LG, '#7d4a22', coat(True), bevel=.6), piece(BO, '#b5743a', coat(False), bevel=.6); KX, FY = 1500, 1690
def riser(t):  # asleep on its folded legs; then the hind legs, then the front ones
    if t < 1.2: return
    a = go((t - 1.2) / .8); u = go((t - up_) / 1.5); tilt = .16 * np.sin(np.pi * go((t - up_) / .9)) - .10 * np.sin(np.pi * go((t - up_ - .7) / .9)); q = .06 + .94 * u; y = FY - 344 - 170 * q; b = 4 * np.sin(t * 1.6); w.put(legs, 0, 0, H3=np.array([[1, 0, KX - 4.], [0, q, y + 340 - 344 * q + 4 * 0], [0, 0, 1.]]), lift=1.4, light=.6 + .4 * u) if q > .08 else None; w.put(trunk, KX + trunk[1].shape[1] / 2 - 4, y + trunk[1].shape[0] / 2 - 4 + b * (1 - u) * .5, 1, tilt, 1.6 + 6 * (1 - a))
w.move(riser, 1.2, 1e9, False)
# ---- 2 morning
w.dim = lambda t: .74 + .26 * go((t - T(3) + .2) / 2.2); t = T(3) - .1; u_ = np.linspace(np.pi, 2 * np.pi, 30); sat([(1180 + 150 * np.cos(v), 1604 + 150 * np.sin(v)) for v in u_], '#ff7a2a', t, t + 1.2, 0, '#ffc23c', 6.8, 80)
for i, v in enumerate(np.linspace(np.pi + .16, 2 * np.pi - .16, 13)): w.row([(1180 + 182 * np.cos(v), 1596 + 182 * np.sin(v)), (1180 + (268 if i % 2 else 330) * np.cos(v), 1596 + (268 if i % 2 else 330) * np.sin(v))], ('#ff7a2a', '#fff0b4')[i % 2], t + .8 + .05 * i, t + 1.1 + .05 * i, 24, -8, 11)
w.lamp(1180, 1520, 1300, lambda t: .24 * go((t - T(3)) / 2) * (1 - .6 * go((t - T(10)) / 2)), '#ffe0a0'); w.words(T, 4, (1620, 1956), 88, INDI, col2=INDI3, wide=1340, k=.86); w.lamp(KX + 330, 1650, 240, lambda t: .55 * go((t - T(6)) / .7) * (1 - go((t - T(8)) / 1)), '#fff0c8')
# ---- 3 her door; and a bead that goes back to the knot until it is through
t = T(7) - .4; w.row([(400, 2524), (1300, 2524)], WOOD, t, t + .5, 34, -11, 26); w.row([(420, 2500), (420, 3330)], WOOD, t + .1, t + .8, 34, -11, 34); w.row([(1280, 2500), (1280, 3330)], WOOD, t + .1, t + .8, 34, -11, 34); w.row([(380, 3336), (1320, 3336)], WOOD, t + .5, t + 1.0, 34, -11, 22)
for i in range(10): box(470 + 76 * i, 2566 + 6 * (i % 2), 77, 740, (INDI, INDI2, INDI, '#323c86')[i % 4], t + .5 + .07 * i, t + 1.2 + .07 * i, 1.571, (INDI3, INDI, '#222a62', INDI)[i % 4], 7, 84, edge=False)
w.row([(470, 3300), (1230, 3300)], GOLD, t + 1.6, t + 2.0, 18, 3, 11); w.add([[x - 24 + j * 5.4, 2524 - 20, x - 24 + j * 5.4, 2524 + 30, 7, *hexa(CREAM if j in (2, 6) else BEAD), 2.2] for x in range(500, 1260, 146) for j in range(9)], t + 1.2, t + 1.8); w.lamp(850, 2860, 520, lambda t: .35 * go((t - T(7)) / 1), '#ffe6b0')
w.text('Aishah', (850, 2790), 150, CREAM, T(7, .35), T(7, .9)); w.text('عائشة', (850, 2990), 168, GOLD, T(7, .7), T(8, .1), ar=True, w=5); w.text('رضي الله عنها', (850, 3160), 78, CREAM, T(8), T(8, .4), ar=True)
kn = (2080, 2640); w.trail([(1300, 2524), (1500, 2600), (1800, 2640), kn, (2360, 2632), (2820, 2560)], GOLD, T(7, .5), T(8) - .1, 13); w.knots([kn], GOLD, T(8) - .2, T(8) - .1, 50); w.knots([(kn[0] + 18, kn[1] - 12), (kn[0] - 16, kn[1] + 12)], '#e0a52c', T(8) - .15, T(8) - .05, 34); LN = curve([(1300, 2524), (1500, 2600), (1800, 2640), kn, (2360, 2632), (2820, 2560)])
sx = PCHIP([T(8) - .2, T(8, .25), T(8, .5), T(8, .8), T(9) - .2, T(9, .25), T(9, .8), T(10)], [1420, 1990, 1640, 1996, 1780, 1996, 2330, 2560])
def pearl(t): x = float(sx(min(t, T(10)))); i = int(np.argmin(np.abs(LN[:, 0] - x))); q = 7 * np.exp(-abs(x - 1996) / 12) * np.sin(t * 40); g = 1 + .10 * np.exp(-((x - kn[0]) / 60) ** 2); w.put(bd, x, LN[i, 1] + q, 1.05 * g, np.arctan2(*(LN[min(i + 9, len(LN) - 1)] - LN[max(i - 9, 0)])[::-1]), 2.4)
w.move(pearl, T(8) - .2, 1e9, False)
# ---- 4 in every bead one thing she saw at home
BX = [430, 1077, 1723, 2370]; BY = 4140; tb = [T(11) - .2, T(12) - .1, T(13) - .2, T(13, .45)]
for i, x in enumerate(BX):
    t = tb[i]; x0 = x - 647 if i else -60; w.row(curve([(x0 + (168 if i else 0), BY - 10), ((x0 + x) / 2, BY + 34), (x - 160, BY - 6)])[::8], GOLD, t - .5, t + .1, 24, -8, 13); w.add([[x + np.cos(a) * 124, BY + np.sin(a) * 124, x + np.cos(a) * 170, BY + np.sin(a) * 170, 11, *(hexa(CREAM if int(k // 6) % 4 == 3 else BEAD if k % 2 else BEAD2)), 2.0] for k, a in enumerate(np.linspace(0, 6.283, 145)[:-1])], t, t + .7); w.fill(disc(124), (x - 128, BY - 128), INDI3 if i == 0 else CREAM, t + .3, t + .9, 0, 6.4, 60, blend=INDI if i == 0 else '#f3dfae', edge=False)
w.row([(2370 + 168, BY - 6), (2660, BY + 20), (2830, BY - 40)], GOLD, tb[3] + .6, tb[3] + 1, 24, -8, 13); x, t = BX[0], tb[0] + .8
w.row([(x - 52, BY + 20), (x - 52, BY - 72)], CREAM, t, t + .2, 24, -8, 10); w.row([(x + 52, BY - 72), (x + 52, BY + 20)], CREAM, t, t + .2, 24, -8, 10); [w.row([(x - 52, y), (x + 52, y)], CREAM, t + .1, t + .3, 24, -8, 10) for y in (BY - 72, BY - 26, BY + 20)]; w.row([(x, BY - 72), (x, BY + 20)], CREAM, t + .1, t + .3, 24, -8, 8); w.knots([(x - 26, BY - 50), (x + 28, BY - 54), (x + 22, BY - 6), (x - 30, BY - 2)], WHITE, t + .3, t + .5, 13); [w.row([(x - 84 + 5 * j, BY + 48 + 12 * j), (x + 84 - 5 * j, BY + 48 + 12 * j)], ('#c9a45a', '#a67f3c')[j % 2], t + .2, t + .6, 16, -2, 10) for j in range(4)]
x, t = BX[1], tb[1] + .8; sat([(x - 62, BY - 34), (x + 62, BY - 34), (x + 46, BY + 76), (x - 46, BY + 76)], '#8a5a34', t, t + .5, 1.571, '#6b4427', 6, 60); [w.row([(x - 58 + k * .13, BY + k), (x + 58 - k * .13, BY + k)], '#caa36a', t + .4, t + .6, 18, -6, 8) for k in (-10, 48)]; w.row([(x - 60, BY - 36), (x + 60, BY - 36)], '#3f86a8', t + .4, t + .6, 22, -8, 12); w.row([(x - 60, BY - 34), (x - 44, BY - 82), (x, BY - 98), (x + 44, BY - 82), (x + 60, BY - 34)], '#caa36a', t + .5, t + .7, 16, -5, 8)
def sandal(x, y, k, t, f=1, mend=False):
    m = Shape(120, 240, k).poly([(60, 4), (100, 24), (108, 74), (92, 130), (98, 190), (84, 232), (44, 234), (28, 196), (32, 136), (14, 80), (22, 26)]).m; m = m if f > 0 else m[:, ::-1].copy(); w.fill(m, (x - 64 * k, y - 124 * k), '#9a6236', t, t + .25, 0, 5.6, 60, blend='#7a4a26'); c = x + 0; [w.row([(c + a * k, y - 46 * k + b * k), (c, y - 92 * k), ], '#4a2a16', t + .2, t + .3, 16, -6, 9 * k + 2) for a, b in ((-40, 20), (40, 20))]; w.row([(x - 32 * k, y + 44 * k), (x + 32 * k, y + 44 * k)], '#4a2a16', t + .2, t + .3, 16, -6, 9 * k + 2)
    if mend: [w.row([(x - 34 + 14 * j, y + 2 - 9 * (-1) ** j), (x - 20 + 14 * j, y + 2 + 9 * (-1) ** j)], GOLD, t + .5 + .1 * j, t + .6 + .1 * j, 16, -4, 7) for j in range(5)]
sandal(BX[2], BY, .86, tb[2] + .8, 1, True); x, t = BX[3], tb[3] + .8; box(x - 96, BY + 26, 192, 44, '#6f8fd0', t, t + .3, 0, WHITE, 6, 30); [(sat([(a + 46 * np.cos(v), b + 34 * np.sin(v)) for v in np.linspace(0, 6.283, 26)], '#d08c3e', t + .3, t + .6, .3, '#a8642a', 6, 60), w.row([(a - 20, b - 8), (a + 18, b - 12)], '#f3cf8a', t + .6, t + .7, 14, 2, 6)) for a, b in ((x - 44, BY + 6), (x + 46, BY + 8), (x, BY - 30))]
# ---- 5 sandals at her door, and a pen
[sandal(450 + 262 * i + f * 46, 3462 + 6 * (i % 2), .66, T(14) - .3 + .26 * i + (.1 if f > 0 else 0), f) for i in range(9) for f in (-1, 1)]
rm = np.zeros((48, 420), np.uint8); cv2.fillPoly(rm, [np.int32([(2, 26), (54, 8), (412, 8), (412, 40), (62, 40)])], 255, cv2.LINE_AA); reed = piece(rm, '#b98d4a', lambda p: ([p.row([(40, 14 + 6 * j), (410, 14 + 6 * j)], ('#e0b56c', '#b98d4a', '#94692f')[j % 3], 0, 1, 60, -16, 7) for j in range(5)], p.row([(3, 26), (50, 24)], INK, 0, 1, 20, -8, 12)), 'silk', .7)
def quill(t):
    for a, b, y, x0, x1 in ((T(16) - .1, T(16, .42), 2880, 1400, 2320), (T(16, .42), T(16, .72), 2990, 1400, 2320), (T(16, .72), T.L[16][1] + .6, 3130, 2140, 1570)):
        if a <= t < b: f = (t - a) / (b - a); an = -.80; c, d = np.cos(an), np.sin(an); w.put(reed, 0, 0, H3=np.array([[c, -d, x0 + (x1 - x0) * f], [d, c, y + 22 * np.sin(t * 24)], [0, 0, 1.]]) @ np.array([[1, 0, -4], [0, 1, -24], [0, 0, 1.]]), lift=3.4)
w.move(quill, T(16) - .1, T.L[16][1] + .6, False); w.words(T, 16, (1850, 2980), 100, INDI, t0=T(16) - .1, t1=T.L[16][1] + .5, col2=INDI3, wide=1120, k=.8)
# ---- 6 the string of beads is the first line of a book
t = B[5] - .4; PG = 4690
for f in (-1, 1): sat([(1400, PG + 20), (1400 + f * 300, PG - 24), (1400 + f * 1080, PG), (1400 + f * 1100, PG + 960), (1400 + f * 300, PG + 940), (1400, PG + 984)], '#fff6df', t, t + 1.5, 0, '#f3e2b8', 7.4, 92); [w.row([(1400 + f * 1096, PG + 966 + 9 * j), (1400 + f * 300, PG + 946 + 9 * j), (1400, PG + 990 + 9 * j)], ('#d9bd84', CREAM)[j % 2], t + 1.2, t + 1.7, 40, -12, 8) for j in range(4)]
w.row([(1400, PG + 24), (1400, PG + 1010)], '#c79f5c', t + 1.3, t + 1.7, 26, -8, 12); line = curve([(390, PG + 90), (900, PG + 214), (1400, PG + 250), (1900, PG + 214), (2410, PG + 90)]); w.trail(line[::20], GOLD, T(17) - .2, T(17, .7), 11); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(line, axis=0).T))]
def strung(t):
    for i in range(N):
        a = T(17, .75) + (T(19, .9) - T(17, .75)) * i / N; u = go((t - a) / .9)
        if u <= 0: continue
        q = ln[-1] * (1 - (i + 1) / (N + 1)) * u; j = min(len(line) - 2, int(np.searchsorted(ln, q))); d = line[min(j + 6, len(line) - 1)] - line[max(j - 6, 0)]; w.put(bd, *line[j], .96, np.arctan2(d[1], d[0]), 2)
w.move(strung, T(17, .75), 1e9, False); T.sewn.add(20); E, z = fit(T.L[20][2], 124, 860); A, za = fit(T.L[20][3], 124, 860, True); t0, t1 = T(20) - .1, T.L[20][1] + .5
for L_, z_, x, ar, c in ((E, z, 850, False, INDI), (A, za, 1950, True, INDI3)): [w.text(l, (x, PG + 560 + (j - (len(L_) - 1) / 2) * z_ * (1.4 if ar else 1.12)), z_, c, t0 + (t1 - t0) * j / len(L_), t0 + (t1 - t0) * (j + 1) / len(L_), ar=ar) for j, l in enumerate(L_)]
CAM = [(0, 1400, 1000, 1660, .09, .02), (.9, 1400, 1000, 1620, .09, .01), (2.4, 1400, 1100, 1840, .08, 0), (T(2), 1500, 1090, 1880, .08, 0), (T.L[2][1], 1560, 1110, 1760, .09, 0), (T(3, .6), 1440, 1460, 1840, .08, 0), (T.L[4][1], 1440, 1470, 1740, .08, 0), (T(5, .2), 1575, 1570, 1690, .08, 0), (T.L[6][1], 1605, 1573, 1650, .09, 0), (T(7, .3), 1230, 2870, 1860, .08, 0), (T(8), 1400, 2850, 1880, .08, 0), (T(8, .4), 1893, 2700, 1592, .09, 0), (T.L[9][1], 1893, 2700, 1590, .09, 0), (T(10, .3), 1228, 2880, 1890, .08, 0), (T.L[10][1] - .3, 1228, 2890, 1860, .08, 0), (T(11, .1), 560, 4070, 1240, .09, 0), (T.L[11][1], 600, 4070, 1200, .09, 0), (T(12, .3), 1060, 4070, 1200, .09, 0), (T.L[12][1], 1100, 4070, 1200, .09, 0), (T(13, .3), 1760, 4070, 1240, .09, 0), (T(13, .7), 2240, 4070, 1260, .09, 0), (T.L[13][1], 2260, 4070, 1240, .09, 0), (T(14, .25), 1210, 2870, 1880, .07, 0), (T.L[15][1], 1480, 2870, 1880, .07, 0), (T(16, .3), 1540, 2940, 1970, .07, 0), (T.L[16][1] + .3, 1545, 2940, 1950, .07, 0), (T(17, .2), 1400, 4895, 2420, .06, 0), (T.L[19][1], 1400, 4895, 2400, .06, 0), (T.end, 1400, 4900, 2390, .06, 0), (T.end + 2.1, 1400, 3165, 3500, 0, 0), (TOTAL, 1400, 3165, 3560, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, INK), t, TOTAL - 2.6, True)
