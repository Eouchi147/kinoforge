from storyplaces import *
begin('log', ['A thousand coins', 'inside a log'], ('Read it in Sahih al-Bukhari, 2291', 'اقرأها في صحيح البخاري'))
def shore(e, day=.9, seed=81, wet=0., sun=None, **q):  # a beach seen from the land: the edge of the water comes and goes
    seaview(e, up=2.3, hz=640, day=day, h=.55, seed=seed, clouds=.45, sun=sun, tone=(.04 + .10 * day, .35 + .6 * day), **q); a = 34 * math.sin(f.t * .95) + wet; Y = lambda x: 1010 + a + 16 * math.sin(x / 130 + f.t * .5) + 8 * math.sin(x / 47 - f.t * .7) + .045 * (x - 540); X = np.linspace(-20, W + 20, 60)
    e.fill([(x, Y(x)) for x in X] + [(W + 20, Hh + 9), (-20, Hh + 9)], lambda P, Q: np.clip((.96 - .26 * np.clip(1 - (Q - 1010 - a) / 130, 0, 1)) * (.28 + .72 * day) - .06 * (NZ[Q.astype(int).clip(0, Hh - 1), P.astype(int).clip(0, W - 1)] > .7), .03, 1), lambda P, Q: Q + 9 * np.sin(P / 120) + 3 * np.sin(P / 31), edge=0)
    e.fill([(x, Y(x) - 9 - 5 * math.sin(x / 23 + f.t)) for x in X] + [(x, Y(x) + 8 + 5 * math.sin(x / 31 - f.t)) for x in X[::-1]], .35 + .7 * day, edge=2); r = np.random.default_rng(seed); [put(e, chunk(i % 5), r.uniform(0, W), 1140 + 60 * i ** 1.1, h=16 + 7 * i, lit=.35 + .6 * day, edge=2) for i in range(7)]; return Y
def coins_(e, x, y, n, w=230, s=1.):  # a heap of gold coins; y: the table
    r = np.random.default_rng(3); L = []
    for i in range(int(n)): q = r.uniform(-1, 1); h = r.uniform(0, 1) * (1 - abs(q)) * .62; L.append((h, x + q * w * (1 - .3 * h), y - h * w * .9))
    for h, a, b in sorted(L): e.fill(arc(a, b, 30 * s, 13 * s, 0, 6.283, 24), .55, edge=2); e.fill(arc(a, b - 6 * s, 30 * s, 13 * s, 0, 6.283, 24), .98, lambda X, Y: X, edge=3)
    if n >= 1: m = np.exp(-((xx - x) / (w * .95)) ** 4 - ((yy - (y - w * .22)) / (w * .42)) ** 4); e.w = np.maximum(e.w, .85 * m * min(1, n / 20)).astype(np.float32)
