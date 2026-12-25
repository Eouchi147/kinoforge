"""how-iftar: breaking the fast. Every page is a sheet that stands before the evening sky, and it goes down like the sun does; the sky above the sheets
gets darker from page to page, but nobody waits for it. Second ink: the brown of dates. The surprise: the words after the first drink are drawn as veins that fill with water."""
from more import *
inks(second='#7A3B1E', paper='#FAEDD8', mat='#B4553A', matline='#6E2A18'); TURN = .85; S = Script('how-iftar', 13, hold={0: .9, 4: 1.0, 5: 1.1, 7: 1.0, 9: 1.2, 10: 1.3, 12: 1.8}); BODY = Body; FILL[PANTS], DOT[PANTS] = hexa('#6A5A60'), hexa('#3C3038'); Z = FLOOR
YOU, YOUD = hexa('#F2B53C'), hexa('#B5731A'); TOPY = 104; CLOTH, CLOTHD = hexa('#C96A4A'), hexa('#8E3E26'); CREAM, CREAMD = hexa('#EFDDB4'), hexa('#B99B62')
SKYT, SKYL = [(0, '#8FBFCF'), (.3, '#8E93B4'), (.65, '#4C4A7C'), (1, '#1F2747')], [(0, '#FBC065'), (.3, '#F08D45'), (.65, '#C2604A'), (1, '#4A3F66')]
def eve(): return float(np.interp(S.base + S.tt, [0, 3, S.end * .5, S.end], [0, .22, .6, 1.]))
def stars(p, x0, x1, y0, y1, a, n=26, seed=1): [p.disc((x0 + w[0] * (x1 - x0), y0 + w[1] * (y1 - y0)), 2.4 + 3 * w[2], hexa('#FBF0CF'), alpha=float(np.clip(a * 1.6 - w[2] * .6, 0, 1))) for w in (np.random.default_rng(seed + i).uniform(0, 1, 3) for i in range(n))] if a > .02 else None
def page(p, t):
    """the sky over the edge of the sheet"""
    S.tt = t; e = eve(); T, L = ramp(e, SKYT), ramp(e, SKYL); wash_sky(p, 0, TOPY + 40, T, L); stars(p, 0, W, 6, TOPY - 8, cl(e, .62, 1.), 24); q = np.vstack([[(-20, HT + 20), (-20, TOPY + 46)], ring((46, TOPY + 46), 46, 180, 270, 12), ring((W - 46, TOPY + 46), 46, 270, 360, 12), [(W + 20, TOPY + 46), (W + 20, HT + 20)]]); poly(p, q + [0, -9], INK, 0, .22); c = p.C.copy(); m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(q * 8)], 255, cv2.LINE_AA, 3); m = (m / 255.).astype(f32)[..., None]; p.C = c * (1 - m) + SHEET * m; p.line(q, 6); return p
