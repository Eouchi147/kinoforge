# Who turns on the stars? (numbers 530 to 549): a toy town whose windows go on one by one, a girl, Grandpa, one little lantern, and then the sky.
@stage
def st(b, K):
    S = Box(b, K); S.light('night', (0, 0, .8)); S.fill.data.energy = 230; S.fill.data.color = lin('#c9d0f0')[:3]; S.rim.data.energy = 90; K.world('#5470b4', .85); S.sky('night', hills=True, y=21, hc=('#5f7a5a', '#4e6a60', '#40605f'), low=-8.); K.box('vall', (60, 24, .1), S.felt('#46583f'), 0, loc=(0, 17, -3.75)); big = [e for e, *_ in S.st]; land = lambda X, Y: -.17 * np.maximum(0, Y - 1.2) ** 1.55 - .02 * X * X * (Y > -9) * .3; S.meadow(land, c=('#5f7a45', '#75904f'), base='#4a5f35', tufts=[(-2.4, .9, 6, 1.0), (2.3, 1.1, 7, 1.1)], flowers=[(-2.0, .2, .8, '#cdd3ea'), (2.0, .5, .8, '#cdd3ea')], n=260000, y=(-4.4, 6)); H_ = S.town(8.6, -3.6, 7, (5, 6, 5)); S.soft('loaf', [egg((0, 0, 0), (.10, .055, .045))], '#c98a4a', (300, .01, 1.2, .002), .014, 3, par=H_[3]['e'], loc=(-.31, -.62, .86)); tl = K.area((-1, 4.5, 2.5), (0, 9, -2.4), 3, 120, '#ffd9b0'); tl.visible_camera = False; W = [(q, i) for q in H_ for i in range(q['n'])]; r = np.random.default_rng(6); od = list(r.permutation(len(W))); g = rabbit(S, k=0); gp = rabbit(S, '#c4b7a4', dress='olive', who='grandpa', k=5); ct = kitten(S, 3); lp = S.lamp((0, 0, 0), .62, 1., 60)
    m1 = S.mat('st1', '#fff3cf', .8, emit=3.2); n = 520; az, el = r.uniform(-.95, .95, n), r.uniform(.10, 1.35, n); P = np.stack([np.sin(az) * np.cos(el), np.cos(az) * np.cos(el), np.sin(el)], 1) * 40; k = r.uniform(.05, .16, n) ; tiny = [S.merge('tiny', [egg(p, (q,) * 3) for p, q in zip(P[i::4], k[i::4])], m1) for i in range(4)]; [setattr(o, 'visible_shadow', False) for o in tiny]; S.tiny = [(o, P[i::4], np.array([v.co for v in o.data.vertices], np.float32)) for i, o in enumerate(tiny)]
    ru = S.quilt((-.85, .85), (-.55, .55), 40, 26, 6, 4, ('coral', 'gold', 'plum', 'teal')); ld = K.empty('ladder', (0, 0, 0)); w = S.wood('#e0b878'); S.merge('ldr', [rod([(x, 0, 0), (x, 0, 15)], .030) for x in (-.22, .22)] + [rod([(-.22, 0, .2 + .36 * i), (.22, 0, .2 + .36 * i)], .022) for i in range(41)], w, par=ld); sl = K.empty('short', (0, 0, 0)); S.merge('sldr', [rod([(x, 0, 0), (x, 0, 3.2)], .030) for x in (-.22, .22)] + [rod([(-.22, 0, .2 + .36 * i), (.22, 0, .2 + .36 * i)], .022) for i in range(9)], w, par=sl)
    for i, c in enumerate([o for o in S.D.objects if o.name.startswith('cth')]): pass
    def lights(k): [q['lit'](i, 1. if od[j] < k * len(W) - .01 else 0) for j, (q, i) in enumerate(W)]
    def stars(a, b_=0.):
        """a: how many of the big ones hang there; b_: how much of the sky is full"""
        [show(e, i < a) for i, e in enumerate(big)]; [show(o, b_ > (i + .5) / 4) for i, o in enumerate(tiny)]; p = m1.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = 3.2 * (.4 + .6 * b_)
    def lamp(x, y, z, on=1.): lp['e'].location = (x, y, z); lp['p'].data.energy = 60 * on; lp['f'].hide_render = on < .1; lp['gl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .05 + .2 * on
    def base(t): g.at(0, -11).stand().look().wave().ears().face(.6, 0, t); g.breathe(t); gp.at(0, -12).stand().look().wave().ears().face(.7, 0, t); gp.e.scale = (1.2,) * 3; gp.breathe(t); ct.at(0, -13); ct.e.scale = (.62,) * 3; ct.pose(t); lamp(0, -14, 0); ru['o'].location = (0, -15, 0); ld.location = sl.location = (0, -30, 0); ld.rotation_euler = (0, 0, 0); lights(1); stars(0); S.drift(t); S.wind(t); S.fill.data.energy = 230
    return dict(S=S, g=g, gp=gp, ct=ct, lamp=lamp, ru=ru, ld=ld, sl=sl, lights=lights, stars=stars, base=base, H=H_, one=lambda i, on: W[i][0]['lit'](W[i][1], on), W=W)
def _f(T, t, u, L): T['lights'](0); T['H'][2]['lit'](0, 1. if u > .22 else 0)
V(530, 'st', ((-.3, 4.4, -.6), (-.2, 9, -1.45)), ((-.2, 5.0, -.9), (-.15, 9, -1.65)), focus=(0, 8.0, -2.4), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['lights'](0); T['H'][2]['lit'](0, 1.); T['H'][3]['lit'](0, 1. if u > .22 else 0)
V(531, 'st', ((.9, 4.6, -.7), (1.3, 9, -1.5)), ((1.1, 5.0, -.9), (1.45, 9, -1.65)), focus=(1.6, 8.0, -2.4), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['lights'](.05 + .95 * ease(.02, .75, u))
V(532, 'st', ((0, 3.6, .2), (0, 9, -.95)), ((0, 1.4, 1.0), (0, 9, -.45)), focus=(0, 9, -2), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['g'].at(-.15, -.55, 0, math.pi / 2 - .35 - 1.6 * ease(.55, .8, u) * 0).look(-.1, .5).face(.5, 0, t).wave(.2, .2)
V(533, 'st', ((0, -3.9, 1.0), (0, 1, 1.55)), ((0, -3.7, 1.0), (0, 1, 1.95)), focus=(0, -.4, 1.), secs=2.2, f=_f)
def _f(T, t, u, L):
    R_ = T['ru']; q = bump(u, .16, .36) if .16 < u < .52 else 0; X, Y = R_['X'], R_['Y']; s = np.clip((X + .85) / 1.7, 0, 1); R_['put']((X - .35 * q * (1 - s) ** 2 * 0, Y, .035 + .85 * q * np.clip((X - .1) / .75, 0, 1) ** 1.6 + .008 * np.sin(X * 13))); R_['o'].location = (-.05, -.70, .06); g = T['g'].at(1.02, -.35, 0, math.pi + .45); g.look(-.05, -.35 + .2 * ease(.5, .6, u)).face(.4, 0, t).wave(1.4 * (q > .05), 1.4 * (q > .05), .1, .1); h = bump(u, .66, .22) if u > .66 else 0; T['ct'].at(-.42, -.75, .10 + .42 * h, US + .25); T['ct'].pose(t, ear=-.7 * h, paw=(.8 * h, .8 * h), say=1. if .72 < u < .9 else 0, yaw=.5 * ease(.05, .2, u)); T['lamp'](-1.25, -.35, 0)
V(534, 'st', ((.1, -3.5, .95), (0, 0, 1.08)), ((.05, -3.2, .9), (0, 0, 1.02)), focus=(0, -.7, .5), secs=4.4, step=2, f=_f)
def _f(T, t, u, L): h = .35 + sum(k * (ease(a, a + .10, u) + .09 * bump(u, a + .12, .07)) for a, k in ((.10, .85), (.34, .95), (.58, 1.05))); T['ld'].location = (0, .6, h - 15); T['ld'].rotation_euler = (0, 0, 0); T['g'].at(-.66, -.20, 0, US + .7).look(.35, .10 + .45 * u).face(.8, 0, t, .4 if u > .6 else None).wave(.4 + 1.2 * ease(.5, .7, u), .4 + 1.2 * ease(.5, .7, u), .2, .2)
V(535, 'st', ((.15, -4.6, 1.2), (.1, .6, 1.72)), ((.10, -4.3, 1.2), (.05, .6, 1.74)), focus=(0, .6, 1.4), step=2, secs=3., f=_f)
def _f(T, t, u, L): q = ease(.05, .95, u) ** 1.6; T['sl'].location = (0, .6, 0); T['sl'].rotation_euler = (-.10, 1.45 * q, 0); T['g'].at(-.55, -.45, 0, US + .5 - .4 * u).look(.45 * q, .30 * (1 - q)).face(.05, 0, t, .6).wave(1.8, 1.8, .4, .4).ears(.9)
V(536, 'st', ((.1, -4.0, 1.1), (.1, 0, 1.45)), ((.1, -3.8, 1.1), (.1, 0, 1.40)), focus=(-.3, -.3, 1.), secs=1.5, step=2, f=_f)
def _f(T, t, u, L): x = mix(-.9, .25, u); a = .15; p = T['gp'].at(x + .62, .05, 0, a).step(t, 1, 5.5, .06); p.look(-.75, -.12).face(.9, 0, t).wave(.2, .8, .1, .1); g = T['g'].at(x - .55, -.10, 0, a).step(t + .2, 1, 7.); g.look(-.1, .25).face(.8, 0, t).wave(.2, .95 + .1 * math.sin(t * 5), .1, .35); T['lamp'](x - .05, -.62, .22 + .03 * math.sin(t * 5))
V(537, 'st', ((-.4, -4.0, .95), (-.2, 0, 1.30)), ((.2, -4.0, .95), (.25, 0, 1.32)), focus=(0, -.1, 1.), secs=3.6, step=2, f=_f)
def _pr(T, t, pit=.42, lamp=1.): T['gp'].at(.52, .15, 0, math.pi / 2 + .35).sit(1).look(.12, pit).face(.7, 0, t); T['g'].at(-.48, .0, 0, math.pi / 2 - .35).sit(1).look(-.1, pit).face(.7, 0, t); T['lamp'](.02, -.55, .02, lamp)
def _f(T, t, u, L): _pr(T, t); T['stars'](1 + (u > .60) if u > .30 else 0)
V(538, 'st', ((0, -4.2, .9), (0, 2, 2.4)), ((0, -4.0, .9), (0, 2, 2.45)), focus=(0, 0, 1.), secs=3.4, f=_f)
def _f(T, t, u, L): q = 1 - ease(.40, .50, u); _pr(T, t, .1 + .3 * (u > .6), q); T['g'].at(-.40, -.25, 0, US + 1.0).sit(1).look(.35, -.35).face(.3, 0, t, .5 if .34 < u < .5 else None); T['stars'](2); T['S'].fill.data.energy = 230 - 140 * (1 - q)
V(539, 'st', ((.0, -3.0, .85), (0, 0, 1.02)), ((0, -3.1, .9), (0, 0, 1.12)), focus=(0, -.4, .6), secs=4.6, step=2, f=_f)
def _f(T, t, u, L): _pr(T, t, .5, 0); T['stars'](int(2 + 24 * ease(.0, .6, u)), ease(.05, .75, u)); T['S'].fill.data.energy = 100
V(540, 'st', ((0, -3.8, .8), (0, 2, 2.6)), ((0, -4.0, .8), (0, 2, 3.1)), stop=0, secs=2.6, step=2, f=_f)
def _full(T, e=130): T['stars'](26, 1.); T['S'].fill.data.energy = e
def _f(T, t, u, L): _pr(T, t, .2, 0); _full(T, 170); T['gp'].at(.55, -.05, 0, US - .55).sit(1).look(-.25, .1).face(.8, 0, t, .3 + .3 * abs(math.sin(t * 6)) if u < .6 else None).wave(.2, .2); T['g'].at(-.52, -.2, 0, US + .65).sit(1).look(.3, .2 + .1 * u).face(.7, 0, t, .5 if u > .78 else None)
V(541, 'st', ((0, -3.9, 1.0), (0, 0, 1.45)), ((0, -3.5, .95), (0, 0, 1.38)), secs=5.4, f=_f)
def _f(T, t, u, L): _pr(T, t, .45, 0); _full(T); T['g'].look(-.7 * ease(.3, .6, u), .35)
V(543, 'st', ((.1, -3.3, .75), (0, 1, 1.75)), ((0, -3.5, .75), (0, 1, 1.95)), focus=(0, 0, .9), secs=1.6, f=_f)
def _f(T, t, u, L): _full(T); _pr(T, t, .5, 0)
V(544, 'st', ((0, -3.6, .75), (0, 2, 2.6)), ((0, -3.6, .75), (0, 2, 3.9)), stop=0, secs=3.4, f=_f)
def _f(T, t, u, L): _full(T)
V(545, 'st', ((0, -3.6, .75), (0, 2, 4.0)), ((0, -3.6, .75), (.1, 2, 4.5)), stop=0, secs=12, step=6, words=.42, f=_f)
def _f(T, t, u, L): _pr(T, t, .5, 0); _full(T, 140)
V(546, 'st', ((0, -2.9, .85), (0, 1, 1.65)), ((0, -4.4, 1.0), (0, 2, 3.0)), stop=0, secs=4.6, f=_f)
@stage
def sd(b, K):
    S = Box(b, K); S.light('day', (0, 0, .7)); S.sky('day'); S.meadow(tufts=[(-2.3, 1., 6, 1.), (2.4, .8, 7, 1.1)], flowers=[(-1.9, .5, .8), (2.0, 1.4, .85, '#f2b98a'), (-2.6, 2.2, .9, '#f2b98a')], n=280000); g = rabbit(S, k=0); gp = rabbit(S, '#c4b7a4', dress='olive', who='grandpa', k=5); ru = S.quilt((-1.1, 1.1), (-.7, .7), 40, 26, 6, 4, ('coral', 'gold', 'linen', 'teal')); ru['put'](.09 + .02 * np.sin(ru['X'] * 7)); ru['o'].location = (0, -.55, 0); S.bowl((0, -.75, .10), .24, .13, '#d9694a', water=False); S.merge('fru', [egg((x, y, .22), (.07, .07, .065)) for x, y in ((-.08, -.78), (.07, -.72), (.0, -.84))], 'gold'); S.cup((.38, -.95, .10), 'teal', 1.4); S.cup((-.36, -.98, .10), 'gold', 1.4)
    pm = K.mat('pale', '#fff9e6', .9, emit=1.0, Alpha=.0); an = np.arange(10) * math.pi / 5 + math.pi / 2; R0 = np.where(np.arange(10) % 2, .42, .95); r = np.random.default_rng(2)
    for i in range(16): k = r.uniform(.3, .5); K.flat('ps', [list(zip(R0 * k * np.cos(an), R0 * k * np.sin(an)))], .02, 0, pm, loc=(-7.5 + 15 * ((i * .618) % 1), 21, r.uniform(8.2, 11.6)), rot=(math.pi / 2, 0, 0)).visible_shadow = False
    def base(t): g.at(-.72, -.15, .08, US + .6).stand().sit(1).look(.2, .25).face(.7, 0, t).wave(.9, .5); gp.at(.72, -.05, .08, US - .6).stand().sit(1).look(-.2, .15).face(.9, 0, t).wave(.2, .2); gp.e.scale = (1.2,) * 3; S.drift(t); S.wind(t)
    return dict(S=S, g=g, gp=gp, base=base, pm=pm)
def _f(T, t, u, L): T['pm'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .75 * ease(.35, .6, u) * (1 - ease(.78, .97, u)); T['g'].look(.1, .25 + .2 * ease(.2, .4, u)); T['gp'].wave(.2, 2.1 * ease(.3, .5, u), .1, .1).face(.9, 0, t, .3 + .3 * abs(math.sin(t * 6)) if u < .8 else None)
V(542, 'sd', ((0, -4.2, 1.1), (0, 0, 1.55)), ((0, -4.0, 1.1), (0, 0, 1.62)), secs=4.4, f=_f)
