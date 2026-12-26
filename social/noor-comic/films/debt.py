"""He owes you money, and he is hiding. Sahih Muslim 3006. The one colour is the ink that is wiped away. On the paper stand the words of the man himself, as Muslim has them: so-and-so owed me money."""
from inkkit import *
SPOT = '#4A50A8'; SOURCE = 'Sahih Muslim 3006'; END = '5.1'
DEBT = 'كان لي على فلان بن فلان الحرامي مال'
@stage
def knock(b, K):
    blocks(K, (14, 12), .46, .84, (0, -2.0), 4); hut(K, 0); door(K, (0, -.06, .06), light=.36, seed=5); g = [(-.62, -.55, .9), (-.36, -.78, 2.2)]; e = shoes(K, (0, 0, 0), 0, 1.35, light=.30, seed=5, gap=.0); [setattr(o, 'location', (x + .02, y, 0)) or setattr(o, 'rotation_euler', (0, 0, a)) for o, (x, y, a) in zip([c for c in e.children], [(-.42, -.42, .7), (-.18, -.60, 2.4)])]; sunlight(K, 222, 44, fill=.09)
V('knock', 'knock', ((.25, -2.75, 1.25), (0, 0, .92)), ((.18, -2.35, 1.18), (0, 0, .90)), (30, 30))
@stage
def hid(b, K):
    slab(K, .30, 8, 8); hut(K, 1.7, .30, None); hut(K, .95, .26, (0, 0, 1.15, 2.05), d=.2); K.lathe('rod', [(0, -.72), (.02, -.72), (.02, .72), (0, .72)], tone(K, 'handle', .42), 16, loc=(0, .80, 2.12), rot=(0, math.pi / 2, 0)); T = {}
    X, Z = np.meshgrid(np.linspace(0, 1, 160), np.linspace(0, 1, 50)); T['X'], T['Z'] = X, Z; T['c'] = surf(K, 'curtain', X * 1.2 - .6, X * 0 + .80, Z * 2.05 + .05, tone(K, 'wool', .72), .006); mat_(K, 1.0, .7, (.1, -.10), .05, .70, .36, 12); cup(K, (-.10, -.12, .012), 1.4, handle=False); cup(K, (.02, -.30, .035), 1.4, handle=False, tea=False).rotation_euler = (1.45, 0, .8); sunlight(K, 214, 34, fill=.05); return T
@moves
def mv_hid(T, K, k, u):
    t = u * k['secs']; X, Z = T['X'], T['Z']; s = math.exp(-t * .55); y = .80 + .045 * np.sin(X * 46 + .8 * np.sin(Z * 3)) + .10 * s * np.sin(X * 5 - t * 3.2) * (1 - Z); v = np.stack([X * 1.2 - .6 + .06 * s * np.sin(t * 3.2) * (1 - Z), y, Z * 2.05 + .05], -1).astype(np.float32); T['c'].data.vertices.foreach_set('co', v.reshape(-1)); T['c'].data.update()
