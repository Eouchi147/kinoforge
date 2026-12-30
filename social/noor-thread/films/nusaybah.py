"""The Thread: Nusaybah. Iron blue twill, brick red, leather, bone. One red knot pulled so hard that the whole cloth creases round it like a star; then the battle is sewn and taken out again, only the needle holes stay, and two threads are tied ten times side by side."""
from thread import *
T = Talk('thread-nusaybah', [3, 1, 2, 3, 5, 3, 4, 2], hold={1: .5, 2: .5, 4: .9, 6: .9}); TOTAL = round(T.end + 5.7, 2); B = T.B + [T.end]
w = work = Work(2600, 5760, '#3d5369', 'twill', 'plastered_wall_04', (.62, .60, .56), '#a9bccb', '#8397a8', .16); BRICK, BONE, SKY, IRON, LEATHER, GOLD, SAND, DEEP = '#c2452e', '#efe6d4', '#9dbcd2', '#a3abb0', '#9a5f38', '#e2a63c', '#d2b487', '#1d2a38'
def heal(z, ta, tb): K = [None]; w.at(ta, lambda: K.__setitem__(0, w.C[z].astype(f32))); [w.at(tb + .06 * k, lambda a=1 / (6 - k): w.C.__setitem__(z, (w.C[z] * (1 - a) + K[0] * a).astype(np.uint8))) for k in range(6)]  # the cloth closes over the pulled stitches
# ---- 1 the knot, and the star it pulls into the cloth
kx, ky, R = 1300, 860, 660; yy_, xx_ = np.mgrid[-R:R, -R:R].astype(f32); rr = np.hypot(xx_, yy_) + 1e-3; th = np.arctan2(yy_, xx_); r = np.random.default_rng(12); AN = np.sort(np.linspace(0, 6.283, 13, endpoint=False) + r.uniform(-.17, .17, 13)); hgt = np.zeros_like(rr)
for i, a in enumerate(AN): d = np.angle(np.exp(1j * (th - a))) * rr; ln = r.uniform(.62, 1.); hgt += r.uniform(.7, 1.1) * np.exp(-(d / (13 + rr * .055)) ** 2) * np.clip(1 - rr / (R * ln), 0, 1) ** 1.1
hgt = hgt * 34 - 46 * np.exp(-(rr / 95) ** 2); gy, gx = np.gradient(cv2.GaussianBlur(hgt.astype(f32), (0, 0), 3)); SHADE = np.clip(1 + .95 * (gx * LIGHT[0] + gy * LIGHT[1]) * -1 * 1.0, .42, 1.5)[..., None]; FALL = np.clip(1 - rr / R, 0, 1) ** 1.6
def pull(t):
    k = 1 - np.exp(-3.4 * max(0, t + .55)) * np.cos(6 * max(0, t + .55)) if t < 2.4 else 1.; b = w.box(kx + M - R, ky + M - R, kx + M + R, ky + M + R); C = w.C[b[0]:b[1], b[2]:b[3]]; f = 1 + .42 * k * FALL * np.exp(-rr / 260); mx, my = ((xx_ * f) + R).astype(f32), ((yy_ * f) + R).astype(f32); q = cv2.remap(C, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(f32); C[:] = np.clip(q * (1 + (SHADE - 1) * k), 0, 255); coil(t)
def coil(t):  # the knot itself, thick thread wound over and over
    for i, (a, l) in enumerate(((.5, 92), (2.2, 88), (1.2, 98), (2.9, 84), (.05, 90), (1.75, 80), (2.55, 66), (.85, 60))): c, s_ = np.cos(a), np.sin(a); n = np.array([-s_, c]); q = np.linspace(-1, 1, 9); P = np.stack([kx + c * q * l + n[0] * 26 * (1 - q * q) * (-1) ** i, ky + s_ * q * l + n[1] * 26 * (1 - q * q) * (-1) ** i], 1); w.strand(curve(P), 27, BRICK if i % 2 else '#a5331f', .8 + i * .14)
w.move(pull, -1, 2.4)
w.row([(kx + 40, ky + 66), (kx + 80, ky + 150), (kx + 30, ky + 260)], BRICK, 2.4, 2.6, 26, -8, 15)
w.words(T, 0, (1300, 200), 104, BONE, t0=-1.7, t1=1.7, col2='#f0d9a6', wide=1070, k=.72)
# ---- 2 a leather waterskin, full; one drop
P1 = [(kx + 30, ky + 260), (1150, 1300), (700, 1420), (420, 1560), (520, 1700)]; w.trail(P1, BRICK, T(2, .1), B[1] + .2)
sk = Shape(640, 420).poly([(30, 96), (96, 60), (150, 112), (250, 78), (400, 66), (540, 116), (620, 220), (596, 330), (470, 398), (290, 402), (150, 350), (92, 240), (64, 170)]).m; sx, sy = 480, 1640; t = B[1] - .7
w.fill(sk, (sx, sy), LEATHER, t, t + 1.5, .35, 6.2, 58, blend='#5f3520'); w.row([(sx + 176, sy + 130), (sx + 330, sy + 108), (sx + 480, sy + 146), (sx + 566, sy + 230)], SAND, t + 1.2, t + 1.6, 20, 8, 6); w.row([(sx + 160, sy + 300), (sx + 300, sy + 360), (sx + 450, sy + 356)], '#4c2917', t + 1.3, t + 1.7, 20, 8, 6)
w.row([(sx + 80, sy + 76), (sx + 110, sy + 112), (sx + 126, sy + 150)], GOLD, t + 1.4, t + 1.6, 16, -5, 15); w.row([(sx + 120, sy + 118), (sx + 300, sy - 70), (sx + 520, sy + 10), (sx + 600, sy + 170)], '#6e4126', t + 1.4, t + 1.9, 26, -8, 13)
for i in range(5): w.row([(260 + i * 40, 2214 + i * 24), (760, 2204 + i * 26), (1290 - i * 60, 2216 + i * 24)], (SAND, '#b7986c')[i % 2], t + .3 + i * .1, t + 1. + i * .1, 24, 9 + i * 3, 7)
def drop(t_, t=t + 2.1): u = min(1, max(0, t_ - t) / .55); q = np.array([sx + 28, sy + 100 + 440 * u * u]); w.strand(np.array([q - [0, 22 + 14 * u], q]), 15 - 2 * u, SKY, 1 + 2 * (1 - u)) if t_ > t - .3 else None
w.move(drop, t + 1.8, t + 2.65, False); w.row([(sx + 28 + np.cos(a) * 44, 2206 + np.sin(a) * 15) for a in np.linspace(0, 6.3, 20)], SKY, t + 2.6, t + 2.85, 13, 4, 6); w.knots([(sx + 28, 2206), (sx - 10, 2186), (sx + 70, 2184)], SKY, t + 2.62, t + 2.7, 13, 'pearl')
# ---- 3 two neat rows of shields, and the line that cuts through them
n0 = w.now(); sh = disc(92); shield = piece(sh, SKY, lambda p: (p.fill(sh, (0, 0), '#6f9cba', 0, 1, .6, 5.4, 46, blend='#3f6c8c', edge=False), p.row([(96 + np.cos(a) * 84, 96 + np.sin(a) * 84) for a in np.linspace(0, 6.4, 40)], BONE, 0, 1, 20, -5, 10), p.row([(96 + np.cos(a) * 48, 96 + np.sin(a) * 48) for a in np.linspace(0, 6.4, 30)], DEEP, 0, 1, 12, 5, 5), p.knots([(96, 96)], GOLD, 0, 1, 40))); brk = T(5, .15); r = np.random.default_rng(5); SH = []
for j in range(2):
    for i in range(9): side = -1 if i < 4 or (i == 4 and j) else 1; SH.append((300 + i * 250, 2540 + j * 250, side, r.uniform(.5, 1.25), r.uniform(-1, 1), r.uniform(-1.4, 1.4), B[2] - .9 + (i + j * 9) * .10))
HIT = {}
def army(t):
    for i, (x, y, sd, d, e, tr, t0) in enumerate(SH):
        a = go((t - t0) / .4)
        if a <= 0 or (t > UN and go((t - UN - i * .05) / .9) >= 1): continue
        near = 1 - abs(x - 1300) / 1100; u = go((t - brk - .5 * (1 - near) * .6) / 1.0); z = go((t - UN - i * .05) / .9) if t > UN else 0
        w.put(shield, x + sd * (u * (120 + 300 * near) * d + 2500 * z), y + e * 170 * u - 300 * z, 1 + .25 * (1 - a) + .15 * z, tr * u + 3 * sd * z, .8 + 5 * (1 - a) + 6 * np.sin(np.pi * u) + 12 * z, squash=(1 - .30 * u * d * (i % 3 == 0), 1)) if z < 1 else None
UN = B[5] - .75
w.move(army, B[2] - 1, 1e9, False)
P2 = [(520, 1700), (400, 1900), (360, 2060), (700, 2360), (1180, 2380), (1300, 2520), (1300, 2720), (1300, 2960)]; p0 = w.now(); w.trail(P2[2:], GOLD, brk - .5, brk + 1.1); p1 = w.now()
# ---- 4 all other stitches run to the left; one goes against them and becomes a sword, and the string of a bow
t = T(6) - .8; a0 = w.now(); r = np.random.default_rng(8)
for i in range(64): x, y = r.uniform(180, 2420), r.uniform(3420, 3760); x = x if not 600 < x < 2000 or y > 3580 else 180 + (x - 600) * .56 if x < 1300 else 2000 + (x - 1300) * .6; w.row([(x, y), (x - 60, y + r.uniform(-7, 7))], ('#7f97ab', '#5f7a90', '#b9a27c')[i % 3], t - .6 + i * .03, t - .5 + i * .03, 60, 5, 6)
a1 = w.now(); w.words(T, 6, (1300, 3150), 150, BONE, col2=SAND, wide=1240, t0=T(6) - .1, t1=T.L[7][0] + .5)
bl = Shape(1240, 110).poly([(0, 24), (1090, 14), (1236, 55), (1090, 96), (0, 86)], False).m; bx, by = 760, 3596; t = T(7) - .2; a2 = w.now()
w.fill(bl, (bx, by), IRON, t + .5, t + 2., .03, 6, 80, blend='#6f7a82'); w.row([(bx + 20, by + 58), (bx + 1130, by + 58)], DEEP, t + 1.8, t + 2.2, 34, 4, 5); w.fill(Shape(60, 260).poly([(12, 8), (48, 8), (56, 130), (48, 252), (12, 252), (4, 130)]).m, (bx - 62, by - 72), GOLD, t + .4, t + .9, 0, 5.6, 44, blend='#9c651f'); w.fill(rect(210, 60), (bx - 270, by + 28), LEATHER, t + .1, t + .6, 1.25, 7, 60); w.knots([(bx - 292, by + 59)], GOLD, t + .1, t + .15, 62)
bow = [(520, 4090), (800, 3960), (1120, 3945), (1300, 3985), (1480, 3945), (1800, 3960), (2080, 4090)]; w.row(bow, LEATHER, t + 1.6, t + 2.6, 30, -10, 26); w.row(bow[2:5], BRICK, t + 2.5, t + 2.8, 16, -6, 32); w.trail([(520, 4090), (1300, 4105), (2080, 4090)], GOLD, t + 2.4, t + 3.5, 8)
a3 = w.now(); w.trail(P2[-1:] + [(1240, 3010), (500, 3020), (270, 3200), (260, 3440), (440, 3654)], GOLD, T(6) - .6, T(7) + .1); a4 = w.now()
w.text('Nusaybah', (885, 3850), 104, GOLD, T(8, .1), T(8, .6)); w.text('نسيبة', (1315, 3846), 108, GOLD, T(8, .3), T(8, .8), ar=True); w.text('رضي الله عنها', (1600, 3846), 62, SAND, T(8, .7), T(8, 1.), ar=True)
# ---- 5 a spear comes fast; a gold bar lies across its way; sparks fly from two coats of iron rings
def mail(x0, y0, t0, t1, c, trim='#c0913f', k=.56, n=14, gx=23.5, gy=17.):  # a hauberk laid flat and empty: iron rings, each through its neighbours, over dark felt, brass at the hems
    S = np.zeros((1010, 1500), np.uint8); cv2.fillPoly(S, [np.int32([(618, 34), (470, 58), (352, 130), (30, 520), (6, 600), (176, 742), (236, 700), (420, 470), (438, 640), (330, 990), (1170, 990), (1062, 640), (1080, 470), (1264, 700), (1324, 742), (1494, 600), (1470, 520), (1148, 130), (1030, 58), (882, 34)])], 255); [cv2.fillPoly(S, [np.int32(q)], 0) for q in ([(618, 0), (882, 0), (850, 74), (764, 104), (757, 236), (743, 236), (736, 104), (650, 74)], [(750, 730), (782, 1010), (718, 1010)])]
    m = cv2.resize(S, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); D = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); G = []; a_ = np.linspace(0, 6.283, 10)[:-1]
    for j, y in enumerate(np.arange(12, 1010 * k - 4, gy)):
        for x in np.arange(8 + gx / 2 * (j % 2), 1500 * k, gx):
            if D[int(y), int(x)] < 4: continue
            X, Y = x / k, y / k; u = 750 - abs(X - 750); wv = np.sin(X / 47. + 1.1 * np.sin(Y / 260.)) * np.clip((Y - 330) / 500, .12, 1) if abs(X - 750) < 420 else np.sin((abs(X - 750) + Y) / 62.) * .8; f = 1 + .30 * wv + .10 * (750 - X) / 750 + r.uniform(-.06, .06); q = hexa(trim if Y > 950 or .641 * (u - 6) - .767 * (Y - 600) < 50 and u < 240 else c) * f
            G += [[x0 + x + n * np.cos(a), y0 + y + n * .84 * np.sin(a), x0 + x + n * np.cos(a + .76), y0 + y + n * .84 * np.sin(a + .76), 4.6, *np.clip(q * (1.02 - .42 * np.sin(a + .95)), 0, 255), 1.4 + .8 * (a < 3)] for a in a_]
    w.fill(cv2.dilate(m, np.ones((5, 5))), (x0, y0), '#20262d', t0, t0 + .6, 1.57, 8, 80, edge=False); w.add(G, t0 + .3, t1); w.row([(x0 + X * k, y0 + Y * k) for X, Y in ((612, 30), (648, 78), (734, 106), (742, 238), (758, 238), (766, 106), (852, 78), (888, 30))], LEATHER, t1 - .3, t1, 18, -6, 12)
