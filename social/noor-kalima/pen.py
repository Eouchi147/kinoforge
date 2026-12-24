"""The pen: in which order the ink of one Arabic word lands."""
import numpy as np, cv2

def order(m):
    """0..1 along the pen's way through one word; right to left, marks just after the letter under them"""
    n, L, st, _ = cv2.connectedComponentsWithStats((m > 90).astype(np.uint8), connectivity=8); big = max(st[i][4] for i in range(1, n)); out = np.full(m.shape, -1, np.float32); body, marks = [], []
    for i in range(1, n):
        (body if st[i][4] > .09 * big and st[i][3] > .28 * m.shape[0] or st[i][4] > .45 * big else marks).append(i)
    body.sort(key=lambda i: -(st[i][0] + st[i][2])); t = 0.; k3, kx = np.ones((3, 3), np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    for i in body:
        c = (L == i).astype(np.uint8); ys, xs = np.nonzero(c); j = np.argmax(xs - .8 * ys); f = np.zeros_like(c); f[ys[j], xs[j]] = 1; d = np.full(m.shape, -1, np.int32); d[f > 0] = 0; s = 0
        while True:
            s += 1; g = cv2.dilate(f, kx if s % 2 else k3) & c
            if not (g ^ f).any(): break
            d[(g ^ f) > 0] = s; f = g
        out[c > 0] = t + d[c > 0]; t += s * .92
    for i in marks:
        c = L == i; x = st[i][0] + st[i][2] / 2; near = out[:, max(0, int(x) - 8):int(x) + 9]; near = near[near >= 0]; b = (near.max() if len(near) else t) + .06 * t
        ys, xs = np.nonzero(c); out[c] = b + (xs.max() - xs) * 1.2
    return out / max(out.max(), 1)
