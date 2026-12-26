"""how-visit: a mosque cut open like a doll's house. The camera draws back from one room until the whole house is seen, and goes into the next.
Second ink: cobalt. The surprise: under the floor of today lies the old floor of sand, where the story begins; and at the end the door is seen from inside."""
from more import *
inks(second='#2F5FA8', paper='#F6EFE0', mat='#3F6FB4', matline='#1E3D73'); TURN = 1.25; S = Script('how-visit', 13, hold={0: .3, 1: .5, 3: 1.6, 4: .7, 5: 1.1, 7: .5, 8: 1.4, 9: 1.3, 10: 1.3, 12: 1.8}); BODY = Body; Z = FLOOR; FILL[PANTS], DOT[PANTS] = hexa('#5D6475'), hexa('#31374A')
YOU, YOUD = hexa('#F2B53C'), hexa('#B5731A'); SOIL, SOILD = hexa('#E2C891'), hexa('#B08F52'); WALL, WALLD = hexa('#EFE2C3'), hexa('#C3AA78'); RUG, RUGL = hexa('#3F6FB4'), hexa('#E9B04A'); SOCK, SOCKD = hexa('#F4F1E6'), hexa('#A9A490')
ROOMS = [(560, 1700, 300), (178, 1372, 220), (300, 1392, 190), (640, 1330, 290), (742, 1330, 260), (470, 1350, 230), (196, 1360, 240)]
def section(p):
    """the whole house, cut through the middle"""
    wash_sky(p, 0, 1480, hexa('#CFE1E6'), hexa('#F7EBCF')); poly(p, [(-10, 1480), (W + 10, 1480), (W + 10, HT + 10), (-10, HT + 10)], hexa('#C9A66A'), 0); [p.line([(x, y), (x + 34, y + 6)], 4, hexa('#9E7B41')) for x, y in np.random.default_rng(3).uniform((0, 1510), (1050, 1900), (60, 2))]
    poly(p, [(330, 1590), (830, 1590), (830, 1800), (330, 1800)], SOIL, 6); p.line([(330, 1590), (830, 1590)], 3, dash=(12, 9)); poly(p, ring((560, 1730), 60, 0, 360, 40, 20), hexa('#A98448'), 3); poly(p, [(700, 1680), (770, 1680), (760, 1760), (710, 1760)], WOOD, 5)
    x0, x1, yf, yt = 230, 1010, 1480, 1010; q = ARCH_(470, 900, 700, yt + 10, 210); poly(p, q, hexa('#4E7FC4'), 7); q = ARCH_(500, 870, 742, yt + 20, 190); poly(p, q, hexa('#F6E7BF'), 5); p.line([(685, 690), (685, 640)], 8); p.disc((685, 634), 12, INK); p.disc((685, 634), 8, GOLD)
    poly(p, [(x0, yt), (x1, yt), (x1, yf), (x0, yf)], INK, 0); poly(p, [(x0 + 24, yt + 24), (x1 - 24, yt + 24), (x1 - 24, yf - 6), (x0 + 24, yf - 6)], hexa('#FBF1D6'), 5); poly(p, [(505, yt - 20), (865, yt - 20), (865, yt + 40), (505, yt + 40)], hexa('#F6E7BF'), 0)
    for x in (430, 560, 810, 930): poly(p, [(x - 12, 1110), (x + 12, 1110), (x + 14, yf - 8), (x - 14, yf - 8)], hexa('#D8C390'), 4); poly(p, [(x - 24, 1096), (x + 24, 1096), (x + 14, 1122), (x - 14, 1122)], hexa('#D8C390'), 4)
    for a, b in ((430, 560), (810, 930)): poly(p, ARCH_(a + 34, b - 34, 1160, 1290, 60), hexa('#BFDCE6'), 4.5)
    p.line([(685, 760), (685, 1130)], 3); [p.line([(685 + s * 70, 1150), (685, 1120)], 3) for s in (-1, 1)]; p.line([(610, 1152), (760, 1152)], 9); [p.disc((x, 1168), 11, GOLD) for x in (616, 662, 708, 754)]; poly(p, [(x0 + 24, yf - 22), (x1 - 24, yf - 22), (x1 - 24, yf - 6), (x0 + 24, yf - 6)], RUG, 4)
    poly(p, [(x0 - 4, 1240), (x0 + 30, 1240), (x0 + 30, yf - 6), (x0 - 4, yf - 6)], hexa('#FBF1D6'), 0); poly(p, [(x0 + 30, 1240), (x0 + 74, 1262), (x0 + 74, yf + 4), (x0 + 30, yf - 8)], hexa('#A0672F'), 5); poly(p, [(120, 1380), (214, 1380), (214, yf), (120, yf)], WOOD, 5); [p.line([(120, y), (214, y)], 4) for y in (1414, 1446)]; [p.disc((x, y - 9), 7, c) for y in (1412, 1444, 1476) for x, c in ((138, SAGE), (156, SAGE), (180, RED), (198, RED))]
    poly(p, [(x1 - 90, 1300), (x1 - 24, 1300), (x1 - 24, yf - 22), (x1 - 90, yf - 22)], hexa('#D9A441'), 4); poly(p, [(40, 1480), (40, 820), (68, 760), (96, 820), (96, 1480)], hexa('#EFE2C3'), 6); p.line([(28, 900), (108, 900)], 10); poly(p, ARCH_(54, 82, 930, 1010, 30), hexa('#4E7FC4'), 4)
    for x, h, c in ((620, 118, YOU), (740, 118, WHITE), (480, 84, hexa('#C9D2DE')), (520, 84, hexa('#D9C3B0'))): poly(p, [(x - 15, yf - 24), (x - 17, yf - 24 - h * .72), (x, yf - 24 - h * .80), (x + 17, yf - 24 - h * .72), (x + 15, yf - 24)], c, 4); p.disc((x, yf - 24 - h * .92), 13, INK); p.disc((x, yf - 24 - h * .92), 9, hexa('#E8B98A'))
    p.line([(-10, 1480), (W + 10, 1480)], 8)
