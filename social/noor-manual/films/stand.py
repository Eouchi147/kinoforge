"""how-stand: how to stand in prayer. The pages open like two doors from the middle. Second ink: night blue.
The surprise: the film begins on a page printed in reverse, light lines on night blue, and turns to morning paper; a tall measure sheet folds out beside the raised hands."""
from kit import *
inks(second='#4A5A8C', paper='#F6EEDD', mat='#E9B04A'); MOVE = gate; TURN = .85; S = Script('how-stand', 12, hold={3: .5, 6: .3, 9: .5, 11: 1.2}); BODY = Body; NIGHT = hexa('#1F2747'); PALE = hexa('#E9E2CC'); LAMP = hexa('#F2B84B'); LEATHER = hexa('#C08A55')
Z = FLOOR
def floor(p, y=1560, col=INK, w=6): return p.line([(40, y), (1040, y)], w, col)
def sole(cx, cy, L, sd, rot_=0.):
    """the outline of a sandal seen from above, the toe up; sd -1 = left"""
    k = np.array([(-.17, -.02), (-.185, -.28), (-.10, -.47), (.06, -.49), (.185, -.37), (.20, -.15), (.145, .10), (.15, .32), (.08, .47), (-.05, .49), (-.145, .38), (-.15, .14)]) * L; t = np.linspace(0, 1, len(k) + 1); from_ = np.vstack([k, k[:1]]); f = __import__('scipy.interpolate', fromlist=['x']).CubicSpline(t, from_, bc_type='periodic'); q = f(np.linspace(0, 1, 90)); q[:, 0] *= -sd; a = np.radians(rot_); return q @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + [cx, cy]
def sandals(p, cx, cy, L=300, line=INK, col=LEATHER, dot=hexa('#8A5A30'), a=1.):
    """a pair of plain leather sandals side by side, nobody in them"""
    for sd in (-1, 1):
        x = cx + sd * L * .235; q = sole(x, cy, L, sd, sd * 3); shaded(p, q + [7, 9], dot, dot, line=0, most=0); shaded(p, q, col, dot, depth=L * .4, line=0, most=.42); p.line(np.vstack([q, q[:1]]), 6, line); c = np.array([x, cy]); q2 = c + (q - c) * .86; p.line(np.vstack([q2, q2[:1]]), 2.6, line, dash=(9, 8))
        toe = c + np.array([-sd * L * .055, -L * .31]); band = lambda a, b, h: bez(c + np.array(a) * L, c + np.array(h) * L, c + np.array(b) * L, n=24)
        for w, k in ((34, line), (24, col)): p.line(band((-sd * .19, -.03), (sd * .185, -.06), (0, -.20)), w, k); p.line(np.vstack([toe, c + np.array([0, -.125]) * L]), w * .55, k)
        for w, k in ((26, line), (16, col)): p.line(band((-.150, .20), (.150, .20), (0, .10)), w, k)
        p.disc(toe, 11, line); p.disc(toe, 6, col)
    return p
def lamp(p, x, y, s=1., oil=1., flame=1., t=0., line=INK):
    """a small clay oil lamp standing on the floor"""
    b = np.vstack([bez((x - 88 * s, y - 40 * s), (x - 70 * s, y), (x - 30 * s, y)), bez((x + 34 * s, y), (x + 78 * s, y - 4 * s), (x + 142 * s, y - 62 * s)), bez((x + 128 * s, y - 80 * s), (x + 70 * s, y - 84 * s), (x + 30 * s, y - 88 * s)), bez((x - 40 * s, y - 88 * s), (x - 88 * s, y - 84 * s), (x - 88 * s, y - 40 * s))]); shaded(p, b, hexa('#C97E4C'), hexa('#7A3F1F'), depth=70 * s, line=0); p.line(np.vstack([b, b[:1]]), 6, line); p.line(ring((x - 108 * s, y - 46 * s), 26 * s, 60, 300, 30), 12, line); p.line(ring((x - 108 * s, y - 46 * s), 26 * s, 60, 300, 30), 5, hexa('#C97E4C'))
    poly(p, ring((x - 6 * s, y - 86 * s), 34 * s, 0, 360, 40, 9 * s), hexa('#2A1A10'), 4); poly(p, ring((x - 6 * s, y - 83 * s), 28 * s * oil + 2, 0, 360, 40, 6 * s * oil + 1), GOLD, 0)
    if flame > .02: h = (74 + 5 * np.sin(t * 11) + 3 * np.sin(t * 17)) * s * flame; w = 22 * s * flame ** .6; c = np.array([x + 138 * s, y - 72 * s]); sw = 5 * np.sin(t * 6); q = np.vstack([bez(c, c + [w * 1.5, -h * .35], c + [sw, -h]), bez(c + [sw, -h], c + [-w * 1.5, -h * .35], c)]); poly(p, q, LAMP, 4.5); poly(p, np.vstack([bez(c + [0, -4], c + [w * .7, -h * .25], c + [sw * .5, -h * .56]), bez(c + [sw * .5, -h * .56], c + [-w * .7, -h * .25], c + [0, -4])]), WHITE, 0)
    return p
