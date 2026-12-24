"""The Story, the whole film of the army and the elephant: film.py's map, hills and birds, then the camp, the camels, the house, the morning.
full.py out.mp4 [from] [to] | full.py still out.jpg sec...   Times: time-full.json, made by full_time.py from the narrator's own words."""
import sys, json, math, numpy as np, cv2
import film as F
from film import *
T = json.load(open(H / 'time-full.json')); F.T = T['one']; F.DONE.clear(); N = T['on']; CAM = np.load(H / 'camel.npz')['c']; BIG = [BD[i] for i in (5, 3, 8, 7)]
paper = lambda: np.tile((PAP * 1.0)[None, None], (Hh, W, 1)).astype(np.float32) * (1.05 - .16 * (yy / Hh))[..., None]
def hatch(img, dk=0., low=1500, phase=0.):  # the engraved sky: level lines, thicker as it darkens
    L = np.abs(((yy + 3 * np.sin(xx / 210 + yy / 90 + phase)) / 9.) % 1 - .5) * 2; th = np.clip(.10 + .20 * (1 - yy / 1000) + .75 * dk * (1 - .35 * yy / 1000), 0, 1); k = np.clip((th - L) * 4 + .3, 0, 1) * (yy < low); return img * (1 - .8 * k[..., None]) + INK * .8 * k[..., None]
def layers(img, only, dx, push, y=1150):
    if F.HILL is None: F.HILL = F.hills()
    for i in only:
        c, a = F.HILL[i]; s = push ** (1 + i * .5); M = np.float32([[s, 0, W / 2 - s * (750 + dx * (.35 + .5 * i) * .4)], [0, s, y - s * 1150]]); m = cv2.warpAffine(a, M, (W, Hh))[..., None]; img = img * (1 - m) + cv2.warpAffine(c, M, (W, Hh), borderValue=tuple(float(v) for v in PAP * .93)) * m
    return img
def beast(img, src, x, y, h, feet, tall, cx, flip=1., rot=0., kneel=0., dark=0., tone=(.86, .77, .62), gain=1.22, shadow=.5):
    """a photograph of an animal, feet at x, y; flip from 1 to -1 turns the cut-out over like a card; kneel folds the legs"""
    e = src.astype(np.float32)
    if kneel > 0: leg = tall * .40; keep = leg * (1 - .70 * kneel); r = np.arange(e.shape[0], dtype=np.float32); q = np.where(r > feet - keep, feet - (feet - r) * leg / keep, r - (leg - keep)); e = cv2.remap(e, np.tile(np.arange(e.shape[1], dtype=np.float32), (e.shape[0], 1)), np.tile(q.clip(0)[:, None], (1, e.shape[1])).astype(np.float32), cv2.INTER_LINEAR)
    s = h / tall; f = flip if abs(flip) > .04 else .04; a = math.radians(rot); c, d = math.cos(a) * s, math.sin(a) * s; M = np.float32([[c * f, -d, x - c * f * cx + d * feet], [d * f, c, y - d * f * cx - c * feet]])
    if shadow: sh = np.zeros((Hh, W), np.uint8); cv2.ellipse(sh, (int(x + h * .04), int(y - 2)), (int(h * .56 * max(.12, abs(f))), int(h * .055)), 0, 0, 360, 255, -1, cv2.LINE_AA); img = img * (1 - shadow * cv2.GaussianBlur(sh, (0, 0), max(1, h * .02)).astype(np.float32)[..., None] / 255)
    if s < .8: e = cv2.GaussianBlur(e, (0, 0), .42 / s)
    g = cv2.warpAffine(e[..., 0], M, (W, Hh), flags=cv2.INTER_CUBIC, borderValue=90) / 255; al = cv2.warpAffine(e[..., 1], M, (W, Hh)) / 255; g = np.clip((g - .10) * gain, 0, 1)[..., None]; col = (INK * .55 * (1 - g) + np.array(tone, np.float32) * g) * (1 - dark); return img * (1 - al[..., None]) + col * al[..., None]
