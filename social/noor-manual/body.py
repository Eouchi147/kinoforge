"""body.py: one plain jointed person for the drawn manual. Rest pose, clothes, skeleton, and poses by where the hands and feet go.
Space is metres, z up, the person faces -y, their left hand is on +x."""
from pathlib import Path
import numpy as np
from scipy import sparse
H = Path(__file__).resolve().parent; f32 = np.float32
def unit(v): v = np.asarray(v, float); return v / max(np.linalg.norm(v), 1e-9)
def rot(axis, deg):
    a = unit(axis); t = np.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def frame(d, side):
    d = unit(d); s = np.asarray(side, float); s = unit(s - d * (s @ d)); return np.stack([d, s, np.cross(d, s)], 1)
def subdivide(n, F):
    """one Catmull-Clark step as a matrix, so that it can follow every pose"""
    F = np.asarray(F); m = len(F); E = np.sort(np.stack([F, np.roll(F, -1, 1)], -1).reshape(-1, 2), 1); u, inv, cnt = np.unique(E, axis=0, return_inverse=True, return_counts=True); inv = inv.reshape(m, 4); e = len(u); r = np.arange
    A = sparse.csr_matrix((np.full(4 * m, .25), (np.repeat(r(m), 4), F.ravel())), (m, n)); M = sparse.csr_matrix((np.full(2 * e, .5), (np.repeat(r(e), 2), u.ravel())), (e, n))
    EF = sparse.csr_matrix((np.ones(4 * m), (inv.ravel(), np.repeat(r(m), 4))), (e, m)); inner = cnt == 2; I = sparse.diags(inner.astype(float)); Ep = sparse.diags(1. - .5 * inner) @ M + .5 * I @ (sparse.diags(1 / np.maximum(cnt, 1)) @ EF @ A)
    VE = sparse.csr_matrix((np.ones(2 * e), (u.ravel(), np.repeat(r(e), 2))), (n, e)); VF = sparse.csr_matrix((np.ones(4 * m), (F.ravel(), np.repeat(r(m), 4))), (n, m)); k = np.maximum(np.asarray(VF.sum(1)).ravel(), 1); bv = np.zeros(n, bool); bv[u[cnt == 1].ravel()] = 1
    Vi = sparse.diags(1 / k) @ (sparse.diags(1 / k) @ VF @ A) + sparse.diags(2 / k) @ (sparse.diags(1 / np.maximum(np.asarray(VE.sum(1)).ravel(), 1)) @ VE @ M) + sparse.diags((k - 3) / k); B = sparse.diags((cnt == 1).astype(float)); nb = np.maximum(np.asarray((VE @ B).sum(1)).ravel(), 1)
    Vb = .5 * sparse.eye(n) + .5 * sparse.diags(1 / nb) @ VE @ B @ M; Vp = sparse.diags((~bv).astype(float)) @ Vi + sparse.diags(bv.astype(float)) @ Vb
    c = n + r(m); ed = n + m + inv; Q = np.stack([np.stack([F[:, i], ed[:, i], c, ed[:, i - 1]], 1) for i in range(4)], 1).reshape(-1, 4); return sparse.vstack([Vp, A, Ep]).tocsr().astype(f32), Q
class Mesh:
    """a piece of the person: some faces of the body, pushed out and smoothed if it is cloth"""
    def __init__(s, B, F, part, out=0., soft=0, sub=1, sag=0.):
        F = np.asarray(F); use = np.unique(F); back = -np.ones(len(B.V), int); back[use] = np.arange(len(use)); s.F = back[F]; s.use, s.part, s.sag, n = use, part, sag, len(use); s.V = B.V[use].astype(float); s.K, s.W = B.K[use], B.W[use]
        E = np.unique(np.sort(np.stack([s.F, np.roll(s.F, -1, 1)], -1).reshape(-1, 2), 1), axis=0); L = sparse.csr_matrix((np.ones(2 * len(E)), (E.ravel(), E[:, ::-1].ravel())), (n, n)); s.L = sparse.diags(1 / np.maximum(np.asarray(L.sum(1)).ravel(), 1)) @ L
        for _ in range(soft): s.V = .4 * s.V + .6 * (s.L @ s.V)
        if out is not None: s.V = s.V + normals(s.V, s.F) * (out(s.V) if callable(out) else out)[..., None] if callable(out) else s.V + normals(s.V, s.F) * out
        s.S, s.Q = sparse.eye(n).tocsr(), s.F
        for _ in range(sub): S, s.Q = subdivide(s.S.shape[0], s.Q); s.S = S @ s.S
        s.field, s.alt = np.full(len(s.S @ s.V), -1, f32), part; s.T = np.concatenate([s.Q[:, [0, 1, 2]], s.Q[:, [0, 2, 3]]]).astype(np.int32)
