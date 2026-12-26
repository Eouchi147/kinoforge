# ---- 8 The emperor on the stairs (140-159): Humayun, Delhi, January 1556. Nobody is drawn: he is a walking stick
RS, RS2, MB = '#a4553a', '#8e4630', '#ece5d8'
NS, SD, SR = 13, .10, .085
def _stick(s):
    e = s.K.empty('stick'); w = s.K.mat('stickw', '#4a2714', .32, Coat_Weight=.4); b = s.m('silver'); s.merge('sw', [tube([(-.185, 0, 0), (.150, 0, 0)], .0115, 14)], w, par=e); s.merge('sf', [tube([(-.200, 0, 0), (-.180, 0, 0)], .0128, 14), tube([(.128, 0, 0), (.150, 0, 0)], .0135, 14), egg((.163, 0, 0), (.019, .019, .019))], b, par=e); s.merge('st', [tube(A([(.139, .0136 * math.cos(a), .0136 * math.sin(a)) for a in np.linspace(0, TAU, 25)]), .0022, 6)], s.K.mat('tq', '#2f9a94', .35, Coat_Weight=.5), par=e); return e
def tumble(t, i0=12, d=.27, end=-.34):
    """the stick rolls from step to step: where it is and how it lies, t seconds after it leaves step i0"""
    k = t / d; n = i0 + 1; i = min(int(max(k, 0)), n); p = k - i; r = .0125
    if k < 0: return (0, (i0 + .45) * SD, (i0 + 1) * SR + r), 0., 0., 0.
    if i < n:
        s_ = i0 - i; y0, z0 = (s_ + .45) * SD, (s_ + 1) * SR; q = max(0, (p - .30) / .70); y = y0 - SD * p; z = z0 - SR * q * q + (.010 * math.sin(math.pi * p / .3) if p < .3 and i else 0); yaw = .16 * math.sin(k * 1.3); tilt = .10 * math.sin(k * 2.9) * (q * (1 - q) * 4)
    else: q = 1 - math.exp(-(k - n) * .55); y = -.055 + (end + .055) * q; z = 0.; yaw = .16 * math.sin(n * 1.3) + .34 * q; tilt = 0; i = n
    return (.015 * math.sin(k * .9), y, max(z, 0) + r), -(y - i0 * SD) / r * .22, yaw, tilt
def lay(e, t, **k): P, ro, yaw, tilt = tumble(t, **k); e.location = P; e.rotation_euler = (ro, tilt, yaw)
@stage
def delhi_t(b, K):
    s = Model(b, K); s.table(lambda x, y: -.012 + 0 * x, '#8f7a5a', R=1.55, tex='sandy_gravel', size=.4, n=(40, 200)); M = Mini(4); st = s.ground('worn_plaster_wall', .55, .85, 1.); rs = tile(K, 'rs', 'worn_plaster_wall', .5, '#b5694c', .8, 1.); H_ = NS * SR
    for i in range(NS): s.box('step', (.50, SD * 1.05, .085) if i else (.50, .11, .085), rs if i != 11 else tile(K, 'pol', 'worn_plaster_wall', .5, '#9a5844', .16, .25, coat=.55), .0075, loc=(0, (i + .5) * SD, (i + .5) * SR)); i and M.box((0, (i + .5) * SD + .01), (.50, SD * .9, i * SR), 0, -.01, RS2)
    M.box((-.31, .66), (.12, 1.60, 1.86), 0, -.01, RS); [M.box((-.249, .66), (.004, 1.60, .012), 0, z, MB) for z in (1.46, 1.50)]  # the wall on the left stands, the one on the right is cut like the stairs
    for i in range(NS): M.box((.31, (i + .5) * SD), (.12, SD, (i + 1) * SR + .10), 0, -.01, RS if i % 2 else '#a85a3e')
    [M.box((.31, y), (.12, .12, H_ + .10), 0, -.01, RS) for y in (1.35, 1.44)]; M.box((0, 1.52), (.50, .44, H_ - .004), 0, 0, RS2); s.box('terr', (1.9, .75, .05), rs, .004, loc=(0, 1.68, H_ - .024))
    for a in range(5):  # the other walls of the eight sided tower, behind
        q = math.pi * (a + 1) / 4 - math.pi / 4; c = (.96 * math.cos(q), .72 + .96 * math.sin(q)); a not in (2,) and M.box(c, (.80, .07, 1.86 if a < 4 else 1.86), q + math.pi / 2, -.01, RS); a not in (2,) and M.box(c, (.80, .085, .02), q + math.pi / 2, 1.60, MB)
    for z, w in ((H_, .26), ): o = s.cut('gate', [comb(.74, .66, 1, .27, .52)], .10, rs, .004); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 1.50, H_)
    M.box((0, 1.45), (.80, .16, .03), 0, H_ + .66, MB); M.make(K, 'tower', st); [s.lamp((-.245, y, z), .82, 1.6, .0) for y, z in ((.12, .62), (.92, 1.36))]; [s.box('led', (.07, .11, .014), rs, .003, loc=(-.225, y + .0, z - .008)) for y, z in ((.12, .62), (.92, 1.36))]
    dk, em = dusk(s, ['#d98a4a', '#c9a878', '#7fa394', '#33596a', '#16283c'], 3.4, .6, 3.4, 55, 125, .7); e = _stick(s); return dict(S=s, base=s.rest(e), e=e, em=em)
