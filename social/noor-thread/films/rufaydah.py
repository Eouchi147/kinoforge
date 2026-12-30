"""The Thread: Rufaydah. Bandage white linen on small pebbles. One red thread begins to run in the first second and does not stop, until a white bandage is wound round it, turn after turn. At the end the two edges of the cloth fill with the beds of a night ward and her story is the aisle between them."""
from thread import *
from scipy.interpolate import PchipInterpolator as PCHIP
T = Talk('thread-rufaydah', [4, 5, 4, 3, 2, 3, 3], hold={0: .5, 1: .9, 2: .4, 3: .5, 4: .8, 5: 1.1}); TOTAL = round(T.end + 6.1, 2); B = T.B + [T.end]
w = work = Work(2800, 6420, '#e8e6dc', 'linen', 'sandy_gravel', (.50, .50, .48), '#8a9a8c', '#c9c9bb', .24); RED, RED2, HERB, HERB2, MINT, WOOD, WOOD2, WALL, WHITE, SHADE, GOLD, INK, GREY = '#a8321f', '#7d2016', '#4d7a4a', '#2f5638', '#8fb183', '#8a5c38', '#5f3d26', '#c8ab84', '#fffdf6', '#d5d6ca', '#d99a35', '#3a2a22', '#83857e'
def box(x, y, a, h, col, t0, t1, ang=1.571, th=6.4, most=60, blend=None, edge=True): w.fill(rect(a, h), (x - 4, y - 4), col, t0, t1, ang, th, most, blend=blend, edge=edge)
def poly(P, col, t0, t1, ang=1.571, th=6.4, most=64, blend=None, edge=True): P = np.array(P, float); o = P.min(0); w.fill(Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4, col, t0, t1, ang, th, most, blend=blend, edge=edge)
# ---- 1 the arrow, and the red thread that does not stop
w.words(T, 0, (1440, 226), 118, RED, t0=-2.0, t1=1.5, col2=INK, wide=1010, k=.76, low=632); hx, hy, ha = 1400, 930, 2.62
am = np.zeros((130, 760), np.uint8); cv2.rectangle(am, (60, 57), (700, 73), 255, -1); cv2.fillPoly(am, [np.int32([(690, 40), (756, 65), (690, 90)])], 255, cv2.LINE_AA); [cv2.fillPoly(am, [np.int32([(70 + 46 * i, 65), (40 + 46 * i, 65 + s_ * 50), (74 + 46 * i, 65 + s_ * 50), (118 + 46 * i, 65)])], 255, cv2.LINE_AA) for i in range(4) for s_ in (-1, 1)]
arrow = piece(am, GREY, lambda p: (p.row([(60, 65), (700, 65)], WOOD, 0, 1, 34, -10, 16), [p.row([(24 * i + 104, 65), (24 * i + 74, 65 + s_ * 47)], ('#6f8f6a', '#b9c4ae')[i % 2], 0, 1, 50, -4, 11) for i in range(8) for s_ in (-1, 1)], p.row([(692, 65), (754, 65)], '#565a5c', 0, 1, 30, -10, 26)), 'silk', .5)
def shot(t): u = min(1, (t + .34) / .54); q = 26 * np.exp(-max(0, t - .2) * 5) * np.sin(max(0, t - .2) * 46) / 400; a = ha + q; c, d = np.cos(a), np.sin(a); L = 1500 * (1 - u); w.put(arrow, 0, 0, H3=np.array([[c, -d, hx - c * L], [d, c, hy - d * L], [0, 0, 1.]]) @ np.array([[.80, 0, -735 * .80], [0, .80, -65 * .80], [0, 0, 1.]]), lift=2 + 7 * (1 - u))
w.move(shot, 0, 1e9, False); w.add([[hx - 9, hy - 4, hx + 10, hy + 6, 15, *hexa('#3a1410'), .5]], .2, .22)
R_ = [(hx, hy + 4), (1330, 1080), (1480, 1230), (1420, 1420), (1210, 1560), (1230, 1700), (1480, 1830), (1560, 1990), (1420, 2140), (1230, 2210), (1130, 2330), (900, 2430), (680, 2590), (616, 2900), (630, 3230), (690, 3480), (820, 3590), (1000, 3604), (1430, 3600)]
q_ = curve(R_); ln = np.r_[0, np.cumsum(np.hypot(*np.diff(q_, axis=0).T))]; near = lambda x, y: ln[np.argmin(np.hypot(q_[:, 0] - x, q_[:, 1] - y))]; STOP = T(8, .55)
KT = [.35, T(1), T(3), T(4), T(5), T(6), T(7), T(8), STOP]; KL = [0, near(1480, 1230), near(1420, 1420), near(1230, 1700), near(1230, 2210), near(616, 2900), near(820, 3590), near(1330, 3601), near(1405, 3600)]; run = lambda t: float(PCHIP(KT, KL)(np.clip(t, .35, STOP)))
for a, b in zip(np.arange(.35, STOP, .25), np.arange(.6, STOP + .25, .25)):  # sewn in quarter seconds, so that its speed can follow the story
    m = (ln >= run(a) - 14) & (ln <= run(min(b, STOP))); P = q_[m]
    if len(P) > 2: w.row(P[::3], RED, a, min(b, STOP), 24, -13, 19); w.row(P[::3] - [4, 4], '#c8492f', a + .05, min(b, STOP) + .05, 20, 12, 5)
