"""how-times: the sun tells when to pray. The film is a clock with one hand, a shadow: a round plate of sand under the true path of the sun
(the days when day and night are equal, 30 degrees north; we look south, so the morning is on the left). Pages change when the shadow goes round. Second ink: bronze.
The surprise: the same hand that turns the pages turns out to be your own shadow, and the five times are five arcs of one round."""
from more import *
inks(second='#8A5A2B', paper='#F9F1DF', mat='#C98F3E', matline='#6E4312'); TURN = .9; S = Script('how-times', 12, hold={0: 1.4, 2: .5, 3: 1.4, 4: 1.3, 5: .5, 6: 1.3, 7: 1.2, 8: 1.3, 9: .7, 10: 1.2, 11: 1.8}); BODY = Body; FILL[PANTS], DOT[PANTS] = hexa('#6B5B49'), hexa('#3A2E20'); Z = FLOOR
MOVE = sweep; LAT = np.radians(30.); YOU, YOUD = WHITE, hexa('#B08A55'); SAND, SANDK = hexa('#EBD29A'), hexa('#8A6A34'); SUN, SUNL = hexa('#F2A92E'), hexa('#FBD87A')
def sun(H): h = np.radians(H); return np.array([np.sin(h), np.cos(h) * np.sin(LAT), np.cos(h) * np.cos(LAT)])  # x to the west (right), y to the south (away from us), z up
def height(H): return float(np.degrees(np.arcsin(np.clip(sun(H)[2], -1, 1))))
TOP = [(-20, '#1F2747'), (-12, '#33365E'), (-5, '#6B5F86'), (2, '#A9BFCB'), (14, '#B9DCE2'), (60, '#B4DBE4')]; LOW = [(-20, '#1F2747'), (-17, '#3A3558'), (-12, '#A2563F'), (-5, '#E98646'), (1, '#F6B45E'), (12, '#F3DDAE'), (30, '#D8ECEA'), (60, '#D5ECEE')]
def dawnlow(a): return ramp(a, [(-20, '#1F2747'), (-17, '#8D93B4'), (-12, '#E3DCD2'), (-5, '#F6D8A0'), (1, '#F8C56E'), (12, '#F3DDAE'), (30, '#D8ECEA'), (60, '#D5ECEE')])
def light(a): return float(np.interp(a, [-18, 0, 12], [.42, .78, 1.]))
def face(p, xy, r, a=1., rays=1., t=0.):
    """the sun: a plain round disc with short rays"""
    [p.line([(xy[0] + np.cos(w) * r * 1.26, xy[1] + np.sin(w) * r * 1.26), (xy[0] + np.cos(w) * r * (1.26 + .30 * rays), xy[1] + np.sin(w) * r * (1.26 + .30 * rays))], r * .13, SUN, alpha=a) for w in np.linspace(0, 2 * np.pi, 13)[:-1] + t * .15] if rays > .05 else None; p.disc(xy, r + max(r * .09, 3), INK, alpha=a); p.disc(xy, r, SUN, alpha=a); return p.disc((xy[0] - r * .16, xy[1] - r * .18), r * .66, SUNL, alpha=a * .8)
