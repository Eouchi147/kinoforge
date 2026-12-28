"""The Story: the basket on the river. A night, a wall, a river, a palace, the sea: all of it one engraving, lines that swell where it is dark.
basket.py out.mp4 [from] [to] | basket.py still out.jpg sec...   Times: time-basket.json (basket_time.py). Nobody of the family is ever drawn: a lamp, a closed box, footprints. Soldiers are only shadows of spears."""
import json, math, numpy as np, cv2
import film as F
from film import *
T = json.load(open(H / 'time-basket.json')); F.T = T; N, C = T['on'], T['cuts']; PER = 9.; MOON = (770, 185); WARM = np.array([1.05, .84, .50], np.float32); e_ = lambda x: float(ease(x))
_n = np.random.default_rng(2); NZ = cv2.resize(_n.standard_normal((60, 34)).astype(np.float32), (W, Hh), interpolation=cv2.INTER_CUBIC); NF = cv2.resize(_n.standard_normal((480, 270)).astype(np.float32), (W, Hh), interpolation=cv2.INTER_CUBIC)

class E:  # a picture as tones (1 = bare paper), the direction of its lines, plain ink, and lamplight
    def __init__(s, tone=1., v=None): s.t = np.full((Hh, W), tone, np.float32) if np.isscalar(tone) else tone.astype(np.float32); s.v = (yy if v is None else v).copy(); s.o = np.zeros((Hh, W), np.uint8); s.w = np.zeros((Hh, W), np.float32)
    def fill(s, P, tone, v=None, edge=0, soft=0.):
        P = np.asarray(P, float); b = 3 + int(soft * 3); x0, y0 = np.maximum(np.floor(P.min(0)) - b, 0).astype(int); x1, y1 = np.minimum(np.ceil(P.max(0)) + b, (W, Hh)).astype(int)
        if x1 <= x0 or y1 <= y0: return
        q = np.s_[y0:y1, x0:x1]; m = np.zeros((y1 - y0, x1 - x0), np.uint8); p = np.int32((P - (x0, y0)) * 16); cv2.fillPoly(m, [p], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255
        if soft: m = cv2.GaussianBlur(m, (0, 0), soft)
        s.t[q] = s.t[q] * (1 - m) + (tone(xx[q], yy[q]) if callable(tone) else tone) * m; s.o[q] = (s.o[q] * (1 - m)).astype(np.uint8); s.w[q] *= 1 - m
        if v is not None: h = m > .5; s.v[q][h] = np.broadcast_to(v(xx[q], yy[q]), h.shape)[h]
        if edge: s.line(np.vstack([P, P[:1]]), edge)
    def line(s, P, w=2, a=255): cv2.polylines(s.o, [np.int32(np.asarray(P, float) * 16)], False, a, w, cv2.LINE_AA, 4)
    def dark(s, m, k): s.t *= 1 - k * m  # a shadow
    def lamp(s, x, y, r, k=1.): d = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * k; s.t += (1.02 - s.t) * d * .8; s.w = np.maximum(s.w, d)
    def flame(s, x, y, h, t): 
        a = math.sin(t * 9) * .08 + math.sin(t * 23) * .04; u = np.linspace(0, 1, 16); L = [(x - h * .26 * math.sin(math.pi * k ** .75) + a * h * k * k, y - h * k) for k in u]; R_ = [(x + h * .26 * math.sin(math.pi * k ** .75) + a * h * k * k, y - h * k) for k in u[::-1]]; s.fill(L + R_, 1.05, edge=2)
        q = np.s_[max(0, int(y - 1.1 * h)):int(y + 4), max(0, int(x - .4 * h)):int(x + .4 * h)]; s.w[q] = np.maximum(s.w[q], 1.)
    def img(s):
        dk = 1 - np.clip(s.t, 0, 1); L = np.abs((s.v / PER) % 1 - .5) * 2; k = np.minimum(np.clip((dk * 1.12 - .06 - L) * 4.2 + .5, 0, 1), np.minimum(dk * 9, 1)); k = np.maximum(k * .90, s.o.astype(np.float32) / 255 * .92)[..., None]; w = np.clip(s.w, 0, 1)[..., None]
        p = PAP * 1.03 * (1 - w) + PAP * 1.06 * WARM * w; return p * (1 - k) + INK * .78 * k

arc = lambda cx, cy, rx, ry, a, b, n=20: [(cx + rx * math.cos(q), cy + ry * math.sin(q)) for q in np.linspace(a, b, n)]
def palm(e, x, y, h, t, dk=.1, seed=0):
    r = np.random.default_rng(seed); b = r.uniform(-.12, .12) * h; u = np.linspace(0, 1, 12); c = np.column_stack([x + b * u ** 2, y - h * u]); w = h * .035 * (1 - .4 * u); e.fill(np.vstack([c + np.column_stack([w, 0 * w]), (c - np.column_stack([w, 0 * w]))[::-1]]), dk); X, Y = c[-1]
    for k in (0, 10, 2, 8, 5, 1, 9, 3, 7, 4, 6):  # a frond: a rib with leaflets hanging from both sides
        a = -math.pi * (.02 + .96 * k / 10) + .05 * math.sin(t * 1.1 + k + seed); l = h * r.uniform(.36, .46); m = 15 if h > 420 else 9; q = np.linspace(0, 1, m + 1); R = lambda q: np.column_stack([X + l * q * math.cos(a), Y + l * q * math.sin(a) * .8 + l * .55 * q ** 2]); P = R(q); s = np.sin(math.pi * np.clip(q, .03, .97) ** .6); T = R(np.minimum(q + .10, 1.08)); j = r.uniform(.75, 1.2, (2, m + 1)); up = T + np.column_stack([0 * q, -l * .10 * s * j[0]]); dn = T + np.column_stack([0 * q, l * .20 * s * j[1]]); L1 = [z for i in range(m) for z in (P[i], up[i])]; L2 = [z for i in range(m - 1, -1, -1) for z in (dn[i], P[i])]; e.fill(L1 + [R(np.array([1.06]))[0]] + L2, dk + (.10 if k % 2 else 0), edge=2); h > 420 and e.line(P, 2, 150)
def reeds(e, seed, x0, x1, n, base, h, t, dk=.04):  # papyrus: long stems, a green star on each
    r = np.random.default_rng(seed)
    for _ in range(n):
        x = r.uniform(x0, x1); H_ = h * r.uniform(.6, 1.05); ln = r.uniform(-.16, .16); ph = r.uniform(0, 6); u = np.linspace(0, 1, 12); sw = .035 * math.sin(t * 1.15 + ph + x / 190) + .012 * math.sin(t * 2.7 + ph); c = np.column_stack([x + H_ * (ln + sw) * u ** 1.8, base - H_ * u]); w = (H_ * .006 + 1.6) * (1.25 - .7 * u)
        e.fill(np.vstack([c - np.column_stack([w, 0 * w]), (c + np.column_stack([w, 0 * w]))[::-1]]), dk); X, Y = c[-1]
        if r.uniform() < .72:
            for k in range(13): a = -math.pi / 2 + (k - 6) * .235 + (ln + sw) * 2.2; l = H_ * .15 * (1 - .035 * abs(k - 6)); q = np.linspace(0, 1, 6); P = np.column_stack([X + l * q * math.cos(a), Y + l * q * math.sin(a) + l * .22 * q ** 2]); e.line(P, 3 if H_ > 420 else 2)
        else:
            for k in (-1, 1): q = np.linspace(0, 1, 10); l = H_ * .55; bx, by = c[3]; P = np.column_stack([bx + k * l * .5 * q ** 1.3 + H_ * sw * q, by - l * q + l * .45 * q ** 3]); nn = H_ * .016 * np.sin(math.pi * q ** .7); e.fill(np.vstack([P + np.column_stack([nn, nn * .4]), (P - np.column_stack([nn, nn * .4]))[::-1]]), dk)
def chest(e, x, y, s, rot=0., lid=0., lit=.62, under=0.):
    """a box woven of reeds, sealed with pitch; y is its foot; lid 0 shut to 1 open; under: how much of it sits in the water"""
    c, q = math.cos(rot), math.sin(rot); P = lambda pts: [(x + (a * c - b * q) * s, y + (a * q + b * c) * s) for a, b in pts]; h = .36
    if lid > 0:  # the lid stands up behind; inside only shade is seen
        a = lid * 1.75; e.fill(P([(-.5, -h), (.5, -h), (.66, -h - .10), (-.34, -h - .10)]), .03, edge=3); ly = .44 * math.sin(a); e.fill(P([(-.34, -h - .10), (.66, -h - .10), (.66 + .05 * lid, -h - .10 - ly), (-.34 + .05 * lid, -h - .10 - ly)]), lit * .55, lambda X, Y: X * .8, edge=4)
    e.fill(P([(-.5, 0), (.5, 0), (.5, -h), (-.5, -h)]), lambda X, Y: lit * (.95 + .10 * NF[:Y.shape[0], :Y.shape[1]]), lambda X, Y: Y + 3.2 * 1.25 * np.sign(np.sin(X / (s * .030))), edge=4); e.fill(P([(.5, 0), (.66, -.09), (.66, -h - .10), (.5, -h)]), lit * .42, lambda X, Y: Y + X * .55, edge=4)
    for b in (-.30, .30): e.fill(P([(b - .035, 0), (b + .035, 0), (b + .035, -h), (b - .035, -h)]), lit * .5, edge=3)
    if lid <= 0:
        e.fill(P([(-.53, -h), (.53, -h), (.69, -h - .10), (.66, -h - .17), (-.37, -h - .17)]), lit * .92, lambda X, Y: X * .9 + Y * .2, edge=4); e.fill(P([(-.53, -h + .05), (.53, -h + .05), (.53, -h), (-.53, -h)]), lit * .35, edge=3)
        for b in (-.30, .30): e.fill(P([(b - .035, -h), (b + .035, -h), (b + .135, -h - .17), (b + .065, -h - .17)]), lit * .5, edge=3)
    if under: e.fill(P([(-.56, .02), (.56, .02), (.72, -.08 - under * .4), (.5, -under), (-.5, -under)]), .20, lambda X, Y: Y + 5 * np.sin(X / 34))
def sky(e, y0, tone, t, moon=False, stars=0., sun=None):
    q = yy < y0; g = tone + (.18 * (yy / y0) if moon else .10 * (yy / y0)); e.t = np.where(q, g + .05 * np.sin(yy / 70 + np.sin(xx / 260) * 1.4 + .1 * t) * NZ * (.4 if moon else 1), e.t).astype(np.float32); e.v = np.where(q, yy + 3 * np.sin(xx / 210 + yy / 90), e.v).astype(np.float32)
    if stars:
        r = np.random.default_rng(6)
        for _ in range(70): x, y, z = r.uniform(0, W), r.uniform(30, y0 * .78), r.uniform(1.6, 4.2) * (1 + .25 * math.sin(t * 2 + r.uniform(0, 6))); e.fill(arc(x, y, z, z, 0, 6.28, 10), 1. * stars + (1 - stars) * tone)
    if isinstance(moon, tuple): x, y = moon; d = np.hypot(xx - x, yy - y); e.t += np.where(q, .46 * np.exp(-((d - 80).clip(0) / 170)), 0); e.fill(arc(x, y, 84, 84, 0, 6.28, 60), lambda X, Y: 1.02 - .10 * (NF[:Y.shape[0], :Y.shape[1]] > .9), edge=2)
    if isinstance(sun, tuple): x, y, k = sun; an = np.arctan2(yy - y, xx - x); d = np.hypot(xx - x, yy - y); ray = np.clip((np.abs((an * 30 / math.pi) % 1 - .5) * 2 - .55) * 5, 0, 1) * np.exp(-d / 620); e.t = np.where(q, e.t + k * (.75 * np.exp(-d / 330) + .28 * ray), e.t); e.w = np.where(q, np.maximum(e.w, k * .9 * np.exp(-d / 420)), e.w); e.fill(arc(x, y, 92, 92, 0, 6.28, 60), 1.05, edge=2); e.w = np.maximum(e.w, k * (d < 92))
    elif sun: k = sun; h = np.exp(-(y0 - yy).clip(0) / 300); e.t = np.where(q, e.t + k * .62 * h, e.t); e.w = np.where(q, np.maximum(e.w, k * .85 * h), e.w)  # the light of dawn along the whole horizon: no disc and no rays, nothing that could stand for God or His prophet

def water(e, y0, tone, t, glint=None, gk=.8, flow=0.):
    q = yy >= y0; d = ((yy - y0) / (Hh - y0)).clip(0, 1); lam = 46 + 250 * d; X = xx + flow * (.25 + d); a = 1.5 + 15 * d; w1 = np.sin(X / lam + t * .9 + yy * .021); w2 = np.sin(X / (lam * .41) - t * 1.25 + yy * .05); e.v = np.where(q, yy + a * w1 + a * .45 * w2, e.v).astype(np.float32); rip = w1 * .6 + w2 * .4; tn = tone + .10 * rip + .10 * (1 - d) * tone
    if glint is not None: g = .5 * (1 - d) ** 2 if isinstance(glint, str) else sum(np.exp(-((xx - x) / (16 + 150 * d)) ** 2) for x in glint) * np.exp(-d * 4); s_ = np.clip(1.6 * np.sin(yy / (5 + 17 * d) + 2.2 * w1 + t * 1.6) + .9 * w2 - .1, 0, 1); tn = tn + gk * g * s_
    e.t = np.where(q, tn, e.t).astype(np.float32); e.o[q] = 0; e.w = np.where(q, 0, e.w)
def ripples(e, x, y, s, t, n=4):
    for i in range(n): k = ((t * .42 + i / n) % 1); a = int(170 * (1 - k) * min(1, k * 5)); e.line(arc(x + .08 * s, y, s * (.62 + .85 * k), s * (.10 + .16 * k), 0, 6.283, 60), 3, a)
def lit(seed, pan):  # where the lit windows stand: each lays its own small light on the water
    r = np.random.default_rng(seed); x = -80 - pan; L = []
    while x < W + 60:
        w, h = r.uniform(80, 170), r.uniform(46, 110)
        if r.uniform() < .30: L.append(x + w * .25 + 8)
        x += w + r.uniform(4, 60)
    return L

def houses(e, y, tone, seed, lamps=0., pan=0., t=0):
    r = np.random.default_rng(seed); x = -80 - pan
    while x < W + 60:
        w, h = r.uniform(80, 170), r.uniform(46, 110); lit = r.uniform() < .30; e.fill([(x, y + 6), (x, y - h), (x + w * .66, y - h), (x + w * .66, y + 6)], tone, lambda X, Y: X, edge=2); e.fill([(x + w * .66, y + 6), (x + w * .66, y - h), (x + w, y - h + 8), (x + w, y + 4)], tone * .45, lambda X, Y: X, edge=2); wx, wy = x + w * .25, y - h * .62; e.fill([(wx, wy), (wx + 17, wy), (wx + 17, wy + 22), (wx, wy + 22)], 1.05 if lit and lamps else .05, edge=2)
        if lit and lamps: e.lamp(wx + 8, wy + 11, 26, lamps * .9)
        x += w + r.uniform(4, 60)
def palace(e, x, y, s, t, night=0., torch=0.):  # plain walls that lean in, a great door, columns like tied reeds, steps to the water
    a, b = .80 - .45 * night, .42 - .28 * night; P = lambda pts: [(x + u * s, y - v * s) for u, v in pts]; cr = lambda X, Y: Y * .9 + 2.5 * np.sign(np.sin(X / 23 + np.floor(Y / 27) * 1.7))
    e.fill(P([(-1.9, 0), (-1.86, .72), (1.86, .72), (1.9, 0)]), a * .92, cr, edge=3)
    for k in range(9):  # the hall of columns, left and right
        for sd in (-1, 1):
            u = sd * (.98 + k * .105)
            if k < 9: e.fill(P([(u - .034, 0), (u - .026, .50), (u - .046, .58), (u + .046, .58), (u + .026, .50), (u + .034, 0)]), a * 1.12, lambda X, Y: X * 1.3, edge=2)
    e.fill(P([(-1.92, .60), (-1.92, .72), (1.92, .72), (1.92, .60)]), a * 1.05, edge=3)
    for sd in (-1, 1):  # the two towers of the gate
        e.fill(P([(sd * .20, 0), (sd * .26, 1.18), (sd * .80, 1.18), (sd * .90, 0)]), a if sd < 0 else a * .86, cr, edge=4); e.fill(P([(sd * .23, 1.18), (sd * .20, 1.27), (sd * .86, 1.27), (sd * .83, 1.18)]), a * 1.1, edge=4)
    e.fill(P([(-.24, 0), (-.24, .82), (.24, .82), (.24, 0)]), a * .95, edge=3); e.fill(P([(-.15, 0), (-.15, .66), (.15, .66), (.15, 0)]), .06, lambda X, Y: X, edge=3)
    for k in range(6): u = .34 + .11 * k; e.fill(P([(-u, -.055 * k), (-u, -.055 * (k + 1)), (u, -.055 * (k + 1)), (u, -.055 * k)]), a * (1.12 - .05 * k), edge=2)
    if torch:
        for sd in (-1, 1): bx, by = x + sd * .30 * s, y - .02 * s; e.fill([(bx - .05 * s, by - .16 * s), (bx + .05 * s, by - .16 * s), (bx + .02 * s, by - .10 * s), (bx + .012 * s, by), (bx - .012 * s, by), (bx - .02 * s, by - .10 * s)], .05); e.lamp(bx, by - .22 * s, .26 * s, .95 * torch); e.flame(bx, by - .15 * s, .15 * s * torch, t + sd)
def spears(t, xs, s, march, base=1400):  # shadows of soldiers on a wall: a round head, a tall shield with a round top, a spear
    m = np.zeros((Hh, W), np.uint8); f = lambda P: cv2.fillPoly(m, [np.int32(np.asarray(P, float) * 16)], 255, cv2.LINE_AA, 4)
    for i, x in enumerate(xs):
        if x < -.6 * s or x > W + .6 * s: continue
        b = 12 * abs(math.sin(t * 5.2 + i * .35)) * march; y = base - b; z = s * (1 + .04 * math.sin(i * 2.3)); k = .025 * math.sin(t * 5.2 + i) * march
        f(arc(x, y - .86 * z, .070 * z, .085 * z, 0, 6.28)); f([(x - .085 * z, y - .88 * z)] + arc(x, y - .885 * z, .085 * z, .075 * z, math.pi, 2 * math.pi, 14) + [(x + .085 * z, y - .88 * z), (x + .105 * z, y - .775 * z), (x - .105 * z, y - .775 * z)]); f([(x - .06 * z, y - .80 * z), (x + .06 * z, y - .80 * z), (x + .17 * z, y - .72 * z), (x + .19 * z, y - .35 * z), (x + .15 * z, y), (x - .15 * z, y), (x - .17 * z, y - .35 * z), (x - .16 * z, y - .72 * z)])
        sx = x - .12 * z; f([(sx - .15 * z, y - .06 * z), (sx - .15 * z, y - .52 * z)] + arc(sx, y - .52 * z, .15 * z, .16 * z, math.pi, 2 * math.pi, 16) + [(sx + .15 * z, y - .06 * z)]); px = x + .235 * z; q = lambda v, o: (px + o + k * z * v, y - v * z); f([q(0, -.011 * z), q(1.22, -.009 * z), q(1.22, .009 * z), q(0, .011 * z)]); f([q(1.20, -.036 * z), q(1.44, 0), q(1.20, .036 * z)])
    return m.astype(np.float32) / 255
def wall(t, lx, lk, shadow, lamp=1., warm=.35, pan=0.):
    """a house of mud brick at night: a door, one small window with an oil lamp in it"""
    e = E(.60 + .055 * NZ + .05 * NF, yy + xx * .10 + 2.4 * NZ); r = np.random.default_rng(11)
    for _ in range(9):  # where the plaster has come off, bricks
        x, y = r.uniform(0, 1500) - pan, r.uniform(120, 1250)
        for j in range(int(r.integers(2, 4))):
            for i in range(int(r.integers(1, 4))): a, b = x + i * 74 + (j % 2) * 36, y + j * 34; e.fill([(a, b), (a + 68, b + 3), (a + 67, b + 29), (a + 1, b + 27)], .60 + .10 * r.uniform(-1, 1), lambda X, Y: X + Y, edge=2)
    for _ in range(7): x, y = r.uniform(0, 1500) - pan, r.uniform(100, 1100); e.line(np.cumsum(np.vstack([[x, y], np.column_stack([r.uniform(-16, 20, 9), r.uniform(8, 34, 9)])]), 0), 2)
    dx = 800 - pan; e.fill([(dx - 190, 1400), (dx - 184, 740), (dx + 184, 740), (dx + 190, 1400)], .40, lambda X, Y: X * .9, edge=4); e.fill([(dx - 215, 742), (dx - 211, 682), (dx + 211, 676), (dx + 215, 742)], .66, lambda X, Y: Y, edge=4); e.fill([(dx - 146, 1400), (dx - 142, 742), (dx + 142, 742), (dx + 146, 1400)], .46, lambda X, Y: X * 1.15 + 2 * np.sin(Y / 40), edge=4)
    for k in (-71, 0, 71): e.line([(dx + k, 746), (dx + k, 1398)], 3)
    for y in (850, 1240): e.fill([(dx - 142, y), (dx + 142, y), (dx + 142, y + 44), (dx - 142, y + 44)], .34, edge=3)
    e.fill([(-9, 1392), (W + 9, 1400), (W + 9, Hh), (-9, Hh)], lambda X, Y: .40 + .08 * np.sin(X / 90 + Y / 31), lambda X, Y: Y * .8 + 6 * np.sin(X / 130 + Y / 60), edge=3); L = np.exp(-((xx - lx) / 560) ** 2 - ((yy - 900) / 900) ** 2) * lk; e.t = e.t * (.50 + .95 * L); e.w = np.maximum(e.w, warm * L)
    if shadow is not None: e.dark(cv2.GaussianBlur(shadow, (0, 0), 2.6), .84)
    for x, y, w, h, g in ((300 - pan, 560, 118, 150, 1.), (800 - pan, 400, 84, 104, .7)):  # two lamps burn here, never one alone
        e.fill([(x - w - 26, y + h + 26), (x - w - 22, y - h - 24), (x + w + 22, y - h - 26), (x + w + 26, y + h + 24)], .46 + .25 * lamp, edge=4); e.fill([(x - w, y + h), (x - w + 3, y - h), (x + w - 2, y - h - 2), (x + w, y + h)], .06 + .80 * lamp, lambda X, Y: X * .7 + Y * .7, edge=4)
        e.lamp(x + 8, y + 40 * g, (105 + 6 * math.sin(t * 7)) * g, lamp); e.lamp(x, y + 60 * g, 330 * g, .55 * lamp); b = y + h - 4; e.fill([(x + u * g, b - v * g) for u, v in ((-46, 34), (38, 36), (66, 48), (60, 30), (26, 0), (-30, 0))], .12, edge=3)
        if lamp > .03: e.flame(x + 60 * g, b - 44 * g, 84 * g * lamp ** .5, t + x)
    return e
def river(t, night=1., box=None, flow=0., dawn=0., pal=None, moon=True, front=(1, 1), hs=True):
    y0 = 800; e = E(.5); e.t[:] = 1; sky(e, y0, .16 + .60 * (1 - night) - .05 * dawn, t, moon, night if moon else 0, dawn); r = np.random.default_rng(3); far = .26 + .42 * (1 - night)
    q = np.linspace(-20, W + 20, 60); hl = 742 + 26 * np.sin(q / 170 + 1 + flow * .0007) + 12 * np.sin(q / 61); e.fill(list(zip(q, hl)) + [(W + 20, y0 + 6), (-20, y0 + 6)], far * 1.15, lambda X, Y: Y + X * .22, edge=2)
    if hs: houses(e, 792, .30 + .45 * (1 - night), 8, night, flow * .12, t); [palm(e, x - flow * .12, 798, h * .74, t, .05 + .20 * (1 - night), i) for i, (x, h) in enumerate(((60, 210), (120, 160), (560, 190), (930, 230), (1010, 170), (1240, 200), (1420, 220)))]
    water(e, y0, .27 + .42 * (1 - night), t, lit(8, flow * .12) if moon else ('all' if dawn else None), .85 if moon else .5 * dawn, flow)
    if pal: palace(e, *pal, t, night)
    if box: x, y, s = box; b = 4 * math.sin(t * 1.3) * s / 200; ripples(e, x, y + b, s, t); e.fill(arc(x + .06 * s, y + b + .10 * s, .62 * s, .16 * s, 0, 6.28, 40), .10, lambda X, Y: Y + 5 * np.sin(X / 30 + t * 2), soft=5); chest(e, x, y + b, s, .035 * math.sin(t * .9), 0, .56 if night else .66, .07)
    for k, sd in ((0, -1), (1, 1)):
        if front[k]: u = front[k]; o = (1 - u) * 520; reeds(e, 20 + k, -130 - o if sd < 0 else 930 + o, 150 - o if sd < 0 else 1210 + o, 12, Hh - 40, 900, t)  # they frame the river and leave the words free
    return e

# ---- the ten pictures ----
def s0(t):  # the street at night: spears from house to house; the lamp behind the wall
    a = .2; stop = N['cries']; go = N['hide'] + .3; u = max(0., min(t, stop) - a) + max(0., t - go) * .8; mv = 1. if (a < t < stop or t > go) else 0.; X0 = 570 - 470 + 250 * (stop - a); xs = [X0 + i * 470 - 250 * u for i in range(-2, 12)]
    on = e_((t - a) / 1.4); lx = 540 + 130 * math.sin(t * .5); dim = 1 - .55 * e_((t - N['hear']) / 1.2); fl = 1 + .05 * math.sin(t * 13) + .04 * math.sin(t * 7.3); return wall(t, lx, .25 + .75 * on * fl, spears(t, xs, 900, mv), dim, .22 * on)
def s1(t): return river(t, 1., flow=30 * t)
def s2(t):  # she lets go: the box slides out from the reeds and is carried off; the verse alone
    u = max(0., t - N['go']); d = 1 - math.exp(-u / 9.); b = N['box'] - .5; x = 330 + 250 * d + 60 * math.sin(u * .22); y = 1500 - 560 * d; s = 330 * (1 - .62 * d); show = e_((t - b) / .9); return river(t, 1., (x - 420 * (1 - show), y, s), flow=24 * t + 90 * d, front=(1, 1))
def s3(t):  # morning: the palace, and the box coming to its steps
    u = (t - C[2] + 1); k = 1 + .02 * u; return river(t, .0, (250 + 34 * u, 1380 - 22 * u, 170), flow=14 * u, pal=(620, 960, 330 * k), moon=False, front=(1, .45), hs=False)
def s4(t):  # on the steps, among columns: the lid goes up
    e = E(.80 + .03 * NF, yy.copy()); L = lambda X, Y: Y * .9 + 2.5 * np.sign(np.sin(X / 41 + np.floor(Y / 54) * 1.7)); e.fill([(0, 0), (W, 0), (W, 1130), (0, 1130)], .50, L); e.fill([(330, 150), (750, 150), (770, 1130), (310, 1130)], 1.0, edge=5); e.w[150:1130, 320:760] = .55  # the doorway, day outside
    q = np.linspace(312, 768, 30); e.fill(list(zip(q, 905 + 14 * np.sin(q / 60))) + [(768, 990), (312, 990)], .62, lambda X, Y: Y + X * .2); palm(e, 440, 925, 260, t, .22, 2); palm(e, 655, 930, 200, t, .25, 5); e.fill([(311, 985), (769, 985), (770, 1130), (310, 1130)], lambda X, Y: .72 + .2 * np.sin(Y / 7 + 2 * np.sin(X / 40 + t)), lambda X, Y: Y + 4 * np.sin(X / 34 + t * 1.4), edge=3); e.line([(310, 1130), (330, 150), (750, 150), (770, 1130)], 6)
    for x, w in ((120, 120), (960, 120)):  # columns like tied reeds
        e.fill([(x - w, 1190), (x - w * .92, 250), (x - w * 1.25, 60), (x + w * 1.25, 60), (x + w * .92, 250), (x + w, 1190)], lambda X, Y, x=x, w=w: .78 - .42 * np.clip((X - x) / w * (1 if x < 540 else -1) * -1 + .1, 0, 1), lambda X, Y: X * 1.0 + 5 * np.abs(np.sin(X / 21)), edge=5)
        for y in (250, 280, 310, 340): e.line([(x - w * .93, y), (x + w * .93, y)], 4)
        e.fill([(x - w * 1.2, 1190), (x + w * 1.2, 1190), (x + w * 1.3, 1240), (x - w * 1.3, 1240)], .62, edge=4)
    e.fill([(-9, 1180), (W + 9, 1180), (W + 9, Hh), (-9, Hh)], .74, lambda X, Y: Y * .7, edge=4); [e.line([(540 + (k - 5) * 90, 1180), (540 + (k - 5) * 330, 1920)], 3) for k in range(11)]; [e.line([(0, y), (W, y)], 3) for y in (1236, 1330, 1480, 1700)]
    lt = [(330, 1184), (750, 1184), (980, 1920), (60, 1920)]; m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(lt)], 255); m = cv2.GaussianBlur(m, (0, 0), 14).astype(np.float32) / 255; e.t = np.where(yy > 1184, e.t * (.55 + .75 * m), e.t); e.w = np.maximum(e.w, .5 * m * (yy > 1184))
    o = e_((t - N['open'] + .1) / 1.5); e.fill([(300, 1420), (790, 1420), (900, 1560), (240, 1570)], .16, lambda X, Y: Y * .7, soft=16); chest(e, 520, 1440, 470, 0, o, .80); return e
