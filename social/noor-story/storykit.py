"""The Story, the kit for new films: every beat of the script is one engraving that moves. A film is a short list of pictures:
  begin('ark', title=['The son who', 'chose the mountain'], read=("Read it in the Qur'an, chapter 11", 'اقرأها في سورة هود'), verse={1: dict(part='011042', a=.5, b=23, ar='0-3 4-6', en=[...])})
  @pic()                       the picture of the next beat (pic(2) = of the next two beats); push=(zoom from, zoom to, x, y)
  def _(e, u): ...             draws into e (basket.E); u = seconds since the picture began
  finish()
Times come from the narrator's takes when they are recorded, by guess until then: on('word') runs from 0 to 1 when the word is said, since('word') gives the seconds after it.
  python3 <film>.py sheet out.jpg | still out.jpg sec... | out.mp4 [from] [to] | mix (the line for the voice track)
Prophets, Companions and angels are never drawn, nor their hands or shadows: footprints, sandals, lamps, tools and empty places tell about them."""
import json, math, os, re, sys, functools
from types import SimpleNamespace as NS
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../noor-montage')
import paperkit as _K, paperprops as _P  # the drawer of props of You Asked; read first, because it swaps parts of an engine that is also called film
_mont = sys.modules.pop('film'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film as F, basket as B, sleepers as S
from film import *
from basket import E, NZ, NF, WARM, PER, arc, palm, reeds, chest, sky, water, ripples, houses, palace, river, bowl, foot, ink, verse as _verse, LOGO, WASH, wash
from sleepers import curve, coin, loaf, lampdish, sandals, lying, ROCKV, ROCKT, SEAM, FACET
from land import *
from talk import Talk
e_ = lambda x: float(ease(x)); f = NS(t=0., k=0)

# ---- things: the paper props, drawn as engravings
class Piece:
    def __init__(s, w, h, L): s.w, s.h, s.L = w, h, L
    def at(s, x, y, k=1., deg=0., flip=False):  # moved, turned round its middle, made larger
        c, q = math.cos(math.radians(deg)), math.sin(math.radians(deg)); M = np.array([[c, q], [-q, c]]); g = (-1 if flip else 1, 1); return [([((p - (s.w / 2, s.h / 2)) * g * k) @ M + (x, y) for p in P], a, wd * k) for P, a, wd in s.L]
def _lum(c): r, g, b = _K.C(c)[:3]; return float(np.clip(.04 + 1.02 * (.30 * r + .59 * g + .11 * b), .05, 1.))
def art(w, h, *it, k=1., **_): return Piece(w * k, h * k, [([p * k for p in _K.path(q[0])], q[1] if isinstance(q[1], float) else _lum(q[1]), (q[2] if len(q) > 2 else 0) * k) for q in it if q[0] != 't'])
def group(w, h, *q): return Piece(w, h, [l for p, x, y in q for l in p.at(x, y)])
def big(p, k): return Piece(p.w * k, p.h * k, p.at(p.w * k / 2, p.h * k / 2, k))
def turned(p, deg): return Piece(p.w, p.h, p.at(p.w / 2, p.h / 2, 1, -deg))
for _m in (_P,): _m.art, _m.group, _m.big, _m.turned, _m.tint = art, group, big, turned, lambda p, *a: p
PP = _P
@functools.lru_cache(None)
def prop(name, *a, **k): return getattr(_P, name)(*a, **k)
def put(e, p, x, y, h=None, k=1., rot=0., flip=False, lit=1., shade=.42, sh=.55, edge=3, mid=False, d=None, wash_=0.):
    """a thing standing at x, y (its foot; mid: its middle), h pixels high; lit: how much light it gets; light comes from the left; d: its distance, so that hills in front hide it"""
    k = h / p.h if h else k; w = p.w * k; hh = p.h * k; a = math.radians(rot); cx, cy = (x, y) if mid else (x + hh / 2 * math.sin(a), y - hh / 2 * math.cos(a)); L = p.at(cx, cy, k, rot, flip); A = np.vstack([q for P, _, _ in L for q in P]); x0, y0 = A.min(0); x1, y1 = A.max(0)
    keep = None
    if d is not None and getattr(e, 'd', None) is not None:
        q = np.s_[max(0, int(y0) - 20):min(Hh, int(y1) + 20), max(0, int(x0) - 20):min(W, int(x1 + w) + 20)]; m = e.d[q] < d * .97; keep = (q, m, e.t[q].copy(), e.v[q].copy(), e.o[q].copy(), e.w[q].copy()) if m.any() else None
    if sh and mid: e.fill(np.vstack(L[0][0]) * 1.0 + (max(6, w * .035), max(8, w * .05)), .10 * lit + .02, soft=max(3, w * .03))
    if sh and not mid: e.fill(arc(x + w * .22, y, w * .62, max(3, w * .055), 0, 6.283, 40), .16 * lit + .03, soft=max(2, w * .018))
    ww = max(1., x1 - x0); ed = max(1, round(edge * min(1., max(.4, max(w, hh) / 260))))
    for i, (P, tn, wd) in enumerate(L):
        if wd:
            for q in P:
                if tn < .42 or wd < 5: e.line(q, max(1, round(wd)), int(255 * (1 - tn * .75)))
                else: n = np.gradient(q, axis=0); n = np.column_stack([-n[:, 1], n[:, 0]]) / np.maximum(1e-6, np.hypot(n[:, 0], n[:, 1]))[:, None] * wd / 2; e.fill(np.vstack([q + n, (q - n)[::-1]]), tn * lit, edge=ed)
            continue
        b = np.vstack(P); bx, bw = (b[:, 0].min() + b[:, 0].max()) / 2, max(4., np.ptp(b[:, 0])); lean = (.0, .32, -.32)[i % 3]; amp = min(26., .15 * bw)
        g = lambda X, Y, tn=tn: (tn * (1.14 - shade * np.clip((X - x0) / ww, 0, 1)) * lit).astype(np.float32); v = lambda X, Y, bx=bx, bw=bw, lean=lean, amp=amp: Y + lean * X + amp * ((X - bx) / (bw / 2)) ** 2
        for q in P: e.fill(q, g, v, edge=ed)
    if wash_:
        X0, Y0, X1, Y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1) + 2), min(Hh, int(y1) + 2)
        if X1 > X0 and Y1 > Y0: m = np.zeros((Y1 - Y0, X1 - X0), np.uint8); [cv2.fillPoly(m, [np.int32(np.round(q - (X0, Y0)))], 255) for P, _, wd in L if not wd for q in P]; e.w[Y0:Y1, X0:X1] = np.maximum(e.w[Y0:Y1, X0:X1], wash_ * m / 255.)
    if keep: q, m, a_, b_, c_, w_ = keep; e.t[q][m] = a_[m]; e.v[q][m] = b_[m]; e.o[q][m] = c_[m]; e.w[q][m] = w_[m]
