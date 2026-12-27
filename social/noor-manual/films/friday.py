"""how-friday: getting ready for Friday. The film is a wall calendar on a wire; every sheet goes up and over. Second ink: amethyst.
The surprise: a list on the wall of the mosque writes itself, line after line, and then closes. Nobody is drawn there, only the ink."""
from more import *
from places import place
inks(second='#74468A', paper='#F7EFE1', mat='#8D5AA3', matline='#4A2A5C'); TURN = .8; S = Script('how-friday', 13, hold={0: .3, 3: .8, 4: .6, 5: .5, 6: .7, 7: 1.1, 8: .8, 10: .6, 11: .4, 12: 1.6}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#6E6478'), hexa('#3B3344'); YOU, YOUD = hexa('#F2B53C'), hexa('#B5731A'); WHITES = [WHITE, hexa('#E8DCC0'), hexa('#DCD3E2'), WHITE, hexa('#D5DFD6')]; WALL, WALLD = hexa('#EAD9B4'), hexa('#BFA064'); RUG, RUGL = hexa('#8D5AA3'), hexa('#E9B04A')
MOVE = flip
def page(p): p.C = once(p, 'wire', lambda p: setattr(p, 'C', wire(p.C))).C; return p
def sheet(p, x0, y0, x1, y1, k, t=0., n=7, shut=0., first=None, line=INK):
    """the list: numbers and strokes of ink that nobody is seen to write; k = how many lines are written; shut = how far it has closed"""
    xm = (x0 + x1) / 2; w = x1 - x0; under(p, xm + 10, (y0 + y1) / 2 + 16, w * .96, (y1 - y0) * .97, .30, 18); poly(p, rrect(x0 - 16, y0 - 18, x1 + 16, y1 + 18, 10), hexa('#8A5A30'), 6); poly(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], WHITE, 4); d = (y1 - y0 - 70) / n; s = w / 300
    for i in range(n):
        y = y0 + 62 + i * d; p.line([(x0 + 72 * s, y + 18), (x1 - 22 * s, y + 18)], 2.4, SAGE, alpha=.55); f = float(np.clip(k - i, 0, 1)); on_ = 1. if first is None else (1. if i == 0 else .5); p.text(str(i + 1), (x0 + 38 * s, y), int(44 * s), SAGE, 900, anchor='mm', alpha=on_)
        if f > 0: L = (178, 142, 196, 158, 186, 128, 170)[i % 7] * s; u = np.linspace(0, 1, 40); c = np.stack([x0 + 80 * s + u * L, y + 4 + 2.4 * np.sin(u * 5 + i * 2)], 1); p.line(c, 11 * s, line, float(ease(f)))
    if shut > 0:  # its two halves close over the writing, like a book
        for sg in (-1, 1): e = (xm if sg < 0 else xm); a = (x0 if sg < 0 else x1); c = a + (e - a) * shut; lift = 26 * np.sin(np.pi * min(shut, 1)); q = [(a, y0), (c, y0 - lift), (c, y1 + lift), (a, y1)]; [poly(p, q, hexa('#EFE3C6'), 0) for _ in (0, 1)]; shaded(p, q, hexa('#EFE3C6'), hexa('#BFA064'), light=(-sg, 0), depth=w, most=.42, line=6)
        shut > .98 and p.disc((xm, (y0 + y1) / 2), 20 * s, INK) and p.disc((xm, (y0 + y1) / 2), 14 * s, GOLD)
    return p