V('hid', 'hid', ((.12, -2.0, 1.15), (0, .8, .98)), ((.10, -1.7, 1.10), (0, .8, .96)), (31, 31))
@stage
def ajar(b, K): blocks(K, (14, 12), .46, .84, (0, -2.0), 4); hut(K, 0); K.box('dark', (1.3, .02, 2.2), tone(K, 'void', .012), 0, loc=(0, .7, 1.1)); T = dict(d=door(K, (0, -.06, .06), light=.36, seed=5, ajar=.3)); sunlight(K, 222, 44, fill=.09); return T
@moves
def mv_ajar(T, K, k, u): swing(K, T['d'], .06 + .42 * ease(.2, 1.8, u * k['secs']))
V('ajar', 'ajar', ((.10, -1.35, 1.35), (.0, 0, 1.55)), ((.08, -1.18, 1.32), (.0, 0, 1.52)), (31, 31))
@stage
def flat(b, K): blocks(K, (8, 8), .36, .84, seed=3); purse(K, (0, 0, .0), .4, 1.5, shut=False, light=.40, fill=1).scale = (1.5, 1.6, .55); [coin(K, (x, y, .003), (0, 0, 0), s=1.5) for x, y in ((.20, -.09),)]; tube(K, [(-.10, -.16, .004), (-.02, -.24, .004), (.06, -.19, .004), (.12, -.25, .004), (.20, -.21, .004)], .003, tone(K, 'twine', .62), 'string'); sunlight(K, 142, 40, fill=.09)
V('flat', 'flat', ((.03, -.46, .52), (.01, .02, .02)), ((.02, -.39, .46), (.01, .02, .02)), (31, 31))
@stage
def take(b, K): slab(K, .40, 5, 5); K.lathe('beam', [(0, -.30), (.010, -.30), (.012, 0), (.010, .30), (0, .30)], tone(K, 'iron', .10), 16, loc=(0, .06, .46), rot=(0, math.pi / 2 - .16, 0)); K.box('stand', (.03, .03, .46), tone(K, 'iron', .10), .004, loc=(0, .08, .23)); K.box('foot', (.24, .16, .03), tone(K, 'iron', .10), .006, loc=(0, .08, .015)); [(dish(K, (x, .06, z), .84, .9), [tube(K, [(x + .29 * 0, .06, .46 + (.048 if x < 0 else -.048)), (x + .10 * math.cos(a), .06 + .10 * math.sin(a), z + .02)], .0022, tone(K, 'twine', .62), 'chain', sharp=True) for a in (.5, 2.6, 4.7)]) for x, z in ((-.295, .24), (.295, .10))]; [coin(K, (.295 + .05 * math.cos(i * 2.4) * (i % 5) / 4, .06 + .05 * math.sin(i * 2.4) * (i % 5) / 4, .108 + i * .004), (.1, .1, i), s=1.5) for i in range(16)]; sunlight(K, 146, 40, fill=.08)
V('take', 'take', ((.05, -.92, .42), (.0, .05, .27)), ((.04, -.82, .40), (.0, .05, .27)), (34, 34))
def desk(K, seed=4, **k): slab(K, .40, 5, 5); [K.box('plank', (3, .155, .03), tone(K, f'plank{v}', v, bump=(30, .3, .002)), .004, loc=(0, i * .16 - .9, -.016)) for i, v in enumerate((.30, .24, .34, .27) * 4)]
def pen(K, loc, rot): return tube(K, [(-.10, 0, 0), (0, 0, 0), (.10, 0, 0)], .0045, tone(K, 'reed', .66), 'reed', loc=loc, rot=(0, 0, rot))
def inkpot(K, loc): K.lathe('pot', [(0, 0), (.032, 0), (.040, .014), (.034, .036), (.018, .044), (.020, .050), (.014, .050), (.012, .040)], tone(K, 'pot.5', .5), 50, loc=loc); K.lathe('ink', [(0, .040), (.013, .040)], tone(K, 'void', .012), 30, loc=loc)
@stage
def free(b, K): desk(K); written(K, (0, 0, 0), DEBT, .30, .30, 178, .06, top=.10); smear(K, (.0, .080, .012), .28, .085, .06 + .02); smear(K, (.01, -.010, .012), .28, .080, .06 - .02, seed=4); smear(K, (.05, -.092, .012), .21, .075, .06 + .01, seed=6); sunlight(K, 146, 46, fill=.09)
V('free', 'free', ((.02, -.24, .44), (.0, .03, 0)), ((.02, -.20, .40), (.0, .03, 0)), (31, 31), spot='!smear', ex=-.5)
@stage
def oath(b, K): desk(K); written(K, (0, .02, 0), DEBT, .34, .44, 178, -.05, top=.07); inkpot(K, (.26, .17, 0)); pen(K, (.24, -.02, .006), 1.25); s = land(K); return dict(o=[s.stone((.052, .044, .030), 3 + i * 4, 'pebble', loc=(-.09 + i * .09, -.27 + .01 * (i % 2), .012), rot=(0, 0, i)) for i in range(3)], l=sunlight(K, 146, 44, fill=.09))
@moves
def mv_oath(T, K, k, u): t = u * k['secs']; [(setattr(o, 'hide_render', t < x), setattr(o, 'location', (-.09 + i * .09, -.27 + .01 * (i % 2), .012 + .10 * (1 - ease(x, x + .3, t))))) for i, (o, x) in enumerate(zip(T['o'], (1.0, 1.9, 2.8)))]
V('oath', 'oath', ((.02, -.40, .74), (.02, .05, 0)), ((.02, -.34, .67), (.02, .04, 0)), (32, 32), ex=-1.1)
@stage
def wiped(b, K): desk(K); written(K, (0, .02, 0), DEBT, .34, .44, 178, -.05, top=.07); inkpot(K, (.26, .17, 0)); pen(K, (.24, -.02, .006), 1.25); T = dict(s=[smear(K, (.13, .150, .012), .30, .092, -.03), smear(K, (.13, .050, .012), .29, .092, -.07, seed=4), smear(K, (.13, -.050, .012), .24, .088, -.05, seed=6)]); [setattr(v, 'co', v.co) for v in ()]; sunlight(K, 146, 44, fill=.09); return T
@moves
def mv_wiped(T, K, k, u):
    t = u * k['secs']
    for i, o in enumerate(T['s']): g = ease(.9 + i * .75, 1.5 + i * .75, t); w = (.30, .28, .20)[i]; o.scale = (max(g, .001), 1, 1); o.location[0] = .145 - w * g / 2; o.hide_render = g < .01
