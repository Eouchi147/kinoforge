"""Close things of The Wells of Badr: the well where the caravan's leader looks for tracks, what the camels left there and the date stones inside it, a few dates on a piece of leather, dates that fall on the sand, ropes that lie loose, bread and dates beside a fire.
Nobody is shown, no hand, no shadow of anybody; nothing stands for the man with the dates or for the prisoners."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
BW = stage.load('b_wells', 'badr_wells/blender.py'); B = BW.B; SHOTS = stage.shots('badr', 'near'); SETTINGS = dict(BW.SETTINGS, samples=36, max_bounces=5); mix, S_ = stage.mix, stage.soft; G = B.ground
MORN = dict(sun=(-.80, .42), high=.36, power=8.5, warm=(1., .76, .52), sky=(.15, .32, .62), low=(.98, .76, .52), mid=(.62, .62, .66)); DAY = dict(sun=(.66, .52), high=.52, power=9., warm=(1., .82, .60), sky=(.15, .34, .70), low=(.98, .80, .58), mid=(.60, .66, .72)); SOFT = dict(DAY, sun=(.74, .40), high=.36, warm=(1., .72, .46))
A1 = dict(col=(.96, .76, .54), far=420., most=.80, power=.95); LIGHT = {'well': (MORN, A1, .25, 0), 'dung': (dict(MORN, sun=(-.30, .94), high=.50), A1, .25, 0), 'stones': (dict(MORN, sun=(-.30, .94), high=.60), A1, .30, 0), 'palm': (dict(SOFT, power=9.), A1, .15, 8), 'palm2': (SOFT, A1, .30, 8), 'hold': (SOFT, A1, .30, 8), 'fall': (SOFT, A1, .30, 8), 'ropes': (dict(BW.LATE, sun=(-.88, .30), high=.24), BW.AIRL, .35, 26), 'bread': (BW.NIGHT, BW.AIRN, 1.25, 105), 'bread2': (BW.NIGHT, BW.AIRN, 1.65, 105)}
SPOT = {'dung': (1.95, 2.35), 'palm': (-3.4, -3.2), 'fall': (-5.6, -4.4), 'ropes': (1.0, -4.2), 'bread': (4.75, 9.05)}; FIRE = (4.6, 10.4)
def build(bpy, ctx):
    st = BW.build(bpy, ctx); K, T, cv = st['K'], st['T'], st['cv']; import cast, wear, things as I; g = np.random.default_rng(8); near = lambda o, p, r: math.dist(o.location[:2], p) < r
    kind = lambda o: o.name.split('.')[0]
    for o in list(bpy.data.objects):  # room for the close things
        if kind(o) in ('stone', 'bush', 'goods') and any(near(o, p, .95) for p in SPOT.values()): bpy.data.objects.remove(o)
    st['camp'] = [o for o in bpy.data.objects if kind(o) in ('goods', 'pot', 'hearth', 'rest')] + [a['o'] for a in st['C'].actors[3:]] + [o for o in bpy.data.objects if o.type == 'MESH' and any(m and m.name.startswith(('smoke', 'fire', 'flame')) for m in o.data.materials)]
    x = cast.Net('dung', .95); r = x.rest(); x.l(x.ramp(x.noise(r, 60, 6), [(.32, (.060, .042, .022)), (.55, (.135, .098, .050)), (.75, (.24, .18, .095))]), x.p.inputs['Base Color']); x.l(x.bump(x.noise(r, 260, 6), .0022), x.p.inputs['Normal']); T._t['dung'] = x.m
    x = cast.Net('dungin', .98); r = x.rest(); x.l(x.ramp(x.noise(r, 190, 6), [(.30, (.13, .085, .036)), (.52, (.30, .205, .095)), (.74, (.50, .37, .19))]), x.p.inputs['Base Color']); x.l(x.bump(x.noise(r, 330, 6), .0040), x.p.inputs['Normal']); T._t['dungin'] = x.m
    x = cast.Net('datestone', .42); r = x.rest(); x.l(x.ramp(x.noise(r, 240, 4), [(.3, (.21, .105, .042)), (.7, (.36, .20, .090))]), x.p.inputs['Base Color']); x.l(x.bump(x.noise(r, 420, 4), .0008), x.p.inputs['Normal']); T._t['datestone'] = x.m
    def patch(name, p, half, seed, amp=.010, res=300):  # a fine piece of sand under the close things
        U = np.linspace(-half, half, res); X, Y = np.meshgrid(U + p[0], U + p[1]); R_ = np.maximum(abs(X - p[0]), abs(Y - p[1])) / half; e = np.clip((1 - R_) / .30, 0, 1); e = e * e * (3 - 2 * e); n = T.nz(X * 2.6 + seed, Y * 2.6, 4) * amp + T.nz(X * 9, Y * 9 + seed, 5) * amp * .38 + T.nz(X * 34, Y * 34 + seed, 4) * amp * .12; Z = B._g(X, Y) - .03 + e * (.045 + n); o = K.grid(name, X, Y, Z, cv.sand()); a = o.data.attributes.new('trail', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(X.size, .55, np.float32)); q = K.empty('q', (0, 0, 0)); return lambda x, y: float(Z[int(np.clip(round((y - p[1] + half) / (2 * half) * (res - 1)), 0, res - 1)), int(np.clip(round((x - p[0] + half) / (2 * half) * (res - 1)), 0, res - 1))])
    F = st['F'] = {k: patch('p_' + k, p, dict(dung=.9, fall=.9).get(k, 1.1), i * 7) for i, (k, p) in enumerate(SPOT.items()) if k != 'bread'}; st['g'] = {}
    def grp(name, P): st['g'][name] = [T.put(P, name)]
    def pebbles(k, n, r0, r1, s0=.004, s1=.018):
        p = SPOT[k]; o = []
        for i in range(n): a, q = g.uniform(0, 6.28), g.uniform(r0, r1); s = s0 + (s1 - s0) * g.random() ** 3; x, y = p[0] + q * math.cos(a), p[1] + q * math.sin(a); o.append(wear.sack((x, y, F[k](x, y) + s * .2), (s * 2, s * 1.5, s * 1.2), ['stones', 'house2'][i % 2], i, sag=0, n=7, m=9, e=.75))
        return o
    # what the camels left beside the well; one of them broken in two, with the stones of dates in it
    px, py = SPOT['dung']; f = F['dung']; D = []
    ball = lambda a, b, h, i, k=1.: T.moved([wear.sack((0, 0, 0), (.046 * k, .030 * k, .028 * k), 'dung', i, sag=0, n=16, m=22, e=.94)], (px + a, py + b, f(px + a, py + b) + .012 + h), g.uniform(0, 360))
    for i in range(30): a, b = g.normal() * .10 + .06, g.normal() * .075 + .10; D += ball(a, b, .018 * max(0, 1 - math.hypot(a - .06, b - .10) / .12), i, g.uniform(.85, 1.15))
    for i in range(11): D += ball(g.uniform(-.55, .6), g.uniform(-.05, .75), 0, 50 + i, g.uniform(.85, 1.1))
    grp('dungs', D + pebbles('dung', 130, .05, .85)); D = []
    def stone(at, deg, tilt, k=1.):  # the stone of a date: long, with a furrow along it
        s = np.linspace(0, 1, 24); th = np.linspace(0, 2 * math.pi, 26, endpoint=False); L = []
        for u in s: r = .0036 * math.sin(math.pi * min(1, max(0, u * .96 + .02))) ** .62; L.append(np.stack([np.full(26, (u - .5) * .0225), r * np.cos(th), r * np.sin(th) * .92 * (1 - .55 * np.exp(-((th - math.pi / 2) / .32) ** 2))], -1))
        L = np.array(L) * k; c, z = math.cos(tilt), math.sin(tilt); L = np.stack([L[..., 0] * c - L[..., 2] * z, L[..., 1], L[..., 0] * z + L[..., 2] * c], -1); return T.moved([wear.grid(L, 'datestone', True)], at, deg)
    def half(tip, seed):  # half of one, its rough inside turned toward us
        q = np.linspace(0, 1, 22); th = np.linspace(0, 2 * math.pi, 40, endpoint=False); n = lambda u, v, k: T.nz(u * 5 + seed, v * 5 + seed, 4) * k; P_ = np.array([np.stack([.0215 * s * np.cos(th), .0165 * s * np.sin(th), np.full(40, -.0225 * math.sqrt(max(0, 1 - s * s)))], -1) for s in q]); P_ *= (1 + .05 * T.nz(P_[..., 0] * 140 + seed, P_[..., 1] * 140 + P_[..., 2] * 90, 3))[..., None]; E = np.array([np.stack([.0215 * s * np.cos(th), .0165 * s * np.sin(th), .0040 * T.nz(s * np.cos(th) * 3 + seed, s * np.sin(th) * 3, 5) * (1 - s ** 6)], -1) for s in q]); E[-1] = P_[-1]; rim = .0030 * T.nz(np.cos(th) * 2.2 + seed, np.sin(th) * 2.2, 4); E[-1, :, 2] += rim; P_[-1, :, 2] += rim; M = [wear.grid(P_[::-1], 'dung', True), wear.grid(E, 'dungin', True)]
        for i in range(26): t0 = g.uniform(0, 6.28); s = g.uniform(.1, .95); c = np.array([.0215 * s * math.cos(t0), .0165 * s * math.sin(t0), .002]); d = np.array([g.normal(), g.normal(), abs(g.normal()) * .7]); d *= g.uniform(.003, .008) / np.linalg.norm(d); M.append(wear.tube([c - d * .3, c + d * .5 + [0, 0, .0006], c + d], .00028, 'reed', 4))
        c, z = math.cos(tip), math.sin(tip); M += [(np.asarray(v) + [.002, 0, .0035], *k) for v, *k in stone((0, 0, 0), 30 + seed * 40, .25, .95) + stone((.004, .008, 0), 100 + seed * 30, -.2, .9)]; M = [(np.stack([np.asarray(v)[:, 0], np.asarray(v)[:, 1] * c - np.asarray(v)[:, 2] * z, np.asarray(v)[:, 1] * z + np.asarray(v)[:, 2] * c], -1), *k) for v, *k in M]; lo = min(v[:, 2].min() for v, *k in M); return [(v - [0, 0, lo], *k) for v, *k in M]
    sx, sy = px - .30, py - .22; st['s'] = (sx, sy, f(sx, sy)); c0 = lambda a, b, h=0.: (sx + a, sy + b, f(sx + a, sy + b) + h)
    D += T.moved(half(1.05, 3), c0(-.026, .004, -.001), 22, 1.2) + T.moved(half(.80, 8), c0(.032, .010, -.001), -26, 1.2) + stone(c0(.004, -.016, .0034), 12, 0) + stone(c0(-.010, -.030, .0034), 75, .04) + stone(c0(.030, -.026, .0034), 140, 0)
    for i in range(26): a, b = g.normal() * .035, g.normal() * .022 - .012; s = g.uniform(.0015, .0045); D.append(wear.sack(c0(a, b, s * .3), (s * 1.6, s * 1.2, s), 'dungin', i, sag=0, n=6, m=8, e=.7))
    for i in range(7): a, b = [(-.12, .07), (.13, .09), (.09, .14), (-.05, .13), (.17, -.01), (-.16, -.03), (.02, .19)][i]; D += T.moved([wear.sack((0, 0, 0), (.046, .031, .029), 'dung', 80 + i, sag=0, n=16, m=22, e=.94)], c0(a, b, .013), g.uniform(0, 360))
    grp('open', D)
    # a few dates on a piece of leather, on a folded blanket beside a saddle bag
    px, py = SPOT['palm']; f = F['palm']; z = f(px, py); D = I.folded((px, py, z), .58, .44, 3, 'dye-indigo', 8, 5, .030) + T.moved(I.satchel((0, 0, 0), 0, 1., .85), (px - .44, py + .30, f(px - .44, py + .30) + .005), 24) + I.waterskin((px + .16, py + .56, f(px + .16, py + .56) + .005), 8, .95); h = z + .092; st['d'] = (px - .02, py - .04, h)
    U = np.linspace(0, 1, 20); th = np.linspace(0, 2 * math.pi, 80, endpoint=False); D.append(wear.grid(np.array([np.stack([px - .02 + .115 * u * (1 + .07 * np.sin(3 * th + 1) + .05 * np.sin(5 * th)) * np.cos(th), py - .04 + .100 * u * (1 + .07 * np.sin(3 * th + 1) + .05 * np.sin(5 * th)) * np.sin(th), h + .001 + .004 * np.sin(4 * th) * u ** 4 + .020 * u ** 5 * (1 + .6 * np.sin(2 * th + .6))], -1) for u in U]), 'hide3', True, (2, 1)))
    date = lambda i: wear.sack((0, 0, 0), (.042, .0205, .0195), 'date1' if i % 3 else 'date2', i, sag=0, n=14, m=18, e=.92)
    for i, (a, b, q, k) in enumerate(((-.034, .012, 20, 0), (.004, .024, -35, 0), (.036, .002, 70, 0), (-.012, -.020, 5, 0), (.026, -.030, -50, 0), (.000, .004, 48, .017), (-.044, -.026, 100, 0))): D += T.moved([date(i)], (px - .02 + a, py - .04 + b, h + .0115 + k), q)
    grp('dates', D + pebbles('palm', 60, .40, 1.05))
    # dates that fall on the sand
    fx, fy = SPOT['fall']; f = F['fall']; st['g']['fall'] = [T.put(pebbles('fall', 120, .02, .8, .003, .012), 'fall')]; st['drop'] = []; BM = T.mat('hessian')
    for i in range(7):
        a, b = [(-.02, .02), (.055, -.015), (-.085, -.03), (.02, .085), (.11, .055), (-.055, .10), (.155, -.05)][i]; o = T.put([date(20 + i)], 'one'); gr = [T.put([wear.sack((0, 0, 0), (.0024, .0021, .0019), 'house2', j, sag=0, n=5, m=6, e=.7)], 'grain') for j in range(9)]; st['drop'].append((o, fx + a, fy + b, i * .13 + .05 * math.sin(i * 7), g.uniform(0, 360), g.uniform(-3, 3), gr, g.uniform(-1, 1, (9, 3)))); st['g']['fall'] += [o, *gr]
    # ropes that nobody has pulled tight: loose rings on the sand, and what tired people are given
    rx, ry = SPOT['ropes']; f = F['ropes']; D = []
    def rope(P, r=.0085, m='rope', lift=0.):  # a rope that lies on the ground: three strands twisted round each other
        P = np.array(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))]; n = int(L[-1] / .011); s = np.linspace(0, L[-1], n); X, Y, Hh = (np.interp(s, L, P[:, j]) for j in range(3)); k = np.ones(9) / 9; sm = lambda v: np.convolve(np.pad(v, 4, 'edge'), k, 'valid'); X, Y, Hh = sm(X), sm(Y), sm(Hh); Z = np.array([f(a, b) for a, b in zip(X, Y)]) + r + Hh + lift; C_ = np.stack([X, Y, Z], -1); d = np.gradient(C_, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; e = np.cross(d, [0, 0, 1.]); e /= np.linalg.norm(e, axis=1)[:, None]; v = np.cross(d, e); o = []
        for q in range(3): w = s / r * .62 + q * 2.094; o.append(wear.tube(C_ + e * (np.cos(w) * r * .55)[:, None] + v * (np.sin(w) * r * .55)[:, None], r * .60, m, 7, uv=(1, n / 6)))
        for E_, s_ in ((0, -1), (-1, 1)):  # frayed ends
            for j in range(12): q = d[E_] * s_ * g.uniform(.015, .04) + g.normal(size=3) * .006; o.append(wear.tube([C_[E_] + g.normal(size=3) * r * .4, C_[E_] + q * .6, C_[E_] + q + [0, 0, -.004]], .0009, m, 4))
        return o
    th = np.linspace(0, 6.283 * 3.6, 170); D += rope(np.stack([rx - .20 + (.185 + .018 * np.sin(th * 1.3) + .012 * np.sin(th * 2.7 + 1)) * np.cos(th), ry + .02 + (.150 + .018 * np.sin(th * 1.1 + 2)) * np.sin(th), .010 * (th / 6.283)], -1).tolist() + [(rx + .02, ry - .20, .012), (rx + .16, ry - .22, 0), (rx + .27, ry - .12, 0)])
    s = np.linspace(0, 1, 90); D += rope(np.stack([rx - .55 + 1.15 * s, ry + .33 + .08 * np.sin(s * 9) + .04 * np.sin(s * 21), .012 * np.exp(-((s - .5) / .05) ** 2)], -1)); th = np.linspace(.4, 6.283 * 2.3, 110); D += rope(np.stack([rx + .30 + (.13 + .02 * np.sin(th * 1.7)) * np.cos(th), ry + .12 + (.105 + .015 * np.sin(th * 2.2)) * np.sin(th), .009 * (th / 6.283)], -1).tolist() + [(rx + .44, ry - .10, 0), (rx + .60, ry - .16, 0)], .0075)
    D += I.bowl((rx + .44, ry + .52, f(rx + .44, ry + .52)), .105, .062, 'turned', 3) + I.liquid((rx + .44, ry + .52, f(rx + .44, ry + .52) + .046), .088, 'milk') + I.folded((rx - .28, ry + .72, f(rx - .28, ry + .72)), .60, .42, 4, 'dye-madder', -10, 6, .032) + I.loaf((rx + .72, ry + .60, f(rx + .72, ry + .6)), .11, 4); grp('ropes', D + pebbles('ropes', 90, .1, 1.05))
    # bread and dates beside the fire
    bx, by = SPOT['bread']; U, V = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 70)); n = T.nz(U * 1.7 + 3, V * 1.7 + 3, 3); X, Y = bx + U * .52 * (1 + .014 * np.sin(V * 5)), by + V * .34 * (1 + .016 * np.sin(U * 6)); D = [wear.grid(np.stack([X, Y, B._g(X, Y) + .016 + .012 * np.maximum(0, n) * (np.maximum(abs(U), abs(V)) > .5) + .004 * np.sin(U * 9 + V * 5) * np.maximum(abs(U), abs(V)) ** 3], -1), 'dye-linen', False, (3, 2))]; z = G(bx, by) + .020; st['b'] = (bx, by, z)
    D += I.bowl((bx - .21, by - .03, z), .112, .058, 'turned', 2) + I.dates((bx - .21, by - .03, z + .026), 34, .078, 5, .030) + I.loaf((bx + .16, by + .02, z), .130, 3) + I.loaf((bx + .175, by + .03, z + .030), .124, 5, .05) + I.loaf((bx + .155, by + .02, z + .062), .118, 8, -.06) + I.cup((bx - .02, by + .17, z), .040, .075, 'clay', 2) + I.dates((bx - .04, by - .15, z), 4, .05, 9, .002); grp('meal', D)
    st['steam'] = T.smoke(None, (bx + .16, by + .02, z + .10), .42, .06, .22, (.9, .62, .40), 7); T.finish(); return st
SHOW = {'well': ('dungs',), 'dung': ('dungs',), 'stones': ('dungs', 'open'), 'palm': ('dates',), 'palm2': ('dates',), 'hold': ('dates',), 'fall': ('fall',), 'ropes': ('ropes',), 'bread': ('meal',), 'bread2': ('meal',)}
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']
    if st['now'] != n:
        st['now'] = n; BW.sky(bpy, st, n, LIGHT); alone = n in ('well', 'dung', 'stones'); [setattr(o, 'hide_render', alone) for o in st['camp']]; [setattr(q_['o'], 'hide_render', True) for q_ in st['C'].actors if n in ('palm', 'palm2', 'hold') and '-stand' in q_['q']['me'].name]; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith(('thatch', 'posts'))]; [setattr(o, 'hide_render', k not in SHOW[n]) for k, L in st['g'].items() for o in L]; st['steam'][1].hide_render = n not in ('bread', 'bread2')
    aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(st['K'], st['cam'], k, a, b, to, to2, **w); st['cam'].data.clip_end = 6000; st['cam'].data.clip_start = .02; wx, wy = B.WELL; z = G(wx, wy)
    if n == 'well': loc = aim((wx - 3.2, wy - 3.3, z + .95), (wx - 2.75, wy - 2.75, z + .88), (wx + .1, wy + .3, z + .95), lens=32, fs=4., sharp=4.)
    if n == 'dung': x, y = SPOT['dung']; g = st['F']['dung'](x, y); loc = aim((x - .42, y - .62, g + .34), (x - .30, y - .50, g + .27), (x + .06, y + .12, g + .03), lens=38, fs=2.8)
    if n == 'stones': x, y, g = st['s']; loc = aim((x - .10, y - .26, g + .165), (x - .045, y - .205, g + .135), (x + .004, y - .002, g + .014), lens=46, fs=4.5)
    if n == 'palm': x, y, g = st['d']; loc = aim((x - .16, y - .52, g + .26), (x - .10, y - .62, g + .24), (x, y, g + .02), (x + .06, y + .50, g + .56), k=S_((u - .38) / .56), lens=32, fs=3.2, sharp=(x, y, g), sharp2=(x, y + 14, g + 3))
    if n == 'palm2': x, y, g = st['d']; loc = aim((x + .26, y - .30, g + .17), (x + .16, y - .25, g + .135), (x, y, g + .012), lens=44, fs=2.8)
    if n == 'hold': x, y, g = st['d']; loc = aim((x + .02, y - .36, g + .15), (x + .05, y - .30, g + .13), (x + .005, y + .005, g + .014), lens=46, fs=3.2)
    if n == 'fall': x, y = SPOT['fall']; g = st['F']['fall'](x, y); loc = aim((x - .05, y - .56, g + .115), (x - .02, y - .50, g + .105), (x + .02, y + .03, g + .055), lens=40, fs=4., sharp=(x, y, g))
    if n == 'ropes': x, y = SPOT['ropes']; g = st['F']['ropes'](x, y); loc = aim((x - .62, y - .82, g + .42), (x - .30, y - .86, g + .40), (x - .04, y + .06, g + .02), (x + .12, y + .22, g + .03), lens=36, fs=3.2)
    if n == 'bread': x, y, g = st['b']; loc = aim((x - .52, y - .78, g + .40), (x - .20, y - .80, g + .37), (x - .10, y + .06, g + .05), (x + .04, y + .08, g + .06), lens=36, fs=2.8, sharp=(x - .2, y - .03, g + .04), sharp2=(x + .16, y + .02, g + .06))
    if n == 'bread2': x, y, g = st['b']; loc = aim((x + .70, y - .22, g + .27), (x + .59, y - .19, g + .235), (x + .07, y + .02, g + .05), lens=38, fs=2.8, sharp=(x + .16, y + .0, g + .07))
    BW.alive(st, t, loc); st['steam'][0](t + 3, loc)
    if n == 'fall':
        dur = next(s['dur'] for s in SHOTS if s['name'] == 'fall'); T0 = max(.1, dur - 1.75)
        for o, x, y, d, a, w, gr, v in st['drop']:  # slowly, so that they can be seen: they fall, spring once and lie still
            s = (tt - T0 - d) * .42; g = st['F']['fall'](x, y) + .0105; h0 = .42; t1 = math.sqrt(2 * h0 / 9.8); e = max(0., s - t1); vb = .52; t2 = 2 * vb / 9.8; o.hide_render = s < -.02; hh = h0 - 4.9 * s * s if s < t1 else max(0., vb * e - 4.9 * e * e); k = 1 - math.exp(-e * 7) if e else 0.; rest = min(1., e / t2); o.location = (x - .020 * (1 - k), y + .012 * k, g + max(0., hh)); o.rotation_euler = (w * .55 * (1 - rest) * (1 if s > 0 else 0), 2.2 * (t1 - s) + .3 if s < t1 else .3 * (1 - rest), math.radians(a) + w * .3 * k)
            for q_, G_ in enumerate(gr): vv = np.array([v[q_][0] * .24, v[q_][1] * .24, .42 + .30 * abs(v[q_][2])]); hz = vv[2] * e - 4.9 * e * e; G_.hide_render = e <= 0; G_.location = (x + vv[0] * min(e, 2 * vv[2] / 9.8), y + vv[1] * min(e, 2 * vv[2] / 9.8), g - .009 + max(0., hz))
