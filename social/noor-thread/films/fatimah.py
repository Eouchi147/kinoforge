"""The Thread: Fatimah. Clean white flannel and one sky blue thread. It runs in quick uneven stitches past every wall, pulls a black tangle away in one long tug, takes the laughter out of the cloth again stitch by stitch; and at the very end it does what no thread does: it stands up."""
from thread import *
T = Talk('thread-fatimah', [3, 6, 7, 6, 3], hold={0: .6, 1: 1.2, 2: .8, 3: .9, 4: 1.2}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]
w = work = Work(2800, 7000, '#eceff0', 'flannel', 'wood_table_001', (.62, .54, .50), '#9aa9b5', '#cfd6da', .20); SKY, SKY2, SKY3, WHEAT, WHEAT2, BLACK, MUD, MUD2, WOOD, WOOD2, INK, CREAM, GREY = '#3f9bd6', '#7cc0ea', '#2a6f9f', '#e0ae4c', '#b9842c', '#1d1a1c', '#cdb088', '#ab8b62', '#8a5f3c', '#5f3f28', '#24344a', '#fbf6e8', '#7d8a97'
rn = np.random.default_rng(31)
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
def sat(P, col, t0, t1, ang=0., blend=None, th=6.4, most=64, edge=True, on=None): m, o = poly(P); (on or w).fill(m, o, col, t0, t1, ang, th, most, blend=blend, edge=edge)
def box(x, y, a, h, *k, **q): sat([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], *k, **q)
def paving(x, y, a, h, t0, t1):  # the stones of a courtyard
    r_ = np.random.default_rng(12); yy = y; n = 0
    while yy < y + h - 40:
        k = r_.uniform(104, 136); xx = x - r_.uniform(0, 90)
        while xx < x + a:
            g = r_.uniform(150, 260); u = t0 + (t1 - t0) * .8 * r_.uniform(0, 1); c = ('#b9bcbd', '#a7abad', '#c7c8c6')[n % 3]; n += 1
            sat([(xx + 8, yy + 10), (xx + g - 12, yy + 6), (xx + g - 8, yy + k - 10), (xx + 12, yy + k - 6)], c, u, u + .5, .04, '#8f9496', 6.4, 60); xx += g
        yy += k
# ---- 1 a black tangle is thrown down, and the laughter comes in from the edges
w.words(T, 0, (1400, 232), 100, INK, t0=-2.2, t1=1.6, col2=BLACK, wide=1240, k=.8); paving(1010, 830, 760, 620, -3, .1)
r = np.random.default_rng(5); KN = [curve(np.c_[r.normal(0, 120, 9), r.normal(0, 92, 9)]) for _ in range(9)]; pull = T(6) - .05
def tangle(t):
    u = go((t + .05) / .42); f = max(0, t - pull) / .95; s_ = 1 + 1.6 * (1 - u); c = np.array([1400 + 40 * f + 1900 * f * f, 1120 - 1500 * (1 - u) * .5 - 240 * np.sin(min(1, f) * 1.9)]); a = 2.6 * f
    if f > 1: return
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); [w.strand(c + (P * s_ * [1 + .5 * f, 1 - .25 * f]) @ R.T, 15 - i % 4 * 2, (BLACK, '#33292a', '#141214')[i % 3], 2.5 + 9 * (1 - u) + 7 * min(1, f)) for i, P in enumerate(KN)]
    if f > 0: w.strand(curve([(1400, 1560), (1400 + 60 * f, 1400), c + [-60, 60], c]), 13, SKY, 4)
