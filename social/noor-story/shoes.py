from storyplaces import *
begin('shoes', ['Take off', 'your shoes'], ("Read it in the Qur'an, 20:9 to 14", 'اقرأها في سورة طه'), verse={4: dict(part='020014', a=0, b=15.1, ar='0-2 3-6 7-10', en=['Indeed, I am Allah. There is no deity', 'except Me, so worship Me and establish', 'prayer for My remembrance.'], ref="Qur'an 20:14")})
FX, FZ = 1.6, 190
def valley(e, u, day=.05, fire_=1., up=1.9, hz=820, z=0., far_=1.):  # the desert at night; a point of fire at its far end
    q = lambda X, Z: .5 * fbm(X, Z, 26) * step(8, 26, Z) + (90 * step(16, 60, np.abs(X - 1) - .10 * (Z - 60)) * step(60, 200, Z) + 60 * step(260, 420, Z)) * ridges(X, Z, 150, 6, .5, 16); V = View(0, up, z, 0, hz, 1250); heaven(e, V, day, u, .25, seed=161, stars=.9); land(e, V, q, sun=(-.6, .30, -.3), far=3500, haze=9000, tone=(.03, .36)); x, y, s = V.xy(FX, FZ, 4.)
    if fire_: k = fire_ * (1 + .10 * math.sin(f.t * 9) + .06 * math.sin(f.t * 15)); r = np.hypot(xx - x, yy - y); e.t = np.clip(e.t + .8 * np.exp(-(r / 15) ** 2) * k + .20 * np.exp(-(r / 60) ** 2) * k, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, np.clip(1.0 * np.exp(-(r / 34) ** 2) * k + .35 * np.exp(-(r / 90) ** 2), 0, 1)).astype(np.float32); e.fill(curve([(x - 5, y + 7), (x - 4, y - 3), (x + 1, y - 12), (x + 5, y - 2), (x + 4, y + 7)], 20), 1.03, edge=0)
    return V, q
def ash(e, x, y, s): e.fill(arc(x, y, s, s * .27, 0, 6.283, 40), .12, lambda X, Y: Y + 3 * np.sin(X / 18), edge=4); r = np.random.default_rng(2); [e.fill(arc(x + s * 1.02 * math.cos(a), y + s * .28 * math.sin(a), s * .15, s * .10, 0, 6.283, 14), .30 + .12 * math.sin(a * 5), lambda X, Y: X * .5 + Y, edge=4) for a in np.linspace(0, 6.283, 13)[:-1]]; [e.line([(x + r.uniform(-.6, .1) * s, y + r.uniform(-.1, .1) * s), (x + r.uniform(0, .7) * s, y + r.uniform(-.12, .12) * s)], 9, 235) for _ in range(6)]
@pic(push=(1, 1.10, 560, 780))
def _(e, u): V, q = valley(e, f.t); ash(e, 330, 1240, 170); put(e, stick(), 780, 1270, h=560, rot=78, lit=.62, sh=.3)
PT = [(35.3, 27.6), (35.0, 28.05), (34.65, 28.35), (34.35, 28.45), (34.15, 28.4)]
def roads(e, k=1., lit=1.):
    P = chart(e, 33.1, 28.75, 200); C = np.array(curve([P(*q) for q in PT], 80, False)); n = int(79 * k); [e.line(C[i:i + 3], 7, 225) for i in range(0, max(0, n), 5)]; e.t = (e.t * lit).astype(np.float32); return P, C
@pic(push=(1, 1.06, 640, 780))
def _(e, u):
    def A(e):
        roads(e, min(1., u / 2.4), .62); g = np.clip(1.1 - np.hypot(xx - 540, yy - 900) / 1300, .3, 1); e.t = (e.t * g).astype(np.float32); w = .5 + .5 * math.sin(u * 1.9); a, b = 150 + 90 * w, 190 + 70 * w; e.fill([(W + 9, -9), (W + 9, a + b), (W - a, -9)], .10, soft=14); e.fill(curve([(W - a - 30, -30), (W - a * .5, 60 + 30 * w), (W - 40, a + b - 60), (W + 30, a + b + 40), (W + 60, -60)], 40), .52, lambda X, Y: X - Y, edge=5); put(e, prop('lantern', 1., False), 210, 1262, h=350, lit=.62, sh=.5)
    def B2(e): valley(e, f.t); ash(e, 330, 1240, 170)
    turn(e, 'far', A, B2, 1.6, -.6)
