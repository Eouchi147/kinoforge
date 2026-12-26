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
def idol(at, h, seed, kind=0):
    """a rough standing stone, taller than wide, some with a strip of cloth or a string of beads tied round; no face, no figure"""
    g = np.random.default_rng(seed); w = h * g.uniform(.24, .40); x, y, z = at; k = np.linspace(0, 1, 26); a = np.linspace(0, 2 * math.pi, 34, endpoint=False); sh = [np.interp(k, [0, .1, .6, .85, .96, 1], [1.05, 1., .86, .70, .42, .02]), np.interp(k, [0, .3, .8, .93, 1], [.92, 1., .92, .74, .02]), np.interp(k, [0, .2, .7, .90, .97, 1], [1.1, .98, .74, .56, .34, .02])][kind % 3]
    A, K = np.meshgrid(a, k); r = sh[:, None] * w * .5 * (1 + .22 * T.nz(np.cos(A) * 1.4 + seed, np.sin(A) * 1.4 + K * 3, seed)); lean = g.normal(size=2) * .05 * h; P = np.stack([r * np.cos(A) + lean[0] * K + x, r * np.sin(A) * g.uniform(.62, .9) + lean[1] * K + y, K * h + z - .06], -1); m = ['hill', 'stones', 'house4', 'idol'][seed % 4]; out = [wear.grid(P, m, True, (1, 1))]
    if seed % 3 == 0:  # a strip of cloth tied round it
        i = int(26 * g.uniform(.45, .72)); q = P[i].mean(0); R = np.linalg.norm(P[i] - q, axis=1).max() * 1.03; b = np.stack([[q[0] + (R + .012 * math.sin(5 * t + j)) * math.cos(t), q[1] + (R + .012 * math.sin(5 * t + j)) * math.sin(t) * .8, q[2] + dz + .012 * math.sin(3 * t)] for j, dz in enumerate((-.05, 0, .05)) for t in a]).reshape(3, 34, 3); out.append(wear.grid(b, ['dye-madder', 'dye-saffron', 'dye-indigo', 'dye-cream'][seed // 3 % 4], True))
    return out
