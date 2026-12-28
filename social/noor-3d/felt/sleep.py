# What is in your bed? (numbers 300 to 329): a boy, his bed, a quilt, and what comes out when he shakes it.
@stage
def sl(b, K):
    S = Box(b, K); S.light('night', (0, 0, .8)); S.fill.data.energy = 210; S.rim.data.energy = 60; K.world('#5d76a8', .62); S.room('#7f9cb5', win=(1.75, 2.05), night=True, rug=('plum', 'linen'), rugat=(-.2, -1.6, 1.2), dots='#c3d0d6', floor=('#a77f55', '#8a6440'), skirt='#7a5436'); bo = rabbit(S, '#b98a5e', dress='#d8dfc8', who='boy', k=1); ct = kitten(S, 3); w = S.wood('#a8693a'); w2 = S.wood('#c98f56')
    S.merge('stripe', [tube([((.262 + .06) * math.cos(a), (.262 + .06) * math.sin(a) * 1.0, .24), (.25 * math.cos(a), .25 * math.sin(a), .66)], .010, 5) for a in np.linspace(0, 6.283, 14, endpoint=False)], 'teal', par=bo.b)
    # the bed: its head at the left, its long side to us
    for x, h in ((-1.38, 1.15), (1.38, .72)): K.box('post', (.09, 1.25, h), w, .03, loc=(x, .75, h / 2)); [K.lathe('knob', [(0, .11), (.05, .10), (.07, .05), (.04, 0), (0, 0)], S.felt('gold'), 24, loc=(x, .75 + s * .58, h)) for s in (-1, 1)]
    [K.box('rail', (2.7, .07, .22), w2, .02, loc=(0, .75 + s * .58, .33)) for s in (-1, 1)]; S.soft('matt', [brick((2.64, 1.10, .26), (0, .75, .42))], 'linen', (7000, .02, 1.2, .0028), .05, 4); S.soft('pill', [egg((0, 0, 0), (.30, .42, .12)), egg((.12, .24, 0), (.14, .14, .08)), egg((.12, -.24, 0), (.14, .14, .08)), egg((-.12, .24, 0), (.14, .14, .08)), egg((-.12, -.24, 0), (.14, .14, .08))], '#f3ead2', (5000, .02, 1.2, .0028), .035, 5, loc=(-1.0, .75, .66), rot=(0, -.25, 0))
    Q = S.quilt((-.62, 1.34), (-.72, .72), 70, 52, 8, 6, ('coral', 'gold', 'teal', '#d8dfc8', 'plum', '#8fa35a')); S.table((-2.05, .95, 0), .62, .55, .66, round_=True); L = S.lamp((-2.05, .92, .66), .62, 1., 90); L2 = K.point((-1.0, -2.0, 2.8), 150, '#ffb873', .5); L2.visible_camera = False
    so = K.empty('sock'); S.soft('sockb', [rod([(0, 0, .30), (0, 0, .05), (.03, 0, -.02), (.16, 0, -.05)], (.075, .075, .085, .07))], 'coral', (2200, .02, 1.3, .0026), .022, 4, par=so); S.merge('sst', [tube([(.079 * math.cos(a), .079 * math.sin(a), z) for a in np.linspace(0, 6.283, 24)], .014, 6) for z in (.10, .17, .24)], 'linen', par=so); sp = K.empty('spoon'); wd = S.wood('#e0b878'); S.merge('sph', [rod([(0, 0, -.30), (0, 0, .06)], .018)], wd, par=sp); bw = K.lathe('spb', [(0, -.035), (.055, -.022), (.085, .012), (.075, .012), (.05, -.008), (0, -.018)], wd, 30, par=sp, loc=(0, 0, .13), rot=(math.pi / 2, 0, 0)); bw.scale = (.85, 1.2, 1)
    tl = K.empty('btail'); S.soft('btl', [rod(bez((0, 0, 0), (0, -.12, .02), (.06, -.22, .16), (.02, -.22, .30)), (np.linspace(.065, .045, 12)))], '#6d7883', (1500, .045, 1.2, .0036), .022, 3, par=tl); q = K.empty('drawer', (2.35, .95, 0)); K.box('cab', (.72, .6, .95), w2, .03, par=q, loc=(0, 0, .48)); dr = K.empty('dr', (0, -.30, .62), q); K.box('drf', (.60, .05, .26), w, .02, par=dr); K.lathe('drk', [(0, .05), (.035, .04), (.03, 0), (0, 0)], S.felt('gold'), 20, par=dr, rot=(math.pi / 2, 0, 0), loc=(0, -.02, 0)); [K.box('drs', (.02, .40, .20), w, .005, par=dr, loc=(s * .28, .2, -.01)) for s in (-1, 1)]; K.box('drb', (.56, .40, .02), w, .005, par=dr, loc=(0, .2, -.10)); K.box('drh', (.62, .03, .28), S.felt('#4a3524'), 0, par=q, loc=(0, -.292, .62)); cu = S.cup((2.25, .85, .96), 'gold', 1.6)
    def lying(t=0., bump_=None, top=.60, body=0.):
        """the quilt on the bed. bump_: where something moves under it; body: how much of a child lies under it"""
        X, Y = Q['X'], Q['Y']; e = np.maximum(0, np.abs(Y) - .52); Z = top + .012 * np.sin(X * 9 + Y * 5) + .010 * np.sin(Y * 13 - X * 3) - 2.1 * e ** 1.15 * (e > 0) - .8 * np.maximum(0, X - 1.24) ** 1.0
        if bump_: bx, by, r, h = bump_; Z = Z + h * np.exp(-(((X - bx) / r) ** 2 + ((Y - by) / r) ** 2) ** 1.4)
        if body: Z = Z + body * .24 * np.exp(-((Y - 0) / .27) ** 4) * (1 - .35 * np.clip((X + .5) / 1.6, 0, 1)) * (X < 1.05)
        Q['put']((X, Y - .10 * np.sign(Y) * np.minimum(1, e * 8) * .25, Z)); Q['o'].location = (0, .75, 0)
    def shake(t, f=1., lift=1.):
        """held at its left end by two paws, the quilt flies like a flag"""
        X, Y = Q['X'], Q['Y']; s = (X + .62) / 1.96; w_ = s * lift; Q['put']((X * 1. - .10 * w_, Y, .72 + .55 * lift * (1 - .35 * s) + .30 * w_ * np.sin(5.2 * s - t * 10) + .10 * w_ * np.sin(Y * 4 + t * 7) + .35 * w_)); Q['o'].location = (0, .75, 0)
    def base(t): bo.at(-.75, -.75, 0, US).stand().look().wave().ears().face(.6, 0, t); bo.e.scale = (.92,) * 3; ct.at(0, 9); ct.pose(t); ct.e.scale = (.62,) * 3; [setattr(o, 'location', (0, 9 + i, 0)) for i, o in enumerate((so, sp, tl))]; dr.location.y = -.30; lying(t); cu.location = (0, 9, 0); L['p'].data.energy = 90; L2.data.energy = 150; L['f'].hide_render = False
    return dict(S=S, bo=bo, ct=ct, so=so, sp=sp, tl=tl, dr=dr, lying=lying, shake=shake, base=base, L=L, L2=L2, cu=cu)
