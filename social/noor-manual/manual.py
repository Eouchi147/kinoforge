#!/usr/bin/env python3
"""manual.py: Show Me How, a printed manual that moves. Every step is one panel of a folded sheet; the sheet unfolds to the next step.
  manual.py films/<film>.py <out.mp4> [first last]     manual.py films/<film>.py still <sheet.jpg> <second> ...
A film gives TOTAL, STEPS = [(second it is open, function(panel, seconds since then)), ...] and BACK (when the sheet folds back to its cover)."""
import importlib.util, pathlib, subprocess, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'noor-films')); from clock import clock, LONGER
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from body import *
from draw import *
W, HT, SS, FPS = 1080, 1920, 2, 30
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], f32)
INK, SAGE, GOLD, RED, SEA, PAPER = (hexa(c) for c in ('#353914', '#8A8B4C', '#EDAD33', '#B5432A', '#8DB4B0', '#F6EEDC')); SKIN, WHITE = hexa('#F0C98C'), hexa('#FFFBF1')
MAT, MAT2, THING, THING2 = 9, 10, 11, 12
FILL = {HEAD: SKIN, HAND: SKIN, FOOT: SKIN, HAIR: INK, SHIRT: WHITE, PANTS: SAGE, MAT: GOLD, MAT2: WHITE, THING: WHITE, THING2: SAGE}; DOT = {HEAD: GOLD, HAND: GOLD, FOOT: GOLD, HAIR: INK, SHIRT: SAGE, PANTS: INK, MAT: RED, MAT2: GOLD, THING: SAGE, THING2: INK}
QUIET = [(HEAD, HEAD), (MAT, MAT), (HAIR, HAIR)]  # pairs of parts with no line between them
LIGHT = unit((-.45, -.35, .82)); rng = np.random.default_rng(4)
def cloud(w, h, s): return cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(f32), (0, 0), s) * s * 3.5
GRAIN = (1 + .012 * cloud(W, HT, .7) + .010 * cloud(W, HT, 2.5) + .006 * cv2.resize(cloud(W // 8, HT // 8, 5), (W, HT)))[..., None]; WEAR = np.clip(.955 + .03 * cloud(W, HT, 1.1), .82, 1)[..., None]
SHEET = PAPER * GRAIN; TABLE = hexa('#4C5022') * (1 + .03 * cloud(W, HT, 1.) + .02 * cloud(W, HT, 3.))[..., None] * (1.06 - .5 * np.hypot(*np.meshgrid(np.linspace(-.6, .6, W), np.linspace(-.8, .8, HT))) ** 2)[..., None]; TABLE = TABLE.astype(f32)
@__import__('functools').lru_cache(None)
def font(n, size, wght): f = ImageFont.truetype(str(H / n), size); f.set_variation_by_axes([wght]); return f
class View:
    """a drawing camera without perspective. az 0 looks at the face, 90 has the person facing left; at: which point (metres) sits at xy on the panel"""
    def __init__(s, az, el, scale, at, xy):
        a, e = np.radians(az), np.radians(el); s.f = np.array([-np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), -np.sin(e)]); s.r = np.array([np.cos(a), np.sin(a), 0]); s.u = np.cross(s.r, s.f); s.k, s.at, s.xy, s.el = scale, np.asarray(at, float), xy, e
    def __call__(s, p): d = np.asarray(p, float) - s.at; return np.stack([s.xy[0] + d @ s.r * s.k, s.xy[1] - d @ s.u * s.k, d @ s.f * s.k], -1)
class Panel:
    def __init__(s): s.C = SHEET.copy(); s.flush()
    def flush(s): s.Z = np.full((HT * SS, W * SS), 1e9); s.I = np.zeros((HT * SS, W * SS), np.uint8); s.S = np.zeros((HT * SS, W * SS), f32); s.used = False
    def mesh(s, view, v, T, part, field=None, alt=0, N=None, shade=None, near=0.):
        q = view(v) * SS; q[:, 2] -= near * view.k * SS; sh = np.full(len(v), .8, f32) if shade is None and N is None else (N @ LIGHT if shade is None else shade).astype(f32); raster(q, T, part, sh, s.Z, s.I, s.S, np.full(len(v), -1, f32) if field is None else field, alt); s.used = True
    def person(s, P, view):
        for m in P.meshes: v = P.shape(m); n = normals(v, m.Q); n = n * np.where(n @ view.f > .15, -1, 1)[:, None]; s.mesh(view, v, m.T, m.part, m.field, m.alt, n, np.full(len(v), .75) if m.part == HEAD else None, .04 if m.part == SHIRT else 0)
    def box(s, view, c, size, part, top=None):
        c, h = np.asarray(c, float), np.asarray(size, float) / 2
        for ax in range(3):
            for sg in (-1, 1):
                n = np.zeros(3); n[ax] = sg
                if n @ view.f > 0: continue
                a, b = [i for i in range(3) if i != ax]; v = np.array([c + n * h + np.eye(3)[a] * i * h[a] + np.eye(3)[b] * j * h[b] for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); s.mesh(view, v, np.array([[0, 1, 2], [0, 2, 3]], np.int32), top if top and ax == 2 else part, shade=np.full(4, n @ LIGHT))
    def flat(s, view, pts, z, part):
        """a flat shape lying on a level surface"""
        v = np.array([(x, y, z) for x, y in pts], float); c = v.mean(0); v = np.vstack([v, c]); n = len(pts); s.mesh(view, v, np.array([[i, (i + 1) % n, n] for i in range(n)], np.int32), part, shade=np.full(n + 1, .85))
    def press(s, outer=5.2, inner=3.3, jump=.011, k=600, only=None, alpha=1., pitch=10.):
        """prints what was drawn: flat colour, dots for the shade, ink lines. only: just the lines, in this colour"""
        if not s.used or not (s.I[::4, ::4] > 0).any(): return s.flush() or s  # nothing big enough to print (a tick at the very start of its stroke)
        ys, xs = np.where(s.I[::4, ::4] > 0); p = 32; y0, y1, x0, x1 = max(ys.min() * 4 - p, 0) // 4 * 4, min(ys.max() * 4 + p, HT * SS) // 4 * 4, max(xs.min() * 4 - p, 0) // 4 * 4, min(xs.max() * 4 + p, W * SS) // 4 * 4; q = np.s_[y0:y1, x0:x1]; Z, I, S = s.Z[q], s.I[q], s.S[q]
        quiet = np.zeros((16, 16), bool)
        for a, b in QUIET: quiet[a, b] = quiet[b, a] = 1
        E = edges(np.ascontiguousarray(Z), np.ascontiguousarray(I), quiet, jump * k * SS); n, lab, st, _ = cv2.connectedComponentsWithStats((E > 0).astype(np.uint8), connectivity=8); E[(st[:, 4] < 70)[lab]] = 0
        L = ink(E, outer * SS, inner * SS); small = lambda a: cv2.resize(a, ((x1 - x0) // SS, (y1 - y0) // SS), interpolation=cv2.INTER_AREA); r = np.s_[y0 // SS:y1 // SS, x0 // SS:x1 // SS]
        if only is None:
            col = np.zeros((256, 3), f32); dot = np.zeros((256, 3), f32)
            for i in FILL: col[i], dot[i] = FILL[i], DOT[i]
            D = dots(np.clip((.52 - S) * .62, 0, .62).astype(f32) * (I != HEAD) * (I != HAIR), pitch * SS, 45, (x0, y0)); F = col[I] * (1 - D[..., None]) + dot[I] * D[..., None]; m = (I > 0).astype(f32); M = np.float32([[1, 0, 1.4 * SS], [0, 1, 1.1 * SS]]); F = cv2.warpAffine(F * m[..., None], M, (F.shape[1], F.shape[0])); m = cv2.warpAffine(m, M, (F.shape[1], F.shape[0])); F, m = small(F), small(m)[..., None]; s.C[r] = s.C[r] * (1 - m) + F * GRAIN[r] * m
        L = small(L)[..., None] * WEAR[r] * alpha; s.C[r] = s.C[r] * (1 - L) + (INK if only is None else only) * L; s.flush(); return s
    def stamp(s, mask, col, at=(0, 0), alpha=1.):
        """a grey mask (0..255, at twice the size) printed in one ink, its corner at a point of the panel"""
        m = cv2.resize(mask, (mask.shape[1] // SS, mask.shape[0] // SS), interpolation=cv2.INTER_AREA).astype(f32)[..., None] / 255; x, y = int(at[0]), int(at[1]); h, w = m.shape[:2]; a, b, c, d = max(y, 0), min(y + h, HT), max(x, 0), min(x + w, W); r = np.s_[a:b, c:d]; m = m[a - y:b - y, c - x:d - x] * WEAR[r] * alpha; s.C[r] = s.C[r] * (1 - m) + col * m; return s
    def line(s, pts, w, col=INK, k=1., dash=None, head=0, alpha=1.):
        """a pen line through points; k = how much of it is drawn; dash = (on, off); head = size of the arrow head"""
        P = np.asarray(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = d[-1] * float(np.clip(k, 0, 1))
        if L < 2: return s
        at = lambda t: np.stack([np.interp(t, d, P[:, i]) for i in (0, 1)], -1); m = np.zeros((HT * SS, W * SS), np.uint8); end = L - (head * .8 if head else 0); a = 0.
        while a < end:
            b = min(a + dash[0], end) if dash else end; q = at(np.linspace(a, b, max(int((b - a) / 4), 2))); cv2.polylines(m, [np.int32(q * SS * 8)], False, 255, int(w * SS), cv2.LINE_AA, 3); a = b + (dash[1] if dash else 1)
        if head and L > head: t = at(L); u = unit(t - at(L - head)); n = np.array([-u[1], u[0]]); cv2.fillPoly(m, [np.int32(np.array([t, t - u * head + n * head * .62, t - u * head - n * head * .62]) * SS * 8)], 255, cv2.LINE_AA, 3)
        return s.stamp(m, col, alpha=alpha)
    def text(s, txt, xy, size, col=INK, wght=800, ar=False, anchor='la', lead=1.08, alpha=1., fnt=None):
        """lines split by |"""
        f = font(fnt or ('Kufi.ttf' if ar else 'Overpass.ttf'), size * SS, wght) if fnt is None else ImageFont.truetype(str(H / fnt), size * SS); m = Image.new('L', (W * SS, HT * SS)); d = ImageDraw.Draw(m)
        for i, l in enumerate(txt.split('|')):
            x, y = xy[0] * SS, (xy[1] + i * size * lead) * SS; kw = dict(direction='rtl', language='ar') if ar else {}
            if 'ﷺ' in l and not ar:
                g = ImageFont.truetype(str(H / '../noor-story/Amiri-Bold.ttf'), int(size * SS * 1.05)); a, b = l.split('ﷺ'); y += f.getmetrics()[0]; d.text((x, y), a, font=f, fill=255, anchor='ls'); x += f.getlength(a); d.text((x, y), 'ﷺ', font=g, fill=255, anchor='ls'); d.text((x + g.getlength('ﷺ'), y), b, font=f, fill=255, anchor='ls')
            else: d.text((x, y), l, font=f, fill=255, anchor=anchor, **kw)
        return s.stamp(np.array(m), col, alpha=alpha)
    def disc(s, xy, r, col, txt=None, tcol=PAPER, size=None):
        m = np.zeros((HT * SS, W * SS), np.uint8); cv2.circle(m, (int(xy[0] * SS * 8), int(xy[1] * SS * 8)), int(r * SS * 8), 255, -1, cv2.LINE_AA, 3); s.stamp(m, col); return s.text(txt, (xy[0], xy[1] + r * .06), size or int(r * 1.15), tcol, 900, anchor='mm') if txt else s
    def tick(s, xy, r, k=1.): x, y = xy; return s.line([(x - r * .8, y + r * .05), (x - r * .2, y + r * .62), (x + r * .85, y - r * .62)], r * .34, SAGE, k)
    def cross(s, xy, r, k=1.): x, y = xy; s.line([(x - r * .6, y - r * .6), (x + r * .6, y + r * .6)], r * .34, RED, k * 2); return s.line([(x + r * .6, y - r * .6), (x - r * .6, y + r * .6)], r * .34, RED, k * 2 - 1)
def carpet(p, view, z, y=(-1.0, .32), half=.36):
    """the prayer mat under the feet, an arch woven at its far end"""
    c = (0, sum(y) / 2, z - .008); s = (2 * half, y[1] - y[0], .016); p.box(view, c, s, MAT); a, b = y; r = lambda e: [(-half + e, a + e), (half - e, a + e), (half - e, b - e), (-half + e, b - e)]; p.flat(view, r(.045), z + .0015, MAT2); p.flat(view, r(.065), z + .003, MAT)
    t = np.linspace(0, 1, 14); q = [(half - .13 - (half - .13) * u ** 1.0, a + .30 - .16 * np.sin(u * np.pi / 2) - .03 * u ** 6) for u in t]; q = [(half - .13, b - .14)] + q + [(-x, w) for x, w in q[::-1][1:]] + [(-(half - .13), b - .14)]; p.flat(view, q, z + .0045, MAT2)
def warp(img, quad, out, light):
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, HT], [0, HT]]), np.float32(quad)); a = cv2.warpPerspective(img.astype(f32), M, (W, HT), flags=cv2.INTER_AREA if light < .5 else cv2.INTER_LINEAR); m = cv2.warpPerspective(np.ones((HT, W), f32), M, (W, HT))[..., None]; return out * (1 - m) + a * light * m
def fold(low, high, x, down):
    """x 0 = the upper panel fills the frame, 1 = the lower one does; the sheet opens along the crease between them"""
    if x <= 1e-4: return low
    if x >= 1 - 1e-4: return high
    out = TABLE.copy(); F = 2600.; y = HT * (1 - x); up = x * 62.; dn = (1 - x) * 78.; pr = lambda X, Y, Z: ((X - W / 2) * F / (F + Z) + W / 2, (Y - HT / 2) * F / (F + Z) + HT / 2)
    for img, a, s, lift in ((low, up, -1, 1.), (high, dn, 1, down)):
        t = np.radians(a); Y, Z = y + s * HT * np.cos(t), HT * np.sin(t) * (1 if lift > 0 else .25); e, c = (pr(0, Y, Z), pr(W, Y, Z)), (pr(0, y, 0), pr(W, y, 0)); quad = (*e, c[1], c[0]) if s < 0 else (*c, e[1], e[0]); out = warp(img, quad, out, 1 - .42 * np.sin(t))
    g = np.exp(-((np.arange(HT) - y) / 26.) ** 2)[:, None, None] * .16 * np.sin(np.pi * x); return out * (1 - g)
def load(p):
    sp = importlib.util.spec_from_file_location('film', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
class Film:
    def __init__(s, m): s.m, s.P, s.keep, s.move = m, getattr(m, 'BODY', Person)(), {}, getattr(m, 'MOVE', None) or (lambda a, b, x, n: fold(a, b, x, 1))  # a film may bring its own body and its own way to turn the page
    def panel(s, i, t):
        """the picture of panel i, t seconds after it opened; -1 is the cover"""
        if i < 0: k = ('cover',)
        else: a = s.m.STEPS[i][0]; z = (s.m.STEPS[i + 1][0] if i + 1 < len(s.m.STEPS) else s.m.BACK) - a; k = (i, round(min(max(t, 0), z), 3))
        if k not in s.keep:
            p = Panel(); s.m.COVER(p) if i < 0 else s.m.STEPS[i][1](p, k[1], s.P)
            for q in [q for q in s.keep if len(s.keep) > 14]: del s.keep[q]
            s.keep[k] = p.C
        return s.keep[k]
    def at(s, t):
        T = [a for a, _ in s.m.STEPS]; i = max([k for k, a in enumerate(T) if t >= a], default=0); G = getattr(s.m, 'TURN', .8)
        if t >= s.m.BACK:
            x = (len(T)) * (1 - float(ease((t - s.m.BACK) / s.m.HOME))) - 1; j = int(np.floor(x)); f = x - j; end = lambda n: s.panel(n, 99)
            return end(j) if f < 1e-4 else s.move(end(j), end(j + 1), f, j + 1)
        if i + 1 < len(T) and t > T[i + 1] - G / 2: n = i + 1
        else: n = i
        if n and abs(t - T[n]) <= G / 2: return s.move(s.panel(n - 1, t - T[n - 1]), s.panel(n, max(t - T[n] - G * .3, 0)), float(ease((t - T[n]) / G + .5)), n)
        return s.panel(i, t - T[i] - (G * .3 if i else 0))
    def frame(s, t):
        q = [s.at(t + d / FPS) for d in (np.linspace(0, .75, 9) if s.m.BACK < t < s.m.BACK + s.m.HOME else (0,))]; return np.clip(sum(q) / len(q), 0, 255).astype(np.uint8)
if __name__ == '__main__':
    sys.modules['manual'] = sys.modules['__main__']  # the films import this very press; a second copy would not see their colours (wet skin came out black)
    if sys.argv[2] == 'cover': import os, json; os.environ['COVER'] = json.load(open(H.parent / f'noor-films/scripts/how-{Path(sys.argv[1]).stem}.json'))['cover']; sys.argv[2] = 'one'
    m = load(sys.argv[1]); F = Film(m)
    if sys.argv[2] == 'still':
        im = [cv2.resize(F.frame(float(t)), (432, 768), interpolation=cv2.INTER_AREA) for t in sys.argv[4:]]; n = 5; im += [np.zeros_like(im[0])] * (-len(im) % n); Image.fromarray(np.vstack([np.hstack(im[i:i + n]) for i in range(0, len(im), n)])).save(sys.argv[3], quality=90)
    elif sys.argv[2] == 'one': Image.fromarray(F.frame(float(sys.argv[4]))).save(sys.argv[3], quality=93)
    else:
        a, b = (int(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (0, round((m.TOTAL + LONGER) * FPS)); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HT}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(F.frame(clock(i / FPS)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
