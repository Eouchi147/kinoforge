"""The way north on the old map (The Cave, 'She hires this young man to take her goods to the north'): a line runs from Makkah to Busra in Syria. The names are laid over it by the cut (anchors)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('roads', 'alive_roads/blender.py'); M, P, S_ = R.M, R.P, stage.soft; M.OLD = True; SHOTS = stage.shots('cave', 'map'); SETTINGS = R.SETTINGS; LINE4 = 3.3; WAY = [(39.83, 21.42), (39.35, 22.1), (38.95, 22.9), (38.78, 23.78), (38.5, 24.8), (38.35, 25.6), (37.95, 26.5), (37.3, 27.4), (36.57, 28.4), (36.1, 29.2), (35.75, 30.2), (35.95, 31.2), (36.48, 32.52)]
ROME = [(36.30, 36.25), (36.45, 35.7), (36.62, 35.1), (36.95, 34.72), (37.5, 34.52), (38.05, 34.45)]; PERSIA = [(47.2, 32.3), (45.9, 32.75), (44.6, 33.2), (43.1, 34.0), (41.7, 34.55), (40.4, 34.72), (39.2, 34.55), (38.35, 34.45)]  # the two armies come toward each other: from Antioch, and from the Persian capital on the Tigris (only roughly, as on every map of this war)
R.LINES[:] = [R.curve(L) for L in (WAY, PERSIA, ROME)]; M.ROAD = WAY; M.RS, M.RW = R.LINES[0][0], np.concatenate([l[1] for l in R.LINES])
POINTS = dict(makkah=(39.83, 21.42), madinah=(39.61, 24.47), syria=(36.48, 32.52), rome=(34.6, 34.6), persia=(44.6, 33.2))  # for the names (films/anchors.py)
def build(bpy, ctx): st = R.build(bpy, ctx); st['town'] = [o for o in bpy.data.objects if o.name.split('.')[0] in ('house', 'stonehouse', 'palm')]; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n = q['name']; [setattr(o, 'hide_render', n != 'north') for o in st['town']]; go = lambda name: R.frame(bpy, dict(ctx, timeline=type('n', (), dict(at=lambda s, t: dict(q, name=name)))()), st, i, t)
    if n == 'north':
        k = S_((q['t'] - .15) / 2.7); e = S_(q['u']); R.S_ = lambda x: k; R.cam = lambda n, u: (.72 - 1.75 * e + 1.1 * math.sin(math.pi * e), -4.2 + 9.6 * e, 6.2 + 5.2 * math.sin(math.pi * e) + 1.0 * e, 58 + 8 * math.sin(math.pi * e), 0.); return go('north')
    k = S_((q['t'] - LINE4) / 2.2) if n == 'empires' else 1.; e = .05 * q['u'] if n == 'empires' else .05 + .95 * S_(q['u']); R.S_ = lambda x: k
    R.cam = lambda n, u: (1.5 + 3.4 * e, 8.0 - 10.2 * e, 14.6 - 6.6 * e, 80 - 18 * e, 0.); go('badr')
