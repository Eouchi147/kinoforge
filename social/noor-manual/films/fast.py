"""how-fast: one day of fasting. The whole film hangs on the two threads of the story: a day is one thread that is black, then white, then black again; it lies over every picture and the sun or the moon goes along it.
A page opens the way the day does: a white line runs across, and the dark parts above and below it. Second ink: indigo. The man of the story was a Companion: only his pillow is seen, no hand.
The surprise: the two threads on the bed grow until one of them is the night and the other the first light."""
from more import *
inks(second='#3E4A86', paper='#EDEEE8', mat='#6C7BB0', matline='#2C3560'); TURN = .9; S = Script('how-fast', 13, hold={2: .5, 3: 1.1, 4: .5, 5: .5, 6: 1.1, 8: .9, 9: 1.2, 10: 1.8, 12: 1.6}); BODY = Body; FILL[PANTS], DOT[PANTS] = hexa('#5C6178'), hexa('#343850'); Z = FLOOR
YOU, YOUD = hexa('#E9B04A'), hexa('#A8701F'); BLACK, BLACKL, PALE, PALED = hexa('#2A2D3A'), hexa('#7A7F96'), hexa('#FFFDF4'), hexa('#A9A89A'); LAND, LANDD = hexa('#C9B489'), hexa('#9C865A'); NIGHT2 = hexa('#3A4478'); YD = 716; XA, XB = 268, 812
def thread(p, pts, w, col, lay, k=1., line=True, alpha=1.):
    """a spun thread: its strands lean, every one the same way"""
    q = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; L = d[-1] * float(np.clip(k, 0, 1))
    if L < 2: return p
    at = lambda s: np.stack([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])], -1); r = at(np.linspace(0, L, max(int(L / 9), 2))); line and p.line(r, w + 8, INK, alpha=alpha); p.line(r, w, col, alpha=alpha)
    for s in np.arange(w * .8, L - w * .5, w * .92): a, b = at(s - w * .34), at(s + w * .34); u = unit(b - a); n = np.array([-u[1], u[0]]); p.line([a + n * w * .36, b - n * w * .36], max(w * .13, 2), lay, alpha=alpha)
    return p
def sunny(p, x, y, r): [p.line([(x + np.cos(w) * r * 1.24, y + np.sin(w) * r * 1.24), (x + np.cos(w) * r * 1.62, y + np.sin(w) * r * 1.62)], 6, INK) for w in np.linspace(0, 2 * np.pi, 11)[:-1]]; p.disc((x, y), r + 5, INK); return p.disc((x, y), r, hexa('#F2A92E'))
def day(p, h):
    """the day as one thread; h = 0 the evening before, 1 the first light, 2 the sunset, 3 the night after"""
    x = float(np.interp(h, [0, 1, 2, 3], [70, XA, XB, 1010])); c = lambda a, b: [(a, YD), (b, YD)]; thread(p, c(-20, XA), 20, BLACK, BLACKL); thread(p, c(XB, 1100), 20, BLACK, BLACKL); thread(p, c(XA, XB), 20, PALE, PALED)
    for q in (XA, XB): p.line([(q, YD - 20), (q, YD + 20)], 13, INK); p.line([(q, YD - 17), (q, YD + 17)], 6, GOLD)
    if 1 <= h <= 2: sunny(p, x, YD, 27)
    else: p.disc((x, YD), 34, INK); moon(p, x, YD, 29, 24, 0)
