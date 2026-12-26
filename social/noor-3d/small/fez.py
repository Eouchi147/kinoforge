# ---- 9 The city where the donkey goes first (160-179): Fez, the water clock of 1357
PL, PL2, WD = '#ece0c6', '#dccbaa', '#6a4528'
WY = [-.80 + .17 * i for i in range(12)]
def _horse(w, h, n=26):
    """a doorway like a keyhole, half width w, its top at h"""
    r = w * 1.16; z0 = h - r; a0 = math.asin(min(1, (r * r - w * w) ** .5 / r)); return [(-w, 0), (w, 0)] + [(r * math.cos(a), z0 + r * math.sin(a)) for a in np.linspace(-a0, math.pi + a0, n)]
def _front(s, K, par=None, x=-.31):
    """the wall of the clock: twelve small windows that open, thirteen beams, twelve bowls"""
    M = Mini(4); wd = K.mat('cw', '#6a4528', .6, bump=(30, .4, .004)); wd2 = K.mat('cw2', '#8a5c34', .55, bump=(30, .4, .004)); br = K.mat('bowl', '#d8a24a', .24, 1.); W_, B_, S_ = [], [], []; dark = K.mat('dkw', '#120c08', .9); gl = K.mat('wgl', '#ffc06a', 1, emit=3.)
    for i, y in enumerate(WY):
        z = 1.42; s.box('hole', (.012, .078, .118), dark, 0, par=par, loc=(x + .002, y, z)); gw = s.box('glow', (.004, .070, .110), gl, 0, par=par, loc=(x + .010, y, z)); [s.box('fr', q, wd2, .002, par=par, loc=(x + .012, y + dy, z + dz)) for q, dy, dz in (((.030, .010, .142), -.046, 0), ((.030, .010, .142), .046, 0), ((.030, .102, .012), 0, .070), ((.036, .112, .012), 0, -.070))]
        h = K.empty('hinge', (x + .020, y - .040, z), par); s.box('sh', (.008, .080, .124), wd, .002, par=h, loc=(0, .040, 0)); s.merge('kn', [egg((.007, .066, 0), (.006,) * 3)], s.m('brass'), par=h); W_.append((h, gw))
        s.box('chute', (.052, .036, .006), wd2, .001, par=par, loc=(x + .036, y, 1.352), rot=(0, .30, 0)); e = K.empty('bowl', (x + .120, y, 1.196), par); s.turn('bw', [(0, -.052), (.030, -.050), (.058, -.030), (.074, .0), (.079, .012), (.080, .016), (.074, .016), (.069, .002), (.053, -.025), (.028, -.042), (0, -.044)], br, 40, par=e); B_.append(e)
    for j in range(13): y = WY[0] - .085 + .17 * j; s.box('bm', (.235, .036, .046), wd2, .004, par=par, loc=(x + .115, y, 1.186)); s.box('bk', (.050, .036, .060), wd2, .004, par=par, loc=(x + .020, y, 1.140)); s.box('bn', (.020, .042, .020), wd, .004, par=par, loc=(x + .236, y, 1.166))
    ba = [s.merge('ball', [egg((0, 0, 0), (.016,) * 3)], K.mat('ball', '#cfd2d4', .15, 1.), par=par) for _ in WY]
    def ring(i, t):
        """ball i leaves its window at t = 0 and rings in the bowl; True while it is on its way"""
        y = WY[i]; o = ba[i]; show_(o, t > -.2)
        if t < 0: p = (x + .010, 1.368)
        elif t < .30: k = (t / .30) ** 2; p = (x + .010 + .052 * k, 1.368 - .016 * k)
        elif t < .47: k = (t - .30) / .17; p = (x + .062 + .050 * k, 1.352 - .180 * k * k)
        else: q = t - .47; p = (x + .120 + .040 * math.exp(-q * 2.2) * math.cos(q * 11), 1.172 + .055 * abs(math.sin(q * 13)) * math.exp(-q * 6)); y += .034 * math.exp(-q * 2.2) * math.sin(q * 11)
        o.location = (p[0], y, p[1]); B_[i].rotation_euler = (.05 * math.exp(-max(0, t - .47) * 3) * math.sin(max(0, t - .47) * 40) * (t > .47), .03 * math.exp(-max(0, t - .47) * 3) * math.sin(max(0, t - .47) * 34) * (t > .47), 0); door(i, ease(-.45, -.02, t))
    def door(i, k): h, gw = W_[i]; h.rotation_euler = (0, 0, -1.75 * k); show_(gw, k > .02)
    def bowls(k): [(show_(e, (q := float(np.clip(k * 1.4 - i * .036, 0, 1))) > .01), setattr(e, 'scale', (max(.01, 1 - (1 - q) ** 3),) * 3)) for i, e in enumerate(B_)]
    return ring, door, bowls, ba
