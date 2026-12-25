"""how-socks: wiping over the socks. The page is a woven care label sewn on with thread; it swings round to its other side at every step.
Second ink: bottle green, with leather. The surprise: a window cut in the leather along a dotted line, that shows the clean foot inside."""
from kit import *
inks(second='#2C6A5B', paper='#F3EBDA'); TURN = .8; S = Script('how-socks', 14, hold={3: .4, 10: .4, 13: 1.2}); BODY = lambda: Body(1, 1); Z = FLOOR; LEATHER, LDOT, WOOL = hexa('#C08A55'), hexa('#7A4A22'), hexa('#D8D2C2'); QUIET.append((WET, WET))
FILL[THING], DOT[THING] = LEATHER, LDOT; FILL[15], DOT[15] = WOOL, hexa('#7D8A86'); THICK = 15; CUFF = THING2; FILL[CUFF], DOT[CUFF] = SAGE, hexa('#173F35')
yy, xx = np.mgrid[0:HT, 0:W].astype(f32); WEAVE = (1 + .020 * np.sin(xx * 2 * np.pi / 7) * np.sin(yy * 2 * np.pi / 7) + .010 * np.sin(yy * 2 * np.pi / 3.5))[..., None].astype(f32); M.SHEET[:] = M.SHEET * WEAVE
CLOTH = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, (HT, W)).astype(f32), (0, 0), 1.2)[..., None]; WOOLBG = (hexa('#234F45') * (1 + .10 * CLOTH) * (1 + .07 * np.sin((xx + yy) * 2 * np.pi / 9))[..., None]).astype(f32); MOVE = lambda a, b, x, n: tag(a, b, x, n, WOOLBG)
def label(p):
    """the sewn edge of the label"""
    e = 26; q = rrect(e, e, W - e, HT - e, 30); return p.line(np.vstack([q, q[:1]]), 7, SAGE, dash=(30, 17))
def socks(P):
    """leather socks, a low cloth one, a thick wool one: all cut from the same foot"""
    if not hasattr(P, 'sock'):
        T = P.d['f_tights']; t = P.V[T].mean(1)
        def make(part, out, top, soft_): m = Mesh(P, T[t[:, 2] < -.46], part, out, soft_, 1); m.rest = m.S @ m.V; m.field = np.maximum(m.rest[:, 2] - (P.floor + top), -1).astype(f32); m.alt = 255; m.top = top; return m
        P.sock, P.low, P.wool, P.cuff = make(THING, .007, .27, 3), make(THICK, .006, .072, 3), make(THICK, .014, .25, 3), make(CUFF, .021, .25, 3); P.cuff.field = np.maximum(P.cuff.field, P.floor + .185 - P.cuff.rest[:, 2])
    return P.sock
def lift(P, sd, dz=0., back=0.): A = standing(P); A['feet'] = {q: (np.array([side(q) * .105, back, P.j('foot.L')[2] + (dz if q == sd or sd == 'B' else 0.)]), (0, -1, .1), 0., 0.) for q in 'LR'}; return A
def stop(p, xy, r, k=1.):
    a = np.radians(np.arange(8) * 45 + 22.5); q = np.stack([xy[0] + np.cos(a) * r, xy[1] + np.sin(a) * r], 1); poly(p, q, GOLD, 8, k); i = np.stack([xy[0] + np.cos(a) * r * .86, xy[1] + np.sin(a) * r * .86], 1); p.line(np.vstack([i, i[:1]]), 5, alpha=k); return p.text('STOP', (xy[0], xy[1] + r * .06), int(r * .53), INK, 900, anchor='mm', alpha=k)
