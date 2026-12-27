from storyplaces import *
begin('ditch', ['The king who could', 'not kill one boy'], ("Read it in Sahih Muslim, 3005", 'اقرأها في صحيح مسلم وسورة البروج'), verse={9: dict(part='aaqib-085008', a=0.00, b=12.20, t=[0.0, 3.34, 8.07], ar='0-3 4-6 7-8', en=['And they resented them not except because', 'they believed in Allah, the Exalted in Might,', 'the Praiseworthy,'], ref="Qur'an 85:8")})
pk = lambda X, Z: 74 * np.exp(-(np.hypot(X - 4, Z - 150) / 44) ** 1.5) * (.72 + .42 * ridges(X, Z, 46, 6, .5, 3)) + 1.2 * fbm(X, Z, 20)
way = lambda q: (4 + (1 - q) * 46 * math.cos(1.2 + q * 2.4) * (1 if q < 1 else 0), 150 - 6 - (1 - q) * 72 * abs(math.sin(1.2 + q * 1.3)))
@pic(push=(1, 1.02, 540, 800))
def _(e, u):
    j = 7 * math.sin(f.t * 57) * (on('shook', .3) - on('fell', 1.6)); V = View(j * .02, 9, 0, 0, 980 + j, 1500); heaven(e, V, .8, f.t, .6, seed=6); land(e, V, pk, sun=(-.8, .4, -.3), far=3000, haze=3500, tone=(.04, .98)); k = on('fell', 2.2, -.7); a = min(.9, .35 + .07 * u)
    for i in range(9, -1, -1): X, Z = way(max(.02, a - .045 * i)); stand(e, V, pk, person(i % 9, .12), X + (26 + 5 * (i % 3)) * k * (1 if i % 2 else .7) * (i > 0 or 0), Z - 5 * k, 5.4 * (1 if k < .98 else 0.001), up=-46 * k ** 2 if k else 0, rot=150 * k * (1 if i % 2 else -1), sh=0, edge=1) if (i != 4 or k < .02) else None
    b = since('walked'); b and steps_(e, [V.xy(*w, ground(pk, *w))[:2] for w in [way(.7 - .68 * q) for q in np.linspace(0, 1, 20)]] + [(560, 1300), (540, 1500)], .55, n=b * 13, dk=.05)
@pic(push=(1, 1, 540, 800))
def _(e, u):
    V = View(0, 5, 0, 0, 640); blank(heaven(e, V, .5, f.t, .7, seed=8)); q = lambda X, Z: 1.6 * (1 - step(10, 26, Z)) - .6 + .05 * fbm(X, Z, 4); land(e, V, q, sun=(-.6, .4, .2), far=300, haze=900, tone=(.08, 1.)); sea(e, V, f.t, 0, 2.0, 30, far=3000, haze=2000, foam=.35, tone=(.06, .85)); k = on('turned', 1.8, -.3); H_ = lambda X, Z: swell(X, Z, f.t, 2., 30, .4); e2 = stand(e, V, H_, boatside(False), 3, 78, 17, up=-3 - 9 * k ** 2, rot=6 * math.sin(f.t * 1.3) + 158 * k, lit=.7)
    k > .3 and dust(e, *V.xy(3, 76)[:2], 420, 130, .7 * (1 - abs(2 * k - 1)) + .2 * (k > .9), 2); b = since('walked'); b and steps_(e, [V.xy(1.4 * math.sin(z / 5), z, ground(q, 0, z))[:2] for z in np.linspace(15, 3.4, 20)], 1.05, n=b * 7, dk=.10)
