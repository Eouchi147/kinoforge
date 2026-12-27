# The bird who was late (numbers 695 to 720): the birds of King Solomon on a rail, a hoopoe, a letter. The king, the queen and her people are not shown: a throne nobody sits on, sunflowers that bow.
def _hoo(S, k=5, size=.50): return bird(S, '#d9945f', '#f3e6cc', k, crest=True, size=size)
def _letter(S):
    """an envelope of felt with a red seal; its beak end is at the origin"""
    K = S.K; e = K.empty('letter'); K.flat('lt', [[(-.20, -.27), (.20, -.27), (.20, 0), (-.20, 0)]], .022, .006, S.felt('linen'), par=e, rot=(math.pi / 2, 0, 0)); S.merge('lf', [tube([(-.19, -.030, -.01), (0, -.032, -.15), (.19, -.030, -.01)], .006, 5)], 'brown', par=e); K.lathe('sl', [(0, .018), (.035, .015), (.043, 0), (0, 0)], S.mat('wax', '#b5382a', .35, Coat_Weight=.5), 24, par=e, loc=(0, -.024, -.145), rot=(math.pi / 2, 0, 0)); return e
def _crest(p, k): p.crown.rotation_euler = (0, -1.15 * (1 - k), .65); p.crown.scale = (1, .35 + .65 * k, .75 + .25 * k)
def _hfly(p, t, x, y, z, a, big=.8, beat=12., tilt=.0): p.at(x, y, z, a); p.flap(t, beat, big); p.b.rotation_euler = (0, -tilt, 0); p.eyes_(0, t)
@stage
def hg(b, K):
    """the garden of the king: a long rail between two posts, arches behind it"""
    S = Box(b, K); S.light('day', (0, 0, 1.2)); S.sky('day', sun=None, y=19); S.meadow(tufts=[(-2.6, 1.6, 6, 1.), (2.7, 1.4, 7, 1.1)], flowers=[(-2.0, .9, .8), (1.9, 1.2, .9, '#f2b98a'), (-1.1, 1.8, .9, '#f2b98a')], n=280000); m = S.felt('#e6d3a8'); ar = lambda x: [(x - .62, 0), (x - .62, 1.7), (x - .45, 2.05), (x, 2.3), (x + .45, 2.05), (x + .62, 1.7), (x + .62, 0)]; K.flat('ar', [[(-9, 0), (9, 0), (9, 3.1), (-9, 3.1)]] + [ar(x) for x in np.arange(-7.2, 7.3, 1.8)], .4, .03, m, loc=(0, 6.2, 0), rot=(math.pi / 2, 0, 0)); K.box('cp', (18, .7, .16), S.felt('teal'), .04, loc=(0, 6.0, 3.18)); S.merge('zig', [tube([(-9 + .30 * i, 5.78, 2.62 + .16 * (i % 2)), (-9 + .30 * (i + 1), 5.78, 2.62 + .16 * ((i + 1) % 2))], .022, 5) for i in range(60)], 'coral'); w = S.wood('#a8693a'); S.merge('rail', [rod([(-2.9, .2, 1.28), (2.9, .2, 1.28)], .055)], w); [S.merge('po', [rod([(x, .2, 0), (x, .2, 1.40)], .075)], w) for x in (-2.45, 2.45)]; [K.lathe('kn', [(0, .12), (.08, .08), (.10, 0), (0, -.05)], S.felt('gold'), 30, loc=(x, .2, 1.42)) for x in (-2.45, 2.45)]; B = [bird(S, c1, c2, i, size=s) for i, (c1, c2, s) in enumerate((('coral', 'linen', .40), ('#8fb0c0', 'linen', .36), ('#7f9a5a', '#e8d9a0', .38), ('gold', 'linen', .34), ('#b98aa8', 'linen', .40), ('#e9e0cc', '#cbbba0', .38)))]; h = _hoo(S); le = _letter(S); LA = S.lamp((2.45, .2, 1.50), .42, 1., 6); X_ = (-1.70, -1.15, -.60, .55, 1.10, 1.65)
    def base(t):
        for i, (q, x) in enumerate(zip(B, X_)): q.at(x, .2, 1.33, US); q.fold(); q.eyes_(0, t); q.b.rotation_euler = (0, 0, 0); q.h.rotation_euler = (0, 0, .25 * math.sin(t * 1.3 + 1.7 * i))
        h.at(0, -40); h.fold(); h.eyes_(0, t); h.b.rotation_euler = (0, 0, 0); h.h.rotation_euler = (0, 0, 0); _crest(h, .15); le.parent = None; le.location = (0, -40, 0); le.rotation_euler = (0, 0, 0); S.drift(t); S.wind(t)
    return dict(S=S, B=B, h=h, le=le, X=X_, base=base)