def leave(p, t, P):
    label(p); m = socks(P); P.ground = None; a2, a3 = S.u(2), S.u(3); S.words(p, t, 230, size=124 if t < S.u(1) - .1 else 112, src=None if t < S.u(1) - .1 else 'leave them')
    pull = (soft(t, .05, .6) * .5 + .5 * soft(t, S.u(1) + .3, a2 - .8) * (1 + .10 * np.sin(t * 13))) * (1 - soft(t, a2 + .02, a2 + .26)); dz = .050 * pull; A = lift(P, 'B', dz); A['feet'] = {q: (h[0], h[1], 9. * pull, 0.) for q, h in A['feet'].items()}; v = View(66, 10, 2050, (0, -.06, Z + .12), (540, 1270)); g = soft(t, a3 - .1, a3 + .9); keep = p.C.copy()
    put(P, A); P.only(p, v, m); p.press(6.4, 4.2, k=v.k); y0 = v(np.array([[0, 0, Z - .01]]))[0][1]; p.line([(90, y0 + 64), (990, y0 + 64)], 6)
    q = [v(np.array([[side(s) * .105, .062, Z + .05 + dz]]))[0][:2] for s in 'LR']
    if pull > .1: [arc(p, bez(e + [44, 60], e + [96, -30], e + [70, -170 - 60 * pull]), RED, 13, min(pull * 1.6, 1), 46) for e in q]
    if g > 0:  # the window in the leather: a foot, washed, inside the sock
        P2 = Panel(); put(P, lift(P, 'B')); f = one(P, P.shins, 'L'); f.field, f.alt = (P.floor + .30 - P.shins.rest[:, 2]).astype(f32), WET; P.only(P2, v, f); P2.press(6, 3.8, k=v.k); c = v(np.array([[.105, -.085, Z + .052]]))[0][:2]; r = ring(c, 262 * g, 0, 360, 80, 124 * g); poly(p, r, WHITE, 0); m2 = np.zeros((HT, W), np.uint8); cv2.fillPoly(m2, [np.int32(r * 8)], 255, cv2.LINE_AA, 3); m2 = (m2 / 255.).astype(f32)[..., None]; p.C = (p.C * (1 - m2) + P2.C * m2).astype(f32); p.line(np.vstack([r, r[:1]]), 8, RED, dash=(20, 13)); g > .9 and drop(p, (250, 860), 62 * soft(t, a3 + .8, a3 + 1.2) + 1); g > .9 and p.tick((250, 1010), 52, cl(t, a3 + 1.2, a3 + 1.5))
    k = cl(t, a2 - .22, a2 + .02); w = 1 - soft(t, a3 - .35, a3)
    if k > 0 and w > 0: stop(p, (540, 1240 - 700 * (1 - k ** 2)), 215, w)
    P.ground = FLOOR + .003
def cut(p, keep, y, x0, x1):
    """a clean break line across a leg, as in a technical drawing: above y nothing is printed"""
    p.C[:int(y) - 16] = keep[:int(y) - 16]; row = np.abs(p.C[int(y) + 6, int(x0):int(x1)] - keep[int(y) + 6, int(x0):int(x1)]).sum(-1) > .12; i = np.where(row)[0]
    if len(i): a, b = x0 + i[0] - 3, x0 + i[-1] + 3; X = np.linspace(a, b, 60); Y = y + 13 * np.sin((X - a) / (b - a) * 2 * np.pi); q = np.vstack([np.stack([X, Y], 1), [(b + 6, y - 40), (a - 6, y - 40)]]); m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(q * 8)], 255, cv2.LINE_AA, 3); m = (m / 255.).astype(f32)[..., None]; p.C = (p.C * (1 - m) + keep * m).astype(f32); p.line(np.stack([X, Y], 1), 7)
    return p
def hide(P, top): P.shins.field, P.shins.alt = np.maximum(-1, P.floor + top - .03 - P.shins.rest[:, 2]).astype(f32), 255
def one(P, m, sd):
    if not hasattr(P, 'half'): P.half = {}
    k = (id(m), sd)
    if k not in P.half: c = __import__('copy').copy(m); c.T = m.T[np.sign(m.rest[m.T[:, 0], 0]) == side(sd)]; P.half[k] = c
    h = P.half[k]; h.field, h.alt = m.field, m.alt; return h
