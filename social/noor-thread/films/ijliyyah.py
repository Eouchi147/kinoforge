"""The Thread: al-Ijliyyah. An enormous empty page lies on night blue felt. One line is sewn near its top, and then nothing: outlines are begun and left open. The brass thread curls into an astrolabe whose net of stars slips when one line is wrong; and the last end of it carries a small rough stone round the sun, with her one word beside it."""
from thread import *
T = Talk('thread-ijliyyah', [1, 3, 4, 5, 5, 4], hold={0: 1.3, 1: .5, 2: .8, 3: 1.3, 4: 1.0, 5: 1.0}); TOTAL = round(T.end + 6.0, 2); B = T.B + [T.end]
w = work = Work(2800, 6420, '#24366a', 'felt', 'herringbone_parquet', (.40, .36, .36), '#7d90c4', '#3c5190', .15); BRASS, BRASS2, BRASS3, NIGHT, NIGHT2, BROWN, BROWN2, INK, WHITE, CREAM, RED, STONE = '#d49b35', '#f7d27a', '#9a6a1e', '#1b2a56', '#2b3f7c', '#6e4a30', '#4c3120', '#2a2333', '#fdfaf0', '#f1e8d2', '#c43c2c', '#9b958c'
rn = np.random.default_rng(71)
def poly(P): P = np.array(P, float); o = P.min(0); return Shape(*(P.max(0) - o)).poly(P - o, False).m, o - 4
def sat(P, col, t0, t1, ang=0., blend=None, th=6.4, most=64, edge=True, on=None): m, o = poly(P); (on or w).fill(m, o, col, t0, t1, ang, th, most, blend=blend, edge=edge)
def box(x, y, a, h, *k, **q): sat([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], *k, **q)
# ---- 1 the empty page and its one line
sheet = piece(rect(2240, 2860), CREAM, None, 'linen', .5); w.move(lambda t: w.put(sheet, 1400, 1580, 1, .004, 1.6), -9, -8.5, True); w.at(-8.4, lambda: np.copyto(w.bare, w.C))  # what is unpicked on the page shows the page
w.trail([(1980, 1000), (1400, 1006), (840, 1000)], BRASS, -.6, 1.7, 9); w.words(T, 0, (1400, 500), 132, INK, t0=-2.2, t1=T.L[0][1] + .1, col2=BROWN, wide=1360, k=.78)
t = T(1) - .4; r = np.random.default_rng(5)
for f in (0, 1):  # shelves of lying books grow up on both sides
    y = 3000; n = 0
    while y > 340: h = r.uniform(58, 92); a = r.uniform(196, 236); c, c2 = (('#7a4a34', '#553021'), (BROWN, BROWN2), ('#8d3b2e', '#64271d'), ('#8a6a3e', '#66491f'))[int(r.integers(4))]; X = 14 if f == 0 else 2786 - a; box(X, y - h, a, h, c, t + .06 * n, t + .06 * n + .4, 1.571, c2, 6.8, 84); w.row([(X + a * .2, y - h), (X + a * .2, y)], BRASS, t + .06 * n + .3, t + .06 * n + .5, 18, -5, 7); w.row([(X + a * .8, y - h), (X + a * .8, y)], BRASS, t + .06 * n + .3, t + .06 * n + .5, 18, -5, 7); y -= h + 6; n += 1