@stage
def fez_s(b, K):
    s = Model(b, K); s.table(lambda x, y: -.03 + 0 * x, '#8a7350', R=3.0, tex='sandy_gravel', size=.4, n=(20, 100)); M, G_ = Mini(4), Mini(5); g = M.g; st = s.ground('plastered_wall_04', .7, .9, 1.); m = s.mini()
    for i in range(16):
        for j in range(60): x = -.33 + .044 * i + (.022 if j % 2 else 0); y = -2.3 + .078 * j; M.box((x, y), (.041, .074, .018 + .003 * g.random()), 0, -.012, M.tint('#8f8272', .12), lip=.004)
    M.box((-.37, .35), (.12, 3.5, 2.05), 0, -.02, PL); M.box((-.37, -1.75), (.12, .66, 1.45), 0, -.02, '#dcc9a4'); M.box((-.37, 2.7), (.12, 1.2, 1.75), 0, -.02, '#efe6d2'); [M.box((-.306, .35), (.012, 3.5, h), 0, z, c) for z, h, c in ((1.60, .020, '#b98a55'), (1.03, .014, '#b98a55'), (1.96, .05, WD))]
    for y0, y1, h, c in ((-2.3, -1.15, 1.35, '#e6d8ba'), (-1.15, .10, 1.90, '#e2d0aa'), (.10, 1.15, 1.60, '#f0e8d6'), (1.15, 2.2, 2.0, '#dfc79c'), (2.2, 3.3, 1.5, '#eadfc6')): M.box((.37, (y0 + y1) / 2), (.12, y1 - y0 - .004, h), 0, -.02, c); M.box((.37, (y0 + y1) / 2), (.15, y1 - y0, .025), 0, h - .02, WD)
    zc = ['#1f6f6a', '#e6dcc4', '#2c4a7c', '#c08a3a']  # small tiles along the foot of the clock wall
    for i in range(44):
        for j in range(5): y, z = -.90 + .05 * i, .06 + .05 * j; P = A([(-.3085, y, z - .023), (-.3085, y + .023, z), (-.3085, y, z + .023), (-.3085, y - .023, z)]); G_.put(P, [(0, 1, 2), (0, 2, 3)], G_.tint(zc[(i + 2 * j) % 4], .06))
    M.make(K, 'walls', st); G_.make(K, 'tiles', s.mini('zel', .3, (40, .1, .0004), .06, Coat_Weight=.5)); wd = K.mat('door', '#5a3a22', .6, bump=(24, .5, .005)); gd = K.mat('door2', '#2f6a5c', .6, bump=(24, .5, .005)); dk = K.mat('hol', '#1a110a', .9)
    for y, sd, w, h, m_ in ((-.62, 1, .13, .56, gd), (1.62, 1, .14, .60, wd), (2.35, -1, .14, .62, gd), (-1.62, -1, .13, .55, wd), (.62, 1, .20, .60, dk), (-1.75, 1, .16, .55, dk)):  # doors like keyholes, and two shops
        fr = s.cut('fr', [[(a * 1.28, z * 1.09) for a, z in _horse(w, h)], _horse(w, h)[::-1]], .014, K.mat('frm', '#efe4cc', .85), .002); o = s.cut('dr', [_horse(w, h)], .010, m_, 0)
        for q in (fr, o): q.rotation_euler = (math.pi / 2, 0, math.pi / 2 if sd < 0 else -math.pi / 2); q.location = (sd * .309, y, 0)
    for y, c in ((.62, 0), (-1.75, 1)): [s.turn('sk', [(0, 0), (.050, 0), (.058, .045), (0, .045)], K.mat('bas', '#a87a44', .9, bump=(60, .7, .004)), 20, loc=(.245, y - .13 + .13 * i, 0)) for i in range(3)]; [s.turn('sp', [(.054, .043), (.030, .075), (0, .105)], K.mat('sp%d%d' % (i, c), ['#d8a028', '#b5432a', '#7a8a3a'][i], .95), 20, loc=(.245, y - .13 + .13 * i, 0)) for i in range(3)]; Y, X = np.meshgrid(np.linspace(y - .30, y + .30, 8), np.linspace(0, 1, 6)); o = K.grid('awn', .308 - .20 * X, Y, .80 - .13 * X - .02 * np.sin(X * 3), K.mat('awn%d' % c, ['#b5432a', '#e0cfa4'][c], .9, bump=(60, .4, .002))); [s.bar('aw', (.30, y + d, .52), (.11, y + d, .668), .005, 'oak', 6) for d in (-.29, .29)]
    lan = []
    for y, sd, z in ((-1.95, 1, .98), (.98, 1, 1.05), (1.75, -1, 1.0)): e, p = lantern(s, (sd * .19, y, z - .17), .52, power=1.5); s.bar('br', (sd * .31, y, z + .004), (sd * .185, y, z + .004), .005, 'iron2' if 'iron2' in s.M else 'oak', 8); lan.append(p)
    K.b.context.scene.collection; s.merge('slat', [brick((.76, .020, .010), (0, y, 2.03 + .01 * math.sin(y * 9)), (0, 0, .06 * math.sin(y * 7))) for y in np.arange(1.15, 2.9, .062)], K.mat('sl', '#9a7446', .9)); ring, door, bowls, ba = _front(s, K); dn, walk = donkey(s, .40); dusk(s, ['#e8b070', '#e9c28a', '#c9c8a8', '#8fb0b0', '#5a8aa2', '#4a7a92', '#416e88', '#3a6480'], 3.4, -.05, 9.5, 15, 165, .8); P_ = []
    for i, (x, y, r, t_, sc) in enumerate(((.247, -.95, '#3f6a78', '#efe8da', None), (-.247, -.60, '#a8552f', None, '#2f5a4c'), (.247, -.22, '#d9cdb2', '#b5432a', None), (.247, .16, '#7a5a6b', None, '#d9b36a'), (-.247, .22, '#5d7a52', '#efe8da', None), (-.247, .62, '#c08a3a', None, '#8a3a4a'))):
        q = Mini(20 + i); e = K.empty('pg', (x, y, .008)); peg(q, (0, 0), 0, 1.9, r, turban=t_, scarf=sc); q.make(K, 'pg', s.mini('clothp', .9, (120, .4, .0014), .07, Sheen_Weight=.35), par=e); P_.append((e, x, y))
    s.L['sun'] = K.area((1.0, -.9, 3.1), (-.3, .1, 1.1), .35, 0, '#ffeccc'); s.L['end'] = K.area((.0, 3.3, 2.2), (0, 0, .3), 1.0, 0, '#ffd8a8'); s.L['front'] = K.area((.10, -2.9, 1.5), (0, .1, .35), .7, 0, '#fff0dc'); [(setattr(s.L[q], 'visible_camera', False)) for q in ('sun', 'end', 'front')]
    def light(sun=1., end=1., d=.25, front=1.): s.sky(d, .15, low=.1, side=-2.2); s.L['front'].data.energy = 75 * front; s.L['sun'].data.energy = 90 * sun; s.L['end'].data.energy = 60 * end
    return dict(S=s, base=lambda t, q=s.rest(*ba): (q(t), [show_(e, True) for e, _, _ in P_]), ring=ring, door=door, bowls=bowls, dn=dn, walk=walk, pegs=P_, light=light)
