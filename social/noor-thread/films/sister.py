"""The Thread: the sister on the river bank. Burnt clay linen and one wide river, sewn from the top of the cloth to the white steps of a palace. A small tarred box goes down the middle of it; one thin yellow thread goes with it along the bank, in and out of the reeds, always level, and nobody looks up. The label for her name stays empty."""
from thread import *
from scipy.interpolate import PchipInterpolator as PCHIP
VF, VT = .26, 17.0; GO = 4.3  # the part of 28:13 that is heard: up to "is true", where the reciter breathes; and the seconds the thread needs to run home before it
T = Talk('thread-sister', [2, 4, 3, 4, 4, 1, 3], hold={0: .3, 1: .3, 2: .3, 3: .7, 4: .9, 5: GO - 1.6 + VT - VF + 1.4, 6: .5}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]; V0 = T(17) + GO; V1 = V0 + VT - VF
w = work = Work(3000, 6980, '#98563b', 'linen', 'reed_roof_03', (.42, .38, .34), '#d6a184', '#7b4430', .16)
YEL, YEL2, REED, REED2, REED3, CLAY, CLAY2, CLAY3, TAR, TAR2, ROPE, WHITE, WHITE2, WHITE3, BLUE, RED, DARK, CREAM, INK = '#ffc72e', '#e09c14', '#6f9a3f', '#4d7a35', '#a3bf57', '#d9a071', '#b87a4e', '#8a5535', '#4b352a', '#21160f', '#d8b27a', '#f6f1e4', '#d9d2c2', '#b3ab9b', '#2f6fa8', '#b5402c', '#2c1812', '#fbf0dc', '#33241c'; rn = np.random.default_rng(28)
def bx(p, x, y, a, h, col, blend=None, ang=0., th=7., most=70, edge=True, t=(0, 1)): p.fill(rect(a, h), (x - 4, y - 4), col, *t, ang, th, most, edge=edge, blend=blend)
def poly(p, P, col, blend=None, ang=0., th=6.4, edge=True, t=(0, 1)): P = np.array(P, float); o = P.min(0); p.fill(Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4, col, *t, ang, th, 60, edge=edge, blend=blend)
# ---- the river
cx = PCHIP([-400, 300, 900, 1500, 2000, 2400, 2800, 3200, 3600, 3900, 4250, 4600, 4950, 5300], [2060, 2000, 1960, 1890, 1880, 1740, 1500, 1290, 1190, 1240, 1450, 1590, 1600, 1600]); hw = lambda y: 408 + 16 * np.sin(np.asarray(y) / 330.); END = 4950
WA = np.array([hexa(c) for c in ('#8b7a58', '#6f7d6c', '#4f7a80', '#3f6a78', '#467583', '#5b8488', '#7a8268', '#927d58')]); st = []
for o in np.linspace(-1, 1, 88):
    y = -30 + rn.uniform(0, 60); q = np.interp(o, np.linspace(-1, 1, 8), np.arange(8)); c0 = WA[int(q)] * (1 - q % 1) + WA[min(7, int(q) + 1)] * (q % 1)
    while y < END + 20: L = rn.uniform(50, 78); st.append([cx(y) + o * hw(y), y, cx(y + L) + o * hw(y + L), y + L + 5, 11.5, *(c0 * rn.uniform(.86, 1.10) + (20 * (rn.uniform() < .05))), 1.]); y += L
w.add(np.array(st)[np.argsort(np.array(st)[:, 1])], -9, -8); Y_ = np.arange(-30, END, 24.)
for s_ in (-1, 1): [w.row(np.stack([cx(Y_) + s_ * (hw(Y_) + d), Y_], 1), c, -8, -7.5, 34, -8, z) for d, c, z in ((6, '#6d402c', 16), (22, '#c98f63', 13), (36, '#7b4a32', 8))]
glint = [(rn.uniform(0, 1), rn.uniform(-.86, .86), rn.uniform(60, 130), rn.uniform(70, 120), rn.uniform(0, 9)) for _ in range(72)]
def water(t):  # light goes down the river with it
    c = LOOK(t)
    for a, o, v, L, f in glint:
        y = (a * 5100 + v * (t + 20)) % 5020 - 60
        if abs(y - c[1]) > c[2] * .95 or y + L > END: continue
        q = np.linspace(y, y + L, 7); w.strand(np.stack([cx(q) + o * hw(q) + 3 * np.sin(q / 30 + f), q], 1), 5.5 * abs(np.sin(t * .9 + f)) + 1.6, '#a9c9c4', .5, False)