def opens(a, b, x, n=0):
    """a white line runs along the page like the first light, and the old page parts above and below it"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    y = 1060; k = cl(x, 0, .38)
    if x < .38: out = a.copy(); e = int(W * float(ease(k))); out[y - 11:y + 11, :e] = INK; out[y - 6:y + 6, :max(e - 5, 0)] = PALE; return out.astype(f32)
    g = float(ease(cl(x, .38, 1.))); u, d = int(y * g), int((HT - y) * g); out = b.copy(); Y = np.arange(HT, dtype=f32); s = .34 * (1 - g) * (np.exp(-np.maximum(Y - (y - u), 0) / 60) + np.exp(-np.maximum(y + d - Y, 0) / 60)) * (Y >= y - u) * (Y <= y + d); out = out * (1 - s[:, None, None])
    if y - u > 0: out[:y - u] = a[u:y]; out[max(y - u - 6, 0):y - u] = PALE; out[y - u:y - u + 5] = INK
    if HT - y - d > 0: out[y + d:] = a[y:HT - d]; out[y + d:y + d + 6] = PALE; out[max(y + d - 5, 0):y + d] = INK
    return out.astype(f32)
MOVE = opens
def dim(p, y0, k, col=NIGHT2): p.C[y0:] = p.C[y0:] * (1 - k + k * np.asarray(col, f32) / 255.); return p
def stars(p, x0, x1, y0, y1, a, n=40, seed=3): [p.disc((x0 + w[0] * (x1 - x0), y0 + w[1] * (y1 - y0)), 2.4 + 3.4 * w[2], hexa('#FBF0CF'), alpha=float(np.clip(a * 1.5 - w[2] * .5, 0, 1))) for w in (np.random.default_rng(seed + i).uniform(0, 1, 3) for i in range(n))] if a > .02 else None
def pillow(p, t, P):
    """a bed from above: the ends of two threads come out from under the pillow. The light of the moon goes over them, all night, and they become the same grey"""
    a1, a2 = S.u(1), S.u(2); d = S.u(3) - TURN; n = soft(t, a2 - .2, a2 + 1.8)
    def bed(p):
        tint(p, (0, 700, W, HT), hexa('#DDE1EA')); [p.line([(0, y), (W, y)], w, c) for y, w, c in ((1716, 10, SAGE), (1744, 5, SAGE), (1772, 10, SAGE))]
        for x0, y0, x1, y1 in ((90, 1560, 420, 1640), (700, 1600, 1010, 1540), (60, 760, 170, 830)): p.line(bez((x0, y0), ((x0 + x1) / 2, y0 - 40), (x1, y1)), 4, hexa('#A9AFC2'))
        p.line([(0, 700), (W, 700)], 7)
    once(p, 'bed', bed); grey = hexa('#8B8F9E'); c0, l0, c1, l1 = mix(BLACK, grey, n), mix(BLACKL, grey * .82, n), mix(PALE, grey, n), mix(PALED, grey * .82, n)
    for x, w, c, l in ((470, -70, c0, l0), (636, 60, c1, l1)): q = np.vstack([[(x - w * .5, 860)], bez((x, 1240), (x + w, 1390), (x - w * .2, 1500), (x + w * .9, 1630))]) + [0, 330 * (1 - soft(t, -.5, 1.9 if w < 0 else 2.2))]; p.line(q + [7, 9], 26, INK, alpha=.22); thread(p, q, 24, c, l)
    def cushion(p):
        q = np.vstack([bez((150, 830), (520, 786), (910, 826)), bez((910, 826), (962, 1040), (926, 1270)), bez((926, 1270), (520, 1316), (140, 1276)), bez((140, 1276), (96, 1050), (150, 830))]); poly(p, q + [14, 22], INK, 0, .26); shaded(p, q, WHITE, hexa('#8D95B8'), light=(-.3, -.8), depth=300, most=.4, line=8)
        for u in (.16, .5, .84): x = 150 + 760 * u; p.line(bez((x, 828 - 14 * np.sin(np.pi * u)), (x + 8, 1050), (x - 4, 1280 + 12 * np.sin(np.pi * u))), 26, hexa('#C5CBE0')); p.line(bez((x, 828 - 14 * np.sin(np.pi * u)), (x + 8, 1050), (x - 4, 1280 + 12 * np.sin(np.pi * u))), 5, SAGE)
        p.line(q, 8); [p.line(bez((x, y), (x + s * 40, y + v * 26), (x + s * 96, y + v * 30)), 4, hexa('#8D95B8')) for x, y, s, v in ((160, 850, 1, 1), (902, 846, -1, 1), (912, 1256, -1, -1), (152, 1262, 1, -1))]
    cushion(p); k = .30 + .52 * n; dim(p, 704, k); x = float(np.interp(t, [0, a2 - .2, d + .5], [300, 380, 980])); m = .34 * (1 - .75 * n)
    for i in range(3):  # the window's light: two bars each way
        for j in range(3): X, Y = x - 330 + i * 150 + j * 34, 1010 + j * 196; q = [(X, Y), (X + 132, Y - 14), (X + 164, Y + 166), (X + 32, Y + 180)]; poly(p, q, hexa('#DCE8FF'), 0, m)
    if t > a1 + .3 and t < a2 + .2: [p.line(ring(c, 118, -90, 270, 60, 210), 9, GOLD, cl(t, a1 + b, a1 + b + .5), alpha=1 - cl(t, a2 - .1, a2 + .2)) for c, b in (((652, 1450), 1.7), ((474, 1450), 3.0))]
    S.words(p, t, 236, src='white thread is clear' if a1 - .1 < t < a2 - .1 else 'two threads', bottom=650)
def light(p, t, P):
    """the two threads right across the page; out of the black one comes the night, out of the white one the first light"""
    T = take_words(S, 3); n = len(T) - 1; i = len('The Prophet, peace be upon him, explained: the'.split()); a, b = T[min(i, n)], T[min(i + 5, n)]; k0, k1 = soft(t, a - .1, a + 1.3), soft(t, b - .2, b + 1.4); y0, y1 = 960, 1530; X = np.linspace(-20, 1100, 60); w0 = np.stack([X, y0 + 26 * np.sin(X / 190. + t * .5) * (1 - k0)], 1); w1 = np.stack([X, y1 + 26 * np.sin(X / 170. + 2 - t * .5) * (1 - k1)], 1)
    top = int(y0 - (y0 - 700) * k0); low = int(y0 + (y1 - y0) * k0)
    if k0 > .01: wash_sky(p, top, low, hexa('#1A2040'), hexa('#3A4478')); stars(p, 0, W, 716, 1440, cl(k0, .5, 1.), 60)
    if k1 > .01:
        h = 330 * k1; Y = np.arange(HT, dtype=f32); g = (np.exp(-np.maximum(y1 - Y, 0) / (h * .42)) * (Y <= y1))[:, None, None]; g[:700] = 0; p.C = (p.C * (1 - g) + hexa('#FFF3D2') * g).astype(f32); tint(p, (0, y1, W, HT), mix(LAND, hexa('#6A6A7C'), .5), k1); [p.line(np.stack([np.linspace(0, W, 50), yy + 8 * np.sin(np.linspace(0, 7, 50) + yy)], 1), 3.4, hexa('#5E5A5C'), dash=(90, 44), alpha=k1) for yy in (1610, 1716, 1836)]
    k0 < .98 and thread(p, w0, 40 + 30 * k0, BLACK, BLACKL, soft(t, .1, .9), alpha=1 - cl(k0, .6, 1.)); thread(p, w1, 40 - 10 * k1, PALE, PALED, soft(t, .3, 1.2)); S.words(p, t, 236, src='two threads', bottom=650)
def decide(p, t, P):
    """at night, in a room: he only sits there; the light goes on inside"""
    a = S.u(4); T = take_words(S, 4); on_ = cl(t, T[min(3, len(T) - 1)] - .1, T[min(3, len(T) - 1)] + .5); d = S.u(5) - TURN
    def room(p):
        tint(p, (0, YD, W, 1560), hexa('#9AA4C8')); tint(p, (0, 1560, W, HT), hexa('#B79A74')); p.line([(0, 1560), (W, 1560)], 7); q = [(650, 840), (940, 840), (940, 1250), (650, 1250)]; poly(p, q, hexa('#F2F2EA'), 8); clip(p, [(672, 862), (918, 862), (918, 1228), (672, 1228)], lambda p: (wash_sky(p, 860, 1230, hexa('#1A2040'), hexa('#3F4A80')), stars(p, 672, 918, 870, 1200, 1., 18, 60))); p.line([(672, 862), (918, 862), (918, 1228), (672, 1228), (672, 862)], 5); p.line([(795, 862), (795, 1228)], 15); p.line([(795, 862), (795, 1228)], 8, hexa('#F2F2EA')); p.line([(630, 1262), (960, 1262)], 18); p.line([(634, 1262), (956, 1262)], 9, hexa('#F2F2EA'))
        poly(p, ring((400, 1716), 380, 0, 360, 90, 124), hexa('#6C7BB0'), 6); p.line(ring((400, 1716), 340, 0, 360, 90, 104), 6, GOLD)
    once(p, 'room', room); moon(p, float(np.interp(t, [0, d], [730, 752])), float(np.interp(t, [0, d], [960, 930])), 34, 24, 0); sp = pman(P, 'cross', (38, 6), 560, YOU, dot=YOUD); put_down(p, sp, 400, 1726); dim(p, YD, .52 * (1 - .28 * on_)); c = np.array([412., 1412.])
    if on_ > 0:
        g = grow(on_); r = 300 * g * (1 + .03 * np.sin(t * 3)); Yy, Xx = np.mgrid[YD + 14:HT, 0:W].astype(f32); m = (np.exp(-((Xx - c[0]) ** 2 + (Yy - c[1]) ** 2) / (2 * (r * .62) ** 2)) * .62 * on_)[..., None]; p.C[YD + 14:] = np.clip(p.C[YD + 14:] * (1 + m * 1.05) + hexa('#F2B53C') * m * .34, 0, 255); p.disc(c, 62 * g, INK); p.disc(c, 54 * g, GOLD); on_ > .6 and tick(p, c, 32, cl(on_, .6, 1.), INK)
    day(p, .10 + .5 * cl(t, 0, d)); S.words(p, t, 236, n=1, src='decide before dawn', bottom=640)
def loaf(p, x, y, r, el): round_under(p, x + 8, y + 10, r, r * el, .3, 12); shaded(p, ring((x, y), r, 0, 360, 60, r * el), hexa('#E8C07A'), hexa('#A8742E'), light=(-.4, -.9), depth=r * 1.2, line=6); [p.line(bez((x + o - r * .3, y - r * el * .5), (x + o, y), (x + o - r * .2, y + r * el * .5), n=14), 5, hexa('#A8742E')) for o in (-r * .25, r * .2, r * .62)]
def table(p):
    tint(p, (0, YD, W, HT), hexa('#A7B0CF')); q = ring((540, 1430), 640, 0, 360, 120, 430); round_under(p, 556, 1470, 640, 430, .3, 24); poly(p, q, hexa('#C08A55'), 8); p.line(ring((540, 1430), 600, 0, 360, 120, 398), 5, WOODD); [p.line(ring((540, 1430 + o), 560 - abs(o) * .4, 200, 340, 40, 90), 3.4, hexa('#A3703F')) for o in (-120, 40, 190, 330)]
D3 = [(-74, -20, 20), (4, -46, 64), (76, -8, -28), (-26, 26, -6), (48, 40, 74)]
def before(p, t, P):
    """the table while it is still night; then only one date and the water count"""
    T = take_words(S, 5); a = T[min(4, len(T) - 1)]; d = S.u(6) - TURN; once(p, 'table', table); dish(p, 330, 1270, 214, WHITE, SAGE, .62); [date(p, 330 + x * 1.25, 1262 + y, a_, 104) for x, y, a_ in D3]; loaf(p, 742, 1220, 170, .56); lv = 1.
    c, w = (380, 1660), (690, 1690); dish(p, *c, 112, hexa('#EFE0BE'), GOLD, .62); date(p, c[0], c[1] - 4, -18, 118); under(p, w[0] + 26, w[1] + 4, 190, 30, .32, 12); cup(p, *w, 1.28, .84); k = soft(t, a - .1, a + .5); keep = p.C.copy(); dim(p, YD, .46)
    if k > 0:  # the lamp's circle closes on the smallest meal
        Yy, Xx = np.mgrid[0:HT, 0:W].astype(f32); m = np.clip((330 + 900 * (1 - k) - np.hypot(Xx - 540, (Yy - 1590) * 1.15)) / 60, 0, 1)[..., None] * k; dk = p.C.copy(); dim(p, YD, .34 * k); p.C = (p.C * (1 - m) + keep * m).astype(f32); q = ring((540, 1590), 330, -90, 270, 80, 287); p.line(q, 11, GOLD, cl(t, a + .1, a + .8))
    day(p, .66 + .26 * cl(t, 0, d)); S.words(p, t, 236, n=2, src='there is a blessing', bottom=640)
YH = 1400
def land(p, e, x=None, y=None, below=.0, dawn=True, glow=0.):
    """a cut through the land: the sky, the ground, the sun where it really is"""
    st = [(0, '#1F2747'), (.5, '#5B6796'), (1, '#A9C6D8')] if dawn else [(0, '#8FBFCF'), (.5, '#6A6CA0'), (1, '#1F2747')]; lo = [(0, '#3A4478'), (.5, '#C9CBD6'), (1, '#F8D9A0')] if dawn else [(0, '#FBC065'), (.5, '#C2604A'), (1, '#3A3F66')]; wash_sky(p, YD, YH, ramp(e, st), ramp(e, lo)); dark = 1 - e if dawn else e; stars(p, 0, W, YD + 40, YH - 140, cl(dark, .45, 1.), 46, 9)
    if y is not None and y - 150 < YH: clip(p, [(0, YD), (W, YD), (W, YH), (0, YH)], lambda p: (p.disc((x, y), 150, INK), p.disc((x, y), 142, hexa('#F2922E')), p.disc((x - 18, y - 22), 96, hexa('#F9B04C'))))
    tint(p, (0, YH, W, HT), mix(LAND, hexa('#5F6076'), .62 * dark)); [p.line(np.stack([np.linspace(0, W, 50), yy + 9 * np.sin(np.linspace(0, 7, 50) + yy)], 1), 3.4, mix(LANDD, hexa('#4A4B60'), .6 * dark), dash=(90, 44)) for yy in (1480, 1590, 1720, 1850)]
    if y is not None and y + 150 > YH: clip(p, [(0, YH), (W, YH), (W, HT), (0, HT)], lambda p: (p.line(ring((x, y), 150, 0, 360, 90), 7, hexa('#6E5426'), dash=(20, 14)), p.disc((x, y), 142, hexa('#F2922E'), alpha=.30)))
    return p
def meal(p, x, k, lv, bright=1.):
    """a cup and three dates on a small cloth at the edge of the land"""
    y = YH - 6; q = [(x - 200, y - 8), (x + 190, y - 8), (x + 236, y + 62), (x - 250, y + 62)]; poly(p, q, hexa('#C9583E'), 6); p.line([(x - 226, y + 46), (x + 214, y + 46)], 5, GOLD); under(p, x - 84, y + 30, 150, 22, .3, 8); cup(p, x - 96, y + 28, 1.02, lv); dish(p, x + 92, y + 14, 92, WHITE, SAGE, .34)
    for i, (dx, dy, a) in enumerate(((-34, 2, 12), (30, 4, -14), (0, -20, 4))): i < k and date(p, x + 92 + dx, y + 4 + dy, a, 74)
    return p
def barred(p, c, r, k, col=RED, a=1.):
    if a < .99: C = p.C.copy(); barred(p, c, r, k, col); p.C = (C * (1 - a) + p.C * a).astype(f32); return p
    p.line(ring(c, r, -90, 270, 80), 34, WHITE, cl(k, 0, .65), alpha=.85); p.line(ring(c, r, -90, 270, 80), 22, col, cl(k, 0, .65)); u = r * .707; k > .6 and (p.line([(c[0] - u, c[1] - u), (c[0] + u, c[1] + u)], 34, WHITE, cl(k, .6, 1.), alpha=.85), p.line([(c[0] - u, c[1] - u), (c[0] + u, c[1] + u)], 22, col, cl(k, .6, 1.))); return p
def stop(p, t, P):
    """the first white line along the edge of the land: the meal is over, while the sun is still far under"""
    T = take_words(S, 6); n = len(T) - 1; a, b = T[min(3, n)], T[min(4, n)]; d = S.u(7) - TURN; e = float(np.interp(t, [0, a, d], [.04, .30, .46])); y = float(np.interp(t, [0, b - .2, b + .9, d], [1790, 1752, 1722, 1714])); land(p, e, 742, y); k = soft(t, .1, a)
    g = (np.exp(-np.maximum(YH - np.arange(HT, dtype=f32), 0) / 46) * (np.arange(HT) <= YH))[:, None, None] * k * np.clip((k * 1300 - np.arange(W, dtype=f32)) / 160, 0, 1)[None, :, None]; p.C = (p.C * (1 - g * .9) + hexa('#FFF6DE') * g * .9).astype(f32); thread(p, [(-20, YH), (1100, YH)], 22, PALE, PALED, k); meal(p, 292, 3, .5); barred(p, (286, YH - 74), 214, cl(t, a - .05, a + .6))
    q = cl(t, b + .3, b + .8); q > 0 and (p.line(ring((742, YH), 150, 180, 360, 60), 8, WHITE, dash=(22, 16), alpha=q), p.cross((742, YH - 84), 108, q)); day(p, float(np.interp(t, [0, a], [.93, 1.0]) if t < a else 1.0 + .03 * cl(t, a, d))); S.words(p, t, 236, n=3, src='white thread is clear', bottom=640)
def peg(p, x, y): poly(p, [(x - 11, y - 34), (x + 11, y - 34), (x + 14, y + 44), (x - 14, y + 44)], hexa('#D9A35F'), 5); p.line([(x, y + 4), (x, y + 44)], 4); p.line([(x - 15, y - 6), (x + 15, y - 6)], 7, hexa('#8D95B8'))
def card(p, x, y, w, h, a, draw, col=WHITE, shape=None):
    """a card on two pegs, moving a little in the air"""
    im, m, o = sprite(lambda q: (poly(q, rrect(540 - w / 2, 1000, 540 + w / 2, 1000 + h, 20) if shape is None else shape, col, 7), draw(q))); sp = turn_sprite((im, m, (o[0], o[1] + 200)), a); put_down(p, sp, x, y); return p
def plate_(q): dish(q, 540, 1160, 104, WHITE, SAGE); [q.line([(540 + s * 128, 1062), (540 + s * 128, 1258)], 13) for s in (-1, 1)]; [q.line([(412 + o, 1056), (412 + o, 1112)], 6) for o in (-15, 0, 15)]; q.line([(397, 1112), (427, 1112)], 7); poly(q, bez((668, 1052), (694, 1080), (672, 1150), n=14), INK, 3); [q.line(bez((540 + o, 1130), (540 + o + 16, 1150), (540 + o, 1186), n=10), 6, hexa('#C08A55')) for o in (-34, 0, 34)]
def water_(q): cup(q, 540, 1270, .98, .8)
def bed_(q):
    poly(q, rrect(434, 1052, 646, 1290, 16), hexa('#A8703F'), 6); poly(q, rrect(448, 1066, 632, 1280, 10), WHITE, 5); [poly(q, rrect(540 + s * 45 - 38, 1080, 540 + s * 45 + 38, 1128, 14), hexa('#D7DDEE'), 5) for s in (-1, 1)]; poly(q, [(448, 1150), (632, 1150), (632, 1280), (448, 1280)], hexa('#7C8AC0'), 5); q.line([(448, 1168), (632, 1168)], 5, GOLD)
def lie_(q): bubble(q, (250, 1010, 830, 1230), (330, 1330)); q.text('It was not me.', (486, 1122), 60, INK, 800, anchor='mm')
def hung(p, t, P):
    """the white part of the thread is a washing line: what waits until the evening comes along it, one after the other, and is crossed out"""
    T = take_words(S, 7); n = len(T) - 1; a8 = S.u(8); at = [T[min(i, n)] for i in (2, 4, 7)]; d = S.u(9) - TURN; tint(p, (0, YD, W, HT), hexa('#CFE3E6')); tint(p, (0, 1660, W, HT), hexa('#D9C79A')); p.line([(0, 1660), (W, 1660)], 6)
    for x, y, s in ((160, 1480, 1.), (820, 1010, .8)): xx = x + 22 * t; [p.disc((xx + dx * s, y + dy * s), r * s, WHITE) for dx, dy, r in ((-60, 0, 44), (0, -22, 62), (66, 0, 46))]; poly(p, rrect(xx - 104 * s, y + 6 * s, xx + 112 * s, y + 46 * s, 18), WHITE, 0)
    sway = lambda i: 1.7 * np.sin(t * 1.7 + i * 1.3); X = (200, 540, 880); L2 = 1280; q2 = np.stack([np.linspace(-20, 1100, 40), L2 + 14 * np.sin(np.linspace(0, np.pi, 40))], 1); thread(p, q2, 18, PALE, PALED)
    for i, (x, dr) in enumerate(zip(X, (plate_, water_, bed_))):
        s = soft(t, .1 + i * .22, 1.0 + i * .22); xx = x + 1000 * (1 - s); card(p, xx, YD + 26, 296, 316, sway(i) + 7 * (1 - s) * np.sin(t * 9), dr); [peg(p, xx + o, YD + 14) for o in (-100, 100)]; k = cl(t, at[i], at[i] + .4); k > 0 and p.cross((x, YD + 190), 120, k)
    s = soft(t, a8 - .75, a8 + .15)
    if s > 0: xx = 520 + 1150 * (1 - s); card(p, xx, L2 + 22, 10, 10, sway(4) * .7 + 5 * (1 - s) * np.sin(t * 9), lie_, WHITE, shape=[(540, 1010), (541, 1010), (541, 1011)]); [peg(p, xx + o, L2 + 26) for o in (-190, 190)]; k = cl(t, a8 + .55, a8 + .95); k > 0 and p.cross((728, L2 + 134), 58, k)
    day(p, float(np.interp(t, [0, d + .4], [1.10, 1.86]))); S.words(p, t, 236, n=4, src='complete the fast until night' if t < a8 - .1 else 'does not give up lying', bottom=640)
def evening(p, t, P):
    """the same place as in the morning. Not the edge of the sun, all of it"""
    T = take_words(S, 9); n = len(T) - 1; g, b = T[min(5, n)], T[min(6, n)]; d = S.u(10) - TURN; e = float(np.interp(t, [0, g, d], [.10, .34, .62])); y = float(np.interp(t, [0, g + .15, d], [YH - 60, YH + 156, YH + 220])); land(p, e, 742, y, dawn=False); thread(p, [(-20, YH), (1100, YH)], 22, BLACK, BLACKL, soft(t, g + .1, b + .5)); lv = float(np.interp(t, [b + .2, b + 1.0], [.02, .84])); meal(p, 292, 3 if t > b else 3, lv); k = 1 - cl(t, b - .35, b); k > 0 and barred(p, (286, YH - 74), 214, 1., a=k)
    q = grow(cl(t, b + .1, b + .5)); q > .02 and (p.disc((742, 1090), 104 * q, INK), p.disc((742, 1090), 95 * q, WHITE), tick(p, (742, 1090), 58, cl(t, b + .3, b + .7), GREEN)); day(p, float(np.interp(t, [0, g, d], [1.93, 2.0, 2.0])) if t < g + .1 else 2.02 + .3 * cl(t, g, d)); S.words(p, t, 236, n=5, src='the fast is over', bottom=640)
CW, CH, CX = 122, 84, 174
def cellat(i, y0): return np.array([CX + (i % 7) * CW, y0 + 92 + (i // 7) * CH], float)
def month(p, y0, title, days, sub=None):
    q = rrect(76, y0, 1004, y0 + 92 + 5 * CH + 26, 24); poly(p, q + [8, 12], INK, 0, .25); poly(p, q, WHITE, 7); poly(p, [(80, y0 + 74), (80, y0 + 26), (100, y0 + 4), (980, y0 + 4), (1000, y0 + 26), (1000, y0 + 74)], SAGE, 0); p.text(title, (540, y0 + 40), 50, PAPER, 800, anchor='mm'); [(p.disc((x, y0 + 2), 15, INK), p.disc((x, y0 + 2), 8, PAPER)) for x in (170, 330, 750, 910)]
    for i in range(days): c = cellat(i, y0); box_(p, c, str(i + 1), PAPER)
def box_(p, c, txt, col, a=0., w=4): q = turned(rrect(-54, -36, 54, 36, 10), a, c + [0, CH / 2]); poly(p, q, col, w); p.text(txt, (c[0], c[1] + CH / 2 + 1), 42, INK, 800, anchor='mm')
MARK = [(3, 4), (9, 10, 11), (22, 23, 24, 25, 26)]; TO = [(2, 3), (7, 8, 9), (14, 15, 16, 17, 18)]
def pills(p, x, y, s=1.): r = lambda a, b, c, d, e: rrect(x + a * s, y + b * s, x + c * s, y + d * s, e * s); poly(p, r(-26, -34, 26, 40, 10), hexa('#D9803A'), 5); poly(p, r(-26, -12, 26, 22, 3), WHITE, 4); poly(p, r(-31, -52, 31, -30, 6), WHITE, 5); p.line([(x - 13 * s, y + 5 * s), (x + 13 * s, y + 5 * s)], 8 * s, RED)
def case(p, x, y, s=1.): r = lambda a, b, c, d, e: rrect(x + a * s, y + b * s, x + c * s, y + d * s, e * s); p.line([(x - 16 * s, y - 28 * s), (x - 16 * s, y - 46 * s), (x + 16 * s, y - 46 * s), (x + 16 * s, y - 28 * s)], 9 * s); poly(p, r(-46, -28, 46, 38, 10), hexa('#8E5A34'), 5); [p.line([(x + o * s, y - 28 * s), (x + o * s, y + 38 * s)], 6 * s, GOLD) for o in (-26, 26)]
def dropp(p, x, y, s=1.): u = np.linspace(0, 2 * np.pi, 50); q = np.stack([x + 30 * s * np.sin(u) * np.sin(u / 2) ** 1.4, y - 44 * s * np.cos(u) * 1. + 0], 1); poly(p, q, RED, 5); p.line(ring((x - 1 * s, y + 14 * s), 15 * s, 110, 190, 12), 5 * s, WHITE)
def later(p, t, P):
    """some days of the month cannot be fasted: they are lifted out and wait in another month"""
    T = take_words(S, 10); n = len(T) - 1; at = [T[min(i, n)] for i in (0, 1, 4)]; m = T[min(8, n)]; tint(p, (0, YD, W, HT), hexa('#B9C2DE')); Y0, Y1 = 716, 1330; once(p, 'months', lambda p: (month(p, Y0, 'RAMADAN', 30), month(p, Y1, 'ANOTHER MONTH', 30)), 9)
    for g, (A, B, a, ic) in enumerate(zip(MARK, TO, at, (pills, case, dropp))):
        k = cl(t, a, a + .35)
        for j, (i, i2) in enumerate(zip(A, B)):
            f = soft(t, m + .1 + g * .28 + j * .07, m + 1.0 + g * .28 + j * .07); c0, c1 = cellat(i, Y0), cellat(i2, Y1); f > 0 and poly(p, rrect(c0[0] - 54, c0[1] + CH / 2 - 36, c0[0] + 54, c0[1] + CH / 2 + 36, 10), hexa('#D3D6DE'), 0)
            if k > 0: c = c0 + (c1 - c0) * f + [60 * np.sin(np.pi * f), 0]; box_(p, c, str(i + 1), mix(PAPER, GOLD, k), 9 * np.sin(np.pi * f), 5)
        z = grow(k); f = soft(t, m + .1 + g * .28, m + 1.0 + g * .28); c0, c1 = cellat(A[-1], Y0), cellat(B[-1], Y1); c = c0 + (c1 - c0) * f + [60 * np.sin(np.pi * f) + 118, CH / 2]; z > .02 and (p.disc(c, 56 * z + 6, INK), p.disc(c, 56 * z, WHITE), ic(p, *c, .78 * z))
    S.words(p, t, 236, src='the ill and the traveller' if t < at[2] - .1 else 'a woman on her period' if t < m else 'the ill and the traveller', bottom=640)
def offering(P): A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands']['R'] = (np.array([-.02, -.33, .02]), (-.8, .9, .3), palm(P, 'R', (.10, -1, -.02), (0, 0, -1)), 1); A['fingers'] = {'R': (9., 1.), 'L': (9., 0.)}; return A
def apple(p, x, y, r, low=1.):
    """a red apple with a bite out of it"""
    u = np.linspace(0, 2 * np.pi, 90, endpoint=False); q = np.stack([x + r * np.sin(u) * (1 + .06 * np.cos(u)), y - r * .94 * np.cos(u) + r * .16 * np.exp(-(u - 0) ** 2 / .10) + r * .16 * np.exp(-(u - 2 * np.pi) ** 2 / .10) - r * .08 * np.exp(-(u - np.pi) ** 2 / .06)], 1); low > .02 and round_under(p, x + 10, y + r * .86, r * .8, r * .22, .3 * low, 12); bite = np.array([x + r * .92, y - r * .14]); B = np.vstack([ring(bite + [0, -r * .30], r * .30, 60, 300, 20), ring(bite + [-r * .10, r * .02], r * .30, 90, 270, 16), ring(bite + [0, r * .34], r * .30, 60, 300, 20)])
    shaded(p, q, hexa('#C8402F'), hexa('#7E1E1A'), light=(-.6, -.7), depth=r * 1.4, most=.5, line=7); p.line(ring((x - r * .36, y - r * .30), r * .34, 180, 262, 14), 9, hexa('#F4B09A'))
    keep = np.zeros((HT, W), np.uint8); cv2.fillPoly(keep, [np.int32(q * 8)], 255, cv2.LINE_AA, 3); hole = np.zeros((HT, W), np.uint8); [cv2.circle(hole, (int(c[0] * 8), int(c[1] * 8)), int(r * .33 * 8), 255, -1, cv2.LINE_AA, 3) for c in (bite + [0, -r * .32], bite + [-r * .12, 0], bite + [0, r * .32])]; a = np.minimum(keep, hole).astype(f32)[..., None] / 255; p.C = (p.C * (1 - a) + hexa('#F6E3B0') * a).astype(f32)
    e = cv2.morphologyEx((a[..., 0] > .5).astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((7, 7), np.uint8)); e = cv2.GaussianBlur(e.astype(f32), (0, 0), 1.1)[..., None]; p.C = (p.C * (1 - e) + INK * e).astype(f32); p.line([(x + r * .60, y - r * .04), (x + r * .64, y + r * .08)], 11); p.line(bez((x, y - r * .80), (x + r * .03, y - r * 1.05), (x + r * .16, y - r * 1.18), n=12), 13, WOODD); poly(p, bez((x + r * .06, y - r * .98), (x - r * .22, y - r * 1.36), (x - r * .50, y - r * 1.14), (x + r * .06, y - r * .98), n=24), hexa('#6F9A4A'), 5); return p
import cv2
def forget(p, t, P):
    """an apple with one bite, in your hand; you remember. It is put down, and the white thread goes on, not cut"""
    T = take_words(S, 11); n = len(T) - 1; a, b = T[min(3, n)], T[min(6, n)]; a12 = S.u(12); d = S.L[12].t1 - S.base; dn = soft(t, b + .5, a12 - .1); go = soft(t, a12 - .25, a12 + .75); tint(p, (0, YD, W, HT), hexa('#DDE1EA')); tint(p, (0, 1560, W, HT), hexa('#C08A55')); p.line([(0, 1560), (W, 1560)], 7); [p.line([(0, y), (W, y)], 3.4, hexa('#A3703F')) for y in (1668, 1790)]
    k = soft(t, a12, a12 + 1.6); k > 0 and thread(p, np.stack([np.linspace(-20, 1100, 50), 1030 + 16 * np.sin(np.linspace(0, 6, 50) + t * .8)], 1), 46, PALE, PALED, k); c = np.array([430., 1130.]) * (1 - dn) + np.array([430., 1512.]) * dn; dish(p, 430, 1660, 250, WHITE, SAGE, .34); under(p, 806, 1716, 190, 30, .3, 12); cup(p, 790, 1712, 1.45, .66)
    if go < .99: o = np.array([760., 380.]) * go; h = P.of if hasattr(P, 'of') else hand_only(P, offering(P), View(180 - 22, 52, 1650, (0, -.40, 0), (540, 1200)), 'R', sleeve=False); P.of = h; hc = c + [6, 142] + o; put_down(p, turn_sprite(h, 15), *hc); sleeve_off(p, hc + [268, 14], (.95, .30), 176, 300, YOU, YOUD)
    apple(p, *(c + [-10, -10 + 26 * go]), 150, cl(dn, .75, 1.))
    if b < t < a12 + 9: g = grow(cl(t, b, b + .4)); p.disc((820, 940), 104 * g, INK); p.disc((820, 940), 95 * g, WHITE); tick(p, (820, 940), 58, cl(t, b + .2, b + .6), GREEN)
    day(p, float(np.interp(t, [0, a, b, d + 1.4], [1.30, 1.42, 1.42, 1.74]))); S.words(p, t, 236, src='God fed him', bottom=640)
STEPS = S.steps([(0, pillow), (3, light), (4, decide), (5, before), (6, stop), (7, hung), (9, evening), (10, later), (11, forget)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