def ground(h, X, Z): return float(h(np.array([[X]], np.float32), np.array([[Z]], np.float32))[0, 0])
def stand(e, V, h, p, X, Z, m, up=0., **q):  # a thing in the country, m metres high
    x, y, k = V.xy(X, Z, ground(h, X, Z) + up); d = math.hypot(X - V.x, Z - V.z); q.setdefault('sh', .55 if up == 0 else 0); put(e, p, x, y, m * k, d=d, **q); return x, y, k
def cam(h, x=0., up=1.7, z=0., yaw=0., hz=780., f=1500.): return View(x, ground(h, x, z) + up, z, yaw, hz, f)

# ---- places
def room(e, wall=.60, y=1290, win=None, day=1., lamp=None, t=0., floor=.46, bricks=True, seed=11, view=None, beam=False):
    """a room of mud plaster; beam: the light of the window on the floor (never under words about a prophet or a Companion); win: (x, y, half width, half height) of its window or door; view(e2) draws what is seen through it; lamp: (x, y, reach, strength)"""
    e.t = (wall + .05 * NZ + .05 * NF).astype(np.float32); e.v = (yy + xx * .10 + 2.4 * NZ).astype(np.float32); r = np.random.default_rng(seed)
    if bricks:
        for _ in range(8):
            a0, b0 = r.uniform(0, W), r.uniform(120, y - 160)
            for j in range(int(r.integers(2, 4))):
                for i in range(int(r.integers(1, 4))): a, b = a0 + i * 74 + (j % 2) * 36, b0 + j * 34; e.fill([(a, b), (a + 68, b + 3), (a + 67, b + 29), (a + 1, b + 27)], wall + .10 * r.uniform(-1, 1), lambda X, Y: X + Y, edge=2)
    for _ in range(6): a, b = r.uniform(0, W), r.uniform(80, y - 300); e.line(np.cumsum(np.vstack([[a, b], np.column_stack([r.uniform(-16, 20, 9), r.uniform(8, 34, 9)])]), 0), 2)
    e.fill([(-9, y), (W + 9, y + 4), (W + 9, Hh + 9), (-9, Hh + 9)], lambda X, Y: floor + .07 * np.sin(X / 90 + Y / 31), lambda X, Y: Y * .8 + 6 * np.sin(X / 130 + Y / 60), edge=4)
    if win:
        x, b, w, h = win; L = np.exp(-((xx - x - 120) / 560) ** 2 - ((yy - b - 200) / 720) ** 2); e.t = (e.t * (.30 + .30 * day * .3 + .95 * L * day)).astype(np.float32); e.w = np.maximum(e.w, .22 * L * day)
        if beam: g = max(0., y - b - h); m = np.zeros((Hh, W), np.uint8); X0 = x + 90 + g * .22; cv2.fillPoly(m, [np.int32([(X0 - w, y + 60), (X0 + w, y + 60), (X0 + w * 1.9 + 130, y + 60 + 2.0 * h), (X0 - w * .8 + 130, y + 60 + 2.0 * h)])], 255); m = cv2.GaussianBlur(m, (0, 0), 9).astype(np.float32) / 255 * (yy > y); e.t = e.t + (.98 - e.t) * m * .8 * day; e.w = np.maximum(e.w, .55 * m * day)
        e.fill([(x - w - 30, b + h + 28), (x - w - 26, b - h - 26), (x + w + 26, b - h - 28), (x + w + 30, b + h + 26)], .42 + .35 * day, edge=4); P = [(x - w, b + h), (x - w + 3, b - h), (x + w - 2, b - h - 2), (x + w, b + h)]
        if view: opening(e, P, view)
        else: e.fill(P, .10 + .92 * day, lambda X, Y: Y, edge=4); e.w[int(max(0, b - h)):int(b + h), int(max(0, x - w)):int(x + w)] = .55 * day
    if lamp: x, b, r_, k = lamp; L = np.exp(-((xx - x) ** 2 + (yy - b) ** 2) / (2 * (r_ * 1.6) ** 2)) * k * (1 + .04 * math.sin(t * 13) + .03 * math.sin(t * 7.3)); e.t = (e.t * (.26 + 1.25 * L)).astype(np.float32); e.w = np.maximum(e.w, .5 * L)
    return e