w.move(water, -9, 1e9, False)
# ---- both banks: papyrus, fields, and people who are busy
def papyrus(x, y, h, lean, k=1.):
    P = curve([(x, y), (x + lean * .3, y - h * .5), (x + lean, y - h)]); w.row(P, (REED, REED2)[int(rn.integers(2))], 0, 1, 24, -7, 8 * k); tip = P[-1]; a0 = np.arctan2(*(P[-1] - P[-8])[::-1]); st = []
    for a in np.linspace(-1.25, 1.25, 13): L = 78 * k * rn.uniform(.8, 1.1) * (1 - .12 * abs(a)); e = np.array([np.cos(a0 + a), np.sin(a0 + a)]); st.append([*tip, *(tip + e * L + [0, 10 * abs(a)]), 4.6, *(hexa((REED3, '#8fae4c', '#c3cf72')[int(rn.integers(3))]) * rn.uniform(.92, 1.06)), 1.6])
    w.add(st, 0, 1); w.knots([tip + [0, 2]], '#8a6a34', 0, 1, 15 * k)
def clump(y, n, t, side=-1, k=1.):
    a = w.now(); x0 = cx(y) + side * (hw(y) + 58)
    for i, u in enumerate(sorted(np.linspace(-1, 1, n) + rn.uniform(-.1, .1, n), key=abs, reverse=True)): papyrus(x0 + 78 * u * k, y + rn.uniform(-8, 10), rn.uniform(230, 330) * k * (1 - .2 * abs(u)), 46 * u * k + rn.uniform(-12, 12), k)
    for i in range(14): x = x0 + rn.uniform(-104, 104) * k; w.row([(x, y + 12), (x + rn.uniform(-22, 22), y - rn.uniform(60, 130) * k)], (REED, REED2, REED3)[i % 3], 0, 1, 40, -9, 8 * k)
    w.items[a:] = [(t, t + .01, i[2], False) for i in w.items[a:]]; return w.items[a:]
REEDS = [(y, clump(y, n, -6, -1, .72 if y < 2000 else 1.)) for y, n in ((1935, 5), (2790, 6), (2970, 5), (3170, 5), (3440, 7), (3740, 6), (4040, 7), (4330, 6), (4580, 5))]; [clump(y, n, -6, 1, .8) for y, n in ((820, 5), (1330, 6), (2330, 5), (3420, 6), (4240, 6))]
def field(x, y, a, h):
    w.row([(x, y), (x + a, y + 6), (x + a - 4, y + h), (x + 6, y + h - 4), (x, y)], '#7b4430', -7, -6.9, 26, 10, 8)
    for j, v in enumerate(np.arange(y + 40, y + h - 10, 46)): w.add([[u, v, u + s_ * 13, v - 22, 6.4, *(hexa((REED, REED2, REED3)[int(rn.integers(3))]) * .92), 1.2] for u in np.arange(x + 34 + 14 * (j % 2), x + a - 20, 34) for s_ in (-1, 1)], -7, -6.8)
for q in ((2520, 420, 380, 400), (2510, 960, 390, 360), (2450, 1500, 450, 300), (2260, 2900, 600, 340), (2080, 3400, 780, 330), (110, 3180, 420, 320), (100, 3600, 470, 330)): field(*q)
for x in (2205, 2540): w.row([(x, 2660), (x + 3, 2430)], '#6b4a30', -6, -5.9, 30, -9, 16)
w.row([(2205, 2442), (2370, 2470), (2540, 2442)], ROPE, -5.9, -5.8, 16, -6, 6); [poly(w, [(x, 2456), (x + 116, 2462), (x + 112 + d, 2600), (x + 58, 2590), (x - 4 + d, 2604)], c, c2, 1.571, 7, True, (-5.7, -5.5)) for x, c, c2, d in ((2242, '#f1e6d0', '#d5c3a4', 5), (2388, '#d58a4f', '#b06a38', -4))]
def egret(x, y, k, f):
    q = lambda P: [(x + f * u * k, y + v * k) for u, v in P]; w.row(q([(-8, 0), (-6, 66)]), DARK, -6, -5.9, 22, -7, 6); w.row(q([(12, 0), (18, 34), (10, 66)]), DARK, -6, -5.9, 22, -7, 6); poly(w, q([(-78, 6), (-30, -34), (24, -38), (44, -14), (20, 10), (-30, 14)]), WHITE, WHITE2, .3 * f, 6, True, (-5.9, -5.8)); w.row(q([(34, -22), (52, -50), (34, -76), (44, -102)]), WHITE, -5.8, -5.7, 16, -9, 14); w.knots([q([(47, -106)])[0]], WHITE, -5.7, -5.69, 24); w.row(q([(54, -106), (86, -98)]), '#e8932a', -5.69, -5.6, 34, 0, 7)
