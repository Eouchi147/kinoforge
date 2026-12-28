"""You find a lost bag of gold. Sahih al-Bukhari 2426, Sahih Muslim 1723. The one colour is gold: first the coins have it, then the string."""
from inkkit import *
SPOT = '#E3A21A'; SOURCE = 'Sahih al-Bukhari 2426, Sahih Muslim 1723'; END = '5.1'
@stage
def road(b, K):
    s = land(K); s.sand(steps((.62, .45), (1.5, 17), 42, .05) + steps((-1.2, 20), (-.55, 1.6), 44, .08, 4), ripple=1.2, dunes=1.2, seed=5); s.pebbles(150, (-2.5, 3), (-.6, 7), 3, .07, [(0, 0, .3), (.15, -.1, .15)]); g = lambda x, y: float(s.ground(x, y)); purse(K, (.02, .02, g(0, 0) - .006), .5, 1.25); coin(K, (.0, -.200, g(0, -.2) + .012), (.35, .1, 0), s=1.7); sunlight(K, 163, 22, fill=.05)
V('road', 'road', ((.12, -.72, .37), (.07, .2, .19)), ((.07, -.58, .32), (.05, .2, .175)), (27, 28), spot='coin', hz=.44)
@stage
def heavy(b, K): blocks(K, (6, 6), .3); purse(K, (0, 0, 0), .3, 1.3, shut=False, light=.26, fill=110); [coin(K, (x, y, .003), (0, 0, x * 9), s=1.3) for x, y in ((.17, -.10), (-.19, -.05), (-.13, -.15))]; tube(K, [(-.10, -.12, .004), (-.04, -.20, .004), (.03, -.17, .004), (.08, -.23, .004), (.15, -.19, .004)], .003, tone(K, 'twine', .62), 'string'); sunlight(K, 140, 48, fill=.10)
V('heavy', 'heavy', ((.02, -.27, .52), (.0, .06, .02)), ((.0, -.21, .47), (.0, .05, .03)), (28, 29), spot='coin')
@stage
def keep(b, K):
    slab(K, .5); W_ = tone(K, 'plank', .40, bump=(30, .3, .002)); [K.box('side', q, W_, .006, loc=l) for q, l in (((.62, .03, .26), (0, -.19, .13)), ((.62, .03, .26), (0, .19, .13)), ((.03, .38, .26), (-.30, 0, .13)), ((.03, .38, .26), (.30, 0, .13)))]; K.box('bottom', (.6, .36, .02), W_, 0, loc=(0, 0, .02)); K.box('lid', (.64, .03, .40), W_, .01, loc=(0, .30, .42), rot=(-.32, 0, 0)); [K.box('strap', (.04, .036, .27), tone(K, 'iron', .10), .003, loc=(x, -.192, .13)) for x in (-.2, .2)]
    X, Y = np.meshgrid(np.linspace(-.27, .27, 90), np.linspace(-.165, .165, 60)); surf(K, 'cloth', X, Y, .10 + .05 * noise(X * 7 + 3, Y * 7 + 3, 5, 3) + .012 * np.sin(X * 30 + Y * 14), tone(K, 'cloth', .8)); purse(K, (.02, -.01, .125), .4, 1.2, light=.36); sunlight(K, 212, 50, fill=.10)
V('keep', 'keep', ((.10, -.85, .74), (.0, .06, .22)), ((.06, -.77, .70), (.0, .06, .21)), (38, 39))
@stage
def seek(b, K):
    slab(K, .82, 30, 60, bump=(3, .4, .03)); g = np.random.default_rng(4)
    for i in range(6): y = 1.2 + i * 3.6; house(K, (-1.9 - .1 * (i % 2), y, 0), 3.4, 2.6 + .5 * g.random(), 3, math.pi / 2, doorat=.3, wins=((-.95, 1.7), (1.25, 1.75)), seed=i); house(K, (1.9 + .1 * (i % 2), y + 1.2, 0), 3.4, 2.5 + .6 * g.random(), 3, -math.pi / 2, doorat=-.4, wins=((-1.2, 1.7), (.75, 1.8)), seed=i + 9)
    sunlight(K, 236, 50, fill=.10)