TW, GT = (.36, .30), (-.52, .10)
@stage
def delhi(b, K):
    s = Model(b, K); RV = way([(.95, -1.1), (.74, -.55), (.80, -.05), (.70, .45), (.80, 1.1)]); riv = lambda x, y: near(RV, x, y); land = lambda x, y: .012 * ss(.10, .13, riv(x, y)) * (1 - ss(.9, 1.1, x)) - .008 + .012 * ss(.12, .15, riv(x, y)) * ss(.85, .95, x) + .003 * nz(x * 8, y * 8); FT = [(.10, -.02), (.58, -.02), (.58, .62), (.10, .62)]; inf = lambda x, y: (x > .075) & (x < .605) & (y > -.045) & (y < .645)
    s.table(land, lambda x, y, z: (lambda n, gr: (rgb('#b08a5a') * (1 - n * .5) + rgb('#94703f') * n * .5) * (1 - gr) + rgb('#66703c') * gr)(nz(x * 6, y * 6, 4)[..., None], ((1 - ss(.14, .24, riv(x, y))) * .8 + .8 * inf(x, y) * nz(x * 9, y * 9, 7))[..., None]), tex='sandy_gravel', size=.22); s.sea(.0, c='#23464a', c2='#476a62'); M, W, F_ = Mini(4), Mini(5), Mini(6); m = s.mini(); g = M.g
    town(M, W, lambda x, y: (riv(x, y) > .16) & (x < .66) & ~inf(x, y) & (np.hypot(x - GT[0], y - GT[1]) > .05), z=land, h=(.012, .032), cols=('#c9a878', '#b98f60', '#d6bb90', '#a87a52', '#e2d3b6'), skip=.08, lanes=(7, 9)); wall(F_, FT + [FT[0]], .046, .016, RS, .008)
    for x, y in FT: F_.lathe((x, y), [(.026, 0), (.023, .058), (.026, .062), (.020, .066), (0, .066)], 12, 0, RS2); chhatri(F_, (x, y), .011, .066)
    for c, r in (((.34, -.026), 0), ((.10, .30), math.pi / 2)): F_.box(c, (.070, .040, .072), r, 0, RS, lip=.003); d = rot2(A([(-.021, -.0), (.021, .0)]), r); [chhatri(F_, A(c) + q, .010, .072) for q in d]
    arcade(F_, (.319, -.0465), (.361, -.0465), .004, .052, 1, RS); T_ = F_
    # the tower: eight sides, two floors, a kiosk on the roof
    for z, r, h in ((0, .046, .052), (.052, .043, .044)): T_.lathe(TW, [(r, 0), (r, h), (r + .004, h + .001), (r + .004, h + .004), (r - .002, h + .005), (0, h + .005)], 8, z, RS, rot=math.pi / 8, soft=False); [(lambda a, b_: arcade(T_, a, b_, z + .006, h * .66, 1, RS, d=.55))(*(A(TW) + A([(r * math.cos(q), r * math.sin(q)) for q in (math.pi / 8 + k * math.pi / 4, math.pi / 8 + (k + 1) * math.pi / 4)]))[::1]) for k in range(8)]; T_.lathe(TW, [(r + .0007, 0), (r + .0007, .0022)], 8, z + h * .86, MB, rot=math.pi / 8, soft=False)
    [T_.lathe(A(TW) + (.041 * math.cos(q), .041 * math.sin(q)), [(.0022, 0), (.0022, .007), (0, .009)], 6, .101, RS) for q in np.arange(16) * TAU / 16]; chhatri(T_, TW, .017, .101, h=1.3)
    # the mosque of the fort: five arches, a dome
    T_.box((.33, .55), (.170, .045, .050), 0, 0, '#b0683f', lip=.003); arcade(T_, (.247, .5273), (.413, .5273), .002, .036, 5, RS); T_.lathe((.33, .55), onion(.026, .034), 22, .052, MB); mt = (GT[0], GT[1]); shaft(T_, mt, .115, .008, 0, '#c08a5e'); L_ = Mini(8); L_.ball((mt[0], mt[1], .122), .0075, '#ffdf9a', lit=.02); [z.make(K, n, q) for z, n, q in ((M, 'town', m), (W, 'win', m), (F_, 'fort', m))]; lm = L_.make(K, 'call', s.mini('callp', em='#ffd98a')); pt = K.point((mt[0], mt[1] - .02, .125), 0, '#ffc870', .01); s.grow('tree', s.scatter(80, lambda x, y: (riv(x, y) > .15) & (riv(x, y) < .27), gap=.045), .034); s.grow('tree', [(x, y) for x, y in ((.17, .08), (.22, .16), (.50, .10), (.48, .44), (.18, .46), (.25, .38), (.52, .52), (.42, .13))], .036); bo = s.boat(k=.07, kind='row', loc=(.79, -.30, .003), rot=1.4); return dict(S=s, base=s.rest(), call=(L_.o, pt))
