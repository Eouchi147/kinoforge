"""The Story, the country it happens in: a real landscape seen through a lens and drawn as an engraving. Heights are a function of metres, so a scene can stand on dunes, on the sea, or on the real mountains
of Makkah, Madinah and Sinai (dem/*.npz, from the public Terrain Tiles on AWS). The camera moves through it; things stand on it at their true size.
  V = View(x, y, z, yaw, hz, f)      where the camera is (metres), its height, where the horizon lies on the picture, the lens
  land(e, V, h, sun=(-.6, .5, -.4))  draws the height function h(X, Z) into the picture e, with sun, shadow and haze
  V.xy(X, Z, up)                     where a point of the country lies on the picture, and how many pixels a metre has there"""
import math, functools, numpy as np, cv2, numba
from scipy.ndimage import gaussian_filter
from basket import E, W, Hh, H, xx, yy, NZ, NF, INK, PAP, ease
N2 = 512; f32 = np.float32
@functools.lru_cache(None)
def _tile(k): a = gaussian_filter(np.random.default_rng(100 + k).standard_normal((N2, N2)), 2.2, mode='wrap'); return (a / a.std()).astype(f32)
CAM = [0., 0., 0.]  # where the lens is and how coarse a far place may be: detail finer than the drawing can show is left out
@numba.njit(cache=True, fastmath=True)
def _nz(T, X, Z, s, a, b, out):  # a smooth curve through nine points of the tile; cv2.remap knows only 32 steps between two points, and slopes show them as stripes
    n = T.shape[0] - 1; x, z, o = X.ravel(), Z.ravel(), out.ravel()
    for i in range(x.size):
        u = x[i] * s + a; v = z[i] * s + b; iu = math.floor(u + .5); iv = math.floor(v + .5); f = u - iu; g = v - iv; A = .5 * (.5 - f) ** 2; B = .75 - f * f; C = .5 * (.5 + f) ** 2; q = 0.
        for j, w in ((-1, .5 * (.5 - g) ** 2), (0, .75 - g * g), (1, .5 * (.5 + g) ** 2)): r = T[(iv + j) & n]; q += w * (A * r[(iu - 1) & n] + B * r[iu & n] + C * r[(iu + 1) & n])
        o[i] = q
def nz(X, Z, L, k=0):  # smooth noise, hills about L metres apart, height about 1
    X, Z = np.broadcast_arrays(np.asarray(X, f32), np.asarray(Z, f32)); out = np.empty(X.shape, f32); _nz(_tile(k % 6), np.ascontiguousarray(X), np.ascontiguousarray(Z), 8. / L, 37.3 * k, 91.7 * k, out); return out * 1.12
def _fine(X, Z): return np.hypot(X - CAM[0], Z - CAM[1]) * .022
def fbm(X, Z, L, o=5, g=.5, k=0): c = _fine(X, Z); return sum(g ** i * nz(X, Z, L / 2.03 ** i, k + i) * np.clip(L / 2.03 ** i / (c + 1e-6) - 1, 0, 1) for i in range(o))
def ridges(X, Z, L, o=6, g=.5, k=0):  # sharp crests and gullies, 0 to about 1
    out, w, c = 0, 1., _fine(X, Z)
    for i in range(o): n = np.clip(1 - np.abs(nz(X, Z, L / 2.03 ** i, k + i)) * .72, 0, 1) ** 2 * w * np.clip(L / 2.03 ** i / (c + 1e-6) - 1, 0, 1); w = np.clip(n * 1.7, 0, 1); out = out + n * g ** i
    return out / 1.7
step = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))
def bump(X, Z, x, z, r, h, rough=.12, k=3): d = np.hypot(X - x, Z - z) / r; return h * np.exp(-(d * 1.35) ** 2.4) * (1 + rough * fbm(X, Z, r * .5, 4, k=k))  # one hill
def range_(X, Z, z0, h, L=1400, depth=1200, k=0, far=9e9): return h * ridges(X, Z, L, 7, .5, k) * step(z0, z0 + depth, Z) * (1 - step(far, far + depth, Z))  # a chain of mountains that begins at z0
def dunes(X, Z, h=5., L=70, k=0):  # long backs with one steep side, away from the wind
    p = (Z * .82 + X * .34) / L + .55 * nz(X, Z, L * 3.2, k) + .14 * nz(X, Z, L, k + 1); s = p % 1; a = np.where(s < .72, step(0, 1, s / .72), step(0, 1, (1 - s) / .28)); return h * a * (.62 + .30 * nz(X, Z, L * 4.1, k + 2)).clip(.12, 1.3)