elep = lambda img, i, x, y, h, **k: beast(img, EL[WALK[i % len(WALK)]], x, y, h, 940, 800, 700, **k)
camel = lambda img, i, x, y, h, **k: beast(img, CAM[i % 10], x, y, h, 490, 440, 450, tone=(.93, .84, .68), gain=1.3, **k)
def line(img, P, w=2, col=INK): cv2.polylines(img, [np.int32(np.array(P) * 8)], False, tuple(float(v) for v in col), w, cv2.LINE_AA, 3)
def shape(img, P, col): cv2.fillPoly(img, [np.int32(np.array(P) * 8)], tuple(float(v) for v in col), cv2.LINE_AA, 3)
def ground(img, y0, seed=1, pan=0.):  # a stony plain: short strokes, longer and further apart as they come near
    r = np.random.default_rng(seed); q = np.clip((yy - y0 + 14 * np.sin(xx / 260 + pan / 260)) / 2, 0, 1)[..., None]; img = img * (1 - q) + PAP * (.90 + .05 * ((yy - y0) / 900))[..., None] * q
    for _ in range(420):
        u = r.uniform(0, 1) ** 1.6; y = y0 + 24 + u * 760; x = (r.uniform(0, 1800) - pan * (.35 + u)) % 1800 - 300; n = 10 + 70 * u * r.uniform(.3, 1)
        if y > 1440: continue
        [line(img, [(x + j * 9 * u, y + j * (3 + 5 * u)), (x + n * (1 - .25 * j), y + j * (3 + 5 * u) + 2 * u)], 1 + int(u * 1.4)) for j in range(1 + int(u * 2.6))]
    return img
def tent(img, x, y, s):  # an army tent, its shaded side in close strokes
    a, b, c, d, e = (x - 1.0 * s, y), (x - .35 * s, y - .95 * s), (x + .30 * s, y), (x + .55 * s, y - .95 * s), (x + 1.25 * s, y)
    shape(img, [a, b, c], PAP * .99); shape(img, [b, d, e, c], PAP * .84)
    for i in range(1, int(s / 5)): u = i * 5 / s; p = (b[0] + (d[0] - b[0]) * u, b[1]); q = (c[0] + (e[0] - c[0]) * u, y); line(img, [p, q], 1)
    shape(img, [(x - .42 * s, y), (x - .35 * s, y - .70 * s), (x - .16 * s, y)], INK * .9); line(img, [a, b, c, a], 2); line(img, [b, d, e, c], 2); line(img, [(b[0], b[1]), (b[0], b[1] - .22 * s)], 2); shape(img, [(b[0], b[1] - .22 * s), (b[0] + .30 * s, b[1] - .15 * s), (b[0], b[1] - .08 * s)], RED)
def house(img, x, y, s, lit=0.):  # the house of God in the valley: a plain cube of stone under cloth, from very far
    p = lambda a, b: (x + a * s, y - b * s); shape(img, [p(-.55, 0), p(-.55, 1.05), p(.12, 1.12), p(.12, -.06)], INK * .72); shape(img, [p(.12, -.06), p(.12, 1.12), p(.60, 1.02), p(.60, .03)], INK * .98 + PAP * .10)
    for i in range(1, 16): u = i / 16; line(img, [p(.12 + .48 * u, -.06 + .09 * u), p(.12 + .48 * u, 1.12 - .10 * u)], 1, PAP * .5)
    line(img, [p(-.55, .80), p(.12, .85), p(.60, .77)], 2, np.array([.78, .60, .28])); shape(img, [p(.24, .22), p(.24, .62), p(.38, .61), p(.38, .23)], np.array([.80, .63, .32], np.float32))
