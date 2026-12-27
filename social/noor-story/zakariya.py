from storyplaces import *
begin('zakariya', ['A prayer in a', 'very low voice'], ("Read it in Qur'an 19:2-15", 'اقرأها في سورة مريم 2-15'), verse={4: dict(part='021089', a=0, b=11.4, ar='0-3 4-7 8-10', en=['And [mention] Zechariah, when he called to his Lord,', '“My Lord, do not leave me alone [with no heir],', 'while you are the best of inheritors.”'], ref="Qur'an 21:89")})
SUN = (-.7, .45, -.3)
def breath(t, a=1.): return a * .55 * max(0., math.sin(t * 2.0)) ** 2 * (.7 + .3 * math.sin(t * .7))  # the flame leans when somebody near it breathes out
def niche(e, x, y, w, h, lit=.3): P = [(x - w / 2, y), (x - w / 2, y - h * .62)] + [(x + w / 2 * math.cos(a), y - h * .62 - h * .38 * math.sin(a)) for a in np.linspace(math.pi, 0, 16)[1:-1]] + [(x + w / 2, y - h * .62), (x + w / 2, y)]; e.fill(P, lit, lambda X, Y: np.hypot(X - x, (Y - y) * .8), edge=7); return P
def prayroom(e, bend=0., lit=.10, k=1., still=False, x=470):  # a dark room of cut stone, one lamp on a ledge
    lampwall(e, x + 100, 900, 330 + 700 * max(0., lit - .1), lit, k, 7); e.fill([(x - 150, 996), (x + 320, 996), (x + 350, 1040), (x - 180, 1040)], .86 * min(1., lit + k), lambda X, Y: Y, edge=6); e.fill([(x - 180, 1040), (x + 350, 1040), (x + 350, 1084), (x - 180, 1084)], .40 * min(1., lit + k), lambda X, Y: Y, edge=6); return oillamp(e, x - 40, 1012, 190, bend, 1., 380 + 500 * max(0., lit - .1), 0 if still else math.sin(f.t * 13))
def hills_(g, hz, T, day=1.): V = View(0, 2.2, 0, 0, hz, 1250); heaven(g, V, .92 * day, f.t, .4, seed=14); land(g, V, lambda X, Z: 40 * step(90, 260, Z) * ridges(X, Z, 120, 6, .5, 3), sun=(-.6, .45, -.2), far=2000, haze=1500, tone=(.2, .95 * day)); [g.fill(arc(x, y - h * .62, h * .34, h * .30, 0, 6.283, 30), .34 * day + .05, lambda A, B: A + B, edge=4) or g.fill([(x - h * .04, y), (x - h * .03, y - h * .5), (x + h * .03, y - h * .5), (x + h * .04, y)], .2 * day, edge=3) for x, y, h in T]  # olive trees and hills behind a window
@pic(push=(1, 1.10, 540, 900))
def _(e, u): prayroom(e, breath(u))
@pic(push=(1.04, 1, 540, 850))
def _(e, u):
    b = breath(u, .6); lampwall(e, 640, 1000, 430, .14, 1., 8); e.fill([(210, 420), (960, 420), (976, 452), (194, 452)], .60, lambda X, Y: Y, edge=6); e.fill([(194, 452), (976, 452), (976, 474), (194, 474)], .26, lambda X, Y: Y, edge=5); [e.fill([(x, 474), (x + 26, 474), (x + 26, 540)], .24, edge=4) for x in (260, 880)]
    e.fill([(430, 1130), (900, 1130), (930, 1168), (400, 1168)], .84, lambda X, Y: Y, edge=6); [e.fill([(x, 1168), (x + 40, 1168), (x + 36, 1302), (x + 4, 1302)], .30, lambda X, Y: X, edge=5) for x in (440, 850)]; e.fill([(400, 1168), (930, 1168), (930, 1200), (400, 1200)], .46, lambda X, Y: Y, edge=5); [e.fill(arc(700 + 26 * math.sin(i * 2.4) + 14 * (i % 5), 1144 - 3 * (i % 4), 15, 7, 0, 6.283, 9), 1.02, lambda X, Y: X, edge=2) for i in range(16)]; oillamp(e, 480, 1146, 170, b, 1., 420, math.sin(f.t * 12))
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    room(e, .66, 1000, win=(270, 460, 170, 210), day=1., seed=261, bricks=False, t=f.t, view=lambda g: hills_(g, 560, ((210, 640, 260), (350, 690, 330)))); [e.line([(560 + 170 * i, 300), (560 + 170 * i, 330)], 6) for i in range(3)]; put(e, bow_saw(), 760, 520, h=230, rot=4, lit=.9, sh=.4)
    e.fill([(-9, 1080), (W + 9, 1060), (W + 9, 1150), (-9, 1174)], .86, lambda X, Y: Y + 8 * np.sin(X / 150), edge=7); e.fill([(-9, 1174), (W + 9, 1150), (W + 9, 1250), (-9, 1276)], .46, lambda X, Y: Y + 5 * np.sin(X / 90), edge=7); [e.fill([(x, 1262), (x + 90, 1262), (x + 84, Hh + 9), (x + 6, Hh + 9)], .34, lambda X, Y: X, edge=6) for x in (90, 880)]
    k = 1 - max(0., 1 - u / 5.) ** 2; put(e, lowstool(False), 760, 1120, h=200, lit=1.05); e.fill([(60, 1120), (600, 1108), (600, 1130), (60, 1142)], .98, lambda X, Y: Y, edge=4); x = 150 + 270 * (.5 - .5 * math.cos(u * 1.9)); put(e, plane_tool(), x, 1126, h=130, lit=1.); r = np.random.default_rng(3); [put(e, curl_(i), 130 + 520 * r.uniform() + 20, 1150 + 26 * (i % 3), h=60 + 22 * (i % 3), rot=60 * i, lit=1.05, sh=.4) for i in range(int(3 + 9 * k))]; label('Zechariah', 740, 740, 68, on('zechariah', .9, -.2), side='c', ar='زكريا')
