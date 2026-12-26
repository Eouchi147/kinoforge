# The empty space that runs the world (numbers 120 to 149): the small circle that means nothing.
def zr(b, K, **k): return Bench(b, K).studio('#260c06', '#7e3519', 'b-zero', top='slate', cool='#ffd9a8', **k)
@stage
def zr_500(b, K):  # five hundred in heavy brass; the two zeros roll away
    B = zr(b, K); f = B.text('5', 1.35, 'brass', .22, loc=(-1.02, 0, .02), bevel=.016); z = [K.empty('z', (x, 0, .43)) for x in (-.02, .92)]; [B.nought(.43, par=q, th=.22) for q in z]; return dict(S=B, base=B.rest(), f=f, z=z)
def roll(T, t, t0=1.6, v=2.4):
    for i, (q, x) in enumerate(zip(T['z'], (-.02, .92))): d = v * max(0, t - t0 - .28 * (1 - i)) ** 1.6 * .55; q.location.x = x + d; q.rotation_euler = (0, d / .43, 0); q.location.z = .43 - max(0, q.location.x - 1.72) ** 2 * 3.0; show_(q, q.location.z > -5)
V(120, 'zr_500', orb(-18, 10, 6.0, (0, 0, .52)), orb(-8, 12, 5.4, (.05, 0, .52)), (62, 64), 4., step=2, secs=3.6, f=lambda T, t, u, L: roll(T, t))  # 120 five hundred, in brass; the zeros roll off the table
V(121, 'zr_500', orb(18, 12, 4.4, (.55, 0, .50)), orb(26, 14, 4.8, (.75, 0, .48)), (58, 60), 3.6, step=2, secs=2.4, f=lambda T, t, u, L: roll(T, t, .3, 1.5))  # 121 they roll like wheels
def five(T, t, u, L): [show_(q, False) for q in T['z']]; T['f'].scale = (mix(1, .42, ease(.1, 1.4, t)),) * 3; T['f'].location.x = mix(-1.02, 0, ease(.1, 1.4, t))
V(122, 'zr_500', orb(-8, 14, 5.2, (0, 0, .42)), orb(2, 16, 5.0, (0, 0, .36)), (62, 62), 4., step=2, secs=3., f=five)  # 122 the five stands alone, and very small
@stage
def zr_sand(b, K):  # a tray of fine sand; nine signs are drawn in it, and the circle rolls to it
    B = zr(b, K, warm=.7); wd = B.m('wood'); [B.box('tr', s, wd, .02, loc=l) for s, l in (((2.0, .09, .16), (0, .72, .08)), ((2.0, .09, .16), (0, -.72, .08)), ((.09, 1.53, .16), (-.98, 0, .08)), ((.09, 1.53, .16), (.98, 0, .08)))]; sa = tile(K, 'sn', 'sand_01', .5, '#ecc58e', .95, .8); q = np.random.default_rng(3); n = 260; x, y = np.meshgrid(np.linspace(-.94, .94, n), np.linspace(-.68, .68, int(n * .73))); Z = .10 + .010 * noise(x * 3, y * 3, 2, 4) + .004 * np.sin(y * 60 + 2 * np.sin(x * 4))
    import cv2 as _c; im = np.zeros(x.shape, np.uint8)
    for i in range(9):
        w = LET[f'young|{i + 1}']; cx, cy = -.74 + .185 * i, -.10
        L = [np.round(np.array([(((cx + (a - w['w'] / 2) * .27) + .94) / 1.88 * (n - 1) * 16, ((cy + b_ * .27) + .68) / 1.36 * (im.shape[0] - 1) * 16) for a, b_ in l])).astype(np.int32) for l in w['loops']]; _c.fillPoly(im, L, 255, _c.LINE_AA, 4)
    m = _c.GaussianBlur(im.astype(np.float32) / 255, (0, 0), .9); e = _c.GaussianBlur(m, (0, 0), 2.6); Z = Z - .030 * m + .030 * np.clip(e - m, 0, 1); K.grid('sand', x, y, Z, sa); z = K.empty('z', (1.6, -.45, .25)); B.nought(.22, par=z, th=.09); B.lamp((-1.22, .72, 0), 2.8, 24, -.7); return dict(S=B, base=B.rest(), z=z)
