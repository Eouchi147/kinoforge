"""You Asked, the kit for new films: one picture per beat of the script, everything cut from paper, every piece put down on the word it belongs to.
A film is a short list: scene(colour), head('Why take', 'your shoes off?'), P(prop, x, y, 'word'), then finish(). Times come from the narrator's takes when they are recorded, by guess until then, so a film moves by itself after recording.
  python3 <film>.py still out.jpg sec... | python3 <film>.py sheet out.jpg (one picture of every moment when a card is full) | python3 <film>.py out.mp4 [from] [to] | python3 <film>.py mix (the line for the voice track)
  art(w, h, (path, colour), (path, colour, pen width), ('t', x, y, text, size, colour), ...) draws a prop as layers of cut paper. A path is written like in SVG (M L H V C Q S Z, small letters are relative), or 'c x y r', 'e x y rx ry [turn]', 'r x y w h [round]'.
  A time is a word of the scene ('shoes', 'the~2' = the second one, 'shoes+.4'), or seconds after the scene began."""
import json, math, os, re, sys
import numpy as np, cv2
import film as F
_kept = {k: getattr(F, k) for k in ('frame', 'put', 'pen', 'strip', 'main')}  # some older films swap parts of the engine when they are read
import white as V
from film import hx, noise, fibre, poly, torn, disc, FT, AR, ink_text, strip, cut, tape, flip, S, Pen, sky as _sky, hillp, ease, H, LIN, GOLD, INK, OLIVE, SAGE, CLAY, WHITE, R
from five import wave, splat, shirt, fall
from white import piece, on, box, crown, crownb, taxi, sheet as cloth, suitcase, foot, hill, drop, tag, plane, XS
from fast import glue, rnd, glass, bubble, plate, clock, hand as clockhand, moon, envelope, flap, seal, bottle, tap, V_ink, quran, fridge
from ask1 import mat, shoe, coin, pot, tree, say_bubble, slip, loop
from death import pencil, ledger, tower, purse, well, bench, lit
from hair import scarf, book, tent, eye, brow, frame_, window, arrow, fold, rug, blessing
from pork import palm, loaf, ear, bowl, cloud, scroll, egg, sandwich, masked, pan
from words import bloom, bird
from god import newspaper, burst, oldbook
from talk import Talk, cl
for _k, _v in _kept.items(): setattr(F, _k, _v)
TEAL, SKYB, NIGHT, SAND, DUNE, ROSE, PLUM, LEAF, WOOD, GREY, DUSK = map(hx, ('#6E9C97', '#9CC3CC', '#2B3348', '#EBD2A0', '#CFA468', '#C97B63', '#6B4A66', '#7BA557', '#A8653A', '#8E9490', '#55618A'))
NAMES = dict(LIN=LIN, GOLD=GOLD, INK=INK, OLIVE=OLIVE, SAGE=SAGE, CLAY=CLAY, WHITE=WHITE, TEAL=TEAL, SKYB=SKYB, NIGHT=NIGHT, SAND=SAND, DUNE=DUNE, ROSE=ROSE, PLUM=PLUM, LEAF=LEAF, WOOD=WOOD, GREY=GREY, DUSK=DUSK)
C = lambda c: c if isinstance(c, tuple) else NAMES[c] if c in NAMES else hx(c)

