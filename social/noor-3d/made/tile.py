# The pattern that never ends (numbers 270 to 299): a wall of glazed pieces, and the five shapes under its lines.
TI = json.load(open(H + '/tile.json')); COL = {'0.2': '#c8922f', '0.6': '#2f9aa8', '0.9': '#1d5a9c', '1.2': '#4fb3b5', '1.5': '#2a6f8f', '1.8': '#d9a441', '2.1': '#3b86b8', '2.7': '#e6e2d0', '3.0': '#2a6f8f', '4.2': '#3b86b8', '4.5': '#2f9aa8', '5.3': '#16397a'}
def ti(b, K, **k): return Bench(b, K).studio(*k.pop('c', ('#06262e', '#2f8f98')), 'b-tile', line='#d8f4ee', top=k.pop('top', 'stone'), cool='#cfeeff', lines=k.pop('lines', .22), **k)
def slab(P, h, z=0.): P = A(P); n = len(P); V = np.concatenate([np.c_[P, np.full(n, z)], np.c_[P, np.full(n, z + h)]]); return V, [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
def ng(B, name, parts, mat, par=None):
    V, F, o = [], [], 0
    for v, f in parts: V += [tuple(map(float, p)) for p in v]; F += [tuple(i + o for i in q) for q in f]; o += len(v)
    return B.K.mesh(name, V, F, mat, smooth=False, par=par)
def mosaic(B, par, s, off=(.35, .15), h=.016, only=None, flat=False):
    """the wall: white ground, every glazed piece a little raised; returns the pieces by their size"""
    K = B.K; O = {}
    for k, v in TI['pieces'].items():
        L = [[((x + off[0]) * s, (y + off[1]) * s) for x, y in P] for P in v]; L = [P for P in L if only is None or only(np.mean(P, 0))]
        if not L: continue
        o = ng(B, 'm' + k, [slab(P, h) for P in L], K.mat('gl' + k, COL[k], .13, Coat_Weight=.9, Coat_Roughness=.05, bump=(16, .12, .01)), par=par); q = o.modifiers.new('b', 'BEVEL'); q.width = .0045; q.segments = 2; q.limit_method = 'ANGLE'; O[k] = o
        if k == '5.3':  # a rose of gold inside every big star
            for P in L:
                c, f = A(P).mean(0), .62; Q = [tuple(c + (A(p) - c) * f) for p in P]; r = ng(B, 'ro', [slab(Q, .007, h)], K.mat('rose', '#d9a441', .28, .85), par=par); ng(B, 'r2', [slab([tuple(c + (A(p) - c) * .54) for p in P], .008, h)], K.mat('rose2', '#2f9aa8', .13, Coat_Weight=.9), par=par); ng(B, 'r3', [slab([tuple(c + .20 * f * s * 5 * A((math.cos(a), math.sin(a)))) for a in np.linspace(0, TAU, 11)[:-1]], .012, h)], K.mat('rose3', '#f1ede0', .16, Coat_Weight=.9), par=par)
    return O
WS = .19; WW, WH = 11.9 * WS, 14.1 * WS
@stage
def ti_wall(b, K):  # the wall, close
    B = ti(b, K); e = K.empty('w', (0, .30, WH / 2 + .10)); e.rotation_euler = (math.pi / 2, 0, 0); B.box('bg', (WW + .02, WH + .02, .10), K.mat('wh', '#ece7d8', .35, Coat_Weight=.4), .004, par=e, loc=(0, 0, -.05)); mosaic(B, e, WS); fr = K.mat('frb', '#1d5a9c', .14, Coat_Weight=.9); [B.box('fr', z, m, .012, par=e, loc=p) for w_, m, d in ((.10, fr, 0.), (.035, B.m('gold'), .10)) for z, p in (((WW + 2 * (d + w_), w_, .14), (0, WH / 2 + d + w_ / 2, -.03)), ((WW + 2 * (d + w_), w_, .14), (0, -WH / 2 - d - w_ / 2, -.03)), ((w_, WH + 2 * d, .14), (-WW / 2 - d - w_ / 2, 0, -.03)), ((w_, WH + 2 * d, .14), (WW / 2 + d + w_ / 2, 0, -.03)))]
    ln = K.empty('ln', (0, -5, 0)); B.turn('lr', [(.30, -.02), (.33, -.02), (.34, 0), (.33, .02), (.30, .02), (.295, 0), (.30, -.02)], 'brass', 90, par=ln, rot=(math.pi / 2, 0, 0)); B.bar('lh', (.24, 0, -.24), (.56, 0, -.62), .030, 'wood', par=ln); B.turn('lg', [(0, -.012), (.20, -.009), (.30, 0), (.20, .009), (0, .012)], K.mat('lens', '#ffffff', .0, Transmission_Weight=1., IOR=1.32), 90, par=ln, rot=(math.pi / 2, 0, 0)); T_ = dict(S=B, ln=ln); T_['base'] = B.rest(); return T_
def glide(T, t, u, L): T['S'].L['key'].location.x = mix(-4.4, 2.6, u)
def W3(x, z, d=2.2, az=0., el=0.): return orb(az, el, d, (x, .28, z))
V(270, 'ti_wall', W3(-.30, 1.75, 2.6, -22, -6), W3(.22, 1.55, 3.3, -8, 0), (56, 56), 4., step=4, secs=2.8, up=.10, f=glide)  # 270 the wall fills the picture: find the place where it repeats
V(271, 'ti_wall', W3(.30, 1.30, 3.2, 14, 4), W3(-.24, 1.50, 3.0, -10, 2), (56, 56), 4., step=4, secs=2., up=.10, f=glide)  # 271 it glides on
V(272, 'ti_wall', W3(.10, 1.50, 2.6, 12, 2), W3(-.42, 1.72, 1.7, 2, 0), (56, 56), 4., step=3, secs=4., up=.10, f=glide)  # 272 a star, and another star
def lens(T, t, u, L): glide(T, t, u, L); T['ln'].location = (mix(-.62, .46, ease(0, 1, u)) + .04 * math.sin(t * 1.7), -.12, 1.52 + .20 * math.sin(t * .9 + .6)); T['ln'].rotation_euler = (0, .10 * math.sin(t), 0)
V(287, 'ti_wall', W3(-.10, 1.42, 3.7, -16, 5), W3(.06, 1.42, 3.4, -2, 4), (56, 56), 4., step=2, secs=5., up=.10, f=lens)  # 287 a lens goes over the lines
@stage
def ti_portal(b, K):  # the building of 1453: a tall gate, and in it the wall
    B = ti(b, K, c=('#1d4a66', '#8fc4d0')); br = tile(K, 'br', 'white_plaster_02', 1.0, '#d9a868', .9, .9); fr = K.mat('frb', '#1d5a9c', .14, Coat_Weight=.9); tq = K.mat('frt', '#2f9aa8', .14, Coat_Weight=.9); e = K.empty('p', (0, .55, 0)); t = np.linspace(0, math.pi / 2, 24); ar = lambda w, h, z0: [(-w, z0)] + [(-w * math.cos(a), h + w * 1.15 * math.sin(a) ** 1.1) for a in t] + [(w * math.cos(a), h + w * 1.15 * math.sin(a) ** 1.1) for a in t[::-1][1:]] + [(w, z0)]
    B.cut('ga', [[(-1.02, 0), (1.02, 0), (1.02, 2.86), (-1.02, 2.86)], ar(.66, 1.62, .10)], .55, br, .01, par=e, loc=(0, 0, 0), rot=(math.pi / 2, 0, 0)); [B.cut('gf', [ar(.66 + a, 1.62, .10), ar(.66 + b_, 1.62, .10)], .03, m, .004, par=e, loc=(0, -.285, 0), rot=(math.pi / 2, 0, 0)) for a, b_, m in ((.085, .035, fr), (.035, .0, tq))]; [B.box('gb', z, m, .006, par=e, loc=p) for z, p, m in (((1.96, .03, .10), (0, -.285, 2.76), fr), ((.10, .03, 2.70), (-.94, -.285, 1.40), fr), ((.10, .03, 2.70), (.94, -.285, 1.40), fr), ((1.60, .03, .05), (0, -.285, 2.62), tq))]
    w = K.empty('w', (0, .10, 1.25), e); w.rotation_euler = (math.pi / 2, 0, 0); B.box('bg', (1.42, 2.40, .10), K.mat('wh', '#ece7d8', .35, Coat_Weight=.4), .004, par=w, loc=(0, 0, -.05)); mosaic(B, w, .166, only=lambda c: abs(c[0]) < .78); [(B.box('wi', (.62, .5, 1.75), br, .01, par=e, loc=(s * 1.36, .12, .875)), [B.cut('wn', [[(x * .24, y * .24 * 1) for x, y in ar(.62, 1.1, .2)]], .02, 'dark', 0, par=e, loc=(s * 1.36, -.135, z), rot=(math.pi / 2, 0, 0)) for z in (.25, 1.02)]) for s in (-1, 1)]; B.turn('dm', [(.56, 0), (.56, .16), (.60, .20), (.62, .36), (.52, .62), (.30, .86), (.06, 1.02), (.02, 1.12), (0, 1.14)], tq, 90, par=e, loc=(.0, .70, 2.60)); B.box('dr', (1.4, 1.0, 2.6), br, .01, par=e, loc=(0, .75, 1.3)); T_ = dict(S=B); T_['base'] = B.rest(); return T_
def sun(T, t, u, L): e = T['S'].L['key']; e.location.x = mix(-5., 4.6, u); e.location.z = 3.2 + 2. * math.sin(u * math.pi)
V(282, 'ti_portal', orb(-22, 5, 7.6, (0, .5, 1.52)), orb(-8, 6, 6.6, (0, .5, 1.50)), (58, 60), 5., step=4, secs=2.5, f=lambda T, t, u, L: None)  # 282 the gate of 1453
V(289, 'ti_portal', orb(16, 4, 7.0, (0, .5, 1.50)), orb(4, 5, 6.4, (0, .5, 1.50)), (58, 60), 5., step=2, secs=4., f=sun)  # 289 the sun passes over the gate, day after day
V(290, 'ti_portal', orb(-10, 2, 4.4, (0, .6, 1.40)), orb(0, 0, 2.2, (0, .6, 1.52)), (58, 58), 5., step=2, secs=3.5, f=lambda T, t, u, L: None)  # 290 nearer and nearer to the wall
@stage
def ti_desk(b, K):  # a map and a backpack; an old piece of wall; photographs under a lamp
    B = ti(b, K, c=('#10262c', '#4d8b8a'), top='walnut'); a = K.empty('a'); im = K.D.images.load(f'{H}/img/m-uz.png', check_existing=True); W = 1.9; H_ = W * im.size[1] / im.size[0]; B.pic('mp', W, H_, B.img('m-uz', on=None, rough=.7), par=a, loc=(-.10, .06, .006), th=.01); g = K.empty('g', (.66, -.34, 0), a); g.rotation_euler = (0, 0, -.3); cv = K.mat('cv', '#c8662f', .85, bump=(120, .3, .003)); cd = K.mat('cd', '#7a3a1c', .8, bump=(120, .3, .003)); B.box('b1', (.50, .30, .62), cv, .10, par=g, loc=(0, 0, .31)); B.box('b2', (.38, .12, .28), cd, .05, par=g, loc=(0, -.17, .18)); B.cut('b3', [[(-.24, .60), (.24, .60), (.24, .44)] + [(.24 * math.cos(q), .44 - .08 * math.sin(q)) for q in np.linspace(0, math.pi, 20)][1:-1] + [(-.24, .44)]], .03, cd, .01, par=g, loc=(0, -.155, 0), rot=(math.pi / 2, 0, 0)); B.merge('b4', [tube(bez((-.09, 0, .60), (0, 0, .78), (.09, 0, .60)), .016, 8)], cd, par=g); [B.box('b5', (.035, .015, .12), 'brass', .004, par=g, loc=(x, -.18, .40)) for x in (-.12, .12)]
    pn = K.empty('pn', (-.02, .32, .012), a); B.merge('fl', [tube([(0, 0, 0), (0, 0, .30)], .008, 8)], B.m('steel'), par=pn); B.merge('fk', [egg((0, 0, .32), (.035,) * 3)], B.m('enamel', '#b3321e'), par=pn)
    w = K.empty('w', (0, .30, .98)); w.rotation_euler = (math.pi / 2, 0, 0); st = tile(K, 'br', 'clay_plaster', .8, '#d2a672', .9, .9); r = np.random.default_rng(3); edge = [(1.05 * math.cos(q) * (1 + .05 * math.sin(q * 5) + .03 * math.sin(q * 11 + 1)) * (abs(math.cos(q)) ** -.35 if abs(math.cos(q)) > .2 else 1.2) * .80, .98 * math.sin(q) * (1 + .04 * math.sin(q * 7 + 2)) * (abs(math.sin(q)) ** -.3 if abs(math.sin(q)) > .2 else 1.2) * .80) for q in np.linspace(0, TAU, 90, endpoint=False)]; edge = [(max(-1.0, min(1.0, x)), max(-.92, min(.95, y))) for x, y in edge]; B.cut('ws', [edge], .22, st, .02, par=w, loc=(0, 0, -.14)); from_e = lambda c: abs(c[0]) < .74 and abs(c[1]) < .66 and r.uniform() > .10; mosaic(B, w, .19, only=from_e); [setattr(o, 'location', (o.location.x, o.location.y, -.028)) for o in w.children if o.name.startswith(('m', 'r')) and False]; show_(w, False)
    h = K.empty('h'); PH = ['h-red', 'h-green', 'h-sand', 'h-grey']; q = np.random.default_rng(12); O = []
    for i in range(26): e = K.empty('f', (q.uniform(-1.0, 1.0), q.uniform(-.62, .80), .004 + .0045 * i), h); e.rotation_euler = (0, 0, q.uniform(-.8, .8)); B.pic('ph', .42, .54, B.img(PH[int(q.integers(4))], on=None, rough=.25), par=e, curl=.012, th=.003, n=6); O.append(e)
    is_ = K.empty('is', (.02, -.16, .135), h); is_.rotation_euler = (0, 0, .07); B.pic('ph', .74, .95, B.img('h-isfahan', on=None, rough=.25), par=is_, curl=.03, th=.004); show_(h, False); T_ = dict(S=B, a=a, w=w, h=h, O=O, I=is_, pn=pn); T_['base'] = B.rest(); return T_
def pin(T, t, u, L): k = ease(.5, 1.1, t); T['pn'].location.z = .012 + .8 * (1 - k); show_(T['pn'], k > .02)
V(273, 'ti_desk', orb(-18, 36, 4.2, (0, 0, .16)), orb(-6, 32, 3.7, (0, 0, .18)), (58, 60), 3.4, step=2, secs=2.5, f=pin)  # 273 a backpack on the map of Uzbekistan
def oldwall(T, t, u, L): show_(T['a'], False); show_(T['w'], True); glide(T, t, u, L)
V(274, 'ti_desk', orb(-24, 6, 4.8, (0, .3, .98)), orb(-10, 6, 4.2, (0, .3, .98)), (58, 60), 4., step=4, secs=2.5, f=oldwall)  # 274 an old piece of wall
V(275, 'ti_desk', orb(14, 2, 2.9, (.05, .3, .98)), orb(2, 2, 2.4, (0, .3, .98)), (58, 60), 4., step=4, secs=3., f=oldwall)  # 275 close
def dealt(T, t, u, L):
    show_(T['a'], False); show_(T['h'], True); show_(T['I'], False); n = len(T['O'])
    for i, e in enumerate(T['O']): s = .1 + i * .11; k = ease(s, s + .45, t); e.location.y -= 2.6 * (1 - k); e.location.z += .35 * math.sin(math.pi * k); e.rotation_euler.z += 1.4 * (1 - k); show_(e, k > .01)
V(280, 'ti_desk', orb(-14, 46, 4.6, (0, 0, .06)), orb(4, 44, 4.2, (0, .02, .06)), (58, 60), 3.6, step=1, secs=3.5, f=dealt)  # 280 photographs, more and more of them
def there(T, t, u, L): show_(T['a'], False); show_(T['h'], True); k = ease(.1, .9, t); T['I'].location = (.02 + .3 * (1 - k), -.16 - 1.9 * (1 - k), .135 + .3 * math.sin(math.pi * k)); T['I'].rotation_euler = (0, 0, .07 + .9 * (1 - k)); T['S'].L['key'].data.energy *= 1 + .25 * ease(.8, 1.6, t)
V(281, 'ti_desk', orb(8, 48, 3.9, (0, -.10, .12)), orb(-2, 52, 2.9, (.02, -.14, .14)), (58, 60), 3.2, step=2, secs=4., f=there)  # 281 one photograph lies on top: Isfahan
def pen_tiles(n=4, R=1.72):
    """kites and darts (Penrose), cut again and again from a wheel of ten"""
    g = (1 + 5 ** .5) / 2; T_ = []
    for i in range(10): B_, C_ = [np.exp((2 * i + s) * 1j * math.pi / 10) for s in (-1, 1)]; T_.append((0, C_, 0j, B_) if i % 2 == 0 else (0, B_, 0j, C_))
    for _ in range(n):
        N = []
        for c, a, b, d in T_:
            if c == 0: q = a + (b - a) / g; r = b + (d - b) / g; N += [(1, r, q, b), (0, q, a, r), (0, d, a, r)]
            else: p = d + (a - d) / g; N += [(1, b, p, a), (0, p, d, b)]
        T_ = N
    out = []; ky = lambda *z: tuple(sorted((round(w.real, 4) + 0., round(w.imag, 4) + 0.) for w in z))
    for c in (0, 1):
        L = [t for t in T_ if t[0] == c]; best = None
        for i, j, k in ((1, 2, 3), (2, 3, 1), (1, 3, 2)):
            m = {}
            for t in L: m.setdefault(ky(t[i], t[j]), []).append(t)
            f = [v for v in m.values() if len(v) == 2 and abs(abs(v[0][k] - v[0][i]) - abs(v[1][k] - v[1][i])) < 1e-6 and abs(v[0][k] - v[1][k]) > 1e-6]
            if best is None or len(f) > len(best[0]): best = (f, i, j, k)
        for v in best[0]: _, i, j, k = best; P = [v[0][i], v[0][k], v[0][j], v[1][k]]; P = [(z.real * R, z.imag * R) for z in P]; ar = sum(P[x][0] * P[(x + 1) % 4][1] - P[(x + 1) % 4][0] * P[x][1] for x in range(4)); out.append((c, P if ar > 0 else P[::-1]))
    return out
@stage
def ti_pen(b, K):  # a kite and a dart of wood that cover the bench
    B = ti(b, K, top='slate', c=('#20140c', '#b88a4e')); mt = [K.mat('kt', '#e2b36a', .4, Coat_Weight=.4, bump=(30, .08, .004)), K.mat('dt', '#1f6f7c', .3, Coat_Weight=.5)]; O = []
    for c, P in pen_tiles():
        m = A(P).mean(0); r = float(np.hypot(*m))
        if r > 1.52: continue
        e = K.empty('t', (float(m[0]), float(m[1]), 0)); Q = [tuple((A(p) - m) * .955) for p in P]; o = ng(B, 'p', [slab(Q, .045)], mt[c], par=e); q = o.modifiers.new('b', 'BEVEL'); q.width = .006; q.segments = 2; O.append((e, r, m, c))
    O.sort(key=lambda o: o[1]); z = K.empty('z'); 
    for c, x in ((0, -.42), (1, .42)): e, r, m, _ = next(o for o in O if o[3] == c); f = K.empty('b', (x, 0, 0), z); f.scale = (2.6, 2.6, 2.2); [K.D.objects.__getitem__(ch.name) and B.K.add('q', ch.data, ch.data.materials[0], par=f) for ch in e.children]
    show_(z, False); T_ = dict(S=B, O=O, z=z); T_['base'] = B.rest(); return T_
def two(T, t, u, L): [show_(o[0], False) for o in T['O']]; show_(T['z'], True); [setattr(c, 'rotation_euler', (0, 0, (.5 if i else -.4) * (1 - ease(0, 2.6, t)) + i * .3)) for i, c in enumerate(T['z'].children)]
V(276, 'ti_pen', orb(-22, 32, 3.8, (0, 0, .06)), orb(-8, 34, 3.3, (0, 0, .06)), (58, 60), 3.4, step=3, secs=3., f=two)  # 276 two simple shapes of wood: a kite and a dart
def cover(T, t, u, L, t0=0., T1=3.4):
    for e, r, m, c in T['O']: s = .1 + r / 1.52 * T1; k = ease(s, s + .5, t + t0); e.location.z = .55 * (1 - k); e.rotation_euler = (0, 0, 1.2 * (1 - k)); show_(e, k > .01)
V(277, 'ti_pen', orb(-16, 40, 3.9, (0, 0, .05)), orb(0, 46, 4.6, (0, 0, .05)), (58, 58), 3.6, step=2, secs=3.5, f=cover)  # 277 they cover the floor, further and further
V(278, 'ti_pen', orb(10, 58, 3.6, (.3, .1, .04)), orb(-24, 54, 4.6, (0, 0, .04)), (58, 58), 3.6, step=4, secs=3., f=lambda T, t, u, L: cover(T, t, u, L, 9.))  # 278 never the same picture again
V(279, 'ti_pen', orb(-30, 24, 4.2, (0, 0, .06)), orb(-14, 22, 3.8, (0, 0, .06)), (58, 60), 3.6, step=3, secs=2.5, f=lambda T, t, u, L: (cover(T, t, u, L, 9.), glide(T, t, u, L)))  # 279 light goes over it: it looks new
@stage
def ti_five(b, K):  # five wooden shapes; edge to edge; and then only the lines
    B = ti(b, K, top='slate', c=('#0a2228', '#3f8f94')); wd = {n: tile(K, 'w' + n, 'oak_veneer_01', 1.2, c, .42, .5, coat=.12) for n, c in (('D', '#d9a566'), ('H', '#b87a44'), ('P', '#e8c79a'), ('B', '#8f5a30'), ('R', '#c98f52'))}; go = K.mat('strap', '#f4e6b8', .3, .6); f = K.empty('f'); F_ = []; ss = .19
    def piece(n, P, l, par, s, h=.05): m = A(P).mean(0); Q = [tuple((A(p) - m) * s * .985) for p in P]; o = ng(B, 'p', [slab(Q, h)], wd[n], par=par); q = o.modifiers.new('b', 'BEVEL'); q.width = .005; q.segments = 2; B.merge('l', [tube([(*((A(a) - m) * s * .985), h), (*((A(c) - m) * s * .985), h)], .0105 * s / .19, 6) for a, c in l], go, par=par); return m
    for n, x, y in (('D', 0., .12), ('H', -.86, .34), ('B', .88, .30), ('P', -.55, -.62), ('R', .55, -.62)): e = K.empty('e', (x, y, 0), f); o = TI['one'][n]; piece(n, o['P'], o['L'], e, .25, .07); F_.append(e)
    g = K.empty('g'); G = []
    for n, P, l in TI['patch']:
        m = A(P).mean(0)
        if np.hypot(*m) > 4.6: continue
        e = K.empty('q', (m[0] * ss, m[1] * ss, 0), g); piece(n, P, l, e, ss); G.append((e, m * ss, float(np.hypot(*m))))
    w = K.empty('w', (0, 0, -.2)); kp = lambda c: np.hypot(*c) < .98; B.turn('wd', [(0, 0), (1.24, 0), (1.26, .02), (1.24, .046), (0, .046)], K.mat('wh', '#ece7d8', .35, Coat_Weight=.4), 120, par=w); wm = K.empty('wm', (0, 0, .046), w); mosaic(B, wm, ss, off=(0, 0), only=kp); show_(g, False); show_(w, False); T_ = dict(S=B, f=f, F=F_, g=g, G=G, w=w); T_['base'] = B.rest(); return T_
def five(T, t, u, L):
    for i, e in enumerate(T['F']): k = ease(.7 + .38 * i, 1.15 + .38 * i, t); e.location.z = 1.3 * (1 - k); e.rotation_euler = (0, 0, .9 * (1 - k)); show_(e, k > .01)
V(283, 'ti_five', orb(-16, 42, 4.4, (0, -.05, .06)), orb(-2, 46, 4.0, (0, -.05, .06)), (58, 60), 3.6, step=2, secs=4., f=five)  # 283 five shapes come down, one after another
def join(T, t, u, L):
    show_(T['f'], False); show_(T['g'], True); k = ease(.1, 2.2, t); s = 1 + .75 * (1 - k)
    for e, m, r in T['G']: e.location = (m[0] * s, m[1] * s, .02 * r * (1 - k)); e.rotation_euler = (0, 0, .5 * (1 - k) * math.sin(m[0] * 9 + m[1] * 5))
V(284, 'ti_five', orb(12, 52, 4.4, (0, 0, .05)), orb(0, 60, 4.0, (0, .02, .05)), (58, 60), 3.6, step=2, secs=3., f=join)  # 284 edge to edge: the lines join up
def vanish(T, t, u, L): show_(T['f'], False); show_(T['g'], True); show_(T['w'], True); k = ease(.4, 2.0, t); T['g'].location.z = -.075 * k; T['w'].location.z = mix(-.075, .002, k)
V(285, 'ti_five', orb(0, 60, 4.0, (0, .02, .05)), orb(-16, 48, 3.6, (0, 0, .05)), (58, 60), 3.6, step=2, secs=3., f=vanish)  # 285 the wooden shapes sink away, the lines stay: a glazed star
@stage
def ti_plan(b, K):  # a builder's scroll with a ruler and a compass; the student's page
    B = ti(b, K, c=('#10262c', '#4d8b8a'), top='walnut'); a = K.empty('a'); W, H_ = 1.20, 1.57; f = lambda U, V: ((U - .5) * W, (V - .5) * H_, .006 + .10 * np.clip(np.abs(V - .5) * 2 - .86, 0, 1) ** 1.2 * 6 * .6); o, _ = B.sheet_('pl', 6, 60, B.img('p-plan'), f, th=.006, par=a); [B.bar('ro', (-.68, y, .055), (.68, y, .055), .045, 'wood', par=a) for y in (-.82, .82)]; br = B.m('brass'); c = K.empty('c', (.30, -.10, 0), a); [B.bar('cl', p, (0, .10, .82), .016, br, par=c) for p in ((-.18, 0, .012), (.20, .04, .012))]; B.turn('ch', [(0, 0), (.05, .01), (.055, .05), (.03, .09), (0, .10)], br, 40, par=c, loc=(0, .10, .80)); B.box('ru', (.95, .07, .014), 'oak', .003, par=a, loc=(-.50, -.42, .02), rot=(0, 0, 1.15)); b_ = K.empty('b'); B.open_(.82, 1.08, .10, 'p-ruled', 'p-ask', '#2a5d7c', par=b_, loc=(0, .05, 0)); pc = K.empty('pc', (.30, -.62, .03), b_); pc.rotation_euler = (0, 0, .4); B.bar('pb', (-.34, 0, 0), (.30, 0, 0), .022, B.m('enamel', '#d9a032'), 6, par=pc); B.bar('pt', (.30, 0, 0), (.37, 0, 0), .014, 'oak', 6, par=pc); show_(b_, False); T_ = dict(S=B, a=a, c=c, b=b_); T_['base'] = B.rest(); return T_
V(286, 'ti_plan', orb(-22, 38, 4.4, (0, 0, .12)), orb(-6, 40, 3.8, (0, 0, .12)), (58, 60), 3.4, step=3, secs=3., f=lambda T, t, u, L: setattr(T['c'], 'rotation_euler', (0, 0, .9 * ease(.2, 2.6, t))))  # 286 a builder's scroll, a compass turns
V(288, 'ti_plan', orb(16, 36, 4.1, (.05, 0, .12)), orb(4, 40, 3.6, (.10, .02, .12)), (58, 60), 3.4, step=5, secs=4., f=lambda T, t, u, L: (show_(T['a'], False), show_(T['b'], True)))  # 288 the student's page: a question stays open
