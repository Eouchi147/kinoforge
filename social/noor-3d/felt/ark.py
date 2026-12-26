# Wait for the snails! (numbers 200 to 229): a girl plays the story of the ship on a blue rug. No person of the story is shown: only her toys, her boat and the water, which is cloth.
@stage
def rk(b, K):
    S = Box(b, K); S.light('room', (0, 0, .8)); S.room('#e2d2b0', win=(-1.85, 1.9), rug=('#4f82a6', '#d5e2e2'), rugat=(0, -.1, 2.1), dots='#d98a6a', floor=('#c9a878', '#b58f5f')); g = rabbit(S, k=0); br = rabbit(S, '#b98a5e', dress='teal', who='boy', k=1); sh = S.ship(); S.shelf((1.95, 1.85, 1.75)); S.lamp((1.95, 1.80, 1.78), .5, 1., 14); two = lambda f, k_: [f(S, i) for i in (0, 1)]; Z = dict(lion=(two(lion, 0), .52), duck=([chick(S, i, 'linen' if i else '#7f9a5a', duck=True) for i in (0, 1)], .75), snail=([snail(S, i, ('coral', 'plum')[i]) for i in (0, 1)], .34), ele=([elephant(S, i, ('#8fa3b3', '#a9b8c2')[i]) for i in (0, 1)], .72), chick=([chick(S, 2 + i) for i in (0, 1)], .62), donkey=(two(donkey, 0), .50), camel=([camel(S, i, cloth=(('coral', 'gold'), ('teal', 'linen'))[i]) for i in (0, 1)], .36)); K_ = 2.
    sea = S.sheet((-7, 7), (-4.5, 1.98), 150, 80, '#4f86aa', 0); r = np.random.default_rng(5); foam = S.merge('foam', [tube([(x - .13, y, 0), (x, y, .015), (x + .13, y, 0)], .017, 5) for x, y in zip(r.uniform(-3.4, 3.4, 60), r.uniform(-3.8, 1.8, 60))], 'linen'); fp = np.array([v.co for v in foam.data.vertices]); D = [S.drop(1.6) for _ in range(46)]; dp = [(r.uniform(-2.6, 2.6), r.uniform(-1.6, 1.8), r.uniform(0, 1)) for _ in D]; [S.merge('dth', [tube([(0, 0, .08), (0, 0, 9)], .0035, 4)], 'linen', par=o) for o in D]; cl = []
    for i, (x, z) in enumerate(((-1.3, 3.35), (.2, 3.75), (1.55, 3.3))): e = K.empty('cl', (x, 1.1, z)); S.merge('clw', [p for j in range(5) for p in tuftball(r, ((j - 2) * .30, 0, .10 * math.sin(j * 1.3)), (.30, .24, .24))], '#7d8794', par=e); S.merge('clt', [tube([(0, 0, .2), (0, 0, 9)], .008, 4)], 'linen', par=e); cl.append((e, x, z))
    mt = S.soft('mount', [egg((0, 0, 0), (1.25, .95, .62)), egg((-.7, .1, 0), (.9, .7, .36)), egg((.8, .1, 0), (.9, .7, .33)), egg((0, -.35, 0), (1.0, .7, .42))], '#7f8f6a', (16000, .03, 1.4, .0035), .05, 6); ml = K.empty('mallet'); S.merge('mh', [rod([(0, 0, 0), (0, 0, .42)], .026)], S.wood('#a8693a'), par=ml); K.lathe('mhd', [(0, -.13), (.085, -.13), (.095, -.10), (.095, .10), (.085, .13), (0, .13)], S.wood(), 30, par=ml, loc=(0, 0, .46), rot=(0, math.pi / 2, 0))
    H_ = lambda x, y, t, a, sp: a * (.60 * np.sin(x * 1.25 - t * sp) + .28 * np.sin(x * 2.1 + y * 1.3 - t * sp * 1.4 + 1) + .22 * np.sin(y * 1.9 + t * sp * .8))
    def waves(t, z=0., a=.10, sp=1.6):
        for o in (sea['o'], foam): o.hide_render = False
        sea['put'](z + H_(sea['X'], sea['Y'], t, a, sp)); Q = fp.copy(); Q[:, 2] += z + .02 + H_(Q[:, 0], Q[:, 1], t, a, sp); foam.data.vertices.foreach_set('co', Q.reshape(-1).astype(np.float32)); foam.data.update()
    def float_(t, x, y, z, a, sp): d = .5; h = H_(np.array([x - d, x, x + d]), np.array([y] * 3), t, a, sp); sh['e'].location = (x, y, z - .20 + h[1]); sh['e'].rotation_euler = (.05 * math.sin(t * 1.3), -math.atan2(h[2] - h[0], 2 * d) * .8, 0)
    S.fall = D
    def rain(t, on=1., stop=0.):
        for o, (x, y, p) in zip(D, dp): show(o, on > p * .99); q = (p * 7 - t * .55 * (1 if not stop else 0)) % 1; o.location = (x, y, .15 + 5.0 * q if not stop else .8 + 4.2 * ((p * 7) % 1) + stop * 6)
    def clouds(k): [setattr(e, 'location', (x, 1.1, z + 3.5 * (1 - k))) for e, x, z in cl]
    def pair(n, x, y, z=0., a=0., gap=.36, up=0.):
        P, k = Z[n]; out_ = []
        for i, p in enumerate(P): p.at(x - gap * i * math.cos(a), y - gap * i * math.sin(a), z - up * gap * i, a); p.e.scale = (k,) * 3; out_.append(p)
        return out_
    def base(t):
        [p.at(0, 12 + i) for i, n in enumerate(Z) for p in Z[n][0]]; g.at(0, 11).stand().look().wave().ears().face(.7, 0, t); br.at(0, 11).stand().look().wave().ears().face(.7, 0, t); br.e.scale = (.78,) * 3; g.breathe(t); sh['build'](99); sh['ramp'](.47); sh['flag'](t); sh['e'].location = (-.1, .55, .02); sh['e'].rotation_euler = (0, 0, 0); [setattr(o, 'hide_render', True) for o in (sea['o'], foam)]; rain(t, 0); clouds(0); mt.hide_render = True; [setattr(c, 'hide_render', True) for c in S.D.objects if c.name.startswith('mounth')]; ml.location = (0, 12, 0)
    def hill(): mt.hide_render = False; [setattr(c, 'hide_render', False) for c in S.D.objects if c.name.startswith('mounth')]
    return dict(S=S, g=g, br=br, sh=sh, Z=Z, waves=waves, float=float_, rain=rain, clouds=clouds, pair=pair, base=base, hill=hill, ml=ml)
