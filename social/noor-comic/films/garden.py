"""Give away the one thing you love most. Sahih al-Bukhari 1461, Qur'an 3:92. The one colour is the green of that garden."""
from inkkit import *
SPOT = '#4E9A4B'; SOURCE = "Sahih al-Bukhari 1461, Qur'an 3:92"; END = '5.0 5.1'
VERSE = dict(after=1, file='003092', a=.55, b=9.75, ar='لَن تَنَالُوا۟ ٱلْبِرَّ حَتَّىٰ تُنفِقُوا۟ مِمَّا تُحِبُّونَ', en='Never will you attain the good [reward] until you spend [in the way of Allah] from that which you love.', ref="Qur'an 3:92")
def orchard(K, green, seed=3, x=5, y=5, gap=3.1, wall=True, skip=(), hh=(3.6, 4.8)):
    g = np.random.default_rng(seed); w, d = (x + .2) * gap / 2, (y + .2) * gap / 2
    for i in range(x):
        for j in range(y):
            if (i, j) in skip: continue
            palm(K, ((i - (x - 1) / 2) * gap + g.uniform(-.4, .4), (j - (y - 1) / 2) * gap + g.uniform(-.4, .4), 0), g.uniform(*hh), i * 7 + j + seed, light=.5, name='green' if green else 'frond', fronds=16)
    if wall: m = 'clay'; [mud(K, m, q, l, .74, rot=r) for q, l, r in (((2 * w, .3, 1.3), (0, d, 0), 0), ((2 * d, .3, 1.3), (-w, 0, 0), math.pi / 2), ((2 * d, .3, 1.3), (w, 0, 0), math.pi / 2), ((w - .7, .3, 1.3), (-(w + .7) / 2, -d, 0), 0), ((w - .7, .3, 1.3), ((w + .7) / 2, -d, 0), 0))]
    return w, d
@stage
def many(b, K):
    s = land(K); s.sand((), ripple=.5, dunes=.8, seed=8, n=700); g = np.random.default_rng(2)
    for i in range(46): x, y = g.uniform(-11, 11), 1.5 + 26 * g.random() ** 1.3; palm(K, (x, y, float(s.ground(x, y)) - .1), g.uniform(4.2, 6.2), i, fronds=14, light=.45)
    palm(K, (-1.55, .2, -.1), 5.0, 77, fronds=22, light=.45); palm(K, (1.9, 1.0, -.1), 4.6, 78, fronds=22, light=.45); sunlight(K, 150, 38, fill=.12)
V('many', 'many', ((.2, -6.4, 1.6), (.1, 6, 3.7)), ((.1, -5.2, 1.6), (.1, 6, 3.6)), (26, 26), sky='paper')
@stage
def one(b, K): slab(K, .84, 60, 60, bump=(2, .3, .03)); orchard(K, True, skip=((2, 1),)); well(K, (0, -3.0), 1.0); sunlight(K, 150, 46, fill=.12)
V('one', 'one', ((-3.0, -16.5, 15.5), (0, .8, .4)), ((-1.8, -15.0, 14.2), (0, .8, .4)), (32, 32), spot='!green')
@stage
def cupwell(b, K):
    slab(K, .84, 14, 14, bump=(4, .4, .02)); well(K, (0, .55), .62); d = dish(K, (-.02, -.30, .595), .55, .9, BOWL, name='bowl', thick=.008); K.lathe('pool', [(0, .055), (.108, .055)], tone(K, 'pool', .85), 60, loc=(-.02, -.30, .588)).scale = (.9, .9, .9); K.lathe('bucket', [(0, 0), (.11, 0), (.15, .24), (.145, .24), (.10, .02)], tone(K, 'plank', .40), 40, loc=(.62, -.36, 0)); rope(K, [(.62, -.36, .24), (.74, -.58, .02), (.95, -.70, .015), (.72, -.90, .015), (.50, -.80, .015)], .013); [palm(K, (x, y, 0), h, i, light=.5, name='frond') for i, (x, y, h) in enumerate(((-2.6, 3.4, 4.4), (.2, 5.0, 4.8), (2.9, 3.6, 4.2), (-.9, 7.5, 5), (4.6, 7, 5)))]; sunlight(K, 214, 48, fill=.10)
V('cupwell', 'cupwell', ((.20, -1.75, 1.52), (.05, .40, .62)), ((.14, -1.50, 1.42), (.05, .40, .60)), (28, 28), sky='paper')
@stage
def verse(b, K): slab(K, .60, 60, 60); orchard(K, False, 5, 7, 3, wall=False, hh=(3.0, 4.6)); sunlight(K, 35, 24, fill=.03)
V('verse', 'verse', ((.0, -15., 1.7), (.0, 6, 7.4)), ((.0, -13.8, 1.7), (.0, 6, 7.2)), (31, 31), sky='paper')
@stage
def keep(b, K):
    slab(K, .84, 14, 14, bump=(4, .4, .02)); mud(K, 'clay', (9, .35, 2.1), (0, 0, 0), .74, hole=(0, 0, 1.0, 1.9)); door(K, (0, -.02, .02), light=.34, seed=4, step=False); K.box('bolt', (.42, .06, .09), tone(K, 'iron', .10), .01, loc=(.42, -.10, 1.02)); [palm(K, (x, 2.2 + abs(x) * .3, 0), 3.4 + .3 * (i % 2), i, light=.5, fronds=18) for i, x in enumerate((-2.2, -.4, 1.5))]; sunlight(K, 214, 48, fill=.10)