@pic(push=(1, 1.04, 540, 800))
def _(e, u):
    q = lambda X, Z: .5 * fbm(X, Z, 30) + 26 * step(120, 260, Z) * ridges(X, Z, 90, 6, .5, 5); V = View(0, 11, 0, 0, 560, 1300); heaven(e, V, .85, f.t, .4, seed=10); land(e, V, q, sun=(-.8, .5, -.2), far=3000, haze=2500, tone=(.18, 1.)); A = [(0, 7), (0, 16), (3, 28), (11, 46), (19, 66), (24, 84)]; B_ = [(0, 7), (0, 16), (-3, 24), (-9, 33), (-13, 42), (-15, 52)]
    for L in (A, B_): C = curve(L, 40, False) if len(L) > 3 else L; [quad(e, V, [(C[i][0] - 1.1, C[i][1], ground(q, *C[i]) + .05), (C[i][0] + 1.1, C[i][1], ground(q, *C[i]) + .05), (C[i + 1][0] + 1.1, C[i + 1][1], ground(q, *C[i + 1]) + .05), (C[i + 1][0] - 1.1, C[i + 1][1], ground(q, *C[i + 1]) + .05)], 1.02, lambda X, Y: Y, 0) for i in range(38)]
    cube(e, V, 20, 86, 9, 9, 27, 0, .8, 3); cube(e, V, 17, 84, 15, 12, 5, 0, .8, 5); stand(e, V, q, prop('hut'), -16, 56, 7.5, lit=1.); x, y, k = V.xy(-15.4, 55, 2); e.lamp(x, y, 90, .8 * on('monk', .8)); P = [V.xy(*w, ground(q, *w))[:2] for w in A[:3]]; D = [V.xy(*w, ground(q, *w))[:2] for w in curve(B_[1:], 24, False)]; steps_(e, [V.xy(0, 7)[:2], V.xy(0, 16)[:2]] + D, .62, n=u * 2.6, dk=.12)
@pic(push=(1, 1.05, 540, 950))
def _(e, u):
    def outdoors(g): V = View(0, 1.9, 0, 0, 760, 1080); heaven(g, V, .95, f.t, .5, seed=14); flat(g, V, tone=(.2, .95)); [stand(g, V, lambda X, Z: 0 * X, prop('hut'), x, z, h, lit=.95) for x, z, h in ((6.2, 17, 3.4), (10.4, 24, 3.8), (5.2, 32, 3.8))]; palm(g, *V.xy(8.2, 21)[:2], 7.5 * V.xy(0, 21)[2], f.t, .1, 3)
    room(e, .66, 1120, win=(840, 660, 150, 440), day=.95, seed=9, view=outdoors, beam=False); r = np.random.default_rng(5); k = on('healed', 1.)
    for i in range(11): a = r.uniform(-66, 66); put(e, stick(), 330 + r.uniform(-190, 190), 1210 + 22 * (i % 4), h=r.uniform(520, 640), rot=a, lit=.95, mid=False, sh=.3)
    for i in range(6): x, y = 170 + 105 * i, 1240 + 26 * (i % 3); e.fill(curve([(x - 70, y), (x - 20, y - 24), (x + 50, y - 8), (x + 80, y + 20), (x + 10, y + 26), (x - 50, y + 24)], 30), .98, lambda X, Y: Y + 8 * np.sin(X / 9), edge=3); e.line([(x + 60, y + 10), (x + 110, y + 40), (x + 90, y + 66)], 9, 120)
    put(e, stick(), 690 + 60 * k, 1200 + 40 * k, h=600, rot=-14 + 100 * k, lit=1.)
def feast(e, u, empty=0., blind=1.):
    room(e, .50, 1100, lamp=(540, 560, 520, 1.), t=f.t, seed=12, bricks=True); [put(e, prop('throne') if x < 540 else prop('chair'), x, 1110, h=h, lit=.95 if x < 540 or not empty else .7) for x, h in ((290, 760), (800, 520))]; e.fill([(-9, 1090), (W + 9, 1090), (W + 9, 1180), (-9, 1180)], .78, edge=4); e.fill([(-9, 1180), (W + 9, 1180), (W + 9, 1330), (-9, 1330)], .5, lambda X, Y: X + 14 * np.sin(X / 40), edge=4); [e.fill(arc(x, 1112, 120, 26, 0, 6.283, 50), .95, lambda X, Y: np.hypot(X - 540, Y), edge=4) for x in (290, 800)]; put(e, prop('fruit'), 520, 1100, h=80); put(e, prop('jug'), 610, 1108, h=190); lampdish(e, 450, 1108, 54, 1., f.t)