# ---- drawing with paper
def path(p):  # a list of outlines
    w = p.split()
    if w[0] == 'c': x, y, r = map(float, w[1:4]); w = ['e', x, y, r, r]
    if w[0] == 'e': x, y, a, b = map(float, w[1:5]); q = math.radians(float(w[5])) if len(w) > 5 else 0; t = np.linspace(0, 2 * np.pi, max(24, int(max(a, b) / 3)), endpoint=False); X, Y = a * np.cos(t), b * np.sin(t); return [np.column_stack([x + X * math.cos(q) - Y * math.sin(q), y + X * math.sin(q) + Y * math.cos(q)])]
    if w[0] == 'r':
        x, y, a, b = map(float, w[1:5]); r = min(float(w[5]), a / 2, b / 2) if len(w) > 5 else 0
        if not r: return [np.array([(x, y), (x + a, y), (x + a, y + b), (x, y + b)])]
        t = np.linspace(0, np.pi / 2, 9); return [np.array([(cx + r * math.cos(u + k * np.pi / 2), cy + r * math.sin(u + k * np.pi / 2)) for k, (cx, cy) in enumerate(((x + a - r, y + b - r), (x + r, y + b - r), (x + r, y + r), (x + a - r, y + r))) for u in t])]
    tok = re.findall(r'[MLHVCQSTZmlhvcqstz]|-?\d*\.?\d+', p); i = 0; out, cur = [], []; at = np.zeros(2); ctl = qc = None; c = ''; num = lambda n: [float(tok[i + k]) for k in range(n)]
    while i < len(tok):
        if tok[i].isalpha(): c = tok[i]; i += 1
        o = at if c.islower() else np.zeros(2); u = c.upper()
        if u == 'Z': out.append(np.array(cur)); at = cur[0]; cur = []; continue
        if u == 'M':
            if len(cur) > 1: out.append(np.array(cur))
            at = o + num(2); i += 2; cur = [at]; c = 'l' if c == 'm' else 'L'; ctl = None; continue
        if not cur: cur = [at]
        if u in 'LHV': n = 1 if u in 'HV' else 2; v = num(n); i += n; at = o + v if n == 2 else np.array([o[0] + v[0], at[1]]) if u == 'H' else np.array([at[0], o[1] + v[0]]); cur.append(at); ctl = None; continue
        n = 6 if u == 'C' else 2 if u == 'T' else 4; v = np.array(num(n)).reshape(-1, 2) + o; i += n
        if u == 'T': v = np.vstack([2 * at - qc if qc is not None else at, v]); u = 'Q'
        qc = v[0] if u == 'Q' else None
        if u == 'S': v = np.vstack([2 * at - ctl if ctl is not None else at, v])
        if u == 'Q': v = np.vstack([at + (v[0] - at) * 2 / 3, v[1] + (v[0] - v[1]) * 2 / 3, v[1]])
        t = np.linspace(0, 1, max(8, int(sum(np.hypot(*(b - a)) for a, b in zip([at, *v], v)) / 9)))[1:, None]; cur += list((1 - t) ** 3 * at + 3 * (1 - t) ** 2 * t * v[0] + 3 * (1 - t) * t * t * v[1] + t ** 3 * v[2]); ctl = v[1]; at = v[2]
    if len(cur) > 1: out.append(np.array(cur))
    return out
def art(w, h, *it, lip=7, k=1., shade=.30, grain=1.):
    m = 26 + lip; Hh, Ww = int(h * k) + 2 * m, int(w * k) + 2 * m; c = np.zeros((Hh, Ww, 4), np.float32); f = 1 + (fibre(Hh, Ww)[..., None] - 1) * grain
    for q in it:
        if q[0] == 't':
            _, x, y, s, size, col, *ar = q; g = ink_text(s, (AR if ar else FT)(int(size * k)), bool(ar)); a = np.zeros((Hh, Ww), np.float32); x, y = int(x * k + m - g.shape[1] / 2), int(y * k + m - g.shape[0] / 2); d = a[max(0, y):y + g.shape[0], max(0, x):x + g.shape[1]]; d[:] = g[:d.shape[0], :d.shape[1]]; sh = 0
        else:
            a = np.zeros((Hh, Ww), np.uint8); P = path(q[0]); wd = q[2] * k if len(q) > 2 else 0; P = [p * k + m for p in P]
            if wd: [cv2.polylines(a, [np.int32(p * 16)], False, 255, max(1, round(wd)), cv2.LINE_AA, 4) for p in P]
            else: P = [p + (R.normal(0, .5, p.shape) if len(p) > 12 else 0) for p in P]; cv2.fillPoly(a, [np.int32(p * 16) for p in P], 255, cv2.LINE_AA, 4)
            a = a.astype(np.float32) / 255; sh = shade if not wd or wd > 14 else shade * .35; col = q[1]
        A = a[..., None]
        if sh and c[..., 3].any(): b = cv2.GaussianBlur(np.roll(a, (5, 3), (0, 1)), (0, 0), 4)[..., None]; c[..., :3] *= 1 - sh * b * (1 - A)
        c[..., :3] = c[..., :3] * (1 - A) + np.array(C(col), np.float32) * f * A; c[..., 3] = np.maximum(c[..., 3], a)
    if lip:
        o = cv2.dilate(c[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * lip + 1,) * 2)); o = cv2.GaussianBlur(o, (0, 0), 1.2); A = c[..., 3:]; c[..., :3] = c[..., :3] * A + np.array(WHITE, np.float32) * f * (1 - A); c[..., 3] = np.maximum(o, c[..., 3])
    return c
def group(w, h, *q):  # several pieces glued into one: (piece, x, y)
    c = np.zeros((int(h), int(w), 4), np.float32); [glue(c, p, x, y) for p, x, y in q]; return c
