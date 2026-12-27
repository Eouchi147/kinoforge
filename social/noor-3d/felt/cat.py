# The cat by the water pot (numbers 640 to 664): a kitten, a bowl of water and an open door. The man who tips the bowl and the lady who poured are not shown: the bowl leans by itself, the jug stares. At the end the kitten of a rabbit family today.
@stage
def wp(b, K):
    S = Box(b, K); S.light('room', (0, 0, .5)); S.sun.data.energy = 1.5; S.fill.data.energy = 120; m = S.felt('#c4cdb4'); K.flat('wall', [[(-5, 0), (5, 0), (5, 8), (-5, 8)], [(-1.95, 0), (-1.95, 1.9), (-1.70, 2.15), (-1.35, 2.25), (-1.0, 2.15), (-.75, 1.9), (-.75, 0)]], .3, .02, m, loc=(0, 2.0, 0), rot=(math.pi / 2, 0, 0)); K.box('floor', (12, 12, .1), S.felt('#d2b186'), 0, loc=(0, 0, -.06)); r = np.random.default_rng(5); S.merge('straw', [fuzz(np.stack([r.uniform(-3.2, 3.2, 26000), r.uniform(-3.6, 1.8, 26000), 0 * r.random(26000)], 1), np.tile((0., 0., 1.), (26000, 1)), .035, .004, r, wild=1.8)], '#ecdcb8'); K.box('sky', (9, .05, 8), S.mat('dsky', '#b9d3cf', .9, emit=.55), 0, loc=(-1.9, 9.0, 3.0)); K.box('yard', (9, 7, .05), S.felt('#d9c090'), 0, loc=(-1.9, 5.5, -.03)); S.palm(-1.62, 6.2, 1.75, .8); S.house((-2.75, 7.6, 0), 1.5, 1.0, 1.35, '#cf9a72'); dl = K.area((-1.35, 2.7, 1.6), (.2, -.6, 0), .9, 110, '#ffe0a8'); dl.visible_camera = False; ct = kitten(S, 3); S.shelf((1.25, 1.72, 1.35), 1.1)
    e = K.empty('tb'); K.lathe('foot', [(0, 0), (.20, 0), (.20, .02), (.12, .05), (.10, .09), (0, .10)], S.mat('clay2', '#a5563a', .7, bump=(12, .2, .008)), 60, par=e); j = K.empty('tj', (0, 0, .09), e); BW = S.bowl((0, 0, 0), .40, .26, '#c0694a', par=j); wt = BW['w']; ju = K.empty('jug', (1.25, 1.62, 1.38)); cl = S.mat('gzj', '#4f7fa0', .32, bump=(9, .12, .006), Coat_Weight=.4); K.lathe('jg', [(0, 0), (.15, 0), (.23, .12), (.24, .24), (.15, .40), (.10, .48), (.125, .57), (.105, .57), (.085, .48), (0, .47)], cl, 60, par=ju); S.merge('jh', [tube(bez((.10, 0, .50), (.32, 0, .50), (.32, 0, .22), (.22, 0, .16)), .024, 7)], cl, par=ju); S.stitches([(.243 * math.cos(q), .243 * math.sin(q), .20) for q in np.linspace(0, 6.283, 40)], 'linen', .09, .45, .008, lift=(0, 0, 0), par=ju)
    for s_ in (): q = K.empty('je', (s_ * .085, -.205, .30), ju); q.rotation_euler = (0, 0, US + s_ * .35); K.lathe('jb', [(0, .030), (.030, .022), (.046, .003), (.044, -.02)], S.bead, 24, par=q, rot=RX); K.lathe('jk', [(0, .008), (.010, .005), (.013, 0)], S.spark, 12, par=q, loc=(.024, -.012, .018), rot=RX)
    jm = S.merge('jm', [egg((0, -.232, .165), (.030, .014, .036))], S.mat('gum', '#7c2418', .7), par=ju); show(jm, False); ru = K.empty('rug', (1.25, .55, .13)); a = np.linspace(0, 15, 160); S.merge('rl', [tube(np.stack([0 * a + x, .010 * a * np.cos(a), .010 * a * np.sin(a)], 1), .012, 5) for x in np.linspace(-.62, .62, 2)], '#8a5a4a', par=ru); K.lathe('rb', [(0, -.62), (.128, -.62), (.135, -.60), (.135, .60), (.128, .62), (0, .62)], S.felt('coral'), 50, par=ru, rot=(0, math.pi / 2, 0)); S.merge('rs', [tube([(x, .140 * math.cos(q), .140 * math.sin(q)) for q in np.linspace(0, 6.283, 30)], .012, 5) for x in (-.5, -.4, .4, .5)], 'gold', par=ru); S.merge('fr', [tube([(s * .62, .135 * math.cos(q), .135 * math.sin(q)), (s * .73, .15 * math.cos(q), .13 * math.sin(q) - .02)], .008, 4) for s in (-1, 1) for q in np.linspace(0, 6.283, 14)], 'linen', par=ru); dr = S.drop(1.0); LA = S.lamp((.62, 1.0, 0), .60, 1., 30); BR = BW['R']
    def bowl(t, x, y, tip=0., a=0., g=.006, lv=1.):
        """tip: leans towards the angle a (radians on the floor); the water stays level, as water does"""
        e.location = (x, y, 0); j.rotation_mode = 'XYZ'; import mathutils; M = mathutils.Matrix.Rotation(a, 3, 'Z') @ mathutils.Matrix.Rotation(tip, 3, 'Y') @ mathutils.Matrix.Rotation(-a, 3, 'Z'); j.rotation_euler = M.to_euler(); X, Y = BW['X'] * BR, BW['Y']; px, py = X * np.cos(Y), X * np.sin(Y); s = px * math.cos(a) + py * math.sin(a); Z = .19 * lv + math.tan(tip) * s + g * np.sin(BW['X'] * 14 - t * 9) * (1 - .4 * BW['X']); wt.data.vertices.foreach_set('co', np.stack([px, py, Z], -1).reshape(-1).astype(np.float32)); wt.data.update()
    def base(t): ct.at(0, -40); ct.e.scale = (.80,) * 3; ct.pose(t); bowl(t, 0, -.55, g=.003); dr.location = (0, -40, 0); ju.location = (1.25, 1.62, 1.38); ju.rotation_euler = (0, 0, 0); jm.scale = (1, 1, 1); ru.location = (1.25, .55, .14); ru.rotation_euler = (0, 0, .25); dl.data.energy = 110
    return dict(S=S, ct=ct, bowl=bowl, base=base, ju=ju, jm=jm, dr=dr, ru=ru, dl=dl)
