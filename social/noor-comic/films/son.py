"""Your mother does not share your faith. Sahih al-Bukhari 2620, 5978, Qur'an 60:8 (its meaning is told, no verse is shown). The one colour is the blue rope: the tie."""
from inkkit import *
SPOT = '#2D6CB0'; SOURCE = "Sahih al-Bukhari 2620, Qur'an 60:8"; END = '4.3'
@stage
def shutdoor(b, K):
    slab(K, .46, 8, 8); mud(K, 'clay', (6, .3, 3.6), (0, 1.2, 0), .40, hole=(0, 0, .95, 2.0)); door(K, (0, 1.16, .05), light=.30, step=False); L = tone(K, 'lamplit', .95, emit=1.); K.box('gap', (.95, .02, .05), L, 0, loc=(0, 1.05, .025)); K.mesh('gap', [(-.47, 1.0, .004), (.47, 1.0, .004), (.70, .10, .004), (-.70, .10, .004)], [(0, 1, 2, 3)], L); sunlight(K, 150, 58, 1.6, fill=.05)
V('shutdoor', 'shutdoor', ((.10, -1.9, 1.30), (.0, .8, .78)), ((.06, -1.6, 1.24), (.0, .8, .76)), (31, 31), ex=-.6)
def pack(K, loc, rot=0., s=1.): return bundle(K, tone(K, 'cotton.8', .80, bump=(200, .3, .001)), loc, rot, s)
@stage
def step(b, K):
    blocks(K, (12, 10), .42, .80, (0, -1.6), 4); mud(K, 'clay', (7, .3, 3.6), (0, .3, 0), .74, hole=(0, 0, .95, 2.0)); door(K, (0, .16, .10), light=.34, seed=3); K.box('stair', (1.5, .5, .10), tone(K, 'sill', .70), .015, loc=(0, -.10, .05)); pack(K, (-.16, -.22, .10), .3, 1.55); shoes(K, (.28, -.20, .10), .1, 1.05, light=.30, seed=3); K.lathe('stick', [(0, 0), (.014, 0), (.011, 1.05), (.016, 1.09), (0, 1.10)], tone(K, 'handle', .42), 20, loc=(-.66, -.18, .0), rot=(-.17, .06, 0)); sunlight(K, 226, 42, fill=.09)
V('step', 'step', ((.25, -2.2, 1.05), (.0, 0, .66)), ((.18, -1.9, .95), (.0, 0, .62)), (30, 30))
@stage
def ring(b, K): door(K, (0, 0, 0), light=.42, seed=2, planks=6); sunlight(K, 205, 40, fill=.08)
@moves
def mv_ring(T, K, k, u): pass
V('ring', 'ring', ((.12, -.80, 1.02), (.20, 0, .95)), ((.18, -.62, 1.0), (.25, 0, .95)), (34, 34))
@stage
def shut(b, K): slab(K, .46, 8, 8); mud(K, 'clay', (6, .3, 3.6), (0, 1.2, 0), .40, hole=(0, 0, .95, 2.0)); door(K, (0, 1.16, .05), light=.30, step=False); K.box('bar', (1.35, .06, .13), tone(K, 'beam', .30), .01, loc=(0, 1.0, 1.05)); [K.box('hook', (.07, .10, .20), tone(K, 'iron', .10), .01, loc=(x, 1.02, 1.02)) for x in (-.57, .57)]; sunlight(K, 150, 50, fill=.06)
V('shut', 'shut', ((.08, -.75, 1.22), (.0, 1.1, 1.05)), ((.06, -.62, 1.20), (.0, 1.1, 1.05)), (32, 32))
@stage
def open_(b, K):
    slab(K, .46, 8, 8); mud(K, 'clay', (6, .3, 3.6), (0, 1.2, 0), .40, hole=(0, 0, .95, 2.0)); K.box('day', (3, .02, 3), tone(K, 'lamplit', .95, emit=1.), 0, loc=(0, 2.6, 1.2)); door(K, (0, 1.16, .05), light=.30, step=False, ajar=1.2); K.mesh('beamlight', [(-.45, 1.0, .004), (.47, 1.0, .004), (.86, -.6, .004), (-.86, -.6, .004)], [(0, 1, 2, 3)], tone(K, 'lamplit', .95, emit=1.)); pack(K, (.12, 1.55, 0), .3, 1.6); sunlight(K, 150, 50, 1.4, fill=.05)
