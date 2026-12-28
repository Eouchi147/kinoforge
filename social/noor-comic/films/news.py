"""The city whispers about a woman, she is your rival, and you are asked what you know. Sahih al-Bukhari 4750, Qur'an 24:12. The one colour is the thread of the whispers, going from window to window. Doors and windows only: nobody is drawn."""
from inkkit import *
SPOT = '#7A4FA0'; SOURCE = "Sahih al-Bukhari 4750, Qur'an 24:12"; END = '4.2'
VERSE = dict(after=3, file='024012', a=.2, b=23.1, ar='لَّوْلَآ إِذْ سَمِعْتُمُوهُ ظَنَّ ٱلْمُؤْمِنُونَ وَٱلْمُؤْمِنَٰتُ بِأَنفُسِهِمْ خَيْرًۭا وَقَالُوا۟ هَٰذَآ إِفْكٌۭ مُّبِينٌۭ', en='Why, when you heard it, did not the believing men and believing women think good of one another and say, "This is an obvious falsehood"?', ref="Qur'an 24:12")
def thread(K, a, b, sag=.10, r=.008, name='thread', n=9, seed=1): a, b = np.array(a, float), np.array(b, float); return tube(K, [tuple(a + (b - a) * q - np.array([0, 0, sag * 4 * q * (1 - q)])) for q in np.linspace(0, 1, n)], r, tone(K, 'hot', .4), name, None, 4)
def street(K, lit=(), n=5, doors=True, w=1.75):
    """a street of houses facing each other; returns the places of their windows"""
    slab(K, .30, 16, 60, bump=(4, .4, .02)); W = []
    for i in range(n):
        y = .6 + 2.9 * i
        for d in (-1, 1): yy = y + (.9 if d > 0 else 0); q = i * 2 + (d > 0); house(K, (d * w, yy, 0), 2.7, 3.0 + .5 * ((i + (d > 0)) % 2), 3, -d * math.pi / 2, light=.40, lit=(0, 1) if q in lit else (), doorat=0 if doors else None, wins=((-.92, 1.85), (.92, 1.85)), seed=q); W += [(d * (w - .04), yy - .92, 1.85), (d * (w - .04), yy + .92, 1.85)]
    return W
def pairs(W, m, seed=5, far=4.2):
    g = np.random.default_rng(seed); O = []
    while len(O) < m:
        i, j = g.integers(0, len(W), 2)
        if W[i][0] * W[j][0] < 0 and abs(W[i][1] - W[j][1]) < far: O.append((i, j))
    return O
@stage
def web(b, K):
    W = street(K, range(10)); g = np.random.default_rng(6); T = [thread(K, (W[i][0], W[i][1] + g.uniform(-.2, .2), W[i][2] + g.uniform(-.5, 1.1)), (W[j][0], W[j][1] + g.uniform(-.2, .2), W[j][2] + g.uniform(-.5, 1.1)), .04 + .03 * (k % 4), .011) for k, (i, j) in enumerate(pairs(W, 46))]; moonlit(K); return dict(o=T)
def moonlit(K, p=1.5, f=.05): return sunlight(K, 232, 56, p, fill=f)
@moves
def mv_web(T, K, k, u): t = u * k['secs']; [(setattr(o.data, 'bevel_factor_end', max(.001, ease(.15 + i * .055, .70 + i * .055, t))), setattr(o, 'hide_render', t < .15 + i * .055)) for i, o in enumerate(T['o'])]
V('web', 'web', ((.10, -2.0, 1.45), (.0, 5, 1.75)), ((.08, -1.3, 1.45), (.0, 5, 1.70)), (27, 27), spot='!thread', sky='black', hz=.36)
@stage
def rivals(b, K):
    """a row of doors in one wall: a street full of neighbours"""
    blocks(K, (26, 10), .46, .62, (0, -2.0), 4); mud(K, 'clay', (18, .3, 3.4), (0, 0, 0), .62); [door(K, (x, -.18, .06), light=l, seed=i + 3) for i, (x, l) in enumerate(((-3.3, .5), (-1.95, .24), (-.65, .62), (.65, .34), (1.95, .70), (3.3, .28)))]; N = tone(K, 'void', .012); [K.box('hatch', (.34, .03, .40), N, 0, loc=(x, -.165, 2.74)) for x in (-2.6, -1.3, 0, 1.3, 2.6)]; [jar(K, (x, -.52, 0), h, l) for x, h, l in ((-1.30, .52, .5), (1.30, .46, .62))]; sunlight(K, 222, 46, fill=.09)
