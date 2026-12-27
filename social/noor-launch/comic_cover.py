"""python3 comic_cover.py <out folder> <film>=<film.mp4>@<second>[:<y1>][:<words in the spot colour>] ... : covers of What Would You Do?, in the letters of the comic itself.
The words of the page are painted out down to y1 (their ground is plain ink or plain paper), and the cover's words from the script stand there: Anton capitals, large, inside the middle 3:4 that a profile page shows."""
import json, re, subprocess, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent; C = H.parent / 'noor-comic'; PAPER, INK = (246, 240, 224), (36, 38, 28)
def spot(f): return tuple(int(x, 16) for x in re.findall('..', re.search(r"SPOT\s*=\s*'#?(\w{6})", (C / f'films/{f}.py').read_text())[1])) if (C / f'films/{f}.py').exists() and 'SPOT' in (C / f'films/{f}.py').read_text() else (47, 158, 166)
SAW = '\ufdfa'
def runs(x, k):
    """the pieces of a line with their letters: Anton, and the blessing after the Prophet's name in Amiri"""
    return [(q, ImageFont.truetype(str(C.parent / 'noor-story/Amiri-Bold.ttf') if q == SAW else str(C / 'Anton.ttf'), int(k * (.95 if q == SAW else 1)))) for q in re.split(f'({SAW})', x) if q]
def wide(x, k): return sum(f.getlength(q) for q, f in runs(x, k))
def fit(text, w, h, big=236, small=96):
    """the largest letters: one to four lines, no line wider than w, all of them together no higher than h"""
    ws = text.split(' '); best = None
    for n in range(1, 5):
        for m in range(1 << (len(ws) - 1)):
            if bin(m).count('1') != n - 1: continue
            L, c = [], [ws[0]]
            for i, x in enumerate(ws[1:]):
                if m >> i & 1: L.append(' '.join(c)); c = [x]
                else: c.append(x)
            L.append(' '.join(c)); k = min(big, 100 * w / max(wide(x, 100) for x in L), h / (n * 1.13)); q = k - 14 * (max(map(len, L)) - min(map(len, L))) / max(map(len, L)) + 12 * sum(bool(re.search(r'[.,?]$', a)) for a in L[:-1])
            if best is None or q > best[0]: best = (q, L, int(k))
    return best[1], max(small, best[2])
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for j in sys.argv[2:]:
    film, rest = j.split('=', 1); src, at = rest.rsplit('@', 1); at, y1, hot = (at.split(':') + ['', ''])[:3]; y1 = int(y1 or 480); name = film.split('-', 1)[1]
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', at, '-i', src, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; I = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).copy()
    t = json.loads((H.parent / f'noor-films/scripts/{film}.json').read_text()); L, k = fit(re.sub(r'THE PROPHET(?! \ufdfa)', 'THE PROPHET ' + SAW, t['cover'].upper().replace('\u2019', "'")), 900, 372); y = 246; end = int(y + len(L) * k * 1.13 - .13 * k)
    X0, X1, Y0 = 60, 1020, 52; z = I[Y0:y1, X0:X1].astype(np.int16); lum = z.mean(2); dark = np.median(lum) < 128; med = np.median(z.reshape(-1, 3), 0); m = (np.abs(lum - med.mean()) > 16).astype(np.uint8); m = cv2.dilate(m, np.ones((7, 7), np.uint8))[..., None]
    r = np.random.default_rng(5); I[Y0:y1, X0:X1] = np.clip(np.where(m, med + r.normal(0, 2.2, z.shape[:2])[..., None], z), 0, 255).astype(np.uint8)
    if dark:  # the ink runs down behind the last line and ends in splashes, as on the page
        a, b = min(y1, end) - 60, end + 150; n = sum(q * cv2.resize(r.normal(0, 1, (int((b - a) / w) + 2, int((X1 - X0) / (w * 1.7)) + 2)), (X1 - X0, b - a), interpolation=cv2.INTER_CUBIC) for q, w in ((.55, 26), (.35, 11), (.25, 5))); v = (np.arange(a, b)[:, None] - end - 34) / 95; k_ = (n * .42 > v) & (v < 1.1); I[a:b, X0:X1][k_] = np.clip(med + r.normal(0, 2.2, k_.sum())[:, None], 0, 255).astype(np.uint8)
    im = Image.fromarray(I); d = ImageDraw.Draw(im); col = PAPER if dark else INK; sp = np.array(spot(name), float)
    while dark and sp @ (.3, .59, .11) < 118: sp = sp * .92 + np.array(PAPER) * .08
    sp = tuple(int(x) for x in sp)
    for x in L:
        u = 540 - wide(x, k) / 2
        for part in re.split(f'({re.escape(hot.upper())})' if hot else r'(\0)', x):
            for q, g in runs(part, k): d.text((u, y + (k * .86 if q == SAW else 0)), q, font=g, fill=sp if hot and part == hot.upper() else col, anchor='ls' if q == SAW else 'lt'); u += g.getlength(q)
        y += k * 1.13
    im.save(out / f'{film}.jpg', quality=93); print(film, '|', ' / '.join(L), k, 'ends', round(y), 'dark' if dark else 'light')
