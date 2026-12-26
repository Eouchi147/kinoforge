@art
def b_zero():
    c = C(); s = '1234567890'
    for i in range(9):
        for j in range(9): v = 235 if (i * 7 + j * 3) % 10 == 9 else 120; x, y = 90 + j * 170, 90 + i * 170; c.circ((x, y), 34, 255, 3, k=1.2) if v > 200 else c.text(s[(i * 7 + j * 3) % 10], (x, y), 92, v)
    c.circ((770, 640), 470, 200, 2).circ((770, 640), 440, 160, 1.4); return c
@art
def p_nine():
    c = C(900, 1180); [c.text(str(i + 1), (210 + 240 * (i % 3), 330 + 210 * (i // 3)), 170) for i in range(9)]; c.circ((450, 960), 44, 255, 9); c.line([(120, 160), (780, 160)], 180, 2).line([(120, 1090), (780, 1090)], 180, 2); return c
@art
def p_ledger():  # an account book of the time before: Roman numbers
    c = C(900, 1180); [c.line([(x, 90), (x, 1100)], 150, 2) for x in (150, 620, 800)]
    for i, (a, b) in enumerate((('panni', 'XLII'), ('lana', 'CXVI'), ('seta', 'DXX'), ('sale', 'XXVIII'), ('grano', 'CCLX'), ('pepe', 'LXXV'), ('ferro', 'CXC'), ('vino', 'XXXIV'), ('olio', 'LXVIII'), ('cuoio', 'CV'))): y = 170 + i * 96; c.text(a, (176, y), 50, 255, anchor='lm'); c.text(b, (780, y), 46, 255, anchor='rm'); c.line([(110, y + 44), (830, y + 44)], 100, 1.5)
    return c
@art
def m_med(): return chart(-9, 29, 22, 47, 1300, towns=(('Bugia', 5.08, 36.75, 'lm'), ('Pisa', 10.4, 43.7, 'lm')), route=((5.08, 36.95), (6.2, 38.6), (7.4, 40.4), (8.6, 42.2), (9.6, 43.3), (10.2, 43.6)), size=44)
@art
def s_bits():
    c = C(560, 1184, 12, True); r = np.random.default_rng(5)
    for i in range(15):
        for j in range(7): v = int(r.integers(0, 2)); c.text(str(v), (62 + j * 73, 70 + i * 74), 62, (237, 173, 51) if v == 0 else (118, 128, 150), font=NE)
    return c
