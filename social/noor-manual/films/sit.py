"""how-sit: the prayer on a chair. A booklet in large print, bound with a wire; its pages turn over the wire. Second ink: teal; the figure has grey hair.
The surprise: the chair itself, first in pieces like in the leaflet of a furniture shop, puts itself together on the prayer carpet."""
from kit import *
from manual import HAIR
inks(second='#1F6F78', paper='#F6EFDF', mat='#2E7F86', matline='#134349'); FILL[HAIR], DOT[HAIR] = hexa('#CFCBBD'), hexa('#8F8C80'); FILL[THING], DOT[THING] = hexa('#C98F55'), hexa('#7A4A22'); FILL[THING2], DOT[THING2] = hexa('#E3C08F'), hexa('#8A5A2E'); MOVE = booklet; TURN = .85
S = Script('how-sit', 13, hold={1: .3, 7: .5, 10: .3, 12: 1.3}); BODY = Body; Z = FLOOR; VIEW = (292, 8)
def wire(p):
    """the wire binding on the left edge"""
    for y in range(66, HT, 118): p.disc((30, y), 13, hexa('#4A4636')); p.disc((30, y + 34), 13, hexa('#4A4636')); [(p.line(bez((-8, y - 6 + e), (22, y - 22 + e), (30, y + e)), 11, INK), p.line(bez((-8, y - 6 + e), (22, y - 22 + e), (30, y + e)), 5, hexa('#D9D6C8'))) for e in (0, 34)]
    return p
def chair_(p, v, off=0., dy=0., dx=0.):
    """a plain wooden chair in eleven pieces. off = how far they are pulled apart"""
    B = lambda c, s, part, o: p.box(v, np.array(c, float) + [dx, dy, 0] + np.array(o, float) * off, s, part); w = .20; h = SEAT - Z - .036
    for x in (-w, w): B((x, -.13, Z + h / 2), (.040, .040, h), THING, (0, 0, 0)); B((x, .27, Z + h / 2), (.040, .040, h), THING, (0, 0, 0)); B((x, .07, Z + .17), (.026, .36, .030), THING, (.26 * np.sign(x), 0, 0)); B((x, .275, SEAT + .235), (.036, .032, .47), THING, (0, .06, .31))
    B((0, .07, SEAT - .018), (.46, .46, .036), THING2, (0, 0, .17)); [B((0, .275, SEAT + z), (.37, .022, .075), THING2, (0, .06, .31 + .06 * i)) for i, z in enumerate((.17, .29, .41))]; return p
def rug(p, v, y=(-1.15, .42), h=.42): carpet(p, v, Z, y, h); return p
def table(p, v, dy=0.): c = (.52, -.10 + dy); [p.box(v, (c[0] + x, c[1] + y, Z + .385), (.04, .04, .77), THING) for x in (-.15, .15) for y in (-.27, .27)]; return p.box(v, (*c, Z + .786), (.40, .66, .032), THING2)
def stick(p, a, b):
    """a walking stick, its rubber foot at b, leaning with its handle at a"""
    a, b = np.array(a, float), np.array(b, float); u = unit(b - a); n = np.array([-u[1], u[0]]); h = np.vstack([a + n * 74 + u * 34, bez(a + n * 74 + u * 10, a + n * 70 - u * 44, a + n * 34 - u * 44), bez(a + n * 34 - u * 44, a - u * 44, a + u * 10), [b]]); p.line(h, 27, INK); p.line(h, 15, hexa('#8A5A2E')); return p.line([b - u * 26, b], 25, INK)
def broken(p, t, P):
    wire(p); S.words(p, t, 220, size=112, src=None if t < S.u(1) - .1 else 'sit; if you cannot'); v = View(322, 21, 640, (0, -.02, Z + .30), (450, 1385)); rug(p, v, (-.80, .52)); p.press(k=v.k); k = 1 - soft(t, .5, 2.3); chair_(p, v, k); p.press(5.4, 3.6, k=v.k)
    if k > .04:
        for x in (-.20, .20):
            for y in (-.13, .27): a = v(np.array([[x, y, SEAT - .03], [x, y + (.06 * k if y > 0 else 0), SEAT + .17 * k - .03 if y < 0 else SEAT + .31 * k]]))[:, :2]; p.line([a[0], a[1]], 5, RED, min(k * 3, 1), dash=(14, 11))
    e = soft(t, 2.2, 2.7); e > 0 and stick(p, v(np.array([[-.27, .02, SEAT + .20]]))[0][:2] + [-140 * (1 - e), 0], v(np.array([[-.42, -.18, Z + .01]]))[0][:2] + [-60 * (1 - e), 0])
    m = v(np.array([[.0, -.90, Z], [.0, -1.12, Z]]))[:, :2]; g = soft(t, S.u(1) - .2, S.u(1) + .4); arc(p, m, RED, 13, g, 46); g > .9 and house(p, m[1] + unit(m[1] - m[0]) * 70, 46)
