"""The old house of stone in the middle of Makkah, laid block on block without mortar, open to the sky (about 12 by 10 metres); the rough standing stones the people had put round it, and the people's bowls and smoke."""
import math
import numpy as np
import town as T, wear
W, Q = 5.9, 5.2; DOOR = (1, 3.1, 1.5, 2.05)  # side (east), where it begins from the south corner, how wide, how high
def stone(tint=(.60, .53, .47)):
    """grey brown rock of the hills round Makkah, every block a little different"""
    import cast; x = cast.Net('kstone', .92); A = f'{cast.HERE}/../assets/rock_boulder_dry/'; p = T.pos(x, 1 / 2.1); c = x.mul(x.tex(A + 'diff.jpg', vec=p, box=True).outputs[0], tint); g = x.n('NewGeometry'); c = x.mul(c, x.ramp(g.outputs['Random Per Island'], [(0, (.74, .72, .72)), (1, (1.22, 1.14, 1.04))])); c = x.mul(c, x.ramp(x.noise(T.pos(x, 1.), .7, 6), [(.3, (.72, .68, .64)), (.7, (1.1, 1.07, 1.03))])); x.l(c, x.p.inputs['Base Color']); x.l(x.bump(x.noise(T.pos(x, 1.), 26, 6), .010, 1., x.bump(x.tex(A + 'disp.jpg', True, p, True).outputs[0], .045)), x.p.inputs['Normal']); T._t['kstone'] = x.m
def blocks(H, w=W, q=Q, seed=2, top=None, course=.46, deep=.80):
    """top(side, metres along) -> how high the wall stands there (for a wall that is still being built)"""
    g = np.random.default_rng(seed); out = []; C = [(-w, -q), (w, -q), (w, q), (-w, q)]
    for i in range(4):
        a, b = np.array(C[i], float), np.array(C[(i + 1) % 4], float); L = np.linalg.norm(b - a); d = (b - a) / L; n = np.array([d[1], -d[0]]); ang = math.degrees(math.atan2(d[1], d[0]))
        for r in range(int(round(H / course))):
            h = H / round(H / course); z = (r + .5) * h; x = .0; first = g.uniform(.45, .62) if (r + i) % 2 else g.uniform(.85, 1.2)
            while x < L - .05:
                l = first or g.uniform(.62, 1.35); first = 0; l = L - x if L - x - l < .40 else l; c = x + l / 2; x += l
                if top and z - h * .5 > top(i, c) - .05: continue
                if i == DOOR[0] and z - h * .4 < DOOR[3]:
                    lo, hi = DOOR[1], DOOR[1] + DOOR[2]; s0, s1 = c - l / 2, c + l / 2
                    if s0 >= lo - .02 and s1 <= hi + .02: continue
                    if s0 < lo < s1: l = lo - s0; c = s0 + l / 2
                    elif s0 < hi < s1: l = s1 - hi; c = hi + l / 2
                p = a + d * c - n * (deep / 2 + g.uniform(-.025, .035)); out += T.moved([wear.sack((0, 0, 0), (l - .012, deep, h - .008), 'kstone', int(g.integers(1e6)), sag=.0, n=12, m=26, e=.16 + .10 * g.random())], (*p, z + .0), ang + g.normal() * .6)
        if i == DOOR[0]: p = a + d * (DOOR[1] + DOOR[2] / 2) - n * deep / 2; out += T.moved([wear.sack((0, 0, 0), (DOOR[2] + .9, deep + .06, .40), 'kstone', 5, sag=0, n=12, m=26, e=.18)], (*p, DOOR[3] + .22), ang) if not top else []
    return out