def _f(T, t, u, L): T['bowl'](t, 0, -.75, g=.004); T['ct'].at(0, .10 + .05 * u, -.32 + .24 * ease(.08, .35, u), US); T['ct'].pose(t, yaw=.15 * math.sin(t * 1.2), pit=-.18, say=1. if .4 < u < .56 else 0, ear=-.1)
V(640, 'wp', ((0, -3.2, .70), (0, 0, .62)), ((0, -2.5, .62), (0, 0, .55)), focus=(0, -.2, .5), secs=3., step=2, f=_f)
def _f(T, t, u, L): T['bowl'](t, 0, -.75, g=.005); q = ease(.35, .7, u); T['ct'].at(0, .55 - .30 * q, 0, US); T['ct'].pose(t, lean=.55 * q, pit=-.2, ear=.1)
V(641, 'wp', ((.02, -2.4, 2.75), (0, -.35, .10)), ((.02, -2.1, 2.45), (0, -.38, .10)), focus=(0, -.7, .2), secs=2.2, f=_f)
def _f(T, t, u, L): T['bowl'](t, .15, -.75); T['ct'].at(-.62, -.05, 0, US + .45); T['ct'].pose(t, yaw=.45 * ease(.2, .5, u) - .1, pit=-.2 * ease(.2, .5, u) + .45 * bump(u, .6, .4), ear=-.2)
V(642, 'wp', ((.15, -4.0, 1.05), (.05, 0, .95)), ((.1, -3.5, .95), (.0, 0, .86)), focus=(-.2, -.2, .5), secs=1.8, f=_f)
def _f(T, t, u, L): T['bowl'](t, -.32, -.75); T['ru'].location = (.48, -.42 + .02 * math.sin(t), .14); T['ru'].rotation_euler = (0, 0, .15)
V(643, 'wp', ((-.1, -3.4, 1.0), (.1, 0, .85)), ((.25, -3.0, .85), (.15, 0, .74)), focus=(.1, -.6, .2), secs=2.8, f=_f)
def _paw(n):
    def f(T, t, u, L): T['bowl'](t, 0, -1.02); q = out(.25, .5, u); T['ct'].at(-.02, -.12 - .10 * n - .06 * q, 0, US); T['ct'].pose(t, yaw=.12 * math.sin(t * 1.1), pit=-.15, ear=-.1, paw=((.7 * bump(u, .2, .35) if n == 1 else 0), (.7 * bump(u, .2, .35) if n == 0 else 0)), lean=.10 * n)
    return f
