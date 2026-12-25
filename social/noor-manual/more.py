"""more.py: what the nine later films of Show Me How share (friday, funeral, iftar, join, late, times, umrah, visit, zakat).
The pen of the manual, drawing only the piece of paper it touches (the same lines, many times faster); people printed once and set down in rows; a woman in ordinary modest clothes;
rope, trees, footprints, small things of a mosque. Nothing here changes a film that does not import it."""
import copy, functools
from scipy import ndimage
from scipy.spatial import ConvexHull
from kit import *
import kit as K
from poses_more import *
SCARF, DRESS = 15, 8
GREY, LIGHTGREY, WOOD, WOODD, SANDC, SANDD, STONE, STONED, GREEN, NIGHT = (hexa(c) for c in ('#A9A694', '#D9D2BC', '#C08A55', '#7A4A22', '#E6D2A2', '#B79A5E', '#D8CFBA', '#8E8570', '#4F7F3F', '#1F2747'))
# ---- the same pen, only where it draws
def _box(q, pad): x0, y0 = np.floor(q.min(0) - pad); x1, y1 = np.ceil(q.max(0) + pad); x0, y0, x1, y1 = max(int(x0), 0), max(int(y0), 0), min(int(x1) + 1, W), min(int(y1) + 1, HT); return (x0, y0, x1, y1) if x1 > x0 and y1 > y0 else None
def _i8(q, o): return np.int32((np.clip(np.asarray(q, float), -4000, 6000) - o) * SS * 8)
def _line(s, pts, w, col=INK, k=1., dash=None, head=0, alpha=1.):
    P = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = d[-1] * float(np.clip(k, 0, 1))
    if L < 2 or alpha <= 0: return s
    b = _box(P, w / 2 + head + 3)
    if b is None: return s
    o = np.array(b[:2]); at = lambda t: np.stack([np.interp(t, d, P[:, i]) for i in (0, 1)], -1); m = np.zeros(((b[3] - b[1]) * SS, (b[2] - b[0]) * SS), np.uint8); end = L - (head * .8 if head else 0); a = 0.
    while a < end:
        e = min(a + dash[0], end) if dash else end; q = at(np.linspace(a, e, max(int((e - a) / 4), 2))); cv2.polylines(m, [_i8(q, o)], False, 255, max(int(w * SS), 1), cv2.LINE_AA, 3); a = e + (dash[1] if dash else 1)
    if head and L > head: t = at(L); u = unit(t - at(L - head)); n = np.array([-u[1], u[0]]); cv2.fillPoly(m, [_i8([t, t - u * head + n * head * .62, t - u * head - n * head * .62], o)], 255, cv2.LINE_AA, 3)
    return s.stamp(m, col, o, alpha)
def _disc(s, xy, r, col, txt=None, tcol=PAPER, size=None, alpha=1.):
    b = _box(np.array([xy], float), r + 3)
    if b: m = np.zeros(((b[3] - b[1]) * SS, (b[2] - b[0]) * SS), np.uint8); cv2.circle(m, tuple(int(v) for v in _i8(xy, np.array(b[:2]))), int(r * SS * 8), 255, -1, cv2.LINE_AA, 3); s.stamp(m, col, b[:2], alpha)
    return s.text(txt, (xy[0], xy[1] + r * .06), size or int(r * 1.15), tcol, 900, anchor='mm') if txt else s
def _stamp(s, mask, col, at=(0, 0), alpha=1.):
    b = cv2.boundingRect(mask) if mask.size > 200000 else (0, 0, mask.shape[1], mask.shape[0])  # a big grey mask is cut to what is on it
    if b[2] == 0 or alpha <= 0: return s
    x0, y0, x1, y1 = b[0] // SS * SS, b[1] // SS * SS, min(-(-(b[0] + b[2]) // SS) * SS, mask.shape[1]), min(-(-(b[1] + b[3]) // SS) * SS, mask.shape[0]); return _stamp0(s, mask[y0:y1, x0:x1], col, (int(at[0]) + x0 // SS, int(at[1]) + y0 // SS), alpha)
_stamp0 = Panel.stamp; Panel.line, Panel.disc, Panel.stamp = _line, _disc, _stamp
def poly(p, pts, col, line=5., alpha=1., close=True):
    q = np.asarray(pts, float); b = _box(q, 3)
    if b is None: return p
    if col is not None: m = np.zeros(((b[3] - b[1]) * SS, (b[2] - b[0]) * SS), np.uint8); cv2.fillPoly(m, [_i8(q, np.array(b[:2]))], 255, cv2.LINE_AA, 3); p.stamp(m, col, b[:2], alpha)
    if line: p.line(np.vstack([q, q[:1]]) if close else q, line, alpha=alpha)
    return p
def shaded(p, pts, col, dot, light=(-.4, -.6), depth=60, pitch=10., line=5., most=.5, alpha=1.):
    q = np.asarray(pts, float); b = _box(q, 3)
    if b is None: return p
    m = np.zeros(((b[3] - b[1]) * SS, (b[2] - b[0]) * SS), np.uint8); cv2.fillPoly(m, [_i8(q, np.array(b[:2]))], 255, cv2.LINE_AA, 3); p.stamp(m, col, b[:2], alpha)
    if most > 0: yy, xx = np.mgrid[b[1] * SS:b[3] * SS, b[0] * SS:b[2] * SS].astype(f32) / SS; l = unit(light); d = -((xx - q[:, 0].mean()) * l[0] + (yy - q[:, 1].mean()) * l[1]); D = dots((np.clip(d / depth * .5, 0, 1) * most).astype(f32), pitch * SS, 45, (b[0] * SS, b[1] * SS)); p.stamp((D * 255 * (m > 127)).astype(np.uint8), dot, b[:2], alpha)
    return p.line(np.vstack([q, q[:1]]), line, alpha=alpha) if line else p
K.poly, K.shaded = poly, shaded
def even(txt, w, n, g):
    """n lines of nearly equal length, broken where the voice rests: after a sentence, never one word after it"""
    X = txt.split(); m = len(X); L = [[g(' '.join(X[i:j])) for j in range(m + 1)] for i in range(m)]; T = g(txt) / n; stop = [x[-1] in '.?!:؟' for x in X]; comma = [x[-1] in ',،' for x in X]; C = {(0, 0): (0., [])}
    def cost(i, j): c = ((L[i][j] - T) / T) ** 2 + 1e6 * (L[i][j] > w); return c if j == m else c + (-.10 if stop[j - 1] else -.04 if comma[j - 1] else .0) + (.30 if j - 1 > i and stop[j - 2] and not stop[j - 1] else 0) + (.10 if stop[j] and not stop[j - 1] else 0)
    for k in range(1, n + 1):
        for j in range(k, m + 1):
            c = [(C[k - 1, i][0] + cost(i, j), C[k - 1, i][1] + [' '.join(X[i:j])]) for i in range(k - 1, j) if (k - 1, i) in C]
            if c: C[k, j] = min(c, key=lambda q: q[0])
    return C[n, m][1]
K.even = even
# ---- a picture that does not change is drawn once
_kept = {}
def once(p, key, fn, most=5):
    """what stands still behind the rest: drawn the first time, then only laid down"""
    if key not in _kept:
        while len(_kept) >= most: del _kept[next(iter(_kept))]
        fn(p); _kept[key] = p.C.copy()
    else: p.C = _kept[key].copy()
    return p