egret(1960, 3130, 1.05, -1); egret(2120, 3180, .9, 1); egret(330, 2960, 1., 1)
for x, y, k in ((2440, 2100, 1.), (2550, 2124, .8)): poly(w, [(x - 26 * k, y - 96 * k), (x + 26 * k, y - 96 * k), (x + 56 * k, y - 40 * k), (x + 30 * k, y + 20 * k), (x - 30 * k, y + 20 * k), (x - 56 * k, y - 40 * k)], '#c9764a', '#8e4a2c', .2, 6.4, True, (-6, -5.8)); w.row([(x - 30 * k, y - 98 * k), (x + 30 * k, y - 98 * k)], '#e0a070', -5.8, -5.7, 20, -8, 12)
# ---- the poor house among its neighbours, its door open, and spears at the end of the lane
hx, hy = 960, 1500
def mud(p):
    bx(p, 0, 40, 580, 400, CLAY, CLAY2, 0, 7.2, 60)
    for j, y in enumerate(range(74, 430, 40)): p.row([(8, y), (572, y + 2)], '#a8683f', 0, 1, 50, 6, 4); [p.row([(x, y - 36), (x + 1, y - 4)], '#a8683f', 0, 1, 34, 0, 4) for x in range(40 + 36 * (j % 2), 570, 72)]
    p.row([(-2, 38), (582, 38)], CLAY3, 0, 1, 30, -10, 24); p.row([(-2, 26), (582, 26)], '#e9bd8f', 0, 1, 30, -10, 10); [p.knots([(x, 66)], '#5d3521', 0, 1, 24) for x in range(46, 560, 70)]
    bx(p, 250, 168, 172, 272, '#a8683f', None, 0, 7); bx(p, 266, 184, 140, 256, '#2a1610', '#3b2016', 1.571, 6.4, 80); poly(p, [(266, 184), (196, 204), (196, 436), (266, 440)], '#7d4f30', '#5a341f', 1.571, 6.6); [p.row([(202, y), (262, y - 4)], '#c98f5c', 0, 1, 30, -8, 8) for y in (240, 390)]; bx(p, 70, 180, 74, 74, '#2a1610', None, 1.571, 6)
hm = Shape(584, 440).poly([(0, 14), (584, 14), (584, 440), (0, 440)], False).m; HOME = piece(hm, CLAY, mud, 'linen', .5); w.at(-6, lambda: w.put(HOME, hx - 290, hy - 440, about=(0, 0), lift=1.6)); door = (hx + 46, hy); w.row([(90, hy + 8), (640, hy + 2), (1400, hy + 10)], '#6d3d29', -5.6, -5.4, 34, 9, 9); w.row([(90, hy + 46), (560, hy + 40), (1000, hy + 50)], '#6d3d29', -5.6, -5.4, 26, 14, 7)
bx(w, 96, 1300, 330, 196, CLAY2, CLAY3, 0, 7.2, 60, True, (-5.6, -5.4)); w.row([(88, 1298), (432, 1298)], '#d9a071', -5.4, -5.3, 30, -10, 18)
WIN = [(160, 1370), (300, 1370), (520, 1396), (1312, 1404), (hx - 212, hy - 252)]
for x, a, y in ((452, 196, 1330), (1262, 150, 1340)): bx(w, x, y, a, 1498 - y, CLAY, CLAY2, 0, 7.2, 60, True, (-5.6, -5.4)); w.row([(x - 8, y), (x + a + 8, y)], '#e9bd8f', -5.4, -5.3, 30, -10, 16)
for x, y in WIN[:4]: bx(w, x, y, 56, 62, '#2a1610', None, 1.571, 6, 40, True, (-5.3, -5.2))
sp0 = T(2) + .55
for i in range(6):
    x, t = 128 + 52 * i, sp0 + .16 * i; a = np.array([x + 58, 1512.]); b = np.array([x - 14, 1010.]); e = (b - a) / np.linalg.norm(b - a); n = np.array([-e[1], e[0]]); w.row([a, b], '#4a2c1d', t, t + .3, 34, -10, 15); P = [b + n * 13, b + n * 27 + e * 34, b + e * 150, b - n * 27 + e * 34, b - n * 13]; poly(w, P, '#b9c0c4', '#7f888e', np.arctan2(e[1], e[0]), 6, True, (t + .28, t + .5)); w.row([b - e * 14, b + e * 10], RED, t + .4, t + .5, 12, -4, 26)
# ---- the box: reeds and tar, tied with rope
def ark(p):
    poly(p, [(26, 26), (244, 26), (258, 112), (12, 112)], TAR, '#33241b', 0, 7); poly(p, [(14, 112), (256, 112), (240, 176), (30, 176)], '#2c1e16', TAR2, 1.571, 7)
    [p.row([(24 - i * 2, 40 + 16 * i), (246 + i * 2, 40 + 16 * i)], '#6a4c3a', 0, 1, 20, 12, 4) for i in range(5)]
    for x in (76, 194): p.row([(x + (4 if x < 130 else -4), 24), (x, 112), (x + (5 if x < 130 else -5), 178)], ROPE, 0, 1, 16, -7, 13)
    p.row([(10, 112), (260, 112)], '#7a5a44', 0, 1, 22, -8, 9); p.knots([(135, 112)], ROPE, 0, 1, 30); p.row([(135, 112), (118, 138)], ROPE, 0, 1, 14, -5, 8); p.row([(135, 112), (156, 136)], ROPE, 0, 1, 14, -5, 8)