def s5(t):  # bowls of milk, one after another, all left full
    e = E(.56 + .04 * NZ, yy + xx * .06 + 2 * NZ); L = np.exp(-((xx - 250) / 620) ** 2 - ((yy - 560) / 560) ** 2); e.t = e.t * (.55 + .95 * L); e.w = .35 * L; x, y = 250, 470; e.fill([(x - 130, y + 170), (x - 128, y - 170), (x + 128, y - 172), (x + 130, y + 170)], 1.02, edge=5); e.w[y - 170:y + 170, x - 128:x + 128] = .6; palm(e, x - 4, y + 168, 205, t, .30, 4); [e.line([(x + k, y - 170), (x + k, y + 170)], 7) for k in (-44, 44)]
    e.fill([(-9, 1080), (W + 9, 1080), (W + 9, 1200), (-9, 1200)], .78, lambda X, Y: Y + 3 * np.sin(X / 90), edge=4); e.fill([(-9, 1200), (W + 9, 1200), (W + 9, 1310), (-9, 1310)], .42, lambda X, Y: Y + 3 * np.sin(X / 70), edge=4); e.fill([(-9, 1310), (W + 9, 1310), (W + 9, Hh), (-9, Hh)], .20, lambda X, Y: Y)
    tm = [N['one'] - .1, N['another'] - .1, N['turns'] - .1, N['turns'] + .75, N['turns'] + 1.5]
    for i, (x, s) in sorted(enumerate(((170, 1.), (545, 1.1), (905, 1.), (360, .82), (735, .84))), key=lambda q: -q[0]):
        k = e_((t - tm[i]) / .45); yb = (1172, 1186, 1170, 1112, 1112)[i] - 130 * (1 - k)
        if k > 0: bowl(e, x, yb, 128 * s, k)
    return e
