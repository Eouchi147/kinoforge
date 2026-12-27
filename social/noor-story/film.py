"""The Story: a documentary made of an engraved map drawn from real height data, and of real 1887 photographs of a walking elephant and a flying pigeon.
film.py out.mp4 [from] [to] | film.py still out.jpg sec..."""
import sys, json, subprocess, pathlib, math, numpy as np, cv2; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; FPS, W, Hh = 24, 1080, 1920; rng = np.random.default_rng(8); ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); T = json.load(open(H / 'time.json'))
INK, PAP, CREAM, RED = [np.array(c, np.float32) / 255 for c in ((44, 32, 21), (236, 221, 188), (248, 242, 229), (150, 32, 22))]
EL = np.load(H / 'elephant.npz')['e']; f = EL[23]; pale = (cv2.GaussianBlur(f[..., 0], (0, 0), 7) > 150) & (np.arange(1400)[None] < 420) & (np.arange(1000)[:, None] > 330); f[..., 1][cv2.dilate(pale.astype(np.uint8), np.ones((15, 15))) > 0] = 0; WALK = [0] + list(range(2, 24))
BD = np.load(H / 'birds.npz')['b']; WING = [cv2.resize(BD[i], (280, 280), interpolation=cv2.INTER_AREA) for i in (5, 3, 8, 7)]
MAP = cv2.imread(str(H / 'map.jpg'))[..., ::-1].astype(np.float32) / 255; MH, MW = MAP.shape[:2]
yy, xx = np.mgrid[0:Hh, 0:W].astype(np.float32); VIG = np.clip(1.10 - .62 * (((xx / W - .5) * .9) ** 2 + ((yy / Hh - .45) * .85) ** 2) * 1.6, 0, 2)
GR = [cv2.GaussianBlur(rng.standard_normal((Hh, W)).astype(np.float32), (0, 0), .8) * 1.7 for _ in range(8)]
fell = lambda s, k='rm': ImageFont.truetype(str(H / f'IMFeEN{k}28P.ttf'), s); DUST = [(rng.integers(0, W), rng.integers(0, Hh), rng.uniform(1, 3)) for _ in range(400)]

# --- the map: a sheet on a table, the red way of the army, the elephant walking on it ---
WAY = np.array([(2634, 2847), (2600, 2700), (2505, 2540), (2560, 2380), (2470, 2200), (2330, 2030), (2230, 1830), (2060, 1680), (1920, 1470), (1760, 1270), (1640, 1130), (1532, 1030), (1420, 1000), (1376, 990)], np.float32)
def smooth(P, n=1400): from scipy.interpolate import splprep, splev; tck, _ = splprep(P.T, s=2500); q = np.array(splev(np.linspace(0, 1, 6000), tck)).T; d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, d[-1], n); return np.column_stack([np.interp(u, d, q[:, 0]), np.interp(u, d, q[:, 1])])
WAY = smooth(WAY)
def label(img, s, x, y, size, k='rm', col=INK):
    l = Image.new('L', (MW, size * 2)); ImageDraw.Draw(l).text((x, size), s, font=fell(size, k), fill=255, anchor='lm'); m = np.array(l, np.float32) / 255; q = np.s_[y - size:y + size]; h = np.clip(cv2.GaussianBlur(m, (0, 0), 7) * 3, 0, .8)[..., None]; img[q] = img[q] * (1 - h) + PAP * .97 * h; img[q] = img[q] * (1 - m[..., None]) + col * m[..., None]
label(MAP, 'Makkah', 930, 900, 92)
for r, c in ((19, INK), (12, PAP), (8, RED)): cv2.circle(MAP, (1360, 982), r, tuple(float(v) for v in c), -1, cv2.LINE_AA)
label(MAP, "Sana'a", 2690, 2830, 76); cv2.circle(MAP, (2634, 2847), 13, tuple(float(v) for v in INK), -1, cv2.LINE_AA)

