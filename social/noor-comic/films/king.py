"""You threw your brother into a well; years later you beg the man who guards the grain, and it is him. Qur'an 12. The one colour is wheat. You stand where the brothers stood, never where Joseph stood: he is not drawn, nor any place for him."""
from inkkit import *
SPOT = '#D9A02B'; SOURCE = "Qur'an 12:15 to 93"; END = '5.2'
VERSE = dict(after=4, file='012092', a=.5, b=9.0, ar='قَالَ لَا تَثْرِيبَ عَلَيْكُمُ ٱلْيَوْمَ ۖ يَغْفِرُ ٱللَّهُ لَكُمْ ۖ وَهُوَ أَرْحَمُ ٱلرَّٰحِمِينَ', en='He said, "No blame will there be upon you today. Allah will forgive you; and He is the most merciful of the merciful."', ref="Qur'an 12:92")
@stage
def well_(b, K): slab(K, .84, 14, 14, bump=(4, .4, .02)); well(K, (0, .55), .62, water=False); rope(K, [(-.30, .30, .30), (-.34, -.02, .60), (-.40, -.16, .52), (-.46, -.36, .06), (-.78, -.50, .016), (-.86, -.80, .016), (-.62, -.92, .016)], .017, .70, loose=(.90, 1.02, 2.2)); tunic(K, (.12, -1.02, 0), .25, 1.15, stain=0); K.lathe('hole', [(0, .004), (.60, .004)], tone(K, 'void', .012), 60, loc=(0, .55, 0)); sunlight(K, 156, 50, fill=.05)
V('well', 'well_', ((.10, -2.35, 2.35), (.03, -.05, .1)), ((.06, -2.05, 2.1), (.03, -.12, .1)), (39, 39), sky='paper')
@stage
def shirt(b, K):
    slab(K, .46, 14, 14, bump=(4, .4, .02)); T = dict(e=tunic(K, (0, 0, 0), .10, 1.0, stain=1.25)); g = np.random.default_rng(6)
    for i in range(7): a = i * .9; land(K).stone((.05 + .03 * g.random(), .04, .035), 5 + i, 'pebble', loc=(.55 * math.cos(a) + .05, .62 * math.sin(a), .012), rot=(0, 0, a))
    sunlight(K, 146, 44, fill=.10); return T
V('shirt', 'shirt', ((.02, -.62, 1.12), (.0, .02, 0)), ((.01, -.42, .84), (.0, .0, 0)), (30, 30))
@stage
def empty(b, K):
    X, Y = np.meshgrid(np.linspace(-3, 3, 60), np.linspace(-2, 6, 60)); slab(K, .84, 14, 14, bump=(4, .4, .02)); g = np.random.default_rng(5); C = [(x * .62 + g.uniform(-.2, .2) + .3 * (y % 2), y * .52 + g.uniform(-.17, .17) - 1.4) for x in range(-5, 6) for y in range(12)]; from scipy.spatial import Voronoi; v = Voronoi(np.array(C)); D = tone(K, 'cracks', .02)
    for a, b_ in v.ridge_vertices:
        if a < 0 or b_ < 0: continue
        p, q = v.vertices[a], v.vertices[b_]
        if max(abs(p[0]), abs(q[0])) > 3.4 or max(abs(p[1]), abs(q[1])) > 5.5: continue
        n = 9; t = np.linspace(0, 1, n); w = .012 + .010 * g.random(); d = (q - p) / (np.linalg.norm(q - p) + 1e-9); o = np.array([-d[1], d[0]]); j = g.normal(0, .010, n); c = [p + (q - p) * k + o * e for k, e in zip(t, j)]; K.flat('cracks', [[tuple(a_ + o * w * (.6 + .5 * g.random())) for a_ in c] + [tuple(a_ - o * w * (.6 + .5 * g.random())) for a_ in c[::-1]]], .001, 0, D, loc=(0, 0, .002))
    dish(K, (-.16, -.10, 0), .60, 1.5, BOWL, name='bowl', thick=.008); dish(K, (.30, .20, .055), .60, 1.2, BOWL, rot=(.5, .35, 0), name='bowl', thick=.008); dish(K, (.16, -.46, 0), .60, 1.1, BOWL, name='bowl', thick=.008); jar(K, (-.52, .62, .12), .62, .50, rot=.4).rotation_euler = (1.35, .2, .9); sunlight(K, 214, 40, fill=.07)
