"""You come late and the circle is full. Sahih al-Bukhari 66. The one colour is teal: the mat that makes room. People are cushions and the sandals behind them; nothing marks the Prophet's place, and nothing stands in the middle."""
from inkkit import *
SPOT = '#1E8C8C'; SOURCE = 'Sahih al-Bukhari 66'; END = '4.1'
def place(K, a, R, seed=1, s=1., shoe=True, name='pad'):
    """somebody's place, seen from above: a cushion, and a pair of sandals behind it; a = the angle in degrees, -90 is the one nearest to us"""
    q = math.radians(a); e = K.empty('seat', (R * math.cos(q), R * math.sin(q), 0)); e.rotation_euler = (0, 0, q + math.pi / 2); L = (.80, .42, .64, .30, .72, .52)[seed % 6]
    cushion(K, (0, 0, .012), .52 * s, .15, ((seed * 37) % 11 - 5) * .02, L, par=e, seed=seed, name=name)
    if shoe: shoes(K, (0, -.50, .012), ((seed * 53) % 13 - 6) * .03, .95, par=e, light=(.30, .56, .20, .44)[seed % 4], seed=seed)
    return e
def go(e, a, R): q = math.radians(a); e.location = (R * math.cos(q), R * math.sin(q), 0); e.rotation_euler = (0, 0, q + math.pi / 2)
def ring(K, gap=19, R=1.62, n=13): return [(place(K, -90 + gap + i * (360 - 2 * gap) / (n - 1), R, i + 2), -90 + gap + i * (360 - 2 * gap) / (n - 1)) for i in range(n)]
def spread(O, g0, g1, R=1.62, R1=None):
    """the same circle with its gap grown from g0 to g1, and moved out"""
    for e, a in O: k = (a + 90 - 180) / (180 - g0); go(e, -90 + 180 + k * (180 - g1), R1 or R)
def disc(K, r, y=0., name='mat', light=.60): o = K.lathe(name, [(0, .008), (r, .008), (r, 0)], tone(K, f'{name}{light}', light), 120, loc=(0, y, 0)); [K.lathe('hem', [(r * q, .009), (r * q + .016, .009)], tone(K, 'hem', .30), 120, loc=(0, y, 0)) for q in (.955, .90)]; return o
def prints(K, P, light=.30, s=1.):
    """soles pressed into the sand: only the marks"""
    for i, (x, y, r) in enumerate(P): t = np.linspace(0, TAU, 50, endpoint=False); v = .134 * np.sin(t); u = np.cos(t) * (.036 + .010 * np.clip(v / .134, -1, 1)); K.flat('mark', [[(a * s, b * s) for a, b in zip(u, v)]], .001, 0, tone(K, f'mark{light}', light), loc=(x, y, .004)).rotation_euler = (0, 0, r)
def walk(x, y, n, step=.52, a=0.): return [(x + (.10 if i % 2 else -.10) * math.cos(a) - i * step * math.sin(a), y + i * step * math.cos(a) + (.10 if i % 2 else -.10) * math.sin(a), a) for i in range(n)]
@stage
def late(b, K):
    """the door of a mosque, everybody's sandals beside it"""
    blocks(K, (16, 14), .46, .74, (0, -2.4), 4); hut(K, 0, .74, (0, 0, 1.25, 2.3), d=.45); K.box('beam', (1.7, .16, .16), tone(K, 'beam', .30), .01, loc=(0, -.26, 2.40)); K.box('dark', (4, .1, 4), tone(K, 'void', .012), 0, loc=(0, 1.6, 1.5)); K.box('step', (1.5, .46, .07), tone(K, 'step', .86), .01, loc=(0, -.36, .035)); g = np.random.default_rng(3)
    for i in range(22):
        d = -1 if i % 2 else 1; k = i // 2; x, y = d * (.98 + .40 * (k % 4) + g.uniform(-.04, .04)), -.52 - .44 * (k // 4) + g.uniform(-.05, .05); shoes(K, (x, y, .0), g.uniform(-.35, .35), 1.25, light=(.30, .52, .20, .42, .60)[i % 5], seed=i)
    shoes(K, (0, -1.62, 0), .0, 1.45, light=.36, seed=40); sunlight(K, 214, 48, fill=.10)
