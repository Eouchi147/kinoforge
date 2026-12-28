# The boy whose bird died (numbers 550 to 569): a room in Madinah, a perch, a tiny red bird, a feather, an open door. The boy and his visitor are never shown, nothing stands for them. At the end: two rabbit children of today.
@stage
def ng(b, K):
    S = Box(b, K); S.light('room', (0, 0, .8)); mud = S.felt('#d9c3a0'); K.flat('wall', [[(-4, 0), (4, 0), (4, 8), (-4, 8)], [(-1.95, 0), (-1.95, 1.9), (-1.70, 2.15), (-1.35, 2.25), (-1.0, 2.15), (-.75, 1.9), (-.75, 0)], [(.85, 1.35), (.85, 2.15), (1.1, 2.38), (1.35, 2.45), (1.6, 2.38), (1.85, 2.15), (1.85, 1.35)]], .3, .02, mud, loc=(0, 2.0, 0), rot=(math.pi / 2, 0, 0)); K.box('floor', (12, 12, .1), S.felt('#cfae80'), 0, loc=(0, 0, -.06)); r = np.random.default_rng(5); S.merge('straw', [fuzz(np.stack([r.uniform(-3.2, 3.2, 26000), r.uniform(-3.6, 1.8, 26000), 0 * r.random(26000)], 1), np.tile((0., 0., 1.), (26000, 1)), .035, .004, r, wild=1.8)], '#e2cba0'); S.street(-1.35, 2.6); S.house((1.9, 5.6, 0), 1.7, 1.1, 1.75, '#c9cfae', ((-.4, 1.1), (.4, 1.1))); K.box('sill', (1.25, .5, .07), S.wood('#a8693a'), .02, loc=(1.35, 1.88, 1.32)); X, Y = np.meshgrid(np.linspace(-3.9, 3.9, 60), np.linspace(-5., .8, 50)); S.cloth('rug', X, Y - .65, .03 + 0 * X, 'teal', .02, (90000, .03)); S.stitches([(x, .05, .055) for x in np.linspace(-3.8, 3.8, 74)], 'linen', .10, .4, .012)  # a carpet for the whole room
    sw = K.empty('swing', (.22, .55, 4.96)); w = S.wood('#e0b878'); S.merge('ring', [tube([(x, 0, .6), (x, 0, -4.02)], .007, 5) for x in (-.17, .17)] + [rod([(-.21, 0, -4.00), (.21, 0, -4.00)], .017)], w, par=sw)  # a swing on two strings from the ceiling
    def swing(a): sw.rotation_euler = (0, a * .08, 0)
    bd = bird(S, 'coral', 'linen', 0, size=.27); cu = S.cup((.92, .30, 0), 'teal', .9); S.merge('sd', [egg((q[0], q[1], .05), (.016, .012, .009)) for q in r.uniform(-.2, .2, (12, 2)) + A([.35, .15])], 'gold')
    fe = K.empty('feather'); t_ = np.linspace(0, 1, 20); C = np.stack([.05 * np.sin(t_ * 2), 0 * t_, .30 * t_], 1); S.merge('fq', [tube(C, .006, 5)], 'linen', par=fe); S.merge('fv', [(np.stack([C[k_], C[k_] + A([0, 0, .018]), C[k_] + A([s * .075, 0, .06]) * math.sin(math.pi * min(1, .25 + t_[k_] * .75)) ** .6]), A([[0, 1, 2]])) for k_ in range(4, 19) for s in (-1, 1)], 'coral', smooth=False, par=fe); S.shelf((-.02, 1.72, 1.55), .62); S.bowl((-.02, 1.68, 1.58), .15, .10, '#5d9a94', False); b2 = bird(S, '#8fb0c0', 'linen', 3, size=.25);
    def base(t): bd.at(0, 13); bd.fold(); bd.eyes_(0, t); b2.at(0, 13); b2.fold(); b2.eyes_(0, t); fe.location = (0, 13, 0); fe.rotation_euler = (0, 0, 0); swing(.10 * math.sin(t * 1.8)); cu.location = (.92, .30, 0)
    def perch(t, on=True, sing=0.):
        w_ = .10 * math.sin(t * 1.8) if on else 0; bd.at(.62 - .40 - .30 * math.sin(w_) * 0, .55, 1.42 - .14 - .30 - .02, US + .35); bd.e.location.x = .22 - .32 * math.sin(w_); bd.b.location.z = .52 + .05 * abs(math.sin(t * 9)) * sing; bd.h.rotation_euler = (.2 * math.sin(t * 2.7), -.35 * sing * abs(math.sin(t * 9)), .5 * math.sin(t * 1.9)); return bd
    return dict(S=S, bd=bd, b2=b2, perch=perch, fe=fe, base=base, swing=swing)