def tosand(T, t, u, L): k = ease(.1, 2.4, t); x = mix(1.62, .30, k); z = T['z']; z.location = (x, -1.02, .222); z.rotation_euler = (0, (x - .3) / .22, 0)
V(123, 'zr_sand', orb(-22, 34, 5.0, (.02, -.12, .10)), orb(-10, 32, 4.5, (.02, -.12, .10)), (62, 64), 3.8, step=2, secs=4., f=tosand)  # 123 a tray of sand with nine signs; the circle rolls up to it
def lay(T, t, u, L): k = ease(.2, 1.3, t); z = T['z']; z.location = (.30 + .34 * k, mix(-1.02, -.52, k), .222 + .20 * math.sin(math.pi * k) * .5 + mix(0, -.07, k)); z.rotation_euler = (mix(0, -1.45, k), 0, 0)
V(124, 'zr_sand', orb(6, 40, 2.8, (.42, -.40, .14)), orb(14, 36, 2.5, (.50, -.42, .14)), (60, 62), 2.8, step=2, secs=3., f=lay)  # 124 the circle lies down in the sand
@stage
def zr_book(b, K):  # his book; nine signs of brass stand on its pages; one seat is empty, and the circle takes it
    B = zr(b, K, warm=.7); B.open_(.92, 1.16, .13, 'p-ruled', 'p-nine', '#4a2414'); B.lamp((-1.22, .62, 0), 2.8, 24, -.6); B.pot('ink', .11, .15, B.m('enamel', '#1b3f52'), .5, .55, loc=(1.24, .56, 0)); n = []
    for i in range(9): e = K.empty('n', (-.80 + .20 * i, -.02, .20)); B.text(str(i + 1), .235, 'gold', .05, par=e, bevel=.005); n.append(e)
    s = [K.empty('s', (x, 0, .20)) for x in (-.36, .0, .36)]; B.text('4', .62, 'gold', .11, par=s[0], bevel=.009); B.text('7', .62, 'gold', .11, par=s[2], bevel=.009); B.nought(.21, 'copper', .11, par=s[1], loc=(0, 0, .21)); return dict(S=B, base=B.rest(), n=n, s=s)
def nine(T, t, u, L):
    [show_(e, False) for e in T['s']]
    for i, e in enumerate(T['n']): k = ease(.25 + .17 * i, .85 + .17 * i, t); x = -.80 + .20 * i; e.location = (x, -.02 - .25 * (1 - k), .19 + float(MK_z(abs(x) / .92)) - .02 + .22 * k * (1 - k) * 2 + .14 * k - .14); e.scale = (max(.01, k),) * 3; e.rotation_euler = (0, 0, 1.6 * (1 - k))
MK_z = lambda u, H=.13: H * (.55 + .75 * math.sin(min(1, max(0, u)) * math.pi) ** .8 * (1 - .55 * u) - .25 * u) - .10
V(125, 'zr_book', orb(-22, 32, 4.8, (0, 0, .20)), orb(-10, 28, 4.3, (0, 0, .24)), (62, 64), 3.6, step=2, secs=5., f=lambda T, t, u, L: nine(T, t - 1.6, u, L))  # 125 a book by lamplight; the signs of the Indians climb onto its pages
V(126, 'zr_book', orb(-14, 20, 3.4, (-.02, 0, .32)), orb(6, 18, 3.2, (.02, 0, .32)), (58, 58), 3.2, step=2, secs=4., f=lambda T, t, u, L: nine(T, t + 4, u, L))  # 126 nine signs, and any number can be written
def seat(T, t, put=0.):
    [show_(e, False) for e in T['n']]; a, z, c = T['s']; a.location = (-.52, 0, .26); c.location = (.52, 0, .26); k = put; z.location = (mix(1.5, 0, k), -.32 * math.sin(math.pi * k), .26 + .42 * math.sin(math.pi * min(1, k * 1.0)) * (k < 1)); z.rotation_euler = (0, -5.0 * (1 - k), 0); show_(z, k > .01)
