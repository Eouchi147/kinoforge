from storyplaces import *
begin('zakariya', ['A prayer in a', 'very low voice'], ("Read it in Qur'an 19:2-15", 'اقرأها في سورة مريم 2-15'), verse={4: dict(part='aaqib-021089', a=0.00, b=16.38, t=[0.0, 5.55, 9.13], ar='0-3 4-7 8-10', en=['And [mention] Zechariah, when he called to his Lord,', '“My Lord, do not leave me alone [with no heir],', 'while you are the best of inheritors.”'], ref="Qur'an 21:89")})
SUN = (-.7, .45, -.3)
def breath(t, a=1.): return a * .55 * max(0., math.sin(t * 2.0)) ** 2 * (.7 + .3 * math.sin(t * .7))  # the flame leans when somebody near it breathes out
def niche(e, x, y, w, h, lit=.3): P = [(x - w / 2, y), (x - w / 2, y - h * .62)] + [(x + w / 2 * math.cos(a), y - h * .62 - h * .38 * math.sin(a)) for a in np.linspace(math.pi, 0, 16)[1:-1]] + [(x + w / 2, y - h * .62), (x + w / 2, y)]; e.fill(P, lit, lambda X, Y: np.hypot(X - x, (Y - y) * .8), edge=7); return P
def lamps_(e, y, b, L=((60, 120), (330, 165), (640, 150), (850, 115)), r=380):  # the oil lamps of the house in one row; a draught goes through their flames one after another
    [oillamp(e, x, y + 8 * (i % 2), h, b * (.6 + .4 * math.sin(i * 2.1 + f.t)), 1., r, math.sin(f.t * 13 + 2 * i)) for i, (x, h) in enumerate(L)]
def prayroom(e, bend=0., lit=.10):  # a dark room of cut stone, lamps on a long ledge
    lampwall(e, 540, 900, 460 + 700 * max(0., lit - .1), lit, 1., 7); e.fill([(20, 996), (1060, 996), (1090, 1040), (-10, 1040)], .86, lambda X, Y: Y, edge=6); e.fill([(-10, 1040), (1090, 1040), (1090, 1084), (-10, 1084)], .40, lambda X, Y: Y, edge=6); lamps_(e, 1010, bend)
def hills_(g, hz, T, day=1.): V = View(0, 2.2, 0, 0, hz, 1250); heaven(g, V, .92 * day, f.t, .4, seed=14); land(g, V, lambda X, Z: 40 * step(90, 260, Z) * ridges(X, Z, 120, 6, .5, 3), sun=(-.6, .45, -.2), far=2000, haze=1500, tone=(.2, .95 * day)); [g.fill(arc(x, y - h * .62, h * .34, h * .30, 0, 6.283, 30), .34 * day + .05, lambda A, B: A + B, edge=4) or g.fill([(x - h * .04, y), (x - h * .03, y - h * .5), (x + h * .03, y - h * .5), (x + h * .04, y)], .2 * day, edge=3) for x, y, h in T]  # olive trees and hills behind a window
@pic(push=(1, 1.10, 540, 900))
def _(e, u): prayroom(e, breath(u))
@pic(push=(1.04, 1, 540, 850))
def _(e, u):
    b = breath(u, .6); lampwall(e, 580, 620, 560, .14, 1., 8); e.fill([(210, 420), (960, 420), (976, 452), (194, 452)], .60, lambda X, Y: Y, edge=6); e.fill([(194, 452), (976, 452), (976, 474), (194, 474)], .26, lambda X, Y: Y, edge=5); [e.fill([(x, 474), (x + 26, 474), (x + 26, 540)], .24, edge=4) for x in (260, 880)]
    e.fill([(430, 1130), (900, 1130), (930, 1168), (400, 1168)], .84, lambda X, Y: Y, edge=6); [e.fill([(x, 1168), (x + 40, 1168), (x + 36, 1302), (x + 4, 1302)], .30, lambda X, Y: X, edge=5) for x in (440, 850)]; e.fill([(400, 1168), (930, 1168), (930, 1200), (400, 1200)], .46, lambda X, Y: Y, edge=5); [e.fill(arc(700 + 26 * math.sin(i * 2.4) + 14 * (i % 5), 1144 - 3 * (i % 4), 15, 7, 0, 6.283, 9), 1.02, lambda X, Y: X, edge=2) for i in range(16)]; lamps_(e, 412, b * .5, ((300, 110), (560, 130), (800, 105)), 300)
