from storyplaces import *
begin('bilal', ['One. One.'], ('Read it in Sunan Ibn Majah, 150', 'اقرأها في سنن ابن ماجه'))
G = lambda X, Z: .03 * fbm(X, Z, 3)
def rings(e, V, X, Z, t, up=3.4, n=5, reach=70, k=1.):  # a voice that goes out over the roofs
    for i in range(n): q = (t * .30 + i / n) % 1; P = [V.xy(X + reach * q * math.cos(a), max(V.z + .4, Z + reach * q * math.sin(a)), up)[:2] for a in np.linspace(0, 6.283, 90)]; e.line(np.clip(P, -4000, 4000), round(max(3, 12 * (1 - q))), int(255 * k * (1 - q) ** .5 * min(1, q * 9)))
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    V = View(0, .7, .5 * u, .05, 900, 1500); heaven(e, V, 1., f.t, .15, seed=3); flat(e, V, tone=(.3, 1.)); street(e, V, 4.6, 7, 1., 4); P = [V.xy(x, z)[:2] for x, z in [(.5, 1.6), (.2, 4), (-.3, 7), (.1, 11), (.9, 16), (1.6, 22)]]
    for j, o in enumerate((-.6, 0, .55)): Q = [V.xy(x + o * (1 + .3 * math.sin(z)), z)[:2] for x, z in [(.3, 1.9), (.2, 4), (-.2, 7), (.1, 11), (.9, 16), (1.3, 22)]]; steps_(e, Q, .8, bare=True)
    X, Y, k = V.xy(.9 + .3 * u, 14 + 2.2 * u); dust(e, X, Y, 340, 210, .8 * (1 - min(1, u / 12)), 3); dust(e, 420, 1290, 700, 260, .55 * math.exp(-u * .35), 5)
@pic(push=(1.04, 1, 540, 900))
def _(e, u): turn(e, 'and', lambda e: hundreds(e, u), lambda e: roofs(e, u), 1.4, -.8)  # the words of God's oneness stand under the open sky, not under the idols
def roofs(e, u): V = View(0, 9, 0, 0, 1020, 1250); heaven(e, V, .92, f.t, .5, seed=12); flat(e, V, tone=(.12, 1.), rough=.05); town(e, V, 34, (-40, 40), (30, 120), 1., 9)
def hundreds(e, u):
    V = View(0, 3.4, -.3 * u, 0, 470, 1300); heaven(e, V, .9, f.t, .3, seed=2); flat(e, V, tone=(.25, 1.)); r = np.random.default_rng(3); L = [(sx * (1.4 + 1.55 * i) + r.uniform(-.2, .2), 4.6 + 1.9 * j + r.uniform(-.3, .3), (i * 3 + j * 5 + (sx > 0)) % 3) for j in range(14) for i in range(5) for sx in (-1, 1) if not (2 <= j <= 4 and i == 0)]
    for X, Z, k in sorted(L, key=lambda q: -q[1]): stand(e, V, G, idol(k), X, Z, 1.5, up=.86, sh=0); stand(e, V, G, plinth(), X, Z, .95, sh=.4)
    label('Bilal ibn Rabah', 540, 1130, 58, on('slave', .7), side='c', ar='بلال بن رباح')
@pic(push=(1, 1.07, 540, 780))
def _(e, u):
    soil(e, .97, .0); e.t += .05; e.v = e.v + 9 * np.sin(yy / 46 - f.t * 5) * np.clip((yy - 200) / 900, 0, 1); e.fill(arc(610, 830, 300, 330, 0, 6.283, 70), .25, soft=30); put(e, ironshirt(), 530, 770, h=780, rot=-9, mid=True, lit=.95); e.v = e.v + 5 * np.sin(yy / 38 - f.t * 6); e.w = np.maximum(e.w, .45 * np.exp(-((xx - 1080) / 700) ** 2 - (yy / 700) ** 2))