ARCH = lambda x0, x1, y0, y1, h: np.vstack([[(x0, y1)], bez((x0, y0 + h), (x0 + (x1 - x0) * .02, y0 + h * .30), ((x0 + x1) / 2, y0)), bez(((x0 + x1) / 2, y0), (x1 - (x1 - x0) * .02, y0 + h * .30), (x1, y0 + h)), [(x1, y1)]])
def front(p):
    """the wall of a mosque in early light: its door stands open, the street is empty"""
    b = (48, 712, 1032, 1806); poly(p, [(b[0], b[1]), (b[2], b[1]), (b[2], 1560), (b[0], 1560)], WALL, 0); rg = np.random.default_rng(1); shaded(p, [(b[0], b[1]), (b[2], b[1]), (b[2], 1560), (b[0], 1560)], WALL, WALLD, light=(.8, .3), depth=1100, most=.30, line=0); [p.line([(x, y), (x + 60, y)], 2.6, WALLD) for x, y in ((90, 770), (560, 820), (960, 1010), (560, 1380), (950, 1500), (80, 1480))]
    poly(p, [(b[0], 1560), (b[2], 1560), (b[2], b[3]), (b[0], b[3])], hexa('#DCCBA4'), 0); p.line([(b[0], 1560), (b[2], 1560)], 6)
    q = ARCH(112, 520, 740, 1560, 300); poly(p, ARCH(84, 548, 704 + 12, 1560, 316), hexa('#D8C08E'), 6)
    def inside(p):
        tint(p, (100, 720, 530, 1330), hexa('#F6DFA6')); poly(p, [(100, 1330), (530, 1330), (530, 1570), (100, 1570)], RUG, 0); [p.line([(100, y), (530, y)], w, RUGL) for y, w in ((1352, 3), (1390, 4), (1446, 6), (1526, 8))]; p.line([(100, 1330), (530, 1330)], 5); poly(p, ARCH(262, 370, 1096, 1330, 90), hexa('#D9A441'), 5); poly(p, ARCH(282, 350, 1130, 1330, 66), hexa('#B27F28'), 0)
        for x in (232, 400): p.line([(x, 700), (x, 900)], 4); poly(p, np.vstack([[(x - 12, 900), (x + 12, 900)], bez((x + 14, 914), (x + 44, 940), (x + 24, 976), n=12), bez((x - 24, 976), (x - 44, 940), (x - 14, 914), n=12)]), hexa('#FFF3C4'), 4.5)
    clip(p, q, inside); p.line(q, 9)
    for s, x in ((1, 112), (-1, 520)): d = [(x, 1010 + 26), (x + s * 74, 1000), (x + s * 74, 1604), (x, 1560)]; poly(p, [(x, 1044), (x + s * 64, 1000), (x + s * 64, 1604), (x, 1560)], hexa('#A0672F'), 6); p.line([(x + s * 14, 1070), (x + s * 50, 1046), (x + s * 50, 1560), (x + s * 14, 1534)], 3.4)
    poly(p, [(70, 1562), (562, 1562), (600, 1604), (32 + 16, 1604)], hexa('#CDB98A'), 5); q = rrect(48, 712, 1032, 1806, 22); keep = np.zeros((HT, W), np.uint8)
def listed(p, t, P):
    """a mosque of earth and palm leaves in the morning; the numbers light up in their order, one after the other, and rest when the talk begins"""
    page(p); a1, a2, a3 = S.u(1), S.u(2), S.u(3); S.words(p, t, 236, size=116 if t < a1 - .1 else 108, src=None if t < a1 - .1 else 'close their pages', bottom=690); place(p, t, 'mosque', (48, 716, 1032, 1806), 'dawn')
    k = soft(t, .4, 1.0) + 4 * cl(t, a2 + .1, a2 + 2.2); done = soft(t, a3 + .5, a3 + 1.4)
    for i in range(5):
        g = grow(cl(k, i + .02, i + .6)); c = (212 + i * 164, 1666)
        if g > .02: round_under(p, c[0], c[1] + 66 * g, 62 * g, 12, .30, 10); p.disc(c, 70 * g, INK); p.disc(c, 63 * g, GOLD * (1 - done) + SAGE * done); g > .8 and p.text(str(i + 1), c, 84, INK if done < .5 else PAPER, 900, anchor='mm')