def big(p, k): return cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 1.2)
def tint(p, col, a=.5): p = p.copy(); p[..., :3] = p[..., :3] * (1 - a) + np.array(C(col), np.float32) * a; return p
def crop(p, w, h, x=None, y=None):  # a part of a sheet, its edges cut straight
    x, y = p.shape[1] / 2 if x is None else x, p.shape[0] / 2 if y is None else y; x0, y0 = int(max(0, x - w / 2)), int(max(0, y - h / 2)); q = np.pad(p[y0:y0 + int(h), x0:x0 + int(w)], ((34, 34), (34, 34), (0, 0))); A = cv2.dilate(q[..., 3], np.ones((15, 15))); q[..., :3] = q[..., :3] * q[..., 3:] + np.array(WHITE, np.float32) * (1 - q[..., 3:]); q[..., 3] = A; return q
def turned(p, deg): h, w = p.shape[:2]; s = int(math.hypot(h, w)) + 2; M = cv2.getRotationMatrix2D((w / 2, h / 2), deg, 1); M[:, 2] += (s / 2 - w / 2, s / 2 - h / 2); return cv2.warpAffine(p, M, (s, s))
_land = None
def _whole(p):  # a coast that crosses the date line, in one piece
    q = [list(p[0])]
    for x, y in p[1:]: q.append([x + 360 * round((q[-1][0] - x) / 360), y])
    return q
def world(w=980, land=SAND, sea=SKYB, lip=6):  # the map of the world (Natural Earth 1:110m, public domain), without Antarctica
    global _land
    _land = _land or [_whole(p) for p in json.loads(re.search(r'const LAND = (\[.*?\]);', open(H.parent / 'noor-creations/land.js').read(), re.S)[1])]; k = w / 360; h = int(k * 142); L = []
    for p in _land:
        a = np.array(p)
        if a[:, 1].mean() <= -58 or len(p) <= 4: continue
        L += [a] + [a - [360, 0]] * int(a[:, 0].max() > 180) + [a + [360, 0]] * int(a[:, 0].min() < -180)
    return art(w, h, (f'r 0 0 {w} {h}', sea), *[(' '.join(f'{"ML"[i > 0]}{(x + 180) * k:.1f} {(84 - y) * k:.1f}' for i, (x, y) in enumerate(p)) + 'Z', land) for p in L], lip=lip, shade=.2)
def region(w, h, lon, lat, k, land=SAND, sea=SKYB):  # a small part of the same map drawn large: w by h around a place, k points to a degree
    world(100); Wd, Hg = w + 160, h + 160; X, Y = lambda x: Wd / 2 + (x - lon) * k, lambda y: Hg / 2 + (lat - y) * k; L = [np.array(p) + [q, 0] for p in _land if len(p) > 4 for q in (-360, 0, 360)]
    return crop(art(Wd, Hg, (f'r 0 0 {Wd} {Hg}', sea), *[(' '.join(f'{"ML"[i > 0]}{X(x):.1f} {Y(y):.1f}' for i, (x, y) in enumerate(p)) + 'Z', land) for p in L if X(p[:, 0].max()) > 0 and X(p[:, 0].min()) < Wd and Y(p[:, 1].min()) > 0 and Y(p[:, 1].max()) < Hg], lip=6, shade=.2), w, h)
def onmap(lon, lat, w, x, y): k = w / 360; return x - w / 2 + (lon + 180) * k, y - k * 71 + (84 - lat) * k  # where a place lies when the map stands at x, y

# ---- the film
ROT = -1  # the engine counts turns against the clock
class _Film: pass
f = _Film()
def begin(name, hold=None, join=None, voice='d', verse=None):
    """verse: {beat: dict(part='020012', a=.3, b=9.8, ar=['line', ...], t=[0, 3.1], en=['line', ...], ref="Qur'an 20:12")}: a real reciter after that beat, nothing else heard."""
    f.name, f.verse, f.L, f.k, f.heads, f.moments, f.on = name, verse or {}, [], -1, [], [], 0
    J = json.load(open(H.parent / f'noor-films/scripts/asked-{name}.json'))
    for v in f.verse.values():  # ar '0-4 5-9' takes the words from the script's own verse; without t the lines begin when the reciter was heard to begin them (noor-listen), else by their length
        if isinstance(v['ar'], str):
            tok = []
            for x in J['verses'][0]['ar'].split():
                if tok and not re.search('[\u0621-\u064a\u0671]', x): tok[-1] += ' ' + x
                else: tok.append(x)
            v['ar'] = [' '.join(tok[int(a.split('-')[0]):int(a.split('-')[-1]) + 1]) for a in v['ar'].split()]
        if 't' not in v:
            h = [H.parent / f'noor-voices/heard/{v["part"]}{x}.json' for x in (f'-{v["a"]:g}', '')]; h = next((json.load(open(x)) for x in h if x.exists()), []); h = [w for w in h if w[1] > v['a'] + .1 and w[0] < v['b'] - .1]; n = [sum(bool(re.search('[\u0621-\u064a\u0671]', x)) for x in a.split()) for a in v['ar']]; k = [len(re.sub('[^\u0621-\u064a\u0671]', '', a)) for a in v['ar']]
            v['t'] = [round(max(0, h[sum(n[:i])][0] - v['a']), 2) for i in range(len(n))] if len(h) == sum(n) else [round((v['b'] - v['a']) * .96 * sum(k[:i]) / sum(k), 2) for i in range(len(k))]
    hold = dict(hold or {}); hold.update({i: v['b'] - v['a'] for i, v in f.verse.items()}); f.talk = Talk(f'asked-{name}', [[i] for i in range(99)][:len(json.load(open(H.parent / f'noor-films/scripts/asked-{name}.json'))['beats'])] if not join else join, hold, voice); f.shots = [[i] for i in range(len(f.talk.B))] if not join else join
    XS[:] = [540 + 1500 * i for i in range(len(f.shots) + 2)]; o = sys.stdout; sys.stdout = open(os.devnull, 'w'); tmp = H / f'time-{name}.json'; old = tmp.read_text() if tmp.exists() else ''; f.talk.save({}); sys.stdout = o; new = tmp.read_text()
    f.T = json.loads(new); F.T, F.G, F.P, V.T = f.T, f.T['on'], [], f.T; F.cam = V.cam; f.start = [.15] + [c + .25 for c in f.T['cuts']]; f.end = f.T['cuts'] + [f.T['end']]
