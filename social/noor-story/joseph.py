from storyplaces import *
begin('joseph', ['The shirt that came', 'home three times'], ("Read it in the Qur'an, chapter 12", 'اقرأها في سورة يوسف'))
h0 = lambda X, Z: dunes(X, Z, 5, 70, 2) * step(16, 60, Z)
def line_(e, y, t, p, h=620, x=540, k=1., seed=0, lit=1.):  # a shirt on a rope, the wind in it
    a = 3.5 * math.sin(t * 1.3) + 1.8 * math.sin(t * 2.9); q = h / p.h; e.line([(-9, y - 330), (x - 330 * q, y - 6)], 5); e.line([(W + 9, y - 330), (x + 330 * q, y - 6)], 5); r = math.radians(a); put(e, p, x - h / 2 * math.sin(r), y - 60 * q + h / 2 * math.cos(r), h=h, rot=a, mid=True, lit=lit, sh=0); R = lambda X, Y: (x + X * q * math.cos(r) - Y * q * math.sin(r), y + X * q * math.sin(r) + Y * q * math.cos(r)); e.fill([R(-340, -6), R(-268, 176 - 60 + 90), R(-268, 206 - 60 + 82), R(-340, 8)], .3) if 0 else [e.fill([R(s * 345, -9), R(s * 116, -5), R(s * 116, 9), R(s * 345, 7)], .34, edge=3) for s in (-1, 1)]
@pic(push=(1.05, 1, 540, 800))
def _(e, u): V = View(0, 1.7, 0, 0, 1120); heaven(e, V, 1., f.t, .5, seed=3); land(e, V, h0, sun=(-.7, .4, -.2), far=3000, haze=2500, tone=(.18, 1.)); stones(e, V, h0, 40); line_(e, 380, f.t, shirt(), 700)
@pic(push=(1, 1.05, 540, 900))
def _(e, u):
    def out(g): V = View(0, 1.6, 0, 0, 760); heaven(g, V, .12, f.t, .4, stars=1., moon=(700, 330), seed=5); land(g, V, h0, sun=(.5, .4, .3), far=2500, haze=2500, tone=(.03, .40), grain=0)
    tentin(e, f.t, .15, (230, 1080, 330, .95), gap=(700, 960, .9), view=out); [put(e, stick(), 560 + 34 * i + 9 * math.sin(i * 3), 1296 + 8 * (i % 3), h=620 - 24 * (i % 4), rot=-9 + 4.2 * i * .8, lit=.8, sh=.2) for i in range(10)]; lampdish(e, 170, 1330, 80, 1., f.t); k = on('blood', 1.3, -.8); lay(e, shirt(0, 10), 470, 1342, 440, -78, .26, 1.) if k > .02 else None
@pic(push=(1, 1.14, 540, 760))
def _(e, u):
    boards(e, .34, (500, 700, 560)); x = 330 + 300 * min(1, u / 8); put(e, shirt(0, 10), 540, 760, h=1080, rot=5, mid=True, lit=1.); g = np.exp(-((xx - x) ** 2 + (yy - 700) ** 2) / (2 * 430 ** 2)); e.t = (e.t * (.42 + .75 * g)).astype(np.float32); e.w = np.maximum(e.w, .6 * g)
@pic(push=(1, 1.12, 540, 560))
def _(e, u): wellup(e, 250, 540, 620, .95, f.t)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    G = lambda X, Z: X * 0.
    def A(e): V = View(0, 1.7, .5 * u, 0, 740, 1350); s = on('locks', 1.); hall(e, V, 11, 22, 6.5, 'stone', 5, .72 - .34 * s, door=(0, 2.4 * (1 - .96 * s), 4.4), t=f.t, floor=.72); [put(e, prop('lantern'), x, 1290, h=260, lit=1.) for x in (170, 920)]
    def B2(e): k = on('rips', .8, -.1); room(e, .44, 1330, lamp=(200, 700, 640, 1.05), t=f.t, seed=14); put(e, shirt(max(1, round(10 * k)) if k > .02 else 0, 0, True), 560 + 120 * math.sin(min(1.57, u * .2)) - 40 * k, 760, h=1000, rot=-13 + 6 * k + 1.5 * math.sin(f.t * 3), mid=True, lit=1., sh=.4)
    turn(e, 'grabs', A, B2, .9, -.6)