GTE = (.10, -.70)
@stage
def fez(b, K):
    s = Model(b, K); hill = lambda x, y: .16 * ss(.72, 1.0, np.hypot(x, y) * (y > -.35)) * (.4 + nz(x * 4, y * 4, 2)); land = lambda x, y: .010 * nz(x * 7, y * 7) - .004 + hill(x, y); g0 = np.random.default_rng(11); PS = [way([(.10, -.70), (.08, -.52), (-.06, -.40), (.02, -.24), (-.12, -.06), (-.02, .10), (.10, .22), (.02, .42), (.12, .66)], 120)]
    for i in range(34):  # the little streets: each leaves an older one, turns, and turns again
        q = PS[int(g0.integers(len(PS)))]; p = q[int(g0.integers(6, len(q) - 6))][:2]; a = g0.integers(4) * math.pi / 2 + g0.normal(0, .3); Q = [p]
        for _ in range(int(g0.integers(4, 9))): a += g0.choice([-1, 1]) * g0.uniform(.5, 1.4); p = p + g0.uniform(.05, .13) * A((math.cos(a), math.sin(a))); Q.append(p)
        PS.append(way(Q, 60))
    sn = raster(lambda x, y: np.min([near(P, x, y) for P in PS], 0)); MQ = (-.26, .16); out = lambda x, y: y < -.67
    s.table(land, lambda x, y, z: (lambda n, gr, rd: ((rgb('#b8945f') * (1 - n * .5) + rgb('#8f7a48') * n * .5) * (1 - gr) + rgb('#66733c') * gr) * (1 - rd) + rgb('#4a4a4c') * rd)(nz(x * 6, y * 6, 4)[..., None], (ss(.70, .80, np.hypot(x, y)) * .8)[..., None], ((1 - ss(.034, .037, np.abs(x - GTE[0] - .03 * np.sin((y + .7) * 5)))) * (y < -.745))[..., None]), tex='sandy_gravel', size=.2); M, W, F_, L_ = Mini(4), Mini(5), Mini(6), Mini(7); m = s.mini(); inm = lambda x, y: (np.abs(x - MQ[0]) < .155) & (np.abs(y - MQ[1]) < .125)
    town(M, W, lambda x, y: (sn(x, y) > .0125) & (y > -.645) & (np.hypot(x, y) < .74) & ~inm(x, y), z=land, cell=.0325, size=(.92, 1.10), h=(.026, .052), cols=('#e2c79a', '#d2ab74', '#ead9b8', '#c2976a', '#d9b988'), lanes=None, skip=.01, up=.4); th = np.linspace(-math.pi / 2 - .98, -math.pi / 2 + 1.10, 26); wp = [(.78 * math.cos(a) * 1.0, max(-.66, .92 * math.sin(a))) for a in np.linspace(-math.pi * .93, -math.pi * .07, 40)]; wall(F_, [p for p in wp if p[0] < GTE[0] - .07] + [(GTE[0] - .07, -.66)], .055, .016, '#c08a52', .012); wall(F_, [(GTE[0] + .07, -.66)] + [p for p in wp if p[0] > GTE[0] + .07], .055, .016, '#c08a52', .012)
    # the blue gate: three keyholes
    gt = s.cut('gate', [[(-.085, 0), (.085, 0), (.085, .125), (-.085, .125)][::1], [(x + 0, z) for x, z in _horse(.024, .078)][::-1], [(x - .054, z) for x, z in _horse(.013, .050)][::-1], [(x + .054, z) for x, z in _horse(.013, .050)][::-1]], .034, K.mat('gblue', '#2f5fa0', .4, Coat_Weight=.4, bump=(260, .4, .0008)), .001); gt.rotation_euler = (math.pi / 2, 0, 0); gt.location = (GTE[0], -.645, 0); [(lambda q, w_: (setattr(q, 'rotation_euler', (math.pi / 2, 0, 0)), setattr(q, 'location', (GTE[0] + w_, -.6795, 0))))(s.cut('gf', [[(a * 1.20, z * 1.05) for a, z in _horse(r, h)], _horse(r, h)[::-1]], .0025, K.mat('gwh', '#e9e2d0', .7), 0), w_) for r, h, w_ in ((.024, .078, 0), (.013, .050, -.054), (.013, .050, .054))]; [F_.box((GTE[0] + x, -.6805), (.0035, .0022, .0035), math.pi / 4, z, '#e9d28a') for x in np.linspace(-.078, .078, 14) for z in (.094, .104)]; [F_.box((GTE[0] + x, -.662), (.012, .040, .006), 0, .125, '#e6dcc4') for x in np.linspace(-.078, .078, 9)]; F_.box((GTE[0], -.662), (.174, .040, .005), 0, .121, '#e6dcc4')
    # the great mosque: green roofs, a white court, a white tower
    F_.box(MQ, (.30, .24, .034), 0, 0, '#efe6d2'); [F_.roof((MQ[0] + x, MQ[1] + y), (w, d), .020, r, .034, F_.tint('#2f7a55', .06), hip=.5) for x, y, w, d, r in ([(-.105 + .035 * i, .070, .092, .034, math.pi / 2) for i in range(7)] + [(-.105 + .035 * i, -.075, .080, .034, math.pi / 2) for i in range(7)] + [(-.122, 0, .055, .044, math.pi / 2), (.122, 0, .055, .044, math.pi / 2)])]; F_.box((MQ[0], MQ[1] - .003), (.150, .055, .004), 0, .0335, '#f6f0e2'); F_.box((MQ[0] - .130, MQ[1] - .02), (.036, .036, .125), 0, 0, '#f2ead8', lip=.002); F_.box((MQ[0] - .130, MQ[1] - .02), (.022, .022, .030), 0, .125, '#f2ead8'); F_.lathe((MQ[0] - .130, MQ[1] - .02), cap(.012, 1.1), 14, .155, '#f2ead8')
    for x, y, h in ((.32, .30, .11), (.36, -.22, .10), (-.42, -.28, .10), (.10, .52, .10)): F_.box((x, y), (.022, .022, h), 0, 0, '#d9b988', lip=.0015); F_.box((x, y), (.0225, .0225, .010), 0, h - .022, '#2f7a55'); F_.box((x, y), (.013, .013, .018), 0, h, '#d9b988')
    C_ = Mini(9); [car(C_, L_, (GTE[0] + dx + .03 * math.sin((y + .7) * 5), y), math.pi / 2 + .12 * math.cos((y + .7) * 5), c, .050) for dx, y, c in ((.015, -.790, '#b5322a'), (.012, -.852, '#e8e4da'), (.016, -.914, '#2f6fae'), (.014, -.974, '#d8a828'), (-.017, -.905, '#3a4046'))]
    [z.make(K, n, m) for z, n in ((M, 'town'), (W, 'win'), (F_, 'big'))]; C_.make(K, 'cars', s.mini('carp', .25, (30, .02, .0002), .02, Coat_Weight=.6)); L_.make(K, 'carl', s.mini('carl', em='#fff0c8')); s.box('line', (.076, .006, .0012), K.mat('ln', '#f4efe2', .7), 0, loc=(GTE[0], -.752, .0090)); s.grow('olive', s.scatter(160, lambda x, y: (np.hypot(x, y) > .80) & (np.abs(x - GTE[0]) > .07), gap=.05), .042); dn, walk = donkey(s, .017); bd = [s.beads(30, .0040, c) for c in ('#efe8da', '#a8552f', '#3f6a78')]; dd = np.r_[0, np.cumsum(np.hypot(*np.diff(PS[0][:, :2], axis=0).T))]
    def on(u): q = float(np.interp(u * dd[-1], dd, np.arange(120))); i = min(int(q), 118); return PS[0][i][:2] + (PS[0][i + 1][:2] - PS[0][i][:2]) * (q - i), PS[0][i + 1][:2] - PS[0][i][:2]
    def go(t, u0=.03, v=.030):
        u = min(.98, u0 + v * t); p, d = on(u); a = math.atan2(d[1], d[0]); dn.location = (p[0], p[1], float(land(A(p[0]), A(p[1]))) + .001); dn.rotation_euler = (0, 0, a); walk(t, 3.2); g = np.random.default_rng(3); P = []
        for i in range(90): w = (g.random() + g.choice([-1, 1]) * .012 * t) % 1; q, e = on(w * .96 + .02); e = e / (np.hypot(*e) + 1e-9); off = (.0022 + .0052 * math.exp(-((w * .96 + .02 - u) / .030) ** 2)) * (1 if i % 2 else -1); q = q + A((-e[1], e[0])) * off; P.append((q[0], q[1], float(land(A(q[0]), A(q[1]))) + .0035 + .001 * abs(math.sin(t * 9 + i))))
        [f(A(P[i::3])) for i, f in enumerate(bd)]; return p
    return dict(S=s, base=s.rest(), go=go)
