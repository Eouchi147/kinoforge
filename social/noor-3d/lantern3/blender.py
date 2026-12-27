"""Little Lantern: the mother bird (Sunan Abi Dawud 2675), in the felt world of ../lantern and ../lantern2. Two chicks are taken from their nest, their mother circles low over the travellers' camp, and they are given back. The travellers and the Prophet are never shown, nor their hands: the camera looks away when the chicks are taken and when they are put back. One unbroken shot, timed on the narrator (time.json)."""
import importlib.util, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [D, D + '/lantern']
from kit3d import *
import toys
q = importlib.util.spec_from_file_location('lantern2_', D + '/lantern2/blender.py'); L2 = importlib.util.module_from_spec(q); q.loader.exec_module(L2)
T = json.load(open(H + '/time.json')); st, w = T['st'], T['w']; DURATION = T['end']; SETTINGS = dict(L2.SETTINGS); lz, key = L2.lz, L2.key; A = np.array
NEST = A([-3.0, 1.3, 2.35]); BAG = A([4.6, .15, 0.]); DUSK = w[6][-1] + 1.0; LOW = .155
GO = w[0][9] - .1; BACK = w[2][0] - .3  # the mother leaves; she comes home
ASIDE = w[3][13]  # the riding animals walk away to graze
TAKEN = w[1][7]; GIVEN = w[5][-1] + .3  # both moments happen away from the camera
RIM = NEST + (.62, -.34, .52)
def fly(t):
    """Where the mother is, where she looks, how hard she beats her wings (0 sits with folded wings), and how far her wings are spread low."""
    c = BAG + (0, .3, 0); a0 = st[3] - .2; a1 = w[3][7]; low = c + (-.15, -.1, 2.25)
    if t < GO: return RIM, 2.75, 0, 0
    if t < GO + 2.4: q = ease(GO, GO + 2.4, t); p = RIM + A([9 * q, 5 * q, 4.5 * q + .5 * math.sin(q * math.pi)]); return p, .45, 1, 0
    if t < BACK: return A([30., 9., 14.]), 0, 1, 0
    home = BACK + 1.7
    if t < home: q = ease(BACK, home, t); s = RIM + (8.5, 1.5, 3.4); return mix(s, RIM, q) + A([0, 0, .5 * math.sin(q * math.pi)]), math.pi - .1, 1 - .6 * ease(home - .4, home, t), 0
    if t < a0: return RIM, mix(math.pi - .1, 3.6, ease(home, home + .4, t)), 0, 0
    def ring(t): a = 2.4 - 2 * math.pi * (t - a0 - 1.2) / 2.1; R = 2.3; return c + A([R * math.cos(a), .9 * R * math.sin(a) * .6 + .3, 3.1 + .35 * math.sin(a * 1.5)]), a - math.pi / 2
    if t < a0 + 1.2: q = ease(a0, a0 + 1.2, t); p, _ = ring(a0 + 1.2); return mix(RIM, p, q) + A([0, 0, 1.0 * math.sin(q * math.pi)]), .1, 1, 0
    if t < a1: p, h = ring(t); return p, h, 1, 0
    end = GIVEN - .1; land = c + (-1.45, -.35, .50)
    q = ease(a1, a1 + 1.0, t); p, h = ring(a1); h = (h + math.pi) % (2 * math.pi) - math.pi
    if t < st[5] - .3: return mix(p, low, q) + A([.12 * math.sin(t * 1.7), 0, .10 * math.sin(t * 2.3)]) * q, mix(h, -.9 + .35 * math.sin(t * .8), q), .75, q
    if t < end: q = ease(st[5] - .3, st[5] + .7, t); return mix(low, land, q) + A([0, 0, .15 * math.sin(q * math.pi)]), mix(-.9, .1, q), 1 - ease(st[5] + .4, st[5] + .7, t), 1 - q
    q = ease(w[6][7] - .2, w[6][10] + .3, t); s = NEST + (5.5, 1.4, 2.6); p = mix(s, NEST + (.10, .30, .50), q) + A([0, 0, .5 * math.sin(q * math.pi)])  # home to them
    return p, mix(math.pi, -1.25, ease(.75, 1, q)), 1 - ease(.86, 1, q), 0
