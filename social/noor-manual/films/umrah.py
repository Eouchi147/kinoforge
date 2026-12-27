"""how-umrah: one large folded map, three fields by three. Every step is a field; the dashed route that begins with a mother runs on over the folds, and the page follows them to the right, down, left, up.
Second ink: turquoise. The surprise: the first field comes back at the end, and the seven lines of the route are now a river of people, with water shining in the middle. Hagar is never drawn and nothing stands for her: only the route on the map and an empty water skin."""
from more import *
inks(second='#1F7F86', paper='#F4EDDB', mat='#2C8A8C', matline='#14545A'); TURN = 1.1; S = Script('how-umrah', 15, hold={0: .5, 1: .6, 2: 1.3, 5: .4, 6: .9, 7: 1.4, 13: 1.8, 14: 2.2}); BODY = Body; Z = FLOOR
SAND, ROCK, ROCKD, ROCKL, PLUM, CLAY = (hexa(c) for c in ('#EAD8AC', '#D2A978', '#A06E43', '#EBCB9C', '#7D5A86', '#B4603C')); MARBLE, MARBLED = hexa('#EDE9DC'), hexa('#B9B29C'); BLACK, BLACKD = hexa('#2B2A28'), hexa('#0D0C0B'); LAND = hexa('#F1E6C8'); CROWD = [WHITE, WHITE, hexa('#E9E2D0'), hexa('#8FB7B4'), hexa('#B79ABD'), hexa('#D9A56A'), hexa('#7F93AE')]
GRID = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0)]
def pan(a, b, x, n=0):
    """the eye goes to the neighbouring field of the same map; the fold between them passes by, one side in the light, the other in the shade"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    c0 = GRID[n - 1] if n > 0 else (0, -1); dx, dy = GRID[n][0] - c0[0], GRID[n][1] - c0[1]; out = np.empty((HT, W, 3), f32); k = float(np.sin(np.pi * x)) ** .5
    if dx: d = int(round(x * W)); L, R = (a, b) if dx > 0 else (b, a); m = W - d if dx > 0 else d; out[:, :m] = L[:, W - m:]; out[:, m:] = R[:, :W - m]; u = np.arange(W, dtype=f32) - m; ax = 0
    else: d = int(round(x * HT)); L, R = (a, b) if dy > 0 else (b, a); m = HT - d if dy > 0 else d; out[:m] = L[HT - m:]; out[m:] = R[:HT - m]; u = np.arange(HT, dtype=f32) - m; ax = 1
    g = np.where(u < 0, 1 - .20 * k * np.exp(u / 46.) - .05 * k * np.exp(u / 300.), 1 + .05 * k * np.exp(-u / 60.) - .03 * k * np.exp(-u / 400.)); g[np.abs(u) < 1.6] *= 1 - .22 * k; return np.clip(out * (g[None, :, None] if ax == 0 else g[:, None, None]), 0, 255).astype(f32)
MOVE = pan
def land(p, i):
    """the paper of the map: faint lines of height that run on from field to field, none of them under the words"""
    c, r = GRID[i]; y, x = np.mgrid[0:HT, 0:W].astype(f32); X, Y = x / W + c, y / W + r * HT / W; f = np.zeros_like(X); rg = np.random.default_rng(21)
    for _ in range(9): a, w, ph = rg.uniform(0, 6.28), rg.uniform(1.6, 6.2), rg.uniform(0, 6.28); f += np.sin((np.cos(a) * X + np.sin(a) * Y) * w + ph) / w ** .7
    f *= 3.1; gy, gx = np.gradient(f); g = np.hypot(gx, gy) + 1e-5; d = np.abs(f - np.round(f)) / g; big = np.round(f) % 4 == 0; al = np.clip(np.where(big, 1.9, 1.2) - d, 0, 1) * np.clip((y - 650) / 120, 0, 1) * np.where(big, .30, .20); p.C = (p.C * (1 - al[..., None]) + SAGE * al[..., None]).astype(f32); e = np.minimum(np.minimum(x, W - x), np.minimum(y, HT - y)); p.C = (p.C * (1 - .05 * np.exp(-e / 26.))[..., None] * (1.012 if (c + r) % 2 else .994)).astype(f32); return p
def field(p, i, more=None, key=''): return once(p, f'land{i}{key}', lambda q: (land(q, i), more and more(q)))
DASH = np.array([(-.5, 0), (-.46, -.13), (-.36, -.18), (.36, -.18), (.46, -.13), (.5, 0), (.46, .13), (.36, .18), (-.36, .18), (-.46, .13)])  # one dash of a route on a map
def trail(p, pts, k=1., L=38, col=None, step=60, a=1.):
    """the route on the map, in dashes along a line on the page, as far as k (never footprints: she and the words of God share these pages)"""
    P_ = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; at = lambda t: np.array([np.interp(t, d, P_[:, j]) for j in (0, 1)]); col = SAGE if col is None else col
    for t in np.arange(step * .4, d[-1], step):
        al = float(np.clip((k * (d[-1] + 90) - t) / 40, 0, 1)) * a
        if al > .02: u = unit(at(min(t + 6, d[-1])) - at(max(t - 6, 0))); n = np.array([-u[1], u[0]]); poly(p, at(t) + DASH[:, :1] * L * u + DASH[:, 1:] * L * n, col, 0, al)
    return p
def prints(p, view, at, col, a=1., L=.42, z=FLOOR, line=0):
    """the same dashes lying on the ground between the hills: at = [(x, y, heading, side)] of track(); all of them in one line"""
    for i, (x, y, h, sd) in enumerate(at):
        r = np.radians(h); u = np.array([np.sin(r), -np.cos(r)]); n = np.array([-u[1], u[0]]); al = a[i] if np.ndim(a) else a
        if al > .01: poly(p, on(view, np.array([x, y]) + DASH[:, :1] * L * u + DASH[:, 1:] * L * .8 * n, z), col, line, al)
    return p
curve = lambda *P_: np.vstack([bez(P_[i], P_[i + 1], P_[i + 2], n=30) for i in range(0, len(P_) - 2, 2)])
# ---- the two hills and the valley between them
VH = View(0, 42, 105, (0, 0, 0), (540, 1230)); LY = [3.24 - i * 1.08 for i in range(7)]
def hill(q, cx, seed):
    """a bare hill folded out of paper: flat faces, each with its own light"""
    rg = np.random.default_rng(seed); n = 9; v = VH; A = np.linspace(0, 2 * np.pi, n, endpoint=False) + .2; ringz = lambda r, z, j: np.stack([cx + np.cos(A + rg.uniform(-.14, .14, n)) * 2.05 * r * rg.uniform(1 - j, 1 + j, n), np.sin(A) * 3.75 * r * rg.uniform(1 - j, 1 + j, n) + .10 * z, z * rg.uniform(1 - j, 1 + j, n)], 1); R = [ringz(1.06, 0, .05), ringz(.82, 1.6, .10), ringz(.52, 3.3, .10), ringz(.22, 4.5, .06)]; R[0][:, 2] = 0; top = np.array([cx + .1, .3, 4.95]); F = []
    for a, b in zip(R, R[1:]):
        for i in range(n): j = (i + 1) % n; F += [(a[i], a[j], b[j]), (a[i], b[j], b[i])] if (i + seed) % 2 else [(a[i], a[j], b[i]), (a[j], b[j], b[i])]
    F += [(R[-1][i], R[-1][(i + 1) % n], top) for i in range(n)]; G = []
    for f in F:
        f = np.array(f); m = np.cross(f[1] - f[0], f[2] - f[0]); m = m / np.linalg.norm(m); m = m if m @ (f.mean(0) - [cx, 0, 1.5]) > 0 else -m
        if m @ v.f < .02: G.append((float(f.mean(0) @ v.f), f, float(np.clip(m @ unit((-.62, -.30, .72)), 0, 1))))
    G.sort(key=lambda g: -g[0]); [poly(q, v(f)[:, :2], INK, 7) for _, f, _ in G]
    for _, f, s in G: c = mix(ROCKD, ROCK, s / .5) if s < .5 else mix(ROCK, ROCKL, (s - .5) / .5); shaded(q, v(f)[:, :2], c, ROCKD, light=(-1, -.5), depth=150, most=.42 * (1 - s), line=2.6)
    return q
_hills = {}
def hills_on(p):
    if 'a' not in _hills: _hills['a'] = sprite(lambda q: hill(q, -4.35, 3)), sprite(lambda q: hill(q, 4.35, 8))
    [put_down(p, h, 540, 1200) for h in _hills['a']]; return p
def valley(q, col=SAND): poly(q, on(VH, ring((0, 0), 7.4, 0, 360, 90, 5.0), 0), col, 0, .85); rg = np.random.default_rng(6); [q.disc((x, y), r, ROCKD, alpha=.55) for x, y, r in rg.uniform((300, 960, 2), (790, 1540, 4.2), (46, 3))]
def lane(i, x=3.05): s = 1 if i % 2 == 0 else -1; return [(-s * x, LY[i]), (s * x, LY[i])]
def pool(p, t, g, shine=0.):
    """the water that came out of the ground"""
    if g <= .01: return p
    a = np.linspace(0, 2 * np.pi, 80, endpoint=False); r = (1 + .06 * np.sin(a * 3 + 1) + .04 * np.sin(a * 5)) * g; O = lambda k: on(VH, np.stack([np.cos(a) * r * 1.62 * k, np.sin(a) * r * 1.35 * k - .1], 1), 0); poly(p, O(1.10), hexa('#C9A56C'), 0, .8); poly(p, O(1.), BLUE, 6)
    for j in range(3): k = (t * .36 + j / 3) % 1; q = O(.12 + .80 * k); p.line(np.vstack([q, q[:1]]), 5, WHITE, alpha=.9 * np.sin(np.pi * k))
    c = O(1.).mean(0); g > .5 and splash(p, c, t, 46 * g, 7); [p.line(bez((x - 30 * z, y + 3), (x, y - 5), (x + 30 * z, y + 3), n=8), 7, c2) for i, (dx, dy) in enumerate(((-98, -14), (86, 26), (-34, 48), (52, -44), (-70, 22), (112, -10))) for z in [shine * max(np.sin(t * 2.1 + i * 1.9), 0) ** 2] if z > .08 for x, y, c2 in [(c[0] + dx, c[1] + dy, WHITE if i % 2 else hexa('#FFE9A8'))]]; return p
def pawn(p, x, y, h, col, lw=2.6, head=INK, a=1.): w = h * .21; poly(p, [(x - w, y), (x + w, y), (x + w * .92, y - h * .52), (x + w * .45, y - h * .68), (x - w * .45, y - h * .68), (x - w * .92, y - h * .52)], col, lw, a); p.disc((x, y - h * .82), h * .155 + lw * .5, INK, alpha=a); head is not INK and p.disc((x, y - h * .82), h * .155 - lw * .4, head, alpha=a); return p
def skin(p, x, y, s=1.):
    """an empty water skin: flat, its mouth open"""
    T = lambda q: turned(np.asarray(q, float) * s, -4, (x, y)); b = np.vstack([bez((-150, 6), (-158, -62), (-84, -62), n=14), bez((-84, -62), (-20, -40), (34, -50), n=10), bez((34, -50), (74, -58), (98, -40), n=8), [(136, -44), (142, -14)], bez((100, -12), (84, 16), (40, 20), n=8), bez((40, 20), (-30, 34), (-96, 28), n=12), bez((-96, 28), (-140, 30), (-150, 6), n=8)]); under(p, x, y + 26 * s, 250 * s, 20 * s, .32, 10); shaded(p, T(b), hexa('#A9683A'), hexa('#5E3416'), light=(-.4, -1), depth=90 * s, line=6.5); poly(p, T(ring((139, -29), 9, 0, 360, 24, 16)), INK, 4); [p.line(T(bez(a, b_, c, n=12)), 4, hexa('#5E3416')) for a, b_, c in (((-120, -30), (-60, -8), (6, -26)), ((-100, 6), (-40, 14), (30, -2)), ((40, -38), (60, -20), (50, 6)))]; p.line(T(bez((102, -42), (110, -28), (104, -12), n=8)), 11 * s, INK); p.line(T(bez((102, -42), (110, -28), (104, -12), n=8)), 5 * s, hexa('#D9BE86')); p.line(T(bez((104, -44), (40, -128), (-96, -60), n=24)), 10 * s, INK); p.line(T(bez((104, -44), (40, -128), (-96, -60), n=24)), 4.5 * s, hexa('#D9BE86')); return T([(142, -20)])[0]
def bird(p, x, y, s, f, d=1):
    """a small bird in the air, seen a little from above: one wing on each side of it; f = its wings, -1 to 1"""
    T = lambda q: np.asarray(q, float) * [d * s, s] + [x, y]; w = lambda k, c, L: poly(p, T(np.vstack([bez((22, k * 6), (24, k * L * .62), (-34, k * L), n=12), bez((-34, k * L), (-16, k * L * .50), (-20, k * 7), n=12)])), c, 3.6); w(-1, hexa('#5D7F86'), 74 + 16 * f); poly(p, T(np.vstack([bez((50, 0), (34, -13), (0, -11), n=10), bez((0, -11), (-34, -7), (-74, -15), n=8), [(-60, 0)], bez((-74, 13), (-34, 8), (0, 11), n=8), bez((0, 11), (34, 13), (50, 0), n=8)])), WHITE, 3.6); w(1, SAGE, 66 - 18 * f); p.disc(T([(35, -3)])[0], 3 * s, INK); return p
def ran(p, t, P):
    """seven dashed lines of the route between two bare hills; an empty water skin; then water"""
    a1, a2 = S.u(1), S.u(2); d = S.u(3) - .35 - TURN / 2; w = take_words(S, 2); T7 = a1 - .15; at = min((t + .42) / (T7 + .42), 1) * 7; m = int(min(at + 1e-6, 7)); W0 = a2 + .15; g = grow(cl(t, W0, W0 + 1.0)) if t > W0 else 0
    def base(q): valley(q); [prints(q, VH, track(lane(i), .74, 0), SAGE, 1, .42, 0) for i in range(m)]
    field(p, 0, base, m); m < 7 and [prints(p, VH, tr, SAGE, [cl(at - m, j / len(tr) * .92, j / len(tr) * .92 + .10) for j in range(len(tr))], .42, 0) for tr in [track(lane(m), .74, 0)]]; pool(p, t, g)
    wk = soft(t, w[5] - .1, w[5] + .9) if len(w) > 6 else 0
    if wk > 0:
        for i in range(7):
            s = 1 if i % 2 == 0 else -1
            for j in range(3): u = ((t * .16 + j / 3 + i * .13) % 1); x, y = s * (-3 + 6 * u), LY[i]; q = on(VH, [(x, y)], 0)[0]; (abs(x) > 1.8 or abs(y) > 1.6) and pawn(p, q[0], q[1] + 4, 58, CROWD[(i * 3 + j) % 7], 3, INK if (i + j) % 3 else hexa('#C9B0A0'), wk)
    hills_on(p); mo = skin(p, 250, 1660, 1.25); f = cl(t, a1 + .5, a1 + 1.4); 0 < f < 1 and drop(p, (mo[0] + 8, mo[1] + 18 + 60 * f * f), 11 + 3 * min(f * 3, 1), BLUE, 3.5); s_ = cl(t, a1 + 1.35, a1 + 1.6) * (1 - soft(t, a1 + 2.2, a1 + 3.6)); s_ > 0 and poly(p, ring((mo[0] + 8, mo[1] + 90), 34 * min(s_ * 2, 1), 0, 360, 40, 11), hexa('#B0874A'), 0, s_)
    if g > 0: b = cl(t, W0 + .4, W0 + 1.); an = -1.2 + (t - W0) * 1.15; bx, by = 540 + 330 * np.cos(an), 800 + 62 * np.sin(an); b > 0 and bird(p, bx, by - 200 * (1 - b), 1.15, np.sin(t * 15) * .8 + .25, 1 if np.sin(an) < 0 else -1)
    trail(p, curve((640, 1480), (760, 1640), (900, 1720), (980, 1770), (1090, 1780)), soft(t, d - 1.3, d)); S.words(p, t, 236, size=128 if t < a1 - .1 else 104, bottom=650)
# ---- the border
MK = np.array([560., 1600.]); geo = lambda lon, lat: MK + [(lon - 39.83) * .93 * 230, -(lat - 21.42) * 230]
BORDER = [geo(*q) for q in ((39.54, 24.41), (39.14, 22.70), (39.87, 20.54), (40.43, 21.63), (40.42, 21.93))]; COAST = [geo(*q) for q in ((36.9, 25.3), (37.3, 24.9), (38.05, 24.1), (38.6, 23.4), (38.97, 22.8), (39.05, 22.2), (39.15, 21.5), (39.35, 20.95), (39.68, 20.5), (40.22, 20.15), (40.5, 19.8))]
def plane(p, x, y, a, s=1.):
    """an aeroplane from above, its nose along a (degrees, 0 = right)"""
    T = lambda q: turned(np.asarray(q, float) * s, a, (x, y)); wing = lambda k: [(22, 0), (-30, k * 96), (-52, k * 96), (-18, 0)]; tail_ = lambda k: [(-66, 0), (-92, k * 36), (-106, k * 36), (-92, 0)]; [poly(p, T(np.array(f(k)) + [0, 0]) + [10 * s, 22 * s], ROCKD, 0, .35) for k in (-1, 1) for f in (wing, tail_)]; [poly(p, T(f(k)), hexa('#DDE8E6'), 5) for k in (-1, 1) for f in (wing, tail_)]; poly(p, T(np.vstack([bez((96, 0), (88, -17), (52, -17), n=10), bez((52, -17), (-70, -15), (-104, 0), n=12), bez((-104, 0), (-70, 15), (52, 17), n=12), bez((52, 17), (88, 17), (96, 0), n=10)])), WHITE, 5); return poly(p, T(ring((76, 0), 7, 0, 360, 20, 9)), SAGE, 2.5)
def belly(p, x, y, r, sw=0.): T = lambda q: turned(np.asarray(q, float) * r, sw, (x, y - r * .5)); p.disc((x, y), r, INK); p.disc((x, y), r * .91, GOLD); p.disc(T([(0, 1.02)])[0], r * .13, INK); poly(p, T(np.vstack([bez((-.10, -.08), (-.36, .0), (-.36, .42), n=10), bez((-.36, .42), (-.38, .72), (-.54, .86), n=8), bez((.54, .86), (.38, .72), (.36, .42), n=8), bez((.36, .42), (.36, .0), (.10, -.08), n=10)])), INK, 0); return p.disc(T([(0, -.10)])[0], r * .11, INK)
def sheets(p, x, y, s=1.):
    """two white sheets, folded, one on the other"""
    under(p, x, y + 4, 220 * s, 14, .3, 9)
    for i in (0, 1): yy = y - 56 * s * i; q = np.vstack([bez((x - 112 * s, yy), (x - 128 * s, yy - 27 * s), (x - 108 * s, yy - 54 * s), n=10), [(x + 104 * s, yy - 54 * s), (x + 112 * s, yy)]]); shaded(p, q, WHITE, hexa('#A8A28C'), light=(-.4, -1), depth=90 * s, line=5.5); [p.line([(x - 104 * s, yy - k * s), (x + 108 * s, yy - k * s)], 3.4) for k in (18, 36)]
    return p
def border(p, t, P):
    """the true border far around Makkah, from above; a plane comes near, and a bell says: now"""
    d = S.u(4) - .35 - TURN / 2; w = take_words(S, 3)
    def base(q): poly(q, [(-20, 640), (-20, HT + 20), *COAST[::-1]], hexa('#B9DAD8'), 0); q.line(np.array(COAST), 6, SAGE); [q.line(np.array(COAST) - [k, 0], 3, SAGE, alpha=.5 - k * .008) for k in (16, 32, 48)]; poly(q, BORDER, hexa('#F7E3AE'), 0, .85); house(q, MK, 46)
    field(p, 1, base); k = soft(t, .0, 1.3); B = np.array(BORDER + BORDER[:1]); [p.disc(np.array([np.interp(z, np.r_[0, np.cumsum(np.linalg.norm(np.diff(B, axis=0), axis=1))], B[:, j]) for j in (0, 1)]), 8.5, SAGE) for L_ in [np.linalg.norm(np.diff(B, axis=0), axis=1).sum()] for z in np.arange(0, L_ * k, 27)]; [(p.disc(b, 17, INK), p.disc(b, 11, GOLD)) for i, b in enumerate(BORDER) if k * 5 > i]
    C = bez((-60, 1800), (150, 1330), MK, n=80); tb = 1.35; u = .80 * soft(t, -1.2, tb) + .085 * soft(t, tb + .6, d + .5); i = u * 79; at = lambda z: np.array([np.interp(z, np.arange(80), C[:, j]) for j in (0, 1)]); e = at(i); v = at(min(i + 1, 79)) - at(max(i - 1, 0)); pt = at(.80 * 79) ; p.line(C, 8, INK, max(u - .12, 0), dash=(20, 16))
    k2 = soft(t, tb - .35, tb + .25); c0 = np.array([800., 1010.]); c = pt + (c0 - pt) * k2; r = 176 * k2
    if k2 > .03: n = unit(c0 - pt); m = np.array([-n[1], n[0]]); [p.line([pt + m * 30 * s, c + m * r * s * .98], 5, RED) for s in (-1, 1)]; p.disc(c, r + 7, RED); p.disc(c, r, WHITE); k2 > .5 and clip(p, ring(c, r - 1), lambda q: (sheets(q, c[0] + 26 * k2, c[1] + 112 * k2, .92 * k2), drop(q, (c[0] - 62 * k2, c[1] - 62 * k2), 58 * k2, BLUE, 6), tick(q, (c[0] + 66 * k2, c[1] - 58 * k2), 44 * k2, soft(t, w[-3], w[-3] + .4), GOLD)))
    p.line(ring(pt, 30), 6, RED, k2); plane(p, *e, np.degrees(np.arctan2(v[1], v[0])), .80); g = grow(cl(t, tb - .75, tb - .4)); g > 0 and belly(p, 236, 1240, 62 * g, 16 * np.sin(t * 19) * (1 - soft(t, tb + .3, tb + 1.0))); g > .5 and [p.line(ring((236, 1240), 62 + 20 * j, -50 if s > 0 else 130, 50 if s > 0 else 230, 20), 6, INK, alpha=.9 * (1 - soft(t, tb + .3, tb + .9))) for j in (1, 2) for s in (-1, 1)]
    trail(p, curve((860, 1200), (900, 1420), (980, 1560), (1010, 1700), (1010, 1960)), soft(t, d - 1.0, d)); S.words(p, t, 236, n=1, src='changes', bottom=650)
# ---- the clothes
def rail(q): q.line([(70, 742), (944, 742)], 22, INK); q.line([(70, 742), (944, 742)], 13, WOOD); [(q.disc((x, 742), 17, INK), q.disc((x, 742), 10, GOLD)) for x in (70, 944)]
def hung(q):
    """two white sheets over the rail, and a long dress with its headscarf on a hanger"""
    for x0, x1, y1, dy in ((104, 292, 1440, 24), (306, 484, 1560, -18)):
        L_ = np.vstack([[(x0, 736)], bez((x0, 736), (x0 - 7, 1100), (x0 + 6, y1), n=16), bez((x0 + 6, y1), ((x0 + x1) / 2, y1 + dy), (x1 - 4, y1 - 14), n=16), bez((x1 - 4, y1 - 14), (x1 + 8, 1100), (x1, 736), n=16)]); under(q, (x0 + x1) / 2 + 12, 1100, x1 - x0 - 20, 640, .16, 16); shaded(q, L_, WHITE, hexa('#A8A28C'), light=(-1, -.2), depth=260, line=7); [q.line(bez((x0 + f * (x1 - x0), 752), (x0 + f * (x1 - x0) + 8, 1100), (x0 + f * (x1 - x0) + 2, y1 - 40 - 200 * f), n=16), 4, hexa('#8E8875')) for f in (.24, .52, .78)]; poly(q, [(x0 - 1, 728), (x1 + 1, 728), (x1 + 1, 752), (x0 - 1, 752)], WHITE, 6); q.line([(x0 + 4, y1 - 30), (x1 - 4, y1 - 44)], 3, hexa('#8E8875'))
    c = 726; q.line(np.vstack([ring((c, 742), 20, 180, 400, 20), [(c, 776), (c, 800)]]), 8); body = np.vstack([bez((c - 34, 806), (c - 70, 812), (c - 104, 842), n=8), bez((c - 104, 842), (c - 168, 1000), (c - 196, 1150), n=10), [(c - 138, 1168)], bez((c - 138, 1168), (c - 110, 1070), (c - 84, 1000), n=8), bez((c - 84, 1000), (c - 96, 1300), (c - 150, 1640), n=14), bez((c - 150, 1640), (c, 1676), (c + 150, 1640), n=16), bez((c + 150, 1640), (c + 96, 1300), (c + 84, 1000), n=14), bez((c + 84, 1000), (c + 110, 1070), (c + 138, 1168), n=8), [(c + 196, 1150)], bez((c + 196, 1150), (c + 168, 1000), (c + 104, 842), n=10), bez((c + 104, 842), (c + 70, 812), (c + 34, 806), n=8), bez((c + 34, 806), (c, 836), (c - 34, 806), n=10)]); under(q, c + 12, 1250, 210, 760, .16, 18); shaded(q, body, PLUM, hexa('#46304E'), light=(-1, -.3), depth=300, line=7); [q.line(bez((c + x, 1100), (c + x * 1.25, 1360), (c + x * 1.7, 1610), n=14), 4.5, hexa('#46304E')) for x in (-46, -6, 38)]; [q.line(bez((c + s * 190, 1132), (c + s * 166, 1146), (c + s * 142, 1150), n=6), 4, hexa('#46304E')) for s in (-1, 1)]
    sc = np.vstack([bez((c - 60, 808), (c - 6, 786), (c + 58, 806), n=12), bez((c + 58, 806), (c + 96, 920), (c + 70, 1130), n=14), [(c + 10, 1150)], bez((c + 10, 1150), (c + 20, 960), (c - 4, 872), n=12), bez((c - 4, 872), (c - 30, 950), (c - 26, 1040), n=10), [(c - 84, 1030)], bez((c - 84, 1030), (c - 92, 900), (c - 60, 808), n=12)]); shaded(q, sc, hexa('#E3CFA9'), hexa('#A98A55'), light=(-1, -.2), depth=130, line=6.5); [q.line(bez((c + 34, 830), (c + 60, 950), (c + 44, 1120), n=12), 4, hexa('#A98A55')) for _ in (0,)]
def clothes(p, t, P):
    """on the rail: his two sheets, her own dress; then the two of them in these clothes, and between them the sign of the house"""
    a5, a6 = S.u(5), S.u(6); d = S.u(7) - .35 - TURN / 2; k = soft(t, a5 - .15, a5 + .85); sis = sister('#7D5A86', '#E3CFA9', '#46304E'); man = ihram(); a = S.u(4)
    def base(q): trail(q, curve((1010, -40), (1010, 800), (1010, 1500), (1010, 1880), (560, 1860), (260, 1850), (-20, 1780)))
    field(p, 2, base); keep = p.C.copy()
    if k < 1: once(p, 'hung', lambda q: (setattr(q, 'C', keep.copy()), rail(q), hung(q))); L0 = p.C
    if k > 0:
        p.C = keep.copy(); h1, h2 = pilgrim(man, 'front', posture(man, 'up'), (4, 4), 480), figure(sis, 'front', posture(sis, 'up'), (-4, 4), 456); round_under(p, 292, 1742, 130, 15, .28, 12); round_under(p, 730, 1742, 150, 15, .28, 12); put_down(p, h1, 292, 1740); put_down(p, h2, 730, 1740); g = grow(cl(t, a5 + .9, a5 + 1.4)); g > .02 and house(p, (511, 860), 54 * g); g > .9 and [p.line([(511 + s * 70, 866), (511 + s * (70 + 66 * soft(t, a5 + 1.4, a5 + 2.0)), 884)], 7, GOLD, dash=(16, 10)) for s in (-1, 1)]
        if k < 1: y = 700 + 1200 * k; m = np.clip((np.arange(HT) - y) / 3 + .5, 0, 1)[:, None, None]; p.C = (p.C * (1 - m) + L0 * m).astype(f32); p.line([(48, y), (968, y)], 5, SAGE, alpha=min(k * 8, 1) * min((1 - k) * 8, 1))
    s_ = t >= a6 - .1; S.words(p, t, 236, src='no turban' if t < a5 - .1 else None if not s_ else 'words of the pilgrim', bottom=650)
# ---- until the end
def scissors(p, x, y, s=1., a=0., op=16, col=None):
    """scissors, the points down; x, y = the screw"""
    col = LIGHTGREY if col is None else col
    for k in (-1, 1): T = lambda q: turned(np.asarray(q, float) * [k * s, s], a + k * op, (x, y)); poly(p, T(np.vstack([[(-11, -40)], bez((-13, 0), (-13, 90), (2, 196), n=10), bez((2, 196), (15, 90), (13, 0), n=8), [(11, -40)]])), col, 5.5); p.line(T(bez((0, -30), (-6, -80), (-24, -110), n=8)), 24 * s, INK); p.line(T(bez((0, -30), (-6, -80), (-24, -110), n=8)), 14 * s, CLAY); e = ring((-44, -154), 38, 0, 360, 40, 52); e = T(np.vstack([e, e[:1]])); p.line(e, 25 * s, INK); p.line(e, 14 * s, CLAY)
    p.disc((x, y), 11 * s, INK); return p.disc((x, y), 6 * s, GOLD)
def perfume(p, x, y, s=1.): T = lambda q: np.asarray(q, float) * s + [x, y]; g = T(rrect(-104, -230, 104, 0, 30)); round_under(p, x, y + 4, 110 * s, 12, .3, 9); poly(p, g, hexa('#DDEBE8'), 0); poly(p, T(rrect(-88, -150, 88, -16, 22)), hexa('#EDBE62'), 0); shaded(p, g, None or hexa('#DDEBE8'), SAGE, light=(-1, -.3), depth=300, line=7, alpha=0) if False else p.line(np.vstack([g, g[:1]]), 7); p.line(T([(-88, -150), (88, -150)]), 4); poly(p, T([(-34, -268), (34, -268), (34, -230), (-34, -230)]), GOLD, 6); poly(p, T(ring((0, -314), 48, 0, 360, 40, 46)), hexa('#DDEBE8'), 6.5); p.line(T(ring((-8, -318), 26, 170, 260, 14)), 6, WHITE); return p.line(T([(-72, -196), (-72, -60)]), 9, WHITE)
def pillow(p, x, y, w, h, col, dot, a=0.): e = 14; q = np.vstack([bez((-w / 2, -h), (0, -h + 18), (w / 2, -h), n=14), bez((w / 2, -h), (w / 2 - e, -h / 2), (w / 2, 0), n=10), bez((w / 2, 0), (0, -12), (-w / 2, 0), n=14), bez((-w / 2, 0), (-w / 2 + e, -h / 2), (-w / 2, -h), n=10)]); shaded(p, turned(q, a, (x, y)), col, dot, light=(-.6, -1), depth=w * .9, line=7); [p.line(turned([c, c * np.array([.72, .72]) + [0, -h * .14]], a, (x, y)), 4, dot) for c in np.array([(-w / 2 + 8, -h + 8), (w / 2 - 8, -h + 8), (-w / 2 + 8, -8), (w / 2 - 8, -8)], float)]; return p
def shelf(p, t, P):
    """three things on one shelf, and one strip of paper across all three until the end"""
    d = S.u(8) - .35 - TURN / 2; w = take_words(S, 7); ys = 1420
    def base(q): under(q, 516, ys + 60, 860, 40, .26, 16); [poly(q, [(x - 14, ys + 40), (x + 14, ys + 40), (x + 14, ys + 130), (x - 60 * (1 if x > 500 else -1) * 0 - 14, ys + 130)], WOODD, 5) for x in (170, 862)]; poly(q, [(66, ys), (966, ys), (966, ys + 42), (66, ys + 42)], WOOD, 7); q.line([(80, ys + 22), (952, ys + 22)], 3, WOODD); perfume(q, 208, ys, 1.12); q.disc((478, 962), 15, INK); q.disc((478, 962), 9, LIGHTGREY); scissors(q, 520, 1140, 1.05, 0, 13); pillow(q, 726, ys - 2, 210, 250, hexa('#8FB7B4'), SAGE, -3); pillow(q, 872, ys - 2, 190, 236, hexa('#D9A8A0'), CLAY, 4); trail(q, curve((1100, 1780), (900, 1790), (640, 1740), (300, 1690), (36, 1760), (36, 1860), (36, 1980)))
    field(p, 3, base); st = [w[3] - .15, w[5] - .15, w[7] - .15] if len(w) > 7 else [.8, 1.6, 2.4]; k = np.interp(t, [st[0], st[0] + .45, st[1], st[1] + .45, st[2], st[2] + .6], [0, .34, .34, .60, .60, 1.]); k = float(k); A, B = np.array([44., 1330.]), np.array([988., 1196.]); E = A + (B - A) * k
    if k > .005:
        u = unit(B - A); n = np.array([-u[1], u[0]]) * 44; q = [A - n, E - n, E + n, A + n]; poly(p, np.array(q) + [8, 14], INK, 0, .20); poly(p, q, GOLD, 0); L_ = np.linalg.norm(E - A); clip(p, q, lambda r: [poly(r, [A + u * z - n, A + u * (z + 34) - n, A + u * (z - 26) + n, A + u * (z - 60) + n], INK, 0) for z in np.arange(-20, L_ + 80, 88)]); p.line(np.vstack([q, q[:1]]), 6)
        if k < 1: c = E + u * 26; p.disc(c, 58, INK); p.disc(c, 51, GOLD); p.disc(c, 30, INK); p.disc(c, 23, PAPER)
    S.words(p, t, 236, src='2:196', bottom=650)
# ---- seven times round
HX, HY = 5.52, 6.43; VK = View(33, 52, 23.5, (0, 3.4, 0), (516, 1120)); LAP = lambda n, th: (np.cos(th) * (10.7 + .70 * n), 4.4 + np.sin(th) * (14.3 + .70 * n)); TH0 = np.radians(-60)
def kaaba(q, v):
    """the house in its true proportions: 11 by 12.9 metres, 13.1 high; black cover, the band of gold in the upper third, the door in the long wall, high above the ground, the black stone in the corner next to it"""
    with coloured(THING, BLACK, BLACKD), coloured(THING2, GOLD, hexa('#A66F16')), coloured(MAT2, MARBLE, MARBLED), coloured(MAT, hexa('#3B3A37'), BLACKD): q.box(v, (0, 0, .3), (2 * HX + 1.0, 2 * HY + 1.0, .6), MAT2); q.box(v, (0, 0, 6.85), (2 * HX, 2 * HY, 12.5), THING, MAT); q.box(v, (0, 0, 9.35), (2 * HX + .16, 2 * HY + .16, .95), THING2); q.box(v, (HX, -HY + 3.1, 3.75), (.26, 1.9, 3.1), THING2); q.press(4, 2.4, k=v.k)
    e = v(np.array([[HX + .05, -HY - .05, 1.35]]))[0][:2]; q.disc(e, 11, INK); q.disc(e, 8.5, LIGHTGREY); q.disc(e, 4.6, BLACKD); return q
_k = {}
def low_wall(q, v): a = np.linspace(0, np.pi, 40); o = np.stack([np.cos(a) * 5.9, HY + 2.6 + np.sin(a) * 6.9, 0 * a], 1); up = o + [0, 0, 1.3]; i_ = np.stack([np.cos(a) * 4.7, HY + 2.6 + np.sin(a) * 5.7, 0 * a + 1.3], 1); poly(q, v(np.vstack([o, i_[::-1] - [0, 0, 1.3]]))[:, :2], MARBLED, 3.5); poly(q, v(np.vstack([o, up[::-1]]))[:, :2], hexa('#D8D2BF'), 3.5); poly(q, v(np.vstack([up, i_[::-1]]))[:, :2], MARBLE, 3.5)
SV = (180, 15); SK = 186
def circling(p, t, P):
    """from above: the start in the corner of the black stone, seven rings against the clock, the house always on the left"""
    v = VK; a9 = S.u(9); d = S.u(10) - .35 - TURN / 2; g_ = lambda x, y: v(np.array([[x, y, 0.]]))[0][:2]; w = take_words(S, 9); man = ihram(); T0, T1 = a9 + .1, d - 1.1; lap = 7 * cl(t, T0, T1)
    def base(q): poly(q, v(np.array([[*LAP(9.6, z), 0] for z in np.linspace(0, 2 * np.pi, 120)]))[:, :2], MARBLE, 0); [q.line(v(np.array([[*LAP(n, z), 0] for z in np.linspace(0, 2 * np.pi, 120)]))[:, :2], 2.4, MARBLED, alpha=.8) for n in (-1.2, 1.1, 3.4, 5.7, 8)]; trail(q, curve((36, -40), (36, 700), (36, 1200), (36, 1420), (170, 1480), (330, 1510), (g_(*LAP(10.2, TH0))[0] - 40, g_(*LAP(10.2, TH0))[1] + 34)))
    field(p, 4, base); ln = np.array([g_(HX + .5, -HY - .5), g_(*LAP(9.2, TH0))]); p.line(ln, 13, INK, soft(t, .5, 1.1)); p.line(ln, 7, GOLD, soft(t, .5, 1.1))
    if 'h' not in _k: _k['h'] = sprite(lambda q: kaaba(q, v)); _k['w'] = sprite(lambda q: low_wall(q, v))
    if lap > 0: th = np.linspace(0, lap, max(int(lap * 70), 2)); Q = v(np.stack([*LAP(th * .97, TH0 + th * 2 * np.pi), 0 * th], 1))[:, :2]; p.line(Q, 9.5, INK); p.line(Q, 5.5, GOLD)
    put_down(p, _k['w'], 540, 1200); rg = np.random.default_rng(12); L = []
    for i in range(84): n, a0, sp = rg.uniform(-.6, 9.4), rg.uniform(0, 6.283), rg.uniform(.30, .42); a = a0 + sp * t; x, y = LAP(n, a); q = v(np.array([[x, y, 0.]]))[0]; L.append((q[2], q[:2], CROWD[i % 7], INK if i % 7 < 3 else CROWD[(i * 3) % 7], 27))
    if lap > 0 or t > 1.0: q = v(np.array([[*LAP(lap * .97, TH0 + lap * 2 * np.pi), 0.]]))[0]; L.append((q[2], q[:2], GOLD, INK, 48))
    mid = float(v(np.zeros((1, 3)))[0][2]); L.sort(key=lambda e: -e[0]); [pawn(p, *e[1], e[4], e[2], 2.2, e[3]) for e in L if e[0] > mid]; put_down(p, _k['h'], 540, 1200); [pawn(p, *e[1], e[4], e[2], 2.2 if e[4] < 40 else 3.4, e[3]) for e in L if e[0] <= mid]
    r = soft(t, 1.0, 1.4) * (1 - soft(t, a9 - .1, a9 + .3)); c = g_(HX, -HY); [p.line(ring(c, 34 + 26 * ((t * .9 + j / 2) % 1), 0, 360, 50), 8, RED, alpha=r * (1 - (t * .9 + j / 2) % 1)) for j in (0, 1)] if r > 0 else 0
    f = soft(t, a9 - .2, a9 + .2); s8 = 1 - f; s8 > 0 and (drop(p, (196, 1690), 74 * grow(cl(t, .1, .5)) + .1, BLUE, 6), tick(p, (330, 1690), 58, soft(t, .5, .9), GOLD)) and 0
    if f > 0:
        C = p.C.copy()
        for i in range(7): x, y = (118 + 126 * i, 1626) if i < 4 else (118 + 63 + 126 * (i - 4), 1748); z = cl(lap, i, i + 1); p.disc((x, y), 55, INK); p.disc((x, y), 48, PAPER if z < 1 else GOLD); 0 < z < 1 and p.line(ring((x, y), 37, 180, 180 - 360 * z, 40), 13, GOLD); p.text(str(i + 1), (x, y + 4), 62, INK, 900, anchor='mm', alpha=1 if z > 0 else .45)
        p.C = (C * (1 - f) + p.C * f).astype(f32)
    b = soft(t, a9 + .2, a9 + .7) if True else 0
    if b > .02:
        c = np.array([800., 1650.]); R = 184 * b; p.disc(c, R + 7, INK); p.disc(c, R, MARBLE)
        def inside(q):
            yb = 1690; poly(q, [(600, 1400), (694, 1400), (694, yb), (600, yb + 60)], BLACK, 5); poly(q, [(600, yb + 60), (694, yb), (712, yb + 8), (712, yb + 26), (600, yb + 98)], WHITE, 4); [q.line([(712 + 60 * z_ * (1 + j), yb + 20 + 170 * z_), (712 + 60 * z_ * (1 + j) + 1, yb + 20 + 170 * z_)], 1) for j in () for z_ in ()]; [q.line([(640, y), (1000, y)], 3, MARBLED) for y in [1700 + ((t * .55 + j / 3) % 1) ** 1.4 * 140 for j in range(3)]]; ph = round(((t * .85) % 1) * 12) % 12 / 12; round_under(q, 832, 1802, 62, 9, .3, 8); put_down(q, pilgrim(man, f'walk{ph:.3f}', walk(man, ph, .22), SV, SK), 832, 1800)
        clip(p, ring(c, R, 0, 360, 120), inside); p.line(ring(c, R + 1, 0, 360, 120), 9, INK); ka = soft(t, w[-3] - .2, w[-3] + .3); arc(p, np.array([(772, 1606), (710, 1606)]) if ka > 0 else np.zeros((2, 2)), GOLD, 17, ka, 40) if ka > .3 else 0
    trail(p, curve((560, 1868), (720, 1890), (900, 1880), (1000, 1880), (1100, 1880)), soft(t, d - .8, d + .1)); S.words(p, t, 236, n=2, src='he pointed' if t < a9 - .1 else 'seven rounds', bottom=650)
# ---- two cycles, and water
pr = lambda X, Y, Z_=0.: np.array([640 + (X - 1.4) * 900 / (Y + 4.5), 1280 + (2.2 - Z_) * 900 / (Y + 4.5)])
def station(p, t, P):
    """behind the small case of gold and glass, facing the house: two cycles; then a cup of the water"""
    d = S.u(11) - .35 - TURN / 2; man = ihram(); w = take_words(S, 10); X0, X1, YH = -7.2, 5.66, 13.2
    def base(q):
        poly(q, [(-10, pr(0, 24)[1]), (W + 10, pr(0, 24)[1]), (W + 10, 1846), (-10, 1846)], MARBLE, 0); [q.line([(-10, pr(0, y)[1]), (W + 10, pr(0, y)[1])], 3, MARBLED) for y in (18, 13, 9, 6, 3.6, 1.8, .4, -.7)]; [q.line([pr(x, 24), pr(x, -.92)], 3, MARBLED) for x in np.arange(-24, 26, 2.)]; q.line([(-10, 1846), (W + 10, 1846)], 5, MARBLED)
        A = lambda x0, x1, z0, z1, y=YH: [pr(x0, y, z0), pr(x1, y, z0), pr(x1, y, z1), pr(x0, y, z1)]; poly(q, A(X0 - .5, X1 + .5, 0, .6), WHITE, 4); shaded(q, A(X0, X1, .6, 13.1), BLACK, BLACKD, light=(-1, -.4), depth=700, line=6); poly(q, A(X0, X1, 8.9, 9.85), GOLD, 4); [q.line([pr(X0, YH, z), pr(X1, YH, z)], 3, hexa('#A66F16')) for z in (9.08, 9.67)]; poly(q, A(X0 + 2.0, X0 + 3.9, 2.2, 5.3), GOLD, 4.5); q.line([pr(X0 + 2.95, YH, 2.2), pr(X0 + 2.95, YH, 5.3)], 4, hexa('#A66F16')); [q.line([pr(X0 + x, YH, .8), pr(X0 + x, YH, 13.)], 2.6, hexa('#4A4844')) for x in (1.3, 5.3, 7.2, 9.1, 11.)]; e = pr(X0 + .12, YH, 1.35); q.disc(e, 12, INK); q.disc(e, 9.5, LIGHTGREY); q.disc(e, 5, BLACKD)
        c = lambda x, z: pr(x, 2.2, z); round_under(q, *c(.0, 0), 74, 9, .3, 8); poly(q, [c(-.44, 0), c(.44, 0), c(.44, .62), c(-.44, .62)], hexa('#4C5350'), 6); poly(q, [c(-.36, .62), c(.36, .62), c(.36, 2.15), c(-.36, 2.15)], hexa('#CFE6E6'), 6, .92); [q.line([c(x, .66), c(x, 2.12)], 8, GOLD) for x in (-.33, -.12, .12, .33)]; [poly(q, [c(-.42, z), c(.42, z), c(.42, z + .12), c(-.42, z + .12)], GOLD, 5) for z in (.60, 2.10)]; poly(q, np.vstack([bez(c(-.38, 2.22), c(-.40, 2.62), c(0, 2.86), n=14), bez(c(0, 2.86), c(.40, 2.62), c(.38, 2.22), n=14)]), GOLD, 6); q.line([c(0, 2.86), c(0, 3.05)], 7); q.disc(c(0, 3.07), 8, INK); q.disc(c(0, 3.07), 4.5, GOLD)
        m = [pr(-.42, -.36), pr(.42, -.36), pr(.42, 1.06), pr(-.42, 1.06)]; poly(q, m, FILL[MAT], 6); i_ = [pr(-.34, -.28), pr(.34, -.28), pr(.34, .98), pr(-.34, .98)]; q.line(np.vstack([i_, i_[:1]]), 4, GOLD); trail(q, curve((-20, 1880), (120, 1890), (240, 1870), (300, 1860), (330, 1830)), step=58)
        poly(q, [(866, 1594), (W + 10, 1594), (W + 10, 1630), (866, 1630)], LIGHTGREY, 6); poly(q, [(850, 1588), (890, 1588), (886, 1660), (854, 1660)], LIGHTGREY, 6)
    clip(p, [(0, 690), (W, 690), (W, HT), (0, HT)], lambda q: field(q, 5, base)) if False else field(p, 5, base); f = pr(0, 0); round_under(p, *f, 70, 10, .28, 8); put_down(p, pilgrim(man, 'behind', posture(man, 'fold'), (197, 14), 200), *f); k = cl(t, w[3] - .1 if len(w) > 5 else 1., d * .52)
    for i in (0, 1): g = grow(cl(t, .1 + i * .15, .5 + i * .15)); g > .02 and goldwheel(p, 640 + 168 * i, 1500, 70 * g, float(ease(cl(k, i * .5, i * .5 + .5))), t * .8)
    a = max(w[-4] - .3 if len(w) > 6 else d * .5, d * .40); q = cl(t, a, a + .25); lv = .84 * cl(t, a + .2, d - .1); cup(p, 870, 1836, .72, lv); q > 0 and t < d + .1 and stream(p, (870, 1662), (870, 1826 - 140 * lv), 20, t, q); trail(p, curve((430, 1880), (600, 1896), (760, 1890), (960, 1892), (1100, 1880)), soft(t, d - .7, d + .1), step=58); S.words(p, t, 236, n=3, src='1691', bottom=650)
# ---- seven walks
def walks(p, t, P):
    """the same two hills in their long hall: there is one, back is two; the seventh ends on the far hill"""
    a = S.u(12); d = S.u(13) - .35 - TURN / 2; w = take_words(S, 11); t1, t2 = (w[4] - .25, w[7] - .1) if len(w) > 9 else (1.4, 2.6); T_ = [(t1, max(t2 - .1, t1 + .5)), (t2, t2 + .8)]; r = (a + .05 - t2 - .85) / 4; T_ += [(t2 + .85 + i * r, t2 + .85 + (i + 1) * r) for i in range(4)] + [(a + .12, min(a + 1.15, d - .6))]
    def base(q):
        poly(q, [(-10, 1000), (W + 10, 1000), (W + 10, 1500), (-10, 1500)], MARBLE, 0); poly(q, [(-10, 716), (W + 10, 716), (W + 10, 1000), (-10, 1000)], hexa('#D8E6E2'), 0); poly(q, [(-10, 700), (W + 10, 700), (W + 10, 734), (-10, 734)], WHITE, 6)
        for i in range(9): x = -30 + i * 142; A = np.vstack([[(x + 18, 1000)], bez((x + 18, 850), (x + 20, 786), (x + 71, 768), n=12), bez((x + 71, 768), (x + 122, 786), (x + 124, 850), n=12), [(x + 124, 1000)]]); poly(q, A, WHITE, 5); poly(q, (A - [x + 71, 1000]) * [.80, .88] + [x + 71, 1000], hexa('#B8D3CF'), 3.5); q.line([(x + 71, 734), (x + 71, 752)], 4); q.disc((x + 71, 756), 9, INK); q.disc((x + 71, 756), 5.5, GOLD)
        q.line([(-10, 1000), (W + 10, 1000)], 5); q.line([(-10, 1500), (W + 10, 1500)], 6); trail(q, curve((-20, 1880), (60, 1860), (40, 1720), (30, 1640), (36, 1500)), step=58)
    field(p, 6, base); hd = None
    for i, (b, e) in enumerate(T_):
        s = 1 if i % 2 == 0 else -1; k = soft(t, b, e); y = on(VH, [(0, LY[i])], 0)[0][1]; x0, x1 = 540 - s * 214, 540 + s * 232; col = SAGE if s > 0 else hexa('#D08A1E'); p.line([(x0, y), (x1, y)], 4, MARBLED); al = 1 - soft(t, b - .15, b + .1); al > 0 and [pawn(p, 540 + s * (-250 + 500 * ((t * .12 + j / 3 + i * .17) % 1)), y + 8, 50, CROWD[(i * 3 + j) % 7], 2.8, INK if (i + j) % 3 else hexa('#C9B0A0'), al) for j in range(3)]
        if k > 0: p.line([(x0, y), (x1, y)], 16, col, k, head=44 if k > .15 else 0); p.disc((x0, y), 34, INK); p.disc((x0, y), 28, col, str(i + 1), PAPER, 50)
        if b <= t: hd = (x0 + (x1 + s * 60 - x0) * k, y)
    hills_on(p); hd = hd or (150 + 120 * soft(t, 0, t1), on(VH, [(0, LY[0])], 0)[0][1]); pawn(p, hd[0], hd[1] + 10, 84, GOLD, 4); e = soft(t, T_[6][1] - .1, T_[6][1] + .3)
    if e > 0: m = np.array([880, 1130]); p.disc(m, 66 * grow(e), INK); p.disc(m, 58 * grow(e), GOLD); tick(p, m, 36, e, INK)
    p.text('Safa', (84, 1512), 62, INK, 900); p.text('الصفا', (240, 1506), 52, SAGE, 700, True, 'la'); p.text('Marwah', (948, 1512), 62, INK, 900, anchor='ra'); p.text('المروة', (690, 1506), 52, SAGE, 700, True, 'ra'); trail(p, curve((1000, 860), (1012, 740), (1010, 400), (1010, 100), (1010, -60)), soft(t, d - .8, d + .1)); S.words(p, t, 236, n=4, src='2:158' if t < a - .1 else '1691', bottom=650)
# ---- the hair
def head(name, K=1080):
    """a man's head from behind, in his two sheets: his hair short, or shaved"""
    P = ihram(); P.__dict__.setdefault('hd', {})
    if name not in P.hd:
        def dr(q):
            start(P); P.wear(); put(P, posture(P, 'up')); v = View(180, 5, K, (0, 0, Z + 1.60), (540, 1200))
            with coloured(HAIR, mix(SKIN, hexa('#8A7A5E'), .26), hexa('#8A7A5E')) if name == 'shaved' else coloured(HAIR, INK, INK): person(P, q, v, outer=6.4, inner=4, marks=False)
        P.hd[name] = sprite(dr); start(P)
    return P.hd[name]