@pic(push=(1, 1.05, 560, 780))
def _(e, u):
    d = u / 2.2; n = int(d); q = d - n; sun = math.sin(math.pi * q) ** .6; D = .30 + .70 * sun; room(e, .74 * D, 1420, day=D, seed=262, bricks=False, t=f.t, floor=.6 * D); [e.line([(0, y), (W, y)], 3, 80) for y in range(100, 1420, 118)]
    P = [(420, 830), (420, 330), (800, 330), (800, 830)]; e.fill([(372, 830), (372, 276), (848, 276), (848, 830)], .40 * D, lambda X, Y: X, edge=6)
    def inside(g):
        room(g, .80 * D, 780, win=(690, 480, 66, 90), day=D, seed=263, bricks=False, t=f.t, floor=.70 * D, view=lambda h: hills_(h, 510, ((720, 566, 110),), D)); g.fill([(470, 760), (720, 760), (740, 800), (450, 800)], .98 * D, lambda X, Y: Y, edge=5); g.fill([(450, 800), (740, 800), (742, 826), (448, 826)], .8 * D, lambda X, Y: X, edge=5); put(g, foodbowl(1, .62 + .16 * (n % 3)), 595, 790, h=104, lit=.55 + .5 * D)
    opening(e, P, inside)
    for i in range(7): y0 = 830 + 66 * i; x0, x1 = 372 - 34 * i - 6, 848 + 14 * i; e.fill([(x0, y0), (x1, y0), (x1 + 12, y0 + 33), (x0 - 30, y0 + 33)], .96 * D, lambda X, Y: Y, edge=5); e.fill([(x0 - 30, y0 + 33), (x1 + 12, y0 + 33), (x1 + 12, y0 + 66), (x0 - 30, y0 + 66)], .46 * D, lambda X, Y: Y, edge=5)
    label('Mary', 170, 500, 70, on('mary', .9, -.2), side='c', ar='مريم')
def bowlroom(e, bend, lit=.10, k=1.):
    lampwall(e, 640, 1020, 380, lit, k, 10); q = min(1., lit + k); e.fill([(620, 960), (620, 520), (960, 520), (960, 960)], .05, edge=7); e.fill([(100, 1090), (980, 1090), (1000, 1140), (80, 1140)], .86 * q, lambda X, Y: Y, edge=6); e.fill([(80, 1140), (1000, 1140), (1000, 1200), (80, 1200)], .42 * q, lambda X, Y: Y, edge=6); put(e, foodbowl(1), 330, 1120, h=170, lit=.95); return oillamp(e, 560, 1110, 180, bend, 1., 420, math.sin(f.t * 13))
