from storyplaces import *
begin('prisoner', ['Three days', 'tied to a pillar'], ('Read it in Sahih al-Bukhari, 4372', 'اقرأها في صحيح البخاري ومسلم'))
R = [(806, 8, 30), (842, 11, 31), (879, 7, 32), (915, 12, 33), (951, 9, 34)]
def bars(e, x, y, k=1., n=5, up=0.):  # light that falls between the branches of the roof, on the floor and, when the sun is low, on the post; x: how far they have wandered
    m = np.zeros((Hh, W), np.uint8); [cv2.fillPoly(m, [np.int32([(x + 210 * i, y), (x + 210 * i + 92, y), (x + 210 * i + 92 - 260, y + 420), (x + 210 * i - 40 - 260, y + 420)])], 255) for i in range(-3, n + 2)]; m = cv2.GaussianBlur(m, (0, 0), 7).astype(np.float32) / 255 * (yy > 1010) * (e.t > .12); e.t = np.clip(e.t + (1. - e.t) * m * .72 * k, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .42 * m * k).astype(np.float32)
def place(e, day=.62, rope=1., x=540, r=112, b=(300, 1040, 1.), lit=None, back=None, y1=1240, knot=1.):  # the mosque behind, one post close by with a rope round it
    V = mosque(e, x=0, up=1.7, lit=day, hz=560); b and bars(e, *b); back and back(V); lit = lit or .5 + .55 * day; rope and coils(e, x, r, R, 36, lit * .8, 'back'); trunk(e, x, r, y1, lit)
    if rope: coils(e, x, r, R, 36, lit * 1.05); knot and ropeknot(e, x - 18, 884, 1., lit * 1.08, 230)
    return V
@pic(push=(1.02, 1.12, 540, 880))
def _(e, u): w = 5 * math.sin(u * 9) * math.exp(-u * 1.1); place(e, .66, x=540 + w)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    def A(e):
        P = chart(e, 43.4, 24.4, 118); C = curve([P(46.9, 24.2), P(45.6, 24.9), P(43.9, 25.0), P(42.2, 24.6), P(40.9, 24.7), P(39.7, 24.5)], 90, False); d = np.r_[0, np.cumsum(np.hypot(*np.diff(C, axis=0).T))]; n = int(d[-1] / 26 * e_((u - .3) / 5.))
        for i in range(n): s = i * 26.; x, y = np.interp(s, d, C[:, 0]), np.interp(s, d, C[:, 1]) + (7 if i % 2 else -7); e.line(arc(x, y, 8, 7, .7, 5.6, 16), 5, 235)
        [spot(e, *P(*q)) for q in ((46.9, 24.2), (39.61, 24.47))]; label('Madinah', P(39.61, 24.47)[0] - 20, P(39.61, 24.47)[1] - 60, 54, ar='المدينة'); label('Thumama ibn Uthal', 540, 1120, 60, on('chief', .8, -.3), side='c', ar='ثمامة بن أثال')
    def B2(e):
        q = lambda X, Z: dunes(X, Z, 3.2, 60, 4) * step(9, 30, Z); V = cam(q, up=1.7, hz=700, f=1300); heaven(e, V, .85, f.t, .4, seed=111); land(e, V, q, sun=(-.7, .36, -.2), far=2600, haze=1800, tone=(.12, 1.)); stones(e, V, q, 26, 3)
        for z, x in sorted([(6.5 + .62 * i, -.2 + 1.5 * math.sin(i / 7.) + (.24 if i % 2 else -.24)) for i in range(40)], reverse=True): X, Y, s = V.xy(x, z, ground(q, x, z)); s > 20 and e.line(arc(X, Y, .13 * s, max(1.5, .13 * s * 1.7 / z * 1.4), 0, 6.283, 18), max(2, int(.035 * s)), 170)
        put(e, saddle(), 540, 1230, h=330, rot=-9, lit=1.05); dust(e, 540, 1180, 900, 110, .5 * (1 - on('caught', 3.)), 5)
    turn(e, 'caught', A, B2, 1.3, -.9)
@pic(push=(1, 1.06, 540, 880))
def _(e, u): V = place(e, .72, x=360, b=(330 + 6 * u, 1040, 1.)); put(e, stool(), 800, 1290, h=250, lit=.95)
@pic(push=(1, 1.03, 540, 880))
def _(e, u):
    n = on('next', 2.6, -1.9); k = math.sin(math.pi * min(1., n)); day = .72 - .54 * k; place(e, day, x=360, b=(330 + 300 * e_(u / 3.4) if n < .5 else 150 + 200 * n, 1040, max(0., 1 - 1.9 * k))); n > .4 and put(e, foodbowl(0), 690, 1300, h=130, lit=.55 + .4 * day); n > .4 and e.fill(arc(690, 1186, 104, 15, 0, 6.283, 30), .9 * day + .2, lambda X, Y: Y + 2 * np.sin(X / 13 + f.t * 2), edge=0)