V(644, 'wp', ((.45, -2.7, .42), (.0, -.2, .50)), ((.40, -2.5, .40), (.0, -.2, .48)), focus=(0, -.4, .3), secs=1.6, step=2, f=_paw(0))
V(645, 'wp', ((-.45, -2.7, .42), (.0, -.2, .50)), ((-.40, -2.5, .40), (.0, -.2, .48)), focus=(0, -.4, .3), secs=1.8, step=2, f=_paw(1))
def _drink(T, t, lap=1., k=1.): T['ct'].at(0, -.22, 0, US); T['ct'].pose(t, lean=.70 * k, pit=-.12 * k, lap=lap, ear=.1, shut=0)
def _f(T, t, u, L): T['bowl'](t, 0, -1.02, g=.004); _drink(T, t, 0, ease(.2, .7, u))
V(646, 'wp', ((.62, -2.7, .72), (.0, -.4, .50)), ((.55, -2.3, .66), (.0, -.5, .44)), focus=(0, -.7, .4), secs=1.8, step=2, f=_f)
def _f(T, t, u, L): T['bowl'](t, 0, -1.02, g=.012); _drink(T, t)
V(647, 'wp', ((.70, -2.4, .66), (.0, -.5, .42)), ((.62, -2.15, .60), (.0, -.6, .38)), focus=(0, -.7, .35), secs=2., step=2, f=_f)
def _f(T, t, u, L):
    T['bowl'](t, 0, -1.02, g=.012 * (1 - ease(.2, .5, u))); q = ease(.12, .22, u); T['ct'].at(0, -.22 + .10 * q, 0, US); T['ct'].pose(1.0, lean=.70 * (1 - q), pit=.05 * q, yaw=-.5 * ease(.5, .62, u), ear=-.75 * q, swish=.1); T['dl'].data.energy = 110 - 80 * ease(.1, .3, u); w = (u - .62) / .25; T['dr'].location = (.0, -.60, .72 - .45 * max(0, w) ** 2 * 1.4) if .25 < u < .88 else (0, -40, 0)
V(648, 'wp', ((.05, -2.9, .85), (0, -.2, .75)), ((.03, -2.5, .85), (0, -.2, .74)), focus=(0, -.4, .6), secs=2., step=2, f=_f)
def _f(T, t, u, L): T['bowl'](t, .05, -1.05); T['dl'].data.energy = 30; T['ct'].at(.0, .15, -.03, US); q = ease(.1, .4, u); T['ct'].pose(t, yaw=-.55 + 1.1 * ease(.45, .7, u), pit=.12, ear=-1.1, lean=.22 * q, swish=.2)
V(649, 'wp', ((.0, -3.6, 1.15), (0, 0, .92)), ((.0, -3.2, 1.25), (0, 0, .82)), focus=(0, -.1, .6), secs=2.6, f=_f)
def _tip(a, b_):
    def f(T, t, u, L): k = mix(a, b_, ease(.25, .8, u)); T['bowl'](t, -.42, -.75, k, 0., .005 + .008 * bump(u, .3, .5)); T['ct'].at(.62, -.75, 0, math.pi); T['ct'].pose(t, yaw=.35 * (1 - ease(.4, .7, u)) + .15, pit=-.20 * ease(.3, .7, u), ear=-.6 * (1 - ease(.3, .6, u)), lean=.35 * ease(.55, .95, u) + (.2 if a else 0))
    return f
