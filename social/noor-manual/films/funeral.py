"""how-funeral: the prayer for someone who died: standing only, four times God is greater. Four rings stand on every page and fill one after another;
the next page is laid over the last like a clean sheet, softly, from above. Second ink: a quiet grey green. What lies under the cover is never shown.
The surprise: the broom of the first page stands at the end at the foot of a mountain."""
from more import *
inks(second='#4E6E6A', paper='#F4F0E6', mat='#8FA39C', matline='#3C524E'); TURN = 1.3; S = Script('how-funeral', 15, hold={0: .5, 2: 1.2, 3: 1.4, 5: 1.0, 6: 1.3, 7: 1.3, 9: .5, 11: 1.2, 12: 1.6, 13: .6, 14: 2.0}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#6A7471'), hexa('#363F3D')
YOU, YOUD = hexa('#EFC566'), hexa('#A9792A'); QUIET = [WHITE, hexa('#DDE0D8'), hexa('#C9D2CC'), hexa('#E6DDCB'), hexa('#D3CFC4')]; FULL = hexa('#A9BDB4'); SANDF, SANDFD = hexa('#E3D3AE'), hexa('#AE9562'); COVERC, COVERD = hexa('#5F8078'), hexa('#2E4540'); GROUND = hexa('#D9DED4')
FILL[LINE2], DOT[LINE2] = hexa('#E6DBB8'), hexa('#B9A878')
def laid(a, b, x, n=0):
    """a clean sheet comes down over the page; its lower edge hangs in soft folds until it lies flat"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    X = np.arange(W, dtype=f32)[None]; Y = np.arange(HT, dtype=f32)[:, None]; k = float(np.sin(np.pi * x)); wv = 26 * np.sin(X * .0125 + 1.1 + x * 2.) + 15 * np.sin(X * .031 + 2 - x * 3.); e = x * (HT + 170) - 90 + wv * (.4 + .6 * k); d = Y - e; m = np.clip(.5 - d, 0, 1)[..., None]; fold_ = np.sin(X * .0125 + 1.1 + x * 2.) * .055 + np.sin(X * .031 + 2 - x * 3.) * .045; g = 1 + fold_ * np.exp(np.minimum(d, 0) / 260.) * (.5 + .5 * k); g = np.where(d > -9, g * .90, g); s = np.where(d > 0, .34 * np.exp(-d / 40.) + .08 * np.exp(-d / 170.), 0); return (a * (1 - s[..., None]) * (1 - m) + b * g[..., None] * m).astype(f32)
MOVE = laid
RX = [516 + (i - 1.5) * 176 for i in range(4)]
def ringed(p, x, y, r, f, w=11):
    """an empty ring that fills from below"""
    if f > 0: q = ring((x, y), r - 2, 0, 360, 90); h = y + r - 2 * r * float(ease(f)); clip(p, q, lambda p: (poly(p, [(x - r, h), (x + r, h), (x + r, y + r + 2), (x - r, y + r + 2)], FULL, 0), f < 1 and p.line([(x - r, h), (x + r, h)], 4, SAGE)))
    p.line(ring((x, y), r), w, SAGE); return p
def four(p, fills, y=800, r=66, now=None): [ringed(p, x, y, r, f) for x, f in zip(RX, fills)]; [p.text(str(i + 1), (x, y + 5), 74, INK if f > .6 else SAGE, 900, anchor='mm', alpha=1 if f > .6 else .75) for i, (x, f) in enumerate(zip(RX, fills))]; return p
def broom(p, x, y, L, lean, s=1.):
    """a broom of palm leaves; x, y = where its brush stands; it leans over by lean degrees"""
    T = lambda q: turned(np.asarray(q, float) * [s, L], lean, (x, y)); rg = np.random.default_rng(6); p.line(T([(0, -.40), (0, -1.)]), 30 * s, INK); p.line(T([(0, -.40), (0, -1.)]), 19 * s, WOOD); b = np.vstack([[(-26, -.44), (26, -.44)], bez((26, -.44), (70, -.24), (104, 0), n=12), bez((104, 0), (0, .035), (-104, 0), n=16), bez((-104, 0), (-70, -.24), (-26, -.44), n=12)]); shaded(p, T(b), hexa('#C9B26A'), hexa('#7E6A2C'), light=(-1, -.2), depth=190 * s, line=max(6 * s, 2.4)); [p.line(T([(u * .22, -.40), (u, -.005 - .02 * abs(np.sin(u)))]), max(3.4 * s, 1.4), hexa('#7E6A2C')) for u in range(-88, 89, 16)]; [p.line(T([(-33 - o * 14, -.40 + o * .05), (33 + o * 14, -.40 + o * .05)]), 9 * s, hexa('#8A4A2B')) for o in (0, 1)]; return p
def swept(p, t, P):
    """a broom against a wall, a floor half swept. The lines stop in the middle, and dust comes down on them"""
    a1, a2 = S.u(1), S.u(2); fr = rrect(48, 700, 984, 1840, 26); yf = 1290; dust = soft(t, 1.5, a2 + 2.5)
    def draw(p):
        poly(p, [(0, 690), (W, 690), (W, yf), (0, yf)], hexa('#E9DFC8'), 0); rg = np.random.default_rng(4); [p.line([(x, y), (x + 70, y + rg.uniform(-3, 3))], 3, hexa('#C9B68E')) for x, y in rg.uniform((70, 730), (900, 1260), (15, 2))]; poly(p, [(0, yf), (W, yf), (W, HT), (0, HT)], SANDF, 0); g = soft(t, a2, a2 + 2.2); g > 0 and (poly(p, [(420, 690), (620, 690), (620 + 60, yf), (480, yf)], hexa('#FFF6DA'), 0, .6 * g), poly(p, [(480, yf), (680, yf), (940, HT), (560, HT)], hexa('#FFF3CC'), 0, .55 * g)); p.line([(0, yf), (W, yf)], 6)
        for i in range(9):  # the strokes of the broom: seven whole, then one that stops
            y = yf + 74 + i * 58; x1 = (650, 690, 640, 700, 660, 690, 650, 470, 250)[i]
            for j in range(5): c = np.stack([np.linspace(70, x1 - j * 9, 40), y + j * 9 + 15 * np.sin(np.linspace(0, np.pi, 40))], 1); p.line(c, 3.6, SANDFD, alpha=1 - .80 * dust)
        [p.disc((x, y), r, SANDFD, alpha=.75) for x, y, r in np.random.default_rng(9).uniform((720, yf + 30, 2), (980, 1830, 5), (60, 3))]; [p.disc((x, y), r, SANDFD, alpha=.7 * cl(dust * 1.3, k, k + .1)) for x, y, r, k in np.random.default_rng(10).uniform((60, yf + 30, 2, 0), (720, 1830, 4.6, 1), (150, 4))]
        [p.disc((x + 14 * np.sin(t * .8 + i), (y + t * v) % 1130 + 700), r, hexa('#B59C68'), alpha=.65 * soft(t, .8, 2.) * (1 - soft(t, a2 + 1.8, a2 + 3.))) for i, (x, y, r, v) in enumerate(np.random.default_rng(11).uniform((60, 0, 2, 26), (980, 1130, 4.4, 60), (46, 4)))]
        round_under(p, 800, 1404, 130, 18, .32, 12); broom(p, 780, 1400, 640, 13)
    clip(p, fr, draw); p.line(np.vstack([fr, fr[:1]]), 7); S.words(p, t, 236, size=112 if t < a1 - .1 else 104, src=None if t < a1 - .1 else 'swept', bottom=660)
def bier(p, v, x, y, L=1.02, a=1.):
    """a plain bier, low, all covered with one cloth"""
    q = p if a >= 1 else None; C = p.C.copy() if a < 1 else None
    with coloured(THING, WOOD, WOODD), coloured(THING2, COVERC, COVERD), coloured(LINE2, hexa('#E6DBB8'), hexa('#B9A878')):
        [p.box(v, (x + sx * (L - .10), y + sy * .22, Z + .11), (.06, .06, .22), THING) for sx in (-1, 1) for sy in (-1, 1)]; [p.box(v, (x, y + sy * .27, Z + .24), (2 * L + .42, .05, .05), THING) for sy in (-1, 1)]; nu, nt = 40, 24; u = np.linspace(-1, 1, nu); th = np.linspace(0, np.pi, nt); e = (1 - np.abs(u) ** 7) ** .5; U, T_ = np.meshgrid(u, th, indexing='ij'); E = e[:, None]; V = np.stack([x + U * L, y + np.sign(np.cos(T_)) * np.abs(np.cos(T_)) ** .55 * .29 * (.86 + .14 * E), Z + .17 + (.10 + .20 * E) * np.sin(T_) ** .8], -1).reshape(-1, 3); i = np.arange(nu - 1)[:, None] * nt + np.arange(nt - 1)[None]; Q = np.stack([i, i + 1, i + nt + 1, i + nt], -1).reshape(-1, 4); F_ = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]).astype(np.int32); N = normals(V, Q); N = N * np.where(N[:, 2:] < 0, -1, 1); p.mesh(v, V, F_, THING2, (np.abs(U).ravel() * 0 + .5 - np.abs(np.abs(U).ravel() - .62) * 12).astype(f32), LINE2, N); p.press(5 if v.k > 260 else 3.8, 3.2, k=v.k)
    if C is not None: p.C = (C * (1 - a) + p.C * a).astype(f32)
    return p
VR = View(180, 57, 200, (0, 0, Z), (516, 1322))
def rows(p, t, P):
    """from above: the bier, the one who leads alone before the rows, the men, and behind them the women in their own row; all look the same way"""
    v = VR; a = (180, 57); at = lambda x, y: v(np.array([[x, y, Z]]))[0][:2]; d = S.u(4) - TURN; X = [(i - 3) * .54 for i in range(7)]; Y = (-.28, .62, 1.52); w = sister('#7D8B92', '#E3E0D2', '#46535A'); sis = [sister(c, s_, '#3E4A4C') for c, s_ in (('#7D8B92', '#E3E0D2'), ('#8C7E8E', '#D9D2C2'))]
    def base(p): poly(p, on(v, [(-2.35, -3.05), (2.35, -3.05), (2.35, 3.05), (-2.35, 3.05)]), GROUND, 6); [poly(p, on(v, [(-2.35, y + .20), (2.35, y + .20), (2.35, y + .16), (-2.35, y + .16)]), SAGE, 0, .8) for y in (*Y, 2.60)]; house(p, (516, 738), 34); bier(p, v, 0, -2.42, .92); L = [(pman(P, 'fold', a, 200, QUIET[(i * 2 + j) % 5]), (x, y)) for j, y in enumerate(Y) for i, x in enumerate(X) if (i, j) != (0, 2)] + [(pman(P, 'fold', a, 200, WHITE), (0, -1.24))] + [(figure(sis[i % 2], f'fold{i % 2}', posture(P, 'fold'), a, 200), ((i - 2.5) * .54, 2.60)) for i in range(6)]; crowd(p, v, sorted(L, key=lambda e: e[1][1]))
    once(p, 'rows', base); k = soft(t, .6, 2.3); g = np.array([(-3.2 + 0 * u, 1.54) for u in (0,)]); x = 0; b = on(v, ring((X[0], Y[2]), .22)); k < 1 and p.line(np.vstack([b, b[:1]]), 6, GOLD, dash=(14, 10)); path = np.array([(2.55, 2.06), (1.95, 2.0), (X[0] + .02, 1.54)]) if False else np.array([(-2.9, 1.98), (-2.2, 1.95), (X[0], 1.52)]); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; q = np.array([np.interp(k * D[-1], D, path[:, i]) for i in (0, 1)]); mv = 0 < k < 1; ph = int(k * 1.7 * 12) % 12 / 12; hd = 0
    if mv: e = path[1] - path[0] if k * D[-1] < D[1] else path[2] - path[1]; hd = round(float(np.degrees(np.arctan2(e[0], -e[1]))) * (1 - soft(k, .82, 1.)) / 8) * 8
    clip(p, [(50, 660), (982, 660), (982, HT), (50, HT)], lambda p: put_down(p, figure(P, f'j{ph:.2f}{hd}' if mv else 'fold', walk(P, ph, .22) if mv else posture(P, 'fold'), (180 - hd, 57), 200, YOU, dot=YOUD), *at(*q)))
    if q[1] < 9 and k > 0: [put_down(p, figure(sis[i % 2], f'fold{i % 2}', posture(P, 'fold'), a, 200), *at((i - 2.5) * .54, 2.60)) for i in range(6)]
    S.words(p, t, 236, n=1, src='rows', bottom=640)
def signs(p, t, t0, y=1820):
    for i, n in enumerate(('bow', 'ground')): pass
VF = (0, 5)
def me(P, u, k=410):
    """hands at the shoulders, then the right over the left: u 0..1"""
    u = round(u * 12) / 12; X = posture(P, 'raise_') if u <= 0 else posture(P, 'fold') if u >= 1 else blend(posture(P, 'raise_'), posture(P, 'fold'), u); return figure(P, f'me{u:.2f}', X, VF, k, YOU, dot=YOUD)
def rug_(p, k=410): v = View(*VF, k, (0, 0, Z), (516, 1780)); round_under(p, 516, 1782, 150, 16, .28, 12); return v
def lift(p, t, P):
    """the first time: both hands at the shoulders, and the first ring fills"""
    a = S.u(5); d = S.u(6) - TURN; rug_(p); f = cl(t, a - .1, a + 1.3); four(p, (f, 0, 0, 0)); u0 = soft(t, a - .7, a - .1); h = figure(P, f'up{round(u0 * 10)}', posture(P, 'up') if u0 <= 0 else posture(P, 'raise_') if u0 >= 1 else blend(posture(P, 'up'), posture(P, 'raise_'), round(u0 * 10) / 10), VF, 410, YOU, dot=YOUD) if u0 < 1 else me(P, soft(t, a + 1.5, a + 2.4)); put_down(p, h, 516, 1780); S.words(p, t, 236, n=2 if t < a - .1 else None, src='four times', bottom=660)
def first(p, t, P):
    """the first ring, large, and in it an open book on its stand"""
    four(p, (1, 0, 0, 0)); k = grow(cl(t, .1, .7)); g = soft(t, .1, .7); c = np.array([RX[0], 800]) * (1 - g) + np.array([516, 1330]) * g; r = 66 + (356 - 66) * g; [p.line([np.array([RX[0], 800]) + np.array([s * 60, 28]), c + np.array([s * r * .94, -r * .34])], 4, SAGE, alpha=.5) for s in (-1, 1)]; poly(p, ring(c, r, 0, 360, 120), FULL, 0); clip(p, ring(c, r, 0, 360, 120), lambda p: (poly(p, [(c[0] - r, c[1] + r * .52), (c[0] + r, c[1] + r * .52), (c[0] + r, c[1] + r), (c[0] - r, c[1] + r)], hexa('#8FA89E'), 0), p.line([(c[0] - r, c[1] + r * .52), (c[0] + r, c[1] + r * .52)], 5))); p.line(ring(c, r, 0, 360, 120), 13, SAGE); s_ = 2.35 * g; g > .3 and (round_under(p, c[0], c[1] + r * .60, 190 * g, 18, .3, 12), openbook(p, c[0], c[1] + r * .60, s_)); S.words(p, t, 236, n=3, src='opening chapter', bottom=660)
def openbook(p, x, y, s):
    """an open book on its folding stand; its lines are only lines"""
    T = lambda q: np.asarray(q, float) * s + [x, y]; w = 2.2 * s
    for sg in (-1, 1): poly(p, T([(sg * 74, 0), (sg * 98, 0), (-sg * 40, -104), (-sg * 62, -94)]), WOOD, w); p.line(T([(sg * 74, -8), (-sg * 40, -92)]), w * .5, WOODD)
    for sg in (-1, 1): q = np.vstack([bez((0, -66), (sg * 40, -108), (sg * 108, -102), n=20), bez((sg * 108, -112), (sg * 40, -118), (0, -76), n=20)]); poly(p, T(q), hexa('#8A4A2B'), w * .8); q = np.vstack([bez((0, -72), (sg * 40, -114), (sg * 104, -108), n=20), bez((sg * 104, -178), (sg * 40, -186), (0, -140), n=20)]); shaded(p, T(q), WHITE, hexa('#C9C2AC'), light=(sg, -.2), depth=120 * s, most=.4, line=w); q = np.vstack([bez((sg * 9, -88), (sg * 42, -124), (sg * 96, -118), n=16), bez((sg * 96, -170), (sg * 42, -176), (sg * 9, -138), n=16)]); p.line(T(np.vstack([q, q[:1]])), w * .45, GOLD); [p.line(T(bez((sg * 16, -130 + i * 10), (sg * 44, -162 + i * 10), (sg * 88, -157 + i * 10), n=14)), w * .55, SAGE, alpha=.8) for i in range(4)]
    return p
def second(p, t, P): rug_(p); four(p, (1, cl(t, .4, 1.9), 0, 0)); put_down(p, me(P, 1.), 516, 1780); S.words(p, t, 236, n=4, src='four times', bottom=660)
VB = View(-58, 13, 345, (0, 0, Z), (516, 1700))
def third(p, t, P):
    """the third ring, and a line from the one who prays to the one who lies there, covered"""
    v = VB; a9, a10, a11 = S.u(9), S.u(10), S.u(11); top = 60 if t > a9 - .1 and t < a10 - .1 or t > a11 - .1 else 0; yr = 890; four(p, (1, 1, cl(t, .4, 1.8), 0), yr); m, b = (0, 1.02), (0, -.86); g = on(v, [(-1.5, 1.75), (1.5, 1.75), (1.5, -1.6), (-1.5, -1.6)]); clip(p, [(0, 1000), (W, 1000), (W, HT), (0, HT)], lambda p: poly(p, g, GROUND, 6)); bier(p, v, b[0], b[1], .92); q = v(np.array([[m[0], m[1], Z]]))[0]; put_down(p, figure(P, 'fold', posture(P, 'fold'), (-58, 13), 345, YOU, dot=YOUD), q[0], q[1]); s = v(np.array([[0, m[1] - .22, Z + 1.24], [0, b[1], Z + .50]]))[:, :2]; c = bez(s[0] + [16, 0], (s[0] + s[1]) / 2 + [30, -120], s[1] + [0, -14], n=60); k = soft(t, 1.0, 2.2); p.line(c, 7, GOLD, k, dash=(20, 11)); k > .98 and [p.disc(c[int(((t * .32 + i / 3) % 1) * 59)], 11, GOLD, alpha=np.sin(np.pi * ((t * .32 + i / 3) % 1))) for i in range(3)]
    S.words(p, t, 236, n=5 if t < a9 - .1 or a10 - .1 < t < a11 - .1 else None, src='forgive him' if t > a9 - .1 else 'sincerely', bottom=660)
def peace(p, t, P):
    """the fourth ring; a moment; then the head turns to the right. Many also turn to the left: the paler arrow"""
    d = S.u(13) - TURN; four(p, (1, 1, 1, cl(t, .3, 1.5))); K_ = 640; u = soft(t, d - 2.1, d - 1.3); a = round(-66 * u / 6) * 6; h = figure(P, f'peace{a}', looking(posture(P, 'fold'), a), (0, 4), K_, YOU, dot=YOUD) if K_ < 480 else None
    if h is None:
        if a not in P.__dict__.setdefault('pc', {}):
            P.pc.clear() if len(P.pc) > 14 else None
            def dr(q): start(P); cloth(P, 1); put(P, looking(posture(P, 'fold'), a)); vv = View(0, 4, K_, (0, 0, Z + 1.05), (540, 1200))
            def dr2(q): dr(q); vv = View(0, 4, K_, (0, 0, Z + 1.05), (540, 1200)); c = coloured(SHIRT, YOU, YOUD); c.__enter__(); person(P, q, vv, outer=5.6, inner=3.6); c.__exit__(); start(P)
            P.pc[a] = sprite(dr2)
        clip(p, rrect(48, 920, 984, 1840, 26), lambda p: (tint(p, (48, 920, 984, 1840), GROUND), put_down(p, P.pc[a], 516, 1500))); q = rrect(48, 920, 984, 1840, 26); p.line(np.vstack([q, q[:1]]), 7)
    r = lambda s: np.stack([516 + s * (150 + 190 * np.sin(np.linspace(0, 1.45, 30))), 1010 + 150 * (1 - np.cos(np.linspace(0, 1.45, 30)))], 1); k1, k2 = soft(t, d - 2.0, d - 1.2), soft(t, d - .9, d - .3); arc(p, r(-1), SAGE, 18, k1, 60); k2 > .04 and arc(p, r(1), hexa('#B9C6BE'), 18, k2, 60); S.words(p, t, 236, n=6, src='four times', bottom=660)
def mount(p, x, y, w, h, col, dot, seed, line=7):
    """a mountain printed in one colour and its dots"""
    rg = np.random.default_rng(seed); n = 15; u = np.linspace(-1, 1, n); r = h * (1 - np.abs(u) ** 1.12) ** 1.08 + np.r_[0, rg.uniform(-.045, .045, n - 2) * h, 0]; r[n // 2] = h; q = np.stack([x + u * w / 2, y - np.maximum(r, 0)], 1); shaded(p, np.vstack([q, [(x + w / 2, y + 30), (x - w / 2, y + 30)]]), col, dot, light=(-.8, -.5), depth=w * .62, most=.62, line=line); [p.line(np.vstack([q[i], q[i] + [rg.uniform(-10, 24), h * f * .30], q[i] + [rg.uniform(-46, 30), h * f * .55]]), 4, dot) for i, f in ((4, .7), (6, 1.), (8, .9), (9, 1.1), (11, .6))]; i = n // 2; poly(p, np.vstack([q[i - 1:i + 2], [q[i + 1] + [-w * .012, h * .05], q[i] + [w * .022, h * .10], q[i] + [-w * .012, h * .15], q[i - 1] + [w * .024, h * .07]]]), WHITE, 4.5); return q
def mountains(p, t, P):
    """one mountain, and a second behind it; the broom stands at the foot"""
    a = S.u(14); d = a; fr = rrect(48, 700, 984, 1840, 26); k1, k2 = soft(t, .1, 1.5), soft(t, d * .46, d * .46 + 1.5)
    def draw(p):
        wash_sky(p, 700, 1700, hexa('#C9D8D6'), hexa('#F4E9D0'), (48, 984)); y = 1640; k2 > .01 and mount(p, 690, y + 20, 1080, 850 * k2, hexa('#D9B873'), hexa('#9A7432'), 5); k1 > .01 and mount(p, 380, y + 20, 900, 610 * k1, hexa('#8FAAA0'), SAGE, 3); poly(p, [(0, y), (W, y), (W, HT), (0, HT)], SANDF, 0); p.line([(0, y), (W, y)], 6); [p.line(np.stack([np.linspace(100, x1, 30), 1712 + i * 32 + 7 * np.sin(np.linspace(0, 3.1, 30))], 1), 3.4, SANDFD) for i, x1 in enumerate((620, 560, 330))]
        g = soft(t, a + .3, a + 1.0); g > 0 and [p.line([(720 + np.cos(w) * 150, 1650 + np.sin(w) * 150), (720 + np.cos(w) * (150 + 46 * g), 1650 + np.sin(w) * (150 + 46 * g))], 8, GOLD, alpha=g) for w in np.radians(np.linspace(180, 360, 9))]; round_under(p, 720, 1732, 46, 8, .34, 6); broom(p, 712, 1730, 200, 9, .34)
    clip(p, fr, draw); p.line(np.vstack([fr, fr[:1]]), 7); S.words(p, t, 236, src='mountain' if t < a - .1 else None, bottom=660)
STEPS = S.steps([(0, swept), (3, rows), (4, lift), (6, first), (7, second), (8, third), (12, peace), (13, mountains)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