def hourglass(p, x, y, s, run, turn, line=INK, paper=WHITE):
    """run 0..1: how much sand has fallen; turn in degrees"""
    a = np.radians(turn); R = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]); T = lambda q: np.asarray(q, float) * s @ R + [x, y]; h, w = 150, 78; side_ = lambda q: np.vstack([bez((q * w * .86, -h), (q * w * .98, -44), (q * 9, 0), n=24), bez((q * 9, 0), (q * w * .98, 44), (q * w * .86, h), n=24)]); L, Rr = side_(-1), side_(1); poly(p, T(np.vstack([L, Rr[::-1]])), paper, 0, .16 if paper is not WHITE else 1.)
    ed = lambda yy: np.interp(yy, Rr[:, 1], Rr[:, 0]) * .90; top = -h * (1 - run) * .86; yy = np.linspace(top, -2, 20); run < .98 and poly(p, T(np.vstack([np.stack([ed(yy), yy], 1), np.stack([-ed(yy), yy], 1)[::-1]])), GOLD, 0); lv = h - h * .80 * run ** .8; yy = np.linspace(lv, h, 20)
    if run > .02: pk = max(lv - 20, 8); poly(p, T(np.vstack([np.stack([ed(yy), yy], 1), np.stack([-ed(yy), yy], 1)[::-1], [(0, pk)]])), GOLD, 0)
    if .01 < run < .98 and abs(turn % 180) < 2: p.line(T([(0, 0), (0, lv)]), 5, GOLD)
    for q in (L, Rr): p.line(T(q), 6, line)
    for q in (-1, 1): poly(p, T([(-w * 1.15, q * h - 0), (w * 1.15, q * h), (w * 1.15, q * (h + 24)), (-w * 1.15, q * (h + 24))]), hexa('#C97E4C'), 0); p.line(T([(-w * 1.15, q * h), (w * 1.15, q * h), (w * 1.15, q * (h + 24)), (-w * 1.15, q * (h + 24)), (-w * 1.15, q * h)]), 6, line); p.line(T([(q * w * 1.0, -h), (q * w * 1.0, h)]), 8, line)
    return p
