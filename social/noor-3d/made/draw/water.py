@art
def b_water():
    c = C(); o = (700, 620)
    for r, t in ((560, 2.6), (520, 2.6), (300, 1.4), (70, 2.2), (30, 2)): c.circ(o, r, 255, t)
    for i in range(24): a = i * TAU / 24; c.line([P(o, 70, a), P(o, 520, a + .13)], 200, 1.6).line([P(o, 520, a - .05), P(o, 590, a - .02), P(o, 590, a + .06), P(o, 520, a + .06)], 255, 2)
    for i in range(9): y = 1280 + i * 22; c.line([(x, y + 9 * math.sin(x / 60 + i * 1.3)) for x in range(40, 1500, 12)], 200 - i * 12, 1.6)
    return c
@art
def p_poem():  # the verses of the poet, as the film has them in Arabic
    c = C(900, 1180); [c.text(t, (450, 380 + 150 * i), 66, 255, True) for i, t in enumerate(('وناعورةٍ رقّت لعِظم خطيئتي', 'بكت رحمةً لي ثم باحت بشجوها', 'وحسبُك أنّ الخُشبَ تبكي على العاصي'))]; return c