def bowl(e, x, y, r, k=1.):  # its shadow falls away from the window
    e.fill(arc(x + r * .55, y + 3, r * 1.25, r * .13, 0, 6.28, 40), .16, soft=6); sh = lambda X, Y: np.clip(.92 - .55 * np.clip((X - x) / r * .7 + .45, 0, 1), .1, 1); e.fill(arc(x, y - r * .82, r, r * .80, 0, math.pi, 40), sh, lambda X, Y: (Y - y) * 1.0 + 16 * ((X - x) / r) ** 2, edge=4); e.fill([(x - r * .36, y - r * .06), (x + r * .36, y - r * .06), (x + r * .40, y + 3), (x - r * .40, y + 3)], .40, edge=3); e.fill(arc(x, y - r * .82, r, r * .20, 0, 6.28, 50), .50, edge=4); e.fill(arc(x, y - r * .79, r * .90, r * .155, 0, 6.28, 50), 1.05, edge=2); e.line(arc(x, y - r * .80, r * .62, r * .09, 3.4, 5.4, 16), 2, 110)
def s6(t):  # the bank from above: the box, and the water carrying it along (nobody is shown, no footprints stand for her)
    u = t - C[5] + 1; pan = 62 * u; bank = lambda Y: 640 + 70 * np.sin((Y - pan) / 230) + 26 * np.sin((Y - pan) / 83); B = bank(yy); e = E(.90 + .05 * NF, yy * .9 + xx * .35 + 16 * np.sin((xx + (yy - pan) * .4) / 120) + 5 * NZ); sand = .93 - .20 * np.clip(np.sin((xx * .8 + (yy - pan) * .45) / 58 + 1.6 * np.sin((yy - pan) / 160)), 0, 1) + .03 * NF; wet = np.clip((xx - B + 90) / 90, 0, 1); e.t = (sand * (1 - .35 * wet)).astype(np.float32); d = (xx - B); q = d > 0; e.v = np.where(q, d * .8 + 8 * np.sin((yy - pan) / 46 + t * 1.4 + d / 60) + 5 * np.sin((yy - pan) / 21 - t * 1.9), e.v).astype(np.float32); e.t = np.where(q, .34 + .12 * np.sin(d / 40 - t * 1.2 + 2 * np.sin((yy - pan) / 90)) + .60 * np.exp(-((d - 10 - 7 * np.sin(t * 1.3 + yy / 70)) / 10) ** 2), e.t).astype(np.float32)
    x = 840 + 20 * math.sin(t * .6); y = 520 + 10 * math.sin(t * .8); ripples(e, x, y + 20, 150, t, 3); P = np.array([(-92, -58), (92, -58), (92, 58), (-92, 58)]); a = 1.35 + .10 * math.sin(t * .5); R_ = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); e.fill(P @ R_ * 1.06 + (x + 16, y + 20), .08, soft=6); e.fill(P @ R_ + (x, y), .78, lambda X, Y: (X * math.cos(a) + Y * math.sin(a)) * .9, edge=5)
    for k in (-50, 50): e.fill(np.array([(k - 8, -58), (k + 8, -58), (k + 8, 58), (k - 8, 58)]) @ R_ + (x, y), .15)
    r = np.random.default_rng(31)
    for _ in range(12):  # tufts of reed seen from above
        y_ = (r.uniform(-900, 1900) + pan); X = float(bank(np.float32(y_))) + r.uniform(-20, 60)
        for k in range(16): an = r.uniform(0, 6.28) + .06 * math.sin(t + k); l = r.uniform(50, 120); e.fill([(X, y_ - 4), (X + l * .5 * math.cos(an) - 5 * math.sin(an), y_ + l * .5 * math.sin(an) + 5 * math.cos(an)), (X + l * math.cos(an), y_ + l * math.sin(an)), (X + l * .5 * math.cos(an) + 5 * math.sin(an), y_ + l * .5 * math.sin(an) - 5 * math.cos(an))], .10)
    return e