def shower(p, t, P):
    """behind frosted glass; only the feet are seen, and the water runs over them"""
    page(p); x0, x1, y0, y1, yf = 190, 850, 690, 1560, 1700; hx = 520
    if not hasattr(P, 'blur'):
        A = standing(P); A['hands'] = {q: (np.array([side(q) * .10, -.16, .74]), (side(q) * .9, .1, -.9), palm(P, q, (-side(q) * .30, .15, 1), (0, 1, -.1)), 1) for q in 'LR'}; A['nod'] = 8.; v = View(-12, 6, 545, (0, 0, Z), (hx, yf - 26)); q = Panel(); q.C[:] = hexa('#DCE7E8') * GRAIN; start(P); P.sleeves(1); put(P, A)
        with coloured(SHIRT, hexa('#EFEAE0'), hexa('#C9C4B8')), coloured(PANTS, hexa('#EFEAE0'), hexa('#C9C4B8')): P.only(q, v, *P.meshes); q.press(5, 3, k=v.k)
        P.blur = cv2.GaussianBlur(q.C, (0, 0), 17); fp = Panel(); start(P); P.legs(1); put(P, A); person(P, fp, v, P.shins, outer=5, inner=3.2, hands=''); P.feetC = fp.C; P.feetM = np.clip(np.abs(fp.C - SHEET).sum(-1) / 12, 0, 1)[..., None]; start(P)
    def stage(p):
        poly(p, [(x0 - 60, y0 - 0), (x1 + 60, y0), (x1 + 60, yf), (x0 - 60, yf)], hexa('#E9E1EE'), 0); [p.line([(x, y0), (x, yf)], 2.6, hexa('#C9B8D4')) for x in range(x0 - 60, x1 + 61, 78)]; [p.line([(x0 - 60, y), (x1 + 60, y)], 2.6, hexa('#C9B8D4')) for y in range(y0, yf, 78)]; poly(p, [(x0 - 60, yf - 60), (x1 + 60, yf - 60), (x1 + 100, yf + 30), (x0 - 100, yf + 30)], WHITE, 6); m = np.zeros((HT, W, 1), f32); m[y1 - 30:yf + 30] = 1; p.C = p.C * (1 - P.feetM * m) + P.feetC * P.feetM * m
    once(p, 'stage', stage); poly(p, ring((hx, yf - 14), 210 + 16 * np.sin(t * 3), 0, 360, 60, 26), BLUE, 0, .45); [p.line(ring((hx, yf - 14), r, 0, 360, 60, r * .13), 3.4, WHITE, alpha=1 - r / 230) for r in ((t * 90 + i * 76) % 228 + 6 for i in range(3))]
    m = np.zeros((HT, W, 1), f32); m[y0:y1, x0:x1] = 1; G = P.blur.copy(); w = Panel.__new__(Panel); w.C = np.zeros((HT, W, 3), f32); w.flush(); k = cl(t, .1, .7)
    for i in range(30): xx_ = hx + (i - 14.5) * 13; u = (t * 1.35 + i * .618) % 1; dx = (xx_ - hx) * (1 + .5 * u); y = 800 + u * 760 * 1.0; y < 800 + 820 * k and w.line([(hx + dx, y), (hx + dx * 1.04, y + 86)], 9, np.array([1., 1., 1.], f32))
    B_ = cv2.GaussianBlur(w.C, (0, 0), 5)[..., :1]; G = G * (1 - B_ * .75) + BLUE * B_ * .75; p.C = p.C * (1 - m * .96) + G * m * .96; [p.line([(x0 + 40 + i * 30, y1 - 60 - i * 6), (x0 + 250 + i * 30, y0 + 260 - i * 6)], 9 - i * 4, WHITE, alpha=.55) for i in (0, 1)]
    for i in range(9): u = (t * .22 + i * .37) % 1; dx_ = x0 + 60 + (i * 197) % (x1 - x0 - 120); y = y0 + 90 + u * (y1 - y0 - 140); p.line([(dx_, y - 60 * min(u * 4, 1)), (dx_, y)], 4, WHITE, alpha=.7); p.disc((dx_, y), 7, WHITE)
    q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]; p.line(q, 13, INK); p.line(q, 5, SAGE); poly(p, rrect(x1 - 62, 1130, x1 - 40, 1270, 10), SAGE, 5); [poly(p, rrect(x0 - 14, y, x0 + 22, y + 60, 6), hexa('#C9C2AC'), 5) for y in (800, 1400)]; S.words(p, t, 236, n=1, src='wash, clean', bottom=640)
