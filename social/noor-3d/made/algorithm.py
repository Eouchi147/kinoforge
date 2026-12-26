# The man inside your phone (numbers 150 to 179): a balance, a closed box, steps, and a name.
def al(b, K, **k): return Bench(b, K).studio('#191d0b', '#6d7631', 'b-algorithm', top='walnut', cool='#e4f0b0', **k)
def phone_up(B, img, loc=(0, .2, 0), rot=0., k=1.05, base='dark'): K = B.K; e = K.empty('pu', loc); e.rotation_euler = (0, 0, rot); p = K.empty('pp', (0, 0, .07), e); p.rotation_euler = (math.radians(74), 0, 0); B.phone(img, par=p, loc=(0, .80 * k / 1.05, 0), k=k); B.box('st', (.70, .34, .07), base, .012, par=e, loc=(0, -.04, .035)); return e
def balance(B, par=None, arm=.78, h=1.36):
    """a pair of scales; tilt(a) leans the beam (a > 0: the right side goes down) and keeps both pans level; pans: two empties to put things on"""
    K = B.K; e = K.empty('bal', (0, 0, 0), par); br = B.m('brass'); B.turn('ft', [(0, 0), (.34, 0), (.35, .03), (.28, .07), (.10, .10), (.06, .16), (.045, .22), (.045, h - .16), (.07, h - .12), (.05, h - .06), (.05, h), (0, h + .02)], br, 80, par=e); bm = K.empty('bm', (0, 0, h), e); B.cut('be', [[(-arm, .0), (-arm * .5, .055), (0, .085), (arm * .5, .055), (arm, .0), (arm * .5, -.030), (0, -.05), (-arm * .5, -.030)], circ(.022, 20)], .045, br, .008, par=bm, rot=(math.pi / 2, 0, 0)); B.bar('nd', (0, 0, .06), (0, 0, .30), .010, br, par=bm); B.turn('kn', [(0, -.05), (.05, -.045), (.05, .045), (0, .05)], 'steel', 32, par=bm, rot=(math.pi / 2, 0, 0)); pans = []
    for s_ in (-1, 1): p = K.empty('pan', (s_ * arm, 0, h), e); B.dish('pd', .36, .07, br, .012, .5, par=p, loc=(0, 0, -.86)); B.merge('pc', [tube([(0, 0, 0), (.345 * math.cos(q), .345 * math.sin(q), -.79)], .006, 5) for q in (math.pi / 2, math.pi / 2 + TAU / 3, math.pi / 2 + 2 * TAU / 3)], br, par=p); pans.append(p)
    def tilt(a): bm.rotation_euler = (0, a, 0); pans[0].location = (-arm * math.cos(a), 0, h + arm * math.sin(a)); pans[1].location = (arm * math.cos(a), 0, h - arm * math.sin(a))
    return pans, tilt, e
@stage
def al_phone(b, K):  # a phone full of videos; then his table: a lamp, a reed pen, a page
    B = al(b, K); p = phone_up(B, 's-feed', (0, .10, 0), .14, 1.2); d = K.empty('d'); B.pic('pg', .80, 1.05, B.img('p-jabr'), par=d, loc=(-.25, -.20, .004), rot=(0, 0, .14), curl=.05); B.lamp((.72, .25, 0), 3.2, 26, 2.7, par=d); B.pot('ik', .11, .15, B.m('enamel', '#1b3f52'), .5, .55, par=d, loc=(.55, -.45, 0)); B.bar('pn', (.62, -.40, .10), (.86, -.18, .62), .014, 'oak', par=d); [B.book(.60, .84, .13, c, par=d, loc=(-.95, .55, .13 * i), rot=(0, 0, r)) for i, (c, r) in enumerate((('#5a2a1c', .3), ('#2f4a3a', .18), ('#6b4a1c', .38)))]; show_(d, False); return dict(S=B, base=B.rest(), p=p, d=d)
