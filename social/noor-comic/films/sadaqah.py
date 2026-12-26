"""The man you feed spreads a lie about your daughter. Sahih al-Bukhari 4750, Qur'an 24:22. The one colour is the copper of the coins. Nobody is drawn, and nobody's daughter: bowls, doors, black scraps of paper."""
from inkkit import *
SPOT = '#C0703C'; SOURCE = "Sahih al-Bukhari 4750, Qur'an 24:22"; END = '4.1'
VERSE = dict(after=2, file='024022', a=14.52, b=22.95, ar='وَلْيَعْفُوا۟ وَلْيَصْفَحُوٓا۟ ۗ أَلَا تُحِبُّونَ أَن يَغْفِرَ ٱللَّهُ لَكُمْ', en='and let them pardon and overlook. Would you not like that Allah should forgive you?', ref="Qur'an 24:22")
def coins(K, n, par=None, r=.085, z=.040, up=.035, seed=1, s=1.5):
    g = np.random.default_rng(seed); return [coin(K, (d * math.cos(a), d * math.sin(a), z + up * (1 - (d / r) ** 2) * (i / n) + .010 * g.random() + .25 * d * d / r), (g.uniform(-.45, .45), g.uniform(-.45, .45), g.random() * 6), par, s) for i in range(n) for a, d in ((g.random() * TAU, r * math.sqrt(g.random())),)]
def bowl(K, loc=(0, 0, 0), n=0, s=1., light=.74, seed=1, rot=(0, 0, 0), up=.035): e = K.empty('b', loc); e.scale = (s,) * 3; e.rotation_euler = rot; dish(K, (0, 0, 0), light, 1., BOWL, name='bowl', thick=.008, par=e); n and coins(K, n, e, seed=seed, up=up); return e
def board(K, w, d, z, y=0, light=.46): return K.box('plank', (w, d, .035), tone(K, f'plank{light}', light, bump=(30, .4, .003)), .004, loc=(0, y, z - .0175))
def scrap(K, loc, s=1., seed=1, rot=None):
    g = np.random.default_rng(seed); a = np.sort(g.uniform(0, TAU, 7)); o = K.flat('scrap', [[(s * .10 * g.uniform(.6, 1.2) * math.cos(q), s * .07 * g.uniform(.6, 1.2) * math.sin(q)) for q in a]], .002, 0, tone(K, 'scrap', .015), loc=loc); o.rotation_euler = rot or tuple(g.uniform(-1, 1, 3) * (1.1, 1.1, 3)); return o
def table_(K, w=1.5, d=.9, h=.70, light=.50): board(K, w, d, h, 0, light); [K.box('leg', (.07, .07, h - .03), tone(K, 'legs', .34), .005, loc=(x * (w / 2 - .09), y * (d / 2 - .09), (h - .03) / 2)) for x in (-1, 1) for y in (-1, 1)]; return h
@stage
def shelf(b, K):
    """a bowl for every month; the last one, not given yet, stands in front"""
    slab(K, .84, 8, 8, loc=(0, -1)); mud(K, 'clay', (6, .3, 4), (0, .30, 0), .78)
    for r in range(3): z = .86 + .36 * r; board(K, 1.50, .32, z, .0); [K.box('hold', (.05, .24, .10), tone(K, 'legs', .34), .004, loc=(x, .05, z - .08)) for x in (-.56, .56)]; [bowl(K, (-.51 + .34 * i, -.02, z), 26, 1.16, (.80, .62, .72)[(i + r) % 3], r * 4 + i, up=.05) for i in range(4) if (r, i) != (0, 3)]
    board(K, 1.9, .5, .52, -.42, .62); bowl(K, (.40, -.42, .52), 44, 1.45, .84, 40, up=.06); K.box('wallet', (1.7, .4, .5), tone(K, 'under', .40), 0, loc=(0, -.40, .24)); sunlight(K, 214, 40, fill=.10)
V('shelf', 'shelf', ((.06, -2.6, 2.55), (.0, -.10, 1.18)), ((.05, -2.3, 2.42), (.0, -.10, 1.15)), (42, 42), spot='!coin')
@stage
def lie(b, K):
    """a street, and the lie going from house to house: black scraps"""
    slab(K, .84, 40, 40, bump=(3, .4, .03)); [house(K, (d * 3.1, y, 0), 3.0, 2.9 + .3 * (i % 2), 2.6, -d * math.pi / 2, seed=i, doorat=0, wins=((-1., 1.85), (1., 1.85)), beams=True) for i, (d, y) in enumerate(((-1, .6), (1, 1.4), (-1, 4.0), (1, 4.9), (-1, 7.4), (1, 8.4)))]; house(K, (0, 11.5, 0), 4, 3.2, 2.6, 0, seed=9, doorat=0, beams=True); g = np.random.default_rng(2); O = [(scrap(K, (0, 0, 0), g.uniform(1.3, 2.6), i), g.uniform(0, 1), g.uniform(-.9, .9), g.uniform(.7, 2.6), g.uniform(0, 6)) for i in range(90)]; sunlight(K, 214, 40, fill=.08); return dict(o=O)
