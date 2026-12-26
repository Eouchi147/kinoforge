@art
def b_history():  # walls of stone, course on course, some stones missing
    c = C(); q = np.random.default_rng(5); y = 0
    while y < 1536:
        h = int(q.integers(58, 96)); x = -int(q.integers(0, 90))
        while x < 1536:
            w = int(q.integers(90, 210)); g = 5
            if q.uniform() > .10: c.line([(x + g, y + g), (x + w - g, y + g), (x + w - g, y + h - g), (x + g, y + h - g)], int(q.integers(130, 255)), 1.8, True); q.uniform() < .22 and [c.line([(x + g + k, y + g), (x + g + k + 26, y + h - g)], 90, 1) for k in range(8, w - 40, 14)]
            x += w
        y += h
    return c
@art
def p_box():  # the picture in the old book: a box of glass at the bottom of the sea
    c = C(900, 1180); [c.line([(110 + 7 * i, 200 + 14 * math.sin(i / 3)) for i in range(98)], 255, 4), c.line([(110 + 7 * i, 226 + 14 * math.sin(i / 3 + 1)) for i in range(98)], 160, 3)]; [c.circ((450, 226 + 34 * i), 14, 255, 3, k=1.3) for i in range(8)]; c.line([(300, 520), (600, 520), (600, 820), (300, 820)], 255, 6, True); c.line([(300, 520), (350, 480), (650, 480), (600, 520)], 255, 5); c.line([(650, 480), (650, 780), (600, 820)], 255, 5); c.line([(395, 740), (505, 740), (505, 700), (480, 655), (465, 690), (450, 640), (435, 690), (420, 655), (395, 700)], 255, 5, True)
    [c.line([(110 + 7 * i, 900 + 9 * math.sin(i / 5)) for i in range(98)], 255, 4)]; S = [(120 + 4 * i, 620 + 60 * math.sin(i / 7)) for i in range(38)]; c.line(S, 255, 9); c.circ((118, 612), 20, 255, 5); f = lambda x, y, s: (c.line([(x + s * 46 * math.cos(t), y + 20 * math.sin(t)) for t in np.linspace(.4, TAU - .4, 24)] + [(x + s * 80, y - 22), (x + s * 80, y + 22), (x + s * 46 * math.cos(.4), y + 20 * math.sin(.4))], 255, 4), c.circ((x - s * 24, y - 5), 4, 255, 3)); f(745, 420, 1); f(720, 640, -1); f(215, 400, -1); [c.line([(170 + 90 * k + 12 * math.sin(j / 2 + k), 900 - 9 * j) for j in range(9 + 3 * (k % 3))], 200, 4) for k in (0, 1, 6)]; [c.line([(130, y), (770, y)], 130, 3) for y in (990, 1040, 1090)]; return c
@art
def p_ibar():  # the title of his own book, and its famous first volume
    c = C(900, 1180); c.text('كتاب العبر', (450, 230), 128, 255, True); c.text('المقدمة', (450, 390), 104, 230, True); [c.line([(140 + 150 * (i % 4 == 3), y), (760, y)], 125, 3) for i, y in enumerate(range(520, 1090, 60))]; return c
@art
def p_wall():  # a drawing of the wall, measured but not built
    c = C(1000, 760); [c.line([(120 + 152 * (i - .5 * (j % 2)), 600 - 76 * j), (120 + 152 * (i + 1 - .5 * (j % 2)), 600 - 76 * j), (120 + 152 * (i + 1 - .5 * (j % 2)), 524 - 76 * j), (120 + 152 * (i - .5 * (j % 2)), 524 - 76 * j)], 255, 4, True) for j in range(5) for i in range(5)]; c.line([(60, 660), (900, 660)], 170, 3); [c.line([(x, 646), (x, 674)], 170, 3) for x in range(60, 901, 84)]; c.line([(930, 600), (930, 220)], 170, 3); [c.line([(918, y), (942, y)], 170, 3) for y in range(220, 601, 76)]; return c