V('seek', 'seek', ((.25, -2.6, 1.55), (-.12, 6, 1.25)), ((.15, -1.7, 1.50), (-.12, 6, 1.25)), (26, 26), hz=.4)
@stage
def town(b, K):
    slab(K, .86, 60, 60, bump=(2, .3, .03)); g = np.random.default_rng(7)
    for i in range(7):
        for j in range(10):
            if (i, j) == (3, 3): continue
            w, d, h = g.uniform(2.2, 2.9), g.uniform(2.2, 2.8), g.choice([2.4, 2.8, 3.4, 4.6], p=[.3, .3, .25, .15]); x, y = (i - 3) * 3.6 + g.uniform(-.3, .3), (j - 2) * 3.7 + g.uniform(-.3, .3); e = house(K, (x, y, 0), w, h, d, seed=i * 9 + j, doorat=g.uniform(-.5, .1), wins=((w * .30, h * .62),), beams=False); q = tone(K, 'clay0.72', .72); [K.box('roof', z, q, .03, loc=l, par=e) for z, l in (((.16, d, .34), (-w / 2, d / 2, h + .15)), ((.16, d, .34), (w / 2, d / 2, h + .15)), ((w, .16, .34), (0, d, h + .15)))]
    s = land(K); s.ground = lambda x, y: 0.; w = s.well(down=1); w.location = (0, 4.6, 0); sunlight(K, 205, 38, fill=.08)
V('town', 'town', ((-1.6, -5.2, 10.6), (.3, 6.2, 0)), ((.6, -4.6, 10.0), (.4, 6.2, 0)), (32, 32))
@stage
def moons(b, K):
    slab(K, .82, 20, 6, (0, -2), bump=(4, .4, .02)); [house(K, (x, y, 0), w, h, 3, doorat=d, wins=ws, seed=i) for i, (x, y, w, h, d, ws) in enumerate(((-2.35, .1, 2.3, 2.2, .45, ((-.55, 1.45),)), (.05, .5, 2.2, 2.75, -.3, ((.6, 1.75),)), (2.45, 0, 2.4, 2.35, .1, ((-.72, 1.5), (.85, 1.5)))))]; sunlight(K, 232, 40, fill=.06); eye = (0, -5.6, 4.2)
    return dict(m=[moon(K, ((c - 1.5) * 2.3, 4, 8.1 - r * 2.15), .84, min(1, (r * 4 + c + .8) / 11), eye) for r in range(3) for c in range(4)])
@moves
def mv_moons(T, K, k, u): [setattr(o, 'hide_render', u * k['secs'] < .3 + i * .30) for i, o in enumerate(T['m'])]
V('moons', 'moons', ((.0, -5.75, 4.2), (0, 0, 4.2)), ((.0, -5.45, 4.2), (0, 0, 4.2)), (32, 32), sky='black')
@stage
def knot(b, K): slab(K, .84, 3, 3); purse(K, (0, 0, 0), .0, 1., light=.52); sunlight(K, 214, 42, fill=.09)
V('knot', 'knot', ((.03, -.170, .170), (-.002, -.01, .124)), ((.012, -.138, .158), (-.002, -.01, .117)), (30, 31), spot='string', ex=.2)
@stage
def back(b, K):
    slab(K, .55, 14, 14, bump=(4, .4, .02)); h = house(K, (0, 0, 0), 6, 3.1, .3, light=.60, wins=(), doorat=None, beams=True); K.box('lit', (.96, .02, 2.0), tone(K, 'lamplit', .95, emit=1.), 0, loc=(0, -.012, 1.0)); [house(K, (x, -.030 - .004 * i, .0), .52, h, .01, 0, light=.78, seed=i, doorat=None, wins=((-.10, h - .22), (.10, h - .22)), beams=False) for i, (x, h) in enumerate(((-.26, 1.06), (.25, .84)))]; door(K, (0, -.06, 0), ajar=1.75, seed=2); purse(K, (.06, -.26, .035), .4, 1.9)
    X = np.array([(-.46, -.4), (.46, -.4), (.95, -3.4), (-.95, -3.4)]); K.mesh('beamlight', [(*p, .004) for p in X], [(0, 1, 2, 3)], tone(K, 'lamplit', .95, emit=1.)); sunlight(K, 215, 58, 1.6, fill=.06)
