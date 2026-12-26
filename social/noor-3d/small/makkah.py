# ---- 2 A bird over an empty valley (20-39): how Makkah began. Nobody is drawn, not even as a bead: a bird, camels, lamps, tents, water
PATH = way([(.02, .05), (.10, .22), (.30, .38), (.42, .62), (.55, .84)]); IN = way([(-1.02, -.60), (-.78, -.50), (-.55, -.36), (-.34, -.20), (-.12, -.07)])
def valley(x, y, k=1.):
    x, y = x / k, y / k; d = np.minimum(near(way([(-1.1, -.66), (-.5, -.32), (0, 0), (.25, .10), (.40, .18)]), x, y), np.hypot(x, y) * .75); e = near(PATH, x, y); h = ss(.17, .55, d + .10 * (nz(x * 4, y * 4, 2) - .5)); r = .55 * noise(x * 2.7 + 9, y * 2.7 + 5, 6, 5, .40, ridge=True) + .45 * nz(x * 5, y * 5, 7); return k * (h * (.05 + .40 * r) * (1 - .62 * ss(-.15, -.55, y + .1 * x)) * (1 - .72 * np.exp(-(e / .045) ** 2) * ss(.1, .4, np.hypot(x, y))) + .006 * nz(x * 11, y * 11, 1))
def vcol(x, y, z, k=1.): h = ss(.035 * k, .13 * k, z)[..., None]; n = nz(x / k * 6, y / k * 6, 4)[..., None]; p = np.exp(-(near(PATH, x / k, y / k) / .013) ** 2)[..., None] * .8; c = (rgb('#b8915c') * (1 - n * .4) + rgb('#9a7444') * n * .4) * (1 - h) + (rgb('#4a3a30') * (1 - n) + rgb('#6a5240') * n) * h; return c * (1 - p) + rgb('#cfae7c') * p
@stage
def makkah(b, K):
    s = Model(b, K); s.table(valley, vcol, tex='sand_01', size=.24, bump=.8); e = K.empty('ring'); q = np.random.default_rng(5); a = np.linspace(0, TAU, 61); R_ = .052 + .004 * np.sin(3 * a + 1) + .003 * np.sin(7 * a); P = np.stack([R_ * np.cos(a), R_ * np.sin(a), np.full(61, .0065)], 1); P[-1] = P[0]
    s.merge('rim', [tube(P, .0085 + .0018 * np.sin(5 * a + 2) + .001 * np.sin(11 * a), 10)] + [egg((r * math.cos(t), r * math.sin(t), .007 + q.uniform(0, .006)), tuple(q.uniform(.002, .0046, 3))) for r, t in zip(q.uniform(.044, .064, 170), q.uniform(0, TAU, 170))], tile(K, 'earth', 'brown_mud_dry', .06, '#c79a68', .95, 1.), par=e); w, _ = s.sea(.0095, .052, c='#0e2a2d', c2='#1b3f40', scale=150., w=.0006); w.parent = e
    cam_ = [s.camel(k=.058, load=c, glow=.05 * (i == 0)) for i, c in enumerate( ('#a3402c', '#c98a2e', '#2f6470', '#7b3a55', '#8a6a3a', '#3f6b4a', '#a3402c'))]; bird, flap = s.bird(k=.075, c='#33241c', belly='#c9b08a'); M, W, T_ = Mini(4), Mini(5), Mini(6); m = s.mini(); g = np.random.default_rng(12); TP = []
    for _ in range(900):
        r, t = g.uniform(.10, .27), g.uniform(0, TAU); x, y = r * math.cos(t), r * math.sin(t)
        if float(valley(A(x), A(y))) > .02 or any(math.hypot(x - u, y - v) < .066 for u, v in TP): continue
        TP.append((x, y)); tent(T_, (x, y), (.060, .046), .027, math.atan2(y, x) - math.pi / 2, float(valley(A(x), A(y))), ('#3b2a20', '#54392a', '#2e2420', '#6b4a33')[len(TP) % 4], birth=.3 + (r - .1) * 22 + g.uniform(0, .5))
        if len(TP) > 26: break
    HO = town(M, W, lambda x, y: (np.hypot(x, y) > .085) & (valley(x, y) < .075) & (np.hypot(x, y) < .62) & (near(IN, x, y) > .022), z=valley, cell=.037, h=(.014, .034), cols=('#a8835a', '#b8946a', '#97714a', '#c4a57c'), turn=lambda x, y: math.atan2(y, x), lanes=(5, 6), birth=lambda x, y: 6.2 * math.hypot(x, y), skip=.12)
    o = [q_.make(K, n, m).o for q_, n in ((T_, 'tents'), (M, 'town'), (W, 'win'))]; base = s.rest(bird, *cam_, *o)
    def fly_(t, r=.17, z=.40, v=1.1, c=(0, 0)): a_ = t * v; show_(bird, True); bird.location = (c[0] + r * math.cos(a_), c[1] + r * math.sin(a_), z + .012 * math.sin(t * 2)); bird.rotation_euler = (-.32, 0, a_ + math.pi / 2); flap(.10 + .10 * math.sin(t * 2.1) + (.45 * math.sin(t * 17) if (t * .5) % 1 < .28 else 0))
    def go(i, k, W_=IN, dx=0.):
        """camel i stands at the part k of the way"""
        c = cam_[i]; show_(c, 0 < k < 1); k = min(max(k, 0), .9999) * (len(W_) - 1); j = int(k); p = W_[j] + (W_[j + 1] - W_[j]) * (k - j); d = W_[j + 1] - W_[j]; c.location = (p[0], p[1], float(valley(A(p[0]), A(p[1]))) + .0005 + abs(math.sin(k * 3 + i)) * .0009 * dx); c.rotation_euler = (0, .02 * math.sin(k * 3 + i) * dx, math.atan2(d[1], d[0]))
    return dict(S=s, base=base, fly=fly_, bird=bird, go=go, T_=T_, M=M, W=W, o=o, ring=e, sea=w)