def bed(p, x, y, w, h, s=1.):
    """a bed from above: frame, sheet, pillow"""
    poly(p, rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 26 * s), hexa('#C98F55'), 6 * s ** .5); poly(p, rrect(x - w / 2 + 20 * s, y - h / 2 + 34 * s, x + w / 2 - 20 * s, y + h / 2 - 18 * s, 20 * s), WHITE, 4); return shaded(p, rrect(x - w * .37, y - h / 2 + 50 * s, x + w * .37, y - h / 2 + 238 * s, 44 * s), hexa('#DCE9E6'), SAGE, depth=150 * s, pitch=8, line=4.5)
def side_(P, nod=0.):
    """on the right side, seen from above: the left flank is up, knees a little bent, right hand over left"""
    if not hasattr(P, 'side'):
        A = dict(folded(P)); an = P.j('foot.L')[2]; A['feet'] = {q: (np.array([side(q) * .09, .20, an + .06]), (0, -1, .1), 24., 0.) for q in 'LR'}; A['turn'] = 0.; P.side = A
    A = dict(P.side); A['neck'] = P.side['neck'] + nod * .6; A['nod'] = P.side['nod'] + nod * .4; return A
def sleeper(p, P, x, y, k, w, h, s, nod=0., marks=True):
    bed(p, x, y, w, h, s); P.ground = None; put(P, side_(P, nod)); v = View(90, 0, k, (0, -.01, .02), (x, y)); person(P, p, v, marks=marks, outer=5.2 if s > .8 else 4.4, inner=3.3 if s > .8 else 2.8, feet=''); P.ground = FLOOR + .003; b = y - h * .02; X_ = np.linspace(x - w / 2 + 6, x + w / 2 - 6, 30); q = np.vstack([np.stack([X_, b + 12 * s * np.sin((X_ - x) / w * 9)], 1), [(x + w / 2 - 6, y + h / 2 - 22 * s), (x - w / 2 + 6, y + h / 2 - 22 * s)]]); p.flush(); poly(p, q, SAGE, 0); return shaded(p, q, SAGE, hexa('#134349'), depth=420 * s, pitch=9, line=5)
def ways(p, t, P):
    """three ways, one after the other, the first that you can"""
    hem(P, -.03); wire(p); S.words(p, t, 220, src='sit; if you cannot', size=112); a3 = S.u(3); T = (0., 1.25, a3 + .1); P.ground = FLOOR + .003
    for i, o in enumerate(T):
        k = soft(t, o - .05, o + .5)
        if k <= 0: continue
        c = p.C.copy()
        if i == 0: P.meshes[1].field = P.f0.copy(); put(P, folded(P)); hem_ = 0; v = View(*VIEW, 420, (0, 0, Z), (190, 1500)); p.line([(66, 1503), (314, 1503)], 6); person(P, p, v, outer=4.6, inner=3.)
        if i == 1: hem(P, -.03); v = View(*VIEW, 420, (0, -.12, Z), (520, 1500)); p.line([(370, 1503), (690, 1503)], 6); A = chair(P); chair_(p, v); person(P, p, v, outer=4.6, inner=3.)
        if i == 2: P.meshes[1].field = P.f0.copy(); sleeper(p, P, 862, 1160, 390, 250, 730, .62)
        p.C = c * (1 - k) + p.C * k; x = (190, 520, 862)[i]; p.disc((x, 1620), 46, INK); p.disc((x, 1620), 39, GOLD, str(i + 1), INK, 56)
