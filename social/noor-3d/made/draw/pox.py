@art
def b_pox():  # a night sky of small round things: some full, some empty, joined by thin lines, and rows of beds far below
    c = C(); q = np.random.default_rng(12); P = [(q.uniform(0, 1536), q.uniform(20, 1130), q.uniform(9, 34)) for _ in range(150)]; K_ = []
    for x, y, r in P:
        if all(math.hypot(x - a, y - b) > r + s + 16 for a, b, s in K_): K_.append((x, y, r)); c.circ((x, y), r, int(q.integers(110, 235)), 1.8); r > 20 and c.circ((x, y), r * .55, 110, 1.3)
    for i in range(6): x = 128 + 256 * i; y = 1400; c.line([(x - 92, y), (x - 92, y - 120), (x - 80, y - 120), (x - 80, y - 58), (x + 84, y - 40), (x + 84, y - 84), (x + 96, y - 84), (x + 96, y)], 235, 2.2); c.line([(x - 80, y - 30), (x + 84, y - 22)], 190, 1.8); c.line([(x - 78, y - 60), (x - 40, y - 84), (x - 18, y - 56)], 170, 1.6)
    c.line([(0, 1402), (1536, 1402)], 160, 1.6); return c
@art
def p_hawi():  # the notebooks: the name under which they were put together after him
    c = C(900, 1180); c.text('الحاوي في الطب', (450, 200), 112, 255, True); [c.line([(140 + 110 * (i % 6 == 5), y), (760, y)], 125, 3) for i, y in enumerate(range(330, 1090, 50))]; return c
@art
def p_mine():  # lines copied from others, and under them room for one word
    c = C(900, 1180); [c.line([(140 + 210 * (i % 4 == 3), y), (760, y)], 135, 3) for i, y in enumerate(range(150, 480, 50))]; return c
@art
def p_li(): c = C(420, 300); c.text('لي', (210, 150), 190, 255, True); return c  # mine
@art
def p_case():  # the notes on one patient; the last word: and she died
    c = C(900, 1180); [c.line([(140 + 110 * (i % 5 == 4), y), (760, y)], 135, 3) for i, y in enumerate(range(170, 760, 54))]; c.line([(420, 812), (760, 812)], 135, 3); c.text('وماتت', (290, 806), 84, 255, True); return c
@art
def p_judari():  # his small book on the two illnesses
    c = C(700, 960); c.line([(50, 50), (650, 50), (650, 910), (50, 910)], 255, 5, True); c.line([(74, 74), (626, 74), (626, 886), (74, 886)], 160, 3, True); [c.text(t, (350, y), 104, 255, True) for t, y in (('كتاب', 300), ('الجدري', 460), ('والحصبة', 620))]; return c
@art
def p_variolis():  # the same book in Latin
    c = C(700, 960); c.line([(50, 50), (650, 50), (650, 910), (50, 910)], 255, 5, True); [c.text(t, (350, y), z) for t, y, z in (('De Variolis', 330, 92), ('et', 440, 70), ('Morbillis', 550, 92))]; c.line([(200, 680), (500, 680)], 200, 4); return c