b0 = w.now(); mail(1590, 4372, B[4] - .7, T(9, .7), '#77838c', '#94702f'); mail(1546, 4400, T(9, .6), T(10, .45), '#a3b0b9'); heal(np.s_[M + 4330:M + 5040, M + 1500:M + 2560], B[4] - .75, UN + 1.75); b1 = w.now()
sp = np.zeros((90, 1500), np.uint8); cv2.fillPoly(sp, [np.int32([(4, 45), (150, 14), (240, 36), (240, 54), (150, 76)])], 255, cv2.LINE_AA); cv2.rectangle(sp, (230, 36), (1494, 54), 255, -1); spear = piece(sp, '#6a7680', lambda p: (p.fill(cv2.bitwise_and(sp, np.pad(np.full((90, 236), 255, np.uint8), ((0, 0), (0, 1264)))), (0, 0), '#c3cace', 0, 1, .02, 6, 60, blend='#78838a', edge=False), p.row([(236, 45), (1490, 45)], '#6e4630', 0, 1, 34, -10, 17), p.row([(226, 45), (290, 45)], BRICK, 0, 1, 10, -3, 24)), 'silk', .3)
hit = T(11, .35); BAR = [(1230, 4310), (1424, 4560), (1520, 4860)]
def fly(t):
    if t >= UN + 1.6: return
    u = np.clip((t - T(9) - .1) / 1.5, 0, 1) ** 1.5; v = go((t - hit) / .16); back = 20 * np.exp(-max(0, t - hit) * 6) * np.sin(max(0, t - hit) * 40) * (t > hit); z = go((t - UN - .6) / 1.); w.put(spear, 2800 - 1200 * u - 116 * v + back + 1500 * z, 4560 + 5 * np.sin(t * 9) * (1 - v), 1, .012 * np.sin(t * 5) * (1 - v), 3 - 1.6 * v + 6 * z, about=(0, 45)) if u > 0 else None
