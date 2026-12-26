from storyplaces import *
begin('idols', ['My dear father,', 'four times'], ("Read it in the Qur'an, 19:41 to 50", 'اقرأها في سورة مريم'), verse={6: dict(part='019047', a=0, b=10.4, ar='0-2 3-5 6-9', en=['[Abraham] said, “Peace will be upon you. I will', 'ask forgiveness for you of my Lord. Indeed, He', 'is ever gracious to me.”'], ref="Qur'an 19:47")})
G = lambda X, Z: X * 0.
def home(e, lamp=(250, 560, 560, 1.05), n=0., door=0., steam=0., cloth=True, table=1., swing=0., wall=.44, cups=None):  # one room: a low table with two stools, something under a cloth in the corner
    x, y, r, k = lamp; room(e, wall, 1160, lamp=lamp, t=f.t, seed=61, bricks=True, floor=.5)
    if door:  # the door stands open on the night
        e.fill([(700, 1168), (700, 610), (1010, 610), (1010, 1168)], .72, edge=5); e.fill([(730, 1166), (730, 640), (980, 640), (980, 1166)], lambda X, Y: .10 + .16 * (Y > 900), lambda X, Y: Y + 4 * np.sin(X / 60), edge=5); r2 = np.random.default_rng(3); [e.fill(arc(r2.uniform(745, 965), r2.uniform(660, 880), 3, 3, 0, 6.283, 8), 1.05) for _ in range(16)]; e.fill([(980, 1168), (980, 640), (1076, 590), (1076, 1240)], .36, lambda X, Y: X, edge=5)
    if cloth and not door: e.fill([(690, 760), (1040, 760), (1040, 800), (690, 800)], .56, lambda X, Y: Y, edge=4); [e.line([(q, 800), (q, 850), (q + (30 if q < 800 else -30), 800)], 9) for q in (740, 990)]; put(e, cloaked(), 866, 762, h=430, lit=.78)
    if table > .02: put(e, stool(), 120 - 300 * (1 - table), 1330, h=210, lit=.95); put(e, stool(), 962 + 300 * (1 - table), 1330, h=210, lit=.8); put(e, lowtable(), 540 + 1300 * (1 - table), 1350, h=190, lit=.95)
    if table > .98: [put(e, prop('cup'), 300 + 160 * i, 1168, h=100 * min(1, n - i) ** .5, lit=1.) for i in range(4) if n > i]
    if steam > .01:
        for i in range(4):
            if n > i: [e.line([(300 + 160 * i + 10 * (j * 2 - 1) + 150 * (q / 330) ** 1.6 + 16 * math.sin(q / 44 - f.t * 1.6 + i + j), 1066 - q) for q in range(0, int(320 * steam), 12)], 4, 110) for j in (0, 1)]
def hanging(e, a, x0=430, L=560, h=250):  # an oil lamp on a chain; a: how far it swings
    x, y = x0 + L * math.sin(a), L * math.cos(a); e.line([(x0, -9), (x, y)], 6); put(e, prop('lantern'), x + 60 * math.sin(a), y + h - 6, h=h, rot=-math.degrees(a), lit=1.1, sh=0); return x, y + 130
@pic(push=(1, 1.30, 560, 900))
def _(e, u):
    e.t[:] = .30; e.v = (yy + 7 * np.sin(xx / 60) + 5 * NZ).astype(np.float32); e.t += .05 * (NZ > .4); k = .85 + .06 * math.sin(f.t * 9) + .04 * math.sin(f.t * 23)
    e.fill([(230, 1170), (230, 330), (850, 330), (850, 1170)], .5, lambda X, Y: X, edge=6); e.fill([(290, 1170), (290, 390), (790, 390), (790, 1170)], lambda X, Y: .20 + .62 * k * np.exp(-((X - 380) / 260) ** 2 - ((Y - 760) / 340) ** 2), lambda X, Y: Y + 6 * np.sin(X / 70), edge=5); q = np.s_[395:1170, 294:788]; e.w[q] = np.maximum(e.w[q], (.95 * k * np.exp(-((xx - 380) / 300) ** 2 - ((yy - 760) / 380) ** 2))[q])
    e.fill([(290, 1170), (290, 1010), (790, 1010), (790, 1170)], lambda X, Y: .34 + .4 * k * np.exp(-((X - 420) / 260) ** 2), lambda X, Y: Y, edge=4); e.w[1014:1170, 294:788] = np.maximum(e.w[1014:1170, 294:788], .6 * k * np.exp(-((xx - 420) / 260) ** 2)[1014:1170, 294:788]); lampdish(e, 390, 1000, 74, 1., f.t); put(e, cloaked(), 690, 1012, h=330, lit=.4, sh=.3)
    e.fill([(200, 1170), (880, 1170), (930, 1270), (150, 1270)], .60, lambda X, Y: Y + 3 * np.sin(X / 50), edge=6); e.fill([(150, 1270), (930, 1270), (930, 1320), (150, 1320)], .34, edge=5); e.t[1320:] = .22; put(e, boulder(), 600, 1252, h=170, lit=.9, sh=.6)
