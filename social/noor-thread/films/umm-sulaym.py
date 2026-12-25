"""The Thread: Umm Sulaym. Pale sage silk. A heavy gold bracelet is sewn, and then the needle pulls the whole of it out again in one long thread. The thread makes an empty box, one green seed goes in, and in the end a garden grows out of it over the whole cloth."""
from thread import *
T = Talk('thread-umm-sulaym', [3, 3, 5, 4, 3, 4], hold={0: 1.4, 2: .3, 3: .8, 4: .5, 5: 1.0}); TOTAL = round(T.end + 6.1, 2); B = T.B + [T.end]
w = work = Work(2800, 5000, '#c9cda6', 'silk', 'marble_01', (.70, .66, .58), '#7f8a5a', '#a9ad82', .22); GOLD, GOLD2, BROWN, OLIVE, LEAF, ROSE, CREAM, DARK, BLUE, LEATHER = '#e0a02f', '#f3c767', '#5a3420', '#4c5a26', '#6f8f45', '#9c3b48', '#f5efdc', '#2a1f18', '#2f7fae', '#9a5f38'
rn = np.random.default_rng(8)
# ---- 1 the bracelet, and how it is refused
bx, by = 1400, 1010; ea = lambda a, k=0.: np.array([bx + (430 + k) * np.cos(a), by + (330 + k * .82) * np.sin(a)]); A = np.linspace(-np.pi / 2, 1.5 * np.pi, 560); st = []; g, g2 = hexa(GOLD), hexa('#b97716')
for i, a in enumerate(A):
    k = .5 + .5 * np.sin(a * 22); st += [[*ea(a, -52), *ea(a + .02, 52), 8.4, *(g * (1 - .3 * k) + g2 * .3 * k) * rn.uniform(.95, 1.05), 1.4]]
    if i % 2 == 0: st += [[*ea(a - .02, q), *ea(a + .035, q + z), 10, *hexa(GOLD2) * rn.uniform(.96, 1.04), 2.3] for q, z in ((-52, 8), (-52, -6), (52, -8), (52, 6))]
    if i % 14 == 7: st += [[*(ea(a, 0) + [0, 0]), 0, 0, 34, *hexa((ROSE, '#2f7f6a')[(i // 14) % 2]), -2.]] + [[*ea(a + .035 * np.cos(u) * 1.0, 24 * np.sin(u)), 0, 0, 9, *hexa(GOLD2), -1.] for u in np.linspace(0, 6.283, 9)[:-1]]
b0 = w.now(); w.add(st, -4.2, 1.1); b1 = w.now(); p0, p1 = T(2) - .1, T.L[2][1] + .7; w.unpick(b0, b1, p0, p1)
w.words(T, 0, (1400, 270), 112, OLIVE, t0=-1.8, t1=1.7, col2=BROWN, wide=1140); w.lamp(1240, 760, 260, lambda t: .55 * np.exp(-((t - 1.5) / .35) ** 2), '#fff0c0')
# ---- 2 the thread that was pulled out makes an empty box
FR, IN, LID = [(1050, 2090), (1750, 2090), (1722, 2440), (1078, 2440)], [(1050, 2090), (1750, 2090), (1664, 1950), (1136, 1950)], [(1136, 1950), (1664, 1950), (1720, 1700), (1080, 1700)]
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
OUT = (lambda P: np.concatenate([np.linspace(a, b, int(np.hypot(*(b - a)) / 7), endpoint=False) for a, b in zip(P[:-1], P[1:])]))(np.array([(1136, 1950), (1080, 1700), (1720, 1700), (1664, 1950), (1750, 2090), (1722, 2440), (1078, 2440), (1050, 2090), (1136, 1950), (1664, 1950)], float)); wv = np.c_[np.sin(np.arange(len(OUT)) / 31.), np.cos(np.arange(len(OUT)) / 27.)] * 9; ln = np.r_[0, np.cumsum(np.hypot(*np.diff(OUT, axis=0).T))]; by_ = lambda f: OUT[:max(2, np.searchsorted(ln, f * ln[-1]))]
def pulled(t):  # the loose thread: from the place where the bracelet still is, down to the box it is drawing
    u = np.clip((t - p0) / (p1 - p0), 0, 1); a = A[int((1 - u) * 559)]; f = go((t - p0 - .5) / (p1 - p0 - .2)); q = by_(max(f, .012)); k = 1 - go((t - T(3, .5)) / 1.2); P = q + wv[:len(q)] * (.03 + .97 * k); s0 = ea(a, 0); tip = P[-1]
    if u < 1: m = (s0 + P[0]) / 2; w.strand(curve([s0, s0 + [30, 60], m + [90 * np.sin(t * 2.2), 30], m + [-70, 130], P[0]]), 9, GOLD, 2.4)
    w.strand(P, 11, GOLD, 1.2)
    if f < 1: e = P[-1] - P[max(0, len(P) - 12)]; an = np.arctan2(e[1], e[0]); w.needle(tip + 190 * np.array([np.cos(an), np.sin(an)]), an, 190, 13, 3)
w.move(pulled, p0, 1e9, False); m, o = poly(FR); tb = T(3) - .1; w.fill(m, o, BROWN, tb, tb + 1.3, 0, 6.4, 66, blend='#3c2214'); m, o = poly(LID); w.fill(m, o, BROWN, tb + .3, tb + 1.3, 0, 6.4, 66, blend='#6e4329'); m, o = poly([(1160, 1936), (1640, 1936), (1686, 1722), (1114, 1722)]); w.fill(m, o, ROSE, tb + 1.5, tb + 2.2, .8, 6, 40, blend='#6f2632'); m, o = poly(IN); w.fill(m, o, '#6f2632', tb + 1.5, tb + 2.1, 0, 6, 46, blend='#8e3340')
SEA = np.zeros((760, 2500), np.uint8); r = np.random.default_rng(3)  # chalk: coins and rings that nobody has asked for
for x, y, z in ((460, 520, 74), (610, 560, 74), (530, 420, 74), (770, 500, 70), (1750, 540, 74), (1910, 500, 74), (2050, 560, 74), (1970, 380, 70), (390, 360, 66)): cv2.ellipse(SEA, (x, y), (z, int(z * .62)), 0, 0, 360, 255, 7, cv2.LINE_AA); cv2.ellipse(SEA, (x, y + 16), (z, int(z * .62)), 0, 10, 170, 255, 5, cv2.LINE_AA); cv2.ellipse(SEA, (x, y), (int(z * .62), int(z * .36)), 0, 0, 360, 200, 4, cv2.LINE_AA)
for x, y in ((690, 260), (1790, 260)): cv2.ellipse(SEA, (x, y), (92, 92), 0, 0, 360, 255, 8, cv2.LINE_AA); cv2.ellipse(SEA, (x, y), (74, 74), 0, 0, 360, 255, 5, cv2.LINE_AA); cv2.polylines(SEA, [np.int32([(x - 38, y - 94), (x, y - 160), (x + 38, y - 94), (x, y - 74), (x - 38, y - 94)])], False, 255, 6, cv2.LINE_AA); cv2.line(SEA, (x, y - 160), (x, y - 74), 255, 4, cv2.LINE_AA)
grit = cv2.GaussianBlur(r.standard_normal(SEA.shape).astype(f32), (0, 0), 1.1); SEA = SEA.astype(f32) / 255 * np.clip(.62 + grit * 1.5, 0, 1); CH = np.full((*SEA.shape, 3), 250, f32)
def chalk(t):
    k = (t - T(3, .4)) / (T(5) - T(3, .4)); e = go((t - T(6) + .3) / 1.0); a = SEA * np.clip((k * 3000 - np.abs(np.arange(2500) - 1250)[None][:, ::1] * 1.0 + 0) / 300, 0, 1)
    if e > 0: a = cv2.GaussianBlur(a, (0, 0), sigmaX=1 + 60 * e, sigmaY=1 + 6 * e) * (1 - e) * (1 + 1.2 * e)
    w.put((CH, np.clip(a * .92, 0, 1).astype(f32)), 1400 + 130 * e, 2080, 1, 0, 0, shade=0) if k > 0 and e < 1 else None
w.move(chalk, T(3, .3), T(6) + .8, False)
# ---- 3 one green seed
w.words(T, 7, (1400, 1452), 112, OLIVE, col2=BROWN, wide=1100, k=.72); sx, sy = 1400, 2024; w.live.append((T(6), T(8), lambda t: (lambda u, v: (w.strand(curve([(1664, 1950), (1700, 1840 - 40 * u), (1540, 1800), (sx + 6, 1870), (sx, sy - 10 - 260 * (1 - u) - 120 * v)]), 8, GOLD, 3), w.needle(np.array([sx, sy + 6 - 260 * (1 - u) - 120 * v]), np.pi / 2, 170, 12, 3)))(go((t - T(6)) / 1.2), go((t - T(7, .6)) / .6))))
w.knots([(sx, sy)], LEAF, T(7) - .1, T(7), 46); w.text('Umm Sulaym', (1400, 2262), 100, GOLD2, T(8), T(8, 1)); w.text('أم سليم', (1310, 2396), 104, GOLD2, T(8, .4), T(9), ar=True); w.text('رضي الله عنها', (1590, 2390), 50, CREAM, T(8, .8), T(9, .5), ar=True)
sp = T(9); w.row([(sx, sy - 16), (sx + 8, sy - 80), (sx - 4, sy - 150)], LEAF, sp, sp + .5, 16, -6, 11); w.leaf(sx + 2, sy - 90, -.5, 92, LEAF, sp + .4, sp + .9, blend='#a3b862'); w.leaf(sx + 2, sy - 104, -2.7, 96, '#5d8040', sp + .6, sp + 1.1, blend='#94ad58'); w.leaf(sx - 4, sy - 146, -1.5, 80, '#7d9c4b', sp + .9, sp + 1.4, blend='#b4c470')
# ---- 4 the seed opens and is a shield; five arrows stop in it
cx, cy, R = 1400, 3560, 520; D = disc(R); o_ = R + 4; ang = np.linspace(0, 6.283, 700); rng_ = np.random.default_rng(5)
def hide(p):
    for k0, k1, c, c2 in ((R * .80, R - 8, '#7a4526', '#8f5733'), (R * .52, R * .80, LEATHER, '#ad7145'), (R * .24, R * .52, '#7a4526', '#8f5733')): p.add([[o_ + np.cos(a) * k0, o_ + np.sin(a) * k0, o_ + np.cos(a + .02) * k1, o_ + np.sin(a + .02) * k1, 7.6 * k1 / R + 2, *(hexa(c) if i % 2 else hexa(c2)), 1.2] for i, a in enumerate(ang[::1 if k1 > 380 else 2])], 0, 1)
    for k, c, v in ((R - 10, DARK, 22), (R * .80, GOLD, 12), (R * .52, GOLD, 12)): p.row([(o_ + np.cos(a) * k, o_ + np.sin(a) * k) for a in np.linspace(0, 6.3, 90)], c, 0, 1, 26, -9, v)
    p.knots([(o_ + np.cos(a) * R * .66, o_ + np.sin(a) * R * .66) for a in np.linspace(0, 6.283, 13)[:-1]], GOLD2, 0, 1, 34); p.knots([(o_ + np.cos(a) * k, o_ + np.sin(a) * k) for k, n in ((98, 22), (76, 17), (54, 12), (32, 7), (0.1, 1)) for a in np.linspace(0, 6.283, n + 1)[:-1]], GOLD, 0, 1, 25)
shield = piece(D, '#7a4526', hide, bevel=1.); tg = T(11) - .2; HITS = [T(12, .30), T(12, .62), T(13, .2), T(13, .75), T(14, .25), T(14, .48), T(14, .66)]; AIM = [(-150, -190, .95), (210, -90, 2.35), (-60, 170, .55), (290, 190, 2.6), (-300, 60, .75), (70, -300, 1.9), (120, 60, 1.25)]
am = np.zeros((90, 560), np.uint8); cv2.rectangle(am, (0, 39), (520, 51), 255, -1); [cv2.fillPoly(am, [np.int32([(20 + 34 * i, 45), (0 + 34 * i, 45 + s_ * 36), (24 + 34 * i, 45 + s_ * 36), (56 + 34 * i, 45)])], 255, cv2.LINE_AA) for i in range(4) for s_ in (-1, 1)]
arrow = piece(am, '#8d8f8c', lambda p: (p.row([(0, 45), (520, 45)], '#5d4030', 0, 1, 30, -9, 12), [p.row([(8 + 17 * i + 26, 45), (8 + 17 * i, 45 + s_ * 34)], ('#a9adab', '#d9dcd8')[i % 2], 0, 1, 40, -4, 8) for i in range(8) for s_ in (-1, 1)]), 'silk', .3)
def seedling(t):
    v = go((t - tg) / 1.3); f = go((t - B[4] + .5) / 1.5); sq = abs(np.cos(np.pi * f)); jolt = sum(.030 * np.exp(-(t - h) * 9) * np.sin((t - h) * 50) for h in HITS if t > h); G = np.array([[1, 0, sx + (cx - sx) * v], [0, 1, sy + (cy - sy) * v - 160 * np.sin(np.pi * v)], [0, 0, 1.]]) @ np.diag([max(.004, (.05 + .95 * v) * sq), .05 + .95 * v, 1]) @ np.array([[np.cos(jolt), -np.sin(jolt), 0], [np.sin(jolt), np.cos(jolt), 0], [0, 0, 1.]])
    if f < .5:
        w.put(shield, 0, 0, H3=G @ np.array([[1, 0, -o_], [0, 1, -o_], [0, 0, 1.]]), lift=1.6 + 10 * np.sin(np.pi * v) + 8 * f, light=1 - .3 * f)
        for h, (x, y, a) in zip(HITS, AIM):
            u = (t - h + .22) / .22
            if u <= 0: continue
            u = min(u, 1); q = np.array([[np.cos(a), -np.sin(a), x - np.cos(a) * 1500 * (1 - u)], [np.sin(a), np.cos(a), y - np.sin(a) * 1500 * (1 - u)], [0, 0, 1.]]) @ np.diag([1 - .10 * (u >= 1), 1, 1.]) @ np.array([[1, 0, -505], [0, 1, -45], [0, 0, 1.]]); w.put(arrow, 0, 0, H3=G @ q, lift=2.5 + 5 * (1 - u))
    else: w.put(plan, 0, 0, H3=G @ np.array([[1, 0, -o_], [0, 1, -o_], [0, 0, 1.]]), lift=1.4 + 8 * (1 - f) * 2, light=1 - .3 * (1 - f) * 2)
# ---- 5 turned over, it is a garden seen from above
def star(p, x, y, r_, seed):  # a palm from above
    g = np.random.default_rng(seed); n = 11
    for i in range(n):
        a = i * 6.283 / n + g.uniform(-.12, .12); L = r_ * g.uniform(.86, 1.08); c, d = np.cos(a), np.sin(a); col = hexa(('#4f7a34', '#6b9440', '#3f6a30')[i % 3]); p.add([[x + c * L * u, y + d * L * u, x + c * L * (u + .16) - k * d * L * .20 * (1 - u * .7), y + d * L * (u + .16) + k * c * L * .20 * (1 - u * .7), 5.4, *(col * g.uniform(.9, 1.1)), 1.5] for u in np.linspace(.08, .92, 13) for k in (-1, 1)], 0, 1)
    p.knots([(x + 11 * np.cos(j * 1.57), y + 11 * np.sin(j * 1.57)) for j in range(4)], '#a35a2a', 0, 1, 17)
def garden(p):
    p.fill(D, (0, 0), '#93a85c', 0, 1, .4, 7, 60, edge=False, blend='#7c9550'); p.beads([(o_ + np.cos(a) * (R - 26), o_ + np.sin(a) * (R - 26)) for a in np.linspace(.24, 6.04, 90)], '#3f6a30', 0, 1, 40, 'knot', .74); p.beads([(o_ + np.cos(a) * (R - 52), o_ + np.sin(a) * (R - 52)) for a in np.linspace(.26, 6.02, 90)], '#5f8a3c', 0, 1, 26, 'knot', .8)
    for a in (0, 1.571, 3.1416, 4.712): c, d = np.cos(a), np.sin(a); [p.row([(o_ + c * 130 - d * k, o_ + d * 130 + c * k), (o_ + c * (R - 70 + 60 * (a == 0)) - d * k, o_ + d * (R - 70) + c * k)], '#d9c08a', 0, 1, 30, -9, 15) for k in (-20, -7, 7, 20)]
    p.fill(disc(92), (o_ - 96, o_ - 96), BLUE, 0, 1, 0, 6, 50, edge=False, blend='#4aa0cc'); p.add([[o_ + np.cos(a) * 92, o_ + np.sin(a) * 92, o_ + np.cos(a) * 130, o_ + np.sin(a) * 130, 14, *hexa(('#cbb79a', '#a8937a')[i % 2]), 1.6] for i, a in enumerate(np.linspace(0, 6.283, 41)[:-1])], 0, 1); p.row([(o_ + np.cos(a) * 52, o_ + np.sin(a) * 52) for a in np.linspace(.4, 4.6, 16)], '#bfe3f0', 0, 1, 14, 6, 5)
    [star(p, o_ + x, o_ + y, r_, i) for i, (x, y, r_) in enumerate(((-190, -190, 118), (190, -200, 112), (-210, 190, 116), (200, 200, 120), (-330, -80, 86), (-80, -340, 88), (90, -350, 80), (-90, 345, 88), (100, 350, 84), (-335, 90, 80), (330, -110, 78), (320, 120, 78)))]
plan = piece(D, '#7f9650', garden, bevel=.8); w.move(seedling, tg, 1e9, False)
dl = piece(rect(120, 40), BROWN, lambda p: p.fill(rect(120, 40), (0, 0), '#7a4a2c', 0, 1, 0, 6, 60, blend='#4d2c1a'), bevel=.4); go_t = T(17) - .1
def gate(t): v = go((t - B[4] - .2) / .6); u = go((t - go_t) / 1.1); [w.put(dl, cx + R - 26, cy + s_ * 122, v, s_ * (-1.571 + 1.9 * u), 2 + 2 * u, about=(4, 20)) for s_ in (-1, 1)] if v > .1 else None
w.move(gate, B[4] + .2, 1e9, False)
RIV = [(2060, 3566), (2330, 3650), (2520, 3900), (2560, 4300), (2400, 4640), (1900, 4790), (1200, 4730), (600, 4800), (240, 4900)]; w.trail([(cx + R - 6, cy), *RIV], GOLD, go_t + .7, T(19), 15); w.row(curve([(cx + R - 6, cy + 24), *[(x - 14, y + 26) for x, y in RIV]])[::8], BLUE, go_t + .9, T(19, .3), 26, 10, 7)
# ---- 6 out of the box, over the whole cloth
V = T(18); W_ = T.end - V
for i, (P, a, b, L_, bud) in enumerate((([(1396, 1880), (1330, 1740), (1100, 1630), (800, 1660), (560, 1860), (380, 1800), (300, 1600), (180, 1500)], 0, .45, 92, CREAM), ([(1404, 1880), (1480, 1730), (1720, 1620), (2010, 1660), (2240, 1860), (2430, 1790), (2500, 1590), (2640, 1480)], .02, .47, 92, ROSE), ([(700, 1740), (620, 2020), (800, 2230), (760, 2520), (520, 2640), (420, 2900), (560, 3140)], .22, .66, 90, ROSE), ([(2100, 1730), (2200, 2010), (2000, 2220), (2060, 2510), (2290, 2630), (2400, 2900), (2260, 3140)], .24, .68, 90, CREAM), ([(420, 2880), (220, 3100), (260, 3500), (440, 3760), (300, 4100), (200, 4300)], .5, .84, 86, CREAM), ([(2390, 2880), (2600, 3080), (2620, 3420), (2660, 3700)], .52, .80, 84, ROSE), ([(300, 1620), (170, 1300), (260, 960), (420, 760), (300, 480), (420, 240)], .36, .80, 84, ROSE), ([(2500, 1610), (2640, 1300), (2540, 960), (2380, 760), (2500, 480), (2380, 240)], .38, .82, 84, CREAM), ([(760, 2500), (980, 2660), (1300, 2620), (1560, 2700), (1860, 2640), (2060, 2520)], .5, .82, 76, ROSE), ([(2560, 4300), (2690, 4480), (2650, 4740), (2440, 4880)], .62, .92, 80, CREAM), ([(600, 4800), (330, 4680), (180, 4520)], .62, .85, 78, ROSE))): w.vine(P, V + a * W_, V + b * W_, L=L_, bud=bud, seed=i + 2)
CAM = [(0, 1400, 960, 1290, .12, .02), (1.6, 1400, 960, 1340, .11, .01), (T(2), 1400, 970, 1380, .10, 0), (p0 + .1, 1400, 1300, 1760, .09, 0), (p0 + 1.2, 1400, 1600, 2030, .07, 0), (p1, 1400, 1640, 2040, .07, 0), (T(3, .6), 1400, 1960, 1960, .08, -.01), (T.L[5][1], 1400, 1980, 2040, .07, 0), (T(6, .7), 1400, 2010, 1420, .10, .01), (T(8), 1400, 2040, 1370, .09, 0), (T.L[10][1], 1400, 2010, 1250, .08, .01), (tg + 1.1, 1400, 3500, 1700, .11, 0), (T.L[14][1], 1400, 3510, 1600, .10, 0), (B[4] + .6, 1400, 3540, 1560, .08, 0), (T(16), 1400, 3560, 1480, .08, .01), (T.L[17][1], 1500, 3560, 1620, .08, 0), (T(18, .5), 1400, 3130, 2460, .05, 0), (T(20), 1400, 3160, 2580, .03, 0), (T.L[21][1], 1400, 3170, 2620, .02, 0), (T.end + 2.0, 1400, 2500, 3060, 0, 0), (TOTAL, 1400, 2500, 3100, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, '#2b3014'), t, TOTAL - 2.6, True)