@pic(push=(1.05, 1, 540, 900))
def _(e, u):
    room(e, .66, 1000, win=(270, 460, 170, 210), day=1., seed=261, bricks=False, t=f.t, view=lambda g: hills_(g, 560, ((210, 640, 260), (350, 690, 330)))); [e.line([(560 + 170 * i, 300), (560 + 170 * i, 330)], 6) for i in range(3)]; put(e, bow_saw(), 760, 520, h=230, rot=4, lit=.9, sh=.4)
    e.fill([(-9, 1080), (W + 9, 1060), (W + 9, 1150), (-9, 1174)], .86, lambda X, Y: Y + 8 * np.sin(X / 150), edge=7); e.fill([(-9, 1174), (W + 9, 1150), (W + 9, 1250), (-9, 1276)], .46, lambda X, Y: Y + 5 * np.sin(X / 90), edge=7); [e.fill([(x, 1262), (x + 90, 1262), (x + 84, Hh + 9), (x + 6, Hh + 9)], .34, lambda X, Y: X, edge=6) for x in (90, 880)]
    k = 1 - max(0., 1 - u / 5.) ** 2; put(e, foodbowl(0), 790, 1112, h=130, lit=1.05); e.fill([(60, 1120), (600, 1108), (600, 1130), (60, 1142)], .98, lambda X, Y: Y, edge=4); x = 150 + 270 * (.5 - .5 * math.cos(u * 1.9)); put(e, plane_tool(), x, 1126, h=130, lit=1.); r = np.random.default_rng(3); [put(e, curl_(i), 130 + 520 * r.uniform() + 20, 1150 + 26 * (i % 3), h=60 + 22 * (i % 3), rot=60 * i, lit=1.05, sh=.4) for i in range(int(3 + 9 * k))]; label('Zechariah', 740, 740, 68, on('zechariah', .9, -.2), side='c', ar='زكريا')
@pic(push=(1, 1.05, 560, 780))
def _(e, u):
    d = u / 2.2; n = int(d); q = d - n; sun = math.sin(math.pi * q) ** .6; D = .30 + .70 * sun; room(e, .74 * D, 1420, day=D, seed=262, bricks=False, t=f.t, floor=.6 * D); [e.line([(0, y), (W, y)], 3, 80) for y in range(100, 1420, 118)]
    P = [(420, 830), (420, 330), (800, 330), (800, 830)]; e.fill([(372, 830), (372, 276), (848, 276), (848, 830)], .40 * D, lambda X, Y: X, edge=6)
    def inside(g):
        room(g, .80 * D, 780, win=(690, 480, 66, 90), day=D, seed=263, bricks=False, t=f.t, floor=.70 * D, view=lambda h: hills_(h, 510, ((720, 566, 110),), D)); g.fill([(470, 760), (720, 760), (740, 800), (450, 800)], .98 * D, lambda X, Y: Y, edge=5); g.fill([(450, 800), (740, 800), (742, 826), (448, 826)], .8 * D, lambda X, Y: X, edge=5); put(g, foodbowl(1, .62 + .16 * (n % 3)), 595, 790, h=104, lit=.55 + .5 * D)
    opening(e, P, inside)
    for i in range(7): y0 = 830 + 66 * i; x0, x1 = 372 - 34 * i - 6, 848 + 14 * i; e.fill([(x0, y0), (x1, y0), (x1 + 12, y0 + 33), (x0 - 30, y0 + 33)], .96 * D, lambda X, Y: Y, edge=5); e.fill([(x0 - 30, y0 + 33), (x1 + 12, y0 + 33), (x1 + 12, y0 + 66), (x0 - 30, y0 + 66)], .46 * D, lambda X, Y: Y, edge=5)
    label('Mary', 170, 500, 70, on('mary', .9, -.2), side='c', ar='مريم')
