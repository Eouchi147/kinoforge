"""how-ground: the prostration, counted. Every page is rolled out like a small carpet. Second ink: earth red-brown.
The surprise: an exploded view, the whole person lifted off the carpet, seven dotted lines falling to the seven places that touch it."""
from kit import *
inks(second='#8A4B35', paper='#F5ECD9', mat='#C4683F', matline='#6E2F1C'); MOVE = unroll; TURN = .85; S = Script('how-ground', 15, hold={1: .5, 5: .5, 9: .3, 11: .6, 12: .6, 14: 1.2}); BODY = Body; Z = FLOOR; BLUEP = hexa('#3F6C8A')
def rug(p, v, z=Z, press=True): carpet(p, v, z, (-1.40, .30), .40); press and p.press(k=v.k)
def places(P, G):
    """the seven places, on the ground: 1 the forehead with the nose, 2 3 the palms, 4 5 the knees, 6 7 the toes; right before left"""
    if not hasattr(P, 'seven'):
        put(P, G); h = P.shape(P.meshes[0]); f = h[h[:, 2] < Z + .022].mean(0); hand = {q: (P.joint(f'wrist.{q}') * .35 + P.joint(f'finger3-2.{q}') * .65) for q in 'LR'}; P.seven = [np.array([0, f[1], Z])] + [np.array([*hand[q][:2], Z]) for q in 'RL'] + [np.array([side(q) * .105, P.joint(f'lowerleg01.{q}')[1] + .03, Z]) for q in 'RL'] + [np.array([side(q) * .105, BALL - .012, Z]) for q in 'RL']
    return P.seven
def mark(p, v, at, n, k=1., r=.040, num=True):
    """a gold place pressed into the carpet"""
    if k <= 0: return p
    t = np.linspace(0, 2 * np.pi, 40); c = lambda s: v(np.stack([at[0] + np.cos(t) * r * s, at[1] + np.sin(t) * r * s, np.full(40, Z + .008)], 1))[:, :2]; g = 1.6 - .6 * float(ease(k)); poly(p, c(g), GOLD, 5, min(k * 2, 1)); p.line(c(g * .80), 3, hexa('#8A5A10'), alpha=min(k * 2, 1)); return p
def count(p, n, t=9., y=706):
    """the counting row: seven places, filled as they are named"""
    for i in range(7):
        x = 122 + i * 126; on = i < n; r = 42 + (10 * float(np.sin(np.pi * cl(t, 0, .35))) if i == n - 1 else 0); p.disc((x, y), r, INK); p.disc((x, y), r - 6, GOLD if on else PAPER, str(i + 1), INK if on else hexa('#B9AF92'), 50)
    return p
def G_(P):
    if not hasattr(P, 'G'): hem(P, -.02); P.G = on_ground(P); P.D = down(P); P.S = sitting(P); P.W = on_ground(P, P.gp, 1.); P.N = on_ground(P, P.gp, 0., 1.)
    return P.G
def apart(p, t, P):
    G = G_(P); s7 = places(P, G); S.words(p, t, 210, size=124); v = View(46, 27, 640, (0, -.55, Z), (500, 1560)); rug(p, v); up = .80 * soft(t, .35, 1.5) * (1 - soft(t, S.u(1) + 1.75, S.u(1) + 2.45)); n = (S.u(1) + .9) / 7
    for i, a in enumerate(s7): mark(p, v, a, i + 1, cl(t, .9 + i * .36, 1.25 + i * .36), .082)
    if up > .05:
        for i, a in enumerate(s7): b = v(np.vstack([a, a + [0, 0, up]]))[:, :2]; p.line([b[0], b[1]], 5.5, RED, cl(t, .6, 1.4), dash=(15, 12))
    A = dict(G); A['root'] = np.asarray(G['root']) + [0, 0, up]; A['hands'] = {q: (h[0] + np.array([0, 0, up]), *h[1:]) for q, h in G['hands'].items()}; A['feet'] = {q: (h[0] + np.array([0, 0, up]), *h[1:]) for q, h in G['feet'].items()}; put(P, A); person(P, p, v)
    if up > .3:
        for i, a in enumerate(s7): q = v(a[None])[0][:2]; k = cl(t, 1.1 + i * .36, 1.3 + i * .36); k > 0 and p.text(str(i + 1), q + [0, 2], 46, INK, 900, anchor='mm', alpha=k)