def clothes(p, t, P):
    """a long shirt on the ironing cloth from above, creased; the iron goes over it once. Scent for men, with a label"""
    page(p); d = S.L[6].t0 - S.L[5].t0; k = soft(t, .2, d * .55); cx = 465
    def cloth_(p): under(p, 472, 1240, 750, 960, .22, 20); poly(p, rrect(80, 740, 850, 1730, 30), hexa('#D9C7E2'), 6); [p.line([(80 + 6, y), (844, y)], 2.4, hexa('#B79BC6')) for y in range(800, 1730, 66)]
    once(p, 'ironcloth', cloth_); body = np.vstack([bez((cx - 62, 800), (cx, 838), (cx + 62, 800)), bez((cx + 62, 800), (cx + 110, 812), (cx + 150, 838), n=10), [(cx + 350, 1080), (cx + 276, 1142), (cx + 158, 1010)], bez((cx + 158, 1010), (cx + 160, 1400), (cx + 196, 1660)), bez((cx + 196, 1660), (cx, 1690), (cx - 196, 1660)), bez((cx - 196, 1660), (cx - 160, 1400), (cx - 158, 1010)), [(cx - 276, 1142), (cx - 350, 1080), (cx - 150, 838)], bez((cx - 150, 838), (cx - 110, 812), (cx - 62, 800), n=10)]); poly(p, body + [8, 12], hexa('#A98CB8'), 0); shaded(p, body, WHITE, hexa('#C9BBD2'), light=(-1, -.4), depth=520, most=.36, line=6)
    p.line(bez((cx - 62, 800), (cx, 872), (cx + 62, 800)), 5); p.line([(cx, 846), (cx, 1130)], 4); p.line([(cx + 26, 836), (cx + 26, 1130), (cx, 1146)], 4); [p.disc((cx + 13, y), 6, SAGE) for y in (890, 960, 1030, 1100)]; [p.line([(cx + s * 334, 1058), (cx + s * 262, 1120)], 3.4) for s in (-1, 1)]; yi = 1640 - 690 * k
    rg = np.random.default_rng(8)
    for i in range(26):  # creases, until the iron has been there
        y = 900 + rg.uniform(0, 740); x = cx + rg.uniform(-130, 110); w = rg.uniform(34, 80); al = float(np.clip((yi - 60 - y) / 60, 0, 1)); al > 0 and p.line(bez((x - w / 2, y), (x, y + rg.uniform(-26, 26)), (x + w / 2, y + rg.uniform(-14, 14)), n=12), 4, hexa('#8E78A0'), alpha=al)
    o = soft(t, d * .55, d * .55 + .75); ix = (cx + 62 * np.sin(k * np.pi * 3)) * (1 - o) + 742 * o; iy = yi * (1 - o) + 1396 * o - 60 * np.sin(np.pi * o); a = 7 * np.cos(k * np.pi * 3) * (1 - o); c_, s_ = np.cos(np.radians(a)), np.sin(np.radians(a)); T = lambda q: np.array([(u * c_ - v * s_ + ix, u * s_ + v * c_ + iy) for u, v in np.asarray(q, float)])
    ir = np.vstack([bez((0, -190), (78, -96), (92, 40), n=20), bez((92, 40), (96, 122), (70, 132), n=10), bez((-70, 132), (-96, 122), (-92, 40), n=10), bez((-92, 40), (-78, -96), (0, -190), n=20)]); poly(p, T(ir) + [9, 15], INK, 0, .30); p.line(bez(T([(0, 120)])[0], (ix + 150, iy + 200), (1100, iy + 60), n=30), 15, INK); p.line(bez(T([(0, 120)])[0], (ix + 150, iy + 200), (1100, iy + 60), n=30), 7, SAGE); poly(p, T(ir), hexa('#C9C2AC'), 7); shaded(p, T(ir * .84 + [0, 2]), SAGE, hexa('#3E2150'), light=(-1, -.3), depth=170, line=4.5); h = T([(0, -66), (0, 100)]); p.line(h + [10, 12], 44, hexa('#3E2150')); p.line(h, 48, INK); p.line(h, 37, hexa('#EDE3F2')); p.line(T([(-9, -62), (-9, 92)]), 5, WHITE); p.disc(T([(0, -108)])[0], 15, INK); p.disc(T([(0, -108)])[0], 10, GOLD)
    if .02 < k < 1: [p.line(bez((ix + dx, iy - 190 + abs(dx) * 1.2), (ix + dx + 16 * np.sin(t * 5 + i), iy - 236 + abs(dx)), (ix + dx - 6, iy - 290 + abs(dx) - 14 * np.sin(t * 4 + i))), 6, WHITE, alpha=.8) for i, dx in enumerate((-66, 0, 66)) if iy > 1010]
    g = grow(cl(t, d * .56, d * .56 + .45))  # the bottle and its label
    if g > .02:
        bx, by = 930, 1700; f = lambda q: np.asarray(q, float) * g + [bx, by]; under(p, bx + 6, by + 4, 170 * g, 26, .3, 12); shaded(p, f(rrect(-84, -230, 84, 0, 26)), hexa('#E7D9A8'), hexa('#B79A4E'), light=(-1, -.3), depth=170); poly(p, f(rrect(-70, -150, 70, -14, 18)), hexa('#EDBE5A'), 0, .9); poly(p, f([(-34, -268), (34, -268), (34, -230), (-34, -230)]), hexa('#C9C2AC'), 5); poly(p, f(rrect(-46, -346, 46, -266, 14)), SAGE, 5.5); p.line(f([(-34, -248), (-96, -196), (-104, -150)]), 4); poly(p, f(rrect(-196, -152, -52, -74, 10)) + [0, 0], WHITE, 5); g > .97 and p.text('men', f([(-124, -112)])[0], 54, INK, 900, anchor='mm')
        q = cl(t, d * .56 + .5, d * .56 + 1.5); [p.disc((bx - 60 - 150 * u * q + 0, by - 306 - 60 * v_ * q - 20 * q), 7 * (1 - q) + 2, SAGE, alpha=1 - q) for u, v_ in ((.3, .1), (.6, 1.), (.7, -.3), (1., .5), (1.1, -.1), (.5, .6), (.9, 1.1))] if 0 < q < 1 else None
    S.words(p, t, 236, n=2, src='best clothes', bottom=660)