def opening(e, P, view):  # another picture, seen through a hole of this one
    g = E(1.); view(g); m = np.zeros((Hh, W), np.uint8); cv2.fillPoly(m, [np.int32(np.asarray(P, float) * 16)], 255, cv2.LINE_AA, 4); m = m > 127
    for a in ('t', 'v', 'o', 'w'): getattr(e, a)[m] = getattr(g, a)[m]
    e.line(np.vstack([P, P[:1]]), 5)
def table(e, y=1120, tone=.66, back=.34, light=(180, 500, 700), seed=4, wood=True):  # a table by a window; the light comes from the left
    x0, y0, r0 = light; L = np.exp(-((xx - x0) / (r0 * 1.1)) ** 2 - ((yy - y0) / r0) ** 2); e.t = (back * (.5 + 1.5 * L) + .04 * NZ).astype(np.float32); e.v = (yy + xx * .08 + 2 * NZ).astype(np.float32); e.w = np.maximum(e.w, .25 * L)
    G = np.exp(-((xx - x0 - 160) / 760) ** 2); e.fill([(-9, y), (W + 9, y), (W + 9, Hh + 9), (-9, Hh + 9)], lambda X, Y: tone * (.62 + .55 * np.exp(-((X - x0 - 160) / 700) ** 2)) + .03 * np.sin(Y / 11 + 2 * np.sin(X / 170)), lambda X, Y: Y + 5 * np.sin(X / 150 + Y / 70) + 2 * np.sin(X / 37), edge=4)
    if wood:
        for k in range(1, 4): b = y + (Hh - y) * (k / 4) ** 1.5; e.line([(0, b), (W, b + 3)], 3)
    return e
