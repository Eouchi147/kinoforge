"""pen.py: the brush and the pen. Takes what shoot.py filmed (light, distance, direction, which thing is where) and inks it: solid blacks with dry brush edges, hatching in the half light, lines that swell on the dark side."""
import functools, math
import numpy as np, cv2, OpenEXR
f32 = np.float32
GROUND, STONE, COAT, DARK, TONGUE, LEATHER, WATER, FAR, WOOD = range(1, 10)
def read(p):
    f = OpenEXR.File(str(p)); r = {}
    for q in f.parts:
        n = q.name().split('.')[-1]; c = [v.pixels for v in q.channels.values()]; r[n] = np.dstack(c).astype(f32) if len(c) > 1 else c[0].astype(f32)
    return r
@functools.lru_cache(None)
def streak(w, h, ang, long, thin, seed):
    """dry brush: noise drawn out along one direction, evenly spread over 0..1"""
    g = np.random.default_rng(seed); d = int(math.hypot(w, h)) + 8; a = cv2.GaussianBlur(g.normal(0, 1, (d, d)).astype(f32), (0, 0), sigmaX=long, sigmaY=thin) / 1.; b = cv2.GaussianBlur(g.normal(0, 1, (d, d)).astype(f32), (0, 0), sigmaX=long * 3, sigmaY=thin * 3.2); a = a / a.std() + .7 * b / b.std()
    M = cv2.getRotationMatrix2D((d / 2, d / 2), ang, 1); a = cv2.warpAffine(a, M, (d, d), borderMode=cv2.BORDER_REFLECT)[(d - h) // 2:(d - h) // 2 + h, (d - w) // 2:(d - w) // 2 + w]; a = a / a.std(); return (.5 * (1 + np.tanh(a * .88))).astype(f32)
@functools.lru_cache(None)
def wave(w, h, s, seed): g = np.random.default_rng(seed); a = cv2.resize(cv2.GaussianBlur(g.normal(0, 1, (h // 8 + 2, w // 8 + 2)).astype(f32), (0, 0), s / 8), (w, h), interpolation=cv2.INTER_CUBIC); return a / a.std()
@functools.lru_cache(None)
def mesh(w, h): y, x = np.mgrid[0:h, 0:w].astype(f32); return x, y
def hatch(w, h, ang, pitch, seed, wob=2.6):
    x, y = mesh(w, h); a = math.radians(ang); u = (-x * math.sin(a) + y * math.cos(a) + wob * wave(w, h, 70, seed)) / pitch; return np.abs(u - np.round(u)) * 2  # 0 on the line, 1 between two
def ink(R, k=2, boil=0, ref=.40, ang=58, sky='brush', horizon=None, black=.15, half=.60, line=1., power=3.2, pitch=9.5):
    """gives (ink 0..1, id picture, paper light) at k times the size of the filmed picture"""
    h, w = R['Depth.Z' if 'Depth.Z' in R else 'Depth'].shape; Z = R['Depth']; I = np.rint(R['Object Index']).astype(np.uint8); al = R['Combined'][..., 3]; N = R['Normal']; I[al < .5] = 0; W, H = w * k, h * k; u = w / 1000 * k  # u: how many pixels one unit of a 1000 wide panel has
    T = R['Diffuse Direct'].mean(-1) * R['Diffuse Color'].mean(-1) / (power / math.pi * ref * .92); m = I == WATER; T = np.where(m, np.clip(.72 + 7. * (N[..., 0] * .8 - N[..., 1] * .6) + .5 * (T - .5), 0, 1.3), T); T = cv2.resize(cv2.GaussianBlur(np.minimum(T, 1.6), (0, 0), .55), (W, H), interpolation=cv2.INTER_CUBIC); J = cv2.resize(I, (W, H), interpolation=cv2.INTER_NEAREST); A = cv2.resize(al, (W, H), interpolation=cv2.INTER_CUBIC)
    s = streak(W, H, ang, 34 * u / 2, 1.15 * u, 11); e = cv2.resize(cv2.GaussianBlur(T, (0, 0), 5 * u), (W, H)); c = np.zeros((H, W), f32); soft = lambda d, g: np.clip(.5 + d / g, 0, 1)
    solid = soft(black + .30 * (s - .5) * (.35 + e) + .012 * wave(W, H, 9, 3 + boil) - T, .05)
    v = hatch(W, H, ang + 180, pitch * u, 5 + boil); fat = np.clip((half - T) / (half - black * .4), 0, 1) ** .8 * .95; c = soft(fat * (.72 + .56 * s) - v, .22) * (fat > .06)
    v2 = hatch(W, H, ang - 62, pitch * 1.15 * u, 8 + boil); fat2 = np.clip((half * .52 - T) / (half * .4), 0, 1) * .75; c = np.maximum(c, soft(fat2 * (.72 + .56 * s) - v2, .22) * (fat2 > .06)); c = np.maximum(c, solid); c[J == 0] = 0
    if sky != 'paper':
        x, y = mesh(W, H); hz = (horizon if horizon is not None else .45) * H; q = streak(W, H, -4, 150 * u / 2, 2.6 * u, 31); f = np.clip((1 - y / hz) * 2.7 + .06 + .14 * wave(W, H, 160, 77) * np.clip(y / hz * 2 - 1, 0, 1), 0, 1.2) if sky == 'brush' else np.full((H, W), 1.2, f32); c = np.where(J == 0, soft(f - q, .10), c)
    # lines: where one thing ends, where it passes in front of itself, where it folds
    E = np.zeros((h, w), f32); Zs = np.minimum(Z, 1e4)
    for dy, dx in ((0, 1), (1, 0)):
        a, b = np.s_[dy:h - dy or None, dx:w - dx or None], np.s_[2 * dy:, 2 * dx:]; m = np.s_[:h - 2 * dy or None, :w - 2 * dx or None]; o = I[b] != I[m]; z = np.abs(Zs[b] + Zs[m] - 2 * Zs[a]) / Zs[a]; n = 1 - (N[b] * N[m]).sum(-1); g = np.where(I[a] == GROUND, .3, 1.); E[a] = np.maximum(E[a], np.maximum(o * 1., np.maximum(np.clip(z * 55 - .5, 0, 1) * g, np.clip(n * 1.5 - .75, 0, .8) * (I[a] == STONE))))
    d = cv2.GaussianBlur(cv2.distanceTransform((cv2.resize(cv2.GaussianBlur(E, (0, 0), .75), (W, H), interpolation=cv2.INTER_CUBIC) < .30).astype(np.uint8), cv2.DIST_L2, 5), (0, 0), 1.1) - .45; dark = np.clip(1.15 - cv2.GaussianBlur(T, (0, 0), 6 * u), 0, 1); far = np.clip(6 / np.maximum(cv2.resize(cv2.erode(np.where(al > .5, Zs, 1e4).astype(f32), np.ones((5, 5))), (W, H), interpolation=cv2.INTER_NEAREST), 1), .25, 1)
    L = soft((.5 + 1.9 * dark + .55 * wave(W, H, 26, 21 + boil)) * u * line * far - d, 1.2); deep = cv2.GaussianBlur(solid * (J > 0), (0, 0), 7 * u) > .93  # inside a solid black the line is left white, as a pen would leave it
    rev = soft((.45 + .75 * wave(W, H, 34, 41 + boil)) * u * line * far - d, 1.2) * deep * (np.isin(J, (STONE, COAT, LEATHER, TONGUE)) | (J >= 10)); c = np.where(deep, np.minimum(c, 1 - rev), np.maximum(c, L)); c[cv2.dilate((J == WOOD).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0; return np.clip(c, 0, 1), J, T
def keep(src, dst, w, boil, **kw):
    """inks one filmed picture and stores it: red = ink, green = water"""
    c, J, T = ink(read(src), boil=boil, **kw); h = round(c.shape[0] * w / c.shape[1]); f = lambda a: cv2.resize(a.astype(f32), (w, h), interpolation=cv2.INTER_AREA); m = f(cv2.dilate((J == WATER).astype(np.uint8), np.ones((3, 3), np.uint8))); cv2.imwrite(str(dst), (np.dstack([0 * m, m, f(c)]) * 255).astype(np.uint8))
