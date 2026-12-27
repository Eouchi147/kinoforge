"""A hungry guest, and only the children's food. Sahih al-Bukhari 3798, Sahih Muslim 2054. The one colour is the light of a lamp."""
from inkkit import *
SPOT = '#F3B61F'; SOURCE = 'Sahih al-Bukhari 3798, Sahih Muslim 2054'; END = '5.1'
@stage
def hungry(b, K):
    blocks(K, (10, 8), .42, .70, (0, -1), 3); mud(K, 'clay', (7, .3, 3.2), (0, .55, 0), .66); dish(K, (.10, .02, .0), .74, 1.35, BOWL, name='bowl', thick=.008); jar(K, (.44, .26, 0), .34, .5); sunlight(K, 214, 26, fill=.05)
V('hungry', 'hungry', ((.12, -1.10, .62), (.08, .15, .20)), ((.10, -.98, .56), (.08, .15, .18)), (31, 31))
@stage
def home(b, K):
    slab(K, .60, 20, 30, bump=(4, .5, .02)); [house(K, (x, y, 0), 3.4, h, 3, a, light=.62, doorat=d, wins=w, seed=i) for i, (x, y, h, a, d, w) in enumerate(((-1.9, 1.0, 3.0, math.pi / 2, .2, ((-1.1, 1.8),)), (-1.9, 4.6, 2.7, math.pi / 2, None, ((-.6, 1.7), (.8, 1.7))), (1.9, 2.4, 3.2, -math.pi / 2, .6, ((-.7, 1.9),)), (1.9, 6.0, 2.8, -math.pi / 2, None, ((.4, 1.8),))))]; house(K, (0, 8.4, 0), 6, 3.0, 3, 0, light=.66, wins=((-1.6, 1.8), (1.6, 1.8)), seed=9)
    L = tone(K, 'lamplit', .95, emit=1.); K.box('glow', (.92, .02, 1.95), L, 0, loc=(0, 8.37, .98)); K.mesh('path', [(-.46, 8.2, .006), (.46, 8.2, .006), (1.1, 3.4, .006), (-1.1, 3.4, .006)], [(0, 1, 2, 3)], L); moon(K, (2.4, 40, 21), 1.9, .28, (0, 0, 2)); sunlight(K, 60, 48, 1.5, fill=.03)
V('home', 'home', ((.15, -3.2, 1.55), (-.05, 6, 1.75)), ((.10, -2.4, 1.50), (-.05, 6, 1.70)), (30, 30), spot='glow path', sky='black', ex=-.9)
@stage
def onebowl(b, K):
    K.lathe('tabletop', [(0, .30), (.60, .30), (.61, .29), (.61, .26), (0, .26)], tone(K, 'wood.2', .20, bump=(20, .4, .004)), 90); slab(K, .10, 6, 6); a = np.linspace(0, TAU, 90, endpoint=False); K.flat('pool', [list(zip(.40 * np.cos(a) * (1 + .02 * np.sin(a * 7)), .33 * np.sin(a)))], .001, 0, tone(K, 'lamplit', .95, emit=1.), loc=(.0, -.05, .3012)); lamp(K, (-.17, .06, .302), -.4, 1.5, light=.40); dish(K, (.10, -.09, .302), .80, 1.05, BOWL, name='bowl', thick=.008); dates(K, 7, .05, (.10, -.09, .315), .004, 4, .20, 1.); sunlight(K, 150, 50, 2., fill=.04)