V(650, 'wp', ((.05, -4.0, .62), (.08, -.6, .66)), ((.05, -3.6, .60), (.08, -.6, .62)), focus=(0, -.8, .4), secs=2.2, step=2, f=_tip(0, .16))
V(651, 'wp', ((.0, -3.3, .55), (.0, -.6, .52)), ((-.05, -2.9, .52), (-.02, -.6, .48)), focus=(0, -.8, .3), secs=2.8, step=2, f=_tip(.16, .34))
def _f(T, t, u, L): T['bowl'](t, -.42, -.75, .34, 0., .012); T['ct'].at(.50, -.75, 0, math.pi); T['ct'].pose(t, yaw=.05, lean=.85, pit=-.15, lap=1., shut=1 if u > .5 else 0)
V(652, 'wp', ((.0, -3.1, .60), (.05, -.6, .50)), ((.05, -2.7, .58), (.05, -.6, .46)), focus=(0, -.8, .3), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): q = (t * .8) % 1; T['ju'].rotation_euler = (0, 0, -.9); T['dr'].location = (1.09, 1.53, 1.93 - .62 * q * q) if q < .92 else (0, -40, 0)
V(653, 'wp', ((.7, -1.9, 1.65), (1.12, 1.6, 1.78)), ((1.0, -.9, 1.65), (1.22, 1.6, 1.72)), focus=(1.25, 1.5, 1.6), secs=2.4, f=_f)
def _f(T, t, u, L): T['bowl'](t, -.35, -.95); T['ct'].at(.12, -.10, 0, US); T['ct'].pose(t, yaw=-.1 + .2 * u, pit=.32, ear=.1, tilt=.18)
V(654, 'wp', ((.2, -3.0, .95), (.08, 0, .86)), ((.15, -2.7, .9), (.08, 0, .82)), focus=(0, -.2, .7), secs=1.6, f=_f)
def _f(T, t, u, L): T['bowl'](t, -.35, -.95); T['ct'].at(.10, -.10, 0, US); T['ct'].pose(t, yaw=.30 * ease(.1, .4, u), pit=.38, ear=.2, tilt=-.20 * ease(.1, .4, u), say=1. if .3 < u < .6 else 0)
V(655, 'wp', ((.1, -2.1, .95), (.08, 0, .84)), ((.08, -1.95, .93), (.08, 0, .83)), focus=(0, -.2, .8), secs=1., step=2, f=_f)
def _f(T, t, u, L): T['bowl'](t, .52, -.55); T['ct'].at(-.18, -.12, 0, US + .15); T['ct'].pose(t, yaw=.1 * math.sin(t), pit=.10, ear=.1)
V(656, 'wp', ((-.1, -4.3, 1.1), (.0, 0, 1.05)), ((-.05, -3.7, 1.0), (.0, 0, .95)), focus=(0, -.2, .6), secs=3.4, f=_f)
def _f(T, t, u, L): T['bowl'](t, .62, -.35); k = .5 + .5 * math.sin(t * 5); T['ct'].at(-.05, -.15, 0, US + .1); T['ct'].pose(t, yaw=.28, pit=-.30 - .10 * k, tilt=-.15, paw=(1.5 + .25 * k, 0), lap=1., shut=1, ear=.1)
V(657, 'wp', ((.05, -3.0, .85), (0, 0, .78)), ((.03, -2.6, .82), (0, 0, .76)), focus=(0, -.3, .6), secs=2., step=2, f=_f)
def _round(T, t, a, x, y, R, face_=1): T['ct'].at(x + R * math.cos(a), y + R * math.sin(a), .035 * abs(math.sin(t * 7)), a + math.pi / 2); T['ct'].pose(t, yaw=.35, pit=.08, paw=(.35 * max(0, math.sin(t * 7)), .35 * max(0, -math.sin(t * 7))), lean=.10, curl=.05)
def _f(T, t, u, L): T['bowl'](t, 0, -.45); _round(T, t, -2.4 + 6.4 * u, 0, -.45, .98)
V(658, 'wp', ((0, -4.4, 1.55), (0, -.2, .85)), ((0, -4.1, 1.45), (0, -.2, .82)), focus=(0, -.6, .5), secs=4., step=2, f=_f)
@stage
def ch(b, K):
    S = Box(b, K); S.light('room', (0, 0, .7)); S.room('#d9b9a4', win=(-1.45, 1.9), rug=('teal', 'linen'), rugat=(0, -.25, 1.45), dots='#f0dccb', paper='sprigs', dotz=3.2, floor=('#b98f68', '#a07750')); ct = kitten(S, 3); g = rabbit(S, k=0); tb = S.table((-.70, .10, 0), 1.0, .8, .80, round_=True); S.cup((-.85, .05, .80), 'coral', 1.3); S.lamp((-.55, .30, .80), .5, 1., 14); BW = S.bowl((0, -.95, 0), .30, .17, '#4f7fa0'); w = BW['w']; cu = S.cushion((.30, .05, 0), 'gold', 1.2); ju = K.empty('jug'); K.lathe('jg', [(0, 0), (.09, 0), (.13, .08), (.125, .18), (.08, .28), (.095, .33), (.08, .33), (.065, .28), (0, .27)], S.mat('gzj', '#e8d8b8', .32, Coat_Weight=.4), 50, par=ju); S.merge('jh', [tube(bez((-.06, 0, .30), (-.19, 0, .29), (-.19, 0, .12), (-.12, 0, .10)), .014, 6)], S.mat('gzj', '#e8d8b8', .32), par=ju); st = K.lathe('str', [(0, 0), (.022, 0), (.016, .5), (0, .5)], S.water(), 20)
    def water(t, k, g_=.005): show(w, k > .02); w.location = (0, 0, -.10 * (1 - k)); w.scale = (.62 + .38 * k, .62 + .38 * k, 1); S.ripple(BW, t, g_)
    def base(t): ct.at(0, -40); ct.e.scale = (.62,) * 3; ct.pose(t); g.at(.48, .0, 0, US - .1).stand().look().wave().ears().face(.8, 0, t); g.breathe(t); water(t, 0); BW['e'].location = (0, -40, 0); cu.location = (0, -40, 0); ju.location = (0, -40, 0); st.location = (0, -40, 0); tb.location = (-.70, .10, 0)
    return dict(S=S, ct=ct, g=g, bw=BW['e'], water=water, cu=cu, ju=ju, st=st, base=base)
