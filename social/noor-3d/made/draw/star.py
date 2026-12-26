STAR = dict(betel=(5.919, 7.41, .5), rigel=(5.242, -8.2, .1), bella=(5.418, 6.35, 1.6), mint=(5.533, -.3, 2.2), alnil=(5.604, -1.2, 1.7), alnit=(5.679, -1.94, 1.7), saiph=(5.796, -9.67, 2.1), meis=(5.585, 9.93, 3.4), alde=(4.599, 16.5, .9), deneb=(20.69, 45.28, 1.2), altair=(19.846, 8.87, .8), vega=(18.616, 38.78, 0.), capella=(5.278, 46.0, .1), sirius=(6.752, -16.7, -1.4), arct=(14.261, 19.18, 0.), regul=(10.14, 11.97, 1.4), spica=(13.42, -11.16, 1.), antar=(16.49, -26.4, 1.), procy=(7.655, 5.2, .4), polar=(2.53, 89.2, 2.))
BEAR = dict(a=(11.062, 61.75), b=(11.031, 56.38), g=(11.897, 53.69), d=(12.257, 57.03), e=(12.9, 55.96), z=(13.399, 54.92), n=(13.792, 49.31), o=(8.504, 60.72), h=(9.525, 63.06), u=(9.85, 59.04), t=(9.547, 51.68), k=(9.06, 47.16), i=(8.987, 48.04), chi=(11.768, 47.78), psi=(11.161, 44.5), mu=(10.372, 41.5), la=(10.285, 42.91), nu=(11.308, 33.09), xi=(11.303, 31.53))
BL = ['n z e d a h o', 'd g b a', 'o u b', 'h u t i k', 'g chi psi mu la', 'chi nu xi']
@art
def b_star():  # circles of the sky, as on an old star map
    c = C(); o = (760, 700); [c.circ(o, r, 255 if i % 3 == 0 else 150, 2 if i % 3 == 0 else 1.2) for i, r in enumerate(range(110, 1100, 82))]; [c.line([P(o, 110, a), P(o, 1090, a)], 120, 1.2) for a in np.linspace(0, TAU, 25)[:-1]]; c.ticks(o, 602, 180, 12); q = np.random.default_rng(6)
    for i in range(240): r, a = 1050 * math.sqrt(q.uniform(.02, 1)), q.uniform(0, TAU); x, y = P(o, r, a); s = q.uniform(1.6, 5.5); c.circ((x, y), s, 255, 0, fill=True)
    return c
def page_word(t):
    c = C(900, 1180); c.text(t, (450, 420), 420, 255, True); [c.line([(170 + 30 * (i % 2), 800 + 78 * i), (730, 800 + 78 * i)], 120, 3) for i in range(4)]; return c
@art
def p_yad(): return page_word('يد')
@art
def p_bad(): return page_word('بد')
@art
def p_dict():
    c = C(900, 1180); c.text('Betelgeuse', (110, 250), 108, 255, anchor='lm'); c.text('armpit', (110, 390), 84, 255, anchor='lm'); [c.line([(110, y), (790 - 120 * (i % 3 == 2), y)], 120, 3) for i, y in enumerate(range(500, 1090, 74))]; return c
@art
def p_greek():
    c = C(760, 1400); c.line([(80, 210), (680, 210)], 200, 3)
    for i in range(13): y = 280 + 82 * i; c.circ((118, y), 6 + 7 * ((i * 7) % 5) / 4, 255, 0, fill=True); c.line([(180, y), (470 - 50 * (i % 3), y)], 130, 3); c.line([(540, y), (660 - 30 * (i % 2), y)], 130, 3)
    c.text('1022', (380, 130), 110); return c
def bear(flip):
    c = C(900, 1180); XY = lambda k: (450 + (1 if flip else -1) * -(BEAR[k][0] - 11.2) * 15 * math.cos(math.radians(BEAR[k][1])) * 17, 560 - (BEAR[k][1] - 50) * 17); [c.line([XY(k) for k in l.split()], 150, 2.4) for l in BL]; [c.circ(XY(k), 13 if k in 'abgdezn' else 8, 255, 0, fill=True) for k in BEAR]; c.text('الدب الأكبر', (450, 160), 110, 255, True); c.text('كما يُرى في السماء' if not flip else 'كما يُرى في الكرة', (450, 1040), 74, 220, True); return c
@art
def p_bear(): return bear(False)
@art
def p_bear2(): return bear(True)
@art
def p_names():
    c = C(900, 1180); [(c.circ((190, 190 + 130 * i), 13, 255, 0, fill=True), c.text(n, (240, 190 + 130 * i), 88, 255, anchor='lm')) for i, n in enumerate(('Aldebaran', 'Deneb', 'Altair', 'Rigel', 'Vega', 'Betelgeuse', 'Algol'))]; return c
def plate_(t):
    c = C(700, 220); c.line([(16, 16), (684, 16), (684, 204), (16, 204)], 200, 4, True); c.text(t, (350, 106), 104); return c
@art
def p_aldebaran(): return plate_('Aldebaran')
@art
def p_deneb(): return plate_('Deneb')
@art
def p_altair(): return plate_('Altair')
@art
def m_globe():  # the sky on a brass ball: lines, stars in their true places, names in Arabic
    c = C(2048, 1024); X = lambda h, d: ((1 - h / 24) * 2048, (90 - d) / 180 * 1024); [c.line([(0, y), (2048, y)], 150 if y != 512 else 255, 2 if y != 512 else 4) for y in range(128, 1024, 128)]; [c.line([(x, 0), (x, 1024)], 150, 2) for x in range(0, 2049, 170)]; E_ = [(x, 512 - 133 * math.sin(x / 2048 * TAU)) for x in range(0, 2049, 16)]; c.line(E_, 230, 3.5); q = np.random.default_rng(3)
    for i in range(380): h, d = q.uniform(0, 24), math.degrees(math.asin(q.uniform(-1, 1))); c.circ(X(h, d), q.uniform(1.5, 4), 220, 0, fill=True)
    [c.circ(X(h, d), 11 - 2 * m, 255, 0, fill=True) for h, d, m in STAR.values()]; [c.line([X(*BEAR[k]) for k in l.split()], 230, 2.5) for l in BL]; [c.text(n, (X(*STAR[k][:2])[0], X(*STAR[k][:2])[1] - 30), 44, 255, True) for k, n in (('betel', 'يد الجوزاء'), ('rigel', 'رجل الجوزاء'), ('alde', 'الدبران'), ('deneb', 'الذنب'), ('altair', 'الطائر'), ('vega', 'الواقع'))]; return c
