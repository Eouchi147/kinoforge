"""The last step of a long film: the pieces of each shot are read in order, melted into each other over one second, the lamps breathe a little, the words come and go softly, and the voice and the air go under it.
finish.py film-cave <pieces dir> <words dir> <out.mp4> <w> <h> [from second] [to second]   (no voice yet: silent film)"""
import glob, json, math, os, subprocess, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); f, pd, wd, out = sys.argv[1:5]; w, h = map(int, sys.argv[5:7]); F = json.load(open(f'{H}/{f}.film.json')); FPS = F['fps']; a0, b0 = [round(float(x) * FPS) for x in sys.argv[7:9]] or (0, F['frames']); FADE = F.get('fade', 24); W = json.load(open(f'{wd}/words.json')) if wd != '-' else []; S = F['shots']; LAMP = {'house', 'inside', 'lamps', 'scroll', 'hands'}
sm = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1., max(0., x)))
_dis = None
def between(a, b, t):  # the picture between two frames: both are moved along the way everything goes, then mixed
    global _dis
    if t < .02 or t > .98: return a if t < .5 else b
    _dis = _dis or cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); g = [cv2.cvtColor(cv2.resize(z, (w // 3, h // 3), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for z in (a, b)]; f = cv2.resize(_dis.calc(*g, None), (w, h)) * 3.; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    p = cv2.remap(a, X - f[..., 0] * t, Y - f[..., 1] * t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); q = cv2.remap(b, X + f[..., 0] * (1 - t), Y + f[..., 1] * (1 - t), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return cv2.addWeighted(p, 1 - t, q, t, 0)
class Shot:  # a shot whose pieces are a little shorter than its words (never more than a tenth) runs that much slower
    def __init__(s, i):
        s.i, s.p, s.q, s.k, s.a, s.b = i, None, sorted(glob.glob(f'{pd}/{i:03d}-*.mkv')), -1, None, None; s.r = 1
        if S[i]['scene']:
            have = sum(sum(not l.startswith('#') for l in subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-map', '0:v', '-c', 'copy', '-f', 'framecrc', '-'], capture_output=True, text=True, check=True).stdout.splitlines()) for p in s.q); need = S[i]['frames']
            assert have >= need * .9 and have > 1, ('missing pictures', i, S[i]['line'], need - have)
            if have < need - 2: s.r = have / need; print('slower', i, have, 'of', need, flush=True)
    def read(s):
        while True:
            if s.p is None:
                if not s.q: return s.b
                s.p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', s.q.pop(0), '-vf', f'scale={w}:{h}:in_color_matrix=bt709', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
            r = s.p.stdout.read(w * h * 3)
            if len(r) == w * h * 3: return np.frombuffer(r, np.uint8).reshape(h, w, 3)
            s.p.wait(); s.p = None
    def get(s, n):  # frames are asked for in order
        if not S[s.i]['scene']: return np.zeros((h, w, 3), np.uint8)
        x = (n - S[s.i]['first']) * s.r; k = int(x)
        while s.k < k + (s.r < 1): s.a, s.b, s.k = s.b, s.read(), s.k + 1
        return s.b if s.r == 1 else between(s.a, s.b, x - k)
    def end(s):
        if s.p: s.p.stdout.close(); s.p.kill(); s.p.wait()
_w, _sh = {}, {}; _deep = .70 * np.exp(-((np.linspace(-1, 1, w // 8)[None] / 2.1) ** 2 + (np.linspace(-1, 1, h // 8)[:, None] / 1.9) ** 2)).astype(np.float32)
def shade(a):  # a wide, soft dark place under the words, at an eighth of the size: (strength, box)
    m = cv2.resize(a, (w // 8, h // 8), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; m = np.pad(m, 90); k = h / 1080
    g = sum(u * np.clip(cv2.GaussianBlur(m, (0, 0), r * k) * v, 0, 1) for r, u, v in ((9, .5, 3.2), (24, .5, 4.5))); return np.clip(g[90:-90, 90:-90], 0, 1)
def under(c, on):  # only where the picture is bright behind them; it comes and goes with the words
    m, f = None, 0
    for p, o in on:
        word(p); z = _sh[p] * o
        if '-' in p: z = z * .15; f = max(f, o)  # a verse: its lines come one by one, and the whole picture steps back, most in the middle
        m = z if m is None else np.minimum(1, m + z)
    if m is not None: m = np.minimum(m + f * _deep, .92)
    if m is None or m.max() < .004: return c
    lum = cv2.resize(np.clip(c, 0, 255).astype(np.uint8), (w // 8, h // 8), interpolation=cv2.INTER_AREA).astype(np.float32) @ np.array((.11, .59, .30), np.float32); lum = cv2.GaussianBlur(lum, (0, 0), 9 * h / 1080)
    d = 1 - m * np.clip((lum - 30) / 85, 0, 1) * .72; return c * cv2.resize(d, (w, h), interpolation=cv2.INTER_LINEAR)[..., None]
def word(n):  # (premultiplied colour, 1 - alpha, box)
    if n not in _w:
        i = cv2.imread(f'{wd}/{n}.png', -1); i = i if i.shape[1] == w else cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); ys, xs = np.where(i[..., 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q = i[y0:y1, x0:x1].astype(np.float32); al = q[..., 3:] / 255; _w[n] = (q[..., :3] * al, al, (y0, y1, x0, x1)); _sh[n] = shade(i[..., 3]); [(_w.pop(k), _sh.pop(k)) for k in list(_w)[:-14]]
    return _w[n]
def shown(t):
    for i, x in enumerate(W):
        a, d = x['at'], x['secs']; n = len(x['png']); nxt = W[i + 1]['at'] if i + 1 < len(W) else 1e9; b = max(a + d, min(nxt - .12, a + d + .5)) if x['kind'] == 'line' else a + d
        if a - .1 < t < b + .6:
            for k, p in enumerate(x['png']):
                s = a + ((x['starts'][k] - .7 if 'starts' in x else .8 + k * (d - 5.) / n) if x['kind'] == 'verse' else .1); e = b - (.9 if x['kind'] == 'verse' else .25); o = sm((t - s) / (1.4 if x['kind'] == 'verse' else .35)) * (1 - sm((t - e) / (.9 if x['kind'] == 'verse' else .3)))
                if o > .003: yield p, o
    T = F['frames'] / FPS - 5.2; o = sm((t - T) / 1.4) * (1 - sm((t - T - 3.9) / 1.1))
    if o > .003 and W: yield 'title', o
rng = np.random.default_rng(4); yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j].astype(np.float32); vig = (1 - .13 * np.clip(xx ** 2 * .7 + yy ** 2 * .6 - .3, 0, 1))[..., None]; G = [np.repeat(rng.normal(0, 1.5, (h, w, 1)).astype(np.float32), 3, 2) for _ in range(6)]
FL = [(rng.uniform(0, 1), rng.uniform(0, 1), d, rng.uniform(0, 6.3)) for d, m in ((.25, 150), (.5, 90), (1., 34)) for _ in range(m)]; SP = {}
def falling(t):  # a slow fall of light, like snow that never lands: far and small, or near and soft; nothing has a shape
    a = np.zeros((h + 200, w + 200), np.float32); H1 = h * .92
    for x0, y0, d, p in FL:
        y = (y0 + t * (.012 + .040 * d)) % 1.; x = (x0 + .010 * math.sin(t * .35 + p) * (.5 + d) + .004 * t * d) % 1.; o = min(1., y / .12) * sm((1 - y) / .35) * (.62 + .38 * math.sin(t * (.7 + .5 * d) + p)) * (1.5 if d < .4 else 1.2 if d < .8 else .42); r = max(1.2, h / 1080 * (2.6 if d < .4 else 5. if d < .8 else 15.)); k = round(r, 1)
        if k not in SP: q = int(4 * r) + 1; g = np.mgrid[-q:q + 1, -q:q + 1].astype(np.float32); u = np.hypot(*g) / r; SP[k] = np.exp(-u * u) + .16 * np.exp(-u * 1.3)
        z = SP[k]; q = len(z) // 2; X_, Y_ = int(100 + x * w), int(100 + y * H1); a[max(0, Y_ - q):Y_ + q + 1, max(0, X_ - q):X_ + q + 1] += o * z[max(0, q - Y_):, max(0, q - X_):][:a.shape[0] - max(0, Y_ - q), :a.shape[1] - max(0, X_ - q)]
    a = a[100:-100, 100:-100]; return (a + .55 * cv2.resize(cv2.GaussianBlur(cv2.resize(a, (w // 8, h // 8), interpolation=cv2.INTER_AREA), (0, 0), h / 260), (w, h)))[..., None] * np.array((150, 205, 240), np.float32)
X = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-movflags', '+faststart', out], stdin=subprocess.PIPE); live = {}
for n in range(a0, b0):
    t = n / FPS; on = [i for i, s in enumerate(S) if s['first'] <= n < s['first'] + s['frames']]
    for i in list(live):
        if i not in on: live.pop(i).end()
    c = None
    for i in on:
        if i not in live: live[i] = Shot(i)
        q = live[i].get(n)
        if S[i]['set'] in LAMP and S[i]['scene']:  # the lamp breathes: only the warm, bright parts move
            z = cv2.resize(q, (w // 8, h // 8), interpolation=cv2.INTER_AREA).astype(np.float32); m = cv2.GaussianBlur(np.clip((z[..., 2] - z[..., 0]) / 90, 0, 1) * np.clip(z[..., 2] / 200, 0, 1), (0, 0), w / 90); k = .022 * math.sin(t * 7.3 + i) + .018 * math.sin(t * 11.9 + 2 * i) + .012 * math.sin(t * 23.1); q = q.astype(np.float32) * (1 + k * cv2.resize(m, (w, h)))[..., None]
        if S[i]['set'] == 'fall': q = np.asarray(q, np.float32); f_ = falling(t); q = q + f_ * (1 - q / 300)
        k = sm((n - S[i]['first'] + .5) / FADE) if i else 1; c = q.astype(np.float32) if c is None else c * (1 - k) + q * k
    c = c * vig * sm((t + 1 / FPS) / F.get('open', 1.5 if FADE == 24 else .04)) * (1 - sm((t - F['frames'] / FPS + (1.4 if FADE == 24 else .6)) / (1.3 if FADE == 24 else .55))) + G[n % 6]
    vis = list(shown(t)); c = under(c, vis)
    for p, o in vis: q, al, (y0, y1, x0, x1) = word(p); c[y0:y1, x0:x1] = c[y0:y1, x0:x1] * (1 - al * o) + q * o
    X.stdin.write(np.clip(c, 0, 255).astype(np.uint8).tobytes())
X.stdin.close(); assert X.wait() == 0; print('done', out, (b0 - a0) / FPS, 's')
