"""Kalima: what stands outside the window in the films of words_b.py. Every class takes (PW, PH, SC, SO) of write.py and gives palm(t, cy): the shadow (0..1; below 0 is light that falls on the sheet) round height cy and where that piece starts.
Everything is laid down in the sheet's own places and moved only by the wind and the hour, never by the camera. washing (a line with a shirt), reeds, wheat, river (light from moving water, and reeds), almond (in blossom), lamp (a flame behind a carved screen), moonlit (cypresses, no wind, dawn with the verse), rain (running down the glass), pane (a barred window, clouds before the sun), wire (birds that sit together)."""
import numpy as np, cv2, sys
from sketches import curve
def wind(t, x=0.): return .5 + .42 * np.sin(.8 * t - x) * np.sin(.33 * t + .8 - .4 * x) + .24 * np.sin(1.7 * t - 1.5 * x + .5)  # breath, gust, tremble; x is how far down the wind something stands
soft = lambda x: (lambda x: x * x * (3 - 2 * x))(np.clip(x, 0, 1))
M = sys.modules['__main__']; FILM = getattr(M, 'F', None) if hasattr(M, 'ROWS') or hasattr(M, 'frame') or hasattr(M, 'LINEN') else None

class Win:
    BLUR = 2.1; PAD = 0
    def __init__(s, PW, PH, SC, SO): s.PW, s.PH, s.SC, s.SO = PW, PH, SC, SO; s.w = (PW + 2 * SO) // SC; s.paper = np.array(M.LINEN) if hasattr(M, 'LINEN') else np.ones(3); s.rest()
    def rest(s): pass
    def tint(s, c):  # the colour of the hour: paper and the pale glow under the English words take it together
        if hasattr(M, 'LINEN'): M.LINEN[:] = s.paper * np.array(c, np.float32)
    def q(s, P): return np.int32(np.round((np.asarray(P, float) - (0, s.y0) + s.SO) / s.SC * 16))
    def poly(s, P, v=255): cv2.fillPoly(s.m, [s.q(P)], int(v), cv2.LINE_AA, 4)
    def line(s, a, b, w, v=255): cv2.line(s.m, tuple(int(x) for x in s.q(a)), tuple(int(x) for x in s.q(b)), int(v), max(1, int(round(w / s.SC))), cv2.LINE_AA, 4)
    def path(s, P, w, v=255): cv2.polylines(s.m, [s.q(P)], False, int(v), max(1, int(round(w / s.SC))), cv2.LINE_AA, 4)
    def stem(s, P, w):  # a stem whose foot is lost in the dimness below
        n = len(P); w = np.broadcast_to(w, (n,)); e = n // 4
        for i in range(e): s.ribbon(P[i:i + 2], w[i:i + 2], 255 * soft((i + .5) / e))
        s.ribbon(P[e:], w[e:])
    def dot(s, p, r, v=255): cv2.circle(s.m, tuple(int(x) for x in s.q(p)), int(r / s.SC * 16), int(v), -1, cv2.LINE_AA, 4)
    def ribbon(s, P, w, v=255):  # a band whose width follows w along P
        d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; n = np.stack([-d[:, 1], d[:, 0]], 1) * np.asarray(w, float).reshape(-1, 1) * .5; s.poly(np.vstack([P + n, (P - n)[::-1]]), v)
    def palm(s, t, cy):
        s.y0 = int(max(0, cy - 4200) // s.SC) * s.SC; h = (min(s.PH + 2600 - s.y0, 8400) + 2 * s.SO) // s.SC; s.m = np.zeros((h, s.w), np.uint8); s.t, s.cy = t, cy; s.draw(t, cy - 3400, cy + 3400); return s.done(cv2.GaussianBlur(s.m, (0, 0), s.BLUR).astype(np.float32) / 255), s.y0
    def done(s, m): return m
    def span(s, a, b, step, up, down): return range(max(-1, int((a - down) // step)), int((b + up) // step) + 1)  # which ones of a row (one every step, reaching up above and down below their place) can be seen between a and b

def grow(foot, L, th):
    """a stem from its foot: th is its lean (0 = straight up) at every joint"""
    u = np.stack([np.sin(th), -np.cos(th)], 1); return foot + np.vstack([[0, 0], np.cumsum(u[:-1], 0)]) * L / (len(th) - 1)

class washing(Win):
    STEP = 2480
    def cloth(s, a, b, L, t, ph, cut, v=214):
        """a cloth pegged at a and b; cut gives its outline as (across -1..1, down 0..1); it swings, billows, and the hem comes last"""
        a, b = np.array(a, float), np.array(b, float); c, h = (a + b) / 2, (b - a) / 2; g = lambda d: wind(t - .55 * d, ph)
        def at(u, d):
            u, d = np.asarray(u, float), np.asarray(d, float); sw = .30 * g(d) - .02; r = d * L; x = c[0] + u * h[0] * (1 - .05 * np.sin(np.pi * np.clip(d, 0, 1))) + r * np.sin(sw * np.maximum(d, 0) ** .5) + 26 * d * np.sin(5.2 * d - 2.6 * t + ph + 1.4 * u); return np.stack([x, c[1] + u * h[1] + r * np.cos(sw * np.maximum(d, 0) ** .5) - 34 * d * np.maximum(0, g(d)) * (1 + u * .5) + 16 * d * np.sin(3.1 * u + 2.1 * t + ph)], -1)
        P = np.array(cut, float); s.poly(at(P[:, 0], P[:, 1]), v); return at
    def draw(s, t, a, b):
        for k in s.span(a, b, s.STEP, 200, 2300):
            y = k * s.STEP + 380; r = np.random.default_rng(40 + k); ph = 2.1 * k; tl = -.05 if k % 2 else .045; dip = 16 * np.sin(1.1 * t + k)
            X = np.linspace(-500, s.PW + 500, 60); Y = lambda x: y + tl * (x - s.PW / 2) + (90 + dip) * (1 - ((x - s.PW / 2) / 1600) ** 2); s.path(np.stack([X, Y(X)], 1), 13)
            for kind, x, w, L in ((('cloth', 170, 520, 1150), ('cloth', 1130, 700, 1330), ('cloth', 1900, 340, 640)), (('cloth', 700, 760, 900), ('cloth', 1690, 660, 1050)), (('cloth', 330, 340, 620), ('cloth', 960, 560, 980), ('cloth', 1770, 640, 1240)))[k % 3]:  # sheets and towels only: a long shirt could be taken for the man the words are about
                A, B = (x - w * .5, Y(x - w * .5)), (x + w * .5, Y(x + w * .5)); p = ph + x / 900
                if kind == 'cloth':
                    at = s.cloth(A, B, L, t, p, [(u, 0) for u in np.linspace(-1, 1, 12)] + [(1, d) for d in np.linspace(.1, 1, 12)] + [(u, 1) for u in np.linspace(1, -1, 14)] + [(-1, d) for d in np.linspace(.9, .1, 10)])
                    for u in (-.78, -.3, .22, .7): D = np.linspace(.02, .96, 16); s.ribbon(at(u + .10 * np.sin(3 * D + u * 5), D), 6 + 26 * D, 246)
                    s.ribbon(at(np.linspace(-1, 1, 14), np.full(14, .955)), 16, 250)
                elif kind == 'shirt':  # an old long shirt: neck, sleeves that hang, skirt that widens
                    at = s.cloth(A, B, L, t, p, [(-1, 0), (-.42, -.015), (-.26, .035), (0, .06), (.26, .035), (.42, -.015), (1, 0), (.98, .1), (.90, .22), (.92, .5), (1.06, .8), (1.16, 1)] + [(u, 1.) for u in np.linspace(1.1, -1.1, 13)] + [(-1.16, 1), (-1.06, .8), (-.92, .5), (-.90, .22), (-.98, .1)])
                    for sd in (-1, 1):
                        D = np.linspace(0, 1, 14); g = wind(t - .3 - .4 * D, p + sd); C = at(np.full(14, sd * .93), D * .04) + np.stack([sd * (70 + 120 * np.sin(1.2 * D)) * D ** .6 + 250 * g * D ** 1.7, 700 * L / 1450 * D - 90 * g * D ** 2], 1); s.ribbon(C, 205 - 75 * D, 226)
                    for u in (-.55, -.1, .45): D = np.linspace(.3, .97, 14); s.ribbon(at(u * (1 + .25 * D) + .07 * np.sin(4 * D + u * 4), D), 4 + 26 * (D - .3), 246)
                    s.ribbon(at(np.zeros(8), np.linspace(.06, .3, 8)), 14, 252); s.ribbon(at(np.linspace(-1.1, 1.1, 14), np.full(14, .965)), 14, 250)
                else:
                    for u0 in (-.52, .5): at = s.cloth(A, B, L, t, p + u0, [(u0 - .3, 0), (u0 + .3, 0), (u0 + .27, .5), (u0 + .30, .72), (u0 + .62, .86), (u0 + .66, .97), (u0 + .4, 1.02), (u0 - .06, .98), (u0 - .27, .84), (u0 - .26, .5)], 232)
                for px in ((x - w * .47, x + w * .47) if kind != 'sock' else (x - w * .40, x - w * .12, x + w * .12, x + w * .40)): yy = Y(px); s.poly([(px - 13, yy - 44), (px + 13, yy - 44), (px + 17, yy + 40), (px - 17, yy + 40)])

class reeds(Win):
    """tall reeds, the plant the pen is cut from: jointed stems, long leaves that stream with the wind, a plume"""
    STEP, H, N, BASE = 2500, 3700, 5, .9
    def rest(s):
        r = np.random.default_rng(5); s.P = [[dict(x=x + r.uniform(-60, 60), y=r.uniform(-300, 560), H=s.H * r.uniform(.9, 1.06), th=r.uniform(-.06, .10), ph=r.uniform(0, 1.2), sd=r.permutation(2), k=r.uniform(.85, 1.15), seed=int(r.integers(1e6))) for x in xs] for xs in ((1240, 1520, 1730, 2010), (180, 420, 690, 980), (900, 1430, 1660, 1960), (240, 520, 760, 1300))]
    def done(s, m): return .86 * m
    def leaf(s, p, th, L, w, g, t, ph, v=235):
        n = 16; u = np.linspace(0, 1, n); a = th + (1.55 * np.sign(th - .2 * g + 1e-6) if abs(th) > 2 else 0); droop = (1.5 if th > 0 else -1.0) * u ** 1.4 + .95 * g * u ** .8 + .12 * u * np.sin(3.3 * t + ph + 2.5 * u); s.ribbon(grow(p, L, a + droop), w * np.sin(np.pi * np.clip(.06 + .94 * u ** .75, 0, 1)) ** .8 + 1.5, v)
    def draw(s, t, a, b):
        for k in s.span(a, b, s.STEP, 900, s.H + 900):
            for c in s.P[k % len(s.P)]:
                g = wind(t, c['x'] / 1500 + c['ph'] * .6); n = 40; u = np.linspace(0, 1, n); foot = np.array([c['x'], k * s.STEP + c['y'] + c['H']]); th = c['th'] + (.05 + .24 * g * s.BASE) * c['k'] * u ** 1.5 + .02 * u * np.sin(2.6 * t + c['ph'] * 5); P = grow(foot, c['H'], th); s.stem(P, 30 - 17 * u); r = np.random.default_rng(c['seed'])
                for j, i in enumerate(range(6, 36, 4)): s.ribbon(np.array([P[i] - (P[i + 1] - P[i]) * .06, P[i] + (P[i + 1] - P[i]) * .06]), 42 - 17 * u[i]); sd = 1 if (j + c['sd'][0]) % 2 else -1; s.leaf(P[i], th[i] + sd * r.uniform(.42, .60), r.uniform(720, 1060) * (1 - .25 * u[i]), 50, g, t, c['ph'] * 9 + j)
                top, d = P[-1], th[-1]  # the plume: hairs that leave the stem close together and all fall to the lee
                for i in range(74): z = i / 73; p = P[-1] + (P[-1] - P[-2]) / np.linalg.norm(P[-1] - P[-2]) * 470 * z * .86 + (40 * z * z * (1 + g), 0); sd = r.choice([-1, 1]); v = np.linspace(0, 1, 6); L = 250 * np.sin(np.pi * (.12 + .80 * (1 - z))) ** .8 * r.uniform(.7, 1.1); s.ribbon(grow(p, L, d + sd * r.uniform(.12, .5) + (.5 + .8 * g) * v + .1 * np.sin(4 * t + i) * v), 13 * (1 - v) + 3, 216)

class wheat(Win):
    """ripe ears: the fuller they are the lower they bow. The wind goes through them as one slow wave"""
    STEP, H = 2500, 3500
    def done(s, m): return .84 * m
    def rest(s):
        r = np.random.default_rng(9); s.P = [[dict(x=x + r.uniform(-50, 50), y=y + r.uniform(-90, 90), H=s.H * r.uniform(.95, 1.05), nod=r.uniform(1.9, 2.4), th=r.uniform(-.04, .06), ph=r.uniform(0, .5), seed=int(r.integers(1e6))) for x, y in xs] for xs in (((-150, 1650), (170, 620), (560, 1500), (930, 260), (1220, 1080), (1560, 1940), (1720, 640)), ((-60, 480), (330, 1300), (720, 200), (880, 2050), (1300, 900), (1660, 260), (1830, 1450)))]
    def draw(s, t, a, b):
        for k in s.span(a, b, s.STEP, 500, s.H + 2400):
            for c in s.P[k % len(s.P)]:
                g = wind(.8 * t, c['x'] / 1100 + c['ph']) * .8; n = 72; u = np.linspace(0, 1, n); foot = np.array([c['x'], k * s.STEP + c['y'] + c['H']]); bow = soft((u - .83) / .17); th = c['th'] + (.03 + .13 * g) * u ** 1.6 + (c['nod'] + .22 * g + .05 * np.sin(1.9 * t + 6 * c['ph'])) * bow; P = grow(foot, c['H'], th); s.stem(P, 21 - 9 * u); r = np.random.default_rng(c['seed'])
                for i, sd in ((26, 1), (44, -1)): v = np.linspace(0, 1, 16); s.ribbon(grow(P[i], 700, th[i] + sd * (.35 + 1.5 * v ** 1.5) + .5 * g * v + .1 * v * np.sin(2.4 * t + i)), 38 * np.sin(np.pi * (.05 + .95 * v ** .7)) + 1.5, 235)
                d = np.array([np.sin(th[-1]), -np.cos(th[-1])]); m = np.array([-d[1], d[0]]); v = np.linspace(0, 1, 12); w = np.linspace(0, np.pi * 2, 14)  # the ear: two rows of grains like a plait, each with its long hair
                for i in range(11):
                    p = P[-1] + d * (i * 50 - 26); z = np.sin(np.pi * (.18 + .72 * i / 10)) ** .5 * 1.4
                    for sd in (-1, 1): e = d * .86 + m * sd * .52; o = p + m * sd * 13 * z + d * (25 if sd > 0 else 0); f = np.array([-e[1], e[0]]); s.ribbon(grow(o + e * 80 * z, 430 * (.7 + .3 * z), th[-1] + sd * .24 + (.16 - sd * .14) * v + .06 * v * np.sin(3.1 * t + i + sd)), 6 - 3 * v, 120); s.poly(o + e * (44 - 50 * np.cos(w))[:, None] * z + f * (18 * np.sin(w) * (1 + .4 * np.cos(w)))[:, None] * z)
                s.line(P[-1] - d * 10, P[-1] + d * 540, 15); s.poly(P[-1] + d * 11 * 50 + d * (40 - 66 * np.cos(w))[:, None] + m * (27 * np.sin(w))[:, None])

class river(reeds):
    """light thrown up by running water: bright threads that join and part; a few reeds stand in it"""
    STEP = 3300
    def rest(s): super().rest(); s.P = [[dict(c, sd=c['sd']) for c in p[:2]] for p in s.P]; s.LIGHT = np.full((8, 8), 1.01, np.float32); s.tint((.985, 1., 1.03))
    def done(s, m):
        h, w = m.shape; X, Y = np.meshgrid((np.arange(0, w, 3) * s.SC - s.SO).astype(np.float32), (np.arange(0, h, 3) * s.SC - s.SO + s.y0).astype(np.float32)); t = s.t; o = 0
        for k, f, a in ((1., 1., 1.), (1.9, 1.35, .55)):
            x, y = X / 520 * k, Y / 270 * k; x = x + .55 * np.sin(1.3 * y + .5 * t * f) + .3 * np.sin(2.3 * y - .8 * t * f + 1.1 * x); y = y + .5 * np.sin(1.1 * x - .6 * t * f + 1) + .28 * np.sin(2.6 * x + .9 * t * f)
            r = np.sin(1.5 * x + .35 * t * f) + np.sin(1.7 * y - .55 * t * f + .9 * np.sin(.8 * x)); o = o + a * np.exp(-(r / .20) ** 2) * (.55 + .45 * np.sin(.7 * x - .5 * y + .4 * t))
        o = cv2.resize(cv2.GaussianBlur(o.astype(np.float32), (0, 0), 1.2), (w, h), interpolation=cv2.INTER_CUBIC); return .95 * m - .66 * np.clip(o, 0, 1.3) * (1 - .75 * m)

class almond(Win):
    """one branch of an almond tree in flower, let in from one side and then from the other; now and then it gives a petal to the wind"""
    STEP = 2500
    def rest(s):
        s.B = []
        for seed in (4, 7):
            r = np.random.default_rng(seed); limb = curve(np.array([(2750, 1180), (2260, 960), (1800, 900), (1330, 700), (900, 640), (520, 430)], float), 20.); W = [(limb, np.linspace(66, 15, len(limb)), np.linspace(0, 1, len(limb)))]; fl = []; bud = []
            for j, (f, sd, L) in enumerate(((.24, 1, 760), (.33, -1, 900), (.47, 1, 820), (.60, -1, 760), (.72, 1, 560), (.83, -1, 480), (.90, 1, 330))):
                i = int(f * len(limb)); d = limb[i + 1] - limb[i]; a = np.arctan2(d[1], d[0]) + sd * r.uniform(.62, .88); v = np.linspace(0, 1, 26); tw = limb[i] + np.cumsum(np.stack([np.cos(a - sd * .55 * v), np.sin(a - sd * .55 * v)], 1), 0) * L / 26; W.append((tw, 27 - 18 * v, f + .3 * v)); n = int(L / 118)
                for q in range(n + 1): z = (q + .5 + r.uniform(-.2, .2)) / (n + .6); p = tw[int(z * 25)]; e = tw[min(25, int(z * 25) + 1)] - tw[max(0, int(z * 25) - 1)]; e = np.array([-e[1], e[0]]) / np.hypot(*e) * (1 if q % 2 else -1) * r.uniform(34, 72); (fl if r.uniform() < .80 else bud).append((p, p + e, f + .3 * z, r.uniform(66, 92), r.uniform(0, 6.3), r.uniform(.5, 1.), r.uniform(0, 6.3)))
                fl.append((tw[-1], tw[-1] + (tw[-1] - tw[-2]) * .8, f + .3, r.uniform(74, 92), r.uniform(0, 6.3), r.uniform(.75, 1.), r.uniform(0, 6.3)))
            for z in np.linspace(.55, .98, 6): p = limb[int(z * (len(limb) - 1))]; fl.append((p, p + (r.uniform(-20, 20), r.choice([-1, 1]) * 62), z, r.uniform(70, 90), r.uniform(0, 6.3), r.uniform(.6, 1.), r.uniform(0, 6.3)))
            s.B.append((W, fl, bud))
        a = np.linspace(-1, 1, 11); s.PETAL = np.vstack([[(.10, 0)], np.stack([.60 + .42 * np.cos(np.pi * a) * -1 + .02, .36 * np.sin(np.pi * a)], 1)[2:-2] * (1, 1), [(.94, 0)]])
        v = np.linspace(0, 1, 9); half = np.stack([.12 + .86 * v, .36 * np.sin(np.pi * v ** 1.25) ** .72], 1); s.PETAL = np.vstack([half, [(.90, 0)], (half * (1, -1))[::-1]])  # narrow at the heart, round and notched at the rim
    def flower(s, c, r, rot, sq, tl):
        R = np.array([[np.cos(tl), -np.sin(tl)], [np.sin(tl), np.cos(tl)]]) @ np.diag([1, sq])
        for i in range(5): a = rot + i * 2 * np.pi / 5; s.poly(c + (s.PETAL * r) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) @ R.T, 196)
        for i in range(9): a = rot + i * .7; s.line(c, c + R @ (np.array([np.cos(a), np.sin(a)]) * r * .40), 5, 250)
        s.dot(c, r * .15)
    def draw(s, t, a, b):
        for k in s.span(a, b, s.STEP, 900, 2600):
            W, fl, bud = s.B[k % 2]; y = k * s.STEP - 40; ph = 1.7 * k
            def at(p, z):
                p = np.asarray(p, float); z = np.expand_dims(np.asarray(z, float), -1) if np.ndim(z) else z; g = wind(t, ph) ; o = p + z ** 1.8 * np.array([70 * g + 16 * np.sin(2.1 * t + ph), 130 * (g - .5) + 26 * np.sin(1.5 * t + ph)]) + z ** 3 * np.array([10, 18]) * np.sin(3.4 * t + ph + 4 * z); o = o if k % 2 == 0 else (s.PW, 0) + o * (-1, 1); return o + (0, y)
            for p, w, z in W: s.ribbon(at(p, z), w)
            for p, c, z, r, rot, sq, tl in bud: P, C = at(p, z), at(c, z); s.line(P, C, 9); d = (C - P) / np.hypot(*(C - P)); s.ribbon(C + d * np.linspace(-8, 52, 8)[:, None], 36 * np.sin(np.linspace(.3, 3.0, 8)), 240)
            for p, c, z, r, rot, sq, tl in fl: P, C = at(p, z), at(c, z); s.line(P, C, 9); w = wind(t, ph + rot); s.flower(C, r, rot + .10 * w, sq * (.94 + .06 * np.sin(2.7 * t + tl)), tl + .16 * w)
            r = np.random.default_rng(70 + k)  # the petals it gives away
            for i in range(9):
                p, c, z, *_ = fl[int(r.integers(len(fl)))]; T = r.uniform(8.5, 11.5); u = (t / T + r.uniform()) % 1; q = u * T; w0, w1 = r.uniform(1.3, 2.1), r.uniform(0, 6.3); C = at(c, z) + (150 * q + 85 * np.sin(w0 * q + w1), 14 * q ** 2 + 165 * q + 34 * np.sin(2 * w0 * q + w1)); f = np.abs(np.cos(1.5 * w0 * q + w1)) * .8 + .2; al = min(1, q / .25, (T - q) / .8); s.poly(C + ((s.PETAL - (.55, 0)) * 84 * (1, f)) @ np.array([[np.cos(q * w0 + w1), np.sin(q * w0 + w1)], [-np.sin(q * w0 + w1), np.cos(q * w0 + w1)]]), 205 * al) if al > .05 else None

class rain(Win):
    """rain on the pane: beads that stay, and some that grow heavy, run a little, wait, and run on. Water bends the light, so each has a dark rim and a bright heart"""
    BLUR = 1.3; STEP = 2600
    def rest(s):
        r = np.random.default_rng(21); s.LIGHT = np.full((8, 8), 1.05, np.float32); s.tint((.955, .975, 1.02)); H = (s.PH + 2600 + 2 * s.SO) // s.SC; k = 4.; s.still = np.zeros((H, s.w), np.float32); s.runs = []
        dk, lt = np.zeros((H, s.w), np.uint8), np.zeros((H, s.w), np.uint8); s.y0 = 0
        for _ in range(H * s.w // 3300): p = np.array([r.uniform(-s.SO, s.PW + s.SO), r.uniform(-s.SO, H * s.SC - s.SO)]); s.bead(dk, lt, p, 7 + 25 * r.uniform() ** 2.9, r)
        s.still = s.mix(dk, lt)
        for y in range(-s.STEP, s.PH + 2600, s.STEP):
            for j in range(9): L = r.uniform(1900, 3300); n = 50; v = np.linspace(0, 1, n); x = r.uniform(-100, s.PW + 100) if j > 5 else 420 + 1360 * (j + r.uniform(.1, .9)) / 6; X = x + 26 * np.sin(7 * v + r.uniform(0, 6)) + 15 * np.sin(17 * v + r.uniform(0, 6)); s.runs.append((np.stack([X, y + r.uniform(0, s.STEP) + L * v], 1), r.uniform(8.5, 14.), r.uniform(), r.uniform(27, 40), r.uniform(0, 6.3), int(r.integers(1e6))))
    def bead(s, dk, lt, p, r, rg, st=1.):
        ax = (r * rg.uniform(.86, 1.05), r * rg.uniform(1., 1.28)); c = s.q(p); f = 16 / s.SC; a = rg.uniform(-14, 14); cv2.ellipse(dk, tuple(int(v) for v in c), (int(ax[0] * f), int(ax[1] * f)), a, 0, 360, 225, -1, cv2.LINE_AA, 4) if 0 else None
        o = lambda k, off: s.q(np.stack([p[0] + off[0] + ax[0] * k * np.cos(W), p[1] + off[1] + ax[1] * k * np.sin(W)], 1)); W = np.linspace(0, 2 * np.pi, 18); cv2.fillPoly(dk, [o(1.18, (0, 0))], int(230 * st), cv2.LINE_AA, 4); cv2.fillPoly(lt, [o(.62, (.16 * r, .26 * r))], int(255 * st), cv2.LINE_AA, 4)
    def mix(s, dk, lt): d, l = (cv2.GaussianBlur(x, (0, 0), b).astype(np.float32) / 255 for x, b in ((dk, 1.3), (lt, 1.5))); return d * 1.02 - l * 1.36
    def draw(s, t, a, b):
        s.l = np.zeros_like(s.m)
        for P, T, ph, r, w, seed in s.runs:
            if P[-1, 1] < a or P[0, 1] > b: continue
            c = t / T + ph; n = int(c); u = c - n; u = soft(min(1, u * 1.25)); u = u + .055 * np.sin(4 * np.pi * u * 1.5) * np.sin(np.pi * u); L = len(P) - 1; h = max(0., u * L); i = int(min(h, L - 1)); H = P[i] + (P[i + 1] - P[i]) * (h - i); rg = np.random.default_rng(seed + n); fade = float(soft((1.25 - (c - n) * 1.25) / .22)) if c - n > .8 else 1.
            tr = P[max(0, i - 26):i + 1]
            if len(tr) > 2:
                tr = np.vstack([tr, H[None]]); z = np.linspace(0, 1, len(tr))
                for j in range(len(tr) - 1): v = z[j] ** 1.1 * fade; s.ribbon(tr[j:j + 2], np.full(2, 9 + r * .85 * z[j]), 205 * v)
                m, s.m = s.m, s.l
                for j in range(len(tr) - 1): v = z[j] ** 1.1 * fade; s.ribbon(tr[j:j + 2] + (4, 0), np.full(2, 3 + r * .42 * z[j]), 225 * v)
                s.m = m
            for j in range(3, i, 5): s.bead(s.m, s.l, P[j] + rg.uniform(-8, 8, 2), rg.uniform(5, 12), rg, fade)
            g = float(soft((c - n) / .05)); s.bead(s.m, s.l, H, r * (.2 + .8 * g) * (1 + .05 * np.sin(5 * t + w)), np.random.default_rng(1), fade * g)
    def done(s, m): y = s.y0 // s.SC; b = s.still[y:y + m.shape[0]]; b = np.pad(b, ((0, m.shape[0] - len(b)), (0, 0))); r = s.mix(s.m, s.l); k = cv2.GaussianBlur((s.m > 30).astype(np.float32), (0, 0), 2); return b * (1 - k) + r

class pane(Win):
    """the sun through a barred window; clouds cross it, the bars grow faint and the sheet dims, and it all comes back clear. The last cloud is gone before the film ends"""
    STEP = 3900
    def rest(s):
        H = (s.PH + 2600 + 2 * s.SO) // s.SC; s.m = np.zeros((H, s.w), np.uint8); s.m[:] = 235; s.y0 = 0; sk = lambda P, y: np.stack([np.asarray(P, float)[:, 0] + .10 * np.asarray(P, float)[:, 1], y + np.asarray(P, float)[:, 1] - .07 * np.asarray(P, float)[:, 0]], 1); X0, X1, HH = -120, 2020, 3500
        for k in range(-1, s.PH // s.STEP + 2):
            y = k * s.STEP + 330; w = X1 - X0; c = (X0 + X1) / 2; u = np.linspace(0, 1, 30); arch = np.stack([c + w / 2 * np.cos(np.pi * u), 900 - 900 * np.sin(np.pi * u) ** .82 * (1 - .10 * np.cos(2 * np.pi * u) - .10)], 1); s.poly(sk(np.vstack([[(X1, HH)], arch, [(X0, HH)]]), y), 0)
            for i in range(1, 6): x = X0 + w * i / 6; s.ribbon(sk([(x, -60), (x, HH)], y), np.full(2, 50), 235)  # upright bars only: with bars across them they would make crosses
            for q in (X0 + w / 6, c, X1 - w / 6): s.dot(sk([(q, 480 + (0 if q == c else 130))], y)[0], 0.1, 0)
        s.bars = [cv2.GaussianBlur(s.m, (0, 0), b).astype(np.float32) / 255 for b in (3.2, 15.)]; s.LIGHT = np.full((8, 8), 1.09, np.float32)
    def draw(s, t, a, b): pass
    def done(s, m):
        h, w = m.shape; y = s.y0 // s.SC; A, B = (np.pad(x[y:y + h], ((0, max(0, h - len(x[y:y + h]))), (0, 0)), mode='edge') for x in s.bars); T = FILM['total'] if FILM else 60.; t = s.t
        X, Y = np.meshgrid(np.linspace(0, 1.5, 34), (np.arange(90) / 89. * h * s.SC + s.y0) / 2100.); d = X * .8 + Y * .16 - .19 * t; n = np.sin(2.1 * d + .6 * np.sin(1.7 * Y + .2 * t)) + .55 * np.sin(4.3 * d + 1.3 * Y + 1) + .3 * np.sin(8.1 * d - 2.2 * Y + .3 * t); c = soft((n + .25) / 1.25) * (1 - soft((t - T + 15) / 8)); c = cv2.resize(c.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
        return (A * (1 - c) + B * c) * (1 - .62 * c) + .62 * c

class lamp(Win):
    """night: one small flame behind a carved wooden screen. The flame never holds still, so the whole pattern leans and breathes with it, and the light is gold"""
    STEP = 2850
    def rest(s):
        h = s.STEP // s.SC; s.m = np.zeros((h, s.w), np.uint8); s.m[:] = 196; s.y0 = -s.SO; X0, X1, c, w = 60, 2140, 1100., 2080.; A = lambda y, r: np.vstack([[(c + r, y + 2300)], [(c + r * np.cos(a), y + 1000 - 960 * np.sin(a) ** .72 * (1 - .10 * abs(np.cos(a)))) for a in np.linspace(0, np.pi, 41)], [(c - r, y + 2300)]])
        s.poly(A(260, w / 2), 0); g = 172; Y0, Y1 = 300, 1290  # the screen fills the head of the arch: turned rods; under it the arch is open
        for j in range(-1, 8):
            y = 390 + j * g
            if y > Y1 + 10: continue
            for i in range(-7, 8):
                x = c + i * g
                for a, b in (((x, y), (x, y + g)),):  # turned rods standing upright, none across: with rods both ways the light was a grid full of crosses, and the words were hard to read on it
                    if b[1] > Y1 + 200: continue
                    a, b = np.array(a), np.array(b); v = np.linspace(0, 1, 15); s.ribbon(a + (b - a) * v[:, None], 15 + 21 * np.exp(-((v - .5) / .13) ** 2) + 9 * np.exp(-((v - .28) / .05) ** 2) + 9 * np.exp(-((v - .72) / .05) ** 2), 235)
        s.ribbon(np.array([(X0 - 60, Y1 + 90.), (X1 + 60, Y1 + 90)]), np.full(2, 66), 245); out = np.full_like(s.m, 196); m, s.m = s.m, np.zeros_like(s.m); s.poly(A(260, w / 2)); k = s.m.astype(np.float32) / 255; s.tile = cv2.GaussianBlur(m * k + out * (1 - k), (0, 0), 2.6).astype(np.float32) / 255
        y = (np.arange((s.PH + 2 * s.SO) // s.SC) * s.SC - s.SO)[:, None]; x = (np.arange(s.w) * s.SC - s.SO)[None]; f = ((y - 1500) / s.STEP + .5) % 1 - .5; s.LIGHT = (.86 + .33 * np.exp(-((x - 1100) / 780.) ** 2 - (f * s.STEP / 900.) ** 2)).astype(np.float32); s.tint((1., .93, .775))
    def flame(s, t): return .5 * np.sin(6.1 * t + 1.7 * np.sin(1.3 * t)) + .3 * np.sin(9.7 * t + 2 * np.sin(2.1 * t)) + .2 * np.sin(15.1 * t), np.sin(1.05 * t + .8 * np.sin(.43 * t)), .5 * np.sin(1.7 * t + 1) + .5 * np.sin(.61 * t)
    def draw(s, t, a, b): pass
    def done(s, m):
        f, sx, sy = s.flame(s.t); h, w = m.shape; o = np.zeros((h, w), np.float32); s.tint((1. + .012 * f, .93 + .014 * f, .775 + .012 * f))
        for k in range((s.y0 - s.SO) // s.STEP - 1, (s.y0 + h * s.SC) // s.STEP + 2):  # the pattern is thrown from the flame: it slides against the flame's lean and swells as the flame sinks
            y = (k * s.STEP - s.y0) / s.SC; z = 1 + .010 * sy + .004 * f; A = np.float32([[z, 0, (1 - z) * w / 2 + 5.5 * sx + 1.6 * f], [0, z, y + (1 - z) * len(s.tile) / 2 + 4 * sy]]); d = cv2.warpAffine(s.tile, A, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); on = cv2.warpAffine(np.ones_like(s.tile), A, (w, h), borderMode=cv2.BORDER_CONSTANT); o = np.where(on > .5, d, o)
        return o * (1 - .05 * f) - .16 * f

class moonlit(Win):
    """a still night: cypresses behind a garden wall, the moon, hardly a breath of wind; while the last verse is read the first light comes"""
    STEP, CALM = 3150, .22
    def rest(s):
        half = lambda v: (np.clip(v, 0, 1) ** .72 * np.clip(1.02 - v, 0, 1) ** .20) / .62; s.half = half; s.T = []
        for seed in (3, 8, 14, 21, 30):
            r = np.random.default_rng(seed); P = []
            for i in range(620):
                v = r.uniform() ** .72; sd = r.choice([-1, 1]); q = r.uniform() ** .33; L = r.uniform(.050, .092) * (.6 + .5 * v); P.append((sd * q * .94, v, L, r.uniform(-.05, .05) + sd * .16 * q, r.uniform(.012, .020) * (.6 + .55 * v), r.uniform(0, 6.3)))
            s.T.append((sorted(P, key=lambda e: -e[1]), r.uniform(0, 6.3)))
        s.LIGHT = np.full((8, 8), 1.045, np.float32); s.hour(0)
    def hour(s, t):
        k = 0.
        if FILM and FILM.get('recite'): k = float(soft((t - FILM['recite'][3] - .6) / (FILM['total'] - FILM['recite'][3] - 2.2)))
        a, b, c = np.array([.862, .912, 1.]), np.array([.965, .925, .945]), np.array([1.02, .985, .925]); s.tint(a + (b - a) * 2 * k if k < .5 else b + (c - b) * (2 * k - 1))
    def tree(s, x0, y, HT, WD, T, g):  # tip at y, foot at y + HT
        P, q = T; n = 60; v = np.linspace(0, 1, n); bend = lambda v: HT * .10 * g * (1 - np.asarray(v)) ** 1.7; lump = lambda v: 1 + .07 * np.sin(17 * v + q) + .05 * np.sin(31 * v + 2 * q); c = np.stack([x0 + bend(v), y + v * HT], 1); w = s.half(v) * WD * .80 * lump(v); s.ribbon(np.array([(x0, y + HT * .96), (x0, y + HT * 1.2)]), [WD * .20, WD * .24]); s.poly(np.vstack([c + np.stack([w, 0 * w], 1), (c - np.stack([w, 0 * w], 1))[::-1]]), 238); z = np.linspace(0, 1, 6)
        for x, v, L, th, wd, ph in P: p = np.array([x0 + x * s.half(v) * WD * lump(v) * .92 + bend(v), y + v * HT]); u = grow(p, L * HT, th + (1 - v) * .30 * g + .03 * g * np.sin(2.2 * s.t + ph) - np.sign(x) * .22 * z); s.ribbon(u, wd * HT * (np.sin(np.pi * (.16 + .84 * z)) + .10), 246)
        s.ribbon(np.array([c[0] + (0, 150.), c[0] + (3 * g, 30), c[0] + (12 * g, -90)]), [44, 24, 3], 246)
    def block(s, k):  # one piece of garden, drawn once at rest: the wall's top runs from the middle height W0 of the block
        m, y0, t = s.m, s.y0, s.t; s.m, s.y0, s.t = np.zeros((4560 // s.SC, s.w), np.uint8), -s.SO, 0.; sd = k % 2; X = lambda x: s.PW - x if sd else x; F = lambda x: 2900 + .06 * (x - 1100) * (1 if sd else -1)
        for x, h, w, j in ((1720, 2560, 300, 0), (1190, 1750, 214, 1), (2160, 2080, 250, 2), (240, 1980, 236, 3)): s.tree(X(x), F(X(x)) - h, h, w, s.T[(k + j) % 5], 0.)
        for i in range(16): u = np.array([(-600., F(-600)), (2800, F(2800)), (2800, F(2800) + 46), (-600, F(-600) + 46)]) + (0, i * 42); s.poly(u, 245 * (1 - i / 16) ** 1.3)
        o = cv2.GaussianBlur(s.m, (0, 0), s.BLUR).astype(np.float32) / 255; s.m, s.y0, s.t = m, y0, t; return o
    def draw(s, t, a, b):
        s.hour(t); s.o = np.zeros(s.m.shape, np.float32); s.tiles = getattr(s, 'tiles', {})
        for k in s.span(a, b, s.STEP, 300, 4400):
            if k % 10 not in s.tiles: s.tiles[k % 10] = s.block(k % 10)
            T = s.tiles[k % 10]; h, w = T.shape; g = s.CALM * (wind(.6 * t, .8 * k) - .2); y = np.arange(h, dtype=np.float32); d = 230 / s.SC * g * np.clip((2900 - y * s.SC) / 2560, 0, 1.2) ** 1.7; T = cv2.remap(T, np.arange(w, dtype=np.float32)[None] - d[:, None].astype(np.float32), np.repeat(y[:, None], w, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            y = (k * s.STEP + 320 + s.SO - s.y0) // s.SC; u, v = max(0, y), min(len(s.o), y + h)
            if v > u: s.o[u:v] = np.maximum(s.o[u:v], T[u - y:v - y])
    def done(s, m): return s.o

class wire(Win):
    """a wire across the window and the small birds that share it: they shuffle, look about, flick a tail; now and then one leaves, and comes back to its place"""
    STEP = 1800
    BODY = np.array([(-150, 6), (-128, -12), (-70, -26), (-30, -62), (20, -84), (58, -92), (78, -118), (104, -130), (130, -122), (142, -104), (166, -92), (142, -84), (134, -60), (112, -22), (78, 8), (30, 20), (-20, 14), (-60, 8), (-150, 22)], float)
    def rest(s):
        r = np.random.default_rng(12); s.W = [[dict(x=x + r.uniform(-22, 22), d=int(d), T=r.uniform(12, 17), ph=r.uniform(0, 1), k=r.uniform(.92, 1.1), up=r.uniform(.5, .9), stay=bool(q)) for x, d, q in xs] for xs in (((420, 1, 1), (690, 1, 0), (930, -1, 1), (1520, 1, 1), (1760, -1, 0)), ((560, -1, 0), (1090, 1, 1), (1330, -1, 0), (1580, -1, 1)), ((330, 1, 0), (800, 1, 1), (1040, 1, 1), (1280, -1, 0), (1830, -1, 1)))]
        s.LIGHT = np.full((8, 8), 1.08, np.float32)
    def bird(s, p, d, k, t, ph, a=0., fold=1.):
        R = lambda P, a=a: p + (np.asarray(P, float) * k * 1.36 * (d, 1)) @ np.array([[np.cos(a), np.sin(a) * 1.], [-np.sin(a), np.cos(a)]]); n = max(0, np.sin(1.3 * t + ph * 9)) ** 20; h = 12 * np.sin(.7 * t + ph * 7) * (np.sin(.31 * t + 5 * ph) > 0); B = s.BODY.copy(); B[6:12] += (h, -9 * abs(np.sin(.9 * t + ph * 4))); B[[0, 1, -1]] += (0, -46 * n); s.poly(R(curve(np.vstack([B, B[:1]]), 9.)), 246)
    def wing(s, p, d, k, a, b, sd):
        v = np.linspace(0, 1, 10); L = 250 * k; r = sd * a; e = np.array([d * (-.30 - .25 * v[-1]), -1.]); c = p + np.stack([d * k * (18 - 60 * v - 120 * v ** 2), k * (-40 - np.sin(r) * 300 * v - 60 * (1 - np.cos(r)) * v ** 2)], 1); s.ribbon(c + (0, 0), k * (134 * (1 - v) ** .55 + 5), 238)
    def draw(s, t, a, b):
        for k in s.span(a, b, s.STEP, 300, 700):
            y = k * s.STEP + 1690; tl = (.035, -.045, .02)[k % 3]; sw = 9 * np.sin(1.2 * t + k) + 5 * np.sin(2.3 * t); Y = lambda x: y + tl * (x - 1100) + (70 + sw) * (1 - ((np.asarray(x, float) - 1100) / 1600) ** 2); X = np.linspace(-500, s.PW + 500, 50); s.path(np.stack([X, Y(X)], 1), 12, 235)
            for c in s.W[k % 3]:
                p0 = np.array([c['x'], float(Y(c['x'])) - 24]); u = ((t + 3.1 * k) / c['T'] + c['ph']) % 1 * c['T'] - (c['T'] - 5.2)
                if c['stay'] or u < 0:  # at home on the wire
                    s.bird(p0 + (0, -16), c['d'], c['k'], t, c['ph'], a=-.46 * c['d'] - .05 * np.sin(.9 * t + 7 * c['ph'])); [s.line(p0 + (x * c['d'], -22), p0 + (x * c['d'] + 4, 26), 9) for x in (14, 40)]; continue
                w = u if u < 1.7 else 5.2 - u if u > 3.5 else None
                if w is None: continue
                q = min(1., w / 1.7); back = u > 3.5; d = c['d']; e = float(soft(q / .10)); p = p0 + (0, -16) + np.array([(-d if back else d) * 2500 * q ** 1.5, -c['up'] * 1350 * q ** .9 + 60 * np.sin(2.6 * np.pi * q)]); f = np.sin(2 * np.pi * 5.2 * u); s.bird(p, d, c['k'], t * (1 - e), c['ph'] * (1 - e), a=(1 - e) * -.46 * d + e * (.10 if back else -.24) * d * (1 - .5 * q)); [s.wing(p, d, c['k'] * e, 1.05 * f + .25, 0, sd) for sd in (1, .82) if e > .1]  # it leaves on one side and comes home from the other, always beak first