def wear(p, t, P):
    label(p); m = socks(P); S.words(p, t, 230, n=1, src='feet were clean'); d = S.L[5].t0 - S.L[4].t0; P.ground = None; put(P, lift(P, 'B')); v = View(62, 13, 2150, (.105, -.075, Z + .12), (500, 1235)); keep_ = p.C.copy(); a, b, c = .1, d * .34, d * .52; f = one(P, P.shins, 'L'); w = soft(t, a, a + .8); dry_ = soft(t, b, b + .6); z, y = P.shins.rest[:, 2] - P.floor, P.shins.rest[:, 1]; lo = .47 * dry_ - .01; f.field = np.minimum(np.minimum(.17 - z, w * .47 - (y + .20) - .8 * z), (y + .20) + .8 * z - lo).astype(f32); f.alt = WET; on = soft(t, c, d - .5); way_ = (P.shins.rest[:, 1] + .21) + np.maximum(z - .06, 0) * 1.15
    if on > .01: f.alt = 255; f.field = np.minimum(on * .52 - way_ - .012, .235 - z).astype(f32)
    s = one(P, m, 'L'); keep = m.field
    way = (m.rest[:, 1] + .21) + np.maximum(m.rest[:, 2] - P.floor - .06, 0) * 1.15; s.field = np.maximum(keep, (way - on * .52)).astype(f32); P.only(p, v, f, *([s] if on > .01 else [])); mk = None
    if not hasattr(P, 'marks'): P.marks = Marks(P)
    mk = P.marks.see(P, p, v, hands='', feet='L') if on < .02 else None; p.press(6.6, 4.2, k=v.k); mk and mk(); cut(p, keep_, 700, 380, 980); tp = 1 - soft(t, b, b + .5); x, y = v(np.array([[.105, -.105, Z + .068]]))[0][:2]
    if a < t < b + .1: stream(p, (x, 832), (x, y + 24), 48, t, cl(t, a, a + .25)); splash(p, (x, y + 20), t, 74, 8)
    if tp > .02: c_ = bez((x - 330 * (1 - tp), 830 - 8), (x - 330 * (1 - tp), 716), (x - 120 - 330 * (1 - tp), 716)); c_ = np.vstack([c_, [(44 - 330 * (1 - tp), 716)]]); p.line(c_, 62, INK); p.line(c_, 50, WHITE); e_ = c_[0]; poly(p, rrect(e_[0] - 36, e_[1] - 22, e_[0] + 36, e_[1] + 10, 8), SAGE, 5)
    yb = v(np.array([[.105, 0, Z - .01]]))[0][1] + 60; p.line([(90, yb), (990, yb)], 6)
    for i, (x, o) in enumerate(((300, a), (540, b), (780, c))):  # washed, dried, worn
        h = t > o; y1 = 1700; p.disc((x, y1), 72, INK); p.disc((x, y1), 65, GOLD if h else PAPER)
        if i == 0: drop(p, (x, y1), 34, BLUE if h else PAPER)
        elif i == 1: drop(p, (x, y1), 34, PAPER); h and p.line([(x - 46, y1 + 46), (x + 46, y1 - 46)], 10, RED)
        else: q = np.array([(-18, -44), (20, -44), (20, 34), (-46, 34), (-46, 12), (-18, 0)]) + [x + 8, y1 + 4]; poly(p, q, LEATHER if h else PAPER, 5)
        i < 2 and arc(p, [(x + 88, y1), (x + 152, y1)], INK, 9, 1, 30)
    P.ground = FLOOR + .003
