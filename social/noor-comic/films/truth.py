"""You stayed home without a reason, and now you are good with words. Sahih al-Bukhari 4418, Qur'an 9:118. An excuse is a tangle of ink, the truth is one straight line: that line is the one colour. Nobody is drawn, and nothing marks a place for anyone."""
from inkkit import *
SPOT = '#C02A35'; SOURCE = "Sahih al-Bukhari 4418, Qur'an 9:118"; END = '5.0 5.1'
@stage
def road(b, K):
    s = land(K); s.sand((), ripple=1.4, dunes=2.2, seed=11, n=1000); g = np.random.default_rng(3)
    for i in range(34): x, q = float(g.uniform(-9, 9)), float(g.uniform(-1.5, 30)); w = float(g.uniform(.10, .34)); s.stone((w, w * .8, w * .42), i, 'rock', loc=(x, q, float(s.ground(x, q)) + .02), rot=(0, 0, i))  # low stones, never a pile: a pile looks like somebody standing
    for i, (x, q) in enumerate(((-5.2, 21), (-3.9, 23), (-2.4, 20.5), (-1.2, 24), (3.1, 22), (4.4, 25), (5.9, 21.5))): palm(K, (x, q, float(s.ground(x, q)) - .1), h=3.4 + .5 * (i % 3), seed=i + 1)
    sunlight(K, 214, 62, fill=.10)
V('road', 'road', ((.1, -4.6, 1.9), (.1, 8, .9)), ((.1, -3.4, 1.8), (.1, 8, .9)), (33, 33), sky='paper', hz=.40)
def web(K, at, r, n=9, rings=6, rot=(math.pi / 2, 0, 0), a0=math.pi, a1=1.5 * math.pi, m=None, w=.0022):
    """a spider's web in a corner"""
    e = K.empty('wb', at); e.rotation_euler = rot; m = m or tone(K, 'thread', .06); A = np.linspace(a0, a1, n); g = np.random.default_rng(2); R = r * g.uniform(.86, 1.05, n)
    for a, q in zip(A, R): tube(K, [(0, 0, 0), (q * math.cos(a) * .5, q * math.sin(a) * .5, 0), (q * math.cos(a), q * math.sin(a), 0)], w, m, 'web', e, 3)
    for k in range(1, rings + 1):
        for (a, q), (b_, p) in zip(zip(A, R), zip(A[1:], R[1:])): f = k / (rings + .6); u, v = np.array([math.cos(a), math.sin(a)]) * q * f, np.array([math.cos(b_), math.sin(b_)]) * p * f; c = (u + v) / 2 * .93; tube(K, [(*u, 0), (*c, 0), (*v, 0)], w * .8, m, 'web', e, 3)
    return e
@stage
def home(b, K):
    slab(K, .46, 8, 8); hut(K, .4, .70, None); K.lathe('peg', [(0, 0), (.022, 0), (.022, .16), (.034, .17), (.034, .20), (0, .20)], tone(K, 'peg', .30), 20, loc=(.12, .24, 1.42), rot=(math.pi / 2 - .3, 0, 0)); th, v = np.meshgrid(np.linspace(0, TAU, 90), np.linspace(0, 1, 70)); q = np.interp(v, (0, .05, .3, .62, .85, .94, 1), (.0, .10, .185, .165, .055, .040, .050)); surf(K, 'skin', q * np.cos(th) + .05 * np.sin(v * 3), q * np.sin(th) * .62 + .16, .56 + .70 * v, tone(K, 'skin', .50, bump=(30, .5, .004))); tube(K, [(.0, .15, 1.20), (.05, .14, 1.36), (.12, .11, 1.50), (.10, .13, 1.34), (.05, .15, 1.20)], .010, tone(K, 'strap', .16), 'strap')
    pack(K, (-.34, -.02, 0), .4, 1.7) if False else bundle_(K, (-.40, -.02, 0), .27, .6, .74, seed=2); K.lathe('stick', [(0, 0), (.018, 0), (.014, 1.35), (.021, 1.40), (0, 1.42)], tone(K, 'handle', .42), 20, loc=(.56, .02, 0), rot=(-.18, .05, 0)); web(K, (.66, .10, 1.36), .62, a0=math.pi * .98, a1=math.pi * 1.52, rot=(math.pi / 2, 0, .0)); web(K, (-.20, .10, .34), .24, 7, 4, a0=-.4, a1=1.7); sunlight(K, 222, 44, fill=.12)
