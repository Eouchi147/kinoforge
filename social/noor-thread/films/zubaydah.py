"""The Thread: the road of Zubaydah. Source: UNESCO tentative list 6577 (1,300 km from Kufa to Makkah, wells, pools and places to rest, many of them at her own expense)."""
from thread import *
TOTAL = 28.; w = work = Work(2700, 5160, '#f0dfb9'); INK, RED, GOLD, BLUE, TEAL, SAND, GREEN, BROWN, NIGHT = '#27334f', '#a8452c', '#d8982f', '#2f6f9c', '#2f7f7a', '#c79a5e', '#5f7a3a', '#7a4a2a', '#1f1d22'
# ---- shapes
def camel(k, flip=False):
    a = Shape(330, 270, k, flip).poly([(62, 128), (96, 96), (128, 82), (152, 40), (176, 34), (196, 66), (226, 92), (252, 112), (262, 142), (238, 166), (190, 172), (140, 170), (92, 164), (66, 150)]); n = Shape(330, 270, k, flip).line([(246, 130), (276, 126), (288, 92), (292, 58)], 30, 19).line([(286, 56), (304, 54), (326, 62)], 23, 14).line([(289, 48), (284, 38)], 7, 4)
    l = Shape(330, 270, k, flip)
    for x, d in ((82, -6), (108, 5), (212, -5), (238, 7)): l.line([(x, 150), (x + d, 198), (x + d * .4, 252)], 19, 9).line([(x + d * .4 - 2, 256), (x + d * .4 + 8, 257)], 10)
    l.line([(66, 132), (48, 160), (50, 184)], 7, 5); return a, n, l
def put_camel(x, y, k, t0, t1, col, cloth_, flip=False, load=True):
    a, n, l = camel(k, flip); d = (t1 - t0) / 5; w.fill(l.m, (x, y), col, t0, t0 + d, 0, 4.4, 40); w.fill(a.m, (x, y), col, t0 + d, t0 + 3 * d, .5 if not flip else -.5, 5.2, 46, blend='#8a5a34'); w.fill(n.m, (x, y), col, t0 + 3 * d, t0 + 4 * d, 1.2 if not flip else -1.2 + 3.14, 4.8, 40)
    if load: b = Shape(330, 270, k, flip).poly([(116, 78), (150, 34), (178, 28), (210, 74), (206, 128), (164, 140), (120, 130)]); w.fill(b.m, (x, y), cloth_, t0 + 4 * d, t1, 1.57, 4.6, 30); w.row([(x + (p if not flip else 330 - p) * k + 4, y + q * k + 4) for p, q in ((120, 112), (164, 122), (207, 110))], GOLD, t1 - .1, t1 + .1, 8, 3, 6)
def palm(x, y, h, t0, t1, s=1):
    P = [(x, y), (x + 14 * s, y - h * .5), (x + 4 * s, y - h)]; w.row(P, BROWN, t0, t0 + .4 * (t1 - t0), 15, -5, 14); r = np.random.default_rng(int(x))
    for i, a in enumerate(np.linspace(-2.95, -.2, 8)):
        L = h * r.uniform(.42, .52); c, d = np.cos(a), np.sin(a); Q = curve([(x + 4 * s, y - h), (x + 4 * s + c * L * .5, y - h + d * L * .55 - 8), (x + 4 * s + c * L, y - h + d * L * .4 + L * .32)]); a0 = t0 + (.4 + .07 * i) * (t1 - t0); st = []; g = hexa(GREEN if i % 2 else '#7d9446')
        for j in range(3, len(Q) - 1, 3): e = Q[j] - Q[j - 1]; e /= np.linalg.norm(e); ll = L * .26 * (1 - .75 * j / len(Q)) + 6; [st.append([*Q[j], *(Q[j] + ll * (e * .55 + u * np.array([-e[1], e[0]]) * .85 + [0, .25])), 5, *(g * r.uniform(.92, 1.06)), 1.2]) for u in (-1, 1)]
        w.add(st, a0, a0 + .1 * (t1 - t0) + .1); w.row(Q, '#4d6430', a0, a0 + .1 * (t1 - t0), 12, -3, 5)
