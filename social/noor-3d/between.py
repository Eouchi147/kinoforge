"""The frames between two key frames, made from both of them: every pixel is put back in space, moved to where the new camera sees it, and taken from the key that really saw it. Only for shots where the camera moves and the world stands still.
between.make(A, B, cam, u) → picture; A, B = load(path)"""
import numpy as np, cv2
from numba import njit, prange
FAR = 5e5
def load(p):
    d = np.load(p + '.npz'); z = d['z'].copy(); z[z > FAR] = FAR; m = d['m'].astype(np.float64); return dict(c=cv2.imread(p + '.png').astype(np.float32), z=z, m=m, i=np.linalg.inv(m), f=float(d['f']), zb=cv2.dilate(z, np.ones((3, 3))), za=cv2.erode(z, np.ones((3, 3))))
@njit(fastmath=True, cache=True)
def splat(z, T, f, g, out):
    """T moves a point of the key's camera to the new camera; the nearest wins."""
    h, w = z.shape; cx, cy = w / 2., h / 2.
    for y in range(h):
        for x in range(w):
            d = z[y, x]; X, Y, Z = (x + .5 - cx) / f * d, -(y + .5 - cy) / f * d, -d; k = -(T[2, 0] * X + T[2, 1] * Y + T[2, 2] * Z + T[2, 3])
            if k <= 1e-3: continue
            u, v = (T[0, 0] * X + T[0, 1] * Y + T[0, 2] * Z + T[0, 3]) / k * g + cx - .5, -(T[1, 0] * X + T[1, 1] * Y + T[1, 2] * Z + T[1, 3]) / k * g + cy - .5; a, b = int(np.floor(u)), int(np.floor(v)); s = int(min(4, max(1, np.ceil(d / k * g / f))))
            for q in range(b, b + 1 + s):
                for p in range(a, a + 1 + s):
                    if 0 <= p < w and 0 <= q < h and k < out[q, p]: out[q, p] = k
    return out
@njit(parallel=True, fastmath=True, cache=True)
def back(z, T, f, g):
    h, w = z.shape; cx, cy = w / 2., h / 2.; mx, my, mz = np.empty((h, w), np.float32), np.empty((h, w), np.float32), np.empty((h, w), np.float32)
    for y in prange(h):
        for x in range(w):
            d = z[y, x]; X, Y, Z = (x + .5 - cx) / g * d, -(y + .5 - cy) / g * d, -d; k = max(1e-4, -(T[2, 0] * X + T[2, 1] * Y + T[2, 2] * Z + T[2, 3]))
            mx[y, x], my[y, x], mz[y, x] = (T[0, 0] * X + T[0, 1] * Y + T[0, 2] * Z + T[0, 3]) / k * f + cx - .5, -(T[1, 0] * X + T[1, 1] * Y + T[1, 2] * Z + T[1, 3]) / k * f + cy - .5, k
    return mx, my, mz
def make(A, B, m, g, u, holes=None, hold=False):
    """hold: the world stands as key A saw it and only the camera moves on; B fills what A could not see"""
    h, w = A['z'].shape; D = np.full((h, w), 1e9, np.float32); inv = np.linalg.inv(m)
    for S in (A,) if hold else (A, B): D = np.minimum(D, splat(S['z'], inv @ S['m'], S['f'], g, np.full((h, w), 1e9, np.float32)))
    e = D > 1e8
    if e.any(): D[e] = cv2.dilate(np.where(e, 0, D), np.ones((9, 9)))[e]; D[D < 1e-3] = FAR
    D = np.where(np.abs(cv2.medianBlur(D, 3) / D - 1) > .02, cv2.medianBlur(D, 3), D); num, den, any_ = 0, 0, 0
    for S, wt in ((A, 1.), (B, .02)) if hold else ((A, 1 - u), (B, u)):
        mx, my, k = back(D, S['i'] @ m, S['f'], g); c = cv2.remap(S['c'], mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); lo, hi = cv2.remap(S['za'], mx, my, cv2.INTER_NEAREST), cv2.remap(S['zb'], mx, my, cv2.INTER_NEAREST)
        ok = ((k > lo * .975) & (k < hi * 1.025) & (mx > -.6) & (my > -.6) & (mx < w - .4) & (my < h - .4)).astype(np.float32); ok = cv2.GaussianBlur(cv2.erode(ok, np.ones((3, 3))), (0, 0), 1.) + 1e-4; q = (wt * ok + 1e-5)[..., None]; num = num + q * c; den = den + q; any_ = np.maximum(any_, ok)
    if holes is not None: holes.append(float((any_ < .3).mean()))
    return np.clip(num / den, 0, 255)
if __name__ == '__main__':
    import sys, time
    d, a, b, t = sys.argv[1], *map(int, sys.argv[2:5]); A, B, T = [load(f'{d}/{i:05d}') for i in (a, b, t)]; H = []; make(A, B, T['m'], T['f'], .5); s = time.time(); r = make(A, B, T['m'], T['f'], (t - a) / (b - a), H); e = np.abs(r - T['c']).mean(2); print('time', round(time.time() - s, 2), 'mean error', e.mean().round(2), '99%', np.percentile(e, 99).round(1), 'holes', H, 'keys differ', np.abs(A['c'] - T['c']).mean().round(2)); cv2.imwrite(sys.argv[5], np.vstack([np.hstack([T['c'], r]), np.hstack([np.repeat(np.clip(e * 4, 0, 255)[..., None], 3, 2), A['c']])]))
