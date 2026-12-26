"""What the people and camels of the living scenes wear and carry: plain numpy meshes in metres, facing -y, standing on z = 0.
   A part is (points, faces, uv per corner, material name). dress() hangs a part on a body by giving each point the bone weights of the skin under it."""
import math
import numpy as np
from scipy.spatial import cKDTree
def grid(P, mat, closed=False, uv=(1., 1.)):
    P = np.asarray(P, float); a, b = P.shape[:2]; F = []; U = []; nb = b if closed else b - 1
    for i in range(a - 1):
        for j in range(nb):
            k = (j + 1) % b; F.append((i * b + j, i * b + k, (i + 1) * b + k, (i + 1) * b + j)); u0, u1, v0, v1 = j / nb * uv[0], (j + 1) / nb * uv[0], i / (a - 1) * uv[1], (i + 1) / (a - 1) * uv[1]; U += [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    return P.reshape(-1, 3), F, U, mat
def tube(C, r, mat, n=8, closed=False, squash=1., uv=None):
    C = np.asarray(C, float); r = np.broadcast_to(r, len(C)); T = np.gradient(C, axis=0) if not closed else np.roll(C, -1, 0) - np.roll(C, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    up = np.array([0, 0, 1.]); A = np.cross(T, up); bad = np.linalg.norm(A, axis=1) < .05; A[bad] = np.cross(T[bad], [0, 1., 0]); A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(A, T); w = np.linspace(0, 2 * math.pi, n, endpoint=False)
    P = C[:, None] + r[:, None, None] * (np.cos(w)[None, :, None] * A[:, None] * squash + np.sin(w)[None, :, None] * B[:, None])
    if closed: P = np.concatenate([P, P[:1]])
    L = np.linalg.norm(np.diff(C, axis=0), axis=1).sum(); return grid(P, mat, True, uv or (1, L / (2 * math.pi * float(np.mean(r)))))
def cap(C, r, mat, ax, n=20):  # a flat disc
    w = np.linspace(0, 2 * math.pi, n, endpoint=False); ax = np.asarray(ax, float); a = np.cross(ax, [0, 0, 1.]); a /= np.linalg.norm(a) + 1e-9; b = np.cross(ax, a); P = np.array(C) + r * (np.cos(w)[:, None] * a + np.sin(w)[:, None] * b)
    return P, [tuple(range(n))], [(.5 + .5 * math.cos(x), .5 + .5 * math.sin(x)) for x in w], mat
def wob(P, seed, k, a):
    g = np.random.default_rng(seed); o = np.zeros(len(P))
    for i in range(5): d = g.normal(size=3) * k * (1.5 ** i); o += np.sin(P @ d + g.uniform(0, 7)) / (1.4 ** i)
    return a * o / 2.2
def sack(c, s, mat, seed=0, sag=.25, n=30, m=44, e=.62, uv=(3, 2)):
    """a full sack or bale: a soft box, heavier at the bottom"""
    v = np.linspace(-math.pi / 2, math.pi / 2, n); u = np.linspace(-math.pi, math.pi, m, endpoint=False); f = lambda x, p: np.sign(x) * np.abs(x) ** p
    X = f(np.cos(v), e)[:, None] * f(np.cos(u), e)[None]; Y = f(np.cos(v), e)[:, None] * f(np.sin(u), e)[None]; Z = np.repeat(f(np.sin(v), e)[:, None], m, 1)
    P = np.stack([X, Y, Z], -1).reshape(-1, 3); w = 1 + sag * .5 * np.clip(-P[:, 2], -.5, 1) ; P[:, 0] *= w; P[:, 1] *= 1 + (w - 1) * .4; P *= np.array(s) / 2
    N = P / (np.linalg.norm(P, axis=1, keepdims=True) + 1e-9); P += N * (wob(P, seed, 7 / max(s), .05 * min(s) * 2) - np.abs(wob(P, seed + 50, 16 / max(s), .035 * min(s) * 2)))[:, None]
    return grid((P + np.array(c)).reshape(n, m, 3), mat, True, uv)
def roll(c, L, r, mat, end, ax=(0, 1, 0), seed=0):
    ax = np.array(ax, float); t = np.linspace(-L / 2, L / 2, 14); C = np.array(c) + t[:, None] * ax; rr = r * (1 + .05 * np.sin(np.linspace(0, 9, 14) + seed)); return [tube(C, rr, mat, 22, uv=(2, 3)), cap(C[0], rr[0], end, -ax), cap(C[-1], rr[-1], end, ax)]
def join(parts):
    V = []; F = []; U = []; M = []; names = []; o = 0
    for v, f, u, m in parts:
        if m not in names: names.append(m)
        V.append(v); F += [tuple(i + o for i in x) for x in f]; U += list(u); M += [names.index(m)] * len(f); o += len(v)
    return np.concatenate(V), F, np.array(U, np.float32).reshape(-1), np.array(M), names
def dress(r, v, near=8, only=None, soft=.06):
    """bone weights for the points v, taken from the nearest skin points of the body r"""
    w = r['w']; b = r['v']; k = np.arange(len(b)) if only is None else np.array([i for i, x in enumerate(b) if only(x)]); d, i = cKDTree(b[k]).query(v, near); g = 1 / (d + soft); g /= g.sum(1, keepdims=True); W = (w[k][i] * g[..., None]).sum(1); return W / W.sum(1, keepdims=True)
def rope(a, b, sag, n=14):
    t = np.linspace(0, 1, n)[:, None]; P = np.array(a, float) * (1 - t) + np.array(b, float) * t; P[:, 2] -= sag * 4 * (t * (1 - t))[:, 0]; return P
# ---------------------------------------------------------------- the camel's load
def over(r, y0, y1, xw, lift, mat, n=26, m=40, drop=None, seed=1, uv=(4, 2)):
    """a cloth lying over the camel's back, from one flank to the other"""
    b = r['v']; t = cKDTree(b); P = np.zeros((n, m, 3))
    for i, y in enumerate(np.linspace(y0, y1, n)):
        s = b[np.abs(b[:, 1] - y) < .09]; s = s[s[:, 2] > 1.0]; top = s[:, 2].max(); wide = np.abs(s[:, 0]).max(); a = np.linspace(-1, 1, m)
        ang = a * math.pi / 2; zc = max(1.35, s[np.abs(s[:, 0]) > wide * .93][:, 2].mean()); x = wide * np.sin(np.clip(ang * 1.25, -math.pi / 2, math.pi / 2)); z = zc + (top - zc) * np.maximum(0, np.cos(ang * 1.25)) ** .8 - np.maximum(0, np.abs(a) - .8) / .2 * xw
        P[i] = np.stack([x, np.full(m, y), z], 1)
    Q = P.reshape(-1, 3)
    for _ in range(3):
        for ax in (0, 1): R = Q.reshape(n, m, 3); R[1:-1] = (R[:-2] + R[1:-1] * 2 + R[2:]) / 4; R[:, 1:-1] = (R[:, :-2] + R[:, 1:-1] * 2 + R[:, 2:]) / 4
    c = np.array([0, 0, 1.45]); N = Q - (Q * [0, 1, 0] + c * [1, 0, 1]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; Q = Q + N * (lift + wob(Q, seed, 7, .008))[:, None]; return grid(Q.reshape(n, m, 3), mat, False, uv)
def load(r, kind, seed=0):
    g = np.random.default_rng(seed); p = [over(r, -.42, .78, .10, .025, 'blanket', uv=(5, 2))]
    def pole(y): return [tube([(s * .30, y, 1.62), (s * .13, y, 2.10), (-s * .03, y + .02, 2.33)], .022, 'wood', 8) for s in (-1, 1)] + [tube([(-.34, y, 1.70), (.34, y, 1.70)], .02, 'wood', 8)]
    p += pole(-.22) + pole(.52) + [tube([(s * .27, -.34, 1.80), (s * .27, .64, 1.80)], .02, 'wood', 8) for s in (-1, 1)]
    if kind == 'sacks':
        for s in (-1, 1): p += [sack((s * .55, -.12, 1.42), (.40, .62, .74), 'hessian', seed + 1 + s), sack((s * .54, .50, 1.44), (.38, .60, .70), 'hessian2', seed + 5 + s)]
        p += roll((0, .16, 2.10), 1.05, .15, 'silkroll', 'rollend', seed=seed)
    if kind == 'silk':
        for s in (-1, 1):
            for j, (z, x, q) in enumerate(((1.28, .52, .15), (1.27, .80, .135), (1.55, .60, .15), (1.79, .50, .125))): p += roll((s * x, .16 + .03 * j, z), 1.12 - .06 * j, q, ('silkroll', 'silkroll2', 'silkroll3', 'silkroll')[(j + (s > 0)) % 4], 'rollend', seed=seed + j)
        p += [sack((0, .16, 2.12), (.62, .72, .30), 'leather', seed + 9)]
    if kind == 'jars':
        for s in (-1, 1):
            p += [sack((s * .52, .16, 1.22), (.40, 1.16, .34), 'basket', seed + s, sag=.1, e=.35, uv=(12, 3))]
            for y in (-.20, .16, .52):
                h = np.linspace(0, 1, 16); rad = .165 * np.sin(np.clip(h * 2.6 + .35, 0, math.pi)) ** .8 * (h < .82) + (h >= .82) * (.062 + .035 * np.clip((h - .9) / .1, 0, 1)); w = np.linspace(0, 2 * math.pi, 20, endpoint=False); z = 1.22 + h * .60
                p.append(grid(np.stack([s * .52 + rad[:, None] * np.cos(w), y + rad[:, None] * np.sin(w), np.repeat(z[:, None], 20, 1)], -1), 'clay', True, (2, 2)))
        p += [sack((0, .16, 2.10), (.50, .80, .28), 'hessian', seed + 9)]
    if kind == 'rugs':
        for s in (-1, 1): p += [sack((s * .54, .16, 1.42), (.36, 1.24, .66), 'rug', seed + s, sag=.12, e=.42, uv=(3, 3))]
        p += roll((.14, .16, 2.02), 1.3, .13, 'rug2', 'rollend', seed=seed) + roll((-.15, .16, 2.02), 1.25, .135, 'rug', 'rollend', seed=seed + 2) + roll((0, .16, 2.24), 1.2, .12, 'silkroll2', 'rollend', seed=seed + 3)
    if kind == 'ride':
        p += [sack((0, .14, 2.16), (.56, .66, .22), 'rug', seed + 1, sag=.05, e=.5)]
        for s in (-1, 1): p += [sack((s * .46, .22, 1.52), (.24, .62, .52), 'rug2', seed + 2 + s, sag=.2, e=.45)]
    if kind != 'ride':  # the ropes that hold it, tight round the whole load
        from scipy.spatial import ConvexHull
        A = np.concatenate([x[0] for x in p] + [r['v'][r['v'][:, 2] > 1.1]])
        for y in (-.20, .14, .50):
            q = A[np.abs(A[:, 1] - y) < .10][:, [0, 2]]; h = q[ConvexHull(q).vertices]; c = h.mean(0); h = c + (h - c) * 1.012; h = np.concatenate([h, h[:1]]); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]); t = np.linspace(0, d[-1], 64, endpoint=False)
            C = np.stack([np.interp(t, d, h[:, 0]), y + .015 * np.sin(t * 3), np.interp(t, d, h[:, 1])], 1); C[:, [0, 2]] = (np.roll(C, 1, 0) + 2 * C + np.roll(C, -1, 0))[:, [0, 2]] / 4; p.append(tube(C, .011, 'rope', 6, closed=True, uv=(1, 90)))
    for s in (-1, 1):  # tassels along the blanket's edge
        for y in np.linspace(-.38, .72, 9): q = r['v'][(np.abs(r['v'][:, 1] - y) < .1) & (r['v'][:, 2] > 1)]; x = s * (np.abs(q[:, 0]).max() + .05); z = 1.13 + .04 * math.sin(y * 9); p.append(tube([(x, y, z + .06), (x, y, z + .02), (x * 1.01, y, z - .03), (x * 1.01, y, z - .15)], [.008, .02, .017, .026], 'tassel' if g.random() < .6 else 'tassel2', 7))
    return p
def halter(r):
    """the head ropes, with a few wool tassels"""
    H = r['head'][r['bones'].index('Head')]; b = r['v']; p = []
    def ring(c, n, grow=.008, rad=.009, mat='rope', at=.045):
        n = np.array(n, float); n /= np.linalg.norm(n); d = (b - c) @ n; k = (np.abs(d) < at) & (np.linalg.norm(b - c, axis=1) < .32); q = b[k] - np.outer(d[k], n); a = np.cross(n, [1., 0, 0]); a /= np.linalg.norm(a); e = np.cross(n, a); o = q.mean(0); w = np.arctan2((q - o) @ e, (q - o) @ a); R = np.linalg.norm(q - o, axis=1); t = np.linspace(-math.pi, math.pi, 28, endpoint=False)
        rr = np.array([R[np.abs((w - x + math.pi) % (2 * math.pi) - math.pi) < .5].max(initial=np.median(R)) for x in t]); rr = (np.roll(rr, 1) + rr * 2 + np.roll(rr, -1)) / 4 + grow; C = o + rr[:, None] * (np.cos(t)[:, None] * a + np.sin(t)[:, None] * e); p.append(tube(C, rad, mat, 7, closed=True)); return C
    head = b[(b[:, 1] < -1.40) & (b[:, 2] > 1.75)]; tip = head[head[:, 1].argmin()]; back = np.array([0, -1.42, 1.98]); ax = tip - back
    A = ring(back + ax * .62, ax); B = ring(back + ax * .12, ax + np.array([0, 0, .12]))
    for s in (0, 14): i = (s + 7) % 28; p.append(tube([A[i], (A[i] + B[i]) / 2 + [math.copysign(.02, A[i][0]), 0, 0], B[i]], .008, 'rope', 6))
    for s in (-1, 1): q = B[B[:, 0].argmax() if s > 0 else B[:, 0].argmin()]; p.append(tube([q, q + [s * .01, 0, -.05], q + [s * .012, 0, -.16]], [.01, .022, .03], 'tassel', 7))
    return p, A[A[:, 2].argmin()]
# ---------------------------------------------------------------- the people's head cloths and cloaks
def turban(c, rx, ry, tilt, mat, seed=0, turns=6, h=.075, thick=.021):
    g = np.random.default_rng(seed); p = []; w = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    for i in range(turns):
        k = i / (turns - 1); z = (k - .5) * h; R = 1 + .10 * math.sin(k * math.pi) + g.uniform(-.01, .02); ph = g.uniform(0, 7); t = tilt + g.uniform(-.10, .10); s = g.uniform(-.10, .10); C = np.stack([rx * R * np.cos(w), ry * R * np.sin(w), z + t * ry * np.sin(w) + s * rx * np.cos(w)], 1) + c
        rad = thick * (1 + .22 * np.sin(w * 3 + ph) + .12 * np.sin(w * 7 + 2 * ph)); p.append(tube(C, rad, mat, 9, closed=True, squash=.75, uv=(2, 24)))
    return p
def cloak(body, seed=0, nu=56, nv=36, long=1.16, wide=1.62, open_=.52):
    """a mantle: a straight piece of cloth laid round the neck and over the shoulders, open in front. body = the first pose. Returns the first shape (points, faces) and the cloth's own flat measure, so that it falls in folds"""
    b = body; P = np.zeros((nv, nu, 3)); us = np.linspace(-math.pi + open_, math.pi - open_, nu); T = b[(b[:, 2] > 1.25) & (np.abs(b[:, 0]) < .30) & (np.abs(b[:, 1]) < .24)]; c = np.array([0., .015])
    for j, u in enumerate(us):  # u = 0 is the back; the upper edge lies on the shoulders themselves
        d = np.array([math.sin(u), math.cos(u)]); side = abs(d[0]); r0 = .095 + .025 * side; at = c + d * r0; near = T[np.linalg.norm(T[:, :2] - at, axis=1) < .055]; z0 = (near[:, 2].max() if len(near) else 1.44) + .012; z0 = min(z0, 1.475)
        for i in range(nv):
            s = i / (nv - 1) * long; q = .09 + .12 * side; f = min(1., s / q); r = r0 + (.07 + .13 * side) * math.sin(f * math.pi / 2); z = z0 - .08 * (1 - math.cos(f * math.pi / 2)) - max(0, s - q); e = c + d * r; near = T[np.linalg.norm(T[:, :2] - e, axis=1) < .05]
            if s <= q and len(near): z = near[:, 2].max() + .016
            P[i, j] = [*e, z]
    for _ in range(2): P[:8, 1:-1] = (P[:8, :-2] + 2 * P[:8, 1:-1] + P[:8, 2:]) / 4
    hold = np.array([[i == 0 or (abs(math.sin(u)) > .62 and i / (nv - 1) * long < .13) for u in us] for i in range(nv)]).reshape(-1)
    U, V = np.meshgrid(np.linspace(-wide / 2, wide / 2, nu), np.linspace(0, long, nv)); k = np.clip(V / .42, 0, 1); U = U * (.46 + .54 * k ** .8); v, F, uv, m = grid(P, 'cloak', False, (4, 3)); return v, F, uv, (nv, nu), np.stack([U, V, 0 * U], -1).reshape(-1, 3), hold
def drape(poses, normals, v0, shape, flat, hold, pin, loops=3, sub=10, wind=(0, .0, 0), seed=0, stiff=.35):
    """a small cloth simulation (position based): poses = the body's points for every frame of the loop, normals likewise; pin = where the collar row is for every frame. Returns the last loop, closed."""
    nv, nu = shape; X = v0.copy(); Pv = X.copy(); I = np.arange(nv * nu).reshape(nv, nu); E = []
    for a, b, k in ((I[:-1], I[1:], 1.), (I[:, :-1], I[:, 1:], 1.), (I[:-1, :-1], I[1:, 1:], .5), (I[1:, :-1], I[:-1, 1:], .5), (I[:-2], I[2:], .12 * stiff / .35), (I[:, :-2], I[:, 2:], .12 * stiff / .35)):
        a = a.reshape(-1); b = b.reshape(-1); L = np.linalg.norm(flat[a] - flat[b], axis=1)
        for q in range(4):  # points of one group never share an edge
            r, c = np.divmod(a, nu); g = ((r % 2) * 2 + c % 2) if abs(int(b[0]) - int(a[0])) not in (2, 2 * nu) else ((r // 2 % 2) * 2 + c // 2 % 2) if False else (r % 4 if int(b[0]) - int(a[0]) == 2 * nu else c % 4); m = g == q
            if m.any(): E.append((a[m], b[m], L[m], k))
    free = np.ones(nv * nu); free[hold] = 0; n = len(poses); dt = 1 / 24 / sub; out = []; w = np.array(wind, float); rng = np.random.default_rng(seed)
    for f in range(n * loops + 1):
        i0 = f % n; i1 = (f + 1) % n; T0 = poses[i0]; T1 = poses[i1]
        if f >= n * (loops - 1): out.append(X.copy())
        for s in range(sub):
            k = (s + 1) / sub; B = T0 * (1 - k) + T1 * k; N = normals[i0] * (1 - k) + normals[i1] * k; gust = w * (1 + .6 * math.sin((f + k) / n * 2 * math.pi) + .3 * math.sin((f + k) / n * 6 * math.pi + 1))
            V = (X - Pv) * .975; Pv = X.copy(); X = X + free[:, None] * (V + dt * dt * (np.array([0, 0, -9.8]) + gust)); c = pin[i0] * (1 - k) + pin[i1] * k; X[hold] = c
            for it in range(5):
                for a, b, L, q in E:
                    d = X[b] - X[a]; l = np.linalg.norm(d, axis=1) + 1e-9; W = free[a] + free[b]; h = np.where(W > 0, (l - L) / l / np.maximum(W, 1), 0) * q; e = d * h[:, None]; X[a] += e * free[a][:, None]; X[b] -= e * free[b][:, None]
            if s % 2 == 0: t = cKDTree(B); D, J = t.query(X, 3, distance_upper_bound=.35)
            for m in range(3):
                j = J[:, m]; ok = j < len(B); q = X[ok] - B[j[ok]]; h = (q * N[j[ok]]).sum(1); near = np.linalg.norm(q - h[:, None] * N[j[ok]], axis=1) < .07; z = np.where(near & (h < .024) & (h > -.14), .024 - h, 0) * free[ok]; X[np.where(ok)[0]] += z[:, None] * N[j[ok]] * .5
            X[:, 2] = np.maximum(X[:, 2], .02)
    out = np.array(out); m = max(3, n // 5); O = out[:n].copy()
    for i in range(m): k = (i + 1) / (m + 1); O[n - m + i] += (out[0] - out[n]) * k  # the loop closes
    for f in range(n):  # nothing of the robe shows through
        t = cKDTree(poses[f]); fr = free > 0
        for it in range(10):
            D, J = t.query(O[f], 4); h = ((O[f][:, None] - poses[f][J]) * normals[f][J]).sum(2); near = np.linalg.norm(O[f][:, None] - poses[f][J] - h[..., None] * normals[f][J], axis=2) < .06; z = np.where(near & (h < .026) & (h > -.16), .026 - h, 0); m = z.argmax(1); k = np.arange(len(m)); P = z[k, m][:, None] * normals[f][J[k, m]]; G = P.reshape(nv, nu, 3).copy()
            for _ in range(2): G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4; G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4
            G = G.reshape(-1, 3); O[f] += np.where(np.linalg.norm(G, axis=1, keepdims=True) > np.linalg.norm(P, axis=1, keepdims=True), G, P) * fr[:, None]
    return O
def panniers(r):
    """two woven baskets on a donkey, full of fruit"""
    b = r['v']; m = b[np.abs(b[:, 1] - .10) < .12]; top = m[:, 2].max(); wide = np.abs(m[:, 0]).max(); p = [sack((0, .12, top + .02), (wide * 1.5, .60, .09), 'blanket', 3, sag=.1, e=.5, uv=(3, 2))]
    for s in (-1, 1):
        c = np.array([s * (wide + .20), .12, top - .30]); w = np.linspace(0, 2 * math.pi, 36, endpoint=False); h = np.linspace(0, 1, 12); R = .17 + .05 * np.sin(h * 1.9); P = np.stack([c[0] + R[:, None] * np.cos(w), c[1] + 1.35 * R[:, None] * np.sin(w), c[2] - .20 + np.repeat(h[:, None], 36, 1) * .42], -1); p.append(grid(P, 'basket', True, (14, 5))); p.append(tube(P[-1], .016, 'rope', 7, closed=True, uv=(1, 60))); g = np.random.default_rng(5 + s)
        for _ in range(46): a = g.uniform(0, 7); q = math.sqrt(g.random()) * .19; p.append(sack((c[0] + q * math.cos(a), c[1] + 1.35 * q * math.sin(a), c[2] + .20 + .06 * (1 - q / .19) + g.uniform(-.01, .01)), (.075,) * 3, 'fruit' if g.random() < .7 else 'fruit2', 1, sag=0, n=9, m=12, e=.95, uv=(1, 1)))
        for y in (-.2, .2): p.append(tube([(c[0] - s * .02, c[1] + y, c[2] + .22), (s * wide * .8, c[1] + y, top + .02), (0, c[1] + y, top + .07)], .012, 'rope', 6))
    return p