def sprite(draw, pad=3):
    """whatever draw(panel) prints, as a cut-out: colour times cover, cover, corner. Printed on two papers, so the edges are exact"""
    A = Panel(); A.C = SHEET.copy(); draw(A); B = Panel(); B.C = np.zeros_like(SHEET); draw(B); a = np.clip(1 - (A.C - B.C).sum(-1) / SHEET.sum(-1), 0, 1); a[a < .012] = 0; ys, xs = np.where(a > 0); y0, y1, x0, x1 = max(ys.min() - pad, 0), min(ys.max() + pad + 1, HT), max(xs.min() - pad, 0), min(xs.max() + pad + 1, W); return B.C[y0:y1, x0:x1].copy(), a[y0:y1, x0:x1, None].astype(f32), (x0 - 540, y0 - 1200)
def put_down(p, sp, x, y, a=1., s=1., mirror=False):
    """a cut-out, its point 540, 1200 at x, y"""
    im, m, o = sp
    if mirror: im, m, o = im[:, ::-1], m[:, ::-1], (-(o[0] + im.shape[1]), o[1])
    fx, fy = x + o[0] * s, y + o[1] * s; x0, y0 = int(np.floor(fx)), int(np.floor(fy))
    if s != 1 or abs(fx - x0) > .02 or abs(fy - y0) > .02:  # it may stand between two pixels, so that a slow walk does not shake
        h, w = im.shape[:2]; w2, h2 = int(w * s) + 3, int(h * s) + 3; Q = np.float32([[s, 0, fx - x0], [0, s, fy - y0]]); fl = cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR
        if s < .6: im, m = (cv2.resize(v, (max(int(w * s), 1), max(int(h * s), 1)), interpolation=cv2.INTER_AREA) for v in (im, m)); m = m[..., None]
        else: im, m = cv2.warpAffine(im, Q, (w2, h2), flags=fl), cv2.warpAffine(m, Q, (w2, h2), flags=fl)[..., None]
    h, w = im.shape[:2]; a0, b0, a1, b1 = max(y0, 0), max(x0, 0), min(y0 + h, HT), min(x0 + w, W)
    if a1 > a0 and b1 > b0 and a > 0: r = np.s_[a0:a1, b0:b1]; q = np.s_[a0 - y0:a1 - y0, b0 - x0:b1 - x0]; p.C[r] = p.C[r] * (1 - m[q] * a) + im[q] * a
    return p
# ---- people
def cloth(P, long_): P.meshes[1].field = P.f0.copy() if long_ else (hem(P, -.02), P.meshes[1].field)[1]; return P
class Dress(Mesh):
    """the skirt of a long dress: it hangs from the hips round both legs, whatever they do"""
    def __init__(s, P, part, top=.10, low=.030, flare=.10, nz=34, na=72):
        s.part, s.sag, s.top, s.low, s.flare, s.nz, s.na = part, 0, top, low, flare, nz, na; i = np.arange(nz - 1)[:, None] * na + np.arange(na)[None]; j = np.arange(nz - 1)[:, None] * na + (np.arange(na)[None] + 1) % na; s.Q = np.stack([i, j, j + na, i + na], -1).reshape(-1, 4); s.T = np.concatenate([s.Q[:, [0, 1, 2]], s.Q[:, [0, 2, 3]]]).astype(np.int32); s.field, s.alt = np.full(nz * na, -1, f32), part; s.V = None
    def drape(s, v, floor):
        """v: the points of the legs and hips. Ring by ring from the hips down the cloth is at least as wide as what is under it"""
        z1 = min(np.quantile(v[:, 2], .995), v[:, 2].max()) - .0; z0 = floor + s.low; c = np.median(v[:, :2], 0) * 0 + (v[:, :2].max(0) + v[:, :2].min(0)) / 2; zs = np.linspace(z1, z0, s.nz); th = np.linspace(0, 2 * np.pi, s.na, endpoint=False); D = np.stack([np.cos(th), np.sin(th)], 1); R = np.zeros((s.nz, s.na)); h = (z1 - z0) / (s.nz - 1); prev = None
        for k, z in enumerate(zs):
            q = v[np.abs(v[:, 2] - z) < max(h, .022), :2] - c
            if len(q) > 12:
                H = ConvexHull(q); e = H.equations; d = D @ e[:, :2].T; r = np.where(d > 1e-6, -e[:, 2] / np.maximum(d, 1e-6), 9).min(1); r = np.maximum(r, .02)
            else: r = prev if prev is not None else np.full(s.na, .05)
            if prev is not None: r = np.maximum(r, prev * .985)
            R[k] = prev = r
        R = ndimage.gaussian_filter(R, (1.6, 2.2), mode=('nearest', 'wrap')); u = np.linspace(0, 1, s.nz)[:, None]; R = R + .018 + s.flare * u * .5 * min((z1 - z0) / .8, 1) + .010 * u * np.sin(th * 7 + .6)[None] * (.3 + u) * min((z1 - z0) / .5, 1); R[0] *= .10; R[1] *= .62; R[2] *= .84; R[3] *= .95; zs[1] = zs[0] - .3 * (zs[0] - zs[2]); return np.concatenate([np.concatenate([c + D * R[k][:, None], np.full((s.na, 1), z)], 1) for k, z in enumerate(zs)])  # closed on top: there is a person in it
class Sister(Body):
    """the same plain figure in a long loose dress and a headscarf; the face and the hands stay free"""
    def __init__(s, dress='#8A6FA0', scarf='#D8C3A5', trim='#4A3560'):
        super().__init__(); s.dcol, s.scol, s.dcol2 = hexa(dress), hexa(scarf), hexa(trim); b = s.d['f_body']; c = s.V[b].mean(1); m = Mesh(s, b[(c[:, 2] > .50) & (np.abs(c[:, 0]) < .17)], SCARF, .010, 2, 1); V = m.V; ax = np.stack([np.zeros(len(V)), np.interp(V[:, 2], [.5, .7, .8], [-.005, -.030, -.045])], 1); d = V[:, :2] - ax; r = np.linalg.norm(d, axis=1)
        want = np.interp(V[:, 2], [.50, .56, .60, .65, .70, .74], [.05, .13, .135, .118, .106, .0]); m.V = np.concatenate([ax + d * (np.maximum(r, want) / np.maximum(r, 1e-3))[:, None], V[:, 2:]], 1)
        for _ in range(10): L = m.L @ m.V; k = np.clip((.70 - m.V[:, 2]) / .06, 0, 1)[:, None] * .7; m.V = m.V * (1 - k) + L * k
        m.rest = m.S @ m.V; v = m.rest; m.field, m.alt = np.where(v[:, 1] < -.055, 1 - np.hypot(v[:, 0] / .064, (v[:, 2] - .795) / .088), -1).astype(f32), 255; s.hood = m; w = s.meshes[1]; w.part = DRESS; cp = copy.copy(w); cp.V = w.V + normals(w.V, w.F) * .013; cp.part = SCARF; q = w.rest; cp.rest = cp.S @ cp.V; cp.field = (np.hypot(q[:, 0] * .86, q[:, 2] - .60) - .235 + .02 * np.sin(np.arctan2(q[:, 0], .6 - q[:, 2]) * 3)).astype(f32); cp.alt = 255; s.cape = cp  # the scarf falls over shoulders and chest
        wr = np.minimum(*[(q - s.j(f'lowerarm02.{e}')) @ unit(s.j(f'lowerarm02.{e}') - s.j(f'wrist.{e}')) + 9 * (np.sign(q[:, 0]) != side(e)) for e in 'LR']); w.field = np.where(np.abs(q[:, 0]) > .30, -.150 - wr, np.maximum(w.field, .02 - q[:, 2])).astype(f32); s.f0 = w.field.copy(); s.skirt = Dress(s, DRESS); s.meshes[0].alt = SCARF; s.legsm = s.meshes[2]; s.meshes = [s.meshes[0], s.hood, s.cape, s.meshes[1], s.skirt, s.meshes[3], s.meshes[4]]; s.wear()
    def wear(s): FILL[DRESS], DOT[DRESS], FILL[SCARF], DOT[SCARF] = s.dcol, s.dcol2, s.scol, s.dcol2 * .6 + s.scol * .4; return s
    def shape(s, m):
        if m is s.skirt: v = super().shape(s.legsm); return m.drape(v[::3], FLOOR)
        return super().shape(m)