V('one', 'onebowl', ((.04, -.62, .92), (.0, .02, .32)), ((.03, -.53, .84), (.0, .01, .32)), (30, 30), spot='pool flame', sky='black')
@stage
def tiny(b, K): """the little that is there: a small pot, three small bowls, three spoons"""; slab(K, .30, 6, 6); mat_(K, 1.7, .9, (0, .22), .04, .70, .40, 14); jar(K, (.02, .40, .012), .26, .6); [(dish(K, (x, .08, .012), .84, .62, BOWL, name='plate', thick=.008), dates(K, 2, .02, (x, .08, .020), .002, i, .20, .9), tube(K, [(x + .13, .16, .022), (x + .13, -.02, .022)], .008, tone(K, 'handle', .42), 'spoon')) for i, x in enumerate((-.32, .0, .32))]; sunlight(K, 140, 38, fill=.06)
V('tiny', 'tiny', ((.03, -.72, .56), (.02, .10, .02)), ((.02, -.64, .50), (.02, .10, .02)), (31, 31))
@stage
def guest(b, K): slab(K, .62, 6, 6, bump=(5, .5, .02)); mud(K, 'clay', (5, .3, 3), (0, .5, 0), .66, hole=(0, 0, 1.0, 2.0)); K.box('dark', (1.4, .02, 2.2), tone(K, 'void', .012), 0, loc=(0, 1.0, 1.1)); K.box('sill', (1.1, .4, .08), tone(K, 'sill', .70), .02, loc=(0, .48, .02)); mat_(K, 1.0, .62, (.16, -.02), .05, .70, .40, 12); dish(K, (.20, -.02, .012), .84, 1.35, BOWL, name='bowl', thick=.008); dates(K, 7, .07, (.20, -.02, .030), .004, 4, .20, 1.2); cup(K, (.47, .06, .012), 1.3, handle=False); sunlight(K, 222, 34, fill=.06)
V('guest', 'guest', ((.20, -.92, .62), (.19, .10, .16)), ((.19, -.82, .56), (.19, .10, .15)), (31, 31), spot='bowl')
@stage
def asleep(b, K):
    """the corner where the bedding is kept: folded blankets, a jug, a lamp on the shelf"""
    slab(K, .30, 6, 6); mud(K, 'clay', (6, .3, 3), (0, 1.25, 0), .44); mat_(K, 1.7, .9, (0, .45), 0, .66, .36, 16); [K.box('fold', (.62 - .02 * i, .42, .075), tone(K, f'wool{i}', (.74, .40, .62, .82, .50)[i], bump=(60, .3, .004)), .03, loc=(-.22 + .01 * (i % 2), .62, .05 + .080 * i)) for i in range(5)]; K.lathe('jug', [(0, 0), (.05, 0), (.085, .06), (.08, .13), (.035, .19), (.04, .23)], tone(K, 'pot.5', .5), 60, loc=(.46, .55, .012)); K.box('shelf', (.9, .24, .035), tone(K, 'plank', .40), .008, loc=(.10, .99, .92)); lamp(K, (.12, .97, .94), -2.6, 1.1); sunlight(K, 140, 40, fill=.06)
V('asleep', 'asleep', ((.10, -1.15, .85), (.0, .8, .42)), ((.08, -1.02, .80), (.0, .8, .42)), (31, 31))
@stage
def served(b, K): K.lathe('tabletop', [(0, .30), (.60, .30), (.61, .29), (.61, .26), (0, .26)], tone(K, 'wood.2', .20, bump=(20, .4, .004)), 90); slab(K, .5, 6, 6); return dict(o=[dish(K, (0, .20, .302), .84, 1.15, BOWL, name='bowl', thick=.008), sunlight(K, 146, 44, fill=.06)])
@moves
def mv_served(T, K, k, u): T['o'][0].location = (0, .28 - .56 * ease(.3, 1.7, u * k['secs']), .302)
V('served', 'served', ((.42, -1.42, 1.18), (.02, -.30, .16)), ((.38, -1.32, 1.10), (.02, -.30, .16)), (31, 31), spot='bowl')
def smoke(K, at, h=.42): x, y, z = at; t = np.linspace(0, 1, 40); return tube(K, [(x + .035 * a * math.sin(a * 9), y, z + h * a, 1) for a in t], .0035, tone(K, 'lamplit', .95, emit=1.), 'smoke')
@stage
def fixlamp(b, K):
    slab(K, .55, 3, 3); mud(K, 'clay', (4, .3, 3), (0, .60, 0), .60); e, f, L = lamp(K, (-.07, 0, 0), -.25, 2.0, light=.55, power=.5); K.world('#ffffff', 0.); s = K.area((-.8, -.9, .9), (0, 0, 0), .15, 2.2); q = smoke(K, (.085, -.04, .10)); return dict(f=f, L=L, s=s, q=q)
@moves
def mv_fixlamp(T, K, k, u):
    t = u * k['secs']; x = k['secs'] - 2.6; g = 1 - ease(x - .9, x, t); T['f'].scale = (1 - .3 * (1 - g), 1, max(g, .02) * (1 + .06 * math.sin(t * 11))); T['f'].rotation_euler = (0, (1 - g) * .9 + .10 * math.sin(t * 5), 0); o = t > x; T['f'].hide_render = o; T['L'].hide_render = o; T['s'].hide_render = o; T['q'].hide_render = not o
V('fixlamp', 'fixlamp', ((.0, -.60, .24), (.0, 0, .135)), ((.0, -.50, .20), (.0, 0, .120)), (30, 30), spot='flame', sky='black')
@stage
def dark(b, K):
    slab(K, .55, 6, 6); mat_(K, 1.3, 1.5, (0, .1), 0, .66, .4, 14); d = dish(K, (.0, -.18, .012), .84, 1.5, BOWL, name='bowl', thick=.008); dates(K, 9, .07, (0, -.18, .03), .006, 4, .5, 1.3); jar(K, (.36, .52, .01), .34, .6); K.world('#ffffff', .0005); return dict(d=[o for o in b.data.objects if o.name.startswith('date')])