def tm(t, first=False):  # a time from a word of this scene
    if t is None: return -9
    if not isinstance(t, str): return f.start[f.k] + t if t >= 0 else f.end[f.k] + t
    m = re.match(r"([a-z']+)(?:~(\d))?(\+?-?[\d.]+)?$", t.lower()); assert m, t; n = int(m[2] or 1); d = float((m[3] or "0").replace("+-", "-")); hits = [f.talk.st[b] + x for b in f.shots[f.k] for x, w in f.talk.tk[b][1] if w == m[1]] if f.k < len(f.shots) else [f.start[f.k]]
    if len(hits) < n and os.environ.get('MISSING'): sys.stderr.write(f"MISSING {f.name} {f.k} {t} | {' '.join(w for b in f.shots[f.k] for _, w in f.talk.tk[b][1])}\n"); return f.start[f.k] + .5  # MISSING=1: every cue word the voice no longer says
    if not hits: raise SystemExit(f"{f.name} scene {f.k}: no word '{m[1]}' in: " + ' '.join(w for b in f.shots[f.k] for _, w in f.talk.tk[b][1]))
    return round(hits[n - 1] + d, 3)
def add(img, x, y, r=0, k=1., d=0., **q): c = XS[f.k]; s = S(img, c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), r, k, d, **{'z': len(f.L), **q}); f.L.append(s); return s
def scene(col=None, r=None, d=-.10):  # the next picture; a colour lays a big torn sheet under it
    f.k += 1; f.heads = []; f.col = C(col) if col is not None else None; f.n = 0; f.moments.append(round(f.end[f.k] - .45, 2))
    if col is not None: add(torn(970, 1460, C(col), 1.4, 12), 540, 860, (2, -2)[f.k % 2] if r is None else r, d=d)
def P(img, x, y, t=None, r=0, k=1., how='drop', d=.04, lift=2., mv=None, until=None, z=None):  # one piece: where its middle lies, when it lands
    q = dict(t=tm(t), how=how if t is not None else '', lift=lift, move=mv); 
    if until is not None: q['until'] = tm(until)
    if z is not None: q['z'] = z
    s = add(img, x, y, r, k, d, **q); return s
def gone(t, *q, mark=True):  # these fall off the table
    t = tm(t) if isinstance(t, str) or (isinstance(t, (int, float)) and t < 60 and not isinstance(t, np.floating)) else float(t); mark and f.moments.append(round(t - .12, 2))
    for i, s in enumerate(q): fall(s, t + .05 * i, (-1) ** (i + int(s.z)))
SET = [('WHITE', 'CLAY'), ('WHITE', 'GOLD'), ('GOLD', 'CLAY'), ('WHITE', 'OLIVE'), ('GOLD', 'OLIVE'), ('CLAY', 'WHITE')]
def words(s, size, col='WHITE', w=900, wd=75):  # words on a strip, never wider than w
    tc = {'WHITE': INK, 'GOLD': INK, 'LIN': INK, 'SAND': INK}.get(col, WHITE); p = strip(s, size, C(col), tc, wd=wd)
    while p.shape[1] - 52 > w: size = int(size * min(.97, w / (p.shape[1] - 52))); p = strip(s, size, C(col), tc, wd=wd)
    return p
