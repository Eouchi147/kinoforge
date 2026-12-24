"""draw.py: the pen and the press of the manual. A depth picture becomes clean ink lines, a shade becomes printed dots."""
import numpy as np, cv2
from numba import njit, prange
f32 = np.float32
@njit(cache=True, fastmath=True)
def raster(P, T, part, shade, Z, I, S, field, alt):
    """field: a number at every corner; where it is above 0 the pixel belongs to alt (hair on the skin); alt 255 = cut away (a hem)"""
    h, w = Z.shape
    for t in range(len(T)):
        a, b, c = P[T[t, 0]], P[T[t, 1]], P[T[t, 2]]; ar = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if abs(ar) < 1e-9: continue
        x0, x1 = max(int(np.floor(min(a[0], b[0], c[0]))), 0), min(int(np.ceil(max(a[0], b[0], c[0]))), w - 1); y0, y1 = max(int(np.floor(min(a[1], b[1], c[1]))), 0), min(int(np.ceil(max(a[1], b[1], c[1]))), h - 1)
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                u = ((b[0] - x) * (c[1] - y) - (b[1] - y) * (c[0] - x)) / ar; v = ((c[0] - x) * (a[1] - y) - (c[1] - y) * (a[0] - x)) / ar; q = 1 - u - v
                if u < 0 or v < 0 or q < 0: continue
                z = u * a[2] + v * b[2] + q * c[2]
                if z < Z[y, x]:
                    other = u * field[T[t, 0]] + v * field[T[t, 1]] + q * field[T[t, 2]] > 0
                    if other and alt == 255: continue
                    Z[y, x] = z; I[y, x] = alt if other else part; S[y, x] = u * shade[T[t, 0]] + v * shade[T[t, 1]] + q * shade[T[t, 2]]
@njit(cache=True, parallel=True, fastmath=True)
def edges(Z, I, quiet, jump):
    """1 = the outside line, 2 = a line inside, where one thing passes in front of another"""
    h, w = Z.shape; E = np.zeros((h, w), np.uint8)
    for y in prange(2, h - 2):
        for x in range(2, w - 2):
            i = I[y, x]
            for dy, dx in ((0, 1), (1, 0)):
                k = I[y + dy, x + dx]
                if k != i:
                    if i == 0 or k == 0: E[y, x] = 1
                    elif not (quiet[i, k]): E[y, x] = max(E[y, x], 2) if E[y, x] != 1 else 1
                    elif abs(Z[y, x] - Z[y + dy, x + dx]) > jump * 2 and E[y, x] == 0: E[y, x] = 2
                elif i and not quiet[i, i]:
                    d = Z[y + dy, x + dx] - Z[y, x]; d0 = Z[y, x] - Z[y - dy, x - dx]; d1 = Z[y + 2 * dy, x + 2 * dx] - Z[y + dy, x + dx]
                    if abs(d) > jump and abs(d) > 3 * max(abs(d0), abs(d1)) and E[y, x] == 0: E[y, x] = 2
    return E
def ink(E, outer, inner):
    """the lines as coverage 0..1 at the size of E; widths in pixels of E"""
    a = np.zeros(E.shape, f32)
    for m, w in ((E == 1, outer), (E > 0, inner)):
        if m.any(): a = np.maximum(a, np.clip(w / 2 - cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) + .5, 0, 1))
    return a
def dots(shade, pitch=11., angle=45., at=(0., 0.)):
    """printed dots: shade 0..1 is how much of the paper the ink covers"""
    h, w = shade.shape; c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle)); y, x = np.mgrid[0:h, 0:w].astype(f32); x += at[0]; y += at[1]; u, v = (x * c + y * s) / pitch, (-x * s + y * c) / pitch; k = .5 + .25 * (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)); return np.clip((k - (1 - shade)) * pitch * .62 + .5, 0, 1) * (shade > .02)
