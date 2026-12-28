"""how-direction: finding Makkah. Every page is a piece of one huge compass dial that turns under the paper's window. Second ink: plum.
The surprise: a whole row of mats turns round at once; and on the globe a real thread is pulled tight (the shortest way, computed) that shows why New York prays to the north east."""
from more import *
inks(second='#6B2F55', paper='#F4ECDF', mat='#C9853B', matline='#6E3F17'); MOVE = spin; TURN = 1.0; S = Script('how-direction', 12, secs={11: 17.2}, hold={2: .8, 3: .4, 6: .5, 8: .6, 10: .5, 11: .6}); BODY = Body; Z = FLOOR; GREEN = hexa('#4F7F3F'); OCEAN, LANDC = hexa('#BFD8DC'), hexa('#D9BE86')
LAND = [np.array(q) for q in json.load(open(H / 'land.json'))['land']]; NYC, MAK = (-74.0, 40.7), (39.83, 21.42)
def dial(p, col=None, lit=None):
    """the edge of the great dial: its middle lies far below the page, where the pages turn round"""
    col = SAGE if col is None else col; c = np.array([W / 2, HT + 900.]); t = np.radians(np.arange(-14, 14.01, .5)); q = lambda r, a: c + r * np.stack([np.sin(a), -np.cos(a)], -1); p.line(q(2812, t), 6, col); p.line(q(2736, t), 3, col); [p.line([q(2812, a), q(2736 if i % 10 == 0 else 2766 if i % 5 == 0 else 2784, a)], 8 if i % 10 == 0 else 4, col) for i, a in enumerate(np.radians(np.arange(-15, 15.01, .5)))]; return p
def turned(q, a, c): a = np.radians(a); q = np.asarray(q, float); return np.stack([q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a), q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a)], 1) + c
def rose(p, c, R, a, alpha=1.):
    """a compass rose: north stays where it is, the long needle turns"""
    c = np.array(c, float)
    for r, w in ((R, 7), (R * .90, 3), (R * .34, 3)): p.line(ring(c, r), w, SAGE, alpha=alpha)
    [p.line([c + np.array([np.sin(b), -np.cos(b)]) * R * .90, c + np.array([np.sin(b), -np.cos(b)]) * R], 7 if i % 6 == 0 else 3, SAGE, alpha=alpha) for i, b in enumerate(np.radians(np.arange(0, 360, 7.5)))]
    for k, L, w in ((45, .60, .11), (0, .86, .13)):
        for i in range(4):
            for s in (-1, 1): poly(p, turned([(0, 0), (s * R * w, -R * w), (0, -R * L)], k + 90 * i, c), SAGE if s > 0 else WHITE, 3.5, alpha)
    return p.text('N', c + [0, -R - 44], 62, SAGE, 900, anchor='mm', alpha=alpha)
def mat(p, c, w, h, a, col):
    """a small prayer mat seen from straight above, its arch at the front; it lies on the ground"""
    c = np.array(c, float); m = lambda e: np.array([(-w / 2 + e, -h / 2 + e), (w / 2 - e, -h / 2 + e), (w / 2 - e, h / 2 - e), (-w / 2 + e, h / 2 - e)]); poly(p, turned(m(0), a, c + [7, 9]), hexa('#C9BCA2'), 0); poly(p, turned(m(0), a, c), col, 5); poly(p, turned(m(w * .09), a, c), WHITE, 3)
    i = w * .5 - w * .17; y0, y1 = h / 2 - w * .17, -h / 2 + w * .17; return poly(p, turned(np.vstack([[(-i, y0)], [(-i, y1 + w * .42)], bez((-i, y1 + w * .42), (-i * .8, y1 + w * .12), (0, y1)), bez((0, y1), (i * .8, y1 + w * .12), (i, y1 + w * .42)), [(i, y0)]]), a, c), col, 3)