def boards(e, tone=.62, light=(200, 500, 800), wide=216, seed=8):  # a wooden table seen from above
    r = np.random.default_rng(seed); x0, y0, r0 = light; i = (xx // wide).astype(int); e.t = (tone * (.45 + .75 * np.exp(-((xx - x0) ** 2 + (yy - y0) ** 2) / (2 * r0 * r0))) + .05 * np.sin(i * 2.3) + .03 * NF).astype(np.float32); e.v = (xx * .92 + 22 * np.sin(yy / 260 + i * 1.7) + 9 * np.sin(yy / 97 + i) * np.sin(xx / wide * 3.14) + 2 * NZ).astype(np.float32)
    for k in range(1, 5): e.line([(k * wide, -9), (k * wide + 3, Hh + 9)], 5)
    for _ in range(7): x, y = r.uniform(60, W - 60), r.uniform(80, Hh - 80); e.fill(arc(x, y, 11, 26, 0, 6.283, 24), .2, lambda X, Y: X + Y * .2, edge=2)
    return e
@functools.lru_cache(4)
def _cells(n, seed): r = np.random.default_rng(seed); s = r.uniform((-60, -60), (W + 60, Hh + 60), (n, 2)); a = (xx + 26 * NZ, yy + 26 * np.roll(NZ, 300, 1)); d, i = S.cKDTree(s).query(np.column_stack([a[0].ravel(), a[1].ravel()]), k=2); return (d[:, 1] - d[:, 0]).reshape(Hh, W).astype(np.float32), r.uniform(-1, 1, n)[i[:, 0]].reshape(Hh, W).astype(np.float32)
def soil(e, tone=.84, crack=0., n=70, seed=3, wet=None, lines=.35):  # the ground from straight above; crack: how wide it has split; wet: (x, y, reach) a dark patch
    e.t = (tone + .05 * NF + .05 * NZ).astype(np.float32); e.v = (yy * .9 + xx * lines + 14 * np.sin((xx + yy * .4) / 120) + 5 * NZ).astype(np.float32)
    if crack: d, c = _cells(n, seed); e.t = e.t + .07 * c; e.v = e.v + 40 * c + xx * c * .3; m = np.clip((crack * 9 - d) / 2, 0, 1); e.o = np.maximum(e.o, (m * 235).astype(np.uint8)); e.t = e.t * (1 - .35 * np.clip((crack * 26 - d) / 20, 0, 1))
    if wet: x, y, r = wet; d = np.hypot((xx - x), (yy - y) * 1.15) + 34 * NZ * min(1, r / 90); m = np.clip((r - d) / 14, 0, 1); e.t = e.t * (1 - .62 * m)
    return e
def cavern(e, lamp=(540, 900, 420, 1.), t=0., lit=.10):  # split rock, seen by one light
    x, y, r, k = lamp; L = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r)) * k * (1 + .04 * math.sin(t * 11)); e.t = np.clip((ROCKT * .62 + .14 * FACET) * (lit + 1.1 * L), .02, 1.05).astype(np.float32); e.v = ROCKV.copy(); e.o = np.maximum(e.o, (np.clip(2.6 - SEAM, 0, 1) * 220).astype(np.uint8)); e.w = np.maximum(e.w, .5 * L); return e
def lift(e, d):  # the whole picture d pixels higher, so that nothing stands behind three lines of words
    i = np.arange(Hh) + d; i = np.where(i > Hh - 1, 2 * (Hh - 1) - i, i); e.t, e.v, e.o, e.w = e.t[i], e.v[i], e.o[i], e.w[i]
def steps_(e, P, s=1., n=None, up=False, dk=.30, bare=False, low=1345):  # footprints along a way on the picture; n: how many are there already; none lower than low, where the words stand
    P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = int(d[-1] / (62 * s)); I = [i for i in range(m) if np.interp(i * 62 * s, d, P[:, 1]) < low]
    for i in I[:len(I) if n is None else max(0, int(n))]:
        a = i * 62 * s; x, y = np.interp(a, d, P[:, 0]), np.interp(a, d, P[:, 1]); x2, y2 = np.interp(a + 9, d, P[:, 0]), np.interp(a + 9, d, P[:, 1]); q = math.atan2(y2 - y, x2 - x) + math.pi / 2; o = 17 * s * (1 if i % 2 else -1); x, y = x + o * math.cos(q), y + o * math.sin(q)
        if not (-60 < x < W + 60 and -60 < y < Hh + 60): continue
        if bare: foot(e, x, y, s * .95, i % 2, q); continue
        M = np.array([[math.cos(q), math.sin(q)], [-math.sin(q), math.cos(q)]]); [e.fill(np.array(arc(0, c, a_ * s, b_ * s, 0, 6.283, 18)) @ M + (x, y), dk, lambda X, Y: Y + X * .3, edge=1 if s > .6 else 0) for c, a_, b_ in ((-13, 12.5, 21), (20, 10, 12))]