V(127, 'zr_book', orb(-10, 14, 3.7, (0, 0, .52)), orb(0, 14, 3.4, (0, 0, .52)), (60, 62), 3.4, step=4, secs=3.5, f=lambda T, t, u, L: seat(T, t))  # 127 two signs, and an empty place between them
V(128, 'zr_book', orb(2, 14, 3.4, (0, 0, .54)), orb(10, 15, 3.2, (0, 0, .54)), (60, 62), 3.4, step=2, secs=3., f=lambda T, t, u, L: seat(T, t, ease(.2, 1.5, t)))  # 128 the circle jumps in, and keeps the seat
@stage
def zr_sea(b, K):  # a chart: from the coast of Algeria to Italy; the circle goes along the road of the ship, then becomes two
    B = zr(b, K, warm=.7); w, h = 2.7, 2.7 * 1018 / 1300; B.pic('ma', 2.62, 2.12, B.img('m-med', on=None), curl=.02); z = K.empty('z'); B.nought(.17, par=z, th=.07); sh = K.empty('sh'); hu = B.sheet_('hu', 24, 12, 'wood', lambda U, V: ((U - .5) * .46, .085 * np.sin(U.clip(.01, .99) * math.pi) ** .6 * np.sin((V - .5) * math.pi), .05 - .07 * np.cos((V - .5) * math.pi) + .05 * np.abs(2 * U - 1) ** 3), .008, par=sh); B.bar('mt', (.02, 0, .0), (.02, 0, .44), .010, 'dark', par=sh); B.sheet_('sl', 12, 12, B.m('#efe2c2', None, .8), lambda U, V: (.03 + (V * .0 + (1 - V) * .22 - .02) * (U), .05 * np.sin(math.pi * U) * np.sin(math.pi * V), .10 + V * .31), .004, par=sh, rot=(0, 0, 0)); a, l = K.empty('a'), K.empty('l'); B.nought(.24, 'gold', .09, par=a, loc=(0, 0, .24)); B.box('lb', (.42, .15, .34), 'iron', .03, par=l, loc=(0, 0, .17)); B.merge('ls', [tube(bez((-.13, 0, .32), (-.13, 0, .66), (.13, 0, .66), (.13, 0, .32)), .030, 14)], B.m('steel'), par=l); B.nought(.075, 'gold', .02, par=l, loc=(0, -.078, .17)); show_(a, False); show_(l, False); return dict(S=B, base=B.rest(), z=z, sh=sh, a=a, l=l)
PATH = [((lo + 9) / 31 * 2.62 - 1.31, (la - 29) / 18 * 2.12 - 1.06) for lo, la in ((5.08, 36.95), (6.2, 38.6), (7.4, 40.4), (8.6, 42.2), (9.9, 43.4))]
def cross_(T, t, u, L): k = ease(.4, 3.6, t) * 4; i = np.arange(5); x, y = np.interp(k, i, [p[0] for p in PATH]), np.interp(k, i, [p[1] for p in PATH]); T['sh'].location = (x, y, .055); T['sh'].rotation_euler = (.05 * math.sin(t * 2.2), .04 * math.sin(t * 1.7), .98); T['z'].location = (x - .02, y - .03, .22); T['z'].scale = (.5,) * 3; T['z'].rotation_euler = (0, 0, .98)
V(129, 'zr_sea', orb(-20, 44, 4.6, (-.08, .10, .05)), orb(-6, 40, 3.8, (.10, .25, .08)), (62, 64), 3.6, step=2, secs=4.5, f=cross_)  # 129 from the coast of Algeria to Italy, the circle on board
def two(T, t, u, L):
    show_(T['sh'], False); k = ease(.7, 1.9, t); show_(T['z'], k < .5); T['z'].location = (.05, -.12, .30); T['z'].scale = (1.4 - .3 * k,) * 3; T['z'].rotation_euler = (0, 0, 7 * k)
    for o, x in ((T['a'], -.52), (T['l'], .55)): show_(o, k >= .5); o.location = (mix(.05, x, 2 * k - 1), -.12, .02); o.rotation_euler = (0, 0, 7 * (k - 1)); o.scale = (max(.05, mix(.5, 1.25, 2 * k - 1)),) * 3