@pic(push=(1.0, 1.07, 540, 780))
def _(e, u):
    V = mosque(e, up=2.2, hz=600, lit=.88); bars(e, 520 + 5 * u, 1040, .8)
    for z in (16.5, 13.4, 10.7): 
        for i in (-1, 0, 1): x = i * 1.75; P = [(x - .74, z - .72), (x + .74, z - .72), (x + .74, z + .72), (x - .74, z + .72)]; quad(e, V, [(a, b, .01) for a, b in P], .60 + .10 * (i % 2), lambda X, Y: X + 6 * np.sign(np.sin(Y / 5.)), 4); [quad(e, V, [(x - .74, z + o, .02), (x + .74, z + o, .02), (x + .74, z + o + .1, .02), (x - .74, z + o + .1, .02)], .24, None, 0) for o in (-.6, .5)]
    pairs(e, V, [(-.95 + .48 * (i % 2) - (0 if i < 4 else .1), 20.6 - .7 * (i // 2), 20 * (-1) ** i) for i in range(4)] + [(.75 + .48 * (i % 2), 20.4 - .7 * (i // 2), 14 * (-1) ** i) for i in range(4)], .34, 1.)
    X, Y, s = V.xy(-.95, 6.2); quad(e, V, [(-1.9, 5.5, .01), (-.1, 5.5, .01), (-.1, 6.9, .01), (-1.9, 6.9, .01)], .98, lambda X, Y: Y + X * .1, 5); b = on('see~2', .7, -.5); [loaf(e, *V.xy(x, z, .04)[:2], r * s) for x, z, r in ((-1.35, 6.5, .27), (-.62, 6.4, .25), (-.98, 5.9, .28))]
    X, Y, s = V.xy(1.12, 5.9); g = np.exp(-((xx - X) / 210) ** 2 - ((yy - Y) / 66) ** 2) * (e.t > .1); e.t = np.clip(e.t + .5 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .5 * g).astype(np.float32); put(e, lying_cat(), X, Y + 20, h=(.62 + .008 * math.sin(f.t * 2.2)) * s, lit=1.)
@pic(push=(1.12, 1.3, 540, 900))
def _(e, u):
    k = e_(u / 2.6); place(e, .70, x=540, r=150, b=(330 + 40 * k, 1040, .9)); g = np.exp(-((xx - 540 + .9 * (yy - 900) + 420 * (1 - k)) / 90) ** 2) * (yy < 1240) * (np.abs(xx - 540) < 146); e.t = np.clip(e.t * (1 - .15 * (1 - k)) + .42 * g * (e.t > .1), 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .7 * g).astype(np.float32)
@pic(push=(1.04, 1, 540, 820))
def _(e, u):
    k = min(1., max(0., (u - .3) / 1.7)); V = mosque(e, x=.0, up=1.7, lit=.9, hz=560); bars(e, 340, 1040, .9); x = 280; r = 112
    L = [(y + (1238 - 16 * i - y) * e_(k * 1.5 - .1 * (4 - i)) ** 2, a + (58 + 26 * ((i * 2) % 3)) * e_(k * 1.5 - .1 * (4 - i)), b + 8 * k) for i, (y, a, b) in enumerate(R)]; coils(e, x, r, L, 36, .8, 'back'); trunk(e, x, r, 1240, .95); coils(e, x, r, L, 36, 1.02)
    P = curve([(x + 150, 1262), (x + 260, 1300), (x + 380, 1256), (x + 470, 1290), (x + 560, 1262)], 60, False); n = int(60 * e_((u - 1.7) / 1.2)); n > 4 and cord(e, [tuple(p) for p in P[:n]], 30)
def well_(e, x, y, s): e.fill(arc(x, y, 1.0 * s, .30 * s, 0, 6.283, 40), .05, edge=4); q = np.linspace(0, math.pi, 30); O = [(x + 1.12 * s * math.cos(a), y + .36 * s * math.sin(a)) for a in q]; e.fill(O + [(a, b + .55 * s) for a, b in O[::-1]], .74, lambda X, Y: Y + 5 * np.sign(np.sin(X / (.16 * s))), edge=5); e.line([(a, b + .28 * s) for a, b in O], 4); e.line(arc(x, y, 1.12 * s, .36 * s, 0, 6.283, 40), 6); [e.fill([(x + d * .95 * s - 6, y), (x + d * .95 * s + 6, y), (x + d * .95 * s + 5, y - 1.7 * s), (x + d * .95 * s - 5, y - 1.7 * s)], .3, edge=3) for d in (-1, 1)]; e.line([(x - 1.05 * s, y - 1.66 * s), (x + 1.05 * s, y - 1.66 * s)], max(4, int(.09 * s))); e.line([(x, y - 1.64 * s), (x, y - .1 * s)], 4)
@pic(push=(1, 1.07, 640, 760))
def _(e, u):
    q = lambda X, Z: .5 * fbm(X, Z, 26) * step(10, 30, Z) + 50 * step(130, 340, Z) * ridges(X, Z, 170, 6, .5, 3); V = cam(q, up=3.4, hz=560, f=1250); heaven(e, V, .92, f.t, .4, seed=112); land(e, V, q, sun=(-.6, .45, -.2), far=3000, haze=2000, tone=(.16, 1.)); w = lambda z: V.xy(-1.2 + .02 * z, z, ground(q, -1.2 + .02 * z, z) + .02); e.fill([(w(z)[0] - .9 * w(z)[2], w(z)[1]) for z in np.geomspace(3.0, 110, 40)] + [(w(z)[0] + .9 * w(z)[2], w(z)[1]) for z in np.geomspace(3.0, 110, 40)[::-1]], 1.02, lambda X, Y: Y, edge=0)
    for x, z, h, i in ((9.5, 33, 8, 1), (3.2, 31, 7.4, 2), (7.2, 27, 7, 3), (11.6, 25, 8.4, 4), (2.6, 24.5, 6.6, 5)): X, Y, s = V.xy(x, z, ground(q, x, z)); palm(e, X, Y, h * s, f.t, .10, i)
    [stand(e, V, q, bush(i, 1.), x, z, 1.2, lit=.95) for i, (x, z) in enumerate(((4.4, 25.5), (8.9, 23.6), (10.4, 27)))]; X, Y, s = V.xy(5.3, 21.5, ground(q, 5.3, 21.5)); well_(e, X, Y, .95 * s)
    P = np.array(curve([(-1.2, 3.4), (-1.0, 6), (-.9, 10), (-.3, 14), (1.6, 17.3), (3.6, 19.6), (4.3, 20.6)], 160, False)); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = int(min(d[-1] / .66, 2 + 30 * e_(u / 4.2)))
    for z, x in sorted([(np.interp(i * .66, d, P[:, 1]), np.interp(i * .66, d, P[:, 0]) + .15 * (1 if i % 2 else -1)) for i in range(n)] + [(np.interp(d[-1] - i * .66, d, P[:, 1]), np.interp(d[-1] - i * .66, d, P[:, 0]) + .95 + .15 * (1 if i % 2 else -1)) for i in range(int(d[-1] / .66 * on('walked', 1.5, -1.)))], reverse=True): X, Y, s = V.xy(x, z, ground(q, x, z) + .01); Y < 1345 and [e.fill(arc(X, Y - o * s * 1.4 / z, max(1.6, a_ * s), max(1.4, b_ * s * 3.4 / z), 0, 6.283, 16), .08, edge=0) for o, a_, b_ in ((.25, .09, .15), (0, .075, .08))]
@pic(push=(1, 1.16, 540, 600))
def _(e, u): d = e_(u / 5.); mosque(e, x=.0, up=2.3, hz=540, lit=.62 + .32 * d); bars(e, 470 - 80 * d, 1040, .35 + .5 * d)  # the words of faith stand over an empty, quiet floor
@pic(push=(1, 1.09, 540, 740), words='light')
def _(e, u):  # "your face", "your town": nothing stands for the Prophet; the shutters of a dark room open on the town
    a = np.clip(on('Now', 1.8, -.3) * .62 - .40 * on('town', 1.1, -1.2) + .78 * on('Now~2', 2.0, -.3), 0, 1); room(e, .15 + .34 * a, 1240, day=.3 + .6 * a, t=f.t, seed=113, bricks=False, floor=.20 + .34 * a); P = [(310, 1110), (310, 400), (770, 400), (770, 1110)]; e.fill([(262, 1158), (262, 352), (818, 352), (818, 1158)], .30 + .2 * a, lambda X, Y: X, edge=6)
    def view(g):
        q = lambda X, Z: .15 * fbm(X, Z, 20) + 46 * step(150, 360, Z) * ridges(X, Z, 170, 6, .5, 3); V = cam(q, up=11, hz=640, f=1250); heaven(g, V, .92, f.t, .4, seed=115); land(g, V, q, sun=(-.6, .45, -.2), far=3000, haze=2000, tone=(.2, 1.)); town(g, V, 44, (-34, 34), (30, 110), lit=1., seed=17, hgt=q, open_=.4); [palm(g, X, Y, h * s, f.t, .12, i) for i, (z, x, h) in enumerate(((78, 9, 8), (62, -11, 8), (47, 7, 7.4), (39, -6, 7), (31, 5.4, 6.6))) for X, Y, s in (V.xy(x, z, ground(q, x, z)),)]
    opening(e, P, view); w = 230 * math.cos(math.radians(8 + 98 * a)); o = 40 * math.sin(math.radians(98 * a))
    for s in (-1, 1):  # two leaves of planks, each on its hinge
        X0 = 540 + s * 230; X1 = X0 - s * w; L = [(X0, 400), (X1, 400 - o), (X1, 1110 + o), (X0, 1110)]; e.fill(L, (.30 if s < 0 else .24) + .30 * a, lambda X, Y: X, edge=6); [e.line([(X0 + (X1 - X0) * t, 400 - o * t), (X0 + (X1 - X0) * t, 1110 + o * t)], 4) for t in (.25, .5, .75)]; [e.fill([(X0, y), (X0 + (X1 - X0) * .92, y - o * .92 * d_), (X0 + (X1 - X0) * .92, y + 44 - o * .92 * d_), (X0, y + 44)], .16 + .2 * a, edge=4) for y, d_ in ((500, .72), (960, -.64))]
    e.fill([(236, 1158), (844, 1158), (870, 1206), (210, 1206)], .40 + .4 * a, lambda X, Y: Y, edge=5); g = a * np.clip((yy - 1240) / 40, 0, 1) * np.exp(-((xx - 560 + .2 * (yy - 1240)) / (210 + .3 * (yy - 1240).clip(0))) ** 4) * np.exp(-((yy - 1330) / 110) ** 4); e.t = np.clip(e.t + .40 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .35 * g).astype(np.float32)
@pic(push=(1, 1.06, 480, 800))
def _(e, u):
    room(e, .56, 1240, day=.9, seed=114, bricks=False, t=f.t); P = [(390, 1240), (390, 420), (770, 420), (770, 1240)]; V = View(0, 1.7, 0, 0, 760, 1300)
    def view(g): q = lambda X, Z: .3 * fbm(X, Z, 30) * step(8, 30, Z) + 50 * step(130, 340, Z) * ridges(X, Z, 170, 6, .5, 3); heaven(g, V, .95, f.t, .4, seed=115); land(g, V, q, sun=(-.6, .45, -.2), far=3000, haze=2000, tone=(.4, 1.)); w = [V.xy(s * 1.1 + .015 * z, z, .02)[:2] for s, zz in ((-1, np.geomspace(2.2, 120, 30)), (1, np.geomspace(2.2, 120, 30)[::-1])) for z in zz]; g.fill(w, 1.03, lambda X, Y: Y, edge=0)
    e.fill([(350, 1244), (350, 376), (810, 376), (810, 1244)], .42, lambda X, Y: X, edge=6); opening(e, P, view); g = np.clip((yy - 1240) / 40, 0, 1) * np.exp(-((xx - 580 + .15 * (yy - 1240)) / (190 + .4 * (yy - 1240).clip(0))) ** 4); e.t = np.clip(e.t + .5 * g, 0, 1.03).astype(np.float32); trunk(e, 170, 120, 1330, .86)
    x, y = 930, 640; e.fill([(x - 9, y - 12), (x + 26, y - 26), (x + 30, y - 12), (x - 5, y + 6)], .06, edge=4); s = 1.6 * math.sin(u * 1.3) * math.exp(-u * .15)
    for i in range(5): a, b = 62 + 9 * i, 150 + 13 * ((i * 3) % 5); L = [(x + a * math.sin(t) * .8 + s * (1 - math.cos(t)) * 4 + 3 * i - 6, y - 4 + b * (1 - math.cos(t))) for t in np.linspace(-math.pi, math.pi, 50)]; cord(e, L, 17)
    cord(e, [tuple(p) for p in curve([(x + 8, y), (x + 30, y + 160), (x + 20 + 3 * s, y + 300), (x + 40 + 6 * s, y + 400)], 40, False)], 17)
finish()