class Clock:
    """the plate, the dome of the sky over it, the ring the sun runs on"""
    def __init__(s, c=(540, 1320), R=430., el=25.): s.c, s.R = np.array(c, float), R; s.v = View(0, el, R, (0, 0, 0), c); s.path = s.v(np.array([sun(H) for H in np.linspace(-180, 180, 241)]))[:, :2]; s.plate = s.v(np.stack([np.cos(q := np.linspace(0, 2 * np.pi, 120, endpoint=False)) * .985, np.sin(q) * .985, q * 0], 1))[:, :2]
    def at(s, H): return s.v(sun(H)[None])[0][:2]
    def draw(s, p, H, t=0., east=False, tip=0., h=.42, mark=None):
        c, R = s.c, s.R; a = height(H); T, L = ramp(a, TOP), dawnlow(a) if east else ramp(a, LOW); hz = int(c[1]); g = ring(c, R * 1.055); lum = light(a)
        def sky(p):
            wash_sky(p, max(int(c[1] - R * 1.06), 0), min(hz + 40, HT), T, L); y = min(hz + 40, HT)
            if y < HT: p.C[y:] = hexa('#D9C08C') * GRAIN[y:]
            for i in range(46):  # stars, only when the sky is dark enough
                w = np.random.default_rng(i).uniform(0, 1, 3); al = float(np.clip((-a - 8) / 9, 0, 1)); al > 0 and p.disc((c[0] - R + w[0] * 2 * R, c[1] - R + w[1] * R * .9), 2.6 + 3.2 * w[2], hexa('#FBF0CF'), alpha=al)
        clip(p, g, sky); p.line(np.vstack([g, g[:1]]), 6)
        e = R * .06; low = np.vstack([s.plate[s.plate[:, 1] >= c[1]] + [0, e]]); q = np.vstack([s.plate, s.plate + [0, e]]); poly(p, q[ConvexHull(q).vertices], mix(hexa('#33365E'), hexa('#A67C3E'), (lum - .42) / .58), 6); poly(p, s.plate, mix(hexa('#4A5078'), SAND, (lum - .42) / .58), 6)
        k = H % 360; d = np.linspace(-180, 180, 241); above = np.array([height(x) > 0 for x in d]); [p.line(s.path[i], 5, SAGE if ab else hexa('#7A5A2C'), dash=None if ab else (16, 13), alpha=.95) for ab in (True, False) for i in np.split(np.arange(241), np.where(np.diff(above.astype(int)))[0] + 1) if above[i[0]] == ab and len(i) > 1]
        return a, lum
    def ground(s, q): q = np.asarray(q, float); return s.v(np.concatenate([q, np.zeros((len(q), 1))], 1))[:, :2]
    def sundisc(s, p, H, r=40, t=0.):
        a = height(H); xy = s.at(H)
        if a > 0: return face(p, xy, r, 1., 1., t)
        p.disc(xy, r + 4, hexa('#7A5A2C')); return p.disc(xy, r, mix(SUN, hexa('#D9C08C'), .55))
    def stick(s, p, H, h=.50, lum=1.):
        """a stick of wood, and its shadow where it really falls"""
        d = sun(H)
        if d[2] > .015:
            e = -d[:2] / d[2] * h; n = np.array([-e[1], e[0]]) / max(np.linalg.norm(e), 1e-6) * .034; q = s.ground([n * 1.1, e + n * .9, e - n * .9, -n * 1.1]); L = p.C.copy(); clip(p, s.plate, lambda p: poly(p, q, hexa('#6E4F24'), 0, .86 * min(d[2] / .10, 1)))
        w = .034 * s.R; b = s.c; t_ = s.v(np.array([[0, 0, h]]))[0][:2]; shaded(p, [(b[0] - w, b[1] + 4), (t_[0] - w * .85, t_[1] + 12), (t_[0], t_[1] - 8), (t_[0] + w * .85, t_[1] + 12), (b[0] + w, b[1] + 4)], WOOD * (.55 + .45 * lum), WOODD, light=(1 if d[0] > 0 else -1, 0), depth=34, pitch=8, line=6); return p
G1 = Clock()
def hand(p, t, P):
    """whole days run over the plate; the shadow of the stick is the hand of the clock. Then two days are counted"""
    a1, a2 = S.u(1), S.u(2); T = [0., 4.0, a2 + .1, a2 + 1.9, a2 + 3.6, 99]; H = float(np.interp(t, [0, 3.6, a1 + 1.2, a2 + .2, a2 + 1.7, a2 + 3.1, a2 + 4.2], [-74, 86, 180, 262, 262 + 215, 262 + 215 + 215, 262 + 215 + 330])); H = H - 360 * round(H / 360); a, lum = G1.draw(p, H, t, east=H < 0); up = height(H) > 0; H_ = H; up or G1.sundisc(p, H_, 40, t)
    up and G1.sundisc(p, H_, 40, t); G1.stick(p, H, lum=lum)
    [(p.disc((408 + i * 264 - 0, 1846), 54 * grow(cl(t, a2 + .3 + i * 1.4, a2 + .6 + i * 1.4)) + .1, INK), p.disc((408 + i * 264, 1846), 47 * grow(cl(t, a2 + .3 + i * 1.4, a2 + .6 + i * 1.4)) + .1, GOLD, str(i + 1) if t > a2 + .6 + i * 1.4 else None, INK, 66)) for i in (0, 1) if t > a2 + .3 + i * 1.4]
    S.words(p, t, 236, size=122 if t < a1 - .1 else 108, src='two days' if t > a1 - .1 else None, bottom=660)