V('keep', 'keep', ((.25, -3.4, 1.35), (0, 0, 1.55)), ((.18, -3.0, 1.30), (0, 0, 1.55)), (30, 30), sky='paper')
@stage
def give(b, K):
    slab(K, .84, 40, 40, bump=(3, .4, .03)); mud(K, 'clay', (3.4, .35, 2.1), (-2.25, 0, 0), .74); mud(K, 'clay', (3.4, .35, 2.1), (2.25, 0, 0), .74); door(K, (0, -.02, .02), light=.34, seed=4, step=False, ajar=1.5); g = np.random.default_rng(5); [palm(K, (g.uniform(-3.6, 3.6), 1.8 + i * .7, 0), g.uniform(3.2, 4.2), i, light=.5, name='green', fronds=18) for i in range(14)]; sunlight(K, 214, 48, fill=.12)
V('give', 'give', ((.25, -3.4, 1.35), (0, 0, 1.55)), ((.18, -3.0, 1.30), (0, 0, 1.55)), (30, 30), spot='!green')
@stage
def key(b, K):
    slab(K, .84, 6, 6); mat_(K, 1.2, .9, (0, .1), .06, .70, .36, 14); key_(K, (0, -.02, .022), .5, 2.6)
    u = np.linspace(0, 1, 26)
    for i in range(1, 25):  # a palm leaf laid beside it, green
        x, y = -.30 + .62 * u[i], .20 + .06 * math.sin(u[i] * 3); w = .11 * math.sin(math.pi * min(1, u[i] ** .6 * .95)); K.mesh('green', [(x, y, .02), (x + .012, y, .02), (x + .06, y + w, .028)], [(0, 1, 2)], tone(K, 'green0.5', .5), False); K.mesh('green', [(x, y, .02), (x + .012, y, .02), (x + .06, y - w, .024)], [(0, 1, 2)], tone(K, 'green0.5', .5), False)
    sunlight(K, 146, 46, fill=.09)
V('key', 'key', ((.02, -.42, .82), (.0, .09, .0)), ((.02, -.36, .74), (.0, .09, .0)), (30, 30), spot='!green')
@stage
def shared(b, K):
    slab(K, .84, 60, 60, bump=(2, .3, .03)); w, d = orchard(K, True, 3, 5, 4, wall=True); [K.box('path', q, tone(K, 'path', .95), 0, loc=l) for q, l in (((.7, 2 * d + 7, .02), (0, -3.4, .012)), ((2 * w, .7, .02), (0, 0, .013)))]
    for i, (x, y) in enumerate(((-6.6, -11.2), (0, -12.4), (6.6, -11.2))): house(K, (x, y + 1.6, 0), 3.6, 2.8, 2.6, 0, doorat=0, wins=((-1.2, 1.7), (1.2, 1.7)), seed=i, beams=False); K.box('path', (.7, 3.6 if i != 1 else 1.6, .02), tone(K, 'path', .95), 0, loc=(x, -8.2 if i != 1 else -8.6, .014))
    K.box('path', (13.9, .7, .02), tone(K, 'path', .95), 0, loc=(0, -7.8, .015)); sunlight(K, 214, 46, fill=.12)
V('shared', 'shared', ((-2.0, -22.5, 16.0), (0, -3.6, 0)), ((-1.2, -20.8, 15.0), (0, -3.6, 0)), (41, 41), spot='!green')
cell(0, '0.0', 'many')
cell(1, '0.1 0.2', 'one', sea=1.)
cell(2, '0.3', 'cupwell')
cell(5, '1.0 v', 'verse')
cell(4, '2.0 2.1 2.2', 'key', sea=1.)
ask(3, ('keep', 'KEEP IT', 'تحتفظ به'), ('give', 'GIVE IT AWAY', 'تتصدّق به'))
cell(6, '3.0 3.1', 'gate', sea=1.)
cell(7, '4.0 4.1', 'doors')
cell(8, '4.2 4.3', 'shared', sea=1.)
@stage
def gate(b, K):
    slab(K, .84, 40, 40, bump=(3, .4, .03)); mud(K, 'clay', (5, .35, 2.3), (-3.1, 0, 0), .74); mud(K, 'clay', (5, .35, 2.3), (3.1, 0, 0), .74); K.box('lintel', (1.9, .42, .16), tone(K, 'beam', .30), .02, loc=(0, 0, 2.36)); K.box('paving', (1.1, 14, .02), tone(K, 'path', .95), 0, loc=(0, 6.8, .012)); g = np.random.default_rng(5)
    for j in range(6): [palm(K, (sx * g.uniform(1.4, 1.9), 1.6 + 2.3 * j, 0), g.uniform(3.6, 4.4), j * 2 + (sx > 0), light=.5, name='green', fronds=18) for sx in (-1, 1)]
    well(K, (0, 8.5), .8); sunlight(K, 205, 50, fill=.12)
V('gate', 'gate', ((.10, -4.4, 1.50), (0, 1, 1.95)), ((.05, -2.9, 1.50), (0, 1, 1.9)), (32, 32), spot='!green', hz=.5)
@stage
def doors(b, K):
    blocks(K, (24, 14), .55, .86, (0, -3.2), 4); [house(K, ((i - 1) * 2.6, .3 * abs(i - 1), 0), 2.5, 2.7 + .3 * (i % 2), 3, 0, doorat=0, wins=(), seed=i + 3) for i in range(3)]
    for i in range(3): x = (i - 1) * 2.6; q = K.empty('bunch', (x - .30, .3 * abs(i - 1) - .42, .03)); dates(K, 34, .19, (0, 0, .02), .12, i, .20, 2.4, par=q); dish(K, (0, 0, 0), .84, 2.1, par=q)
    sunlight(K, 228, 44, fill=.12)
V('doors', 'doors', ((.35, -4.9, 1.75), (0, 0, 1.45)), ((.25, -4.4, 1.7), (0, 0, 1.42)), (28, 28))
