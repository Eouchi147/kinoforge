"""The Thread: Khadijah. Wine red wool, pomegranate, pearls. The gold thread comes home shaking (zigzag), row after row it grows calm, then it counts five reasons, and at the end it finds a shell full of pearls."""
from thread import *
T = Talk('thread-khadijah', [2, 4, 3, 5, 3, 5, 2], hold={0: .3, 3: .2, 5: 2.1}); TOTAL = round(T.end + 5.7, 2); B = T.B + [T.end]
w = work = Work(2900, 6860, '#5e1e2e', 'wool', 'oak_veneer_01', (.42, .33, .27), '#c98f8a', '#a4555a', .13); PEARL, RED, GOLD, ROSE, WINE, GLOW, WOOD, DARK, STONE = '#efe5da', '#c42c3e', '#e0a53a', '#dc9a90', '#7a2438', '#ffd488', '#94593a', '#260b13', '#c9a295'
def box(a, h): return Shape(a, h).poly([(0, 0), (a, 0), (a, h), (0, h)], False).m
def arch(a, h, r=None): r = r or a / 2; u = np.linspace(np.pi, 0, 24); return Shape(a, h).poly([(0, h), *[(a / 2 + np.cos(q) * a / 2, r - np.sin(q) * r) for q in u], (a, h)], False).m
def gold(P, t0, t1, needle=True): w.soft = True; w.couch(P, GOLD, RED, t0, t1, 9, 2, 38); w.soft = False; w.lead(P, GOLD, t0, t1, 9) if needle else None
# ---- 1 the red door: it swings open on two thread hinges and the lamplight falls out
X, Y, DW, DH = 560, 640, 400, 720; op = T(0, .52); m = arch(DW, DH)
gold([(170, 20), (150, 300), (200, 530), (520, 545), (760, 562)], -3, -1.2, False)
for i, a in enumerate(np.linspace(np.pi, 0, 12)):  # stones round the arch
    for k in (0,): c, d = np.cos(a), np.sin(a); da = np.pi / 11 * .46; q = [(760 + np.cos(a + e) * r, 840 - np.sin(a + e) * r) for r, e in ((214, da), (286, da), (286, -da), (214, -da))]; q = np.array(q); o = q.min(0); w.fill(Shape(*(q.max(0) - o)).poly(q - o, False).m, o - 4, STONE if i % 2 else ROSE, -2.6 + i * .06, -2.2 + i * .06, -a + (0 if 0 else np.pi / 2), 5.4, 40, edge=False)
for i in range(7): [w.fill(box(74, 68), (x, 846 + i * 74), (STONE, ROSE)[(i + j) % 2], -2.8 + i * .1, -2.4 + i * .1, 0, 5.4, 60, edge=False) for j, x in enumerate((468, 976))]
w.fill(m, (X, Y), RED, -2.2, .15, 1.57, 5.6, 60, blend='#8f1b2e')
for i in range(1, 5): w.row([(X + i * 80 + 4, Y + (60 if i in (1, 4) else 14)), (X + i * 80 + 4, Y + DH - 4)], '#6d1322', .0, .35, 22, -4, 5)
for j, y in enumerate((900, 1080, 1260)): w.knots([(X + 44 + i * 80, y) for i in range(5)], GOLD, .15 + j * .1, .35 + j * .1, 19)
w.chain([(X + 332 + 22 * np.cos(a), 1010 + 26 * np.sin(a)) for a in np.linspace(0, 6.4, 14)], GOLD, .4, .6, 15, 4.6)
def hall(p):  # the wall of the house, a shelf with a clay lamp, a jar on the floor
    p.fill(m, (0, 0), '#8a4c30', 0, 1, 1.57, 6, 60, blend='#5a2c20', edge=False); p.fill(box(DW, 60), (0, DH - 62), '#5e3322', 0, 1, 0, 6, 50, edge=False); p.row([(150, 330), (330, 330)], '#c98f5a', 0, 1, 26, -9, 18)
    p.fill(Shape(110, 50).poly([(6, 12), (104, 6), (84, 42), (28, 42)]).m, (186, 272), '#c07a48', 0, 1, 0, 5, 40); p.fill(Shape(34, 62).poly([(17, 3), (29, 36), (17, 58), (5, 36)]).m, (268, 216), '#ffd987', 0, 1, 1.57, 4.6, 40)
    p.fill(Shape(150, 210).poly([(48, 6), (102, 6), (98, 40), (140, 100), (122, 196), (28, 196), (10, 100), (52, 40)]).m, (180, DH - 262), '#b86a3c', 0, 1, 0, 5.4, 50, blend='#7a3f28'); p.row([(196, DH - 160), (320, DH - 160)], PEARL, 0, 1, 14, 5, 6)