YH = 1420
def cutland(p, t, P, a, sunx, manx, who, east, R=118, glow=None):
    """a cut through the land: the sky, the edge of the ground, and the sun where it really is, also when nobody sees it. a = its height in degrees"""
    T, L = ramp(a, TOP), dawnlow(a) if east else ramp(a, LOW); y0 = 700; k = np.linspace(0, 1, YH - y0, dtype=f32)[:, None, None]; lum = light(a); xx = np.arange(W, dtype=f32)[None, :, None]; near = np.exp(-((xx - sunx) / 520.) ** 2) * (.75 if a < 4 else 0); g = np.clip(k ** (2.2 + max(-a, 0) * .16) * (1 - .35 * (1 - near / .75 if a < 4 else 0)), 0, 1); p.C[y0:YH] = (T * (1 - g) + L * g) * GRAIN[y0:YH]
    for i in range(70): w = np.random.default_rng(i + 5).uniform(0, 1, 3); al = float(np.clip((-a - 7 - 7 * w[2]) / 4, 0, 1)) * (1 - w[1] ** 3); al > .02 and p.disc((w[0] * W, y0 + 24 + w[1] * (YH - y0 - 80)), 3 + 3.6 * w[2], hexa('#FBF0CF'), alpha=al)
    p.line([(0, y0), (W, y0)], 6); xy = (sunx, YH - a * 15.5 - (R if False else 0)); above = xy[1] - R < YH
    if above: clip(p, [(0, y0), (W, y0), (W, YH), (0, YH)], lambda p: face(p, xy, R, 1., cl(a, -1, 7), t))
    p.C[YH:] = mix(hexa('#D9BC82'), hexa('#8F7850'), 1 - lum) * GRAIN[YH:]; yy = np.arange(YH, HT)
    for i, y in enumerate((YH + 60, YH + 150, YH + 262, YH + 390)): q = np.stack([np.linspace(0, W, 60), y + 9 * np.sin(np.linspace(0, 7, 60) + i * 1.7)], 1); p.line(q, 3.4, hexa('#A88951'), dash=(90, 40))
    if xy[1] + R > YH: clip(p, [(0, YH), (W, YH), (W, HT), (0, HT)], lambda p: (p.line(ring(xy, R, 0, 360, 90), 6, hexa('#7A5A2C'), dash=(18, 13)), p.disc(xy, R - 6, SUN, alpha=.30)))
    glow and glow(p); p.line([(0, YH), (W, YH)], 8); sp = who; keep = p.C.copy(); put_down(p, sp, manx, YH); m = np.abs(p.C - keep).sum(-1, keepdims=True) > 1; p.C = np.where(m, p.C * (lum + (1 - lum) * hexa('#5C6288') / 255 * 1.1), p.C).astype(f32); return xy
def stopsign(p, x, y, r, k):
    g = grow(k)
    if g > .02: q = lambda f: [(x + np.cos(np.radians(22.5 + 45 * i)) * r * f * g, y + np.sin(np.radians(22.5 + 45 * i)) * r * f * g) for i in range(8)]; poly(p, q(1.), WHITE, 6); poly(p, q(.84), RED, 0); poly(p, [(x - r * .5 * g, y - r * .14 * g), (x + r * .5 * g, y - r * .14 * g), (x + r * .5 * g, y + r * .14 * g), (x - r * .5 * g, y + r * .14 * g)], WHITE, 0)
def man(P, name, k=205, az=52): return pman(P, name, (az, 0), k, YOU, dot=YOUD)
def raising(P, u, k=205, az=52): u = round(u * 10) / 10; return man(P, 'up') if u <= 0 else man(P, 'fold') if u >= 1 else figure(P, f'rf{u}', blend(posture(P, 'up'), posture(P, 'fold'), u), (az, 0), k, YOU, dot=YOUD)
def dawn(p, t, P):
    """a thread of white light runs along the edge of the land; the sun is still under it"""
    d = S.u(4) - TURN; e = 118 / 15.5; a = float(np.interp(t, [0, .5, d - 1.1, d - .2], [-19, -18, -e - 1.2, -e - .1])); k = soft(t, .35, 1.9)
    def glow(p):
        for h, al in ((150, .60), (44, .95)): r = np.s_[YH - h:YH - 4]; m = (np.linspace(0, 1, h - 4, dtype=f32)[:, None] ** 2 * np.clip((k * 900 - np.abs(np.arange(W, dtype=f32) - 700)) / 140, 0, 1)[None] * al)[..., None]; p.C[r] = p.C[r] * (1 - m) + hexa('#FFF8E6') * m
    cutland(p, t, P, a, 700, 292, raising(P, cl(t, 1.3, 2.0)), True, glow=glow); stopsign(p, 700, YH - 104, 78, cl(t, d - 1.0, d - .65)); t > d - .9 and p.line([(700, YH - 28), (700, YH - 6)], 9, RED); S.words(p, t, 236, n=1, src='fixed times', bottom=660)
