# I was the last date (numbers 430 to 449): told by a date. The people of the story are not shown, nor their hands: the door, the plate, a cloth that carries him, and the stones that are left.
@stage
def sr(b, K):
    S = Box(b, K); S.light('room', (0, 0, .5)); S.sun.data.energy = 1.2; S.fill.data.energy = 110; r = np.random.default_rng(5); X, Z_ = np.meshgrid(np.linspace(-4, 4, 160), np.linspace(0, 7, 120)); mud = S.felt('#b9c4ab'); K.flat('wall', [[(-4, 0), (4, 0), (4, 7), (-4, 7)], [(.75, 0), (.75, 1.9), (1.0, 2.15), (1.35, 2.25), (1.70, 2.15), (1.95, 1.9), (1.95, 0)]], .3, .02, mud, loc=(0, 2.0, 0), rot=(math.pi / 2, 0, 0)); fy = .9 * noise(X * .7, Z_ * .7, 4, 3); K.box('floor', (12, 12, .1), S.felt('#d9bd92'), 0, loc=(0, 0, -.06)); S.merge('straw', [fuzz(np.stack([r.uniform(-3.2, 3.2, 26000), r.uniform(-3.6, 1.8, 26000), 0 * r.random(26000)], 1), np.tile((0., 0., 1.), (26000, 1)), .035, .004, r, wild=1.8)], '#ecdcb8')
    mw = S.wood('#d9bf86', .8); [K.box('mat', (.055, 1.9, .018), mw if i % 2 else S.wood('#c7a868', .8), .006, loc=(-.95 + .062 * i, -.55, .012)) for i in range(31)]; S.stitches([(x, -1.42, .024) for x in np.linspace(-.95, .92, 20)], 'coral', .08, .4, .012); S.stitches([(x, .32, .024) for x in np.linspace(-.95, .92, 20)], 'coral', .08, .4, .012)
    pl = K.empty('plate'); K.lathe('pl', [(0, .0), (.34, 0), (.56, .075), (.545, .09), (.34, .022), (0, .022)], S.mat('plm', '#efe6d2', .35, bump=(8, .15, .006), Coat_Weight=.3), 90, par=pl); K.lathe('ring', [(.40, .036), (.44, .048), (.46, .052)], S.felt('teal'), 80, par=pl); D = [date(S, i, 1.) for i in range(3)]; st = [S.merge('stone', [rod([(-.07, 0, 0), (.07, 0, 0)], .026)], S.wood('#8a5a34', .6)) for _ in range(3)]; out_ = K.box('sky', (3, .05, 5), S.mat('dsky', '#ffe7b8', .9, emit=1.5), 0, loc=(1.35, 3.6, 1.6)); lg = K.area((1.35, 2.9, 1.7), (.6, -.6, 0), 1.0, 120, '#ffd89a'); lg.visible_camera = False
    dr = K.empty('door', (1.95, 1.84, 0)); K.box('dd', (1.26, .07, 2.34), S.wood('#8a5a34'), .02, par=dr, loc=(-.60, 0, 1.17)); [K.box('dp', (1.10, .03, .10), S.wood('#6f4526'), .01, par=dr, loc=(-.60, -.045, z)) for z in (.35, 1.65)]; K.lathe('dk', [(.05, .03), (.075, .03), (.075, .05), (.05, .05), (.05, .03)], S.mat('iron', '#4a4540', .5, 1), 30, par=dr, loc=(-1.05, -.05, 1.0), rot=(math.pi / 2, 0, 0)); sn = []
    for s in (-1, 1): e = K.empty('sandal', (1.20 + s * .13, 1.25, .02)); e.rotation_euler = (0, 0, s * .12); K.flat('sole', [[(.085 * math.cos(a) * (1 + .18 * math.sin(a)), .19 * math.sin(a)) for a in np.linspace(0, 6.283, 30, endpoint=False)]], .028, .01, S.felt('#8a5f3a'), par=e); S.merge('strp', [tube(bez((-.08, -.02, .02), (0, .07, .14), (.08, -.02, .02)), .014, 6), tube([(0, .12, .02), (0, .05, .08)], .010, 6)], 'brown', par=e); sn.append(e)
    bs = K.empty('bask', (.62, 1.05, 0)); S.merge('bkt', [tube([((.20 + .05 * math.sin(math.pi * i / 9)) * math.cos(a), (.20 + .05 * math.sin(math.pi * i / 9)) * math.sin(a), .03 + .036 * i) for a in np.linspace(0, 6.283, 40)], .021, 6) for i in range(10)], '#c7a868', par=bs); K.lathe('bkb', [(0, .02), (.2, .02)], S.felt('#8a6a3a'), 30, par=bs)
    cl = S.sheet((-1, 1), (-.36, .36), 60, 24, '#5d9a94', .02); sp = S.K.area((0, -1.0, 4.2), (0, -.5, 0), .5, 0, '#ffe2b0'); sp.visible_camera = False; S.shelf((-1.6, 1.72, 1.65), .8); S.lamp((-1.6, 1.68, 1.68), .5, 1., 16)
    halves = []
    for s in (-1, 1): e = K.empty('half'); a = np.linspace(-math.pi / 2, math.pi / 2, 40); z = np.linspace(0, math.pi, 40); AA, ZZ = np.meshgrid(a, z); K.grid('hf', s * .20 * np.sin(ZZ) ** .85 * np.cos(AA), .20 * np.sin(ZZ) ** .85 * np.sin(AA), .30 * np.cos(ZZ), D[2].b.children[0].data.materials[0] if D[2].b.children and D[2].b.children[0].data else S.felt('brown'), par=e); K.lathe('in', [(0, .0), (.93, 0), (1, -.02)], S.mat('flesh', '#d08a3e', .5, Subsurface_Weight=.2), 40, par=e, rot=(0, s * math.pi / 2, 0)).scale = (.295, .195, .1); j = K.empty('he', (s * .070, -.172, .060), e); j.rotation_euler = (0, 0, US + s * .3); K.lathe('bd', [(0, .018), (.018, .014), (.028, .002), (.027, -.02)], S.bead, 24, par=j, rot=RX); K.lathe('sk', [(0, .008), (.006, .005), (.008, 0)], S.spark, 12, par=j, loc=(.014, -.008, .010), rot=RX); S.merge('hm', [tube([(s * x, -.188 + .6 * x * x, -.10 + 3. * x * x) for x in np.linspace(.012, .085, 7)], .009, 6)], S.thread, par=e); halves.append((e, s))
    def sling(x, y, z, w=.0, k=1.):  # a cloth held high on both sides, out of the picture; he sits in its fold
        X, Y = cl['X'], cl['Y']; ax = np.abs(X); cl['put']((X * k * (.62 + .42 * np.clip(ax - .30, 0, 1)) + .02 * np.sin(X * 7), Y * (1 - .35 * ax), .02 + 5.2 * np.clip(ax - .28, 0, 1) ** 1.25 + .05 * np.cos(Y * 5) - .10 * (Y / .36) ** 2 * (ax < .5) * 0 + .02 * np.sin(X * 11 + Y * 6))); cl['o'].location = (x, y, z); cl['o'].rotation_euler = (0, w, 0)
    def base(t):
        [d.at(0, 11 + i).look().face(.6, 0, t) for i, d in enumerate(D)]; [(setattr(d.b, 'rotation_euler', (0, 0, 0)), setattr(d.b, 'scale', (1, 1, 1))) for d in D]; [setattr(o, 'location', (0, 12, 0)) for o in st]; pl.location = (0, -.62, .03); dr.rotation_euler = (0, 0, 0); lg.data.energy = 0; cl['o'].location = (0, 14, 0); sp.data.energy = 0; [setattr(e, 'location', (0, 13, 0)) for e, _ in halves]; [setattr(e, 'location', (1.20 + s * .13, 12, .02)) for e, s in zip(sn, (-1, 1))]; bs.location = (0, 12, 0); S.fill.data.energy = 110; bs.rotation_euler = (0, 0, 0)
    def door(q): dr.rotation_euler = (0, 0, 1.75 * q); lg.data.energy = 260 * q
    def hop(d, t, f=7., g=.05): d.b.location.z = .30 + g * abs(math.sin(t * f)); d.b.rotation_euler = (.10 * math.sin(t * f), 0, 0)
    return dict(S=S, D=D, st=st, pl=pl, door=door, sling=sling, base=base, sp=sp, halves=halves, sn=sn, bs=bs, hop=hop, cl=cl)