def build(bpy, ctx):
    import mathutils; S = L2.build(bpy, ctx); K, F, tube, wool, merge, bez = (S[k] for k in ('K', 'F', 'tube', 'wool', 'merge', 'bez')); r = np.random.default_rng(12)
    def gone(o): o.hide_render = True; [gone(c) for c in o.children]
    for e, b, h, an, lg, ld, k in S['ant']: gone(e); ld and gone(ld)
    for o in list(K.D.objects):
        n = o.name.split('.')[0]
        if n in ('mound', 'mfuzz', 'stone', 'door', 'win', 'puff', 'lamp') or n == 'stitch' and abs(o.location.x - L2.STONE[0]) < .3 and o.location.y < 3: gone(o)
    for B, _ in S['bird']: gone(B['e'])
    for o, *_ in S['blade']:  # nothing grows through the tree or the camp
        if math.dist(o.location[:2], NEST[:2]) < 1.1 or abs(o.location[0] - BAG[0]) < 2.6 and -1.6 < o.location[1] < 2.4: gone(o)
    for o, *_ in S['peb']:
        if abs(o.location.x - BAG[0]) < 1.8 or abs(o.location.x - NEST[0]) < 1.3 and o.location.y < 1: gone(o)
    # a small tree of felt; the nest sits where two branches part
    bark = F['brown']; g0 = lz(NEST[0] - .5, NEST[1] + .35); O = A([NEST[0] - .55, NEST[1] + .45, g0]); P = lambda *q: [tuple(O + A(x)) for x in q]
    merge('trunk', [tube(bez(*P((0, 0, -.2), (.14, 0, .9), (-.1, .05, 1.6), (.12, 0, 2.2))), np.linspace(.36, .22, 12), 14), tube(bez(*P((.10, 0, 2.05), (.3, -.2, 2.15), (.7, -.5, 2.2), (1.5, -.75, 2.5))), np.linspace(.20, .06, 12), 12), tube(bez(*P((.05, 0, 2.1), (-.3, .1, 2.8), (-.6, .2, 3.4), (-.5, .2, 4.2))), np.linspace(.20, .08, 12), 12), tube(bez(*P((.05, 0, 2.1), (.3, .4, 2.8), (.7, .6, 3.4), (1.2, .7, 4.0))), np.linspace(.17, .07, 12), 12)], bark)
    for i in range(3): a = i * 2.1 + .4; merge('root', [tube(bez(*P((.1 * math.cos(a), .1 * math.sin(a), .3), (.4 * math.cos(a), .4 * math.sin(a), .1), (.8 * math.cos(a), .8 * math.sin(a), -.1))), np.linspace(.17, .05, 12), 10)], bark)
    BALL = ((-1.1, .5, 4.6, .95), (.1, .9, 5.1, 1.1), (1.3, .9, 4.5, .9), (-.2, .3, 4.1, .7), (.7, 1.3, 4.2, .8))
    for i, (x, y, z, s) in enumerate(BALL): merge('leafs', wool(tuple(O + A((x, y, z))), (s, s * .8, s * .75), 5200, .16, 300 + i, .12), F[('moss', 'olive', 'moss2')[i % 3]])
    for i in range(26):  # single leaves cut from felt
        x, y, z, q = BALL[i % 5]; d = r.normal(0, 1, 3); d[1] = -abs(d[1]); d /= np.linalg.norm(d); c = A([x, y, z]) + d * A([q, q * .8, q * .75]) * 1.04; u = np.linspace(-1, 1, 9); W_ = .10 * np.sqrt(1 - u ** 2) ** 1.2 + .002; X, Y = u[:, None] * .20 * np.ones(3), W_[:, None] * A([-1, 0, 1])[None]; o = K.grid('leafc', X, Y, .05 * np.abs(Y) * 6 + .03 * X, F[('moss2', 'moss', 'gold')[i % 7 // 3]], loc=tuple(O + c)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = mathutils.Vector(tuple(d + r.normal(0, .25, 3))).to_track_quat('Z', 'Y')
    # it grows on a small green rise
    rise = lambda x, y: 1.62 * np.exp(-(np.hypot(x - O[0] - .25, (y - O[1] + .1) * 1.15) / 1.55) ** 2.6) - .06; X, Y = np.meshgrid(np.linspace(-3, 3, 120) + O[0] + .25, np.linspace(-3, 3, 120) + O[1] - .1); K.grid('rise', X, Y, L2.LN.land(X, Y) + rise(X, Y), F['moss2']); n = 90000; x, y = O[0] + .25 + r.uniform(-2.6, 2.6, n), O[1] - .1 + r.uniform(-2.4, 2.4, n); k = rise(x, y) > 0; x, y = x[k], y[k]; c = r.random(len(x)) < .55
    for sel, mt in ((c, 'moss'), (~c, 'moss2')): v = np.stack([x[sel], y[sel], L2.LN.land(x[sel][None], y[sel][None])[0] + rise(x[sel], y[sel])], 1); merge('rg', [S['fuzz'](v, np.tile((0., 0., 1.), (len(v), 1)), .15, .008, r, wild=1.1)], F[mt])
    # the nest, wound from yarn and grass
    tw = [F['brown'], F['home2'], F['cream'], F['grey']]
    for k in range(4):
        V = []
        for i in range(17):
            z = r.uniform(0, 1); R = .42 + .30 * z ** .7 + r.uniform(-.03, .05); a = np.linspace(0, r.uniform(2.6, 5.6), 26) + r.uniform(0, 6.28); V.append(tube(np.stack([R * np.cos(a), R * np.sin(a) * .92, -.30 + .42 * z + .035 * np.sin(a * r.uniform(1, 3) + i)], 1), r.uniform(.020, .036), 6))
        merge('nest', V, tw[k], loc=tuple(NEST))
    K.lathe('cupn', [(0, -.30), (.34, -.28), (.52, -.10), (.60, .06)], F['home2'], 60, loc=tuple(NEST)); merge('down', [m for i in range(7) for m in wool((.30 * math.cos(i * .9), .28 * math.sin(i * .9), -.12), (.16, .16, .10), 260, .07, 330 + i)], F['linen'], loc=tuple(NEST))
    # the family: she is red, as in the hadith; two chicks, all mouth and fluff
    S['mum'] = toys.bird(S, 'coral', 'gold', 91, thread=120); S['mum']['e'].scale = (.92,) * 3; S['chick'] = []
    for i in range(2):
        e = K.empty('chick'); b = K.empty('cb', par=e); merge('cbody', wool((0, 0, .0), (.21, .20, .20), 1500, .085, 340 + i), F['gold'], par=b); h = K.empty('ch', (.02, 0, .22), par=b); merge('chead', wool((0, 0, .06), (.165, .165, .155), 1300, .07, 350 + i), F['gold'], par=h); bk = []
        for s in (-1, 1): j = K.empty('jaw', (.17, 0, .045), par=h); K.lathe('cbk', [(0, .19), (.018, .17), (.078, 0), (0, 0)], F['coral'], 24, rot=(0, math.radians(90), 0), par=j).scale = (.55, 1, 1); bk.append((j, s))
        for s in (-1, 1): K.lathe('ceye', [(0, .034), (.022, .025), (.031, 0), (.022, -.025), (0, -.034)], S['bead'], 20, loc=(.105, s * .105, .115), rot=(math.radians(-90 * s), 0, 0), par=h); merge('cw', wool((-.02, s * .19, -.01), (.12, .05, .09), 380, .06, 360 + i), F['linen'], par=b)
        S['chick'].append((e, b, h, bk))
    S['worm'] = K.empty('worm'); merge('wm', [tube([(0, .16 * u, -.10 * u * u + .02 * math.sin(u * 7)) for u in np.linspace(-1, 1, 14)], .026, 8)], F['teal'], par=S['worm'])
    # the camp: a rug, a saddle bag with a soft open mouth, a rolled blanket, a wooden cup, a tent of cloth behind
    z = lz(*BAG[:2]); X, Y = np.meshgrid(np.linspace(-1.9, 1.9, 90), np.linspace(-1.0, 1.0, 60)); K.grid('rug', X, Y, .05 + .02 * noise(X, Y, 4, 3) + np.vectorize(lambda x, y: lz(x + BAG[0], y + BAG[1]) - z)(X, Y), F['teal'], loc=(BAG[0], BAG[1], z)); st_ = lambda x: [tube([(x, y, .09), (x, y + .10, .10)], .022, 5) for y in np.linspace(-.9, .8, 11)]; merge('rst', sum([st_(x) for x in (-1.7, -1.5, 1.5, 1.7)], []), F['linen'], loc=(BAG[0], BAG[1], z)); merge('rfr', [tube([(s * 1.9, y, .05), (s * 2.05, y + .02, .02), (s * 2.14, y - .01, .0)], .024, 5) for s in (-1, 1) for y in np.linspace(-.95, .95, 24)], F['linen'], loc=(BAG[0], BAG[1], z))
    a = np.linspace(0, 2 * math.pi, 90); v = np.linspace(0, 1, 26); a_, V_ = np.meshgrid(a, v); R = (.42 + .22 * np.sin(np.clip(V_ * 1.15, 0, 1) * math.pi) ** .8 - .02 * V_) * (1 + .035 * np.sin(a_ * 9 + 1.3) * V_ + .05 * np.sin(a_ * 2 + .5)); S['bagz'] = z; K.grid('bag', R * np.cos(a_) * 1.25, R * np.sin(a_), .06 + .66 * V_, F['home'], loc=(BAG[0], BAG[1], z)); K.lathe('bagin', [(0, .22), (.40, .25), (.50, .5)], F['brown'], 40, loc=(BAG[0], BAG[1], z)); e_ = R[-1].mean(); merge('bagrim', [tube(np.stack([R[-1] * np.cos(a) * 1.25, R[-1] * np.sin(a), .72 + .02 * np.sin(a * 5)], 1), .05, 9)], F['gold'], loc=(BAG[0], BAG[1], z)); merge('strap', [tube(bez((.55, .1, .6), (1.1, .3, 1.0), (1.3, -.3, .2), (1.0, -.75, .10)), .045, 8)], F['gold'], loc=(BAG[0], BAG[1], z))
    merge('bagst', [tube([(R[14][k] * math.cos(a[k]) * 1.25 * 1.02, R[14][k] * math.sin(a[k]) * 1.02, .40), (R[14][k + 2] * math.cos(a[k + 2]) * 1.27, R[14][k + 2] * math.sin(a[k + 2]) * 1.02, .43)], .014, 5) for k in range(0, 86, 4)], F['linen'], loc=(BAG[0], BAG[1], z))
    th = np.linspace(0, 2 * math.pi * 4, 120); merge('roll', [tube([(-.55, 0, 0), (.55, 0, 0)], .24, 24)], F['coral'], loc=(BAG[0] + 1.55, BAG[1] + 1.15, z + .27), rot=(0, 0, .3)); merge('rolls', [tube(np.stack([0 * th + s * .555, (.03 + .20 * th / th[-1]) * np.cos(th), (.03 + .20 * th / th[-1]) * np.sin(th)], 1), .014, 5) for s in (-1, 1)] + [tube(np.stack([0 * a + s * .3, .25 * np.cos(a), .25 * np.sin(a)], 1), .025, 7) for s in (-1, 1)], F['linen'], loc=(BAG[0] + 1.55, BAG[1] + 1.15, z + .27), rot=(0, 0, .3)); K.lathe('cupw', [(0, .02), (.12, .03), (.17, .20), (.19, .20), (.14, 0), (0, 0)], S['wood'], 60, loc=(BAG[0] - 1.35, BAG[1] - .55, z + .07))
    tx, ty = BAG[0] + 2.2, BAG[1] + 4.2; tz = lz(tx, ty); U, V_ = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(-1, 1, 60)); K.grid('tent', U * 2.6, V_ * 1.7, 3.1 * (1 - np.abs(U) ** .92) + .06 * np.sin(V_ * 7) * np.abs(U), F['linen'], loc=(tx, ty, tz), rot=(0, 0, .25)); merge('tentp', [tube([(0, s * 1.75, 0), (0, s * 1.75, 3.25)], .07, 8) for s in (-1, 1)], F['brown'], loc=(tx, ty, tz), rot=(0, 0, .25)); merge('tentst', [tube([(u * 2.6, s * 1.66, 3.1 * (1 - abs(u) ** .92) + .04), ((u + .035) * 2.6, s * 1.66, 3.1 * (1 - abs(u + .035) ** .92) + .04)], .022, 5) for s in (-1,) for u in np.linspace(-.95, .9, 22)], F['coral'], loc=(tx, ty, tz), rot=(0, 0, .25))
    # the little lamp of the series hangs on the tree
    e = S['lp'].parent; e.location = tuple(NEST + (1.35, .75, -.10)); [setattr(o, 'hide_render', False) for o in (e, *e.children)]; merge('lcord', [tube([(0, 0, 1.17), (0, 0, 2.3)], .012, 6)], F['gold'], par=e); return S
def camera(t):
    n, b = NEST, A([BAG[0], BAG[1], lz(*BAG[:2])]); m = fly(t)[0]
    K = [(0, (n + (.75, -2.7, 1.05), n + (.12, 0, .50), 34, n + (0, -.3, .2))), (w[0][8], (n + (.45, -3.3, .85), n + (.15, 0, .62), 32, n + (0, -.3, .2))), (w[1][0] - .2, (n + (.3, -3.6, .7), n + (.4, 0, .85), 31, n + (0, -.3, .2))),
         (w[1][3], (A([-.6, -5.2, 2.0]), A([4.6, 6., 6.4]), 23, A([5, 6, 4]))), (w[1][6], (A([.6, -5.3, 1.8]), A([5.0, 5., 5.6]), 23, A([5, 5, 4]))), (w[1][-1] + .1, (b + (-.6, -3.7, 1.55), b + (0, .2, 1.35), 30, b + (0, -.2, .8))), (st[2] - .25, (b + (-.5, -3.4, 1.45), b + (0, .2, 1.3), 30, b + (0, -.2, .8))),
         (w[2][3] + .1, (n + (.5, -3.7, 1.15), n + (.45, 0, .80), 31, n + (.2, -.3, .3))), (st[3] - .3, (n + (.4, -3.0, 1.10), n + (.30, 0, .60), 32, n + (.2, -.3, .3))),
         (w[3][3], (b + (-1.4, -6.6, 1.7), b + (.1, .8, 3.3), 25, b + (0, 0, 2))), (w[3][7], (b + (-1.1, -6.6, 1.6), b + (.1, .8, 3.3), 25, b + (0, 0, 2))), (w[3][10], (b + (-1.0, -5.0, 1.3), b + (0, .4, 2.45), 27, b + (0, 0, 2.1))), (st[4] - .3, (b + (-.6, -4.4, 1.3), b + (0, .4, 2.45), 28, b + (0, 0, 2.1))),
         (w[4][4], (b + (.6, -6.7, 1.9), b + (0, 1.6, 3.9), 21, b + (0, 0, 2))), (st[5] - .4, (b + (.2, -6.4, 1.8), b + (0, 1.6, 3.8), 21, b + (0, 0, 2))), (st[5] + .9, (b + (-1.4, -4.1, 1.2), b + (-.45, .2, 1.65), 28, b + (-1.3, -.3, .7))), (GIVEN - .2, (b + (-1.0, -3.5, 1.1), b + (-.45, .2, 1.5), 28, b + (-1.3, -.3, .7))),
         (w[6][6], (n + (.7, -3.5, 1.1), n + (.25, 0, .80), 31, n + (0, -.3, .2))), (w[6][-1] + .4, (n + (.3, -2.9, 1.0), n + (.10, 0, .62), 33, n + (0, -.2, .3))), (st[7] + .3, (n + (.5, -4.4, .30), n + (.30, 0, .55), 29, n + (0, -.2, .3))), (DURATION, (n + (.6, -4.9, .10), n + (.35, 0, .95), 28, n + (0, -.2, .3)))]
    # the narrator speaks about the Prophet: only the mother, her chicks, the empty nest and the hills, no riding animal, no tent and no sun in the picture
    N = [(st[4], (b + (3.7, -4.5, 1.5), b + (-1.7, .5, 2.35), 30, b + (0, 0, 2))), (st[5] - .4, (b + (3.6, -4.2, 1.4), b + (-1.7, .5, 2.25), 30, b + (0, 0, 2))), (st[5] + .9, (b + (3.3, -3.3, 1.15), b + (-1.35, .3, 1.45), 30, b + (-.6, -.3, .7))), (GIVEN - .2, (b + (3.1, -3.0, 1.05), b + (-1.35, .3, 1.35), 30, b + (-.6, -.3, .7))), K[-4]]
    t = max(t, 1e-4)
    def path(K):
        if t < K[0][0]: return K[0][1]
        for (a, x), (b_, y) in zip(K, K[1:]):
            if t < b_: q = ease(a, b_, t); return [mix(m_, n_, q) for m_, n_ in zip(x, y)]
        return K[-1][1]
    x = path(K)
    if ASIDE < t < N[-1][0]: x = [mix(m_, n_, ease(ASIDE, st[4] - .1, t)) for m_, n_ in zip(x, path(N))]
    d = np.linalg.norm(x[1] - x[0]); return [x[0], x[1] - A([0, 0, LOW * d * 30 / x[2]]), x[2], x[3]]
def frame(bpy, ctx, S, i, t):
    K = S['K']; h = math.floor(t * 12 + 1e-6) / 12; night = ease(DUSK, DUSK + 4.5, h)
    p, a, beat, wide = fly(h); M = S['mum']; M['e'].location = tuple(p); M['e'].rotation_euler = (0, 0, a); moving = fly(h + .08)[0] - p; hug = ease(w[6][14] - .2, w[6][16] + .3, h); sad = ease(BACK + 1.9, BACK + 2.4, h) * (h < st[3] - .2) + ease(st[5] + .5, st[5] + 1.2, h) * (h < GIVEN - .1)
    base = .15 - .10 * wide; amp = mix(.75, .34, wide); f = base + amp * math.sin(h * (12 - 2 * wide)); fold = 1 - min(1, beat * 1.6)
    for x, s in M['w']: x.rotation_euler = (s * mix(f, mix(-.55, -1.05, hug), fold), 0, s * mix(0, mix(1.25, -.55, hug), fold)); x.scale = (mix(1, mix(.8, 1.0, hug), fold), mix(1, mix(.72, .95, hug), fold), 1)
    M['b'].location.z = -.10 * math.sin(h * 12) * (1 - fold) * (1 - .5 * wide) + .015 * math.sin(h * 3); M['b'].rotation_euler = (0, .12 * hug + .10 * sad - .25 * (1 - fold) * (1 - wide) * float(moving[2] > .02), 0)
    look = .5 * math.sin(h * 1.6) * (h < GO); M['h'].rotation_euler = (.25 * sad * math.sin(h * 2.2), .45 * sad + .55 * hug + .25 * (h < GO) + .3 * wide, look + .7 * ease(BACK + 1.8, BACK + 2.2, h) * math.sin((h - BACK) * 3.) * (h < st[3] - .2) + .5 * wide * math.sin(h * 1.9))
    # she comes with food; the nest is empty, and it falls
    d = BACK + 2.6; S['worm'].location = tuple(p + A([.92 * .80 * math.cos(a), .92 * .80 * math.sin(a), .30])) if BACK < h < d else (RIM[0] - .75, RIM[1] - .05, max(NEST[2] - .02, RIM[2] + .30 - 5 * max(0, h - d) ** 2)) if d <= h < st[3] + 1 else (0, 0, -50); S['worm'].rotation_euler = (0, 0, a)
    peep = [w[0][0], w[0][1], w[0][2], w[6][7], w[6][8], w[6][9]] + [w[1][-1] + .2 + .7 * k for k in range(3)]; bag = TAKEN < h < GIVEN; zb = S['bagz']
    for j, (e, b, hd, bk) in enumerate(S['chick']):
        s = 2 * j - 1; o = max([0] + [math.sin(math.pi * min(1, max(0, (h - x - .06 * j) / .36))) for x in peep] + [.8 * (.5 + .5 * math.sin(h * 9 + j * 2)) * (BACK > h > w[1][3]) * 0]); e.location = (BAG[0] + .25 * s, BAG[1] - .12 + .08 * j, zb + .66) if bag else tuple(NEST + A([.25 * s - .04, -.10 + .05 * j, .16])); up = mix(.0, .7, o)
        e.rotation_euler = (0, 0, -math.pi / 2 + .35 * s + .25 * math.sin(h * 1.4 + j * 2)); e.scale = (1.12,) * 3; b.location.z = .07 * o + .02 * math.sin(h * 4 + j) - .05 * hug; hd.rotation_euler = (.10 * math.sin(h * 2 + j), -up * .8 - .25 * bag * wide - .25 * (h < GO), .3 * math.sin(h * 1.9 + j * 1.7) * (1 - o))
        for jw, q in bk: jw.rotation_euler = (0, q * .42 * o, 0)
    for o, rot, p_, g in S['blade']: o.rotation_euler = (rot[0] + g * .04 * math.sin(h * 1.7 + p_), rot[1] + g * .04 * math.sin(h * 1.3 + p_ * 2), rot[2])
    S['sunp'].location = (9.5, 38, 21 - 24 * ease(DUSK - .2, DUSK + 3.5, h)); S['sunp'].rotation_euler = (0, .10 * math.sin(h * .9), .06 * math.sin(h * .7))
    for (e, x, j), z in zip(S['cl'], S['cl0']): e.location.x = x + .06 * h; e.location.z = z * .62 + 1 + 60 * ease(DUSK, DUSK + 4, h); e.rotation_euler = (0, 0, .05 * math.sin(h * .8 + j))
    for e, z, d_, p_ in S['star']: e.location.z = z + 45 * (1 - ease(DUSK + .8 + d_, DUSK + 3.2 + d_, h)); e.rotation_euler = (0, .12 * math.sin(h * 1.1 + p_), .5 * math.sin(h * .6 + p_))
    for o, e0 in S['sun']: o.data.energy = e0 * mix(1, .30, night); o.data.color = [mix(x, y, night) for x, y in zip(lin('#ffe0ac'), lin('#8fa9e8'))][:3]
    for o, e0 in S['area']: o.data.energy = e0 * mix(1, .55, night)
    k = S['skym'].inputs; k['Base Color'].default_value = [mix(x, y, night) for x, y in zip(lin('#f5d9a0'), lin('#33475f'))]; k['Emission Color'].default_value = [mix(x, y, night) for x, y in zip(lin('#f5d9a0'), lin('#3a5270'))]; k['Emission Strength'].default_value = mix(.38, .30, night); S['bg'].inputs[0].default_value = [mix(x, y, night) for x, y in zip(lin('#cfd9d2'), lin('#5a78b8'))]; S['bg'].inputs[1].default_value = mix(.55, .22, night)
    n = ease(DUSK + 1.5, DUSK + 2.8, h) * (1 + .05 * math.sin(h * 11) + .04 * math.sin(h * 17)); S['lp'].data.energy = 170 * n; S['flame'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.5 * n; S['glassm'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .22 * n
    # the riding animals: they come while the narrator says so, then rest behind the camp
    X = key(h, [(w[1][0] - 1.2, 16), (w[1][5] + .4, 0)]) + 13 * ease(ASIDE, st[4] + .2, h) + 40 * (h > st[4] + .3); go = 1 - ease(w[1][5] - .2, w[1][5] + .4, h) + ease(ASIDE, ASIDE + .6, h)
    for e, lg, hx, hy, j in S['horse']:
        e.location = ((8.5, 13.5, 99, 99, 19.5, 99)[j] + X + 60 * (h > w[6][6] + 1.5), (9.0, 11.5, 0, 0, 13, 0)[j], .22 * go * abs(math.sin(h * 3.6 + j)) - .1); e.rotation_euler = (0, 0, math.pi); S['neck'][j][0].rotation_euler = (0, .05 * math.sin(h * 1.3 + j) + .9 * ease(w[3][7], w[3][10], h) * (j == 0) * (1 - ease(ASIDE - .3, ASIDE + .7, h)), 0)
        for g, n_ in lg: f = h * 3.75 + j * 1.1 + (0, math.pi, math.pi * 1.5, math.pi * .5)[n_]; g.rotation_euler = (0, -.20 * math.sin(f) * go, 0); g.location.z = 11.6 + .9 * max(0, math.cos(f)) * go
    loc, to, lens, foc = camera(t); K.look(S['cam'], tuple(loc), tuple(to), 0, focus=tuple(foc), lens=lens)
