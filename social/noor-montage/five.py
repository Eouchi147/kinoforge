"""You Asked, the whole film: why five prayers a day? The four shots of film.py, then the river, the reward and the end card.
five.py out.mp4 [from] [to] | five.py still out.jpg sec...   Times come from the narrator's own words (time-five.json, made by five_time.py)."""
import sys, json, math, numpy as np, cv2
import film as F
from film import *
T = json.load(open(H / 'time-five.json')); g = T['on']; F.T, F.G = T, g
# shots, left to right on one long table: question, forget, five stops, the river, fifty, the reward, the end
XS = [540, 2040, 3540, 5040, 6540, 8040, 9540]
SKY = ('#EDBE92', '#7FB0C2', '#D9A94A', '#EE9A4A', '#37435C')

def fall(s, t0, side=1):  # this piece drops off the table at t0
    m0 = s.move
    def mv(q):
        a = m0(q) if m0 else (0, 0, 0, 1); u = max(0., q - t0); return a[0] + side * 160 * u, a[1] - 260 * u + 3600 * u * u, a[2] + side * 70 * u, a[3]
    s.move, s.until = mv, t0 + 1.1; return s
def shirt(w=560, h=640):  # a plain white shirt, cut from paper
    P = np.array([(.36, 0), (.42, .05), (.58, .05), (.64, 0), (.80, .06), (1, .40), (.84, .49), (.76, .37), (.76, 1), (.24, 1), (.24, .37), (.16, .49), (0, .40), (.20, .06)]) * (w, h) + 30; Q = []
    for a, b in zip(P, np.roll(P, -1, 0)):
        n = max(2, int(np.hypot(*(b - a)) / 9)); Q += [a + (b - a) * i / n + R.normal(0, 1.1, 2) for i in range(n)]
    Q = np.array(Q); a = poly(Q, w + 60, h + 60); c = Q.mean(0); o = poly(c + (Q - c) * 1.018, w + 60, h + 60); p = np.dstack([np.array(hx('#E9E3D2'), np.float32) * fibre(h + 60, w + 60)[..., None] * a[..., None] + np.array(WHITE, np.float32) * (1 - a[..., None]), np.maximum(a, o)]).astype(np.float32)
    for q in ([(.24, .37), (.27, .24)], [(.76, .37), (.73, .24)], [(.5, .06), (.5, 1)]): cv2.line(p, *[tuple(int(v) for v in np.array(k) * (w, h) + 30) for k in q], (*hx('#CFC6AE'), 1), 4, cv2.LINE_AA)
    return p
def splat(r, seed):  # a mark of mud
    q = np.random.default_rng(seed); n = 90; t = np.linspace(0, 2 * np.pi, n, endpoint=False); k = 1 + sum(q.uniform(.04, .16) * np.sin(t * m + q.uniform(0, 6)) for m in (2, 3, 5, 7)); s = int(3 * r); a = poly(np.column_stack([s / 2 + r * k * np.cos(t), s / 2 + r * k * np.sin(t)]), s, s)
    for _ in range(4): u, d = q.uniform(0, 6.28), r * q.uniform(1.15, 1.36); a = np.maximum(a, poly(np.column_stack([s / 2 + d * np.cos(u) + r * .11 * np.cos(t), s / 2 + d * np.sin(u) + r * .11 * np.sin(t)]), s, s))
    return np.dstack([np.array(hx('#6B4A2B'), np.float32) * fibre(s, s)[..., None], a]).astype(np.float32)
def wave(w, h, col, seed):  # one torn strip of river
    r = np.random.default_rng(seed); x = np.linspace(0, 1, 160); y = 30 + 20 * np.sin(x * w / 62 + r.uniform(0, 6)) + 7 * np.sin(x * w / 25); P = np.vstack([np.column_stack([26 + x * w, 26 + y + R.normal(0, 1.1, 160)]), [26 + w, 26 + h], [26, 26 + h]]); O = P.copy(); O[:160, 1] -= 10; a, o = poly(P, w + 52, h + 52)[..., None], poly(O, w + 52, h + 52); f = fibre(h + 52, w + 52)[..., None]; return np.dstack([np.array(WHITE, np.float32) * f * (1 - a) + np.array(col, np.float32) * f * a, o]).astype(np.float32)
