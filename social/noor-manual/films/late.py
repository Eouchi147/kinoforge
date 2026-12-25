"""how-late: joining a prayer that has started. The page is one long carpet, from the door to the row; it moves on in two calm steps, like somebody walking. Second ink: carpet green.
The surprise: the first page is stopped by a red hand; and the noise of running feet, printed as a shaking line, lies down and becomes a path. The late one wears a gold shirt all through the film."""
from more import *
inks(second='#23695A', paper='#F5EFDF', mat='#2F7A68', matline='#174A3E'); TURN = 1.15; S = Script('how-late', 14, hold={0: .5, 2: .6, 3: .9, 5: .5, 6: 1.6, 8: 1.0, 9: 2.2, 10: .8, 13: 1.6}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#6F7A72'), hexa('#38443D'); YOU, YOUD = hexa('#F2B53C'), hexa('#B5731A'); WHITES = [WHITE, hexa('#E8DCC0'), hexa('#D5DFD6'), WHITE, hexa('#F1E4C6')]; CARPET, CLINE = hexa('#2F7A68'), hexa('#E9B04A')
def MOVE(a, b, x, n):
    """up the carpet: the next field comes down from above, in two steps"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    y = x - .92 * np.sin(4 * np.pi * x) / (4 * np.pi); d = int(round(np.clip(y, 0, 1) * HT)); return np.vstack([b, a])[HT - d:2 * HT - d].copy()
def runner(p, y0=0):
    """the two woven borders of the carpet"""
    for x0, x1 in ((0, 40), (W - 40, W)):
        poly(p, [(x0, -9), (x1, -9), (x1, HT + 9), (x0, HT + 9)], CARPET, 0); xm = (x0 + x1) / 2; [poly(p, [(xm, y - 15), (xm + 11, y), (xm, y + 15), (xm - 11, y)], CLINE, 0) for y in range(20, HT, 40)]; e = 44 if x0 == 0 else W - 44; p.line([(e, -9), (e, HT + 9)], 6)
    return p
def page(p, t=0): return once(p, 'runner', runner)
def rush(p, t, P):
    """full speed, and the hand that stops it"""
    page(p); s = 1.55; u = min(t, s); v = View(84, 7, 440, (0, 0, Z), (0, 0)); gy = 1640; X = 930 - 270 * (u / s) ** .9; f = soft(t, s, s + .25)
    def ground(q): poly(q, [(47, gy - 96), (W - 47, gy - 96), (W - 47, gy + 80), (47, gy + 80)], CARPET, 0); [q.line([(47, y), (W - 47, y)], 5, CLINE) for y in (gy - 82, gy + 66)]; q.line([(47, gy - 96), (W - 47, gy - 96)], 5); poly(q, [(930, 850), (W - 47, 850), (W - 47, gy - 96), (930, gy - 96)], hexa('#CFE0DE'), 0); q.line([(930, gy - 96), (930, 850), (W - 47, 850)], 16, INK); q.line([(930, gy - 96), (930, 850), (W - 47, 850)], 7, hexa('#D8AE72')); [put_down(q, pman(P, 'bow', (84, 7), 440, WHITES[i]), 205 + i * 34 - 34, gy - 38 * i + 10) for i in (2, 1, 0)]
    clip(p, [(47, 0), (W - 47, 0), (W - 47, HT), (47, HT)], lambda q: once(q, 'rush', ground)); S.words(p, t, 226, size=136)
    for i in range(7): y = 960 + i * 92; L = (150, 230, 120, 260, 190, 240, 130)[i]; x = X + 170 + 26 * np.sin(i * 2 + t * 14) + (0, 30, 60, 10, 50, 80, 120)[i]; p.line([(x, y), (min(x + L * min(u * 2.4, 1), W - 60), y)], 8, SAGE, alpha=1 - f)
    for i, (dx, dy, r, w) in enumerate(((0, 0, -30, 420), (120, 150, 60, 300))): q = np.clip((u - .12 - i * .25) / .9, 0, 1); x = 880 + dx * .6 - 60 * q; y = gy + 20 - 4 * q * (1 - q) * (420 - i * 160) - (20 if i else 0) * (1 - q); shoe(p, x, y, .84, r + w * q * (1 - 2 * i) if q < 1 else (0, 172)[i], hexa('#8A4A2B')) if u > .12 + i * .25 else None
    put(P, run(P, .10 + u * 1.75)); vr = View(84, 7, 440, (0, 0, Z), (X, gy + 14 - 34 * np.sin(np.pi * 0))); hem(P, .0); c = p.C.copy()
    with coloured(SHIRT, YOU, YOUD): person(P, p, vr, outer=5.2, inner=3.3)
    if t > s:  # the stop: a red sign with an open hand
        g = grow(cl(t, s, s + .32)); c_ = (258, 1000); p.disc(c_, 214 * g, INK); p.disc(c_, 205 * g, RED); p.disc(c_, 178 * g, PAPER); p.disc(c_, 170 * g, RED); poly(p, hand_shape(P) * 262 * g + c_, PAPER, 0)
def calm(p, t, P):
    """the door from above, sandals thrown everywhere, their noise shakes across the carpet; then everything lies still"""
    page(p); a = S.u(2); k = soft(t, a + .1, a + 1.6); v = View(180, 58, 350, (0, .9, Z), (520, 1330)); q = lambda e: on(v, e); y0 = 1.62
    def floor_(p): poly(p, q([(-1.30, y0), (1.30, y0), (1.30, -1.5), (-1.30, -1.5)]), CARPET, 6); [poly(p, q([(-1.30, y), (1.30, y), (1.30, y - .06), (-1.30, y - .06)]), CLINE, 0) for y in (1.25, .35, -.55)]; poly(p, q([(-1.42, y0 + .12), (1.42, y0 + .12), (1.42, y0), (-1.42, y0)]), hexa('#D8AE72'), 6)
    once(p, 'calm', lambda p: clip(p, [(47, 720), (W - 47, 720), (W - 47, HT), (47, HT)], floor_)); S.words(p, t, 236, size=112, src='heard the noise', rows=4, bottom=700); rg = np.random.default_rng(5); n = 5; cols = [hexa(c) for c in ('#C08A55', '#8A4A2B', '#5B6B72', '#B97A3E', '#7A5A3A')]
    for i in range(n):
        for j, sd in enumerate((1, -1)):
            x1 = (1.06 - i * .53) + .070 * (1 if sd < 0 else -1) * 1.15; a0 = np.array([x1 + rg.uniform(-.24, .24), 2.14 + rg.uniform(-.12, .16)]); h0 = rg.uniform(-150, 150); drop_ = cl(t, .1 + i * .12 + j * .1, .5 + i * .12 + j * .1); at = a0 * (1 - k) + np.array([x1, 2.06]) * k; hop = (1 - drop_) * .35 * 0; y = at[1] + (1 - float(ease(drop_))) * .5; drop_ > .02 and sandal(p, v, at[0], y, h0 * (1 - k) + 180 * k, sd, .32, cols[i], a=min(drop_ * 3, 1))
    amp = (1 - k) * (.75 + .25 * np.sin(t * 9)); L = cl(t, .4, 1.8); u = np.linspace(0, 1, 260); yy = y0 - .06 - u * 2.58; w = amp * .62 * np.sin(u * 96 + t * 26) * (np.sin(u * 13 - t * 5) * .5 + .62) * (1 - .55 * u); m = u <= L; k < 1 and p.line(q(np.stack([w[m], yy[m]], 1)), 11, PAPER, alpha=1 - k); k < 1 and p.line(q(np.stack([w[m], yy[m]], 1)), 6, RED, alpha=1 - k * .4)
    if k > .5: tr = track([(0, y0 - .02), (0, -1.02)], .40, .10); m = cl(t, a + 1.2, a + 3.2) * (len(tr) + .5); prints(p, v, tr, CLINE, [soft(m, i, i + .9) for i in range(len(tr))], .26, line=0)
R1, R2, XS = 0., 1.30, (1.24, .62, 0., -.62, -1.24)
def hall(p, v, k, away=(R1, R2), posture_='bow', imam='bow', P=None, last=4, seed=0):
    q = lambda e: on(v, e); poly(p, q([(-1.75, 3.2), (1.75, 3.2), (1.75, -2.3), (-1.75, -2.3)]), CARPET, 6); [poly(p, q([(-1.75, y + .34), (1.75, y + .34), (1.75, y + .28), (-1.75, y + .28)]), CLINE, 0) for y in (-1.42, R1, R2, R2 + 1.3)]
    a = (round(np.degrees(np.arctan2(v.r[1], v.r[0]))) % 360, round(np.degrees(v.el))); L = [(pman(P, imam, a, k, hexa('#F7F0DC')), (0, -1.42))] + [(pman(P, posture_, a, k, WHITES[(i + j * 2) % 5]), (x, y)) for j, y in enumerate(away) for i, x in enumerate(XS) if not (j == len(away) - 1 and i >= last)]; return crowd(p, v, L)
VK = 196; VH = View(203, 38, VK, (-.10, .55, Z), (535, 1290)); IN = [(47, 0), (W - 47, 0), (W - 47, HT), (47, HT)]
def walkin(p, t, P):
    """behind the rows: a path from the door to the free place; the one who bows on his way there is crossed out"""
    page(p); d = S.L[4].t0 - S.L[3].t0; once(p, 'walkin', lambda p: clip(p, IN, lambda p: hall(p, VH, VK, P=P))); S.words(p, t, 236, n=1, src='complete what you missed'); path = np.vstack([bez((-.20, 3.05), (-1.30, 2.75), (-1.24, 1.32), n=50)]); k = cl(t, .35, d - 1.0); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; at = np.array([np.interp(k * D[-1], D, path[:, i]) for i in (0, 1)]); e = np.array([np.interp(min(k + .04, 1) * D[-1], D, path[:, i]) for i in (0, 1)]) - np.array([np.interp(max(k - .04, 0) * D[-1], D, path[:, i]) for i in (0, 1)]); p.line(on(VH, path), 8, PAPER, dash=(20, 15))
    g = on(VH, ring((-1.24, 1.30), .24)); p.line(np.vstack([g, g[:1]]), 8, GOLD, dash=(18, 12)) if k < .9 else None
    hd = float(np.degrees(np.arctan2(e[0], -e[1]))) * (1 - soft(k, .82, 1)); st = 11; ph = int(k * 2.15 * 12) % 12 / 12
    X = {**walk(P, ph, .24)} if k < 1 else posture(P, 'up'); q = VH(np.array([[*at, Z]]))[0]; hq = round(hd / 6) * 6; sp = figure(P, f'w{ph:.2f}{hq}' if k < 1 else 'upyou', X, (203 - hq, 38), VK, YOU, dot=YOUD); put_down(p, sp, q[0], q[1])
    bx = VH(np.array([[.92, 2.42, Z]]))[0]; w = cl(t, 1.0, 1.4); put_down(p, pman(P, 'bow', (203, 38), VK, hexa('#C9C4B4')), bx[0], bx[1], .85 * w); p.cross((bx[0] - 6, bx[1] - 120), 92, cl(t, 1.5, 1.9))
def shoulder(p, t, P):
    """he stands at the end of the row, upright, his hands beside his shoulders; the others are already bowing"""
    page(p); a = S.u(5); S.words(p, t, 236, n=2 if t < a - .1 else None, src=None); v = View(26, 8, 500, (0, 0, Z), (330, 1610)); clip(p, IN, lambda p: (poly(p, on(v, [(-.62, .42), (1.75, .42), (1.75, -.42), (-.62, -.42)]), CARPET, 6), crowd(p, v, [(pman(P, 'bow', (26, 8), 500, WHITES[i]), (x, 0)) for i, x in ((1, .62), (2, 1.24))])))
    u = posture(P, 'up'); k = soft(t, a - .5, a + .45); mid = dict(u); mid['hands'] = {q: (np.array([side(q) * .31, -.30, .27]), (side(q) * .7, .5, -1), palm(P, q, (side(q) * .1, -.42, 1), (0, -1, -.42)), 1) for q in 'LR'}; X = flow([(0, u), (.5, mid), (1, posture(P, 'raise_'))], k); start(P); put(P, X)
    with coloured(SHIRT, YOU, YOUD): person(P, p, v, outer=5.6, inner=3.5)
    e = soft(t, .4, 1.1) * (1 - soft(t, a - .5, a)); q = v(np.array([[-.42, 0, Z], [-.42, 0, Z + 1.70]]))[:, :2]; arc(p, q, RED, 13, e, 46) if e > .03 else None
def follow(p, t, P):
    """three moments of the prayer; whatever the leader does, the late one does it too"""
    page(p); S.words(p, t, 236, n=3, src='as the leader is doing'); K_, vw = 196, (62, 11); v = View(*vw, K_, (0, 0, Z), (0, 0)); T = ((.15, 'bow'), (1.25, 'ground'), (2.35, 'sit'))
    for j, (o, nm) in enumerate(T):
        y0 = 706 + j * 352; g = soft(t, o - .1, o + .25)
        if g <= 0: continue
        c = p.C.copy(); qd = rrect(74, y0, 1006, y0 + 326, 20); poly(p, qd, WHITE, 6); gy = y0 + 262; vv = View(*vw, K_, (0, 0, Z), (600, gy)); poly(p, on(vv, [(-.95, .55), (.95, .55), (.95, -.85), (-.95, -.85)]) + [36, 0], CARPET, 4); poly(p, on(vv, [(-.42, -1.35), (.42, -1.35), (.42, -2.65), (-.42, -2.65)]) + [36, 0], CARPET, 4); lead = (0, -1.86) if nm != 'ground' else (0, -1.70)
        k = soft(t, o + .35, o + 1.05); D = lambda n: pman(P, n, vw, K_, WHITES[0]); L = [(pman(P, nm, vw, K_, hexa('#F7F0DC')), lead)] + [(pman(P, nm, vw, K_, WHITES[i]), (x, 0)) for i, x in ((1, -.62), (2, 0.))]; vv2 = View(*vw, K_, (0, 0, Z), (636, gy)); crowd(p, vv2, L)
        X = posture(P, nm) if k >= 1 else blend(posture(P, 'up'), posture(P, 'bow'), k) if nm == 'bow' else rise_(P, 1 - k, 'ground' if nm == 'ground' else 'sit'); e = vv2(np.array([[.62, 0, Z]]))[0]; sp = figure(P, f'f{nm}{k:.3f}', X, vw, K_, YOU, 1 if k < .55 else LONG[nm], dot=YOUD); put_down(p, sp, e[0], e[1]); p.disc((118, y0 + 46), 32, SAGE, 'abc'[j], PAPER, 42); p.C = c * (1 - g) + p.C * g
def level(p, t, P):
    """two backs at the same height in the same moment: the wheel turns gold. The leader already upright: it stays grey"""
    page(p); a = S.u(8); S.words(p, t, 236, n=4, src='missed that cycle' if S.of('missed that cycle') else 'missed the bow'); vw = (80, 8); K_ = 372; gy = 1650; v = View(*vw, K_, (0, 0, Z), (752, gy)); clip(p, IN, lambda p: poly(p, on(v, [(-.95, .60), (.95, .60), (.95, -.75), (-.95, -.75)]), CARPET, 5)); poly(p, on(v, [(-.45, -.98), (.45, -.98), (.45, -1.95), (-.45, -1.95)]), CARPET, 5); two = t > a - .15; r = soft(t, a - .15, a + .10); B, U = posture(P, 'bow'), posture(P, 'up')
    if not two: ld = 1.; me = soft(t, .5, 1.6)
    else: ld = 1 - soft(t, a + .25, a + 1.25); me = soft(t, a + 1.25, a + 2.1) * (1 - soft(t, a + 2.75, a + 3.5)) + (1 - r) * soft(a - .15, .5, 1.6)
    F = lambda n, k, c, d=None: figure(P, f'{n}{k:.2f}', blend(U, B, k) if 0 < k < 1 else (B if k >= 1 else U), vw, K_, c, dot=d); L = [(F('l', ld, hexa('#F7F0DC')), (0, -1.36))] + [(F('r', ld, WHITES[i]), (x, 0)) for i, x in ((1, -.62), (2, 0.))] + [(F('y', me, YOU, YOUD), (.62, 0))]; crowd(p, v, L)
    z = Z + 1.13; y = min(v(np.array([[0, -1.36, z]]))[0][1], v(np.array([[-.62, 0, z]]))[0][1]) - 10; q = [(920, y), (96, y)]; g = soft(t, 1.7, 2.2) * (1 - r); g > 0 and p.line(q, 9, RED, 1 if r > 0 else g, dash=(26, 16), alpha=1 - r); f = soft(t, 1.9, 2.7) * (1 - r); goldwheel(p, 860, 830, 104, f, .4); two and p.cross((860, 830), 120, cl(t, a + 2.0, a + 2.35)); (not two) and p.tick((690, 830), 52, cl(t, 2.7, 3.0))
def finish(p, t, P):
    """the row ends with peace, right and left; the late one waits, then stands up alone and makes the missing cycles whole"""
    page(p); S.words(p, t, 236, n=5, src='complete what you missed'); d = S.L[10].t0 - S.L[9].t0; vw = (196, 17); K_ = 330; v = View(*vw, K_, (0, 0, Z), (500, 1560)); clip(p, IN, lambda p: poly(p, on(v, [(-1.45, .62), (1.60, .62), (1.60, -.62), (-1.45, -.62)]), CARPET, 5)); poly(p, on(v, [(-.45, -.86), (.45, -.86), (.45, -2.0), (-.45, -2.0)]), CARPET, 5); h = -58 * soft(t, .3, .8) + 116 * soft(t, 1.25, 1.95) - 58 * soft(t, 2.5, 3.0); hq = round(h / 4) * 4; u = soft(t, 2.45, 4.2); sit = lambda c, a: pman(P, 'sit', vw, K_, c, look=a)
    L = [(sit(hexa('#F7F0DC'), hq), (0, -1.42))] + [(sit(WHITES[i], hq), (x, 0)) for i, x in enumerate((.96, .32, -.32))]; X = posture(P, 'sit') if u <= 0 else posture(P, 'up') if u >= 1 else rise_(P, u); L.append((figure(P, f'u{u:.3f}', X, vw, K_, YOU, 0 if u < .4 else 1, dot=YOUD), (-.98, 0))); clip(p, [(47, 0), (W - 47, 0), (W - 47, HT), (47, HT)], lambda p: crowd(p, v, L))
    for i in range(4): f = 1. if i > 1 else soft(t, 4.1 + i * .55, 4.65 + i * .55); goldwheel(p, 205 + i * 212, 760, 84, f, i * .3)
def one(p, t, P):
    """four wheels roll by; one of them is enough"""
    page(p); S.words(p, t, 236, src='caught the prayer'); y = 1590; p.line([(47, y), (W - 47, y)], 8); r = 150
    for i in range(4): x0 = 1240 + i * 330; x = x0 - 2150 * soft(t, 0, 2.3) if i < 3 else 1240 + 990 - (1240 + 990 - 520) * soft(t, .15, 2.1); s = 1 if i < 3 else 1 + .95 * soft(t, 1.9, 2.7); R = r * s; -R < x < W + R and clip(p, [(47, 0), (W - 47, 0), (W - 47, HT), (47, HT)], lambda p, x=x, R=R, i=i: big(p, P, x, y - R, R, -(x0 - x) / r * 1. if i < 3 else -(2230 - x) / r + 11.4, i == 3))
    t > 2.7 and p.tick((880, 820), 88, cl(t, 2.75, 3.1))
def big(p, P, x, y, R, a, gold):
    """one cycle of the prayer as a wheel: standing, bowing, standing, down, sitting, down"""
    wheel_ = (GOLD, hexa('#F8D98A')) if gold else (hexa('#C9C2AC'), hexa('#E5DFCC')); p.disc((x, y), R, INK); p.disc((x, y), R * .955, wheel_[0]); p.disc((x, y), R * .24, INK)
    if gold:
        for n, nm in enumerate(('fold', 'bow', 'up', 'ground', 'sit', 'ground')): b = a * 1 + n * np.pi / 3 - np.pi / 2 - (11.4 - 1710 / 150); c = np.array([x + np.cos(b) * R * .64, y + np.sin(b) * R * .64]); p.disc(c, R * .275, INK); p.disc(c, R * .262, WHITE); put_down(p, pman(P, nm, (62, 8), 88, YOU, dot=YOUD, outer=2.8, inner=1.9), c[0] + (R * .13 if nm == 'ground' else 0), c[1] + R * .20, 1, R / 330)
        return p.disc((x, y), R * .19, SAGE, '1', PAPER, int(R * .32))
    [p.line([(x, y), (x + np.cos(a + i * 1.0472) * R * .955, y + np.sin(a + i * 1.0472) * R * .955)], R * .10) for i in range(6)]; return p.disc((x, y), R * .16, wheel_[1])
def eager(p, t, P):
    """only footprints: a walk, a stop, and then small shuffling steps up to the row; at the end the walk goes all the way"""
    page(p); a1, a2 = S.u(12), S.u(13); v = View(196, 44, 300, (0, .75, Z), (520, 1290)); once(p, 'eager', lambda p: clip(p, [(47, 670), (W - 47, 670), (W - 47, HT), (47, HT)], lambda p: (poly(p, on(v, [(-1.5, 3.2), (1.5, 3.2), (1.5, -1.05), (-1.5, -1.05)]), CARPET, 6), [poly(p, on(v, [(-1.5, y), (1.5, y), (1.5, y - .06), (-1.5, y - .06)]), CLINE, 0) for y in (-.42, .78, 1.98)]))); S.words(p, t, 236, src='do not do it again', rows=3)
    n = 5; first = track([(.10, 2.75), (0, 1.32)], .32, .085); stop = [(.095, 1.04, 0, -1), (-.095, 1.04, 0, 1)]; sh = [(side_ * .10, 1.04 - .205 * (i + 1) + (.10 if side_ > 0 else 0), 0, -side_) for i in range(6) for side_ in (1, -1)]; end = [(.095, -.22, 0, -1), (-.095, -.22, 0, 1)]; w = cl(t, .3, 1.7) * (len(first) + 1); s = cl(t, 2.3, 4.2) * len(sh); gone = soft(t, a2 + .1, a2 + .8); prints(p, v, first, PAPER, [soft(w, i, i + 1) for i in range(len(first))], .24); prints(p, v, stop, hexa('#F0A08A'), soft(t, 1.7, 2.0) * (1 - gone), .24); prints(p, v, sh, hexa('#F0A08A'), [soft(s, i, i + 1) * (1 - gone) for i in range(len(sh))], .185)
    c = on(v, [(.62, 1.0)])[0]; g = soft(t, 1.9, 2.3) * (1 - gone); g > .02 and (put_down(p, sprite_bow(P), c[0] - 30, c[1] + 30, g, 1.), 0)
    rest = track([(0, 1.24), (0, .02)], .32, .085, first[-1][3] * -1); m = cl(t, a2 + .8, a2 + 2.0) * (len(rest) + 1); prints(p, v, rest, PAPER, [soft(m, i, i + 1) for i in range(len(rest))], .24); e = max(soft(t, 4.1, 4.5) * (1 - gone), soft(t, a2 + 2.0, a2 + 2.4)); prints(p, v, end, GOLD, e, .24, line=3); e = on(v, [(-1.02, -.20)])[0]; tick(p, (e[0], e[1] - 10), 70, cl(t, a2 + 2.3, a2 + 2.7), GOLD)
def sprite_bow(P):
    """a small sign: a bent back, crossed out (nobody in particular)"""
    if not hasattr(P, 'sb'): P.sb = sprite(lambda q: (q.disc((540, 1120), 92, INK), q.disc((540, 1120), 85, WHITE), put_down(q, pman(P, 'bow', (90, 8), 92, hexa('#C9C4B4'), outer=2.6, inner=1.8), 552, 1176), q.line(ring((540, 1120), 88), 13, RED), q.line([(480, 1058), (600, 1182)], 13, RED)))
    return P.sb
STEPS = S.steps([(0, rush), (1, calm), (3, walkin), (4, shoulder), (6, follow), (7, level), (9, finish), (10, one), (11, eager)]); BACK, HOME = S.end + .2, 1.8; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): page(p); return K.COVER(p)
