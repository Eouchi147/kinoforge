"""Which moment of the new reading belongs to which moment of the old one, so that the picture follows the words (both files hold the same words). follow.py <old file> <new file> -> [[old s, new s], ...]"""
import sys, json, numpy as np, subprocess
from scipy.fft import dct
SR, HOP = 16000, 320
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4')
def mel(n=40, nf=512):
    m = lambda f: 2595 * np.log10(1 + f / 700); p = 700 * (10 ** (np.linspace(m(100), m(6000), n + 2) / 2595) - 1); b = np.fft.rfftfreq(nf, 1 / SR); F = np.zeros((n, len(b)))
    for i in range(n): F[i] = np.clip(np.minimum((b - p[i]) / (p[i + 1] - p[i]), (p[i + 2] - b) / (p[i + 2] - p[i + 1])), 0, None)
    return F
def feat(x):
    n = (len(x) - 512) // HOP; fr = x[np.arange(n)[:, None] * HOP + np.arange(512)] * np.hanning(512); P = np.abs(np.fft.rfft(fr, axis=1)) ** 2 @ mel().T; e = 10 * np.log10(P.sum(1) + 1e-9); v = e > np.percentile(e, 95) - 30; C = dct(np.log(P + 1e-7), axis=1, norm='ortho')[:, 1:15]; C = (C - C[v].mean(0)) / (C[v].std(0) + 1e-6); C[~v] = 0
    a, b = np.where(v)[0][[0, -1]]; return np.concatenate([C, 3.0 * v[:, None]], 1)[a:b + 1], a * HOP / SR, (b + 1) * HOP / SR
STEPS = [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (1, 4), (4, 1)]  # a sound may be held up to four times as long as by the other reciter, never without end
def follow(old, new, every=1.2):
    A, a0, a1 = feat(load(old)); B, b0, b1 = feat(load(new)); A, B = A[::2], B[::2]; n, m, H = len(A), len(B), 2 * HOP / SR; C = np.sqrt(((A[:, None] - B[None]) ** 2).sum(-1)); D = np.full((n + 1, m + 1), 1e9); D[0, 0] = 0; G = np.zeros((n + 1, m + 1), int)
    for i in range(1, n + 1):
        for k, (p, q) in enumerate(STEPS):
            if i < p or m < q: continue
            j, l = np.arange(q, m + 1), max(p, q); v = D[i - p, j - q] + sum(C[i - 1 - r * p // l, j - 1 - r * q // l] for r in range(l)) / l * (p + q) / 2 + .3 * abs(p - q); u = v < D[i, j]; D[i, j[u]] = v[u]; G[i, j[u]] = k
    i, j, P = n, m, []; assert D[n, m] < 1e8, 'the two readings are too different in length'
    while i and j: P.append((i, j)); p, q = STEPS[G[i, j]]; i -= p; j -= q
    P = np.array(P[::-1]) * H; k = max(1, round((a1 - a0) / every)); K = [[a0, b0]]
    for t in np.linspace(0, a1 - a0, k + 1)[1:-1]: K.append([a0 + t, max(K[-1][1] + .1, float(np.interp(t, P[:, 0], P[:, 1])) + b0)])
    K.append([a1, b1]); return [[round(float(x), 3), round(float(y), 3)] for x, y in K]
if __name__ == '__main__': print(json.dumps(follow(sys.argv[1], sys.argv[2])))
