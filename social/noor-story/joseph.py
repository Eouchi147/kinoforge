from storyplaces import *
begin('joseph', ['The shirt that came', 'home three times'], ("Read it in the Qur'an, chapter 12", 'اقرأها في سورة يوسف'))
h0 = lambda X, Z: dunes(X, Z, 5, 70, 2) * step(16, 60, Z)
def line_(e, y, t, p, h=620, x=540, k=1., seed=0, lit=1.):  # a shirt on a rope, the wind in it
    a = 3.5 * math.sin(t * 1.3) + 1.8 * math.sin(t * 2.9); q = h / p.h; e.line([(-9, y - 330), (x - 330 * q, y - 6)], 5); e.line([(W + 9, y - 330), (x + 330 * q, y - 6)], 5); r = math.radians(a); put(e, p, x - h / 2 * math.sin(r), y - 60 * q + h / 2 * math.cos(r), h=h, rot=a, mid=True, lit=lit, sh=0); R = lambda X, Y: (x + X * q * math.cos(r) - Y * q * math.sin(r), y + X * q * math.sin(r) + Y * q * math.cos(r)); e.fill([R(-340, -6), R(-268, 176 - 60 + 90), R(-268, 206 - 60 + 82), R(-340, 8)], .3) if 0 else [e.fill([R(s * 345, -9), R(s * 116, -5), R(s * 116, 9), R(s * 345, 7)], .34, edge=3) for s in (-1, 1)]
def home(e, day, stars=0., seed=0):  # where the family lives: a flock in front, their tents behind it, hills
    q = lambda X, Z: .3 * fbm(X, Z, 24) * step(6, 40, Z) + 70 * step(150, 400, Z) * ridges(X, Z, 160, 6, .5, 8); V = View(0, 2.6, .05 * f.t, 0, 740, 1300); heaven(e, V, day, f.t, .5, stars=stars, seed=33 + seed); land(e, V, q, sun=(.7, .45, -.2) if day > .5 else (.6, .3, .2), far=4000, haze=2600, tone=(.05 + .1 * day, .42 + .58 * day)); stones(e, V, q, 44, 8); r = np.random.default_rng(41); L = [(x, z, 3.3, 0) for x, z in ((-13, 44), (-6, 39), (2, 45), (9, 40), (16, 46))] + [(-7 + 14 * r.uniform(0, 1), 11 + 1.15 * i, .9, 1 + i) for i in range(15)]
    for x, z, m, i in sorted(L, key=lambda p: -p[1]): stand(e, V, q, tent() if not i else prop('sheep'), x + (.10 * math.sin(f.t * .6 + 2 * i) if i else 0), z, m, lit=.5 + .48 * day, edge=3 if not i else 2, sh=.4, flip=i % 3 == 0 and i > 0)
@pic(push=(1.05, 1, 540, 800))
def _(e, u): V = View(0, 1.7, 0, 0, 1120); heaven(e, V, 1., f.t, .5, seed=3); land(e, V, h0, sun=(-.7, .4, -.2), far=3000, haze=2500, tone=(.18, 1.)); stones(e, V, h0, 40); line_(e, 380, f.t, shirt(), 700)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    def A(e): V = View(0, 1.7, 0, 0, 1120); heaven(e, V, .45, f.t, .6, seed=3); land(e, V, h0, sun=(-.7, .4, -.2), far=3000, haze=2500, tone=(.10, .8)); stones(e, V, h0, 40); line_(e, 380, f.t, shirt(0, 10), 700, lit=.95)
    turn(e, 'bring', A, lambda e: home(e, .30, .8), 1.2, -.7)
@pic(push=(1, 1.14, 540, 760))
def _(e, u):
    boards(e, .34, (500, 700, 560)); x = 330 + 300 * min(1, u / 8); put(e, shirt(0, 10), 540, 760, h=1080, rot=5, mid=True, lit=1.); g = np.exp(-((xx - x) ** 2 + (yy - 700) ** 2) / (2 * 430 ** 2)); e.t = (e.t * (.42 + .75 * g)).astype(np.float32); e.w = np.maximum(e.w, .6 * g)
@pic(push=(1, 1.12, 540, 560))
def _(e, u):  # a dry well in the empty land, and far away the travellers who will find him
    V = View(0, 4, 0, 0, 470, 1300); heaven(e, V, .9, f.t, .5, seed=17); land(e, V, h0, sun=(-.6, .4, -.2), far=3000, haze=2500, tone=(.14, 1.)); stones(e, V, h0, 40, 5); [stand(e, V, h0, prop('camel'), -11 + 1.1 * u + 3.6 * i, 34 + .9 * i, 2.7, up=.05 * math.sin(f.t * 3 + i), lit=.7, sh=.3, edge=2) for i in range(5)]; welldown(e, 540, 940, 300, .42, .95, 0., f.t)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    G = lambda X, Z: X * 0.
    def A(e): V = View(0, 1.7, .5 * u, 0, 740, 1350); s = on('locks', 1.); hall(e, V, 11, 22, 6.5, 'stone', 5, .72 - .34 * s, door=(0, 2.4 * (1 - .96 * s), 4.4), t=f.t, floor=.72); [put(e, prop('lantern'), x, 1290, h=260, lit=1.) for x in (170, 920)]
    def B2(e): k = on('rips', .8, -.1); room(e, .44, 1330, lamp=(200, 700, 640, 1.05), t=f.t, seed=14); put(e, shirt(max(1, round(10 * k)) if k > .02 else 0, 0, True), 560 + 120 * math.sin(min(1.57, u * .2)) - 40 * k, 760, h=1000, rot=-13 + 6 * k + 1.5 * math.sin(f.t * 3), mid=True, lit=1., sh=.4)
    turn(e, 'grabs', A, B2, .9, -.6)