def sink(a, b, x, n=0):
    """the sheet goes down like the sun, straight, behind the edge of the page; the next one stands behind it"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    d = int(HT * x); y0 = TOPY - 4; k = float(np.sin(np.pi * x)); out = b.copy(); Y = np.arange(HT, dtype=f32); s = np.where(Y < y0 + d, .30 * k * np.exp(-(y0 + d - Y) / 90.), 0)[:, None, None]; out = out * (1 - s) + hexa('#3A2010') * s; n_ = HT - y0 - d
    if n_ > 0:
        src = a[y0:y0 + n_]; m = np.ones((n_, W, 1), f32); r = 50; yy, xx = np.mgrid[0:min(r, n_), 0:r]; c = np.clip(r - np.hypot(r - xx, r - yy) + .5, 0, 1)[..., None]; m[:min(r, n_), :r] = c; m[:min(r, n_), W - r:] = c[:, ::-1]; out[y0 + d:] = out[y0 + d:] * (1 - m) + src * m
    return out.astype(f32)
MOVE = sink
def bowl(p, x, y, r, st=None):
    """a wooden bowl on the ground, barley drink in it, a spoon that leans on its rim; st = how far the spoon has gone round"""
    e = .30; h = r * .62; round_under(p, x + 30, y - 4, r * .92, r * .20, .36, 16); L, R = bez((x - r, y - h), (x - r * .96, y - h * .15), (x - r * .42, y), n=24), bez((x + r * .42, y), (x + r * .96, y - h * .15), (x + r, y - h), n=24); shaded(p, np.vstack([L, ring((x, y), r * .42, 180, 0, 20, r * .10)[:, :], R, ring((x, y - h), r, 0, -180, 40, r * e)]), WOOD, WOODD, light=(.6, -.7), depth=r * 1.3, most=.6, line=7)
    for f, w in ((.62, 5), (.36, 5)): p.line(np.stack([np.linspace(x - r * (.93 - .20 * (1 - f)), x + r * (.93 - .20 * (1 - f)), 40), y - h * f + r * .24 * np.sin(np.linspace(0, np.pi, 40))], 1), w, WOODD)
    poly(p, ring((x, y - h), r, 0, 360, 90, r * e), hexa('#D9A56E'), 7); poly(p, ring((x, y - h + r * .02), r * .90, 0, 360, 90, r * .90 * e), WOODD, 4); q = ring((x, y - h + r * .055), r * .845, 0, 360, 90, r * .845 * e); poly(p, q, CREAM, 4.5); th = np.radians(-40 + 360 * (st or 0)); c = np.array([x, y - h + r * .055])
    if st: [p.line(np.stack([c[0] + np.cos(th - w) * r * (f + .05 * w), c[1] + np.sin(th - w) * r * e * (f + .05 * w)], 1), 5, CREAMD, alpha=min(st * 4, 1)) for f, l in ((.30, 3.6), (.48, 3.0), (.64, 2.3)) for w in (np.linspace(.15, l, 40),)]
    for i in range(14): w = np.random.default_rng(i).uniform(0, 1, 2); a_ = w[0] * 6.28 + (st or 0) * 5; p.disc((c[0] + np.cos(a_) * r * .74 * w[1] ** .5, c[1] + np.sin(a_) * r * .74 * e * w[1] ** .5), 4, CREAMD)
    tip = c + np.array([np.cos(th) * r * .40, np.sin(th) * r * .40 * e]); rim = np.array([x + np.cos(th) * r * .97, y - h + np.sin(th) * r * .97 * e]); up = rim + np.array([(rim - tip)[0] * .55, (rim - tip)[1] * .5 - r * .62]); d = unit(up - tip); p.line([tip, up], 30, INK); p.line([tip, up], 19, hexa('#D9A56E')); p.disc(up, 19, INK); p.disc(up, 13, hexa('#D9A56E')); poly(p, ring(tip + [0, 4], r * .15, 0, 360, 40, r * .15 * e * 1.3), CREAM, 0); p.line(ring(tip + [0, 4], r * .15, 0, 360, 40, r * .15 * e * 1.3), 4, CREAMD); return p
def saddlebag(p, x, y, s=1.):
    """a woven bag from a saddle, standing on the ground"""
    T = lambda q: np.asarray(q, float) * s + [x, y]; under(p, x + 20, y - 4, 330 * s, 36, .32, 18); b = T(np.vstack([[(-150, -300)], bez((-150, -300), (-186, -120), (-160, -8), n=16), bez((-160, -8), (0, 12), (160, -8), n=16), bez((160, -8), (186, -120), (150, -300), n=16), bez((150, -300), (0, -322), (-150, -300), n=16)])); clip(p, b, lambda p: [poly(p, T([(-200, y0), (200, y0), (200, y1), (-200, y1)]), c, 4) for y0, y1, c in ((-330, -248, hexa('#8E3E26')), (-248, -206, GOLD), (-206, -120, hexa('#E8D3A4')), (-120, -82, SAGE), (-82, 20, hexa('#8E3E26')))]); zz = np.stack([np.linspace(-170, 170, 15), -163 + 26 * (np.arange(15) % 2 * 2 - 1)], 1); p.line(T(zz), 9 * s, hexa('#8E3E26')); shaded(p, b, None, INK, light=(.7, -.2), depth=420 * s, most=.34, line=7) if False else p.line(np.vstack([b, b[:1]]), 7); poly(p, T([(-158, -316), (158, -316), (150, -214), (0, -150), (-150, -214)]), WOOD, 6); p.line(T([(-128, -224), (0, -172), (128, -224)]), 3.4, dash=(12, 9)); p.disc(T([(0, -188)])[0], 13 * s, INK); p.disc(T([(0, -188)])[0], 8 * s, GOLD); p.line(T(bez((-120, -314), (0, -470), (120, -314))), 24 * s, INK); p.line(T(bez((-120, -314), (0, -470), (120, -314))), 14 * s, WOOD)
    for i in range(6): q = T([(-140 + i * 56, 0)])[0]; p.line([q, q + [(-3 + i) * 2, 34 * s]], 13 * s, INK); p.line([q, q + [(-3 + i) * 2, 34 * s]], 7 * s, GOLD if i % 2 else SAGE)
    return p
def gone(p, t, P):
    """the sun slides under the land; the bowl, the bag, the sky still bright. Nobody is there"""
    page(p, t); a3, a4 = S.u(3), S.u(4); e = eve(); Yh = 1130; y0 = 700; b = [(0, y0), (W, y0), (W, Yh), (0, Yh)]; T, L = ramp(e * .8, SKYT), ramp(e * .8, SKYL); sy = float(np.interp(t, [0, 2.4, 3], [Yh - 70, Yh + 190, Yh + 230])); sx = 700
    def sky(p):
        wash_sky(p, y0, Yh, T, L); g = soft(t, a3, a3 + .6) * (1 - soft(t, a4 - .2, a4 + .3))
        g > .01 and tint(p, (0, y0, W, Yh), hexa('#FFE2A0'), .45 * g)
        sy < Yh + 196 and (p.disc((sx, sy), 196, INK), p.disc((sx, sy), 188, hexa('#F2862E')), p.disc((sx - 22, sy - 26), 128, hexa('#F9B04C')))
    clip(p, b, sky); hills = np.vstack([[(0, Yh)], np.stack([np.linspace(0, 520, 40), Yh - 26 * np.sin(np.linspace(0, np.pi, 40)) ** 2 - 12 * np.sin(np.linspace(0, 9, 40)) ** 2], 1), [(520, Yh)]]); poly(p, hills, hexa('#A7713F'), 5); poly(p, [(0, Yh), (W, Yh), (W, HT), (0, HT)], hexa('#D9AE72') * (1 - .16 * e), 0); p.line([(0, Yh), (W, Yh)], 7); p.line([(0, y0), (W, y0)], 6); [p.line(bez((x, y), (x + 60, y - 11), (x + 130, y), n=9), 3.6, hexa('#A97B42')) for x, y in ((60, 1230), (300, 1200), (930, 1250), (40, 1690), (560, 1760), (840, 1700), (250, 1830))]
    f = lambda q: q; saddlebag(p, 826, 1560, 1.08); st = soft(t, a4 + 1.2, S.u(5) - TURN - .2) * 1.6 if t > a4 + 1.2 else 0.; bowl(p, 372, 1660, 292, st); g = grow(cl(t, a3 + .25, a3 + .6)) * (1 - soft(t, a4 - .2, a4 + .1)); g > .5 and (bubble(p, (560, 740, 964, 930), (1062, 1010)), p.disc((674, 835), 57, INK), p.disc((674, 835), 51, GOLD), [p.line([(674 + np.cos(w) * 66, 835 + np.sin(w) * 66), (674 + np.cos(w) * 82, 835 + np.sin(w) * 82)], 8, GOLD) for w in np.linspace(0, 6.283, 13)[:-1]], p.text('?', (850, 838), 150, INK, 900, anchor='mm')); a1 = S.u(1); S.words(p, t, 236, size=112 if t < a1 - .1 else 108, src=None if t < a1 - .1 else 'journey' if t < S.u(2) - .1 else 'mix us', bottom=660)
def edge(p, t, P):
    """three windows on one horizon: the last rim, no rim, the dark"""
    page(p, t); Yh, y0, y1 = 1330, 740, 1610; X = ((60, 360), (376, 676), (692, 992)); marks = ((.55, 0), (1.35, 1), (2.3, 0)); d = S.u(6) - TURN; sy = float(np.interp(t, [0, 1.2], [Yh + 130, Yh + 178]))
    for i, (x0, x1) in enumerate(X):
        q = rrect(x0, y0, x1, y1, 26); e = (.12, .30, 1.)[i]; on_ = i == 1 and t > 1.35
        def draw(p):
            wash_sky(p, y0, Yh, ramp(e, SKYT), ramp(e, SKYL), (x0, x1)); i == 2 and stars(p, x0, x1, y0 + 10, Yh - 60, 1., 40, 9); i == 0 and (p.disc((x0 + 150, sy), 204, INK), p.disc((x0 + 150, sy), 196, hexa('#F2862E'))); poly(p, [(x0, Yh), (x1, Yh), (x1, y1), (x0, y1)], mix(hexa('#D9AE72'), hexa('#6A5A66'), (0, .12, .8)[i]), 0); p.line([(x0, Yh), (x1, Yh)], 7)
        clip(p, q, draw); p.line(np.vstack([q, q[:1]]), 14 if on_ else 7, INK); on_ and p.line(np.vstack([q, q[:1]]), 7, GOLD); xm = (x0 + x1) / 2; k = cl(t, marks[i][0], marks[i][0] + .35); tick(p, (xm, 1716), 74, k, GREEN) if marks[i][1] else p.cross((xm, 1716), 72, k)
    S.words(p, t, 236, n=1, src='delay', bottom=660)
D1 = [(-86, -62, 24), (22, -92, 68), (96, -18, -30), (-28, 6, -8), (-104, 48, 80), (58, 74, 14), (-20, 100, -40)]
def tray(p): round_under(p, 522, 1316, 482, 482, .34, 20); shaded(p, ring((516, 1290), 486), hexa('#D8A35A'), hexa('#8E5A24'), light=(-.5, -.8), depth=900, most=.42, line=8); p.line(ring((516, 1290), 452), 5); p.line(ring((516, 1290), 432), 4, hexa('#8E5A24')); [p.line([(516 + np.cos(a) * 440, 1290 + np.sin(a) * 440), (516 + np.cos(a) * 466, 1290 + np.sin(a) * 466)], 6, hexa('#8E5A24')) for a in np.linspace(0, 2 * np.pi, 61)[:-1]]
C1, C2, C3 = (330, 1120), (722, 1160), (508, 1558)
def eat(p, t, P):
    """the tray from above: fresh dates, or dry ones, or water; what is not there passes you on to the next"""
    page(p, t); a = S.u(7); d = S.L[7].t1 - S.L[7].t0; n1, n2 = a + .15, a + d * .50; once(p, 'tray%d' % 0, lambda p: (setattr(p, 'C', p.C), tray(p))) if False else tray(p); dish(p, *C1, 196, WHITE, SAGE); dish(p, *C2, 180, hexa('#EFE0BE'), GOLD); g = grow(cl(t, .1, .5))
    [date(p, C1[0] + x * 1.0, C1[1] + y * 1.0, a_, 104, True, 1 - cl(t, n1 + i * .07, n1 + i * .07 + .3)) for i, (x, y, a_) in enumerate(D1)]; [date(p, C2[0] + x * .9, C2[1] + y * .9, -a_ + 20, 92, False, 1 - cl(t, n2 + i * .06, n2 + i * .06 + .3)) for i, (x, y, a_) in enumerate(D1)]
    if t < n1:
        for i, j in enumerate((3, 1, 5)): k = cl(t, 1.5 + i * .3, 1.9 + i * .3); x, y, a_ = D1[j]; k > 0 and p.line(turned(ring((0, 0), 66, -90, 270, 50, 44), a_, (C1[0] + x, C1[1] + y)), 9, RED, k)
    x, y = C3; round_under(p, x + 8, y + 12, 130, 130, .30, 10); p.disc(C3, 134, INK); p.disc(C3, 127, WHITE); p.disc(C3, 110, INK); p.disc(C3, 105, BLUE); [p.line(ring(C3, r), 4, WHITE, alpha=1 - r / 105) for r in ((t * 34 + i * 35) % 105 + 2 for i in range(3))]; p.line(ring(C3, 84, 200, 260, 20), 8, WHITE)
    k1, k2 = soft(t, n1 + .5, n1 + 1.1), soft(t, n2 + .5, n2 + 1.1); r1 = bez((C1[0] + 60, C1[1] - 60), (540, 900), (C2[0] - 70, C2[1] - 80)); r2 = bez((C2[0] + 10, C2[1] + 70), (800, 1500), (C3[0] + 150, C3[1] + 0)); [(p.line(r, 28, WHITE, k * .94), arc(p, r, RED, 17, k, 60)) for r, k in ((r1, k1), (r2, k2)) if k > .05]
    S.words(p, t, 236, n=2, src='name' if t < a - .1 else 'fresh dates', bottom=660)
def veins():
    """the ways the water takes, from the mouth down: (path, begins, ends, width)"""
    c = np.array([516., 0]); L = [(bez((516, 1010), (520, 1100), (516, 1200)), 0., 1., 26)]
    for s in (-1, 1):
        q = lambda *a: [np.array([516 + s * x, y], float) for x, y in a]
        L += [(bez(*q((0, 1190), (30, 1236), (112, 1246))), 1., 1.35, 19), (bez(*q((108, 1246), (182, 1250), (196, 1340))), 1.3, 1.65, 15), (bez(*q((196, 1336), (208, 1400), (200, 1476))), 1.6, 2., 12), (bez(*q((0, 1196), (12, 1290), (62, 1370))), 1., 1.4, 19), (bez(*q((60, 1366), (86, 1440), (74, 1560))), 1.35, 1.75, 14), (bez(*q((30, 1310), (24, 1420), (18, 1600))), 1.25, 1.8, 12), (bez(*q((62, 1372), (118, 1400), (142, 1490))), 1.4, 1.85, 10), (bez(*q((74, 1500), (110, 1550), (120, 1640))), 1.65, 2., 9), (bez(*q((112, 1246), (122, 1300), (150, 1360))), 1.35, 1.75, 9), (bez(*q((196, 1370), (172, 1410), (168, 1450))), 1.75, 2., 7), (bez(*q((6, 1130), (34, 1030), (36, 930))), .55, .95, 9), (bez(*q((22, 1420), (46, 1480), (44, 1560))), 1.6, 2., 8)]
    return L
def thirst(p, t, P):
    """a plain person, cut open like a drawing of a machine: as the words are said the water goes down and out into every branch"""
    page(p, t); a = S.u(9); T = take_words(S, 9) if t > a - .5 else None; T = take_words(S, 9); n = len(T) - 1; w = float(np.interp(t, [a - .2, T[min(2, n)], T[min(4, n)] + .1], [0, 1., 2.05])) if t > a - .2 else 0.; g = soft(t, T[min(4, n)], T[min(4, n)] + .6)
    if not hasattr(P, 'bust'): A = standing(P); P.bust = outline_of(P, 'bust', A, (0, 2), 620) * 1.30
    c = P.bust; c = c - [0, c[:, 1].min()] + [516, 862]; IN = [(0, 780), (W, 780), (W, 1690), (0, 1690)]
    def man(p):
        poly(p, c + [10, 12], hexa('#DCC7A4'), 0); poly(p, c, WHITE, 0)
        clip(p, c, lambda p: ways(p)); p.line(np.vstack([c, c[:1]]), 8)
    def ways(p):
        for q, b0, b1, r in P.vn: p.line(q, r + 7, hexa('#C9A98A')); p.line(q, r, hexa('#F1E2CC'))
        for q, b0, b1, r in P.vn: k = cl(w, b0, b1); k > 0 and (p.line(q, r + 7, hexa('#2F7FA3'), k), p.line(q, r, BLUE, k))
        for q, b0, b1, r in P.vn: w > b1 and r > 12 and [p.disc(q[int(((t * .7 + j * .5) % 1) * 39)], r * .26, WHITE) for j in (0, 1)]
    if not hasattr(P, 'vn'): P.vn = veins()
    clip(p, IN, man); poly(p, [(0, 1690), (W, 1690), (W, HT), (0, HT)], CLOTH, 0); p.line([(0, 1690), (W, 1690)], 8); [p.line([(0, y), (W, y)], w_, GOLD) for y, w_ in ((1880, 8), (1902, 4))]; [poly(p, [(x - 22, 1845), (x, 1823), (x + 22, 1845), (x, 1867)], GOLD, 0) for x in range(30, W, 84)]; under(p, 886, 1772, 170, 26, .3, 10); cup(p, 876, 1770, 1.25, .78 * (1 - cl(w, 0, 1.1)) + .0); stone(p, 742, 1776, -16, 74)
    if g > 0: q = (222, 1130); e = grow(g); p.disc(q, 92 * e, INK); p.disc(q, 84 * e, GOLD); p.line(ring(q, 68 * e), 5, INK); g > .7 and tick(p, q, 46, cl(g, .7, 1.), INK)
    S.words(p, t, 236, n=3 if t < a - .1 else None, src='words after', bottom=660)
VK = 318; VP = View(-52, 34, VK, (0, 0, Z), (540, 1420)); CT, MT = -.70 * VP.r[:2] + np.array([-.06, -.07]), .92 * VP.r[:2] + np.array([.14, .18]); FILL[MAT], DOT[MAT] = hexa('#7C5A78'), hexa('#E9B04A')
def covered(p, x, y, r, lift, col, t):
    """a hot dish under a cloth cover"""
    e = .56; dish(p, x, y, r, WHITE, SAGE, e); poly(p, ring((x, y), r * .74, 0, 360, 60, r * .74 * e), hexa('#D98A3C'), 4); u = lift * r * 1.25; h = r * .92; q = np.vstack([ring((x, y - u), r * .86, 0, 180, 30, r * .86 * e), bez((x - r * .86, y - u), (x - r * .74, y - u - h * 1.1), (x, y - u - h), n=20), bez((x, y - u - h), (x + r * .74, y - u - h * 1.1), (x + r * .86, y - u), n=20)]); al = max(1 - 1.7 * lift, 0); al > .02 and (shaded(p, q, col, col * .6, light=(-.6, -.8), depth=r * 1.7, line=5, alpha=al), p.line(ring((x, y - u - h * .30), r * .84, 8, 172, 30, r * .5 * e), 5, col * .55, alpha=al), p.disc((x, y - u - h - 6), r * .13, INK, alpha=al), p.disc((x, y - u - h - 6), r * .08, GOLD, alpha=al))
    if lift > .3 or lift == 0: [p.line(bez((x + o, y - u - h - 26 if lift == 0 else y - 20), (x + o + 24 * np.sin(t * 2.4 + i), y - u - h - 70 if lift == 0 else y - 80), (x + o - 6, y - u - h - 116 if lift == 0 else y - 130)), 5, SAGE, alpha=.45) for i, o in enumerate((-r * .3, r * .3))]
    return p
def pray(p, t, P):
    """the hot dishes wait under their covers; first the carpet, then back to the table"""
    page(p, t); d = S.u(11) - TURN - .33; v = VP; q = lambda c, w, h: on(v, [(c[0] - w, c[1] - h), (c[0] + w, c[1] - h), (c[0] + w, c[1] + h), (c[0] - w, c[1] + h)]); poly(p, q(CT, .62, .80) + [0, 9], hexa('#C2AC88'), 0); poly(p, q(CT, .62, .80), CLOTH, 6); a_ = q(CT, .55, .73); p.line(np.vstack([a_, a_[:1]]), 6, GOLD); a_ = q(CT, .52, .70); p.line(np.vstack([a_, a_[:1]]), 3, GOLD); poly(p, q(MT, .36, .62), FILL[MAT], 6); a_ = q(MT, .31, .57); p.line(np.vstack([a_, a_[:1]]), 4, DOT[MAT]); lf = soft(t, d * .84, d)
    at = lambda x, y: on(v, [(CT[0] + x, CT[1] + y)])[0]; L = [((-.22, .42), 84, SAGE), ((.24, .02), 96, GREEN), ((-.20, -.36), 84, hexa('#C08A55'))]
    for (x, y), r, col in sorted(L, key=lambda e: at(*e[0])[1]): covered(p, *at(x, y), r, lf, col, t)
    k = [(0, 'up'), (.55, 'raise_'), (.95, 'raise_'), (1.45, 'fold'), (d * .52, 'fold'), (d * .52 + .7, 'bow'), (d * .82, 'bow'), (d * .82 + .7, 'up')]; i = max(j for j in range(len(k)) if k[j][0] <= t); u = 0 if i == len(k) - 1 else float(ease(cl(t, k[i][0], k[i + 1][0]))); u = round(u * 10) / 10; n0, n1 = k[i][1], k[min(i + 1, len(k) - 1)][1]; X = posture(P, n0) if u <= 0 or n0 == n1 else posture(P, n1) if u >= 1 else blend(posture(P, n0), posture(P, n1), u); nm = n0 if u <= 0 or n0 == n1 else n1 if u >= 1 else f'{n0}{n1}{u}'; m = on(v, [MT])[0]; put_down(p, figure(P, 'pr' + nm, X, (-52, 34), VK, YOU, dot=YOUD), *m)
    c = at(0, 0); r1 = bez((c[0] + 10, c[1] - 210), (c[0] + 150, c[1] - 640), (m[0] - 120, m[1] - 150)); r2 = bez((m[0] - 40, m[1] + 170), (m[0] - 200, m[1] + 380), (c[0] + 90, c[1] + 290)); k1, k2 = soft(t, .15, .9), soft(t, d * .70, d * .86); [(p.line(r, 28, PAPER, k_), arc(p, r, cc, 17, k_, 60), k_ > .95 and (p.disc(r[18], 44, INK), p.disc(r[18], 38, WHITE, str(n_), INK, 60))) for r, k_, cc, n_ in ((r1, k1, RED, 1), (r2, k2, GREEN, 2)) if k_ > .05]
    S.words(p, t, 236, n=4, src='before the prayer', bottom=640)
def offering(P): A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands']['R'] = (np.array([-.02, -.33, .02]), (-.8, .9, .3), palm(P, 'R', (.10, -1, -.02), (0, 0, -1)), 1); A['fingers'] = {'R': (9., 1.), 'L': (9., 0.)}; return A
def meal(p, x, y, r):
    """a full plate from above: rice, bread, dates, a piece of green"""
    dish(p, x, y, r, WHITE, SAGE); rg = np.random.default_rng(4); q = ring((x - r * .20, y + r * .16), r * .46, 0, 360, 40); q = q + rg.normal(0, r * .012, q.shape); shaded(p, q, hexa('#F4E3B4'), hexa('#C9A860'), depth=r, line=5); [p.line(turned([(-6, 0), (6, 0)], rg.uniform(0, 180), (x - r * .20 + np.cos(w) * r * .38 * f, y + r * .16 + np.sin(w) * r * .38 * f)), 4, hexa('#B08C48')) for w, f in rg.uniform(0, 1, (26, 2)) * [6.28, 1]]; shaded(p, np.vstack([ring((x + r * .30, y - r * .26), r * .36, -150, 60, 30)]), hexa('#DDA45C'), hexa('#9A6228'), depth=r * .7, line=5); [p.line([(x + r * (.20 + .13 * i), y - r * (.42 - .05 * i)), (x + r * (.28 + .13 * i), y - r * (.28 - .05 * i))], 4, hexa('#9A6228')) for i in range(3)]; [date(p, x + r * a, y + r * b, c, r * .34, True) for a, b, c in ((.46, .26, 40), (.30, .48, -10), (.60, .06, 80))]; [poly(p, turned(np.stack([np.cos(u := np.linspace(0, 6.28, 20)) * r * .14, np.sin(u) * r * .055], 1), c, (x + r * a, y + r * b)), GREEN, 4) for a, b, c in ((-.40, -.42, 30), (-.22, -.50, -20), (-.52, -.26, 70))]; return p
def feed(p, t, P):
    """the table from above; one more plate comes in, pushed by a hand, and the first is as full as before"""
    page(p, t); a = S.u(12); q = rrect(58, 700, 974, 1860, 30)
    def cloth_(p): poly(p, q, CLOTH, 0); [p.line(rrect(58 + i, 700 + i, 974 - i, 1860 - i, 26)[:-1], w, GOLD) for i, w in ((30, 7), (46, 4))]; [poly(p, [(x - 20, y), (x, y - 20), (x + 20, y), (x, y + 20)], hexa('#D98060'), 0) for i, x in enumerate(range(150, 940, 92)) for y in range(800 + (i % 2) * 46, 1800, 92)]
    clip(p, q, cloth_); p.line(np.vstack([q, q[:1]]), 7); A, B = (324, 1090), np.array([690., 1470.]); k = soft(t, .5, 2.3); c = B + np.array([560, 640]) * (1 - k); meal(p, *A, 236)
    back = soft(t, 2.7, 3.6); out_ = np.array([620, 700]) * back
    if t < 3.7:
        h = P.of if hasattr(P, 'of') else hand_only(P, offering(P), View(180 - 22, 74, 1380, (0, -.40, 0), (540, 1200)), 'R', sleeve=False); P.of = h; meal(p, *c, 236); hc = c + [210, 236] + out_; put_down(p, h, *hc); sleeve_off(p, hc + [96, 130], (.62, .78), 164, 300, hexa('#EFE3CF'), hexa('#A98A68'))
    else: meal(p, *c, 236)
    for i, (x, y) in enumerate(((160, 1420), (420, 1420))) if t > a - .1 else (): g = grow(cl(t, a + .1 + i * .5, a + .45 + i * .5)); g > .02 and (p.disc((x + 40, y + 330), 82 * g, INK), p.disc((x + 40, y + 330), 74 * g, GOLD), p.line(ring((x + 40, y + 330), 60 * g), 5, INK))
    if t > a + .9: [p.line([(308, 1738 + o), (352, 1738 + o)], 13, WHITE) for o in (0, 26)]
    d = S.L[12].t1 - S.base; tick(p, (536, 906), 66, cl(t, d - 1.3, d - .9), WHITE) if t > d - 1.3 else None; S.words(p, t, 236, src='feeds', bottom=660)
STEPS = S.steps([(0, gone), (5, edge), (6, eat), (8, thirst), (10, pray), (11, feed)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): S.base, S.tt = S.end, 9.; page(p, 9.); return K.COVER(p)