def coloured(part, col, dot=None):
    """changes a colour for one drawing: with coloured(SHIRT, x): draw it"""
    class C:
        def __enter__(s): s.k = FILL[part], DOT[part]; FILL[part] = col; DOT[part] = dot if dot is not None else s.k[1]
        def __exit__(s, *a): FILL[part], DOT[part] = s.k
    return C()
_sis = {}
def sister(dress='#8A6FA0', scarf='#D8C3A5', trim='#4A3560'):
    if (dress, scarf) not in _sis: _sis[dress, scarf] = Sister(dress, scarf, trim)
    return _sis[dress, scarf].wear()
_people = {}
def figure(P, name, S, view, k, shirt=None, long_=1, dot=None, outer=None, inner=None, marks=None, extra=None, pants=None):
    """a small person printed once: name (posture), S (posture), view (az, el), k pixels to the metre. The point under the person stands at 540, 1200"""
    key = (id(P), name, view, round(k, 3), None if shirt is None else tuple(shirt), None if pants is None else tuple(pants), long_)
    if key not in _people:
        while len(_people) > 70: del _people[next(iter(_people))]  # the memory of a small machine
        def draw(q):
            start(P); woman = isinstance(P, Sister)
            if woman: P.wear()
            else: cloth(P, long_)
            put(P, S() if callable(S) else S); v = View(*view, k, (0, 0, FLOOR), (540, 1200)); o = outer or float(np.clip(k * .0088, 2.4, 5.2)); i = inner or float(np.clip(k * .0058, 1.6, 3.4))
            with coloured(SHIRT, FILL[SHIRT] if shirt is None else shirt, dot if dot is not None else (DOT[SHIRT] if shirt is None else shirt * .62)), coloured(PANTS, FILL[PANTS] if pants is None else pants, None if pants is None else pants * .6): person(P, q, v, outer=o, inner=i, marks=(k > 330 if marks is None else marks) and not woman); extra and extra(q, v)
        _people[key] = sprite(draw)
        start(P)
    return _people[key]
def crowd(p, view, L, a=1.):
    """L = [(cut-out, (x, y) on the ground)]: set down from the far ones to the near ones"""
    for sp, at in sorted(L, key=lambda e: -float((np.array([*e[1], 0.]) @ view.f))): q = view(np.array([[*at, FLOOR]]))[0]; put_down(p, sp, q[0], q[1], a)
    return p
def on(view, pts, z=FLOOR): q = np.asarray(pts, float); return view(np.concatenate([q, np.full((len(q), 1), z)], 1))[:, :2]
# ---- things
def tube(path, r, n=12, turns=0., strands=3):
    """a rope or a pole along a path: corners, faces, and a number that winds round it (for the strands)"""
    P = np.asarray(path, float); T = np.gradient(P, axis=0); T /= np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-9); N = np.zeros_like(P); u = np.array([0, 0, 1.]) if abs(T[0, 2]) < .8 else np.array([1., 0, 0])
    for i in range(len(P)): u = unit(u - T[i] * (u @ T[i])); N[i] = u
    B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, n, endpoint=False); R = np.full(len(P), r) if np.ndim(r) == 0 else np.asarray(r); V = (P[:, None] + (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * B[:, None]) * R[:, None, None]).reshape(-1, 3); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; f = np.sin(strands * (a[None] + s[:, None] * turns)).ravel()
    i = np.arange(len(P) - 1)[:, None] * n + np.arange(n)[None]; j = np.arange(len(P) - 1)[:, None] * n + (np.arange(n)[None] + 1) % n; Q = np.stack([i, j, j + n, i + n], -1).reshape(-1, 4); return V, np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]).astype(np.int32), f.astype(f32), Q
def draw_tube(p, view, path, r, part, alt=0, turns=0., strands=3, n=12, bias=0., near=0.): V, T, f, Q = tube(path, r, n, turns, strands); p.mesh(view, V, T, part, (f - bias) if alt else None, alt, normals(V, Q), near=near); return p
def post(p, view, x, y, r, z0, z1, part, alt=0, n=40, rings=0., near=0.):
    """an upright round post; rings: how many bands to the metre"""
    k = max(int((z1 - z0) * 60), 2); z = np.linspace(z0, z1, k); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = np.stack([np.repeat(x + 0 * z, n) + np.tile(np.cos(a), k) * r, np.repeat(y + 0 * z, n) + np.tile(np.sin(a), k) * r, np.repeat(z, n)], 1); i = np.arange(k - 1)[:, None] * n + np.arange(n)[None]; j = np.arange(k - 1)[:, None] * n + (np.arange(n)[None] + 1) % n; Q = np.stack([i, j, j + n, i + n], -1).reshape(-1, 4); N = np.stack([np.tile(np.cos(a), k), np.tile(np.sin(a), k), np.zeros(k * n)], 1); p.mesh(view, V, np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]).astype(np.int32), part, np.sin(V[:, 2] * rings * 2 * np.pi).astype(f32) if rings else None, alt, N, near=near)
    c = np.vstack([V[-n:], [[x, y, z1]]]); p.mesh(view, c, np.array([[i, (i + 1) % n, n] for i in range(n)], np.int32), part, shade=np.full(n + 1, .85), near=near); return p
def slab(p, pts, h, col, sidecol, line=5., up=(0, -1)):
    """a flat plate standing h pixels high under its outline (seen from above): the side first, then the top"""
    q = np.asarray(pts, float); u = np.array(up, float) * h; a = np.vstack([q, q - u]); H = ConvexHull(a); poly(p, a[H.vertices], sidecol, line); return poly(p, q, col, line)
def foot(L=1., sd=1, n=60):
    """the print of a bare foot, toes up, about 1 long; sd +1 = the right foot (its big toe is on the left)"""
    k = np.array([(-.13, .42), (-.16, .20), (-.13, -.02), (-.185, -.20), (-.10, -.33), (.06, -.31), (.165, -.18), (.15, .02), (.115, .24), (.10, .42), (0, .50)]) * L; t = np.linspace(0, 1, len(k) + 1); from scipy.interpolate import CubicSpline; q = CubicSpline(t, np.vstack([k, k[:1]]), bc_type='periodic')(np.linspace(0, 1, n)); toes = [(np.array(c) * L, np.array(r) * L) for c, r in (((-.135, -.435), (.062, .078)), ((-.030, -.440), (.040, .055)), ((.048, -.415), (.036, .048)), ((.112, -.370), (.033, .043)), ((.165, -.310), (.029, .038)))]; f = np.array([sd, 1.]); return [q * f] + [np.stack([c[0] + np.cos(a) * r[0], c[1] + np.sin(a) * r[1]], 1) * f for c, r in toes for a in (np.linspace(0, 2 * np.pi, 20),)]
