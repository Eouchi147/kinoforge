# The wheels that cry (numbers 60 to 89): the great water wheels of Hama.
def wt(b, K, **k): return Bench(b, K).studio('#0a2626', '#3f8f80', 'b-water', top='stone', **k)
def noria(B, R=1.12, z=1.34, y=0., n=24, wood='plank'):
    """a water wheel in the plane of the picture: two rims, crooked spokes, boxes all around; e turns around y"""
    K = B.K; e = K.empty('nor', (0, y, z)); w = B.m(wood); d = B.m('dark'); a = np.linspace(0, TAU, 121)
    for s_ in (-1, 1):
        for r in (R, R * .90): B.cut('rim', [circ(r, 120), circ(r - .045, 120)], .03, w, .004, par=e, loc=(0, s_ * .10, 0), rot=(math.pi / 2, 0, 0))
        B.merge('sp', [tube([(.10 * math.cos(q), s_ * .10, .10 * math.sin(q)), (R * .97 * math.cos(q + .16), s_ * .10, R * .97 * math.sin(q + .16))], .019, 4) for q in np.linspace(0, TAU, n, endpoint=False)] + [tube([(R * .5 * math.cos(q), s_ * .115, R * .5 * math.sin(q)), (R * .52 * math.cos(q + TAU / n * 2), s_ * .115, R * .52 * math.sin(q + TAU / n * 2))], .013, 4) for q in np.linspace(0, TAU, n, endpoint=False)], w, smooth=False, par=e)
    B.merge('bx', [p for q in np.linspace(0, TAU, n, endpoint=False) for p in (brick((.13, .19, .02), ((R - .02) * math.cos(q), 0, (R - .02) * math.sin(q)), (0, -q + math.pi / 2, 0)), brick((.02, .19, .12), ((R + .03) * math.cos(q - .055), 0, (R + .03) * math.sin(q - .055)), (0, -q + .15, 0)), brick((.02, .19, .12), ((R + .03) * math.cos(q + .055), 0, (R + .03) * math.sin(q + .055)), (0, -q - .15, 0)), brick((.11, .018, .12), ((R + .03) * math.cos(q), -.095, (R + .03) * math.sin(q)), (0, -q + math.pi / 2, 0)))], w, par=e); B.turn('hub', [(0, -.17), (.10, -.17), (.125, -.15), (.125, .15), (.10, .17), (0, .17)], d, 24, par=e, rot=(math.pi / 2, 0, 0)); B.bar('ax', (0, -.30, 0), (0, .34, 0), .045, 'iron', par=e); return e
def rain(T, t, w=.55, R=1.12, z=1.34, k=1., n=150, floor=.20):
    """water that falls from the rim: more on the side that rises"""
    q = T['qr']; a = q[0] * 2.0 - .35 + 0 * t; p = (t * (.8 + .4 * q[2]) + q[1] * 3) % 1.25; x0, z0 = (R + .02) * np.cos(a) * -1, z + (R + .02) * np.sin(a); f = z0 - 2.2 * p * p; T['dr'](np.stack([x0 + .05 * (q[2] - .5) - .06 * p, (q[3] - .5) * .2, f], 1), np.where(f > floor, k * (.6 + .8 * q[2]), 0))