BOX = piece(Shape(270, 184).poly([(24, 22), (246, 22), (262, 112), (242, 180), (28, 180), (8, 112)], False).m, TAR, ark, 'felt', .6)
tj = T(2) + 1.05; t4 = T(4) + .15; yA = lambda t: 2905 + 21 * t; yB = PCHIP([t4 + 1.3, T(5, .9), T(6, .5), T(7, .5), T.L[8][1], T(9, .75), T(9, .75) + 40], [1730, 1870, 2110, 2900, 3750, 4780, 4786]); land = np.array([1385, 1548.]); wet = np.array([cx(1730) - 250, 1730.])
def where(t):
    if t < tj: return np.array([cx(yA(t)) + 10 * np.sin(t * .8), yA(t)]), .06 * np.sin(t * 1.3), 1.
    if t < t4 + 1.3: u = go((t - t4) / 1.3); return land + (wet - land) * u, -.10 + .10 * u + .05 * np.sin(t * 1.3) * u, u
    y = float(yB(t)); return np.array([cx(y) + 24 * np.sin(y / 260.) - 250 * go(1 - (y - 1730) / 500), y]), .07 * np.sin(t * 1.25), 1. - .5 * go((t - T(9, .75)) / 1)
def box(t):
    if tj < t < T(3) - .1: return
    p, a, wt = where(t); u = go((t - T(3) + .1) / 1.2) if t > tj else 1.; p = np.array([door[0], hy - 62.]) * (1 - u) + p * u; k0 = .42 + .58 * u  # out of the dark of the door, down to the water
    if wt > .1:  # rings on the water around it
        for k in range(3): u = (t * .42 + k / 3) % 1; v = np.linspace(.1, 6.2, 40); w.strand(np.stack([p[0] + (128 + 86 * u) * np.cos(v), p[1] + 34 + (62 + 48 * u) * np.sin(v)], 1), (5.5 * (1 - u) + .8) * wt, '#bcd8d0', .4, False)
    w.put(BOX, *p, k0, a, .7 + .5 * (1 - wt))
w.move(box, -9, 1e9, False)
# ---- her thread: along the bank, always level with the box, behind the reeds
BT = lambda y: cx(y) - hw(y) - 66 + 9 * np.sin(np.asarray(y) / 90.)
def along(P, tf, w_=14, col=YEL):
    P = curve(P) if len(P) < 60 else np.array(P); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for q in np.arange(0, d[-1] - 10, 22): a, b = [np.array([np.interp(v, d, P[:, i]) for i in (0, 1)]) for v in (q, min(q + 30, d[-1]))]; n = np.array([-(b - a)[1], (b - a)[0]]) / 30 * w_ * .28; t = tf(b, q / d[-1]); w.items.append((t, t + .01, np.array([[*(a - n), *(b + n), w_ * rn.uniform(.95, 1.05), *(hexa(col) * rn.uniform(.95, 1.04)), 1.]], f32), False))
yy1 = np.arange(1900, 3000, 8.); ZONE = np.s_[1850 + M:3620 + M, 330 + M:2020 + M]; KEEP = [None]
w.at(-4.9, lambda: (KEEP.__setitem__(0, w.C[ZONE].copy()), w.bare.__setitem__(ZONE, w.C[ZONE]))); w.at(tj, lambda: w.C.__setitem__(ZONE, KEEP[0]))  # the first picture is taken off again while nobody looks, before the story begins upstream
def clump_again(tf):
    for y, it in REEDS: w.items += [(tf(y), tf(y) + .01, i[2], False) for i in it if tf(y)]
a0 = w.now(); along(np.stack([BT(yy1), yy1], 1), lambda p, u: -4.5, 14); w.unpick(a0, w.now(), T.L[1][1] - .1, tj - .25); yy2 = np.arange(3000, 3300, 8.); tA = lambda y: (y - 2905 - 60) / 21.; along(np.stack([BT(yy2), yy2], 1), lambda p, u: tA(p[1]), 14); clump_again(lambda y: -4.4 if y < 2960 else tA(y) if y < 3200 and tA(y) < tj else None)
ts = np.linspace(t4 + 1.3, T(9, .75), 600); ys = yB(ts); tB = lambda y: float(np.interp(y, ys, ts)); y0, y1 = 1960., 4585.; go5 = T(5, .55); leave = [(door[0], door[1] - 30), (door[0] + 34, hy + 42), (1220, hy + 62), (1370, 1650), (BT(1820), 1820), (BT(y0), y0)]
tq = lambda y: max(tB(min(y, 4770)), go5 + 1.55 + (y - y0) / 900.); along(leave, lambda p, u: go5 + 1.5 * u, 14); yy3 = np.arange(y0, y1, 8.); along(np.stack([BT(yy3), yy3], 1), lambda p, u: tq(p[1]), 14); clump_again(lambda y: tq(y) + .12)
LV = curve(leave); dl = np.r_[0, np.cumsum(np.hypot(*np.diff(LV, axis=0).T))]
def sewing(t):  # the needle that walks with him
    if t < tj: y = min(3290, 2965 + 21 * t); a = np.array([BT(y), y])
    elif go5 <= t < go5 + 1.5: a = np.array([np.interp((t - go5) / 1.5 * dl[-1], dl, LV[:, i]) for i in (0, 1)])
    elif t >= go5 + 1.5: y = float(np.interp(t, [tq(v) for v in yy3], yy3)); a = np.array([BT(y), y])
    else: return
    if t < go5 and t >= tj or t > T(13): return
    g = 1.62 if t < tj or t > go5 + 1.5 else 1.0; up = .5 - .5 * np.cos(t * 5); e = np.array([np.cos(g), np.sin(g)]); tip = a + e * (200 + 22 * up); eye = tip - e * 153; m = (a + eye) / 2 + np.array([-e[1], e[0]]) * (14 + 12 * up); w.strand(curve([a, m, eye, eye + e * 6]), 9, YEL, 1.2 + up); w.needle(tip, g, 170, 11, 2.2 + 1.5 * up)