PZ = .055
def _arms(d, a, b=None):
    for j, s in d.arm: j.rotation_euler = (s * (a if s > 0 else (a if b is None else b)), 0, 0)
def _f(T, t, u, L): d = T['D'][2].at(0, -.62, PZ, US); d.look(.12 * math.sin(t * 1.5), 0, .06 * math.sin(t * 2.3)).face(.9, 0, t, .3 + .5 * abs(math.sin(t * 7)) if u < .8 else None); T['sp'].data.energy = 90; T['S'].fill.data.energy = 45; T['hop'](d, t, 5., .02); _arms(d, .5, 2.4 + .4 * math.sin(t * 9) if u < .35 else .5)
V(430, 'sr', ((0, -2.7, .55), (0, 0, .92)), ((0, -2.2, .5), (0, 0, .82)), focus=(0, -.7, .35), secs=4.4, f=_f)
def _f(T, t, u, L):
    for i, (d, x) in enumerate(zip(T['D'], (-.42, .42, 0))): q = 1 if i == 2 else out(.02 + .1 * i, .45 + .1 * i, u); xx = mix(x * 4.2, x * .72, q); d.at(xx, -.60 + (.02 if i < 2 else -.06), PZ, US - x * .5).face(1, 0, t).look(-x * .4 if i < 2 else .3 * math.sin(t * 3)); d.b.rotation_euler = ((xx - x * .72) * -5, 0, 0); i < 2 and q > .98 and T['hop'](d, t, 6., .02)
