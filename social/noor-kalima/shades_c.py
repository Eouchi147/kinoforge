"""Kalima, windows of the third set (words_c.py says which film has which). Every class is one real thing outside the window; its shadow is fixed to the sheet and only the wind moves it.
A class draws one piece of itself every STEP pixels down the sheet, on the left and the right by turns, in two or three layers (what is nearer to the sheet is sharper; two leaves over each other are darker than one)."""
import numpy as np, cv2, sys, json
from sketches import curve
ease = lambda x: (lambda x: x * x * x * (x * (6 * x - 15) + 10))(np.clip(x, 0, 1)); rot = lambda a: np.array([np.cos(a), np.sin(a)])
def rib(p, w):  # a line with a width of its own at every point, as an outline
    d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; n = np.stack([-d[:, 1], d[:, 0]], 1) * np.reshape(w, (-1, 1)) / 2; return np.vstack([p + n, (p - n)[::-1]])
def bend(p, a, s, L, sag, n=16):  # a blade: from p in direction a, turning by sag towards its tip
    u = np.linspace(0, 1, n); an = a + sag * u ** 1.4; d = np.stack([np.cos(an), np.sin(an)], 1) * L / n; return p + np.vstack([[0, 0], np.cumsum(d, 0)[:-1]]) * s

class Window:
    STEP, REACH, seed, LEAN, LAY = 4300, 5200, 5, 0, ((.8, 2.), (.8, 2.8), (1., 2.2))  # layers: how dark, how soft
    def __init__(s, PW, PH, SC, SO): s.PW, s.PH, s.SC, s.SO = PW, PH, SC, SO; s.r = np.random.default_rng(s.seed); s.F = json.load(open(sys.argv[1])) if len(sys.argv) > 1 and sys.argv[1].endswith('.json') else None; s.build()
    fl = 1.  # how much the small parts tremble by themselves
    def build(s): pass
    def pass_by(s, t, cy): pass  # something that crosses the light once
    def when(s, word, other, end=0):  # the second at which the line with this English word starts (end=1: ends)
        return next((x[end] for x in s.F['say'] if word in x[2].replace('|', ' ')), other * s.F['total']) if s.F else other * 60
    def wind(s, t, x=0.): return .55 + .45 * np.sin(.9 * t - x) * np.sin(.37 * t + 1 - .4 * x) + .28 * np.sin(1.9 * t - 1.6 * x + .5)
    def tint(s, a, b, q):  # the colour of the light goes from a to b
        m = sys.modules.get('__main__')
        if hasattr(m, 'TINT'): m.TINT[:] = (1 - q) * np.array(a) + q * np.array(b)
    def veil(s, t): return 1 - .42 * max([float(ease((t - a + 1.6) / 1.6) * ease((b + 1.2 - t) / 1.2)) for a, b in (s.F or {}).get('quiet', [])] + [0])  # a thin cloud before the sun while the verse is recited: a paler shadow
    def palm(s, t, cy):
        s.y0 = y0 = int(max(0, cy - 3100) // s.SC) * s.SC; h, w = int(min(s.PH + 2600 - y0, 6400) + 2 * s.SO) // s.SC, (s.PW + 2 * s.SO) // s.SC; s.M = [np.zeros((h, w), np.uint8) for _ in s.LAY]
        for k in range(int((y0 - s.REACH) // s.STEP), int((y0 + 6400 + 900) // s.STEP) + 1):
            if k >= -1: s.at = np.array([0., k * s.STEP]); s.flip = k % 2; s.k = k; s.piece(t + 7.3 * k)
        s.at = np.zeros(2); s.flip = 0; s.pass_by(t, cy); o = 1.
        for m, (d, b) in zip(s.M, s.LAY): o = o * (1 - d / 255 * cv2.GaussianBlur(m, (0, 0), b).astype(np.float32))
        return (1 - o) * s.veil(t), y0
    def q(s, P): P = np.asarray(P, float); P = (P + np.stack([(P.take(1, -1) - 2000) * s.LEAN, 0 * P.take(1, -1)], -1) if s.LEAN else P) + s.at; P = np.stack([s.PW - P.take(0, -1), P.take(1, -1)], -1) if s.flip else P; return np.int32(np.round((P - [0, s.y0] + s.SO) / s.SC * 16))
    def fill(s, P, l=0): cv2.fillPoly(s.M[l], [s.q(P)], 255, cv2.LINE_AA, 4)
    def line(s, P, w, l=0): cv2.polylines(s.M[l], [s.q(P)], False, 255, max(1, round(w / s.SC)), cv2.LINE_AA, 4)

_h = np.array([(0, .03), (.10, -.07), (.29, -.11), (.49, -.04), (.57, .11), (.47, .22), (.31, .275), (.46, .33), (.67, .47), (.74, .63), (.63, .73), (.43, .66), (.235, .545), (.27, .72), (.285, .89), (.17, 1.04), (0, 1.11)]); HAND = curve(np.vstack([_h, _h[-2::-1] * [-1, 1]]), .02)[::3]
class fig(Window):
    """a fig branch: broad hands of leaves on long stalks, a few young figs"""
    LAY = ((.7, 2.), (.7, 2.8), (.7, 2.4), (1., 2.))
    def build(s):
        r = s.r; s.B = curve(np.array([(2560, -260), (2130, 160), (1700, 420), (1240, 900), (960, 1500), (900, 2050)], float), 12); s.lv = []; side = 1
        for i, u in enumerate((.16, .27, .36, .45, .54, .63, .71, .79, .86, .925, .97, 1.)): side = -side; s.lv.append(dict(u=u, a=(side * r.uniform(.75, 1.15) if u < .96 else (side * .5 if u < 1 else .05)), st=r.uniform(190, 300) * (1.1 - .4 * u), sz=r.uniform(560, 700) * (1.08 - .38 * u), fx=r.uniform(.78, 1.), ph=r.uniform(0, 6.3), l=i % 3))
    def branch(s, t): u = np.linspace(0, 1, len(s.B))[:, None]; g = s.wind(t); return s.B + u ** 1.7 * np.array([[-120 * g, 88 * g]]) + u ** 3 * np.array([[26 * s.fl * np.sin(1.7 * t), 20 * s.fl * np.sin(1.7 * t + .6)]])
    def piece(s, t):
        b = s.branch(t); n = len(b); s.fill(rib(b, np.linspace(46, 13, n)), 3); d = np.gradient(b, axis=0)
        for v in s.lv:
            i = int(v['u'] * (n - 1)); p = b[i]; g = s.wind(t - .3, v['ph'] * .3); a = np.arctan2(d[i, 1], d[i, 0]) + v['a'] + .13 * (g - .55) + .035 * s.fl * np.sin(2.6 * t + v['ph']); st = bend(p, a, 1, v['st'], .35 * np.sign(v['a']) + .15 * g); s.fill(rib(st, np.linspace(17, 11, 16)), 3)
            e = st[-1]; a2 = a + .25 * np.sign(v['a']) + .16 * (g - .5) + .05 * s.fl * np.sin(3.1 * t + v['ph'] * 2); y = rot(a2); x = np.array([-y[1], y[0]]) * v['fx'] * (.93 + .07 * s.fl * np.sin(1.9 * t + v['ph'])); k = v['sz']; T = lambda q: e + (np.asarray(q)[:, :1] * x + np.asarray(q)[:, 1:] * y) * k
            s.fill(T(HAND), v['l'])
            for m, w in (((0, 1.02), 13), ((.52, .56), 9), ((-.52, .56), 9), ((.33, .04), 7), ((-.33, .04), 7)): s.line(T([(0, .02), (m[0] * .5, .02 + (m[1] - .02) * .5), m]), w, 3)
        for u, sd in ((.33, 1), (.60, -1), (.83, 1)):
            i = int(u * (n - 1)); p = b[i]; y = rot(np.pi / 2 + .25 * s.fl * np.sin(1.5 * t + u * 9)); x = np.array([-y[1], y[0]]) * sd; an = np.linspace(0, 2 * np.pi, 30); s.fill(p + x * 34 + (np.sin(an) * (46 - 14 * np.cos(an)))[:, None] * x + (92 - 74 * np.cos(an))[:, None] * y, 3)

class home(fig):
    """the same fig; when the line says that the birds left, three small birds cross the light, and at the last line they come back (tawakkul)"""
    LAY = ((.7, 2.), (.7, 2.8), (.7, 2.4), (1., 2.), (.95, 2.8))
    def build(s): super().build(); s.out, s.back = s.when('But they left', .7) + 1.1, s.when('leave the rest', .92) + .5
    def pass_by(s, t, cy):
        for t0, D, m in ((s.out, 2.3, 1), (s.back, 2.6, -1)):
            for dx, dy, ph, k in ((0, 0, 0., 1.), (-330, 250, 1.1, .86), (-560, -120, 2.3, .8)):
                u = (t - t0 - ph * .05) / D
                if not 0 < u < 1: continue
                cam = getattr(sys.modules.get('__main__'), 'cam', None); y0 = cam(t0 + D / 2)[1] if cam else cy; P = np.array([1100 + m * (-1700 + 3700 * u + dx), y0 + 620 - 1250 * (u if m > 0 else 1 - u) ** 1.2 + dy + 26 * np.sin(5 * t + ph)]); y = rot(-.36 if m > 0 else np.pi - .36 + .72); x = np.array([-y[1], y[0]]); f = np.sin(17 * t + ph * 3) * (1 if (t * 1.3 + ph) % 2 < 1.3 else .25); w = 195 * k * (.74 + .26 * f); T = lambda q: P + np.asarray(q)[:, :1] * x * w + np.asarray(q)[:, 1:] * y * 195 * k
                wing = curve(np.array([(0, .24), (.42, .40 + .10 * f), (.78, .22), (1.12, -.16 - .12 * f), (.80, -.06), (.44, -.02), (0, -.20)]), .06); s.fill(T(wing), 4); s.fill(T(wing * [-1, 1]), 4); b = curve(np.array([(0, .62), (.13, .40), (.15, .05), (.08, -.35), (.17, -.80), (0, -.68), (-.17, -.80), (-.08, -.35), (-.15, .05), (-.13, .40), (0, .62)]), .06); s.fill(P + b[:, :1] * x * 195 * k + b[:, 1:] * y * 195 * k, 4)

class stake(Window):
    """a young tree held to a stake: the stake stands, the crown swings, the tie holds"""
    seed = 8; STEP = 4000; LEAN = -.24
    def build(s):
        r = s.r; s.tw = []
        def twig(on, u, a, L, sag, z):
            i = len(s.tw); s.tw.append(dict(on=on, u=u, a=a, L=L, sag=sag, z=z, ph=r.uniform(0, 6.3), l=r.integers(2), lf=[(w, sd * r.uniform(.6, 1.05), r.uniform(.72, 1.12), r.uniform(.6, 1.), r.integers(2), r.uniform(0, 6)) for j, w in enumerate(np.linspace(.28, 1, max(3, int(L / 96)))) for sd in ((1 if (j + i) % 2 else -1),) if r.uniform() > .10] + [(1., 0., 1., .9, 0, 1.)]))
            if z == 0 and L > 380:
                for w, sd in ((r.uniform(.30, .42), 1), (r.uniform(.5, .66), -1)): twig(i, w, sd * r.uniform(.55, .85), L * r.uniform(.42, .56), -sd * .3, 1)
        for i, u in enumerate(np.r_[np.linspace(.47, .97, 11), 1.]): sd = (1 if i % 2 else -1) * (i < 11); twig(-1, u, sd * r.uniform(.75, 1.02) * (1.12 - .5 * (u - .47)), (330 + 640 * np.sin(np.pi * np.clip((u - .33) / .74, 0, 1)) ** 1.1) * r.uniform(.8, 1.1), -sd * r.uniform(.15, .5), 0)
        s.lf = curve(np.array([(0, 0), (.20, .25), (.27, .5), (.17, .8), (0, 1), (-.17, .8), (-.27, .5), (-.20, .25), (0, 0)], float), .05)
    def piece(s, t):
        X, Y = 760., 4000.; H = 3050.; g = s.wind(t); u = np.linspace(0, 1, 70); k = np.clip((u - .40) / .60, 0, 1) ** 1.6; tr = np.stack([X + 58 + 26 * np.sin(u * 5) + 210 * k * (g - .25) + 16 * np.sin(2.1 * t) * k, Y - H * u + 60 * k * g], 1); s.fill(rib(tr, 36 - 24 * u), 2)
        s.fill([(X - 90, Y + 2700), (X - 66, Y - 1470), (X - 44, Y - 1540), (X - 14, Y - 1470), (X - 22, Y + 2700)], 2); s.fill(rib(np.array([(tr[0, 0] + 40, Y + 2700.), tuple(tr[0] + [0, -30])]), [46, 37]), 2)
        for y in (1220, 1252, 1284): i = int(y / H * 69); s.fill(rib(curve(np.array([(X - 90, Y - y + 22), ((X + tr[i, 0]) / 2, Y - y - 8), (tr[i, 0] + 32, Y - y + 16)], float), 8), 16), 2)
        s.fill(rib(bend(np.array([X - 80, Y - 1240]), 2.3 + .12 * np.sin(1.6 * t), 1, 210, -.7), np.linspace(13, 6, 16)), 2); d0 = np.gradient(tr, axis=0); done = []  # the loose end of the tie
        for v in s.tw:
            P, D = (tr, d0) if v['on'] < 0 else done[v['on']]; i = min(len(P) - 1, int(v['u'] * (len(P) - 1))); g1 = s.wind(t - .2, v['ph'] * .12); p = bend(P[i], np.arctan2(D[i, 1], D[i, 0]) + v['a'] + .07 * (g1 - .5), 1, v['L'], v['sag'] + .22 * (g1 - .4)); d = np.gradient(p, axis=0); done.append((p, d)); s.fill(rib(p, np.linspace(15 - 6 * v['z'], 5, 16)), 2)
            for w, a, k, fx, l, ph in v['lf']: q = min(14.99, w * 15); a0 = int(q); b = p[a0] * (1 - q + a0) + p[a0 + 1] * (q - a0); y = rot(np.arctan2(d[a0, 1], d[a0, 0]) + a + .22 * (g1 - .5) + .11 * np.sin(3.3 * t + ph)); x = np.array([-y[1], y[0]]) * fx * (.85 + .15 * np.sin(2.3 * t + ph)); s.fill(b + (s.lf[:, :1] * x + s.lf[:, 1:] * y) * 178 * k, l)

class aloe(Window):
    """an aloe in its pot on the window sill, the plant of the bitter medicine: stiff toothed leaves that hardly move, and one tall flower that sways"""
    seed = 4; STEP = 4300; LAY = ((.62, 2.), (.62, 2.6), (.62, 2.2), (1., 2.))
    def build(s): r = s.r; s.lv = [dict(a=a, L=L * r.uniform(.93, 1.05), w=w, sag=sg, l=i % 3, ph=r.uniform(0, 6)) for i, (a, L, w, sg) in enumerate(((-84, 1150, 150, -.55), (84, 1080, 150, .55), (-62, 1330, 165, -.42), (64, 1290, 165, .46), (-41, 1420, 170, -.30), (43, 1450, 170, .28), (-22, 1500, 165, -.22), (21, 1380, 165, .24), (-5, 1180, 150, .12)))]
    def piece(s, t):
        X, Y = 850., 3000.; g = s.wind(t)
        for v in s.lv:
            p = bend(np.array([X + v['a'] * 1.7, Y + 30]), np.radians(v['a'] - 90) + .022 * (g - .5) + .010 * np.sin(2.4 * t + v['ph']), 1, v['L'], v['sag'] + .05 * (g - .5), 40); u = np.linspace(0, 1, 40); w = v['w'] * (1 - u ** 1.7) ** .8 * (.82 + .3 * np.sin(np.pi * np.clip(u * 1.2, 0, 1))) + 3; s.fill(rib(p, w), v['l'])
            d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1)
            for i in range(3, 37, 2):
                for sd in (-1, 1): e = p[i] + nn[i] * sd * w[i] / 2; s.fill([e - d[i] * 15, e + nn[i] * sd * 26 + d[i] * 20, e + d[i] * 17], v['l'])
        u = np.linspace(0, 1, 50); st = np.stack([X + 30 + 330 * u ** 1.5 + (190 * (g - .4) + 24 * np.sin(1.9 * t)) * u ** 2.2, Y - 2580 * u + 30 * u * g], 1); s.fill(rib(st, 32 - 17 * u), 3); d = np.gradient(st, axis=0)
        for i in range(38):  # the flowers hang along the top, the youngest still closed
            w = i / 37; j = int(32 + 17 * w); sd = 1 if i % 2 else -1; an = np.arctan2(d[j, 1], d[j, 0]) + sd * (2.35 - 1.7 * w ** 1.6) + .10 * np.sin(2.7 * t + i) * (1 - w) + .1 * (g - .5); L = 176 - 110 * w; p = bend(st[j] + rot(an) * 6, an, 1, L, sd * .35 * (1 - w), 8); s.fill(rib(p, np.array([10, 22, 31, 36, 37, 36, 32, 20]) * (1 - .35 * w)), 3)
        s.fill([(X - 390, Y), (X + 390, Y), (X + 378, Y + 128), (X - 378, Y + 128)], 3); s.fill([(X - 335, Y + 120), (X + 335, Y + 120), (X + 245, Y + 640), (X - 245, Y + 640)], 3); s.fill([(-800, Y + 640), (s.PW + 800, Y + 640), (s.PW + 800, Y + 720), (-800, Y + 720)], 3)

class dates(Window):
    """the top of a date palm close by: long fronds and two bunches heavy with dates"""
    seed = 6; STEP = 4200; LAY = ((.8, 2.), (.72, 3.2), (1., 2.))
    def build(s):
        r = s.r; s.fr = [dict(a=a, L=L, sag=sg, l=l, ph=r.uniform(0, 6.3)) for a, L, sg, l in ((2.86, 2350, -.95, 1), (2.52, 2500, -.75, 0), (2.08, 2250, -.25, 1), (3.35, 2000, -1.25, 0))]; s.bu = []
        for x, y, L, n in ((-600, 560, 860, 10), (-1090, 380, 720, 9)): s.bu.append(dict(x=x, y=y, L=L, st=[dict(a=np.pi / 2 + (i / (n - 1) - .5) * 1.35 + r.uniform(-.05, .05), L=L * r.uniform(.72, 1.04), ph=r.uniform(0, 6.3), d=[(k, r.choice([-1, 1]), r.uniform(-.3, .3)) for k in np.arange(.34, 1.01, .11)]) for i in range(n)], ph=r.uniform(0, 6)))
        a = np.linspace(0, 2 * np.pi, 14); s.ov = np.stack([np.cos(a), np.sin(a)], 1)
    def piece(s, t):
        C = np.array([2380., 330.]); g = s.wind(t); C = C + [18 * g, 8 * g]; s.fill(rib(np.array([C + [60, 0], C + [130, 1500], C + [230, 4300]]), [330, 250, 270]), 2)
        for f in s.fr:
            g1 = s.wind(t - .2, f['ph'] * .3); N = 44; p = bend(C, f['a'] + .07 * (g1 - .5), 1, f['L'], f['sag'] - .26 * (g1 - .45) - .03 * np.sin(1.8 * t + f['ph']), N); s.fill(rib(p, np.linspace(38, 7, N)), 2); d = np.gradient(p, axis=0); an = np.arctan2(d[:, 1], d[:, 0])
            for i in range(7, N):
                k = i / N; L = 520 * np.sin(np.pi * min(1, .14 + .80 * k ** .8)) ** .7
                for sd in (-1, 1): a = an[i] + sd * (.95 - .62 * k ** 2) + .05 * np.sin(4.6 * t + i * .5 + f['ph'] + sd) * (.3 + g1); b = bend(p[i], a, 1, L, .28 * np.cos(a), 6); s.fill(rib(b, [16, 27, 30, 26, 17, 3]), f['l'])
        for b in s.bu:
            sw = .085 * (g - .5) + .05 * np.sin(1.25 * t + b['ph']); top = C + [b['x'], b['y']]; top = top + [-np.sin(sw) * 500, 0]; s.fill(rib(curve(np.array([C, C + [b['x'] * .55, b['y'] * .02 - 40], C + [b['x'] * .93, b['y'] * .42], top]), 14), 32), 2)
            for v in b['st']:
                p = bend(top, v['a'] + sw + .02 * np.sin(2.2 * t + v['ph']), 1, v['L'], -(v['a'] - np.pi / 2) * .75, 12); s.line(p, 8, 2)
                for k, sd, w in v['d']: i = min(11, int(k * 11)); e = p[i]; y = rot(v['a'] + sw + w); x = np.array([-y[1], y[0]]); s.fill(e + x * sd * 24 + (s.ov[:, :1] * x * 23 + s.ov[:, 1:] * y * 37), 2)

class reeds(Window):
    """tall reeds: the old dictionaries name their rustle in the wind when they explain the word waswas"""
    seed = 9; STEP = 4000; REACH = 5600
    def build(s): r = s.r; s.st = [dict(x=x, H=H, ln=ln, ph=r.uniform(0, 6.3), l=i % 2, sd=1 if i % 2 else -1) for i, (x, H, ln) in enumerate(((180, 3900, .02), (420, 3300, .10), (660, 4300, .05), (930, 2750, .16), (-60, 2950, -.04), (1990, 3500, -.06)))]; s.pl = r.uniform(0, 1, (60, 3))
    def piece(s, t):
        Y = 4300.
        for v in s.st:
            g = s.wind(t, v['x'] / 1500 + v['ph'] * .12); u = np.linspace(0, 1, 60); H = v['H']; p = np.stack([v['x'] + v['ln'] * H * u ** 1.5 + (.105 * H * g + 26 * np.sin(1.8 * t + v['ph'])) * u ** 2, Y - H * u + .03 * H * g * u ** 2], 1); s.fill(rib(p, (28 - 15 * u) * np.clip(u / .2, .05, 1)), 2); d = np.gradient(p, axis=0); an = np.arctan2(d[:, 1], d[:, 0])
            for j, k in enumerate(np.arange(.10, .84, .105)):
                i = int(k * 59); sd = v['sd'] * (1 if j % 2 else -1); L = 1020 * (1 - .45 * abs(k - .45) * 1.6); a = an[i] + sd * .42 + .10 * (g - .5); b = bend(p[i], a, 1, L, (1.55 if sd > 0 else -1.15) + .55 * (g - .4) + .09 * np.sin(2.6 * t + j + v['ph']), 22); w = 50 * np.array([np.sin(np.pi * min(1, .22 + .80 * q ** .7)) ** .8 for q in np.linspace(0, 1, 22)]) + 3; s.fill(rib(b, w), v['l'])
                s.fill(rib(p[max(0, i - 1):i + 2], 40), 2)
            for a0, a1, a2 in s.pl:  # the plume, all of it leaning with the wind
                i = int(47 + 12 * a0); a = an[i] + (a1 - .5) * 1.1 * (1.15 - a0) + .30 * g; s.fill(rib(bend(p[i], a, 1, (330 - 150 * a0) * (.6 + .5 * a2), .9 * g + .25 + .1 * np.sin(3 * t + a2 * 6), 9), [5, 12, 17, 20, 21, 19, 16, 11, 3]), v['l'])

class wheat(Window):
    """ripe wheat: long stalks, heavy ears with their beards, the wind goes through them in waves"""
    seed = 3; STEP = 3300; REACH = 5200
    def build(s): r = s.r; s.st = [dict(x=x, H=H, ln=ln, nod=nd, ph=r.uniform(0, 6.3), l=i % 2, k=r.uniform(.92, 1.1)) for i, (x, H, ln, nd) in enumerate(((60, 3350, .03, .9), (330, 2500, .07, 1.0), (620, 3000, .05, .75), (940, 2050, .10, 1.1), (1900, 2700, -.02, .8), (2160, 3300, -.05, .7), (1640, 1700, .02, .95)))]
    def piece(s, t):
        Y = 3700.
        for v in s.st:
            g = s.wind(t, v['x'] / 900.); u = np.linspace(0, 1, 60); H = v['H']; p = np.stack([v['x'] + v['ln'] * H * u ** 1.5 + (.12 * H * (g - .15) + 18 * np.sin(2.1 * t + v['ph'])) * u ** 2, Y - H * u + .04 * H * g * u ** 2], 1); s.fill(rib(p, (19 - 7 * u) * np.clip(u / .25, .05, 1)), 2); a = np.arctan2(*(p[-1] - p[-3])[::-1]); L = 740 * v['k']
            e = bend(p[-1], a, 1, L, v['nod'] * .62 + .30 * (g - .4), 13); d = np.gradient(e, axis=0); an = np.arctan2(d[:, 1], d[:, 0]); s.fill(rib(e, 15), 2)
            for i in range(13):
                z = 1 - .45 * (i / 12) ** 2 - .25 * (1 - min(1, i / 2))
                for sd in ((-1, 1) if i < 12 else (0,)):
                    q = an[i] + sd * .52; y = rot(q); gr = 122 * z * v['k']; o = e[i] + np.array([-np.sin(an[i]), np.cos(an[i])]) * sd * 13; w = np.linspace(0, 1, 12); s.fill(rib(o + y * (gr * w)[:, None], 52 * z * np.sin(np.pi * w ** .85) ** .8 * v['k'] + 2), 2 if i % 2 else v['l'])
                    s.fill(rib(bend(o + y * gr * .9, an[i] + sd * (.20 + .012 * i) + .03 * np.sin(4 * t + i + v['ph']), 1, (610 - 22 * i) * v['k'], .10 * g - .05 * sd, 8), np.linspace(9, 3, 8)), 2)
            for k, sd, W in ((.38, 1, 760), (.62, -1, 640)): i = int(k * 59); s.fill(rib(bend(p[i], -np.pi / 2 + sd * .45 + .1 * g, 1, W, sd * 1.7 + .5 * (g - .4), 20), 44 * np.sin(np.pi * (.12 + .88 * np.linspace(0, 1, 20)) ** .8) ** .8 + 2), v['l'])

class calm(fig):
    """the same fig, shaken at first; the wind lies down while the film goes on (sakina: when what was shaking becomes calm)"""
    def build(s): super().build(); s.T = s.F['total'] if s.F else 60.; s.dawn = s.when('In the morning', .22)
    def wind(s, t, x=0.): q = float(ease((s.now / s.T - .05) / .75)); return .45 + (1.35 - 1.27 * q) * (super().wind(t, x) - .45) + .16 * (1 - q) * np.sin(4.1 * t - 2 * x)
    def palm(s, t, cy): s.now = t; s.fl = 1.3 - 1.15 * float(ease((t / s.T - .05) / .75)); s.tint((.875, .92, 1.03), (1., 1., 1.), float(ease((t - s.dawn + .8) / 2.6))); return super().palm(t, cy)  # moonlight until the line about the morning

class still(dates):
    """the same palm, tossing; then the wind stops in the middle of a movement, as the first line says it, and only later does it breathe again (sawm)"""
    def build(s): super().build(); s.a = s.when('wind stops', 0) + .75 * (s.when('Not a leaf', .035) - s.when('wind stops', 0)); s.b = s.when('hold back', .45); s.c = s.when('stomach', .85); s.T = s.F['total'] if s.F else 60.
    def palm(s, t, cy): s.tint((1.04, 1.025, .99), (.97, .935, .955), float(ease(t / s.T * 1.25 - .2))); lag = .55; u = s.a - lag * .5 + lag * .5 * (1 - np.exp(-(t - s.a + lag * .5) / (lag * .5))) if t > s.a - lag * .5 else t; return super().palm(1.5 * u + 3 + .22 * max(0, t - s.b) * ease((t - s.b) / 3) + .3 * max(0, t - s.c) * ease((t - s.c) / 2), cy)
    def wind(s, t, x=0.): return .5 + 1.25 * (super().wind(t, x) - .5)

class arch(Window):
    """the window of an old house from inside: the light falls on the sheet in its own shape, bars across it, a jasmine twig outside. The wall keeps still"""
    STEP = 4100; seed = 12; LAY = ((.78, 2.4), (.8, 2.8), (.9, 2.))
    def build(s):
        r = s.r; s.tw = [dict(p=(x, y), a=a, L=L, sag=sg, ph=r.uniform(0, 6)) for x, y, a, L, sg in ((2250, 520, 2.75, 1500, -.75), (2300, 1250, 2.95, 1050, -.9), (2240, 80, 2.45, 1300, -.5))]
        s.day = s.when('Some scholars', .48); s.lf = curve(np.array([(0, 0), (.16, .22), (.21, .48), (.12, .82), (0, 1), (-.12, .82), (-.21, .48), (-.16, .22), (0, 0)], float), .05)
    def palm(s, t, cy): s.tint((.865, .915, 1.035), (1., 1., 1.), float(ease((t - s.day + .3) / 2.4))); return super().palm(t, cy)  # moonlight as long as the night guard speaks
    def piece(s, t):
        s.flip = 0; K = .16; Q = lambda P: np.stack([np.asarray(P, float)[:, 0] - K * (np.asarray(P, float)[:, 1] - 2000), np.asarray(P, float)[:, 1]], 1); a, b, y0, y1 = 290., 1950., 1420., 3760.; m = (a + b) / 2; w = (b - a) / 2; H = 1130.
        th = np.linspace(0, 1, 40); L = np.stack([a + w * (1 - np.cos(th * np.pi / 2) ** 1.0) * 1.0, y0 - H * np.sin(th * np.pi / 2) ** .92], 1); Rr = np.stack([2 * m - L[::-1, 0], L[::-1, 1]], 1); hole = np.vstack([[(a, y1)], L, Rr, [(b, y1)]]); lo, hi = -40., s.STEP - 40.
        out = np.array([(-1500., lo), (3900., lo), (3900., hi), (-1500., hi)]); cv2.fillPoly(s.M[0], [s.q(Q(out)), s.q(Q(hole))], 255, cv2.LINE_AA, 4)
        for x in (a + w * 2 / 3, a + w * 4 / 3): y = np.interp(x, np.r_[L[:, 0], Rr[:, 0]], np.r_[L[:, 1], Rr[:, 1]]); s.fill(Q([(x - 19, y - 20), (x + 19, y - 20), (x + 19, y1 + 20), (x - 19, y1 + 20)]), 1)
        for y in (y0, y0 + 780, y0 + 1560): s.fill(Q([(a - 10, y - 19), (b + 10, y - 19), (b + 10, y + 19), (a - 10, y + 19)]), 1)
        for v in s.tw:
            g = s.wind(t, v['ph'] * .2); p = bend(Q([v['p']])[0], v['a'] + .09 * (g - .5), 1, v['L'], v['sag'] - .22 * (g - .4), 40); s.fill(rib(p, np.linspace(17, 6, 40)), 2); d = np.gradient(p, axis=0)
            for j in range(4, 40, 4):
                for sd in (-1, 1): an = np.arctan2(d[j, 1], d[j, 0]) + sd * .95 + .10 * np.sin(2.7 * t + j + sd + v['ph']); y = rot(an); x = np.array([-y[1], y[0]]) * (.8 + .2 * np.sin(1.9 * t + j)); s.fill(p[j] + (s.lf[:, :1] * x + s.lf[:, 1:] * y) * (235 - 2.6 * j), 2)
            for sd in (-.5, 0, .5):  # the flowers at the tip: five narrow petals on a thin tube
                y = rot(np.arctan2(d[-1, 1], d[-1, 0]) + sd + .06 * np.sin(2.2 * t + sd * 5)); c = p[-1] + y * 150; s.line([p[-1], c], 9, 2)
                for k in range(5): e = rot(k * 1.2566 + sd * 3 + v['ph']); f = np.array([-e[1], e[0]]) * .8; s.fill(c + (s.lf[:, :1] * f + s.lf[:, 1:] * e) * 74, 2)

class rain(Window):
    """a tall plain window: white noon, hot air trembling over the sill; at the line about the rain the first drops land on the glass, then they run, and the light turns cool (ramadan)"""
    seed = 21
    def build(s):
        r = s.r; s.T = s.when('a rain at the end', .58); s.dr = np.stack([r.uniform(-300, s.PW + 300, 1100), r.uniform(-400, s.PH + 2600, 1100), 9 + 25 * r.uniform(0, 1, 1100) ** 2.2, s.T + 9 * r.uniform(0, 1, 1100) ** .8 - .1, r.uniform(.8, 1.15, 1100)], 1); s.cell = 2600; n = int((s.PH + 5200) // s.cell) + 1; s.ln = r.uniform(0, 1, (n, 11, 8))
        s.n1, s.n2 = (r.standard_normal((26, 14)).astype(np.float32) for _ in range(2))
    def haze(s, t, h, w, y0):  # hot air: soft wisps that rise
        def f(n, v, cx, cy, k): y, x = np.mgrid[0:h // 4 + 1, 0:w // 4 + 1].astype(np.float32); y = y * 4 * s.SC + y0; x = x * 4 * s.SC; return cv2.remap(n, ((x + 60 * np.sin(y / 340 + t * k)) / cx) % 14, ((y + v * t) / cy) % 26, cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)
        return cv2.resize(np.clip(.5 + .5 * f(s.n1, 520, 190., 900., 1.3) + .35 * f(s.n2, 760, 110., 640., 1.9), 0, 1.2), (w, h), interpolation=cv2.INTER_LINEAR)
    def palm(s, t, cy):
        s.y0 = y0 = int(max(0, cy - 3100) // s.SC) * s.SC; h, w = int(min(s.PH + 2600 - y0, 6400) + 2 * s.SO) // s.SC, (s.PW + 2 * s.SO) // s.SC; s.flip = 0; s.at = np.zeros(2); s.M = [np.zeros((h, w), np.uint8) for _ in range(3)]; q = float(ease((t - s.T) / 9)); hot = 1 - float(ease((t - s.T + 1) / 5)); lo, hi = y0 - 600, y0 + 6900; yy = np.arange(lo, hi, 60.); wob = 8 * hot * np.sin(yy / 47 + 5 * t) * np.sin(yy / 210 - 1.7 * t)
        for x in (140, 1840): s.fill(rib(np.stack([x + wob, yy], 1), 74))
        for k in range(int(lo // 1500), int(hi // 1500) + 1): xx = np.arange(-500, s.PW + 520, 60.); s.fill(rib(np.stack([xx, 700 + 1500 * k + .10 * (xx - 1100) + 7 * hot * np.sin(xx / 43 + 4 * t)], 1), 58))
        if t > s.T - .2:
            def drop(x, y, a, b, e=1.):  # a drop is a small lens: dark rim, a bright heart a little lower
                p = s.q([x, y]); cv2.ellipse(s.M[1], tuple(int(v) for v in p), (int(a / s.SC * 16), int(b / s.SC * 16)), 4, 0, 360, int(255 * e), -1, cv2.LINE_AA, 4); p = s.q([x + a * .10, y + b * .22]); cv2.ellipse(s.M[2], tuple(int(v) for v in p), (int(a * .52 / s.SC * 16), int(b * .56 / s.SC * 16)), 4, 0, 360, int(255 * e), -1, cv2.LINE_AA, 4)
            for x, y, a, t0, k in s.dr[(s.dr[:, 1] > lo) & (s.dr[:, 1] < hi) & (s.dr[:, 3] < t)]: g = 1 + .5 * np.exp(-(t - t0) / .09) if t > t0 else 0; drop(x, y, a * g, a * k * 1.12 / g ** .5)
            for i in range(max(0, int(lo // s.cell) - 1), min(len(s.ln), int(hi // s.cell) + 1)):
                for j, (a, b, c, d, e, f, u, v) in enumerate(s.ln[i]):
                    P = 6 + 7 * a; n = int((t - s.T - 1.2 - P * b) // P); tau = t - s.T - 1.2 - P * b - n * P
                    if n < 0: continue
                    xs, ys = 200 * j + 180 * c - 60, i * s.cell + 2400 * d - 900; V = 340 + 420 * e; Y = lambda z: V * (z + .55 * np.sin(1.9 * z + 6 * f) / 1.9 - .55 * np.sin(6 * f) / 1.9); X = lambda y: xs + 22 * np.sin(y / 230 + 6 * u) + 11 * np.sin(y / 90 + 6 * v); L = Y(tau); sz = 24 + 12 * u; al = float(np.clip((3000 - L) / 500, 0, 1))
                    if al <= 0: continue
                    yt = np.linspace(max(0, L - 1500), L, 40); tr = np.stack([X(yt), ys + yt], 1); cv2.fillPoly(s.M[1], [s.q(rib(tr, np.linspace(5, sz * 1.0, 40)))], int(120 * al), cv2.LINE_AA, 4); cv2.fillPoly(s.M[2], [s.q(rib(tr, np.linspace(1, sz * .5, 40)))], int(90 * al), cv2.LINE_AA, 4)
                    for m in range(int(max(0, L - 1300) // 170) + 1, int(L // 170)): y = m * 170 + 60 * np.sin(m * 7.7 + 6 * v); drop(X(y) + 5, ys + y, 9 + 4 * np.sin(m * 3.1), 11 + 4 * np.sin(m * 3.1), al)
                    drop(X(L), ys + L, sz, sz * 1.35, al)
        A, D, B = (cv2.GaussianBlur(m, (0, 0), b).astype(np.float32) / 255 for m, b in zip(s.M, (2.2, .9, .8))); sh = A * (1 - .30 * q) + D * .85 * (1 - .5 * A) - B * 1.35 + .03 * q
        if hot > .01: sh = sh + .20 * hot * (s.haze(t, h, w, y0) - .2)
        s.tint((1.05, 1.03, .985), (.958, .975, 1.055), q)  # from white heat to a cool evening
        return sh, y0