V('wiped', 'wiped', ((.02, -.36, .67), (.02, .06, 0)), ((.01, -.26, .54), (.01, .08, 0)), (32, 32), spot='!smear', ex=-1.1)
@stage
def gofree(b, K):
    slab(K, .46, 8, 8); hut(K, 1.2, .34); L = tone(K, 'lamplit', .95, emit=1.); door(K, (0, 1.16, .05), light=.30, step=False, ajar=1.45); s = land(K); s.sand(steps((.05, 1.9), (.9, 30), 60, .1), ripple=1.2, dunes=1.4, seed=14, z=-.16, at=(0, 6), n=800); K.mesh('beamlight', [(-.45, 1.0, .004), (.47, 1.0, .004), (1.05, -1.5, .004), (-1.05, -1.5, .004)], [(0, 1, 2, 3)], L); e = K.empty('note', (.05, .10, .008)); paper(K, (0, 0, 0), .30, .38, .3, seed=3, par=e); smear(K, (.0, .06, .014), .20, .05, .3, par=e); e.scale = (1.7,) * 3; sunlight(K, 60, 40, fill=.05)
V('gofree', 'gofree', ((.08, -1.8, 1.25), (.0, 1.0, .80)), ((.05, -1.5, 1.20), (.0, 1.0, .80)), (30, 30), spot='!smear', sky='paper')
@stage
def shade(b, K):
    s = land(K); s.sand(steps((-6, -3.8), (-.4, .1), 26, .05), ripple=1.6, dunes=1.4, seed=6, n=900); g = np.random.default_rng(3); z = float(s.ground(0, 2.0)); th, v = np.meshgrid(np.linspace(0, TAU, 40), np.linspace(0, 1, 60)); r = .30 - .12 * v + .16 * np.exp(-v * 9); surf(K, 'trunk', r * np.cos(th) * (1 + .1 * np.sin(4 * th + 6 * v)) + .35 * v ** 2, 2.0 + r * np.sin(th), z + v * 2.7 - .1, tone(K, 'bark', .34, bump=(12, .7, .03)))
    for i in range(9): a = i * TAU / 9; tube(K, [(.33, 2.0, z + 2.3), (.33 + .9 * math.cos(a), 2 + .9 * math.sin(a), z + 3.0), (.33 + 2.2 * math.cos(a), 2 + 2.2 * math.sin(a), z + 3.4 + .2 * math.sin(i * 3))], .06, tone(K, 'bark', .34), 'branch')
    m = tone(K, 'leaf', .30); V_, F = [], []
    for i in range(5200): a = g.random() * TAU; q = 2.9 * math.sqrt(g.random()); h = 3.45 + .75 * math.sqrt(max(0, 1 - (q / 3) ** 2)) * g.uniform(-.25, 1); c = np.array([.33 + q * math.cos(a), 2 + q * math.sin(a), z + h]); u, w = g.normal(0, 1, 3), g.normal(0, 1, 3); u /= np.linalg.norm(u); w /= np.linalg.norm(w); n = len(V_); V_ += [c - u * .10, c + w * .045, c + u * .10, c - w * .045]; F.append((n, n + 1, n + 2, n + 3))
    K.mesh('leaf', V_, F, m, False); mat_(K, 1.6, 1.0, (.2, .75), .1, .70, .40, 14).location[2] = z + .03; K.lathe('jug', [(0, 0), (.07, 0), (.12, .09), (.11, .18), (.05, .27), (.06, .33)], tone(K, 'pot.5', .5), 60, loc=(.75, .9, z + .04)); sunlight(K, 168, 66, fill=.12)
V('shade', 'shade', ((-.6, -6.4, 1.7), (.2, 2, 1.75)), ((-.4, -5.4, 1.6), (.2, 2, 1.72)), (33, 33), sky='paper')
@stage
def clean(b, K):
    slab(K, .84, 8, 8, bump=(5, .4, .02)); paper(K, (0, 0, 0), .40, .52, .10, seed=3); smear(K, (.02, .10, .014), .27, .045, .10); palm(K, (-1.75, 1.45, 0), 2.6, 5, fronds=7, light=.4); inkpot(K, (.36, .02, 0)); pen(K, (.33, -.20, .006), 1.0); sunlight(K, 146, 58, fill=.14)
V('clean', 'clean', ((.02, -.62, 1.02), (.03, .10, 0)), ((.02, -.54, .92), (.03, .09, 0)), (30, 30), spot='!smear')
cell(6, '0.0 0.1', 'knock')
cell(7, '0.2 0.3', 'hid')
cell(8, '1.0 1.1 1.2', 'ajar flat', cut=.60, when='1.0 1.2')
ask(5, ('take', 'MAKE HIM PAY', 'تُلزمه بالدفع'), ('free', 'LET IT GO', 'تُسقط الدَّين عنه'))
cell(4, '3.0 3.1', 'oath')
cell(3, '3.2', 'wiped', sea=1.)
cell(0, '3.3', 'gofree', sea=1.)
cell(1, '4.0 4.1 4.2', 'shade')
cell(2, '5.0', 'clean', sea=1.)