@pic(push=(1, 1.06, 560, 800))
def _(e, u):
    V, q = valley(e, f.t); ash(e, 250, 1240, 150); put(e, blanket(), 800, 1290, h=150, lit=.62, sh=.4); put(e, bag(), 640, 1236, h=150, lit=.5, sh=.4); put(e, prop('jar'), 930, 1190, h=170, lit=.5, sh=.4); n = int(2 + 26 * e_(u / 7.)); L = [(5.6 + .75 * i, .1 + (FX - .1) * (5.6 + .75 * i) / 60 + (.16 if i % 2 else -.16)) for i in range(n)]
    for z, x in L[::-1]: X, Y, s = V.xy(x, z, ground(q, x, z) + .01); [e.fill(arc(X, Y - o * s * 1.9 / z, max(1.6, a_ * s), max(1.3, b_ * s * 1.9 / z), 0, 6.283, 16), .02, edge=0) or (s > 60 and e.line(arc(X, Y - o * s * 1.9 / z + 1, a_ * s * 1.1, b_ * s * 2. / z, .2, 2.94, 12), 3, 0)) for o, a_, b_ in ((.24, .10, .17), (-.06, .08, .09))]
def night(e, tone=.34, k=0., seed=25):  # bare sand at night, from above; k: its ripples lie down in straight rows
    soil(e, tone, 0, 0, seed); e.t = (e.t * (1.0 - .35 * np.clip(np.hypot(xx - 540, yy - 800) / 1100, 0, 1))).astype(np.float32)
    if k > 0: e.v = (e.v * (1 - k) + (yy + 1.5 * NZ) * k).astype(np.float32); e.t = np.clip(e.t * (1 - k) + k * (tone * 1.05 + .11 * np.sin(yy / 132 * 6.283) ** 3), .02, 1).astype(np.float32)
@pic(push=(1.05, 1, 540, 700))
def _(e, u):
    night(e); s = since('shoes', -.4); n = 14 if s > 0 else int(3 + 11 * min(1., u / max(1., u - s))); steps_(e, curve([(330, 1330), (380, 1130), (470, 940), (560, 760), (600, 560)], 90, False), 1.05, n, dk=.06)
def pair_(e, x, y, h, lit=.8): put(e, oldsandals(), x, y, h=h, rot=-4, mid=True, lit=lit, sh=.8)
@pic(push=(1, 1.10, 540, 800))
def _(e, u):
    q = quiet()[0]; k = e_((f.t - q + 1.5) / 1.3); night(e)
    if k < 1: g = E(1.); night(g, .34); pair_(g, 540, 800, 620, 1.12); e.t = (e.t * k + g.t * (1 - k)).astype(np.float32); e.v = np.where(k > .5, e.v, g.v); e.o = (e.o * k + g.o * (1 - k)).astype(np.uint8)
