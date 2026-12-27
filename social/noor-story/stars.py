from storyplaces import *
begin('stars', ['He waited', 'for the sunset'], ("Read it in the Qur'an, 6:75 to 79", 'اقرأها في سورة الأنعام'), verse={5: dict(part='aaqib-006079', a=0.00, b=16.34, t=[0.0, 3.78, 8.41, 10.45], ar='0-2 3-6 7-8 9-12', en=['Indeed, I have turned my face toward He who', 'created the heavens and the earth, inclining', 'toward truth, and I am not of those who', 'associate others with Allah.”'], ref="Qur'an 6:79")})
Y0 = 930
_r = np.random.default_rng(12); HOLES = [(_r.uniform(0, W), _r.uniform(30, Y0 - 40), _r.uniform(2., 4.6), _r.uniform(0, 6)) for _ in range(150)]
def sky_(e, glow=0., k=1., t=0.):  # a black sheet of paper pricked with holes, a lamp behind it; glow: the day comes
    e.t = (.075 + .015 * NZ + .70 * glow * np.clip(.45 + yy / 1500, 0, 1)).astype(np.float32); e.v = (yy + 4 * np.sin(xx / 210 + yy / 160) + 2.4 * NZ).astype(np.float32); q = max(0., 1 - 1.8 * glow) * k
    if q > .02: [e.fill(arc(x, y, r, r, 0, 6.283, 10), .10 + .92 * q * (.75 + .25 * math.sin(t * 2.2 + p)), edge=0) for x, y, r, p in HOLES]
def glowat(e, x, y, r, k, w=.9): g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * k; e.t = np.clip(e.t + .42 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, w * g).astype(np.float32)
def star(e, x, y, k=1.): glowat(e, x, y, 46, .9 * k); e.fill(arc(x, y, 13, 13, 0, 6.283, 24), 1.03, edge=0)
def moon_(e, x, y, r=128, lit=1.):  # the full moon of an old glass plate
    d = np.hypot(xx - x, yy - y); m = d < r; q = np.random.default_rng(4); e.t = np.clip(e.t + .22 * np.exp(-((d - r).clip(0) / 120)) * lit * (e.t < .5), 0, 1.03).astype(np.float32); e.fill(arc(x, y, r, r, 0, 6.283, 70), lambda X, Y: np.clip((.86 - .16 * np.clip((X - x) / r, -1, 1)) * lit, 0, 1), lambda X, Y: Y + .4 * X, edge=4)
    for a, b, s in ((-.35, -.3, .34), (.1, -.45, .24), (.30, .05, .30), (-.2, .25, .26)): e.fill([(x + r * a + r * s * (1 + .16 * math.sin(3 * t + a * 9)) * math.cos(t), y + r * b + r * s * .8 * (1 + .16 * math.sin(4 * t)) * math.sin(t)) for t in np.linspace(0, 6.283, 40)], .60 * lit, lambda X, Y: Y + .4 * X, edge=0, soft=7)
    for i in range(16): a, u = i * 2.4, (i / 16) ** .5 * .86; e.line(arc(x + r * u * math.cos(a), y + r * u * math.sin(a), r * q.uniform(.03, .09), r * q.uniform(.03, .08), 0, 6.283, 18), 3, 170)
def brass(e, x, y, r=150, k=1.):  # a disc of beaten brass
    e.fill(arc(x, y, r, r, 0, 6.283, 80), 1.0, lambda X, Y: np.hypot(X - x, Y - y) * 1.0 + 3 * np.sin(np.arctan2(Y - y, X - x) * 14), edge=5); e.fill(arc(x, y, r * .86, r * .86, 0, 6.283, 80), 1.03, lambda X, Y: np.hypot(X - x, Y - y) + 5 * np.sin(np.arctan2(Y - y, X - x) * 11 + 1), edge=2); e.w = np.maximum(e.w, np.clip((r + 1 - np.hypot(xx - x, yy - y)) / 3, 0, 1) * .95 * k).astype(np.float32)