V('open', 'open_', ((.08, -1.35, 1.12), (.02, 1.1, .72)), ((.06, -1.15, 1.08), (.02, 1.1, .72)), (32, 32), spot='day beamlight', ex=-.7)
R1 = [(-.10, 2.05, .05), (-.02, 1.55, .02), (.10, 1.2, .015), (.04, .85, .015), (-.16, .40, .015), (.12, .02, .02), (.02, -.35, .02)]
@stage
def rope1(b, K):
    slab(K, .84, 10, 10, bump=(5, .4, .02)); mat_(K, 1.15, .80, (0, -.40), 0, .70, .36, 12); mud(K, 'clay', (2.4, .22, .42), (-1.66, 1.2, 0), .62); mud(K, 'clay', (2.4, .22, .42), (1.66, 1.2, 0), .62); [K.box('plank', (.176, .05, .40), tone(K, 'plank0.42', .42, bump=(30, .3, .002)), .004, loc=(-.37 + i * .185, 1.2, .245)) for i in range(5)]; pack(K, (-.12, 2.12, 0), .3, 1.5)
    rope(K, R1, .034); t = np.linspace(0, TAU * 1.6, 60); rope(K, np.array([(.02 + (.05 + .045 * a / TAU) * math.cos(a), -.42 + (.05 + .045 * a / TAU) * math.sin(a), .03) for a in t]), .034); cushion(K, (-.34, -.42, .012), .34, .11, .1, .84); sunlight(K, 148, 46, fill=.09)
V('rope1', 'rope1', ((.0, -.95, 2.70), (.0, .98, 0)), ((.0, -.80, 2.52), (.0, .94, 0)), (28, 28), spot='!rope')
@stage
def two(b, K):
    slab(K, .40, 6, 6); mat_(K, 2.4, 1.5, (0, .3), 0, .70, .36, 20); K.lathe('tray', [(0, .10), (.36, .10), (.38, .115), (.385, .115), (.37, .09), (.10, .085), (.10, .012), (0, .012)], tone(K, 'brass', .74), 90, loc=(0, .10, 0)); [cup(K, (x, .02, .10), 1.35, handle=False) for x in (-.17, .17)]; dish(K, (0, .22, .10), .9, .85); dates(K, 24, .075, (0, .22, .11), .03, 3, .24, 1.); K.lathe('pot', [(0, 0), (.05, 0), (.075, .03), (.070, .09), (.035, .15), (.040, .19), (.018, .215), (.006, .24), (0, .245)], tone(K, 'pot.3', .3), 60, loc=(.24, .26, .10)); [cushion(K, (x, .30, .012), .46, .14, y, .84) for x, y in ((-.70, .3), (.70, -.3))]
    P = [(-.72, -.02, .03), (-.50, -.32, .02), (-.18, -.44, .02), (.12, -.36, .02), (.45, -.42, .02), (.72, -.05, .03)]; rope(K, P, .030); sunlight(K, 140, 46, fill=.09)
V('two', 'two', ((.0, -1.22, 1.42), (.0, .20, .05)), ((.0, -1.08, 1.30), (.0, .19, .05)), (28, 28), spot='!rope')
@stage
def many(b, K):
    slab(K, .84, 16, 30, bump=(4, .4, .02)); g = np.random.default_rng(3); P = []
    for i in range(6): y = 1.0 + 3.0 * i; a = .8 * (-1) ** i; house(K, (-1.75, y, 0), 2.7, 2.6 + .4 * (i % 2), 3, math.pi / 2, doorat=.0, wins=((-.95, 1.8), (.95, 1.8)), seed=i); house(K, (1.75, y, 0), 2.7, 2.9 - .4 * (i % 2), 3, -math.pi / 2, doorat=.0, wins=((-.95, 1.8), (.95, 1.8)), seed=i + 9); P += [(-1.45, y, .10), (-.5, y + .3, .03), (.5, y + .4, .03), (1.45, y, .10), (.9, y + 1.0, .03), (-.6, y + 2.0, .03)]
    rope(K, np.array(line(P[:-2], 700)), .075); sunlight(K, 232, 52, fill=.12)
