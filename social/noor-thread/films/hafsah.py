"""The Thread: Hafsah. Parchment coloured cloth with an open weave, nearly all in cross stitch, ink blue and copper. A chest with a copper lock; the threads of memory snap one by one; a mountain folds down into a stack of pages; and at the end one blue ribbon leads from a modern book the whole way back up the cloth, through her door, to the lock."""
from thread import *
T = Talk('thread-hafsah', [2, 6, 4, 5, 3, 3], hold={0: .9, 1: 1.0, 2: .6, 3: .5, 4: .9, 5: .9}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]
w = work = Work(2800, 6300, '#ecdcb0', 'aida', 'clay_plaster', (.40, .44, .54), '#7d7a68', '#cdb988', .20); INK, INK2, COP, COP2, WOOD, WOOD2, WOOD3, PAGE, CREAM, STONE, GREEN, DARK = '#1f3f77', '#2f62a6', '#b9673a', '#e09a62', '#7b4a2b', '#5e3620', '#94603a', '#f3e6c4', '#faf2dc', '#eeeae0', '#77803f', '#24170f'
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
def sat(P, col, t0, t1, ang=0., blend=None, th=6.4, most=64, edge=True, on=None): m, o = poly(P); (on or w).fill(m, o, col, t0, t1, ang, th, most, blend=blend, edge=edge)
def box(x, y, a, h, *k, **q): sat([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], *k, **q)
rn = np.random.default_rng(6); wood = lambda n, h: (lambda x, y: (WOOD, WOOD3, '#6b3f25')[(int(y // h) * 2 + int((x + 60 * np.sin(y * .7 + int(y // h))) // 210)) % 3] if y % h > 13 else '#40230f')
# ---- 1 the chest
w.words(T, 0, (1400, 214), 104, INK, t0=-2.4, t1=1.5, col2=COP, wide=1240, k=.8)
CX, LY = 1400, 1224; w.cross(rect(1240, 520), (776, 1136), WOOD, -3.4, .9, 13, 5.4, pick=wood(4, 130)); w.cross(rect(1320, 230), (736, 850), WOOD, -3.0, .4, 13, 5.4, pick=wood(2, 115)); w.row([(740, 1080), (2060, 1080)], '#40230f', -1, .3, 40, -14, 18)
for j in range(6): w.row([(800, 1092 + 7.5 * j), (2000, 1092 + 7.5 * j)], (PAGE, '#d9c08c', CREAM)[j % 3], -1.4 + .2 * j, -.6 + .2 * j, 46, 5, 6)
for x in (776, 1950): box(x, 1140, 70, 520, COP, -1.2, .6, 0, COP2, 6.4, 72); w.knots([(x + 35, y) for y in range(1190, 1640, 74)], COP2, .5, .9, 24)
for x in (900, 1830): box(x, 846, 70, 236, COP, -.8, .7, 0, COP2, 6.4, 72); w.knots([(x + 35, y) for y in (890, 964, 1040)], COP2, .7, 1.0, 24)
u_ = np.linspace(0, 6.283, 40); sat([(1300, 1010), (1500, 1010), (1500, 1300), (1400, 1372), (1300, 1300)], COP, -.4, .9, 0, COP2, 6.6, 74); w.row([(1316, 1026), (1484, 1026), (1484, 1292), (1400, 1350), (1316, 1292), (1316, 1026)], COP2, .8, 1.2, 22, -7, 8)
key = piece(disc(58), COP2, lambda p: (p.fill(disc(58), (0, 0), COP2, 0, 1, 0, 6, 60, blend=COP), p.row([(62, 40), (62, 92)], DARK, 0, 1, 20, -9, 15), p.knots([(62, 40)], DARK, 0, 1, 34)), 'silk', .8)
turn = lambda t: 1.571 * (go((t - T(8) - .1) / .01) * 0 + go((t - T(16, .55)) / .6) - go((t - T(18, .8)) / .6)); w.move(lambda t: w.put(key, CX, LY - 34, 1, turn(t), 1.2) if t > .5 else None, .5, 1e9, False)
for i in range(7): w.lamp(760 + 210 * i, 960, 300, lambda t, i=i: .95 * np.exp(-((t - .9 - .42 * i) / .42) ** 2), '#ffd08a')
# ---- 2 threads that snap; and what the pages were written on
def warp(t):
    for i in range(9):
        x = 1000 + 100 * i; ti = T(3, .15) + (T.L[3][1] - T(3, .15)) * ((i * 4) % 9) / 9; g = go((t - T(2) - .06 * i) / .8); y1 = 1664 + 700 * g; u = max(0, t - ti)
        if i == 1: continue
        if u == 0: q = 1.5 * np.sin(t * 34 + i) * go((t - ti + .8) / .7); w.strand(np.array([(x + q * np.sin(k * 3.14), 1664 + (y1 - 1664) * k) for k in np.linspace(0, 1, 12)]), 9, (INK2, COP, INK)[i % 3], 1.4); continue
        a = go(u / .35); f = 560 * (1 - a) + 60; w.strand(curve([(x, 1664), (x + 26 * a, 1664 + f * .5), (x - 18 * a, 1664 + f)]), 9, (INK2, COP, INK)[i % 3], 1.6); o = 2600 * u * u
        if o < 2200: w.strand(curve([(x + 10, 1990 + o), (x + 50 * a, 2100 + o), (x - 60 * a, 2230 + o * .96), (x + 20, 2360 + o * .92)]), 9, (INK2, COP, INK)[i % 3], 3)
w.move(warp, T(2), T(6), False)
P1, P2, P3 = (1010, 2600), (1870, 2550), (1300, 3030); t = T(5) - .5
st = [(P1[0] - 250, P1[1] + 160), (P1[0] - 60, P1[1] + 30), (P1[0] + 230, P1[1] - 170)]; w.soft = True; [w.row([(x + k * 6 - 3, y + k * 11) for x, y in st], ('#a8894a', '#c0a462', '#8f7238')[k % 3], t, t + .7, 40, -14, 13) for k in range(-1, 3)]; w.soft = False
q = curve(st)
for i, k in enumerate(np.linspace(.30, .97, 13)): p = q[int(k * (len(q) - 1))]; [w.leaf(p[0], p[1], a, 170 - 6 * abs(i - 5), (GREEN, '#8d944c', '#616a30')[i % 3], t + .3 + .03 * i, t + .6 + .03 * i, .11) for a in (-.62 - .95, -.62 + .95)]
t = T(5, .5); m = Shape(520, 300).poly([(30, 150), (90, 40), (270, 10), (450, 50), (500, 160), (420, 262), (220, 286), (70, 240)]).m; w.fill(m, (P2[0] - 260, P2[1] - 150), STONE, t, t + .8, .35, 7, 70, blend='#c9c6bd'); w.row([(P2[0] - 180, P2[1] + 60), (P2[0] - 40, P2[1] + 96), (P2[0] + 130, P2[1] + 70)], '#b3afa4', t + .7, t + .9, 18, 8, 5); w.row([(P2[0] - 90, P2[1] - 80), (P2[0] + 40, P2[1] - 60)], '#b3afa4', t + .7, t + .9, 18, 8, 5)
t = T(5, .85); m = Shape(520, 320).poly([(20, 60), (120, 16), (260, 40), (420, 10), (506, 70), (478, 180), (510, 290), (330, 304), (180, 280), (50, 310), (36, 190)]).m; w.fill(m, (P3[0] - 260, P3[1] - 160), COP, t, t + .8, 1.2, 6.6, 60, blend='#8d4a28'); w.hem(m, (P3[0] - 260, P3[1] - 160), '#6b3418', t + .7, t + 1.1, 20, 24, 6)
K = (1660, 2870); w.trail([(900, 1664), (830, 1740), (610, 1840), (520, 2070), (600, 2370), (820, 2540), (1010, 2600), (1140, 2640), (1500, 2510), (1800, 2480), (1880, 2560), (1840, 2720), (1660, 2870), (1420, 2960), (1300, 3030)], INK2, T(4), T(6, .3), 14)
for f in (-1, 1): w.row([K, (K[0] + 60 * f, K[1] - 74), (K[0] + 128 * f, K[1] - 46), (K[0] + 96 * f, K[1] + 14), K], INK2, T(6, .3), T(6, .8), 22, -8, 15); w.row([K, (K[0] + 34 * f, K[1] + 70), (K[0] + 74 * f, K[1] + 120)], INK2, T(6, .6), T(7) - .2, 22, -8, 15)
w.knots([K], INK, T(6, .8), T(6, .85), 40)
# ---- 3 the mountain folds down into a stack of pages; the stack goes from house to house
def alp(p): sat([(6, 640), (300, 210), (430, 300), (560, 640)], '#8d7a63', 0, 1, 1.1, '#6d5b48', 7, 74, False, p); sat([(420, 640), (560, 330), (640, 12), (860, 300), (900, 640)], '#a18c70', 0, 1, 1.35, '#7b6850', 7, 74, False, p); sat([(640, 12), (820, 290), (1080, 420), (1240, 640), (880, 640)], '#5d6a80', 0, 1, 1.9, '#46526a', 7, 74, False, p); sat([(420, 300), (640, 12), (560, 330), (470, 640), (400, 640)], '#5d6a80', 0, 1, 1.7, '#46526a', 7, 74, False, p); sat([(560, 190), (640, 12), (716, 134), (672, 160), (640, 120), (604, 196)], CREAM, 0, 1, 1.4, '#cfd3d6', 6.4, 50, False, p); p.row([(8, 642), (1240, 642)], WOOD2, 0, 1, 34, -10, 12)
mt = piece(Shape(1250, 650).poly([(0, 646), (300, 206), (420, 296), (640, 8), (824, 286), (1084, 416), (1246, 646)], False).m, '#7b6850', alp, 'linen', .8); MX, MY = 1400, 3860
def pages(p): sat([(60, 6), (344, 6), (290, 128), (6, 128)], PAGE, 0, 1, 0, CREAM, 6, 60, False, p); [p.row([(6, 134 + 9 * j), (290, 134 + 9 * j)], (CREAM, '#c9ac74')[j % 2], 0, 1, 60, -14, 8.4) for j in range(8)]; [p.row([(292, 132 + 9 * j), (346, 10 + 9 * j)], ('#e2cf9f', '#ab8d58')[j % 2], 0, 1, 40, -12, 8.4) for j in range(8)]; p.fill(*poly([(186, 6), (222, 6), (168, 128), (132, 128)]), INK2, 0, 1, 0, 6, 40, edge=False); p.fill(*poly([(132, 128), (168, 128), (168, 206), (132, 206)]), INK, 0, 1, 0, 6, 40, edge=False); p.row([(150, 66), (120, 30), (160, 20), (178, 62), (226, 44), (232, 84), (178, 66)], '#4d86cc', 0, 1, 16, -6, 10)
sk = piece(Shape(350, 210).poly([(60, 2), (348, 2), (348, 84), (292, 208), (2, 208), (2, 128)], False).m, PAGE, pages, 'linen', .6); f0, f1 = T(7, .62), T(7, .62) + 1.5
def fold(t):
    up, d = go((t - T(7) + .3) / 1.0), go((t - f0) / (f1 - f0)); s_ = (1 - .84 * d) * (.02 + .98 * up); k = 1 - .74 * d
    if d < .93: w.put(mt, 0, 0, H3=np.array([[k, .10 * np.sin(np.pi * d), MX], [0, 1, MY], [0, 0, 1.]]) @ np.diag([1, s_, 1.]) @ np.array([[1, 0, -627], [0, 1, -650], [0, 0, 1.]]), lift=1.5 + 7 * np.sin(np.pi * d), light=1 - .25 * np.sin(np.pi * d))
def road(P, a, b): q = curve(P); return lambda t: q[int(go((t - a) / (b - a)) * (len(q) - 1))]
H1, H2 = (560, 3560), (2240, 3560); U = [(MX, MY - 60)] * 2; HOP = [(f1 - .15, f1, U), (T(8, .05), T(8, .34), [U[0], (1000, 3600), H1]), (T(8, .50), T(8, .82), [H1, (1400, 3440), H2]), (T(8, .88), T(9, .5), [H2, (2460, 2900), (2440, 2200), (1900, 1760), (1400, 1500), (1400, 1330)])]
def carry(t):
    for a, b, P in HOP[::-1]:
        if t >= a: x, y = road(P, a, b)(t); f = go((t - a) / (b - a)); k = .86 + .10 * np.sin(np.pi * f); fade = go((t - T(9, .5)) / .4); w.put(sk, x, y, k * (1 - .62 * fade), 0, 1.4 + 11 * np.sin(np.pi * f)) if fade < 1 else None; return
w.move(fold, T(7) - .3, f1, False); w.move(carry, f1 - .15, T(10), False)
for i, (x, y) in enumerate((H1, H2)):
    t = f1 - .5 + i * .5; w.cross(rect(560, 470), (x - 284, y - 330), '#c08a55', t, t + .8, 14, 5.6, pick=lambda a, b, i=i: ('#cda06c', '#b98350')[(int(a // 28) + int(b // 28)) % 2] if b > 42 else (INK, COP)[(int(a // 28) + i) % 2]); box(x - 306, y - 364, 604, 34, WOOD2, t + .6, t + .9); sat([(x - 180, y + 140), *[(x + 180 * -np.cos(v), y - 60 - 190 * np.sin(v)) for v in np.linspace(0, np.pi, 24)], (x + 180, y + 140)], '#33231a', t + .7, t + 1.2, 1.571, '#20140d'); w.row([(x - 196, y + 140), *[(x - 196 * np.cos(v), y - 60 - 206 * np.sin(v)) for v in np.linspace(0, np.pi, 24)], (x + 196, y + 140)], CREAM, t + 1.0, t + 1.4, 22, -7, 9)
# her house: an arch in blue and copper round the chest that was waiting
def arch(a, h): return archway(a, h)
g = np.zeros((1260, 1960), np.uint8); o = archway(1880, 1180); g[20:20 + o.shape[0], 20:20 + o.shape[1]] = o; q_ = archway(1500, 1010); g[190:190 + q_.shape[0], 210:210 + q_.shape[1]] = np.minimum(g[190:190 + q_.shape[0], 210:210 + q_.shape[1]], 255 - q_)
g[360:1200, 288:1624] = 0
def tile(x, y): a, b = int(x // 15), int(y // 15); d = (abs(a % 12 - 6) + abs(b % 12 - 6)); return CREAM if d in (3, 9) else COP if d < 2 else INK if d < 6 else INK2
w.cross(g, (440, 486), INK, T(9) - .3, T(9, .9), 15, 6, pick=tile); w.row([(462, 1690), (2342, 1690)], WOOD2, T(9, .4), T(9, .9), 40, -14, 22)
w.text('Hafsah', (1400, 794), 92, INK, T(9, .75), T(10)); w.text('حفصة', (1690, 1494), 128, CREAM, T(10), T(10, .5), ar=True); w.text('رضي الله عنها', (1110, 1500), 70, CREAM, T(10, .3), T(10, .8), ar=True)
def quill(t, tip, a, k=1.):  # a cut reed, held by nobody: it only writes
    w.put(reed, 0, 0, H3=np.array([[np.cos(a) * k, -np.sin(a) * k, tip[0]], [np.sin(a) * k, np.cos(a) * k, tip[1]], [0, 0, 1.]]) @ np.array([[1, 0, -4], [0, 1, -24], [0, 0, 1.]]), lift=3.2)
rm = np.zeros((48, 420), np.uint8); cv2.fillPoly(rm, [np.int32([(2, 26), (54, 8), (412, 8), (412, 40), (62, 40)])], 255, cv2.LINE_AA); reed = piece(rm, '#b98d4a', lambda p: ([p.row([(40, 14 + 6 * j), (410, 14 + 6 * j)], ('#d3a962', '#b98d4a', '#94692f')[j % 3], 0, 1, 60, -16, 7) for j in range(5)], p.row([(3, 26), (50, 24)], INK, 0, 1, 20, -8, 12), [p.row([(x, 8), (x, 40)], '#7a5424', 0, 1, 20, -6, 6) for x in (180, 320)]), 'silk', .7)
la, lb = T(11) - .1, T(11, .85); w.text('ا ب ت ث ج', (1400, 1806), 130, INK, la, lb, ar=True, w=5); w.move(lambda t: quill(t, (1610 - 420 * np.clip((t - la) / (lb - la), 0, 1) + 10, 1806 + 34 * np.sin(t * 13) * (t < lb)), -.75, .8), la - .2, lb + .7, False)
# ---- 4 far away: one thread pulled two ways, and a letter
ty = 4210; t = T(12) - .3
def tent(x, y, k, c, c2, t): sat([(x - 150 * k, y), (x, y - 190 * k), (x + 150 * k, y)], c, t, t + .5, 1.571, c2, 6.6, 70); sat([(x - 34 * k, y), (x, y - 120 * k), (x + 34 * k, y)], DARK, t + .45, t + .6, 1.571, None, 6, 50); w.row([(x, y - 188 * k), (x, y - 226 * k)], WOOD2, t + .5, t + .6, 20, -7, 8)
for i, (x, y, k) in enumerate(((250, ty - 120, .9), (470, ty - 70, 1.0), (240, ty + 130, 1.05), (500, ty + 160, .9))): [tent(1400 + f * (1400 - x), y, k, (INK2, COP)[f > 0], (INK, '#8d4a28')[f > 0], t + .1 * i + .2 * (f > 0)) for f in (-1, 1)]
sn = T(14) - .1
def taut(t):
    g = go((t - T(12, .3)) / .9); p = (go((t - T(13) + .4) / 1.6)) * (1 - go((t - T(15)) / .8)); y = lambda k: ty + (1 - p) * 90 * np.sin(np.pi * k) + p * 5 * np.sin(t * 58) * np.sin(np.pi * k); X = 620 + 1560 * np.linspace(0, 1, 60); K_ = np.linspace(0, 1, 60); n = int(max(2, 60 * g)); w.strand(np.stack([X, [y(k) for k in K_]], 1)[:n], 14 - 4 * p, INK2, 2)
    if p > .3 and g >= 1: r = np.random.default_rng(3); [w.strand(curve([(1400 + e, y(.5)), (1400 + e + a * p * .5, y(.5) - b * p * .6), (1400 + e + a * p, y(.5) - b * p)]), 3.6, INK2, 1.6) for e, a, b in zip(r.uniform(-40, 40, 9), r.uniform(-60, 60, 9), r.uniform(-54, 54, 9))]
w.move(taut, T(12, .3), 1e9, False); w.words(T, 13, (1400, 3960), 104, INK, col2=COP, wide=1200, k=.8)
le = piece(rect(300, 200), PAGE, lambda p: (p.fill(rect(300, 200), (0, 0), PAGE, 0, 1, 0, 6, 60, blend=CREAM), p.row([(20, 20), (286, 20), (286, 188), (20, 188), (20, 20)], INK2, 0, 1, 18, 4, 8), p.row([(20, 20), (153, 116), (286, 20)], '#b99a5e', 0, 1, 18, -6, 6), p.knots([(153, 118)], COP, 0, 1, 40)), 'linen', .7)
LT = [(700, 4200), (1400, 4200), (1900, 4190), (2200, 3950), (2460, 3400), (2440, 2400), (2100, 1880), (1600, 1760), (1400, 1560)]; l0, l1 = T(14) - .1, T(15, .4); lr = road(LT, l0, l1); w.move(lambda t: (lambda p, f: w.put(le, *p, 1 - .3 * go((t - l1) / .5), .10 * np.sin(f * 14), 1.5 + 9 * np.sin(np.pi * f)))(lr(t), go((t - l0) / (l1 - l0))), l0, l1 + .5, False)
# ---- 5 out, copied, and home again
OUTP = [(1400, 1500), (1900, 1790), (2440, 2200), (2500, 3000), (2200, 3700), (1400, 4500)]; o0, o1, h0, h1 = T(16, .8), T(17, .25), T.L[17][1] - .15, T(18, .5)
def trip(t):
    for a, b, P in ((h0, h1, OUTP[::-1]), (o0, o1, OUTP)):
        if t >= a: x, y = road(P, a, b)(t); f = go((t - a) / (b - a)); fade = go((t - h1 + .1) / .4); w.put(sk, x, y, (.9 + .12 * np.sin(np.pi * f)) * (1 - .6 * fade), .08 * np.sin(6 * f), 1.6 + 12 * np.sin(np.pi * f)); return
w.move(trip, o0, h1 + .3, False); FAT = ('بسم الله الرحمن الرحيم', 'الحمد لله رب العالمين', 'الرحمن الرحيم', 'مالك يوم الدين', 'إياك نعبد وإياك نستعين', 'اهدنا الصراط المستقيم'); sh = T(17) - .2; s1 = T.L[17][1] + .1; PEN = [(400, 0), (1000, .07), (1800, .03), (2400, .1)]
for x, d in PEN:
    box(x - 236, 4700, 472, 600, PAGE, sh - .9 + d, sh + d, 0, CREAM, 6.8, 74); [w.row(q, COP, sh, sh + .5, 20, 3, 6) for q in ([(x - 216, 4720), (x + 216, 4720)], [(x + 216, 4720), (x + 216, 5280)], [(x + 216, 5280), (x - 216, 5280)], [(x - 216, 5280), (x - 216, 4720)])]
    for j, l in enumerate(FAT): a = sh + d + (s1 - sh - d) * j / 6; w.text(l, (x, 4780 + 88 * j), 45, INK, a, a + (s1 - sh - d) / 6, ar=True, w=3.0)
def pens(t):
    for x, d in PEN: u = np.clip((t - sh - d) / (s1 - sh - d), 0, .9999) * 6; j = int(u); f = u - j; quill(t, (x + 170 - 340 * f, 4790 + 88 * j + 9 * np.sin(t * 31 + d * 60)), -.95, .82)
w.move(pens, sh - .3, s1 + .5, False); c0 = T(19) - .2; c1 = T.L[19][1] + .2
for P, c in (([(170, 5180), (60, 5400), (110, 5900), (40, 6290)], INK2), ([(2630, 5180), (2740, 5400), (2690, 5900), (2760, 6290)], COP), ([(170, 4760), (60, 4500), (90, 3400), (60, 2600), (110, 1300), (60, 500), (20, 10)], COP), ([(2630, 4760), (2740, 4500), (2700, 3400), (2740, 2200), (2690, 1300), (2740, 500), (2780, 10)], INK2)): w.trail(P, c, c0, c1, 13)
# ---- 6 an ordinary closed copy under a reading lamp, and its ribbon
t = B[5] - .7; box(880, 5760, 1040, 44, WOOD, t, t + .7, 0, WOOD3); box(1180, 5668, 460, 92, '#24563f', t + .5, t + 1.1, 1.571, '#173c2b', 6.4, 60); [w.row([(1196, 5688 + 9 * j), (1636, 5688 + 9 * j)], (CREAM, '#d8c596')[j % 2], t + .9, t + 1.2, 50, -12, 8) for j in range(6)]; w.row([(1180, 5670), (1644, 5670)], COP2, t + 1.1, t + 1.3, 26, -9, 10); w.row([(1180, 5752), (1644, 5752)], COP2, t + 1.1, t + 1.3, 26, -9, 10); w.row([(1183, 5668), (1183, 5756)], '#24563f', t + 1.1, t + 1.2, 26, -9, 18)
w.row([(1830, 5750), (1830, 5560), (1760, 5440)], '#3c4350', t + .4, t + .9, 26, -9, 15); box(1770, 5736, 124, 24, '#3c4350', t + .4, t + .6); sat([(1744, 5396), (1800, 5452), (1700, 5560), (1610, 5470)], '#3c4350', t + .8, t + 1.1, .785, '#59637a'); w.lamp(1470, 5660, 430, lambda t_, t=t: 1.1 * go((t_ - t - 1.0) / .35), '#ffcf86')
rb = piece(rect(1200, 40), INK2, lambda p: (p.fill(rect(1200, 40), (0, 0), INK2, 0, 1, 1.571, 6, 46, blend='#3b76bd', edge=False), p.row([(0, 8), (1206, 8)], '#8fb6e6', 0, 1, 20, 3, 4), p.row([(0, 40), (1206, 40)], INK, 0, 1, 20, 3, 4)), 'silk', .6)
RB = curve([(1400, 5700), (1396, 5560), (1420, 5300), (1396, 4900), (1400, 4600), (1200, 4400), (700, 4330), (640, 4040), (760, 3820), (1200, 3560), (1700, 3300), (2060, 2960), (2240, 2560), (2230, 2160), (2110, 1870), (1880, 1714), (1640, 1640), (1470, 1530), (1404, 1350)]); r0, r1 = T(20, .75), T(22, .25)
def ribbon(t): n = int(go((t - r0) / (r1 - r0)) * (len(RB) - 1)); w.band(RB[:max(6, n)], rb, 1.8) if n > 5 else None
w.move(ribbon, r0, 1e9, False); w.words(T, 22, (1440, 2010), 100, INK, col2=COP, wide=1200, k=.8); w.lamp(1400, 1180, 640, lambda t: .9 * go((t - T(22)) / 1.0), '#ffcf86')
rbp = lambda t: RB[int(go((t - r0) / (r1 - r0)) * (len(RB) - 1))]; tr = np.linspace(r0 + .15, r1, 7)
CAM = [(0, 1400, 1010, 1560, .10, .02), (1.6, 1400, 1090, 1650, .10, .01), (T.L[1][1], 1400, 1130, 1640, .09, 0), (T(2, .8), 1400, 1895, 1620, .10, -.01), (T.L[3][1], 1400, 1935, 1600, .09, 0), (T(4, .5), 1300, 2080, 1640, .10, 0), (T(5), 1340, 2560, 1700, .10, .01), (T(6), 1420, 2600, 1580, .09, 0), (T(7) + .2, 1400, 3460, 1740, .10, 0), (f1 - .4, 1400, 3480, 1640, .09, 0), (T(8, .1), 1400, 3360, 2500, .07, 0), (T(8, .84), 1400, 3340, 2540, .07, 0), (T(9, .15), 1400, 1080, 2000, .07, 0), (T.L[10][1], 1400, 1080, 1960, .07, 0), (T(11, .2), 1400, 1320, 1620, .08, 0), (T.L[11][1], 1400, 1320, 1580, .08, 0),
    (T(12, .1), 1400, 3960, 2700, .07, 0), (T(13), 1400, 4020, 2200, .07, 0), (T.L[13][1], 1400, 4040, 1900, .08, 0), (T(14, .3), 1480, 3800, 2000, .08, 0), (T(14, .9), 1480, 3790, 2000, .08, 0), (T(15, .3), 1400, 1272, 1730, .08, 0), (T(16), 1400, 1310, 1560, .08, 0), (T(16, .75), 1400, 1290, 1480, .09, 0), (T(17, .1), 1400, 4420, 2640, .06, 0), (T(18) - .4, 1400, 4440, 2600, .05, 0), (T(18) + .06, 1400, 1290, 1640, .08, 0), (T.L[18][1] - .3, 1400, 1290, 1560, .08, 0), (T(19, .2), 1400, 4350, 2780, .05, 0), (T.L[19][1], 1400, 4350, 2820, .04, 0), (T(20), 1400, 5400, 1340, .08, 0), (r0, 1400, 5390, 1300, .08, 0), *[(t, .55 * rbp(t)[0] + .45 * 1400, min(5390, rbp(t)[1] + 40) if i < 6 else 1560, 1500, .08, 0) for i, t in enumerate(tr) if i > 0], (T.end, 1400, 1430, 1660, .07, 0), (T.end + 2.1, 1400, 3150, 3480, 0, 0), (TOTAL, 1400, 3150, 3540, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#1b2c4f'), t, TOTAL - 2.6, True)
