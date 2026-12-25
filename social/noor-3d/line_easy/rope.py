"""The rope of "Make it easy": a chain of loops, each one drawn through the one before, worked out once as a real rope (points at a fixed distance, which cannot pass through each other, on a table) and kept in rope.npz.
`python3 rope.py` makes it again (needs numba, about two minutes). Its clock: 0 to PULL2 three hard pulls at the left end while the last loop is held at the right: it only gets harder. LET: both let go. OPEN: the free end is drawn away, softly, and loop after loop falls open. CURL: only the last curl is left: it is lifted a little and turns itself out. LAST: one line."""
import math, os, sys, time
import numpy as np
from numba import njit
R = .0080; DS = .0072; P = .047; N = 9; FPS = 24; SUB = 24; IT = 14; LET, OPEN, END, CURL, LAST = 5.2, 6.6, 14.2, 12.6, 16.
H = os.path.dirname(os.path.abspath(__file__))
def start():
    """the chain, as a crochet hook makes it: up through the last loop, round, down again, and on underneath"""
    w, h, L = .0195, R * 1.25, []; x0 = -N * P / 2; L += [(x0 - .60, 0, 0), (x0 - .30, .000, 0), (x0 - .10, -.004, 0), (x0 - .03, -.004, -h)]
    for i in range(N):
        x = x0 + i * P; f = 1. if i < N - 1 else 6.6  # the last loop is long: it is the one that is held
        L += [(x, -.45 * w, 0), (x + .30 * P, -.62 * w, 1.7 * h)] + ([(x + .75 * P, -1.02 * w, 1.0 * h)] if i < N - 1 else [(x + q * P, -.95 * w, .4 * h) for q in (.8, 1.8, 3.2, 4.8)]) + [(x + (1.15 if i < N - 1 else f - .4) * P, -.86 * w, .1 * h), (x + (1.44 if i < N - 1 else f) * P, 0, 0), (x + (1.15 if i < N - 1 else f - .4) * P, .86 * w, .1 * h)] + ([(x + .75 * P, 1.02 * w, 1.0 * h)] if i < N - 1 else [(x + q * P, .95 * w, .4 * h) for q in (4.8, 3.2, 1.8, .8)]) + [(x + .30 * P, .62 * w, 1.7 * h), (x, .45 * w, 0), (x + .22 * P, .20 * w, -1.7 * h), (x + .62 * P, -.05 * w, -1.7 * h)]
    x = x0 + (N - 1) * P; L += [(x + 1.2 * P, -.3 * w, -1.7 * h), (x + 1.8 * P, -1.6 * w, -1.2 * h), (x + 2.6 * P, -3.2 * w, 0), (x + 4.5 * P, -4.4 * w, 0), (x + 8 * P, -4.6 * w, 0), (x + 14 * P, -4.8 * w, 0)]
    from scipy.interpolate import splprep, splev
    L = np.array(L); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1) ** .5)]; t, _ = splprep(L.T, u=d, s=0, k=3); q = np.stack(splev(np.linspace(0, d[-1], 20000), t), -1); a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; n = int(a[-1] / DS); u = np.linspace(0, a[-1], n); p = np.stack([np.interp(u, a, q[:, k]) for k in range(3)], -1); p[:, 2] += 2.9 * h + R; hold = int(np.argmin(np.linalg.norm(p - (x0 + (N - 1 + 6.6) * P, 0, 2.9 * h + R), axis=1))); return p, a[-1] / (n - 1), hold
