"""how-travel: the prayer on a journey. A booklet of travel coupons; every coupon is torn off along its holes. Second ink: petrol blue.
The surprise: "cut here": two of the four gold wheels are cut out of the paper along a dotted line and drop off the page, and real holes stay behind."""
from kit import *
inks(second='#1F5673', paper='#F4EEDD', mat='#C9853B', matline='#6E3F17'); MOVE = tear; TURN = .85; S = Script('how-travel', 13, hold={0: .3, 3: .6, 6: .3, 8: .5, 11: .4, 12: 1.4}); BODY = Body; Z = FLOOR; CASE, CD, SKYB = hexa('#2F6E86'), hexa('#133B4C'), hexa('#BFDDE6'); FILL[PANTS], DOT[PANTS] = hexa('#5B6B72'), hexa('#2A3438')
def ticket(p, n=0):
    """a coupon: holes along the upper and lower edge, a round notch on both sides"""
    for y in (16, HT - 16): [p.disc((x, y), 8, TABLE.mean((0, 1))) for x in range(18, W, 36)]
    q = rrect(34, 52, W - 34, HT - 52, 34); p.line(np.vstack([q, q[:1]]), 6, SAGE); [(p.disc((x, 1790), 34, SAGE), p.disc((x, 1790), 28, TABLE.mean((0, 1)))) for x in (0, W)]; return p.line([(40, 1790), (W - 40, 1790)], 5, SAGE, dash=(18, 14))
def wheel(p, x, y, r, a=0., k=1.):
    """a gold wheel: one cycle of the prayer"""
    if r < 2 or k <= 0: return p
    p.disc((x, y), r, INK); p.disc((x, y), r * .90, GOLD); p.disc((x, y), r * .62, INK); p.disc((x, y), r * .55, hexa('#F8D98A')); [p.line([(x, y), (x + np.cos(a + i * 1.2566) * r * .56, y + np.sin(a + i * 1.2566) * r * .56)], r * .12) for i in range(5)]; return p.disc((x, y), r * .17, INK)
def parcel(p, x, y, s, a=0.):
    """a small parcel, x, y = the middle of its bottom edge"""
    if s < .05: return p
    c, n = np.cos(a), np.sin(a); f = lambda q: np.array([(u * c - v * n + x, u * n + v * c + y) for u, v in np.asarray(q, float) * s]); shaded(p, f([(-90, -130), (90, -130), (90, 0), (-90, 0)]), WHITE, hexa('#C9B78E'), depth=130 * s, pitch=9); poly(p, f([(-15, -130), (15, -130), (15, 0), (-15, 0)]), RED, 3); poly(p, f([(-90, -78), (90, -78), (90, -52), (-90, -52)]), RED, 3); [poly(p, f(np.vstack([bez((0, -132), (g * 20, -196), (g * 74, -176)), bez((g * 74, -176), (g * 84, -140), (0, -132))])), RED, 4) for g in (-1, 1)]; return p.disc(f([(0, -134)])[0], 13 * s, hexa('#8E2F1C'))
def case(p, x, y, s=1., tilt=0., wheels=0., spin_=0., on=0.):
    """a suitcase on the ground at y; wheels 0..1 = how far its two wheels are under it; on = the parcel tied to it"""
    c, n = np.cos(tilt), np.sin(tilt); r = 42 * s; h = 60 * s * wheels; f = lambda q: np.array([(u * c - v * n + x, u * n + v * c + y - h) for u, v in np.asarray(q, float) * s]); p.line(f([(-70, -420), (-70, -560), (70, -560), (70, -420)]), 24 * s, INK); p.line(f([(-70, -420), (-70, -560), (70, -560), (70, -420)]), 11 * s, hexa('#CFC8B2'))
    shaded(p, f(rrect(-165, -430, 165, 0, 44)), CASE, CD, depth=420 * s, pitch=10, line=6.5); [p.line(f([(u, -412), (u, -18)]), 5, CD) for u in (-104, -52, 52, 104)]; [poly(p, f(rrect(u - 16, -442, u + 16, 10, 8)), hexa('#C98F55'), 4.5) for u in (-78, 78)]; [poly(p, f(rrect(u - 24, -250, u + 24, -206, 6)), GOLD, 4.5) for u in (-78, 78)]
    if wheels > .5: [wheel(p, *f([(u, 18)])[0], r, spin_ + i) for i, u in enumerate((-112, 112))]
    if on > 0: e = f([(0, -432)])[0]; parcel(p, e[0], e[1], 1.05 * s * on, tilt)
    return p
