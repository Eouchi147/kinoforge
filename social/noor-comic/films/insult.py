"""He insults you, in front of everyone. Sunan Abi Dawud 4896 (hasan). The one colour is the heat of the words. Nobody is shown: only cushions, and speech bubbles without a word in them. Nothing stands for the angel but what the story says: every insult is struck out."""
from inkkit import *
SPOT = '#E4572E'; SOURCE = 'Sunan Abi Dawud 4896'; END = '4.2'
def majlis(K, light=.36, back=True):
    slab(K, .60, 9, 9, bump=(6, .5, .02)); mat_(K, 2.6, 1.7, (0, .35), 0, .70, .34, 22)
    if back: mud(K, 'clay', (9, .3, 4), (0, 1.75, 0), light)
def shout(K, loc, w, h, rows, hot=.4, seed=1, tail=(-.35, -.95), r=.011, light=.96):
    e = K.empty('shout', loc); b = bubble(K, (0, 0, 0), w, h, tail, spikes=30, seed=seed, par=e, light=light); g = np.random.default_rng(seed); O = []
    for i in range(rows): O += scribble(K, (0, -.02, h * (.33 - .66 * (i + .5) / rows)), w * .70, h * .66 / rows, 1, r=r, name='hot' if g.random() < hot else 'scrawl', seed=seed * 9 + i, par=e)
    return e, O
@stage
def first(b, K): majlis(K); cushion(K, (-.02, .22, .012), .50, .16, .1, .80); e, O = shout(K, (.12, .60, 1.20), 1.55, 1.15, 5, .4, 2, (-.42, -1.02)); sunlight(K, 214, 48, fill=.10); return dict(O=O)
def write(T, k, u, t0, gap): t = u * k['secs']; [setattr(o, 'hide_render', t < t0 + i * gap) for i, o in enumerate(T['O'])]
@moves
def mv_first(T, K, k, u): write(T, k, u, .5, .28)
V('first', 'first', ((.10, -1.95, 1.15), (.06, .4, .92)), ((.08, -1.72, 1.08), (.06, .4, .90)), (38, 38), spot='hot')
@stage
def seats(b, K): majlis(K); cushion(K, (-.40, .30, .012), .56, .17, .06, .84); cushion(K, (.40, .34, .012), .56, .17, -.08, .84, dent=.05); K.lathe('jug', [(0, 0), (.05, 0), (.085, .06), (.08, .13), (.035, .19), (.04, .23)], tone(K, 'pot.5', .5), 60, loc=(0, .82, .012)); [cup(K, (x, -.18, .012), 1.3, handle=False) for x in (-.40, .40)]; bubble(K, (-.42, .70, .80), .56, .40, (-.0, -1.15)); sunlight(K, 214, 46, fill=.10)
V('seats', 'seats', ((.05, -1.75, 1.20), (.0, .35, .42)), ((.03, -1.55, 1.12), (.0, .35, .42)), (36, 36))
@stage
def second(b, K): majlis(K); cushion(K, (-.30, .22, .012), .40, .13, .1, .80); e, O = shout(K, (.08, .60, .92), 1.85, 1.25, 6, .5, 5, (-.55, -1.02), .012); sunlight(K, 214, 48, fill=.10); return dict(O=O)
@moves
def mv_second(T, K, k, u): write(T, k, u, .2, .16)
V('second', 'second', ((.06, -1.80, .98), (.02, .4, 1.0)), ((.05, -1.60, .95), (.02, .4, .98)), (31, 31), spot='hot')
@stage
def third(b, K): e, O = shout(K, (0, .5, .9), 3.4, 3.2, 11, .75, 8, (-.5, -1.02), .020); bubble(K, (-.42, .40, .62), .46, .34, (-.2, -1.2), name='mine'); sunlight(K, 214, 48, fill=.10); return dict(O=O)
@moves
def mv_third(T, K, k, u): write(T, k, u, .05, .08)
V('third', 'third', ((.0, -2.2, .9), (.0, .4, .9)), ((.0, -1.95, .9), (.0, .4, .9)), (31, 31), spot='hot')
@stage
def answer(b, K): mud(K, 'clay', (9, .3, 5), (0, 1.0, -1), .36); bubble(K, (0, .3, .62), 1.15, .72, (-.5, -1.1)); O = scribble(K, (0, .28, .64), .86, .46, 4, r=.011, name='hot', seed=3); sunlight(K, 214, 48, fill=.10); return dict(O=O)
@moves
def mv_answer(T, K, k, u): write(T, k, u, .9, .30)
V('answer', 'answer', ((.05, -1.5, .62), (.0, .3, .60)), ((.03, -1.38, .62), (.0, .3, .60)), (34, 34), spot='hot')
@stage
def silent(b, K): mud(K, 'clay', (9, .3, 5), (0, 1.0, -1), .34); bubble(K, (0, .3, .62), 1.15, .72, (-.5, -1.1)); sunlight(K, 214, 48, fill=.10)
V('silent', 'silent', ((.05, -1.5, .62), (.0, .3, .58)), ((.03, -1.38, .62), (.0, .3, .58)), (34, 34), spot='bubble')
@stage
def filled(b, K): majlis(K); cushion(K, (-.40, .26, .012), .56, .17, .06, .84); cushion(K, (.42, .34, .012), .56, .17, -.08, .84, dent=.05); e = K.empty('q', (-.16, .62, 1.02)); bubble(K, (0, 0, 0), 1.40, .86, (-.42, -1.1), par=e); O = []; [O.extend(scribble(K, (0, -.02, .25 - .125 * i), 1.0, .13, 1, r=.011, name='hot', seed=20 + i, par=e)) for i in range(5)]; sunlight(K, 214, 48, fill=.10); return dict(O=O)
@moves
def mv_filled(T, K, k, u): write(T, k, u, 2.6, .22)
V('filled', 'filled', ((.05, -1.75, 1.18), (.0, .35, .74)), ((.03, -1.58, 1.10), (.0, .35, .74)), (36, 36), spot='hot')
@stage
def gone(b, K):
    slab(K, .60, 9, 9, bump=(6, .5, .02)); mat_(K, 2.4, 1.5, (0, .25), 0, .70, .34, 20); mud(K, 'clay', (7, .3, 4), (0, 1.75, 0), .36, hole=(.62, 0, .95, 2.0)); K.box('bright', (1.6, .02, 2.6), tone(K, 'lamplit', .95, emit=1.), 0, loc=(.62, 2.6, 1.1)); door(K, (.62, 1.62, .0), ajar=1.35, step=False); cushion(K, (-.42, .20, .012), .56, .17, .06, .84); cushion(K, (.42, .28, .012), .56, .17, -.08, .84, dent=.075); sunlight(K, 222, 40, fill=.10)