def swell(X, Z, t, h=2., L=34, wind=.5, k=0, sharp=1.):  # the open sea: long waves with sharp tops
    o, c0 = 0, _fine(X, Z) * .8
    for i, (q, a, da) in enumerate(((1., 1., 0.), (.62, .55, .7), (.37, .34, -.6), (.22, .17, .35), (.13, .09, -1.1))):
        l = L * q; c = wind + da; w = math.sqrt(9.81 * 6.283 / l); ph = (X * math.sin(c) + Z * math.cos(c)) * 6.283 / l + w * t + 1.5 * nz(X, Z, l * 5, k + i); o = o + a * np.clip(l / (c0 + 1e-6) - 1, 0, 1) * (1 - 2 * np.abs(np.sin(ph / 2)) ** sharp)
    return h * .5 * o
@functools.lru_cache(None)
def _dem(name): q = np.load(H / f'dem/{name}.npz'); return q['d'].astype(f32), q['c'], float(q['m'])
def dem(X, Z, name, east=0., north=0., look=0., up=1., rough=6.):  # the real heights around a place; look: the compass way that Z points to (0 = north), east/north: metres from the place
    d, c, m = _dem(name); a = math.radians(look); ex = X * math.cos(a) + Z * math.sin(a) + east; no = -X * math.sin(a) + Z * math.cos(a) + north
    h = cv2.remap(d, (c[0] + ex / m).astype(f32), (c[1] - no / m).astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); return h * up + rough * fbm(X, Z, 60, 4, .55)
class View:
    def __init__(s, x=0., y=1.7, z=0., yaw=0., hz=760., f=1500.): s.x, s.y, s.z, s.hz, s.f = x, y, z, hz, f; s.c, s.s = math.cos(yaw), math.sin(yaw)
    def xy(s, X, Z, up=0.): a, b = X - s.x, Z - s.z; r, d = a * s.c - b * s.s, a * s.s + b * s.c; d = max(d, .05); return W / 2 + s.f * r / d, s.hz + s.f * (s.y - up) / d, s.f / d
def trace(V, h, near, far, q=2, K=800):  # for every point of the picture (at 1/q size): how far away the country is there; 0 = sky
    U, R = W // q, Hh // q; z = near * (far / near) ** (np.linspace(0, 1, K) ** .85); CAM[:2] = V.x, V.z; u = ((np.arange(U) + .5) * q - W / 2) / V.f; D, Q = np.meshgrid(z, u, indexing='ij'); r = Q * D; X, Z = V.x + r * V.c + D * V.s, V.z - r * V.s + D * V.c
    y = (V.hz + V.f * (V.y - h(X.astype(f32), Z.astype(f32))) / D) / q; m = np.minimum.accumulate(y, 0); idx = np.full((R + 1, U), K, np.int32); c = np.clip(np.ceil(m), 0, R).astype(np.int32); cols = np.broadcast_to(np.arange(U), c.shape)
    np.minimum.at(idx, (c[::-1].ravel(), cols.ravel()), np.repeat(np.arange(K)[::-1], U)); idx = np.minimum.accumulate(idx, 0)[:R]; sky = idx >= K; k1 = np.clip(idx, 1, K - 1); ci = np.broadcast_to(np.arange(U), idx.shape); y1, y0 = y[k1, ci], y[k1 - 1, ci]; Y = np.arange(R)[:, None]
    a = np.clip((y0 - Y) / np.maximum(y0 - y1, 1e-3), 0, 1); d = z[k1 - 1] * (1 - a) + z[k1] * a; d = np.where(idx < 1, np.minimum(near, V.f * V.y / np.maximum(1, (Y * q - V.hz))), d); return np.where(sky, 0, d).astype(f32), m[-1]