def _bed(T, x=-.60, y=.75, z=.63): b_ = T['bo']; b_.at(x, y, z, 0); b_.lie(1., .85, 0.); b_.e.location = (x, y, z + .25); return b_
def _f(T, t, u, L): b_ = T['bo'].at(mix(-1.6, -.35, out(0, .25, u)), -.55, 0, mix(0, US, ease(.15, .32, u))); b_.look(0, .05).face(.2, 0, t, .7 if .25 < u < .6 else None).wave(2.5 * ease(.15, .32, u), .3, .15, .15); T['lying'](t, (.45, .05, .26, .24))
V(300, 'sl', ((-.1, -3.9, 1.05), (-.2, 0, 1.22)), ((-.2, -3.2, 1.0), (-.3, 0, 1.12)), secs=1.6, step=2, f=_f)
def _f(T, t, u, L): x = .55 + .45 * math.sin(t * 1.9); T['lying'](t, (x, .0, .27, .25 + .03 * math.sin(t * 9))); tl_ = T['tl']; tl_.location = (x + .10, .14, .52); tl_.rotation_euler = (0, 0, .4 * math.sin(t * 5)); T['bo'].at(-1.15, -.62, 0, .15).look(.35, -.10).face(.2, 0, t, .3).wave(.5, .5, .2, .2)
V(301, 'sl', ((.45, -3.1, 1.15), (.10, .4, 1.05)), ((.2, -2.8, 1.1), (.10, .4, 1.02)), focus=(.5, .5, .7), secs=4.4, f=_f)
def _shk(T, t, n=1.): b_ = T['bo'].at(-1.02, -.35, 0, .55).look(.1, .12).wave(1.5 + .5 * math.sin(t * 10), 1.5 + .5 * math.sin(t * 10), .15, .15); T['shake'](t); return b_
def _toss(o, t, x0, x1, z0, h, d, sp, y0=.5, y1=-.9):
    q = min(1, max(0, t / d)); o.location = (mix(x0, x1, q), mix(y0, y1, q), z0 + 4 * h * q * (1 - q) + (.12 - z0) * q ** 2); o.rotation_euler = (sp * q * .3, sp * q, sp * q * .6)
