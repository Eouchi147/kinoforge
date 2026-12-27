"""how-wash: the washing before prayer, on one long strip of paper with a water pipe running through every step. Second ink: water blue.
The surprise: a drawn detail circle, as in a workshop manual, that shows the dry spot large; and the pipe that carries the water to the next step."""
from kit import *
inks(second='#2B7A9E', paper='#F5EFE0'); MOVE = strip; TURN = .75; QUIET.append((WET, WET))
S = Script('how-wash', 12, hold={2: .3, 9: .3, 10: .2, 11: 1.2}); BODY = lambda: Body(sleeves=1, legs=1); BL = SAGE; PIPE = 1786; DEEP = hexa('#2F7FA3')
def arms(P, R=None, L=None, fR=None, fL=None, **kw):
    """standing, with the hands put somewhere: (wrist, where the fingers point, where the palm looks, which way the elbow goes)"""
    A = standing(P); A.update(kw)
    for q, h, f in (('R', R, fR), ('L', L, fL)):
        if h: A['hands'][q] = (np.array(h[0], float), h[3], palm(P, q, h[1], h[2]), 1)
        if f: A['fingers'][q] = f
    return A
def wet(P, m, field):
    """water on the skin wherever field (one number for every corner of the piece) is above 0"""
    m.field, m.alt = np.asarray(field, f32), WET
def dry(P):
    for m in (P.arms, P.shins): m.field = np.full(len(m.rest), -1, f32)
CH = ['upperarm01', 'lowerarm01', 'wrist', 'finger3-1', 'finger3-3']
def reach(P, sd):
    if not hasattr(P, 'chain'): P.chain = {q: along(P, P.arms, q, CH) for q in 'LR'}
    return P.chain[sd]
def pipe(p, t, dur, tap_at=None, end=False):
    """the pipe under every step; the water in it runs ahead to the next step"""
    x1 = 640 if end else W + 60; k = 1. if end else cl(t, -.2, max(dur - .5, .6)); A = [(-60, PIPE), (x1, PIPE)]; p.line(A, 78, INK); p.line(A, 66, WHITE); p.line([(-60, PIPE + 17), (x1, PIPE + 17)], 12, hexa('#D5DDD6'))
    if tap_at: B = [(1000, PIPE - 20), (1000, tap_at + 60)]; p.line(B, 62, INK); p.line(B, 50, WHITE); p.line(B, 24, BLUE)
    p.line([(-60, PIPE), (-60 + (x1 + 40) * k, PIPE)], 34, BLUE)
    for i in range(12):
        x = (i * 130 + t * 240) % 1560 - 120
        if x < (x1 + 40) * k - 110: p.line([(x, PIPE - 6), (x + 54, PIPE - 6)], 5, WHITE)
    for x in (24, x1 - 84 if not end else x1 - 12): poly(p, rrect(x - 20, PIPE - 54, x + 20, PIPE + 54, 8), SAGE, 5)
    if tap_at: poly(p, rrect(954, PIPE - 52, 1046, PIPE + 52, 12), SAGE, 5)
    return p
def tap(p, x, y, s=1., turn=0., wall=0):
    """a wall tap: its mouth is at x, y; the water comes up the pipe on the right"""
    c = np.vstack([bez((x, y - 14 * s), (x, y - 112 * s), (x + 110 * s, y - 112 * s)), [(1000, y - 112 * s)]])
    if wall: c = np.vstack([bez((x, y - 14 * s), (x, y - 112 * s), (x + wall * 80 * s, y - 112 * s)), [(540 + wall * 600, y - 112 * s)]])
    else: p.line([(1000, y - 112 * s), (1000, y + 40)], 62, INK); p.line([(1000, y - 112 * s), (1000, y + 60)], 50, WHITE)
    p.line(c, 76 * s, INK); p.line(c, 64 * s, WHITE); p.line(c + [0, 17 * s], 11 * s, hexa('#D5DDD6'))
    poly(p, rrect(x - 44 * s, y - 34 * s, x + 44 * s, y, 8), SAGE, 5); a = x + (190 * s if not wall else wall * 62 * s); b = y - 112 * s; p.line([(a, b - 30 * s), (a, b - 96 * s)], 26 * s, INK); w = 74 * s * (abs(np.cos(turn)) * .8 + .2); poly(p, rrect(a - w, b - 122 * s, a + w, b - 88 * s, 15 * s), SAGE, 5); return poly(p, rrect(a - 42 * s, b - 46 * s, a + 42 * s, b + 44 * s, 10), WHITE, 5)