TOWN = [(60, 1130, 230, 150, 0), (330, 1100, 190, 130, 1), (560, 1140, 250, 170, 2), (850, 1096, 210, 140, 3), (1010, 1180, 240, 170, 4), (200, 1260, 300, 190, 5), (520, 1290, 270, 170, 6), (800, 1280, 260, 180, 7)]
def below(e, L=0., sx=540, mats=1.):  # everything under the line: the dark ground and the flat roofs of a town; L: daylight, sx: where the sun stands
    m = yy > Y0; e.t[m] = (.10 + .60 * L + .02 * NZ)[m]; e.v[m] = (yy + 3 * np.sin(xx / 120))[m]; e.o[m] = 0; e.w[m] = .28 * L; e.fill([(-9, Y0 - 3), (W + 9, Y0 - 3), (W + 9, Y0 + 4), (-9, Y0 + 4)], 1.03, edge=0)
    for x, y, w, h, i in TOWN:
        d = np.clip((x - sx) / 540, -1.2, 1.2); L > .05 and e.fill([(x - w / 2, y), (x + w / 2, y), (x + w / 2 + d * 190, y + 66), (x - w / 2 + d * 190, y + 66)], .10 + .2 * (1 - L), soft=4)
    for x, y, w, h, i in TOWN:
        a, b = x - w / 2, x + w / 2; f_ = .22 + L * (.56 + .22 * np.clip((sx - x) / 540, -1, 1) * (1 if i % 2 else .8)); e.fill([(a, y), (a, y - h * .62), (b, y - h * .62), (b, y)], f_, lambda X, Y: Y + .05 * X, edge=5); e.fill([(a, y - h * .62), (a + 30, y - h), (b + 30 - 14, y - h), (b, y - h * .62)], .46 + .54 * L, lambda X, Y: X * .5 + Y, edge=5); e.fill([(b, y), (b, y - h * .62), (b + 16, y - h), (b + 16, y - h * .34)], .08 + .30 * L + .34 * L * np.clip((sx - x) / 540, 0, 1), lambda X, Y: X, edge=4)
        mats and e.fill([(x - 48, y - h * .69), (x - 36, y - h * .90), (x + 46, y - h * .90), (x + 34, y - h * .69)], .70 + .25 * L, lambda X, Y: X + 5 * np.sign(np.sin(Y / 4.)), edge=3); e.fill([(x - w * .30, y - h * .16), (x - w * .30, y - h * .46), (x - w * .14, y - h * .46), (x - w * .14, y - h * .16)], .04, edge=3)
@pic(push=(1.05, 1, 460, 800))
def _(e, u): sky_(e, 0, e_(u / 1.6), f.t); below(e)
@pic(push=(1, 1.04, 540, 700))
def _(e, u): k = e_(u / 1.4); sky_(e, 0, 1, f.t); star(e, 610, 470, k); below(e)
@pic(push=(1.04, 1.12, 660, 900))
def _(e, u):
    g = since('sinks', -1.8); q = min(1., max(0., (u + .5) / max(.6, at('gone', .5) - (f.t - u)))); y = 470 + (Y0 + 10 - 470) * (q ** 1.3); sky_(e, 0, 1, f.t); x = 610 + 80 * q; y < Y0 + 8 and star(e, x, y, 1.); below(e)
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    a = e_(u / 2.2); b = since('goes', -.9) / 2.2; b = e_(b) if b > 0 else 0.; y = 1080 - 560 * a + 600 * b; x = 380 + 90 * b; sky_(e, 0, 1 - .5 * a * (1 - b), f.t); moon_(e, x, y); below(e, .10 * a * (1 - b), x)
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    b = since('evening', -1.6) / 2.6; b = min(1., max(0., b)); a = e_(u / 2.); T = f.t - u; q = min(1., max(0., (u - 1.8) / max(1., at('evening', -1.6) - T - 1.8))); x = 130 + 740 * q + 90 * b; y = 1120 - 330 * a - 330 * math.sin(math.pi * .5 * min(1., q * 1.7)) * (1 if q < .6 else 1) + 780 * b ** 1.3; g = a * (1 - .92 * b); sky_(e, g, 1, f.t); glowat(e, x, y, 330, .75 * max(.25, 1 - .6 * b) * a, .5); brass(e, x, y); below(e, g, x)
@pic(push=(1, 1.02, 540, 900))
def _(e, u): sky_(e, 0, 1, f.t); below(e)
def trails(e, u, y0=1100, dots=0., span=.5, seed=3):  # the real sky, open all night: every star draws its circle
    r = np.random.default_rng(seed); px, py = 560, 470; s = max(.05, dots)
    for i in range(120):
        R = 40 + 1150 * ((i + .5) / 120) ** .8; a = i * 2.4 + .05 * u; q = np.linspace(a, a + span * (1 if not dots else .02), 26 if not dots else 4); P = np.column_stack([px + R * np.cos(q), py + R * np.sin(q)]); P = P[P[:, 1] < y0]; b = .55 + .45 * r.uniform(); w = 1.2 + 2.2 * r.uniform() * b
        if len(P) > 2 and (P[:, 0].max() > -20 and P[:, 0].min() < W + 20 and P[:, 1].max() > -20): n = np.column_stack([np.cos(q[:len(P)]), np.sin(q[:len(P)])]) * w; e.fill(np.vstack([P + n, (P - n)[::-1]]), b, edge=0)