def _ramp(T, n, d, t, go=1.):
    """a pair on its way up the ramp: d is how far the first has come, 0 at the foot"""
    P = T['pair'](n, 0, 0); q = math.pi / 2
    for i, p in enumerate(P):
        s = d - .42 * i; z = max(0, min(1, s / 1.0)); p.e.location = (.07, -.90 + s * .9, .03 + .50 * z); p.e.rotation_euler = (0, -.45 * (0 < s < 1), q)
        if hasattr(p, 'crawl'): p.crawl(t + i)
        elif p.leg: p.walk(t + i * .3, go)
        if hasattr(p, 'eyes_'): p.eyes_(0, t); p.b.location.z = .20 + .05 * abs(math.sin(t * 11 + i)); p.b.rotation_euler = (.12 * math.sin(t * 11 + i), 0, 0)
        elif p.f: p.face(.7, 0, t)
    return P
def _f(T, t, u, L):
    P = T['pair']('lion', .25 + .35 * u, -1.05, 0, .25, .75)
    for i, p in enumerate(P): p.walk(t + i * .4, 1, 7).face(.7, 0, t, .9 if u > .5 and i == 0 else None).look(-1.0 + .3 * i, .05)
V(200, 'rk', ((.2, -3.7, .55), (.15, 0, .98)), ((.3, -3.3, .5), (.25, 0, .90)), secs=2.2, f=_f)
def _f(T, t, u, L):
    P = T['pair']('duck', .15 + .35 * u, -1.15, 0, .15, .55)
    for i, p in enumerate(P): p.eyes_(0, t); p.b.rotation_euler = (.16 * math.sin(t * 10 + i), 0, 0); p.h.rotation_euler = (0, -.35 * max(0, math.sin(t * 11 + i * 1.5)), -.8)
V(201, 'rk', ((.05, -3.0, .42), (.05, 0, .76)), ((.2, -2.7, .4), (.15, 0, .72)), secs=2.2, f=_f)
def _snails(T, t, x, y, a=0., k=None):
    P = T['pair']('snail', x, y, .01, a, .46)
    for p in P:
        if k: p.e.scale = (k,) * 3
        p.crawl(t)
    return P