def ankle_line(p, t, P):
    label(p); m = socks(P); S.words(p, t, 230, n=2, src=None if t < S.u(6) - .1 else 'cloth socks'); a6 = S.u(6); d = S.L[7].t0 - S.L[5].t0; P.ground = None; put(P, lift(P, 'B')); X = (222, 532, 842); f = np.full(len(P.shins.rest), -1, f32)
    for i, (s, o) in enumerate(((m, .0), (P.low, .9), (P.wool, a6 + 1.0))):
        k = soft(t, o - .1, o + .4)
        if k <= 0: continue
        v = View(84, 8, 1080, (.105, -.075, Z + .12), (X[i], 1230 + 60 * (1 - k))); c = p.C.copy(); hide(P, s.top); P.only(p, v, one(P, P.shins, 'L'), one(P, s, 'L')); p.press(5.6, 3.6, k=v.k); cut(p, c, 815, X[i] - 60, X[i] + 190); y = v(np.array([[.105, .0, Z + .098]]))[0][1]; p.C = c * (1 - k) + p.C * k
        if i < 2 or True: p.line([(X[i] - 128, y), (X[i] + 150, y)], 7, RED, soft(t, o + .3, o + .7), dash=(20, 13))
        yb = 1500; i == 0 and p.tick((X[i], yb), 52, cl(t, o + .7, o + 1.)); i == 1 and p.cross((X[i], yb), 52, cl(t, o + .7, o + 1.)); i == 2 and p.text('?', (X[i], yb), 130, SAGE, 900, anchor='mm', alpha=cl(t, o + .7, o + 1.))
    P.shins.field, P.shins.alt = f, WET; p.line([(90, 1384), (990, 1384)], 6); P.ground = FLOOR + .003
def arms(P, R=None, L=None, fR=None, fL=None, **kw):
    A = standing(P); A.update(kw)
    for q, h, f in (('R', R, fR), ('L', L, fL)):
        if h: A['hands'][q] = (np.array(h[0], float), h[3], palm(P, q, h[1], h[2]), 1)
        if f: A['fingers'][q] = f
    return A
def next_time(p, t, P):
    label(p); m = socks(P); S.words(p, t, 230, n=3, src='wiped over them'); d = S.L[8].t0 - S.L[7].t0; P.ground = None; put(P, standing(P)); r = {q: along(P, P.arms, q, ['upperarm01', 'lowerarm01', 'wrist', 'finger3-1', 'finger3-3']) for q in 'LR'} if not hasattr(P, 'ch') else P.ch; P.ch = r; v = View(0, 4, 610, (0, 0, .05), (500, 1220)); h = P.meshes[0]; e = [d * k for k in (.10, .28, .46, .64)]
    P.arms.field, P.arms.alt = np.maximum(*[np.where(r[q][1], r[q][0] - .195 - 9 * (t < e[1]), -1) for q in 'LR']).astype(f32), WET; P.shins.field = np.full(len(P.shins.rest), -1, f32); P.pant_long = getattr(P, 'pant_long', None); keep = P.meshes[2].field; P.meshes[2].field = P.pant; P.only(p, v, *P.meshes[:4], m); y = P.shape(h); n = normals(y, h.Q); n = n * np.where(n @ v.f > .15, -1, 1)[:, None]; w = h.rest; line = -h.field; F = np.minimum(np.minimum(line - .004, np.where(np.abs(w[:, 0]) < .048, .0, -.056) - w[:, 1]), w[:, 2] - np.interp(w[:, 1], [-.16, -.12, -.06], [.690, .696, .730])); F = np.where((np.abs(w[:, 0]) < .042) & (w[:, 2] > .715) & (w[:, 2] < .80) & (w[:, 1] < -.04), .01, F)
    if t > e[0]: p.mesh(v, y - v.f * .0015, h.T, WET, (-F).astype(f32), 255, n, np.full(len(y), .45))
    if t > e[2]: p.mesh(v, y - v.f * .0015, h.T, WET, (-h.field).astype(f32), 255, n, np.full(len(y), .3))
    p.press(4.8, 3.1, k=v.k); P.meshes[2].field = keep; f = v(np.array([[0, -.10, Z + .06]]))[0][:2]; g = soft(t, e[3], e[3] + .5); q = rrect(f[0] - 165, f[1] - 120, f[0] + 165, f[1] + 76, 40); p.line(np.vstack([q, q[:1]]), 9, RED, g, dash=(24, 15))
    for i, (o, a, b) in enumerate(zip(e[:3], ((720, 770), (800, 1180), (250, 742)), (v(np.array([[.05, -.1, .80]]))[0][:2], v(np.array([[.268, -.02, .28]]))[0][:2], v(np.array([[-.07, -.05, .885]]))[0][:2]))):
        if t > o: k = soft(t, o, o + .35); p.line([a, b], 5, INK, k); p.disc(a, 40, INK); p.disc(a, 34, BLUE, '123'[i], INK, 46)
    P.ground = FLOOR + .003