def foot(e, x, y, s, left, rot):  # a child's footprint, pressed into wet sand, walking up the page (other films use it; this one no longer does)
    sg = -1 if left else 1; c, q = math.cos(rot), math.sin(rot)
    for cx, cy, rx, ry in ((0, 27, 11, 13), (3, 8, 9, 20), (0, -14, 15, 14), (-11, -36, 6, 7.5), (-1, -39, 4.4, 5.6), (6.5, -37, 4, 5), (13, -32, 3.6, 4.6), (18, -26, 3.2, 4)): X, Y = cx * sg * s, cy * s; e.fill(arc(x + X * c - Y * q, y + X * q + Y * c, rx * s, ry * s, 0, 6.28, 16), .22, lambda A, B: B + A * .3)

def s7(t):  # the same wall as the first, the same lamp; the spears stand still now, on guard
    k = e_((t - N['guards'] + .5) / 1.4); return wall(t, 480, .55 + .3 * k + .02 * math.sin(t * 9), spears(t, [570, 1010], 860, 0) * k, 1., .30)
def s8(t):  # morning over the river and the houses, everybody safe at home
    u = t - C[7]; e = river(t, .0, None, flow=8 * u, dawn=.4 + .6 * e_((t - N['kept'] + 2) / 3.5), moon=False, front=(1, .7)); return e
