# The day they had a race (numbers 570 to 589): told from where the camels stand. The runners are never shown; the camels' heads follow them as if at a tennis match.
@stage
def rc(b, K):
    S = Box(b, K); S.light('day', (0, 0, 1.2)); du = lambda X, Y: .32 * np.sin(X * .55 + .8) * np.clip((Y - 1.5) / 4, 0, 1) + 1.15 * np.exp(-((Y - 8.5 - .5 * np.sin(X * .3)) / 2.2) ** 2) + .02 * np.sin(X * 3 + Y * 2); S.sky('day', hills=True, y=20, hc=('#dcb87c', '#cfa268', '#c0905c')); S.sandy(du); C = [camel(S, i, ('#c9a06a', '#d6b483', '#b58a58', '#e2cba4')[i], load=(2, 3, 1, 2)[i], cloth=(('coral', 'gold'), ('teal', 'linen'), ('plum', 'gold'), ('gold', 'coral'))[i]) for i in range(4)]; tiny = [camel(S, 10 + i, ('#c9a06a', '#d6b483', '#b58a58')[i % 3], load=1) for i in range(3)]; r = np.random.default_rng(3); pf = [S.puff(.11, '#ecd9ae', i) for i in range(9)]; mo = S.moon((0, 19, 9), 1.0, .30, 1.4); k_ = S.sunp
    def base(t): [c.at(0, -40 - 3 * i) for i, c in enumerate(C + tiny)]; [(setattr(c.e, 'scale', (.62,) * 3), c.nod(0, 0, 0, 0, .35), [setattr(j, 'rotation_euler', (0, 0, 0)) for j, _ in c.leg], setattr(c.b, 'location', (0, 0, c.r0[id(c.b)][2])), c.face(.4, 0, t)) for i, c in enumerate(C + tiny)]; [setattr(o, 'location', (0, -40, 0)) for o in pf]; S.drift(t); k_.location = (0, -60, 9.5); mo.location = (0, -60, 9)
    def swish(c, t): c.tail.rotation_euler = (.35 * math.sin(t * 2.2 + c.k), 0, 0)
    def row(t, x0=0., y0=.6, go=1., gap=1.55, a=0., n=4, sp=.0):
        for i, c in enumerate(C[:n]): c.at(x0 - gap * i * math.cos(a) + sp * t, y0 - gap * i * math.sin(a), 0, a); c.walk(t + i * .6, go, 4.2, .38, .05); swish(c, t); c.nod(0, .05 * math.sin(t * 4.2 + i), .06 * math.sin(t * 4.2 + i + 1), 0, .4)
        return C
    def crowd(t):
        """side by side, looking at us"""
        for i, (c, x, y) in enumerate(zip(C, (-.95, .10, 1.15, .62), (.55, .15, .60, 1.9))): c.at(x, y, 0, US); swish(c, t)
        return C
    def puffs(t, x, on=1., d=1., y=-1.5):
        for i, o in enumerate(pf): q = (t * 2.2 + i / len(pf)) % 1; o.location = (x - d * (.15 + 1.5 * q + .1 * i % .3), y + .05 * math.sin(i * 5), .07 + .22 * q); o.scale = ((.35 + .9 * q) * on * (1 - q ** 3) + .001,) * 3
    return dict(S=S, C=C, tiny=tiny, row=row, crowd=crowd, puffs=puffs, base=base, mo=mo, sun=k_, du=du)