V(150, 'al_phone', orb(-22, 10, 4.8, (0, .1, .82)), orb(-6, 12, 4.2, (0, .1, .84)), (58, 60), 3.6, step=3, secs=3., f=lambda T, t, u, L: setattr(T['p'], 'rotation_euler', (0, 0, .30 - .22 * t / 3)))  # 150 a phone full of videos
V(151, 'al_phone', orb(12, 12, 2.6, (0, .05, .95)), orb(4, 10, 2.3, (0, .05, .98)), (56, 58), 2.8, step=3, secs=3., f=lambda T, t, u, L: None)  # 151 close to its screen
def table_(T, t, u, L): show_(T['p'], False); show_(T['d'], True)
V(152, 'al_phone', orb(-20, 26, 4.2, (-.05, .05, .22)), orb(-8, 24, 3.8, (-.05, .05, .24)), (60, 62), 3.4, step=6, secs=2.5, f=table_)  # 152 the table of one man: a lamp, a pen, a page
V(154, 'al_phone', orb(18, 34, 3.2, (.05, -.12, .10)), orb(8, 30, 2.9, (.05, -.12, .12)), (58, 60), 3., step=6, secs=3., f=table_)  # 154 closer
@stage
def al_books(b, K):  # one of the great libraries: shelves in a half circle
    B = al(b, K, R=2.1); q = np.random.default_rng(12); wd = B.m('wood'); cs = ['#5a2a1c', '#2f4a3a', '#6b4a1c', '#23405a', '#7a3a2a', '#4a3a5a', '#8a6a2a', '#3a2a20']; L_ = {c: [] for c in cs}; G_ = []
    for a in np.linspace(-1.15, 1.15, 5):
        e = K.empty('c', (1.62 * math.sin(a), 1.62 * math.cos(a) - .25, 0)); e.rotation_euler = (0, 0, -a); w = .84; [B.box('sd', (.045, .30, 2.30), wd, .008, par=e, loc=(s_ * w / 2, 0, 1.15)) for s_ in (-1, 1)]; [B.box('sh', (w, .30, .035), wd, .006, par=e, loc=(0, 0, .03 + .45 * i)) for i in range(6)]; B.box('bk', (w, .02, 2.30), 'dark', 0, par=e, loc=(0, .15, 1.15)); R = lambda p: np.array([p[0] * math.cos(-a) - p[1] * math.sin(-a) + 1.62 * math.sin(a), p[0] * math.sin(-a) + p[1] * math.cos(-a) + 1.62 * math.cos(a) - .25, p[2]])
        for i in range(5):
            z = .05 + .45 * i; x = -w / 2 + .05
            while x < w / 2 - .10:  # books of that time lie flat, one on the other
                bw = q.uniform(.20, .28); hh = z
                for _ in range(int(q.integers(2, 6))): th = q.uniform(.045, .085); c = cs[int(q.integers(len(cs)))]; hh + th < z + .38 and L_[c].append(brick((bw * q.uniform(.86, 1), .24, th), R((x + bw / 2, -.01, hh + th / 2)), (0, 0, -a + q.uniform(-.06, .06)))); hh + th < z + .38 and G_.append(brick((bw * .8, .245, th * .6), R((x + bw / 2, -.012, hh + th / 2)), (0, 0, -a))); hh += th
                x += bw + .03
    [B.merge('bo', p, B.m('leather', c)) for c, p in L_.items() if p]; B.merge('pa', G_, 'linen'); la = B.lamp((.0, -.30, .62), 3.0, 40, -1.4); B.turn('tb', [(0, 0), (.20, 0), (.20, .03), (.05, .06), (.05, .55), (.34, .58), (.34, .62), (0, .62)], wd, 60, loc=(0, -.25, 0)); return dict(S=B, base=B.rest())
