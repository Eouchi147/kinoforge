# Ten children, no kisses (numbers 480 to 499): ten ducklings stand for "ten"; nobody of the story is shown. Hearts of felt are the kisses.
@stage
def ks(b, K):
    S = Box(b, K); S.light('day', (0, 0, .6)); S.sky('day', y=15); S.meadow(tufts=[(-2.3, .8, 6, 1.0), (2.4, .4, 7, 1.2), (-1.9, 2.6, 6, 1.1), (1.7, 3.0, 6, 1.), (2.9, 2.4, 6, 1.2)], flowers=[(-2.0, .3, .8), (2.1, 1.2, .9, '#f2b98a'), (-2.6, 1.9, .95, '#f2b98a'), (1.5, 2.6, .8), (-1.1, 3.4, .8, '#8fc3d0')], n=300000); D = [chick(S, i, ('gold', '#f2dc9a', '#e9b95a', 'linen', '#d99a3c')[i % 5], 1., duck=True) for i in range(10)]; r = np.random.default_rng(3); sz = [1.12, 1.0, .92, 1.05, .82, .95, 1.08, .86, .74, .56]; H_ = []
    for i in range(20): e = K.empty('heart'); S.soft('ht', [egg((-.045, 0, .03), (.062, .036, .062), (0, .5, 0)), egg((.045, 0, .03), (.062, .036, .062), (0, -.5, 0)), egg((0, 0, -.032), (.052, .034, .056))], '#d9503f', (380, .012, 1.2, .002), .012, 4, par=e); H_.append(e)
    PO = [((i % 5 - 2) * .43 + (.0 if i < 5 else .0), .55 if i < 5 else -.25) for i in range(10)]
    def put(i, t, up=1., x=None, y=None, a=US, hop=0.):
        px, py = PO[i]; d = D[i].at(px if x is None else x, py if y is None else y, .0 + .24 * (i < 5) * 0, a); d.e.scale = (sz[i] * max(.001, up) * 1.05,) * 3; d.eyes_(0, t); d.b.location.z = .20 + hop * abs(math.sin(t * 9 + i)); d.b.rotation_euler = (.08 * math.sin(t * 5 + i * 1.7), 0, 0); return d
    def base(t): [d.at(0, -20 - i) for i, d in enumerate(D)]; [setattr(e, 'location', (0, -20, 0)) for e in H_]; [setattr(e, 'scale', (1, 1, 1)) for e in H_]; S.drift(t); S.wind(t)
    return dict(S=S, D=D, H=H_, put=put, base=base, PO=PO, sz=sz)
def _pop(T, t, u, i0, i1, a=.02, b_=.95):
    for i in range(10):
        if i < i0: T['put'](i, t)
        elif i < i1: s = a + (b_ - a) * (i - i0) / (i1 - i0); k = ease(s, s + .06, u); T['put'](i, t, k * (1 + .35 * math.sin(math.pi * min(1, max(0, (u - s) / .14))))) if k > 0 else None
def _f(T, t, u, L): _pop(T, t, u, 0, 5)
V(480, 'ks', ((-.3, -3.3, .75), (0, 0, 1.0)), ((0, -3.4, .75), (0, 0, 1.02)), secs=3.2, step=2, f=_f)
def _f(T, t, u, L): _pop(T, t, u, 5, 10)
V(481, 'ks', ((0, -3.4, .75), (0, 0, 1.02)), ((.2, -3.5, .8), (0, 0, 1.05)), secs=3., step=2, f=_f)
def _f(T, t, u, L): [T['put'](i, t, hop=.10).h.__setattr__('rotation_euler', (0, -.25 * abs(math.sin(t * 9 + i)), .3 * math.sin(t * 2 + i))) for i in range(10)]
V(482, 'ks', ((0, -3.3, .7), (0, 0, 1.0)), ((0, -2.9, .62), (0, 0, .90)), secs=1.6, step=2, f=_f)
def _f(T, t, u, L): [T['put'](i, t).h.__setattr__('rotation_euler', (0, -.45, .10 * math.sin(t + i))) for i in range(10)]
V(483, 'ks', ((0, -3.0, .45), (0, 0, .92)), ((0, -2.8, .45), (0, 0, .88)), secs=2.8, f=_f)
def _f(T, t, u, L): q = ease(.3, .6, u); [T['put'](i, 0 * t).h.__setattr__('rotation_euler', (0, .45 * q, 0)) for i in range(10)]; [T['D'][i].eyes_(1 if q > .6 and i % 3 else 0, 9.1) for i in range(10)]; e = T['H'][0]; e.location = (-.10 + 1.5 * ease(.5, 1, u), -.7, .85 - .45 * ease(.35, .75, u)); e.rotation_euler = (0, 3.5 * ease(.5, 1, u), 0); e.scale = (2.2 * (1 - .95 * ease(.45, .95, u)),) * 3
V(484, 'ks', ((0, -2.8, .5), (0, 0, .92)), ((0, -2.5, .45), (0, 0, .82)), secs=3., f=_f)
def _f(T, t, u, L): [T['put'](i, 0).h.__setattr__('rotation_euler', (0, .50 + .06 * math.sin(t + i), .15 * math.sin(i * 3))) for i in range(10)]
V(487, 'ks', ((-.7, -2.2, .5), (-.2, 0, .82)), ((.6, -2.2, .5), (.2, 0, .82)), secs=3.6, f=_f)
def _f(T, t, u, L):
    for i in range(10):
        o = 9 - i; s = .12 + .70 * i / 10; k = out(s, s + .10, u); d = T['put'](o, t, hop=.06 * (u > s)); d.h.rotation_euler = (0, .35 * (1 - k) - .15 * k, .2 * math.sin(t * 3 + o)); x, y = T['PO'][o]; e = T['H'][o]; e.location = (x, y - .16, .52 * T['sz'][o] + .16 + .5 * ease(s, 1, u) * .6); e.scale = (1.1 * k + .001,) * 3; e.rotation_euler = (0, .25 * math.sin(t * 3 + o), 0); e2 = T['H'][10 + o]; k2 = out(s + .05, s + .15, u); e2.location = (x + .12, y - .12, .58 * T['sz'][o] + .22 + .4 * ease(s, 1, u) * .6); e2.scale = (.8 * k2 + .001,) * 3; e2.rotation_euler = (0, .3 * math.sin(t * 3.4 + o), 0)