def row(p, t, P):
    """the mosque from straight above, four walls of earth; inside it the great needle turns from Jerusalem to Makkah. Nobody is there"""
    dial(p); a1, a2 = S.u(1), S.u(2); k = soft(t, .35, 1.9) * (1 - soft(t, a1 - .3, a1 + .7)) + soft(t, a2 + 1.0, a2 + 2.6); c = np.array((516., 1230.)); x0, y0, x1, y1 = 118, 832, 914, 1628; w = 44
    def walls(p):
        poly(p, rrect(x0, y0, x1, y1, 10) + [10, 13], hexa('#C9BCA2'), 0); shaded(p, rrect(x0, y0, x1, y1, 10), hexa('#D3A873'), hexa('#8A5C2E'), depth=700, pitch=9, line=6, most=.3); poly(p, rrect(x0 + w, y0 + w, x1 - w, y1 - w, 6), hexa('#EBD5A6'), 5); poly(p, [(x1 - w - 4, 1180), (x1 + 4, 1180), (x1 + 4, 1290), (x1 - w - 4, 1290)], hexa('#EBD5A6'), 0); [p.line([(a, b), (a, b + 0)] if 0 else [(x1 - w, b), (x1, b)], 5) for a, b in ((0, 1180), (0, 1290))]
        rg = np.random.default_rng(3); [p.line([(a, b), (a + 26, b)], 2.8, hexa('#8A5C2E')) for a in np.arange(x0 + 20, x1 - 40, 58) for b in (y0 + 22, y1 - 22)]; [p.line([(a, b), (a, b + 26)], 2.8, hexa('#8A5C2E')) for b in np.arange(y0 + 66, y1 - 60, 58) for a in (x0 + 22, x1 - 22) if not (a > c[0] and 1150 < b < 1300)]; [p.line(bez((a, b), (a + 24, b - 7), (a + 52, b), n=8), 3, hexa('#C29A5E')) for a, b in rg.uniform((x0 + 70, y0 + 70), (x1 - 130, y1 - 70), (22, 2))]; rose(p, c, 292, 0, .8)
    once(p, 'walls', walls); S.words(p, t, 236, size=112, src=None if t < a1 - .1 else 'news came'); L = 262; q = np.radians(180 * k); d = np.array([np.sin(q), -np.cos(q)]); n = np.array([d[1], -d[0]]); poly(p, [c - d * 120 + n * 26, c + d * (L - 90) + n * 26, c + d * (L - 90) + n * 66, c + d * L, c + d * (L - 90) - n * 66, c + d * (L - 90) - n * 26, c - d * 120 - n * 26], RED, 6); p.disc(c, 34, INK); p.disc(c, 16, GOLD)
    e = soft(t, a1 + .4, a1 + 1.0) * (1 - soft(t, a2 + .8, a2 + 1.2)); e > 0 and p.text('Jerusalem', (516, 762), 66, RED, 900, anchor='mm', alpha=e); g = soft(t, a2 + 1.2, a2 + 1.8); g > 0 and house(p, (516, 1738), 62 * g)