@pic(push=(1.03, 1, 540, 900))
def _(e, u): bowlroom(e, breath(u, .8))
@pic(push=(1.08, 1, 540, 900))
def _(e, u): k = on('answer', 2.6, -.6); prayroom(e, breath(u) * (1 - on('answer', .9, -1.)), .10 + .62 * k, 1. - .3 * k, k > .3); s_ = on('john', .8, -.5); s_ > .02 and (e.fill([(372, 462 - 30 * (1 - s_)), (706, 450 - 30 * (1 - s_)), (714, 690 - 30 * (1 - s_)), (380, 700 - 30 * (1 - s_))], .08, soft=16), e.fill([(364, 446 - 30 * (1 - s_)), (700, 434 - 30 * (1 - s_)), (708, 672 - 30 * (1 - s_)), (372, 684 - 30 * (1 - s_))], 1.0, lambda X, Y: Y, edge=5)); label('John', 536, 544, 92, on('john', .8, -.2), side='c', ar='يحيى')
@functools.lru_cache(1)
def growing():  # a tree as one line that branches: (when it begins, when it ends, its points, how thick)
    r = np.random.default_rng(11); L = []
    def go(p, a, l, w, t, d):
        P = [np.array(p, float)]
        for i in range(8): a += r.uniform(-.09, .09) + .02 * (-math.pi / 2 - a); P.append(P[-1] + l / 8 * np.array([math.cos(a), math.sin(a)]))
        L.append((t, t + .16, np.array(P), w, w * .72))
        if d: [go(P[-1] if j else P[-2], a + s * r.uniform(.30, .62), l * r.uniform(.66, .84), w * .66, t + .13, d - 1) for j, s in enumerate((-1, 1) if d < 5 or r.uniform() < .8 else (-1, 1, .1))]
    go((540, 1230), -math.pi / 2, 230, 34, .12, 6); return L
@pic(push=(1, 1.03, 540, 850))
def _(e, u):
    e.t = (.96 + .05 * NF).astype(np.float32); e.v = (yy + 7 * np.sin(xx / 170) + 5 * NZ).astype(np.float32); [e.fill(P, .5, edge=0, soft=30) for P in ([(-60, -60), (30, -60), (10, Hh + 60), (-60, Hh + 60)], [(1050, -60), (1140, -60), (1140, Hh + 60), (1066, Hh + 60)])]
    a = since('easy', -1.2); q = min(1., a / .5); 0 < a < .5 and e.fill(curve([(540, 1230 - 900 * (1 - q * q) - 30), (554, 1230 - 900 * (1 - q * q)), (540, 1230 - 900 * (1 - q * q) + 18), (526, 1230 - 900 * (1 - q * q))], 24), .04, edge=3)
    if a > .5:
        s = min(1., (a - .5) / .5); e.fill(curve([(540 + (30 + 7 * math.sin(3.1 * i)) * s * math.cos(i * .7), 1232 + (17 + 4 * math.sin(2.3 * i)) * s * math.sin(i * .7)) for i in range(9)], 40), .04, edge=2); g = min(1.06, (a - .8) / 3.9)
        for t0, t1, P, w0, w1 in growing():
            if g > t0:
                m = min(1., (g - t0) / (t1 - t0)); n = max(2, int(9 * m + .999)); Q = P[:n].copy()
                if m < 1: j = min(8, int(8 * m)); Q = np.vstack([P[:j + 1], P[j] + (P[min(8, j + 1)] - P[j]) * (8 * m - j)])
                d = np.gradient(Q, axis=0); d /= np.maximum(1e-6, np.hypot(d[:, 0], d[:, 1]))[:, None]; N = np.column_stack([-d[:, 1], d[:, 0]]); w = np.linspace(w0, w0 + (w1 - w0) * m, len(Q))[:, None] / 2 * min(1., .35 + (g - t0) * 2.2); e.fill(np.vstack([Q - N * w, (Q + N * w)[::-1]]), .12 if w0 > 9 else .05, lambda X, Y: X, edge=2)
        r = np.random.default_rng(5); lv = max(0., (g - .86) / .2)
        if lv > 0: [e.fill(arc(P[-1][0] + r.uniform(-26, 26), P[-1][1] + r.uniform(-26, 26), 9 * min(1, lv), 15 * min(1, lv), 0, 6.283, 9), (.34, .58, .22)[i % 3], lambda X, Y: X + Y, edge=2) for i, (t0, t1, P, w0, w1) in enumerate(growing()) if w0 < 7 for _ in range(4)]