def eyecloth(e, k):  # the cloth he wore over his eyes, still tied, falls on the table
    x = 840 + 110 * k; y = 800 + 322 * k ** 2; r_ = lambda a, b, c=0: [(x + a * math.cos(q), y + b * math.sin(q) + c) for q in np.linspace(0, 6.283, 50)]; e.fill(np.array(r_(100, 26, 34)) + (10, 12), .22 * k + .02, soft=9); e.fill([(x - 96, y), (x + 96, y), (x + 92, y + 34)] + [(x + 92 * math.cos(q), y + 34 + 24 * math.sin(q)) for q in np.linspace(0, math.pi, 24)] + [(x - 96, y)], .94, lambda X, Y: Y + 10 * np.sin(X / 17), edge=5); e.fill(r_(96, 24), .94, lambda X, Y: Y, edge=5); e.fill(r_(80, 15, 3), .30, lambda X, Y: Y, edge=4); [e.fill(curve([(x + 84, y + 14), (x + 110 + s * 6, y + 40 + 22 * s), (x + 96 + s * 26, y + 82 + 10 * s), (x + 82 + s * 22, y + 78 + 10 * s), (x + 92, y + 42 + 14 * s)], 24), .90, lambda X, Y: X, edge=4) for s in (0, 1)]
@pic(push=(1, 1.08, 780, 1000))
def _(e, u):
    feast(e, u); eyecloth(e, on('sight', 1.2, -.2))
@pic(push=(1, 1.06, 640, 900))
def _(e, u):
    def A(e): feast(e, u, 1.); eyecloth(e, 1.); k = on('friend', 1.1); e.t *= (1 - .55 * k * np.exp(-((xx - 850) / 330) ** 2))
    def B2(e): k = 1 - on('boy', 1.4, -.2) * .0 - on('monk', 1.6, .7); lampk = max(0., k); room(e, .56, 1200, win=(820, 480, 90, 120), day=.16, lamp=None if lampk < .03 else (380, 1000, 430, lampk), t=f.t, seed=17); e.t *= .55 + .45 * lampk; e.fill([(180, 1090), (590, 1086), (590, 1130), (180, 1136)], .5, edge=4); e.fill([(210, 1132), (250, 1132), (250, 1320), (210, 1320)], .4, edge=4); e.fill([(520, 1130), (560, 1130), (560, 1320), (520, 1320)], .3, edge=4); lampdish(e, 380, 1088, 80, lampk, f.t); put(e, prop('page_', 460, 300, 5, '#F3E7CB'), 520, 1092, h=60, sh=0, lit=.6) if 0 else None
    turn(e, 'monk', A, B2, 1.0, -.8)
