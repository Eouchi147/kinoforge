"""The cover of a story film: one of its own pictures without the film's words, its title large in the same hand.   cover.py <film> <second> "My mother is a *burglar" "the Arabic" <out.jpg> [size] [top] [ink] [drop]
drop = the picture slides down by so many points, its own sky grows above it, so that the title lies on nobody.
Everything stays between y 240 and 1680, the part a profile page shows."""
import sys
import cv2, numpy as np
import crayon as C
def main(film, sec, title, ar, out, size=150, top=290, ink=None, drop=0):
    f = C.Film(film); t = float(sec); i, (a, fn, o), b = f.shot(t); F = C.Frame(f.art, t, f); F.s = t - a; F.d = b - a; F.p = F.s / F.d; fn(F); F.done(words=False); d = int(drop)
    if d: F.im = np.concatenate([F.im[1:d + 1][::-1], F.im[:-d]])
    n = next((k for k, L in enumerate(f.L) if L['a'] - .1 <= t < L['off']), 0); w = C.Words({'show': [[x, 0] for x in title.split()], 'ar': ar, 'a': 0}, (ink if ink != '-' else None) or f.m.INKS.get(n + 1, f.m.INKS.get(0, 'night')), size=int(size), top=int(top), wide=900); w.draw(F, 9)
    cv2.imwrite(out, np.clip(F.im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
if __name__ == '__main__': main(*sys.argv[1:])