def well(x, y, r, t0, t1):
    n = int(6.283 * r * 1.22 / 11); st = []
    for i in range(n): a = 6.283 * i / n; c, d = np.cos(a), np.sin(a); st.append([x + c * r, y + d * r * .62, x + c * r * 1.32, y + d * r * .62 * 1.32 + 3, 11, *(hexa('#b98f63' if i % 2 else '#a67c52')), 1.4])
    w.add(st, t0, t0 + .45 * (t1 - t0)); m = Shape(2 * r + 8, 2 * r + 8).oval(r + 4, r * .62 + 4, r * .97, r * .60); w.fill(m.m, (x - r - 8, y - r * .62 - 8), BLUE, t0 + .4 * (t1 - t0), t1, 0, 5, 58, blend='#1d4f7d', edge=False)
    for k, q in ((.62, .0), (.30, .1)): t = np.linspace(.3, 5.6, 30) + q * 3; w.row(np.stack([x + np.cos(t) * r * k, y + np.sin(t) * r * k * .6], 1), '#cfe4ec', t1 - .2, t1 + .1, 13, 5, 4)
def house(x, y, a, h, col, t0, t1, dome=False):
    m = Shape(a + 8, h + 8).poly([(4, 4), (a, 4), (a, h), (4, h)], False); w.fill(m.m, (x, y - h), col, t0, t1 - .3 * (t1 - t0), 0, 5.6, 60)
    if dome: q = Shape(a, a * .6).poly([(8, a * .52), (a * .12, a * .26), (a * .5, 4), (a * .88, a * .26), (a - 8, a * .52)]); w.fill(q.m, (x, y - h - a * .5), GOLD, t1 - .5 * (t1 - t0), t1, .9, 5, 40)
    d = Shape(a * .3, h * .5).poly([(2, h * .5), (2, h * .16), (a * .15, 2), (a * .28, h * .16), (a * .28, h * .5)]); w.fill(d.m, (x + a * .36, y - h * .5), NIGHT, t1 - .3 * (t1 - t0), t1, 1.57, 4.4, 30)
