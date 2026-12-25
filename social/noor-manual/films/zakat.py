"""how-zakat: a till receipt that runs up out of the page, line by line, from TO PAY to PAID. Second ink: the green of a banknote.
The surprise: where the stamp stood, something grows through the paper."""
from more import *
inks(second='#4F7A2F', paper='#FBF6E6', mat='#6F9A4C', matline='#34541C'); TURN = .9; S = Script('how-zakat', 16, hold={2: .9, 3: 1.6, 6: 1.0, 7: .9, 8: 1.0, 9: .8, 10: 1.6, 11: 1.5, 12: .4, 13: 1.0, 15: 1.8}); BODY = Body; FILL[PANTS], DOT[PANTS] = hexa('#5E6B58'), hexa('#323B2E'); Z = FLOOR
YOU, YOUD = hexa('#F2B53C'), hexa('#B5731A'); X0, X1 = 26, W - 26; TABLE, TABLED = hexa('#A8BE82'), hexa('#7E985A')
def table(): C = TABLE * GRAIN; C[:, ::1] = C; return C.astype(f32)
TAB = table()
def zig(y, up=1): n = 27; x = np.linspace(X0, X1, 2 * n + 1); return np.stack([x, y + np.where(np.arange(2 * n + 1) % 2, -22 * up, 0)], 1)
def strip(p, top=None, bottom=None):
    """the paper of the receipt over the table; top, bottom = where it is torn"""
    def draw(p):
        y0, y1 = (zig(top) if top else np.array([(X0, -20.), (X1, -20.)])), (zig(bottom, -1) if bottom else np.array([(X0, HT + 20.), (X1, HT + 20.)])); q = np.vstack([y0, y1[::-1]]); s = q + [9, 12]; m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(s * 8)], 255, cv2.LINE_AA, 3); m = cv2.GaussianBlur((m / 255.).astype(f32), (0, 0), 7)[..., None] * .35; p.C = TAB * (1 - m) + INK * m; m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(q * 8)], 255, cv2.LINE_AA, 3); m = (m / 255.).astype(f32)[..., None]; p.C = (p.C * (1 - m) + SHEET * m).astype(f32); p.line(q[:len(y0)], 5) if top else None; p.line(y1, 5) if bottom else None; ya, yb = top or -20, bottom or HT + 20; p.line([(X0, ya), (X0, yb)], 5); p.line([(X1, ya), (X1, yb)], 5); [p.disc((x, y), 8, TABLED) for x in (X0 + 22, X1 - 22) for y in range(20, HT, 60) if ya + 10 < y < yb - 10]
    return once(p, f'strip{top}{bottom}', draw)