def braid(q, x0, x1, y, h, cut):
    """the end of a long braid, lying on the paper"""
    H1, H2, H3 = hexa('#5A3A22'), hexa('#2C1A0D'), hexa('#8A6038'); n = 9; L = (x1 - x0) / n; under(q, (x0 + x1) / 2, y + 34, x1 - x0, 40, .28, 12)
    for i in range(n + 1): x = x0 + i * L; s = 1 if i % 2 else -1; c = np.array([x, y + s * h * .17]); e = np.vstack([bez((-L * 1.0, s * -h * .30), (-L * .2, s * h * .56), (L * 1.0, s * h * .20), n=14), bez((L * 1.0, s * h * .20), (L * .5, s * -h * .44), (-L * 1.0, s * -h * .30), n=14)]); shaded(q, e + c, H1, H2, light=(-.2, -1), depth=h * .8, pitch=8, line=5.5); [q.line(np.stack([np.linspace(-L * .62, L * .62, 10), s * h * (.12 + o) * np.sin(np.linspace(.3, 2.6, 10)) - s * h * .06], 1) + c, 3, H3) for o in (-.02, .14)]
    return q
def hair(p, t, P):
    """above, two heads from behind: shaved, or shortened. Below, the end of a braid, and one fingertip as its measure"""
    d = S.u(14) - .35 - TURN / 2; w = take_words(S, 13); t1, t2, t3 = (w[1] - .1, w[3] - .1, w[6] - .3) if len(w) > 8 else (.6, 1.3, 2.3); A, B = (48, 696, 964, 1236), (48, 1262, 964, 1844); xe, cut = 706, 592
    def base(q): trail(q, curve((1012, 1980), (1012, 1400), (1012, 900), (1012, 400), (1012, -60)))
    def men(q):
        tint(q, A, hexa('#D5E4DF')); s1, s2 = soft(t, t1, t1 + .8), soft(t, t2, t2 + .8); clip(q, [(48, 690), (506, 690), (506, 1240), (48, 1240)], lambda r: put_down(r, head('short'), 276, 930)); y = 770 + 230 * s1; s1 > 0 and clip(q, [(48, 690), (506, 690), (506, y), (48, y)], lambda r: (tint(r, (48, 690, 506, y), hexa('#D5E4DF')), put_down(r, head('shaved'), 276, 930))); clip(q, [(506, 690), (970, 690), (970, 1240), (506, 1240)], lambda r: put_down(r, head('short'), 738, 930))
        if s2 < 1: r = 1.15 - .15 * s2; c = np.array([738, 905]); u = np.radians(np.linspace(150, 390, 60)); m = np.stack([c[0] + np.cos(u) * 99 * r * (1 + .012 * np.sin(u * 23)), c[1] + np.sin(u) * 142 * r ** .8 * (1 + .012 * np.sin(u * 19))], 1); m = np.vstack([m, bez(m[-1], (c[0] + 60 * r, c[1] + 150 * r), (c[0], c[1] + 146 * r), n=12), bez((c[0], c[1] + 146 * r), (c[0] - 60 * r, c[1] + 150 * r), m[0], n=12)]); poly(q, m, INK, 4, 1 - soft(s2, .85, 1.))
        s2 > 0 and [q.line([(x, y_), (x + 12 * np.cos(i), y_ + 12 * np.sin(i))], 4.5, INK, alpha=min(1, 3 * (1 - k))) for i, (dx, o) in enumerate(np.random.default_rng(3).uniform((-150, 0), (150, .5), (26, 2))) for k in [cl(t, t2 + o, t2 + o + .9)] if 0 < k < 1 for x, y_ in [(738 + dx, 900 + abs(dx) * .4 + 330 * k * k)]]
        [(q.disc((x, 766), 46 * grow(z), INK), q.disc((x, 766), 40 * grow(z), GOLD), tick(q, (x, 766), 25, z, INK)) for x, z in ((452, cl(t, t1 + .8, t1 + 1.1)), (906, cl(t, t2 + .8, t2 + 1.1))) if z > 0]; q.line([(506, 720), (506, 1212)], 4, SAGE, dash=(14, 12))
    def women(q):
        tint(q, B, hexa('#F2E3C6')); y = 1420; g = 46 * soft(t, t3 + 1.1, t3 + 1.5)
        braid(q, 40, 470, y, 150, cut)
        tuft = lambda a, b, o: [shaded(q, np.vstack([bez((a, y - 44 + 10 * (a - 500) / 200), ((a + b) / 2, y - 52), (b, y - (30 if b < 700 else 6)), n=12), bez((b, y + (30 if b < 700 else 6)), ((a + b) / 2, y + 52), (a, y + 44 - 10 * (a - 500) / 200), n=12)]) + [o, 0], hexa('#5A3A22'), hexa('#2C1A0D'), light=(-.2, -1), depth=110, pitch=8, line=5.5), [q.line(np.array([(a + 8, y + j * 11), ((a + b) / 2, y + j * 12), (b - 8, y + j * (7 if b < 700 else 2.5))]) + [o, 0], 3, hexa('#8A6038')) for j in (-2.6, -1, 1, 2.6)]]
        tuft(500, cut, 0); tuft(cut, xe, g); poly(q, rrect(474, y - 50, 516, y + 50, 14), CLAY, 6); [q.line([(x, y - 44), (x, y + 44)], 3, hexa('#6E2F18')) for x in (488, 502)]
        k = soft(t, t3 - .5, t3 + .2); fx = cut + 420 * (1 - k); yf = 1610; f = np.vstack([bez((38, -46), (-12, -40), (0, 0), n=10)[::1], bez((0, 0), (-8, 44), (44, 46), n=10), bez((44, 46), (100, 42), (114, 47), n=8), bez((114, 47), (190, 58), (260, 54), n=10), [(520, 74), (520, -74)], bez((260, -54), (190, -58), (114, -47), n=10), bez((114, -47), (90, -43), (38, -46), n=8)]) + [fx, yf]; under(q, fx + 240, yf + 34, 440, 50, .26, 12); shaded(q, f, SKIN, GOLD, light=(-.3, -1), depth=120, line=6.5); poly(q, np.vstack([ring((40, -2), 30, 90, 270, 16, 27), [(62, -29), (62, 25)]]) + [fx, yf], hexa('#FBE6C6'), 4); [q.line(bez((x, -34), (x + 7, 0), (x, 34), n=10) + [fx, yf], 3.6) for x in (108, 118, 262, 274)]
        k > .95 and [q.line([(x, y + 62), (x, yf - 52)], 6, RED, dash=(14, 10)) for x in (cut, xe)]; k > .95 and dimension(q, (cut, 1518), (xe, 1518), None, RED, 6, k=soft(t, t3 + .2, t3 + .6)); 0.2 < soft(t, t3 + .6, t3 + 1.) and q.line([(cut, y - 78), (cut, y + 62)], 6, RED, soft(t, t3 + .6, t3 + 1.), dash=(14, 10)); under(q, 250, 1716, 330, 40, .2, 12); scissors(q, 270, 1700, .86, -82, 6)
    field(p, 7, base)
    for box, f in ((A, men), (B, women)): q = rrect(*box, 26); clip(p, q, f); p.line(np.vstack([q, q[:1]]), 7)
    S.words(p, t, 236, n=5, src='1985' if t > t3 - .2 else '1727', bottom=650)