V('back', 'back', ((-.45, -2.35, 1.02), (.02, 0, 1.30)), ((-.30, -1.98, .95), (.02, 0, 1.22)), (27, 27), spot='string', ex=-.7)
@stage
def claims(b, K): blocks(K, (12, 12), .34, seed=3); purse(K, (0, 0, 0), .2, 1.7); [shoes(K, (.40 * math.sin(a), -.42 * math.cos(a) * 1.08, 0), a + t, 1.45, seed=i, light=l) for i, (a, t, l) in enumerate(((.15, .05, .42), (2.25, -.1, .20), (4.25, .08, .62)))]; sunlight(K, 118, 44, fill=.08)
V('claims', 'claims', ((.0, -.30, 1.36), (.0, .15, 0)), ((.05, -.24, 1.26), (.0, .13, 0)), (30, 30), spot='string')
@stage
def twine(b, K):
    [K.box('plank', (3, .155, .03), tone(K, f'plank{v}', v, bump=(30, .3, .002)), .004, loc=(0, i * .16 - .9, -.016)) for i, v in enumerate((.8, .72, .84, .76) * 4)]; m = tone(K, 'twine', .62, bump=(900, .5, .0005)); t = np.linspace(-1, 1, 60); tube(K, [(x * .5, .025 * math.sin(x * 9) + .012 * math.sin(x * 23), .005) for x in t if x < .02], .0045, m, 'string'); tube(K, [(x * .5, .025 * math.sin(x * 9) + .012 * math.sin(x * 23), .005) for x in t if x > -.02], .0045, m, 'string'); bow(K, m, (.0, -.004, .012), s=2.1, r=.0045); sunlight(K, 130, 40, fill=.08)
V('twine', 'twine', ((-.05, -.13, .50), (.0, .125, 0)), ((.03, -.11, .47), (.0, .12, 0)), (30, 30), spot='string')
@stage
def lost(b, K):
    slab(K, .72, 8, 8, bump=(5, .5, .02)); W_ = tone(K, 'plank', .50, bump=(30, .3, .002)); [K.box('plank', (2.2, .085, .035), W_, .006, loc=(0, y, .45)) for y in np.arange(-.19, .2, .097)]; [K.box('leg', (.05, .36, .44), tone(K, 'iron', .10), .01, loc=(x, 0, .215)) for x in (-.8, .8)]
    from PIL import Image, ImageDraw; im = Image.new('RGB', (372, 770), (250, 250, 250)); d = ImageDraw.Draw(im); f = fnt(190, 700); d.text((186, 190), '12', font=f, fill=0, anchor='mm'); f = fnt(74, 700); d.text((186, 330), 'missed', font=f, fill=0, anchor='mm'); d.text((186, 415), 'calls', font=f, fill=0, anchor='mm'); [d.ellipse((186 + x - 46, 610 - 46, 186 + x + 46, 656), fill=0) for x in (-80, 80)]; P_, L = handset(K, [im], (.04, -.02, .469), .22); sunlight(K, 152, 46, fill=.07)
V('lost', 'lost', ((-.01, -.17, .745), (.035, .0, .47)), ((.03, -.13, .715), (.038, -.008, .47)), (30, 30))
cell(0, '0.0', 'road', sea=1.)
cell(3, '0.1 0.2', 'heavy', sea=1.)
ask(6, ('keep', 'KEEP IT', 'تحتفظ بها'), ('seek', 'LOOK FOR THE OWNER', 'تبحث عن صاحبها'))
cell(7, '2.0 2.1', 'town')
cell(4, '2.2 2.3', 'moons')
cell(1, '3.0 3.1', 'knot', sea=1.)
cell(2, '3.2', 'back', sea=1.)
cell(5, '4.0 4.1 4.2', 'claims', sea=1.)
cell(8, '5.0', 'twine lost', cut=.60, sea=('twine',), when='5.0 5.0+2.2')
