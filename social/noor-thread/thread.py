"""The Thread: a story sewn stitch by stitch on linen. thread.py <film.py> <out.mp4> [first frame] [last frame] | thread.py <film.py> still <out.jpg> <sec>... | thread.py <film.py> sheet <out.jpg> [sec ...] | thread.py <film.py> whole <out.jpg> | thread.py <film.py> frames
The film file (films/<name>.py) lays the work on one big cloth: things (shapes filled with thread, roads, letters) with the time they are sewn, and the camera's way over them.
Every stitch is a real little thread: round, twisted, with silk's shine along it, a shadow on the cloth and on its neighbours. A stitch once sewn stays; the light belongs to the room.
Films with a narrator take their times from Talk (script file and takes). Stitches can be pulled out again (unpick), pieces of cloth can move before they lie still (piece, move), and a needle can lead the thread (lead)."""
import re, sys, subprocess, pathlib, importlib.util, numpy as np, cv2; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; FPS = 30; W, Hh = 1080, 1920; f32 = np.float32; rng = np.random.default_rng(4); cv2.setNumThreads(2)
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); hexa = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], f32)
go = lambda x: float(np.clip(ease(x), 0, 1))  # one soft start and stop
LIGHT = np.array([-.46, -.58, .67], f32); LIGHT /= np.linalg.norm(LIGHT); HALF = LIGHT + [0, 0, 1]; HALF = (HALF / np.linalg.norm(HALF)).astype(f32); FIB = cv2.GaussianBlur(rng.standard_normal((512, 64)).astype(f32), (0, 0), sigmaX=.6, sigmaY=9); FIB /= FIB.std()