def prints(p, view, at, col, a=1., L=.27, z=FLOOR, line=0):
    """footprints on the ground: at = [(x, y, heading in degrees (0 walks to -y), side: +1 the right foot)]"""
    for i, (x, y, h, sd) in enumerate(at):
        c, s = np.cos(np.radians(h)), np.sin(np.radians(h)); al = a[i] if np.ndim(a) else a
        if al <= .01: continue
        for q in foot(L, sd): q = q * [-1, 1]; w = np.stack([x + q[:, 0] * c - q[:, 1] * s, y + q[:, 0] * s + q[:, 1] * c], 1); poly(p, on(view, w, z), col[i] if isinstance(col, list) else col, line, al)
    return p
def track(path, step=.36, wide=.09, first=1):
    """where the feet land along a path on the ground: [(x, y, heading, side)]"""
    P = np.asarray(path, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; out = []; s = first
    for t in np.arange(step * .5, d[-1], step): a, b = (np.array([np.interp(np.clip(t + e, 0, d[-1]), d, P[:, i]) for i in (0, 1)]) for e in (-.05, .05)); u = unit(b - a); n = np.array([u[1], -u[0]]); c = (a + b) / 2 - n * wide * s * -1 * -1; out.append((c[0], c[1], np.degrees(np.arctan2(u[0], -u[1])), s)); s = -s
    return out
def bubble(p, box, tip, col=WHITE, r=40, w=6):
    """a speech bubble, its tip at a point"""
    x0, y0, x1, y1 = box; q = rrect(x0, y0, x1, y1, r); c = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); u = unit(np.array(tip) - c); n = np.array([-u[1], u[0]]) * 26; e = c + u * min((x1 - x0) / 2 / max(abs(u[0]), 1e-3), (y1 - y0) / 2 / max(abs(u[1]), 1e-3)) * .94; m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(q)], 1); cv2.fillPoly(m, [np.int32([e + n, tip, e - n])], 1); c_ = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); return poly(p, c_, col, w)
def palmtree(p, x, y, h, s=1., lean=.08, sway=0., n=9, seed=1, col=None, trunk=None):
    """a date palm, its foot at x, y"""
    col = GREEN if col is None else col; trunk = WOOD if trunk is None else trunk; c = bez((x, y), (x + h * lean * .3, y - h * .55), (x + h * lean + sway, y - h), n=24); u = np.gradient(c, axis=0); u /= np.linalg.norm(u, axis=1, keepdims=True); N = np.stack([-u[:, 1], u[:, 0]], 1); w = np.linspace(30, 17, 24)[:, None] * s; shaded(p, np.vstack([c + N * w / 2, (c - N * w / 2)[::-1]]), trunk, WOODD, light=(-1, 0), depth=26 * s, pitch=7, line=max(3., 5 * s)); [p.line(bez(c[i] + N[i] * w[i] / 2, c[i] + u[i] * -7 * s, c[i] - N[i] * w[i] / 2, n=8), max(2., 2.6 * s)) for i in range(2, 23, 2)]
    T = c[-1]; A = np.linspace(198, -18, n); rg = np.random.default_rng(seed)
    for a in sorted(A, key=lambda a: -abs(a - 90) * 0 + np.sin(np.radians(a))):
        a = a + rg.uniform(-6, 6); r = 205 * s * rg.uniform(.88, 1.08); d = np.array([np.cos(np.radians(a)), -np.sin(np.radians(a))]); e = T + d * r + [sway * .6, 95 * s * (1 - .55 * d[1] * -1)]; m = T + d * r * .62 + [0, -52 * s]; q = bez(T, m, e, n=15); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nn = np.stack([-t[:, 1], t[:, 0]], 1); b = np.sin(np.linspace(.12, np.pi, 15) ** .92)[:, None] * 27 * s; zig = 1 - .30 * (np.arange(15) % 2)[:, None]; shaded(p, np.vstack([q + nn * b * zig, (q - nn * b * zig)[::-1]]), col, col * .55, light=(-.3, -1), depth=70 * s, pitch=7, line=max(2.4, 3.6 * s)); p.line(q, max(1.6, 2. * s))
    return p
def wheel(p, x, y, r, a=0., k=1., gold=True, txt=None):
    """a gold wheel: one cycle of the prayer; grey while it does not count"""
    if r < 2 or k <= 0: return p
    c1, c2 = (GOLD, hexa('#F8D98A')) if gold else (hexa('#C9C2AC'), hexa('#E5DFCC')); p.disc((x, y), r, INK, alpha=k); p.disc((x, y), r * .90, c1, alpha=k); p.disc((x, y), r * .62, INK, alpha=k); p.disc((x, y), r * .55, c2, alpha=k)
    if txt: return p.text(txt, (x, y + r * .05), int(r * .82), INK, 900, anchor='mm', alpha=k)
    [p.line([(x, y), (x + np.cos(a + i * 1.2566) * r * .56, y + np.sin(a + i * 1.2566) * r * .56)], r * .12, alpha=k) for i in range(5)]; return p.disc((x, y), r * .17, INK, alpha=k)
def goldwheel(p, x, y, r, f, a=0.):
    """grey (f 0) to gold (f 1), the gold rising in it"""
    wheel(p, x, y, r, a, 1., False)
    if f > 0: C = p.C.copy(); wheel(p, x, y, r, a); m = np.zeros((HT, W), f32); yc = y + r - 2 * r * f; m[max(int(yc), 0):] = 1; p.C = C * (1 - m[..., None]) + p.C * m[..., None]
    return p
def take_words(S, i):
    """when every word of line i is said, on the clock of the open step: from the take when it exists, else by the length of the words"""
    l = S.L[i]; ar = l.kind == 'say'; w = (l.ar if ar else l.en).split(); n = np.array([len(re.sub(r'[\u064b-\u065f\u0670]', '', x)) + 1.5 for x in w]); c = np.r_[0, np.cumsum(n)] / n.sum(); t = l.t0 + (l.t1 - l.t0 - (.45 if ar else .3)) * c; k = j = 0
    while j < i: k += S.L[j].kind != 'verse'; b = S.L[j]; j += 1; j = next((q for q in range(j, len(S.L)) if S.L[q].kind != 'line' or S.L[q].beat != b.beat), len(S.L)) if b.kind == 'line' else j
    f = sorted(glob.glob(f'{TAKES}/{S.film}-f{k:02d}__*.json')) if ar and j == i else []
    if f:
        T = json.load(open(f[0]))['words']
        if len(T) == len(w): t = np.array([l.t0 + x[0] - T[0][0] * 0 for x in T] + [l.t0 + T[-1][1]])
    return t - S.base
def under(p, x, y, w, h, a=.30, blur=22):
    """the soft shadow of a thing that lies on the paper"""
    b = _box(np.array([[x - w / 2, y - h / 2], [x + w / 2, y + h / 2]]), blur * 3)
    if b: m = np.zeros((b[3] - b[1], b[2] - b[0]), f32); cv2.rectangle(m, (int(x - w / 2 - b[0]), int(y - h / 2 - b[1])), (int(x + w / 2 - b[0]), int(y + h / 2 - b[1])), 1, -1); m = cv2.GaussianBlur(m, (0, 0), blur)[..., None] * a; r = np.s_[b[1]:b[3], b[0]:b[2]]; p.C[r] = p.C[r] * (1 - m) + INK * m
    return p