def den(e, day=.9, lamp=None, chart_=True):  # the lender's room by the sea: a low table, two stools, an old sea chart on the wall
    room(e, .60, 1160, lamp=lamp, day=day, t=f.t, seed=82, bricks=True, floor=.56, win=None)
    if chart_: 
        g = E(1.); seachart(g); a = [cv2.resize(getattr(g, n)[250:1310, 50:1030], (520, 562), interpolation=cv2.INTER_AREA) for n in ('t', 'o')]; y, x = 210, 280; e.fill([(x - 6 + 12, y - 6 + 16), (x + 526 + 12, y - 6 + 16), (x + 526 + 12, y + 568 + 16), (x - 6 + 12, y + 568 + 16)], .15, soft=10); e.t[y:y + 562, x:x + 520] = np.clip(a[0] * day, 0, 1); e.v[y:y + 562, x:x + 520] = yy[y:y + 562, x:x + 520]; e.o[y:y + 562, x:x + 520] = a[1]; e.line([(x, y), (x + 520, y), (x + 520, y + 562), (x, y + 562), (x, y)], 6); [e.fill(arc(q, y + 14, 8, 8, 0, 6.283, 14), .05) for q in (x + 14, x + 506)]
    put(e, stool(), 120, 1330, h=210, lit=.95); put(e, stool(), 962, 1330, h=210, lit=.85); put(e, lowtable(), 540, 1350, h=190, lit=.95)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    V, H_ = seaview(e, up=2.4, hz=620, day=.16, h=.75, seed=83, clouds=.5, tone=(.03, .55)); hit = max(.9, at('threw') - f.start[0] + .5); s = u - hit; x0, y0 = 470, 1130
    if s < 0: q = np.clip(1 + s / .8, 0, 1); q > 0 and put(e, timber(1, 1), -160 + (x0 + 160) * q, 900 - 760 * q * (1 - q) * 1.6 + (y0 - 900) * q ** 2, h=170, rot=-50 + 62 * q, mid=True, lit=.85, sh=0)
    else:
        d = max(0, s - 1.4); dep = 150 * math.exp(-((s - .55) / .42) ** 2); x, y = x0 + 26 * d, y0 - 19 * d; k = 1 / (1 + .10 * d); b = 13 * math.sin(f.t * 1.7) * k
        sunk(e, y + 22 * k, lambda: put(e, timber(1, 1), x, y + dep + b, h=170 * k, rot=-7 + 7 * math.sin(f.t * 1.15), mid=True, lit=.9, sh=0)); r = np.random.default_rng(5)
        for i in range(5): R_ = (70 + 250 * max(0, s - .16 * i)) ; a_ = max(0, 1 - max(0, s - .16 * i) / 2.4); a_ > .02 and s > .16 * i and e.line(arc(x0, y0 + 20, R_, R_ * .20, 0, 6.283, 60), 6, int(200 * a_))
        for i in range(60): a = r.uniform(-1.2, 1.2); v = r.uniform(400, 1050); tx = s - r.uniform(0, .10); y_ = y0 - v * tx + 1150 * tx * tx; tx > 0 and y_ < y0 + 20 and e.fill(arc(x0 + 430 * a * tx, y_, r.uniform(5, 13), r.uniform(6, 16), 0, 6.283, 9), 1., edge=2)
        e.line([(x - 260 * k + j, y + 30 * k + 6 * math.sin(j / 26 + f.t * 3)) for j in range(0, int(520 * k), 12)], 6, 160)
@pic(push=(1, 1.06, 540, 900))
def _(e, u): den(e, .9); coins_(e, 540, 1156, 70 * on('gave', 1.6, -.2), 190)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    def A(e):
        a, b = seachart(e); C = curve([a, (a[0] + 130, a[1] + 60), (540, 740), (b[0] - 120, b[1] - 50), b], 60, False); route(e, C, min(1, u / 3.4), 12, 1); spot(e, *a); spot(e, *b)
    def B2(e):
        seaview(e, up=2.8, hz=660, day=.72, h=.45, seed=84, clouds=.5); e.fill([(-9, 1160), (760, 1130), (760, 1230), (-9, 1290)], .5, lambda X, Y: Y, edge=6); e.fill([(-9, 1060), (690, 1050), (760, 1130), (-9, 1160)], .80, lambda X, Y: X * .5 + Y, edge=6); [e.line([(80 * i - 20, 1062), (80 * i + 18, 1156)], 4, 160) for i in range(10)]
        for x, h in ((90, 330), (410, 300), (690, 280)): e.fill([(x - 26, 1130), (x - 24, 1130 - h), (x + 24, 1130 - h), (x + 26, 1130)], lambda X, Y, x=x: .62 - .4 * ((X - x) / 26) ** 2 * (X > x), lambda X, Y: X, edge=5); e.fill(arc(x, 1130 - h, 24, 9, 0, 6.283, 20), .8, edge=4); [e.line([(x - 25, 1130 - h + 70 + 13 * j), (x + 25, 1130 - h + 76 + 13 * j)], 6) for j in range(4)]
        m = [(90 + 320 * t, 1130 - 300 + 150 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)]; e.line(m, 11); e.line(m, 4, 90); gulls(e, f.t, 4)
    turn(e, 'looked', A, B2, 1.2, -.7)
