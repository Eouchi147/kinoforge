"""You Asked: why do millions wear two white sheets? One long table: the king and the driver, the airport, the circle, the two hills, the spring, the clean sheet.
white.py out.mp4 [from] [to] | white.py still out.jpg sec...   Times: time-white.json (white_time.py). Every object is cut from paper here; Hagar and her baby are never drawn, and nothing stands for them: a dashed line on the sand shows the way between the two hills."""
import json, math, numpy as np, cv2
import film as F
from film import *
from five import wave, fall
T = json.load(open(H / 'time-white.json')); g = T['on']; F.T, F.G, F.P = T, g, []
XS = [540 + 1500 * i for i in range(8)]; SAND, DUNE, SKYB, NIGHT = map(hx, ('#EBD2A0', '#CFA468', '#9CC3CC', '#2B3348'))

def piece(P, col, lip=6, rough=1.):  # any outline, cut with scissors: colour, white rim, fibre
    P = np.array(P, float); P = P - P.min(0) + 26; w, h = (P.max(0) + 27).astype(int); Q = []
    for a, b in zip(P, np.roll(P, -1, 0)): n = max(1, int(np.hypot(*(b - a)) / 9)); Q += [a + (b - a) * i / n + R.normal(0, rough, 2) for i in range(n)]
    a = poly(np.array(Q), w, h); o = cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * lip + 1,) * 2)) if lip else a; f = fibre(h, w)[..., None]; i = a[..., None]
    return np.dstack([np.array(WHITE, np.float32) * f * (1 - i) + np.array(col, np.float32) * f * i, o]).astype(np.float32)
def on(p, q, x, y):  # glue q on p, its middle at x, y of p's inside
    h, w = q.shape[:2]; x, y = int(x + 26 - w / 2), int(y + 26 - h / 2); y0, x0 = max(0, -y), max(0, -x); y1, x1 = min(h, p.shape[0] - y), min(w, p.shape[1] - x); q = q[y0:y1, x0:x1]; d = p[y + y0:y + y1, x + x0:x + x1]; A = q[..., 3:]
    s = cv2.GaussianBlur(q[..., 3], (0, 0), 4)[..., None]; d[..., :3] *= 1 - .22 * s * (1 - A); d[..., :3] = d[..., :3] * (1 - A) + q[..., :3] * A; return p
def box(p, x0, y0, x1, y1, col): c = p[int(y0) + 26:int(y1) + 26, int(x0) + 26:int(x1) + 26, :3]; c[:] = np.array(col, np.float32) * fibre(*c.shape[:2])[..., None]; return p
def crown(w=430):
    h = int(w * .62); X = np.linspace(0, w, 5); P = [(0, h)]
    for i, x in enumerate(X): P.append((x + (-14 if i == 0 else 14 if i == 4 else 0), 30 if i % 2 == 0 else 8)); i < 4 and P.append((x + w / 8, h * .52))
    p = piece(P + [(w, h)], GOLD, 7); box(p, 16, h - 62, w + 12, h - 48, hx('#C98A22')); [on(p, disc(17, c, 3), 40 + (w - 52) * i / 4, h - 28) for i, c in enumerate((CLAY, OLIVE, WHITE, OLIVE, CLAY))]; return p
def crownb(w=430):  # with a ball on each point
    p = cv2.copyMakeBorder(crown(w), 30, 0, 30, 30, cv2.BORDER_CONSTANT, value=0)
    for i, x in enumerate(np.linspace(0, w, 5)):
        q = disc(20, hx('#F6CF72'), 5); s = q.shape[0]; X, Y = int(30 + 26 + 14 + x + (-14 if i == 0 else 14 if i == 4 else 0) - s / 2), int(30 + 26 + (24 if i % 2 == 0 else 2) - s / 2); X, Y = max(X, 0), max(Y, 0); d = p[Y:Y + s, X:X + s]; q = q[:d.shape[0], :d.shape[1]]; A = q[..., 3:]; d[..., :3] = d[..., :3] * (1 - A) + q[..., :3] * A; d[..., 3:] = np.maximum(d[..., 3:], A)
    return p
