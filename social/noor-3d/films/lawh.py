"""Learning boards of wood and the page of a scholar, as pictures: python3 lawh.py <folder with the words of lawh.mjs> writes films/leaves/lawh1-6.jpg and mulk.jpg. The words are ink that was written, washed off and written again."""
import os, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); cloud = lambda h, w, k, r: cv2.resize(r.normal(size=(max(3, h // k), max(3, w // k))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
def ink(D, n, W, Ht, box, r, soft=.9):
    a = 1 - cv2.imread(f'{D}/{n}.png', 0).astype(np.float32) / 255; ys, xs = np.where(a > .3); a = a[ys.min():ys.max() + 1, :]; x0, y0, x1, y1 = [int(v) for v in (box[0] * W, box[1] * Ht, box[2] * W, box[3] * Ht)]; k = min((x1 - x0) / a.shape[1], (y1 - y0) / a.shape[0]); a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); A = np.zeros((Ht, W), np.float32); ox = x0 + (x1 - x0 - a.shape[1]) // 2; A[y0:y0 + a.shape[0], ox:ox + a.shape[1]] = a
    Y, X = np.mgrid[0:Ht, 0:W].astype(np.float32); A = cv2.remap(A, X + cloud(Ht, W, 170, r) * 2.2, Y + cloud(Ht, W, 150, r) * 2.2, cv2.INTER_LINEAR); return cv2.GaussianBlur(A, (0, 0), soft)
ONLY = [int(a) for a in sys.argv[2:]]  # python3 lawh.py <folder> 7: this board alone
def main(D):
    wood = cv2.imread(H + '/../assets/wood_table_001/diff.jpg')[..., ::-1].astype(np.float32)
    for i in ONLY or range(1, 8):
        r = np.random.default_rng(i); W, Ht = 900, 1500; s = wood.shape[0]; k = .42; w = cv2.resize(wood[int(r.uniform(0, .3) * s):, int(r.uniform(0, .5) * s):][:int(s * .7), :int(s * k)], (W, Ht)); w = w / w.mean((0, 1)); g = w.mean(2, keepdims=True); w = np.clip(1 + (g * .75 + w * .25 - 1) * .42, .62, 1.3) * np.array([(196, 156, 104), (178, 136, 88), (206, 170, 120), (188, 148, 96), (170, 128, 82), (200, 160, 112), (190, 150, 100)][i - 1], np.float32)
        A = ink(D, f'lawh{i}', W, Ht, (.09, .17, .91, .93), r, .7); worn = np.clip(.93 + .13 * cloud(Ht, W, 60, r), .45, 1); old = np.clip(np.roll(A, (int(r.uniform(18, 40)), 21), (0, 1)), 0, 1) * .10; grey = np.clip(.5 + .5 * cloud(Ht, W, 200, r), 0, 1) * .16; w = w * (1 - grey[..., None]) + np.array((206, 196, 176), np.float32) * grey[..., None]; w *= (1 - old)[..., None]; A = (A * worn)[..., None]; cv2.imwrite(f'{H}/leaves/lawh{i}.jpg', np.clip(w * (1 - A) + np.array((34, 24, 18)) * A, 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
    if ONLY: return
    r = np.random.default_rng(9); W, Ht = 1240, 1560; b = np.array((222, 204, 166), np.float32) * (1 + .035 * cloud(Ht, W, 260, r) + .025 * cloud(Ht, W, 40, r) + .02 * r.normal(size=(Ht, W)))[..., None]; Y, X = np.mgrid[0:Ht, 0:W].astype(np.float32); d = np.minimum(np.minimum(X, W - X), np.minimum(Y, Ht - Y)) / W; b *= (1 - .28 * np.clip(1 - d / (.06 + .02 * cloud(Ht, W, 110, r)), 0, 1) ** 1.6)[..., None]
    cv2.imwrite(f'{H}/leaves/blank.jpg', np.clip(b, 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 86]); A = ink(D, 'mulk', W, Ht, (.12, .09, .88, .94), r, .8); A = (A * np.clip(.88 + .16 * cloud(Ht, W, 50, r), .4, 1))[..., None]; cv2.imwrite(f'{H}/leaves/mulk.jpg', np.clip(b * (1 - A) + np.array((58, 36, 20)) * A, 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
if __name__ == '__main__': main(sys.argv[1])