@stage
def fez_b(b, K):
    s = Model(b, K); s.table(lambda x, y: -.03 + 0 * x, '#8a7350', R=2.2, tex='sandy_gravel', size=.4, n=(20, 100)); M = Mini(4); st = s.ground('worn_plaster_wall', .6, .9, 1.); W = [-.935 + .17 * i for i in range(12)]; Pw = [[(-1.15, 0), (1.15, 0), (1.15, 1.25), (-1.15, 1.25)]] + [[(x - .038, .78), (x - .038, .89), (x + .038, .89), (x + .038, .78)] for x in W]; o = s.cut('wall', Pw, .035, tile(K, 'wl', 'worn_plaster_wall', .7, '#cbb08a', .95, 1.), .001); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, .60, 0); M.box((-1.18, -.10), (.10, 1.5, 1.25), 0, -.02, '#c2a47c'); M.box((1.18, -.10), (.10, 1.5, 1.25), 0, -.02, '#c2a47c'); M.make(K, 'side', st); fl = K.grid('fl', *np.meshgrid(np.linspace(-1.2, 1.2, 2), np.linspace(-1.1, .62, 2)), np.zeros((2, 2)), tile(K, 'flr', 'sandy_gravel', .7, '#c2a47c', 1., 1.)); wd = K.mat('pgw', '#6a4528', .6)
    s.merge('pins', [tube([(x, .51, z), (x + .004, .40, z + .010)], .010, 10) for x, z in ((-.85, .62), (-.60, .55), (-.34, .66), (-.02, .58), (.30, .64), (.62, .54), (.88, .66), (-.70, .30), (.46, .34))], wd); s.box('beam', (2.2, .06, .05), wd, .006, loc=(0, .54, 1.06)); s.turn('wheel', [(.0, 0), (.02, 0), (.02, .03), (0, .03)], wd, 24, loc=(.5, .1, .0)); sun = K.area((-.5, 3.0, 2.8), (0, .0, .2), .06, 0, '#ffe2b0'); sun.visible_camera = False; dst = s.drops(110, .0016, K.mat('ds', '#fff0cc', 1, emit=1.2)); g = np.random.default_rng(4); Q = np.column_stack([g.uniform(-.9, .9, 110), g.uniform(-.5, .5, 110), g.uniform(.1, 1.0, 110)]); w = g.uniform(.3, 1., (110, 3)); gp = K.empty('men')
    for i, (x, y, r) in enumerate(((-.20, .02, '#e8e4da'), (.06, .16, '#4a6a8a'), (.26, -.06, '#e8e4da'))): q = Mini(20 + i); e = K.empty('pg', (x, y, 0), gp); peg(q, (0, 0), 0, 1.9, r); q.make(K, 'pg', s.mini('clothp', .9, (120, .4, .0014), .07, Sheen_Weight=.35), par=e)
    rl = [s.bar('ls', (.62 + dx, .10, 0), (.62 + dx, .47, .80), .011, 'oak', 8, gp) for dx in (-.09, .09)]; [s.bar('lr', (.53, .10 + .37 * k, .80 * k), (.71, .10 + .37 * k, .80 * k), .007, 'oak', 8, gp) for k in np.linspace(.1, .92, 7)]; g2 = np.random.default_rng(8)
    for i in range(11): e = K.empty('pap', (g2.uniform(-.55, .45), g2.uniform(-.55, -.12), .004 + .0015 * i), gp); e.rotation_euler = (0, 0, g2.uniform(-.8, .8)); s.pic('pp', .19, .27, s.img('p-plan', on='#efe6d0', ink='#2a3a5a') if i % 2 else s.img('p-ruled', on='#efe6d0', ink='#3a2a1a'), par=e, curl=.006)
    s.bar('rod', (-.52, .05, .012), (-.05, -.16, .012), .008, K.mat('rod', '#e0b83a', .5), 8, gp)
    def men(t, k): show_(gp, k); [setattr(e, 'rotation_euler', (.05 * math.sin(t * 7 + i * 2) * (math.sin(t * 1.7 + i * 2.1) > .1), 0, .25 * math.sin(t * .9 + i))) for i, e in enumerate(c for c in gp.children if c.name.startswith('pg'))]
    def fly(t): dst(Q + .03 * np.sin(w * t * .7 + np.arange(110)[:, None]))
    return dict(S=s, base=s.rest(), men=men, fly=fly, sun=sun)