ARCH_ = lambda x0, x1, y0, y1, h: np.vstack([[(x0, y1)], bez((x0, y0 + h), (x0 + (x1 - x0) * .02, y0 + h * .30), ((x0 + x1) / 2, y0)), bez(((x0 + x1) / 2, y0), (x1 - (x1 - x0) * .02, y0 + h * .30), (x1, y0 + h)), [(x1, y1)]])
_sec = {}
def rooms(a, b, x, n=0):
    """back out of one room until the whole house is there, and on into the next, without a stop"""
    if x < 1e-4: return a
    if x > 1 - 1e-4: return b
    if 's' not in _sec: q = Panel(); section(q); _sec['s'] = q.C
    A = np.array(ROOMS[max(min(n - 1, 6), 0)], float); B = np.array(ROOMS[min(n, 6)], float)
    if n == 0: A = np.array((540, 960, 1000.))
    s = np.sin(np.pi * x) ** .85; e = float(ease(x)); w = float(np.exp(np.log(A[2] * (1 - e) + B[2] * e) * (1 - s) + np.log(1080.) * s)); c = (A[:2] * (1 - e) + B[:2] * e) * (1 - s) + np.array([540., 960.]) * s; h = w * HT / W; c = np.array([np.clip(c[0], w / 2, W - w / 2), np.clip(c[1], h / 2, HT - h / 2)]); k = W / w; M_ = np.float32([[k, 0, W / 2 - c[0] * k], [0, k, HT / 2 - c[1] * k]]); out = cv2.warpAffine(_sec['s'], M_, (W, HT), flags=cv2.INTER_LINEAR if k > 1.02 else cv2.INTER_AREA)
    for im, R, al in ((a, A, 1 - cl(x, .02, .34)), (b, B, cl(x, .66, .98))):
        if al <= .01: continue
        r = R.copy(); r[:2] = np.clip(r[0], r[2] / 2, W - r[2] / 2), np.clip(r[1], r[2] * 8 / 9, HT - r[2] * 8 / 9); z = r[2] / W * k; o = np.array([(r[0] - c[0]) * k + W / 2, (r[1] - c[1]) * k + HT / 2]); Q = np.float32([[z, 0, o[0] - W / 2 * z], [0, z, o[1] - HT / 2 * z]]); i_ = cv2.warpAffine(im.astype(f32), Q, (W, HT), flags=cv2.INTER_AREA); m = cv2.warpAffine(np.ones((HT, W), f32), Q, (W, HT))[..., None] * float(ease(al)); out = out * (1 - m) + i_ * m
    return out.astype(f32)
MOVE = rooms
VS = View(0, 42, 330, (0, 0, Z), (516, 1330))
def bucket(p, x, y, a, s=1., water=1.):
    """a wooden bucket from the side, standing (a 0) or lying on its side, its mouth to the left (a -100)"""
    T = lambda q: turned(np.asarray(q, float) * s, a, (x, y)); b = [(-92, 0), (-120, -230), (120, -230), (92, 0)]; shaded(p, T(b), WOOD, WOODD, light=(-.6, -.6), depth=230 * s, line=7); [p.line(T([(-92 - 28 * f + 6 * i, -230 * f), (92 + 28 * f - 6 * i, -230 * f)]), 16 * s, INK) or p.line(T([(-92 - 28 * f, -230 * f), (92 + 28 * f, -230 * f)]), 9 * s, LIGHTGREY) for i, f in enumerate((.20, .72))]; [p.line(T([(u * .77, 0), (u, -230)]), 3.4) for u in (-62, -22, 22, 62)]; poly(p, T(ring((0, -230), 120, 0, 360, 60, 30)), hexa('#7A4A22'), 7); water > .05 and poly(p, T(ring((0, -226), 104, 0, 360, 60, 23)), BLUE, 4); h = bez((-116, -234), (0, -420), (116, -234)) if abs(a) < 45 else bez((-116, -234), (0, -330), (116, -234)); p.line(T(h), 17 * s, INK); p.line(T(h), 9 * s, hexa('#D9BE86')); return p