V('home', 'home', ((.05, -2.0, 1.10), (.02, .2, .78)), ((.04, -1.75, 1.05), (.02, .2, .76)), (31, 31))
@stage
def back(b, K):
    """the mosque of that time: trunks of palms, a roof of palm leaves, bare ground; nobody in it"""
    slab(K, .84, 30, 30, bump=(3, .4, .02)); mud(K, 'clay', (14, .4, 3.0), (0, 6.2, 0), .74); B = tone(K, 'trunk', .34, bump=(14, .8, .03))
    for j in range(3):
        for i in range(5): K.lathe('trunk', [(0, 0)] + [(.15 + .022 * (k % 2), k * .13) for k in range(22)] + [(0, 2.8)], B, 24, loc=((i - 2) * 1.7, 1.2 + j * 1.8, 0))
        K.box('beam', (9.4, .16, .16), tone(K, 'beam', .30), .02, loc=(0, 1.2 + j * 1.8, 2.86))
    g = np.random.default_rng(3); L = tone(K, 'thatch', .40); K.box('roof_', (9.6, 5.6, .06), L, 0, loc=(0, 3.0, 2.98))
    for i in range(150): x, y = g.uniform(-4.6, 4.6), g.uniform(.5, 5.6); a = g.normal(math.pi / 2, .25); tube(K, [(x - .7 * math.cos(a), y - .7 * math.sin(a), 3.02 + .10 * g.random()), (x, y, 3.10 + .08 * g.random()), (x + .7 * math.cos(a), y + .7 * math.sin(a), 3.02)], .035, L, 'thatch', None, 3)
    sunlight(K, 214, 40, fill=.10)
