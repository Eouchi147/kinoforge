"""Shared by god.py, words.py and death.py: a table with its own colour for each picture, subtitles in both languages, paper that turns over, ink drawn by hand, small objects.
Start a film with Film('god', colours, 'rules'); then add(k, image, x, y, turn, size, d=height, t=when, how=...)."""
import json, math, numpy as np, cv2
import white as V
from hair import *
from hair import V_ink, S, F
from pork import masked, cloud, loaf, splat
EN = True  # the English line above the Arabic one in the subtitle; False gives the Arabic alone, as in the first five films
fnt = lambda name, size: ImageFont.truetype(str(H.parent / name), size)

class Film:
    def __init__(s, name, cols, rule=None, lift=0):
        s.T = json.load(open(H / f'time-{name}.json')); s.g = s.T['on']; F.T, F.G, F.P = s.T, s.g, []; V.T = s.T; F.cam = V.cam; F.frame = s.frame; n = len(s.T['cuts']) + 1; XS[:] = [540 + 1500 * i for i in range(n)]; s.st = [0.15] + [c + .25 for c in s.T['cuts']]; s.L = []; s.cols = np.array([hx(c) for c in cols], np.float32); assert len(cols) == n, (len(cols), n); s.sub = {}
        s.Q = s.T['quiet'][0]; t = np.ones((Hh, W), np.float32); r = np.random.default_rng(8)
        if rule == 'ledger': t[::60] *= .955; t[1::60] *= .965; t[:, 118:121] *= .93; t[:, 1:3] *= .95
        if rule == 'note': t[40::84] *= .95; t[41::84] *= .955
        if rule == 'petal':  # handmade paper with threads and petals pressed into it
            for _ in range(260): x, y, a, l = r.uniform(0, W), r.uniform(0, Hh), r.uniform(0, 6.3), r.uniform(8, 34); cv2.line(t, (int(x), int(y)), (int(x + l * math.cos(a)), int(y + l * math.sin(a))), float(r.choice([.93, 1.05, .955])), 2, cv2.LINE_AA)
            for _ in range(46): cv2.ellipse(t, (int(r.uniform(0, W)), int(r.uniform(0, Hh))), (int(r.uniform(7, 15)), int(r.uniform(3, 6))), r.uniform(0, 180), 0, 360, float(r.choice([.91, 1.06])), -1, cv2.LINE_AA)
        s.tex = np.tile((t * fibre(Hh, W))[..., None], (1, 2, 1)).astype(np.float32)
    def add(s, k, img, x, y, *a, d=0., live=None, **q):  # live: (key of the moment, picture for that key)
        c = XS[k]; p = S(img if live is None else live[1](live[0](-9.)), c + (x - 540) / (1 + d), 960 + (y - 960) / (1 + d), *a, d=d, **{'z': len(s.L), **q}); p.live = live; p.kept = {}; s.L.append(p); return p
    def ink(s, k, pts, t, dur, col=CLAY, w=17, d=0., **q):  # a marker line, itself a piece of the pile: papers may be laid over it
        from scipy.interpolate import splprep, splev; P = np.array(pts, float); m = w + 8; o = P.min(0) - m - 40; sz = np.ceil(P.max(0) + m + 40 - o).astype(int); tck, _ = splprep((P - o).T, s=0, k=min(3, len(P) - 1)); Z = np.array(splev(np.linspace(0, 1, 120), tck)).T + R.normal(0, .5, (120, 2)); g = np.clip(.94 + noise(sz[1], sz[0], 2, .06) + noise(sz[1], sz[0], 20, .04), .6, 1)
        def pic(u):
            n = max(2, int(u * 119) + 1); a = np.zeros((sz[1], sz[0]), np.uint8)
            if u > 0: [cv2.line(a, tuple(int(v * 16) for v in Z[i]), tuple(int(v * 16) for v in Z[i + 1]), 255, max(1, int(w * (.82 + .3 * math.sin(i / 13)))), cv2.LINE_AA, 4) for i in range(n - 1)]
            return np.dstack([np.zeros((*a.shape, 3), np.float32) + np.array(col, np.float32), cv2.GaussianBlur(a, (0, 0), .9).astype(np.float32) / 255 * g]).astype(np.float32)
        c = o + sz / 2; return s.add(k, None, c[0], c[1], 0, d=d, t=t, how='', lift=0, live=(lambda q_: round(float(ease(np.clip((q_ - t) / dur, 0, 1))), 2), pic), **q)
    def turn(s, k, A, B, x, y, rot, at, dur=.55, axis=0, **q):  # a card that turns over: A in front, B behind; axis 0 turns like a page, 1 like a calendar
        h, w = max(A.shape[0], B.shape[0]), max(A.shape[1], B.shape[1]); fit = lambda p: np.pad(p, (((h - p.shape[0]) // 2, h - p.shape[0] - (h - p.shape[0]) // 2), ((w - p.shape[1]) // 2, w - p.shape[1] - (w - p.shape[1]) // 2), (0, 0))); A, B = fit(A), fit(B)
        def pic(u):
            c = math.cos(math.pi * u); p = A if c >= 0 else B; e = max(.03, abs(c)); q_ = cv2.resize(p, (max(4, int(w * e)), h) if axis == 0 else (w, max(4, int(h * e))), interpolation=cv2.INTER_AREA); q_ = q_.copy(); q_[..., :3] *= .72 + .28 * e; return q_
        return s.add(k, None, x, y, rot, live=(lambda q_: round(float(ease(np.clip((q_ - at) / dur, 0, 1))) * 14) / 14, pic), **q)
    def page(s, k, lines, en, ref, size=88, y0=560, gap=150, ey=1110, h=1060, y=900, w=940, rot=-.6, esz=44):  # the verse, alone on a clean sheet; lines: (words, second of the recording)
        q0 = s.Q[0]; s.add(k, torn(w, h, WHITE, .8, 10), 540, y, rot, d=.0, t=q0 - .3, how='down', lift=2.4)
        for i, (a, t) in enumerate(lines): s.add(k, quran(a, size), 540, y0 + gap * i, rot, d=.0, t=q0 + t, how='', lift=0)
        for i, e in enumerate(en): s.add(k, V_ink(e, esz), 540, ey + int(esz * 1.42) * i, rot, t=q0 + .6, how='', lift=0)
        s.add(k, V_ink(ref, 38, SAGE), 540, ey + int(esz * 1.42) * len(en) + 14, rot, t=q0 + .6, how='', lift=0)
    def end(s, col=SAGE, a=GOLD, b=CLAY, atc=INK, btc=WHITE):  # the last card of the series
        k, g = len(XS) - 1, s.g; s.add(k, torn(900, 1240, col, 1.4, 12), 540, 830, -3, d=-.10); s.add(k, torn(800, 1060, WHITE, 1.1, 12), 540, 830, 1.5, d=-.03, lift=2); s.add(k, strip('What would', 128, a, atc), 420, 470, -4, d=.08, t=g['end'], lift=2); s.add(k, strip('you ask?', 176, b, btc), 580, 660, 3, d=.10, t=g['end'] + .35, lift=2.4)
        im = cv2.imread(str(H / 'cut/logo.png'), -1).astype(np.float32) / 255; im = cv2.resize(im[..., [2, 1, 0, 3]], None, fx=430 / im.shape[1], fy=430 / im.shape[1], interpolation=cv2.INTER_AREA); s.add(k, im, 540, 1050, 0, t=g['end'] + .8, how='drop', lift=.02); s.add(k, V_ink('noorcodex.com', 44, OLIVE), 540, 1230, 0, t=g['end'] + 1.0, how='drop', lift=.02)
    def table(s, x):
        u = float(np.clip((x - 540) / 1500, 0, len(XS) - 1)); i = min(int(u), len(XS) - 2); k = u - i; return s.cols[i] * (1 - k) + s.cols[i + 1] * k
    def subtitle(s, en, ar):
        if (en, ar) not in s.sub:
            def fitted(f, text, sz, *a): m = ink_text(text, f(sz), *a); return m if m.shape[1] <= 860 else ink_text(text, f(int(sz * 860 / m.shape[1])), *a)
            A = fitted(lambda z: AR(z), ar, 50, True); E = fitted(lambda z: FT(z, 640, 92), en, 44) if EN and en else np.zeros((0, 10), np.float32); gp = 20 if E.shape[0] else 0; h, w = A.shape[0] + gp + E.shape[0], max(A.shape[1], E.shape[1]); p = torn(w + 72, h + 44, INK, .5, 5)
            for m, y, c in ((E, 0, WHITE), (A, E.shape[0] + gp, hx('#F3D9A0') if E.shape[0] else WHITE)):
                if m.shape[0]: v = p[26 + 22 + y:26 + 22 + y + m.shape[0], 26 + 36 + (w - m.shape[1]) // 2:][:, :m.shape[1], :3]; v[:] = v * (1 - m[..., None]) + np.array(c, np.float32) * m[..., None]
            s.sub[en, ar] = p
        return s.sub[en, ar]
    def frame(s, t):
        c = F.cam(t); tq = math.floor(t * 12) / 12; sh = int(c[0] * .9) % W; f = s.tex[:, sh:sh + W] * s.table(c[0]); f = f.astype(np.float32)
        for p in s.L:
            if abs(p.x - c[0]) > 1500 or t < p.t or t > p.until: continue
            if p.live:
                key = p.live[0](tq)
                if p.kept.get('k') != key: p.kept['k'] = key; p.img = p.live[1](key); p.__dict__.pop('_h', None)
            put(f, p, t, c)
        for t0, t1, ar, en in s.T['say']:
            al = float(ease((t - t0) / .16) * ease((t1 - t) / .14))
            if al > 0: q = f.copy(); put(q, S(s.subtitle(en, ar), 540, 1690, -.5, lift=1.2), t, (540, 960, 1., 0.)); f = f * (1 - al) + q * al
        x = np.linspace(-1, 1, W)[None, :, None]; y = np.linspace(-1, 1, Hh)[:, None, None]; f = f * (1.035 - .11 * (x * x * .6 + y * y * .7) - .02 * x) + F.GR[int(t * 12) % 6]; return (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)
def slip(s, t0, dx=0, dy=0, dur=.55, rot=0, sc=1.):  # moved away by hand, softly; gone when it has left the picture
    m0 = s.move
    def mv(q): a = m0(q) if m0 else (0, 0, 0, 1); u = float(np.clip((q - t0) / dur, 0, 1)) ; u = u * u * (3 - 2 * u); return a[0] + dx * u, a[1] + dy * u, a[2] + rot * u, a[3] * (1 + (sc - 1) * u)
    s.move = mv
    if abs(dx) > 900 or abs(dy) > 1000: s.until = t0 + dur
    return s
def loop(cx, cy, rx, ry, a0=-2.2, turns=1.12, n=26, k=.05): return [(cx + rx * (1 + k * i / n) * math.cos(a0 + 2 * math.pi * turns * i / n), cy + ry * (1 + 1.4 * k * i / n) * math.sin(a0 + 2 * math.pi * turns * i / n)) for i in range(n + 1)]
def chip(s, w, h, font, col, tc, lip=5, rough=.5, dy=0, ar=False):  # one letter on its own scrap of paper
    p = torn(w, h, col, rough, lip); m = ink_text(s, font, ar) if ar else ink_text(s, font); z = min(1, (w - 14) / m.shape[1], (h - 14) / m.shape[0]); m = cv2.resize(m, None, fx=z, fy=z, interpolation=cv2.INTER_AREA) if z < 1 else m; a, b = m.shape; y, x = 26 + (h - a) // 2 + dy, 26 + (w - b) // 2; k = (m * (.94 + noise(a, b, 3, .05)))[..., None].clip(0, 1); v = p[y:y + a, x:x + b, :3]; v[:] = v * (1 - k) + np.array(tc, np.float32) * k; return p
def write(p, s, font, x, y, col=INK, ar=False, anchor='m'):  # print on a sheet; x, y from the sheet's own corner
    m = ink_text(s, font, ar) if ar else ink_text(s, font); h, w = m.shape; x = int(x + 26 - (w / 2 if anchor == 'm' else w if anchor == 'r' else 0)); y = int(y + 26 - h / 2); v = p[y:y + h, x:x + w, :3]; m = m[:v.shape[0], :v.shape[1], None]; v[:] = v * (1 - m) + np.array(col, np.float32) * m; return p
def rule(p, a, b, col=INK, w=4): cv2.line(p, (int(a[0] + 26), int(a[1] + 26)), (int(b[0] + 26), int(b[1] + 26)), (*[float(v) for v in col], 1), w, cv2.LINE_AA); return p
def curve(P, n=9): P = np.array(P, float); q = np.vstack([P[-2:], P, P[:2]]); return np.vstack([[.5 * ((2 * q[i]) + (q[i + 1] - q[i - 1]) * t + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * t * t + (-q[i - 1] + 3 * q[i] - 3 * q[i + 1] + q[i + 2]) * t ** 3) for t in np.linspace(0, 1, n)[:-1]] for i in range(1, len(q) - 2)])
def mat(w=170, h=250, col='#9C3D2E', c2='#E7C98A'):  # a prayer mat, laid flat, its arch at the far end
    p = torn(w, h, hx(col), .35, 4); q = w / 170; cv2.rectangle(p, (int(26 + 10 * q), int(26 + 12 * q)), (int(26 + w - 10 * q), int(26 + h - 12 * q)), (*hx(c2), 1), max(2, int(5 * q)), cv2.LINE_AA)
    a = [(w * .24, h * .88), (w * .24, h * .40)] + [(w * .5 - w * .26 * math.cos(u), h * .40 - h * .19 * math.sin(u) ** .8) for u in np.linspace(0, math.pi, 16)] + [(w * .76, h * .40), (w * .76, h * .88)]; cv2.fillPoly(p, [np.int32([(26 + x, 26 + y) for x, y in a])], (*(np.array(hx(col)) * .72), 1), cv2.LINE_AA); cv2.polylines(p, [np.int32([(26 + x, 26 + y) for x, y in a])], True, (*hx(c2), 1), max(2, int(4 * q)), cv2.LINE_AA)
    for y in (18, 34 + h): [cv2.line(p, (int(26 + x), int(y)), (int(26 + x), int(y + (-1 if y < 30 else 1) * 9)), (*hx('#F1E6CC'), 1), max(2, int(4 * q)), cv2.LINE_AA) for x in np.arange(6 * q, w, 12 * q)]
    return p
def shoe(L=150, col='#8A5A34', left=True):  # one plain sandal from above, the toe up
    k = np.array([(-.17, -.02), (-.185, -.28), (-.10, -.47), (.06, -.49), (.185, -.37), (.20, -.15), (.145, .10), (.15, .32), (.08, .47), (-.05, .49), (-.145, .38), (-.15, .14)]) * L; q = curve(k * (1 if left else -1, 1)); p = piece(q, hx(col), max(3, int(L / 34)), .3); o = 26 - q.min(0)
    cv2.fillPoly(p, [np.int32(q * .80 + o)], (*np.clip(np.array(hx(col)) * 1.45 + .06, 0, 1), 1), cv2.LINE_AA)
    for a, b, h in (((-.19, -.06), (.19, -.10), -.25), ((-.150, .20), (.150, .20), .10)): u = np.linspace(0, 1, 20)[:, None]; e = ((1 - u) ** 2 * a + 2 * u * (1 - u) * np.array((0, h)) + u * u * b) * L * (1 if left else -1, 1) + o; cv2.polylines(p, [np.int32(e)], False, (*(np.array(hx(col)) * .72), 1), max(6, int(L * .13)), cv2.LINE_AA)
    return p
def coin(r=60): p = disc(r, hx('#E8B23A'), 5); s = p.shape[0] // 2; [cv2.circle(p, (s, s), int(r * a), (*hx(c), 1), w, cv2.LINE_AA) for a, c, w in ((.80, '#B9801E', max(2, int(r * .06))), (.50, '#F6D37A', -1))]; return p
def pot(grow=1., w=190):  # a small plant in a clay pot; grow 0..2: from two leaves to a young tree
    H_, W_ = 760, 560; c = np.zeros((H_, W_, 4), np.float32); x, y = W_ / 2, H_ - 150; h = 110 + 190 * grow; q = np.random.default_rng(5); st = [(x + 16 * math.sin(u * 3.2) * min(1, grow), y - h * u) for u in np.linspace(0, 1, 24)]; cv2.polylines(c, [np.int32(st)], False, (*hx('#6E5A2E'), 1), int(9 + 5 * grow), cv2.LINE_AA)
    def leaf(px, py, a, L, col): u = np.linspace(0, math.pi, 14); P = [(L * k / 13, -L * .26 * math.sin(v)) for k, v in enumerate(u)] + [(L * (13 - k) / 13, L * .26 * math.sin(v)) for k, v in enumerate(u)][1:-1]; r = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); P = np.array(P) @ r; p = piece(P, hx(col), 3, .2); m = np.array([L / 2, 0]) @ r; glue(c, p, px + m[0], py + m[1])
    n = int(2 + 5.5 * grow)
    for i in range(n): u = .52 + .48 * (i + 1) / n if grow > .2 else 1.; px, py = st[min(23, int(u * 23))]; sd = 1 if i % 2 else -1; leaf(px, py, (math.pi if sd < 0 else 0) + sd * -(.35 + .5 * u + q.uniform(-.1, .1)), 78 + 26 * min(1.4, grow) - 14 * u, ('#5B8F4A', '#7FA84E', '#4A7A3E')[i % 3])
    leaf(*st[-1], -math.pi / 2, 70, '#8FB85A'); glue(c, piece([(0, 0), (w, 0), (w * .82, 130), (w * .18, 130)], hx('#B8653A'), 6, .5), x, y + 66); glue(c, piece([(0, 0), (w + 26, 0), (w + 20, 34), (6, 34)], hx('#CC7A4C'), 5, .5), x, y + 6); return c
def tree(w=620, h=820, seed=3, leaf_=('#5E8F4E', '#7BA557', '#4B7B43', '#93B765'), trunk='#7A5230'):  # a round leafy tree, torn from many greens
    c = np.zeros((h + 60, w + 60, 4), np.float32); x = (w + 60) / 2; q = np.random.default_rng(seed); glue(c, piece([(70, 0), (112, 0), (124, h * .40), (170, h * .56), (20, h * .56), (60, h * .40)], hx(trunk), 6, 1.2), x, h * .72)
    for a, l in ((-.7, .30), (.75, .28)): glue(c, piece([(0, 0), (22, 0), (22 + l * w * math.sin(a), -l * w), (l * w * math.sin(a), -l * w)], hx(trunk), 4, .8), x + l * w * math.sin(a) / 2, h * .44)
    for i in range(17): a = q.uniform(0, 6.28); r = q.uniform(.05, .34) * (i > 0); rr = q.uniform(.13, .20) * w; glue(c, disc(int(rr), hx(leaf_[i % 4]), 5), x + r * w * math.cos(a), h * .30 + r * h * .56 * math.sin(a))
    return c
def figure(u=0., nod=0., z=1., robe='#EFE7D4', skin='#B97F55', cap='#3F6B54', arm=None):  # somebody in a long robe, from the right side, without a face: u 0 standing, the right hand over the left on the chest; u 1 bowing, back level, hands on the knees
    w, h = int(700 * z), int(800 * z); P = lambda *q: np.int32(np.array(q) * z * 16); hip = np.array([230., 420.]); a = math.radians(89 * u + 3 * nod); d = np.array([math.sin(a), -math.cos(a)]); n = np.array([math.cos(a), math.sin(a)]); m = np.zeros((h, w), np.uint8); fp = lambda m, q: cv2.fillPoly(m, [P(*q)], 255, cv2.LINE_AA, 4)
    fp(m, [hip + (-66, -10), hip + (62, -10), hip + (58, 120), hip + (74, 290), hip + (-78, 290), hip + (-72, 120)]); T_ = lambda f, s_: tuple(hip + n * f + d * s_); fp(m, curve([T_(-64, -34), T_(-62, 90), T_(-56, 188), T_(-24, 214), T_(22, 212), T_(54, 176), T_(62, 90), T_(62, -34)])); cv2.circle(m, tuple(int(v * z * 16) for v in hip), int(64 * z * 16), 255, -1, cv2.LINE_AA, 4)
    c = np.zeros((h, w, 4), np.float32); full = lambda q: glue(c, q, w / 2, h / 2); hd = np.array(T_(2, 268)) + np.array([22, 12]) * nod
    f = np.zeros((h, w), np.uint8); [cv2.ellipse(f, tuple(int(v * z * 16) for v in hip + (x, 300)), (int(58 * z * 16), int(17 * z * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4) for x in (6, 34)]; full(masked(f.astype(np.float32) / 255, hx(skin), max(2, int(4 * z)))); k = np.zeros((h, w), np.uint8); cv2.line(k, tuple(int(v * z * 16) for v in T_(0, 196)), tuple(int(v * z * 16) for v in hd), 255, int(46 * z), cv2.LINE_AA, 4); cv2.ellipse(k, tuple(int(v * z * 16) for v in hd), (int(50 * z * 16), int(57 * z * 16)), math.degrees(a) + 14 * nod, 0, 360, 255, -1, cv2.LINE_AA, 4); hm = k.astype(np.float32) / 255; full(masked(hm, hx(skin), max(2, int(5 * z))))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32) / z; e = a + math.radians(14 * nod); D = np.array([math.sin(e), -math.cos(e)]); D2 = np.array([math.sin(e - .30), -math.cos(e - .30)]); g = ((xx - hd[0]) * D2[0] + (yy - hd[1]) * D2[1]); cp = ((np.hypot(xx - hd[0], yy - hd[1]) < 62) * (g > 14)).astype(np.float32) * cv2.dilate(hm, np.ones((int(9 * z) | 1,) * 2)); full(masked(cv2.GaussianBlur(cp, (0, 0), 1.2 * z), hx(cap), max(2, int(3 * z)))); full(masked(m.astype(np.float32) / 255, hx(robe), max(3, int(6 * z))))
    S0 = np.array(T_(4, 176)); E0, H0 = S0 + (-4, 112), S0 + (62, 92); kn = hip + (56, 148); E = E0 * (1 - u) + (S0 * .5 + kn * .5 + (4, 6)) * u; K = H0 * (1 - u) + kn * u; col = np.array(hx(robe)) * .90; hands = np.zeros((h, w), np.uint8)
    if u < .4: cv2.ellipse(hands, tuple(int(v * z * 16) for v in K + (10, 18)), (int(25 * z * 16), int(14 * z * 16)), -12, 0, 360, 255, -1, cv2.LINE_AA, 4)
    cv2.ellipse(hands, tuple(int(v * z * 16) for v in K + (4, 0)), (int(31 * z * 16), int(16 * z * 16)), -14 + 70 * u, 0, 360, 255, -1, cv2.LINE_AA, 4); sl = np.zeros((h, w), np.uint8); q = [tuple(int(v * z * 16) for v in v_) for v_ in (S0, E, K * .66 + E * .34)]; [cv2.line(sl, q[i], q[i + 1], 255, int((54 - 6 * i) * z), cv2.LINE_AA, 4) for i in (0, 1)]; full(masked(hands.astype(np.float32) / 255, hx(skin), max(2, int(3 * z)))); full(masked(sl.astype(np.float32) / 255, col, max(2, int(4 * z)))); return c
def say_bubble(w, h, col=WHITE, side=-1, lip=6):  # an empty speech bubble cut from paper, its tail low on one side
    c = np.zeros((h + 130, w + 60, 4), np.float32); x = 30 + w * (.26 if side < 0 else .74); glue(c, piece([(0, 0), (74, 0), (0 if side < 0 else 74, 96)], col, lip, .4), x, h + 34); glue(c, rnd(w, h, min(90, h // 2 - 4), col, lip, .4), (w + 60) / 2, h / 2 + 26); return c