w.move(sewing, -9, 1e9, False)
def heal(z, ta, tb): K = [None]; w.at(ta, lambda: K.__setitem__(0, w.C[z].astype(f32))); [w.at(tb + .06 * k, lambda a=1 / (6 - k): w.C.__setitem__(z, (w.C[z] * (1 - a) + K[0] * a).astype(np.uint8))) for k in range(6)]  # the cloth closes over the pulled stitches
n0, m0 = w.now(), len(w.marks); w.words(T, 0, (760, 1880), 128, '#fff8ea', t0=-1.8, t1=1.7, col2='#ffd873', wide=900, w=5.8, k=.66, low=2440); del w.marks[m0:]; w.unpick(n0, w.now(), T(1, .30), T(1, .85)); heal(np.s_[M + 1750:M + 2510, M + 270:M + 1250], -1.6, T(1, .85)); lb = rect(430, 150); LAB = piece(lb, '#f4e7cc', lambda p: p.hem(lb, (0, 0), YEL2, 0, 1, 13, 20, 6), 'felt', .7); tl = T(0, .72)  # the sentence is taken out again; what stays is a label with no name on it
def label(t): u = go((t - tl) / .7); w.put(LAB, 725, 2622 - 60 * (1 - u), 1 + .1 * (1 - u), -.03 + .1 * (1 - u), 1. + 8 * (1 - u)) if u > .02 else None
w.move(label, tl, tl + .7); w.row([(926, 2616), (1010, 2640), (BT(2640), 2640)], YEL2, tl + .7, tl + 1., 20, -8, 11); w.knots([(536, 2628), (914, 2616)], YEL2, tl + .7, tl + .75, 20)
# ---- the palace: white steps, painted columns, an open white floor
def hall(p):  # one wing: three columns under a beam, the dark behind them
    bx(p, 20, 120, 800, 660, '#4a3330', '#2f1f1e', 1.571, 8, 90)
    for x in (66, 340, 614):
        bx(p, x, 170, 160, 610, WHITE, WHITE2, 0, 7.4, 90)
        for i, (y, h, c) in enumerate(((232, 24, BLUE), (262, 16, RED), (286, 24, BLUE), (560, 18, RED))): bx(p, x - 2, y, 164, h, c, None, 0, 6, 60)
        poly(p, [(x - 6, 780), (x + 80, 610), (x + 166, 780)], '#5f9a5a', '#3f7a4a', 1.571, 6.4); [p.row([(x + 28 + 34 * k, 330), (x + 28 + 34 * k, 548)], WHITE3, 0, 1, 24, 8, 5) for k in range(4)]
        poly(p, [(x - 26, 126), (x + 186, 126), (x + 160, 180), (x + 160, 226), (x, 226), (x, 180)], '#5b93c4', BLUE, 1.571, 6.8); [p.row([(x + 80 + 13 * k, 222), (x + 80 + 26 * k, 134)], (WHITE, '#e8b64a')[k % 2], 0, 1, 24, -8, 7) for k in (-3, -2, -1, 0, 1, 2, 3)]
    bx(p, 0, 40, 840, 86, WHITE, WHITE2, 0, 7.4, 90); [bx(p, 12 + 40 * i, 60, 26, 46, (BLUE, RED, '#4f8f5a')[i % 3], None, 1.571, 6, 50) for i in range(21)]; bx(p, 0, 10, 840, 32, '#fffaf0', WHITE2, 0, 7, 90); bx(p, 0, 778, 840, 62, WHITE, WHITE3, 0, 7.4, 90)
wing = piece(Shape(840, 840).poly([(0, 8), (840, 8), (840, 840), (0, 840)], False).m, WHITE, hall, 'linen', .5); PY = 4200
def steps(p):
    for i in range(5): bx(p, 60 - 15 * i, 4 + 66 * i, 900 + 30 * i, 44, '#fffaf0', WHITE, 0, 7.4, 96); bx(p, 60 - 15 * i, 46 + 66 * i, 900 + 30 * i, 24, WHITE3, '#978e80', 0, 7, 96)
