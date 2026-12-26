from storyplaces import *
begin('pot', ['The gold', 'nobody wanted'], ('Read it in Sahih al-Bukhari, 3472', 'اقرأها في صحيح البخاري ومسلم'))
G = lambda X, Z: X * 0.
def jar_(e, x, y, h, gold=1, green=0, rot=0., lit=1., sh=.55): p = goldjar(gold, green); put(e, p, x, y, h=h, rot=rot, lit=lit, sh=sh); g = np.exp(-((xx - x) / (h * .30)) ** 4 - ((yy - (y - h * .92)) / (h * .075)) ** 4) if gold else None; gold and setattr(e, 'w', np.maximum(e.w, .9 * lit * g).astype(np.float32))
def bench_(e, y=1130, tone=.60): e.fill([(-9, y), (W + 9, y), (W + 9, y + 170), (-9, y + 170)], tone, lambda X, Y: Y + 4 * np.sin(X / 90) + 3 * np.sin(X / 23), edge=6); e.fill([(-9, y + 170), (W + 9, y + 170), (W + 9, y + 220), (-9, y + 220)], tone * .5, lambda X, Y: Y, edge=5)
def field(e, V, day=.95, seed=101, tone=(.12, 1.)):  # ploughed land: long furrows, nothing on them
    h = lambda X, Z: .10 * np.sin(X * 3.6 + .3 * np.sin(Z / 5)) * step(60, 20, Z) + .5 * fbm(X, Z, 40) * step(20, 60, Z) + 46 * step(120, 330, Z) * ridges(X, Z, 170, 6, .5, 3); heaven(e, V, day, f.t, .45, seed=seed); land(e, V, h, sun=(-.7, .42, -.1), far=3000, haze=2000, tone=tone); return h
def pit(e, V, x, z, k=1., up=.35, jar=True):  # a hole in the field, the jar standing in it, the earth thrown up beside it
    X, Y, s = V.xy(x, z); r = np.random.default_rng(2); e.fill([(X + 1.0 * s * k * math.cos(a), Y + .30 * s * k * math.sin(a)) for a in np.linspace(0, 6.283, 40)], lambda X_, Y_: .10 + .18 * (Y_ < Y - .1 * s), lambda X_, Y_: Y_ * .6 + X_ * .3, edge=5)
    jar and sunk(e, Y + .22 * s * k, lambda: jar_(e, X, Y + (.9 - up) * s, 1.15 * s, sh=0))
    e.fill([(X + 1.02 * s * k * math.cos(a), Y + .31 * s * k * math.sin(a)) for a in np.linspace(.1, math.pi - .1, 24)] + [(X + (1.3 + .12 * math.sin(a * 9)) * s * k * math.cos(a), Y + .54 * s * k * math.sin(a)) for a in np.linspace(math.pi, 0, 24)], .82, lambda X_, Y_: Y_ + .3 * X_, edge=4); e.fill(curve([(X + 1.1 * s, Y + .2 * s), (X + 1.4 * s, Y - .35 * s), (X + 1.9 * s, Y - .62 * s), (X + 2.4 * s, Y - .3 * s), (X + 2.7 * s, Y + .2 * s), (X + 1.9 * s, Y + .34 * s)], 50), lambda X_, Y_: .62 + .25 * np.clip((X + 1.9 * s - X_) / s, -1, 1), lambda X_, Y_: Y_ + X_ * .35, edge=5)