@stage
def delhi_r(b, K):
    s = Model(b, K); s.table(lambda x, y: -.05 + 0 * x, '#7a5a42', R=1.3, tex='sandy_gravel', size=.4, n=(30, 200)); rs = tile(K, 'rs', 'worn_plaster_wall', .5, '#b5694c', .8, 1.); M = Mini(4); g = M.g; m = s.ground('worn_plaster_wall', .4, .85, .8); M.lathe((0, 0), [(0, 0), (.98, 0), (.98, .05), (0, .05)], 8, -.05, RS2, rot=math.pi / 8, soft=False)
    for x in np.arange(-.9, .91, .15):
        for y in np.arange(-.9, .91, .15): max(abs(x), abs(y), (abs(x) + abs(y)) / 1.41) < .86 and M.box((x, y), (.142, .142, .006), 0, 0, M.tint('#b0644a', .10))
    for k in range(8):
        a, b_ = [A((.95 * math.cos(q), .95 * math.sin(q))) for q in (math.pi / 8 + k * math.pi / 4, math.pi / 8 + (k + 1) * math.pi / 4)]
        if k in (5,): continue
        c = (a + b_) / 2; an = math.atan2(*(b_ - a)[::-1]); M.box(c, (.73, .05, .10), an, 0, RS); [M.box(a + (b_ - a) * (i + .5) / 7, (.066, .045, .050), an, .10, RS, taper=.35) for i in range(7)]; M.box(c, (.735, .055, .008), an, .088, MB)
    M.make(K, 'roof', m); s.box('tb', (.42, .30, .022), 'oak', .005, loc=(.05, .08, .125)); [s.bar('lg', (.05 + x, .08 + y, .006), (.05 + x, .08 + y, .115), .013, 'oak', 10) for x in (-.18, .18) for y in (-.12, .12)]
    e = K.empty('arm', (.03, .08, .137)); br = s.m('brass'); s.turn('af', [(0, 0), (.060, 0), (.055, .010), (.018, .018), (.010, .05), (.012, .075), (0, .075)], 'brass', 40, par=e); ar = K.empty('ar', (0, 0, .205), e); q = lambda r, n_: tube(A([(r * math.cos(a), r * math.sin(a), 0) for a in np.linspace(0, TAU, 65)]) @ n_, .0042, 8); Rx = lambda a: A([(1, 0, 0), (0, math.cos(a), -math.sin(a)), (0, math.sin(a), math.cos(a))]); Rz = lambda a: A([(math.cos(a), -math.sin(a), 0), (math.sin(a), math.cos(a), 0), (0, 0, 1)]); s.merge('a1', [q(.130, Rx(math.pi / 2) @ Rz(.5)), q(.130, Rx(math.pi / 2) @ Rz(2.0))], br, par=ar); r2 = K.empty('r2', (0, 0, 0), ar); r2.rotation_euler = (.42, .2, 0); s.merge('a2', [q(.123, np.eye(3)), q(.114, Rx(.41))], br, par=r2); s.merge('a3', [egg((0, 0, 0), (.018, .018, .018))], K.mat('tq', '#2f9a94', .35, Coat_Weight=.5), par=ar)
    s.book(w=.13, d=.18, h=.035, c='#6b2f1c', loc=(.20, .06, .137), rot=(0, 0, .3)); s.lamp((-.12, .02, .136), .62, .9, 2.6); s.merge('cu', [(lambda V, F: (np.sign(V) * np.abs(V) ** .55 * (.13, .13, .035) + (.0, -.30, .045), F))(*FK.ico(4))], K.mat('cus', '#7a1f2c', .85, Sheen_Weight=.4)); st = _stick(s); st.location = (.27, -.075, .183); st.rotation_euler = (0, -1.05, 1.15)
    dk, em = dusk(s, ['#e08a45', '#e2b070', '#a9bd94', '#5f9a90', '#2c5a6c', '#142a40'], 3.6, -.25, 3.3, 20, 160, .85); C_ = Mini(9)
    for i in range(150): a = math.radians(g.uniform(20, 160)); C_.box((3.3 * math.cos(a), 3.3 * math.sin(a)), (g.uniform(.05, .14), .06, g.uniform(.05, .17)), a, -.1, '#3a2c2a')
    for a, h in ((70, .46), (112, .36), (127, .5)): a = math.radians(a); shaft(C_, (3.2 * math.cos(a), 3.2 * math.sin(a)), h, .022, -.05, '#33262a')
    for a in (84, 100): a = math.radians(a); C_.lathe((3.2 * math.cos(a), 3.2 * math.sin(a)), onion(.13, .17), 18, .10, '#3a2c2e')
    C_.make(K, 'far', s.mini()); v = s.merge('venus', [egg((0, 0, 0), (.0095,) * 3)], K.mat('vn', '#fffbe8', 1, emit=60)); return dict(S=s, base=s.rest(), em=em, v=v, ar=ar)