V('rivals', 'rivals', ((-.70, -4.4, 1.35), (-.15, 0, 1.50)), ((.10, -4.0, 1.30), (.15, 0, 1.50)), (35, 35))
@stage
def sill(b, K):
    """your own window: the thread has come as far as your sill, and its end is loose"""
    B = tone(K, 'beam', .30); mud(K, 'clay', (5, .34, 5), (0, .17, -1.4), .46, hole=(0, 1.55, 1.10, 1.45)); K.box('board', (1.30, .52, .07), tone(K, 'sill', .74), .012, loc=(0, .06, .13)); [K.box('jamb', q, B, .006, loc=l) for q, l in (((.07, .12, 1.4), (-.52, .10, .86)), ((.07, .12, 1.4), (.52, .10, .86)), ((1.11, .12, .07), (0, .10, 1.55)))]; [K.box('leaf_', (.50, .035, 1.34), tone(K, 'shutter', .50), .004, loc=(d * .80, -.12 + 0 * d, .86), rot=(0, 0, d * -.25)) for d in (-1, 1)]
    s = land(K); [house(K, (x, 9 + abs(x) * .3, -2.6), 2.4, 2.6 + .5 * (i % 2), 2, 0, light=.34, lit=(0, 1), doorat=None, wins=((-.55, 1.7), (.55, 1.7)), beams=False, seed=i) for i, x in enumerate((-3.0, -.4, 2.3))]
    P = [(-.6, 8.4, .2), (-.35, 5, .10), (-.12, 2.2, .45), (.02, .60, .40), (.03, .22, .20), (.02, .02, .182), (-.10, -.10, .180), (-.02, -.17, .180), (.16, -.12, .180), (.26, -.16, .180), (.31, -.21, .10), (.30, -.23, -.10)]; tube(K, line(P, 160), .0085, tone(K, 'hot', .4), 'thread', None, 5); sunlight(K, 200, 50, 1.9, fill=.07)
V('sill', 'sill', ((.04, -1.85, 1.02), (.0, .2, .62)), ((.03, -1.60, .98), (.0, .2, .60)), (31, 31), spot='!thread', sky='black')
def wrapped(K, n=34, seed=3, off=()):
    """one door crossed by threads from every side"""
    slab(K, .30, 8, 8); hut(K, 0, .40, None); door(K, (0, -.18, .05), light=.62, seed=4); g = np.random.default_rng(seed); O = []; B = tone(K, 'iron', .10)
    for i in range(n):
        s = i % 2 * 2 - 1; a, b_ = (s * g.uniform(.62, .95), -.27, g.uniform(.2, 2.35)), (-s * g.uniform(.62, .95), -.27, g.uniform(.2, 2.35)); y = -.265 - .0035 * i; O.append(thread(K, (a[0], y, a[2]), (b_[0], y, b_[2]), .02 + .05 * g.random(), .0095)); [K.lathe('nail', [(0, 0), (.016, 0), (.016, .012), (0, .016)], B, 12, loc=(q[0], -.17 - .004 * i if False else y, q[2]), rot=(math.pi / 2, 0, 0)) for q in (a, b_)]
    return O