V('late', 'late', ((.12, -3.9, 1.95), (0, -.3, 1.10)), ((.08, -3.3, 1.8), (0, -.3, 1.10)), (38, 38))
@stage
def circle(b, K): slab(K, .86, 14, 14, bump=(4, .4, .02)); disc(K, 2.62); ring(K); shoes(K, (0, -3.02, 0), .0, 1.05, light=.30, seed=40); sunlight(K, 146, 52, fill=.14)
V('circle', 'circle', ((.0, -3.4, 7.6), (.0, .30, 0)), ((.0, -3.1, 7.0), (.0, .22, 0)), (46, 46))
@stage
def gap(b, K): slab(K, .86, 14, 14, bump=(4, .4, .02)); disc(K, 2.62); ring(K); sunlight(K, 146, 46, fill=.12)
V('gap', 'gap', ((.05, -4.4, 1.9), (0, -1.45, .10)), ((.03, -3.9, 1.65), (0, -1.45, .10)), (44, 44))
@stage
def leave(b, K):
    """the same door from inside: the street, bright"""
    slab(K, .30, 14, 14); hut(K, 0, .20, (0, 0, 1.25, 2.3), d=.45); K.box('street', (12, 12, .1), tone(K, 'street', .97, emit=.8), 0, loc=(0, 6.4, -.04)); K.box('sky', (14, .1, 9), tone(K, 'bright', .98, emit=1.2), 0, loc=(0, 9, 3)); [house(K, (x, 5.6, 0), 2.6, h, 2.4, 0, light=.80, seed=i, doorat=0, wins=((-.8, 1.8), (.8, 1.8)), beams=True) for i, (x, h) in enumerate(((-2.0, 2.9), (1.1, 3.3)))]; shoes(K, (0, -.45, 0), .0, 1.45, light=.30, seed=40); K.sun((.2, -.8, -.75), 3.2, ang=.006); K.world('#ffffff', .05)
V('leave', 'leave', ((.10, -3.3, 1.65), (0, 0, .85)), ((.07, -2.9, 1.58), (0, 0, .85)), (33, 33))
@stage
def find(b, K): slab(K, .86, 14, 14, bump=(4, .4, .02)); disc(K, 2.62); O = ring(K); spread(O, 19, 24); e = place(K, -90, 1.62, 6, .92, name='mine'); sunlight(K, 146, 46, fill=.12)
V('find', 'find', ((.05, -4.2, 2.2), (0, -1.62, .05)), ((.03, -3.8, 2.0), (0, -1.62, .05)), (42, 42), spot='mine')
@stage
def home(b, K): slab(K, .84, 30, 30, bump=(3, .4, .03)); [house(K, (d * 3.4, y, 0), 2.6, 2.7, 2.6, -d * math.pi / 2 * -1, seed=i, doorat=0, beams=True) for i, (d, y) in enumerate(((-1, 1.0), (1, 2.2), (-1, 4.6), (1, 5.8), (-1, 8.2), (1, 9.4)))]; shoes(K, (.04, -.55, 0), -.03, 1.5, light=.24, seed=40); sunlight(K, 214, 34, fill=.08)
V('home', 'home', ((.05, -3.9, 1.7), (0, 1.0, .55)), ((.04, -3.5, 1.62), (0, 1.0, .55)), (34, 34), sky='paper')
@stage
def three(b, K):
    blocks(K, (16, 14), .46, .80, (0, -.4), 6); O = [shoes(K, (x, y, 0), r, 1.5, light=l, seed=i) for i, (x, y, r, l) in enumerate(((-.58, .12, .04, .24), (.0, -.10, -.03, .56), (.58, -.32, .05, .40)))]; sunlight(K, 146, 44, fill=.10); return dict(o=O)
@moves
def mv_three(T, K, k, u):
    t = u * k['secs']
    for i, o in enumerate(T['o']): q = ease(.1 + i * .45, .55 + i * .45, t); o.location[1] = (.12, -.10, -.32)[i] - 1.6 * (1 - q)