G2 = Clock((540, 1590), 640., 25.); G2K = 640 * .62 / 1.70
def standing_man(P, az): A = dict(posture(P, 'up')); return A
def shadow_on(p, P, G, H, k, az, col, a, name='up'):
    """the man in the middle of the plate throws his own shadow"""
    v = View(az, 25, k, (0, 0, Z), tuple(G.c)); d = sun(H); A = np.radians(az); s = d[0] * np.array([np.cos(A), np.sin(A), 0]) + d[1] * np.array([-np.sin(A), np.cos(A), 0]) + d[2] * np.array([0, 0, 1.]); start(P); cloth(P, 1); put(P, posture(P, name)); cast(p, P, v, s, col, a, box=G.plate); start(P); return p
def noon(p, t, P):
    """the sun over the highest point; the shortest shadow of the day is kept in gold"""
    d = S.u(5) - TURN; H = float(np.interp(t, [0, 1.5, 2.1, d - .3, d + 1], [-42, 0, 0, 13, 15])); a, lum = G2.draw(p, H, t); top = G2.at(0); p.line([(top[0], top[1] - 86), (top[0], top[1] + 88)], 6, RED if t < 2.1 else SAGE, dash=(14, 10)); az = -28; [shadow_on(p, P, G2, 0., G2K, az, GOLD, .95)] if t > 1.5 else None; shadow_on(p, P, G2, H, G2K, az, SANDK, .72)
    G2.sundisc(p, H, 58, t); put_down(p, figure(P, 'noonman', posture(P, 'up'), (az, 25), G2K, YOU, dot=YOUD), *G2.c); tick(p, (top[0] + 214, top[1] + 20), 58, cl(t, d - 1.2, d - .8), GREEN); S.words(p, t, 236, n=2, src='noon when', bottom=640)