def _tomb(M, c, k, body, trim, dome, mins=False):
    """a great tomb on a wide base: eight sided corners, one tall arch on each side, a high dome, four kiosks"""
    X = lambda x, y: (c[0] + x * k, c[1] + y * k); w = 1.18; M.box(c, (w * 2 * k, w * 2 * k, .24 * k), 0, 0, body, lip=.012 * k)
    for q in range(4): a, b_ = [A(c) + rot2(A((x, -w)), q * math.pi / 2) * k for x in (-w * .97, w * .97)]; arcade(M, a, b_, .012 * k, .18 * k, 17, body, dark='#5a3226' if not mins else '#b9b4a8', d=.62)
    P = [(-.44, -.60), (.44, -.60), (.60, -.44), (.60, .44), (.44, .60), (-.44, .60), (-.60, .44), (-.60, -.44)]; z = .24 * k; h = .60 * k; V = A([(*X(*p), q) for q in (z, z + h) for p in P]); M.put(V, [(i, (i + 1) % 8, (i + 1) % 8 + 8, i + 8) for i in range(8)] + [(8, 9, 10, 11), (8, 11, 12, 15), (12, 13, 14, 15)], body, 0)
    for q in range(4):
        R_ = lambda x, y: tuple(A(c) + rot2(A((x, y)), q * math.pi / 2) * k); M.box(R_(0, -.60), (.40 * k, .05 * k, .74 * k), q * math.pi / 2, z, trim, lip=.006 * k); o = .626; arcade(M, R_(-.15, -o), R_(.15, -o), z, .60 * k, 1, body, dark='#4a2a20' if not mins else '#8f8b84', d=1.)
        for x in (-.33, .33): [arcade(M, R_(x - .085, -.6005), R_(x + .085, -.6005), z + zz * k, .22 * k, 1, body, dark='#5a3226' if not mins else '#a5a198', d=.82) for zz in (.02, .30)]
        a, b_ = R_(.44, -.60), R_(.60, -.44); [arcade(M, a, b_, z + zz * k, .22 * k, 1, body, dark='#5a3226' if not mins else '#a5a198', d=.6) for zz in (.02, .30)]; chhatri(M, R_(.40, -.40), .085 * k, z + h, trim, dome, h=1.1); mins or [chhatri(M, R_(x, -.57), .032 * k, z + .74 * k, trim, dome, h=1.1) for x in (-.15, .15)]
    M.lathe(c, [(.30 * k, 0), (.30 * k, .20 * k), (.32 * k, .21 * k), (.29 * k, .22 * k)], 32, z + h, trim if not mins else body); M.lathe(c, onion(.31 * k, .46 * k) if not mins else onion(.33 * k, .60 * k), 36, z + h + .22 * k, dome); M.lathe(c, [(.020 * k, 0), (.012 * k, .12 * k), (0, .15 * k)], 10, z + h + (.68 if not mins else .82) * k, '#c9a04a')
    for x in (-1, 1):
        for y in (-1, 1):
            if mins: p = X(1.08 * x, 1.08 * y); M.lathe(p, [(.070 * k, 0), (.062 * k, .42 * k), (.082 * k, .43 * k), (.082 * k, .46 * k), (.058 * k, .47 * k), (.052 * k, .86 * k), (.074 * k, .87 * k), (.074 * k, .90 * k), (.048 * k, .91 * k), (.044 * k, 1.20 * k)], 16, z, body); chhatri(M, p, .055 * k, z + 1.20 * k, body, dome, h=1.)