V(153, 'al_books', orb(-24, 12, 6.6, (0, .5, 1.10)), orb(-8, 10, 5.4, (0, .5, 1.10)), (58, 60), 4., step=6, secs=4., up=.11, f=lambda T, t, u, L: None)  # 153 one of the greatest libraries of the world
@stage
def al_debts(b, K):  # what a father leaves: a field, money, three children, a wife, a debt
    B = al(b, K); g = tile(K, 'so', 'farm_soil', .8, '#c99a6a', .95, 1.); f = K.empty('f', (-.92, .30, 0)); B.box('fb', (.70, .60, .07), g, .02, par=f, loc=(0, 0, .035)); [B.bush('fr', (-.24 + .16 * i, -.20 + .20 * j, .13), (.06, .06, .06), B.m('#7f9a3a', None, .6), 40, .06, i * 5 + j, par=f) for i in range(4) for j in range(3)]; q = np.random.default_rng(4); c = K.empty('c', (.08, .42, 0)); [B.coin((x + q.normal() * .006, y + q.normal() * .006, .028 * i), .10, par=c, rot=(0, 0, q.uniform(0, 6))) for x, y, n in ((-.12, 0, 8), (.12, .05, 11), (0, -.18, 5)) for i in range(n)]
    ch = K.empty('ch', (-.36, -.52, 0)); [B.pot('cu', r, h, B.m('enamel', col, .25), .95, 1.02, .6, .014, .7, par=ch, loc=(x, 0, 0)) for x, r, h, col in ((-.30, .12, .24, '#b85a34'), (.0, .10, .19, '#3f7f86'), (.26, .08, .14, '#d9a032'))]; w = K.empty('w', (.92, .30, 0)); B.box('wb', (.36, .28, .16), B.m('enamel', '#6d2f4a', .3), .03, par=w, loc=(0, 0, .08)); B.turn('wr', [(.075, 0), (.092, .012), (.092, .030), (.075, .042), (.075, 0)], 'gold', 60, par=w, loc=(0, -.02, .26), rot=(1.2, 0, 0)); B.merge('wc', [egg((0, -.02, .165), (.10, .07, .02))], B.m('silk', '#f3e2cc'), par=w); d = K.empty('d', (.62, -.50, 0)); B.pic('dp', .52, .66, B.img('p-ruled'), par=d, loc=(0, 0, .004), rot=(0, 0, -.2), curl=.05); B.turn('ds', [(0, 0), (.07, 0), (.075, .012), (.05, .024), (0, .022)], B.m('enamel', '#9a2a22', .3), 40, par=d, loc=(.10, -.20, .012)); return dict(S=B, base=B.rest(), o=[f, c, ch, w, d], co=c)
def leaves(T, t, u, L, dt=.75):
    for i, o in enumerate(T['o']): k = ease(.3 + dt * i, .9 + dt * i, t); o.scale = (max(.01, k * (1 + .12 * math.sin(math.pi * k))),) * 3