def _f(T, t, u, L): T['row'](t, 2.4, -.6, 1., 1.75, 0., 4, .35)
V(570, 'rc', ((0, -3.3, .45), (0, 0, .92)), ((.25, -3.3, .45), (.25, 0, .92)), focus=(0, -.6, .5), secs=3., step=2, f=_f)
def _f(T, t, u, L): C = T['row'](t, 1.25, .2, 1., 1.7, 0., 4, .12); q = ease(.45, .62, u); C[0].nod(-1.25 * q, .05, -.05, -.30 * q, .30); C[0].face(.5, 0, t); C[0].f['open'].hide_render = True; C[0].h.rotation_euler = (.10 * math.sin(t * 7) * q, .0, -.3 * q)
V(571, 'rc', ((-.4, -4.4, 1.2), (0, 0, 1.45)), ((.55, -4.0, 1.3), (.6, 0, 1.50)), secs=4.4, f=_f)
def _away(T, t, u, y0, y1, a=math.pi / 2, gap=1.35):
    for i, c in enumerate(T['C']): y = mix(y0, y1, u) - gap * i; x = -.25 + .28 * math.sin(i * 2.1) + .05 * y; c.at(x, y, float(T['du'](A([[x]]), A([[y]]))[0, 0]), a - .1); c.walk(t + i * .6, 1., 4.2, .38, .05); c.tail.rotation_euler = (.5 * math.sin(t * 3.2 + i), 0, 0); c.nod(0, .04 * math.sin(t * 4 + i), 0, 0, .4)
def _f(T, t, u, L): _away(T, t, u, 2.6, 5.2)
V(572, 'rc', ((.5, -4.6, 1.25), (.1, 2, 1.45)), ((.4, -4.2, 1.35), (.1, 2, 1.55)), secs=6., f=_f)
def _far(T, t, u):
    for i, c in enumerate(T['C']): x = mix(-.6, 1.0, u) - .95 * i; y = 8.2; c.at(x, y, float(T['du'](A([[x]]), A([[y]]))[0, 0]), 0.); c.e.scale = (.34,) * 3; c.walk(t + i * .6, 1., 4.2, .38, .05)
def _f(T, t, u, L): _far(T, t, u)
V(573, 'rc', ((0, -4.4, 1.0), (0, 4, 2.0)), ((0, -4.2, 1.0), (.1, 4, 2.0)), stop=0, secs=1.8, f=_f)
def _f(T, t, u, L):
    C = T['crowd'](t); q = ease(.35, .55, u)
    for i, c in enumerate(C): c.nod(0, -.02, -.06 - .08 * q, (0, .5, -.4, .3)[i] * (1 - q), .45 - .35 * q); c.face(.35, 0, t); [setattr(j, 'rotation_euler', (-s * .5 * q, 0, 0)) for j, s in c.ear]
V(574, 'rc', ((.1, -4.4, 1.3), (.1, 0, 1.62)), ((.1, -3.9, 1.3), (.1, 0, 1.58)), secs=2.8, f=_f)
def _f(T, t, u, L): C = T['crowd'](t); q = ease(.12, .3, u); C[1].nod(.0, -.02, -.10, 0, .5 - .85 * q); C[1].face(.0, 0, 9.1, .55 * q if u > .2 else None); C[0].nod(.35, 0, -.1, .3, .1); C[2].nod(-.35, 0, -.1, -.3, .1); [c.face(.3, 0, t) for c in (C[0], C[2])]
V(575, 'rc', ((.1, -3.0, 1.45), (.1, 0, 1.62)), ((.1, -2.5, 1.45), (.1, 0, 1.60)), secs=2., f=_f)
def _watch(T, t, u, d, end=.75):
    """d = 1: they run from the left to the right"""
    C = T['crowd'](t); w = ease(.28, end, u); y = d * mix(-.75, .75, w)
    for i, c in enumerate(C): z = d * mix(-.75, .75, ease(.28 + .015 * i, end + .015 * i, u)); c.nod(z * .75, -.02, -.12, z * .75, .05); c.face(.6, 0, t); c.b.location.z = c.r0[id(c.b)][2] + .03 * abs(math.sin(t * 9 + i)) * (.28 < u < end)
    T['puffs'](t, d * mix(-3.4, 3.4, w), 1. if .28 < u < end + .1 else 0, d); return C
