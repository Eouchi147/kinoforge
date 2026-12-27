"""places.py: calm places for the openings of Show Me How: the first mosque, a village of clay houses, dunes, palms by the water.
They stand where a line speaks of the Prophet or of the people around him: nothing in them stands for anybody.
place(p, t, kind, box, sky) prints one in a frame; what stands still is drawn once, only palms, birds, clouds, stars and water move."""
from more import *
from draw import dots
TONE = dict(
    day=dict(top='#A9D0D6', low='#F3E8CB', far='#C7AE84', near='#B59467', ground='#E6C993', mark='#B98F55', wall='#DDB57C', side='#B98A54', dot='#8A5C2E', roof='#A8854A', hole='#4B331C', leaf='#5E7F3C', leafd='#2E4420', trunk='#A9794A', water='#8FBFCB', cloud='#FFFBF1'),
    dawn=dict(top='#9FB6CC', low='#F8D9B4', far='#B79A8E', near='#A5806A', ground='#DDBB8C', mark='#A87C4E', wall='#D8AC7C', side='#AC7E56', dot='#7E5230', roof='#9C7848', hole='#46301F', leaf='#5B7446', leafd='#2C3D24', trunk='#9A6E48', water='#A9BFCB', cloud='#FFF3E2'),
    dusk=dict(top='#7C93B4', low='#F2B98A', far='#94706C', near='#805B4E', ground='#C79E74', mark='#8E6440', wall='#BE8F66', side='#8F6446', dot='#5F3C24', roof='#80603E', hole='#352317', leaf='#48603C', leafd='#22301D', trunk='#7D583A', water='#8B9DB4', cloud='#F7DCC4'),
    night=dict(top='#1D2648', low='#3E4C7C', far='#2C355C', near='#262D4E', ground='#4E5478', mark='#353B5E', wall='#646587', side='#474A6E', dot='#2B2E50', roof='#3F4262', hole='#171B34', leaf='#33506A', leafd='#1A2A40', trunk='#4A4562', water='#56689C', cloud='#1D2648'))
def _col(q): return {k: hexa(v) for k, v in TONE[q].items()}
def _hills(p, X, Y, y, c, seed, up, line=4.):
    rg = np.random.default_rng(seed); u = np.linspace(0, 1, 90); r = sum(a * np.sin(u * f * 2 * np.pi + s) for a, f, s in zip((1, .55, .3), (1.3, 2.9, 6.1), rg.uniform(0, 6.28, 3))); r = (r - r.min()) / np.ptp(r); q = np.stack([X(0) + u * (X(1) - X(0)), y - Y * up * (.30 + .70 * r)], 1); poly(p, np.vstack([q, [(X(1), y + 6), (X(0), y + 6)]]), c, 0); p.line(q, line)
def _sky(p, x0, y0, x1, yh, c):
    yy, xx = np.mgrid[y0:yh, x0:x1].astype(f32); s = np.clip((yy - y0) / max(yh - y0, 1), 0, 1); g = np.floor(s * 6) / 6; p.C[y0:yh, x0:x1] = ((c['top'] * (1 - g[..., None]) + c['low'] * g[..., None]) * GRAIN[y0:yh, x0:x1])
    m = np.zeros((HT * SS, W * SS), np.uint8); Yq, Xq = np.mgrid[y0 * SS:yh * SS, x0 * SS:x1 * SS].astype(f32) / SS; k = np.clip((Yq - y0) / max(yh - y0, 1), 0, 1) * 6; D = dots(((k % 1) * .42).astype(f32), 11 * SS, 45, (x0 * SS, y0 * SS)); m[y0 * SS:yh * SS, x0 * SS:x1 * SS] = (D * 255).astype(np.uint8); g2 = c['low'] * .55 + c['top'] * .45; p.stamp(m, g2, alpha=.35)