def normals(V, F):
    F = np.asarray(F); a, b, c, d = (V[F[:, i]] for i in range(4)); n = np.cross(c - a, d - b); N = np.zeros_like(V); [np.add.at(N, F[:, i], n) for i in range(4)]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
HEAD, EAR, HAIR, SHIRT, PANTS, HAND, FOOT = range(1, 8)
class Person:
    def __init__(s):
        d = np.load(H / 'body.npz'); s.V, s.K, s.W, s.names, s.parent, s.head, s.tail = d['V'], d['K'], d['W'], list(d['names']), d['parent'], d['head'], d['tail']; s.i = {n: i for i, n in enumerate(s.names)}; s.d = d; s.floor = s.V[d['f_body']].reshape(-1, 3)[:, 2].min(); s.stand(); s.dress()
    def stand(s):
        """the model rests with its legs wide apart: bring them under the hips once, and call that the rest"""
        an = s.j('foot.L')[2]; s.pose(feet={q: dict(at=(side(q) * FEET, .0, an - .02), pole=(0, -1, 0)) for q in 'LR'}); d = s.V[:, None] - s.head[s.K]; V = np.einsum('nk,nkij,nkj->ni', s.W, s.R[s.K], d) + np.einsum('nk,nki->ni', s.W, s.p[s.K])
        s.V = V; tail = np.einsum('nij,nj->ni', s.R, s.tail - s.head) + s.p; s.head, s.tail = s.p.copy(), tail
    def dress(s):
        B, T = s.d['f_body'], s.d['f_tights']; b, t = s.V[B].mean(1), s.V[T].mean(1); wr = lambda c: np.minimum(*[(c - s.j(f'lowerarm02.{q}')) @ unit(s.j(f'lowerarm02.{q}') - s.j(f'wrist.{q}')) + 9 * (np.sign(c[:, 0]) != (1 if q == 'L' else -1)) for q in 'LR'])
        arm = np.abs(t[:, 0]) - .2 - .2 * (.56 - t[:, 2]) > 0; up = t[:, 2] > .035; lin = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
        def shirt(v): a = lin(np.abs(v[:, 0]), .2, .5); return .014 + .014 * a
        kz = s.j('lowerleg01.L')[2]; ky = s.j('lowerleg01.L')[1]
        def legs(v): return .012 + .03 * lin(v[:, 2], -.1, -.7) + .013 * np.exp(-((v[:, 2] - kz - .012) / .055) ** 2) * lin(v[:, 1], ky + .01, ky - .06)  # the knee shows through
        s.meshes = [Mesh(s, B[(b[:, 2] - .7 * np.maximum(b[:, 1], 0) > .612) & (np.abs(b[:, 0]) < .11)], HEAD), Mesh(s, T[(t[:, 2] > .02) & (wr(t) > -.16)], SHIRT, shirt, 8, 1, .03), Mesh(s, T[(t[:, 2] < .24) & (np.abs(t[:, 0]) < .3)], PANTS, legs, 8, 1, .012),
            Mesh(s, B[(wr(b) < .02) & (np.abs(b[:, 0]) > .3)], HAND), Mesh(s, B[(b[:, 2] < -.60)], FOOT)]
        h, sh, tr, *_ = s.meshes; v = sh.V; arm = lin((sh.W * np.isin(sh.K, [k for n, k in s.i.items() if n.startswith(('upperarm', 'lowerarm', 'wrist'))])).sum(1), .25, .6); low = (1 - arm) * lin(v[:, 2], .44, .30); ax = np.interp(v[:, 2], [.0, .15, .3, .45], [.196, .186, .176, .172]); f, b = np.interp(v[:, 2], [.0, .15, .3, .45], [-.128, -.134, -.144, -.150]), np.interp(v[:, 2], [.0, .1, .25, .45], [.150, .148, .125, .105])
        c = (f + b) / 2; u = np.stack([v[:, 0] / ax, (v[:, 1] - c) / ((b - f) / 2)], 1); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-3); v[:, 0] += low * (u[:, 0] * ax - v[:, 0]); v[:, 1] += low * (c + u[:, 1] * (b - f) / 2 - v[:, 1]); v[:, 2] -= .15 * (1 - lin(v[:, 2], .03, .30)) * (1 - arm)
        i = s.i; leg = np.isin(sh.K, [k for n, k in i.items() if n.startswith(('upperleg', 'pelvis', 'lowerleg'))]); sh.K = np.where(leg, i['root'], sh.K); d = .42 * lin(v[:, 2], .12, -.07) * (1 - arm); r = lin(v[:, 0], -.05, .05)  # the shirt hangs from the hips, and its hem falls along the thighs
        sh.K = np.concatenate([sh.K, np.tile([i['upperleg01.L'], i['upperleg01.R']], (len(v), 1))], 1); sh.W = np.concatenate([sh.W * (1 - d[:, None]), (d * r)[:, None], (d * (1 - r))[:, None]], 1)
        v = tr.V; zz = [s.j(f'{n}.L') for n in ('foot', 'lowerleg01', 'upperleg01')]; ax = np.stack([np.interp(v[:, 2], [q[2] for q in zz], [q[i] for q in zz]) for i in (0, 1)], 1) * np.stack([np.sign(v[:, 0]), np.ones(len(v))], 1); d = v[:, :2] - ax; r = np.linalg.norm(d, axis=1); want = np.interp(v[:, 2], [-.8, -.3, -.12, -.05], [.072, .080, .084, 0]); d *= (np.maximum(r, want) / np.maximum(r, 1e-3))[:, None]; v[:, :2] = ax + d; v[:, 0] = np.where(np.sign(v[:, 0]) == np.sign(ax[:, 0]), v[:, 0], np.sign(ax[:, 0]) * .002)
        v = h.V; k = np.clip(1 - np.linalg.norm((v - [0, -.19, .755]) / [.06, .07, .05], axis=1), 0, 1)[:, None] ** .5  # no mouth, no chin crease: nobody in particular
        for _ in range(40): h.V = h.V * (1 - k) + (h.L @ h.V) * k
        k = np.clip(1 - np.linalg.norm((np.abs(v) - [.035, .15, .815]) / [.05, .06, .03], axis=1), 0, 1)[:, None] ** .5
        for _ in range(20): h.V = h.V * (1 - k) + (h.L @ h.V) * k
        for m in s.meshes: m.rest = m.S @ m.V
        v = h.rest; x, y, z = np.abs(v[:, 0]), v[:, 1], v[:, 2]; line = np.interp(y, [-.19, -.15, -.10, -.075, -.055, -.03, .0, .03, .06], [.885, .872, .865, .82, .80, .80, .765, .735, .72]); h.field, h.alt = (z - line).astype(f32), HAIR
        v = sh.rest; sh.field, sh.alt = np.maximum(np.maximum(-.07 - v[:, 2], np.where(v[:, 2] > .55, .078 - np.hypot(v[:, 0], (v[:, 1] + .012) * .95), -1)), -.045 - wr(v)).astype(f32), 255; v = tr.rest; tr.field, tr.alt = np.maximum(-.705 - v[:, 2], v[:, 2] - .10).astype(f32), 255
    def j(s, n): return s.head[s.i[n]]
    def limb(s, a, b, c, pa, target, pole, side):
        """two bones from a point to a target, the joint pointing to the pole"""
        l1, l2 = np.linalg.norm(s.j(b) - s.j(a)), np.linalg.norm(s.j(c) - s.j(b)); v = target - pa; D = min(np.linalg.norm(v), (l1 + l2) * .9995); d = unit(v); x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); h = np.sqrt(max(l1 * l1 - x * x, 0)); p = np.asarray(pole, float); p = unit(p - d * (p @ d)); e = pa + d * x + p * h; w = pa + d * D
        ax = np.cross(d, p) * (1 if 'arm' in a else -1); return e, w, frame(e - pa, ax) @ frame(s.j(b) - s.j(a), side).T, frame(w - e, ax) @ frame(s.j(c) - s.j(b), side).T
    def pose(s, root=(0, 0, 0), pitch=0., spine=0., neck=0., nod=0., hands=None, feet=None, fingers=None, turn=0., extra=None, look=0.):
        """pitch: how far the hips fold forward, spine: how much the back itself curls, neck and nod: the head against the back.
        hands, feet: {'L': dict(at=, pole=, R=)} in the world; fingers: {'L': (curl, spread)} in degrees; extra: {bone: how it is turned in the world}, a hand may carry twist=1: the forearm turns with it; turn: the whole person round the upright axis; look: only the head, + to its own left"""
        n = len(s.names); R, p, i, X = np.zeros((n, 3, 3)), np.zeros((n, 3)), s.i, np.array([1., 0, 0]); loc = {}; T = rot((0, 0, 1), turn)
        for b in ('spine05', 'spine04', 'spine03', 'spine02', 'spine01'): loc[b] = rot(X, spine / 5)
        for b in ('neck01', 'neck02', 'neck03'): loc[b] = rot(X, neck / 3)
        loc['head'] = rot(X, nod)
        if look: Y = (0, 0, 1); loc |= {b: rot(Y, look * g) @ loc[b] for b, g in (('neck01', .12), ('neck02', .18), ('neck03', .25), ('head', .45))}
        fixed = dict(extra or {}); hip = s.head[i['root']]
        for k, nm in enumerate(s.names):
            q = s.parent[k]
            if q < 0: R[k] = T @ rot(X, pitch); p[k] = hip + np.asarray(root); continue
            p[k] = p[q] + R[q] @ (s.head[k] - s.head[q]); R[k] = fixed.get(nm, R[q] @ loc.get(nm, np.eye(3)))
            sd = nm[-1]
            if nm[:-2] == 'upperarm01' and hands and sd in hands:
                h = hands[sd]; e, w, A, B = s.limb(f'upperarm01.{sd}', f'lowerarm01.{sd}', f'wrist.{sd}', p[k], np.asarray(h['at'], float), h['pole'], X); R[k] = A; fixed |= {f'upperarm02.{sd}': A, f'lowerarm01.{sd}': B, f'lowerarm02.{sd}': B, f'wrist.{sd}': h.get('R', B) if not callable(h.get('R')) else h['R'](B)}
                if h.get('twist'): a = unit(s.j(f'wrist.{sd}') - s.j(f'lowerarm01.{sd}')); Q = B.T @ fixed[f'wrist.{sd}']; o = unit(np.cross(a, [0, 0, 1])); q = Q @ o; q = unit(q - a * (q @ a)); g = np.degrees(np.arctan2(np.cross(o, q) @ a, o @ q)); fixed |= {f'lowerarm01.{sd}': B @ rot(a, g * .2), f'lowerarm02.{sd}': B @ rot(a, g * .65)}
            if nm[:-2] == 'upperleg01' and feet and sd in feet:
                h = feet[sd]; e, w, A, B = s.limb(f'upperleg01.{sd}', f'lowerleg01.{sd}', f'foot.{sd}', p[k], np.asarray(h['at'], float), h.get('pole', (0, -1, 0)), X); R[k] = A; fixed |= {f'upperleg02.{sd}': A, f'lowerleg01.{sd}': B, f'lowerleg02.{sd}': B, f'foot.{sd}': h.get('R', np.eye(3))}
            if nm.startswith('finger') and fingers and sd in fingers:
                c, sp = fingers[sd]; f, g = int(nm[6]), int(nm[8]); w = s.j(f'wrist.{sd}'); pn = unit(np.cross(s.j(f'finger2-1.{sd}') - w, s.j(f'finger5-1.{sd}') - w)) * (-1 if sd == 'L' else 1); d = unit(s.tail[k] - s.head[k]); hinge = np.cross(d, pn)
                L = rot(hinge, (c if np.isscalar(c) else c[f - 1]) * (.7 if f == 1 else 1)); L = (rot(pn, sp * (f - 3) * (-1 if sd == 'L' else 1)) @ L) if g == 1 and f > 1 else L; R[k] = R[q] @ L
        s.R, s.p = R, p; return s
    def joint(s, n): return s.p[s.i[n]]
    def shape(s, m):
        """where a mesh is in this pose"""
        d = m.V[:, None] - s.head[m.K]; v = np.einsum('nk,nkij,nkj->ni', m.W, s.R[m.K], d) + np.einsum('nk,nki->ni', m.W, s.p[m.K])
        if m.sag:
            q = np.clip(-normals(v, m.F)[:, 2], 0, 1) ** 1.5 * m.sag
            for _ in range(6): q = .5 * q + .5 * (m.L @ q)
            v[:, 2] -= q
        return m.S @ v

