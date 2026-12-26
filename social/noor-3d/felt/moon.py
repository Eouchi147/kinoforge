# Looking for the moon (numbers 510 to 529): the rabbit family on the roof of a toy town at dusk.
@stage
def mn(b, K):
    S = Box(b, K); S.light('night', (0, 0, .9)); S.fill.data.energy = 230; S.fill.data.color = lin('#ffd9b8')[:3]; S.rim.data.energy = 90; K.world('#6a78b0', .75); S.sky('dusk', hills=True, y=19, hc=('#6b7f5a', '#58705f', '#4a6468'), low=-7.); K.box('vall', (60, 24, .1), S.felt('#4a5a44'), 0, loc=(0, 13.5, -3.5)); [show(e, False) for e, *_ in S.st]; r = np.random.default_rng(4); K.box('roof', (12, 6.2, .3), S.felt('#c98f6a'), .02, loc=(0, -1.4, -.15)); S.merge('till', [tube([(-6, y, .004), (6, y, .004)], .012, 4) for y in np.arange(-4.2, 1.7, .55)] + [tube([(x + .3 * (j % 2), y, .004), (x + .3 * (j % 2), y + .55, .004)], .012, 4) for j, y in enumerate(np.arange(-4.2, 1.5, .55)) for x in np.arange(-5, 5.1, .9)], '#a8704f'); K.box('par', (12, .26, .62), S.felt('#e3c79a'), .05, loc=(0, 1.75, .31)); S.stitches([(x, 1.60, .50) for x in np.linspace(-5, 5, 40)], 'linen', .14, .4, .014, lift=(0, 0, 0)); T_ = S.town(6.5, -3.4, 3, (5, 6, 6)); [q['lit'](i, 1. if r.random() < .6 else 0) for q in T_ for i in range(q['n'])]
    who = dict(girl=rabbit(S, k=0), boy=rabbit(S, '#b98a5e', dress='teal', who='boy', k=1), papa=rabbit(S, '#a97a4e', dress='#4f7fa0', who='papa', k=2), mama=rabbit(S, '#d9b088', dress='coral', who='mama', k=3), gran=rabbit(S, '#cfc3b2', dress='plum', who='gran', k=4), gpa=rabbit(S, '#c4b7a4', dress='olive', who='grandpa', k=5)); SZ = dict(girl=1., boy=.72, papa=1.35, mama=1.22, gran=1.12, gpa=1.2)
    S.shelf; lp = S.lamp((-1.75, 1.72, .62), .6, 1., 55); po = K.empty('pole', (1.15, 4.2, -3.4)); S.merge('pl', [tube([(0, 0, 0), (0, 0, 5.6)], .06, 8), tube(bez((0, 0, 5.5), (0, -.05, 5.95), (-.35, -.05, 5.9), (-.42, -.05, 5.62)), .04, 8)], 'dark', par=po); gm = S.mat('globe', '#fff4d6', .6, emit=2.4); K.lathe('gb', [(.24 * math.sin(a), .24 * math.cos(a)) for a in np.linspace(0, math.pi, 24)], gm, 40, par=po, loc=(-.42, -.05, 5.38)); cw = K.empty('rcl', (0, 9, 6)); S.merge('rc', [p for q in ball(r, 9) for p in tuftball(r, q * (.38, .2, .34), (.48, .36, .46))], '#e9e2ee', par=cw); S.merge('rct', [tube([(0, 0, .5), (0, 0, 20)], .012, 4)], '#7f93ad', par=cw); mo = S.moon((1.3, 13, 7.4), .95, .93, 3.2); m2 = S.moon((1.3, 13, 7.4), .95, .93, 3.2)
    K.box('hatch', (1.0, .9, .02), S.felt('#3a2a22'), 0, loc=(.12, .25, .006)); [K.box('hr', q, S.wood('#8a5a34'), .02, loc=l) for q, l in (((1.16, .08, .07), (.12, -.22, .03)), ((1.16, .08, .07), (.12, .72, .03)), ((.08, 1.0, .07), (-.42, .25, .03)), ((.08, 1.0, .07), (.66, .25, .03)))]; bx = K.empty('box'); K.box('bxb', (.62, .62, .62), S.wood('#a8693a'), .03, par=bx, loc=(0, 0, .31))
    # thirty little flags in three rows of ten
    fl = K.empty('flags', (0, 1.2, 0)); F = []; cs = ('coral', 'gold', 'teal')
    for j in range(3):
        zz = 2.55 - .52 * j; S.merge('str', [tube([(x, 0, zz - .10 * (1 - (x / 1.45) ** 2)) for x in np.linspace(-1.45, 1.45, 24)], .010, 5)], 'linen', par=fl)
        for i in range(10): x = -1.26 + .28 * i; F.append(K.flat('flg', [[(-.095, 0), (.095, 0), (0, -.27)]], .014, .004, S.felt(cs[j]), par=fl, loc=(x, 0, zz - .10 * (1 - (x / 1.45) ** 2)), rot=(math.pi / 2, 0, 0)))
    [S.merge('fp', [rod([(s * 1.48, 0, 0), (s * 1.48, 0, 2.75)], .035)], S.wood('#8a5a34'), par=fl) for s in (-1, 1)]
    ln = K.empty('line', (0, .9, 0)); S.merge('lr', [tube([(x, 0, 1.92 - .10 * (1 - (x / 2.2) ** 2)) for x in np.linspace(-2.2, 2.2, 24)], .012, 5)], 'linen', par=ln); G = [S.glove(c, .92) for c in ('coral', 'coral', 'gold', 'gold', 'teal', 'teal')]; [setattr(q['e'], 'parent', ln) for q in G]; [S.merge('peg', [brick((.03, .05, .10), (0, 0, .02))], S.wood('#e0b878'), smooth=False, par=q['e']) for q in G]
    def base(t):
        [p.at(0, -30 - i).stand().look().wave().ears().face(.6, 0, t).breathe(t) for i, p in enumerate(who.values())]; [setattr(p.e, 'scale', (SZ[n],) * 3) for n, p in who.items()]; cw.location = (0, -40, 6); mo.location = (0, -40, 7); m2.location = (0, -40, 7); fl.location = (0, -40, 0); ln.location = (0, -40, 0); po.location = (1.15, -40, -3.4); bx.location = (0, -40, 0); [q['thumb'](0) for q in G]; [show(o, True) for o in F]; lp['e'].location = (-1.75, 1.72, .62)
        for i, q in enumerate(G): q['e'].location = (-1.02 + .40 * i + .08 * (i // 2 - 1), 0, 1.86 - .03 * abs(i - 2.5) * 0); q['e'].scale = ((.92 if i % 2 == 0 else -.92), .92, .92); q['e'].rotation_euler = (.05 * math.sin(t * 1.6 + i), 0, 0)
    return dict(S=S, w=who, base=base, mo=mo, m2=m2, cw=cw, po=po, fl=fl, F=F, ln=ln, G=G, lp=lp, bx=bx)
def _fam(T, t, P, yaw=0.):
    for i, (n, x, y, a, pit) in enumerate(P): T['w'][n].at(x, y, 0, a).look(yaw + .25 * math.sin(t * 1.3 + i * 1.9), pit).face(.6, 0, t)
def _f(T, t, u, L): _fam(T, t, (('girl', -.42, -.2, US + .5, .35), ('boy', .48, -.35, US - .5, .4))); T['w']['girl'].wave(.2, 2.0, .1, .0).face(.5, 0, t, .5 if u < .6 else None)
V(510, 'mn', ((.1, -3.3, .85), (0, 0, 1.18)), ((0, -3.0, .8), (0, 0, 1.12)), secs=1.6, f=_f)
def _all(T, t, pit=.35): _fam(T, t, (('papa', -1.05, .75, US + .9, pit), ('mama', .95, .80, US - 1.0, pit), ('gran', -.15, .95, US + .2, pit), ('girl', -.72, -.35, US + .7, pit + .1), ('boy', .30, -.55, US - .3, pit + .15), ('gpa', 1.35, -.15, US - .8, pit)))
def _f(T, t, u, L): _all(T, t); [T['w'][n].wave(*a) for n, a in dict(papa=(2.1, .2, .1, .1), mama=(.2, 2.0, .1, .1), girl=(1.9, .2, .5, .1), boy=(.2, 2.2, .1, .4), gran=(2.2, .2, -.1, .1)).items()]
V(511, 'mn', ((.1, -5.6, 1.6), (.1, 0, 1.75)), ((.1, -4.9, 1.45), (.1, 0, 1.62)), secs=4., f=_f)
def _pt(T, t, u, n='boy', a=.0): p = T['w'][n].at(-.62, -.35, 0, math.pi / 2 - .45 + a); p.look(.0, .45).wave(.1, 1.9 * (1 - ease(.5, .65, u)), .1, .0).face(.6, 0, t); return p
def _f(T, t, u, L): _pt(T, t, u, 'girl'); T['po'].location = (1.05, 4.2, -3.4)
V(512, 'mn', ((.0, -3.4, .8), (.15, 1, 1.42)), ((.1, -2.9, .85), (.3, 2, 1.75)), focus=(.6, 4.0, 2.), secs=2.8, f=_f)
def _f(T, t, u, L): p = _pt(T, t, u, 'boy'); T['cw'].location = (mix(1.6, .75, ease(0, .9, u)), 9, 4.3); T['cw'].rotation_euler = (0, 0, .1 * math.sin(t))
V(513, 'mn', ((.0, -3.4, .7), (.15, 1, 1.42)), ((.1, -3.0, .75), (.25, 2, 1.72)), focus=(.6, 6.0, 2.5), secs=2.8, f=_f)
def _f(T, t, u, L): p = T['w']['gpa']; q = ease(.52, .72, u); up = ease(.0, .3, u); p.at(.12, .2, -.95 + .75 * up + .20 * q, math.pi / 2 + math.pi * q + 0).look(0, -.35 * (1 - q)).face(.9, 0, t, .4 if u > .75 else None).ears(-.9 * (1 - q)); T['w']['girl'].at(-.95, -.15, 0, US + 1.2).look(.2, .15).face(.5 + .5 * q, 0, t)
V(514, 'mn', ((.1, -2.9, 1.25), (.05, 0, 1.52)), ((.1, -2.9, 1.2), (.05, 0, 1.45)), focus=(.1, 0, 1.4), secs=3., step=2, f=_f)
def _flags(T, n): T['fl'].location = (0, 1.2, 0); [show(o, i < n) for i, o in enumerate(T['F'])]
def _f(T, t, u, L): _flags(T, int(30 * ease(.18, .92, u))); T['mo'].location = (-1.55 * 3.2, 13, 8.2); T['mo'].scale = (1, 1, 1); q = ease(.72, .92, u); T['m2'].location = (4.6, 13, 8.2 + 4 * (1 - q))
V(515, 'mn', ((0, -4.6, 1.3), (0, 1.2, 2.30)), ((0, -4.4, 1.3), (0, 1.2, 2.30)), focus=(0, 1.2, 2.), secs=6.4, f=_f)
def _f(T, t, u, L): T['mo'].location = (.4, 13, 6.6); q = ease(.1, .6, u); T['cw'].location = (mix(3.4, .25, q), 9, 4.75); T['cw'].scale = (1.5, 1, 1.2); _fam(T, t, (('girl', -.75, -.2, math.pi / 2 - .5, .4), ('boy', .65, -.3, math.pi / 2 + .4, .45)))
V(516, 'mn', ((0, -3.9, .9), (0, 1, 1.62)), ((0, -3.7, .9), (.05, 1, 1.68)), focus=(.2, 7, 4.), secs=1.8, f=_f)
def _f(T, t, u, L): k = out(.35, .55, u); _flags(T, 30 if u > .35 else 29); o = T['F'][29]; o.scale = (max(.01, k) * (1 + .5 * bump(u, .4, .25)),) * 3 if u > .35 else (1, 1, 1)
V(517, 'mn', ((.6, -3.0, 1.35), (.45, 1.2, 1.75)), ((.8, -2.0, 1.45), (.7, 1.2, 1.72)), focus=(1.2, 1.2, 1.5), secs=2.8, step=2, f=_f)
def _gl(T, t, u, k=(9, 9, 9), a=0.):
    T['ln'].location = (0, .2, 0)
    for i, q in enumerate(T['G']): j = i // 2; h = out(k[j], k[j] + .12, u) if k[j] >= 0 else 1.; q['e'].location.z = 1.86 + .12 * bump(u, k[j], .16) if k[j] >= 0 else 1.86; q['e'].rotation_euler = (.05 * math.sin(t * 1.6 + i) + .45 * bump(u, k[j], .22) * (k[j] >= 0), 0, 0)
    T['G'][5]['thumb'](a)
def _f(T, t, u, L): _gl(T, t, u, (.30, .40, .78), ease(.55, .72, u))
V(518, 'mn', ((0, -3.6, 1.35), (0, .2, 1.75)), ((0, -2.8, 1.35), (0, .2, 1.68)), focus=(0, .2, 1.6), secs=5., step=2, f=_f)
def _f(T, t, u, L): _flags(T, 29 if u < .6 else 30); o = T['F'][29]; o.scale = (1 + .5 * bump(u, .6, .2),) * 3
V(519, 'mn', ((0, -3.7, 1.3), (0, 1.2, 2.25)), ((0, -3.4, 1.35), (0, 1.2, 2.22)), focus=(0, 1.2, 2.), secs=3., step=2, f=_f)
def _f(T, t, u, L): _gl(T, t, u, (-1, -1, -1), .5 + .5 * math.cos(t * 5.2))
V(520, 'mn', ((.75, -1.9, 1.5), (.70, .2, 1.66)), ((.95, -1.4, 1.5), (.88, .2, 1.62)), focus=(1.0, .2, 1.55), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): _fam(T, t, (('gran', -.95, .45, math.pi / 2 - .2, .35), ('papa', .05, .75, math.pi / 2 + .1, .35), ('mama', .98, .55, math.pi / 2 + .3, .35), ('girl', -.45, -.35, math.pi / 2 - .3, .45), ('boy', .42, -.45, math.pi / 2 + .1, .5)))
V(521, 'mn', ((0, -4.7, 1.2), (0, 1, 1.85)), ((0, -4.4, 1.2), (0, 1, 1.9)), secs=2.6, f=_f)
def _f(T, t, u, L): p = T['w']['boy'].at(0, -.55, 0, US + .35); q = ease(.35, .55, u); p.look(.15, .3).wave(.2, 2.35 * q, .1, .05).face(.4 + .6 * q, 0, t, .5 if .5 < u < .8 else None); T['w']['girl'].at(-.95, .35, 0, US + .8).look(.3, .1).face(.5, 0, t); T['w']['gpa'].at(1.05, .55, 0, US - .7).look(-.1, -.05).face(.5, 0, t)
V(522, 'mn', ((.1, -3.0, .75), (0, 0, 1.05)), ((0, -2.5, .72), (0, 0, .98)), focus=(0, -.6, .7), secs=2.6, f=_f)
def _f(T, t, u, L): T['mo'].location = (.35, 13, 6.4); T['mo'].rotation_euler = (0, .02 * math.sin(t), .10 * math.sin(t * .8))
V(523, 'mn', ((0, -1.5, 2.7), (.15, 5, 4.05)), ((.15, .6, 3.3), (.25, 6, 4.45)), stop=0, secs=3.2, f=_f)
def _f(T, t, u, L):
    T['mo'].location = (-2.6, 13, 8.6); h = abs(math.sin(t * 7)); W = T['w']
    for n, x, y, a in (('papa', -.72, .55, US + .9), ('boy', -.30, .05, US + 2.2), ('mama', .52, .60, US - .8), ('girl', .22, .02, US - 2.0), ('gran', 1.32, .15, US - .9), ('gpa', -1.35, .10, US + .9)): p = W[n].at(x, y, 0, a); p.wave(1.5, 1.5, -.15, -.15).look(0, .1).face(1, 1 if n in ('mama', 'gran') else 0, t); p.b.location.z += .06 * h
V(524, 'mn', ((0, -4.6, 1.3), (0, 0, 1.62)), ((0, -4.2, 1.2), (0, 0, 1.52)), secs=2.8, step=2, f=_f)
def _f(T, t, u, L): g = T['w']['gpa'].at(.10, .05, 0, US + .1).sit(1); g.look(.05, -.15).face(1, 1 if .4 < u < .8 else 0, t); q = ease(.15, .45, u); T['bx'].location = (-.72, .02, 0); b_ = T['w']['boy'].at(-.62, -.02, .62, .05); b_.e.rotation_euler = (0, .62 * q, .05); b_.look(0, -.15 * q).face(.9, 1 if q > .8 else 0, t).wave(1.2 * q, 1.2 * q); K_ = T['S'].K; T['w']['mama'].at(1.05, .65, 0, US - .7).look(-.1, .0).face(.9, 0, t)
V(525, 'mn', ((0, -3.6, 1.35), (0, 0, 1.45)), ((0, -3.0, 1.35), (0, 0, 1.42)), secs=2.2, f=_f)
@stage
def mw(b, K):
    S = Box(b, K); S.light('night', (0, 0, .9)); S.fill.data.energy = 170; S.fill.data.color = lin('#ffcf9a')[:3]; K.world('#5d6ea8', .6); K.flat('wl', [[(-4, -.2), (4, -.2), (4, 6), (-4, 6)], [(-.85, 1.15), (-.85, 2.9), (.85, 2.9), (.85, 1.15)]], .2, 0, S.felt('#8f7f9f'), loc=(0, .6, 0), rot=(math.pi / 2, 0, 0)); fr = S.felt('linen'); [K.box('fr', q, fr, .03, loc=l) for q, l in (((1.95, .16, .14), (0, .50, 2.94)), ((2.15, .42, .14), (0, .42, 1.10)), ((.14, .16, 1.9), (-.90, .50, 2.02)), ((.14, .16, 1.9), (.90, .50, 2.02)))]; S.sky('night', hills=True, y=17, hc=('#6b7f5a', '#58705f', '#4a6468')); T_ = S.town(7., -1.8, 5, (5, 6)); [q['lit'](i, 1. if (i + j) % 3 else 0) for j, q in enumerate(T_) for i in range(q['n'])]; mo = S.moon((.35, 13, 6.5), .9, .72, 2.6); g = rabbit(S, k=0); S.lamp((.62, .40, 1.17), .5, 1., 14)
    X, Y = np.meshgrid(np.linspace(-.30, .30, 24), np.linspace(0, 2.6, 40)); [S.cloth('cur', s * (1.32 - .22 * np.sin(Y * 1.2 * 1)) + X * 1.1, .38 + .05 * np.sin(X * 34), 3.25 - Y, 'coral', .02) for s in (-1, 1)]; K.box('rod', (3.4, .05, .05), S.wood(), .02, loc=(0, .36, 3.27)); K.box('chest', (1.6, .7, .62), S.wood('#a8693a'), .03, loc=(-.1, .0, .31))
    def base(t): g.at(-.12, .02, .62, math.pi / 2 - .15).look(.15 * math.sin(t), .35).face(.8, 0, t).ears(.1 * math.sin(t * 2)); S.drift(t)
    return dict(S=S, base=base, g=g, mo=mo)
V(526, 'mw', ((.1, -3.6, 1.6), (0, .5, 2.05)), ((.05, -2.6, 1.7), (0, .5, 2.15)), focus=(0, .3, 1.7), secs=4.)