# ---- the map: Arabia and its neighbours, drawn from the real heights (dem/arabia.npz, web mercator)
_mer = lambda la: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
@functools.lru_cache(None)
def _arabia(): q = np.load(H / 'dem/arabia.npz'); return q['h'].astype(np.float32) * 10, q['s'].astype(np.float32), q['b']  # heights, distance to the coast (+ land, - sea), (lon0, mer0, px per degree)
@functools.lru_cache(None)
def _arabia2(): h, s, b = _arabia(); return cv2.GaussianBlur(h, (0, 0), .8), cv2.GaussianBlur(s, (0, 0), 1.3), b  # for maps that come very close: no steps along the coast
def chart(e, lon, lat, k=60., old=.90):  # k: pixels a degree; returns the function that finds a place on the picture
    h, s, (l0, m0, g) = _arabia2() if k > 170 else _arabia(); m = _mer(lat); X, Y = ((lon + (xx - W / 2) / k - l0) * g).astype(np.float32), ((m0 - m + (yy - 760) / k) * g).astype(np.float32); R = lambda a: cv2.remap(a, X, Y, cv2.INTER_CUBIC if k > 170 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); c = R(s) * k / g; H_ = R(h)
    q = max(1., 3 * g / k); lam = (cv2.remap(h, X - 1.2, Y - 1.2, cv2.INTER_LINEAR) - cv2.remap(h, X + 1.2, Y + 1.2, cv2.INTER_LINEAR)) * -1.; ld = c > 0; e.t = np.where(ld, np.clip(old + .06 * NF + np.clip(lam / 900, -.75, .10), .10, 1.02), .80 - .28 * np.exp(c.clip(-400, 0) / 60)).astype(np.float32); e.v = np.where(ld, yy * .8 + xx * .55, np.where(c > -120, -c * 1.05, yy)).astype(np.float32); e.o = np.maximum(e.o, (np.clip(2.6 - np.abs(c), 0, 1) * 255).astype(np.uint8))
    for q, m_ in ((Y > h.shape[0] - 4, 1), (Y < 3, 1), (X > h.shape[1] - 4, 0), (X < 3, 0)):  # the sheet ends where the heights end: a ruled frame and bare paper
        if q.any(): e.t[q] = .97; e.v[q] = yy[q]; e.o[q] = 0; b = np.argwhere(q)[:, 0 if m_ else 1]; z = float(b.min() if b.max() > (Hh if m_ else W) - 3 else b.max()); [e.line([(-9, z + o), (W + 9, z + o)] if m_ else [(z + o, -9), (z + o, Hh + 9)], w_, 220) for o, w_ in ((0, 5), (13 if b.max() > (Hh if m_ else W) - 3 else -13, 2))]
    return lambda lo, la: (W / 2 + (lo - lon) * k, 760 - (_mer(la) - m) * k)
