"""how-two: one whole prayer of two cycles. The manual is one long folded strip that passes from right to left; a row of nine small figures along its foot shows where we are. Second ink: burgundy.
The surprise: the closed manual opens by itself into the nine drawings, and at the end folds back into its cover, with dawn in a small window."""
from kit import *
inks(second='#8C2F3B', paper='#F6EEDF', mat='#C9953F', matline='#6E4A17'); TURN = .9; S = Script('how-two', 25, secs={6: 29.6}, hold={1: .4, 5: .3, 15: .3, 23: .8, 24: 1.4}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#6B4A52'), hexa('#3A2229')
def MOVE(a, b, x, n):
    """the strip is pulled on by one fold: the crease between two drawings catches the light"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    d = int(round(W * x)); s = 1 - .30 * np.sin(np.pi * x) * np.exp(-np.abs(np.arange(W * 2) - W) / 210.) * np.where(np.arange(W * 2) < W, 1., .45); return (np.hstack([a, b]) * s[None, :, None])[:, d:d + W].astype(f32)
def turnhead(A, a): B = dict(A); B['look'] = a; return B
def poses(P):
    if not hasattr(P, 'N9'): hem(P, -.02); G, X = on_ground(P), sitting(P); D = down(P); P.meshes[1].field = P.f0.copy(); F, B, U = folded(P), bowed(P), standing(P); P.N9 = [(F, 1), (B, 1), (U, 1), (G, 0), (X, 0), (G, 0), (F, 1), (X, 0), (turnhead(X, -55), 0)]; P.D = D
    return P.N9
def cloth(P, long_): P.meshes[1].field = P.f0.copy() if long_ else (hem(P, -.02), P.meshes[1].field)[1]
SHOW = View(66, 8, 100, (0, -.28, Z + .80), (540, 960))
def mini(P, i, k):
    """a small drawing of posture i, k pixels to the metre, printed once: colour and mask"""
    if not hasattr(P, 'mn'): P.mn = {}
    if (i, k) not in P.mn:
        A, l = poses(P)[i]; cloth(P, l); put(P, A); q = Panel(); c = q.C.copy(); v = View(62 if i < 8 else 24, 8, k, (0, 0 if l else -.52 if i in (3, 5) else -.20, Z), (540, 1200)); person(P, q, v, outer=max(2.6, k * .0085), inner=max(1.7, k * .0056), marks=k > 200); m = np.abs(q.C - c).sum(-1) > .02; ys, xs = np.where(m); y0, y1, x0, x1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4; m = cv2.GaussianBlur(cv2.morphologyEx(m[y0:y1, x0:x1].astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)).astype(f32), (0, 0), .8); P.mn[i, k] = (q.C[y0:y1, x0:x1].copy(), m[..., None], (x0 - 540, y0 - 1200)); cloth(P, 1)
    return P.mn[i, k]
def place(p, P, i, k, x, y, a=1., s=1.):
    """a small drawing, its feet at x, y"""
    im, m, o = mini(P, i, k)
    if s != 1: z = (max(int(im.shape[1] * s), 2), max(int(im.shape[0] * s), 2)); im, m, o = cv2.resize(im, z, interpolation=cv2.INTER_AREA), cv2.resize(m[..., 0], z, interpolation=cv2.INTER_AREA)[..., None], (o[0] * s, o[1] * s)
    x0, y0 = int(round(x + o[0])), int(round(y + o[1])); h, w = im.shape[:2]; a0, b0, a1, b1 = max(y0, 0), max(x0, 0), min(y0 + h, HT), min(x0 + w, W)
    if a1 > a0 and b1 > b0: r = np.s_[a0:a1, b0:b1]; q = np.s_[a0 - y0:a1 - y0, b0 - x0:b1 - x0]; p.C[r] = p.C[r] * (1 - m[q] * a) + im[q] * m[q] * a
    return p
def foot(p, P, on, t=9.):
    """the row of nine along the foot of the strip, the open one on gold"""
    p.line([(0, 1838), (W, 1838)], 5, SAGE)
    for i in range(9):
        x = 60 + i * 120; k = i in on
        if k: q = rrect(x - 56, 1716, x + 56, 1832, 14); poly(p, q, GOLD, 0, soft(t, 0, .3))
        place(p, P, i, 58, x, 1828, 1. if k else .55)
    return p
def front(p, x0, y0, x1, y1, dawn=0.):
    """the cover of the manual, with one small figure or a small window on it"""
    poly(p, rrect(x0 + 14, y0 + 18, x1 + 14, y1 + 18, 16), hexa('#B9A88A'), 0); poly(p, rrect(x0, y0, x1, y1, 16), SAGE, 7); p.line([(x0 + 34, y0 + 4), (x0 + 34, y1 - 4)], 5, hexa('#5A1922')); return p
def opened(p, t, P):
    poses(P); a1 = S.u(1); S.words(p, t, 230, size=112, src=None if t < a1 - .1 else 'cannot do better'); X, Y = (196, 516, 836), (850, 1190, 1530); w, h = 300, 318; order = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2)]; k = np.clip((t - .80) / .26, 0, 10)
    rugq = [(24, 1722), (84, 664), (950, 664), (1010, 1722)]; poly(p, rugq, GOLD * .97, 6); poly(p, [(60, 1690), (114, 692), (920, 692), (974, 1690)], WHITE, 4)
    for n, (i, j) in enumerate(order):
        g = float(ease(np.clip(k - n, 0, 1))) if n else 1.
        if g <= .02 or t < .8: continue
        px, py = order[n - 1] if n else (i, j); dx, dy = i - px, j - py; x0, x1, y0, y1 = X[i] - w / 2, X[i] + w / 2, Y[j] - h / 2, Y[j] + h / 2
        if dx > 0: x1 = x0 + w * g
        if dx < 0: x0 = x1 - w * g
        if dy > 0: y1 = y0 + h * g
        shaded(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], WHITE, hexa('#C9B99A'), light=(-.6 * (1 if n % 2 else -1), -.1), depth=w * 1.5, most=.35 + .3 * (1 - g), line=5); g > .98 and (n or t > .25) and (place(p, P, n, 146, X[i], Y[j] + 118, soft(k - n, .9, 1.4) if n else 1.), p.disc((x0 + 34, y0 + 36), 25, SAGE, str(n + 1), PAPER, 34))
    m = soft(t, .12, .72); u = np.cos(np.pi * .5 * soft(t, .72, 1.1)); c = np.array([516, 1190]) * (1 - m) + np.array([X[0], Y[0]]) * m; bw, bh = 500 * (1 - m) + w * m, 680 * (1 - m) + h * m
    if u > .03:  # the closed manual, a figure on its cover; it opens over its left edge
        x0 = c[0] - bw / 2; front(p, x0, c[1] - bh / 2, x0 + bw * u + 1, c[1] + bh / 2); z = bh / 680; u > .98 and (p.disc((c[0] + 14 * z, c[1]), 212 * z, PAPER), place(p, P, 0, 215, c[0] + 14 * z, c[1] + 186 * z, 1., z))
V1 = View(58, 9, 500, (0, -.10, Z), (590, 1650))
def side_view(p, P, A, v=V1, rug=(-1.05, .40), marks=True, long_=1): cloth(P, long_); carpet(p, v, Z, rug, .36); p.press(k=v.k); put(P, A); person(P, p, v, marks=marks); cloth(P, 1); return p
def lift(p, t, P):
    poses(P); a3 = S.u(3); S.words(p, t, 230, n=1 if t < a3 - .1 or t > S.u(4) - .1 else None, src='wash well' if t < a3 - .1 else None, bottom=620); a = standing(P); a['hands'] = {q: (*h[:3], 1) for q, h in a['hands'].items()}; b = raised(P, .5); g = soft(t, a3 - 1.3, a3 - .2); v = View(38, 7, 480, (0, -.02, Z), (600, 1580)); side_view(p, P, blend(a, b, g), v, (-.62, .36)); m = v(np.array([[0, -.68, Z], [0, -1.02, Z]]))[:, :2]; arc(p, m, RED, 13, soft(t, .5, 1.), 46); t > .9 and house(p, m[1] + unit(m[1] - m[0]) * 74, 46 * soft(t, .9, 1.2)); f = t < a3 - .4
    for q in 'LR':
        e = v(np.array([P.joint(f'finger3-3.{q}')]))[0][:2]
        [drop(p, (e[0] + dx, e[1] + 34 + 130 * ((t * .9 + i * .37 + (q == 'L') * .2) % 1)), 10) for i, dx in enumerate((-16, 14))] if f and g < .3 else None
    foot(p, P, range(9) if t > S.u(4) - .1 else (0,), t - S.u(4) if t > S.u(4) - .1 else t)
def book(p, t, P): poses(P); S.words(p, t, 230, n=2, src='opening' if S.of('opening') else None); side_view(p, P, folded(P)); e = V1(np.array([[0, P.joint('head')[1] - .10, .80], [0, -.92, Z + .01]]))[:, :2]; p.line(e, 6, SAGE, soft(t, .3, .9), dash=(20, 14)); p.disc(e[1], 11, SAGE) if t > .9 else None; foot(p, P, (0,), t)
COUNT = (4, 4, 2, 4 - 1, 4, 3, 9); AT = (0, 3.68, 7.05, 9.69, 12.67, 16.43, 18.73, 28.97)  # the words of each verse, and when the reciter (Maher al-Muaiqly) begins it
MEANS = ('In the name of Allah, the Entirely Merciful, the Especially Merciful.', '[All] praise is [due] to Allah, Lord of the worlds', 'The Entirely Merciful, the Especially Merciful,', 'Sovereign of the Day of Recompense.', 'It is You we worship and You we ask for help.', 'Guide us to the straight path', 'The path of those upon whom You have bestowed favor, not of those who have evoked [Your] anger or of those who are astray.')  # Saheeh International, as in verses.json
assert ' '.join(MEANS) == RECITED['verse-1-1-7']['en'].replace(' - ', ' ')
def opening(p, t, P):
    """the seven verses; each one turns to full ink, and its number to gold, when the reciter comes to it"""
    l = S.L[6]; w = l.ar.replace(' \u06dd', '').split(); assert len(w) == sum(COUNT), len(w); y = 250; f = 74; F = lambda z: ImageFont.truetype(str(H / '../noor-kalima/AmiriQuran-Regular.ttf'), z * 2); g = lambda s: F(f).getlength(s, direction='rtl', language='ar') / 2; i = 0; u = t - (l.t0 - S.base)
    for n, c in enumerate(COUNT):
        q = wrap(' '.join(w[i:i + c]), 780, g); i += c; a, b = AT[n:n + 2]; k = soft(u, a - .1, a + .5); p.text('|'.join(q), (868, y), f, INK, ar=True, anchor='ra', fnt='../noor-kalima/AmiriQuran-Regular.ttf', lead=1.95, alpha=.30 + .70 * k); p.disc((918, y + 74), 27, SAGE); p.disc((918, y + 74), 22, GOLD if k > .5 else PAPER, str(n + 1), INK, 32); y += len(q) * f * 1.95 + 20
        if u > a - .1:  # what this verse means, one at a time, under the seven
            z, R = fit(MEANS[n], 864, 46, 2, low=36); e = 1. if n == len(COUNT) - 1 else 1 - soft(u, b - .4, b - .1); p.text('|'.join(R), (516, 1588), z, SAGE, 800, anchor='ma', lead=1.12, alpha=soft(u, a, a + .4) * e)
    p.text(l.ref, (84, 178), 34, SAGE, 700); poses(P); return foot(p, P, (0,), 9)
def tobow(p, t, P): poses(P); a = S.u(8); S.words(p, t, 230, n=3 if t < a - .1 else None, src='words of the bow'); g = soft(t, a - 1.9, a - .3); side_view(p, P, blend(folded(P), bowed(P), g), View(84, 7, 520, (0, -.20, Z), (540, 1640)), (-1.0, .45)); foot(p, P, (1,), t); k = soft(t, a - .3, a + .3); q = View(84, 7, 520, (0, -.20, Z), (540, 1640))(np.array([[0, .22, Z + 1.13], [0, -.74, Z + 1.13]]))[:, :2]; k > 0 and p.line(q, 8, RED, k, dash=(24, 15))
def torise(p, t, P):
    poses(P); a = S.u(10); S.words(p, t, 230, n=4 if t < a - .1 else None, src='except when rising' if t < a - .1 else 'words of the bow'); u = standing(P); u['hands'] = {q: (*h[:3], 1) for q, h in u['hands'].items()}; v = View(84, 7, 425, (0, -.20, Z), (540, 1650)); side_view(p, P, blend(bowed(P), u, soft(t, .5, 2.0)), v, (-1.0, .45)); q = v(np.array([[0, .24, Z + .10], [0, .24, Z + 1.66]]))[:, :2]; arc(p, q, RED, 11, soft(t, 1.9, 2.5), 44); p.tick((250, 1290), 72, cl(t, 2.4, 2.8)); foot(p, P, (2,), t)
def ground3(p, t, P):
    """down, sit, down: three frames and one arrow through them"""
    poses(P); a12, a13 = S.u(12), S.u(13); S.words(p, t, 230, n=5 if t < a12 - .1 else None, src='words of the bow' if t < a13 - .1 else 'forgive me', bottom=590); on = (0, 2) if a12 - .1 < t < a13 - .1 else (1,) if t > a13 - .1 else (0, 1, 2)
    for j, i in enumerate((3, 4, 5)):
        k = soft(t, .1 + j * .55, .5 + j * .55); y0 = 700 + j * 335
        if k <= 0: continue
        c = p.C.copy(); q = rrect(150, y0, 930, y0 + 316, 22); hot = j in on and t > a12 - .1; poly(p, q, mix(WHITE, GOLD, .38) if hot else WHITE, 6); p.line([(190, y0 + 280), (890, y0 + 280)], 5); place(p, P, i, 290 if j != 1 else 290, 540, y0 + 284, 1.); p.disc((196, y0 + 46), 28, SAGE, str(i + 1), PAPER, 38); p.C = c * (1 - k) + p.C * k
    for j in range(2): k = soft(t, .6 + j * .55, .9 + j * .55); arc(p, bez((950, 860 + j * 335), (1034, 1030 + j * 335), (952, 1190 + j * 335)), RED, 12, k, 42)
    foot(p, P, [(3, 4, 5)[j] for j in on], t)
def wheel(p, t, P):
    """one cycle is one turn of a wheel; it rolls on once more"""
    poses(P); S.words(p, t, 230, src='order' if S.of('order') else None); R = 330; g = soft(t, .1, 1.0); d = S.L[16].t0 - S.L[15].t0; r = soft(t, 1.7, d - .9); x = 440 + 170 * r; y = 1660 - R; p.line([(0, 1664), (W, 1664)], 7); p.disc((x, y), R * g + 1, INK); p.disc((x, y), (R - 12) * g + .5, GOLD)
    a0 = r * 2 * np.pi
    for n, i in enumerate((0, 1, 2, 3, 4, 5)):
        b = a0 + n * np.pi / 3 - np.pi / 2; c = np.array([x + np.cos(b) * R * .66 * g, y + np.sin(b) * R * .66 * g]); g > .3 and (p.disc(c, 92 * g, WHITE), place(p, P, i, 88, c[0], c[1] + 72 * g, 1., g))
    p.disc((x, y), 84 * g + 1, SAGE, ('2' if r > .85 else '1') if g > .8 else None, PAPER, 118); r > .02 and arc(p, ring((x, y), R + 46, -118, -118 + 60, 30), RED, 13, soft(r, 0, .5), 48) if y - R - 46 > 680 or True else None; foot(p, P, (0, 1, 2, 3, 4, 5) if r < .3 else (6,), t)
def words_(p, t, P):
    """sitting, the words above, one at a time"""
    poses(P); a = S.u(17); S.words(p, t, 230, n=6 if t < a - .1 else None, src='taught word by word' if t < S.u(21) - .1 else 'prayer for the Prophet', bottom=760); v = View(36, 10, 640, (0, -.22, Z), (540, 1610)); side_view(p, P, P.N9[4][0], v, (-.95, .30), long_=0); foot(p, P, (7,), t)
def peace(p, t, P):
    """from behind: the head to the right until the cheek shows, then to the left"""
    poses(P); a = S.u(23); S.words(p, t, 230, n=7 if t < a - .1 else None, src='peace to the right'); L_ = S.L[23].t1 - S.L[23].t0; h1, h2 = soft(t, .3, 1.1), soft(t, max(a + L_ * .75, 2.2), max(a + L_ * .75, 2.2) + 1.2); v = View(180, 14, 720, (0, -.10, Z), (516, 1650)); side_view(p, P, turnhead(P.N9[4][0], -66 * h1 + 132 * h2), v, (-.60, .30), long_=0); c = v(np.array([P.joint('head')]))[0][:2]
    for s, k in ((1, soft(t, .5, 1.2) * (1 - h2)), (-1, h2)): A_ = np.linspace(-90 + s * 18, -90 + s * 86, 30); k > .02 and arc(p, np.stack([c[0] + np.cos(np.radians(A_)) * 200, c[1] - 10 + np.sin(np.radians(A_)) * 130], 1), RED, 15, k, 54)
    foot(p, P, (8,), t)
def dawn(p, t, P):
    """the strip folds back into the manual"""
    poses(P); S.words(p, t, 230, size=116); g = 1 - soft(t, .1, 1.5); poly(p, [(60, 1722), (150, 740), (890, 740), (976, 1722)], GOLD * .97, 6); poly(p, [(96, 1690), (180, 768), (860, 768), (940, 1690)], WHITE, 4); c = (516, 1235); w, h = 470, 640
    for n in range(8, 0, -1):
        o = (n * 92) * g
        if o > 2: x = c[0] - w / 2 + o; shaded(p, [(x, c[1] - h / 2 + 8), (min(x + w, W + 40), c[1] - h / 2 + 8), (min(x + w, W + 40), c[1] + h / 2 - 8), (x, c[1] + h / 2 - 8)], WHITE, hexa('#C9B99A'), light=(-.7 * (-1) ** n, 0), depth=260, most=.4, line=4)
    front(p, c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2); b = (c[0] - 120, c[1] - 170, c[0] + 152, c[1] + 130); k = soft(t, 1.2, 3.4); G = np.linspace(0, 1, b[3] - b[1])[:, None, None]; q = p.C.copy(); sky = hexa('#2A3354') * (1 - G) + (hexa('#F0B27A') * k + hexa('#3A4466') * (1 - k)) * G ** 2 + hexa('#2A3354') * (G - G ** 2); p.C[b[1]:b[3], b[0]:b[2]] = np.clip(sky, 0, 255) * GRAIN[b[1]:b[3], b[0]:b[2]]
    y = b[3] - 74; p.line([(b[0], y - 26), (b[2], y - 26)], 5 * k + .6, hexa('#FBE3B4')); poly(p, [(b[0] + 4, b[3]), (b[0] + 4, y + 30), (b[0] + 84, y - 34), (b[0] + 166, y + 30), (b[2] - 4, y + 30), (b[2] - 4, b[3])], hexa('#1C2036'), 0); p.line([(b[0], b[1]), (b[2], b[1]), (b[2], b[3]), (b[0], b[3]), (b[0], b[1])], 13); p.line([((b[0] + b[2]) / 2, b[1]), ((b[0] + b[2]) / 2, b[3])], 7); [p.disc((b[0] + u * 272, b[1] + v_ * 300), 3.4 * (1 - k * .6), PAPER) for u, v_ in ((.16, .16), (.36, .30), (.66, .12), (.86, .26))]
STEPS = S.steps([(0, opened), (2, lift), (5, book), (6, opening), (7, tobow), (9, torise), (11, ground3), (15, wheel), (16, words_), (22, peace), (24, dawn)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