def head(*lines, y=235, cols=None, size=None, keep=False, w=900, side=None, d=.10, prev=True):
    """One to three strips at the top of the picture, each landing on its own first word ('word|text' names another word). The words before them fall away. A line may be (text, size)."""
    out = []; now = f.start[f.k] - .2; pal = cols or next(c for c in SET[f.on % len(SET):] + SET if f.col is None or all(sum(abs(a - b) for a, b in zip(C(x), f.col)) > .5 for x in c)); f.on += 1; yy = y; last = 0; tk = [(f.talk.st[b] + x, w_) for b in f.shots[f.k] for x, w_ in f.talk.tk[b][1]] if f.k < len(f.shots) else []; seen = getattr(f, 'seen', None); t0 = max([s.t for s in f.heads], default=-9)
    for i, s in enumerate(lines):
        s, z = s if isinstance(s, tuple) else (s, None); key, s = s.split('|') if '|' in s else (None, s); z = z or (size[i] if size else 190 if len(lines) == 1 else (124, 200, 150)[i])
        if key is not None: hits = [x for x, w_ in tk if w_ == key and x > t0 + .05]; t = hits[0] if hits else tm(key if not re.match(r'^-?[\d.]+$', key) else float(key))
        else:
            q = next((c for c in map(cl, s.split()) if c), ''); hits = [x for x, w_ in tk if w_ == q and x > t0 + .05]; 
            if not hits and os.environ.get('MISSING'): sys.stderr.write(f"MISSING {f.name} {f.k} '{s}' stands on no word\n"); hits = [0]
            if not hits: raise SystemExit(f"{f.name} scene {f.k}: '{s}' lands on no word of: " + ' '.join(w_ for _, w_ in tk))
            t = hits[0]
        if os.environ.get('MISSING') and (no := [c for c in map(cl, s.split()) if c and c not in {w_ for _, w_ in tk}]): sys.stderr.write(f"UNSAID {f.name} {f.k} '{s}': {' '.join(no)}\n")  # words on the strip the voice of this scene does not say
        t0 = t; p = words(s, z, pal[i % len(pal)], w); hh, ww = p.shape[0] - 52, p.shape[1] - 52
        if i: yy += last / 2 + hh / 2 + 9
        last = hh; left = (i + f.on) % 2 == 0 if side is None else side; x = 540 + (-1 if left else 1) * max(0, (w - ww) / 2 - 10) * (.9 if len(lines) > 1 else .55); out.append(add(p, x, yy, (-3.2, 2.2, -2)[i] * (1 if left else -1) * (1 if ww < 700 else .6), d=d + .025 * i, t=round(t - .04, 3), lift=2 + .4 * i, z=5000 + len(f.L)))
    if f.heads and not keep: gone(np.float64(out[0].t - .1), *f.heads)
    f.strips = getattr(f, 'strips', []) + out
    f.heads = out if not keep else f.heads + out; f.moments.append(round(out[-1].t + .35, 2)) if False else None; f.yy = yy + last / 2; return out
def drophead(t): gone(t, *f.heads); f.heads = []
def note(s, x, y, t=None, size=44, r=0, col='OLIVE', until=None): return P(strip(s, size, C(col), {'OLIVE': LIN, 'INK': LIN, 'CLAY': WHITE, 'NIGHT': LIN}.get(col, INK), (18, 12), .3), x, min(y, 1540), t, r, d=.03, lift=.8, until=until)  # a small label: a source, a name
def pbuh(x, y, t=None, k=.8, r=2, until=None): return P(blessing(), x, y, t, r, k, d=.12, lift=1.6, z=4900, until=until)
def dust(n, x, y, w, h, cols, t=None, r=(5, 12), seed=1, wind=None, until=None, d=.03, step=0., how='drop'):  # loose grains; wind(i, rnd) gives each its own way to move
    q = np.random.default_rng(seed); return [P(disc(int(q.integers(*r)), C(cols[i % len(cols)]), 0), q.uniform(x - w / 2, x + w / 2), q.uniform(y - h / 2, y + h / 2), None if t is None else tm(t) - f.start[f.k] + step * i, d=d, lift=.5, mv=wind(i, q) if wind else None, until=until, how=how) for i in range(n)]
# ---- ways to move
sway = lambda a=2., s=1.5, k=0.: lambda q: (0, 0, a * math.sin(q * s + k), 1)
bob = lambda a=8., s=1.5, k=0.: lambda q: (a * .4 * math.cos(q * s * .8 + k), a * math.sin(q * s + k), a * .1 * math.sin(q * s * .7 + k), 1)
def go(t, dur=.8, dx=0, dy=0, r=0, z=1., arc=0.):  # from its place to another, softly
    t = tm(t)
    def mv(q): u = float(ease((q - t) / dur)); return dx * u, dy * u - arc * math.sin(math.pi * u), r * u, 1 + (z - 1) * u
    return mv