STEP = piece(Shape(1020, 334).poly([(58, 0), (962, 0), (1020, 334), (0, 334)], False).m, WHITE, steps, 'linen', .3)
def tiles(p): [[p.row(q, c, 0, 1, 30, -10, h) for q in ([(d, d), (2700 - d, d)], [(d, 1400 - d), (2700 - d, 1400 - d)], [(d, d), (d, 1400 - d)], [(2700 - d, d), (2700 - d, 1400 - d)])] for d, c, h in ((20, BLUE, 15), (42, RED, 15), (62, '#d9a441', 9))]
FLOOR = piece(rect(2700, 1400), '#efe8da', tiles, 'silk', .5); FY = 5264
def build(): w.put(FLOOR, 150, FY, about=(0, 0), lift=1.4); w.put(wing, 190, PY, about=(0, 0), lift=1.6); w.put(wing, 2130, PY, about=(0, 0), lift=1.6); w.put(STEP, 1600 - 510, END - 8, about=(0, 0), lift=1.6); w.bare[:] = w.C
w.at(-6.2, build)
# ---- every nurse refused: full bowls, pushed away
bm = np.maximum(Shape(300, 210).oval(150, 62, 138, 44).m, Shape(300, 210).poly([(12, 62), (288, 62), (270, 118), (214, 178), (206, 202), (94, 202), (86, 178), (30, 118)]).m)
def milk(p):
    p.fill(bm, (0, 0), '#3f92bf', 0, 1, 0, 6.4, 60, blend='#1f5a80'); [p.row([(x0, y), (154, y + 26 + d), (308 - x0, y)], c, 0, 1, 22, -8, h) for x0, y, d, c, h in ((28, 104, 10, '#8fd0e6', 8), (44, 132, 8, '#1b4a6a', 7))]; p.row([(98, 200), (210, 200)], '#1b4a6a', 0, 1, 22, -8, 13)
    p.fill(Shape(300, 210).oval(150, 62, 136, 42).m, (0, 0), '#9ad6ea', 0, 1, 0, 6, 50, edge=False); p.fill(Shape(300, 210).oval(150, 66, 116, 31).m, (0, 0), '#fffdf4', 0, 1, .04, 6, 70, blend='#efe9da', edge=False); p.row([(154 + 88 * np.cos(a), 68 + 19 * np.sin(a)) for a in np.linspace(3.5, 4.8, 12)], '#ffffff', 0, 1, 20, -7, 7)
BOWL = piece(bm, '#2f7fa8', milk, 'felt', 1.); BW = [(980, 5590, 560, 5480, 0), (1290, 5590, 850, 5500, 1), (1600, 5590, 1120, 5470, 3), (1910, 5590, 2350, 5500, 2), (2220, 5590, 2660, 5480, 4)]; b0 = T(12) - .1; bd = T.L[12][1] + .2 - b0
def bowls(t):
    for i, (x, y, X, Y, k) in enumerate(BW):
        a = go((t - T(11) - .12 * i) / .45); u = go((t - b0 - .55 - (bd - 1.1) * k / 5) / .6)
        if a > .02: w.put(BOWL, x + (X - x) * u, y + (Y - y) * u - 90 * (1 - a), .80 * (1 + .12 * (1 - a)), .10 * np.sin(2 * np.pi * u) * (1 if X > x else -1), 1.6 + 9 * (1 - a) + 2 * np.sin(np.pi * u), about=(154, 200))
w.move(bowls, T(11) - .1, 1e9, False)
# ---- out of the reeds, across the open floor, alone
last = [(BT(y1), y1), (1124, 4720), (1146, 4900), (1240, 5080), (1440, 5240), (1580, 5360), (1600, 5530), (1600, 5610)]; w.trail(last, YEL, T(13) - .35, T(13, .9), 14)
sm = np.zeros((72, 1100), np.uint8); cv2.fillPoly(sm, [np.int32([(1096, 36), (960, 8), (890, 30), (890, 42), (960, 64)])], 255, cv2.LINE_AA); cv2.rectangle(sm, (4, 27), (900, 45), 255, -1); tipm = sm.copy(); tipm[:, :886] = 0; SPEAR = piece(sm, '#5a3522', lambda p: (p.fill(tipm, (0, 0), '#c3cace', 0, 1, .02, 6, 60, blend='#78838a', edge=False), p.row([(6, 36), (888, 36)], '#6e4630', 0, 1, 34, -10, 17), p.row([(880, 36), (906, 36)], RED, 0, 1, 12, -3, 26)), 'felt', .4)
def guard(t):  # the spears are laid down on both sides of her
    for i, y in enumerate((5700, 5785, 5870)):
        u = go((t - T(13, .45) - .10 * i) / .5) - go((t - T(17) - .06 * i) / .7)
        for s_ in (-1, 1): w.put(SPEAR, 1600 + s_ * (300 + 1150 * (1 - u)), y, 1, 0 if s_ < 0 else np.pi, 1.4 + 4 * (1 - u), about=(1096, 36)) if u > .01 else None