def top(p, t, P):
    label(p); S.words(p, t, 230, n=4, src='wiped over them'); return boxed(p, (70, 690, 1010, 1590), lambda q: wipe(q, t, P), 8, 30, hexa('#E3E7D3'))
def wipe(p, t, P):
    """the right hand, wet, slides once from the toes over the top of the foot to the shin"""
    m = socks(P); hide(P, m.top); d = S.L[9].t0 - S.L[8].t0; P.ground = None; a, b = d * .30, d * .76; k = soft(t, a, b); w = m.rest - [-.105, 0, P.floor]; put(P, lift(P, 'B'))
    if not hasattr(P, 'ridge'):  # the line over the middle of the foot, read from the sock itself: seen from the heel, the outermost point at every angle
        ang, r = np.degrees(np.arctan2(w[:, 2] - .03, -w[:, 1])), np.hypot(w[:, 1], w[:, 2] - .03); mid = np.abs(w[:, 0]) < .016; A = np.linspace(2, 77, 60); q = np.array([(lambda i: [w[i, 1].item(), w[i, 2].item()])(np.where(mid & (np.abs(ang - e) < 2.5))[0][np.argmax(r[mid & (np.abs(ang - e) < 2.5)])]) for e in A]); q = np.stack([np.convolve(np.pad(q[:, i], 4, 'edge'), np.ones(9) / 9, 'valid') for i in (0, 1)], 1); L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; P.ridge = (q, L / L[-1], np.interp(ang, A, L / L[-1], 0, 2), normals(m.rest, m.Q))
    q, L, prog, N0 = P.ridge; at = lambda u: np.array([np.interp(u, L, q[:, 0]), np.interp(u, L, q[:, 1])]); u = k; c = at(u); s = at(min(u + .06, 1)) - at(max(u - .06, 0)); s = np.array([0, *s]) / np.hypot(*s); n = np.array([0, -s[2], s[1]]); n = n if n[2] - n[1] > 0 else -n
    v = View(292, 24, 2300, (-.105, -.09, Z + .13), (540, 1205)); s_ = one(P, m, 'R'); P.only(p, v, s_, one(P, P.shins, 'R')); y = P.shape(m); wet = np.minimum(np.minimum(u + .02 - prog, .030 - np.abs(w[:, 0])), (N0[:, 2] - N0[:, 1] - .35) * .05); N = normals(y, m.Q); N = N * np.where(N @ v.f > .15, -1, 1)[:, None]; k > .02 and p.mesh(v, y - v.f * .0025, s_.T, WET, (-wet).astype(f32), 255, N)
    tip = np.array([-.108, c[0], Z + c[1]]) + n * .005 + np.array([0, -.02, .09]) * (1 - soft(t, .05, a)) + n * .02 * soft(t, b + .1, d); B = arms(P); B['root'] = np.array([-.21, .24, -.42 + .24 * k]); B['pitch'] = 58.; R = palm(P, 'R', unit(-s + [.42, 0, 0]), -n); B['fingers']['R'] = ((12., 7., 6., 7., 9.), 4.); B['hands']['R'] = (np.array([-.1, .1, -.5]), (-.8, .5, .5), R, 1); bn = P.i['finger3-3.R']
    P.shins.field, P.shins.alt = np.full(len(P.shins.rest), -1, f32), WET; P.arms.field = np.full(len(P.arms.rest), -1, f32); put(P, B)
    for _ in range(3): B['hands']['R'] = (B['hands']['R'][0] + tip - P.p[bn], *B['hands']['R'][1:]); put(P, B)
    P.only(p, v, one(P, P.arms, 'R'), one(P, sleeve(P), 'R'))
    if not hasattr(P, 'marks'): P.marks = Marks(P)
    mk = P.marks.see(P, p, v, hands='R', feet=''); p.press(6.4, 4.2, k=v.k); mk(); yb = v(y[s_.T.ravel()])[:, 1].max() + 9; p.line([(90, yb), (990, yb)], 6)
    e = v(np.array([[-.105, *(at(x) + [n_ * g for n_ in (-1, 1)] )] for x, g in ((.04, .075), (.35, .085), (.55, .10), (.80, .085))]) + [0, 0, Z])[:, :2]; k < .97 or arc(p, bez(e[0], (e[1] + e[2]) / 2 * 1.0, e[3]), RED, 13, soft(t, b, d - .5), 50)
    if t < a + .1: f = v(np.array([P.joint('finger3-3.R')]))[0][:2]; [drop(p, (f[0] + x, f[1] + 30 + 110 * ((t * 1.3 + i * .4) % 1)), 11) for i, x in enumerate((-34, 8, 46))]
    P.ground = FLOOR + .003
