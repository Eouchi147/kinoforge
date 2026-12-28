# The last drop (numbers 400 to 419): a girl, her toy elephant, and Papa's big feet. Papa washes in the right order: face, arms, feet.
@stage
def hn(b, K):
    S = Box(b, K); S.light('room', (0, 0, .9)); S.room('#cfa7a0', win=(-1.75, 2.0), rug=('#8fa35a', 'linen'), rugat=(0, -.5, 1.9), dots='#f0dcd2', paper='sprigs', floor=('#c9a878', '#b08c60')); g = rabbit(S, k=0); pa = rabbit(S, '#a97a4e', dress='#4f7fa0', who='papa', k=2); el = elephant(S); r = np.random.default_rng(4)
    socks = []
    for j, s in pa.foot: socks += [S.soft('sock', [egg((.07, 0, .068), (.195, .105, .080)), rod([(0, 0, .06), (0, 0, .26)], .078)], 'linen', None, .024, 4, par=j), S.merge('sst', [tube([(x + .012 * math.cos(a) * 0, q * math.cos(a), .068 + q * .78 * math.sin(a)) for a in np.linspace(0, 6.283, 26)], .017, 6) for x, q in ((.18, .092), (.09, .108), (.00, .104))], 'coral', par=j)]
    F = K.empty('foot'); S.soft('bigf', [egg((.12, 0, .17), (.52, .27, .19)), egg((.42, 0, .17), (.26, .25, .17)), rod([(-.18, 0, .20), (-.18, 0, .85)], .235)], 'linen', (9000, .035, 1.3, .0036), .045, 5, par=F); S.merge('bst', [tube([(x, q * math.cos(a), .17 + q * .72 * math.sin(a)) for a in np.linspace(0, 6.283, 40)], .040, 8) for x, q in ((.50, .245), (.30, .275), (.10, .275))] + [tube([(-.18 + .245 * math.cos(a), .245 * math.sin(a), z) for a in np.linspace(0, 6.283, 40)], .040, 8) for z in (.50, .68, .86)], 'coral', par=F); S.soft('trs', [rod([(-.18, 0, 1.0), (-.18, 0, 4.2)], .36)], '#5f6d2f', (7000, .03, 1.3, .0034), .06, 4, par=F)
    BW = S.bowl((0, -.05, .0), .52, .30, '#5d9a94'); tb = K.empty('stand', (0, -.05, 0)); K.lathe('std', [(0, 0), (.36, 0), (.34, .05), (.30, .40), (.36, .46), (0, .46)], S.wood('#a8693a'), 50, par=tb); D = [S.drop(1.35) for _ in range(16)]; bad = [S.K.lathe('bad', [(0, .095), (.012, .075), (.034, .035), (.044, 0), (.034, -.032), (0, -.045)], S.mat('badm', '#4a4f5c', .35, Coat_Weight=.6), 28, par=D[i]) for i in range(16)]; dv = [(r.uniform(0, 6.283), r.uniform(.5, 1.5), r.uniform(1.2, 2.6)) for _ in D]
    gf = K.empty('gift', (1.55, 1.2, 0)); S.soft('gfb', [brick((.62, .55, .50), (0, 0, .25))], 'plum', (2500, .02, 1.2, .0028), .035, 3, par=gf); S.merge('gfr', [tube([(x, -.30, z) for x, z in q], .03, 7) for q in ([(0, .02), (0, .52)], [(-.31, .27), (.31, .27)][:0] or [(0, .5), (0, .53)])] + [tube([(0, y, .515) for y in (-.28, .28)], .03, 7)] + [tube(bez((0, -.02, .52), (s * .26, -.05, .78), (s * .30, -.05, .55), (0, -.02, .53)), .028, 7) for s in (-1, 1)], 'gold', par=gf)
    S.table((-1.45, 1.2, 0), .75, .6, .62, round_=True); pl = K.empty('pl', (-1.45, 1.08, .62)); K.lathe('plt', [(0, 0), (.14, 0), (.24, .035), (.23, .045), (.14, .012), (0, .012)], S.mat('plm', '#f2ecdc', .3, Coat_Weight=.4), 60, par=pl); S.merge('crb', [egg((*q, .02), (.014, .012, .010)) for q in r.uniform(-.10, .10, (9, 2))], '#c98a3c', par=pl); dor = K.empty('door', (2.05, 1.97, 0)); K.box('drd', (.95, .08, 2.15), S.wood('#a8693a'), .03, par=dor, loc=(0, 0, 1.07)); [K.box('drp', (.70, .02, .80), S.wood('#c98f56'), .02, par=dor, loc=(0, -.05, z)) for z in (.60, 1.55)]; K.lathe('knb', [(0, .07), (.045, .055), (.04, 0), (0, 0)], S.felt('gold'), 24, par=dor, rot=(math.pi / 2, 0, 0), loc=(-.36, -.06, 1.05)); S.shelf((-.45, 1.85, 1.95)); S.lamp((-.45, 1.80, 1.98), .5, 1., 14)
    def eleph(x, y, a, flat=0., ears=1., k=.62):
        el.at(x, y, .01, a); el.e.scale = (k * (1 + .28 * flat), k * (1 + .28 * flat), k * (1 - .80 * flat))
        for j, s in el.ear: j.scale = (1, ears, ears)
        return el
    def bowl(z=0., x=0., y=-.05, stand=False): BW['e'].location = (x, y, z + (.46 if stand else 0)); tb.location = (x, y, 0 if stand else -9)
    def drops(t, c, mode='splash', dark=False, n=16, top=1.0, bot=.5, w=.12, f=1.):
        n = max(0, n)
        for i, (o, (a, v, h)) in enumerate(zip(D, dv)):
            show(o, i < n); dk_ = dark and i < n
            if mode == 'splash': q = (t * f + (i % 4) * .04) % 99; z = c[2] + h * q - 4.9 * q * q; o.location = (c[0] + v * .75 * math.cos(a) * q, c[1] - abs(v * .6 * math.sin(a) * q) , z); o.rotation_euler = (0, 0, 0); show(o, i < n and q < .75 and z > .1)
            else: q = (t * .9 * f + i / max(1, n)) % 1; o.location = (c[0] + w * math.cos(a * 3), c[1] + w * .5 * math.sin(a * 5), mix(top, bot, q * q))
            bad[i].hide_render = not dk_; o.hide_render = o.hide_render or dk_
    def base(t):
        g.at(0, 11).stand().look().wave().ears().face(.6, 0, t); g.breathe(t); pa.at(0, 14).stand().look().wave().ears().face(.6, 0, t); pa.e.scale = (1.35,) * 3; pa.breathe(t); eleph(0, 12, 0); F.location = (0, 12, 0); F.rotation_euler = (0, 0, 0); BW['e'].location = (0, 12, 0); tb.location = (0, 12, -9); [show(o, False) for o in D]; S.ripple(BW, t, .004); sock(True)
    def sock(on): [setattr(o, 'hide_render', not on) for o in socks]
    return dict(S=S, g=g, pa=pa, el=el, eleph=eleph, F=F, bowl=bowl, drops=drops, BW=BW, base=base, sock=sock)
