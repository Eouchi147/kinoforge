@art
def b_clock():
    c = C(); o = (770, 640)
    for r, t in ((520, 2.5), (500, 1.2), (400, 1.2), (250, 1.4)): c.circ(o, r, 255, t)
    c.ticks(o, 400, 240, 10, 255, 1.4, 10); [c.circ(P(o, 450, i * TAU / 12), 24, 255, 2) for i in range(12)]; [c.circ(P(o, 450, i * TAU / 12), 8, 220, 1.6) for i in range(12)]
    for i in range(24): c.line([P(o, 250, i * TAU / 24), P(o, 280 if i % 2 else 310, i * TAU / 24)], 230, 1.8)
    a = np.linspace(0, TAU * 3, 400); c.line([P(o, 20 + 72 * q / TAU, q) for q in a], 160, 1.4)
    for x in (130, 1400): c.line([(x, 60), (x, 1450)], 200, 1.6); [c.line([(x, 60 + i * 23), (x + (26 if i % 5 == 0 else 13), 60 + i * 23)], 200, 1.4) for i in range(61)]
    return c