def land(e, V, h, sun=(-.62, .42, -.30), near=1.5, far=9000., haze=6000., tone=(.10, .98), grain=.05, beta=.7, shadow=True, look=None, line=3, q=2):
    """tone: the darkest and the lightest of the ground; look(X, Z, lam, d) may change the light into any tone"""
    d, top = trace(V, h, near, far, q); sky = d <= 0; dd = np.maximum(d, near); U, R = W // q, Hh // q; u = (((np.arange(U) + .5) * q - W / 2) / V.f)[None].astype(f32); r = u * dd; X, Z = (V.x + r * V.c + dd * V.s).astype(f32), (V.z - r * V.s + dd * V.c).astype(f32)
    s = np.array(sun, float); s /= np.linalg.norm(s); eps = np.maximum(dd * .0030, .02); h0 = h(X, Z); nx, nz_ = -(h(X + eps, Z) - h0) / eps, -(h(X, Z + eps) - h0) / eps; n = np.sqrt(nx * nx + nz_ * nz_ + 1); lam = np.clip((nx * s[0] + s[1] + nz_ * s[2]) / n, 0, 1)
    if shadow:  # does a hill stand between this place and the sun?
        A = (slice(None, None, 2),) * 2; x_, z_, h_, d_ = X[A], Z[A], h0[A], dd[A]; m = np.zeros_like(x_); g = math.hypot(s[0], s[2]) or 1e-6
        for i in range(12): L = np.maximum(d_ * .012, .12) * 1.72 ** i * .8; m = np.maximum(m, np.clip((h(x_ + L * s[0] / g, z_ + L * s[2] / g) - h_ - L * s[1] / g) / (L * .10 + .02), 0, 1))
        lam = lam * (1 - .88 * cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.), (U, R)))
    a, b = tone; T = look(X, Z, lam, dd) if look else a + (b - a) * step(.02, .92, lam)
    T = T + grain * (nz(X, Z, 1.1, 2) * np.exp(-dd / 60) + .8 * nz(X, Z, .22, 4) * np.exp(-dd / 9)); k = 1 - np.exp(-dd / haze); T = T * (1 - k) + (.90 + .08 * lam) * k; eb = dd * .022; sl = cv2.GaussianBlur(((h(X + eb, Z) - h(X - eb, Z)) / (2 * eb)).astype(f32), (0, 0), 3); sl = np.round(np.clip(sl * V.c * 1.6, -1, 1) * 2) / 2; YY = np.arange(R)[:, None] * q
    v = (YY - beta * sl * (np.arange(U) * q) + 4.5 * nz((X - V.x) / dd * 30 + V.x, np.log(dd) * 9, 9, 3)).astype(f32)  # the lines lean with the slope, and break where it turns
    big = lambda m, i=cv2.INTER_LINEAR: cv2.resize(m.astype(f32), (W, Hh), interpolation=i); g = big(~sky) > .5; e.t = np.where(g, big(T), e.t).astype(f32); e.v = np.where(g, big(v, cv2.INTER_NEAREST) + (yy % q) - beta * big(sl, cv2.INTER_NEAREST) * (xx % q), e.v).astype(f32); e.o[g] = 0; e.w[g] = 0
    ld = np.log(dd); j = np.zeros((R, U), f32); j[1:] = np.clip((ld[:-1] - ld[1:] - .16) * 5, 0, 1) * (~sky[1:]) * (~sky[:-1]) * np.exp(-dd[1:] / haze); e.o = np.maximum(e.o, (np.clip(big(cv2.dilate(j, np.ones((2, 1), np.uint8))) * 1.3, 0, 1) * 210).astype(np.uint8)); e.sun = s
    if line:
        P = np.column_stack([(np.arange(U) + .5) * q, np.minimum(top * q, Hh + 9)]); e.line(P, line, int(230 * (.45 + .55 * math.exp(-float(np.median(dd[~sky].reshape(-1)[:400])) / haze))) if (~sky).any() else 200)
    e.d = big(np.where(sky, 1e9, dd), cv2.INTER_NEAREST); return e