def up(p, t, P):
    hem(P); P.meshes[1].field = P.f0.copy(); wire(p); S.words(p, t, 220, n=1, src='sit; if you cannot'); d = S.L[5].t0 - S.L[4].t0; v = View(326, 9, 560, (.10, .06, Z), (500, 1640)); rug(p, v, (-.86, .82), .40); p.press(k=v.k); A = dict(folded(P)); F_ = A['hands']; A['hands'] = dict(F_); g = soft(t, .1, .8); w = np.array([.385, -.10, Z + .802 + .030]); A['hands']['L'] = (w + np.array([-.02, .02, .10]) * (1 - g), (.7, 1., .1), palm(P, 'L', (.10, -1, -.03), (0, 0, -1)), 1); A['fingers'] = dict(A['fingers']); A['fingers']['L'] = (4., 4.); h_ = A['hands']['R']; A['hands']['R'] = (h_[0] + np.array([-.030, -.018, 0]), h_[1], palm(P, 'R', (1, -.06, -.03), (-.06, 1, 0)), 1); A['fingers']['R'] = ((6., 2., 3., 4., 6.), 0.); table(p, v); chair_(p, v, 0., .50); put(P, A); person(P, p, v, outer=5, inner=3.2)
    c, r = (842, 850), 92; q = ring(c, r, -90, 270, 90); p.line(q, 34, hexa('#DDD3BB')); k = cl(t, .3, d - .9); p.line(q, 34, GOLD, max(k, .01)); a = v(np.array([[-.30, .12, Z + .86], [-.36, .46, Z + .76], [-.30, .50, SEAT + .06]]))[:, :2]; arc(p, bez(*a), RED, 14, soft(t, d - 1.0, d - .4), 50)
def seated(p, t, P):
    wire(p); S.words(p, t, 220, n=2, src='sit; if you cannot'); hem(P, -.03); v = View(284, 7, 660, (0, -.10, Z), (440, 1640)); rug(p, v, (-1.0, .50)); p.press(k=v.k); chair_(p, v); chair(P); person(P, p, v); f = P.joint('foot.R'); kn, hp = P.joint('lowerleg01.R'), P.joint('upperleg01.R')
    e = v(np.array([[-.20, f[1] + .10, Z + .004], [-.20, f[1] - .22, Z + .004]]))[:, :2] + [0, 12]; k = soft(t, .5, .9); p.line([e[0], e[1]], 13, RED, k); b = v(np.array([[-.10, .40, SEAT + .06], [-.10, .40, SEAT + .66]]))[:, :2]; k2 = soft(t, 1.1, 1.6); arc(p, [b[0], b[1]], RED, 13, k2, 46)
    m = v(np.array([[0, -.50, Z + .92], [0, -.72, Z + .92]]))[:, :2]; k3 = soft(t, 2., 2.6); arc(p, m, RED, 13, k3, 46); k3 > .9 and house(p, m[1] + [84, 0], 54)
def lean(p, t, P):
    """the bow and the prostration on the chair: the second always lower than the first"""
    a7 = S.u(7); two = t > a7 - .12; wire(p); S.words(p, t, 220, n=4 if two else 3, src='lower than your bow'); hem(P, -.03); v = View(278, 5, 560, (0, -.20, Z), (420, 1640)); L = float(np.interp(0, [0], [0])); k1, k2, k3 = soft(t, .5, 1.7), soft(t, a7 + .1, a7 + .8), soft(t, a7 + .9, a7 + 2.0); L = 24 * k1 - 8 * k2 * (1 - k3) + 20 * k3
    if not hasattr(P, 'tilt'):  # where the crown of the head is for the two depths
        P.tilt = {}
        for g in (0, 24, 44): chair(P, g); h = P.shape(P.meshes[0]); hp = P.joint('upperleg01.R'); u = unit((P.joint('head') + [0, 0, 0]) - hp); P.tilt[g] = (hp, u, float(((h - hp) @ u).max()))
    rug(p, v, (-1.15, .50)); p.press(k=v.k); chair_(p, v); chair(P, L); person(P, p, v); q = lambda g, r: v((P.tilt[g][0] + P.tilt[g][1] * r)[None] * [0, 1, 1])[0][:2]; o = q(0, 0); ang = lambda g: np.arctan2(*(q(g, 1) - o)[::-1])
    def tilt(g, r, w, col, k):  # a dotted line at that depth, and the way to it from upright
        H_ = P.tilt[g][2]; p.line([q(g, H_ * 1.05), q(g, H_ * 1.36)], 9, col, k, dash=(22, 14)); A_ = np.linspace(ang(0), ang(g), 40) + 0; R = np.linalg.norm(q(g, H_ * r) - o); arc(p, np.stack([o[0] + np.cos(A_) * R, o[1] + np.sin(A_) * R], 1), col, w, k, 44)
    tilt(24, 1.12, 12, SAGE, soft(t, .9, 1.7)); tilt(44, 1.24, 15, RED, soft(t, a7 + 1.1, a7 + 2.3)); e = cl(t, a7 + 2.3, a7 + 2.6)
    if e > 0: c = np.array([196, 930]); shaded(p, np.vstack([bez(c + [-92, -40], c + [0, -66], c + [92, -40]), bez(c + [92, -40], c + [112, 0], c + [92, 42]), bez(c + [92, 42], c + [0, 66], c + [-92, 42]), bez(c + [-92, 42], c + [-112, 0], c + [-92, -40])]), hexa('#DCE9E6'), SAGE, depth=90, pitch=8); arc(p, [c + [0, -90], c + [0, -176]], INK, 12, e, 44); p.cross(c, 84, cl(t, a7 + 2.6, a7 + 3.0))