def _f(T, t, u, L): q = min(1, max(0, (u - .10) / .16)); z = mix(2.6, .10, q * q); T['F'].location = (-.02, -.70, z + .10 * bump(u, .30, .2)); T['F'].rotation_euler = (0, 0, US + .35); fl = ease(.22, .27, u); T['eleph'](.0, -.80, US + .5, fl).face(.6 if u < .2 else 0, 0, t); T['el'].look(.2, .4 * ease(.0, .12, u) * (1 - fl)).ears(.5 * fl)
V(400, 'hn', ((.1, -3.4, .55), (.0, -.3, .98)), ((.05, -3.0, .5), (.0, -.3, .90)), secs=1.4, step=2, f=_f)
def _f(T, t, u, L): T['eleph'](.15, -1.05, US + .5, .95).face(0, 0, t); T['g'].at(-.42, -.45, 0, US + .55).look(.1, -.40 + .55 * ease(.55, .8, u)).face(.05, 0, t, .5 if .55 < u < .9 else None).wave(.4, .4, .3, .3).ears(-.3)
V(401, 'hn', ((.0, -3.4, 1.15), (-.05, 0, 1.05)), ((.0, -3.0, 1.1), (-.05, 0, .98)), focus=(-.2, -.7, .6), secs=2., f=_f)
def _f(T, t, u, L): p = T['pa'].at(-.25, -.2, 0, US + .25); p.look(.1, -.35).face(.1, 0, t, .3 if u > .5 else None).ears(-.7 * ease(.3, .6, u)).wave(.8 * ease(.3, .6, u), .2, .1, .3); j, s = p.foot[1]; j.rotation_euler = (0, -.75, 0); j.location.z += .10; j.location.x += .12; T['eleph'](-.05, -.85, US + .3, .95).face(0, 0, t); T['g'].at(1.05, -.45, 0, US - .9).look(.1, .25).face(0, 0, t)
V(402, 'hn', ((.2, -4.2, 1.1), (.1, 0, 1.45)), ((.2, -3.9, 1.1), (.1, 0, 1.42)), secs=2.2, f=_f)
def _wash(T, t, yaw=0.): T['sock'](False); T['bowl'](stand=True, y=-.95); return T['pa'].at(0, .02, 0, US + yaw)
def _f(T, t, u, L): p = _wash(T, t); p.look(0, -.15).face(.6, 0, t).wave(.9 * ease(.4, .8, u), .9 * ease(.4, .8, u), .05, .05); T['g'].at(1.25, -.35, 0, US - .7).look(-.1, .1).face(.4, 0, t)
V(403, 'hn', ((.3, -4.7, 1.25), (.15, 0, 1.55)), ((.2, -4.3, 1.2), (.1, 0, 1.45)), secs=3.6, f=_f)
def _f(T, t, u, L): p = _wash(T, t); p.look(0, -.05).face(.8, 1 if u > .35 else 0, t).wave(2.1, 2.1, -.12, -.12).ears(.5 * bump(u, .35, .3)); T['drops'](max(0, t - .35 * L), (0, -.55, 1.45), n=16 if u > .35 else 0)
V(404, 'hn', ((.0, -2.9, 1.5), (0, 0, 1.62)), ((0, -2.7, 1.5), (0, 0, 1.6)), secs=1.4, step=2, f=_f)
def _f(T, t, u, L): p = _wash(T, t, .0); p.look(.55 * ease(.15, .35, u) - .55 * ease(.55, .7, u), -.10).face(.4, 0, t).wave(.4, .4, .1, .1); T['drops'](t, (0, -.47, 0), 'drip', n=7, top=1.15, bot=.74, w=.10)
V(405, 'hn', ((-.35, -3.3, 1.4), (.25, 0, 1.52)), ((-.25, -3.1, 1.4), (.2, 0, 1.45)), secs=3.6, f=_f)
def _f(T, t, u, L): p = _wash(T, t); p.look(0, -.35).face(.7, 0, t).wave(1.1 + .12 * math.sin(t * 14), 1.1 - .12 * math.sin(t * 14), -.30, -.30); T['drops'](max(0, t - .3 * L), (0, -.75, .95), n=16 if u > .3 else 0)
V(406, 'hn', ((.1, -2.9, 1.35), (0, 0, 1.38)), ((.1, -2.7, 1.3), (0, 0, 1.32)), secs=1.4, step=2, f=_f)
def _f(T, t, u, L): p = _wash(T, t); p.look(-.65 * ease(.1, .3, u) + .65 * ease(.6, .75, u), -.1).face(.15, 0, t).wave(1.15, 1.15, -.12, -.12).ears(-.4 * ease(.2, .4, u)); T['drops'](t, (0, -.72, 0), 'drip', n=7, top=.95, bot=.74, w=.17)
V(407, 'hn', ((.4, -3.2, 1.4), (-.25, 0, 1.48)), ((.3, -3.0, 1.35), (-.22, 0, 1.42)), secs=3.6, f=_f)
def _tub(T, t, u): T['sock'](False); T['bowl'](x=0, y=-.78); p = T['pa'].at(0, .0, 0, US); T['S'].D.objects; q = ease(.1, .32, u); return p
def _f(T, t, u, L): p = _tub(T, t, u); q = ease(.05, .30, u); j, s = p.foot[1]; j.location.x += .32 * q; j.location.z += .22 * math.sin(math.pi * q) + .10 * q; p.look(0, -.45).face(.8, 0, t).wave(.5, .5, .4, .4); T['drops'](max(0, t - .3 * L), (.0, -.72, .30), n=16 if u > .3 else 0)
V(408, 'hn', ((.2, -3.7, .95), (0, 0, 1.08)), ((.15, -3.4, .9), (0, 0, 1.0)), secs=1.4, step=2, f=_f)
def _f(T, t, u, L): p = _tub(T, t, u); j, s = p.foot[1]; j.location.x += .32; j.location.z += .30; p.look(.45, -.40).face(.05, 0, t).ears(-.6).wave(.2, .2); T['drops'](t, (-.05, -.70, 0), 'drip', n=6, top=.42, bot=.24, w=.10); T['eleph'](.80, -1.15, US - .5, .95).face(0, 0, t)
V(409, 'hn', ((.3, -3.6, .85), (.2, 0, 1.05)), ((.35, -3.2, .8), (.25, 0, .98)), secs=3.6, f=_f)
def _f(T, t, u, L): T['bowl'](stand=True, y=-.55); T['drops'](t * .5, (0, -.55, 0), 'drip', n=1, top=1.6, bot=.72, w=0.)
V(410, 'hn', ((.20, -1.95, 2.10), (0, -.55, .66)), ((.05, -1.80, 1.92), (0, -.56, .68)), focus=(0, -.6, .75), secs=4.6, f=_f)
def _f(T, t, u, L): T['bowl'](stand=True, y=-.55); T['drops'](t * .55, (0, -.62, 0), 'drip', dark=True, n=5, top=1.42, bot=.76, w=.15)
V(411, 'hn', ((.0, -2.0, 1.15), (0, -.3, 1.22)), ((.0, -1.75, 1.12), (0, -.3, 1.16)), focus=(0, -.65, 1.1), secs=4., step=2, f=_f)
def _f(T, t, u, L): T['bowl'](stand=True, y=-.75); T['g'].at(0, .0, .32, US).look(.15 * math.sin(t * 1.4), -.38).face(.7 + .3 * ease(.5, .8, u), 0, t, .5 if .5 < u < .9 else None).wave(1.1, 1.1, .25, .25); T['drops'](t, (0, -.75, 0), 'drip', n=1 if t < 1. else 0, top=1.5, bot=.70, w=0.)
V(412, 'hn', ((.0, -2.4, 1.75), (0, 0, 1.32)), ((.0, -2.15, 1.65), (0, 0, 1.28)), focus=(0, -.2, 1.2), secs=3., f=_f)
def _f(T, t, u, L): T['eleph'](.0, -1.15, US + .4, .95).face(0, 0, t)
V(413, 'hn', ((.0, -2.5, .35), (0, 0, .72)), ((.0, -2.2, .3), (0, 0, .62)), focus=(0, -1.15, .15), secs=2., f=_f)
def _f(T, t, u, L): p = T['pa'].at(1.0, .85, 0, US - .35); p.look(.25, .0).face(.3, 0, t).wave(.2, 1.75 + .28 * max(0, math.sin(t * 13)), .1, .45); T['g'].at(-.45, -.75, 0, US + 1.7).look(.5, .15).face(.1, 0, t)
V(414, 'hn', ((.1, -4.0, 1.15), (.3, 0, 1.42)), ((.2, -3.7, 1.15), (.4, 0, 1.4)), focus=(.6, .3, 1.2), secs=1.2, f=_f)
def _f(T, t, u, L): p = T['pa'].at(.55, -.45, 0, US - .55).sit(1); p.look(-.2, -.22 + .10 * math.sin(t * 2)).face(.15 + .35 * u, 0, t, .3 if u < .3 else None).ears(-.6 + .5 * u).wave(.5, 1.5 * ease(.35, .5, u), .1, -.15); T['g'].at(-.62, -.75, 0, US + .65).sit(1).look(.15, .25).face(.1 + .5 * u, 0, t); T['eleph'](-.05, -1.35, US + .3, .95).face(0, 0, t)
V(415, 'hn', ((.1, -4.0, 1.05), (0, 0, 1.22)), ((.1, -3.4, 1.0), (.05, 0, 1.12)), secs=4.8, f=_f)
def _f(T, t, u, L): q = ease(.12, .45, u); e_ = 1 + .75 * out(.55, .75, u) + .12 * math.exp(-max(0, u - .7) * 14) * math.sin((u - .7) * 60) * (u > .7); T['eleph'](.0, -1.20, US + .15, .95 * (1 - q), e_).face(.2 + .8 * q, 0, t).ears(.2 * math.sin(t * 7) * (u > .7)); T['g'].at(-.92, -.70, 0, US + .75).sit(1).look(.1, -.1).face(1, 0, t).wave(1.2, .9, -.05, .1); T['pa'].at(.95, -.35, 0, US - .7).sit(1).look(-.1, -.2).face(.9, 0, t).wave(.9, 1.1, .1, -.05)
V(416, 'hn', ((.0, -3.7, .85), (0, 0, 1.02)), ((.0, -3.2, .75), (0, 0, .92)), secs=3.2, step=2, f=_f)
def _f(T, t, u, L): p = T['pa'].at(-1.0 + 1.5 * u, -.15, 0, .18 + US * .45); q = t * 5.2; p.b.location.z += .07 + .05 * abs(math.sin(q)); p.b.rotation_euler = (.10 * math.sin(q), .06, 0); [(setattr(j, 'rotation_euler', (0, .55 + .25 * math.sin(q + (0 if s > 0 else math.pi)), 0)), setattr(j.location, 'z', .10 + .16 * max(0, math.sin(q + (0 if s > 0 else math.pi))))) for j, s in p.foot]; p.look(-.35, -.18).face(.7, 0, t).wave(.4, .4, 1.1, 1.1); T['eleph'](.95, -1.35, US - .4, 0., 1.75, .50).face(1, 0, t); T['eleph']
V(417, 'hn', ((.05, -4.3, .95), (0, 0, 1.38)), ((.15, -4.1, .95), (.1, 0, 1.35)), secs=3.6, step=2, f=_f)
