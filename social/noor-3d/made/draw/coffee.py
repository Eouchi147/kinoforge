def leaf2(c, x, y, L, a, v=230):  # a coffee leaf: long, with a waving edge
    t = np.linspace(0, 1, 40); w = .20 * L * np.sin(np.pi * t ** .85) * (1 + .06 * np.sin(t * 38)); R = lambda u, d: (x + u * L * math.cos(a) - d * math.sin(a), y + u * L * math.sin(a) + d * math.cos(a)); c.line([R(u, d) for u, d in zip(t, w)] + [R(u, -d) for u, d in zip(t[::-1], w[::-1])], v, 2.2, True); c.line([R(0, 0), R(1, 0)], v, 1.6); [c.line([R(u, 0), R(u + .10, s * .15 * L * math.sin(np.pi * (u + .1) ** .85))], int(v * .7), 1.2) for u in np.linspace(.12, .78, 7) for s in (-1, 1)]
@art
def b_coffee():
    c = C(); q = np.random.default_rng(3)
    for x0, s in ((330, 1), (1180, -1)):
        S = [(x0 + s * 60 * math.sin(k * 3.1), 1500 - 1460 * k) for k in np.linspace(0, 1, 60)]; c.line(S, 255, 3)
        for i in range(7): x, y = S[6 + i * 8]; [leaf2(c, x, y, 250 - 12 * i, -math.pi / 2 + d * 1.15 + q.uniform(-.1, .1)) for d in (-1, 1)]; [c.circ((x + d * (26 + 18 * (j % 2)), y + 14 + 16 * j), 15, 255, 2.2) for d in (-1, 1) for j in range(3)]
    return c
@art
def m_red(): return chart(31, 3.5, 53, 25, 1200, towns=(('Ethiopia', 38.2, 8.6, 'mt'), ('Yemen', 44.4, 14.6, 'lm'), ('Mecca', 39.83, 21.42, 'lm')), route=((38.6, 9.6), (40.4, 11.0), (42.6, 12.4), (43.4, 13.4), (44.2, 14.4)), size=50)
@art
def m_west(): return chart(-11, 33, 41, 60, 1300, towns=(('London', -.12, 51.5, 'lm'), ('Istanbul', 28.98, 41.0, 'mt')), route=((28.98, 41.0), (25.5, 39.5), (23.5, 36.0), (18, 35.4), (11.5, 37.6), (4, 38.6), (-2, 36.2), (-7, 35.9), (-10, 38.5), (-9.9, 44), (-6.0, 48.6), (0.6, 50.6), (1.2, 51.5), (-.12, 51.5)), size=46)
@art
def p_cairo():  # the outside of a letter: from where, to where
    c = C(900, 640); c.text('من القاهرة إلى مكة', (450, 210), 104, 255, True); [c.line([(140 + 40 * (i % 2), 330 + 62 * i), (760, 330 + 62 * i)], 120, 2) for i in range(4)]; return c
@art
def p_news():
    c = C(900, 1180); c.text('London News', (450, 150), 110); c.line([(80, 230), (820, 230)], 220, 3).line([(80, 242), (820, 242)], 160, 1.5); [c.line([(x, y), (x + 350 - (60 if (i + k) % 6 == 5 else 0), y)], 120, 2.4) for k, x in enumerate((80, 470)) for i, y in enumerate(range(290, 1110, 30))]; return c
@art
def p_mat():  # a prayer mat: borders and one arch
    c = C(800, 1300); [c.line([(a, a), (800 - a, a), (800 - a, 1300 - a), (a, 1300 - a)], 255, t, True) for a, t in ((24, 6), (52, 2.5), (120, 2.5), (134, 5))]
    for i in range(11): y = 150 + i * 100; [c.line([(x, y - 34), (x + 22, y), (x, y + 34), (x - 22, y)], 230, 3, True) for x in (86, 714)]
    for i in range(5): x = 200 + i * 100; [c.line([(x - 34, y), (x, y - 22), (x + 34, y), (x, y + 22)], 230, 3, True) for y in (86, 1214)]
    t = np.linspace(0, 1, 40); A_ = [(190, 1150), (190, 560)] + [(190 + 210 * (1 - math.cos(u * math.pi / 2)) ** 1.0, 560 - 300 * math.sin(u * math.pi / 2) ** 1.15) for u in t]; c.line(A_ + [(800 - x, y) for x, y in A_[::-1]], 255, 6, True); B_ = [(400 + (x - 400) * .88, 700 + (y - 700) * .92) for x, y in A_]; c.line(B_ + [(800 - x, y) for x, y in B_[::-1]], 200, 2.5, True); [c.circ((400, 640), 40 + 26 * i, 220, 3) for i in range(2)]; [c.line([(400 + 66 * math.cos(a), 640 + 66 * math.sin(a)), (400 + 120 * math.cos(a), 640 + 120 * math.sin(a))], 220, 3) for a in np.linspace(0, TAU, 9)[:-1]]; return c
@art
def s_alarm():
    c = C(560, 1184, 12, True); c.a[:] = (20, 22, 46); c.circ((280, 330), 86, (237, 173, 51), 0, fill=True); [c.line([(280 + 112 * math.cos(a), 330 + 112 * math.sin(a)), (280 + 146 * math.cos(a), 330 + 146 * math.sin(a))], (237, 173, 51), 9) for a in np.linspace(0, TAU, 13)[:-1]]; c.fill([(0, 340), (560, 340), (560, 540), (0, 540)], (20, 22, 46)); c.line([(80, 344), (480, 344)], (237, 173, 51), 6); c.text('6:00', (280, 560), 190, (248, 242, 229), font=NE); c.text('Wake up', (280, 720), 62, (200, 200, 190), font=NE); return c