# ---- a mother's road
_rv = {}
def river(p, t, P):
    """the first field again: where one mother ran, a river of people, and the water in the middle"""
    def base(q): valley(q); [prints(q, VH, track(lane(i), .74, 0), SAGE, .8, .42, 0) for i in range(7)]; trail(q, curve((1010, 1980), (1010, 1820), (980, 1700), (960, 1620), (930, 1520)))
    field(p, 8, base); pool(p, t, 1., soft(t, .8, 2.)); n = 1500
    if 'r' not in _rv: rg = np.random.default_rng(31); _rv['r'] = rg.integers(0, 7, n), rg.uniform(0, 1, n), rg.normal(0, .25, n), rg.uniform(.10, .16, n), rg.integers(0, 7, n)
    l, u0, j, sp, c = _rv['r']; N = int(n * (.12 + .88 * soft(t, .2, 2.4))); l, u0, j, sp, c = l[:N], u0[:N], j[:N], sp[:N], c[:N]; s = np.where(l % 2 == 0, 1, -1); u = (u0 + sp * t) % 1; x = s * (-3.3 + 6.6 * u); y = np.array(LY)[l] + j; r = np.hypot(x / 1.85, (y + .1) / 1.6); y = np.where(r < 1, -.1 + np.sign(y + .1 + 1e-6) * 1.6 * np.sqrt(np.maximum(1 - (x / 1.85) ** 2, 0)), y); Q = on(VH, np.stack([x, y], 1), 0); x0, y0 = 160, 960; m = np.zeros((560 * SS, 760 * SS), np.uint8); D = lambda R_, sel, col, dy=0: (m.fill(0), [cv2.circle(m, (int((a - x0) * SS * 8), int((b + dy - y0) * SS * 8)), int(R_ * SS * 8), 255, -1, cv2.LINE_AA, 3) for a, b in Q[sel]], p.stamp(m, col, (x0, y0))); o = np.argsort(Q[:, 1]); D(6.6, slice(None), INK, -5); [D(4.6, c == k, CROWD[k], -5) for k in range(7)]; hills_on(p); S.words(p, t, 236, src='3364', bottom=650)
STEPS = S.steps([(0, ran), (3, border), (4, clothes), (7, shelf), (8, circling), (10, station), (11, walks), (13, hair), (14, river)]); BACK, HOME = S.end + .2, 1.9; TOTAL = round(BACK + HOME + 2.1, 2)