def wheel(r): p = disc(r, INK, 5); s = p.shape[0]; cv2.circle(p, (s // 2,) * 2, int(r * .52), (*hx('#D9D3C0'), 1), -1, cv2.LINE_AA); cv2.circle(p, (s // 2,) * 2, int(r * .18), (*INK, 1), -1, cv2.LINE_AA); return p
def taxi():
    w = 520; P = [(0, 150), (14, 112), (112, 96), (178, 10), (356, 8), (424, 98), (500, 114), (520, 160), (514, 214), (4, 214)]; p = piece(P, hx('#F2B92E'), 7); gl = hx('#B9D6DA')
    for q in ([(136, 98), (188, 28), (258, 26), (258, 98)], [(276, 98), (276, 26), (346, 26), (396, 98)]): cv2.fillPoly(p, [np.int32([(x + 26, y + 26 - 8) for x, y in q])], (*gl, 1), cv2.LINE_AA)
    for i in range(24):
        for j in range(2):
            if (i + j) % 2 == 0: box(p, 20 + i * 20, 122 + j * 18, 40 + i * 20, 140 + j * 18, INK)
    cv2.line(p, (26 + 267, 40), (26 + 267, 232), (*hx('#A87A14'), 1), 3, cv2.LINE_AA); c = np.zeros((p.shape[0] + 110, p.shape[1], 4), np.float32); c[62:62 + p.shape[0]] = p
    def st(q, x, y): h_, w_ = q.shape[:2]; x, y = int(x - w_ / 2), int(y - h_ / 2); d = c[y:y + h_, x:x + w_]; q = q[:d.shape[0], :d.shape[1]]; A = q[..., 3:]; d[..., :3] = d[..., :3] * (1 - A) + q[..., :3] * A; d[..., 3:] = np.maximum(d[..., 3:], A)
    st(wheel(48), 146, 300); st(wheel(48), 424, 300); st(strip('TAXI', 44, WHITE, INK, (16, 9), .3), 292, 62); return c
def sheet(w, h):  # a length of unsewn white cloth: soft uneven folds, a woven edge, no seam
    t = np.linspace(0, 1, 40); bow = lambda k: 9 * np.sin(np.pi * t * 1.3 + k) + 5 * np.sin(np.pi * t * 4.1 + 2 * k); k = R.uniform(0, 6)
    P = list(zip(t * w, bow(k))) + list(zip(w + bow(k + 1)[1:], t[1:] * h)) + list(zip(w - t[1:] * w, h + bow(k + 2)[1:] + 6 * np.sin(t[1:] * 25))) + list(zip(bow(k + 3)[1:-1], h - t[1:-1] * h)); p = piece(P, hx('#F6F2E7'), 5, .35); H_, W_ = p.shape[:2]; y, x = np.mgrid[0:H_, 0:W_].astype(np.float32); u = x / W_ + .05 * np.sin(y / H_ * 3.1 + k) + .02 * np.sin(y / 60 + k); f = sum(a * np.sin(2 * np.pi * n * u + q + .8 * y / H_ * m) for n, a, q, m in ((1.4, .9, k, 1), (2.7, .8, 2 * k, -1.5), (4.3, .55, 3 * k, 1), (7.1, .22, k, 2))); f = np.gradient(cv2.GaussianBlur(f.astype(np.float32), (0, 0), 5), axis=1); f = np.clip(f / (np.abs(f).max() + 1e-6), -1, 1); p[..., :3] *= (1 - .17 * np.clip(-f, 0, 1) ** 1.2 + .035 * np.clip(f, 0, 1))[..., None] * np.array([1, 1, .995], np.float32)
    for q in (26, 34): cv2.polylines(p, [np.int32([(26 + 9 + a * (w - 10), 26 + h - q + 5 * math.sin(a * 3 + k)) for a in t])], False, (*hx('#D8CFB8'), 1), 3, cv2.LINE_AA)
    return p
def dress(w=330, h=640):  # a plain loose dress and its scarf, laid flat
    P = [(.36, 0), (.64, 0), (.80, .10), (1, .50), (.86, .55), (.74, .32), (.92, 1), (.08, 1), (.26, .32), (.14, .55), (0, .50), (.20, .10)]; p = piece([(a * w, b * h) for a, b in P], hx('#C9CDB0'), 7)
    for x in (.36, .5, .64): cv2.line(p, (int(26 + w * (.5 + (x - .5) * .5)), int(26 + h * .30)), (int(26 + w * (.5 + (x - .5) * 2.4)), int(20 + h)), (*hx('#AEB48F'), 1), 5, cv2.LINE_AA)
    on(p, piece([(0, 0), (150, 0), (172, 60), (110, 200), (62, 200), (-22, 60)], hx('#EFE9D8'), 5), w / 2, 92); return p
def suitcase():
    p = torn(520, 340, hx('#A8552F'), .4, 8); box(p, 66, 0, 96, 340, hx('#6E3318')); box(p, 424, 0, 454, 340, hx('#6E3318')); box(p, 72, 40, 90, 62, GOLD); box(p, 430, 40, 448, 62, GOLD); on(p, disc(48, SAGE, 5), 200, 210); on(p, strip('MAKKAH', 40, WHITE, CLAY, (14, 9), .3), 310, 130); h = piece([(0, 60), (10, 8), (40, 0), (140, 0), (170, 8), (180, 60), (150, 60), (142, 30), (38, 30), (30, 60)], INK, 5); c = np.zeros((p.shape[0] + 54, p.shape[1], 4), np.float32); y, x = 0, (c.shape[1] - h.shape[1]) // 2; c[y:y + h.shape[0], x:x + h.shape[1]] = h; d = c[54:]; A = p[..., 3:]; d[..., :3] = d[..., :3] * (1 - A) + p[..., :3] * A; d[..., 3:] = np.maximum(d[..., 3:], A); return c
def plane(): p = piece([(0, 92), (300, 0), (196, 236), (140, 150)], WHITE, 3, .6); cv2.fillPoly(p, [np.int32([(26 + 140, 26 + 150), (26 + 300, 28), (26 + 160, 26 + 196)])], (*hx('#C9C3B0'), 1), cv2.LINE_AA); cv2.line(p, (26 + 140, 26 + 150), (26 + 298, 30), (*hx('#8E8A78'), 1), 3, cv2.LINE_AA); return p
def tag(s, col): p = torn(300, 172, WHITE, .3, 5); box(p, 0, 0, 300, 58, col); cv2.circle(p, (26 + 150, 26 + 28), 11, (*LIN, 1), -1, cv2.LINE_AA); m = ink_text(s, FT(62)); h, w = m.shape; y, x = 26 + 84, 26 + (300 - w) // 2; d = p[y:y + h, x:x + w, :3]; d[:] = d * (1 - m[..., None]) + np.array(INK, np.float32) * m[..., None]; return p
_D = [disc(r, hx(c), 3) for r in (17, 19, 21) for c in ('#FBF8F0', '#F1ECDD')]
def ring(r, n, seed):  # one ring of people seen from high above: only white paper dots
    q = np.random.default_rng(seed); s = int(2 * r + 110); c = np.zeros((s, s, 4), np.float32)
    for i in range(n):
        a = 2 * math.pi * (i + q.uniform(-.25, .25)) / n; d = _D[q.integers(6)]; k = d.shape[0]; x, y = int(s / 2 + (r + q.normal(0, 5)) * math.cos(a) - k / 2), int(s / 2 + (r + q.normal(0, 5)) * math.sin(a) - k / 2); v = c[y:y + k, x:x + k]; A = d[..., 3:]; v[..., :3] = v[..., :3] * (1 - A) + d[..., :3] * A; v[..., 3:] = np.maximum(v[..., 3:], A)
    return c
def house():  # the Kaaba from above: a black square, its gold band at the edge
    p = torn(232, 206, hx('#1B1B18'), .3, 6); 
    for a, b in (((8, 8), (224, 198)), ((20, 20), (212, 186))): cv2.rectangle(p, (26 + a[0], 26 + a[1]), (26 + b[0], 26 + b[1]), (*hx('#C99A33'), 1), 3, cv2.LINE_AA)
    return p
def foot(left):  # one footprint in sand, darker than the sand around it
    h, w = 118, 60; t = np.linspace(0, 2 * np.pi, 60); sg = -1 if left else 1; a = np.maximum.reduce([poly(np.column_stack([w / 2 + 40 + cx * sg + rx * np.cos(t), 40 + cy + ry * np.sin(t)]), w + 80, h + 80) for cx, cy, rx, ry in ((0, 90, 15, 19), (5, 62, 12, 26), (0, 36, 20, 19), (-15, 9, 7.5, 9), (-3, 4, 5.5, 7), (6, 6, 5, 6.5), (14, 11, 4.6, 6), (20, 18, 4, 5))])
    return np.dstack([np.full((*a.shape, 3), 1, np.float32) * np.array(hx('#8A5E30'), np.float32), a * .92]).astype(np.float32)
def dash():  # one stroke of a route, as on a map
    a = poly(np.array([(40., 40.), (58., 42.), (57., 112.), (41., 110.)]), 98, 152)
    return np.dstack([np.full((*a.shape, 3), 1, np.float32) * np.array(hx('#8A5E30'), np.float32), a * .8]).astype(np.float32)
def hill(w, h, col, seed):
    r = np.random.default_rng(seed); x = np.linspace(0, 1, 50); y = np.sin(np.pi * x) ** .8 + .07 * np.sin(x * 14 + r.uniform(0, 6)) + .04 * np.sin(x * 31 + r.uniform(0, 6)); y = (y - y.min()) / np.ptp(y); return piece([(a * w, (1 - b) * h) for a, b in zip(x, y)] + [(w, h + 20), (0, h + 20)], col, 7, .8)
def crowd(n, w, h, seed):  # white dots, close together, walking as one
    q = np.random.default_rng(seed); c = np.zeros((h + 60, w + 60, 4), np.float32)
    pts = []
    while len(pts) < n: x, y = q.uniform(0, w), q.uniform(0, h); (2 * x / w - 1) ** 2 + (2 * y / h - 1) ** 2 < 1 and all(math.hypot(x - a, y - b) > 45 for a, b in pts) and pts.append((x, y))
    for x, y in pts: d = _D[q.integers(6)]; k = d.shape[0]; x, y = max(0, int(x + 30 - k / 2)), max(0, int(y + 30 - k / 2)); v = c[y:y + k, x:x + k]; e = d[:v.shape[0], :v.shape[1]]; A = e[..., 3:]; v[..., :3] = v[..., :3] * (1 - A) + e[..., :3] * A; v[..., 3:] = np.maximum(v[..., 3:], A)
    return c
def drop(r, col): t = np.linspace(0, 2 * np.pi, 40, endpoint=False); return piece([(r * math.sin(a) * (math.sin(a / 2) ** 1.4), -r * 1.25 * math.cos(a)) for a in t], col, 4, .4)

def build():
    L = []
    def add(k, img, x, y, *a, d=0., **q): c = XS[k]; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **q}); L.append(s); return s
    away = lambda s, t, side=1: fall(s, t, side)
    # 1. a king, a driver, the same two sheets
    add(0, torn(960, 1440, OLIVE, 1.4, 12), 540, 850, -2, d=-.10); add(0, torn(26, 1250, LIN, .8, 0), 540, 830, 1, d=-.08, lift=.2)
    away(add(0, crownb(400), 292, 640, -5, d=.05, t=g['king'], lift=2.4), g['two'] - .1, -1); away(add(0, taxi(), 798, 650, 3, .80, d=.05, t=g['taxi'], lift=2.4), g['two'], 1)
    add(0, strip('A king', 104, GOLD, INK), 292, 300, -4, d=.09, t=g['king'] + .1, lift=1.8); add(0, strip('A taxi driver', 84), 780, 312, 3, d=.09, t=g['taxi'] + .12, lift=1.8)
    for i, x in enumerate((292, 790)): add(0, sheet(350, 330), x, 640, (-2, 2)[i], d=.04, t=g['two'] + .1 * i, lift=2, how='down'); add(0, sheet(350, 420), x, 1060, (1.5, -1.5)[i], d=.06, t=g['sheets'] + .1 * i, lift=2.2, how='down')
    away(add(0, strip('Same clothes', 128, CLAY, WHITE), 540, 1430, -2, d=.10, t=g['same'], lift=2), g['no'] - .1, -1); away(add(0, strip('No stitches', 128), 540, 1430, 2, d=.10, t=g['no'], lift=2), g['why'] - .1, 1)
    add(0, strip('Why?', 330, GOLD, INK, (60, 40), .9), 540, 1330, -4, d=.16, t=g['why'], lift=3.2)
    # 2. just a man
    add(1, torn(980, 1420, SAGE, 1.4, 12), 540, 850, 3, d=-.10); add(1, strip('In front of God', 134), 540, 330, -2, d=.06, t=g['front'], lift=1.8)
    add(1, strip('a king', 230, CLAY, WHITE, (56, 34), .8), 540, 930, 2, d=.08, t=g['king2'], lift=2.2); away(add(1, crownb(520), 548, 640, 4, d=.10, t=-9, lift=3, move=lambda q: (0, 0, 1.6 * math.sin(q * 2.1), 1)), g['just'] - .05, 1); add(1, strip('is just a man.', 150, GOLD, INK), 540, 1270, -3, d=.12, t=g['just'], lift=2.4)
    # 3. the airport
    add(2, torn(980, 1480, SKYB, 1.4, 12), 540, 860, -2, d=-.10); [add(2, disc(r, WHITE, 0), x, y, d=-.07, lift=.8) for x, y, r in ((190, 420, 62), (270, 400, 84), (360, 430, 58), (800, 640, 50), (870, 620, 70), (940, 650, 46))]
    tm = g['job'] - .15; T0 = g['leave']; away(add(2, strip('Once in your life', 122, GOLD, INK), 500, 225, -3, d=.10, t=g['once'], lift=2), tm - .1, -1); away(add(2, strip('Your job title', 122, CLAY, WHITE), 520, 225, -2, d=.10, t=tm + .1, lift=2), g['men'] - .15, 1); add(2, strip('Simple clothes', 122, GOLD, INK), 540, 225, 2, d=.10, t=g['simple'] - .1, lift=2)
    away(add(2, suitcase(), 540, 1130, -3, 1.12, d=.05, t=-9, lift=2.6), tm, -1); add(2, plane(), 300, 760, -4, 1.1, d=.12, t=g['travel'] - .1, lift=4, how='left', until=tm + 2, move=lambda q: (330 * max(0, q - g['travel']) ** 1.15, -150 * max(0, q - g['travel']) ** 1.15, -3 * math.sin(q * 2), 1))
    tray = add(2, torn(880, 560, hx('#5A6157'), .4, 10), 540, 1060, 1, d=.02, t=tm + .1, how='down', lift=1.6); tg = [away(tray, g['men'] - .2, 1)]; add(2, strip('stays at the airport', 96), 540, 1470, 2, d=.12, t=g['airport'] - .5, until=g['men'], lift=2)
    for i, (n, c, x, y, r) in enumerate((('Boss', CLAY, 300, 930, -9), ('Doctor', OLIVE, 740, 950, 7), ('Driver', hx('#C48A14'), 360, 1170, 6), ('Minister', NIGHT, 740, 1180, -6))): away(add(2, tag(n, c), x, y, r, 1.15, d=.05, t=g['job'] + i * .24, lift=2), g['men'] - .25 + .05 * i, (-1) ** (i + 1))
    m = g['men']; add(2, strip('Men', 92), 290, 520, -3, d=.08, t=m); add(2, sheet(340, 330), 290, 800, -2, d=.05, t=g['sheets2'] - .35, how='down', lift=2); add(2, sheet(340, 430), 290, 1230, 1.5, d=.06, t=g['sheets2'], how='down', lift=2.2); add(2, strip('Women', 92), 780, 520, 3, d=.08, t=g['women']); add(2, dress(400, 760), 780, 1030, 1, d=.06, t=g['women'] + .1, how='down', lift=2.4)
    # 4. one colour, seen from high above
    add(3, torn(1040, 1500, hx('#D8C9A6'), 1.4, 12), 540, 860, 2, d=-.10); C = (540, 830)
    for i, (r, n) in enumerate(((205, 22), (255, 28), (306, 34), (358, 40), (411, 46), (465, 52))): add(3, ring(r, n, 40 + i), *C, 0, d=-.02 + .004 * i, t=g['million'] - .1 + .13 * i, lift=.9, how='drop', move=lambda q, v=10.5 - 1.1 * i, i=i: (0, 0, -v * (q - g['million']) + 37 * i, 1))
    add(3, house(), *C, -7, d=.03, t=-9, lift=2.6)
    away(add(3, strip('One colour', 128, CLAY, WHITE), 540, 215, -3, d=.12, t=g['colour'], lift=2.2), g['nobody'] - .1, -1); away(add(3, strip('Who is rich?', 128, GOLD, INK), 540, 215, 2, d=.12, t=g['nobody'], lift=2.2), g['wear'] - .1, 1); add(3, strip('On our last day too', 112), 540, 215, -2, d=.12, t=g['last'], lift=2.2)
    # 5. between two hills
    add(4, torn(1000, 1480, hx('#F0C27C'), 1.4, 12), 540, 860, -2, d=-.10); add(4, torn(1100, 560, SAND, 1.2, 10), 540, 1290, 1, d=-.04)
    add(4, hill(430, 400, hx('#8A6A3E'), 3), 175, 1000, 0, d=.0, t=g['walk'] - .25, how='down', lift=1.8); add(4, hill(400, 350, hx('#A37C48'), 8), 915, 1020, 0, d=.0, t=g['walk'] - .05, how='down', lift=1.8)
    s7, dt = g['seven'], max(.2, (g['whose'] - .5 - g['seven']) / 7)
    def shuttle(q): u = max(0., (q - g['walk']) / 1.0) if q < s7 else (s7 - g['walk']) / 1. + (q - s7) / dt; return 430 * math.cos(math.pi * min(u, 40) + math.pi) * .5, -26 * abs(math.sin(math.pi * u * 2.5)), 3 * math.sin(q * 9), 1
    add(4, crowd(34, 430, 260, 5), 540, 1370, 0, d=.04, t=g['walk'], lift=1, how='', move=shuttle, until=g['whose'] - .05)
    add(4, strip('Two small hills', 120), 480, 230, -3, d=.10, t=g['hills'] - .2, until=s7 - .02, lift=2)
    for i in range(7): add(4, strip(f'{i + 1}', 300, CLAY, WHITE, (56, 30), .8), 430, 660, (-1) ** i * 4, d=.12, t=s7 + i * dt, until=s7 + (i + 1) * dt + .03 if i < 6 else 1e9, lift=2.4)
    add(4, strip('times', 104), 650, 830, -4, d=.14, t=s7 + .15, lift=2); add(4, strip('Kings too', 120, GOLD, INK), 420, 230, -3, d=.10, t=g['kings'], until=g['whose'] - .05, lift=2); add(4, strip('Whose footsteps?', 124, GOLD, INK), 540, 230, 2, d=.10, t=g['whose'], lift=2.2)
    DA_ = dash()
    for i in range(6): add(4, DA_, 250 + i * 116, 1330 + 50 * math.sin(math.pi * i / 5), 90 + 26 * math.cos(math.pi * i / 5), 1.1, t=g['whose'] + .1 + .12 * i, lift=0, how='', z=700 + i)
    # 6. hers: the empty valley, the run, the water, and those who follow
    add(5, torn(1040, 1520, hx('#F3DDB0'), 1.4, 12), 540, 860, 1.5, d=-.10); add(5, torn(1120, 820, SAND, 1.2, 10), 540, 1260, -1, d=-.04)
    add(5, hill(440, 330, DUNE, 3), 170, 860, 0, d=-.02, lift=1.6); add(5, hill(410, 290, hx('#BE9459'), 8), 920, 880, 0, d=-.02, lift=1.6)
    away(add(5, strip("A mother's", 176, CLAY, WHITE, (50, 34)), 540, 240, -3, d=.12, t=g['mother'], lift=2.4), g['hagar'] - .1, -1)
    hg = add(5, strip('Hagar', 176, WHITE, INK, (50, 34)), 400, 240, -3, d=.12, t=g['hagar'], lift=2.4); ha = add(5, strip('هاجر', 104, GOLD, INK, (36, 24), ar=True), 800, 250, 3, d=.14, t=g['hagar'] + .25, lift=2.4); [away(s, g['nothing'] - .1, k) for s, k in ((hg, -1), (ha, 1))]
    path = [(230 + 620 * u, 1080 + 60 * math.sin(math.pi * u), 90) for u in np.linspace(0, 1, 9)] + [(850 - 620 * u, 1210 + 70 * math.sin(math.pi * u), -90) for u in np.linspace(0, 1, 9)] + [(230 + 620 * u, 1370 + 60 * math.sin(math.pi * u), 90) for u in np.linspace(0, 1, 9)]; n0, tw = [], []
    for i, (x, y, r) in enumerate(path):
        t0 = g['ran'] + (g['nothing'] - g['ran']) * i / 17 if i < 18 else g['kept'] + .1 + (g['rose'] - g['kept'] - .2) * (i - 18) / 8; add(5, DA_, x, y, r + (22 if r > 0 else -22) * math.cos(math.pi * (i % 9) / 8), .72, d=0, t=t0, lift=0, how='', z=720 + i)
    away(add(5, strip('Nothing.', 168, WHITE, INK, (46, 34)), 420, 240, -3, d=.12, t=g['nothing'], lift=2.4), g['kept'] - .05, -1); away(add(5, strip('She kept running', 122, CLAY, WHITE), 540, 240, 2, d=.12, t=g['kept'], lift=2.4), g['rose'] - .1, 1)
    # the spring: pool under, jet of drops, rings
    bl = [hx(c) for c in ('#3E7E93', '#5B9FB2', '#8CC3CF')]; px, py = 540, 1310; pop = lambda t0, s=1: (lambda q: (0, 0, 0, s * max(.02, spring((q - t0) / 1.1)) * (1 + .02 * math.sin(q * 3 + s * 5))))
    t = np.linspace(0, 2 * np.pi, 46, endpoint=False)
    for i, (rx, ry) in enumerate(((330, 118), (236, 80), (138, 44))): add(5, piece([(rx * math.cos(a) * (1 + .05 * math.sin(3 * a + i)), ry * math.sin(a) * (1 + .06 * math.sin(2 * a + i))) for a in t], bl[i], 8 - 2 * i), px, py, 0, d=.01, t=g['rose'] + .12 * i, how='', move=pop(g['rose'] + .12 * i), lift=.8, z=760 + i)
    rr = np.random.default_rng(9)
    for i in range(16):
        vx, vy, ph = rr.uniform(-150, 150), rr.uniform(620, 860), i / 16 * 1.05
        def jet(q, vx=vx, vy=vy, ph=ph): u = ((q - g['rose']) + ph) % 1.05; return vx * u * 1.1, -vy * u + 820 * u * u, math.degrees(math.atan2(vx, 60)) * .3, .55 + .5 * math.sin(math.pi * min(1, u / 1.05))
        add(5, drop(30 + 3 * (i % 4), bl[i % 3]), px, py - 20, 0, d=.02, t=g['rose'] + .05 * i, how='', move=jet, lift=1.2, z=780 + i)
    zz = add(5, strip('Zamzam', 168, hx('#3E7E93'), WHITE, (48, 34)), 390, 240, -3, d=.12, t=g['rose'] + .3, lift=2.4); za = add(5, strip('زمزم', 100, WHITE, INK, (36, 24), ar=True), 830, 250, 3, d=.14, t=g['rose'] + .5, lift=2.4); [away(s, g['surprise'] - .1, k) for s, k in ((zz, -1), (za, 1))]
    away(add(5, strip('still flowing today', 92), 540, 1522, 2, d=.12, t=g['today'], lift=2), g['surprise'] - .05, 1)
    away(add(5, strip('The surprise', 150, GOLD, INK), 540, 240, -3, d=.12, t=g['surprise'], lift=2.4), g['one'] - .1, -1)
    # the many, on her steps
    ww = np.random.default_rng(12)
    for i in range(54):
        row = i % 3; y = (1020, 1505, 1575)[row]; v = 175 + 12 * row; x0 = -620 - 62 * (i // 3) - 20 * row + ww.uniform(-6, 6); add(5, _D[ww.integers(6)], 540, y + ww.uniform(-9, 9), 0, 1.15, t=g['one'], how='', lift=1, z=820 + i, move=lambda q, x0=x0, v=v, i=i: (x0 + v * 1.9 * max(0, q - g['one']), -7 * abs(math.sin(q * 8 + i)), 0, 1))
    away(add(5, strip('One of the biggest', 116), 540, 205, -2, d=.12, t=g['one'], lift=2.4), g['follows'] - .05, -1); away(add(5, strip('gatherings on earth', 116), 540, 350, 2, d=.13, t=g['one'] + .45, lift=2.4), g['follows'], 1); add(5, strip('follows', 104), 330, 205, -4, d=.12, t=g['follows'], lift=2); add(5, strip('a worried mother', 138, CLAY, WHITE), 560, 365, 2, d=.14, t=g['worried'] - .25, lift=2.6)
    # 7. clean
    add(6, torn(980, 1440, hx('#F0B872'), 1.4, 12), 540, 850, -3, d=-.10); [add(6, piece([(0, 170), (112, 0), (224, 170)], hx(c), 5, .6), x, y, d=-.075 + .001 * i, lift=1.6) for i, (x, y, c) in enumerate([(130 + 164 * j, 1190, '#E7DCC0') for j in range(6)] + [(60 + 192 * j, 1290, '#F7F0DC') for j in range(6)])]; add(6, torn(1040, 300, OLIVE, 1.2, 10), 540, 1500, 1, d=-.05)
    add(6, torn(1500, 8, INK, .3, 0), 540, 610, -1.2, d=.02, lift=.6); sw = lambda k: (lambda q: (0, 0, 1.6 * math.sin(q * 1.5 + k), 1))
    for i, (x, w, h_) in enumerate(((330, 360, 560), (765, 360, 470))):
        add(6, sheet(w, h_), x, 612 + h_ / 2, 0, d=.03, t=-9, lift=2.6, move=sw(i)); [add(6, torn(20, 74, hx('#A8763A'), .3, 3), x + s * (w / 2 - 40), 616, 3 * s, d=.04, lift=1) for s in (-1, 1)]
    add(6, strip('They go home', 122), 440, 230, -3, d=.10, t=g['home'] - .15, lift=2); add(6, strip('like the day they were born', 80, GOLD, INK), 560, 390, 2, d=.12, t=g['born'] - .1, lift=2); add(6, strip('Clean.', 250, CLAY, WHITE, (64, 40), .9), 540, 1360, -4, d=.16, t=g['clean'], lift=3.2)
    # 8. the end
    add(7, torn(900, 1240, SAGE, 1.4, 12), 540, 830, -3, d=-.10); add(7, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); add(7, strip('What would', 128, GOLD, INK), 420, 470, -4, d=.08, t=g['end'], lift=2); add(7, strip('you ask?', 176, CLAY, WHITE), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(7, im, 540, 1080, 0, t=g['end'] + .8, how='drop', lift=.02)
    return L
if __name__ == '__main__': F.L = build()
def cam(t):
    a = T['cuts']; x = XS[0]
    for k, q in enumerate(a): x += (XS[k + 1] - XS[k]) * float(ease((t - q + .32) / .64))
    k = int(np.searchsorted(a, t)); s0 = ([0] + a)[k]; en = (a + [T['end']])[k]; u = (t - s0) / (en - s0); mv = sum(abs(4 * ease((t - q + .32) / .64) * (1 - ease((t - q + .32) / .64))) for q in a); return x + 12 * math.sin(t * .5), 960 - 16 * math.cos(t * .42), 1 + .045 * u - .12 * float(mv), .010 * math.sin(t * .6) + .03 * float(mv) * (-1) ** k
F.cam = cam
if __name__ == '__main__': F.main()
