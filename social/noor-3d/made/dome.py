# The dome that listens (numbers 360 to 389): a dome that opens like a shell, clay jars in its wall, blue threads for the sound. Nobody is shown.
def sr(b, K, **k): return Bench(b, K).studio(*k.pop('c', ('#6b2a20', '#d8957a')), 'b-dome', line='#ffe6cf', top=k.pop('top', 'walnut'), cool='#ffd9c4', key='#ffe3b4', power=k.pop('power', 1.), lines=k.pop('lines', .26), warm=.6, **k)
RI, RO, Z0 = .74, .97, .66  # the dome: inner and outer half width, the height where the round part starts
JE = (24, 46, 68)  # the jars sit at these heights of the round part (degrees)
def prof(r, n=34): a = np.linspace(0, math.pi / 2, n); return [(r, .04)] + [(r, z) for z in np.linspace(.10, Z0, 8)] + [(r * math.cos(x), Z0 + r * math.sin(x)) for x in a[1:]]
def jar(B, par=None, loc=(0, 0, 0), k=1., c='#b5633c', half=False, name='jar'):
    """a clay jar lying along x: its mouth at 0, its round end at 1 (times k)"""
    x = np.linspace(0, 1, 40); R_ = np.interp(x, [0, .05, .16, .30, .50, .72, .90, .965, 1.], [.17, .15, .14, .24, .35, .37, .28, .215, .205]); R_ = np.convolve(np.r_[R_[:1].repeat(2), R_, R_[-1:].repeat(2)], np.ones(5) / 5, 'valid'); R_[-1] = 0; Ri = np.maximum(R_ - .035, 0); a = np.linspace(0, math.pi if half else TAU, 50); o = np.r_[x, x[::-1] * .965 + .0]; r = np.r_[R_, Ri[::-1]]; A_, I = np.meshgrid(a, np.arange(len(o))); m = B.m('clay', c, .75); ob = B.K.grid(name, o[I] * k, r[I] * np.sin(A_) * k, r[I] * np.cos(A_) * k, m, par=par, loc=loc); ob.data.shade_smooth(); return ob, lambda v: float(np.interp(v, x, R_))