def patch(r, seed=2, n=80): a = np.linspace(0, 2 * np.pi, n, endpoint=False); g = np.random.default_rng(seed).uniform(-1, 1, 6); return np.stack([np.cos(a), np.sin(a)], 1) * (r * (1 + .10 * np.sin(a * 2 + g[0]) + .07 * np.sin(a * 3 + g[1] * 3) + .04 * np.sin(a * 5 + g[2] * 3)))[:, None]
def sandfloor(p): poly(p, rrect(48, 700, 984, 1840, 26), SOIL, 0); rg = np.random.default_rng(5); [p.line(bez((x, y), (x + 34, y - 8), (x + 74, y), n=8), 3.4, SOILD) for x, y in rg.uniform((70, 730), (890, 1810), (30, 2))]; [p.disc((x, y), r, SOILD) for x, y, r in rg.uniform((60, 712, 2), (970, 1830, 4.4), (90, 3))]
def openbook(p, x, y, s, a=1.):
    """a book on its folding stand; its pages carry only lines"""
    T = lambda q: np.asarray(q, float) * s + [x, y]
    for sg in (-1, 1): poly(p, T([(sg * 74, 0), (sg * 96, 0), (-sg * 40, -104), (-sg * 60, -96)]), WOOD, 5, a)
    for sg in (-1, 1): q = np.vstack([bez((0, -70), (sg * 40, -112), (sg * 104, -106), n=12), bez((sg * 104, -168), (sg * 40, -176), (0, -132), n=12)]); poly(p, T(q), WHITE, 5, a); [p.line(T(bez((sg * 12, -122 + i * 15), (sg * 44, -156 + i * 15), (sg * 92, -150 + i * 15), n=10)), 3, SAGE, alpha=a * .7) for i in range(3)]
    return p
def bucketstory(p, t, P):
    """a dark patch on a floor of sand; feet that run up and all stop short; a bucket, and it is over"""
    a1, a2, a3, a4 = (S.u(i) for i in (1, 2, 3, 4)); fr = rrect(48, 700, 984, 1840, 26); v = VS; C0 = np.array([-.05, .05]); wet = soft(t, a3 + 1.5, a3 + 2.7); dry = soft(t, a3 + 3.0, a4 + 1.6)
    def draw(p):
        sandfloor(p); fresh = .75 + .25 * soft(t, 0, .8); poly(p, on(v, patch(.52 * fresh) + C0), hexa('#A67A35'), 0, .92 * (1 - wet)); wet < 1 and p.line(on(v, np.vstack([patch(.52 * fresh), patch(.52 * fresh)[:1]]) + C0), 5, hexa('#7A5420'), alpha=1 - wet); wet < 1 and p.line(on(v, patch(.30)[8:30] + C0), 6, hexa('#C99C52'), alpha=.9 * (1 - wet))
        if wet > 0: w = patch(.30 + .72 * wet, 4) * [1.15, 1.] + C0 + np.array([.55 * (1 - wet), 0]); poly(p, on(v, w), mix(BLUE, SOIL, dry), 0, 1 - .85 * dry); dry < .9 and [p.line(on(v, np.vstack([patch(r, 4), patch(r, 4)[:1]]) * [1.15, 1.] + C0), 4, WHITE, alpha=(1 - dry) * .8) for r in ((.30 + ((t * .3 + i * .33) % 1) * .6) * wet for i in range(3))]
        k = cl(t, a1 + .1, a1 + 1.7)
        for j, (deg, L) in enumerate(((18, 4), (62, 4), (118, 4), (156, 4), (205, 4), (238, 5), (292, 5), (334, 4))):
            th = np.radians(deg); d = np.array([np.cos(th), np.sin(th)]); n = np.array([-d[1], d[0]]); n_ = L
            for i in range(n_): r = .86 + (n_ - 1 - i) * .30 if i < n_ - 1 else .86; sd = 1 if i % 2 else -1; at = C0 + d * [1.12, 1.] * r + n * .085 * sd; al = cl(k * (n_ + 1.4) - j * .06, i, i + .5); al > 0 and prints(p, v, [(at[0], at[1], np.degrees(np.arctan2(-d[0], d[1])), sd)], hexa('#8A6430'), al * (1 - .55 * dry), .25)
            al = cl(k * (n_ + 1.4) - j * .06, n_ - .6, n_); at = C0 + d * [1.12, 1.] * .86 - n * .085 * (1 if (n_ - 1) % 2 else -1); al > 0 and prints(p, v, [(at[0], at[1], np.degrees(np.arctan2(-d[0], d[1])), -1 if (n_ - 1) % 2 else 1)], hexa('#8A6430'), al * (1 - .55 * dry), .25)
        s_ = soft(t, a1 + 2.3, a1 + 3.0) * (1 - soft(t, a4, a4 + .5)); s_ > .02 and p.line(on(v, ring((C0[0], C0[1]), .72, -90, 270, 90) * [1., 1.]), 10, RED, s_ if t < a1 + 3.2 else 1, alpha=1 if t < a4 else s_)
        g = soft(t, a2 + .1, a2 + .7) * (1 - soft(t, a4 + .1, a4 + .6))
        if g > .02: poly(p, on(v, [(-1.18, 1.58), (-.52, 1.58), (-.52, 1.06), (-1.18, 1.06)]), FILL[MAT], 5, g); q = on(v, [(-1.12, 1.53), (-.58, 1.53), (-.58, 1.11), (-1.12, 1.11)]); p.line(np.vstack([q, q[:1]]), 4, RUGL, alpha=g); m = on(v, [(.86, 1.12)])[0]; openbook(p, m[0], m[1], 1.0, g)
        if t > a3: e = soft(t, a3, a3 + .8); ti = cl(t, a3 + 1.0, a3 + 1.45) ** 2; m = on(v, [(1.32, .0)])[0]; x = m[0] + 420 * (1 - e) - 26 * ti; a_ = -96 * ti; ti > .5 and wet < 1 and None; round_under(p, x - 60 * ti, m[1] + 6, 120 + 60 * ti, 24, .3, 12); y = m[1] - 84 * np.sin(np.radians(-a_)) ; bucket(p, x + 0, y + 0, a_, .92, 1 - wet)
        k4 = cl(t, a4 + .5, a4 + .9); tick(p, on(v, [C0])[0] - [0, 10], 96, k4, GREEN)
    clip(p, fr, draw); p.line(np.vstack([fr, fr[:1]]), 7); S.words(p, t, 236, size=112 if t < a1 - .1 else 104, src='desert man' if t < a1 - .1 else 'jumped up' if t < a2 - .1 else 'what a mosque is for' if t < a4 - .1 else None, bottom=660)
