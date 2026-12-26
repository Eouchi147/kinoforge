"""Someone you love breaks the dish. Sunan an-Nasa'i 3955 (sahih), Sahih al-Bukhari 5225. The one colour is the red of the crack. The house of the Prophet: an empty room, a bowl, a mat, nobody and nothing that stands for anybody."""
from inkkit import *
SPOT = '#B3282D'; SOURCE = "Sunan an-Nasa'i 3955, Sahih al-Bukhari 5225"; END = '4.2'
CUTS = (.3, 1.5, 2.3, 3.6, 4.5, 5.6)
@stage
def plate_comes(b, K):
    m = tone(K, 'wood.5', .30, bump=(20, .4, .004)); K.lathe('tabletop', [(0, .72), (.62, .72), (.63, .71), (.63, .69), (0, .69)], m, 90); K.box('leg', (.12, .12, .7), m, .01, loc=(0, 0, .34)); slab(K, .70, 6, 6)
    for i in range(5): a = -.9 + i * TAU / 5; x, y = .44 * math.cos(a), .44 * math.sin(a); dish(K, (x, y, .72), .86, .82); loaf(K, (x + .01, y, .729), .055, .60, i); cup(K, (x * .72 + .1 * math.sin(a), y * .72 - .1 * math.cos(a), .72), .9)
    e = dish(K, (0, 0, .722), .92, 1.25); dates(K, 60, .10, (0, 0, .735), .05, 3, .22, 1.2); K.box('tag', (.085, .055, .004), tone(K, 'red', .6), .001, loc=(.02, -.20, .735), rot=(.35, 0, .25)); tube(K, [(.0, -.19, .742), (-.01, -.16, .752), (.02, -.135, .757)], .0018, tone(K, 'iron', .10), 'thread'); sunlight(K, 145, 46, fill=.09)
V('gift', 'plate_comes', ((.15, -.78, 1.62), (0, .02, .72)), ((.10, -.62, 1.50), (0, .01, .72)), (30, 31), spot='tag')
@stage
def fall(b, K):
    tiles_ = blocks(K, (12, 14), .30, .84, (0, .4), 5); W_ = tone(K, 'redline', .3); e, O, D = sherds(K, DISH, CUTS, tone(K, 'plate', .92), (0, 0, .42), .3, 1.35, line_=W_, seed=3); e.rotation_euler = (.62, -.38, .3); g = np.random.default_rng(2)
    for i in range(24): a = g.random() * TAU; dates(K, 1, .001, (.17 * math.cos(a) * g.uniform(.3, 1.5), .15 * math.sin(a) * g.uniform(.3, 1.4), .50 + .30 * g.random()), 0, i, .22, 1.3)
    loaf(K, (.17, .05, .66), .07, .62, 2, rot=(.8, .4, 0)); sunlight(K, 150, 62, fill=.09); return dict(e=e)
@moves
def mv_fall(T, K, k, u): T['e'].location = (0, 0, .50 - .20 * u ** 1.3); T['e'].rotation_euler = (.62 + .15 * u, -.38 - .22 * u, .3)
V('fall', 'fall', ((.12, -.86, .86), (.02, .08, .33)), ((.08, -.76, .76), (.02, .08, .27)), (31, 31), spot='crack')
@stage
def ring(b, K):
    blocks(K, (12, 14), .30, .84, (0, .2), 5); e, O, D = sherds(K, DISH, CUTS, tone(K, 'plate', .95), (0, 0, .0), .3, 1.1, apart=.05, seed=3); [setattr(o, 'rotation_euler', (.05 * d[1], -.05 * d[0], .16 * (-1) ** i)) for i, (o, d) in enumerate(zip(O, D))]; dates(K, 16, .24, (0, 0, .0), 0, 5, .22, 1.2)
    for i, (a, l, m_) in enumerate(((.05, .30, 1), (1.15, .78, 0), (2.25, .16, 1), (3.35, .55, 0), (4.35, .80, 1), (5.35, .30, 0))): x, y = .52 * math.sin(a), -.56 * math.cos(a); (trainers if m_ else shoes)(K, (x, y, 0), a, 1.25 if m_ else 1.4, light=l, seed=i)
    sunlight(K, 140, 58, fill=.10)