def gift(p, t, P):
    ticket(p); S.words(p, t, 230, size=120 if t < S.u(1) - .1 else 108, src=None if t < S.u(1) - .1 else 'charity'); a1, a2, a3 = S.u(1), S.u(2), S.u(3); y0 = 1590; p.line([(80, y0), (1000, y0)], 7); u = soft(t, .1, 1.5); R = 66; X = 300; w = soft(t, 1.0, 1.5)
    for i, x1 in enumerate((X - 112, X + 112)): x = 470 + 150 * i + (x1 - 470 - 150 * i) * soft(t, .15 + .1 * i, 1.35); w < 1 and wheel(p, x, y0 - 42 - 20 * (1 - u), 42 + 20 * (1 - u), (x - x1) / 60)
    m = soft(t, 1.7, 2.5)
    if m < 1: [wheel(p, (770, 920)[i] + (845 - (770, 920)[i]) * m, y0 - 62 * (1 - .4 * m), 62 * (1 - m), m * 3 * (-1) ** i) for i in (0, 1)]
    case(p, X, y0, 1., 0., w, 0., 0.) if w > 0 else case(p, X, y0 - 0, 1.)
    if t > a1 - .1 and t < a3 - .1:  # the road in danger, then the safe road
        k = soft(t, a1, a1 + .4) * (1 - soft(t, a3 - .5, a3 - .1)); safe = t > a2 - .05; c = np.array([800, 1000]); q = np.array([(0, -150), (140, 95), (-140, 95)]) + c
        if not safe: poly(p, q, GOLD, 10, k); p.text('!', c + [0, 30], 170, INK, 900, anchor='mm', alpha=k)
        else: poly(p, [(c[0] - 40, 850), (c[0] + 40, 850), (c[0] + 150, 1110), (c[0] - 150, 1110)], hexa('#8D8B7C'), 7, k); p.line([(c[0], 868), (c[0], 1100)], 9, WHITE, dash=(36, 24), alpha=k); p.text('?', c + [170, -70], 170, RED, 900, anchor='mm', alpha=soft(t, a2 + .3, a2 + .7) * k)
    g = cl(t, a3 + .5, a3 + 1.5); g = float(ease(g)); xy = (1 - g) ** 2 * np.array([845, y0]) + 2 * g * (1 - g) * np.array([700, 560]) + g * g * np.array([X, y0 - 492]); parcel(p, *xy, 1.35 * m - .30 * g)
def home(p, x, y, w, h, col, roof='#B5432A'):
    poly(p, [(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)], hexa(col), 6); poly(p, [(x - w / 2 - 18, y - h), (x, y - h - w * .42), (x + w / 2 + 18, y - h)], hexa(roof), 6); poly(p, rrect(x - 20, y - 78, x + 20, y, 6), SAGE, 5); return [poly(p, rrect(x + g * w * .27 - 19, y - h + 34, x + g * w * .27 + 19, y - h + 78, 4), SKYB, 4) for g in (-1, 1)]
def car(p, x, y, s, a):
    b = np.array([(-170, -40), (-160, -92), (-96, -104), (-52, -170), (62, -170), (112, -104), (166, -92), (174, -40)]) * s + [x, y]; shaded(p, b, RED, hexa('#6E1F10'), depth=130 * s, pitch=8, line=6); poly(p, np.array([(-78, -108), (-42, -156), (0, -156), (0, -108)]) * s + [x, y], SKYB, 4); poly(p, np.array([(12, -108), (12, -156), (52, -156), (88, -108)]) * s + [x, y], SKYB, 4)
    poly(p, np.array(rrect(-60, -222, 40, -172, 8)) * s + [x, y], CASE, 4); return [(p.disc((x + g * 100 * s, y - 36 * s), 38 * s, INK), p.disc((x + g * 100 * s, y - 36 * s), 17 * s, hexa('#D5CFB8')), p.line([(x + g * 100 * s, y - 36 * s), (x + g * 100 * s + np.cos(a) * 17 * s, y - 36 * s + np.sin(a) * 17 * s)], 5)) for g in (-1, 1)]