def hanger(p, x, y): p.line([(x, y - 34), (x, y)], 7); p.disc((x, y - 40), 11, INK); p.disc((x, y - 40), 6, GOLD)
def entrance(p, t, P):
    """the door from the front, three hooks, a shelf; one more pair of shoes is pushed in"""
    poly(p, rrect(48, 700, 984, 1840, 26), WALL, 0); poly(p, [(48, 1700), (984, 1700), (984, 1814), (960, 1840), (72, 1840), (48, 1814)], hexa('#CDB98A'), 0); p.line([(48, 1700), (984, 1700)], 6); fr = rrect(48, 700, 984, 1840, 26); q = ARCH_(84, 426, 750, 1700, 270); poly(p, q, hexa('#D8C390'), 7); q = ARCH_(112, 398, 790, 1700, 240)
    def leaf(p): poly(p, q, hexa('#3F6FB4'), 0); [p.line(ARCH_(112 + d, 398 - d, 790 + d, 1700, 240 - d * .5), 4, RUGL) for d in (26, 40)]; p.line([(255, 780), (255, 1700)], 6); [(p.disc((255 + s * 26, 1280), 14, INK), p.disc((255 + s * 26, 1280), 9, GOLD)) for s in (-1, 1)]; [poly(p, [(255 + s * 70, y - 40), (255 + s * 100, y), (255 + s * 70, y + 40), (255 + s * 40, y)], None, 4) for s in (-1, 1) for y in (1080, 1470)]
    clip(p, q, leaf); p.line(q, 7); p.line([(470, 760), (960, 760)], 26, INK); p.line([(470, 760), (960, 760)], 16, WOOD); k = [grow(cl(t, .3 + i * .45, .65 + i * .45)) for i in range(3)]; [hanger(p, x, 806) for x in (560, 740, 896)]
    if k[0] > .05: T = lambda q: (np.asarray(q, float) * [1, k[0]] + [560, 800]); poly(p, T([(-38, 190), (38, 190), (46, 356), (10, 356), (0, 236), (-10, 356), (-46, 356)]), hexa('#7A7F8E'), 5); shaded(p, T([(-24, 0), (24, 0), (62, 22), (96, 132), (66, 146), (50, 84), (56, 240), (-56, 240), (-50, 84), (-66, 146), (-96, 132), (-62, 22)]), WHITE, hexa('#B9C3D6'), depth=210, line=5.5); p.line(T(bez((-24, 0), (0, 34), (24, 0))), 5); p.line(T([(0, 18), (0, 90)]), 4)
    if k[1] > .05: T = lambda q: (np.asarray(q, float) * [1, k[1]] + [740, 800]); shaded(p, T([(-22, 0), (22, 0), (54, 22), (80, 130), (54, 140), (40, 84), (76, 356), (-76, 356), (-40, 84), (-54, 140), (-80, 130), (-54, 22)]), hexa('#8A5C7E'), hexa('#4E2E48'), depth=300, line=5.5); p.line(T(bez((-22, 0), (0, 26), (22, 0))), 5); [p.line(T([(u * .3, 130), (u, 350)]), 3.4) for u in (-34, 0, 34)]
    if k[2] > .05: T = lambda q: (np.asarray(q, float) * [1, k[2]] + [896, 800]); shaded(p, T(np.vstack([[(-12, 0), (12, 0)], bez((12, 0), (58, 90), (46, 262), n=14), [(24, 246), (4, 268), (-18, 248), (-42, 262)], bez((-42, 262), (-56, 90), (-12, 0), n=14)])), hexa('#E6C9A8'), hexa('#B08A5E'), depth=200, line=5.5); [p.line(T(bez((u * .2, 14), (u * 1.2, 120), (u, 238), n=12)), 3.4) for u in (-22, 4, 26)]
    x0, x1, y0, dy, dx = 470, 960, 1240, 146, 163.3; under(p, 720, 1700, 480, 20, .3, 12); poly(p, [(x0 - 14, y0 - 16), (x1 + 14, y0 - 16), (x1 + 14, 1700), (x0 - 14, 1700)], WOOD, 7); cols = [SAGE, hexa('#B5532F'), None, hexa('#7A4A22'), hexa('#7E6A9A'), hexa('#2F3A4A'), hexa('#C98F3E'), hexa('#4F7F3F'), None]
    for i in range(3):
        for j in range(3):
            a, b = x0 + j * dx + 6, y0 + i * dy; poly(p, [(a, b), (a + dx - 12, b), (a + dx - 12, b + dy - 14), (a, b + dy - 14)], hexa('#6E4320'), 5); c = cols[i * 3 + j]; c is not None and [shoe(p, a + 62 + o, b + dy - 18, .56, 0, c * (1 if o else .82)) for o in (26, 0)]
    a, b = x0 + 2 * dx + 6, y0 + 2 * dy; d = S.u(6) - TURN; u = soft(t, 1.9, 2.8); gx = a + 62 + 330 * (1 - u); t > 1.8 and clip(p, [(0, 0), (W, 0), (W, HT), (0, HT)], lambda p: [shoe(p, gx + o, b + dy - 18 + (0 if u > .99 else 0), .56, 0, YOU * (1 if o else .84)) for o in (26, 0)]); u >= 1 and p.line(rrect(a - 4, b - 4, a + dx - 8, b + dy - 10, 8), 9, GOLD, cl(t, 2.8, 3.3)); p.line(np.vstack([fr, fr[:1]]), 7); S.words(p, t, 236, n=1, src='begin with the right', bottom=660) if False else S.words(p, t, 236, n=1, src=None, bottom=660)