@njit(cache=True, fastmath=True)
def solve(x, v, w, tgt, on, dt, sub, it, ds, r, grav, damp, mu, bend, table):
    n = len(x); D = 2 * r; cell = D * 1.3; M = 4096; head = np.empty(M, np.int64); nxt = np.empty(n, np.int64); pa = np.empty((n * 40, 2), np.int64); h = dt / sub
    for s in range(sub):
        o = x.copy()
        for i in range(n):
            if w[i] > 0: v[i, 2] -= grav * h; x[i] += v[i] * h * (1 - damp * h)
        for k in range(n):
            if on[k]: x[k] = o[k] + (tgt[k] - o[k]) / (sub - s)
        head[:] = -1
        for i in range(n): c = (int(math.floor(x[i, 0] / cell)) * 73856093 ^ int(math.floor(x[i, 1] / cell)) * 19349663 ^ int(math.floor(x[i, 2] / cell)) * 83492791) % M; nxt[i] = head[c]; head[c] = i
        m = 0
        for i in range(n):
            a, b, e = int(math.floor(x[i, 0] / cell)), int(math.floor(x[i, 1] / cell)), int(math.floor(x[i, 2] / cell))
            for p in range(-1, 2):
                for q in range(-1, 2):
                    for z in range(-1, 2):
                        j = head[((a + p) * 73856093 ^ (b + q) * 19349663 ^ (e + z) * 83492791) % M]
                        while j >= 0:
                            if j > i + 4 and m < len(pa):
                                dx, dy, dz = x[i, 0] - x[j, 0], x[i, 1] - x[j, 1], x[i, 2] - x[j, 2]
                                if dx * dx + dy * dy + dz * dz < cell * cell:
                                    dup = False
                                    for y in range(max(0, m - 40), m):
                                        if pa[y, 0] == i and pa[y, 1] == j: dup = True; break
                                    if not dup: pa[m, 0] = i; pa[m, 1] = j; m += 1
                            j = nxt[j]
        for k in range(it):
            for i0 in range(n - 1):
                i = i0 if k % 2 == 0 else n - 2 - i0; j = i + 1; W = w[i] + w[j]
                if W == 0: continue
                d = x[i] - x[j]; l = math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) + 1e-12; c = (l - ds) / l / W; x[i] -= d * (c * w[i]); x[j] += d * (c * w[j])
            for g, st in ((2, bend), (4, bend * .5)):
                for i in range(n - g):
                    j = i + g; W = w[i] + w[j]
                    if W == 0: continue
                    d = x[i] - x[j]; l = math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) + 1e-12; rest = g * ds; lo = rest * (.90 if g == 2 else .70); c = (l - rest) / l / W * st
                    if l < lo: c += (l - lo) / l / W * .5
                    x[i] -= d * (c * w[i]); x[j] += d * (c * w[j])
            for q in range(m):
                i, j = pa[q, 0], pa[q, 1]; d = x[i] - x[j]; l2 = d[0] ** 2 + d[1] ** 2 + d[2] ** 2
                if l2 < D * D:
                    W = w[i] + w[j]
                    if W == 0: continue
                    l = math.sqrt(l2) + 1e-12; c = (l - D) / l / W; dp = D - l; x[i] -= d * (c * w[i]); x[j] += d * (c * w[j])
                    if mu > 0:  # rope drags on rope
                        t = (x[i] - o[i]) - (x[j] - o[j]); nn = d / l; dn = t[0] * nn[0] + t[1] * nn[1] + t[2] * nn[2]; t = t - nn * dn; tl = math.sqrt(t[0] ** 2 + t[1] ** 2 + t[2] ** 2) + 1e-12; f = min(1., mu * dp / tl) / W; x[i] -= t * (f * w[i]); x[j] += t * (f * w[j])
            if table:
                for i in range(n):
                    if x[i, 2] < r and w[i] > 0:
                        dp = r - x[i, 2]; x[i, 2] = r; tx, ty = x[i, 0] - o[i, 0], x[i, 1] - o[i, 1]; tl = math.sqrt(tx * tx + ty * ty) + 1e-12; f = min(1., .55 * dp / tl); x[i, 0] -= tx * f; x[i, 1] -= ty * f
            for i in range(n):
                if on[i]: x[i] = o[i] + (tgt[i] - o[i]) / (sub - s)
        for i in range(n): v[i] = (x[i] - o[i]) / h
        for i in range(n):  # nothing flies
            l = math.sqrt(v[i, 0] ** 2 + v[i, 1] ** 2 + v[i, 2] ** 2)
            if l > 2.5: v[i] *= 2.5 / l
    return m
