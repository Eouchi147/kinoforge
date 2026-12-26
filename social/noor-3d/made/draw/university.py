_STAR = lambda c, x, y, r, v=255, t=2: [c.line([(x + r * math.cos(a + k), y + r * math.sin(a + k)) for a in np.linspace(0, TAU, 5)[:-1]], v, t, True) for k in (0, math.pi / 4)]
@art
def b_university():  # the plan of the old mosque, as an architect draws it: rows of columns, a courtyard, a fountain
    c = C()
    for y in range(120, 1480, 85):
        for x in range(110, 1480, 85):
            if not (560 < x < 980 and 620 < y < 1130): c.circ((x, y), 11, 200, 2)
        c.line([(60, y + 42), (1480, y + 42)], 70, 1)
    c.line([(570, 640), (970, 640), (970, 1110), (570, 1110)], 255, 3, True); _STAR(c, 770, 875, 90, 255, 3); c.circ((770, 875), 46, 255, 2); c.line([(40, 70), (1496, 50), (1500, 1470), (36, 1490)], 230, 4, True); return c
def _tag(t, size=92, sub=None): c = C(900, 420); c.text(t, (470, 200 if not sub else 170), size); sub and c.text(sub, (470, 290), 54, 190); c.line([(60, 40), (860, 40), (860, 380), (60, 380)], 90, 3, True); return c
@art
def p_fatima(): return _tag('Fatima al-Fihri')
@art
def p_aziza(): return _tag('Aziza Chaouni')
@art
def p_blank(): return _tag('')
@art
def p_prince(): return _tag('Prince Dawud')
@art
def p_dawud():  # the name on the carved board
    c = C(1600, 460); c.text('داود بن إدريس', (800, 215), 250, 255, True); c.line([(30, 30), (1570, 30), (1570, 430), (30, 430)], 190, 7, True); c.line([(52, 52), (1548, 52), (1548, 408), (52, 408)], 120, 3, True); return c
@art
def p_qirtas():  # the book that first tells her story, four hundred years later: its own title
    c = C(900, 1180); c.text('الأنيس المطرب', (450, 330), 104, 255, True); c.text('بروض القرطاس', (450, 480), 104, 255, True); c.line([(150, 170), (750, 170), (750, 650), (150, 650)], 200, 5, True); c.line([(170, 190), (730, 190), (730, 630), (170, 630)], 110, 2, True); [c.line([(170, y), (730, y)], 120, 3) for y in range(740, 1080, 60)]; return c
@art
def p_archi():  # her drawing: the library and the courtyard beside it
    c = C(1500, 1000); c.line([(90, 90), (1410, 90), (1410, 910), (90, 910)], 255, 7, True); c.line([(118, 118), (1382, 118), (1382, 882), (118, 882)], 200, 3, True)
    c.line([(560, 118), (560, 882)], 255, 6); c.line([(120, 420), (560, 420)], 255, 6); [c.line([(150, y), (520, y)], 170, 2) for y in range(160, 400, 34)]; [c.line([(150, y), (520, y), (520, y + 60), (150, y + 60)], 210, 3, True) for y in (470, 580, 690, 800)]
    for x in range(630, 1360, 90): [c.circ((x, y), 15, 255, 4) for y in (190, 810)]
    for y in range(280, 740, 90): [c.circ((x, y), 15, 255, 4) for x in (630, 1350)]
    c.line([(700, 260), (1280, 260), (1280, 740), (700, 740)], 230, 4, True); _STAR(c, 990, 500, 110, 255, 4); c.circ((990, 500), 56, 220, 3); c.circ((560, 300), 84, 220, 3, -math.pi / 2, 0.); return c
@art
def p_zell():  # the floor of the courtyard: eight pointed stars in small tiles
    c = C(1200, 960)
    for y in range(60, 960, 120):
        for x in range(60, 1200, 120): _STAR(c, x, y, 58, 255, 6); c.circ((x, y), 20, 200, 0, fill=True)
    return c