@stage
def fez_m(b, K):
    s = Model(b, K); s.table(lambda x, y: -.03 + 0 * x, '#8a7350', R=1.6, tex='sandy_gravel', size=.4, n=(20, 100)); s.box('bk', (2.6, .05, 1.6), K.mat('mbk', '#3f4a3e', .95), 0, loc=(0, .46, .75)); wd = tile(K, 'mw', 'oak_veneer_01', .7, '#b98a58', .5, .5); br = K.mat('bowl', '#d8a24a', .24, 1.)
    for r in range(3):
        z = .16 + .36 * r; s.box('shelf', (1.30, .30, .024), wd, .003, loc=(0, .26, z))
        for i in range(4): x = -.45 + .30 * i; s.turn('bw', [(0, 0), (.040, .002), (.082, .030), (.106, .075), (.112, .092), (.106, .092), (.099, .074), (.075, .034), (.038, .010), (0, .010)], br, 48, loc=(x, .24, z + .012)); s.box('lb', (.055, .004, .030), K.mat('lab', '#f2ecdf', .8), 0, loc=(x, .112, z + .000), rot=(-.12, 0, 0))
    gl = K.mat('glass', '#ffffff', .02, Transmission_Weight=1., IOR=1.02); s.box('gls', (1.42, .008, 1.20), gl, 0, loc=(0, .06, .64)); [s.box('gf', (.028, .33, 1.24), wd, .003, loc=(sx * .70, .24, .64)) for sx in (-1, 1)]; [s.box('gt', (1.42, .33, .028), wd, .003, loc=(0, .24, z)) for z in (.02, 1.26)]; return dict(S=s, base=s.rest())