@pic(push=(1, 1, 540, 850))
def _(e, u):
    def A(e): table(e, 1120, .62, .30); put(e, quiver(), 560, 1190, h=860, rot=9, lit=1.); e.w[:] = np.maximum(e.w, .1)
    def B2(e): boards(e, .55, (300, 700, 700)); q = since('arrows'); put(e, arrow_(), 560, 790, h=1150 + 26 * q, rot=24 - 1.5 * q, mid=True, lit=1.12)
    turn(e, 'arrows', A, B2, 1.4, -.9)
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    V = View(0, 3., 0, 0, 760, 1400); d = on('died', .8); heaven(e, V, .75, f.t, .6, seed=15); q = lambda X, Z: .15 * fbm(X, Z, 14); land(e, V, q, sun=(-.7, .3, -.2), far=3000, haze=1500, tone=(.12, .95)); crowd(e, V, q, 150, (-46, 46), (15, 70), 4, 1.7, (.16, .5)); s = on('arrow', 1.6, -1.4); go = on('flew', .45, -.1); B0 = turned(bow(go > 0), 0); put(e, B0, 420 - 14 * s * (go == 0), 1180, h=880, lit=.9); x = 420 + 1500 * go - 90 * s * (go == 0); put(e, turned(arrow_(), 90), x + 160, 740 - 60 * go, h=560 * 640 / 640, rot=0, mid=True, lit=1.1) if 0 else put(e, arrow_(), x + 130, 740 - 90 * go, h=560, rot=86, mid=True, lit=1.1, sh=0)
    e.t *= (1 - .97 * d); e.o = (e.o * (1 - .5 * d)).astype(np.uint8)
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    V = View(0, 7., 0, 0, 430, 1300); q = lambda X, Z: .15 * fbm(X, Z, 14); heaven(e, V, .75, f.t, .5, seed=15); land(e, V, q, sun=(-.7, .3, -.2), far=3000, haze=1500, tone=(.14, .95)); w = 80 * on('said', 4.5, -.4); crowd(e, V, q, 330, (-34, 34), (15, 62), 9, 1.7, (.12, .45), up=lambda X, Z: .75 * math.exp(-((math.hypot(X, Z - 11) - w) / 5) ** 2)); r = np.hypot(xx - 540, (yy - 1500) * 1.3); e.t = e.t + .30 * np.exp(-((r - w * 26) / 160) ** 2) * (yy > 380) * (yy < 1300); e.w = np.maximum(e.w, .5 * np.exp(-((r - w * 26) / 200) ** 2) * (yy > 380) * (yy < 1300))
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    k = .25 + .75 * on('fires', 2.); V = View(0, 4.2, -.2 * u, 0, 640, 1350); heaven(e, V, 0., f.t, .5, stars=.7, seed=4); flat(e, V, tone=(.03, .42)); street(e, V, 10.5, 7, .55, 21); quad(e, V, [(-1.7, V.z + 5, 0), (1.7, V.z + 5, 0), (1.5, V.z + 60, 0), (-1.5, V.z + 60, 0)], .02, None, 5); r = np.random.default_rng(2)
    for i in range(11, -1, -1): z = V.z + 7.5 + 4.2 * i; x, y, s = V.xy(0, z); pyre(e, x, y, 2.7 * s, 3.1 * s * k, f.t + i, 5, i, 1., .16)
    g = np.exp(-((xx - 540) / 330) ** 2) * (yy > 420) * k; e.w = np.maximum(e.w, .62 * g); e.t = e.t + .22 * g
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    k = on('name', 2.2, -1.); soil(e, .46, .12, 26, 13); P = arc(540, 720, 350, 330, math.pi, 2 * math.pi, 40) + [(896, 1250), (180, 1262)]; Q = arc(540, 720, 300, 282, math.pi, 2 * math.pi, 40) + [(844, 1205), (232, 1214)]; e.fill(np.array(P) + (34, 40), .10, soft=20); e.fill(P, lambda X, Y: .74 + .06 * NF[:Y.shape[0], :Y.shape[1]], lambda X, Y: Y + X * .10 + 5 * np.sin(X / 34), edge=6); e.fill(Q, .60, lambda X, Y: X * .5 + Y * .8, edge=4)
    [e.line([(262, 690 + 62 * i), (816, 684 + 62 * i)], 5, 190) for i in range(9) if i not in (2, 3, 4)]; e.fill([(262, 790), (818, 784), (818, 940), (262, 946)], .96, lambda X, Y: Y + 2 * np.sin(X / 60), edge=5); e.fill([(262, 790), (818, 784), (806, 800), (274, 806)], .2, edge=0); [e.line(np.cumsum(np.vstack([[a, b], np.column_stack([np.random.default_rng(a).uniform(-22, 26, 8), np.random.default_rng(b).uniform(10, 34, 8)])]), 0), 3) for a, b in ((330, 480), (760, 960))]
    dust(e, 540 + 500 * k, 1300, 1100, 1000, .95 * (1 - k), 3, .30); dust(e, 540 + 700 * k, 900, 1000, 700, .8 * (1 - k), 6, .4)
finish()