def _all(T, yaw, pit=0.): [setattr(q.h, 'rotation_euler', (0, -pit, max(-.9, min(.9, yaw(x))))) for q, x in zip(T['B'], T['X'])]
def _f(T, t, u, L): pass
V(695, 'hg', ((-1.0, -4.2, 1.35), (-.9, 1, 1.72)), ((.9, -4.2, 1.35), (.8, 1, 1.72)), focus=(0, .2, 1.5), secs=2.4, f=_f)
def _f(T, t, u, L):
    for i, k in enumerate((.02, .20, .38)): q = T['B'][i]; h = bump(u, k, .16); q.e.location.z = 1.33 + .16 * h; q.flap(t, 18, .5, .3) if .05 < h else None
    q = ease(.58, .68, u); _all(T, lambda x: (-x * 1.1) * q)
V(696, 'hg', ((-.55, -3.6, 1.4), (-.5, 1, 1.68)), ((-.2, -3.3, 1.4), (-.1, 1, 1.66)), focus=(0, .2, 1.5), secs=3.4, step=2, f=_f)
def _f(T, t, u, L): _all(T, lambda x: -x * 1.4 if u < .55 else x * .5, -.1 if u < .55 else .3)
V(697, 'hg', ((0, -2.9, 1.45), (0, 1, 1.66)), ((0, -2.4, 1.45), (0, 1, 1.63)), focus=(0, .2, 1.5), secs=1.8, f=_f)
@stage
def hm_(b, K):
    """mountains of felt that pass by; the hoopoe stays in the middle"""
    S = Box(b, K); S.light('day', (0, 0, 1.6)); S.sky('day', sun=None, hills=False, y=26); r = np.random.default_rng(4); M_ = []; K.box('gr', (80, 50, .1), S.felt('#8f9f63'), 0, loc=(0, 20, -2.6)); cs = ('#7f8fa3', '#93a08a', '#a89a86', '#8a94ae')
    for i in range(16):
        d = i % 3; y = (4.5, 8.5, 13.)[d]; R = (1.5, 2.3, 3.2)[d] * r.uniform(.8, 1.15); H_ = (2.1, 3.7, 5.6)[d] * r.uniform(.8, 1.15); e = K.empty('mnt', (0, y, -2.6)); a = np.linspace(0, 6.283, 60); z = np.linspace(0, 1, 16)[:, None]; w = 1 + .10 * np.sin(a * 5 + i)[None] * (1 - z); X = R * (1 - z) ** .9 * w; K.grid('mg', X * np.cos(a)[None], X * np.sin(a)[None], H_ * z + 0 * a[None], S.felt(cs[i % 4]), par=e); q = np.linspace(.70, 1, 8)[:, None]; zz = q - .06 * (q < .72) * (1 + np.sin(a * 7 + i))[None]; X = (R * (1 - zz) ** .9 * (1 + .10 * np.sin(a * 5 + i)[None] * (1 - zz))) + .035; K.grid('sn', X * np.cos(a)[None], X * np.sin(a)[None], H_ * zz + .02, S.felt('linen'), par=e); S.stitches(np.stack([R * .985 * (1 - .10) ** .9 * np.cos(a), R * .985 * (1 - .10) ** .9 * np.sin(a) - .05, 0 * a + H_ * .10], 1), 'linen', .22, .45, .022, lift=(0, 0, 0), par=e); M_.append((e, i * (.9, 1.25, 1.7)[d] + r.uniform(-.3, .3), y, (.9, .55, .32)[d]))
    h = _hoo(S, size=.62); le = _letter(S); le.parent = h.h; le.location = (.62, 0, .04); le.rotation_euler = (0, 0, math.pi / 2); tw = S.town(17, -2.5, 4, (6, 6)); T0 = [(q['e'], q['e'].location.x) for q in tw]
    def go(t, x0=0., sp=1.6): [setattr(e, 'location', (((x - (x0 + sp * t) * k + 9 * 1.) % 18) - 9, y, -2.6)) for e, x, y, k in M_]
    def base(t): go(t); _hfly(h, t, 0, .3, 1.35 + .06 * math.sin(t * 4), 0., .75, 10.); h.h.rotation_euler = (0, 0, 0); _crest(h, .05); show(le, False); [setattr(e, 'location', (x, 40, e.location.z)) for e, x in T0]; S.drift(t)
    return dict(S=S, h=h, le=le, go=go, base=base, T0=T0)