def over(P, u):
    """one step over the sill, the right foot first; u 0..1"""
    A = standing(P); e = float(ease(cl(u, .10, .85))); lift = float(np.sin(np.pi * cl(u, .10, .85))); yR = BALL + .05 - .47 * e; F = {}; a = ankle(P, BALL + .05, 26. * soft(u, .45, 1.), side('L') * .075); F['L'] = (a, (side('L') * .05, -1, .1), 26. * soft(u, .45, 1.), side('L') * 5., 0.); r = 22. * (1 - e) * lift * 1.6 - 14. * lift * e; b = ankle(P, yR, max(r, 0), side('R') * .075); F['R'] = (b + np.array([0, 0, .150 * lift]), (side('R') * .05, -1, .1), r, side('R') * 5., 0.); A['feet'] = F; y = -.21 * soft(u, .15, 1.); hp = P.j('upperleg01.L'); L = .990 * sum(leg(P)); z = min(n[2] + np.sqrt(max(L ** 2 - (n[1] - y - hp[1]) ** 2 - (abs(n[0]) - hp[0]) ** 2, .01)) for n in (F['L'][0], F['R'][0] if lift < .05 else F['L'][0])) - hp[2]; A['root'] = np.array([0, y, min(z, 0.)]); A['pitch'] = 2.
    A['hands'] = {q: (np.asarray(h[0], float) + np.array([0, y + side(q) * .10 * soft(u, .2, 1.) * (1 if q == 'L' else 1), min(z, 0.)]), *h[1:3], 0) for q, h in A['hands'].items()}; return A
VT = View(-90, 6, 900, (0, 0, Z), (400, 1690))
def sill(p, t, P):
    """the threshold from the side, close: the right foot goes over it first"""
    a = S.u(7); u = round(cl(t, .5, 2.0) * 24) / 24; fr = rrect(48, 806, 984, 1840, 26); v = VT; X = lambda y: v(np.array([[0, y, Z]]))[0][0]; s0, s1 = X(-.165), X(-.255); yf = 1690
    def draw(p):
        poly(p, [(48, 700), (s0, 700), (s0, 1840), (48, 1840)], hexa('#CFE1E6'), 0); poly(p, [(s0, 700), (984, 700), (984, 1840), (s0, 1840)], hexa('#FBF1D6'), 0); poly(p, [(48, yf), (s0, yf), (s0, 1840), (48, 1840)], hexa('#CDB98A'), 0); poly(p, [(s1, yf), (984, yf), (984, 1840), (s1, 1840)], RUG, 0); p.line([(s1, yf + 34), (984, yf + 34)], 7, RUGL); p.line([(48, yf), (s0, yf)], 7); p.line([(s1, yf), (984, yf)], 7); None
        poly(p, [(s0, 700), (s1, 700), (s1, yf), (s0, yf)], hexa('#C99A62'), 6); p.line([((s0 + s1) / 2, 700), ((s0 + s1) / 2, yf - 40)], 3.4); shaded(p, [(s0 - 10, yf - 40), (s1 + 10, yf - 40), (s1 + 10, 1840), (s0 - 10, 1840)], STONE, STONED, light=(-.6, -.8), depth=170, line=7)
        [shoe(p, 160 + o, yf + 2, 1.0, 0, YOU * (1 if o else .84), -1) for o in (30, 0)]
    clip(p, fr, draw); 
    if u not in P.__dict__.setdefault('sl', {}):
        if len(P.sl) > 26: P.sl.clear()
        def leg_(q): start(P); hem(P, -.05); put(P, over(P, u)); vv = View(-90, 6, 900, (0, 0, Z), (540, 1200)); c = coloured(FOOT, SOCK, SOCKD); c.__enter__(); person(P, q, vv, outer=7, inner=4.4, marks=False); c.__exit__(); start(P)
        k0 = FILL[FOOT], DOT[FOOT]; P.sl[u] = sprite(leg_); FILL[FOOT], DOT[FOOT] = k0
    clip(p, fr, lambda p: put_down(p, P.sl[u], 400, 1690)); p.line(np.vstack([fr, fr[:1]]), 7)
    S.words(p, t, 236, n=2 if t < a - .1 else None, src='begin with the right' if t < a - .1 else 'going in', bottom=670)