@pic(push=(1, 1.07, 540, 1000))
def _(e, u):
    room(e, .34, 1130, lamp=(230, 640, 620, 1.05), t=f.t, seed=85, bricks=False, floor=.4); c, w = on('hole', 1.6, -1.), on('closed', 1., -.5); e.fill([(-9, 1150), (W + 9, 1150), (W + 9, 1330), (-9, 1330)], .60, lambda X, Y: Y + 4 * np.sin(X / 90) + 3 * np.sin(X / 23), edge=6); e.fill([(-9, 1330), (W + 9, 1330), (W + 9, 1385), (-9, 1385)], .3, lambda X, Y: Y, edge=5); lampdish(e, 150, 1130, 78, 1., f.t); put(e, timber(1 if c > .5 else 0, 1 if w > .5 else 0), 560, 1262, h=250, lit=1.); L = lambda a, b: (560 + (a - 430) * 250 / 260 * 1.0, 1262 - 250 + (b + 30) * 250 / 260)
    X, Y = 556, 1090
    if c < .98: put(e, adze(), X + 120, Y + 30 - 70 * abs(math.sin(u * 5)) * (c > .02), h=330, rot=20, lit=1., sh=0) if c > 0 else None; r = np.random.default_rng(int(u * 6)); c > .05 and [e.fill([(X + a, Y + b), (X + a + 22, Y + b - 9), (X + a + 26, Y + b + 3)], .95, edge=2) for a, b in r.uniform((-150, -110), (150, -10), (9, 2))]
    s = since('coins', -.3); n = int(s * 6)
    if w < .5:
        for i in range(max(0, n - 7), min(n + 1, 26)): q = (s - i / 6) / .55; 0 < q < 1 and (e.fill(arc(X - 20 + 24 * math.sin(i * 2.2), Y - 640 * (1 - q * q), 30, 30 * abs(math.cos(i + 9 * q)) + 5, .3, 6.583, 26), 1., lambda A, B: A, edge=4), e.w.__setitem__(np.s_[max(0, int(Y - 640 * (1 - q * q)) - 34):max(1, int(Y - 640 * (1 - q * q)) + 34), X - 90:X + 60], .8))
        q = since('letter', -.35) / .9; 0 < q < 1.0 and put(e, rolled(), X, Y - 520 * (1 - q * q), h=78, rot=86, mid=True, lit=1.05, sh=0)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    T = since('threw', -.35); Y = shore(e, .34, 86); k = .05 * u
    if T <= 0: y = Y(540) + 46 + 7 * math.sin(f.t * .95); put(e, timber(1, 1), 540 + 16 * math.sin(f.t * .95), y + 90 - 12 * k, h=230, rot=-6 + 2.2 * math.sin(f.t * .95), lit=.75)
    else:
        q = min(1, T / .7); s = T - .7; x, y = 540 + 90 * q, 1000 - 190 * q; k = 1 - .42 * q
        if q < 1: put(e, timber(1, 1), x, y - 330 * q * (1 - q) * 2, h=230 * k, rot=-6 - 70 * q, mid=True, lit=.75, sh=0)
        else:
            z = 1 / (1 + .14 * s); sunk(e, 818 - 24 * s, lambda: put(e, timber(1, 1), 630 + 14 * s, 812 - 24 * s + 7 * math.sin(f.t * 1.8), h=128 * z, rot=5 * math.sin(f.t * 1.3), mid=True, lit=.8, sh=0)); [e.line(arc(630, 818, 60 + 230 * max(0, s - .2 * i), 10 + 34 * max(0, s - .2 * i), 0, 6.283, 50), 5, int(190 * max(0, 1 - max(0, s - .2 * i) / 2))) for i in range(3) if s > .2 * i]
