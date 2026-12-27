"""how-dry: clean without water. The whole page is sand; every page is blown away like dust and the next lies under it. Second ink: ochre.
The surprise: the page is a real relief. A man's rolled track is pressed into it, two small palms are pressed next to it, and at the end the wind fills it grain by grain."""
from kit import *
from places import place
from draw import dots
inks(second='#94601A', paper='#F3E2BD'); SAND, DOTC = hexa('#EFD8A6'), hexa('#B07A2C'); S = Script('how-dry', 15, hold={3: .7, 11: .4, 14: 1.6}, cut={5: (8.34, 1.5)}); S.clips.append(('dua-home__weston', round(S.L[5].t1 + .1, 3))); BODY = lambda: Body(1, 1); G0 = .10; GT = hexa('#F2B93C'); FILL[WET], DOT[WET] = GT, hexa('#B8791A'); FILL[THING], FILL[MAT2] = WHITE, WHITE; DOT[THING] = DOT[MAT2] = hexa('#B9A88A'); WATER, WD = hexa('#6FB1CE'), hexa('#2F7FA3')
MOVE = lambda a, b, x, n: dust(a, b, x, n, DOTC); TURN = .95
BOX = (62, 676, 1018, 1640)
def noise(s, seed): n = cv2.resize(cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (HT // 4, W // 4)).astype(f32), (0, 0), s / 4), (W, HT), interpolation=cv2.INTER_CUBIC); return n / n.std()
FINE = noise(9, 3) * .5 + noise(30, 4); yy, xx = np.mgrid[0:HT, 0:W].astype(f32)
def relief():
    """the ground as heights: how far every point is from the way he rolled, and how far along it"""
    c = np.vstack([bez((250, 760), (420, 900), (370, 1130), n=60), bez((370, 1130), (330, 1330), (560, 1440), n=60)[1:], bez((560, 1440), (760, 1540), (800, 1760), n=60)[1:]]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; g = np.stack([xx[::4, ::4], yy[::4, ::4]], -1).reshape(-1, 1, 2); d2 = ((g - c[None]) ** 2).sum(-1); i = d2.argmin(1); d = np.sqrt(d2.min(1)); T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); sg = np.sign((g[:, 0] - c[i])[:, 0] * T_[i, 1] - (g[:, 0] - c[i])[:, 1] * T_[i, 0]); up = lambda a: cv2.resize(a.reshape(HT // 4, W // 4).astype(f32), (W, HT), interpolation=cv2.INTER_LINEAR)
    s = np.sum((g[:, 0] - c[i]) * T_[i], 1) + L[i]; d, sg, s = up(d), up(sg), up(s); wd = 122 + 9 * FINE + 10 * np.sin(s * .035); m = 1 / (1 + np.exp(np.clip((d - wd) / 7, -30, 30))); end = 1. + 0 * s; h = -26 * m + 19 * np.exp(-((d - wd - 20) / 15) ** 2) + m * (5.5 * np.sin(s * 2 * np.pi / 178 + .022 * d * sg + 1.5 * FINE) * np.clip(d / 60, .25, 1) + 5.5 * noise(16, 12) + 7 * noise(46, 13)); return (h * np.clip(end * 1.2, 0, 1)).astype(f32), np.clip(m * end, 0, 1), c
TR, INNER, WAY = relief(); TR = TR * 0; ORDER = np.clip(.5 + .16 * noise(5, 8) + .10 * noise(40, 9), 0, 1)
def ground(p, H, y0=0):
    """the relief in print: light from the upper left, dots where the sand turns away from it"""
    H = H + .9 * FINE; gx, gy = cv2.Sobel(H, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(H, cv2.CV_32F, 0, 1, ksize=3) / 8; s = np.clip(.62 + .42 * (gx * .55 + gy * .84), 0, 1.2); D = dots(np.clip((.60 - s) * 1.25, 0, .72).astype(f32), 9., 45)[..., None]; k = np.clip((yy - y0) / 60, 0, 1)[..., None] if y0 else 1.
    c = SAND * (1 + .16 * np.clip(s - .62, -.3, .5))[..., None]; q = (c * (1 - D) + DOTC * D) * GRAIN; p.C = (p.C * (1 - k) + q * k).astype(f32); return p
def arms(P, R=None, L=None, fR=(9., 2.), fL=(9., 2.), **kw):
    A = standing(P); A.update(kw); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['fingers'] = {'R': fR, 'L': fL}
    for q, h in (('R', R), ('L', L)):
        if h: A['hands'][q] = (np.array(h[0], float), h[3], palm(P, q, h[1], h[2]), 1)
    return A
def sleeve(P):
    if not hasattr(P, 'cuffs'): m = P.meshes[1]; c = __import__('copy').copy(m); c.T = m.T[np.abs(m.rest[m.T[:, 0], 0]) > .20]; P.cuffs = c
    return P.cuffs
def reach(P, q):
    if not hasattr(P, 'rc'): P.rc = {}
    if q not in P.rc: P.rc[q] = along(P, P.arms, q, ['upperarm01', 'lowerarm01', 'wrist', 'finger3-1', 'finger3-3'])
    return P.rc[q]
def bare(P): P.arms.field = np.full(len(P.arms.rest), -1, f32); P.arms.alt = WET; return P.arms
def down_(P, u): return arms(P, *[((s * .118, -.40 + .03 * u, G0 + .030 + u), (-s * .05, -1, .10 * min(u * 6, 1)), (0, 0, -1), (s * .8, .7, .9)) for s in (-1, 1)], (3., 7.), (3., 7.), root=(0., .02, 0.), pitch=16.)
def prints(P):
    """the shape of the two palms, taken from the hands themselves, seen from straight above"""
    if not hasattr(P, 'pr'): p = Panel(); g = P.ground; P.ground = None; put(P, down_(P, 0.)); m = bare(P); f = np.maximum(*[np.where(reach(P, q)[1], reach(P, q)[0], -1) for q in 'LR']); m.field = (.500 - f).astype(f32); m.alt = 255; P.only(p, View(180, 89, 900, (0, -.45, G0), (540, 960)), m); P.pr = cv2.GaussianBlur((p.I[::SS, ::SS] > 0).astype(f32), (0, 0), 2.5); bare(P); P.ground = g
    return P.pr
def bag(p, x, y, s=1., a=-.5):
    """a leather water bag, empty and flat, its mouth open"""
    q = np.vstack([bez((-60, -150), (-190, -120), (-176, 40)), bez((-176, 40), (-160, 170), (-20, 150)), bez((-20, 150), (150, 176), (168, 30)), bez((168, 30), (190, -90), (58, -150)), bez((58, -150), (40, -190), (52, -232)), bez((-50, -232), (-34, -190), (-60, -150))]) * s; R = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]); f = lambda e: np.asarray(e, float) @ R + [x, y]; poly(p, f(q) + [10, 14], DOTC, 0, .55); shaded(p, f(q), hexa('#B7743A'), hexa('#6E3F1B'), depth=150 * s, pitch=9)
    [p.line(f(bez(*[np.array(e) * s for e in w])), 4, hexa('#4A2A10')) for w in (((-40, -120), (-90, -20), (-60, 90)), ((10, -130), (20, 0), (-10, 110)), ((50, -110), (110, -10), (84, 80)))]; poly(p, f(np.array([(np.cos(t) * 52, np.sin(t) * 17 - 232) for t in np.linspace(0, 6.29, 30)]) * s), hexa('#3A2210'), 5); return p.line(f(np.array([(-42, -178), (0, -168), (44, -178)]) * s), 11, hexa('#E9D3A2'))
def rolled(p, t, P):
    """dry land as far as one can see; then a small round piece of clean earth: once, that is enough"""
    a3 = S.u(3); S.words(p, t, 230, size=112, src=None if t < S.u(1) - .1 else 'rolled in the dust', bottom=690); place(p, t, 'dunes', (66, 716, 1014, 1836)); g = soft(t, a3 + .2, a3 + .9); c = (560, 1706)
    if g > 0: poly(p, ring(c, 160, 0, 360, 72, 66), hexa('#F6E3B4'), 0, .8 * g); p.line(ring(c, 176, -90, 270, 90, 76), 11, RED, soft(t, a3 + .7, a3 + 1.5)); k = cl(t, a3 + 1.5, a3 + 1.8); k > 0 and p.disc((c[0] + 190, c[1] - 40), 60 * k + .1, GOLD, 'x1' if k > .9 else None, INK, 60)
def tap(p, x, y, s=1., wall=-1, edge=62):
    c = np.vstack([bez((x, y - 14 * s), (x, y - 112 * s), (x + wall * 80 * s, y - 112 * s)), [(edge, y - 112 * s)]]); p.line(c, 76 * s, INK); p.line(c, 64 * s, WHITE); p.line(c + [0, 17 * s], 11 * s, hexa('#E2D8C2')); poly(p, rrect(x - 44 * s, y - 34 * s, x + 44 * s, y, 8), SAGE, 5); a, b = x + wall * 62 * s, y - 112 * s; p.line([(a, b - 30 * s), (a, b - 96 * s)], 26 * s, INK); poly(p, rrect(a - 74 * s, b - 122 * s, a + 74 * s, b - 88 * s, 15 * s), SAGE, 5); return poly(p, rrect(a - 42 * s, b - 46 * s, a + 42 * s, b + 44 * s, 10), WHITE, 5)
def nodrop(p, x, y, r, k): drop(p, (x, y), r, WATER); p.cross((x, y + r * .1), r * 1.5, k)
def why(p, t, P):
    S.words(p, t, 230, n=1, src='find no water'); a5 = S.u(5); hy = 1330
    boxed(p, (62, 676, 526, hy), lambda q: (tap(q, 330, 950, 1.0), nodrop(q, 330, 1150, 66, cl(t, .5, .9))), tint=hexa('#FBF1DA')); o = 1.6; P.ground = None; A = arms(P, None, ((.235, -.30, .52), (-.10, -.05, 1), (-.72, -.70, 0), (.5, .3, -1)), fL=(12., 3.)); put(P, A); v = View(8, 4, 1180, (.225, 0, .42), (775, 1090)); d, sd = reach(P, 'L'); m = bare(P); band = np.minimum(np.minimum(d - .335, .47 - d), np.where(sd, 1., -1.)); m.field, m.alt = band.astype(f32), MAT2; w = __import__('copy').copy(m); w.part = THING; w.out = .004; w.field = np.maximum(-band, .010 * np.sin((d + .12 * m.rest[:, 1]) * 2 * np.pi / .038) - .002).astype(f32); w.alt = 255
    def arm(q): P.only(q, v, half(P, m, 'L'), half(P, w, 'L'), half(P, sleeve(P), 'L')); mk = marks(P).see(P, q, v, hands='L', feet=''); q.press(5.4, 3.4, k=v.k); mk and mk(); nodrop(q, 650, 1210, 58, cl(t, o + .5, o + .9))
    boxed(p, (554, 676, 1018, hy), arm, tint=hexa('#FBF1DA')); bare(P); b = S.L[5].t1 - S.base; k = soft(t, b, b + .4); k > .02 and p.say('بِسْمِ اللَّهِ', 'In the name of God', 1368, k, (84, 1000), INK); P.ground = FLOOR + .003
def half(P, m, sd): c = __import__('copy').copy(m); c.T = m.T[np.sign(m.rest[m.T[:, 0], 0]) == side(sd)]; return c
def marks(P):
    if not hasattr(P, 'marks'): P.marks = Marks(P)
    return P.marks
def stoop(P, u):
    """kneeling, bent forward, both palms at a height u over the ground in front of the knees"""
    if not hasattr(P, 'kn'): S_ = sitting(P); put(P, S_); P.kn = (S_, P.joint('upperleg01.L')[1:].copy(), P.joint('lowerleg01.L')[1])
    S_, h, ky = P.kn; p_ = 30. - 34 * u; A = dict(S_); A['pitch'] = p_; A['root'] = hip(P, h, p_); A['spine'] = 24. - 30 * u; A['neck'], A['nod'] = 8., 6.; y = ky - .115
    A['hands'] = {q: (np.array([side(q) * .135, y + .10 * u, FLOOR + .031 + u]), (side(q) * .75, .8, .1), palm(P, q, (-side(q) * .05, -1, .02), (0, 0, -1)), 1) for q in 'LR'}; A['fingers'] = {q: (3., 7.) for q in 'LR'}; return A
def touch(p, t, P):
    """both palms, flat, once"""
    S.words(p, t, 230, n=2, src='find no water'); d = S.L[7].t0 - S.L[6].t0; hem(P, -.02); u = .24 * (1 - soft(t, .3, d * .36)) + .22 * soft(t, d * .60, d * .92); v = View(34, 27, 1000, (0, -.62, FLOOR + .22), (540, 1270)); on = t > d * .35
    if not hasattr(P, 'tm'):  # the print the palms leave is the shape of the palms themselves
        P2 = Panel(); put(P, stoop(P, 0.)); m = bare(P); m.field = (.500 - np.maximum(*[np.where(reach(P, q)[1], reach(P, q)[0], -1) for q in 'LR'])).astype(f32); m.alt = 255; P.only(P2, v, m); P.tm = cv2.GaussianBlur((P2.I[::SS, ::SS] > 0).astype(f32), (0, 0), 1.6); bare(P)
    def draw(q):
        ground(q, np.zeros((HT, W), f32))
        if on: D = dots(P.tm * .66, 9., 45)[..., None]; q.C = q.C * (1 - D) + DOTC * D
        put(P, stoop(P, u)); person(P, q, v, P.meshes[0], P.meshes[1], P.meshes[2], bare(P), P.shins, outer=6., inner=3.9); k = cl(t, d * .35, d * .55)
        if 0 < k < 1:
            r_ = np.random.default_rng(2)
            for w in 'LR':
                c = v(np.array([P.joint(f'finger3-1.{w}')]))[0][:2]
                for i in range(22): a = r_.uniform(0, 6.28); L = (70 + 75 * k ** .5) * r_.uniform(.8, 1.2); q.disc(c + [np.cos(a) * L, np.sin(a) * L * .6], (4 + 6 * r_.random()) * (1 - k) + .5, DOTC)
    boxed(p, BOX, draw); k = cl(t, d * .36, d * .36 + .3); k > 0 and p.disc((156, 772), 66 * k + .1, GOLD, 'x1' if k > .9 else None, INK, 66); P.meshes[1].field = P.f0.copy()
def blow(p, t, P):
    S.words(p, t, 230, n=3, src='rolled in the dust'); v = View(282, 9, 1330, (0, -.20, .68), (450, 1130)); A = arms(P, *[((s * .050, -.265, .615), (-s * .05, -1, .20), (0, .28, 1), (s * .8, .4, -1)) for s in (-1, 1)], (12., 1.), (12., 1.), neck=8., nod=6.)
    def draw(q):
        put(P, A); bare(P); person(P, q, v, P.meshes[0], P.meshes[1], P.arms, outer=5.6, inner=3.6, feet=''); mo = v(np.array([[0, -.175, .728]]))[0][:2]; pa = v(np.array([[0, -.36, .668]]))[0][:2]; r_ = np.random.default_rng(6)
        for i in range(3): e = np.array([[34, -14 + 22 * i], [120, 6 + 26 * i], [205, 22 + 40 * i]]) * [1, .8]; k = (t * .9 + i * .13) % 1.3; q.line(mo + bez(*e), 6, WD, soft(k, 0, .5), alpha=1 - soft(k, .7, 1.2))
        for i in range(120):  # the dust leaves the palms, away from the face
            a, sp, ph = r_.uniform(-.55, .30), r_.uniform(.6, 1.2), r_.uniform(0, 1.5); k = ((t - .35 + ph) % 1.5) / 1.5; k * 1.5 <= t - .2 and q.disc(pa + np.array([np.cos(a), np.sin(a)]) * 470 * sp * k ** .75 + [r_.uniform(-70, 60), 10 + 30 * k * k], (3 + 7 * r_.random()) * (1 - k) ** .5 + .3, DOTC if i % 3 else DUST)
        arc(q, bez(pa + [90, -170], pa + [200, -210], pa + [330, -180]), RED, 14, soft(t, .5, 1.2), 50)
    boxed(p, BOX, draw, tint=hexa('#FBF1DA'))
def facefield(P):
    v = P.meshes[0].rest; y, z = v[:, 1], v[:, 2]; line = -P.meshes[0].field; x = np.abs(v[:, 0]); f = np.minimum(np.minimum(line - .004, np.where(np.abs(v[:, 0]) < .048, .0, -.056) - y), z - np.interp(y, [-.16, -.12, -.06], [.690, .696, .730])); return np.where((x < .042) & (z > np.where(y > -.132, .699, .715)) & (z < .80) & (y < -.04), .01, f)  # no gap where the lips are
def face(p, t, P):
    """both palms pass once over the whole face, from the hairline to the chin"""
    S.words(p, t, 230, n=4, src='find no water'); d = S.L[9].t0 - S.L[8].t0; k = soft(t, .35, d * .62); off = soft(t, d * .62, d * .90); zc = .895 - .205 * k; v = View(0, 3, 1900, (0, -.10, .765), (540, 1130)); h = P.meshes[0]
    A = arms(P, *[((s * (.058 + .07 * off), -.222 - .06 * off, zc - .105 - .16 * off), (-s * .10, .10, 1), (-s * .10, 1, -.08), (s * .9, -.1, -1)) for s in (-1, 1)], (9., 1.), (9., 1.), nod=0.)
    def draw(q):
        put(P, A); bare(P); P.only(q, v, h, P.meshes[1]); y = P.shape(h); g = np.minimum(facefield(P), h.rest[:, 2] - (zc - .03 if off <= 0 else 0)); n = normals(y, h.Q); n = n * np.where(n @ v.f > .15, -1, 1)[:, None]; k > .02 and q.mesh(v, y - v.f * .0015, h.T, WET, (-g).astype(f32), 255, n, np.full(len(y), .5)); P.only(q, v, P.arms); m = marks(P).see(P, q, v, hands='LR', feet=''); q.press(6., 3.8, k=v.k); m and m()
        for s in (-1, 1): arc(q, [(540 + s * 360, 860), (540 + s * 360, 1300)], RED, 15, soft(t, .35, d * .6), 52)
    QUIET.append((WET, WET)); boxed(p, BOX, draw, tint=hexa('#FBF1DA')); QUIET.pop()  # no lines at the eyes and lips of a face without features
def over(P, q, c, z=0., f=(6., 1.)):
    """one hand lies in front, palm down; the other palm lies across its back at c metres from the wrist (minus: on the forearm)"""
    s = side(q); o = -s; w = np.array([s * .055, -.375, .16]); u = unit([-s * .22, -1, 0]); a = unit([o * -.94, -.34, 0]); at = w + u * c + np.array([0, 0, .036 + z]); return w, u, a, at - a * .085
def pair(P, q, c, z=0.):
    s = side(q); w, u, a, wo = over(P, q, c, z); H = {q: (w, u, (0, 0, -1), (s * .9, .5, -.2)), 'LR'[q == 'L']: (wo, a, (u * [0, 0, 0] + [0, 0, -1]), (-s * 1., .4, .3))}; return arms(P, H['R'], H['L'], (7., 1.), (7., 1.))
def rest(P): return arms(P, *[((s * .125, -.375, .16), (-s * .06, -1, 0), (0, 0, -1), (s * .9, .5, -.2)) for s in (-1, 1)], (7., 2.), (7., 2.))
def backs(p, t, P):
    """the left palm over the back of the right hand to the wrist, then the other way round"""
    S.words(p, t, 230, n=5, src='rolled in the dust'); P.ground = None; d = S.L[10].t0 - S.L[9].t0; m_ = d * .5; q = 'R' if t < m_ else 'L'; s0 = t if t < m_ else t - m_; e = min(m_, d - m_); k = soft(s0, e * .18, e * .74); z = .05 * (1 - soft(s0, 0, .2)) + .06 * soft(s0, e * .74, e); v = View(180, 76, 1760, (0, -.385, .16), (540, 1130))
    def draw(g):
        put(P, blend(rest(P), pair(P, q, .185 - .175 * k, z), soft(s0, -.02, e * .24) * (1 - soft(s0, e * .76, e * .98)))); m = bare(P); r = {a: reach(P, a) for a in 'LR'}; F = lambda a, lv: np.where(r[a][1], r[a][0] - lv, -1); f = F(q, .795 - .285 * k); f = np.maximum(f, F('R', .510 + .30 * (soft(s0, 0, e * .2) - soft(s0, e * .76, e * .96)))) if q == 'L' else f; up = P.shape(m); N = normals(up, m.Q); m.field = np.where(N[:, 2] > -.15, f, -.01).astype(f32); person(P, g, v, P.meshes[0], P.meshes[1], m, outer=6., inner=3.9, feet='')
        for a, X in (('R', 926), ('L', 154)): (a == q and s0 > e * .72 or a == 'R' and q == 'L') and g.disc((X, 770), 50, SAGE, '1' if a == 'R' else '2', PAPER, 66)
    boxed(p, BOX, draw, tint=hexa('#FBF1DA')); P.ground = FLOOR + .003
def elbow(p, t, P):
    a11 = S.u(11); S.words(p, t, 230, src=None); P.ground = None; k = soft(t, .9, S.L[11].t0 - S.L[10].t0 - 1.0); v = View(180, 76, 1600, (-.09, -.33, .16), (560, 1090)); z = .08 * (1 - soft(t, .3, .8)) + .10 * soft(t, a11 - .7, a11 - .1); c = .185 - .425 * k
    def draw(g):
        A = blend(rest(P), pair(P, 'R', c, z), soft(t, .2, .8) * (1 - soft(t, a11 - .7, a11 + .1))); put(P, A); m = bare(P); r = {a: reach(P, a) for a in 'LR'}; up = P.shape(m); N = normals(up, m.Q); f = np.where(r['R'][1], r['R'][0] - (.795 - .598 * k), -1); m.field = np.where(N[:, 2] > -.35, f, -.01).astype(f32); person(P, g, v, P.meshes[0], P.meshes[1], m, outer=5.6, inner=3.6, feet=''); e = v(np.array([P.joint('lowerarm01.R'), P.joint('wrist.R')]))[:, :2]; u = unit(e[1] - e[0]); n = np.array([-u[1], u[0]])
        for a, col, o in ((e[1], SAGE, .3), (e[0], RED, 1.0)): g.line([a - n * 96, a + n * 150], 9, col, soft(t, o, o + .4), dash=(24, 15))
    boxed(p, (62, 676, 1018, 1560), draw, tint=hexa('#FBF1DA')); t > a11 and p.tick((912, 780), 62, cl(t, a11, a11 + .3)); P.ground = FLOOR + .003
def water(p, t, P):
    """the tap from before shakes; one drop, then a stream; the dust leaves the page"""
    a, b = .9, 1.7; sh = 7 * np.sin(t * 60) * (.25 < t < a); x, y, by = 540, 930, 1500; e = 1 - soft(t, b, b + 1.6); H = TR * e; q = Panel(); ground(q, H, 640); p.C = q.C * e + p.C * (1 - e) if e < 1 else q.C; S.words(p, t, 230, src='let him use it')
    tap(p, x + sh, y, 1.25, -1, -40); bowl = np.vstack([bez((x - 250, by), (x - 230, by + 190), (x, by + 196)), bez((x, by + 196), (x + 230, by + 190), (x + 250, by))]); poly(p, bowl, hexa('#C08A55'), 0)
    if a - .5 < t < b: u = cl(t, a - .5, a - .1) ; g = cl(t, a, b - .1) ** 2; drop(p, (x, y + 34 * u + (by - y - 40) * g), 30 * u + .5, WATER)
    lv = by + 90 - 78 * soft(t, b, b + 2.4); X_ = np.linspace(-1, 1, 40); wd = 250 * np.sqrt(max(1 - ((lv - by) / 200) ** 2, .1)); t > b and poly(p, np.vstack([np.stack([x + X_ * wd, lv + 6 * np.sin(X_ * 9 + t * 8)], 1), bez((x + wd, lv), (x + 210, by + 184), (x, by + 188)), bez((x, by + 188), (x - 210, by + 184), (x - wd, lv))]), WATER, 0)
    if t > b: stream(p, (x, y), (x, lv), 60, t, cl(t, b, b + .25)); t > b + .25 and splash(p, (x, lv), t, 84, 9)
    p.line(np.vstack([bowl, bowl[:1]]), 7); return p.line([(x - 276, by), (x + 276, by)], 16)
def smooth(p, t, P):
    """the wind draws its small waves in the clean sand, from the left to the right"""
    S.words(p, t, 230, src="5:6"); T1 = S.end - S.L[13].t0 - .8; f = np.clip((t - .5) / (T1 - .5) * 1.75 - .55 * xx / W - ORDER * .55, 0, 1); f = f * f * (3 - 2 * f); H = TR; ground(p, H + 1.4 * np.sin((yy + .25 * xx + 26 * np.sin(xx / 170)) * 2 * np.pi / 74) * f, 640); r_ = np.random.default_rng(9)
    for i in range(9): y = 760 + 118 * i + 40 * r_.random(); L = 230 + 260 * r_.random(); s = r_.uniform(520, 760); x = (r_.uniform(0, 1700) + t * s) % 1900 - 400; X_ = np.linspace(x, x + L, 40); p.line(np.stack([X_, y + 13 * np.sin(X_ / 90 + i)], 1), 4, WHITE, alpha=.75 * np.sin(np.pi * cl(t, .2, T1 + .6)))
    for i in range(150): y = r_.uniform(700, 1880); s = r_.uniform(420, 900); x = (r_.uniform(0, W) + t * s) % (W + 80) - 40; p.disc((x, y + 9 * np.sin(x / 60 + i)), r_.uniform(1.4, 3.6), DOTC) if .2 < t < T1 + .4 else None
STEPS = S.steps([(0, rolled), (4, why), (6, touch), (7, blow), (8, face), (9, backs), (10, elbow), (12, water), (13, smooth)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
