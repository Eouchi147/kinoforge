"""solid.py: living and soft shapes for the ink comic, modelled as distances and turned into a mesh (no downloaded models). A thin desert dog that can stand, lick, pant, drink and lie down; a leather boot that holds water."""
import numpy as np
from numba import njit, prange
from skimage.measure import marching_cubes
A = lambda *v: np.array(v, float)
@njit(cache=True, parallel=True, fastmath=True)
def field(X, Y, Z, P):
    """P: one row a piece: kind (0 round cone, 1 ellipsoid, 2 ear), ax ay az, bx by bz, ra rb rc, blend, pitch, nx ny nz, thin"""
    D = np.empty((len(X), len(Y), len(Z)), np.float32)
    for i in prange(len(X)):
        for j in range(len(Y)):
            for k in range(len(Z)):
                d = 9.
                for q in range(len(P)):
                    r = P[q]; x, y, z = X[i] - r[1], Y[j] - r[2], Z[k] - r[3]
                    if r[0] == 1:
                        c, s = np.cos(r[11]), np.sin(r[11]); u, v, w = (x * c + z * s) / r[7], y / r[8], (-x * s + z * c) / r[9]; n = np.sqrt(u * u + v * v + w * w); g = np.sqrt((u / r[7]) ** 2 + (v / r[8]) ** 2 + (w / r[9]) ** 2) + 1e-9; e = n * (n - 1) / g
                    else:
                        if r[0] == 2: t = (x * r[12] + y * r[13] + z * r[14]) * (r[15] - 1); x += r[12] * t; y += r[13] * t; z += r[14] * t
                        bx, by, bz = r[4] - r[1], r[5] - r[2], r[6] - r[3]; L = bx * bx + by * by + bz * bz + 1e-12; h = min(max((x * bx + y * by + z * bz) / L, 0.), 1.); x -= bx * h; y -= by * h; z -= bz * h; e = np.sqrt(x * x + y * y + z * z) - (r[7] + (r[8] - r[7]) * h)
                    h = max(r[10] - abs(d - e), 0.) / r[10]; d = min(d, e) - h * h * h * r[10] / 6
                D[i, j, k] = d
    return D
def cone(a, b, ra, rb, k=.03): return [0, *a, *b, ra, rb, 0, k, 0, 0, 0, 0, 0]
def egg(c, r, k=.05, pitch=0.): return [1, *c, 0, 0, 0, *r, k, pitch, 0, 0, 0, 0]
def leaf(a, b, ra, rb, n, thin, k=.012): return [2, *a, *b, ra, rb, 0, k, 0, *(np.asarray(n) / np.linalg.norm(n)), thin]
def skin(P, step=.005, bump=None, pad=.03, cut=None):
    P = np.array(P, float); lo = np.full(3, 9.); hi = -lo
    for r in P:
        for c in ((r[1:4],) if r[0] == 1 else (r[1:4], r[4:7])): m = max(r[7:10]); lo = np.minimum(lo, c - m); hi = np.maximum(hi, c + m)
    ax = [np.arange(l - pad, h + pad, step) for l, h in zip(lo, hi)]; D = field(*ax, P)
    if bump: D += bump(*np.meshgrid(*ax, indexing='ij')).astype(np.float32)
    if cut: D = cut(D, *np.meshgrid(*ax, indexing='ij')).astype(np.float32)
    v, f, _, _ = marching_cubes(D, 0, spacing=(step,) * 3); return v + [a[0] for a in ax], f[:, ::-1]
def bend(a, b, l1, l2, way):
    d = b - a; n = np.linalg.norm(d); m = min(n, (l1 + l2) * .999); u = d / n; h = (l1 * l1 - l2 * l2 + m * m) / (2 * m); w = way - u * (way @ u); w /= np.linalg.norm(w); return a + u * h + w * np.sqrt(max(l1 * l1 - h * h, 0))