def feed(a, b, x, n=0):
    """the receipt runs on: the paper goes up, the next part comes after it. The table stays where it is"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    d = int(HT * x); out = TAB.copy(); r = np.s_[:, X0 - 3:X1 + 12]; out[:HT - d][r] = a[d:][r]; out[HT - d:][r] = b[:d][r]; y = HT - d
    for q in range(X0 + 14, X1 - 14, 34): out[max(y - 2, 0):y + 2, q:q + 18] = SAGE
    return out
MOVE = feed
def bill(p, t, P, paid=False):
    """TO PAY: two empty lines where the names should be"""
    p.text('TO PAY', (516, 800), 128, INK, 900, anchor='mm'); [p.line([(96, y), (936, y)], w, INK, dash=(20, 14) if w < 6 else None) for y, w in ((716, 6), (886, 4))]
def asking(P): A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands']['R'] = (np.array([-.02, -.33, .02]), (-.8, .9, -.3), palm(P, 'R', (.10, -1, -.02), (0, 0, 1)), 1); A['fingers'] = {'R': (16., 1.), 'L': (9., 0.)}; return A
def palmup(P, a=-22, k=1380): 
    if not hasattr(P, 'ph'): P.ph = hand_only(P, asking(P), View(180 + a, 74, k, (0, -.40, 0), (540, 1200)), 'R', sleeve=False)
    return P.ph
def owed(p, t, P):
    """the bill, the stamp, and then the two who are named"""
    strip(p, top=52); a1, a2 = S.u(1), S.u(2); q = cl(t, .62, .80); z = 1 + .9 * (1 - q); c0 = p.C; bill(p, t, P)
    names = ('someone who asks', 'someone who goes without')
    for i, y in enumerate((1040, 1240)):
        k = soft(t, a2 + (.1, 1.2)[i], a2 + (.8, 2.2)[i]); p.line([(96, y + 46), (936, y + 46)], 5, SAGE); p.text(f'{i + 1}', (118, y), 74, SAGE, 900, anchor='mm'); T = names[i]; T = T[:int(round(len(T) * k))]; T and p.text(T, (188, y), 58, INK, 800, anchor='lm')
    k1 = soft(t, a1, a1 + .5); k1 > 0 and [p.line([(80, y), (952, y)], 12, GOLD, k1, alpha=.0) for y in ()]
    if q > 0:
        r = P.st if hasattr(P, 'st') else rubber('ONCE|A YEAR', RED, 122, -11); P.st = r; put_down(p, turn_sprite(r, 0, z) if z > 1.01 else r, 660, 1480, .35 + .65 * q); sh = 9 * np.exp(-(t - .8) * 9) * np.sin((t - .8) * 70) if t > .8 else 0
        if abs(sh) > .4: p.C = np.roll(p.C, int(round(sh)), 0)
    for i in range(3): y = 1700 + i * 60; p.line([(96, y), (936 - 200 * (i % 2), y)], 5, SAGE, alpha=.35)
    S.words(p, t, 236, size=112, src=None if t < a1 - .1 else 'known right', bottom=650)
def oneday(p, t, P):
    """thirty nights of a month with their moons; one is ringed, and again a year later"""
    strip(p); d = S.u(4) - TURN - .35; f = soft(t, d * .52, d * .52 + .7); xs = [156 + i * 144 for i in range(6)]; ys = [930 + i * 142 for i in range(5)]
    def sheet(p, n):
        round_under(p, 516, 1700, 400, 20, .3, 14); poly(p, rrect(60, 716, 972, 1660, 22), WHITE, 7); poly(p, rrect(60, 716, 972, 836, 22), SAGE, 6); [p.disc((x, 716), 15, INK) for x in range(140, 940, 80)]; [moon(p, x, y, 46, i * 6 + j + 1.) for i, y in enumerate(ys) for j, x in enumerate(xs)]; [(p.disc((516 + (i - .5) * 80, 778), 20, INK), p.disc((516 + (i - .5) * 80, 778), 14, GOLD if i == n else hexa('#8FA873'))) for i in (0, 1)]
    if f <= 0: sheet(p, 0)
    elif f >= 1: sheet(p, 1)
    else:  # this year's sheet goes up over the edge, next year's is under it
        sheet(p, 1); under_ = p.C.copy(); q = Panel(); q.C = under_.copy(); sheet(q, 0); p.line(ring((xs[2], ys[1]), 66), 13, RED); q.line(ring((xs[2], ys[1]), 66), 13, RED); h = np.cos(f * np.pi * .5); y0, y1 = 716, 1668; H_ = cv2.getPerspectiveTransform(np.float32([(56, y0), (976, y0), (976, y1), (56, y1)]), np.float32([(56, y0), (976, y0), (976 + 60 * (1 - h), y0 + (y1 - y0) * h), (56 - 60 * (1 - h), y0 + (y1 - y0) * h)])); m = np.zeros((HT, W), f32); m[y0 - 6:y1, 56:976] = 1; I_ = cv2.warpPerspective(q.C, H_, (W, HT)); M_ = cv2.warpPerspective(m, H_, (W, HT))[..., None]; p.C = (p.C * (1 - M_) + I_ * (.72 + .28 * h) * M_).astype(f32)
    k = cl(t, .8, 1.4) if f <= 0 else 1. if f >= 1 else 0; k > 0 and p.line(ring((xs[2], ys[1]), 66, -100, 262), 13, RED, k); S.words(p, t, 236, n=1, src='held for a year', bottom=650)
def home_(p, x, y, s=1., a=1.): T = lambda q: np.asarray(q, float) * s + [x, y]; poly(p, T([(-70, -84), (70, -84), (70, 0), (-70, 0)]), hexa('#EAD9B4'), 5, a); poly(p, T([(-90, -80), (0, -154), (90, -80)]), hexa('#B65A3C'), 5, a); poly(p, T([(-16, -52), (20, -52), (20, 0), (-16, 0)]), WOOD, 4, a); return poly(p, T([(36, -62), (58, -62), (58, -36), (36, -36)]), hexa('#BFDCE0'), 4, a)
def car_(p, x, y, s=1., a=1.):
    T = lambda q: np.asarray(q, float) * s + [x, y]; b = np.vstack([[(-104, -22), (-104, -56)], bez((-104, -56), (-66, -66), (-52, -70), n=8), bez((-52, -70), (-34, -112), (0, -112), n=10), bez((0, -112), (38, -112), (58, -70), n=10), bez((58, -70), (104, -64), (106, -36), n=8), [(106, -22)]]); poly(p, T(b), hexa('#5C8FA8'), 5, a); poly(p, T([(-38, -72), (-24, -100), (-4, -100), (-4, -72)]), WHITE, 4, a); poly(p, T([(6, -72), (6, -100), (24, -98), (42, -72)]), WHITE, 4, a); [(p.disc(T([(u, -18)])[0], 25 * s, INK, alpha=a), p.disc(T([(u, -18)])[0], 11 * s, LIGHTGREY, alpha=a)) for u in (-58, 60)]; return p
def coat_(p, x, y, s=1., a=1.):
    T = lambda q: np.asarray(q, float) * s + [x, y]; poly(p, T([(-26, -146), (-54, -136), (-92, -58), (-66, -46), (-48, -84), (-52, 0), (52, 0), (48, -84), (66, -46), (92, -58), (54, -136), (26, -146), (0, -118)]), hexa('#7E6A9A'), 5, a); p.line(T([(0, -118), (0, 0)]), 4, alpha=a); [p.disc(T([(12, u)])[0], 4.5 * s, INK, alpha=a) for u in (-92, -64, -36)]; return p.line(T([(-26, -146), (0, -160), (26, -146)]), 4, alpha=a)
def necklace(p, x, y, s=1., a=1.):
    c = ring((x, y - 92 * s), 72 * s, -40, 220, 40, 88 * s); p.line(c, 13 * s, INK, alpha=a); p.line(c, 6 * s, GOLD, alpha=a); [coin(p, *c[i], 11 * s, a) for i in range(6, 36, 4)]; return coin(p, x, y - 0 * s, 25 * s, a)
def box_(p, x, y, w, h, col): poly(p, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], col, 5); poly(p, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w * .42, y - h * 1.18), (x - w * .42, y - h * 1.18)], mix(col, WHITE, .4), 5); return poly(p, [(x - w * .09, y - h), (x + w * .09, y - h), (x + w * .09, y - h * .55), (x - w * .09, y - h * .55)], WHITE, 3.5)
def addup(p, t, P):
    """a kitchen scale takes what counts; what does not count stays beside it"""
    strip(p); a5, a6 = S.u(5), S.u(6); d = a5; it = [(.35, 0), (1.0, 1), (1.6, 2), (2.2, 3), (2.8, 4)]; load = sum(soft(t, a + .3, a + .5) for a, _ in it) / 5; cx, y = 516, 1000 + 16 * load
    round_under(p, cx, 1200, 220, 16, .3, 12); shaded(p, [(cx - 130, 1062), (cx + 130, 1062), (cx + 190, 1196), (cx - 190, 1196)], hexa('#C9503A'), hexa('#7E2A1C'), light=(-.6, -.6), depth=330, line=7); p.line([(cx, y + 20), (cx, 1062)], 34, INK); p.line([(cx, y + 20), (cx, 1062)], 22, LIGHTGREY); p.disc((cx, 1130), 60, INK); p.disc((cx, 1130), 53, WHITE); th = np.radians(-220 + 250 * load); [p.line([(cx + np.cos(w) * 42, 1130 + np.sin(w) * 42), (cx + np.cos(w) * 50, 1130 + np.sin(w) * 50)], 4) for w in np.radians(np.linspace(-220, 40, 9))]; p.line([(cx, 1130), (cx + np.cos(th) * 42, 1130 + np.sin(th) * 42)], 8, RED); p.disc((cx, 1130), 8, INK)
    pan = np.vstack([[(cx - 330, y - 16), (cx + 330, y - 16)], bez((cx + 330, y - 16), (cx + 300, y + 26), (cx + 200, y + 26), n=10), bez((cx - 200, y + 26), (cx - 300, y + 26), (cx - 330, y - 16), n=10)])
    def drop_(i): u = cl(t, it[i][0], it[i][0] + .34); return None if u <= 0 else y - 16 - (1 - u ** 2) * 420
    for i, f in enumerate((lambda b: [note(p, cx - 216 + (j % 2) * 8, b - 22 - j * 20, 210, 46, (-1.5, 1.5)[j % 2]) for j in range(5)], lambda b: [coin(p, cx - 60, b - 12 - j * 17, 44, 1., .36) for j in range(6)], lambda b: ingot(p, cx + 62, b, 140, 62), lambda b: ingot(p, cx + 62, b - 84, 128, 56, None, False), lambda b: (box_(p, cx + 216, b, 120, 86, hexa('#D9A56E')), box_(p, cx + 206, b - 100, 92, 66, hexa('#C08A55'))))):
        b = drop_(i); b is not None and b > 640 and f(b)
    poly(p, pan, hexa('#E3E0D2'), 7)
    if t > a5 - .1:
        for i, f in enumerate((home_, car_, coat_)): g = cl(t, a5 + .3 + i * .5, a5 + .6 + i * .5); xi = 160 + i * 215; g > 0 and (f(p, xi, 1452, 1.0 * grow(g) + .01), p.cross((xi, 1378), 78, cl(t, a5 + .8 + i * .5, a5 + 1.15 + i * .5)))
    g = cl(t, a6 + .2, a6 + .6); g > 0 and (necklace(p, 846, 1430, .98 * grow(g) + .01), p.text('?', (846, 1346), 96, INK, 900, anchor='mm', alpha=cl(t, a6 + .6, a6 + .8)))
    k = soft(t, a5 + 1.2, a5 + 1.8); k > 0 and (p.line([(96, 1492), (936, 1492)], 3, SAGE, alpha=k), p.text('Farm crops and animals have their own count.|With debts, ask a scholar.', (96, 1504), 38, SAGE, 700, lead=1.12, alpha=k)); S.words(p, t, 236, n=2, src='one in forty' if t < a5 - .1 else 'horse' if t < a6 - .1 else 'jewellery', bottom=640)
def weigh(p, t, P):
    """a plain balance: your pile against the line"""
    strip(p); a8, a9 = S.u(8), S.u(9); K_ = [(0, 13, 1.), (1.1, 13, 1.), (1.7, -12, 1.), (a8 - .1, -12, 1.), (a8 + .4, 12, .50), (a8 + 1.2, 12, .50), (a8 + 1.8, -11, .50), (a9 - .1, -11, .50), (a9 + .6, 13, .16), (99, 13, .16)]; T_ = [k[0] for k in K_]; e = lambda i: float(np.interp(t, T_, [k[i] for k in K_])); an, big = e(1), e(2); wob = 1.6 * np.sin(t * 5) * np.exp(-1.2 * min(abs(t - x) for x in (1.7, a8 + 1.8, a9 + .6) if t >= x)) if t > 1.7 else 0.; th = np.radians(an + wob); c = np.array([516., 860.]); L = 292.
    round_under(p, 516, 1560, 200, 20, .3, 14); shaded(p, [(500, 850), (532, 850), (544, 1500), (488, 1500)], WOOD, WOODD, light=(-1, 0), depth=50, line=6); shaded(p, np.vstack([[(356, 1552)], bez((356, 1552), (400, 1496), (516, 1490), n=12), bez((516, 1490), (632, 1496), (676, 1552), n=12)]), WOOD, WOODD, line=6); u = np.array([np.cos(th), np.sin(th)]); l, r = c + u * L, c - u * L  # an > 0: the right arm goes down
    p.line([l, r], 34, INK); p.line([l, r], 21, SAGE); p.disc(c, 32, INK); p.disc(c, 23, GOLD); [p.disc(q, 12, INK) for q in (l, r)]; left, right = (r, l); base = [q + [0, 400] for q in (left, right)]
    for q, b in zip((left, right), base): [p.line([q, b + [s * 128, 0]], 4) for s in (-1, 1)]
    lb, rb = base; n_ = big; pile = [(0, 0, 1), (1, 0, 1), (0, 1, .5), (1, 1, .5), (2, 0, 1), (2, 1, .5)]; m = int(round(n_ * 9)); [note(p, lb[0] - 40 + (j % 2) * 6, lb[1] - 20 - j * 19, 168, 42, (-1.5, 1.5)[j % 2]) for j in range(m)]; [coin(p, lb[0] + 92, lb[1] - 12 - j * 16, 34, 1., .36) for j in range(max(int(round(n_ * 8)), 1))]
    s_ = soft(t, a8 + .95, a8 + 1.25); s_ < 1 and ingot(p, rb[0], rb[1] - 0 - 500 * s_ * 0, 218, 100, '85 g', True, 74, 1 - s_); s_ > 0 and ingot(p, rb[0], rb[1], 236, 116, '595 g', False, 74, s_)
    for b in base: poly(p, np.vstack([[(b[0] - 142, b[1]), (b[0] + 142, b[1])], bez((b[0] + 142, b[1]), (b[0] + 100, b[1] + 58), (b[0], b[1] + 58), n=14), bez((b[0], b[1] + 58), (b[0] - 100, b[1] + 58), (b[0] - 142, b[1]), n=14)]), hexa('#E3E0D2'), 6)
    if t < a8: tick(p, (246, 760), 66, cl(t, 1.8, 2.15), GREEN)
    elif t < a9 - .1: a_ = cl(t, a8 + .4, a8 + .6) if t < a8 + 1.0 else 0; p.cross((246, 760), 62, a_) if a_ > 0 else None; tick(p, (246, 760), 66, cl(t, a8 + 1.9, a8 + 2.25), GREEN)
    else: g = grow(cl(t, a9 + .7, a9 + 1.05)); g > .03 and (p.disc((230, 1420), 112 * g, INK), p.disc((230, 1420), 103 * g, WHITE), p.text('0', (230, 1428), int(150 * g) + 1, INK, 900, anchor='mm'))
    S.words(p, t, 236, n=3, src='85 grams' if t < a8 - .1 else '595' if t < a9 - .1 else '85 grams', bottom=640)
def twelve(p, t, P):
    """twelve moons, and under each what you have: always above the line"""
    strip(p); d = S.u(11) - TURN - .35; hs = [330, 400, 370, 300, 250, 270, 340, 420, 460, 390, 350, 430]; yb, yl = 1530, 1360; p.line([(70, yb), (962, yb)], 7)
    for i in range(12):
        x = 108 + i * 74.2; k = soft(t, .25 + i * (d - 1.4) / 12, .25 + i * (d - 1.4) / 12 + .4); y = yb - hs[i] * k
        if k > 0: shaded(p, [(x - 28, yb), (x + 28, yb), (x + 28, y), (x - 28, y)], hexa('#A9C78B'), SAGE, light=(-1, -.4), depth=80, line=5); [p.line([(x - 28, q), (x + 28, q)], 2.6, SAGE) for q in np.arange(yb - 26, y + 8, -26)]
        moon(p, x, 850 + 96 * (i % 2), 40, .01 + 14.7 * k, 5); k > .5 and p.text(str(i + 1), (x, 926 + 84 * (i % 2)), 44, INK, 900, anchor='mm') if False else None
    p.line([(60, yl), (972, yl)], 12, PAPER); p.line([(60, yl), (972, yl)], 8, RED, dash=(26, 15)); tick(p, (516, 1650), 74, cl(t, d - .9, d - .5), GREEN); S.words(p, t, 236, n=4, src='full lunar year', bottom=650)
KEYS = [('7', '8', '9', '÷'), ('4', '5', '6', 'x'), ('1', '2', '3', '+'), ('0', 'C', '.', '=')]; PRESS = ['4', '0', '0', '0', '0', '÷', '4', '0', '=']
def sums(p, t, P):
    """a pocket calculator from the front; the keys go down one after another"""
    strip(p); d = S.u(12) - TURN - .35; x0, y0 = 196, 690; T = [.5 + i * (d - 1.9) / 9 for i in range(9)]; n = sum(t > q + .10 for q in T); down_ = next((k for k, q in zip(range(9), T) if q <= t < q + .24), None); under(p, 520, 1130, 660, 880, .3, 20); shaded(p, rrect(x0, y0, x0 + 640, y0 + 880, 44), hexa('#5F7F45'), hexa('#34541C'), light=(-.7, -.7), depth=1100, most=.45, line=8); poly(p, rrect(x0 + 44, y0 + 40, x0 + 596, y0 + 208, 16), hexa('#DDE8C6'), 6)
    a_ = '40000' if n >= 5 else '40000'[:n]; txt = '1000' if n >= 9 else a_ + (' ÷' if n >= 6 else '') + (' 4' if n == 7 else ' 40' if n == 8 else ''); txt and p.text(txt, (x0 + 572, y0 + 130), (110 if n < 6 else 84) if n < 9 else 128, INK, 900, anchor='rm')
    lab = None if down_ is None else PRESS[down_]
    for i, row in enumerate(KEYS):
        for j, c in enumerate(row):
            x, y = x0 + 44 + j * 141, y0 + 244 + i * 152; on_ = c == lab; col = GOLD if c == '=' else hexa('#C9503A') if c == 'C' else hexa('#CFE0B4') if j == 3 else WHITE; dy = 9 if on_ else 0; poly(p, rrect(x, y + 12, x + 128, y + 138, 20), hexa('#24380F'), 0); poly(p, rrect(x, y + dy, x + 128, y + 126 + dy, 20), col * (.9 if on_ else 1), 5)
            if c in '+x÷=':
                m = np.array([x + 64, y + 63 + dy]); c in '+' and [p.line([m - v, m + v], 12) for v in (np.array([26, 0]), np.array([0, 26]))]; c == 'x' and [p.line([m - v, m + v], 12) for v in (np.array([20, 20]), np.array([20, -20]))]; c == '÷' and (p.line([m - [28, 0], m + [28, 0]], 12), p.disc(m - [0, 24], 9, INK), p.disc(m + [0, 24], 9, INK)); c == '=' and [p.line([m + [-26, o], m + [26, o]], 12) for o in (-12, 12)]
            else: p.text(c, (x + 64, y + 68 + dy), 82, PAPER if c == 'C' else INK, 900, anchor='mm')
    n >= 9 and [coin(p, 246 + i * 60, 1700, 44 * grow(cl(t, T[8] + .3 + i * .05, T[8] + .6 + i * .05)) + .1) for i in range(10)] if False else None; S.words(p, t, 236, n=5, src='one in forty', bottom=640)
def give(p, t, P):
    """the money goes to an open hand; the list has eight lines and the first is gold. The own household is not on it"""
    strip(p); a = S.u(13); g = soft(t, a - .2, a + .4); c = p.C.copy()
    if g < 1:
        k = soft(t, .2, 1.2); y1 = 700 + 850 * k; under(p, 262, (700 + y1) / 2 + 12, 330, y1 - 700, .26, 14); poly(p, [(96, 700), (424, 700), (424, y1), (96, y1)], WHITE, 6); [(p.line([(170, y), (396, y)], 5, SAGE if i else GOLD, alpha=1), i == 0 and p.line([(170, y - 4), (396, y - 4)], 24, GOLD, soft(t, 1.3, 1.9)), p.text(str(i + 1), (134, y - 14), 56, INK if i == 0 else SAGE, 900, anchor='mm')) for i, y in enumerate(range(790, 1520, 100)) if y < y1 - 14]; p.line(np.stack([np.linspace(88, 432, 30), np.full(30, y1)], 1), 22, INK); p.line(np.stack([np.linspace(92, 428, 30), np.full(30, y1)], 1), 11, WHITE)
        h = palmup(P); hc = np.array([630., 1330.]); put_down(p, h, *hc); sleeve_off(p, hc + [196, 92], (.74, .67), 168, 300, hexa('#C9B79A'), hexa('#7E6A4C'))
        for i in range(5):
            u = cl(t, .9 + i * .32, 1.5 + i * .32)
            if u > 0: q = bez((560, 640), (640, 900), hc + [(66, 116, 82, 128, 98)[i], (-52, -34, 8, 22, -14)[i]], n=30)[int(u * 29)]; coin(p, *q, 42)
    if g > 0:
        w = p.C; p.C = c.copy(); x0, x1 = 400, 960; yb = 1500; poly(p, [(x0, 1010), (x1, 1010), (x1, yb), (x0, yb)], hexa('#EFE0BC'), 7); poly(p, [(x0 - 56, 1016), ((x0 + x1) / 2, 770), (x1 + 40, 1016)], hexa('#B65A3C'), 7)
        for x, sp, s in ((486, figure(sister('#7A5C8E', '#E6D2B0'), 'mum', standing(P), (8, 4), 240), 1.), (612, pman(P, 'up', (-6, 4), 256, hexa('#8E9C86')), 1.), (742, pman(P, 'up', (6, 4), 256, YOU, dot=YOUD), .62), (858, pman(P, 'up', (-10, 4), 256, hexa('#C9705A')), .5)): put_down(p, sp, x, yb - 8, 1., s)
        [coin(p, 150, 1484 - j * 20, 58, 1., .36) for j in range(6)]; r = bez((190, 1300), (290, 1180), (384, 1210), n=30); arc(p, r, RED, 17, cl(t, a + .7, a + 1.3), 56); p.cross((288, 1220), 84, cl(t, a + 1.35, a + 1.75)); p.C = (w * (1 - g) + p.C * g).astype(f32)
    S.words(p, t, 236, n=6, src='who may receive' if t < a - .1 else 'parents', bottom=650)
def paid(p, t, P):
    """the same bill, stamped PAID; and something grows through the paper"""
    strip(p, bottom=1846); a = S.u(15); bill(p, t, P); [(p.text(str(i + 1), (118, y), 74, SAGE, 900, anchor='mm'), p.line([(96, y + 46), (936, y + 46)], 5, SAGE), p.text(('someone who asks', 'someone who goes without')[i], (188, y), 58, INK, 800, anchor='lm')) for i, y in enumerate((1040, 1240))]; q = cl(t, .55, .73); z = 1 + .9 * (1 - q)
    if q > 0:
        r = P.pd if hasattr(P, 'pd') else rubber('PAID', SAGE, 190, -9); P.pd = r; put_down(p, turn_sprite(r, 0, z) if z > 1.01 else r, 372, 1500, .35 + .65 * q)
    k = soft(t, a - .5, a + 3.4); b = np.array([842., 1716.])
    if k > 0:
        o = soft(t, a - .5, a + .1); [poly(p, np.array([b + [np.cos(w) * 12, np.sin(w) * 6], b + [np.cos(w + .5) * 58 * o, np.sin(w + .5) * 24 * o - 26 * o], b + [np.cos(w + 1.) * 12, np.sin(w + 1.) * 6]]), WHITE, 4.5) for w in np.linspace(0, 6.28, 7)[:-1]]; poly(p, ring(b, 40 * o + 1, 0, 360, 30, 15 * o + 1), hexa('#4A3A20'), 4)
        st = bez(b, b + [18, -170], b + [-14 + 12 * np.sin(t * 1.4) * k, -330], n=60); m = max(int(59 * k), 2); p.line(st[:m], 19, INK); p.line(st[:m], 10, hexa('#7FA84E'))
        for i, (at, s, L) in enumerate(((.30, 1, 112), (.44, -1, 124), (.62, 1, 104), (.76, -1, 96), (.985, 1, 86), (.985, -1, 80))):
            u = grow(cl(k, at, min(at + .22, 1.0))) if at < .98 else grow(cl(t, a + 2.9, a + 3.5))
            if u > .03: c = st[int(at * 59)]; e = c + np.array([s * L * .86, -L * .62]) * u; n = np.array([.55 * s, 1.]) * L * .24 * u; q_ = np.vstack([bez(c, (c + e) / 2 - n * 1.0, e, n=14), bez(e, (c + e) / 2 + n * .8, c, n=14)]); shaded(p, q_, hexa('#8FBF5A'), SAGE, light=(-.4, -1), depth=70, pitch=8, line=5); p.line([c, c + (e - c) * .8], 3)
    S.words(p, t, 236, size=122 if t < a - .1 else 108, src=None if t < a - .1 else 'replaces', bottom=650)
STEPS = S.steps([(0, owed), (3, oneday), (4, addup), (7, weigh), (10, twelve), (11, sums), (12, give), (14, paid)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): strip(p); return K.COVER(p)