def _f(T, t, u, L): _watch(T, t, u, 1)
V(576, 'rc', ((.1, -4.5, 1.25), (.1, 0, 1.52)), ((.1, -4.3, 1.25), (.1, 0, 1.52)), secs=4.4, step=2, f=_f)
def _f(T, t, u, L):
    C = T['crowd'](t); q = ease(.45, .58, u)
    for i, c in enumerate(C): c.nod(.45 * (1 - q), -.02, -.05 + .10 * q * math.sin(t * 9 + i), .5 * (1 - q), .15); c.face(.4 + .6 * q, 0, t, .5 if .5 < u < .8 and i != 3 else None)
V(577, 'rc', ((.1, -4.0, 1.3), (.1, 0, 1.58)), ((.1, -3.5, 1.3), (.1, 0, 1.55)), secs=2., step=2, f=_f)
def _f(T, t, u, L): C = T['crowd'](t); C[1].nod(.25 * math.sin(t * 1.2), 0, -.05, .2, .45); C[1].h.rotation_euler = (.10 * math.sin(t * 7), 0, .2); C[1].face(.3, 0, t); [c.nod((-.3, 0, .3, 0)[i], 0, -.05, 0, .4) for i, c in enumerate(C) if i != 1]
V(578, 'rc', ((.4, -3.4, 1.4), (.2, 0, 1.6)), ((.25, -3.0, 1.4), (.15, 0, 1.58)), secs=1.8, f=_f)
def _f(T, t, u, L): k = u * 3; q = k % 1; day = int(k) % 2 == 0; x, z = mix(-9, 9, q), 4.5 + 9 * math.sin(math.pi * q); T['sun'].location = (x, 23, z) if day else (0, -60, 0); T['mo'].location = (0, -60, 0) if day else (x, 19, z * .85); C = T['crowd'](t); [c.nod(.2 * math.sin(t + i), .0, -.05, .1, .55 + .35 * math.sin(t * 1.3 + i)) for i, c in enumerate(C)]; T['S'].sun.data.energy = 4.4 if day else 1.2
V(579, 'rc', ((0, -5.2, 1.2), (0, 2, 2.2)), ((0, -5.0, 1.2), (0, 2, 2.25)), secs=4.4, step=2, f=_f)
def _f(T, t, u, L): T['row'](t, -.35, -.3, 1., 1.75, math.pi, 4, -.35)
V(580, 'rc', ((.2, -3.9, .9), (0, 0, 1.32)), ((-.2, -3.9, .9), (-.3, 0, 1.32)), focus=(0, -.4, 1.), secs=3.4, step=2, f=_f)
def _f(T, t, u, L):
    C = T['crowd'](t); q = ease(.42, .55, u)
    for i, c in enumerate(C): c.at(*c.e.location[:2], 0, US + (1 - q) * (.9, -.7, .6, -.9)[i]); c.nod((.4, -.3, -.4, .2)[i] * (1 - q), 0, -.08, (.3, .4, -.3, .2)[i] * (1 - q), .45 - .45 * q); c.face(.4 + .5 * q, 0, t, .45 if q > .9 and i in (0, 2) else None); c.b.location.z = c.r0[id(c.b)][2] + .05 * q * abs(math.sin(t * 8 + i)); [setattr(j, 'rotation_euler', (-s * .5 * q, 0, 0)) for j, s in c.ear]
V(581, 'rc', ((.1, -4.6, 1.3), (.1, 0, 1.58)), ((.1, -4.0, 1.3), (.1, 0, 1.55)), secs=4.4, f=_f)
def _f(T, t, u, L): _watch(T, t, u, -1)
V(582, 'rc', ((.1, -4.5, 1.25), (.1, 0, 1.52)), ((.1, -4.3, 1.25), (.1, 0, 1.52)), secs=4.4, step=2, f=_f)
def _f(T, t, u, L):
    C = T['crowd'](t)
    for i, c in enumerate(C): c.nod(-.35, -.02, -.05 + .12 * math.sin(t * 9 + i), -.35, .1); c.face(1., 0, t, .5 if u > .3 and i != 3 else None)
