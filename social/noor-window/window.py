"""Say This: one short prayer written with a finger on a fogged window, with a real place behind the glass.
window.py <film.json> <out.mp4> [first frame] [last frame] | window.py <film.json> still <out.jpg> <sec>...
The place is a photograph in full light range (Poly Haven, CC0), so its lamps blur into real discs of light. The glass has fog, the finger's strokes, beads along their edges,
drops that run down and clear a trail, and rain on the outside. Everything on the glass lives in glass coordinates; the camera only looks at it."""
import os, sys, json, subprocess, pathlib, itertools, numpy as np, cv2; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H / '../noor-kalima')); from pen import order
cv2.setNumThreads(2); F = json.loads(open(sys.argv[1]).read()); FPS = 30; W, Hh = 1080, 1920; TOTAL = F['total']; GW, GH = 1188, 2112; OX, OY = (GW - W) // 2, (GH - Hh) // 2
rng = np.random.default_rng(F.get('seed', 5)); ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); f32 = np.float32
blur = lambda m, s: cv2.GaussianBlur(m, (0, 0), s) if s < 9 else cv2.resize(cv2.GaussianBlur(cv2.resize(m, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), s / 8, borderType=cv2.BORDER_REPLICATE), (m.shape[1], m.shape[0]), interpolation=cv2.INTER_CUBIC)

# ---- the place behind the glass, looked at through a lens
P = F['place']; BW, BH = GW + 160, GH + 160
def view(pano, fov, yaw, pitch, flip=False):
    f = W / 2 / np.tan(np.radians(fov / 2)); y, x = np.mgrid[0:BH, 0:BW].astype(f32); x, y = (x - BW / 2) / f, (y - BH / 2) / f; c, s = np.cos(np.radians(pitch)), np.sin(np.radians(pitch)); vy, vz = y * c - s, y * s + c
    if flip: vy = -np.abs(vy)
    u = (np.degrees(np.arctan2(x, vz)) + yaw) / 360 % 1 * pano.shape[1]; v = (np.degrees(np.arctan2(vy, np.hypot(x, vz))) + 90) / 180 * pano.shape[0]
    return cv2.remap(pano, u.astype(f32), v.astype(f32), cv2.INTER_LINEAR if F.get('read') else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0), vy  # cubic draws a dark ring around a lamp
def disc(img, r):  # an open lens: every point of light becomes a disc
    n = int(np.ceil(r)) * 2 + 1; y, x = np.mgrid[:n, :n] - n // 2; d = np.hypot(x, y); k = np.clip(r - d + .5, 0, 1) * (.86 + .14 * (d / r) ** 4); return cv2.filter2D(img, -1, (k / k.sum()).astype(f32), borderType=cv2.BORDER_REPLICATE)