def night(p, k=1.): p.C[:] = p.C * (1 - k) + NIGHT * (GRAIN * 1.0) * k
def room(p, t, dark, burn=0., run=0., flip=0., sky=0., line=INK):
    """the same corner of a room at night (dark=1) and in the morning: a window, a lamp on the floor, a mat, two empty sandals"""
    L = line; w = (96, 736, 476, 1130); glass_ = hexa('#2E3A66') if dark else hexa('#F9E3AE'); m = np.zeros((HT * SS, W * SS), np.uint8); cv2.rectangle(m, (w[0] * SS, w[1] * SS), (w[2] * SS, w[3] * SS), 255, -1); p.stamp(m, glass_); body = np.zeros_like(m)
    if dark: a = np.radians(200 - 150 * sky); c = np.array([w[0] + (w[2] - w[0]) * (.15 + .75 * sky), 950 - 130 * np.sin(np.pi * (.15 + .7 * sky))]); cv2.circle(body, tuple(np.int32(c * SS)), 56 * SS, 255, -1, cv2.LINE_AA); cv2.circle(body, tuple(np.int32((c + [30, -14]) * SS)), 52 * SS, 0, -1, cv2.LINE_AA)
    else: cv2.circle(body, (330 * SS, int((1230 - 230 * sky) * SS)), 92 * SS, 255, -1, cv2.LINE_AA)
    p.stamp(np.minimum(body, m), PALE if dark else GOLD); q = np.array([(w[0], w[1]), (w[2], w[1]), (w[2], w[3]), (w[0], w[3]), (w[0], w[1])], float); p.line(q, 10, L); x, y = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2; p.line([(x, w[1]), (x, w[3])], 7, L); p.line([(w[0], y), (w[2], y)], 7, L); poly(p, [(w[0] - 26, w[3]), (w[2] + 26, w[3]), (w[2] + 26, w[3] + 26), (w[0] - 26, w[3] + 26)], hexa('#7C5A2E') if dark else WHITE, 0); p.line([(w[0] - 26, w[3]), (w[2] + 26, w[3]), (w[2] + 26, w[3] + 26), (w[0] - 26, w[3] + 26), (w[0] - 26, w[3])], 6, L)
    p.line([(40, 1400), (1040, 1400)], 6, L); z = 1660; q = np.array([(400, 1430), (930, 1430), (1010, z), (330, z)], float); poly(p, q, hexa('#7C5A2E') if dark else hexa('#E9C98C'), 0)
    if not dark: r = np.zeros((HT * SS, W * SS), np.uint8); cv2.fillPoly(r, [np.int32(np.array([(430, 1404), (700, 1404), (860, 1656), (470, 1656)]) * SS)], 255); p.stamp(r, hexa('#FFF6D6'), alpha=.62 * sky)
    p.line(np.vstack([q, q[:1]]), 6, L); i = [(428, 1448), (904, 1448), (964, z - 22), (376, z - 22)]; p.line(np.vstack([i, i[:1]]), 4, LAMP if dark else RED); sandals_flat(p, 196, 1590, L)  # beside the mat, never on it
    sx, sy = 800, 1128; poly(p, [(sx - 150, sy), (sx + 150, sy), (sx + 150, sy + 22), (sx - 150, sy + 22)], hexa('#7C5A2E') if dark else hexa('#C08A55'), 0); p.line([(sx - 150, sy), (sx + 150, sy), (sx + 150, sy + 22), (sx - 150, sy + 22), (sx - 150, sy)], 6, L); [p.line([(sx + k * 104, sy + 24), (sx + k * 104, sy + 84), (sx + k * 60, sy + 24)], 6, L) for k in (-1, 1)]
    lift = 60 * np.sin(np.pi * flip); hourglass(p, sx, sy - 174 * 1.02 - lift, 1.02, run, 180 * flip, L, PALE if dark else WHITE); return lamp(p, 170, 1470, 1.12, 1 - .85 * burn, (1 - .3 * burn) * dark, t, L)
def empty(p, t, P):
    """two sandals and a lamp, all through a night: the sand runs out three times, the moon crosses the window, the oil sinks"""
    night(p); end = S.L[4].t0 - S.L[0].t0; burn = cl(t, 0, end - .6); S.words(p, t, 230, size=124 if t < S.u(1) - .1 else 112, ink=PALE, col=hexa('#A9B4D8'), src=None if t < S.u(1) - .1 else 'feet swelled')
    yy, xx = np.mgrid[0:HT, 0:W].astype(f32); g = np.exp(-(((xx - 330) / 400) ** 2 + ((yy - 1370) / 330) ** 2)) * (.36 - .16 * burn) * (1 + .03 * np.sin(t * 9)); g = g[..., None] * np.clip((yy - 640) / 120, 0, 1)[..., None]; p.C = p.C * (1 - g) + hexa('#D8963A') * g
    n = 3; per = (end - .6) / n; i = min(int(t / per), n - 1); f = t - i * per; flip = soft(f, per - .5, per) if i < n - 1 else 0; room(p, t, 1, burn, cl(f, .05, per - .6), flip, burn, PALE)
def sandals_flat(p, cx, cy, line):
    """the same pair lying on the mat, seen at a slant"""
    P2 = Panel(); P2.C[:] = hexa('#7C5A2E'); sandals(P2, 540, 960, 520, INK); K = cv2.getPerspectiveTransform(np.float32([[240, 660], [840, 660], [840, 1260], [240, 1260]]), np.float32([[cx - 132, cy - 80], [cx + 132, cy - 80], [cx + 160, cy + 82], [cx - 160, cy + 82]])); im = cv2.warpPerspective(P2.C.astype(f32), K, (W, HT), flags=cv2.INTER_AREA); m = np.zeros((HT, W), f32); hit = (np.abs(P2.C - hexa('#7C5A2E')).sum(-1) > .5).astype(f32); m = cv2.warpPerspective(cv2.GaussianBlur(hit, (0, 0), 1.2), K, (W, HT))[..., None]; m = np.clip(m * 1.6, 0, 1); p.C = p.C * (1 - m) + im * m