@pic(push=(1.06, 1, 540, 780))
def _(e, u): a, b = seachart(e); e.t = np.clip(e.t * .46, 0, 1).astype(np.float32); q = .30 + .07 * u; x, y = a[0] + (b[0] - a[0]) * q, 690 + 70 * math.sin(6 * q) + 5 * math.sin(f.t * 1.5); g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * 150 ** 2)); e.t = np.clip(e.t + .5 * g, 0, 1.03).astype(np.float32); put(e, timber(0, 0), x, y, h=34, rot=8 * math.sin(f.t), mid=True, lit=1., sh=.2, edge=2); spot(e, *a); spot(e, *b)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    k = e_((f.t - at('piece', -2.4)) / 3.2) if f.t > at('piece', -2.4) else 0; Y = shore(e, .95, 87); x = 1150 - 590 * k
    if k > 0: y = 850 + (Y(560) + 60 - 850) * k; h = 90 + 150 * k; roll = 7 * math.sin(f.t * 1.5) * (1 - k * .8); (sunk(e, y + .1 * h, lambda: put(e, timber(1, 1), x, y, h=h, rot=roll, mid=True, lit=1., sh=0)) if k < .75 else put(e, timber(1, 1), x, y + .5 * h, h=h, rot=roll, lit=1.))
@pic(push=(1, 1.06, 540, 1000))
def _(e, u):
    room(e, .40, 1130, lamp=(860, 520, 640, 1.05), t=f.t, seed=88, bricks=True, floor=.44); e.fill([(120, 1130), (120, 800), (190, 700), (460, 700), (530, 800), (530, 1130)], .5, lambda X, Y: X * .4 + Y, edge=6); e.fill([(180, 1130), (180, 840), (235, 770), (415, 770), (470, 840), (470, 1130)], .03, edge=5); put(e, prop('lantern'), 860, 640, h=270, lit=1.1, sh=0); e.line([(860, 380), (860, 250), (1090, 250)], 9)
    g = on('gold', 1.4, -.5); r = np.random.default_rng(int(u * 9)); y = 1345
    if g < .02: put(e, timber(1, 1), 540, y, h=270, lit=1.); x = 540 + 120 * math.sin(u * 7); q = min(1, u / max(.6, at('gold') - f.start[f.k] - .5)); put(e, bow_saw(), x, y - 250 + 150 * q, h=300, lit=1., sh=0); [e.fill(arc(540 + r.normal(0, 60), y - 6 - r.uniform(0, 40), 5, 3, 0, 6.283, 7), .95, edge=1) for _ in range(26)]
    else:
        put(e, halflog(1), 540 - 235 - 60 * g, y, h=262, rot=-6 * g, lit=1.); put(e, halflog(-1), 540 + 235 + 60 * g, y, h=262, rot=6 * g, lit=1.); coins_(e, 540, y + 14, 90 * on('gold', 2.2, -.3), 200); q = on('letter', 1., -.4); q > 0 and put(e, rolled(), 610, y - 96 * q, h=92 * min(1, q * 2), rot=-12, mid=True, lit=1.05)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    def A(e):
        k = min(1, u / 3.6); V, H_ = seaview(e, up=2.8, hz=660, day=.92, h=.45, seed=84, clouds=.4); X, Y, s = V.xy(7 - 6.2 * e_(k), 34 - 20 * e_(k)); put(e, boatside(), X, Y + .2 * s + 5 * math.sin(f.t * 1.6), h=6.4 * s, rot=1.6 * math.sin(f.t * 1.2), lit=1., sh=0); e.fill([(-9, 1160), (460, 1140), (460, 1230), (-9, 1290)], .5, lambda X, Y: Y, edge=6); e.fill([(-9, 1060), (400, 1052), (460, 1140), (-9, 1160)], .86, lambda X, Y: X * .5 + Y, edge=6); [e.line([(80 * i - 20, 1062), (80 * i + 18, 1156)], 4, 160) for i in range(6)]; x, h = 330, 280; e.fill([(x - 26, 1120), (x - 24, 1120 - h), (x + 24, 1120 - h), (x + 26, 1120)], .6, lambda X, Y: X, edge=5); [e.line([(x - 25, 1120 - h + 70 + 13 * j), (x + 25, 1120 - h + 76 + 13 * j)], 6) for j in range(4)]
    def B2(e): den(e, .9); q = min(1, max(0, since('thousand', -.2)) / .5); put(e, bag(), 540, 1158 - 420 * (1 - q * q), h=250, lit=1., sh=.55 if q > .95 else 0)
    turn(e, 'thousand', A, B2, 1., -1.2)