def come(t, dur=.8, dx=0, dy=0, r=0, z=1., arc=0.):  # from another place to its own
    t = tm(t)
    def mv(q): u = 1 - float(ease((q - t) / dur)); return dx * u, dy * u - arc * math.sin(math.pi * u), r * u, 1 + (z - 1) * u
    return mv
def grow(t, dur=.5): t = tm(t); return lambda q: (0, 0, 0, max(.001, float(ease((q - t) / dur))))
def tremble(t, dur, a=5): t = tm(t); return lambda q: (a * math.sin(q * 43), a * .7 * math.sin(q * 37 + 1), .3 * a * math.sin(q * 31), 1) if t < q < t + dur else (0, 0, 0, 1)
def topple(t, w, h, deg=66, dur=.45):  # a standing piece falls to the right over its lower corner
    t = tm(t)
    def mv(q): u = min(1., max(0., (q - t) / dur)); a = math.radians(deg * u * u); return w / 2 + (-w / 2 * math.cos(a) + h / 2 * math.sin(a)), h / 2 + (-w / 2 * math.sin(a) - h / 2 * math.cos(a)), ROT * math.degrees(a), 1
    return mv
def both(*m):
    def mv(q):
        o = [0, 0, 0, 1]
        for g in m: a = g(q); o = [o[0] + a[0], o[1] + a[1], o[2] + a[2], o[3] * a[3]]
        return tuple(o)
    return mv
# ---- the marker: lines drawn on the table, seen only with their own picture
class Ink(Pen):
    def __init__(s, pts, t, dur, col, w, until): c = XS[f.k] - 540; super().__init__([(x + c, y) for x, y in pts], t, dur, C(col), w); s.x, s.until = c + 540, until
def _pen(fr, s, t, cam):
    if t < s.t or t > s.until or abs(cam[0] - s.x) > 900: return
    a = float(np.clip((s.until - t) / .18, 0, 1)); b = fr.copy() if a < 1 else None; _pen0(fr, s, t, cam)
    if b is not None: fr[:] = b * (1 - a) + fr * a
_pen0, F.pen = F.pen, _pen
def draw(pts, t, dur=.5, col='CLAY', w=15, until=None): t = tm(t); F.P.append(Ink(pts, t, dur, col, w, tm(until) if until is not None else 1e9))
def ring(x, y, rx, ry, t, dur=.55, col='CLAY', w=14, until=None): draw(loop(x, y, rx, ry), t, dur, col, w, until)
def cross(x, y, r, t, col='CLAY', w=20, until=None): draw([(x - r, y - r), (x - r * .1, y - r * .05), (x + r, y + r)], t, .2, col, w, until); draw([(x + r, y - r), (x + r * .1, y - r * .06), (x - r, y + r)], (tm(t) - f.start[f.k]) + .22, .2, col, w, until)
def pointer(x0, y0, x1, y1, t, bend=40, dur=.5, col='CLAY', w=14, until=None):
    a = math.atan2(y1 - y0, x1 - x0); mx, my = (x0 + x1) / 2 - bend * math.sin(a), (y0 + y1) / 2 + bend * math.cos(a); e = math.atan2(y1 - my, x1 - mx); draw([(x0, y0), (mx, my), (x1, y1)], t, dur, col, w, until); L_ = 52; t2 = tm(t) - f.start[f.k] + dur
    draw([(x1 + L_ * math.cos(e + 2.5), y1 + L_ * math.sin(e + 2.5)), (x1 + 2, y1 + 1), (x1 + L_ * math.cos(e - 2.5), y1 + L_ * math.sin(e - 2.5))], t2, .18, col, w, until)