def turn(p, t, P):
    S.words(p, t, 250, n=1, src='face the direction'); k = soft(t, .2, 1.6); a = -62 * (1 - k); vv = View(180 - a, 55, 600, (0, 0, .0), (516, 1420)); put(P, standing(P)); carpet(p, vv, Z, (-.86, .30), .36); p.press(k=vv.k); person(P, p, vv); house(p, (516, 742), 54)
    o = 1.5; t > o and arc(p, [(516, 940), (516, 822)], RED, 14, soft(t, o, o + .5), 46); o = 2.1
    if t > o: q = [vv(np.array([[side(s) * .105, .10, Z]]))[0] for s in 'LR']; y = max(q[0][1], q[1][1]) + 40; x0, x1 = sorted((q[0][0], q[1][0])); p.line([(x0, y - 26), (x0, y + 120)], 5, RED, soft(t, o, o + .3), dash=(12, 10)); p.line([(x1, y - 26), (x1, y + 120)], 5, RED, soft(t, o, o + .3), dash=(12, 10)); dimension(p, (x0, y + 128), (x1, y + 128), None, RED, 8, k=soft(t, o + .2, o + .5))
def lift(p, t, P):
    S.words(p, t, 250, n=2, src='level with his shoulders'); k = soft(t, .1, 1.3); e = soft(t, 2.0, 2.7) * (1 - 0) ; A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; sh = .561; B = raised(P); C = raised(P, 1.)
    mid = standing(P); mid['hands'] = {q: (np.array([side(q) * .30, -.30, .27]), (side(q) * .7, .5, -1), palm(P, q, (side(q) * .1, -.42, 1), (0, -1, -.42)), 1) for q in 'LR'}; X = flow([(0, A), (.5, mid), (1, B)], k) if k < 1 else blend(B, C, e); put(P, X); v = View(0, 4, 1010, (0, 0, .42), (470, 1330)); person(P, p, v, outer=5.6, inner=3.6)
    ys = [v(np.array([[0, -.05, z]]))[0][1] for z in (.575, .80)]; x0, x1 = 60, 830
    for i, (y, on) in enumerate(zip(ys, (t > 1.0, t > 1.9))):
        if on: o = (1.0, 1.9)[i]; p.line([(x0, y), (150, y)], 7, RED, soft(t, o, o + .3), dash=(20, 13)); p.line([(800, y), (930, y)], 7, RED, soft(t, o + .1, o + .5), dash=(20, 13))
    # the measure sheet, folded out from the edge of the page
    o = soft(t, .7, 1.3)
    if o > 0:
        w = 118 * o; q = [(958, 700), (958 + w, 712), (958 + w, 1660), (958, 1648)]; poly(p, q, hexa('#EFE3C6'), 5); 
        for i in range(24): y = 730 + i * 40; p.line([(958, y), (958 + (52 if i % 4 == 0 else 28) * o, y + 1)], 4.5)
        for y in ys: poly(p, [(966 + 40 * o, y), (966 + 92 * o, y - 26), (966 + 92 * o, y + 26)], RED, 0)
def say_it(p, t, P):
    S.words(p, t, 250, src='God is greater'); g = soft(t, 0, 2.6); put(P, raised(P)); v = View(-26 * g, 4 + 4 * g, 860, (0, 0, .34), (516, 1380)); person(P, p, v)
def hands_two(p, t, P):
    S.words(p, t, 250, n=3, src='right hand over the left'); d = S.L[8].t0 - S.L[7].t0; A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; F = folded(P); k = soft(t, .1, 1.1)
    for i, (X, o) in enumerate(((None, .9), (A, d * .62))):
        v = View(0, 4, 700, (0, 0, .13), ((286, 794)[i], 1310)); put(P, blend(A, F, k) if i == 0 else A); person(P, p, v, outer=4.8, inner=3.)
        t > o and p.tick(((104, 976)[i], 800), 46, cl(t, o + .3, o + .65))
    p.line([(540, 720), (540, 1880)], 6, SAGE, dash=(16, 14))