def leave(p, t, P):
    ticket(p); S.words(p, t, 230, n=1, src='last houses'); d = S.L[5].t0 - S.L[4].t0; y = 1500; [home(p, *q) for q in ((136, y, 150, 170, '#FFFBF1'), (320, y, 160, 250, '#EED9B0', '#8A4B35'), (500, y, 150, 150, '#FFFBF1'))]; poly(p, [(46, y), (1034, y), (1034, y + 92), (46, y + 92)], hexa('#A9A694'), 6); p.line([(60, y + 48), (1020, y + 48)], 8, WHITE, dash=(54, 36)); L = 640; k = soft(t, .3, d - .6); x = 30 + 830 * k; ok = x - 150 > L
    p.line([(L, 800), (L, y + 92)], 10, SAGE if ok else RED, soft(t, .1, .7), dash=(28, 19)); car(p, x, y + 70, .92, (x - 100) / 34); e = cl(t, d - 1.05, d - .7); p.tick((860, 960), 100, e) if ok else None
def dial(p, x, y, r, kind, k=1.):
    """the five times: where the sun stands"""
    if k <= .02: return p
    r = r * (.6 + .4 * k); g = np.zeros((HT, W), np.uint8); cv2.circle(g, (int(x * 8), int(y * 8)), int(r * 8), 255, -1, cv2.LINE_AA, 3); m = (g / 255. * k).astype(f32)[..., None]; q = Panel(); sky = {'noon': '#BFDDE6', 'afternoon': '#D7E2CF', 'night': '#22344F', 'dawn': '#F3D3B0', 'sunset': '#E79A63'}[kind]; poly(q, [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], hexa(sky), 0); h = y + r * .42
    def sun(a, b, s=.26): [q.line([(a + np.cos(c) * r * s * 1.35, b + np.sin(c) * r * s * 1.35), (a + np.cos(c) * r * s * 1.75, b + np.sin(c) * r * s * 1.75)], 5) for c in np.arange(12) * np.pi / 6]; q.disc((a, b), r * s + 4, INK); q.disc((a, b), r * s, GOLD)
    if kind == 'noon': sun(x, y - r * .40)
    if kind == 'afternoon': sun(x + r * .46, y - r * .02)
    if kind in ('dawn', 'sunset'): sun(x, h, .36)
    if kind == 'night': a = np.linspace(-2.0, 2.0, 40); s = r * .36; c = np.array([x - r * .05, y - r * .25]); poly(q, np.vstack([np.stack([c[0] - np.cos(a) * s + s * .3, c[1] + np.sin(a) * s], 1), np.stack([c[0] - np.cos(a[::-1]) * s * .5 + s * .3, c[1] + np.sin(a[::-1]) * s], 1)]), hexa('#F3E7C2'), 0); [q.disc((x + u * r, y + v * r), 4, hexa('#F3E7C2')) for u, v in ((.45, -.5), (.62, -.05), (-.6, .05), (.2, .1))]
    poly(q, [(x - r, h), (x + r, h), (x + r, y + r), (x - r, y + r)], hexa('#B9A26E' if kind != 'night' else '#101B2C'), 0); q.line([(x - r, h), (x + r, h)], 5)
    if kind in ('dawn', 'sunset'): g_ = 1 if kind == 'sunset' else -1; arc(q, [(x, h + r * (.32 - .22 * g_)), (x, h + r * (.32 + .22 * g_))], INK if kind == 'dawn' else WHITE, 7, 1, 24)
    p.C = (p.C * (1 - m) + q.C * m).astype(f32); o = ring((x, y), r); return p.line(np.vstack([o, o[:1]]), 7, alpha=k)
