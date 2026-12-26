@art
def b_wings():  # one great feather, drawn many times in a fan, and the lines of the wind
    c = C(); o = (768, 1500)
    for i in range(15):
        a = math.radians(-168 + 156 * i / 14); u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); Q = lambda s, w: (o[0] + u[0] * s + n[0] * w, o[1] + u[1] * s + n[1] * w); L_ = 1180 - 40 * (i % 2); c.line([Q(300, 0), Q(L_, 0)], 200, 2)
        for k in (-1, 1): c.line([Q(420 + (L_ - 420) * t, k * 66 * math.sin(math.pi * min(1, t * .52 + .48)) ** .7 * min(1, t * 5) ** .6) for t in np.linspace(0, 1, 50)], 255, 2.4); [c.line([Q(430 + s, 0), Q(470 + s, k * 58 * math.sin(math.pi * min(1, (s + 40) / (L_ - 420) * .52 + .48)) ** .7)], 110, 1.1) for s in range(20, int(L_ - 470), 22)]
    return c
@art
def f_feather():  # one feather: barbs, the shaft, the dark end
    c = C(128, 512); g = np.linspace(0, 1, 1024)[::-1]; c.a[:] = (np.clip((g - .55) / .45, 0, 1) ** 1.3 * 175)[:, None].astype(np.uint8); q = np.random.default_rng(4)
    for i in range(-10, 90):
        for k in (-1, 1): v = int(q.integers(20, 130)); y = 512 - i * 6.4; c.line([(64, y), (64 + k * 66, y - 46)], v, 1.1)
    c.line([(64, 512), (64, 6)], 0, 5); return c
@art
def m_sky():  # the painted sky: gold stars on dark blue, each a small drawn star
    c = C(1024, 768); q = np.random.default_rng(9)
    for i in range(75):
        x, y, r = q.uniform(20, 1004), q.uniform(20, 748), q.uniform(6, 19); c.fill([(x + (r if j % 2 == 0 else r * .42) * math.sin(math.pi * j / 8), y - (r if j % 2 == 0 else r * .42) * math.cos(math.pi * j / 8)) for j in range(16)])
    for i in range(160): c.circ((q.uniform(0, 1024), q.uniform(0, 768)), q.uniform(1., 2.6), 220, fill=True)
    return c
@art
def p_verse():  # what the poet wrote about the flight
    c = C(900, 1180); c.text('يطم على العنقاء في طيرانها', (450, 300), 84, 255, True); c.text('إذا ما كسا جثمانه ريش قشعم', (450, 470), 84, 255, True); [c.circ((450 + 26 * k, 640), 6, 220, 0, fill=True) for k in (-1, 0, 1)]; return c
@art
def p_blot():  # two lines, and one that nobody may read
    c = C(900, 1180); c.line([(170, 260), (740, 260)], 120, 3); c.line([(170, 380), (690, 380)], 120, 3); c.line([(170, 820), (730, 820)], 120, 3); q = np.random.default_rng(5); [c.circ((450 + q.normal() * 150, 590 + q.normal() * 34), q.uniform(18, 64), 255, 0, fill=True) for i in range(46)]; [c.circ((450 + q.normal() * 270, 590 + q.normal() * 110), q.uniform(3, 12), 255, 0, fill=True) for i in range(40)]; return c