VH = View(196, 60, 296, (0, 0, Z), (516, 1440))
def bell(p, x, y, s, k): T = lambda q: np.asarray(q, float) * s + [x, y]; poly(p, T(np.vstack([[(-62, 40)], bez((-62, 40), (-44, 20), (-42, -20), n=8), bez((-42, -20), (-36, -72), (0, -74), n=10), bez((0, -74), (36, -72), (42, -20), n=10), bez((42, -20), (44, 20), (62, 40), n=8)])), GOLD, 6); p.disc(T([(0, 54)])[0], 14 * s, INK); p.disc(T([(0, -82)])[0], 9 * s, INK); k > 0 and (p.line(T([(-74, -80), (74, 70)]), 28, PAPER, k), p.line(T([(-74, -80), (74, 70)]), 15, RED, k)); return p
def carpet(p, v, x0, x1, y0, y1, lines): poly(p, on(v, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), RUG, 6); [poly(p, on(v, [(x0, y), (x1, y), (x1, y - .05), (x0, y - .05)]), RUGL, 0) for y in lines]
def hall(p, t, P):
    """from above: the place in front of the one who prays stays free; the way goes round behind"""
    v = VH; IN = [(48, 690), (984, 690), (984, HT), (48, HT)]; d = S.u(9) - TURN; clip(p, IN, lambda p: carpet(p, v, -1.7, 1.7, -1.95, 1.55, (-1.2, -.1, 1.0))); at = lambda x, y, z=Z: v(np.array([[x, y, z]]))[0][:2]; b = [(-.42, -.40), (.42, -.40), (.42, -1.25), (-.42, -1.25)]; k0 = soft(t, .4, .9); q = on(v, b); poly(p, q, WHITE, 0, .34 * k0); p.line(np.vstack([q, q[:1]]), 8, WHITE, k0, dash=(24, 15)); a2 = (196, 60)
    kr = soft(t, d * .30, d * .46); r = on(v, np.array([(1.40, -.80), (-1.50, -.80)])); kr > .03 and (p.line(r, 28, WHITE, kr * .95), arc(p, r, RED, 16, kr, 58)); p.cross(at(-.86, -.80), 80, cl(t, d * .48, d * .56)); g = bez((1.45, .10), (0, 1.75), (-1.42, .10), n=40); kg = soft(t, d * .60, d * .84); gp = on(v, g); kg > .03 and (p.line(gp, 28, WHITE, kg * .95), arc(p, gp, GREEN, 16, kg, 58)); L = [(pman(P, 'fold', a2, 296, WHITE), (0, 0))]
    cr = .0; kw = soft(t, d * .62, d * .97); D = np.r_[0, np.cumsum(np.linalg.norm(np.diff(g, axis=0), axis=1))]; w = np.array([np.interp(kw * D[-1], D, g[:, i]) for i in (0, 1)]); e = np.array([np.interp(min(kw + .04, 1) * D[-1], D, g[:, i]) - np.interp(max(kw - .04, 0) * D[-1], D, g[:, i]) for i in (0, 1)]); hd = float(np.degrees(np.arctan2(e[0], -e[1]))) if 0 < kw < 1 else 90.; hq = round(hd / 8) * 8; ph = int(kw * 3.2 * 12) % 12 / 12; mv = 0 < kw < 1; L.append((figure(P, f'v{ph:.2f}{hq}' if mv else f'vs{hq}', walk(P, ph, .24) if mv else posture(P, 'up'), (196 - hq, 60), 296, YOU, dot=YOUD), tuple(w))); clip(p, IN, lambda p: crowd(p, v, L)); tick(p, at(-.1, 1.42), 66, cl(t, d * .86, d * .98), GREEN)
    x, y = 158, 772; poly(p, rrect(x - 80, y - 84, x + 80, y + 92, 22), WHITE, 6); bell(p, x, y, .80, cl(t, .5, .9)); S.words(p, t, 236, n=3, src='pass in front', bottom=640)