def house():  # a clay house, its door open on the water
    w, h = 430, 560; p = torn(w, h, hx('#C98F5E'), .8, 9); x, y = 26, 26
    for a, b, c in (((150, 250), (280, h), hx('#4A2E1C')), ((64, 110), (124, 190), hx('#4A2E1C')), ((306, 110), (366, 190), hx('#4A2E1C'))): cv2.rectangle(p, (x + a[0], y + a[1]), (x + b[0], y + b[1] - 2), (*c, 1), -1); 
    cv2.fillPoly(p, [np.int32([(x + 280, y + 250), (x + 344, y + 286), (x + 344, y + h - 2), (x + 280, y + h - 2)])], (*hx('#8A5A34'), 1), cv2.LINE_AA); p[..., :3] *= fibre(*p.shape[:2])[..., None]; return p

def build():
    L = F.build(); k5 = lambda n: 1500 * n
    for s in L:  # the fifty moves along: the river comes before it
        if s.x > 4000: s.x += 1500
    def add(o, img, x, y, *a, d=0., **k): c = o + 540; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **k}); L.append(s); return s
    # 4. the river at your door
    o = 4500; blue = [hx(c) for c in ('#5F95A6', '#4C8496', '#3E7284', '#2F5F71')]
    add(o, torn(960, 1180, hx('#EFD9AE'), 1.4, 12), 540, 700, -2, d=-.10); add(o, disc(92, GOLD), 850, 250, d=-.06); add(o, hillp(1150, 260, SAGE, 11), 540, 960, d=-.05)
    add(o, house(), 235, 830, -1, t=g['door'], how='drop', lift=1.8)
    sway = lambda i: (lambda q: (26 * math.sin(q * 1.25 + i * 1.7), 7 * math.sin(q * 1.9 + i), 0, 1))
    for i, y in enumerate((1205, 1290)): add(o, wave(1500, 330, blue[i], 5 + i), 540, y, t=T['cuts'][2] + .5 + .15 * i, how='right' if i % 2 else 'left', move=sway(i), lift=1.4)
    dips = [g['wash'] + i * g['step'] for i in range(5)]; DW = g['step'] * .92
    def bath(q):
        y = -1500 * (1 - spring((q - g['shirt']) / 1.0)) if q < dips[0] else 0.
        for a in dips: u = (q - a) / DW; y += 640 * math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0
        return 0, y, 2.2 * math.sin(q * 1.7), 1
    X, Y = 640, 740
    for dx in (-96, 96): add(o, torn(9, 1500, INK, .2, 2), X + dx, Y - 1040, t=g['shirt'], how='', move=lambda q: (0, bath(q)[1], 0, 1), lift=.8)
    add(o, shirt(), X, Y, t=g['shirt'], how='', move=bath, lift=2.2)
    for i, (dx, dy, r) in enumerate(((-60, 40, 62), (92, 170, 54), (-86, 210, 48), (60, -40, 40), (10, 262, 44))): add(o, splat(r, i + 2), X + dx, Y + dy, t=g['shirt'], how='', until=dips[i] + DW * .5, lift=0, move=bath)
    for i, y in enumerate((1390, 1480)): add(o, wave(1500, 420, blue[i + 2], 15 + i), 540, y + 60, t=T['cuts'][2] + .8 + .15 * i, how='right' if i % 2 else 'left', move=sway(i + 2), lift=2)
    for i in range(5): add(o, disc(56, hx(SKY[i]), 5), 200 + i * 170, 1572, d=.04, t=dips[i] + DW * .5, lift=1.6)
    fall(add(o, strip('A river at your door', 92, GOLD, INK), 420, 200, -3, d=.08, t=g['river'], lift=2), g['fivetimes'] - .25, -1); fall(add(o, strip('5 times a day', 104, CLAY, WHITE), 390, 200, -3, d=.08, t=g['fivetimes'], lift=2), g['dirt'] - .25, -1); fall(add(o, strip('Any dirt left?', 104), 400, 205, -2, d=.08, t=g['dirt'], lift=2), g['nothing'] - .25, -1); fall(add(o, strip('Nothing.', 150, GOLD, INK), 390, 215, -3, d=.10, t=g['nothing'], lift=2.4), g['does'] - .3, -1); add(o, strip('5 prayers', 150, CLAY, WHITE), 415, 215, -3, d=.10, t=g['does'], lift=2.4)
    # 5. fifty, asked down to five
    lo, hi = 1500 * 4, 1500 * 5; o = lo; zero = [s for s in L if lo < s.x < hi and abs(s.t - g['fifty']) < 1e-6]; first = [s for s in L if lo < s.x < hi and abs(s.t - g['notalways']) < 1e-6]
    for s in first: fall(s, g['asking'], -1)
    add(o, strip('He kept asking', 104), 430, 250, -3, d=.10, t=g['asking'] + .25)
    dots = [s for s in L if 400 <= s.z < 450]; dots.sort(key=lambda s: (-s.y, -s.x))
    for i, s in enumerate(dots[:45]): fall(s, g['less'] + (g['only'] - .1 - g['less']) * i / 44, 1 if i % 2 else -1)
    for s in dots[45:]: s.x, x0 = s.x, s.x; k = dots[45:].index(s); s.move = (lambda q, dx=(o + 540 + (2 - k) * 176 - x0) : (dx * float(ease((q - g['only']) / .7)), 118 * float(ease((q - g['only']) / .7)), 0, 1 + .75 * float(ease((q - g['only']) / .7))))
    for s in zero: fall(s, g['only'] - .05, 1)
    five = [s for s in L if lo < s.x < hi and abs(s.t - g['itwas']) < 1e-6][0]; x0 = five.x; five.move = lambda q, o=o: ((o + 540 - x0) * float(ease((q - g['only'] - .1) / .7)), 0, 4 * float(ease((q - g['only'] - .1) / .7)), 1)
    # 6. the reward of fifty
    o = 7500; add(o, torn(960, 1440, OLIVE, 1.4, 12), 540, 860, 2, d=-.10)
    add(o, strip('You pray', 118), 330, 330, -3, d=.08, t=g['youpray'], lift=1.8); add(o, strip('5', 330, WHITE, INK, (60, 40), .9), 780, 360, 5, d=.10, t=g['pray5'], lift=2.4)
    q = np.random.default_rng(4).permutation(50); gold = [disc(35, GOLD, 4), disc(35, hx('#F6C65B'), 4)]
    add(o, strip('Reward', 118, GOLD, INK), 300, 690, -3, d=.08, t=g['kept'], lift=1.8)
    for i in range(50): add(o, gold[i % 2], 144 + (i % 10) * 88, 1170 + (i // 10) * 84, d=.02, t=g['reward50'] + q[i] * .012, z=600 + i, lift=1)
    add(o, strip('50', 370, CLAY, WHITE, (54, 40), .9), 775, 880, 4, d=.12, t=g['reward50'], lift=3)
    # 7. the end
    o = 9000; add(o, torn(900, 1240, SAGE, 1.4, 12), 540, 830, -3, d=-.10); add(o, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2)
    add(o, strip('What would', 128, GOLD, INK), 420, 470, -4, d=.08, t=g['end'], lift=2); add(o, strip('you ask?', 176, CLAY, WHITE), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(o, im, 540, 1080, 0, t=g['end'] + .8, how='drop', lift=.02)
    return L
F.L = build(); F.P = [Pen([(415, 1556), (470, 1551), (530, 1557), (580, 1552)], g['once'] + .75, .3)]
def cam(t):
    a = T['cuts']; x = XS[0]
    for k, q in enumerate(a): x += (XS[k + 1] - XS[k]) * float(ease((t - q + .32) / .64))
    k = int(np.searchsorted(a, t)); st = ([0] + a)[k]; en = (a + [T['end']])[k]; u = (t - st) / (en - st); mv = sum(abs(4 * ease((t - q + .32) / .64) * (1 - ease((t - q + .32) / .64))) for q in a); return x + 14 * math.sin(t * .5), 960 - 18 * math.cos(t * .42), 1 + .05 * u - .12 * float(mv), .012 * math.sin(t * .6) + .03 * float(mv) * (-1) ** k
F.cam = cam
if __name__ == '__main__': F.main()