@pic(push=(1.05, 1, 640, 900))
def _(e, u): home(e, (170, 420, 560, 1.)); put(e, prop('lantern'), 170, 470, h=250, lit=1.1, sh=0); e.line([(170, 230), (170, 130), (-9, 130)], 10)
@pic(push=(1, 1.10, 820, 800))
def _(e, u): k = e_((u - .3) / 2.6); x = 170 + 300 * k; home(e, (x + 40, 700 - 160 * k, 480, 1.05), on('pray', .6)); a = .05 * math.sin(f.t * 1.4); hanging(e, a, x + 40, 420 - 40 * k)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    k = on('follow', 2.6, -.4); boards(e, .46, (300, 500, 800)); y0, y1 = 1190, 1190 - 880 * k; e.fill([(250, y0 + 12), (850, y0 + 12), (850, y1 + 16), (250, y1 + 16)], .12, soft=14); e.fill([(236, y0), (836, y0), (836, y1), (236, y1)], lambda X, Y: .97 - .10 * (np.sin(X / 90 + 2 * np.sin(Y / 70)) > .92), lambda X, Y: Y + 6 * np.sin(X / 90), edge=5)
    if k > .03:
        m = lambda L: [(x, y) for x, y in L if y > y1 + 20]; C = lambda x0, s: m([(x0 + 60 * math.sin(y / 130 + s) + 16 * math.sin(y / 37 + s), y) for y in range(340, 1180, 14)]); [len(c) > 1 and e.line(c, 4, 120) for c in (C(330, 0), C(380, 1.2), C(720, 2.), C(770, 3.1))]
        [e.fill([(x - 34, y), (x - 6, y - 48), (x + 8, y - 30), (x + 22, y - 52), (x + 46, y)], .7, lambda X, Y: X + Y, edge=3) for x, y in ((690, 1090), (380, 920), (740, 750), (330, 560)) if y - 60 > y1 + 20]; r_ = m([(536, y) for y in range(400, 1150, 10)]); len(r_) > 1 and e.fill([(x - 15, y) for x, y in r_] + [(x + 15, y) for x, y in r_][::-1], .06, edge=0)
    [e.fill(arc(536, y, 40, 40, 0, 6.283, 40), .80, lambda X, Y, y=y: np.hypot(X - 536, Y - y), edge=5) for y in (1145, 365) if y > y1]
    e.fill([(222, y1 + 26), (850, y1 + 26), (850, y1 - 40), (222, y1 - 40)], lambda X, Y: .55 + .35 * np.sin(np.clip((Y - y1 + 40) / 66, 0, 1) * math.pi), lambda X, Y: Y, edge=5)
    for i, x in enumerate((100, 975)): e.fill(arc(x + 8, 812, 74, 74, 0, 6.283, 50), .14, soft=8); e.fill(arc(x, 800, 72, 72, 0, 6.283, 50), .66, edge=5); e.fill(arc(x, 800, 55, 55, 0, 6.283, 50), .24, lambda X, Y, x=x: np.hypot(X - x, Y - 800), edge=4)