ROUTE = np.array([(232, 1606), (232, 1424), (472, 1424), (472, 1160), (716, 1160), (716, 1040)], float)
def town(p):
    """the town from above, like a map"""
    b = (66, 700, 1014, 1760); poly(p, [(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3])], hexa('#F2E3BF'), 0); rg = np.random.default_rng(21); xs, ys = [66, 186, 278, 426, 518, 670, 762, 900, 1014], [700, 1006, 1114, 1206, 1378, 1470, 1560, 1760]
    X = [(66, 186), (278, 426), (518, 670), (762, 1014)]; Yb = [(700, 860), (906, 1114), (1206, 1378), (1470, 1560), (1606, 1760)]
    for i, (x0, x1) in enumerate(X):
        for j, (y0, y1) in enumerate(Yb):
            if (i, j) in ((3, 0), (2, 1), (3, 1), (2, 0)): continue
            poly(p, [(x0 - 8, y0 - 8), (x1 + 8, y0 - 8), (x1 + 8, y1 + 8), (x0 - 8, y1 + 8)], hexa('#E3CB94'), 0); n = max(int((x1 - x0) / 74), 1); w = (x1 - x0) / n
            for u in range(n):
                q = (x0 + u * w + 7, y0 + 7 + rg.uniform(0, 12), x0 + (u + 1) * w - 7, y1 - 7 - rg.uniform(0, 12)); c = [hexa('#D9A06A'), hexa('#E4B98A'), hexa('#C98F6E'), hexa('#D7C08E')][int(rg.integers(4))]; poly(p, [(q[0] + 7, q[1] + 9), (q[2] + 7, q[1] + 9), (q[2] + 7, q[3] + 9), (q[0] + 7, q[3] + 9)], hexa('#C2AC78'), 0); poly(p, [(q[0], q[1]), (q[2], q[1]), (q[2], q[3]), (q[0], q[3])], c, 4.5); ym = (q[1] + q[3]) / 2; p.line([(q[0], ym), (q[2], ym)], 3) if q[3] - q[1] > 90 else None
    for x, y in ((612, 1010), (548, 1064), (640, 740), (120, 884), (352, 884), (352, 1580)): p.disc((x + 5, y + 7), 27, hexa('#C2AC78')); p.disc((x, y), 27, INK); p.disc((x, y), 23, GREEN); p.disc((x - 6, y - 7), 9, hexa('#7FA45E'))
    c = (820, 940); poly(p, [(c[0] - 146 + 12, c[1] - 130 + 14), (c[0] + 146 + 12, c[1] - 130 + 14), (c[0] + 146 + 12, c[1] + 156 + 14), (c[0] - 146 + 12, c[1] + 156 + 14)], hexa('#C2AC78'), 0); poly(p, [(c[0] - 146, c[1] - 130), (c[0] + 146, c[1] - 130), (c[0] + 146, c[1] + 156), (c[0] - 146, c[1] + 156)], WHITE, 6); shaded(p, ring((c[0], c[1] - 10), 92), SAGE, hexa('#3E2150'), depth=130, line=6); p.disc((c[0], c[1] - 10), 11, GOLD); poly(p, [(c[0] - 130, c[1] + 96), (c[0] + 130, c[1] + 96), (c[0] + 130, c[1] + 142), (c[0] - 130, c[1] + 142)], hexa('#E9DDEF'), 4); p.disc((c[0] - 112, c[1] - 96), 25, INK); p.disc((c[0] - 112, c[1] - 96), 19, GOLD); poly(p, [(c[0] - 150, c[1] + 104), (c[0] - 126, c[1] + 104), (c[0] - 126, c[1] + 134), (c[0] - 150, c[1] + 134)], hexa('#8A5A30'), 4)
def early(p, t, P):
    """the way through the town, and all the time there is; the first line of the list is his"""
    page(p); f = rrect(66, 700, 1014, 1760, 24); once(p, 'town', lambda p: (clip(p, f, town), p.line(np.vstack([f, f[:1]]), 7))); k = soft(t, .25, 2.1); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ROUTE, axis=0), axis=1))]; at = np.array([np.interp(k * D[-1], D, ROUTE[:, i]) for i in (0, 1)]); m = D < k * D[-1]; p.line(np.vstack([ROUTE[m], at]), 22, PAPER); p.line(np.vstack([ROUTE[m], at]), 11, RED, dash=(22, 17)); p.disc(ROUTE[0], 22, INK); p.disc(ROUTE[0], 15, RED); p.disc(at, 27, INK); p.disc(at, 20, YOU)
    under(p, 890, 1290, 190, 190, .25, 14); clock(p, 884, 1284, 116, 10.0 + .45 * k, (10.0 + .45 * k, 13.0), hexa('#E3C9EE')); sheet(p, 612, 1500, 832, 1726, 1.0 * soft(t, 2.15, 2.8), t, 3); S.words(p, t, 236, n=3, src='who comes first', bottom=640)