def cloth(w, h, col, weave='linen'):
    """plain linen: threads over and under each other, none quite like the next (gauze and hemp are the same weave, thinner or coarser)"""
    if weave not in ('linen', 'hemp', 'gauze'): return other(w, h, col, weave)
    p = {'linen': 7., 'hemp': 11., 'gauze': 9.}[weave]; y, x = np.mgrid[0:h, 0:w].astype(f32); wob = lambda n, m, s: cv2.resize(cv2.GaussianBlur(rng.standard_normal((n, m)).astype(f32), (0, 0), s), (w, h), interpolation=cv2.INTER_LINEAR); a = wob(h // 40, w // 40, 2); a = a / a.std() * 2.2; X, Y = (x + a) / p, (y - a * .8) / p; i, j = np.floor(X), np.floor(Y); u, v = X - i - .5, Y - j - .5; over = ((i + j) % 2 == 0)
    nw, nh = int(w / p) + 8, int(h / p) + 8; tw, th = rng.normal(0, 1, nw).astype(f32), rng.normal(0, 1, nh).astype(f32); tv = cv2.GaussianBlur(rng.standard_normal((nh, nw)).astype(f32), (0, 0), sigmaX=.4, sigmaY=5); tz = cv2.GaussianBlur(rng.standard_normal((nh, nw)).astype(f32), (0, 0), sigmaX=5, sigmaY=.4); tv /= tv.std(); tz /= tz.std(); I, J = np.clip(i, 0, nw - 1).astype(int), np.clip(j, 0, nh - 1).astype(int)
    k = np.where(over, u, v); l = np.where(over, v, u); hgt = np.sqrt(np.clip(1 - (k / (.56 if weave == 'linen' else .47 if weave == 'hemp' else .40)) ** 2, 0, 1)) * (.55 + .45 * np.cos(np.pi * l)); nx = np.where(over, k * 1.5, np.sin(np.pi * l) * .55); ny = np.where(over, np.sin(np.pi * l) * .55, k * 1.5); tone = np.where(over, .030 * tw[I] + .045 * tv[J, I], .030 * th[J] + .045 * tz[J, I])
    d = (nx * LIGHT[0] + ny * LIGHT[1]) * .42 + LIGHT[2]; s = (.50 + .62 * d) * (.80 + .20 * hgt) * (1 + tone); big = wob(h // 160, w // 160, 1.6); s *= 1 + .018 * big / big.std(); return np.clip(hexa(col) * s[..., None], 0, 255).astype(np.uint8)

def other(w, h, col, weave):
    """silk (fine, with soft folds), wool (felted, short hairs), flannel (wool, smoother), twill (diagonal ribs), felt (for patches), aida (little squares with holes, for cross stitch)"""
    y, x = np.mgrid[0:h, 0:w].astype(f32); n = lambda a, b, g=1.: (lambda q: cv2.resize(q / q.std(), (w, h), interpolation=cv2.INTER_CUBIC))(cv2.GaussianBlur(rng.standard_normal((max(8, int(h / g)), max(8, int(w / g)))).astype(f32), (0, 0), sigmaX=a, sigmaY=b)); big = n(2.2, 2.2, 90)
    if weave == 'silk': s = .93 + .026 * n(.6, 14) + .020 * n(12, .6) + .035 * np.sin((x * .8 + y * .33) / 210 + .5 * n(2, 2, 160)) + .012 * big
    elif weave == 'twill': a = n(2, 2, 40) * 1.6; d = (x + y * 1.0 + a) / 8.; k = d - np.floor(d) - .5; cr = (x - y + a) / 13.; s = .70 + .34 * np.sqrt(np.clip(1 - (k / .5) ** 2, 0, 1)) - .20 * k + .035 * np.sin(cr * 6.283) + .05 * n(.5, 5) + .035 * n(9, .6) + .02 * big
    elif weave == 'aida': u, v = x % 14 - 7, y % 14 - 7; hole = np.exp(-((np.abs(np.abs(u) - 7)) ** 2 + (np.abs(np.abs(v) - 7)) ** 2) / 5.); rib = .035 * np.where(((x // 14 + y // 14) % 2) == 0, np.cos(u * 1.8), np.cos(v * 1.8)); s = .93 + rib - .46 * hole + .02 * n(.6, .6) + .014 * big
    else: k = {'wool': 1., 'flannel': .42}.get(weave, .75); s = .88 + k * (.050 * n(.7, 1.9) + .045 * n(2.6, 1.0) + .040 * n(4, 4, 2) + .018 * n(1.2, 1.2, 14)) + .016 * big + (.022 * np.sin((x + y + 3 * n(3, 3, 12)) * .62) if weave in ('wool', 'flannel') else 0)
    return np.clip(hexa(col) * s[..., None], 0, 255).astype(np.uint8)

M = 700  # table to see around the cloth
COVER = ''
class Work:
    def __init__(s, w, h, col='#e6dac0', weave='linen', table='wood_table_worn', tint=(.62, .50, .40), pencil='#546c9e', fringe=None, pen=.34): s.w, s.h, s.col, s.items, s.marks, s.weave, s.table, s.tint, s.pencil, s.fringe = w, h, col, [], [], weave, table, tint, pencil, fringe; s.C = None; s.soft = False; s.todo, s.live, s.saved, s.bare = [], [], None, None; s.pen, s.lamps, s.dim = pen, [], lambda t: 1.
    # ---- what can be sewn: every function gives stitches (x0 y0 x1 y1 width r g b lift) in the order of the hand
    def add(s, st, t0, t1): s.items.append((t0, max(t1, t0 + .01), np.array(st, f32).reshape(-1, 9), s.soft))
    def row(s, pts, col, t0, t1, L=26, gap=8, w=8., jit=1.2):
        """a running or a stem stitch along a line; gap below 0 makes the stitches overlap like a rope"""
        P = curve(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; at = lambda q: np.array([np.interp(q, d, P[:, 0]), np.interp(q, d, P[:, 1])]); q, out = 0., []; c = hexa(col)
        while q < d[-1] - 4: a, b = at(q), at(min(q + L * rng.uniform(.9, 1.1), d[-1])); n = np.array([-(b - a)[1], (b - a)[0]]); n = n / (np.linalg.norm(n) + 1e-6); o = w * .28 if gap < 0 else 0; out.append([*(a - n * o + rng.normal(0, jit * .4, 2)), *(b + n * o + rng.normal(0, jit * .4, 2)), w * rng.uniform(.94, 1.05), *(c * rng.uniform(.95, 1.04)), 1.]); q += L + gap
        s.add(out, t0, t1); s.marks += [np.array([o[:2], o[2:4]]) for o in out] if gap > 0 else [P]
    def fill(s, m, at, col, t0, t1, ang=0., w=6., most=64, by='line', edge=True, lift=1.3, blend=None):
        """satin over a shape (m: mask, at: its corner on the cloth); long rows are laid like bricks; by 'right' or 'left' the sewing travels across, for words"""
        T = np.array([np.cos(ang), np.sin(ang)]); N = np.array([-T[1], T[0]]); hh, ww = m.shape; co = np.array([[0, 0], [ww, 0], [0, hh], [ww, hh]], float); lo, hi = (co @ N).min(), (co @ N).max(); a0, a1 = (co @ T).min(), (co @ T).max(); out = []; c = hexa(col); c2 = hexa(blend) if blend else c; sp = w * .80; z = np.arange(a0, a1, 1.); odd = 0
        for k in np.arange(lo + sp / 2, hi, sp):
            P = k * N + z[:, None] * T; xi, yi = np.round(P[:, 0]).astype(int), np.round(P[:, 1]).astype(int); ok = (xi >= 0) & (yi >= 0) & (xi < ww) & (yi < hh); v = np.zeros(len(z), bool); v[ok] = m[yi[ok], xi[ok]] > 127; e = np.flatnonzero(np.diff(np.r_[0, v.astype(int), 0])); odd += 1
            for a, b in zip(e[::2], e[1::2]):
                if b - a < 3: continue
                cuts = [a] + ([] if b - a <= most * 1.25 else [q for q in np.arange(a + most * (.35 + .27 * (odd % 3)), b - 8, most)]) + [b]
                for p, q in zip(cuts, cuts[1:]):
                    A, B = P[int(p)], P[min(int(q), len(P) - 1)]; g = np.clip((A[1] + B[1]) / 2 / hh, 0, 1); out.append([*(A + at + rng.normal(0, .5, 2)), *(B + at + rng.normal(0, .5, 2)), w * rng.uniform(.95, 1.06), *((c * (1 - g) + c2 * g) * rng.uniform(.95, 1.04)), lift])
        out = np.array(out, f32).reshape(-1, 9)
        if by != 'line' and len(out): x = (out[:, 0] + out[:, 2]) / 2; b = np.floor(x / 34); out = out[np.lexsort((out[:, 1], b if by == 'right' else -b))]
        s.add(out, t0, t1)
        s.marks += [q[:, 0].astype(float) + at for q in cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]]
        if edge:
            E = []
            for q in cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
                q = q[:, 0].astype(float)
                if len(q) < 24: continue
                L = 11 if by != 'line' else 16; n = max(4, len(q) // L); I = (np.arange(n + 1) * len(q) / n).astype(int) % len(q); q = cv2.blur(q.astype(f32)[None], (5, 1))[0]
                for a, b in zip(I, I[1:]): E.append([*(q[a] + at), *(q[b] + at), w * .82, *(c * .93), 1.])
            E = np.array(E, f32).reshape(-1, 9)
            if by != 'line' and len(E): b = np.floor(E[:, 0] / 34); E = E[np.argsort(b if by == 'right' else -b, kind='stable')]
            if len(E): s.add(E, t0 + (.08 if by != 'line' else .55) * (t1 - t0), t1 + .12)
    def text(s, txt, xy, size, col, t0, t1, ar=False, font=None, w=4.6, anchor='m'):
        f = ImageFont.truetype(str(H / (font or ('../noor-story/Amiri-Bold.ttf' if ar else 'Fraunces.ttf'))), size)
        if not ar and not font: f.set_variation_by_axes([{b'Weight': 640, b'Optical Size': 40, b'Softness': 60, b'Wonky': 0}.get(a['name'], a['default']) for a in f.get_variation_axes()])
        kw = dict(direction='rtl', language='ar') if ar else {}; L = txt.split('|'); n = sum(len(l) for l in L); t = t0; y = xy[1]
        for l in L:
            b = f.getbbox(l, anchor='ls', **kw); im = Image.new('L', (b[2] - b[0] + 20, b[3] - b[1] + 20)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), l, font=f, fill=255, anchor='ls', **kw); m = np.array(im); x = xy[0] - {'m': m.shape[1] / 2, 'l': 10, 'r': m.shape[1] - 10}[anchor]; e = t + (t1 - t0) * len(l) / n; s.fill(m, (x, y + b[1] - 10), col, t, e, ang=.16 if not ar else -.12, w=w if not ar else w * .84, most=40, by='left' if ar else 'right', lift=1.1); t = e; y += size * (1.12 if not ar else 1.45)
    # ---- the needle's work
    def begin(s):
        """the linen on an old table, its edge frayed, the whole drawing already on it in blue pencil, as every embroiderer does"""
        c = cloth(s.w, s.h, s.col, s.weave); pen = np.zeros((s.h, s.w), np.uint8)
        for P in s.marks: cv2.polylines(pen, [np.int32(np.round(P * 8))], False, 255, 2, cv2.LINE_AA, 3)
        g = s.pen * (.72 + .28 * np.clip(FIB[:512, :64].repeat(s.h // 512 + 1, 0)[:s.h].repeat(s.w // 64 + 1, 1)[:, :s.w], -1, 1)) * (cv2.GaussianBlur(pen, (0, 0), .7) / 255.); c = (c * (1 - g[..., None]) + hexa(s.pencil) * g[..., None]).clip(0, 255).astype(np.uint8)
        t = np.array(Image.open(H / f'../noor-3d/assets/{s.table}/diff.jpg').convert('RGB')); k = 1500 / t.shape[0]; t = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); ww, hh = s.w + 2 * M, s.h + 2 * M; s.C = np.tile(t, (hh // t.shape[0] + 1, ww // t.shape[1] + 1, 1))[:hh, :ww]; s.C = (s.C * np.array(s.tint, f32)).astype(np.uint8)
        sh = np.zeros((hh // 4, ww // 4), f32); sh[(M + 16) // 4:(M + s.h + 26) // 4, (M + 10) // 4:(M + s.w + 18) // 4] = 1; sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 6), (ww, hh)); s.C = (s.C * (1 - .62 * sh[..., None])).astype(np.uint8); s.C[M:M + s.h, M:M + s.w] = c; s.w, s.h = ww, hh; q = hexa(s.fringe or s.col); r = np.random.default_rng(9)
        for i in range(0, ww - 2 * M, 7): [s.one([M + i + r.normal(0, 1), y, M + i + r.normal(0, 4), y + d * r.uniform(16, 34), 5.4, *(q * r.uniform(.86, .98)), 1.]) for y, d in ((M + 1, -1), (hh - M - 1, 1))]
        for i in range(0, hh - 2 * M, 7): [s.one([x, M + i + r.normal(0, 1), x + d * r.uniform(16, 34), M + i + r.normal(0, 4), 5.4, *(q * r.uniform(.86, .98)), 1.]) for x, d in ((M + 1, -1), (ww - M - 1, 1))]
        z = np.linspace(0, 1, 201); a = [np.c_[np.interp(np.linspace(0, 1, len(q), endpoint=False), z * z * (3 - 2 * z), z) * (t1 - t0) + t0 if soft else np.linspace(t0, t1, len(q), endpoint=False), q] for t0, t1, q, soft in s.items if len(q)]; s.S = np.vstack(a); s.S = s.S[np.argsort(s.S[:, 0], kind='stable')]; s.n = 0; s.S[:, 1:5] += M; s.todo.sort(key=lambda e: e[0]); s.k = 0
        if (s.S[:, 5] < 0).any() or s.todo: s.bare = s.C.copy()
        print(len(s.S), 'stitches', flush=True); return s
    def upto(s, t):
        while True:
            e = s.todo[s.k][0] if s.k < len(s.todo) else 1e9
            while s.n < len(s.S) and s.S[s.n, 0] <= min(t, e): s.one(s.S[s.n, 1:]); s.n += 1
            if e > t: return
            s.todo[s.k][1](); s.k += 1
    def one(s, q):
        x0, y0, x1, y1, w, r, g, b, lift = q; L = float(np.hypot(x1 - x0, y1 - y0))
        if w < 0: return s.out(q)
        if lift < 0: return s.bead(q)
        if L < 1.5: return
        pad = int(w + 7); ax, bx, ay, by = int(max(0, min(x0, x1) - pad)), int(min(s.w, max(x0, x1) + pad)), int(max(0, min(y0, y1) - pad)), int(min(s.h, max(y0, y1) + pad))
        if ax >= bx or ay >= by: return
        y, x = np.mgrid[ay:by, ax:bx].astype(f32); tx, ty = (x1 - x0) / L, (y1 - y0) / L; dx, dy = x - x0, y - y0; u = dx * tx + dy * ty; v = -dx * ty + dy * tx; k = np.clip(np.minimum(u, L - u) / (w * .9), 0, 1); hw = w / 2 * (.62 + .38 * np.sqrt(k)); C = s.C[ay:by, ax:bx].astype(f32)
        us, vs = (dx - 1.6 * lift) * tx + (dy - 2.5 * lift) * ty, -(dx - 1.6 * lift) * ty + (dy - 2.5 * lift) * tx; dist = np.maximum(np.abs(vs) - w / 2, np.maximum(-us, us - L)); C *= 1 - .40 * np.clip(1 - dist / 4.2, 0, 1)[..., None] ** 1.6
        a = np.clip(hw - np.abs(v) + .5, 0, 1) * np.clip(np.minimum(u, L - u) + 1, 0, 1); n = np.clip(v / hw, -1, 1); nz = np.sqrt(1 - n * n * .96); sl = np.cos(np.pi * np.clip(u / L, 0, 1)) * min(.5, 1.6 * w / L + .12); cz = np.sqrt(1 / (1 + sl * sl)); N0, N1, N2 = -ty * n - tx * sl * nz, tx * n - ty * sl * nz, nz
        q_ = np.sqrt(N0 ** 2 + N1 ** 2 + N2 ** 2); di = np.clip((N0 * LIGHT[0] + N1 * LIGHT[1] + N2 * LIGHT[2]) / q_, 0, 1); th = (tx * HALF[0] + ty * HALF[1] + sl * HALF[2]) * cz; sp = np.clip(1 - th * th, 0, 1) ** 22 * nz ** 1.5; ply = np.sin(6.283 * (u / (w * 1.25) + .42 * n)); fi = FIB[(np.abs(u).astype(int) + int(x0 * 7)) % 512, (np.clip(v + 32, 0, 63)).astype(int)]
        sh = .34 + .80 * di + .055 * ply * nz + .035 * fi; col = np.array([r, g, b], f32) * sh[..., None] + (sp * (30 + 26 * (.5 + .5 * ply)))[..., None] * (np.array([r, g, b], f32) / 255 * .6 + .4) * 1.5; a = a[..., None]; s.C[ay:by, ax:bx] = np.clip(C * (1 - a) + col * a, 0, 255)

    # ---- more stitches
    def chain(s, pts, col, t0, t1, L=26, w=5., fat=.30):
        """chain stitch: loop caught in loop"""
        P = curve(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; at = lambda q: np.array([np.interp(q, d, P[:, 0]), np.interp(q, d, P[:, 1])]); c = hexa(col); out = []
        for q in np.arange(0, d[-1] - L * .6, L * .80):
            a, b = at(q), at(min(q + L, d[-1])); e = (b - a) / (np.linalg.norm(b - a) + 1e-6); n = np.array([-e[1], e[0]]); r = c * rng.uniform(.94, 1.05)
            for k in (-1, 1): m, o = a + e * L * .42 + n * k * L * fat, a + e * L * .80 + n * k * L * fat * .72; out += [[*a, *m, w, *r, 1.2], [*m, *o, w, *r, 1.3], [*o, *(b + e), w, *r, 1.2]]
        s.add(out, t0, t1); s.marks.append(P)
    def couch(s, pts, col, tie, t0, t1, w=9., n=2, every=34):
        """gold laid on the cloth and held down by small stitches of another colour"""
        P = curve(pts); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-6; N = np.stack([-T[:, 1], T[:, 0]], 1); [s.row((P + N * (i - (n - 1) / 2) * w * .86)[::6], col, t0, t1, 46, -7, w, .4) for i in range(n)]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; h = n * w * .5 + 1.5; I = np.searchsorted(d, np.arange(every / 2, d[-1], every)); I = I[I < len(P)]; s.add([[*(P[i] - N[i] * h - T[i] * 2), *(P[i] + N[i] * h + T[i] * 2), w * .5, *(hexa(tie) * rng.uniform(.95, 1.05)), 2.2] for i in I], t0 + .05, t1 + .05)
    def cross(s, m, at, col, t0, t1, g=14, w=5., by='row', pick=None):
        """cross stitch over a shape, on a grid; pick(x, y) may give each cross its own colour"""
        hh, ww = m.shape; X, Y = np.meshgrid(np.arange(g // 2, ww, g), np.arange(g // 2, hh, g)); ok = m[Y, X] > 127; q = np.stack([X[ok], Y[ok]], 1).astype(float); q = q[np.argsort(q[:, 0], kind='stable')] if by == 'right' else q; o = g * .43; out = []
        for x, y in q: c = hexa(pick(x, y) if pick else col) * rng.uniform(.93, 1.05); out += [[at[0] + x - o, at[1] + y + o, at[0] + x + o, at[1] + y - o, w, *c, .8], [at[0] + x - o, at[1] + y - o, at[0] + x + o, at[1] + y + o, w, *(c * 1.03), 1.3]]
        s.add(out, t0, t1)
    def knots(s, P, col, t0, t1, w=13., kind='knot', jit=.6):
        """French knots; or kind='pearl', small round beads"""
        C = [col] * len(P) if isinstance(col, str) else col; s.add([[x + rng.normal(0, jit), y + rng.normal(0, jit), 0, 0, w * rng.uniform(.93, 1.07), *(hexa(c) * rng.uniform(.95, 1.04)), -1. if kind == 'knot' else -2.] for (x, y), c in zip(P, C)], t0, t1)
    def seeds(s, m, at, col, t0, t1, n, L=13, w=4.6, ang=None):
        """seeding: short stitches thrown over a shape"""
        Y, X = np.nonzero(m > 127); I = rng.permutation(len(X))[:n]; s.add([[at[0] + X[i] - np.cos(a) * L / 2, at[1] + Y[i] - np.sin(a) * L / 2, at[0] + X[i] + np.cos(a) * L / 2, at[1] + Y[i] + np.sin(a) * L / 2, w, *(hexa(col) * rng.uniform(.9, 1.07)), 1.] for i in I for a in [rng.uniform(0, 3.14) if ang is None else ang + rng.normal(0, .15)]], t0, t1)
    def zigzag(s, pts, col, t0, t1, amp, step=17, w=7.):
        """a line that trembles; amp may be a function of the way (0..1)"""
        P = curve(pts); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-6; N = np.stack([-T[:, 1], T[:, 0]], 1); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.arange(0, d[-1], step); I = np.clip(np.searchsorted(d, q), 0, len(P) - 1); A = np.array([(amp(k / d[-1]) if callable(amp) else amp) * (1 if j % 2 else -1) * rng.uniform(.7, 1.15) for j, k in enumerate(q)]); Q = P[I] + N[I] * A[:, None]; c = hexa(col); s.add([[*a, *b, w, *(c * rng.uniform(.94, 1.05)), 1.2] for a, b in zip(Q, Q[1:])], t0, t1)
    def hem(s, m, at, col, t0, t1, L=15, step=17, w=5.):
        """blanket stitch around a shape: small teeth into it and a line along its edge"""
        for q in cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]:
            q = q[:, 0].astype(f32)
            if len(q) < 60: continue
            q = cv2.blur(np.vstack([q[-6:], q, q[:6]])[None], (9, 1))[0][6:-6]; n = max(4, len(q) // step); I = (np.arange(n + 1) * len(q) / n).astype(int) % len(q); T = np.roll(q, -4, 0) - np.roll(q, 4, 0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-6; N = np.stack([-T[:, 1], T[:, 0]], 1); k = q[I[1]] + N[I[1]] * 6; ix, iy = np.clip(k.astype(int), 0, [m.shape[1] - 1, m.shape[0] - 1]); N = N if m[iy, ix] > 127 else -N; c = hexa(col); out = []
            for a, b in zip(I, I[1:]): out += [[*(q[a] + at), *(q[a] + N[a] * L * rng.uniform(.9, 1.1) + at), w, *(c * rng.uniform(.95, 1.04)), 1.4], [*(q[a] + at), *(q[b] + at), w, *(c * .96), 1.4]]
            s.add(out, t0, t1)
    def bead(s, q):
        x, y, _, _, w, r, g, b, k = q; R = w / 2; p = int(w + 6); ax, bx, ay, by = int(max(0, x - p)), int(min(s.w, x + p)), int(max(0, y - p)), int(min(s.h, y + p))
        if ax >= bx or ay >= by: return
        Y, X = np.mgrid[ay:by, ax:bx].astype(f32); dx, dy = X - x, Y - y; d = np.hypot(dx, dy); C = s.C[ay:by, ax:bx].astype(f32); C *= 1 - .46 * np.clip(1 - (np.hypot(dx - R * .34, dy - R * .52) - R * .8) / (R * .7 + 1), 0, 1)[..., None] ** 1.5
        nx, ny = dx / R, dy / R; nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)); di = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1); c = np.array([r, g, b], f32)
        if k <= -2: sp = np.clip(nx * HALF[0] + ny * HALF[1] + nz * HALF[2], 0, 1); col = c * (.40 + .62 * di + .16 * (1 - nz))[..., None] + (150 * sp ** 48 + 26 * sp ** 8)[..., None]
        else: ply = .5 + .5 * np.cos(6.283 * d / (w * .30) - np.arctan2(dy, dx)); col = c * (.34 + .70 * di + .20 * (ply - .55) * nz)[..., None] - 14 * np.exp(-(d / (R * .22)) ** 2)[..., None]
        a = np.clip(R - d + .5, 0, 1)[..., None]; s.C[ay:by, ax:bx] = np.clip(C * (1 - a) + col * a, 0, 255)
    # ---- what is taken out again, and what moves
    def lamp(s, x, y, r, f, col='#ffb765', flat=1.): s.lamps.append((x, y, r, flat, hexa(col) / 255, f if callable(f) else lambda t: f))  # warm light falling on the work around x y, as strong as f(t); dim(t) is the light of the room
    def now(s): return len(s.items)
    def unpick(s, a, b, t0, t1, rev=True):
        """pulls out the stitches of the items a to b (from now()), the last one first; the small holes of the needle stay in the cloth"""
        q = np.vstack([i[2] for i in s.items[a:b]]).copy(); q = q[::-1] if rev else q; q[:, 4] = -np.abs(q[:, 4]); s.items.append((t0, t1, q, False))
    def out(s, q):
        x0, y0, x1, y1, w, *_, lift = q; w = -w
        if lift < 0: x1, y1 = x0 + .1, y0 + .1
        p = int(w + 10); ax, bx, ay, by = int(max(0, min(x0, x1) - p)), int(min(s.w, max(x0, x1) + p)), int(max(0, min(y0, y1) - p)), int(min(s.h, max(y0, y1) + p))
        if ax >= bx or ay >= by: return
        y, x = np.mgrid[ay:by, ax:bx].astype(f32); L = float(np.hypot(x1 - x0, y1 - y0)); tx, ty = (x1 - x0) / L, (y1 - y0) / L; b = s.bare[ay:by, ax:bx].astype(f32)
        if lift > 0: b *= 1 - (.5 if L > 17 else .16) * np.maximum(np.exp(-((x - x0) ** 2 + (y - y0) ** 2) / 3.2), np.exp(-((x - x1) ** 2 + (y - y1) ** 2) / 3.2))[..., None]; s.bare[ay:by, ax:bx] = b
        u, v = (x - x0 - 1) * tx + (y - y0 - 1.6) * ty, -(x - x0 - 1) * ty + (y - y0 - 1.6) * tx; m = np.clip(1 - ((np.hypot(u, v) - w * .62 if lift < 0 else np.maximum(np.abs(v) - w / 2, np.maximum(-u, u - L))) - 3) / 3, 0, 1)[..., None]; s.C[ay:by, ax:bx] = s.C[ay:by, ax:bx] * (1 - m) + b * m
    def at(s, t, f): s.todo.append((t, f))
    def move(s, f, t0, t1, stay=True):
        """f(t) draws something with put, strand or needle; between t0 and t1 it is alive, afterwards it stays as it was at t1 (or is gone)"""
        s.live.append((t0, t1, f)); s.at(t1, lambda: f(t1)) if stay else None
    def alive(s, t): s.saved = []; [f(t) for t0, t1, f in s.live if t0 <= t < t1]
    def rest(s):
        for (a, b, c, d), k in reversed(s.saved): s.C[a:b, c:d] = k
        s.saved = None
    def box(s, x0, y0, x1, y1):
        b = int(max(0, y0)), int(min(s.h, y1)), int(max(0, x0)), int(min(s.w, x1))
        if b[0] >= b[1] or b[2] >= b[3]: return None
        if s.saved is not None: s.saved.append((b, s.C[b[0]:b[1], b[2]:b[3]].copy()))
        return b
    def put(s, pc, x, y, k=1., turn=0., lift=1., H3=None, light=1., about=None, squash=(1., 1.), shade=.46):
        """a piece of cloth on the work: its point about (its middle, if not given) at x y; or H3, a full 3x3 way from the piece to the cloth"""
        C, A = pc; h, w = A.shape; o = about or (w / 2, h / 2)
        if H3 is None: c, d = np.cos(turn), np.sin(turn); H3 = np.array([[1, 0, x], [0, 1, y], [0, 0, 1.]]) @ np.array([[c, -d, 0], [d, c, 0], [0, 0, 1]]) @ np.diag([k * squash[0], k * squash[1], 1.]) @ np.array([[1, 0, -o[0]], [0, 1, -o[1]], [0, 0, 1.]])
        H3 = np.array([[1, 0, M], [0, 1, M], [0, 0, 1.]]) @ H3; q = H3 @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1.]]); q = q[:2] / q[2]; p = 12 + 9 * lift; b = s.box(q[0].min() - p, q[1].min() - p, q[0].max() + p, q[1].max() + p)
        if b is None: return
        T = np.array([[1, 0, -b[2]], [0, 1, -b[0]], [0, 0, 1.]]) @ H3; z = (b[3] - b[2], b[1] - b[0]); a = cv2.warpPerspective(A, T, z, flags=cv2.INTER_LINEAR)[..., None]; c = cv2.warpPerspective(C, T, z, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); S = np.array([[1, 0, 2.2 * lift], [0, 1, 3.4 * lift], [0, 0, 1.]]) @ T; sh = cv2.GaussianBlur(cv2.warpPerspective(A, S, z), (0, 0), 1.2 + 1.5 * lift)[..., None]; R = s.C[b[0]:b[1], b[2]:b[3]]; s.C[b[0]:b[1], b[2]:b[3]] = np.clip(R * (1 - shade * sh) * (1 - a) + c * light * a, 0, 255)
    def lift_off(s, m, at, t, under=None):
        """at the time t the sewn work inside a shape comes loose: returns a piece that can move (it is filled in then); under: a piece that was waiting below, else bare cloth"""
        pc = [np.zeros((*m.shape, 3), f32), (m / 255.).astype(f32)]; x, y = int(at[0]) + M, int(at[1]) + M; h, w = m.shape
        def go(): R = s.C[y:y + h, x:x + w]; pc[0][:] = R; a = pc[1][..., None]; s.C[y:y + h, x:x + w] = R * (1 - a) + (s.bare[y:y + h, x:x + w] if under is None else under[0]) * a
        s.at(t, go); return pc
    def band(s, P, tex, lift=1., u0=0., light=None):
        """a strip of cloth (a piece whose length is its x) lying along a curve: a belt, a bandage, a ribbon; light(u) shades it along its way"""
        C, A = tex; h = A.shape[0]; P = np.asarray(P, float) + M; d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(2, int(d[-1] / 12)); g = np.linspace(0, d[-1], n + 1); P = np.stack([np.interp(g, d, P[:, 0]), np.interp(g, d, P[:, 1])], 1); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-6; p = h / 2 + 14 + 8 * lift; b = s.box(*(P.min(0) - p), *(P.max(0) + p))
        if b is None: return
        P = P - [b[2], b[0]]; z = (b[1] - b[0], b[3] - b[2]); mu, mv, k = np.zeros(z, f32), np.full(z, -9, f32), np.zeros(z, f32)
        for i in range(n):  # one small slice after the other, the later one on top
            a, c, t0, t1 = P[i], P[i + 1], T[i], T[i + 1]; L = np.linalg.norm(c - a) + 1e-6; e = (c - a) / L; q = h / 2 + 6; x0, x1, y0, y1 = int(max(0, min(a[0], c[0]) - q)), int(min(z[1], max(a[0], c[0]) + q)), int(max(0, min(a[1], c[1]) - q)), int(min(z[0], max(a[1], c[1]) + q))
            if x0 >= x1 or y0 >= y1: continue
            y, x = np.mgrid[y0:y1, x0:x1].astype(f32); al = (x - a[0]) * t0[0] + (y - a[1]) * t0[1]; be = -((x - c[0]) * t1[0] + (y - c[1]) * t1[1]); v = -(x - a[0]) * e[1] + (y - a[1]) * e[0]; ok = (al >= -.8) & (be >= -.8) & (np.abs(v) <= h / 2 + 1); mu[y0:y1, x0:x1][ok] = (u0 + g[i] + L * np.clip(al / (al + be + 1e-6), 0, 1))[ok]; mv[y0:y1, x0:x1][ok] = (v + h / 2)[ok]; k[y0:y1, x0:x1][ok] = 1
        m = mu % (C.shape[1] - 2); a = (cv2.remap(A, m, mv, cv2.INTER_LINEAR, borderValue=0) * cv2.GaussianBlur(k, (0, 0), .7))[..., None]; c = cv2.remap(C, m, mv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); c = c * light((mu - u0) / d[-1])[..., None] if light else c; o = np.float32([[1, 0, 2.2 * lift], [0, 1, 3.4 * lift]]); sh = cv2.GaussianBlur(cv2.warpAffine(a[..., 0], o, z[::-1]), (0, 0), 1.2 + 1.5 * lift)[..., None]; R = s.C[b[0]:b[1], b[2]:b[3]]; s.C[b[0]:b[1], b[2]:b[3]] = np.clip(R * (1 - .46 * sh) * (1 - a) + c * a, 0, 255)
    def strand(s, P, w, col, lift=1., twist=True):
        """a loose thread lying over the work, nearer to the eye the more lift it has"""
        P = np.asarray(P, float) + M; p = w + 12 + 8 * lift; b = s.box(*(P.min(0) - p), *(P.max(0) + p))
        if b is None: return
        R = s.C[b[0]:b[1], b[2]:b[3]].astype(f32); Q = P - [b[2], b[0]]; z = R.shape[:2]; ln = lambda o, t: (lambda m: (cv2.polylines(m, [np.int32(np.round((Q + o) * 16))], False, 255, max(1, int(round(t))), cv2.LINE_AA, 4), m)[1])(np.zeros(z, np.uint8)).astype(f32)[..., None] / 255; c = hexa(col); R *= 1 - .45 * cv2.GaussianBlur(ln((1.8 * lift, 2.8 * lift), w), (0, 0), .8 + lift)[..., None]
        for o, t, k, a in ((0, w, .56, 0), (-.10, w * .70, .92, 0), (-.20, w * .34, 1.18, 16)): m = ln((o * w, o * w * 1.2), t); R = R * (1 - m) + (c * k + a) * m
        if twist and w > 4:
            d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; g = np.arange(w, d[-1], w * 1.15); X = np.stack([np.interp(g, d, Q[:, 0]), np.interp(g, d, Q[:, 1])], 1); T = np.stack([np.interp(g + 2, d, Q[:, 0]), np.interp(g + 2, d, Q[:, 1])], 1) - X; T /= np.linalg.norm(T, axis=1)[:, None] + 1e-6; N = np.stack([-T[:, 1], T[:, 0]], 1); m = np.zeros(z, np.uint8); [cv2.line(m, *[tuple(int(v) for v in np.round(e * 16)) for e in (x - n * w * .42 - t * w * .3, x + n * w * .42 + t * w * .3)], 255, 1, cv2.LINE_AA, 4) for x, t, n in zip(X, T, N)]; R *= 1 - .34 * m[..., None] / 255.
        s.C[b[0]:b[1], b[2]:b[3]] = np.clip(R, 0, 255)
    def needle(s, tip, ang, L=170, w=11, lift=3.):
        """a steel needle: its point at tip, lying in the direction ang"""
        e = np.array([np.cos(ang), np.sin(ang)]); n = np.array([-e[1], e[0]]); tip = np.asarray(tip, float) + M; Z = np.array([tip - e * L, tip]); p = w + 14 + 8 * lift; b = s.box(*(Z.min(0) - p), *(Z.max(0) + p))
        if b is None: return
        q = np.linspace(0, 1, 40); f = np.minimum(1, (1 - q) / .72) ** .8 * np.minimum(1, .55 + q * 9) ; c = tip - e * L - [b[2], b[0]]; body = lambda k0, k1, o=(0, 0): np.int32(np.round(np.vstack([c + e * (q * L)[:, None] + n * (f * w / 2 * k0)[:, None] + o, (c + e * (q * L)[:, None] + n * (f * w / 2 * k1)[:, None] + o)[::-1]]) * 16)); R = s.C[b[0]:b[1], b[2]:b[3]].astype(f32); z = R.shape[:2]; ms = lambda P: (lambda m: (cv2.fillPoly(m, [P], 255, cv2.LINE_AA, 4), m)[1])(np.zeros(z, np.uint8)).astype(f32)[..., None] / 255; R *= 1 - .5 * cv2.GaussianBlur(ms(body(-1, 1, (1.6 * lift, 2.6 * lift))), (0, 0), 1 + lift * .8)[..., None]
        for k0, k1, col in ((-1, 1, 92), (-.9, .55, 158), (-.62, .1, 236), (-.1, .16, 190)): m = ms(body(k0, k1) if n[1] < 0 else body(-k1, -k0)); R = R * (1 - m) + np.array([col, col * .995, col * .97], f32) * m
        a, g = c + e * L * .045, c + e * L * .17; m = np.zeros(z, np.uint8); cv2.line(m, *[tuple(int(v) for v in np.round(v_ * 16)) for v_ in (a, g)], 255, max(2, int(w * .34)), cv2.LINE_AA, 4); m = m[..., None] / 255.; R = R * (1 - m) + 34 * m; s.C[b[0]:b[1], b[2]:b[3]] = np.clip(R, 0, 255)
    def lead(s, pts, col, t0, t1, w=9., tail=1., gone=.35):
        """the needle that sews a line laid with soft=True: it goes in and out just ahead of the last stitch and draws the thread after it"""
        P = curve(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; at = lambda q: np.array([np.interp(q, d, P[:, 0]), np.interp(q, d, P[:, 1])])
        def f(t):
            u = np.clip((t - t0) / (t1 - t0), 0, 1); q = d[-1] * u * u * (3 - 2 * u); a = at(q); g = at(min(q + 60, d[-1])) - at(max(q - 30, 0)); g = np.arctan2(g[1], g[0]); up = .5 - .5 * np.cos(q / 26 * 3.14159); L = 170; e = np.array([np.cos(g - .10), np.sin(g - .10)]); tip = a + e * (34 + 26 * up + L); eye = tip - e * L * .90; m = (a + eye) / 2 + np.array([-e[1], e[0]]) * (14 + 16 * up) * tail; s.strand(curve([a, m, eye, eye + e * 6]), w * .62, col, 1.2 + up); s.needle(tip, g - .10, L, 11, 2.2 + 1.6 * up)
        s.move(f, t0, t1 + gone, False)
    def trail(s, pts, col, t0, t1, w=13., needle=True, L=30):
        """the thread that leads through the film: a rope of stem stitches, with its needle"""
        s.soft = True; s.row(pts, col, t0, t1, L, -8, w); s.soft = False; s.lead(pts, col, t0, t1, w) if needle else None
    def beads(s, pts, col, t0, t1, w=16., kind='pearl', gap=1.04): q = curve(pts); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; g = np.arange(0, d[-1], w * gap); s.knots(np.stack([np.interp(g, d, q[:, 0]), np.interp(g, d, q[:, 1])], 1), col, t0, t1, w, kind, .3)
    # ---- things that come back in several films
    def camel(s, x, y, k, t0, t1, col='#b98a5e', dark='#93653f', flip=False, load=None):
        a = Shape(330, 270, k, flip).poly([(62, 128), (96, 96), (128, 82), (152, 40), (176, 34), (196, 66), (226, 92), (252, 112), (262, 142), (238, 166), (190, 172), (140, 170), (92, 164), (66, 150)]); n = Shape(330, 270, k, flip).line([(246, 130), (276, 126), (288, 92), (292, 58)], 30, 19).line([(286, 56), (304, 54), (326, 62)], 23, 14).line([(289, 48), (284, 38)], 7, 4); l = Shape(330, 270, k, flip)
        for q, d in ((82, -6), (108, 5), (212, -5), (238, 7)): l.line([(q, 150), (q + d, 198), (q + d * .4, 252)], 19, 9).line([(q + d * .4 - 2, 256), (q + d * .4 + 8, 257)], 10)
        l.line([(66, 132), (48, 160), (50, 184)], 7, 5); d = (t1 - t0) / 4; s.fill(l.m, (x, y), dark, t0, t0 + d, 0, 4.6, 40); s.fill(a.m, (x, y), col, t0 + d, t0 + 2 * d, .5 if not flip else -.5, 5.4, 46, blend=dark); s.fill(n.m, (x, y), col, t0 + 2 * d, t0 + 3 * d, 1.2 if not flip else 1.94, 4.8, 40)
        if load: b = Shape(330, 270, k, flip).poly([(116, 78), (150, 34), (178, 28), (210, 74), (206, 128), (164, 140), (120, 130)]); s.fill(b.m, (x, y), load, t0 + 3 * d, t1, 1.57, 4.8, 30)
    def hill(s, x, y, a, h, seed, t0, t1, body='#b5834f', sun='#e6c08a', shade='#7d5230', n=9):
        """a rocky hill: one cut of felt laid down, layers of stitches that follow its back, and boulders with a sunny and a dark side; y is its foot"""
        r = np.random.default_rng(seed); q = np.linspace(0, 1, 60); o = h * np.sin(np.pi * q) ** .62 * (.80 + .13 * np.sin(q * 9 + seed) + .07 * np.sin(q * 23 + seed * 2)); X = q * a; O = np.maximum(o, 0); m = Shape(a + 8, h + 8).poly([*zip(X, h - O), (a, h), (0, h)], False).m; pc = piece(m, body, None, 'felt', .7); t2 = t0 + .35 * (t1 - t0)
        def f(t): u = go((t - t0) / (t2 - t0)); s.put(pc, x + a / 2, y - h / 2, 1 + .04 * (1 - u), 0, 1.3 + 9 * (1 - u)) if u > .02 else None
        s.move(f, t0, t2)
        for i in range(n):
            k = 1 - (i + .6) / n; e = np.flatnonzero(O * k > 14); Q = np.stack([x + X[e], y - O[e] * k + 5 * np.sin(X[e] / 60 + i)], 1)
            if len(Q) > 6: s.row(Q[2:-2:2], (sun, shade, '#c99a63')[i % 3], t2 + (t1 - t2) * i / n * .6, t2 + (t1 - t2) * (i + 3) / n * .6, 30, 6, 9)
        for i in range(n):
            c = r.uniform(.14, .86); z = np.interp(c, q, O) * r.uniform(.12, .74); w_, h_ = a * r.uniform(.07, .12), h * r.uniform(.13, .20); cx, cy = x + c * a, y - z; P = [(-1, .7), (-.86, -.2), (-.3, -.95), (.42, -.84), (.95, -.1), (1, .72)]; g = Shape(w_ * 2 + 8, h_ * 2 + 8); A = lambda V: [(w_ + 4 + u * w_, h_ + 4 + v * h_) for u, v in V]; tt = t2 + (t1 - t2) * (.3 + .6 * i / n); at = (cx - w_ - 8, cy - h_ - 8)
            s.fill(g.poly(A(P[:5] + [(.9, .5), (.2, .62)])).m, at, shade, tt, tt + .1 * (t1 - t2), .5, 6.4, 50, blend='#6e4627'); s.fill(Shape(w_ * 2 + 8, h_ * 2 + 8).poly(A([(-.92, .45), (-.82, -.2), (-.3, -.84), (.4, -.76), (.62, -.42), (.1, -.05), (-.3, .5)])).m, at, sun, tt + .06 * (t1 - t2), tt + .16 * (t1 - t2), -.7, 6.2, 50, edge=False, blend=body)
        s.hem(m, (x - 4, y - h - 4), sun, t2, t1, 12, 20, 5)
    def leaf(s, x, y, a, L, col, t0, t1, fat=.30, blend=None):
        """one leaf in satin, its two halves sewn towards the tip, a vein between them"""
        c, d = np.cos(a), np.sin(a); st = []; g, g2 = hexa(col), hexa(blend or col); n = max(5, int(L / 5))
        for i in range(n):
            u = (i + .5) / n; p = np.array([x + c * L * u, y + d * L * u]); h = L * fat * np.sin(np.pi * u ** .8) * .92 + 2; e = np.array([c, d]) * h * .55; m = np.array([-d, c]) * h
            for k in (-1, 1): st.append([*(p + e + m * k), *p, 5.2, *((g * (1 - u) + g2 * u) * rng.uniform(.93, 1.05) * (1.06 if k < 0 else .90)), 1.2])
        s.add(st, t0, t1); s.row([(x - c * L * .15, y - d * L * .15), (x + c * L * .55, y + d * L * .55)], '#%02x%02x%02x' % tuple(int(v) for v in g * .72), t0, t1, 12, -4, 4)
    def vine(s, P, t0, t1, col='#5f7a3a', leafc=('#6f8f45', '#4f7a3c', '#8fa551'), L=78, step=74, w=9., bud=None, seed=1):
        """a stem that grows, its leaves opening after it"""
        q = curve(P); d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; s.soft = True; s.row(P, col, t0, t1, 22, -7, w); s.soft = False; r = np.random.default_rng(seed); z = np.linspace(0, 1, 101); inv = lambda k: float(np.interp(k, z * z * (3 - 2 * z), z))
        for i, g in enumerate(np.arange(step * .6, d[-1], step)):
            p = np.array([np.interp(g, d, q[:, 0]), np.interp(g, d, q[:, 1])]); e = np.array([np.interp(g + 6, d, q[:, 0]), np.interp(g + 6, d, q[:, 1])]) - p; a = np.arctan2(e[1], e[0]) + (1 if i % 2 else -1) * r.uniform(.7, 1.1); t = t0 + inv(g / d[-1]) * (t1 - t0); k = L * r.uniform(.8, 1.15) * (1 - .35 * g / d[-1])
            if bud and i % 4 == 3: b = p + np.array([np.cos(a), np.sin(a)]) * k * .8; s.row([p, b], col, t, t + .15, 14, -5, 5); s.knots([b + np.array([np.cos(j * 1.257), np.sin(j * 1.257)]) * 13 for j in range(5)], bud, t + .15, t + .3, 17); s.knots([b], '#f1d27a', t + .3, t + .32, 14)
            else: s.leaf(*p, a, k, leafc[i % len(leafc)], t, t + .35, blend=leafc[(i + 1) % len(leafc)])
    def words(s, T, i, xy, size, col, t0=None, t1=None, col2=None, wide=880, ar=True, k=.84, gap=.42, anchor='m', w=4.6, low=None):
        """the narrator's line (or lines) number i, sewn while it is said, English with the Arabic below; returns where it ends. The words come from the script, so a correction there is sewn too"""
        I = [i] if isinstance(i, int) else list(i); en, a = ' '.join(T.L[j][2] for j in I), ' '.join(T.L[j][3] for j in I); t0 = T.L[I[0]][0] if t0 is None else t0; t1 = T.L[I[-1]][1] - .1 if t1 is None else t1; T.sewn |= {T.map[j] for j in I}
        if COVER and I[0] == int(sys.argv[6] if len(sys.argv) > 6 else 0): en, size, ar, t1 = COVER, int(size * float(sys.argv[5] if len(sys.argv) > 5 else 1.75)), False, min(t1, max(t0, 0) + 1.2)  # the cover: its few words, large, in the place of the first line
        for q in np.arange(1, .4, -.04):  # low: the words end above this line, so that they never lie over what is sewn below them
            E, z = fit(en, int(size * q), wide); y = y1 = xy[1] + z * 1.12 * (len(E) - 1); end = y + z * .28
            if ar: A, za = fit(a.strip('.،,'), int(size * k * q), wide, True); y1 = y + z * gap + za * 1.05; y = y1 + za * 1.45 * (len(A) - 1); end = y + za * .5
            if low is None or end <= low: break
        s.text('|'.join(E), xy, z, col, t0, t0 + (t1 - t0) * (.72 if ar else 1), anchor=anchor, w=w)
        if ar: s.text('|'.join(A), (xy[0], y1), za, col2 or col, t0 + (t1 - t0) * .30, t1, ar=True, anchor=anchor)
        return y

def rect(a, h): return Shape(a, h).poly([(0, 0), (a, 0), (a, h), (0, h)], False).m
def disc(a, b=None, r=0): b = b or a; q = max(a, b) * 2; return Shape(q, q).oval(q / 2, q / 2, a, b, r).m  # its corner lies (max(a, b) + 4) left and above of its middle
def archway(a, h): u = np.linspace(np.pi, 0, 24); return Shape(a, h).poly([(0, h), *[(a / 2 + np.cos(q) * a / 2, a / 2 - np.sin(q) * a / 2) for q in u], (a, h)], False).m
def lettering(size, ar=False, weight=640):
    f = ImageFont.truetype(str(H / ('../noor-story/Amiri-Bold.ttf' if ar else 'Fraunces.ttf')), int(size))
    if not ar: f.set_variation_by_axes([{b'Weight': weight, b'Optical Size': 40, b'Softness': 60, b'Wonky': 0}.get(a['name'], a['default']) for a in f.get_variation_axes()])
    return f
def fit(txt, size, wide, ar=False, most=3):
    """breaks a sentence into lines of about the same length, and makes it smaller if it still is too wide"""
    f = lettering(size, ar); W_ = txt.split(); ln = lambda q: f.getlength(' '.join(q), **(dict(direction='rtl', language='ar') if ar else {})); from itertools import combinations
    for n in range(1, most + 1):
        c = min((([0, *c, len(W_)]) for c in combinations(range(1, len(W_)), n - 1)), key=lambda c: max(ln(W_[a:b]) for a, b in zip(c, c[1:])), default=None)
        if c and max(ln(W_[a:b]) for a, b in zip(c, c[1:])) <= wide: return [' '.join(W_[a:b]) for a, b in zip(c, c[1:])], size
    return fit(txt, size - 4, wide, ar, most) if size > 40 else ([txt], size)
def piece(m, col, sew=None, weave='felt', bevel=1.):
    """a cut of cloth, with its own stitches if sew(work) lays some; put() moves it over the work"""
    p = Work(m.shape[1], m.shape[0], col); a = m.astype(f32) / 255; p.C = (cloth(p.w, p.h, col, weave) * (1 - bevel * (.30 * np.clip(1 - cv2.GaussianBlur(a, (0, 0), 4) , 0, 1) * 2 * a).clip(0, .5))[..., None]).astype(np.uint8)
    if sew: sew(p); [p.one(q) for i in p.items for q in i[2]]
    return p.C.astype(f32), a
class Talk:
    """when each line is said: L = [start, end, English, Arabic, beat], from the narrator's takes where they exist, else guessed at 2.45 words a second; B = where each beat starts. hold: seconds of quiet after a beat; was: how many lines each beat had when the film was built, so a line added or dropped later moves nothing else"""
    def __init__(s, film, was, t=.35, gap=.42, hold={}):
        import json
        d = json.load(open(H / f'../noor-films/scripts/{film}.json', encoding='utf-8')); s.L, s.B, s.W, s.sewn, s.clips, s.film = [], [], [], set(), [], film
        for b, ls in enumerate(d['beats']):
            n = [len(l[0].split()) for l in ls]; k = sum(n); f = sorted((H / '../noor-voices/takes').glob(f'{film}-f{b:02d}__*.json')); s.B.append(t)
            if f: j = json.load(open(f[0])); h = [w[0] for w in j['words']] or [0]; end = min(j['duration'], (j['words'] or [[0, j['duration']]])[-1][1] + .3); ws = h if len(h) == k else [h[min(len(h) - 1, round(i * (len(h) - 1) / max(1, k - 1)))] for i in range(k)]; s.clips.append((f[0].name[:-5], round(t, 3)))
            else:
                ws, u = [], 0.
                for m in n: ws += [u + i / 2.45 for i in range(m)]; u += m / 2.45 + .35
                end = u
            i = 0
            for l, m in zip(ls, n): s.L.append([t + ws[i], t + (ws[i + m] if i + m < k else end), l[0], l[1], b]); s.W.append([t + w for w in ws[i:i + m]]); i += m
            t += end + gap + hold.get(b, 0)
        s.end = t - gap; s.R, s.L, s.map = s.L, [], []; nb = len(s.B)
        for b, m in enumerate(was):
            I = [i for i, l in enumerate(s.R) if l[4] == min(b, nb - 1)]; n = len(I); q = [I[k] if n == m else I[min(n - 1, int(round(k * (n - 1) / max(1, m - 1))))] for k in range(m)]
            for k, i in enumerate(q): a = s.R[i]; s.map.append(i); s.L.append([a[0], max(a[0] + .4, s.R[q[k + 1]][0] if k + 1 < m and q[k + 1] > i + 1 else a[1]), *a[2:]])
        s.B += [t] * (len(was) - nb)
    def __call__(s, i, k=0.): a = s.L[min(i, len(s.L) - 1)]; return a[0] + (a[1] - a[0]) * k
    def on(s, i, *names):
        """the moment a word of a line is said (the first that is found; half way if the wording changed)"""
        w = [''.join(c for c in x.lower() if c.isalpha()) for x in s.L[min(i, len(s.L) - 1)][2].split()]; return next((s.W[s.map[i]][w.index(n)] for n in names if n in w), s(i, .5))

def curve(p, step=3.):
    p = np.array(p, float)
    if len(p) < 3: n = max(2, int(np.hypot(*(p[1] - p[0])) / step)); return p[0] + (p[1] - p[0]) * np.linspace(0, 1, n)[:, None]
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]; t = np.linspace(0, 1, max(3, int(np.hypot(*(c - b)) / step)), endpoint=False)[:, None]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o + [p[-1:]])
class Shape:
    """a mask drawn in small units: polygons with soft corners, thick strokes, ellipses"""
    def __init__(s, w, h, k=1., flip=False): s.w, s.k, s.flip = w, k, flip; s.m = np.zeros((int(h * k) + 8, int(w * k) + 8), np.uint8)
    def q(s, P): P = np.array(P, float); P = np.stack([s.w - P[:, 0], P[:, 1]], 1) if s.flip else P; return np.int32(np.round((P * s.k + 4) * 16))
    def poly(s, P, soft=True): P = [tuple(x) for x in P]; P = curve(P + P[:1]) if soft else P; cv2.fillPoly(s.m, [s.q(P)], 255, cv2.LINE_AA, 4); return s
    def line(s, P, a, b=None):
        P = curve(P, 2.); b = a if b is None else b
        for i in range(len(P)): c = s.q(P[i:i + 1])[0]; cv2.circle(s.m, tuple(int(v) for v in c), int((a + (b - a) * i / len(P)) / 2 * s.k * 16), 255, -1, cv2.LINE_AA, 4)
        return s
    def oval(s, x, y, a, b, r=0): t = np.linspace(0, 6.283, 60); c, d = np.cos(r), np.sin(r); return s.poly(np.stack([x + a * np.cos(t) * c - b * np.sin(t) * d, y + a * np.cos(t) * d + b * np.sin(t) * c], 1), False)

# ---- the camera over the cloth: keys (second, x, y, cloth pixels across the picture, tilt, turn)
def camera(K):
    from scipy.interpolate import PchipInterpolator
    K = np.array(K, float); K[:, 0] = np.maximum.accumulate(K[:, 0] + np.arange(len(K)) * 1e-6); P = PchipInterpolator(K[:, 0], K[:, 1:]); u = np.linspace(-1, 1, 25); w = np.exp(-3 * u * u); return lambda t: (P(np.clip(t + .55 * u, K[0, 0], K[-1, 0])) * w[:, None]).sum(0) / w.sum()
yy, xx = np.mgrid[0:Hh, 0:W].astype(f32); VIG = (1 - .30 * np.clip(np.hypot((xx - W * .46) / W, (yy - Hh * .44) / Hh) - .22, 0, 1) ** 1.3 * 1.8)[..., None]; WARM = (np.array([1.035, 1.0, .945], f32) * (1.06 - .13 * (xx / W * .5 + yy / Hh * .5))[..., None])
def look(work, cam, t):
    cx, cy, ac, tilt, roll = cam(t); cx, cy = cx + M, cy + M; f = 2600.; z = ac / W; c, s, cr, sr = np.cos(tilt), np.sin(tilt), np.cos(roll), np.sin(roll); R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]); P = np.array([[f, 0, W / 2], [0, f, Hh / 2], [0, 0, 1]]) @ np.column_stack([R[:, 0], R[:, 1], -R[:, 0] * cx - R[:, 1] * cy + np.array([0, 0, f * z])]); src = work.C; q = 1
    if z > 1.25: q = 2 if z < 2.4 else 3; src = cv2.resize(src, None, fx=1 / q, fy=1 / q, interpolation=cv2.INTER_AREA)
    img = cv2.warpPerspective(src, P @ np.diag([q, q, 1.]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(f32)
    if work.lamps:
        I_ = np.linalg.inv(P); g = np.stack([xx[4::8, 4::8], yy[4::8, 4::8], np.ones((Hh // 8, W // 8), f32)], -1) @ I_.T; X_, Y_ = g[..., 0] / g[..., 2] - M, g[..., 1] / g[..., 2] - M; L_ = np.full((*X_.shape, 3), work.dim(t), f32)
        for x, y, r, flat, col, fn in work.lamps:
            k = fn(t)
            if k > 0: L_ += (k * np.exp(-((X_ - x) ** 2 + ((Y_ - y) / flat) ** 2) / (r * r)))[..., None] * col
        img = img * cv2.resize(L_.astype(f32), (W, Hh), interpolation=cv2.INTER_LINEAR)
    if abs(tilt) > .02: b = cv2.resize(cv2.GaussianBlur(cv2.resize(img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 3.4), (W, Hh)); k = np.clip(np.abs((yy - Hh * .46) / Hh) * abs(np.sin(tilt)) * 9 - .55, 0, 1)[..., None]; img = img * (1 - k) + b * k
    return img * VIG * WARM
def ending(img, t, t0, dark=False):
    """the logo over the finished work, light on dark (or dark on a pale cloth)"""
    e = float(ease((t - t0) / 1.)); ink = np.array([38, 40, 20] if dark else [248, 242, 229], f32)
    if e <= 0: return img
    img = cv2.GaussianBlur(img, (0, 0), .1 + 7 * e); img = img * (1 - .62 * e) if not dark else img * (1 - .66 * e) + np.array([240, 231, 210], f32) * .66 * e; h, v = LOGO.shape[:2]; y, x = 830, (W - v) // 2; g = ((LOGO[..., 0] > 170) & (LOGO[..., 2] < 120))[..., None]; c = LOGO[..., :3] * g + ink * (1 - g); m = LOGO[..., 3:] / 255 * e; img[y:y + h, x:x + v] = img[y:y + h, x:x + v] * (1 - m) + c * m
    f = lettering(48, weight=560); l = Image.new('L', (W, 96)); ImageDraw.Draw(l).text((W / 2, 48), 'noorcodex.com', font=f, fill=255, anchor='mm'); m = np.array(l, f32)[..., None] / 255 * e; q = np.s_[1072:1168]; img[q] = img[q] * (1 - m) + ink * m; return img
_sub = {}
def english(d, x, y, l, z):
    """one printed English line, centred; the Arabic honorific after "the Prophet" comes from the Arabic font"""
    f, g, P = lettering(z, weight=600), lettering(z * 1.05, True), re.split('(\ufdfa)', l); n = [(g if p == '\ufdfa' else f).getlength(p) for p in P]; x -= sum(n) / 2
    for p, w in zip(P, n): d.text((x, y + (z * .10 if p == '\ufdfa' else 0)), p, font=g if p == '\ufdfa' else f, fill=255, anchor='lm'); x += w
def printed(T, i):
    """one line, English and Arabic, as a mask; the calm ground behind it; how far it has to go up when it is long. T.big = {line: (height, size)}: a first line that is not sewn, but large and there from the first picture on"""
    en, ar = T.R[i][2:4]
    if 'peace be upon' not in en + (T.R[i + 1][2][:14] if i + 1 < len(T.R) else ''): en = re.sub("([Tt]he Prophet(?:'s)?)(?! Muhammad)(?![a-z])", '\\1 \ufdfa', en)
    g = getattr(T, 'big', {}).get(i, (0, 0))[1]; E, z = fit(en, g or 50, 860 if g else 800, most=3 if g else 2); A, za = fit(ar, int(g * .8) or 48, 860 if g else 800, True, 2); m = Image.new('L', (W, 620 if g else 330)); d = ImageDraw.Draw(m); q = 44 + g // 2
    for l in E: english(d, W / 2 - 10, q, l, z); q += z * 1.18
    q += 12
    for l in A: d.text((W / 2 - 10, q), l, font=lettering(za, True), fill=215, anchor='mm', direction='rtl', language='ar'); q += za * 1.36
    m = np.array(m, f32) / 255; k = np.clip(cv2.GaussianBlur(cv2.dilate(m, np.ones((41, 71), np.uint8)), (0, 0), 24), 0, 1); return m[..., None], k[..., None], 172 - q if len(E) + len(A) > 2 else 0
def sewnstrip(img, t, T, ink, y, t1):
    """a strip of the same cloth with a running stitch, sewn on under the printed lines, so that they never lie over something; between two lines it stays and only changes its size"""
    I = [i for i in range(len(T.R)) if i not in T.sewn and i in T.ys]
    def span(i): a, b = T.R[i][:2]; a = -1 if i in getattr(T, 'big', {}) and i == 0 else a; return a - .06, min(b + .10, t1, T.R[i + 1][0] - .07 if i + 1 < len(T.R) else 1e9)
    def rect(i):
        if i not in T.box: m = printed(T, i)[0][..., 0] > .3; q, x = np.where(m.any(1))[0], np.where(m.any(0))[0]; T.box[i] = np.array([x[0] - 60, T.ys[i][0] + q[0] - 46, x[-1] + 60, T.ys[i][0] + q[-1] + 44], float)
        return T.box[i]
    i = next((i for i in reversed(I) if t >= span(i)[0]), None)
    if i is None: return
    (a, b), near = span(i), lambda p, n: p in I and n in I and n == p + 1 and span(n)[0] - span(p)[1] < .6
    e = 1. if near(i, i + 1) else go((b - t) / .15); e = e if near(i - 1, i) else min(e, go((t - a) / .2))
    if e <= 0: return
    if ink not in T.box: T.box[ink] = plaincloth(T.work, ink)
    R = rect(i) if not near(i - 1, i) else rect(i - 1) + (rect(i) - rect(i - 1)) * go((t - a) / .2); x0, y0, x1, y1 = R; w, h = x1 - x0, y1 - y0; Y0, X0 = int(y0) - 40, int(x0) - 40; hh, ww = int(h) + 90, int(w) + 82
    pts = lambda d, r: np.array([(cx + r * np.cos(v), cy + r * np.sin(v)) for cx, cy, v0 in ((x1 - X0 - d - r, y0 - Y0 + d + r, -1.571), (x1 - X0 - d - r, y1 - Y0 - d - r, 0), (x0 - X0 + d + r, y1 - Y0 - d - r, 1.571), (x0 - X0 + d + r, y0 - Y0 + d + r, 3.1416)) for v in np.linspace(v0, v0 + 1.571, 7)])
    A = np.zeros((hh, ww), np.uint8); cv2.fillPoly(A, [np.int32(np.round(pts(0, 16) * 16))], 255, cv2.LINE_AA, 4); A = A.astype(f32) / 255; S = cv2.GaussianBlur(np.roll(A, 9, 0), (0, 0), 11) * (1 - A) * .5
    edge = np.clip(A - np.roll(cv2.GaussianBlur(A, (0, 0), 1.6), 3, 0), 0, 1); G = T.box[ink][:hh, :ww] * (1 + .5 * edge[..., None])
    P = curve(np.vstack([pts(17, 9), pts(17, 9)[:1]])); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(8, round(L[-1] / 36)); q = lambda s: tuple(int(v * 16) for v in (np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1]))); D = np.zeros((hh, ww), np.uint8)
    for j in range(n): cv2.line(D, q(L[-1] * j / n), q(L[-1] * (j + .6) / n), 255, 5, cv2.LINE_AA, 4)
    D = (D.astype(f32) / 255)[..., None]; G = G * (1 - .35 * np.roll(D, 2, 0)); G = G * (1 - .62 * D) + hexa(ink) * .62 * D; s0, u0 = max(0, -Y0), max(0, -X0); r = np.s_[max(0, Y0):Y0 + hh, max(0, X0):min(W, X0 + ww)]; Q = img[r]; z = np.s_[s0:s0 + Q.shape[0], u0:u0 + Q.shape[1]]
    A, S = (A * e)[..., None][z], (S * e)[..., None][z]; img[r] = Q * (1 - S) * (1 - A) + G[z] * A
def plaincloth(work, ink):
    """a plain piece of the film's own cloth for the strip, light or dark enough for the ink"""
    g = hexa(work.col); I = np.mean(hexa(ink)); g = g if abs(np.mean(g) - I) >= 95 else hexa('#efe6d0') if I < 128 else g * .27; h_ = '#%02x%02x%02x' % tuple(int(v) for v in g.clip(0, 255))
    return cv2.resize(cloth(1600, 980, h_, work.weave).astype(f32), None, fx=.7, fy=.7, interpolation=cv2.INTER_AREA)[:, :W] * WARM[900:900 + 686] * .97
def subtitle(img, t, T, ink='#2b2430', y=1408, t1=1e9):
    if COVER: return img
    """the lines that are not sewn, printed small and quiet low on the picture, English and Arabic; the cloth goes calm behind them"""
    if not hasattr(T, 'ys'): import json; f = H / f"films/{T.film.removeprefix('thread-')}.y.json"; T.ys = {int(k): v for k, v in json.loads(f.read_text()).items()} if f.exists() else {}; T.box = {}  # under.py: {line: [height, 1]}: something sewn lies below, so the line stands on its own strip of cloth
    sewnstrip(img, t, T, ink, y, t1)
    for i, (a, b, en, ar, _) in enumerate(T.R):
        b = min(b + .10, t1, T.R[i + 1][0] - .07 if i + 1 < len(T.R) else 1e9); a = -1 if i == 0 and i in getattr(T, 'big', {}) else a
        if i in T.sewn or not a - .06 <= t < b: continue
        if i not in _sub:
            _sub.clear(); _sub[i] = printed(T, i)
        m, k, up = _sub[i]; e = min(go((t - a + .06) / .2), go((b - t) / .15)); y0 = int(T.ys[i][0] if i in T.ys else y + min(0, up)); on = i in T.ys; r = np.s_[y0:y0 + len(m)]; R = img[r]; c = cv2.GaussianBlur(R, (0, 0), 26); l_ = (c.mean(2, keepdims=True) * k).sum() / k.sum(); c = c * (min(1, 74 / l_) if sum(hexa(ink)) > 380 else max(1, min(1.10, 165 / l_))); img[r] = R if on else R + (c - R) * k * .88 * e; img[r] = img[r] * (1 - m * e) + hexa(ink) * m * e
    return img
LOGO = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((430, 202), Image.LANCZOS)).astype(f32)
if __name__ == '__main__':
    # thread.py films/<film>.py cover out.jpg [second] [size, 1.75] [which line it stands in for, 0]: the first picture with the words of the cover sewn into it
    if sys.argv[2] == 'cover': import json; COVER = json.load(open(H.parent / f'noor-films/scripts/thread-{pathlib.Path(sys.argv[1]).stem}.json'))['cover']
    sp = importlib.util.spec_from_file_location('film', sys.argv[1]); sys.modules['thread'] = sys.modules['__main__']; F = importlib.util.module_from_spec(sp); sp.loader.exec_module(F); N = round((F.TOTAL + LONGER) * FPS); (print('frames', N), sys.exit()) if sys.argv[2] == 'frames' else None; wk = F.T.work = F.work.begin(); cam = camera(F.CAM)
    def final(t): wk.upto(t); wk.alive(t); img = look(wk, cam, t); wk.rest(); img = F.over(img, t) if hasattr(F, 'over') else img; return (img + rng.normal(0, 1.3, (Hh, W, 1))).clip(0, 255).astype(np.uint8)
    if sys.argv[2] == 'sheet':  # twelve small frames over the whole film, 270 wide, and the second of each
        import os; T_ = [float(x) for x in sys.argv[4:]] or [.6 + i * (F.TOTAL - .7) / 11 for i in range(12)]; fr = []
        for q in sorted(T_): f = cv2.resize(final(q), (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(f, f'{q:.1f}', (6, 474), 0, .42, (255, 0, 160), 1, cv2.LINE_AA); fr.append(f)
        fr += [np.zeros_like(fr[0])] * (-len(fr) % 6); Image.fromarray(np.vstack([np.hstack(fr[i:i + 6]) for i in range(0, len(fr), 6)])).save(sys.argv[3], quality=90)
    elif sys.argv[2] == 'cover': Image.fromarray(final(float(sys.argv[4]) if len(sys.argv) > 4 else 1.6)).save(sys.argv[3], quality=92)
    elif sys.argv[2] == 'whole': wk.upto(1e9); Image.fromarray(cv2.resize(wk.C, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)).save(sys.argv[3], quality=92)
    elif sys.argv[2] == 'still': fr = [cv2.resize(final(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sorted(sys.argv[4:], key=float)]; n = min(4, len(fr)); fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=92)
    else:
        a, b = int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else N; p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(final(clock(i / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[2], a, min(b, N))