def phone(p, t, P):
    """a phone lies flat on an open palm; iron keys pull its needle away"""
    dial(p); S.words(p, t, 236, n=1, src='turn your faces'); d = S.L[4].t0 - S.L[3].t0; v = View(180, 66, 2750, (.022, -.445, .20), (400, 1150)); off = soft(t, d * .50, d * .66); P.ground = None; A = standing(P); A['hands'] = {q: (*h[:3], 1) for q, h in A['hands'].items()}; A['hands']['L'] = (np.array([.045, -.335, .165]), (.7, .9, -.6), palm(P, 'L', (-.12, -1, .02), (0, .03, 1)), 1); A['fingers'] = {'L': (7., 5.), 'R': (9., 2.)}
    def draw(g):
        put(P, A); m = arm(P, 'L'); c = np.array([.022, -.440, .214]); g.box(v, c, (.084, .172, .010), THING); g.mesh_ = None; person(P, g, v, m, cuff(P, 'L'), outer=6.2, inner=4., feet='', hands='L'); q = lambda e: v(np.array([[c[0] - x, c[1] - y, c[2] + .0055] for x, y in e]))[:, :2]; [poly(g, q([(-.037, -.079), (.037, -.079), (.037, .079), (-.037, .079)]), hexa('#FFFBF1'), 4) for _ in (0, 1, 2)]; o = q([(0, 0)])[0]; th = np.linspace(0, 6.29, 60); R = .031; g.line(q(np.stack([np.cos(th) * R, np.sin(th) * R], 1)), 5, SAGE)
        b = np.radians(66 * soft(t, .3, .9) * (1 - off) + (1 - off) * 9 * np.sin(t * 7) + 16 * np.sin((t - d * .66) * 9) * np.exp(-max(t - d * .66, 0) * 3.2) * (t > d * .60)); f = lambda e: q([(x * np.cos(b) + y * np.sin(b), -x * np.sin(b) + y * np.cos(b)) for x, y in e]); poly(g, f([(-.007, 0), (0, .029), (.007, 0)]), RED, 3); poly(g, f([(-.007, 0), (0, -.029), (.007, 0)]), hexa('#C9C2B0'), 3); g.disc(o, 9, INK); h = q([(0, .064)])[0]; house(g, h, 26); keys(g, 800 + 420 * off, 1120, .3 + .1 * np.sin(t * 5) * (1 - off))
    boxed(p, (66, 690, 1014, 1690), draw, tint=hexa('#E9DFC8')); t < d * .52 and p.cross((892, 800), 72, cl(t, 1.0, 1.4)); t > d * .8 and p.tick((892, 800), 72, cl(t, d * .8, d * .8 + .35)); P.ground = FLOOR + .003
def arm(P, q):
    k = f'a{q}'
    if not hasattr(P, k): c = __import__('copy').copy(P.arms); c.field = np.full(len(P.arms.rest), -1, f32); c.T = P.arms.T[np.sign(P.arms.rest[P.arms.T[:, 0], 0]) == side(q)]; setattr(P, k, c)
    return getattr(P, k)
def cuff(P, q):
    k = f'c{q}'
    if not hasattr(P, k): m = P.meshes[1]; c = __import__('copy').copy(m); x = m.rest[m.T[:, 0], 0]; c.T = m.T[(np.abs(x) > .20) & (np.sign(x) == side(q))]; setattr(P, k, c)
    return getattr(P, k)
def keys(p, x, y, a):
    """two iron keys on a ring, lying on the table"""
    c = np.array([x, y], float); g, dk = hexa('#A9A694'), hexa('#6B6857')
    for i, b in enumerate((a + .1, a + .75)):
        q = np.vstack([ring((0, 0), 1, 0, 0, 1) * 0, ]); f = lambda e: turned(e, np.degrees(b), c + [0, 52]); poly(p, f([(-13, 60), (13, 60), (13, 232), (-13, 232)]) + [6, 8], hexa('#C9BCA2'), 0); poly(p, f([(-13, 60), (13, 60), (13, 236), (0, 250), (-13, 236)]), g, 5); [poly(p, f([(13, w), (13 + z, w), (13 + z, w + 20), (13, w + 20)]), g, 4.5) for w, z in ((158, 26), (190, 34), (220, 20))]; o = f([(0, 34)])[0]; p.disc(o, 50, INK); p.disc(o, 44, g); p.disc(o + (c - o) * .25, 15, INK)
    p.line(ring(c, 58), 17, INK); return p.line(ring(c, 58), 8, dk * 1.5)
def body(p, t, P):
    """the head alone is not enough; then the whole body turns in small steps, and the mat with it"""
    dial(p); S.words(p, t, 236, n=2, src='turn your faces'); d = S.L[5].t0 - S.L[4].t0; c = (516, 1330); steps = sum(soft(t, d * .46 + i * .30, d * .46 + i * .30 + .22) for i in range(4)) / 4; yaw = 76 * (1 - steps); head = 64 * soft(t, .25, .9) * (1 - steps); c = (516, 1400); p.line([(516, 1600), (516, 905)], 7, RED, 1, dash=(26, 18)); arc(p, [(516, 950), (516, 846)], RED, 15, 1, 54); house(p, (516, 752), 66)
    v = View(180 + yaw, 73, 730, (0, 0, Z + .4), c); carpet(p, v, Z, (-.62, .40), .34); p.press(k=v.k); A = dict(folded(P)); A['look'] = head; put(P, A); person(P, p, v, outer=5.4, inner=3.5); t < d * .46 and p.cross((890, 860), 72, cl(t, .9, 1.3)); t > d * .46 + 1.3 and p.tick((890, 860), 72, cl(t, d * .46 + 1.3, d * .46 + 1.65))
