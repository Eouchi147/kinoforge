"""The Story: the boys who slept for three hundred years. One engraving, like the basket (its tools are used here): a coin, a cave, a lamp, the sun going round.
sleepers.py out.mp4 [from] [to] | sleepers.py still out.jpg sec...   Times: time-sleepers.json (sleepers_time.py). The boys are never seen close: far off with a lamp, or as shadows that stand up."""
import json, math, numpy as np, cv2
import film as F, basket as B
from basket import *
from scipy.interpolate import splprep, splev
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
T = json.load(open(H / 'time-sleepers.json')); N, C = T['on'], T['cuts']; rs = lambda s: np.random.default_rng(s)
def curve(P, n=120, close=True):
    P = np.array(P, float); P = np.vstack([P, P[:1]]) if close else P; tck, _ = splprep(P.T, s=0, per=close); return np.array(splev(np.linspace(0, 1, n), tck)).T

# --- things ---
def coin(e, x, y, r, sq=1., old=True, rot=0.):  # an ear of wheat inside a ring of dots; worn, or new
    k = .74 if old else .98; el = lambda q, a=0, b=2 * math.pi, n=90: [(x + q * r * math.cos(t), y + q * r * sq * math.sin(t)) for t in np.linspace(a, b, n)]; R_ = rs(4)
    e.fill([(p + r * .05, q + r * .10 * (1.3 - sq * .4)) for p, q in el(1.)], .10, edge=3); ed = [(p + (R_.normal(0, r * .009) if old else 0), q + (R_.normal(0, r * .009) if old else 0)) for p, q in el(1.)]
    e.fill(ed, lambda X, Y: k * (.86 + .22 * np.clip((-(X - x) - (Y - y) / max(sq, .1)) / r, -1, 1)) + (.05 * NF[:Y.shape[0], :Y.shape[1]] if old else 0), lambda X, Y: Y * .9 + 14 * ((X - x) / r) ** 2 * (r / 100), edge=max(2, int(r / 45))); w = max(2, int(r / 60)); e.line(el(.90), w, 150 if old else 255)
    for i in range(44):
        a = i / 44 * 2 * math.pi + rot
        if old and i % 7 in (2, 3): continue
        e.fill(arc(x + .82 * r * math.cos(a), y + .82 * r * sq * math.sin(a), r * .020, r * .020 * sq, 0, 6.28, 8), .12)
    c, s = math.cos(rot), math.sin(rot); P = lambda a, b: (x + r * (a * c - b * s), y + r * sq * (a * s + b * c)); e.line([P(0, .60), P(0, -.44)], w * 2, 170 if old else 255)
    for i in range(7):
        for d in (-1, 1): b = .18 - i * .095; e.fill([P(0, b), P(d * .13, b - .06), P(d * .15, b - .17), P(d * .035, b - .10)], .30 if old else .14, edge=2)
    e.fill([P(0, -.44), P(.045, -.52), P(0, -.63), P(-.045, -.52)], .3 if old else .14, edge=2); [e.fill([P(0, .52), P(d * .20, .34), P(d * .34, .12), P(d * .14, .30)], .36 if old else .18, edge=2) for d in (-1, 1)]
    if old:
        for _ in range(16): a, b = R_.uniform(-.7, .7, 2); q = R_.uniform(-.13, .13, 2); e.line([P(a, b), P(a + q[0], b + q[1])], 2, 130)
def loaf(e, x, y, r, tone=.84):
    e.fill(arc(x + r * .1, y + r * .16, r * 1.04, r * .34, 0, 6.28, 40), .10, soft=5); e.fill(arc(x, y + r * .10, r, r * .33, 0, 6.28, 50), tone * .55, edge=3); e.fill(arc(x, y, r, r * .32, 0, 6.28, 50), lambda X, Y: tone * (.84 + .2 * np.clip((x - X) / r, -1, 1)), lambda X, Y: Y + 9 * ((X - x) / r) ** 2, edge=3)
    for i in range(18): a = i * 2.4; q = .16 + .6 * ((i * .618) % 1); e.fill(arc(x + r * q * math.cos(a), y + r * .32 * q * math.sin(a), r * .035, r * .014, 0, 6.28, 8), .25)
def lampdish(e, x, y, s, k, t):
    e.fill(arc(x, y + 4, s * 1.1, s * .16, 0, 6.28, 30), .05, soft=4); e.fill([(x - s * .8, y - s * .42), (x + s * .55, y - s * .44), (x + s * 1.05, y - s * .62), (x + s * .98, y - s * .34), (x + s * .4, y), (x - s * .5, y)], .20 + .25 * k, lambda X, Y: Y, edge=3); e.line(arc(x - s * .82, y - s * .28, s * .2, s * .17, .5, 5.6, 16), 5)
    if k > .02: e.lamp(x + s, y - s * .8, s * 1.5, k); e.flame(x + s * .98, y - s * .58, s * 1.25 * k ** .5, t)