def bowlroom(e):
    room(e, .46, 1090, win=(640, 800, 230, 215), day=.55, seed=267, bricks=True, t=f.t, beam=False, view=lambda g: (hills_(g, 830, ((500, 960, 150), (610, 985, 200), (760, 965, 170), (850, 1000, 210)), .46)))
    e.fill([(-9, 1090), (W + 9, 1090), (W + 9, 1140), (-9, 1140)], .70, lambda X, Y: Y, edge=6); e.fill([(-9, 1140), (W + 9, 1140), (W + 9, 1200), (-9, 1200)], .36, lambda X, Y: Y, edge=6); put(e, foodbowl(1), 270, 1120, h=170, lit=.8)
@pic(push=(1.03, 1, 540, 900))
def _(e, u): bowlroom(e)
@pic(push=(1.08, 1, 540, 900))
def _(e, u):
    def dawn(e):
        k = .42 + .58 * e_(max(0., since('answer', -.9)) / 5.); V = View(0, 6., 0, 0, 780, 1200); heaven(e, V, .92 * k, f.t, .4, seed=269); h = lambda X, Z: 60 * step(100, 280, Z) * ridges(X, Z, 150, 6, .5, 53) + .3 * fbm(X, Z, 26.); land(e, V, h, sun=SUN, far=2200, haze=1500, tone=(.12 * k, .98 * k)); town(e, V, 16, (-26, 26), (40, 80), lit=k, seed=35, hgt=h, open_=0., h=(2.8, 4.2)); r = np.random.default_rng(9)
        [stand(e, V, h, tree(i % 5, 1., 800, 620), x, z, r.uniform(3.6, 4.6), lit=k, edge=3, sh=.35) for i, (x, z) in enumerate(((-13, 38), (12, 36), (-4, 31), (15, 27), (-11, 25), (4.6, 23), (-5.4, 18.5), (8.6, 17.5)))]
    turn(e, 'answer', lambda e: prayroom(e, breath(u)), dawn, 1.4, -.9); s_ = on('john', .8, -.5); s_ > .02 and (e.fill([(372, 462 - 30 * (1 - s_)), (706, 450 - 30 * (1 - s_)), (714, 690 - 30 * (1 - s_)), (380, 700 - 30 * (1 - s_))], .08, soft=16), e.fill([(364, 446 - 30 * (1 - s_)), (700, 434 - 30 * (1 - s_)), (708, 672 - 30 * (1 - s_)), (372, 684 - 30 * (1 - s_))], 1.0, lambda X, Y: Y, edge=5)); label('John', 536, 544, 92, on('john', .8, -.2), side='c', ar='يحيى')
@pic(push=(1, 1.03, 540, 850))
def _(e, u):  # bare earth, then a whole valley that grows
    k = max(0., since('easy', -.9)); g = min(1., k / 5.); V = View(0, 7.5, 0, 0, 620, 1150); heaven(e, V, .60 + .34 * g, f.t, .4, seed=268); h = lambda X, Z: .5 * fbm(X, Z, 40.) + 46 * step(120, 330, Z) * ridges(X, Z, 190, 6, .5, 41); land(e, V, h, sun=SUN, far=2200, haze=1500, tone=(.14, .96)); r = np.random.default_rng(21)
    T = sorted(((z + r.uniform(-1.2, 1.2), x + r.uniform(-1.6, 1.6)) for z in np.linspace(17, 92, 12) for x in np.linspace(-.5, .5, 6) * (8 + .62 * z)), reverse=True)
    for i, (z, x) in enumerate(T): a = (z - 16) / 26. + .5 * ((i * .618) % 1); q = e_((k - a) / 1.7); q > .03 and stand(e, V, h, tree(i % 5, 1., 800, 620), x, z, r.uniform(3.4, 4.8) * q, lit=1., edge=3 if z < 34 else 2, sh=.4)