HA = [('ha ha ha', 720, 760, 100, 0), ('ههههه', 2090, 830, 130, 1), ('ha ha', 700, 1010, 128, 0), ('ha ha ha', 2090, 1090, 104, 0), ('هههه', 740, 1250, 150, 1), ('ha ha', 2120, 1330, 134, 0), ('ha ha ha', 720, 1480, 104, 0), ('ههه', 2070, 1560, 140, 1)]; pk = []
for i, (s_, x, y, z, ar) in enumerate(HA): a = w.now(); t = .5 + .62 * i; w.text(s_, (x, y), z, BLACK, t, t + .75, ar=bool(ar), w=5); pk.append((a, w.now()))
w.move(tangle, -9, pull + .95, False)
# ---- 2 past walls and corners, running
def house(x, y, a, h, t, c=MUD, c2=MUD2, door=True): box(x, y, a, h, c, t, t + .7, 0, c2, 7, 84); w.row([(x - 14, y - 8), (x + a + 14, y - 8)], WOOD2, t + .6, t + .8, 32, -11, 24); [w.fill(rect(34, 54), (x + a * k - 21, y + 54), '#3b2b20', t + .7, t + .8, 0, 6, 40) for k in ((.2, .8) if a > 330 else (.75,))]; (w.fill(archway(96, 170), (x + a * .5 - 52, y + h - 174), WOOD, t + .6, t + 1, 1.571, 6.2, 60, blend=WOOD2), w.knots([(x + a * .5 + 28, y + h - 90)], CREAM, t + 1, t + 1.1, 13)) if door else None
t = T(3) - .5; [house(x, y, a, h, t + .16 * i, *c) for i, (x, y, a, h, c) in enumerate(((1130, 2980, 520, 330, (MUD, MUD2)), (2030, 2860, 480, 330, ('#c2a27a', '#9c7c55')), (200, 2420, 470, 340, ('#c2a27a', '#9c7c55')), (1000, 2440, 620, 320, (MUD, MUD2)), (1960, 2260, 560, 330, (MUD, MUD2))))]
hx, hy = 430, 3340; house(hx - 190, hy - 360, 380, 360, T(3) - .6, '#dcc7a4', '#bfa277', False); w.fill(archway(130, 220), (hx - 69, hy - 224), '#3b2b20', T(3), T(3) + .4, 1.571, 6.2, 60); w.lamp(hx, hy - 80, 260, lambda t: .6 * go((t - T(3, .4)) / .8) * (1 - go((t - B[2]) / 1)), '#ffd38a')
dl = piece(archway(130, 220), SKY, lambda p: p.fill(archway(130, 220), (0, 0), SKY, 0, 1, 1.571, 6.2, 70, blend=SKY3), bevel=.7)
def door(t): u = go((t - T(4, .55)) / .35); k = 1 - .82 * u; w.put(dl, 0, 0, H3=np.array([[k, 0, hx - 65.], [-.22 * u * k, 1, hy - 220.], [0, 0, 1.]]) @ np.array([[1, 0, -4], [0, 1, -4], [0, 0, 1.]]), lift=1.2 + 6 * u)
w.move(door, T(3) + .4, 1e9, False); RUN = [(hx, hy - 20), (700, 3400), (960, 3390), (1030, 3200), (1010, 2900), (1300, 2850), (1760, 2880), (1830, 2700), (1770, 2380), (1300, 2330), (930, 2340), (700, 2280), (560, 2080), (600, 1830), (840, 1690), (1180, 1650), (1400, 1560)]
q = curve(RUN); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; r0, r1 = T(4, .62), pull; r = np.random.default_rng(9); P = lambda d: np.array([np.interp(d, ln, q[:, 0]), np.interp(d, ln, q[:, 1])]); d = 10.; st = []; go2 = lambda k: r0 + (r1 - r0) * k ** .86
while d < ln[-1] - 20: L = r.uniform(30, 58); a, b = P(d) + r.normal(0, 4, 2), P(d + L) + r.normal(0, 5, 2); st.append((d, a, b)); d += L + r.uniform(13, 24)
for i in range(0, len(st), 4): c = st[i:i + 4]; w.add([[*a, *b, 13, *(hexa(SKY) * r.uniform(.92, 1.08)), 1.9] for _, a, b in c], go2(c[0][0] / ln[-1]), go2(min(1, (c[-1][0] + 60) / ln[-1])))
def runner(t): k = np.clip((t - r0) / (r1 - r0), 0, 1) ** (1 / .86); d = k * ln[-1]; a, b = P(d), P(min(ln[-1], d + 90)); e = b - a; an = np.arctan2(e[1], e[0] + 1e-6); h = abs(np.sin(t * 19)); w.strand(curve([a, (a + b) / 2 + [0, -34 * h - 6], b]), 12, SKY, 2 + 3 * h); w.needle(b + 150 * np.array([np.cos(an), np.sin(an)]), an, 170, 13, 3 + 3 * h)
w.move(runner, r0, r1, False)
# she takes the laughter out of the cloth
t0, t1 = T(7, .55), T.L[8][1] + .5; [w.unpick(a, b, t0 + (t1 - t0) * k / 8, t0 + (t1 - t0) * (k + 1.3) / 8) for k, (a, b) in enumerate([pk[i] for i in (0, 2, 4, 6, 7, 5, 3, 1)])]; GOES = [(1400, 1560), (1010, 1300), (940, 900), (720, 760), (700, 1010), (740, 1250), (720, 1480), (1200, 1640), (1800, 1660), (2070, 1560), (2120, 1330), (2090, 1090), (2090, 830), (2560, 700)]; gq = curve(GOES)
def goes(t): f = go((t - T(7)) / (t1 + .2 - T(7))); n = int(f * (len(gq) - 1)); a = gq[n]; b = gq[min(n + 26, len(gq) - 1)] + 1e-3; an = np.arctan2(*(b - a)[::-1]); w.strand(gq[max(0, n - 330):n + 1], 12, SKY, 2.4) if n > 3 else None; w.needle(a + 170 * np.array([np.cos(an), np.sin(an)]), an, 170, 13, 3.4)
w.move(goes, T(7), t1 + .2, False); w.trail([(1400, 1560), (1420, 1640), (1520, 1680)], SKY, T(6, .5), T(7), 12, False)
# ---- 3 her door, and flowers that grow beside it
t = B[2] - .3
SX, SY = (560, 2240), 4340; [w.vine([(x, 4600), (x + 30 * f, 4440), (x - 26 * f, 4290), (x + 10 * f, 4130)], T(10) + k, T(12) + k, L=58, step=40, w=11, seed=5 + int(k * 9), bud=('#e9b04a', '#5aaede')[f > 0]) for x, f, k in ((330, -1, 0), (2330, 1, .3), (2520, -1, .6))]; box(1130, 3920, 540, 560, '#dcc7a4', t + .2, t + 1.1, 0, '#bfa277', 7, 90); w.row([(1110, 3908), (1690, 3908)], WOOD2, t + 1, t + 1.3, 34, -11, 26); box(1260, 4120, 280, 360, '#3b2b20', t + 1.0, t + 1.5, 1.571, '#2a1e17', 6.4, 70)
w.text('Fatimah', (1400, 4016), 118, SKY3, T(9, .25), T(9, .8)); w.text('فاطمة', (1400, 3790), 150, SKY3, T(9, .6), T(10) - .1, ar=True); w.text('رضي الله عنها', (1735, 3806), 60, SKY3, T(10), T(10, .4), ar=True); dl2 = piece(rect(280, 360), SKY, lambda p: ([box(70 * i, 0, 70, 360, (SKY, '#5aaede')[i % 2], 0, 1, 1.571, SKY3, 6.4, 74, False, p) for i in range(4)], p.knots([(246, 190)], WHEAT, 0, 1, 26)), bevel=.7)
def door2(t_, a=t + 1.5): u = go((t_ - T(11, .3)) / 1.0); k = 1 - .78 * u; w.put(dl2, 0, 0, H3=np.array([[k, 0, 1260.], [.16 * u * k, 1, 4120.], [0, 0, 1.]]) @ np.array([[1, 0, -4], [0, 1, -4], [0, 0, 1.]]), lift=1.2 + 7 * u) if t_ > a else None
w.move(door2, t + 1.5, 1e9, False); 
w.words(T, 12, (612, 3960), 118, WHEAT2, t0=T(12) - .1, t1=T.L[12][1] + .1, col2=WHEAT2, wide=900, k=.9)
c1 = [(1400, 4470), (1240, 4560), (960, 4540), (820, 4420), (740, 4330), (620, 4300), (460, 4320), (420, 4350), (560, 4372), (690, 4350), (640, 4318), (520, 4330)]; w.trail(c1, SKY, T(13), T(14, .8), 20, True)
w.trail([(1460, 4480), (1700, 4590), (2100, 4600), (2420, 4560), (2560, 4500)], SKY, T(14, .9), T(15, .3), 18, False);
# ---- 4 a quiet room; two whispers, two knots
t = B[3] - .4; sat([(1560, 5420), (2200, 5420), (2190, 5446), (1572, 5446)], WOOD, t, t + .6, 0, WOOD2, 6.4, 70); sat([(1690, 5210), (1770, 5210), (1764, 5250), (1820, 5320), (1796, 5414), (1664, 5414), (1640, 5320), (1696, 5250)], '#b9774a', t + .4, t + 1.0, 0, '#8d5432', 6, 60); sat([(1900, 5350), (2080, 5350), (2050, 5414), (1930, 5414)], SKY2, t + .8, t + 1.2, 0, SKY3, 6, 60)
w.row([(420, 4840), (1180, 4840)], WOOD2, t + .2, t + .7, 32, -11, 22); [box(450 + 64 * i, 4862 + 5 * (i % 2), 65, 640, (SKY3, SKY, '#3587bb')[i % 3], t + .5 + .07 * i, t + 1.2 + .07 * i, 1.571, ('#1f587f', SKY3, SKY3)[i % 3], 7, 84, edge=False) for i in range(6)]
KA, KB = (1140, 5190), (1236, 5190); w.knots([KA], '#5f7f9b', T(17), T(17) + .12, 58, jit=0); w.knots([(KA[0] + 20 * np.cos(a), KA[1] + 20 * np.sin(a)) for a in np.linspace(0, 6.283, 8)[:-1]], '#7f9db6', T(17) + .1, T(17) + .5, 20); w.knots([KB], WHEAT, T(18, .55), T(18, .6), 58, jit=0); w.knots([(KB[0] + 20 * np.cos(a), KB[1] + 20 * np.sin(a)) for a in np.linspace(0, 6.283, 8)[:-1]], '#f6cf7a', T(18, .6), T(18, .95), 20)
w.dim = lambda t: 1 - .22 * go((t - B[3]) / 1.2) * (1 - go((t - B[4] + .2) / 1.2));   w.trail([(1100, 4560), (1180, 4700), (1290, 4900), (1330, 5060), (1190, 5110), KA], SKY, T(16) - .2, T(17) - .05, 9); w.row([KA, ((KA[0] + KB[0]) / 2, KA[1] + 26), KB], SKY, T(18, .2), T(18, .55), 14, -5, 8)
# ---- 5 tonight
t = B[4] - .5; ax, ay = 660, 6060; sat([(ax - 200, ay - 330), (ax + 200, ay - 330), (ax + 220, ay), (ax - 220, ay)], WHEAT, t, t + .8, 1.571, WHEAT2, 7, 84); sat([(ax - 200, ay - 30), (ax + 200, ay - 30), (ax + 230, ay + 90), (ax - 230, ay + 90)], '#eac374', t + .6, t + 1.1, 0, WHEAT, 7, 70); [box(ax + f * 250 - 46, ay - 120, 92, 240, WHEAT2, t + .8, t + 1.3, 0, '#8f6420', 7, 60) for f in (-1, 1)]; [w.row([(ax + f * 230, ay + 126), (ax + f * 236, ay + 176)], WOOD2, t + 1.2, t + 1.3, 24, -8, 24) for f in (-1, 1)]; w.knots([(ax - 110 + 110 * i, ay - 240 + 84 * j) for j in range(2) for i in range(3)], '#8f6420', t + 1.1, t + 1.4, 22)
dx, dy = 2010, 5640; box(dx - 30, dy - 30, 440, 640, CREAM, t + .3, t + .9, 0, '#dfe5e8', 7, 70); box(dx, dy, 380, 610, '#fff0b8', t + .8, t + 1.4, 0, '#ffdf8a', 7, 90, edge=False); dl3 = piece(rect(380, 610), SKY3, lambda p: (box(0, 0, 380, 610, SKY3, 0, 1, 1.571, SKY, 6.8, 84, False, p), [p.row(Q, SKY2, 0, 1, 20, -5, 8) for x, y, a, h in ((50, 50, 280, 220), (50, 330, 280, 220)) for Q in ([(x, y), (x + a, y)], [(x + a, y), (x + a, y + h)], [(x + a, y + h), (x, y + h)], [(x, y + h), (x, y)])], p.knots([(340, 300)], WHEAT, 0, 1, 40)), bevel=.6)
def door3(t_, a=t + 1.4): u = go((t_ - T(23, .15)) / 1.6); k = 1 - .72 * u; w.put(dl3, 0, 0, H3=np.array([[-k, 0, dx + 380.], [-.17 * u * k, 1, dy + 0.], [0, 0, 1.]]) @ np.array([[1, 0, -4], [0, 1, -4], [0, 0, 1.]]), lift=1.2 + 8 * u) if t_ > a else None
w.move(door3, t + 1.4, 1e9, False); w.lamp(dx + 120, dy + 330, 620, lambda t_: .8 * go((t_ - T(23, .2)) / 1.4), '#ffd88a'); w.row([(260, 6262), (2520, 6262)], '#a9b6c1', t + .4, t + 1.2, 34, 14, 9)
up = T(24) - .1
def stands(t_):  # it lay on the armchair; now it stands
    u = go((t_ - up) / .8); a = .10 + 1.47 * u + .05 * np.sin((t_ - up) * 7) * np.exp(-max(0, t_ - up - .7) * 2.5) * (t_ > up + .7); L = 380 + 300 * u; k = np.linspace(0, 1, 40); b = np.array([ax - 180 + 560 * u, ay + 10 + 238 * u]); w.strand(np.stack([b[0] + L * k * np.cos(a) + 14 * np.sin(k * 7 + 1) * (1 - u), b[1] - L * k * np.sin(a) + 12 * np.sin(k * 11) * (1 - u)], 1), 26, SKY, 2.4 + 6 * u)