@stage
def rk2(b, K):
    """one bird on a stone, close"""
    S = Box(b, K); S.light('day', (0, 0, 1.)); S.sky('day', sun=None, y=17); S.meadow(tufts=[(-1.9, .9, 7, 1.1), (1.9, 1.1, 7, 1.1)], flowers=[(-1.4, .5, .8), (1.5, .4, .85, '#f2b98a'), (1.1, 1.5, 1., '#f7efdc')], n=260000); S.soft('stone', [egg((0, 0, .18), (.62, .48, .30)), egg((.25, .05, .12), (.5, .45, .24))], '#b9ab98', (5000, .012, 1.1, .0024), .035, 5); h = _hoo(S, size=.80); le = _letter(S); ht = K.empty('hv')
    def base(t): h.at(0, 0, .46, US + .55); h.fold(); h.eyes_(0, t); h.b.rotation_euler = (0, 0, 0); h.h.rotation_euler = (0, 0, 0); _crest(h, .1); le.parent = None; le.location = (0, -40, 0); le.rotation_euler = (0, 0, 0); S.drift(t); S.wind(t)
    return dict(S=S, h=h, le=le, base=base)
def _f(T, t, u, L): q = out(.30, .52, u); _crest(T['h'], .05 + .95 * q); T['h'].h.rotation_euler = (0, -.10 * q, .25 * math.sin(t * 1.4))
V(698, 'rk2', ((.1, -2.9, 1.15), (.05, 0, 1.22)), ((.05, -2.4, 1.15), (.05, 0, 1.18)), secs=3.2, step=2, f=_f)
def _f(T, t, u, L): x = mix(-1.0, .7, u); _hfly(T['h'], t, x, .3, 1.25 + .12 * math.sin(t * 6), .0, .95, 17., .05); T['go'](t, 0, 2.6)
V(699, 'hm_', ((0, -4.3, 1.3), (0, 1, 1.75)), ((0, -4.1, 1.3), (0, 1, 1.75)), focus=(0, .3, 1.3), secs=1.8, step=2, f=_f)
def _f(T, t, u, L): i = int(u * 6); _all(T, lambda x: (.9 if (int(round(x * 2)) + (u > .5)) % 2 else -.9)); [setattr(q.b, 'scale', (1, 1, 1 - .12 * bump(u, .60 + .05 * j, .2))) for j, q in enumerate(T['B'])]
V(700, 'hg', ((.3, -3.4, 1.4), (.2, 1, 1.68)), ((0, -3.1, 1.4), (0, 1, 1.65)), focus=(0, .2, 1.5), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): q = ease(.0, 1., u); k = mix(.55, 1.25, q); T['h'].e.scale = (k * .62 / .8 * 1.2,) * 3; _hfly(T['h'], t, mix(.9, .05, q), mix(3.4, -.6, q), mix(2.5, 1.45, q) + .10 * math.sin(t * 13), US + .35, .95, 15., .1); T['go'](t, 3, .4); _crest(T['h'], .4)
V(701, 'hm_', ((0, -3.6, 1.35), (.1, 1, 1.75)), ((0, -3.5, 1.35), (.05, 1, 1.62)), stop=0, secs=1.8, step=2, f=_f)
def _pantb(h, t, g=1.): h.b.scale = (1, 1 + .05 * math.sin(t * 13) * g, 1 + .07 * math.sin(t * 13) * g); h.h.rotation_euler = (0, .10 * math.sin(t * 13) * g, 0)
def _f(T, t, u, L):
    h = T['h']; q = ease(.0, .38, u)
    if q < .99: _hfly(h, t, mix(-1.5, -.03, q), mix(-.8, .2, q), mix(2.6, 1.33, q) + .1 * math.sin(math.pi * q), US + .5 * (1 - q), .9, 16.); _crest(h, .8)
    else: h.at(-.03, .2, 1.33, US); _pantb(h, t); _crest(h, .55)
    _all(T, lambda x: -x * 1.2); [setattr(b_.e.location, 'x', b_.e.location.x + (.10 if x > 0 else -.10) * bump(u, .33, .3)) for b_, x in zip(T['B'], T['X'])]
