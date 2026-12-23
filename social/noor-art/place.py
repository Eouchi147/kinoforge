"""Things that must be exact are set in code over a painted background, never left to the picture model: the Kaaba, a glass bead. Also removes stray signature marks.
Usage: python3 place.py kaaba <background id> <out id> [x y scale turn] | bead <background id> <out id> x y radius [string top y] [shadow] | clean <id> x0 y0 x1 y1 (fractions)"""
import sys, os
import numpy as np, cv2
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pics'); rd = lambda n, f=1: cv2.imread(f'{P}/{n}.webp', f)
def save(n, im, dep=None):
    cv2.imwrite(f'{P}/{n}.webp', im, [cv2.IMWRITE_WEBP_QUALITY, 90])
    if dep is not None: cv2.imwrite(f'{P}/{n}.depth.webp', dep, [cv2.IMWRITE_WEBP_QUALITY, 92])
def over(im, col, a): return (im * (1 - a[..., None]) + col * a[..., None])
def kaaba(bg, out, cx=.5, base=.72, scale=.5, turn=38.):
    """Real proportions: 11.0 by 12.9 m, 13.1 m high, a low marble base, black cloth, gold band a third from the top, golden door raised above the floor."""
    im = rd(bg).astype(np.float32); H, W = im.shape[:2]; dep = rd(bg + '.depth', 0); k = dep.shape[0] / H; S = 2; night = im.mean() < 85
    th = np.radians(turn); a, b, h = 12.9, 11.0, 13.1; D = 46.; eye = 5.2; f = scale * W * D / 17.
    def pj(x, y, z):  # x along the short face, y along the long face, z up; the near corner is at the origin
        X = x * np.cos(th) - y * np.sin(th); Y = x * np.sin(th) + y * np.cos(th); d = D + Y; return [cx * W + f * X / d, base * H - f * (z - eye) / d - f * eye / D]
    def tex(face, n=1100):  # one wall as a flat picture, then set in perspective
        L = a if face == 0 else b; w = int(n * L / h); t = np.zeros((n, w, 3), np.float32); y = np.linspace(0, 1, n)[:, None]; x = np.linspace(0, 1, w)[None]
        lit = (.105 if face == 0 else .045) * (1.0 - .35 * y) + .02; fold = 1 + .16 * np.sin(x * 74 + 1.5 * np.sin(y * 5)) * (.25 + .75 * y) + .08 * np.sin(x * 171)
        base_c = np.array([44, 34, 28], np.float32) if not night else np.array([52, 36, 24], np.float32); t[:] = base_c * (lit * 9 * fold)[..., None]
        gold = np.array([70, 176, 226], np.float32); g2 = np.array([38, 112, 164], np.float32); br = 1.0 if face == 0 else .62
        def band(y0, y1, c, orn=False):
            i, j = int(y0 * n), int(y1 * n); s = t[i:j]; yy = np.linspace(-1, 1, j - i)[:, None]; v = br * (1.08 - .22 * yy ** 2) * (1 + .05 * np.sin(x * 74))
            m = np.ones_like(v + x) if not orn else None
            if orn:  # an abstract woven pattern, never letters
                u = x * L * 1.15; q = np.abs((u % 1) - .5) * 2; r = np.abs(yy); m = .45 + .55 * ((np.abs(q - r) < .16) | ((q ** 2 + r ** 2) < .1))
            s[:] = (c * v[..., None]) * m[..., None]
        band(.235, .30, gold, True); band(.225, .235, gold); band(.30, .31, gold); band(.055, .062, g2)
        for c in np.arange(.5, L / 1.9):  # small lozenges under the band
            px, py = int((c * 1.9 / L) * w), int(.36 * n)
            if px < w - 20: cv2.fillPoly(t, [np.array([[px - 15, py], [px, py - 15], [px + 15, py], [px, py + 15]])], (g2 * br).tolist(), cv2.LINE_AA)
        if face == 0:  # the door, near the corner of the Black Stone, 2.1 m above the ground
            x0, x1 = int(2.0 / L * w), int(3.9 / L * w); y1, y0 = int((1 - 2.1 / h) * n), int((1 - 5.3 / h) * n); cv2.rectangle(t, (x0 - 10, y0 - 14), (x1 + 10, y1), (g2 * .9).tolist(), -1, cv2.LINE_AA); cv2.rectangle(t, (x0, y0), (x1, y1), (gold * .95).tolist(), -1)
            cv2.line(t, ((x0 + x1) // 2, y0), ((x0 + x1) // 2, y1), (g2 * .7).tolist(), 4, cv2.LINE_AA)
            for r in range(3):
                for q in (0, 1): c0 = x0 + 12 + q * (x1 - x0) // 2; yy0 = y0 + 14 + r * (y1 - y0) // 3; cv2.rectangle(t, (c0, yy0), (c0 + (x1 - x0) // 2 - 24, yy0 + (y1 - y0) // 3 - 24), (g2 * .95).tolist(), 4, cv2.LINE_AA)
        j = int((1 - .62 / h) * n); t[j:] = (np.array([205, 214, 222], np.float32) if not night else np.array([140, 128, 120], np.float32)) * (br * .95)  # marble foot
        return t
    F = [np.float32([pj(a, 0, h), pj(0, 0, h), pj(0, 0, 0), pj(a, 0, 0)]), np.float32([pj(0, 0, h), pj(0, b, h), pj(0, b, 0), pj(0, 0, 0)])]
    # shadow and a soft reflection on the floor
    left, right, foot = F[0][3], F[1][2], F[0][2]
    sh = np.zeros((H, W), np.float32); back = pj(a, b, 0); cv2.fillPoly(sh, [np.int32([left, foot, right, back])], 1.); wide = int(W * .03) * 2 + 1; soft = cv2.GaussianBlur(cv2.dilate(sh, np.ones((9, 9))), (wide, wide), 0); long = cv2.GaussianBlur(np.roll(cv2.dilate(sh, np.ones((3, int(W * .16)))), int(H * .012), 0), (wide * 2 + 1,) * 2, 0)
    im *= (1 - .5 * np.clip(soft, 0, 1) - .25 * np.clip(long, 0, 1))[..., None]; Q = np.zeros((H, W), np.float32)
    for q, quad in enumerate(F):
        # order the wall so that its left edge in the picture is its left edge on the texture
        t = tex(q); n, w = t.shape[:2]; src = np.float32([[0, 0], [w, 0], [w, n], [0, n]]); quad = quad if quad[0][0] < quad[1][0] else quad[[1, 0, 3, 2]]
        M = cv2.getPerspectiveTransform(src, quad * S); lay = cv2.warpPerspective(t, M, (W * S, H * S), flags=cv2.INTER_AREA); m = cv2.warpPerspective(np.ones((n, w), np.float32), M, (W * S, H * S))
        mir = quad.copy(); lo = quad[[3, 2]]; mir[0] = lo[0] + (lo[0] - quad[0]) * [1, 1]; mir[1] = lo[1] + (lo[1] - quad[1]) * [1, 1]; Mr = cv2.getPerspectiveTransform(src, np.float32(mir)); rl = cv2.warpPerspective(t, Mr, (W, H)); rm = cv2.warpPerspective(np.tile((np.linspace(0, 1, n) ** 3)[:, None], (1, w)).astype(np.float32), Mr, (W, H)); im = over(im, cv2.GaussianBlur(rl, (25, 25), 0), cv2.GaussianBlur(rm, (25, 25), 0) * .38)
        lay = cv2.resize(lay, (W, H), interpolation=cv2.INTER_AREA); m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA); im = over(im, lay, m); Q = np.maximum(Q, m)
    c = np.array(pj(0, 0, 1.3)); u = abs(pj(0, 0, 1.8)[1] - pj(0, 0, .8)[1])  # the Black Stone in its silver frame, at the near corner
    for q, col in [(.62, (196, 204, 210)), (.36, (30, 24, 22))]: g = np.zeros((H, W), np.float32); cv2.ellipse(g, (int(c[0]), int(c[1])), (int(u * q * .8), int(u * q)), 0, 0, 360, 1., -1, cv2.LINE_AA); im = over(im, np.array(col, np.float32) * (.75 if night else 1), g)
    sky = cv2.GaussianBlur(im, (0, 0), 60); rim = np.clip(Q - cv2.GaussianBlur(Q, (0, 0), 5), 0, 1) * 1.4; im += sky * rim[..., None] * .35  # the sky's light along the edges
    d = cv2.resize(Q, (dep.shape[1], dep.shape[0])); near = dep[min(dep.shape[0] - 1, int(foot[1] * k)), int(cx * W * k)]; dep = (dep * (1 - d) + float(near) * d).astype(np.uint8); save(out, np.clip(im, 0, 255).astype(np.uint8), dep)
def bead(bg, out, x, y, r, top=None, shade=.6):
    im = rd(bg).astype(np.float32); H, W = im.shape[:2]; dep = rd(bg + '.depth', 0); c = np.array([x * W, y * H]); R = r * W; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(xx - c[0], yy - c[1]); e = lambda q: np.clip(q - d + .5, 0, 1)
    sh = np.clip(1 - np.hypot(xx - c[0] - R * .28, yy - c[1] - R * .34) / (R * 1.25), 0, 1) ** .7; im *= (1 - shade * sh)[..., None]; t = int((top if top is not None else 0) * H)
    cv2.line(im, (int(c[0]), t), (int(c[0]), int(c[1] - R * .9)), (120, 140, 150), max(3, int(R * .045)), cv2.LINE_AA); cv2.line(im, (int(c[0] - R * .02), t), (int(c[0] - R * .02), int(c[1] - R * .9)), (170, 195, 205), 2, cv2.LINE_AA)
    for q, col in [(1, (120, 44, 14)), (.62, (238, 236, 230)), (.42, (214, 150, 58)), (.22, (28, 14, 8))]: im = over(im, np.array(col, np.float32), e(R * q))
    u = np.clip(1 - np.hypot(xx - c[0] + R * .38, yy - c[1] + R * .42) / (R * .5), 0, 1) ** 2; edge = np.clip((d - R * .72) / (R * .28), 0, 1) * e(R); im *= (1 - .45 * edge)[..., None]; im += (u * e(R) * 120)[..., None]; g = np.exp(-((d - R * .9) / (R * .035)) ** 2) * (yy > c[1]) * (xx > c[0]); im += (g * 90)[..., None]
    dd = cv2.resize(e(R), (dep.shape[1], dep.shape[0])); dep = np.clip(dep + dd * 25, 0, 255).astype(np.uint8); save(out, np.clip(im, 0, 255).astype(np.uint8), dep)
def clean(n, x0, y0, x1, y1):
    im = rd(n); H, W = im.shape[:2]; m = np.zeros((H, W), np.uint8); m[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = 255; g = cv2.inpaint(im, m, 15, cv2.INPAINT_TELEA).astype(np.float32); s = cv2.GaussianBlur(m, (0, 0), 6)[..., None] / 255.; b = cv2.GaussianBlur(g, (0, 0), 6) + np.random.default_rng(3).normal(0, 1.6, im.shape); save(n, np.clip(im * (1 - s) + b * s, 0, 255).astype(np.uint8))
c, *r = sys.argv[1:]; {'kaaba': kaaba, 'bead': bead, 'clean': clean}[c](*[float(v) if v.replace('.', '', 1).replace('-', '').isdigit() else v for v in r])