def _f(T, t, u, L): T['perch'](t, sing=1. if .5 < u < .9 else .2)
V(550, 'ng', ((-.35, -3.6, 1.2), (.1, 1, 1.35)), ((.05, -2.5, 1.15), (.2, 1, 1.25)), focus=(.25, .5, 1.1), secs=3.6, f=_f)
def _f(T, t, u, L): p = T['perch'](t, sing=.6); p.flap(t, 14, .5 * bump(u, .35, .4), .2) if .35 < u < .75 else None
V(551, 'ng', ((.30, -1.6, 1.15), (.22, .6, 1.38)), ((.25, -1.2, 1.15), (.2, .6, 1.33)), focus=(.22, .5, 1.1), secs=1.8, step=2, f=_f)
def _f(T, t, u, L): p = T['perch'](t, sing=.3); p.flap(t, 14, .5 * bump(u, .6, .2), .2) if .5 < u < .7 else None
V(552, 'ng', ((.5, -3.6, 1.25), (.05, 1, 1.40)), ((.1, -3.6, 1.25), (.0, 1, 1.40)), focus=(.1, .6, 1.), secs=5., f=_f)
def _f(T, t, u, L): T['swing'](.16 * math.sin(t * 1.6) * (1 - .6 * u))
V(553, 'ng', ((.65, -2.9, 1.15), (.55, 1, 1.38)), ((.40, -2.9, 1.15), (.45, 1, 1.38)), focus=(.22, .55, 1.1), secs=3.6, f=_f)
def _f(T, t, u, L): q = min(1, u / .85); T['fe'].location = (.22 + .16 * math.sin(q * 9) * (1 - q), .30 - .55 * q, 1.0 - .92 * q); T['fe'].rotation_euler = (1.35 * q, .9 * math.cos(q * 9) * (1 - q * .7), .4)
V(554, 'ng', ((.35, -2.5, 1.0), (.2, .6, 1.12)), ((.3, -2.2, .75), (.2, .6, .88)), focus=(.22, .3, .7), secs=3.4, step=2, f=_f)
def _fea(T, x=.10, y=-.95, t=0.): T['fe'].location = (x, y, .085); T['fe'].rotation_euler = (1.15 - .10 * abs(math.sin(t * 1.3)), .0, .9)
def _f(T, t, u, L): _fea(T, t=t)
V(555, 'ng', ((.2, -2.6, 1.25), (.15, -.4, .72)), ((.2, -2.2, 1.15), (.15, -.5, .52)), focus=(.12, -.9, .1), secs=3.6, step=2, f=_f)
def _f(T, t, u, L): _fea(T, .02, -.98, t)
V(556, 'ng', ((.30, -3.0, 1.15), (.32, 0, 1.24)), ((.50, -3.0, 1.15), (.42, 0, 1.24)), focus=(.4, .5, 1.1), secs=2.2, f=_f)
def _f(T, t, u, L): _fea(T, .02, -.98, t * 2); T['swing'](.30 * math.sin(t * 3.6) * ease(0, .2, u))
V(557, 'ng', ((-.3, -3.0, 1.0), (-.05, 0, 1.18)), ((.35, -2.6, .95), (.18, 0, 1.08)), focus=(.2, .5, 1.), secs=6., f=_f)
def _f(T, t, u, L): _fea(T, .02, -.98); T['swing'](.03 * math.sin(t * 1.5))
V(558, 'ng', ((.15, -2.8, 1.25), (.10, 0, .90)), ((-.10, -2.8, 1.25), (.02, 0, .90)), focus=(.1, -.2, .4), secs=2., f=_f)
def _f(T, t, u, L): _fea(T, .02, -.98); q = ease(.1, .5, u); b_ = T['b2'].at(mix(2.6, 1.30, q), mix(3.6, 1.80, q), mix(2.6, 1.36, q), US - .35); b_.flap(t, 15, .8) if q < .97 else (b_.fold(), setattr(b_.h, 'rotation_euler', (.2, -.3 * abs(math.sin(t * 8)), .4)))
V(559, 'ng', ((.6, -3.0, 1.25), (.8, 1, 1.52)), ((.9, -1.9, 1.35), (1.1, 1.5, 1.72)), focus=(1.3, 1.8, 1.55), secs=2.6, step=2, f=_f)
@stage
def nb(b, K):
    S = Box(b, K); S.light('day', (0, 0, .7)); S.sky('day', y=16); S.meadow(tufts=[(-2.3, 1., 6, 1.), (2.4, .8, 7, 1.1)], flowers=[(-1.9, .5, .8), (2.0, 1.4, .85, '#f2b98a'), (-2.6, 2.2, .9, '#f2b98a')], n=280000); g = rabbit(S, k=0); bo = rabbit(S, '#b98a5e', dress='teal', who='boy', k=1); S.soft('log', [rod([(-1.15, .1, .20), (1.15, .1, .20)], .20)], '#8a5a34', (6000, .02, 1.2, .003), .035, 4); st = S.wood('#e0b878'); ki = K.empty('kite'); e1 = K.flat('kt', [[(0, .34), (.24, .04), (0, -.36), (-.24, .04)]], .02, .006, S.felt('coral'), par=ki, rot=(math.pi / 2, 0, 0)); S.merge('ks', [rod([(0, -.02, -.36), (0, -.02, .10)], .012), rod([(0, -.02, .16), (.10, -.03, .32)], .012)], st, par=ki); S.merge('ktl', [tube(bez((0, 0, -.36), (.10, -.02, -.50), (-.05, -.02, -.60), (.12, -.02, -.72)), .008, 5)], 'linen', par=ki); [S.merge('bow', [egg((x + s * .035, -.02, z), (.035, .012, .022)) for s in (-1, 1)], 'gold', par=ki) for x, z in ((.045, -.46), (.03, -.60))]
    def base(t): bo.at(.38, -.30, .10, US - .15).stand().sit(1).look(0, -.4).face(.0, 0, t).wave(.7, .7, -.05, -.05).ears(-.7); bo.e.scale = (.95,) * 3; g.at(0, -20).stand().look().wave().ears().face(.6, 0, t); ki.location = (.40, -.98, .30); ki.rotation_euler = (-.9, .1, .1); ki.scale = (1, 1, 1); S.drift(t); S.wind(t)
    return dict(S=S, g=g, bo=bo, ki=ki, base=base)