@pic(push=(1, 1.05, 540, 950))
def _(e, u): room(e, .56, 1130, day=.9, seed=102, bricks=False, t=f.t); bench_(e); q = [(0, 540)] + [(.5 + 1.15 * i, (330, 760, 330, 760)[i]) for i in range(4)]; x = 540; [x := x + (b - x) * e_((u - a) / .75) for a, b in q[1:]]; v = sum(math.sin(math.pi * min(1, max(0, (u - a) / .75))) * (1 if b > 540 else -1) for a, b in q[1:]); jar_(e, x, 1255, 560, rot=-3.5 * v)
@pic(push=(1, 1.07, 540, 900))
def _(e, u):
    def A(e):
        oldmap(e); r = np.random.default_rng(3); L = [((180, 420), (520, 380)), ((520, 380), (880, 440)), ((180, 420), (150, 800)), ((520, 380), (560, 820)), ((880, 440), (930, 860)), ((150, 800), (560, 820)), ((560, 820), (930, 860)), ((150, 800), (190, 1160)), ((560, 820), (540, 1190)), ((930, 860), (880, 1170)), ((190, 1160), (540, 1190)), ((540, 1190), (880, 1170))]
        F_ = [(520, 380), (880, 440), (930, 860), (560, 820)]; k = on('land', 1., -.4); e.fill(F_, .97 - .25 * k, lambda X, Y: X * .9 + Y * .2, edge=0); [e.line([a, b], 5) for a, b in L]
        for c, d, t in (((230, 860), (520, 1110), 9), ((230, 480), (470, 760), 7)): [e.line([(c[0] + (d[0] - c[0]) * i / t, c[1]), (c[0] + (d[0] - c[0]) * i / t - 14, d[1])], 3, 130) for i in range(t + 1)]
        put(e, house(1), 690, 1140, h=170, lit=1.); [put(e, tree(i, 1.), x, y, h=130, lit=1.) for i, (x, y) in enumerate(((800, 1130), (330, 1090)))]; e.fill([(770 + (92 + 7 * math.sin(9 * a)) * math.cos(a), 1235 + (92 + 7 * math.sin(9 * a)) * math.sin(a)) for a in np.linspace(0, 6.283, 70)], .34, lambda X, Y: np.hypot(X - 770, Y - 1235), edge=5); e.fill(arc(770, 1235, 62, 62, 0, 6.283, 40), .5, lambda X, Y: X + Y, edge=4)
    def B2(e): V = View(0, 2.2, 0, 0, 640, 1250); field(e, V); pit(e, V, -.25, 5.2, up=.22 + .16 * on('gold', 2., -.6)); X, Y, s = V.xy(-1.55, 5.6); put(e, spade(), X, Y + .1 * s, h=1.5 * s, rot=-13, lit=1.)
    turn(e, 'found', A, B2, 1.3, -1.)
@pic(push=(1.12, 1, 480, 1050))
def _(e, u): V = View(0, 2.6, -.12 * u, 0, 600, 1250); field(e, V, .9); pit(e, V, -.25, 5.4, up=.55)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    q = lambda X, Z: .7 * fbm(X, Z, 24) * step(7, 20, Z) + 60 * step(120, 330, Z) * ridges(X, Z, 170, 6, .5, 3); V = cam(q, up=4.2, hz=560, f=1250); heaven(e, V, .85, f.t, .45, seed=103); land(e, V, q, sun=(-.7, .42, -.1), far=3000, haze=2000, tone=(.12, 1.)); stand(e, V, q, house(4), 5.4, 33, 5.2, lit=1.); stand(e, V, q, tree(2, 1.), 9., 36, 6, lit=.95); P = np.array(curve([(-.6, 3.4), (.4, 6), (-.3, 11), (1.6, 18), (3.2, 25), (4.6, 32)], 160, False)); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = [(np.interp(i * .72, d, P[:, 1]), np.interp(i * .72, d, P[:, 0]) + .17 * (1 if i % 2 else -1)) for i in range(int(min(d[-1] / .72, 3 + 7.5 * u)))]
    for z, x in sorted(L, reverse=True):
        if V.xy(x, z, ground(q, x, z))[1] > 1320: continue  # none where the words stand
        for c, a_, b_ in ((.12, .10, .19), (-.17, .085, .10)): X, Y, s = V.xy(x, z + c, ground(q, x, z) + .01); b2 = max(1.5, b_ * s * V.y / max(.5, z - V.z)); e.fill(arc(X, Y, max(1.6, a_ * s), b2, 0, 6.283, 18), .07, edge=0); s > 90 and e.line(arc(X, Y + 2, a_ * s * 1.12, b2 * 1.2, .1, 3.04, 14), 4, 0)