BOX = (66, 668, 1014, 1672)
def footpose(P, sd='R', y=0., x=.105, yaw=0.):
    A = standing(P); A['feet'] = {q: (np.array([side(q) * x, y if q == sd else 0., P.j('foot.L')[2]]), (side(q) * .05, -1, .2), 0., side(q) * yaw) for q in 'LR'}; return A
def one(P, m, sd):
    """a piece of the body of one side only"""
    if not hasattr(P, 'half'): P.half = {}
    k = (id(m), sd)
    if k not in P.half: c = __import__('copy').copy(m); c.T = m.T[np.sign(m.rest[m.T[:, 0], 0]) == side(sd)]; P.half[k] = c
    h = P.half[k]; h.field, h.alt = m.field, m.alt; return h
def soak(P, sd, h=.155, front=9.):
    """water over a foot up to above the ankle bones; front: how far back from the toes it has come"""
    v = P.shins.rest; z = v[:, 2] - P.floor; return np.where(np.sign(v[:, 0]) == side(sd), np.minimum(h - z, front - (v[:, 1] + .20) - .8 * z), -1)
NAIL = lambda r: np.vstack([ring((0, -r * .25), r * .80, 180, 360, 24, r * .95), bez((r * .80, -r * .25), (r * .78, r * 1.0), (0, r * 1.02)), bez((0, r * 1.02), (-r * .78, r * 1.0), (-r * .80, -r * .25))])
def spot(p, t, P):
    """a dry spot on a wet foot of today, as small as a nail; then only the spot itself, large, with the water round it"""
    a1 = S.u(1); k_ = soft(t, a1 - .3, a1 + .5); S.words(p, t, 210, size=124, rows=2, src=None if t < a1 - .2 else 'fingernail')
    if k_ < 1:
        dry(P); put(P, footpose(P)); wet(P, P.shins, soak(P, 'R')); v = View(-14, 60, 2650, (-.105, -.075, FLOOR), (560, 1330)); w = P.shins.rest; s = np.argmin(np.linalg.norm(w - [-.142, -.094, P.floor + .031], axis=1)); q = v(P.shape(P.shins)[s][None])[0, :2]
        def draw(p): person(P, p, v, one(P, P.shins, 'R'), one(P, P.meshes[2], 'R'), outer=6, inner=3.8, feet='R', hands=''); poly(p, q + NAIL(21) @ rot(Zz, 16)[:2, :2], SKIN, 4.5)
        boxed(p, BOX, draw); g = soft(t, .15, .8); p.line(ring(q, 44, -100, 262), 9, RED, g); e = soft(t, .9, 1.35)
        if e > 0: y = 1500 - 60 * (1 - e); p.text('=', (775, 1506), 120, RED, 900, anchor='mm', alpha=e); poly(p, np.array([884, y]) + NAIL(62), hexa('#F7DDB4'), 6, e); p.line(np.array([884, y]) + ring((0, 58), 40, 205, 335, 20, 24), 4, alpha=e)
    if k_ > 0:
        keep = p.C.copy()
        def large(p):
            poly(p, [(0, 600), (W, 600), (W, HT), (0, HT)], hexa('#8FC3DA'), 0); [p.line(ring((516, 1262), r + 9 * np.sin(t * 1.4 + r), 0, 360, 80, (r + 9 * np.sin(t * 1.4 + r)) * .82), 5, hexa('#5D9FBE'), alpha=.75) for r in (300, 400, 510, 640)]; o = np.array((516., 1236.)); poly(p, o + NAIL(196) + [9, 13], hexa('#5D9FBE'), 0, .8); poly(p, o + NAIL(196), hexa('#F7DDB4'), 8); p.line(o + ring((0, 184), 128, 208, 332, 24, 78), 8)
        boxed(p, BOX, large); p.C = (keep * (1 - k_) + p.C * k_).astype(f32)
    if t > S.u(2) - .2: arc(p, ring((850, 850), 88, -210, 100, 60), RED, 15, soft(t, S.u(2) - .1, S.u(2) + 1.1), 48)
    pipe(p, t, S.L[3].t0)