def floor(p, t, P):
    wire(p); S.words(p, t, 220, src='on the ground if you can', size=108); d = S.L[9].t0 - S.L[8].t0; v = View(284, 9, 470, (0, -.42, Z), (560, 1560)); m = soft(t, .15, .9)
    if not hasattr(P, 'D'): hem(P, -.02); P.G = on_ground(P); P.D = down(P)
    hem(P, -.02); rug(p, v, (-1.40, .34)); p.press(k=v.k); put(P, flow(P.D, cl(t, .7, d - 1.1))); chair_(p, v, 0., .12 + .16 * m, .62 * m); person(P, p, v); t > d - 1.1 and p.tick((210, 900), 70, cl(t, d - 1.1, d - .75)); P.meshes[1].field = P.f0.copy()
def asleep(p, t, P):
    P.meshes[1].field = P.f0.copy(); a10 = S.u(10); wire(p); S.words(p, t, 220, n=5 if t < a10 - .1 else None, src='on your side' if t < a10 - .1 else None); n = lambda a, h, g: g * (soft(t, a, a + .55) - soft(t, a + h, a + h + .5)); g = n(1.3, .55, 13.) + n(2.9, .7, 27.) + n(a10 + .4, .4, 13.) + n(a10 + 1.7, .5, 27.); sleeper(p, P, 560, 1190, 500, 520, 990, 1., g)
    k = soft(t, .4, 1.); arc(p, [(286, 1010), (196, 1010)], RED, 13, k, 46); k > .9 and house(p, (118, 1010), 48)
    for a, b, r in ((1.3, 26, 178), (2.9, 50, 226)):  # a small nod, a deeper one
        A_ = np.radians(np.linspace(-138, -138 - b, 30)); arc(p, np.stack([548 + np.cos(A_) * r, 862 + np.sin(A_) * r], 1), (SAGE, RED)[b > 30], 12, soft(t, a, a + .5), 40)
def ledger(p, t, P):
    wire(p); S.words(p, t, 220, src='has written for him', size=112); a12 = S.u(12); x0, y0, dx, dy = 236, 728, 104, 122; R, C_ = 7, 7; poly(p, rrect(84, 690, 984, y0 + dy * R + 28, 18) + [10, 12], hexa('#C9BE9F'), 0); poly(p, rrect(84, 690, 984, y0 + dy * R + 28, 18), WHITE, 6)
    [p.line([(x0 + i * dx, y0), (x0 + i * dx, y0 + dy * R)], 3.5, SAGE) for i in range(C_ + 1)]; [p.line([(100, y0 + j * dy), (x0 + C_ * dx, y0 + j * dy)], 3.5, SAGE) for j in range(R + 1)]; n = np.interp(t, [0, .3, a12 - .2, a12 + 2.4], [14, 14, 32, 49]); ch = 4
    for i in range(int(n) + 1):
        r, c = divmod(i, 7); k = cl(n - i, 0, .8)
        if r < R and k > 0: p.tick((x0 + (c + .5) * dx, y0 + (r + .5) * dy), 34, k)
    k = soft(t, .9, 1.5)  # the illness begins: the chair stands beside every row from the fifth on
    for r in range(ch, R):
        g = soft(t, .9 + (r - ch) * (a12 - 1.) / 2.2, 1.4 + (r - ch) * (a12 - 1.) / 2.2)
        if g > 0: v = View(322, 14, 116 * g, (0, .05, Z + .42), (168, y0 + (r + .52) * dy)); chair_(p, v); p.press(3.4, 2.2, k=v.k)
STEPS = S.steps([(0, broken), (2, ways), (4, up), (5, seated), (6, lean), (8, floor), (9, asleep), (11, ledger)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): wire(p); return __import__('kit').COVER(p)