@stage
def makkah_w(b, K):
    s = Model(b, K); k = .5; s.table(lambda x, y: valley(x, y, k), lambda x, y, z: vcol(x, y, z, k), R=.5, tex='sand_01', size=.14, n=(120, 300)); M, W = Mini(4), Mini(5); kaaba(M, (0, 0), .044, .5, .003); q = np.linspace(0, TAU, 60, endpoint=False)
    M.lathe((0, 0), [(0, 0), (.096, 0), (.096, -.01)], 60, .0035, '#e6e0d4'); [M.box((r * math.cos(a), r * math.sin(a)), (.0065, .010, h), a + math.pi / 2, .003, '#d8d0c0') for r, h in ((.100, .013), (.110, .018)) for a in q]; [W.ball((.0945 * math.cos(a), .0945 * math.sin(a), .010), .0017, '#ffdca0', lit=.02) for a in q]
    for a in (.4, 1.3, 2.7, 3.6, 4.4, 5.6): c = (.112 * math.cos(a), .112 * math.sin(a)); M.lathe(c, [(.0050, 0), (.0044, .040), (.0062, .042), (.0062, .045), (.0036, .046), (.0032, .066), (.0046, .068), (.0028, .070), (0, .082)], 10, .003, '#efe9dc'); W.ball((*c, .074), .0022, '#ffe3b0', lit=.02)
    town(M, W, lambda x, y: (np.hypot(x, y) > .128) & (valley(x, y, k) < .075) & (np.hypot(x, y) < .47), z=lambda x, y: valley(x, y, k), cell=.019, R=.47, h=(.008, .022), cols=('#a8835a', '#b8946a', '#97714a', '#c4a57c'), turn=lambda x, y: math.atan2(y, x), skip=.12, lanes=(5, 6)); m = s.mini(); M.make(K, 'town', m); W.make(K, 'win', m)
    # the houses of the whole world, each with one window
    g = np.random.default_rng(3); C = g.uniform(-3.1, 3.1, (60, 2)); P = np.concatenate([C[g.integers(60, size=5200)] + g.normal(0, .20, (5200, 2)), g.uniform(-3.4, 3.4, (3200, 2))]); r = np.hypot(*P.T); P = P[(r > .60) & (r < 3.4)]; gc = {}; keep = []
    for i, p in enumerate(P):
        c = (int(p[0] // .034), int(p[1] // .034))
        if c in gc: continue
        gc[c] = 1; keep.append(i)
    P = P[keep]; n = len(P); r = np.hypot(*P.T); S_ = g.uniform(.75, 1.25, n); base_ = []; H, G = Mini(7), Mini(8); H.box((0, 0), (.016, .013, .013), 0, 0, '#5b4a3c'); H.roof((0, 0), (.016, .013), .006, 0, .013, '#46362c'); G.box((0, -.0067), (.0062, .0008, .0072), 0, .003, '#ffc873', lit=.01); hv, gv = np.concatenate(H.v), np.concatenate(G.v); V0 = np.concatenate([hv, gv]); L = np.concatenate([np.zeros(len(hv)), np.ones(len(gv))]); Z_ = Mini(9); nh = len(hv); Fq = np.concatenate([np.concatenate(H.q), np.concatenate(G.q) + nh]); Ft = np.concatenate(H.t); cl = np.concatenate([np.concatenate(H.c), np.concatenate(G.c)]); m0 = len(V0)
    for i in range(n): Z_.v.append(V0 * S_[i]); Z_.q.append(Fq + i * m0); Z_.t.append(Ft + i * m0); Z_.sq.append(np.full(len(Fq), True)); Z_.st.append(np.full(len(Ft), True)); Z_.c.append(cl); Z_.l.append(L * g.uniform(.02, .6)); Z_.a.append(L * 0); Z_.z.append(L * 0)
    Z_.n = n * m0; ob = Z_.make(K, 'world', m).o; a0 = g.uniform(0, TAU, n); a1 = np.arctan2(-P[:, 1], -P[:, 0]) + math.pi / 2; da = (a1 - a0 + math.pi) % TAU - math.pi; dl = g.uniform(0, .5, n); VV = V0[None] * S_[:, None, None]
    def turn(t):
        """a wave that starts in the middle: house after house turns its window to the valley"""
        u = np.clip((t - (r - .6) * .85 - dl) / 1.3, 0, 1); u = u * u * (3 - 2 * u); a = a0 + da * u; c, s_ = np.cos(a)[:, None], np.sin(a)[:, None]; X = np.stack([VV[..., 0] * c - VV[..., 1] * s_ + P[:, :1], VV[..., 0] * s_ + VV[..., 1] * c + P[:, 1:], VV[..., 2] - .0845], -1); ob.data.vertices.foreach_set('co', X.reshape(-1).astype(np.float32)); ob.data.update()
    turn(0); lp = K.point((0, 0, .20), 1.2, '#ffcf8a', .05); s.L['valley'] = lp; return dict(S=s, base=s.rest(), turn=turn)
def _dry(T): show_(T['ring'], False)
def _b0(T, t, u, L): T['S'].sky(1., low=.25); T['fly'](t + 3.75, .16, .40); T['bird'].scale = (.17,) * 3; _dry(T)
V(20, 'makkah', ((.02, -.56, .66), (-.02, -.02, .30)), ((.02, -1.28, 1.12), (0, 0, .06)), (44, 46), 1.8, f=_b0, step=2, secs=4)  # @0 a bird on a thin wire circles over an empty valley, its shadow circles on the sand
def _b1(T, t, u, L):
    T['S'].sky(1., low=.35); _dry(T); T['fly'](t, .15, .33); T['bird'].scale = (.10,) * 3; k = .20 + .20 * ease(-L * .35, L * .42, t)
    for i in range(7): T['go'](i, k - i * .050 + .16, dx=1 if t < L * .4 else 0)
V(21, 'makkah', ((-.42, -1.02, .24), (-.55, -.38, .05)), ((-.78, -.90, .22), (-.42, -.22, .10)), (44, 46), 2., f=_b1, step=3, secs=8)  # @1 a line of camels stops at the mouth of the valley; the bird is still there
def _b2(T, t, u, L):
    T['S'].sky(.55, .5, low=.45, side=-.4); T['go'](0, .56 + .41 * ease(-.5, L * .7, t), dx=1)
    for i in range(1, 7): T['go'](i, .36 - (i - 1) * .050)
V(22, 'makkah', ((-.50, -.46, .10), (-.25, -.12, .035)), ((-.17, -.42, .13), (-.02, .0, .02)), (46, 46), 1.8, ex=.4, f=_b2, step=3, secs=5)  # @4 one lamp crosses the sand and finds a ring of earth, and water that shines
V(23, 'makkah', ((-.12, -.25, .155), (.0, .02, .012)), ((-.05, -.29, .165), (.02, .05, .022)), (40, 40), 1.9, ex=.2, f=lambda T, t, u, L: T['S'].sky(.95, .1, low=.12, side=-.62), step=8, secs=6)  # @6 the ring of water, alone; behind it an old path goes out over the hill, and nobody is on it
def _b4(T, t, u, L): T['S'].sky(.42, .6, low=.45, lamps=.25 + .5 * u, power=45.); show_(T['o'][0], True); T['T_'].rise(t * 1.15, .8); [T['go'](i, .52 - i * .050) for i in range(7)]
V(24, 'makkah', ((-.30, -.62, .24), (0, 0, .02)), ((.02, -.74, .34), (0, .01, .02)), (44, 46), 2., ex=.35, f=_b4, step=3, secs=5)  # @9 tents go up around the water, a light in each
def _b5(T, t, u, L): T['S'].sky(mix(.9, .10, ease(L * .35, L, t)), ease(L * .3, L, t), low=mix(.2, .8, ease(0, L * .9, t)), lamps=ease(L * .4, L * 1.05, t)); show_(T['o'][0], True); T['T_'].rise(9., .8, .2); [show_(o, True) for o in T['o'][1:]]; k = 4.6 / max(1.5, L * .8); T['M'].rise(t * k + .2, .7); T['W'].rise(t * k + .2, .7)
V(25, 'makkah', ((.10, -.70, .34), (0, .02, .01)), ((.16, -1.36, .86), (0, .02, .0)), (46, 46), 2., ex=.35, f=_b5, step=3, secs=4)  # @11 houses of clay, then streets, from the middle outwards, until the lamps go on
def _w(a): return lambda T, t, u, L: (T['S'].sky(.05, .8, lamps=1.), T['turn'](t * 4.6 / max(2.5, L * .75) if a is None else a))
V(26, 'makkah_w', ((-.10, -.62, .34), (0, 0, .02)), ((-.25, -3.0, 2.55), (0, -.10, 0)), (50, 46), 2., ex=.7, f=_w(None), step=3, secs=6)  # @12 the valley is one bright point, and all over the dark table small windows turn to face it
V(27, 'makkah_w', ((-.35, -2.15, .74), (0, -.02, .02)), ((-.18, -1.85, .66), (0, -.02, .02)), (72, 84), 2., ex=.8, f=_w(9.), step=8, secs=4)  # @14 from among the windows: far off, the bright valley