inside = piece(m, '#7a4028', hall, bevel=.6)
door = w.lift_off(m, (X, Y), op, inside)
def swing(t):
    a = 1.22 * go((t - op) / 1.25) + .035 * np.sin((t - op) * 5) * np.exp(-max(0, t - op - 1.2) * 2.2) * (t > op + 1.2); g = 1 + .20 * np.sin(a); x1 = X + DW * np.cos(a); c, h = Y + DH * .62, DH
    H3 = cv2.getPerspectiveTransform(np.float32([[0, 0], [DW, 0], [DW, h], [0, h]]), np.float32([[X, Y], [x1, c + (Y - c) * g], [x1, c + (Y + h - c) * g], [X, Y + h]])); w.put(door, 0, 0, H3=H3, lift=1 + 5 * np.sin(a), light=1 - .42 * np.sin(a))
w.move(swing, op, 1e9, False)
w.fill(box(560, 62), (480, 1366), STONE, -1.6, -.8, 0, 5.6, 60, blend='#96706c'); r = np.random.default_rng(3); st = []
for i in range(380): u, v = r.uniform(-1, 1), r.uniform(0, 1) ** 1.4; x = 770 + u * (150 + 210 * v); y = 1372 + v * 178; a = np.arctan2(330, u * 330); st.append((v, [x, y, x + np.cos(a) * 17, y + np.sin(a) * 17, 5.4, *(hexa('#e9ab62') * (1 - v) + hexa('#a55a32') * v) * r.uniform(.92, 1.05), 1.1]))
w.add([q for _, q in sorted(st, key=lambda e: e[0])], op + .35, op + 1.7)
w.words(T, 0, (780, 190), 96, PEARL, t0=-1.9, t1=1.5, col2=ROSE, wide=1010, k=.95)
w.dim = lambda t: 1.; w.lamp(X + DW / 2, Y + 430, 430, lambda t: .5 * go((t - op - .1) / 1.2) * (1 + .03 * np.sin(t * 9)), '#ffb765', 1.25)
# ---- 2 the thread shivers all the way home; a wool cloak comes down, and row after row it grows calm
P1 = [(1050, 1440), (1240, 1560), (1450, 1470), (1600, 1240), (1690, 1130)]; w.soft = True; w.zigzag(P1, GOLD, T(1, .1), B[1] + .3, lambda u: 27, 17, 8); w.soft = False; w.lead(P1, GOLD, T(1, .1), B[1] + .3, 9)
bx, by = 1640, 1040
cm = Shape(690, 250).poly([(8, 60), (30, 14), (90, 6), (600, 6), (664, 18), (682, 60), (684, 190), (670, 236), (610, 244), (70, 244), (18, 236), (6, 190)]).m; cloak = piece(cm, '#d9c4b2', weave='wool'); cx, cy = bx + 500, by + 40
def fall(t): u = (go((t - T(2)) / 1.0)); w.put(cloak, cx - 90 * (1 - u), cy - 620 * (1 - u) ** 1.4, 1 + .10 * (1 - u), .20 * (1 - u), 1 + 14 * (1 - u))
w.move(fall, T(2) - .05, T(2) + 1.0)
for i in range(13): y = cy - 100 + i * 16.6; A = 9.5 * (1 - i / 12) ** 1.1; t0 = T(2) + 1.05 + i * (T(4, .6) - T(2) - 1.05) / 13; (w.zigzag([(cx - 318, y), (cx, y + 1), (cx + 318, y)], (WINE, RED, ROSE)[i % 3], t0, t0 + .8, A, 13, 5.4) if A > 1.2 else w.row([(cx - 318, y), (cx, y + 1), (cx + 318, y)], (WINE, RED, ROSE)[i % 3], t0, t0 + .8, 26, 5, 5.4))
w.hem(cm, (cx - 349, cy - 129), PEARL, T(3), T(4), 14, 17, 4.6)
w.words(T, 5, (2130, 330), 106, PEARL, col2=ROSE)
# ---- 3 the thread pulls tight, and her answer stands on it
P2 = [(2650, 1190), (2760, 1420), (2700, 1660), (2440, 1700), (2100, 1700), (1500, 1700)]; gold(P2, T(5, .35), T(6, .7))
ly = w.words(T, 7, (2060, 1900), 146, PEARL, col2=GOLD, wide=1230) + 230; lab = T(7, .7)
def pearls(txt, xy, size, t0, t1, ar=False, r=12):
    """a name in pearls: beads as big as the pen stroke, along the middle of every letter"""
    f = lettering(size, ar, 500); kw = dict(direction='rtl', language='ar') if ar else {}; b = f.getbbox(txt, anchor='ls', **kw); im = Image.new('L', (b[2] - b[0] + 24, b[3] - b[1] + 24)); ImageDraw.Draw(im).text((12 - b[0], 12 - b[1]), txt, font=f, fill=255, anchor='ls', **kw); m = np.array(im); d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); mx = cv2.dilate(d, np.ones((3, 3))); Y_, X_ = np.nonzero((d >= mx - .01) & (d > 1.6)); I = np.argsort(-d[Y_, X_]); K = []
    for i in I:
        if all((X_[i] - a) ** 2 + (Y_[i] - c) ** 2 > (r * .92) ** 2 for a, c in K): K.append((X_[i], Y_[i]))
    K = sorted(K, key=lambda q: -q[0] if ar else q[0]); w.knots([(xy[0] - m.shape[1] / 2 + a, xy[1] + b[1] - 12 + c) for a, c in K], '#f4ece4', t0, t1, r, 'pearl', .2)
