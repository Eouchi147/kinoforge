"""wordbox.py <film> <folder of pages q-NN.png> : where every printed word stands on the pages (found in the picture itself, the book's pages are pictures) -> $STORY/<book>/<film>-words.json   {page: [[word, x0, x1, baseline], ...]} in parts of the page"""
import json, os, re, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.environ.get('STORY', '/home/user/build/story'); name, pages = sys.argv[1:3]; m = {}; exec(open(f'{HERE}/films/{name}.py').read(), m); out = {}; shots = []
for p, blocks in m['PAGES'].items():
    im = cv2.imread(f'{pages}/q-{p:02d}.png'); H = im.shape[0]; k = H / 400; out[p] = []; draw = im.copy()
    for (x0, y0, x1, y1), text in blocks:
        a = im[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)].astype(np.float32); g = a.mean(2); bg = np.median(g); light = bg > 140; lines = text.split('|'); n = len(lines)
        base = cv2.GaussianBlur(cv2.medianBlur(g.astype(np.uint8), 41).astype(np.float32), (0, 0), 6); d = (base - g) if light else (g - base); t = (d > max(38, min(62 if light else 75, .5 * np.percentile(d, 98.5)))).astype(np.uint8)
        if not light: t &= (a.min(2) > 120).astype(np.uint8)   # the words are cream, lamps and stars are yellow or small
        nc, lab, st, _ = cv2.connectedComponentsWithStats(t); keep = np.zeros(nc, bool); keep[1:] = (st[1:, 4] > 14) & (st[1:, 3] < 14 * k * (2 if n == 1 else 1.2)); t = keep[lab].astype(np.uint8)
        # rows: n bands of writing, found by the best even-tempered split of the row profile
        r = t.sum(1).astype(float); rr = np.convolve(r, np.ones(5) / 5, 'same'); on = rr > max(3, .06 * rr.max()); seg = []; i = 0
        while i < len(on):
            if on[i]:
                j = i
                while j < len(on) and on[j]: j += 1
                seg.append([i, j]); i = j
            i += 1
        while len(seg) > n:   # dots, commas and quotation marks belong to the nearest row
            gaps = [seg[q + 1][0] - seg[q][1] for q in range(len(seg) - 1)]; q = int(np.argmin(gaps)); seg[q][1] = seg[q + 1][1]; del seg[q + 1]
        if not seg: print('by hand:', p, text); out[p] += [[wd, *b] for wd, b in zip(text.replace('|', ' ').split(), m['HAND'][p])]; continue
        while len(seg) < n:
            q = max(range(len(seg)), key=lambda q: seg[q][1] - seg[q][0]); u, v = seg[q]; h = v - u; c = u + int(h * .3) + int(np.argmin(rr[u + int(h * .3):u + int(h * .7)])); seg[q] = [u, c]; seg.insert(q + 1, [c, v])
        for (u, v), line in zip(seg, lines):
            w = line.split(); c = t[u:v].sum(0) > 0; xs = np.flatnonzero(c); xs = xs if len(xs) else np.array([0, 1]); gaps = [(xs[q + 1] - xs[q], xs[q], xs[q + 1]) for q in range(len(xs) - 1) if xs[q + 1] - xs[q] > 2]; cut = sorted(sorted(gaps, reverse=True)[:len(w) - 1], key=lambda z: z[1]); e = [xs[0]] + [z for _, l, r_ in cut for z in (l, r_)] + [xs[-1]]
            small = min([z[0] for z in cut], default=99); rest = max([z[0] for z in gaps if z not in cut], default=0); rows = t[u:v].sum(1); cum = np.cumsum(rows) / rows.sum(); b = u + int(np.searchsorted(cum, .9))
            if small < rest * 1.15 or len(cut) < len(w) - 1: print('?', p, line, 'word gap', small, 'letter gap', rest)
            for q, wd in enumerate(w): X0, X1 = e[2 * q] + x0 * k, e[2 * q + 1] + x0 * k; B = b + y0 * k; out[p].append([wd, round(X0 / H, 4), round(X1 / H, 4), round(B / H, 4)]); cv2.line(draw, (int(X0), int(B + 9)), (int(X1), int(B + 9)), (0, 160, 255) if q % 2 else (60, 60, 230), 6)
    shots.append(cv2.resize(draw, (480, 480), interpolation=cv2.INTER_AREA))
json.dump(out, open(f'{ROOT}/{m["BOOK"]}/{name}-words.json', 'w')); shots += [np.zeros_like(shots[0])] * (-len(shots) % 6)
if len(sys.argv) > 3: cv2.imwrite(sys.argv[3], np.vstack([np.hstack(shots[i:i + 6]) for i in range(0, len(shots), 6)]), [1, 85])
print(sum(map(len, out.values())), 'words')
