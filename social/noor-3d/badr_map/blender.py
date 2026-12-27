"""The old map in The Wells of Badr: the caravan comes down from Syria, turns away to the coast, and its rider hurries ahead to Makkah."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('roads', 'alive_roads/blender.py'); M, P, S_, mix = R.M, R.P, stage.soft, stage.mix; SHOTS = stage.shots('badr', 'map'); SETTINGS = R.SETTINGS
MAKKAH, BADR = (39.83, 21.42), (38.79, 23.77)
DOWN = [(36.30, 32.50), (36.05, 31.2), (36.05, 30.1), (36.57, 28.4), (37.3, 27.4), (37.95, 26.5), (38.25, 25.6), (38.42, 24.75)]; N_ = (38.46, 24.40)  # from Syria toward the wells
HOME = DOWN + [N_, (38.50, 24.05), (38.70, 23.66), (38.84, 23.2), (39.07, 22.75), (39.16, 22.25), (39.34, 21.85), MAKKAH]  # and then away from them, close to the coast
RIDER = [(38.25, 25.6), (38.42, 24.85), (38.85, 24.10), (39.12, 23.35), (39.32, 22.60), (39.60, 21.90), MAKKAH]
R.LINES[:] = [R.curve(L) for L in (HOME, RIDER, HOME)]; M.RS, M.RW = R.LINES[0][0], np.concatenate([l[1] for l in R.LINES]); s_, w_, _ = R.LINES[0]; T0 = float(s_[np.argmin(np.hypot(*(w_ - P(*N_)).T))]); part = lambda a: (a - .52) / (s_[-1] - .52)  # a: units along the way
POINTS = dict(makkah=MAKKAH, madinah=(39.61, 24.47), badr=BADR, syria=(36.30, 32.50), sea=(37.0, 24.2))  # for the names (films/anchors.py)
def build(bpy, ctx): return R.build(bpy, ctx)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; e = S_(u)
    N = type('n', (), dict(at=lambda s, t: dict(q, name='north')))(); C = {k: v for k, v in ctx.items() if k != 'out'}; C['timeline'] = N; import town as T; red = T._t['ink_']
    def show(cam, k, rider=None):  # the way of the caravan grows, then the way of its rider
        R.cam = lambda n, u: (*cam, 0.); full = R.LINES[:]; sm = R.S_; keep = []
        if rider is not None: R.LINES[0] = full[1]; R.S_ = lambda x: rider; T._t['ink_'] = T._t['ink2_']; R.frame(bpy, C, st, i, t); T._t['ink_'] = red; keep = st['o'][:1]; [bpy.data.objects.remove(o) for o in st['o'][1:]]; st['o'] = []; R.LINES[0] = full[0]
        R.S_ = lambda x: k; R.frame(bpy, C, st, i, t); st['o'] += keep; R.LINES[:] = full; R.S_ = sm
    if n == 'caravan': show(mix((-3.6, 5.6, 6.4, 54.), (-.7, .1, 10.5, 64.), S_(tt / 6.2)), part(T0 - .35) * S_((tt - .3) / 5.8))
    if n == 'coast': show(mix((-.3, -1.6, 6.0, 60.), (.2, -2.9, 6.8, 62.), e), part(T0 - .35) + (part(T0 + 3.0) - part(T0 - .35)) * S_((tt - .05) / 2.9))
    if n == 'rider': show(mix((.35, -2.6, 6.6, 58.), (.6, -3.5, 6.2, 58.), e), part(T0 + 3.0), .93 * S_((tt - .05) / 1.5))