@stage
def closed(b, K): T = wrapped(K); sunlight(K, 222, 46, 2.0, fill=.07); return dict(o=T)
@moves
def mv_closed(T, K, k, u): t = u * k['secs']; [(setattr(o.data, 'bevel_factor_end', max(.001, ease(.05 + i * .06, .45 + i * .06, t))), setattr(o, 'hide_render', t < .05 + i * .06)) for i, o in enumerate(T['o'])]
V('closed', 'closed', ((.10, -2.6, 1.30), (0, 0, 1.10)), ((.06, -2.2, 1.28), (0, 0, 1.12)), (31, 31), spot='!thread')
@stage
def tie(b, K):
    """your word: one more thread, tied"""
    mud(K, 'clay', (5, .3, 4), (0, .15, -2), .46); B = tone(K, 'iron', .10); g = np.random.default_rng(4)
    for i in range(12): z = -.42 + i * .075; thread(K, (-1.3, -.09 - .004 * i, z + g.uniform(-.2, .2)), (1.3, -.09 - .004 * i, z + g.uniform(-.2, .2)), .03, .0085)
    K.lathe('nail', [(0, 0), (.020, 0), (.018, .16), (.046, .165), (.046, .185), (0, .195)], B, 24, loc=(0, 0, .02), rot=(math.pi / 2, 0, 0)); t = np.linspace(0, TAU * 3.2, 90); tube(K, np.r_[np.array([(-1.3, -.16, .34), (-.5, -.16, .16), (-.12, -.155, .05)]), np.array([((.060 + .004 * math.sin(a * .4)) * math.cos(a + 2.2), -.150 + .012 * a / TAU, .02 + (.060 + .004 * math.sin(a * .4)) * math.sin(a + 2.2)) for a in t]), np.array([(.13, -.17, -.05), (.20, -.20, -.14), (.17, -.20, -.23), (.22, -.20, -.30)])], .0095, tone(K, 'hot', .4), 'thread', None, 4); sunlight(K, 222, 46, fill=.09)
V('tie', 'tie', ((.05, -1.35, .10), (0, 0, .0)), ((.04, -1.2, .10), (0, 0, .0)), (34, 34), spot='!thread')
@stage
def drop(b, K):
    """no word: the thread is cut, and lies on the ground"""
    blocks(K, (8, 8), .36, .84, seed=3); e = K.empty('sc', (.20, -.02, .012)); e.rotation_euler = (0, 0, .5); D = tone(K, 'iron.2', .20)
    for d in (-1, 1):
        q = K.empty('hf', (0, 0, .004 * (d > 0)), par=e); q.rotation_euler = (0, 0, d * .30); K.flat('blade', [[(-.012, -.01), (.012, -.01), (.016, .10), (.004, .21), (-.004, .21), (-.012, .10)]], .005, .001, D, par=q); tube(K, [(.0, -.01, 0), (d * .012, -.06, 0), (d * .030, -.09, 0)], .0065, D, 'blade', q); tube(K, [(d * .045 + .028 * math.cos(a), -.125 + .038 * math.sin(a), 0) for a in np.linspace(0, TAU, 24, endpoint=False)], .0065, D, 'blade', q, cyc=True)
    K.lathe('pin', [(0, 0), (.009, 0), (.009, .012), (0, .013)], tone(K, 'pinl', .8), 16, par=e); M = tone(K, 'hot', .4); tube(K, line([(-.62, .30, .006), (-.40, .16, .006), (-.30, .22, .006), (-.20, .10, .006), (-.30, .0, .006), (-.18, -.10, .006), (-.06, -.02, .006), (.0, -.13, .006)], 120), .0075, M, 'thread', None, 5); tube(K, line([(.10, -.20, .006), (.20, -.22, .006), (.28, -.16, .006), (.40, -.22, .006), (.62, -.14, .006)], 90), .0075, M, 'thread', None, 5); sunlight(K, 142, 44, fill=.09)
V('drop', 'drop', ((.02, -.62, .72), (.02, .0, 0)), ((.02, -.54, .65), (.02, .0, 0)), (34, 34), spot='!thread')
@stage
def shutters(b, K):
    """ears and eyes protected: the window is closed, the threads pass by outside"""
    B = tone(K, 'beam', .30); mud(K, 'clay', (7, .3, 6), (0, .15, -2.4), .56); K.box('board', (1.25, .22, .06), tone(K, 'sill', .74), .01, loc=(0, -.10, .10)); K.box('jamb', (1.20, .10, .08), B, .006, loc=(0, -.05, 1.44)); T = []
    for d in (-1, 1):
        h = K.empty('hg', (d * .55, -.06, .78)); K.box('leaf_', (.54, .04, 1.24), tone(K, 'shutter', .62, bump=(30, .3, .002)), .004, loc=(-d * .275, 0, 0), par=h); [K.box('slat', (.44, .022, .055), tone(K, 'slat', .34), .003, loc=(-d * .275, -.028, -.52 + i * .115), rot=(.5, 0, 0), par=h) for i in range(10)]; K.lathe('knob', [(0, 0), (.012, 0), (.012, .03), (.022, .035), (.022, .05), (0, .055)], tone(K, 'iron', .10), 20, loc=(-d * .50, -.02, 0), rot=(math.pi / 2, 0, 0), par=h); T.append((h, d))
    L = tone(K, 'lamplit', .95, emit=1.); K.box('lit', (1.08, .02, 1.24), L, 0, loc=(0, .0, .78)); g = np.random.default_rng(3)
    for i in range(9): z = -1.35 + i * .115; thread(K, (-2.2, -.10, z + g.uniform(-.25, .25)), (2.2, -.10, z + g.uniform(-.25, .25)), .05, .010)
    sunlight(K, 222, 46, 2.2, fill=.08); return dict(h=T)