def HANDS(P, f, k): return arms(P, *[((s * (.05 + .014 * k), -.46, .20 - .03 * k), (-s * .04, -1, .10 + .42 * k), f(s), (s * .34, .6, -2.2)) for s in (-1, 1)], (13. - 9 * k, 1.), (13. - 9 * k, 1.))
def turnover(P, k):
    """palms up (0) to the backs up (1), the thumbs passing over the top, as a wrist really turns"""
    a = np.radians(180 * k); return HANDS(P, lambda s: (-s * np.sin(a), 0, np.cos(a)), k)
def sleeve(P):
    if not hasattr(P, 'cuffs'): m = P.meshes[1]; c = __import__('copy').copy(m); c.T = m.T[np.abs(m.rest[m.T[:, 0], 0]) > .20]; P.cuffs = c
    return P.cuffs
def hands(p, t, P):
    S.words(p, t, 232, n=1, src='in the name'); d = S.L[4].t0 - S.L[3].t0; dry(P); k = soft(t, d * .46, d * .74); put(P, turnover(P, k)); r = {q: reach(P, q) for q in 'LR'}; far = .80 - (.80 - .505) * soft(t, .35, 1.3); f = np.maximum(*[np.where(r[q][1], r[q][0] - far, -1) for q in 'LR']); wet(P, P.arms, f); v = View(180, 52, 2800, (0, -.555, .20), (500, 1230))
    person(P, p, v, P.arms, sleeve(P), outer=6.4, inner=4, feet=''); p.C[1748:] = SHEET[1748:]; tap(p, 500, 905, 1.0); fall = cl(t, .1, .4); stream(p, (500, 907), (500, 1250), 58, t, fall); fall >= 1 and splash(p, (500, 1246), t, 90, 9)
    for i in range(3): on = t > .7 + i * (d - 1.2) / 3; y = 760 + i * 104; p.disc((130, y), 44, INK); p.disc((130, y), 38, DEEP if on else PAPER, str(i + 1), PAPER if on else INK, 52)
    pipe(p, t, d, 855)
def rinse(p, t, P):
    S.words(p, t, 250, n=2, src='in order'); d = S.L[5].t0 - S.L[4].t0; dry(P); r = {q: reach(P, q) for q in 'LR'}; a = soft(t, .0, .55); b = soft(t, d * .42, d * .42 + .45)
    for half in (0, 1):  # two small drawings side by side: the right hand brings the water, the left hand clears the nose
        if half == 0: q = (-.10, -.235 - .03 * (1 - a), .688 - .10 * (1 - a)); A = arms(P, (q, (1, .10, .10), (0, .30, .95), (-.9, -.2, -1)), None, ((14, 26, 28, 30, 32), -2.), neck=6., nod=2.); fr = 'R'
        else: q = (.040, -.262 - .05 * (1 - b), .640 - .14 * (1 - b)); A = arms(P, None, (q, (-.22, .16, 1), (-.10, 1, -.16), (.9, -.1, -1)), None, ((22, 30, 70, 78, 80), 0.), neck=10., nod=8.); fr = 'L'
        put(P, A); v = View((-38, 38)[half], 5, 1420, (0, -.10, .70), ((262, 1150), (818, 1150))[half])
        def draw(p): person(P, p, v, outer=4.8, inner=3.1, hands=fr)
        boxed(p, ((66, 668, 526, 1672), (554, 668, 1014, 1672))[half], draw); mo = v(np.array([[0, -.165, .738], [0, -.19, .79]]))[:, :2]
        if half == 0: arc(p, bez((478, 1420), (512, 1270), mo[0] + (62, 28)), DEEP, 13, soft(t, .35, .9), 42)
        elif b > .3: arc(p, bez(mo[1] + (-34, 20), mo[1] + (-120, 60), (600, 1370)), RED, 13, soft(t, d * .42 + .35, d * .42 + .95), 42)
        p.disc(((116, 712), (604, 712))[half], 34, DEEP, 'ab'[half], PAPER, 44)
    pipe(p, t, d)
def facefield(P):
    v = P.meshes[0].rest; y, z = v[:, 1], v[:, 2]; line = -P.meshes[0].field; x = np.abs(v[:, 0]); f = np.minimum(np.minimum(line - .004, np.where(np.abs(v[:, 0]) < .048, .0, -.056) - y), z - np.interp(y, [-.16, -.12, -.06], [.690, .696, .730])); return np.where((x < .042) & (z > .715) & (z < .80) & (y < -.04), .01, f)  # no dry line where the lips are