R0 = np.random.default_rng(12); HOMES = sorted([(R0.uniform(-560, 620), R0.uniform(10, 260), R0.uniform(.8, 1.25)) for _ in range(46)], key=lambda q: q[1])
HOMES = [q for q in HOMES if not (-190 < q[0] < 200)]
def valley(t, z=1., night=0., sun=0., lamp=0.):
    img = paper() * (1 - .16 * night)
    if sun > 0:  # the sun comes up behind the hills, in rays of ink
        sy = 960 - 210 * sun; an = np.arctan2(yy - sy, xx - 560); d = np.hypot(xx - 560, yy - sy); ray = np.clip((np.abs((an * 34 / math.pi) % 1 - .5) * 2 - .80) * 6, 0, 1) * np.clip((d - 130) / 60, 0, 1) * np.clip(1.25 - d / (430 + 190 * (np.floor(an * 34 / math.pi + .5) % 2)), 0, 1) * (yy < 1000) * sun; img = hatch(img, night * .8, 1000); g = np.clip(1.1 - d / 700, 0, 1)[..., None] * sun; img = img * (1 - .5 * g) + np.array([1, .93, .74], np.float32) * .5 * g; img = img * (1 - .42 * ray[..., None]) + INK * .42 * ray[..., None]; m = np.clip((104 - d) / 2, 0, 1)[..., None]; img = img * (1 - m) + np.array([.99, .90, .66], np.float32) * m; cv2.circle(img, (560, int(sy)), 105, tuple(float(v) for v in INK), 2, cv2.LINE_AA)
    else: img = hatch(img, night * .8, 1150)
    img = layers(img, (0, 1), 10 * t, z); y0 = 1130; g = np.clip((yy - y0 + 40 + 10 * np.sin(xx / 170)) / 2, 0, 1)[..., None]; img = img * (1 - g) + PAP * .95 * g; r = np.random.default_rng(3)
    for _ in range(260): u = r.uniform(0, 1); y = y0 + u * 760; x = r.uniform(-50, 1130); n = 10 + 40 * u; line(img, [(x, y), (x + n, y + 2)], 1) if y < 1440 else 0
    def box(q):
        x, y, s = 540 + q[0] * z, y0 + (q[1] - 20) * z, 40 * q[2] * z * (.75 + q[1] / 260); shape(img, [(x - s, y), (x - s, y - s), (x + s * .3, y - s * 1.05), (x + s * .3, y + 3)], PAP * .97); shape(img, [(x + s * .3, y + 3), (x + s * .3, y - s * 1.05), (x + s, y - s * .96), (x + s, y - 2)], PAP * .60); line(img, [(x - s, y), (x - s, y - s), (x + s * .3, y - s * 1.05), (x + s, y - s * .96), (x + s, y - 2)], 2); line(img, [(x + s * .3, y + 3), (x + s * .3, y - s * 1.05)], 1); shape(img, [(x - s * .55, y), (x - s * .55, y - s * .5), (x - s * .25, y - s * .5), (x - s * .25, y)], INK * .9)
    for q in HOMES:
        if q[1] < 120: box(q)
    house(img, 540, y0 + 90 * z, 190 * z)
    for q in HOMES:
        if q[1] >= 120: box(q)
    img = layers(img, (2,), 10 * t, z, 1420); img = img * (1 - night * np.array([.42, .40, .35], np.float32))
    if lamp > 0:  # one window with a light in it
        x, y = 540 - 250 * z, y0 + 78 * z; s = 58 * z; shape(img, [(x - s, y + s), (x - s, y), (x + s * .4, y - 3), (x + s * .4, y + s + 4)], PAP * .80 * (1 - .35 * night)); shape(img, [(x + s * .4, y + s + 4), (x + s * .4, y - 3), (x + s, y + 2), (x + s, y + s)], PAP * .45); line(img, [(x - s, y + s), (x - s, y), (x + s * .4, y - 3), (x + s, y + 2), (x + s, y + s)], 2); d = np.hypot(xx - (x - s * .3), yy - (y + s * .5)); img = img + (np.array([1, .72, .34], np.float32) * (np.exp(-(d / (60 * z)) ** 2) * .55 * lamp)[..., None]); shape(img, [(x - s * .5, y + s * .75), (x - s * .5, y + s * .28), (x - s * .1, y + s * .28), (x - s * .1, y + s * .75)], np.array([1, .86, .52]) * (.6 + .4 * lamp))
    return img
R1 = np.random.default_rng(5); HERD = sorted([(R1.uniform(-900, 900), u, R1.integers(0, 10)) for u in np.linspace(0, 1, 13)], key=lambda q: q[1])
def camp(t, d):  # the army's tents, and the camels that were taken
    u = t / d; pan = 120 * u; img = hatch(paper(), .04, 1050); img = layers(img, (0,), 26 * t, 1.03 + .02 * u, 1190); img = ground(img, 1010, 7, pan)
    for x, y, s in ((90, 1035, 58), (300, 1022, 46), (470, 1030, 54), (980, 1026, 50), (1180, 1034, 58), (210, 1090, 92), (1090, 1100, 104)): tent(img, x - pan * .35, y, s)
    tent(img, 655 - pan * .5, 1120, 190)
    for x, v, ph in HERD: s = 150 + 240 * v; X = x + 330 + (200 + 60 * v) * t * .5 - 260 * v * u; X = (X + 700) % 2300 - 700; img = camel(img, int(t * 11) + ph, X, 1160 + 240 * v, s)
    return img