@stage
def wt_wheel(b, K):  # the wheel, its tower, the river below, the houses of the town, a channel that carries the water away
    B = wt(b, K); N = noria(B); st = tile(K, 'ma', 'white_plaster_02', 1.0, '#cda877', .9, 1.); q = np.random.default_rng(5); B.sheet_('bed', 30, 20, tile(K, 'mud', 'mud_cracked_dry_03', .8, '#c9a27a', .95, 1.), lambda U, V: ((U - .5) * 3.1, (V - .5) * .74, .05 + .11 * (np.abs(V - .5) * 2) ** 3)); rv = B.sheet_('rv', 90, 24, 'water', lambda U, V, t=0., h=.17: ((U - .5) * 3.1, (V - .5) * .72, h + wave(U * 3, V, t, .015)))
    [B.box('bk', (3.0, .30, .26), st, .05, loc=(0, s_ * .52, .10)) for s_ in (1,)]; B.box('bf', (3.0, .10, .15), st, .04, loc=(0, -.42, .06)); T0 = K.empty('arch', (0, .36, 0)); arch = lambda x, w, h: [(x - w / 2, .20)] + [(x - w / 2 * math.cos(a), h + w / 2 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(x + w / 2, .20)]
    B.cut('aq', [[(-.30, 0), (1.62, 0), (1.62, 2.22), (.62, 2.22), (.62, 2.22), (-.30, 1.62)], arch(.98, .34, 1.62), arch(1.38, .34, 1.62), arch(.98, .34, .92), arch(1.38, .34, .92), arch(.30, .44, .72)], .26, st, .012, par=T0, rot=(math.pi / 2, 0, 0)); [B.box('ch', (1.10, .05, .12), st, .01, par=T0, loc=(1.10, y, 2.27)) for y in (-.12, .12)]; B.box('chw', (1.10, .18, .03), 'water', 0, par=T0, loc=(1.10, 0, 2.26)); H0 = K.empty('town')
    for x, y, w, h, f, c in ((-1.25, .95, .46, 1.0, 2, '#e8cf9f'), (-.72, 1.15, .50, 1.42, 3, '#d9b98c'), (-1.10, 1.35, .40, 1.75, 4, '#ecd8ae'), (.60, 1.25, .5, .9, 2, '#e2c594')): B.house((x, y, 0), w, w * .8, h, c, f, par=H0)
    lf = B.m('#4f7d35', None, .6); [B.bush('bu', (x, y, z), r, lf, 420, .07, i, par=H0) for i, (x, y, z, r) in enumerate(((-1.50, .55, .42, .17), (-.30, .85, .40, .16), (1.45, .75, .36, .16)))]; T_ = dict(S=B, N=N, rv=rv[1], ro=rv[0], qr=q.random((4, 150)), dr=B.drops(150, .013, 'water', 1, 1.8), town=H0); T_['base'] = B.rest(); return T_
def spin(T, t, u, L, w=.55): T['N'].rotation_euler = (0, t * w, 0); T['rv'](t); rain(T, t)
V(60, 'wt_wheel', orb(-26, 4, 6.4, (.02, 0, 1.26)), orb(-12, 6, 5.6, (.05, 0, 1.28)), (60, 62), 4., step=2, secs=3., f=spin)  # 60 a wheel as tall as a house, and water falls from it like tears
V(61, 'wt_wheel', orb(18, 14, 7.0, (0, .2, 1.15)), orb(8, 16, 6.4, (0, .2, 1.15)), (56, 58), 4., step=2, secs=3.5, f=spin)  # 61 the wheel, the river, the houses
V(66, 'wt_wheel', orb(-8, 6, 3.4, (-.86, 0, .98)), orb(-20, 8, 3.2, (-.80, 0, 1.42)), (60, 60), 3., step=2, secs=4., f=spin)  # 66 the boxes come up full, one after another
V(65, 'wt_wheel', orb(28, 10, 2.8, (.55, -.05, .75)), orb(14, 8, 2.5, (.62, -.05, .95)), (58, 60), 2.8, step=2, secs=3.5, f=spin)  # 65 close: wooden boxes on the rim
V(64, 'wt_wheel', orb(-20, 10, 3.4, (-.05, -.10, .52)), orb(-8, 7, 3.0, (0, -.10, .50)), (58, 60), 3., step=2, secs=4., f=spin)  # 64 the river pushes the foot of the wheel
V(67, 'wt_wheel', orb(-34, -3, 5.4, (.0, 0, 1.40)), orb(-20, -2, 5.2, (.05, 0, 1.46)), (52, 50), 4., step=2, secs=3.5, up=.06, f=spin)  # 67 from below, like a giant
V(69, 'wt_wheel', orb(-30, 6, 2.1, (0, -.10, 1.34)), orb(-16, 4, 1.8, (0, -.10, 1.34)), (56, 58), 2.6, step=2, secs=4., f=spin)  # 69 close: wood turns against wood
V(74, 'wt_wheel', orb(-50, 4, 2.2, (-.80, 0, 1.30)), orb(-38, 2, 2.0, (-.86, 0, 1.12)), (56, 58), 2.4, step=2, secs=3.5, f=spin)  # 74 the drops fall
def still(T, t, u, L): show_(T['ro'], False); T['N'].rotation_euler = (0, .4, 0)
V(76, 'wt_wheel', orb(-30, 40, 2.7, (-.55, -.05, .12)), orb(-14, 34, 2.5, (-.25, -.05, .14)), (56, 58), 3., step=6, secs=4., f=still)  # 76 the river bed is cracked and dry
V(77, 'wt_wheel', orb(-10, 5, 5.6, (.03, 0, 1.24)), orb(-3, 6, 5.3, (.03, 0, 1.26)), (60, 60), 4., step=8, secs=3., f=still)  # 77 the wheel stands still
def again(T, t, u, L): h = mix(.055, .17, ease(.2, 2.6, t)); T['rv'](t, h); a = .4 + .55 * max(0, t - 2.0) * ease(2.0, 3.4, t); T['N'].rotation_euler = (0, a, 0); rain(T, t, k=ease(2.6, 3.8, t))
V(78, 'wt_wheel', orb(-30, 12, 4.8, (.0, 0, .86)), orb(-18, 9, 5.2, (.03, 0, 1.20)), (58, 60), 4., step=2, secs=5., f=again)  # 78 the water comes back, and the wheel begins to turn
V(79, 'wt_wheel', orb(-6, 7, 5.8, (.03, 0, 1.24)), orb(8, 8, 6.4, (.03, .1, 1.22)), (60, 60), 4., step=2, secs=4., f=at(spin, 5.))  # 79 the wheel turns and cries
@stage
def wt_bank(b, K):  # the river down in its valley, the dry gardens up on the bank
    B = wt(b, K); X = np.linspace(-1.55, 1.55, 60); top = lambda x: .10 + .98 / (1 + np.exp(-(x + .15) * 8)) + .02 * np.sin(x * 11); B.cut('hill', [[(x, float(top(x))) for x in X] + [(1.55, .01), (-1.55, .01)]], 1.2, tile(K, 'rk', 'rock_face_03', 1.4, '#d8b184', .95, 1.), .03, loc=(0, .10, 0), rot=(math.pi / 2, 0, 0)); B.box('rb', (1.12, 1.16, .16), B.m('water', '#237f95'), .01, loc=(-.95, .10, .13)); rv = B.sheet_('rv', 50, 24, 'water', lambda U, V, t=0.: (-1.51 + U * 1.12, -.48 + V * 1.16, .215 + wave(U, V, t, .013)))
    so = tile(K, 'so', 'farm_soil', .8, '#c99a6a', .95, 1.); [B.box('bd', (1.0, .13, .05), so, .02, loc=(.98, -.34 + .22 * i, 1.10)) for i in range(5)]; gy, gr = B.m('#a89a5a', None, .7), B.m('#5d8a3c', None, .6); q = np.random.default_rng(8); T_ = []
    for i in range(5):
        for j in range(6): B.bush('pl', (.56 + .17 * j, -.34 + .22 * i, 1.17), (.055, .055, .05), gy, 26, .07, 10 * i + j)
    for x, y in ((1.28, .62), (.72, .66)): B.merge('tk', [tube(bez((x, y, 1.05), (x + .04, y, 1.3), (x - .03, y, 1.58)), np.linspace(.035, .018, 12), 8)], B.m('#6a4c30', None, .8)); B.bush('cr', (x - .02, y, 1.70), (.20, .20, .17), gr, 420, .07, int(x * 9))
    pu = B.pot('ju', .10, .17, 'clay', loc=(.34, -.30, 1.06)); return dict(S=B, base=B.rest(), rv=rv[1])
V(62, 'wt_bank', orb(-30, 14, 5.0, (-.50, 0, .55)), orb(-12, 20, 5.0, (.18, 0, .92)), (60, 58), 4., step=3, secs=4., f=lambda T, t, u, L: T['rv'](t))  # 62 the river is low, the gardens are high
V(63, 'wt_bank', orb(-40, 26, 3.2, (-.62, -.05, .42)), orb(-32, 22, 3.0, (-.40, -.05, .55)), (58, 58), 3., step=3, secs=3., f=lambda T, t, u, L: T['rv'](t))  # 63 the water lies at the foot of the bank
@stage
def wt_mosque(b, K):  # a house of seven floors beside the wheel, and the channel that reaches the basin of the mosque
    B = wt(b, K); N = noria(B); st = tile(K, 'ma', 'white_plaster_02', 1.0, '#cda877', .9, 1.); q = np.random.default_rng(5); rv = B.sheet_('rv', 90, 24, 'water', lambda U, V, t=0.: ((U - .5) * 3.1, (V - .5) * .72, .17 + wave(U * 3, V, t, .015))); B.box('bk', (3.0, .30, .26), st, .05, loc=(0, .52, .10)); B.box('bf', (3.0, .10, .15), st, .04, loc=(0, -.42, .06)); N.location.x = -.42; N.scale = (.92,) * 3; N.location.z = 1.24
    h = B.house((1.12, .30, 0), .56, .5, 2.22, '#ead3a6', 7, win=.085); e = K.empty('mo', (.2, 1.25, 0)); B.box('mw', (1.5, .7, 1.0), B.m('plaster', '#e9d7b4'), .015, par=e, loc=(0, 0, .5)); B.turn('md', [(.42, 0), (.43, .04), (.40, .22), (.28, .40), (.10, .50), (.02, .54), (.012, .66), (0, .67)], B.m('enamel', '#3f8f7c'), 64, par=e, loc=(-.1, 0, 1.0)); B.turn('mi', [(.10, 0), (.10, 1.9), (.15, 1.95), (.15, 2.02), (.08, 2.04), (.08, 2.3), (.09, 2.32), (.05, 2.44), (0, 2.52)], B.m('plaster', '#e9d7b4'), 40, par=e, loc=(-1.0, 0, 0))
    T_ = dict(S=B, N=N, rv=rv[1], qr=q.random((4, 150)), dr=B.drops(150, .013, 'water', 1, 1.8)); T_['base'] = B.rest(); return T_
def spin2(T, t, u, L): T['N'].rotation_euler = (0, t * .55, 0); T['rv'](t); q = T['qr']; rain(T, t, R=1.03, z=1.24); 
V(68, 'wt_mosque', orb(-16, 8, 6.4, (.12, .1, 1.18)), orb(-4, 10, 6.0, (.12, .1, 1.18)), (58, 58), 4., step=2, secs=4., f=spin2)  # 68 as tall as a house of seven floors, a mosque behind
@stage
def wt_page(b, K):  # the poet's page beside the wheel: a reed pen, ink, a lamp
    B = wt(b, K); B.pic('pg', .96, 1.26, B.img('p-poem'), loc=(-.12, -.42, .004), rot=(0, 0, .10), curl=.06); B.lamp((.80, -.10, 0), 3.0, 22, 2.8); B.pot('ink', .11, .15, B.m('enamel', '#1b3f52'), .5, .55, loc=(.72, -.72, 0)); pn = K.empty('pn', (.10, -.36, .03)); B.bar('pe', (0, 0, 0), (.20, .10, .62), .014, 'oak', par=pn); N = noria(B, .62, .74, .95); [B.bar('po', (q * .40, y, 0), (q * .03, y, .80), .032, 'plank') for q in (-1, 1) for y in (.72, 1.18)]; dr = B.drops(60, .011, 'water', 1, 1.8); T_ = dict(S=B, N=N, pn=pn, dr=dr, qr=np.random.default_rng(2).random((4, 60))); T_['base'] = B.rest(); return T_
def poet(T, t, u, L): T['N'].rotation_euler = (0, t * .5, 0); k = (t * .32) % 1; T['pn'].location = (.24 - .60 * k + .006 * math.sin(t * 13), -.20 - .10 * int(t * .32) + .012 * math.sin(t * 17), .03 + .02 * (k > .96)); q = T['qr']; a = q[0] * 2 - .35; p = (t * (.8 + .4 * q[2]) + q[1] * 3) % .9; f = .74 + .63 * np.sin(a) - 2.2 * p * p; T['dr'](np.stack([-.63 * np.cos(a), .95 + (q[3] - .5) * .15, f], 1), np.where(f > .02, .6 + .8 * q[2], 0))
V(70, 'wt_page', orb(-20, 30, 4.4, (0, -.10, .34)), orb(-8, 26, 4.0, (0, -.10, .36)), (60, 62), 3.6, step=3, secs=3.5, f=poet)  # 70 a page, a reed pen, and the wheel behind
V(71, 'wt_wheel', orb(-34, 9, 2.6, (-.55, -.20, .30)), orb(-22, 11, 2.4, (-.35, -.20, .30)), (56, 58), 2.8, step=2, secs=3., f=at(spin, 3.))  # 71 the river itself, running
V(72, 'wt_page', orb(24, 40, 2.6, (-.12, -.38, .06)), orb(12, 36, 2.3, (-.12, -.38, .06)), (58, 60), 2.8, step=3, secs=3.5, f=at(poet, 3.5))  # 72 the pen writes
V(73, 'wt_page', orb(-26, 12, 3.4, (0, .30, .60)), orb(-14, 11, 3.0, (0, .5, .70)), (58, 60), 3., step=2, secs=4., f=at(poet, 6.))  # 73 over the page, the wheel