V(431, 'sr', ((0, -2.7, .60), (0, 0, .92)), ((0, -2.9, .6), (0, 0, .95)), focus=(0, -.7, .35), secs=2., step=2, f=_f)
def _f(T, t, u, L): T['door'](ease(.08, .45, u)); [setattr(e, 'location', (1.28 + s * .13, 1.35 - .0, .02)) for e, s in zip(T['sn'], (-1, 1))]; T['pl'].location = (-.55, -.55, .03); [d.at(-.55 + x, -.55, PZ, US + 1.1).look(.2, .15).face(.4, 0, t, .4 if u > .4 else None) for d, x in zip(T['D'], (-.24, .06, .30))]
V(432, 'sr', ((-.1, -4.2, 1.1), (.4, 1, 1.35)), ((.1, -3.6, 1.05), (.55, 1, 1.25)), focus=(.9, 1.2, .5), secs=3., f=_f)
def _f(T, t, u, L): T['door'](1); T['bs'].location = (.80, .95, .0); T['bs'].rotation_euler = (1.25, 0, .5); T['bs'].location.z = .22; [setattr(e, 'location', (1.35 + s * .13, 1.15, .02)) for e, s in zip(T['sn'], (-1, 1))]
V(433, 'sr', ((.6, -1.9, .95), (.95, 1, .92)), ((.75, -1.4, .85), (1.0, 1, .80)), focus=(1.0, 1.0, .2), secs=3.2, f=_f)
def _f(T, t, u, L): T['door'](1); q = ease(.0, .5, u); x, y = mix(-.3, .55, q), mix(-.6, .25, q); T['pl'].location = (x, y, .03); [d.at(x + dx, y - .02 * i, PZ, US).look(.1 * math.sin(t * 4 + i), .2).face(.9, 0, t) for i, (d, dx) in enumerate(zip(T['D'], (-.29, .29, 0)))]; T['bs'].location = (1.45, 1.05, 0); [setattr(e, 'location', (1.05 + s * .13, 1.3, .02)) for e, s in zip(T['sn'], (-1, 1))]
V(434, 'sr', ((.1, -3.4, .9), (.4, .5, 1.15)), ((.35, -2.7, .8), (.55, .5, 1.02)), focus=(.4, .2, .3), secs=2.8, f=_f)
def _fall_in(T, t, u, i, gone):
    """the date hops into the cloth and is lifted away; its stone comes back to the plate"""
    D = T['D']; T['pl'].location = (0, -.62, .03)
    for k_, d in enumerate(D):
        if k_ in gone: continue
        d.at((-.29, .29, 0)[k_], -.62, PZ, US).look((.4, -.4, 0)[i] if k_ != i else 0, .1).face(.9, 0, t)
    s = (-1, 1)[i]; q = ease(.05, .30, u); z = ease(.35, .62, u) * 2.6; x = mix(s * .29, s * .98, q); d = D[i]; d.at(x, -.70, PZ + .35 * math.sin(math.pi * q) + z, US).face(1, 0, t, .4 if u < .4 else None); T['sling'](s * .98, -.70, .02 + z, 0, .5)
    for g in gone: T['st'][g].location = ((-.29, .29, 0)[g], -.62, .09); T['st'][g].rotation_euler = (0, 0, .4 + g)
    if u > .74: k = min(1, (u - .74) / .14); T['st'][i].location = (s * .29, -.62, .09 + 1.6 * (1 - k * k)); T['st'][i].rotation_euler = (0, 3 * (1 - k), .4 + i)