def sleeve(P):
    if not hasattr(P, 'cuffs'): m = P.meshes[1]; c = __import__('copy').copy(m); c.T = m.T[np.abs(m.rest[m.T[:, 0], 0]) > .20]; P.cuffs = c
    return P.cuffs
DUSTY = [(x, y, r) for x, y, r in np.random.default_rng(12).random((46, 3)) * [1, 1, 1]]
def sole(p, t, P):
    """the sole, dusty from the road, turns away and shows the top"""
    label(p); m = socks(P); S.words(p, t, 230, src='bottom would deserve', size=108); a10 = S.u(10); g = soft(t, a10 + .2, a10 + 1.3); P.ground = None; put(P, lift(P, 'B')); el = -74 + 122 * g; v = View(0, el, 1900, (0, -.075, Z + .06 + .03 * g), (516, 1200)); P.only(p, v, m); p.press(6.2, 4., k=v.k)
    if g < .5:
        q = P.shape(m); N = normals(q, m.Q); low = np.where((N[:, 2] < -.6) & (m.rest[:, 2] < P.floor + .02))[0]; a = v(q[np.random.default_rng(3).permutation(low)])[:, :2]; k_ = []; [k_.append(e) for e in a if all(np.hypot(*(e - o)) > 27 for o in k_)]; [p.disc(e, (3 + 7 * ((i * 37) % 10) / 10) * (1 - cl(g, .02, .25)) + .01, DUST) for i, e in enumerate(k_) if g < .25]
        t > 1.4 and p.text('?', (516, 1240), 200, RED, 900, anchor='mm', alpha=soft(t, 1.4, 1.8) * (1 - g * 2))
    else:
        for sd in 'LR': e = v(np.array([[side(sd) * .112, -.17, Z + .07], [side(sd) * .105, -.02, Z + .12]]))[:, :2]; arc(p, e, hexa('#2F7FA3'), 20, soft(t, a10 + 1.3, a10 + 2.1), 56)
        p.tick((900, 1560), 62, cl(t, a10 + 2.1, a10 + 2.5))
    e = soft(t, .4, .8); poly(p, [(60, 1560), (250, 1560), (286, 1605), (250, 1650), (60, 1650)], SAGE, 5, e); p.disc((250, 1605), 9, PAPER); p.text('Ali', (92, 1608), 58, PAPER, 800, anchor='lm', alpha=e); P.ground = FLOOR + .003