ASLEEP = [(-.52, -.02), (-.56, -.14), (-.46, -.25), (-.26, -.29), (.02, -.26), (.20, -.27), (.34, -.27), (.44, -.255), (.56, -.19), (.60, -.13), (.55, -.095), (.62, -.07), (.76, -.05), (.78, -.01), (.60, 0), (.2, 0), (-.2, 0)]
AWAKE = [(-.52, -.02), (-.56, -.14), (-.46, -.25), (-.26, -.29), (.02, -.31), (.15, -.42), (.20, -.56), (.30, -.62), (.42, -.55), (.52, -.49), (.50, -.43), (.40, -.40), (.36, -.28), (.42, -.09), (.76, -.05), (.74, 0), (-.1, 0)]
def lying(e, x, y, s, up=0., t=0., tone=.10):  # a dog at the door, paws stretched out
    b = .008 * math.sin(t * 1.9); P = np.array([(a, c - (b if c < -.2 else 0)) for a, c in ASLEEP]) * (1 - up) + np.array(AWAKE) * up; f = lambda q: np.asarray(q) * s + (x, y); e.fill(arc(x + s * .1, y + 2, s * .8, s * .05, 0, 6.28, 40), .03, soft=6)
    tl = curve([(-.50, -.04), (-.66, -.03), (-.80, -.05), (-.90, -.02 - .05 * up * (1 + math.sin(t * 9)))], 14, False); e.fill(f(np.vstack([tl - (0, .022), (tl + (0, .022))[::-1]])), tone); c = f(curve(P)); e.fill(c, lambda X, Y: tone + .22 * np.clip((y - s * .16 - Y) / (s * .3), 0, 1), lambda X, Y: Y + X * .5, edge=3)
    q = lambda A, Z: np.array(A) * (1 - up) + np.array(Z) * up; ear = q([(.34, -.27), (.42, -.245), (.40, -.10), (.32, -.07), (.29, -.16)], [(.20, -.57), (.28, -.59), (.27, -.42), (.20, -.36), (.15, -.45)]); e.fill(f(curve(ear, 40)), .03, edge=2); hp = [(-.50, -.03), (-.40, -.20), (-.22, -.18), (-.14, -.05), (-.10, -.01)]; e.line(f(curve(hp, 24, False)), 3)

def sandals(e, x, y, s, tone=.30):
    for d in (0, .42): X = x + d * s; e.fill([(X - .17 * s, y), (X - .19 * s, y - .5 * s), (X - .10 * s, y - .86 * s), (X + .08 * s, y - .88 * s), (X + .17 * s, y - .5 * s), (X + .12 * s, y)], tone, lambda A, Z: Z, edge=3); e.line([(X - .17 * s, y - .34 * s), (X, y - .68 * s), (X + .15 * s, y - .34 * s)], 5)

# --- inside the cave: its mouth, the plain and the city far below ---
_o = curve([(300, 1190), (250, 1040), (268, 860), (238, 700), (300, 560), (400, 455), (520, 400), (640, 432), (742, 520), (800, 660), (842, 800), (822, 960), (860, 1090), (812, 1196), (560, 1204)], 240); _r = rs(9); _o = _o + gaussian_filter1d(_r.normal(0, 16, (240, 2)), 1.4, axis=0, mode='wrap')
_m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(_m, [np.int32(_o * 16)], 255, cv2.LINE_AA, 4); MOUTH = _m.astype(np.float32) / 255; DIST = cv2.distanceTransform(255 - _m, cv2.DIST_L2, 5).astype(np.float32); FACET = cv2.GaussianBlur(np.kron(_r.uniform(-1, 1, (32, 18)), np.ones((60, 60))).astype(np.float32), (0, 0), 14)
_s = _r.uniform((0, 0), (W, Hh), (150, 2)); _g = (xx + 30 * cv2.resize(_r.standard_normal((40, 22)).astype(np.float32), (W, Hh), interpolation=cv2.INTER_CUBIC), yy); _near = cKDTree(_s).query(np.column_stack([_g[0].ravel(), _g[1].ravel()]), k=2); ROCK = _near[1][:, 0].reshape(Hh, W); SEAM = (_near[0][:, 1] - _near[0][:, 0]).reshape(Hh, W).astype(np.float32); _t = np.clip(((_s - (540, 820)) ** 2).sum(1) ** .5, 1, None); _to = (_s - (540, 820)) / _t[:, None]
ROCKA = np.arctan2(_to[:, 1], _to[:, 0]) + _r.uniform(-.55, .55, 150); ROCKT = _r.uniform(.45, 1.5, 150)[ROCK].astype(np.float32); ROCKV = (xx * np.cos(ROCKA)[ROCK] + yy * np.sin(ROCKA)[ROCK]).astype(np.float32)  # split stone: every face has its own light and its own lines
def plain(day, t, sun=None, old=0., lit=0., stars=1.):
    y0 = 900; e = E(1.); sky(e, y0, .24 + .50 * day, t, None, max(0., 1 - day * 1.6) * stars, sun); q = np.linspace(-20, W + 20, 60); f = .30 + .44 * day
    e.fill(list(zip(q, 850 + 30 * np.sin(q / 130) + 14 * np.sin(q / 47))) + [(W + 20, 960), (-20, 960)], f, lambda X, Y: Y + X * .22, edge=2); e.fill([(-20, 930), (W + 20, 920), (W + 20, 1240), (-20, 1240)], lambda X, Y: f * 1.15 + .06 * np.sin(Y / 17 + 2 * np.sin(X / 120)), lambda X, Y: Y + 7 * np.sin(X / 130)); houses(e, 965, .30 + .45 * day, 8 + int(old), max(1 - day * 1.4, lit), 130, t)
    path = [(560 + 60 * math.sin(v * 5) * (1 - v) + 30 * v, 970 + 240 * v) for v in np.linspace(0, 1, 20)]; e.fill([(a - 3 - 34 * i / 20, b) for i, (a, b) in enumerate(path)] + [(a + 3 + 34 * i / 20, b) for i, (a, b) in enumerate(path)][::-1], min(1., f * 1.5 + .06)); return e