def ease(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * x * (x * (6 * x - 15) + 10)
def left(t):  # how far the left end is drawn out
    q = sum(k * (ease(a, a + .32, t) - .22 * ease(a + .45, a + 1.05, t)) for k, a in ((.050, .35), (.046, 1.75), (.046, 3.15))); return q - .036 * ease(LET, LET + .9, t)
def run(path=None, say=print):
    x, ds, hold = start(); n = len(x); v = np.zeros_like(x); w = np.ones(n); on = np.zeros(n, bool); L = np.arange(0, 3); Q = np.arange(hold - 2, hold + 3); E = np.arange(n - 3, n)
    for k in (L, Q, E): w[k] = 0; on[k] = True
    b = x.copy(); q0 = time.time(); say(n, 'points', round(ds, 5), 'hold', hold)
    for i in range(60): solve(x, v, w, b, on, 1 / FPS, SUB, IT, ds, R * min(1., .35 + .65 * i / 40), .0, 30., .0, .001, False); v *= .3  # let every strand find its place
    b[:, 2] = np.where(on, R, b[:, 2]); pull = 0.
    for i in range(96):  # laid on the table and drawn snug
        g = b.copy(); g[L, 0] -= .035 * ease(0, 70, i); g[Q, 0] += .02 * ease(0, 70, i); solve(x, v, w, g, on, 1 / FPS, SUB, IT, ds, R, 9.81, 8., .12, .002, True)
    b = np.where(on[:, None], x, b); F = []; far = b[E].copy(); x_end = b[0, 0] - left(9.) + (n - 1) * ds - .035; st = np.zeros(n)
    for i in range(int(CURL * FPS) + 1):
        t = i / FPS; g = b.copy(); g[L, 0] -= left(t)
        if t >= LET + .3: on[Q] = False; w[Q] = 1.
        u = min(1, max(0, (t - OPEN) / (END - OPEN))); s = u * u * (3 - 2 * u) * .5 + .5 * (1 - (1 - u) ** 2.2) if u > 0 else 0.; TR = x_end - far[:, 0].max(); g[E, 0] += TR * s; g[E, 1] = mix(far[:, 1], 0. * far[:, 1], ease(0, 1, u)); solve(x, v, w, g, on, 1 / FPS, SUB, IT, ds, R, 9.81, 5., .10, .002, True); F.append(x.copy())
        if i % 48 == 0: say(f't {t:.1f} width {np.ptp(x[abs(x[:, 0]) < .3, 1]):.3f} high {x[:, 2].max():.3f} stretch {np.linalg.norm(np.diff(x, axis=0), axis=1).max() / ds:.3f} {time.time() - q0:.0f}s')
    a = x[E].copy(); on[:] = False; w[:] = 1.; b = x.copy(); x1 = x[0, 0] + (n - 1) * ds + .10
    for k in (L, E): w[k] = 0; on[k] = True
    for i in range(int((LAST - CURL) * FPS)): u = min(1, (i + 1) / FPS / 2.6); g = b.copy(); g[E, 0] = a[:, 0] + (x1 - a[:, 0].max()) * (1 - (1 - u) ** 2); g[E, 2] = a[:, 2] + .05 * math.sin(math.pi * u); solve(x, v, w, g, on, 1 / FPS, SUB, IT, ds, R, 6., 5., .02, .03, True); F.append(x.copy())
    F = np.array(F); np.savez_compressed(path or os.path.join(H, 'rope.npz'), p=np.round(F / 2e-5).astype(np.int32)); return F
def mix(a, b, k): return a + (b - a) * k
if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else None)