# ---- 2 three closed doors, then a tent
for i, (x, y) in enumerate(((880, 1590), (1920, 1870), (850, 2140))):
    t = T(3, .2) + i * (T(5) - T(3, .2)) * .33; box(x - 200, y - 250, 400, 470, WALL, t, t + .8, 0, 6.6, 58, '#b39468'); box(x - 222, y - 282, 444, 40, WOOD2, t + .5, t + .8, 0, 7, 60); u = np.linspace(np.pi, 0, 20); poly([(x - 104, y + 216), *[(x + 104 * np.cos(v), y - 60 - 92 * np.sin(v)) for v in u], (x + 104, y + 216)], (WOOD, '#6f4a30', '#7a4a34')[i], t + .85, t + 1.35, 1.571, 6.6, 70, WOOD2); w.row([(x - 118, y + 60), (x + 118, y + 60)], '#3a2618', t + 1.3, t + 1.5, 30, -10, 26); w.knots([(x - 70, y - 40), (x - 70, y + 140), (x + 70, y - 40), (x + 70, y + 140)], '#b9b3a6', t + 1.4, t + 1.6, 17)
te = T(5) - .5; tx = 1400
for i in range(8): a, b = 1060 + 85 * i, 760 + 160 * i; poly([(a, 2640), (a + 85, 2640), (b + 160, 3060), (b, 3060)], (WHITE, '#e9ebdf')[i % 2], te + .08 * i, te + .08 * i + .6, 0, 6.8, 70, ('#f6f5ec', '#d6dacb')[i % 2])
for i in range(8):
    if i in (3, 4): continue
    box(764 + 159 * i, 3074, 159, 410, (WHITE, '#e9ebdf')[i % 2], te + .5 + .07 * i, te + .5 + .07 * i + .5, 0, 6.8, 70, ('#efefe4', '#d0d5c5')[i % 2])
box(1241, 3074, 318, 410, '#2c3a2c', te + .6, te + 1.2, 1.571, 6.6, 64, '#1d2a20')
for i in range(16): u = np.linspace(0, np.pi, 9); x = 760 + 80 * i; poly([(x, 3052), *[(x + 40 - 40 * np.cos(v), 3064 + 44 * np.sin(v)) for v in u], (x + 80, 3052)], (HERB, MINT)[i % 2], te + 1.1 + .03 * i, te + 1.35 + .03 * i, 1.571, 5.6, 60)
w.row([(1040, 2636), (1760, 2636)], HERB2, te + 1.0, te + 1.4, 26, -9, 18); [w.row(P, WOOD, te + 1.2, te + 1.5, 24, -7, 8) for P in ([(764, 3062), (650, 3490)], [(2036, 3062), (2150, 3490)])]; [w.row([(x - 14, 3470), (x + 14, 3524)], WOOD2, te + 1.4, te + 1.5, 26, -9, 15) for x in (650, 2150)]; w.row([(1400, 2632), (1400, 2560)], WOOD2, te + 1.0, te + 1.2, 26, -9, 13)
w.text('Rufaydah', (1620, 2380), 140, HERB2, T(5, .5), T(6, .3)); w.text('رفيدة', (1810, 2530), 126, HERB2, T(5, .8), T(6, .6), ar=True, w=5); w.text('رضي الله عنها', (1500, 2526), 62, HERB2, T(6, .3), T(7), ar=True)
fl = piece(rect(320, 404), HERB, lambda p: ([p.fill(rect(64, 404), (64 * i, 0), (HERB, '#5d8a57')[i % 2], 0, 1, 1.571, 6.4, 70, blend=('#3f6a3f', '#4d7a4a')[i % 2], edge=False) for i in range(5)], p.row([(8, 398), (312, 398)], MINT, 0, 1, 24, -8, 10)), bevel=.8)
def flap(t): w.put(fl, 1400, 3278, lift=1.4 + 9 * (1 - go((t - te - 1) / .5)))
w.move(flap, te + 1, te + 1.5)
# the bandage: turn after turn round the red thread
t0 = T(6, .7); n = 15; b0 = w.now(); tt = np.linspace(t0, STOP + .5, n + 1); r = np.random.default_rng(4)
for i in range(n): x = 860 + 38 * i; w.add([[x - 16 + j * 8.4 + 8, 3536 + r.uniform(-3, 3), x + 12 + j * 8.4 - 8, 3668 + r.uniform(-3, 3), 10.4, *(hexa(WHITE) * (1 - .035 * abs(j - 2)) if j else hexa('#bfc3b4')), 1.6] for j in range(5)], tt[i], tt[i + 1])
w.row([(1424, 3560), (1470, 3520), (1520, 3536)], WHITE, STOP + .4, STOP + .7, 26, -9, 15); w.row([(1430, 3640), (1484, 3690), (1530, 3676)], WHITE, STOP + .4, STOP + .7, 26, -9, 15); w.knots([(1424, 3600)], HERB, STOP + .6, STOP + .8, 40); b1 = w.now()