V('back', 'back', ((.4, -4.4, 1.75), (0, 1.6, 2.35)), ((.3, -3.8, 1.7), (0, 1.6, 2.30)), (30, 30), sky='paper')
@stage
def heap(b, K):
    g = np.random.default_rng(4); T = []
    for i in range(24):
        x, z = ((i % 4) - 1.5) * .62 + g.uniform(-.10, .10) + .3 * (i // 4 % 2) - .15, 2.02 - (i // 4) * .38 + g.uniform(-.05, .05); y = -.03 * i; w = g.uniform(.62, .80); h = w * .56; e = K.empty('ex', (x, y, z)); bubble(K, (0, 0, 0), w, h, (g.choice([-.35, .35]), -1.35), light=.86, name='say', par=e); scribble(K, (0, -.012, 0), w * .74, h * .66, 3, r=.0065, seed=i, par=e); T.append(e)
    sunlight(K, 214, 60, fill=.6); return dict(e=T)
@moves
def mv_heap(T, K, k, u): t = u * k['secs']; [(setattr(e, 'scale', (max(.001, .5 + .5 * ease(.1 + i * .10, .30 + i * .10, t)),) * 3), [setattr(o, 'hide_render', t < .1 + i * .10) for o in e.children_recursive]) for i, e in enumerate(T['e'])]
V('heap', 'heap', ((0, -3.6, 1.15), (0, 0, 1.12)), ((0, -3.3, 1.13), (0, 0, 1.10)), (34, 34), sky='paper')
@stage
def turn(b, K):
    """your turn: a bubble with nothing in it yet"""
    s = land(K); slab(K, .84, 30, 30, bump=(3, .4, .02)); bubble(K, (0, 0, 1.05), 1.35, .92, (-.22, -1.42), light=.96, name='say'); sunlight(K, 214, 50, fill=.10)
V('turn', 'turn', ((.0, -3.1, 1.25), (0, 0, .82)), ((.0, -2.6, 1.15), (0, 0, .82)), (36, 36))
@stage
def tangle(b, K): bubble(K, (0, 0, .5), 1.30, .72, (-.30, -1.30), light=.96, name='say'); T = scribble(K, (0, -.014, .5), 1.0, .50, 4, r=.0085, seed=5, wild=1.2); sunlight(K, 214, 60, fill=.5); return dict(o=T)
@moves
def mv_tangle(T, K, k, u): [setattr(o.data, 'bevel_factor_end', max(0., ease(.2 + i * .5, 1.0 + i * .5, u * k['secs']))) for i, o in enumerate(T['o'])]
V('tangle', 'tangle', ((0, -1.9, .46), (0, 0, .44)), ((0, -1.8, .46), (0, 0, .44)), (37, 37))
@stage
def straight(b, K): bubble(K, (0, 0, .5), 1.30, .72, (.30, -1.30), light=.96, name='say'); o = tube(K, [(-.44, -.014, .5), (0, -.014, .5), (.44, -.014, .5)], .020, tone(K, 'hot', .4), 'hot'); sunlight(K, 214, 60, fill=.5); return dict(o=o)
@moves
def mv_straight(T, K, k, u): T['o'].data.bevel_factor_end = max(.001, ease(.2, 1.1, u * k['secs']))
V('straight', 'straight', ((0, -1.9, .46), (0, 0, .44)), ((0, -1.8, .46), (0, 0, .44)), (37, 37), spot='hot')
@stage
def true(b, K):
    g = np.random.default_rng(8)
    for i in range(36):
        x, z = ((i % 4) - 1.5) * .60 + g.uniform(-.10, .10) + .3 * (i // 4 % 2) - .15, 2.55 - (i // 4) * .37 + g.uniform(-.05, .05); w = g.uniform(.60, .76); h = w * .56; e = K.empty('ex', (x, .4 - .02 * i, z)); bubble(K, (0, 0, 0), w, h, (g.choice([-.35, .35]), -1.35), light=.62, name='say', par=e); scribble(K, (0, -.012, 0), w * .74, h * .66, 3, r=.0065, seed=i, par=e)
    bubble(K, (0, -.45, 1.12), 1.55, .94, None, light=.96, name='mine'); o = tube(K, [(-.54, -.47, 1.12), (0, -.47, 1.12), (.54, -.47, 1.12)], .028, tone(K, 'hot', .4), 'hot'); sunlight(K, 214, 60, fill=.5); return dict(o=o)
@moves
def mv_true(T, K, k, u): T['o'].data.bevel_factor_end = max(.001, ease(.3, 1.4, u * k['secs']))
V('true', 'true', ((0, -3.6, 1.2), (0, 0, 1.12)), ((0, -3.2, 1.2), (0, 0, 1.12)), (36, 36), spot='hot', sky='paper')
@stage
def nights(b, K):
    """fifty nights cut into a wall beside a bolted door"""
    slab(K, .40, 8, 8); hut(K, .4, .62, None); g = np.random.default_rng(3); T = []; D = tone(K, 'void', .012)
    for i in range(50):
        r, c = divmod(i, 10); q = c % 5; x0 = -.47 + (c // 5) * .50; z = 1.70 - r * .23; j = lambda: g.uniform(-.006, .006); Y0 = .235 if i < 49 else .215
        a, b_ = ((x0 + q * .085 + j(), z + .075 + j()), (x0 + q * .085 + j(), z - .075 + j())) if q < 4 else ((x0 - .05, z - .05 + j()), (x0 + .31, z + .05 + j())); T.append(tube(K, [(a[0], Y0, a[1]), ((a[0] + b_[0]) / 2 + j(), Y0, (a[1] + b_[1]) / 2), (b_[0], Y0, b_[1])], .0085 if i < 49 else .012, tone(K, 'hot', .4) if i == 49 else D, 'hot' if i == 49 else 'mark'))
    door(K, (1.02, .20, 0), light=.30, step=False, seed=4, ring=False); K.box('bolt', (.62, .07, .10), tone(K, 'iron', .10), .01, loc=(.74, .10, 1.10)); sunlight(K, 222, 44, fill=.12); return dict(o=T)
@moves
def mv_nights(T, K, k, u): t = u * k['secs']; n = 50 * min(1, max(0, t / max(.1, k['secs'] - .5))) ** .8; [setattr(o, 'hide_render', i >= n) for i, o in enumerate(T['o'])]
V('nights', 'nights', ((.16, -2.5, 1.25), (.34, .2, .98)), ((.12, -2.2, 1.22), (.28, .2, 1.02)), (32, 32), spot='hot')
@stage
def shout(b, K):
    slab(K, .84, 60, 60, bump=(2, .4, .03)); X, Y = np.meshgrid(np.linspace(-16, 16, 260), np.linspace(-6, 6, 120)); r = np.sqrt((X / 8.5) ** 2 + (Y / 5.0) ** 2); Z = 8.4 * np.clip(1 - r, 0, 1) ** .9 * (1 + .9 * (noise(X * .55 + 9, Y * .55 + 9, 4, 5) - .5)) + 3.2 * np.clip(1 - np.sqrt(((X - 8) / 6) ** 2 + (Y / 4) ** 2), 0, 1) + 2.6 * np.clip(1 - np.sqrt(((X + 9) / 6) ** 2 + (Y / 4) ** 2), 0, 1) + .9 * (np.abs(noise(X * 1.3, Y * 1.3, 7, 5) - .5)) * np.clip(1.2 - r, 0, 1); surf(K, 'mount', X, Y + 17, Z - .1, tone(K, 'mount', .62)); g = np.random.default_rng(2)
    for i in range(9): x = (i - 4) * 1.55; house(K, (x + g.uniform(-.2, .2), 5.0 + .5 * (i % 3), 0), 1.6, 1.5 + .7 * g.random(), 1.8, 0, doorat=0 if i % 2 else None, wins=((-.45, 1.15), (.45, 1.15)) if i % 2 == 0 else (), beams=False, seed=i)
    e = K.empty('cry', (-2.9, 11.5, 10.6)); bubble(K, (0, 0, 0), 7.4, 3.9, None, name='hot', light=.4, par=e, spikes=17, seed=3); sunlight(K, 232, 26, fill=.10); return dict(e=e)
@moves
def mv_shout(T, K, k, u): t = u * k['secs']; w = k.get('cue', 1.8); q = ease(w, w + .22, t); s = q * (1 + .16 * math.exp(-max(0, t - w - .2) * 5) * math.sin(max(0, t - w - .2) * 18)); T['e'].scale = (max(.001, s),) * 3; [setattr(c, 'hide_render', t < w) for c in T['e'].children]
V('shout', 'shout', ((.0, -4.9, 2.0), (0, 8, 5.3)), ((.0, -4.1, 2.0), (0, 8, 5.2)), (31, 31), spot='hot', sky='paper')
@stage
def doors(b, K):
    slab(K, .84, 16, 40, bump=(4, .4, .02)); T = []; H = tone(K, 'hot', .4)
    for i in range(6):
        y = .8 + 2.9 * i
        for d in (-1, 1): h = house(K, (d * 1.75, y + (.8 if d > 0 else 0), 0), 2.7, 2.7 + .4 * ((i + (d > 0)) % 2), 3, -d * math.pi / 2, wins=((-.95, 1.8), (.95, 1.8)), seed=i + 9 * (d > 0)); K.box('hot', (.94, .03, 1.98), H, 0, loc=(0, -.012, .99), par=h); q = door(K, (0, -.03, 0), par=h, seed=i, step=True); T.append((q, .4 + .28 * i + .12 * (d > 0)))
    sunlight(K, 232, 52, fill=.12); return dict(d=T)
@moves
def mv_doors(T, K, k, u): [swing(K, q, -1.5 * ease(a, a + .7, u * k['secs'])) for q, a in T['d']]
V('doors', 'doors', ((.15, -2.4, 1.9), (.0, 4.2, .95)), ((.10, -1.8, 1.85), (.0, 4.5, .95)), (29, 29), spot='hot', hz=.36, sky='paper')
cell(0, '0.0', 'road')
cell(1, '0.1', 'home')
cell(2, '1.0 1.1', 'back heap', cut=.62, when='1.0 1.1')
cell(5, '1.2', 'turn')
ask(4, ('tangle', 'MAKE AN EXCUSE', 'تعتذر بعذر'), ('straight', 'TELL THE TRUTH', 'تقول الصدق'))
cell(3, '2.0 2.1 2.2', 'true', sea=1.)
cell(6, '3.0', 'nights', sea=1.)
cell(7, '3.1 3.2 3.3', 'shout', sea=1.)
cell(8, '4.0 4.1', 'doors', sea=1.)