def s9(t):  # one day the sea would open
    o = e_((t - N['moses'] - .1) / 3.6); y0 = 860; vx = 540; e = E(.5); e.t[:] = 1; sky(e, y0, .62, t, False, 0, .55 + .45 * o); q = np.linspace(-20, W + 20, 60); e.fill(list(zip(q, y0 - 46 - 26 * np.sin(q / 150 + .6) - 10 * np.sin(q / 47))) + [(W + 20, y0 + 6), (-20, y0 + 6)], .52, lambda X, Y: Y + X * .22, edge=2); [palm(e, x, y0 + 2, h, t, .16, i) for i, (x, h) in enumerate(((70, 120), (190, 90), (330, 130), (455, 84), (520, 104), (610, 92), (700, 136), (860, 98), (990, 126)))]; water(e, y0, .42, t, 'all', .5, 0)
    if o > .004:
        X0, YN = 600 * o + 30, 1920; top = 1920 - 1560 * o; n = 40; q = np.linspace(0, 1, n) ** 1.4; e.fill([(vx - 14 * o, y0), (vx + 14 * o, y0), (vx + X0, YN), (vx - X0, YN)], lambda X, Y: .98 - .25 * np.clip((Y - y0) / 1060, 0, 1) + .05 * np.sin(Y / 9 + 3 * np.sin(X / 70)), lambda X, Y: Y * .8 + 6 * np.sin(X / 60 + Y / 50)); e.w = np.where((np.abs(xx - vx) < (yy - y0) / 1060 * X0) & (yy > y0), .6 * np.exp(-(yy - y0) / 500), e.w)
        for sd in (-1, 1):
            fl_ = [(vx + sd * (14 * o + (X0 - 14 * o) * k), y0 + (YN - y0) * k) for k in q]; tp = [(vx + sd * (14 * o + (X0 + 60 - 14 * o) * k) + 0, y0 - 10 * o + (top - y0) * k + 13 * k * math.sin(k * 26 - t * 3 + sd) + 6 * k * math.sin(k * 61 + t * 4)) for k in q]
            def tone(X, Y, sd=sd): k = np.clip((sd * (X - vx) - 14 * o) / max(1, X0 - 14 * o), 1e-3, 1.4); v = np.clip((y0 + (YN - y0) * k - Y) / (np.maximum(30, (YN - top) * k)), 0, 1); return .30 + .34 * np.exp(-k * 3) + .16 * np.sin(v * 13 + 2.2 * np.sin(k * 9 + t * 1.1) - t * 1.6) + .8 * np.clip(v - .90, 0, 1) * 8 * .5
            def flow(X, Y, sd=sd): k = np.clip((sd * (X - vx) - 14 * o) / max(1, X0 - 14 * o), 1e-3, 1.4); v = (y0 + (YN - y0) * k - Y) / (np.maximum(30, (YN - top) * k)); return v * 620 + 13 * np.sin(k * 24 - t * 2.4) + 6 * np.sin(k * 53 + v * 8 + t * 3)
            e.fill(fl_ + tp[::-1], tone, flow, edge=0); e.line(tp, 4); e.line(fl_, 3); r = np.random.default_rng(5 + sd)
            for i in range(46):  # spray above the edge
                k = r.uniform(.12, 1) ; p = (r.uniform(0, 1) + t * r.uniform(.5, .9)) % 1; j = int((n - 1) * min(1, k ** (1 / 1.4))); X, Y = tp[j]; z = (1.5 + 5 * k) * (1 - p); e.fill(arc(X - sd * 40 * k * p, Y - 90 * k * 4 * p * (1 - p), z, z, 0, 6.28, 8), 1., edge=2)
    return e
SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]; MIX = [1.6, 1.2, 1.8, 1.4, 1.2, 1.4, 1.4, 1.8, 1.8]; PUSH = [(1, 1.10, 330, 700), (1, 1.05, 700, 700), (1, 1.04, 540, 900), (1, 1.03, 620, 900), (1, 1.13, 520, 1250), (1.10, 1, 540, 1000), (1, 1, 540, 960), (1.10, 1, 330, 700), (1, 1.05, 540, 1100), (1, 1.05, 540, 860)]
def ink(a, b, k): lum = cv2.GaussianBlur(cv2.resize(a.mean(2), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 2); lum = cv2.resize(lum, (W, Hh)); m = ease(np.clip((k * 1.5 - .25 - (lum - .45) * .5) * 1.6, 0, 1))[..., None].astype(np.float32); return a * (1 - m) + b * m
def pic(j, t):
    im = SC[j](t).img().astype(np.float32); a, b, cx, cy = PUSH[j]; t0, t1 = ([0] + C)[j] - 1, (C + [T['black'] + 1])[j] + 1; z = a + (b - a) * float(np.clip((t - t0) / (t1 - t0), 0, 1))
    if z > 1.0005: im = cv2.warpAffine(im, np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]), (W, Hh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return im
def scene(t):
    for j, c in enumerate(C):
        w = MIX[j]
        if abs(t - c) < w / 2: return ink(pic(j, t), pic(j + 1, t), float(ease((t - c) / w + .5)))
    return pic(sum(t >= c for c in C), t)
QF = lambda z: ImageFont.truetype(str(H.parent / 'noor-kalima/AmiriQuran-Regular.ttf'), z)
def verse(img, s, y, z, al):
    if al <= 0: return
    l = Image.new('L', (W, 260)); kw = dict(direction='rtl', language='ar'); ImageDraw.Draw(l).text((W / 2, 130), s, font=QF(z), fill=255, anchor='mm', **kw); m = np.array(l, np.float32) / 255 * al; q = np.s_[int(y - 130):int(y + 130)]; g = np.clip(cv2.GaussianBlur(m, (0, 0), 20) * 3.0, 0, .86)[..., None]; img[q] = img[q] * (1 - g) + INK * .30 * g; img[q] = img[q] * (1 - m[..., None]) + CREAM * m[..., None]
def lines(s, z, w=980):  # one line if it fits, otherwise two of about the same length
    if fell(z).getlength(s) <= w: return [s]
    q = s.split(); k = min(range(1, len(q)), key=lambda i: abs(fell(z).getlength(' '.join(q[:i])) - fell(z).getlength(' '.join(q[i:])))); return [' '.join(q[:k]), ' '.join(q[k:])]
LOGO = cv2.imread(str(H.parent / 'noor-films/brand/stacked-reverse.png'), -1); Q0, Q1 = T['quiet'][0]; LIT = {3, 6, 8}  # pictures in daylight: dark words on them, light words everywhere else
_w = np.zeros((Hh // 8, W // 8), np.float32); _w[int(1420 / 8):int(1690 / 8), 14:W // 8 - 14] = 1; WASH = cv2.resize(cv2.GaussianBlur(_w, (0, 0), 9), (W, Hh))[..., None]
def wash(img, al): return img * (1 - .62 * al * WASH) + PAP * .97 * (.62 * al * WASH)  # the paper shows through behind dark words, so lines never run into the letters
def tone(t0): return (INK * .55, PAP * 1.02) if sum(c <= t0 + .3 for c in C) in LIT else (CREAM, INK * .28)
def frame(t):
    img = scene(t); v = e_((t - T['black']) / 1.2); img = img * (1 - v) + INK * .16 * v; n = int(t * FPS); fl = 1 + .012 * math.sin(n * 1.7) + .010 * math.sin(n * .63); img = img * (VIG * fl)[..., None]; img = cv2.warpAffine(img.astype(np.float32), np.float32([[1, 0, .7 * math.sin(n * 1.3)], [0, 1, .9 * math.sin(n * .9)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT); img = img + np.roll(GR[n % 8] * .024, (n * 137) % 900, 0)[..., None]; r = np.random.default_rng(n)
    for _ in range(int(r.integers(0, 4))): x, y = r.integers(0, W), r.integers(0, Hh); cv2.circle(img, (int(x), int(y)), int(r.integers(1, 4)), (.12, .1, .08) if r.random() < .6 else (.95, .9, .8), -1, cv2.LINE_AA)
    for t0, t1, en, ar in T['say']:
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .18)); cw, ha = tone(t0)
        if al > 0 and cw is not CREAM: img = wash(img, al)
        if al > 0:
            L = lines(en, 84); y = 1500 - 46 * (len(L) - 1); [text(img, s, y + 92 * i, min(84, int(84 * 980 / fell(84).getlength(s))), al, cw, sh=.92, halo=ha) for i, s in enumerate(L)]; f_ = ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), 62).getlength(ar, direction='rtl', language='ar'); text(img, ar, 1650 if len(L) > 1 else 1625, min(62, int(62 * 980 / f_)), al, cw, sh=.92, ar=True, halo=ha)
    out = float(ease((Q1 + .3 - t) / .5))
    if Q0 - .2 < t < Q1 + .4:
        for i, (s, a) in enumerate((('وَلَا تَخَافِى وَلَا تَحْزَنِىٓۖ', .1), ('إِنَّا رَآدُّوهُ إِلَيْكِ', 5.0), ('وَجَاعِلُوهُ مِنَ ٱلْمُرْسَلِينَ', 8.6))): verse(img, s, 308 + 112 * i, 76, float(ease((t - Q0 - a) / .7)) * out)
        al = float(ease((t - Q0 - .3) / .6)) * out; [text(img, s, 1540 + 70 * i, 53, al, CREAM, sh=.95, halo=INK * .5) for i, s in enumerate(('Do not fear and do not grieve. Indeed,', 'We will return him to you and will make', 'him [one] of the messengers.'))]; text(img, "Qur'an 28:7", 1764, 44, al, CREAM, font='it', sh=.95, halo=INK * .75)
    al = float(ease((t - T['title']) / .7)); text(img, 'The basket', 640, 150, al); text(img, 'on the river', 800, 118, al); al2 = float(ease((t - T['title'] - .5) / .6)); text(img, "Read it in the Qur'an, chapter 28", 960, 52, al2, font='it'); text(img, 'اقرأها في سورة القصص', 1050, 54, al2, ar=True)
    if al2 > 0: g = cv2.resize(LOGO, None, fx=330 / LOGO.shape[1], fy=330 / LOGO.shape[1], interpolation=cv2.INTER_AREA).astype(np.float32) / 255; h, w = g.shape[:2]; q = np.s_[1240:1240 + h, W // 2 - w // 2:W // 2 - w // 2 + w]; m = g[..., 3:] * al2; img[q] = img[q] * (1 - m) + g[..., 2::-1] * m
    return (np.clip(img, 0, 1) ** .97 * 255 + .5).astype(np.uint8)
F.frame = frame
if __name__ == '__main__': F.main()
