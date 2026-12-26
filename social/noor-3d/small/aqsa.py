# ---- 4 One ring in the stone (60-79): the hill of al-Aqsa in Jerusalem, and the ring the prophets used for tying up their animals. Nobody is drawn, not even as a bead
def hill(x, y): d = np.maximum(np.abs(x) - (.335 - .04 * y), np.abs(y) - .50); n = nz(x * 3, y * 3, 3); return np.where(d < 0, .100, .0) + (1 - ss(-.0, .5, d)) * (.045 + .03 * n) * (d >= 0) + .006 * nz(x * 9, y * 9)
IN_ = lambda x, y, g=0.: np.maximum(np.abs(x) - (.335 - .04 * y), np.abs(y) - .50) < -g
@stage
def aqsa(b, K):
    s = Model(b, K); TOP = .104; s.table(lambda x, y: hill(x, y) - .012 * (~IN_(x, y)), lambda x, y, z: (lambda n, i: (rgb('#a89a78') * (1 - n * .5) + rgb('#7f7f4e') * n * .5) * (1 - i) + (rgb('#c6b795') * (1 - n * .4) + rgb('#9aa06a') * n * .4) * i)(nz(x * 7, y * 7, 4)[..., None], IN_(x, y)[..., None] * 1.), tex='sandy_gravel', size=.22, bump=.7)
    M, W, B_, T_ = Mini(4), Mini(5), Mini(6), Mini(7); m = s.mini(); st = '#d3c5a4'; g = M.g
    # the great wall around the hill, stone on stone
    cn = [A((sx * (.335 - .04 * sy * .5) + sx * .006, sy * .506)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for p, q in zip(cn, cn[1:] + cn[:1]):
        d = q - p; L = np.hypot(*d); a = math.atan2(d[1], d[0]); k = int(L / .030)
        for j in range(9):
            for i in range(k): M.box(p + d * ((i + .5 * (j % 2) + .25) / k), (L / k * .97, .016 - .0006 * j, .0136), a, -.006 + j * .0140, M.tint(st, .06))
        for i in range(k): M.box(p + d * ((i + .5) / k), (L / k * .5, .010, .009), a, .119, M.tint(st, .05))
    # the paving, the raised floor in the middle, steps with arches
    for x in np.arange(-.21, .22, .0245):
        for y in np.arange(-.40, .44, .0245): (abs(x) < .16 or abs(y) < .03) and abs(x) < .20 and M.box((x, y), (.0238, .0238, .004), 0, TOP - .002, M.tint('#cfc2a4', .05))
    M.box((0, .06), (.29, .30, .016), 0, TOP - .002, '#cbbd9b'); [M.box((x, y), (.0205, .0205, .002), 0, TOP + .0138, M.tint('#d8ccae', .05)) for x in np.arange(-.13, .14, .021) for y in np.arange(-.075, .20, .021)]
    for p, a in (((0, -.10), 0), ((0, .22), math.pi), ((-.155, .06), -math.pi / 2), ((.155, .06), math.pi / 2)):
        for j in range(4): M.box(rot2(A((0, -.006 - .006 * j)), a) + A(p), (.085, .007, .013 - .0032 * j), a, TOP, '#d6caad')
        for i in range(5): M.lathe(rot2(A(((i - 2) * .019, .004)), a) + A(p), [(.0030, 0), (.0024, .002), (.0022, .026), (.0030, .028)], 8, TOP + .014, '#e2d8c0')
        o = s.cut('arc', [[(x, z) for x, z in comb(.084, .024, 4, .40, .20)]], .006, 'stone', .0008); o.rotation_euler = (math.pi / 2, 0, a); q = rot2(A((0, .004)), a) + A(p); o.location = (*q, TOP + .041)
        for i in range(5): W.ball((*(rot2(A(((i - 2) * .019, -.003)), a) + A(p)), TOP + .034), .0019, '#ffd08a', lit=.10 + .07 * i)
    # the buildings of later: the dome of gold, the dome of lead, the towers
    oc = [(math.cos(TAU * (i + .5) / 8), math.sin(TAU * (i + .5) / 8)) for i in range(8)]; B_.lathe((0, .06), [(.066, 0), (.066, .014), (.067, .0145)], 8, TOP + .014, '#d9cfb8', rot=math.pi / 8, soft=False); B_.lathe((0, .06), [(.0662, .0), (.0662, .022), (.060, .024), (.030, .032)], 8, TOP + .0285, '#2f6f86', rot=math.pi / 8, soft=False); B_.lathe((0, .06), [(.033, 0), (.033, .022), (.0345, .024)], 32, TOP + .056, '#3a7f92'); B_.lathe((0, .06), [(r * 1.0, z) for r, z in ((.034, 0), (.0355, .010), (.034, .022), (.029, .034), (.020, .044), (.009, .050), (0, .052))], 40, TOP + .079, '#d9a32e'); B_.lathe((0, .06), [(.0018, 0), (.001, .010), (0, .012)], 8, TOP + .130, '#d9a32e')
    [B_.box((math.cos(a) * .0615, .06 + math.sin(a) * .0615), (.007, .0012, .013), a + math.pi / 2, TOP + .015, '#4a3a2a') for a in np.arange(8) * TAU / 8]; [B_.box((c * .0618 + -s_ * dx, .06 + s_ * .0618 + c * dx), (.006, .0010, .010), math.atan2(s_, c) + math.pi / 2, TOP + .034, '#e8dcc0') for a in np.arange(8) * TAU / 8 for c, s_ in [(math.cos(a), math.sin(a))] for dx in (-.013, 0, .013)]
    B_.box((0, -.385), (.115, .160, .042), 0, TOP, '#d0c3a5'); B_.roof((0, -.385), (.160, .115), .014, math.pi / 2, TOP + .042, '#8e938f', hip=0, over=.02); B_.lathe((0, -.425), [(.024, 0), (.024, .014)] + [(r, .014 + z) for r, z in cap(.0235, 1.1)], 28, TOP + .046, '#7d8587'); B_.lathe((0, -.425), [(.0014, 0), (0, .010)], 8, TOP + .085, '#7d8587'); [B_.box((x, -.303), (.011, .003, .026), 0, TOP, '#5a4a38') for x in np.linspace(-.045, .045, 5)]
    for p, h in (((-.315, .30), .085), ((-.325, .02), .08), ((-.20, -.46), .07), ((.10, .485), .085)): B_.box(p, (.017, .017, h), 0, TOP, st); B_.box(p, (.023, .023, .003), 0, TOP + h, st); B_.lathe(p, [(.007, 0), (.007, .016)] + [(r, .016 + z) for r, z in cap(.0072, 1.3, 7)], 12, TOP + h + .003, st)
    [(B_.lathe(p, [(.011, 0), (.011, .012)] + [(r, .012 + z) for r, z in cap(.0115, 1., 7)], 8, TOP + dz, '#cdbf9f')) for p, dz in (((.09, .15), .014), ((-.10, .13), .014), ((.21, .25), 0), ((-.24, -.12), 0), ((.10, -.20), 0))]
    town(M, W, lambda x, y: (~IN_(x, y, -.045)) & (np.hypot(x, y) < .97) & (x < .52), z=lambda x, y: hill(x, y) - .012, cell=.043, h=(.018, .042), cols=('#d0c2a0', '#c4b48f', '#dccfb0', '#b9a985'), lanes=(5, 5), skip=.06, turn=lambda x, y: .25 * math.sin(4 * x + 3 * y)); T_n = [(x, y) for x, y in s.scatter(150, lambda x, y: IN_(x, y, .025) & ~((np.abs(x) < .175) & (y > -.15) & (y < .27)) & ~((np.abs(x) < .075) & (y < -.10)), gap=.026)]
    for z, n in ((M, 'hill'), (W, 'win'), (B_, 'domes')): z.make(K, n, m)
    s.grow('olive', T_n[:105], .046, .3, TOP); s.grow('cypress', T_n[105:130], .070, .25, TOP); s.grow('olive', s.scatter(70, lambda x, y: x > .55, gap=.05), .05); [T_.ball((x + .013, y - .012, TOP + .004), .0021, '#ffce86', lit=float(g.uniform(.25, .95))) for x, y in T_n[::2]]; T_.make(K, 'treelamps', m)
    return dict(S=s, base=s.rest(), dome=B_.o)
@stage
def aqsa_r(b, K):
    s = Model(b, K); g = np.random.default_rng(3); s.table(lambda x, y: .004 * nz(x * 6, y * 6), '#8f8468', R=1.35, tex='sandy_gravel', size=.5, n=(50, 200)); M = Mini(4); m = s.ground('rock_face_03', .60, .92, .8); c = '#b39a6a'; y0 = .12
    for j in range(6):
        h = .235; z = j * h - .02; x = -1.35 + (.23 if j % 2 else 0) + (.17 if j == 2 else 0)
        while x < 1.2:
            w = float(g.uniform(.36, .58)); cx = x + w / 2; t = M.tint(c, .07); M.box((cx, y0 + .15), (w - .008, .30, h - .008), 0, z, t); M.box((cx, y0 + .15 + g.normal(0, .003)), (w - .055, .322, h - .055), 0, z + .024, t); x += w
    M.box((0, y0 + .17), (2.72, .28, 1.40), 0, 0, '#7d6f52')
    for i in range(11):
        for j in range(4): w = .245; M.box((-1.2 + i * w + .12 * (j % 2), y0 - .14 - j * .235), (w - .008, .228, .03), float(g.normal(0, .006)), -.012 + g.normal(0, .002), M.tint('#b9a980', .08))
    M.make(K, 'wall', m); ir = K.mat('iron', '#3c3632', .62, .85, bump=(30, .5, .004)); e = K.empty('ring', (.0, y0 - .034, .665)); t = np.linspace(0, TAU, 49); s.merge('rg', [tube([(.098 * math.sin(a), 0, -.092 + .098 * math.cos(a)) for a in t], .0125 + .001 * np.sin(5 * t), 14)], ir, par=e); s.merge('eye', [tube([(-.0, y0 + .02, .675), (0, y0 - .010, .678), (0, y0 - .036, .682), (0, y0 - .056, .668), (0, y0 - .036, .650), (0, y0 - .010, .654), (0, y0 + .02, .657)], .0095, 12), brick((.055, .012, .062), (0, y0 - .012, .666))], ir)
    s.merge('groove', [tube([(.108 * math.sin(a), y0 - .0085, .665 - .092 + .108 * math.cos(a)) for a in np.linspace(math.pi * .62, math.pi * 1.38, 24)], .0065, 8)], K.mat('worn', '#8d7d59', 1.)); s.grow('olive', [(.92, -.28), (-1.02, -.42), (1.12, .02)], .62, .2, 0.); s.grow('bush', [(-.62, .05), (.52, .07), (.33, .085), (-.25, .09)], .075, .3, .0)
    s.box('shelf', (.13, .13, .02), 'stone', .004, loc=(-.27, y0 - .05, .56)); s.lamp((-.30, y0 - .05, .570), .95, 7.); lp = s.fl[-1][0]; return dict(S=s, base=s.rest(), ring=e, lp=lp)
@stage
def aqsa_n(b, K):
    s = Model(b, K); s.table(lambda x, y: 0 * x, '#8f8468', R=2.1, tex='sandy_gravel', size=.5, n=(40, 200)); M = Mini(4); m = s.ground('plastered_wall_04', .55, .92, 1.4); g = M.g; c = '#cbbb95'; X = (-.95, 0., .95)
    for i in range(18):
        for j in range(17): M.box((-1.9 + i * .225, 1.0 - j * .225), (.219, .219, .03), 0, -.014 + g.normal(0, .0015), M.tint('#bcae89', .06))
    M.make(K, 'floor', m); L_ = [[(-1.62, 0), (-1.62, 1.42), (1.62, 1.42), (1.62, 0)]]; P = [(-1.62, 0), (-1.62, 1.42), (1.62, 1.42), (1.62, 0)]
    for x in X[::-1]: P += [(x + .34, 0), (x + .34, .62)] + [(x + .34 * math.cos(q), .62 + .34 * math.sin(q)) for q in np.linspace(0, math.pi, 26)[1:-1]] + [(x - .34, .62), (x - .34, 0)]
    s.cut('arcade', [P], .22, tile(K, 'st2', 'plastered_wall_04', .9, '#d9c8a0', .92, .9), .012, loc=(0, .26, 0), rot=(math.pi / 2, 0, 0)); q = K.mat('ink_', '#2c2014', .8)
    for x, a, e in zip(X, ('موسى', 'عيسى', 'إبراهيم'), ('Moses', 'Jesus', 'Abraham')):
        s.text(a, .25, q, .004, 'amiri', .0006, loc=(x, .040, 1.175)); s.text(e, .070, q, .004, 'young', .0006, loc=(x, .040, 1.020))
        s.bar('ch', (x, .20, .965), (x, .20, .60), .0035, 'brass'); s.turn('lp', [(0, 0), (.030, .004), (.062, .035), (.066, .070), (.050, .085), (.046, .080), (.058, .066), (.052, .036), (0, .014)], 'brass', 40, loc=(x, .20, .53)); s.merge('fl', [egg((x, .20, .640), (.012, .012, .030))], K.mat('fla', '#ffc868', 1, emit=26)); s.L['l%d' % len(s.L)] = K.point((x, .185, .67), 5., '#ffb457', .02)
    for x in (-1.45, -.475, .475, 1.45): s.turn('base', [(.155, 0), (.155, .05), (.135, .06), (.125, .10), (0, .10)], 'stone', 32, loc=(x, .26, 0))
    for x in (-1.45, -.475, .475, 1.45):
        s.box('br', (.10, .16, .018), 'stone', .003, loc=(x, .075, .74)); s.turn('cup', [(0, 0), (.026, .003), (.040, .03), (.036, .046), (.032, .043), (.034, .028), (0, .012)], 'brass', 32, loc=(x, .055, .749)); s.merge('fl', [egg((x, .055, .822), (.011, .011, .030))], K.mat('flb', '#ffc868', 1, emit=26)); s.L['l%d' % len(s.L)] = K.point((x, .035, .86), 2.2, '#ffb457', .02)
    s.box('back', (3.3, .06, 1.42), tile(K, 'st3', 'plastered_wall_04', .9, '#b9a67c', .92, .9), .01, loc=(0, 1.02, .71)); return dict(S=s, base=s.rest())
@stage
def aqsa_j(b, K):
    s = Model(b, K); AX, BX = -1.45, 1.45; ar = lambda x, y: ss(.5, .95, np.abs(x - AX) * 0 + np.hypot(x - AX, y) / .55) * (1 - ss(1.1, 1.7, np.hypot(x - AX, y) / .55)); hj = lambda x, y: .075 * (1 - ss(.16, .30, np.hypot(x - BX, y)))
    def land(x, y): r = noise(x * 2.4 + 9, y * 2.4 + 5, 6, 5, .42, ridge=True); d = .022 * np.sin(9 * x + 3.5 * np.sin(3 * y + 1) + 1.5 * nz(x * 2, y * 2)) ** 2 * ss(.55, .8, np.hypot(x - AX, y)) * ss(.4, .7, np.hypot(x - BX, y)); return ar(x, y) * (.05 + .28 * r) * (1 - .7 * ss(-.05, -.4, y)) * ss(.10, .30, np.abs(y - .15 * (x - AX))) + d + hj(x, y) + .22 * r * ss(.55, 1.2, np.abs(y)) + .004 * nz(x * 9, y * 9)
    s.table(land, lambda x, y, z: (lambda n, h: (rgb('#a98052') * (1 - n * .4) + rgb('#8a6640') * n * .4) * (1 - h) + rgb('#55463a') * h)(nz(x * 5, y * 5, 4)[..., None], ss(.05, .14, z)[..., None]), R=2.1, tex='sand_01', size=.3, n=(300, 600)); M, W = Mini(4), Mini(5); m = s.mini(); kaaba(M, (AX, 0), .050, .4, .002)
    town(M, W, lambda x, y: (np.hypot(x - AX, y) > .075) & (np.hypot(x - AX, y) < .27) & (land(x, y) < .05), z=land, cell=.036, R=.3, centre=(AX, 0), h=(.012, .024), cols=('#a8835a', '#b8946a', '#97714a'), skip=.2, lanes=(5, 5))
    town(M, W, lambda x, y: (np.hypot(x - BX, y) < .36) & (np.maximum(np.abs(x - BX), np.abs(y)) > .135), z=land, cell=.036, R=.4, centre=(BX, 0), h=(.014, .030), cols=('#cdbf9c', '#c0b08a', '#d8cbab'), skip=.1, lanes=(5, 5)); M.box((BX, 0), (.215, .215, .050), 0, .05, '#cdbf9c', lip=.004); wall(M, [(BX + sx * .105, sy * .105) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .042, .010, '#c8b993', .010, z=lambda x, y: 0 * x + .062)
    [W.ball((BX + x, y, .102), .0024, '#ffce86', lit=.02 + .3 * float(W.g.random())) for x in np.linspace(-.08, .08, 6) for y in np.linspace(-.08, .08, 6)]; [W.ball((AX + .062 * math.cos(a), .062 * math.sin(a), .010), .0022, '#ffce86', lit=.03) for a in np.linspace(0, TAU, 14, endpoint=False)]
    M.make(K, 'towns', m); W.make(K, 'win', m); s.L['a'] = K.point((AX + .02, -.09, .07), .30, '#ffb050', .01); s.L['b'] = K.point((BX, -.02, .18), .10, '#ffb050', .01); s.grow('olive', [(BX + x, y) for x, y in ((-.06, .05), (.05, .06), (.06, -.05), (-.04, -.06), (0, .02))], .045, .2, .098); return dict(S=s, base=s.rest())
def _rg(day, night, low, a0, dec, side=1.15, lamp=True):
    def f(T, t, u, L): T['S'].sky(day * .72, night, low=low, side=side); T['ring'].rotation_euler = (0, a0 * math.exp(-t * dec) * math.cos(t * 5.2), 0); lamp or (show_(T['lp'], False), [setattr(p.data, 'energy', 0) for _, p in T['S'].fl])
    return f
V(60, 'aqsa_r', ((.34, -.62, .60), (.0, .09, .60)), ((-.34, -1.10, .62), (.02, .10, .58)), (50, 50), 2.2, f=_rg(.95, 0, .35, .30, .30, 1.15, False), step=2, secs=6)  # @0 an iron ring in an old stone wall; it still swings a little
def _hl(T, t, u, L): T['S'].sky(mix(.42, .16, u), mix(.1, .7, u), low=mix(.45, .8, u), lamps=ease(L * .12, L * .9, t)); T['dome'].hide_render = True
V(61, 'aqsa', ((-.42, -.86, .32), (-.02, -.05, .10)), ((-.66, -1.50, 1.00), (0, -.14, .06)), (46, 46), 2., ex=.35, f=_hl, step=5, secs=7)  # @2 the hill of Jerusalem before the domes: a wide stone floor, steps, arches, olive trees; small lamps go on
V(62, 'aqsa_j', ((-1.62, -.62, .34), (-1.42, .0, .05)), ((.93, -.70, .30), (1.40, .0, .10)), (40, 44), 2.4, ex=.65, f=lambda T, t, u, L: T['S'].sky(.04, .45, lamps=1.), step=3, secs=7)  # @5 a long dark desert between two small islands of lamps; the picture leaves Makkah and Jerusalem comes near
V(63, 'aqsa_r', ((-.36, -.72, .66), (-.05, .09, .60)), ((-.16, -.64, .60), (-.02, .09, .59)), (48, 50), 2., ex=.75, f=_rg(.08, .7, .5, .22, .22), step=3, secs=4)  # @7 the ring by night, in the light of a small lamp
V(64, 'aqsa_n', ((-1.02, -1.55, .86), (-.90, .20, .93)), ((1.00, -1.55, .86), (.90, .20, .93)), (46, 46), 2.4, ex=.7, f=lambda T, t, u, L: T['S'].sky(.06, .7, side=1.3), step=4, secs=7)  # @8 three arches with a lamp each, and a name in the stone above each: Moses, Jesus, Abraham
V(65, 'aqsa_n', ((.10, -1.55, .52), (0, .20, .62)), ((0, -1.95, .60), (0, .20, .60)), (34, 32), 2.4, ex=.8, f=lambda T, t, u, L: T['S'].sky(.06, .8, side=1.3), step=6, secs=4)  # @10 the great stone floor in front of the arches, wide, still and empty
V(66, 'aqsa', ((-.95, -1.46, .86), (0, -.14, .08)), ((-.40, -1.32, .74), (0, -.12, .08)), (46, 48), 2., f=lambda T, t, u, L: T['S'].sky(.85, low=mix(.55, .15, u)), step=8, secs=4)  # @11 morning over the whole hill: the walls, one grey dome and one of gold, the trees
V(67, 'aqsa', ((-.305, -.33, .150), (-.10, .02, .135)), ((-.265, -.27, .138), (-.02, .05, .150)), (46, 50), 1.8, f=lambda T, t, u, L: T['S'].sky(.85, low=.35), step=5, secs=3)  # @12 low between the olive trees, the gold dome behind them
V(68, 'aqsa_r', ((-.62, -1.04, .66), (.10, .10, .58)), ((-.20, -.60, .62), (.01, .09, .59)), (46, 50), 2., f=_rg(1., 0, .30, .05, .5, 1.0, False), step=6, secs=6)  # @13 morning: the ring hangs still in the wall