pearls('Khadijah', (1870, ly), 150, lab, T(8, .8)); pearls('خديجة', (2430, ly - 8), 150, lab + .5, T(8, 1.), True, 11); w.text('رضي الله عنها', (2430, ly + 120), 62, ROSE, T(8, .5), T(8, 1.), ar=True)
# ---- 4 five reasons on one line
Q = [(2350, 2980), (1450, 2980), (550, 2980), (900, 3950), (1900, 3950)]; t4 = [T(9 + i) for i in range(5)]; e4 = [T.L[9 + i][1] for i in range(5)]
gold([(1500, 1700), (1330, 1760), (1270, 2100), (1290, 2560), (1660, 2715), (2350, 2700)], T(8, .1), t4[0] + .1); gold([(2350, 2700), (1900, 2690), (1450, 2700)], t4[0] + 1.2, t4[1] + .1); gold([(1450, 2700), (1000, 2690), (550, 2700)], t4[1] + 1.2, t4[2] + .1); gold([(550, 2700), (190, 2760), (110, 3000), (130, 3420), (400, 3570), (900, 3580)], t4[2] + 1.1, t4[3] + .1); gold([(900, 3580), (1400, 3570), (1900, 3580)], t4[3] + 1.2, t4[4] + .1)
for i, (x, y) in enumerate(Q): w.words(T, 9 + i, (x, y + 268), 68, PEARL, col2=ROSE, wide=700, t0=t4[i] + .1, t1=e4[i] + .15)
x, y = Q[0]; t = t4[0] - .3  # a knot that joins many threads
for i, c in enumerate((RED, GOLD, PEARL, ROSE, '#b86a3c', RED, PEARL, GOLD)): a = i * np.pi / 4 + .2; w.row([(x + np.cos(a) * 205, y + np.sin(a) * 175), (x + np.cos(a + .35) * 110, y + np.sin(a + .35) * 95), (x + np.cos(a) * 34, y + np.sin(a) * 30)], c, t + i * .10, t + .7 + i * .10, 24, -6, 10)
for r_, c in ((46, GOLD), (28, RED)): w.row([(x + np.cos(a) * r_, y + np.sin(a) * r_ * .9) for a in np.linspace(0, 6.5, 16)], c, t + 1.3, t + 1.8, 20, -7, 14)
w.knots([(x, y)], PEARL, t + 1.8, t + 1.85, 34)
x, y = Q[1]; t = t4[1] - .35  # a heavy sack, lifted off the ground by the line itself
sm = Shape(320, 300).poly([(120, 60), (80, 90), (24, 170), (14, 240), (60, 288), (160, 294), (262, 288), (306, 236), (294, 168), (238, 90), (200, 60), (232, 14), (160, 30), (92, 12)]).m; sack = piece(cv2.dilate(sm, np.ones((5, 5))), '#8a4a34', lambda p: (p.fill(sm, (0, 0), '#b0693f', 0, 1, .9, 5.6, 46, blend='#7a3f28'), p.row([(112, 62), (160, 72), (208, 62)], GOLD, 0, 1, 18, -5, 11), p.row([(70, 190), (110, 230), (100, 270)], '#6b3422', 0, 1, 18, 6, 5), p.row([(236, 170), (222, 220), (246, 262)], '#6b3422', 0, 1, 18, 6, 5)))
def lift(t_, x=x, y=y, t=t): u = (go((t_ - t - .5) / 1.3)); a = (go((t_ - t) / .45)); yy_ = y + 40 - 78 * u + 700 * 0; w.strand(curve([(x, 2704), (x + 5 * (1 - u), (2704 + yy_ - 90) / 2), (x, yy_ - 92)]), 8, GOLD, 1 + 2 * u) if u > .02 else None; w.put(sack, x, yy_, .96 + .06 * u, .05 * np.sin(t_ * 1.7) * u, .8 + 6.5 * u) if a > .5 else None
w.move(lift, t + .1, 1e9, False); w.row([(x - 240, y + 188), (x, y + 194), (x + 240, y + 188)], ROSE, t - .3, t + .3, 24, 8, 7); w.seeds(Shape(420, 40).oval(210, 20, 190, 14).m, (x - 210, y + 196), WINE, t, t + .4, 46, 15, 5)
x, y = Q[2]; t = t4[2] - .35  # an empty bowl that fills with bread
w.fill(Shape(360, 60).oval(180, 30, 172, 26).m, (x - 184, y + 2), DARK, t, t + .4, 0, 5, 50); 
for i, (a, b, c) in enumerate(((-86, -14, .2), (0, -34, 0), (88, -14, -.2), (-44, -58, .1), (48, -60, -.1), (2, -94, 0))): w.fill(Shape(170, 110).oval(85, 55, 78, 42, c).m, (x + a - 89, y + b - 59), '#d99a52', t + .8 + i * .22, t + 1.1 + i * .22, c + .2, 5, 40, blend='#a8602f'); w.seeds(Shape(170, 110).oval(85, 50, 44, 20, c).m, (x + a - 89, y + b - 59), '#f3d9a4', t + 1.1 + i * .22, t + 1.2 + i * .22, 12, 9, 4.4)
w.fill(Shape(380, 170).poly([(6, 8), (60, 24), (190, 34), (320, 24), (374, 8), (344, 92), (270, 146), (190, 156), (110, 146), (36, 92)]).m, (x - 194, y + 20), RED, t + .1, t + .8, 0, 5.4, 56, blend='#7c1c2d'); w.chain([(x - 172, y + 62), (x, y + 88), (x + 172, y + 62)], PEARL, t + .7, t + 1.0, 24, 4.6)
x, y = Q[3]; t = t4[3] - .35  # a tray with two cups
w.fill(Shape(500, 84).oval(250, 42, 240, 36).m, (x - 254, y + 74), GOLD, t, t + .8, 0, 5.2, 60, blend='#a66a22'); w.row([(x + np.cos(a) * 205, y + 112 + np.sin(a) * 25) for a in np.linspace(0, 6.3, 40)], '#8d551c', t + .7, t + 1.0, 14, 5, 5)
for i, d in enumerate((-105, 105)):
    w.fill(Shape(150, 150).poly([(10, 10), (140, 10), (132, 70), (104, 126), (46, 126), (18, 70)]).m, (x + d - 79, y - 40), PEARL, t + .7 + i * .35, t + 1.2 + i * .35, 0, 5, 50, blend=ROSE); w.fill(Shape(150, 40).oval(75, 20, 64, 13).m, (x + d - 79, y - 50), '#5b2a1c', t + 1.1 + i * .35, t + 1.3 + i * .35, 0, 4.6, 40); w.row([(x + d - 58, y + 14), (x + d, y + 24), (x + d + 58, y + 14)], RED, t + 1.2 + i * .35, t + 1.4 + i * .35, 14, 4, 6)
    for k in (-1, 1): w.chain([(x + d + k * 18, y - 66), (x + d + k * 18 + 14, y - 104), (x + d + k * 18 - 8, y - 140), (x + d + k * 18 + 10, y - 180)], '#f7ead8', t + 1.5 + i * .3, t + 2.0 + i * .3, 19, 3.6)