def sun(p, x, y, r=34): [p.line([(x + np.cos(a) * r * 1.3, y + np.sin(a) * r * 1.3), (x + np.cos(a) * r * 1.65, y + np.sin(a) * r * 1.65)], 6) for a in np.arange(8) * np.pi / 4]; p.disc((x, y), r + 5, INK); return p.disc((x, y), r, GOLD)
def moon(p, x, y, r=36): t = np.linspace(-2.0, 2.0, 40); a = np.stack([x - np.cos(t) * r * 1. + r * .3, y + np.sin(t) * r], 1); b = np.stack([x - np.cos(t[::-1]) * r * .55 + r * .30, y + np.sin(t[::-1]) * r], 1); return poly(p, np.vstack([a, b]), hexa('#DCE3EE'), 5)
def little_sock(p, x, y, s=1., off=0.):
    q = np.array([(-26, -96), (28, -96), (30, 40), (-84, 40), (-92, 8), (-30, -14)]) * s; r = np.radians(-28 * off); return shaded(p, q @ np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) + [x + 40 * off, y - 130 * off], LEATHER, LDOT, depth=70 * s)
def days(p, t, P):
    label(p); a12 = S.u(12); S.words(p, t, 230, n=5, src='three days and nights', size=104); d = S.L[13].t0 - S.L[11].t0; o1, o2 = 1.3, 2.7; y = 890
    q = [(90, y + 60), (90, y - 60), (170, y - 130), (250, y - 60), (250, y + 60)]; poly(p, q, WHITE, 6); poly(p, [(66, y - 52), (170, y - 146), (274, y - 52)], hexa('#B5432A'), 6); poly(p, rrect(146, y - 12, 194, y + 60, 6), SAGE, 5)
    k = cl(t, o1, o1 + .3); k > 0 and sun(p, 366, y, 33 * k); k2 = cl(t, o1 + .35, o1 + .65); k2 > 0 and moon(p, 470, y, 36 * k2); y2 = 1210; s = np.array([(74, y2 + 66), (150, y2 - 66), (190, y2 - 66), (266, y2 + 66)]); poly(p, s, hexa('#8D8B7C'), 6); p.line([(170, y2 + 60), (170, y2 - 60)], 7, WHITE, dash=(24, 16))
    for i in range(3): a = o2 + i * .34; k = cl(t, a, a + .22); k > 0 and sun(p, 362 + i * 172, y2, 30 * k); k = cl(t, a + .16, a + .38); k > 0 and moon(p, 450 + i * 172, y2, 32 * k)
    p.line([(80, 1050), (960, 1050)], 5, SAGE, dash=(18, 14)); off = soft(t, a12 + .1, a12 + .8)
    little_sock(p, 620, y + 14, .85, off * .5); little_sock(p, 946, y2 + 14, .85, off * .5); y3 = 1610; e = soft(t, a12 + 1.0, a12 + 1.5)
    if t > a12 - .2: p.line([(80, 1345), (960, 1345)], 5, SAGE, dash=(18, 14)); tub(p, 330, y3, soft(t, a12 + .9, a12 + 1.8), t); little_sock(p, 740, y3 + 44, 1.1, off * .9)
