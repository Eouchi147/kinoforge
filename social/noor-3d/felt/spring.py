# The baby and the water (numbers 750 to 779): an empty valley, one tree, two hills. Hagar, her baby and the angel are never shown, and no small animal may be taken for them: wind and dust run between the hills, seven pebbles count, listen and jump.
def _tree(S, x, y):
    """the one tree of the valley, flat on top; its crown can turn and lean"""
    K = S.K; r = np.random.default_rng(6); e = K.empty('tree', (x, y, 0)); S.merge('tr', [tube(bez((0, 0, 0), (.06, 0, .5), (-.05, 0, .95), (.02, 0, 1.25)), np.linspace(.10, .065, 12), 9)], S.felt('#96714a'), par=e); c = K.empty('crown', (.02, 0, 1.22), e); S.merge('br', [tube(bez((0, 0, 0), (a * .5, b * .5, .20), (a, b, .42)), np.linspace(.055, .025, 12), 7) for a, b in ((-.55, .05), (.58, -.05), (-.15, -.35), (.2, .35))], S.felt('#96714a'), par=c); S.merge('lv', [p for a, b, z, k in ((-.62, .05, .52, .42), (.62, -.05, .55, .40), (0, 0, .66, .50), (-.25, -.32, .56, .36), (.30, .30, .58, .38), (.30, -.28, .60, .34)) for p in tuftball(r, (a, b, z), (k, k * .85, k * .42))], '#7f9142', par=c); return dict(e=e, c=c)
def _tent(S, x, y, k, c, a=0.):
    K = S.K; e = K.empty('tent', (x, y, 0)); e.scale = (k,) * 3; e.rotation_euler = (0, 0, a); u = np.linspace(0, 1, 20); v = np.linspace(-1, 1, 30); U, W = np.meshgrid(u, v); zz = 1.25 * (1 - U ** .85) - .06 * np.sin(U * math.pi); [S.cloth('tc', s * (.95 * U), .85 * W * (1 - .10 * (1 - U)), zz + .02 * np.sin(W * 9) * U, c, .03, (5000, .02), par=e) for s in (-1, 1)]; gm = S.mat('tin', '#ffbe66', .9, emit=1.3); K.flat('td', [[(-.88, .02), (.88, .02), (0, 1.16)]], .02, 0, S.felt('#d9b98a'), par=e, loc=(0, -.78, 0), rot=(math.pi / 2, 0, 0)); g = K.flat('tg', [[(-.24, .02), (.24, .02), (0, .78)]], .02, 0, gm, par=e, loc=(0, -.81, 0), rot=(math.pi / 2, 0, 0)); S.merge('tp', [rod([(0, -.84, 0), (0, -.84, 1.36)], .028)], S.wood(), par=e); return dict(e=e, g=gm)
