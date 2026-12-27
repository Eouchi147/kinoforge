"""You Asked: a paper montage. Museum cut-outs, torn paper, tape and marker, put down on the word.
film.py out.mp4 [from] [to] | film.py still out.jpg sec..."""
import sys, json, subprocess, pathlib, math, numpy as np, cv2; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; FPS, W, Hh = 24, 1080, 1920; T = json.load(open(H / 'time.json')); R = np.random.default_rng(21); ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); hx = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (1, 3, 5))
LIN, GOLD, INK, OLIVE, SAGE, CLAY, WHITE = map(hx, ('#F2E9D6', '#EDAD33', '#353914', '#4C5022', '#888849', '#C4552D', '#FBF8F0'))
def noise(h, w, s, a=1.): v = cv2.resize(R.standard_normal((int(h / s) + 3, int(w / s) + 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); return v * a
def fibre(h, w): return 1 + noise(h, w, 2, .016) + noise(h, w, 7, .010) + noise(h, w, 60, .012)
def edge(w, h, rough=1., n=7):  # the wandering line of a tear
    P = []; per = [(0, 0, w, 0), (w, 0, w, h), (w, h, 0, h), (0, h, 0, 0)]
    for x0, y0, x1, y1 in per:
        L = math.hypot(x1 - x0, y1 - y0); k = max(4, int(L / n)); nx, ny = -(y1 - y0) / L, (x1 - x0) / L; o = np.cumsum(R.normal(0, 1, k)); o = (o - np.linspace(o[0], o[-1], k)) * .55 * rough + R.normal(0, 1.1, k) * rough
        for i in range(k): u = i / k; P.append((x0 + (x1 - x0) * u + nx * o[i], y0 + (y1 - y0) * u + ny * o[i]))
    return np.array(P)
def poly(P, w, h, blur=.8): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(P * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), blur).astype(np.float32) / 255
def torn(w, h, col, rough=1., lip=9):
    q = 26; P = edge(w, h, rough) + q; O = edge(w + lip, h + lip, rough) + q - lip / 2 + R.normal(0, 1.5, (1, 2)); Hq, Wq = h + 2 * q, w + 2 * q; a = np.maximum(poly(O, Wq, Hq), poly(P, Wq, Hq)); i = poly(P, Wq, Hq)[..., None]; f = fibre(Hq, Wq)[..., None]; c = np.array(WHITE, np.float32) * f * .99 * (1 - i) + np.array(col, np.float32) * f * i; return np.dstack([c, a]).astype(np.float32)
def disc(r, col, lip=8): n = 150; t = np.linspace(0, 2 * np.pi, n, endpoint=False); o = np.cumsum(R.normal(0, 1, n)); o = (o - np.linspace(o[0], o[-1], n)) * .5 + R.normal(0, .8, n); s = 2 * r + 60; mk = lambda rr, k: np.column_stack([s / 2 + (rr + o * k) * np.cos(t), s / 2 + (rr + o * k) * np.sin(t)]); a = poly(mk(r + lip, 1.2), s, s); i = poly(mk(r, 1), s, s)[..., None]; f = fibre(s, s)[..., None]; return np.dstack([np.array(WHITE, np.float32) * f * (1 - i) + np.array(col, np.float32) * f * i, a]).astype(np.float32)
def FT(size, wt=800, wd=75): f = ImageFont.truetype(str(H / 'Bricolage.ttf'), size); f.set_variation_by_axes([min(96, size), wt, wd]); return f
def AR(size, wt=700): f = ImageFont.truetype(str(H / 'Alexandria.ttf'), size); f.set_variation_by_axes([wt]); return f
def ink_text(s, f, ar=False):
    if 'ﷺ' in s and s != 'ﷺ':  # the letters of the page have no such sign: it is set in Amiri, on the same line
        a, b = s.split('ﷺ'); A, B = (ink_text(x.strip(), f, True) for x in (a, b)); C = ink_text('ﷺ', ImageFont.truetype(str(H.parent / 'noor-story/Amiri-Bold.ttf'), int(f.size * 1.25)), None); h = max(x.shape[0] for x in (A, B, C)); q = [x if x.shape[0] == h else np.pad(x, ((max(0, (h - x.shape[0]) // 2), h - x.shape[0] - max(0, (h - x.shape[0]) // 2)), (0, 0))) for x in (B, C, A)]; g = np.zeros((h, int(f.size * .22)), np.float32); return np.hstack([q[0], g, q[1], g, q[2]])
    kw = dict(direction='rtl', language='ar') if ar else {}; b = f.getbbox(s, anchor='ls', **kw); im = Image.new('L', (b[2] - b[0] + 8, b[3] - b[1] + 8)); ImageDraw.Draw(im).text((4 - b[0], 4 - b[1]), s, font=f, fill=255, anchor='ls', **kw); return np.array(im, np.float32) / 255
def strip(s, size, col=WHITE, tc=INK, pad=(34, 24), rough=.55, ar=False, wd=75):
    m = ink_text(s, AR(size) if ar else FT(size, wd=wd), ar); h, w = m.shape; p = torn(w + 2 * pad[0], h + 2 * pad[1], col, rough, 5); y, x = 26 + pad[1], 26 + pad[0]; k = (m * (.94 + noise(h, w, 3, .05)))[..., None].clip(0, 1); p[y:y + h, x:x + w, :3] = p[y:y + h, x:x + w, :3] * (1 - k) + np.array(tc, np.float32) * k; return p
def cut(name, h, tint=None, rim=9, gray=1., con=1.25):
    q = cv2.imread(str(H / f'cut/{name}.png'), -1).astype(np.float32) / 255; s = h / q.shape[0]; q = cv2.resize(q, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); p = rim + 14; q = cv2.copyMakeBorder(q, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); a = q[..., 3]; c = q[..., 2::-1]; g = c @ np.array([.3, .59, .11], np.float32); mu = np.average(g, weights=a + 1e-6); g = np.clip((g - mu) * con + .5 * mu + .26, 0, 1)
    yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]; u, v = (xx + yy) / 5.2, (xx - yy) / 5.2; dot = (np.sin(u * np.pi) * np.sin(v * np.pi)) * .5 + .5; ht = np.clip((g * 1.12 - .06 - dot * .55 + .22) * 2.2, 0, 1); g = g * .62 + ht * .38; lo, hi = np.array(INK, np.float32) * .5, np.array(tint or (.98, .95, .88), np.float32); cc = lo * (1 - g[..., None]) + hi * g[..., None]; cc = cc * gray + c * (1 - gray)
    d = cv2.dilate((a > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rim + 1,) * 2)); cs, _ = cv2.findContours(d, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = np.zeros_like(d); cv2.fillPoly(o, [cv2.approxPolyDP(k, 2.6, True) for k in cs], 255, cv2.LINE_AA); o = cv2.GaussianBlur(o, (0, 0), .7).astype(np.float32) / 255; w = np.array(WHITE, np.float32) * fibre(*g.shape)[..., None]; A = a[..., None]; return np.dstack([w * (1 - A) + cc * A, o]).astype(np.float32)
def tape(w=190, h=58): p = torn(w, h, (.90, .82, .60), .35, 0); p[..., 3] *= .74; p[..., :3] *= (1 + .05 * np.sin(np.arange(p.shape[1]) / 9))[None, :, None]; return p
def flip(p): return p[:, ::-1]
def scene_bg(w, h, col): return (np.array(col, np.float32) * fibre(h, w)[..., None]).astype(np.float32)

class S:  # one piece of paper: where, how big, how turned, how high above the table, when it lands and how
    def __init__(s, img, x, y, rot=0, sc=1., d=0., t=-9, how='drop', lift=1., until=1e9, z=0, move=None): s.img, s.x, s.y, s.rot, s.sc, s.d, s.t, s.how, s.lift, s.until, s.z, s.move = img, x, y, rot, sc, d, t, how, lift, until, z, move
def spring(u): return 1 - math.exp(-7.5 * u) * math.cos(11 * u) if u > 0 else 0.
def put(f, s, t, cam):
    if t < s.t or t > s.until: return
    tq = math.floor(t * 12) / 12; u = max(0., tq - s.t + .04); j = R2(int(tq * 12) // 2, s.z); x, y, rot, sc, al, up = s.x, s.y, s.rot + j[2] * .22, s.sc, 1., 0.
    if s.how == 'drop': k = min(1, u / .20); up = (1 - k) ** 2; sc *= 1 + .42 * up; rot += 9 * up * (1 if s.z % 2 else -1); al = min(1, u / .06)
    elif s.how in ('left', 'right', 'down', 'up'): k = spring(u / .9); dx, dy = dict(left=(-1500, 0), right=(1500, 0), down=(0, 1700), up=(0, -1700))[s.how]; x += dx * (1 - k); y += dy * (1 - k); rot += 5 * (1 - k)
    if s.move: mx, my, mr, ms = s.move(tq); x += mx; y += my; rot += mr; sc *= ms
    cx, cy, z, cr = cam; pz = 1 + s.d; sx, sy = (x - cx) * pz * z, (y - cy) * pz * z; c, q = math.cos(cr), math.sin(cr); X, Y = c * sx - q * sy + W / 2 + j[0] * .6, q * sx + c * sy + Hh / 2 + j[1] * .6; k = sc * z * pz; a = math.radians(rot) + cr; h, w = s.img.shape[:2]; ca, sa = math.cos(a) * k, math.sin(a) * k; M = np.float32([[ca, -sa, X - ca * w / 2 + sa * h / 2], [sa, ca, Y - sa * w / 2 - ca * h / 2]]); r = math.hypot(w, h) * k / 2 + 70; x0, y0, x1, y1 = int(max(0, X - r)), int(max(0, Y - r)), int(min(W, X + r)), int(min(Hh, Y + r))
    if x1 - x0 < 4 or y1 - y0 < 4: return
    M[:, 2] -= (x0, y0); im = s.img if k > .6 else s.half(); M2 = M.copy()
    if k <= .6: M2[:, :2] *= 2
    p = cv2.warpAffine(im, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); A = p[..., 3:] * al; L = (s.lift * 7 + 60 * up) * z; sh = cv2.warpAffine(p[..., 3], np.float32([[1, 0, L * .7], [0, 1, L * 1.15]]), (x1 - x0, y1 - y0)); sb = max(1.2, L * .62); sh = cv2.resize(cv2.GaussianBlur(cv2.resize(sh, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), max(.5, sb / 4)), (x1 - x0, y1 - y0)) if sb > 4 else cv2.GaussianBlur(sh, (0, 0), sb); q = f[y0:y1, x0:x1]; q *= 1 - (.42 - .16 * up) * al * sh[..., None] * np.array([.92, .97, 1.04], np.float32); q *= 1 - A; q += p[..., :3] * A
S.half = lambda s: s.__dict__.setdefault('_h', cv2.resize(s.img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
_J = np.random.default_rng(3).uniform(-1, 1, (997, 3)); R2 = lambda n, z: _J[(n * 31 + z * 17) % 997]
class Pen:  # a marker line, drawn by hand on the table
    def __init__(s, pts, t, dur, col=CLAY, w=17): s.p, s.t, s.dur, s.col, s.w = np.array(pts, float), t, dur, col, w
def pen(f, s, t, cam):
    u = np.clip((t - s.t) / s.dur, 0, 1)
    if t < s.t: return
    from scipy.interpolate import splprep, splev; tck, _ = splprep(s.p.T, s=0, k=min(3, len(s.p) - 1)); q = np.array(splev(np.linspace(0, ease(u) if u < 1 else 1, 90), tck)).T; cx, cy, z, cr = cam; q = (q - (cx, cy)) * z; c, si = math.cos(cr), math.sin(cr); q = q @ np.array([[c, si], [-si, c]]) + (W / 2, Hh / 2); q += np.array([R2(i, 5)[:2] for i in range(len(q))]) * .5; m = np.zeros((Hh, W), np.uint8)
    for i in range(len(q) - 1): cv2.line(m, tuple(int(v * 16) for v in q[i]), tuple(int(v * 16) for v in q[i + 1]), 255, max(1, int(s.w * z * (.82 + .3 * math.sin(i / 13)))), cv2.LINE_AA, 4)
    m = (cv2.GaussianBlur(m, (0, 0), 1).astype(np.float32) / 255 * np.clip(.93 + GRAIN * 2.2, .6, 1))[..., None]; f *= 1 - m; f += np.array(s.col, np.float32) * m
GRAIN = noise(Hh, W, 2, .05) + noise(Hh, W, 26, .03); GR = [noise(Hh, W, 1.6, .012)[..., None] for _ in range(6)]
G = json.load(open(H / 'time.json'))['on']  # word -> second

def phone_note():  # today's distraction, cut from paper too
    w, h = 430, 860; p = torn(w, h, INK, .15, 4); p[26 + 26:26 + h - 26, 26 + 22:26 + w - 22, :3] = np.array(hx('#DDE3C8'), np.float32)
    for i in range(4):
        y = 26 + 120 + i * 165; q = p[y:y + 128, 26 + 44:26 + w - 44, :3]; q[:] = WHITE; cv2.circle(p, (26 + 92, y + 64), 30, (*((GOLD, CLAY, SAGE, OLIVE)[i]), 1), -1, cv2.LINE_AA)
        for k, L in enumerate((190, 140)): cv2.line(p, (26 + 145, y + 46 + 34 * k), (26 + 145 + L, y + 46 + 34 * k), (*(INK if k == 0 else SAGE), 1), 11, cv2.LINE_AA)
    return p
def sky(w, h, top, bot, hill): p = torn(w, h, top, 1.3, 12); y = np.linspace(0, 1, p.shape[0])[:, None, None]; b = p[..., :3] / np.array(top, np.float32); fibre_ = p[..., 3]; n = 6; st = np.floor(y * n + noise(p.shape[0], p.shape[1], 120, .10)[..., None]) / n; inner = (np.abs(p[..., :3] - np.array(WHITE, np.float32) * .99).sum(-1, keepdims=True) > .12); g = (np.array(top) * (1 - st) + np.array(bot) * st) * b; p[..., :3] = np.where(inner, g, p[..., :3]); return p
def hillp(w, h, col, seed):
    r = np.random.default_rng(seed); x = np.linspace(0, 1, 60); y = sum(r.uniform(.2, 1) / k * np.sin(x * 6.3 * k * r.uniform(.6, 1.2) + r.uniform(0, 6)) for k in (1, 2, 3)); y = (y - y.min()) / np.ptp(y); P = np.column_stack([26 + x * w, 26 + (1 - y) * h * .5 + R.normal(0, 1.2, 60)]); P = np.vstack([P, [26 + w, 26 + h], [26, 26 + h]]); a = poly(P, w + 52, h + 52); O = P.copy(); O[:60, 1] -= 7; o = poly(O, w + 52, h + 52); f = fibre(h + 52, w + 52)[..., None]; return np.dstack([np.array(WHITE, np.float32) * f * (1 - a[..., None]) + np.array(col, np.float32) * f * a[..., None], o]).astype(np.float32)

def build():
    L = []; o = 0
    def add(img, x, y, *a, d=0., **k): c = o + 540; L.append(S(img, c + (x - c) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(L), **k}))  # placed where it is seen when its shot is centred
    g = G
    # 1. the question, around an old watch
    add(torn(900, 1250, OLIVE, 1.4, 12), 600, 880, -4, d=-.10); add(disc(395, GOLD), 520, 820, d=-.05); add(cut('watch', 1010), 540, 775, 4, d=.04, lift=2.6, move=lambda t: (0, 0, 2.2 * math.sin(t * 1.9), 1))
    add(strip('Why pray', 128), 345, 185, -4, d=.10, t=g['why'], how='drop'); add(strip('5', 520, CLAY, WHITE, (60, 40), .9), 795, 1040, 6, d=.14, t=g['five'], how='drop', lift=2.4); add(strip('times a day?', 128), 600, 1318, -3, d=.18, t=g['times'], how='drop')
    add(strip("Isn't once enough?", 92, GOLD, INK, (46, 40)), 575, 1498, 2, d=.22, t=g['once'], how='left', lift=2); add(tape(), 118, 1418, -40, d=.22, t=g['once'] + .25, how='drop', lift=.3)
    # 2. because we forget: a small gold sun, buried by the morning
    o = 1500; add(torn(1010, 1480, SAGE, 1.4, 12), o + 540, 860, 3, d=-.10); add(disc(250, GOLD), o + 540, 830, d=-.03, lift=2)
    for i in range(12): a = i * math.pi / 6; add(torn(34, 120, GOLD, .5, 5), o + 540 + 345 * math.sin(a), 830 - 345 * math.cos(a), math.degrees(a), d=-.03, z=100 + i)
    add(strip('Because', 118), o + 330, 215, -3, d=.12, t=g['because']); add(strip('we forget.', 168, CLAY, WHITE), o + 640, 385, 3, d=.14, t=g['forget'], lift=2)
    f2 = g['forget2']; add(phone_note(), o + 300, 900, -11, .92, d=.05, t=f2 - .55, lift=2.4, how='drop'); add(cut('clock', 720), o + 820, 860, 7, d=.08, t=f2 - .1, lift=2.6); add(cut('phone', 430), o + 560, 1130, -5, d=.12, t=f2 + .35, lift=2.6); add(cut('pot', 620), o + 300, 1235, 5, d=.16, t=g['before'], lift=3); add(cut('fork', 760), o + 790, 1150, 14, d=.17, t=g['lunch'] - .08, lift=2.2); add(cut('knife', 760), o + 910, 1150, 17, d=.17, t=g['lunch'] + .1, lift=2.2)
    add(strip('before lunch', 128, GOLD, INK), o + 590, 1490, -3, d=.22, t=g['lunch'], lift=2)
    # 3. five stops: five torn skies
    o = 3000; add(torn(960, 1540, OLIVE, 1.4, 12), o + 540, 860, 2, d=-.10); add(strip('5 stops', 150, CLAY, WHITE), o + 540, 165, -2, d=.03, t=g['stops'], z=300, lift=2)
    sk = [('dawn', 'Dawn', 'الفجر', '#4A5A6A', '#EDBE92', '#39424A', 760, 62), ('noon', 'Noon', 'الظهر', '#7FB0C2', '#CFE3DF', '#7C8B52', 850, -52), ('after', 'Afternoon', 'العصر', '#D9A94A', '#F3DDA4', '#8A6A34', 930, -18), ('sunset', 'Sunset', 'المغرب', '#8E3B3A', '#EE9A4A', '#4A2626', 880, 60), ('night', 'Night', 'العشاء', '#171C2C', '#37435C', '#0E1119', 800, -36)]
    for i, (k, en, ar, a, b, hl, sx, sy) in enumerate(sk):
        y = 395 + i * 262; how = 'left' if i % 2 else 'right'; t = g[k]; add(sky(1150, 262, hx(a), hx(b), hl), o + 540, y, (-1) ** i * .8, t=t, how=how, lift=1.6); sun = disc(62, (.97, .93, .80) if k == 'night' else GOLD if k != 'sunset' else hx('#F6C65B'), 5); add(sun, o + sx, y + sy, t=t + .16, how=how, lift=1.4, move=(lambda q, t=t, s=1: (0, -10 * math.sin((q - t) * .9), 0, 1))); add(hillp(1150, 100, hx(hl), i + 3), o + 540, y + 96, (-1) ** i * .8, t=t, how=how, lift=1.2); 
        e_, a_ = strip(en, 92), strip(ar, 60, GOLD if k != 'after' else CLAY, INK if k != 'after' else WHITE, (26, 18), ar=True); lx = 70 + (e_.shape[1] - 52) / 2; ax = lx + (e_.shape[1] - 52) / 2 + (a_.shape[1] - 52) / 2 + 12
        add(e_, o + lx, y - 18, (-1) ** i * -2, d=.03, t=t + .1, how=how, lift=1.6); add(a_, o + ax, y - 8, (-1) ** i * 2.5, d=.05, t=t + .22, how=how, lift=1.6)
    # 4. the surprise: it was fifty
    o = 4500; add(torn(980, 1430, CLAY, 1.4, 12), o + 540, 850, -3, d=-.10); small = [disc(37, GOLD, 4), disc(37, hx('#F6D58A'), 4), disc(37, LIN, 4)]
    q = np.random.default_rng(6).permutation(50)
    for i in range(50): add(small[i % 3], o + 144 + (i % 10) * 88, 1130 + (i // 10) * 86, d=.02, t=g['fifty'] + .10 + q[i] * .011, z=400 + i, lift=1)
    add(strip('The surprise', 118), o + 400, 255, -3, d=.08, t=g['surprise'] - .1, until=g['notalways'] + .1); add(strip('?', 640, GOLD, INK, (120, 48), .9), o + 540, 660, 5, d=.04, t=g['surprise'] + .25, lift=2.4, until=g['fifty'] + .1); add(strip('At first', 118), o + 330, 255, -4, d=.10, t=g['notalways'], how='drop'); add(strip('5', 640, WHITE, INK, (64, 48), .9), o + 320, 640, -4, d=.06, t=g['itwas'], lift=2.4); add(strip('0', 640, GOLD, INK, (64, 48), .9), o + 745, 655, 4, d=.09, t=g['fifty'], lift=3); add(strip('prayers a day', 110), o + 560, 1010, -2, d=.14, t=g['fifty'] + .55, lift=2)
    return L
L = build(); P = [Pen([(415, 1556), (470, 1551), (530, 1557), (580, 1552)], G['once'] + .75, .3)]
BG = scene_bg(W, Hh, LIN)
for x in range(0, W, 54): cv2.line(BG, (x, 0), (x, Hh), tuple(float(v) for v in np.array(LIN) * .955), 1)
for y in range(0, Hh, 54): cv2.line(BG, (0, y), (W, y), tuple(float(v) for v in np.array(LIN) * .955), 1)
BG2 = np.tile(BG, (1, 2, 1))
def cam(t):
    c = [(540, 960)] ; a = T['cuts']; xs = [540, 2040, 3540, 5040]; x = xs[0]
    for k, q in enumerate(a): x += (xs[k + 1] - xs[k]) * float(ease((t - q + .32) / .64))
    k = int(np.searchsorted(a, t)); st = ([0] + a)[k]; en = (a + [T['end']])[k]; u = (t - st) / (en - st); mv = sum(abs(4 * ease((t - q + .32) / .64) * (1 - ease((t - q + .32) / .64))) for q in a); z = 1.0 + .055 * u - .12 * mv; z0 = 1 + .055 if k else 1; return x + 14 * math.sin(t * .5), 960 - 18 * math.cos(t * .42) + (0 if k != 2 else 0), float(z), .012 * math.sin(t * .6) + .03 * float(mv) * (-1) ** k
def frame(t):
    c = cam(t); sh = int((c[0] * .9)) // 1 % W; f = np.roll(BG2, -sh, 1)[:, :W].copy(); vis = sorted((s for s in L if abs((s.x - c[0])) < 1500), key=lambda s: s.z if s.z < 0 else L.index(s))
    for s in vis: put(f, s, t, c)
    for p in P: pen(f, p, t, c)
    for t0, t1, ar in T['say']:
        al = float(ease((t - t0) / .16) * ease((t1 - t) / .14))
        if al > 0:
            p = SUB.setdefault(ar, strip(ar, 52 if len(ar) < 32 else 40, INK, WHITE, (38, 26), .5, ar=True)); s = S(p, 540, 1704, -.6, lift=1.2); q = f.copy(); put(q, s, t, (540, 960, 1., 0.)); f = f * (1 - al) + q * al
    x = np.linspace(-1, 1, W)[None, :, None]; y = np.linspace(-1, 1, Hh)[:, None, None]; f = f * (1.035 - .11 * (x * x * .6 + y * y * .7) - .02 * x) + GR[int(t * 12) % 6]; return (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)
SUB = {}
def main():
    if sys.argv[1] == 'still':
        fr = [cv2.resize(frame(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sys.argv[3:]]; n = 5; fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[2], quality=92)
    else:
        N = round((T['end'] + LONGER) * FPS); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, N); p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(frame(clock(i / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[1], a, min(b, N))
if __name__ == '__main__': main()