def route(e, P, u, w=9, dash=0):  # a way on the map, drawn as far as u (0 to 1)
    if u <= 0: return P[0]
    P = curve(P, 200, False) if len(P) > 3 else np.array(P, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; a = np.linspace(0, d[-1] * min(1, u), 120); Q = np.column_stack([np.interp(a, d, P[:, 0]), np.interp(a, d, P[:, 1])]); f.red.append((Q, w)); return tuple(Q[-1])
def spot(e, x, y, r=13): e.fill(arc(x, y, r + 7, r + 7, 0, 6.283, 30), 1.02, edge=3); e.fill(arc(x, y, r, r, 0, 6.283, 30), .05)
def label(s, x, y, size=54, al=1., it=True, side='l', ar=None): f.words.append((s, x, y, size, al, it, side, ar))  # printed on the picture itself

# ---- the film
def begin(name, title, read, join=None, hold=None, verse=None, voice=None):
    f.name, f.title, f.read, f.verse, f.S = name, title, read, verse or {}, []; J = json.load(open(H.parent / f'noor-films/scripts/story-{name}.json')); f.n = len(J['beats']); tok = []
    for v in f.verse.values():
        if isinstance(v['ar'], str):
            tok = []
            for x in ' '.join(q['ar'] for q in J['verses']).replace('\u06de', ' ').split():  # without the sign of a new part of the book, which is no word of the verse
                if tok and (not re.search('[\u0621-\u064a\u0671]', x) or tok[-1] == '\u06de'): tok[-1] += ' ' + x  # a pause sign belongs to the word before it, the sign of a new part to the word after it
                else: tok.append(x)
            v['ar'] = [' '.join(tok[int(a.split('-')[0]):int(a.split('-')[-1]) + 1]) for a in v['ar'].split()]
        if 't' not in v:  # each line begins when the reciter was heard to begin it (noor-listen), else by its length
            h = [H.parent / f'noor-voices/heard/{v["part"]}{x}.json' for x in (f'-{v["a"]:g}', '')]; o = [v['a'], 0]; h = next((json.load(open(x)) for x in h if x.exists()), []); h = [[b[0] if b[2] == 'يا' else c[0], c[1]] for b, c in zip([[0, 0, '']] + h, h) if c[2] != 'يا']; h = [w for w in h if w[1] > v['a'] + .1 and w[0] < v['b'] - .1]; n = [sum(bool(re.search('[\u0621-\u064a\u0671]', x)) for x in l.split()) for l in v['ar']]; k = [len(re.sub('[^\u0621-\u064a\u0671]', '', l)) for l in v['ar']]
            v['t'] = [round(max(0, h[sum(n[:i])][0] - v['a']), 2) for i in range(len(n))] if len(h) == sum(n) else [round((v['b'] - v['a']) * .96 * sum(k[:i]) / sum(k), 2) for i in range(len(k))]; f.guess = len(h) != sum(n)
    voice = voice or ('fd' if (H.parent / f'noor-voices/takes/story-{name}-f00__fd.json').exists() else 'f'); hold = dict(hold or {}); hold.update({i: v['b'] - v['a'] for i, v in f.verse.items()}); f.join, f.hold, f.voice = join, hold, voice
def pic(n=1, push=(1., 1.06, 540, 800), mix=1.3, words=None):  # words: 'dark' or 'light'; without it the kit looks at the picture
    def deco(g): f.S.append(NS(draw=g, n=n, push=push, mix=mix, words=words)); return g
    return deco
def _times():
    i = 0; shots = []
    for s in f.S: shots.append(list(range(i, i + s.n))); i += s.n
    assert i == f.n, f'{f.name}: pictures for {i} beats, the script has {f.n}'
    o = sys.stdout; sys.stdout = open(os.devnull, 'w'); k = f.talk = Talk(f'story-{f.name}', shots, f.hold, f.voice); sys.stdout = o; say = []; f.shots = shots
    for i, B_ in enumerate(k.B):
        w = k.tk[i][1]; n = 0; q = []
        for en, _ in B_: q.append(k.st[i] + w[min(n, len(w) - 1)][0]); n += len(en.split())
        for (en, ar), a, b in zip(B_, q, q[1:] + [k.st[i] + k.tk[i][0] + .45]): say.append([round(a - .06, 2), round(b - .12, 2), en, ar])
    f.T = dict(end=round(k.t + 5.4, 2), cuts=k.cuts[:-1], on={}, quiet=list(k.quiet.values()), black=round(k.t + .3, 2), title=round(k.t + 1.1, 2), say=say); f.start = [0.] + k.cuts[:-1]; f.stop = k.cuts[:-1] + [f.T['black'] + 1.2]; json.dump(f.T, open(H / f'time-{f.name}.json', 'w'), ensure_ascii=False, indent=1); F.T = f.T
def at(w, d=0.):  # when a word of this picture is said: 'water', 'water~2' the second one; a number = seconds after the picture began
    if not isinstance(w, str): return f.start[f.k] + w + d
    m = re.match(r"([a-z']+)(?:~(\d))?$", w.lower()); q = [f.talk.st[b] + x for b in f.shots[f.k] for x, z in f.talk.tk[b][1] if z == m[1]]; n = int(m[2] or 1)
    if len(q) < n: raise SystemExit(f"{f.name} picture {f.k}: no word '{w}' in: " + ' '.join(z for b in f.shots[f.k] for _, z in f.talk.tk[b][1]))
    return q[n - 1] + d
def on(w, dur=.8, d=0.): return e_((f.t - at(w, d)) / dur)
def since(w, d=0.): return max(0., f.t - at(w, d))
def turn(e, w, A, B, dur=1.3, d=0.):  # one picture runs into another in the middle of a beat; w: the word where it begins
    k = on(w, dur, d)
    if k <= 0: A(e)
    elif k >= 1: B(e)
    else: a, b = E(1.), E(1.); A(a); r, q = f.red, f.words; f.red, f.words = [], []; B(b); f.red, f.words = (f.red, f.words) if k > .5 else (r, q); e.im = ink(a.img().astype(np.float32), b.img().astype(np.float32), k)
def quiet(): b = next((b for b in f.shots[f.k] if b in f.verse), None); return f.talk.quiet[b] if b is not None else (1e9, 1e9)
def picture(j, t, text_=True):
    s = f.S[j]; f.k, f.t, f.red, f.words = j, t, [], []; e = E(1.); s.draw(e, t - f.start[j]); im = (e.img() if getattr(e, 'im', None) is None else e.im).astype(np.float32)
    for Q, w in f.red:
        m = np.zeros((Hh, W), np.uint8); cv2.polylines(m, [np.int32(Q * 16)], False, 255, w, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.1).astype(np.float32)[..., None] / 255 * .92; im = im * (1 - m) + RED * m
    for w in f.words: _print(im, *w)
    a, b, cx, cy = s.push; t0, t1 = f.start[j] - 1, f.stop[j] + 1; z = a + (b - a) * float(np.clip((t - t0) / (t1 - t0), 0, 1))
    if z > 1.0005: im = cv2.warpAffine(im, np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]), (W, Hh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return im
def _print(im, s, x, y, size, al, it, side, ar):  # a word on the engraving: ink on a patch of bare paper
    if al <= 0: return
    q = fell(size, 'it' if it else 'rm'); w = int(q.getlength(s)) + 60; a = ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), int(size * .8)); w = max(w, int(a.getlength(ar, direction='rtl', language='ar')) + 60) if ar else w; h = int(size * (2.5 if ar else 1.5)); l = Image.new('L', (w, h)); d = ImageDraw.Draw(l); d.text((w / 2, size * .75), s, font=q, fill=255, anchor='mm')
    if ar: d.text((w / 2, size * 1.8), ar, font=a, fill=255, anchor='mm', direction='rtl', language='ar')
    X = int(x if side == 'l' else x - w if side == 'r' else x - w / 2); Y = int(y - h / 2); X0, Y0, X1, Y1 = max(0, X), max(0, Y), min(W, X + w), min(Hh, Y + h)
    if X1 <= X0 or Y1 <= Y0: return
    m = np.array(l, np.float32)[Y0 - Y:Y1 - Y, X0 - X:X1 - X] / 255 * al; g = np.clip(cv2.GaussianBlur(m, (0, 0), 9) * 3.4, 0, .94 * al)[..., None]; r = np.s_[Y0:Y1, X0:X1]; im[r] = im[r] * (1 - g) + PAP * 1.0 * g; im[r] = im[r] * (1 - m[..., None]) + INK * .7 * m[..., None]
