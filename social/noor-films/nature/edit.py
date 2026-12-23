"""Creations of Allah: a documentary made of real footage. One shot becomes the next through its own light: the brightest parts of the old picture open first.
Usage: python3 edit.py <edit.json> <footage dir> <frames out> [step]. edit.json: {"fps", "dur", "shots": [{"clip", "t0", "from", "speed", "zoom": [a, b], "x": 0, "gain", "sat", "tint"}], "blend": seconds}"""
import json, os, subprocess, sys
import numpy as np, cv2
E = json.load(open(sys.argv[1])); src, out = sys.argv[2:4]; step = int(sys.argv[4]) if len(sys.argv) > 4 else 1; os.makedirs(out, exist_ok=True); W, H = 1080, 1920; fps = E['fps']; S = E['shots']; N = int(E['dur'] * fps); rng = np.random.default_rng(1)
class Clip:
    def __init__(s, f): s.c = cv2.VideoCapture(f); s.n = int(s.c.get(7)); s.i = -1; s.a = None
    def at(s, k):  # frames in between are blended, so slowed footage stays smooth
        k = min(max(k, 0), s.n - 2); j = int(k)
        if j < s.i: s.c.set(1, j); s.i = j - 1
        while s.i < j + 1:
            ok, f = s.c.read(); s.i += 1
            if not ok: break
            s.a, s.b = getattr(s, 'b', f), f
        return cv2.addWeighted(s.a, 1 - (k - j), s.b, k - j, 0) if k > j else s.a
C = [Clip(f"{src}/{s['clip']}.mp4") for s in S]; yy, xx = np.mgrid[0:H, 0:W]; vig = (1 - .42 * np.clip(np.hypot((xx - W / 2) / W * 1.15, (yy - H * .47) / H * 1.05) * 1.5 - .35, 0, 1) ** 1.5)[..., None].astype(np.float32); grain = [cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (3, 3), 0) for _ in range(6)]
sm = lambda a, b, x: (lambda k: k * k * k * (k * (6 * k - 15) + 10))(np.clip((x - a) / (b - a), 0, 1))
def pic(i, t):
    s = S[i]; end = S[i + 1]['t0'] + E['blend'] if i + 1 < len(S) else E['dur']; u = (t - s['t0']) / (end - s['t0']); f = C[i].at(s['from'] * 30 + (t - s['t0']) * 30 * s.get('speed', 1)); z = s['zoom'][0] * (s['zoom'][1] / s['zoom'][0]) ** (u * u * (3 - 2 * u) * .4 + u * .6); r = np.radians(s.get('roll', 0) * u)
    m = cv2.getRotationMatrix2D((W * (.5 + s.get('cx', 0)), H * (.5 + s.get('cy', 0))), np.degrees(r), z); m[0, 2] -= s.get('cx', 0) * W * min(1, z - 1); f = cv2.warpAffine(f, m, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) / 255
    if s.get('gold'): g = np.clip(f.max(2) * .55 + f[..., 1] * .75, 0, 1); f = np.stack([np.interp(g, [0, .35, .6, .85, 1], v) for v in ([0, .02, .10, .45, .85], [0, .16, .46, .82, .97], [0, .42, .88, 1.05, 1.1])], 2).astype(np.float32)
    g = f.mean(2, keepdims=True); f = g + (f - g) * s.get('sat', 1.08); f = np.clip(f * s.get('gain', 1), 0, 1.4); f = f * f * (3 - 2 * np.clip(f, 0, 1)) * .55 + f * .45; return np.clip(f, 0, 1.2) * np.float32(s.get('tint', [1, 1, 1]))
for n in range(0, N, step):
    t = n / fps; i = max(k for k, s in enumerate(S) if s['t0'] <= t + 1e-6); f = pic(i, t); B = E['blend']
    if i and t < S[i]['t0'] + B:
        k = float(sm(0, 1, (t - S[i]['t0']) / B)); o = pic(i - 1, t); L = cv2.GaussianBlur(cv2.resize(o, (W // 8, H // 8), interpolation=cv2.INTER_AREA).max(2), (0, 0), 7); L = cv2.resize((L - L.min()) / max(1e-3, L.max() - L.min()), (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; m = np.clip((k * 1.9 - (1 - L) * .9) / 1.0, 0, 1); m = m * m * (3 - 2 * m); edge = np.clip(1 - np.abs(m - .5) * 2, 0, 1) ** 1.5; f = o * (1 - m) + f * m + edge * np.float32([.75, .92, 1.]) * .30 * np.sin(np.pi * k)
    b = cv2.GaussianBlur(cv2.resize(np.clip(f - .62, 0, 1), (W // 6, H // 6), interpolation=cv2.INTER_AREA), (0, 0), 14); f = f + cv2.resize(b, (W, H)) * .75; f *= vig; f += cv2.resize(grain[(n * 5) % 6], (W, H))[..., None] * .016
    fade = sm(0, .7, t) * 1. if E.get('fadein') else 1; end = 1 - sm(E['dur'] - .6, E['dur'], t); cv2.imwrite(f'{out}/{n:05d}.jpg', np.clip(f * fade * end * 255, 0, 255).astype(np.uint8), [1, 96])
print(N // step, 'frames')