V(702, 'hg', ((0, -3.4, 1.4), (0, 1, 1.75)), ((0, -2.7, 1.4), (0, 1, 1.68)), focus=(0, .2, 1.5), secs=2.4, step=2, f=_f)
def _f(T, t, u, L): h = T['h']; h.at(-.03, .2, 1.33 + .05 * abs(math.sin(t * 8)) * (u < .7), US + .1); _crest(h, ease(.05, .25, u)); h.h.rotation_euler = (0, -.12 * abs(math.sin(t * 8)), .35 * math.sin(t * 3)); [h.flap(t, 14, .35, .4) if .2 < u < .6 else None]; _all(T, lambda x: -x * 1.2, .05)
V(703, 'hg', ((.1, -2.3, 1.45), (.0, .6, 1.68)), ((.05, -1.9, 1.45), (.0, .6, 1.66)), focus=(0, .2, 1.6), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): [setattr(e, 'location', (x + mix(3.2, .6, u), 17, e.location.z)) for e, x in T['T0']]; T['go'](t, 7, 1.7); _hfly(T['h'], t, -.1, .3, 1.55 + .06 * math.sin(t * 4), 0., .75, 10.); T['h'].h.rotation_euler = (0, .2, 0)
V(704, 'hm_', ((-.2, -4.4, 1.7), (0, 1, 1.65)), ((.0, -4.0, 1.9), (0, 1, 1.75)), focus=(0, .3, 1.5), secs=2.8, step=2, f=_f)
@stage
def th(b, K):
    """a hall with a very big throne; nobody sits on it"""
    S = Box(b, K); S.light('room', (0, 0, 1.2)); S.sun.data.energy = 2.0; S.fill.data.energy = 190; m = S.felt('#8a5f78'); K.flat('wall', [[(-6, 0), (6, 0), (6, 9), (-6, 9)], [(1.35, 2.2), (1.35, 3.3), (1.55, 3.6), (1.85, 3.72), (2.15, 3.6), (2.35, 3.3), (2.35, 2.2)]], .3, .02, m, loc=(0, 3.4, 0), rot=(math.pi / 2, 0, 0)); K.box('sky', (4, .05, 5), S.mat('dsky', '#ffe2a6', .9, emit=1.6), 0, loc=(1.9, 4.8, 3.0)); K.box('floor', (14, 12, .1), S.felt('#c9a07a'), 0, loc=(0, 0, -.05)); S.merge('tile', [tube([(x, -4, .002), (x, 3.3, .002)], .010, 4) for x in np.arange(-5, 5.1, .8)] + [tube([(-5, y, .002), (5, y, .002)], .010, 4) for y in np.arange(-3.9, 3.2, .8)], '#a47c5a'); g = S.felt('#e0b04a'); [K.box('st', (3.4 - .5 * i, 2.4 - .5 * i, .20), S.felt(('coral', '#c9503a', 'coral')[i]), .03, loc=(-.2, 2.0, .10 + .20 * i)) for i in range(3)]; [S.stitches([(x, .80 + .25 * i, .19 + .20 * i) for x in np.linspace(-.2 - 1.65 + .25 * i, -.2 + 1.65 - .25 * i, 24)], 'linen', .13, .4, .010, lift=(0, 0, 0)) for i in range(3)]; tz = .60; K.box('sit', (1.35, 1.0, .55), g, .06, loc=(-.2, 2.25, tz + .28)); S.soft('cu', [brick((1.15, .85, .20), (0, 0, 0))], 'teal', (3500, .02, 1.2, .003), .04, 5, loc=(-.2, 2.2, tz + .64)); K.flat('bk', [[(-.72, 0), (.72, 0), (.72, 1.7), (.50, 2.15), (.2, 2.32), (0, 2.55), (-.2, 2.32), (-.50, 2.15), (-.72, 1.7)]], .16, .03, g, loc=(-.2, 2.85, tz + .2), rot=(math.pi / 2, 0, 0)); K.flat('bi', [[(-.52, 0), (.52, 0), (.52, 1.5), (.30, 1.85), (0, 2.0), (-.30, 1.85), (-.52, 1.5)]], .04, .015, S.felt('plum'), loc=(-.2, 2.66, tz + .45), rot=(math.pi / 2, 0, 0)); [K.box('am', (.18, .95, .16), g, .04, loc=(-.2 + s * .72, 2.25, tz + .95)) for s in (-1, 1)]; [K.lathe('kn', [(0, .16), (.09, .12), (.12, 0), (.08, -.10), (0, -.12)], S.felt('coral'), 30, loc=(-.2 + s * .72, 1.78, tz + 1.10)) for s in (-1, 1)]; r = np.random.default_rng(3); S.merge('gm', [egg((-.2 + s * .62, 2.755, tz + .5 + .30 * i), (.040, .020, .040)) for s in (-1, 1) for i in range(5)], S.mat('gem', '#3f9fae', .1, Coat_Weight=1.)); [K.lathe('col', [(0, 0), (.32, 0), (.26, .2), (.22, 6), (0, 6)], S.felt('#a67f94'), 36, loc=(x, 2.7, 0)) for x in (-2.5,)]; LA = [S.lamp((x, 1.0, 0), .75, 1., 36) for x in (-2.15, 1.75)]; h = _hoo(S, size=.52); le = _letter(S); le.scale = (1.25,) * 3
    def base(t): h.at(0, -40); h.fold(); h.eyes_(0, t); h.h.rotation_euler = (0, 0, 0); h.b.rotation_euler = (0, 0, 0); _crest(h, .2); le.parent = None; le.location = (0, -40, 0); le.rotation_euler = (0, 0, 0)
    return dict(S=S, h=h, le=le, base=base)