def argue(t, d):  # the elephant fills the page; one camel stands in front of it
    u = t / d; img = ground(hatch(paper(), .06, 1180), 1190, 4, 0); k = 1 + .05 * u
    img = elep(img, 9, 900 - 20 * u, 1330, 1130 * k, flip=1.); return camel(img, 0, 235 + 8 * u, 1352, 250 * k)
def flock(img, b, stones=True):
    A = np.zeros((Hh, W), np.float32); P = []; FL = F.FL
    for j in FL['o']:
        z = FL['z'][j]; s = .10 + 1.05 * (1 - z) ** 2.2; u = (b + 1.2 - 7.5 * FL['t0'][j]) * FL['sp'][j]
        if u < 0: continue
        sz = int(280 * s); x = int(W * 1.12 + sz - u * (420 + 1500 * (1 - z) ** 1.6) + FL['x'][j] * 160); y = int(Hh * (FL['y'][j] * .82) + 36 * math.sin(u * 2.1 + FL['ph'][j]) - sz / 2 - 60 * u)
        if x < -sz or x >= W or y < -sz or y >= Hh: continue
        w_ = cv2.resize(WING[int((b + 9) * 15 * (1.25 - .4 * s) + FL['ph'][j]) % 4], (sz, sz), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        if s > .55: w_ = cv2.GaussianBlur(w_, (0, 0), 1.5 + 9 * (s - .55))
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + sz, W), min(y + sz, Hh); A[y0:y1, x0:x1] = np.maximum(A[y0:y1, x0:x1], w_[y0 - y:y1 - y, x0 - x:x1 - x] / 255. * (.55 + .45 * min(1, s * 2.2)))
        if stones and .2 < s < .6: P.append((x + sz * .5, y + sz * .66, max(2, int(sz * .035))))
    img = img * (1 - A[..., None]) + INK * .30 * A[..., None]
    for x, y, r in P:
        for k in (-1, 1): cv2.circle(img, (int(x + k * r * 2.2), int(y)), r, tuple(float(v) for v in INK * .5), -1, cv2.LINE_AA)
    return img
def turn(t): return 1 - ease((t - N['south']) / .7) * 2 + ease((t - N['back']) / .7) * 2  # 1 looks at the city, -1 at the south
def morning(t, dk=0.):  # one long shot: it kneels, it walks away, it kneels again; then the birds
    st = N['morning']; u = t - st; k1 = ease((t - N['kneel']) / 1.2) * (1 - ease((t - N['south'] + .1) / .8)); k2 = ease((t - N['kneel2']) / 1.2); go = lambda a, b: float(ease((t - a) / (b - a))); X = 760 - 250 * go(st - .6, N['kneel']) + 260 * go(N['gets'], N['back']) - 260 * go(N['back'] + .5, N['kneel2']); cam = .62 * (X - 540)
    moving = (t < N['kneel']) or (N['gets'] < t < N['back']) or (N['back'] + .5 < t < N['kneel2']); fr = int(t * 12) if moving else int((N['kneel'] if t < N['south'] else N['back'] if t < N['back'] + .5 else N['kneel2']) * 12)
    img = hatch(paper(), dk, 1500); img = layers(img, (0, 1), 26 * u + cam * .12, 1 + .004 * u); 
    house(img, 160 - cam * .5, 1128, 84); img = ground(img, 1130, 9, cam * 1.0); kn = float(max(k1, k2)); f = float(turn(t)); tip = -5 * float(math.sin(math.pi * min(1, max(0, k1)))) * (1 if t < N['kneel'] + 1.2 else -1) if t < N['back'] else -5 * float(math.sin(math.pi * k2))
    img = elep(img, fr, X, 1330, 560, flip=f, kneel=kn, rot=tip * (1 if f > 0 else -1))
    for a in (N['kneel'], N['kneel2']):  # dust where it goes down
        q = t - a - .25
        if 0 < q < 2.4: d = np.exp(-(((xx - X) / (300 + 130 * q)) ** 2 + ((yy - 1322 + 26 * q) / (42 + 34 * q)) ** 2)) * .75 * (1 - q / 2.4); d = d * (.75 + .25 * np.sin(xx / 37 + q * 3) * np.sin(yy / 23)); img = img * (1 - d[..., None]) + PAP * 1.04 * d[..., None]
    for s, x, a, b in (('to Makkah', 250, N['pointed'], N['south'] - .2), ('to the south', 820, N['south'] + .2, N['back'] - .2), ('to Makkah', 250, N['back'] + .3, N['dark'] - .2)): sign(img, s, x, float(ease((t - a) / .4) * ease((b - t) / .4)))
    up = np.clip(1.15 - yy / 1050, 0, 1)[..., None]; return img * (1 - dk * (.46 + .36 * up) * np.array([.94, 1, 1.05], np.float32))