def face(p, t, P):
    S.words(p, t, 250, n=3, src='5:6'); dry(P); d = S.L[6].t0 - S.L[5].t0; put(P, standing(P)); h = P.meshes[0]; v = View(0, 4, 2750, (0, -.10, .80), (520, 1120)); F = facefield(P); y = P.shape(h); k = soft(t, .8, 1.9); g = np.minimum(F, h.rest[:, 2] - (.90 - .23 * k) + .004 * np.sin(h.rest[:, 0] * 150 + t * 9)); n = normals(y, h.Q); n = n * np.where(n @ v.f > .15, -1, 1)[:, None]; o = contour(v, y, h.T, F, 21)
    def draw(p):
        p.person(P, v); k > 0 and p.mesh(v, y - v.f * .0015, h.T, WET, (-g).astype(f32), 255, n, np.full(len(y), .45)); p.press(6.4, 4, k=v.k); p.line(o, 9, RED, soft(t, .05, 1.0), dash=(22, 15))
    boxed(p, BOX, draw)
    if t > 1.6: x0, x1 = o[:, 0].min(), o[:, 0].max(); dimension(p, (x0, 1560), (x1, 1560), None, RED, 8, k=soft(t, 1.7, 2.1)); [p.line([(x, 1180), (x, 1530)], 5, RED, soft(t, 1.6, 2.0), dash=(12, 12)) for x in (x0, x1)]
    pipe(p, t, d)
def elbows(p, t, P):
    S.words(p, t, 250, n=4, src='5:6'); d = S.L[7].t0 - S.L[6].t0; dry(P); r = {q: reach(P, q) for q in 'LR'}; h = d * .50; u = {'R': soft(t, -.4, .35), 'L': soft(t, h - .35, h + .30)}; A = standing(P); dn = A['hands']
    for q in 'LR': s = side(q); up = (np.array([s * .315, -.24, .50]), (s * .6, .3, -1), palm(P, q, (s * .02, -.03, 1), (-s * .75, -.66, 0)), 1); lo = (*dn[q][:3], 1); half = (np.array([s * .27, -.31, .22]), (s * .5, .5, -1), palm(P, q, (0, -1, .25), (-s, -.1, 0)), 1); A['hands'][q] = flow([(0, lo), (.5, half), (1, up)], u[q]); A['fingers'][q] = (8., 2.)
    put(P, A); w = {'R': soft(t, .4, 1.7), 'L': soft(t, h + .35, h + 1.5)}; f = np.maximum(*[np.where(r[q][1], r[q][0] - (.80 - (.80 - .195) * w[q]), -1) for q in 'LR']); wet(P, P.arms, f); v = View(0, 4, 1180, (0, 0, .42), (520, 1400)); person(P, p, v, outer=5.6, inner=3.5)
    for q, o, sg in (('R', .4, -1), ('L', h + .3, 1)):
        fi = v(np.array([P.joint(f'finger3-3.{q}')]))[0]; el = v(np.array([P.joint(f'lowerarm01.{q}')]))[0]
        ty = 930; k = soft(t, o - .55, o - .15); tap(p, fi[0] + (1 - k) * sg * 320, ty, .72, wall=sg) if k > 0 else None
        if o < t < o + 1.9: stream(p, (fi[0], ty + 2), (fi[0], fi[1] - 14), 36, t, cl(t, o, o + .2)); splash(p, (fi[0], fi[1] - 14), t, 40, 6)
        if t > o: arc(p, [(el[0] + sg * 74, fi[1] + 40), (el[0] + sg * 74, el[1] + 20)], DEEP, 13, soft(t, o, o + 1.2), 42)
        if t > o + 1.3: p.tick((el[0] + sg * 14, el[1] + 118), 46, cl(t, o + 1.3, o + 1.6))
        if t > o - .3: p.disc((el[0] - sg * 78, el[1] + 118), 36, DEEP, '1' if q == 'R' else '2', PAPER, 48)
    pipe(p, t, d)
def _m(P):
    if not hasattr(P, 'marks'): P.marks = Marks(P)