@stage
def vl(b, K):
    S = Box(b, K); S.light('day', (0, 0, 1.2)); S.sky('day', y=22, hc=('#c9a57c', '#b98f6c', '#a87f66')); HL = ((-3.0, 2.0), (3.0, 2.0)); land = lambda X, Y: sum(1.75 * np.exp(-((X - a) ** 2 + (Y - b_) ** 2) / 1.35) for a, b_ in HL) + .02 * np.sin(X * 3 + Y * 2) + .9 * np.exp(-((Y - 9.5 - .5 * np.sin(X * .4)) / 2.2) ** 2); lz = lambda x, y: float(land(A([[x]]), A([[y]]))[0, 0]); S.sandy(land, n=280000, x=(-6, 6), y=(-3.8, 9)); r = np.random.default_rng(9); [S.soft('rk', [egg((a + p * k, b_ + q * k, lz(a + p * k, b_ + q * k)), (k * .9, k * .7, k * .5))], c, (900, .010, 1.1, .0024), .035, 3) for (a, b_) in HL for p, q, k, c in ((.2, -.8, .34, '#b09a84'), (-1.6, -.5, .30, '#a08a76'), (.9, .3, .30, '#b8a28a'))]; tr = _tree(S, .0, 1.1); bag = K.empty('bag', (-.56, -.10, .22), tr['c']); bg = K.empty('bg', (0, 0, -.42), bag); S.merge('bs', [tube(bez((0, 0, .06), (.05, 0, -.10), (0, 0, -.20)), .012, 5)], '#5f3d24', par=bag); S.soft('bl', [egg((0, 0, 0), (.17, .11, .20)), rod([(0, 0, .16), (0, 0, .28)], .055), rod([(.10, 0, -.13), (.16, 0, -.22)], .035)], '#8a5a34', (1500, .010, 1.1, .0022), .020, 4, par=bg); S.stitches([(-.12 + .24 * q, -.105 - .02 * math.sin(q * 3.1), .05) for q in np.linspace(0, 1, 8)], 'linen', .05, .45, .007, lift=(0, 0, 0), par=bg); dr = [S.drop(1.2) for _ in range(9)]; pf = [S.puff(.13, '#ecd9ae', i) for i in range(12)]; PB = [S.soft('peb', [egg((0, 0, 0), (.105, .085, .065))], ('#b9a68c', '#c9b79c', '#a8957c')[i % 3], (200, .008, 1.1, .002), .018, 2) for i in range(7)]
    CR = []
    for i in range(7): q = np.linspace(0, 1, 60); x = -2.7 + 5.4 * q; y = 1.75 - (1.35 + .13 * i) * np.sin(math.pi * q) ** .8; CR.append(S.merge('cre', [tube([(a, b_, lz(a, b_) + .012) for a, b_ in zip(x, y)], .020, 5)], '#c79f6c'))
    path = lambda s: (-2.75 + 5.5 * s, 1.8 - 1.7 * math.sin(math.pi * s) ** .8)
    pool = K.grid('pool', *(lambda R, Q: (R * np.cos(Q), R * np.sin(Q), 0 * R))(*np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 6.283, 50))), S.water()); px, py = .62, -.10; wet = K.lathe('wet', [(0, .022), (.9, .020), (1, 0)], S.mat('wets', '#a5794a', .5, Coat_Weight=.4), 60); wl = [S.soft('wal', [egg((.60 * math.cos(a), .46 * math.sin(a), .05), (.16, .14, .11))], '#b98f5c', (500, .014, 1.2, .0026), .024, 3, loc=(px, py, 0)) for a in np.linspace(.3, 6.58, 15)[:-1]]; bd = bird(S, '#f3ead6', '#cfd8dc', 3, size=.42); C = [camel(S, i, ('#d6b483', '#b58a58', '#c9a06a')[i], load=(3, 2, 1)[i], cloth=(('plum', 'gold'), ('coral', 'gold'), ('teal', 'linen'))[i]) for i in range(3)]; TN = [_tent(S, *q) for q in ((-1.35, 2.7, 1., 'coral', .25), (1.75, 2.9, .9, 'teal', -.3), (-.45, 4.4, .95, 'gold', .1), (2.3, 4.9, 1., 'plum', -.2), (-2.5, 4.9, .95, 'linen', .3))]; sk = [q.data.materials[0] for q in S.D.objects if q.name.startswith('dome')][-1]
    def eve(k): S.sun.data.energy = mix(4.4, .4, k); S.fill.data.energy = mix(110, 260, k); n = sk.node_tree.nodes['Principled BSDF']; c = [mix(p, q, k) for p, q in zip(lin('#f0d6a2')[:3], lin('#3a5386')[:3])]; n.inputs['Base Color'].default_value = (*c, 1); n.inputs['Emission Color'].default_value = (*c, 1); K.world('#%02x%02x%02x' % tuple(int(mix(p, q, k)) for p, q in zip((214, 221, 212), (84, 112, 168))), mix(.36, .8, k));  TN[0]['g'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = mix(.5, 1.9, k)
    def run(t, s, d=1., on=1.):
        """dust that runs along the path; s: how far, d: 1 to the right"""
        for i, o in enumerate(pf): q = (t * 1.8 + i / 12) % 1; a, b_ = path(max(0, min(1, s - d * .12 * q))); o.location = (a, b_ - .05 + .06 * math.sin(i * 5), lz(a, b_) + .08 + .22 * q); o.scale = ((.45 + 1.0 * q) * on * (1 - q ** 3) + .001,) * 3
    def crease(n): [show(o, i < n) for i, o in enumerate(CR)]
    def peb(n, u_=1.):
        for i, o in enumerate(PB): k = max(0, min(1, n - i)); o.location = (-.78 + .26 * i, -1.25 + .03 * (i % 2), .05 + .45 * math.sin(math.pi * k) if k < 1 else .05) if k > .02 else (0, -40, 0)
    def hop(t, g, n=7, f=9.):
        """the pebbles hop one after another"""
        for i, o in enumerate(PB[:n]): o.location.z = .05 + g * abs(math.sin(t * f - i * .8))
    def water(t, k): pool.location = (px, py, .035 + .035 * k); pool.scale = (max(.001, .56 * k), max(.001, .43 * k), 1); wet.location = (px, py, .0); wet.scale = (max(.001, .80 * min(1, k * 1.6 + .1) * (k > .01)), max(.001, .62 * min(1, k * 1.6 + .1) * (k > .01)), 1)
    def spray(t, on, h=.5): [setattr(o, 'location', (px + .22 * math.sin(i * 2.4) * (.3 + q), py + .16 * math.cos(i * 1.7) * (.3 + q), .06 + h * 4 * q * (1 - q)) if on else (0, -40, 0)) for i, o in enumerate(dr) for q in [(t * 1.5 + i / 9) % 1]]
    def wall(k): [(setattr(o, 'scale', (max(.001, min(1, k * 14 - i)),) * 3)) for i, o in enumerate(wl)]
    def base(t):
        tr['c'].rotation_euler = (.03 * math.sin(t * 1.1), .03 * math.sin(t * .9), 0); tr['e'].rotation_euler = (0, 0, 0); bag.rotation_euler = (0, .08 * math.sin(t * 1.6), 0); bg.scale = (1, .45, 1.05); [setattr(o, 'location', (0, -40, 0)) for o in pf + PB]; spray(t, 0); water(t, 0); wall(0); crease(0); bd.at(0, -45); [c.at(0, -50 - 3 * i) for i, c in enumerate(C)]; [setattr(q['e'], 'location', (0, -60, 0)) for q in TN]; eve(0); S.sunp.location.z = -60; S.drift(t)
    TP = [(-1.35, 2.7), (1.75, 2.9), (-.45, 4.4), (2.3, 4.9), (-2.5, 4.9)]
    def tents(n): [setattr(q['e'], 'location', (*TP[i], 0)) for i, q in enumerate(TN) if i < n]
    return dict(S=S, tr=tr, bag=bag, bg=bg, dr=dr, run=run, crease=crease, peb=peb, hop=hop, water=water, spray=spray, wall=wall, bd=bd, C=C, tents=tents, eve=eve, lz=lz, base=base, px=px, py=py)
def _f(T, t, u, L): pass
V(750, 'vl', ((0, -8.5, 6.2), (0, 2, 1.55)), ((0, -8.0, 4.8), (0, 2, 1.35)), stop=0, secs=3.2, f=_f)
def _f(T, t, u, L): T['tr']['c'].rotation_euler = (.05 * math.sin(t * 1.3), .06 * math.sin(t * 1.0), 0); T['run'](t, .35 + .3 * u, 1, .5)
V(751, 'vl', ((.15, -4.2, 1.1), (.0, 1, 1.22)), ((.05, -3.5, 1.0), (-.02, 1, 1.12)), focus=(0, .9, 1.), secs=3., f=_f)
def _f(T, t, u, L): q = min(1, max(0, (u - .30) / .35)); T['bg'].scale = (1, .40 + .05 * math.sin(t * 3) * (u < .3), 1.05); T['dr'][0].location = (-.40, 1.0, .82 - .80 * q * q) if u < .66 else (0, -40, 0); T['dr'][0].scale = (1.5,) * 3
V(752, 'vl', ((-.25, -1.9, .95), (-.32, 1, .85)), ((-.3, -1.6, .70), (-.30, 1, .58)), focus=(-.35, .95, .8), secs=3., step=2, f=_f)
def _f(T, t, u, L): T['tr']['c'].rotation_euler = (.04 * math.sin(t * 1.1), .05 * math.sin(t * .9), 0)
V(753, 'vl', ((.1, -3.2, .75), (.15, 1, 1.05)), ((.1, -3.6, .7), (.05, 2, 1.75)), stop=0, secs=2.8, f=_f)
def _f(T, t, u, L): T['run'](t, mix(.26, .02, ease(0, .85, u)), -1, 1 - ease(.85, 1, u))
V(754, 'vl', ((-1.7, -4.2, 1.2), (-2.2, 2, 1.35)), ((-2.0, -3.6, 1.6), (-2.6, 2, 1.65)), focus=(-2.4, 1.6, 1.), secs=2.2, step=2, f=_f)
V(755, 'vl', ((-2.9, .6, 2.85), (.2, 2.6, 1.05)), ((-2.7, .7, 2.85), (1.6, 2.6, 1.15)), stop=0, secs=2.4, f=lambda T, t, u, L: None)
def _f(T, t, u, L): s = ease(.02, .95, u); T['run'](t, s, 1); T['crease'](0)
V(756, 'vl', ((-.9, -6.0, 1.5), (-.7, 1, 1.35)), ((.9, -6.0, 1.5), (.7, 1, 1.35)), focus=(0, .6, .8), secs=3., step=2, f=_f)
V(757, 'vl', ((2.9, .6, 2.85), (-.2, 2.6, 1.05)), ((2.7, .7, 2.85), (-1.6, 2.6, 1.15)), stop=0, secs=2.2, f=lambda T, t, u, L: T['crease'](1))
def _f(T, t, u, L): T['crease'](1); T['peb'](min(1, u * 3)); s = 1 - ease(.55, 1., u); T['run'](t, s, -1, u > .5)
V(758, 'vl', ((0, -4.4, .95), (0, 0, 1.05)), ((0, -4.2, .95), (0, 0, 1.02)), focus=(0, -.8, .4), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): k = u * 5; n = int(k); s = k - n; s = ease(0, 1, s); d = 1 if n % 2 == 0 else -1; s_ = s if d > 0 else 1 - s; T['crease'](2 + n); T['peb'](1 + k + .3); T['run'](t, s_, d); T['tr']['c'].rotation_euler = (0, .16 * (s_ - .5) * 2, .5 * (s_ - .5))
V(759, 'vl', ((0, -5.4, 1.35), (0, 1, 1.25)), ((0, -5.0, 1.25), (0, 1, 1.22)), focus=(0, .2, .7), secs=4.6, step=2, f=_f)
def _f(T, t, u, L): T['crease'](6 + (u > .8)); T['peb'](6 + ease(.55, .8, u)); T['hop'](t, .05 * (u < .5) + .16 * (u > .8), 6 if u < .8 else 7, 7.); T['run'](t, ease(.35, .9, u), 1, u > .35)
V(760, 'vl', ((0, -3.6, .75), (0, 0, .92)), ((0, -3.2, .7), (0, 0, .86)), focus=(0, -.8, .4), secs=2.8, step=2, f=_f)
def _f(T, t, u, L): T['crease'](7); T['peb'](7); T['hop'](t if u < .3 else 0., .16 * (1 - ease(.22, .30, u))); T['run'](t, .98, 1, 1 - ease(.0, .3, u))
V(761, 'vl', ((0, -3.3, .7), (0, 0, .88)), ((0, -2.8, .65), (0, 0, .80)), focus=(0, -.8, .4), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): T['crease'](7); T['peb'](7); q = ease(.15, .6, u); T['tr']['e'].rotation_euler = (.0, .10 * q, 0); T['tr']['c'].rotation_euler = (0, .16 * q, 0); T['hop'](t, .025 * q, 7, 26.)
V(762, 'vl', ((.0, -3.7, .85), (.05, 0, 1.12)), ((.1, -3.1, .75), (.15, 0, .96)), secs=2., f=_f)
def _f(T, t, u, L): T['crease'](7); T['water'](t, .02 + .10 * ease(.4, .9, u)); g = .012 * ease(.1, .4, u); [setattr(o, 'location', (T['px'] + .14 * math.sin(i * 2.4 + t * 9), T['py'] + .10 * math.cos(i * 1.7 + t * 7), .02 + g)) for i, o in enumerate(T['dr'][:4]) if u > .6]
V(763, 'vl', ((.35, -2.7, .62), (.35, 0, .62)), ((.4, -2.2, .55), (.42, 0, .50)), focus=(.4, -.2, .25), secs=3., step=2, f=_f)
def _f(T, t, u, L): T['crease'](7); T['water'](t, .12 + .45 * ease(.05, .8, u)); T['spray'](t, u > .15, .35 + .25 * u)
V(764, 'vl', ((.35, -2.9, .65), (.35, 0, .72)), ((.35, -2.7, .62), (.38, 0, .68)), focus=(.4, -.2, .3), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): T['crease'](7); T['water'](t, .57 + .30 * u); T['spray'](t, True, .75)
V(765, 'vl', ((.3, -3.4, .72), (.32, 0, .85)), ((.3, -3.2, .72), (.32, 0, .82)), focus=(.4, -.2, .3), secs=2., step=2, f=_f)
def _f(T, t, u, L): T['crease'](7); T['water'](t, .88 + .12 * u); T['spray'](t, u < .5, .35 * (1 - u)); T['wall'](ease(.05, .85, u) * 1.02)
V(766, 'vl', ((.35, -3.1, 1.05), (.38, 0, .62)), ((.35, -2.8, 1.0), (.40, 0, .55)), focus=(.5, -.2, .2), secs=2.8, step=2, f=_f)
def _full(T, t): T['crease'](0); T['water'](t, 1); T['wall'](2); T['bg'].scale = (1, 1.05, 1)
def _f(T, t, u, L): _full(T, t); q = ease(.1, .3, u); k = (t * .8) % 1; T['dr'][0].location = (-.40, 1.0, .72 - .70 * k * k)
V(767, 'vl', ((.1, -3.8, 1.0), (.12, 1, 1.02)), ((.12, -3.3, .9), (.15, 1, .90)), focus=(.2, .1, .5), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): _full(T, t); a = t * 1.9; b_ = T['bd'].at(.1 + 1.05 * math.cos(a), 1.0 + .8 * math.sin(a), 2.45 + .08 * math.sin(t * 3), a + math.pi / 2); b_.flap(t, 11, .7); b_.b.rotation_euler = (.25, 0, 0)
V(768, 'vl', ((.1, -4.6, .95), (.08, 1, 1.75)), ((.08, -4.4, .95), (.08, 1, 1.80)), secs=2.6, step=2, f=_f)
@stage
def cx(b, K):
    S = Box(b, K); S.light('day', (0, 0, 1.2)); du = lambda X, Y: 1.3 * np.exp(-((Y - 9.5 - .5 * np.sin(X * .3)) / 2.2) ** 2) + .02 * np.sin(X * 3 + Y * 2); S.sky('day', y=20, hc=('#c9a57c', '#b98f6c', '#a87f66')); S.sandy(du); C = [camel(S, i, ('#d6b483', '#b58a58', '#c9a06a')[i], load=(3, 2, 1)[i], cloth=(('plum', 'gold'), ('coral', 'gold'), ('teal', 'linen'))[i]) for i in range(3)]; bd = bird(S, '#f3ead6', '#cfd8dc', 3, size=.60)
    def base(t): [setattr(c.e, 'scale', (.72,) * 3) for c in C]; a = t * 1.9; bd.at(1.0 + 1.0 * math.cos(a), 10 + .6 * math.sin(a), 5.0, a + math.pi / 2); bd.flap(t, 11, .7); S.drift(t)
    return dict(S=S, C=C, bd=bd, base=base)
def _f(T, t, u, L):
    g = 1 - ease(.40, .46, u); x0 = mix(-.2, .75, min(1, u / .44)); q = [ease(.45 + .06 * i, .55 + .06 * i, u) for i in range(3)]
    for i, c in enumerate(T['C']): c.at(x0 - 1.35 * i + .25, .4 + .45 * i, 0, 0); c.walk(t + i * .6, g, 4.2, .38, .05); c.nod(.55 * q[i], .30 * q[i] + .04 * math.sin(t * 4) * g, .30 * q[i], .2 * q[i], .45 - .5 * q[i]); c.face(.3, 0, t)
V(769, 'cx', ((.05, -4.8, 1.05), (.05, 1, 1.70)), ((.1, -4.5, 1.05), (.1, 1, 1.82)), stop=0, secs=2.8, step=2, f=_f)
def _f(T, t, u, L):
    for i, (c, x, y, a) in enumerate(zip(T['C'], (-.85, .85, .05), (.2, .2, 1.3), (US + .55, US - .55, US))): c.at(x, y, 0, a); k = max(0, math.sin(t * 6 + 2.1 * i)); c.nod((-.2, .2, 0)[i], .05 + .06 * k, .08 * k, (.35, -.35, 0)[i], .05); c.face(.9, 0, t, .5 * k if k > .3 else None); [setattr(j, 'rotation_euler', (-s * .4, 0, 0)) for j, s in c.ear]
V(770, 'cx', ((.05, -3.9, 1.2), (.05, 0, 1.40)), ((.05, -3.5, 1.2), (.05, 0, 1.38)), secs=1.8, step=2, f=_f)
def _f(T, t, u, L):
    _full(T, t); T['tents'](1 if u > .5 else 0)
    for i, c in enumerate(T['C']): c.at((1.75, 2.45, 1.2)[i], (.55, 1.9, 2.5)[i], 0, math.pi + (.2, .1, .25)[i]); c.e.scale = (.66,) * 3; q = ease(.3, .6, u); c.nod(0, -.35 * q, -.1 * q, 0, .5); c.face(.5, 0, t)
V(771, 'vl', ((.35, -5.2, 1.45), (.4, 1, 1.25)), ((.35, -4.9, 1.35), (.4, 1, 1.20)), secs=2.8, f=_f)
def _evening(T, t, u): _full(T, t); T['eve'](1); T['tents'](5); [(c.at((2.05, -2.2, 1.0)[i], (1.7, 1.7, 3.2)[i], 0, (math.pi, .1, math.pi + .3)[i]), setattr(c.e, 'scale', (.60,) * 3), c.nod(0, -.1, 0, 0, .8), c.face(.6, 0, t)) for i, c in enumerate(T['C'])]
def _f(T, t, u, L): _evening(T, t, u)
V(772, 'vl', ((.1, -5.0, 1.3), (.1, 1, 1.15)), ((.1, -6.6, 1.9), (.05, 2, 1.45)), stop=0, secs=4., f=_f)
def _f(T, t, u, L): _evening(T, t, u)
V(773, 'vl', ((.3, -3.0, .85), (.32, 0, .80)), ((.35, -2.5, .75), (.38, 0, .62)), focus=(.4, -.2, .3), secs=2.2, f=_f)
@stage
def gz(b, K):
    S = Box(b, K); S.light('room', (0, 0, .9)); S.room('#9db8bd', win=(1.35, 1.95), rug=('coral', 'linen'), rugat=(0, -.3, 1.4), dots='#d5e2e2', dotz=3.2); S.table((-1.35, 1.15, 0), 1.1, .7, .80, round_=True); LA = S.lamp((-1.55, 1.1, .80), .55, 1., 22); pk = K.empty('jug', (-1.12, 1.05, .80)); K.lathe('jg', [(0, 0), (.12, 0), (.16, .10), (.15, .24), (.10, .36), (.115, .42), (.10, .42), (.085, .36), (0, .35)], S.mat('gzj', '#4f7fa0', .3, Coat_Weight=.5), 50, par=pk); bo = rabbit(S, '#b98a5e', dress='teal', who='boy', k=1); ma = rabbit(S, '#d9b088', dress='coral', who='mama', k=3); lt = rabbit(S, '#e3c7a0', dress='gold', who='girl', k=8); gl = K.empty('glass'); K.lathe('gg', [(0, 0), (.075, 0), (.095, .24), (.083, .24), (.066, .02), (0, .02)], S.mat('bglass', '#dff1f2', .05, Alpha=.32, Coat_Weight=1.), 40, par=gl); wa = K.lathe('gw', [(0, .02), (.066, .02), (.082, .20), (0, .20)], S.mat('bwat', '#7fc6dc', .05, Alpha=.55), 40, par=gl); wash = K.empty('wash'); S.merge('wb', [tube([(.30 * math.cos(a), .20 * math.sin(a), .03 + .045 * i) for a in np.linspace(0, 6.283, 40)], .024, 6) for i in range(6)], '#c9a463', par=wash); [S.wool('wc', (0, 0, 0), (.14, .13, .09), 500, .022, c, i, par=wash, loc=l) for i, (c, l) in enumerate((('linen', (-.12, 0, .30)), ('teal', (.10, .03, .31)), ('gold', (0, -.05, .36))))]; so = S.wool('sock', (0, 0, 0), (.10, .05, .05), 200, .015, 'linen', 3)
    def base(t): bo.at(0, .0, 0, US).stand().look().wave().ears().face(.8, 0, t); bo.breathe(t); ma.at(0, -40).stand().look().wave().ears().face(.9, 0, t); ma.e.scale = (1.22,) * 3; lt.at(0, -42).stand().look().wave().ears().face(1, 0, t); lt.e.scale = (.62,) * 3; gl.location = (0, -40, 0); gl.rotation_euler = (0, 0, 0); wa.scale = (1, 1, 1); wash.location = (0, -40, 0); so.location = (0, -40, 0)
    return dict(S=S, bo=bo, ma=ma, lt=lt, gl=gl, wa=wa, wash=wash, so=so, base=base)
def _f(T, t, u, L): q = ease(.35, .5, u); T['bo'].at(.05, -.15, 0, US + .35).look(0, .28 * q).wave(1.35 + .45 * q, 1.35 + .45 * q, -.22, -.22).face(.7, 1 if q > .5 else 0, t).ears(.25 * abs(math.sin(t * 6)) * q); a = US + .35; T['gl'].location = (.05 + .42 * math.cos(a), -.15 + .42 * math.sin(a), mix(.60, .76, q)); T['gl'].rotation_euler = (0, 0, a); T['gl'].rotation_euler = (.0, 0, a) if q < .1 else (-.0, -.75 * q, a); T['wa'].scale = (1, 1, 1 - .45 * ease(.5, .95, u))
V(774, 'gz', ((.0, -3.5, 1.05), (.0, 0, 1.12)), ((.05, -3.0, 1.0), (.05, 0, 1.08)), secs=3.2, step=2, f=_f)
def _f(T, t, u, L): a = US + .1; T['bo'].at(.0, -.15, 0, a).look(0, .0 + .12 * ease(.3, .6, u)).wave(1.45, 1.45, -.22, -.22).face(1, 0, t); T['gl'].location = (.42 * math.cos(a), -.15 + .42 * math.sin(a), .62); T['wa'].scale = (1, 1, .55)
V(775, 'gz', ((.0, -2.9, .95), (.0, 0, 1.02)), ((.0, -2.5, .95), (.0, 0, .98)), secs=2.8, f=_f)
def _f(T, t, u, L): x = mix(-1.9, 1.7, u); m = T['ma'].at(x, .15, 0, 0).step(t, 1.2, 12., .12); m.wave(1.35, 1.35, -.10, -.10).look(-.45 * (u < .5), .0).face(.9, 0, t); T['wash'].location = (x + .52, .15, .62 + .05 * abs(math.sin(t * 12))); T['lt'].at(x - .85, -.15, 0, 0).step(t + .1, 1.3, 15., .12).wave(1.9, 1.9, .2, .2).look(-.2, .3); T['bo'].at(.55, -1.0, 0, math.pi / 2 + .3).look(mix(.9, -.8, u), .2); T['so'].location = (x - .25 - .3 * u, .1, .9 - .3 * abs(math.sin(t * 4)))
V(776, 'gz', ((.0, -4.7, 1.2), (.0, 0, 1.22)), ((.05, -4.3, 1.15), (.05, 0, 1.18)), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): m = T['ma'].at(.10, .15, 0, US + .05).sit(1); m.wave(1.05, 1.05, .25, .25).look(.05, -.15).face(1, 1 if u > .3 else 0, t); T['bo'].at(-.52, -.10, 0, US + .85).sit(1).wave(.6, 1.2, .1, .1).look(.1, .2).face(1, 1 if u > .4 else 0, t); T['bo'].e.scale = (.85,) * 3; T['lt'].at(.62, -.20, 0, US - .6).sit(1).wave(1.1, .6, .1, .1).look(-.2, .3).face(1, 1 if u > .5 else 0, t); T['gl'].location = (-.95, -.85, 0); T['wa'].scale = (1, 1, .55)
V(777, 'gz', ((.0, -4.0, 1.1), (.05, 0, 1.08)), ((.0, -3.5, 1.0), (.05, 0, 1.0)), secs=2.8, f=_f)