for i in range(3): y = 1190 + 100 * i; q = T(3) - .2 + .55 * i; w.knots([(1960, y)], BRASS3, q, q + .05, 26); w.row([(1910, y), (860 + 130 * (i % 2), y)], BROWN, q + .05, q + .5, 30, 13, 9)
# ---- 2 the sky, flat in your hand
DX, DY = 1400, 3780; t = B[2] - .5; P = lambda rad, a: (DX + rad * np.cos(a), DY + rad * np.sin(a)); an = np.linspace(0, 6.283, 400)[:-1]
w.trail([(860, 1390), (520, 1800), (560, 2700), (900, 3080), (1400, 3190)], BRASS, B[2] - 1.2, T(4) - .1, 11, True); w.fill(disc(500), (DX - 504, DY - 504), NIGHT, t, t + 1.5, .4, 7.4, 90, blend=NIGHT2, edge=False)
w.add([[*P(498, a), *P(580, a), 10, *hexa((BRASS, BRASS2, BRASS3)[i % 3]), 2.] for i, a in enumerate(an)], t + .8, t + 2.0); [w.row([P(R0, a) for a in np.linspace(0, 6.3, 70)], c, t + 1.8, t + 2.3, 22, -7, z) for R0, c, z in ((584, BRASS2, 12), (496, BRASS2, 10), (330, BRASS3, 7), (170, BRASS3, 7))]; w.add([[*P(540, a), *P(576, a), 6, *hexa(BROWN2), 2.6] for a in np.linspace(0, 6.283, 73)[:-1]], t + 2.2, t + 2.6)
sat([(DX - 70, DY - 590), (DX, DY - 680), (DX + 70, DY - 590)], BRASS, t + 1.6, t + 1.9, 0, BRASS2); w.row([(DX + 44 * np.cos(a), DY - 712 + 44 * np.sin(a)) for a in np.linspace(0, 6.4, 30)], BRASS2, t + 1.9, t + 2.2, 18, -6, 12)
Rm = np.zeros((1008, 1008), np.uint8); C0 = 504; ST = [(int(C0 + q * np.cos(a)), int(C0 + q * np.sin(a))) for a, q in zip(np.linspace(.2, 6.3, 15)[:-1] + r.uniform(-.12, .12, 14), r.uniform(200, 440, 14))]
for a0 in range(5): cv2.line(Rm, (C0, C0), (int(C0 + 462 * np.cos(a0 * 1.2566 + .3)), int(C0 + 462 * np.sin(a0 * 1.2566 + .3))), 255, 20, cv2.LINE_AA)
cv2.circle(Rm, (C0, C0), 466, 255, 26, cv2.LINE_AA); cv2.circle(Rm, (C0, C0 + 120), 270, 255, 24, cv2.LINE_AA); cv2.circle(Rm, (C0, C0), 62, 255, -1, cv2.LINE_AA)
for i, (x, y) in enumerate(ST): v = np.array([x - C0, y - C0], float); d = np.linalg.norm(v); e = v / d; n = np.array([-e[1], e[0]]); b_ = np.array([C0, C0]) + e * (d + 80 if i % 2 else max(70, d - 110)); cv2.fillPoly(Rm, [np.int32([b_ + n * 26, b_ - n * 26, (x, y)])], 255, cv2.LINE_AA)
def net(p): p.fill(Rm, (-4, -4), BRASS, 0, 1, .785, 6.4, 40, blend=BRASS2); p.knots([(x, y) for x, y in ST], WHITE, 0, 1, 34); p.knots([(C0, C0)], BRASS3, 0, 1, 60)
rete = piece(np.pad(Rm, 4), BRASS, net, bevel=.9)
def sky(t_, t=t):
    if t_ < t + 2.2: return
    a = go((t_ - t - 2.2) / .9); bad = go((t_ - T(6, .55)) / .25) * (1 - go((t_ - T.L[7][1] - .2) / .6)); th = .42 * (t_ - t - 2.2) * (1 - 0) if t_ < T(6, .55) else .42 * (T(6, .55) - t - 2.2); th += .42 * max(0, t_ - T.L[7][1] - .5); w.put(rete, DX + 74 * bad, DY + 46 * bad - 900 * (1 - a) ** 2, 1, th + .30 * bad, 2.2 + 10 * (1 - a) + 3 * bad)