def over(P, f, lift=0.):
    """both wet hands on the head; f: 38 at the front hairline, 90 on top, 158 at the neck"""
    f = np.radians(f); c = np.array([0, -.062 - np.cos(f) * (.112 + lift), .838 + np.sin(f) * (.098 + lift)]); n = np.array([0, -np.cos(f), np.sin(f)]); return arms(P, *[(c + np.array([s * .135, 0, 0]) - n * .012, (-s, 0, .18), -n, (s, -.35, -.5)) for s in (-1, 1)], (13., 0.), (13., 0.))
def ears(P, w=0.): return arms(P, *[((s * .137, -.112 + .006 * np.sin(w), .712 + .006 * np.cos(w)), (-s * .30, .42, .85), (-s, .1, .2), (s, -.2, -.9)) for s in (-1, 1)], ((10, 22, 78, 84, 86), 0.), ((10, 22, 78, 84, 86), 0.))
def wipe(p, t, P):
    _m(P); S.words(p, t, 250, n=5, src='three times each'); d = S.L[8].t0 - S.L[7].t0; dry(P); r = {q: reach(P, q) for q in 'LR'}; T = [0, .3, .3 + (d - 1.5) * .42, d - 1.35, d - .95]; g = [38, 38, 156, 40, 40]; f = float(np.interp(t, T, g)); q = 0 if t < T[1] else 1 if t < T[2] else 2; e0, e1 = T[q], T[q + 1]; f = g[q] + (g[q + 1] - g[q]) * soft(t, e0, e1); k = soft(t, d - 1.35, d - .85); a = over(P, f); b = ears(P, t * 7); put(P, blend(a, b, k) if k < 1 else b)
    v = View(74, 6, 2050, (0, -.07, .76), (560, 1210)); p.person(P, v); h = P.meshes[0]; y = P.shape(h); ang = np.degrees(np.arctan2(h.rest[:, 2] - .838, -(h.rest[:, 1] + .062))); ang = np.where(ang < -90, ang + 360, ang); far = max(f, 0) if t < T[2] else 156; F = np.minimum(np.minimum(h.field, .062 - np.abs(h.rest[:, 0])), (far - 6 - ang) * .001); F = np.minimum(F, (ang - 34) * .0012); n = normals(y, h.Q); p.mesh(v, y - v.f * .0012, h.T, WET, (-F).astype(f32), 255, n, np.full(len(y), .30)); mk = P.marks.see(P, p, v, feet=''); p.press(6., 3.8, k=v.k); mk(); p.C[1720:] = SHEET[1720:]
    c = np.array([v(np.array([[0, -.062, .838]]))[0][:2]])[0]; R = 330; a0 = bez((250, 960), (470, 640), (770, 830)); a1 = bez((800, 900), (520, 720), (300, 1010))
    if t < d - 1.2: arc(p, a0, DEEP, 13, soft(t, T[1], T[2]), 44); t > T[2] - .1 and arc(p, a0[::-1] + [0, -62], RED, 13, soft(t, T[2], T[3]), 44)
    pipe(p, t, d)
def little(P, t):
    """the left hand over the right foot, its little finger down between two toes"""
    toe = (P.j('toe4-2.R') + P.j('toe5-2.R')) / 2; dip = .008 * np.sin(t * 5); A = standing(P); A['root'] = np.array([-.23, .12, -.42]); A['pitch'] = 62.; u = unit([.02, -.50, -.9]); f = unit([-.30, 1, -.10]); R = palm(P, 'L', u, f); w = P.j('wrist.L'); tip = np.array([toe[0] + .001, toe[1] - .034, P.floor + .013 + dip])
    A['hands']['L'] = (np.array([0., 0, 0]), (.8, .5, .5), R, 1); A['fingers']['L'] = ((34, 74, 78, 70, 4), 0.)
    for _ in range(3): put(P, A); A['hands']['L'] = (A['hands']['L'][0] + tip - P.p[P.i['finger5-3.L']] - P.R[P.i['finger5-3.L']] @ (P.tail[P.i['finger5-3.L']] - P.j('finger5-3.L')), *A['hands']['L'][1:])
    return A