@moves
def mv_dark(T, K, k, u): n = len(T['d']); [setattr(o, 'hide_render', i >= n * (1 - u * 1.15)) for i, o in enumerate(T['d'])]
V('dark', 'dark', ((.0, -1.02, 1.02), (.0, .10, .02)), ((.0, -.92, .94), (.0, .10, .02)), (29, 29), sky='black', ex=-4.5, black=True)
@stage
def dawn(b, K):
    """the morning after: the bowl is empty, the lamp is cold, the town outside is awake"""
    slab(K, .34, 8, 8); mud(K, 'clay', (6, .3, 3.4), (0, 1.2, 0), .60, hole=(.0, .72, 1.25, 1.05)); K.box('board', (1.45, .42, .05), tone(K, 'plank', .40, bump=(30, .3, .002)), .01, loc=(0, 1.10, .70)); dish(K, (.22, 1.02, .727), .84, 1.6, BOWL, name='bowl', thick=.008); lamp(K, (-.30, 1.02, .727), -2.6, 1.8, lit=False); [house(K, (x, y, -1.4), 2.4, h, 2.2, 0, light=.80, seed=i, doorat=0, beams=True) for i, (x, y, h) in enumerate(((-2.0, 7, 2.6), (1.0, 7.8, 2.3), (3.6, 7.4, 2.8)))]; [palm(K, (x, y, -1.4), h, i, light=.35) for i, (x, y, h) in enumerate(((-.5, 9.5, 4.4), (2.2, 10.5, 4.8), (-3.2, 10.8, 4.6)))]; sunlight(K, 150, 34, fill=.08)
V('dawn', 'dawn', ((.10, -1.62, 1.32), (.0, 1.0, 1.06)), ((.07, -1.36, 1.27), (.0, 1.0, 1.04)), (52, 52), spot='bowl', sky='paper')
@stage
def sill(b, K):
    mud(K, 'clay', (4, .5, 4), (0, .30, -1), .62, hole=(0, 1, 1.0, 1.25)); K.box('board', (1.15, .62, .05), tone(K, 'plank', .40, bump=(30, .3, .002)), .01, loc=(0, .20, -.02)); dish(K, (.22, .06, .005), .84, 1.35, BOWL, name='bowl', thick=.008); lamp(K, (-.24, .05, .005), -2.6, 1.7, lit=False); s = land(K); s.sand((), z=-3, dunes=2.2, seed=11, at=(0, 30), n=700); sunlight(K, 128, 26, fill=.06)
V('sill', 'sill', ((.04, -1.25, .52), (.0, .2, .30)), ((.03, -1.10, .48), (.0, .2, .28)), (29, 29), sky='black', ex=.4)
@stage
def town(b, K):
    K.box('board', (3, .5, .05), tone(K, 'plank', .40, bump=(30, .3, .002)), .01, loc=(0, 0, -.03)); lamp(K, (-.02, 0, 0), -2.7, 1.7, lit=False, light=.60); g = np.random.default_rng(6); W_, N, L = tone(K, 'far', .10), tone(K, 'void', .012), tone(K, 'lamplit', .95, emit=1.)
    for r_ in range(7):
        for i in range(17):
            x, y = (i - 8) * 3.3 + g.uniform(-.6, .6) + 1.6 * (r_ % 2), 12 + r_ * 5.5; h = g.uniform(2.3, 4.2); z = -5.2 + r_ * .55; K.box('house', (2.9, 2.6, h), W_, 0, loc=(x, y, z + h / 2)); [K.box('window', (.46, .02, .62), L, 0, loc=(x + a, y - 1.32, z + h * f)) for a, f in ((-.7, .6), (.65, .62), (0, .3)) if g.random() < .72]
    s = K.area((-1.2, -1.2, 1.2), (0, 0, 0), .2, 14); K.world('#ffffff', .012)
V('town', 'town', ((.03, -.78, .34), (.0, 0, .17)), ((.02, -.66, .31), (.0, 0, .16)), (31, 31), spot='window', sky='black')
cell(0, '0.0 0.1', 'hungry home', cut=.62, sea=('home',))
cell(1, '0.2 0.3', 'one', sea=1.)
ask(2, ('tiny', 'KEEP IT FOR THE CHILDREN', 'تُبقيه للصبيان'), ('guest', 'GIVE IT TO THE GUEST', 'تُقدّمه للضيف'))
cell(5, '2.0 2.1', 'asleep served', cut=.62, sea=1.)
cell(8, '2.2 2.3', 'fixlamp', sea=1.)
cell(7, '3.0 3.1', 'dark')
cell(6, '4.0 4.1', 'dawn', sea=1.)
cell(3, '4.2 4.3', 'sill')
cell(4, '5.0', 'town', sea=1.)
