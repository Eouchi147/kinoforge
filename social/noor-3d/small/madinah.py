# ---- 3 The roof that leaked (40-59): the Prophet's first mosque, of mud brick, palm trunks and palm leaves, on the night of the 21st of Ramadan. Nobody is drawn, not even as a bead
LK = (-.02, .28)  # where it leaks
@stage
def madinah_i(b, K):
    s = Model(b, K); m = s.mini(); R = Mini(5); T_ = Mini(6); W = Mini(7); mm, put = mud(s, 'floor', '#a9804f', '#4a3220', fine=30.); put.h['N'].default_value = .09; put.h['S'].default_value = .018
    s.table(lambda x, y: .004 * nz(x * 9, y * 9), '#a47c4c', R=1.3, tex='brown_mud_dry', size=.5, n=(60, 220)); x, y = np.meshgrid(np.linspace(-.8, .8, 160), np.linspace(-.15, .80, 100)); K.grid('floor', x, y, .006 + .006 * nz(x * 7, y * 7, 2) - .05 * ss(.74, .80, np.abs(x)) - .05 * ss(-.08, -.15, y), mm)
    T_.box((0, .805), (1.70, .056, .56), 0, 0, '#8a6238'); [T_.box((sg * .845, .22 if sg else 0), (.056, 1.12, .386), 0, 0, '#8a6238') for sg in (-1, 1)]
    for j in range(13):
        for i in range(17):
            h = .044; bx = -.82 + .1 * i + .05 * (j % 2); T_.box((bx, .80), (.096, .07, h * .92), T_.g.normal(0, .02), j * h, T_.tint('#a97f50', .07))
            for sg in (-1, 1): i < 8 + (j < 9) * 3 and T_.box((sg * .84, .76 - .1 * i - .05 * (j % 2)), (.07, .096, h * .92), T_.g.normal(0, .02), j * h, T_.tint('#a97f50', .07))
    for y in (0., .34, .66):
        for x in np.linspace(-.66, .66, 5): trunk(T_, (x, y), .56, .032)
        T_.part(tube([(-.86, y, .580), (0, y, .586), (.86, y, .580)], .024, 9), '#6d5138')
    for x in np.linspace(-.80, .80, 11): T_.part(tube([(x, -.09, .612), (x + .01, .84, .615)], .012, 7), '#7a5c3e')
    g = R.g
    for i in range(190):
        x, y = g.uniform(-.88, .88), g.uniform(-.14, .72); a = g.choice([0, math.pi, math.pi / 2, -math.pi / 2]) + g.normal(0, .35); L = g.uniform(.34, .50); p, q = (x - math.cos(a) * L / 2, y - math.sin(a) * L / 2), (x + math.cos(a) * L / 2, y + math.sin(a) * L / 2)
        if math.hypot(x - LK[0], y - LK[1]) < .13: continue
        frond(R, (*p, .630 + .0002 * i), (*q, .628 + .0002 * i), .085, .012, g.choice(['#8f8a4c', '#a08f5a', '#7f7f42', '#a89a68', '#8a7440']), 18, droop=.12)
    fr = Mini(8); frond(fr, (-.30, .02, 0), (.33, .06, 0), .10, .02, '#7c8a42', 20); e = K.empty('bend', (LK[0], LK[1] - .04, .675)); T_.make(K, 'trunks', m); R.make(K, 'roof', m); fr.make(K, 'leaf', m, par=e)
    s.box('shelf', (.11, .08, .012), 'oak', .003, loc=(.26, .34, .30)); s.lamp((.235, .34, .306), .9, 5., math.pi); [(s.box('shelf', (.11, .08, .012), 'oak', .003, loc=(x + .025 * k, y, z - .006)), s.lamp((x, y, z), .9, 3.4, math.pi if k > 0 else 0)) for x, y, z, k in ((-.235, .34, .306, -1), (-.015, .60, .33, 1))]; cl = s.cloud((-.05, .25, 1.25), (.30, .20, .10)); rn = s.rain(140, .0042); dr = s.drops(16, .0085, K.mat('drop', '#bcd6de', .05, Transmission_Weight=.5, emit=.05), 2, 1.4); sp = s.drops(20, .004, K.mat('spl', '#bcd6de', .05, emit=.04)); b_ = s.rest(cl)
    def base(t): b_(t); put()
    def leak(t, n=5, k=1.):
        """drops slip between the leaves and fall to the floor"""
        P, Q, k_ = [], [], []
        for i in range(n):
            f = (t * .9 + i / n) % 1.
            if t * .9 + i / n < 1. and i: continue
            P.append((LK[0], LK[1], .625 - .625 * min(1, (f * 1.5) ** 2) if f * 1.5 < 1 else -2))
            if f > .667: u = (f - .667) * 3; Q += [(LK[0] + math.cos(a) * u * .05, LK[1] + math.sin(a) * u * .05, .012 + .05 * u * (1 - u)) for a in (.5, 1.8, 3.1, 4.4)]
        dr(P, k); Q and sp(Q)
    return dict(S=s, base=base, put=put, cl=cl, rn=rn, e=e, leak=leak)