def _f(T, t, u, L): h = T['h']; h.at(1.72, 3.2, 2.22, US - .3); h.h.rotation_euler = (0, .15, -.5 + .3 * math.sin(t)); _crest(h, ease(.4, .6, u))
V(705, 'th', ((.1, -3.6, .75), (.1, 2, 1.65)), ((.15, -4.3, .85), (.15, 2, 1.95)), stop=0, secs=2.6, f=_f)
@stage
def sf(b, K):
    """a field of sunflowers of felt that turn to the sun and bow"""
    S = Box(b, K); S.light('day', (0, 0, 1.)); S.sky('day', y=20, sun=(.2, 8.8)); S.meadow(n=240000); r = np.random.default_rng(7); F = []; H_ = S.house((-3.0, 7.5, 0), 1.6, 1.2, 1.9, '#e3c79a'); S.house((3.4, 8.2, 0), 1.5, 1.2, 1.6, '#d9a988')
    for j, (y, n) in enumerate(((-.7, 4), (.9, 5), (2.6, 6), (4.4, 7))):
        for i in range(n): x = (i - (n - 1) / 2) * (1.02 + .06 * j) + r.uniform(-.12, .12) + .25 * (j % 2); h = r.uniform(1.0, 1.3) * (1 - .0 * j); e = K.empty('sfl', (x, y, 0)); S.merge('stm', [tube(bez((0, 0, 0), (.03, 0, h * .5), (0, 0, h)), .024, 6)] + [tube(bez((0, 0, h * .35), (s * .16, 0, h * .55), (s * .32, -.02, h * .42)), np.linspace(.055, .006, 12), 5) for s in (-1, 1)], '#6c7d33', par=e); g = K.empty('sfh', (0, 0, h), e); an = np.linspace(0, 6.283, 17)[:-1]; [S.merge('pt', [egg((R * math.cos(a), R * math.sin(a), z), (.095, .042, .012), (0, 0, a)) for a in an + o], c, par=g) for R, z, o, c in ((.25, 0, 0, 'gold'), (.21, .02, .2, '#e8a13a'))]; S.wool('hrt', (0, 0, .025), (.145, .145, .045), 700, .022, 'brown', 5, par=g); F.append((e, g, x, y))
    def turn(t, bow, lost=0.):
        for i, (e, g, x, y) in enumerate(F): k = max(0, min(1, bow * 1.5 - .04 * i)); g.rotation_euler = (-1.15 + 1.15 * 2 * 0 - .35 * 0 + mix(0, -1.05, k) * 1.0 + .06 * math.sin(t * 1.5 + i) + .5 * lost * math.sin(t * 2 + i * 1.9), .35 * lost * math.sin(t * 1.6 + i * 2.4), 0); e.rotation_euler = (mix(0, -.30, k) + .02 * math.sin(t + i), 0, 0)
    sk = [q.data.materials[0] for q in S.D.objects if q.name.startswith('dome')][-1]
    def dusk(k): n = sk.node_tree.nodes['Principled BSDF']; c = [mix(p, q, k) for p, q in zip(lin('#f0d6a2')[:3], lin('#6f6a9c')[:3])]; n.inputs['Base Color'].default_value = (*c, 1); n.inputs['Emission Color'].default_value = (*c, 1); S.sun.data.energy = mix(4.4, .9, k); S.fill.data.energy = mix(110, 170, k); S.sunp.location.z = mix(8.8, 2.2, k)
    def base(t): turn(t, 0); dusk(0); S.drift(t); S.wind(t)
    return dict(S=S, turn=turn, dusk=dusk, base=base)