def cave(t, day, sun=None, lampk=0., beam=None, up=0., web=0., old=0., lit=0., dog=True, stars=1.):
    e = plain(day, t, sun, old, lit, stars); rock = 1 - MOUTH; rim = np.exp(-DIST / 60) * (.10 + .55 * day) + np.exp(-DIST / 260) * .20 * day; fl = np.clip((yy - 1196) / 40, 0, 1) * (xx > -1); tn = .05 + .03 * FACET + (rim + .035 + .10 * lampk) * ROCKT * (1 - .55 * np.exp(-SEAM / 5)) * (1 - fl) + rim * fl * .5 + fl * (.05 + .16 * day * np.exp(-(yy - 1196) / 260))
    e.t = e.t * MOUTH + tn * rock; e.v = np.where(MOUTH > .5, e.v, np.where(yy > 1200, yy + 5 * np.sin(xx / 70), ROCKV)).astype(np.float32); e.o = (e.o * MOUTH).astype(np.uint8); e.w *= MOUTH; e.line(np.vstack([_o, _o[:1]]), 4)
    if beam:  # the sun's light on the floor leans to one side
        x, k = beam; m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32([(330, 1200), (800, 1200), (900 + x, 1560), (180 + x, 1560)])], 255); m = cv2.GaussianBlur(m, (0, 0), 16).astype(np.float32) / 255 * k * (yy > 1198) * np.clip((1640 - yy) / 300, 0, 1); e.t += (.86 - e.t) * m; e.w = np.maximum(e.w, .6 * m)
    if lampk > .02: e.lamp(250, 1290, 330, .62 * lampk); e.lamp(796, 1340, 270, .46 * lampk)
    for i, (x, l) in enumerate(((965, 520), (1000, 560), (1040, 500))): e.line([(x - 40, 1330), (x + 26 + i * 12, 1330 - l)], 11); e.line([(x - 43, 1326), (x + 21 + i * 12, 1330 - l)], 2, 60)
    lampdish(e, 742, 1392, 58, lampk * .9, t + 4)  # a second lamp: under their prayer no light burns alone; and no sandals here, the words of the Qur'an stand above
    lampdish(e, 190, 1350, 66, lampk, t)
    if web > 0:  # spiders had time
        for a in np.linspace(.05, 1.5, 6): e.line([(292, 520), (292 + 230 * math.cos(a), 520 + 230 * math.sin(a) - 60)], 2, int(150 * web))
        for r in (70, 120, 170, 215): e.line([(292 + r * math.cos(a) * (1 - .05 * (i % 2)), 520 + r * math.sin(a) - 60 * r / 230) for i, a in enumerate(np.linspace(.05, 1.5, 11))], 2, int(130 * web))
    if dog: lying(e, 560, 1236, 270, up, t)
    return e

# --- shadows on a wall: people bowing low, and some who stand up ---
STAND = [(-.13, 0), (-.15, -.40), (-.17, -.68), (-.10, -.79), (-.05, -.81), (-.075, -.88), (-.06, -.97), (0, -1), (.06, -.97), (.075, -.88), (.05, -.81), (.10, -.79), (.17, -.68), (.15, -.40), (.13, 0)]
BOW = [(-.20, 0), (-.24, -.12), (-.22, -.27), (-.12, -.36), (.02, -.37), (.14, -.32), (.24, -.24), (.31, -.21), (.37, -.15), (.36, -.07), (.31, -.03), (.36, -.01), (.30, 0), (.1, 0), (0, 0)]
def crowd(up, t, idol=1., only=False):
    m = np.zeros((Hh, W), np.uint8); f = lambda P: cv2.fillPoly(m, [np.int32(np.asarray(P, float) * 16)], 255, cv2.LINE_AA, 4)
    if idol: a = [(-170, 0), (-170, -150), (-130, -150), (-130, -190), (-84, -190), (-96, -470), (-128, -640), (-112, -690), (-44, -708), (-40, -740), (-62, -780), (-58, -850), (58, -850), (62, -780), (40, -740), (44, -708), (112, -690), (128, -640), (96, -470), (84, -190), (130, -190), (130, -150), (170, -150), (170, 0)]; f([(930 + x, 1290 + y) for x, y in a])
    r = rs(5); st = {1: 0., 2: .3, 4: .6, 5: 1.}
    for i in range(-1, 9) if only else range(6):  # each one bows low by himself; some of them rise. At the end the row has no end: nobody counts them
        x = 40 + i * 142; s = 500 * r.uniform(.93, 1.05); k = e_((up - st[i]) / 1.1) if i in st else float(only)
        P = np.array(BOW) * (1 - k) + np.array(STAND) * k; P[:, 0] += .004 * math.sin(t * 1.3 + i) * -P[:, 1]; f(curve(P, 90) * np.array([.80 * (1 - k) + .66 * k, 1]) * s * (.74 + .36 * k) + (x - 20, 1290))
    return m.astype(np.float32) / 255
def temple(t, up, light=1., idol=1., only=False):
    e = E(.80 + .04 * NZ + .04 * NF, yy + 2 * NZ); r = rs(3)
    for j in range(12):  # great blocks of stone
        y = 90 + j * 112; e.line([(0, y), (W, y + 3)], 3); [e.line([(x, y), (x + 2, y + 112)], 3) for x in np.arange(-200 + (j % 2) * 150 + r.uniform(-20, 20), W, 300)]
    e.fill([(-9, 1290), (W + 9, 1290), (W + 9, Hh), (-9, Hh)], lambda X, Y: .52 + .05 * np.sin(X / 90 + Y / 31), lambda X, Y: Y * .8 + 6 * np.sin(X / 130 + Y / 60), edge=4); L = np.exp(-((xx - 430) / 640) ** 2 - ((yy - 860) / 760) ** 2); e.t = e.t * (.52 + .62 * L * light); e.w = np.maximum(e.w, .42 * L * light); e.dark(cv2.GaussianBlur(crowd(up, t, idol, only), (0, 0), 3), .86); return e