def view(cx, cy, z, tilt, roll, f=1500.):
    c, s, cr, sr = math.cos(tilt), math.sin(tilt), math.cos(roll), math.sin(roll); R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) @ np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]])
    Rt = np.array([0, 0, f * z]) - R @ np.array([cx, cy, 0]); K = np.array([[f, 0, W / 2], [0, f, Hh * .52], [0, 0, 1]])
    return K @ np.column_stack([R[:, 0], R[:, 1], Rt]), K, R, Rt
def elephant(img, i, x, y, h, dark=0., flip=False, blur=0.):
    """one photograph of the walk, feet at x, y, h pixels high"""
    e = EL[WALK[i % len(WALK)]].astype(np.float32); s = h / 800; M = np.float32([[s, 0, x - 700 * s], [0, s, y - 940 * s]]); k = max(.1, .42 / s) if s < .8 else 0
    if k: e = cv2.GaussianBlur(e, (0, 0), k)
    g = cv2.warpAffine(e[..., 0], M, (W, Hh), flags=cv2.INTER_CUBIC if s > .7 else cv2.INTER_LINEAR, borderValue=90) / 255; a = cv2.warpAffine(e[..., 1], M, (W, Hh)) / 255
    if blur: a, g = cv2.GaussianBlur(a, (0, 0), blur), cv2.GaussianBlur(g, (0, 0), blur)
    g = np.clip((g - .10) * 1.22, 0, 1)[..., None]; col = (INK * .55 * (1 - g) + np.array([.86, .77, .62], np.float32) * g) * (1 - dark); return img * (1 - a[..., None]) + col * a[..., None]

