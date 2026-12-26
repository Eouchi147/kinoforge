"""Makkah in its dry valley, about the year 600, from above the roofs: the first picture of the market scene."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive_market'))
SHOTS = [dict(name='city', dur=3.5)]
SETTINGS = {'samples': 24, 'look': 'AgX - Medium High Contrast', 'exposure': .15, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}
def build(bpy, ctx):
    import set as M, town as T
    m = M.City(sky=(.16, .36, .72), skyp=1.15); m.S.append(M.Doves(24, (-46, -40, 13), (6, -30, 19), 3.5, 2.6, 1.25)); T.haze(**m.air); T.finish(); return dict(m=m, cam=m.K.cam(29))
def frame(bpy, ctx, st, i, t):
    u = t / 3.5; e = .85 * u + .15 * u * u * (3 - 2 * u); mix = lambda a, b: tuple(p + (q - p) * e for p, q in zip(a, b)); a = (mix((-33.5, -67, 9.2), (-27, -58, 15.5)), mix((2, -4, 4.4), (3, 0, 2.2))); st['m'].K.look(st['cam'], *a); st['m'].set(t + 1.5, a[0])
