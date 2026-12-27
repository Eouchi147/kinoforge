from storyplaces import *
begin('rock', ['Three men', 'behind a rock'], ('Read it in Sahih al-Bukhari, 2272', 'اقرأها في صحيح البخاري'))
def outv(day=.9, wet=0., sun=None):
    def g(e): V = View(0, 2, 0, 0, 800); heaven(e, V, day, f.t, .5, seed=6, sun=sun); land(e, V, lambda X, Z: .05 * fbm(X, Z, 6) + 60 * step(60, 260, Z) * ridges(X, Z, 120, 6, .5, 2), sun=(-.5, .5, -.1), far=2500, haze=2000, tone=(.12, 1.)); wet and rain(e, f.t, 120, wet)
    return g
def mouth(e, gap, day=.95, roll=0., wet=0., sun=None): return incave(e, outv(day, wet, sun), gap, f.t, roll=roll)
crag = lambda X, Z: 46 * step(26, 70, Z + .15 * X) * (.45 + .75 * ridges(X, Z, 60, 7, .5, 5)) + .10 * fbm(X, Z, 9)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V = View(0, 2.6, 0, 0, 900, 1450); heaven(e, V, .5, f.t, .9, seed=8, drift=30); land(e, V, crag, sun=(-.7, .5, -.3), far=1500, haze=2500, tone=(.05, .85)); x, y, s = V.xy(1.5, 27.5, ground(crag, 1.5, 27.5)); e.fill([(x - 2.2 * s, y + .1 * s), (x - 1.9 * s, y - 2.0 * s), (x - .7 * s, y - 3.1 * s), (x + .9 * s, y - 2.8 * s), (x + 1.9 * s, y - 1.5 * s), (x + 2.2 * s, y + .1 * s)], .02, edge=5)
    stones(e, V, crag, 40)
    for o in (-.55, 0, .6): steps_(e, [V.xy(o * (1 + .2 * math.sin(z)) + 1.5 * step(8, 26, np.float32(z)), z, ground(crag, o, z))[:2] for z in np.linspace(3, 26, 40)], .7, n=u * 7, dk=.10)
    k = on('moves', 1.6, -.3); put(e, boulder(), x - 2.6 * s + 60 * k, y - 5.4 * s + 90 * k, h=2.6 * s, rot=40 * k, mid=True, lit=.8); rain(e, f.t, 190, on('rain', 1.2, -.4))
@pic(push=(1.06, 1, 540, 850))
def _(e, u): k = on('shuts', 1.5, -1.1); mouth(e, 1 - k, .6, roll=0, wet=1.); k > .9 and dust(e, 540, 1300, 900, 500, .30 * math.exp(-since('shuts')), 3, .3)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    def A(e): k = on('washed', 3.); soil(e, .62, .0, 30, 12); e.v = e.v + 10 * np.sin(yy / 30 + f.t * 2); q = E(1.); soil(q, .62, .0, 30, 12); [steps_(e, [(x + 40 * math.sin(y_ / 200 + i), y_) for y_ in range(1900, 60, -60)], 1.25, dk=.12) for i, x in enumerate((250, 540, 820))]; e.t = e.t + (.60 - e.t) * k; e.o = (e.o * (1 - k)).astype(np.uint8); [ripples(e, 160 + (i * 331) % 800, 200 + (i * 517) % 1200, 60, f.t * 1.5 + i * .37, 2) for i in range(9)]; rain(e, f.t, 170)
    def B2(e): mouth(e, .0); e.t = np.maximum(e.t, .13 * (1 + .5 * FACET)).astype(np.float32)
    turn(e, 'nothing', A, B2, 1.3, -.9)