w.move(fly, T(9) - .1, 1e9, False); w.trail(BAR, GOLD, T(10, .1), T(10, .85), 26); c0 = w.now(); w.row([(1392, 4556), (1428, 4562), (1470, 4552)], BRICK, hit, hit + .15, 20, -9, 30); w.add([[1428 + np.cos(a) * 40, 4560 + np.sin(a) * 40, 1428 + np.cos(a) * L, 4560 + np.sin(a) * L, 6, *hexa(BONE), 2] for i, a in enumerate(np.linspace(0, 6.28, 14)[:-1]) for L in [90 + 40 * (i % 3)]], hit, hit + .15)
for k in range(3):  # she struck him back, again and again
    t0 = T(12, .12 + .28 * k); q = [(1620 + 90 * k, 4480 + 110 * k), (1800 + 80 * k, 4560 + 100 * k), (2010 + 70 * k, 4680 + 90 * k)]; w.row(q, BRICK, t0, t0 + .16, 28, -8, 15); c = np.array(q[1]); w.add([[*(c + e * 60), *(c + e * L), 6, *hexa(BONE), 2] for a in np.linspace(0, 6.28, 14)[:-1] for e in [np.array([np.cos(a + k), np.sin(a + k)])] for L in [r.uniform(90, 170)]], t0 + .12, t0 + .3)