w.move(sky, t + 2.2, 1e9, False); w.lamp(DX, DY, 760, lambda t_: .30 * go((t_ - T(4)) / 1) + .3 * go((t_ - T(6, .55)) / .2) * (1 - go((t_ - T.L[7][1]) / .5)), '#ffd9a0'); [w.lamp(DX, DY, 760, lambda t_: .35 * go((t_ - T(6, .55)) / .2) * (1 - go((t_ - T.L[7][1]) / .5)), '#ff7a5a')]
def plate(p):  # the finished astrolabe: it lies on the empty page while the first words are said, then slides down to the blue where it is made
    c = 594; ring = lambda r_: [(c + r_ * np.cos(v), c + r_ * np.sin(v)) for v in np.linspace(0, 6.3, 70)]; p.fill(disc(590), (0, 0), BRASS, 0, 1, .785, 7, 80, blend=BRASS3); p.fill(disc(492), (98, 98), NIGHT, 0, 1, .4, 7.2, 90, blend=NIGHT2)
    [p.row(ring(r_), c_, 0, 1, 22, -7, z) for r_, c_, z in ((582, BRASS2, 12), (494, BRASS2, 10))]; p.add([[c + 536 * np.cos(v), c + 536 * np.sin(v), c + 572 * np.cos(v), c + 572 * np.sin(v), 7, *hexa(BROWN2), 2.4] for v in np.linspace(0, 6.283, 73)[:-1]], 0, 1)