@pic(push=(1, 1.03, 540, 850))
def _(e, u):  # three days and three nights go by over a door that stays shut
    d = min(2.98, u / 7.6 * 3 + .02); q = d % 1; day = float(np.clip(1.25 * math.sin(math.pi * min(1., q / .60)), 0, 1)) if q < .60 else 0.; V = View(0, 1.7, 0, 0, 900, 1100); heaven(e, V, .08 + .82 * day, f.t * 2., .3, seed=264, stars=1. - min(1., day * 3)); a = q / .60 if q < .60 else (q - .60) / .40; X, Y = -80 + 1240 * a, 640 - 420 * math.sin(math.pi * a); R = 62
    if q < .60: e.fill(arc(X, Y, R, R, 0, 6.283, 40), 1.04, edge=5); e.w = np.maximum(e.w, .7 * day * np.exp(-((xx - X) ** 2 + (yy - Y) ** 2) / (2 * 150 ** 2))).astype(np.float32)
    else: b = np.linspace(-math.pi / 2, math.pi / 2, 24); e.fill([(X + R * math.cos(t), Y + R * math.sin(t)) for t in b] + [(X + R * .45 * math.cos(t), Y + R * math.sin(t)) for t in b[::-1]], 1.04, edge=4)
    L = .22 + .78 * day; e.fill([(-9, 700), (W + 9, 700), (W + 9, 1290), (-9, 1290)], .80 * L, lambda A, B: B + 5 * np.sin(A / 80), edge=6); e.fill([(-9, 676), (W + 9, 676), (W + 9, 712), (-9, 712)], .98 * L, lambda A, B: B, edge=5); g = np.random.default_rng(5); [e.line([(x, y), (x + 60, y + 2)], 3, 110) for x, y in zip(g.uniform(0, W, 26), g.uniform(740, 1260, 26))]
    e.fill([(-9, 1290), (W + 9, 1290), (W + 9, Hh + 9), (-9, Hh + 9)], .74 * L, lambda A, B: B + 6 * np.sin(A / 110 + B / 50), edge=6); door_(e, 540, 1290, 300, 500, 0., None, L); step_(e, 540, 1290, 420, L)
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    k = on('comes', 1.8, -.8); lampwall(e, 560, 820, 300 + 700 * k, .06 + .30 * k, .25 + .4 * k, 12)
    def yard(g):
        V = View(0, 1.6, .2 * u, 0, 800, 1100); heaven(g, V, .96, f.t, .4, seed=265); flat(g, V, tone=(.24, 1.03)); quad(g, V, [(-9, 14, 0), (9, 14, 0), (9, 14, 2.6), (-9, 14, 2.6)], .92, lambda X, Y: Y + 4 * np.sin(X / 60), 5); [stand(g, V, lambda X, Z: X * 0., tree(i, 1.), x, z, 3.4, lit=1.) for i, (x, z) in enumerate(((-2.6, 12.4), (2.4, 11.2)))]; b = max(0., since('sign', -.4)); X0, Y0, s = V.xy(0, 14, 2.6)
        for i in range(9): t = max(0., b - .12 * i); x = X0 - 190 + 46 * i; put(g, bird_(), x + (-1) ** i * 90 * t + 30 * t, Y0 + 2 - 190 * t ** 1.3, h=44 + 14 * t, flip=i % 2 == 0, rot=-18 * min(1, t) * (1 if i % 2 else -1), lit=.8, sh=0, edge=3)
    door_(e, 560, 1300, 520, 860, k, yard, .30 + .6 * k); m = np.clip((yy - 1300) / 40, 0, 1) * k; c = 560 - (yy - 1300) * .5; w = 250 + (yy - 1300) * .35; S_ = np.clip((w - np.abs(xx - c)) / 26, 0, 1) * m; e.t = np.clip(e.t + .55 * S_, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .42 * S_).astype(np.float32)
@pic(push=(1, 1.07, 540, 950))
def _(e, u):
    b = breath(max(0., u - 2.0), 1.1) if 2.0 < u < 3.6 else 0.; lampwall(e, 700, 1100, 420, .12, 1., 7); D = [(230, 760), (230, 330), (560, 330), (560, 760)]; e.fill([(190, 800), (190, 290), (600, 290), (600, 800)], .34, lambda X, Y: X, edge=6); opening(e, D, lambda g: heaven(g, None, .08, f.t, .3, stars=1., seed=266, moon=(470, 460))); put(e, lowstool(True), 330, 1306, h=250, lit=1.02); e.fill([(560, 1190), (980, 1190), (1000, 1230), (540, 1230)], .84, lambda X, Y: Y, edge=6); e.fill([(540, 1230), (1000, 1230), (990, 1306), (550, 1306)], .40, lambda X, Y: Y, edge=6); oillamp(e, 640, 1206, 180, b, 1., 430, math.sin(f.t * 12))
finish()