x, y = Q[4]; t = t4[4] - .35  # a rope thrown down a well
n = 34; w.add([[x + np.cos(a) * 150, y + 40 + np.sin(a) * 96, x + np.cos(a) * 212, y + 44 + np.sin(a) * 140, 17, *hexa(STONE if i % 2 else ROSE), 1.6] for i, a in enumerate(np.linspace(0, 6.283, n, endpoint=False))], t, t + .7); w.fill(Shape(300, 196).oval(150, 98, 143, 91).m, (x - 154, y - 62), DARK, t + .3, t + .9, 0, 5.4, 50, edge=False)
w.row([(x + 8, 3584), (x - 12, y - 170), (x + 26, y - 80), (x + 10, y + 40), (x - 34, y + 76), (x - 10, y + 108), (x + 36, y + 86), (x + 14, y + 52)], GOLD, t + .9, t + 1.8, 22, -7, 14)
# ---- 5 the line is a street at night, two corners, and an old low table
S = [(1900, 3580), (2350, 3570), (2700, 3640), (2790, 3900), (2780, 4580), (2700, 4720), (2280, 4740), (1700, 4740), (1420, 4750), (1370, 4880), (1370, 5080)]
gold(S[:6], t4[4] + 1.6, B[4] + .5); gold(S[5:], B[4] + .5, T(14, 1) + .5); r = np.random.default_rng(6)
for (x0, y0, a, h) in ((1560, 4530, 260, 210), (1850, 4530, 200, 260), (2080, 4530, 300, 190), (2410, 4530, 260, 240), (1500, 4210, 250, 190), (1780, 4170, 290, 230), (2100, 4220, 220, 180), (2350, 4190, 290, 210), (1190, 4300, 150, 260), (1190, 4600, 150, 200)):
    y0 += 280; t = B[4] - 1.2 + r.uniform(0, 1.4); w.fill(box(a, h), (x0, y0), ('#34101a', '#3c1420', '#2d0d16')[r.integers(3)], t, t + .8, r.choice([0, 1.57]), 6, 60); q = min(a, h) * .30; w.row([(x0 + q, y0 + q), (x0 + a - q, y0 + q), (x0 + a - q, y0 + h - q), (x0 + q, y0 + h - q), (x0 + q, y0 + q)], WINE, t + .6, t + 1, 16, 6, 5); w.knots([(x0 + r.uniform(30, a - 30), y0 + r.uniform(24, h - 24))], GLOW, t + 1, t + 1.05, 15)