V('ring', 'ring', ((.0, -.34, 1.62), (.0, .14, 0)), ((.0, -.28, 1.48), (.0, .12, 0)), (33, 33))
@stage
def shard(b, K): blocks(K, (8, 8), .30, .84, seed=2); e, O, D = sherds(K, DISH, CUTS, tone(K, 'plate', .95), (0, .05, .055), .3, 1.5, apart=.055, seed=3); [setattr(o, 'rotation_euler', (.9 * d[1] - .2, -.9 * d[0], .3 * (-1) ** i)) for i, (o, d) in enumerate(zip(O, D))]; sunlight(K, 118, 24, fill=.05)
V('shout', 'shard', ((.05, -.62, .20), (.0, .05, .08)), ((.02, -.54, .18), (.0, .05, .08)), (33, 33), hz=.4)
@stage
def swept(b, K):
    blocks(K, (8, 8), .30, .84, seed=2); X, Y = np.meshgrid(np.linspace(-1, 1, 120), np.linspace(-1, 1, 120)); R = np.hypot(X, Y); surf(K, 'cloth', X * .30, Y * .26, .004 + .05 * np.clip(R - .72, 0, 1) ** 1.2 * (1 + .6 * np.sin(np.arctan2(Y, X) * 7)) + .012 * noise(X * 4 + 5, Y * 4 + 5, 3, 3), tone(K, 'linen', .74), .003); e, O, D = sherds(K, DISH, CUTS, tone(K, 'plate', .95), (0, 0, .022), .3, 1., apart=.012, seed=3); [setattr(o, 'rotation_euler', (.10 * d[1], -.10 * d[0], .25 * (-1) ** i)) for i, (o, d) in enumerate(zip(O, D))]
    W_ = tone(K, 'handle', .42); K.lathe('stick', [(0, 0), (.012, 0), (.012, 1.2), (0, 1.2)], W_, 20, loc=(.36, .02, .15), rot=(-1.1, .25, 0)); K.box('head', (.26, .05, .06), W_, .01, loc=(.36, .0, .14), rot=(-1.1, 0, .15)); g = np.random.default_rng(4); [tube(K, [(.36 - .12 + i * .008, -.01, .12), (.36 - .125 + i * .0083, -.06, .05), (.36 - .13 + i * .0086 + g.uniform(-.004, .004), -.09, .004)], .0035, tone(K, 'bristle', .30), 'bristle') for i in range(31)]; sunlight(K, 215, 48, fill=.10)
V('cover', 'swept', ((.06, -.52, .60), (.05, .02, .03)), ((.05, -.46, .55), (.05, .02, .03)), (31, 31), spot='cloth')
def room(K, light=.62): slab(K, light, 8, 8, bump=(6, .6, .02)); mud(K, 'clay', (5, .3, 3), (0, 1.5, 0), .70, hole=(.75, 0, .85, 1.85))
@stage
def halves(b, K):
    room(K); e, O, D = sherds(K, BOWL, (.35, 3.45), tone(K, 'turned', .50, bump=(14, .4, .002)), (0, 0, 0), .1, 1.5, apart=.12, seed=6, thick=.009); O[0].rotation_euler = (.25, .1, .3); O[1].rotation_euler = (-.38, .12, -.2); dates(K, 26, .34, (.02, -.10, 0), 0, 5, .20, 1.3); loaf(K, (.30, -.20, .0), .11, .80, 3); sunlight(K, 224, 40, fill=.12)
V('broke', 'halves', ((-.10, -.95, .84), (.04, .16, .06)), ((-.06, -.82, .76), (.04, .15, .06)), (29, 29))
@stage
def fitted(b, K):
    slab(K, .66, 6, 6, bump=(6, .6, .02)); mat_(K, 1.5, 1.2, (0, .1)); m = tone(K, 'turned', .50, bump=(14, .4, .002)); e, O, D = sherds(K, BOWL, (1.35, 4.60), m, (0, 0, .015), 0., 1.55, seed=6, thick=.009, line_=tone(K, 'redline', .3), jag=.07); dates(K, 46, .105, (0, 0, .050), .06, 7, .20, 1.25); sunlight(K, 148, 46, fill=.10); return dict(O=O, D=D, c=[o for o in b.data.objects if o.name.startswith(('crack', 'date'))])