def _f(T, t, u, L): _snails(T, t, -.95 + .06 * u, -1.75, .25)
V(202, 'rk', ((.0, -4.6, 1.5), (0, 0, .80)), ((-.15, -4.3, 1.4), (-.1, 0, .75)), focus=(-1, -1.75, .2), secs=1.8, f=_f)
def _f(T, t, u, L): _snails(T, t, .22 + .10 * u, -1.75, .1)
V(203, 'rk', ((.05, -3.35, .30), (.03, 0, .72)), ((.10, -3.05, .28), (.06, 0, .62)), secs=2.4, f=_f)
def _f(T, t, u, L): T['g'].at(1.25, -.10, 0, US - .9).sit(1).look(.1 + .5 * ease(.5, .7, u), -.12).face(.9, 0, t).wave(.9, .7 + .2 * math.sin(t * 2.5), .1, .1); P = _ramp(T, 'lion', .55 + .12 * u, t, 0); T['pair']('ele', -1.2, -.75, 0, .2, .85)
V(204, 'rk', ((.15, -4.3, 1.1), (.1, 0, 1.28)), ((.2, -3.7, 1.0), (.18, 0, 1.12)), secs=5., f=_f)
def _f(T, t, u, L): T['clouds'](ease(0, .7, u)); T['sh']['build'](0); T['g'].at(1.3, .1, 0, US - .8).look(.1, .65).face(.2, 0, t, .4).wave(.3, .3, .3, .3)
V(205, 'rk', ((.0, -4.4, .8), (0, 0, 1.75)), ((0, -4.1, .75), (0, 0, 1.75)), secs=3.6, f=_f)
def _nail(T, t, x, y=-.02, z=.62, f=9.): T['ml'].location = (x + .30, y, z); T['ml'].rotation_euler = (0, -1.0 - .75 * max(0, math.sin(t * f)), 0)
def _f(T, t, u, L): T['sh']['build'](int(1 + 4 * u)); T['g'].at(1.35, -.35, 0, math.pi - .35).look(-.1, -.15).face(.6, 0, t).wave(1.2, 1.0 + .5 * math.sin(t * 9), .1, .1); _nail(T, t, .72, -.32, .52)
V(206, 'rk', ((.3, -4.0, .95), (.2, 0, 1.12)), ((.2, -3.7, .9), (.2, 0, 1.05)), secs=2.2, f=_f)
def _f(T, t, u, L): T['sh']['build'](int(5 + 3 * u)); _nail(T, t, .25, -.42, .60, 11)
V(207, 'rk', ((-.55, -2.5, .85), (.05, 0, .72)), ((.35, -2.4, .85), (.05, 0, .70)), secs=2.2, step=2, f=_f)
def _f(T, t, u, L):
    T['sh']['build'](8); r = T['br'].at(.55, -1.15, 0, US + .35).look(-.1, .25 + .15 * math.sin(t * 11)).face(1, 1 if .3 < u < .75 else 0, t, .5 + .5 * abs(math.sin(t * 10))).wave(1.9, .5, .3, .5).ears(.5 * math.sin(t * 11)); r.b.location.z = .05 * abs(math.sin(t * 11)); g = T['g'].at(-1.15, -.2, 0, US + .8).look(.2, 0).face(.15, 0, t).wave(.3, .9, .1, .1)