def hole(p, x, y, r, k):
    """a real hole: the dark table shows, with the shadow of the paper's edge"""
    if k <= 0: return p
    m = np.zeros((HT, W), np.uint8); cv2.circle(m, (int(x * 8), int(y * 8)), int(r * 8), 255, -1, cv2.LINE_AA, 3); m = (m / 255.).astype(f32); s = cv2.GaussianBlur(np.roll(m, (9, 7), (0, 1)), (0, 0), 7); q = TABLE * (.42 + .58 * s[..., None]); p.C = (p.C * (1 - m[..., None]) + q * m[..., None]).astype(f32); return p
def cutout(p, t, P):
    a6 = S.u(6); one = t < a6 - .12; ticket(p); S.words(p, t, 230, n=2 if one else 3, src='four cycles in Madinah'); X = (200, 540, 880); o = 1.5; r = 52
    if t < a6 + .1:
        k0 = 1 - soft(t, a6 - .15, a6 + .1); C0 = p.C.copy(); falling = []
        for i, kind in enumerate(('noon', 'afternoon', 'night')):
            dial(p, X[i], 850, 124, kind, soft(t, .05 + .15 * i, .4 + .15 * i)); a = o + i * .45; f = max(t - a - .5, 0)
            for j in range(4):
                x, y = X[i] + (-62, 62)[j % 2], (1090, 1090, 1214, 1214)[j]; kk = cl(t, .2 + .1 * i + .05 * j, .4 + .1 * i + .05 * j)
                if j < 2 or f <= 0: wheel(p, x, y, r * kk, .3 * j)
                else: hole(p, x, y, r + 7, 1.); falling.append((x + (16 if j == 3 else -16) * f * 3, y + 1500 * f * f, r, f * 4 * (-1) ** j))
            q = rrect(X[i] - 130, 1150, X[i] + 130, 1282, 40); f <= 0 and p.line(np.vstack([q, q[:1]]), 7, RED, soft(t, a - .5, a + .1), dash=(20, 13)); 
            if a - .5 < t < a + .5: e = q[int(np.clip((t - a + .5) / .6, 0, 1) * (len(q) - 1))]; scissors(p, e[0], e[1], t)
        [wheel(p, *w) for w in falling if w[1] < HT + 80]; p.C = p.C * k0 + C0 * (1 - k0) if k0 < 1 else p.C
    else:
        for i, (kind, n) in enumerate((('dawn', 2), ('sunset', 3))):
            x = (300, 780)[i]; dial(p, x, 880, 160, kind, soft(t, a6 + .1 + .2 * i, a6 + .5 + .2 * i)); [wheel(p, x + (j - (n - 1) / 2) * 128, 1150, 58 * cl(t, a6 + .4 + .2 * i + .08 * j, a6 + .6 + .2 * i + .08 * j), .3 * j) for j in range(n)]; lock(p, x, 1410, 1.1, soft(t, a6 + 1.1 + .3 * i, a6 + 1.6 + .3 * i))
def scissors(p, x, y, t):
    o = .30 + .22 * np.sin(t * 22)
    for g in (-1, 1): u = np.array([np.cos(g * o * .5 - .9), np.sin(g * o * .5 - .9)]); p.line([np.array([x, y]) - u * 46, np.array([x, y]) + u * 66], 13, INK); c = np.array([x, y]) + u * 88 + np.array([-u[1], u[0]]) * 14 * g; p.line(ring(c, 25), 11, SAGE)
    return p.disc((x, y), 7, WHITE)
def lock(p, x, y, s, k):
    if k <= 0: return p
    z = -40 * (1 - soft(k, .4, .8)) * s; p.line(np.vstack([[(x - 44 * s, y)], ring((x, y - 66 * s + z), 44 * s, 180, 360, 30), [(x + 44 * s, y + min(z + 10, 0))]]), 24 * s, INK, alpha=k); p.line(np.vstack([[(x - 44 * s, y)], ring((x, y - 66 * s + z), 44 * s, 180, 360, 30), [(x + 44 * s, y + min(z + 10, 0))]]), 12 * s, hexa('#D5CFB8'), alpha=k); poly(p, rrect(x - 76 * s, y - 14 * s, x + 76 * s, y + 104 * s, 16 * s), SAGE, 6, k); p.disc((x, y + 34 * s), 13 * s, INK) if k > .5 else None; return p.line([(x, y + 34 * s), (x, y + 66 * s)], 9 * s, alpha=k)
