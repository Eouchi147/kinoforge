"""The last step of a long film: the pieces of each shot are read in order, melted into each other over one second, the lamps breathe a little, the words come and go softly, and the voice and the air go under it.
finish.py film-cave <pieces dir> <words dir> <out.mp4> <w> <h> [from second] [to second]   (no voice yet: silent film)"""
import glob, json, math, os, subprocess, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); f, pd, wd, out = sys.argv[1:5]; w, h = map(int, sys.argv[5:7]); F = json.load(open(f'{H}/{f}.film.json')); FPS = F['fps']; a0, b0 = [round(float(x) * FPS) for x in sys.argv[7:9]] or (0, F['frames']); FADE = F.get('fade', 24); W = json.load(open(f'{wd}/words.json')) if wd != '-' else []; S = F['shots']; LAMP = {'house', 'inside', 'lamps', 'scroll', 'hands'}
sm = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1., max(0., x)))
class Shot:
    def __init__(s, i): s.i, s.p, s.q, s.at = i, None, sorted(glob.glob(f'{pd}/{i:03d}-*.mkv')), S[i]['first']; s.last = None
    def get(s, n):  # frames are asked for in order
        if not S[s.i]['scene']: return np.zeros((h, w, 3), np.uint8)
        while s.at <= n:
            if s.p is None:
                if not s.q: break
                s.p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', s.q.pop(0), '-vf', f'scale={w}:{h}:in_color_matrix=bt709', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
            r = s.p.stdout.read(w * h * 3)
            if len(r) < w * h * 3: s.p.wait(); s.p = None; continue
            s.last = r; s.at += 1
        assert s.last is not None and s.at > n - 2, ('missing pictures', s.i, S[s.i]['line'], n - s.at); return np.frombuffer(s.last, np.uint8).reshape(h, w, 3)
    def end(s):
        if s.p: s.p.stdout.close(); s.p.kill(); s.p.wait()
_w = {}
def word(n):  # (premultiplied colour, 1 - alpha, box)
    if n not in _w:
        i = cv2.imread(f'{wd}/{n}.png', -1); i = i if i.shape[1] == w else cv2.resize(i, (w, h), interpolation=cv2.INTER_AREA); ys, xs = np.where(i[..., 3] > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; q = i[y0:y1, x0:x1].astype(np.float32); al = q[..., 3:] / 255; _w[n] = (q[..., :3] * al, al, (y0, y1, x0, x1)); [_w.pop(k) for k in list(_w)[:-14]]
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
        k = sm((n - S[i]['first'] + .5) / FADE) if i else 1; c = q.astype(np.float32) if c is None else c * (1 - k) + q * k
    c = c * vig * sm(t / (1.5 if FADE == 24 else .3)) * (1 - sm((t - F['frames'] / FPS + (1.4 if FADE == 24 else .6)) / (1.3 if FADE == 24 else .55))) + G[n % 6]
    for p, o in shown(t): q, al, (y0, y1, x0, x1) = word(p); c[y0:y1, x0:x1] = c[y0:y1, x0:x1] * (1 - al * o) + q * o
    X.stdin.write(np.clip(c, 0, 255).astype(np.uint8).tobytes())
X.stdin.close(); assert X.wait() == 0; print('done', out, (b0 - a0) / FPS, 's')
