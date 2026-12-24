"""Kalima: Arabic written in real ink as it is spoken. write.py <film.json> <out.mp4> [first frame] [last frame] | write.py <film.json> still <out.jpg> <sec>...
The film's json (made by film.py) is a list of rows: words with their times, a small picture drawn by the same pen, or a Qur'an verse that a real reciter reads.
Every letter is filled along its own stroke (distance through the ink from where the pen lands), dots and marks after it, at the time the voice says the word."""
import sys, json, subprocess, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; F = json.loads(open(sys.argv[1]).read()); FPS = 30; W, Hh = 1080, 1920
sys.path.insert(0, str(H)); import sketches; rng = np.random.default_rng(3)
hexa = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
INK, OLIVE, GOLD, LINEN = map(hexa, ('#2b2f0f', '#4C5022', '#EDAD33', '#F8F2E5')); ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1))
font = lambda n, s: ImageFont.truetype(str(H / n), s)
PW = 2200; X1 = PW / 2 + 590

def order(m):
    """0..1 along the pen's way through one word; right to left, marks just after the letter under them"""
    n, L, st, _ = cv2.connectedComponentsWithStats((m > 90).astype(np.uint8), connectivity=8); big = max(st[i][4] for i in range(1, n)); out = np.full(m.shape, -1, np.float32); body, marks = [], []
    for i in range(1, n):
        (body if st[i][4] > .09 * big and st[i][3] > .28 * m.shape[0] or st[i][4] > .45 * big else marks).append(i)
    body.sort(key=lambda i: -(st[i][0] + st[i][2])); t = 0.; k3, kx = np.ones((3, 3), np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    for i in body:
        c = (L == i).astype(np.uint8); ys, xs = np.nonzero(c); j = np.argmax(xs - .8 * ys); f = np.zeros_like(c); f[ys[j], xs[j]] = 1; d = np.full(m.shape, -1, np.int32); d[f > 0] = 0; s = 0
        while True:
            s += 1; g = cv2.dilate(f, kx if s % 2 else k3) & c
            if not (g ^ f).any(): break
            d[(g ^ f) > 0] = s; f = g
        out[c > 0] = t + d[c > 0]; t += s * .92
    for i in marks:
        c = L == i; x = st[i][0] + st[i][2] / 2; near = out[:, max(0, int(x) - 8):int(x) + 9]; near = near[near >= 0]; b = (near.max() if len(near) else t) + .06 * t
        ys, xs = np.nonzero(c); out[c] = b + (xs.max() - xs) * 1.2
    return out / max(out.max(), 1)

def page():
    A, T, G = [np.zeros((22000, PW), np.float32) for _ in range(3)]; T[:] = 1e3; y = 150; rows = []
    def ink(m, tt, g, px, py): q = np.s_[py:py + m.shape[0], px:px + m.shape[1]]; new = m > A[q]; A[q] = np.maximum(A[q], m); T[q] = np.where((m > .02) & new | (T[q] > 900), tt, T[q]); G[q] = np.maximum(G[q], m * g)
    for r in F['rows']:
        if 'draw' in r:
            m, o, g, lo = sketches.draw(getattr(sketches, r['draw'])(), r.get('size', 1.)); t0, t1 = r['t']; y += r.get('up', 20); ink(m, t0 + o * (t1 - t0), g / np.maximum(m, .01), int(PW / 2 - m.shape[1] / 2), y); rows.append((y, y + m.shape[0])); y += m.shape[0] + 60; continue
        if 'verse' in r:
            t0, t1 = r['t']; f = font('AmiriQuran-Regular.ttf', r['size']); y += 150; y0 = y; L = [len(l) for l in r['verse']]; t = t0
            for l, n in zip(r['verse'], L):
                b = f.getbbox(l, direction='rtl', language='ar', anchor='ls'); im = Image.new('L', (PW, b[3] - b[1] + 20)); ImageDraw.Draw(im).text((PW / 2 - (b[2] + b[0]) / 2, 10 - b[1]), l, font=f, fill=255, direction='rtl', language='ar', anchor='ls'); m = np.array(im) / 255; dur = (t1 - t0) * n / sum(L); wl = b[2] - b[0]; r['width'] = max(r.get('width', 0), wl); ink(m, t + ((PW / 2 + wl / 2 - np.arange(PW)) / wl).clip(0, 1)[None] * dur * .94 + 0 * m, 1, 0, y); y += m.shape[0] + 40; t += dur
            rows.append((y0, y - 40)); y += 170; continue
        ws, gold = [x[0] for x in r['words']], r.get('gold', 0); s = 300; fo = lambda w, s: font('../noor-story/Amiri-Bold.ttf', int(s * .8)) if w == 'ﷺ' else font('ArefRuqaa-Bold.ttf', s); L = lambda w, s: fo(w, s).getlength(w, direction='rtl', language='ar')
        s = int(s * r['width'] / (sum(L(w, s) for w in ws) + .16 * s * (len(ws) - 1))); bs = [fo(w, s).getbbox(w, direction='rtl', language='ar', anchor='ls') for w in ws]; up, dn = -min(b[1] for b in bs), max(b[3] for b in bs)
        base = y + up; x = PW / 2 + r['width'] / 2
        for (w, a0, a1), b in zip(r['words'], bs):
            im = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40)); ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), w, font=fo(w, s), fill=255, direction='rtl', language='ar', anchor='ls'); m = np.array(im); o = order(m)
            dur = max(.38, (a1 - a0) * (1.0 if not gold else 1.1)); lab = cv2.distanceTransformWithLabels((o < 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; z = np.zeros(lab.max() + 1, np.float32); z[lab[o >= 0]] = o[o >= 0]
            ink(m / 255, a0 - .06 + z[lab] * dur, gold, int(x - L(w, s) + b[0] - 20), int(base + b[1] - 20)); x -= L(w, s) + .16 * s
        rows.append((y, y + up + dn)); y += up + dn + (70 if not gold else 90)
    hh = y + 700; return A[:hh], T[:hh], G[:hh], rows

A, T, G, ROWS = page(); PH = A.shape[0]; TOTAL = F['total']
# paper: long soft fibres, tooth and slow stains, and the light that rakes over them
def noise(sx, sy, amp): n = rng.standard_normal((PH // max(1, int(sy / 2)) + 3, PW // max(1, int(sx / 2)) + 3)).astype(np.float32); n = cv2.GaussianBlur(cv2.resize(n, (PW, PH), interpolation=cv2.INTER_CUBIC), (0, 0), .6); return n / n.std() * amp
fib = np.zeros((PH, PW), np.float32)
for _ in range(PH // 2):
    p = rng.uniform((0, 0), (PW, PH)); a = rng.uniform(0, 6.3); n = 14; pts = [p]
    for _ in range(n): a += rng.normal(0, .28); p = p + 7 * np.array([np.cos(a), np.sin(a)]); pts.append(p)
    cv2.polylines(fib, [np.int32(np.array(pts) * 8)], False, float(rng.uniform(.3, 1) * rng.choice([-1, 1])), 1, cv2.LINE_AA, 3)
tooth = noise(3, 3, .5) + noise(9, 7, .6) + noise(34, 28, .5) + 1.1 * cv2.GaussianBlur(fib, (0, 0), 1); gx, gy = cv2.Sobel(tooth, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(tooth, cv2.CV_32F, 0, 1) / 8
PAPER = (.045 * (-gx - 1.2 * gy) + noise(420, 380, .012) + noise(130, 110, .006)).astype(np.float32)
HT = cv2.GaussianBlur(A, (0, 0), 9) * .75 + cv2.GaussianBlur(A, (0, 0), 3) * .25; NX, NY = cv2.Sobel(HT, cv2.CV_32F, 1, 0) * 3.4, cv2.Sobel(HT, cv2.CV_32F, 0, 1) * 3.4; LEAF = noise(60, 40, 1) * .5 + noise(15, 12, 1) * .5; EDGE = np.clip(1 - cv2.GaussianBlur(A, (0, 0), 7), 0, 1) * A; TONE = noise(70, 30, .5) + noise(22, 16, .4)

# A row of palms outside the window, one after the other down the sheet. Each is built in space (trunk, crown, fronds with their leaflets), the wind bends it, and the sun throws its shadow on the paper.
# The shadow lives in page coordinates: the camera travels over it, only the wind moves it.
SC, SO = 3, 500; CROWN = np.array([1500., 1330.]); STEP = 4300; GA = np.pi * (3 - 5 ** .5); _r = np.random.default_rng(11)
FRONDS = [dict(az=i * GA + _r.uniform(-.12, .12), el=1.25 - 1.75 * (i / 15) ** .85, L=1720 * _r.uniform(.88, 1.06) * (.62 + .38 * min(1, i / 5)), ph=_r.uniform(0, 6.3), sag=_r.uniform(.85, 1.15)) for i in range(16)]
def wind(t, x=0.): return .55 + .45 * np.sin(.9 * t - x) * np.sin(.37 * t + 1 - .4 * x) + .28 * np.sin(1.9 * t - 1.6 * x + .5)
def sunny(p): return np.stack([p[..., 0] + .34 * p[..., 2], p[..., 1] * .92 - .42 * p[..., 2]], -1)  # where the sun puts a point of the tree on the sheet
def palm(t, cy):
    """the shadow round height cy of the sheet, and where that piece starts"""
    y0 = int(max(0, cy - 4200) // SC) * SC; h, w = (min(PH + 2600 - y0, 8400) + 2 * SO) // SC, (PW + 2 * SO) // SC; m = np.zeros((h, w), np.uint8)
    for k in range(int((y0 - 1330) // STEP) - 1, int((y0 + 8400) // STEP) + 1):
        if k >= 0: tree(m, t + 7.3 * k, np.array([0., k * STEP - y0]), 1 if k % 2 == 0 else -1)
    return cv2.GaussianBlur(m, (0, 0), 2.1).astype(np.float32) / 255, y0
def tree(m, t, at, side):
    def q(P): P = P + at; P = P if side > 0 else np.stack([PW + 160 - P[..., 0], P[..., 1]], -1); return np.int32(np.round((P + SO) / SC * 16))
    FOOT = np.array([2760., CROWN[1] + 4300.]); g = wind(t); sway = np.array([44 * g, 12 * g]); top = CROWN + sway
    u = np.linspace(0, 1, 60)[:, None]; mid = (CROWN + FOOT) / 2 + np.array([-60, 0]); base = (1 - u) ** 2 * CROWN + 2 * u * (1 - u) * mid + u ** 2 * FOOT + (1 - u) ** 2 * sway; d = np.gradient(base, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1); wd = (37 + 26 * u + 5 * (np.arange(60)[:, None] % 2)) * (1 + .5 * np.exp(-u * 22)); cv2.fillPoly(m, [q(np.vstack([base + n * wd, (base - n * wd)[::-1]]))], 255, cv2.LINE_AA, 4)
    cv2.circle(m, tuple(int(v) for v in q(top)), int(74 / SC * 16), 255, -1, cv2.LINE_AA, 4)
    for f in FRONDS:
        gl = wind(t - .25 * np.cos(f['az']), f['ph'] * .25); N = 38; v = np.linspace(0, 1, N); az = f['az'] + (.21 * gl + .045 * np.sin(1.4 * t + f['ph'])) * -np.sin(f['az'] - .3) * v ** 1.3; el = f['el'] - (1.15 * f['sag']) * v ** 1.5 + (.20 * gl * np.cos(f['az'] - .3) + .05 * np.sin(1.7 * t + f['ph'])) * v  # the wind blows from the left; tips move most
        T3 = np.stack([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)], 1); R = np.vstack([[0, 0, 0], np.cumsum(T3, 0)[:-1]]) * f['L'] / N; S = np.cross(T3, [0, 0, 1.]); S /= np.linalg.norm(S, axis=1)[:, None]; U = np.cross(S, T3); P2 = sunny(R) + top
        for i in range(N - 1): cv2.line(m, tuple(int(x) for x in q(P2[i])), tuple(int(x) for x in q(P2[i + 1])), 255, max(1, int((15 - 11 * v[i]) / SC)), cv2.LINE_AA, 4)
        for i in range(5, N):
            k = v[i]; ln = 330 * np.sin(np.pi * min(1, .16 + .80 * k ** .8)) ** .7 * (f['L'] / 1720)
            for sd in (-1, 1):
                fl = .06 * np.sin(5.2 * t + i * .5 + f['ph'] + sd) * (.4 + gl); a = .95 - .50 * k; D = T3[i] * np.cos(a) + S[i] * sd * np.sin(a) + U[i] * (.30 + fl); D /= np.linalg.norm(D); A0 = R[i]; B = A0 + D * ln * .5; C = A0 + D * ln + np.array([0, 0, -ln * .30]) + S[i] * sd * fl * 60
                a2, b2, c2 = (sunny(x) + top for x in (A0, B, C)); e = c2 - a2; e = np.array([-e[1], e[0]]) / (np.linalg.norm(e) + 1e-6) * 9.5; cv2.fillPoly(m, [q(np.array([a2 + e * .3, b2 + e, c2, b2 - e, a2 - e * .3]))], 255, cv2.LINE_AA, 4)
y_, x_ = np.mgrid[0:(PH + 2 * SO) // SC, 0:(PW + 2 * SO) // SC].astype(np.float32); LIGHT = 1.10 - .16 * np.abs((x_ * SC - SO) / PW - .6) - .05 * (y_ * SC - SO) / PH; UP = lambda y0=0: np.array([[SC, 0, -SO], [0, SC, y0 - SO], [0, 0, 1.]])

# camera: x, y of the point looked at, page pixels per screen pixel, tilt, turn; smooth curve through the lines
from numpy import interp
def keys():
    K = []; mid = lambda i: sum(ROWS[i]) / 2; j = 0; pz = 0; ex = [(PW / 2, r.get('width', 1000)) for r in F['rows']]
    for i, r in enumerate(F['rows']):
        if 'draw' in r: continue
        t0, t1 = r['t']; dr = 'draw' in F['rows'][min(i + 1, len(ROWS) - 1)]; tl = .36 + .05 * np.sin(j * .7); ro = .028 * np.cos(j * .55); wd = r.get('width', 1240)
        if 'verse' in r: h = ROWS[i][1] - ROWS[i][0]; z = max(1.42, h / 900, wd / 880); K += [(t0 - .1, PW / 2, mid(i) + 110, z, .14, 0), (t1 + .5, PW / 2, mid(i) + 100, z * .96, .11, 0)]
        else:
            z = max(wd / 880, 1.12, .93 * pz); pz = wd / 880; y1 = mid(i)
            if dr: a, b = ROWS[i][0], ROWS[i + 1][1]; y1 = (a + b) / 2 + 30; z1 = max(z, 1.22, (b - a) / 860); d1 = F['rows'][i + 1]['t'][1]
            else: z1 = z; d1 = t1
            K += [(t0 + .12, PW / 2 + 26, (mid(i) + 120 * z) if not dr else .2 * mid(i) + .8 * y1 + 120 * z1, z * .97 if not dr else z1 * .985, tl if not dr else .26, ro)]
            K += [(max(t1, d1) - .05, PW / 2 - 26, y1 + 120 * z1, z1, tl if not dr else .2, ro)]
        j += 1
    out = [(-1, PW / 2 + 330, K[0][2] - 60, .62, .42, .06), (K[0][0], ROWS and PW / 2 + F['rows'][0].get('width', 1000) / 2 - 250, K[0][2], .72, .4, .03)] + K[1:]; n = F['tail']; a, b = ROWS[-n][0], ROWS[-1][1]; e = F['end']; zz = max((b - a) / 1180, 1.5, F['rows'][-1].get('width', 0) / 860)
    out += [(e + 1.6, PW / 2, (a + b) / 2 + 130, zz, .05, 0), (TOTAL + 1, PW / 2, (a + b) / 2 + 130, zz * .975, .04, 0)]; k = [out[0]]
    for o in out[1:]:
        if o[0] - k[-1][0] > .3: k.append(o)
        else: k[-1] = (k[-1][0],) + tuple((x + y) / 2 for x, y in zip(k[-1][1:], o[1:]))
    return np.array(k)
KEY = keys(); from scipy.interpolate import PchipInterpolator; _P = PchipInterpolator(KEY[:, 0], KEY[:, 1:]); 
def cam(t):
    r = .34; u = np.linspace(-1, 1, 25); w = np.exp(-3.5 * u * u); return (_P(np.clip(t + u * r, -1, TOTAL + 1)) * w[:, None]).sum(0) / w.sum()

def frame(t):
    cx, cy, z, tilt, roll = cam(t); f = 2600.; c, s, cr, sr = np.cos(tilt), np.sin(tilt), np.cos(roll), np.sin(roll); R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
    P = np.array([[f, 0, W / 2], [0, f, Hh / 2], [0, 0, 1]]) @ np.column_stack([R[:, 0], R[:, 1], -R[:, 0] * cx - R[:, 1] * cy + np.array([0, 0, f * z])]); wp = lambda m, b=0, fl=cv2.INTER_LINEAR: cv2.warpPerspective(m, P, (W, Hh), flags=fl, borderMode=cv2.BORDER_CONSTANT if b is not None else cv2.BORDER_REFLECT, borderValue=b or 0)
    if z > 1.5: a, g = (wp(cv2.GaussianBlur(m, (0, 0), z * .33)) for m in (A, G))
    else: a, g = wp(A, fl=cv2.INTER_CUBIC), wp(G)
    a = np.clip(a, 0, 1); tm = wp(T, 1e3); age = t - tm; on = a * np.clip(age / .05 + .5, 0, 1); pap, nx, ny, ed, tone = wp(PAPER, None), wp(NX), wp(NY), wp(EDGE), wp(TONE)
    yy, xx = np.mgrid[0:Hh, 0:W].astype(np.float32); pm, y0 = palm(t, cy); sh, light = (cv2.warpPerspective(m, P @ u, (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for m, u in ((pm, UP(y0)), (LIGHT, UP()))); light = light * (1 - .25 * sh); warm = np.stack([light, light * (.985 + .005 * sh), light * (.93 + .05 * sh)], -1)
    col = (LINEN[None, None] * .985 + pap[..., None]) * warm; wet = np.exp(-np.clip(age, 0, 9) / .85) * on
    # a wet stroke darkens the paper round it, then dries a little lighter with a darker rim
    soak = cv2.GaussianBlur(wet, (0, 0), 7 / z) * (1 - on); col *= (1 - .10 * soak)[..., None]; dens = np.clip(.90 + .05 * tone + .09 * ed + .1 * wet, 0, 1); ink = INK[None, None] * (1 + .55 * (1 - wet) * (.5 + .3 * tone))[..., None] * light[..., None]; k = (on * dens * (1 - g))[..., None]; col = col * (1 - k) + ink * k
    # light on the wet ink
    vx, vy = (xx - W * .72) / W, (yy - Hh * .1) / Hh; hx, hy = -.42 * vx - .16, -.5 * vy - .30; sp = np.exp(-((nx - hx) ** 2 + (ny - hy) ** 2) / .018); col += (wet * (1 - g) * sp * .85)[..., None] * np.array([1, .97, .9], np.float32)
    # gold leaf: base, crinkle, and a sheen that travels
    if g.max() > 0:
        lf = wp(LEAF); d = .34 * (nx * .9 - ny * 1.1) + .20 * lf; sw = np.exp(-((xx * .8 + yy * .45) / 700 - ((t * .55) % 3.6) + .5 + .10 * lf) ** 2 / .035); gl = GOLD[None, None] * (.80 + .42 * np.clip(d, -1, 1))[..., None] * (.55 + .45 * light)[..., None]; gl += np.clip(d - .12, 0, 1)[..., None] * np.array([.5, .42, .22], np.float32) + (sw * .34)[..., None] * np.array([1, .9, .62], np.float32); k = (on * g / np.maximum(a, .01))[..., None]; k = np.clip(k, 0, 1); sd = cv2.GaussianBlur(on * g, (0, 0), 5 / z); sd = np.roll(sd, (4, -4), (0, 1)) * (1 - on); col *= (1 - .22 * sd)[..., None]; col = col * (1 - k) + gl * k
    col = np.clip(col, 0, 1.2); depth = (yy - Hh * .43) / Hh * np.sin(tilt) * 9  # the lens: only the line being written is sharp
    b1 = cv2.resize(cv2.GaussianBlur(cv2.resize(col, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 3.2), (W, Hh)); q = np.clip(np.abs(depth) - .32, 0, 1)[..., None]; col = col * (1 - q) + b1 * q
    return np.clip(col, 0, 1)

BR = str(H / 'Bricolage.ttf')
def words(img, t):
    d = None
    def put(s, y, size, al, wt=600, c='#353914'):
        f = ImageFont.truetype(BR, size); f.set_variation_by_axes([{b'Weight': wt, b'Width': 100}.get(x['name'], min(size, 96)) for x in f.get_variation_axes()]); l = Image.new('L', (W, size * 2)); ImageDraw.Draw(l).text((W / 2, size), s, font=f, fill=255, anchor='mm'); m = np.array(l, np.float32) / 255 * al; q = np.s_[y - size:y + size]; glow = cv2.GaussianBlur(m, (0, 0), 16)[..., None] * 1.0; img[q] = img[q] + (LINEN - img[q]) * np.clip(glow, 0, .8); img[q] = img[q] * (1 - m[..., None]) + hexa(c) * m[..., None]
    for t0, t1, s, *ref in F['say']:
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .16)); L = s.split('|')
        if al > 0:
            for i, l in enumerate(L): put(l, 1480 + 72 * i + int(14 * (1 - ease((t - t0) / .3))), 54, al)
            if ref: put(ref[0], 1486 + 72 * len(L), 38, al, 500, '#4C5022')
    return img
def final(t): return (words(frame(t), t) * 255 + rng.normal(0, 1.1, (Hh, W, 1))).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    print('page', PH, 'rows', ROWS, 'total', round(TOTAL, 2), flush=True)
    if sys.argv[2] == 'still':
        fr = [cv2.resize(final(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sys.argv[4:]]; n = 5; fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=92)
    else:
        N = round(TOTAL * FPS); a, b = int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else N; p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(final(i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[2], a, min(b, N))