@functools.lru_cache(None)
def _dark(j):  # dark words on a pale picture, pale words on a dark one
    if f.S[j].words: return f.S[j].words == 'dark'
    k = f.k, f.t; m = picture(j, (f.start[j] + f.stop[j]) / 2)[1400:1680].mean(); f.k, f.t = k; return m > .56
def lines(s, z, w=960, n=3):
    q = s.split()
    for m in range(1, n + 1):
        best = None
        def go(i, left, cur):
            nonlocal best
            if left == 1:
                c = cur + [' '.join(q[i:])]; v = max(fell(z).getlength(x) for x in c)
                if best is None or v < best[0]: best = (v, c)
                return
            for j in range(i + 1, len(q) - left + 2): go(j, left - 1, cur + [' '.join(q[i:j])])
        if m <= len(q): go(0, m, [])
        if best and best[0] <= w: return best[1]
    return best[1]
def scene(t):
    C = f.T['cuts']
    for j, c in enumerate(C):
        w = f.S[j].mix
        if abs(t - c) < w / 2: return ink(picture(j, t), picture(j + 1, t), float(ease((t - c) / w + .5)))
    return picture(sum(t >= c for c in C), t)
def frame(t):
    img = scene(t); T = f.T; v = e_((t - T['black']) / 1.2); img = img * (1 - v) + INK * .16 * v; n = int(t * FPS); fl = 1 + .012 * math.sin(n * 1.7) + .010 * math.sin(n * .63); img = img * (VIG * fl)[..., None]; img = cv2.warpAffine(img.astype(np.float32), np.float32([[1, 0, .7 * math.sin(n * 1.3)], [0, 1, .9 * math.sin(n * .9)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT); img = img + np.roll(GR[n % 8] * .024, (n * 137) % 900, 0)[..., None]; r = np.random.default_rng(n)
    for _ in range(int(r.integers(0, 4))): x, y = r.integers(0, W), r.integers(0, Hh); cv2.circle(img, (int(x), int(y)), int(r.integers(1, 4)), (.12, .1, .08) if r.random() < .6 else (.95, .9, .8), -1, cv2.LINE_AA)
    for t0, t1, en, ar in T['say']:
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .18))
        if al <= 0: continue
        dk = _dark(sum(c <= t0 + .3 for c in T['cuts'])); cw, ha = (INK * .55, PAP * 1.02) if dk else (CREAM, INK * .28)
        if dk: img = wash(img, al)
        L = lines(en, 78); z = min(78, *(int(78 * 980 / fell(78).getlength(s)) for s in L)); y = 1572 - 86 * len(L) + 10; [text(img, s, y + 86 * i, z, al, cw, sh=.92, halo=ha) for i, s in enumerate(L)]; w_ = ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), 58).getlength(ar, direction='rtl', language='ar'); text(img, ar, 1610, min(58, int(58 * 980 / w_)), al, cw, sh=.92, ar=True, halo=ha)
    for b, v in f.verse.items():
        q0, q1 = f.talk.quiet[b]
        if not q0 - .2 < t < q1 + .4: continue
        out = float(ease((q1 + .3 - t) / .5)); m = len(v['ar']); gap = min(112, 620 / m); size = min(76, int(gap * .68)); sh = float(ease((t - q0) / .8)) * out; img = img * (1 - .34 * sh)
        for i, (s, a) in enumerate(zip(v['ar'], v['t'])): _verse(img, s, 210 + gap * i, size, float(ease((t - q0 - a) / .7)) * out)
        L = v['en']; z = min(50, *(int(50 * 980 / fell(50).getlength(s)) for s in L)); y = 1640 - 60 * len(L); [text(img, s, y + 60 * i, z, sh, CREAM, sh=.95, halo=INK * .25) for i, s in enumerate(L)]; text(img, v['ref'], 1672, 44, sh, CREAM, font='it', sh=.95, halo=INK * .25)
    al = float(ease((t - T['title']) / .7))
    if al > 0:
        n = len(f.title); z = min(132, *(int(132 * 940 / fell(132).getlength(s)) for s in f.title)); y = 760 - 66 * n; [text(img, s, y + 132 * i, z, al) for i, s in enumerate(f.title)]; al2 = float(ease((t - T['title'] - .5) / .6)); y += 132 * n + 14; text(img, f.read[0], y, 50, al2, font='it'); text(img, f.read[1], y + 88, 52, al2, ar=True)
        if al2 > 0: g = cv2.resize(LOGO, None, fx=330 / LOGO.shape[1], fy=330 / LOGO.shape[1], interpolation=cv2.INTER_AREA).astype(np.float32) / 255; h, w = g.shape[:2]; q = np.s_[1200:1200 + h, W // 2 - w // 2:W // 2 - w // 2 + w]; m = g[..., 3:] * al2; img[q] = img[q] * (1 - m) + g[..., 2::-1] * m; text(img, 'noorcodex.com', 1200 + h + 74, 56, al2)
    return (np.clip(img, 0, 1) ** .97 * 255 + .5).astype(np.uint8)
def _small(t): g = cv2.resize(frame(t), None, fx=f.z, fy=f.z, interpolation=cv2.INTER_AREA).copy(); cv2.putText(g, f'{t:.1f}', (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .45, (200, 40, 20), 1, cv2.LINE_AA); return g
def finish():
    F.frame = frame; a = sys.argv[1:]; _times(); f.z = .5
    if a[0] == 'when':  # when out.jpg 3:bought+.1 click ...: the seconds of the sounds (picture:word, or picture:seconds), and four pictures around each
        from multiprocessing import Pool; cv2.setNumThreads(1); f.z = .15; ts = []
        for w in a[2::2]: m = re.match(r"(\d+):([a-z'~0-9.]+?)([+-][.\d]+)?$", w); f.k = int(m[1]); q = m[2]; ts.append(at(float(q) if re.fullmatch(r'[\d.]+', q) else q, float(m[3] or 0)))
        with Pool(4) as p: fr = p.map(_small, [min(max(0., t + d), f.T['end'] - .1) for t in ts for d in (-.25, .1, .45, 1.)])
        cv2.imwrite(a[1], np.hstack(fr)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); near = [min((abs(t - x), t - x) for x in f.talk.st.values())[1] for t in ts]; hush = [any(q0 - .3 < t < q1 + .3 for q0, q1 in f.T['quiet']) for t in ts]
        print(f.name, *(f'{t:.2f} {n}' + ('!first-word' if -.12 < d < .40 else '') + ('!recitation' if h else '') for t, n, d, h in zip(ts, a[3::2], near, hush))); return
    if a[0] == 'mix': k = f.talk; print(' '.join([f'story-{f.name}-f{i:02d}__{k.v} {round(x * 1000)}' for i, x in k.st.items()] + [f"verse:{v['part']}:{v['a']}:{v['b']} {round(k.quiet[b][0] * 1000)}" for b, v in f.verse.items()])); return
    two = lambda: [t for t in sorted({round(s + (e - s) * q, 1) for s, e in zip(f.start, f.stop) for q in (.30, .82)} | {round(q1 - .6, 1) for _, q1 in f.T['quiet']} | {round(f.T['end'] - .3, 1)}) if t < f.T['end']]  # the moments of the sheet
    if a[0] == 'clean': f.T['say'] = []; cv2.imwrite(a[1], frame(two()[int(a[2][1:])] if a[2][0] == '#' else float(a[2]))[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 94]); return  # one picture without the narrator's words, for the cover; #5 = the sheet's moment 5, counted from 0
    if a[0] in ('sheet', 'still'):
        from multiprocessing import Pool; cv2.setNumThreads(1); ts = [float(x) for x in a[2:]]
        if a[0] == 'sheet':  # two moments of every picture, the verse, the end
            f.z = .25; ts = two()
        with Pool(4) as p: fr = p.map(_small, ts)
        n = min(8 if a[0] == 'sheet' else 4, len(fr)); fr += [np.zeros_like(fr[0])] * (-len(fr) % n); cv2.imwrite(a[1], np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); print(f.name, 'end', f.T['end'], 'voice', f.voice, 'cuts', f.T['cuts'], *(['VERSE TIMES GUESSED'] if getattr(f, 'guess', 0) else [])); return
    F.main()
