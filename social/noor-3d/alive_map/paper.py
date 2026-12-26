"""Turns real heights (AWS terrain tiles, zoom 8, saved by /tmp/gettiles.py) into the old map: python3 paper.py h.npy -> land.npz (heights), map.jpg (colours), fine.jpg (fine relief)"""
import sys, numpy as np, cv2
from scipy import ndimage as nd
H = np.load(sys.argv[1]).astype(np.float32); h, w = H.shape; g = np.random.default_rng(4)
def fr(sx, seed, o=5):
    r = np.random.default_rng(seed); z = np.zeros((h, w), np.float32); a = 1.
    for i in range(o): c = r.normal(size=(max(3, h // sx + 3), max(3, w // sx + 3))).astype(np.float32); z += a * cv2.resize(c, (w, h), interpolation=cv2.INTER_CUBIC); a *= .55; sx = max(2, sx // 2)
    return z / z.std()
L = cv2.GaussianBlur(H, (0, 0), 1.2); sea = L < 0; lb, n = nd.label(sea); e = np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]])); sz = np.bincount(lb.ravel()); keep = np.zeros(n + 1, bool); keep[e] = sz[e] > 9000; keep[0] = False; sea = keep[lb]  # only the seas: no dry hollows below their level
yy, xx = np.mgrid[0:h, 0:w]; lon = 25.3125 + xx / w * 28.125; sea |= (L < -418) & (lon > 35.2) & (lon < 35.8)  # the Dead Sea
lb, n = nd.label(~sea); sz = np.bincount(lb.ravel()); small = sz < 260; small[0] = False; sea |= small[lb]; land = ~sea  # and no crumbs of islands
E = np.clip(L, 0, 2600) / 2600; st = np.array([0, .10, .28, .55, 1.]); C = np.array([[232, 212, 170], [222, 194, 146], [204, 166, 114], [170, 124, 80], [128, 88, 58]], np.float32); col = np.stack([np.interp(E, st, C[:, i]) for i in range(3)], -1)
n1, n2 = fr(420, 1), fr(24, 2, 3); col *= (1 + .035 * n1 + .022 * n2)[..., None]
d = cv2.distanceTransform(sea.astype(np.uint8), cv2.DIST_L2, 5); S = np.array([74, 104, 98], np.float32) * (1 + .05 * n1 + .02 * n2)[..., None]; S += np.clip(1 - d / 90, 0, 1)[..., None] ** 1.5 * np.array([70, 62, 44])
for k, q in enumerate((7, 16, 27, 40, 55, 72)): S -= (np.exp(-((d - q - .8 * n2) / .95) ** 2) * (.55 - .075 * k))[..., None] * np.array([58, 60, 54])
m = cv2.GaussianBlur(land.astype(np.float32), (0, 0), .9)[..., None]; out = S * (1 - m) + col * m; edge = np.exp(-((cv2.distanceTransform(land.astype(np.uint8), cv2.DIST_L2, 5) - 1.2) / 1.3) ** 2) * land; out *= (1 - .62 * edge)[..., None]
for a, vert in ((.335, 1), (.655, 1), (.42, 0), (.74, 0)):  # where the map was folded
    x = (np.arange(w) - a * w if vert else np.arange(h) - a * h); q = np.exp(-(x / 2.2) ** 2) * .10 + np.exp(-(x / 26) ** 2) * .05; out *= 1 - (q[None, :, None] if vert else q[:, None, None])
cv2.imwrite('map.jpg', np.clip(out, 0, 255).astype(np.uint8)[..., ::-1], [1, 88]); f = np.where(land, L, 0); f = f - cv2.GaussianBlur(f, (0, 0), 14); cv2.imwrite('fine.jpg', np.clip(128 + f / 5 + 2 * n2, 0, 255).astype(np.uint8), [1, 88])
Z = cv2.resize(np.where(land, np.clip(L, 0, 4000), 0), (w * 9 // 32, h * 9 // 32), interpolation=cv2.INTER_AREA); np.savez_compressed('land.npz', z=Z.astype(np.int16)); print(Z.max(), sea.mean())