tx, ty = 760, 5180; t = T(15) - .3
w.fill(Shape(760, 60).poly([(10, 8), (750, 8), (720, 54), (40, 54)], False).m, (tx - 384, ty), WOOD, t, t + .8, .02, 5.6, 70, blend='#6b3d26'); [w.fill(Shape(60, 120).line([(30, 4), (30 + d, 112)], 30, 18).m, (tx + x - 34, ty + 50), WOOD, t + .5, t + .9, 0, 5.2, 30, blend='#4e2a1b') for x, d in ((-280, -8), (280, 8))]
for i, (a, b, c) in enumerate(((-210, -34, PEARL), (-60, -34, '#e4cdb0'), (-136, -92, '#d8bfa2'))): w.fill(Shape(176, 66).poly([(14, 6), (162, 6), (170, 33), (162, 60), (14, 60), (6, 33)]).m, (tx + a - 92, ty + b - 30), c, t + .7 + i * .25, t + 1.1 + i * .25, 0, 5, 60, blend='#a98468'); w.row([(tx + a + 4, ty + b - 26), (tx + a + 2, ty + b + 28)], RED, t + 1.1 + i * .25, t + 1.2 + i * .25, 14, -5, 10); w.row([(tx + a + 70 + np.cos(q) * 7 * (1 - q / 14), ty + b + 2 + np.sin(q) * 20 * (1 - q / 14)) for q in np.linspace(0, 11, 26)], '#9a7355', t + 1.1 + i * .25, t + 1.3 + i * .25, 9, 2, 4)
lamp = Shape(250, 130).poly([(20, 64), (60, 30), (120, 22), (176, 30), (240, 14), (234, 40), (196, 84), (150, 110), (90, 110), (44, 96)]).m; w.fill(lamp, (tx + 70, ty - 116), '#a47a4a', t + 1.2, t + 1.8, .1, 5, 40, blend='#5d3d22'); w.fill(Shape(80, 30).oval(40, 15, 34, 10).m, (tx + 150, ty - 104), DARK, t + 1.8, t + 1.9, 0, 4.4, 30); w.row([(tx + 88, ty - 58), (tx + 50, ty - 84), (tx + 62, ty - 30), (tx + 96, ty - 32)], '#a47a4a', t + 1.7, t + 1.9, 14, -4, 9); w.knots([(tx + 306, ty - 104)], DARK, t + 1.9, t + 1.95, 15)
gold([(1370, 5080), (1330, 5210), (1200, 5265), (1130, 5245)], T(14, 1) + .5, T(15, .8), False)
w.words(T, 16, (700, 4530), 96, PEARL, col2=ROSE, wide=960)
# ---- 6 a covered bowl; its steam turns gold and leads to a shell full of pearls
bx, by = 640, 6225; t = B[5] - .5
w.fill(Shape(470, 200).poly([(6, 10), (464, 10), (440, 104), (350, 180), (235, 194), (120, 180), (30, 104)]).m, (bx - 239, by), RED, t, t + .9, 0, 5.6, 62, blend='#6f1828'); w.chain([(bx - 214, by + 52), (bx, by + 66), (bx + 214, by + 52)], GOLD, t + .8, t + 1.2, 24, 5); w.knots([(bx - 180 + i * 40, by + 98 + 14 * (1 - ((i - 4.5) / 4.5) ** 2)) for i in range(10)], PEARL, t + .9, t + 1.2, 14)
w.fill(Shape(480, 170).poly([(8, 160), (30, 92), (120, 34), (240, 14), (360, 34), (450, 92), (472, 160)]).m, (bx - 244, by - 158), PEARL, t + .7, t + 1.5, .5, 5.4, 50, blend=ROSE); w.knots([(bx, by - 160)], GOLD, t + 1.5, t + 1.55, 40); w.row([(bx - 250, by + 6), (bx, by + 12), (bx + 250, by + 6)], WINE, t + 1.4, t + 1.6, 18, -5, 9)
for i, (d, h) in enumerate(((-120, 170), (0, 210), (120, 160))): w.chain([(bx + d + 26 * np.sin(q * 5 + i), by - 196 - q * h) for q in np.linspace(0, 1, 9)], '#f3e6dc', t + 1.5 + i * .2, t + 2.6 + i * .2, 30, 4.4, .36)
w.words(T, 19, (740, 5500), 88, PEARL, col2=ROSE, wide=1080)
hx, hy = 2060, 6480; t = T(20) - .5; gold([(bx + 10, by - 420), (bx + 120, by - 480), (bx + 330, by - 440), (1180, 6020), (1330, 6340), (1480, hy + 14), (hx, hy + 18), (hx + 560, hy + 14)], T(19, .5), t + .4)
def dots(P, t0, t1, r_=17, c='#f6eee6'): q = curve(P); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; g = np.arange(0, d[-1], r_ * 1.04); w.knots(np.stack([np.interp(g, d, q[:, 0]), np.interp(g, d, q[:, 1])], 1), c, t0, t1, r_, 'pearl', .3)
def fan(cx_, cy_, rx, ry, a0, a1, n=15): return [(cx_ + rx * np.cos(q) * (1 + .035 * np.cos((q - a0) / (a1 - a0) * n * 2 * np.pi)), cy_ - ry * np.sin(q) * (1 + .035 * np.cos((q - a0) / (a1 - a0) * n * 2 * np.pi))) for q in np.linspace(a0, a1, 90)]
def shell_(P, col, blend, t0, t1): P = np.array(P); o = P.min(0) - 6; w.fill(Shape(*(P.max(0) - o + 6)).poly(P - o, False).m, o - 4, col, t0, t1, 1.571, 6, 70, blend=blend)
dt = (T.L[21][1] - T(20)) / 10; a_ = t + .4  # an open shell, full of pearls
shell_([(hx - 120, hy - 236), *fan(hx, hy - 330, 500, 560, np.pi - .18, .18), (hx + 120, hy - 236)], '#e9b9ae', '#b87a78', a_, a_ + 1.5)
[w.row([(hx + 90 * np.cos(q), hy - 330 - 60 * np.sin(q)), (hx + 470 * np.cos(q), hy - 330 - 525 * np.sin(q))], '#f7e2d8', a_ + 1.1 + .04 * i, a_ + 1.5 + .04 * i, 26, -8, 9) for i, q in enumerate(np.linspace(np.pi - .42, .42, 9))]
shell_([(hx - 520, hy - 250), (hx - 470, hy - 150), (hx - 300, hy - 40), (hx, hy), (hx + 300, hy - 40), (hx + 470, hy - 150), (hx + 520, hy - 250), (hx + 260, hy - 196), (hx, hy - 180), (hx - 260, hy - 196)], '#d99c92', '#9c5c62', a_ + 1.2, a_ + 2.2)
rp = np.random.default_rng(8); GP = []
for _ in range(4000):
    x, y, r_ = rp.uniform(-420, 420), rp.uniform(-330, -196), rp.choice([34, 42, 50, 60])
    if (x / 430) ** 2 + ((y + 236) / 88) ** 2 < 1 and all((x - a) ** 2 + (y - b) ** 2 > ((r_ + c) * .47) ** 2 for a, b, c in GP): GP.append((x, y, r_))