def _f(T, t, u, L): _shk(T, t).face(.8, 0, t, .6 if u < .4 else None); _toss(T['so'], t - .10 * L, .5, .85, .9, 1.0, L * .85, 7.)
V(302, 'sl', ((.3, -4.1, 1.15), (.05, 0, 1.38)), ((.25, -3.9, 1.1), (.05, 0, 1.35)), stop=6, secs=1.9, step=2, f=_f)
def _f(T, t, u, L): _shk(T, t + .3).face(.8, 0, t, .6 if u < .4 else None); T['so'].location = (.85, -.9, .10); T['so'].rotation_euler = (1.4, 0, .5); _toss(T['sp'], t - .10 * L, .6, .15, .9, 1.15, L * .85, 11.)
V(303, 'sl', ((-.25, -3.9, 1.1), (.05, 0, 1.38)), ((-.15, -3.7, 1.05), (.05, 0, 1.33)), stop=6, secs=1.9, step=2, f=_f)
def _things(T): T['so'].location = (.95, -.95, .10); T['so'].rotation_euler = (1.4, 0, .5); T['sp'].location = (.15, -1.15, .05); T['sp'].rotation_euler = (1.5, 0, 1.2)
def _f(T, t, u, L):
    _shk(T, t + .6).face(.9, 0, t, .8).ears(.8); _things(T); c = T['ct']; q = min(1, max(0, (u - .05) / .7)); c.at(mix(.7, .62, q), mix(.5, -.75, q), (.8 + 2.6 * q * (1 - q)) * (1 - q ** 3), US - .15); c.pose(t, tilt=.12 * math.sin(t * 8), paw=(1.2 * (1 - q), 1.3 * (1 - q)), ear=-.6 * (1 - q), swish=2.)