VR = View(200, 47, 246, (-.05, .52, Z), (520, 1290))
def seats(p, t, P):
    """the seated rows from above: not between two shoulders, not over them; round to the free place"""
    page(p); d = S.u(8) - .33 - TURN - .15; a = (200, 47); IN = [(48, 660), (W - 48, 660), (W - 48, HT), (48, HT)]; X5 = (1.16, .58, 0., -.58, -1.16); at = lambda x, y, z=Z: VR(np.array([[x, y, z]]))[0][:2]; dr = soft(t, d * .44, d * .80)
    def base(p): poly(p, on(VR, [(-1.62, 2.55), (1.62, 2.55), (1.62, -1.75), (-1.62, -1.75)]), RUG, 6); [poly(p, on(VR, [(-1.62, y + .36), (1.62, y + .36), (1.62, y + .31), (-1.62, y + .31)]), RUGL, 0) for y in (-1.0, 0., 1.)]; crowd(p, VR, [(pman(P, ('sit', 'cross')[(i + j) % 2], a, 246, WHITES[(i * 2 + j) % 5]), (x, y)) for j, y in enumerate((-1.0, 0., 1.)) for i, x in enumerate(X5) if not (j == 2 and i == 4)])
    once(p, 'seats', lambda p: clip(p, IN, base)); g = on(VR, ring((-1.16, 1.0), .25)); dr < .9 and p.line(np.vstack([g, g[:1]]), 8, GOLD, dash=(18, 12)); s0 = (.30, 2.05)
    if t < d * .44: r = bez(at(*s0, Z + .5), at(.30, 1.0, Z + .9), at(.29, -.55, Z + .55)); k = soft(t, .35, 1.3); p.line(r, 24, PAPER, k); arc(p, r, RED, 15, k, 58); p.cross(at(.30, .42, Z + .75), 92, cl(t, 1.35, 1.75))
    w = bez(s0, (-1.35, 2.35), (-1.16, 1.06), n=40); k2 = soft(t, d * .38, d * .52); k2 > 0 and dr < .98 and (p.line(on(VR, w), 24, PAPER, k2), arc(p, on(VR, w), GREEN, 15, k2, 58)); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(w, axis=0), axis=1))]; q = np.array([np.interp(dr * D[-1], D, w[:, i]) for i in (0, 1)]); e = np.array([np.interp(min(dr + .05, 1) * D[-1], D, w[:, i]) for i in (0, 1)]) - np.array([np.interp(max(dr - .05, 0) * D[-1], D, w[:, i]) for i in (0, 1)]); hd = float(np.degrees(np.arctan2(e[0], -e[1]))) if 0 < dr < 1 else 0.; hq = round(hd / 6) * 6; down_ = soft(t, d * .80, d * .97); c = at(*q)
    if down_ <= 0: ph = int(dr * 2.4 * 12) % 12 / 12; sp = figure(P, f'w{ph:.2f}{hq}' if 0 < dr < 1 else 'upyou', walk(P, ph, .24) if 0 < dr < 1 else posture(P, 'up'), (200 - hq, 47), 246, YOU, dot=YOUD)
    else: sp = figure(P, f's{down_:.2f}', posture(P, 'sit') if down_ >= 1 else rise_(P, 1 - down_), a, 246, YOU, 1 if down_ < .55 else 0, dot=YOUD)
    clip(p, IN, lambda p: put_down(p, sp, c[0], c[1])); down_ > .6 and tick(p, (930, 1640), 74, cl(t, d * .95, d * .95 + .3), GREEN); S.words(p, t, 236, n=4, src='part two people', bottom=640)