def sign(img, s, x, al):
    if al <= 0: return
    l = Image.new('L', (W, 150)); d = ImageDraw.Draw(l); d.text((x, 60), s, font=fell(74, 'it'), fill=255, anchor='mm'); w = d.textlength(s, font=fell(74, 'it')); n = -1 if 'M' in s else 1; d.line([(x - w / 2, 118), (x + w / 2, 118)], fill=255, width=4); e = x + n * w / 2; d.line([(e - n * 22, 104), (e, 118), (e - n * 22, 132)], fill=255, width=4); m = np.array(l, np.float32)[..., None] / 255 * al; q = np.s_[560:710]; g = np.clip(cv2.GaussianBlur(m[..., 0], (0, 0), 12) * 2.2, 0, .8)[..., None]; img[q] = img[q] * (1 - g) + PAP * 1.02 * g; img[q] = img[q] * (1 - m) + RED * m
def after(t, d):  # quiet: the big one is small now, one bird crosses the whole page
    u = t / d; img = hatch(paper(), .02, 1200); img = layers(img, (0, 1), 9 * t, 1.02); img = ground(img, 1130, 9, 0); img = elep(img, 9, 700, 1235, 170, kneel=1.)
    m = np.zeros((Hh, W), np.float32)
    for x0, y0, sz, v, ph in SWIFTS: x = W + 200 + x0 - v * t; swift(m, x, y0 + 26 * math.sin(t * 1.3 + ph) - 14 * t, sz, math.sin(t * 9.5 * (190 / sz) ** .4 + ph) if (t * .8 + ph) % 2.6 < 1.7 else .28)
    m = m[..., None]; return img * (1 - m) + INK * .42 * m