def ll(q): q = np.radians(np.atleast_2d(np.asarray(q, float))); return np.stack([np.cos(q[:, 1]) * np.cos(q[:, 0]), np.cos(q[:, 1]) * np.sin(q[:, 0]), np.sin(q[:, 1])], 1)
def ortho(lon, lat): a, b = np.radians(lon), np.radians(lat); f = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)]); r = np.array([-np.sin(a), np.cos(a), 0]); return r, np.cross(f, r), f
def globe(p, c, R, lon, lat):
    """a school globe, the real coasts, seen from straight over a point"""
    c = np.array(c, float); r, u, f = ortho(lon, lat); pr = lambda X: np.stack([c[0] + R * (X @ r), c[1] - R * (X @ u)], 1); shaded(p, ring(c, R, n=120), OCEAN, hexa('#6F9AA3'), light=(-.4, -.6), depth=2 * R, pitch=11, line=0)
    for q in LAND:
        e = np.vstack([a + (b - a) * np.linspace(0, 1, max(int(np.hypot(*(b - a)) / 3), 1), endpoint=False)[:, None] for a, b in zip(q, np.roll(q, -1, 0)) if abs(a[0] - b[0]) < 180] or [q]); X = ll(e); z = X @ f
        if (z > 0).sum() < 4: continue
        s = X - np.minimum(z, 0)[:, None] * f; s = np.where((z < 0)[:, None], s / np.linalg.norm(s, axis=1, keepdims=True), X); poly(p, pr(s), LANDC, 3)
    for la in (-60, -30, 0, 30, 60): X = ll(np.stack([np.linspace(-180, 180, 240), np.full(240, la)], 1)); _run(p, pr(X), X @ f > 0)
    for lo in range(-180, 180, 30): X = ll(np.stack([np.full(120, lo), np.linspace(-90, 90, 120)], 1)); _run(p, pr(X), X @ f > 0)
    p.line(ring(c, R, n=120), 8); return pr, f
def _run(p, q, on):
    i = np.where(np.diff(np.r_[0, on.astype(int), 0]))[0]; [p.line(q[a:b], 1.8, SAGE, alpha=.45) for a, b in zip(i[::2], i[1::2]) if b - a > 2]
def thread(k): a, b = ll(NYC)[0], ll(MAK)[0]; w = np.arccos(a @ b); s = np.linspace(0, k, 80)[:, None]; return (np.sin((1 - s) * w) * a + np.sin(s * w) * b) / np.sin(w)
def world(p, t, P):
    dial(p); a6 = S.u(6); S.words(p, t, 236, n=3, src='shortest way over the globe'); c, R = np.array([516, 1120]), 392; o = np.radians(np.linspace(-62, 118, 60)); m = np.stack([c[0] + np.cos(o) * (R + 34), c[1] + np.sin(o) * (R + 34)], 1); p.line(m, 30, INK); p.line(m, 18, hexa('#C08A55')); poly(p, [(c[0] - 26, c[1] + R + 28), (c[0] + 26, c[1] + R + 28), (c[0] + 40, 1640), (c[0] - 40, 1640)], hexa('#C08A55'), 6); poly(p, np.vstack([bez((c[0] - 170, 1690), (c[0] - 150, 1632), (c[0], 1628)), bez((c[0], 1628), (c[0] + 150, 1632), (c[0] + 170, 1690))]), hexa('#C08A55'), 6); p.line([(60, 1693), (1020, 1693)], 8)
    pr, f = globe(p, c, R, -34 - 12 * (1 - soft(t, 0, 1.4)), 30); a, b = pr(ll(NYC))[0], pr(ll(MAK))[0]; k = soft(t, .9, 2.4); sag = .10 * (1 - soft(t, 2.4, 3.0))
    if k > 0: X = thread(k); q = pr(X); w = np.sin(np.linspace(0, np.pi, len(q)) * 1.) * k; q = q + np.stack([14 * w * sag * 10 * np.sin(np.arange(len(q)) * .5) * .3, 60 * w * sag * 10 * .5], 1); p.line(q, 12, INK); p.line(q, 7, RED)
    p.disc(a, 17, INK); p.disc(a, 11, WHITE); house(p, b, 24); p.text('New York', a + [30, 62], 48, INK, 900, anchor='lm')
    g = soft(t, a6 + .1, a6 + .5)
    if g > 0:  # what the thread does when it leaves the city: north east
        q = pr(thread(.33)); u = unit(q[22] - q[0]); no = unit(pr(ll((NYC[0], NYC[1] + 4)))[0] - a); n_ = a + no * 170; p.line([a, n_], 7, INK, g, dash=(20, 13)); g > .5 and (p.disc(n_ + no * 30, 38, INK), p.disc(n_ + no * 30, 32, WHITE, 'N', INK, 54)); arc(p, [a + u * 30, a + u * 215], RED, 17, soft(t, a6 + .4, a6 + 1.0), 58)