c1 = w.now()
# ---- 6 everything is unpicked; on the quiet cloth, a question
w.unpick(c0 - 1, c1, UN - .1, UN + .9); w.unpick(p0, p1, UN + .3, UN + 1.6); w.unpick(a3, a4, UN + 1.2, UN + 2.4); w.unpick(b0, b1, UN + .1, UN + 1.8); w.unpick(a2, a3, UN + .5, UN + 2.4); w.unpick(a0, a1, UN + .2, UN + 1.7); q0 = T(14, .35)
QM = [(1480, 2330), (1510, 2150), (1700, 2070), (1890, 2160), (1900, 2350), (1750, 2480), (1700, 2600), (1700, 2700)]; w.soft = True; w.couch(QM, GOLD, BRICK, q0, T(15, .3), 17, 2, 30); w.soft = False; w.lead(QM, GOLD, q0, T(15, .3), 12); w.knots([(1700, 2830)], GOLD, T(15, .35), T(15, .4), 64)
w.words(T, 16, (800, 2500), 112, BONE, col2=SAND, wide=1040)
# ---- 7 blue and red, side by side, tied ten times
yk = [4330 + i * 78 for i in range(10)]; L1 = [(1684, 2866), (1600, 2930), (420, 2990), (200, 3260), (220, 3760), (420, 4060), (1160, 4140), (1262, 4270)]; L2 = [(1716, 2866), (1780, 2930), (2260, 3010), (2420, 3260), (2390, 3760), (2180, 4060), (1440, 4140), (1338, 4270)]
for L_, c, s_ in ((L1, BRICK, -1), (L2, SKY, 1)): w.trail(L_, c, T(17) - .5, T(18) + .1, 15); [w.row([(1300 + s_ * 38 * (-1) ** i, y0 - 60 if i == 0 else y0 - 39), (1300, y0), (1300 - s_ * 38 * (-1) ** i, y0 + 39)], c, tk - .35, tk, 24, -8, 15) for i, (y0, tk) in enumerate(zip(yk, np.linspace(T(18, .25), T(20, .75), 10)))]
tk = np.linspace(T(18, .25), T(20, .75), 10); K0 = w.now()
for i, y in enumerate(yk): [w.row([(1300 - 40, y + e), (1300, y + e + 5), (1300 + 40, y + e)], c, tk[i] + .02, tk[i] + .14, 26, -10, 15) for e, c in ((-11, BRICK), (6, SKY))]; w.knots([(1300, y - 1)], GOLD, tk[i] + .14, tk[i] + .18, 40)
w.trail([(1300, yk[-1] + 34), (1330, 5160), (1500, 5196), (2000, 5200), (2560, 5180), (2860, 5200)], GOLD, T(21, .5), T(22, .7), 15)
w.words(T, 20, (780, 4600), 98, BONE, col2=SAND, wide=760)
w.dim = lambda t: 1.06; w.lamp(1300, 4680, 480, lambda t: .55 * go((t - T(21)) / 1.6), '#ffd08a', 1.1)
CAM = [(0, 1300, 1000, 1190, .10, .02), (T(1), 1300, 1020, 1240, .10, .01), (T(2, .4), 1290, 1050, 1260, .09, 0), (B[1] + .4, 780, 1930, 1230, .12, -.02), (T.L[3][1] + .2, 800, 1950, 1180, .10, -.01), (B[2] + .5, 1300, 2790, 2300, .14, 0), (brk, 1300, 2790, 2240, .14, 0), (T.L[5][1] + .2, 1300, 2830, 2220, .12, .01), (T(6) + .5, 1300, 3420, 1560, .10, 0), (T(8, .5), 1300, 3620, 1720, .09, -.01), (T.L[8][1], 1300, 3640, 1740, .08, 0), (T(9, .3), 1500, 4560, 1860, .12, .012), (T(12, .5), 1475, 4590, 1840, .10, 0), (UN - .1, 1465, 4580, 1860, .09, 0), (UN + 1.6, 1300, 3560, 2900, .02, 0), (T(14, .7), 1300, 3330, 2640, .03, 0), (T(15, .8), 1300, 3270, 2560, .04, 0), (T(16, .3), 1190, 2880, 2060, .07, .01), (T.L[16][1] - .1, 1210, 2930, 2100, .07, 0), (T(17, .08), 1290, 3560, 2560, .05, 0), (T.L[17][1], 1300, 3640, 2580, .05, 0), (T(18, .7), 1040, 4660, 1500, .10, .01), (T.L[20][1], 1045, 4710, 1450, .07, 0), (T(21, .4), 1085, 4745, 1500, .07, 0), (T.L[22][1], 1090, 4750, 1500, .07, 0), (T.end + 2.1, 1300, 2880, 3290, 0, 0), (TOTAL, 1300, 2880, 3330, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, BONE), t, TOTAL - 2.6)