@pic(push=(1, 1.06, 560, 1050))
def _(e, u): n = 2 + on('afraid', .7, -.8) + on('four', .7, -.3); home(e, (300, 560, 560, 1.05), n, steam=min(1, u / 2)); hanging(e, .03 * math.sin(f.t * 1.3), 300, 380); lift(e, 90)
@pic(push=(1, 1.04, 540, 950))
def _(e, u):
    s = since('stop', -.35); a = .62 * math.sin(3.0 * s) * math.exp(-.16 * s) if s > 0 else .03 * math.sin(f.t * 1.3); lx = 430 + 380 * math.sin(a); home(e, (lx, 560, 520, 1.08), 4 if s <= 0 else 0, table=1 if s <= 0 else max(0., 1 - (s / .5) ** 2), steam=0); hanging(e, a, 430, 380)
    if s > 0:
        q = 1 - math.exp(-1.6 * s)
        for i in range(4):
            x = 300 + 160 * i + (-240, 60, -130, 190)[i] * q; y = 1168 + (1312 - 1168) * min(1, (s / .42) ** 2) + (0, 26, -34, 12)[i] * q; r = (-1, 1, -1, 1)[i] * 90 * min(1, s / .4) + 160 * (1 - q) * (i - 1.5) * min(1, s)
            if i == 1 and s > .5: [e.fill([(x + dx + a_ * c_ - b_ * s_, y - 40 + a_ * s_ + b_ * c_) for a_, b_ in P], .62, lambda X, Y: X * .5 + Y, edge=4) for P, dx, c_, s_ in (([(-46, -40), (4, -44), (-8, -10), (10, 6), (-6, 40), (-30, 36)], -70 * q, .9, .43), ([(-8, -44), (46, -40), (34, 34), (0, 40), (8, 6), (-14, -8)], 60 * q, .8, -.6), ([(-14, -10), (12, -14), (16, 10), (-10, 14)], 6, .7, .7))]
            else: put(e, prop('cup'), x, y - 46, h=100, rot=r, mid=True, lit=1., sh=.5 if s > .45 else 0)
@pic(push=(1, 1.05, 700, 950))
def _(e, u): home(e, (150, 620, 560, 1.05), 0, door=1, table=0); hanging(e, .08 * math.exp(-.5 * u) * math.sin(2.6 * u), 140, 440, 230); put(e, boulder(), 850, 1236, h=110, lit=.9)
def tread(e, V, h, P, n, dk=.32):  # footprints going away along a way (x, z)
    P = np.array(curve(P, 200, False)); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = []
    for i in range(min(int(n), int(d[-1] / .66))): L.append((np.interp(i * .66, d, P[:, 1]), np.interp(i * .66, d, P[:, 0]) + .15 * (1 if i % 2 else -1)))
    for z, x in sorted(L, reverse=True):
        for c, a_, b_ in ((.10, .07, .13), (-.12, .055, .06)):
            X, Y, s = V.xy(x, z + c * 1.3, ground(h, x, z) + .01); b2 = max(1.5, b_ * s * V.y / max(.5, z - V.z) * 1.15); e.fill(arc(X, Y, max(1.5, a_ * s), b2, 0, 6.283, 20), dk, lambda X, Y: Y + X * .2, edge=1 if s > 90 else 0)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    h = lambda X, Z: 1.1 * fbm(X, Z, 18) * step(6, 16, Z) + 5 * step(30, 90, Z) * fbm(X, Z, 60); V = View(0, 2.1, 0, 0, 700, 1250); heaven(e, V, .32, f.t, .35, stars=.4, seed=62, moon=(820, 300)); land(e, V, h, sun=(.5, .4, .6), far=2500, haze=1800, tone=(.05, .7)); tread(e, V, h, [(.1, 2.9), (.3, 5), (-.2, 9), (.8, 15), (-.4, 24), (1.2, 40)], 4 + 5.2 * u); quad(e, V, [(-3, 1.9, .10), (3, 1.9, .10), (3, 2.55, .10), (-3, 2.55, .10)], .62, lambda X, Y: Y + 3 * np.sin(X / 50), 6); quad(e, V, [(-3, 2.55, .10), (3, 2.55, .10), (3, 2.55, 0), (-3, 2.55, 0)], .3, None, 0); X, Y, s = V.xy(.55, 2.35, .10); put(e, boulder(), X, Y, h=.30 * s, lit=.95); e.w[int(V.xy(0, 2.7)[1]):] = np.maximum(e.w[int(V.xy(0, 2.7)[1]):], .7 * np.exp(-((xx - 540) / 380) ** 2)[int(V.xy(0, 2.7)[1]):])