VS = View(90, 6, 470, (0, -.53, Z), (520, 1610))
def go(p, t, P):
    G = G_(P); S.words(p, t, 210, src='seven bones', size=100, rows=3); d = S.L[3].t0 - S.L[2].t0; count(p, 1 if t > d - 1.2 else 0, t - d + 1.2); rug(p, VS); k = cl(t, .25, d - 1.35); A = flow(P.D, k); put(P, A); person(P, p, VS)
    a = np.array([[380, 1000], [240, 1180], [215, 1350]]); arc(p, bez((560, 900), (330, 960), (270, 1250)), RED, 14, soft(t, .5, d - 1.5), 50) if t < d - 1.2 else None
    if t > d - 1.3:  # the detail: forehead and nose, both down
        h = P.joint('head'); q = VS(np.array([[0, h[1] - .035, Z + .085]]))[0][:2]; V2 = View(90, 5, 1900, (0, h[1] - .03, Z + .10), (540, 960)); P2 = Panel(); rug(P2, V2); put(P, G); person(P, P2, V2, P.meshes[0], outer=7, inner=4.6); im = P2.C; R = 190
        def inside(P3, c, k): n = int(2 * R * k) + 2; P3.C[:n, :n] = cv2.resize(im[960 - 240:960 + 240, 540 - 240:540 + 240], (n, n), interpolation=cv2.INTER_AREA)
        detail(p, q, 74, (440, 1080), R, 3., soft(t, d - 1.3, d - .8), RED, extra=inside)
def hands(p, t, P):
    G = G_(P); s7 = places(P, G); S.words(p, t, 210, src='two hands', size=108); count(p, 3 if t > .9 else 1, t - .9); v = View(180, 74, 1180, (0, s7[0][1] + .10, Z), (516, 1260)); A = dict(G); u = .16 * (1 - soft(t, .15, .85)); A['hands'] = {q: (h[0] + np.array([0, .3 * u, u]), *h[1:]) for q, h in G['hands'].items()}; rug(p, v); g = cl(t, .8, 1.15)
    for i in (1, 2): mark(p, v, s7[i] + np.array([0, .01, 0]), i + 1, g, .098)
    put(P, A); person(P, p, v, outer=6, inner=3.8, feet='')
    for i in (1, 2): q = v(s7[i][None])[0][:2]; t > 1.2 and arc(p, [q + [0, -165], q + [0, -290]], RED, 13, soft(t, 1.2 + .1 * i, 1.6 + .1 * i), 46)
def knees(p, t, P):
    G = G_(P); s7 = places(P, G); S.words(p, t, 210, src='seven bones', size=124); count(p, 5 if t > .5 else 3, t - .5); v = View(56, 12, 930, (0, -.62, Z), (500, 1480)); rug(p, v)
    for i in (3, 4): mark(p, v, s7[i], i + 1, cl(t, .4, .75), .085)
    put(P, G); person(P, p, v, outer=5.6, inner=3.6)
    for i in (3, 4): q = v(s7[i][None])[0][:2]; k = cl(t, .6, .8); k == 1 and p.disc(q + [(-60, 58)[i - 3], 74], 34, GOLD, str(i + 1), INK, 44)
