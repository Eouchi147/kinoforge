@art
def b_earth():  # the drawing of his idea, many times: a circle, a hill, a line that touches
    c = C(); [c.circ((768, 2450), r, 255 if i % 3 == 0 else 120, 2.4 if i % 3 == 0 else 1.2) for i, r in enumerate(range(1000, 2500, 74))]; [c.line([P((768, 2450), 1000, a), P((768, 2450), 2450, a)], 110, 1.1) for a in np.linspace(-2.4, -.74, 34)]
    for k, r in enumerate((1148, 1444, 1740, 2036)):
        for a in (-1.95 + .11 * k, -1.35 + .07 * k): h = r + 74; g = math.acos(r / h); c.line([P((768, 2450), h, a), P((768, 2450), r, a + g)], 255, 2.6); c.line([P((768, 2450), h, a), P((768, 2450), r, a - g)], 255, 2.6)
    return c
@art
def g_land():  # a plain seen from above: fields and paths run to one line
    c = C(1600, 700); q = np.random.default_rng(4); v = [700 * t ** 2.2 for t in np.linspace(0, 1, 17)]; X = [np.linspace(-1.9, 1.9, 27) + 0 * j for j in range(17)]
    for j in range(16):
        for i in range(26): f = lambda k, y: 800 + X[0][k] * (170 + 1.35 * y) * 1.35; c.fill([(f(i, v[j]), v[j]), (f(i + 1, v[j]), v[j]), (f(i + 1, v[j + 1]), v[j + 1]), (f(i, v[j + 1]), v[j + 1])], int(q.integers(0, 130)))
    r = [(800 + 900 * (t - .25) * (.12 + t) + 60 * math.sin(t * 9) * t, 700 * t ** 1.9) for t in np.linspace(0, 1, 60)]; [c.line([a, b], 255, 1 + 26 * i / 60) for i, (a, b) in enumerate(zip(r, r[1:]))]; return c
@art
def g_fields():  # the same land from straight above
    c = C(1536, 1536); q = np.random.default_rng(6); n = 13; g = np.stack(np.meshgrid(np.linspace(-60, 1596, n + 1), np.linspace(-60, 1596, n + 1)), -1) + q.uniform(-30, 30, (n + 1, n + 1, 2))
    for i in range(n):
        for j in range(n): c.fill([g[i, j], g[i, j + 1], g[i + 1, j + 1], g[i + 1, j]], int(q.integers(0, 120))); [c.line([g[i, j] * (1 - t) + g[i, j + 1] * t, g[i + 1, j] * (1 - t) + g[i + 1, j + 1] * t], int(q.integers(60, 170)), 1.2) for t in np.linspace(.1, .9, 8)] if q.uniform() < .5 else None
    x = np.linspace(-40, 1580, 90); c.line([(v, 1130 + 90 * math.sin(v / 210) + 40 * math.sin(v / 83)) for v in x], 255, 15); return c
@art
def p_tahdid():  # the title of his book
    c = C(900, 1180); c.text('تحديد نهايات الأماكن', (450, 250), 100, 255, True); c.text('لتصحيح مسافات المساكن', (450, 380), 78, 230, True); [c.line([(140 + 150 * (i % 4 == 3), y), (760, y)], 125, 3) for i, y in enumerate(range(520, 1090, 60))]; return c
@art
def p_geo():  # two numbers, and the rest is mathematics: the hill, the line to the horizon, the middle of the earth
    c = C(900, 1180); o, r = (450, 790), 300; c.circ(o, r, 255, 5); h = r * 1.42; g = math.acos(r / h); t = P(o, r, -math.pi / 2 + g); top = (450, 790 - h); c.line([top, t], 255, 5); c.line([o, top], 200, 4); c.line([o, t], 200, 4); u = lambda p, q, s: (p[0] + (q[0] - p[0]) * s / math.dist(p, q), p[1] + (q[1] - p[1]) * s / math.dist(p, q)); a, b = u(t, top, 34), u(t, o, 34); c.line([a, (a[0] + b[0] - t[0], a[1] + b[1] - t[1]), b], 200, 3); c.line([(450, 790 - h), (740, 790 - h)], 120, 3); c.circ(top, 110, 255, 4, 0, .72)
    [c.text(l, p, 74, 255, True) for l, p in (('ا', (top[0] - 44, top[1] - 10)), ('ب', (t[0] + 48, t[1] - 24)), ('ه', (o[0] - 48, o[1] + 8)))]; return c
@art
def f_moon():  # the moon, with its seas
    c = C(512, 512); [c.circ((x, y), r, v, 0, k=k, fill=True) for x, y, r, v, k in ((190, 170, 74, 110, 1), (300, 150, 52, 95, .9), (355, 215, 48, 100, 1), (150, 270, 62, 80, 1.1), (380, 290, 30, 80, 1), (250, 235, 36, 70, .7), (210, 380, 22, 60, 1), (300, 400, 14, 70, 1))]; c.a[:] = cv2.GaussianBlur(c.a, (0, 0), 16); return c
