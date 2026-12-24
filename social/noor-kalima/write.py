"""Kalima: Arabic written in real ink as it is spoken. write.py <film.json> <out.mp4> [first frame] [last frame] | write.py <film.json> still <out.jpg> <sec>...
Every letter is filled along its own stroke (distance through the ink from where the pen lands), dots and marks after it, at the time the voice says the word."""
import sys, json, subprocess, pathlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; F = json.loads(open(sys.argv[1]).read()); FPS = 30; W, Hh = 1080, 1920
V = json.load(open((H / (F['voice'] + '.json')).resolve()))['words']; LEAD = F['lead']; rng = np.random.default_rng(3)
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
    A, T, G = [np.zeros((9000, PW), np.float32) for _ in range(3)]; T[:] = 1e3; y = 150; k = 0; rows = []
    for ws, wd in zip(F['lines'], F['width']):
        gold = ws[0][0] == '*'; ws = [w.lstrip('*') for w in ws]; txt = ' '.join(ws); s = 300; f = font('ArefRuqaa-Bold.ttf', s); L = lambda w, f: f.getlength(w, direction='rtl', language='ar')
        s = int(s * wd / (sum(L(w, f) for w in ws) + .16 * s * (len(ws) - 1))); f = font('ArefRuqaa-Bold.ttf', s); bs = [f.getbbox(w, direction='rtl', language='ar', anchor='ls') for w in ws]; up, dn = -min(b[1] for b in bs), max(b[3] for b in bs)
        base = y + up; x = PW / 2 + wd / 2
        for w, b in zip(ws, bs):
            im = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40)); ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), w, font=f, fill=255, direction='rtl', language='ar', anchor='ls'); m = np.array(im); o = order(m)
            a0, a1 = V[k][0] + LEAD, V[k][1] + LEAD; a0 -= .3 * (k == 0); dur = max(.38, (a1 - a0) * (1.0 if not gold else 1.1)); lab = cv2.distanceTransformWithLabels((o < 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; z = np.zeros(lab.max() + 1, np.float32); z[lab[o >= 0]] = o[o >= 0]; tt = a0 - .06 + z[lab] * dur
            px, py = int(x - L(w, f) + b[0] - 20), int(base + b[1] - 20); q = np.s_[py:py + m.shape[0], px:px + m.shape[1]]; mm = m / 255; new = mm > A[q]; A[q] = np.maximum(A[q], mm); T[q] = np.where((mm > .02) & new | (T[q] > 900), tt, T[q]); G[q] = np.maximum(G[q], mm * gold); x -= L(w, f) + .16 * s; k += 1
        rows.append((y, y + up + dn)); y += up + dn + (70 if not gold else 90)
    assert k == len(V), (k, len(V)); f = font('AmiriQuran-Regular.ttf', 330); b = f.getbbox(F['verse'], direction='rtl', language='ar', anchor='ls'); y += 330; im = Image.new('L', (PW, b[3] - b[1] + 20)); ImageDraw.Draw(im).text((PW / 2 - (b[2] + b[0]) / 2, 10 - b[1]), F['verse'], font=f, fill=255, direction='rtl', language='ar', anchor='ls'); m = np.array(im) / 255
    end = V[-1][1] + LEAD; q = np.s_[y:y + m.shape[0], :]; A[q] = m; G[q] = m; T[q] = end + .75 + (PW - np.arange(PW))[None] / PW * .9; rows.append((y, y + m.shape[0])); hh = y + m.shape[0] + 560
    return A[:hh], T[:hh], G[:hh], rows, end

A, T, G, ROWS, END = page(); PH = A.shape[0]; TOTAL = END + 6.3
# paper: long soft fibres, tooth and slow stains, and the light that rakes over them
def noise(sx, sy, amp): n = rng.standard_normal((PH // max(1, int(sy / 2)) + 3, PW // max(1, int(sx / 2)) + 3)).astype(np.float32); n = cv2.GaussianBlur(cv2.resize(n, (PW, PH), interpolation=cv2.INTER_CUBIC), (0, 0), .6); return n / n.std() * amp
fib = np.zeros((PH, PW), np.float32)
for _ in range(2600):
    p = rng.uniform((0, 0), (PW, PH)); a = rng.uniform(0, 6.3); n = 14; pts = [p]
    for _ in range(n): a += rng.normal(0, .28); p = p + 7 * np.array([np.cos(a), np.sin(a)]); pts.append(p)
    cv2.polylines(fib, [np.int32(np.array(pts) * 8)], False, float(rng.uniform(.3, 1) * rng.choice([-1, 1])), 1, cv2.LINE_AA, 3)
tooth = noise(3, 3, .5) + noise(9, 7, .6) + noise(34, 28, .5) + 1.1 * cv2.GaussianBlur(fib, (0, 0), 1); gx, gy = cv2.Sobel(tooth, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(tooth, cv2.CV_32F, 0, 1) / 8
PAPER = (.045 * (-gx - 1.2 * gy) + noise(420, 380, .012) + noise(130, 110, .006)).astype(np.float32)
HT = cv2.GaussianBlur(A, (0, 0), 9) * .75 + cv2.GaussianBlur(A, (0, 0), 3) * .25; NX, NY = cv2.Sobel(HT, cv2.CV_32F, 1, 0) * 3.4, cv2.Sobel(HT, cv2.CV_32F, 0, 1) * 3.4; LEAF = noise(60, 40, 1) * .5 + noise(15, 12, 1) * .5; EDGE = np.clip(1 - cv2.GaussianBlur(A, (0, 0), 7), 0, 1) * A; TONE = noise(70, 30, .5) + noise(22, 16, .4)

def shade():
    """The window light and the shadow of the palm outside it. They lie ON THE PAPER, in page coordinates, and do not move: the camera travels over them."""
    s = 4; o = 900; h, w = (PH + 2 * o) // s, (PW + 2 * o) // s; m = np.zeros((h, w), np.uint8); r_ = np.random.default_rng(6); y0 = -500
    while y0 < PH + 300:
        c0 = np.array([PW + 330 + r_.uniform(-60, 60) + o, y0 + o]) / s
        for q, (a0, r) in enumerate(((2.30 + r_.uniform(-.08, .08), 1350), (1.80 + r_.uniform(-.06, .06), 1500))):
            a = a0; prev = c0
            for i in range(21):
                u = i / 20; p = c0 + np.array([np.cos(a + .32 * u * u), np.sin(a + .32 * u * u)]) * r / s * u; cv2.line(m, np.int32(prev * 16), np.int32(p * 16), 255, 2, cv2.LINE_AA, 4); prev = p
                if i > 2:
                    for sd in (-1, 1): b = a + .3 * u + sd * (.85 - .4 * u); e = p + np.array([np.cos(b), np.sin(b)]) * (150 * (1 - u) ** .6 + 16); n = np.array([-np.sin(b), np.cos(b)]) * 3.0; k = p * .6 + e * .4; cv2.fillPoly(m, [np.int32(np.array([p, k + n, e, k - n]) * 16)], 255, cv2.LINE_AA, 4)
        y0 += 1500
    sh = cv2.GaussianBlur(m, (0, 0), 3.6).astype(np.float32) / 255; y, x = np.mgrid[0:h, 0:w].astype(np.float32); x = (x * s - o) / PW; y = (y * s - o) / PH; li = 1.09 - .20 * np.abs(x - .74) - .07 * y
    return sh, li, np.array([[s, 0, -o], [0, s, -o], [0, 0, 1.]])
SHADE, LIGHT, UP = shade()

# camera: x, y of the point looked at, page pixels per screen pixel, tilt, turn; smooth curve through the lines
from numpy import interp
def keys():
    K = []; k = 0; EX = [np.where(A[a:b].max(0) > .3)[0][[0, -1]] for a, b in ROWS]; mid = lambda i: sum(ROWS[i]) / 2; hold = {}
    for i, ws in enumerate(F['lines']): t0, t1 = V[k][0] + LEAD, V[k + len(ws) - 1][1] + LEAD; k += len(ws); xc = EX[i].mean(); z = max((EX[i][1] - EX[i][0]) / 880, 1.12); K += [(t0 + .12, mid(i), z * .97, xc + 26), (t1 - .05, mid(i), z, xc - 26)]
    K[0] = (K[0][0], K[0][1], .72, EX[0][1] - 250); out = [(-1, PW / 2 + 330, K[0][1] + 60, .62, .42, .06)]
    for j, (t, y, z, sx) in enumerate(K): out.append((t, sx, y + 120 * z, z, .36 + .05 * np.sin(j * .7), .028 * np.cos(j * .55)))
    v = sum(ROWS[-1]) / 2; g = max(i for i, l in enumerate(F['lines']) if l[0][0] == '*'); zm, zz = (ROWS[g][0] + ROWS[-1][1]) / 2, (ROWS[-1][1] - ROWS[g][0]) / 1520; out += [(END + .9, PW / 2, v + 120, 1.32, .12, 0), (END + 3.3, PW / 2, v + 110, 1.27, .10, 0), (END + 5.0, PW / 2, zm, zz, .05, 0), (TOTAL + 1, PW / 2, zm, zz * .985, .04, 0)]
    return np.array(out)
KEY = keys(); from scipy.interpolate import PchipInterpolator; _P = PchipInterpolator(KEY[:, 0], KEY[:, 1:]); 
def cam(t):
    r = .34; u = np.linspace(-1, 1, 25); w = np.exp(-3.5 * u * u) if t < END + 3 else np.exp(-3.5 * u * u); return (_P(np.clip(t + u * r, -1, TOTAL + 1)) * w[:, None]).sum(0) / w.sum()

def frame(t):
    cx, cy, z, tilt, roll = cam(t); f = 2600.; c, s, cr, sr = np.cos(tilt), np.sin(tilt), np.cos(roll), np.sin(roll); R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
    P = np.array([[f, 0, W / 2], [0, f, Hh / 2], [0, 0, 1]]) @ np.column_stack([R[:, 0], R[:, 1], -R[:, 0] * cx - R[:, 1] * cy + np.array([0, 0, f * z])]); wp = lambda m, b=0, fl=cv2.INTER_LINEAR: cv2.warpPerspective(m, P, (W, Hh), flags=fl, borderMode=cv2.BORDER_CONSTANT if b is not None else cv2.BORDER_REFLECT, borderValue=b or 0)
    if z > 1.5: a, g = (wp(cv2.GaussianBlur(m, (0, 0), z * .33)) for m in (A, G))
    else: a, g = wp(A, fl=cv2.INTER_CUBIC), wp(G)
    a = np.clip(a, 0, 1); tm = wp(T, 1e3); age = t - tm; on = a * np.clip(age / .05 + .5, 0, 1); pap, nx, ny, ed, tone = wp(PAPER, None), wp(NX), wp(NY), wp(EDGE), wp(TONE)
    yy, xx = np.mgrid[0:Hh, 0:W].astype(np.float32); sh, light = (cv2.warpPerspective(m, P @ UP, (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for m in (SHADE, LIGHT)); light = light * (1 - .24 * sh); warm = np.stack([light, light * (.985 + .005 * sh), light * (.93 + .05 * sh)], -1)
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
    for a, b, s in F['say']:
        t0, t1 = V[a][0] + LEAD - .05, (V[b][0] if b < len(V) else V[-1][1] + .5) + LEAD - .05; al = float(ease((t - t0) / .22) * ease((t1 - t) / .16))
        if al > 0: put(s, 1480 + int(14 * (1 - ease((t - t0) / .3))), 58, al)
    al = float(ease((t - END - 1.5) / .6) * ease((END + 4.0 - t) / .5))
    if al > 0: put(F['verse_en'], 1420, 58, al); put(F['ref'], 1500, 38, al, 500, '#4C5022')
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