V(208, 'rk', ((.2, -4.0, .95), (.1, 0, 1.15)), ((.3, -3.6, .9), (.2, 0, 1.05)), secs=3.0, step=2, f=_f)
def _f(T, t, u, L): T['sh']['build'](int(8 + 4.9 * u)); _nail(T, t, .6 - .5 * u, -.45, .72, 11) if u < .7 else None; T['g'].at(1.35, -.2, 0, US - .8).look(-.1, .1).face(.9, 0, t).wave(.9 * (u < .7) + 1.9 * (u >= .7), .9 * (u < .7) + 1.9 * (u >= .7), .2, .2)
V(209, 'rk', ((.1, -4.1, 1.0), (.15, 0, 1.25)), ((.1, -4.3, 1.1), (.1, 0, 1.3)), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): z = mix(-.22, .16, ease(.05, .9, u)); T['waves'](t, z, .07, 2.); T['sh']['ramp'](.47); T['sh']['e'].location.z = max(.02, z - .12)
V(210, 'rk', ((-.3, -3.8, .85), (0, 0, 1.0)), ((.2, -3.7, .9), (0, 0, 1.05)), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['waves'](t, .18, .08, 2.); T['clouds'](1); T['rain'](t, ease(0, .5, u)); T['float'](t, -.1, .45, .18, .08, 2.)
V(211, 'rk', ((.2, -4.5, .9), (0, 0, 1.65)), ((0, -4.3, .9), (0, 0, 1.6)), secs=2.6, step=2, f=_f)
def _f(T, t, u, L):
    _ramp(T, 'donkey', .35 + .8 * u, t)
    for n, x, y in (('ele', -.75, -1.35), ('camel', 1.45, -1.15), ('chick', .45, -1.75), ('duck', -.1, -2.0)):
        for i, p in enumerate(T['pair'](n, x + .22 * u * (1 if x < 0 else -1), y, 0, .5 if x < 0 else 2.6, .82 if n == 'ele' else .6 if n == 'camel' else .30)):
            if p.leg: p.walk(t + i, 1)
            if n == 'ele': p.face(.7, 0, t)
            if hasattr(p, 'eyes_'): p.eyes_(0, t); p.b.rotation_euler = (.14 * math.sin(t * 10 + i), 0, 0)
V(212, 'rk', ((.1, -5.0, 1.55), (.1, 0, 1.12)), ((.1, -4.6, 1.45), (.1, 0, 1.08)), secs=3.0, f=_f)
def _f(T, t, u, L):
    for i, p in enumerate(T['pair']('ele', -.05 + .5 * u, -1.0, 0, 0., 1.0)): p.e.scale = (1.0,) * 3; p.walk(t + i * .5, 1, 5.5, .6, .09).look(-1.1, .1).face(.8, 0, t).ears(.3 * math.sin(t * 5.5))
V(213, 'rk', ((.1, -3.0, .35), (.1, 0, .82)), ((.25, -2.9, .35), (.25, 0, .82)), secs=2.0, step=2, f=_f)
def _f(T, t, u, L):
    for n, x in (('chick', .35), ('duck', -.35)):
        for i, p in enumerate(T['pair'](n, x + .5 * u, -1.3, 0, 0., .33)): p.eyes_(0, t); p.b.location.z = .20 + .05 * abs(math.sin(t * 12 + i * 1.3)); p.b.rotation_euler = (.16 * math.sin(t * 12 + i), 0, 0); p.h.rotation_euler = (0, 0, -.6)
V(214, 'rk', ((.05, -2.7, .22), (.05, 0, .62)), ((.25, -2.6, .22), (.25, 0, .60)), secs=2.0, step=2, f=_f)
def _f(T, t, u, L): T['clouds'](0); T['sh']['ramp'](.47 - 1.9 * ease(.55, 1., u)); T['waves'](t, .04, .05, 2.); T['sh']['e'].location.z = .03
V(215, 'rk', ((.9, -3.0, .95), (.1, 0, 1.0)), ((.6, -2.5, .95), (.1, 0, .95)), secs=3.0, f=_f)
def _f(T, t, u, L): T['clouds'](1); T['rain'](t, .8); T['waves'](t, .30, .16, 2.2); T['sh']['ramp'](-1.45); T['float'](t, -.7 + 1.1 * u, .1, .30, .16, 2.2)
V(216, 'rk', ((-.2, -4.6, .95), (0, 0, 1.5)), ((.1, -4.3, .95), (.1, 0, 1.45)), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['clouds'](1); T['rain'](t, 1); T['waves'](t, .45, .46, 2.4); T['sh']['ramp'](-1.45); T['float'](t, .0, .0, .52, .46, 2.4)
V(217, 'rk', ((.0, -4.3, 1.1), (0, 0, 1.55)), ((.0, -4.1, 1.1), (0, 0, 1.5)), secs=5.2, step=2, f=_f)
def _f(T, t, u, L): q = ease(.25, .95, u); z = mix(.45, -.30, q); T['clouds'](1); T['rain'](t, .5 * (1 - q)); T['waves'](t, z - .06 * abs(math.sin(t * 5)) * (u > .3), .22 * (1 - q) + .03, 2.); T['hill'](); T['S'].D.objects['mount'].location = (0, .5, -.15); T['sh']['ramp'](-1.45); T['float'](t, 0, .45, max(z, .60), .22 * (1 - q), 2.)
V(218, 'rk', ((.0, -4.6, 1.2), (0, 0, 1.45)), ((.0, -4.5, 1.2), (0, 0, 1.35)), secs=3.4, step=2, f=_f)
def _onhill(T, z=.40): T['hill'](); T['S'].D.objects['mount'].location = (0, .5, -.15); T['sh']['e'].location = (0, .5, z); T['sh']['e'].rotation_euler = (0, .05, 0)
def _f(T, t, u, L): T['rain'](t, .5, .001 + ease(.35, .9, u)); T['clouds'](1 - ease(.4, 1, u)); T['waves'](t, -.25, .03, 1.); _onhill(T, .44); T['sh']['ramp'](-1.45)
V(219, 'rk', ((.0, -4.4, .9), (0, 0, 1.75)), ((.0, -4.3, .9), (0, 0, 1.72)), secs=1.8, f=_f)
def _f(T, t, u, L): q = ease(.05, .4, u); _onhill(T, .62 - .20 * q); T['sh']['ramp'](-1.45); T['sh']['e'].rotation_euler = (0, .05 + .07 * math.exp(-t * 2.2) * math.sin(t * 13) * (u > .3), 0)
V(220, 'rk', ((.6, -4.3, .7), (0, 0, 1.18)), ((.3, -3.9, .7), (0, 0, 1.12)), secs=2.6, f=_f)
def _down(T, n, d, t, x=.17):
    for i, p in enumerate(T['pair'](n, 0, 0)):
        s = d - .5 * i; z = max(0, min(1, s / 1.15)); p.e.location = (x, .0 - s * .98, max(.02, .98 - .96 * z)); p.e.rotation_euler = (0, .6 * (0 < s < 1.1), US)
        if p.leg: p.walk(t + i, 1)
        if p.f and 'm' in p.f: p.face(.9, 0, t)
        if hasattr(p, 'eyes_'): p.eyes_(0, t); p.b.rotation_euler = (.15 * math.sin(t * 11 + i), 0, 0)
def _f(T, t, u, L): _onhill(T); T['sh']['ramp'](.80); _down(T, 'lion', .55 + .8 * u, t); [p.walk(t + i, 1).face(.9, 0, t) for i, p in enumerate(T['pair']('ele', -1.1 - .3 * u, -1.2, 0, math.pi + .6, -.8))]; [(p.eyes_(0, t), setattr(p.b, 'rotation_euler', (.15 * math.sin(t * 11 + i), 0, 0))) for i, p in enumerate(T['pair']('duck', 1.0 + .3 * u, -1.5, 0, -.5, .42))]
V(221, 'rk', ((.2, -4.9, 1.2), (.05, 0, 1.18)), ((.15, -4.6, 1.1), (.05, 0, 1.12)), secs=1.8, step=2, f=_f)
def _f(T, t, u, L):
    _onhill(T); T['sh']['ramp'](.80); _snails(T, t, -.35 + .1 * u, -1.95, .35)
    for n, x, y, a, gap in (('lion', .75, -.95, math.pi + .5, -.62), ('duck', .35, -1.30, math.pi + .2, -.36)):
        for p in T['pair'](n, x, y, 0, a, gap):
            if hasattr(p, 'eyes_'): p.eyes_(0, t)
            else: p.face(.4, 0, t, .5)
V(222, 'rk', ((.1, -4.4, .75), (.05, 0, .95)), ((-.1, -3.9, .6), (0, 0, .85)), focus=(-.3, -1.95, .2), secs=2.4, f=_f)
def _f(T, t, u, L):
    P = _snails(T, t, .20 + .04 * u, -1.75, US + 1.0, .42)
    for i, p in enumerate(P): b_ = abs(math.sin(t * 3.2 + i * .8)); p.b.scale = (1 - .06 * b_, 1 + .05 * b_, 1 + .10 * b_)
V(223, 'rk', ((.05, -3.2, .32), (.05, 0, .66)), ((.05, -2.95, .30), (.05, 0, .58)), secs=2.8, f=_f)
def _f(T, t, u, L):
    T['g'].at(.95, -.55, 0, US - .75).sit(1).look(-.2 + .4 * ease(.5, .7, u), -.25 + .25 * ease(.5, .7, u)).face(1, 0, t).wave(.7, 1.0 + .3 * math.sin(t * 6) * (u > .5), .1, .3).ears(.2 * math.sin(t * 5)); _snails(T, t, -.05, -1.15, .5); T['sh']['e'].location = (-.55, .75, .02)
    for i, p in enumerate(T['pair']('lion', -1.1, -.9, 0, .5, .6)): p.face(.8, 0, t)
V(224, 'rk', ((.0, -4.2, 1.05), (.1, 0, 1.2)), ((.1, -3.8, .95), (.15, 0, 1.1)), secs=3.2, f=_f)
def _f(T, t, u, L): P = _ramp(T, 'snail', .55 + .10 * u, t); T['g'].at(1.15, -.65, 0, US - 1.2).sit(1).look(-.1, -.15).face(1, 1 if .6 < u < .68 else 0, t).wave(.6, .6, .1, .1); [p.face(.8, 0, t) for p in T['pair']('lion', -1.0, -.75, 0, .4, .62)]
V(225, 'rk', ((.1, -3.6, 1.0), (.2, 0, 1.15)), ((.15, -4.4, 1.15), (.12, 0, 1.32)), secs=3.6, f=_f)