def _f(T, t, u, L): T['bo'].at(.05, -.30, .10, US - .05).look(.05 * math.sin(t), -.42); T['ki'].location = (.07, -.98, .30)
V(560, 'nb', ((0, -3.5, .85), (0, 0, 1.18)), ((0, -3.1, .8), (0, 0, 1.10)), secs=2.6, f=_f)
def _f(T, t, u, L): k = 1 + 1.9 * ease(.1, .8, u); T['bo'].at(-.42, -.05, .10, US + .15).look(.35 * ease(.1, .8, u), -.42 + .75 * ease(.1, .8, u)).face(0, 0, t); T['ki'].location = (-.30 + .85 * ease(.1, .8, u), -.75 + .15 * k, .10 + .36 * k); T['ki'].rotation_euler = (-.9 + .8 * ease(.1, .8, u), .1, -.2); T['ki'].scale = (k,) * 3
V(561, 'nb', ((0, -3.6, .75), (.1, 0, 1.20)), ((.05, -3.9, .7), (.15, 0, 1.28)), secs=2.2, step=2, f=_f)
def _f(T, t, u, L): q = ease(.0, .28, u); s_ = ease(.28, .42, u); g = T['g'].at(mix(-1.9, -.45, q), -.28, .10 * s_, mix(0, US + .35, ease(.2, .35, u))); g.step(t, 1 - ease(.24, .3, u)) if u < .3 else g.sit(s_); g.look(.45 * s_, .02).face(.45, 0, t, .3 + .3 * abs(math.sin(t * 6)) if .62 < u < .85 else None).wave(.2 + .9 * ease(.45, .6, u), .2, .25, .1); T['bo'].look(-.6 * ease(.7, .85, u), -.4 + .45 * ease(.7, .85, u)).face(.0 + .45 * ease(.8, .95, u), 0, t).ears(-.7 + .7 * ease(.75, .9, u))
V(562, 'nb', ((-.1, -3.8, .95), (-.05, 0, 1.25)), ((0, -3.2, .85), (0, 0, 1.10)), secs=4., step=2, f=_f)
