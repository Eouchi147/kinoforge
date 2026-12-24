"""One Line, "Three things that stay after you" (Sahih Muslim 1631): a tall candle goes out; the three small ones it lit are still burning, beside water that is given, a book, and a child's blocks."""
import os, sys, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'line')); import table as T
from table import *
DURATION = 20.; OUT = 3.55; SETTINGS = dict(T.SETTINGS)
A, B, C = (-.150, -.075, 0.), (.160, -.040, 0.), (.004, -.235, 0.)
CAM = [(0, (.030, -.36, .245), (.0, 0, .222), 58, 2.4), (3.4, (.035, -.42, .255), (0, 0, .230), 54, 2.4), (5.0, (.02, -.66, .30), (.0, -.03, .165), 42, 2.8), (6.6, (-.10, -.66, .26), (-.085, -.05, .105), 46, 2.8), (8.4, (-.13, -.60, .23), (-.12, -.05, .085), 50, 2.8),
       (9.6, (.06, -.62, .23), (.115, -.03, .085), 50, 2.8), (11.4, (.09, -.58, .22), (.135, -.03, .08), 52, 2.8), (12.8, (.055, -.60, .17), (.036, -.20, .050), 50, 3.2), (14.6, (.060, -.575, .16), (.040, -.20, .048), 52, 3.2), (16.8, (0, -.80, .28), (0, -.06, .070), 41, 3.6), (20, (0, -.86, .30), (0, -.06, .070), 41, 3.6)]
def build(bpy, ctx):
    K = Kit(bpy); room(K); S = dict(K=K); stick(K, (0, 0, 0), .095); S['main'] = Candle(K, (0, 0, .083), .0108, .150, 3, .95, .95); clay = K.mat('clay', '#94532f', .85, bump=(160, .4, .001))
    S['small'] = []
    for i, (p, hh) in enumerate(((A, .050), (B, .058), (C, .040))): K.lathe('dish', [(0, 0), (.030, 0), (.038, .006), (.041, .013), (.0385, .013), (.034, .0075), (0, .006)], clay, 72, loc=p); S['small'].append(Candle(K, (p[0], p[1], .006), .019, hh, 11 + i, .62, .85))
    jar(K, (-.262, .045, 0), .19, clay)
    K.lathe('cup', [(0, 0), (.022, 0), (.026, .004), (.031, .030), (.0335, .056), (.0318, .056), (.029, .030), (.0235, .007), (0, .006)], clay, 90, loc=(-.225, -.065, 0)); K.lathe('water', [(0, .0485), (.0308, .0485)], K.mat('wat', '#dfe9ea', .02, Transmission_Weight=1., IOR=1.33), 90, loc=(-.225, -.065, 0))
    book(K, (.275, .085, 0), (.155, .215, .036), '#4a2a20', .35, 'b1'); book(K, (.268, .078, .036), (.140, .195, .028), '#23402f', .12, 'b2'); book(K, (.262, .070, .064), (.125, .178, .022), '#6b2a22', .52, 'b3')
    cube(K, (.066, -.165, 0), .034, '#d9b27a', .4, 'c1'); cube(K, (.106, -.150, 0), .034, '#b5543a', -.2, 'c2'); cube(K, (.085, -.158, .034), .034, '#5f8f74', .15, 'c3')
    S['smoke'] = Smoke(K, S['main'].tip + (0, 0, .001), OUT + .12, OUT + 5.2); S['cam'] = K.cam(50, 2.8); return S
def frame(bpy, ctx, S, i, t):
    K = S['K']; k = 1 - ease(OUT - .10, OUT + .16, t); g = math.exp(-((t - OUT + .55) / .22) ** 2) * .5; S['main'].burn(t, max(0., k * (1 - g)), wind=1.6 * math.exp(-((t - OUT) / .5) ** 2), ember=(1 if t < OUT else math.exp(-(t - OUT) / 1.5) * 1.6))
    for c in S['small']: c.burn(t + 3 * c.seed, 1., wind=.35 * math.exp(-((t - OUT - .25) / .6) ** 2))
    S['smoke'].draw(t); q = path(CAM, t); K.look(S['cam'], tuple(q[:3] + np.array([.003 * nz(t * .05, 1), 0, .002 * nz(t * .06, 4)])), tuple(q[3:6]), lens=float(q[6])); d = S['cam'].data; d.shift_y = -mix(.02, .20, ease(3.2, 5.2, t)); d.dof.use_dof = True; d.dof.aperture_fstop = float(q[7]); d.dof.focus_distance = float(np.linalg.norm(q[3:6] - q[:3]))