def _box(p, x, y, w, h, d, c, holes, lit=None, door=None):
    """a clay house from the front: a face, a side in shadow, a flat roof with its low edge"""
    e = d * .34; shaded(p, [(x + w, y - h), (x + w + d, y - h - e), (x + w + d, y - e), (x + w, y)], c['side'], c['dot'], light=(1, .2), depth=70, pitch=8, line=4.4, most=.3); poly(p, [(x, y - h), (x + d, y - h - e), (x + w + d, y - h - e), (x + w, y - h)], c['wall'] * .93, 4.4); shaded(p, [(x, y - h), (x + w, y - h), (x + w, y), (x, y)], c['wall'], c['dot'], light=(-.5, -.8), depth=260, pitch=9, line=5, most=.24)
    for i, (u, v) in enumerate(holes): a = np.array([x + u * w, y - v * h]); on = lit is not None and i in lit; poly(p, [a + e_ for e_ in ((-15, -21), (15, -21), (15, 21), (-15, 21))], GOLD if on else c['hole'], 4)
    if door is not None: a = x + door * w; poly(p, [(a - 23, y), (a - 23, y - 84), (a + 23, y - 84), (a + 23, y)], c['roof'], 4.4); [p.line([(a + k, y - 4), (a + k, y - 80)], 2.4) for k in (-8, 8)]
def _marks(p, X, y, y1, c, seed, n=16):
    rg = np.random.default_rng(seed); [p.line(bez((a, b), (a + l * .5, b - 9), (a + l, b), n=9), 3.4, c['mark']) for a, b, l in zip(rg.uniform(X(.02), X(.88), n), y + (y1 - y) * rg.uniform(.10, .96, n) ** 1.0, rg.uniform(50, 130, n))]