def _f(T, t, u, L): T['turn'](t, ease(.2, .8, u))
V(706, 'sf', ((0, -4.4, 1.7), (0, 2, 1.85)), ((0, -4.7, 1.8), (0, 2, 2.05)), focus=(0, .6, 1.), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): q = ease(.05, .85, u); T['dusk'](q); T['turn'](t, 1 - q, ease(.55, .9, u))
V(707, 'sf', ((0, -4.6, 1.75), (0, 2, 1.95)), ((0, -4.2, 1.6), (0, 2, 2.1)), focus=(0, .6, 1.), secs=3., step=2, f=_f)
def _inrow(T, t, cr=.4): h = T['h']; h.at(-.03, .2, 1.33, US); h.b.scale = (1, 1, 1); _crest(h, cr); return h
def _f(T, t, u, L): h = _inrow(T, t, .2); h.h.rotation_euler = (0, .15 * (1 - ease(.4, .6, u)), .3 * math.sin(t * 2)); _all(T, lambda x: mix(-x, .2 * x, ease(.4, .7, u)), .1)
V(708, 'hg', ((0, -3.8, 1.4), (0, 1, 1.85)), ((0, -3.4, 1.4), (0, 1, 1.80)), focus=(0, .2, 1.5), secs=2., f=_f)
def _f(T, t, u, L): h = _inrow(T, t, .3 + .5 * ease(.5, .7, u)); h.h.rotation_euler = (0, .28 * abs(math.sin(t * 5)) * (.5 < u < .85), .1); _all(T, lambda x: -x * 1.1)
V(709, 'hg', ((-.3, -2.5, 1.5), (0, 1, 1.70)), ((-.15, -2.1, 1.5), (0, 1, 1.68)), focus=(0, .2, 1.6), secs=3., step=2, f=_f)
def _beak(T, h): le = T['le']; le.parent = h.h; le.location = (.60, 0, .05); le.rotation_euler = (0, 0, math.pi / 2)
def _f(T, t, u, L): h = T['h']; q = ease(.05, .5, u); h.at(0, 0, .46, US + 1.25); _crest(h, .3 + .7 * ease(.55, .75, u)); h.h.rotation_euler = (0, .12 * (1 - ease(.5, .65, u)), -.5 * (1 - ease(.6, .8, u))); T['le'].location = (mix(1.5, .54, q), mix(-.35, -.18, q), mix(1.55, 1.24, q)); T['le'].rotation_euler = (0, .3 * (1 - q) * math.sin(t * 7), .1); [_beak(T, h) if q >= .999 else None]
V(710, 'rk2', ((.25, -3.0, 1.1), (.18, 0, 1.18)), ((.2, -2.6, 1.1), (.18, 0, 1.16)), secs=2., step=2, f=_f)
def _f(T, t, u, L): show(T['le'], True); T['go'](t, 12, 1.9); _hfly(T['h'], t, -.15, .2, 1.5 + .08 * math.sin(t * 4), 0., .8, 10., .04)
V(711, 'hm_', ((-.1, -3.6, 1.55), (.05, 1, 1.72)), ((.05, -3.3, 1.5), (.08, 1, 1.70)), focus=(0, .2, 1.4), secs=2.8, step=2, f=_f)
def _f(T, t, u, L): h = T['h']; h.at(1.72, 3.2, 2.22, US - .5); h.h.rotation_euler = (0, .45, -.3); q = min(1, u / .62); s = math.sin(q * 11) * (1 - q); T['le'].location = (mix(1.5, .25, q) + .45 * s, mix(2.6, .1, q), mix(2.5, .035, q)); T['le'].rotation_euler = (-1.45 * ease(.7, 1, q), .9 * s, .25)
V(712, 'th', ((.25, -3.9, 1.05), (.2, 2, 1.45)), ((.25, -3.5, .85), (.22, 1, .95)), focus=(.25, .4, .6), secs=2.8, step=2, f=_f)
@stage
def cv(b, K):
    S = Box(b, K); S.light('day', (0, 0, 1.2)); du = lambda X, Y: 1.1 * np.exp(-((Y - 9.5 - .5 * np.sin(X * .3)) / 2.2) ** 2) + .02 * np.sin(X * 3 + Y * 2); S.sky('day', sun=None, y=20, hc=('#dcb87c', '#cfa268', '#c0905c')); S.sandy(du); C = [camel(S, i, ('#d6b483', '#b58a58', '#e2cba4')[i], load=(3, 1, 2)[i], cloth=(('plum', 'gold'), ('coral', 'gold'), ('teal', 'linen'))[i]) for i in range(3)]; h = _hoo(S, size=.55); [S.merge('tas', [tube(bez((.35 * s, -.45, .72), (.2 * s, -.62, .60), (0, -.46, .70)), .012, 5) for s in (-1, 1)], 'gold', par=C[0].b)]
    def base(t): [(c.at(1.55 - 1.72 * i + .16 * t, .5, 0, 0.), c.walk(t + i * .6, 1, 4.2, .38, .05), c.nod(0, .05 * math.sin(t * 4.2 + i), .05, 0, .3), c.face(.6, 0, t), setattr(c.e, 'scale', (.80,) * 3)) for i, c in enumerate(C)]; _hfly(h, t, .55 + .16 * t, .2, 2.55 + .08 * math.sin(t * 4), 0, .75, 10.); _crest(h, .3); S.drift(t)
    return dict(S=S, C=C, h=h, base=base)