def _f(T, t, u, L): _fall_in(T, t, u, 0, ())
V(435, 'sr', ((0, -3.1, .75), (0, 0, 1.05)), ((0, -2.9, .7), (0, 0, 1.0)), focus=(0, -.7, .4), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): _fall_in(T, t, u, 1, (0,))
V(436, 'sr', ((0, -3.0, .75), (0, 0, 1.02)), ((0, -2.8, .7), (0, 0, .98)), focus=(0, -.7, .4), secs=2.4, step=2, f=_f)
def _alone(T, t): [(setattr(T['st'][g], 'location', ((-.29, .29)[g], -.62, .09)), setattr(T['st'][g], 'rotation_euler', (0, 0, .4 + g))) for g in (0, 1)]; return T['D'][2].at(0, -.64, PZ, US)
def _f(T, t, u, L): d = _alone(T, t); d.look(.35 * math.sin(t * 2.2), .1).face(.9, 0, t, .5 if u < .35 else None); _arms(d, .6, 2.0 if u < .5 else .6)
V(437, 'sr', ((0, -2.5, .55), (0, 0, .86)), ((0, -2.1, .5), (0, 0, .78)), focus=(0, -.7, .35), secs=2.4, f=_f)
def _f(T, t, u, L): z = 2.35 * ease(0, .92, u); d = T['D'][2].at(0, -.72, z + .06, US); d.look(.1 * math.sin(t * 3), .35).face(1, 0, t, .6 if u > .3 else None); T['sling'](0, -.70, z, .05 * math.sin(t * 2.5)); d.b.rotation_euler = (.08 * math.sin(t * 2.5), 0, 0); _arms(d, 1.9 + .3 * math.sin(t * 8))
V(438, 'sr', ((0, -2.9, .6), (0, 0, .92)), ((0, -2.6, 2.55), (0, 0, 2.95)), focus=(0, -.7, 1.4), secs=3.6, step=2, f=_f)
def _f(T, t, u, L): z = 2.35; d = T['D'][2].at(0, -.72, z + .06, US); q = ease(.30, .45, u); d.look(.45 * q * math.sin(t * 1.5 + 1), -.25 * q).face(1 - .8 * q, 0, t); T['sling'](0, -.70, z, .015 * math.sin(t * 2.)); _arms(d, .9)
V(439, 'sr', ((0, -2.6, 2.6), (0, 0, 3.0)), ((0, -2.2, 2.6), (0, 0, 2.88)), focus=(0, -.7, 2.7), secs=4.2, f=_f)
def _f(T, t, u, L): z = 2.35 * (1 - ease(.0, .9, u)); d = T['D'][2].at(0, -.72, z + .06, US); d.look(0, -.2).face(.4, 0, t); T['sling'](0, -.70, z, .04 * math.sin(t * 3)); _arms(d, 1.6)
V(440, 'sr', ((0, -2.6, 2.6), (0, 0, 2.95)), ((0, -2.8, .65), (0, 0, .95)), focus=(0, -.7, 1.4), secs=1.8, step=2, f=_f)
def _f(T, t, u, L):
    if u < .5: d = _alone(T, t); d.face(.5, 1 if .3 < u else 0, t); d.b.scale = (1, 1 + .35 * ease(.25, .5, u), 1 - .10 * ease(.25, .5, u))
    else: _alone(T, t).at(0, 12); [(setattr(e, 'location', (s * (.02 + .16 * out(.5, .7, u)), -.64, PZ + .30 + .12 * bump(u, .5, .25))), setattr(e, 'rotation_euler', (0, s * .18 * out(.5, .7, u), 0))) for e, s in T['halves']]
V(441, 'sr', ((0, -2.4, .55), (0, 0, .82)), ((0, -2.2, .5), (0, 0, .78)), focus=(0, -.7, .35), secs=2.2, step=2, f=_f)
def _f(T, t, u, L):
    _alone(T, t).at(0, 12)
    for i, (e, s) in enumerate(T['halves']): q = ease(.05 + .42 * i, .45 + .42 * i, u); x = mix(s * .18, s * .85, q); e.location = (x, -.68, PZ + .30 - .06 * q + .18 * math.sin(math.pi * q)); e.rotation_euler = (0, s * .18 * (1 - q), 0)
    T['sling'](.85, -.70, -.05) if 0 else None