@pic(push=(1, 1.04, 540, 800))
def _(e, u): night(e, .30, e_((u - .2) / 3.2))
@pic(push=(1.05, 1, 440, 760))
def _(e, u):
    P, C = roads(e); k = on('given', 3.6, -.3); N = np.array(curve([P(31.6, 31.4), P(31.25, 30.2), P(31.25, 29.2), P(30.85, 28.4), P(30.8, 27.6), P(31.2, 26.9), P(31.8, 26.4), P(32.6, 25.9)], 120, False)); n = np.gradient(N, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.maximum(1e-6, np.hypot(n[:, 0], n[:, 1]))[:, None] * 11; e.fill(np.vstack([N + n, (N - n)[::-1]]), .50, lambda X, Y: X * .8 + Y, edge=4)
    x, y = P(31.25, 29.85); e.fill([(x - 78, y), (x - 70, y - 86), (x + 70, y - 86), (x + 78, y)], .86, lambda X, Y: Y, edge=5); [e.fill([(x + d - 9, y - 6), (x + d - 9, y - 66), (x + d + 9, y - 66), (x + d + 9, y - 6)], .2 if d else .06, edge=3) for d in (-44, 0, 44)]; e.fill([(x - 86, y - 86), (x - 80, y - 108), (x + 80, y - 108), (x + 86, y - 86)], .7, edge=5); label('Egypt', P(32.05, 28.3)[0], P(32.05, 28.3)[1], 70, on('Egypt', .8, -.3), side='c', ar='مصر'); spot(e, *C[-1]); route(e, [tuple(C[-1]), P(33.5, 29.0), P(32.8, 29.9), P(32.0, 30.2), (x + 96, y - 30)], k, 11)
def rack(e, last=0., lit_=0.):  # tonight: a door, a lamp over it, a wooden rack full of shoes beside it
    room(e, .46, 1230, lamp=(790, 330, 620, 1.12), t=f.t, seed=162, bricks=True, floor=.46); e.fill([(610, 1236), (610, 470), (990, 470), (990, 1236)], .34, lambda X, Y: X, edge=6); e.fill([(646, 1236), (646, 508), (954, 508), (954, 1236)], .60, lambda X, Y: X + 4 * np.sin(Y / 80), edge=5); [e.fill([(680, b), (680, a), (920, a), (920, b)], .50, lambda X, Y: X + 4 * np.sin(Y / 80), edge=5) for a, b in ((548, 820), (870, 1190))]; e.fill(arc(690, 850, 13, 13, 0, 6.283, 20), .9, edge=4); e.fill([(660, 1232), (940, 1232), (930, 1240), (670, 1240)], 1.03, edge=0); e.w[1226:1300, 640:960] = np.maximum(e.w[1226:1300, 640:960], .8); e.t[1240:1300, 620:980] = np.minimum(1.03, e.t[1240:1300, 620:980] + .30)
    e.fill([(770, 330), (810, 330), (850, 392), (730, 392)], .22, edge=5); e.line([(790, 332), (790, 250)], 8); e.fill(arc(790, 396, 34, 24, 0, 3.1416, 20), 1.03, edge=3); g = np.exp(-((xx - 790) / 60) ** 2 - ((yy - 402) / 40) ** 2); e.w = np.maximum(e.w, g).astype(np.float32); e.t = np.clip(e.t + .5 * g, 0, 1.03).astype(np.float32)
    [e.fill([(x, 1262), (x, 640), (x + 24, 640), (x + 24, 1262)], .40, lambda X, Y: X, edge=5) for x in (30, 536)]
    for j, (y, S_) in enumerate(((830, ((boots(), 175, 176), (loafers(), 400, 92))), (1040, ((schoolshoes(), 190, 112), (tinyshoes(), 420, 92))), (1240, ((flat_(), 170, 74), (loafers(), 400, 90))))):
        for p, x, h in S_: put(e, p, x, y, h=h, lit=.98, sh=.4)
        e.fill([(24, y), (566, y), (566, y + 24), (24, y + 24)], .62, lambda X, Y: Y + 3 * np.sin(X / 50), edge=5)
    if last > .01: put(e, trainers(), 770, 1320 - 240 * (1 - last), h=112, lit=1.05)
    if lit_ > .01: e.fill([(800, 1216), (850, 1206), (862, 1240), (812, 1250)], .3 + .73 * lit_, edge=4); g = np.exp(-((xx - 830) ** 2 + (yy - 1226) ** 2) / (2 * 46 ** 2)) * lit_; e.t = np.clip(e.t + .3 * g, 0, 1.03).astype(np.float32); e.w = np.maximum(e.w, .5 * g).astype(np.float32)
@pic(push=(1, 1.05, 420, 950))
def _(e, u): rack(e)
@pic(push=(1.05, 1.12, 700, 1150))
def _(e, u): k = min(1., u / .9); rack(e, 1 - (1 - k) ** 3, k * (1 - on('day', .8, .1)))
finish()