@pic(push=(1, 1.10, 540, 800))
def _(e, u):
    k = on('back', 1.4, -1.6); w = max(.04, abs(math.cos(math.pi * k))); room(e, .60, 1330, win=(170, 520, 120, 210), day=.95, seed=20, view=lambda g: yardview(170, 740, 80, 1., f.t)(g)); e.fill([(80, 296), (1000, 290), (1000, 312), (80, 318)], .3, edge=4); p = shirt(10, 0, True) if k > .5 else shirt(); s = 1000 / p.h; L = p.at(540, 800, s, 0, False); M = np.array([[w, 0], [0, 1]])
    for i, (P, tn, wd) in enumerate(L):
        P = [(np.asarray(q, float) - (540, 800)) @ M + (540, 800) for q in P]
        for q in P: e.line(q, max(1, round(wd)), int(255 * (1 - tn * .75))) if wd else e.fill(q, lambda X, Y, tn=tn: tn * (1.10 - .34 * np.clip((X - 180) / 720, 0, 1)), lambda X, Y: Y + .1 * X + 12 * np.sin(X / 60), edge=4)
    for x in (-200, 200): e.fill([(540 + x * w - 8, 296), (540 + x * w + 8, 296), (540 + x * w + 6, 400), (540 + x * w - 6, 400)], .25, edge=3)
@pic(push=(1, 1.05, 540, 850))
def _(e, u):
    G = lambda X, Z: X * 0.
    def A(e):
        V = View(0, 2.0, .3 * u, 0, 700, 1350); hall(e, V, 13, 26, 7, 'stone', 5, .85, door=(0, 2.6, 4.6), t=f.t, floor=.8); r = np.random.default_rng(3)
        for j in range(6, -1, -1):
            for sx in (-1, 1): x, y, s = V.xy(sx * 2.7, 5.4 + 2.7 * j); P = [(x - 1.45 * s, y)] + [(x + 1.45 * s * a, y - 1.5 * s * (1 - abs(a) ** 1.6)) for a in np.linspace(-1, 1, 21)] + [(x + 1.45 * s, y)]; e.fill(P, lambda X, Y, x=x, s=s: np.clip(.98 - .34 * (X - x + s) / (2 * s), .2, 1.03), lambda X, Y, x=x, s=s: Y + .5 * np.abs(X - x) + 3 * np.sin(X * 1.3 + Y), edge=4); q = np.s_[max(0, int(y - 1.5 * s)):int(y), max(0, int(x - 1.4 * s)):max(0, int(x + 1.4 * s))]; e.w[q] = np.maximum(e.w[q], .30); stand(e, V, G, bag(), sx * 1.0, 4.9 + 2.7 * j, .8, lit=.95)
    def B2(e): home(e, .85, seed=4); [dust(e, 200 + 230 * i + 40 * math.sin(f.t * .5 + i), 860 + 30 * (i % 2), 420, 200, .5, i) for i in range(4)]
    turn(e, 'father', A, B2, 1.4, -.4)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    def A(e): room(e, .60, 1180, win=(800, 560, 150, 240), day=.95, seed=23, view=lambda g: yardview(800, 860, 90, 1., f.t)(g), beam=False); [put(e, bag(False), 90 + 196 * (i % 6) - 70 * (i // 6 % 2) + 14 * math.sin(i * 5), 1215 + 78 * (i // 6), h=210, lit=1., rot=8 * math.sin(i * 2.2)) for i in range(17)]
    def B2(e): boards(e, .60, (220, 420, 800)); put(e, shirt(), 540, 800, h=1060, rot=-3, mid=True, lit=1.04); e.w = np.maximum(e.w, .35 * np.exp(-((xx - 540) ** 2 + (yy - 760) ** 2) / (2 * 520 ** 2)))
    turn(e, 'shirt', A, B2, 1.2, -.8)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    k = on('see', 2.0, -.6)
    def A(e):
        V = View(0, 5, 0, 0, 700); heaven(e, V, .9, f.t, .6, seed=9); H_ = lambda X, Z: dunes(X, Z, 8, 70, 4); land(e, V, H_, sun=(-.6, .3, .2), far=5000, haze=4000, tone=(.10, 1.)); [stand(e, V, H_, prop('camel'), 9 - 2.2 * u * .5 - 3.6 * i, 23 + 1.0 * i, 2.7, up=.05 * math.sin(f.t * 3 + i), lit=.6, sh=.3) for i in range(4, -1, -1)]
        for i in range(9): q = (f.t * .16 + i * .37) % 1; x = -200 + 1500 * q; y = 760 + 60 * i; e.line([(x + 26 * j, y + 16 * math.sin(j * .5 + i + f.t)) for j in range(13)], 3, int(120 * math.sin(math.pi * q)))
    def B2(e): home(e, .10 + .88 * k, 1 - k, 7)
    turn(e, 'touched', A, B2, 1.4, -1.)
@pic(push=(1, 1.06, 540, 760))
def _(e, u):
    k = on('light', 2.5, -1.5); V = View(0, 1.7, 0, 0, 1120); heaven(e, V, .35 + .6 * k, f.t, .6, seed=12); land(e, V, h0, sun=(.5, .3, .6), far=3000, haze=2500, tone=(.10, 1.)); stones(e, V, h0, 40); line_(e, 380, f.t, shirt(), 700, lit=.9)
finish()