def shell(B, side, par):
    """one half of the dome (side 1: the back half, -1: the front half): walls, windows, the painted inside, jars in the cut"""
    K = B.K; e = K.empty('half', (0, 0, 0), par); a = np.linspace(0, math.pi, 90); lead = B.m('leadb', '#93a9bf', .40); inside = B.img('m-inside', on='#f3e6cc', ink='#a5402c', rough=.75)
    def surf(name, r, m, uv=False): P = A(prof(r)); A_, I = np.meshgrid(a, np.arange(len(P))); o = K.grid(name, P[I, 0] * np.cos(A_), side * P[I, 0] * np.sin(A_), P[I, 1], m, par=e); B.uv(o, len(P), len(a)); o.data.shade_smooth(); return P, o
    P, io = surf('in', RI, inside); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    u = io.data.uv_layers[0]; n = len(a); ix = np.zeros(len(u.data), np.int32); u.id_data.loops.foreach_get('vertex_index', ix); u.data.foreach_set('uv', np.stack([(ix % n) / (n - 1), (l / l[-1])[ix // n]], 1).reshape(-1).astype(np.float32))
    surf('out', RO, lead); [B.cord([(RO * 1.004 * math.cos(z) * math.cos(t), side * RO * 1.004 * math.cos(z) * math.sin(t), Z0 + RO * 1.004 * math.sin(z)) for z in np.linspace(.04, 1.42, 20)], .006, lead, 6, par=e) for t in np.linspace(.0, math.pi, 17)[1:-1]]; B.merge('co', [tube([(r * math.cos(t), side * r * math.sin(t), z) for t in np.linspace(0, math.pi, 60)], w, 8) for r, z, w in ((RO + .01, Z0 - .02, .028), (RO + .02, .07, .035))], B.m('plaster', '#d8c6a4'), par=e)
    J = [(s, math.radians(j)) for s in (0, 1) for j in JE]; lo = [(r, z) for r, z in prof(RO)]; li = [(r, z) for r, z in prof(RI)]; loop = lo + [(-x, z) for x, z in lo[::-1][1:]] + [(-x, z) for x, z in li] + li[::-1][1:]; B.cut('mor', [loop], .012, B.m('plaster', '#e6d6b8'), 0, par=e, loc=(0, side * .006, 0), rot=(math.pi / 2, 0, 0)); br = {0: [], 1: [], 2: []}; q = np.random.default_rng(3); T = (RO - RI) / 3; near = lambda x, z: any(abs((x * math.cos(j) * (1 - 2 * s) + (z - Z0) * math.sin(j)) - (RI + RO) / 2) < .13 and abs(-x * math.sin(j) * (1 - 2 * s) + (z - Z0) * math.cos(j)) < .088 for s, j in J)
    for k in range(3):
        r0, r1 = RI + k * T + .006, RI + (k + 1) * T - .006; m = int(math.pi * r0 / .072)
        for i in range(m):
            t0, t1 = math.pi * (i + (k % 2) * .5) / m + .007, math.pi * (i + 1 + (k % 2) * .5) / m - .007
            if t1 > math.pi: continue
            c = ((r0 + r1) / 2 * math.cos((t0 + t1) / 2), Z0 + (r0 + r1) / 2 * math.sin((t0 + t1) / 2)); near(*c) or br[int(q.integers(3))].append([(r * math.cos(t), Z0 + r * math.sin(t)) for r, t in ((r0, t0), (r1, t0), (r1, t1), (r0, t1))])
        for s in (-1, 1): [br[int(q.integers(3))].append(rect(T - .012, .060, s * (r0 + r1) / 2, z)) for z in np.arange(.08 + .036 * (k % 2), Z0 - .03, .072)]
    [B.cut('br', L, .012, B.m(c, rough=.85), .002, par=e, loc=(0, -side * .004, 0), rot=(math.pi / 2, 0, 0)) for L, c in zip(br.values(), ('#b0563a', '#9c4730', '#c06a48'))]
    for s, j in J: h = K.empty('jh', (RI * math.cos(j) * (1 - 2 * s), -side * .012, Z0 + RI * math.sin(j)), e); h.rotation_euler = (0, -j if s == 0 else -(math.pi - j), 0); jar(B, h, k=RO - RI - .025, c='#e08a55')
    M_ = []; gl, dk = B.m('glow', '#fff0cc', 2.4), B.m('#1c0d08', rough=.95)
    for j in JE:
        n = {24: 13, 46: 10, 68: 6}[j]; e_ = math.radians(j)
        for i in range(n): t = math.pi * (i + .5) / n; M_.append((t, e_))
    W_ = lambda t, e_, r: (r * math.cos(e_) * math.cos(t), side * r * math.cos(e_) * math.sin(t), Z0 + r * math.sin(e_))
    def on(name, loops, t, e_, r, m, th=.006): o = B.cut(name, loops, th, m, 0, par=e, loc=W_(t, e_, r)); import mathutils; d = mathutils.Vector((math.cos(e_) * math.cos(t), side * math.cos(e_) * math.sin(t), math.sin(e_))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
    [(on('mo', [circ(.027, 24)], t, e_, RI - .004, dk), on('mr', [circ(.038, 24), circ(.027, 24)], t, e_, RI - .006, B.m('clay', '#c9703f', .7), .012)) for t, e_ in M_]; w = [[(-.036, -.055), (.036, -.055), (.036, .03)] + circ(.036, 12, (0, .03), 0, math.pi)]
    for i in range(12): t = math.pi * (i + .5) / 12; on('wi', w, t, .10, RI - .004, gl); on('wo', w, t, .10, RO + .004, B.m('#2b2320', rough=.4))
    return e, M_, W_
def hall(B, front=True):
    """the whole dome on the bench; put(open): the front half swings away"""
    K = B.K; root = K.empty('hall'); B.turn('fl', [(0, 0), (RO + .05, 0), (RO + .05, .04), (0, .04)], B.m('plaster', '#cdb893'), 100, par=root); B.turn('ca', [(0, .04), (RI - .01, .04), (RI - .01, .052), (0, .052)], B.m('#a5231c', rough=.95), 100, par=root); B.merge('cl', [tube([(x, -math.sqrt(max(0, (RI - .02) ** 2 - x * x)), .053), (x, math.sqrt(max(0, (RI - .02) ** 2 - x * x)), .053)], .0035, 4) for x in np.linspace(-.6, .6, 9)], B.m('#e6c98a', rough=.9), par=root); b_, M_, W_ = shell(B, 1, root); f_ = None
    if front: h = K.empty('hinge', (-RO - .02, 0, 0), root); f_, _, _ = shell(B, -1, h); f_.location = (RO + .02, 0, 0); f_ = h; [B.bar('hi', (-RO - .02, 0, z), (-RO - .02, 0, z + .14), .02, 'brass', par=root) for z in (.12, .48)]
    B.turn('kn', [(0, 0), (.035, 0), (.04, .02), (.018, .05), (.028, .08), (.028, .11), (0, .18)], 'brass', 40, par=root, loc=(0, .02, Z0 + RO - .01)); la = K.empty('la', (0, .10, .40), root); B.merge('lr', [tube(ring(.40, 0), .008, 6), tube(ring(.22, .10), .006, 6)], B.m('brass'), par=la); g = B.m('glow', '#ffc874', 3.4); B.merge('lg', [egg((r * math.cos(t), r * math.sin(t), z - .03), (.018, .018, .026)) for r, z, n in ((.40, 0, 16), (.22, .10, 9)) for t in np.linspace(0, TAU, n + 1)[:-1]], g, par=la); [B.cord([(.40 * math.cos(t), .40 * math.sin(t), 0), (.10 * math.cos(t), .10 * math.sin(t), Z0 + RI - .40 - .02)], .002, 'brass', 5, par=la) for t in np.linspace(.2, TAU + .2, 9)[:-1]]; pl = K.point((0, .05, .46), 13, '#ffcf8c', .20, par=root); K.point((0, .10, .95), 9, '#ffdcae', .2, par=root); return root, f_, M_, W_, la
def stand(B, par=None, loc=(0, 0, 0), k=1.):
    """a low stand with an open book on it"""
    e = B.K.empty('st', loc, par); e.scale = (k,) * 3; B.box('sb', (.16, .09, .10), 'wood', .008, par=e, loc=(0, .02, .05)); t = B.K.empty('t', (0, 0, .115), e); t.rotation_euler = (.55, 0, 0); B.box('sp', (.20, .13, .012), 'wood', .004, par=t); [B.box('bo', (.085, .11, .010), 'paper', .003, par=t, loc=(s * .044, 0, .012), rot=(0, -s * .10, 0)) for s in (-1, 1)]; return e
def ray(p, d, L, seed=0, n=150, lose=0.):
    """the way of a sound through the hall: straight on, and back from dome, wall and floor"""
    p, d = A(p, float).copy(), A(d, float); d /= np.linalg.norm(d); P = [p.copy()]; h = L / n; r = RI - .015
    for i in range(n - 1):
        p = p + d * h; q = p - (0, 0, Z0)
        if p[2] > Z0 and np.linalg.norm(q) > r: k = q / np.linalg.norm(q); d = d - 2 * (d @ k) * k; p = k * r + (0, 0, Z0)
        elif p[2] <= Z0 and math.hypot(p[0], p[1]) > r: k = A((p[0], p[1], 0)) / math.hypot(p[0], p[1]); d = d - 2 * (d @ k) * k; p[:2] = k[:2] * r
        if p[2] < .065: p[2] = .065; d[2] = abs(d[2])
        if p[1] < -.42: p[1] = -.42; d[1] = abs(d[1])
        P.append(p.copy())
    return A(P)
def grow(P, k):
    """the first part of a path (k from 0 to 1), with as many points as the whole"""
    n = len(P); g = np.linspace(0, max(.004, min(1., k)) * (n - 1), n); return np.stack([np.interp(g, np.arange(n), P[:, i]) for i in range(3)], 1)
BL = ('#2f7be0', '#69b0ff', '#1c4fa8')
def thread(B, P, c=0, r=.0095): m = B.K.mat('th%d' % c, BL[c % 3], .4, emit=1.7); return B.cord(P, r, m, 6)
S0 = (0, -.22, .22)
@stage
def st_hall(b, K):  # the dome on the bench: outside, inside, and the sound in it
    B = sr(b, K); root, f, M_, W_, la = hall(B); s = stand(B, root, (0, -.20, .05)); q = np.random.default_rng(11); TH_ = []
    for i in range(14): d = (q.uniform(-.55, .55), q.uniform(.05, .75), 1.) if i > 1 else ((.10, .42, 1.), (-.35, .30, 1.))[i]; P = ray(S0, d, 4.6 if i > 1 else (2.1, 2.3)[i], i); o, put = thread(B, P, i); TH_.append((o, put, P))
    G = []
    for i, (t, e_) in enumerate([m for m in M_ if .5 < m[0] < 2.7][::2][:9]): w = A(W_(t, e_, RI + .02)); P = np.concatenate([np.linspace(S0, w, 120), w + .012 * np.stack([np.cos(np.linspace(0, 9, 30)), 0 * np.linspace(0, 1, 30), np.sin(np.linspace(0, 9, 30))], 1)]); o, put = thread(B, P, i); G.append((o, put, P))
    far = np.concatenate([np.linspace(S0, (.02, .62, .62), 75), np.linspace((.02, .62, .62), (.30, .30, .20), 75)]); o, put = thread(B, far, 1, .008); G.append((o, put, far)); [show_(o, False) for o, _, _ in TH_ + G]; T_ = dict(S=B, root=root, f=f, TH=TH_, G=G, la=la, st=s); T_['base'] = B.rest(); return T_
def openit(T, k): T['f'].rotation_euler = (0, 0, -math.radians(128) * k)
def first(T, t, u, L): openit(T, ease(.15, 1.6, t))
V(360, 'st_hall', orb(-6, 9, 5.3, (-.15, 0, .88)), orb(4, 7, 4.5, (-.05, 0, .92)), (56, 56), 5., step=2, secs=3., f=first)  # 360 a dome opens like a shell: clay jars sit in its wall
def ajar(T, t, u, L): openit(T, 1.); show_(T['f'], False)
V(361, 'st_hall', orb(24, 2, 2.7, (.10, .20, 1.16)), orb(-20, -4, 2.4, (.0, .20, 1.18)), (56, 56), 4., step=3, secs=2., f=ajar)  # 361 row upon row of small round mouths in the dome
V(364, 'st_hall', orb(-10, 1, 3.3, (0, .1, .56)), orb(-2, -7, 2.7, (0, .1, .92)), (56, 50), 4., step=3, secs=3., f=ajar)  # 364 up from the red carpet, past the lamps, into the great dome
def say(T, ks, t, u): ajar(T, t, u, 0); [(show_(o, k > 0), k > 0 and put(grow(P, min(1, k)))) for (o, put, P), k in zip(T['TH'], ks)]
V(365, 'st_hall', orb(-14, 5, 3.6, (0, .1, .74)), orb(-4, 3, 3.3, (0, .1, .76)), (56, 56), 4.5, ex=-.45, step=2, secs=3.5, f=lambda T, t, u, L: say(T, [t / max(1, L - .4)], t, u))  # 365 one blue thread goes up from the reading stand, meets the dome, and comes back
V(366, 'st_hall', orb(10, 4, 3.4, (0, .1, .76)), orb(2, 3, 3.1, (0, .1, .78)), (56, 56), 4.5, ex=-.45, step=2, secs=3.5, f=lambda T, t, u, L: say(T, [1, t / max(1, L - .4), t / L * .45, t / L * .4], t, u))  # 366 the next one crosses it
V(367, 'st_hall', orb(-8, 3, 3.2, (0, .1, .76)), orb(6, 1, 2.9, (0, .1, .80)), (56, 56), 4.5, ex=-.45, step=2, secs=3., f=lambda T, t, u, L: say(T, [1, 1] + [.35 + t / L * .75 - .02 * i for i in range(12)], t, u))  # 367 many threads: a tangle
def quiet(T, t, u, L): ajar(T, t, u, L); [(show_(o, True), put(grow(P, np.clip((t - .10 * i) / 1.5, 0.01, 1)))) for i, (o, put, P) in enumerate(T['G'][:9])]
V(383, 'st_hall', orb(14, 1, 3.0, (0, .15, .92)), orb(4, -2, 2.8, (0, .15, .94)), (56, 56), 4.5, ex=-.45, step=2, secs=3., f=quiet)  # 383 the threads go into the mouths of the jars and stay there
def clean(T, t, u, L): ajar(T, t, u, L); o, put, P = T['G'][-1]; show_(o, True); put(grow(P, ease(.1, 1.9, t)))
V(384, 'st_hall', orb(-12, 6, 3.5, (0, .1, .70)), orb(2, 6, 3.9, (0, .1, .74)), (56, 56), 4.5, ex=-.45, step=2, secs=3.5, f=clean)  # 384 one clean thread crosses the quiet hall
@stage
def st_mosque(b, K):  # the great mosque in Istanbul
    B = sr(b, K, top='marble', c=('#7a3528', '#e3a486')); st = tile(K, 'st', 'white_plaster_02', 1.2, '#f2e8d4', .8, .5); le = B.m('#7f8b95', rough=.42); br = B.m('brass'); dk = B.m('#3a2c26', rough=.5); e = K.empty('mo', (0, .10, 0)); cap = lambda x, y, z, r, k=.72, n=48: B.turn('dm', [(r * 1.04, -.02), (r * 1.04, 0), (r, .005)] + [(r * math.cos(a), r * k * math.sin(a) + .005) for a in np.linspace(.05, math.pi / 2, 18)], le, n, par=e, loc=(x, y, z)); arch = lambda w, h: [[(-w, -h), (w, -h), (w, h * .4)] + circ(w, 10, (0, h * .4), 0, math.pi)]
    B.box('b0', (1.90, 1.55, .06), st, .01, par=e, loc=(0, 0, .03)); B.box('b1', (1.06, .98, .40), st, .01, par=e, loc=(0, .10, .26)); B.box('b2', (.80, .74, .16), st, .01, par=e, loc=(0, .10, .54)); B.turn('dr', [(0, 0), (.355, 0), (.355, .12), (.37, .13), (0, .13)], st, 64, par=e, loc=(0, .10, .62)); cap(0, .10, .75, .350, .86, 80); [cap(0, .10 + s * .34, .60, .27, .75) for s in (-1, 1)]; [cap(s * .43, y, .47, .115) for s in (-1, 1) for y in (-.26, -.02, .22, .46)]; [cap(x, -.30, .47, .085) for x in (-.26, 0, .26)]; B.box('cy', (1.06, .46, .22), st, .008, par=e, loc=(0, -.56, .17)); [cap(x, -.72, .28, .060, .8, 32) for x in np.linspace(-.46, .46, 8)]; [cap(s * .46, y, .28, .060, .8, 32) for s in (-1, 1) for y in (-.40, -.56)]
    [B.cut('dw', arch(.016, .036), .01, dk, 0, par=e, loc=(.358 * math.sin(a), .10 - .358 * math.cos(a), .69), rot=(math.pi / 2, 0, a)) for a in np.linspace(-1.5, 1.5, 15)]; [B.cut('dw', arch(.030, .055), .01, dk, 0, par=e, loc=(x, -.395, .30 + .06), rot=(math.pi / 2, 0, 0)) for x in np.linspace(-.42, .42, 7)]; [B.cut('dw', arch(.035, .060), .01, dk, 0, par=e, loc=(x, -.796, .15), rot=(math.pi / 2, 0, 0)) for x in np.linspace(-.44, .44, 9)]; B.turn('fi', [(.0, 0), (.022, .01), (.010, .05), (.018, .07), (.0, .13)], br, 24, par=e, loc=(0, .10, 1.05))
    for x, y, h in ((-.60, -.80, 1.15), (.60, -.80, 1.15), (-.60, -.28, 1.50), (.60, -.28, 1.50)): B.turn('mi', [(0, 0), (.052, 0), (.052, .22), (.036, .27), (.034, h * .60), (.056, h * .62), (.056, h * .65), (.031, h * .65), (.029, h * .80), (.050, h * .82), (.050, h * .85), (.026, h * .85), (.026, h * .95), (.034, h * .96), (0, h * .96 + .24)], st, 32, par=e, loc=(x, y, .04)); B.turn('mc', [(.036, 0), (.022, .10), (.008, .20), (.004, .26), (0, .28)], le, 32, par=e, loc=(x, y, .04 + h * .955))
    [B.bush('tr', (x, y, .16), (.09, .09, .13), B.m('#4c6a36', rough=.8), 220, .04, i) for i, (x, y) in enumerate(((-1.08, -.45), (1.08, -.40), (-1.12, .10), (1.12, .20), (-1.0, .60), (1.0, .65)))]; sw = K.area((-2.4, -2.6, 2.6), (0, 0, .5), .6, 120, '#ffd9a0'); sw.visible_camera = False; T_ = dict(S=B, sw=sw); T_['base'] = B.rest(); return T_
def sweep(T, t, u, L): T['sw'].location = (-3.2 + 5.2 * u, -2.6, 2.4); [setattr(T['S'].L[k].data, 'energy', T['S'].L[k].data.energy * .75) for k in ('key', 'rim')]
V(362, 'st_mosque', orb(-34, 16, 4.9, (0, 0, .66)), orb(-20, 13, 4.3, (0, 0, .70)), (56, 57), 5., step=4, secs=2.5)  # 362 a great mosque in Istanbul
V(363, 'st_mosque', orb(20, 11, 3.5, (0, 0, .84)), orb(6, 13, 3.1, (0, 0, .88)), (56, 57), 4.5, step=4, secs=2.5, f=sweep)  # 363 closer: the light of a day goes over its domes
def nargile(B, par=None, loc=(0, 0, 0), k=1.):
    """a water pipe: glass with water, a brass neck, a clay bowl, a long hose"""
    K = B.K; e = K.empty('na', loc, par); e.scale = (k,) * 3; gl = K.mat('ng', '#e4f6f6', .02, Transmission_Weight=1., IOR=1.10); B.turn('g', [(0, 0), (.14, 0), (.19, .05), (.215, .14), (.19, .26), (.10, .36), (.062, .42), (.070, .46), (.062, .46), (.054, .42), (.092, .355), (.180, .26), (.205, .14), (.180, .055), (.13, .012), (0, .012)], gl, 80, par=e); B.turn('w', [(0, .016), (.128, .016), (.178, .058), (.200, .14), (.182, .235), (0, .235)], K.mat('nw', '#5fb8d8', .05, Transmission_Weight=.85, IOR=1.33), 70, par=e); br = B.m('brass'); B.turn('n', [(.0, .10), (.013, .10), (.013, .40), (.080, .44), (.080, .47), (.035, .50), (.026, .56), (.046, .60), (.026, .64), (.022, .80), (.044, .84), (.030, .88), (.030, .92), (0, .92)], br, 60, par=e); B.turn('c', [(0, .92), (.030, .92), (.070, .98), (.090, 1.04), (.082, 1.045), (.062, .99), (0, .985)], B.m('clay', '#a8522f', .7), 50, par=e); B.turn('co', [(0, 1.0), (.066, 1.0), (.058, 1.045), (0, 1.055)], B.m('#1a1412', rough=.9), 30, par=e); x = np.linspace(0, 1, 60); P = np.stack([.04 + .42 * np.sin(x * 2.6) + .10 * x, -.03 - .34 * x - .06 * np.sin(x * 6), .54 + .10 * np.sin(x * 3.1) - .52 * x ** 1.5], 1); P[:, 2] = np.maximum(P[:, 2], .02); B.cord(P, .016, B.m('#8c1f2a', rough=.7), 10, par=e); B.bar('mp', P[-1], P[-1] + (.12, -.05, .02), .014, br, par=e); return e
def bubbles(B, n=26): return B.drops(n, .013, B.K.mat('bu', '#f4ffff', .02, Transmission_Weight=.9, IOR=1.0, emit=.15), 2)
def bub(put, t, o, k=1., n=26, on=1.): i = np.arange(n); q = np.random.default_rng(2).uniform(-1, 1, (n, 3)); s = np.mod(t * (.9 + .3 * q[:, 2]) + i / n, 1.); P = np.stack([o[0] + k * (.010 + .10 * q[:, 0] * s + .012 * np.sin(s * 14 + i)), o[1] + k * (.09 * q[:, 1] * s - .02), o[2] + k * (.10 + .135 * s)], 1); put(P, k * on * (.5 + .7 * np.abs(q[:, 1])) * np.sin(np.pi * np.clip(s * 1.02, 0, 1)) ** .4)
@stage
def st_tale(b, K):  # the story: scaffolding under the new dome, a cushion, a water pipe
    B = sr(b, K, power=.7); root, f, M_, W_, la = hall(B, False); show_(la, False); w = B.m('wood'); X, Y, Z = (-.50, -.17, .17, .50), (.18, .46), (.34, .62, .90); [B.bar('po', (x, y, .05), (x * .98, y, 1.08), .012, w) for x in X for y in Y]; [B.bar('pb', (-.56, y, z), (.56, y, z), .010, w) for y in Y for z in Z]; [B.box('pl', (1.06, .10, .016), 'wood', .003, loc=(0, y, z + .018)) for z in Z for y in (.25, .37)]; [B.bar('ld', (.33 + s, .10, .05), (.33 + s, .20, .66), .008, w) for s in (-.045, .045)]; [B.bar('lr', (.285, .10 + .10 * z, .05 + .61 * z), (.375, .10 + .10 * z, .05 + .61 * z), .006, w) for z in np.linspace(.1, .92, 9)]
    cu = K.empty('cu', (-.22, -.24, .055)); V_, F_ = FK.ico(4); Q = np.sign(V_) * np.abs(V_) ** .45; B.merge('cs', [(Q * (.19, .16, .055) * (1 + .0 * V_[:, :1]) + (0, 0, .05), F_)], B.m('#1f5a66', rough=.85), par=cu); B.cord([(.185 * c, .155 * s, .05) for c, s in [(np.sign(math.cos(a)) * abs(math.cos(a)) ** .45, np.sign(math.sin(a)) * abs(math.sin(a)) ** .45) for a in np.linspace(0, TAU, 80)]], .007, 'gold', par=cu); na = nargile(B, loc=(.16, -.28, .053), k=.48); pu = bubbles(B); m = K.mat('ri', '#69b0ff', .4, emit=1.2); R_ = [B.merge('ri', [tube(ring(1., 0, 70), .010, 6)], m) for i in range(5)]; [show_(r, False) for r in R_]; T_ = dict(S=B, na=na, pu=pu, R=R_, cu=cu); T_['base'] = B.rest(); return T_
NA = (.16, -.28, .053)
V(368, 'st_tale', orb(-22, 7, 4.4, (0, .05, .74)), orb(-10, 6, 3.7, (0, .05, .72)), (56, 56), 4.5, step=3, secs=3., f=lambda T, t, u, L: bub(T['pu'], t, NA, .48))  # 368 the new dome, still full of scaffolding
V(369, 'st_tale', orb(18, 9, 2.9, (-.02, -.1, .42)), orb(8, 10, 2.4, (-.02, -.15, .34)), (56, 56), 4., step=3, secs=3., f=lambda T, t, u, L: bub(T['pu'], t, NA, .48))  # 369 under it an empty cushion
V(370, 'st_tale', orb(-20, 12, 1.9, (.08, -.25, .30)), orb(-6, 11, 1.5, (.14, -.27, .30)), (56, 56), 4., step=2, secs=3., f=lambda T, t, u, L: bub(T['pu'], t, NA, .48))  # 370 and a water pipe
V(371, 'st_tale', orb(16, 6, 1.0, (.17, -.28, .20)), orb(4, 5, .82, (.17, -.28, .17)), (56, 56), 4., step=1, secs=3., f=lambda T, t, u, L: bub(T['pu'], t * 1.3, NA, .48))  # 371 bubbles rise in the water
def rings(T, t, u, L):
    bub(T['pu'], t * 1.3, NA, .48)
    for i, r in enumerate(T['R']): s = (t * .55 + i / 5) % 1.; show_(r, .03 < s < .97); k = .10 + .58 * s; r.location = (.16 * (1 - s), -.28 * (1 - s), .20 + .95 * s); k = min(k, math.sqrt(max(.01, (RI - .03) ** 2 - max(0, r.location.z - Z0) ** 2))) if r.location.z > Z0 else k; r.scale = (k, k, 1)
V(372, 'st_tale', orb(-16, 5, 3.6, (0, 0, .70)), orb(-4, 4, 3.3, (0, 0, .74)), (56, 56), 4.5, step=2, secs=3., f=rings)  # 372 the sound of the bubbles goes up into the dome, ring after ring
def flatpipe(B, par=None, loc=(0, 0, 0), k=1.): e = B.K.empty('fp', loc, par); e.scale = (k,) * 3; o = [(0, 0), (.30, 0), (.42, .12), (.40, .34), (.26, .52), (.24, .66), (.31, .72), (.28, .84), (.12, 1.18), (.12, 1.56), (.26, 1.62), (.30, 1.86), (0, 1.92)]; B.cut('fc', [[(x * .62 + (.0), z * .62) for x, z in o] + [(-x * .62, z * .62) for x, z in o[::-1][1:-1]]], .012, B.m('paper'), 0, par=e, rot=(math.pi / 2, 0, 0)); i = B.pic('fi', .70, 1.18, B.img('p-pipe', on='#f1e2c0', ink='#7a2a1e'), par=e, loc=(0, -.010, .595), rot=(math.pi / 2, 0, 0)); return e
@stage
def st_card(b, K):  # the pipe is only made of card
    B = sr(b, K); e = K.empty('cf', (0, .10, .01)); cd = B.box('cd', (.74, .012, 1.22), 'paper', .004, par=e, loc=(0, 0, .62)); B.pic('ci', .72, 1.20, B.img('p-pipe', on='#f1e2c0', ink='#7a2a1e'), par=e, loc=(0, -.0085, .62), rot=(math.pi / 2, 0, 0)); bk = K.empty('bk', (0, 0, 0)); B.open_(.86, 1.10, .11, 'p-ruled', 'p-ruled', '#2f5a52', par=bk); show_(bk, False); T_ = dict(S=B, e=e, bk=bk); T_['base'] = B.rest(); return T_
def flop(T, t, u, L): s = max(0., t - 1.0); a = min(math.pi / 2 - .01, .9 * s * s * 1.9 + .05 * s); T['e'].rotation_euler = (a + (.05 * abs(math.sin((s - .95) * 9)) * -math.exp(-(s - .95) * 5) if s > .95 else 0), 0, .0)
V(373, 'st_card', orb(-22, 12, 4.4, (0, 0, .60)), orb(-8, 16, 3.9, (0, -.10, .46)), (56, 57), 4., step=1, secs=3.5, f=flop)  # 373 the pipe is only a picture on card; it falls flat
def pop(T, t, u, L): show_(T['bk'], True); T['e'].location = (0, .02, .15); T['e'].scale = (.80,) * 3; T['e'].rotation_euler = (math.radians(88) * (1 - ease(.1, 1.1, t)) * 1., 0, 0)
V(382, 'st_card', orb(18, 20, 4.4, (0, 0, .52)), orb(4, 18, 3.9, (0, 0, .54)), (56, 57), 4., step=2, secs=2.5, f=pop)  # 382 it stands up again, between the pages of a book of tales
@stage
def st_years(b, K):  # wooden tiles with years
    B = sr(b, K, top='oak'); Y = []
    for i, y in enumerate(('1557', '1588', '1600')): e = K.empty('y', ((i - 1) * 1.02, .06 * abs(i - 1) * -1 + .06, 0)); e.rotation_euler = (0, 0, -(i - 1) * .22); h = K.empty('h', (0, 0, .03), e); B.box('yb', (.90, .10, .62), 'wood', .02, par=h, loc=(0, 0, .31)); B.text(y, .30, 'gold', .035, par=h, loc=(0, -.062, .20), bevel=.004); Y.append((e, h))
    lf = K.empty('lf'); m = B.m('#7a4a22', rough=.85); [B.leaf_('tl', .62, .30, m, par=lf, rot=(0, 0, 0), bend=.10, n=20), B.bar('ts', (-.14, 0, 0), (.05, 0, .004), .010, m, par=lf), B.cord([(x * .60, 0, .62 * .10 * math.sin(x * 2.2) + .005) for x in np.linspace(0, 1, 16)], .006, B.m('#5c3516', rough=.9), par=lf)]; cn = K.empty('cn', (-.02, -.48, 0)); B.dish('cd', .17, .05, 'brass', par=cn); B.turn('cw', [(0, 0), (.055, 0), (.055, .30), (.040, .32), (0, .305)], B.m('#f3e8cc', rough=.45), 40, par=cn, loc=(0, 0, .03)); B.bar('wk', (0, 0, .33), (.006, 0, .375), .005, B.m('#1a1412'), par=cn); fl = K.flame('fl', loc=(.004, 0, .36), par=cn); fl.scale = (3.,) * 3; pt = K.point((0, 0, .46), 12, '#ffb45e', .03, par=cn); sm = B.steam(.16, .75, loc=(0, -.48, .40), k=.6, col='#d8d0c8'); T_ = dict(S=B, Y=Y, lf=lf, cn=cn, fl=fl, pt=pt, sm=sm); T_['base'] = B.rest(); return T_
def years(T, t, u, L):
    show_(T['cn'], False); T['sm'](t); [setattr(o, 'hide_render', True) for o in T['S'].D.objects if o.name.startswith('steam')]
    for i, (e, h) in enumerate(T['Y']): k = ease(.05 + .55 * i, .60 + .55 * i, t); h.rotation_euler = (-math.radians(92) * (1 - k) + .04 * math.sin((t - .6 - .55 * i) * 12) * math.exp(-max(0, t - .6 - .55 * i) * 4) * (k >= 1), 0, 0)
    s = max(0, t - 1.6); z = max(.03, 1.9 - 1.05 * s); T['lf'].location = (.92 + .16 * math.sin(s * 3) * min(1, z), -.52, z); T['lf'].rotation_euler = (.5 * math.sin(s * 3 + 1) * min(1, z * 2 - .06), .4 * math.sin(s * 3) * min(1, z * 2 - .06), 2.6 + .4 * min(s, 1.8)); show_(T['lf'], t > 1.6)
V(374, 'st_years', orb(-18, 14, 5.6, (0, 0, .44)), orb(-4, 16, 5.2, (.02, -.05, .42)), (56, 57), 5., step=2, secs=4., f=years)  # 374 the years stand up: 1557, 1588, 1600; a dry leaf lands
def out(T, t, u, L): show_(T['lf'], False); on = t < .7; show_(T['fl'], on); T['pt'].data.energy = 12 * on * (.9 + .1 * math.sin(t * 17)); T['sm'](t); [setattr(o, 'hide_render', on) for o in T['S'].D.objects if o.name.startswith('steam')]; [setattr(l.data, 'energy', l.data.energy * (.55 - .15 * ease(.7, 1.4, t))) for l in T['S'].L.values()]
V(375, 'st_years', orb(14, 12, 3.4, (0, -.10, .42)), orb(4, 13, 3.0, (0, -.15, .42)), (56, 57), 4., step=2, secs=2.5, f=out)  # 375 in front of 1588 a candle goes out
@stage
def st_jar(b, K):  # the jar cut open, in the wall it was built into
    B = sr(b, K); w = K.empty('wa', (-.42, .20, .0)); k = 1.06; j, rad = jar(B, w, loc=(0, 0, .56), k=k, c='#c06a3f', half=True); x = np.linspace(0, 1, 60); up = [(v * k, .56 + (rad(v) + .004) * k) for v in x]; dn = [(v * k, .56 - (rad(v) + .004) * k) for v in x[::-1]]; pl, br = B.m('plaster', '#eadcc0'), B.m('#a9523a', rough=.85); gap = lambda x0, x1, z: max(rad(np.clip(v / k, 0, 1)) * k if 0 <= v / k <= 1 else 0 for v in np.linspace(x0, x1, 9)) + .014
    B.cut('sl', [[(0, 0), (1.24, 0), (1.24, 1.12), (0, 1.12)], up + dn], .42, pl, 0, par=w, loc=(0, .21, 0), rot=(math.pi / 2, 0, 0)); L_ = {0: [], 1: []}; q = np.random.default_rng(5)
    for r in range(11):
        z0, z1 = .02 + .099 * r, .02 + .099 * r + .083
        for c in range(-1, 6):
            x0 = max(.05, .05 + .235 * c + .117 * (r % 2)); x1 = min(1.225, .05 + .235 * (c + 1) + .117 * (r % 2) - .016)
            if x1 - x0 < .04: continue
            for s in np.linspace(x0, x1, 9)[:-1]:  # a brick next to the jar is cut to its shape
                pass
            g = gap(x0, x1, 0); m_ = min(abs(z0 - .56), abs(z1 - .56)) if (z0 - .56) * (z1 - .56) > 0 else 0
            if m_ > g: L_[int(q.integers(2))].append(rect(x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2))
    [B.cut('bk', v, .02, B.m(c, rough=.85), .003, par=w, loc=(0, -.004, 0), rot=(math.pi / 2, 0, 0)) for v, c in zip(L_.values(), ('#b0563a', '#9c4730'))]; TH_ = []; q = np.random.default_rng(6)
    for i in range(11):
        z = (.56, .60, .52)[i] if i < 3 else q.uniform(.06, 1.06); y = -.10 + .05 * (i % 3)
        if i < 3: s = np.linspace(0, 1, 90); a = np.linspace(0, 15 + 3 * i, 90); r_ = .20 * np.minimum(1, s * 3) * (1 - .55 * s); P = np.concatenate([np.linspace((-.85, -.12, z + .20 * (i - 1)), (.02, -.02, .56 + .02 * (i - 1)), 60), np.stack([.02 + .60 * np.minimum(1, s * 1.6) + r_ * .8 * np.cos(a), -.02 + 0 * a, .56 + r_ * np.sin(a)], 1)])
        else: P = np.concatenate([np.linspace((-.95, y - .1, z + q.uniform(-.2, .2)), (-.012, y, z), 75), np.linspace((-.012, y, z), (-.95, y - .15, z + q.uniform(-.35, .35)), 75)])
        P[:, 2] = np.maximum(P[:, 2], .0); o, put = B.cord(P, .0085, K.mat('th%d' % (i % 3), BL[i % 3], .4, emit=.5), 6, par=w); TH_.append((o, put, P))
    T_ = dict(S=B, TH=TH_, w=w); T_['base'] = B.rest(); return T_
def go_in(T, t, u, L): [put(grow(P, (np.clip((t - .12 * i) / 2.2, .01, .55) if i < 3 else np.clip((t - .10 * i) / 1.7, .01, 1)))) for i, (o, put, P) in enumerate(T['TH'])]
V(379, 'st_jar', orb(-22, 6, 4.5, (-.10, .1, .66)), orb(-8, 5, 4.0, (0, .1, .66)), (56, 57), 4.5, step=2, secs=4., f=go_in)  # 379 a jar cut open in its wall: most threads bounce off, a few slip through the small hole
def stay(T, t, u, L): [(show_(o, i < 3), put(grow(P, .55 + .45 * ease(-.4, 1.8, t - .1 * i)) if i < 3 else P)) for i, (o, put, P) in enumerate(T['TH'])]
V(380, 'st_jar', orb(-6, 4, 2.9, (.10, .1, .66)), orb(6, 4, 2.5, (.16, .1, .66)), (56, 57), 4., step=2, secs=2.5, f=stay)  # 380 inside they turn and turn, and stay
@stage
def st_work(b, K):  # what the workers found: jars, a trowel; and today: a screen
    B = sr(b, K, top='oak'); J = []; [J.append(K.empty('jj', p)) for p in ((-.42, .10, 0), (.40, .34, 0), (-.02, .62, 0))]
    for e, k, c in zip(J, (.92, .80, .74), ('#c06a3f', '#b0563a', '#c97b4e')): h = K.empty('h', (0, 0, k), e); h.rotation_euler = (0, math.pi / 2, 0); jar(B, h, k=k, c=c); B.turn('rg', [(.21 * k, 0), (.26 * k, 0), (.26 * k, .05), (.21 * k, .05)], 'wood', 60, par=e)
    tr = K.empty('tr', (.34, -.44, .02)); tr.rotation_euler = (0, 0, .5); B.cut('tb', [[(0, -.36), (.13, -.02), (.09, .04), (-.09, .04), (-.13, -.02)]], .010, 'steel', .003, par=tr, loc=(0, 0, .02)); B.cord([(0, .02, .025), (0, .08, .06), (0, .12, .10), (0, .18, .10)], .012, 'steel', par=tr); B.bar('th', (0, .17, .10), (0, .42, .10), .030, 'wood', par=tr); mo = B.merge('mt', [egg((.02 * i, -.20 + .03 * i, .035 + .004 * i), (.075 - .008 * i, .085 - .010 * i, .022)) for i in range(5)], B.m('plaster', '#d9ccb0'), par=tr)
    bp = K.empty('bp', (-.55, -.56, 0)); [B.box('bz', (.24, .115, .075), B.m(c, rough=.85), .008, par=bp, loc=l, rot=(0, 0, r)) for c, l, r in (('#b0563a', (0, 0, .038), .1), ('#9c4730', (.02, .01, .115), -.25), ('#c06a48', (.30, .05, .038), .7))]
    sc = K.empty('sc', (.34, -.30, 0)); sc.rotation_euler = (0, 0, -.12); f = K.empty('f', (0, 0, .06), sc); f.rotation_euler = (math.radians(72), 0, 0); B.box('sb', (1.10, .72, .03), 'dark', .02, par=f, loc=(0, .36, 0)); B.pic('sp', 1.04, .66, B.img('s-wave', on='#0d2036', ink='#8fd0ff', emit=1.3, rough=.3), par=f, loc=(0, .36, .017)); B.box('sf', (.42, .36, .02), 'dark', .008, par=sc, loc=(0, .16, .01)); B.bar('sn', (0, .22, .02), (0, .14, .34), .02, 'steel', par=sc); mi = K.empty('mi', (-.42, .10, 0)); B.cord([(0, -.02, .80), (0, -.02, 1.02), (.10, -.10, 1.12), (.50, -.34, .90), (.62, -.20, .30), (.66, -.10, .02)], .007, B.m('#15181c', rough=.6), par=mi); B.turn('mc', [(0, 0), (.022, .01), (.026, .06), (.018, .10), (0, .10)], 'steel', 30, par=mi, loc=(0, -.02, .74)); [show_(x, False) for x in (sc, mi)]; T_ = dict(S=B, J=J, sc=sc, mi=mi, tr=tr, bp=bp); T_['base'] = B.rest(); return T_
V(376, 'st_work', orb(-24, 18, 4.4, (0, .10, .42)), orb(-10, 17, 3.8, (0, .08, .42)), (56, 57), 4.5, step=5, secs=3.)  # 376 old clay jars on the bench, a trowel and bricks
def measure(T, t, u, L): [show_(x, False) for x in (T['tr'], T['bp'], T['J'][1], T['J'][2])]; [show_(x, True) for x in (T['sc'], T['mi'])]
V(381, 'st_work', orb(-14, 11, 4.5, (.02, 0, .56)), orb(0, 10, 4.0, (.04, 0, .54)), (56, 57), 4.5, step=5, secs=3., f=measure)  # 381 a jar with a microphone in it, a screen with a question mark
@stage
def st_repair(b, K):  # the hole in the dome, from outside, and what is in it
    B = sr(b, K, top='slate'); q = np.random.default_rng(8); R_ = 2.2; cz = -1.35; br = {0: [], 1: [], 2: []}; V_ = lambda a, e, r: (r * math.sin(a) * math.cos(e), -r * math.cos(a) * math.cos(e) * .0 + -r * math.cos(e) * math.cos(a), cz + r * math.sin(e))
    P = []; hole = lambda a, e: (a / .27) ** 2 + ((e - .80) / .20) ** 2 < 1.
    def bk(a, e, w, h, r0, r1): c = [V_(a + s * w, e + t * h, r) for r in (r0, r1) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return (A(c), np.array([(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]))
    for i, e in enumerate(np.arange(.62, 1.42, .042)):
        w = .058 / max(.2, math.cos(e))
        for a in np.arange(-1.2, 1.2, 2 * w + .010 / max(.2, math.cos(e))): a += w * (i % 2); hole(a, e) or br[int(q.integers(3))].append(bk(a, e, w, .0185, R_ - .16, R_ + q.uniform(-.006, .006)))
    [B.merge('rb', L, B.m(c, rough=.88), smooth=False) for L, c in zip(br.values(), ('#b0563a', '#9c4730', '#c06a48'))]; U, W = np.meshgrid(np.linspace(-1.25, 1.25, 50), np.linspace(.58, 1.5, 40)); K.grid('mo', (R_ - .02) * np.sin(U) * np.cos(W), -(R_ - .02) * np.cos(U) * np.cos(W), cz + (R_ - .02) * np.sin(W), B.m('plaster', '#d9c9a8')).hide_render = True; bd = K.grid('bd', (R_ - .17) * np.sin(U) * np.cos(W), -(R_ - .17) * np.cos(U) * np.cos(W), cz + (R_ - .17) * np.sin(W), B.m('plaster', '#cbb994')); import mathutils
    for a, e in ((-.17, .76), (.0, .74), (.17, .76), (-.10, .87), (.09, .87)): h = K.empty('jh', V_(a, e, R_ - .20)); d = A(V_(a, e, 1.)) - (0, 0, cz); h.rotation_euler = mathutils.Vector(tuple(d)).to_track_quat('X', 'Z').to_euler(); jar(B, h, k=.27, c=('#8a5a3c', '#7a4a30', '#936241')[int(100 * abs(a)) % 3]); B.turn('ft', [(.040, .270), (.052, .270), (.052, .276), (.040, .276)], B.m('clay', '#5e3a26', .8), 40, par=h, rot=(0, math.pi / 2, 0))
    tr = K.empty('tr', (.62, -1.30, .62)); la = K.point((-.5, -1.9, 1.3), 26, '#ffd9a0', .15); lf = K.empty('lf'); T_ = dict(S=B); T_['base'] = B.rest(); return T_
V(377, 'st_repair', orb(-16, 38, 2.9, (0, -1.45, .16)), orb(-4, 42, 2.3, (0, -1.47, .20)), (56, 57), 4., step=5, secs=2.5)  # 377 a hole in the skin of the dome: jar beside jar between the bricks
@stage
def st_theatre(b, K):  # a Roman theatre with jars between the seats
    B = sr(b, K, top='sand'); st = tile(K, 'mb', 'white_plaster_02', 1.2, '#e6d8bd', .75, .5); e = K.empty('t', (0, -.42, 0)); arc = lambda r0, r1, a=0.: circ(r1, 60, (0, 0), a, math.pi - a) + circ(r0, 60, (0, 0), a, math.pi - a)[::-1]; n = 9
    for i in range(n): z = .075 * (i + 1) + (.10 if i > 4 else 0); B.cut('se', [arc(.42 + .095 * i, .42 + .095 * (i + 1) + (.0 if i < n - 1 else .06))], z, st, .006, par=e, loc=(0, 0, z / 2))
    dk = B.m('#4a3524', rough=.9)
    for a in np.linspace(.22, math.pi - .22, 9): h = K.empty('n', (.905 * math.cos(a), .905 * math.sin(a), .375 + .055), e); h.rotation_euler = (0, 0, a); B.box('nd', (.02, .15, .115), dk, 0, par=h, loc=(-.012, 0, .0)); jj = K.empty('jj', (-.055, 0, .0), h); jar(B, jj, k=.13, c='#c97b4e')
    for a in np.linspace(.0, math.pi, 7)[1:-1]: [B.box('sp', (.05, .085, .0375), st, .003, par=e, loc=((.42 + .095 * (i + .22)) * math.cos(a), (.42 + .095 * (i + .22)) * math.sin(a), .075 * i + .019 + (.10 if i > 5 else 0)), rot=(0, 0, a)) for i in range(1, n) if i != 5]
    B.cut('or', [circ(.41, 60, (0, 0), 0, math.pi)], .02, B.m('#c9a878', rough=.6), .004, par=e, loc=(0, 0, .01)); B.box('sg', (1.5, .22, .09), st, .008, par=e, loc=(0, -.16, .045)); [B.turn('co', [(0, 0), (.045, 0), (.045, .02), (.032, .035), (.026, .46), (.042, .49), (.042, .51), (0, .51)], st, 32, par=e, loc=(x, -.20, .09)) for x in (-.66, -.44, .44, .66)]; T_ = dict(S=B); T_['base'] = B.rest(); return T_
V(378, 'st_theatre', orb(-26, 30, 4.8, (0, .10, .36)), orb(-8, 27, 4.0, (0, .12, .38)), (56, 57), 4.5, step=4, secs=4.)  # 378 a Roman theatre; clay jars stand between its seats