def eyes(p, t, P):
    S.words(p, t, 250, n=4, src='raise your eyes'); A = folded(P); A['nod'] = 14.; A['neck'] = 10.; put(P, A); v = View(90, 5, 480, (0, -.36, Z), (540, 1620)); carpet(p, v, Z, (-1.36, .30), .36); p.press(k=v.k); person(P, p, v); e = v(np.array([P.joint('head') + P.R[P.i['head']] @ np.array([0, -.10, .055])]))[0][:2]; f = v(np.array([[0, -1.02, Z]]))[0][:2]
    ln = p.line([e, f], 8, SAGE, soft(t, .2, 1.0), dash=(22, 14)); t > .9 and p.disc(f, 15, SAGE)
    a = S.u(8); d = S.L[9].t0 - S.L[8].t0; o1, o2 = d * .36, d * .62; L = (250, 790); [p.line([(L[0], 700), (L[0], 752)], 7), poly(p, [(L[0] - 74, 812), (L[0] - 30, 752), (L[0] + 30, 752), (L[0] + 74, 812)], GOLD, 6)]; W0 = (890, 960, 1010, 1190); poly(p, [(900, 940), (1010, 900), (1010, 1190), (900, 1170)], hexa('#BFD0DA'), 7); p.line([(955, 922), (955, 1180)], 5); p.line([(900, 1056), (1010, 1046)], 5)
    if t > o1: p.line([e, (L[0] + 26, 822)], 9, RED, soft(t, o1, o1 + .4), dash=(22, 14)); p.cross((L[0] + 118, 860), 40, cl(t, o1 + .4, o1 + .7))
    if t > o2: p.line(bez((e[0] + 8, e[1] - 60), (e[0] + 90, e[1] - 260), (896, 1010)), 9, RED, soft(t, o2, o2 + .5), dash=(22, 14)); p.cross((872, 800), 40, cl(t, o2 + .5, o2 + .8))
def book(p, t, P):
    verse_on = S.u(10); S.words(p, t, 232, n=5, src='opening chapter', bottom=560); g = soft(t, verse_on - .2, verse_on + .6); y0 = 1190
    # an open book on a folding wooden stand, no writing drawn: only its first page of seven lines, the fifth one gold
    c = 516; D = 84; 
    for s in (-1, 1): shaded(p, [(c + s * 40, 1660 + D), (c + s * 90, 1660 + D), (c - s * 266, 1276 + D), (c - s * 320, 1284 + D)], hexa('#C08A55'), hexa('#7A4A22'), depth=140)
    for s in (-1, 1):
        q = np.vstack([bez((c, 1330 + D), (c + s * 150, 1262 + D), (c + s * 360, 1300 + D)), [(c + s * 372, 1010 + D)], bez((c + s * 372, 1010 + D), (c + s * 150, 975 + D), (c, 1040 + D))]); poly(p, q + [s * 10, 14], hexa('#7A4A22'), 5); poly(p, q, WHITE, 6)
        for i in range(7 if s > 0 else 0):
            y = 1052 + D + i * 32; a = 70 + 14 * abs(i - 3); hot = i == 4; L = bez((c + 336 - 10 * (i == 0) * 6, y - 22), (c + 170, y - 48), (c + 44 + 60 * (i == 6), y - 2)); hot and p.line(L, 22, GOLD, g); p.line(L, 9, SAGE)
        if s < 0: poly(p, bez((c - 300, 1050 + D), (c - 180, 1030 + D), (c - 80, 1066 + D)).tolist() + bez((c - 80, 1290 + D), (c - 180, 1250 + D), (c - 300, 1262 + D)).tolist(), None, 5)
    p.line([(c, 1040 + D), (c, 1330 + D)], 6)
    if t > verse_on - .3: verse(p, S.L[10], t - verse_on, 610 if False else 584, 100, lead=1.4)
def morning(p, t, P): S.words(p, t, 232, size=108); room(p, t, 0, .85, 1., 0., soft(t, 0, 2.4))
STEPS = S.steps([(0, empty), (4, turn), (5, lift), (6, say_it), (7, hands_two), (8, eyes), (9, book), (11, morning)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
