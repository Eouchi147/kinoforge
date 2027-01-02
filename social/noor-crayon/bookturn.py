"""A finished picture book read aloud while its pages turn (wide film, 1920x1080).   bookturn.py <film> still <out.jpg> <seconds...>  |  film <out.mp4> [from to]
The pages are the print pages, untouched. The book lies on a table drawn with crayon; each page bends like paper when it turns; a crayon line goes under every word while it is read; the camera leans towards the page that is read.
films/<film>.py: READ, TURN, PAGES, FOCUS, COVER, BACK, LAST ; words: wordbox.py ; reading: voice.py"""
import importlib.util, json, math, os, subprocess, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('STORY', '/home/user/build/story'); FPS = 24; W, H = 1920, 1080
S = SW = 1150; CW, CH = 3480, 1560; X0, Y0 = CW // 2, (CH - S) // 2; BASE = 900 / S   # the page on the large canvas (S high, SW wide: RATIO in films/<film>.py, 1 = square); the spine; the scale at zoom 1
cl = lambda x: min(1., max(0., x)); ease = lambda x: cl(x) ** 2 * (3 - 2 * cl(x)); ease5 = lambda x: (lambda q: q * q * q * (q * (6 * q - 15) + 10))(cl(x))
class Book:
    def __init__(s, name):
        global SW
        m = {}; exec(open(f'{HERE}/films/{name}.py').read(), m); s.m = m; SW = round(S * m.get('RATIO', 1)); s.name = name; J = json.load(open(f'{ROOT}/{m["BOOK"]}/{name}.json')); s.L = J['lines']; s.end = J['end']; s.n = int(round(s.end * FPS)); s.pg = os.environ.get('PAGES', '/tmp/w1/book'); s.cache = {}; s.words = json.load(open(f'{ROOT}/{m["BOOK"]}/{name}-words.json')); s.rg = np.random.default_rng(3)
        g = s.rg.normal(size=(700, 900)).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), 1.1); s.grain = g / g.std()
        last = m['LAST']; s.spreads = [('end', 1)] + [(p, p + 1) for p in range(2, last, 2)]   # 0 = the cover open on page 1
        # the turns: [from, to, number of the spread that lies open after it]
        s.turns = []; k = 0   # k = number of the spread
        for ln, kind in m['TURN']:
            b = s.L[ln - 1]['b']
            if kind == 'o':
                s.turns.append([b + .7, b + 2.3, 0, 'open'])
                for a in m.get('OPEN', [4.15]): k += 1; s.turns.append([b + a, b + a + 1.15, k, ''])   # OPEN: when the first pages turn by themselves, seconds after the title is read
            elif kind == 'e': s.turns.append([b + 2.1, b + 3.8, None, 'close'])
            else: k += 1; a = b + (m['WAIT']['g'] - 1.75 if kind == 'g' else s.m['PAUSE'].get(ln, 2.55) - 1.75); s.turns.append([a, a + 1.15, k, ''])
        # every printed word with the second it is said
        said = [(w, t) for l in s.L[m['TITLE']:] for w, t in l['show']]; printed = [(int(p), *w) for p in sorted(s.words, key=int) for w in s.words[p]]; assert len(said) == len(printed), (len(said), len(printed)); ends = [l['b'] for l in s.L[m['TITLE']:] for _ in l['show']]; s.W = {}
        for i, ((w, t), (p, wd, x0, x1, y)) in enumerate(zip(said, printed)): t1 = min(said[i + 1][1] if i + 1 < len(said) else 1e9, ends[i] + .05, t + .7 if wd != 'ﷺ' else 1e9); s.W.setdefault(p, []).append((t - .04, max(t + .12, t1), x0, x1, y))
        s.camera()
    def page(s, p):
        if p not in s.cache:
            if p == 'end': im = s.page(s.m['PAPER']).copy()
            elif p == 'cover': im = s.cover(1)
            elif p == 'back': im = s.cover(0)
            else: im = cv2.resize(cv2.imread(f'{s.pg}/q-{p:02d}.png'), (SW, S), interpolation=cv2.INTER_AREA)
            s.cache[p] = im
            while len(s.cache) > 12: s.cache.pop(next(iter(s.cache)))
        return s.cache[p]
    def cover(s, right): c = cv2.imread(f'{s.pg}/cover.png'); h, w = c.shape[:2]; k = round(h * SW / S); c = c[:, w - k:] if right else c[:, :k]; return cv2.resize(c, (SW, S), interpolation=cv2.INTER_AREA)
    def table(s):
        """the table: boards drawn with crayon, stroke beside stroke"""
        if not hasattr(s, 'tab'):
            r = np.random.default_rng(11); n = lambda sx, sy, k=1: (lambda a: a / a.std())(cv2.resize(cv2.GaussianBlur(r.normal(size=(CH // k, CW // k)).astype(np.float32), (0, 0), sigmaX=sx / k, sigmaY=sy / k), (CW, CH)))
            g = .55 * n(70, 1.3) + .5 * n(26, 1.0) + .45 * n(160, 5) + .5 * n(300, 60, 4); yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); wv = 9 * n(500, 90, 4) + 7 * np.sin(xx / 330 + yy / 170); g = cv2.remap(g, xx, yy + wv, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); g /= g.std()
            B = 312; off = 78; row = ((yy + off) // B).astype(int); tone = np.float32([.0, .5, -.45, .25, -.2, .4, -.1])[row % 7]; d = np.abs((yy + off) % B - B + 4 + 1.6 * np.sin(xx / 90 + row)); seam = np.exp(-(d / 3.4) ** 2) * (1 + .3 * n(20, 2)); gr = np.tile(s.grain, (3, 4))[:CH, :CW]
            v = 1 - .36 * np.clip(np.hypot((xx - X0) / (CW * .56), (yy - CH * .46) / (CH * .74)), 0, 1.3) ** 2; s.tab = np.clip(np.float32([52, 92, 150]) * (1 + .13 * np.clip(g, -2.4, 2.6) + .1 * tone + .05 * gr)[..., None] * v[..., None] * (1 - .5 * np.clip(seam, 0, 1.2))[..., None], 0, 255).astype(np.float32)
        return s.tab
    def shade(s):
        """the soft valley at the spine and the roundness of the pages"""
        d = np.arange(SW, dtype=np.float32) / S; return 1 - .34 * np.exp(-d / .022) - .13 * np.exp(-d / .085) + .025 * np.exp(-((d - .2) / .11) ** 2)
    def flat(s, left, right, done):
        """the open book seen from above; left/right = pages or None (nothing there); done 0..1 = how far we are in the book"""
        L, R = left is not None, right is not None; im = s.table().copy()
        if L and not R: s.card(im)
        x0, x1 = X0 - (SW + 16 if L else 0), X0 + (SW + 16 if R else 0); sh = np.zeros((CH, CW), np.float32); cv2.rectangle(sh, (x0 - 4, Y0 + 2), (x1 + 16, Y0 + S + 34), 1, -1); im *= (1 - .62 * cv2.blur(cv2.GaussianBlur(sh, (0, 0), 20), (1, 1)))[..., None]
        for on, a, b in ((L, X0 - SW - 16, X0), (R, X0, X0 + SW + 16)):
            if on: im[Y0 - 12:Y0 + S + 12, a:b] = np.float32([92, 52, 24]) * (1 + .09 * np.tile(s.grain, (2, 2))[:S + 24, :b - a, None])   # the boards of the cover
        sd = s.shade()
        for on, p, sg, part in ((L, left, -1, done), (R, right, 1, 1 - done)):
            if not on: continue
            n = int(round(3 + 9 * part))
            for i in range(n, 0, -1): c = (196, 222, 236) if i % 2 else (150, 180, 200); x = X0 + sg * (SW + i - 1); cv2.line(im, (x, Y0 + i // 3), (x, Y0 + S + i // 3), c, 1); cv2.line(im, (X0, Y0 + S + i // 3), (x, Y0 + S + i // 3), c, 1)
            a = s.page(p).astype(np.float32) if p not in ('cover', 'back') else s.page(p).astype(np.float32); v = (sd if sg > 0 else sd[::-1]) if p not in ('cover', 'back') else 1 - .0 * sd; a = a * np.broadcast_to(v, (S, SW))[..., None]; X = X0 if sg > 0 else X0 - SW; im[Y0:Y0 + S, X:X + SW] = a
        return im
    def card(s, im):
        """the card that lay under the book: the sign of the house and its address"""
        if not hasattr(s, 'cd'):
            from PIL import Image, ImageDraw, ImageFont
            w, h = 760, 560; c = np.full((h, w, 3), (226, 242, 248), np.float32) * (1 + .018 * np.tile(s.grain, (1, 2))[:h, :w, None]); g = cv2.imread(f'{HERE}/../noor-tales/logo.png', -1).astype(np.float32); g = cv2.resize(g, (470, int(470 * g.shape[0] / g.shape[1])), interpolation=cv2.INTER_AREA); a = g[..., 3:] / 255; y, x = 84, (w - 470) // 2; c[y:y + g.shape[0], x:x + 470] = c[y:y + g.shape[0], x:x + 470] * (1 - a) + g[..., :3] * a
            ft = ImageFont.truetype(f'{HERE}/../noor-tales/Fraunces.ttf', 58); ft.set_variation_by_axes([58, 650, 0, 0][:len(ft.get_variation_axes())]); im2 = Image.new('L', (w, 90)); ImageDraw.Draw(im2).text((w / 2, 40), 'noorcodex.com', font=ft, fill=255, anchor='mm'); k = np.asarray(im2, np.float32)[..., None] / 255; yy = h - 150; c[yy:yy + 90] = c[yy:yy + 90] * (1 - k) + np.float32([20, 57, 53]) * k
            s.cd = np.dstack([c, np.ones((h, w), np.float32)])
        h, w = s.cd.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), -3.2, 1); M[:, 2] += (X0 + SW * .5 - w / 2, CH * .5 - h / 2); o = cv2.warpAffine(s.cd, M, (CW, CH), flags=cv2.INTER_LINEAR); k = o[..., 3:]; M[:, 2] += (7, 13); sh = cv2.GaussianBlur(cv2.warpAffine(s.cd[..., 3], M, (CW, CH)), (0, 0), 11)[..., None]; im *= 1 - .5 * sh * (1 - k); im *= 1 - k; im += o[..., :3] * k
    def turning(s, im, front, back, u, stiff):
        """a page in the air, 0..1 from right to left. Each band of rows has its own moment, so that the lower corner leads"""
        B = 4; n = 56; sg = (np.arange(n + 1) / n).astype(np.float32); D = 3.4 * S; mx = np.zeros((CH, CW), np.float32); my = mx.copy(); li = mx.copy(); sd = np.zeros((CH, CW), np.int8); shd = mx.copy(); cols = np.arange(CW, dtype=np.float32)
        for y0 in range(0, CH, B):
            yc = y0 + B / 2; q = cl((yc - Y0) / S); lead = 0 if stiff else .10 * (1 - q); th = math.pi * ease5(cl((u * 1.1 - lead) if not stiff else u)); bend = 0 if stiff else 1.25 * math.sin(th) ** .8 if 0 < th < math.pi else 0; ph = np.clip(th + bend * (sg - .42) * (1 if th < 9 else 1), -.02, math.pi + .02); dx = np.cos(ph[:-1] + np.diff(ph) / 2) / n; dz = np.sin(ph[:-1] + np.diff(ph) / 2) / n; x = np.concatenate([[0], np.cumsum(dx)]) * SW; z = np.maximum(0, np.concatenate([[0], np.cumsum(dz)])) * SW; pr = D / (D - z); X = X0 + x * pr
            # which piece of the page is seen in each column (the highest one)
            best = np.full(CW, -1., np.float32); ss = np.zeros(CW, np.float32); zz = ss.copy(); pp = ss.copy(); fr = np.zeros(CW, np.int8)
            for i in range(n):
                a, b = X[i], X[i + 1]; lo, hi = (a, b) if a < b else (b, a); c0, c1 = max(0, int(math.ceil(lo))), min(CW - 1, int(math.floor(hi)))
                if c1 < c0: continue
                t = (cols[c0:c1 + 1] - a) / (b - a); zi = z[i] + (z[i + 1] - z[i]) * t; k = zi > best[c0:c1 + 1]; w = slice(c0, c1 + 1); best[w] = np.where(k, zi, best[w]); ss[w] = np.where(k, sg[i] + t / n, ss[w]); pp[w] = np.where(k, ph[i], pp[w]); fr[w] = np.where(k, 1 if b > a else -1, fr[w])
            on = best >= 0; P = D / (D - np.maximum(best, 0)); cy = CH / 2; rows = np.arange(y0, min(CH, y0 + B), dtype=np.float32)[:, None]; v = ((rows + .2 * np.maximum(best, 0) - cy) / P + cy - Y0) / S; ok = on & (v >= 0) & (v <= 1); r = slice(y0, min(CH, y0 + B)); mx[r] = np.where(fr > 0, ss, 1 - ss) * (SW - 1); my[r] = v * (S - 1); sd[r] = np.where(ok, fr, 0)
            nl = np.where(fr > 0, .34 * np.sin(pp) * -1 + .94 * np.cos(pp), .34 * np.sin(pp) - .94 * np.cos(pp)); li[r] = (.42 + .58 * np.clip(nl, 0, 1) / .94)
            hgt = z.max() / S
            if Y0 - 10 < yc < Y0 + S + 30 and hgt > .005:
                lo, hi = X0 + x.min() * 1.0, X0 + x.max() * 1.0 + .22 * z.max(); shd[r, max(0, int(lo)):min(CW, int(hi) + 1)] = .5
        hh = math.sin(math.pi * ease5(u)); sh = cv2.GaussianBlur(shd, (0, 0), 10 + 46 * hh); im *= (1 - sh * (1 - .35 * hh))[..., None]
        for side, tex in ((1, front), (-1, back)):
            k = sd == side
            if not k.any(): continue
            ys = np.flatnonzero(k.any(1)); xs = np.flatnonzero(k.any(0)); r, c = slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1); o = cv2.remap(s.page(tex), mx[r, c], my[r, c], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); d = mx[r, c] / SW if side > 0 else 1 - mx[r, c] / SW; sp = 1 - (0 if stiff else .3) * np.exp(-d / .03); al = cv2.GaussianBlur(k[r, c].astype(np.float32), (0, 0), .8)[..., None]; im[r, c] = im[r, c] * (1 - al) + o * (li[r, c] * sp)[..., None] * al
        return im
    def state(s, t):
        """(spread that lies open, turn in the air or None)"""
        k = -1; air = None
        for a, b, n, kind in s.turns:
            if t >= b: k = n if kind != 'close' else 99
            elif t >= a: air = ((t - a) / (b - a), n, kind)
        return k, air
    def camera(s):
        m = s.m; T = np.arange(s.n) / FPS; C = np.zeros((s.n, 3)); C[:] = (X0 + SW / 2, CH / 2, 1.06); ev = []; side = {}
        for ln, l in enumerate(s.L, 1): pass
        pages = {}; i = m['TITLE']; WT = sorted((t, p) for p in s.W for (t, *_) in s.W[p])
        for a, b, n, kind in s.turns:
            if kind == 'close': ev.append((a - .1, X0, CH / 2, 1.)); ev.append((b - .5, X0 - SW * .04, CH / 2, 1.03))
            else: ev.append((a - .15, X0, CH / 2, 1.)); kind == 'open' and ev.append((b - .2, X0 + SW * .46, CH / 2, 1.16))
        box = {p: (min(w[2] for w in v), max(w[3] for w in v), min(w[4] for w in v) - .05, max(w[4] for w in v) + .025) for p, v in s.W.items()}
        def fit(p, x, y, z, both=False):
            """nothing that is printed on the page being read is cut off; both: nor on the page beside it"""
            B = [(box[q], X0 - SW if q % 2 == 0 else X0) for q in ((p, p ^ 1) if both else (p,)) if q in box]
            if not B: return x, y, z
            l, r, o, u = min(o + b[0] * S for b, o in B) - 34, max(o + b[1] * S for b, o in B) + 34, Y0 + min(b[2] for b, _ in B) * S - 26, Y0 + max(b[3] for b, _ in B) * S + 26; z = min(z, W / BASE / (r - l), H / BASE / (u - o)); w, h = W / BASE / z / 2, H / BASE / z / 2
            return min(max(x, r - w), l + w), min(max(y, u - h), o + h), z
        last = None
        for l in s.L[m['TITLE']:]:
            p = next(p for t, p in WT if t >= l['a'] - .2)
            if p != last: ev.append((l['a'] - .35, *fit(p, X0 + (-1 if p % 2 == 0 else 1) * SW * m.get('LEAN', .27), CH / 2, m.get('NEAR', 1.11), True))); last = p
        for ln, (p, u, v, z, when) in m['FOCUS'].items(): l = s.L[ln - 1]; ev.append(((l['a'] - .2) if when == 0 else l['b'] - .35 if when == 1 else l['a'] + when, *fit(p, X0 + (u - 1 if p % 2 == 0 else u) * SW, Y0 + v * S, z)))
        ev.sort(key=lambda e: e[0])
        for a, x, y, z in ev: C[T >= a] = (x, y, z)
        if 'EDGE' in m:   # near a picture the camera stays on the book: at most EDGE of the table beside it
            for j, half, size in ((0, W / 2, SW), (1, H / 2, S / 2)): e = np.maximum(0, size + m['EDGE'] - half / BASE / C[:, 2]); o = C[:, j] - (X0, CH / 2)[j]; first = s.turns[0][0] if s.turns else 0; C[:, j] = np.where((T > first + .5) & (T < s.turns[-1][0] - .1), np.clip(o, -e, e), o) + (X0, CH / 2)[j]
        # a slow push while a page is read, then everything eased
        C[:, 2] *= 1 + .012 * np.sin(T * .35); sg = .36 * FPS; r = int(4 * sg); k = np.exp(-.5 * (np.arange(-r, r + 1) / sg) ** 2); k /= k.sum(); C = np.stack([np.convolve(np.pad(C[:, j], r, 'edge'), k, 'valid') for j in range(3)], 1); s.C = C
    def pen(s, page):
        """one crayon for a whole page: red on light paper, yellow on sky and night"""
        if not hasattr(s, 'pens'): s.pens = {}
        if page not in s.pens: b = s.page(page).astype(np.float32); v = s.W[page]; b = b[int((min(w[4] for w in v) - .05) * S):int((max(w[4] for w in v) + .03) * S), int(min(w[2] for w in v) * S):int(max(w[3] for w in v) * S)]; c = np.median(b.reshape(-1, 3), 0); s.pens[page] = np.float32([44, 66, 222]) if c.mean() > 130 and c[2] > 150 else np.float32([40, 205, 255])
        return s.pens[page]
    def line(s, im, page, w, p, a=1.):
        """the crayon under one word, p of it drawn"""
        t0, t1, x0, x1, y = w; X = X0 - SW if page % 2 == 0 else X0; a0, a1 = int(X + x0 * S) - 2, int(X + x1 * S) + 3; yb = int(Y0 + y * S) + 11; wd = int((a1 - a0) * p)
        if wd < 2: return
        h = 5; r = np.random.default_rng(int(x0 * 9999) + page); off = (1.6 * np.sin(np.linspace(0, 3, a1 - a0) + r.uniform(0, 6)))[:wd]; yy = np.arange(-7, 8, dtype=np.float32)[:, None]; k = np.clip((h - np.abs(yy - off)) / 1.6, 0, 1); gy, gx = int(r.integers(0, 600)), int(r.integers(0, 500)); k = np.clip(k * (1 + .42 * s.grain[gy:gy + 15, gx:gx + wd]) - .1, 0, 1) if wd <= 400 else k; b = im[yb - 7:yb + 8, a0:a0 + wd]; col = s.pen(page); k = (k * .95 * a)[..., None]; b *= 1 - k; b += col * k
    def frame(s, i):
        t = i / FPS; k, air = s.state(t); N = len(s.spreads)
        if air is None:
            key = ('flat', k)
            if s.cache_key != key if hasattr(s, 'cache_key') else True: s.cache_key = key; s.open = s.flat(None, 'cover', 0) if k == -1 else s.flat('back', None, 1) if k == 99 else s.flat(*s.spreads[k], k / N)
            im = s.open.copy()
            if 0 < k < 99:
                nx = next((a for a, b, n, kd in s.turns if a > t), 1e9); al = cl((nx - .12 - t) / .3)
                for p in s.spreads[k]:
                    for w in s.W.get(p, []):
                        if t >= w[0] and al > 0: s.line(im, p, w, ease((t - w[0]) / max(.1, min(.4, w[1] - w[0]))), al)
        else:
            u, n, kind = air; s.cache_key = None
            if kind == 'open': im = s.flat(None, 1, 0); im = s.turning(im, 'cover', 'end', u, True)
            elif kind == 'close': im = s.flat(s.spreads[-1][0], None, 1); im = s.turning(im, s.spreads[-1][1], 'back', u, True)
            else: a, b = s.spreads[n - 1], s.spreads[n]; im = s.turning(s.flat(a[0], b[1], (n - .5) / N), a[1], b[0], u, False)
        x, y, z = s.C[min(i, s.n - 1)]; f = BASE * z; x = min(max(x, W / 2 / f), CW - W / 2 / f); y = min(max(y, H / 2 / f), CH - H / 2 / f); M = np.float32([[f, 0, W / 2 - f * x], [0, f, H / 2 - f * y]]); im = np.clip(im, 0, 255).astype(np.uint8); o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA if f < .9 else cv2.INTER_CUBIC)
        e = cl((s.end - .1 - t) / .9) * cl((t + .05) / .5); return o if e >= 1 else (o * e).astype(np.uint8)
def part(a):
    name, x, y, f = a; cv2.setNumThreads(1); B = Book(name); p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '1', f], stdin=subprocess.PIPE)
    for i in range(x, y): p.stdin.write(B.frame(i).tobytes())
    p.stdin.close(); p.wait(); return f
if __name__ == '__main__':
    name, do, o = sys.argv[1:4]
    if do == 'still':
        B = Book(name); R = []
        for t in map(float, sys.argv[4:]): R.append(cv2.resize(B.frame(int(t * FPS)), (960, 540), interpolation=cv2.INTER_AREA)); cv2.putText(R[-1], f'{t:.1f}', (8, 530), 0, .7, (255, 255, 255), 2)
        C = min(3, len(R)); R += [np.zeros_like(R[0])] * (-len(R) % C); cv2.imwrite(o, np.vstack([np.hstack(R[i:i + C]) for i in range(0, len(R), C)]), [1, 90])
    else:
        from multiprocessing import Pool
        B = Book(name); a, b = (int(float(sys.argv[4]) * FPS), int(float(sys.argv[5]) * FPS)) if len(sys.argv) > 5 else (0, B.n); st = max(48, (b - a) // 24); C = [(name, x, min(b, x + st), f'{o}.{i:03d}.mp4') for i, x in enumerate(range(a, b, st))]; del B
        with Pool(4, maxtasksperchild=6) as p: fs = list(p.imap(part, C))
        open(o + '.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', o + '.txt', '-c', 'copy', o], check=True); [os.remove(f) for f in fs + [o + '.txt']]; print(o, (b - a) / FPS, 's')