def heaven(e, V=None, day=1., t=0., clouds=.5, seed=0, sun=None, moon=None, stars=0., k=1., drift=6.):
    """the sky, to be drawn before the land: day 1 = noon, 0 = night; sun/moon: (x, y) on the picture"""
    y0 = V.hz if V else 900.; u = np.clip(yy / y0, 0, 1.3); g = (.13 + .13 * u) * (1 - day) + (.66 + .30 * np.clip(u, 0, 1) ** 1.3) * day; e.t = g.astype(f32) * k; e.v = (yy + 3 * np.sin(xx / 260 + yy / 130)).astype(f32); q = 4; X, Y = xx[::q, ::q] - drift * t, yy[::q, ::q]
    if clouds:
        s = 240. + .9 * (y0 - Y).clip(0); c = fbm(X * 260 / s, Y * 2.6 * 260 / s, 300, 5, .52, seed); m = step(.25 - clouds, 1.35 - clouds, c); l = step(.0, 1.2, c - fbm((X - 26) * 260 / s, (Y - 30) * 2.6 * 260 / s, 300, 4, .52, seed) + .5); b = lambda a: cv2.resize(a.astype(f32), (W, Hh), interpolation=cv2.INTER_CUBIC); m, l = b(m), b(l)
        e.t = e.t * (1 - m) + ((.62 + .40 * l) * day + (.30 + .22 * l) * (1 - day)) * m; e.v = e.v + 16 * m * b(np.clip(c, -1, 2))
    if stars:
        r = np.random.default_rng(6 + seed)
        for _ in range(90): x, y, z = r.uniform(0, W), r.uniform(30, y0 * .92), r.uniform(1.5, 4.2) * (1 + .25 * math.sin(t * 2 + r.uniform(0, 6))); e.fill([(x + z * math.cos(a), y + z * math.sin(a)) for a in np.linspace(0, 6.28, 9)], stars + (1 - stars) * float(e.t[int(y), int(x)]))
    if moon: x, y = moon; d = np.hypot(xx - x, yy - y); e.t = e.t + .44 * np.exp(-((d - 70).clip(0) / 170)); e.fill([(x + 72 * math.cos(a), y + 72 * math.sin(a)) for a in np.linspace(0, 6.28, 60)], lambda X, Y: 1.02 - .10 * (NF[:Y.shape[0], :Y.shape[1]] > .9), edge=2)
    if sun: x, y = sun; an = np.arctan2(yy - y, xx - x); d = np.hypot(xx - x, yy - y); ray = np.clip((np.abs((an * 34 / math.pi) % 1 - .5) * 2 - .5) * 4, 0, 1) * np.exp(-d / 560); e.t = e.t + .55 * np.exp(-d / 300) + .24 * ray; e.w = np.maximum(e.w, .7 * np.exp(-d / 380)); e.fill([(x + 80 * math.cos(a), y + 80 * math.sin(a)) for a in np.linspace(0, 6.28, 60)], 1.05, edge=2); e.w = np.maximum(e.w, (d < 80) * .9)
    e.t = e.t.astype(f32); return e
def over(e, s):  # what stands nearer in s covers e: a rock in the sea, water in a valley
    q = s.d < e.d
    for a in ('t', 'v', 'o', 'w', 'd'): getattr(e, a)[q] = getattr(s, a)[q]
    return e