V(304, 'sl', ((.35, -4.0, 1.1), (.15, 0, 1.35)), ((.3, -3.6, 1.0), (.15, 0, 1.25)), stop=6, secs=1.8, step=2, f=_f)
def _f(T, t, u, L): T['lying'](t); T['bo'].at(-1.1, -.55, 0, .1).look(.2, -.1).face(1, 0, t); c = T['ct'].at(.05, -.85, 0, US + .1); c.pose(t, yaw=.12 * math.sin(t * 2), say=1. if .15 < u < .75 else 0, shut=1 if .2 < u < .7 else 0, pit=.15 * ease(.1, .3, u))
V(305, 'sl', ((.1, -2.7, .75), (0, 0, .95)), ((.05, -2.3, .72), (0, 0, .85)), secs=1.6, f=_f)
def _f(T, t, u, L): T['bo'].at(.45, -.75, 0, US - .1).look(.08 * math.sin(t * 1.4), .10).face(.4, 0, t).wave(.2, .2).ears(.9 * ease(.0, .25, u)); T['lying'](t)
V(306, 'sl', ((.75, -3.6, .95), (.72, 0, 1.12)), ((.70, -3.2, .92), (.68, 0, 1.06)), focus=(.45, -.75, .8), secs=3.2, f=_f)
def _f(T, t, u, L): b_ = T['bo'].at(-.95, -.35, 0, .55); b_.look(.1, -.25).face(.6, 0, t).wave(1.2 + .3 * math.sin(t * 9), 1.2 + .3 * math.sin(t * 9 + 1), .1, .1); q = 1 - ease(.0, .7, u); T['shake'](t, lift=q) if q > .35 else T['lying'](t, None, .60 + .3 * q)
V(307, 'sl', ((.1, -3.6, 1.3), (.1, .3, 1.18)), ((.1, -3.4, 1.35), (.1, .3, 1.12)), secs=3.6, step=2, f=_f)
def _f(T, t, u, L): T['bo'].at(-1.15, -.55, 0, .1).look(.2, .0).face(.9, 0, t).wave(.2, .9, .3, .5)
V(308, 'sl', ((.5, -3.2, 1.35), (.25, .5, 1.02)), ((.3, -2.8, 1.3), (.2, .5, .95)), secs=1.8, f=_f)
def _onbed(T, t, x=.1): b_ = T['bo'].at(x, .28, .58, US); b_.sit(1); return b_
def _f(T, t, u, L): _onbed(T, t).look(-.25, .15).face(.7, 0, t).wave(.3, .3, .15, .15)
V(309, 'sl', ((-.3, -3.3, 1.5), (-.15, .3, 1.62)), ((-.2, -3.0, 1.45), (-.1, .3, 1.56)), secs=2., f=_f)
def _dw(T, t, q, x=-.55):
    """q: 0 sits up in bed, 1 lies on the pillow"""
    b_ = T['bo'].at(x, .75, .52, 0).stand(); b_.e.scale = (.92,) * 3; b_.lie(q, .85, 0.); b_.e.location = (mix(-.60, -.35, q), .75, mix(.44, .84, q)); T['lying'](t, body=1.); return b_