V(442, 'sr', ((0, -2.9, .6), (0, 0, .9)), ((0, -2.9, .6), (0, 0, .9)), focus=(0, -.7, .35), secs=2.4, step=2, f=_f)
def _stones(T): [(setattr(o, 'location', (x, y, .09)), setattr(o, 'rotation_euler', (0, 0, a))) for o, (x, y, a) in zip(T['st'], ((-.29, -.62, .4), (.25, -.55, 1.4), (.02, -.78, -.3)))]
def _f(T, t, u, L): _stones(T)
V(443, 'sr', ((0, -2.3, 1.1), (0, -.3, .60)), ((0, -2.0, 1.0), (0, -.3, .52)), focus=(0, -.65, .1), secs=2., f=_f)
def _f(T, t, u, L): _stones(T); T['door'](1); T['sp'].data.energy = 60 * ease(.3, .9, u); [setattr(e, 'location', (1.28 + s * .13, 12, .02)) for e, s in zip(T['sn'], (-1, 1))]
V(444, 'sr', ((-.35, -3.6, 1.2), (.30, .3, 1.35)), ((-.1, -3.0, 1.1), (.25, .3, 1.18)), focus=(0, -.6, .1), secs=5., f=_f)
def _f(T, t, u, L): d = T['D'][2].at(0, -.62, PZ, US); T['sp'].data.energy = 90; T['S'].fill.data.energy = 45; T['hop'](d, t, 9. if u < .5 else 4., .10 if u < .5 else .02); d.look(.1 * math.sin(t * 3), .1).face(1, 0, t, .3 + .6 * abs(math.sin(t * 7)) if u < .85 else None); _arms(d, 2.4 + .3 * math.sin(t * 12) if u < .45 else 1.2)
V(445, 'sr', ((0, -2.6, .55), (0, 0, .92)), ((0, -2.1, .5), (0, 0, .80)), focus=(0, -.7, .35), secs=3.6, step=2, f=_f)
@stage
def sr2(b, K):
    S = Box(b, K); S.light('room', (0, 0, .9)); S.room('#dcc7d0', win=(-1.7, 1.95), rug=('teal', 'linen'), rugat=(0, -.5, 1.8), dots='#a8879a', paper='sprigs'); g = rabbit(S, k=0); ma = rabbit(S, '#d9b088', dress='coral', who='mama', k=3); bk = []
    for s, c in ((-1, .72), (1, 1.18)): e = K.empty('bisc'); a = np.linspace(-math.pi / 2, math.pi / 2, 30); K.flat('bs', [[(s * .13 * math.cos(q), .13 * math.sin(q)) for q in a]], .035, .012, S.mat('bis', '#d39a52', .8, bump=(20, .5, .01)), par=e, rot=(math.pi / 2, 0, 0)); S.merge('bc', [egg((s * x, -.026, z), (.016, .008, .016)) for x, z in ((.05, .05), (.08, -.02), (.04, -.07))], 'dark', par=e); e.scale = (c,) * 3; bk.append((e, s))
    S.shelf((1.75, 1.85, 1.8)); S.lamp((1.75, 1.80, 1.83), .5, 1., 14)
    def base(t): g.at(-.55, -.55, 0, US + .55).stand().sit(1).look().wave().face(.8, 0, t); ma.at(.55, -.35, 0, US - .55).stand().sit(1).look(-.1, -.1).wave().face(.8, 0, t); ma.e.scale = (1.22,) * 3; g.breathe(t)
    return dict(S=S, g=g, ma=ma, bk=bk, base=base)
def _f(T, t, u, L): q = out(.28, .42, u); w = ease(.58, .85, u); T['g'].wave(1.25, 1.25 + .1 * w, -.28 + .45 * w, -.28).look(.1 + .3 * w, -.1 + .3 * w); T['ma'].face(.6 + .4 * w, 1 if u > .9 else 0, t).wave(.3, 1.1 * w, .1, .0); (e0, _), (e1, _) = T['bk']; e0.location = (-.42 - .05 * q, -1.02, .52); e1.location = (mix(-.42 + .05 * q, .28, w), mix(-1.02, -.88, w), .52 + .06 * w + .05 * math.sin(math.pi * w)); [setattr(e, 'rotation_euler', (0, s * .15 * q, .3)) for e, s in T['bk']]
V(446, 'sr2', ((.0, -3.6, 1.0), (0, 0, 1.18)), ((.0, -2.9, .9), (0, 0, 1.02)), secs=4.6, step=2, f=_f)