if 'SKY' in os.environ: P['hdr'] = os.environ['SKY'] + '/' + pathlib.Path(P['hdr']).name.replace('_8k', '')  # a folder of small skies, for tests
pano = cv2.imread(P['hdr'], cv2.IMREAD_UNCHANGED)[..., ::-1].astype(f32); pano = np.minimum(pano, P.get('peak', 400)); STREET, vy = view(pano, P['fov'], P['yaw'], P['pitch']); K = P['exposure'] / np.median(STREET); STREET *= K
if P.get('wet'):  # rain has wet the ground: it mirrors the street above it, stretched, more at a low angle, in puddles
    up, _ = view(cv2.resize(pano, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), P['fov'], P['yaw'], P['pitch'], True); up = cv2.blur(up * K, (5, 61)); n = cv2.GaussianBlur(rng.standard_normal((BH // 6, BW // 6)).astype(f32), (0, 0), sigmaX=16, sigmaY=5); n = cv2.resize(n / n.std(), (BW, BH), interpolation=cv2.INTER_CUBIC)
    g = np.clip(vy * 40, 0, 1) * P['wet'] * np.exp(-np.clip(vy, 0, 1) * 1.6) * np.clip(.55 + .35 * n, .12, 1); STREET = STREET * (1 - .35 * np.clip(vy * 40, 0, 1))[..., None] + up * g[..., None]
if P.get('moon'):  # a new moon where one stands: yaw, pitch, width in degrees, the side that looks at the sun (degrees, 90 is down), light; three days old, so a thin lit edge and a breath of the dark part
    a, b, w, tilt, lum = P['moon']; f = W / 2 / np.tan(np.radians(P['fov'] / 2)); a, b, c = np.radians(a - P['yaw']), np.radians(b), np.radians(P['pitch']); dx, dy, dz = np.sin(a) * np.cos(b), -np.sin(b), np.cos(a) * np.cos(b); dy, dz = dy * np.cos(c) + dz * np.sin(c), dz * np.cos(c) - dy * np.sin(c); mx, my = BW / 2 + f * dx / dz, BH / 2 + f * dy / dz
    R = np.radians(w) * f / 2; n = int(R + 4); xi, yi = int(mx), int(my); y, x = (np.mgrid[-n * 8:n * 8, -n * 8:n * 8] + .5) / 8; x, y = x - (mx - xi), y - (my - yi); q, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt)); u, v = (x * q + y * s) / R, (y * q - x * s) / R; lit = (u * u + v * v < 1) & (u > .74 * np.sqrt(np.clip(1 - v * v, 0, 1))); m = cv2.resize(lit.astype(f32) + .0015 * (u * u + v * v < 1), (2 * n, 2 * n), interpolation=cv2.INTER_AREA); STREET[yi - n:yi + n, xi - n:xi + n] += (m * lum)[..., None] * np.array([1, .95, .85], f32)
del pano; TINT = np.array(P.get('tint', [1, 1, 1]), f32); STREET *= TINT; SHARP = disc(STREET, 1.6); SOFT = disc(STREET, P.get('bokeh', 15)); lo = STREET / (1 + STREET.mean(-1, keepdims=True) / P.get('glow', 1.6))  # fog spreads the lamps, it does not burn
FOG = (.50 * blur(lo, 34) + .42 * blur(lo, 120)) * F.get('fog', 1.) + np.array(F.get('room', [.030, .026, .020]), f32); GLOW = blur(np.minimum(STREET, 200).mean(-1), 60)
MINI = cv2.resize(disc(STREET, 5), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)  # what a drop shows, upside down
# falling rain, three depths of it, bright only where a lamp stands behind it
RAIN = []; SL = F.get('slant')  # wind drives it sideways
for k, (n, L, w) in enumerate(((900, 60, 1), (420, 120, 1), (120, 260, 2))):
    m = np.zeros((GH, GW), np.uint8)
    for _ in range(int(n * F.get('rain', 0))): x, y = rng.integers(0, GW), rng.integers(0, GH); l = int(L * rng.uniform(.6, 1.3)); v = int(rng.uniform(70, 255)); [cv2.line(m, (x + c, y + o), (x + c - (int(l * SL) if SL else l // 22), y + l + o), v, w, cv2.LINE_AA) for o in (0, -GH) for c in ((0, GW) if SL else (0,))]
    RAIN.append((cv2.GaussianBlur(m, (0, 0), .7 + .5 * k).astype(f32) / 255, (1500, 2300, 3600)[k]))
SNOW = []  # falling snow, three depths of it: soft flakes that sway
for k, (n, r) in enumerate(((1500, 1.3), (520, 2.4), (130, 4.6))):
    m = np.zeros((GH, GW), np.uint8)
    for _ in range(int(n * F.get('snow', 0))): x, y = rng.integers(20, GW - 20), rng.integers(20, GH - 20); cv2.circle(m, (int(x * 8), int(y * 8)), int(r * rng.uniform(.7, 1.3) * 8), int(rng.uniform(90, 255)), -1, cv2.LINE_AA, 3)
    SNOW.append((cv2.GaussianBlur(m, (0, 0), .6 + .9 * k).astype(f32) / 255, (95, 150, 240)[k], k))

# ---- the finger: every word gets the time its ink clears (a hair of room in one verse word, where the sign under one letter would melt into the next)
PEN = ImageFont.truetype(str(H / 'Playpen.ttf'), 10)
def pen(s, wt=520): f = ImageFont.truetype(str(H / F.get('font', 'Playpen.ttf')), int(s)); f.set_variation_by_axes([wt]); return f
CLR, TC = np.zeros((GH, GW), f32), np.full((GH, GW), 1e3, f32)
for r in F['rows']:
    ws = [[w[0].replace('رِنِ', 'رِ\u2009نِ'), *w[1:]] for w in r['words']]; ar = r.get('ar', True); kw = dict(direction='rtl', language='ar') if ar else {}; s = r['size']; f = pen(s, r.get('weight', 520)); gap = .30 * s; L = [f.getlength(w[0], **kw) for w in ws]; tot = sum(L) + gap * (len(ws) - 1); x = GW / 2 + (tot / 2 if ar else -tot / 2) + r.get('dx', 0)
    for (w, t0, t1), l in zip(ws, L):
        b = f.getbbox(w, anchor='ls', **kw); im = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40)); ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), w, font=f, fill=255, anchor='ls', **kw); m = np.array(im); mm = m if ar else m[:, ::-1]; o = order(mm.copy()); o = o if ar else o[:, ::-1]
        lab = cv2.distanceTransformWithLabels((o < 0).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]; z = np.zeros(lab.max() + 1, f32); z[lab[o >= 0]] = o[o >= 0]; t = t0 + z[lab] * (t1 - t0)
        x0 = int((x - l if ar else x) + b[0] - 20); y0 = int(r['y'] + OY + b[1] - 20); q = np.s_[y0:y0 + m.shape[0], x0:x0 + m.shape[1]]; a = m.astype(f32) / 255; TC[q] = np.where((a > .02) & (a >= CLR[q]), t, TC[q]); CLR[q] = np.maximum(CLR[q], a); x += -(l + gap) if ar else l + gap
CLR = blur(CLR, 1.3)

# ---- water: beads that sit, drops that run. A drop's height is a small dome; the light bends through its slope.
def dome(r, sq=1.):
    n = int(r + 2); y, x = np.mgrid[-n:n + 1, -n:n + 1].astype(f32); y = np.where(y < 0, y / (1 + sq), y); return np.sqrt(np.clip(1 - (x * x + y * y) / (r * r), 0, 1)) * r * .8
def stamp(A, x, y, d, t=None, B=None):
    n = d.shape[0] // 2; xi, yi = int(round(x)), int(round(y)); a, b, c, e = max(0, yi - n), min(GH, yi + n + 1), max(0, xi - n), min(GW, xi + n + 1)
    if a >= b or c >= e: return
    p = d[a - yi + n:b - yi + n, c - xi + n:e - xi + n]; q = np.s_[a:b, c:e]
    if B is not None: B[q] = np.where(p > A[q], t, B[q])
    A[q] = np.maximum(A[q], p)
BEAD, TB = np.zeros((GH, GW), f32), np.full((GH, GW), 1e3, f32); edge = cv2.morphologyEx((CLR > .5).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)); ys, xs = np.nonzero(edge)
for i in rng.choice(len(xs), min(len(xs), len(xs) // 34), replace=False):
    r = 1.3 + 3.6 * rng.random() ** 4; stamp(BEAD, xs[i] + rng.normal(0, 2.5), ys[i] + rng.normal(0, 2.5) + 1, dome(r), min(TC[max(0, ys[i] - 3):ys[i] + 4, max(0, xs[i] - 3):xs[i] + 4].min(), 900) + .12, TB)
ys, xs = np.nonzero(CLR > .9)
for i in rng.choice(len(xs), len(xs) // 900, replace=False): stamp(BEAD, xs[i], ys[i], dome(1 + 1.5 * rng.random() ** 2), TC[ys[i], xs[i]] + .5 + 3 * rng.random(), TB)
OUT = np.zeros((GH, GW), f32)  # rain, or dew, that sits on the outside of the pane
for _ in range(int(2600 * F.get('dew', F.get('rain', 0)))): stamp(OUT, rng.uniform(0, GW), rng.uniform(0, GH), dome(1.6 + 8.5 * rng.random() ** 5, .25))

# runners: from the lowest points of the strokes a while after they are written, and wherever the film asks; stick, slip, wander, leave a wet path
RUN = []; low = []
bot = (CLR > .5) & ~np.roll(CLR > .5, -3, 0); ys, xs = np.nonzero(bot); idx = rng.permutation(len(xs))
for i in idx:
    if TC[ys[i], xs[i]] < 900 and all(abs(xs[i] - a) > 46 or abs(ys[i] - b) > 160 for a, b in low): low.append((xs[i], ys[i]))
    if len(low) >= F.get('drips', 14): break
for x, y in low: RUN.append(dict(x=float(x), y=float(y), t=float(TC[y, x] + rng.uniform(.7, 4.2)), r=rng.uniform(5, 8.5), end=min(y + rng.uniform(90, 420), OY + F.get('dry', 1360)), v=rng.uniform(60, 170)))
for _ in range(F.get('loose', 7)): y = rng.uniform(-200, .35 * GH); RUN.append(dict(x=rng.uniform(40, GW - 40), y=y, t=rng.uniform(0, .75 * TOTAL), r=rng.uniform(6, 10), end=min(y + rng.uniform(300, 1100), OY + F.get('dry', 1360)), v=rng.uniform(90, 260)))
MELT = F.get('melt')  # when the water takes the words and the street comes into focus
if MELT:
    for i in range(64): RUN.append(dict(x=(i * .618034 % 1) * GW, y=rng.uniform(-420, -30) if i % 3 else rng.uniform(0, 900), t=MELT + rng.uniform(0, 1.5) + .3 * (i % 5 == 0), r=rng.uniform(9, 15), end=GH + 80, v=rng.uniform(1100, 1900), wide=rng.uniform(26, 64)))
TRAIL, TT, SHEET, TS = [np.full((GH, GW), v, f32) for v in (0, 1e3, 0, 1e3)]; PATH = []  # narrow paths of single drops, and the sheets of water at the end
for R in RUN:  # walk each one once, frame by frame, and note when it clears the glass
    x, y, r, pts, ph = R['x'], R['y'], R['r'], [], rng.uniform(0, 9); n = int((TOTAL - R['t']) * FPS); go = 1.; drift = 0.
    for k in range(max(0, n)):
        t = R['t'] + k / FPS; slow = 1 if 'wide' in R else (.10 + 1.7 * max(0, np.sin(2.1 * k / FPS + ph)) ** 2) * min(1, k / 12) * max(0., min(1., (R['end'] - y) / 60)); y += R['v'] / FPS * slow * (min(1, k / 20) if 'wide' in R else 1); drift = .9 * drift + rng.normal(0, .5) * slow; x += drift * (1.6 if 'wide' in R else .55); pts.append((t, x, y, r))
        if y - r > GH: break
    PATH.append(pts); w = R.get('wide', r * .86)
    for (t, x, y, _), (_, x2, y2, _) in zip(pts, pts[1:]):
        if y2 - y < .15: continue
        c = np.zeros((int(y2 - y + 2 * w + 8), int(2 * w + 12 + abs(x2 - x))), np.uint8); ox, oy = int(min(x, x2) - w - 5), int(y - w - 4); cv2.line(c, (int((x - ox) * 8), int((y - oy) * 8)), (int((x2 - ox) * 8), int((y2 - oy) * 8)), 255, max(1, int(2 * w * (1 if 'wide' not in R else .72 + .28 * np.sin(y / 97 + ph)))), cv2.LINE_AA, 3)
        a, b, c0, d0 = max(0, oy), min(GH, oy + c.shape[0]), max(0, ox), min(GW, ox + c.shape[1])
        if a >= b or c0 >= d0: continue
        p = c[a - oy:b - oy, c0 - ox:d0 - ox].astype(f32) / 255; q = np.s_[a:b, c0:d0]; A, B = (SHEET, TS) if 'wide' in R else (TRAIL, TT); B[q] = np.where((p > .05) & (B[q] > 900), t, B[q]); A[q] = np.maximum(A[q], p)
        if 'wide' not in R and rng.random() < .10: stamp(BEAD, x + rng.normal(0, 1.5), y - r, dome(rng.uniform(1.2, 3)), t + .15, TB)
TRAIL, SHEET = blur(TRAIL, 1.4), blur(SHEET, 4); TT, TS = (np.where(m > 900, cv2.erode(m, np.ones((15, 15), np.uint8)), m) for m in (TT, TS)); NF = cv2.resize(rng.standard_normal((GH // 2, GW // 2)).astype(f32), (GW, GH)) * .5 + rng.standard_normal((GH, GW)).astype(f32) * .35; NL = blur(rng.standard_normal((GH, GW)).astype(f32), 60); NL /= NL.std(); NM = blur(rng.standard_normal((GH, GW)).astype(f32), 5); NM /= NM.std()
GRAIN = 1 + .055 * NF + .035 * NM

INK, READ = F.get('ink', .66), F.get('read')  # how much of the place shows through a wet stroke, and how light it may be beside the fog (else nobody can read it before a bright sky)
def cam(t): u = t / TOTAL; return 1.015 + .075 * ease(u * .5 + .25) * 1.2, 10 * np.sin(.33 * t + .4), 7 * np.sin(.27 * t + 2)  # zoom of the glass, sway
def comp(t):
    z, sx, sy = cam(t); foc = float(ease((t - MELT - .35) / 2.3)) if MELT else 0.; f = f32; age = t - TC; clear = CLR * np.clip(age / .06 + .5, 0, 1) * (1 - F.get('refog', .22) * np.clip((age - 2) / 9, 0, 1)); tr = TRAIL * np.clip((t - TT) / .05 + .5, 0, 1) * (1 - .55 * np.clip((t - TT - 1.5) / 7, 0, 1) * (1 - float(ease((t - MELT) / 1.2)) if MELT else 1))
    if MELT and t > MELT: tr = np.maximum(tr, SHEET * np.clip((t - TS) / .05 + .5, 0, 1))
    mist = np.clip((t - F.get('breath', 0)) / 2.4 * 1.5 - .25 - .13 * NL - .05 * NM, 0, 1); mist = .30 + .70 * mist * mist * (3 - 2 * mist)  # the fog grows in patches from a thin haze
    M = np.clip(1 - mist * (1 - np.maximum(clear, tr)), 0, 1)
    if MELT and t > MELT:  # sheets of water: the edges soften as the eye leaves the glass
        if foc > 0: M = blur(M.astype(f), 1 + 26 * foc)
        M = np.maximum(M, float(ease((t - MELT - .9) / 2.0)))
    hw = np.where((t > TB) & ~((t > TT) & (TT > TB + .2) & (TRAIL > .5)) & (t < TS), BEAD, 0).astype(f32) * np.clip(1 - foc, 0, 1)
    for pts in PATH:
        k = int((t - pts[0][0]) * FPS) if pts else -1
        if 0 <= k < len(pts): _, x, y, r = pts[k]; r *= min(1, k / 8 + .3); stamp(hw, x, y, dome(r, .7))
    out = OUT * np.clip(.15 + M, 0, 1) * (1 - .92 * foc); h = cv2.GaussianBlur(np.maximum(hw, out * .8).astype(f), (0, 0), .8 + 5 * foc); gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1) / 8; D = np.clip(np.maximum(hw / 1.2, out / 2.2 * M), 0, 1).astype(f); D = cv2.GaussianBlur(D, (0, 0), .7) * (1 - foc)
    # the place moves less than the glass when the camera sways: it is farther away
    A = np.array([[1, 0, (BW - GW) / 2 + sx * 1.5], [0, 1, (BH - GH) / 2 + sy * 1.5]], f32); wp = lambda m: cv2.warpAffine(m, A, (GW, GH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
    s = wp(SOFT) if foc <= 0 else wp(SHARP) if foc >= 1 else None
    if s is None: r = 15 * (1 - foc) ** 1.5; s = wp(SHARP if r < 1.7 else cv2.resize(disc(cv2.resize(STREET, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), max(1., r / 2)), (BW, BH), interpolation=cv2.INTER_LINEAR))
    gl = wp(GLOW)
    for m, v in RAIN: s += (np.roll(m, (int(v * t) % GH, -int(v * t * (SL or 0)) % GW), (0, 1)) * np.clip(gl, 0, 3) * (.16 + .30 * foc))[..., None] * np.array([1, .97, .90], f32) * TINT
    if F.get('snow'):
        for m, v, i in SNOW: s += (np.roll(m, (int(v * t) % GH, int((9 + 9 * i) * np.sin(.7 * t + 2 * i))), (0, 1)) * (.05 + .30 * np.clip(gl, 0, 2)) * (.35 + .65 * foc))[..., None] * TINT
    fog = wp(FOG) * (GRAIN * (1 - .10 * np.clip(NL, -1.5, 1.5) * .6))[..., None]; k = (clear * (1 - foc))[..., None]; wet = s * INK / (1 + s * .95)
    if READ:  # before a bright sky: the rim of a stroke counts as stroke, and a wet path is never a white line through the words
        k = 1 - (1 - k) ** 6; fl = fog.mean(-1); s = s * (1 - mist * (1 - foc) * (1 - np.minimum(1, (1.5 * fl + .05) / (s.mean(-1) + 1e-6))))[..., None]; wet *= np.minimum(1, READ * fl / (wet.mean(-1) + 1e-6))[..., None]
    s = s * (1 - k) + wet * k; m = M[..., None]; col = s * m + fog * (1 - m)
    rim = np.clip(blur(clear.astype(f), 5) - clear, 0, 1) * (1 - M); col *= (1 + .16 * rim * (1 - foc))[..., None]  # pushed water lies thicker beside the stroke
    yy, xx = np.mgrid[0:GH, 0:GW].astype(f32); u, v = ((xx - gx * 330 + (BW - GW) / 2) / 4).astype(f), ((yy - gy * 330 + (BH - GH) / 2) / 4).astype(f); drop = cv2.remap(MINI, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); sl = np.hypot(gx, gy); drop = drop * (1.05 - .75 * np.clip(sl * 1.9 - .35, 0, 1))[..., None] + (np.exp(-((gx + .20) ** 2 + (gy + .26) ** 2) / .006) * np.clip(gl, .1, 2) * 1.3)[..., None]
    d = D[..., None]; col = col * (1 - d) + drop * d; col = cv2.warpAffine(col.astype(f), np.array([[z, 0, W / 2 - z * (GW / 2 + sx)], [0, z, Hh / 2 - z * (GH / 2 + sy)]], f32), (W, Hh), flags=cv2.INTER_LINEAR); return col, foc

VY, VX = np.mgrid[0:Hh, 0:W].astype(f32); VIG = (1 - .34 * np.clip(np.hypot((VX - W / 2) / W, (VY - Hh / 2) / Hh * 1.1) - .28, 0, 1) * 1.7)[..., None] * (1 - F.get('shade', 0) * ease((VY - 1130) / 330).astype(f32))[..., None]  # a glass that is darker at the foot, where the words stand
def film(x): x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); return np.clip(x, 0, 1) ** (1 / 2.2)
BR = str(H / '../noor-kalima/Bricolage.ttf'); LOGO = np.array(Image.open(H / 'logo.png').convert('RGBA').resize((560, 263), Image.LANCZOS)).astype(f32) / 255
_g = ((LOGO[..., 0] > .667) & (LOGO[..., 2] < .47))[..., None]; LOGO[..., :3] = LOGO[..., :3] * _g + np.array([248, 242, 229], f32) / 255 * (1 - _g)  # the light version: only the gold mark keeps its colour
def first(img, s, al, wide=930, tall=800, big=172, mid=880, _m={}):  # as large as it fits: each line of the text may be broken once, at the end of a sentence if there is one, else where the halves are most alike
    if s not in _m:
        face = lambda z: ImageFont.truetype(BR, z); fo = {}
        def f(z):
            if z not in fo: fo[z] = face(z); fo[z].set_variation_by_axes([{b'Weight': 780, b'Width': 100}.get(x['name'], 96) for x in fo[z].get_variation_axes()])
            return fo[z]
        am = lambda z: ImageFont.truetype(str(H / '../noor-story/Amiri-Bold.ttf'), int(z * .94)); bits = lambda l: [w for w in l.replace('ﷺ', '|ﷺ|').split('|') if w]; ln = lambda l, z: sum((am(z) if w == 'ﷺ' else f(z)).getlength(w) for w in bits(l)); best = None
        def ways(l):
            w = l.replace(' ﷺ', '\u00a0ﷺ').split(' '); c = [(' '.join(w[:i]), ' '.join(w[i:])) for i in range(1, len(w))]; dot = [x for x in c if x[0][-1] in '.:?']; yield [l]
            if c: yield list(min(dot or c, key=lambda x: max(ln(x[0], 100), ln(x[1], 100))))
        for L in itertools.product(*[list(ways(l)) for l in s.split('|')]):
            L = [x.replace('\u00a0', ' ') for y in L for x in y]; z = int(min(big, 100 * wide / max(ln(l, 100) for l in L), tall / (len(L) * 1.02)))
            if best is None or z > best[0] * 1.08: best = (z, L)
        z, L = best; h = z * 1.02; m = Image.new('L', (W, Hh)); D = ImageDraw.Draw(m)
        for i, l in enumerate(L):
            x = W / 2 - ln(l, z) / 2; y = mid + (i - (len(L) - 1) / 2) * h
            for w in bits(l): g = am(z) if w == 'ﷺ' else f(z); D.text((x, y), w, font=g, fill=255, anchor='lm'); x += g.getlength(w)
        m = np.array(m, f32) / 255; far, near = blur(m, 90), cv2.GaussianBlur(m, (0, 0), 16); _m[s] = (m[..., None], (1 - .62 * np.clip(far * 2.6, 0, 1))[..., None], (1 - .45 * np.clip(near * 1.6, 0, 1))[..., None])
    m, far, near = _m[s]; img *= 1 - al * (1 - far * near); img[:] = img * (1 - m * al) + np.array([255, 253, 248], f32) / 255 * m * al
def words(img, t):
    def put(s, y, size, al, wt=600, c=(248, 242, 229)):
        f = ImageFont.truetype(BR, size); f.set_variation_by_axes([{b'Weight': wt, b'Width': 100}.get(x['name'], min(size, 96)) for x in f.get_variation_axes()]); l = Image.new('L', (W, size * 2)); D = ImageDraw.Draw(l); parts = [(w, ImageFont.truetype(str(H / '../noor-story/Amiri-Bold.ttf'), int(size * 1.12)) if w == 'ﷺ' else f) for w in s.replace('ﷺ', '|ﷺ|').split('|') if w]; x = W / 2 - sum(g.getlength(w) for w, g in parts) / 2
        for w, g in parts: D.text((x, size), w, font=g, fill=255, anchor='lm'); x += g.getlength(w)
        m = np.array(l, f32)[..., None] / 255 * al; q = np.s_[y - size:y + size]; sh = cv2.GaussianBlur(m[..., 0], (0, 0), 14)[..., None]; img[q] = img[q] * (1 - .55 * np.clip(sh * 1.8, 0, 1)); img[q] = img[q] * (1 - m) + np.array(c, f32) / 255 * m
    def arabic(s, y, size, al, c=(248, 242, 229)):  # words of a verse that are heard but not written on the glass
        f = ImageFont.truetype(str(H / '../noor-kalima/AmiriQuran-Regular.ttf'), int(size * 1.15)); l = Image.new('L', (W, size * 5)); ImageDraw.Draw(l).text((W / 2, size * 3), s, font=f, fill=255, anchor='ms', direction='rtl', language='ar'); m = np.array(l, f32)[..., None] / 255 * al
        q = np.s_[y - size * 3 - 20:y + size * 2 - 20]; sh = cv2.GaussianBlur(m[..., 0], (0, 0), 14)[..., None]; img[q] = img[q] * (1 - .55 * np.clip(sh * 1.8, 0, 1)); img[q] = img[q] * (1 - m) + np.array(c, f32) / 255 * m
    for e in F['say']:
        t0, t1, s = e[:3]; al = float(ease((t - t0) / .3) * ease((t1 - t) / .25))
        if t0 < 1:  # the first line stands large from the first frame: a phone that slides past must be able to read it
            if t < t1: first(img, s, float(ease((t1 - t) / .3)))
            continue
        if al > 0:
            L = s.split('|'); y = e[4] if len(e) > 4 else 1440; z = e[5] if len(e) > 5 else 58; h = round(z * 1.276)
            for i, l in enumerate(L): (arabic if l[0] > '\u0600' else put)(l, y + h * i + int(16 * (1 - ease((t - t0) / .4))), z, al)
            if len(e) > 3 and e[3]: put(e[3], y + 20 + h * len(L), 36, al * .92, 500)
    if 'end' in F and t > F['end']:
        al = float(ease((t - F['end']) / .7)); img *= 1 - (.22 if DUSK else .45) * al; h, w = LOGO.shape[:2]; y, x = 760, (W - w) // 2; a = LOGO[..., 3:] * al; img[y:y + h, x:x + w] = img[y:y + h, x:x + w] * (1 - a) + LOGO[..., :3] * a; put('noorcodex.com', 1130, 46, al, 600)
    return img
DUSK = F.get('dusk', 0)  # at the end the place itself gets darker, so a bright window keeps its light and does not turn into a grey sheet
def final(t):
    col, foc = comp(t); col = col.astype(f32) * (1 - DUSK * float(ease((t - F.get('end', 1e9)) / .7))); k = cv2.resize(np.clip(col - 1.1, 0, 12), None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA); col += cv2.resize(cv2.GaussianBlur(k, (0, 0), 7) * .10 + cv2.GaussianBlur(k, (0, 0), 28) * .06, (W, Hh), interpolation=cv2.INTER_CUBIC); im = film(col * VIG * F.get('gain', 1.)); im = words(im, t); return (im * 255 + rng.normal(0, 1.6, (Hh, W, 1))).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    if sys.argv[2] == 'still':
        fr = [cv2.resize(final(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sys.argv[4:]]; n = 4; fr += [np.zeros_like(fr[0])] * (-len(fr) % min(n, len(fr))); n = min(n, len(fr)); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[3], quality=92)
    else:
        N = round((TOTAL + LONGER) * FPS); a, b = int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else N; p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(final(clock(i / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[2], a, min(b, N))
