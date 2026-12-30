"""under.py films/<film>.py [out.jpg]: the small printed lines stand on their own strip of cloth (thread.py, sewnstrip), so they never lie over anything sewn. This looks where the strip hides least: for each line three moments,
how much of the ground right behind its letters is not plain cloth (light that fades softly does not count), at every height it may stand. films/<film>.y.json: {line: [height, 1]}. out.jpg shows the eight fullest places as they will look. Run it again when the film's camera, words or times change."""
import sys, os, json, subprocess, pathlib, importlib.util, numpy as np, cv2
from PIL import Image
film, out = pathlib.Path(sys.argv[1]).resolve(), (sys.argv[2] if len(sys.argv) > 2 else None); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.argv = ['thread.py', str(film), 'none']
import thread as H
f = film.with_suffix('.y.json'); f.unlink(missing_ok=True); sp = importlib.util.spec_from_file_location('film', film); F = importlib.util.module_from_spec(sp); sp.loader.exec_module(F); wk = F.T.work = F.work.begin(); cam = H.camera(F.CAM); T = F.T; S = {}; old = H.subtitle; YS = range(1144, 1431, 22)
def score(im, m, y0):
    y1, y2 = np.where(m.max(1) > .4)[0][[0, -1]]; a = m[y1:y2 + 1] > .4; R = im[y0 + y1:y0 + y2 + 1]
    a = cv2.dilate(a.astype(np.uint8), np.ones((15, 21), np.uint8)) > 0; return float((R[a] > 15).mean())
def sub(img, t, T_, *k, **q):
    im = img[1100:1800].astype(np.float32); im = np.abs(cv2.GaussianBlur(im, (0, 0), 4) - cv2.GaussianBlur(im, (0, 0), 38)).max(2); im = np.vstack([np.zeros((1100, im.shape[1]), np.float32), im, np.zeros((200, im.shape[1]), np.float32)]); r = old(img, t, T_, *k, **q); i = next(iter(H._sub), None)
    if i is not None: m, _, up = H._sub[i]; S['v'] = {y: score(im, m[..., 0], y + int(min(0, up))) for y in (*YS, 1408)}
    return r
F.subtitle = sub; n = film.stem; J = {}; P = []; last = 1408
for i, (a, b, en, *_) in enumerate(T.R):
    if i in T.sewn: continue
    if i in getattr(T, 'big', {}): J[i] = [T.big[i][0], 1]; continue
    b = min(b, T.R[i + 1][0] - .1 if i + 1 < len(T.R) else b); V = []
    for t in np.linspace(a + .15, max(a + .2, b - .12), 3):
        S.pop('v', 0); wk.upto(t); wk.alive(t); img = H.look(wk, cam, t); wk.rest(); img = F.over(img, t); V.append((S.get('v'), t, img))
    V = [v for v in V if v[0]]; w = lambda y: .7 * max(v[0][y] for v in V) + .3 * np.mean([v[0][y] for v in V])
    if not V: continue
    y = int(min(YS, key=lambda y: w(y) + abs(1408 - y) * .00016 + abs(y - last) * .0003)); J[i] = [y, 1]; last = y; P.append((w(y), max(V, key=lambda v: v[0][y])[1])); print(n, i, f'{w(1408):.2f} -> {w(y):.2f} at {y}', f'{a:.1f}-{b:.1f}', en[:50])
if J: f.write_text(json.dumps(J) + '\n')
print(n, len(J), 'of', len(T.R) - len(T.sewn), 'lines on a strip')
if out and P: subprocess.run([sys.executable, 'thread.py', str(film), 'still', out, *[f'{p[1]:.2f}' for p in sorted(P)[-8:]]], check=True)