def winding(t):  # the loose end goes over and under with its needle
    u = np.clip((t - t0) / (STOP + .5 - t0), 0, 1); x = 860 + 38 * n * u; s_ = np.sin(u * n * np.pi * 2); tip = np.array([x + 30, 3602 + 118 * s_]); P = curve([(x - 6, 3602 - 60 * np.sign(s_)), (x + 26, 3602 - 20 * s_), tip]); w.strand(P, 13, WHITE, 3); w.needle(tip + [120, 60 * s_], .46 * s_, 130, 12, 3.4)
w.move(winding, t0, STOP + .5, False)
# ---- 3 in the mosque: trunks of palms, a roof of leaves, small stones on the floor
m0 = T(9) - .3; r = np.random.default_rng(11)
for i, x in enumerate((640, 1130, 1670, 2160)): t = m0 + .15 * i; box(x - 44, 4420, 88, 700, WOOD, t, t + .8, 0, 7.4, 90, WOOD2); [w.row([(x - 42, y), (x, y + 20), (x + 42, y)], '#5a3a24', t + .6 + j * .02, t + .7 + j * .02, 22, -7, 6) for j, y in enumerate(range(4460, 5100, 46))]
for i in range(27): x = 560 + 66 * i; a = 1.571 + r.uniform(-.5, .5); w.leaf(x, 4340 + r.uniform(-8, 8), a, r.uniform(120, 165), (HERB, '#6f8f45', HERB2)[i % 3], m0 + .8 + .03 * i, m0 + 1.2 + .03 * i, .16)
w.row([(540, 4342), (2260, 4342)], WOOD2, m0 + .7, m0 + 1.5, 34, -10, 30); w.knots([(x + r.uniform(-9, 9), y + r.uniform(-7, 7)) for y in (5132, 5160, 5188) for x in np.arange(560, 2260, 31)], '#b3aa98', m0 + 1.0, m0 + 2.2, 21); w.knots([(x + r.uniform(-9, 9), y + r.uniform(-7, 7)) for y in (5146, 5174) for x in np.arange(575, 2240, 47)], '#8f8a80', m0 + 1.4, m0 + 2.4, 17)
t = T(10) - .2; box(720, 5050, 370, 62, HERB, t, t + .5, 0, 6, 50, MINT); poly([(745, 4950), (915, 4950), (884, 5042), (776, 5042)], '#b8672f', t + .5, t + 1.0, 0, 6, 60, '#8d4a20'); w.row([(738, 4950), (922, 4950)], GOLD, t + .9, t + 1.1, 24, -8, 11); [box(946, 5008 - 30 * i, 124, 28, (WHITE, '#eef0e6')[i % 2], t + 1.0 + .2 * i, t + 1.2 + .2 * i, 1.571, 5.6, 60, SHADE) for i in range(4)]; [w.knots([(956, 5022 - 30 * i)], '#b9bdae', t + 1.9, t + 2, 14) for i in range(4)]
box(1210, 4970, 110, 144, '#6b8f9a', t + 1.4, t + 1.9, 0, 6, 60, '#48707c'); box(1228, 4942, 74, 28, '#48707c', t + 1.8, t + 1.95, 0, 6, 60); [w.vine([(1262 + 8 * j, 4946), (1260 + 24 * j, 4900), (1262 + 46 * j, 4862 + 14 * abs(j))], t + 1.9, t + 2.7, L=36, step=22, w=6, seed=j + 5) for j in (-1, 0, 1)]
poly([(1410, 5078), (1600, 5078), (1574, 5114), (1436, 5114)], '#b8672f', t + 1.6, t + 1.9, 0, 6, 60, '#8d4a20'); w.row([(1410, 5078), (1384, 5062)], '#b8672f', t + 1.8, t + 1.9, 24, -8, 15); LX, LY = 1384, 5036; w.leaf(LX, LY + 16, -1.571, 58, '#ffcf62', t + 1.95, t + 2.1, .30, '#fff0b8'); LAMPS = [(LX, LY)]
for x in (1130, 1670): box(x - 84, 4806, 168, 26, WOOD2, t + .3, t + .5, 0, 6, 60); poly([(x - 46, 4770), (x + 66, 4770), (x + 44, 4804), (x - 26, 4804)], '#b8672f', t + .5, t + .8, 0, 6, 60, '#8d4a20'); w.leaf(x - 50, 4774, -1.571, 58, '#ffcf62', t + .9, t + 1.05, .30, '#fff0b8'); LAMPS.append((x - 50, 4758))
t = T(11) - .2; box(1722, 5070, 392, 44, WOOD, t, t + .4, 0, 6, 60, WOOD2); box(1722, 5016, 392, 58, WHITE, t + .3, t + .8, 0, 6, 60, '#dfe3d6'); box(1730, 4976, 110, 46, '#eef0e6', t + .7, t + .9, 0, 6, 60, SHADE); box(1900, 5008, 214, 66, HERB, t + .8, t + 1.2, 0, 6, 54, '#5d8a57'); w.words(T, 11, (1400, 4568), 72, HERB2, col2=INK, wide=460, k=.78)
# ---- 4 evening, morning, evening, morning
w.words(T, 14, (1400, 3796), 98, RED, col2=INK, wide=1300, k=.86); ev = [T(13, .1), T(15) - .1, T(15, .45), T(15, .8)]; up = lambda t, a, b: go((t - a) / .6) * (1 - go((t - b) / .6))
w.lamp(560, 3150, 1150, lambda t: .85 * up(t, ev[0], ev[1]) + .85 * up(t, ev[2], ev[3]), '#ff8f3a'); w.lamp(2240, 2900, 1150, lambda t: .62 * up(t, ev[1], ev[2]) + .62 * up(t, ev[3], B[4] + .2), '#d3e6ff')
# ---- 5 the bandage loosens
t = T(16) - .1; w.unpick(b0, b1, t, T(16, .55)); w.trail([(836, 3592), (1000, 3604), (1430, 3600), (1700, 3626), (2100, 3650), (2420, 3560), (2840, 3530)], RED, T(16, .3), T(17, .1), 19, False)
down = lambda t: go((t - T(16, .6)) / 1.6) * (1 - go((t - B[5] + .6) / 1.2)); night = lambda t: go((t - B[6] + .3) / 1.8); w.dim = lambda t: 1 - .62 * down(t) - .70 * night(t); [w.lamp(x + 30, y + 20, 430, lambda t: (.85 * down(t) + .5 * night(t) + .10 * go((t - T(10) - 2) / .4)) * (1 + .06 * np.sin(t * 8.3 + x) + .03 * np.sin(t * 13.7)), '#ffb04e') for x, y in LAMPS]
# ---- 6 one page, nearly empty
pw, ph = 1180, 560; pc = np.zeros((ph + 8, pw + 8), np.uint8); r = np.random.default_rng(2); e = lambda a, b, n: np.linspace(a, b, n)
pts = np.r_[np.c_[e(4, pw, 40), 8 + r.uniform(-4, 5, 40)], np.c_[pw - 4 + r.uniform(-5, 4, 20), e(8, ph, 20)], np.c_[e(pw, 4, 40), ph - 4 + r.uniform(-5, 4, 40)], np.c_[8 + r.uniform(-4, 5, 20), e(ph, 8, 20)]]; cv2.fillPoly(pc, [np.int32(pts)], 255, cv2.LINE_AA)
page = piece(pc, '#ead9b4', lambda p: (p.seeds(pc, (0, 0), '#dfca9e', 0, 1, 240, 12, 3), p.row([(60, 60), (60, ph - 60)], '#c9a877', 0, 1, 14, 12, 4)), 'linen', .5); pt = B[5] - .3; PX, PY = 1400, 5500
def lay(t): u = go((t - pt) / 1.1); w.put(page, PX + 1300 * (1 - u) ** 2, PY - 40 * (1 - u), 1 + .10 * (1 - u), .25 * (1 - u) - .012 * u, 1.2 + 14 * (1 - u))
w.move(lay, pt, pt + 1.1); w.words(T, 20, (PX, PY - 150), 92, INK, col2=INK, wide=960, k=.95, t1=T.L[20][1] + .1)
un = T.L[20][1] - .2; w.trail([(890, 5670), (1200, 5676), (1600, 5668), (1900, 5674)], HERB, un - 1.0, un + .3, 14)
# ---- 7 the edges of the cloth become a ward at night
g0 = B[6] - .5; w.trail([(1900, 5674), (2080, 5730), (2232, 5650), (2236, 5170), (2240, 3000), (2236, 900), (2200, 150), (2000, 96), (1400, 90), (800, 96), (600, 150), (564, 900), (560, 3000), (564, 5170), (560, 6250)], HERB, g0 + .5, g0 + 5.2, 15)
def bed(x, y, f, t):  # from above, its head to the edge of the cloth
    box(x - 195, y - 118, 390, 236, WHITE, t, t + .45, 0, 6.8, 62, '#e2e6da'); a = x - 183 if f < 0 else x + 83; box(a, y - 82, 100, 164, '#f4f1e2', t + .4, t + .55, 1.571, 6, 60, SHADE); a = x - 20 if f < 0 else x - 195; box(a, y - 118, 215, 236, HERB, t + .4, t + .75, 1.571, 6.4, 60, '#5d8a57'); q = x - 32 if f < 0 else x + 20; box(q - (0 if f < 0 else 8), y - 118, 28, 236, WHITE, t + .7, t + .85, 0, 5.6, 40)
    lx = x + f * 206; w.knots([(lx, y - 150)], '#ffd97a', t + .8, t + .85, 46); w.lamp(lx - f * 100, y - 40, 300, lambda t_, t=t: .95 * go((t_ - t - .8) / .5) * (1 + .04 * np.sin(t_ * 7 + t * 9)), '#ffbe62')