w.move(guard, T(13), 1e9, False)
n0, m0 = w.now(), len(w.marks); w.text('She did not say:', (1600, 6050), 108, INK, T(14) - .1, T(14, .38)); w.text('he is my brother.', (1600, 6175), 108, RED, T(14, .36), T(14, .80)); w.text('لم تقل: هو أخي', (1600, 6310), 100, INK, T(14, .40), T(14, .86), ar=True); T.sewn |= {T.map[14]}; del w.marks[m0:]; w.unpick(n0, w.now(), T(14, 1.) - .15, T(15) + .55); heal(np.s_[M + 5930:M + 6420, M + 1000:M + 2200], T(14) - .2, T(15) + .35)
w.words(T, (15, 16), (1600, 6010), 98, '#2f6a3c', t0=T(15) + .72, t1=T.L[16][1] + .1, col2=INK, wide=1160, k=.96)
# ---- yes: she runs the whole way back
home = [(1600, 5610), (1560, 5400), (1400, 5240), (1200, 5070), (1106, 4900), (1088, 4720)] + [(BT(y) - 34, y) for y in np.arange(4560, 1900, -120)] + [(1370, 1740), (1210, hy + 92), (door[0] + 16, hy + 50), (door[0] + 4, hy - 26)]; h0, h1 = T(17, .55), V0 - .25; w.trail(home, YEL2, h0, h1, 13)
AY = 'فَرَدَدْنَٰهُ إِلَىٰٓ أُمِّهِۦ|كَىْ تَقَرَّ عَيْنُهَا وَلَا تَحْزَنَ|وَلِتَعْلَمَ أَنَّ وَعْدَ ٱللَّهِ حَقٌّۭ'; WT = [.29, 1.98, 4.71, 6.88, 7.39, 8.44, 10.09, 10.57, 11.32, 12.95, 14.11, 14.69, 15.9]; TR = ['So We restored him to his mother', 'that she might be content', 'and not grieve and that she would', 'know that the promise of', 'Allah is true.', "Qur'an 28:13"]
def verse(txt, xm, y, size, pitch, col, times, th=4.6):
    """sews a verse over the middle xm, each word when the reciter says it"""
    f = lettering(size, True); kw = dict(direction='rtl', language='ar'); k = 0
    for l in txt.split('|'):
        W_ = l.split(); xr = xm + f.getlength(l, **kw) / 2; a = w.now(); w.text(l, (xm, y), size, col, 0, 1, ar=True, w=th); it = w.items[a:]; del w.items[a:]; X = [xr - f.getlength(' '.join(W_[:i]), **kw) if i else xr + 60 for i in range(len(W_))] + [-1e9]
        for i in range(len(W_)):
            t0 = times[k]; t1 = min(times[k + 1] if k + 1 < len(times) else t0 + .95, t0 + 1.5) - .04; k += 1
            for j, (_, _, q, s_) in enumerate(it):
                c = (q[:, 0] + q[:, 2]) / 2; q = q[(c <= X[i]) & (c > X[i + 1])]
                if len(q): w.items.append((t0 + .10 * (j > 0), t1, q, s_))
        y += pitch
m0 = len(w.marks); verse(AY, 990, 400, 136, 226, '#fff0bd', [V0 + q - VF for q in WT], 5.4); del w.marks[m0:]
L0 = V0 - .1; [bx(w, x, y, 56, 62, '#ffd98a', '#f0a044', 1.571, 6, 40, True, (L0 + .25 * i, L0 + .25 * i + .4)) for i, (x, y) in enumerate(WIN)]; w.row([(door[0] + 4, hy - 20), (door[0] + 16, hy + 50)], YEL2, L0 + 1.2, L0 + 1.3, 22, -8, 13)
w.lamp(720, 1400, 900, lambda t: .42 * go((t - L0 - .3) / 1.8), '#ffb45c', .5)
# ---- the wage of the palace, on a nail beside the poor door
nail = np.array([hx + 200, hy - 290.]); w.knots([nail], '#3a2a22', -5, -4.9, 22); pm = Shape(170, 230).poly([(62, 40), (108, 40), (120, 74), (158, 140), (150, 204), (85, 222), (20, 204), (12, 140), (50, 74)]).line([(56, 40), (85, 4), (114, 40)], 8).m
PURSE = piece(pm, BLUE, lambda p: (p.fill(Shape(170, 230).poly([(62, 40), (108, 40), (120, 74), (158, 140), (150, 204), (85, 222), (20, 204), (12, 140), (50, 74)]).m, (0, 0), '#3a7ab8', 0, 1, 1.4, 6, 60, blend='#234f86'), p.row([(60, 46), (85, 6), (112, 46)], '#e8b64a', 0, 1, 14, -6, 9), p.row([(54, 74), (89, 82), (120, 74)], '#e8b64a', 0, 1, 14, -6, 11), [p.row([(24 - k * 6, 132 + 34 * k), (85, 140 + 34 * k), (146 + k * 6, 132 + 34 * k)], c, 0, 1, 14, -5, 10) for k, c in ((0, '#c9503a'), (1, '#e8b64a'))]), 'velvet', .9); p0 = T(18, .25)
def purse(t): u = go((t - p0) / .8); w.put(PURSE, *(nail + [260 * (1 - u), -160 * (1 - u)]), 1.05, .55 * np.exp(-1.5 * max(0, t - p0 - .5)) * np.cos(5.2 * max(0, t - p0 - .5)) * u, 1.5 + 9 * (1 - u), about=(89, 8)) if u > .02 else None
w.move(purse, p0, 1e9, False)
full = curve([(door[0] + 4, hy)] + leave[1:] + [(BT(y), y) for y in np.arange(2080, 4580, 120)] + last); df = np.r_[0, np.cumsum(np.hypot(*np.diff(full, axis=0).T))]
def along_it(t):  # one last look down the whole line
    a = df[-1] * go((t - T(20) + .2) / (T.end + 1.6 - T(20))); q = np.linspace(max(0, a - 420), a, 30); w.strand(np.stack([np.interp(q, df, full[:, 0]), np.interp(q, df, full[:, 1])], 1), 13, '#fff2a8', 1.) if a > 60 and a < df[-1] - 5 else None