def dunes(pts, t0, t1, n=9, step=25, tones=('#c08a4e', '#d3a463', '#e0bb82')):
    """sand: rows of running stitches that follow the crest and grow calm below it"""
    P = np.array(pts, float); m = P[:, 1].max()
    for i in range(n): Q = P.copy(); Q[:, 1] = P[:, 1] + (m - P[:, 1]) * (i / n) ** 1.2 * .9 + step * i; cut = .035 * i * (P[-1, 0] - P[0, 0]); Q = curve(Q); Q = Q[(Q[:, 0] > P[0, 0] + cut * (1 + (i % 2))) & (Q[:, 0] < P[-1, 0] - cut)]; w.row(Q[::6], tones[min(2, i * 3 // n)] if i else '#a8703a', t0 + (t1 - t0) * i / n * .8, t0 + (t1 - t0) * (.2 + i / n * .8), 21, 7 + 2.2 * i, 7 if i else 9)
def mount(x, y, a, h, seed, t0, t1, dark='#8d6f52', light='#c9a57a'):
    """a rock ridge: one dark body, and the faces the sun meets, sewn the other way"""
    r = np.random.default_rng(seed); k = 5; X = np.linspace(0, a, 2 * k + 1); env = np.sin(np.pi * np.linspace(0, 1, 2 * k + 1)) ** .7; Y = np.array([h * (1 - e * (r.uniform(.62, 1.) if i % 2 else r.uniform(.30, .55))) for i, e in enumerate(env)]); Y[0] = Y[-1] = h; X[1:-1] += r.uniform(-.18, .18, 2 * k - 1) * a / (2 * k)
    m = Shape(a + 8, h + 8).poly([*zip(X, Y), (a, h), (0, h)], False); w.fill(m.m, (x, y - h), dark, t0, t0 + .7 * (t1 - t0), 1.05, 6.4, 54, blend='#a98765')
    for i in range(1, 2 * k, 2): f = Shape(a + 8, h + 8).poly([(X[i], Y[i] + 3), (X[i - 1] + 2, Y[i - 1]), (X[i - 1] - (X[i] - X[i - 1]) * .25, min(h - 4, Y[i - 1] + (h - Y[i - 1]) * .62)), (X[i] - (X[i] - X[i - 1]) * .38, min(h - 4, Y[i] + (h - Y[i]) * .72)), (X[i] + (X[i + 1] - X[i]) * .12, Y[i] + (h - Y[i]) * .34)], False); w.fill(cv2.bitwise_and(f.m, m.m), (x, y - h), light, t0 + (.4 + .5 * i / (2 * k)) * (t1 - t0), t0 + (.5 + .5 * i / (2 * k)) * (t1 - t0), -.75, 5.6, 46, edge=False, blend='#b48e64')
def flower(x, y, r, c1, c2, t0, t1):
    for i in range(8): a = i * np.pi / 4; m = Shape(2 * r + 8, 2 * r + 8).oval(r + r * .56 * np.cos(a), r + r * .56 * np.sin(a), r * .40, r * .17, a); w.fill(m.m, (x - r, y - r), c1 if i % 2 else c2, t0 + (t1 - t0) * i / 8, t0 + (t1 - t0) * (i + 1) / 8, a + 1.57, 4.6, 40, edge=False)
    w.fill(Shape(r, r).oval(r / 2, r / 2, r * .17, r * .17).m, (x - r / 2 - 4 + 4, y - r / 2 - 4 + 4), GOLD, t1 - .1, t1, .4, 4.4, 30, edge=False)
# ---- the road: one gold thread from the first house to the last stitch
R1 = [(250, 1120), (560, 1180), (900, 1150), (1230, 1230), (1600, 1330), (1980, 1360)]; R2 = R1[-1:] + [(2300, 1520), (2260, 1800), (1850, 1930), (1400, 1990), (980, 2110)]; R3 = R2[-1:] + [(600, 2280), (520, 2600), (800, 2900), (1200, 3010), (1600, 3090)]; R4 = R3[-1:] + [(2020, 3190), (2230, 3440), (2060, 3700), (1740, 3850), (1490, 3990)]
def road(P, t0, t1): w.row(P, GOLD, t0, t1, 30, -8, 15); q = curve(P); n = np.gradient(q, axis=0); n = np.stack([-n[:, 1], n[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None]; [w.row(q[::12] + s * 24 * n[::12], '#8a6334', t0 + .1, t1 + .1, 14, 11, 6) for s in (-1, 1)]
# scene 1: Kufa, the camels leave
house(170, 1080, 230, 250, '#cf9f6a', -1, -.5, True); house(410, 1105, 170, 160, '#b57a52', -.9, -.4); palm(610, 1130, 270, -.7, -.1); 
w.text('Thirteen hundred|kilometres of desert.', (735, 330), 104, INK, .15, 2.5); w.text('ألف وثلاثمئة كيلومتر من الصحراء', (735, 590), 98, RED, 1.2, 2.9, ar=True); road(R1, .3, 3.6)
put_camel(690, 832, 1.22, .5, 1.7, '#c08a4e', RED); put_camel(1080, 920, 1.05, 1.2, 2.5, '#a9743f', TEAL); dunes([(150, 1330), (420, 1270), (760, 1360), (1100, 1450), (1420, 1500)], .2, 2.4); dunes([(1420, 1150), (1700, 1040), (2000, 1130), (2380, 1100), (2560, 1160)], 2.4, 4.2, 5)
# scene 2: at the end of it, Makkah: sun and sand
w.text('At the end of it,|Makkah.', (1980, 640), 124, INK, 4.0, 5.6); w.text('وفي آخرها مكة', (1980, 930), 112, RED, 5.0, 6.0, ar=True); road(R2, 3.6, 7.0)
s_ = []; [s_.append([2340 + np.cos(a) * 104, 330 + np.sin(a) * 104, 2340 + np.cos(a) * (176 if i % 2 else 146), 330 + np.sin(a) * (176 if i % 2 else 146), 11, *hexa(GOLD), 1.3]) for i, a in enumerate(np.linspace(0, 6.283, 33)[:-1])]; w.fill(Shape(190, 190).oval(95, 95, 90, 90).m, (2241, 231), '#e6ae45', 3.8, 4.8, .7, 5.6, 60, blend=RED); w.add(s_, 4.8, 5.4)
put_camel(1880, 1590, 1.25, 5.0, 6.8, '#b98048', GOLD, True); put_camel(1500, 1690, 1.05, 5.6, 7.4, '#a9743f', RED, True); dunes([(1500, 2150), (1860, 2060), (2220, 2140), (2550, 2100)], 4.6, 7.0, 10); dunes([(160, 1900), (420, 1820), (760, 1900), (1060, 1850)], 6.6, 8.2, 6)
# scene 3: wells, pools, palms
road(R3, 7.0, 13.2); w.text('A queen paid|for wells.', (1230, 2330), 132, INK, 7.7, 9.2); w.text('فدفعت ملكة من مالها لحفر الآبار', (1290, 2630), 92, RED, 8.6, 10.2, ar=True)
well(310, 2560, 118, 8.0, 9.6); palm(262, 2430, 280, 8.8, 10.0); palm(450, 2380, 190, 9.2, 10.4, -1); well(560, 3180, 150, 9.8, 11.4); palm(330, 3130, 310, 10.6, 11.8); palm(800, 3260, 230, 11.0, 12.2, -1); put_camel(960, 2700, 1.0, 10.2, 11.6, '#c08a4e', BLUE)
w.text('Pools, and places to rest.', (1420, 3380), 100, INK, 10.9, 12.5); w.text('وبرك، وأماكن للراحة', (1420, 3520), 98, RED, 11.8, 12.8, ar=True); house(1700, 3030, 270, 230, '#bd8653', 11.2, 12.6, True); house(1975, 3080, 170, 160, '#cf9f6a', 11.6, 12.8); well(1480, 2910, 110, 11.4, 12.8); palm(2230, 3130, 300, 12.0, 13.2); dunes([(2080, 2620), (2320, 2540), (2550, 2600)], 12.4, 13.8, 7)
# scene 4: Makkah
road(R4, 13.2, 16.6); dunes([(160, 3640), (420, 3570), (760, 3650), (1060, 3620)], 13.0, 14.8, 7); dunes([(2280, 3700), (2440, 3650), (2550, 3690)], 13.4, 15.0, 6)
mount(330, 4300, 860, 350, 3, 13.8, 15.6); mount(1700, 4300, 780, 330, 8, 14.2, 16.0)
K = Shape(340, 340).poly([(8, 8), (324, 8), (324, 328), (8, 328)], False); w.fill(K.m, (1282, 4000), NIGHT, 14.8, 16.4, 1.57, 5.6, 58); B = Shape(330, 48).poly([(4, 4), (320, 4), (320, 44), (4, 44)], False); w.fill(B.m, (1284, 4074), GOLD, 16.3, 16.9, 1.57, 4.6, 44); D = Shape(76, 140).poly([(4, 4), (68, 4), (68, 134), (4, 134)], False); w.fill(D.m, (1510, 4186), GOLD, 16.7, 17.2, 0, 4.6, 60)
for i in range(3): w.row([(300 + 40 * i, 4342 + 20 * i), (1445, 4350 + 20 * i), (2560 - 40 * i, 4342 + 20 * i)], ('#a8703a', '#d3a463', '#e0bb82')[i], 15.0, 16.4, 22, 8 + 3 * i, 7)
w.text('Her name was Zubaydah.', (1350, 4500), 112, INK, 15.4, 17.2); w.text('اسمها زبيدة', (1350, 4640), 104, RED, 16.4, 17.6, ar=True)
# and the last words, under it all
w.text('Twelve hundred years later,|people still call it her road.', (1350, 4800), 84, INK, 18.0, 20.2); w.text('وبعد ألف ومئتي عام، ما زال الناس يسمّونه درب زبيدة', (1350, 5000), 76, RED, 19.2, 20.9, ar=True)
# the frame of the whole work, sewn while the eye is elsewhere
b = 40
for t0, c, o in ((9., RED, 0), (9.4, TEAL, 74)):
    q = b + o; [w.row(P, c, t0, t0 + 6, 24, -6, 11) for P in ([(q, q), (2700 - q, q)], [(2700 - q, q), (2700 - q, 5160 - q)], [(2700 - q, 5160 - q), (q, 5160 - q)], [(q, 5160 - q), (q, q)])]
tri = []
for (x0, y0), (dx, dy), n in (((114, 77), (1, 0), 45), ((114, 5083), (1, 0), 45), ((77, 114), (0, 1), 89), ((2623, 114), (0, 1), 89)):
    for i in range(n):
        u = 27.5 + i * 55.2; c = hexa((RED, GOLD, TEAL, '#c98a3a')[i % 4]); up = 1 if i % 2 else -1
        for j in range(8): h_ = 23 * (1 - j / 8); p, r_ = u - 20 + 20 * j / 8, u + 20 - 20 * j / 8; e = up * (-20 + 40 * j / 8); tri.append([x0 + dx * p + dy * e, y0 + dy * p + dx * e, x0 + dx * r_ + dy * e, y0 + dy * r_ + dx * e, 5.4, *c, 1.2])
w.add(tri, 9.6, 18.6)
CAM = [(0, 720, 960, 1290, .16, .02), (2.8, 745, 930, 1330, .12, 0), (4.8, 1890, 1130, 1380, .13, -.02), (6.6, 1920, 1200, 1410, .10, 0), (8.0, 985, 2680, 1590, .13, .02), (10.0, 985, 2760, 1610, .10, .01), (11.6, 1430, 3180, 1500, .10, -.01), (12.8, 1450, 3240, 1500, .10, 0), (15.0, 1380, 4080, 1560, .12, .01), (17.4, 1360, 4200, 1560, .08, 0), (20.0, 1350, 4330, 1500, .05, 0), (21.0, 1350, 4330, 1500, .05, 0), (24.2, 1350, 2580, 3000, 0, 0), (27.5, 1350, 2580, 3060, 0, 0)]
BR = str(H / 'Fraunces.ttf')
def over(img, t):
    e = float(ease((t - 25.0) / 1.0))
    if e <= 0: return img
    img = cv2.GaussianBlur(img, (0, 0), .1 + 7 * e) * (1 - .62 * e); h, v = LOGO.shape[:2]; y, x = 830, (W - v) // 2; g = ((LOGO[..., 0] > 170) & (LOGO[..., 2] < 120))[..., None]; c = LOGO[..., :3] * g + np.array([248, 242, 229], f32) * (1 - g); m = LOGO[..., 3:] / 255 * e; img[y:y + h, x:x + v] = img[y:y + h, x:x + v] * (1 - m) + c * m
    f = ImageFont.truetype(BR, 48); f.set_variation_by_axes([{b'Weight': 560, b'Optical Size': 72, b'Softness': 50, b'Wonky': 0}.get(x['name'], x['default']) for x in f.get_variation_axes()]); l = Image.new('L', (W, 96)); ImageDraw.Draw(l).text((W / 2, 48), 'noorcodex.com', font=f, fill=255, anchor='mm'); m = np.array(l, f32)[..., None] / 255 * e; q = np.s_[1072:1168]; img[q] = img[q] * (1 - m) + np.array([248, 242, 229], f32) * m; return img
