# ---- 1 The mosque that is never finished (0-19): the great mosque of Djenne, Mali: mud brick, three towers, rows of sticks that are also the ladder; new plaster by hand every year, the whole town
TH = math.radians(-52); _c, _s = math.cos(TH), math.sin(TH)
def F(x, y, z=0.): return (x * _c - y * _s, x * _s + y * _c, z)  # seen from the front wall: x to the right, y into the mosque
def FF(P): P = A(P, float); return np.stack([P[..., 0] * _c - P[..., 1] * _s, P[..., 0] * _s + P[..., 1] * _c, P[..., 2]], -1)
WX, WY, BZ, WH = .185, .175, .016, .078  # half width, half depth, platform, height of the wall
TW = [(-.098, .046, .128), (.0011, .054, .1585), (.098, .046, .128)]
def mosque(s):
    m, put = mud(s, 'mud'); P = [brick((.47, .45, BZ * 2), (0, 0, 0)), brick((2 * WX, 2 * WY, WH), (0, 0, BZ + WH / 2 - .004))]; st = Mini(5); f = lambda a: FF(a)
    P += [q for x in np.linspace(-WX, WX, 12) for q in cone((x, -WY - .004), .0125, WH + .012, BZ - .004)] + [q for y in np.linspace(-WY, WY, 10)[1:] for sx in (-1, 1) for q in cone((sx * (WX + .003), y), .0125, WH + .004, BZ - .004)] + [q for x in np.linspace(-WX, WX, 11)[1:-1] for q in cone((x, WY + .003), .0125, WH + .004, BZ - .004)]
    for x, w, h in TW: P += [brick((w, .050, h * .62), (x, -WY - .008, BZ + h * .31)), brick((w * .84, .042, h * .30), (x, -WY - .006, BZ + h * .72))] + cone((x, -WY - .005), w * .50, h * .16, BZ + h * .84) + [q for sx in (-1, 1) for q in cone((x + sx * w * .46, -WY - .030), .0095, h * .64, BZ - .003)]
    P += [brick((.075, .030, .006), (x, -WY - .055 - .012 * k, BZ - .004 - .005 * k)) for x in (-.13, .13) for k in range(3)]
    o = s.soft('mosque', [(FF(v), t) for v, t in P], m, vox=.0024, it=5); W = Mini(9); eg = Mini(2)
    for x, w, h in TW:
        eg.ball(F(x, -WY - .005, BZ + h * 1.0 + w * .50 * 1.35 + .003), (.0046, .0046, .0060), '#f6efe0', sub=2)
        for z in np.linspace(.24, .92, 6): k = 3 if z < .6 else 2; sticks(st, [F(x + (i - (k - 1) / 2) * w * .28, -WY - (.032 if z < .6 else .026), BZ + h * z) for i in range(k)], F(0, -1))
    for z in (.024, .044, .063): sticks(st, [F(x, -WY - .001, BZ + z) for a, b in ((-.172, -.128), (-.068, -.034), (.034, .068), (.128, .172)) for x in np.linspace(a, b, 3)], F(0, -1)); [sticks(st, [F(sx * (WX - .001), y, BZ + z) for y in np.linspace(-WY + .02, WY - .02, 9)], F(sx, 0)) for sx in (-1, 1)]
    for x in (-.049, .049): W.box(F(x, -WY - .0055), (.0135, .006, .031), TH, BZ - .001, '#4a2f1c'); [W.box(F(x + sx * .0033, -WY - .0088), (.0058, .0012, .0275), TH, BZ, '#6e4a2c') for sx in (-1, 1)]; W.box(F(x, -WY - .009), (.0180, .0022, .003), TH, BZ + .029, '#8a5f38')
    for x in np.linspace(-.13, .13, 9):
        for y in np.linspace(-.13, .13, 7): W.lathe(F(x, y), [(.0035, 0), (.0032, .004), (0, .0052)], 8, BZ + WH - .0042, '#a87646')
    return o, st, W, eg, put