def rebuilt(ground=0., H=8.6):
    """the same house as the Quraysh built it anew when the Prophet was thirty-five (about the year 605; Ibn Hisham, al-Azraqi): twice as high, a row of wood after every row of stone, a flat roof, one wooden door well above the ground. Every picture of Makkah after that year takes this one."""
    import cast; stone(); x = cast.Net('kbeam', .9); A = f'{cast.HERE}/../assets/weathered_brown_planks/'; x.l(x.mul(x.mul(x.tex(A + 'diff.jpg', vec=T.pos(x, 1.1), box=True).outputs[0], (.60, .52, .45)), x.ramp(x.n('NewGeometry').outputs['Random Per Island'], [(0, (.72, .70, .70)), (1, (1.16, 1.12, 1.06))])), x.p.inputs['Base Color']); T._t['kbeam'] = x.m
    n = 15; u = H / n; a, b = u * .70, u * .30; g = np.random.default_rng(6); out = []; C = [(-W, -Q), (W, -Q), (W, Q), (-W, Q)]; sill, d0, dw = 2.05, DOOR[1], 1.9; top = sill + 2.9
    for i in range(4):
        p, q = np.array(C[i], float), np.array(C[(i + 1) % 4], float); L = np.linalg.norm(q - p); d = (q - p) / L; m = np.array([d[1], -d[0]]); ang = math.degrees(math.atan2(d[1], d[0]))
        def row(z, h, lo, hi, kind, r):
            x = lo; first = g.uniform(.5, .9)
            while x < hi - .05:
                l = first or (g.uniform(.72, 1.45) if kind == 'kstone' else g.uniform(2.4, 4.2)); first = 0; l = hi - x if hi - x - l < .45 else l; c = p + d * (x + l / 2) - m * (.40 + (g.uniform(-.02, .03) if kind == 'kstone' else .035)); x += l
                out.extend(T.moved([wear.sack((0, 0, 0), (l - .012, .80, h - .008), 'kstone', int(g.integers(1e6)), sag=.0, n=12, m=26, e=.13 + .06 * g.random()) if kind == 'kstone' else T.box((0, 0, 0), (l - .006, .80, h), kind)], (*c, z), ang + (g.normal() * .4 if kind == 'kstone' else 0)))
        for r in range(n):
            for z, h, kind in ((r * u + a / 2, a, 'kstone'), (r * u + a + b / 2, b, 'kbeam')):
                if i == DOOR[0] and z + h * .3 > sill and z - h * .3 < top: row(z, h, 0, d0, kind, r); row(z, h, d0 + dw, L, kind, r)
                else: row(z, h, 0, L, kind, r)
        if i == DOOR[0]:  # one door of planks, closed, its sill above a man's head
            c = lambda x, y, z: (*(p + d * x - m * y), z); k = 7
            out += [x for j in range(k) for x in T.moved([T.box((0, 0, 0), (dw / k - .014, .07, top - sill), 'door')], c(d0 + dw * (j + .5) / k, .30, (sill + top) / 2), ang)]
            for z in (sill + .45, (sill + top) / 2, top - .45): out += T.moved([T.box((0, 0, 0), (dw - .08, .05, .15), 'door')], c(d0 + dw / 2, .24, z), ang)
            for x in (d0 + .07, d0 + dw - .07): out += T.moved([T.box((0, 0, 0), (.16, .24, top - sill), 'kbeam')], c(x, .16, (sill + top) / 2), ang)
            for z in (sill + .06, top - .06): out += T.moved([T.box((0, 0, 0), (dw + .5, .30, .20), 'kbeam')], c(d0 + dw / 2, .10, z), ang)
    X, Y = np.meshgrid(np.linspace(-W + .5, W - .5, 30), np.linspace(-Q + .5, Q - .5, 26)); out.append(wear.grid(np.stack([X, Y, H - .34 + .03 * T.nz(X, Y, 4)], -1), 'roof')); return T.put(out, 'stonehouse', (0, 0, ground))
def idol(at, h, seed, kind=0):
    """a rough standing stone, taller than wide, some with a strip of cloth or a string of beads tied round; no face, no figure"""
    g = np.random.default_rng(seed); w = h * g.uniform(.24, .40); x, y, z = at; k = np.linspace(0, 1, 26); a = np.linspace(0, 2 * math.pi, 34, endpoint=False); sh = [np.interp(k, [0, .1, .6, .85, .96, 1], [1.05, 1., .86, .70, .42, .02]), np.interp(k, [0, .3, .8, .93, 1], [.92, 1., .92, .74, .02]), np.interp(k, [0, .2, .7, .90, .97, 1], [1.1, .98, .74, .56, .34, .02])][kind % 3]
    A, K = np.meshgrid(a, k); r = sh[:, None] * w * .5 * (1 + .22 * T.nz(np.cos(A) * 1.4 + seed, np.sin(A) * 1.4 + K * 3, seed)); lean = g.normal(size=2) * .05 * h; P = np.stack([r * np.cos(A) + lean[0] * K + x, r * np.sin(A) * g.uniform(.62, .9) + lean[1] * K + y, K * h + z - .06], -1); m = ['hill', 'stones', 'house4', 'idol'][seed % 4]; out = [wear.grid(P, m, True, (1, 1))]
    if seed % 3 == 0:  # a strip of cloth tied round it
        i = int(26 * g.uniform(.45, .72)); q = P[i].mean(0); R = np.linalg.norm(P[i] - q, axis=1).max() * 1.03; b = np.stack([[q[0] + (R + .012 * math.sin(5 * t + j)) * math.cos(t), q[1] + (R + .012 * math.sin(5 * t + j)) * math.sin(t) * .8, q[2] + dz + .012 * math.sin(3 * t)] for j, dz in enumerate((-.05, 0, .05)) for t in a]).reshape(3, 34, 3); out.append(wear.grid(b, ['dye-madder', 'dye-saffron', 'dye-indigo', 'dye-cream'][seed // 3 % 4], True))
    return out