V(155, 'al_debts', orb(-20, 34, 5.0, (0, -.02, .10)), orb(-6, 32, 4.5, (0, -.02, .10)), (60, 62), 3.8, step=2, secs=6., f=leaves)  # 155 a field, money, three children, a wife, a debt
V(156, 'al_debts', orb(20, 24, 3.6, (.10, .10, .14)), orb(8, 26, 3.2, (.06, .06, .12)), (58, 60), 3.2, step=4, secs=4.5, f=lambda T, t, u, L: None)  # 156 who gets how much? closer
@stage
def al_scale(b, K):  # the balance: known weights, and a closed box, the thing
    B = al(b, K); P_, tilt, e = balance(B); wt = B.m('steel'); W = lambda par, x, y, k=1., z=-.845: (lambda j: (B.turn('w', [(0, 0), (.085 * k, 0), (.09 * k, .01), (.09 * k, .13 * k), (.05 * k, .15 * k), (.03 * k, .17 * k), (.045 * k, .20 * k), (.03 * k, .235 * k), (0, .24 * k)], wt, 40, par=j), j)[1])(K.empty('wj', (x, y, z), par))
    bx = K.empty('bx', (-.10, 0, -.845), P_[0]); wd = B.m('wood'); B.box('bb', (.30, .30, .24), wd, .015, par=bx, loc=(0, 0, .12)); li = K.empty('li', (0, .15, .24), bx); B.box('bl', (.32, .32, .05), wd, .012, par=li, loc=(0, -.15, .025)); B.merge('bm', [tube([(x, -.152, 0), (x, -.152, .245)], .010, 6) for x in (-.10, .10)] + [tube([(-.152, y, 0), (-.152, y, .245)], .010, 6) for y in (-.10, .10)], B.m('brass'), par=bx); B.box('bk', (.07, .03, .08), 'brass', .01, par=bx, loc=(0, -.155, .20)); L_ = [W(P_[0], .16, .10), W(P_[0], .18, -.10)]; R_ = [W(P_[1], x, y) for x, y in ((-.16, .10), (.02, .16), (.18, .06), (-.12, -.12), (.08, -.06), (.22, -.12), (-.24, .0))]
    ba = K.empty('ba', (0, 0, .20), bx); go = B.m('gold'); B.merge('gb', [egg((x, y, z), (.046,) * 3) for x, y, z in ((-.07, -.05, .06), (.05, -.06, .06), (-.01, .05, .06), (.08, .04, .06), (-.02, -.01, .13))], go, par=ba); show_(ba, False); br = K.empty('ch', (.04, .0, -.845), P_[1]); show_(br, False); T_ = dict(S=B, tilt=tilt, L=L_, R=R_, li=li, ba=ba, bx=bx, P=P_); T_['base'] = B.rest(); return T_
def weigh(T, t, u, L): T['tilt'](.10 * math.sin(t * 2.2) * math.exp(-t * .5))
V(157, 'al_scale', orb(-20, 10, 5.0, (0, 0, .92)), orb(-8, 12, 4.7, (0, 0, .92)), (58, 60), 3.8, step=2, secs=4., f=weigh)  # 157 on one side weights you know, on the other a closed box
V(158, 'al_scale', orb(-34, 14, 2.6, (-.80, 0, .66)), orb(-20, 12, 2.3, (-.80, 0, .66)), (56, 58), 2.8, step=3, secs=4., f=weigh)  # 158 close: the box, he called it the thing
def broken(T, t, u, L):  # one weight lies beside the scale; it is put back where it is missing, and the beam comes to rest
    k = ease(.8, 2.0, t); o = T['R'][2]; a = -.16 * (1 - ease(2.0, 2.9, t)) + .03 * math.sin((t - 2) * 5) * math.exp(-max(0, t - 2) * 1.6) * (t > 2); T['tilt'](a); p = T['P'][1].location; o.location = tuple(mix(A((.62, -.62, 0)) - A(p), A((.18, .06, -.845)), k) + A((0, 0, 1.0)) * math.sin(math.pi * k) * .55)
V(160, 'al_scale', orb(20, 12, 4.8, (.10, 0, .88)), orb(8, 12, 4.5, (.10, 0, .90)), (56, 58), 3.8, step=2, secs=4., f=broken)  # 160 what is missing on one side is put back
def same(T, t, u, L):  # two weights leave each side together
    T['tilt'](.012 * math.sin(t * 6) * math.exp(-t * .8))
    for i in range(2):
        for o, s_ in ((T['L'][i], -1), (T['R'][i], 1)): k = ease(.5 + i * .9, 1.3 + i * .9, t); o.location.z = -.845 + 1.6 * k; o.scale = (max(.001, 1 - ease(.6, 1., k)),) * 3
V(161, 'al_scale', orb(-10, 10, 4.7, (0, 0, .90)), orb(4, 12, 4.5, (0, 0, .92)), (56, 58), 3.8, step=2, secs=4., f=same)  # 161 the same on both sides is taken away
def answer(T, t, u, L):
    T['tilt'](0.); [show_(o, False) for o in T['L'] + T['R'][:2]]; k = ease(.9, 1.9, t); T['li'].rotation_euler = (-1.9 * k, 0, 0); show_(T['ba'], k > .15); T['ba'].location.z = .10 + .12 * k