w.move(along_it, T(20) - .2, T.end + 1.6, False); w.dim = lambda t: 1.04 - .13 * go((t - T(17) - 1.5) / 2.5) * (1 - go((t - T(19)) / 2))
fy = lambda t: float(yB(t)); C_ = [(t, float(.4 * cx(fy(t) + 100) + .6 * cx(fy(t) + 1000)), fy(t) + 330, 1480, .08, 0) for t in np.linspace(T(6, .7), T.L[8][1], 7)]
CAM = [(0, 905, 2560, 1310, .09, .012), (T(1, .3), 915, 2600, 1330, .09, .01), (T(1, .9), 1170, 2930, 1600, .08, 0), (T.L[1][1], 1180, 2960, 1610, .08, 0), (T(2) + .78, 850, 1245, 1400, .08, 0), (T(3), 850, 1270, 1380, .08, 0), (T(3, .6), 870, 1330, 1380, .08, 0), (T(4, .3), 1060, 1410, 1470, .08, 0), (T(5), 1080, 1440, 1500, .08, 0), (T(5, .6), 1100, 1470, 1500, .08, 0), (T(6, .1), 1290, 1950, 1480, .08, 0), *C_, (T(9) - .05, 1560, 4590, 1720, .07, 0), (T(9, .5), 1590, 4690, 1750, .06, 0), (T.L[9][1], 1600, 4800, 1800, .05, 0), (T.L[10][1], 1600, 4840, 1780, .05, 0), (T(11, .6), 1600, 5060, 1800, .05, 0), (T(12), 1600, 5090, 1790, .05, 0), (T.L[12][1], 1600, 5100, 1760, .05, 0),
    (T(13, .5), 1560, 5270, 1640, .07, 0), (T.L[13][1], 1590, 5330, 1600, .07, 0), (T(14, .3), 1600, 5820, 1470, .07, 0), (T.L[14][1], 1600, 5835, 1450, .07, 0), (T.L[16][1], 1600, 5850, 1440, .07, 0), (T(17), 1600, 6075, 1460, .06, 0), (T.L[17][1], 1600, 6070, 1480, .06, 0), (T.L[17][1] + .45, 1560, 5500, 1800, .05, 0), (h0 + .34 * (h1 - h0), 1420, 4600, 2300, .03, 0), (h0 + .5 * (h1 - h0), 1300, 3450, 2500, .02, 0), (h0 + .74 * (h1 - h0), 1160, 2120, 2100, .03, 0), (h1, 990, 1310, 1520, .04, 0), (V0 + 1, 990, 1295, 1490, .04, 0), (V1 + .6, 990, 1295, 1470, .04, 0),
    (T(18, .3), 975, 1190, 1400, .05, 0), (T.L[18][1], 975, 1190, 1370, .05, 0), (T(19, .6), 1320, 2190, 2260, .04, 0), (T(20, .2), 1290, 2275, 2400, .03, 0), (T.L[20][1] - .1, 1290, 2285, 2430, .02, 0), (T.end + 2.2, 1500, 3490, 3930, 0, 0), (TOTAL, 1500, 3490, 3960, 0, 0)]; LOOK = camera(CAM)
def over(img, t):
    e = min(go((t - V0 - .3) / .8), go((V1 + .55 - t) / .5))
    if e > 0: k = Image.new('L', (W, 420)); d = ImageDraw.Draw(k); [d.text((398, 36 + 57 * i + 18 * (i == 5)), l, font=lettering(40 if i < 5 else 33, weight=560), fill=255 if i < 5 else 200, anchor='mm') for i, l in enumerate(TR)]; m = np.array(k, f32)[..., None] / 255 * e; img[1170:1590] = img[1170:1590] * (1 - m) + hexa(CREAM) * m
    return ending(subtitle(img, t, T, INK if T(9) - .1 < t < T(17) - .1 else CREAM, t1=TOTAL - 2.7), t, TOTAL - 2.6)
if __name__ != '__main__' and 'frames' in sys.argv: print('voice:', ' '.join(f'{a} {round(b * 1000)}' for a, b in T.clips), f'| verse {V0:.2f} to {V1:.2f} aaqib-028013.flac from {VF} for {VT - VF:.2f} | seconds {TOTAL}')