def _f(T, t, u, L): pass
V(713, 'cv', ((.1, -4.9, 1.2), (.1, 0, 1.62)), ((.4, -4.7, 1.2), (.4, 0, 1.62)), secs=2.8, step=2, f=_f)
def _f(T, t, u, L):
    h = T['h']; h.at(0, 0, .46, US + .2); _crest(h, 1.); h.h.rotation_euler = (0, -.12, .25 * math.sin(t * 1.2))
V(714, 'rk2', ((0, -3.6, .95), (0, 1, 1.55)), ((0, -4.3, .95), (0, 2, 2.25)), stop=0, secs=4.6, f=_f)
def _f(T, t, u, L): h = T['h']; h.at(0, 0, .46, US + .35); _crest(h, .4 + .6 * out(.2, .4, u)); h.b.scale = (1, 1 + .06 * bump(u, .3, .5), 1 + .08 * bump(u, .3, .5)); h.h.rotation_euler = (0, -.15 * bump(u, .3, .5), .15)
V(715, 'rk2', ((.05, -2.7, 1.1), (.03, 0, 1.22)), ((.03, -2.3, 1.1), (.03, 0, 1.20)), secs=2., step=2, f=_f)
def _f(T, t, u, L): [setattr(e, 'location', (x + mix(1.6, .4, u), 17, e.location.z)) for e, x in T['T0']]; T['go'](t, 9, 1.2); _hfly(T['h'], t, mix(-.5, .35, u), mix(.3, 1.6, u), 1.45 + .06 * math.sin(t * 4) + .35 * u, .35, .85, 10., .05)
V(716, 'hm_', ((-.1, -4.2, 1.6), (0, 1, 1.75)), ((.0, -4.5, 1.8), (0, 1, 1.95)), focus=(0, .5, 1.5), secs=2.4, step=2, f=_f)
@stage
def dt(b, K):
    """at home, the door; somebody comes in late"""
    S = Box(b, K); S.light('room', (0, 0, .9)); m = '#c9b79c'; S.room(None or '#d8c49e', win=None, rug=('teal', 'linen'), rugat=(-.35, -.35, 1.15), dots='#eee0bd', paper='stripes', sides=False); K.box('hole', (1.24, .02, 2.24), S.mat('dsky', '#f0b98a', .9, emit=1.1), 0, loc=(.95, 1.985, 1.12)); fr = S.wood('#a8693a'); [K.box('fr', q, fr, .02, loc=l) for q, l in (((.12, .14, 2.36), (.27, 1.95, 1.18)), ((.12, .14, 2.36), (1.63, 1.95, 1.18)), ((1.48, .14, .12), (.95, 1.95, 2.30)))]; e = K.empty('dr', (1.57, 1.92, 0)); K.box('dl', (1.20, .07, 2.20), S.felt('teal'), .02, par=e, loc=(-.60, 0, 1.12)); [K.box('dp', (.84, .03, .80), S.felt('#6faaa2'), .02, par=e, loc=(-.60, -.05, z)) for z in (.60, 1.60)]; K.lathe('kn', [(0, .06), (.035, .05), (.045, .02), (0, 0)], S.mat('br', '#d9a441', .25, 1), 24, par=e, loc=(-1.08, -.045, 1.05), rot=(math.pi / 2, 0, 0)); cl = K.empty('clock', (-.85, 1.93, 2.15)); K.lathe('cf', [(0, .05), (.30, .05), (.34, .03), (.34, 0), (0, 0)], S.felt('linen'), 60, par=cl, rot=(math.pi / 2, 0, 0)); S.merge('ct', [egg((.26 * math.sin(a), -.06, .26 * math.cos(a)), (.018, .01, .018)) for a in np.linspace(0, 6.283, 13)[:-1]], 'brown', par=cl); S.merge('ch', [rod([(0, -.07, 0), (.10, -.07, .11)], .016), rod([(0, -.075, 0), (-.05, -.075, -.20)], .011)], 'coral', par=cl); g = rabbit(S, k=0); pa = rabbit(S, '#a97a4e', dress='#4f7fa0', who='papa', k=2); bl = S.wool('ball', (0, 0, 0), (.17, .17, .17), 1500, .02, 'coral', 6); sm = [S.wool('mud', (0, 0, 0), (.06, .05, .02), 80, .008, '#6a4a30', i) for i in range(7)]
    def base(t): g.at(0, -40).stand().look().wave().ears().face(.4, 0, t); g.breathe(t); pa.at(-.72, .15, 0, US + .75).stand().look().wave().ears().face(.5, 0, t); pa.e.scale = (1.35,) * 3; pa.breathe(t); e.rotation_euler = (0, 0, 1.45); bl.location = (0, -40, 0); [setattr(o, 'location', (0, -40, 0)) for o in sm]
    return dict(S=S, g=g, pa=pa, door=e, bl=bl, sm=sm, base=base)