V('empty', 'empty', ((.10, -1.85, 1.25), (.0, .28, .02)), ((.06, -1.55, 1.10), (.0, .24, .02)), (31, 31), sky='paper')
@stage
def mouth(b, K):
    """the round mouth of a granary, seen as the well was seen: full to the edge"""
    slab(K, .84, 14, 14, bump=(4, .4, .02)); K.lathe('rim', [(.60, 0), (.62, .20), (.66, .26), (.86, .26), (.92, .20), (1.0, 0)], tone(K, 'clay.7', .70, bump=(6, .5, .02)), 90, loc=(0, .55, 0)); wheat(K, (0, .55, .20), .63, .16, 420, 3, 3.6, slope=2.); tub(K, (.80, -.52, 0), .20, .24, .42); wheat(K, (.80, -.52, .19), .20, .10, 90, 4, 2.4); [wheat(K, (x, y, 0), .10, .03, 20, 9 + i, 2.4) for i, (x, y) in enumerate(((.42, -.66),))]; limp(K, (-.42, -.78, 0), .35, 1.0); sunlight(K, 156, 62, fill=.12)
V('mouth', 'mouth', ((.10, -2.0, 2.35), (.05, .06, .1)), ((.06, -1.75, 2.1), (.05, .04, .1)), (36, 36), spot='!wheat grain', sky='paper')
@stage
def deep(b, K): slab(K, .84, 14, 14, bump=(4, .4, .02)); well(K, (0, .55), .62, water=False); rope(K, [(.05, -.42, .02), (.03, -.24, .44), (.02, -.09, .56), (.03, .08, .30), (.03, .12, -.60), (.03, .13, -3.0)], .020, .80, twist=TAU / .16); K.lathe('hole', [(0, .004), (.60, .004)], tone(K, 'void', .012), 60, loc=(0, .55, 0)); sunlight(K, 156, 50, fill=.03)
V('deep', 'deep', ((.0, -.95, 2.05), (.0, .42, .1)), ((.0, -.40, 1.50), (.0, .50, .0)), (27, 27), sky='paper')
@stage
def hide(b, K):
    slab(K, .46, 14, 14, bump=(4, .4, .02)); e = sack(K, (0, 0, 0), .3, 1.0, 1., .66, grain=False); e.scale = (1.05, 1.05, .92); a = [(.225 * math.cos(q), .20 * math.sin(q), .505) for q in np.linspace(0, TAU, 40, endpoint=False)]; rope(K, a + [a[0]], .012, .50); t = tunic(K, (.10, -.10, .56), .4, .62, stain=0); t.rotation_euler = (1.1, .25, .35); sunlight(K, 214, 44, fill=.09)