def feet(p, t, P):
    _m(P); S.words(p, t, 250, n=6, src='between the fingers'); d = S.L[9].t0 - S.L[8].t0; h = d * .40; dry(P); put(P, footpose(P, yaw=6.)); f = np.maximum(soak(P, 'R', .155, .46 * soft(t, .1, 1.2)), soak(P, 'L', .155, .46 * soft(t, h, h + 1.1))); wet(P, P.shins, f); v = View(-10, 34, 1900, (0, -.09, FLOOR + .06), (540, 1330)); an = [v(P.shape(P.shins)[np.argmin(np.linalg.norm(P.shins.rest - [side(q) * .147, .0, P.floor + .075], axis=1))][None])[0] for q in 'RL']
    def draw(p):
        person(P, p, v, P.shins, P.meshes[2], outer=6, inner=3.8, hands=''); yl = v(np.array([[0, 0, FLOOR + .155]]))[0][1]
        for i, (q, o) in enumerate((('R', .1), ('L', h))):
            x = an[i][0]; sg = (-1, 1)[i]; top = v(np.array([[side(q) * .121, -.085, FLOOR + .075]]))[0]
            if o < t < o + 1.3: stream(p, (top[0], 700), top[:2] - [0, 10], 44, t, cl(t, o, o + .25)); splash(p, top[:2], t, 60, 7)
            if t > o + .9: p.line([(x - 150 if sg > 0 else x - 60, yl), (x + 60 if sg > 0 else x + 150, yl)], 8, RED, soft(t, o + .9, o + 1.3), dash=(20, 14))
    boxed(p, BOX, draw)
    for i, o in ((0, .1), (1, h)):
        if t > o: p.disc((an[i][0] + (-1, 1)[i] * 74, 1560), 38, DEEP, str(i + 1), PAPER, 50)
    g = soft(t, h + 1.2, h + 1.7)
    if g > 0:
        P2 = Panel(); vv = View(-30, 24, 4300, (-.128, -.150, FLOOR + .040), (540, 960)); put(P, footpose(P, yaw=6.)); wet(P, P.shins, soak(P, 'R', .155)); P.only(P2, vv, one(P, P.shins, 'R')); A = little(P, t); put(P, A); dry(P); P.only(P2, vv, one(P, P.arms, 'L')); mk = P.marks.see(P, P2, vv, feet=''); P2.press(7, 4.6, k=vv.k); mk(); keep = p.C; p.C = P2.C; im = P2.C.copy(); p.C = keep; c, R = (547, 1440), 166; q = v(np.array([[-.131, -.15, FLOOR + .02]]))[0, :2]
        def inside(P3, c3, k): n = int(2 * 166 * k) + 2; P3.C[:n, :n] = cv2.resize(im[960 - 330:960 + 330, 540 - 330:540 + 330], (n, n), interpolation=cv2.INTER_AREA)
        detail(p, q, 40, c, R, 3., g, DEEP, extra=inside); p.line(ring(q, 40), 8, DEEP)
    pipe(p, t, d)
def heels(p, t, P):
    S.words(p, t, 250, src='dry heels'); d = S.L[10].t0 - S.L[9].t0; dry(P); put(P, footpose(P)); a = S.u(9) + 1.7; w = soft(t, a + .2, a + 1.5); m = P.shins.rest; z = m[:, 2] - P.floor; c = np.hypot(m[:, 0] + .105, (z - .035) * 1.0) - .034; base = soak(P, 'R'); f = np.where((m[:, 1] > .015) & (z < .2), np.minimum(base, np.maximum(c, (w * .22 - (.16 - z)) if w > 0 else -1)), base); wet(P, P.shins, f); v = View(196, 14, 3300, (-.105, .05, FLOOR + .10), (470, 1300)); q = v(np.array([[-.105, .06, FLOOR + .036]]))[0, :2]
    def draw(p): P.only(p, v, one(P, P.shins, 'R'), one(P, P.meshes[2], 'R')); p.press(6.6, 4.2, k=v.k)
    boxed(p, BOX, draw); 
    if t > a - .2: tap(p, 388, 900, .9, wall=-1); stream(p, (388, 902), (396, 1400), 46, t, cl(t, a, a + .3)); t > a + .3 and splash(p, (396, 1396), t, 60, 8)
    if w < 1: p.line(ring(q, 150, -100, 262), 13, RED, soft(t, .2, .9), alpha=1 - w)
    if w > .7: p.tick((880, 1200), 80, cl(w, .75, 1))
    pipe(p, t, d)