def _f(T, t, u, L): q = ease(.1, .45, u); T['door'].rotation_euler = (0, 0, 1.45 * ease(0, .2, u)); y = mix(1.75, .15, q); g = T['g'].at(.82, y, 0, US - .45 * ease(.4, .55, u)); g.step(t, 1 - ease(.40, .46, u), 8., .07); g.look(-.45 * ease(.45, .6, u), -.2 + .35 * ease(.45, .6, u)).ears(-.8 + .5 * ease(.6, .75, u)).face(.1, 0, t, .3 + .3 * abs(math.sin(t * 7)) if u > .62 else None); g.wave(1.05, 1.05, -.05, -.05); T['bl'].location = (.82 - .30 * math.sin(.45 * ease(.4, .55, u)), y - .42, .46 + (.0)); [setattr(o, 'location', (.82 + .10 * (-1) ** i, 1.7 - .22 * i, .03)) for i, o in enumerate(T['sm']) if y < 1.6 - .22 * i]; T['pa'].look(.35, -.12)
V(717, 'dt', ((-.05, -4.5, 1.2), (.0, 0, 1.32)), ((.0, -4.0, 1.1), (.05, 0, 1.22)), secs=2.6, step=2, f=_f)
def _f(T, t, u, L): q = ease(.05, .4, u); g = T['g'].at(mix(.45, .10, q), -.10, 0, math.pi + .55); g.wave(1.5, 1.5, .1, .1).look(-.1, .3).face(1, 1 if u > .5 else 0, t); p = T['pa'].at(-.55, -.02, 0, .0 - .55); p.wave(1.35, 1.35, -.1, -.1).look(-.1, -.25).face(1, 1 if u > .55 else 0, t); T['bl'].location = (.85, -.75, .19)
V(718, 'dt', ((.0, -3.9, 1.1), (-.1, 0, 1.25)), ((-.05, -3.4, 1.05), (-.15, 0, 1.18)), secs=2.8, step=2, f=_f)