# ---- the pictures ----
def s0(t):  # the bakery: an oven, warm bread, and a coin on the counter
    e = E(.34 + .05 * NZ + .04 * NF, yy + xx * .08 + 2.4 * NZ); fl = 1 + .05 * math.sin(t * 9) + .04 * math.sin(t * 21)
    for j in range(16):
        for i in range(8): a, b = -40 + i * 156 + (j % 2) * 78, 60 + j * 62; e.fill([(a, b), (a + 146, b + 2), (a + 145, b + 54), (a + 1, b + 52)], .34 + .05 * math.sin(i * 7 + j * 3), lambda X, Y: Y + X * .08, edge=2)
    A = lambda r, h: [(700 - r, 960)] + arc(700, 960 - h, r, r, math.pi, 2 * math.pi, 40) + [(700 + r, 960)]; e.fill(A(300, 150), .52, lambda X, Y: np.arctan2(Y - 810, X - 700) * 200, edge=5); e.fill(A(230, 130), .04, edge=5)
    for i in range(7): x = 540 + i * 54; e.fill(arc(x, 952, 46, 17, 0, 6.28, 14), .3, edge=3); e.flame(x, 948, (120 + 60 * math.sin(i * 2.2)) * (1 + .12 * math.sin(t * 7 + i * 2)), t + i)
    e.lamp(700, 850, 330, .95 * fl); e.fill([(-9, 958), (W + 9, 958), (W + 9, 1010), (-9, 1010)], .5, edge=4)
    e.fill([(-9, 1060), (W + 9, 1060), (W + 9, 1420), (-9, 1420)], lambda X, Y: .62 + .10 * np.sin(Y / 11 + 3 * np.sin(X / 210)) + .16 * np.exp(-((X - 680) / 330) ** 2), lambda X, Y: Y + 6 * np.sin(X / 190 + Y / 40), edge=5); e.fill([(-9, 1420), (W + 9, 1420), (W + 9, Hh), (-9, Hh)], .15, lambda X, Y: X, edge=5)
    for x, y, n in ((180, 1150, 5), (905, 1130, 3)): [loaf(e, x + 5 * math.sin(i * 2), y - i * 36, 150) for i in range(n)]
    u = t - N['coin']  # it drops, turns on its edge, and lies down
    if u > -.35: d = max(0., -u / .35); y = 1255 - 330 * d; k = 1 - math.exp(-max(0., u) * 1.9); sp = abs(math.cos(6.5 * u - 3 * u * math.exp(-u))) if u < 1.6 else 1; sp = sp * (1 - e_((u - .5) / 1.1)) + e_((u - .5) / 1.1); coin(e, 545, y, 112, .14 + .30 * k * sp + .02, True, .3 + 2.2 * max(0, 1.6 - u) if u < 1.6 else .3)
    return e
def s1(t):  # the old coin, and a new one from today
    e = E(.60 + .05 * NF, yy + 7 * np.sin(xx / 190 + yy / 60)); e.t = e.t + .06 * np.sin(yy / 13 + 3 * np.sin(xx / 220)); e.lamp(300, 500, 620, .55); coin(e, 540, 800, 340, .97, True, .16 + .012 * (t - C[0])); k = e_((t - N['old'] + .35) / .5)
    if k > 0: coin(e, 840, 1200 - 120 * (1 - k) + 0, 150, .97, False, -.2)
    return e
def s2(t):  # the shadow of the sun clock runs backwards
    u = t - C[1] + .6; g = e_(u / 4.6); ang = 1.0 + 0 * u - 13.5 * g; dy = math.cos(ang) * .5 + .5; day = .35 + .65 * dy; e = E(.76 + .05 * NF, yy * .9 + 5 * np.sin(xx / 160 + yy / 70)); e.t = (e.t * (.35 + .72 * day)).astype(np.float32); cx, cy, r = 540, 860, 400; e.fill([(350, 1100), (730, 1100), (700, 1190), (690, Hh), (390, Hh), (380, 1190)], .26 + .40 * day, lambda X, Y: X * 1.2, edge=5); e.fill(arc(cx + 30, cy + 60, r * 1.12, r * .84, 0, 6.28, 90), .12, soft=14); e.fill(arc(cx, cy + 34, r * 1.08, r * .80, 0, 6.28, 90), .30 * day + .1, lambda X, Y: X, edge=4); e.fill(arc(cx, cy, r * 1.08, r * .80, 0, 6.28, 90), .30 + .62 * day, lambda X, Y: Y + X * .2, edge=5); e.line(arc(cx, cy, r * .96, r * .71, 0, 6.28, 90), 3)
    for i in range(24): a = i / 24 * 2 * math.pi; q = .80 if i % 2 else .72; e.line([(cx + r * q * math.cos(a), cy + r * q * .74 * math.sin(a)), (cx + r * .94 * math.cos(a), cy + r * .94 * .74 * math.sin(a))], 4 if i % 2 else 7)
    sx, sy = cx + r * .80 * math.cos(ang), cy + r * .80 * .74 * math.sin(ang); nx, ny = -math.sin(ang) * 26, math.cos(ang) * 18; e.fill([(cx - nx, cy - ny), (sx, sy), (cx + nx, cy + ny)], .04 + .3 * (1 - day), soft=2); e.fill([(cx - 26, cy + 12), (cx - 6, cy - 270), (cx + 12, cy - 270), (cx + 96, cy + 30), (cx + 20, cy + 40)], .52 * day + .1, lambda X, Y: X, edge=5); e.fill([(cx + 20, cy + 40), (cx + 4, cy - 270), (cx + 12, cy - 270), (cx + 96, cy + 30)], .16, edge=3); return e