V('gone', 'gone', ((.12, -2.05, 1.40), (.14, .8, .80)), ((.10, -1.8, 1.30), (.16, .8, .80)), (33, 33))
@stage
def struck(b, K):
    mud(K, 'clay', (9, .3, 8), (0, 1.3, -2), .30); T = dict(O=[])
    for j, (z, s) in enumerate(((1.62, 4), (.42, 7))):
        e, O = shout(K, (.05 - .1 * j, .6, z), 1.62, 1.10, 4, 1., s, (-.5 + .9 * j, -1.02), .012)
        for i in range(4): zz = z + 1.10 * (.33 - .66 * (i + .5) / 4); g = np.random.default_rng(i + 7 * j); y = g.uniform(-.02, .02, 5); T['O'].append(tube(K, [(-.62 + .31 * a + .05 - .1 * j, .52, zz + y[a]) for a in range(5)], .034, tone(K, 'lamplit', .95, emit=1.), 'stroke'))
    sunlight(K, 214, 48, fill=.10); return T
@moves
def mv_struck(T, K, k, u): write(T, k, u, 2.4, .42)
V('struck', 'struck', ((.0, -1.75, 1.02), (.0, .5, 1.22)), ((.0, -1.60, 1.02), (.0, .5, 1.22)), (31, 31), spot='hot', sky='black')
@stage
def creep(b, K):
    slab(K, .60, 9, 9, bump=(6, .5, .02)); mat_(K, 2.4, 2.0, (0, .1), 0, .70, .34, 26); cushion(K, (-.42, .34, .012), .56, .17, .06, .84); cushion(K, (.42, .40, .012), .56, .17, -.08, .84); T = dict(O=[])
    for i in range(9): w = (.30, .60, .84, 1.02, 1.12, 1.20, 1.10, .94, .66)[i % 9]; T['O'] += scribble(K, (.03 * (-1) ** i, .10 - i * .110, .02), w, .12, 1, (0, 0, 0), .011, 'hot', seed=40 + i, cover=1.)
    T['O'].sort(key=lambda o: abs(o.parent.location[1] + .30)); sunlight(K, 214, 40, fill=.10); return T
@moves
def mv_creep(T, K, k, u): write(T, k, u, .6, .30)
V('creep', 'creep', ((.0, -1.35, 1.50), (.0, .30, .02)), ((.0, -1.20, 1.40), (.0, .28, .02)), (32, 32), spot='hot')
@stage
def calm(b, K):
    slab(K, .84, 12, 12, bump=(5, .4, .02)); cushion(K, (-.05, .30, 0), .56, .17, .06, .80); bubble(K, (.10, .62, .98), .84, .60, (-.35, -1.15)); g = np.random.default_rng(5)
    for i in range(26): x, y = g.uniform(-1.3, 1.3), g.uniform(-1.1, 1.6); a = g.random() * 3; L = g.uniform(.05, .16); abs(x + .05) < .42 and abs(y - .3) < .42 or tube(K, [(x + L * q * math.cos(a), y + L * q * math.sin(a) + .02 * math.sin(q * 6), .012) for q in np.linspace(-1, 1, 5)], .011, tone(K, 'scrawl', .02), 'scrawl', sharp=True)
    sunlight(K, 214, 40, fill=.10)
V('calm', 'calm', ((.05, -1.65, 1.15), (.0, .35, .62)), ((.04, -1.95, 1.25), (.0, .35, .64)), (34, 34), hz=.36)
cell(0, '0.0', 'first', sea=1.)
cell(1, '0.1 0.2', 'seats')
cell(4, '1.0 1.1', 'second third', cut=.62, sea=1.)
ask(3, ('answer', 'ANSWER BACK', 'تردّ عليه'), ('silent', 'STAY SILENT', 'تسكت'))
cell(6, '2.0 2.1', 'filled', sea=1.)
cell(7, '2.2', 'gone')
cell(8, '3.0 3.1', 'struck', sea=1.)
cell(5, '3.2 3.3', 'creep', sea=1.)
cell(2, '4.0 4.1', 'calm')