V(162, 'al_scale', orb(-30, 20, 3.0, (-.72, 0, .74)), orb(-18, 26, 2.6, (-.80, 0, .72)), (56, 58), 2.8, step=2, secs=4., f=answer)  # 162 the box opens: the answer
def done_(T, t, u, L): [show_(o, False) for o in T['L'] + T['R'][:2]]; T['li'].rotation_euler = (-1.9, 0, 0); show_(T['ba'], True); T['ba'].location.z = .22; T['tilt'](.02 * math.sin(t * 2))
V(163, 'al_scale', orb(-10, 14, 4.9, (0, 0, .90)), orb(6, 12, 4.7, (0, 0, .90)), (56, 58), 3.8, step=2, secs=3.5, f=done_)  # 163 box and weights in balance
@stage
def al_steps(b, K):  # three steps of brass, one after another
    B = al(b, K); s = [K.empty('s', (-.72 + .72 * i, 0, 0)) for i in range(3)]; [B.box('st', (.66, .80, .26 * (i + 1)), ('copper', 'brass', 'gold')[i], .03, par=s[i], loc=(0, 0, .13 * (i + 1))) for i in range(3)]; z = K.empty('b', (0, 0, 0)); B.turn('ba', [(.13 * math.sin(q), .13 - .13 * math.cos(q)) for q in np.linspace(0, math.pi, 24)], 'steel', 60, par=z); return dict(S=B, base=B.rest(), s=s, z=z)
def climb(T, t, u, L):
    for i, o in enumerate(T['s']): k = ease(.2 + .5 * i, .8 + .5 * i, t); o.location.z = -.27 * (i + 1) * (1 - k) - .02 * (1 - k)
    h = [(-1.32, 0), (-.72, .26), (0, .52), (.72, .78)]; q = min(2.999, max(0, (t - 1.5) / .62)); i = int(q); f_ = q - i; f_ = f_ if t < 1.5 + 3 * .62 else 1.; T['z'].location = (mix(h[i][0], h[i + 1][0], f_), -.05, mix(h[i][1], h[i + 1][1], f_) + .75 * f_ * (1 - f_) + .10 * f_ * (1 - f_))
V(159, 'al_steps', orb(-26, 14, 4.8, (0, 0, .52)), orb(-14, 14, 4.4, (0, 0, .55)), (58, 60), 3.6, step=2, secs=4., f=climb)  # 159 three steps, and a ball that climbs them
@stage
def al_word(b, K):  # a broken bowl that comes together again, and his book
    B = al(b, K); e = K.empty('e', (.42, -.20, 0)); e.scale = (1.15,) * 3; prof = lambda n=40: [(.36 * (.35 + .65 * math.sin(x * math.pi / 2)), .30 * x ** 1.6) for x in np.linspace(0, 1, n)]; P_ = []; q = np.random.default_rng(6); cu = [0., .62, 1.5, 2.4, 3.3, 4.3, 5.4, TAU]; en = B.m('enamel', '#2f6f86', .2)
    for i in range(7):
        a0, a1 = cu[i], cu[i + 1]; A_ = np.linspace(a0, a1, 18); V_, F_ = [], []; p = [(0.001, 0.)] + prof(16); t_ = [(max(.001, r - .022), z + .022 * (1 - min(1, z / .1))) for r, z in p[::-1]]; pr = p + t_; m = len(pr); wob = lambda j, k: .05 * math.sin(k * 1.9 + j) * (0 < j < 99)
        for j, a in enumerate(A_): V_ += [(r * math.cos(a), r * math.sin(a), z) for r, z in pr]
        for j in range(len(A_) - 1): F_ += [(j * m + k, (j + 1) * m + k, (j + 1) * m + (k + 1) % m, j * m + (k + 1) % m) for k in range(m)]
        F_ += [tuple(range(m))[::-1], tuple((len(A_) - 1) * m + k for k in range(m))]; o = K.mesh('sh', V_, F_, en, par=e); o.modifiers.new('e', 'EDGE_SPLIT'); mid = (a0 + a1) / 2; P_.append((o, A((math.cos(mid), math.sin(mid), 0)) * q.uniform(.35, .6), q.uniform(-.7, .7, 3)))
    gl = B.merge('gl', [tube(np.stack([[r * math.cos(a) * 1.003 for r, z in prof(16)], [r * math.sin(a) * 1.003 for r, z in prof(16)], [z for r, z in prof(16)]], 1), .010, 6) for a in cu[:-1]], B.m('gold'), par=e); bk = K.empty('bk', (-.62, .30, 0)); r_ = K.empty('r', (0, 0, .02), bk); r_.rotation_euler = (math.radians(66), 0, .20); B.box('bc', (.92, 1.22, .16), B.m('leather', '#2f4a2c'), .015, par=r_, loc=(0, .61, 0)); B.box('bp', (.90, 1.17, .125), 'paper', .004, par=r_, loc=(.02, .61, 0)); B.pic('bt', .84, 1.10, B.img('p-jabr', on='#2f4a2c', ink='#f0b848', rough=.5), par=r_, loc=(0, .61, .081)); B.box('sd', (.60, .36, .05), 'dark', .01, par=bk, loc=(0, .12, .025), rot=(0, 0, .20)); return dict(S=B, base=B.rest(), P=P_, gl=gl)