def longer(p, t, P):
    """from the side: the noon shadow stays in gold, the rest grows until it is as long as he is tall; then twice"""
    a6 = S.u(6); f0 = 1 / np.tan(np.radians(60)); g = .02 + .98 * soft(t, .5, 3.3) + soft(t, a6 + .5, a6 + 2.6); z = 1 - .36 * soft(t, a6 + .1, a6 + 1.1); hpx = 440 * z; X, Y = 812, 1590; el = 12.; k = hpx / 1.70 / np.cos(np.radians(el)); alt = np.arctan2(1, f0 + g); poly(p, [(0, 700), (W, 700), (W, 1330), (0, 1330)], ramp(np.degrees(alt), LOW) * 0 + hexa('#D3E8E8'), 0); wash_sky(p, 700, 1330, hexa('#B9DCE2'), ramp(np.degrees(alt), LOW)); p.C[1330:] = SAND * GRAIN[1330:]; p.line([(0, 700), (W, 700)], 6); p.line([(0, 1330), (W, 1330)], 5)
    [p.line(bez((x, y), (x + 50, y - 9), (x + 110, y), n=9), 3.4, hexa('#C4A566')) for x, y in ((70, 1390), (420, 1370), (900, 1410), (130, 1800), (560, 1840), (880, 1790), (320, 1880))]
    v = View(78, el, k, (0, 0, Z), (X, Y)); r = v.r; s = r * np.cos(alt) + np.array([0, 0, 1.]) * np.sin(alt); s0 = r * np.cos(np.pi / 3) + np.array([0, 0, 1.]) * np.sin(np.pi / 3); start(P); cloth(P, 1); A = dict(posture(P, 'up')); A['nod'] = 14.; put(P, A); cast(p, P, v, s, SANDK, .70); cast(p, P, v, s0, GOLD, .95); start(P); hd = np.array([X, Y - hpx]); tip = np.array([X - hpx * (f0 + g), Y]); q = hd + np.array([np.cos(alt), -np.sin(alt)]) * 200; p.line([q, tip], 4.5, SUN, dash=(20, 13)); face(p, q, 56, 1., 1., t); put_down(p, figure(P, 'side', A, (78, el), 440 / 1.70 / np.cos(np.radians(el)), YOU, dot=YOUD), X, Y, 1., z)
    y1 = Y + 82; b0, b1 = X - hpx * f0, X - hpx * (f0 + min(g, 1)); br = lambda q0, q1, col, w=20: (p.line([q0, q1], w + 11, INK), p.line([q0, q1], w, col)); br((X, y1), (b0, y1), GOLD)
    u = soft(t, 2.6, 4.0); g > .05 and br((b0 - 10, y1), (X - hpx * (f0 + g), y1), hexa('#D9C9A0') if g <= 1.001 or u < 1 else hexa('#D9C9A0'))
    th = u * np.pi / 2; pv = np.array([X + 118 * (1 - u) + (b0 - 10 - X) * u, Y + (y1 - Y) * u]); e = pv + hpx * np.array([-np.sin(th), -np.cos(th)]) * (1 - .02 * u); up_ = cl(t, .9, 1.6); br(pv, pv + (e - pv) * float(ease(up_)), RED) if up_ > .02 else None; n_ = (pv + e) / 2; up_ > .9 and (p.disc(n_, 42 * z + 6, INK), p.disc(n_, 42 * z, WHITE, '1', INK, int(64 * z + 8)))
    w = cl(t, a6 + 1.4, a6 + 2.6)
    if w > 0: b2, b3 = X - hpx * (f0 + 1) - 10, X - hpx * (f0 + 2); br((b2, y1), (b2 + (b3 - b2) * float(ease(w)), y1), RED); w > .7 and (p.disc(((b2 + b3) / 2, y1), 42 * z + 6, INK), p.disc(((b2 + b3) / 2, y1), 42 * z, WHITE, '2', INK, int(64 * z + 8)))
    tick(p, (170, 1790), 62, cl(t, 4.1, 4.5), GREEN) if t < a6 - .1 else None; S.words(p, t, 236, n=3, src='afternoon when', bottom=660)
def sunset(p, t, P):
    """it touches the edge: wait. The last rim is gone: now"""
    d = S.u(8) - TURN; e = 118 / 15.5; a = float(np.interp(t, [0, 1.0, d - 1.2, d], [e + 3.4, e * .55, -e - .2, -e - 1.2])); gone = t > d - 1.2; xy = cutland(p, t, P, a, 700, 292, raising(P, cl(t, d - 1.1, d - .45)), False); gone or p.cross((700, 1010), 118, cl(t, .5, .85)); tick(p, (700, 1040), 104, cl(t, d - 1.15, d - .8), GREEN); S.words(p, t, 236, n=4, src='until when', bottom=640)
def night(p, t, P):
    """the band of colour gets thinner and is gone; then the stars are all there"""
    d = S.u(9) - TURN; a = float(np.interp(t, [0, d - 1.3, d], [-9, -18, -20])); cutland(p, t, P, a, 700, 292, raising(P, cl(t, d - 1.2, d - .55)), False); tick(p, (700, 1040), 104, cl(t, d - 1.15, d - .8), hexa('#A8C98A')); S.words(p, t, 236, n=5, src='until when', bottom=640)