V('three', 'three', ((.0, -1.35, 2.3), (.0, -.08, 0)), ((.0, -1.15, 2.05), (.0, -.08, 0)), (35, 35))
@stage
def first(b, K): slab(K, .86, 14, 14, bump=(4, .4, .02)); disc(K, 2.62); O = ring(K); e = place(K, -90, 1.62, 6, .92, name='mine'); sunlight(K, 146, 46, fill=.12); return dict(o=O, e=e)
@moves
def mv_first(T, K, k, u): t = u * k['secs']; spread(T['o'], 19, 19 + 5 * ease(.5, 1.2, t)); go(T['e'], -90, 1.62 + 1.9 * (1 - ease(.7, 1.7, t)))
V('first', 'first', ((.05, -4.6, 2.9), (0, -1.75, .0)), ((.03, -4.4, 2.75), (0, -1.75, .0)), (38, 38))
@stage
def second(b, K): slab(K, .86, 14, 14, bump=(4, .4, .02)); disc(K, 2.62); O = ring(K); spread(O, 19, 24); place(K, -90, 1.62, 6, .92); e = K.empty('e', (.55, -3.45, 0)); c = place(K, -90, 0, 9); c.parent = e; c.location = (0, 0, 0); sunlight(K, 146, 46, fill=.12); return dict(e=e)
@moves
def mv_second(T, K, k, u): T['e'].location = (.55, -3.45 - 1.3 * (1 - ease(.3, 1.3, u * k['secs'])), 0)
V('second', 'second', ((.40, -6.0, 2.5), (.24, -2.85, .0)), ((.36, -5.7, 2.35), (.24, -2.85, .0)), (42, 42))
@stage
def third(b, K): slab(K, .84, 30, 30, bump=(3, .4, .03)); prints(K, walk(.0, -1.5, 12, .50, -.05), .34, 1.5); [house(K, (d * 3.4, y, 0), 2.6, 2.7, 2.6, d * math.pi / 2, seed=i, doorat=0, beams=True) for i, (d, y) in enumerate(((-1, 1.0), (1, 2.2), (-1, 4.6), (1, 5.8), (-1, 8.2), (1, 9.4)))]; sunlight(K, 214, 34, fill=.08)
V('third', 'third', ((.05, -3.3, 2.0), (0, .8, .30)), ((.04, -3.0, 1.9), (0, .8, .32)), (33, 33), sky='paper')
@stage
def taken(b, K): slab(K, .86, 16, 16, bump=(4, .4, .02)); m = disc(K, 2.62); O = ring(K); spread(O, 19, 24); place(K, -90, 1.62, 6, .92, name='mine'); sunlight(K, 146, 50, fill=.14); return dict(m=m)
V('taken', 'taken', ((.0, -3.4, 7.2), (.0, .36, 0)), ((.0, -3.1, 6.8), (.0, .30, 0)), (50, 50), spot='!mat')
@stage
def reach(b, K):
    """the mat grows until it lies under the one at the back too"""
    slab(K, .86, 16, 16, bump=(4, .4, .02)); m = K.lathe('mat', [(0, .008), (2.62, .008), (2.62, 0)], tone(K, 'mat.60', .60), 140); O = ring(K); spread(O, 19, 24); place(K, -90, 1.62, 6, .92, name='mine'); c = place(K, -90, 3.45, 9, name='mine'); prints(K, walk(.45, -4.85, 9, .42, -1.88), .42, 1.05); sunlight(K, 146, 50, fill=.14); return dict(m=m)
@moves
def mv_reach(T, K, k, u): s = 1 + .68 * ease(.3, 1.8, u * k['secs']); T['m'].scale = (s, s, 1)
V('reach', 'reach', ((.3, -6.6, 5.9), (.24, -1.75, 0)), ((.3, -6.4, 5.6), (.24, -1.75, 0)), (50, 50), spot='!mat')
@stage
def wide(b, K): slab(K, .86, 24, 24, bump=(4, .4, .02)); m = K.lathe('mat', [(0, .008), (4.4, .008), (4.4, 0)], tone(K, 'mat.60', .60), 160); O = ring(K); sunlight(K, 146, 52, fill=.14); shoes(K, (0, -3.35, .012), 0, 1.05, light=.30, seed=40); return dict(o=O)
@moves
def mv_wide(T, K, k, u): q = ease(.4, 1.7, u * k['secs']); spread(T['o'], 19, 19 + 9 * q, 1.62, 1.62 + .28 * q)
V('wide', 'wide', ((.0, -4.2, 7.6), (.0, .05, 0)), ((.0, -3.9, 7.1), (.0, -.05, 0)), (48, 48), spot='!mat')
cell(0, '0.0 0.1', 'late')
cell(1, '0.2', 'circle', sea=1.)
cell(2, '1.0 1.1', 'gap leave', cut=.52)
ask(5, ('home', 'GO HOME', 'تعود إلى بيتك'), ('find', 'FIND A PLACE', 'تبحث عن مكان'))
cell(4, '2.0 2.1', 'three first', cut=.42)
cell(3, '2.2 2.3', 'second third', cut=.52)
cell(6, '3.0 3.1', 'taken', sea=1.)
cell(7, '3.2 3.3', 'reach', sea=1.)
cell(8, '4.0 4.1', 'wide', sea=1.)