def scene_map(t, bare=False):
    d = T['walk']; u = ease((t + .9) / (d + 1.6)) * .93 + .05 * t / d; n = int(np.clip(u, 0, 1) * (len(WAY) - 1)); hx, hy = WAY[n]; ahead = WAY[max(0, n - 40)]
    k = ease((t - T['close'][0]) / (T['close'][1] - T['close'][0])); z = 1.62 - .30 * ease(t / 2.2) - .52 * k; tilt = .30 + .62 * ease(t / 3.4) - .10 * k; cx = hx * .86 + ahead[0] * .14 - 150 * (1 - k) + 40 * k; cy = hy * .9 + ahead[1] * .1 - 220 * (1 - k) - 150 * k
    m = MAP; x0, y0 = int(max(0, cx - 2300)), int(max(0, cy - 3200)); x1, y1 = int(min(MW, cx + 2300)), int(min(MH, cy + 3400)); sub = m[y0:y1, x0:x1].copy(); pts = np.int32((WAY[:n + 1] - (x0, y0)) * 8)
    if n > 2:
        a = np.zeros(sub.shape[:2], np.uint8); cv2.polylines(a, [pts], False, 255, 11, cv2.LINE_AA, 3); a = cv2.GaussianBlur(a, (0, 0), 1.6).astype(np.float32)[..., None] / 255 * .92; sub = sub * (1 - a) + RED * a
    P, K, R, Rt = view(cx - x0, cy - y0, z, tilt, .05 - .09 * ease(t / d)); 
    if z > 1.2: sub = cv2.GaussianBlur(sub, (0, 0), .35 * z)
    img = cv2.warpPerspective(sub, P, (W, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    q = P @ np.array([hx - x0, hy - y0, 1]); sx, sy, dep = q[0] / q[2], q[1] / q[2], q[2]; h = 360 * 1500 / dep * (1 + .05 * k)
    # far part of the sheet out of focus, like a lens close to a table
    inv = np.linalg.inv(P); w_ = 1 / (inv[2, 0] * xx + inv[2, 1] * yy + inv[2, 2]); b = np.clip(np.abs(w_ / dep - 1) * 2.6 - .32, 0, 1)[..., None]; bl = cv2.resize(cv2.GaussianBlur(cv2.resize(img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), (0, 0), 4), (W, Hh)); img = img * (1 - b) + bl * b
    sh = np.zeros((Hh, W), np.uint8); cv2.ellipse(sh, (int(sx + h * .10), int(sy + 2)), (int(h * .62), int(h * .10)), 0, 0, 360, 255, -1, cv2.LINE_AA); sh = cv2.GaussianBlur(sh, (0, 0), h * .035).astype(np.float32)[..., None] / 255; img *= 1 - .55 * sh * np.array([.9, 1, 1.05], np.float32)
    img = img * (1.02 * np.array([1, .985, .95], np.float32)); return (img, (sx, sy + h * .03, h)) if bare else elephant(img, int(t * 12), sx, sy + h * .03, h)

# --- the hills of Makkah, drawn like an old panorama from the real heights ---
def hills():
    q = np.load(H / 'makkah.npz'); D = cv2.GaussianBlur(q['d'].astype(np.float32), (0, 0), 4); fx, fy = q['c']; Ls = []; wv = 1500
    for g, (r0, r1, st, base, sc, sx, fog) in enumerate(((900, 640, -7, 930, .30, 1.3, .60), (620, 330, -6, 1010, .30, 1.7, .28), (300, -120, -5, 1120, .24, 2.6, 0))):
        c = np.tile(PAP[None, None] * .93, (Hh, wv, 1)).astype(np.float32); a = np.zeros((Hh, wv), np.float32); rows = list(range(r0, r1, st)); ref = np.percentile(D[int(fy) - 60:int(fy) + 60], 40)
        for j, r in enumerate(rows):
            y = int(fy + (r - 480) * .9) % D.shape[0]; xs = (fx + (np.arange(wv) - wv / 2) / sx) ; line = np.interp(xs % D.shape[1], np.arange(D.shape[1]), D[y]); u = j / len(rows); yb = base + u * (110 if g < 2 else 430) - (line - ref) * sc * .95; yb = cv2.GaussianBlur(yb.astype(np.float32)[None], (0, 0), 2.2)[0]; m = np.arange(Hh)[:, None] >= yb[None]; dx = np.gradient(yb)
            c[m] = (PAP * (.90 + .04 * u))[None]; a[m] = 1
            p = np.int32(np.column_stack([np.arange(wv), yb]) * 8); w_ = 1; col = INK * .9 + PAP * .1; cv2.polylines(c, [p], False, tuple(float(v) for v in col), 1, cv2.LINE_AA, 3)
            for x in range(int(rng.integers(0, 5)), wv, 5):  # hachures on the side away from the light
                s = dx[x]; ln = 4 + 24 * np.clip(s * 1.5 + .10, 0, 1) * rng.uniform(.6, 1.25)
                if ln > 7: cv2.line(c, (int(x * 8), int(yb[x] * 8)), (int((x + ln * .28) * 8), int((yb[x] + ln) * 8)), tuple(float(v) for v in col), 1, cv2.LINE_AA, 3)
        c = c * (1 - fog) + PAP * .97 * fog; Ls.append((c, a))
    return Ls
HILL = None
def birds():
    n = 3600; r = np.random.default_rng(4); z = r.uniform(0, 1, n) ** .55; return dict(z=z, x=r.uniform(-.35, 1.0, n), y=r.normal(.34, .23, n), ph=r.uniform(0, 4, n), sp=r.uniform(.85, 1.2, n), t0=r.beta(2.2, 1.25, n), o=np.argsort(-z))
FL = birds(); FROM = (500, 1110, 450)
def scene_sky(t, bare=False):
    global HILL
    if HILL is None: HILL = hills()
    dk = ease((t - T['dark'][0]) / (T['dark'][1] - T['dark'][0])); push = 1 + .10 * t / T['sky']
    img = np.tile((PAP * 1.0)[None, None], (Hh, W, 1)).astype(np.float32) * (1.05 - .16 * (yy / Hh))[..., None]
    # engraved sky: fine level lines that thicken as it darkens
    wob = 3 * np.sin(xx / 210 + yy / 90); per = 9.; L = np.abs(((yy + wob) / per) % 1 - .5) * 2; th = np.clip(.10 + .20 * (1 - yy / 1000) + .75 * dk * (1 - .35 * yy / 1000), 0, 1); k = np.clip((th - L) * 4 + .3, 0, 1) * (yy < 1500); img = img * (1 - .8 * k[..., None]) + INK * .8 * k[..., None]
    for i, (c, a) in enumerate(HILL):
        s = push ** (1 + i * .5); dx = (-60 + 46 * t) * (.35 + .5 * i) - 210; M = np.float32([[s, 0, W / 2 - s * (750 + dx * .4) + 0], [0, s, 1150 - s * 1150 + 40 * i * 0]]); m = cv2.warpAffine(a, M, (W, Hh))[..., None]; img = img * (1 - m) + cv2.warpAffine(c, M, (W, Hh), borderValue=tuple(float(v) for v in PAP * .93)) * m
        if i == 1: pass
    stop = T['stop']; i = int((min(t, stop) + T['cut'][0]) * 12); k_ = ease((t - T['cut'][1] + T['cut'][0]) / 4); ex, gy, eh = [a_ * (1 - k_) + b_ * k_ for a_, b_ in zip(FROM, (560, 1235, 520))]; q_ = eh / 420
    if bare: s_ = np.zeros((Hh, W), np.uint8); cv2.ellipse(s_, (int(ex + 20 * q_), int(gy - 6)), (int(245 * q_), int(20 * q_)), 0, 0, 360, 255, -1, cv2.LINE_AA); img = img * (1 - .5 * cv2.GaussianBlur(s_, (0, 0), 9).astype(np.float32)[..., None] / 255); return img * (1 - np.array([.50, .52, .46], np.float32) * dk), (ex, gy, eh), i
    sh = np.zeros((Hh, W), np.uint8); cv2.ellipse(sh, (int(ex + 20 * q_), int(gy - 6)), (int(245 * q_), int(20 * q_)), 0, 0, 360, 255, -1, cv2.LINE_AA); img *= 1 - .5 * cv2.GaussianBlur(sh, (0, 0), 9).astype(np.float32)[..., None] / 255
    img = elephant(img, i, ex, gy, eh); up = np.clip(1.15 - yy / 1050, 0, 1)[..., None]; img = img * (1 - dk * (.46 + .36 * up) * np.array([.94, 1, 1.05], np.float32))
    b = t - T['birds']
    if b > -1.2:
        A = np.zeros((Hh, W), np.float32)
        for j in FL['o']:
            z = FL['z'][j]; s = .10 + 1.05 * (1 - z) ** 2.2; u = (b + 1.2 - T['flock'] * FL['t0'][j]) * FL['sp'][j]
            if u < 0: continue
            sz = int(280 * s); x = int(W * 1.12 + sz - u * (420 + 1500 * (1 - z) ** 1.6) + FL['x'][j] * 160); y = int(Hh * (FL['y'][j] * .82) + 36 * math.sin(u * 2.1 + FL['ph'][j]) - sz / 2 - 60 * u)
            if x < -sz or x >= W or y < -sz or y >= Hh: continue
            w_ = WING[int(t * 15 * (1.25 - .4 * s) + FL['ph'][j]) % 4]; w_ = cv2.resize(w_, (sz, sz), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
            if s > .55: w_ = cv2.GaussianBlur(w_, (0, 0), 1.5 + 9 * (s - .55))
            x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + sz, W), min(y + sz, Hh); A[y0:y1, x0:x1] = np.maximum(A[y0:y1, x0:x1], w_[y0 - y:y1 - y, x0 - x:x1 - x] / 255. * (.55 + .45 * min(1, s * 2.2)))
        img = img * (1 - A[..., None]) + INK * .30 * A[..., None]
    return img

def text(img, s, y, size, al, col=CREAM, font=None, sh=.75, ar=False, halo=INK * .35):
    if al <= 0: return
    f = ImageFont.truetype(str(H / 'Amiri-Bold.ttf'), size) if ar else fell(size, font or 'rm'); l = Image.new('L', (W, size * 3)); kw = dict(direction='rtl', language='ar') if ar else {}; ImageDraw.Draw(l).text((W / 2, size * 1.5), s, font=f, fill=255, anchor='mm', **kw); m = np.array(l, np.float32) / 255 * al; q = np.s_[int(y - size * 1.5):int(y - size * 1.5) + size * 3]; g = np.clip(cv2.GaussianBlur(m, (0, 0), 15) * 2.4, 0, sh)[..., None]; img[q] = img[q] * (1 - g) + halo * g; img[q] = img[q] * (1 - m[..., None]) + col * m[..., None]
DONE = []
def frame(t):
    global FROM
    a, b = T['cut']; k = ease((t - a) / (b - a))
    if k <= 0: img = scene_map(t)
    elif k >= 1:
        if not DONE: FROM = scene_map(b, True)[1]; DONE.append(1)
        img = scene_sky(t - a)
    else:  # the elephant stays where it is; the sheet turns into the sky it shows: one dissolves into the other along the ink
        A, FROM = scene_map(t, True); B, _, i = scene_sky(t - a, True); lum = cv2.GaussianBlur(A.mean(2), (0, 0), 3); m = np.clip((k * 1.5 - .25 - (lum - .45) * .5) * 1.6, 0, 1); m = ease(m)[..., None]; img = elephant(A * (1 - m) + B * m, i, *FROM)
    e = ease((t - T['black'][0]) / (T['black'][1] - T['black'][0])); img = img * (1 - e) + INK * .16 * e
    n = int(t * FPS); fl = 1 + .012 * math.sin(n * 1.7) + .010 * math.sin(n * .63); img = img * (VIG * fl)[..., None]
    img = cv2.warpAffine(img, np.float32([[1, 0, .7 * math.sin(n * 1.3)], [0, 1, .9 * math.sin(n * .9)]]), (W, Hh), borderMode=cv2.BORDER_REFLECT); g = GR[n % 8] * .024; img = img + (np.roll(g, (n * 137) % 900, 0))[..., None]
    r = np.random.default_rng(n)
    for _ in range(int(r.integers(0, 4))): x, y = r.integers(0, W), r.integers(0, Hh); cv2.circle(img, (int(x), int(y)), int(r.integers(1, 4)), (.12, .1, .08) if r.random() < .6 else (.95, .9, .8), -1, cv2.LINE_AA)
    for t0, t1, en, ar in T['say']:  # printed in ink on the paper; in cream once the sky is dark
        al = float(ease((t - t0) / .22) * ease((t1 - t) / .18)); c, h = (INK * .55, PAP * 1.02) if t0 < 14.7 else (CREAM, INK * .3); z = min(96, int(96 * 960 / fell(96).getlength(en)))
        text(img, en, 1484, z, al, c, sh=.9, halo=h); text(img, ar, 1604, 68, al, c, sh=.9, ar=True, halo=h)
    al = float(ease((t - T['title']) / .7)); text(img, 'The army', 800, 150, al); text(img, 'and the elephant', 960, 118, al); text(img, "Told in the Qur'an, chapter 105", 1130, 50, float(ease((t - T['title'] - .5) / .6)), font='it')
    al = float(ease((t - T['photo'][0]) / .4) * ease((T['photo'][1] - t) / .4)); text(img, 'Elephant photographed in 1887', 300, 60, al, INK * .6, font='it', sh=.8, halo=PAP)
    return (np.clip(img, 0, 1) ** .97 * 255 + .5).astype(np.uint8)
def main():
    if sys.argv[1] == 'still':
        fr = [cv2.resize(frame(float(s)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for s in sys.argv[3:]]; n = 5; fr += [np.zeros_like(fr[0])] * (-len(fr) % n); Image.fromarray(np.vstack([np.hstack(fr[i:i + n]) for i in range(0, len(fr), n)])).save(sys.argv[2], quality=92)
    else:
        N = round((T['end'] + LONGER) * FPS); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, N); p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{Hh}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', sys.argv[1]], stdin=subprocess.PIPE)
        for i in range(a, min(b, N)): p.stdin.write(frame(clock(i / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0; print(sys.argv[1], a, min(b, N))
if __name__ == '__main__': main()