def plain(e, u, day=.05):
    q = lambda X, Z: 60 * step(130, 340, Z) * ridges(X, Z, 170, 6, .5, 13); V = View(0, 1.8, 0, 0, 1080, 1250); heaven(e, V, day, u, 0., seed=151); e.t = (e.t * .7).astype(np.float32); trails(e, u, 1090, 0, min(.9, .10 + .10 * u)); land(e, V, q, sun=(-.6, .3, -.2), far=3000, haze=9000, tone=(.03, .30))
@pic(push=(1, 1.05, 540, 700))
def _(e, u):
    k = e_((u - .5) / 1.8); plain(e, u + 1.)
    if k < 1:
        g = E(1.); sky_(g, 0, 1, f.t); below(g); b = int(Hh * (1 - k)); [getattr(e, a).__setitem__(np.s_[:b], getattr(g, a)[Hh - b:]) for a in ('t', 'v', 'o', 'w')]; e.fill([(-9, b - 44), (W + 9, b - 44), (W + 9, b), (-9, b)], .55, lambda X, Y: Y, edge=6); e.fill([(-9, b), (W + 9, b), (W + 9, b + 26), (-9, b + 26)], .04, soft=9)
@pic(push=(1, 1.05, 540, 800))
def _(e, u):
    boards(e, .60, (260, 420, 820)); a, b, c = on('star', .7, -.3), on('moon', .7, -.3), on('sun', .7, -.3); t = on('line', 1.4, -.3)
    a > .01 and (e.fill(arc(236, 640 + 40 * (1 - a) + 12, 66, 60, 0, 6.283, 30), .12, soft=8), e.fill([(160, 574 + 40 * (1 - a)), (300, 566 + 40 * (1 - a)), (308, 704 + 40 * (1 - a)), (168, 712 + 40 * (1 - a))], .09, lambda X, Y: Y, edge=4), star(e, 236, 640 + 40 * (1 - a), .8))
    if b > .01: y = 640 + 40 * (1 - b); e.fill(arc(500, y + 16, 122, 118, 0, 6.283, 40), .12, soft=9); moon_(e, 490, y, 112, .92)
    if c > .01: y = 640 + 40 * (1 - c); e.fill(arc(822, y + 18, 164, 160, 0, 6.283, 40), .12, soft=10); brass(e, 810, y, 150, .8)
    if t > .01: x = np.linspace(-20, -20 + (W + 60) * t, 60); P = np.column_stack([x, 1040 + 26 * np.sin(x / 170) + 8 * np.sin(x / 61)]); e.line([(p + 4, q + 9) for p, q in P], 9, 130); e.fill(np.vstack([P + (0, -5), (P + (0, 5))[::-1]]), 1.03, lambda X, Y: X * 1.2 + Y, edge=3)
@pic(push=(1, 1.03, 540, 800))
def _(e, u):
    e.t = (.075 + .015 * NZ).astype(np.float32); e.v = (yy + 4 * np.sin(xx / 210 + yy / 160) + 2.4 * NZ).astype(np.float32); r = np.random.default_rng(5); px, py = 560, 300; t = .16 * u
    for i in range(170):
        R = 60 + 1000 * ((i + .5) / 170) ** .75; a = i * 2.4 + t; x, y = px + R * math.cos(a), py + R * math.sin(a); s = 2.2 + 3.4 * r.uniform()
        if y < Y0 and -9 < x < W + 9: k = min(1., (Y0 - y) / 26); e.fill(arc(x, y, s, s, 0, 6.283, 10), .10 + .92 * k, edge=0); (Y0 - y) < 60 and glowat(e, x, Y0, 26, .6 * (1 - (Y0 - y) / 60), .8)
    m = yy > Y0; e.t[m] = .05; e.fill([(-9, Y0 - 3), (W + 9, Y0 - 3), (W + 9, Y0 + 4), (-9, Y0 + 4)], 1.03, edge=0)
finish()
