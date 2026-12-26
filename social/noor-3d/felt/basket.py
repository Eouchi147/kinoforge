# The baby who said no (numbers 590 to 614): a basket on a river of felt, watched by a duck and her ducklings. Moses, his mother, his sister, the king and his wife are never shown, nor what lies in the basket.
def _box(S):
    """the basket of Moses: woven, with a lid that opens away from us (its hinge is at the back)"""
    K = S.K; e = K.empty('box'); a = np.linspace(0, 2 * math.pi, 70); f = lambda i: .50 + .07 * math.sin(math.pi * i / 9 * .8 + .3); S.merge('bk', [tube(np.stack([f(i) * np.cos(a), .70 * f(i) * np.sin(a), .04 + .046 * i + 0 * a], 1), .029, 7) for i in range(10)], '#c9a463', par=e); S.merge('bv', [tube([((f(i) + (.030 if (i + j) % 2 else -.012)) * math.cos(q), .70 * (f(i) + (.030 if (i + j) % 2 else -.012)) * math.sin(q), .04 + .046 * i) for i in range(10)], .017, 5) for j, q in enumerate(np.linspace(0, 2 * math.pi, 40, endpoint=False))], '#a47f42', par=e); K.lathe('bb', [(0, .03), (.5, .03)], S.felt('#8a6a3a'), 50, par=e).scale = (1, .7, 1)
    L = K.empty('lid', (0, .37, .49), e); S.merge('ld', [tube(np.stack([.58 * k * np.cos(a), -.37 + .41 * k * np.sin(a), .17 * (1 - k * k) + 0 * a], 1), .029, 7) for k in np.linspace(1, .06, 11)], '#c9a463', par=L); S.merge('lk', [tube(bez((-.09, -.37, .17), (0, -.37, .31), (.09, -.37, .17)), .022, 6)], '#a47f42', par=L); v = np.linspace(0, 1, 16)[:, None]; u = np.linspace(-1, 1, 14)[None]; S.cloth('bl', .16 + .17 * u * (1 - .75 * v), -.30 - .13 * np.sin(np.clip(v * 2, 0, 1) * 1.57) - .02 * np.cos(u * 5) * v + 0 * u, .485 - .27 * np.clip(v - .25, 0, 1) / .75 + 0 * u, 'linen', .02, (1500, .02), par=e); S.wool('heap', (0, 0, .28), (.42, .27, .13), 1400, .03, 'linen', 4, par=e)
    def rock(x, y, z, t=0., g=0., a=0.): e.location = (x, y, z); e.rotation_euler = (.05 * g * math.sin(t * 1.9), .09 * g * math.sin(t * 2.3 + 1), a)
    def lid(k): L.rotation_euler = (-1.75 * k, 0, 0)
    return dict(e=e, rock=rock, lid=lid)
def _frog(S, k=1.):
    K = S.K; e = K.empty('frog'); e.scale = (k,) * 3; g = '#7f9a4a'; S.soft('fb', [egg((0, 0, .13), (.21, .18, .13)), egg((.13, 0, .20), (.14, .16, .10)), egg((-.10, .15, .08), (.13, .07, .08)), egg((-.10, -.15, .08), (.13, .07, .08)), egg((.17, .13, .04), (.05, .04, .04)), egg((.17, -.13, .04), (.05, .04, .04))], g, (3500, .012, 1.1, .0024), .022, 4, par=e); S.merge('fm', [tube([(.262 - 1.2 * y * y, y, .175 + 1.6 * y * y) for y in np.linspace(-.10, .10, 13)], .008, 5)], S.bead, par=e); O, C = [], []
    for s in (-1, 1): S.soft('fe', [egg((.13, s * .085, .29), (.055, .055, .055))], g, (400, .010, 1.1, .0022), .016, 3, par=e); j = K.empty('fo', (.170, s * .092, .300), e); j.rotation_euler = (0, 0, s * .3); K.lathe('bd', [(0, .022), (.022, .016), (.030, .002)], S.bead, 20, par=j, rot=RX); K.lathe('sp', [(0, .006), (.006, .003), (.008, 0)], S.spark, 10, par=j, loc=(.018, -.008, .010), rot=RX); O.append(j); q = K.empty('fc', (.172, s * .092, .297), e); q.rotation_euler = (0, 0, s * .3); S.merge('ar', [tube([(.012, y, -8 * y * y + .006) for y in np.linspace(-.032, .032, 9)], .006, 5)], S.bead, par=q); C.append(q)
    def eyes(l, r): [(show(O[i], bool(w)), show(C[i], not w)) for i, w in enumerate((r, l))]
    return dict(e=e, eyes=eyes)