VQ = View(28, 14, 470, (0, 0, Z), (516, 1610))
def two(p, t, P):
    """two gold wheels, and only then he sits"""
    v = VQ; d = S.u(10) - TURN; fr = rrect(48, 700, 984, 1840, 26)
    def draw(p): poly(p, [(0, 690), (W, 690), (W, 1380), (0, 1380)], WALL, 0); poly(p, [(0, 1380), (W, 1380), (W, HT), (0, HT)], RUG, 0); p.line([(0, 1380), (W, 1380)], 6); [p.line([(0, y), (W, y)], w, RUGL) for y, w in ((1440, 5), (1640, 8))]; [(poly(p, ARCH_(x, x + 150, 800, 1130, 110), hexa('#CFE1E6'), 6), [p.line([(x + q, 806), (x + q, 1130)], 4) for q in (50, 100)], [p.line([(x, y), (x + 150, y)], 4) for y in (910, 1020)]) for x in (120, 780)]
    clip(p, fr, draw); p.line(np.vstack([fr, fr[:1]]), 7); u = soft(t, d * .60, d * .88); u = round(u * 14) / 14; X = posture(P, 'fold') if u <= 0 else posture(P, 'sit') if u >= 1 else rise_(P, 1 - u); round_under(p, 516, 1612, 120, 26, .3, 12); put_down(p, figure(P, f'tw{u:.2f}', X, (28, 14), 470, YOU, 1 if u < .55 else 0, dot=YOUD), 516, 1610)
    for i in (0, 1): k = soft(t, .4 + i * d * .28, .4 + i * d * .28 + 1.0); x = -90 + 336 * k if i == 0 else W + 90 - 384 * k; k > 0 and (round_under(p, x, 1786, 70, 12, .3, 8), wheel(p, x, 1700, 84, (x / 84) if i == 0 else x / 84))
    S.words(p, t, 236, n=4, src='two cycles', bottom=660)
def chair3(p, v, x, y, az_=0):
    """a plain chair"""
    with coloured(THING, WOOD, WOODD):
        s = FLOOR + .45
        for a, b in ((-.2, -.2), (.2, -.2), (-.2, .2), (.2, .2)): p.box(v, (x + a, y + b, Z + .22), (.045, .045, .44), THING)
        p.box(v, (x, y, s), (.46, .46, .05), THING); [p.box(v, (x + a, y + .21, s + .24), (.045, .045, .48), THING) for a in (-.2, .2)]; [p.box(v, (x, y + .21, s + .24 + h), (.40, .03, .10), THING) for h in (0, .17)]; p.press(5, 3.2, k=v.k)
    return p
def plane(p, x, y, a, s, al=1.):
    """a folded paper plane that carries a question"""
    T = lambda q: turned(np.asarray(q, float) * s, a, (x, y)); poly(p, T([(-70, -34), (84, 0), (-40, 14)]), WHITE, 5, al); poly(p, T([(-40, 14), (84, 0), (-52, 46)]), hexa('#D7DDE8'), 5, al); return p.text('?', tuple(T([(-14, -46)])[0]), int(76 * s), SAGE if y < 1500 else WHITE, 900, anchor='mm', alpha=al)
def ask(p, t, P):
    """the back of the hall: some sit along the wall, one on a chair; the questions fly to somebody who turns round to them"""
    v = View(0, 12, 330, (0, 0, Z), (516, 1610)); d = S.u(11) - TURN; fr = rrect(48, 700, 984, 1840, 26); at = lambda x, y=0.: v(np.array([[x, y, Z]]))[0][:2]
    def draw(p):
        poly(p, [(0, 690), (W, 690), (W, 1520), (0, 1520)], WALL, 0); poly(p, [(0, 1520), (W, 1520), (W, HT), (0, HT)], RUG, 0); p.line([(0, 1520), (W, 1520)], 6); [p.line([(0, y), (W, y)], w, RUGL) for y, w in ((1570, 5), (1740, 8))]; [(poly(p, ARCH_(x, x + 170, 740, 1090, 120), hexa('#CFE1E6'), 6), [p.line([(x + q, 750), (x + q, 1090)], 4) for q in (57, 113)], [p.line([(x, y), (x + 170, y)], 4) for y in (860, 975)]) for x in (150, 712)]
        chair3(p, View(18, 12, 330, (0, 0, Z), tuple(at(-.98, .05))), 0, 0)
    once(p, 'ask', lambda p: (clip(p, fr, draw), p.line(np.vstack([fr, fr[:1]]), 7))); start(P); hem(P, -.03); C = P.chS if hasattr(P, 'chS') else chair(P); P.chS = C; k = soft(t, .9, 1.7); sis = sister('#7A5C8E', '#E6D2B0')
    wo = figure(sis, 'chair', C, (18, 12), 330); put_down(p, wo, *at(-.98, .05)); put_down(p, pman(P, 'cross', (14, 12), 330, hexa('#C9D2DE'), look=0.), *at(-.12, .05)); az_ = -4 + 0 * k; hr = FILL[HAIR].copy() if True else None; hd = DOT[HAIR].copy(); FILL[HAIR], DOT[HAIR] = hexa('#C9C5B8'), hexa('#8E8A7C'); lk = round((-34 + 40 * k) / 6) * 6; e = figure(P, f'elder{lk}', looking(posture(P, 'cross'), lk), (40, 12), 330, WHITE); FILL[HAIR], DOT[HAIR] = hr, hd; put_down(p, e, *at(.98, .05))
    tgt = at(.62, .05) - [0, 210]
    for i, (x0, y0, t0) in enumerate(((at(-.98)[0] + 40, 1240, .5), (at(-.12)[0] + 40, 1300, 1.3), (at(-.98)[0] + 60, 1230, 2.2))):
        u = cl(t, t0, t0 + 1.5); e_ = np.array([(tgt[0] - 60, tgt[0] + 150, tgt[0] - 270)[i], (1700, 1690, 1772)[i]]); m = bez((x0, y0), ((x0 + e_[0]) / 2, 900 + i * 50), e_, n=50)
        if u > 0: j = int(ease(u) * 49); q = m[j]; w = m[min(j + 1, 49)] - m[max(j - 1, 0)]; a_ = float(np.degrees(np.arctan2(w[1], w[0]))) * (1 - cl(u, .85, 1.)); plane(p, q[0], q[1], a_, .9 * min(u * 6, 1)); p.line(m[:max(j - 3, 1) + 1], 3.6, SAGE, alpha=.5 * (1 - cl(t, t0 + 1.5, t0 + 2.2)), dash=(12, 12)) if j > 5 else None
    S.words(p, t, 236, n=5, src=None, bottom=660)