def tint(p, box, col, a=1.): r = np.s_[max(int(box[1]), 0):min(int(box[3]), HT), max(int(box[0]), 0):min(int(box[2]), W)]; p.C[r] = p.C[r] * (1 - a) + np.asarray(col, f32) * GRAIN[r] * a; return p
def clip(p, mask_pts, draw):
    """draw(p) is seen only inside an outline"""
    keep = p.C.copy(); m = np.zeros((HT, W), np.uint8); cv2.fillPoly(m, [np.int32(np.asarray(mask_pts, float) * 8)], 255, cv2.LINE_AA, 3); m = (m / 255.).astype(f32)[..., None]; draw(p); p.C = (keep * (1 - m) + p.C * m).astype(f32); return p
def grow(k): k = float(np.clip(k, 0, 1)); return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2 if k < 1 else 1.  # a thing that pops up: a little too far, then it rests
def door(a, b, x, n=0):
    """this page is a door: it swings away from us on its left edge, and we walk through to the next"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    F = 2300.; t = np.radians(x * 101); g = .80 + .20 * float(ease(x)); z = 1 + .16 * x; c = np.array([W / 2, HT / 2]); out = np.broadcast_to(hexa('#3A3420'), (HT, W, 3)).astype(f32).copy(); q = [(W / 2 + (u - .5) * W * g, HT / 2 + (v - .5) * HT * g) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]; out = warp2(b, q, out, .55 + .45 * float(ease(x)))
    X, Z = W * np.cos(t), W * np.sin(t); f = F / (F + Z); e = (X - W / 2) * f + W / 2; h = HT / 2 * f; Q = [(np.array(v) - c) * z + c for v in ((0, 0), (e, HT / 2 - h), (e, HT / 2 + h), (0, HT))]; return warp2(a, Q, out, 1 - .40 * np.sin(t)) if e > 2 else out
def sandal(p, view, x, y, h, sd, L=.27, col=None, z=FLOOR, a=1., k=1.):
    """one leather sandal on the ground, nobody in it; h = where its toe points (0 = to -y), sd +1 = the right one"""
    col = hexa('#C08A55') if col is None else col; c, s = np.cos(np.radians(h)), np.sin(np.radians(h)); K_ = np.array([(-.17, -.02), (-.185, -.28), (-.10, -.47), (.06, -.49), (.185, -.37), (.20, -.15), (.145, .10), (.15, .32), (.08, .47), (-.05, .49), (-.145, .38), (-.15, .14)]); from scipy.interpolate import CubicSpline; q = CubicSpline(np.linspace(0, 1, 13), np.vstack([K_, K_[:1]]), bc_type='periodic')(np.linspace(0, 1, 60)) * [1.15, 1]; T = lambda e, up=0.: view(np.array([(x + (-u * sd * c - v * s) * L, y + (-u * sd * s + v * c) * L, z + up) for u, v in np.asarray(e, float)]))[:, :2]
    lw = max(1.8, view.k * .0078) * k; low = T(q); top = T(q, .028); H = ConvexHull(np.vstack([low, top])); poly(p, np.vstack([low, top])[H.vertices], col * .52, lw, a); poly(p, top, col, lw * .8, a); band = lambda p0, p1, m, n=14: T(bez(p0, p1, m, n=n), .055)
    for e, w in ((band((-.16, .02), (.0, -.27), (-.13, -.16)), .030), (band((.16, .0), (.0, -.27), (.13, -.18)), .030), (band((-.15, .22), (.15, .22), (0, .16)), .026)): p.line(e, w * view.k * 1.5 + lw * 1.2, INK, alpha=a); p.line(e, w * view.k * 1.5 - lw * .4, col * .80, alpha=a)
    return p
def shoe(p, x, y, s=1., a=0., col=None, flip=1):
    """a plain shoe from the side, toe to the left; x, y = under its middle; a in degrees"""
    col = SAGE if col is None else col; c, n = np.cos(np.radians(a)), np.sin(np.radians(a)); T = lambda q: np.array([((u * c - v * n) * flip + x, u * n + v * c + y) for u, v in np.asarray(q, float) * s]); sole = np.vstack([[(-104, -20)], [(96, -20)], bez((96, -20), (108, 0), (92, 0), n=8), bez((-92, 0), (-116, -4), (-104, -20), n=8)]); up = np.vstack([bez((-106, -20), (-112, -56), (-60, -62), n=12), bez((-60, -62), (-26, -72), (-4, -112), n=12), [(20, -120), (84, -118)], bez((84, -118), (104, -70), (98, -20), n=12)]); shaded(p, T(up), col, col * .55, depth=130 * s, line=5 * s ** .5, pitch=8); poly(p, T(sole), WHITE, 5 * s ** .5); [p.line(T([(-44 + i * 17, -66 - i * 13), (-20 + i * 17, -52 - i * 12)]), 6 * s, WHITE) for i in range(3)]; return poly(p, T(ring((52, -117), 34, 0, 360, 30, 8)), INK, 3)
def hand_shape(P, sd='R'):
    """the outline of an open hand, palm to us, fingers up: taken from the figure itself, about 1 high, its middle at 0, 0"""
    if not hasattr(P, 'hshape'):
        A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands'][sd] = (np.array([side(sd) * .32, -.25, .50]), (side(sd) * .7, .3, -1), palm(P, sd, (side(sd) * .02, 0, 1), (0, -1, 0)), 1); A['fingers'] = {q: (3., 5.) for q in 'LR'}; put(P, A); v = View(0, 0, 3600, P.joint(f'finger3-1.{sd}'), (540, 1000)); q = Panel(); q.C[:] = 0; m_ = copy.copy(P.fists); m_.T = P.fists.T[np.sign(P.fists.rest[P.fists.T[:, 0], 0]) == side(sd)]; P.only(q, v, m_); q.press(1, 0, k=v.k); m = (q.C.sum(-1) > 0).astype(np.uint8); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); h = np.ptp(c[:, 1]); P.hshape = (c - (c.max(0) + c.min(0)) / 2) / h
    return P.hshape
def tick(p, xy, r, k=1., col=None): x, y = xy; return p.line([(x - r * .8, y + r * .05), (x - r * .2, y + r * .62), (x + r * .85, y - r * .62)], r * .34, SAGE if col is None else col, k) if k > 0 else p
def ripple(p, c, r, t, col, n=3, a0=0, a1=360, w=8, gap=70, shake=0.): return [p.line(ring(c, e, a0, a1, 60, e) + (shake * np.sin(np.arange(60) * 2.6 + i * 2 + t * 30))[:, None] * unit([1, 1]), w * (1 - e / r) + 1.5, col, alpha=1 - e / r) for i in range(n) for e in [((t * 180 + i * gap * 1.) % r) + 12] if e < r] and p
def posture(P, name):
    """the postures of the prayer by name, worked out once"""
    if not hasattr(P, 'post'): P.post = {}
    if name not in P.post:
        start(P); up = standing(P); up['hands'] = {q: (*h[:3], 1) for q, h in up['hands'].items()}
        if name in ('ground', 'sit'): hem(P, -.02)
        P.post[name] = dict(up=lambda: up, fold=lambda: folded(P), bow=lambda: bowed(P), ground=lambda: on_ground(P), sit=lambda: sitting(P), raise_=lambda: raised(P), cross=lambda: crosslegged(P))[name](); start(P)
    return P.post[name]
LONG = dict(up=1, fold=1, bow=1, raise_=1, ground=0, sit=0, cross=0)
def pman(P, name, view, k, shirt=None, look=0., **kw): return figure(P, f'{name}{look:.0f}', looking(posture(P, name), look) if look else posture(P, name), view, k, shirt, LONG[name], **kw)
def rise_(P, u, a='sit'):
    """from the ground to standing, 0..1: the palms push off, then the knees leave the ground"""
    if not hasattr(P, 'risek'): D = down(P); start(P); P.risek = [(0., None), (.30, D[3][1]), (.52, D[2][1]), (.74, D[1][1]), (1., D[0][1])]
    return flow([(0., posture(P, a))] + P.risek[1:], u)
def flip(a, b, x, n=0):
    """a sheet of a wall calendar goes up and over its wire"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    F = 4200.; t = np.radians(x * 128); y, z = HT * np.cos(t), -HT * np.sin(t); f = F / (F + z); e = (y - HT * .42) * f + HT * .42; dx = W / 2 * f; Y = np.arange(HT, dtype=f32); g = 1 - .34 * (1 - x) * np.exp(-np.maximum(Y - max(e, 0), 0) / 420.); out = b * g[:, None, None]
    if e > 4: out = warp2(a, [(0, 0), (W, 0), (W / 2 + dx, e), (W / 2 - dx, e)], out, 1 - .22 * np.sin(t))
    return wire(out) if n >= 0 else out