# ---- places
def heaven(top='#9CC3CC', bot='#F3E3C0', w=1010, h=1500, y=860, r=None, d=-.10, t=None, how='drop'): return P(_sky(w, h, C(top), C(bot), '#000000'), 540, y, t, (1, -1)[f.k % 2] if r is None else r, d=d, lift=1.4, how=how)
def stars(n=26, y0=130, y1=700, seed=4, col='#F6E3A8', d=-.08, t=None, step=.04, x0=90, x1=990): q = np.random.default_rng(seed); return [P(disc(int(q.integers(5, 11)), C(col), 1), q.uniform(x0, x1), q.uniform(y0, y1), None if t is None else tm(t) - f.start[f.k] + step * i, d=d, lift=.3) for i in range(n)]
def ground(col='SAND', y=1200, h=700, d=-.05, w=1090, r=0): return P(torn(w, h, C(col), 1.2, 10), 540, y + h / 2, r=r, d=d, lift=1.2)
def hills(y=1180, cols=('#CFA468', '#BE9156'), h=210, seed=3): return [P(hill(620 + 40 * i, h + 90 + 30 * i, C(c), seed + 5 * i), (240, 860, 560)[i % 3], y - h / 2 + 30, d=-.06, lift=1) for i, c in enumerate(cols)]
def wood(col='#B07C4C', w=1070, h=1600, d=-.08):  # a table seen from above
    q = np.random.default_rng(8); it = [(f'r 0 0 {w} {h}', col)]; b = np.array(C(col))
    for i in range(5): x = w * (i + 1) / 5; it.append((f'M{x:.0f} 0L{x:.0f} {h}', tuple(b * .74), 5))
    for i in range(46): x, y, l = q.uniform(20, w - 20), q.uniform(0, h - 200), q.uniform(120, 520); it.append((f'M{x:.0f} {y:.0f}q{q.uniform(-9, 9):.0f} {l / 2:.0f} {q.uniform(-4, 4):.0f} {l:.0f}', tuple(b * q.uniform(.84, 1.08)), 3))
    return P(art(w, h, *it, lip=0, shade=0), 540, 870, d=d, lift=1.4)
def room(wall='#E7C58E', floor='#A8653A', y=1300): P(torn(1070, 1560, C(wall), 1.4, 12), 540, 870, d=-.10, r=-.6, lift=1.4); P(torn(1110, 1730 - y, C(floor), .8, 8), 540, (y + 1730) / 2, d=-.05, lift=1.2)
def last(col='SAGE', top='GOLD', bot='CLAY'):  # the end of every film of the series: what would you ask? noorcodex.com
    f.k = len(f.shots); f.moments.append(round(f.T['end'] - .3, 2)); t = f.T['on']['end']; add(torn(900, 1240, C(col), 1.4, 12), 540, 830, -3, d=-.10); add(torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); add(words('What would', 128, top), 420, 470, -4, d=.08, t=t, lift=2); add(words('you ask?', 176, bot), 600, 650, 2, d=.11, t=t + .45, lift=2.6)
    im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); add(im, 540, 1080, 0, t=t + .8, how='drop', lift=.02); add(V_ink('noorcodex.com', 50, SAGE), 540, 1262, 0, t=t + 1.1, how='', lift=0)
def page(y=1010, h=1010, size=118, gap=165, esz=44):  # the verse of this scene, alone on a clean sheet, each line with the reciter
    b = next(b for b in f.shots[f.k] if b in f.verse); v = f.verse[b]; q0, q1 = f.talk.quiet[b]; top = y - h / 2; n = len(v['ar']); m = len(v['en'])
    if f.heads: gone(np.float64(q0 - .3), *f.heads); f.heads = []
    add(torn(940, h, WHITE, .8, 10), 540, y, -.6, t=q0 - .3, how='down', lift=2.4, z=9900); space = h - 130 - 62 * m; gap = min(gap, space / max(1, n)); y0 = top + 60 + (space - gap * n) / 2 + gap / 2; size = int(min(size, gap * .74, *(118 * 840 / quran(a, 118).shape[1] for a in v['ar'])))
    for _ in range(40):  # the ink of the last line stays clear of the English under it
        im = quran(v['ar'][-1], size); im = quran(v['ar'][-1], int(size * 850 / im.shape[1])) if im.shape[1] > 850 else im; low = np.nonzero(im[..., 3].max(1) > .1)[0][-1] - im.shape[0] / 2
        if y0 + gap * (n - 1) + low < top + h - 82 - 58 * m - .5 * esz - 22: break
        gap *= .975; y0 -= 5; size = int(min(size, gap * .74))
    for i, (s, t) in enumerate(zip(v['ar'], v['t'])):
        im = quran(s, size)
        if im.shape[1] > 850: im = quran(s, int(size * 850 / im.shape[1]))
        add(im, 540, y0 + gap * i, -.6, t=q0 + t, how='', lift=0, z=9905 + i)
    for i, s in enumerate(v['en']): add(V_ink(s, esz), 540, top + h - 82 - 58 * (m - i), -.6, t=q0 + .6, how='', lift=0, z=9920 + i)
    add(V_ink(v['ref'], 38, SAGE), 540, top + h - 74, -.6, t=q0 + .6, how='', lift=0, z=9930); f.moments += [round(q0 - .5, 2), round(q1 - .2, 2)]; return q0, q1