def _wv(x, y, t, a=.05): return a * (np.sin(x * 1.3 - t * 1.5) + .6 * np.sin(y * 1.7 + x * .8 - t * 1.9))
def _ducks(S): return chick(S, 0, '#c2a67c', 1.5, duck=True), [chick(S, 1 + i, 'gold', .78, duck=True) for i in range(4)]
def _sea(S, x, y, n, m, c='#2c5f8c'):
    """a river of cloth with threads of foam; move(t)"""
    w = S.sheet(x, y, n, m, c, 0); r = np.random.default_rng(5); fo = S.merge('foam', [tube([(a - .12, b, 0), (a, b, .014), (a + .12, b, 0)], .013, 5) for a, b in zip(r.uniform(max(x[0], -4), min(x[1], 4), 60), r.uniform(y[0], min(y[1], 5), 60))], '#cfe0e6'); fp = np.array([v.co for v in fo.data.vertices])
    def move(t, a=.05): w['put'](_wv(w['X'], w['Y'], t, a)); Q = fp.copy(); Q[:, 2] += .012 + _wv(Q[:, 0], Q[:, 1], t, a); fo.data.vertices.foreach_set('co', Q.reshape(-1).astype(np.float32)); fo.data.update()
    return move
@stage
def rv(b, K):
    S = Box(b, K); S.light('night', (0, 0, .5)); S.fill.data.energy = 250; S.fill.data.color = lin('#d5dcf5')[:3]; S.rim.data.energy = 100; K.world('#5a78b8', .95); S.sky('night', hills=True, y=19, hc=('#5f7a5a', '#4e6a60', '#40605f')); mo = S.moon((3.4, 16, 10.5), 1.2, .0, 1.5); st = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)); land = lambda X, Y: -.45 + .57 * st((-1.35 - Y + .15 * np.sin(X * 1.3)) / .55) + .75 * st((Y - 4.6) / 1.2); S.meadow(land, c=('#5f7a45', '#75904f'), base='#4a5f35', n=150000, y=(-4.4, -1.5), tufts=[(-2.0, -1.75, 5, .55), (1.9, -1.8, 5, .5)]); mv = _sea(S, (-10, 10), (-1.95, 5.6), 170, 70); bx = _box(S); mm, dk = _ducks(S); fr = _frog(S); LA = S.lamp((-1.05, -1.95, .10), .62, 1., 70); r = np.random.default_rng(8); R_ = []
    for i, (x, y) in enumerate([(-4.2 + .78 * j, 4.3 + .5 * (j % 3)) for j in range(12)] + [(-1.9, 1.6), (2.0, 1.3), (-1.55, -1.45), (1.75, -1.5)]):
        e = K.empty('reeds', (x, y, -.30)); h = 2.0 if i < 12 else (1.7, 1.6, .95, .85)[i - 12]; H_ = [(r.uniform(-.28, .28), r.uniform(-.12, .12), h * r.uniform(.75, 1.1)) for _ in range(6)]; S.merge('rst', [tube([(a, q, 0), (a * 1.15, q, z)], .017, 5) for a, q, z in H_] + [tube(bez((a, q, .1), (a + .06, q, z * .5), (a + (.30 if j % 2 else -.30), q, z * .75)), np.linspace(.028, .004, 12), 4) for j, (a, q, z) in enumerate(H_)], '#7f9142', par=e); S.merge('rhd', [p for a, q, z in H_[::2] for p in tuftball(r, (a * 1.15, q, z), (.042, .042, .13))], '#8a5f3a', par=e); R_.append((e, x))
    pd = K.empty('pad', (1.12, -.95, .03)); K.lathe('pd', [(0, .012), (.34, .02), (.36, .035), (.33, .0)], S.felt('#6c8a45'), 40, par=pd); fr['e'].parent = pd; fr['e'].location = (0, 0, .015); fr['e'].rotation_euler = (0, 0, US - .3)
    def reeds(t, k=lambda x: 0.): [setattr(e, 'rotation_euler', (0, .03 * math.sin(t * 1.4 + x) + k(x), 0)) for e, x in R_]
    def swim(t, p, x, y, a, yaw=0., pit=0.): p.at(x, y, float(_wv(x, y, t)) - .04, a); p.b.rotation_euler = (.05 * math.sin(t * 3 + x), 0, 0); p.look(yaw, pit); p.eyes_(0, t)
    def flo(t, x, y, g=1., a=0.): bx['rock'](x, y, float(_wv(x, y, t)) - .13, t, g, a)
    def base(t): mv(t); reeds(t); [p.at(0, -30 - i) for i, p in enumerate([mm, *dk])]; bx['lid'](0); flo(t, 0, .2); pd.location = (1.12, -.95, .02 + float(_wv(1.12, -.95, t))); fr['eyes'](0, 0); S.drift(t); S.wind(t); LA['e'].location = (-1.05, -1.95, .10)
    return dict(S=S, bx=bx, mm=mm, dk=dk, fr=fr, flo=flo, swim=swim, reeds=reeds, base=base, mv=mv, mo=mo, LA=LA)
