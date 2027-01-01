"""crayon.py : a book's crayon paintings as a puppet film. Places (plates.py) and cut out figures (the books' own, never in this repo) are moved on the words the boy says.
crayon.py <film> still <out.jpg> <second> [...]   a sheet of stills (each 540 wide)
crayon.py <film> film <out.mp4> [from to]         the silent picture, drawn by all cores
A film is films/<film>.py (shots) + $STORY/<book>/<film>.json (lines with the time of every word, made by voice.py)."""
import sys, os, json, math, importlib.util, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1); HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('STORY', '/home/user/build/story'); W, H, FPS = 1080, 1920, 24
# ---- little helpers of time
cl = lambda x, a=0., b=1.: a if x < a else b if x > b else x
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def out(x): x = cl(x); return 1 - (1 - x) ** 3
def inn(x): x = cl(x); return x ** 3
def back(x, s=1.9): x = cl(x) - 1; return 1 + x * x * ((s + 1) * x + s)   # a little too far, then right
def bounce(x):
    x = cl(x); return 1 - abs(math.cos(x * math.pi * 2.5)) * (1 - x) ** 2
def lerp(a, b, x): return a + (b - a) * x
def noise(t, k=0): return math.sin(t * 1.7 + k * 1.3) * .5 + math.sin(t * 2.9 + k * 2.1) * .3 + math.sin(t * .83 + k) * .2
def pulse(t, d): return math.exp(-max(0, t) / d) if t >= 0 else 0.
def keys(t, *K):
    """keys(t, (t0, v0), (t1, v1), ...) : goes softly from value to value"""
    if t <= K[0][0]: return K[0][1]
    for (a, u), (b, v) in zip(K, K[1:]):
        if t < b: return u + (v - u) * ease((t - a) / max(1e-6, b - a))
    return K[-1][1]
FONT = f'{HERE}/../noor-tales/Fraunces.ttf'; ARAB = f'{HERE}/../noor-tales/Alexandria.ttf'; SIGN = f'{HERE}/../noor-tales/AmiriQuran.ttf'
def font(p, size, wg):
    f = ImageFont.truetype(p, size)
    try: ax = f.get_variation_axes(); f.set_variation_by_axes([cl({b'Weight': wg, 'Weight': wg, b'Optical Size': 72, 'Optical Size': 72, b'Softness': 100, 'Softness': 100, b'Soft': 100, 'Soft': 100}.get(a['name'], a['default']), a['minimum'], a['maximum']) for a in ax])
    except OSError: pass
    return f