def come(p, t, P):
    """the door from inside: it opens on the street, and the light comes in over the carpet"""
    a = S.u(12); k = .12 + .88 * soft(t, .4, 2.6); fr = rrect(48, 700, 984, 1840, 26); x0, x1, yt, yb = 300, 732, 760, 1500; c = 516
    def street(p):
        wash_sky(p, 700, 1330, hexa('#BFDCE6'), hexa('#F9E9C4')); [ (poly(p, [(x, 1330), (x, y), (x + w, y), (x + w, 1330)], col, 5), [poly(p, [(x + q, y + 40 + r * 90), (x + q + 28, y + 40 + r * 90), (x + q + 28, y + 86 + r * 90), (x + q, y + 86 + r * 90)], hexa('#6F8FA8'), 3.4) for q in range(18, w - 34, 48) for r in range(2)]) for x, y, w, col in ((280, 1010, 120, hexa('#E4B98A')), (400, 1080, 96, hexa('#D9A06A')), (610, 1050, 140, hexa('#E8D3A4')))]; poly(p, [(200, 1330), (840, 1330), (840, 1520), (200, 1520)], hexa('#D9CDB0'), 5); p.line([(200, 1420), (840, 1420)], 6, WHITE, dash=(44, 30)); p.line([(560, 1336), (560, 1190)], 18, INK); p.line([(560, 1336), (560, 1190)], 10, WOOD); [(p.disc((560 + u, y), r + 4, INK)) for u, y, r in ((-34, 1160, 44), (34, 1154, 46), (0, 1112, 50))]; [p.disc((560 + u, y), r, GREEN) for u, y, r in ((-34, 1160, 44), (34, 1154, 46), (0, 1112, 50))]
    def draw(p):
        poly(p, [(0, 690), (W, 690), (W, 1500), (0, 1500)], hexa('#D9C69C'), 0); poly(p, [(0, 1500), (W, 1500), (W, HT), (0, HT)], RUG * .80, 0); [p.line([(0, y), (W, y)], w, RUGL * .9) for y, w in ((1560, 5), (1720, 8))]; p.line([(0, 1500), (W, 1500)], 6); h = k; poly(p, [(c - 216 * h, 1500), (c + 216 * h, 1500), (c + 430 * h, 1860), (c - 430 * h, 1860)], hexa('#FFF1C4'), 0, .55 + .1 * k); q = ARCH_(x0, x1, yt, yb, 260); poly(p, ARCH_(x0 - 34, x1 + 34, yt - 38, yb, 280), hexa('#EFE2C3'), 7); clip(p, q, street); p.line(q, 8)
        for s in (-1, 1):  # two leaves: they swing towards us
            hx = x0 if s < 0 else x1; th = k * np.radians(104); wx = 216 * np.cos(th); dep = np.sin(th); f = 1 + .22 * dep; ex = hx - s * wx * f if True else 0; top = lambda u: yt + 260 * (1 - u) ** 2 * .92 + 6; ys = [(hx, yt + 262)] + [(hx + (ex - hx) * u, (top(u) - 1200) * (1 + .22 * dep * u) + 1200) for u in np.linspace(0, 1, 14)] + [(ex, (yb - 1200) * (1 + .22 * dep) + 1200), (hx, yb)]; shaded(p, ys, hexa('#3F6FB4'), hexa('#1E3D73'), light=(-s, 0), depth=300, line=7); (abs(ex - hx) > 40) and (p.disc((ex - (ex - hx) * .12, 1230), 15, INK), p.disc((ex - (ex - hx) * .12, 1230), 10, GOLD))
    clip(p, fr, draw); p.line(np.vstack([fr, fr[:1]]), 7); S.words(p, t, 236, src='easy', bottom=660)
STEPS = S.steps([(0, bucketstory), (5, entrance), (6, sill), (8, hall), (9, two), (10, ask), (11, come)]); BACK, HOME = S.end + .2, 1.6; TOTAL = round(BACK + HOME + 2.1, 2)