def hall(p, t, P):
    """a mosque hall without its roof, seen from above and behind; the niche in the front wall"""
    dial(p); a8 = S.u(8); S.words(p, t, 236, n=4, src='between east and west'); v = View(203, 42, 150, (0, -.2, 0), (540, 1270)); w, l, h = 2.5, 2.9, 1.55; B = lambda c, s, part: p.box(v, c, s, part); B((0, 0, -.06), (2 * w + .3, 2 * l + .3, .12), THING2); B((0, -l, h / 2), (2 * w + .16, .16, h), THING); B((-w, 0, h / 2), (.16, 2 * l, h), THING); B((w, 0, h / 2 * .30), (.16, 2 * l, h * .30), THING); B((0, l, h / 2 * .16), (2 * w + .16, .16, h * .16), THING)
    for i in range(5): y = -l + .55 + i * 1.02; p.flat(v, [(-w + .16, y), (w - .16, y), (w - .16, y + .70), (-w + .16, y + .70)], .004, MAT if i % 2 == 0 else MAT2)
    p.press(5.4, 3.4, k=v.k); q = lambda e: v(np.array([[x, -l + .09, z] for x, z in e]))[:, :2]; ar = lambda s: np.vstack([[(-.50 * s, 0)], [(-.50 * s, .62 * s)], bez((-.50 * s, .62 * s), (-.42 * s, 1.0 * s), (0, 1.22 * s)), bez((0, 1.22 * s), (.42 * s, 1.0 * s), (.50 * s, .62 * s)), [(.50 * s, 0)]]); g = .5 + .5 * soft(t, .4, 1.4); poly(p, q(ar(1.08)), SAGE, 5); poly(p, q(ar(.84)), GOLD * g + hexa('#8A6A2A') * (1 - g), 4)
    [poly(p, v(np.array([[x, -l + .09, z] for x, z in ((s * 1.5 - .3, .55), (s * 1.5 + .3, .55), (s * 1.5 + .3, 1.15), (s * 1.5 - .3, 1.15))]))[:, :2], hexa('#BFD8DC'), 4) for s in (-1, 1)]
    n = lambda x, y, z=.02: v(np.array([[x, y, z]]))[0][:2]; a0, a1 = n(0, .9), n(0, -l + .2); dirn = unit(n(0, -4.0) - n(0, 0)); e = n(0, -l - .1, h) + dirn * 150; k = soft(t, .9, 2.0); fan = soft(t, a8 + .2, a8 + 1.0)
    if fan > 0:
        th = np.radians(np.linspace(-20, 20, 24) * fan); L = 3.4; F_ = np.vstack([[a0], [n(np.sin(b) * L, .9 - np.cos(b) * L) for b in th]]); poly(p, F_, GREEN, 0, .42); p.line([a0, F_[1]], 5, GREEN); p.line([a0, F_[-1]], 5, GREEN); s = np.radians(13 * np.sin((t - a8 - 1.0) * 1.7) * soft(t, a8 + .9, a8 + 1.5)); arc(p, [a0, n(np.sin(s) * L * .96, .9 - np.cos(s) * L * .96)], RED, 16, 1, 54)
    else: arc(p, [a0, a1], RED, 16, soft(t, .9, 1.5), 1); arc(p, [a1, a1 + (a1 - a0) * .02], RED, 16, 1, 1) if k > .6 else None
    top_ = n(0, -l - .1, h); arc(p, [top_ + dirn * 16, top_ + dirn * 96], RED, 16, soft(t, 1.5, 2.0), 54); t > 1.9 and house(p, top_ + dirn * 158, 46 * soft(t, 1.9, 2.3)); fan > 0 and p.tick((900, 1610), 70, cl(t, a8 + 1.6, a8 + 2.0))