first = piece(disc(590), BRASS, plate, bevel=.9); g0 = T.L[0][1] + .15
def lies(t_): u = go((t_ - g0) / 1.0); y = 1660 + 1900 * u * u; a_ = .16 * t_ + .5 * u; w.put(first, 1400, y, .80, .10 * np.sin(t_ * .5), 3); w.put(rete, 1400, y, .80, a_, 6)
w.move(lies, -1, g0 + 1.0, False); w.lamp(1400, 1660, 620, lambda t_: .34 * (1 - go((t_ - g0) / .8)), '#ffd9a0')
# ---- 3 two names, one under the other
w.text('العجلي', (1400, 1570), 170, BROWN, T(8), T(8, .8), ar=True); w.text('العجلية', (1400, 1800), 196, BRASS, T(9, .3), T(10, .1), ar=True, w=5.4); w.text('al-Ijliyyah', (1400, 1996), 128, BRASS3, T(10, .2), T(10, .9)); w.lamp(1400, 1840, 460, lambda t: .5 * go((t - T(9, .4)) / .8) * (1 - .5 * go((t - B[4]) / 1)), '#ffe3a6')
w.trail([(1180, 1840), (1060, 1860), (960, 1850)], BRASS, T(11, .2), T(12, .7), 9)
# ---- 4 outlines, begun and left open
o0 = T(13) - .2; dash = lambda Q, a, b: w.row(Q, BRASS3, a, b, 20, 11, 8)
dash([(560, 2300), (590, 2440), (760, 2480), (930, 2440), (962, 2290)], o0, o0 + .7); dash([(560, 2300), (740, 2296)], o0 + .6, o0 + .9); dash([(540, 2500), (650, 2540), (760, 2552)], o0 + .8, o0 + 1.1)
q = T(13, .5); dash([(1270, 2540), (1270, 2330), (1300, 2240), (1400, 2200), (1490, 2236)], q, q + .8); dash([(1230, 2548), (1420, 2548)], q + .6, q + .9)
q = T(14); [dash(Q, q + .3 * i, q + .3 * i + .4) for i, Q in enumerate(([(1830, 2300), (2270, 2300)], [(1830, 2300), (1830, 2500)], [(1830, 2500), (2080, 2500)]))]; w.knots([(1866, 2334), (2236, 2334)], BRASS3, q + .8, q + 1, 18)
a = w.now(); w.text('Mariam', (2050, 2400), 104, '#8f86a0', T(15) - .1, T(15, .8)); b = w.now(); w.unpick(a, b, T(16) - .1, T(16, .9))
# ---- 5 a small world with her word
SX, SY = 1400, 5160; t = B[5] - .6; r = np.random.default_rng(12); w.knots([(x, y) for x, y in zip(r.uniform(90, 2710, 170), r.uniform(4560, 6340, 170)) if abs(np.hypot((x - SX) / 960, (y - SY) / 400) - 1) > .16 and np.hypot(x - SX, y - SY) > 230], WHITE, t, t + 2.4, 15); w.knots([(x, y) for x, y in zip(r.uniform(90, 2710, 40), r.uniform(4560, 6340, 40)) if abs(np.hypot((x - SX) / 960, (y - SY) / 400) - 1) > .16 and np.hypot(x - SX, y - SY) > 230], BRASS2, t + 1, t + 2.4, 26)
sat([(SX + 116 * np.cos(v), SY + 116 * np.sin(v)) for v in np.linspace(0, 6.283, 50)], BRASS2, t + .4, t + 1.2, 0, '#ff9d3a', 7, 80); w.add([[SX + 136 * np.cos(v), SY + 136 * np.sin(v), SX + (182 + 24 * (i % 2)) * np.cos(v), SY + (182 + 24 * (i % 2)) * np.sin(v), 9, *hexa((BRASS2, BRASS)[i % 2]), 1.6] for i, v in enumerate(np.linspace(0, 6.283, 33)[:-1])], t + 1, t + 1.5); w.lamp(SX, SY, 620, lambda t_, t=t: .8 * go((t_ - t - .8) / 1), '#ffc873')
w.trail([(960, 1850), (700, 2000), (380, 2700), (300, 3400), (330, 4200), (440, 4900), (SX - 960, SY)], BRASS, T(17, .6), T(18, .25), 11); OV = [(SX - 960 * np.cos(v), SY - 400 * np.sin(v)) for v in np.linspace(0, 6.283, 80)]; w.row(OV[::2], BRASS, T(18, .2), T(18, .9), 24, 12, 8)
sm = Shape(150, 120).poly([(14, 52), (40, 14), (92, 6), (138, 34), (144, 78), (104, 112), (48, 114), (10, 88)]).m; rock = piece(sm, STONE, lambda p: (p.fill(sm, (-4, -4), STONE, 0, 1, .6, 6, 30, blend='#6f6a66'), p.knots([(60, 50), (100, 74), (46, 84), (98, 38)], '#57534f', 0, 1, 16)), 'felt', 1.)
def world(t_): v = .30 * (t_ - T(18, .35)); w.put(rock, SX - 960 * np.cos(v), SY - 400 * np.sin(v), 1 + .12 * np.cos(v - 1.571) * 0, v * 2.2, 5) if t_ > T(18, .35) else None
w.move(world, T(18, .35), 1e9, False); w.text('العجلية', (1400, 4612), 184, BRASS2, T(19, .15), T(19, .85), ar=True, w=5.4); w.dim = lambda t_: 1 - .30 * go((t_ - B[5] + .3) / 1.6)
CAM = [(0, 1400, 860, 1660, .10, .02), (1.8, 1400, 880, 1760, .10, .01), (T.L[0][1], 1400, 1000, 2060, .08, 0), (B[1] + .8, 1400, 1120, 2700, .05, 0), (T.L[2][1], 1400, 1120, 2640, .05, 0), (T(3, .5), 1400, 1040, 1700, .08, 0), (T.L[3][1], 1400, 1060, 1640, .08, 0), (T(4) + .08, 1400, 3720, 1900, .08, 0), (T.L[5][1], 1400, 3740, 1760, .09, 0), (T(6, .6), 1440, 3740, 1680, .09, 0), (T.L[7][1] + .1, 1420, 3740, 1720, .09, 0), (T(8, .08), 1400, 1420, 1500, .09, 0), (T.L[9][1], 1400, 1530, 1360, .09, 0), (T.L[11][1], 1400, 1610, 1420, .09, 0), (T.L[12][1] + .9, 1340, 1610, 1540, .08, 0), (T(13, .4), 1240, 1840, 2020, .07, 0), (T(15), 1440, 1840, 2020, .07, 0), (T.L[17][1] - .3, 1400, 1840, 2040, .07, 0),
    (T(18, .35), 1400, 5020, 2420, .06, 0), (T.L[19][1], 1400, 5030, 2320, .06, 0), (T(20, .4), 1400, 4620, 2900, .05, 0), (T(21), 1400, 4860, 2560, .05, 0), (T.end, 1400, 4960, 2300, .06, 0), (T.end + .3, 1400, 4960, 2290, .06, 0), (T.end + 2.3, 1400, 3210, 3540, 0, 0), (TOTAL, 1400, 3210, 3600, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, WHITE if T(4) - .1 < t < T(8) - .1 or t > T(18) - .1 else INK), t, TOTAL - 2.6)