def _f(T, t, u, L): q = ease(.25, .8, u); b_ = _dw(T, t, q); b_.look(-.8 * (1 - q), .1).face(.6, ease(.8, .95, u), t).wave(.3, .3, .3 + .4 * q, .3 + .4 * q)
V(310, 'sl', ((.45, -2.7, 1.6), (-.35, .6, 1.12)), ((.2, -2.3, 1.5), (-.45, .6, 1.02)), focus=(-.7, .7, .9), secs=3.2, f=_f)
def _f(T, t, u, L): q = 1 - out(.05, .30, u); b_ = _dw(T, t, q); b_.look(-.9 * (1 - q), .15).face(1, 1 if u < .12 else 0, t, .5 if .2 < u < .5 else None).wave(2.3 * (1 - q), 2.3 * (1 - q), .4, .4).ears(.6 * bump(u, .15, .3))
V(311, 'sl', ((.35, -2.8, 1.5), (-.35, .6, 1.28)), ((.25, -2.6, 1.45), (-.35, .6, 1.25)), focus=(-.6, .7, 1.), secs=1.8, step=2, f=_f)
def _f(T, t, u, L): q = .5 + .5 * math.cos(2 * math.pi * min(1, u / .62) * 2) if u < .62 else ease(.70, .85, u); q = q if u < .62 else (ease(.72, .88, u)); b_ = _dw(T, t, q); b_.look(-.8 * (1 - q), .1).face(1 if u < .62 else .4, 0, t).wave(1.2 * (1 - q), 1.2 * (1 - q), .4, .4).ears(.5 * math.sin(t * 9) * (u < .62))
V(312, 'sl', ((.3, -3.0, 1.55), (-.3, .6, 1.25)), ((.2, -2.8, 1.5), (-.3, .6, 1.2)), focus=(-.6, .7, 1.), secs=3.6, step=2, f=_f)
def _f(T, t, u, L): b_ = _dw(T, t, 1.); b_.face(.6, 0, t).wave(.3, .3, .3, .3)
V(313, 'sl', ((-.35, -.55, 3.25), (-.25, .85, .6)), ((-.35, -.35, 2.85), (-.28, .85, .6)), stop=8, secs=3., f=_f)
def _f(T, t, u, L): b_ = _dw(T, t, 1.); b_.face(.7, 1, t); T['S'].wsky
V(314, 'sl', ((.35, -2.4, 1.7), (1.0, 1.0, 1.95)), ((.6, -1.9, 1.75), (1.25, 1.2, 2.0)), focus=(1.75, 1.9, 2.0), secs=2.8, f=_f)
def _f(T, t, u, L): q = ease(.45, .85, u); T['dr'].location.y = -.30 - .36 * (1 - q); so_ = T['so']; so_.location = (2.36, .95 - .30 - .16 - .36 * (1 - q), .62); so_.rotation_euler = (0, 1.4, .3); show(so_, q < .97)
V(315, 'sl', ((2.0, -1.9, 1.15), (1.9, .9, 1.05)), ((2.05, -1.6, 1.15), (1.95, .9, 1.02)), focus=(2.35, .6, .65), secs=2., f=_f)
def _f(T, t, u, L): T['cu'].location = (2.30, .80, .955); T['sp'].location = (2.30, .80, 1.27 + .5 * (1 - out(.0, .35, u))); T['sp'].rotation_euler = (.15, .22 + .12 * math.exp(-u * 6) * math.sin(t * 16), 0)
V(316, 'sl', ((1.75, -1.5, 1.45), (1.95, .9, 1.42)), ((1.85, -1.2, 1.42), (2.0, .9, 1.38)), focus=(2.3, .8, 1.15), secs=2., f=_f)
def _f(T, t, u, L): b_ = _dw(T, t, .15); b_.look(-.9 + .9 * math.sin(t * 1.6), .0).face(.3, 0, t, .3)
V(317, 'sl', ((.35, -3.0, 1.45), (-.15, .6, 1.28)), ((.25, -2.7, 1.4), (-.15, .6, 1.22)), focus=(-.5, .7, 1.), secs=1.4, f=_f)
def _f(T, t, u, L): b_ = _dw(T, t, .15); b_.look(-.05, -.1).face(.7 + .3 * u, 0, t); T['lying'](t, (.62, .0, .30, .30), body=.8); c = T['ct'].at(.62, .60, .36, US + .15); c.pose(t, yaw=.10 * math.sin(t * 1.5), say=0, shut=1 if .5 < u < .62 else 0); c.e.scale = (.60,) * 3
V(318, 'sl', ((.35, -2.6, 1.45), (.1, .6, 1.18)), ((.45, -2.2, 1.4), (.2, .6, 1.1)), focus=(.6, .5, 1.), secs=2.6, f=_f)
def _f(T, t, u, L): b_ = _dw(T, t, ease(.05, .3, u)); q = ease(.3, .4, u); b_.look(0, 0).face(.7, q, t).wave(.3, .3, .6, .6); T['lying'](t, (.35, .0, .30, .26), body=.9); c = T['ct'].at(.35, .62, .30, US - .3); c.pose(t, tilt=.25 * q, shut=q); c.e.scale = (.60,) * 3; o = 1 - ease(.66, .74, u); T['L']['p'].data.energy = 90 * o; T['L2'].data.energy = 150 * o; T['L']['f'].hide_render = o < .1
V(319, 'sl', ((.3, -3.0, 1.5), (-.05, .6, 1.25)), ((.1, -3.6, 1.55), (.1, .6, 1.42)), focus=(-.2, .6, 1.), secs=3.6, f=_f)