for i in range(9): [bed(1400 + f * 1108, 6010 - 690 * i, f, g0 + .3 + .5 * i + .25 * (f > 0)) for f in (-1, 1)]
T.sewn.add(23); w.lamp(1400, 3860, 700, lambda t: 1.15 * go((t - T(22, .6)) / 1.2), '#ffc67a')
CAM = [(0, 1440, 800, 1290, .10, -.02), (.5, 1440, 800, 1240, .10, -.01), (T(2), 1400, 960, 1400, .09, 0), (T(3, .3), 1400, 1330, 1560, .09, 0), (T(4, .3), 1400, 1680, 1660, .10, .01), (T(5) - .1, 1400, 2660, 1740, .09, 0), (T(5, .8), 1400, 2960, 1720, .09, 0), (T(7), 1340, 3060, 1640, .08, 0), (T(8), 1300, 3230, 1420, .09, -.01), (T.L[8][1], 1320, 3240, 1440, .08, 0), (T(9, .4), 1400, 4670, 1840, .09, 0), (T(10, .3), 1280, 4740, 1500, .10, .01), (T(11), 1340, 4730, 1600, .09, 0), (T.L[12][1], 1440, 4720, 1660, .08, 0), (T(13, .1), 1400, 3280, 1660, .08, 0), (T(14, .3), 1400, 3330, 1650, .08, 0), (T(15), 1400, 3384, 1620, .07, 0), (T.L[15][1], 1400, 3388, 1600, .07, 0), (T(16, .4), 1420, 3388, 1590, .08, 0), (T(16, .88), 1470, 3390, 1610, .08, 0), (T(17, .08), 1470, 5060, 1240, .09, 0), (T.L[17][1], 1470, 5075, 1160, .09, 0), (T(18, .05), 1400, 5310, 1490, .08, 0), (T(20), 1400, 5370, 1420, .07, 0), (T.L[20][1], 1400, 5370, 1400, .06, 0),
    (T(21, .1), 1400, 4800, 2560, .06, 0), (T.L[21][1], 1400, 4790, 2620, .05, 0), (T(22, .7), 1400, 4780, 2640, .05, 0), (T(23, .3), 1400, 3560, 2060, .06, 0), (T.end, 1400, 3570, 1980, .06, 0), (T.end + 2.1, 1400, 3210, 3560, 0, 0), (TOTAL, 1400, 3210, 3620, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#f6efdc' if T(16, .99) < t < B[5] - .2 or t > B[6] - .3 else INK), t, TOTAL - 2.6)