def mend(T, t, u, L): k = 1 - ease(.5, 2.4, t); show_(T['gl'], k < .02); [(setattr(o, 'location', tuple(d * k + A((0, 0, .02)) * k)), setattr(o, 'rotation_euler', tuple(r * k))) for o, d, r in T['P']]
V(164, 'al_word', orb(-14, 22, 4.6, (0, 0, .44)), orb(-2, 20, 4.2, (0, 0, .46)), (60, 62), 3.6, step=2, secs=4., f=mend)  # 164 his book; a broken bowl is made whole again
V(165, 'al_word', orb(16, 26, 3.0, (.36, -.16, .22)), orb(6, 24, 2.7, (.36, -.16, .22)), (58, 60), 3., step=4, secs=3.5, f=at(mend, 4.))  # 165 the bowl, whole, with gold in its cracks
circ3 = lambda r, n: [(r * math.sin(q), 0, r * math.cos(q)) for q in np.linspace(0, TAU, n)]
@stage
def al_ten(b, K):  # ten signs in a ring; then the book in Latin, and his name
    B = al(b, K); r = K.empty('r'); br = B.m('brass'); w_ = K.empty('w_', (0, .06, 1.20), r); D_ = []; B.merge('ri', [tube(circ3(.96, 90), .016, 8), tube(circ3(.30, 60), .014, 8)] + [tube([(.30 * math.sin(a), 0, .30 * math.cos(a)), (.96 * math.sin(a), 0, .96 * math.cos(a))], .008, 6) for a in np.linspace(0, TAU, 21)[1::2]], br, par=w_); B.turn('hu', [(0, -.06), (.10, -.06), (.12, -.03), (.12, .03), (.10, .06), (0, .06)], 'copper', 50, par=w_, rot=(math.pi / 2, 0, 0)); B.bar('po', (0, .20, 0), (0, .20, 1.22), .035, br, par=r); B.bar('ax', (0, .0, 1.20), (0, .22, 1.20), .03, br, par=r); B.turn('fo', [(0, 0), (.42, 0), (.43, .03), (.36, .07), (.08, .10), (.05, .16), (0, .16)], br, 70, par=r, loc=(0, .20, 0))
    for i in range(10): a = TAU * i / 10; e = K.empty('d', (0, 0, 0), w_); B.text(str(i), .46, ('gold', 'copper', 'steel')[i % 3], .07, par=e, bevel=.007); D_.append((e, a))
    p = K.empty('p'); B.open_(.86, 1.10, .13, 'p-ruled', 'p-latin', '#5a2a1c', par=p); B.lamp((-1.18, .60, 0), 2.8, 22, -.6, par=p); w = K.empty('w', (0, 0, .30)); B.text('Algorithm', .52, 'gold', .14, par=w, bevel=.010); B.box('wb', (2.65, .36, .10), 'dark', .02, par=w, loc=(0, 0, -.17)); [show_(o, False) for o in (p, w)]; return dict(S=B, base=B.rest(), r=r, D=D_, p=p, w=w, w_=w_)