def _f(T, t, u, L): T['flo'](t, 0, .15); T['swim'](t, T['mm'], -.98, -.30, .35, .1, .1); [T['swim'](t, d, -1.35 + .42 * i, -.95 - .08 * (i % 2), .9 - .25 * i, .1, .35) for i, d in enumerate(T['dk'][:3])]
V(590, 'rv', ((-.1, -5.2, 1.35), (0, .3, 1.15)), ((-.05, -4.0, 1.05), (0, .3, .82)), focus=(0, -.2, .3), secs=4., f=_f)
def _f(T, t, u, L): T['flo'](t, .10, .0, .8); T['swim'](t, T['dk'][0], -.62, -.62, .75, .1, .45); T['swim'](t, T['dk'][1], .72, -.66, math.pi - .8, .1, .45)
V(591, 'rv', ((-.1, -3.0, .85), (.05, 0, .72)), ((.05, -2.5, .72), (.05, 0, .58)), focus=(.05, -.3, .3), secs=2., f=_f)
def _pal(S, e, c='#3a3148', k=1.):
    """the palace of the king: a dark wall that gets narrower, pillars, rows of small windows"""
    K = S.K; m = S.felt(c); K.flat('pw', [[(-3.4, 0), (3.4, 0), (2.9, 5.2), (-2.9, 5.2)]], 1.6, .04, m, par=e, rot=(math.pi / 2, 0, 0), loc=(0, .8, 0)); K.flat('pt', [[(-1.5, 0), (1.5, 0), (1.15, 7.6), (-1.15, 7.6)]], 1.9, .04, m, par=e, rot=(math.pi / 2, 0, 0), loc=(0, .8, 0)); [K.box('pc', q, m, .04, par=e, loc=l) for q, l in (((6.3, 1.9, .26), (0, 0, 5.3)), ((2.7, 2.1, .28), (0, -.1, 7.7)))]; [K.lathe('col', [(0, 0), (.26, 0), (.22, .2), (.19, 3.0), (.32, 3.3), (.32, 3.45), (0, 3.45)], S.felt('#4a3f5a'), 24, par=e, loc=(x, -1.0, 0)) for x in (-2.7, -1.9, 1.9, 2.7)]; S.stitches([(x, -.90, 5.0) for x in np.linspace(-2.8, 2.8, 30)], '#c9a24a', .24, .4, .022, lift=(0, 0, 0), par=e); W = []
    for x, z in [(q * .52, 6.6) for q in (-1, 1)] + [(0, 6.6)] + [(q * .75, 4.3) for q in (-3, -2, 2, 3)]: w = K.mat('pwin', '#c8402c', .7, emit=2.2); K.flat('pf', [[(-.13, -.22), (.13, -.22), (.13, .18), (0, .28), (-.13, .18)]], .03, .004, w, par=e, loc=(x, (-1.14 if z > 5.4 else -.83), z), rot=(math.pi / 2, 0, 0)); W.append(w)
    def win(c, on): [(setattr(w.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 'default_value', 2.2 * q), setattr(w.node_tree.nodes['Principled BSDF'].inputs['Emission Color'], 'default_value', lin(c)), setattr(w.node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', lin(c if q > .1 else '#2a2438'))) for w, q in zip(W, on)]
    return win
@stage
def pv(b, K):
    S = Box(b, K); S.light('night', (0, 0, 1.)); S.fill.data.energy = 90; K.world('#5470b4', .8); S.sky('night', hills=True, y=24, hc=('#5f7a5a', '#4e6a60', '#40605f'), low=-6.); K.box('vall', (60, 40, .1), S.felt('#5d5a48'), 0, loc=(0, 12, -.05)); H_ = S.town(2.4, 0, 9, (4, 5)); e = K.empty('pal', (0, 9.0, 0)); win = _pal(S, e); W = [(q, i) for q in H_ for i in range(q['n'])]; od = list(np.random.default_rng(3).permutation(len(W))); tl = K.area((-1.5, -2, 3.2), (0, 2.5, .8), 3, 45, '#ffd9b0'); tl.visible_camera = False; pl = K.area((2, 3.2, 1.5), (0, 9, 5), 3, 900, '#c9b6ff'); pl.visible_camera = False
    def base(t): S.drift(t); win('#d8452c', (0, 0, 1, 0, 0, 0, 0))
    def lights(k): [q['lit'](i, 1. if od[j] < k * len(W) - .01 else 0) for j, (q, i) in enumerate(W)]
    return dict(S=S, base=base, lights=lights, win=win)
def _f(T, t, u, L): T['lights'](1 - ease(.18, .9, u))
V(592, 'pv', ((0, -5.0, 1.7), (0, 4, 2.7)), ((0, -4.4, 1.5), (0, 5, 3.4)), stop=0, secs=3.4, step=2, f=_f)
def _f(T, t, u, L): T['bx']['rock'](.05, -2.05, .12, t, 0, 0); T['bx']['lid'](1 - ease(.45, .85, u)); T['LA']['e'].location = (-.85, -2.10, .10); T['swim'](t, T['mm'], .95, -.85, math.pi + .9, -.1, .15); [T['swim'](t, d, 1.35 + .3 * i, -.55 + .2 * i, math.pi + .7, -.1, .1) for i, d in enumerate(T['dk'][:2])]
V(593, 'rv', ((0, -5.0, 1.0), (0, -1.6, .95)), ((.03, -4.5, .95), (.03, -1.6, .85)), focus=(.05, -2.2, .4), secs=3., f=_f)
def _f(T, t, u, L): q = ease(.12, .75, u); y = mix(-2.05, -.45, q); z = mix(.12, float(_wv(.05, y, t)) - .13, ease(.3, .7, q)); T['bx']['rock'](.05, y, z, t, .8 * q, 0); T['bx']['e'].rotation_euler.x += .16 * bump(q, .15, .6); T['LA']['e'].location = (-.85, -2.10, .10); T['swim'](t, T['mm'], 1.0, -.45, math.pi + .6, -.1, .1); [T['swim'](t, d, 1.42 + .3 * i, -.25 + .2 * i, math.pi + .5, -.1, .1) for i, d in enumerate(T['dk'][:2])]
V(594, 'rv', ((.03, -4.6, .98), (.03, -1.4, .86)), ((.03, -4.4, 1.0), (.03, -.8, .78)), focus=(.05, -1.4, .3), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['flo'](t, .1 + .5 * u, 1.2 + .8 * u, .7); T['LA']['e'].location = (-.62, -2.05, .10); T['swim'](t, T['mm'], .55, -.70, math.pi / 2, .2, .15); [T['swim'](t, d, .20 + .32 * i, -1.05 + .1 * (i % 2), math.pi / 2, .1, .2) for i, d in enumerate(T['dk'][:3])]
V(595, 'rv', ((0, -4.7, 1.1), (0, .4, 1.05)), ((0, -4.5, 1.15), (0, .6, 1.15)), focus=(.1, .6, .3), secs=2.6, f=_f)
def _f(T, t, u, L):
    T['flo'](t, .9, 3.0, .7); T['LA']['e'].location = (-1.0, -2.0, .10); T['swim'](t, T['mm'], .05, -.35, US, 0, -.25)
    for i, d in enumerate(T['dk']): q = ease(.05 + .10 * i, .55 + .10 * i, u); X = mix((-1.5, 1.6, -1.2, 1.4)[i], (-.30, .34, -.12, .16)[i], q); Y = mix((-.2, -.1, 1.0, 1.1)[i], (-.58, -.60, -.80, -.82)[i], q); T['swim'](t, d, X, Y, (US if q > .97 else math.atan2(-.6, -X)), 0, .2)
V(596, 'rv', ((0, -3.9, .95), (0, 0, .78)), ((0, -3.4, .85), (0, 0, .66)), focus=(0, -.5, .2), secs=2.4, f=_f)
def _f(T, t, u, L): x = mix(-.7, .75, u); T['mv'](t, .085); T['bx']['rock'](x, .0, float(_wv(x, 0, t, .085)) - .12, t, 2.0, 0); T['swim'](t, T['mm'], x - 1.05, -.05, 0, 0, .1); [T['swim'](t, d, x - 1.55 - .38 * i, -.05, 0, 0, .1) for i, d in enumerate(T['dk'])]
V(597, 'rv', ((-.55, -3.9, .85), (-.35, 0, .78)), ((.45, -3.9, .85), (.25, 0, .78)), focus=(0, -.2, .3), secs=3.6, step=2, f=_f)
def _f(T, t, u, L): x0 = mix(-4.5, 3.2, u); T['reeds'](t, lambda x: .30 * math.exp(-((x - x0) / .55) ** 2)); T['fr']['eyes'](u > .35, 0); T['flo'](t, 3.5, 2.6)
V(598, 'rv', ((.75, -3.4, .75), (.70, 1, .95)), ((.95, -2.7, .62), (.92, 1, .80)), focus=(1.1, -.9, .3), secs=3.2, step=2, f=_f)
@stage
def pl(b, K):
    S = Box(b, K); S.light('night', (0, 0, 1.)); S.fill.data.energy = 260; S.fill.data.color = lin('#e0d8ee')[:3]; K.world('#5a72b0', .9); S.sky('night', hills=False, y=19); mv = _sea(S, (-7, 7), (-7, .6), 120, 80); g = S.felt('#d3a24a'); [K.box('step', (5.2, 3.2 - .42 * i, .20), g, .03, loc=(0, .15 + .42 * i + (3.2 - .42 * i) / 2, -.12 + .20 * i)) for i in range(6)]; [S.stitches([(x, .14 + .42 * i, -.05 + .20 * i) for x in np.linspace(-2.5, 2.5, 30)], 'linen', .16, .4, .011, lift=(0, 0, 0)) for i in range(6)]; m = S.felt('#4a3f5e'); K.flat('wall', [[(-6, 0), (6, 0), (6, 9), (-6, 9)], [(-.80, 0), (-.80, 2.35), (.80, 2.35), (.80, 0)]], .4, .02, m, loc=(0, 3.0, 0), rot=(math.pi / 2, 0, 0)); [K.lathe('col', [(0, .9), (.34, .9), (.28, 1.1), (.24, 3.9), (.40, 4.3), (.40, 4.5), (0, 4.5)], S.felt('#6a5a7c'), 36, loc=(x, 2.55, 0)) for x in (-1.75, 1.75)]; [S.merge('cr', [tube([(x + .30 * math.cos(a), 2.55 + .30 * math.sin(a), z) for a in np.linspace(0, 6.283, 30)], .035, 6) for z in (1.15, 3.85)], '#d3a24a') for x in (-1.75, 1.75)]; K.box('lint', (2.1, .5, .24), S.felt('#d3a24a'), .03, loc=(0, 2.95, 2.48)); D_ = []
    for s in (-1, 1): j = K.empty('dh', (s * .80, 2.86, 0)); K.box('dl', (.80, .08, 1.42), S.wood('#7a4a28'), .015, par=j, loc=(-s * .40, 0, 1.62)); [K.box('dp', (.56, .03, .30), S.wood('#9a6236'), .01, par=j, loc=(-s * .40, -.05, z)) for z in (1.25, 1.66, 2.07)]; D_.append((j, s))
    gl = S.mat('in', '#ffcf86', .9, emit=1.6); K.box('inr', (3, .05, 3.4), gl, 0, loc=(0, 4.6, 1.7)); il = K.area((0, 3.5, 1.9), (0, -.6, .2), 1.1, 0, '#ffc070'); il.visible_camera = False; W = []
    for x in (-2.6, -1.0, 1.0, 2.6): w = S.mat('pwin', '#c8402c', .7, emit=2.); K.flat('pf', [[(-.15, -.28), (.15, -.28), (.15, .20), (0, .32), (-.15, .20)]], .03, .004, w, loc=(x, 2.78, 3.15), rot=(math.pi / 2, 0, 0)); W.append(w)
    LL = [S.lamp((x, 2.05, .88), .62, 1., 40) for x in (-1.12, 1.12)]; bx = _box(S); mm, dk = _ducks(S)
    def col(k): c = [mix(a, b_, k) for a, b_ in zip(lin('#d63a22')[:3], lin('#ffb04a')[:3])]; [setattr(q.node_tree.nodes['Principled BSDF'].inputs[n], 'default_value', (*c, 1)) for q in [*W, LL[0]['g']] for n in ('Emission Color', 'Base Color')]; [setattr(q['p'].data, 'color', c) for q in LL]
    def door(k): [setattr(j, 'rotation_euler', (0, 0, -s * -1.35 * k)) for j, s in D_]; il.data.energy = 260 * k
    def swim(t, p, x, y, a, yaw=0., pit=0.): p.at(x, y, float(_wv(x, y, t)) - .04, a); p.b.rotation_euler = (.05 * math.sin(t * 3 + x), 0, 0); p.look(yaw, pit); p.eyes_(0, t)
    def base(t): mv(t); door(0); col(0); bx['lid'](0); bx['rock'](0, -.42, -.12 + float(_wv(0, -.4, t)), t, .5); swim(t, mm, -1.05, -.85, .6, .1, .3); [swim(t, d, .70 + .36 * i, -.95 - .12 * (i % 2), math.pi - .6 - .1 * i, 0, .35) for i, d in enumerate(dk[:3])]; dk[3].at(0, -40); S.drift(t)
    return dict(S=S, bx=bx, mm=mm, dk=dk, door=door, glow=col, base=base, swim=swim)
def _f(T, t, u, L): q = 1 - (1 - min(1, u / .35)) ** 1; y = mix(-1.5, -.36, min(1, u / .35)) - .10 * bump(u, .35, .3); T['bx']['rock'](0, y, -.12 + float(_wv(0, y, t)), t, 1.2 - .7 * u); T['bx']['e'].rotation_euler.x += -.14 * bump(u, .35, .25); [T['swim'](t, d, .85 + .36 * i, -1.35 - .12 * (i % 2), math.pi - .9 - .1 * i, 0, .2) for i, d in enumerate(T['dk'][:3])]; T['swim'](t, T['mm'], -1.05, -1.35, .9, 0, .2)
V(599, 'pl', ((.15, -4.3, .9), (0, 0, .62)), ((.05, -3.7, .85), (0, 0, .60)), focus=(0, -.5, .3), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): q = ease(.1, .5, u); T['swim'](t, T['mm'], -.85, -.95, math.pi / 2 - .1, 0, .2 + .5 * q); [T['swim'](t, d, .55 + .36 * i, -1.1 - .12 * (i % 2), math.pi / 2 + .1, 0, .2 + .6 * q) for i, d in enumerate(T['dk'][:3])]
V(600, 'pl', ((0, -4.4, .7), (0, 1, .9)), ((0, -4.9, .7), (0, 2, 3.0)), stop=0, secs=2.8, f=_f)
def _f(T, t, u, L): T['door'](ease(.05, .45, u)); T['bx']['lid'](ease(.50, .85, u)); T['mm'].look(.2, .4)
V(601, 'pl', ((.1, -4.6, .75), (0, 1, 1.25)), ((.05, -3.7, .55), (0, 1, .95)), focus=(0, -.4, .4), secs=3.6, f=_f)
def _f(T, t, u, L): T['door'](1); T['bx']['lid'](1); T['glow'](ease(.1, .7, u)); [setattr(d.b, 'location', (0, 0, d.r0.get(id(d.b), (0, 0, .20))[2] + .06 * abs(math.sin(t * 7 + i)))) for i, d in enumerate(T['dk'][:3])]
V(602, 'pl', ((0, -4.2, .65), (0, 1, 1.45)), ((0, -5.0, .7), (0, 1.5, 2.15)), stop=0, secs=3.2, step=2, f=_f)
@stage
def pr(b, K):
    S = Box(b, K); S.light('room', (0, 0, .5)); S.sun.data.energy = 1.4; S.fill.data.energy = 130; m = S.felt('#c9a98a'); K.flat('wall', [[(-6, 0), (6, 0), (6, 8), (-6, 8)], [(.70, 0), (.70, 2.2), (1.9, 2.2), (1.9, 0)]], .3, .02, m, loc=(0, 2.0, 0), rot=(math.pi / 2, 0, 0)); K.box('floor', (14, 12, .1), S.felt('#a9806a'), 0, loc=(0, 0, -.05)); S.merge('tile', [tube([(x, -4, .002), (x, 1.9, .002)], .010, 4) for x in np.arange(-5, 5.1, .7)] + [tube([(-5, y, .002), (5, y, .002)], .010, 4) for y in np.arange(-3.9, 1.9, .7)], '#8a6450'); S.merge('zig', [tube([(-5 + .26 * i, 1.83, 2.42 + .18 * (i % 2)), (-5 + .26 * (i + 1), 1.83, 2.42 + .18 * ((i + 1) % 2))], .022, 5) for i in range(38)], '#5b7f8f'); [S.stitches([(x, 1.83, z) for x in np.linspace(-5, 5, 60)], 'linen', .16, .4, .014, lift=(0, 0, 0)) for z in (2.31, 2.71)]; [K.lathe('col', [(0, 0), (.30, 0), (.24, .2), (.20, 5), (0, 5)], S.felt('#8f6f7f'), 36, loc=(x, 1.5, 0)) for x in (-1.75,)]; j = K.empty('dh', (1.9, 1.86, 0)); K.box('dl', (1.2, .08, 2.18), S.wood('#7a4a28'), .015, par=j, loc=(-.60, 0, 1.09)); [K.box('dp', (.90, .03, .42), S.wood('#9a6236'), .01, par=j, loc=(-.60, -.05, z)) for z in (.40, 1.08, 1.76)]; K.box('out', (3, .05, 3.6), S.mat('dsky', '#ffe9bd', .9, emit=2.2), 0, loc=(1.3, 3.4, 1.7)); dl = K.area((1.45, 2.9, 1.6), (.3, -1.6, 0), .9, 0, '#ffe0a8'); dl.visible_camera = False
    bx = _box(S); mm, dk = _ducks(S); ru = S.quilt((-1.0, 1.0), (-.62, .62), 40, 26, 6, 4, ('teal', 'gold', 'linen', 'plum')); ru['put'](.04 + 0 * ru['X']); ru['o'].location = (-.25, .15, 0); tr = K.box('tray', (2.0, .34, .05), S.wood('#d2a064'), .02, loc=(-.10, -1.05, .025)); C = []
    for i in range(6): e = K.empty('mc'); S.cup((0, 0, 0), ('coral', 'teal', 'gold', 'plum', 'coral', 'teal')[i], 1.25, par=e, fill='#fffaf0'); C.append(e)
    LA = S.lamp((-1.05, .95, 0), .62, 1., 40)
    def cups(k): [setattr(e, 'location', (-.92 + .33 * i + (4.5 * max(0, min(1, k - (5 - i))) ** 2), -1.05 - .0 * i, .05)) for i, e in enumerate(C)]; [setattr(e, 'rotation_euler', (0, .25 * math.sin(math.pi * max(0, min(1, k - (5 - i)))), 0)) for i, e in enumerate(C)]
    def door(k): j.rotation_euler = (0, 0, .95 * k); dl.data.energy = 90 * k
    def base(t): cups(0); door(0); bx['lid'](1); bx['rock'](-.25, .15, .05, t, 0); mm.at(.92, .25, 0, math.pi + .3); mm.b.rotation_euler = (0, 0, 0); mm.look(0, .2); mm.eyes_(0, t); [(d.at(.55 + .30 * i, -.35 - .08 * (i % 2), 0, math.pi + .3), d.look(.1, .2), d.eyes_(0, t)) for i, d in enumerate(dk)]; S.fill.data.energy = 130; S.sun.data.energy = 1.4; LA['e'].location = (-1.05, .95, 0)
    def shake(t, g): bx['e'].rotation_euler = (.03 * g * math.sin(t * 23), .05 * g * math.sin(t * 19), .05 * g * math.sin(t * 17)); bx['e'].location.z = .05 + .05 * g * abs(math.sin(t * 15))
    return dict(S=S, bx=bx, mm=mm, dk=dk, cups=cups, door=door, shake=shake, base=base, C=C, LA=LA)
def _jmp(T, t, g=1.):
    for i, d in enumerate(T['dk']): d.e.location.z = .05 * g * abs(math.sin(t * 9 + i)); d.look(.2 * math.sin(t * 5 + i), .25)
def _f(T, t, u, L): T['shake'](t, 1. if u > .45 else 0); _jmp(T, t, u > .45); T['mm'].look(0, -.1)
V(603, 'pr', ((.05, -4.5, 1.05), (.05, 0, .98)), ((.0, -3.9, .95), (.0, 0, .85)), focus=(0, -.3, .4), secs=3., step=2, f=_f)
def _no(a, b_):
    def f(T, t, u, L): q = mix(a, b_, ease(.40, .95, u)) if b_ - a <= 1 else mix(a, b_, min(1, max(0, (u - .35) / .6))); T['cups'](q); T['shake'](t, 1. if u > .4 else .2); [d.look(-.2 + .5 * u, .1) for d in T['dk']]; T['mm'].look(.3 * u, 0)
    return f
V(604, 'pr', ((.1, -3.6, .75), (.05, -.4, .66)), ((.1, -3.5, .75), (.05, -.4, .66)), focus=(0, -.9, .2), secs=2.4, step=2, f=_no(0, 1))
V(605, 'pr', ((-.1, -3.6, .75), (-.05, -.4, .66)), ((-.1, -3.5, .75), (-.05, -.4, .66)), focus=(0, -.9, .2), secs=2.2, step=2, f=_no(1, 3))
V(606, 'pr', ((.0, -3.9, .85), (0, -.4, .74)), ((.0, -3.8, .85), (.0, -.4, .74)), focus=(0, -.9, .2), secs=2.4, step=2, f=_no(3, 6))
def _f(T, t, u, L): T['cups'](6); T['shake'](t, .35 * (1 - ease(.3, .5, u))); T['door'](.55 * ease(.25, .7, u)); q = ease(.35, .55, u); T['mm'].at(.75, -.2, 0, math.pi + .3 - 1.5 * q); T['mm'].look(0, .3 * q); [(d.at(.10 + .36 * i, -.95 - .06 * (i % 2), 0, math.pi + .5 - (2.0 - .35 * i) * q), d.look(0, .3 * q)) for i, d in enumerate(T['dk'])]
V(607, 'pr', ((-.1, -4.4, .85), (.35, 0, 1.10)), ((.05, -4.0, .75), (.55, 0, 1.08)), focus=(.6, 0, .5), secs=3., f=_f)
def _f(T, t, u, L): T['cups'](6); T['door'](mix(.55, 1., ease(.1, .8, u))); T['mm'].at(-.30, -1.35, 0, .95); T['mm'].look(0, .35); [(d.at(.22 + .34 * i, -1.55 + .16 * i, 0, 1.15 + .15 * i), d.look(0, .35), setattr(d.e.location, 'z', .04 * abs(math.sin(t * 8 + i)))) for i, d in enumerate(T['dk'])]; T['bx']['rock'](-1.6, .15, .05)
V(608, 'pr', ((.25, -3.9, .55), (.75, 0, 1.05)), ((.45, -3.5, .5), (.95, 0, 1.05)), focus=(.9, 0, .8), secs=1.8, f=_f)
def _calm(T, t, u, sl=0.): T['cups'](6); T['door'](.0); T['S'].fill.data.energy = 85; T['S'].sun.data.energy = .9; T['LA']['e'].location = (-1.05, -.2, 0); [setattr(o, 'location', (0, -40, 0)) for o in T['C']]
def _f(T, t, u, L): _calm(T, t, u); T['mm'].at(.85, -.25, 0, math.pi + .6); T['mm'].look(0, -.1); T['mm'].eyes_(ease(.4, .5, u), t); [(d.at((.45, .72, 1.02, .62)[i], (-.72, -.80, -.70, -1.02)[i], 0, US - .3 + .2 * i), d.look(0, -.15), d.eyes_(1 if u > .3 + .12 * i else 0, t)) for i, d in enumerate(T['dk'])]
V(609, 'pr', ((-.1, -4.2, 1.0), (.05, 0, .92)), ((0, -3.4, .8), (.05, 0, .68)), focus=(.1, -.2, .3), secs=5., f=_f)
def _f(T, t, u, L): _calm(T, t, u); T['mm'].at(.22, -.75, 0, US + .15); T['mm'].look(.1 * math.sin(t), -.35); T['mm'].eyes_(1 if u > .55 else 0, t); [(d.at((-.14, .54, .02, .40)[i], (-1.0, -.98, -1.12, -1.13)[i], 0, US + (.3, -.3, .1, -.1)[i]), d.look(0, .1), d.eyes_(1, t)) for i, d in enumerate(T['dk'])]
V(610, 'pr', ((.0, -3.4, .7), (.15, -.4, .62)), ((.1, -2.9, .6), (.18, -.4, .50)), focus=(.2, -.9, .25), secs=4.6, f=_f)
@stage
def ms(b, K):
    S = Box(b, K); S.light('night', (0, 0, 1.)); S.fill.data.energy = 560; S.fill.data.color = lin('#ffd9b0')[:3]; K.world('#8a94bc', 1.25); K.box('bw', (8, .14, 9), S.felt('#8f9fb5'), 0, loc=(0, 3.4, 4.5)); [K.box('sw', (.14, 8, 9), S.felt('#8f9fb5'), 0, loc=(s * 1.75, 0, 4.5)) for s in (-1, 1)]; [K.box('st', (3.4, 3.8 - .42 * i, .22), S.wood(('#b98a5a', '#a87848')[i % 2]), .015, loc=(0, -.6 + .42 * i + (3.8 - .42 * i) / 2, -.11 + .22 * i)) for i in range(9)]; K.box('fl', (8, 4, .1), S.wood('#a87848'), 0, loc=(0, -2.6, -.05)); [K.box('run', (1.3, .42, .012), S.felt('coral'), .004, loc=(0, -.39 + .42 * i, .006 + .22 * i)) for i in range(9)]; S.merge('dots', [egg((-1.6 + .4 * i + .2 * (j % 2), 3.32, 2.2 + .42 * j), (.05, .012, .05)) for i in range(9) for j in range(6)], '#c9d3df'); S.shelf((1.45, 1.35, 2.35), .5); LA = S.lamp((1.42, 1.25, 2.38), .6, 1., 60); ma = rabbit(S, '#d9b088', dress='coral', who='mama', k=3); bo = rabbit(S, '#b98a5e', dress='teal', who='boy', k=1)
    def base(t): ma.at(0, -.9, 0, math.pi / 2).stand().look().wave().ears().face(.7, 0, t); ma.e.scale = (1.22,) * 3; bo.stand().look().wave().ears().face(.7, 0, t); bo.e.scale = (.70,) * 3
    def go(t, s, sl=0.):  # s: steps climbed
        k = int(s); q = s - k; y = -.9 + .42 * (k + ease(.2, .8, q)) - .1; z = .22 * max(0, k + ease(0, .5, q)); ma.at(.12, y, z, math.pi / 2); ma.b.rotation_euler = (.05 * math.sin(s * math.pi), .04, 0); bo.at(-.20 + .02 * math.sin(s * math.pi), y + .10, z + .70 + .02 * math.sin(s * 6.28), US - .1); bo.wave(1.3, 1.3, .1, .1).look(-.15, -.05 - .25 * sl, .25 * sl).face(.7, 1 if sl > .6 else 0, t).ears(-.5)
        return y, z
    return dict(S=S, ma=ma, bo=bo, base=base, go=go)
def _f(T, t, u, L): T['go'](t, u * 2.2)
V(611, 'ms', ((0, -5.0, 1.25), (0, 0, 1.40)), ((-.05, -3.8, 1.55), (-.05, 0, 1.65)), focus=(0, -.6, 1.1), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): T['go'](t, 2.2 + u * 1.6, ease(.2, .6, u))
V(612, 'ms', ((-.1, -3.1, 1.75), (-.10, 0, 1.78)), ((-.1, -2.2, 2.15), (-.12, .6, 2.10)), focus=(-.1, .2, 1.8), secs=3.4, step=2, f=_f)