V(493, 'ks', ((0, -3.1, .7), (0, 0, .98)), ((0, -3.4, .8), (0, 0, 1.1)), secs=6., step=2, f=_f)
@stage
def kr(b, K):
    S = Box(b, K); S.light('room', (0, 0, .7)); S.room('#cfd3b4', win=(1.7, 2.0), rug=('#b9705a', 'linen'), rugat=(0, -.4, 1.75), dots='#94a06a', paper='sprigs', floor=('#c0a07a', '#a98660')); g = rabbit(S, k=0); ma = rabbit(S, '#d9b088', dress='coral', who='mama', k=3); c1, c2 = S.cushion((-.42, -.35, .02), 'teal', 1.15), S.cushion((.45, -.45, .02), 'gold', 1.); S.shelf((-1.75, 1.85, 1.8)); S.lamp((-1.75, 1.80, 1.83), .5, 1., 18); LA = S.lamp((-1.25, .35, 0), .62, 1., 45); r = np.random.default_rng(3); sh = []
    for s in (-1, 1): e = K.empty('sh', (.85 + s * .08, -.85, .03)); K.flat('sole', [[(.085 * math.cos(q) * (1 + .18 * math.sin(q)), .19 * math.sin(q)) for q in np.linspace(0, 6.283, 30, endpoint=False)]], .028, .01, S.felt('#8a5f3a'), par=e); S.merge('strp', [tube(bez((-.08, -.02, .02), (0, .07, .16), (.08, -.02, .02)), .018, 6)], 'coral', par=e); e.rotation_euler = (0, 0, s * .1); e.scale = (.75,) * 3; sh.append(e)
    h = K.empty('heart'); S.soft('ht', [egg((-.09, 0, .06), (.124, .072, .124), (0, .5, 0)), egg((.09, 0, .06), (.124, .072, .124), (0, -.5, 0)), egg((0, 0, -.064), (.104, .068, .112))], '#d9503f', (1100, .02, 1.2, .0026), .02, 5, par=h); dp = [S.drop(k) for k in (1.1, .8, .7)]; do = K.empty('door', (.0, 1.95, 0)); K.box('drd', (1.25, .10, 2.4), S.wood('#8a5a34'), .03, par=do, loc=(0, 0, 1.2)); [K.box('drp', (.95, .03, .85), S.wood('#a8693a'), .02, par=do, loc=(0, -.06, z)) for z in (.68, 1.72)]; K.lathe('knb', [(0, .08), (.05, .06), (.045, 0), (0, 0)], S.felt('gold'), 24, par=do, rot=(math.pi / 2, 0, 0), loc=(-.48, -.08, 1.2))
    nb = K.empty('book', (0, -.75, .03)); pg = S.felt('#f6efdc'); [K.grid('pg', *[x for x in (lambda X, Y: (s * X, Y, .05 + .05 * np.sin(math.pi * np.clip(X / .42, 0, 1) ** .6)))(*np.meshgrid(np.linspace(0, .42, 24), np.linspace(-.30, .30, 12)))], pg, par=nb) for s in (-1, 1)]; K.box('cov', (.92, .66, .03), S.felt('#7a4a2c'), .01, par=nb, loc=(0, 0, .015)); S.merge('lin', [tube([(s * .06, y, .108 - .0), (s * .37, y, .088)], .0028, 4) for s in (-1, 1) for y in np.linspace(-.22, .22, 7)], '#b9b49a', par=nb); pc = S.merge('pen', [rod([(0, 0, 0), (0, 0, .5)], .018)], S.wood('#edad33'))
    def base(t): g.at(0, 11).stand().look().wave().ears().face(.7, 0, t); ma.at(0, 12).stand().look().wave().ears().face(.8, 0, t); ma.e.scale = (1.22,) * 3; h.location = (0, 13, 0); [setattr(o, 'location', (0, 13, 0)) for o in dp]; c1.location = (-.42, -.35, .02); c2.location = (.45, -.45, .02); [setattr(e, 'location', (.85 + s * .08, -.85, .03)) for e, s in zip(sh, (-1, 1))]; do.location = (0, 12, 0); nb.location = (0, 12, .03); pc.location = (0, 12, 0); LA['e'].location = (-1.25, .35, 0)
    def away(): c1.location = (0, 12, 0); c2.location = (0, 12, 0); [setattr(e, 'location', (0, 12, 0)) for e in sh]
    return dict(S=S, g=g, ma=ma, h=h, dp=dp, base=base, away=away, do=do, nb=nb, pc=pc, LA=LA)