def ten(T, t, u, L, R=.96):  # the wheel turns, every sign stays upright
    T['w_'].rotation_euler = (0, .35 * t, 0); [(setattr(e, 'location', (R * math.sin(a), -.05, R * math.cos(a))), setattr(e, 'rotation_euler', (0, -.35 * t, 0))) for e, a in T['D']]
V(166, 'al_ten', orb(-14, 8, 5.4, (0, 0, .84)), orb(4, 8, 5.0, (0, 0, .86)), (58, 60), 3.8, step=2, secs=4.5, f=ten)  # 166 ten signs, from zero to nine, turn on a wheel
def latin(T, t, u, L): show_(T['r'], False); show_(T['p'], True)
V(167, 'al_ten', orb(-20, 34, 4.2, (.05, 0, .14)), orb(-6, 32, 3.8, (.10, 0, .14)), (60, 62), 3.4, step=6, secs=4.5, f=latin)  # 167 a book of Europe: his name stands on the page
V(168, 'al_ten', orb(14, 46, 2.8, (.44, .10, .14)), orb(6, 50, 2.5, (.44, .14, .14)), (58, 60), 3., step=6, secs=3., f=latin)  # 168 close: Algoritmi
def name(T, t, u, L): show_(T['r'], False); show_(T['w'], True); T['S'].L['key'].data.energy *= .35 + .9 * ease(.1, 1.1, t); T['S'].L['key'].location.x = mix(-4.5, 3.0, u)
V(169, 'al_ten', orb(-14, 8, 5.6, (0, 0, .42)), orb(-2, 10, 5.0, (0, 0, .44)), (60, 60), 4., step=4, secs=3., f=name)  # 169 his name in gold: Algorithm
@stage
def al_world(b, K):  # the coins shared out; the phone on his steps
    B = al(b, K); c = K.empty('c'); q = np.random.default_rng(4); pl = []
    for i, (x, n) in enumerate(((-.96, 6), (-.48, 6), (0, 6), (.48, 6), (.96, 6))): pl += [(B.coin((x + q.normal() * .006, .02 + q.normal() * .006, .034 * j), .16, par=c, rot=(0, 0, q.uniform(0, 6))), j, i) for j in range(n)]
    s = K.empty('s'); [B.box('st', (.62, .76, .22 * (i + 1)), ('copper', 'brass', 'gold')[i], .03, par=s, loc=(-.70 + .66 * i, .10, .11 * (i + 1))) for i in range(3)]; p = phone_up(B, 's-feed', (.62, .16, .66), .10, .82); show_(s, False); show_(p, False); return dict(S=B, base=B.rest(), pl=pl, c=c, s=s, p=p)
def share(T, t, u, L):
    for o, j, i in T['pl']: k = ease(.25 + .10 * (j * 5 + i) * .8, .55 + .10 * (j * 5 + i) * .8, t); o.location.z = .034 * j + 1.1 * (1 - k); show_(o, k > .01)
V(170, 'al_world', orb(-18, 20, 4.8, (0, 0, .14)), orb(-6, 22, 4.3, (0, 0, .14)), (60, 62), 3.6, step=2, secs=4., f=share)  # 170 the money of a father, shared fairly
def world_(T, t, u, L): show_(T['c'], False); show_(T['s'], True); show_(T['p'], True)
V(171, 'al_world', orb(-24, 10, 5.4, (.05, .1, .78)), orb(-10, 12, 4.9, (.10, .1, .82)), (58, 60), 3.8, step=4, secs=4., f=world_)  # 171 three steps, and the phone stands on top of them