def over_(e): e.fill(curve([(560, 1168), (600, 1040), (690, 985), (800, 990), (900, 970), (985, 1030), (1010, 1170), (930, 1210), (840, 1176), (760, 1214), (660, 1180)], 90), lambda X, Y: .46 - .16 * np.sin(X / 34 + Y / 60), lambda X, Y: Y + 26 * np.sin(X / 70), edge=5); [e.line(curve(q, 20, False), 5, 170) for q in ([(640, 1010), (628, 1060), (632, 1120), (650, 1180)], [(790, 992), (802, 1050), (798, 1120), (770, 1200)], [(900, 976), (912, 1040), (914, 1110), (900, 1190)], [(700, 1000), (714, 1030), (720, 1070), (712, 1110)])]
@pic(push=(1, 1.05, 540, 1000))
def _(e, u): den(e, .55, (230, 700, 460, 1.05), False); put(e, prop('lantern'), 230, 640, h=270, lit=1.1, sh=0); e.line([(230, 380), (230, 240), (-9, 240)], 9); put(e, bag(), 300, 1158, h=250, lit=1.05); over_(e)
@pic(push=(1, 1.05, 540, 1000))
def _(e, u):
    k = on('delivered', 1.1, -.5); q = on('take', 1.8, -.2); den(e, .8, (230, 700, 560, 1.05), False); put(e, prop('lantern'), 230, 640, h=270, lit=1.1, sh=0); e.line([(230, 380), (230, 240), (-9, 240)], 9)
    if k > .05: put(e, halflog(1), 650, 1164, h=150, lit=1.); put(e, halflog(-1), 890, 1164, h=150, lit=1.); coins_(e, 770, 1172, 26, 70, .7); put(e, art(260, 300, ('M8 14L240 4L254 284L20 296Z', .97), *[(f'M44 {60 + 34 * i}L{214 if i < 5 else 150} {56 + 34 * i}', .3, 5) for i in range(6)]), 480, 1158, h=200, rot=-5, lit=1.05)
    if k < .98: y0 = -900 * k ** 2; g = e; m = E(1.); sv = [getattr(e, n) for n in ('t', 'v', 'o', 'w')]; [setattr(m, n, a.copy()) for n, a in zip(('t', 'v', 'o', 'w'), sv)]; over_(m) if k < .02 else shift_over(m, y0); [setattr(e, n, getattr(m, n)) for n in ('t', 'v', 'o', 'w')]
    put(e, bag(), 300 - 120 * q, 1158, h=250, lit=1.05, rot=-3 * math.sin(math.pi * q))
def shift_over(m, dy): P = curve([(560, 1168), (600, 1040), (690, 985), (800, 990), (900, 970), (985, 1030), (1010, 1170), (930, 1210), (840, 1176), (760, 1214), (660, 1180)], 90); w = -dy / 900; m.fill([(x + 260 * w + 40 * w * math.sin(y / 60 + 6 * w), y + dy) for x, y in P], lambda X, Y: .46 - .16 * np.sin(X / 34 + Y / 60), lambda X, Y: Y + 26 * np.sin(X / 70), edge=5)
@pic(push=(1.06, 1, 540, 780))
def _(e, u): a, b = seachart(e); C = curve([a, (a[0] + 130, a[1] + 60), (540, 740), (b[0] - 120, b[1] - 50), b], 60, False); route(e, C, 1, 12, 1); spot(e, *a); spot(e, *b); k = on('sea', 2., -1.); [coins_(e, x, y, 24 * k, 60, .62) for x, y in ((a[0] - 110, a[1] + 90), (b[0] + 104, b[1] + 96))]
finish()