V(485, 'kr', ((.3, -4.0, 1.3), (0, 0, 1.25)), ((.1, -3.4, 1.15), (0, 0, 1.1)), focus=(0, -.4, .2), secs=2.6)
def _f(T, t, u, L): k = out(.50, .70, u); T['h'].location = (.45, -.50, .45 + .25 * ease(.5, 1, u)); T['h'].scale = (max(.001, 1.2 * k + .25 * bump(u, .55, .2)),) * 3; T['h'].rotation_euler = (0, .2 * math.sin(t * 4), 0)
V(486, 'kr', ((.4, -2.9, 1.0), (.3, 0, 1.05)), ((.45, -2.4, .9), (.4, 0, .95)), focus=(.45, -.45, .5), secs=2.8, step=2, f=_f)
V(488, 'kr', ((-.4, -3.2, .8), (-.6, 0, 1.1)), ((-.8, -2.3, .7), (-.95, .2, .92)), focus=(-1.25, .3, .4), secs=4.6)
def _f(T, t, u, L):
    T['away'](); b_ = .04 * abs(math.sin(t * 2.6)); T['h'].location = (0, -.55, .62 + b_); T['h'].scale = (2.1 * (1 + .04 * math.sin(t * 5.2)),) * 3; T['h'].rotation_euler = (0, .10 * math.sin(t * 1.6), 0)
    for i, (o, x) in enumerate(zip(T['dp'], (.16, -.20, .05))): q = (t * .7 + i / 3) % 1; o.location = (x, -.72, .42 - .30 * q * q); show(o, u > .45 and q < .92)
V(489, 'kr', ((.0, -2.7, .8), (0, 0, 1.02)), ((0, -2.3, .75), (0, 0, .92)), focus=(0, -.6, .6), secs=3., f=_f)
def _f(T, t, u, L): T['away'](); T['do'].location = (0, 1.95, 0); T['LA']['e'].location = (-.95, 1.45, 0)
V(490, 'kr', ((.0, -3.6, 1.2), (0, 1, 1.45)), ((0, -2.4, 1.2), (0, 1, 1.42)), focus=(0, 1.9, 1.2), secs=2.4, f=_f)
def _f(T, t, u, L): T['away'](); T['nb'].location = (0, -.75, .03); T['nb'].rotation_euler = (0, 0, .08); T['pc'].location = (.58, -.95, .05); T['pc'].rotation_euler = (1.5, 0, .6); T['LA']['e'].location = (-.75, -.35, 0)
V(491, 'kr', ((.05, -1.9, 1.35), (.0, -.35, .42)), ((.0, -1.7, 1.2), (0, -.4, .35)), focus=(0, -.75, .1), secs=2., f=_f)
def _mg(T, t): T['away'](); T['LA']['e'].location = (-1.45, .55, 0); return T['g'].at(-.42, -.45, 0, US + .8).sit(1), T['ma'].at(.48, -.30, 0, US - .8).sit(1)
def _f(T, t, u, L): g, m = _mg(T, t); g.look(-.5 + .7 * ease(.55, .75, u), .10).face(.4, 0, t).wave(.3, 1.3 * ease(.5, .7, u), .1, .1); m.look(.1, -.1).face(.6, 0, t).wave(.3, .3)
V(494, 'kr', ((.2, -4.0, 1.0), (.05, 0, 1.25)), ((.05, -3.4, 1.0), (0, 0, 1.15)), secs=3.4, f=_f)
def _f(T, t, u, L): g, m = _mg(T, t); q = ease(.02, .16, u) * (1 - ease(.30, .45, u)); m.b.rotation_euler = (0, .30 * q, 0); m.look(-.25 * q, -.22 * q, -.1 * q).face(.9, 1 if q > .5 else 0, t).wave(.9 * q, .9 * q); g.look(.35, .12 * q).face(1, 1 if .1 < u < .4 else 0, t).ears(.6 * bump(u, .16, .3)); k = out(.18, .34, u); T['h'].location = (-.18, -.55, 1.55 + .42 * ease(.18, 1, u)); T['h'].scale = (max(.001, 1.0 * k + .2 * bump(u, .2, .15)),) * 3; T['h'].rotation_euler = (0, .2 * math.sin(t * 3), 0)
V(495, 'kr', ((.05, -3.3, 1.05), (0, 0, 1.18)), ((0, -2.8, 1.05), (0, 0, 1.15)), secs=2.8, step=2, f=_f)
