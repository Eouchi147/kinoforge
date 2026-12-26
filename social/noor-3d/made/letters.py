"""python3 letters.py : draws the outlines of the letters that the films cut out of metal or wood into letters.json (needs raqm for Arabic; run it here, not on the farm)."""
import io, json, os
import cv2, numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); F = H + '/../../noor-films/fonts/'
WANT = json.load(open(H + '/letters-want.json')); out = {}
def ttf(n):
    if n == 'amiri': return open(H + '/../assets/rasm/Amiri.ttf', 'rb').read()
    f = TTFont(F + dict(young='YoungSerif-latin', news='Newsreader-latin')[n] + '.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); return b.getvalue()
fonts = {n: ImageFont.truetype(io.BytesIO(ttf(n)), 600) for n in {w.split('|')[0] for w in WANT}}
for w in WANT:
    n, t = w.split('|'); f = fonts[n]; kw = dict(direction='rtl', language='ar') if n == 'amiri' else {}; x0, y0, x1, y1 = f.getbbox(t, anchor='ls', **kw); im = Image.new('L', (x1 - x0 + 40, y1 - y0 + 40)); ImageDraw.Draw(im).text((20 - x0, 20 - y0), t, 255, font=f, anchor='ls', **kw)
    a = cv2.GaussianBlur(np.asarray(im), (0, 0), 1.6); c, _ = cv2.findContours((a > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); L = []
    for q in c:
        if len(q) < 24: continue
        q = q[:, 0].astype(float); k = np.array([1, 2, 3, 2, 1]) / 9; q = np.stack([np.convolve(np.r_[q[-2:, i], q[:, i], q[:2, i]], k, 'valid') for i in (0, 1)], 1); p = cv2.approxPolyDP(q.astype(np.float32)[:, None], .55, True)[:, 0]; L.append([[round((x - 20 + x0) / 600, 4), round(-(y - 20 + y0) / 600, 4)] for x, y in p.tolist()])
    mx = max(x for l in L for x, _ in l); mn = min(x for l in L for x, _ in l); out[w] = dict(w=round(mx - mn, 4), loops=[[[round(x - mn, 4), y] for x, y in l] for l in L])
json.dump(out, open(H + '/letters.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(out), 'words', os.path.getsize(H + '/letters.json') // 1024, 'KB')