def toes(p, t, P):
    G = G_(P); s7 = places(P, G); S.words(p, t, 210, src='toes pointing', size=108); d = S.L[6].t0 - S.L[5].t0; v = View(148, 9, 2100, (0, -.17, Z + .10), (540, 1370)); a, b, c = d * .40, d * .58, d * .74; up = soft(t, a, a + .4) * (1 - soft(t, b + .25, c + .1)); n = 7 if t > d * .28 else 5; n = 6 if up > .3 else n; count(p, n, t - d * .28 if t < a else t - c)
    C0 = p.C.copy(); rug(p, v); [mark(p, v, s7[i], i + 1, cl(t, d * .2, d * .3) if i == 5 or up < .05 else 1 - up, .056) for i in (5, 6)]; A = dict(G); f = G['feet']['L']; A['feet'] = {'R': (*G['feet']['R'], 0.), 'L': (f[0] + np.array([0, .035, .10]) * up, f[1], f[2] + 26 * up, f[3], 40. * up)}; put(P, A); person(P, p, v, one_(P, 4), P.meshes[2], outer=6.4, inner=4, hands='')
    q = v(s7[5][None])[0][:2]; r = v(s7[6][None])[0][:2]
    if up > .5: p.cross((880, 900), 74, cl(up, .6, 1) if t < b else 1.)
    if t < a or t > c + .2:
        for e, i in ((q, 0), (r, 1)): u = v(np.vstack([s7[5 + i] + [0, -.10, 0], s7[5 + i] + [0, -.23, 0]]))[:, :2]
        t > c + .2 and p.tick((880, 900), 66, cl(t, c + .2, c + .5))
    m = v(np.array([[.30, -.30, Z], [.30, -.56, Z]]))[:, :2]; t > d * .3 and arc(p, m, RED, 13, soft(t, d * .3, d * .3 + .4), 44); D1 = p.C.copy(); p.C = C0; boxed(p, (66, 778, 1014, 1700), lambda q: q.C.__setitem__(slice(None), D1))
def one_(P, i): return P.meshes[i]
def dog(p, x, y, s=1., a=1.):
    """a dog lying with its forelegs flat on the ground, from the side, facing left"""
    C = p.C.copy(); col, dt = hexa('#C98F55'), hexa('#7A4A22'); T = lambda *q: [np.array([x, y]) + np.array(e, float) * s for e in q]
    tail = bez(*T((238, -40), (320, -30), (330, -96))); p.line(tail, 30 * s, INK); p.line(tail, 19 * s, col)
    body = np.vstack([bez(*T((-70, -20), (-96, -128), (0, -140))), bez(*T((0, -140), (150, -162), (236, -92))), bez(*T((236, -92), (282, -40), (240, 0))), T((240, 0), (-70, 0))]); shaded(p, body, col, dt, depth=100 * s, line=5.5)
    hind = np.vstack([bez(*T((120, -2), (104, -104), (188, -104))), bez(*T((188, -104), (262, -92), (252, -2)))]); shaded(p, hind, col, dt, depth=90 * s, line=5); poly(p, rrect(*(T((96, -26))[0]), *(T((236, 2))[0]), 13 * s), col, 5)
    for dx, dy in ((16, -12), (0, 0)): poly(p, rrect(*(T((-214 + dx, -34 + dy))[0]), *(T((-30 + dx, 2 + dy))[0]), 17 * s), col, 5.5)
    head = np.vstack([bez(*T((-20, -130), (-20, -238), (-96, -236))), bez(*T((-96, -236), (-128, -232), (-142, -196))), bez(*T((-142, -196), (-212, -186), (-214, -160))), bez(*T((-214, -160), (-214, -132), (-150, -132))), bez(*T((-150, -132), (-90, -128), (-62, -70))), bez(*T((-62, -70), (-20, -80), (-20, -130)))]); shaded(p, head, col, dt, depth=110 * s, line=5.5)
    ear = np.vstack([bez(*T((-74, -232), (-18, -226), (-14, -150))), bez(*T((-14, -150), (-60, -150), (-74, -232)))]); poly(p, ear, dt, 5); p.disc(T((-208, -166))[0], 11 * s, INK); p.disc(T((-124, -188))[0], 7 * s, INK); p.C = C * (1 - a) + p.C * a; return p
