"""The Thread: a story sewn stitch by stitch on linen. thread.py <film.py> <out.mp4> [first frame] [last frame] | thread.py <film.py> still <out.jpg> <sec>... | thread.py <film.py> whole <out.jpg>
The film file (films/<name>.py) lays the work on one big cloth: things (shapes filled with thread, roads, letters) with the time they are sewn, and the camera's way over them.
Every stitch is a real little thread: round, twisted, with silk's shine along it, a shadow on the cloth and on its neighbours. A stitch once sewn stays; the light belongs to the room."""
import sys, subprocess, pathlib, importlib.util, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; FPS = 30; W, Hh = 1080, 1920; f32 = np.float32; rng = np.random.default_rng(4); cv2.setNumThreads(2)
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); hexa = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], f32)
LIGHT = np.array([-.46, -.58, .67], f32); LIGHT /= np.linalg.norm(LIGHT); HALF = LIGHT + [0, 0, 1]; HALF = (HALF / np.linalg.norm(HALF)).astype(f32); FIB = cv2.GaussianBlur(rng.standard_normal((512, 64)).astype(f32), (0, 0), sigmaX=.6, sigmaY=9); FIB /= FIB.std()

def cloth(w, h, col):
    """plain linen: threads over and under each other, none quite like the next"""
    p = 7.; y, x = np.mgrid[0:h, 0:w].astype(f32); wob = lambda n, m, s: cv2.resize(cv2.GaussianBlur(rng.standard_normal((n, m)).astype(f32), (0, 0), s), (w, h), interpolation=cv2.INTER_LINEAR); a = wob(h // 40, w // 40, 2); a = a / a.std() * 2.2; X, Y = (x + a) / p, (y - a * .8) / p; i, j = np.floor(X), np.floor(Y); u, v = X - i - .5, Y - j - .5; over = ((i + j) % 2 == 0)
    nw, nh = int(w / p) + 8, int(h / p) + 8; tw, th = rng.normal(0, 1, nw).astype(f32), rng.normal(0, 1, nh).astype(f32); tv = cv2.GaussianBlur(rng.standard_normal((nh, nw)).astype(f32), (0, 0), sigmaX=.4, sigmaY=5); tz = cv2.GaussianBlur(rng.standard_normal((nh, nw)).astype(f32), (0, 0), sigmaX=5, sigmaY=.4); tv /= tv.std(); tz /= tz.std(); I, J = np.clip(i, 0, nw - 1).astype(int), np.clip(j, 0, nh - 1).astype(int)
    k = np.where(over, u, v); l = np.where(over, v, u); hgt = np.sqrt(np.clip(1 - (k / .56) ** 2, 0, 1)) * (.55 + .45 * np.cos(np.pi * l)); nx = np.where(over, k * 1.5, np.sin(np.pi * l) * .55); ny = np.where(over, np.sin(np.pi * l) * .55, k * 1.5); tone = np.where(over, .030 * tw[I] + .045 * tv[J, I], .030 * th[J] + .045 * tz[J, I])
    d = (nx * LIGHT[0] + ny * LIGHT[1]) * .42 + LIGHT[2]; s = (.50 + .62 * d) * (.80 + .20 * hgt) * (1 + tone); big = wob(h // 160, w // 160, 1.6); s *= 1 + .018 * big / big.std(); return np.clip(hexa(col) * s[..., None], 0, 255).astype(np.uint8)

M = 700  # table to see around the cloth
class Work:
    def __init__(s, w, h, col='#e6dac0'): s.w, s.h, s.col, s.items, s.marks = w, h, col, [], []; s.C = None
    # ---- what can be sewn: every function gives stitches (x0 y0 x1 y1 width r g b lift) in the order of the hand
    def add(s, st, t0, t1): s.items.append((t0, t1, np.array(st, f32).reshape(-1, 9)))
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
        c = cloth(s.w, s.h, s.col); pen = np.zeros((s.h, s.w), np.uint8)
        for P in s.marks: cv2.polylines(pen, [np.int32(np.round(P * 8))], False, 255, 2, cv2.LINE_AA, 3)
        g = .34 * (.72 + .28 * np.clip(FIB[:512, :64].repeat(s.h // 512 + 1, 0)[:s.h].repeat(s.w // 64 + 1, 1)[:, :s.w], -1, 1)) * (cv2.GaussianBlur(pen, (0, 0), .7) / 255.); c = (c * (1 - g[..., None]) + np.array([84, 108, 158], f32) * g[..., None]).clip(0, 255).astype(np.uint8)
        t = np.array(Image.open(H / '../noor-3d/assets/wood_table_worn/diff.jpg').convert('RGB')); k = 1500 / t.shape[0]; t = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); ww, hh = s.w + 2 * M, s.h + 2 * M; s.C = np.tile(t, (hh // t.shape[0] + 1, ww // t.shape[1] + 1, 1))[:hh, :ww]; s.C = (s.C * np.array([.62, .50, .40], f32)).astype(np.uint8)
        sh = np.zeros((hh // 4, ww // 4), f32); sh[(M + 16) // 4:(M + s.h + 26) // 4, (M + 10) // 4:(M + s.w + 18) // 4] = 1; sh = cv2.resize(cv2.GaussianBlur(sh, (0, 0), 6), (ww, hh)); s.C = (s.C * (1 - .62 * sh[..., None])).astype(np.uint8); s.C[M:M + s.h, M:M + s.w] = c; s.w, s.h = ww, hh; q = hexa(s.col); r = np.random.default_rng(9)
        for i in range(0, ww - 2 * M, 7): [s.one([M + i + r.normal(0, 1), y, M + i + r.normal(0, 4), y + d * r.uniform(16, 34), 5.4, *(q * r.uniform(.86, .98)), 1.]) for y, d in ((M + 1, -1), (hh - M - 1, 1))]
        for i in range(0, hh - 2 * M, 7): [s.one([x, M + i + r.normal(0, 1), x + d * r.uniform(16, 34), M + i + r.normal(0, 4), 5.4, *(q * r.uniform(.86, .98)), 1.]) for x, d in ((M + 1, -1), (ww - M - 1, 1))]
        a = [np.c_[np.linspace(t0, t1, len(q), endpoint=False), q] for t0, t1, q in s.items if len(q)]; s.S = np.vstack(a); s.S = s.S[np.argsort(s.S[:, 0], kind='stable')]; s.n = 0; s.S[:, 1:5] += M; print(len(s.S), 'stitches', flush=True); return s
    def upto(s, t):
        while s.n < len(s.S) and s.S[s.n, 0] <= t: s.one(s.S[s.n, 1:]); s.n += 1
    def one(s, q):
        x0, y0, x1, y1, w, r, g, b, lift = q; L = float(np.hypot(x1 - x0, y1 - y0))
        if L < 1.5: return
        pad = int(w + 7); ax, bx, ay, by = int(max(0, min(x0, x1) - pad)), int(min(s.w, max(x0, x1) + pad)), int(max(0, min(y0, y1) - pad)), int(min(s.h, max(y0, y1) + pad))
        if ax >= bx or ay >= by: return
        y, x = np.mgrid[ay:by, ax:bx].astype(f32); tx, ty = (x1 - x0) / L, (y1 - y0) / L; dx, dy = x - x0, y - y0; u = dx * tx + dy * ty; v = -dx * ty + dy * tx; k = np.clip(np.minimum(u, L - u) / (w * .9), 0, 1); hw = w / 2 * (.62 + .38 * np.sqrt(k)); C = s.C[ay:by, ax:bx].astype(f32)
        us, vs = (dx - 1.6 * lift) * tx + (dy - 2.5 * lift) * ty, -(dx - 1.6 * lift) * ty + (dy - 2.5 * lift) * tx; dist = np.maximum(np.abs(vs) - w / 2, np.maximum(-us, us - L)); C *= 1 - .40 * np.clip(1 - dist / 4.2, 0, 1)[..., None] ** 1.6
        a = np.clip(hw - np.abs(v) + .5, 0, 1) * np.clip(np.minimum(u, L - u) + 1, 0, 1); n = np.clip(v / hw, -1, 1); nz = np.sqrt(1 - n * n * .96); sl = np.cos(np.pi * np.clip(u / L, 0, 1)) * min(.5, 1.6 * w / L + .12); cz = np.sqrt(1 / (1 + sl * sl)); N0, N1, N2 = -ty * n - tx * sl * nz, tx * n - ty * sl * nz, nz
        q_ = np.sqrt(N0 ** 2 + N1 ** 2 + N2 ** 2); di = np.clip((N0 * LIGHT[0] + N1 * LIGHT[1] + N2 * LIGHT[2]) / q_, 0, 1); th = (tx * HALF[0] + ty * HALF[1] + sl * HALF[2]) * cz; sp = np.clip(1 - th * th, 0, 1) ** 22 * nz ** 1.5; ply = np.sin(6.283 * (u / (w * 1.25) + .42 * n)); fi = FIB[(np.abs(u).astype(int) + int(x0 * 7)) % 512, (np.clip(v + 32, 0, 63)).astype(int)]
        sh = .34 + .80 * di + .055 * ply * nz + .035 * fi; col = np.array([r, g, b], f32) * sh[..., None] + (sp * (30 + 26 * (.5 + .5 * ply)))[..., None] * (np.array([r, g, b], f32) / 255 * .6 + .4) * 1.5; a = a[..., None]; s.C[ay:by, ax:bx] = np.clip(C * (1 - a) + col * a, 0, 255)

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
    K = np.array(K, float); P = PchipInterpolator(K[:, 0], K[:, 1:]); u = np.linspace(-1, 1, 25); w = np.exp(-3 * u * u); return lambda t: (P(np.clip(t + .55 * u, K[0, 0], K[-1, 0])) * w[:, None]).sum(0) / w.sum()
yy, xx = np.mgrid[0:Hh, 0:W].astype(f32); VIG = (1 - .30 * np.clip(np.hypot((xx - W * .46) / W, (yy - Hh * .44) / Hh) - .22, 0, 1) ** 1.3 * 1.8)[..., None]; WARM = (np.array([1.035, 1.0, .945], f32) * (1.06 - .13 * (xx / W * .5 + yy / Hh * .5))[..., None])
def look(work, cam, t):
    cx, cy, ac, tilt, roll = cam(t); cx, cy = cx + M, cy + M; f = 2600.; z = ac / W; c, s, cr, sr = np.cos(tilt), np.sin(tilt), np.cos(roll), np.sin(roll); R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]); P = np.array([[f, 0, W / 2], [0, f, Hh / 2], [0, 0, 1]]) @ np.column_stack([R[:, 0], R[:, 1], -R[:, 0] * cx - R[:, 1] * cy + np.array([0, 0, f * z])]); src = work.C; q = 1
    if z > 1.25: q = 2 if z < 2.4 else 3; src = cv2.resize(src, None, fx=1 / q, fy=1 / q, interpolation=cv2.INTER_AREA)
    img = cv2.warpPerspective(src, P @ np.diag([q, q, 1.]), (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(38, 30, 24)).astype(f32)
    if abs(tilt) > .02: b = cv2.resize(cv2.GaussianBlur(cv2.resize(img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 3.4), (W, Hh)); k = np.clip(np.abs((yy - Hh * .46) / Hh) * abs(np.sin(tilt)) * 9 - .55, 0, 1)[..., None]; img = img * (1 - k) + b * k
    return img * VIG * WARM
LOGO = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((430, 202), Image.LANCZOS)).astype(f32)
if __name__ == '__main__':
    sp = importlib.util.spec_from_file_location('film', sys.argv[1]); sys.modules['thread'] = sys.modules['__main__']; F = importlib.util.module_from_spec(sp); sp.loader.exec_module(F); wk = F.work.begin(); cam = camera(F.CAM); N = round(F.TOTAL * FPS)
    def final(t): wk.upto(t); img = look(wk, cam, t); img = F.over(img, t) if hasattr(F, 'over') else img; return (img + rng.normal(0, 1.3, (Hh, W, 1))).clip(0, 255).astype(np.uint8)
    if sys.argv[2] == 'whole': wk.upto(1e9); Image.fromarray(cv2.resize(wk.C, None, fx=.4, fy=.4, interpolation=cv2.INTER_AREA)).save(sys.argv[3], quality=92)
    elif sys.argv[2] == 'still': fr = [cv2.resize(final(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sorted(sys.argv[4:], key=float)]; n = min(4, len(fr)); fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=92)
    else:
        a, b = int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else N; p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(final(i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[2], a, min(b, N))