def _garden(s, K, C, k, body, trim, dome, mins, seed):
    W_ = (.030, .85); path = lambda x, y: np.minimum(np.abs(x), np.abs(y)); s.table(lambda x, y: 0 * x, lambda x, y, z: (lambda p, n: (rgb('#5c7434') * (1 - n * .5) + rgb('#7d8240') * n * .5) * (1 - p) + rgb('#c2976a' if not mins else '#cdbfa8') * p)((1 - ss(.052, .056, np.minimum(path(x, y), np.minimum(np.abs(np.abs(x) - .52), np.abs(np.abs(y) - .52)))))[..., None], nz(x * 7, y * 7, 3)[..., None]), tex='sandy_gravel', size=.16, n=(300, 640)); M = Mini(seed); _tomb(M, (0, C), k, body, trim, dome, mins); wt = K.mat('wat%d' % seed, '#2f5f66', .05, Coat_Weight=.6)
    for x, y, w, h in ((0, -.48, .020, .84), (-.46, 0 if C else 0, .56, .020), (.46, 0, .56, .020), (0, .72, .020, .34)): abs(y - C) > .2 and s.box('wa', (w, h, .002), wt, 0, loc=(x, y, .0022)); abs(y - C) > .2 and [M.box((x + dx * (w / 2 + .003), y + dy * (h / 2 + .003)), (.004, h, .006) if dx else (w, .004, .006), 0, 0, trim) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)) if (dx and h > w) or (dy and w > h)]
    M.make(K, 'tomb', s.mini('tombp', .7, (70, .3, .0012), .10)); g = np.random.default_rng(seed); s.grow('cypress', [(sx * .075, y) for sx in (-1, 1) for y in np.arange(-.90, -.36, .062)], .052, .1); s.grow('tree', s.scatter(90, lambda x, y: (np.minimum(path(x, y), np.minimum(np.abs(np.abs(x) - .52), np.abs(np.abs(y) - .52))) > .085) & (np.maximum(np.abs(x), np.abs(y - C)) > .42), gap=.07, seed=seed), .05); return M