@moves
def mv_shutters(T, K, k, u): q = 1 - ease(.5, 2.2, u * k['secs']); [setattr(h, 'rotation_euler', (0, 0, d * 1.75 * q)) for h, d in T['h']]
V('shutters', 'shutters', ((.10, -2.9, .75), (0, 0, .42)), ((.06, -2.5, .72), (0, 0, .45)), (31, 31), spot='!thread')
@stage
def torn(b, K):
    W = street(K, (), 5); g = np.random.default_rng(9); T = []; M = tone(K, 'hot', .4)
    for k, (i, j) in enumerate(pairs(W, 26)):
        for q in (i, j): x, y, z = W[q]; s = -np.sign(x); L = g.uniform(.8, 1.7); T.append(tube(K, [(x + s * .03 * n + s * .10 * math.sin(n * .9 + k) * (n / 8), y + g.uniform(-.25, .25) * (n / 8), z + .2 - L * n / 8) for n in range(9)], .011, M, 'thread', None, 4))
        x, y = g.uniform(-1.1, 1.1), W[i][1]; tube(K, line([(x + g.uniform(-.5, .5), y + g.uniform(-.5, .5), .012) for _ in range(6)], 60), .010, M, 'thread', None, 4)
    moonlit(K, 2.2, .08)
V('torn', 'torn', ((.10, -2.0, 1.45), (.0, 5, 1.55)), ((.08, -1.3, 1.45), (.0, 5, 1.50)), (27, 27), spot='!thread', sky='black', hz=.36)
@stage
def quiet(b, K): street(K, (), 6); moonlit(K, 2.4, .08)
V('quiet', 'quiet', ((.12, -3.4, 1.35), (.0, 6, 3.4)), ((.10, -2.2, 1.35), (.0, 6, 3.3)), (27, 27), sky='black', hz=.36)
@stage
def windows(b, K):
    """the town once more, from above its roofs: quiet, no thread left"""
    slab(K, .60, 90, 90, bump=(3, .4, .03)); g = np.random.default_rng(6); [house(K, (x + g.uniform(-.3, .3), y, 0), 2.5, 2.2 + 1.0 * g.random(), 2.3, 0, light=.72, seed=i, doorat=0 if i % 3 else None, beams=True) for i, (x, y) in enumerate((x + (y // 4 % 2) * 1.6, y) for y in (2, 6, 10, 14) for x in (-7, -3.6, -.2, 3.2, 6.6))]; [palm(K, (x, y, 0), h, i, light=.40) for i, (x, y, h) in enumerate(((-2.0, 4.2, 4.8), (2.4, 8.2, 5.6), (-5.0, 12.2, 6.0), (5.4, 12.4, 6.2), (.4, 16.5, 6.6)))]; sunlight(K, 224, 30, fill=.08)
V('windows', 'windows', ((.0, -6.6, 4.6), (.0, 5, 2.9)), ((.5, -6.0, 4.8), (.1, 5, 2.9)), (40, 40))
cell(0, '0.0', 'web', sea=1.)
cell(1, '0.1', 'rivals')
cell(2, '0.2 0.3', 'sill', sea=1.)
cell(5, '1.0', 'closed', sea=1.)
ask(4, ('tie', 'ADD YOUR WORD', 'تزيدين كلمة'), ('drop', 'PROTECT HER NAME', 'تصونين سمعتها'))
cell(3, '2.0 2.1 2.2', 'shutters', sea=1.)
cell(6, '3.0', 'torn', sea=1.)
cell(7, '3.1 v', 'quiet', sea=1.)
cell(8, '4.0 4.1', 'windows', sea=1.)