@pic(push=(1, 1.03, 540, 850))
def _(e, u):  # three days and three nights go by over the town
    d = min(2.98, u / 7.6 * 3 + .02); q = d % 1; day = float(np.clip(1.25 * math.sin(math.pi * min(1., q / .60)), 0, 1)) if q < .60 else 0.; V = View(0, 6.5, 0, 0, 640, 1200); heaven(e, V, .10 + .82 * day, f.t * 2., .4, seed=264, stars=1. - min(1., day * 3)); h = lambda X, Z: 54 * step(110, 300, Z) * ridges(X, Z, 170, 6, .5, 47) + .2 * fbm(X, Z, 24.); land(e, V, h, sun=(-.9 + 1.8 * min(1., q / .6), .42, -.3), far=2200, haze=1500, tone=(.05 + .06 * day, .30 + .66 * day)); town(e, V, 30, (-26, 26), (17, 74), lit=.30 + .70 * day, seed=33, hgt=h, lamp=.95 * (1. - min(1., day * 3)), open_=0., h=(2.8, 4.2)); r = np.random.default_rng(6)
    [stand(e, V, h, tree(i % 5, 1., 800, 620), x, z, 4., lit=.26 + .70 * day, edge=3, sh=.3) for i, (x, z) in enumerate(((-9.5, 24), (10.5, 27), (-3.4, 15.5), (6.8, 14)))]
@pic(push=(1, 1.06, 540, 850))
def _(e, u):
    k = on('comes', 1.8, -.8); lampwall(e, 560, 820, 300 + 700 * k, .06 + .30 * k, .25 + .4 * k, 12)
    def yard(g):
        V = View(0, 1.6, .2 * u, 0, 800, 1100); heaven(g, V, .96, f.t, .4, seed=265); flat(g, V, tone=(.24, 1.03)); quad(g, V, [(-9, 14, 0), (9, 14, 0), (9, 14, 2.6), (-9, 14, 2.6)], .92, lambda X, Y: Y + 4 * np.sin(X / 60), 5); [stand(g, V, lambda X, Z: X * 0., tree(i, 1.), x, z, 3.4, lit=1.) for i, (x, z) in enumerate(((-2.6, 12.4), (2.4, 11.2)))]; b = max(0., since('sign', -.4)); X0, Y0, s = V.xy(0, 14, 2.6)
        for i in range(9): t = max(0., b - .12 * i); x = X0 - 190 + 46 * i; put(g, bird_(), x + (-1) ** i * 90 * t + 30 * t, Y0 + 2 - 190 * t ** 1.3, h=44 + 14 * t, flip=i % 2 == 0, rot=-18 * min(1, t) * (1 if i % 2 else -1), lit=.8, sh=0, edge=3)
    door_(e, 560, 1300, 520, 860, k, yard, .30 + .6 * k); m = np.clip((yy - 1300) / 40, 0, 1) * k; c = 560 - (yy - 1300) * .5; w = 250 + (yy - 1300) * .35; S_ = np.clip((w - np.abs(xx - c)) / 26, 0, 1) * m; e.t = np.clip(e.t + .22 * S_, 0, 1.03).astype(np.float32)
@pic(push=(1, 1.07, 540, 950))
def _(e, u):
    b = breath(max(0., u - 2.0), 1.1) if 2.0 < u < 3.6 else 0.; lampwall(e, 640, 1100, 480, .12, 1., 7); D = [(230, 760), (230, 330), (560, 330), (560, 760)]; e.fill([(190, 800), (190, 290), (600, 290), (600, 800)], .34, lambda X, Y: X, edge=6); opening(e, D, lambda g: heaven(g, None, .08, f.t, .3, stars=1., seed=266)); e.fill([(150, 1190), (980, 1190), (1000, 1230), (130, 1230)], .84, lambda X, Y: Y, edge=6); e.fill([(130, 1230), (1000, 1230), (990, 1306), (140, 1306)], .40, lambda X, Y: Y, edge=6); lamps_(e, 1202, b, ((210, 130), (430, 160), (720, 140)))
finish()
