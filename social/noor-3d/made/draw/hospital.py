@art
def b_hospital():  # the halls of an old hospital in Cairo: two rows of pointed arches, a lamp in every second one
    c = C(); a = lambda x, y, w, h: [(x - w, y)] + [(x - w * math.cos(t), y - h - w * 1.25 * math.sin(t) ** .8) for t in np.linspace(0, math.pi, 40)] + [(x + w, y)]
    for y0, n, w, h in ((560, 6, 104, 220), (1190, 4, 160, 300)):
        s = 1536 / n
        for i in range(n):
            x = s * (i + .5); c.line(a(x, y0, w, h), 255, 2.6); c.line(a(x, y0, w * .84, h - 6), 130, 1.4); c.line([(x - s / 2, y0), (x + s / 2, y0)], 200, 2); y1 = y0 - h - w * .55
            if i % 2 == 0: c.line([(x, y1 - w * .6), (x, y1 + 20)], 170, 1.4); c.line([(x - 9, y1 + 20), (x + 9, y1 + 20), (x + 26, y1 + 52), (x + 15, y1 + 84), (x - 15, y1 + 84), (x - 26, y1 + 52)], 230, 1.8, True)
        [c.line([(0, y0 + d), (1536, y0 + d)], 150, 1.4) for d in (24, 60)]; [c.line([(x, y0 + 60), (x + 24, y0 + 24), (x + 48, y0 + 60)], 120, 1.2) for x in range(0, 1536, 48)]
    return c
@art
def p_halls():  # the plan of a courtyard with four halls, water in the middle
    c = C(1100, 1100); R = lambda x, y, w, h, k=255, t=5: c.line([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], k, t, True); R(550, 550, 470, 470); R(550, 550, 190, 190, 230, 4); [c.circ((550, 550), r, 220, 4) for r in (70, 40)]
    for x, y, w, h in ((550, 215, 130, 125), (550, 885, 130, 125), (215, 550, 125, 130), (885, 550, 125, 130)): R(x, y, w, h, 230, 4)
    for x in (215, 885):
        for y in (215, 885): R(x, y, 125, 125, 150, 3); [R(x - 78 + 52 * i, y - 60, 16, 34, 170, 3) for i in range(4)]; [R(x - 78 + 52 * i, y + 60, 16, 34, 170, 3) for i in range(4)]
    return c
@art
def p_waqf():  # the long paper with the rules: its title, then line after line
    c = C(620, 2480); c.text('كتاب وقف', (310, 150), 104, 255, True); c.text('البيمارستان المنصوري', (310, 290), 84, 240, True); c.line([(70, 390), (550, 390)], 200, 3); [c.line([(70 + 110 * (i % 6 == 5), y), (550, y)], 125, 3) for i, y in enumerate(range(450, 2400, 46))]; c.line([(36, 30), (584, 30), (584, 2450), (36, 2450)], 170, 3, True); return c
@art
def p_bill():  # a bill where every line is nothing
    c = C(900, 1180); [(c.text(w, (250 if len(w) < 6 else 300, 190 + 165 * i), 92), c.text('0', (740, 190 + 165 * i), 112), c.line([(120, 268 + 165 * i), (790, 268 + 165 * i)], 120, 3)) for i, w in enumerate(('Bed', 'Food', 'Medicine', 'Clothes'))]; c.line([(120, 900), (790, 900)], 255, 6); c.text('To pay', (290, 1000), 100); c.text('0', (740, 1000), 130); return c
@art
def p_eye():  # the letters of an eye test
    c = C(700, 1000); [c.text(t, (350, y), s) for t, y, s in (('E', 190, 250), ('F P', 400, 165), ('T O Z', 555, 120), ('L P E D', 675, 88), ('P E C F D', 770, 64), ('E D F C Z P', 845, 46))]; return c
