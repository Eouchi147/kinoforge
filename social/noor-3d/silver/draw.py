"""The world as al-Idrisi saw it, drawn again for the film by our own hand: south at the top, the sea all around, Africa reaching far to the east, mountains as coloured ridges, rivers in green. After his map of 1154, not a copy of any page. map(px) gives the coloured picture and a height for the silver."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None; H = os.path.dirname(os.path.abspath(__file__))
LON, LAT = (-24., 146.), (-14., 72.)
def noise(n, f, seed, oc=4):
    r = np.random.default_rng(seed); s = np.zeros((n, n)); a = 1.; t = 0
    for o in range(oc): k = max(2, int(f * 2 ** o)); q = Image.fromarray(r.random((k + 1, k + 1)).astype(np.float32)); s += a * np.asarray(q.resize((n, n), Image.BICUBIC)); t += a; a *= .5
    return s / t
def place(lon, lat):  # degrees -> the disc, -1..1; south up, so east is to the left
    x = -((lon - LON[0]) / (LON[1] - LON[0]) * 2 - 1); y = (lat - LAT[0]) / (LAT[1] - LAT[0]) * 2 - 1; x, y = x * .97, y * .97  # y grows to the north = down
    return x * math.sqrt(1 - y * y / 2), y * math.sqrt(1 - x * x / 2)
def land(n):
    e = np.asarray(Image.open(H + '/../assets/earth/day.jpg').convert('RGB').resize((2700, 1350), Image.LANCZOS)).astype(float); m = ((e[..., 2] < e[..., 0] * 1.25 + 14) | (e.sum(-1) > 300)).astype(np.float32); m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2.2))).astype(float) / 255
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); wob = .012; X = X + wob * (noise(n, 14, 1) - .5) * 2; Y = Y + wob * (noise(n, 14, 2) - .5) * 2; R = np.hypot(X, Y); a, b = X * X, Y * Y; s2 = 2 * math.sqrt(2); q = lambda v: np.sqrt(np.clip(v, 0, None)); u = .5 * q(2 + a - b + s2 * X) - .5 * q(2 + a - b - s2 * X); v = .5 * q(2 - a + b + s2 * Y) - .5 * q(2 - a + b - s2 * Y); u, v = u / .97, v / .97
    lon = LON[0] + (1 - u) / 2 * (LON[1] - LON[0]); lat = LAT[0] + (v + 1) / 2 * (LAT[1] - LAT[0]); i = np.clip(((90 - lat) / 180 * 1350).astype(int), 0, 1349); j = np.clip(((lon + 180) / 360 * 2700).astype(int), 0, 2699); L = m[i, j]
    south = np.clip((-4.5 + 3.5 * np.sin(lon / 13.) - lat) / 1.5, 0, 1) * np.clip((lon - 36) / 4, 0, 1) * np.clip((128 - lon) / 6, 0, 1); L = np.maximum(L, south); edge = .945 + .010 * (noise(n, 20, 5) - .5); L = L * np.clip((edge - R) / .012, 0, 1); L = np.asarray(Image.fromarray((np.clip(L, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(n / 700))).astype(float) / 255; return L > .5, R
RIV = [[(32, 2), (31, 8), (33, 15), (31, 19), (32.8, 24), (31, 29), (31.2, 31.4)], [(39, 39), (39, 36), (42, 34), (46, 31), (48.3, 30)], [(41, 38), (43, 36), (44.5, 33), (47.5, 31)], [(76, 32), (72, 31), (69, 27), (67.6, 24)], [(9, 48), (14, 48.3), (19, 47), (20.5, 44.6), (27, 44), (29.3, 45)], [(79, 30), (82, 26), (87, 25), (90, 22.6)], [(102, 34), (108, 38), (112, 36), (118, 37.5)], [(-8, 12), (-3, 16.5), (3, 13), (6, 5)], [(60, 40), (66, 41), (70, 38)], [(37, 56), (45, 56), (48, 51), (47.8, 46.3)], [(20, 6), (24, 2), (18, -4), (13, -6)]]
MTN = [[(-9, 30), (-4, 32), (2, 34), (9, 36)], [(6, 44.5), (9, 46.5), (14, 47)], [(41, 43), (45, 42.5), (48, 41)], [(72, 35), (80, 31), (88, 28), (95, 28)], [(36, 36), (42, 38), (47, 35), (52, 31), (57, 28)], [(-2, 42.8), (1, 42.5)], [(28, -1), (33, 1), (38, -1), (43, 0)], [(75, 42), (83, 43), (92, 46)], [(39, 21), (42, 17), (44, 14)], [(75, 18), (76, 12)], [(60, 54), (59, 60), (60, 65)], [(103, 27), (110, 26), (116, 27)], [(20, 42), (23, 41)]]
CITY = [(-3.7, 37.9), (13.4, 38.1), (29, 41), (31.2, 30.0), (39.8, 21.4), (39.6, 24.5), (44.4, 33.3), (36.3, 33.5), (35.2, 31.8), (67, 39.7), (51.4, 35.7), (77.2, 28.6), (113, 34.5), (118, 25), (12.5, 41.9), (2.3, 48.8), (-5, 34), (10.2, 36.8), (-3, 16.8), (45, 12.8), (72.6, 22.3), (30.5, 50.4), (-.1, 51.5)]
def curve(P, n=90):
    P = np.array(P, float); t = np.linspace(0, len(P) - 1, n); o = []
    for q in t: i = min(int(q), len(P) - 2); f = q - i; a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; o.append(.5 * ((2 * b) + (-a + c) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (-a + 3 * b - 3 * c + d) * f ** 3))
    return o
def world(n=2600):
    L, R = land(n); px = lambda p: ((p[0] + 1) / 2 * n, (p[1] + 1) / 2 * n); r = np.random.default_rng(6); s = n / 2600; tone = noise(n, 7, 9, 6)[..., None]; fine = noise(n, 180, 10, 3)[..., None]
    par = np.array((222, 198, 152.)) * (.86 + .22 * tone + .06 * (fine - .5)); sea = np.array((52, 92, 112.)) * (.82 + .34 * tone + .10 * (fine - .5)); C = np.where(L[..., None], np.array((226, 206, 160.)) * (.88 + .20 * tone + .06 * (fine - .5)), sea); hgt = L.astype(float) * .55
    im = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); hm = Image.fromarray((hgt * 255).astype(np.uint8)); hd = ImageDraw.Draw(hm); Lm = Image.fromarray((L * 255).astype(np.uint8)); wm = Image.new('L', (n, n), 0); wd = ImageDraw.Draw(wm)
    for k in range(int(n / (30 * s))): y = k * 30 * s; P = [(x, y + 6 * s * math.sin(x / (17 * s) + k * 1.7) + 9 * s * math.sin(x / (160 * s) + k * .4)) for x in np.arange(0, n + 1, 5 * s)]; wd.line(P, fill=150, width=max(1, int(2.6 * s)))
    wm = Image.fromarray((np.asarray(wm) * (~L)).astype(np.uint8)); im.paste((206, 220, 214), (0, 0), wm); e = np.asarray(Lm.filter(ImageFilter.GaussianBlur(3 * s))).astype(float) / 255; line = np.exp(-((e - .5) / .20) ** 2)[..., None]; im = Image.fromarray(np.clip(np.asarray(im) * (1 - line * .85) + np.array((58, 36, 20)) * line * .85, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for P in RIV: Q = [px(place(*q)) for q in curve(P)]; [d.line(Q, fill=c, width=int(w * s), joint='curve') for c, w in (((40, 62, 40), 13), ((92, 138, 92), 8))]; hd.line(Q, fill=60, width=int(9 * s))
    for i, P in enumerate(MTN):  # a chain of round humps, each its own colour
        Q = [px(place(*q)) for q in curve(P, 200)]; run = 0; last = Q[0]; j = 0; cols = ((158, 74, 48), (196, 146, 70), (110, 120, 70), (138, 90, 104))
        for q in Q:
            run += math.hypot(q[0] - last[0], q[1] - last[1]); last = q
            if run > 21 * s or q is Q[0]: run = 0; a = (17 + 5 * math.sin(j * 1.3 + i)) * s; c = cols[(i + j // 3) % 4]; d.ellipse((q[0] - a, q[1] - a, q[0] + a, q[1] + a), fill=c, outline=(66, 38, 22), width=max(1, int(3 * s))); b = a * .45; d.ellipse((q[0] - b, q[1] - b, q[0] + b, q[1] + b), fill=tuple(int(v * 1.22) for v in c)); hd.ellipse((q[0] - a, q[1] - a, q[0] + a, q[1] + a), fill=225); j += 1
    for q in CITY: x, y = px(place(*q)); a = 10 * s; [d.ellipse((x - a * k, y - a * k, x + a * k, y + a * k), fill=c) for k, c in ((1.5, (66, 38, 22)), (1.15, (226, 178, 74)), (.45, (120, 44, 30)))]; hd.ellipse((x - a, y - a, x + a, y + a), fill=250)
    A = np.asarray(im).astype(float); out = np.clip((R - .962) / .004, 0, 1)[..., None]; rg = np.exp(-((R - .962) / .0045) ** 2)[..., None] + np.exp(-((R - .982) / .0028) ** 2)[..., None]; A = A * (1 - out) + par * out; A = A * (1 - np.clip(rg, 0, 1) * .8) + np.array((120, 60, 34)) * np.clip(rg, 0, 1) * .8
    hh = np.asarray(hm.filter(ImageFilter.GaussianBlur(2.2 * s))).astype(float) / 255; w = np.asarray(wm.filter(ImageFilter.GaussianBlur(s))).astype(float) / 255 * .16; hh = np.maximum(hh, w) * (R < .955) + .8 * np.clip(rg[..., 0], 0, 1); return np.clip(A, 0, 255).astype(np.uint8), np.clip(hh, 0, 1)
if __name__ == '__main__': a, h = world(1300); Image.fromarray(np.hstack([a, (h[..., None] * 255).repeat(3, 2).astype(np.uint8)])).save(sys.argv[1])