def s3(t): return temple(t, t - N['stand'])
def s4(t):  # what they leave: a warm lamp, a bed, an open door
    u = t - C[3]; e = E(.30 + .04 * NZ + .04 * NF, yy + xx * .10 + 2.4 * NZ); L = np.exp(-((xx - 210) / 480) ** 2 - ((yy - 720) / 520) ** 2); e.t = e.t * (.65 + 1.5 * L); e.w = .5 * L; o = e_((u + .4) / 1.6)
    e.fill([(560, 1240), (560, 420), (930, 420), (930, 1240)], .3, edge=6); q = [(585, 1240), (585, 445), (905, 445), (905, 1240)]; p = river_night(t); m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(q)], 255); b = m > 0; e.t[b] = p.t[b]; e.v[b] = p.v[b]; e.o[b] = p.o[b]; e.w[b] = p.w[b]; e.line(q + q[:1], 5)
    a = 1.45 * o; w = 320 * math.cos(a); d = 60 * math.sin(a); e.fill([(905, 445), (905 - w, 445 - d), (905 - w, 1240 + d), (905, 1240)], .34, lambda X, Y: X * 1.1, edge=5); e.fill([(-9, 1240), (W + 9, 1240), (W + 9, Hh), (-9, Hh)], .20, lambda X, Y: Y + 6 * np.sin(X / 130), edge=4); mo = [(590, 1242), (900, 1242), (760, 1500), (330, 1500)]; e.fill(mo, .46, lambda X, Y: Y, soft=9)
    e.fill([(30, 1330), (30, 1130), (470, 1130), (540, 1230), (540, 1430), (100, 1430)], .22, lambda X, Y: X, edge=4); e.fill([(30, 1130), (470, 1130), (545, 1236), (100, 1236)], .74, lambda X, Y: Y + X * .1, edge=4); e.fill(curve([(70, 1120), (150, 1086), (230, 1108), (240, 1160), (170, 1186), (90, 1170)], 50), .90, lambda X, Y: X + Y, edge=4)  # the pillow
    e.fill(curve([(360, 1136), (470, 1122), (560, 1226), (598, 1310), (566, 1392), (480, 1410), (432, 1350), (440, 1290), (400, 1210)], 80), lambda X, Y: .52 + .22 * np.sin((X - Y * .5) / 26), lambda X, Y: X * .9 - Y * .4, edge=4)  # a blanket thrown off
    e.fill([(130, 830), (300, 830), (300, 852), (130, 852)], .5, edge=4); lampdish(e, 200, 830, 52, 1., t); return e