DC, DR = np.array([516., 1290.]), 372.
def pol(H, r): h = np.radians(H - 90); return DC + np.array([np.cos(h), np.sin(h)]) * r  # noon above, evening on the right, midnight below
def band(H0, H1, r0, r1, n=60): h = np.radians(np.linspace(H0, H1, n) - 90); c, s_ = np.cos(h), np.sin(h); return np.vstack([np.stack([DC[0] + c * r1, DC[1] + s_ * r1], 1), np.stack([DC[0] + c * r0, DC[1] + s_ * r0], 1)[::-1]])
HR = lambda h: (h - 12) * 15.
ARCS = [(HR(4.72), HR(5.72)), (HR(12.12), HR(14.9)), (HR(15.55), HR(17.1)), (HR(18.07), HR(19.05)), (HR(19.5), HR(21.7))]
def rounds(p, t, P):
    """the whole day as one round. The first day leaves a dot at every beginning, the second at every end; the time is the arc between"""
    a = S.u(10); d1, d2 = (.2, a * .50), (a * .52, a - .15); two = t > d2[0]; H = float(np.interp(t, [d1[0], d1[1], d2[0], d2[1]], [-120, 158, -120 + 360, 158 + 360])); W0 = lambda x: (x + 180) % 360 - 180
    def base(p):
        p.disc(DC, DR + 8, INK); p.disc(DC, DR, NIGHT); clip(p, band(-90, 90, 0, DR), lambda p: tint(p, (0, 700, W, 1500), hexa('#BFE0E4'))); q = 20.9
        for s_ in (-1, 1): [clip(p, band(s_ * (90 + q * j / 6), s_ * (90 + q * (j + 1) / 6), 0, DR), lambda p, j=j: tint(p, (0, 700, W, 1900), mix(hexa('#EE9A50') if s_ > 0 else hexa('#F3D9A8'), NIGHT, (j / 6) ** .8))) for j in range(6)]
        [p.disc((DC[0] + np.cos(w) * r, DC[1] + abs(np.sin(w)) * r), 4, hexa('#FBF0CF')) for w, r in ((x * 1.31, 120 + (x * 71) % 210) for x in range(26)) if abs(np.sin(w)) * r > 110]; p.line([(DC[0] - DR - 60, DC[1]), (DC[0] + DR + 60, DC[1])], 7); p.line(ring(DC, DR, 0, 360, 120), 7); [poly(p, band(x0, x1, DR - 82, DR - 16), hexa('#F6E9C8'), 5, .92) for x0, x1 in ARCS]
    once(p, 'rounds', base); f = soft(t, a + .2, a + 1.7)
    for i, (x0, x1) in enumerate(ARCS):
        f > 0 and poly(p, band(x0, x0 + (x1 - x0) * f, DR - 82, DR - 16), GOLD, 5); [(p.disc(pol(x, DR - 49), 25, INK), p.disc(pol(x, DR - 49), 18, c)) for x, c, day in ((x0, WHITE, 0), (x1, RED, 1)) if (t > np.interp(x, [-120, 158], d1 if day == 0 else d2))]
        m = pol((x0 + x1) / 2, DR + 62); g = grow(cl(t, .1 + i * .08, .4 + i * .08)); g > .02 and p.disc(m, 42 * g, GOLD, str(i + 1), INK, int(58 * g) + 1)
    if t < a + .1: xy = pol(W0(H), DR - 49); face(p, xy, 30, 1., 1., t)
    c = WHITE if not two else RED; f2 = 1 - soft(t, a, a + .4) if False else 1.
    if t < a: p.disc(DC, 106, INK); p.disc(DC, 98, c, '2' if two else '1', PAPER if two else INK, 150)
    else: [(p.disc(DC + [s_ * 92 * (1 - .0), 0], 62, INK), p.disc(DC + [s_ * 92, 0], 55, cc, str(n_), tc, 84)) for s_, cc, n_, tc in ((-1, WHITE, 1, INK), (1, RED, 2, PAPER))]; p.line([(DC[0] - 24, DC[1]), (DC[0] + 24, DC[1])], 18, INK); p.line([(DC[0] - 21, DC[1]), (DC[0] + 21, DC[1])], 9, GOLD)
    S.words(p, t, 236, src='two days', bottom=640)
def tomorrow(p, t, P):
    """the plate again, before the day: the first light, then the first long shadow; the phone lies beside it, dark"""
    d = S.L[-1].t1 - S.base; H = float(np.interp(t, [0, .5, d + 1.6], [-112, -108, -58])); a, lum = G1.draw(p, H, t, east=True); G1.sundisc(p, H, 40, t); G1.stick(p, H, lum=lum); p2 = P.ph if hasattr(P, 'ph') else sprite(lambda q: phone(q, 540, 1200, .92, False)); P.ph = p2; im, m, o = p2; dark = P.pd if hasattr(P, 'pd') else sprite(lambda q: (phone(q, 540, 1200, .92, False), poly(q, rrect(540 - 58, 1200 - 121, 540 + 58, 1200 + 121, 9), hexa('#2E2C36'), 3), q.line([(500, 1290), (560, 1105)], 10, hexa('#4B4A55')))); P.pd = dark; put_down(p, dark, 150, 1700); S.words(p, t, 236, size=112, bottom=660)
STEPS = S.steps([(0, hand), (3, dawn), (4, noon), (5, longer), (7, sunset), (8, night), (9, rounds), (11, tomorrow)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