V(130, 'zr_sea', orb(-12, 18, 4.0, (0, -.10, .34)), orb(2, 16, 3.7, (0, -.10, .34)), (60, 62), 3.4, step=2, secs=4., f=two)  # 130 one word becomes two: a zero, and a lock with a secret
@stage
def zr_ledger(b, K):  # the account book of a money changer in Florence: coins, a scale, a heavy stamp
    B = zr(b, K, warm=.7); B.open_(.92, 1.16, .13, 'p-ledger', 'p-ruled', '#2f3b2a'); q = np.random.default_rng(9)
    for x, y, n in ((1.22, .30, 9), (1.36, -.02, 5), (1.14, .60, 13)): [B.coin((x + q.normal() * .008, y + q.normal() * .008, .028 * i), .10, rot=(0, 0, q.uniform(0, 6))) for i in range(n)]
    s = K.empty('s', (.42, .02, 0)); B.turn('sh', [(0, .0), (.27, 0), (.28, .02), (.28, .09), (.24, .13), (.09, .17), (.07, .24), (.09, .30), (.12, .40), (.10, .50), (.04, .56), (0, .57)], 'dark', 60, par=s); B.turn('sb', [(.281, .01), (.292, .02), (.292, .07), (.281, .08)], 'brass', 60, par=s); z = K.empty('z', (.42, .02, .16)); B.nought(.20, 'brass', .045, par=z, rot=(0, 0, 0)); ta = K.empty('ta', (.42, .02, .16)); tl, tp = B.cord([(-.10, .16 + .02 * i, 0) for i in range(12)], .030, 'brass', 14, par=ta); tl2, tp2 = B.cord([(.10, -.16 - .02 * i, 0) for i in range(12)], .030, 'brass', 14, par=ta); show_(ta, False); return dict(S=B, base=B.rest(), s=s, z=z, ta=ta, tp=tp, tp2=tp2, tl=tl, tl2=tl2)
def stamp(T, t, u, L): k = ease(.6, 1.0, t) ** 2; T['s'].location.z = mix(1.25, .20, k) + .55 * ease(2.2, 3.2, t) * 0
V(131, 'zr_ledger', orb(-24, 30, 4.8, (.10, 0, .24)), orb(-14, 26, 4.4, (.14, 0, .26)), (60, 62), 3.6, step=2, secs=4., f=stamp)  # 131 a heavy stamp comes down on the account book
def tails(T, t, u, L):
    show_(T['s'], False); show_(T['ta'], True); g, h = ease(.10, .32, u) * (1 - ease(.56, .62, u)), ease(.66, .86, u); show_(T['tl'], g > .02); show_(T['tl2'], h > .02); arc = lambda k, s_: [(s_ * (-.170 + .30 * (i / 11 * k) ** 1.5), s_ * (.03 + .37 * math.sin(i / 11 * k * 1.75)), 0) for i in range(12)]; T['tp'](arc(max(.02, g), 1)); T['tp2'](arc(max(.02, h), -1)); T['z'].scale = (.92, .92, 1); T['z'].location.y = T['ta'].location.y = .02
V(132, 'zr_ledger', orb(18, 44, 3.2, (.40, 0, .16)), orb(10, 48, 2.8, (.42, .02, .16)), (60, 62), 3., step=4, secs=3.5, f=lambda T, t, u, L: show_(T['s'], False))  # 132 the small circle on the page
V(133, 'zr_ledger', orb(4, 60, 2.8, (.42, .02, .16)), orb(-4, 66, 2.6, (.42, .02, .16)), (60, 62), 3., step=2, secs=2.6, f=lambda T, t, u, L: tails(T, t, u, L))  # 133 a small tail, and it is a six; or a nine
@stage
def zr_phone(b, K):  # a phone that shows only two signs; the circle stands beside it
    B = zr(b, K, warm=.7); p = K.empty('p', (-.42, .40, .06)); p.rotation_euler = (math.radians(72), 0, .22); B.phone('s-bits', par=p, loc=(0, .76, 0), k=1.05); B.box('st', (.70, .34, .07), 'dark', .012, loc=(-.40, .34, .035), rot=(0, 0, .22)); z = K.empty('z', (.72, -.25, .44)); B.nought(.44, par=z, th=.16); return dict(S=B, base=B.rest(), z=z)
V(135, 'zr_phone', orb(-16, 12, 5.0, (.04, 0, .72)), orb(-4, 14, 4.5, (.04, 0, .74)), (60, 62), 3.6, step=2, secs=4., f=lambda T, t, u, L: setattr(T['z'], 'rotation_euler', (0, 0, .4 * t - .5)))  # 135 a phone, full of ones and zeros
def alone0(T, t, u, L): x = mix(.72, .40, ease(0, 1.6, t)); T['z'].location.x = x; T['z'].rotation_euler = (0, (x - .4) / .44, .25 * math.sin(t * .8))
V(136, 'zr_phone', orb(20, 9, 3.6, (.50, -.20, .48)), orb(8, 10, 3.3, (.42, -.20, .48)), (58, 60), 3., step=2, secs=3.5, f=alone0)  # 136 the circle: one of them is nothing