def talk(p, t, P):
    """a pulpit of three steps, somebody stands on it and begins; the phone goes face down, and the ripples of its noise die away"""
    page(p); d = S.L[9].t0 - S.L[8].t0; b = d * .42; K_ = 268; v = View(52, 14, K_, (0, 0, Z), (672, 1490)); k = soft(t, b + .3, b + 1.0); IN = rrect(66, 690, 1014, 1770, 24)
    def base(p):
        poly(p, [(66, 690), (1014, 690), (1014, 1240), (66, 1240)], WALL, 0); poly(p, [(66, 1240), (1014, 1240), (1014, 1770), (66, 1770)], RUG, 0); p.line([(66, 1240), (1014, 1240)], 6); [p.line([(66, y), (1014, y)], w, RUGL) for y, w in ((1420, 6), (1610, 8))]
        with coloured(THING, hexa('#C08A55'), hexa('#7A4A22')):
            for i in (2, 1, 0): p.box(v, (0, .62 - i * -.0 + (2 - i) * -.34, Z + .22 * (i + 1) / 2), (.78, .34, .22 * (i + 1)), THING); p.press(5.4, 3.4, k=v.k)
            p.box(v, (0, 1.02, Z + .66 + .42), (.78, .07, .84), THING); p.box(v, (.40, .62, Z + .66 + .20), (.05, .38, .06), THING); p.press(5.4, 3.4, k=v.k)
    once(p, 'pulpit', lambda p: (clip(p, IN, base), p.line(np.vstack([IN, IN[:1]]), 7)))
    M = View(-62, 14, 330, (0, 0, Z), (250, 1650)); poly(p, on(M, [(-.36, .40), (.36, .40), (.36, -.78), (-.36, -.78)]), GOLD, 5); r = round(float(cl(t, b - .1, b + 1.1)) * 14) / 14; bw = round(float(soft(t, .3, 1.3) * (1 - soft(t, b - .8, b - .1))) * 14) / 14  # first a short prayer, then he sits and listens
    X = posture(P, 'sit') if r >= 1 else rise_(P, 1 - r) if r > 0 else posture(P, 'bow') if bw >= 1 else blend(posture(P, 'up'), posture(P, 'bow'), bw); put_down(p, figure(P, f'pr{r:.2f}{bw:.2f}', X, (-62, 14), 330, YOU, 1 if r < .55 else 0, dot=YOUD), 250, 1650)
    if t > b: c = v(np.array([[0, .62, Z + .66]]))[0]; put_down(p, pman(P, 'up', (40, 14), K_, WHITE), c[0], c[1], soft(t, b, b + .4)); [p.line(ring((c[0] - 70, c[1] - 1.50 * K_), r, 145, 215, 24), 7, SAGE, alpha=.9 * (1 - ((t * 1.1 + i * .33) % 1)) * soft(t, b + .5, b + .9)) for i in range(3) for r in (40 + 130 * ((t * 1.1 + i * .33) % 1),)]
    q = soft(t, b + 1.0, b + 1.5); x, y = 640, 1668; [p.line(ring((x, y), 110 + 200 * e, 0, 360, 80, (110 + 200 * e) * .40), 8 * (1 - e) + 1, WHITE, alpha=(1 - e) * .95 * (1 - soft(t, b + 1.3, b + 2.2))) for e in (((t * .8 + i * .34) % 1) for i in range(3))]  # it lies there and calls; then its face is turned down
    for nm in ('pb', 'pf'):
        if not hasattr(P, nm): setattr(P, nm, sprite(lambda z: phone(z, 540, 1200, 1.0, nm == 'pb')))
    im, m, o = P.pb if q > .5 else P.pf; tl = abs(np.cos(np.pi * q)); h_, w_ = im.shape[:2]; e = np.float32([(-.5 * tl - .16, -.24), (.5 * tl - .16, -.24), (.5 * tl + .16, .24), (-.5 * tl + .16, .24)]) * [w_ * 1.05, h_] + [x, y - 40 * np.sin(np.pi * q)]; H_ = cv2.getPerspectiveTransform(np.float32([(0, 0), (w_, 0), (w_, h_), (0, h_)]), np.float32(e)); I_, M_ = (cv2.warpPerspective(np.asarray(z, f32), H_, (W, HT), flags=cv2.INTER_AREA) for z in (im, m[..., 0])); p.C = (p.C * (1 - M_[..., None]) + I_).astype(f32)
    S.words(p, t, 236, n=5, src='then be silent', bottom=640)
def shush(P):
    """sitting, the first finger of the right hand before the lips"""
    A = dict(posture(P, 'cross')); start(P); put(P, A); h = P.joint('head'); A['hands'] = dict(A['hands']); A['hands']['R'] = (np.array([-.045, h[1] - .200, h[2] - .185]), (-.8, .1, -1), palm(P, 'R', (.10, .10, 1), (1, .15, 0)), 1); A['fingers'] = {'R': ((46, 2, 88, 92, 92), 0.), 'L': A['fingers']['L']}; A['look'] = 34.; return A
def whisper(P):
    A = dict(posture(P, 'cross')); start(P); put(P, A); h = P.joint('head'); A['hands'] = dict(A['hands']); A['hands']['R'] = (np.array([-.165, h[1] - .13, h[2] - .19]), (-.9, .2, -1), palm(P, 'R', (.12, -.05, 1), (.8, .9, 0)), 1); A['fingers'] = {'R': ((12, 10, 10, 12, 14), 0.), 'L': A['fingers']['L']}; A['look'] = -34.; A['nod'] = 4.; return A
def quiet(p, t, P):
    """two friends: the one who talks, and the one who hushes him. Both bubbles are crossed out"""
    page(p); a = S.u(10); K_ = 560; v = View(0, 7, K_, (0, 0, Z), (516, 1690)); xs = (.44, -.44); once(p, 'rugq', lambda p: (poly(p, [(48, 1570), (W - 48, 1570), (W - 48, 1790), (48, 1790)], RUG, 6), [p.line([(48, y), (W - 48, y)], 7, RUGL) for y in (1592, 1768)]))
    L = figure(P, 'whisper', whisper(P) if not hasattr(P, 'wA') else P.wA, (0, 7), K_, WHITES[1], 0); R = figure(P, 'shush', shush(P) if not hasattr(P, 'sA') else P.sA, (0, 7), K_, YOU, 0, dot=YOUD); put_down(p, L, 516 - .47 * K_, 1690); put_down(p, R, 516 + .47 * K_, 1690); g = grow(cl(t, .2, .55)); c = p.C.copy()
    if g > .02: bubble(p, (92, 716, 470, 900), (278, 1010)); rg = np.random.default_rng(int(t * 5)); u = np.linspace(0, 1, 70); [p.line(np.stack([136 + u * 290 * min(cl(t, .3 + j * .5, 1.3 + j * .5), 1) + 1, 772 + j * 66 + 15 * np.sin(u * 40 + j * 2 + t * 2) * np.sin(u * 9 + j)], 1), 7, SAGE) for j in (0, 1) if t > .45 + j * .5]
    w = cl(t, 1.7, 2.1)
    if w > 0: bubble(p, (566, 716, 948, 900), (782, 1010), hexa('#FBE3A6')); p.text('SHH', (757, 816), 118, INK, 900, anchor='mm')
    p.cross((280, 808), 104, cl(t, 1.25, 1.6)); p.cross((757, 808), 104, cl(t, a + .3, a + .7) if t > a else 0); S.words(p, t, 236, src='idle talk', bottom=660, rows=3)