def isle(x, y): a = np.arctan2(y, x); return np.hypot(x, y) - (.70 + .05 * np.sin(2 * a + 1) + .035 * np.sin(5 * a) + .02 * np.sin(9 * a + 2))  # the island: below nought
def bank(x, y): a = np.arctan2(y, x); return np.hypot(x, y) - (.86 + .05 * np.sin(2 * a + 1.4) + .02 * np.sin(6 * a + 1))
def ground_(x, y): a, b = isle(x, y), bank(x, y); return .016 * (1 - ss(-.03, .018, a)) + .012 * ss(-.012, .04, b) - .010 + .0025 * nz(x * 9, y * 9)
SQ = lambda x, y: (lambda X, Y: ((np.abs(X) < .27) & (Y > -.44) & (Y < .255)) | ((np.abs(X) < .115) & (Y < -.2)))(x * _c + y * _s, -x * _s + y * _c)
@stage
def djenne(b, K):
    s = Model(b, K)
    def col(x, y, z): n = nz(x * 5, y * 5, 3)[..., None]; c = rgb('#b3854e') * (1 - n * .5) + rgb('#8f6536') * n * .5; g = (ss(.0, .05, bank(x, y)) * ss(.30, .55, nz(x * 7, y * 7, 8)))[..., None]; w = (ss(-.045, .0, isle(x, y)) * (1 - ss(.0, .1, bank(x, y))))[..., None]; c = c * (1 - g) + rgb('#66733a') * g; return c * (1 - w * .45)
    s.table(ground_, col, tex='sandy_gravel', size=.30, bump=.7); sea, flow = s.sea(-.0015, c='#3f5147', c2='#62705a'); o, st, W, eg, put = mosque(s); M = Mini(3); GZ = .0055
    town(M, W, lambda x, y: (isle(x, y) < -.055) & ~SQ(x, y), z=ground_, cell=.036, h=(.016, .036), cols=('#a87842', '#b98850', '#96693a', '#c4955c'), turn=lambda x, y: TH + .35 * math.sin(2.5 * x + 1), lanes=(4, 5), seed=11, skip=.10)
    m = s.mini(); m_ = [q.make(K, n, m) for q, n in ((M, 'town'), (W, 'win'), (st, 'sticks'), (eg, 'eggs'))]; s.grow('palm', s.scatter(26, lambda x, y: (isle(x, y) < -.05) & ~SQ(x, y), gap=.08), .075); s.grow('tree', s.scatter(34, lambda x, y: (bank(x, y) > .03), gap=.05, seed=9), .055); s.grow('bush', s.scatter(60, lambda x, y: (bank(x, y) > .01), seed=3), .022)
    # mud bricks lying in rows to dry, on the bank in front
    BR = Mini(7); bc = F(.0, -.60); BP = []
    for i in range(16):
        for j in range(9): x, y = rot2(A(((i - 7.5) * .0125, (j - 4) * .0085)), TH) + A(bc[:2]); BR.box((x, y), (.0088, .0050, .0036), TH + BR.g.normal(0, .07), float(ground_(A(x), A(y))) - .0004, BR.tint('#b98852', .09)); BP.append((x, y))
    bm, bput = mud(s, 'brick', bump=(400, .5, .0006), fine=120.); bput.h['N'].default_value = .012; BR.make(K, 'bricks', bm); bput(-9)
    boats = [s.boat(loc=(*p, .0015), rot=r, k=.075, kind='row', lamp=False, hull='#4a3222') for p, r in (((-.79, -.12), 1.5), ((-.77, .02), 1.8), ((-.30, -.74), -.4))]
    cl = s.cloud(F(-.19, -.19, .40), (.14, .10, .055)); rn = s.rain(110, .0009); N = 190; bc_ = ['#f4ead6', '#3f6f9a', '#c9552f', '#e0a83a', '#7a4a86', '#3f8a72']; crowd = [s.beads(N // 6 + 1, .0052, c) for c in bc_]; bask = s.drops(N, .0040, K.mat('bk', '#4a2f1b', .8), 1, .7); jars = s.drops(N, .0040, K.mat('jr', '#b5653a', .6), 1, 1.1); lamps = s.drops(60, .0024, K.mat('lmp', '#ffc05e', 1, emit=14))
    v0, vs = [np.empty(len(q.data.vertices) * 3, np.float32) for q in (o, m_[2].o)]; o.data.vertices.foreach_get('co', v0); m_[2].o.data.vertices.foreach_get('co', vs); v0, vs = v0.reshape(-1, 3).copy(), vs.reshape(-1, 3).copy()
    def walk(P, kind=None, hop=.0022):
        """P: where every bead is (n, 3); kind 'b' a basket of mud on top, 'j' a jar of water"""
        P = A(P, float); n = len(P); [q(P[i::6] + (0, 0, .0052)) for i, q in enumerate(crowd)]; kind is not None and [(bask if k == 'b' else jars)(P[A(kind) == k] + (0, 0, .0122)) for k in 'bj' if (A(kind) == k).any()]
    def melt(k):
        for q, v in ((o, v0), (m_[2].o, vs)):
            z = np.maximum(v[:, 2] - BZ, 0); a = nz(v[:, 0] * 22, v[:, 1] * 22, 5); d = k * (.45 + .75 * a); d = np.clip(d, 0, .93); w = v.copy(); w[:, 2] = np.where(v[:, 2] > BZ, BZ + z * (1 - d * ss(0, .05, z)) , v[:, 2]); g = 1 + .22 * k * np.exp(-z / .03) * ss(.0, .006, z); w[:, :2] *= g[:, None]; w[:, 2] = np.minimum(w[:, 2], BZ + .24 * (1 - .82 * k) + .02 * a); q.data.vertices.foreach_set('co', w.reshape(-1).astype(np.float32)); q.data.update()
    melt(0); b_ = s.rest(cl)
    def base(t):
        b_(t); put(); bput(-9.); m_[3].o.hide_render = False
        if s.mel: melt(0); s.mel = 0
    s.mel = 0; return dict(S=s, base=base, put=put, bput=bput, cl=cl, rn=rn, walk=walk, melt=melt, lamps=lamps, eg=m_[3].o, W=m_[1], town=m_[0])
# ---- the wall close by, ten times as large
@stage
def djenne_w(b, K):
    s = Model(b, K); s.table(lambda x, y: 0 * x, '#9c7040', R=1.25, tex='brown_mud_dry', size=.5, n=(60, 200)); m, put = mud(s, 'mudw', bump=(34, .8, .006), fine=6.); put.h['N'].default_value = .20; put.h['S'].default_value = .05; q = np.random.default_rng(2)
    P = [brick((1.5, .5, .80), (.42, .30, .38)), brick((.42, .42, 1.12), (-.02, .10, .54))] + [w for x in (-.215, .175) for w in cone((x, -.115), .085, .93, 0)] + [w for x in (.47, 1.12) for w in cone((x, .05), .10, .92, 0)] + cone((-.02, .10), .26, 1.18, 0) + [w for w in cone((-.21, .30), .085, .93, 0)]
    P += [egg((q.uniform(-.25, 1.1), -.115 + q.uniform(-.03, .03) + .17 * (i % 2), 0), (.10, .06, .02)) for i in range(16)]; o = s.soft('wall', P, m, vox=.011, it=5); st = Mini(5); SP = []
    for z in (.26, .48, .70, .90): p = [(x, -.105, z) for x in (-.10, .06)]; SP += p; sticks(st, p, (0, -1, 0), .125, .0115, q=q)
    for z in (.30, .52, .70): sticks(st, [(x, .05, z) for x in (.30, .38, .56, .70, 1.0)], (0, -1, 0), .11, .0115, q=q)
    sticks(st, [(-.235, .0, z) for z in (.26, .48, .70, .90)], (-1, 0, 0), .115, .0115, q=q); st.make(K, 'st', s.mini('wood', .8, (60, .5, .004), .25))
    # the door, a lamp, the prints of hands beside it
    D_ = Mini(4); D_.box((.635, .040), (.15, .05, .40), 0, 0, '#3a2414'); [D_.box((.635 + sx * .036, .012), (.066, .012, .375), 0, 0, '#7a5230') for sx in (-1, 1)]; [D_.ball((.635 + sx * (.018 + .036 * j), .004, .05 + .062 * i), (.0055, .004, .0055), '#c9a24a', sub=2) for sx in (-1, 1) for i in range(6) for j in range(2)]; D_.make(K, 'door', s.mini('wood', .8))
    s.box('shelf', (.17, .13, .014), 'oak', .003, loc=(.625, .005, .475)); s.lamp((.60, -.035, .484), .95, 5.)
    hp = s.K.mat('print', '#4a2e1a', .55, bump=(60, .6, .003)); q = np.random.default_rng(8); hands = []
    def hand(k, a, sg):
        V = [((0, 0), (.020, .024))] + [((sg * x, z), (.0052, l)) for x, z, l in ((-.0145, .030, .013), (-.0050, .036, .016), (.0050, .035, .015), (.0140, .029, .012))] + [((-sg * .0235, .006), (.0100, .0052))]; c, s_ = math.cos(a), math.sin(a); return [egg(((x * c - z * s_) * k, 0, (x * s_ + z * c) * k), (r[0] * k, .0035, r[1] * k), (0, -a, 0)) for (x, z), r in V]
    taken = []
    for _ in range(1500):
        x, z = q.uniform(.75, 1.02), q.uniform(.06, .44); k = q.choice([1., .95, .62, .52, .45]) * 1.3
        if any(math.hypot(x - a, z - b_) < .031 * (k + c) for a, b_, c in taken): continue
        taken.append((x, z, k)); hands += [(v + (x, .0, z), f) for v, f in hand(k, q.normal(0, .35), q.choice([-1, 1]))]
    b.context.view_layer.update(); H_ = []
    for v, f in hands: c = v.mean(0); hit, p, n_, _ = o.ray_cast((c[0], -.6, c[2]), (0, 1, 0)); hit and .03 < p[1] < .07 and H_.append((v + (0, p[1] + .0005, 0), f))
    s.merge('hands', H_, hp); runs = []  # the corner that runs down the wall
    mr = s.K.mat('run', '#7a4b29', .5, bump=(40, .4, .004))
    for i, (x, y, z, l, w) in enumerate(((-.212, -.146, 1.00, .30, .030), (-.110, -.092, .985, .42, .026), (-.040, -.092, .97, .24, .022), (-.238, -.120, .99, .52, .024), (.050, -.092, 1.0, .33, .024), (-.075, -.092, .98, .60, .017))):
        e = K.empty('run', (x, y, z)); u = np.linspace(0, 1, 14); s.merge('r', [tube([(.006 * math.sin(6 * v + i), 0, -v) for v in u], A([(w * (.95 + .25 * v ** 3)) for v in u]) * np.where(u > .99, .3, 1), 12), egg((.006 * math.sin(6 + i), 0, -1.), (w * 1.35, w * 1.0, .05))], mr, par=e); runs.append((e, l, i))
    bird, flap = s.bird(loc=(-.10, -.215, .30), k=.105, wire=False); bird.rotation_euler = (0, 0, -2.2); bc_ = ['#f4ead6', '#3f6f9a', '#c9552f', '#e0a83a', '#7a4a86', '#3f8a72']; crowd = [s.beads(5, .023, c) for c in bc_]; bask = s.drops(24, .017, K.mat('bk', '#4a2f1b', .8), 1, .7); rn = s.rain(130, .0040); cl = s.cloud((-.20, -.05, 1.62), (.30, .22, .11)); spl_ = s.drops(24, .005, mr)
    def climb(P): P = A(P, float); [q(P[i::6]) for i, q in enumerate(crowd)]; bask(P + (0, 0, .031))
    [setattr(e, 'scale', (.001,) * 3) for e, _, _ in runs]; b_ = s.rest(cl, bird)
    def base(t): b_(t); put()
    return dict(S=s, base=base, put=put, climb=climb, rn=rn, cl=cl, bird=bird, flap=flap, runs=runs, SP=SP, spl=spl_)
@stage
def djenne_s(b, K):
    s = Model(b, K); land = lambda x, y: .012 * nz(x * 3, y * 3) + .006 * nz(x * 14, y * 14, 4)
    def col(x, y, z): n = nz(x * 6, y * 6, 2)[..., None]; return rgb('#b9ae94') * (1 - n) + rgb('#8f8a62') * n
    s.table(land, col, tex='sandy_gravel', size=.3); W = Mini(3); c = '#c9c3b4'; st = '#b7b0a0'; W.box((0, .08), (.62, .46, .24), 0, .004, c, lip=.012); W.lathe((0, .08), [(.17, 0), (.17, .05)] + [(r, .05 + z) for r, z in cap(.165, .95)], 40, .24, '#aeb0aa'); W.lathe((0, .08), [(.006, 0), (.006, .05), (.012, .06), (0, .075)], 10, .24 + .205, '#8f8a78')
    W.box((-.38, -.08), (.12, .12, .52), 0, .004, c); W.box((-.38, -.08), (.15, .15, .018), 0, .52, st); W.lathe((-.38, -.08), [(.045, 0), (.045, .10), (.055, .105), (.055, .115)] + [(r, .115 + z) for r, z in cap(.05, 1.2)], 20, .536, c)
    [W.box((x, -.156), (.07, .012, .15), 0, .03, '#4a4640') for x in (-.21, 0, .21)]; [W.lathe((x, -.1535), [(.035, 0), (.035, .008)], 24, .18, '#4a4640') for x in ()]
    rows = [(x, z) for z in np.arange(.02, .24, .024) for x in np.arange(-.30, .31, .055)]
    for i, (x, z) in enumerate(rows): W.box((x + .0275 * (int(z / .024) % 2), -.1508), (.053, .004, .0225), 0, z, W.tint(c, .06))
    for x in (-.21, 0, .21): W.part((lambda v, f: (v, f))(*tube([(x - .036, -.158, .03), (x - .036, -.158, .165)] + [(x + .036 * math.cos(a), -.158, .165 + .036 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)] + [(x + .036, -.158, .165), (x + .036, -.158, .03)], .006, 6)), st)
    W.make(K, 'stone', s.mini('stone', .9, (60, .5, .004), .16)); gr = s.scatter(150, lambda x, y: (np.abs(x) > .33) | (y < -.20) | (y > .33), R=.93); s.grow('bush', gr, .030, .5); s.grow('bush', [(-.30, -.175), (-.10, -.18), (.12, -.178), (.31, -.17), (.33, .05)], .055, .3)
    return dict(S=s, base=s.rest())
def _rain0(T, t, u, L):
    S = T['S']; S.sky(.80); show_(T['cl'], True); T['cl'].location.x = -.20 + .03 * math.sin(t * .5); T['rn'](t, -.18, -.06, .23, 1.55, .0, 2.6); k = ease(.15, L * .9, t); T['put'](R=-.05 + .52 * k, P=(-.21, -.13, .98))
    for e, l, i in T['runs']: a = ease(.25 + .22 * i, .25 + .22 * i + 2.6, t); e.scale = (min(1, a * 5), min(1, a * 5), max(.001, l * a))
    q = np.random.default_rng(3); n = 24; c = A((-.20, -.14, 1.0)); a = q.uniform(0, TAU, n); v = q.uniform(.08, .30, n); f = (t * 1.1 + q.random(n)) % 1.; T['spl'](np.stack([c[0] + np.cos(a) * v * f * .5, c[1] + np.sin(a) * v * f * .5, c[2] + .10 + v * f * .9 - .75 * f * f], 1), .5 + q.random(n) * .7)
V(0, 'djenne_w', ((-.98, -1.45, 1.06), (-.13, -.05, .80)), ((-.88, -1.36, .98), (-.13, -.05, .76)), (46, 50), 1.6, f=_rain0, step=2, secs=4.5)  # @0 rain from a small cloud takes the corner of a mud wall down
def _up(T, t, u, L): T['S'].sky(1.05); T['put']()
V(1, 'djenne', (F(-.06, -.62, .20), F(0, -.16, .075)), (F(-.30, -2.35, 1.42), F(0, -.02, .02)), (50, 50), 1.6, f=_up, step=4, secs=7)  # @1 a town of mud houses on an island, the mosque in its middle
def _brk(T, t, u, L): T['S'].sky(1.15); T['bput'](R=.30 * (1 - ease(0, L, t)) - .05, P=F(.10, -.60, .01))
V(2, 'djenne', (F(-.20, -.90, .115), F(0, -.60, .005)), (F(-.12, -.98, .16), F(0, -.58, .010)), (62, 58), 2.4, f=_brk, step=6, secs=3)  # @3 bricks of mud lie in rows and dry in the sun
def _sti(T, t, u, L):
    S = T['S']; S.sky(1.05); show_(T['bird'], True); T['bird'].rotation_euler = (0, .25 * max(0, math.sin(t * 3.1)) ** 6, -2.2 + .25 * math.sin(t * .9)); T['flap'](.95); a = max(0, t - L * .30); SP = A(T['SP']); P = []
    if a > .3: T['bird'].location = tuple(A((-.10, -.215, .30)) + A((-.35, -.25, .55)) * (a - .3) ** 1.5); T['flap'](.9 * math.sin(t * 34)); T['bird'].rotation_euler = (0, -.4, -2.4)
    for i in range(14):
        h = (a * .85 - i * .36 - .15)
        if h < 0: continue
        lv = min(h, 3.4 + (i % 3) * .2) if i % 2 == 0 else min(h, 2.6 + (i % 3) * .2); k = int(lv); f = lv - k; f = f * f * (3 - 2 * f); z = [-.02, .26, .48, .70, .90]; z0, z1 = z[min(k, 4)], z[min(k + 1, 4)]; x = (-.10, .06)[i % 2] + .012 * math.sin(i); P.append((x, -.205 - .02 * (i % 2) + (-.03 if lv < 1 else 0), z0 + (z1 - z0) * f + .036 + .02 * math.sin(math.pi * f)))
    P and T['climb'](P)
V(3, 'djenne_w', ((-.62, -.98, .34), (-.03, -.10, .46)), ((-.50, -1.32, .50), (-.02, -.08, .60)), (52, 46), 1.8, f=_sti, step=2, secs=7)  # @4 the sticks in the wall; small beads climb them like a ladder
MEN = [way([F(-.27, -.40), F(-.10, -.42), F(.06, -.34), F(-.02, -.28), F(-.049, -.215)]), way([F(-.55, -.12), F(-.36, -.24), F(-.24, -.31), F(-.13, -.26), F(-.10, -.225)]), way([F(.52, -.20), F(.33, -.30), F(.21, -.28), F(.13, -.25), F(.10, -.225)])]
WOM = [way([F(-.10, -.745), F(-.075, -.62), F(-.085, -.48), F(-.12, -.35), F(-.15, -.27)]), way([F(.085, -.745), F(.095, -.62), F(.090, -.48), F(.13, -.35), F(.15, -.27)])]
def run(W_, n, t, v, seed=0, w=.010):
    g = np.random.default_rng(seed); f = (np.arange(n) / n + t * v + g.normal(0, .006, n)) % 1.; i = np.clip(f * (len(W_) - 1), 0, len(W_) - 1.001); k = i.astype(int); r = (i - k)[:, None]; P = W_[k] * (1 - r) + W_[k + 1] * r; P = P.copy(); P[:, :2] += g.normal(0, w * .5, (n, 2)); r2 = -P[:, 0] * _s + P[:, 1] * _c; P[:, 2] = np.where(r2 > -.262, .0165, np.maximum(ground_(P[:, 0], P[:, 1]), .001)) + .0025 * np.abs(np.sin(t * 9 + g.uniform(0, 6, n))); return P
def _all(T, men, wom, H0, H1, sky=(1., 0., 0.)):
    def f(T, t, u, L): T['S'].sky(sky[0], low=mix(sky[1], sky[2], u)); P = [run(W_, men, t, .10, i) for i, W_ in enumerate(MEN)] + [run(W_, wom, t, .055, 9 + i) for i, W_ in enumerate(WOM)]; g = np.random.default_rng(4); st = A([(x, -WY - .040, BZ + z) for x, w, h in TW for z in np.linspace(.2, .9, 6) * h for _ in (0,)]); st[:, 0] += .012 * np.sin(t * .8 + np.arange(len(st)) * 2.1); st = FF(st); T['walk'](np.concatenate(P + [st]), ['b'] * men * 3 + ['j'] * wom * 2 + [' '] * len(st)); T['put'](H=mix(H0, H1, u))
    return f
V(4, 'djenne', (F(-.42, -.95, .30), F(0, -.32, .03)), (F(-.16, -.86, .22), F(.0, -.24, .05)), (50, 52), 1.6, f=_all(None, 26, 16, .0, .035, (1., .55, .25)), step=2, secs=5)  # @6 the whole town runs with baskets of mud
V(5, 'djenne', (F(-.36, -1.02, .13), F(-.06, -.62, .012)), (F(-.34, -.90, .15), F(-.06, -.48, .03)), (54, 52), 2.2, f=_all(None, 26, 22, .03, .05, (1.05, .2, .1)), step=2, secs=3)  # @8 a line of women with jars of water from the river
V(6, 'djenne', (F(-.26, -.56, .10), F(-.04, -.18, .080)), (F(-.40, -1.02, .30), F(0, -.12, .070)), (50, 50), 1.6, f=_all(None, 24, 14, .045, .27, (1., .1, .95)), step=3, secs=6)  # @9 the wall turns dark and new, from the bottom to the top, until evening
V(7, 'djenne_s', ((-.75, -2.1, .62), (-.02, 0, .27)), ((-.45, -2.2, .50), (-.02, 0, .28)), (50, 54), 1.8, f=lambda T, t, u, L: T['S'].sky(.85, side=.5 * u), step=8, secs=4)  # @11 a mosque of stone, alone among weeds
def _melt(T, t, u, L): S = T['S']; S.sky(.62); show_(T['cl'], True); T['cl'].location = F(-.02, -.08, .43); T['cl'].scale = (1.45, 1.45, 1.3); T['rn'](t, 0, 0, .19, .40, .0, 2.4); T['put'](H=.3); k = ease(.1, L * .95, t); T['melt'](k); S.mel = 1.; T['eg'].hide_render = k > .02
V(8, 'djenne', (F(-.42, -1.05, .42), F(0, -.06, .055)), (F(-.34, -1.0, .36), F(0, -.06, .045)), (50, 50), 1.6, f=_melt, step=3, secs=3)  # @12 in the rain the mud mosque sinks into a soft hill
def _hands(T, t, u, L): S = T['S']; S.sky(.10, .8); T['put'](H=3.)
V(9, 'djenne_w', ((.52, -1.08, .42), (.80, .03, .37)), ((.80, -.70, .34), (.89, .03, .31)), (50, 52), 1.8, ex=.95, f=_hands, step=8, secs=3.5)  # @13 night, a lamp beside the door, hundreds of prints of hands in the new mud
