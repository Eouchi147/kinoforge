"""Hair for the horses: a tail of loose strands and a mane that falls on both sides of the neck, instead of the stiff bar and the painted mane of the free figures.
    python3 alive/hair.py <folder with the bald horse.npz, horse2.npz>      (writes cast/horse.npz and cast/horse2.npz; the bald ones are in git before 1 January 2027, `git show 927f2c90:...`)
The strands are flat ribbons with the weights of the body under them, so every film that stands a horse in its scene has them without a change. The tail's bones get a new fall: out of the rump, then down, swinging a little later at every joint."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rx = lambda a: np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]); rz = lambda a: np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]])
def hits(o, d, A, B, C):
    """first hit of each ray (o: n x 3, one direction d) with the triangles; inf where there is none"""
    e, f = B - A, C - A; p = np.cross(d, f); det = (e * p).sum(1); ok = np.abs(det) > 1e-12; e, f, p, det, A = e[ok], f[ok], p[ok], det[ok], A[ok]; out = np.full(len(o), np.inf)
    for i, q in enumerate(o): s = q - A; u = (s * p).sum(1) / det; c = np.cross(s, e); v = (c @ d) / det; t = (f * c).sum(1) / det; k = (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-6); out[i] = t[k].min() if k.any() else np.inf
    return out
def ribbon(P, N, w):  # points, side direction, half widths -> two rows of vertices, quads
    n = len(P); V = np.concatenate([P - N * w[:, None], P + N * w[:, None]]); Q = np.array([[k, k + 1, n + k + 1, n + k] for k in range(n - 1)]); return V, Q
def grow(src, name, mat, seed):
    d = {k: v for k, v in np.load(f'{src}/{name}.npz', allow_pickle=False).items()}; g = np.random.default_rng(seed); b = [str(x) for x in d['bones']]; v = d['v'].astype(float); nb = len(b); W = np.zeros((len(v), nb)); [np.add.at(W, (np.arange(len(v)), d['wi'][:, m]), d['ww'][:, m]) for m in range(4)]
    st = np.concatenate([[0], np.cumsum(d['fn'].astype(int))]); tri = np.array([[d['fl'][a], d['fl'][a + k], d['fl'][a + k + 1]] for a, n in zip(st[:-1], d['fn']) for k in range(1, int(n) - 1)]); tl = [b.index(x) for x in ('Tail', 'Tail1', 'Tail2', 'Tail3')]; hd = d['head'][tl].astype(float); R, F, UV = [], [], []; WW = []
    def put(V, Q, w, u, a): off = sum(len(x) for x in R); R.append(V); F.append(Q + off); WW.append(w); n = len(V) // 2; s = np.linspace(0, 1, n); uv = np.concatenate([np.stack([np.full(n, u), s * .9 + .05 * a], 1), np.stack([np.full(n, u + .004), s * .9 + .05 * a], 1)]); UV.append(uv[Q.reshape(-1)])
    # the tail: the stiff bar becomes a short dock inside the hair
    k = W[:, tl].sum(1) > .5; y0 = hd[0, 1] + .05; c = np.interp(v[:, 1], [.8, 1.1, 2.], [1.40, 1.365, 1.36]); far = k & (v[:, 1] > y0); s = np.clip((v[:, 1] - y0) / .25, 0, 1); v[far, 0] *= (1 - .55 * s)[far]; v[far, 2] = (c + (v[:, 2] - c) * (1 - .45 * s))[far]; v[far, 1] = (y0 + (v[:, 1] - y0) * .36)[far]
    def along(y):  # weights down the tail, blended between the middles of the bones
        mid = np.array([.915, 1.155, 1.465, 1.80]); w = np.zeros((len(y), nb)); w[:, tl] = np.stack([np.interp(y, mid, np.eye(4)[j]) for j in range(4)], 1); return w
    W[far] = along(v[far, 1])
    for i in range(340):
        L = 1.06 * g.uniform(.72, 1.02) * (.8 if i % 9 == 0 else 1); a0 = g.uniform(0, 6.283); q0 = g.uniform(0, 1) ** 1.3 * .34; n = 15; s = np.linspace(0, 1, n); y = .865 + q0 + s * (L - q0); S = (y - .865) / 1.06; rr = np.sqrt(g.uniform(.05, 1)); full = .026 + .050 * np.sin(np.pi * np.clip(S * 1.02, 0, 1) ** .8) * (1 - .25 * S); rad = .024 * (1 - s) ** 3 + rr * full; ph = g.uniform(0, 6.28, 3); wv = s * .010
        x = np.cos(a0) * rad * 1.05 + wv * np.sin(7 * s + ph[0]) + wv * .5 * np.sin(17 * s + ph[1]); z = np.interp(y, [.8, 1.1, 2.], [1.405, 1.368, 1.36]) + np.sin(a0) * rad * .9 + wv * np.sin(6 * s + ph[2]); P = np.stack([x, y, z], 1); N = np.tile([-np.sin(a0), 0, np.cos(a0)], (n, 1)) + g.normal(size=3) * .35; N /= np.linalg.norm(N, axis=1)[:, None]
        V, Q = ribbon(P, N, g.uniform(.0035, .0065) * np.clip(1.15 - s, 0, 1) ** .6 * np.clip(.4 + s * 5, 0, 1)); w = along(P[:, 1]); put(V, Q, np.concatenate([w, w]), g.random(), i % 2)
    # the mane: rooted on the crest of the neck, lying on its sides
    body = ~np.isin(W.argmax(1), [b.index('Ear R'), b.index('Ear L')]); T = tri[body[tri].all(1) & (v[tri][:, :, 1].mean(1) < -.1)]; A, B, C = (v[T[:, j]] for j in range(3)); near = lambda o, dr: hits(o, np.array(dr, float), A, B, C)
    Y = np.linspace(-1.34, -.20, 58); top = 3 - near(np.stack([Y * 0 + .004, Y, Y * 0 + 3], 1), (0, 0, -1)); crest = lambda y: np.interp(y, Y, top); ZZ = np.linspace(1.15, 2.0, 44); side = {}
    for sg in (-1, 1):
        o = np.array([(sg * .8, y, z) for y in Y for z in ZZ]); h = .8 - near(o, (-sg, 0, 0)); h = np.where(np.isfinite(h), np.clip(h, 0, .3), 0).reshape(len(Y), len(ZZ)); side[sg] = h
    def half(sg, y, z): i = np.clip(np.interp(y, Y, np.arange(len(Y))), 0, len(Y) - 1.001); j = np.clip(np.interp(z, ZZ, np.arange(len(ZZ))), 0, len(ZZ) - 1.001); a, c = i.astype(int), j.astype(int); u, w = i - a, j - c; h = side[sg]; return h[a, c] * (1 - u) * (1 - w) + h[a + 1, c] * u * (1 - w) + h[a, c + 1] * (1 - u) * w + h[a + 1, c + 1] * u * w
    vb = v[body]; Wb = W[body]
    def skin(P):  # the weights of the four nearest points of the body
        D = ((P[:, None] - vb[None]) ** 2).sum(2); j = np.argpartition(D, 4, axis=1)[:, :4]; q = 1 / (np.take_along_axis(D, j, 1) + 2e-4); q /= q.sum(1)[:, None]; return np.einsum('ij,ijk->ik', q, Wb[j])
    for i in range(460):
        sg = 1 if g.random() < .62 else -1; y0 = -1.035 + .66 * (i + g.random()) / 460; m = (y0 + 1.035) / .66; L = (.17 + .17 * np.sin(np.pi * np.clip(.12 + m * .95, 0, 1))) * g.uniform(.7, 1.12); n = 10; s = np.linspace(0, 1, n); z0 = float(crest(y0)); lift = g.uniform(.006, .020); ph = g.uniform(0, 6.28, 2); dr = g.normal() * .025 + .03
        y = y0 + dr * s + .010 * s * np.sin(6 * s + ph[0]); z = z0 + lift * np.sin(np.pi * np.clip(s * 4, 0, 1)) - L * np.clip(s - .08, 0, 1) ** 1.12 * 1.05; x = half(sg, y, np.minimum(z, z0 - .004)); r0 = g.uniform(0, .014); x = np.maximum(x + .004 + .014 * np.sin(np.pi * s) ** .7 * g.uniform(.5, 1.3) + .006 * s * np.sin(9 * s + ph[1]), 0); x = r0 + (x - r0) * np.clip(s * 6, 0, 1); P = np.stack([sg * x, y, z], 1); N = np.tile([.25 * sg, 1., .15], (n, 1)) + g.normal(size=3) * .22; N /= np.linalg.norm(N, axis=1)[:, None]
        V, Q = ribbon(P, N, g.uniform(.0035, .0062) * np.clip(1.2 - s, 0, 1) ** .7); w = skin(P); put(V, Q, np.concatenate([w, w]), g.random(), i % 2)
    for i in range(46):  # the forelock between the ears
        x0 = g.normal() * .016; L = g.uniform(.11, .20); n = 9; s = np.linspace(0, 1, n); y = -1.045 - L * s; x = x0 * (1 + 2.0 * s) + g.normal() * .012 * s; z = crest(y) + .012 * np.sin(np.pi * s) + .005 - .004 * s; P = np.stack([x, y, z], 1); N = np.tile([1., 0, 0], (n, 1)) + g.normal(size=3) * .2; N /= np.linalg.norm(N, axis=1)[:, None]; V, Q = ribbon(P, N, g.uniform(.0035, .006) * np.clip(1.2 - s, 0, 1) ** .7); w = np.zeros((n, nb)); w[:, b.index('Head')] = 1; put(V, Q, np.concatenate([w, w]), g.random(), i % 2)
    V = np.concatenate([v] + R); W = np.concatenate([W] + WW); j = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, j, 1); w /= w.sum(1)[:, None]; Q = np.concatenate(F) + len(v); n = len(Q)
    d['v'] = V.astype(np.float32); d['wi'] = j.astype(np.uint8); d['ww'] = w.astype(np.float32); d['fl'] = np.concatenate([d['fl'], Q.reshape(-1).astype(np.int32)]); d['fn'] = np.concatenate([d['fn'], np.full(n, 4, np.uint8)]); d['mi'] = np.concatenate([d['mi'], np.full(n, len(d['mats']), np.uint8)]); d['pi'] = np.concatenate([d['pi'], np.zeros(n, np.uint8)]); d['uv'] = np.concatenate([d['uv'], np.concatenate(UV).astype(np.float32)]); d['mats'] = np.array([str(x) for x in d['mats']] + [mat])
    for mv, fall, sway in (('walk', (40, 64, 79, 85), (.05, .08, .11, .13)), ('stand', (50, 74, 85, 88), (.02, .04, .06, .08))):
        M = d['T_' + mv].astype(float).copy(); n = len(M)
        for f in range(n):
            a = 2 * np.pi * f / n; p = M[f, tl[0], :, :3] @ hd[0] + M[f, tl[0], :, 3]; flick = .30 * max(0, np.sin(3 * a + .7)) ** 10 if mv == 'stand' else 0
            for k_ in range(4):
                e = (1 if mv == 'walk' else 2) * a - .75 * k_; Rk = rz(sway[k_] * np.sin(e) + flick * (.25 + .28 * k_)) @ rx(-np.radians(fall[k_] + 3 * np.sin(2 * a - .8 * k_) * (mv == 'walk'))); t = p - Rk @ hd[k_]; M[f, tl[k_], :, :3] = Rk; M[f, tl[k_], :, 3] = t
                if k_ < 3: p = Rk @ hd[k_ + 1] + t
        d['T_' + mv] = M.astype(np.float32)
    np.savez_compressed(f'{H}/cast/{name}.npz', **d); print(name, len(V), 'points', len(d['fn']), 'faces', os.path.getsize(f'{H}/cast/{name}.npz') // 1024, 'KB')
if __name__ == '__main__': grow(sys.argv[1], 'horse', 'mane', 4); grow(sys.argv[1], 'horse2', 'mane2', 9)
