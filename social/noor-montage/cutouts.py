"""Scissor cut-outs from public domain museum photographs. Smithsonian Open Access (CC0): Bell telephone 1876, coffee pots, fork, knife, skeleton clock. The Met (public domain): pocket watch 187193."""
import sys; sys.path.insert(0, '/tmp/art'); from cut import mask; import cv2, numpy as np
O = '/tmp/art/obj/'
J = dict(watch=('187193', (.05, .10, .90, .86), 1000), phone=('phone', None, 1300), pot=('pot2', None, 1100), silver=('pot3', None, 1100), fork=('fork', None, 1300), clock=('ck1', None, 1200), knife=('knife', (.305, .06, .395, .95), 1300))
for k, (f, b, h) in J.items():
    im = cv2.imread(O + f + '.jpg'); H, W = im.shape[:2]
    if b: im = im[int(b[1] * H):int(b[3] * H), int(b[0] * W):int(b[2] * W)]
    s = 1400 / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); m = np.clip((mask(im) - .4) / .3, 0, 1); n, L, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); m *= cv2.dilate((L == 1 + np.argmax(st[1:, 4])).astype(np.uint8), np.ones((5, 5)))
    ys, xs = np.nonzero(m > .5); a, c, p, q = max(ys.min() - 4, 0), ys.max() + 5, max(xs.min() - 4, 0), xs.max() + 5; im, m = im[a:c, p:q], m[a:c, p:q]; s = h / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); m = cv2.resize(m, im.shape[1::-1]); cv2.imwrite(f'cut/{k}.png', np.dstack([im, (m * 255).astype(np.uint8)])); print(k, im.shape)