def cups(p, t, P):
    S.words(p, t, 250, src='only once' if t < S.u(10) + 2.6 else 'three times each'); d = S.L[11].t0 - S.L[10].t0; y = 1500; X = [150 + i * 236 for i in range(4)]; Y = 800; pipe(p, t, d)
    for w, c in ((62, INK), (50, WHITE)): p.line([(1040, PIPE - 20), (1040, Y), (-60, Y)], w, c)
    p.line([(1040, PIPE), (1040, Y), (-60, Y)], 24, BLUE); poly(p, rrect(994, PIPE - 52, 1086, PIPE + 52, 12), SAGE, 5); p.line([(40, y + 30), (980, y + 30)], 12)
    for i, x in enumerate(X):
        o = (.1, d * .46, d * .56, 99)[i]; k = soft(t, o + .1, o + .8); on = o < t < o + .85; poly(p, [(x - 34, Y + 24), (x + 34, Y + 24), (x + 24, Y + 104), (x - 24, Y + 104)], SAGE, 5); poly(p, rrect(x - 50, Y - 72, x + 50, Y - 44, 13), SAGE, 5); p.line([(x, Y - 44), (x, Y - 28)], 20)
        if i < 3:
            cup(p, x, y, 1.12, 0); on and stream(p, (x, Y + 106), (x, y - 190 * k - 14), 30, t, cl(t, o, o + .16)); cup(p, x, y, 1.12, .86 * k); p.disc((x, y + 104), 46, INK); p.disc((x, y + 104), 40, DEEP if k > .6 else PAPER, str(i + 1), PAPER if k > .6 else INK, 54)
            if i == 0: p.tick((x, y - 330), 54, cl(t, 1., 1.35))
    e = soft(t, d * .72, d * .72 + .4); x = X[3]
    if e > 0: cup(p, x, y - 60 * (1 - e), 1.12, 0, a=e); p.disc((x, y + 104), 40, hexa('#D9CFB4'), '4', INK, 54); p.cross((x, y - 120), 124, cl(t, d * .72 + .4, d * .72 + .8))
STAIN = np.clip((_n if False else __import__('kit')._n) * .9 - .35, 0, 1)[..., None] ** .7 * .22 + (GRAIN < .985) * .05
def last(p, t, P):
    a = 2.5; land = a + .55; g = float(np.clip((t - land) / 1.5, 0, 1)) ** .7 * 2100; yy, xx = np.mgrid[0:HT, 0:W].astype(f32); hit = (430, 1610); m = np.clip((np.hypot(xx - hit[0], (yy - hit[1]) * 1.0) - g) / 46, 0, 1)[..., None] if t > land else 1.; p.C = p.C * (1 - STAIN * m) + hexa('#6A6A55') * STAIN * m
    S.words(p, t, 250, src='last drop'); dry(P); A = arms(P, ((-.545 + .02, -.34, .30), (.38, -.12, -1), (-.8, .25, -.4), (-1, .5, -.2)), None, ((14, 12, 14, 18, 22), 0.)); A['root'] = A['root'] + np.array([-.66, 0, 0]); put(P, A); f = np.where(reach(P, 'R')[1], reach(P, 'R')[0] - .20, -1); wet(P, P.arms, f); v = View(180, 4, 1900, (-.47, -.34, .20), (500, 1140)); person(P, p, v, one(P, P.arms, 'R'), one(P, sleeve(P), 'R'), outer=6.4, inner=4, hands='R', feet=''); y = P.shape(P.arms); q = v(y); q = q[reach(P, 'R')[1]]; tip = q[np.argmax(q[:, 1])]; hx = tip[0]
    k = soft(t, .2, a); r = 14 + 24 * k
    if t < a: drop(p, (hx, tip[1] + r * .72), r)
    elif t < land: u = (t - a) / (land - a); drop(p, (hx + (hit[0] - hx) * u, tip[1] + 28 + (hit[1] - tip[1] - 28) * u * u), 38)
    else:
        for i in range(3):
            u = cl(t, land + i * .22, land + i * .22 + 1.1)
            if 0 < u < 1: p.line(ring(hit, 40 + 330 * u, 0, 360, 60, (40 + 330 * u) * .26), 7 * (1 - u) + 1, DEEP, alpha=1 - u)
    pipe(p, t, 4, end=False)
STEPS = S.steps([(0, spot), (3, hands), (4, rinse), (5, face), (6, elbows), (7, wipe), (8, feet), (9, heels), (10, cups), (11, last)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
