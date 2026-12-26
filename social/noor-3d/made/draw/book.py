@art
def b_book():  # the plants of the old medicine books, on tall stems, in arches
    c = C()
    for k in range(5):
        x0 = 154 + 307 * k; c.line([(x0 - 128, 1500), (x0 - 128, 420)] + [(x0 - 128 * math.cos(t), 420 - 190 * math.sin(t)) for t in np.linspace(0, math.pi, 40)] + [(x0 + 128, 420), (x0 + 128, 1500)], 150, 1.6); f = lambda y: x0 + 14 * math.sin(y / 90 + k); c.line([(f(y), y) for y in range(420, 1400, 10)], 255, 2.6)
        for j, y in enumerate(range(520, 1330, 74)):
            for s in (-1, 1): L_ = (92, 74, 100, 66, 88)[k] * (.7 + .3 * math.sin(j + k)); a = (-.55, -.35, -.75, -.2, -.6)[k]; q = [(f(y) + s * (L_ * t * math.cos(a) - v * 17 * math.sin(math.pi * t) * math.sin(a) * s), y + L_ * t * math.sin(a) + v * 17 * math.sin(math.pi * t)) for v, ts in ((1, np.linspace(0, 1, 14)), (-1, np.linspace(1, 0, 14))) for t in ts]; c.line(q, 210, 1.8, True); c.line([(f(y), y), (f(y) + s * L_ * math.cos(a), y + L_ * math.sin(a))], 140, 1.1)
        [c.circ(P((f(420), 380), 34, a), 18, 230, 1.8) for a in np.linspace(0, TAU, 7 + k % 2)[:-1]]; c.circ((f(420), 380), 15, 255, 2.4)
    return c
@art
def p_canon():  # the printed book in Latin: the title of the Venice editions
    c = C(900, 1180); c.text('Liber Canonis', (450, 210), 104); c.text('Avicenne', (450, 330), 88); [c.line([(140, y), (760 - 130 * (i % 5 == 4), y)], 125, 3) for i, y in enumerate(range(470, 1090, 52))]; c.line([(140, 410), (760, 410)], 200, 3); return c
@art
def p_qanun():  # the same book in Arabic
    c = C(900, 1180); c.text('القانون في الطب', (450, 210), 118, 255, True); c.text('الكتاب الأول', (450, 350), 84, 220, True); [c.line([(140 + 130 * (i % 5 == 4), y), (760, y)], 125, 3) for i, y in enumerate(range(480, 1090, 52))]; return c
@art
def p_rules():  # his seven rules for a new medicine
    c = C(900, 1180); c.text('شروط التجربة', (450, 160), 100, 255, True); [(c.circ((740, 300 + 122 * i), 38, 255, 3.5), c.text('١٢٣٤٥٦٧'[i], (740, 298 + 122 * i), 58, 255, True), c.line([(150 + 70 * (i % 3), 285 + 122 * i), (670, 285 + 122 * i)], 130, 3), c.line([(260, 322 + 122 * i), (670, 322 + 122 * i)], 130, 3)) for i in range(7)]; return c
@art
def m_brick():  # brickwork of Bukhara: two bricks lying, two standing
    c = C(1024, 1024)
    for i in range(16):
        for j in range(16):
            x, y = 64 * i, 64 * j
            for k in range(2): (c.fill([(x + 5, y + 5 + 30 * k), (x + 59, y + 5 + 30 * k), (x + 59, y + 28 + 30 * k), (x + 5, y + 28 + 30 * k)], 90) if (i + j) % 2 else c.fill([(x + 5 + 30 * k, y + 5), (x + 28 + 30 * k, y + 5), (x + 28 + 30 * k, y + 59), (x + 5 + 30 * k, y + 59)], 40))
    return c