@pic(push=(1, 1.04, 540, 950))
def _(e, u):
    o = .25 * e_((u - .2) / .8) * (1 - on('everything', .5, -.2)); e.t[:] = .74; e.v = (yy + 7 * np.sin(xx / 60) + 4 * NZ).astype(np.float32); r = np.random.default_rng(6); e.t -= .10 * (NZ > .5)
    for i in range(9): x, y = r.uniform(0, 1000), r.uniform(120, 1000); [e.line(L_, 4, 150) for L_ in ([(x, y), (x + 110, y + 3)], [(x + 24, y + 36), (x + 130, y + 38)], [(x + 110, y + 3), (x + 110, y + 36)], [(x + 24, y), (x + 24, y + 36)])]
    e.fill([(300, 1200), (300, 330), (800, 330), (800, 1200)], .5, lambda X, Y: X, edge=6); e.fill([(350, 1200), (350, 385), (750, 385), (750, 1200)], .04, edge=5); a = 1.5 * o; q = 750 - 400 * math.cos(a); dy = 70 * math.sin(a); P = [(750, 1200), (750, 385), (q, 385 - dy), (q, 1200 + dy)]; e.fill(P, .44, lambda X, Y: X, edge=6); [e.fill([(750, y), (750, y + 34), (q, y + 34 + dy * (.6 if y > 800 else -.6)), (q, y + dy * (.6 if y > 800 else -.6))], .26, edge=4) for y in (520, 1010)]; e.fill(arc(q + 44, 800, 17, 20, 0, 6.283, 24), .9, edge=5)
    e.fill([(220, 1200), (880, 1200), (940, 1330), (160, 1330)], .84, lambda X, Y: Y + 3 * np.sin(X / 50), edge=6); e.fill([(160, 1330), (940, 1330), (940, 1376), (160, 1376)], .4, edge=5); e.t[1376:] = .6; s = on('land', .9, -.2); jar_(e, 420 - 60 * s, 1262 + 66 * s, 340)
@pic(push=(1, 1.02, 540, 850))
def _(e, u):
    k = e_(u / 8.); ox = 620 * k; room(e, .46, 1130, lamp=None, day=.8, t=f.t, seed=104, bricks=True); bench_(e, 1140, .58); S_ = lambda x: x + 520 - ox * 1.35
    for i, x in enumerate((-240, 60)): X = S_(x); [e.fill([(X - 90, 1190 - 34 * j), (X + 90 + 6 * (j % 2), 1190 - 34 * j), (X + 92, 1190 - 34 * j - 32), (X - 86, 1190 - 34 * j - 32)], .9 - .16 * ((i + j) % 2), lambda A, B: B, edge=4) for j in range(4 + 2 * i)]; [e.line([(X + q, 1192), (X + q, 1192 - 34 * (4 + 2 * i))], 9) for q in (-20,)]
    X = S_(330); r = np.random.default_rng(8)
    for s in (-1, 1): J = [(X + s * 14 + r.uniform(-9, 9), 900 + 32 * j) for j in range(9)]; e.fill([(X + s * 130, 905 + 8 * s), (X + s * 134, 1160), *J[::-1]], .97, lambda A, B: B, edge=5); [e.line([(X + s * 34, 950 + 34 * j), (X + s * 112, 950 + 34 * j)], 5, 150) for j in range(6)]
    X = S_(560); p = prop('key'); put(e, p, X, 1186, h=70, rot=0, lit=1.); jar_(e, S_(870), 1230, 480)