@pic(push=(1.05, 1, 560, 900))
def _(e, u):
    h = lambda X, Z: 2.2 * fbm(X, Z, 30) * step(8, 30, Z) + 90 * step(120, 380, Z) * ridges(X, Z, 150, 6, .5, 5); V = cam(h, up=5.5, hz=600, f=1250); heaven(e, V, .24, f.t, .4, stars=.6, seed=62); land(e, V, h, sun=(.5, .4, .6), far=4000, haze=2600, tone=(.03, .6)); o = 1 - on('go', 1.8, -.2); x, z = 4., 46.; X, Y, s = V.xy(x, z, ground(h, x, z)); put(e, house(2), X, Y, h=5.2 * s, lit=.6, sh=.3); wx, wy = X - .9 * s * .8, Y - 1.1 * s; tread(e, V, h, [(3.2, 45), (2., 34), (-.6, 25), (-1.6, 17), (-.5, 11), (.3, 6.5), (.2, 3)], 99, .22)
    if o > .01: g = o * np.exp(-((xx - wx) ** 2 + (yy - wy) ** 2) / (2 * (1.5 * s) ** 2)); e.t = np.clip(e.t + .7 * g, 0, 1.04).astype(np.float32); e.w = np.maximum(e.w, g); e.fill([(wx - .42 * s, wy + 1.05 * s), (wx - .42 * s, wy - .5 * s), (wx + .30 * s, wy - .5 * s), (wx + .30 * s, wy + 1.05 * s)], .1 + .95 * o, edge=3); e.w[int(wy - .5 * s):int(wy + 1.05 * s), int(wx - .42 * s):int(wx + .3 * s)] = o
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    h = lambda X, Z: .5 * fbm(X, Z, 20) + 70 * step(110, 330, Z) * ridges(X, Z, 120, 6, .5, 1); V = cam(h, up=1.9, hz=900, f=1300); heaven(e, V, .93, f.t, .4, seed=63); land(e, V, h, sun=(-.6, .45, .2), far=3000, haze=2500, tone=(.2, 1.)); stones(e, V, h, 40); X, Y, s = V.xy(-2.2, 11, ground(h, -2.2, 11)); put(e, tent(), X, Y, h=2.7 * s, lit=1.); k = min(1, since('isaac', -.5) / 5.5); X, Y, s = V.xy(.95, 9.5, ground(h, .95, 9.5)); H_ = 940; T_ = tree(5, 1., 800, 620); put(e, T_, X, Y, h=max(8, H_ * (.05 + .95 * e_(k))), lit=1.) if k > 0 else None
@pic(push=(1, 1.07, 540, 1100))
def _(e, u):
    room(e, .72, 1010, day=1., seed=61, bricks=True, floor=.7); e.t = np.clip(e.t + .22 * ((xx + .55 * yy > 700) & (xx + .55 * yy < 1130) & (yy < 1010)), 0, 1.03).astype(np.float32); e.fill([(-9, 1180), (W + 9, 1180), (W + 9, 1330), (-9, 1330)], .74, lambda X, Y: Y + 3 * np.sin(X / 90), edge=6); e.fill([(-9, 1330), (W + 9, 1330), (W + 9, 1376), (-9, 1376)], .4, lambda X, Y: Y, edge=5)
    for i in range(4): x = 160 + 253 * i; put(e, prop('cup'), x, 1262, h=226, lit=1.05)
    x = 160 + 253; L = [(x - 92, 1070), (x - 40, 1108), (x - 52, 1150), (x + 14, 1176), (x + 30, 1246)]; e.line(L, 13); e.line(L, 6, 0); a = 6; [e.fill([(p[0] - a, p[1]), (q[0] - a, q[1]), (q[0] + a, q[1]), (p[0] + a, p[1])], 1.03, edge=2) for p, q in zip(L, L[1:])]; m = np.zeros((Hh, W), np.uint8); cv2.polylines(m, [np.int32(L)], False, 255, 13); e.w = np.maximum(e.w, m / 255. * on('dear', 1.5, -.4)).astype(np.float32); [e.line([(120 + 253 * i + j * 26 + 60 * (q / 220) ** 1.5 + 9 * math.sin(q / 34 - f.t * 1.4 + i + j), 1016 - q) for q in range(0, 210, 12)], 4, 90) for i in range(4) for j in (0, 1)]
finish()