def finish(**q):
    last(**q); f.L.sort(key=lambda s: s.z); [setattr(s, 'z', i) for i, s in enumerate(f.L)]; F.L = f.L;  # words lie above things, a verse above everything
    F.P = F.P; a = sys.argv[1:]; sh = f.talk.shots if hasattr(f.talk, 'shots') else None
    for _, _, ar in f.T['say']:  # the Arabic subtitles, never wider than the picture
        p = strip(ar, 52 if len(ar) < 32 else 40, INK, WHITE, (38, 26), .5, ar=True); z = 40
        while p.shape[1] - 52 > 1010 and z > 26: z -= 2; p = strip(ar, z, INK, WHITE, (30, 26), .5, ar=True)
        F.SUB[ar] = p
    if a[0] == 'mix': print(' '.join([f'asked-{f.name}-f{i:02d}__{f.talk.v} {round(x * 1000)}' for i, x in f.talk.st.items()] + [f"verse:{v['part']}:{v['a']}:{v['b']} {round(f.talk.quiet[b][0] * 1000)}" for b, v in f.verse.items()])); return
    if a[0] == 'when':  # when out.jpg 3:bought+.1 click ...: the seconds of the sounds (picture:word, or picture:seconds), and four pictures around each
        from multiprocessing import Pool; ts = []
        for w in a[2::2]: k, q = w.split(':'); f.k = int(k); ts.append(tm(float(q) if re.fullmatch(r'[\d.]+', q) else q))
        with Pool(4) as p: fr = p.map(_shot, [min(max(0., t + d), f.T['end'] - .1) for t in ts for d in (-.25, .1, .45, 1.)])
        cv2.imwrite(a[1], np.hstack(fr)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); near = [min((abs(t - x), t - x) for x in f.talk.st.values())[1] for t in ts]; hush = [any(q0 - .3 < t < q1 + .3 for q0, q1 in f.talk.quiet.values()) for t in ts]
        print(f.name, *(f'{t:.2f} {n}' + ('!first-word' if -.12 < d < .40 else '') + ('!recitation' if h else '') for t, n, d, h in zip(ts, a[3::2], near, hush))); return
    if a[0] == 'cover':  # cover out.jpg <t> "First line|Second line" "Arabic" [y]: the picture at t without its words, then the cover's own words on strips, everything inside the middle 3:4
        t = float(a[2]); f.k = max(i for i, x in enumerate(f.start) if x <= t); no = {id(x) for x in f.strips}; F.L = f.L = [x for x in f.L if id(x) not in no]; F.T['say'] = []; L = a[3].split('|'); y = float(a[5]) if len(a) > 5 else 300; pal = next(c for c in SET[len(f.name) % len(SET):] + SET)
        for i, w in enumerate(L):
            z = 250
            while (p := words(w, z, pal[i % len(pal)], 5000)).shape[1] - 52 > (900, 940, 900)[i % 3] or p.shape[0] - 52 > (330, 270, 230)[min(len(L), 3) - 1]: z -= 6
            hh, ww = p.shape[0] - 52, p.shape[1] - 52; y += hh / 2; add(p, 540 + (-1, 1)[i % 2] * max(0, (940 - ww) / 2), y, (-2.4, 1.8, -1.6)[i % 3], d=.1 + .02 * i, t=t - 5, lift=2.2 + .4 * i, z=90000 + i); y += hh / 2 + 6
        z = 60
        while (p := strip(a[4], z, INK, WHITE, (38, 26), .5, ar=True)).shape[1] - 52 > 900: z -= 2
        add(p, 540, 1590, .5, d=.1, t=t - 5, lift=2, z=91000); cv2.imwrite(a[1], F.frame(t)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93]); print(f.name, 'cover', a[1]); return
    if a[0] in ('sheet', 'still'):
        from multiprocessing import Pool; ts = _thin(sorted({round(t, 1) for t in f.moments if 0 < t < f.T['end']})) if a[0] == 'sheet' else [float(x) for x in a[2:]]
        with Pool(4) as p: fr = p.map(_shot, ts)
        n = min(10, len(fr)) if a[0] == 'sheet' else min(4, len(fr)); fr += [np.zeros_like(fr[0])] * (-len(fr) % n); cv2.imwrite(a[1], np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); print(f.name, 'seconds', f.T['end'], 'pictures at', ts); return
    F.main()
def _thin(q): return [t for i, t in enumerate(q) if i + 1 == len(q) or q[i + 1] - t > .45]
def _shot(t):
    g = cv2.resize(F.frame(t), None, fx=(z := {'sheet': .2, 'when': .15}.get(sys.argv[1], .5)), fy=z, interpolation=cv2.INTER_AREA).copy(); cv2.putText(g, f'{t:.1f}', (6, 14), cv2.FONT_HERSHEY_SIMPLEX, .42, (0, 0, 0), 1, cv2.LINE_AA); return g