SWIFTS = [(0, 560, 230, 400, 0), (170, 760, 170, 385, 1.4), (260, 430, 150, 375, 2.9), (420, 640, 120, 350, 4.1), (520, 850, 190, 420, 5.2), (640, 380, 110, 340, .8), (800, 700, 210, 430, 2.2), (980, 500, 160, 410, 3.6), (1150, 800, 130, 390, 5.9), (1300, 600, 180, 430, 1.9)]
def swift(m, x, y, s, f):  # one small bird, cut clean: a body, a forked tail, two long wings
    if x < -s or x > W + s: return
    def q(*p): u = np.linspace(0, 1, 14)[:, None]; a, b, c = (np.float64(v) for v in p); return (1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c
    body = np.vstack([q((-.62, .02), (-.50, -.11), (-.30, -.10)), q((-.30, -.10), (.10, -.13), (.42, -.02)), q((.42, -.02), (.70, -.10), (1.0, -.20)), q((1.0, -.20), (.74, .00), (.62, .02)), q((.62, .02), (.76, .06), (.98, .10)), q((.98, .10), (.62, .12), (.36, .06)), q((.36, .06), (.0, .16), (-.34, .09)), q((-.34, .09), (-.50, .08), (-.62, .02))])
    def wing(r, tip): tx, ty = tip; return np.vstack([q((r - .20, -.02), (r - .16, ty * .72), (tx, ty)), q((tx, ty), (r + .20, ty * .55), (r + .26, .0))])
    for p in (body, wing(-.04, (.52, -.86 * f - .12)), wing(.02, (.34, -.98 * f + .06))): cv2.fillPoly(m, [np.int32((p * s * .62 + (x, y)) * 16)], 1., cv2.LINE_AA, 4)
def ink(a, b, k):  # the next picture comes through the paper first, the ink last
    lum = cv2.GaussianBlur(a.mean(2), (0, 0), 3); m = ease(np.clip((k * 1.5 - .25 - (lum - .45) * .5) * 1.6, 0, 1))[..., None]; return a * (1 - m) + b * m
def one(t):  # film.py's opening, without its grain and words
    a, b = F.T['cut']; k = ease((t - a) / (b - a))
    if k <= 0: return F.scene_map(t)
    if k >= 1:
        if not F.DONE: F.FROM = F.scene_map(b, True)[1]; F.DONE.append(1)
        return F.scene_sky(t - a)
    A, F.FROM = F.scene_map(t, True); B, _, i = F.scene_sky(t - a, True); return F.elephant(ink(A, B, k), i, *F.FROM)
C = T['cuts']; dark = lambda t: float(ease((t - N['dark']) / 2.2))
def last(t): u = t - C[5]; s = float(ease((t - N['same'] + .4) / 5)); return valley(u, 1.06 + .012 * u, .75 * (1 - s), s, 1 - .55 * s)
SC = [one, lambda t: camp(t - C[0] + .5, C[1] - C[0] + 1), lambda t: argue(t - C[1] + .5, C[2] - C[1] + 1), lambda t: valley(t - C[2], 1 + .02 * (t - C[2]), 0, 0, 0), lambda t: (lambda im: flock(im, t - N['birds']) if t > N['birds'] - 1.2 else im)(morning(t, dark(t))), lambda t: after(t - C[4] + .4, C[5] - C[4] + .8), last]
def scene(t):
    k = sum(t >= c for c in C)
    for j, c in enumerate(C):
        w = T['mix'][j]
        if abs(t - c) < w / 2: return ink(SC[j](t), SC[j + 1](t), float(ease((t - c) / w + .5)))
    return SC[k](t)
LOGO = cv2.imread(str(H.parent / 'noor-films/brand/stacked-reverse.png'), -1)
def frame(t):
    img = scene(t); e = float(ease((t - T['black']) / 1.1)); img = img * (1 - e) + INK * .16 * e
    n = int(t * FPS); fl = 1 + .012 * math.sin(n * 1.7) + .010 * math.sin(n * .63); img = img * (VIG * fl)[..., None]; img = cv2.warpAffine(img.astype(np.float32), np.float32([[1, 0, .7 * math.sin(n * 1.3)], [0, 1, .9 * math.sin(n * .9)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT); img = img + np.roll(GR[n % 8] * .024, (n * 137) % 900, 0)[..., None]; r = np.random.default_rng(n)
    for _ in range(int(r.integers(0, 4))): x, y = r.integers(0, W), r.integers(0, Hh); cv2.circle(img, (int(x), int(y)), int(r.integers(1, 4)), (.12, .1, .08) if r.random() < .6 else (.95, .9, .8), -1, cv2.LINE_AA)
    for t0, t1, en, ar in T['say']:
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .18)); lit = not (N['dark'] + .8 < t0 < C[4] - .2 or C[5] - .2 < t0 < N['same'] + .8); c, h = (INK * .55, PAP * 1.02) if lit else (CREAM, INK * .3)
        if al > 0: f_ = lambda s, z, a: ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), z).getlength(s, direction='rtl', language='ar') if a else fell(z).getlength(s); text(img, en, 1504, min(96, int(96 * 960 / f_(en, 96, 0))), al, c, sh=.9, halo=h); text(img, ar, 1624, min(68, int(68 * 960 / f_(ar, 68, 1))), al, c, sh=.9, ar=True, halo=h)
    al = float(ease((t - T['title']) / .7)); text(img, 'The army', 640, 150, al); text(img, 'and the elephant', 800, 118, al); al2 = float(ease((t - T['title'] - .5) / .6)); text(img, "Read it in the Qur'an, chapter 105", 960, 52, al2, font='it'); text(img, 'اقرأها في سورة الفيل', 1050, 54, al2, ar=True)
    if al2 > 0: g = cv2.resize(LOGO, None, fx=330 / LOGO.shape[1], fy=330 / LOGO.shape[1], interpolation=cv2.INTER_AREA).astype(np.float32) / 255; h, w = g.shape[:2]; q = np.s_[1240:1240 + h, W // 2 - w // 2:W // 2 - w // 2 + w]; m = g[..., 3:] * al2; img[q] = img[q] * (1 - m) + g[..., 2::-1] * m
    for t0, t1, s in T['notes']: text(img, s, 300, 56, float(ease((t - t0) / .4) * ease((t1 - t) / .4)), INK * .6, font='it', sh=.8, halo=PAP)
    return (np.clip(img, 0, 1) ** .97 * 255 + .5).astype(np.uint8)
F.frame = frame
if __name__ == '__main__': F.T = dict(T['one'], end=T['end']); F.main()