@moves
def mv_lie(T, K, k, u):
    t = u * k['secs']
    for i, (o, a, x, z, p) in enumerate(T['o']): q = (a - .06 * t) % 1; y = -2.2 + 12.5 * q; o.location = (x * (.9 + .5 * math.sin(p + q * 5)) + .35 * math.sin(q * 9 + p), y, z + .35 * math.sin(q * 7 + p)); o.rotation_euler = (1.2 * math.sin(p + 3 * t), 1.1 * math.cos(p + 2.4 * t), p + t)
V('lie', 'lie', ((.05, -4.2, 1.9), (0, 3, 1.75)), ((.04, -3.8, 1.9), (0, 3, 1.75)), (34, 34), sky='paper')
@stage
def clear(b, K):
    """her door, in the sun; the last scraps blow away along the ground"""
    slab(K, .84, 20, 20, bump=(3, .4, .03)); house(K, (0, 0, 0), 3.6, 3.0, 2.8, 0, seed=4, doorat=0, wins=((-1.05, 1.85), (1.05, 1.85)), beams=True); O = [(scrap(K, (0, 0, 0), 1.6, i), i) for i in range(12)]; sunlight(K, 214, 44, fill=.12); return dict(o=O)
@moves
def mv_clear(T, K, k, u):
    t = u * k['secs']; g = np.random.default_rng(6)
    for o, i in T['o']: x, y, p = g.uniform(-1.3, .5), g.uniform(-3.0, -1.1), g.uniform(0, 6); q = max(0, t - .05 * i); o.location = (x + .55 * q ** 1.5, y, .02 + .22 * abs(math.sin(2.2 * q + p)) * min(1, q)); o.rotation_euler = (q * 2.1 * min(1, q), q * 1.3, p + q)
V('clear', 'clear', ((.10, -5.4, 1.75), (0, -1.0, 1.75)), ((.08, -5.0, 1.7), (0, -1.0, 1.75)), (42, 42), sky='paper')
@stage
def poor(b, K): slab(K, .84, 14, 14, bump=(4, .4, .02)); mud(K, 'clay', (7, .3, 3.4), (0, .30, 0), .60, seed=5); door(K, (0, .14, .06), light=.44, seed=7); bowl(K, (.10, -.62, 0), 0, 1.7, .70); sunlight(K, 146, 40, fill=.06)
V('poor', 'poor', ((.10, -2.2, 1.15), (.03, -.1, .42)), ((.08, -1.9, 1.05), (.03, -.1, .40)), (33, 33))
@stage
def stop(b, K): slab(K, .60, 8, 8); table_(K, 2.4, 1.2); purse(K, (-.24, .02, .70), .4, 1.6, light=.24); bowl(K, (.20, -.06, .70), 0, 1.15, .78); sunlight(K, 146, 42, fill=.08)
V('stop', 'stop', ((.0, -1.05, 1.32), (.0, .0, .76)), ((.0, -.95, 1.27), (.0, .0, .76)), (33, 33))
@stage
def pay(b, K): slab(K, .60, 8, 8); table_(K, 2.4, 1.2); purse(K, (-.24, .02, .70), .4, 1.6, light=.24, shut=False); bowl(K, (.20, -.06, .70), 60, 1.15, .78, 5, up=.06); [coin(K, (-.06 + .05 * i, -.17 - .02 * (i % 2), .702), (0, 0, i), s=1.7) for i in range(3)]; sunlight(K, 146, 42, fill=.08)
V('pay', 'pay', ((.0, -1.05, 1.32), (.0, .0, .76)), ((.0, -.95, 1.27), (.0, .0, .76)), (33, 33), spot='coin')
@stage
def oath(b, K):
    """the full bowl goes over"""
    slab(K, .60, 8, 8); table_(K, 1.7, 1.2, light=.62); e = bowl(K, (0, 0, .70), 0, 1.5, .78); g = np.random.default_rng(3); O = [(coin(K, (0, 0, 0), s=2.2), g.uniform(-2.6, .5), g.uniform(.20, .40), g.uniform(0, .5), g.uniform(0, 6)) for i in range(26)]; sunlight(K, 146, 40, fill=.08); return dict(e=e, o=O)
@moves
def mv_oath(T, K, k, u):
    t = u * k['secs']; q = ease(.5, 1.25, t); T['e'].rotation_euler = (-math.pi * q, 0, 0); T['e'].location = (0, .0 - .04 * q, .70 + .141 * q + .16 * math.sin(math.pi * q))
    for o, a, r, d, p in T['o']: v = min(1, max(0, (t - .85 - d * .4) / .55)); w = 1 - (1 - v) ** 2; o.location = (r * w * math.cos(a) * 1.15, r * w * math.sin(a) - .05, .704 + .15 * math.sin(math.pi * v) + .10 * (1 - v)); o.rotation_euler = (6 * (1 - v) * math.sin(p), 5 * (1 - v), p); o.hide_render = t < .85 + d * .4
