"""Kalima, other windows. Each class is one real thing outside a window; palm(t, cy) gives its shadow round height cy of the sheet (0..1; below 0 = light that falls on it) and where that piece starts.
Everything lives in page coordinates: only wind, water and rain move it, never the camera."""
import numpy as np, cv2, json, sys
wind = lambda t, x=0.: .55 + .45 * np.sin(.9 * t - x) * np.sin(.37 * t + 1 - .4 * x) + .28 * np.sin(1.9 * t - 1.6 * x + .5)
WRAP = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
soft = lambda x: (lambda x: x * x * (3 - 2 * x))(np.clip(x, 0, 1))
UN = np.linspace(0, 1, 9); BLADE = np.vstack([np.stack([UN, np.sin(np.pi * UN ** .8) ** .9], 1), np.stack([UN, -np.sin(np.pi * UN ** .8) ** .9], 1)[-2:0:-1]])  # a leaf like a lance: along, across

class Window:
    UPW, SPAN, TOP = 3400, 7200, -1200  # the sheet is seen a little above its first line too
    def __init__(s, PW, PH, SC, SO): s.PW, s.PH, s.SC, s.SO = PW, PH, SC, SO; s.make()
    def make(s): pass
    def part(s, cy): y0 = int(max(s.TOP, cy - s.UPW) // 6) * 6; return y0, (min(s.PH + 2600 - y0, s.SPAN) + 2 * s.SO) // s.SC, (s.PW + 2 * s.SO) // s.SC
    def cut(s, M, y0, h): i = (y0 - s.TOP) // s.SC; M = M[i:i + h]; return M if len(M) == h else np.pad(M, ((0, h - len(M)), (0, 0)), 'edge')
    def q(s, P, y0): return np.int32(np.round((np.asarray(P) + s.SO - np.array([0, y0])) / s.SC * 16))
    def fill(s, m, P, y0, v=255): cv2.fillPoly(m, [s.q(P, y0)], v, cv2.LINE_AA, 4)
    def dot(s, m, p, r, y0, v=255): cv2.circle(m, tuple(int(x) for x in s.q(p, y0)), int(r / s.SC * 16), v, -1, cv2.LINE_AA, 4)
    def stem(s, m, P, w0, w1, y0, v=255):
        """a branch that gets thinner, as one piece"""
        d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-6; n = np.stack([-d[:, 1], d[:, 0]], 1) * np.linspace(w0, w1, len(P))[:, None]; s.fill(m, np.vstack([P + n, (P - n)[::-1]]), y0, v)

class Olive(Window):
    """One olive tree to the right of the window; its boughs reach in from there, one below the other. Leaves stand in pairs, narrow and stiff, with a few olives."""
    STEP, SEED = 2450, 5
    def make(s):
        r = np.random.default_rng(s.SEED); s.B = []
        for k in range(int(s.PH // s.STEP) + 3):
            b = dict(y=430 + k * s.STEP + r.uniform(-140, 140), a=np.pi + r.uniform(-.16, .06), L=2300 * r.uniform(.94, 1.06), g=r.uniform(.42, .58), ph=r.uniform(0, 6.3), tw=[]); n = 13; sd = 1 if r.random() < .5 else -1
            for i in range(n): u = .10 + .90 * i / (n - 1); sd = -sd; b['tw'].append(dict(u=u, a=sd * r.uniform(.50, .86) * (1 - .55 * (i == n - 1)), L=(860 - 360 * u) * r.uniform(.8, 1.1) * (1 if sd < 0 else .82), g=r.uniform(.25, .5), ph=r.uniform(0, 6.3), far=r.random() < .3, r=r.uniform(-1, 1, (16, 2, 6)), fruit=r.random(16)))
            s.B.append(b)
    def leaf(s, m, p, a, L, wd, bow, y0):
        P = np.stack([BLADE[:, 0] * L, BLADE[:, 1] * wd + bow * L * BLADE[:, 0] ** 2], 1); c, n = np.cos(a), np.sin(a); s.fill(m, p + P @ np.array([[c, n], [-n, c]]), y0)
    def bough(s, b, t):
        N = 40; u = np.linspace(0, 1, N); w = wind(t, b['ph']); a = b['a'] + b['g'] * u ** 1.4 * WRAP(np.pi / 2 - b['a']) * .9; a = a + (.030 * w * np.sin(a) + .020 * np.sin(1.05 * t + b['ph']) * np.cos(a)) * u; d = np.stack([np.cos(a), np.sin(a)], 1) * b['L'] / N; return np.vstack([[0, 0], np.cumsum(d, 0)[:-1]]) + [s.PW + 330, b['y']], a
    def twig(s, P, a, tw, t, ph):
        i = tw['u'] * (len(P) - 1); p0 = np.array([np.interp(i, range(len(P)), P[:, j]) for j in (0, 1)]); a0 = np.interp(i, range(len(P)), a) + tw['a']; n = 14; u = np.linspace(0, 1, n); w = wind(t - .3 * tw['u'], ph + .3 * tw['ph']); aa = a0 + tw['g'] * u * WRAP(np.pi / 2 - a0); aa = aa + (.15 * w * np.sin(aa) + .035 * np.sin(2.1 * t + tw['ph'])) * u; d = np.stack([np.cos(aa), np.sin(aa)], 1) * tw['L'] / n; return np.vstack([p0, p0 + np.cumsum(d, 0)[:-1]]), aa, w
    def dress(s, m, Q, aa, tw, t, w, y0):
        n = max(3, int(tw['L'] / 88))
        for j in range(1, n + 1):
            i = j / n * (len(Q) - 1); p = np.array([np.interp(i, range(len(Q)), Q[:, k]) for k in (0, 1)]); an = np.interp(i, range(len(Q)), aa)
            for e, sd in enumerate((-1, 1) if j < n else (0,)):
                r = tw['r'][j % 16, e]; fl = .10 * np.sin(4.3 * t + 2.7 * r[3] + j) * (.4 + w) ; aL = an + sd * (.72 + .22 * r[0]) + fl + .18 * w * np.sin(an + sd * .7); ro = np.abs(np.cos(1.15 * r[1] + .5 * np.sin(2.3 * t + 3 * r[4]) * (.3 + w) * .6)); s.leaf(m, p, aL, (236 + 34 * r[2]) * (1 - .25 * (j / n) ** 3), 25 * (.30 + .70 * ro), .10 * r[5], y0)
            if tw['fruit'][j % 16] < .16 and j < n - 1: c = p + np.array([8, 62]) + np.array([14 * np.sin(1.6 * t + j) * (.3 + w), 0]); cv2.line(m, tuple(int(x) for x in s.q(p, y0)), tuple(int(x) for x in s.q(c, y0)), 255, 1, cv2.LINE_AA, 4); cv2.ellipse(m, tuple(int(x) for x in s.q(c + [0, 26], y0)), (int(27 / s.SC * 16), int(36 / s.SC * 16)), 6 * np.sin(1.6 * t + j), 0, 360, 255, -1, cv2.LINE_AA, 4)
    def palm(s, t, cy):
        y0, h, w = s.part(cy); near, far = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8)
        for b in s.B:
            if not y0 - 1500 < b['y'] < y0 + h * s.SC + 900: continue
            P, a = s.bough(b, t); s.stem(near, P, 27, 6, y0)
            for tw in b['tw']: Q, aa, wi = s.twig(P, a, tw, t, b['ph']); m = far if tw['far'] else near; s.stem(m, Q, 9, 3, y0); s.dress(m, Q, aa, tw, t, wi, y0)
        a, b = (cv2.GaussianBlur(m, (0, 0), g).astype(np.float32) / 255 for m, g in ((near, 1.9), (far, 4.6))); return 1 - (1 - a) * (1 - .78 * b), y0

class Almond(Olive):
    """An almond bough in flower, from the left: five thin petals that let some light through, a few buds, no leaves yet."""
    STEP, SEED = 2500, 8
    def make(s):
        super().make(); r = np.random.default_rng(s.SEED + 1)
        for b in s.B:
            b.update(a=np.pi + r.uniform(.16, .34), g=.16, L=2350, y=b['y'] + 620)
            for tw in b['tw']: tw.update(L=tw['L'] * .86, g=-.12, a=tw['a'] * 1.12, far=r.random() < .22, r=r.uniform(-1, 1, (16, 2, 6)))
    def q(s, P, y0): P = np.array(P, float); P[..., 0] = s.PW - P[..., 0]; return super().q(P, y0)
    def flower(s, m, p, R, a, sq, y0, k):
        th = np.linspace(-.60, .60, 11); pr = np.cos(th / .60 * np.pi / 2) ** .42 * (1 - .10 * np.exp(-(th / .13) ** 2)); A = np.array([[1, 0], [0, sq]]) @ np.array([[np.cos(k), np.sin(k)], [-np.sin(k), np.cos(k)]]); B = np.array([[np.cos(k), -np.sin(k)], [np.sin(k), np.cos(k)]])
        for i in range(5): t = a + i * 2 * np.pi / 5; P = np.vstack([[.10 * np.cos(t), .10 * np.sin(t)], np.stack([pr * np.cos(t + th), pr * np.sin(t + th)], 1)]) * R; s.fill(m, p + P @ (B @ A).T, y0, 172)
        s.dot(m, p, R * .17, y0)
        for i in range(9): e = p + (B @ A) @ (np.array([np.cos(i * .7 + a), np.sin(i * .7 + a)]) * R * .40); cv2.line(m, tuple(int(x) for x in s.q(p, y0)), tuple(int(x) for x in s.q(e, y0)), 235, 1, cv2.LINE_AA, 4); s.dot(m, e, 6, y0, 235)
    def dress(s, m, Q, aa, tw, t, w, y0):
        n = max(3, int(tw['L'] / 125))
        for j in range(1, n + 1):
            i = j / n * (len(Q) - 1); p = np.array([np.interp(i, range(len(Q)), Q[:, k]) for k in (0, 1)]); an = np.interp(i, range(len(Q)), aa); r = tw['r'][j % 16, 0]; sd = 1 if j % 2 else -1
            if r[0] < -.62 or j == n and r[1] < .2:  # a bud on a short stalk
                e = p + np.array([np.cos(an + sd * .8), np.sin(an + sd * .8)]) * 52; s.stem(m, np.linspace(p, e, 4), 6, 5, y0); s.leaf(m, e, an + sd * .8, 66, 25, 0, y0)
            else: e = p + np.array([np.cos(an + sd * 1.2), np.sin(an + sd * 1.2)]) * 60; s.stem(m, np.linspace(p, e, 4), 6, 5, y0); s.flower(m, e, 146 + 22 * r[1], r[2] * 3 + .05 * np.sin(2.6 * t + 3 * r[3]) * (.4 + w), .80 + .16 * np.sin(1.9 * t + 4 * r[4]) * (.3 + w) * .6 - .14 * abs(r[5]), y0, an)

class Vine(Window):
    """A vine led up a wooden trellis: the thin laths stand still, the broad leaves turn on their stalks, tendrils hold on, and here and there a bunch of grapes swings."""
    TH = np.linspace(-np.pi, np.pi, 150); OUT = None
    def make(s):
        r = np.random.default_rng(4); th = s.TH; R = .50 + .50 * np.exp(-(th / .30) ** 2) + sum(.40 * np.exp(-((np.abs(th) - c) / w) ** 2) * k for c, w, k in ((1.02, .27, 1.), (2.02, .30, .74))); R *= np.clip((np.pi - np.abs(th)) / .34, .12, 1) ** .7; R *= 1 + .045 * (np.abs((th * 5.2) % 2 - 1) - .5) * 2; s.OUT = np.stack([R * np.cos(th), R * np.sin(th)], 1) + [.12, 0]
        h, w = (s.PH + 2 * s.SO - s.TOP) // s.SC + 900, (s.PW + 2 * s.SO) // s.SC; m = np.zeros((h, w), np.uint8); g = 860
        for sl in (-1, 1):  # laths, in two leaning directions, one layer nailed on the other
            for c in np.arange(-s.PH, s.PH * 2 + 6000, g): a, b = np.array([-700., c]), np.array([s.PW + 700., c + sl * 1.28 * (s.PW + 1400)]); s.stem(m, np.linspace(a, b, 3), 21, 21, s.TOP)
        s.TR = cv2.GaussianBlur(m, (0, 0), 2.4)
        y = np.arange(-1800, s.PH + 3200, 40.); s.Y = y; s.X = s.PW * .60 + 470 * np.sin(y / 760 + .4) + 130 * np.sin(y / 290 + 2); n = int((y[-1] - y[0]) / 265)
        s.LV = [dict(i=k * 265 / 40 + r.uniform(-1.4, 1.4), sd=1 if k % 2 else -1, pl=r.uniform(150, 300), pa=r.uniform(.2, .9), R=r.uniform(205, 285), a=r.uniform(-.55, .55), ro=r.uniform(-1, 1), ph=r.uniform(0, 6.3), far=r.random() < .25) for k in range(n)]
        s.TD = [dict(i=k * 610 / 40 + 5, sd=1 if k % 2 else -1, ph=r.uniform(0, 6), n=r.uniform(1.6, 2.6)) for k in range(int((y[-1] - y[0]) / 610))]; s.GR = [dict(i=k * 2600 / 40 + 26, sd=1 if k % 2 else -1, r=np.random.default_rng(k)) for k in range(int((y[-1] - y[0]) / 2600))]
        for g in s.GR: g['p'] = [(np.array([(c - (n - 1) / 2) * 62 + g['r'].uniform(-8, 8), 70 + 52 * i]), g['r'].uniform(33, 39)) for i, n in enumerate((3, 5, 5, 4, 4, 3, 2, 1)) for c in range(n)]
    def at(s, i): i = np.clip(i, 0, len(s.Y) - 1); return np.array([np.interp(i, range(len(s.Y)), s.X), np.interp(i, range(len(s.Y)), s.Y)])
    def palm(s, t, cy):
        y0, h, w = s.part(cy); near, far = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8); hit = lambda y: y0 - 900 < y < y0 + h * s.SC + 100
        P = np.stack([s.X + 9 * np.sin(.8 * t + s.Y / 700), s.Y], 1); k = (s.Y > y0 - 900) & (s.Y < y0 + h * s.SC + 100); s.stem(near, P[k], 17, 17, y0)
        for d in s.TD:
            p = s.at(d['i'])
            if hit(p[1]): u = np.linspace(0, 1, 46); a = (0 if d['sd'] > 0 else np.pi) + d['sd'] * (-.5 + .10 * np.sin(1.3 * t + d['ph']) + np.maximum(0, u - .42) ** 1.2 * 2 * np.pi * d['n'] * 1.6); st = 330 * np.gradient(u) * (1.5 - 1.15 * u) * 2.0; Q = p + np.cumsum(np.stack([np.cos(a), np.sin(a)], 1) * st[:, None], 0); s.stem(near, Q, 6, 3, y0)
        for g in s.GR:
            p = s.at(g['i'])
            if hit(p[1]):
                p = p + [g['sd'] * 210, 60]; b = .07 * np.sin(1.35 * t + p[1]) * (.4 + wind(t, p[1] / 900)); c, n = np.cos(b), np.sin(b); s.stem(near, np.linspace(s.at(g['i']), p, 5), 8, 7, y0); s.stem(near, np.array([p, p + [-n * 90, c * 90]]), 7, 7, y0)
                for o, r in g['p']: s.dot(near, p + np.array([c * o[0] - n * o[1], n * o[0] + c * o[1]]), r, y0, 236)
        for l in s.LV:
            p = s.at(l['i'])
            if not hit(p[1]): continue
            m = far if l['far'] else near; w_ = wind(t, l['ph'] * .3 + p[1] / 2600); a = np.pi / 2 - l['sd'] * (np.pi / 2 - .1 - l['pa']) + .07 * w_ * l['sd']; a = (np.pi / 2 - l['sd'] * (1.25 - .5 * l['pa'])) + .10 * (w_ - .5); e = p + np.array([np.cos(a), np.sin(a)]) * l['pl']; s.stem(m, np.array([p, (p + e) / 2 + [0, -16], e]), 7, 6, y0)
            b = np.pi / 2 + l['a'] - l['sd'] * .35 + .17 * (w_ - .5) + .05 * np.sin(2.7 * t + l['ph']); sq = np.cos(.95 * l['ro'] + .34 * np.sin(1.5 * t + l['ph']) * (.3 + w_)); c, n = np.cos(b), np.sin(b); f = lambda O: e + (O * [1, sq] * l['R']) @ np.array([[c, n], [-n, c]]); s.fill(m, f(s.OUT), y0, 205)
            for v, q in ((0, .98), (1.02, .84), (-1.02, .84), (2.02, .62), (-2.02, .62)): s.stem(m, f(np.array([[0, 0], [.12 + q * .96 * np.cos(v), q * .96 * np.sin(v)]])), 5, 2, y0)
        a, b = (cv2.GaussianBlur(m, (0, 0), g).astype(np.float32) / 255 for m, g in ((near, 1.9), (far, 4.4))); T = s.cut(s.TR, y0, h).astype(np.float32) / 255; return 1 - (1 - a) * (1 - .8 * b) * (1 - .54 * T), y0

class Lattice(Window):
    """A wooden lattice of turned beads and rods (old Cairo's windows) under a low sun: the light comes through it onto the sheet in leaning panels, and behind it a branch moves, soft because it is far away."""
    TINT, STEP, SH = (1.015, .985, .93), 2950, (.30, .10, 1.16)
    def make(s):
        h, w = (s.PH + 2 * s.SO + 2600 - s.TOP) // s.SC, (s.PW + 2 * s.SO) // s.SC; m, op = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8); kx, ky, kz = s.SH; A = np.array([[1., ky], [kx, kz]]); PWN, PHN, c = 1740, 1960, 348
        for k in range(-1, int(s.PH // s.STEP) + 3):
            o = np.array([-190. + (120 if k % 2 else 0), -420 + k * s.STEP]); f = lambda P: o + np.asarray(P, float) @ A; s.fill(op, f([(0, 0), (PWN, 0), (PWN, PHN), (0, PHN)]), s.TOP); n = PWN // c + 1
            for i in range(-1, PWN // c + 2):
                for j in range(-1, PHN // c + 2):
                    for d in ((0, 0), (c / 2, c / 2)):
                        p = np.array([i * c + d[0], j * c + d[1]])
                        for e in ((c / 2, c / 2), (-c / 2, c / 2)):
                            e = np.array(e); s.stem(m, f([p, p + e]), 10, 10, s.TOP); s.fill(m, f(p + e / 2 + np.stack([27 * np.cos(np.linspace(0, 6.28, 20)), 27 * np.sin(np.linspace(0, 6.28, 20))], 1)), s.TOP)
                        s.fill(m, f(p + np.stack([50 * np.cos(np.linspace(0, 6.28, 26)), 50 * np.sin(np.linspace(0, 6.28, 26))], 1)), s.TOP)
            for a, b in (((0, 0), (PWN, 0)), ((PWN, 0), (PWN, PHN)), ((PWN, PHN), (0, PHN)), ((0, PHN), (0, 0))): s.stem(m, f([a, b]), 34, 34, s.TOP)
        s.M = cv2.GaussianBlur(m, (0, 0), 2.2).astype(np.float32) / 255; s.OP = cv2.GaussianBlur(op, (0, 0), 3).astype(np.float32) / 255; s.T = Olive(s.PW, s.PH, s.SC, s.SO)
    def palm(s, t, cy):
        b, y0 = s.T.palm(t, cy); M, O = s.cut(s.M, y0, len(b)), s.cut(s.OP, y0, len(b)); b = cv2.GaussianBlur(b, (0, 0), 7); return .50 * (1 - O) + O * (1 - (1 - .78 * M) * (1 - .55 * b)), y0

class Water(Window):
    """Morning light thrown up from moving water onto the wall and the sheet: the bright net that ripples make. The lines are real: rays bent by a swell of eleven waves, counted where they land."""
    TINT = (1.0, .99, .965)
    def make(s):
        r = np.random.default_rng(2); s.W = [(a, 2 * np.pi / l, l) for a, l in zip(r.uniform(0, 6.28, 11), (1500, 1180, 980, 860, 760, 640, 560, 480, 400, 340, 290))]; s.F = r.uniform(0, 6.28, 11); h, w = (s.PH + 2 * s.SO) // s.SC, (s.PW + 2 * s.SO) // s.SC; s.LIGHT = np.full((h, w), .935, np.float32); s.E = 6
        n = r.standard_normal((40, 8)).astype(np.float32); s.N = cv2.GaussianBlur(cv2.resize(n, (w // 2 + 1, (h + 1700) // 2), interpolation=cv2.INTER_CUBIC), (0, 0), 30); s.N = (s.N - s.N.min()) / np.ptp(s.N)
    def palm(s, t, cy):
        y0, h, w = s.part(cy); E = s.E; h2, w2 = h // 2 + 1, w // 2 + 1; x, y = (np.arange(-20, w2 + 20) * E - s.SO).astype(np.float32), (np.arange(-20, h2 + 20) * E + y0 - s.SO).astype(np.float32); dx, dy = np.zeros((len(y), len(x)), np.float32), np.zeros((len(y), len(x)), np.float32)
        for (a, k, l), f in zip(s.W, s.F):
            kx, ky = k * np.cos(a), k * np.sin(a) * .72; ph = f - t * .85 * np.sqrt(k * 330); c = np.outer(np.cos(ky * y + ph), np.cos(kx * x)) - np.outer(np.sin(ky * y + ph), np.sin(kx * x)); A = .245 * l / (2 * np.pi) * 1.05; dx += A * np.cos(a) * c.astype(np.float32); dy += A * np.sin(a) * c.astype(np.float32)
        X, Y = (x[None] + dx + s.SO) / E, (y[:, None] + dy + s.SO - y0) / E; ix, iy = np.floor(X).astype(np.int32), np.floor(Y).astype(np.int32); fx, fy = X - ix, Y - iy; I = np.zeros((h2 + 2) * (w2 + 2), np.float32); ok = (ix >= 0) & (iy >= 0) & (ix <= w2) & (iy <= h2); b = (iy * (w2 + 2) + ix)[ok]; fx, fy = fx[ok], fy[ok]
        for o, q in ((0, (1 - fx) * (1 - fy)), (1, fx * (1 - fy)), (w2 + 2, (1 - fx) * fy), (w2 + 3, fx * fy)): I += np.bincount(b + o, q, len(I)).astype(np.float32)
        I = cv2.GaussianBlur(I.reshape(h2 + 2, w2 + 2)[:h2, :w2], (0, 0), .9); I = np.clip(I, 0, 3.4); i = (y0 - s.TOP) // E; N = s.N[i:i + h2, :w2]; N = np.pad(N, ((0, h2 - len(N)), (0, w2 - N.shape[1])), 'edge'); g = .62 + .38 * soft((N - .25) / .4); return cv2.resize(-(I - .62) * .56 * g, (w2 * 2, h2 * 2), interpolation=cv2.INTER_LINEAR)[:h, :w], y0

class Rain(Window):
    """Rain on the glass: every drop is a small lens (dark rim, bright heart) and the heavy ones let go, run down in jerks and leave a thread of small beads behind them."""
    TINT = (1.0, .985, .975)
    def make(s):
        r = np.random.default_rng(9); h, w = (s.PH + 2 * s.SO) // s.SC, (s.PW + 2 * s.SO) // s.SC; s.LIGHT = np.full((h, w), .995, np.float32); H = h + 1700; A, B = np.zeros((H, w), np.uint8), np.zeros((H, w), np.uint8); area = H * w * s.SC ** 2
        for lo, hi, d in ((7, 14, 150), (16, 28, 270), (30, 48, 440)):
            for _ in range(int(area / d ** 2)): s.drop(A, B, np.array([r.uniform(-s.SO, s.PW + s.SO), r.uniform(s.TOP - s.SO, s.TOP + H * s.SC - s.SO)]), r.uniform(lo, hi), s.TOP, r)
        s.A, s.B = A, B; s.R = []
        for k in range(int(H * s.SC / 300)):
            n = 150; y = np.arange(n) * 20.; wob = np.cumsum(cv2.GaussianBlur(r.normal(0, 1, (n, 1)), (1, 0), 4)[:, 0]) * 11; P = np.stack([r.uniform(-100, s.PW + 100) + wob - wob[0], k * 300 - 1900 + r.uniform(0, 300) + y], 1); L = int(r.uniform(90, n)); st = np.cumsum(np.clip(r.normal(1, .9, 24), .02, None)); s.R.append(dict(P=P[:L], per=r.uniform(9.5, 16), ph=r.uniform(0, 15), st=np.concatenate([[0], st / st[-1]]), run=r.uniform(3.2, 6.5), r=r.uniform(24, 36), b=r.uniform(0, 1, L)))
    def drop(s, A, B, p, r, y0, g=None, k=1.):
        sq = 1.12 if g is None else g.uniform(.95, 1.3); an = 0 if g is None else g.uniform(-25, 25); c, R = s.q(p, y0), r / s.SC * 16; cv2.ellipse(A, tuple(int(v) for v in c), (int(R), int(R * sq)), an, 0, 360, int(255 * k), -1, cv2.LINE_AA, 4); c = c + np.int32([0, R * .16]); cv2.ellipse(B, tuple(int(v) for v in c), (int(R * .60), int(R * sq * .62)), an, 0, 360, int(255 * k), -1, cv2.LINE_AA, 4)
    def palm(s, t, cy):
        y0, h, w = s.part(cy); A, B = s.cut(s.A, y0, h).copy(), s.cut(s.B, y0, h).copy()
        for R in s.R:
            P = R['P']
            if P[-1, 1] < y0 - 100 or P[0, 1] > y0 + h * s.SC: continue
            a = (t + R['ph']) % R['per'] - .9; gr = float(soft(a / .9 + 1)); go = 1 - float(soft((a - R['run']) / 1.6)); a = max(a, 0); u = np.interp(np.clip(a / R['run'], 0, 1) * 24, range(25), R['st']); n = u * (len(P) - 1); j = int(n)
            if go <= 0: continue
            if j > 2:
                for e in range(max(1, j - 46), j): f = (e - (j - 46)) / 46 * go; wd = R['r'] * (.14 + .34 * f); C = [tuple(int(v) for v in x) for x in s.q(P[e - 1:e + 1], y0)]; v = int(255 * min(1, (.24 + .76 * f) * min(1, go * 3))); cv2.line(A, C[0], C[1], v, max(1, int(2 * wd / s.SC)), cv2.LINE_AA, 4); cv2.line(B, C[0], C[1], v, max(1, int(1.05 * wd / s.SC)), cv2.LINE_AA, 4)
                for e in range(0, max(0, j - 30), 3):
                    if R['b'][e] < .55: s.drop(A, B, P[e], (6 + 11 * R['b'][e]) * min(1, (j - 30 - e) / 9) * go, y0)
            p = P[j] + (P[min(j + 1, len(P) - 1)] - P[j]) * (n - j); r_ = R['r'] * gr * go; s.drop(A, B, p, r_, y0); s.drop(A, B, p - [0, r_ * .8 * min(1, u * 9)], r_ * .72, y0)
        A, B = (cv2.GaussianBlur(m, (0, 0), g).astype(np.float32) / 255 for m, g in ((A, 1.3), (B, 1.5))); return .95 * A - 1.75 * B * np.minimum(1, A * 1.2), y0

class Curtain(Window):
    """A thin curtain on its rod in the open window, breathing: the cloth is a real pleated sheet, so it is darker where a fold turns and the light passes through more of it. It fills, and falls back, once in about six seconds."""
    STEP, OFF, TINT = 3300, -440, (1.0, .99, .955)  # OFF: no rod runs through the verse of kalima-dhikr
    def make(s): r = np.random.default_rng(6); s.r = r.uniform(0, 6.28, (12, 6))
    def half(s, D, t, y, x0, x1, sg, r, top, hem, K=7):
        """one curtain from the wall (x0) to its free edge (x1), sg = the way its free edge blows, added into D (layers of cloth)"""
        h, w = D.shape; n = 1400; u = np.linspace(0, 1, n, dtype=np.float32)[None]; Y = y[:, None]; v = np.clip((Y - top) / (hem - top), 0, 1.15); br = .5 + .5 * np.sin(1.02 * t + r[0]); ga = wind(t, r[1]); bl = br * v ** 1.5; wd = abs(x1 - x0)
        uu = u + .022 * np.sin(2 * np.pi * 1.7 * u + r[2]) + .012 * np.sin(2 * np.pi * 3.1 * u + r[3]); q = 2 * np.pi * K * uu + (.9 * np.sin(1.02 * t - 1.7 * v + 4 * u + r[4]) + .5 * np.sin(2.1 * t - 3.1 * v + 7 * u)) * v
        edge = x1 + sg * (430 * bl + 90 * np.sin(1.02 * t - 2.2 * v + r[5]) * v ** 1.2 + 30 * np.sin(2.3 * t - 5 * v) * v * ga) - sg * 60 * np.sin(np.pi * np.clip(v, 0, 1)); X = x0 + (edge - x0) * u + wd / K * (.118 + .030 * v + .012 * np.sin(9 * u + r[1])) * np.sin(q) * (1 - .35 * bl) + wd * .035 * np.sin(2.4 * v - 1.02 * t + 3.2 * u + r[2]) * v
        yh = hem - 130 * bl + 30 * np.cos(q + .5) + 34 * np.sin(1.02 * t + 5 * u + r[3]) + 40 * np.sin(5 * u + r[4]); yh = yh + 24 * np.abs(np.sin(np.pi * 26 * u)); ok = (Y < yh) & (Y > top + 14 * np.cos(q)); e = ((26 * u) % 1 - .5) / .30; g = np.where((Y > yh - 52) | (np.abs(Y - yh + 205) < 9) | (np.abs(Y - yh + 96) < 9), 1.7, 1.); g = np.where(e * e + ((Y - yh + 150) / 33) ** 2 < 1, .12, g)
        ix = (X + s.SO) / (2 * s.SC); j = ix.astype(np.int32); f = ix - j; ok &= (j >= 0) & (j < w - 1); R = np.broadcast_to(np.arange(h)[:, None], X.shape); b = (R * w + j)[ok]; k = (g * wd / n / (2 * s.SC))[ok]; f = f[ok]; D += (np.bincount(b, k * (1 - f), h * w) + np.bincount(b + 1, k * f, h * w)).reshape(h, w).astype(np.float32)
    def palm(s, t, cy):
        y0, h, w = s.part(cy); h2, w2 = h // 2 + 1, w // 2 + 1; y = (np.arange(h2) * 2 * s.SC + y0 - s.SO).astype(np.float32); D = np.zeros((h2, w2), np.float32); m = np.zeros((h, w), np.uint8)
        for k in range(int((y0 - 1500) // s.STEP), int((y0 + s.SPAN) // s.STEP) + 2):
            top = k * s.STEP - 1250 + s.OFF; c = (y > top - 40) & (y < top + s.STEP); s.stem(m, np.array([[-s.SO, top - 34.], [s.PW + s.SO, top - 34.]]), 17, 17, y0)
            if c.any(): E = np.zeros((int(c.sum()), w2), np.float32); s.hang(E, t + .4 * k, y[c], s.r[k % 12], top, top + s.STEP - 560); D[c] += E
        D = cv2.GaussianBlur(D, (0, 0), 1.2); D = cv2.resize(1 - np.exp(-.58 * D), (w2 * 2, h2 * 2), interpolation=cv2.INTER_LINEAR)[:h, :w]; return np.maximum(D, .62 * cv2.GaussianBlur(m, (0, 0), 2.6).astype(np.float32) / 255), y0
    def hang(s, E, t, y, r, top, hem): s.half(E, t, y, s.PW + 420, s.PW * .36, -1, r, top, hem)
class Reeds(Window):
    """Reeds at the water's edge, the plant a pen is cut from: long stems lean in from the right, all combed one way by the wind, with ribbon leaves and feathered heads."""
    STEP = 2500
    def make(s):
        r = np.random.default_rng(21); s.R = []
        for k in range(-1, int(s.PH // s.STEP) + 3):
            for i in range(8): L = r.uniform(1900, 2550); s.R.append(dict(p=np.array([s.PW + 170 + 60 * i + r.uniform(0, 120), k * s.STEP + 1500 + i * 170 + r.uniform(-60, 60)]), a=np.pi + 1.06 + r.uniform(-.08, .08) - .015 * i, L=L, g=r.uniform(.50, .74), ph=r.uniform(0, 6.3), far=i in (1, 4, 6), lv=[(u + r.uniform(-.03, .03), 1 if j % 2 else -1, r.uniform(560, 860), r.uniform(.30, .55), r.uniform(.7, 1.25), r.uniform(0, 6.3)) for j, u in enumerate(np.linspace(.16, .70, 5))], pl=r.uniform(-1, 1, (34, 3))))
        s.R.sort(key=lambda x: x['p'][1])
    def ribbon(s, m, p, a, L, w, y0, v=225): d = np.stack([np.cos(a), np.sin(a)], 1) * L / len(a); P = np.vstack([p, p + np.cumsum(d, 0)[:-1]]); n = np.stack([-d[:, 1], d[:, 0]], 1) / (L / len(a)); u = np.linspace(0, 1, len(a)); W = (w * np.sin(np.pi * np.clip(.12 + .88 * u, 0, 1)) ** .6)[:, None]; s.fill(m, np.vstack([P + n * W, (P - n * W)[::-1]]), y0, v)
    def palm(s, t, cy):
        y0, h, w = s.part(cy); near, far = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8); N = 44; u = np.linspace(0, 1, N)
        for R in s.R:
            if not y0 - 700 < R['p'][1] < y0 + h * s.SC + 2300: continue
            m = far if R['far'] else near; g = wind(t, R['p'][1] / 1500); a = R['a'] - R['g'] * u ** 2.2 * 1.5 - (.115 * g + .03 * np.sin(1.7 * t + R['ph'])) * u ** 1.5; d = np.stack([np.cos(a), np.sin(a)], 1) * R['L'] / N; P = np.vstack([R['p'], R['p'] + np.cumsum(d, 0)[:-1]]); s.stem(m, P, 15, 5, y0)
            for u0, sd, L, off, dr, ph in R['lv']:
                i = u0 * (N - 1); p = np.array([np.interp(i, range(N), P[:, c]) for c in (0, 1)]); a0 = np.interp(i, range(N), a) + sd * off; v = np.linspace(0, 1, 18); gl = wind(t - .2, R['p'][1] / 1500 + ph * .1); b = a0 - dr * v ** 1.6 * (1.3 if sd > 0 else .9) - (.26 * gl + .07 * np.sin(2.6 * t + ph)) * v; s.ribbon(m, p, b, L, 21, y0)
            for j, (x, y, z) in enumerate(R['pl']):  # the head: fine side branches, all hanging to the lee side
                f = j / 33; i = (.80 + .20 * f) * (N - 1); p = np.array([np.interp(i, range(N), P[:, c]) for c in (0, 1)]); a0 = np.interp(i, range(N), a) + (-1 if j % 2 else 1) * (.62 - .3 * f) + .15 * x; v = np.linspace(0, 1, 9); b = a0 - (.75 + .35 * y) * v - (.35 * g + .10 * np.sin(3.1 * t + j)) * v; s.ribbon(m, p, b, (330 - 170 * f) * (1 + .2 * z), 13, y0, 205)
        a, b = (cv2.GaussianBlur(m, (0, 0), g).astype(np.float32) / 255 for m, g in ((near, 1.9), (far, 4.8))); return 1 - (1 - a) * (1 - .72 * b), y0

class Eclipse(Window):
    """The light under a tree. Every gap between the leaves is a pinhole, so every spot of light on the sheet is a picture of the sun: round on an ordinary day, a crescent while the moon stands before it.
    The film tells of that day, so the spots go from round to crescent as the sun is said to darken, and come back."""
    TINT, LIT = (1.0, .985, .955), (0., 7.5, 27., 46.)  # begins, darkest, begins to return, whole again (seconds)
    def make(s):
        try: say = json.load(open(sys.argv[1]))['say']; a, b = (next(x[k] for x in say if w in x[2]) for w, k in (('the sun went dark', 0), ('life', 1))); s.LIT = (max(0, a - 4.), a + 2.2, b, b + 22.)  # the moment the script says it
        except Exception: pass
        r = np.random.default_rng(12); H = s.PH + 4200; s.G = []
        c = [(np.array([r.uniform(-100, s.PW + 100), y + r.uniform(-120, 120)]), r.uniform(150, 420), r.uniform(-.5, .5)) for y in np.arange(s.TOP, H, 150)]
        for p, R, a in c:
            for _ in range(int(R / 13)): d = r.normal(0, .5, 2) * [R, R * .55]; s.G.append((*(p + [d[0] * np.cos(a) - d[1] * np.sin(a), d[0] * np.sin(a) + d[1] * np.cos(a)]), r.choice([34, 44, 56, 72], p=[.32, .34, .22, .12]) * r.uniform(.92, 1.08), r.beta(2, 1.6), r.uniform(0, 6.3)))
        s.G = sorted(s.G, key=lambda g: g[3]); s.T = Olive(s.PW, s.PH, s.SC, s.SO); a = np.linspace(0, 2 * np.pi, 40, endpoint=False); s.C = np.stack([np.cos(a), np.sin(a)], 1)
    def dark(s, t): a, b, c, d = s.LIT; return .80 * float(soft((t - a) / (b - a)) * (1 - soft((t - c) / (d - c))))
    def sun(s, k):
        """the sun with a share k of its width hidden: outline, radius 1"""
        if k < .02: return s.C
        o = 2 * (1 - k) + .04; R = 1.04; u = np.array([.86, -.51]); x = (1 - R * R + o * o) / (2 * o); th = np.arccos(np.clip(x, -1, 1)); a0 = np.arctan2(u[1], u[0]); ph = np.arccos(np.clip((o - x) / R, -1, 1)); A = np.linspace(a0 + th, a0 + 2 * np.pi - th, 40); B = np.linspace(a0 + np.pi + ph, a0 + np.pi - ph, 30); return np.vstack([np.stack([np.cos(A), np.sin(A)], 1), u * o + R * np.stack([np.cos(B), np.sin(B)], 1)])
    def palm(s, t, cy):
        y0, h, w = s.part(cy); M = [np.zeros((h, w), np.uint8) for _ in range(3)]; k = s.dark(t); O = s.sun(k) * [1, 1.12]
        for i, (x, y, r, b, f) in enumerate(s.G):
            if not y0 - 700 < y < y0 + h * s.SC - 300: continue
            g = wind(t, x / 900 + y / 1700); p = np.array([x + 26 * g + 9 * np.sin(1.9 * t + f), y + 10 * g * np.sin(f) + 6 * np.sin(1.5 * t + 2 * f)]); br = b * (.80 + .20 * np.sin(1.3 * t + 3 * f) * (.4 + g)); s.fill(M[i % 3], p + O * r, y0, int(40 + 175 * np.clip(br, 0, 1)))
        a, b, c = (1 - cv2.GaussianBlur(m, (0, 0), 3.2 - 1.3 * min(1, k * 2)).astype(np.float32) / 255 for m in M); L = 1 - a * b * c; m = (L * 255).astype(np.uint8); gl = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (w // 8, h // 8), interpolation=cv2.INTER_AREA), (0, 0), 7), (w, h)).astype(np.float32) / 255; L = L + (1 - L) * .55 * gl; return (.70 + .50 * k) * (1 - L * (1 + .12 * k)), y0