@pic(push=(1, 1.08, 620, 900))
def _(e, u):
    d = on('sun', 4, -3.4); day = .04 + .92 * d; room(e, .56, 1180, win=(800, 520, 130, 190), day=day, lamp=None, t=f.t, seed=15, view=lambda g: yardview(800, 720, 80, .12 + .88 * d, f.t)(g)); e.t = np.clip(e.t * (1.0 + .35 * (1 - d)), 0, 1.03).astype(np.float32)
    [put(e, prop('bed'), x, 1290 + 60 * i, k=.84, lit=.55 + .45 * d) for i, x in enumerate((250, 420))]; k = on('milk', .8); e.fill([(700, 1220), (980, 1216), (980, 1262), (700, 1266)], .5, edge=4); [e.fill([(x, 1262), (x + 34, 1262), (x + 34, 1400), (x, 1400)], .36, edge=4) for x in (716, 930)]; put(e, cupmilk(), 840, 1222, h=130, lit=.7 + .35 * d, wash_=.2 * d)
    if d < .9: L = [(r_ * 1080, s_ * 330 + 330) for r_, s_ in np.random.default_rng(4).uniform(0, 1, (0, 2))]; [e.fill(arc(700 + 40 * i % 200, 380 + (i * 97) % 280, 3, 3, 0, 6.283, 8), 1.05 * (1 - d)) for i in range(0)]; r = np.random.default_rng(4); [e.fill(arc(r.uniform(690, 910), r.uniform(350, 690), 2 + i % 2, 2 + i % 2, 0, 6.283, 8), 1.05 * (1 - d)) for i in range(11)]
@pic(push=(1, 1.03, 540, 850))
def _(e, u): mouth(e, .13 * on('moved', 1.6, -.5), .9, roll=0)
@pic(push=(1, 1.06, 620, 900))
def _(e, u):
    k = on('left', 1.6, -.4); room(e, .46, 1230, win=(850, 760, 150, 480), day=.0 + .0, lamp=(250, 900, 560, 1.05), t=f.t, seed=26, beam=False)
    if k > .02: w = 150 * 2 * k; opening(e, [(700, 1240), (700, 280), (700 + w, 280), (700 + w, 1240)], lambda g: heaven(g, None, .06, f.t, .3, stars=1., seed=4))
    [put(e, prop('cushion', 1., c), x, 1350, h=180, lit=1.) for x, c in ((520, '#B9A98A'),)]; e.fill([(300, 1120), (420, 1118), (420, 1150), (300, 1152)], .5, edge=3) if 0 else None; put(e, prop('lantern'), 120, 1300, h=430, lit=1.); put(e, prop('lantern'), 320, 1330, h=330, lit=1.); k > .5 and steps_(e, [(560, 1390), (640, 1330), (720, 1290), (800, 1262)], 1.15, n=since('left') * 3, dk=.12)
@pic(push=(1, 1.03, 540, 850))
def _(e, u): mouth(e, .13 + .19 * on('moved', 1.6, -.5), .9)
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    k = min(1., since('herds', -2.4) / 6); q = lambda X, Z: 1.2 * fbm(X, Z, 40) * step(8, 30, Z) + 40 * step(150, 400, Z) * ridges(X, Z, 120, 6, .5, 3); V = View(0, 3.4, 0, 0, 640, 1400); heaven(e, V, .95, f.t, .5, seed=13); land(e, V, q, sun=(-.7, .45, -.3), far=3000, haze=2500, tone=(.15, 1.)); stones(e, V, q, 30); r = np.random.default_rng(9); L = sorted(((13 + 66 * r.uniform(0, 1) ** 1.2, r.uniform(-1, 1), i) for i in range(74)), reverse=True)
    for z, a, i in L:
        if i > 1 and i / 74 > k: continue
        n = ('sheep', 'cow', 'camel', 'sheep', 'cow', 'sheep')[i % 6]; stand(e, V, q, prop(n) if n != 'camel' else prop('camel', 1., False), a * z * .40, z, {'sheep': .95, 'cow': 1.5, 'camel': 2.4}[n], up=.03 * abs(math.sin(f.t * 2 + i)), flip=i % 2 > 0, lit=.95, sh=.3, edge=2)
@pic(push=(1, 1.10, 560, 760))
def _(e, u): k = on('rolled', 2.2, -.4); mouth(e, .32 + .68 * k, .95); e.t = np.clip(e.t + .12 * k, 0, 1.03).astype(np.float32); k > .9 and [steps_(e, [(500 + 90 * i, 1500), (520 + 60 * i, 1260), (540 + 34 * i, 1060)], 1.0, n=since('walked') * 4, dk=.12) for i in (-1, 0, 1)]
@pic(push=(1, 1.06, 560, 800))
def _(e, u): k = on('you', 1.2, -.6); mouth(e, 1 - .93 * k, .9)
finish()
