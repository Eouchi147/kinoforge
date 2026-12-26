@art
def b_dome():  # a dome seen from below: ring in ring, with the arches of its windows
    c = C(); o = (768, 640); [c.circ(o, r, 255 if i % 3 == 0 else 130, 2.4 if i % 3 == 0 else 1.2) for i, r in enumerate((90, 110, 118, 250, 262, 420, 436, 640, 660, 900, 924))]
    for n, r0, r1 in ((12, 118, 250), (24, 262, 420), (36, 436, 640), (48, 660, 900)):
        for i in range(n):
            a, w = TAU * i / n, math.pi / n * .72; c.line([P(o, r0, a - w), P(o, r0 + (r1 - r0) * .55, a - w)] + [P(o, r0 + (r1 - r0) * (.55 + .33 * math.sin(t)), a - w * math.cos(t)) for t in np.linspace(0, math.pi, 13)] + [P(o, r0, a + w)], 200, 1.6)
    return c
@art
def m_inside():  # the inner side of the dome and its walls: arches below, painted bands above. Left to right: once around the half
    c = C(2048, 1536); H_ = 1536
    for x in range(8):  # the wall: arches with red and white stones
        cx = 128 + 256 * x; y0, y1 = H_ - 40, H_ - 330; c.line([(cx - 92, y0), (cx - 92, y1)], 200, 4); c.line([(cx + 92, y0), (cx + 92, y1)], 200, 4)
        for j in range(12):
            a, b = math.pi * j / 12, math.pi * (j + 1) / 12; q = [(cx + r * math.cos(t), y1 - r * 1.05 * math.sin(t)) for r, ts in ((92, np.linspace(a, b, 5)), (118, np.linspace(b, a, 5))) for t in ts]; c.fill(q, 235 if j % 2 else 60)
    for y, h in ((H_ - 505, 26), (H_ - 900, 18), (330, 18)): c.fill([(0, y - h), (2048, y - h), (2048, y + h), (0, y + h)], 215); [c.circ((16 + 32 * i, y), h * .5, 20, fill=True) for i in range(64)]
    for i in range(16):  # medallions between the windows and the crown
        x = 64 + 128 * i; c.circ((x, H_ - 1010), 40, 235, 5); c.circ((x, H_ - 1010), 22, 200, fill=True); [c.fill([(x + r * math.sin(a + d), H_ - 1010 - r * math.cos(a + d)) for r, d in ((46, 0), (62, .14), (78, 0), (62, -.14))], 220) for a in np.linspace(0, TAU, 9)[:-1]]
    for i in range(32): x = 32 + 64 * i; c.fill([(x - 26, 290), (x + 26, 290), (x + 8, 60), (x - 8, 60)], 190); c.fill([(x - 14, 275), (x + 14, 275), (x + 3, 100), (x - 3, 100)], 40)
    return c
@art
def p_pipe():  # a water pipe, printed on card
    c = C(700, 1180); L_ = lambda P: (c.line(P, 255, 6), c.line([(700 - x, y) for x, y in P], 255, 6)); L_([(350, 60), (300, 70), (285, 130), (320, 170), (330, 210), (330, 560), (300, 590), (330, 620), (325, 700), (250, 800), (190, 930), (215, 1060), (290, 1110), (350, 1112)]); c.line([(196, 900), (504, 900)], 255, 5); [c.line([(230 + 20 * (i % 2), 940 + 32 * i), (470 - 20 * (i % 2), 940 + 32 * i)], 150, 3) for i in range(4)]; [c.circ((330 + 34 * (i % 3) - 14, 1040 - 40 * i), 12 - i, 255, 4) for i in range(6)]; c.line([(370, 600), (470, 560), (560, 620), (590, 800), (560, 980), (610, 1090), (660, 1060)], 255, 9); [c.line([(292 + 18 * i, 82), (300 + 16 * i, 128)], 160, 3) for i in range(7)]; return c
@art
def s_wave():  # what the measuring shows: the sound dies away, without and with the jars
    c = C(1200, 760); [c.line([(110, y), (1130, y)], 60, 2) for y in range(130, 641, 85)]; c.line([(110, 100), (110, 660), (1130, 660)], 170, 4); x = np.linspace(0, 1, 420); f = lambda k, s: [(110 + 1000 * v, 640 - 480 * math.exp(-k * v) * (.72 + .28 * abs(math.sin(v * 60 + s)))) for v in x]; c.line(f(2.0, 0), 150, 5); c.line(f(3.1, 1), 255, 8); c.text('?', (930, 240), 210, 255); return c