@stage
def delhi_h(b, K):
    s = Model(b, K); _garden(s, K, .14, .27, RS, '#b8694a', MB, False, 6); n = 26; g = np.random.default_rng(5); lane = np.where(np.arange(n) % 2, 1, -1) * g.uniform(.020, .038, n); sp = g.uniform(.02, .035, n); y0 = g.uniform(0, 1, n); bd = [s.beads(9, .0062, c) for c in ('#d8d2c4', '#2f6fae', '#c2453a')]; ph = s.beads(12, .0022, '#dff2ff', lit=True)
    def walk(t): y = -.90 + ((y0 + t * sp) % 1.) * .70; P = np.column_stack([lane, y, .009 + .0016 * np.abs(np.sin(t * 7 + np.arange(n)))]); [q(P[i::3]) for i, q in enumerate(bd)]; ph(P[:12] + (0, .0065, .0035))
    return dict(S=s, base=s.rest(), walk=walk)
@stage
def delhi_j(b, K):
    s = Model(b, K); _garden(s, K, .30, .25, '#f1ece2', '#f6f2ea', '#f8f5ee', True, 7); return dict(S=s, base=s.rest())
@stage
def delhi_c(b, K):
    s = Model(b, K); s.table(lambda x, y: 0 * x, '#8a7a66', R=1.4, tex='marble_01', size=.9, n=(30, 200)); M = Mini(4); st = s.ground('white_plaster_02', .6, .9, .6); sc = [comb(1.0, .80, 1, .34, .50, 1.1)]
    for i in range(3): q = math.pi / 2 + (i - 1) * math.pi / 4; c = (1.16 * math.cos(q), 1.16 * math.sin(q)); o = s.cut('wl', [comb(.965, 1.02, 1, .27, .50, 1.1)], .10, st, .004); o.rotation_euler = (math.pi / 2, 0, q - math.pi / 2); o.location = (*c, 0); M.box(c, (1.0, .12, .60), q - math.pi / 2, 1.02, '#d9cdb8'); M.box(A(c) * .955, (.965, .012, .022), q - math.pi / 2, 1.05, '#a4553a')
    M.make(K, 'wl', st); gl = tile(K, 'jm', 'worn_plaster_wall', .5, '#b98a6a', .8, .8)
    for i in range(3):  # stone lattices in the arches: small round holes, never bars that cross
        q = math.pi / 2 + (i - 1) * math.pi / 4; L = [[(-.29, 0), (.29, 0), (.29, .88), (-.29, .88)]] + [[(x + (.031 if j % 2 else 0) + .022 * math.cos(a), .04 + j * .054 + .022 * math.sin(a)) for a in np.arange(6) * TAU / 6 + .52] for j in range(16) for x in np.arange(-.248, .235, .062)]; o = s.cut('jali', L, .014, gl, 0); o.rotation_euler = (math.pi / 2, 0, q - math.pi / 2); o.location = (1.18 * math.cos(q), 1.18 * math.sin(q), 0)
    mb = K.mat('mb', '#e6e0d4', .28, bump=(8, .2, .002), Coat_Weight=.3); [s.box('ce', q_, mb, .006, loc=(0, .30, z)) for q_, z in (((.92, .50, .07), .035), ((.78, .38, .07), .105), ((.64, .26, .16), .22))]; s.lamp((-.50, -.10, 0), 1.6, 5., -.3); dst = s.drops(90, .0022, K.mat('ds', '#fff0cc', 1, emit=1.6)); g = np.random.default_rng(4); Q = np.column_stack([g.uniform(-.55, .6, 90), g.uniform(-.2, .75, 90), g.uniform(.25, 1.1, 90)]); w = g.uniform(.3, 1., (90, 3)); sun = K.area((1.2, 2.9, 2.3), (0, .2, .1), .25, 420, '#ffd9a0'); sun.visible_camera = False
    def fly(t): dst(Q + .035 * np.sin(w * t * .8 + np.arange(90)[:, None]))
    return dict(S=s, base=s.rest(), fly=fly, sun=sun)