V('oath', 'oath', ((.05, -1.25, 1.62), (.0, .10, .78)), ((.04, -1.05, 1.50), (.0, .08, .78)), (36, 36), spot='coin', sky='paper')
@stage
def quiet(b, K):
    """the bowl still upside down; one beam from a high window finds it"""
    slab(K, .30, 8, 8); table_(K, 1.7, 1.2, light=.55); bowl(K, (0, 0, .841), 0, 1.5, .84, rot=(math.pi, 0, 0)); g = np.random.default_rng(3); [coin(K, (x, y, .704), (0, 0, i), s=2.2) for i, (x, y) in enumerate(((-.30, -.16), (.32, -.10), (.24, -.30), (-.36, .06)))]; mud(K, 'clay', (6, .3, 4), (0, 1.3, 0), .07); K.world('#ffffff', .02); q = K.spot((-1.9, -.9, 3.2), (0, 0, .72), 520, .34, .05, '#ffffff') if hasattr(K, 'spot') else K.sun((.55, .26, -.72), 3)
V('quiet', 'quiet', ((.05, -1.75, 1.35), (.0, .1, .92)), ((.04, -1.55, 1.28), (.0, .1, .90)), (37, 37), spot='coin', sky='black')
@stage
def turn(b, K): slab(K, .60, 8, 8); table_(K, 1.7, 1.2, light=.62); e = bowl(K, (0, 0, .841), 0, 1.5, .78, rot=(math.pi, 0, 0)); sunlight(K, 146, 40, fill=.08); return dict(e=e)
@moves
def mv_turn(T, K, k, u): q = ease(.5, 1.5, u * k['secs']); T['e'].rotation_euler = (-math.pi * (1 - q), 0, 0); T['e'].location = (0, 0, .70 + .141 * (1 - q) + .16 * math.sin(math.pi * q))
V('turn', 'turn', ((.05, -1.25, 1.62), (.0, .10, .78)), ((.04, -1.05, 1.50), (.0, .08, .78)), (36, 36), sky='paper')
@stage
def fill(b, K):
    slab(K, .60, 8, 8); table_(K, 1.7, 1.2, light=.62); e = bowl(K, (0, 0, .70), 0, 1.7, .78); g = np.random.default_rng(4); O = []
    for i in range(84): a, d = g.random() * TAU, .088 * math.sqrt(g.random()) * (.55 + .45 * min(1, i / 40)); O.append((coin(K, (0, 0, 0), par=e, s=1.6), (d * math.cos(a), d * math.sin(a), .022 + .085 * (i / 84) + .040 * (i / 84) * (1 - (d / .09) ** 2)), (g.uniform(-.4, .4), g.uniform(-.4, .4), g.random() * 6), .2 + 3.6 * (i / 84) ** .8))
    sunlight(K, 146, 40, fill=.08); return dict(o=O)
@moves
def mv_fill(T, K, k, u):
    t = u * k['secs']
    for o, (x, y, z), r, a in T['o']: v = min(1, max(0, (t - a) / .34)); o.location = (x, y, z + .42 * (1 - v * v)); o.rotation_euler = tuple(q + 5 * (1 - v) for q in r); o.hide_render = t < a
V('fill', 'fill', ((.05, -1.05, 1.62), (.0, .06, .84)), ((.04, -.85, 1.48), (.0, .05, .82)), (37, 37), spot='coin', sky='paper')
@stage
def step(b, K):
    """night: the full bowl on the poor man's step, a lamp in the wall above it"""
    blocks(K, (14, 12), .42, .40, (0, -1.8), 4); mud(K, 'clay', (7, .3, 5), (0, .30, 0), .46, seed=5); door(K, (0, .14, .06), light=.34, seed=7); K.box('nook', (.30, .10, .36), tone(K, 'nook', .10), .01, loc=(.86, .12, 1.72)); lamp(K, (.86, .04, 1.55), -.5, 1.3, power=0); bowl(K, (.02, -.60, 0), 70, 1.9, .84, 5, up=.075); K.world('#ffffff', .025); K.point((.80, -.28, 1.80), 26, '#ffffff', .03)
V('step', 'step', ((.12, -2.6, 1.45), (.06, -.1, .74)), ((.09, -2.15, 1.32), (.06, -.1, .66)), (35, 35), spot='!coin flame', sky='black')
cell(0, '0.0 0.1', 'shelf', sea=1.)
cell(1, '0.2 0.3', 'lie')
cell(2, '1.0 1.1', 'clear poor', cut=.62)
ask(5, ('stop', 'STOP PAYING', 'تقطع النفقة'), ('pay', 'KEEP PAYING', 'تواصل النفقة'))
cell(4, '2.0 2.1', 'oath', sea=1.)
cell(3, '2.2 2.3 v', 'quiet', sea=1.)
cell(6, '3.0', 'turn')
cell(7, '3.1 3.2', 'fill', sea=1.)
cell(8, '4.0 4.1', 'step', sea=1.)
