"""The pattern of 'The pattern that never ends': girih tiles (found by a search, patch in tile-patch.json), the lines on them, and the glazed pieces between the lines. Writes tile.json. Needs shapely; the film itself reads only tile.json."""
import json, math, os
import numpy as np
from shapely.geometry import LineString, Polygon, box
from shapely.ops import polygonize, unary_union
H = os.path.dirname(os.path.abspath(__file__)); PA = json.load(open(H + '/tile-patch.json')); C54, S54 = math.cos(math.radians(54)), math.sin(math.radians(54))
def lines(P):
    """the straps of one tile: from the middle of each side two lines leave at 54 degrees and end where they meet another"""
    P = np.array(P); n = len(P); R = []
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; m, d = (a + b) / 2, b - a; d /= np.hypot(*d); q = np.array([-d[1], d[0]]); R += [(i, 1, m, d * C54 + q * S54), (i, -1, m, -d * C54 + q * S54)]  # counter clockwise: the inside is on the left
    out, left = [], list(range(len(R)))
    def meet(a, b):
        (_, _, p, u), (_, _, q, v) = R[a], R[b]; det = u[0] * -v[1] + v[0] * u[1]
        if abs(det) < 1e-9: return None
        w = q - p; s, t = (w[0] * -v[1] + v[0] * w[1]) / det, (u[0] * w[1] - u[1] * w[0]) / det; return (s, t) if s > 1e-6 and t > 1e-6 else None
    for i in range(n):  # neighbours over a corner
        a, b = 2 * i, 2 * ((i + 1) % n) + 1; u, v = P[i] - P[(i + 1) % n], P[(i + 2) % n] - P[(i + 1) % n]; ang = math.degrees(math.atan2(v[0] * u[1] - v[1] * u[0], v @ u)) % 360
        if ang < 80: out.append((R[a][2], R[b][2])); left.remove(a); left.remove(b)
        elif ang < 170: s, t = meet(a, b); x = R[a][2] + R[a][3] * s; out += [(R[a][2], x), (R[b][2], x)]; left.remove(a); left.remove(b)
    while left:  # the two waists of the bow tie
        best = min(((max(m), a, b) for k, a in enumerate(left) for b in left[k + 1:] if (m := meet(a, b))), default=None)
        if not best: break
        _, a, b = best; s, _ = meet(a, b); x = R[a][2] + R[a][3] * s; out += [(R[a][2], x), (R[b][2], x)]; left.remove(a); left.remove(b)
    return [[[round(float(q), 4) for q in p] for p in l] for l in out]
def rnd(g): return [[round(x, 4), round(y, 4)] for x, y in list(g.exterior.coords)[:-1]]
if __name__ == '__main__':
    one = {}; L = []
    for n, P in PA:
        l = lines(P); L += l
        if n not in one: one[n] = dict(P=P, L=l)
    for n, k in (('P', 108), ('R', 72)):
        if n not in one:
            P, x, y, a = [], 0., 0., 0.
            for i in range(5 if n == 'P' else 4): P.append([x, y]); x += math.cos(math.radians(a)); y += math.sin(math.radians(a)); a += 72 if n == 'P' else (108, 72)[i % 2]
            one[n] = dict(P=P, L=lines(P))
    U = unary_union([LineString([[round(q, 3) for q in p] for p in l]) for l in L]); G = [g for g in polygonize(U) if g.area > .004]; bx = box(-6.3, -7.2, 5.6, 6.9); cls = {}
    for g in G:
        c = g.centroid
        if not bx.intersects(g): continue
        k = round(g.area, 1); i = g.intersection(bx).buffer(-.045, join_style=2, mitre_limit=6)
        for q in ([i] if i.geom_type == 'Polygon' else list(getattr(i, 'geoms', []))): q.area > .02 and cls.setdefault(k, []).append(rnd(q))
    print({k: (len(v), len(v[0])) for k, v in sorted(cls.items())}); json.dump(dict(pieces={str(k): v for k, v in cls.items()}, one=one, patch=[[n, P, lines(P)] for n, P in PA if math.hypot(*np.mean(P, 0)) < 5.2]), open(H + '/tile.json', 'w'), separators=(',', ':')); print(os.path.getsize(H + '/tile.json') // 1024, 'KB')