def lost(p, t, P):
    """at night, with one small torch: a choice, and a prayer that counts even if it was the wrong side"""
    a10 = S.u(10); day = soft(t, a10 + .1, a10 + 1.2); night = hexa('#2B2238') * GRAIN * (1 - .25 * np.clip(np.hypot((xx - 540) / 900, (yy - 1300) / 1000), 0, 1))[..., None]; p.C[:] = night * (1 - day) + p.C * day; ink = PAPER * (1 - day) + INK * day; sec = hexa('#D9B7CC') * (1 - day) + SAGE * day; dial(p, sec); v = View(180, 74, 520, (0, -.10, Z + .3), (516, 1300)); q = lambda e: v(np.array([[x, y, Z] for x, y in e]))[:, :2]; k = soft(t, .4, .9)
    fl = soft(t, .5, 1.0) * (1 - day); L_ = q([(-.435, -.50), *[(np.sin(b) * 1.0 - .33, -.36 - np.cos(b) * .74) for b in np.linspace(-.46, .46, 20)], (-.405, -.50)]); poly(p, L_, hexa('#F6DE9B'), 0, .55 * fl) if fl > 0 else None
    ch = soft(t, 2.0, 2.6)
    for i, a in enumerate((0, 90, 180, 270)):
        b = np.radians(a); u = np.array([np.sin(b), -np.cos(b)]); e = q([u * (.66 if i == 0 else .46), u * (1.02 if i == 0 else .74)]); on = i == 0; col = ink * (1 - ch) + (hexa('#7FBF63') * (1 - day) + GREEN * day) * ch if on else ink; arc(p, e, col, 14 + 8 * ch * on, 1, 50 + 14 * ch * on) if k > 0 else None
    A = dict(standing(P)); A['hands'] = {w: (*h[:3], 1) for w, h in A['hands'].items()}; pr_ = soft(t, 2.7, 3.6); F_ = folded(P); put(P, blend(A, F_, pr_)); rug = 1; carpet(p, v, Z, (-.38, .36), .30); p.press(k=v.k)
    p.box(v, np.array([-.42, -.40, Z + .02]), (.036, .20, .036), THING)  # the torch lies on the ground next to the mat
    person(P, p, v, outer=5.4, inner=3.5)
    if t > 2.6: e = q([(-.26, -.86)])[0]; p.tick(e, 58, cl(t, 2.6, 3.0))
    if day > .5: e = q([(-.88, 0)])[0]; house(p, e, 56 * soft(t, a10 + .9, a10 + 1.4))
    S.words(p, t, 236, n=5, src='whoever tried', ink=ink, col=sec)
yy, xx = np.mgrid[0:HT, 0:W].astype(f32)
def everywhere(p, t, P): dial(p); verse(p, S.L[11], t - .35, 400, 100, lead=2.05)
STEPS = S.steps([(0, row), (3, phone), (4, body), (5, world), (7, hall), (9, lost), (11, everywhere)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
def COVER(p): dial(p); return __import__('kit').COVER(p)