def _shrub(p, x, y, s, c, seed): rg = np.random.default_rng(seed); [p.line(bez((x, y), (x + a * 26 * s, y - 34 * s), (x + a * 58 * s, y - rg.uniform(34, 62) * s), n=8), 5 * s, c['leafd']) for a in np.linspace(-1, 1, 8)]
def _still(p, kind, box, c, sky):
    x0, y0, x1, y1 = (int(v) for v in box); w, h = x1 - x0, y1 - y0; X = lambda u: x0 + u * w; yh = int(y0 + h * (.54 if kind != 'dunes' else .46)); _sky(p, x0, y0, x1, yh + 8, c); _hills(p, X, h, yh + 4, c['far'], 3 if kind != 'palms' else 8, .12, 3.6); _hills(p, X, h, yh + 6, c['near'], 5, .055, 4.)
    poly(p, [(x0, yh), (x1, yh), (x1, y1), (x0, y1)], c['ground'], 0); p.line([(x0, yh), (x1, yh)], 4.6); _marks(p, X, yh + 60, y1, c, 7)
    if kind == 'mosque':  # a low wall of earth, a roof of palm leaves on palm trunks, open sky inside
        g = y0 + h * .70; b = h * .150; top = g - b; r0, r1 = X(.10), X(.60); rt = top - h * .115
        for i in range(8): a = r0 + 26 + i * (r1 - r0 - 52) / 7; shaded(p, [(a - 9, rt + 6), (a + 9, rt + 6), (a + 9, top + 8), (a - 9, top + 8)], c['trunk'], c['dot'], light=(-1, 0), depth=16, pitch=7, line=3.6)
        rg = np.random.default_rng(2); n = 46; low = np.stack([np.linspace(r1 + 26, r0 - 26, n), rt + 26 + rg.uniform(-9, 13, n)], 1); shaded(p, np.vstack([[(r0 - 14, rt - 30), (r1 + 14, rt - 30)], low]), c['roof'], c['dot'], light=(-.3, -1), depth=60, pitch=8, line=4.6, most=.4); [p.line([(a, rt - 26 + rg.uniform(0, 8)), (a + rg.uniform(-9, 9), rt + 22)], 2.4, c['dot']) for a in np.linspace(r0, r1, 44)]
        d0, d1 = X(.70), X(.80); shaded(p, [(x0 - 20, top), (d0, top), (d0, g), (x0 - 20, g)], c['wall'], c['dot'], light=(-.4, -1), depth=300, pitch=9, line=5, most=.24); shaded(p, [(d1, top), (x1 + 20, top), (x1 + 20, g), (d1, g)], c['wall'], c['dot'], light=(-.4, -1), depth=300, pitch=9, line=5, most=.24)
        poly(p, [(d0, top), (d0 + 20, top - 7), (d0 + 20, g - 22), (d0, g)], c['side'], 4); far = [(d0 + 20, g - 22), (d1, g - 22), (d1, g), (d0, g)]; poly(p, far, c['ground'] * .94, 3.4)
        for j in range(5): [p.line([(a, top + 20 + j * (b - 30) / 4), (a + 34, top + 20 + j * (b - 30) / 4)], 2.6, c['dot']) for a in np.arange(x0 + 18 + (j % 2) * 38, x1 - 30, 76) if not d0 - 40 < a < d1 + 6]
        [_shrub(p, X(u), g + v, s, c, i) for i, (u, v, s) in enumerate(((.07, 24, 1.), (.93, 30, 1.2), (.48, 16, .8)))]
    if kind == 'village':
        g = y0 + h * .66; H = [(.00, .19, .150, 40, ((.3, .62), (.74, .62)), .5, -46), (.27, .17, .210, 44, ((.26, .74), (.72, .74), (.26, .34)), .70, -52), (.53, .15, .140, 36, ((.30, .60), (.74, .60)), .52, -44), (.76, .20, .190, 40, ((.24, .72), (.60, .72), (.78, .38)), .34, -50), (.10, .22, .170, 46, ((.24, .70), (.60, .70), (.26, .32)), .66, 34), (.45, .20, .155, 44, ((.26, .62), (.74, .62)), .5, 44), (.74, .17, .175, 42, ((.28, .70), (.72, .70)), .5, 52)]
        lit = [(0,), (0, 1), (1,), (0, 1), (0, 1), (0,), (0, 1)]
        for (u, bw, bh, d, holes, door, dy), l in zip(H, lit): _box(p, X(u), g + dy, bw * w, bh * h, d, c, holes, l if sky == 'night' else None, door)
        [_shrub(p, X(u), g + v, s, c, i) for i, (u, v, s) in enumerate(((.05, 74, 1.1), (.40, 92, .9), (.70, 100, 1.), (.95, 88, 1.2)))]
    if kind == 'dunes':
        for i, (a, up, ph, k) in enumerate(((.50, .10, .4, 1.0), (.60, .11, 2.2, .96), (.72, .13, 4.1, 1.02), (.88, .13, 5.6, .97))):
            u = np.linspace(-.02, 1.02, 90); f = np.sin(u * (3.4 + i * .5) + ph) * .5 + .5; f = f ** 1.5; q = np.stack([x0 + u * w, y0 + h * (a - up * f)], 1); poly(p, np.vstack([q, [(x1 + 20, y1 + 9), (x0 - 20, y1 + 9)]]), np.clip(c['ground'] * k, 0, 255), 0); j = int(np.argmin(q[8:82, 1])) + 8; cr = q[j]; e = np.array([cr[0] - w * (.10 + .05 * i), min(cr[1] + h * .22, y1 + 6)]); sh = np.vstack([q[j:], [(x1 + 20, y1 + 9)], [(e[0] + 40, y1 + 9)], bez(e, (cr[0] + 70, cr[1] + h * .12), (cr[0] - 60, cr[1] + h * .06), cr, n=20)]); shaded(p, sh, np.clip(c['ground'] * k * .90, 0, 255), c['mark'], light=(-1, -.2), depth=360, pitch=10, line=0, most=.40); p.line(q, 4.6); p.line(bez(e, (cr[0] + 70, cr[1] + h * .12), (cr[0] - 60, cr[1] + h * .06), cr, n=20), 3.4, c['mark']); [p.line(np.stack([np.linspace(x0 + 20 + 60 * (m % 3), max(e[0] - 60 - 30 * m, x0 + 90), 30), y0 + h * a + 26 + m * 22 + 6 * np.sin(np.linspace(0, 8, 30) + m)], 1), 2.8, c['mark'], alpha=.7) for m in range(3)]
        _shrub(p, X(.16), y0 + h * .93, 1.2, c, 1); _shrub(p, X(.80), y0 + h * .97, 1., c, 2)
    if kind == 'palms': cx, cy, rx, ry = X(.52), y0 + h * .76, w * .36, h * .085; q = ring((cx, cy), rx, 0, 360, 80, ry) + np.stack([12 * np.sin(np.linspace(0, 19, 80)), 5 * np.sin(np.linspace(0, 13, 80))], 1); poly(p, ring((cx, cy), rx + 26, 0, 360, 80, ry + 16), c['mark'], 0, .5); poly(p, q, c['water'], 4.6); [_shrub(p, X(u), y0 + h * v, s, c, i) for i, (u, v, s) in enumerate(((.16, .80, 1.2), (.90, .79, 1.1), (.34, .87, 1.), (.72, .88, 1.2)))]
