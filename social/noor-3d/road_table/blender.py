"""Small things in The Road: scales, the box of purses that people had left with a man they trusted, every purse laid out to be given back, a meal for neighbours, a belt torn in two that ties up the food for the cave. No person, no hand, no shadow of anybody."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_table', 'cave_table/blender.py'); SHOTS = stage.shots('road', 'table'); SETTINGS = B.SETTINGS; DAY = B.DAY; S_ = stage.soft
B.SHOW.update({'gold2': ('box', 'gold', .75, 66, '', DAY, .24), 'bags': ('box', 'gold', .85, 60, '', DAY, .31), 'coins': ('back', 'gold', .95, 66, '', DAY, .30), 'belt': ('belt', 'gold', .95, 66, '', DAY, .32)})
def build(bpy, ctx):
    st = B.build(bpy, ctx); import town as T, things as I, wear; r = st['r']; x, y, z = st['o']; g = np.random.default_rng(8)
    for name, at, p, k, a in (('lampback', (x - .44, y + .30, z + .010), 14., 1.1, 5.2),): r.group(name, lambda: st['L'].__setitem__(name, r.nt.Lamp(r.K, at, p, len(st['L']) * 2.1, k, a)))
    def cloth(w, d, m, seed, uv):  # a cloth spread on the ground, with a few folds
        U, V = np.meshgrid(np.linspace(-1, 1, 90), np.linspace(-1, 1, 70)); n = T.nz(U * 1.7 + seed, V * 1.7 + seed, 3); return [wear.grid(np.stack([x + U * w / 2 * (1 + .014 * np.sin(V * 5 + seed)), y + V * d / 2 * (1 + .016 * np.sin(U * 6 + seed)), z + .010 + .012 * np.maximum(0, n) * (np.maximum(abs(U), abs(V)) > .5) + .004 * np.sin(U * 9 + V * 5) * np.maximum(abs(U), abs(V)) ** 3], -1), m, False, uv)]
    def strip(P, w, m, z0, fray=0.):  # a long band of woven wool that lies on the ground, with a torn edge
        P = np.array(P, float); k = np.linspace(0, len(P) - 1, 120); xy = np.stack([np.interp(k, range(len(P)), P[:, j]) for j in range(2)], -1); q = np.pad(xy, ((9, 9), (0, 0)), 'edge'); xy = np.stack([np.convolve(q[:, j], np.ones(19) / 19, 'valid') for j in range(2)], -1); d = np.gradient(xy, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; n = np.stack([-d[:, 1], d[:, 0]], -1); s = np.linspace(-1, 1, 9); G = np.zeros((120, 9, 3))
        for j, a in enumerate(s): e = fray * (j == 8) * g.normal(size=120) * .5; G[:, j, :2] = xy + n * (a * w / 2 + e)[:, None]; G[:, j, 2] = z0 + .004 + .003 * np.sin(k * 5 + a * 2) + .004 * (1 - a * a)
        return [wear.grid(G, m, False, (7, 1))]
    # every purse beside the few coins that go with it, a row for each house
    P = cloth(1.26, .86, 'dye-linen', 2., (3, 2)); C_ = ['madder', 'saffron', 'cream', 'indigo', 'rust', 'olive', 'linen', 'teal']; H_ = ['hide', 'hide2', 'dye-linen', 'leather', 'hide3', 'dye-sand']
    for i in range(18): a, b = (i % 6 - 2.5) * .185 + g.normal() * .008, (i // 6 - 1) * .235 - .02 + g.normal() * .008; P += I.pouch((x + a, y + b + .05, z + .016), .86 + .28 * g.random(), H_[i % 6], C_[(i * 3) % 8], i, g.uniform(-30, 30)) + I.coins((x + a + .01, y + b - .065, z + .012), int(g.integers(5, 13)), .030, i)
    r.group('back', lambda: T.put(P, 'back'))
    # food wrapped in a cloth, tied with one half of a belt; the other half lies beside it
    f = z + .014; P = cloth(1.12, .84, 'dye-sand', 5., (3, 2)) + [wear.sack((x + .06, y + .04, f + .085), (.34, .27, .17), 'dye-cream', 6, sag=.25, e=.8)] + I.loaf((x + .36, y - .10, f), .112, 3) + I.loaf((x + .37, y - .09, f + .03), .105, 5, .05) + I.dates((x + .33, y + .17, f), 14, .05, 4, .012) + T.moved(I.waterskin((0, 0, 0), 0, .8), (x - .30, y + .10, f), 24)
    ring = lambda ax, k, w: [(ax(a) + np.array([x + .06, y + .04, f + .085])).tolist() for a in np.linspace(0, 2 * math.pi, 70)]
    for wide, ax in ((0, lambda a: np.array([.188 * math.cos(a), .006 * math.sin(3 * a), .098 * math.sin(a)])), (1, lambda a: np.array([.006 * math.sin(2 * a), .150 * math.cos(a), .098 * math.sin(a)]))): R_ = np.array(ring(ax, 0, 0)); off = np.array([0, .024, 0]) if wide == 0 else np.array([.024, 0, 0]); P.append(wear.grid(np.stack([R_ - off, R_ - off * .3, R_ + off * .3, R_ + off], 1), 'rug', False, (6, 1)))
    P += [wear.sack((x + .06, y + .035, f + .188), (.060, .052, .032), 'dye-madder', 2, sag=0, e=.9)]
    for s_, w_ in ((-1, 0.), (1, .6)):  # the two ends of the knot fall over the bundle
        k = np.linspace(0, 1, 26); cx = x + .06 + s_ * (.02 + .13 * k ** .8); cy = y + .03 - .085 * k; cz = f + .197 + .018 * np.sin(k * 3.1) - .105 * k ** 2.2; sd = np.array([.35 * s_, .94, 0]); C3 = np.stack([cx, cy, cz], -1); P.append(wear.grid(np.stack([C3 + sd * a * .022 + np.array([0, 0, .004 * (1 - abs(a))]) for a in (-1, -.4, .4, 1)], 1), 'rug', False, (1.4, 1)))
    P += strip([(x - .36, y - .30), (x - .20, y - .20), (x - .02, y - .27), (x + .12, y - .20), (x + .20, y - .30), (x + .05, y - .36), (x - .10, y - .35)], .048, 'rug', f + .004, .006); r.group('belt', lambda: T.put(P, 'belt')); return st
_cam = B.cam
def cam(n, u, st):
    x, y, z = st['o']; e = S_(u)
    if n == 'scales': return dict(a=(x + .40, y - .98, z + .218 + .36), b=(x + .24, y - .95, z + .218 + .33), to=(x, y + .02, z + .218 + .24), lens=40, fs=2.4)
    if n == 'gold': return dict(a=(x + .46, y - .86, z + .50), b=(x + .30, y - .80, z + .44), to=(x + .06, y - .02, z + .16), lens=40, fs=2.6)
    if n == 'gold2': return dict(a=(x - .10, y - 1.30, z + .86), b=(x - .05, y - .98, z + .62), to=(x, y, z + .16), lens=34, fs=3.2)
    if n == 'bags': return dict(a=(x - .46, y - .52, z + .40), b=(x + .02, y - .56, z + .42), to=(x - .12, y - .02, z + .17), to2=(x + .14, y - .0, z + .17), lens=42, fs=2.4)
    if n == 'coins': return dict(a=(x - .52, y - .72, z + .34), b=(x + .28, y - .74, z + .38), to=(x - .26, y - .04, z + .03), to2=(x + .18, y - .02, z + .03), lens=36, fs=2.6)
    if n == 'belt': return dict(a=(x - .34, y - .92, z + .44), b=(x - .16, y - .88, z + .40), to=(x + .02, y - .08, z + .07), lens=38, fs=3.2)
    return _cam(n, u, st)
B.cam = cam; frame = B.frame