UH = lambda x, y: ss(.62, .95, y + .25 * np.sin(2.2 * x)) * (.10 + .16 * nz(x * 6, y * 6, 3))
MW, MD, MH = .150, .170, .040
@stage
def madinah(b, K):
    s = Model(b, K); s.table(lambda x, y: .006 * nz(x * 8, y * 8) + UH(x, y), lambda x, y, z: (lambda n, h, g: (rgb('#b48c58') * (1 - n * .4) + rgb('#93703f') * n * .4) * (1 - h) * (1 - g) + rgb('#6f7a40') * g * (1 - h) + rgb('#6b4434') * h)(nz(x * 6, y * 6, 4)[..., None], ss(.03, .08, z)[..., None], (.55 * ss(.52, .72, nz(x * 3.2, y * 3.2, 9)) * ss(.24, .32, np.hypot(x, y)))[..., None]), tex='sand_01', size=.26, bump=.7)
    M, W, R = Mini(4), Mini(5), Mini(6); m = s.mini(); c = '#ab8152'; Z = .004
    for p, q, a in (((0, MD), (2 * MW, .010), 0), ((-MW, 0), (2 * MD + .01, .010), math.pi / 2), ((MW, 0), (2 * MD + .01, .010), math.pi / 2), ((-MW * .58, -MD), (MW * .84, .010), 0), ((MW * .58, -MD), (MW * .84, .010), 0)): [M.box(rot2(A((0, 0)), 0) + A(p), (q[0], q[1] * (1 - .004 * j), MH / 6), a, Z + j * MH / 6, M.tint(c, .05)) for j in range(6)]
    for x in np.linspace(-MW * .82, MW * .82, 6):
        for y in (.045, .095, .145): trunk(M, (x, y), MH * .98, .0036, Z, n=7)
    g = R.g
    for i in range(300): x, y = g.uniform(-MW, MW), g.uniform(.035, MD); a = g.choice([0, math.pi, 1.57, -1.57]) + g.normal(0, .3); L = g.uniform(.05, .085); frond(R, (x - math.cos(a) * L / 2, y - math.sin(a) * L / 2, Z + MH + .0012 + i * 6e-6), (x + math.cos(a) * L / 2, y + math.sin(a) * L / 2, Z + MH + .001 + i * 6e-6), .014, .002, g.choice(['#8f8a4c', '#a08f5a', '#7f7f42', '#a89a68']), 7, droop=.12)
    for i in range(6): M.box((MW + .026, .135 - i * .042), (.036, .034, .026), 0, Z - .002, M.tint(c, .07), lip=.0014)  # the small rooms along the wall
    M.lathe((-.30, -.20), [(.016, 0), (.016, .012), (.012, .012), (.012, .002), (0, .002)], 20, Z, '#8d7a62'); [M.box((-.30 + sx * .017, -.20), (.003, .003, .034), 0, Z, '#5b4330') for sx in (-1, 1)]; M.box((-.30, -.20), (.040, .003, .003), 0, Z + .034, '#5b4330')
    G = lambda x, y: (nz(x * 3.2, y * 3.2, 9) > .53) & (np.maximum(np.abs(x) / 1.1, np.abs(y)) > .23) & (UH(x, y) < .02) & ~((np.abs(x) < .16) & (y < -.1)); town(M, W, lambda x, y: ~G(x, y) & (np.maximum(np.abs(x), np.abs(y)) > .26) & (np.hypot(x, y) < .80) & (UH(x, y) < .015) & ~((np.abs(x) < .15) & (y < -.1)), z=lambda x, y: .006 * nz(x * 8, y * 8), cell=.050, h=(.016, .028), cols=(c, '#b98f5e', '#9a7245', '#c49c6a'), skip=.34, lanes=(4, 4), turn=lambda x, y: .5 * math.sin(3 * x + 2 * y)); M.make(K, 'mosque', m); W.make(K, 'win', m); R.make(K, 'roof', m); s.grow('palm', s.scatter(150, G, gap=.040, R=.93), .115, .25); s.grow('bush', s.scatter(90, G, seed=8), .022)
    g = np.random.default_rng(3); [s.merge('st', [egg((x, y, .004), tuple(g.uniform(.006, .016, 3)))], s.m('stone', '#4a3f3a')) for x, y in s.scatter(46, lambda x, y: (np.hypot(x, y) > .84) & (y < .4))]
    lam = []; gl = K.mat('gl30', '#ffc56a', 1, emit=9); br = s.m('brass', '#a8813c')
    for i in range(30): u = i / 29 * 2 - 1; e = K.empty('lm', (u * .47, .10 - .05 * u * u, 1.6), None); L = 1.6 - .235 - .05 * u * u; s.bar('w', (0, 0, 0), (0, 0, -L), .0006, br, 5, e); s.merge('g', [egg((0, 0, -L - .010), (.0070, .0070, .0095))], gl, par=e); s.merge('c', [tube([(0, 0, -L + .004), (0, 0, -L - .002)], (.0025, .0062), 10)], br, par=e); lam.append((e, L))
    s.L['row'] = K.area((0, .09, .23), (0, .09, 0), .9, .5, '#ffc070', .03); s.L['in'] = K.point((.03, .11, .030), .10, '#ffb050', .006); cl = s.cloud((0, .1, .36), (.075, .050, .028)); rn = s.rain(80, .0008); base = s.rest(cl, *[e for e, _ in lam]); return dict(S=s, base=base, lam=lam, cl=cl, rn=rn)