def ease(x): x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)
def mix(a, b, k): return np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k
def slerp(A, B, k):
    Q = A.T @ B; t = np.degrees(np.arccos(np.clip((np.trace(Q) - 1) / 2, -1, 1))); ax = np.array([Q[2, 1] - Q[1, 2], Q[0, 2] - Q[2, 0], Q[1, 0] - Q[0, 1]]); return A if t < 1e-3 else A @ rot(ax, t * k)
def palm(P, sd, point, face):
    """how a hand is turned so that the fingers point one way and the palm looks another"""
    w = P.j(f'wrist.{sd}'); d = P.j(f'finger3-1.{sd}') - w; n = np.cross(P.j(f'finger2-1.{sd}') - w, P.j(f'finger5-1.{sd}') - w) * (-1 if sd == 'L' else 1); return frame(point, face) @ frame(d, n).T
def side(sd): return 1. if sd == 'L' else -1.
FEET = .105  # half the distance between the ankles
def bow(P, k, flat=1., lift=0., hands=None, arms=1.):
    """from standing (0) to the bow (1). flat < 1: the back stays round and high. lift: the head too high (+) or too low (-), in degrees"""
    e = ease(k); h = e if hands is None else ease(hands); X = np.array([1., 0, 0]); pitch = e * (84 * flat); an = P.j('foot.L')[2]; back = .13 * e
    leg = .9975 * sum(np.linalg.norm(P.j(b) - P.j(a)) for a, b in (('upperleg01.L', 'lowerleg01.L'), ('lowerleg01.L', 'foot.L'))); P.pose((0, back, 0), pitch); hp = P.joint('upperleg01.L'); root = np.array([0, back, an + np.sqrt(leg ** 2 - hp[1] ** 2 - (hp[0] - FEET) ** 2) - hp[2]])
    feet = {q: dict(at=(side(q) * FEET, .0, an), pole=(side(q) * .08, -1, 0), R=rot((0, 0, 1), side(q) * 3)) for q in 'LR'}; H = {}; F = {}
    P.pose(root, pitch, 0, 0, 0, None, feet)
    for q in 'LR':
        s = side(q); kn = P.joint(f'lowerleg01.{q}'); sh = P.joint(f'upperarm01.{q}'); a = np.array([s * .235, sh[1] + .02, .055]); b = kn + np.array([s * .010, -.146, .068]); w = mix(a, b, h) + np.array([s * .05, -.14, 0]) * np.sin(np.pi * h) * (1 - .6 * e)
        H[q] = dict(at=w, pole=mix((s * .35, 1, 0), (s * 1., .25, .1), h), R=slerp(palm(P, q, (s * .05, -.12, -1), (-s, .1, 0)), palm(P, q, (s * .10, .13, -1), (-s * .16, 1, .13)), h)); F[q] = (mix(16, 6, h), mix(0, 9, h))
    return P.pose(root, pitch, -4 * e + (1 - flat) * 40 * e, 6 * e - lift * .5 + 4, -10 * e - lift * .5 - 6, H, feet, F)