def ry(p, a): c, s = np.cos(a), np.sin(a); return np.array([p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c])
def rz(p, a): c, s = np.cos(a), np.sin(a); return np.array([p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2]])
def dog(head=(.47, 0, .70), look=0., turn=0., jaw=.1, tongue=0., wag=0., tail=.6, drop=0., tip=0., breath=0., feet=None, lie=0., ears=0., step=.005):
    """head: where the skull is; look: nose down (radians); drop, tip: the chest lowered; feet: paws (front left, front right, back left, back right). Gives {part: (corners, faces)}: coat, dark, tongue"""
    B = lambda x, y, z: A(x, y, z - drop - tip * (x + .25)) ; b = 1 + .035 * breath; P = []
    P += [egg(B(.13, 0, .43), (.18, .092 * b, .135 * b)), egg(B(-.02, 0, .45), (.20, .078 * b, .10 * b)), egg(B(-.17, 0, .475), (.13, .060, .068)), egg(B(-.27, 0, .475), (.105, .073, .09), pitch=.25), cone(B(.20, 0, .555), B(-.30, 0, .555), .030, .030, .05)]
    H = A(*head); hd = lambda x, y, z: H + rz(ry(A(x, y, z), look), turn); nb = B(.235, 0, .49); mid = (nb + H) / 2 + A(-.02, 0, .035)
    P += [cone(nb, mid, .078, .057, .06), cone(mid, hd(-.035, 0, -.005), .057, .046, .05), cone(hd(-.02, 0, 0), hd(.03, 0, .002), .054, .047, .03), cone(hd(.03, 0, -.008), hd(.145, 0, -.026), .036, .020, .03), cone(hd(.035, 0, .012), hd(.14, 0, -.012), .020, .013, .02)]
    for s in (-1, 1): P += [egg(hd(.028, s * .032, -.012), (.03, .02, .026), .02), cone(hd(.028, s * .030, .030), hd(.055, s * .022, .022), .012, .008, .015)]
    jd = lambda x, z: hd(.02 + x * np.cos(jaw) + z * np.sin(jaw), 0, -.034 - x * np.sin(jaw) + z * np.cos(jaw)); P += [cone(jd(0, 0), jd(.105, 0), .020, .012, .012)]
    E = [leaf(hd(-.022, s * .040, .035), hd(-.050 - .02 * ears, s * (.062 + .03 * ears), .118 - .05 * ears), .027, .004, rz(ry(A(.75, s * .55, .25), look), turn), 2.6) for s in (-1, 1)]; P += E
    F = feet or [(.21, .070, 0), (.20, -.070, 0), (-.27, .080, 0), (-.25, -.080, 0)]
    for i, f in enumerate(F):
        f = A(*f); s = 1 if f[1] > 0 else -1
        if i < 2:
            S = B(.185, s * .062, .42); lo = f + A(-.012, 0, .095 if not lie else .03) if not lie else f + A(-.10, 0, .012); e = bend(S, lo, .150, .165, A(-1, 0, -.1)); P += [cone(S, e, .054, .029, .04), cone(e, lo, .028, .0180, .02), cone(lo, f + A(0, 0, .024), .0195, .019, .015)]
        else:
            S = B(-.262, s * .058, .465); lo = f + (A(-.055, 0, .125) if not lie else A(-.13, 0, .02)); e = bend(S, lo, .185, .195, A(1, 0, .15)); P += [cone(S, e, .072, .042, .05), cone(e, lo, .038, .019, .025), cone(lo, f + A(-.008, 0, .024), .019, .018, .012)]
        P += [cone(f + A(.004, 0, .021), f + A(.036, 0, .017), .021, .017, .015)] + [cone(f + A(.03, q, .014), f + A(.05, q * 1.25, .011), .010, .008, .006) for q in (-.011, .011)]
    q = B(-.345, 0, .52); a = tail; r = .021
    for i in range(9): n = q + .042 * A(-np.cos(a), np.sin(wag) * np.cos(a) * .9, np.sin(a)); P += [cone(q, n, r, r - .0012, .012)]; q, r = n, r - .0012; a += .16 if tail > 0 else -.02
    ribs = lambda X, Y, Z: -.0032 * np.cos((X + .30 * (Z - .43 + drop)) * 2 * np.pi / .036) * np.clip(1 - np.abs(X - .06) / .15, 0, 1) * np.clip(1 - np.abs(Z - .45 + drop + tip * (X + .25)) / .09, 0, 1) * (np.abs(Y) > .035)
    out = {'coat': skin(P, step, ribs), 'dark': skin([egg(hd(.158, 0, -.018), (.013, .015, .011), .004)] + [egg(hd(.058, s * .037, .012), (.0085, .006, .0085), .002) for s in (-1, 1)], .0022)}
    out['glint'] = skin([egg(hd(.0635, s * .0425, .0165), (.0030, .0026, .0030), .001) for s in (-1, 1)], .0009)
    if tongue > 0:
        a, b = jd(.03, .012), jd(.095, .015); d = A(0, 0, -1) * .75 + rz(ry(A(.6, 0, 0), look), turn) * .5; n = rz(ry(A(.35, 0, .95), look), turn); c = b + d * .055 * tongue; out['tongue'] = skin([leaf(a, b, .017, .018, n, 3.2), leaf(b, c, .018, .015, n * .4 + A(.9, 0, .2), 3.2, .02)], .003)
    return out
def boot(level=None, h=.245, step=.0035):
    """a soft leather boot standing on its sole, toe to +x; level: how high the water stands inside, 0..1"""
    out = [cone(A(-.005, 0, h * .30), A(-.012, 0, h + .05), .050, .060, .03), cone(A(-.02, 0, .046), A(.115, 0, .040), .042, .037, .04), egg(A(.150, 0, .036), (.052, .042, .034), .03), egg(A(-.028, 0, .035), (.045, .040, .038), .03), cone(A(.03, 0, .09), A(.10, 0, .062), .035, .028, .04)]
    wr = lambda X, Y, Z: .0022 * np.sin(Z * 95 + 5 * X * 30 + 2.2 * np.sin(Y * 40)) * np.clip(1 - np.abs(Z - .12) / .07, 0, 1) + .0015 * np.sin(Z * 60 + Y * 50)
    def cut(D, X, Y, Z):
        top = Z - (h + .012 * np.cos(np.arctan2(Y, X + .012) * 2 + .6) + .010 * (X + .012) / .06); s = np.maximum(-Z + .002, 0); return np.maximum(np.maximum(np.abs(D + .004) - .004, top), .002 - Z)
    v, f = skin(out, step, wr, cut=cut); r = {'leather': (v, f)}
    sole = [cone(A(-.03, 0, 0), A(.15, 0, 0), .046, .047, .02)]; r['sole'] = skin(sole, step, cut=lambda D, X, Y, Z: np.maximum(D, np.abs(Z - .007) - .0075))
    if level is not None:
        z = h * (.35 + .6 * level); a = np.linspace(0, 2 * np.pi, 40, endpoint=False); R = .050 + .0085 * (z / h); r['water'] = (np.vstack([[(-.010, 0, z)], np.stack([-.010 + R * np.cos(a), R * np.sin(a), 0 * a + z], -1)]), np.array([[0, i + 1, (i + 1) % 40 + 1] for i in range(40)]))
    return r