@stage
def madinah_n(b, K):
    s = Model(b, K); s.table(lambda x, y: 0 * x, '#7d6f60', tex='sandy_gravel', size=.3); M, W, F_ = Mini(4), Mini(5), Mini(6); m = s.mini(); w, d, h = .050, .056, .020; g = M.g; c = '#a57746'
    [M.box(p, (*q, h), a, .003, c) for p, q, a in (((0, d), (2 * w, .006), 0), ((-w, 0), (2 * d, .006), 1.5708), ((w, 0), (2 * d, .006), 1.5708), ((-w * .6, -d), (w * .8, .006), 0), ((w * .6, -d), (w * .8, .006), 0))]; M.box((0, d * .56), (2 * w, d * .86, .003), 0, .003 + h, '#857c48')
    for y in np.linspace(d * .16, d * .95, 9): M.box((0, y), (2 * w * 1.04, .0036, .0015), g.normal(0, .03), .026, M.tint('#9a9058', .12))
    [M.box((x, d * .14), (.004, .004, h), 0, .003, '#6b4f36') for x in np.linspace(-w * .8, w * .8, 6)]
    q = .029; di = lambda x, y: max(abs(x), abs(y)) - .06
    for i in range(-24, 25):
        for j in range(-24, 25):
            x, y = i * q, j * q
            if di(x, y) < .012 or math.hypot(x, y) > .90 or max(abs(x), abs(y)) > .70: continue
            F_.box((x, y), (q * .965, q * .965, .004), 0, .0, F_.tint('#ece6da' if (i // 3 + j // 3) % 2 else '#ddd3c2', .02), birth=di(x, y) * 5 + g.uniform(0, .15))
    U = Mini(7)  # the great umbrellas
    for i in range(-7, 8):
        for j in range(-7, 8):
            x, y = i * .072, j * .072
            if di(x, y) < .035 or max(abs(x), abs(y)) > .345: continue
            bt = di(x, y) * 5 + .5; U.lathe((x, y), [(.0022, 0), (.0018, .030), (.0030, .034), (.012, .040), (.034, .0435), (.0345, .0445), (.012, .043), (0, .0425)], 8, .004, '#efe8d8', bt, rot=math.pi / 8, soft=False); W.ball((x, y, .036), .0020, '#ffe2ac', bt, .05 + .5 * g.random())
    for a, L in ((0, 0.92), (math.pi / 2, .92), (math.pi, .92), (-math.pi / 2, .92)):  # the halls around the court
        for r in (.415, .470, .525):
            for x in np.arange(-r, r + .01, .046): p = rot2(A((x, -r)), a); bt = r * 5 + .4; M.box(p, (.044, .050, .036), a, .004, M.tint('#d9cdb8', .03), bt, lip=.002); M.lathe(p, [(.012, 0)] + [(z_, .004 + y_) for z_, y_ in cap(.012, .8, 6)], 10, .040, '#cfc3ae', bt + .15, z0=.004); W.box(rot2(A((x, -r - .0255)), a), (.014, .001, .020), a, .008, '#4a3320', bt, lit=.05 + .6 * g.random(), z0=.004)
    def tower(p, bt): M.box(p, (.030, .030, .075), 0, .004, '#ddd2be', bt); M.lathe(p, [(.013, 0), (.012, .085), (.017, .090), (.017, .097), (.010, .098), (.0095, .160), (.014, .164), (.014, .170), (.0075, .171), (.0075, .205), (.010, .208), (.004, .214), (.0, .238)], 14, .079, '#e6dccb', bt, z0=.004); [W.lathe(p, [(r, 0), (r, .0022)], 14, z, '#ffdf9e', bt, .03, z0=.004) for r, z in ((.0174, .170), (.0144, .244))]
    [tower((sx * .525, sy * .525), 3.2) for sx in (-1, 1) for sy in (-1, 1)]; [tower((x, sg * .525), 3.0) for x in (-.19, .19) for sg in (-1, 1)]; [tower((sg * .525, 0), 3.0) for sg in (-1, 1)]
    town(M, W, lambda x, y: np.maximum(np.abs(x), np.abs(y)) > .73, cell=.050, h=(.03, .09), cols=('#b9ab98', '#a89a88', '#c9bba6'), R=.93, lanes=(4, 4), birth=lambda x, y: 4.2 + 1.5 * (math.hypot(x, y) - .7), skip=.1); s.L['in'] = K.point((0, 0, .06), .10, '#ffb050', .01)
    P = [z.make(K, n, m) for z, n in ((M, 'halls'), (W, 'lamps'), (F_, 'floor'), (U, 'umb'))]; return dict(S=s, base=s.rest(), P=P)
def _r0(T, t, u, L): S = T['S']; S.sky(.22, .9, low=.1, side=.5); show_(T['cl'], True); T['cl'].location.x = -.10 + .02 * t; T['rn'](t, LK[0], LK[1], .26, 1.17, .66, 1.5); T['e'].rotation_euler = (0, .16 * math.sin(t * 5.2) * math.exp(-((t * .9) % 1.) * 3), .1); T['leak'](t + 2.); T['put'](R=.08 + .03 * t, P=(*LK, 0))
V(40, 'madinah_i', ((-.95, -1.15, 1.30), (-.02, .24, .66)), ((-.70, -1.20, 1.02), (-.02, .20, .55)), (46, 48), 2., ex=.55, f=_r0, step=2, secs=4)  # @0 night, a small cloud over a roof of palm leaves; the drops slip through, a lamp shines underneath
V(41, 'madinah', ((-.55, -1.55, .95), (0, 0, .02)), ((-.36, -.92, .30), (0, .02, .02)), (46, 48), 2., f=lambda T, t, u, L: T['S'].sky(1., low=.12), step=8, secs=3)  # @1 day: the small mosque between palms and low houses, a well, the red mountain behind
V(42, 'madinah_i', ((-.52, -1.30, .26), (.02, .20, .30)), ((.22, -1.02, .30), (.05, .25, .38)), (38, 36), 3., ex=.3, f=lambda T, t, u, L: T['S'].sky(1.05, low=.18, side=-.9), step=6, secs=5)  # @2 close: walls of mud brick, trunks of palms as pillars, leaves for a roof
def _l30(T, t, u, L):
    S = T['S']; S.sky(.16, .8, low=.7); S.L['row'].data.energy = 1.1
    for i, (e, l) in enumerate(T['lam']): show_(e, True); w = math.exp(-((t * .42 - i / 30 * 1.0 - .25) / .16) ** 2); e.rotation_euler = (.10 * w * math.sin(t * 4 - i * .4), .05 * w * math.sin(t * 3.1 - i * .5), 0)
V(43, 'madinah', ((-.62, -.74, .30), (-.05, .08, .20)), ((.30, -.98, .27), (.02, .08, .19)), (46, 46), 2.2, ex=.75, f=_l30, step=4, secs=9)  # @4 thirty small lamps hang in a row over the mosque, one for each night; a wind goes along them, they all look the same
V(44, 'madinah_i', ((.20, -.78, .30), (.13, .32, .12)), ((.13, -.62, .26), (.11, .30, .09)), (42, 42), 2., ex=.9, f=lambda T, t, u, L: T['S'].sky(.10, .6), step=8, secs=4)  # @7 under the roof by night: the bare floor of earth between the trunks, one lamp
def _cl(T, t, u, L): S = T['S']; S.sky(mix(.45, .30, u), .55, low=.35); show_(T['cl'], True); k = ease(L * .28, L * .60, t); T['cl'].location = (mix(-.80, -.02, k), .10, .30); T['cl'].scale = (1.5,) * 3; r = ease(L * .60, L * .72, t); r > 0 and T['rn'](t, -.02, .10, .085, .27, .047, 1.4, r)
V(45, 'madinah', ((-.30, -1.02, .27), (-.08, .05, .16)), ((-.18, -.72, .20), (-.02, .08, .10)), (44, 46), 2.2, ex=.5, f=_cl, step=3, secs=7)  # @8 an empty sky; one small cloud slides in on its wire, stops over the roof, and rains
V(46, 'madinah_i', ((-.30, -.74, .32), (.0, .28, .10)), ((-.22, -.52, .27), (LK[0] + .02, .28, .04)), (42, 44), 2., ex=.35, f=lambda T, t, u, L: (T['S'].sky(.85, .1, low=.55, side=-1.15), T['put'](R=.21, P=(*LK, 0)), T['leak'](t * .5, 1)), step=4, secs=4)  # @10 dawn: between the trunks a patch of wet earth shines; nobody is there
def _nw(T, t, u, L): T['S'].sky(mix(.95, .10, ease(L * .2, L * .9, t)), ease(L * .2, L * .9, t), low=mix(.1, .8, u), lamps=ease(L * .35, L, t)); [p.rise(t * 6.2 / max(2.5, L * .85), .8) for p in T['P']]
V(47, 'madinah_n', ((-.12, -.42, .26), (0, 0, .015)), ((-.55, -1.75, 1.25), (0, 0, .03)), (46, 46), 2., ex=.35, f=_nw, step=3, secs=4)  # @11 white marble spreads around the little mosque, halls and towers rise, the lamps go on; the first mosque is a small brown square in the middle
V(48, 'madinah_i', ((-.28, -.66, .24), (.03, .27, .22)), ((-.20, -.48, .21), (LK[0] + .04, .28, .18)), (44, 46), 1.9, ex=.9, f=lambda T, t, u, L: (T['S'].sky(.10, .6), T['put'](R=.10 + .02 * t, P=(*LK, 0)), T['leak'](t + 2)), step=2, secs=5)  # @12 night again: drop after drop comes through the roof and falls into the light of the lamp