def elbows(p, t, P):
    G = G_(P); a6, a7, a8, a9 = (S.u(i) for i in (6, 7, 8, 9)); S.words(p, t, 210, src='lift your elbows' if t < a7 - .1 else 'like a dog' if t < a9 - .1 else None, size=112, bottom=660); r = soft(t, a8 - .3, a8 + .6) * (1 - soft(t, a9 - .7, a9 + .1)); v = View(10 + 74 * r, 9 - 2 * r, 880 - 300 * r, (0, -.95 + .38 * r, Z), (516, 1290)); rug(p, v); w = 1 - soft(t, a6 + .5, a6 + 1.2) + soft(t, a8 - .1, a8 + .6) - soft(t, a9 - .5, a9 + .1); put(P, blend(blend(G, P.W, w), P.N, soft(t, a9 + .5, a9 + 1.3))); person(P, p, v, outer=5.8, inner=3.7, feet='')
    e = {q: v(P.joint(f'lowerarm01.{q}')[None])[0][:2] for q in 'LR'}
    if a6 + .4 < t < a8 - .1:
        for q, s in (('L', 1), ('R', -1)): arc(p, [e[q] + [s * 78, 150], e[q] + [s * 78, 10]], RED, 14, soft(t, a6 + .5, a6 + 1.1), 48)
        t > a6 + 1.2 and p.tick((900, 800), 62, cl(t, a6 + 1.2, a6 + 1.5))
    if a8 < t < a9 - .1: g = soft(t, a8 + .3, a8 + .8); p.line([(150, 1722), (930, 1722)], 6, INK, g); dog(p, 470, 1720, 1.05, g); p.cross((200, 860), 74, cl(t, a8 + .6, a8 + 1.))
    if t > a9: [arc(p, [e[q] + [s * 190, -60], e[q] + [s * 66, -60]], RED, 13, soft(t, a9 + .5, a9 + 1.1), 46) for q, s in (('L', 1), ('R', -1))]
def still(p, t, P):
    G = G_(P); S.words(p, t, 210, src='words said', size=112); put(P, G); v = View(90, 6, 550, (0, -.55, Z), (520, 1560)); rug(p, v); person(P, p, v); f = cl(t, .1, S.u(11) + 2.2); c = ring((790, 1040), 118, -90, 270, 90); p.line(c, 30, hexa('#E3D8BD')); p.line(c, 30, GOLD, f)
    if f >= 1: p.tick((790, 1040), 56, cl(t, S.u(11) + 2.2, S.u(11) + 2.5))
def twice(p, t, P):
    G = G_(P); S.words(p, t, 210, src='go down again', size=112); d = S.L[13].t0 - S.L[12].t0; v = View(90, 6, 520, (0, -.53, Z), (520, 1580)); rug(p, v); up = soft(t, .1, 1.35); dn = soft(t, d * .56, d * .56 + 1.35); k = up * (1 - dn); hem(P, -.02 + .05 * k); mid = blend(G, P.S, .5); mid['root'] = np.asarray(mid['root']) + [0, .0, .05]; put(P, flow([(0, G), (.5, mid), (1, P.S)], k)); person(P, p, v); hem(P, -.02)
    if t < d * .56: arc(p, bez((190, 1250), (330, 930), (560, 900)), RED, 14, up, 50)
    else: arc(p, bez((560, 900), (330, 930), (190, 1250)), RED, 14, dn, 50)
    1.2 < t and p.tick((880, 1130), 62, cl(t, 1.3, 1.6)); t > d * .56 and p.text('x2', (880, 960), 130, RED, 900, anchor='mm', alpha=soft(t, d * .56, d * .56 + .3))
def low(p, t, P):
    G = G_(P); g = soft(t, 0, 4.4); S.words(p, t, 210, src='nearest' if t > S.u(14) - .1 else None, size=112, bottom=640); v = View(90 - 36 * g, 6 + 22 * g, 520 - 330 * g, (0, -.53, Z), (520 - 0 * g, 1580 - 300 * g)); rug(p, v); put(P, G); q = v.k / 520; person(P, p, v, outer=5.2 - 1.6 * g, inner=3.3 - 1.2 * g, marks=g < .5)
STEPS = S.steps([(0, apart), (2, go), (3, hands), (4, knees), (5, toes), (6, elbows), (10, still), (12, twice), (13, low)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
