#!/usr/bin/env python3
"""page.py: What Would You Do?, one page of an ink comic that the camera travels over. Every cell of the page is one phone screen; at the end the whole page is seen at once, and the only colour on it is the good deed.
  page.py films/<film>.py <folder of inked panels> <out.mp4> [first last]     page.py ... still <sheet.jpg> <second> ...     page.py ... one <out.jpg> <second>"""
import functools, importlib.util, math, pathlib, subprocess, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent; W, HT, FPS = 1080, 1920, 24; f32 = np.float32
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], f32)
PAPER, INK, SEA, GOLD, TABLE = (hexa(c) for c in ('#F5EDDB', '#23261A', '#2F9AA0', '#EDAD33', '#3A3F1B')); ON = PAPER; rng = np.random.default_rng(6)
ease = lambda a, b, t: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(min(1., max(0., (t - a) / (b - a)))); out = lambda a, b, t: 1 - (1 - min(1., max(0., (t - a) / (b - a)))) ** 4
def cloud(w, h, s): q = max(int(s / 2), 1); a = cv2.GaussianBlur(rng.normal(0, 1, (h // q + 2, w // q + 2)).astype(f32), (0, 0), max(s / q, .6)); a = cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC); return a / a.std()
GRAIN = (1 + .010 * cloud(W, HT, .8) + .008 * cloud(W, HT, 3) + .008 * cloud(W, HT, 90))[..., None]; SHEET = np.clip(PAPER * GRAIN, 0, 255).astype(f32); PRESS = np.clip(.965 + .03 * cloud(W, HT, 1.2), .84, 1)[..., None].astype(f32); ROUGH = cloud(W * 2, HT * 2, 4) * .55 + cloud(W * 2, HT * 2, 14) * .45
STREAK = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (HT, W // 6)).astype(f32), (0, 0), 1.6), (W, HT)); STREAK = STREAK / STREAK.std()
@functools.lru_cache(None)
def fnt(n, s): return ImageFont.truetype(str(H / n), s)
@functools.lru_cache(400)
def word(txt, name, size, ar=False):
    """one word as an ink mask, its edge a little uneven, as lettering by hand is"""
    f = fnt(name, size * 2); kw = dict(direction='rtl', language='ar') if ar else {}; b = f.getbbox(txt, anchor='ls', **kw); p = 24; m = Image.new('L', (b[2] - b[0] + 2 * p, int(size * 3.4))); ImageDraw.Draw(m).text((p - b[0], int(size * 2.2)), txt, font=f, fill=255, anchor='ls', **kw)
    a = np.array(m, f32) / 255; h, w = a.shape; y, x = (int(rng.integers(0, max(1, HT * 2 - h))), int(rng.integers(0, max(1, W * 2 - w)))); d = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5) - cv2.distanceTransform((a <= .5).astype(np.uint8), cv2.DIST_L2, 5)
    a = np.clip(.5 + (d + ROUGH[y:y + h, x:x + w] * (.9 if ar else 1.5) + .2) / 1.6, 0, 1); return cv2.resize(a, (w // 2, h // 2), interpolation=cv2.INTER_AREA), b[2] / 2, p / 2, size * 1.1  # mask, width, left pad, base line
class Cell:
    """one screen of the page: panels with their borders, words, boxes"""
    def __init__(s, img=None): s.C = SHEET.copy() if img is None else img
    def lay(s, m, col, x, y, alpha=1.):
        x, y = int(round(x)), int(round(y)); h, w = m.shape[:2]; a, b, c, d = max(y, 0), min(y + h, HT), max(x, 0), min(x + w, W)
        if a < b and c < d: k = (m[a - y:b - y, c - x:d - x] * alpha)[..., None] * PRESS[a:b, c:d]; s.C[a:b, c:d] = s.C[a:b, c:d] * (1 - k) + col * k
        return s
    def panel(s, art, at, shape, sea=0., faint=0., bloom=None, come=1.):
        """art: red = ink, green = water. shape: the border as points of the cell; sea: how much of the water has its colour"""
        x, y = at; h, w = art.shape[:2]; c = art[..., 2].astype(f32) / 255 * (1 - .78 * faint); g = art[..., 1].astype(f32) / 255; mask, line = border(shape); q = np.s_[y:y + h, x:x + w]
        if come < 1: X0, X1 = min(p[0] for p in shape), max(p[0] for p in shape); v = np.clip((X0 - 60 + (X1 - X0 + 160) * come - np.arange(W)[None] + ROUGH[:HT, :W] * 26 + STREAK * 14) / 6, 0, 1); mask, line = mask * v, line * v  # a panel that is brushed in while its cell is already read
        k = mask[q][..., None]; P = s.C[q]; A = P * 1
        if sea > 0:
            g = np.roll(g, (2, -2), (0, 1)) * sea
            if bloom is not None: X, Y = np.meshgrid(np.arange(w), np.arange(h)); d = np.hypot(X - bloom[0], Y - bloom[1]); g = g * np.clip((bloom[2] - d) / 40, 0, 1)
            A = A * (1 - g[..., None] * .92) + SEA * GRAIN[q] * g[..., None] * .92
        i = c[..., None] * PRESS[q]; A = A * (1 - i) + INK * i; s.C[q] = P * (1 - k) + A * k; L = (line * (1 - .6 * faint))[..., None]; s.C = s.C * (1 - L) + INK * L; return s
    def dark(s, y, x0=44, x1=1036, top=44):
        """brushes the top of a panel black down to y, for the words"""
        y = int(y); q = np.s_[top:y + 160, x0:x1]; h = y + 160 - top; k = np.clip((y - np.arange(top, y + 160)[:, None] + 90 * ROUGH[:h, 200:200 + x1 - x0] * .8 + 26 * STREAK[:h, :x1 - x0]) / 5 + .5, 0, 1)[..., None] * PRESS[q]; s.C[q] = s.C[q] * (1 - k) + INK * k; return s
    def text(s, t, rows, t0, col, size=112, x=W // 2, y=250, lead=1.10, name='Anton.ttf', ar=False, gap=.13, off=None):
        """words arrive one after the other from t0; off: when they leave"""
        go = 1 - ease(off, off + .35, t) if off else 1.; n = 0
        for r, row in enumerate(rows.split('|')):
            ws = [row] if ar else row.split(' '); G = [word(w, 'Lalezar.ttf', int(size * .80), True) if w == 'ﷺ' else word(w, name, size, ar) for w in ws]; SP = [size * (.03 if b in ('.', ':') else .22) for b in ws[1:]] + [0]; tot = sum(g[1] for g in G) + sum(SP); cx = x - tot / 2; cy = y + r * size * lead
            for w, (m, wd, p, base), sp in zip(ws, G, SP):
                k = out(t0 + n * gap, t0 + n * gap + .34, t); n += 1
                if k * go > .004:
                    z = 1 + .20 * (1 - k); q = m if z < 1.003 else cv2.warpAffine(m, np.float32([[z, 0, (1 - z) * m.shape[1] / 2], [0, z, (1 - z) * base * .7]]), (m.shape[1], m.shape[0])); s.lay(q, col, cx - p, cy - base, min(1, k * 1.5) * go)
                cx += wd + sp
        return s
    def label(s, t, txt, art, at, t0, on=0.):
        """a caption box in the corner of a panel; on: it is chosen"""
        k = out(t0, t0 + .4, t)
        if k <= 0: return s
        G = word(txt, 'Anton.ttf', 62); A = word(art, 'Lalezar.ttf', 46, True); w = int(max(G[1], A[1]) + 64); h = 168; x, y = at; box = np.array([[x, y + 4], [x + w * k, y], [x + (w + 6) * k, y + h - 3], [x + 3, y + h]]); m, l = border(tuple(map(tuple, box.astype(int))), 6.5); f = m[..., None] * k; s.C = s.C * (1 - f) + (PAPER * GRAIN * (1 - on) + SEA * GRAIN * on) * f; s.C = s.C * (1 - l[..., None]) + INK * l[..., None]; c = INK * (1 - on) + ON * on; a = max(0, k * 2 - 1); s.lay(G[0], c, x + w / 2 - G[1] / 2 - G[2], y + 84 - G[3], a); s.lay(A[0], c, x + w / 2 - A[1] / 2 - A[2], y + 140 - A[3], a); return s
    def clock(s, t, t0, at, r=74):
        """three seconds, drawn with a brush and worn away again"""
        k = out(t0 - .4, t0, t) * (1 - ease(t0 + 3, t0 + 3.3, t))
        if k <= .01: return s
        x, y = at; n = max(1, 3 - int(max(t - t0, 0))); m = np.zeros((4 * r, 4 * r), np.uint8); cv2.circle(m, (2 * r, 2 * r), int(r * k * 1.06), 255, -1, cv2.LINE_AA); s.lay(m / 255., PAPER, x - 2 * r, y - 2 * r); m = np.zeros((4 * r, 4 * r), np.uint8); left = 360 * (1 - min(max((t - t0) / 3, 0), 1))
        if left > 1: cv2.ellipse(m, (2 * r, 2 * r), (int(r * k), int(r * k)), -90, 0, left, 255, 15, cv2.LINE_AA)
        s.lay(np.clip((cv2.GaussianBlur(m, (0, 0), 1.6) / 255. + .10 * ROUGH[100:100 + 4 * r, 100:100 + 4 * r] - .5) * 3 + .5, 0, 1), INK, x - 2 * r, y - 2 * r); g = word(str(n), 'Anton.ttf', 84); return s.lay(g[0], INK, x - g[1] / 2 - g[2], y + 36 - g[3], k)
@functools.lru_cache(60)
def border(shape, w=9.):
    P = np.array(shape, f32); m = np.zeros((HT * 2, W * 2), np.uint8); q = []
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; n = max(int(np.linalg.norm(b - a) / 60), 2); u = np.linspace(0, 1, n, endpoint=False)[:, None]; q.append(a + (b - a) * u)
    q = np.concatenate(q) + np.random.default_rng(int(P.sum())).normal(0, .7, (sum(map(len, q)), 2)); cv2.fillPoly(m, [np.int32(q * 2 * 8)], 255, cv2.LINE_AA, 3); d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); f = lambda a: cv2.resize(a.astype(f32), (W, HT), interpolation=cv2.INTER_AREA)
    o = cv2.distanceTransform((m <= 127).astype(np.uint8), cv2.DIST_L2, 5); e = d - o; return f(np.clip(e + .5, 0, 1)), f(np.clip((w / 2 * 2 + ROUGH * 1.3 - np.abs(e + w)) / 1.5 + .5, 0, 1))
def load(p): m = importlib.util.module_from_spec(q := importlib.util.spec_from_file_location('film', p)); q.loader.exec_module(m); return m
class Film:
    def __init__(s, m, d): s.m, s.d, s.keep = m, Path(d), {}; s.n = {}
    def art(s, name, t):
        n = s.n.setdefault(name, len(list(s.d.glob(f'{name}-*.png')))); i = min(max(int(t * 12 / getattr(s.m, 'STEPS', {}).get(name, 1) + 1e-6), 0), n - 1); return s._art(name, i)
    @functools.lru_cache(12)
    def _art(s, name, i): return cv2.imread(str(s.d / f'{name}-{i:04d}.png'))
    def cell(s, i, t):
        k = (i, round(min(t, s.m.TOTAL if i == s.now else s.m.STILL[i]), 3))
        if k not in s.keep:
            for q in [q for q in s.keep if q[0] == i]: del s.keep[q]
            s.keep[k] = np.clip(s.m.CELLS[i](s, Cell(), k[1]).C, 0, 255).astype(np.uint8)
        return s.keep[k]
    def look(s, t):
        """where the camera is: (x, y) of the page in the middle of the frame, how large the page is drawn, and where on the frame"""
        T = s.m.TURN; P = [((c % 3 + .5) * W, (c // 3 + .5) * HT) for c in s.m.PATH]; x, y = P[0]
        for a, (u, v), (p, q) in zip(s.m.AT[1:], P[:-1], P[1:]):
            k = ease(a - T / 2, a + T / 2, t); x += (p - u) * k; y += (q - v) * k
        z = ease(s.m.BACK, s.m.BACK + s.m.HOME, t); k = math.exp(math.log(s.m.SMALL) * z); f = (1 / k - 1) / (1 / s.m.SMALL - 1); x += (1.5 * W - x) * f; y += (1.5 * HT - y) * f; return x, y, k, W / 2, HT / 2 + (s.m.REST - HT / 2) * f
    def frame(s, t):
        p, q = s.look(t), s.look(t + .55 / FPS); far = max(abs(p[0] - q[0]) * p[2], abs(p[1] - q[1]) * p[2], abs(p[2] - q[2]) / p[2] * HT); A = [s.look(t + d) for d in np.linspace(0, .55 / FPS, int(min(max(far / 4, 1), 40)))]; O = np.zeros((HT, W, 3), f32); s.now = max([c for c, a in zip(s.m.PATH, s.m.AT) if t >= a - s.m.TURN], key=s.m.PATH.index); C = {}
        for x, y, k, cx, cy in A:
            if k < .999: o = TOP.copy(); p = [int(round(v)) for v in (cx + (0 - x) * k, cy + (0 - y) * k, 3 * W * k, 3 * HT * k)]; o = shade(o, p)
            else: o = np.zeros((HT, W, 3), np.uint8)
            for c in range(9):
                X, Y = cx + (c % 3 * W - x) * k, cy + (c // 3 * HT - y) * k
                if X >= W or Y >= HT or X + W * k <= 0 or Y + HT * k <= 0: continue
                if c not in C: C[c] = s.cell(c, t)
                a, b, e, d = round(X), round(Y), round(X + W * k), round(Y + HT * k); im = C[c] if (e - a, d - b) == (W, HT) else cv2.resize(C[c], (e - a, d - b), interpolation=cv2.INTER_AREA); u0, u1, v0, v1 = max(a, 0), min(e, W), max(b, 0), min(d, HT); o[v0:v1, u0:u1] = im[v0 - b:v1 - b, u0 - a:u1 - a]
            O += o
        O /= len(A); E = getattr(s.m, 'END', None); return np.clip(E(s, Cell(O), t).C if E and t > s.m.BACK else O, 0, 255).astype(np.uint8)
TOP = np.clip(TABLE * (1 + .035 * cloud(W, HT, 1) + .03 * cloud(W, HT, 5))[..., None] * (1.12 - .55 * np.hypot(*np.meshgrid(np.linspace(-.6, .6, W), np.linspace(-.75, .6, HT))) ** 2)[..., None], 0, 255).astype(np.uint8)
def shade(o, p):
    x, y, w, h = p; m = np.zeros((HT // 4, W // 4), f32); cv2.rectangle(m, ((x + 10) // 4, (y + 26) // 4), ((x + w + 14) // 4, (y + h + 30) // 4), 1, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 7), (W, HT))[..., None]; return (o * (1 - .55 * m)).astype(np.uint8)
def write(F, out, i0, i1):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HT}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(F.frame(clock(i / FPS)).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__ == '__main__':
    m = load(sys.argv[1]); F = Film(m, sys.argv[2]); a = sys.argv[3:]
    if a[0] == 'still':
        im = [cv2.resize(F.frame(float(t)), (432, 768), interpolation=cv2.INTER_AREA) for t in a[2:]]; n = min(6, len(im)); im += [np.zeros_like(im[0])] * (-len(im) % n); Image.fromarray(np.vstack([np.hstack(im[i:i + n]) for i in range(0, len(im), n)])).save(a[1], quality=90)
    elif a[0] == 'one': Image.fromarray(F.frame(float(a[2]))).save(a[1], quality=93)
    else: write(F, a[0], *((int(x) for x in a[1:3]) if len(a) > 2 else (0, round(m.TOTAL * FPS))))