def week(p, t, P):
    """seven days under dust; a hand with a cloth goes over them once; then the list is back, its lines still empty"""
    page(p); a = S.u(12); go = soft(t, a - .25, a + .45); d = a; k = soft(t, .7, d - .7); xs = [70 + i * 133 for i in range(7)]; y0, y1 = 1010, 1230; X = -140 + 1230 * k; names = ('Sat', 'Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri'); c = p.C.copy()
    if go < 1:
        def base(p): [(poly(p, rrect(x + 6, y0 + 9, x + 126, y1 + 9, 12), hexa('#CDBFA0'), 0), poly(p, rrect(x, y0, x + 120, y1, 12), WHITE if i < 6 else hexa('#FBE3A6'), 6), poly(p, rrect(x, y0, x + 120, y0 + 66, 12), SAGE if i < 6 else GOLD, 5), p.text(names[i], (x + 60, y0 + 36), 48, PAPER if i < 6 else INK, 900, anchor='mm')) for i, x in enumerate(xs)]
        once(p, 'week', base); m = np.clip((np.arange(W) - X - 60 * np.sin(np.arange(HT)[:, None] * .021)) / 70, 0, 1).astype(f32); b = np.zeros((HT, W), f32); [b.__setitem__(np.s_[y0 - 3:y1 + 4, x - 3:x + 124], 1) for x in xs]; n_ = np.clip(.62 + .16 * K._n + .35 * (K._fine - .5), .25, .92); al = (m * b * n_)[..., None]; p.C = p.C * (1 - al) + hexa('#8C7F66') * al
        s_ = P.wiper if hasattr(P, 'wiper') else hand_only(P, wiping(P), View(180, 74, 1500, (0, -.40, 0), (540, 1200)), 'R', sleeve=False); P.wiper = s_; hy = 1130 + 26 * np.sin(k * 22); cq = lambda e: np.asarray(e, float) + [X, hy]; X < 1230 and (poly(p, cq([(-118, -128), (96, -140), (128, 96), (-92, 118)]) + [8, 14], INK, 0, .25), shaded(p, cq([(-118, -128), (96, -140), (128, 96), (-92, 118)]), hexa('#EDE3F2'), hexa('#B79BC6'), depth=300, line=6), p.line(cq([(-100, 60), (110, 40)]), 3.4, SAGE), p.line(cq([(-104, 82), (112, 62)]), 3.4, SAGE), put_down(p, s_, X + 6, hy + 60), sleeve_off(p, (X + 78, hy + 186), (.50, .87), 176, 320, WHITE, hexa('#9C86AC')))
        rg = np.random.default_rng(3); [p.disc((X + 90 + rg.uniform(0, 120), y1 + 20 + ((t * 170 + rg.uniform(0, 300)) % 300)), rg.uniform(3, 7), hexa('#8C7F66'), alpha=.7) for _ in range(12)] if 0 < k < 1 else None
        k >= 1 and tick(p, (516, 1430), 96, cl(t, d - .7, d - .3), GREEN)
    if go > 0:
        q = c.copy(); w = p.C; p.C = q; sheet(p, 300, 760, 730, 1700, 0, t, 7, first=0); d2 = 62 + (1700 - 760 - 70) / 7 * 0; hop = min(int(max(t - a - 1.0, 0) / .42), 3); y = 760 + 62 + (3 - hop) * (870 / 7); t > a + .6 and p.line(ring((354, y), 50), 10, RED); t > a + 2.6 and p.text('?', (590, 760 + 62), 104, RED, 900, anchor='mm', alpha=soft(t, a + 2.6, a + 2.9)); p.C = (w * (1 - go) + p.C * go).astype(f32)
    S.words(p, t, 236, src='week is forgiven' if t < a - .1 else None, bottom=660)
def wiping(P): A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands']['R'] = (np.array([-.02, -.33, .02]), (-.8, .9, .3), palm(P, 'R', (.10, -1, -.02), (0, 0, -1)), 1); A['fingers'] = {'R': (5., 6.), 'L': (9., 0.)}; return A
STEPS = S.steps([(0, listed), (4, shower), (5, clothes), (6, early), (7, seats), (8, talk), (9, quiet), (11, week)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): page(p); return K.COVER(p)