V('many', 'many', ((.15, -1.9, 2.35), (.0, 4.2, .55)), ((.10, -1.4, 2.25), (.0, 4.5, .55)), (28, 28), spot='!rope', hz=.36)
@stage
def fray(b, K):
    mud(K, 'clay', (9, .3, 6), (0, .55, -2.4), .40); P = np.array([(x, 0, .02 * math.sin(x * 3)) for x in np.linspace(-1.2, 1.2, 260)]); g = np.random.default_rng(4); m = tone(K, 'rope0.62', .62, bump=(500, .6, .001)); O = rope(K, P[:122], .052); O += rope(K, P[138:], .052); T = []
    for i in range(7): a = i * TAU / 7; T.append(tube(K, [(-.11 + .22 * q, .030 * math.cos(a + q) * (1 + .3 * math.sin(q * 3)), .034 * math.sin(a + q) * (1 + .5 * math.sin(q * 3.1)) + .003) for q in np.linspace(0, 1, 9)], .0085, m, 'rope'))
    for i in range(26): s = (-1) ** i; a = g.uniform(0, TAU); L = g.uniform(.05, .13); T.append(tube(K, [(s * (-.115 + L * q), (.045 + .05 * q * q) * math.cos(a), (.045 + .07 * q * q) * math.sin(a) - .03 * q * q) for q in np.linspace(0, 1, 6)], .0055, m, 'rope'))
    sunlight(K, 214, 46, fill=.10)
V('fray', 'fray', ((.05, -.92, .10), (.0, 0, .10)), ((.02, -.74, .07), (.0, 0, .08)), (32, 32), spot='rope')
@stage
def flood(b, K):
    slab(K, .46, 8, 8); mud(K, 'clay', (6, .3, 3.6), (0, 1.2, 0), .34, hole=(0, 0, .95, 2.0)); L = tone(K, 'lamplit', .95, emit=1.); K.box('day', (3, .02, 3), L, 0, loc=(0, 2.6, 1.2)); door(K, (0, 1.16, .05), light=.30, step=False, ajar=1.45); K.mesh('beamlight', [(-.45, 1.0, .004), (.47, 1.0, .004), (1.05, -1.5, .004), (-1.05, -1.5, .004)], [(0, 1, 2, 3)], L); pack(K, (.0, 0.12, .0), .3, 1.5); [cup(K, (x, -.36, .005), 1.5, handle=False) for x in (-.20, .20)]; shoes(K, (.05, 1.05, .0), 3.0, 1.1, light=.3, seed=3); sunlight(K, 150, 50, 1.4, fill=.05)
V('flood', 'flood', ((.08, -2.0, 1.25), (.0, .75, .75)), ((.05, -1.75, 1.18), (.0, .75, .75)), (30, 30), spot='day beamlight', ex=-.7)
cell(0, '0.0', 'shutdoor')
cell(3, '0.1 0.2', 'step')
cell(4, '0.3', 'ring')
ask(1, ('shut', 'KEEP IT SHUT', 'تُبقي الباب مغلقًا'), ('open', 'OPEN THE DOOR', 'تفتح لها الباب'))
cell(2, '2.0 2.1', 'rope1', sea=1.)
cell(5, '2.2', 'two', sea=1.)
cell(8, '3.0 3.1 3.2', 'many', sea=1.)
cell(7, '4.0 4.1', 'fray', sea=1.)
cell(6, '4.2', 'flood', sea=1.)