def river_night(t): e = E(1.); sky(e, 1000, .16, t, (760, 600), 1.); q = np.linspace(500, 960, 30); e.fill(list(zip(q, 940 - 190 * np.exp(-((q - 700) / 120) ** 2) + 10 * np.sin(q / 23))) + [(960, 1250), (500, 1250)], .22, lambda X, Y: Y + X * .4, edge=3); e.fill([(500, 1100), (960, 1080), (960, 1250), (500, 1250)], .40, lambda X, Y: Y + 5 * np.sin(X / 60), edge=2); return e
def s5(t):  # up the mountain at night, one lamp, a dog behind
    e = E(1.); sky(e, 1100, .15, t, (250, 330), 1.); hill = lambda x: 1330 - 800 * np.exp(-((x - 720) / 330) ** 2) - 60 * np.sin(x / 90) - 24 * np.sin(x / 37 + 1); q = np.linspace(-20, W + 20, 140); far = 1050 - 130 * np.exp(-((q - 120) / 200) ** 2) + 16 * np.sin(q / 60); e.fill(list(zip(q, far)) + [(W + 20, Hh), (-20, Hh)], .30, lambda X, Y: Y + X * .2, edge=2)
    e.fill(list(zip(q, hill(q))) + [(W + 20, Hh), (-20, Hh)], lambda X, Y: .30 - .20 * np.clip((X - 700) / 300, -.4, 1) + .04 * np.sin(Y / 47 + 2 * np.sin(X / 83)), lambda X, Y: X * .75 + Y * .55 + 6 * np.sin(Y / 60), edge=4); mx, my = 708, 690; e.fill(curve([(mx - 66, my + 60), (mx - 60, my - 10), (mx - 10, my - 62), (mx + 44, my - 30), (mx + 62, my + 60), (mx, my + 66)], 60), .02, edge=4)
    W_ = curve([(-60, 1330), (150, 1270), (420, 1262), (620, 1210), (600, 1110), (470, 1050), (520, 960), (690, 910), (780, 850), (730, 780), (705, 742)], 400, False); d = np.linspace(1, .42, 400)[:, None]; n = np.gradient(W_, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.hypot(*n.T)[:, None]; e.fill(np.vstack([W_ + n * 17 * d, (W_ - n * 17 * d)[::-1]]), .60, lambda X, Y: Y)
    u = (t - C[4] + .8) / (C[5] - C[4] + 1.4); at_ = lambda k: (W_[int(np.clip(k, 0, 1) * 399)], .42 + .58 * (1 - float(np.clip(k, 0, 1)))); g = .20 + .66 * u
    for i in range(5, -1, -1):
        (x, y), s = at_(g - i * .045); (x2, _), _ = at_(g - i * .045 + .01); dr = 1 if x2 >= x else -1; z = 112 * s; st = math.sin(t * 7 + i * 1.7)
        if i == 5: dogwalk(e, x, y, z * .62, dr, t); continue
        for k in (-1, 1): e.line([(x, y - z * .40), (x + k * st * z * .15, y)], max(3, int(z * .09)))
        e.fill([(x - z * .13, y - z * .28), (x - z * .11, y - z * .74), (x + z * .11, y - z * .74), (x + z * .13, y - z * .28)], .03); e.fill(arc(x, y - z * .87, z * .10, z * .12, 0, 6.28, 16), .03)
        if i == 0: lx, ly = x + dr * z * .34, y - z * .46; e.line([(x, y - z * .64), (lx, ly - z * .10)], max(3, int(z * .06))); e.lamp(lx, ly, z * .85, .9); e.fill(arc(lx, ly, z * .09, z * .11, 0, 6.28, 14), 1.05, edge=2)
    return e
def dogwalk(e, x, y, z, d, t):
    f = lambda P: [(x + d * a * z, y - b * z) for a, b in P]; s = math.sin(t * 11) * .14
    for q, k in ((-.42, s), (-.36, -s), (.34, -s), (.40, s)): e.line(f([(q, .45), (q + k, 0)]), max(3, int(z * .10)))
    e.fill(f([(-.5, .42), (-.5, .66), (.2, .68), (.42, .92), (.60, .98), (.86, .80), (.84, .70), (.60, .70), (.50, .42)]), .03); e.line(f([(-.48, .62), (-.70, .84 + .05 * math.sin(t * 15))]), max(3, int(z * .08)))
def s6(t): k = 1 - e_((t - N['close']) / 1.8); return cave(t, .0, None, .06 + .94 * k if k > .02 else 0., up=1 - e_((t - N['close'] - .6) / 1.5))
def s7(t):  # the sun rises, leans away, sets, and rises again, faster
    a, d = N['up'] - .4, N['down']; T1 = N['turn'] + .4
    if t < T1: u = np.clip((t - a) / (T1 - a), 0, 1); u = float(u)
    else: u = 1 + (1 - math.cos(min(1., (t - T1) / (C[7] - T1 + .8)) * 1.45)) * 4.2
    p = u % 1; h = math.sin(math.pi * p); day = float(np.clip(h * 2.2, 0, 1)); x = 215 + 650 * p; y = 905 - 420 * h; return cave(t, day * .9, (x, y, day) if p > .015 else None, 0., (420 * (.5 - p) * 1.5, day * (.95 - .5 * (1 - abs(2 * p - 1)))) if day > .05 else None, web=float(np.clip((u - 1) / 3, 0, 1)), old=0, stars=1.)
def s8(t):  # outside, the kings go and the city changes
    u = (t - C[7] + .7) / (C[8] - C[7] + 1.4); dys = .5 + .5 * math.sin(u * 17 - 1.2); L = e_((t - N['learns'] + .4) / 1.4); day = (.30 + .45 * dys) * (1 - L) + .30 * L; e = E(1.); y0 = 1010; sky(e, y0, .16 + .6 * day, t, None, max(0, 1 - day * 1.8), (330 + 420 * ((u * 2.7) % 1), 940 - 520 * math.sin(math.pi * ((u * 2.7) % 1)), dys * (1 - L)) if L < .98 else None)
    q = np.linspace(-20, W + 20, 60); e.fill(list(zip(q, 900 + 40 * np.sin(q / 150 + 1) + 14 * np.sin(q / 47))) + [(W + 20, 1100), (-20, 1100)], .25 + .5 * day, lambda X, Y: Y + X * .22, edge=2)
    r = rs(14)
    for row, (by, z) in enumerate(((1020, .8), (1090, 1.05), (1180, 1.35))):
        x = -60 - 30 * row
        while x < W + 40:
            w, h = r.uniform(100, 190) * z, r.uniform(70, 170) * z; b0, b1, ph = r.uniform(-.4, .55), r.uniform(.45, .95), r.uniform(); g = e_((u - b0) / .14) * (1 - e_((u - b1) / .12) * (ph < .55)); h2 = h * g + (r.uniform(70, 170) * z * e_((u - b1 - .08) / .14) if ph < .55 else 0)
            if h2 > 3:
                tn = (.34 + .5 * day) * (1 - .1 * row); e.fill([(x, by + 8), (x, by - h2), (x + w * .66, by - h2), (x + w * .66, by + 8)], tn, lambda X, Y: X, edge=3); e.fill([(x + w * .66, by + 8), (x + w * .66, by - h2), (x + w, by - h2 + 9), (x + w, by + 6)], tn * .45, lambda X, Y: X, edge=3)
                if h2 > 46: wx, wy = x + w * .24, by - h2 + 20; on = L * (ph + .4 > .5); e.fill([(wx, wy), (wx + 20 * z, wy), (wx + 20 * z, wy + 28 * z), (wx, wy + 28 * z)], .05 + on, edge=2); on > .05 and e.lamp(wx + 10 * z, wy + 14 * z, 34 * z, on)
            x += w + r.uniform(0, 26)
        e.fill([(-9, by + 5), (W + 9, by + 5), (W + 9, by + 80), (-9, by + 80)], .3 + .4 * day, lambda X, Y: Y + 5 * np.sin(X / 90))
    e.fill([(-9, 1240), (W + 9, 1236), (W + 9, Hh), (-9, Hh)], .22 + .2 * day, lambda X, Y: Y + 6 * np.sin(X / 120), edge=3); f = max(0., t - N['kings'] - .5); an = min(1.50, .9 * f * f); bz = 1.0 if an < 1.5 else 1.
    for i, x in enumerate((150, 930)):  # a king's column; one falls
        a = an if i == 1 else 0; c, s = math.cos(-a), math.sin(-a); P = lambda pts, x=x: [(x - 60 * (a > 0) + (p + 60 * (a > 0)) * c - q * s, 1330 + (p + 60 * (a > 0)) * s + q * c) for p, q in pts]; tn = .34 + .5 * day; e.fill([(x - 100, 1330), (x - 100, 1380), (x + 100, 1380), (x + 100, 1330)], tn, edge=4); e.fill(P([(-62, 0), (-50, -560), (50, -560), (62, 0)]), tn, (lambda X, Y: X * 1.3) if a < .8 else (lambda X, Y: Y * 1.3), edge=5); [e.line(P([(o, -8), (o * .84, -552)]), 3) for o in (-36, -12, 12, 36)]; e.fill(P([(-86, -560), (-92, -624), (92, -624), (86, -560)]), tn * 1.1, edge=5)
    return e
def s9(t):  # morning: cold lamp, a spider's web, the dog lifts its head
    k = e_((t - N['wake'] + .3) / 1.4); return cave(t, .55 + .35 * k, (690, 640, .6 + .4 * k), 0., (-170, .75 * k), up=k, web=1., old=0)
def s10(t):  # what he sees as he walks in: his own shadow in front of him, doors open, bread
    u = t - C[9]; e = E(1.); vy, vx = 760, 540; sky(e, 900, .74, t); z0 = .55 * u; bob = 5 * math.sin(t * 5.6); G = lambda x, y, z: (vx + x / z * 620, vy + bob + (1.55 - y) / z * 620); e.fill([G(-3, 0, .8), G(3, 0, .8), G(3, 0, 60), G(-3, 0, 60)], lambda X, Y: .80 + .08 * np.sin(X / 60 + Y / 21), lambda X, Y: Y * .9 + 5 * np.sin(X / 110)); r = rs(12); H_ = []
    for i in range(11): H_.append((i, r.uniform(3.0, 4.6), r.uniform(0, 1), r.uniform(0, 1), r.uniform(3.0, 4.6)))
    for i, h1, a, b, h2 in reversed(H_):
        n, f = 1.2 + i * 2.6 - z0, 1.2 + (i + .94) * 2.6 - z0
        if f < .75: continue
        n = max(n, .72)
        for sd, h, o in ((-1, h1, a), (1, h2, b)):
            X = 2.7 * sd; tn = .88 if sd < 0 else .72; e.fill([G(X, 0, n), G(X, h, n), G(X, h, f), G(X, 0, f)], tn, lambda A, Z: Z, edge=4); e.fill([G(X, h, n), G(X + sd * 9, h, n), G(X + sd * 9, 0, n), G(X, 0, n)], .52, lambda A, Z: A, edge=4); m0 = 1.2 + i * 2.6 - z0; d0, d1 = m0 + .7, m0 + 1.45
            if d0 > .8:
                e.fill([G(X, 0, d0), G(X, 2.0, d0), G(X, 2.0, d1), G(X, 0, d1)], .08, edge=4); e.fill([G(X, 0, d1), G(X, 2.0, d1), G(X - sd * .55, 2.0, d1 + .15), G(X - sd * .55, 0, d1 + .15)], .5, lambda A, Z: A * 1.2, edge=4)  # an open door
                if o > .35: e.fill([G(X, 2.75, d0 - .3), G(X, 2.75, d1 + .3), G(X - sd * .85, 2.3, d1 + .3), G(X - sd * .85, 2.3, d0 - .3)], lambda A, Z: .62 + .3 * np.sign(np.sin(Z / 9)), lambda A, Z: Z, edge=4)
                if o < .6: (x, y), (x1, _) = G(X - sd * .45, 0, d0 - .25), G(X - sd * .15, 0, d0 - .25); w = abs(x - x1); e.fill([(x - w * .5, y), (x - w * .65, y - w), (x + w * .65, y - w), (x + w * .5, y)], .4, edge=3); [e.fill([(x, y - w), (x + w * 1.1 * math.cos(q) - 4, y - w - w * 1.1 * math.sin(q)), (x + w * 1.4 * math.cos(q + .05 * math.sin(t * 2 + q)), y - w - w * 1.5 * math.sin(q)), (x + w * .9 * math.cos(q) + 6, y - w - w * .9 * math.sin(q))], .16) for q in np.linspace(.3, 2.8, 9)]
    for i in range(3): bx, by = 300 + i * 190 + 46 * t % 260, 330 + 60 * (i % 2) + 14 * math.sin(t + i); fw = math.sin(t * 9 + i * 2) * 20; e.line([(bx - 34, by - fw), (bx - 12, by - 5), (bx, by), (bx + 12, by - 5), (bx + 34, by - fw)], 5)
    k = e_((u + .2) / 1.4); m = np.zeros((Hh, W), np.uint8); w = math.sin(t * 5.6); g = lambda p, h: G(.12 + p * (1.25 + 1.1 * h) + .02 * w, 0, .74 + h * 1.75 * k); body = [(-.15, .62), (-.19, .74), (-.15, .80), (-.05, .825), (-.045, .85), (.045, .85), (.05, .825), (.15, .80), (.19, .74), (.15, .62), (.19, .22), (-.19, .22)]
    for P in (body, [(.082 * math.cos(a), .955 + .125 * math.sin(a)) for a in np.linspace(0, 6.28, 24)], [(-.11, .26), (-.01, .26), (-.03 - .04 * w, .0), (-.12 - .04 * w, .0)], [(.01, .26), (.11, .26), (.12 - .04 * w, .0), (.03 - .04 * w, .0)], [(-.19, .75), (-.13, .70), (-.17 - .03 * w, .42), (-.23 - .03 * w, .42)], [(.19, .75), (.13, .70), (.17 - .03 * w, .42), (.23 - .03 * w, .42)]): cv2.fillPoly(m, [np.int32(np.array([g(*q) for q in P]) * 16)], 255, cv2.LINE_AA, 4)
    e.dark(cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255, .80); return e
def s11(t):  # the end of the story, seen from the door of the cave: plain morning light, no sun under the words about God
    k = e_((t - N['night'] + 1.6) / 4.2); return cave(t, .05 + .85 * k, None, 0., None, up=1., web=.6, lit=1., old=0)
def s12(t):  # only those who stood
    return temple(t, 9., 1.05 + .25 * e_((t - N['stood'] + .5) / 1.2), 0, True)
B.T, B.N, B.C, F.T = T, N, C, T; B.SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]; B.MIX = [1., 1.4, 1.4, 1.4, 1.2, 1.6, 1.4, 1.5, 1.6, 1.4, 1.5, 1.6]; B.PUSH = [(1, 1.16, 545, 1200), (1, 1.05, 540, 900), (1.05, 1, 540, 860), (1, 1.05, 420, 1100), (1, 1.07, 740, 1420), (1, 1.05, 700, 800), (1, 1.06, 540, 1000), (1.04, 1, 540, 960), (1, 1.03, 540, 1000), (1, 1.05, 540, 1100), (1, 1, 540, 960), (1, 1.10, 540, 900), (1.05, 1, 420, 1000)]
Q0, Q1 = T['quiet'][0]; LIT = {10}
def tone(t0): return (INK * .55, PAP * 1.02) if sum(c <= t0 + .3 for c in C) in LIT else (CREAM, INK * .28)
def frame(t):
    img = B.scene(t); v = e_((t - T['black']) / 1.2); img = img * (1 - v) + INK * .16 * v; n = int(t * FPS); fl = 1 + .012 * math.sin(n * 1.7) + .010 * math.sin(n * .63); img = img * (VIG * fl)[..., None]; img = cv2.warpAffine(img.astype(np.float32), np.float32([[1, 0, .7 * math.sin(n * 1.3)], [0, 1, .9 * math.sin(n * .9)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT); img = img + np.roll(GR[n % 8] * .024, (n * 137) % 900, 0)[..., None]; r = np.random.default_rng(n)
    for _ in range(int(r.integers(0, 4))): x, y = r.integers(0, W), r.integers(0, Hh); cv2.circle(img, (int(x), int(y)), int(r.integers(1, 4)), (.12, .1, .08) if r.random() < .6 else (.95, .9, .8), -1, cv2.LINE_AA)
    for t0, t1, en, ar in T['say']:
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .18)); cw, ha = tone(t0)
        if al > 0 and cw is not CREAM: img = B.wash(img, al)
        if al > 0: L = B.lines(en, 84); y = 1500 - 46 * (len(L) - 1); [text(img, s, y + 92 * i, min(84, int(84 * 980 / fell(84).getlength(s))), al, cw, sh=.92, halo=ha) for i, s in enumerate(L)]; f_ = ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), 62).getlength(ar, direction='rtl', language='ar'); text(img, ar, 1650 if len(L) > 1 else 1625, min(62, int(62 * 980 / f_)), al, cw, sh=.92, ar=True, halo=ha)
    out = float(ease((Q1 + .3 - t) / .5))
    if Q0 - .2 < t < Q1 + .4:
        for i, (s, a) in enumerate((('إِذْ أَوَى ٱلْفِتْيَةُ إِلَى ٱلْكَهْفِ', .1), ('فَقَالُوا۟ رَبَّنَآ ءَاتِنَا مِن لَّدُنكَ رَحْمَةًۭ', 3.1), ('وَهَيِّئْ لَنَا مِنْ أَمْرِنَا رَشَدًۭا', 9.5))): B.verse(img, s, 150 + 98 * i, 70, float(ease((t - Q0 - a) / .7)) * out)
        for i, (s, a) in enumerate((('When the youths retreated to the cave and said,', .3), ('“Our Lord, grant us from Yourself mercy', 3.3), ('and prepare for us from our affair', 9.7), ('right guidance.”', 9.7))): text(img, s, 1514 + 60 * i, 48, float(ease((t - Q0 - a) / .6)) * out, CREAM, sh=.92, halo=INK * .28)
        text(img, "Qur'an 18:10", 1756, 44, float(ease((t - Q0 - .3) / .6)) * out, CREAM, font='it', sh=.9, halo=INK * .28)
    al = float(ease((t - T['title']) / .7)); text(img, 'The boys who slept', 640, 118, al); text(img, 'three hundred years', 780, 104, al); al2 = float(ease((t - T['title'] - .5) / .6)); text(img, "Read it in the Qur'an, chapter 18", 940, 52, al2, font='it'); text(img, 'اقرأها في سورة الكهف', 1030, 54, al2, ar=True)
    if al2 > 0: g = cv2.resize(B.LOGO, None, fx=330 / B.LOGO.shape[1], fy=330 / B.LOGO.shape[1], interpolation=cv2.INTER_AREA).astype(np.float32) / 255; h, w = g.shape[:2]; q = np.s_[1240:1240 + h, W // 2 - w // 2:W // 2 - w // 2 + w]; m = g[..., 3:] * al2; img[q] = img[q] * (1 - m) + g[..., 2::-1] * m
    return (np.clip(img, 0, 1) ** .97 * 255 + .5).astype(np.uint8)
F.frame = frame
if __name__ == '__main__': F.main()