V(583, 'rc', ((.1, -4.0, 1.3), (.05, 0, 1.58)), ((.1, -3.6, 1.3), (.0, 0, 1.55)), secs=1.8, step=2, f=_f)
def _f(T, t, u, L):
    C = T['crowd'](t); q = ease(.15, .4, u)
    for i, c in enumerate(C): c.nod((.25, -.1, -.25, .15)[i], -.02, -.05 + .07 * q * math.sin(t * 8 + i * 1.3), (.2, .3, -.3, -.2)[i], .3); c.face(.4 + .6 * q, 1 if q > .8 and i in (0, 2) else 0, t, .4 if q > .5 and i in (1, 3) else None)
V(584, 'rc', ((0, -4.4, 1.35), (0, 0, 1.55)), ((0, -3.7, 1.4), (0, 0, 1.55)), secs=3., f=_f)
@stage
def rh(b, K):
    S = Box(b, K); S.light('eve', (0, 0, .8)); S.sky('eve', y=17); S.meadow(tufts=[(-2.6, 1.2, 6, 1.), (2.7, 1.0, 7, 1.1)], flowers=[(-2.2, .9, .8), (2.3, 1.6, .85, '#f2b98a')], n=280000); g = rabbit(S, k=0); pa = rabbit(S, '#a97a4e', dress='#4f7fa0', who='papa', k=2); h = S.house((1.45, 2.2, 0), 1.9, 1.3, 2.1, '#e3c79a', ((-.55, 1.35), (.55, 1.35)), 0.); [h['lit'](i, 1.) for i in range(2)]; rb = S.merge('rib', [tube([(x, -.62 + .0 * x, .72 - .10 * (1 - (x / 1.0) ** 2)) for x in np.linspace(-1., 1., 24)], .022, 6)], 'coral')
    def base(t): g.at(0, -20).stand().look().wave().ears().face(1, 0, t); pa.at(0, -22).stand().look().wave().ears().face(.9, 0, t); pa.e.scale = (1.35,) * 3; S.drift(t); S.wind(t); rb.location = (0, -30, 0)
    return dict(S=S, g=g, pa=pa, base=base, rb=rb)
def _f(T, t, u, L): x = mix(-1.35, .55, u); T['g'].at(x + .35, -.75, 0, .10 + US * .25).step(t, 1.2, 15., .16).wave(1.4 + .7 * math.sin(t * 15), 1.4 - .7 * math.sin(t * 15), .1, .1).look(-.35, .1).face(1, 0, t, .5 if u < .5 else None).ears(-.4 + .2 * math.sin(t * 15)); T['pa'].at(x - .55, -.05, 0, .10 + US * .25).step(t + .1, 1.1, 12., .14).wave(1.3 + .6 * math.sin(t * 12), 1.3 - .6 * math.sin(t * 12), .1, .1).look(-.4, -.1).face(.8, 0, t)
V(585, 'rh', ((-.4, -4.3, .85), (-.2, 0, 1.32)), ((.3, -4.3, .85), (.35, 0, 1.32)), secs=3., step=2, f=_f)
def _f(T, t, u, L): p = T['pa'].at(.62, -.05, 0, US - .35); p.b.location.z += .06 * abs(math.sin(t * 7)) * (u < .4); p.wave(2.3 * (1 - ease(.35, .5, u)), 2.3 * (1 - ease(.35, .5, u)), .3, .3).look(-.3 * ease(.4, .55, u), -.3 * ease(.4, .55, u)).face(1, 1 if u < .3 else 0, t); g = T['g'].at(-.42, -.65, 0, US + .30).sit(1); g.look(.15 + .4 * ease(.45, .6, u), .12 * ease(.5, .7, u)).face(.1 + .9 * ease(.62, .8, u), 0, t).ears(-.7 + .9 * ease(.62, .75, u)).wave(.3, .3 + 1.7 * ease(.72, .85, u), .1, .05)
V(586, 'rh', ((.05, -4.2, .9), (.1, 0, 1.32)), ((.05, -3.6, .85), (.08, 0, 1.2)), secs=4.4, step=2, f=_f)