NAMES = ('dawn', 'noon', 'afternoon', 'sunset', 'night')
def ribbon(p, x0, x1, y, k, col=RED):
    """a ribbon round two of them, tied with a bow in the middle"""
    if k <= 0: return p
    m = (x0 + x1) / 2; q = np.vstack([bez((m, y + 170), (x0 - 150, y + 184), (x0 - 122, y)), bez((x0 - 122, y), (x0 - 110, y - 150), (m, y - 128)), bez((m, y - 128), (x1 + 110, y - 150), (x1 + 122, y)), bez((x1 + 122, y), (x1 + 150, y + 184), (m, y + 170))]); p.line(q, 20, INK, k); p.line(q, 11, col, k); b = soft(k, .8, 1.)
    if b > 0: [poly(p, np.vstack([bez((m, y + 170), (m + g * 40 * b, y + 104), (m + g * 96 * b, y + 134)), bez((m + g * 96 * b, y + 134), (m + g * 100 * b, y + 188), (m, y + 170))]), col, 4.5) for g in (-1, 1)]; [p.line(bez((m, y + 174), (m + g * 20, y + 210 * b), (m + g * 52 * b, y + 170 + 80 * b)), 12, col) for g in (-1, 1)]; p.disc((m, y + 171), 15, hexa('#8E2F1C'))
    return p
def join(p, t, P):
    ticket(p); a8 = S.u(8); S.words(p, t, 230, n=4, src='joined noon with afternoon', size=108); pos = {'dawn': (540, 772), 'noon': (330, 1072), 'afternoon': (750, 1072), 'sunset': (330, 1452), 'night': (750, 1452)}; g = [soft(t, a8 + .1, a8 + .9), soft(t, a8 + 1.0, a8 + 1.8)]
    for i, n in enumerate(NAMES): x, y = pos[n]; j = 0 if n in ('noon', 'afternoon') else 1; x += (540 - x) * .42 * (g[j] if n != 'dawn' else 0); dial(p, x, y, 96, n, soft(t, .05 + .12 * i, .4 + .12 * i))
    for j, y in enumerate((1072, 1452)): x = 210 - 210 * .42; ribbon(p, 540 - x, 540 + x, y, soft(t, a8 + .7 + .9 * j, a8 + 1.4 + .9 * j))
def shift(A, d): d = np.array(d, float); B = dict(A); B['root'] = np.asarray(A['root'], float) + d; B['hands'] = {q: (h[0] + d, *h[1:]) for q, h in A['hands'].items()}; B['feet'] = {q: (h[0] + d, *h[1:]) for q, h in A['feet'].items()}; return B
def behind(p, t, P):
    """the leader in front, the row behind him; the traveller's four wheels are the same four"""
    ticket(p); S.words(p, t, 230, n=5, src='local leader'); d = S.L[10].t0 - S.L[9].t0; v = View(64, 13, 400, (0, -.50, Z), (565, 1570)); p.flat(v, [(-1.25, -.46), (.92, -.46), (.92, .40), (-1.25, .40)], Z, MAT); p.flat(v, [(-.36, -1.74), (.36, -1.74), (.36, -1.02), (-.36, -1.02)], Z, MAT); p.press(k=v.k); F = folded(P); at = [(0, -1.42, 0), (-.95, 0, 0), (-.32, 0, 0), (.32, 0, 0)]
    for i in (1, 2, 0, 3): put(P, shift(F, at[i])); person(P, p, v, outer=4.6, inner=3., marks=False)
    for i, o in ((0, .4), (3, d * .55)):
        c = v(np.array([[at[i][0], at[i][1], .93]]))[0][:2] + [0, -96]; k = soft(t, o, o + .5); [wheel(p, c[0] + (j - 1.5) * 62, c[1], 29 * cl(k, j * .15, .55 + j * .15), j) for j in range(4)]
    a, b = [v(np.array([[at[i][0], at[i][1], .93]]))[0][:2] + [0, -150] for i in (0, 3)]; arc(p, bez(a, (a + b) / 2 + [0, -110], b + [-20, -6]), RED, 12, soft(t, d * .35, d * .55), 44); c = v(np.array([[.86, .16, Z]]))[0][:2]; case(p, c[0] - 10, c[1] + 10, .50, 0., 1.)