def _f(T, t, u, L):
    if u < .45: a = -2.6 + 3.6 * (u / .45); x, y, R = -.70, .10, .60
    else: a = math.pi + 6.2 * ((u - .45) / .55); x, y, R = .48, .0, .52
    _round(T, t, a, x, y, R); T['g'].look(-.5 + .9 * ease(.45, .8, u), -.35)
V(659, 'ch', ((0, -4.4, 1.2), (-.05, 0, 1.12)), ((.1, -4.0, 1.15), (.05, 0, 1.05)), secs=2.8, step=2, f=_f)
def _lap(T, t, sh=1.): g = T['g'].at(.05, .12, .16, US).sit(1); g.wave(.75, .75, -.05, -.05).look(.08, -.42).face(1, 0, t); T['cu'].location = (.05, .15, 0); T['ct'].e.scale = (.46,) * 3; T['ct'].at(.05, -.44, .20, US + .2); T['ct'].pose(t, shut=sh, pit=-.05, ear=.1, curl=.24, swish=.3); return g
def _f(T, t, u, L):
    _lap(T, t, 1 if u > .75 else 0)
    if u < .5: q = u / .5; _round(T, t, -2.8 + 2.6 * q, .05, -.10, .80); T['ct'].e.scale = (.46,) * 3; T['g'].look(-.4 + .9 * q, -.35)
    else: q = ease(.5, .64, u); T['ct'].e.location = (mix(.80, .05, q), mix(-.25, -.44, q), .20 * q + .35 * math.sin(math.pi * q))
V(660, 'ch', ((.05, -3.9, 1.1), (.05, 0, 1.02)), ((.05, -3.3, 1.0), (.05, 0, .88)), secs=3., step=2, f=_f)
def _f(T, t, u, L): _round(T, t, -2.2 + 3.4 * u, .10, .0, .62); T['g'].at(.10, .0, 0, US + .05).look(-.4 + .8 * u, -.40)
V(661, 'ch', ((.05, -3.9, 1.05), (.05, 0, .98)), ((.05, -3.5, .98), (.05, 0, .92)), secs=2.2, step=2, f=_f)
def _f(T, t, u, L): T['bw'].location = (0, -.80, 0); T['ct'].at(0, -.20, 0, US); q = ease(.45, .62, u); T['ct'].pose(t, lean=.45 * (1 - q), pit=mix(-.25, .38, q), ear=-.3 * q); T['g'].at(0, -40)
V(662, 'ch', ((0.34, -2.6, 1.45), (0.34, -.45, .42)), ((0.34, -2.4, 1.30), (0.34, -.45, .44)), focus=(0, -.6, .3), secs=2.8, f=_f)
def _f(T, t, u, L): T['bw'].location = (-.25, -.80, 0); T['water'](t, ease(.05, .35, u), .010); q = 1 - ease(.32, .45, u); g = T['g'].at(.72, -.55, 0, math.pi + .2).look(-.05, -.35).face(1, 0, t); g.wave(.3, .3 + 1.1 * q, 0, -.1); T['ju'].location = (mix(.40, .18, q), -.72, mix(.30, .52, q)); T['ju'].rotation_euler = (0, -1.45 * q, 0); T['st'].location = (-.13, -.72, .10) if u < .33 else (0, -40, 0); T['ju'].location = T['ju'].location if u < .45 else (0, -40, 0); k = ease(.4, .55, u); T['ct'].at(-.55, -.32, 0, US + .5); T['ct'].pose(t, lean=.65 * k, pit=-.1, lap=1. if u > .55 else 0, shut=1 if u > .5 else 0, ear=.1)
V(663, 'ch', ((.05, -3.7, 1.0), (.05, 0, .98)), ((.0, -3.2, .9), (.0, 0, .84)), secs=3.4, step=2, f=_f)