@pic(push=(1, 1.10, 540, 800))
def _(e, u):
    k = on('back', 1.4, -1.6); w = max(.04, abs(math.cos(math.pi * k))); room(e, .60, 1330, win=(170, 520, 120, 210), day=.95, seed=20, beam=False); e.fill([(80, 296), (1000, 290), (1000, 312), (80, 318)], .3, edge=4); p = shirt(10, 0, True) if k > .5 else shirt(); s = 1000 / p.h; L = p.at(540, 800, s, 0, False); M = np.array([[w, 0], [0, 1]])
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
    def B2(e): k = on('sight', 1.6, -.6); tentin(e, f.t, .75 * (1 - k) + .04, None, gap=(700, 1040, .8), y=1290); put(e, prop('cushion'), 330, 1370, h=200, lit=1 - .8 * k); put(e, stick(), 520, 1350, h=640, rot=12, lit=1 - .8 * k)
    turn(e, 'father', A, B2, 1.4, -.4)
@pic(push=(1, 1.06, 540, 900))
def _(e, u):
    def A(e): room(e, .60, 1180, win=(800, 560, 150, 240), day=.95, seed=23); [put(e, bag(False), 150 + 176 * (i % 5) + 60 * (i // 5), 1270 + 120 * (i // 5), h=230, lit=1., rot=8 * math.sin(i * 2.2)) for i in range(10)]
    def B2(e): boards(e, .60, (220, 420, 800)); put(e, shirt(), 540, 800, h=1060, rot=-3, mid=True, lit=1.04); e.w = np.maximum(e.w, .35 * np.exp(-((xx - 540) ** 2 + (yy - 760) ** 2) / (2 * 520 ** 2)))
    turn(e, 'shirt', A, B2, 1.2, -.8)
@pic(push=(1, 1.04, 540, 850))
def _(e, u):
    k = on('see', 2.0, -.6)
    def A(e):
        V = View(0, 5, 0, 0, 700); heaven(e, V, .9, f.t, .6, seed=9); H_ = lambda X, Z: dunes(X, Z, 8, 70, 4); land(e, V, H_, sun=(-.6, .3, .2), far=5000, haze=4000, tone=(.10, 1.)); [stand(e, V, H_, prop('camel'), 9 - 2.2 * u * .5 - 3.6 * i, 23 + 1.0 * i, 2.7, up=.05 * math.sin(f.t * 3 + i), lit=.6, sh=.3) for i in range(4, -1, -1)]
        for i in range(9): q = (f.t * .16 + i * .37) % 1; x = -200 + 1500 * q; y = 760 + 60 * i; e.line([(x + 26 * j, y + 16 * math.sin(j * .5 + i + f.t)) for j in range(13)], 3, int(120 * math.sin(math.pi * q)))
    def B2(e): tentin(e, f.t, .10 + .9 * k, None, gap=(660, 1080, .15 + .95 * k)); put(e, prop('cushion'), 250, 1370, h=200, lit=.3 + .7 * k); lay(e, shirt(), 560, 1340, 430, 70, .26, .45 + .6 * k)
    turn(e, 'touched', A, B2, 1.4, -1.)
@pic(push=(1, 1.06, 540, 760))
def _(e, u):
    k = on('light', 2.5, -1.5); V = View(0, 1.7, 0, 0, 1120); heaven(e, V, .35 + .6 * k, f.t, .6, seed=12, sun=(760, 950 - 120 * k)); land(e, V, h0, sun=(.5, .3, .6), far=3000, haze=2500, tone=(.10, 1.)); stones(e, V, h0, 40); line_(e, 380, f.t, shirt(), 700, lit=.9)
finish()
