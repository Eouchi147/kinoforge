"""plates.py <book> [names] : the empty places of a book's paintings (the figures taken out, the holes filled with the painting's own crayon).
The paintings and everything made from them stay outside the public repo: $STORY/<book>/. List of places: films/<book>-plates.py, P = {name: dict(f=painting, rm=[cut names], box=[(x0,y0,x1,y1)], poly=[[(x,y)..]], to={name or index: (dx,dy)}, up=px added at the top, grow=px)}"""
import sys, os, json, numpy as np, cv2
ROOT = os.environ.get('STORY', '/home/user/build/story'); HERE = os.path.dirname(os.path.abspath(__file__))
def best(im, hole, allh, bad, maxy=90):
    """the shift (dx, dy) whose copy of the painting fits best round the hole"""
    k = 6; h, w = im.shape[:2]; s = cv2.resize(cv2.GaussianBlur(im, (0, 0), 4), (w // k, h // k), interpolation=cv2.INTER_AREA).astype(np.float32); m = cv2.resize(hole, (w // k, h // k), interpolation=cv2.INTER_AREA) > 20; A = cv2.resize(allh, (w // k, h // k), interpolation=cv2.INTER_AREA) > 20; V = A | (cv2.resize(bad, (w // k, h // k), interpolation=cv2.INTER_AREA) > 20)
    d_y = .18
    if not m.any(): return (0, 0, 0)
    ring = cv2.dilate(m.astype(np.uint8), np.ones((9, 9))).astype(bool) & ~A; ys, xs = np.where(m); ry, rx = np.where(ring); H, W = m.shape; B = (1e9, 0, 0)
    for dy in range(-maxy // k, maxy // k + 1):
        for dx in range(-W + 4, W - 4):
            X = xs + dx; Y = ys + dy
            if X.min() < 1 or X.max() > W - 2 or Y.min() < 1 or Y.max() > H - 2 or V[Y, X].any(): continue
            a, b = ry + dy, rx + dx; ok = (a >= 0) & (a < H) & (b >= 0) & (b < W); ok[ok] &= ~A[a[ok], b[ok]]
            if ok.sum() < .6 * len(ok): continue
            d = np.abs(s[a[ok], b[ok]] - s[ry[ok], rx[ok]]).mean() + .012 * abs(dx) + d_y * abs(dy)
            if d < B[0]: B = (d, dx * k, dy * k)
    return B
def strokes(im, b, h, w):
    """the crayon strokes of a clean piece b, without its colour, laid over h x w"""
    x0, y0, x1, y1 = b; q = im[y0:y1, x0:x1].astype(np.float32); q = np.clip(q - cv2.GaussianBlur(q, (0, 0), 14), -45, 45); R = np.hstack([q, q[:, ::-1]]) if q.shape[1] < w else q; R = np.vstack([R[::-1], R]); return np.tile(R, (h // R.shape[0] + 2, w // R.shape[1] + 2, 1))[-h:, :w]
def plate(book, name, d, J):
    BK = os.path.join(os.environ.get('BOOKS', '/home/user/build/books'), book); S = f'{ROOT}/{book}'; im = cv2.imread(f'{BK}/{d["f"]}'); h, w = im.shape[:2]; holes = {}
    for n in d.get('rm', []):
        c = J[n]; a = cv2.imread(f'{S}/cut/{n}.png', -1)[:, :, 3]; m = np.zeros((h, w), np.uint8); m[c['y']:c['y'] + c['h'], c['x']:c['x'] + c['w']] = (a > 12) * 255; g = d.get('grow', 9); holes[n] = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * g + 1, 2 * g + 1)))
    for i, b in enumerate(d.get('box', [])): m = np.zeros((h, w), np.uint8); cv2.rectangle(m, b[:2], b[2:], 255, -1); holes[i] = m
    for i, q in enumerate(d.get('poly', [])): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array(q, np.int32)], 255); holes[f'p{i}'] = m
    left = np.zeros((h, w), np.uint8)
    for m in holes.values(): left |= m
    bad = np.zeros((h, w), np.uint8)
    for b in d.get('avoid', []): cv2.rectangle(bad, b[:2], b[2:], 255, -1)
    G = d.get('grid', 0); work = []
    for n in d.get('order', list(holes)):
        m = holes[n]; g = d.get('grids', {}).get(n, G)
        if not g: work.append((n, m)); continue
        ys, xs = np.where(m); T = []
        for y in range(ys.min(), ys.max() + 1, g):
            for x in range(xs.min(), xs.max() + 1, g): t = np.zeros_like(m); t[y:y + g, x:x + g] = m[y:y + g, x:x + g]; T += [t] if t.any() else []
        todo = T; rest = m.copy()
        while todo:  # the piece with the most painting round it comes first
            sc = []
            for t in todo: r = cv2.dilate(t[::4, ::4], np.ones((9, 9))) > 0; sc.append(((rest[::4, ::4] == 0) & r).sum() / max(1, r.sum()))
            i = int(np.argmax(sc)); work.append((n, todo[i])); rest &= ~todo[i]; todo = todo[:i] + todo[i + 1:]
    done = np.zeros((h, w), np.uint8)
    for n, m in work:
        t = d.get('to', {}).get(n)
        if n in d.get('plain', []):  # a plain wall over a floor: every row takes its colour from the wall left and right of the hole, the strokes from the clean piece
            ok = ((left | bad) == 0).astype(np.float32); f = im.astype(np.float32); q = lambda z: cv2.GaussianBlur(z, (0, 0), sigmaX=d.get('wide', 110), sigmaY=1.6); low = q(f * ok[..., None]) / (q(ok)[..., None] + 1e-4); fill = np.clip(low + strokes(im, d['sky'], h, w), 0, 255); al = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))).astype(np.float32) / 255, (0, 0), 3)[..., None]; im = np.clip(f * (1 - al) + fill * al, 0, 255).astype(np.uint8); done |= m; continue
        if t is None:
            e, dx, dy = best(im, m, left, bad, d.get('maxy', 90))
            if not G or e > 30: print(' ', name, n, 'fit %.1f' % e, dx, dy, flush=True)
        else: dx, dy = t
        if dx == dy == 0: im = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA); left &= ~m; continue
        src = cv2.warpAffine(im, np.float32([[1, 0, -dx], [0, 1, -dy]]), (w, h), borderMode=cv2.BORDER_REFLECT); ys, xs = np.where(m); edge = xs.min() < 3 or ys.min() < 3 or xs.max() > w - 4 or ys.max() > h - 4
        # only the low colours are matched to what is round the hole, the strokes come from the copy
        no = cv2.warpAffine(left | bad, np.float32([[1, 0, -dx], [0, 1, -dy]]), (w, h), borderMode=cv2.BORDER_CONSTANT, borderValue=255); ok = (cv2.dilate(m, np.ones((61, 61))) > 0) & (left == 0) & (cv2.dilate(no, np.ones((5, 5))) == 0); diff = (im.astype(np.float32) - src) * ok[..., None]; W = ok.astype(np.float32); acc = np.zeros_like(diff); ww = np.zeros_like(W)
        for sg in (12, 30, 80, 200):
            k = max(1, int(sg // 6)); q = lambda z: cv2.resize(cv2.GaussianBlur(cv2.resize(z, (w // k, h // k), interpolation=cv2.INTER_AREA), (0, 0), sg / k), (w, h)); b = q(W); D = q(diff); u = (1 - np.clip(ww, 0, 1)) * np.clip(b * 6, 0, 1); acc += np.clip(D / (b[..., None] + 1e-4), -38, 38) * u[..., None]; ww += u
        fill = np.clip(src + acc * d.get('match', .9), 0, 255); al = cv2.GaussianBlur(cv2.dilate(m, np.ones((7, 7))).astype(np.float32) / 255, (0, 0), 2.5)[..., None]; im = np.clip(im * (1 - al) + fill * al, 0, 255).astype(np.uint8); left &= ~m
    left &= ~done; up = d.get('up', 0)
    if up:  # more sky or wall above the painting, room for the words: its colours go straight up, the strokes come from a clean piece (sky)
        e = d.get('skip', 16); im = im[e:]; R = strokes(cv2.imread(f'{BK}/{d["skyof"]}'), (0, 16, 2048, 330), up, w) if d.get('skyof') else strokes(im, d['sky'], up, w)
        row = im[:10].astype(np.float32).mean(0, keepdims=True); soft = cv2.GaussianBlur(row, (0, 0), 40); hard = cv2.GaussianBlur(row, (0, 0), 1.3); kp = np.zeros((1, w, 1), np.float32)
        for x0, x1 in d.get('keep', []): kp[:, x0:x1] = 1
        if d.get('keep'):  # what is kept upright must not stain the sky beside it
            o = 1 - kp[0, :, 0]; q = lambda z: cv2.GaussianBlur(z, (0, 0), 40); soft = (q((row * (1 - kp))) / (q(o[None])[..., None] + 1e-4))
        row = soft * (1 - kp) + hard * kp; low = np.repeat(row, up, 0)
        top = low + R; v = np.linspace(0, 1, 60)[:, None, None]; J2 = im[:60].astype(np.float32); im = im.astype(np.float32); im[:60] = ((row + R[-60:][::-1]) * (1 - v) + J2 * v) * (1 - kp) + J2 * kp
        im = np.clip(np.vstack([top, im]), 0, 255).astype(np.uint8)
    if d.get('trim'): im = im[:-d['trim']]
    for poly, (x0, y0, x1, y1), edge, col in d.get('mend', []):   # a place inside one thing filled with a clean piece of the same thing, and its edge drawn again with the crayon
        a = im[y0:y1, x0:x1]; a = np.hstack([a, a[:, ::-1]]); a = np.vstack([a, a[::-1]]); P = np.int32(poly); u, v = P.min(0); r, b = P.max(0) + 1; t = np.tile(a, (-(-(b - v) // a.shape[0]) + 1, -(-(r - u) // a.shape[1]) + 1, 1))[:b - v, :r - u].astype(np.float32); m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [P], 1); m = cv2.GaussianBlur(m, (0, 0), 2)[v:b, u:r, None]; im[v:b, u:r] = im[v:b, u:r] * (1 - m) + t * m
        k = np.zeros(im.shape[:2], np.float32); rg = np.random.default_rng(1); e = np.float32(edge); n = 40; q = e[0] + (e[1] - e[0]) * np.linspace(0, 1, n)[:, None] + rg.normal(0, .7, (n, 2)); cv2.polylines(k, [np.int32(q * 16)], False, 1, 4, cv2.LINE_AA, 4); k = cv2.GaussianBlur(k, (0, 0), 1)[..., None] * .8; im = np.clip(im * (1 - k) + np.float32(col) * k, 0, 255).astype(im.dtype)
    cv2.imwrite(f'{S}/plate/{name}.png', im); return im
if __name__ == '__main__':
    book = sys.argv[1]; exec(open(f'{HERE}/films/{book}-plates.py').read()); J = json.load(open(f'{ROOT}/{book}/cut/cuts.json')); os.makedirs(f'{ROOT}/{book}/plate', exist_ok=True)
    from multiprocessing import Pool
    N = sys.argv[2:] or list(P)
    with Pool(4) as p: p.starmap(plate, [(book, n, P[n], J) for n in N])