class Art:
    """everything of one book: places, figures with their joints, the grain of the crayon"""
    def __init__(s, book):
        s.b = f'{ROOT}/{book}'; s.P = {}; s.S = {}; s.J = json.load(open(f'{s.b}/cut/cuts.json')); s.rig = {}; exec(open(f'{HERE}/films/{book}-rig.py').read(), s.rig); s.R = s.rig['RIG']
        r = np.random.default_rng(5); s.boil = []
        for i in range(4): f = lambda: cv2.resize(r.normal(0, 1, (H // 46, W // 46)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); s.boil.append((f(), f()))
        gy, gx = np.mgrid[0:H, 0:W].astype(np.float32); s.gx, s.gy = gx, gy
        n = r.normal(0, 1, (1400, 1400)).astype(np.float32); k = np.zeros((31, 31), np.float32); cv2.line(k, (4, 27), (27, 4), 1, 2); n = cv2.filter2D(n, -1, k / k.sum()); s.grain = n / n.std()
    def place(s, n):
        if n not in s.P: s.P[n] = cv2.imread(f'{s.b}/plate/{n}.png') if os.path.exists(f'{s.b}/plate/{n}.png') else s.rig['EXTRA'][n](s)
        return s.P[n]
    def fig(s, n):
        if n not in s.S:
            f = f'{s.b}/cut/{n}.png'; a = cv2.imread(f, -1) if os.path.exists(f) else s.rig['EXTRA'][n](s); a = a.astype(np.float32); a[:, :, 3] /= 255; a[:, :, :3] *= a[:, :, 3:]
            h, w = a.shape[:2]; g = s.R.get(n, {}); parts = []
            for nm, (piv, el, fe) in g.get('parts', {}).items():
                m = np.zeros((h, w), np.float32)
                for cx, cy, rx, ry in el: cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1, -1)
                parts.append((nm, piv, cv2.GaussianBlur(m, (0, 0), fe)))
            shut = None
            if g.get('eyes'):
                shut = a.copy(); q = a[:, :, :3].astype(np.uint8).copy(); m = np.zeros((h, w), np.uint8)
                for x, y, r in g['eyes']: cv2.ellipse(m, (int(x), int(y)), (int(r * 1.5), int(r * 1.9)), 0, 0, 360, 255, -1)
                q = cv2.inpaint(q, m, 5, cv2.INPAINT_TELEA)
                for x, y, r in g['eyes']: cv2.ellipse(q, (int(x), int(y - r * .1)), (int(r * 1.35), int(r * .75)), 0, 15, 165, (28, 34, 52), max(2, int(r * .42)), cv2.LINE_AA)
                shut[:, :, :3] = q * a[:, :, 3:]
            s.S[n] = (a, parts, shut, np.mgrid[0:h, 0:w].astype(np.float32))
        return s.S[n]
class Frame:
    def __init__(s, art, t, film): s.A = art; s.t = t; s.f = film; s.im = np.zeros((H, W, 3), np.float32); s.c = (0, 0, 1); s.sh = (0, 0)
    def w(s, line, word=None, n=0): return s.t - s.f.at(line, word, n)
    def bg(s, name, cx, cy, k, shake=0., dim=1., rot=0.):
        p = s.A.place(name); h, w = p.shape[:2]; k = max(k, W / w, H / h); cx = cl(cx, W / 2 / k, w - W / 2 / k); cy = cl(cy, H / 2 / k, h - H / 2 / k); s.c = (cx, cy, k)
        if shake: q = int(s.t * 24); s.sh = (shake * math.sin(q * 2.1) * 1., shake * math.cos(q * 2.9))
        M = np.float32([[k, 0, W / 2 - cx * k + s.sh[0]], [0, k, H / 2 - cy * k + s.sh[1]]]); s.im = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if dim != 1: s.im *= dim
    def xy(s, x, y, par=1.): return (x - s.c[0]) * s.c[2] * par + W / 2 + s.sh[0], (y - s.c[1]) * s.c[2] * par + H / 2 + s.sh[1]
    def put(s, n, x, y, k=1., r=0., flip=1, sx=1., sy=1., pose=None, blink=False, a=1., tint=None, shade=0., mul=None, anchor=(.5, 1.), screen=False, soft=0.):
        """a figure with its feet at (x, y) of the place ; pose {part: (degrees, dx, dy)} ; tint (b, g, r, amount) ; shade = how dark the shadow under the feet is"""
        g, parts, shut, (gy, gx) = s.A.fig(n); im = shut if blink and shut is not None else g; h, w = g.shape[:2]
        if pose:
            mx, my = gx.copy(), gy.copy()
            for nm, (px, py), m in parts:
                if nm not in pose: continue
                d, ox, oy = (tuple(pose[nm]) + (0, 0))[:3] if isinstance(pose[nm], (tuple, list)) else (pose[nm], 0, 0); th = math.radians(-d); c, q = math.cos(th) - 1, math.sin(th); ux, uy = gx - px, gy - py
                mx += m * (c * ux - q * uy - ox); my += m * (q * ux + c * uy - oy)
            im = cv2.remap(im, mx, my, cv2.INTER_LINEAR)
        X, Y = (x, y) if screen else s.xy(x, y); z = k * (1 if screen else s.c[2]); th = math.radians(r); c, q = math.cos(th), math.sin(th); ax, ay = w * anchor[0], h * anchor[1]; kx, ky = z * sx * flip, z * sy
        M = np.float32([[c * kx, -q * ky, 0], [q * kx, c * ky, 0]]); M[0, 2] = X - M[0, 0] * ax - M[0, 1] * ay; M[1, 2] = Y - M[1, 0] * ax - M[1, 1] * ay
        C = M @ np.array([[0, w, 0, w], [0, 0, h, h], [1, 1, 1, 1]], np.float32); x0, x1, y0, y1 = max(0, int(C[0].min()) - 2), min(W, int(C[0].max()) + 3), max(0, int(C[1].min()) - 2), min(H, int(C[1].max()) + 3)
        if shade: s.shadow(x, y - 4 / max(z, .01), w * k * .42, h * k * .035 + 6, shade, screen)
        if x1 <= x0 or y1 <= y0: return
        M[0, 2] -= x0; M[1, 2] -= y0
        if z * max(sx, sy) < .6: f = max(z, .05); im = cv2.resize(im, (max(1, int(w * f)), max(1, int(h * f))), interpolation=cv2.INTER_AREA); M = M @ np.array([[w / im.shape[1], 0, 0], [0, h / im.shape[0], 0], [0, 0, 1]], np.float32)
        o = cv2.warpAffine(im, M, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC if z > 1.1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0); al = np.clip(o[:, :, 3:], 0, 1); col = np.clip(o[:, :, :3], 0, 255)
        if soft: al = cv2.GaussianBlur(al, (0, 0), soft)[..., None]
        if z > 1.7: col = col * (1 + .05 * min(1.6, z - 1.2) * s.A.grain[:y1 - y0, :x1 - x0, None] if y1 - y0 <= 1400 and x1 - x0 <= 1400 else 1)
        if mul is not None: col = col * np.float32(mul)
        if tint: b, g2, r2, am = tint; col = col * (1 - am) + np.float32([b, g2, r2]) * al * am
        R = s.im[y0:y1, x0:x1]; R *= 1 - al * a; R += np.clip(col, 0, 255) * a
    def over(s, n, x0, y0, x1, y1, poly=None):
        """a piece of the place once more, in front of the figures (a pot, a wall)"""
        p = s.A.place(n); h, w = p.shape[:2]; m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 255) if poly else cv2.rectangle(m, (x0, y0), (x1, y1), 255, -1); cx, cy, k = s.c; M = np.float32([[k, 0, W / 2 - cx * k + s.sh[0]], [0, k, H / 2 - cy * k + s.sh[1]]]); a = cv2.warpAffine(m, M, (W, H)).astype(np.float32)[..., None] / 255; a = cv2.GaussianBlur(a, (0, 0), 1.2)[..., None]; s.im = s.im * (1 - a) + cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) * a
    def shadow(s, x, y, rx, ry, a, screen=False):
        X, Y = (x, y) if screen else s.xy(x, y); z = 1 if screen else s.c[2]; rx *= z; ry *= z; x0, x1, y0, y1 = [int(v) for v in (max(0, X - rx * 1.6), min(W, X + rx * 1.6), max(0, Y - ry * 2.4), min(H, Y + ry * 2.4))]
        if x1 <= x0 or y1 <= y0: return
        d = ((s.A.gx[y0:y1, x0:x1] - X) / rx) ** 2 + ((s.A.gy[y0:y1, x0:x1] - Y) / ry) ** 2; m = np.clip(1.25 - d, 0, 1) * a * (1 + .25 * s.A.grain[y0 % 300:y0 % 300 + y1 - y0, x0 % 300:x0 % 300 + x1 - x0] if y1 - y0 < 1000 and x1 - x0 < 1000 else 1); s.im[y0:y1, x0:x1] *= np.clip(1 - m, 0, 1)[..., None]
    def glow(s, x, y, r, a, col=(70, 170, 255), screen=False):
        """a warm light that is already in the painting gets stronger or weaker"""
        X, Y = (x, y) if screen else s.xy(x, y); r *= 1 if screen else s.c[2]; x0, x1, y0, y1 = [int(v) for v in (max(0, X - r), min(W, X + r), max(0, Y - r), min(H, Y + r))]
        if x1 <= x0 or y1 <= y0: return
        d = np.sqrt((s.A.gx[y0:y1, x0:x1] - X) ** 2 + (s.A.gy[y0:y1, x0:x1] - Y) ** 2) / r; m = np.clip(1 - d, 0, 1) ** 2 * a; R = s.im[y0:y1, x0:x1]; R += R * m[..., None] * .8 + m[..., None] * np.float32(col) * .28
    def stroke(s, pts, col, th=9, a=1., screen=False, grain=.9):
        """a line drawn with a crayon through points of the place"""
        q = np.array([p if screen else s.xy(*p) for p in pts], np.float32); m = 20 + th; x0, y0 = np.maximum(q.min(0) - m, 0).astype(int); x1, y1 = np.minimum(q.max(0) + m, [W, H]).astype(int)
        if x1 <= x0 or y1 <= y0: return
        k = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.polylines(k, [((q - [x0, y0]) * 16).astype(np.int32)], False, 1, int(th), cv2.LINE_AA, 4); k = cv2.GaussianBlur(k, (0, 0), 1); g = s.A.grain; g = np.tile(g, (2, 1))[y0 % 700:y0 % 700 + y1 - y0, x0 % 300:x0 % 300 + x1 - x0]
        if g.shape == k.shape: k = np.clip(k * (1 + grain * .55 * g) - .12 * grain, 0, 1)
        k = k[..., None] * a; R = s.im[y0:y1, x0:x1]; R *= 1 - k; R += k * np.float32(col)
    def marks(s, x, y, p, r0, r1, col, n=7, a0=0., a1=360., th=8, screen=False):
        """short strokes that fly outward (a knock, a landing) ; p 0..1"""
        if not 0 <= p < 1: return
        u, v = out(p), out(cl(p * 1.9 - .8)); z = 1 if screen else s.c[2]; X, Y = (x, y) if screen else s.xy(x, y)
        for i in range(n):
            an = math.radians(a0 + (a1 - a0) * (i + .5) / n + 6 * math.sin(i * 7.)); L = (1 + .25 * math.sin(i * 5.)); c, q = math.cos(an), math.sin(an); ra, rb = (r0 + (r1 - r0) * v * L) * z, (r0 + (r1 - r0) * u * L) * z
            if rb - ra > 2: s.stroke([(X + c * ra, Y + q * ra), (X + c * rb, Y + q * rb)], col, th, 1, True)
    def rain(s, a=.5, slant=.22, speed=1.):
        """crayon rain: three sheets of short strokes"""
        for j, (nn, L, sp, th) in enumerate(((70, 46, 1500, 2), (46, 78, 2100, 3), (22, 120, 2900, 4))):
            r = np.random.default_rng(40 + j); xs = r.uniform(-250, W + 100, nn); ys = r.uniform(0, H + 300, nn); f = r.uniform(.8, 1.2, nn); m = np.zeros((H // 2, W // 2), np.float32); q = math.floor(s.t * 24) / 24
            for x, y, e in zip(xs, ys, f):
                Y = (y + q * sp * speed * e) % (H + 300) - 200; X = (x - Y * slant * 1. + 200); cv2.line(m, (int(X * 8), int(Y * 8)), (int((X - L * e * slant) * 8), int((Y + L * e) * 8)), float(.5 + .5 * (e - .8) / .4), th // 2 + 1 if th > 2 else 1, cv2.LINE_AA, 4)
            m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * a * (.35 + .18 * j); s.im = s.im * (1 - m) + m * np.float32([235, 205, 180])
    def fade(s, a, col=(0, 0, 0)):
        if a > 0: s.im = s.im * (1 - a) + np.float32(col) * a
    def done(s, words=True, boil=1.15):
        q = int(s.t * 7) % 4; u, v = s.A.boil[q]; im = cv2.remap(np.clip(s.im, 0, 255), s.A.gx + u * boil, s.A.gy + v * boil, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); b = cv2.GaussianBlur(im, (0, 0), 1.3); im = im + .42 * (im - b); s.im = np.clip(im, 0, 255)
        if words: s.f.words(s)
        return np.clip(s.im, 0, 255).astype(np.uint8)
INK = {'night': dict(c=(255, 244, 218), k=(250, 200, 72), o=(8, 18, 58), oa=.62), 'day': dict(c=(46, 27, 58), k=(168, 44, 24), o=(255, 246, 222), oa=.75), 'grey': dict(c=(255, 246, 224), k=(255, 206, 84), o=(38, 30, 24), oa=.66)}
class Words:
    """the words of one line, big at the top, each coming when it is said; the Arabic under them"""
    def __init__(s, ln, ink, size=86, top=232, wide=940, cx=540):
        s.ln = ln; I = INK[ink]; f = font(FONT, size, 800); toks = ln['show']; s.b = []; d = ImageDraw.Draw(Image.new('L', (8, 8))); sp = size * .24; 
        ws = [d.textlength(w.replace('*', ''), font=f) if w != 'ﷺ' else size * .92 for w, _ in toks]; R = s.even(ws, sp, wide); i = 0; rows = []
        for n in R: rows.append([(toks[j][0], toks[j][1], ws[j]) for j in range(i, i + n)]); i += n
        y = top
        for r in rows:
            x = cx - (sum(q for *_, q in r) + sp * (len(r) - 1)) / 2
            for w, t, q in r: key = w.startswith('*'); s.b.append((s.tile(w.replace('*', ''), f, I['k'] if key else I['c'], I, size), x + q / 2, y + size * .5, t, key)); x += q + sp
            y += size * 1.1
        s.ar = s.arab(ln['ar'], I, 47, min(wide, 900)); s.ay = y + 30; s.ax = cx
    def tile(s, w, f, col, I, size):
        g = f if w != 'ﷺ' else font(SIGN, int(size * .9), 400); x0, y0, x1, y1 = g.getbbox(w, anchor='lm' if w != 'ﷺ' else None); m = 26; Wt, Ht = int(x1 - x0) + 2 * m, int(size * 1.5) + 2 * m if w != 'ﷺ' else int(y1 - y0) + 2 * m; L = Image.new('L', (Wt, Ht)); O = Image.new('L', (Wt, Ht)); p = (m - x0, Ht / 2) if w != 'ﷺ' else (m - x0, m - y0); an = 'lm' if w != 'ﷺ' else None
        ImageDraw.Draw(L).text(p, w, 255, font=g, anchor=an); ImageDraw.Draw(O).text(p, w, 255, font=g, anchor=an, stroke_width=9, stroke_fill=255); return s.join(L, O, col, I)
    def join(s, L, O, col, I):
        l = np.asarray(L, np.float32) / 255; o = cv2.GaussianBlur(np.asarray(O, np.float32) / 255, (0, 0), 5) * I['oa']; o = np.clip(o * 1.15, 0, 1); al = l + o * (1 - l); q = np.float32(col)[::-1] * l[..., None] + np.float32(I['o'])[::-1] * (o * (1 - l))[..., None]; return np.dstack([q, al])
    @staticmethod
    def even(ws, sp, wide):
        """as few rows as fit, all about equally long"""
        def fill(lim):
            R = [0]; x = 0
            for q in ws:
                if R[-1] and x + q > lim: R.append(0); x = 0
                R[-1] += 1; x += q + sp
            return R
        n = len(fill(wide)); lo, hi = max(ws), wide
        for _ in range(14):
            m = (lo + hi) / 2
            if len(fill(m)) <= n: hi = m
            else: lo = m
        return fill(hi)
    def arab(s, t, I, size, wide):
        f, g = font(ARAB, size, 600), font(SIGN, size, 400); d = ImageDraw.Draw(Image.new('L', (8, 8))); ws = t.split(); o = dict(direction='rtl', language='ar'); ln = lambda w: d.textlength(w, font=g if w == 'ﷺ' else f, **o); sp = size * .27; rows = []; i = 0
        for n in s.even([ln(w) for w in ws], sp, wide): rows.append(ws[i:i + n]); i += n
        L = Image.new('L', (W, int(size * 1.62 * len(rows)) + 60)); O = L.copy()
        for i, r in enumerate(rows):
            y = 30 + size * 1.62 * (i + .5); parts = []   # words between two signs are set together, as one line of writing
            for w in r: parts.append([w]) if w == 'ﷺ' or not parts or parts[-1] == ['ﷺ'] else parts[-1].append(w)
            x = W / 2 + (sum(ln(' '.join(q)) for q in parts) + sp * (len(parts) - 1)) / 2
            for q in parts:
                h = g if q == ['ﷺ'] else f; k = ' '.join(q); dy = size * .12 if h is g else 0; ImageDraw.Draw(L).text((x, y + dy), k, 255, font=h, anchor='rm', **o); ImageDraw.Draw(O).text((x, y + dy), k, 255, font=h, anchor='rm', stroke_width=7, stroke_fill=255, **o); x -= ln(k) + sp
        return s.join(L, O, I['c'], I)
    @staticmethod
    def over(F, q, cx, cy, k=1., a=1.):
        if a <= 0 or k <= .02: return
        if abs(k - 1) > .004: q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)
        h, w = q.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x1 <= x0 or y1 <= y0: return
        p = q[y0 - y:y1 - y, x0 - x:x1 - x]; R = F.im[y0:y1, x0:x1]; R *= 1 - p[:, :, 3:] * a; R += p[:, :, :3] * a
    def draw(s, F, t, a=1.):
        for q, x, y, t0, key in s.b:
            e = t - t0 + .05
            if e > 0: z = (.72 + .28 * back(e / .2, 2.6 if key else 1.6)); s.over(F, q, x, y + 10 * (1 - out(e / .18)), z, a * cl(e / .07))
        s.over(F, s.ar, s.ax, s.ay + s.ar.shape[0] / 2, 1, a * cl((t - s.ln['a'] + .02) / .25) * .96)
class Film:
    def __init__(s, name):
        s.name = name; sp = importlib.util.spec_from_file_location('film', f'{HERE}/films/{name}.py'); m = importlib.util.module_from_spec(sp); sys.modules['crayon'] = sys.modules.get('crayon', sys.modules['__main__']); sp.loader.exec_module(m); s.m = m; D = json.load(open(f'{ROOT}/{m.BOOK}/{name}.json')); s.L = D['lines']; s.end = D['end']; s.art = Art(m.BOOK); s.W = {}; s.sh = []
        for where, fn, *o in m.SHOTS:
            t = s.at(*where) if isinstance(where, tuple) else s.at(where); s.sh.append([t + (o[0].get('lead', -.1) if o else -.1), fn, (o[0] if o else {})])
        s.sh[0][0] = 0; s.n = int(round(s.end * FPS))
    def at(s, line, word=None, n=0):
        """the second a line (number from 1) or a word of it is said"""
        L = s.L[line - 1]
        if word is None: return L['a']
        if word == 'end': return L['b']
        c = [t for w, t in L['said'] if w.lower().strip('.,?!"\'').startswith(word.lower())]; return c[n]
    def shot(s, t):
        i = max(j for j, q in enumerate(s.sh) if q[0] <= t + 1e-6); return i, s.sh[i], (s.sh[i + 1][0] if i + 1 < len(s.sh) else s.end)
    def words(s, F):
        for i, L in enumerate(s.L):
            if L['a'] - .1 <= F.t < L['off']:
                ink = s.m.INKS.get(i + 1, s.m.INKS.get(0, 'night')); K = s.m.__dict__.get('TOP', {}).get(i + 1, {})
                if i not in s.W: s.W[i] = Words(L, ink, **K)
                s.W[i].draw(F, F.t, cl((L['off'] - F.t) / .12))
    def frame(s, n):
        t = n / FPS; i, (a, fn, o), b = s.shot(t); F = Frame(s.art, t, s); F.s = t - a; F.d = b - a; F.p = F.s / F.d; fn(F); return F.done(boil=o.get('boil', 1.15), words=o.get('words', True))
def part(a): name, n0, n1, f = a; F = Film(name); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-threads', '1', f], stdin=subprocess.PIPE); [p.stdin.write(F.frame(n).tobytes()) for n in range(n0, n1)]; p.stdin.close(); p.wait(); return f
if __name__ == '__main__':
    sys.modules['crayon'] = sys.modules['__main__']; name, do, o = sys.argv[1:4]
    if do == 'still':
        from multiprocessing import Pool
        T = [float(x) for x in sys.argv[4:]]; F = Film(name); R = []
        for t in T: R.append(cv2.resize(F.frame(int(t * FPS)), (432, 768), interpolation=cv2.INTER_AREA)); cv2.putText(R[-1], f'{t:.1f}', (6, 760), 0, .7, (255, 255, 255), 2)
        C = min(6, len(R)); R += [np.zeros_like(R[0])] * (-len(R) % C); cv2.imwrite(o, np.vstack([np.hstack(R[i:i + C]) for i in range(0, len(R), C)]), [1, 90])
    else:
        from multiprocessing import Pool
        F = Film(name); a, b = (int(float(sys.argv[4]) * FPS), int(float(sys.argv[5]) * FPS)) if len(sys.argv) > 5 else (0, F.n); b = min(b, F.n); st = max(48, (b - a) // 24); C = [(name, x, min(b, x + st), f'{o}.{i:03d}.mp4') for i, x in enumerate(range(a, b, st))]; del F
        with Pool(4, maxtasksperchild=6) as p: fs = list(p.imap(part, C))
        open(o + '.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', o + '.txt', '-c', 'copy', o], check=True); [os.remove(f) for f in fs + [o + '.txt']]; print(o, (b - a) / FPS, 's')