@pic(push=(1, 1.06, 620, 900))
def _(e, u): room(e, .44, 1130, lamp=(220, 480, 640, 1.05), t=f.t, seed=105, bricks=False, floor=.4); bench_(e); a = 2.2 * math.sin(f.t * .9) * math.exp(-.05 * u); put(e, prop('scale', 1., a), 690, 1262, h=700, lit=1.); jar_(e, 250, 1262, 380)
@pic(push=(1, 1.05, 540, 950))
def _(e, u):
    room(e, .50, 1130, lamp=(540, 460, 760, 1.05), t=f.t, seed=105, bricks=False, floor=.4); bench_(e); m = on('marry', 1.8, -.5); g = on('spend', 1., -.2); c = on('some', 1., -.4); jar_(e, 215, 1226, 400); [put(e, prop('cup'), 566 + s * (420 - 356 * m), 1284, h=126, lit=1.05) for s in (-1, 1) if s > 0 or m > .55]
    if g > .02: loaf(e, 900 + 260 * (1 - g), 1158, 104)
    if c > .02: put(e, foodbowl(0), 850, 1320 + 200 * (1 - c), h=124, lit=1.05); [e.fill(arc(820 + 22 * i, 1212 - 6 * (i % 2) + 200 * (1 - c), 22, 10, 0, 6.283, 18), 1., edge=2) for i in range(4)]; e.w = np.maximum(e.w, .8 * c * np.exp(-((xx - 852) / 70) ** 4 - ((yy - 1210) / 26) ** 4)).astype(np.float32)
@pic(push=(1, 1.06, 540, 950))
def _(e, u):
    V = View(0, 1.9, 0, 0, 720, 1250); field(e, V, .30, 106, (.03, .55)); r = np.random.default_rng(4); X, Y, s = V.xy(-1.2, 12.5); put(e, house(3), X, Y, h=4.4 * s, lit=.62, sh=.4); k = min(1, u / 1.6); hx, hy, hs = X, Y, 4.4 * s
    a, b = hx + .17 * hs, hy - .52 * hs; g = k * np.exp(-((xx - a) ** 2 + (yy - b) ** 2) / (2 * (.42 * hs) ** 2)); e.t = np.clip(e.t + .42 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, g).astype(np.float32); X, Y, s = V.xy(2.35, 6.6); cube(e, V, 1.7, 6.8, 5, 4, 2.7, 0, .5, 3, doors=False); quad(e, V, [(2.0, 6.79, 0), (2.9, 6.79, 0), (2.9, 6.79, 2.), (2.0, 6.79, 2.)], .22, lambda X, Y: X, 5); q = on('poor', 1., -.6); X, Y, s = V.xy(2.0, 5.9); put(e, foodbowl(1), X, Y, h=.42 * s * max(.05, q), lit=.95) if q > .02 else None
@pic(push=(1, 1.08, 560, 800))
def _(e, u):
    room(e, .42, 1500, lamp=(860, 700, 700, 1.05), t=f.t, seed=107, bricks=False); V = View(0, 2, 0, 0, 760, 1250); P = [(200, 1130), (200, 300), (860, 300), (860, 1130)]; e.fill([(150, 1130), (150, 250), (910, 250), (910, 1130)], .72, lambda X, Y: X, edge=6); opening(e, P, lambda g: field(g, V, .22 + .05 * u, 106, (.03, .5))); e.fill([(516, 300), (544, 300), (544, 1130), (516, 1130)], .7, lambda X, Y: X, edge=5); e.fill([(100, 1130), (960, 1130), (1000, 1230), (60, 1230)], .92, lambda X, Y: Y + 3 * np.sin(X / 60), edge=6); e.fill([(60, 1230), (1000, 1230), (1000, 1290), (60, 1290)], .5, lambda X, Y: Y, edge=5); jar_(e, 560, 1196, 560, gold=0, green=1, rot=.6 * math.sin(f.t * .9))
finish()