def _in(T, d=.42, em=.7): T['S'].sky(d, .35, low=.55, side=1.25); T['em'].default_value = em
def _t0(T, t, u, L): _in(T); show_(T['e'], True); lay(T['e'], t + .25)
V(140, 'delhi_t', ((.24, -.86, .78), (.02, .55, .74)), ((.12, -1.10, .60), (.0, .10, .34)), (36, 38), 2.8, ex=1., f=_t0, up=.15, step=1, secs=4)  # @0 a narrow stone staircase, cut open like a doll's house; a walking stick comes down it alone, step by step, and lies still
def _d1(T, t, u, L, d=(.5, .22), n=(.4, .7), lamps=(.55, 1.)): T['S'].sky(mix(*d, u), mix(*n, u), low=.75, side=.2, lamps=mix(*lamps, u)); show_(T['call'][0], False)
V(141, 'delhi', ((.22, -.10, .19), (.36, .30, .07)), ((-.10, -1.05, .66), (.16, .12, .03)), (46, 46), 2., ex=.55, f=_d1, step=4, secs=4)  # @1 the tower stands in a red fort by a river; around it Delhi in the winter dusk, full of lamps
def _d2(T, t, u, L): k = 1 - ease(L * .06, L * .34, t) + ease(L * .42, L * .95, t); _d1(T, t, u, L, (.20, .16), (.75, .8), (k, k))
V(142, 'delhi', ((-.46, -1.12, .52), (-.06, .02, .02)), ((-.30, -1.34, .72), (.02, .06, .02)), (46, 46), 2., ex=.6, f=_d2, step=3, secs=6)  # @2 every lamp of the city goes out; then, slowly, one after another, they come back
def _r3(T, t, u, L): T['S'].sky(.42, .3, low=.7, side=.9); T['v'].location = (-.55, 3.3, .82 + .20 * u); T['ar'].rotation_euler = (0, 0, .5 + .10 * t)
V(143, 'delhi_r', ((.36, -1.25, .52), (.02, .06, .24)), ((.22, -1.42, .44), (-.02, .06, .30)), (38, 36), 3., ex=.55, f=_r3, step=4, secs=5)  # @5 the flat roof at dusk: a low table, brass rings that follow the sky, a stick leaning; far over the city one point of light
def _t4(T, t, u, L): _in(T, .34, .5)
V(144, 'delhi_t', ((.04, 1.375, 1.66), (.0, 1.06, 1.06)), ((.02, 1.30, 1.50), (.0, .98, 1.0)), (32, 34), 2.4, ex=1.3, f=_t4, step=2, secs=3)  # @7 from the roof, down: the first step, then the second, worn and shining like soap
def _d5(T, t, u, L): T['S'].sky(.20, .75, low=.8, side=.2, lamps=.34); k = ease(.3, 1.0, t); L_, p = T['call']; show_(L_, k > .3); p.data.energy = .035 * k
V(145, 'delhi', ((-.72, -.62, .20), (-.52, .10, .085)), ((-.64, -.40, .17), (-.52, .10, .100)), (48, 50), 2., ex=.7, f=_d5, step=3, secs=3)  # @8 far away, high on a small tower, one lamp goes on
def _lean(T, k=0.): e = T['e']; show_(e, True); a = 1.22 - 1.05 * k; e.location = (-.10 + .02 * k, 1.150 - .02 * k, 1.020 + .185 * math.sin(a) + .012); e.rotation_euler = (0, -a, math.pi)
def _t6(T, t, u, L): _in(T, .42, .6); _lean(T)
V(146, 'delhi_t', ((.30, .20, 1.32), (-.04, 1.14, 1.10)), ((.24, .34, 1.28), (-.05, 1.14, 1.10)), (38, 38), 2.2, ex=.8, f=_t6, step=6, secs=3)  # @9 the second step: the stick leans against the wall, as if somebody had sat down next to it
def _t7(T, t, u, L):
    _in(T, .34, .5); t0 = L * .30; k = ease(t0 - .35, t0 + .15, t) ** 2
    if t < t0 + .15: _lean(T, k)
    else: show_(T['e'], True); lay(T['e'], t - t0 - .15, i0=11)