def tub(p, x, y, k, t):
    b = np.vstack([[(x - 220, y - 70)], bez((x - 220, y - 70), (x - 206, y + 86), (x - 120, y + 92)), bez((x + 120, y + 92), (x + 206, y + 86), (x + 220, y - 70))]); poly(p, b, WHITE, 6); lv = y - 40 * k
    if k > .05: w = 205 + 0 * k; X_ = np.linspace(x - 210, x + 210, 60); poly(p, np.vstack([np.stack([X_, lv + 5 * np.sin(X_ * .05 + t * 5)], 1), bez((x + 206, y), (x + 196, y + 84), (x + 118, y + 88)), bez((x - 118, y + 88), (x - 196, y + 84), (x - 206, y))]), BLUE, 0, .95); p.line(np.vstack([b, b[:1]]), 6)
    p.line([(x - 246, y - 70), (x + 246, y - 70)], 14); [p.line([(x + s * 130, y + 92), (x + s * 146, y + 128)], 12) for s in (-1, 1)]; c = bez((x - 190, y - 80), (x - 190, y - 230), (x - 90, y - 190)); p.line(c, 26); p.line(c, 15, hexa('#D5DDD6')); k > .02 and k < .98 and stream(p, (x - 90, y - 182), (x - 90, lv), 26, t); return p
def dawn(p, t, P):
    label(p); m = socks(P); S.words(p, t, 230, size=120); k = soft(t, 0, 2.6); w = (230, 640, 830, 1160); G = np.linspace(0, 1, w[3] - w[1])[:, None, None]; sky = hexa('#6F86A8') * (1 - G) + (hexa('#F0C79A') * k + hexa('#8FA0B8') * (1 - k)) * G; p.C[w[1]:w[3], w[0]:w[2]] = sky * GRAIN[w[1]:w[3], w[0]:w[2]]; x, y = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
    rng_ = np.random.default_rng(6)
    for cx, cy, sx, sy in ((w[0], w[3], 1, -1), (w[2], w[3], -1, -1), (w[0], w[1], 1, 1), (x, w[3], 1, -1), (x, w[3], -1, -1)):  # frost grows from the corners of the panes
        for i in range(7):
            a = np.radians(8 + i * 12.5); L = (150 + 60 * rng_.random()) * (1 - .35 * k); e = np.array([cx + sx * np.cos(a) * L, cy + sy * np.sin(a) * L]); p.line([(cx, cy), e], 3, WHITE, alpha=.9)
            for j in (.45, .65, .85): b = np.array([cx, cy]) + (e - [cx, cy]) * j; [p.line([b, b + np.array([sx * np.cos(a + g), sy * np.sin(a + g)]) * L * .16], 2.4, WHITE, alpha=.9) for g in (-.7, .7)]
    p.line([(w[0], w[1]), (w[2], w[1]), (w[2], w[3]), (w[0], w[3]), (w[0], w[1])], 14); p.line([(x, w[1]), (x, w[3])], 9); p.line([(w[0], y), (w[2], y)], 9); poly(p, [(w[0] - 40, w[3]), (w[2] + 40, w[3]), (w[2] + 40, w[3] + 34), (w[0] - 40, w[3] + 34)], WHITE, 6)
    P.ground = None; A = lift(P, 'B'); A['feet'] = {q: (h[0] + [0, .05 * side(q), 0], h[1], 0., side(q) * 13.) for q, h in A['feet'].items()}; put(P, A); keep = m.part; v = View(46, 14, 1150, (0, -.07, Z + .05), (530, 1590)); g = np.zeros((HT * SS, W * SS), np.uint8); cv2.fillPoly(g, [np.int32(np.array([(300, 1470), (720, 1470), (860, 1690), (330, 1690)]) * SS)], 255); p.stamp(g, hexa('#F8D9A8'), alpha=.75 * k); m.part = THICK; m.alt = 255; P.only(p, v, P.wool, P.cuff); m.part = keep; p.press(6, 3.8, k=v.k); p.line([(90, 1470), (300, 1470)], 6); p.line([(760, 1470), (990, 1470)], 6); P.ground = FLOOR + .003
STEPS = S.steps([(0, leave), (4, wear), (5, ankle_line), (7, next_time), (8, top), (9, sole), (11, days), (13, dawn)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): label(p); return __import__('kit').COVER(p)