def sea(e, V, t, level=0., h=.5, L=26, tone=(.05, .74), glint=None, far=9000., wind=.4, haze=6000., foam=.0, sun=(-.5, .55, .5)):  # a sheet of water at a height, laid over what is already there
    g = lambda X, Z: level + swell(X, Z, t, h, L, wind, sharp=.9); s = E(1.); a, b = tone
    def look(X, Z, lam, d):
        T = a + (b - a) * lam ** 1.5 + foam * np.clip((g(X, Z) - level - h * .34) / (h * .2), 0, 1) * (NZ[::2, ::2] > -.3) * np.clip((d - 40) / 50, 0, 1)
        if glint is not None: k = np.exp(-(((np.arange(W // 2) * 2)[None] - glint) / (70 + 5000 / np.maximum(6, d) ** .5)) ** 2); T = T + .9 * k * np.clip(lam * 2.2 - .5, 0, 1)
        return T
    land(s, V, g, sun=sun, far=far, haze=haze, look=look, line=0, shadow=False, beta=.4); return over(e, s) if getattr(e, 'd', None) is not None else over(blank(e), s)
def blank(e): e.d = np.full((Hh, W), 9e8, f32); return e
def quad(e, V, P, tone, v=None, edge=3, **k):  # a flat shape in the country: corners (X, Z, up); corners behind the lens are brought before it
    e.fill([V.xy(X, max(Z, V.z + .5) if V.s == 0 else Z, u)[:2] for X, Z, u in P], tone, v, edge=edge, **k)
def cube(e, V, x, z, w, d, h, y=0., lit=1., seed=0, doors=True, open_=0., lamp=0., tone=.80, dark=.40, wins=2, ph=.35):
    """a mud house: its front at z, w wide, d deep, h high; the sun comes from the left. open_: how far its door stands open; lamp: light in its windows"""
    r = np.random.default_rng(seed); x1, z1 = x + w, z + d; br = lambda X, Y: Y * .96 + 2.2 * np.sign(np.sin(X / 29 + np.floor(Y / 27) * 1.7)); q = lambda P, t, v=None, ed=3: quad(e, V, P, t, v, ed); T, D = tone * lit, dark * lit; near = max(z, V.z + .5)
    if V.y > y + h: q([(x, z, y + h), (x1, z, y + h), (x1, z1, y + h), (x, z1, y + h)], T * 1.1)
    side = x1 if V.x > x1 else x if V.x < x else None
    if side is not None:  # the side along the street
        S_ = D if side == x1 else T; q([(side, near, y), (side, z1, y), (side, z1, y + h), (side, near, y + h)], S_, lambda X, Y: Y + X * .12); n = max(1, int(d / 2.6)); o = .02 if side == x1 else -.02
        for i in range(n):
            a = z + d * (i + .5) / n; dr = doors and i == int(r.integers(0, n)); b, c, k = (0, 2.0, .52) if dr else (1.7, 2.5, .34)
            if a - k < V.z + .8: continue
            q([(side + o, a - k, y + b), (side + o, a + k, y + b), (side + o, a + k, y + c), (side + o, a - k, y + c)], .05 + .9 * lamp * (r.uniform() < .6) if not dr or open_ > .5 else S_ * .45, lambda X, Y: X, 2)
            if lamp and not dr: sx, sy, s = V.xy(side, a, y + 2.1); e.lamp(sx, sy, .5 * s, lamp * .8)
    if z > V.z + .5:
        q([(x, z, y), (x1, z, y), (x1, z, y + h), (x, z, y + h)], T, br); q([(x - .08, z - .05, y + h - .30), (x1 + .08, z - .05, y + h - .30), (x1 + .08, z - .05, y + h + ph), (x - .08, z - .05, y + h + ph)], T * 1.06)
        for i in range(max(1, int(w / 2.4))): a = x + w * (i + .5) / max(1, int(w / 2.4)); X_, Y_, s = V.xy(a, z, y + h - .55); e.fill(arc_(X_, Y_, .07 * s, .07 * s), .08)
        m = x + w * r.uniform(.3, .7)
        if doors: q([(m - .55, z, y), (m + .55, z, y), (m + .55, z, y + 2.05), (m - .55, z, y + 2.05)], (.05 if open_ else T * .42) + .8 * lamp * open_, lambda X, Y: X, 3); 
        if doors and not open_: a_, b_ = V.xy(m, z, y)[:2], V.xy(m, z, y + 2.05)[:2]; e.line([a_, b_], 2)
        for i in range(wins):
            a = x + w * (.16 + .68 * i / max(1, wins - 1)); b = y + (h * .62 if h < 3.6 else h * .70)
            if abs(a - m) < .95 and b < y + 2.4: continue
            q([(a - .3, z, b), (a + .3, z, b), (a + .3, z, b + .7), (a - .3, z, b + .7)], .06 + .9 * lamp * (r.uniform() < .7), lambda X, Y: X, 2)
def arc_(x, y, a, b, n=16): return [(x + a * math.cos(q), y + b * math.sin(q)) for q in np.linspace(0, 6.283, n)]
def street(e, V, wide=4.2, n=8, lit=1., seed=0, lamp=0., open_=0., deep=6.5, h=(3.2, 5.2)):  # houses on both sides, the far ones first
    r = np.random.default_rng(seed); L = [(sd, i, r.uniform(*h), r.uniform(-.5, .5), r.uniform(4, 6.5)) for i in range(n) for sd in (-1, 1)]
    for sd, i, hh, o, w in sorted(L, key=lambda q: (-q[1], q[0])): z = V.z + 1.5 - ((V.z + 1.5) % deep) + i * deep; g = seed * 50 + int(z / deep) * 2 + (sd > 0); r2 = np.random.default_rng(g); hh = r2.uniform(*h); o = r2.uniform(-.4, .4); cube(e, V, (-wide / 2 + o - w) if sd < 0 else (wide / 2 + o), z, w, deep - r2.uniform(0, .5), hh, lit=lit, seed=g, lamp=lamp, open_=open_)
def town(e, V, n=40, x=(-60, 60), z=(20, 140), lit=1., seed=1, lamp=0., open_=0., hgt=None, h=(2.8, 4.6), gap=None):  # many houses; gap(x, z) is true where none may stand
    r = np.random.default_rng(seed); L = [(r.uniform(*x), r.uniform(*z) , r.uniform(5, 9), r.uniform(5, 9), r.uniform(*h), int(r.integers(1e6))) for _ in range(n)]
    for X, Z, w, d, hh, s in sorted(L, key=lambda q: -q[1]):
        if gap and gap(X + w / 2, Z): continue
        y = float(hgt(np.array([[X + w / 2]], f32), np.array([[Z]], f32))[0, 0]) - .3 if hgt else 0.; cube(e, V, X, Z, w, d, hh, y, lit * (1 - .25 * math.exp(-Z / 60)), s, lamp=lamp, open_=open_)