def howfar(p, t, P):
    ticket(p); a11 = S.u(11); S.words(p, t, 230, src='four mail stages', size=112); x0, x1 = 200, 470; poly(p, [(x0, 700), (x1, 700), (x1, 1700), (x0, 1700)], hexa('#A9A694'), 6); p.line([((x0 + x1) / 2, 712), ((x0 + x1) / 2, 1690)], 10, WHITE, dash=(56, 38)); k = soft(t, .2, a11 + .6); top = 1690 - 960 * k; poly(p, [(500, top), (612, top), (612, 1690), (500, 1690)], GOLD, 5); [p.line([(500, 1690 - i * 48), (500 + (34 if i % 2 == 0 else 20), 1690 - i * 48)], 5) for i in range(1, 20) if 1690 - i * 48 > top + 6]
    [p.text(str(n), (602, 1690 - n * 9.6), 46, INK, 800, anchor='rm') for n in (20, 40, 60, 80) if 1690 - n * 9.6 > top + 24]; f = soft(t, a11 + .4, a11 + .9); y8 = 1690 - 80 * 9.6
    if f > 0: p.line([(636, y8 + 6), (636, y8 - 170 * f)], 11); wv = np.linspace(0, 1, 20); poly(p, np.vstack([np.stack([636 + 320 * wv * f, y8 - 168 * f + 8 * np.sin(wv * 6 + t * 3)], 1), np.stack([636 + 320 * wv[::-1] * f, y8 - 70 * f + 8 * np.sin(wv[::-1] * 6 + t * 3)], 1)]), RED, 6); f > .9 and p.text('80 km', (796, y8 - 118), 80, WHITE, 900, anchor='mm')
    g = soft(t, .5, 1.); c = np.array([800, 1360]); poly(p, rrect(c[0] - 150, c[1] - 150, c[0] + 150, c[1] + 190, 16), WHITE, 6, g); poly(p, rrect(c[0] - 150, c[1] - 150, c[0] + 150, c[1] - 76, 16), SAGE, 6, g); [p.line([(c[0] + u, c[1] - 178), (c[0] + u, c[1] - 128)], 13, INK, alpha=g) for u in (-80, 80)]; p.text('?', c + [0, 62], 200, RED, 900, anchor='mm', alpha=soft(t, .9, 1.4))
def away(p, t, P):
    ticket(p); S.words(p, t, 230, src=None, size=124); k = soft(t, -.4, 5.2); vp = np.array([700, 800]); poly(p, [vp + [-10, 0], vp + [10, 0], (1040, 1760), (40, 1760)], hexa('#A9A694'), 6); p.line([(46, 800), (1034, 800)], 6); [p.line([vp + (np.array([540, 1760]) - vp) * a ** 2, vp + (np.array([540, 1760]) - vp) * (a + .055) ** 2], 3 + 13 * a, WHITE) for a in ((i + (t * .55) % 1) / 7 for i in range(0, 7)) if a < .93]; shaded(p, np.vstack([bez((46, 800), (180, 690), (380, 800))]), hexa('#C9B98B'), hexa('#8A7A4A'), depth=90, line=5); q = ring((880, 800), 74, 180, 360, 40); poly(p, q, GOLD, 5); a = 1 - .62 * k; c = vp + (np.array([500, 1650]) - vp) * a; case(p, c[0], c[1], a * 1.05, .05 * np.sin(t * 5) * a, 1., t * 6, 1.)
STEPS = S.steps([(0, gift), (4, leave), (5, cutout), (7, join), (9, behind), (10, howfar), (12, away)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