for i, (x, y, r_) in enumerate(sorted(GP, key=lambda q: q[1])): w.knots([(hx + x, hy + y)], '#f6eee6', a_ + 1.9 + i * 6.5 * dt / len(GP), a_ + 1.95 + i * 6.5 * dt / len(GP), r_, 'pearl', 0)
dots([(hx - 560, hy - 60), (hx - 420, hy + 60), (hx - 160, hy + 104), (hx, hy + 110), (hx + 160, hy + 104), (hx + 420, hy + 60), (hx + 560, hy - 60)], a_ + 5.5 * dt, a_ + 8.5 * dt, 24)
w.lamp(1950, 4740, 700, lambda t: .28 * go((t - B[4]) / 1.5), '#ffb765', .5)
# ---- the whole cloth: the needle comes home to the red door
def home(t): e = go((t - T(22) - .5) / 2.2); q = np.array([1500 - 640 * e, 1850 - 660 * e]) + [0, -150 * np.sin(np.pi * e)]; w.strand(curve([q + [190 * (1 - e) + 178, 250], q + [250, 140], q + [161, 92]]), 9, GOLD, 2); w.needle(q, -2.62, 330, 22, 6 * (1 - e) + 2)
w.move(home, T(22), 1e9, False); E = T(22)
CAM = [(0, 768, 1000, 1210, .10, .015), (op + 1.5, 775, 1030, 1270, .10, 0), (T.L[1][1], 800, 1040, 1270, .08, 0), (T(2) + .5, 2120, 1090, 1240, .14, -.02), (T(3, .6), 2150, 1110, 1130, .12, -.01), (T(5, .1), 2130, 1000, 1240, .08, .01), (T.L[5][1], 2125, 1000, 1250, .08, .01), (T(6, .8), 2070, 2150, 1500, .08, .01), (T(8, .4), 2060, 2230, 1440, .06, 0), (T.L[8][1] - .2, 2060, 2235, 1440, .06, 0)]
for i, (x, y) in enumerate(Q): y += 370 if i < 3 else 300; CAM += [(t4[i] + .55, x, y + 50, 980, .08, .012 * (-1) ** i), (e4[i] - .1, x, y + 62, 945, .06, .004)]
CAM += [(T(14, .4), 2200, 4720, 1500, .10, 0), (T(15, .5), 740, 4900, 1300, .10, .01), (T.L[16][1], 720, 4920, 1240, .07, 0), (T(17, .2), 725, 5953, 1395, .08, -.01), (T(19), 745, 5953, 1385, .08, 0), (T.L[19][1], 755, 5952, 1378, .07, 0), (T(20, .9), 2020, 6060, 1430, .06, .01), (T.L[21][1] + .2, 2060, 6090, 1400, .05, 0), (E - 1.3, 1450, 3500, 3500, .02, 0), (E - .95, 1450, 3400, 3480, .02, 0), (E + .15, 790, 1180, 1340, .08, .01), (T.end + .2, 775, 1190, 1240, .10, .012), (T.end + 2.1, 1450, 3430, 3960, 0, 0), (TOTAL, 1450, 3430, 4010, 0, 0)]
def over(img, t): return ending(subtitle(img, t, T, PEARL), t, TOTAL - 2.6)
