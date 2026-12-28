"""You come late and it looks full. Sahih al-Bukhari 66. The one colour is teal: the floor that makes room. Nobody is shown and nothing stands for anybody: a mosque of mud walls, palm trunks and palm leaves, its street, and at the end the carpet of a mosque today."""
from inkkit import *
SPOT = '#1E8C8C'; SOURCE = 'Sahih al-Bukhari 66'; END = '4.1'
def trunk(K, x, y, h=3.0, seed=1):
    """a palm trunk that holds up the roof"""
    g = np.random.default_rng(seed); u = np.linspace(0, 1, 70)[:, None]; th = np.linspace(0, TAU, 36)[None]; r = (.150 + .030 * np.exp(-u * 9) + .020 * ((u * h / .17 + g.random()) % 1)) * (1 + .05 * np.sin(5 * th + 9 * u + seed)); a = g.uniform(-.03, .03); return surf(K, 'trunk', x + a * h * u + r * np.cos(th), y + r * np.sin(th), u * h, tone(K, 'bark', .40, bump=(20, .6, .01)))
def hall(K, nx=5, ny=5, gx=1.5, gy=1.6, y0=1.2, h=3.0, back=True, light=.86, roof=True):
    """under the roof of palm leaves: rows of trunks, beams, sun in stripes on the sand"""
    slab(K, light, 40, 40, bump=(4, .4, .02)); X = [(i - (nx - 1) / 2) * gx for i in range(nx)]; Y = [y0 + j * gy for j in range(ny)]; [trunk(K, x, y, h, 7 * i + j) for i, x in enumerate(X) for j, y in enumerate(Y)]; m = tone(K, 'beam', .30); [K.box('beam', (nx * gx + .6, .14, .14), m, .01, loc=(0, y, h + .05)).__setattr__('visible_shadow', False) for y in Y]  # the sun comes along the ribs: stripes on the floor, never a grid
    if roof: q = tone(K, 'rib', .46); g = np.random.default_rng(3); [K.box('rib', (.10 + .05 * g.random(), ny * gy + .8, .03), q, 0, loc=(x, y0 + (ny - 1) * gy / 2, h + .14)).__setattr__('rotation_euler', (0, 0, g.uniform(-.03, .03))) for x in np.arange(X[0] - .5, X[-1] + .5, .27)]
    if back: mud(K, 'clay', (nx * gx + 4, .4, h + .1), (0, Y[-1] + 1.1, 0), .66)
def town(K, z=0, palms=((-1.5, 10.5, 5.2), (1.6, 12.0, 6.0), (.3, 15., 5.4), (4.8, 10., 6.4))):
    slab(K, .84, 40, 40, bump=(3, .4, .03)); [house(K, (d * 3.4, y, 0), 2.6, 2.7, 2.6, -d * math.pi / 2, seed=i, doorat=0, beams=True) for i, (d, y) in enumerate(((-1, 1.0), (1, 2.2), (-1, 4.6), (1, 5.8), (-1, 8.2), (1, 9.4)))]; [palm(K, (x, y, 0), h, i + 3, light=.45) for i, (x, y, h) in enumerate(palms)]
@stage
def late(b, K):
    """the mosque from the street: a door, trunks inside, palms behind the wall, a jar of water"""
    hall(K, 5, 4, 1.2, 1.3, 1.5, 2.7, light=.80); hut(K, 0, .74, (0, 0, 1.35, 2.3), h=2.9, d=.45); K.box('beam', (1.8, .16, .16), tone(K, 'beam', .30), .01, loc=(0, -.26, 2.40)); K.box('step', (1.6, .46, .07), tone(K, 'step', .86), .01, loc=(0, -.36, .035)); jar(K, (1.25, -.50, 0), .62, .50); jar(K, (1.70, -.42, 0), .48, .62); [palm(K, (x, y, 0), h, i, light=.45) for i, (x, y, h) in enumerate(((-2.6, 8.4, 5.6), (2.9, 9.2, 6.2), (.7, 11, 6.6)))]; sunlight(K, 250, 48, fill=.10)