@pic(push=(1.07, 1, 540, 780))
def _(e, u):
    k = on('free', 1.6); soil(e, .95, .0); e.fill(arc(610, 830, 300, 330, 0, 6.283, 70), .22, soft=30); P = ironshirt(); put(e, P, 530 - 120 * k, 770 + 40 * k, h=780, rot=-9 - 34 * k, mid=True, lit=.95)
    if on('bought') > 0: q = on('bought', 1.); put(e, bag(False), 880, 700 - 260 * (1 - q), h=250, rot=30 * q, mid=False, lit=1.1); r = np.random.default_rng(4); [coin(e, 700 + r.uniform(-90, 220) * q, 960 + r.uniform(-70, 150) * q, 34, .92, True, r.uniform(0, 6)) for _ in range(int(13 * q))]
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    a = -1.1 + 2.2 * u / 9; V = View(0, 15, 0, 0, 420, 1300); heaven(e, V, 1., f.t, .3, seed=6); flat(e, V, tone=(.12, 1.), sun=(-math.cos(a) * math.copysign(1, a), .45, -.3), rough=.05); t_ = town(e, V, 46, (-46, 40), (24, 130), 1., 7)
    for i, (X, Z) in enumerate([(-14, 22), (13, 25), (1, 40), (-22, 46), (24, 52), (-6, 66)]): x, y, k = V.xy(X, Z); palm(e, x, y, 7.5 * k, f.t, .1, i)
    s = 1 - 2 * min(1, u / 9); m = np.clip(np.sin((xx + s * 300) / 260 + yy / 400) * 2, 0, 1); e.t *= (1 - .18 * m * (yy > 480))
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    k = on('call', 1.2); d = .16 + .5 * on('voice', 5); V = View(0, 13, -4, 0, 520, 1350); heaven(e, V, d, f.t, .4, seed=6, stars=max(0, .8 - d * 1.6), sun=(200, 560) if d > .5 else None); flat(e, V, tone=(.05, .25 + .8 * d), rough=.05); town(e, V, 40, (-44, 38), (34, 130), .22 + .9 * d, 7, lamp=on('woke', 1.5), open_=on('woke', 2.), gap=lambda x, z: abs(x) < 7 and z < 44); cube(e, V, -4.6, 16, 9.2, 8, 5.6, 0, .35 + .8 * d, 5, open_=k); rings(e, V, 0, 20, max(0, since('call')), 5.6, 6, 90, k * (1 - .5 * d))
@pic(push=(1, 1.06, 540, 950))
def _(e, u):
    V = mosque(e, up=2.4, hz=560, lit=.6)
    for j in range(5, -1, -1):
        for i in range(-2, 3): z = 6.3 + 1.7 * j; quad(e, V, [(i * 1.05 - .42, z, .01), (i * 1.05 + .42, z, .01), (i * 1.05 + .42, z + 1.25, .01), (i * 1.05 - .42, z + 1.25, .01)], .55 + .1 * ((i + j) % 2), lambda X, Y: X * .8 + Y * .5, 3)
    x, y, k = V.xy(.9, 5.0); put(e, flatsandals(), x, y, h=200, rot=8, mid=True, lit=1.)
@pic(push=(1.05, 1, 540, 1000))
def _(e, u):
    V = View(0, 1.5, 0, 0, 660); heaven(e, V, .9, f.t, .3, seed=8); flat(e, V, tone=(.25, 1.), far=900); x, y, k = V.xy(1.4, 13); put(e, ironshirt(), x, y, h=150, rot=66, lit=1., edge=1); [cube(e, V, X, 60 + 6 * i, 7, 8, 4, 0, .95, i) for i, X in enumerate((-26, -17, -9))]; e.t = np.where(yy < 1040, e.t * .55 + .42, e.t).astype(np.float32); e.o = np.where(yy < 1040, e.o * .5, e.o).astype(np.uint8); e.fill(arc(585, 1105, 260, 130, 0, 6.283, 50), .3, soft=22); put(e, flatsandals(), 540, 1060, h=400, rot=6, mid=True, lit=1.05)
@pic(push=(1, 1.06, 560, 950))
def _(e, u):
    k = on('wash', 1.4, -.3); z = 1 - on('pray', 1.2); table(e, 1130, .62, .40); bowl(e, 640, 1240, 260); e.fill(arc(640, 1040, 236, 46, 0, 6.283, 60), lambda X, Y: .62 + .3 * np.sin(np.hypot(X - 640, (Y - 1040) * 5) / 13 - f.t * 6) * z * k, lambda X, Y: Y + 4 * np.sin(X / 30 + f.t * 2) * z, edge=3); put(e, prop('jug'), 330 + 60 * k, 860 - 40 * k, h=470, rot=52 * k * z, mid=True, lit=1.05)
    if k > .7 and z > .1: e.fill(curve([(560, 760), (600, 800), (626, 900), (634, 1036), (650, 1036), (648, 890), (622, 780), (580, 742)], 40), 1.02, lambda X, Y: X + 4 * np.sin(Y / 20 - f.t * 16), edge=3)
@pic(push=(1, 1.07, 700, 760))
def _(e, u):
    V = View(-.4, 1.6, 0, .1, 760, 1350); heaven(e, V, 0., f.t, .3, stars=1., moon=(250, 230), seed=5); flat(e, V, tone=(.03, .30)); street(e, V, 5.2, 7, .30, 11); x, y, k = V.xy(2.3, 7.5, 2.1); e.fill([(700, 690), (800, 676), (800, 800), (700, 806)], 1.05, lambda X, Y: Y, edge=5); e.line([(750, 684), (750, 803)], 5); e.lamp(750, 740, 260, .85); P = [(530, 1500), (560, 1330), (600, 1180), (640, 1060), (670, 960)]; steps_(e, P, .9, n=u * 1.5, dk=.03)
finish()