V('hide', 'hide', ((.0, -1.55, 1.05), (.02, .0, .42)), ((.0, -1.35, .98), (.02, .0, .42)), (32, 32))
@stage
def own(b, K): slab(K, .84, 14, 14, bump=(4, .4, .02)); tunic(K, (0, -.68, 0), .06, .95, stain=1.25); wheat(K, (0, 1.35, 0), 1.35, .95, 700, 3, 4.2, slope=1.1); sunlight(K, 146, 42, fill=.10)
V('own', 'own', ((.0, -1.85, 1.35), (.0, .0, .22)), ((.0, -1.62, 1.22), (.0, .0, .22)), (32, 32), spot='!wheat grain', sky='paper')
@stage
def sacks(b, K):
    slab(K, .84, 40, 14, bump=(3, .4, .02)); wheat(K, (0, 3.9, 0), 2.9, 2.0, 900, 3, 7., slope=1.1); O = []
    for i in range(5): O.append(limp(K, ((i % 2) * .66 - .34, -1.05 + (i // 2) * .74 + .2 * (i % 2), 0), (.2, -.25, .1, -.1, .3)[i], 1.0, seed=i + 1, patch=i % 2 == 0))
    sunlight(K, 150, 40, fill=.09); return dict(o=O)
@moves
def mv_sacks(T, K, k, u):
    t = u * k['secs']
    for i, o in enumerate(T['o'][::-1]): x = .5 + i * .8; q = min(1, max(0, (t - x) / .35)); o.location[2] = 1.5 * (1 - q * q); o.rotation_euler[0] = .5 * (1 - q); [setattr(c, 'hide_render', t < x) for c in o.children]
V('sacks', 'sacks', ((.05, -3.4, 2.0), (.0, .35, .85)), ((.03, -3.0, 1.8), (.0, .40, .85)), (37, 37), spot='!wheat grain', sky='paper')
@stage
def store(b, K): slab(K, .30, 14, 14); hut(K, 0, .30, (0, 0, 1.5, 2.5), d=.4); K.box('frame', (.14, .2, 2.5), tone(K, 'frame', .16), .01, loc=(-.80, -.14, 1.25)); K.box('frame', (.14, .2, 2.5), tone(K, 'frame', .16), .01, loc=(.80, -.14, 1.25)); K.box('frame', (1.9, .24, .16), tone(K, 'frame', .16), .01, loc=(0, -.14, 2.58)); wheat(K, (0, 1.9, 0), 2.2, 2.0, 800, 3, 6., slope=1.05); wheat(K, (.12, -.02, 0), .86, .34, 260, 5, 6., slope=1.2); K.sun((.3, .75, -.75), 3.0, ang=.01); sunlight(K, 200, 50, power=1.2, fill=.10)
V('store', 'store', ((.0, -4.0, 1.45), (0, 0, 1.45)), ((.0, -3.4, 1.40), (0, 0, 1.40)), (32, 32), spot='!wheat grain')
@stage
def family(b, K):
    slab(K, .84, 40, 40, bump=(3, .4, .02)); [mud(K, 'clay', (6, 1.0, 4.4), (d * 4.3, 0, 0), .74, seed=2) for d in (-1, 1)]; mud(K, 'clay', (2.9, 1.0, 1.0), (0, 0, 3.4), .74); [K.box('leaf_', (1.18, .10, 3.3), tone(K, 'gatewood', .30), .01, loc=(d * 1.30, -1.05, 1.68), rot=(0, 0, d * 1.42)) for d in (-1, 1)]; g = np.random.default_rng(4)
    for i in range(16):
        y = -4.0 + i * .36; x = .12 * math.sin(i * 2.1) + .46 * (i % 2 * 2 - 1); q = i % 4
        if q == 0: bundle_(K, (x, y, 0), .30, i, (.50, .66, .40)[i % 3], seed=i)
        elif q == 1: jar(K, (x, y, 0), .66, .52, rot=i)
        elif q == 2: K.lathe('roll', [(0, -.42), (.12, -.42), (.12, .42), (0, .42)], tone(K, 'straw.62', .62), 30, loc=(x, y, .12), rot=(0, math.pi / 2, .3)); [K.lathe('strap', [(.12, z), (.127, z), (.127, z + .04), (.12, z + .04)], tone(K, 'iron', .10), 30, loc=(x, y, .12), rot=(0, math.pi / 2, .3)) for z in (-.26, .22)]
        else: bundle_(K, (x, y, 0), .20, i, .60, seed=i + 3)
    wheat(K, (-1.3, 5.2, 0), 1.9, 1.6, 200, 3, 7.); wheat(K, (1.6, 6.0, 0), 2.1, 1.9, 200, 4, 7.); sunlight(K, 236, 38, fill=.16)
V('family', 'family', ((.30, -6.9, 2.7), (0, 0, .95)), ((.22, -6.3, 2.5), (0, 0, .95)), (37, 37), spot='!wheat grain', sky='paper')
@stage
def measure(b, K): slab(K, .40, 6, 6); mat_(K, 1.3, 1.0, (0, .1), .08, .70, .36, 14); tub(K, (0, 0, .012), .15, .19, .70); T = dict(); wheat(K, (0, 0, .16), .152, .10, 240, 3, 1.5, slope=1.3); wheat(K, (.23, -.10, .012), .055, .015, 22, 5, 1.5); sunlight(K, 146, 44, fill=.09); return T
V('measure', 'measure', ((.02, -.62, .62), (.02, .0, .10)), ((.02, -.54, .56), (.02, .0, .10)), (32, 32), spot='!wheat grain')
cell(0, '0.0 0.1', 'well')
cell(1, '0.2', 'shirt')
cell(2, '1.0', 'empty')
cell(5, '1.1', 'mouth', sea=1.)
cell(4, '1.2', 'deep')
ask(3, ('hide', 'SAY NOTHING', 'تسكت'), ('own', 'OWN UP', 'تعترف'))
cell(6, '3.0 3.1 3.2', 'sacks', sea=1.)
cell(7, '4.0 4.1 v', 'store', sea=1.)
cell(8, '5.0 5.1', 'family measure', cut=.60, sea=1., when='5.0 5.1')