_wire = {}
def wire(C):
    """the wire of the calendar: it stays where it is while the sheets go over it"""
    if 'w' not in _wire:
        def draw(q):
            for x in range(54, W, 88): q.disc((x, 58), 15, INK); [q.line(ring((x + o, 24), 17, 20, 340, 26, 46), w, c) for o in (-9, 9) for w, c in ((11, INK), (5, hexa('#C9C2AC')))]
        _wire['w'] = sprite(lambda q: draw(q))
    im, m, o = _wire['w']; x0, y0 = o[0] + 540, o[1] + 1200; h, w = im.shape[:2]; a, b = max(-y0, 0), max(-x0, 0); C = C.copy(); r = np.s_[max(y0, 0):y0 + h, max(x0, 0):min(x0 + w, W)]; e = C[r].shape; C[r] = C[r] * (1 - m[a:a + e[0], b:b + e[1]]) + im[a:a + e[0], b:b + e[1]]; return C.astype(f32)
def clock(p, x, y, r, h, mark=None, col=None):
    """a plain wall clock; h = the time in hours; mark = (from, to): a slice of the hour circle in the second ink"""
    p.disc((x, y), r, INK); p.disc((x, y), r * .92, WHITE); a = lambda q: np.radians(q * 30 - 90)
    if mark: q = np.linspace(a(mark[0]), a(mark[1]), 40); poly(p, np.vstack([[(x, y)], np.stack([x + np.cos(q) * r * .84, y + np.sin(q) * r * .84], 1)]), GOLD if col is None else col, 0)
    [p.line([(x + np.cos(a(i)) * r * (.70 if i % 3 == 0 else .77), y + np.sin(a(i)) * r * (.70 if i % 3 == 0 else .77)), (x + np.cos(a(i)) * r * .84, y + np.sin(a(i)) * r * .84)], r * (.055 if i % 3 == 0 else .03)) for i in range(12)]
    for q, L, w in ((h, .46, .085), (h * 12, .70, .055)): p.line([(x, y), (x + np.cos(a(q)) * r * L, y + np.sin(a(q)) * r * L)], r * w)
    return p.disc((x, y), r * .07, INK)
def phone(p, x, y, s=1., back=False, a=0.):
    """a phone lying down; back = its glass to the ground"""
    c, n = np.cos(np.radians(a)), np.sin(np.radians(a)); T = lambda q: np.array([(u * c - v * n + x, u * n + v * c + y) for u, v in np.asarray(q, float) * s]); poly(p, T(rrect(-76, -150, 76, 150, 22)) + [6, 10], hexa('#3A3420'), 0, .35); poly(p, T(rrect(-76, -150, 76, 150, 22)), hexa('#4B4A55') if back else INK, 6)
    if back: poly(p, T(rrect(-60, -134, 4, -66, 14)), hexa('#33323B'), 4); [p.disc(T([(u, -100)])[0], 13 * s, INK) for u in (-42, -14)]
    else: poly(p, T(rrect(-64, -132, 64, 132, 10)), hexa('#CFE0DE'), 3)
    return T
def hand_only(P, S_, view, sd='R', pad=3, sleeve=True):
    """one hand with its forearm, printed as a cut-out; the wrist's place on the page is given back"""
    def draw(q): start(P); P.ground = None; P.sleeves(0); put(P, S_); f = np.sign(P.fists.rest[P.fists.T[:, 0], 0]) == side(sd); m = copy.copy(P.fists); m.T = P.fists.T[f]; w = P.meshes[1]; c = copy.copy(w); xx_ = w.rest[w.T[:, 0], 0]; c.T = w.T[(np.abs(xx_) > .20) & (np.sign(xx_) == side(sd))]; person(P, q, view, m, *([c] if sleeve else []), outer=6, inner=3.8, feet='', hands=sd)
    s_ = sprite(draw, pad); start(P); return s_
def sleeve_off(p, c, d, w0=190, w1=330, col=WHITE, dot=None, L=1700):
    """a sleeve from the wrist at c along d until it leaves the page: no arm ends in the middle of the paper"""
    c, u = np.asarray(c, float), unit(np.asarray(d, float)); n = np.array([-u[1], u[0]]); dot = col * .62 if dot is None else dot; A, B = bez(c + n * w0 / 2, c + u * L * .5 + n * (w0 * .8 + w1 * .2) * .56, c + u * L + n * w1 / 2, n=30), bez(c - n * w0 / 2, c + u * L * .5 - n * (w0 * .8 + w1 * .2) * .56, c + u * L - n * w1 / 2, n=30); Q = np.vstack([bez(c - n * w0 / 2, c - u * w0 * .16, c + n * w0 / 2, n=14), A, B[::-1]]); poly(p, Q, col, 0); poly(p, Q, col, 0); shaded(p, Q, col, dot, light=(n if n[1] < 0 else -n), depth=w0 * 1.1, line=6); e = c + u * w0 * .26; p.line(bez(e - n * w0 * .5, e - u * w0 * .16, e + n * w0 * .5, n=14), 3.8)
    for q, k in ((.62, .30), (1.25, -.26), (1.9, .22)): m = c + u * w0 * q + n * w0 * k; p.line(bez(m, m + u * w0 * .2 - n * w0 * k * .25, m + u * w0 * .44 - n * w0 * k * .35, n=10), 3.6)
    return p
def cast(p, P, view, sun, col, a=.6, z=FLOOR, box=None):
    """the true shadow of the figure that is put on: every point of it thrown along the light onto the ground. sun = the direction towards the sun, in the figure's own space"""
    if sun[2] <= .02 or a <= 0: return p
    q = Panel.__new__(Panel); q.C = p.C; q.flush()
    for m in P.meshes: v = P.shape(m); h = np.maximum(v[:, 2] - z, 0)[:, None]; g = v - np.asarray(sun) * h / sun[2]; g[:, 2] = z; q.mesh(view, g, m.T, THING, shade=np.full(len(v), .8))
    m = (q.I > 0).astype(np.uint8) * 255
    if box is not None: k = np.zeros_like(m); cv2.fillPoly(k, [np.int32(np.asarray(box) * SS)], 255); m = cv2.min(m, k)
    return p.stamp(m, col, alpha=a)