def _walk(T, t, y0, v, f=1.35, x=0.): T['dn'].location = (x, y0 - v * t, .006); T['dn'].rotation_euler = (0, 0, -math.pi / 2 + .02 * math.sin(t * 2)); T['walk'](t, f)
def _press(T, t, yd, always=False):
    for e, x, y in T['pegs']: k = 1. if always else ease(yd - .95, yd - .30, y) * 1. if y < yd else 1.; e.location = (x * (.55 + .45 * k) if not always else x, y, .008 + (.018 * abs(math.sin(t * 9 + y * 5)) if 0 < k < 1 else 0)); e.rotation_euler = (0, 0, (1.57 if x < 0 else -1.57) * k)
def _f0(T, t, u, L): T['light'](.9, 1.2); T['bowls'](1.); y = .34 - .30 * t; _walk(T, t, .34, .30); _press(T, t, y - .25); show_(T['pegs'][0][0], False)
V(160, 'fez_s', ((.03, -1.62, .30), (.0, .20, .48)), ((-.02, -1.45, .26), (.0, .10, .44)), (40, 40), 2.4, ex=.3, f=_f0, step=2, secs=3, up=.16)  # @0 a street as narrow as a crack; a small donkey comes towards us, with crates twice its own size
def _f1(T, t, u, L): T['light'](.9, 1.2); T['bowls'](1.); _walk(T, t, -.02, .24); _press(T, t, 0, True)
V(161, 'fez_s', ((.10, -1.32, .92), (.02, -.20, .30)), ((.06, -1.50, .80), (.0, -.42, .30)), (38, 38), 2.4, ex=.3, f=_f1, step=2, secs=3, up=.16)  # @1 the people, wooden pegs, stand flat against the walls on both sides while it goes by
def _f2(T, t, u, L): T['S'].sky(.92, low=.30, side=.6); T['go'](t, .30, .012); T['aim'] = None
V(162, 'fez', ((-.02, -.42, .24), (-.04, -.12, .02)), ((-.22, -1.12, 1.06), (-.04, -.02, .0)), (46, 46), 2., ex=.2, f=_f2, step=2, secs=5)  # @2 the camera rises: roofs touch roofs, the streets between them are cracks; one great roof of green tiles
V(163, 'fez', ((.34, -1.26, .25), (.10, -.72, .03)), ((.20, -1.22, .20), (.10, -.72, .035)), (60, 64), 2., ex=.3, f=lambda T, t, u, L: (T['S'].sky(.85, low=.35, side=.9, lamps=1., power=3.), T['go'](t, .012, .012)), step=3, secs=3)  # @3 at the blue gate the cars stop at a line on the ground; only the donkey goes in
def _f4(T, t, u, L): T['light'](1.1, .8); T['bowls'](0.); show_(T['dn'], False); _press(T, t, 0, True)
V(164, 'fez_s', ((.12, -1.30, .55), (-.24, -.10, 1.10)), ((.16, -1.12, .72), (-.30, .10, 1.36)), (34, 34), 2.8, ex=.5, f=_f4, step=6, secs=3)  # @4 in one of the streets the camera looks up: twelve small windows in a row, all shut; under them a row of beams that carry nothing
def _f5(T, t, u, L): k = ease(0, L * .75, t); T['light'](mix(1.1, .55, k), .8, .22); T['S'].L['sun'].location.y = -.9 + 2.2 * k; T['bowls'](k * 1.05); show_(T['dn'], False)
V(165, 'fez_s', ((.20, -1.10, 1.02), (-.28, -.15, 1.26)), ((.22, -.86, 1.12), (-.28, .22, 1.26)), (36, 36), 2.6, ex=.6, f=_f5, step=3, secs=4)  # @5 the light turns the years back, and twelve bowls of brass come onto the beams, one after another
def _f7(T, t, u, L): T['light'](.55, .7, .2); T['bowls'](1.); show_(T['dn'], False); T['ring'](3, t - L * .42)
V(166, 'fez_s', ((.20, -.78, 1.34), (-.24, -.30, 1.30)), ((.16, -.66, 1.33), (-.22, -.29, 1.27)), (44, 48), 2.4, ex=.45, f=_f7, step=2, secs=4)  # @7 one little window opens; a metal ball rolls out, drops, and rings in the bowl
def _f9(T, t, u, L): T['light'](.55, .7, .2); T['bowls'](1.); show_(T['dn'], False); _press(T, t, 0, True); [T['door'](i, 1.) for i in range(4)]; T['ring'](4, t - L * .3); [setattr(e, 'rotation_euler', (-.16 * ease(L * .3, L * .5, t), 0, 0)) for e, x, y in T['pegs']]
V(167, 'fez_s', ((.22, -1.52, .42), (-.12, -.30, .86)), ((.20, -1.40, .40), (-.12, -.30, .90)), (32, 32), 2.8, ex=.35, f=_f9, step=3, secs=4)  # @9 from the street: five windows stand open; the people have stopped, and count them
def _f10(T, t, u, L): T['S'].sky(.16, .2, low=.3, side=-2.2); T['sun'].data.energy = 700; T['men'](t, False); T['fly'](t)
V(168, 'fez_b', ((.16, -1.72, .50), (.0, .30, .50)), ((-.12, -1.50, .46), (.0, .30, .48)), (32, 32), 2.6, ex=1., f=_f10, step=5, secs=4)  # @10 behind the wall: an empty room, a few pegs, twelve patches of light on the dust
def _f11(T, t, u, L): T['S'].sky(.40, .2, low=.2, side=-2.2); T['sun'].data.energy = 600; T['men'](t, True); T['fly'](t)
V(169, 'fez_b', ((-.36, -1.36, .56), (.02, .10, .26)), ((-.12, -1.26, .60), (.04, .10, .26)), (36, 36), 2.6, ex=.7, f=_f11, step=2, secs=4)  # @11 today, with a ladder, a measuring stick and paper all over the floor, three experts who do not agree
V(170, 'fez_m', ((-.34, -1.62, .74), (.0, .20, .62)), ((.24, -1.48, .68), (.02, .20, .60)), (40, 40), 2.8, ex=1., up=.14, f=lambda T, t, u, L: T['S'].sky(.55, low=.35, side=1.1), step=5, secs=3)  # @12 the twelve bowls behind the glass of a museum, clean and silent
def _f13(T, t, u, L): T['light'](.18, 1.6, .16, .45); T['bowls'](0.); _walk(T, t, .42, .20, 1.2); _press(T, t, .42 - .20 * t - .3); show_(T['pegs'][0][0], False)
V(171, 'fez_s', ((.16, -1.66, .34), (-.08, .10, .74)), ((.10, -1.50, .30), (-.04, .0, .62)), (33, 34), 2.6, ex=.35, f=_f13, step=2, secs=6)  # @13 evening: the windows shut, the beams empty; under them, in no hurry, the donkey with its crates