V(147, 'delhi_t', ((.08, 1.375, 1.68), (-.03, .98, 1.02)), ((.05, 1.31, 1.56), (-.0, .55, .58)), (32, 32), 3., ex=1.4, f=_t7, step=1, secs=3)  # @10 seen from the top: the stick slips, falls, and tumbles down the stairs, away from us
def _t8(T, t, u, L): k = 1 - .75 * ease(L * .2, L, t); T['S'].sky(.42 * k, .35, low=.55, side=1.25); T['em'].default_value = .5 * k; show_(T['e'], True); lay(T['e'], 40.); [setattr(p.data, 'energy', p.data.energy * k) for _, p in getattr(T['S'], 'fl', [])]
V(148, 'delhi_t', ((.22, -1.05, .60), (.02, -.24, .06)), ((.10, -.98, .74), (.02, -.20, .06)), (42, 42), 2.2, ex=.8, f=_t8, step=5, secs=3)  # @11 the stick lies at the foot of the stairs; the light goes slowly
V(149, 'delhi_h', ((.05, -1.45, .36), (.0, .02, .10)), ((-.22, -1.16, .30), (.0, .10, .12)), (46, 46), 2.2, ex=.25, f=lambda T, t, u, L: (T['S'].sky(.80, low=.35, side=.95), T['walk'](t)), step=3, secs=3)  # @12 a garden cut in four by thin lines of water; in the middle a tomb of red stone with a white dome, small visitors with phones
V(150, 'delhi_j', ((-.16, -1.20, .30), (.0, .16, .13)), ((.04, -1.42, .30), (.0, .16, .13)), (46, 46), 2.2, ex=.1, f=lambda T, t, u, L: T['S'].sky(.80, low=.45, side=.95), step=5, secs=3)  # @13 the same garden, the same shape, now all in white marble: the Taj Mahal
V(151, 'delhi_c', ((.40, -1.62, .62), (.0, .30, .34)), ((.10, -1.44, .54), (.0, .30, .34)), (36, 36), 2.6, ex=.3, f=lambda T, t, u, L: (T['S'].sky(.22, .3, low=.5, side=1.2), T['fly'](t)), step=4, secs=6)  # @14 under the dome: a plain stone, one lamp at its foot, dust turning slowly in the light of the window
def _t12(T, t, u, L): T['S'].sky(.5, .3, low=.35, side=mix(.95, 1.6, u)); T['em'].default_value = .7
V(152, 'delhi_t', ((-.02, .46, 1.30), (.0, 1.15, 1.02)), ((.04, .62, 1.22), (.0, 1.15, 1.02)), (42, 44), 2., ex=1., f=_t12, step=4, secs=6)  # @16 the second step, empty, very close; the light moves slowly across it