def sweep(a, b, x, n=0, c=(540, 1330)):
    """a shadow goes round the page once, like the hand of a clock; the next page lies behind it"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    if not hasattr(sweep, 'A'): yy, xx = np.mgrid[0:HT, 0:W].astype(f32); sweep.A = ((np.degrees(np.arctan2(-(xx - c[0]), yy - c[1])) + 360) % 360).astype(f32)  # 0 below, clockwise
    e = x * 392. - 26; A = sweep.A; m = np.clip((e - A) / .35, 0, 1)[..., None]; s = np.where(A > e, np.clip(1 - (A - e) / 26., 0, 1), 0); s = np.where((A > e) & (A < e + 26), .30 + .34 * s, 0)[..., None] * min(x * 12, 1) * min((1 - x) * 12, 1); return ((a * (1 - m) + b * m) * (1 - s) + hexa('#2E2412') * s).astype(f32)
def mix(c1, c2, k): return (np.asarray(c1, f32) * (1 - k) + np.asarray(c2, f32) * k).astype(f32)
def ramp(x, stops):
    """a colour between stops [(value, colour)]"""
    v = [s[0] for s in stops]; C = np.array([hexa(s[1]) if isinstance(s[1], str) else s[1] for s in stops]); return np.array([np.interp(x, v, C[:, i]) for i in range(3)], f32)
def wash_sky(p, y0, y1, top, low, box=(0, 1080)):
    """a sky printed from one colour into another"""
    k = np.linspace(0, 1, max(y1 - y0, 1), dtype=f32)[:, None, None] ** 1.5; r = np.s_[y0:y1, box[0]:box[1]]; p.C[r] = (np.asarray(top, f32) * (1 - k) + np.asarray(low, f32) * k) * GRAIN[r]; return p
def outline_of(P, name, S, view, k, smooth=7, **kw):
    """the outline of a person as one closed line, the point under the person at 0, 0"""
    if not hasattr(P, 'outl'): P.outl = {}
    if name not in P.outl:
        im, m, o = figure(P, 'o' + name, S, view, k, WHITE, **kw); m = cv2.copyMakeBorder((m[..., 0] > .5).astype(np.uint8), 12, 12, 12, 12, cv2.BORDER_CONSTANT); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float) - 12 + np.array(o); n = smooth; P.outl[name] = np.stack([np.convolve(np.r_[c[-n:, i], c[:, i], c[:n, i]], np.ones(2 * n + 1) / (2 * n + 1), 'same')[n:-n] for i in (0, 1)], 1)
    return P.outl[name]
def turned(q, a, at=(0, 0), s=1.): c, n = np.cos(np.radians(a)) * s, np.sin(np.radians(a)) * s; q = np.asarray(q, float); return np.stack([q[:, 0] * c - q[:, 1] * n + at[0], q[:, 0] * n + q[:, 1] * c + at[1]], 1)
def date(p, x, y, a, L=92, fresh=True, al=1.):
    """one date, seen from above: a fresh one is smooth and shines, a dry one is dark and wrinkled"""
    if al <= .02: return p
    s = L / 100 * (.6 + .4 * al); c, d = (hexa('#C9802F'), hexa('#8A4A14')) if fresh else (hexa('#7A3E22'), hexa('#3E1D10')); u = np.linspace(0, 2 * np.pi, 40, endpoint=False); q = np.stack([50 * np.cos(u), (27 if fresh else 23) * np.sin(u) * (1 + .08 * np.cos(u)) + (0 if fresh else 1.6 * np.sin(u * 7))], 1); poly(p, turned(q, a, (x + 5, y + 8), s), INK, 0, .25 * al); shaded(p, turned(q, a, (x, y), s), c, d, light=(-.5, -1), depth=54 * s, pitch=7, line=4.5, alpha=al); poly(p, turned(np.stack([-50 + 9 * np.cos(u), 9 * np.sin(u)], 1), a, (x, y), s), hexa('#E3C48A'), 3, al)
    if fresh: p.line(turned(bez((-26, -13), (0, -19), (24, -13), n=12), a, (x, y), s), 6 * s, hexa('#F6D9A0'), alpha=al)
    else: [p.line(turned(bez((-34, o), (0, o * 1.7), (36, o * .8), n=12), a, (x, y), s), 3.2 * s + .6, INK, alpha=al * .8) for o in (-9, -1, 8)]
    return p
def stone(p, x, y, a, L=64):
    """the stone of a date"""
    u = np.linspace(0, 2 * np.pi, 40, endpoint=False); q = np.stack([50 * np.cos(u), 14 * np.sin(u)], 1); s = L / 100; poly(p, turned(q, a, (x + 4, y + 6), s), INK, 0, .25); shaded(p, turned(q, a, (x, y), s), hexa('#B98A5A'), hexa('#6B4524'), light=(0, -1), depth=26, pitch=7, line=4.5); return p.line(turned([(-38, 0), (38, 0)], a, (x, y), s), 4)
def round_under(p, x, y, rx, ry, a=.30, blur=16):
    """the soft shadow of a round thing"""
    b = _box(np.array([[x - rx, y - ry], [x + rx, y + ry]]), blur * 3)
    if b: m = np.zeros((b[3] - b[1], b[2] - b[0]), f32); cv2.ellipse(m, (int(x - b[0]), int(y - b[1])), (int(rx), max(int(ry), 1)), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), blur)[..., None] * a; r = np.s_[b[1]:b[3], b[0]:b[2]]; p.C[r] = p.C[r] * (1 - m) + INK * m
    return p
def dish(p, x, y, r, col=WHITE, rim=None, el=1.):
    """a round plate or bowl from above; el < 1: seen at a slant"""
    round_under(p, x + r * .06, y + r * .10 * el, r * 1.0, r * 1.0 * el, .32, r * .07); q = lambda f, dy=0.: ring((x, y + dy), r * f, 0, 360, 90, r * f * el); poly(p, q(1.), col, 6); shaded(p, q(.80, r * .02), col * .97, col * .70, light=(.6, .8), depth=r * 1.5, most=.42, line=4); rim is not None and p.line(q(.90), r * .045, rim); return p
def moon(p, x, y, r, age, line=4, a=1.):
    """the moon as it looks north of the equator, age in days: it grows from the right, it wanes from the left"""
    f = 2 * np.pi * age / 29.53; c = np.cos(f); th = np.linspace(-np.pi / 2, np.pi / 2, 30); s = 1 if age < 14.77 else -1; p.disc((x, y), r, hexa('#3B3F4E'), alpha=a); q = np.vstack([np.stack([x + s * np.cos(th) * r, y + np.sin(th) * r], 1), np.stack([x + s * c * np.cos(th[::-1]) * r, y + np.sin(th[::-1]) * r], 1)]); poly(p, q, hexa('#F7E6AE'), 0, a); return p.line(ring((x, y), r), line, alpha=a)
def turn_sprite(sp, a, s=1.):
    """a cut-out, turned about its point"""
    im, m, o = sp; h, w = im.shape[:2]; c, n = np.cos(np.radians(a)) * s, np.sin(np.radians(a)) * s; R = np.array([[c, -n], [n, c]]); q = np.array([(o[0], o[1]), (o[0] + w, o[1]), (o[0] + w, o[1] + h), (o[0], o[1] + h)], float) @ R.T; x0, y0 = np.floor(q.min(0)); x1, y1 = np.ceil(q.max(0)); M_ = np.float32(np.c_[R, R @ np.array(o, float) - [x0, y0]]); sz = (int(x1 - x0) + 1, int(y1 - y0) + 1); g = lambda v: cv2.warpAffine(np.ascontiguousarray(v), M_, sz, flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR); return g(im), g(m[..., 0])[..., None], (int(x0), int(y0))
def rubber(txt, col, size=120, a=-12., w=None):
    """the print of a rubber stamp, a little worn"""
    L = txt.split('|')
    def draw(p): g = max(font('Overpass.ttf', size * 2, 900).getlength(l) / 2 for l in L) / 2 + size * .42; h = len(L) * size * .98 / 2 + size * .30; q = rrect(540 - g, 1200 - h, 540 + g, 1200 + h, 22); p.line(np.vstack([q, q[:1]]), 13, col); q = rrect(540 - g + 20, 1200 - h + 20, 540 + g - 20, 1200 + h - 20, 12); p.line(np.vstack([q, q[:1]]), 5, col); [p.text(l, (540, 1200 + (i - (len(L) - 1) / 2) * size * .98 + size * .06), size, col, 900, anchor='mm') for i, l in enumerate(L)]
    im, m, o = sprite(draw); n = K._fine[:im.shape[0], :im.shape[1], None] if K._fine.ndim == 2 else 1; k = np.clip(1.25 - .9 * np.clip(n - .52, 0, 1) * 2, .35, 1).astype(f32); return turn_sprite((im * k, m * k, o), a)
def coin(p, x, y, r, a=1., el=1., gold=True): c1, c2 = (GOLD, hexa('#F8D98A')) if gold else (hexa('#BFC3C6'), hexa('#E9ECEC')); q = lambda f: ring((x, y), r * f, 0, 360, 50, r * f * el); poly(p, q(1.), c1, max(r * .10, 3), a); poly(p, q(.68), c2, max(r * .06, 2.4), a); return p
def note(p, x, y, w=250, h=118, a=0., al=1., col=None):
    """a banknote of no country"""
    col = hexa('#A9C78B') if col is None else col; T = lambda q: turned(q, a, (x, y)); poly(p, T([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]) + [5, 7], INK, 0, .22 * al); poly(p, T([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]), col, 5, al); q = T([(-w * .44, -h * .38), (w * .44, -h * .38), (w * .44, h * .38), (-w * .44, h * .38)]); p.line(np.vstack([q, q[:1]]), 3, col * .55, alpha=al); poly(p, T(ring((0, 0), h * .26)), hexa('#DDE8C6'), 3.4, al); [poly(p, T(ring((s * w * .33, 0), h * .10)), hexa('#DDE8C6'), 3, al) for s in (-1, 1)]; return p
def ingot(p, x, y, w, h, txt=None, gold=True, size=56, al=1.):
    """a bar of gold or silver, standing at x, y"""
    c, d = (hexa('#F2B53C'), hexa('#A8701A')) if gold else (hexa('#D3D6D6'), hexa('#7E8488')); t = h * .42; F = [(x - w / 2, y), (x + w / 2, y), (x + w * .43, y - h), (x - w * .43, y - h)]; T = [(x - w * .43, y - h), (x + w * .43, y - h), (x + w * .37, y - h - t), (x - w * .37, y - h - t)]; poly(p, T, mix(c, WHITE, .45), 5, al); shaded(p, F, c, d, light=(-.5, -.8), depth=w * .8, line=5.5, alpha=al); txt and p.text(txt, (x, y - h * .46), size, INK, 900, anchor='mm', alpha=al); return p
class Rida(Dress):
    """a sheet laid over the back and both arms: ring by ring as wide as what is under it, and it falls in again below the elbows; open in front"""
    def __init__(s, P, part, low=.70, keep=.945, nz=40, na=96):
        super().__init__(P, part, 0, low, 0, nz, na); s.keep = keep; th = np.tile(np.linspace(0, 2 * np.pi, na, endpoint=False), nz); u = np.repeat(np.linspace(0, 1, nz), na); front = np.abs((th - 1.5 * np.pi + .10 - .16 * u + np.pi) % (2 * np.pi) - np.pi); s.field = (np.interp(u, [0, .06, .18, .60, .74], [1.2, .80, .60, .10, -.2]) - front).astype(f32); s.alt = 255
    def drape(s, v, floor):
        z1, z0 = v[:, 2].max() - .012, floor + s.low; c = (v[:, :2].max(0) + v[:, :2].min(0)) / 2; zs = np.linspace(z1, z0, s.nz); th = np.linspace(0, 2 * np.pi, s.na, endpoint=False); D = np.stack([np.cos(th), np.sin(th)], 1); R = np.zeros((s.nz, s.na)); h = (z1 - z0) / (s.nz - 1); prev = None
        for k, z in enumerate(zs):
            q = v[np.abs(v[:, 2] - z) < max(h, .02), :2] - c; r = np.full(s.na, .03)
            if len(q) > 12: e = ConvexHull(q).equations; d = D @ e[:, :2].T; r = np.maximum(np.where(d > 1e-6, -e[:, 2] / np.maximum(d, 1e-6), 9).min(1), .02)
            R[k] = prev = r if prev is None else np.maximum(r, prev * s.keep)
        R = ndimage.maximum_filter(R, (3, 1), mode='nearest'); R = ndimage.gaussian_filter(R, (1.1, 1.6), mode=('nearest', 'wrap')); u = np.linspace(0, 1, s.nz)[:, None]; R = R + .012 + .007 * u * np.sin(th * 6 + 1.)[None]; tip = (u ** 2) * (.050 * np.cos(th - .5) + .007 * np.sin(th * 4))[None]; return np.concatenate([np.concatenate([c + D * R[k][:, None], (z + tip[k])[:, None]], 1) for k, z in enumerate(zs)])
class Pilgrim(Body):
    """a man in the two white sheets, unsewn: one round the hips down to the shins, one over the back and both shoulders, open on the chest. Head and feet bare"""
    def __init__(s):
        super().__init__(); s.sleeves(1); w = s.meshes[1]; q = w.rest; w.part, w.alt = HAND, 255; w.field = np.maximum(s.past(q) + .06, .02 - q[:, 2]).astype(f32); s.f0 = w.field.copy(); s.torso = w; s.legsm = s.meshes[2]; s.izar = Dress(s, WET, low=.235, flare=.035); s.rida = Rida(s, MAT2); s.over = np.where((s.past(q) < .05) & (q[:, 2] < .652) & (q[:, 2] > .0))[0]; s.meshes = [s.meshes[0], s.torso, s.rida, s.izar, s.arms, s.shins]; s.wear()
    def wear(s): FILL[WET], DOT[WET], FILL[MAT2], DOT[MAT2] = hexa('#FBF7EA'), hexa('#A8A28C'), WHITE, hexa('#A8A28C'); return s
    def shape(s, m):
        if m is s.izar: v = super().shape(s.legsm); return m.drape(v[::3], FLOOR)
        if m is s.rida: v = super().shape(s.torso)[s.over]; return m.drape(v, FLOOR)
        return super().shape(m)
def pilgrim(P, name, S, view, k, dot=None, extra=None):
    """a man in two sheets as a cut-out, like figure()"""
    key = (id(P), name, view, round(k, 3), 'ihram')
    if key not in _people:
        while len(_people) > 70: del _people[next(iter(_people))]
        def draw(q):
            start(P); keep = {a: (FILL[a], DOT[a]) for a in (WET, MAT2)}; P.wear(); put(P, S() if callable(S) else S); v = View(*view, k, (0, 0, FLOOR), (540, 1200)); person(P, q, v, outer=float(np.clip(k * .0088, 2.4, 5.4)), inner=float(np.clip(k * .0058, 1.6, 3.6)), marks=False); extra and extra(q, v)
            for a, c in keep.items(): FILL[a], DOT[a] = c
        _people[key] = sprite(draw); start(P)
    return _people[key]
_pil = []
def ihram():
    if not _pil: _pil.append(Pilgrim())
    return _pil[0]