@moves
def mv_fitted(T, K, k, u): t = u * k['secs']; a = .05 * (1 - ease(.5, 1.9, t)); [setattr(o, 'location', (d[0] * a, d[1] * a, 0)) for o, d in zip(T['O'], T['D'])]; [setattr(o, 'hide_render', t < 1.95) for o in T['c']]
V('fitted', 'fitted', ((.02, -.50, .62), (.0, .055, .05)), ((.02, -.43, .55), (.0, .05, .05)), (29, 29), spot='crack')
@stage
def eat(b, K):
    slab(K, .72, 8, 8, bump=(6, .6, .02)); mat_(K, 1.02, 1.62, (0, 0), 0, n=26); e, O, D = sherds(K, BOWL, (1.35, 4.60), tone(K, 'turned', .50, bump=(14, .4, .002)), (0, 0, .015), 0., 1.7, seed=6, thick=.009, line_=tone(K, 'redline', .3), jag=.07); dates(K, 60, .115, (0, 0, .055), .06, 7, .20, 1.2); [loaf(K, (x, y, .014), .08, .74, i) for i, (x, y) in enumerate(((-.30, .10), (.28, .18), (.10, -.32)))]
    for i, (a, l) in enumerate(((.35, .42), (1.35, .20), (2.35, .62), (3.35, .30), (4.35, .50), (5.35, .18))): shoes(K, (.70 * math.sin(a), -.98 * math.cos(a) * (1.0 if abs(math.cos(a)) > .8 else .62), 0), a + .05, 1.25, light=l, seed=i)
    sunlight(K, 142, 50, fill=.10)
V('eat', 'eat', ((.0, -.46, 1.78), (.0, .22, 0)), ((.0, -.38, 1.64), (.0, .19, 0)), (30, 30), spot='crack')
@stage
def two_doors(b, K):
    blocks(K, (16, 16), .46, .86, (0, -2.6), 4); N = tone(K, 'void', .012)
    for x in (-1.15, 1.15): mud(K, 'clay', (2.3, .3, 3.0), (x, 0, 0), .74, hole=(0, 0, .86, 1.85)); K.box('dark', (1.2, .02, 2.2), N, 0, loc=(x, .75, 1.1)); K.box('lintel', (1.15, .34, .10), tone(K, 'beam', .30), .01, loc=(x, -.01, 1.90))
    K.box('roof', (4.8, .5, .20), tone(K, 'clay.74', .74), .04, loc=(0, 0, 3.05)); [K.lathe('beam', [(0, -.3), (.05, -.3), (.05, .05)], tone(K, 'beam', .30), 14, loc=(x, -.1, 2.72), rot=(math.pi / 2, 0, 0)).modifiers.clear() for x in np.arange(-2.1, 2.2, .52)]
    dish(K, (1.10, -.50, .0), .80, 2.0, BOWL, name='bowl', thick=.008); K.box('shelf', (.8, .30, .05), tone(K, 'beam', .30), .008, loc=(-1.15, .30, .80)); e, O, D = sherds(K, BOWL, (1.35, 4.60), tone(K, 'turned', .55), (-1.15, .30, 1.02), 0., 1.6, seed=6, thick=.009, line_=tone(K, 'redline', .3), jag=.07); e.rotation_euler = (1.15, 0, 0); sunlight(K, 232, 42, fill=.14)
V('doors', 'two_doors', ((.30, -3.55, 1.65), (0, 0, 1.30)), ((.18, -3.15, 1.55), (0, 0, 1.24)), (26, 26), spot='crack')
@stage
def rack(b, K):
    slab(K, .7, 6, 6); K.box('back', (3, .05, 3.4), tone(K, 'clay.70', .70), 0, loc=(0, .34, 1.5)); W_ = tone(K, 'plank', .40, bump=(30, .3, .002))
    for r_ in range(5):
        z = .30 + r_ * .42; K.box('shelf', (1.8, .30, .03), W_, .004, loc=(0, .16, z))
        for i in range(5):
            if (r_, i) != (2, 2): dish(K, ((i - 2) * .305, .20, z + .152), .92, 1.0, rot=(1.42, 0, 0))
    sunlight(K, 232, 20, fill=.10)
V('rack', 'rack', ((.10, -1.75, 1.05), (0, .2, 1.24)), ((.05, -1.45, 1.05), (0, .2, 1.18)), (29, 29))
cell(0, '0.0 0.1', 'gift', sea=1.)
cell(1, '0.2 0.3', 'fall', sea=1.)
cell(2, '1.0', 'ring')
ask(5, ('shout', 'SHOUT', 'تصرخ في وجهه'), ('cover', 'COVER FOR THEM', 'تستر عليه'))
cell(8, '2.0 2.1', 'broke')
cell(7, '2.2 2.3', 'fitted', sea=1.)
cell(6, '3.0 3.1 3.2', 'eat', sea=1.)
cell(3, '4.0', 'doors', sea=1.)
cell(4, '4.1', 'rack')