V('late', 'late', ((.12, -4.1, 1.75), (0, 0, 1.55)), ((.08, -3.4, 1.65), (0, 0, 1.55)), (38, 38), sky='paper')
@stage
def circle(b, K): hall(K, 7, 7, .92, 1.05, .4, 2.9); sunlight(K, 254, 62, fill=.12)
V('circle', 'circle', ((.25, -3.3, 1.5), (0, 3, 1.40)), ((.10, -2.7, 1.5), (0, 3, 1.40)), (40, 40))
@stage
def gap(b, K): hall(K, 5, 4, 1.7, 1.9, .2, 3.0); sunlight(K, 254, 60, fill=.12)
V('gap', 'gap', ((-.35, -2.4, 1.15), (.35, 2.5, .78)), ((.10, -2.1, 1.05), (.35, 2.5, .72)), (36, 36))
@stage
def leave(b, K):
    """the same door from inside: the street"""
    slab(K, .30, 14, 14); hut(K, 0, .20, (0, 0, 1.25, 2.3), d=.45); K.box('street', (12, 12, .1), tone(K, 'street', .97, emit=.8), 0, loc=(0, 6.4, -.04)); K.box('sky', (14, .1, 9), tone(K, 'bright', .98, emit=1.2), 0, loc=(0, 9, 3)); [house(K, (x, 5.6, 0), 2.6, h, 2.4, 0, light=.80, seed=i, doorat=0, wins=((-.8, 1.8), (.8, 1.8)), beams=True) for i, (x, h) in enumerate(((-2.0, 2.0), (1.1, 2.3)))]; palm(K, (-.35, 7.6, 0), 3.0, 4, .8, light=.30); K.sun((.2, -.8, -.75), 3.2, ang=.006); K.world('#ffffff', .05)
V('leave', 'leave', ((.10, -3.3, 1.65), (0, 0, 1.15)), ((.07, -2.9, 1.58), (0, 0, 1.15)), (33, 33))
@stage
def find(b, K): hall(K, 4, 3, 1.9, 1.8, .9, 3.0); mat_(K, .72, 1.15, (0, .15), .06, .72, .40, 12, name='mine'); sunlight(K, 254, 58, fill=.14)
V('find', 'find', ((.55, -2.3, 1.55), (.02, .45, .18)), ((.40, -2.0, 1.40), (.02, .42, .16)), (36, 36), spot='mine')
@stage
def home(b, K): town(K); sunlight(K, 214, 34, fill=.08)
V('home', 'home', ((.05, -3.9, 1.7), (0, 1.0, 1.0)), ((.04, -3.5, 1.62), (0, 1.0, 1.0)), (36, 36), sky='paper')
@stage
def three(b, K):
    """the wall of the mosque along the street"""
    slab(K, .84, 40, 40, bump=(3, .4, .03)); hut(K, 2.0, .74, (.9, 0, 1.25, 2.2), w=11, h=3.0, d=.45); K.box('void', (3, .1, 3), tone(K, 'void', .012), 0, loc=(.9, 4.0, 1.5)); K.box('beam', (1.7, .16, .16), tone(K, 'beam', .30), .01, loc=(.9, 1.74, 2.28)); [K.box('rib', (.10, 1.1, .05), tone(K, 'rib', .46), 0, loc=(x, 1.75, 3.03)) for x in np.arange(-5, 5.4, .42)]; [palm(K, (x, y, 0), h, i + 2, light=.45) for i, (x, y, h) in enumerate(((-2.4, 4.6, 5.0), (3.4, 5.4, 5.6), (-.2, 7.4, 6.2), (-5, 7, 6)))]; [jar(K, (x, 1.45, 0), h, l) for x, h, l in ((-1.1, .60, .5), (-1.6, .46, .62))]; sunlight(K, 226, 36, fill=.09)