w.move(stands, t + 1.3, 1e9, False); w.words(T, 24, (1540, 5680), 176, SKY3, t0=T(24) - .1, t1=T.L[24][1] + .3, col2=SKY3, wide=700, k=1.0, w=6)
CAM = [(0, 1400, 900, 1640, .10, .02), (1.0, 1400, 900, 1840, .09, .01), (T(1, .3), 1400, 1010, 2000, .07, 0), (T.L[2][1], 1400, 1020, 1940, .07, 0), (T(3, .1), 900, 2850, 1700, .09, 0), (T(4, .4), 700, 2960, 1560, .10, 0), (r0, 760, 2950, 1600, .10, .01), *[(r0 + (r1 - r0) * k, 1400 + .45 * (P(ln[-1] * k ** 1.16)[0] - 1400), P(ln[-1] * k ** 1.16)[1] + dy, 1760, .10, 0) for k, dy in ((.25, 420), (.5, 440), (.75, 200))], (r1 - .05, 1400, 1100, 1900, .08, 0), (T(6, .4), 1400, 1010, 1980, .07, 0), (T.L[6][1], 1400, 1010, 1980, .07, 0), (T.L[8][1] + .4, 1400, 1010, 1960, .06, 0),
    (T(9, .08), 1400, 3980, 1800, .08, 0), (T(10, .6), 1400, 4010, 2360, .06, 0), (T(11, .5), 1300, 4060, 2000, .07, 0), (T(12), 1010, 4090, 1860, .08, 0), (T.L[14][1], 1010, 4090, 1830, .08, 0), (T(15, .4), 1890, 4110, 1780, .08, 0), (T.L[15][1], 1900, 4110, 1740, .08, 0), (T(16, .1), 1300, 5030, 2250, .07, 0), (T(16, .6), 1300, 5030, 2230, .07, 0), (T(17), 1210, 5080, 1100, .10, 0), (T(18, .6), 1190, 5100, 800, .10, 0), (T.L[19][1], 1190, 5100, 820, .10, 0), (T(20, .5), 1230, 5110, 960, .10, 0), (T.L[21][1], 1240, 5110, 900, .10, 0), (T(22, .05), 1400, 1080, 2060, .06, 0), (T(22, .84), 1400, 1090, 2040, .06, 0), (T(23, .12), 1375, 5580, 2430, .06, 0), (T(24) - .1, 1380, 5600, 2410, .06, 0), (T.end, 1335, 5640, 2290, .07, 0), (T.end + .6, 1335, 5640, 2270, .07, 0), (T.end + 2.5, 1400, 3500, 3860, 0, 0), (TOTAL, 1400, 3500, 3920, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, INK), t, TOTAL - 2.6, True)