PALMS = dict(mosque=((.90, .57, 300, .74, .10, 2), (.80, .555, 240, .62, -.12, 5), (.04, .57, 280, .70, .14, 3)), village=((.02, .735, 400, .92, .10, 2), (.402, .715, 340, .80, .06, 3), (.715, .72, 330, .76, -.08, 4), (.975, .765, 440, 1., -.16, 6)), dunes=(), palms=((.10, .77, 520, 1.12, .10, 2), (.24, .70, 400, .92, -.12, 3), (.84, .70, 420, .94, .10, 5), (.96, .79, 560, 1.18, -.12, 6), (.62, .655, 300, .70, .08, 4)))
def place(p, t, kind, box=(66, 716, 966, 1836), sky='day', a=1., frame=7, near=True):
    """a = how much of it is there; the sky is day, dawn, dusk or night; near = the picture opens a little closer and draws back at once, with a gust of wind"""
    if a <= .004: return p
    c = _col(sky); x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; keep = p.C.copy() if a < 1 else None; f = rrect(*box, 26); key = ('place', kind, box, sky)
    def draw(p):
        if key not in _KEPT: q = Panel(); _still(q, kind, box, c, sky); _KEPT[key] = q.C.copy()
        p.C = _KEPT[key].copy(); yh = y0 + h * (.54 if kind != 'dunes' else .46)
        if sky == 'night':  # many small stars, all alike, all moving together
            rg = np.random.default_rng(11); [p.disc((x0 + (u * w + t * 5) % w, y0 + 16 + v * h * .36), r * (.86 + .14 * np.sin(t * 2 + 40 * u)), hexa('#E9E2CC')) for u, v, r in rg.uniform((0, 0, 1.8), (1, 1, 3.4), (70, 3))]
        else:
            for i, (u, v, s) in enumerate(((.16, .10, 1.), (.58, .18, .72), (.92, .07, .86))): cx, cy = x0 + ((u * w + t * 7 + 150) % (w + 300)) - 150, y0 + v * h; q = np.vstack([ring((cx - 62 * s, cy), 30 * s, 90, 270, 14, 24 * s), ring((cx - 18 * s, cy - 24 * s), 40 * s, 190, 330, 16, 32 * s), ring((cx + 40 * s, cy - 12 * s), 34 * s, 230, 360, 14, 28 * s), ring((cx + 66 * s, cy), 26 * s, -60, 90, 12, 24 * s)]); poly(p, q, c['cloud'], 3.6, .92)
            for i in range(5): b = 1 if t < 1e9 else 0; bx, by = x0 + ((.30 + .055 * i) * w + t * 34 + 9 * np.sin(i * 2)) % (w + 120) - 60, y0 + h * (.27 + .018 * ((i * 2) % 5)) + 6 * np.sin(t * .9 + i); fl = 9 + 8 * np.sin(t * 7 + i * 1.7); p.line(bez((bx - 24, by - fl * .7), (bx - 10, by - fl), (bx, by), n=8), 4.6); p.line(bez((bx, by), (bx + 10, by - fl), (bx + 24, by - fl * .7), n=8), 4.6)
        g_ = float(np.exp(-t / 2.2)) if near else 0.  # the gust at the start
        for i, (u, v, hh, s, lean, sd) in enumerate(PALMS[kind]): palmtree(p, x0 + u * w, y0 + v * h, hh, s, lean, 7 * np.sin(t * 1.2 + i) + g_ * 9 * np.sin(t * 4.2 + i * .7), seed=sd, col=c['leaf'], trunk=c['trunk'])
        if kind == 'mosque': m = _MASK.setdefault((box, sky), _front(box, c)); p.C = p.C * (1 - m) + _KEPT[key] * m  # the wall and its roof stand in front of the palms
        if kind == 'palms': [p.line(ring((x0 + w * (.52 + .05 * np.sin(i)), y0 + h * (.745 + .017 * i)), w * (.10 + .045 * ((i * 2) % 3)), 200 + 20 * np.sin(t + i), 330 + 20 * np.sin(t + i), 20, 8), 3.4, WHITE, alpha=.8) for i in range(3)]
        if near and kind != 'palms':  # what the gust carries over the ground: sand over the dunes, dry palm leaves in front of the wall
            rg = np.random.default_rng(9)
            if kind == 'dunes': [p.line(bez((x, y), (x + l * .4, y - 16 - 9 * np.sin(t * 3 + 9 * u)), (x + l, y - 4), n=10), r, c['mark'], alpha=.75 * g_ ** .4) for u, v, s, l, r in rg.uniform((0, .48, 420, 60, 2.6), (1, .97, 980, 190, 5.2), (34, 5)) for x, y in [(x0 - 200 + (u * (w + 400) + t * s) % (w + 400), y0 + h * v)]]
            else:
                for u, v, s, l, r in rg.uniform((0, .78, 260, 34, 2.), (.9, .97, 520, 62, 5.), (13, 5)): x = x0 + u * w + (w + 90) * (s / 520) ** .5 * (1 - np.exp(-t / 1.5)) * 1.25; y = y0 + h * v - abs(np.sin(t * r + u * 9)) * 46 * g_; b = r * 3 * (1 - np.exp(-t / 2.2)) * 2 + u * 6; e = np.array([np.cos(b), np.sin(b) * .6]) * l; m = np.array([-e[1], e[0]]) * .22; x < x1 + 60 and poly(p, np.vstack([bez((x, y) - e / 2, (x, y) + m, (x, y) + e / 2, n=8), bez((x, y) + e / 2, (x, y) - m, (x, y) - e / 2, n=8)]), c['roof'], 3)
        if kind == 'dunes':  # the wind, grain by grain
            rg = np.random.default_rng(6); [p.disc((x0 + (u * w + t * s) % w, y0 + h * v + 7 * np.sin(u * 30 + t)), r, c['mark'], None) for u, v, s, r in rg.uniform((0, .50, 60, 1.3), (1, .98, 190, 2.8), (46, 4))]
        z = 1 + (.16 * (1 - np.clip(t / PULL, 0, 1)) ** 2.2 if near else 0)
        if z > 1.0005: cy = .62 * h; q = p.C[y0:y1, x0:x1]; p.C[y0:y1, x0:x1] = cv2.warpAffine(q, np.float32([[z, 0, w / 2 * (1 - z)], [0, z, cy * (1 - z)]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    clip(p, f, draw); p.line(np.vstack([f, f[:1]]), frame) if frame else None
    if keep is not None: p.C = (keep * (1 - a) + p.C * a).astype(f32)
    return p
_KEPT, _MASK, PULL = {}, {}, 4.6
def _front(box, c):
    """where the wall and the roof of the mosque cover what stands behind them"""
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; X = lambda u: x0 + u * w; g = y0 + h * .70; top = g - h * .15; rt = top - h * .115; m = np.zeros((HT, W), np.uint8)
    for q in ([(x0 - 9, top - 3), (X(.70) + 3, top - 3), (X(.70) + 3, y1), (x0 - 9, y1)], [(X(.80) - 3, top - 3), (x1 + 9, top - 3), (x1 + 9, y1), (X(.80) - 3, y1)], [(X(.10) - 30, rt - 33), (X(.60) + 30, rt - 33), (X(.60) + 30, rt + 30), (X(.10) - 30, rt + 30)], [(X(.70), g - 22), (X(.80), g - 22), (X(.80), y1), (X(.70), y1)]): cv2.fillPoly(m, [np.int32(np.array(q) * 8)], 255, cv2.LINE_AA, 3)
    return (m / 255.).astype(f32)[..., None]