V('three', 'three', ((-1.6, -4.0, 1.6), (.1, 2, 1.55)), ((-1.0, -3.8, 1.6), (.2, 2, 1.55)), (37, 37), sky='paper')
@stage
def first(b, K): hall(K, 6, 5, 1.25, 1.5, .1, 2.9); sunlight(K, 286, 56, fill=.12)
V('first', 'first', ((-1.6, -1.9, 1.5), (.3, 2.0, .35)), ((-1.2, -1.4, 1.3), (.3, 2.0, .35)), (36, 36))
@stage
def second(b, K): hall(K, 5, 2, 1.6, 1.5, .6, 3.0); [jar(K, (x, 2.75, 0), h, l) for x, h, l in ((1.45, .56, .5), (1.85, .42, .62))]; sunlight(K, 254, 50, fill=.12)
V('second', 'second', ((.75, -2.6, 1.35), (-.05, 2.6, .95)), ((.45, -2.3, 1.3), (-.05, 2.6, .95)), (36, 36))
@stage
def third(b, K): town(K, palms=((-1.2, 13., 5.6), (1.9, 11.5, 6.0), (-4.8, 12, 6.4))); sunlight(K, 150, 30, fill=.08)
V('third', 'third', ((-.5, -3.3, 2.0), (.3, .8, 1.15)), ((-.6, -3.9, 2.1), (.3, .8, 1.25)), (36, 36), sky='paper')
@stage
def taken(b, K):
    """over the roofs of the town: many palms in the wind"""
    slab(K, .84, 80, 80, bump=(3, .4, .03)); g = np.random.default_rng(5); [house(K, (x, y, 0), 2.6, h, 2.4, 0, light=.78, seed=i, doorat=0, beams=True) for i, (x, y, h) in enumerate(((-3.2, 3, 2.6), (.2, 3.6, 2.2), (3.4, 2.8, 2.8), (-1.8, 7.4, 3.0), (2.0, 7.8, 2.6), (5.2, 7.2, 3.0), (-5.4, 7.6, 2.7)))]; [palm(K, (x, y, 0), h, i, light=.62) for i, (x, y, h) in enumerate(((-1.6, 5.4, 5.0), (1.9, 5.8, 5.6), (-4.2, 9.6, 6.2), (.2, 10.4, 6.6), (4.2, 10, 6.2), (-2.2, 13, 7), (2.4, 13.6, 7.2)))]; sunlight(K, 150, 38, fill=.14)
V('taken', 'taken', ((.0, -7.0, 2.6), (.0, 5, 3.9)), ((.0, -6.2, 2.7), (.0, 5, 4.0)), (47, 47), sky='paper')
@stage
def reach(b, K):
    """the crowns of the palms from below"""
    slab(K, .84, 40, 40); [palm(K, (x, y, 0), h, i + 5, light=.62) for i, (x, y, h) in enumerate(((-1.9, 2.4, 5.0), (1.7, 3.2, 5.8), (-.4, 5.4, 6.6), (3.6, 6.2, 6.2), (-4.2, 6.0, 6.6)))]; sunlight(K, 150, 30, fill=.22)
V('reach', 'reach', ((.1, -2.6, .9), (.0, 2.6, 4.7)), ((.2, -2.2, .9), (.0, 2.6, 4.8)), (44, 44), sky='paper')
@stage
def wide(b, K):
    """a mosque today, from its open door: the carpet with its rows, as far as the back wall"""
    slab(K, .60, 14, 14); hut(K, 0, .30, (0, 0, 1.9, 2.5), d=.3); m = tone(K, 'mat.60', .60); [K.box('mat', (9, 1.12, .02), m, 0, loc=(0, .85 + 1.2 * i, .02)) for i in range(7)]; [K.box('line', (9, .08, .021), tone(K, 'line', .95), 0, loc=(0, 1.45 + 1.2 * i, .02)) for i in range(7)]; mud(K, 'clay', (10, .2, 3.6), (0, 9.4, 0), .90); [K.box('win', (.9, .1, 1.3), tone(K, 'win', .45), .02, loc=(x, 9.28, 1.9)) for x in (-3.0, -1.0, 1.0, 3.0)]; [K.lathe('col', [(0, 0), (.26, 0), (.20, .16), (.18, 3.3), (.26, 3.5), (0, 3.5)], tone(K, 'col', .84), 40, loc=(x, y, 0)) for x in (-2.3, 2.3) for y in (3.6, 7.2)]; K.box('step', (2.3, .5, .07), tone(K, 'step', .86), .01, loc=(0, -.36, .035)); sunlight(K, 205, 38, fill=.30)
V('wide', 'wide', ((.12, -3.6, 1.62), (0, 1.2, 1.00)), ((.04, -2.2, 1.55), (0, 1.8, .85)), (42, 42), spot='mat')
cell(0, '0.0 0.1', 'late')
cell(1, '0.2', 'circle', sea=1.)
cell(2, '1.0 1.1', 'gap leave', cut=.62)
ask(5, ('home', 'GO HOME', 'تعود إلى بيتك'), ('find', 'FIND A PLACE', 'تبحث عن مكان'))
cell(4, '2.0 2.1', 'three first', cut=.62)
cell(3, '2.2 2.3', 'second third', cut=.62)
cell(6, '3.0 3.1', 'taken', sea=1.)
cell(7, '3.2 3.3', 'reach', sea=1.)
cell(8, '4.0 4.1', 'wide', sea=1.)
